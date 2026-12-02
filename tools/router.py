"""NoobQuest offline router: builds the cached route (data/route_<faction>_<race>.json) from the quest table.

Rules (user spec, all overridable on the command line and later in the addon GUI):
  - every monster we fight is at most ABOVE levels over us (start 0) and at least player-BELOW (8)
  - monsters within GUARD yards of an objective count as fights; elites only disqualify as a pack/boss there
  - prefer quests whose monsters are 2-3 levels below us (PREFER band) -> score bonus
  - if nothing fits: loosen (guard 15->5 yd, below 8->12, above 0->1), only then grind
Planning: rolling-horizon cheapest insertion with precedence (accept < objectives < turn-in), projected level along
the route for eligibility, quest-log cap, travel via walking / known flight paths / boats-zeppelins / hearthstone.
Each window's plan can then be improved by ruin-and-recreate (--lns N iterations; see lns()), judged only by the XP
the plan projects from the current state (play() mirrors execute()). Shared kills: an objective stop right after
another quest's stop on the same monsters costs only the extra work (see Stop / shared_work).
Usage: python -I router.py H Orc [--to 30] [--lns 60] [--lns-log] [--score-hours 6] [--above 0] [--below 8] [--guard 15]
All routes at once, on every core: python -I build_routes.py
"""
import copy, json, math, os, random, re, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb, xpmath

ROOT = qdb.ROOT
args = sys.argv[1:]
def opt(name, d, cast=float):
    return cast(args[args.index(name) + 1]) if name in args else d
FAC, RACE = args[0], args[1]
CLASS = opt('--class', 'Warrior', str)
TO = opt('--to', 30.0)
HORIZON = opt('--horizon', 120.0)          # minutes of plan built ahead
COMMIT = opt('--commit', 0.5)             # fraction of the plan executed before re-planning
RULES = {'above': opt('--above', 0), 'below': opt('--below', 8), 'guard': opt('--guard', 15)}
LADDER = [dict(RULES), dict(RULES, guard=5), dict(RULES, guard=5, below=12), dict(RULES, guard=5, below=12, above=1)]
LOGCAP = int(opt('--logcap', 40))   # Forever quest log size
INCLUDE_DUNGEONS = '--dungeons' in args   # route dungeon quests (one run per dungeon per plan does all its quests)
RUN_FACTOR = opt('--run-factor', None)    # experiment: run time = base minutes x this instead of tools/dungeons.py's
DUNGEON_ABOVE = 2                         # dungeon quests: their monsters (bosses included) may be up to 2 levels above us
OPP_COST = opt('--opp-cost', 1.0)         # a dungeon run must beat this x the questing-only plan's XP/s at that level
DUNGEONS = {int(k): d for k, d in json.load(open(os.path.join(ROOT, 'data', 'dungeons.json'))).items()} if INCLUDE_DUNGEONS else {}
if RUN_FACTOR is not None:
    for _d in DUNGEONS.values(): _d['runMinutes'] = _d['baseMinutes'] * RUN_FACTOR
for _x in str(opt('--exclude-dungeons', '', str)).split(','):    # used by tools/route_dungeons.py's search
    if _x.strip(): DUNGEONS.pop(int(_x), None)
OUT_SUFFIX = opt('--out-suffix', '', str)
FOREVER_DUNGEON_KILL, PARTY_SHARE = 0.5, 1.4 / 5     # see tools/dungeons.py
MIN_VS_GRIND = opt('--min-vs-grind', 0.35)   # a quest must beat this share of grinding XP/s (same rate as grind())
RUN, MOUNT40, PATH = 7.0, 11.2, 1.35      # yd/s run, mount at 40 (Forever), path factor over straight line
MOUNT_LEVEL = 40
MOUNT_AT = [math.inf]   # route index from which the plan being built is projected at 40+ (plan_lookahead's scan)
HS_CD, HS_CAST = 3600.0, 25.0             # hearthstone cooldown and cast+load seconds
HOME_UNTIL = opt('--home-until', 10.0)    # below this level, stay in the safe region while it has quests (any rule rung)
SAFE_MARGIN = opt('--safe-margin', 3)     # safe region: zones reachable without crossing a zone whose minimum level > ours + this
TRANSPORT_EXTRA = opt('--transport-extra', 120.0)   # per boat/zeppelin leg: walk to the dock, loading screens, missed departures

Q = json.load(open(os.path.join(ROOT, 'data', f'questdb_{FAC}.json')))
ZG = json.load(open(os.path.join(ROOT, 'data', 'zonegraph.json')))
FACNAME = 'Horde' if FAC == 'H' else 'Alliance'

START = {  # race start: (continent, uiMap, map x, y) near the first quest giver
    'Orc': ('Durotar', 43.3, 68.5), 'Troll': ('Durotar', 43.3, 68.5), 'Undead': ('Tirisfal Glades', 30.2, 71.6),
    'Tauren': ('Mulgore', 44.7, 76.2), 'Human': ('Elwynn Forest', 48.2, 42.9), 'Dwarf': ('Dun Morogh', 29.7, 71.2),
    'Gnome': ('Dun Morogh', 29.7, 71.2), 'NightElf': ('Teldrassil', 58.6, 44.5),
    'SkyborneH': ('Zephras Isle', 50.0, 50.0), 'SkyborneA': ('Zephras Isle', 50.0, 50.0)}


# ---------------------------------------------------------------- geometry / travel
def zone_by_name(name):
    for u, z in ZG['zones'].items():
        if z.get('name') == name: return int(u), z
    return None, None


def to_world(zone_name, x, y):
    u, z = zone_by_name(zone_name)
    if not z or not z.get('bounds') or None in z['bounds']: return None
    minX, minY, maxX, maxY = z['bounds']
    return (z['continent'], maxX - y / 100 * (maxX - minX), maxY - x / 100 * (maxY - minY))


def wp(p):
    """point dict from the quest table -> (continent, wx, wy) or None"""
    if not p: return None
    w = p.get('world')
    return tuple(w) if w else to_world(p.get('zone'), p.get('x'), p.get('y'))


class Travel:
    def __init__(self):
        self.nodes = []      # (continent, x, y, kind, id, name)
        for nid, n in ZG['taxiNodes'].items():
            if n.get('faction') in (FACNAME, 'Neutral', None) and n.get('x') is not None:
                self.nodes.append((n['continent'], n['x'], n['y'], 'taxi', int(nid), n.get('name')))
        self.taxi_index = {nd[4]: i for i, nd in enumerate(self.nodes) if nd[3] == 'taxi'}
        docks = {}
        for t in ZG['transports']:
            if t.get('faction') and t['faction'] != FACNAME: continue
            for side in ('from', 'to'):
                d = t.get(side)
                if d and d.get('x') is not None:
                    key = (d['continent'], round(d['x']), round(d['y']))
                    if key not in docks:
                        docks[key] = len(self.nodes)
                        self.nodes.append((d['continent'], d['x'], d['y'], 'dock', key, d.get('site') or d.get('name')))
        self.legs = []
        for t in ZG['transports']:
            if t.get('faction') and t['faction'] != FACNAME: continue
            a, b = t.get('from'), t.get('to')
            if not a or not b or a.get('x') is None or b.get('x') is None: continue
            ia = docks[(a['continent'], round(a['x']), round(a['y']))]; ib = docks[(b['continent'], round(b['x']), round(b['y']))]
            self.legs.append((ia, ib, (t.get('avgWaitSeconds') or 60) + (t.get('rideSeconds') or 60) + TRANSPORT_EXTRA))
        n = len(self.nodes)
        self.C = np.array([nd[0] for nd in self.nodes]); self.X = np.array([nd[1] for nd in self.nodes]); self.Y = np.array([nd[2] for nd in self.nodes])
        self.known = set(); self.speed = RUN; self.D = None
        self.cache = {}; self.pv = {}
        self.gen = 0; self.twin = None

    def at(self, level):
        """the model for a projected level: mounted from MOUNT_LEVEL on (a twin sharing nodes and known flight paths,
        rebuilt when this one is)"""
        if level < MOUNT_LEVEL or self.speed == MOUNT40: return self
        tw = self.twin
        if tw is None:
            tw = self.twin = copy.copy(self); tw.twin = None; tw.speed = MOUNT40; tw.gen = -1
        if tw.gen != self.gen:
            tw.known = set(self.known); tw.rebuild(); tw.gen = self.gen
        return tw

    def walk_s(self, a, b):
        if a[0] != b[0]: return math.inf
        return math.hypot(a[1] - b[1], a[2] - b[2]) * PATH / self.speed

    def rebuild(self):
        n = len(self.nodes)
        D = np.full((n, n), np.inf)
        np.fill_diagonal(D, 0)
        same = self.C[:, None] == self.C[None, :]
        dist = np.hypot(self.X[:, None] - self.X[None, :], self.Y[:, None] - self.Y[None, :]) * PATH / self.speed
        D = np.where(same, dist, D)
        for p in ZG['taxiPaths']:
            i, j = self.taxi_index.get(p['from']), self.taxi_index.get(p['to'])
            if i is None or j is None: continue
            if p['from'] in self.known and p['to'] in self.known:
                D[i, j] = min(D[i, j], (p.get('seconds') or 120) + 15)
        for i, j, s in self.legs: D[i, j] = min(D[i, j], s)
        for k in range(n):
            D = np.minimum(D, D[:, k:k + 1] + D[k:k + 1, :])
        self.D = D; self.cache = {}; self.pv = {}; self.gen = getattr(self, 'gen', 0) + 1

    def learn(self, p, radius=350):
        """discover flight paths in the town around p (flight master within `radius` yd: detour to grab it)"""
        new = []
        for i, nd in enumerate(self.nodes):
            if nd[3] == 'taxi' and nd[4] not in self.known and nd[0] == p[0] and math.hypot(nd[1] - p[1], nd[2] - p[2]) < radius:
                self.known.add(nd[4]); new.append(nd)
        if new: self.rebuild()
        return new

    def _vec(self, p):
        v = self.pv.get(p)
        if v is None:
            w = np.where(self.C == p[0], np.hypot(self.X - p[1], self.Y - p[2]) * PATH / self.speed, np.inf)
            g = np.min(w[:, None] + self.D, axis=0)      # best time from p to every node (via the network)
            v = (w, g); self.pv[p] = v
        return v

    def seconds(self, a, b):
        if a is None or b is None: return 600.0
        key = (a, b)
        c = self.cache.get(key)
        if c is not None: return c
        best = self.walk_s(a, b)
        if best > 90:
            ga = self._vec(a)[1]; wb = self._vec(b)[0]
            best = float(min(best, np.min(ga + wb)))
        if len(self.cache) < 2000000: self.cache[key] = best
        return best


# ---------------------------------------------------------------- quest model
RACEBIT = qdb.RACE_BITS.get(RACE)
MAPPT = {}   # world point -> source map point dict (uiMap, x, y, zone)


