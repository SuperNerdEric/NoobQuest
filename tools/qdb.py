"""Shared loader/helpers over the extracted QuestieDB Forever JSON.

Import from other tools:  sys.path.insert(0, tools_dir); import qdb
"""
import json, os, re, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# the WoW Forever client folder (Interface/AddOns holds QuestieDB, ShortestPathForever); override with NOOBQUEST_WOW
WOW = os.environ.get('NOOBQUEST_WOW', r'D:\World of Warcraft\_forever_')
ADDONS = os.path.join(WOW, 'Interface', 'AddOns')
QDB = os.path.join(ADDONS, 'QuestieDB')
DATA = os.path.join(ROOT, 'data')

ALLIANCE_MASK = 1 | 4 | 8 | 64 | (1 << 32)
HORDE_MASK = 2 | 16 | 32 | 128 | (1 << 33)
RACE_BITS = {'Human': 1, 'Orc': 2, 'Dwarf': 4, 'NightElf': 8, 'Undead': 16, 'Tauren': 32,
             'Gnome': 64, 'Troll': 128, 'SkyborneA': 1 << 32, 'SkyborneH': 1 << 33}
CLASS_BITS = {'Warrior': 1, 'Paladin': 2, 'Hunter': 4, 'Rogue': 8, 'Priest': 16, 'Shaman': 64,
              'Mage': 128, 'Warlock': 256, 'Druid': 1024}
RANK = {0: 'normal', 1: 'elite', 2: 'rare-elite', 3: 'boss', 4: 'rare'}


