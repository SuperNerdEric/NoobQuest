"""Package the NoobQuest addon: Interface/AddOns/NoobQuest/
  - Data/World.lua     zones (bounds), flight nodes/paths, transport legs, inns
  - Data/Quests_<F>.lua  compact quest table per faction, wrapped in a loader function (only the player's faction is built)
  - Data/Route_<F>_<Race>.lua  cached routes (from data/route_*.json, produced by tools/router.py)
  - Lua sources from eq_src/, Nav/ (embedded ShortestPathForever, SavedVariables renamed), Bindings.xml
Runs the API audit on every non-Nav Lua file (allowlist below); the build fails on unknown calls.
"""
import math, glob, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb

ROOT = qdb.ROOT
OUT = os.path.join(ROOT, 'NoobQuest')  # the built addon; Interface/AddOns/NoobQuest is a junction to this folder
VENDOR = os.path.join(ROOT, 'vendor')  # embedded ShortestPathForever (Nav/), Bindings.xml, LICENSE, nav_toc.txt
SRC = os.path.join(ROOT, 'eq_src')
ZG = json.load(open(os.path.join(ROOT, 'data', 'zonegraph.json')))
VERSION = '0.3.0'

FLAG_BITS = {'repeatable': 1, 'dungeon': 2, 'escort': 4, 'timed': 8, 'event': 16, 'itemStarted': 32, 'eliteTarget': 64,
             'classQuest': 128, 'profession': 256, 'unknownObjectives': 512, 'diesOnPurpose': 1024}


def note_ids():
    """quest id -> note entry from data/quest_notes.json (ids or name+objective matches)"""
    src = os.path.join(ROOT, 'data', 'quest_notes.json')
    notes = json.load(open(src, encoding='utf-8')) if os.path.exists(src) else {}
    out = {}
    for key, n in notes.items():
        if key.startswith('_'): continue
        if n.get('match'):
            for fac in ('H', 'A'):
                for qid, q in json.load(open(os.path.join(ROOT, 'data', f'questdb_{fac}.json'))).items():
                    if q['name'] == n['match']['name'] and any(o.get('name') == n['match']['objective'] for o in q['objectives']):
                        out[int(qid)] = n
        else:
            for x in key.split(','): out[int(x)] = n
    return out
RANK = {'normal': 0, 'elite': 1, 'rare-elite': 2, 'boss': 3, 'rare': 4}


def lua(v):
    if v is None: return 'nil'
    if v is True: return 'true'
    if v is False: return 'false'
    if isinstance(v, (int,)): return str(v)
    if isinstance(v, float): return ('%.2f' % v).rstrip('0').rstrip('.') if v != int(v) else str(int(v))
    if isinstance(v, str): return '"' + v.replace('\\', '\\\\').replace('"', '\\"').replace('\n', ' ') + '"'
    if isinstance(v, (list, tuple)): return '{' + ','.join(lua(x) for x in v) + '}'
    if isinstance(v, dict):
        return '{' + ','.join((k + '=' if re.match(r'^[A-Za-z_]\w*$', str(k)) else '[' + lua(k) + ']=') + lua(x) for k, x in v.items()) + '}'
    raise TypeError(type(v))


def pt(p):
    """map point dict -> {uiMap, x, y, continent, wx, wy}"""
    if not p: return None
    w = p.get('world') or [None, None, None]
    return [p.get('uiMap') or 0, round(p.get('x') or 0, 2), round(p.get('y') or 0, 2), w[0] if w[0] is not None else -1,
            round(w[1] or 0), round(w[2] or 0)]


def race_mask(races):
    m = 0
    for r in races or []: m |= qdb.RACE_BITS.get(r, 0)
    return m


def class_mask(classes):
    m = 0
    for c in classes or []: m |= qdb.CLASS_BITS.get(c, 0)
    return m


NOTES = {}


def giver_name(givers):
    """name of the giver whose spawn the row uses (the first with spawns); '' for objects/items"""
    g = next((g for g in givers if g.get('spawns')), None)
    return (g.get('name') or '') if g and g.get('kind', 'npc') == 'npc' else ''


