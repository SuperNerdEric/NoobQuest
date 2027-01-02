"""Package the NoobQuest addon: Interface/AddOns/NoobQuest/
  - Data/World.lua     zones (bounds), flight nodes/paths, transport legs, inns
  - Data/Quests_<F>.lua  compact quest table per faction, wrapped in a loader function (only the player's faction is built)
  - Data/Route_<F>_<Race>.lua  cached routes (from data/route_*.json, built by tools/build_routes.py with the addon's router)
  - Lua sources from nq_src/, Nav/ (embedded ShortestPathForever, SavedVariables renamed), Bindings.xml
Runs the API audit on every non-Nav Lua file (allowlist below); the build fails on unknown calls.
"""
import hashlib
import math, glob, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb

ROOT = qdb.ROOT
OUT = os.path.join(ROOT, 'NoobQuest')  # the built addon; Interface/AddOns/NoobQuest is a junction to this folder
VENDOR = os.path.join(ROOT, 'vendor')  # embedded ShortestPathForever (Nav/), Bindings.xml, LICENSE, nav_toc.txt
SRC = os.path.join(ROOT, 'nq_src')
ZG = json.load(open(os.path.join(ROOT, 'data', 'zonegraph.json')))
VERSION = open(os.path.join(ROOT, 'VERSION')).read().strip()  # bumped and tagged by the Scheduled release workflow

FLAG_BITS = {'repeatable': 1, 'dungeon': 2, 'escort': 4, 'timed': 8, 'event': 16, 'itemStarted': 32, 'eliteTarget': 64,
             'classQuest': 128, 'profession': 256, 'unknownObjectives': 512, 'diesOnPurpose': 1024,
             'ownGear': 2048}


def read_places():
    """notes/npc_places.txt -> {(kind, id): (hint, {wordings it replaces})}: where an NPC / object stands"""
    path, out = os.path.join(ROOT, 'notes', 'npc_places.txt'), {}
    if not os.path.exists(path): return out
    for line in open(path, encoding='utf-8'):
        line = line.split('#', 1)[0].strip()
        if not line: continue
        parts = [x.strip() for x in line.split('|')]
        kind, ids = parts[0].split(None, 1)
        was = {w.strip() for w in parts[2][4:].split(';')} if len(parts) > 2 and parts[2].startswith('was:') else set()
        assert kind in ('npc', 'object') and parts[1] and len(parts[1].split()) <= 7, ('bad npc_places line', line)
        for i in ids.split(','): out[(kind, int(i))] = (parts[1], frozenset(was))
    return out


_NOTES = None


def load_notes():
    """data/quest_notes.json with notes/npc_places.txt applied: every quest that deals with a listed NPC / object at
    its spot (the one giver, the one turn-in, an objective that is that NPC / object) gets its place hint, unless it
    has a hint of its own that is not one of the place's old wordings. A quest whose note it shares with others gets
    a note of its own (key = its id, last, so it wins)."""
    global _NOTES
    if _NOTES is not None: return _NOTES
    src = os.path.join(ROOT, 'data', 'quest_notes.json')
    notes = json.load(open(src, encoding='utf-8')) if os.path.exists(src) else {}
    places = read_places()
    if not places:
        _NOTES = notes
        return notes
    qdb = {}
    for fac in ('H', 'A'):
        for k, v in json.load(open(os.path.join(ROOT, 'data', f'questdb_{fac}.json'), encoding='utf-8')).items():
            qdb.setdefault(int(k), v)
    eff = {}   # quest id -> its note (the last key covering it wins, as everywhere below)
    for key, n in notes.items():
        if key.startswith('_'): continue
        for qid in note_ids_of(key, n, {str(k): v for k, v in qdb.items()} if n.get('match') else None): eff[qid] = n
    changed, nq = {}, 0
    for qid, q in sorted(qdb.items()):
        n = eff.get(qid) or {}
        new = {}
        for f, src_ in (('accept', 'start'), ('turnin', 'end')):
            ents = [g for g in q.get(src_) or [] if g.get('kind') in ('npc', 'object')]
            pl = places.get((ents[0]['kind'], ents[0]['id'])) if len(ents) == 1 else None
            if pl and (not n.get(f) or n[f] in pl[1]) and n.get(f) != pl[0]: new[f] = pl[0]
        hints = dict(n.get('hints') or {})
        for oi, o in enumerate(q.get('objectives') or [], 1):
            if not o.get('locations') or len(o['locations']) > 2: continue   # one NPC / object at one spot
            if o['kind'] in ('kill', 'killcredit'): keys = [('npc', m['id']) for m in o.get('mobs') or []] or [('npc', o.get('id'))]
            elif o['kind'] == 'object': keys = [('object', o.get('id'))]
            elif o['kind'] == 'item': keys = [('npc', m['id']) for m in o.get('mobs') or []] + [('object', m['id']) for m in o.get('objects') or []]
            else: continue
            pls = {places[k] for k in keys if k in places}
            if len(pls) != 1: continue
            h, was = next(iter(pls))
            cur = hints.get(str(oi))
            if (not cur or cur in was) and cur != h: hints[str(oi)] = h
        if hints != (n.get('hints') or {}): new['hints'] = hints
        if new:
            e = json.loads(json.dumps(n)) if n else {'replaces': [], 'steps': [], 'source': 'notes/npc_places.txt'}
            e.pop('match', None)
            e.update(new)
            changed[str(qid)] = e
            nq += 1
    for k, e in changed.items():
        notes.pop(k, None)
        notes[k] = e
    print(f'  NPC / object place hints (notes/npc_places.txt): {nq} quests given one')
    _NOTES = notes
    return notes


_DO = None


def load_do():
    """{quest id: {objective number: text}}: what to do, in place of "Do" ("Kill Grel'borg the Miser"). Written by hand
    in the batch files data/quest_do/*.json (every page read twice: notes/quest_do/README.md); only loaded here.
    An empty text: read, and "Do" stays."""
    global _DO
    if _DO is None:
        _DO = {}
        for f in sorted(glob.glob(os.path.join(ROOT, 'data', 'quest_do', '*.json'))):
            for qid, t in json.load(open(f, encoding='utf-8')).items():
                assert int(qid) not in _DO, ('quest in two data/quest_do files', qid, f)
                for i, s in t.items():
                    assert i.isdigit() and isinstance(s, str) and len(s.split()) <= 12, ('do text: 12 words or fewer', f, qid, i, s)
                _DO[int(qid)] = t
    return _DO


_DO_NAMES, _DO_MOVED = None, set()


def do_text(qid, oi, name):
    """The data/quest_do text of a quest's objective, None when nobody has read it yet. data/quest_do_names.json has the
    name each objective had when it was read: after a data refresh that reorders or renames the objectives the text is
    left out (and the build says so) instead of standing on the wrong step."""
    global _DO_NAMES
    if _DO_NAMES is None:
        f = os.path.join(ROOT, 'data', 'quest_do_names.json')
        _DO_NAMES = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    text = (load_do().get(int(qid)) or {}).get(str(oi))
    was = (_DO_NAMES.get(str(qid)) or {}).get(str(oi))
    if text is None or was is None or was == (name or ''): return text
    if (qid, oi) not in _DO_MOVED:
        _DO_MOVED.add((qid, oi))
        print(f'  do text left out, objective changed: quest {qid} step {oi}: "{was}" is now "{name or str()}" ("{text}")')
    return None


def note_ids():
    """quest id -> note entry from data/quest_notes.json (ids or name+objective matches)"""
    notes = load_notes()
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

# ------------------------------------------------------------------ items used by a step
# A step whose work is using an item (throw the pouch, drink the sapta, use the staff on a corpse) gets that item, so
# clicking the step's verb uses it (UI.SetLine). Hand-written notes set it with 'useItem' (0 = none); otherwise it is the
# quest's provided item when the text names it right after a use-verb ("Use the Pouch of Tomb Dust ...").
ITEMS = None
USE_VERB = r'\b(use|using|with|throw|throwing|drink|open|read|plant|place|wear|light|ring|blow|pour)\b[^.;]*?'


def item_name(iid):
    global ITEMS
    if ITEMS is None: ITEMS = json.load(open(os.path.join(ROOT, 'data', 'items.json'), encoding='utf-8'))
    return (ITEMS.get(str(iid)) or {}).get('name') or ''