def _load(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return json.load(f)


Q = _load('quests.json')
N = _load('npcs.json')
# hand-checked NPC places (data/npc_place_fixes.json): NPCs QuestieDB files under a zone with no usable map (Blackrock
# Mountain) get their Wowhead Forever pin instead
for _nid, _fx in _load('npc_place_fixes.json').items():
    if _nid.startswith('_') or _nid not in N: continue
    N[_nid] = dict(N[_nid], spawns={str(_fx['zone']): [list(p) for p in _fx['spawns']]}, zoneID=_fx['zone'])
O = _load('objects.json')
# hand-checked corrections to single NPCs (side they are friendly to) and objects (places): data/entity_fixes.json
_EF = _load('entity_fixes.json')
for _nid, _fx in _EF['npcs'].items():
    if _nid in N: N[_nid] = dict(N[_nid], friendlyToFaction=_fx['friendly'])
for _oid, _fx in _EF['objects'].items():
    if _oid in O: O[_oid] = dict(O[_oid], spawns=_fx['spawns'])
I = _load('items.json')
# quest id -> {"level", "xp", "from", "read", "by", ...}: each quest's level and XP, read by hand from its Wowhead
# Forever page (data/quest_xp.json, edited by hand only: notes/quest_xp/README.md)
QXP = {k: v for k, v in _load('quest_xp.json').items() if not k.startswith('_')}


def _zone_names():
    s = open(os.path.join(QDB, 'src/corrections/enum/zones.lua'), encoding='utf-8').read()
    out = {}
    for m in re.finditer(r'^\s*([A-Z0-9_]+)\s*=\s*(\d+),', s, re.M):
        out.setdefault(int(m.group(2)), m.group(1).replace('_', ' ').title())
    return out


def _dungeons():
    s = open(os.path.join(QDB, 'support/Forever/Zones/dungeons.lua'), encoding='utf-8').read()
    out = {}
    for m in re.finditer(r'^\s*\[(\d+)\] = \{"([^"]+)",(nil|\{[\d,]*\})', s, re.M):
        out[int(m.group(1))] = m.group(2)
        if m.group(3) != 'nil':
            for a in re.findall(r'\d+', m.group(3)):
                out[int(a)] = m.group(2)
    return out


def _uimap():
    s = open(os.path.join(QDB, 'support/Forever/Zones/areaIdToUiMapId.lua'), encoding='utf-8').read()
    out = {}
    for m in re.finditer(r'\[(\d+)\]\s*=\s*(\d+),', s):
        out.setdefault(int(m.group(1)), int(m.group(2)))
    return out


# Zone names, dungeon areas and area -> uiMap come from the QuestieDB addon in the client folder. Without a client
# (CI: .github/workflows/bench.yml) they come from data/qdb_enums.json, a snapshot of the same tables; it is
# rewritten here whenever the client folder is present, so it follows QuestieDB updates.
ENUMS = os.path.join(DATA, 'qdb_enums.json')
if os.path.isdir(QDB):
    ZONE = _zone_names()
    DUNGEON = _dungeons()
    # Forever-new instances (from RXP dungeon-quest guide list); Blackmaw Hold treated as instance
    # to be safe. Include every sub-area id whose enum name starts with these prefixes.
    _NEW_INST = ('HALL_OF_THANES', 'THE_HALL_OF_THANES', 'RUINS_OF_LORDAERON', 'EXCAVATION_SITE',
                 'CITY_OF_DALARAN', 'THE_DROWNED_CITY', 'DROWNED_CITY', 'KROLDOK', 'KROL',
                 'ALCAZ_PRISON', 'BLACKMAW_HOLD')
    for _m in re.finditer(r'^\s*([A-Z0-9_]+)\s*=\s*(\d+),',
                          open(os.path.join(QDB, 'src/corrections/enum/zones.lua'), encoding='utf-8').read(), re.M):
        if _m.group(1).startswith(_NEW_INST):
            if not _m.group(1).endswith('EXTERIOR'):
                DUNGEON.setdefault(int(_m.group(2)), _m.group(1).replace('_', ' ').title())
    UIMAP = _uimap()
    _snap = json.dumps({'zone': ZONE, 'dungeon': DUNGEON, 'uimap': UIMAP}, separators=(',', ':'), sort_keys=True)
    if not os.path.exists(ENUMS) or open(ENUMS, encoding='utf-8').read() != _snap:
        open(ENUMS, 'w', encoding='utf-8').write(_snap)
else:
    _e = json.load(open(ENUMS, encoding='utf-8'))
    ZONE, DUNGEON, UIMAP = ({int(k): v for k, v in _e[n].items()} for n in ('zone', 'dungeon', 'uimap'))


def zname(zid):
    zid = int(zid)
    return DUNGEON.get(zid) or ZONE.get(zid) or str(zid)


def for_faction(q, faction, race=None):
    r = q.get('requiredRaces') or 0
    if r == 0:
        return True
    if race:
        return bool(r & RACE_BITS[race])
    return bool(r & (ALLIANCE_MASK if faction == 'A' else HORDE_MASK))


def class_ok(q, cls=None):
    c = q.get('requiredClasses') or 0
    return c == 0 if cls is None else (c == 0 or bool(c & CLASS_BITS[cls]))


def npc_friendly(nid, faction):
    n = N.get(str(nid))
    if not n: return False
    f = n.get('friendlyToFaction') or ''
    return faction in f


def _zmap(sp):
    """CBOR maps with keys 1..n decode as arrays (zone 1 = Dun Morogh); normalise to dict."""
    if not sp: return {}
    if isinstance(sp, list):
        if len(sp) == 1 or not (sp and isinstance(sp[0], list) and sp[0] and isinstance(sp[0][0], (int, float))):
            return {str(i + 1): v for i, v in enumerate(sp) if v}
        return {'1': sp}
    return sp


def spawn_list(ent):
    """[(zoneId, x, y)] for npc/object record."""
    out = []
    for z, pts in _zmap(ent.get('spawns')).items():
        for p in pts or []:
            if p and len(p) >= 2 and p[0] is not None and p[0] >= 0:
                out.append((int(z), p[0], p[1]))
    return out


def centroid(pts):
    if not pts: return None
    from collections import Counter
    z = Counter(p[0] for p in pts).most_common(1)[0][0]
    pp = [p for p in pts if p[0] == z]
    return (z, round(sum(p[1] for p in pp) / len(pp), 1), round(sum(p[2] for p in pp) / len(pp), 1))


def giver_locs(lst):
    """startedBy/finishedBy -> list of (kind,id,name,(zone,x,y))."""
    out = []
    if not lst: return out
    kinds = ('npc', 'object', 'item')
    for ki, ids in enumerate(lst):
        for i in ids or []:
            if ki == 0 and str(i) in N:
                e = N[str(i)]; out.append(('npc', i, e.get('name'), centroid(spawn_list(e))))
            elif ki == 1 and str(i) in O:
                e = O[str(i)]; out.append(('object', i, e.get('name'), centroid(spawn_list(e))))
            elif ki == 2 and str(i) in I:
                out.append(('item', i, I[str(i)].get('name'), None))
    return out


def objective_mobs(q):
    """Return list of dicts {kind, id, name, minL, maxL, rank, zones, count} for creatures
    to kill and creatures that drop required items."""
    out = []
    obj = q.get('objectives') or []
    if isinstance(obj, dict):
        obj = [obj.get(str(i)) for i in range(1, 7)]
    obj = [(list(g.values()) if isinstance(g, dict) else g) for g in obj]
    # objectives positional groups: creature, object, item, reputation, killcredit, spell
    if len(obj) > 0 and obj[0]:
        for o in obj[0]:
            if o and o[0] is not None:
                out.append(_mob(o[0], 'kill', o[1] if len(o) > 1 else None))
    if len(obj) > 2 and obj[2]:
        for o in obj[2]:
            if not o or o[0] is None: continue
            it = I.get(str(o[0]))
            if not it: continue
            for nid in (it.get('npcDrops') or [])[:12]:
                out.append(_mob(nid, 'drop:' + (it.get('name') or str(o[0])), None))
            for oid in (it.get('objectDrops') or [])[:6]:
                e = O.get(str(oid))
                out.append({'kind': 'loot:' + (it.get('name') or ''), 'id': oid,
                            'name': e.get('name') if e else oid, 'obj': True,
                            'loc': centroid(spawn_list(e)) if e else None})
    if len(obj) > 4 and obj[4]:
        for o in obj[4]:
            if o and o[0]:
                for nid in o[0] if isinstance(o[0], list) else [o[0]]:
                    out.append(_mob(nid, 'killcredit', None))
    return [m for m in out if m]


def _mob(nid, kind, text):
    n = N.get(str(nid))
    if not n:
        return {'kind': kind, 'id': nid, 'name': '?', 'minL': None, 'maxL': None}
    return {'kind': kind, 'id': nid, 'name': n.get('name'), 'minL': n.get('minLevel'),
            'maxL': n.get('maxLevel'), 'rank': RANK.get(n.get('rank') or 0, n.get('rank')),
            'loc': centroid(spawn_list(n)), 'friendly': n.get('friendlyToFaction')}


def is_dungeon_quest(q):
    z = q.get('zoneOrSort') or 0
    # 1216 is Blackmaw Hold Azshara in Forever's zone enum, but as a quest's zoneOrSort it is Classic's Timbermaw Hold
    # quest-log header (Runecloth, Deadwood of the North...: outdoor Felwood quests). Blackmaw Hold quests are still
    # found by their mobs' spawn zone below.
    if z > 0 and z in DUNGEON and z != 1216:
        return True
    for m in objective_mobs(q):
        loc = m.get('loc')
        if loc and loc[0] in DUNGEON:
            return True
    return False


def quest_xp(qid):
    """(level, XP) read by hand from the quest's Wowhead Forever page (data/quest_xp.json); (None, None) if not read"""
    v = QXP.get(str(qid))
    return (v.get('level'), v.get('xp')) if v else (None, None)


def mobs_near(zone, x, y, radius=6.0, hostile_to=None):
    """NPCs with a spawn in `zone` within radius (map %) of x,y. Returns [(name,minL,maxL,rank,count)]."""
    res = {}
    for nid, n in N.items():
        sp = _zmap(n.get("spawns")).get(str(zone))
        if not sp: continue
        if hostile_to and hostile_to in (n.get('friendlyToFaction') or ''):
            continue
        if n.get('npcFlags') and not n.get('minLevel'):
            continue
        c = sum(1 for p in sp if p and p[0] is not None and math.hypot(p[0] - x, p[1] - y) <= radius)
        if c:
            res[nid] = (n.get('name'), n.get('minLevel'), n.get('maxLevel'),
                        RANK.get(n.get('rank') or 0), c)
    return sorted(res.values(), key=lambda r: -r[4])