def quest_rows(fac):
    global NOTES
    NOTES = note_ids()
    T = json.load(open(os.path.join(ROOT, 'data', f'questdb_{fac}.json')))
    rows = []
    for qid, q in T.items():
        fl = q['flags']
        did = q.get('dungeon') if str(q.get('dungeon')) in DUNGEONS else None
        if (fl['dungeon'] and not did) or fl['event'] or fl['profession'] or fl['repeatable'] or fl.get('removed') or not q['xp']['base']: continue
        ent = pt(DUNGEONS[str(did)]['entrances'][0]) if did else None
        s = ent if did and q.get('startInDungeon') else next((pt(sp) for g in q['start'] for sp in (g.get('spawns') or [])), None)
        e = ent if did and q.get('endInDungeon') else next((pt(sp) for g in q['end'] for sp in (g.get('spawns') or [])), None)
        sitem = next((g for g in q['start'] if g.get('kind') == 'item'), None) if fl.get('itemStarted') else None
        if sitem and not s: s = e   # started by using an item from the bags: no giver to walk to (placeholder point)
        if not s or not e: continue
        # one point per objective: {uiMap, x, y, cont, wx, wy, workSeconds, buyItemID, buyCount, vendorName, itemName,
        #   objectiveName} - the name matches the client's objective line ("Mottled Boar slain: 3/10") for progress
        # (buy objectives: every friendly vendor location, the router picks the nearest)
        objs = []
        for o in q['objectives']:
            if did and o.get('inDungeon'): continue          # completed by the dungeon run
            b = o.get('buy')
            locs = (o.get('locations') or [])[:4 if b else 1]
            for l in locs:
                p = pt(l) + [max(15, round((o.get('minutes') or 0.5) * 60)) if not b else 30]
                tgt, hostile = '', 0
                if b:
                    vv = next((v for v in b['vendors'] if v.get('at') and abs((v['at'].get('x') or 0) - l['x']) < 6
                               and abs((v['at'].get('y') or 0) - l['y']) < 6 and v['at'].get('uiMap') == l.get('uiMap')), b['vendors'][0])
                    vend = vv.get('label') or vv['name']
                    p += [b['item'], b['count'], vend or '', b['name'] or '']
                    tgt = vv.get('name') or ''
                else:
                    p += [0, 0, '', '']
                    if o.get('mobs'):      # the monsters to kill / loot, best drop rate first (up to 3, "/targetexact" each)
                        ms = sorted(o['mobs'], key=lambda m: -(m.get('dropRate') or 0))
                        tgt, hostile = ';'.join(list(dict.fromkeys(m['name'] for m in ms if m.get('name')))[:3]), 1
                    elif o.get('talkTo'):
                        tgt = ';'.join([t['name'] for t in o['talkTo'] if t.get('name')][:3])
                # [12] objective name (client progress line), [13] NPC to target ("A;B"), [14] 1 = hostile,
                # [15] object objectives: every spawn cluster {uiMap, x, y, cont, wx, wy} (arrow to the nearest)
                p += [o.get('name') or '', tgt, hostile]
                if not b and o.get('objects') and not o.get('mobs'):
                    p.append([pt(c) for c in (o.get('locations') or [])[:10] if pt(c) and pt(c)[3] >= 0])
                objs.append(p)
        kills = [list(k) for o in q['objectives'] if not (did and o.get('inDungeon')) for k in (o.get('kills') or [])]
        # unique named monsters (<= 2 spawns) count like an elite patrol: one is fine, two block the spot
        guards = [[h['maxLevel'] or 0, h['minLevel'] or 0, h['minYards'],
                   2 if h['rank'] in ('normal', 'rare') and (h.get('spawnCount') or 99) <= 2 else RANK.get(h['rank'], 0)] for h in q['nearbyHostiles'][:8]]
        note = NOTES.get(int(qid))
        if note:
            fl = dict(fl)
            # the notes say how to do the objectives the data could not place (e.g. an item that appears when you die)
            rep = {r.lower() for r in note.get('replaces') or []}
            if fl.get('unknownObjectives') and all((o.get('name') or '').lower() in rep or o.get('locations')
                                                  for o in q['objectives'] if o['kind'] in ('item', 'kill', 'killcredit', 'object')):
                fl['unknownObjectives'] = False
            if note.get('diesOnPurpose'): fl['diesOnPurpose'] = True
        flags = sum(b for k, b in FLAG_BITS.items() if fl.get(k))
        buy = []
        for b in q['items']['buyable'][:2]:
            if b.get('at'): buy.append([b.get('name'), *pt(b['at'])[:3]])
        patrol = 1 if any(g.get('patrol') for g in q['start']) else 0
        # reputation objective: {faction, target standing, {{perKill, maxStanding, minL, maxL, uiMap, x, y, cont, wx, wy,
        #   sideFaction, sideValue, mobName}, ...}} - the router turns "standing still needed" into kills, time and XP
        repo = next((o for o in q['objectives'] if o['kind'] == 'reputation' and o.get('sources')), None)
        rep = 0
        if repo:
            srcs = []
            for sc in repo['sources'][:6]:
                for l in sc['locations'][:1]:
                    p = pt(l)
                    if not p or p[3] < 0: continue
                    side = (sc.get('side') or [[0, 0]])[0]
                    srcs.append([sc['perKill'], sc['maxStanding'], sc.get('minLevel') or sc['maxLevel'], sc['maxLevel'],
                                 *p, side[0], side[1], sc.get('name') or ''])
            if srcs: rep = [repo['faction'], repo['target'], srcs]
        # reputation needed to pick the quest up: {minFaction, minStanding, maxFaction, maxStanding} (0 = none)
        rr = q.get('reputation') or {}
        repreq = [(rr.get('min') or [0, 0])[0], (rr.get('min') or [0, 0])[1], (rr.get('max') or [0, 0])[0], (rr.get('max') or [0, 0])[1]] if rr else 0
        rows.append((int(qid), [q['name'], q['questLevel'] or 0, q['requiredLevel'] or 1, q['requiredMaxLevel'] or 0, q['xp']['base'],
                                (q['fightLevels'] or [-1, 0])[0], (q['fightLevels'] or [-1, 0])[1], flags, race_mask(q['races']),
                                class_mask(q['classes']), [int(x) for x in q['prereqAll']], [int(x) for x in q['prereqAny']],
                                [int(x) for x in q['exclusiveTo']], s, objs, e, round(q['minutes'] * 60), kills, guards, buy, patrol,
                                (q['objectivesText'] or '')[:160], did or 0, 1 if did and q.get('startInDungeon') else 0,
                                1 if did and q.get('endInDungeon') else 0, rep, repreq,
                                [list(g) for g in (q.get('approach') or [])],   # 28: monsters around the quest's spots
                                giver_name(q['start']), giver_name(q['end']),   # 29, 30: quest giver / turn-in NPC (targeting)
                                int(sitem['id']) if sitem else 0, (sitem or {}).get('name') or '',   # 31, 32: start item
                                gate_row(q.get('gate'))]))   # 33: when Questie offers it (see eq_src/Data.lua GATE)
    return rows