def use_item(text, q, explicit=None):
    """[itemID, itemName] the step uses, or [0, '']"""
    if explicit is not None:
        return [int(explicit), item_name(explicit)] if explicit else [0, '']
    pid = (q or {}).get('items', {}).get('provided') or 0
    name = item_name(pid) if pid else ''
    if name and re.search(USE_VERB + re.escape(name.lower()), (text or '').lower()):
        return [int(pid), name]
    return [0, '']


# item objectives looted from an object only by using the quest's provided item there, where the two names share no
# word (hand-checked: Sign of the Earth at the pillars, Drawing Kit on the runes, Jaron's Pick at the dig spots,
# Glowing Crystal Prison on the Doomguard, Transcription Kit at the glyphs, Demon Summoning Torch at the cave,
# Blood Stained Pike on Goraluk's corpse)
OBJ_USE = {717, 793, 3449, 5245, 7583, 8309, 8481, 5127}
OBJ_NO_USE = {2359}   # Klaven's Tower: the journal comes out of the Duskwood Chest (Kearnen's Journal only shares a word)


def _words(name):
    return {w.rstrip('s') for w in re.findall(r"[a-z']+", name.lower()) if not w.endswith("'s") and w not in ('of', 'the', 'a', 'an')}


def filled_from(q, o):
    """an item objective you get by using the provided item at an object: the item turns into the objective item
    (Untapped -> Tapped Dowsing Widget, Empty -> Filled Sampler, Empty Termite Jar -> Plagueland Termites), or OBJ_USE.
    A provided item merely mentioned ("Use an Evergreen Pouch with ... Un'Goro Soil") doesn't count."""
    pid = (q.get('items') or {}).get('provided')
    if not pid or int(q['id']) in OBJ_NO_USE: return False
    return int(q['id']) in OBJ_USE or bool(_words(item_name(pid)) & _words(o.get('name') or ''))


def giver_name(givers):
    """name of the giver whose spawn the row uses (the first with spawns); '' for objects/items"""
    g = next((g for g in givers if g.get('spawns')), None)
    return (g.get('name') or '') if g and g.get('kind', 'npc') == 'npc' else ''


def load_questdb(fac):
    """data/questdb_<fac>.json with the objective names written by hand in data/quest_notes.json 'names' ({objective
    number: name}). The data names some objectives after an object or credit marker ("Cannon Ammunition" three times,
    "Credit"), the client by what is done ("First Ship Charge planted"); the addon matches the two by name
    (NQ.ObjProgress), so such a step never ticked off before the whole quest was complete. Names are read from the
    quest's page and written by hand, never worked out here. 'dataName' keeps the old name (write_routes)."""
    T, notes = json.load(open(os.path.join(ROOT, 'data', f'questdb_{fac}.json'))), note_ids()
    for qid, q in T.items():
        for i, name in ((notes.get(int(qid)) or {}).get('names') or {}).items():
            assert 1 <= int(i) <= len(q['objectives']), ('names: no such objective', qid, i)
            o = q['objectives'][int(i) - 1]
            o['dataName'], o['name'] = o.get('name') or '', name
    return T


def quest_rows(fac):
    global NOTES
    NOTES = note_ids()
    T = load_questdb(fac)
    # factions some quest needs a standing with: their turn-in gains go in [36] so the guide simulation earns them
    gating = {r[k][0] for r in (q.get('reputation') for q in T.values()) if r for k in ('min', 'max') if r[k]}
    rows, drops = [], {}
    # npc id -> the spots other quests hunt it at (kill / drop objectives): a start item's drop is farmed there, so
    # its kills double up with that quest's (nq_src/Router.lua sharedWork)
    hunts = {}
    for q in T.values():
        for o in q['objectives']:
            if o['kind'] in ('kill', 'item') and o.get('mobs') and o.get('locations'):
                for m in o['mobs']:
                    hunts.setdefault(m.get('id'), []).append(o['locations'][0])
    for qid, q in T.items():
        fl = q['flags']
        did = q.get('dungeon') if str(q.get('dungeon')) in DUNGEONS else None
        near = q.get('nearDungeon') or 0
        if (fl['dungeon'] and not did) or fl['event'] or fl['profession'] or fl['repeatable'] or fl.get('removed') or fl.get('pvp'): continue
        ent = pt(DUNGEONS[str(did)]['entrances'][0]) if did else None
        s = ent if did and q.get('startInDungeon') else next((pt(sp) for g in q['start'] for sp in (g.get('spawns') or [])), None)
        e = ent if did and q.get('endInDungeon') else next((pt(sp) for g in q['end'] for sp in (g.get('spawns') or [])), None)
        sitem = next((g for g in q['start'] if g.get('kind') == 'item'), None) if fl.get('itemStarted') else None
        sdrop = start_drop(sitem, e, hunts, fac) if sitem and not s else None
        if sdrop: s = sdrop[0]   # started by an item a monster drops: the start is where it drops (looted there)
        if sitem and not s: s = e   # started by using an item from the bags: no giver to walk to (placeholder point)
        if not s or not e: continue
        # one point per objective: {uiMap, x, y, cont, wx, wy, workSeconds, buyItemID, buyCount, vendorName, itemName,
        #   objectiveName} - the name matches the client's objective line ("Mottled Boar slain: 3/10") for progress
        # (buy objectives: every friendly vendor location, the router picks the nearest)
        objs = []
        note = NOTES.get(int(qid)) or {}
        for oi, o in enumerate(q['objectives'], 1):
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
                        hostile = 1 if o.get('pickpocket') else 0   # pickpocketed from an enemy: skull, not star
                # [12] objective name (client progress line), [13] NPC to target ("A;B"), [14] 1 = hostile,
                # [15] object objectives: every spawn cluster {uiMap, x, y, cont, wx, wy} (arrow to the nearest)
                p += [o.get('name') or '', tgt, hostile]
                if not b and o.get('objects') and not o.get('mobs'):
                    p.append([pt(c) for c in (o.get('locations') or [])[:10] if pt(c) and pt(c)[3] >= 0])
                # [16], [17]: item the objective is done with (explore/object/kill credit: "Using the Bamboo Cage Key,
                # free ...", "Stab a Devilsaur with the Devilsaur Barb"; an item you get by using the provided one at an
                # object: "Use the untapped dowsing widget near the pool" -> Tapped Dowsing Widget) - the verb click uses it
                done_with = o['kind'] in ('explore', 'object', 'killcredit') or (
                    o['kind'] == 'item' and o.get('objects') and not o.get('mobs') and filled_from(q, o))
                ui = use_item(q['objectivesText'], q) if not b and done_with else [0, '']
                ou = (note.get('objUse') or {}).get(str(oi))   # the Wowhead review: the item this objective is done with
                if ou is not None and not b:   # 0: done with no item (overrides the objectives-text guess)
                    ui = [int(ou), item_name(ou)] if ou else [0, '']
                    assert not ou or ui[1], ('objUse item not in data/items.json', qid, ou)
                hint = (note.get('hints') or {}).get(str(oi)) or ''
                # [19] what to do, in place of "Do" (note 'do', else data/quest_do; written by hand: "Kill Grel'borg the Miser")
                do = (note.get('do') or {}).get(str(oi)) or do_text(qid, oi, o.get('name')) or ''
                assert len(do.split()) <= 12, ('do text must stay at 12 words or fewer', qid, do)
                if ui[0] or hint or do:
                    if len(p) < 15: p.append(0)
                    p += ui if ui[0] else [0, '']
                # [18] a short hint added to the step's text (the Wowhead review: "upstairs in the inn")
                if hint or do: p.append(hint)
                if do: p.append(do)
                objs.append(p)
        kills = [list(k) for o in q['objectives'] if not (did and o.get('inDungeon')) for k in (o.get('kills') or [])]
        # unique named monsters (<= 2 spawns) count like an elite patrol: one is fine, two block the spot
        guards = [[h['maxLevel'] or 0, h['minLevel'] or 0, h['minYards'],
                   2 if h['rank'] in ('normal', 'rare') and (h.get('spawnCount') or 99) <= 2 else RANK.get(h['rank'], 0)] for i, h in enumerate(q['nearbyHostiles'])
                  if i < 8 or h['rank'] in ('elite', 'rare-elite', 'boss') or (h.get('spawnCount') or 99) <= 2]   # every elite/boss/unique: they block at any radius
        if note:
            fl = dict(fl)
            if note.get('escort') is not None:   # the Wowhead review: an escort (or acts like one) / not one after all
                fl['escort'] = bool(note['escort'])
            # the notes say how to do the objectives the data could not place (e.g. an item that appears when you die)
            rep = {r.lower() for r in note.get('replaces') or []}
            if fl.get('unknownObjectives') and all((o.get('name') or '').lower() in rep or o.get('locations')
                                                  for o in q['objectives'] if o['kind'] in ('item', 'kill', 'killcredit', 'object')):
                fl['unknownObjectives'] = False
            if note.get('diesOnPurpose'): fl['diesOnPurpose'] = True
        flags = sum(b for k, b in FLAG_BITS.items() if fl.get(k))
        # 37: items dropped or looted in the world that the auction house sells too (the router may buy instead):
        #   {{objectiveName, itemID, count, kills {{count, mobLevel}} spared by buying, {buy point, ...}}} or 0;
        #   a buy point is laid out like a buy objective's: {.., 30, itemID, count, "at the X Auction House", itemName,
        #   objectiveName, auctioneer, 0}
        ahalt = []
        for o in q['objectives']:
            a = o.get('auctionAlt')
            if not a or (did and o.get('inDungeon')): continue
            if (o.get('name') or '').lower() in {r.lower() for r in (note.get('replaces') or [])}: continue
            pts = [pt(v['at']) + [30, a['item'], a['count'], v['label'], a['name'] or '', o.get('name') or '', v.get('name') or '', 0]
                   for v in a['vendors'] if v.get('at') and pt(v['at']) and pt(v['at'])[3] >= 0]
            if pts: ahalt.append([o.get('name') or '', a['item'], a['count'], [list(k) for k in o.get('kills') or []], pts])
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
        if sdrop: drops[int(qid)] = sdrop[1]
        repreq = [(rr.get('min') or [0, 0])[0], (rr.get('min') or [0, 0])[1], (rr.get('max') or [0, 0])[0], (rr.get('max') or [0, 0])[1]] if rr else 0
        rows.append((int(qid), [q['name'], q['questLevel'] or 0, q['requiredLevel'] or 1, q['requiredMaxLevel'] or 0, q['xp']['base'] or 0,
                                *fight_levels(q, sdrop), flags, race_mask(q['races']),
                                class_mask(q['classes']), [int(x) for x in q['prereqAll']], [int(x) for x in q['prereqAny']],
                                [int(x) for x in q['exclusiveTo']], s, objs, e, round(q['minutes'] * 60), kills, guards, buy, patrol,
                                # 23: its dungeon; 0 for a quest of several dungeons (41: it rides along with one of
                                # their runs the plan has, never brings one: Router.lua R.Riders)
                                (q['objectivesText'] or '')[:160], 0 if q.get('dungeons') else did or 0,
                                1 if did and q.get('startInDungeon') else 0,
                                1 if did and q.get('endInDungeon') else 0, rep, repreq,
                                [list(g) for g in (q.get('approach') or [])],   # 28: monsters around the quest's spots
                                giver_name(q['start']), giver_name(q['end']),   # 29, 30: quest giver / turn-in NPC (targeting)
                                int(sitem['id']) if sitem else 0, (sitem or {}).get('name') or '',   # 31, 32: start item
                                gate_row(q.get('gate')),   # 33: when Questie offers it (see nq_src/Data.lua GATE)
                                quest_items(q),   # 34: items the quest uses (bag tooltips)
                                near if str(near) in DUNGEONS else 0,   # 35: dungeon it is filed under, done outside
                                [[f, a] for f, a in q.get('repReward') or [] if f in gating and a] or 0,   # 36: standing gained
                                ahalt or 0]))   # 37: auction house instead of farming
    out = chain_links(rows, {int(k): int(q['breadcrumbFor']) for k, q in T.items() if q.get('breadcrumbFor')})
    for qid, r in out:   # after [38] (chain_links): the monsters on the quest's walk, and the ones it kills
        q = T[str(qid)]
        r.append([list(g) for g in q.get('pathMobs') or []] or 0)   # 39: {{npcId, level, elite, count}} (Router.lua R.Danger)
        r.append(list(q.get('targetMobs') or []) or 0)               # 40: npc ids its kill/drop objectives count
        alts = [d for d in q.get('dungeons') or [] if str(d) in DUNGEONS]
        r.append(alts if q.get('dungeons') and alts else 0)            # 41: its dungeons, when several (Router.lua R.Riders)
        r.append(drops.get(qid) or 0)   # 42: started by a monster's drop {farmSeconds, kills, mobLevel, mobNames, friendly} (Router.lua questStops)
    return out


