"""Dungeon table for routing dungeon quests: data/dungeons.json.

Per 5-player dungeon: area ids (main + alternatives used by quests), entrance (QuestieDB Forever support/Forever/Zones/
dungeons.lua, or SPF Entrances), level range, run time, and the monster types inside (QuestieDB NPCs with that zoneID:
level, elite rank). Dungeon spawns are stored as [-1,-1] (no positions, no counts), so kills per run are estimated.

Run times (minutes, a normal leveling group doing the quest bosses), multiplied by RUN_FACTOR (1.5) as asked:
  sources: Blizzard forum "WoW Classic dungeons - how much time should I calculate" (2019, worst-case PUG estimates)
           https://eu.forums.blizzard.com/en/wow/t/wow-classic-dungeons-how-much-time-should-i-calculate-for-x/82677
           Icy Veins Zul'Farrak guide (full quest run ~1 h) https://www.icy-veins.com/wow-classic/zul-farrak-dungeon-guide
           wowx5 Razorfen Kraul (50-70 min) https://wowx5.ru/en/dungeons/razorfen-kraul
  'estimate' = no figure found online; set from dungeon size (bosses, length) relative to the sourced ones.
Level ranges: method.gg "WoW Forever dungeon XP explained and all dungeons by level" (Blizzard's ranges for the new
  dungeons, method.gg's suggestion for Classic ones).
XP (per party member, at player level L), see dungeon_run_xp():
  kills = KILLS_PER_MIN x base minutes (only the optimal path is cleared, not every pack)
  per kill = mob_xp(L, mob level) x 2 (elite) x 1.4 / 5 (Classic 5-player party bonus, split 5 ways; warcraft.wiki.gg
  Mob experience) x FOREVER_DUNGEON_KILL (Forever: dungeon kill XP cut, then +50% on Nov 8 2026 -> about 40-60 % of
  Classic depending on the source; timesaver.gg / pcgamer / method.gg) ; mobs > 12 levels below the highest party member
  give nothing (Nov 14 hotfix) - not modelled since we only run dungeons at their level.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb
import build_questdb as B

RUN_FACTOR = 1.5
KILLS_PER_MIN = 2.0
PARTY = 1.4 / 5
FOREVER_DUNGEON_KILL = 0.5

# id: (name, level lo, level hi, base minutes, source)
TABLE = {
    2437: ("Ragefire Chasm", 13, 18, 30, "forum"),
    1581: ("The Deadmines", 17, 20, 60, "forum"),
    718: ("Wailing Caverns", 18, 24, 75, "forum"),
    209: ("Shadowfang Keep", 21, 26, 45, "forum"),
    719: ("Blackfathom Deeps", 23, 28, 60, "forum"),
    717: ("The Stockade", 25, 29, 30, "forum (60 worst case, 10-15 full clear)"),
    721: ("Gnomeregan", 29, 34, 90, "forum"),
    491: ("Razorfen Kraul", 30, 38, 60, "wowx5 50-70"),
    796: ("Scarlet Monastery", 30, 46, 110, "forum GY 25 + Library 20; Armory 30 + Cathedral 35 estimate"),
    722: ("Razorfen Downs", 37, 45, 60, "estimate"),
    1337: ("Uldaman", 37, 45, 90, "estimate"),
    1176: ("Zul'Farrak", 40, 47, 60, "Icy Veins ~1 h"),
    2100: ("Maraudon", 45, 51, 90, "estimate"),
    1477: ("The Temple of Atal'Hakkar", 50, 55, 90, "estimate"),
    1584: ("Blackrock Depths", 52, 60, 150, "estimate"),
    1583: ("Blackrock Spire", 57, 60, 75, "estimate (Lower)"),
    2557: ("Dire Maul", 58, 60, 120, "estimate (all wings)"),
    2017: ("Stratholme", 58, 60, 75, "estimate"),
    2057: ("Scholomance", 58, 60, 90, "estimate"),
    16919: ("The Hall of Thanes", 13, 18, 45, "estimate"),
    16611: ("Ruins of Lordaeron", 15, 20, 45, "estimate"),
    16732: ("Excavation Site: Wetlands", 24, 29, 60, "estimate"),
    16544: ("City of Dalaran", 28, 33, 60, "estimate"),
    3001: ("The Shaper's Terrace", 58, 60, 60, "estimate"),
    16550: ("The Drowned City", 35, 40, 60, "estimate"),
    16842: ("Krol'dok Stronghold", 40, 45, 60, "estimate"),
    16620: ("Alcaz Prison", 48, 53, 60, "estimate"),
    16554: ("Blackmaw Hold", 55, 60, 75, "estimate"),
}
# area ids quests use for a dungeon besides the one above (Questie: The Shaper's Terrace quests use 16667, before 16985)
EXTRA_IDS = {3001: [16985, 16667]}
# Entrances neither QuestieDB nor SPF has: (outdoor zone area id, x, y, source)
MANUAL_ENTRANCES = {
    16550: (33, 21.4, 27.9, "gametruth.com / space4games.com: Sunken Hollow, underwater off western Stranglethorn"),
    16842: (16591, 37.5, 37.5, "gametruth.com: cave west of the fortress gates, Riverglades"),
    16554: (16, 38.4, 32.6, "gametruth.com: tunnel in northern Azshara (portal inside at 35.0, 23.4)"),
    3001: (490, 48.1, 6.1, "Forever guides (guided.news, warcrafttavern): hill above Marshal's Refuge, Un'Goro "
                           "Crater - SPF's entrance point lies in Mulgore and is overridden"),
    16620: (15, 75.7, 22.1, "derived: no published coordinate; 'portal in the prison building's cellar' on Alcaz Island "
                            "(gametruth.com) - QuestieDB object 'Alcaz Rune Circle' on the island"),
}


def parse_questie_dungeons():
    path = os.path.join(qdb.QDB, 'support', 'Forever', 'Zones', 'dungeons.lua')
    out = {}
    for m in re.finditer(r'\[(\d+)\] = \{"([^"]+)",(nil|\{[0-9,]+\}),(\d+),\{(.*?)\}\},', open(path, encoding='utf-8').read()):
        did, name, alts, parent, locs = int(m.group(1)), m.group(2), m.group(3), int(m.group(4)), m.group(5)
        alt = [int(x) for x in alts.strip('{}').split(',')] if alts != 'nil' else []
        pts = [(int(a), float(x), float(y)) for a, x, y in re.findall(r'\{(\d+),\s*([\d.]+),\s*([\d.]+)\}', locs)]
        out[did] = {'name': name, 'alt': alt, 'parent': parent, 'entrances': pts}
    return out


def subzones():
    src = open(os.path.join(qdb.QDB, 'support', 'Forever', 'Zones', 'subZoneToParentZone.lua'), encoding='utf-8').read()
    return {int(a): int(b) for a, b in re.findall(r'\[(\d+)\] = (\d+),', src)}


def build():
    QD = parse_questie_dungeons()
    PAR = subzones()
    ZG = json.load(open(os.path.join(qdb.ROOT, 'data', 'zonegraph.json')))
    out = {}
    for did, (name, lo, hi, minutes, src) in TABLE.items():
        ids = [did] + EXTRA_IDS.get(did, [])
        ent = []
        if did in QD:
            ids += QD[did]['alt']
            ent = [B.point(a, x, y) for a, x, y in QD[did]['entrances']]
        elif str(did) in ZG['entrances']:
            e = ZG['entrances'][str(did)]
            # SPF gives world yards only: map % on the first zone listed (inverse of the zone-bounds projection)
            u = (e.get('zones') or [0])[0]
            z = ZG['zones'].get(str(u)) or {}
            mx = my = None
            if z.get('bounds') and None not in z['bounds']:
                minX, minY, maxX, maxY = z['bounds']
                mx = round((maxY - e['y']) / (maxY - minY) * 100, 1); my = round((maxX - e['x']) / (maxX - minX) * 100, 1)
            ent = [{'zone': z.get('name') or name, 'uiMap': u, 'x': mx, 'y': my, 'world': [e['map'], e['x'], e['y']],
                    'source': 'ShortestPathForever Entrances'}]
        if did in MANUAL_ENTRANCES:
            a, x, y, esrc = MANUAL_ENTRANCES[did]
            ent = [dict(B.point(a, x, y), source=esrc)]
        ent = [e for e in ent if e.get('world')]
        if not ent:
            print('no entrance:', name); continue
        mobs = []
        mid = round((lo + hi) / 2)
        for nid, n in qdb.N.items():
            z = n.get('zoneID')
            # no monsters of this dungeon: placeholder levels (9999: raid bosses), credit markers, and the Season of
            # Discovery raid versions of the Classic dungeons (ids 200000-234999, see build_questdb.py)
            if (n.get('maxLevel') or 0) >= 99 or (n.get('name') or '').startswith('[DNT]') or 200000 <= int(nid) < 235000: continue
            if (z in ids or PAR.get(z) in ids) and n.get('factionID') not in (35,):
                # Forever's new dungeons have no NPC levels in QuestieDB: assume the middle of the dungeon's range
                mobs.append({'id': int(nid), 'name': n.get('name'), 'minLevel': n.get('minLevel') or mid,
                             'maxLevel': n.get('maxLevel') or mid, 'elite': (n.get('rank') or 0) in (1, 2, 3),
                             'levelAssumed': not n.get('maxLevel')})
        if not mobs:   # no monster list at all (Shaper's Terrace): elites at the middle of the range
            mobs = [{'id': 0, 'name': '(assumed)', 'minLevel': mid, 'maxLevel': mid, 'elite': True, 'levelAssumed': True}]
        out[did] = {'id': did, 'name': name, 'ids': ids, 'levels': [lo, hi], 'baseMinutes': minutes, 'source': src,
                    'runMinutes': round(minutes * RUN_FACTOR), 'kills': round(minutes * KILLS_PER_MIN),
                    'entrances': ent, 'mobs': mobs}
    return out


if __name__ == '__main__':
    D = build()
    json.dump(D, open(os.path.join(qdb.ROOT, 'data', 'dungeons.json'), 'w'), indent=0)
    for d in D.values():
        lv = sorted(m['maxLevel'] for m in d['mobs'])
        print(f"{d['name']:28s} {d['levels']} run {d['runMinutes']:4d} min  mob types {len(d['mobs']):3d} "
              f"levels {lv[len(lv)//4] if lv else '?'}-{lv[3*len(lv)//4] if lv else '?'}  entrance {d['entrances'][0]['zone']}")