def gate_row(g):
    """{blockDone {}, blockActive {}, needActive, needStarted, altFor {[pre] = {...}}} or 0 (tools/build_questdb.py gate)"""
    if not g: return 0
    return [[int(x) for x in g['blockDone']], [int(x) for x in g['blockActive']], int(g['needActive'] or 0),
            int(g['needStarted'] or 0), {int(k): [int(x) for x in v] for k, v in (g.get('altFor') or {}).items()}]


def write_quests(fac):
    rows = quest_rows(fac)
    path = os.path.join(OUT, 'Data', f'Quests_{fac}.lua')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write('-- Generated by _guide_project/tools/build_eq.py from QuestieDB Forever. Fields: see eq_src/Data.lua\n')
        fh.write(f'NoobQuestDataLoaders = NoobQuestDataLoaders or {{}}\nNoobQuestDataLoaders["Quests_{fac}"] = function(Q)\n')
        for qid, r in sorted(rows):
            fh.write(f'Q[{qid}]={lua(r)}\n')
        fh.write('end\n')
        # quests the player may keep for dungeon runs: dungeon quests and every quest whose chain leads to one
        T = json.load(open(os.path.join(ROOT, 'data', f'questdb_{fac}.json')))
        chain = {int(k) for k, q in T.items() if q['flags'].get('dungeon')}
        todo = list(chain)
        while todo:
            q = T.get(str(todo.pop()))
            if not q: continue
            for p in (q.get('prereqAll') or []) + (q.get('prereqAny') or []):
                if int(p) not in chain: chain.add(int(p)); todo.append(int(p))
        fh.write(f'NoobQuestDataLoaders["DungeonChain_{fac}"] = function(T)\n')
        ids = sorted(chain)
        for i in range(0, len(ids), 200):
            fh.write('for _, id in ipairs(' + lua(ids[i:i + 200]) + ') do T[id] = true end\n')
        fh.write('end\n')
    return len(rows)


FM_TITLES = ('Flight Master', 'Wind Rider Master', 'Gryphon Master', 'Hippogryph Master', 'Bat Handler', 'Flight Mistress')