# a quest-starting item no hand reading gives a rate for: the objectives' default (tools/build_questdb.py)
START_DROP_RATE = 35.0
FRIENDLY_GIVE_SECONDS = 10   # a start item a friendly NPC hands over: a short talk
# how much farther from the turn-in a spot another quest hunts the droppers at may be than their nearest spawn
SHARED_DROP_YD = 400


def start_drop(sitem, e, hunts, fac):
    """(start point, [farmSeconds, kills, mobLevel, "Mob;Mob", friendly]) for an item that starts a quest and drops from
    normal monsters out in the world (The Collector's Gold Pickup Schedule from Riverpaw gnolls), or None. The spot: where
    another quest hunts a dropper (hunts: npc id -> objective spots), so the farm doubles up with its kills; else the
    dropper's spawn. Of those, the one nearest the turn-in (spawns in other zones are never visited). Farmed like an
    item objective: 100 / rate kills at half a minute each.
    Some "droppers" are friendly NPCs who hand the item over (the Elegant Letter from rogue trainers of both factions,
    data/npcs.json friendlyToFaction and the gossip flag): those of the other faction are skipped, and when friendly ones give it the start
    is the nearest of them, a talk with no kills (friendly = 1), named first."""
    def giver(m):   # the faction of a friendly NPC one talks to (gossip flag, one side only), else None (a monster)
        n = npc_info().get(str(m.get('npc'))) or {}
        f = n.get('friendlyToFaction')
        return f if f in ('A', 'H') and (n.get('npcFlags') or 0) & 1 else None
    droppers = [m for m in sitem.get('dropsFrom') or [] if m.get('rank') == 'normal' and giver(m) in (None, fac)]
    friends = [m for m in droppers if giver(m) == fac]
    if friends: droppers = friends
    def nearest(shared):
        best, bd = None, None
        for m in droppers:
            if not m.get('maxLevel'): continue
            for sp in (hunts.get(m.get('npc')) or []) if shared else (m.get('spawns') or []):
                p = pt(sp)
                if not p or p[0] == 0 or p[3] < 0: continue
                d = math.hypot(p[4] - e[4], p[5] - e[5]) if e and e[3] == p[3] else 1e9
                if bd is None or d < bd: best, bd = (p, m), d
        return best, bd
    own, od = nearest(False)
    if not own: return None
    if friends:   # a friendly NPC gives it: talk to the nearest one
        p, m = own
        return p, [FRIENDLY_GIVE_SECONDS, 0, 0, m['name'], 1]
    sh, sd = nearest(True)
    # a shared spot unless it is much farther out than the droppers' own nearest spawn (yards)
    p, m = sh if sh and sd <= od + SHARED_DROP_YD else own
    kills = math.ceil(100 / START_DROP_RATE)
    lv = round(((m.get('minLevel') or m['maxLevel']) + m['maxLevel']) / 2)
    names = ';'.join(sorted({x['name'] for x in droppers if x.get('name')})[:6])
    return p, [kills * 30, kills, lv, names, 0]


_NPCS = None
def npc_info():
    """data/npcs.json: npc id -> {name, friendlyToFaction, ...}"""
    global _NPCS
    if _NPCS is None: _NPCS = json.load(open(os.path.join(ROOT, 'data', 'npcs.json'), encoding='utf-8'))
    return _NPCS


def fight_levels(q, sdrop):
    """[6]/[7] the monsters' levels: the objectives', and the ones a start item drops from (looted before accepting)"""
    lo, hi = q['fightLevels'] or [-1, 0]
    if sdrop and not sdrop[1][4]:   # a friendly giver is no fight
        lv = sdrop[1][2]
        lo, hi = (lv if lo < 0 else min(lo, lv)), max(hi, lv)
    return lo, hi


