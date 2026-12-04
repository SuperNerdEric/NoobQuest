"""Extract the RestedXP Forever speedrun guides (non-dungeon) into data/rxp_routes.json: per race, the guides chained the
way RXPGuides chains them (#next) for a Warrior, as a list of steps the benchmark can play in our world model
(tools/bench_router.py --rxp, nq_src/Simulate.lua opts.follow). A reference: how fast our router is against them.

Each step: {"c": conditions, "a": actions, "g": guide index}
  conditions (all must hold when the step is reached, else it is skipped, as RXP's xp-skipping and quest checks do):
    ["minLevel", N, xp]   .xp <N,1   (run only once level N (+xp) is reached)
    ["maxLevel", N, xp]   .xp >N,1 / .xp N,1 (skipped once level N (+xp) is reached)
    ["onQuest", ids] ["notOnQuest", ids] ["turnedIn", ids] ["questComplete", ids] ["available", ids]
  actions:
    ["accept", id] ["complete", id] ["turnin", id]
    ["xp", N, xp]         grind until level N (+xp: >=1 points into N, <1 a share of N, <0 points short of N)
    ["fp", point]         learn the flight path nearest to point (the step's .goto)
    ["home", point]       set the hearthstone at the inn nearest to point
  point: [continent, worldX, worldY, uiMap, x, y] (the Travel point format)

Steps for other classes / races, Season of Discovery (#season 2), hardcore, SSF and fast-XP-rate steps are left out.
Usage: python -I tools/rxp_extract.py [--src RXPGuides/Guides/forever]
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WOW = os.environ.get('NOOBQUEST_WOW', r'D:\World of Warcraft\_forever_')
SRC = os.path.join(WOW, 'Interface', 'AddOns', 'RXPGuides', 'Guides', 'forever')
# the non-dungeon speedrun guides (Guides/forever/dungeon/ holds the dungeon versions; the Mage AoE guides are class ones)
FILES = ['Horde-01-12_Durotar.lua', 'Horde-01-14_Undead.lua', 'Horde-1-12_Mulgore.lua', 'Horde-12-22_Barrens.lua',
         'Alliance-1-10_NightElf.lua', 'Alliance-1-13_Human.lua', 'Alliance-1-14_DwarfGnome.lua', 'Alliance-11-20.lua',
         'RestedXP-Skyborne V2.lua']
# race (as the benchmark names it) -> faction, RXP's race token, first guide
RACES = {
    'Orc': ('H', 'Orc', '1-6 Durotar'), 'Troll': ('H', 'Troll', '1-6 Durotar'),
    'Undead': ('H', 'Scourge', '1-6 Tirisfal Glades'), 'Tauren': ('H', 'Tauren', '1-6 Mulgore'),
    'SkyborneH': ('H', 'Skyborne', '1-9 Zephras Isle V2'),
    'Human': ('A', 'Human', '1-6 Northshire'), 'Dwarf': ('A', 'Dwarf', '1-5 Coldridge Valley'),
    'Gnome': ('A', 'Gnome', '1-5 Coldridge Valley'), 'NightElf': ('A', 'NightElf', '1-6 Shadowglen'),
    'SkyborneA': ('A', 'Skyborne', '1-9 Zephras Isle V2'),
}
CLASS = 'WARRIOR'
# zone names RXP writes in .goto lines that differ from ours
ZONE_ALIAS = {'StormwindClassic': 'Stormwind City', 'Stormwind': 'Stormwind City', 'Ironforge': 'Ironforge',
              'Orgrimmar': 'Orgrimmar', 'Undercity': 'Undercity', 'ThunderBluff': 'Thunder Bluff', 'Darnassus': 'Darnassus'}


def applies(text, ctx):
    """RXPGuides GuideLoader applies(): '/' = OR, space = AND, '!' = NOT (as tools/sim.py)"""
    text = text.strip()
    if not text: return True
    for alt in text.split('/'):
        ok = True
        for e in re.findall(r'!?[A-Za-z0-9]+', alt):
            neg = e.startswith('!'); e = e.lstrip('!')
            if e == 'Undead': e = 'Scourge'
            hit = e.upper() == ctx['class'] or e == ctx['race'] or e == ctx['faction'] or e.upper() == 'CLASSIC'
            if hit == neg: ok = False; break
        if ok: return True
    return False


def guides(src):
    """every guide in the files: {name, filter, next: [(filter, [names])], steps: [{filter, tags, lines}]}"""
    out = []
    for f in FILES:
        text = open(os.path.join(src, f), encoding='utf-8').read()
        for body in re.findall(r'RegisterGuide\(\[\[(.*?)\]\]', text, re.S):
            g = {'file': f, 'name': None, 'filter': '', 'next': [], 'steps': []}
            step = None
            for raw in body.splitlines():
                line = raw.strip()
                if not line or line.startswith('--'): continue
                if re.match(r'^step\b', line):
                    m = re.match(r'^step\s*(?:<<\s*(.*))?$', line)
                    step = {'filter': (m.group(1) or '') if m else '', 'tags': [], 'lines': []}
                    g['steps'].append(step)
                    continue
                if step is None:   # the guide header
                    if line.startswith('<<'): g['filter'] = line[2:].strip()
                    elif line.startswith('#name '): g['name'] = line[6:].strip()
                    elif line.startswith('#next '):
                        v, _, flt = line[6:].partition('<<')
                        g['next'].append((flt.strip(), [n.strip() for n in v.split(';') if n.strip()]))
                    continue
                if line.startswith('#'): step['tags'].append(line)
                else: step['lines'].append(line)
            out.append(g)
    return out


def zone_point(zones, zname, x, y):
    zname = ZONE_ALIAS.get(zname, zname)
    for u, z in zones.items():
        if z['name'] == zname and z.get('bounds') and None not in z['bounds']:
            minX, minY, maxX, maxY = z['bounds']
            return [z['continent'], round(maxX - y / 100 * (maxX - minX), 1), round(maxY - x / 100 * (maxY - minY), 1),
                    int(u), x, y]
    return None


def goto_point(zones, arg):
    """'.goto 1411/1,-4251.46,-607.35' (uiMap/continent, world Y, world X) or '.goto Darkshore,48.5,12.3'"""
    parts = [p.strip() for p in arg.split(',')]
    if len(parts) < 3: return None
    try: a, b = float(parts[1].rstrip('.')), float(parts[2].rstrip('.'))
    except ValueError:
        try: a, b = float(parts[1]), float(re.match(r'-?\d+(\.\d+)?', parts[2]).group(0))
        except Exception: return None
    m = re.fullmatch(r'(\d+)/(\d+)', parts[0])
    if m:
        u, cont = m.group(1), int(m.group(2))
        z = zones.get(u)
        wx, wy = b, a
        if z and z.get('bounds') and None not in z['bounds']:
            minX, minY, maxX, maxY = z['bounds']
            return [cont, wx, wy, int(u), round(100 * (maxY - wy) / (maxY - minY), 2), round(100 * (maxX - wx) / (maxX - minX), 2)]
        return [cont, wx, wy, int(u), 0, 0]
    return zone_point(zones, parts[0], a, b)


def xp_arg(s):
    """'<12,1' -> ('<', 12, 0, True): operator, level, xp, skipstep"""
    s = s.replace(' ', '')
    m = re.match(r'([<>]?)(\d+)([+.\-]?\d*)(?:,(-?\d+))?', s)
    if not m: return None
    xp = m.group(3)
    v = 0.0
    if xp:
        v = float(xp) if not xp.startswith('.') else float('0' + xp)
    return m.group(1), int(m.group(2)), v, m.group(4) is not None


def ids(s): return [int(x) for x in re.findall(r'\d+', s.split('>>')[0])]


def step_out(st, ctx, zones):
    """one RXP step for this character, or None"""
    if not applies(st['filter'], ctx): return None
    for t in st['tags']:
        tag, _, v = t.partition(' ')
        v, _, flt = v.partition('<<')
        if flt.strip() and not applies(flt, ctx): continue
        v = v.strip()
        if tag == '#hardcore' or tag == '#ssf': return None
        if tag == '#season' and '0' not in v.split(','): return None
        if tag == '#xprate' and v.startswith('>'): return None   # fast-XP-rate realms only
    conds, acts, point = [], [], None
    for line in st['lines']:
        text, _, flt = line.partition('<<')
        if flt.strip() and not applies(flt, ctx): continue
        text = text.split('--')[0].strip()
        m = re.match(r'^\.(\w+)\s*(.*)$', text)
        if not m: continue
        cmd, arg = m.group(1), m.group(2).split('>>')[0].strip()
        if cmd == 'goto':
            p = goto_point(zones, arg)
            if p: point = p
        elif cmd in ('accept', 'turnin', 'complete'):
            q = ids(arg)
            if q: acts.append([cmd, q[0]])
        elif cmd == 'xp':
            x = xp_arg(arg)
            if not x: continue
            op, lv, xp, skip = x
            if skip: conds.append(['minLevel' if op == '<' else 'maxLevel', lv, xp])
            elif op == '<': conds.append(['minLevel', lv, xp])
            else: acts.append(['xp', lv, xp])
        elif cmd == 'fp': acts.append(['fp', None])
        elif cmd == 'home': acts.append(['home', None])
        elif cmd in ('isOnQuest', 'isNotOnQuest', 'isQuestTurnedIn', 'isQuestComplete', 'isQuestAvailable'):
            k = {'isOnQuest': 'onQuest', 'isNotOnQuest': 'notOnQuest', 'isQuestTurnedIn': 'turnedIn',
                 'isQuestComplete': 'questComplete', 'isQuestAvailable': 'available'}[cmd]
            q = ids(arg)
            if q: conds.append([k, q])
    for a in acts:
        if a[0] in ('fp', 'home'): a[1] = point
    acts = [a for a in acts if not (a[0] in ('fp', 'home') and a[1] is None)]
    if not acts: return None
    return {'c': conds, 'a': acts}


def chain(gs, ctx, first):
    """the guides one character plays, in order, by #next (the first name that exists and applies)"""
    by = {}
    for g in gs:
        if g['name'] and applies(g['filter'], ctx): by.setdefault(g['name'], g)
    out, name = [], first
    while name in by and by[name] not in out:
        g = by[name]; out.append(g); name = None
        for flt, names in g['next']:
            if flt and not applies(flt, ctx): continue
            name = next((n for n in names if n in by), None)
            if name: break
    return out