def flight_masters():
    """taxi node id -> the flight master standing there (QuestieDB NPC with the flight-master flag or title within 80 yd)"""
    out = {}
    cands = []
    for nid, n in qdb.N.items():
        if not ((n.get('npcFlags') or 0) & 8 or any(t in (n.get('subName') or '') for t in FM_TITLES)): continue
        for area, x, y in qdb.spawn_list(n)[:3]:
            u = qdb.UIMAP.get(area); z = ZG['zones'].get(str(u)) or {}
            if not z.get('bounds') or None in z['bounds']: continue
            minX, minY, maxX, maxY = z['bounds']
            cands.append((z['continent'], maxX - y / 100 * (maxX - minX), maxY - x / 100 * (maxY - minY), n.get('name')))
    for k, nd in ZG['taxiNodes'].items():
        if nd.get('x') is None: continue
        best = min(((math.hypot(c[1] - nd['x'], c[2] - nd['y']), c[3]) for c in cands if c[0] == nd['continent']), default=None)
        if best and best[0] < 80: out[int(k)] = best[1]
    return out


def write_world():
    zones = {}
    for u, z in ZG['zones'].items():
        b = z.get('bounds')
        if b and None not in b: zones[int(u)] = [z.get('continent'), *[round(x, 1) for x in b], z.get('name')]
    fm = flight_masters()
    nodes = [[int(k), n['continent'], round(n['x']), round(n['y']), n.get('name'), n.get('faction') or 'Neutral', fm.get(int(k), '')]
             for k, n in ZG['taxiNodes'].items() if n.get('x') is not None]   # [7] flight master name (targeting)
    paths = [[p['from'], p['to'], p.get('seconds') or 120] for p in ZG['taxiPaths']]
    legs = []
    for t in ZG['transports']:
        a, b = t.get('from'), t.get('to')
        if not a or not b or a.get('x') is None or b.get('x') is None: continue
        legs.append([t.get('kind'), t.get('faction') or 'Neutral', a['continent'], round(a['x']), round(a['y']), b['continent'], round(b['x']), round(b['y']),
                     round((t.get('avgWaitSeconds') or 60) + (t.get('rideSeconds') or 60) + 120), t.get('site') or a.get('site') or ''])   # +120 s: dock walk, loading, missed departures (router.py TRANSPORT_EXTRA)
    inns = [[i['npc'], i['name'], i['town'], i['faction'] or '', i['uiMap'] or 0, round(i['x'], 1), round(i['y'], 1),
             -1 if i['continent'] is None else i['continent'], round(i['wx'] or 0), round(i['wy'] or 0)] for i in ZG['inns']]   # continent -1: placed in game
    with open(os.path.join(OUT, 'Data', 'World.lua'), 'w', encoding='utf-8') as fh:
        fh.write('-- Generated by _guide_project/tools/build_eq.py from ShortestPathForever data (client DB2 1.60.1)\n')
        fh.write('NoobQuestDataLoaders = NoobQuestDataLoaders or {}\nNoobQuestDataLoaders.World = function(W)\n')
        fh.write('W.zones=' + lua(zones) + '\n')
        # zone levels and on-foot adjacency for the low-level safe region: zoneInfo[uiMap] = {low (0 = unknown), city (0/1)}
        info, adj = {}, {}
        for u, z in ZG['zones'].items():
            info[int(u)] = [z.get('low') or 0, 1 if z.get('city') else 0]
            if z.get('inZone'):
                adj.setdefault(int(u), set()).add(z['inZone']); adj.setdefault(z['inZone'], set()).add(int(u))
        for b in ZG['borders']:
            adj.setdefault(b['a'], set()).add(b['b']); adj.setdefault(b['b'], set()).add(b['a'])
        fh.write('W.zoneInfo=' + lua(info) + '\n')
        fh.write('W.adj=' + lua({u: sorted(v) for u, v in adj.items()}) + '\n')
        fh.write('W.nodes=' + lua(nodes) + '\n')
        fh.write('W.paths=' + lua(paths) + '\n')
        fh.write('W.legs=' + lua(legs) + '\n')
        fh.write('W.inns=' + lua(inns) + '\n')
        # dungeons: [id] = {name, levelLo, levelHi, runSeconds, kills, entrance point, {{mobLevel, elite 0/1}, ...}}
        dz = {int(k): [d['name'], d['levels'][0], d['levels'][1], d['runMinutes'] * 60, d['kills'], pt(d['entrances'][0]),
                       [[round(((m['minLevel'] or m['maxLevel']) + m['maxLevel']) / 2), 1 if m['elite'] else 0] for m in d['mobs']]]
              for k, d in DUNGEONS.items()}
        fh.write('W.dungeons=' + lua(dz) + '\n')
        # leveling pace of each race's precomputed (no-dungeon) route, XP per second at each level 1-59: the opportunity
        # cost a dungeon run must beat (router.py uses the recent executed pace, which this mirrors)
        import xpmath
        pace = {}
        for path in glob.glob(os.path.join(ROOT, 'data', 'route_*_*.json')):
            Rr = json.load(open(path))
            if Rr.get('dungeons') or '_exp' in path or '_greedy' in path: continue
            first_t = {}
            for st_ in Rr['steps']:
                if 't' in st_: first_t.setdefault(int(st_['level']), st_['t'])
            row = []
            for l in range(1, 60):
                a, b = first_t.get(l), first_t.get(l + 1)
                row.append(round(xpmath.XP_TO_NEXT[l] / ((b - a) * 60), 3) if a is not None and b is not None and b > a else 0)
            pace[Rr['faction'] + '_' + Rr['race']] = row
        fh.write('W.pace=' + lua(pace) + '\n')
        import xpmath
        fh.write('W.xpToNext=' + lua([xpmath.XP_TO_NEXT[l] for l in range(1, 60)]) + '\n')
        fh.write('end\n')


