"""Build the routing master table: data/questdb.json (full) + data/questdb.csv (one row per quest, for review).

Per quest: level/requirements (faction, races, classes, reputation, skill, spell, max level), chain links
(prereqs any/all, exclusive, breadcrumbs, next, parent/child), start/end givers with every spawn (zone name,
map %, world yards) and patrol paths, objectives (kind, target, level, rank, count, drop rate, kills
needed, location clusters), monsters near the objectives that will attack (hostility from FactionTemplate
EnemyGroup), items (provided, required, buyable with vendor locations, rewards), XP + level, flags
(repeatable, dungeon, escort, timed, event, item-started, elite), and a time estimate.

Sources: QuestieDB Forever (quests/npcs/objects/items, factionTemplate, wowhead drop rates), the level, XP and
objective counts read by hand from every quest's Wowhead Forever page (data/quest_xp.json, data/quest_counts.json),
ShortestPathForever zone bounds. XP at a given player level: xpmath.quest_xp (Forever formula).
"""
import csv, json, math, os, re, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb, xpmath, luatable

ROOT = qdb.ROOT
SUP = os.path.join(qdb.QDB, 'support', 'Forever')
ZG = json.load(open(os.path.join(ROOT, 'data', 'zonegraph.json')))

# ---- faction template hostility (EnemyGroup bits: 1 player, 2 alliance, 4 horde, 8 monster)
FT = {}
for m in re.finditer(r'\[(\d+)\]\s*=\s*(\d+)', open(os.path.join(SUP, 'FactionTemplates', 'factionTemplateClassic.lua'), encoding='utf-8').read()):
    FT[int(m.group(1))] = int(m.group(2))


# Forever-new NPCs with no faction template that are not monsters: the goblin towns' guards, and capital townsfolk
NEUTRAL_TOWNSFOLK = {'Booty Bay Enforcer', 'Everlook Enforcer', 'Gadgetzan Enforcer', 'Ratchet Enforcer',
                     'Tavern Regular',   # (the Wetlands inn's patrons, level 50)
                     'Performer'}        # (Menethil's dancers <The Daring Dancers>, level 52: no reaction on Wowhead Forever)
# ... and mounts on show at a stable or vendor (Brill's Skeletal Warhorses, Goldshire's Swift Steeds, Mulgore's Great
# White Kodo): level 1-2 (no level: a riding mount by name) and a mount's name. Real monsters with such names are
# higher level
MOUNT_ON_SHOW = re.compile(r'\b(Steed|Warhorse|Kodo|Mare|Pinto|Horse|Ram|Mechanostrider|Raptor|Stallion|Frostsaber|'
                           r'Nightsaber|Charger|Wolf)\b')
CAPITALS = {'Ironforge': 'A', 'Stormwind City': 'A', 'Darnassus': 'A', 'Orgrimmar': 'H', 'Thunder Bluff': 'H', 'Undercity': 'H'}


def hostile_to(npc, fac):
    ft = npc.get('factionID')
    f = npc.get('friendlyToFaction') or ''
    if fac in f: return False
    if ft is None:                         # Forever-new NPCs without template: hostile unless marked friendly
        if npc.get('questStarts') or npc.get('questEnds'): return False   # or they give / take quests (Korsa, Graal)
        if npc.get('name') in NEUTRAL_TOWNSFOLK: return False
        nm, lv = npc.get('name') or '', npc.get('maxLevel')
        if MOUNT_ON_SHOW.search(nm) and ((lv and lv <= 2) or (not lv and ('Riding' in nm or 'Warhorse' in nm))): return False
        sp = spawns(npc)                   # townsfolk of a capital (Boborus Overvolt in Ironforge): its own side's
        if sp and all(CAPITALS.get(qdb.zname(z)) == fac for z, _, _ in sp): return False
        # spawns in capitals of both sides: ambient or event, never a monster of the wild (town Cat 165189 at levels
        # 7-30, the Infernal 278863 of an invasion, tents): no monster lives in Stormwind and Orgrimmar alike. Only
        # capitals: a warlock's summoning circles (Summoned Incubus 185335, killed for The Binding) stay hostile
        caps = [CAPITALS.get(qdb.zname(z)) for z, _, _ in sp]
        if set(caps) >= {'A', 'H'} and None in caps: return False
        return not f
    eg = FT.get(ft)
    if eg is None: return not f
    return bool(eg & 1) or bool(eg & (4 if fac == 'H' else 2))


# ---- drop rates
def load_drops():
    s = open(os.path.join(SUP, 'DropTables', 'classicItemDrops.lua'), encoding='utf-8').read()
    m = re.search(r'wowheadData\s*=\s*\[\[return (\{.*?\})\]\]', s, re.S)
    p = luatable.P(m.group(1)); p.next()
    return p.table()


DROPS = load_drops()

# reputation gained per kill (AzerothCore creature_onkill_reputation, data/kill_reputation.json):
# creature -> [[faction, value, maxStanding], ...]; KILLREP_BY[faction] = [(creature, value, maxStanding, side effects)]
_KR = json.load(open(os.path.join(qdb.ROOT, 'data', 'kill_reputation.json'), encoding='utf-8'))['kills'] \
    if os.path.exists(os.path.join(qdb.ROOT, 'data', 'kill_reputation.json')) else {}
KILLREP_BY = defaultdict(list)
for _cid, _ents in _KR.items():
    for _f, _v, _m in _ents:
        if _v > 0:
            KILLREP_BY[_f].append((int(_cid), _v, _m, [[f2, v2] for f2, v2, m2 in _ents if f2 != _f and v2 < 0]))

# ---- geometry
UIMAP = qdb.UIMAP


def bounds(area):
    u = UIMAP.get(int(area)) if str(area).lstrip('-').isdigit() else None
    z = ZG['zones'].get(str(u)) if u else None
    return u, (z or {}).get('bounds'), (z or {}).get('continent')


def world(area, x, y):
    u, b, cont = bounds(area)
    if not b or None in b: return None
    minX, minY, maxX, maxY = b
    return (cont, round(maxX - y / 100 * (maxX - minX), 1), round(maxY - x / 100 * (maxY - minY), 1))


def yards(area, a, b):
    u, bb, _ = bounds(area)
    if not bb or None in bb: return None
    minX, minY, maxX, maxY = bb
    return math.hypot((a[0] - b[0]) / 100 * (maxY - minY), (a[1] - b[1]) / 100 * (maxX - minX))


def zname(area):
    return qdb.zname(int(area)) if str(area).lstrip('-').isdigit() else str(area)


def spawns(ent):
    return qdb.spawn_list(ent) if ent else []


def point(area, x, y):
    w = world(area, x, y)
    return {'zone': zname(area), 'areaId': int(area), 'uiMap': UIMAP.get(int(area)), 'x': x, 'y': y,
            'world': list(w) if w else None}


def patrol(ent):
    wp = ent.get('waypoints') if ent else None
    if not wp: return None
    out = []
    for z, paths in qdb._zmap(wp).items():
        for path in paths or []:
            pts = [p for p in path if p and p[0] is not None]
            if len(pts) < 2: continue
            length = sum((yards(z, pts[i], pts[i + 1]) or 0) for i in range(len(pts) - 1))
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            out.append({'zone': zname(z), 'areaId': int(z), 'points': len(pts), 'yards': round(length),
                        'bbox': [min(xs), min(ys), max(xs), max(ys)], 'path': pts[:200]})
    return out or None


