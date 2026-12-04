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

The free guides stop at 21 (Alliance) / 22 (Horde). The paid RestedXP Forever guides carry on to 60: RestedXP keeps the
ones the player imported in the account's saved variables (WTF/Account/<account>/SavedVariables/RXPGuides.lua, each
guide deflate-compressed). With --paid they are read from there (the newest version of each, non-dungeon speedrun and
Riverglades groups) and chained after the free guides, and the whole 1-60 route goes to data/rxp_routes_full.json.enc,
AES-256 encrypted (openssl, key from $RXP_KEY or ~/.noobquest/rxp_key): this repository is public and the paid guides
are not ours to publish. The experiments workflow decrypts it with the RXP_KEY secret (tools/bench_router.py
rxp_routes); without the key the free route (data/rxp_routes.json, plain) is the reference.
Usage: python -I tools/rxp_extract.py [--src RXPGuides/Guides/forever] [--paid [SavedVariables/RXPGuides.lua]]
"""
import glob, json, os, re, subprocess, sys, zlib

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


def parse_guide(body, f):
    """one guide's text: {name, group, filter, next: [(filter, [(group or None, name)])], steps: [{filter, tags, lines}]}"""
    g = {'file': f, 'name': None, 'group': None, 'version': 0, 'filter': '', 'next': [], 'steps': []}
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
            elif line.startswith('#group '): g['group'] = line[7:].strip()
            elif line.startswith('#version ') and line[9:].strip().isdigit(): g['version'] = int(line[9:].strip())
            elif line.startswith('#next '):
                v, _, flt = line[6:].partition('<<')
                # 'RestedXP Forever Guide (A)\21-23 Stonetalon/Ashenvale' names another group's guide
                nx = [tuple(n.strip().rsplit('\\', 1)) if '\\' in n else (None, n.strip()) for n in v.split(';') if n.strip()]
                g['next'].append((flt.strip(), nx))
            continue
        if line.startswith('#'): step['tags'].append(line)
        else: step['lines'].append(line)
    return g


def guides(src):
    """every guide in the free files"""
    out = []
    for f in FILES:
        text = open(os.path.join(src, f), encoding='utf-8').read()
        out += [parse_guide(body, f) for body in re.findall(r'RegisterGuide\(\[\[(.*?)\]\]', text, re.S)]
    return out


# the imported (paid) guide groups of the non-dungeon speedrun; dungeon, Mage AoE and Hyjal (at 60) ones are left out
PAID_GROUPS = ('RestedXP Forever Guide (A)', 'RestedXP Forever Guide (H)', 'RestedXP Riverglades (A)', 'RestedXP Riverglades (H)')


def saved_variables():
    """the account-wide RXPGuides saved variables holding the imported guides (the largest, if several accounts)"""
    ps = glob.glob(os.path.join(WOW, 'WTF', 'Account', '*', 'SavedVariables', 'RXPGuides.lua'))
    return max(ps, key=os.path.getsize) if ps else None


def lua_string(b, i):
    """the Lua string literal starting at b[i] == '"', as bytes, and the index after it"""
    o, i = bytearray(), i + 1
    esc = {0x6e: 10, 0x72: 13, 0x74: 9, 0x0a: 10, 0x61: 7, 0x62: 8, 0x66: 12, 0x76: 11}
    while True:
        c = b[i]
        if c == 0x22: return bytes(o), i + 1
        if c != 0x5c: o.append(c); i += 1; continue
        n = b[i + 1]
        if 0x30 <= n <= 0x39:
            k = i + 1
            while k < i + 4 and 0x30 <= b[k] <= 0x39: k += 1
            o.append(int(b[i + 1:k])); i = k
        else: o.append(esc.get(n, n)); i += 2


def paid_guides(path):
    """the imported guides of PAID_GROUPS in the saved variables, the newest version of each"""
    b = open(path, 'rb').read()
    best = {}
    for m in re.finditer(rb'\n\["([^"\n]*)\|\d+"\] = \{\r?\n\["version"\] = (\d+),', b):
        key, ver = m.group(1).decode('utf-8', 'replace'), int(m.group(2))
        if key.split('|')[0] not in PAID_GROUPS: continue
        j = b.find(b'["groupOrContent"] = "', m.end(), m.end() + 2000)
        if j < 0: continue
        data, _ = lua_string(b, j + len('["groupOrContent"] = '))
        try: text = zlib.decompress(data, -15).decode('utf-8', 'replace')   # LibDeflate CompressDeflate: raw deflate
        except zlib.error: continue
        if key not in best or ver > best[key][0]: best[key] = (ver, text)
    return [parse_guide(t, 'saved variables') for _, t in best.values()]