def chain_links(rows, crumbs=None):
    """Quests that give no XP (data/quest_xp.json, read by hand: a step of a chain, a quest for reputation) are worth
    only the chain they open: keep one while a quest that needs it first (prerequisite, all or any) is kept, through
    other no-XP steps, and drop the rest. A breadcrumb opens the quest it leads to (crumbs: {breadcrumb: target}):
    Yuka Screwspigot, in the log, keeps Ribbly Screwspigot from being offered until it is handed in. Row [38]: the kept quests it opens (nq_src/Router.lua R.Usable), 0 for a
    quest with XP of its own."""
    byid = dict(rows)
    opens = {}
    for qid, r in rows:
        for p in set(r[10]) | set(r[11]):
            if p in byid and p != qid: opens.setdefault(p, []).append(qid)
    for b, t in (crumbs or {}).items():
        if b in byid and t in byid and b != t and t not in opens.get(b, []): opens.setdefault(b, []).append(t)
    keep = {qid for qid, r in rows if r[4] > 0}
    grew = True
    while grew:   # a no-XP step is kept once a quest it opens is kept (chains of no-XP steps take several rounds)
        grew = False
        for qid, r in rows:
            if qid not in keep and any(f in keep for f in opens.get(qid, ())):
                keep.add(qid); grew = True
    out = []
    for qid, r in rows:
        if qid not in keep: continue
        r.append(sorted(f for f in opens.get(qid, ()) if f in keep) if r[4] <= 0 else 0)   # 38: what it opens
        out.append((qid, r))
    return out


def quest_items(q):
    """{{itemID, count, role [, objectiveName]}, ...}: items the quest uses, for the bag tooltip tag (nq_src/Guide.lua
    ItemUses) and for items several quests ask for (nq_src/Router.lua ItemNeed: the bags' stack is shared out).
    role 1 = an objective collects it (with its objective name, as the client's progress line and [15][12] give it),
    2 = needed for the quest (not an objective: a key, a bauble to use), 3 = the quest gives it to use. The item that
    starts the quest is [31]. 0 when none."""
    out, seen = [], set()
    def add(iid, n, role, name=None):
        iid = int(iid or 0)
        if iid > 0 and iid not in seen:
            seen.add(iid); out.append([iid, int(n or 1), role] + ([name] if name else []))
    for o in q['objectives']:
        if o['kind'] == 'item': add(o.get('id'), o.get('count'), 1, o.get('name') or '')
    for iid in q['items'].get('required') or []: add(iid, 1, 2)
    add(q['items'].get('provided'), 1, 3)
    return out or 0


def gate_row(g):
    """{blockDone {}, blockActive {}, needActive, needStarted, altFor {[pre] = {...}}} or 0 (tools/build_questdb.py gate)"""
    if not g: return 0
    return [[int(x) for x in g['blockDone']], [int(x) for x in g['blockActive']], int(g['needActive'] or 0),
            int(g['needStarted'] or 0), {int(k): [int(x) for x in v] for k, v in (g.get('altFor') or {}).items()}]


def write_quests(fac):
    rows = quest_rows(fac)
    path = os.path.join(OUT, 'Data', f'Quests_{fac}.lua')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write('-- Generated by _guide_project/tools/build_nq.py from QuestieDB Forever. Fields: see nq_src/Data.lua\n')
        fh.write(f'NoobQuestDataLoaders = NoobQuestDataLoaders or {{}}\nNoobQuestDataLoaders["Quests_{fac}"] = function(Q)\n')
        for qid, r in sorted(rows):
            fh.write(f'Q[{qid}]={lua(r)}\n')
        fh.write('end\n')
        # quests the player may keep for dungeon runs: dungeon quests and every quest whose chain leads to one
        T = load_questdb(fac)
        chain = {int(k) for k, q in T.items() if q['flags'].get('dungeon') or q.get('nearDungeon')}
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
        write_chains(fh, fac, T)
    return len(rows)


def write_chains(fh, fac, T):
    """Quest chains for the full route's chain window (nq_src/UI.lua): every quest joined to another by a prerequisite
    (all or any) or Questie's nextQuestInChain, kept or not (no-XP steps the router drops still belong to the chain).
    C[id] = {name, questLevel, raceMask, classMask, {quests it needs first}}; the window walks this graph both ways
    and keeps the quests the player's race and class can take. Removed, event and repeatable quests are left out."""
    def ok(q): return q and not any(q['flags'].get(k) for k in ('removed', 'event', 'repeatable', 'pvp'))
    pre = {}
    for k, q in T.items():
        if not ok(q): continue
        qid = int(k)
        for p in (q.get('prereqAll') or []) + (q.get('prereqAny') or []):
            p = int(p)
            if p != qid and ok(T.get(str(p))): pre.setdefault(qid, set()).add(p)
        n = q.get('next')
        if n and int(n) != qid and ok(T.get(str(n))): pre.setdefault(int(n), set()).add(qid)
    ids = set(pre) | {p for ps in pre.values() for p in ps}
    fh.write(f'NoobQuestDataLoaders["Chains_{fac}"] = function(C)\n')
    for qid in sorted(ids):
        q = T[str(qid)]
        fh.write(f'C[{qid}]=' + lua([q['name'] or '', q['questLevel'] or 0, race_mask(q['races']), class_mask(q['classes']),
                                     sorted(pre.get(qid, ()))]) + '\n')
    fh.write('end\n')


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
                     round((t.get('avgWaitSeconds') or 60) + (t.get('rideSeconds') or 60) + 120), t.get('site') or a.get('site') or ''])   # +120 s: dock walk, loading, missed departures (the travel model's transport cost)
    inns = [[i['npc'], i['name'], i['town'], i['faction'] or '', i['uiMap'] or 0, round(i['x'], 1), round(i['y'], 1),
             -1 if i['continent'] is None else i['continent'], round(i['wx'] or 0), round(i['wy'] or 0)] for i in ZG['inns']]   # continent -1: placed in game
    with open(os.path.join(OUT, 'Data', 'World.lua'), 'w', encoding='utf-8') as fh:
        fh.write('-- Generated by _guide_project/tools/build_nq.py from ShortestPathForever data (client DB2 1.60.1)\n')
        fh.write('NoobQuestDataLoaders = NoobQuestDataLoaders or {}\nNoobQuestDataLoaders.World = function(W)\n')
        fh.write('W.zones=' + lua(zones) + '\n')
        # zone levels and on-foot adjacency (zone by zone: the cities next to a zone): zoneInfo[uiMap] = {low (0 = unknown), city (0/1), high}
        info, adj = {}, {}
        for u, z in ZG['zones'].items():
            info[int(u)] = [z.get('low') or 0, 1 if z.get('city') else 0, z.get('high') or 0]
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
        import xpmath
        fh.write('W.xpToNext=' + lua([xpmath.XP_TO_NEXT[l] for l in range(1, 60)]) + '\n')
        fh.write('end\n')


DUNGEONS = json.load(open(os.path.join(ROOT, 'data', 'dungeons.json'))) if os.path.exists(os.path.join(ROOT, 'data', 'dungeons.json')) else {}


def note_world(st):
    """note step / waypoint {uiMap, x, y} -> (zone, worldX, worldY); continent -1 when the zone has no offline bounds"""
    z = ZG['zones'].get(str(st['uiMap'])) or {}
    if z.get('bounds') and None not in z['bounds']:
        minX, minY, maxX, maxY = z['bounds']
        return z, maxX - st['y'] / 100 * (maxX - minX), maxY - st['x'] / 100 * (maxY - minY)
    return {'continent': -1}, 0, 0   # no offline map rectangle (Shen'dralas): the addon asks the client


def note_ids_of(key, n, qdb_all):
    """quest ids a note entry covers: its key's ids, or every quest with the 'match' name and objective (both factions:
    Forever adds variants, e.g. 96222)"""
    if not n.get('match'): return {int(x) for x in key.split(',')}
    return {int(qid) for qid, q in qdb_all.items()
            if q['name'] == n['match']['name'] and any(o.get('name') == n['match']['objective'] for o in q['objectives'])}


ICONS = ('Accept', 'TurnIn', 'Kill', 'Loot', 'Gather', 'Talk', 'Use', 'Escort', 'Cave', 'Corpse', 'Flight', 'Buy',
         'Travel')   # the navigation arrow's objective icons (tools/make_media.py draws Nav/media/Markers/<name>)