def eligible_static(q):
    fl = q['flags']
    dq = INCLUDE_DUNGEONS and q.get('dungeon') in DUNGEONS
    if (fl['dungeon'] and not dq) or fl['event'] or fl['profession'] or fl['repeatable'] or fl['itemStarted'] or fl.get('unknownObjectives') or fl.get('removed'): return False
    if (fl['eliteTarget'] and not dq) or not q['xp']['base']: return False   # reputation: checked against standings
    if q['classes'] and CLASS not in q['classes']: return False
    if q['races'] and RACE not in q['races']: return False
    if not dq and (not q['start'] or not q['end']): return False
    return True


def dungeon_point(did):
    e = DUNGEONS[did]['entrances'][0]
    return tuple(e['world']), {'uiMap': e.get('uiMap'), 'x': e.get('x'), 'y': e.get('y'), 'zone': e.get('zone')}


def dungeon_run_xp(did, L):
    """kill XP per party member for one run at level L (tools/dungeons.py)"""
    d = DUNGEONS[did]
    if not d['mobs']: return 0.0
    per = sum(xpmath.mob_xp(int(L), round(((m['minLevel'] or m['maxLevel']) + m['maxLevel']) / 2), m['elite']) for m in d['mobs']) / len(d['mobs'])
    return d['kills'] * per * PARTY_SHARE * FOREVER_DUNGEON_KILL


def dungeon_open(did, L):
    lo, hi = DUNGEONS[did]['levels']
    return lo - 0.5 <= L <= hi + 1


def window(q, R):
    fh = (q['fightLevels'] or [0, 0])[1]; fl = (q['fightLevels'] or [None, None])[0]
    close = [h for h in q['nearbyHostiles'] if h['minYards'] <= R['guard']]
    uniq = lambda h: h['rank'] in ('normal', 'rare') and (h.get('spawnCount') or 99) <= 2   # named single mob ~ elite patrol
    el = [h for h in close if h['rank'] in ('elite', 'rare-elite', 'boss') or uniq(h)]
    if len(el) >= 2 or any(h['rank'] == 'boss' for h in el): return None
    g = [h for h in close if h['rank'] in ('normal', 'rare') and h['maxLevel'] and not uniq(h)]
    if g:
        fh = max(fh, max(h['maxLevel'] for h in g)); gl = min((h['minLevel'] or h['maxLevel']) for h in g)
        fl = gl if fl is None else min(fl, gl)
    lo = max(q['requiredLevel'] or 1, fh - R['above'])
    hi = (fl + R['below']) if fl else 60
    if (q['requiredMaxLevel'] or 0) > 0: hi = min(hi, q['requiredMaxLevel'])
    return (lo, hi, fl) if lo <= hi else None


def pick_point(giver_list, near=None):
    best, bd = None, math.inf
    for g in giver_list:
        for s in g.get('spawns') or []:
            p = wp(s)
            if not p: continue
            d = 0 if near is None else (math.hypot(p[1] - near[1], p[2] - near[2]) if p[0] == near[0] else 1e9)
            if d < bd: best, bd = (p, s, g), d
    return best


REP_MULT = 1.1 if RACE == 'Human' else 1.0   # Diplomacy
KILL_S = 30.0                                  # seconds per kill (objective kills, reputation farming, grinding pace)
CUR = {'st': None}                             # the simulation state (standings for reputation objectives)


def rep_share(o):
    """how much of a reputation objective is still to do, as a multiple of the Neutral -> target farm (0 = reached)"""
    r = o.get('rep')
    if not r or CUR['st'] is None: return 1.0
    need = r['target'] - CUR['st'].rep.get(r['faction'], 0)
    if need <= 0: return 0.0
    return need / max(r['target'], 1)


def obj_work(o, ws):
    return max(15.0, ws * rep_share(o)) if o.get('rep') else ws


DANGER = 0 if '--no-danger' in args else int(opt('--danger', 2))   # 0 off, 1 light, 2 medium, 3 strong
DANGER_LEVELS = {1: (3, 15, 180), 2: (5, 20, 300), 3: (10, 30, 600)}   # seconds per normal / elite, cap per quest
DANGER_REAL = 0.3        # share of the danger charge that is real time (detours, extra pulls); the rest only steers choices
DANGER_CHARGED = {}      # (quest, stop kind) -> danger seconds added to that stop's work


def danger_s(q, L):
    """walking in and out past dangerous monsters (approach: hostiles within 250 yd of the quest's spots): normal 3+
    levels above us and elites from 3 below us up, per DANGER_LEVELS (same as Router.lua R.Danger)"""
    if not DANGER: return 0
    per_n, per_e, cap = DANGER_LEVELS[DANGER]
    t, lv = 0, int(L)
    for level, elite, count in q.get('approach') or []:
        if elite:
            if level >= lv - 3: t += per_e * count
        elif level >= lv + 3: t += per_n * count
    return min(t, cap)


def obj_kill_xp(o, L):
    return sum(n * xpmath.mob_xp(int(L), lv) for n, lv in o.get('kills') or []) * (rep_share(o) if o.get('rep') else 1.0)


def rep_needs(qp):
    """factions a quest needs standing with: its pickup requirement and its reputation objectives"""
    rr = qp.q.get('reputation') or {}
    need = {rr['min'][0]} if rr.get('min') else set()
    return need | {o['rep']['faction'] for p, l, ws, o in qp.obj if o.get('rep')}


def rep_hurts(qp):
    """factions a quest's reputation farm costs standing with (the opposing clan)"""
    return {o['rep']['side'][0] for p, l, ws, o in qp.obj if o.get('rep') and o['rep']['side'] and o['rep']['side'][0]}


def rep_conflict(qp, others):
    """would this quest undo standing that another (done, in the log, or planned) quest needs, or need standing
    another's farm undoes? Keeps a route on one side (Gelkis or Magram) instead of farming both back and forth."""
    hurts, needs = rep_hurts(qp), rep_needs(qp)
    if not hurts and not needs: return False
    for o in others:
        if o is qp: continue
        if hurts & rep_needs(o) or needs & rep_hurts(o): return True
    return False


def rep_ok(q, st):
    """the standing needed to pick the quest up"""
    rr = q.get('reputation')
    if not rr: return True
    mn, mx = rr.get('min'), rr.get('max')
    if mn and st.rep.get(mn[0], 0) < mn[1]: return False
    if mx and st.rep.get(mx[0], 0) > mx[1]: return False
    return True


class QuestPlan:
    """self.obj: one stop per objective: (point, map point, work seconds, objective dict). Buy objectives go to the
    vendor spawn nearest the quest giver."""
    def __init__(self, qid, q):
        self.id, self.q = qid, q
        obj_pts, buys = [], []
        self.dungeon = q.get('dungeon') if INCLUDE_DUNGEONS and q.get('dungeon') in DUNGEONS else None
        self.start_in = bool(self.dungeon and q.get('startInDungeon'))
        self.end_in = bool(self.dungeon and q.get('endInDungeon'))
        for o in q['objectives']:
            if self.dungeon and o.get('inDungeon'): continue      # completed by the dungeon run
            if o['kind'] == 'reputation':
                src = (o.get('sources') or [None])[0]
                p = wp(src['locations'][0]) if src and src.get('locations') else None
                if p:
                    kills = math.ceil(o['target'] / (src['perKill'] * REP_MULT)) if o['target'] > 0 else 1
                    lvl = round(((src['minLevel'] or src['maxLevel']) + src['maxLevel']) / 2)
                    side = (src.get('side') or [[0, 0]])[0]
                    o2 = dict(o, rep={'faction': o['faction'], 'target': o['target'], 'perKill': src['perKill'] * REP_MULT,
                                      'side': side}, kills=[[kills, lvl]])
                    obj_pts.append((p, src['locations'][0], kills * KILL_S, o2))
                continue
            if o.get('buy'): buys.append(o); continue
            for l in (o.get('locations') or [])[:1]:
                p = wp(l)
                if p: obj_pts.append((p, l, max(15.0, (o.get('minutes') or 0.5) * 60), o))
        anchor = obj_pts[0][0] if obj_pts else (dungeon_point(self.dungeon)[0] if self.dungeon else None)
        s = None if self.start_in else pick_point(q['start'], anchor)
        e = None if self.end_in else pick_point(q['end'], anchor or (s[0] if s else None))
        if self.dungeon:
            dp = dungeon_point(self.dungeon)
            s = s or (dp[0], dp[1], None); e = e or (dp[0], dp[1], None)
        self.s, self.e = s, e
        for o in buys:
            ref = s[0] if s else anchor
            best, bd = None, math.inf
            for l in o.get('locations') or []:
                p = wp(l)
                if not p: continue
                d = 0 if ref is None else (math.hypot(p[1] - ref[1], p[2] - ref[2]) if p[0] == ref[0] else 1e9)
                if d < bd: best, bd = (p, l), d
            if best:
                vend = min((v for v in o['buy']['vendors'] if v.get('at') and wp(v['at'])),
                           key=lambda v: math.hypot(wp(v['at'])[1] - best[0][1], wp(v['at'])[2] - best[0][2]) if wp(v['at'])[0] == best[0][0] else 1e9,
                           default=None)
                o = dict(o, vendor=(vend or {}).get('label') or (vend or {}).get('name'), vendorName=(vend or {}).get('name'))
                obj_pts.insert(0, (best[0], best[1], 30.0, o))
        self.obj = obj_pts
        self.work = max(0.5, q['minutes']) * 60
        self.pre_all = [str(x) for x in q['prereqAll']]; self.pre_any = [str(x) for x in q['prereqAny']]
        self.excl = [str(x) for x in q['exclusiveTo']]
        g = q.get('gate') or {}
        self.block_done = [str(x) for x in g.get('blockDone') or []]
        self.block_active = [str(x) for x in g.get('blockActive') or []]
        self.need_active = str(g['needActive']) if g.get('needActive') else None
        self.need_started = str(g['needStarted']) if g.get('needStarted') else None
        self.alt = {str(k): [str(x) for x in v] for k, v in (g.get('altFor') or {}).items()}
        self.rl = q['requiredLevel'] or 1
        self.patrol = any(g.get('patrol') for g in q['start'])

    def ok(self): return self.s is not None and self.e is not None


# ---------------------------------------------------------------- simulation state
class State:
    def __init__(self):
        z, x, y = START[RACE]
        self.pos = to_world(z, x, y)
        self.level = 1.0; self.t = 0.0
        self.done, self.log = set(), {}      # log: qid -> 'accepted' | 'done'
        self.bind = self.pos; self.hs_ready = 0.0; self.bind_npc = None; self.want_bind = None
        inn = nearest_inn(self.pos, 3000)
        if inn: self.bind, self.bind_npc = (inn['continent'], inn['wx'], inn['wy']), inn['npc']
        self.steps, self.grind_s = [], 0.0
        self.xp_src = {'quest': 0.0, 'kill': 0.0, 'grind': 0.0}
        self.objdone = {}
        self.rep = {}                          # faction -> standing (everyone starts Neutral)

    def add_xp(self, xp):
        self.xp_total = getattr(self, 'xp_total', 0.0) + xp
        L = self.level
        while xp > 0 and L < 60:
            lv = int(L); need = xpmath.XP_TO_NEXT[lv] * (1 - (L - lv))
            if xp >= need: xp -= need; L = lv + 1.0
            else: L += xp / xpmath.XP_TO_NEXT[lv]; xp = 0
        self.level = L