def expand_includes(gs):
    """'#include Group\\Guide@from-to' steps (the paid guides pull the Riverglades guides in this way): the included
    guide's steps, from the step labelled 'from' to the one labelled 'to' (all of them without '@')"""
    by = {}
    for g in sorted(gs, key=lambda g: g['version']):   # the newest version wins
        by[(g['group'], g['name'])] = g
    def steps_of(g, seen):
        out = []
        for st in g['steps']:
            inc = next((t[9:].strip() for t in st['tags'] if t.startswith('#include ')), None)
            if not inc: out.append(st); continue
            ref, _, rng = inc.partition('@')
            grp, _, name = ref.rpartition('\\')
            h = by.get((grp or g['group'], name))
            if not h or id(h) in seen: continue
            sub = steps_of(h, seen | {id(h)})
            if rng:
                a, _, b = rng.partition('-')
                lab = [next((t[7:].strip() for t in s['tags'] if t.startswith('#label ')), None) for s in sub]
                i = lab.index(a) if a in lab else 0
                j = lab.index(b, i) + 1 if b in lab[i:] else len(sub)
                sub = sub[i:j]
            # the include step's own filter applies to every included step too
            out += [dict(s, outer=s.get('outer', []) + [st['filter']]) if st['filter'] else s for s in sub]
        return out
    for g in gs: g['steps'] = steps_of(g, {id(g)})
    return gs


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
    if not all(applies(f, ctx) for f in [st['filter']] + st.get('outer', [])): return None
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


def zone_of(name): return re.sub(r'^\d+(-\d+)?\s+', '', name or '')


def chain(gs, ctx, first):
    """the guides one character plays, in order, by #next (the first name that exists and applies: in the group the
    #next names, else in the guide's own group, else in any group)"""
    by, byname, byzone = {}, {}, {}
    for g in sorted(gs, key=lambda g: g['version']):   # the newest version wins
        if g['name'] and applies(g['filter'], ctx):
            by[(g['group'], g['name'])] = g; byname[g['name']] = g
            byzone.setdefault((g['group'], zone_of(g['name'])), []).append(g)
    def lv(name):
        m = re.match(r'(\d+)', name or '')
        return int(m.group(1)) if m else 0
    def find(grp, name, own):
        h = by.get((grp, name)) if grp else by.get((own, name)) or byname.get(name)
        if h: return [h]
        # a #next whose level range is off ('43-44 Riverglades' for the guide named '42-44 Riverglades'): that group's
        # guides for the same zone, the nearest level range first
        return sorted(byzone.get((grp or own, zone_of(name)), []), key=lambda x: abs(lv(x['name']) - lv(name)))
    out, g = [], byname.get(first)
    while g and g not in out:
        out.append(g); nxt = None
        for flt, names in g['next']:
            if flt and not applies(flt, ctx): continue
            nxt = next((h for grp, n in names for h in find(grp, n, g['group']) if h not in out), None)
            if nxt: break
        g = nxt
    return out


ENC = os.path.join(ROOT, 'data', 'rxp_routes_full.json.enc')


def key():
    """the passphrase of data/rxp_routes_full.json.enc: $RXP_KEY (the Actions secret), else ~/.noobquest/rxp_key"""
    k = os.environ.get('RXP_KEY')
    p = os.path.join(os.path.expanduser('~'), '.noobquest', 'rxp_key')
    if not k and os.path.exists(p): k = open(p).read().strip()
    return k or None


def crypt(data, k, decrypt=False):
    """AES-256-CBC with a PBKDF2 key from the passphrase (openssl: on this machine and on the Actions runners)"""
    return subprocess.run(['openssl', 'enc', '-aes-256-cbc', '-pbkdf2', '-iter', '200000', '-salt', '-pass', 'env:RXP_KEY']
                          + (['-d'] if decrypt else []), input=data, capture_output=True, check=True,
                          env=dict(os.environ, RXP_KEY=k)).stdout


def main(argv):
    src = argv[argv.index('--src') + 1] if '--src' in argv else SRC
    zones = json.load(open(os.path.join(ROOT, 'data', 'zonegraph.json')))['zones']
    gs = guides(src)
    paid = '--paid' in argv
    if paid:
        i = argv.index('--paid')
        sv = argv[i + 1] if i + 1 < len(argv) and not argv[i + 1].startswith('--') else saved_variables()
        if not sv or not key(): sys.exit('--paid needs the RXPGuides saved variables and the key ($RXP_KEY or ~/.noobquest/rxp_key)')
        pg = paid_guides(sv)
        print(f'{len(pg)} imported guides from {sv}')
        gs = expand_includes(gs + pg)
    out = {'source': ('RestedXP Forever guides, free and imported' if paid else 'RXPGuides Guides/forever')
                     + ' (non-dungeon speedrun guides), class ' + CLASS, 'races': {}}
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
    txt = '{"source": ' + json.dumps(out['source']) + ', "races": {\n'
    rs = list(out['races'].items())
    for i, (race, r) in enumerate(rs):
        txt += f'"{race}": {{"fac": "{r["fac"]}", "guides": {json.dumps(r["guides"])}, "steps": [\n'
        txt += ',\n'.join(json.dumps(s, separators=(',', ':')) for s in r['steps'])
        txt += '\n]}' + (',' if i < len(rs) - 1 else '') + '\n'
    txt += '}}\n'
    if paid:   # never in the clear: this repository is public
        open(ENC, 'wb').write(crypt(txt.encode('utf-8'), key()))
        assert json.loads(crypt(open(ENC, 'rb').read(), key(), True)) == json.loads(txt)
        print('wrote', ENC, '(encrypted)')
    else:
        p = os.path.join(ROOT, 'data', 'rxp_routes.json')
        open(p, 'w', encoding='utf-8').write(txt)
        print('wrote', p)


if __name__ == '__main__':
    main(sys.argv[1:])