def write_icons():
    """data/objective_icons.json -> Data/ObjIcons.lua: I[questID] = {o = {[objective name] = icon}, n = {[note step] =
    icon}}, the icon the arrow wears while it leads to that objective. The catalog was made by reading every objective
    (O<n>: the QuestieDB objective, N<n>: the quest_notes.json sub-step); the client's objective name is the key the
    step rows carry ([15]), so an O index is resolved to its name here."""
    cat = json.load(open(os.path.join(ROOT, 'data', 'objective_icons.json'), encoding='utf-8'))
    qdb = {}
    for fac in ('H', 'A'): qdb.update(load_questdb(fac))
    with open(os.path.join(OUT, 'Data', 'ObjIcons.lua'), 'w', encoding='utf-8') as fh:
        fh.write('-- Generated by tools/build_nq.py from data/objective_icons.json (objective icon per quest objective)\n')
        fh.write('NoobQuestDataLoaders = NoobQuestDataLoaders or {}\nNoobQuestDataLoaders.ObjIcons = function(I)\n')
        for qid, lines in sorted(cat.items(), key=lambda kv: int(kv[0])):
            objs = (qdb.get(qid) or {}).get('objectives') or []
            o, n = {}, {}
            for k, icon in lines.items():
                assert icon in ICONS, ('unknown objective icon', qid, k, icon)
                i = int(k[1:])
                if k[0] == 'N':
                    n[i] = icon
                elif i <= len(objs):
                    o.setdefault(objs[i - 1].get('name') or '', icon)
            parts = []
            if o: parts.append('o=' + lua(o))
            if n: parts.append('n={' + ','.join(f'[{i}]={lua(v)}' for i, v in sorted(n.items())) + '}')
            if parts: fh.write(f'I[{qid}]={{' + ','.join(parts) + '}\n')
        fh.write('end\n')


VIA_SNAP_YD = 20   # waypoints of different quests this close are one place (the guide's VIA_YARDS is 15)


def snap_vias(out):
    """Reached waypoints are remembered by their uiMap:x:y (Router.ViaKey) and shared by every quest through the same
    place, so one quest's "Enter the cave" also ticks off the others'. Reviews of different quests wrote the same
    entrance a few yards apart (or on the neighbouring zone's map): those would stay unreached and send the player
    back out to the entrance. Give every waypoint within VIA_SNAP_YD of an earlier one in another quest's list that
    one's place (map, x, y, world). Keeps each row's own text; never merges two points of one list."""
    rows = []   # (list id, row), each row once (a note's lists are shared by the quest ids it covers)
    seen = set()
    for qid in sorted(out):
        for kind in ('via', 'viaAccept', 'viaTurnin'):
            lst = out[qid].get(kind)
            if not lst or id(lst) in seen: continue
            seen.add(id(lst))
            rows += [(id(lst), r) for r in lst if r[4] >= 0]
    canon, moved = [], 0   # canon: (continent, wx, wy, place row, {list ids using it})
    for lid, r in rows:
        best = None
        for c in canon:
            d = ((c[1] - r[5]) ** 2 + (c[2] - r[6]) ** 2) ** .5
            if c[0] == r[4] and d <= VIA_SNAP_YD and lid not in c[4] and (best is None or d < best[0]): best = (d, c)
        if best is None:
            canon.append((r[4], r[5], r[6], r, {lid}))
            continue
        c = best[1]
        c[4].add(lid)
        if r[1:7] != c[3][1:7]:
            r[1:7] = c[3][1:7]
            moved += 1
    if moved: print(f'  {moved} quest waypoints snapped onto another quest\'s within {VIA_SNAP_YD} yd')
    return moved