def prereqs_met(qp, done, active=()):
    """Questie's IsDoable from quests completed (done) and in the log (active): prerequisites (a preQuestGroup entry
    is also met by a quest exclusive to it), then the gate - quests whose completion or presence in the log closes
    it (exclusive, next step of its chain, breadcrumb target, availableUntilCompleted, disabledByQuest), a parent
    that must be in the log, a quest it is available starting with"""
    for p in qp.pre_all:
        if p not in done and not any(a in done for a in qp.alt.get(p, ())): return False
    if qp.pre_any and not any(p in done for p in qp.pre_any): return False
    if any(x in done for x in qp.block_done): return False
    if any(x in active for x in qp.block_active): return False
    if qp.need_active and qp.need_active not in active: return False
    if qp.need_started and qp.need_started not in done and qp.need_started not in active: return False
    return True


def route_ok(route, done0, log0, planned=(), L0=None, logdone=None):
    """every accept in the route offered at its point (prereqs_met against what is completed / in the log there);
    with a start level L0, also not below its required level by the level projected along the route (the scan's XP)"""
    done, active, L = set(done0), set(log0), L0
    def up(L, xp): return min(60.0, L + xp / xpmath.XP_TO_NEXT[int(L)]) if L < 60 else L
    for k, qid, pt, w in route:
        if k == 'dungeon':
            if L is not None: L = up(L, dungeon_run_xp(qid, L))
            for q2 in DQUESTS.get(qid, ()):
                if q2 in planned and QPREF[q2].end_in:
                    done.add(q2); active.discard(q2)
                    if L is not None: L = up(L, quest_value(QPREF[q2], L, (0, 0, None))[1])
        elif k == 'accept':
            if not prereqs_met(QPREF[qid], done, active): return False
            if L is not None and L < QPREF[qid].rl: return False
            active.add(qid)
        elif k == 'turnin':
            active.discard(qid); done.add(qid)
            if L is not None:
                qp = QPREF[qid]
                L = up(L, quest_value(qp, L, (0, 0, None))[1] + (0 if (logdone or {}).get(qid) == 'done' else kill_xp_total(qp, L)))
    return True


def quest_value(qp, L, w):
    xp = xpmath.quest_xp(int(L), qp.q['questLevel'] or int(L), qp.q['xp']['base'])
    fl = w[2]
    bonus = 1.0
    if fl is not None:
        diff = L - fl
        if 2 <= diff <= 3: bonus = 1.25          # preferred band: monsters 2-3 below
        elif diff < 1: bonus = 0.9
    kills = sum(obj_kill_xp(o, L) for p, l, ws, o in qp.obj)
    return (xp + kills) * bonus, xp, kills


ZNAME = {z['name'].lower(): (int(u), z) for u, z in ZG['zones'].items() if z.get('name')}
ADJ = {}
for b in ZG['borders']:
    ADJ.setdefault(b['a'], set()).add(b['b']); ADJ.setdefault(b['b'], set()).add(b['a'])
for u, z in ZG['zones'].items():          # a city is next to the zone it stands in
    if z.get('inZone'): ADJ.setdefault(int(u), set()).add(z['inZone']); ADJ.setdefault(z['inZone'], set()).add(int(u))


def safe_region(zone_name, level):
    """zones reachable on foot from zone_name without entering a zone whose minimum level is above level+SAFE_MARGIN
    (cities are always safe). Returns lower-cased zone names."""
    start = ZNAME.get((zone_name or '').lower())
    if not start: return {(zone_name or '').lower()}
    seen, todo = {start[0]}, [start[0]]
    while todo:
        u = todo.pop()
        for v in ADJ.get(u, ()):
            if v in seen: continue
            z = ZG['zones'].get(str(v)) or {}
            if z.get('city') or (z.get('low') is not None and z['low'] <= level + SAFE_MARGIN):
                seen.add(v); todo.append(v)
    return {ZG['zones'][str(u)]['name'].lower() for u in seen if str(u) in ZG['zones']}


def quest_zones(qp):
    return [(x.get('zone') or '').lower() for x in [qp.s[1], qp.e[1]] + [o[1] for o in qp.obj]]


def plan_window(st, QP, tr, R, home=None):
    """home: None, or a set of zone names every stop must be in (the low-level safe region)"""
    """cheapest-insertion plan for the next HORIZON minutes. Stops: (kind, qid, point, work_s)."""
    route = []                    # list of stops
    pos0 = st.pos
    cand = []
    for qid, qp in QP.items():
        if qid in st.done or qid in st.log: continue
        if not prereqs_met(qp, st.done, st.log): continue
        if not rep_ok(qp.q, st): continue
        if rep_conflict(qp, [QP[x] for x in list(st.done) + list(st.log) if x in QP]): continue
        if home is not None and not all(z in home for z in quest_zones(qp)): continue
        w = window(qp.q, R)
        if not w: continue
        if w[0] > st.level + 1.0 or w[1] < st.level: continue
        anchors = [pos0] + [r[2] for r in route[:12]]
        near = min(tr.seconds(a, qp.s[0]) for a in anchors)
        est = near + qp.work + tr.seconds(qp.s[0], qp.obj[0][0] if qp.obj else qp.e[0]) + tr.seconds(qp.obj[-1][0] if qp.obj else qp.s[0], qp.e[0])
        cand.append((quest_value(qp, st.level, w)[0] / max(est, 60), qid, w))
    cand.sort(key=lambda c: -c[0])
    cand = [(qid, w) for _, qid, w in cand[:int(opt('--cands', 45))]]
    # quests already in the log: their remaining stops are mandatory
    for qid, stage in st.log.items():
        qp = QP[qid]
        if stage == 'accepted':
            done_o = st.objdone.get(qid, ())
            for p, l, ws, o in qp.obj:
                if id(o) not in done_o: route.append(('buy' if o.get('buy') else 'obj', qid, p, obj_work(o, ws)))
        route.append(('turnin', qid, qp.e[0], 5))

    def cost(r):
        t, p = 0.0, pos0
        for k, qid, pt, w in r:
            t += tr.seconds(p, pt) + w; p = pt
        return t

    def proj_levels(r):
        L, out, p, t = st.level, [], pos0, 0
        for k, qid, pt, w in r:
            out.append(L)
            if k == 'turnin' and L < 60: L = min(60, L + quest_value(QP[qid], L, (0, 0, None))[1] / xpmath.XP_TO_NEXT[int(L)])
        return out

    base = cost(route)
    log_n = len(st.log)
    while cand and base < HORIZON * 60 and log_n < LOGCAP:
        best = None
        levels = proj_levels(route)
        for ci, (qid, w) in enumerate(cand):
            qp = QP[qid]
            stops = [('accept', qid, qp.s[0], 5 + danger_s(qp.q, st.level))] + [('buy' if o.get('buy') else 'obj', qid, p, obj_work(o, ws)) for p, l, ws, o in qp.obj] + [('turnin', qid, qp.e[0], 5)]
            MAPPT[qp.s[0]] = qp.s[1]; MAPPT[qp.e[0]] = qp.e[1]
            for p, l, _ws, o in qp.obj: MAPPT[p] = l
            r = list(route); lo = 0; ok = True; add = 0.0
            for sp in stops:
                bi, bc = None, math.inf
                for i in range(lo, len(r) + 1):
                    prev = r[i - 1][2] if i > 0 else pos0
                    nxt = r[i][2] if i < len(r) else None
                    c = tr.seconds(prev, sp[2]) + sp[3] + (tr.seconds(sp[2], nxt) - tr.seconds(prev, nxt) if nxt else 0)
                    if c < bc: bi, bc = i, c
                r.insert(bi, sp); lo = bi + 1; add += bc
            Lat = levels[min(lo - 1, len(levels) - 1)] if levels else st.level
            if Lat < w[0] - 0.05 or Lat > w[1]: continue
            val = quest_value(qp, max(Lat, st.level), w)[0]
            ratio = val / max(add, 30)
            lv = int(Lat)
            if ratio < MIN_VS_GRIND * xpmath.mob_xp(lv, max(1, lv - 2)) / 0.45 / 60: continue   # grinding pays better
            if best is None or ratio > best[0]: best = (ratio, ci, r, add)
        if not best: break
        _, ci, r, add = best
        route = r; base += add; cand.pop(ci); log_n += 1
    return improve(route, pos0, tr)


def improve(route, pos0, tr, rounds=3):
    """move single stops to cheaper positions while keeping accept < obj < turnin for each quest"""
    def order_ok(r):
        seen = {}
        rank = {'accept': 0, 'obj': 1, 'buy': 1, 'turnin': 2}
        for k, qid, pt, w in r:
            if k == 'dungeon': continue
            if rank[k] < seen.get(qid, -1): return False
            seen[qid] = max(seen.get(qid, -1), rank[k])
        return True

    def leg(a, b):
        return tr.seconds(a, b) if b is not None else 0.0
    for _ in range(rounds):
        improved = False
        for i in range(len(route)):
            st = route[i]
            prev = route[i - 1][2] if i > 0 else pos0
            nxt = route[i + 1][2] if i + 1 < len(route) else None
            remove_gain = leg(prev, st[2]) + leg(st[2], nxt) - leg(prev, nxt)
            r2 = route[:i] + route[i + 1:]
            best_j, best_c = None, remove_gain - 1.0
            for j in range(len(r2) + 1):
                if abs(j - i) <= 0: continue
                p = r2[j - 1][2] if j > 0 else pos0
                n = r2[j][2] if j < len(r2) else None
                c = leg(p, st[2]) + leg(st[2], n) - leg(p, n)
                if c < best_c:
                    cand = r2[:j] + [st] + r2[j:]
                    if order_ok(cand): best_j, best_c = j, c
            if best_j is not None:
                route = r2[:best_j] + [st] + r2[best_j:]; improved = True
        if not improved: break
    return route