STEP_CODE = {'accept': 1, 'obj': 2, 'turnin': 3, 'fp': 4, 'sethearth': 5, 'hearth': 6, 'grind': 7, 'buy': 8, 'abandon': 9, 'dungeon': 10}
DUNGEONS = json.load(open(os.path.join(ROOT, 'data', 'dungeons.json'))) if os.path.exists(os.path.join(ROOT, 'data', 'dungeons.json')) else {}


def note_world(st):
    """note step / waypoint {uiMap, x, y} -> (zone, worldX, worldY); continent -1 when the zone has no offline bounds"""
    z = ZG['zones'].get(str(st['uiMap'])) or {}
    if z.get('bounds') and None not in z['bounds']:
        minX, minY, maxX, maxY = z['bounds']
        return z, maxX - st['y'] / 100 * (maxX - minX), maxY - st['x'] / 100 * (maxY - minY)
    return {'continent': -1}, 0, 0   # no offline map rectangle (Shen'dralas): the addon asks the client


def write_notes():
    """data/quest_notes.json -> Data/Notes.lua: N[questID] = {replaces = {objective names}, steps = {{text, uiMap, x, y,
    continent, worldX, worldY, workSeconds, haveItem, objName}, ...}}"""
    src = os.path.join(ROOT, 'data', 'quest_notes.json')
    notes = json.load(open(src, encoding='utf-8')) if os.path.exists(src) else {}
    out = {}
    for key, n in notes.items():
        if key.startswith('_'): continue
        steps = []
        for st in n.get('steps') or []:
            z, wx, wy = note_world(st)
            assert len(st['text'].split()) < 20, ('note step text must stay under 20 words', st['text'])
            steps.append([st['text'], st['uiMap'], st['x'], st['y'], z['continent'], round(wx), round(wy),
                          round(st.get('minutes', 1) * 60), st.get('haveItem') or 0, st.get('objName') or '',
                          st.get('target') or '', 0 if st.get('friendly') else 1])   # [11] NPC(s) to target, [12] hostile
        # 'via': waypoints walked to, in order, before the quest's objectives (cave entrances the arrow would miss):
        # {text, uiMap, x, y, continent, worldX, worldY}; each is done once the player stands within a few yards of it
        via = []
        for w in n.get('via') or []:
            z, wx, wy = note_world(w)
            assert len(w['text'].split()) <= 12, ('via text must stay at 12 words or fewer', w['text'])
            via.append([w['text'], w['uiMap'], w['x'], w['y'], z['continent'], round(wx), round(wy)])
        ids = set()
        if n.get('match'):   # every quest with this name and objective, both factions (Forever adds variants, e.g. 96222)
            for fac in ('H', 'A'):
                for qid, q in json.load(open(os.path.join(ROOT, 'data', f'questdb_{fac}.json'))).items():
                    if q['name'] == n['match']['name'] and any(o.get('name') == n['match']['objective'] for o in q['objectives']):
                        ids.add(int(qid))
            assert ids, ('note matches no quest', key)
        else:
            ids = {int(x) for x in key.split(',')}
        for qid in ids:
            out[qid] = {'replaces': n.get('replaces') or [], 'steps': steps, 'turnin': n.get('turnin') or ''}
            if via: out[qid]['via'] = via
    with open(os.path.join(OUT, 'Data', 'Notes.lua'), 'w', encoding='utf-8') as fh:
        fh.write('-- Generated by tools/build_eq.py from data/quest_notes.json (hand-written quest sub-steps)\n')
        fh.write('NoobQuestDataLoaders = NoobQuestDataLoaders or {}\nNoobQuestDataLoaders.Notes = function(N)\n')
        for qid, n in sorted(out.items()):
            fh.write(f'N[{qid}]=' + lua(n) + '\n')
        fh.write('end\n')
    return len(out)


