"""Bake real walking costs between the places the router travels between, with the embedded navigation's own
collision-map search (vendor/Nav, ShortestPathForever's Path.FindManySync) run offline under LuaJIT.

The router's travel model (nq_src/Travel.lua) looks these up instead of straight line x 1.35 wherever a pair is baked.
Costs are running yards along the real path (water counted as Nav charges it), so one bake serves every speed: the
addon divides by run or mount speed.

Pairs are baked in priority order until the time budget runs out, so a short budget keeps the most valuable ones.
Most tiers bake one direction first (the lookup reads a pair either way round); the reverse direction, which only
differs where a ledge can be dropped off but not climbed, comes in a later tier.
  1 net        flight masters, dock / zeppelin / lift ends and inns, each to each (both directions)
  2 anchor     every quest point's ANCHOR_K nearest hubs / fast-travel points to it
  3 hub        major quest hubs (quest givers with HUB_MIN+ quests within HUB_RADIUS yd), each to each, within FAR yd
  4 hub-net    hubs to fast-travel points within FAR yd
  5 near       quest points to each other within 1000 yd
  6 near-back  the same pairs the other way round
  7 mid        quest points 1000-1500 yd apart
  8 anchor-back, mid-back: the other way round
Results are cached in data/walk_costs.json.gz by world position, so a rebake after a quest data change only searches
pairs it has not seen. A change to the navigation data (vendor/Nav/Nav, Routing) starts over.

Usage: python tools/build_nq.py; python tools/bake_walks.py [--budget 540] [--workers N] [--full]; python tools/build_nq.py
(the first build makes the quest tables this reads, the second packs the costs into Data/Walks.lua)."""
import argparse, base64, bisect, glob, gzip, hashlib, json, math, os, sys, time, zlib
from collections import defaultdict
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NAV = os.path.join(ROOT, 'vendor', 'Nav')
DATA = os.path.join(ROOT, 'NoobQuest', 'Data')
CACHE = os.path.join(ROOT, 'data', 'walk_costs.json.gz')
HUB_RADIUS, HUB_MIN, HUB_SPACING = 60, 8, 200   # a hub: 8+ quests given / ended within 60 yd; hubs 200+ yd apart
ANCHOR_K = 6       # the anchors (hubs, fast-travel points) a quest point is baked to; Travel.lua walks via them
FAR = 6000         # hub pairs further apart than this are left to the flight network and the anchors
TIERS = ['net', 'anchor', 'hub', 'hub-net', 'near', 'near-back', 'mid', 'anchor-back', 'mid-back']


# ------------------------------------------------------------------ navigation search (worker side)
NAV_FILES = ['Data/RoadCells.lua', 'Data/RoadEdges.lua', 'Routing/PathCeiling.lua', 'Routing/PathGrid.lua',
             'Routing/Path.lua', 'Routing/Floor.lua']
_L = _Path = _mk = _tbl = None


def nav_runtime():
    """the embedded navigation's path search in a LuaJIT state, with the few client APIs it calls stubbed"""
    from lupa import luajit21
    L = luajit21.LuaRuntime(unpack_returned_tuples=True, encoding=None)
    G = L.globals()
    G.py_inflate = lambda s, m=None: zlib.decompress(s)
    G.py_b64 = lambda s: base64.b64decode(s)
    G.py_clock = lambda: time.perf_counter() * 1000
    L.execute(b'''
C_EncodingUtil = { DecompressString = function(s, m) return py_inflate(s, m) end,
                   DecodeBase64 = function(s) return py_b64(s) end }
Enum = { CompressionMethod = { Zlib = 1, Deflate = 2 } }
debugprofilestop = function() return py_clock() end
NoobQuestNavPathData = {}
nav_ns = {}
''')
    load = L.eval(b'function(src, name) local f, e = loadstring(src, name); if not f then error(e) end; return f end')
    for p in NAV_FILES + sorted(glob.glob(os.path.join(NAV, 'Nav', 'Nav*.lua'))):
        path = p if os.path.isabs(p) else os.path.join(NAV, p)
        load(open(path, 'rb').read(), os.path.basename(path).encode())(b'NoobQuestNav', G.nav_ns)
    return L


def _init():
    global _L, _Path, _mk, _tbl
    _L = nav_runtime()
    _Path = _L.globals().nav_ns[b'Path']
    # offline there is memory to spare: keep every decoded cluster instead of re-decoding (the in-game caps are tight)
    _Path[b'clusters'], _Path[b'graphKB'], _Path[b'cacheKB'] = 100000, 4000000, 4000000
    _mk = _L.eval(b'function(x, y) return {x = x, y = y} end')
    _tbl = _L.eval(b'function() return {} end')


def _search(unit):
    """one source to its targets: [(target index, yards or -1 when unreachable / off the map)]"""
    deadline, cont, si, sxy, targets = unit
    if time.time() > deadline: return si, None
    t = _tbl()
    for i, (_, x, y) in enumerate(targets, 1): t[i] = _mk(x, y)
    try:
        costs = _Path.FindManySync(cont, _mk(*sxy), t)[0]
    except Exception:
        return si, [(ti, -1) for ti, _, _ in targets]
    out = []
    for i, (ti, _, _) in enumerate(targets, 1):
        c = costs[i]
        out.append((ti, int(round(c)) if type(c) in (int, float) and c >= 0 else -1))
    return si, out