def execute(st, QP, tr, route, upto_s, max_turnins=None):
    """walk the route until upto_s seconds elapsed (always finishing accept/turnin stops)."""
    t0 = st.t; nturn = 0
    for stop in route:
        k, qid, pt, w = stop
        if (st.t - t0 > upto_s or (max_turnins is not None and nturn >= max_turnins)) and k != 'turnin': break
        if st.level >= TO: break          # the target level is reached: the rest of the plan is not walked
        tm = tr.at(st.level)   # mounted from level 40 on, also partway through a window
        if k == 'dungeon':
            leg = tm.seconds(st.pos, pt)
            st.t += leg + w; st.pos = pt
            rx = dungeon_run_xp(qid, st.level)
            st.xp_src['dungeon'] = st.xp_src.get('dungeon', 0) + rx; st.add_xp(rx)
            names, ids = [], []
            for q2, qp2 in QP.items():
                if qp2.dungeon != qid or q2 in st.done: continue
                if qp2.start_in and q2 not in st.log and q2 in PLANNED: st.log[q2] = 'accepted'   # picked up inside
                if q2 in st.log and st.log[q2] == 'accepted':
                    st.log[q2] = 'done' if not qp2.obj or len(st.objdone.get(q2, ())) >= len(qp2.obj) else 'accepted'
                    st.dungeon_done = getattr(st, 'dungeon_done', set()); st.dungeon_done.add(q2)
                    names.append(qp2.q['name']); ids.append(int(q2))
                if qp2.end_in and st.log.get(q2) == 'done':
                    xp = xpmath.quest_xp(int(st.level), qp2.q['questLevel'] or int(st.level), qp2.q['xp']['base'])
                    st.xp_src['quest'] += xp; st.add_xp(xp); st.log.pop(q2, None); st.done.add(q2); nturn += 1
            d = DUNGEONS[qid]
            st.steps.append({'type': 'dungeon', 'id': qid, 'name': d['name'], 't': round(st.t / 60, 1), 'level': round(st.level, 2),
                             'minutes': d['runMinutes'], 'quests': names, 'questIds': ids, 'xp': round(rx),
                             'map': {k2: MAPPT.get(pt, {}).get(k2) for k2 in ('uiMap', 'x', 'y', 'zone')},
                             'at': {'continent': pt[0], 'x': round(pt[1]), 'y': round(pt[2])}})
            continue
        qp = QP[qid]; o = None
        if k == 'accept' and (qid in st.done or qid in st.log or not prereqs_met(qp, st.done, st.log)
                              or int(st.level + 1e-9) < qp.rl): continue
        if k in ('obj', 'buy') and st.log.get(qid) != 'accepted': continue
        if k == 'turnin' and st.log.get(qid) not in ('accepted', 'done'): continue
        leg = tm.seconds(st.pos, pt)
        hs_leg = (HS_CAST + tm.seconds(st.bind, pt)) if st.t >= st.hs_ready else math.inf
        how = 'travel'
        if hs_leg + 60 < leg:
            leg, how = hs_leg, 'hearth'; st.hs_ready = st.t + HS_CD
            inn = next((i for i in INNS if i['npc'] == st.bind_npc), None)
            st.steps.append({'type': 'hearth', 't': round(st.t / 60, 1), 'level': round(st.level, 2), 'town': inn['town'] if inn else None,
                             'at': {'continent': st.bind[0], 'x': round(st.bind[1]), 'y': round(st.bind[2])}})
        w = w - (1 - DANGER_REAL) * DANGER_CHARGED.get((qid, k), 0)   # only the real part of the danger charge is time spent
        st.t += leg + w; st.pos = pt
        for nd in tr.learn(pt):
            st.t += 2 * math.hypot(nd[1] - pt[1], nd[2] - pt[2]) * PATH / tm.speed
            st.steps.append({'type': 'fp', 'name': nd[5], 'id': nd[4], 'level': round(st.level, 2),
                             'at': {'continent': nd[0], 'x': round(nd[1]), 'y': round(nd[2])}})
        wb = st.want_bind
        if wb and wb['continent'] == pt[0] and math.hypot(wb['wx'] - pt[1], wb['wy'] - pt[2]) < 450:
            st.t += 2 * math.hypot(wb['wx'] - pt[1], wb['wy'] - pt[2]) * PATH / tm.speed + 15
            st.bind, st.bind_npc, st.want_bind = (wb['continent'], wb['wx'], wb['wy']), wb['npc'], None
            st.bound_at = st.t
            st.steps.append({'type': 'sethearth', 'id': wb['npc'], 'name': wb['name'], 'target': wb['name'], 'town': wb['town'], 'level': round(st.level, 2), 't': round(st.t / 60, 1),
                             'map': {'uiMap': wb['uiMap'], 'x': wb['x'], 'y': wb['y'], 'zone': wb['zone']},
                             'at': {'continent': wb['continent'], 'x': round(wb['wx']), 'y': round(wb['wy'])}})
        if k == 'accept':
            st.log[qid] = 'accepted' if (qp.obj or qp.dungeon) else 'done'
        elif k in ('obj', 'buy'):
            done_o = st.objdone.setdefault(qid, set())
            hit = next(((ob, _ws) for p, l, _ws, ob in qp.obj if p == pt and id(ob) not in done_o), None)
            o = hit[0] if hit else None
            if o is not None:
                done_o.add(id(o))
                if o.get('rep'):
                    # the farm as it is now (standing may have moved since planning): charge its real time, so time
                    # and kill XP use the same share (the planned stop time could be 15 s for hundreds of kills)
                    st.t += obj_work(o, hit[1]) - w
                kx = obj_kill_xp(o, st.level)
                if getattr(stop, 'glued', False):   # shared kills: their XP came with the stop before (counted once)
                    kx *= 1 - (stop.full - stop[3]) / max(stop.full, 1.0)
                    st.shared_s = getattr(st, 'shared_s', 0.0) + stop.full - stop[3]
                st.xp_src['kill'] += kx; st.add_xp(kx)
                r = o.get('rep')
                if r:   # the farm reached the target; the same kills cost standing with the other side
                    need = max(0, r['target'] - st.rep.get(r['faction'], 0))
                    kills = need / r['perKill'] if r['perKill'] else 0
                    st.rep[r['faction']] = max(st.rep.get(r['faction'], 0), r['target'])
                    if r['side'][0]: st.rep[r['side'][0]] = st.rep.get(r['side'][0], 0) + r['side'][1] * kills
            if len(done_o) >= len(qp.obj) and (not qp.dungeon or qid in getattr(st, 'dungeon_done', ())):
                st.log[qid] = 'done'; st.objdone.pop(qid, None)
        elif k == 'turnin':
            if st.log.get(qid) == 'accepted':  # objectives were not reached in this window: do them now
                continue
            xp = xpmath.quest_xp(int(st.level), qp.q['questLevel'] or int(st.level), qp.q['xp']['base'])
            st.xp_src['quest'] += xp; st.add_xp(xp); st.log.pop(qid, None); st.done.add(qid); nturn += 1
        row = {'type': k, 'quest': int(qid), 'name': qp.q['name'], 't': round(st.t / 60, 1), 'level': round(st.level, 2),
               'how': how, 'at': {'continent': pt[0], 'x': round(pt[1]), 'y': round(pt[2])},
               'map': {k2: MAPPT.get(pt, {}).get(k2) for k2 in ('uiMap', 'x', 'y', 'zone')}}
        if k == 'buy' and o is not None:
            row.update(item=o['buy']['item'], itemName=o['buy']['name'], count=o['buy']['count'], vendor=o.get('vendor'))
        if k == 'obj' and o is not None: row['objName'] = o.get('name')
        # the NPC the window's clickable verb targets and marks
        if k == 'accept' and (qp.s[2] or {}).get('kind', 'npc') == 'npc': row['target'] = (qp.s[2] or {}).get('name')
        elif k == 'turnin' and (qp.e[2] or {}).get('kind', 'npc') == 'npc': row['target'] = (qp.e[2] or {}).get('name')
        elif k == 'buy' and o is not None: row['target'] = o.get('vendorName')
        elif k == 'obj' and o is not None:
            if o.get('mobs'):
                ms = sorted(o['mobs'], key=lambda m: -(m.get('dropRate') or 0))
                row['target'], row['hostile'] = ';'.join(list(dict.fromkeys(m['name'] for m in ms if m.get('name')))[:3]), 1
            elif o.get('talkTo'): row['target'] = ';'.join([t['name'] for t in o['talkTo'] if t.get('name')][:3])
        st.steps.append(row)
    # bind: set hearth near the centre of the remaining plan's turn-ins when we are in a town
    return st



# ---------------------------------------------------------------- 200-quest lookahead planner (same design as the
# in-game eq_src/Router.lua PlanWindow): quests in the log compete like any other quest (no pickup); follow-ups become
# eligible once their prerequisite is planned (accept after its turn-in); the quest-log cap is kept along the route;
# projected level includes kill XP; a quest is inserted no earlier than where the plan reaches its level; a quest must
# earn MIN_VS_GRIND of grinding XP/s; value includes half the XP of follow-ups it opens; insertion is tried next to the
# NEAR_K nearest stops only.
LOOKAHEAD = int(opt('--lookahead', 200))
PLAN_CAP_S = opt('--plan-hours', 12.0) * 3600
COMMIT_TURNINS = int(opt('--commit-turnins', 40))
NEAR_K = 6
FOLLOW = {}


QPREF = {}
PLANNED = set()
DQUESTS = {}   # dungeon id -> its quest ids (built with the follow-ups)


GATED = set()  # quests whose availability depends on other quests' order (gated ones and the quests they name)


def need_level(qp, w, in_log=False):
    """projected level an accept needs: the window's low end (small slack: projections are estimates) but never
    below the quest's required level - the giver does not offer it a fraction of a level early"""
    return w[0] - 0.05 if in_log else max(w[0] - 0.05, qp.rl)


def build_followups(QP):
    QPREF.update(QP)
    for qid, qp in QP.items():
        rel = qp.block_done + qp.block_active + [x for x in (qp.need_active, qp.need_started) if x] + [a for v in qp.alt.values() for a in v]
        if rel:
            GATED.add(qid); GATED.update(rel)
    for qid, qp in QP.items():
        if qp.dungeon: DQUESTS.setdefault(qp.dungeon, []).append(qid)
    for qid, qp in QP.items():
        for p in qp.pre_all + qp.pre_any:
            FOLLOW.setdefault(p, []).append(qid)


def grind_rate(lv):
    lv = int(lv)
    return xpmath.mob_xp(lv, max(1, lv - 2)) / 0.45 / 60      # XP per second, same rate as grind()


def kill_xp_total(qp, L, skip=()):
    return sum(obj_kill_xp(o, L) for p, l, ws, o in qp.obj if id(o) not in skip)


class Stop(tuple):
    """a route stop (kind, qid, point, work seconds) that unpacks like the plain 4-tuples, plus shared-kill facts:
    names = monsters an objective stop hunts (None otherwise); glued = it doubles up with the stop before it (same
    monsters, same camp, its quest picked up before that stop), so work is only the extra; full = its own work."""
    def __new__(cls, t, names=None, full=None, glued=False):
        s = super().__new__(cls, t)
        s.names, s.full, s.glued = names, full, glued
        return s


SHARE_SECONDS = 60.0    # the two stops are at most this far apart (travel seconds); same as Router.lua
SHARE_MIN = 0.25        # a glued stop still costs at least this share of its own work (extra drops, looting)