def write_notes():
    """data/quest_notes.json -> Data/Notes.lua: N[questID] = {replaces = {objective names}, steps = {{text, uiMap, x, y,
    continent, worldX, worldY, workSeconds, haveItem, objName}, ...}}"""
    notes = load_notes()
    out = {}
    QDB = {}
    for fac in ('H', 'A'): QDB.update(load_questdb(fac))
    for key, n in notes.items():
        if key.startswith('_'): continue
        q = next((QDB[str(i)] for i in (note_ids_of(key, n, QDB)) if str(i) in QDB), None)
        steps = []
        for st in n.get('steps') or []:
            z, wx, wy = note_world(st)
            assert len(st['text'].split()) < 20, ('note step text must stay under 20 words', st['text'])
            ui = use_item(st['text'], q, st.get('useItem'))
            assert not st.get('useItem') or ui[1], ('useItem not in data/items.json', key, st['useItem'])
            row = [st['text'], st['uiMap'], st['x'], st['y'], z['continent'], round(wx), round(wy),
                   round(st.get('minutes', 1) * 60), st.get('haveItem') or 0, st.get('objName') or '',
                   st.get('target') or '', 0 if st.get('friendly') else 1,   # [11] NPC(s) to target, [12] hostile
                   *ui]   # [13], [14]: item the step uses (the verb click uses it), its name
            al = st.get('along')
            if al:
                # [15] done along the way: use the item `uses` times, `cooldown` s apart, anywhere in zone `awayFrom.uiMap`
                # at least `yards` from awayFrom (a town): {uses, cooldown, uiMap, continent, worldX, worldY, yards, place}.
                # The router does it while the route is out there anyway (the step's own x, y: the spot if not);
                # the window pins a line for it while the quest is in the log
                assert ui[0] and st.get('objName'), ('along steps need an item to use and an objName', key)
                az, ax, ay = note_world(al['awayFrom'])
                fx, fy = round(wx), round(wy)
                assert z['continent'] == az['continent'] and math.hypot(fx - ax, fy - ay) > al['yards'], \
                    ('along fallback spot must lie outside the town radius', key)
                row.append([al['uses'], al['cooldown'], al['awayFrom']['uiMap'], az['continent'], round(ax), round(ay),
                            al['yards'], al.get('place') or ''])
            # [16] pinned line: shown on top of the window while the quest is open and this step not done (its click
            # does the step's action: use its item, target its NPC(s); progress from objName). 'along' steps pin by
            # default (in their zone, greyed in town). {zone uiMap (0 = anywhere), awayContinent, awayX, awayY,
            # awayYards (0 = none: greyed "leave town first" within), nearContinent, nearX, nearY, nearYards (0 = none:
            # only shown within), text ('' = item + place, or the step text), place}
            pin = st.get('pin')
            if pin is None and al:
                pin = {'zone': al['awayFrom']['uiMap'], 'awayFrom': dict(al['awayFrom'], yards=al['yards']), 'place': al.get('place') or ''}
            if pin:
                def where(w):
                    if not w: return [0, 0, 0, 0]
                    wz, x, y = note_world(w)
                    assert wz['continent'] >= 0, ('pin point needs offline map bounds', key)
                    return [wz['continent'], round(x), round(y), w['yards']]
                if not al: row.append(0)   # [15] not done along the way
                row.append([pin.get('zone') or 0, *where(pin.get('awayFrom')), *where(pin.get('near')),
                            pin.get('text') or '', pin.get('place') or ''])
            steps.append(row)
        # 'via': waypoints walked to, in order, before the quest's objectives (cave entrances the arrow would miss):
        # {text, uiMap, x, y, continent, worldX, worldY[, icon]}; each is done once the player stands within a few yards of it
        # each waypoint is 'for' the objectives (default), the quest giver ('accept': viaAccept) or the turn-in
        # ('turnin': viaTurnin); viaLeash = yards from the path before reached waypoints reset (cave size, default 80)
        # viaOnly: the objective names / note step numbers the objective waypoints are for (none: all of them)
        vias, only = {'obj': [], 'accept': [], 'turnin': []}, set()
        for w in n.get('via') or []:
            z, wx, wy = note_world(w)
            assert len(w['text'].split()) <= 12, ('via text must stay at 12 words or fewer', w['text'])
            row = [w['text'], w['uiMap'], w['x'], w['y'], z['continent'], round(wx), round(wy)]
            if w.get('icon'):   # [8]: the arrow's marker for this go step (Nav/media/Markers), default Cave
                assert w['icon'] in ('Travel', 'Cave', 'Use', 'Talk', 'Kill', 'Loot', 'Gather'), ('unknown via icon', w['icon'])
                row.append(w['icon'])
            vias[w.get('for') or 'obj'].append(row)
            only |= set(w.get('only') or [])
        ids = note_ids_of(key, n, QDB)
        assert ids, ('note matches no quest', key)
        # escort: {objective names} the escort covers (true = every objective and step); escortPath: its turning
        # points {continent, worldX, worldY} in order (Router: nothing else is slotted in once it is accepted)
        esc, epath = n.get('escort'), []
        for w in n.get('escortPath') or []:
            z, wx, wy = note_world(w)
            if z['continent'] >= 0: epath.append([z['continent'], round(wx), round(wy)])
        for qid in ids:
            out[qid] = {'replaces': n.get('replaces') or [], 'steps': steps, 'turnin': n.get('turnin') or '',
                         'accept': n.get('accept') or ''}
            if vias['obj']: out[qid]['via'] = vias['obj']
            if vias['accept']: out[qid]['viaAccept'] = vias['accept']
            if vias['turnin']: out[qid]['viaTurnin'] = vias['turnin']
            if n.get('viaLeash'): out[qid]['viaLeash'] = int(n['viaLeash'])
            # orHave: {item: {classes, items}} - a needed item (bought) the player can do without: a class with the spell
            # for it (Strahnbrad Mystery's fire damage: mages, warlocks, shamans, hunters) or another item in the bags.
            # {[itemID] = {classMask, {itemID, ...}}} (Data.lua NQ.HaveFor)
            if n.get('orHave'):
                oh = {}
                for it, o in n['orHave'].items():
                    assert set(o) <= {'classes', 'items', 'why'} and all(c in qdb.CLASS_BITS for c in o.get('classes') or []), \
                        ('orHave: unknown key or class', key)
                    assert item_name(it) and all(item_name(x) for x in o.get('items') or []), ('orHave item not in data/items.json', key)
                    oh[int(it)] = [class_mask(o.get('classes')), [int(x) for x in o.get('items') or []]]
                out[qid]['orHave'] = oh
            # acceptLast: the giver offers the quest only once its objectives are done (Locked Away's cabinet opens with
            # its key in the bags): the router puts its accept after them, the guide keeps them due before the pickup
            # doneQuest: a step done once that quest is turned in (Mrs. Dalson's Diary read before the key hunt)
            dq = {k + 1: int(st['doneQuest']) for k, st in enumerate(n.get('steps') or []) if st.get('doneQuest')}
            if dq: out[qid]['doneQuest'] = dq
            # buff: a step done only while the player wears that aura [spellID, name] (Scarlet Subterfuge's Scarlet
            # Illusion from Myranda): never remembered as done, it is due again once the aura is gone
            bf = {k + 1: [int(st['buff'][0]), st['buff'][1]] for k, st in enumerate(n.get('steps') or []) if st.get('buff')}
            if bf: out[qid]['buff'] = bf
            if n.get('acceptLast'):
                assert n.get('steps'), ('acceptLast needs sub-steps that tell from the bags when they are done', key)
                out[qid]['acceptLast'] = True
            if n.get('run'):   # dungeon quests: what to do for it inside, shown on the run step after its name
                assert len(n['run'].split()) <= 12, ('run text must stay at 12 words or fewer', key)
                out[qid]['run'] = n['run']
            # timer: the quest's time limit in minutes (hand-read), kept in seconds (Router.TimeLimit)
            if n.get('timer'): out[qid]['timer'] = int(round(float(n['timer']) * 60))
            if only and vias['obj']:
                q2 = QDB.get(str(qid))
                vo = {}
                for r in sorted(only):   # sorted: the same build every time
                    if r.startswith('S'): vo['#' + r[1:]] = True   # note step k (Lua key "#k")
                    elif q2 and int(r[1:]) <= len(q2['objectives']):
                        vo[q2['objectives'][int(r[1:]) - 1].get('name') or ''] = True
                out[qid]['viaOnly'] = vo
            if esc:
                q2 = QDB.get(str(qid))
                if esc is True or not q2: out[qid]['escort'] = True
                else:
                    out[qid]['escort'] = [(q2['objectives'][i - 1].get('name') or '') for i in esc if i <= len(q2['objectives'])]
                if epath: out[qid]['escortPath'] = epath
            # afterRun: objective names done with an item looted inside the quest's dungeon (objUse names an inDungeon
            # item objective: Rot and Regret's Vial of Earth Song Water from Maraudon puts out Woodwyrd's tree) - the
            # router puts them after the run; runObjs: the in-dungeon objectives (all finished = the run is done)
            q2 = QDB.get(str(qid))
            if q2 and q2.get('dungeon') and n.get('objUse'):
                objs = q2['objectives']
                inside = {o['id'] for o in objs if o['kind'] == 'item' and o.get('inDungeon')}
                aft = [objs[int(i) - 1].get('name') or '' for i, it in sorted(n['objUse'].items())
                       if int(i) <= len(objs) and int(it) in inside and not objs[int(i) - 1].get('inDungeon')]
                if aft:
                    out[qid]['afterRun'] = aft
                    out[qid]['runObjs'] = [o.get('name') or '' for o in objs if o.get('inDungeon')]
    snap_vias(out)
    with open(os.path.join(OUT, 'Data', 'Notes.lua'), 'w', encoding='utf-8') as fh:
        fh.write('-- Generated by tools/build_nq.py from data/quest_notes.json (hand-written quest sub-steps)\n')
        fh.write('NoobQuestDataLoaders = NoobQuestDataLoaders or {}\nNoobQuestDataLoaders.Notes = function(N)\n')
        for qid, n in sorted(out.items()):
            fh.write(f'N[{qid}]=' + lua(n) + '\n')
        fh.write('end\n')
    return len(out)


WALK_SYM = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'


def sym3(n):
    assert 0 <= n < 64 ** 3, n
    return WALK_SYM[n >> 12] + WALK_SYM[(n >> 6) & 63] + WALK_SYM[n & 63]


def write_walks():
    """data/walk_costs.json.gz (tools/bake_walks.py) -> Data/Walks.lua: real walking yards between quest places for
    nq_src/Travel.lua. K.p = flat {continent, x, y, ...} (place id = position / 3), K.c[id] = 6-symbol records (target
    id, yards) sorted by target id, K.a[id] = its nearest baked hubs / fast-travel points (3 symbols each). Pairs the
    search could not walk are left out (the addon falls back for them)."""
    src = os.path.join(ROOT, 'data', 'walk_costs.json.gz')
    if not os.path.exists(src): return 0
    import gzip
    c = json.load(gzip.open(src, 'rt'))
    pts, K = c['points'], c.get('anchorK', 6)
    costs = {int(s): {t: y for t, y in rows if y >= 0} for s, rows in c['costs'].items()}
    def yd(a, b):
        y = costs.get(a, {}).get(b)
        return y if y is not None else costs.get(b, {}).get(a)
    anchors = set(c['anchors'])
    anch = {}
    for i, p in enumerate(pts):
        near = sorted((a for a in anchors if pts[a][0] == p[0] and (a == i or yd(i, a) is not None)),
                      key=lambda a: (pts[a][1] - p[1]) ** 2 + (pts[a][2] - p[2]) ** 2)[:K]
        if near: anch[i] = near
    n = 0
    with open(os.path.join(OUT, 'Data', 'Walks.lua'), 'w', encoding='utf-8') as fh:
        fh.write('-- Generated by tools/build_nq.py from data/walk_costs.json.gz (tools/bake_walks.py). Format: nq_src/Travel.lua\n')
        fh.write('NoobQuestDataLoaders = NoobQuestDataLoaders or {}\nNoobQuestDataLoaders.Walks = function(K)\n')
        fh.write('K.p={' + ','.join(f'{p[0]},{p[1]},{p[2]}' for p in pts) + '}\nlocal c,a={},{}\n')
        for s in sorted(costs):
            rows = sorted(costs[s].items())
            if rows:
                fh.write(f'c[{s + 1}]="' + ''.join(sym3(t + 1) + sym3(min(y, 64 ** 3 - 1)) for t, y in rows) + '"\n')
                n += len(rows)
        for i, near in sorted(anch.items()):
            fh.write(f'a[{i + 1}]="' + ''.join(sym3(x + 1) for x in near) + '"\n')
        fh.write('K.c,K.a=c,a\nend\n')
    return n