# ------------------------------------------------------------------ places (driver side)
def nav_version():
    h = hashlib.sha1()
    for p in sorted(glob.glob(os.path.join(NAV, 'Nav', '*.lua'))) + [os.path.join(NAV, f) for f in NAV_FILES]:
        h.update(open(p, 'rb').read())
    return h.hexdigest()[:16]


def load_places():
    """the router's travel points from the built data: {(cont, x, y): {'net': bool, 'quests': n}}"""
    from lupa import lua51
    L = lua51.LuaRuntime(unpack_returned_tuples=True)
    for f in ('World', 'Quests_H', 'Quests_A', 'Notes'):
        L.execute(open(os.path.join(DATA, f + '.lua'), encoding='utf-8').read())
    loaders = L.globals().NoobQuestDataLoaders
    places = defaultdict(lambda: {'net': False, 'givers': 0})
    istable = L.eval('function(v) return type(v) == "table" end')

    def vals(t): return list(t.values()) if istable(t) else []

    def add(c, x, y, net=False, giver=False):
        if c is None or x is None or y is None or c < 0: return
        p = places[(int(c), int(math.floor(x)), int(math.floor(y)))]
        if net: p['net'] = True
        if giver: p['givers'] += 1

    def qpt(p, giver=False):   # quest point {uiMap, x, y, continent, worldX, worldY, ...}
        if istable(p): add(p[4], p[5], p[6], giver=giver)

    W = L.eval('{}'); loaders.World(W)
    for n in vals(W.nodes): add(n[2], n[3], n[4], net=True)
    for l in vals(W.legs): add(l[3], l[4], l[5], net=True); add(l[6], l[7], l[8], net=True)
    for i in vals(W.inns): add(i[8], i[9], i[10], net=True)
    for d in vals(W.dungeons): qpt(d[6])
    for fac in 'HA':
        Q = L.eval('{}'); loaders['Quests_' + fac](Q)
        for q in vals(Q):
            qpt(q[14], giver=True); qpt(q[16], giver=True)
            for o in vals(q[15]): qpt(o)
            rep = q[26]
            if istable(rep):
                for s in vals(rep[3]): add(s[8], s[9], s[10])
    N = L.eval('{}'); loaders.Notes(N)
    for n in vals(N):
        for st in vals(n.steps): add(st[5], st[6], st[7])
        for w in vals(n.via): add(w[5], w[6], w[7])
    return places