def hunt_names(o):
    """the monsters a kill/loot objective targets (top 3 by drop rate, as the addon targets them), else None"""
    if o.get('rep') or o.get('buy') or not o.get('mobs'): return None
    ms = sorted(o['mobs'], key=lambda m: -(m.get('dropRate') or 0))
    n = frozenset(list(dict.fromkeys(m['name'] for m in ms if m.get('name')))[:3])
    return n or None


def shared_work(r, i, sp, acc, tr):
    """seconds stop sp costs at index i of r: its own work, or only the extra work when it doubles up with r[i-1]
    (acc: index of its quest's accept in r, -1 when already in the log). Returns (seconds, glued)."""
    names = getattr(sp, 'names', None)
    if not names or i - 1 <= acc: return sp[3], False
    ps = r[i - 1]
    pn = getattr(ps, 'names', None)
    if not pn or ps[1] == sp[1] or not (names & pn) or tr.seconds(ps[2], sp[2]) > SHARE_SECONDS: return sp[3], False
    w = max(15.0, SHARE_MIN * sp[3], sp[3] - (ps.full or ps[3]))
    return (w, True) if w < sp[3] else (sp[3], False)


def unglue(s):
    """a stop with its own full work again"""
    if not getattr(s, 'glued', False): return s
    return Stop((s[0], s[1], s[2], s.full), s.names)


def reglue(route, log, tr):
    """recheck every shared-kill pair after stops were removed or moved: a glued stop keeps its discount only while
    the stop before it still hunts the same monsters (and its quest is picked up before it)"""
    out, acc = [], {}
    for s in route:
        s = unglue(s)
        if s[0] == 'accept': acc[s[1]] = len(out)
        if getattr(s, 'names', None):
            a = -1 if s[1] in log else acc.get(s[1], len(out))
            w, g = shared_work(out, len(out), s, a, tr)
            if g: s = Stop((s[0], s[1], s[2], w), s.names, s[3], True)
        out.append(s)
    return out


def shared_share(route):
    """quest id -> share of its kill XP its glued stops got from the stop before them (counted once, there)"""
    work, saved = {}, {}
    for s in route:
        if s[0] == 'obj':
            full = getattr(s, 'full', None) or s[3]
            work[s[1]] = work.get(s[1], 0.0) + full
            if getattr(s, 'glued', False): saved[s[1]] = saved.get(s[1], 0.0) + full - s[3]
    return {q: v / max(work[q], 1.0) for q, v in saved.items()}


def near_positions(route, p, lo):
    n = len(route)
    if n - lo < 2 * NEAR_K + 2:
        return list(range(lo, n + 1))
    best = []
    for i in range(max(lo - 1, 0), n):
        q = route[i][2]
        if q[0] != p[0]: continue
        d = (q[1] - p[1]) ** 2 + (q[2] - p[2]) ** 2
        if len(best) < NEAR_K: best.append((d, i)); best.sort()
        elif d < best[-1][0]: best[-1] = (d, i); best.sort()
    out = {lo, n}
    for d, i in best:
        for j in (i, i + 1):
            if lo <= j <= n: out.add(j)
    return sorted(out)


def insert_stops(route, stops, pos0, tr, lo0, hi0=None):
    """cheapest insertion keeping the stops' order, from index lo0 (0-based) and, if hi0 is given, before the stop
    now at index hi0 (a dungeon run the stops must precede). A stop that doubles up with the stop before it (shared
    kills) costs only its extra work and is glued there; a glued pair is never split. Returns (route, added s,
    first, last)."""
    r = list(route); lo = lo0; add = 0.0; first = None; hi = hi0
    acc = -1
    for sp in stops:
        bi, bc, bw = None, math.inf, None
        for i in near_positions(r, sp[2], lo):
            if hi is not None and i > hi: continue
            if i < len(r) and getattr(r[i], 'glued', False): continue
            prev = r[i - 1][2] if i > 0 else pos0
            nxt = r[i][2] if i < len(r) else None
            w, g = shared_work(r, i, sp, acc, tr)
            tm = tr.at(MOUNT_LEVEL) if i >= MOUNT_AT[0] else tr   # mounted from the projected level-40 stop on
            c = tm.seconds(prev, sp[2]) + w + ((tm.seconds(sp[2], nxt) - tm.seconds(prev, nxt)) if nxt else 0)
            if c < bc: bi, bc, bw = i, c, (w if g else None)
        if bi is None or bc == math.inf: return None
        if bw is not None: sp = Stop((sp[0], sp[1], sp[2], bw), sp.names, sp[3], True)
        if sp[0] == 'accept': acc = bi
        r.insert(bi, sp); lo = bi + 1; add += bc
        if hi is not None: hi += 1
        if first is None: first = bi
    return r, add, first, lo - 1