def clusters(pts, cell=4.0):
    """group spawn points into ~cell% squares -> [{zone,x,y,count,spread}]"""
    g = defaultdict(list)
    for z, x, y in pts: g[(z, int(x // cell), int(y // cell))].append((x, y))
    out = []
    for (z, _, _), ps in sorted(g.items(), key=lambda kv: -len(kv[1])):
        cx, cy = sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)
        out.append({**point(z, round(cx, 1), round(cy, 1)), 'count': len(ps)})
    return out[:12]


# ---- spatial index of NPCs for "monsters near the objective"
INDEX = defaultdict(list)
for nid, n in qdb.N.items():
    if not n.get('maxLevel') or (n.get('maxLevel') or 0) > 75: continue
    for z, x, y in spawns(n): INDEX[(z, int(x // 5), int(y // 5))].append((x, y, nid))


def _forever_band_zones():
    """Forever's own new NPCs share the Season of Discovery id band and have no faction template either: the Azshara
    rework's Legashi satyrs, Blackmaw furbolgs and Storm Bay naga (ids 235000+). A zone is Forever-new when a quest
    Questie still offers uses (starts, ends or targets) a band NPC of 235000+ spawning there; every band NPC of 235000+
    spawning in that zone is then real. Lower band ids stay out: Nightmare Incursion monsters, Harvest Golem V000-A,
    Dark Rider... (a Season of Discovery mage quest still lists Starkiller Hounds, so quest use alone proves nothing
    below 235000)."""
    rt = os.path.join(ROOT, 'data', 'questie_runtime.json')
    hidden = set((json.load(open(rt, encoding='utf-8')).get('hidden') or {}) if os.path.exists(rt) else {})
    qf = os.path.join(ROOT, 'data', 'quest_fixes.json')   # quests hidden by hand (not in WoW Forever)
    hidden |= {k for k, v in (json.load(open(qf, encoding='utf-8')) if os.path.exists(qf) else {}).items()
               if isinstance(v, dict) and v.get('hidden')}
    used = set()
    for qid, q in qdb.Q.items():
        if qid in hidden: continue
        txt = (' '.join(q.get('objectivesText') or []) + ' ' + (q.get('name') or '')).lower()
        if 'no longer available' in txt or 'nightmare incursion' in txt: continue
        refs = json.dumps([q.get('startedBy'), q.get('finishedBy'), q.get('objectives')])
        used.update(m for m in re.findall(r'\b(23[5-9]\d{3})\b', refs))
    zones = set()
    for nid in used:
        n = qdb.N.get(nid)
        if n and n.get('factionID') is None:
            zones.update(z for z, _, _ in spawns(n))
    return zones


FOREVER_BAND_ZONES = _forever_band_zones()


def present_hostile(nid, n):
    """monsters actually standing in Forever's world: QuestieDB Forever also carries Season of Discovery NPCs (ids
    ~200000-239999, no faction template: Harvest Golem V000-A, Undying Laborer, Dark Rider...) and placeholders
    ('Unknown', no level, tents and other level-1 objects); those are not there and must not block quests.
    Forever's own new NPCs in that band (235000+, in a zone where Forever's quests use them) are there."""
    i = int(nid)
    if 200000 <= i < 240000 and n.get('factionID') is None:
        if i < 235000 or not any(z in FOREVER_BAND_ZONES for z, _, _ in spawns(n)): return False
    if not n.get('maxLevel') or n['maxLevel'] <= 1 or (n.get('name') or 'Unknown') == 'Unknown': return False
    return True


# the farthest objective radius the addon's setting allows (nq_src/UI.lua "Objective radius"): hostiles this close are
# kept per quest, so any radius the player picks finds them; the default radius (nq_src/Core.lua guard)
NEAR_YD, GUARD_DEFAULT = 100, 30


# monsters that only stand there for the quest that makes them: a warlock's own summoning (The Binding's Summoned Incubus
# appears when the warlock uses the circle), never in the way of another quest (Hidden Enemies, The Binding for the
# Voidwalker, Need for a Cure: the incubus at Orgrimmar's circle set them to level 20)
ONLY_FOR_ITS_QUEST = {'185335'}


def near_hostiles(pts, fac, exclude, radius_yd=NEAR_YD):
    found = {}
    for z, x, y in pts[:40]:
        y5 = yards(z, (0, 0), (5, 0)) or 150          # yards per 5% index cell (x direction) in this zone
        k = max(1, math.ceil(radius_yd / max(y5, 1)))
        for dx in range(-k, k + 1):
            for dy in range(-k, k + 1):
                for (nx, ny, nid) in INDEX.get((z, int(x // 5) + dx, int(y // 5) + dy), ()):
                    if nid in exclude or nid in ONLY_FOR_ITS_QUEST: continue
                    d = yards(z, (x, y), (nx, ny))
                    if d is None or d > radius_yd: continue
                    n = qdb.N[nid]
                    if not present_hostile(nid, n): continue
                    if not hostile_to(n, fac): continue
                    r = found.setdefault(nid, {'id': int(nid), 'name': n.get('name'), 'minLevel': n.get('minLevel'),
                                               'maxLevel': n.get('maxLevel'), 'rank': qdb.RANK.get(n.get('rank') or 0),
                                               'minYards': d, 'seen': 0, 'spawnCount': len(spawns(n))})
                    r['minYards'] = round(min(r['minYards'], d)); r['seen'] += 1
    return sorted(found.values(), key=lambda r: r['minYards'])


def merge_hostiles(a, b):
    """two near_hostiles lists as one: each monster once, at its nearest distance, nearest first"""
    found = {}
    for h in a + b:
        r = found.get(h['id'])
        if r is None: found[h['id']] = dict(h)
        else:
            r['minYards'] = min(r['minYards'], h['minYards']); r['seen'] = r.get('seen', 0) + h.get('seen', 0)
    return sorted(found.values(), key=lambda r: r['minYards'])


_OUTER = None
OUTER_HOLE_YD, OUTER_YD = 60, 20


def outer_cave_hostiles(pts, fac, exclude):
    """the monsters of a dungeon's outer cave (data/outer_caves.json, read by hand from Wowhead) for spots
    inside it. QuestieDB files those monsters under the dungeon with no position (Uldaman's Sealed Hall, Maraudon's
    orange and purple passages), so the spot looks empty: Solution to Doom (709) was routed at 30. A spot counts as
    inside when it lies in the cave's box on the zone map and no placed normal monster stands within OUTER_HOLE_YD
    (the ground above the cave has placed monsters: the Shadowforge camp at the Uldaman entrance). Each monster is put
    at OUTER_YD, inside the default guard radius."""
    global _OUTER
    if _OUTER is None:
        D = json.load(open(os.path.join(ROOT, 'data', 'outer_caves.json'), encoding='utf-8'))
        _OUTER = [d for k, d in D.items() if not k.startswith('_')]
    out = []
    for c in _OUTER:
        x0, x1, y0, y1 = c['box']
        inside = [(z, x, y) for z, x, y in pts if UIMAP.get(int(z)) == c['uiMap'] and x0 <= x <= x1 and y0 <= y <= y1]
        if not any(not [h for h in near_hostiles([p], fac, exclude, OUTER_HOLE_YD) if h['rank'] == 'normal'
                        and (h.get('spawnCount') or 0) > 1] for p in inside):
            continue
        for m in c['mobs']:
            if str(m['id']) in exclude or int(m['id']) in exclude: continue
            n = qdb.N.get(str(m['id'])) or {}
            if n and not hostile_to(n, fac): continue
            out.append({'id': int(m['id']), 'name': m['name'], 'minLevel': m['minLevel'], 'maxLevel': m['maxLevel'],
                        'rank': m['rank'], 'minYards': OUTER_YD, 'seen': 1, 'spawnCount': 99})
    return out


_AREA_OF_UIMAP = {}


def area_of_uimap(u):
    """the spawn data's area id for a uiMap (the one most monster spawns are filed under)"""
    if u not in _AREA_OF_UIMAP:
        areas = [a for a, m in UIMAP.items() if m == u]
        cnt = defaultdict(int)
        for (z, _cx, _cy) in INDEX:
            if z in areas: cnt[z] += 1
        _AREA_OF_UIMAP[u] = max(areas, key=lambda a: cnt[a]) if areas else None
    return _AREA_OF_UIMAP[u]


_NOTE_PTS = None


def note_points(qid):
    """(areaId, x, y) of a quest's hand-written sub-steps in data/quest_notes.json (keys: an id or "id,id,...")"""
    global _NOTE_PTS
    if _NOTE_PTS is None:
        _NOTE_PTS = defaultdict(list)
        notes = json.load(open(os.path.join(ROOT, 'data', 'quest_notes.json'), encoding='utf-8'))
        for key, n in notes.items():
            if key.startswith('_') or not isinstance(n, dict) or not all(k.strip().isdigit() for k in key.split(',')):
                continue
            for st in n.get('steps') or []:
                if st.get('uiMap') and st.get('x') is not None and st.get('y') is not None:
                    a = area_of_uimap(st['uiMap'])
                    if a is None: continue
                    for k in key.split(','): _NOTE_PTS[k.strip()].append((a, st['x'], st['y']))
    return _NOTE_PTS.get(str(qid), [])


APPROACH_YD = 250


def approach_danger(pts, fac, exclude, radius_yd=APPROACH_YD):
    """monsters you walk past to reach and leave a quest's spots: every hostile spawn (unique) within radius_yd of any
    point, the quest's own targets excluded. Returns [[level, elite (0/1), count], ...] grouped by level and rank; the
    router charges extra time for the ones that are dangerous at the level the quest is done."""
    seen, groups = set(), defaultdict(int)
    for z, x, y in pts[:12]:
        y5 = yards(z, (0, 0), (5, 0)) or 150          # yards per 5% index cell (x direction) in this zone
        k = max(1, math.ceil(radius_yd / max(y5, 1)))
        for dx in range(-k, k + 1):
            for dy in range(-k, k + 1):
                for (nx, ny, nid) in INDEX.get((z, int(x // 5) + dx, int(y // 5) + dy), ()):
                    if nid in exclude or (nid, nx, ny) in seen: continue
                    d = yards(z, (x, y), (nx, ny))
                    if d is None or d > radius_yd: continue
                    n = qdb.N[nid]
                    if not present_hostile(nid, n) or not hostile_to(n, fac): continue
                    seen.add((nid, nx, ny))
                    rank = qdb.RANK.get(n.get('rank') or 0)
                    groups[(n['maxLevel'], 1 if rank in ('elite', 'rare-elite', 'boss') else 0)] += 1
    return sorted([[lv, el, c] for (lv, el), c in groups.items()], key=lambda g: (-g[0], -g[1]))[:12]


PATH_W = 30        # yards either side of the walk that a monster stands in the way
PATH_SPOT = 40     # yards around an objective spot (you wander there while doing it)
PATH_STEP = 20     # yards between the samples taken along a walk
PATH_PACK_R = 40   # a monster is unavoidable when this many yards hold PATH_PACK others too (a camp, a dense
PATH_PACK = 2      # field): a lone one can be walked around


def _near_spawns(z, x, y, r):
    """every present hostile-or-not NPC spawn within r yards of (x, y) in zone z: [(nx, ny, nid, yards)]"""
    y5 = yards(z, (0, 0), (5, 0)) or 150
    k = max(1, math.ceil(r / max(y5, 1)))
    out = []
    for dx in range(-k, k + 1):
        for dy in range(-k, k + 1):
            for (nx, ny, nid) in INDEX.get((z, int(x // 5) + dx, int(y // 5) + dy), ()):
                d = yards(z, (x, y), (nx, ny))
                if d is not None and d <= r: out.append((nx, ny, nid, d))
    return out


def path_mobs(starters, enders, objs, fac, exclude):
    """monsters that block the walk of a quest: giver -> each objective's nearest spot -> turn-in, in straight lines
    within a zone (PATH_W yards either side) plus PATH_SPOT yards around each objective spot. Only unavoidable ones:
    a monster with PATH_PACK other hostile monsters within PATH_PACK_R yards (a camp, a dense field). A lone monster
    off to the side can be walked around and is left out. The quest's own targets are left out (its kills count them).
    Returns [[npcId, level, elite (0/1), count], ...] (most first, up to 16): the router charges time for the ones
    above the player's monster levels (R.Danger) and credits the ones within them (R.PathBonus)."""
    def first(gs):
        for g in gs:
            for s0 in (g.get('spawns') or [])[:1]:
                return (s0['areaId'], s0['x'], s0['y'])
        return None
    g0, e0 = first(starters), first(enders)
    spots = []
    ref = g0
    for o in objs:
        locs = [l for l in (o.get('locations') or [])[:12] if l.get('areaId')]
        if not locs: continue
        same = [l for l in locs if ref and l['areaId'] == ref[0]]
        if same:   # the spot nearest where we come from (Questie lists them by size, the first may be another zone)
            l = min(same, key=lambda l: yards(l['areaId'], (ref[1], ref[2]), (l['x'], l['y'])) or 1e9)
        else:
            l = locs[0]
        spots.append((l['areaId'], l['x'], l['y']))
        ref = spots[-1]
    walk = [p for p in [g0] + spots + [e0] if p]
    hostile = {}

    def is_hostile(nid):
        if nid not in hostile:
            n = qdb.N.get(nid)
            hostile[nid] = bool(n) and present_hostile(nid, n) and hostile_to(n, fac)
        return hostile[nid]

    cand = {}   # (nid, nx, ny) -> zone
    def take(z, x, y, r):
        for nx, ny, nid, _ in _near_spawns(z, x, y, r):
            if nid not in exclude and is_hostile(nid): cand[(nid, nx, ny)] = z
    for a, b in zip(walk, walk[1:]):
        if a[0] != b[0]: continue   # another zone: no straight line to follow (its spots still count below)
        d = yards(a[0], (a[1], a[2]), (b[1], b[2])) or 0
        n = max(1, int(d // PATH_STEP))
        for i in range(n + 1):
            t = i / n
            take(a[0], a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t, PATH_W)
    for z, x, y in spots: take(z, x, y, PATH_SPOT)
    groups = defaultdict(int)
    for (nid, nx, ny), z in cand.items():
        others = sum(1 for (mx, my, mid, d) in _near_spawns(z, nx, ny, PATH_PACK_R)
                     if (mx, my, mid) != (nx, ny, nid) and is_hostile(mid))
        if others < PATH_PACK: continue
        n = qdb.N[nid]
        rank = qdb.RANK.get(n.get('rank') or 0)
        groups[(int(nid), n['maxLevel'], 1 if rank in ('elite', 'rare-elite', 'boss') else 0)] += 1
    return sorted([[nid, lv, el, c] for (nid, lv, el), c in groups.items()], key=lambda g: (-g[3], -g[1]))[:16]


# escorts and breakouts: you fight your way through with an NPC ("Help Graal break out of Legashi Stronghold",
# "Help Therylune escape"); flags.escort and, when no objective names the monsters, fight levels from the area
ESCORT_RE = re.compile(r"[Ee]scort|[Pp]rotect|[Dd]efend|[Hh]elp [\w']+ (?:survive|escape|break out|break free)")


# ---- helpers
RACES = {v: k for k, v in qdb.RACE_BITS.items()}
CLASSES = {v: k for k, v in qdb.CLASS_BITS.items()}


def bits(mask, table):
    return [table[b] for b in sorted(table) if mask and mask & b] if mask else []


def factions(mask):
    if not mask: return ['Alliance', 'Horde']
    f = []
    if mask & qdb.ALLIANCE_MASK: f.append('Alliance')
    if mask & qdb.HORDE_MASK: f.append('Horde')
    return f


# Objective counts (data/quest_counts.json): how many of each objective a quest needs, read by hand from every quest's
# Wowhead Forever page and checked by a second, independent reading (notes/quest_counts/README.md). quest id ->
# objective key -> {"n": count, "from": where on the page, "read": the words it was read from}. The key is
# "<kind>:<id>" (item:750, kill:1234, object:5678, killcredit:<first credited NPC>), "<kind>:<id>#2" for the second
# objective of a quest with the same kind and id. QuestieDB has no counts, and nothing here guesses or parses one: an
# objective without a hand count stops the build (read the quest's page and add it to the table).
_QC = os.path.join(ROOT, 'data', 'quest_counts.json')
HAND_COUNTS = {k: v for k, v in json.load(open(_QC, encoding='utf-8')).items() if not k.startswith('_')} \
    if os.path.exists(_QC) else {}
NO_COUNT = {}   # (quest id, key) -> quest name, objective name: objectives the table has no count for
USED_COUNTS = set()   # (quest id, key) the build used: a table key a built quest no longer uses is left over

# Hand-checked objective fixes (data/quest_objective_fixes.json): quest id -> objective id ("*": every kill/item
# objective) -> what is wrong with the QuestieDB data, from reading every quest against its Wowhead page
# (notes/kill_review_findings.md, notes/quest_data_fixes/README.md).
#   exclude: droppers that are not how anyone gets the item (another zone or continent, a dungeon boss)
#   mobs:    the real droppers when QuestieDB lists none of them; for kill credit, the credited NPCs the route goes to
#            (the others still give credit in game)
#   talk:    the "monster" is a friendly NPC you talk to, watch or use an item on: no kills, no fight
#   gather:  the item is picked up from the ground; its monsters still count for danger but are not farmed
#   level [lo, hi], rate: the monsters' level, the drop rate %
#   objects: [object ids] the objects the item really comes from (replaces QuestieDB's; [] = none)
#   pickpocket: the item is pickpocketed from its NPCs (a rogue in stealth), not looted from a kill: go to them, no fight
#   carried: the player already has the item (the quest or an earlier one hands it over, or the player makes it):
#            nowhere to go for it, nothing to farm or buy
#   ownGear: gear the player farmed before the quest asks for it (Tier 0.5 hands in Dungeon Set 1 pieces, random boss
#            and trash drops): carried, and the quest is planned only as a step of a checked Attunement/Chain
#   fish:    caught by fishing: the quest needs the Fishing profession
#   drop:    the objective is not in WoW Forever: left out
#   replace: <item id> Forever asks for this item in the objective's place (same slot)
#   name:    the objective's line as the game's quest log shows it (the addon matches progress by it)
#   auction: players buy the item at the Auction House (crafted gear, potions the data calls untradeable, dungeon BoE
#            drops): bought at our faction's auction houses like any other AH item, never farmed
# Counts are not fixed here: they all live in data/quest_counts.json (an objective dropped or added here takes its
# count out of / into that table by hand).
_OF = os.path.join(ROOT, 'data', 'quest_objective_fixes.json')
OBJ_FIXES = {k: v for k, v in json.load(open(_OF, encoding='utf-8')).items() if not k.startswith('_')} \
    if os.path.exists(_OF) else {}
_fix_counts = [f'{q}/{o}' for q, v in OBJ_FIXES.items() for o, f in v.items() if isinstance(f, dict) and 'count' in f]
if _fix_counts:
    sys.exit(f'quest_objective_fixes.json holds counts ({", ".join(_fix_counts[:10])}): put them in data/quest_counts.json')
_OF_KEYS = {'exclude', 'mobs', 'talk', 'gather', 'level', 'rate', 'objects', 'pickpocket', 'carried', 'ownGear', 'fish', 'drop',
            'replace', 'name', 'auction'}
_bad_fix = [f'{q}/{o}: {sorted(set(f) - _OF_KEYS)}' for q, v in OBJ_FIXES.items() for o, f in v.items()
            if isinstance(f, dict) and set(f) - _OF_KEYS]
if _bad_fix:
    sys.exit(f'quest_objective_fixes.json has unknown keys (a typo?): {"; ".join(_bad_fix[:10])}')

# Drop yields read by hand from the item's Wowhead Forever page (data/drop_yields.json, notes/drop_yields/README.md):
# item id -> rate (% of kills that drop it, the "Dropped by" tab's count / out of), stack [lo, hi] (items per drop, the
# number on the item's icon in its monster's drops; [1, 1] when there is none), mob (the monster read). The kills an
# objective needs are count / (rate x the average stack). An item objective that comes out at more than
# YIELD_CHECK_KILLS kills, or that has no drop rate and a count of YIELD_CHECK_COUNT or more, must have an entry: the
# build stops otherwise (a stacked drop counted one item at a time made Mountain of Bones a 1,218-kill farm).
# TODO: Wowhead's rates for WoW Forever items are thin and count kills by players not on the quest (Gently Cursed Bone:
# 5.25% -> 246 kills, likely too many). Re-read the entries when Wowhead has more data (notes/drop_yields/README.md).
_DY = os.path.join(ROOT, 'data', 'drop_yields.json')
YIELDS = {k: v for k, v in json.load(open(_DY, encoding='utf-8')).items() if not k.startswith('_')} \
    if os.path.exists(_DY) else {}
# "unread": true marks an item still waiting for its reading (the backlog): the build keeps its old estimate and lists it
_DY_KEYS = {'name', 'rate', 'stack', 'mob', 'read', 'by', 'why', 'unread'}


def _dy_bad(v):
    if set(v) - _DY_KEYS: return f'unknown keys {sorted(set(v) - _DY_KEYS)}'
    if v.get('unread'): return 'an unread entry holds only its name' if set(v) - {'name', 'unread'} else None
    st = v.get('stack')
    if not v.get('rate') or not v.get('read') or not (isinstance(st, list) and len(st) == 2 and 0 <= st[0] <= st[1]
                                                      and st[1] > 0):
        return 'needs rate, stack [lo, hi] and read'


_bad_dy = [f'{i}: {_dy_bad(v)}' for i, v in YIELDS.items() if _dy_bad(v)]
if _bad_dy:
    sys.exit(f'drop_yields.json has bad entries: {"; ".join(_bad_dy[:10])}')
YIELD_CHECK_KILLS, YIELD_CHECK_COUNT = 150, 15
NO_YIELD = {}   # item id -> {quest id: (quest name, item name, count, kills)}: big farms with no hand-read yield
USED_YIELDS = set()
UNREAD_YIELDS = {}   # item id -> name: backlog items a built quest uses


REWARDS = defaultdict(list)
for iid, it in qdb.I.items():
    for q in it.get('questRewards') or []: REWARDS[str(q)].append({'id': int(iid), 'name': it.get('name')})

EVENT_RE = re.compile(r'Flickering Flames|Needs Your Help|Honoring a Hero|Festival|Midsummer|Hallow|Winter Veil|Winter.s Presents|Great-father Winter|Greatfather Winter|Lunar|Love is|Brewfest|Noblegarden|Children|Darkmoon|Arena Master|Scouring the Desert', re.I)

# PvP: never routed. Which quests are PvP was read by hand from every quest's Wowhead page (notes/pvp_quests/README.md)
PVP = {k for k in json.load(open(os.path.join(ROOT, 'data', 'pvp_quests.json'), encoding='utf-8')) if not k.startswith('_')}
# Blizzard's elite quests (Wowhead 'Type: Elite', hand-read: data/elite_quests.json) less the hand downgrades: the only
# elite quests. No monster, escort ambush or pack at the giver ever makes a quest elite
_EL = json.load(open(os.path.join(ROOT, 'data', 'elite_quests.json'), encoding='utf-8'))
ELITE = {k for k in _EL if not k.startswith('_') and k != 'downgrades'} - set(_EL.get('downgrades') or {})


def giver(lst):
    out = []
    kinds = ('npc', 'object', 'item')
    if isinstance(lst, dict):   # sparse Lua table, e.g. {'3': [items]} for item-started quests: slots 1 npcs, 2 objects, 3 items
        lst = [lst.get(str(k)) or lst.get(k) for k in (1, 2, 3)]
    for ki, ids in enumerate(lst or []):
        for i in ids or []:
            if ki == 2:
                it = qdb.I.get(str(i)) or {}
                drops = []
                for d in (it.get('npcDrops') or [])[:10]:
                    n = qdb.N.get(str(d)) or {}
                    sp = spawns(n) if n else []
                    drops.append({'npc': d, 'name': n.get('name'), 'minLevel': n.get('minLevel'), 'maxLevel': n.get('maxLevel'),
                                  'rank': qdb.RANK.get(n.get('rank') or 0),
                                  # where it lives: the router walks there to loot the item (nq_src/Router.lua questStops)
                                  'spawns': [point(z, x, y) for z, x, y in sp[:20]]})
                out.append({'kind': 'item', 'id': i, 'name': it.get('name'), 'dropsFrom': drops})
                continue
            src = qdb.N if ki == 0 else qdb.O
            e = src.get(str(i))
            if not e: continue
            sp = spawns(e)
            out.append({'kind': kinds[ki], 'id': i, 'name': e.get('name'), 'spawns': [point(z, x, y) for z, x, y in sp[:20]],
                        'spawnCount': len(sp), 'patrol': patrol(e)})
    return out


VENDOR_FLAG = 4   # Questie npcFlags (vanilla layout): 1 gossip, 2 quest giver, 4 vendor


def is_shop(n, fac):
    return bool(n) and bool((n.get('npcFlags') or 0) & VENDOR_FLAG) and not hostile_to(n, fac) and bool(spawns(n))


def on_map(x):
    """a dropper we can find on the map and plan around: has spawns and is not a rare"""
    return x.get('rank') != 'rare' and bool(spawns(qdb.N.get(str(x['id']))))


def practical_droppers(mobs):
    """the droppers you would actually farm: hostile, good drop rate (>= 40% of the best known), normal rank if any normal
    dropper exists, and the lowest-level group (within 4 levels of the lowest). Rarer/higher droppers are ignored."""
    # (Questie marks neutral beasts friendlyToFaction 'AH', so friendliness cannot tell what is attackable)
    # only droppers we can find on the map. A rare is never one: if only rares are on the map (Twisted Evils' Cursed
    # Centaur), the droppers inside the dungeon (no map spawns) are the real ones, so keep the whole list
    m = [x for x in mobs if on_map(x)] or mobs
    rated = [x for x in m if x.get('dropRate')]
    if rated:
        best = max(x['dropRate'] for x in rated)
        m = [x for x in rated if x['dropRate'] >= 0.4 * best]
    normal = [x for x in m if x.get('rank') == 'normal']
    if normal: m = normal
    lv = [x['maxLevel'] for x in m if x.get('maxLevel')]
    if lv:
        lo = min(lv)
        m = [x for x in m if not x.get('maxLevel') or x['maxLevel'] <= lo + 2]
    return m


AUCTION_FLAG = 4096   # npcFlags: auctioneer


def _auction_houses(fac):
    """one auctioneer per city, own-faction only (friendlyToFaction exactly 'H'/'A'): neutral houses (Booty Bay,
    Gadgetzan, Everlook, Zephras, the Barrens one) are never used"""
    out, seen = [], set()
    for nid, n in sorted(qdb.N.items(), key=lambda kv: int(kv[0])):
        if not ((n.get('npcFlags') or 0) & AUCTION_FLAG) or (n.get('friendlyToFaction') or '') != fac: continue
        sp = spawns(n)
        if not sp: continue
        city = zname(sp[0][0])
        if city in seen: continue
        seen.add(city)
        out.append({'npc': int(nid), 'name': n.get('name'), 'city': city, 'at': point(*sp[0])})
    return out


AUCTION_HOUSES = {f: _auction_houses(f) for f in ('H', 'A')}
QUEST_ITEM_CLASS = 12


def tradeable(it):
    """can it be on the auction house? Quest-class items are soulbound; items that only come as quest rewards too."""
    if (it.get('class') or 0) == QUEST_ITEM_CLASS: return False
    # only goods players actually trade: consumables (0), reagents (5), trade goods (7). Armor/weapons may be dungeon
    # BoP pieces (Magister's, Dreadmist), misc (15) is mostly quest junk or removed content (Moonroot)
    if (it.get('class') or 0) not in (0, 5, 7): return False
    if (it.get('itemLevel') or 0) <= 1: return False      # level-1 quest pieces (dolls, skulls, marks): soulbound
    if it.get('questRewards') and not (it.get('vendors') or it.get('npcDrops') or it.get('objectDrops') or it.get('itemDrops')): return False
    return True


def objectives(q, fac, qid=None):
    objs = []
    fx = OBJ_FIXES.get(str(qid)) or {}
    hc = HAND_COUNTS.get(str(qid)) or {}
    seen = defaultdict(int)

    def cnt_of(kind, oid, name):
        # the hand-read count from data/quest_counts.json; none there: noted (the build stops) and 1 meanwhile
        key = f'{kind}:{oid}'
        seen[key] += 1
        if seen[key] > 1: key += f'#{seen[key]}'
        USED_COUNTS.add((str(qid), key))
        c = hc.get(key)
        if not c or not isinstance(c.get('n'), int) or c['n'] < 1:
            NO_COUNT[(str(qid), key)] = (q.get('name'), name)
            return 1
        return c['n']
    raw = q.get('objectives') or []
    if isinstance(raw, dict): raw = [raw.get(str(i)) for i in range(1, 7)]
    raw = [(list(g.values()) if isinstance(g, dict) else g) for g in raw]
    target_ids = set()
    pts_all = []
    obj_pts = []   # (objective, its spawn points): narrowed to the spot the route goes to at the end

    def add(kind, oid, name, count, mobs, objs_src, rate=None):
        pts = []
        for m in mobs: pts += [(z, x, y) for z, x, y in spawns(qdb.N.get(str(m['id'])))]
        for o in objs_src: pts += spawns(qdb.O.get(str(o)))
        # never in the other side's capital while it is found elsewhere: an Alliance warlock binds the Incubus of The
        # Binding (65603) at Stormwind's circle, not among the Undercity Guardians (it was routed there at level 55)
        ours = [p for p in pts if CAPITALS.get(qdb.zname(p[0])) not in ('H' if fac == 'A' else 'A',)]
        if ours: pts = ours
        pts_all.extend(pts)
        obj_pts.append((len(objs), pts))
        kills = None
        if kind == 'kill': kills = count
        elif kind == 'item' and mobs:
            r = rate or 35.0
            kills = math.ceil(count * 100 / max(r, 1))
        objs.append({'kind': kind, 'id': oid, 'name': name, 'count': count, 'dropRate': rate, 'killsNeeded': kills,
                     'mobs': mobs, 'objects': [{'id': o, 'name': (qdb.O.get(str(o)) or {}).get('name')} for o in objs_src][:6],
                     'locations': clusters(pts), '_pts': pts[:40]})

    def mobinfo(nid):
        n = qdb.N.get(str(nid)) or {}
        target_ids.add(str(nid))
        return {'id': nid, 'name': n.get('name'), 'minLevel': n.get('minLevel'), 'maxLevel': n.get('maxLevel'),
                'rank': qdb.RANK.get(n.get('rank') or 0), 'hostile': hostile_to(n, fac) if n else None,
                'friendly': bool(n) and fac in (n.get('friendlyToFaction') or '')}   # neutral beasts are attackable

    dropped = lambda oid: bool((fx.get(str(oid)) or {}).get('drop'))   # hand fix: not in WoW Forever
    if len(raw) > 0 and raw[0]:
        for o in raw[0]:
            if o and o[0] is not None and not dropped(o[0]):
                n = qdb.N.get(str(o[0])) or {}
                add('kill', o[0], n.get('name'), cnt_of('kill', o[0], n.get('name')), [mobinfo(o[0])], [])
    if len(raw) > 1 and raw[1]:
        for o in raw[1]:
            if o and o[0] is not None and not dropped(o[0]):
                e = qdb.O.get(str(o[0])) or {}
                nm = o[1] if len(o) > 1 and o[1] else e.get('name')
                add('object', o[0], nm, cnt_of('object', o[0], nm), [], [o[0]])
    # items the quest needs but does not list as objectives (requiredSourceItems: keys, picks, the War Horn
    # Mouthpiece for Khan Hratha) unless the quest giver hands them out: treated as extra item objectives (their count
    # is hand-read too, usually 1), so the router farms / buys them, or marks the quest undoable when they have no source
    raw = list(raw) + [None] * (3 - len(raw)) if len(raw) < 3 else list(raw)
    listed = {o[0] for o in (raw[2] or []) if o}
    extra = [r for r in (q.get('requiredSourceItems') or []) if r and r != q.get('sourceItemId') and r not in listed]
    if extra: raw[2] = list(raw[2] or []) + [[r] for r in extra]
    if raw[2]:
        # hand fix: Forever asks for another item in this slot (Three Kings of Flame: the Ash of Asharell, not the Cinder
        # of Cynders); the slot keeps its place, so the notes and icons that number objectives still line up
        raw[2] = [[(fx.get(str(o[0])) or {}).get('replace', o[0])] + list(o[1:]) if o and o[0] is not None else o
                  for o in raw[2]]
    if len(raw) > 2 and raw[2]:
        for o in raw[2]:
            if not o or o[0] is None or dropped(o[0]): continue
            it = qdb.I.get(str(o[0])) or {}
            cnt = cnt_of('item', o[0], it.get('name'))
            rates = DROPS.get(int(o[0])) or DROPS.get(str(o[0])) or {}
            dm = lambda ids: [dict(mobinfo(n), dropRate=rates.get(n) or rates.get(str(n))) for n in ids]
            f = fx.get(str(o[0])) or {}
            if f.get('auction'):
                # hand fix: bought at the auction house (the data would call it untradeable or send us to its droppers)
                add('item', o[0], it.get('name'), cnt, [], [], None)
                ah = AUCTION_HOUSES[fac]
                objs[-1]['locations'] = [dict(a['at'], count=1) for a in ah]
                objs[-1]['buy'] = {'item': int(o[0]), 'name': it.get('name'), 'count': cnt, 'auction': True,
                                   'vendors': [dict(a, label='at the ' + a['city'] + ' Auction House') for a in ah]}
                continue
            if f.get('carried') or f.get('fish') or f.get('ownGear'):
                # hand fix: already in the bags (handed over or made by the player, or gear farmed before: ownGear), or
                # caught by fishing: no droppers, no shop, no auction house
                add('item', o[0], it.get('name'), cnt, [], [], None)
                objs[-1]['fishing' if f.get('fish') else 'carried'] = True
                if f.get('ownGear'): objs[-1]['ownGear'] = True
                continue
            drops = list(f['mobs']) if f.get('mobs') else [n for n in (it.get('npcDrops') or []) if n not in (f.get('exclude') or [])]
            allm = dm(drops[:15])
            if any(spawns(qdb.N.get(str(x['id']))) for x in allm) and not any(on_map(x) for x in allm):
                # only rares of the first 15 are in the open world: a farmable one may be further down the list
                # (Twisted Evils' Cursed Centaur is first, the Nameless Prophet 32nd)
                allm = dm(drops)
            mobs = practical_droppers(allm)
            best = max([m['dropRate'] for m in mobs if m.get('dropRate')] or [None]) if mobs else None
            vend = it.get('vendors') or []
            shops = [v for v in vend if is_shop(qdb.N.get(str(v)), fac)]
            if shops:
                # buy it: faster and safer than farming drops. Vendor spawns are where we go.
                # (the shops are not the quest's spots: the route buys at whichever is handy, so monsters around some
                # far one - Grom'gol's thread vendor among the Carnivorous Weeds for Kodo Hide Bag - guard nothing)
                vp = [sp for v in shops[:6] for sp in spawns(qdb.N.get(str(v)))[:3]]
                add('item', o[0], it.get('name'), cnt, [], [], None)
                objs[-1]['locations'] = clusters(vp)
                objs[-1]['buy'] = {'item': int(o[0]), 'name': it.get('name'), 'count': cnt,
                                   'vendors': [{'npc': v, 'name': (qdb.N.get(str(v)) or {}).get('name'),
                                                'label': 'from ' + str((qdb.N.get(str(v)) or {}).get('name')),
                                                'at': (lambda sp: point(*sp[0]) if sp else None)(spawns(qdb.N.get(str(v))))} for v in shops[:6]]}
                objs[-1]['otherDroppers'] = len(allm)
                continue
            osrc = list(f['objects']) if 'objects' in f else (it.get('objectDrops') or [])   # hand fix: the real objects
            add('item', o[0], it.get('name'), cnt, mobs, osrc[:10], best)
            objs[-1]['otherDroppers'] = len(allm) - len(mobs)
            if vend and not mobs and not osrc:
                # only obtainable from NPCs by talking (not a shop): those NPCs are where we go; their surroundings count
                vp = [sp for v in vend[:6] for sp in spawns(qdb.N.get(str(v)))[:3]]
                pts_all.extend(vp)
                objs[-1]['locations'] = clusters(vp)
                objs[-1]['talkTo'] = [{'npc': v, 'name': (qdb.N.get(str(v)) or {}).get('name')} for v in vend[:6]]
            if not objs[-1]['locations'] and int(o[0]) != (q.get('sourceItemId') or 0) and tradeable(it):
                # nowhere in the world to get it (crafted, skinned, gathered): buy it at our faction's auction house
                ah = AUCTION_HOUSES[fac]
                objs[-1]['locations'] = [dict(a['at'], count=1) for a in ah]
                objs[-1]['buy'] = {'item': int(o[0]), 'name': it.get('name'), 'count': cnt, 'auction': True,
                                   'vendors': [dict(a, label='at the ' + a['city'] + ' Auction House') for a in ah]}
            elif (mobs or osrc) and objs[-1]['locations'] and int(o[0]) != (q.get('sourceItemId') or 0) and tradeable(it):
                # dropped or looted in the world, and sold at the auction house too: the router picks whichever costs
                # the route less (farming earns kill XP, buying saves the work); dropped below when the kills are
                # shared with another objective (buying one would not spare them)
                objs[-1]['auctionAlt'] = {'item': int(o[0]), 'name': it.get('name'), 'count': cnt,
                                          'vendors': [dict(a, label='at the ' + a['city'] + ' Auction House')
                                                      for a in AUCTION_HOUSES[fac]]}
    if len(raw) > 3 and raw[3]:
        # reputation objective [faction, standing]: reach that standing. Sources = monsters whose kills give it
        # (rep per kill, the rank where kills stop counting, the reputation lost with other factions), with locations
        r = raw[3]
        fid = r[0] if isinstance(r, list) else r
        target = r[1] if isinstance(r, list) and len(r) > 1 else 3000
        srcs = []
        for cid, val, maxst, side in KILLREP_BY.get(fid, []):
            n = qdb.N.get(str(cid))
            sp = spawns(n) if n else []
            if not sp or not n.get('maxLevel'): continue
            srcs.append({'npc': cid, 'name': n.get('name'), 'minLevel': n.get('minLevel'), 'maxLevel': n.get('maxLevel'),
                         'rank': qdb.RANK.get(n.get('rank') or 0), 'perKill': val, 'maxStanding': maxst, 'side': side,
                         'spawnCount': len(sp), 'locations': clusters(sp)[:2]})
        # farmable sources only: several spawns and not elite (a single named mob cannot be killed over and over)
        farm = [s for s in srcs if s['spawnCount'] >= 3 and s['rank'] in ('normal', 'rare')]
        srcs = farm or srcs
        srcs.sort(key=lambda s: (-s['perKill'], -s['spawnCount']))
        top = srcs[:1]
        objs.append({'kind': 'reputation', 'faction': fid, 'target': target, 'sources': srcs[:8],
                     'mobs': [{'id': s['npc'], 'name': s['name'], 'minLevel': s['minLevel'], 'maxLevel': s['maxLevel'],
                               'rank': s['rank']} for s in top]})
    if len(raw) > 4 and raw[4]:
        for o in raw[4]:
            if o and o[0] and not dropped(o[0] if not isinstance(o[0], list) else o[0][0]):
                ids = o[0] if isinstance(o[0], list) else [o[0]]
                nm = next((x for x in o[1:] if isinstance(x, str)), None) or (qdb.N.get(str(ids[0])) or {}).get('name')
                # every credited NPC: the seventh injured druid of The Wounds of Betrayal, Pyrewood's last councilmen.
                # Hand fix "mobs": only the credited NPCs the route goes to; the others still give credit in game
                # (Discipline: the Deathguards around Brill, not the ones in Deathknell or out west)
                go = (fx.get(str(ids[0])) or {}).get('mobs') or ids
                stray = [i for i in go if i not in ids]
                if stray:
                    sys.exit(f'quest_objective_fixes.json {qid}/{ids[0]}: {stray} give no credit for this objective')
                add('killcredit', ids[0], nm, cnt_of('killcredit', ids[0], nm), [mobinfo(i) for i in go], [])
    for o in objs:
        # "*" (every kill/item objective) and the objective's own id both apply; the objective's own keys win
        f = dict((fx.get('*') or {}) if o['kind'] in ('kill', 'killcredit', 'item') else {}, **(fx.get(str(o.get('id'))) or {}))
        if not f: continue
        if f.get('name'): o['name'] = f['name']   # the objective line as the quest log shows it (progress matching)
        if f.get('rate'): o['dropRate'] = f['rate']
        for m in o.get('mobs', []):
            if f.get('rate'): m['dropRate'] = f['rate']
            if f.get('level'): m['minLevel'], m['maxLevel'] = f['level']
        if (f.get('talk') or f.get('pickpocket')) and o.get('mobs'):
            # a friendly NPC you talk to, watch, heal or use an item on: where to go, nothing to kill. Pickpocketed: the
            # same, from behind in stealth (the NPC stays hostile: no fight is planned with it)
            o['talkTo'] = [{'npc': m['id'], 'name': m.get('name')} for m in o['mobs']]
            o['mobs'] = []
            if f.get('pickpocket'): o['pickpocket'] = True
        if f.get('gather') and o.get('mobs'):
            # picked up from the ground: the monsters there still make it dangerous, but you do not farm them
            o['dangerMobs'] = o['mobs']
            o['mobs'] = []
            op = [sp for x in o.get('objects') or [] for sp in spawns(qdb.O.get(str(x['id'])))]
            if op: o['locations'] = clusters(op)
        if o['kind'] in ('kill', 'killcredit'):
            o['killsNeeded'] = o['count'] if o.get('mobs') and o['kind'] == 'kill' else None
        elif o['kind'] == 'item':
            o['killsNeeded'] = math.ceil(o['count'] * 100 / max(o.get('dropRate') or 35.0, 1)) if o.get('mobs') else None
        o['handFixed'] = True
    for o in objs:
        if o['kind'] != 'item' or not o.get('mobs'): continue
        y = YIELDS.get(str(o['id']))
        if y and y.get('unread'):
            USED_YIELDS.add(str(o['id']))   # on the backlog: the old estimate stays until it is read
            UNREAD_YIELDS.setdefault(str(o['id']), y.get('name'))
        elif y:
            # the hand-read yield: rate x the average stack items per kill
            USED_YIELDS.add(str(o['id']))
            o['dropRate'] = y['rate']
            o['perDrop'] = (y['stack'][0] + y['stack'][1]) / 2
            for m in o['mobs']:
                if not y.get('mob') or m['id'] == y['mob']: m['dropRate'] = y['rate']
            o['killsNeeded'] = math.ceil(o['count'] * 100 / (y['rate'] * o['perDrop']))
        elif (o.get('killsNeeded') or 0) > YIELD_CHECK_KILLS or (not o.get('dropRate') and (o.get('count') or 0) >= YIELD_CHECK_COUNT):
            NO_YIELD.setdefault(str(o['id']), {})[str(qid)] = (q.get('name'), o.get('name'), o.get('count'), o.get('killsNeeded'))
    if len(raw) > 5 and raw[5]:
        objs.append({'kind': 'spell', 'data': raw[5]})
    if q.get('triggerEnd'):
        te = q['triggerEnd']
        objs.append({'kind': 'explore', 'text': te[0] if isinstance(te, list) else te,
                     'locations': [point(z, p[0], p[1]) for z, ps in qdb._zmap(te[1] if isinstance(te, list) and len(te) > 1 else {}).items() for p in (ps or [])[:4] if p]})
    # the monsters around an objective are looked for only around the spot the route goes to (its first location):
    # spawns of the same droppers in other zones (Dwarven Outfitters' wolves in Elwynn) are never visited, so their
    # neighbours (Mangy Wolves, Defias) must not guard it
    far = set()
    for i, pts in obj_pts:
        o = objs[i]
        locs = o.get('locations') or []
        if o.get('buy') or not locs or not locs[0].get('areaId'): continue
        far.update(p for p in pts if not at_spot(p, locs[0]))
    if far: pts_all = [p for p in pts_all if p not in far]
    return objs, target_ids, pts_all


# how far from an objective's spot (its first location) its spawns still count as the same place
SPOT_YD = 400


def at_spot(p, loc, yd=SPOT_YD):
    z, x, y = p
    if int(z) != int(loc['areaId']): return False
    d = yards(z, (x, y), (loc['x'], loc['y']))
    return d is not None and d <= yd


def fight_mobs(o):
    """the monsters an objective makes you fight. Of several droppers / credited monsters at the objective's spot, you
    pick the lowest-level one with enough spawns (a third of them), unless higher ones attack on sight: every
    aggressive one counts, the neutral ones above it (yellow beasts: Coldridge's level 2 wolves) do not"""
    mobs = [m for m in o.get('mobs', []) if m.get('maxLevel')]
    if len(mobs) < 2: return mobs
    locs = o.get('locations') or []
    loc = locs[0] if locs and locs[0].get('areaId') else None
    near = {}
    for m in mobs:
        sp = spawns(qdb.N.get(str(m['id'])))
        near[m['id']] = sum(1 for p in sp if at_spot(p, loc)) if loc else len(sp)
    local = [m for m in mobs if near[m['id']]] or mobs
    total = sum(near[m['id']] for m in local) or 1
    local.sort(key=lambda m: (m['maxLevel'], m['minLevel'] or 0))
    low = next((m for m in local if near[m['id']] * 3 >= total), local[-1])
    return [low] + [m for m in local if m is not low and m.get('hostile') is not False]


def placeholder(m, qlvl):
    """a level 1 objective NPC that is no fight: a credit marker, a doodad, a spirit you capture, a boss's friendly
    stand-in (Screecher Spirit 3520, Shade of Hakkar 3528, Andorhal Tower One 5097), in a quest of level 8 and up
    (below that a level 1 monster can be the real one). Taken as the fight, its level 1 made the quest grey at once and
    the router dropped it"""
    return (m.get('maxLevel') or 0) <= 1 and (qlvl or 0) >= 8


def extra_fight_mobs(q, qlvl):
    """the monsters the quest's extra objectives name (QuestieDB extraObjectives: [icon, text, ..., [["monster", id]]])"""
    out = []
    for eo in q.get('extraObjectives') or []:
        for ref in (eo[4] if len(eo) > 4 and isinstance(eo[4], list) else []):
            if not (isinstance(ref, list) and len(ref) == 2 and ref[0] == 'monster'): continue
            n = qdb.N.get(str(ref[1])) or {}
            m = {'id': ref[1], 'name': n.get('name'), 'minLevel': n.get('minLevel'), 'maxLevel': n.get('maxLevel'),
                 'rank': qdb.RANK.get(n.get('rank') or 0, 'normal')}
            if m['maxLevel'] and m['maxLevel'] < 99 and not placeholder(m, qlvl): out.append(m)
    return out


DUNGEON_NAMES = re.compile(r"Ragefire|Deadmines|Wailing Caverns|Shadowfang|Blackfathom|Stockade|Gnomeregan|Razorfen|Scarlet Monastery|"
                           r"Uldaman|Zul'Farrak|Maraudon|Atal'Hakkar|Sunken Temple|Blackrock (Depths|Spire)|Dire Maul|Scholomance|"
                           r"Stratholme|Molten Core|Blackwing|Zul'Gurub|Ahn'Qiraj|Onyxia|Naxxramas", re.I)
DELIVERY_ACTION = re.compile(r'\b(use|kill|slay|destroy|eliminate|collect|gather|obtain|recover|retrieve|defeat|fill|search|\d+)\b', re.I)


def finds_turnin_npc(txt, enders):
    """a quest without objectives whose text just sends you to its own turn-in NPC/object ("Find Sergra Darkthorn at
    the Crossroads") is a talk/delivery quest - unless it also asks for an action or leads into a dungeon"""
    low = txt.lower()
    named = any((e.get('name') or '').lower() in low for e in enders if e.get('name'))
    return named and not DELIVERY_ACTION.search(txt) and not DUNGEON_NAMES.search(txt)


# Questie's runtime-only rules (tools/questie_runtime.py): its quest blacklist on Forever (quests it never offers:
# not in the game, duplicates, removed/replaced) and QuestieDB's per-faction Forever corrections
_RT = os.path.join(ROOT, 'data', 'questie_runtime.json')
RUNTIME = json.load(open(_RT, encoding='utf-8')) if os.path.exists(_RT) else {'hidden': {}, 'fixes': {'H': {}, 'A': {}}}

# Hand-checked monster levels (data/quest_fight_levels.json, quest id -> {levels: [lo, hi], elite}) for quests whose
# fight QuestieDB does not describe: kill objectives missing (Reclaiming Ravencrest), a boss you summon, an escort's
# ambush. Used as fightLevels when the quest has none of its own, so "Allowed monster levels" holds them back.
_FL = os.path.join(ROOT, 'data', 'quest_fight_levels.json')
FIGHT_LEVELS = {k: v for k, v in json.load(open(_FL, encoding='utf-8')).items() if not k.startswith('_')} \
    if os.path.exists(_FL) else {}

# Hand-checked chain links QuestieDB lacks (data/quest_prereqs.json, quest id -> its preQuestSingle and/or
# breadcrumbForQuestId/breadcrumbs/availableStartingWith): new Forever chains often come with none, so the router offers a later step before
# the game does, or a breadcrumb the game has already withdrawn. Applied on top of Questie's own fixes for both factions.
_PRE = os.path.join(ROOT, 'data', 'quest_prereqs.json')
PREREQS = {k: v for k, v in json.load(open(_PRE, encoding='utf-8')).items() if not k.startswith('_')} \
    if os.path.exists(_PRE) else {}
_LINKS = ('preQuestSingle', 'breadcrumbForQuestId', 'breadcrumbs', 'availableStartingWith')
for _fac in ('H', 'A'):
    _fx = RUNTIME['fixes'].setdefault(_fac, {})
    for _qid, _pre in PREREQS.items():
        _fix = {k: _pre[k] for k in _LINKS if k in _pre}
        if 'preQuestSingle' in _fix: _fix['preQuestGroup'] = None
        _fx[_qid] = dict(_fx.get(_qid, {}), **_fix)

# Hand-checked reputation needed to pick a quest up (data/quest_rep.json, quest id -> {min: [faction, standing] or
# null, max: [faction, standing] or null}), from the Wowhead Forever pages and comments: new Forever quests come with
# none (Encroaching Corruption: Neutral with Timbermaw Hold), and a few of Questie's are wrong for Forever.
# Replaces Questie's requiredMinRep / requiredMaxRep for both factions.
_REP = os.path.join(ROOT, 'data', 'quest_rep.json')
REPS = {k: v for k, v in json.load(open(_REP, encoding='utf-8')).items() if not k.startswith('_')} \
    if os.path.exists(_REP) else {}
for _fac in ('H', 'A'):
    _fx = RUNTIME['fixes'].setdefault(_fac, {})
    for _qid, _r in REPS.items():
        _fx[_qid] = dict(_fx.get(_qid, {}), requiredMinRep=_r.get('min'), requiredMaxRep=_r.get('max'))

# Hand-checked quest fixes (data/quest_fixes.json): quest id -> what QuestieDB has wrong for WoW Forever, read by hand
# from the quest's Wowhead Forever page and checked online where the page could not settle it, each with its "why"
# (notes/quest_data_fixes/README.md). Nothing writes the file; the build copies its values:
#   hidden: true                     not in WoW Forever: left out, like Questie's own blacklist
#   side: Alliance / Horde / both    who can take it (every race of that side; replaces QuestieDB's races)
#   races: [race names], classes: [class names]   only these (qdb.RACE_BITS / CLASS_BITS names)
#   questLevel, requiredLevel        the quest's level and the level needed to take it (questLevel wins over the
#                                    hand-read level of data/quest_xp.json)
#   repeatable: true / false
#   startedBy, finishedBy: [npc ids] who gives it, who you turn it in to
#   exclusiveTo: [quest ids]         doing any of them closes this one (replaces QuestieDB's list)
#   requiredSourceItems: [item ids]  every item the quest needs besides its objectives (their counts are in
#                                    data/quest_counts.json, read by hand like the rest)
#   closedBy: [quest ids]            completing any of them makes this one unavailable (having them in the log does not)
#   name                             the quest's name, for the reader (not used)
_QFX = os.path.join(ROOT, 'data', 'quest_fixes.json')
QUEST_FIXES = {k: v for k, v in json.load(open(_QFX, encoding='utf-8')).items() if not k.startswith('_')} \
    if os.path.exists(_QFX) else {}
_SIDES = {'Alliance': qdb.ALLIANCE_MASK, 'Horde': qdb.HORDE_MASK, 'both': qdb.ALLIANCE_MASK | qdb.HORDE_MASK}
_QFX_KEYS = {'name', 'why', 'hidden', 'side', 'races', 'classes', 'questLevel', 'requiredLevel', 'repeatable',
             'startedBy', 'finishedBy', 'exclusiveTo', 'requiredSourceItems', 'closedBy'}
for _qid, _f in QUEST_FIXES.items():
    if set(_f) - _QFX_KEYS or not _f.get('why') or _qid not in qdb.Q:
        sys.exit(f'data/quest_fixes.json {_qid}: unknown quest, no "why" or unknown keys {sorted(set(_f) - _QFX_KEYS)}'
                 + (' (XP lives in data/quest_xp.json)' if 'xp' in _f else ''))

# Quest level and XP (data/quest_xp.json, loaded by qdb as qdb.QXP): read by hand from every quest's Wowhead Forever
# page and checked by a second, independent reading (notes/quest_xp/README.md). quest id -> {"level": the quick
# facts' "Level:" (null when the page gives none: QuestieDB's level is used), "xp": the experience of the page's Gains
# section (0 when it shows none: no Gains section, or reputation only), "read": the words read, "by": how it was
# settled}. The XP is what WoW Forever gives at the quest's level, the multiplier of dungeon quests included, and is
# copied as it is. Nothing here estimates, scales or parses one: a quest without an entry stops the build (read its
# page and add it to the table).
NO_XP = {}   # quest id -> name: built quests the table has no entry for
for _fac in ('H', 'A'):
    _fx = RUNTIME['fixes'].setdefault(_fac, {})
    for _qid, _f in QUEST_FIXES.items():
        _fix = {}
        if 'side' in _f: _fix['requiredRaces'] = _SIDES[_f['side']]
        if 'races' in _f: _fix['requiredRaces'] = sum(qdb.RACE_BITS[r] for r in _f['races'])
        if 'classes' in _f: _fix['requiredClasses'] = sum(qdb.CLASS_BITS[c] for c in _f['classes'])
        if 'requiredLevel' in _f: _fix['requiredLevel'] = _f['requiredLevel']
        if 'repeatable' in _f:
            sf = _fx.get(_qid, {}).get('specialFlags', (qdb.Q.get(_qid) or {}).get('specialFlags')) or 0
            _fix['specialFlags'] = (sf & ~1) | (1 if _f['repeatable'] else 0)
        if 'startedBy' in _f: _fix['startedBy'] = [list(_f['startedBy'])]
        if 'finishedBy' in _f: _fix['finishedBy'] = [list(_f['finishedBy'])]
        if 'exclusiveTo' in _f: _fix['exclusiveTo'] = list(_f['exclusiveTo'])
        if 'requiredSourceItems' in _f: _fix['requiredSourceItems'] = list(_f['requiredSourceItems'])
        if 'closedBy' in _f: _fix['closedBy'] = list(_f['closedBy'])
        if _fix: _fx[_qid] = dict(_fx.get(_qid, {}), **_fix)


def gate(q, QF):
    """when Questie offers a quest, beyond level and prerequisites (QuestieDB.IsDoable):
      blockDone   - completing any of these makes it unavailable: exclusiveTo, nextQuestInChain (a later step of its
                    own chain), the quest it is a breadcrumb for, availableUntilCompleted
      blockActive - having any of these in the log makes it unavailable: exclusiveTo, nextQuestInChain, the
                    breadcrumb target, its own breadcrumbs, disabledByQuest
      needActive  - parentQuest: only while that quest is in the log
      needStarted - availableStartingWith: only once that quest is in the log or completed
      altFor      - preQuestGroup entries met by an exclusive alternative ({pre: [quests exclusive to it]})"""
    one = lambda k: [q[k]] if q.get(k) else []
    excl = list(q.get('exclusiveTo') or [])
    g = {'blockDone': sorted(set(excl + one('nextQuestInChain') + one('breadcrumbForQuestId') + one('availableUntilCompleted')
                                 + list(q.get('closedBy') or []))),   # hand fix (data/quest_fixes.json)
         'blockActive': sorted(set(excl + one('nextQuestInChain') + one('breadcrumbForQuestId') + list(q.get('breadcrumbs') or [])
                                   + one('disabledByQuest'))),
         'needActive': q.get('parentQuest') or None, 'needStarted': q.get('availableStartingWith') or None, 'altFor': {}}
    if not q.get('preQuestSingle'):
        for p in q.get('preQuestGroup') or []:
            ex = (QF(p) or {}).get('exclusiveTo') if p > 0 else None
            if ex: g['altFor'][str(p)] = list(ex)
    return g if any(g.values()) else None


def build(fac):
    out = {}
    fixes = RUNTIME['fixes'].get(fac, {})
    QF = lambda i: dict(qdb.Q.get(str(i)) or {}, **fixes.get(str(i), {})) if str(i) in qdb.Q else None
    for qid, q in qdb.Q.items():
        if qid in RUNTIME['hidden']: continue          # Questie never offers it on Forever
        if (QUEST_FIXES.get(qid) or {}).get('hidden'): continue   # hand-checked: not in WoW Forever
        if qid in fixes: q = dict(q, **fixes[qid])
        f = factions(q.get('requiredRaces'))
        if (fac == 'H' and 'Horde' not in f) or (fac == 'A' and 'Alliance' not in f): continue
        hx = qdb.QXP.get(qid)
        if hx is None and (q.get('startedBy') or q.get('finishedBy')): NO_XP[qid] = q.get('name')   # (a stub without giver and ender is never planned)
        hx = hx or {}
        lvl = hx.get('level') or q.get('questLevel')   # the page's level (hand-read), else QuestieDB's
        if 'questLevel' in (QUEST_FIXES.get(qid) or {}): lvl = QUEST_FIXES[qid]['questLevel']   # hand-checked level
        xp, src = hx.get('xp') or 0, hx.get('by')
        objs, targets, pts = objectives(q, fac, qid)
        txt = ' '.join(q.get('objectivesText') or [])
        fight = [m for o in objs for m in fight_mobs(o) + o.get('dangerMobs', []) if m.get('maxLevel') and not placeholder(m, lvl)]
        # the low end stays every target's lowest level (the quest stays worth doing while any of them is), only the
        # top follows fight_mobs
        fight_lo = min([m['minLevel'] for o in objs for m in o.get('mobs', []) + o.get('dangerMobs', [])
                        if m.get('maxLevel') and m.get('minLevel') and not placeholder(m, lvl)] or [None],
                       key=lambda v: 999 if v is None else v)
        if not fight and any(placeholder(m, lvl) for o in objs for m in o.get('mobs', [])):
            # the credit NPC was a placeholder: the monsters you really kill are in the quest's extra objectives
            # (Screecher Spirits 3520: slay Vale Screechers, then use the bramble on their corpses)
            fight = extra_fight_mobs(q, lvl)
        guards = near_hostiles(pts, fac, targets)
        starters = giver(q.get('startedBy'))
        # the spots you must reach besides the objectives: object givers / turn-ins (a strongbox in a cave, a book in an
        # enemy camp; NPC givers stand in camps and towns) and the hand-written sub-steps (a cave's way in). The Hidden
        # Key (328) has no objectives at all: its strongbox among the Kurzen set no level floor and it was routed at 30
        # (a sub-step standing on a quest NPC - "Talk to Officer Garush", "Find Tokal at the Booty Bay inn" - only points
        # at the giver: the city around it holds the other side's guards, not monsters to get past)
        ge = starters + giver(q.get('finishedBy'))
        npc_at = [(s0['areaId'], s0['x'], s0['y']) for g in ge if g['kind'] == 'npc' for s0 in (g.get('spawns') or [])]
        extra = [(s0['areaId'], s0['x'], s0['y']) for g in ge if g['kind'] == 'object' for s0 in (g.get('spawns') or [])[:3]] + [
            p for p in note_points(qid)
            if not any(UIMAP.get(p[0]) == UIMAP.get(a) and (yards(p[0], p[1:], (x, y)) or 99) <= 15 for a, x, y in npc_at)]
        if extra:
            guards = merge_hostiles(guards, near_hostiles(extra, fac, targets))
        oc = outer_cave_hostiles(pts + extra, fac, targets)
        if oc:
            guards = merge_hostiles(guards, oc)
        if ESCORT_RE.search(txt) and not fight:
            # escorts: you fight the local mobs that ambush; use the normal hostiles around the start and end points
            sp = [(s0['areaId'], s0['x'], s0['y']) for st in starters for s0 in (st.get('spawns') or [])[:3]]
            for o in objs:
                sp += [(l['areaId'], l['x'], l['y']) for l in o.get('locations', [])[:3]]
            allarea = near_hostiles(sp, fac, targets, 120)
            area = [h for h in allarea if h['rank'] == 'normal' and h['maxLevel']]
            if area:
                area.sort(key=lambda h: h['maxLevel'])
                lo = area[len(area) // 4]['minLevel'] or area[0]['maxLevel']; hi = area[(3 * len(area)) // 4]['maxLevel']
                fight = [{'minLevel': lo, 'maxLevel': hi, 'rank': 'normal'}]
        if not fight and qid in FIGHT_LEVELS:
            # hand-checked: the fight QuestieDB does not list (missing kill objectives, summoned bosses, ambushes)
            fo = FIGHT_LEVELS[qid]
            fight = [{'minLevel': fo['levels'][0], 'maxLevel': fo['levels'][1], 'rank': 'elite' if fo.get('elite') else 'normal'}]
        enders = giver(q.get('finishedBy'))
        # items a quest needs that have no source of their own, when the quest starts at an object (a pack, a chest, a
        # wrecked raft): they come out of that object (It's a Secret to Everybody 3845: compass, map, key in A Small Pack)
        # only when that object is where a prerequisite quest ended (you opened it): 3844 ends at A Small Pack and 3845
        # starts there. Objects that just start a quest (Felwood's corrupted flowers needing Cenarion Plant Salve) do not hold the items.
        pre_end_objs = {o for p in (q.get('preQuestSingle') or []) + (q.get('preQuestGroup') or [])
                        for o in (((qdb.Q.get(str(p)) or {}).get('finishedBy') or [None, None]) + [None, None])[1] or []}
        sobj = [s0 for g in starters if g.get('kind') == 'object' and g.get('id') in pre_end_objs for s0 in (g.get('spawns') or [])[:1]]
        if sobj:
            for o in objs:
                if o['kind'] == 'item' and not o.get('locations') and o.get('id') != q.get('sourceItemId'):
                    o['locations'] = [dict(sobj[0], count=1)]; o['fromStartObject'] = True
        flags = {
            # (Craftsman's Writs: every page says 'Type: Daily'; QuestieDB dropped their flag in 2026-12)
            'repeatable': bool((q.get('specialFlags') or 0) & 1) or (q.get('name') or '').startswith("Craftsman's Writ"),
            'dungeon': qdb.is_dungeon_quest(q),
            'escort': bool(ESCORT_RE.search(txt)),
            'timed': bool(re.search(r'time limit|within \d+ minutes|before time', txt, re.I)),
            'pvp': str(qid) in PVP,   # hand-read (data/pvp_quests.json)
            'event': bool(EVENT_RE.search(q.get('name') or '')) or (lvl or 0) >= 60 and (q.get('requiredLevel') or 0) <= 1,
            'itemStarted': bool(starters) and all(s['kind'] == 'item' or s.get('name') == 'Flesh Eater' for s in starters),
            # an objective we cannot place (no spawn, vendor or object location; crafted items) -> the router cannot do it.
            # No objectives at all: a talk/delivery quest only when the text says so and asks for no action.
            'unknownObjectives': (bool(objs) and any(o['kind'] in ('item', 'kill', 'killcredit', 'object') and not o.get('locations')
                                                      and o.get('id') != q.get('sourceItemId') and not o.get('carried')
                                                      for o in objs)) or
                                 any(o['kind'] == 'reputation' and not o.get('sources') for o in objs) or
                                 not objs and (not txt.strip() or (bool(re.search(r'\b(use|kill|slay|destroy|collect|gather|obtain|recover|retrieve|defeat|fill|'
                                                                 r'find (?!out)|search|\d+)\b', txt, re.I)) and not finds_turnin_npc(txt, enders))),
            'eliteTarget': str(qid) in ELITE,   # Blizzard's tag only (data/elite_quests.json)
            'classQuest': bool(q.get('requiredClasses')),
            # gathering professions: a herb (7/9) or ore/stone (7/7) objective that only comes from nodes, not from monsters
            # or shops, needs Herbalism / Mining
            'profession': bool(q.get('requiredSkill')) or any(
                o['kind'] == 'item' and not o.get('mobs') and not o.get('buy') and o.get('objects')
                and (qdb.I.get(str(o['id'])) or {}).get('class') == 7 and (qdb.I.get(str(o['id'])) or {}).get('subClass') in (7, 9)
                for o in objs) or any(o.get('fishing') for o in objs),   # hand fix: caught by fishing
            # content the client no longer offers (Season of Discovery stubs such as the Nightmare Incursion missions)
            # Nightmare Incursions (all "Mission I-XVIII" dailies) are gone on Forever (Wowhead Forever: "no longer
            # available"); QuestieDB still carries real text for some (Duskwood)
            'removed': 'no longer available' in txt.lower() or 'nightmare incursion' in (txt + ' ' + (q.get('name') or '')).lower()
                       or bool(re.match(r"^[\w' ]+ Mission [IVX]+: ", q.get('name') or '')),
        }
        # time estimate (minutes, excluding travel between hubs)
        # per objective: minutes of work and the kills it takes ([[count, mobLevel], ...] -> mob XP), including
        # incidental kills: normal monsters within 15 yd of objects/ground items that you have to clear to loot them
        # objectives fed by the same monsters overlap (four book pages from the same trolls, "kill 10 X and bring 5 Y
        # from X"): every kill counts for all of them, so the group needs max(kills), done at the first such objective
        def mob_ids(o):
            return {m['id'] for m in o.get('mobs', [])} if (o['kind'] in ('kill', 'killcredit') or (o['kind'] == 'item' and o.get('mobs'))) else set()
        def need(o):
            return o.get('killsNeeded') or (o.get('count') if o['kind'] != 'item' else 0) or 1
        group = list(range(len(objs)))
        def root(i):
            while group[i] != i: i = group[i]
            return i
        for i in range(len(objs)):
            for j in range(i):
                if mob_ids(objs[i]) & mob_ids(objs[j]): group[root(i)] = root(j)
        gmax, gfirst, gitems = {}, {}, {}
        for i, o in enumerate(objs):
            if mob_ids(o):
                r = root(i); gmax[r] = max(gmax.get(r, 0), need(o)); gfirst.setdefault(r, i)
                if o['kind'] == 'item': gitems[r] = gitems.get(r, 0) + 1
        for r, m in gitems.items():   # waiting for the last of m random drops: about H(m) times one drop's kills
            if m > 1: gmax[r] = math.ceil(gmax[r] * sum(1 / k for k in range(1, m + 1)))
        for oi, o in enumerate(objs):
            if o.get('auctionAlt') and sum(1 for j in range(len(objs)) if mob_ids(objs[j]) and root(j) == root(oi)) > 1:
                del o['auctionAlt']
        t = 1.0
        for oi, o in enumerate(objs):
            pts_o = o.pop('_pts', None) or []
            kl, w = [], 0.0
            if mob_ids(o) and gfirst.get(root(oi)) != oi:
                o['sharedKills'] = True          # its kills are counted with the first objective of the group
                w += 0.2
            elif o['kind'] in ('kill', 'killcredit') or (o['kind'] == 'item' and o.get('mobs')):
                n = gmax.get(root(oi)) or need(o)
                lvls = [((m.get('minLevel') or m['maxLevel']) + m['maxLevel']) / 2 for m in o.get('mobs', []) if m.get('maxLevel')]
                if lvls: kl.append([n, round(min(lvls))])
                w += n * 0.5
            elif o.get('buy'): w += 1.0 if o['buy'].get('auction') else 0.5
            elif o['kind'] in ('item', 'object'):
                w += (o.get('count') or 1) * 0.4
                g = [h for h in near_hostiles(pts_o, fac, targets, 15) if h['rank'] == 'normal' and h['maxLevel'] and (h.get('spawnCount') or 0) > 2]
                if g:
                    n = math.ceil(min(o.get('count') or 1, 8) * 0.5)
                    lv = sorted(((h['minLevel'] or h['maxLevel']) + h['maxLevel']) / 2 for h in g)[len(g) // 2]
                    kl.append([n, round(lv)]); w += n * 0.5
            elif o['kind'] == 'explore': w += 1.0
            if kl: o['kills'] = kl
            o['minutes'] = round(w, 1)
            t += w
        if flags['escort']: t += 6
        # hands in gear farmed before (quest_objective_fixes ownGear): planned only as a step of a checked chain (set
        # only when true, like the hand flags below)
        if any(o.get('ownGear') for o in objs): flags['ownGear'] = True
        spread = 0
        for o in objs:
            locs = o.get('locations') or []
            if len(locs) > 1:
                spread += sum((yards(locs[0]['areaId'], (locs[0]['x'], locs[0]['y']), (l['x'], l['y'])) or 0) for l in locs[1:4] if l['areaId'] == locs[0]['areaId']) / 3
        t += spread / 7.0 / 60
        out[qid] = {
            'id': int(qid), 'name': re.sub(r'\s*<(?:NYI|TXT)>', '', q.get('name') or '') or None, 'questLevel': lvl, 'requiredLevel': q.get('requiredLevel'),
            'requiredMaxLevel': q.get('requiredMaxLevel'), 'factions': f,
            'races': bits(q.get('requiredRaces'), RACES) if q.get('requiredRaces') and (len(f) < 2 or q['requiredRaces'] & 0xFF != 0xFF) else [],
            'classes': bits(q.get('requiredClasses'), CLASSES),
            'reputation': {'min': q.get('requiredMinRep'), 'max': q.get('requiredMaxRep')} if q.get('requiredMinRep') or q.get('requiredMaxRep') else None,
            'repReward': q.get('reputationReward') or [],   # [[faction, amount]] gained on turn-in
            'skill': q.get('requiredSkill'), 'spell': q.get('requiredSpell'),
            # Questie checks preQuestGroup only when there is no preQuestSingle; negative entries: that quest exactly
            'prereqAll': [] if q.get('preQuestSingle') else [abs(p) for p in q.get('preQuestGroup') or []],
            'prereqAny': q.get('preQuestSingle') or [], 'gate': gate(q, QF),
            'exclusiveTo': q.get('exclusiveTo') or [], 'next': q.get('nextQuestInChain'),
            'breadcrumbFor': q.get('breadcrumbForQuestId'), 'breadcrumbs': q.get('breadcrumbs') or [],
            'parent': q.get('parentQuest'), 'children': q.get('childQuests') or [], 'inGroupWith': q.get('inGroupWith') or [],
            'zone': zname(q['zoneOrSort']) if (q.get('zoneOrSort') or 0) > 0 else q.get('zoneOrSort'),
            'xp': {'base': xp, 'level': lvl, 'source': src},
            'start': starters, 'end': enders, 'objectives': objs, 'objectivesText': txt,
            'fightLevels': [min([m['minLevel'] for m in fight] + ([fight_lo] if fight_lo else [])), max(m['maxLevel'] for m in fight)] if fight else None,
            # every elite, boss and unique named monster (they block the objective at whatever radius the player
            # picks), plus the nearest others
            'nearbyHostiles': [h for i, h in enumerate(guards) if i < 15 or h['rank'] != 'normal' or (h.get('spawnCount') or 99) <= 2],
            'approach': approach_danger([(s0['areaId'], s0['x'], s0['y']) for g in starters + enders for s0 in (g.get('spawns') or [])[:2]]
                                        + [(l['areaId'], l['x'], l['y']) for o in objs for l in (o.get('locations') or [])[:2] if l.get('areaId')],
                                        fac, targets),
            'pathMobs': path_mobs(starters, enders, objs, fac, targets),
            # the monsters its kill and drop objectives count (other quests' walks through them help it along)
            'targetMobs': sorted({int(m['id']) for o in objs if o.get('kills') for m in o.get('mobs') or [] if m.get('id')})[:12],
            'items': {'provided': q.get('sourceItemId'), 'required': q.get('requiredSourceItems') or [],
                      'buyable': [b for o in objs for b in o.get('buyFrom', [])], 'rewards': REWARDS.get(qid, [])[:8]},
            'flags': flags, 'minutes': round(t, 1),
        }
        tag_dungeon(out[qid], q)
    return out


# ---- dungeon quests: which dungeon (data/dungeons.json from tools/dungeons.py), which objectives are done inside
# (the run completes them), whether the giver/ender stands inside. Inside objectives have no map positions, so they
# no longer make the quest "unknownObjectives".
_DMAP = None


def _dmap():
    global _DMAP
    if _DMAP is None:
        import dungeons
        par = dungeons.subzones()
        path = os.path.join(ROOT, 'data', 'dungeons.json')
        D = json.load(open(path)) if os.path.exists(path) else {}
        _DMAP = {}
        for did, d in D.items():
            for a in d['ids']: _DMAP[a] = int(did)
        for sub, p in par.items():
            if p in _DMAP and sub not in _DMAP: _DMAP[sub] = _DMAP[p]
    return _DMAP


_DTAGS = None


def _dtags():
    """hand tags from notes/quest_steps/dungeons.txt (tools/merge_quest_steps.py): quests Questie files under a class,
    holiday or chain although a 5-player dungeon run does their objectives"""
    global _DTAGS
    if _DTAGS is None:
        path = os.path.join(ROOT, 'data', 'dungeon_tags.json')
        _DTAGS = {int(k): v for k, v in json.load(open(path)).items()} if os.path.exists(path) else {}
    return _DTAGS


_ENTRANCES = None


def _at_entrance(l):
    """a location with no position (inside an instance) or within 2 map units of a dungeon entrance on its map"""
    global _ENTRANCES
    if _ENTRANCES is None:
        path = os.path.join(ROOT, 'data', 'dungeons.json')
        D = json.load(open(path)) if os.path.exists(path) else {}
        _ENTRANCES = [e for d in D.values() for e in d.get('entrances') or []]
    if (l.get('x') if l.get('x') is not None else -1) < 0: return True
    return any(e.get('uiMap') == l.get('uiMap') and abs(e['x'] - l['x']) < 2 and abs(e['y'] - l['y']) < 2 for e in _ENTRANCES)


def tag_dungeon(o, q):
    dm = _dmap()
    tag = _dtags().get(o['id']) or {}
    tagged = tag.get('dungeon')
    if tag.get('class'):    # Forever copies of class quests that Questie leaves open to every class
        o['classes'] = [tag['class']]; o['flags']['classQuest'] = True
    if (q.get('zoneOrSort') or 0) in dm or tagged: o['flags']['dungeon'] = True   # Questie misses some (Shaper's Terrace)
    if not o['flags'].get('dungeon'): return
    did = tagged or dm.get(q.get('zoneOrSort') or 0)
    # several dungeons (Show Me the Money!'s Real drops from the bosses of any 55+ dungeon): inside any of them
    alts = tag.get('dungeons')
    inside_zone = lambda z: z is not None and dm.get(z) is not None and (did is None or dm.get(z) == did
                                                                         or (alts and dm.get(z) in alts))
    for ob in o['objectives']:
        zs = [(qdb.N.get(str(m['id'])) or {}).get('zoneID') for m in ob.get('mobs', [])]
        zs += [(qdb.O.get(str(x['id'])) or {}).get('zoneID') for x in ob.get('objects', [])]
        if did is None:
            did = next((dm[z] for z in zs if z in dm), None)
        # (an item already in the bags is not looted in the run: State Secrets' Document Box, from More Valuable Than Gold)
        if ob['kind'] in ('item', 'kill', 'killcredit', 'object') and not ob.get('carried')                 and (any(inside_zone(z) for z in zs) or not ob.get('locations')):
            ob['inDungeon'] = True
        # an area to explore inside: Questie gives it no position, or puts it at the entrance (Zul'Farrak's Tablet of
        # Theka)
        if ob['kind'] == 'explore' and (not ob.get('locations') or any(_at_entrance(l) for l in ob['locations'])):
            ob['inDungeon'] = True
    if did is None:
        # every objective is something the player already carries (Tier 0.5's Dungeon Set pieces): nothing inside
        if any(ob.get('carried') for ob in o['objectives']) and all(ob.get('carried') for ob in o['objectives']
                                                                    if ob['kind'] in ('item', 'kill', 'killcredit', 'object')):
            o['flags']['dungeon'] = False
        return
    # no giver / turn-in in the data for a hand-tagged quest: it starts or ends inside (Mason Connery in his Alcaz cell;
    # The Secret Prison completes in the prison and pushes Somber News)
    giver_inside = lambda gl: (not gl and bool(tagged)) or bool(gl) and all(not g.get('spawns') or inside_zone((qdb.N.get(str(g.get('id'))) or {}).get('zoneID')) for g in gl)
    sin, ein = giver_inside(o['start']), giver_inside(o['end'])
    if not tagged and not sin and not ein and not any(ob.get('inDungeon') for ob in o['objectives']):
        # filed under the dungeon but nothing of it is inside: monsters in the open-world caves and tunnels in front of
        # the portal (the Deadmines' Moonbrook tunnel, the Wailing Caverns' outer cave, Uldaman's dig site) or a talk /
        # delivery step of its chain. Linked to its dungeon as nearDungeon: an ordinary quest (no dungeon setting
        # needed, its own level window) that checked dungeons and "right now" take along; one with elite monsters goes
        # with the run's group while dungeon quests are on, else it is an ordinary elite quest (nq_src/Router.lua
        # DungeonOf)
        o['flags']['dungeon'] = False
        o['nearDungeon'] = did
        return
    o['dungeon'] = did
    if alts: o['dungeons'] = list(alts)
    o['startInDungeon'] = sin
    o['endInDungeon'] = ein
    # only objectives outside the dungeon can make it undoable now
    o['flags']['unknownObjectives'] = any(ob['kind'] in ('item', 'kill', 'killcredit', 'object') and not ob.get('locations')
                                          and not ob.get('inDungeon') and not ob.get('carried') for ob in o['objectives'])


if __name__ == '__main__':
    tabs = {fac: build(fac) for fac in sys.argv[1:] or ['H', 'A']}
    if NO_COUNT:
        # no guessing: every count is read by hand from the quest's Wowhead page (notes/quest_counts/README.md)
        for (qid, key), (qname, oname) in sorted(NO_COUNT.items(), key=lambda kv: (int(kv[0][0]), kv[0][1])):
            print(f'  quest {qid} "{qname}": {key} "{oname}"')
        sys.exit(f'{len(NO_COUNT)} objectives have no hand-read count in data/quest_counts.json (listed above): read each '
                 f'quest\'s Wowhead page and add them. Nothing was written.')
    if NO_XP:
        # no guessing: every level and XP is read by hand from the quest's Wowhead page (notes/quest_xp/README.md)
        for qid, qname in sorted(NO_XP.items(), key=lambda kv: int(kv[0])):
            print(f'  quest {qid} "{qname}"')
        sys.exit(f'{len(NO_XP)} quests have no hand-read level and XP in data/quest_xp.json (listed above): read each '
                 f'quest\'s Wowhead page and add them. Nothing was written.')
    if NO_YIELD:
        # no guessing: a big farm's drop rate and stack size are read by hand (notes/drop_yields/README.md)
        for iid, qs in sorted(NO_YIELD.items(), key=lambda kv: int(kv[0])):
            for qid, (qname, iname, cnt, kills) in sorted(qs.items(), key=lambda kv: int(kv[0])):
                print(f'  item {iid} "{iname}" x{cnt} ({kills} kills): quest {qid} "{qname}"')
        sys.exit(f'{len(NO_YIELD)} dropped items have no hand-read yield in data/drop_yields.json (listed above): read '
                 f'each item\'s Wowhead page and add them. Nothing was written.')
    if UNREAD_YIELDS:
        print(f'{len(UNREAD_YIELDS)} dropped items still wait for their hand reading (data/drop_yields.json "unread"); '
              f'their kills are the old estimate (one item per drop, 35% without a rate)')
    # items of quests Questie hides (raids of a later content phase) keep their reading for when they open
    later = {str(i) for k in RUNTIME['hidden'] for q in [qdb.Q.get(k) or {}]
             for o in [q.get('objectives') or []] for g in [o.get('3') if isinstance(o, dict) else o[2] if len(o) > 2 else None]
             for i in [x[0] for x in (g.values() if isinstance(g, dict) else g or []) if x] + list(q.get('requiredSourceItems') or [])}
    left_y = sorted(set(YIELDS) - USED_YIELDS - later, key=int)
    if left_y:
        sys.exit(f'{len(left_y)} items in data/drop_yields.json are no built quest\'s drop: {", ".join(left_y[:20])}. '
                 f'Remove them by hand. Nothing was written.')
    built = {qid for tab in tabs.values() for qid in tab}
    left = sorted(((qid, k) for qid in built for k, v in (HAND_COUNTS.get(qid) or {}).items()
                   if isinstance(v, dict) and (qid, k) not in USED_COUNTS), key=lambda x: (int(x[0]), x[1]))
    if left:
        # the table stays exact: a hand fix that swaps or drops an objective takes its count out of the table by hand
        for qid, k in left:
            print(f'  quest {qid} "{HAND_COUNTS[qid].get("name")}": {k}')
        sys.exit(f'{len(left)} counts in data/quest_counts.json belong to no objective of their quest (listed above): '
                 f'remove or rename them by hand. Nothing was written.')
    for fac, tab in tabs.items():
        json.dump(tab, open(os.path.join(ROOT, 'data', f'questdb_{fac}.json'), 'w'))
        with open(os.path.join(ROOT, 'data', f'questdb_{fac}.csv'), 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh)
            w.writerow(['id', 'name', 'qlvl', 'reqlvl', 'races', 'classes', 'rep', 'zone', 'xp', 'xp_src', 'fight_lo', 'fight_hi',
                        'elite_target', 'near_hostile_max', 'near_elite', 'start', 'start_zone', 'start_xy', 'end', 'end_zone', 'end_xy',
                        'prereq_all', 'prereq_any', 'next', 'minutes', 'dungeon', 'escort', 'repeatable', 'event', 'item_started', 'buyable'])
            for q in tab.values():
                s = (q['start'] or [{}])[0]; e = (q['end'] or [{}])[0]
                sp = (s.get('spawns') or [{}])[0]; ep = (e.get('spawns') or [{}])[0]
                nh = q['nearbyHostiles']
                w.writerow([q['id'], q['name'], q['questLevel'], q['requiredLevel'], '/'.join(q['races']), '/'.join(q['classes']),
                            json.dumps(q['reputation']) if q['reputation'] else '', q['zone'], q['xp']['base'], q['xp']['source'],
                            *(q['fightLevels'] or ['', '']), q['flags']['eliteTarget'],
                            max([h['maxLevel'] for h in nh if h['minYards'] <= GUARD_DEFAULT] or ['']),
                            ';'.join(f"{h['name']}{h['maxLevel']}@{h['minYards']}yd" for h in nh if h['rank'] != 'normal' and h['minYards'] <= GUARD_DEFAULT)[:120],
                            s.get('name'), sp.get('zone'), f"{sp.get('x')},{sp.get('y')}" if sp else '',
                            e.get('name'), ep.get('zone'), f"{ep.get('x')},{ep.get('y')}" if ep else '',
                            ' '.join(map(str, q['prereqAll'])), ' '.join(map(str, q['prereqAny'])), q['next'] or '', q['minutes'],
                            q['flags']['dungeon'], q['flags']['escort'], q['flags']['repeatable'], q['flags']['event'], q['flags']['itemStarted'],
                            ';'.join(b['name'] or '' for b in q['items']['buyable'])])
        print(fac, len(tab), 'quests')