def pick_hubs(pts):
    """quest givers with HUB_MIN+ quests within HUB_RADIUS yd, densest first, HUB_SPACING apart"""
    givers = [(p, n) for p, n in pts if n > 0]
    grid = defaultdict(list)
    for (c, x, y), n in givers: grid[(c, x // HUB_RADIUS, y // HUB_RADIUS)].append((x, y, n))
    score = []
    for (c, x, y), _ in givers:
        gx, gy = x // HUB_RADIUS, y // HUB_RADIUS
        s = sum(n for i in (-1, 0, 1) for j in (-1, 0, 1) for x2, y2, n in grid[(c, gx + i, gy + j)]
                if (x2 - x) ** 2 + (y2 - y) ** 2 <= HUB_RADIUS ** 2)
        if s >= HUB_MIN: score.append((s, (c, x, y)))
    hubs = []
    for s, p in sorted(score, reverse=True):
        if all(h[0] != p[0] or (h[1] - p[1]) ** 2 + (h[2] - p[2]) ** 2 >= HUB_SPACING ** 2 for h in hubs): hubs.append(p)
    return hubs


def plan_pairs(points, net, hubs):
    """[(tier name, {source: [targets]})]: directed, same continent, each pair in its first tier only. A one-way tier
    takes a pair only when its reverse is not planned yet; its -back tier adds the reverse."""
    by_cont = defaultdict(list)
    for p in points: by_cont[p[0]].append(p)
    anchors = set(net) | set(hubs)
    seen, tiers, planned = set(), [], {}

    def d2(a, b): return (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2

    def put(t, a, b, oneway=True):
        if a == b or a[0] != b[0] or (a, b) in seen or (oneway and (b, a) in seen): return
        seen.add((a, b)); t[a].append(b)

    def band(lo, hi):
        out = []
        for c, ps in by_cont.items():
            ps = sorted(ps)
            xs = [p[1] for p in ps]
            for p in ps:
                i, j = bisect.bisect_left(xs, p[1] - hi), bisect.bisect_right(xs, p[1] + hi)
                out += [(p, q) for q in ps[i:j] if p < q and lo * lo < d2(p, q) <= hi * hi]
        return out

    for name in TIERS:
        t = defaultdict(list)
        if name.endswith('-back'):
            for a, b in planned[name[:-5]]: put(t, b, a, oneway=False)
        elif name == 'net':
            for a in net:
                for b in net: put(t, a, b, oneway=False)
        elif name == 'anchor':
            for c, ps in by_cont.items():
                an = [a for a in anchors if a[0] == c]
                for p in ps:
                    for a in sorted(an, key=lambda a: d2(p, a))[:ANCHOR_K]: put(t, a, p)   # one search per anchor: cheap
        elif name == 'hub':
            for a in hubs:
                for b in hubs:
                    if d2(a, b) <= FAR * FAR: put(t, a, b)
        elif name == 'hub-net':
            for a in hubs:
                for b in net:
                    if d2(a, b) <= FAR * FAR: put(t, a, b)
        elif name == 'near':
            for a, b in band(0, 1000): put(t, a, b)
        elif name == 'mid':
            for a, b in band(1000, 1500): put(t, a, b)
        planned[name] = [(a, b) for a, bs in t.items() for b in bs]
        tiers.append((name, t))
    return tiers, anchors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--budget', type=float, default=540, help='seconds of searching (default 540: 9 minutes)')
    ap.add_argument('--workers', type=int, default=max(1, (os.cpu_count() or 2) // 2))   # physical cores: hyperthreads add nothing
    ap.add_argument('--full', action='store_true', help='ignore the cache and bake everything again')
    ap.add_argument('--tiers', default='', help='only these tiers (comma list), for timing; others keep their cache')
    ap.add_argument('--dry', action='store_true', help='do not write the cache')
    a = ap.parse_args()
    t0 = time.time()

    places = load_places()
    probe = nav_runtime()
    maps = {int(k) for k in probe.globals().NoobQuestNavPathData.keys()}
    del probe
    pts = [(p, v['givers']) for p, v in places.items() if p[0] in maps]
    points = sorted(p for p, _ in pts)
    net = sorted(p for p in points if places[p]['net'])
    hubs = pick_hubs(pts)
    tiers, anchors = plan_pairs(points, net, hubs)
    print(f'{len(points)} places on {sorted(maps)}: {len(net)} fast-travel, {len(hubs)} hubs '
          f'({len(places) - len(points)} elsewhere, not baked)')

    ver = nav_version()
    old = {}
    if os.path.exists(CACHE) and not a.full:
        c = json.load(gzip.open(CACHE, 'rt'))
        if c.get('nav') == ver:
            cp = [tuple(p) for p in c['points']]
            for si, rows in c['costs'].items():
                s = cp[int(si)]
                for ti, y in rows: old[(s, cp[ti])] = y
            print(f'cache: {len(old)} pairs reused')
        else:
            print('cache: navigation data changed, baking again')
    costs = {k: v for k, v in old.items() if k[0] in places and k[1] in places}

    idx = {p: i for i, p in enumerate(points)}
    deadline = t0 + a.budget
    report = []
    with Pool(a.workers, initializer=_init) as pool:
        print(f'{a.workers} workers ready in {time.time() - t0:.0f} s')
        for name, t in tiers:
            if a.tiers and name not in a.tiers.split(','): continue
            units = []
            want = 0
            for s, targets in t.items():
                todo = [q for q in targets if (s, q) not in costs]
                want += len(targets)
                for k in range(0, len(todo), 400):   # bounded units keep the deadline check fine-grained
                    units.append((deadline, s[0], idx[s], (s[1], s[2]), [(idx[q], q[1], q[2]) for q in todo[k:k + 400]]))
            units.sort(key=lambda u: (u[1], u[3][0] // 1500, u[3][1] // 1500))   # nearby sources together
            ts, done, cut = time.time(), 0, 0
            if units and time.time() < deadline:
                for si, rows in pool.imap_unordered(_search, units, chunksize=2):
                    if rows is None: cut += 1; continue
                    s = points[si]
                    for ti, y in rows: costs[(s, points[ti])] = y; done += 1
            else:
                cut = len(units)
            have = sum(1 for s, ts_ in t.items() for q in ts_ if (s, q) in costs)
            report.append((name, want, have, done, time.time() - ts))
            print(f'  tier {name:8s}: {have}/{want} pairs ({100 * have / max(want, 1):.0f}%), {done} searched in '
                  f'{time.time() - ts:.0f} s{"  (out of time)" if cut else ""}', flush=True)

    if a.dry: return
    # cache: every pair known, by place
    cp = sorted({p for k in costs for p in k})
    ci = {p: i for i, p in enumerate(cp)}
    rows = defaultdict(list)
    for (s, q), y in costs.items(): rows[ci[s]].append([ci[q], y])
    out = {'nav': ver, 'anchorK': ANCHOR_K, 'points': [list(p) for p in cp],
           'anchors': [ci[p] for p in sorted(anchors) if p in ci],
           'costs': {str(k): sorted(v) for k, v in sorted(rows.items())}}
    with gzip.open(CACHE, 'wt', compresslevel=9) as fh: json.dump(out, fh, separators=(',', ':'))
    bad = sum(1 for y in costs.values() if y < 0)
    print(f'{len(costs)} pairs ({bad} unreachable or off the map), {os.path.getsize(CACHE) / 1e6:.1f} MB cache, '
          f'{time.time() - t0:.0f} s total')


if __name__ == '__main__':
    main()