def main(argv):
    src = argv[argv.index('--src') + 1] if '--src' in argv else SRC
    zones = json.load(open(os.path.join(ROOT, 'data', 'zonegraph.json')))['zones']
    gs = guides(src)
    out = {'source': 'RXPGuides Guides/forever (non-dungeon speedrun guides), class ' + CLASS, 'races': {}}
    for race, (fac, token, first) in RACES.items():
        ctx = {'race': token, 'class': CLASS, 'faction': 'Horde' if fac == 'H' else 'Alliance'}
        ch = chain(gs, ctx, first)
        steps = []
        for gi, g in enumerate(ch):
            for st in g['steps']:
                s = step_out(st, ctx, zones)
                if s: s['g'] = gi; steps.append(s)
        out['races'][race] = {'fac': fac, 'guides': [g['name'] for g in ch], 'steps': steps}
        n = lambda k: sum(1 for s in steps for a in s['a'] if a[0] == k)
        print(f"{race:10s} {len(ch)} guides ({ch[0]['name']} .. {ch[-1]['name']}), {len(steps)} steps, "
              f"{n('accept')} accepts, {n('turnin')} turn-ins, {n('xp')} grind steps, {n('fp')} flight paths")
    p = os.path.join(ROOT, 'data', 'rxp_routes.json')
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write('{"source": ' + json.dumps(out['source']) + ', "races": {\n')
        rs = list(out['races'].items())
        for i, (race, r) in enumerate(rs):
            fh.write(f'"{race}": {{"fac": "{r["fac"]}", "guides": {json.dumps(r["guides"])}, "steps": [\n')
            fh.write(',\n'.join(json.dumps(s, separators=(',', ':')) for s in r['steps']))
            fh.write('\n]}' + (',' if i < len(rs) - 1 else '') + '\n')
        fh.write('}}\n')
    print('wrote', p)


if __name__ == '__main__':
    main(sys.argv[1:])