def plan_lookahead(st, QP, tr, R, home=None, no_dungeons=False, rate_at=None, seed=None, seed_planned=None,
                   noise=0.0, rng=None):
    """no_dungeons: plan the questing-only alternative (no dungeon runs). rate_at(level): XP/s that alternative earns
    around that level - the opportunity cost a dungeon run must beat (forward-looking, from the current state).
    seed: a route to start from (cleaned of what no longer fits, then filled and extended greedily); seed_planned: its
    planned quests (dungeon quests done wholly inside a run have no stop of their own). noise: each pick is made by
    ratio x (1 + noise x random) - a randomized greedy for ruin-and-recreate (rng: random.Random)."""
    pos0 = st.pos
    route, planned = [], set()
    cap = LOGCAP
    MOUNT_AT[0] = math.inf

    def run_at(did):
        return next((i for i, x in enumerate(route) if x[0] == 'dungeon' and x[1] == did), None)

    def stops_for(qid):
        qp = QP[qid]
        s = []
        stage = st.log.get(qid)
        if stage is None and not qp.start_in: s.append(('accept', qid, qp.s[0], 5))
        if stage != 'done':
            done_o = st.objdone.get(qid, ())
            for p, l, ws, o in qp.obj:
                if id(o) not in done_o:
                    s.append(Stop(('buy' if o.get('buy') else 'obj', qid, p, obj_work(o, ws)), None if qp.dungeon else hunt_names(o)))
        if not qp.end_in: s.append(('turnin', qid, qp.e[0], 5))
        dz = 0 if qp.dungeon else danger_s(qp.q, st.level)   # walking in and out past dangerous monsters
        if dz and s:
            s[0] = Stop(s[0][:3] + (s[0][3] + dz,), getattr(s[0], 'names', None))
            DANGER_CHARGED[(qid, s[0][0])] = dz
        for p, l, ws, o in qp.obj: MAPPT[p] = l
        MAPPT[qp.s[0]] = qp.s[1]; MAPPT[qp.e[0]] = qp.e[1]
        return s

    def insert_quest(qid, frm, rt=None):
        """insert a quest; a dungeon quest needs its dungeon's run between its pickup/outside objectives and its
        turn-in (the run is shared: added with this quest if the plan has none yet). Returns (route, add, first,
        last, run_added) or None."""
        rt = route if rt is None else rt
        qp = QP[qid]
        stops = stops_for(qid)
        if not qp.dungeon or st.log.get(qid) == 'done' or qid in getattr(st, 'dungeon_done', ()):   # run already done
            res = insert_stops(rt, stops, pos0, tr, frm)
            return res + (False,) if res else None
        before = [x for x in stops if x[0] != 'turnin']; after = [x for x in stops if x[0] == 'turnin']
        k = next((i for i, x in enumerate(rt) if x[0] == 'dungeon' and x[1] == qp.dungeon), None)
        if k is None:
            dp = dungeon_point(qp.dungeon); MAPPT[dp[0]] = dp[1]
            run = ('dungeon', qp.dungeon, dp[0], DUNGEONS[qp.dungeon]['runMinutes'] * 60)
            res = insert_stops(rt, before + [run] + after, pos0, tr, frm)
            return res + (True,) if res else None
        best = None
        # (A) join the run where it is
        if not (k < frm and before):
            r1 = insert_stops(rt, before, pos0, tr, frm, k) if before else (list(rt), 0.0, k, k)
            if r1:
                r, add1, first, _ = r1
                k2 = next(i for i, x in enumerate(r) if x[0] == 'dungeon' and x[1] == qp.dungeon)
                r2 = insert_stops(r, after, pos0, tr, k2 + 1) if after else (r, 0.0, k2, k2)
                if r2:
                    best = (r2[0], add1 + r2[1], first if before else k2, r2[3])
        # (B) move the run later: after this quest's pickups and every planned pickup for this dungeon, before every
        # planned turn-in for it
        if before:
            run = rt[k]
            prev = rt[k - 1][2] if k > 0 else pos0
            nxt = rt[k + 1][2] if k + 1 < len(rt) else None
            gain = tr.seconds(prev, run[2]) + run[3] + ((tr.seconds(run[2], nxt) - tr.seconds(prev, nxt)) if nxt else 0)
            r0 = rt[:k] + rt[k + 1:]
            r1 = insert_stops(r0, before, pos0, tr, frm)
            if r1:
                rr, add1, first, last1 = r1
                lo, hi = last1 + 1, len(rr)
                for i, x in enumerate(rr):
                    if x[0] != 'dungeon' and x[1] != qid and x[1] in QP and QP[x[1]].dungeon == qp.dungeon:
                        if x[0] == 'turnin': hi = min(hi, i)
                        else: lo = max(lo, i + 1)
                if lo <= hi:
                    r2 = insert_stops(rr, [run], pos0, tr, lo, hi)
                    if r2:
                        rr2, add2, kr, _ = r2
                        r3 = insert_stops(rr2, after, pos0, tr, kr + 1) if after else (rr2, 0.0, kr, kr)
                        if r3:
                            addB = add1 + add2 + r3[1] - gain
                            if best is None or addB < best[1]: best = (r3[0], addB, first, r3[3])
        if best is None: return None
        return best[0], max(best[1], 0.0), best[2], best[3], False

    def scan():
        L, used = st.level, len(st.log)
        levels, turn_at, mx = [], {}, used
        shared = shared_share(route)
        MOUNT_AT[0] = math.inf
        for i, (k, qid, pt, w) in enumerate(route):
            levels.append(L)
            if MOUNT_AT[0] == math.inf and L >= MOUNT_LEVEL: MOUNT_AT[0] = i
            if k == 'dungeon':
                if L < 60: L = min(60.0, L + dungeon_run_xp(qid, L) / xpmath.XP_TO_NEXT[int(L)])
                for q2 in planned:
                    qp2 = QP[q2]
                    if qp2.dungeon == qid and qp2.end_in and L < 60:
                        L = min(60.0, L + quest_value(qp2, L, (0, 0, None))[1] / xpmath.XP_TO_NEXT[int(L)])
                    if qp2.dungeon == qid and qp2.end_in: turn_at[q2] = i
                continue
            if k == 'accept': used += 1
            elif k == 'turnin':
                qp = QP[qid]
                kills = 0 if st.log.get(qid) == 'done' else kill_xp_total(qp, L, st.objdone.get(qid, ())) * (1 - shared.get(qid, 0))
                if L < 60:
                    L = min(60.0, L + (quest_value(qp, L, (0, 0, None))[1] + kills) / xpmath.XP_TO_NEXT[int(L)])
                turn_at[qid] = i; used -= 1
            mx = max(mx, used)
        levels.append(L)
        return levels, turn_at, mx

    def log_fits(r):
        used = len(st.log)
        for k, qid, pt, w in r:
            if k == 'dungeon': continue
            if k == 'accept':
                used += 1
                if used > cap: return False
            elif k == 'turnin': used -= 1
        return True

    def prereqs_planned(qp, turn_at):
        after = -1
        for p in qp.pre_all:
            if p in st.done or any(a in st.done for a in qp.alt.get(p, ())): continue
            ts = [turn_at[a] for a in [p] + qp.alt.get(p, []) if a in turn_at]
            if not ts: return None
            after = max(after, min(ts))
        if qp.pre_any:
            best = None
            for p in qp.pre_any:
                if p in st.done: best = -1; break
                if p in turn_at and (best is None or turn_at[p] < best): best = turn_at[p]
            if best is None: return None
            after = max(after, best)
        if any(x in st.done or x in turn_at for x in qp.excl): return None
        if any(x in st.done for x in qp.block_done): return None        # closed for good (Questie's IsDoable)
        if qp.need_active and qp.need_active not in st.log and qp.need_active not in turn_at: return None
        if qp.need_started and not (qp.need_started in st.done or qp.need_started in st.log or qp.need_started in turn_at):
            return None
        return after

    def window_for(qid):
        qp = QP[qid]
        if qp.dungeon and (st.log.get(qid) == 'done' or qid in getattr(st, 'dungeon_done', ())):
            return (0, 99, None)          # the run is behind us: only the turn-in is left, at any level
        if qp.dungeon:
            # group content: the quest's monsters (the bosses it needs included) up to DUNGEON_ABOVE levels above us,
            # and not grey; quests with no monster data use the dungeon's monsters
            fl, fh = qp.q['fightLevels'] or [None, None]
            if fh is None:   # objectives inside with no monster data: the dungeon's published range (bosses at the top)
                fl, fh = DUNGEONS[qp.dungeon]['levels']
            lo = max(fh - DUNGEON_ABOVE, qp.q['requiredLevel'] or 1)
            hi = fl + R['below']
            return (lo, hi, fl) if lo <= hi else None
        if qid in st.log:
            w = window(qp.q, R)
            return (w[0], 99, w[2]) if w else None     # in the log: grey is fine (costs value only)
        if home is not None and not all(z in home for z in quest_zones(qp)): return None
        return window(qp.q, R)

    def value(qid, L, w, run_added=False):
        qp = QP[qid]
        if qp.dungeon:
            if qid in st.log and st.log[qid] == 'done':
                return xpmath.quest_xp(int(L), qp.q['questLevel'] or int(L), qp.q['xp']['base'])
            return quest_value(qp, L, (0, 0, None))[1] + (dungeon_run_xp(qp.dungeon, L) if run_added else 0)
        if qid in st.log:
            xp = xpmath.quest_xp(int(L), qp.q['questLevel'] or int(L), qp.q['xp']['base'])
            return xp + (0 if st.log[qid] == 'done' else kill_xp_total(qp, L, st.objdone.get(qid, ())))
        v = quest_value(qp, L, w)[0]
        for f in FOLLOW.get(qid, ()):
            if f not in st.done:
                fq = QP[f].q
                v += 0.5 * xpmath.quest_xp(int(L), fq['questLevel'] or int(L), fq['xp']['base'])
        return v

    def shared_cut(qid, r, first, last, L):
        """kill XP of this quest's glued stops: it is earned with the stop they double up with (counted there)"""
        work = saved = 0.0
        for s in r[first:last + 1]:
            if s[1] == qid and s[0] == 'obj':
                work += getattr(s, 'full', None) or s[3]
                if getattr(s, 'glued', False): saved += s.full - s[3]
        if not saved: return 0.0
        return kill_xp_total(QP[qid], L, st.objdone.get(qid, ())) * saved / max(work, 1.0)

    def rescore(levels, turn_at):
        Lend = levels[-1]
        step = max(1, len(route) // 12)
        anchors = [pos0] + [route[k][2] for k in range(0, len(route), step)]
        cand = []
        for qid, qp in QP.items():
            if qid in planned or qid in st.done: continue
            w = window_for(qid)
            if not w: continue
            if qid not in st.log:
                if prereqs_planned(qp, turn_at) is None: continue
                if not rep_ok(qp.q, st): continue          # standing needed to pick it up (Bloodsail, Argent Dawn...)
                if w[0] > Lend + 1.0 or w[1] < st.level: continue
            target = qp.e[0] if qid in st.log else qp.s[0]
            near = min(tr.seconds(a, target) for a in anchors)
            cand.append((value(qid, st.level, w) / max(near + qp.work, 60), qid))
        cand.sort(reverse=True)
        return [qid for _, qid in cand[:60]]

    base = 0.0
    if seed is not None:
        # start from a given route (ruin-and-recreate, or a repaired cached route): drop the quests that no longer fit
        # here - done, outside the rules/region, prerequisites not before their pickup, picked up below their level -
        # until everything left fits, then let the greedy loop below fill the gaps and extend it
        route = reglue(list(seed), st.log, tr)
        for _ in range(20):
            levels, turn_at, _mx = scan()
            first, acc = {}, {}
            for i, s in enumerate(route):
                if s[0] == 'dungeon': continue
                first.setdefault(s[1], i)
                if s[0] == 'accept': acc[s[1]] = i
            bad = set()
            for q, i0 in first.items():
                qp = QP.get(q)
                if qp is None or q in st.done or (no_dungeons and qp.dungeon): bad.add(q); continue
                w = window_for(q)
                if not w: bad.add(q); continue
                if q not in st.log:
                    if (q not in acc and not qp.start_in) or not rep_ok(qp.q, st): bad.add(q); continue
                    after = prereqs_planned(qp, turn_at)
                    if after is None or (q in acc and acc[q] <= after): bad.add(q); continue
                if levels[i0] < need_level(qp, w, q in st.log) or levels[i0] > w[1]: bad.add(q)
            if not bad and not log_fits(route):      # the quest log overflows: give up the last pickup
                bad.add(max(acc, key=acc.get))
            if not bad and not route_ok(route, st.done, st.log, set(first)):   # a gated quest is not offered there
                g = [q for q in first if q in GATED]
                if g: bad.add(max(g, key=lambda q: first[q]))
            if not bad: break
            route = [s for s in route if s[0] == 'dungeon' or s[1] not in bad]
            alive = {QP[s[1]].dungeon for s in route if s[0] != 'dungeon' and s[1] in QP}
            route = reglue([s for s in route if s[0] != 'dungeon' or s[1] in alive], st.log, tr)
        planned = {s[1] for s in route if s[0] != 'dungeon'}
        runs = {s[1] for s in route if s[0] == 'dungeon'}
        planned |= {q for q in (seed_planned or ()) if q in QP and QP[q].dungeon in runs and q not in st.done}
        p = pos0
        for s in route: base += tr.seconds(p, s[2]) + s[3]; p = s[2]
    levels, turn_at, mx = scan()
    shortlist = rescore(levels, turn_at)
    since = 0
    def start_index(qid, levels, turn_at):
        """(window, first index the quest may start at) or None"""
        qp = QP[qid]
        if no_dungeons and qp.dungeon and st.log.get(qid) != 'done' and qid not in getattr(st, 'dungeon_done', ()):
            return None
        w = window_for(qid)
        if not w: return None
        after = -1 if qid in st.log else prereqs_planned(qp, turn_at)
        if after is None: return None
        frm = after + 1
        need = need_level(qp, w, qid in st.log)
        if levels[min(frm, len(levels) - 1)] < need:
            frm = next((i for i in range(after + 1, len(levels)) if levels[i] >= need), None)
            if frm is None: return None
        return w, frm

    def bundle(did, levels, turn_at):
        """every eligible quest of a dungeon with no run planned yet, inserted together with one run (richest first).
        Judging the first quest alone made it pay the whole run with its own XP, though the others ride along almost
        free. Returns (ratio, qids, route, add) or None."""
        qs = [q for q, qp in QP.items() if qp.dungeon == did and q not in planned and q not in st.done]
        qs.sort(key=lambda q: -(QP[q].q['xp']['base'] or 0))
        rt, add, val, got, first_at = route, 0.0, 0.0, [], None
        for q in qs:
            si = start_index(q, levels, turn_at)
            if not si: continue
            w, frm = si
            res = insert_quest(q, frm, rt)
            if not res: continue
            r, a, first, last, run_added = res
            if first is None: first = frm
            at = levels[min(first, len(levels) - 1)]
            if at < need_level(QP[q], w, q in st.log) or at > w[1]: continue
            if q not in st.log and not log_fits(r): continue
            if q in GATED and not route_ok(r, st.done, st.log, planned | set(got) | {q}): continue
            rt, add = r, add + a; got.append(q)
            val += value(q, max(at, st.level), w, run_added)
            first_at = at if first_at is None else first_at
        if os.environ.get('RDEBUG_D') and str(did) == os.environ['RDEBUG_D']:
            print('BUNDLE', DUNGEONS[did]['name'], 'L%.1f' % st.level, 'quests', len(got), 'of', len(qs), 'value', round(val),
                  'add min', round(add / 60), 'ratio %.2f' % (val / max(add, 30)), 'pace %.2f' % avg_rate(first_at or st.level),
                  'floor %.2f' % (MIN_VS_GRIND * grind_rate(first_at or st.level)))
        if not got: return None
        ratio = val / max(add, 30)
        if ratio < MIN_VS_GRIND * grind_rate(first_at): return None
        if ratio < OPP_COST * avg_rate(first_at): return None   # a run must beat questing at that level
        return ratio, got, rt, add

    def avg_rate(lv=None):
        # opportunity cost of a run: what the questing-only plan from this same state earns per second at that level
        return rate_at(lv if lv is not None else st.level) if rate_at else 0.0

    plan_value = [0.0]
    while len(planned) < LOOKAHEAD and base < PLAN_CAP_S:
        best = None
        roomy = mx < cap
        if DUNGEONS and not no_dungeons:   # each dungeon without a run: all its eligible quests + one run, judged together
            open_runs = {x[1] for x in route if x[0] == 'dungeon'}
            # every dungeon with a quest that fits the plan's level span (not only those in the shortlist: distant
            # quest givers rarely make it there, though the bundle as a whole can pay well)
            span = set()
            for did, qs in DQUESTS.items():
                if did in open_runs: continue
                for q in qs:
                    if q in planned or q in st.done: continue
                    w = window_for(q)
                    if w and w[0] <= levels[-1] + 1 and w[1] >= st.level: span.add(did); break
            for did in span:
                b = bundle(did, levels, turn_at)
                if b:
                    rk = b[0] * (1 + noise * rng.random()) if noise else b[0]
                    if best is None or rk > best[4]: best = (b[0], b[1], b[2], b[3], rk)
        committed = [QP[x] for x in list(st.done) + list(st.log) + list(planned) if x in QP]
        for qid in shortlist:
            if qid in planned: continue
            qp = QP[qid]
            if qid not in st.log and rep_conflict(qp, committed): continue
            si = start_index(qid, levels, turn_at)
            if not si: continue
            w, frm = si
            res = insert_quest(qid, frm)
            if not res: continue
            r, add, first, last, run_added = res
            if first is None: first = frm
            if qid not in st.log and not roomy and not log_fits(r): continue
            at = levels[min(first, len(levels) - 1)]
            if at < need_level(qp, w, qid in st.log) or at > w[1]: continue
            if qid in GATED and not route_ok(r, st.done, st.log, planned | {qid}): continue   # offered at its accept?
            ratio = (value(qid, max(at, st.level), w, run_added) - shared_cut(qid, r, first, last, max(at, st.level))) / max(add, 30)
            if ratio < MIN_VS_GRIND * grind_rate(at): continue
            if run_added and ratio < OPP_COST * avg_rate(at): continue   # adding a run: opportunity cost
            rk = ratio * (1 + noise * rng.random()) if noise else ratio
            if best is None or rk > best[4]: best = (ratio, qid, r, add, rk)
        if best is None:
            if since == 0: break
            shortlist = rescore(levels, turn_at); since = 0
            continue
        ratio_b, qid, route, add = best[:4]
        for q in (qid if isinstance(qid, list) else [qid]): planned.add(q)
        plan_value[0] += ratio_b * max(add, 30)
        base += add
        levels, turn_at, mx = scan()
        since += 1
        if since >= 10: shortlist = rescore(levels, turn_at); since = 0
    dropped = [q for q in st.log if q not in planned]
    PLANNED.clear(); PLANNED.update(planned)
    MOUNT_AT[0] = math.inf
    return reglue(improve_head(route, pos0, tr, ok=lambda r: route_ok(r, st.done, st.log, planned)), st.log, tr), dropped


def play(st, QP, tr, route):
    """play a plan from the current state the way execute() does - each leg by the faster of travel and the
    hearthstone (off cooldown), work time (only the real share of a danger charge), kill XP at each objective stop
    (a glued stop's shared kills once), quest XP at turn-ins, run XP at dungeon stops. Returns the cumulative
    [(seconds, xp)] after each stop."""
    L, t, pos = st.level, 0.0, st.pos
    hs_ready, bind = st.hs_ready - st.t, st.bind
    xp, out = 0.0, []
    used = {}
    for stop in route:
        k, qid, pt, w = stop
        tm = tr.at(L)   # mounted once the projected level reaches 40
        leg = tm.seconds(pos, pt)
        if t >= hs_ready:
            h = HS_CAST + tm.seconds(bind, pt)
            if h + 60 < leg: leg, hs_ready = h, t + HS_CD
        w = w - (1 - DANGER_REAL) * DANGER_CHARGED.get((qid, k), 0)
        t += leg + w; pos = pt; dxp = 0.0
        if k in ('obj', 'buy') and qid in QP and st.log.get(qid) != 'done':
            u = used.setdefault(qid, set(st.objdone.get(qid, ())))
            o = next((ob for p, l, _ws, ob in QP[qid].obj if p == pt and id(ob) not in u), None)
            if o is not None:
                u.add(id(o))
                dxp = obj_kill_xp(o, L)
                if getattr(stop, 'glued', False): dxp *= 1 - (stop.full - stop[3]) / max(stop.full, 1.0)
        elif k == 'turnin' and qid in QP:
            dxp = quest_value(QP[qid], L, (0, 0, None))[1]
        elif k == 'dungeon':
            dxp = dungeon_run_xp(qid, L)
            dxp += sum(quest_value(QP[q2], L, (0, 0, None))[1] for q2 in PLANNED if QP[q2].dungeon == qid and QP[q2].end_in)
        xp += dxp
        if L < 60 and dxp: L = level_after(L, dxp)
        out.append((t, xp))
    return out


def xp_at(curve, T):
    """XP a played plan has earned by time T (linear inside a stop)"""
    prev = (0.0, 0.0)
    for t, x in curve:
        if t >= T:
            return prev[1] + (x - prev[1]) * ((T - prev[0]) / (t - prev[0]) if t > prev[0] else 1)
        prev = (t, x)
    return prev[1]


def rate_profile(st, QP, tr, route):
    """the questing alternative's XP per second over its whole lookahead, played (see play())"""
    c = play(st, QP, tr, route)
    overall = c[-1][1] / c[-1][0] if c and c[-1][0] > 0 else 0.0
    return lambda x: overall


# ---------------------------------------------------------------- ruin and recreate (large neighbourhood search)
# Greedy insertion commits early and never takes a choice back. Ruin-and-recreate does: take a related group of quests
# out of the plan (around one spot, one stretch, or a random few from the part about to be walked), let the
# randomized greedy fill the gap again from that seed, and keep the result only if it projects more XP. Scored
# forward only: the plan is played from the current state (play()) and judged by the XP it has earned SCORE_H hours
# ahead (a plan that ends sooner is followed by grinding at the level it ends on). No past pace enters.
LNS_ITERS = int(opt('--lns', 0))
RNG = random.Random(f'{FAC}-{RACE}-{INCLUDE_DUNGEONS}')   # reproducible builds
SCORE_H = opt('--score-hours', 6.0)
LNS_LOG = '--lns-log' in args
LAST_KW = {}     # how plan_pair built the plan it returned (no_dungeons / rate_at): recreate plans the same way
LNS_STATS = {'iters': 0, 'kept': 0, 'gain': 0.0, 'windows': 0, 'cpu': 0.0}


def level_after(L, xp):
    while xp > 0 and L < 60:
        lv = int(L); need = xpmath.XP_TO_NEXT[lv] * (1 - (L - lv))
        if xp >= need: xp -= need; L = lv + 1.0
        else: L += xp / xpmath.XP_TO_NEXT[lv]; xp = 0
    return L


def score_route(st, QP, tr, route, planned):
    """projected XP SCORE_H hours ahead when this plan is played from the current state"""
    keep = set(PLANNED); PLANNED.clear(); PLANNED.update(planned)
    c = play(st, QP, tr, route)
    PLANNED.clear(); PLANNED.update(keep)
    T = SCORE_H * 3600
    if not c: return grind_rate(st.level) * T
    x = xp_at(c, T)
    if c[-1][0] < T: x += grind_rate(level_after(st.level, c[-1][1])) * (T - c[-1][0])
    return x


def ruin_pick(route, rng):
    """the quests to take out: around one stop, one stretch of the route, or a random few - all from the head (the
    part about to be walked: up to twice the turn-ins a window commits). Dungeon quests stay (their run binds them)."""
    n_turn, head = 0, len(route)
    for i, s in enumerate(route):
        if s[0] == 'turnin':
            n_turn += 1
            if n_turn >= 2 * COMMIT_TURNINS: head = i + 1; break
    head = max(min(head, len(route)), min(len(route), 20))
    movable = lambda s: s[0] != 'dungeon' and s[1] in QPREF and not QPREF[s[1]].dungeon
    if head == 0: return set()
    i0 = rng.randrange(head)
    mode = rng.random()
    if mode < 0.4:      # around one spot
        c = route[i0][2]; rad = rng.choice((250.0, 500.0, 900.0))
        near = sorted((math.hypot(s[2][1] - c[1], s[2][2] - c[2]), s[1]) for s in route[:head]
                      if movable(s) and s[2][0] == c[0] and math.hypot(s[2][1] - c[1], s[2][2] - c[2]) <= rad)
        out = []
        for _, q in near:
            if q not in out: out.append(q)
        return set(out[:rng.randint(4, 20)])
    if mode < 0.75:     # one stretch
        return {s[1] for s in route[i0:i0 + rng.randint(6, 30)] if movable(s)}
    qs = list(dict.fromkeys(s[1] for s in route[:head] if movable(s)))   # a random few
    return set(rng.sample(qs, min(len(qs), rng.randint(3, 12))))


def lns(st, QP, tr, R, home, route, planned, kw, rng):
    t0 = time.time()
    best_r, best_p = route, set(planned)
    best_s = s0 = score_route(st, QP, tr, route, best_p)
    kept = 0
    for _ in range(LNS_ITERS):
        out = ruin_pick(best_r, rng)
        if not out: continue
        seed = [s for s in best_r if s[0] == 'dungeon' or s[1] not in out]
        noise = rng.choice((0.0, 0.05, 0.15, 0.3))
        r, _drop = plan_lookahead(st, QP, tr, R, home, seed=seed, seed_planned=best_p - out, noise=noise, rng=rng, **kw)
        p = set(PLANNED)
        sc = score_route(st, QP, tr, r, p)
        if sc > best_s + 1e-6: best_r, best_p, best_s = r, p, sc; kept += 1
    PLANNED.clear(); PLANNED.update(best_p)
    dt = time.time() - t0
    LNS_STATS['iters'] += LNS_ITERS; LNS_STATS['kept'] += kept; LNS_STATS['windows'] += 1
    LNS_STATS['gain'] += best_s - s0; LNS_STATS['cpu'] += dt
    if LNS_LOG:
        print('LNS L%.1f: %.0f -> %.0f XP in %.0f h ahead (%+.2f%%), %d of %d kept, %.1fs'
              % (st.level, s0, best_s, SCORE_H, 100 * (best_s - s0) / max(s0, 1), kept, LNS_ITERS, dt), flush=True)
    return best_r, best_p


def plan_pair(st, QP, tr, R, home):
    """With dungeons: plan the questing-only alternative from this state, then a plan with dungeon runs allowed (each
    run must beat the alternative's rate), then play both forward and keep the one that has earned more XP by the time
    the shorter one ends - a run displaces the rest of the plan, which a per-second bar alone does not see. With no
    questing alternative, the plan with runs must beat grinding. Forward-looking: no past pace is used."""
    LAST_KW.clear()
    if not DUNGEONS:
        return plan_lookahead(st, QP, tr, R, home)
    base, bdrop = plan_lookahead(st, QP, tr, R, home, no_dungeons=True)
    base_planned = set(PLANNED)
    rate = rate_profile(st, QP, tr, base) if base else (lambda x: grind_rate(x))
    route, drop = plan_lookahead(st, QP, tr, R, home, rate_at=rate)
    LAST_KW['rate_at'] = rate
    if not any(x[0] == 'dungeon' for x in route):
        return route, drop
    ca = play(st, QP, tr, route)
    if base:
        cb_planned = set(PLANNED); PLANNED.clear(); PLANNED.update(base_planned)
        cb = play(st, QP, tr, base)
        PLANNED.clear(); PLANNED.update(cb_planned)
        T = min(ca[-1][0], cb[-1][0])
        if xp_at(ca, T) >= xp_at(cb, T):
            return route, drop
        PLANNED.clear(); PLANNED.update(base_planned)
        LAST_KW.clear(); LAST_KW['no_dungeons'] = True
        return base, bdrop
    if ca and ca[-1][1] / max(ca[-1][0], 1) >= grind_rate(st.level):
        return route, drop
    PLANNED.clear(); PLANNED.update(base_planned)
    LAST_KW.clear(); LAST_KW['no_dungeons'] = True
    return base, bdrop


def improve_head(route, pos0, tr, n=150, rounds=2, ok=None):
    """relocate single stops among the first n (the part about to be walked), precedence kept"""
    rank = {'accept': 0, 'obj': 1, 'buy': 1, 'turnin': 2}

    def order_ok(r):
        seen = {}
        for k, qid, pt, w in r:
            if k == 'dungeon': continue
            if rank[k] < seen.get(qid, -1): return False
            seen[qid] = max(seen.get(qid, -1), rank[k])
        return True

    def leg(a, b): return tr.seconds(a, b) if b is not None else 0.0
    for _ in range(rounds):
        improved = False
        for i in range(min(len(route), n)):
            s = route[i]
            if s[0] == 'dungeon' or (s[1] in QPREF and QPREF[s[1]].dungeon): continue   # keep run order constraints
            # a shared-kill pair stays where insertion put it (moving either stop would lose the discount)
            if (getattr(s, 'glued', False) or (i + 1 < len(route) and getattr(route[i + 1], 'glued', False))): continue
            prev = route[i - 1][2] if i > 0 else pos0
            nxt = route[i + 1][2] if i + 1 < len(route) else None
            gain = leg(prev, s[2]) + leg(s[2], nxt) - leg(prev, nxt)
            r2 = route[:i] + route[i + 1:]
            bj, bc = None, gain - 1.0
            runs = [x for x, y in enumerate(r2) if y[0] == 'dungeon']
            for j in near_positions(r2, s[2], 0):
                if j > n or (j < len(r2) and getattr(r2[j], 'glued', False)): continue
                p = r2[j - 1][2] if j > 0 else pos0
                q = r2[j][2] if j < len(r2) else None
                c = leg(p, s[2]) + leg(s[2], q) - leg(p, q)
                if c < bc and order_ok(r2[:j] + [s] + r2[j:]) and (ok is None or ok(r2[:j] + [s] + r2[j:])): bj, bc = j, c
            if bj is not None: route = r2[:bj] + [s] + r2[bj:]; improved = True
        if not improved: break
    return route


INNS = [i for i in ZG.get('inns', []) if FAC in (i.get('faction') or '') and i.get('wx') is not None]   # unplaced: no world pos offline


def nearest_inn(p, radius=450):
    best, bd = None, radius
    for i in INNS:
        if i['continent'] != p[0]: continue
        d = math.hypot(i['wx'] - p[1], i['wy'] - p[2])
        if d < bd: best, bd = i, d
    return best


def maybe_bind(st, route, tr):
    """set the hearthstone at the inn of the town the plan keeps coming back to (>= 3 stops near it, and not the current bind)"""
    from collections import Counter
    c = Counter()
    for k, qid, pt, w in route[:60]:
        inn = nearest_inn(pt)
        if inn: c[inn['npc']] += 1
    if not c: return
    npc, n = c.most_common(1)[0]
    if n < 4 or npc == st.bind_npc: return
    if st.t - getattr(st, 'bound_at', -1e9) < 45 * 60 and n < 8: return   # hysteresis: don't flip binds every window
    inn = next(i for i in INNS if i['npc'] == npc)
    st.want_bind = inn


def grind(st, tr, minutes=6):
    lv = int(st.level)
    per = xpmath.mob_xp(lv, max(1, lv - 2))
    st.xp_src['grind'] += per * minutes / 0.45; st.add_xp(per * minutes / 0.45); st.t += minutes * 60; st.grind_s += minutes * 60
    if st.steps and st.steps[-1]['type'] == 'grind':
        st.steps[-1]['minutes'] += minutes; st.steps[-1]['levelTo'] = round(st.level, 2)
    else:
        st.steps.append({'type': 'grind', 'level': round(st.level, 2), 'minutes': minutes, 'mobLevel': lv - 2})


def main():
    t0 = time.time()
    QP = {}
    for qid, q in Q.items():
        if not eligible_static(q): continue
        qp = QuestPlan(qid, q)
        if qp.ok(): QP[qid] = qp
    build_followups(QP)
    tr = Travel(); tr.rebuild()
    st = State(); CUR["st"] = st
    tr.learn(st.pos)
    stuck = 0
    it = 0
    while st.level < TO:
        it += 1
        if os.environ.get('RDEBUG') and it % 25 == 0: print('it', it, round(st.level, 2), round(st.t / 60), len(st.done), len(st.log), {q: (QP[q].q['name'], v, len(QP[q].obj), len(st.objdone.get(q, ()))) for q, v in st.log.items()}, flush=True)
        if st.level >= 40 and tr.speed != MOUNT40: tr.speed = MOUNT40; tr.rebuild()
        route = []
        # rule ladder. Below HOME_UNTIL the whole ladder runs inside the safe region first (a level-3 character does
        # not cross the Barrens or take a zeppelin for quests), then the whole world.
        regions = [None]
        if st.level < HOME_UNTIL:
            here = (MAPPT.get(st.pos) or {}).get('zone') or START[RACE][0]
            regions = [safe_region(here, st.level), None]
        dropped = []
        for home in regions:
            for R in LADDER:
                route, dropped = plan_pair(st, QP, tr, R, home)
                if route: break
            if route: break
        if route and LNS_ITERS:
            route, kept = lns(st, QP, tr, R, home, route, set(PLANNED), dict(LAST_KW), RNG)
            dropped = [q for q in st.log if q not in kept]
        if os.environ.get('RTRACE') and os.environ['RTRACE'] in st.log:
            q = os.environ['RTRACE']
            print('TRACE', round(st.level, 2), round(st.t / 60), q, st.log.get(q), 'dropped' if q in dropped else 'planned',
                  [x[0] for x in route if x[1] == q], 'dungeon_done' if q in getattr(st, 'dungeon_done', ()) else '')
        for qid in dropped:          # log quests the plan does not use: abandoned (a step: the player must drop it too -
            # a quest left in the log can close others, e.g. a breadcrumb keeps its target from being offered)
            if qid in st.log:
                st.steps.append({'type': 'abandon', 'quest': int(qid), 'name': QP[qid].q['name'] if qid in QP else '',
                                 't': round(st.t / 60, 1), 'level': round(st.level, 2)})
            st.log.pop(qid, None); st.objdone.pop(qid, None)
        if not route:
            grind(st, tr); stuck += 1
            if stuck > 400: break
            continue
        stuck = 0
        maybe_bind(st, route, tr)
        sig = (len(st.done), tuple(sorted(st.log.items())), round(st.t))
        if os.environ.get('RPROF'):
            _t0, _x0 = st.t, getattr(st, 'xp_total', 0.0)
            _pts = []; _L, _pos = st.level, st.pos; _tt = 0.0; _xx = 0.0; _n = 0
            for k, qid, pt, w in route:
                _tt += tr.seconds(_pos, pt) + w; _pos = pt
                if k == 'turnin' and qid in QP:
                    _xx += quest_value(QP[qid], _L, (0, 0, None))[1] + kill_xp_total(QP[qid], _L, st.objdone.get(qid, ())); _n += 1
                if _n >= COMMIT_TURNINS: break
        if os.environ.get('RCHECK'):
            _c = play(st, QP, tr, route); _t0, _x0 = st.t, getattr(st, 'xp_total', 0.0)
        execute(st, QP, tr, route, math.inf, COMMIT_TURNINS)
        if os.environ.get('RCHECK'):
            _dt, _dx = st.t - _t0, getattr(st, 'xp_total', 0.0) - _x0
            print('RCHECK L%.1f walked %.0f min: executed %.0f XP, play() said %.0f (%+.1f%%)' % (st.level, _dt / 60, _dx, xp_at(_c, _dt), 100 * (xp_at(_c, _dt) - _dx) / max(_dx, 1)))
        if os.environ.get('RPROF'):
            print('PROF L%.1f planned %.2f XP/s (%d min) | executed %.2f XP/s (%d min)' % (
                st.level, _xx / max(_tt, 1), _tt / 60, (st.xp_total - _x0) / max(st.t - _t0, 1), (st.t - _t0) / 60))
        if (len(st.done), tuple(sorted(st.log.items())), round(st.t)) == sig:
            execute(st, QP, tr, route, math.inf)
        if (len(st.done), tuple(sorted(st.log.items())), round(st.t)) == sig:
            if os.environ.get('RDEBUG'): print('STALL', round(st.level, 2), st.log, route[:6])
            # drop stuck log entries (unreachable objectives) and grind a little
            for qid in list(st.log): st.log.pop(qid); st.done.add(qid)
            grind(st, tr, 3)
    out = {'faction': FAC, 'race': RACE, 'class': CLASS, 'rules': RULES, 'dungeons': INCLUDE_DUNGEONS, 'toLevel': TO, 'hours': round(st.t / 3600, 2),
           'grindMinutes': round(st.grind_s / 60), 'xpSources': {k: round(v) for k, v in st.xp_src.items()}, 'quests': len(st.done), 'steps': st.steps}
    path = os.path.join(ROOT, 'data', f'route_{FAC}_{RACE}{"_D" if INCLUDE_DUNGEONS else ""}{OUT_SUFFIX}.json')
    json.dump(out, open(path, 'w'), indent=0)
    lv_t = {}
    for s in st.steps:
        if 't' in s: lv_t.setdefault(int(s['level']), s['t'])
    print(f"reached {st.level:.2f} in {st.t / 3600:.1f} h, quests {len(st.done)}, grind {st.grind_s / 60:.0f} min, steps {len(st.steps)}, cpu {time.time() - t0:.0f}s")
    print('xp sources:', {k: round(v) for k, v in st.xp_src.items()}, '| shared kills saved %.0f min' % (getattr(st, 'shared_s', 0) / 60))
    if LNS_ITERS:
        print('ruin-and-recreate: %d windows, %d iterations, %d kept, +%.0f XP projected, %.0fs' % (
            LNS_STATS['windows'], LNS_STATS['iters'], LNS_STATS['kept'], LNS_STATS['gain'], LNS_STATS['cpu']))
    print('hours at each level:', {k: round(v / 60, 1) for k, v in sorted(lv_t.items())})
    print('wrote', path)


if __name__ == '__main__':
    main()