FM = {}


def derive_target(s, T):
    """routes written before router.py recorded targets: fill the step's NPC from the quest table (no re-routing)"""
    q = T.get(str(s.get('quest')))
    t = s['type']
    if t == 'sethearth': s['target'] = s.get('name'); return
    if t == 'fp': s['target'] = FM.get(int(s.get('id') or 0)) or None; return
    if not q: return
    if t in ('accept', 'turnin'):
        s['target'] = giver_name(q['start'] if t == 'accept' else q['end']) or None
    elif t == 'buy' and (s.get('vendor') or '').startswith('from '):
        s['target'] = s['vendor'][5:]
    elif t == 'obj':
        o = next((o for o in q['objectives'] if o.get('name') == s.get('objName')), None)
        if o and o.get('mobs'):
            ms = sorted(o['mobs'], key=lambda m: -(m.get('dropRate') or 0))
            s['target'], s['hostile'] = ';'.join(list(dict.fromkeys(m['name'] for m in ms if m.get('name')))[:3]), 1
        elif o and o.get('talkTo'):
            s['target'] = ';'.join([x['name'] for x in o['talkTo'] if x.get('name')][:3])


def write_routes():
    global FM
    FM = flight_masters()
    n = 0
    for path in sorted(glob.glob(os.path.join(ROOT, 'data', 'route_*_*.json'))):
        # only real routes: route_<H|A>_<race>.json and route_<H|A>_<race>_D.json. Experiments written with
        # router.py --out-suffix (e.g. _D_try) sorted after the real file and overwrote it in the addon.
        if not re.match(r'route_[HA]_[A-Za-z]+(_D)?\.json$', os.path.basename(path)): continue
        R = json.load(open(path))
        fac, race = R['faction'], R['race'] + ('_D' if R.get('dungeons') else '')
        T = json.load(open(os.path.join(ROOT, 'data', f'questdb_{R["faction"]}.json')))
        rows = []
        for s in R['steps']:
            m = s.get('map') or {}
            at = s.get('at') or {}
            rows.append([STEP_CODE[s['type']], s.get('quest') or s.get('id') or 0, m.get('uiMap') or 0, round(m.get('x') or 0, 1),
                         round(m.get('y') or 0, 1), round(s.get('level') or 0, 2), at.get('continent', -1), at.get('x', 0), at.get('y', 0),
                         (s.get('vendor') or '') if s['type'] == 'buy' else (s.get('town') or s.get('name') or ''), s.get('minutes') or 0]
                        + ([s.get('item') or 0, s.get('count') or 1, s.get('itemName') or ''] if s['type'] == 'buy' else
                           [0, 0, '', s.get('objName') or ''] if s['type'] == 'obj' else
                           [s.get('questIds') or []] if s['type'] == 'dungeon' else []))
            if not s.get('target'): derive_target(s, T)
            if s.get('target'):   # [20] NPC(s) to target ("A;B"), [21] 1 = hostile (the window's clickable verb)
                row = rows[-1]
                while len(row) < 19: row.append(0)
                row += [s['target'], 1 if s.get('hostile') else 0]
        with open(os.path.join(OUT, 'Data', f'Route_{fac}_{race}.lua'), 'w', encoding='utf-8') as fh:
            fh.write(f'-- Generated by tools/build_eq.py from {os.path.basename(path)} (tools/router.py, rules {R["rules"]})\n')
            fh.write(f'NoobQuestDataLoaders = NoobQuestDataLoaders or {{}}\nNoobQuestDataLoaders["Route_{fac}_{race}"] = function(R)\n')
            for i in range(0, len(rows), 200):
                fh.write('R[#R+1]=' + lua(rows[i:i + 200]) + '\n')
            fh.write('end\n')
        n += 1
    return n