def write_zone_routes():
    """data/zones_<F>_<race>.json (questing mode "Zone by zone": the zone visits that reach 60 soonest, built by
    tools/build_zone_routes.py with the addon's own zone plan) -> Data/Zones_<F>_<race>.lua: {uiMap, level in,
    level out, quests, minutes, tier (1 within the rules, 2 any monster level, 3 elites too:
    Router.lua R.ZoneTierRules)} per visit"""
    n = 0
    for p in glob.glob(os.path.join(OUT, 'Data', 'Zones_*.lua')): os.remove(p)
    for path in sorted(glob.glob(os.path.join(ROOT, 'data', 'zones_*_*.json'))):
        if not re.match(r'zones_[HA]_[A-Za-z]+\.json$', os.path.basename(path)): continue
        Z = json.load(open(path))
        fac, race = Z['faction'], Z['race']
        rows = [[v['zone'], v['from'], v['to'], v['quests'], v['minutes'], v.get('tier', 1)] for v in Z['visits']]
        with open(os.path.join(OUT, 'Data', f'Zones_{fac}_{race}.lua'), 'w', encoding='utf-8') as fh:
            fh.write(f'-- Generated by tools/build_nq.py from {os.path.basename(path)} (tools/build_zone_routes.py: '
                     f'{len(rows)} zone visits, {Z["hours"]:.1f} h to {Z["level"]:.0f})\n')
            fh.write(f'NoobQuestDataLoaders = NoobQuestDataLoaders or {{}}\nNoobQuestDataLoaders["Zones_{fac}_{race}"] = function(Z)\n')
            for r in rows: fh.write('Z[#Z+1]=' + lua(r) + '\n')
            fh.write('end\n')
        n += 1
    return n


def write_routes():
    """data/route_<F>_<race>[_D].json (rows in the addon's NQ.Route format, built by tools/build_routes.py with the
    addon's own router) -> Data/Route_<F>_<race>[_D].lua"""
    n, db = 0, {}
    for path in sorted(glob.glob(os.path.join(ROOT, 'data', 'route_*_*.json'))):
        # only real routes: route_<H|A>_<race>.json and route_<H|A>_<race>_D.json (build_routes.py --suffix writes
        # experiments that would otherwise sort after the real file and replace it in the addon)
        if not re.match(r'route_[HA]_[A-Za-z]+(_D)?\.json$', os.path.basename(path)): continue
        R = json.load(open(path))
        if 'rows' not in R:   # an old-format file: leave it out of the addon rather than stop the whole build
            print(f'warning: {os.path.basename(path)} is in the old format - rebuild it with tools/build_routes.py'); continue
        fac, race = R['faction'], R['race'] + ('_D' if R.get('dungeons') else '')
        rows = R['rows']
        if fac not in db: db[fac] = load_questdb(fac)
        for r in rows:   # guides built before a name was written in the notes: the step gets it, found by old name and place
            if r[0] != 2 or len(r) < 15 or not r[14]: continue
            was = [o for o in (db[fac].get(str(r[1])) or {'objectives': []})['objectives'] if o.get('dataName') == r[14]]
            if was: r[14] = min(was, key=lambda o: min([abs(l['x'] - r[3]) + abs(l['y'] - r[4]) for l in o.get('locations') or []
                                                        if l.get('uiMap') == r[2]] or [999]))['name']
        # [23]: minutes from the start of the route to the end of the step (tools/build_routes.py 't'), for the
        # Full Route window's time left; [22] (item that starts the quest) is padded so [23] lands in place
        if len(R.get('t') or []) == len(rows):
            rows = [(r + [0] * (22 - len(r)))[:22] + [t] for r, t in zip(rows, R['t'])]
        with open(os.path.join(OUT, 'Data', f'Route_{fac}_{race}.lua'), 'w', encoding='utf-8') as fh:
            fh.write(f'-- Generated by tools/build_nq.py from {os.path.basename(path)} (tools/build_routes.py: nq_src/Simulate.lua, '
                     f'{R["hours"]:.1f} h to {R["level"]:.0f})\n')
            fh.write(f'NoobQuestDataLoaders = NoobQuestDataLoaders or {{}}\nNoobQuestDataLoaders["Route_{fac}_{race}"] = function(R)\n')
            for i in range(0, len(rows), 200):
                fh.write('R[#R+1]=' + lua(rows[i:i + 200]) + '\n')
            fh.write('end\n')
        n += 1
    return n


# ------------------------------------------------------------------ API audit
ALLOWED = {
    'UnitFactionGroup', 'UnitName', 'UnitLevel', 'UnitRace', 'UnitClass', 'UnitGUID', 'UnitXP', 'UnitXPMax',
    'C_Map.GetBestMapForUnit', 'C_Map.GetPlayerMapPosition', 'C_Map.GetMapInfo', 'C_Map.GetWorldPosFromMapPos', 'CreateVector2D', 'C_Reputation.GetFactionDataByID', 'C_UnitAuras.GetPlayerAuraBySpellID', 'C_UnitAuras.GetAuraDataByIndex', 'date', 'Settings.RegisterCanvasLayoutCategory', 'IsControlKeyDown', 'C_GossipInfo.GetActiveQuests', 'C_GossipInfo.GetAvailableQuests',
    'C_GossipInfo.SelectActiveQuest', 'C_GossipInfo.SelectAvailableQuest', 'GetNumActiveQuests', 'GetActiveTitle', 'SelectActiveQuest',
    'GetNumAvailableQuests', 'GetAvailableTitle', 'SelectAvailableQuest', 'GetQuestID', 'AcceptQuest', 'ConfirmAcceptQuest',
    'IsQuestCompletable', 'CompleteQuest', 'GetNumQuestChoices', 'GetQuestReward', 'C_GameRules.IsHardcoreActive', 'Settings.RegisterAddOnCategory', 'InterfaceOptions_AddCategory', 'IsSecureCmd',
    'C_TaxiMap.GetAllTaxiNodes', 'C_QuestLog.GetAllCompletedQuestIDs', 'C_QuestLog.IsQuestFlaggedCompleted',
    'C_QuestLog.GetNumQuestLogEntries', 'C_QuestLog.GetInfo', 'C_QuestLog.IsOnQuest', 'C_QuestLog.IsComplete',
    'C_QuestLog.GetQuestObjectives', 'C_QuestLog.GetQuestIDForLogIndex', 'C_Container.GetItemCooldown', 'C_Item.GetItemCount', 'C_Item.GetItemIconByID',
    'GetBindLocation', 'RaidNotice_AddMessage', 'RaidWarningFrame', 'ChatTypeInfo', 'GetTime', 'GetMoney', 'CreateFrame', 'C_Timer.After', 'C_Timer.NewTicker', 'canaccessvalue', 'issecretvalue',
    'InCombatLockdown', 'NoobQuestNav.API.Navigate', 'NoobQuestNav.API.Cancel', 'NoobQuestNav.API.PlanRoute',
    'NoobQuestNav.API.JourneyState', 'NoobQuestNav.API.Journey', 'NoobQuestNav.API.CurrentStop', 'NoobQuestNav.API.Ended',
    'pairs', 'ipairs', 'type', 'tostring', 'tonumber', 'select', 'next', 'print', 'format', 'pcall', 'error', 'assert', 'unpack',
    'string.format', 'string.byte', 'string.lower', 'string.find', 'string.sub', 'string.gsub', 'string.match', 'string.rep', 'string.len',
    'table.insert', 'table.remove', 'table.sort', 'table.concat', 'math.floor', 'math.ceil', 'math.max', 'math.min', 'math.sqrt',
    'math.abs', 'math.huge', 'coroutine.create', 'coroutine.resume', 'coroutine.status', 'coroutine.yield', 'time', 'date', 'wipe',
    'setmetatable', 'rawget', 'tinsert', 'tremove', 'coroutine.running', 'debugprofilestop',
    'C_QuestLog.GetTitleForQuestID', 'ChatEdit_InsertLink', 'IsModifiedClick',
    'hooksecurefunc', 'HideUIPanel', 'TooltipDataProcessor.AddTooltipPostCall', 'GetCursorPosition',
    'EUI_Bags.RegisterItemOverlayIcon',   # EllesmereUIBags' public overlay painter API (bag glow)
}
METHODS = {'lower', 'upper', 'HookScript', 'sub', 'match', 'gmatch', 'SetOwner', 'RegisterForClicks', 'SetAttribute', 'SetMaxLines', 'GetStringWidth', 'SetColorTexture', 'RegisterEvent', 'UnregisterEvent', 'SetScript', 'SetSize', 'SetPoint', 'SetMovable', 'EnableMouse', 'RegisterForDrag',
           'StartMoving', 'StopMovingOrSizing', 'CreateFontString', 'SetText', 'Show', 'Hide', 'SetBackdrop', 'SetBackdropColor',
           'SetBackdropBorderColor', 'SetJustifyH', 'SetJustifyV', 'SetWidth', 'SetHeight', 'SetValue', 'SetMinMaxValues',
           'SetValueStep', 'SetObeyStepOnDrag', 'GetValue', 'SetChecked', 'GetChecked', 'ClearAllPoints', 'SetClampedToScreen',
           'SetFrameStrata', 'SetToplevel', 'Raise', 'IsShown', 'SetAllPoints', 'SetTextColor', 'GetXY', 'SetUserPlaced', 'SetWordWrap', 'SetNonSpaceWrap',
           'CreateTexture', 'SetColorTexture', 'gsub', 'find', 'Cancel', 'SetScrollChild', 'SetScrollChild', 'SetFontObject', 'SetEnabled', 'SetAlpha', 'GetPoint', 'SetScale',
           'GetName', 'AddLine', 'NumLines', 'IsForbidden', 'SetHyperlinksEnabled',
           'GetAlpha', 'GetFont', 'SetFont', 'GetFontString', 'GetWidth', 'GetHeight', 'GetText', 'GetParent', 'GetStringHeight',
           'SetOrientation', 'SetThumbTexture', 'EnumerateActive', 'EnableMouseWheel', 'SetVerticalScroll', 'Click', 'Set', 'GetItem',
           'SetContentHeight', 'SetShown', 'GetEffectiveScale', 'GetLeft',
           'CreateAnimationGroup', 'CreateAnimation', 'SetFromAlpha', 'SetToAlpha', 'SetDuration', 'SetLooping', 'Play', 'Stop',
           'SetBlendMode', 'SetTexture', 'SetTexCoord', 'SetVertexColor', 'IsVisible', 'GetBagID', 'GetID',
           'SetItemByID', 'SetDesaturated', 'SetCooldown', 'Clear', 'ClearFocus', 'HasFocus', 'SetAutoFocus', 'SetMaxLetters', 'SetTextInsets'}   # EditBox (Full Route search)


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
        if name in ALLOWED or name in local_fns or root in ('NQ', 'self', 'W', 'Q', 'S', 'R', 'ns') or root in lv: continue
        bad.add(name)
    for m in re.finditer(r'(\w+)\s*:\s*(\w+)\s*\(', code):
        if m.group(2) not in METHODS and m.group(1) not in ('NQ', 'self'): bad.add(m.group(1) + ':' + m.group(2))
    return bad


