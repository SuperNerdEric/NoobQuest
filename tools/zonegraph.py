"""Build data/zonegraph.json: every zone (uiMap) with continent, level range, bounds and name; zone borders
(shared 64-yard cell edges, from SPF ZoneCells = the client's C_Map answers); flight nodes and paths with
seconds; boats/zeppelins/lifts with ride and average wait seconds; portals and dungeon entrances.
Source data: ShortestPathForever/Data (generated from client DB2 build 1.60.1)."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import luatable

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(os.environ.get('NOOBQUEST_WOW', r'D:\World of Warcraft\_forever_'), 'Interface', 'AddOns', 'ShortestPathForever', 'Data') + os.sep

Z = luatable.load(D + 'Zones.lua')
zones, names = Z['Zones'], Z.get('ZoneNames', {})
cells = luatable.load(D + 'ZoneCells.lua')['ZoneCells']
taxi = luatable.load(D + 'Taxi.lua')
routes = luatable.load(D + 'Routes.lua')
lifts = luatable.load(D + 'Transports.lua')
portals = luatable.load(D + 'Portals.lua')

# decode the cell grid: grid[map][(i, j)] = uiMap
grid = {}
for m, g in cells.items():
    i0, j0 = g['i0'], g['j0']
    gm = grid.setdefault(m, {})
    for k, col in enumerate(g['columns']):
        parts = [int(p) for p in col.split()]
        j = j0
        for z, n in zip(parts[0::2], parts[1::2]):
            if z:
                for jj in range(j, j + n): gm[(i0 + k, jj)] = z
            j += n


def zone_at(m, x, y):
    return grid.get(m, {}).get((math.floor(x / 64), math.floor(y / 64)))


# borders: count shared cell edges between different zones
border = {}
for m, gm in grid.items():
    for (i, j), z in gm.items():
        for di, dj in ((1, 0), (0, 1)):
            z2 = gm.get((i + di, j + dj))
            if z2 and z2 != z:
                a, b = sorted((z, z2))
                border[(a, b)] = border.get((a, b), 0) + 1

out = {'source': 'ShortestPathForever Data (client DB2 1.60.1.71139)', 'zones': {}, 'borders': [], 'taxiNodes': {},
       'taxiPaths': [], 'transports': [], 'portals': [], 'entrances': {}}
for u, z in zones.items():
    out['zones'][u] = {'name': names.get(u, str(u)), 'continent': z.get('map'), 'low': z.get('low'), 'high': z.get('high'),
                       'city': z.get('city'), 'inZone': z.get('zone'),
                       'bounds': [z.get('minX'), z.get('minY'), z.get('maxX'), z.get('maxY')]}
for u, n in names.items():
    out['zones'].setdefault(u, {'name': n})
# zones without client bounds that are whole landmasses (Zephras Isle): use the landmass box
for lm in taxi.get('Landmasses', []):
    for u, z in out['zones'].items():
        if z.get('name') == lm.get('name') and not z.get('bounds'):
            z.update({'continent': lm['map'], 'bounds': [lm['minX'], lm['minY'], lm['maxX'], lm['maxY']], 'landmass': True})
# Forever zones the client DB2 export gives no map rectangle for. Calibrated from two flight masters whose map
# position (QuestieDB) and world position (SPF TaxiNodes) are both known:
#   Fayran Elthas 68.71,46.80 = Summit of Eternity (5283.19, -3306.70); Bluebell 55.00,82.77 = Tainted Foothills (4393.52, -2836.35)
# minX 3967 agrees with the zone's western cell edge in ZoneCells (3968). Shen'dralas (2652) has no such pair yet.
CALIBRATED = {2482: {'continent': 1, 'bounds': [3967.3, -4380.2, 6440.7, -949.5], 'low': 50, 'high': 60, 'calibrated': True}}
for u, extra in CALIBRATED.items():
    z = out['zones'].get(u) or out['zones'].get(str(u)) or out['zones'].setdefault(u, {'name': names.get(u, str(u))})
    if not z.get('bounds') or None in z['bounds']: z.update(extra)
for (a, b), n in sorted(border.items()):
    if n >= 2 and a not in (1414, 1415, 947) and b not in (1414, 1415, 947):  # skip single-cell touches and continent maps
        out['borders'].append({'a': a, 'b': b, 'cells': n, 'yards': n * 64})
for nid, n in taxi['TaxiNodes'].items():
    out['taxiNodes'][nid] = {'name': n.get('name'), 'faction': n.get('faction'), 'continent': n.get('map'),
                             'x': n.get('x'), 'y': n.get('y'), 'zone': zone_at(n.get('map'), n.get('x'), n.get('y'))}
for p in taxi['TaxiPaths']:
    out['taxiPaths'].append({'from': p['from'], 'to': p['to'], 'seconds': p.get('seconds')})


def dock_info(d):
    return {'continent': d.get('map'), 'x': d.get('x'), 'y': d.get('y'), 'zone': zone_at(d.get('map'), d.get('x'), d.get('y')),
            'site': d.get('site'), 'name': d.get('name')}


docks = {}
for src in (routes, lifts):
    dk = src.get('Docks', {})
    items = dk.items() if isinstance(dk, dict) else enumerate(dk, 1)
    for k, d in items: docks[k] = dock_info(d)
for src in (routes, lifts):
    for rid, r in src.get('Routes', {}).items():
        st = r.get('stops', [])
        period = (r.get('period') or 0) / 1000
        for a, b in zip(st, st[1:] + st[:1]):
            ride = ((b['arrive'] - a['depart']) % (r.get('period') or 1)) / 1000
            out['transports'].append({'route': rid, 'kind': r.get('kind'), 'site': r.get('site'), 'faction': r.get('guardedFaction'),
                                      'from': docks.get(a['dock']), 'to': docks.get(b['dock']),
                                      'rideSeconds': round(ride, 1), 'avgWaitSeconds': round(period / 2, 1)})
for p in portals.get('Portals', []):
    f, t = p['from'], p['to']
    out['portals'].append({'name': p.get('name'), 'kind': p.get('kind'), 'seconds': p.get('seconds'),
                           'from': {**f, 'zone': zone_at(f['map'], f['x'], f['y'])}, 'to': {**t, 'zone': zone_at(t['map'], t['x'], t['y'])}})
for eid, e in portals.get('Entrances', {}).items():
    out['entrances'][eid] = e

# towns (SPF TownAreas: ADT-chunk boxes, 33.333 yd per chunk; names from the generator's comments) and inns
import re as _re
towns = []
for m in _re.finditer(r'area = (\d+), map = (\d+), i0 = (-?\d+), j0 = (-?\d+), w = (\d+), h = (\d+).*?-- (.+?) \(', open(D + 'TownAreas.lua', encoding='utf-8').read()):
    a, mp, i0, j0, w, h, name = m.groups()
    towns.append({'area': int(a), 'continent': int(mp), 'name': name.strip(), 'box': [int(i0) * 33.333, int(j0) * 33.333, (int(i0) + int(w)) * 33.333, (int(j0) + int(h)) * 33.333]})
out['towns'] = towns
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb
# Every innkeeper on Wowhead's Forever innkeeper list (61, 2026-12-01). Questie misses some by title (Kurll and Agriel
# Firebrew have none there; Dalaran has <Assistant Innkeeper>) and flags helpers who are not innkeepers (Melika
# Isenstrider, Tannok Frosthammer), so the list below IS the selection.
EXTRA_INNS = {3621, 265348, 28686, 32411, 252691}
# Who can use each inn, from Wowhead Forever's React line (green = friendly; yellow/neutral is usable too).
# 43 read from the NPC pages, the rest from the list's single-letter React column. Overrides Questie friendlyToFaction.
INN_FACTION = {
    # both factions
    6791: 'AH', 6807: 'AH', 11118: 'AH', 15174: 'AH', 16256: 'AH', 254089: 'AH', 255940: 'AH', 7733: 'AH',
    243815: 'AH', 252691: 'AH', 255894: 'AH',
    # Alliance only
    2352: 'A', 6734: 'A', 6738: 'A', 6740: 'A', 8931: 'A', 16458: 'A', 240482: 'A', 258380: 'A', 295: 'A', 1247: 'A',
    1464: 'A', 5111: 'A', 6272: 'A', 6727: 'A', 6735: 'A', 6736: 'A', 6737: 'A', 6790: 'A', 7736: 'A', 7744: 'A',
    11103: 'A', 28686: 'A', 28687: 'A', 32411: 'A', 32413: 'A', 257595: 'A', 265348: 'A',
    # Horde only
    3621: 'H', 3934: 'H', 5814: 'H', 6739: 'H', 6929: 'H', 9356: 'H', 244512: 'H', 2388: 'H', 5688: 'H', 6741: 'H',
    6746: 'H', 6747: 'H', 6928: 'H', 6930: 'H', 7714: 'H', 7731: 'H', 7737: 'H', 9501: 'H', 11106: 'H', 11116: 'H',
    12196: 'H', 14731: 'H', 256675: 'H',
}
inns = []
for nid, n in qdb.N.items():
    if int(nid) not in INN_FACTION:
        if (n.get('subName') or '') == 'Innkeeper' and qdb.spawn_list(n):
            print('WARNING: Questie innkeeper not on the Wowhead Forever list:', nid, n.get('name'))
        continue
    for area, x, y in qdb.spawn_list(n)[:1]:
        u = qdb.UIMAP.get(area); z = out['zones'].get(u) or out['zones'].get(str(u)) or {}
        row = {'npc': int(nid), 'name': n.get('name'), 'faction': INN_FACTION.get(int(nid), n.get('friendlyToFaction')),
               'zone': z.get('name'), 'uiMap': u, 'x': x, 'y': y}
        if not z.get('bounds') or None in z['bounds']:
            # no map rectangle (Shen'dralas): kept, placed in game via C_Map.GetWorldPosFromMapPos
            row.update(town=z.get('name'), continent=None, wx=None, wy=None, unplaced=True)
        else:
            minX, minY, maxX, maxY = z['bounds']
            wx, wy = maxX - y / 100 * (maxX - minX), maxY - x / 100 * (maxY - minY)
            town = next((t['name'] for t in towns if t['continent'] == z['continent'] and t['box'][0] <= wx <= t['box'][2] and t['box'][1] <= wy <= t['box'][3]), None)
            row.update(town=town or z.get('name'), continent=z['continent'], wx=round(wx, 1), wy=round(wy, 1))
        inns.append(row)
missing = set(INN_FACTION) | EXTRA_INNS
missing -= {i['npc'] for i in inns}
assert not missing, f'innkeepers on the Wowhead list missing from the data: {sorted(missing)}'
BIND_NAMES = {'Innkeeper Renee': 'Brill', 'Innkeeper Grosk': 'Razor Hill', 'Innkeeper Kauth': 'Bloodhoof Village',
              'Innkeeper Farley': 'Goldshire', 'Innkeeper Belm': 'Kharanos', 'Innkeeper Keldamyr': 'Dolanaar',
              'Innkeeper Hearthstove': 'Thelsamar', 'Innkeeper Heather': 'Sentinel Hill', 'Innkeeper Brianna': 'Lakeshire'}
for i in inns:
    if i['name'] in BIND_NAMES: i['town'] = BIND_NAMES[i['name']]
out['inns'] = inns

os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, 'data', 'zonegraph.json'), 'w'), indent=0)
print('zones', len(out['zones']), 'borders', len(out['borders']), 'taxi', len(out['taxiNodes']), len(out['taxiPaths']),
      'transport legs', len(out['transports']), 'portals', len(out['portals']))
nm = lambda u: out['zones'].get(u, {}).get('name', u)
for b in sorted(out['borders'], key=lambda b: -b['cells'])[:8]: print(' ', nm(b['a']), '<->', nm(b['b']), b['yards'], 'yd')
for t in out['transports'][:6]: print(' ', t['kind'], t['site'], nm((t['from'] or {}).get('zone')), '->', nm((t['to'] or {}).get('zone')), t['rideSeconds'], 's')