# ------------------------------------------------------------------ API audit
ALLOWED = {
    'UnitFactionGroup', 'UnitName', 'UnitLevel', 'UnitRace', 'UnitClass', 'UnitXP', 'UnitXPMax',
    'C_Map.GetBestMapForUnit', 'C_Map.GetPlayerMapPosition', 'C_Map.GetMapInfo', 'C_Map.GetWorldPosFromMapPos', 'CreateVector2D', 'C_Reputation.GetFactionDataByID', 'date', 'Settings.RegisterCanvasLayoutCategory', 'IsControlKeyDown', 'C_GossipInfo.GetActiveQuests', 'C_GossipInfo.GetAvailableQuests',
    'C_GossipInfo.SelectActiveQuest', 'C_GossipInfo.SelectAvailableQuest', 'GetNumActiveQuests', 'GetActiveTitle', 'SelectActiveQuest',
    'GetNumAvailableQuests', 'GetAvailableTitle', 'SelectAvailableQuest', 'GetQuestID', 'AcceptQuest', 'ConfirmAcceptQuest',
    'IsQuestCompletable', 'CompleteQuest', 'GetNumQuestChoices', 'GetQuestReward', 'C_GameRules.IsHardcoreActive', 'Settings.RegisterAddOnCategory', 'InterfaceOptions_AddCategory', 'IsSecureCmd',
    'C_TaxiMap.GetAllTaxiNodes', 'C_QuestLog.GetAllCompletedQuestIDs', 'C_QuestLog.IsQuestFlaggedCompleted',
    'C_QuestLog.GetNumQuestLogEntries', 'C_QuestLog.GetInfo', 'C_QuestLog.IsOnQuest', 'C_QuestLog.IsComplete',
    'C_QuestLog.GetQuestObjectives', 'C_QuestLog.GetQuestIDForLogIndex', 'C_Container.GetItemCooldown', 'C_Item.GetItemCount',
    'GetBindLocation', 'GetTime', 'GetMoney', 'CreateFrame', 'C_Timer.After', 'C_Timer.NewTicker', 'canaccessvalue', 'issecretvalue',
    'InCombatLockdown', 'ShortestPathForever.API.Navigate', 'ShortestPathForever.API.Cancel', 'ShortestPathForever.API.PlanRoute',
    'ShortestPathForever.API.JourneyState', 'ShortestPathForever.API.Journey', 'ShortestPathForever.API.CurrentStop', 'ShortestPathForever.API.Ended',
    'pairs', 'ipairs', 'type', 'tostring', 'tonumber', 'select', 'next', 'print', 'format', 'pcall', 'error', 'assert', 'unpack',
    'string.format', 'string.lower', 'string.find', 'string.sub', 'string.gsub', 'string.match', 'string.rep', 'string.len',
    'table.insert', 'table.remove', 'table.sort', 'table.concat', 'math.floor', 'math.ceil', 'math.max', 'math.min', 'math.sqrt',
    'math.abs', 'math.huge', 'coroutine.create', 'coroutine.resume', 'coroutine.status', 'coroutine.yield', 'time', 'date', 'wipe',
    'setmetatable', 'rawget', 'tinsert', 'tremove', 'coroutine.running',
}
METHODS = {'lower', 'upper', 'HookScript', 'sub', 'match', 'gmatch', 'SetOwner', 'RegisterForClicks', 'SetAttribute', 'SetMaxLines', 'GetStringWidth', 'SetColorTexture', 'RegisterEvent', 'UnregisterEvent', 'SetScript', 'SetSize', 'SetPoint', 'SetMovable', 'EnableMouse', 'RegisterForDrag',
           'StartMoving', 'StopMovingOrSizing', 'CreateFontString', 'SetText', 'Show', 'Hide', 'SetBackdrop', 'SetBackdropColor',
           'SetBackdropBorderColor', 'SetJustifyH', 'SetJustifyV', 'SetWidth', 'SetHeight', 'SetValue', 'SetMinMaxValues',
           'SetValueStep', 'SetObeyStepOnDrag', 'GetValue', 'SetChecked', 'GetChecked', 'ClearAllPoints', 'SetClampedToScreen',
           'SetFrameStrata', 'IsShown', 'SetAllPoints', 'SetTextColor', 'GetXY', 'SetUserPlaced', 'SetWordWrap', 'SetNonSpaceWrap',
           'CreateTexture', 'SetColorTexture', 'gsub', 'find', 'Cancel', 'SetScrollChild', 'SetScrollChild', 'SetFontObject', 'SetEnabled', 'SetAlpha', 'GetPoint', 'SetScale'}