def main():
    if os.path.isdir(OUT):
        for sub in ('Data',):
            shutil.rmtree(os.path.join(OUT, sub), ignore_errors=True)
    os.makedirs(os.path.join(OUT, 'Data'), exist_ok=True)
    # embedded navigation (vendored ShortestPathForever; SavedVariables and media paths already renamed)
    # (rebranded NoobQuestNav by tools/vendor_spf.py; its art is ours, from tools/make_media.py). The upstream TOC and
    # docs stay out of the build, and a stale Nav/ from an older build is replaced whole.
    shutil.rmtree(os.path.join(OUT, 'Nav'), ignore_errors=True)
    shutil.copytree(os.path.join(VENDOR, 'Nav'), os.path.join(OUT, 'Nav'),
                    ignore=lambda d, names: [n for n in names if n.endswith(('.toc', '.md')) or n == 'bundle.json'])
    for f in ('Bindings.xml', 'LICENSE'): shutil.copy(os.path.join(VENDOR, f), os.path.join(OUT, f))
    # ForeverCore finds an embedded copy's art at <addon>\Libs\ForeverCore\media (numbered stop rings, diamond, icon)
    # and the report window's icon at <addon>\media\Icon, both from the addon folder, not from Nav\.
    shutil.rmtree(os.path.join(OUT, 'Libs'), ignore_errors=True)
    shutil.copytree(os.path.join(VENDOR, 'Nav', 'Libs', 'ForeverCore', 'media'), os.path.join(OUT, 'Libs', 'ForeverCore', 'media'))
    os.makedirs(os.path.join(OUT, 'media'), exist_ok=True)
    shutil.copy(os.path.join(VENDOR, 'Nav', 'media', 'Icon.tga'), os.path.join(OUT, 'media', 'Icon.tga'))
    for f in glob.glob(os.path.join(SRC, 'media', '*.tga')):   # our window art (tools/make_media.py)
        shutil.copy(f, os.path.join(OUT, 'media', os.path.basename(f)))
    write_world()
    counts = {f: write_quests(f) for f in ('H', 'A')}
    nroutes = write_routes()
    nzones = write_zone_routes()
    write_notes()
    write_icons()
    nwalks = write_walks()
    srcs = sorted(glob.glob(os.path.join(SRC, '*.lua')))
    for f in srcs: shutil.copy(f, os.path.join(OUT, os.path.basename(f)))
    # build stamp: a fingerprint of the code and data the game loads. A saved live route (Guide.lua G.SaveLive) is only
    # reused by the same build, so a local rebuild between releases (same VERSION) does not bring back a stale plan
    h = hashlib.sha1()
    for f in sorted(glob.glob(os.path.join(OUT, '*.lua')) + glob.glob(os.path.join(OUT, 'Data', '*.lua'))):
        h.update(os.path.relpath(f, OUT).replace(os.sep, '/').encode()); h.update(open(f, 'rb').read())
    build = h.hexdigest()[:12]
    # TOC: navigation files first (same order as the old addon), then data, then NoobQuest
    old_toc = open(os.path.join(VENDOR, 'nav_toc.txt'), encoding='utf-8-sig').read()
    nav = [l for l in old_toc.splitlines() if l.startswith('Nav\\')]
    meta = [l for l in old_toc.splitlines() if l.startswith('## X-NoobQuestNav') or l.startswith('## OptionalDeps')]
    order = ['Data.lua', 'Core.lua', 'Travel.lua', 'Router.lua', 'Guide.lua', 'Automation.lua', 'UI.lua']
    toc = ['## Interface: 16001', '## Title: NoobQuest', '## Notes: Safety-first leveling router for WoW Forever: picks, orders and re-routes quests for you. /noobquest or /nq',
           '## Author: personal (navigation: ShortestPathForever by cjber, GPL-3.0-or-later)', f'## Version: {VERSION}', f'## X-Build: {build}',
           '## X-License: GPL-3.0-or-later', '## SavedVariables: NoobQuestDB, NoobQuestNavDB', '## SavedVariablesPerCharacter: NoobQuestCharDB, NoobQuestNavCharDB',
           *meta, *nav, 'Data\\World.lua', 'Data\\Quests_H.lua', 'Data\\Quests_A.lua', 'Data\\Notes.lua', 'Data\\ObjIcons.lua',
           *(['Data\\Walks.lua'] if nwalks else []),
           *['Data\\' + os.path.basename(p) for p in sorted(glob.glob(os.path.join(OUT, 'Data', 'Route_*.lua')))],
           *['Data\\' + os.path.basename(p) for p in sorted(glob.glob(os.path.join(OUT, 'Data', 'Zones_*.lua')))],
           *[o for o in order if os.path.exists(os.path.join(SRC, o))]]
    open(os.path.join(OUT, 'NoobQuest.toc'), 'w', encoding='utf-8').write('\n'.join(toc) + '\n')
    open(os.path.join(OUT, 'NOTICE.md'), 'w', encoding='utf-8').write(
        '# NoobQuest\n\nEmbeds ShortestPathForever by cjber (https://github.com/cjber/shortest-path-forever), GPL-3.0-or-later, in Nav/ '
        'as NoobQuest Navigation (globals, frames, slash commands and SavedVariables renamed to NoobQuestNav*, its own art). Quest data derived from QuestieDB (GPL-3.0). '
        'The combined addon is distributed under GPL-3.0-or-later (see LICENSE).\n')
    bad = {}
    for f in srcs:
        if os.path.basename(f) not in order: continue   # only what the game loads (not Simulate.lua: offline tools)
        b = audit(f)
        if b: bad[os.path.basename(f)] = sorted(b)
    print(f'NoobQuest {VERSION}: quests H={counts["H"]} A={counts["A"]}, routes={nroutes}, zone routes={nzones}, baked walks={nwalks}, sources={len(srcs)}')
    if bad:
        print('API AUDIT FAILED:', bad); sys.exit(1)
    print('API audit OK')


if __name__ == '__main__':
    main()