def audit(path):
    src = open(path, encoding='utf-8').read()
    code = re.sub(r'--\[(=*)\[.*?\]\1\]', '', src, flags=re.S)
    code = re.sub(r'--[^\n]*', '', code)
    code = re.sub(r'"(?:[^"\\\n]|\\.)*"' + r"|'(?:[^'\\\n]|\\.)*'", '""', code)
    local_fns = set(re.findall(r'function\s+([\w.:]+)', code)) | set(re.findall(r'local\s+function\s+(\w+)', code)) \
        | set(re.findall(r'local\s+(\w+)\s*=\s*function', code)) | set(re.findall(r'(\w+(?:\.\w+)*)\s*=\s*function', code))
    local_vars = set(re.findall(r'local\s+([\w\s,]+?)\s*=', code))
    lv = set()
    for g in local_vars: lv |= {x.strip() for x in g.split(',')}
    for g in re.findall(r'function\s*[\w.:]*\s*\(([^)]*)\)', code): lv |= {x.strip() for x in g.split(',')}
    bad = set()
    for m in re.finditer(r'(?<![:\w.])([A-Za-z_][\w.]*)\s*\(', code):
        name = m.group(1)
        if name in ('function', 'if', 'and', 'or', 'not', 'return', 'elseif', 'while', 'until', 'in'): continue
        root = name.split('.')[0]
        if name in ALLOWED or name in local_fns or root in ('EQ', 'self', 'W', 'Q', 'S', 'R', 'ns') or root in lv: continue
        bad.add(name)
    for m in re.finditer(r'(\w+)\s*:\s*(\w+)\s*\(', code):
        if m.group(2) not in METHODS and m.group(1) not in ('EQ', 'self'): bad.add(m.group(1) + ':' + m.group(2))
    return bad


def main():
    if os.path.isdir(OUT):
        for sub in ('Data',):
            shutil.rmtree(os.path.join(OUT, sub), ignore_errors=True)
    os.makedirs(os.path.join(OUT, 'Data'), exist_ok=True)
    # embedded navigation (vendored ShortestPathForever; SavedVariables and media paths already renamed)
    shutil.copytree(os.path.join(VENDOR, 'Nav'), os.path.join(OUT, 'Nav'), dirs_exist_ok=True)
    for f in ('Bindings.xml', 'LICENSE'): shutil.copy(os.path.join(VENDOR, f), os.path.join(OUT, f))
    write_world()
    counts = {f: write_quests(f) for f in ('H', 'A')}
    nroutes = write_routes()
    write_notes()
    srcs = sorted(glob.glob(os.path.join(SRC, '*.lua')))
    for f in srcs: shutil.copy(f, os.path.join(OUT, os.path.basename(f)))
    # TOC: navigation files first (same order as the old addon), then data, then NoobQuest
    old_toc = open(os.path.join(VENDOR, 'nav_toc.txt'), encoding='utf-8-sig').read()
    nav = [l for l in old_toc.splitlines() if l.startswith('Nav\\')]
    meta = [l for l in old_toc.splitlines() if l.startswith('## X-Forever') or l.startswith('## OptionalDeps')]
    order = ['Data.lua', 'Core.lua', 'Travel.lua', 'Router.lua', 'Guide.lua', 'Automation.lua', 'UI.lua']
    toc = ['## Interface: 16001', '## Title: NoobQuest', '## Notes: Safety-first leveling router for WoW Forever: picks, orders and re-routes quests for you. /noobquest or /nq',
           '## Author: personal (navigation: ShortestPathForever by cjber, GPL-3.0-or-later)', f'## Version: {VERSION}',
           '## X-License: GPL-3.0-or-later', '## SavedVariables: NoobQuestDB, NoobQuestNavDB', '## SavedVariablesPerCharacter: NoobQuestCharDB, NoobQuestNavCharDB',
           *meta, *nav, 'Data\\World.lua', 'Data\\Quests_H.lua', 'Data\\Quests_A.lua', 'Data\\Notes.lua',
           *['Data\\' + os.path.basename(p) for p in sorted(glob.glob(os.path.join(OUT, 'Data', 'Route_*.lua')))],
           *[o for o in order if os.path.exists(os.path.join(SRC, o))]]
    open(os.path.join(OUT, 'NoobQuest.toc'), 'w', encoding='utf-8').write('\n'.join(toc) + '\n')
    open(os.path.join(OUT, 'NOTICE.md'), 'w', encoding='utf-8').write(
        '# NoobQuest\n\nEmbeds ShortestPathForever by cjber (https://github.com/cjber/shortest-path-forever), GPL-3.0-or-later, in Nav/ '
        '(SavedVariables renamed to NoobQuestNavDB/NoobQuestNavCharDB). Quest data derived from QuestieDB (GPL-3.0). '
        'The combined addon is distributed under GPL-3.0-or-later (see LICENSE).\n')
    bad = {}
    for f in srcs:
        b = audit(f)
        if b: bad[os.path.basename(f)] = sorted(b)
    print(f'NoobQuest {VERSION}: quests H={counts["H"]} A={counts["A"]}, routes={nroutes}, sources={len(srcs)}')
    if bad:
        print('API AUDIT FAILED:', bad); sys.exit(1)
    print('API audit OK')


if __name__ == '__main__':
    main()
