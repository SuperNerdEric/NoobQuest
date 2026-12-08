"""notes/quest_steps/*.txt (compact hand-written steps from Wowhead comments) -> data/quest_notes.json.

Format, one quest per block:
  Q <ids comma-sep> [| source text]
  S [@<zone name or uiMap>] <x>,<y> [minutes] | <text, <= 12 words> [| t=<target;target>] [| item=<id>] [| obj=<objective name>] [| f]
  T <turn-in reminder>        (optional)
  D                           (optional: completing it means dying)
  X <ids> | <why it cannot be solved>   (unsolved; collected into notes/unsolved_quests.md)
  G <ids> | <dungeon name or id>[, <another>...] [| <class>]   (dungeon quest; class: for quests whose data lacks it: -> data/dungeon_tags.json, read by build_questdb.tag_dungeon;
                                         "Allow dungeon quests" then batches it into that dungeon's run)
Default map = the quest's start (else end) map. 'replaces' = every item/kill/object objective the data cannot place.
"""
import json, os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZG = json.load(open(os.path.join(ROOT, 'data', 'zonegraph.json')))['zones']
ZN = {v['name'].lower(): int(k) for k, v in ZG.items()}
ZN.update({'shen\'dralas': 2652, 'stranglethorn': 1434, 'barrens': 1413, 'hinterlands': 1425})
DUN = {k: v['name'] for k, v in json.load(open(os.path.join(ROOT, 'data', 'dungeons.json'))).items()}
DUN_BY_NAME = {v.lower(): int(k) for k, v in DUN.items()}
DB = {}
for f in 'HA':
    for k, v in json.load(open(os.path.join(ROOT, 'data', f'questdb_{f}.json'))).items(): DB.setdefault(int(k), v)


def defmap(q):
    for g in (q.get('start') or []) + (q.get('end') or []):
        for s in g.get('spawns') or []:
            if s.get('uiMap'): return s['uiMap']
    for o in q.get('objectives') or []:
        for l in o.get('locations') or []:
            if l.get('uiMap'): return l['uiMap']
    return None


def parse(path):
    notes, unsolved, tags, cur = {}, [], {}, None
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.rstrip()
        if not line.strip() or line.lstrip().startswith('#'): continue
        tag, rest = line[0], line[1:].strip()
        where = f'{os.path.basename(path)}:{n}'
        if tag == 'Q':
            parts = [p.strip() for p in rest.split('|')]
            ids = [int(x) for x in parts[0].split(',')]
            cur = {'ids': ids, 'source': parts[1] if len(parts) > 1 else 'Wowhead Forever comments', 'steps': [], 'where': where}
            notes[','.join(map(str, ids))] = cur
        elif tag == 'X':
            parts = [p.strip() for p in rest.split('|')]
            for i in parts[0].split(','): unsolved.append((int(i), parts[1] if len(parts) > 1 else ''))
            cur = None
        elif tag == 'G':
            parts = [p.strip() for p in rest.split('|')]
            # several dungeons (comma-separated): its objectives drop in any of them, and it joins whichever of their
            # runs the plan already has (nq_src/Router.lua R.Riders); one run is never planned just for it
            dids = []
            for d in (x.strip() for x in parts[1].split(',')):
                did = int(d) if d.isdigit() else DUN_BY_NAME[d.lower()]
                assert str(did) in DUN, (where, 'unknown dungeon', d)
                dids.append(did)
            cls = parts[2] if len(parts) > 2 else None
            for i in parts[0].split(','):
                assert int(i) in DB, (where, 'quest not in questdb', i)
                tags[int(i)] = {'dungeon': dids[0], **({'dungeons': dids} if len(dids) > 1 else {}),
                                **({'class': cls} if cls else {})}
            cur = None
        elif tag == 'T': cur['turnin'] = rest
        elif tag == 'D': cur['diesOnPurpose'] = True
        elif tag == 'S':
            parts = [p.strip() for p in rest.split('|')]
            head = parts[0].split()
            umap = None
            if head[0].startswith('@'):
                # zone names may contain spaces: take tokens until the x,y token
                k = 0; name = []
                while not re.match(r'^-?[\d.]+,-?[\d.]+$', head[k]): name.append(head[k].lstrip('@')); k += 1
                nm = ' '.join(name)
                umap = int(nm) if nm.isdigit() else ZN[nm.lower()]
                head = head[k:]
            x, y = (float(v) for v in head[0].split(','))
            st = {'text': parts[1], 'uiMap': umap, 'x': x, 'y': y, 'minutes': float(head[1]) if len(head) > 1 else 1}
            for p in parts[2:]:
                if p.startswith('t='): st['target'] = p[2:]
                elif p.startswith('item='): st['haveItem'] = int(p[5:])
                elif p.startswith('obj='): st['objName'] = p[4:]
                elif p == 'f': st['friendly'] = True
            assert len(st['text'].split()) <= 14, (where, 'step text too long', st['text'])
            cur['steps'].append(st)
        else: raise ValueError(where + ' bad line: ' + line)
    return notes, unsolved, tags


# ---- the hand review of every quest against its Wowhead Forever page: notes/wowhead_review/r###.txt (format in
# notes/wowhead_review/README.md). Each block amends the quest's note entry (or makes one): S lines replace its steps,
# V its waypoints, H/U per data objective (by number, 1-based in the quest's objective list), A/T the accept / turn-in
# text, E marks an escort (P its path), D dies on purpose.
def _xy(head, where):
    """['@Zone', 'Name', '12.3,45.6', ...] -> (uiMap or None, x, y, rest tokens)"""
    umap, k = None, 0
    if head and head[0].startswith('@'):
        name = []
        while k < len(head) and not re.match(r'^-?[\d.]+,-?[\d.]+$', head[k]): name.append(head[k].lstrip('@')); k += 1
        nm = ' '.join(name)
        umap = int(nm) if nm.isdigit() else ZN.get(nm.lower())
        if umap is None:
            nm2 = re.sub(r'^the ', '', nm.lower())
            umap = next((v for n, v in ZN.items() if re.sub(r'^the ', '', n) == nm2), None)
        assert umap is not None, (where, 'unknown zone', nm)
    m = re.match(r'^(-?[\d.]+),(-?[\d.]+)$', head[k]) if k < len(head) else None
    assert m, (where, 'no x,y', head)
    return umap, float(m.group(1)), float(m.group(2)), head[k + 1:]


def _objref(ref, q, where):
    """'#2' or an objective name -> 1-based objective number"""
    ref = ref.strip()
    if ref.startswith('#'):
        i = int(ref[1:].split()[0])
        assert 1 <= i <= len(q['objectives']), (where, 'no objective', ref)
        return i
    for i, o in enumerate(q['objectives'], 1):
        if (o.get('name') or o.get('text') or '').lower() == ref.lower(): return i
    raise AssertionError((where, 'no objective named', ref))


def parse_review(path):
    blocks, cur = [], None
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.rstrip()
        if not line.strip() or line.lstrip().startswith('#'): continue
        tag, rest = line[0], line[1:].strip()
        where = f'{os.path.basename(path)}:{n}'
        try:
            if tag == 'Q':
                parts = [p.strip() for p in rest.split('|', 1)]
                cur = {'ids': [int(x) for x in parts[0].replace(' ', '').split(',')],
                       'source': parts[1] if len(parts) > 1 else 'Wowhead Forever comments', 'where': where}
                blocks.append(cur)
                continue
            assert cur, (where, 'line before any Q')
            q = next((DB[i] for i in cur['ids'] if i in DB), None)
            assert q, (where, 'quest not in questdb', cur['ids'])
            parts = [p.strip() for p in rest.split('|')]
            if tag == 'S':
                umap, x, y, more = _xy(parts[0].split(), where)
                st = {'text': parts[1], 'uiMap': umap, 'x': x, 'y': y, 'minutes': float(more[0]) if more else 1}
                for p in parts[2:]:
                    if p.startswith('t='): st['target'] = p[2:]
                    elif p.startswith('item='): st['haveItem'] = int(p[5:])
                    elif p.startswith('obj='):
                        o = p[4:]
                        st['objName'] = q['objectives'][_objref(o, q, where) - 1].get('name') or o if o.startswith('#') else o
                    elif p.startswith('use='): st['useItem'] = int(p[4:])
                    elif p.startswith('rep='):   # the data objective(s) this step stands in for, when obj= is the client's wording
                        st.setdefault('_rep', []).extend(q['objectives'][_objref(r, q, where) - 1].get('name') or '' for r in p[4:].split(';') if r.strip())
                    elif p == 'f': st['friendly'] = True
                    elif p: raise AssertionError((where, 'unknown S field', p))
                assert len(st['text'].split()) <= 14, (where, 'step text too long', st['text'])
                cur.setdefault('steps', []).append(st)
            elif tag == 'V':
                umap, x, y, _ = _xy(parts[0].split(), where)
                w = {'text': parts[1], 'uiMap': umap, 'x': x, 'y': y}
                kinds, only = [], []
                for p in parts[2:]:
                    if p.startswith('for='):
                        # several at once ('accept;turnin', 'accept;#2'): one waypoint per list. 'obj' = every objective;
                        # '#2' data objective 2, 'S1' the quest's first note step = only those objectives
                        for r in p[4:].split(';'):
                            r = r.strip()
                            if r.lower() in ('obj', 'accept', 'turnin'): kinds.append(r.lower())
                            elif re.match(r'^[Ss]\d+$', r): only.append('S' + r[1:])
                            elif r: only.append('#' + str(_objref(r, q, where)))
                    elif p: raise AssertionError((where, 'unknown V field', p))
                assert len(w['text'].split()) <= 8, (where, 'go text too long', w['text'])
                if only and 'obj' not in kinds: kinds.append('obj')
                for k in kinds or ['obj']:
                    w2 = dict(w)
                    if k != 'obj': w2['for'] = k
                    elif only: w2['only'] = only
                    cur.setdefault('via', []).append(w2)
            elif tag == 'R': cur['viaLeash'] = int(float(rest.split()[0]))
            elif tag == 'H':
                cur.setdefault('hints', {})[str(_objref(parts[0], q, where))] = parts[1]
            elif tag == 'U':
                cur.setdefault('objUse', {})[str(_objref(parts[0], q, where))] = int(parts[1].split()[0])
            elif tag == 'I':   # added to the dungeon run step after the quest's name (what to do for it inside)
                assert len(rest.split()) <= 12, (where, 'run text too long', rest)
                cur['run'] = rest
            elif tag == 'A': cur['accept'] = rest
            elif tag == 'T': cur['turnin'] = rest
            elif tag == 'E':
                cur['escort'] = True
                if parts[0].lower() == 'no': cur['escort'] = False
                elif len(parts) > 1 and parts[1]:
                    cur['escort'] = [_objref(r, q, where) for r in parts[1].split(';') if r.strip()]
            elif tag == 'P':
                umap, x, y, _ = _xy(parts[0].split(), where)
                cur.setdefault('escortPath', []).append({'uiMap': umap, 'x': x, 'y': y})
            elif tag == 'D': cur['diesOnPurpose'] = True
            else: raise AssertionError((where, 'bad line', line))
        except (AssertionError, ValueError, IndexError) as e:
            REVIEW_ERRORS.append(f'{where}: {e}: {line}')
    return blocks


REVIEW_ERRORS = []


def drop_unshared_hints(out, own, quiet=False):
    """A note covering several quests (key "a,b") picks up the accept / turn-in / objective hint of a note covering
    some of them (apply_reviews copies theirs; data/quest_notes.json is the base, so it stays): a where-is-the-NPC
    hint written for one quest's NPC then goes to another quest's different NPC (5931,5932: Mathrengyl's "second
    floor of the tree" on Turak in Thunder Bluff). Drop those, unless a review block for exactly these quests wrote
    it (1486,1487: Nalpak and Ebru stand together)."""
    for key, e in out.items():
        if key.startswith('_') or ',' not in key or e.get('match'): continue
        ids = [int(x) for x in key.split(',') if int(x) in DB]
        mine = own.get(key, set())
        for f, src in (('accept', 'start'), ('turnin', 'end')):
            if e.get(f) and f not in mine and len({tuple(sorted(x['id'] for x in DB[i][src])) for i in ids}) > 1:
                print(f'  {key}: {f} hint "{e.pop(f)}" dropped (the quests have different NPCs there)')
        for o in list(e.get('hints') or {}):
            if 'hint' + o not in mine and len({(DB[i]['objectives'][int(o) - 1].get('name') if int(o) <= len(DB[i]['objectives']) else None) for i in ids}) > 1:
                h = e['hints'].pop(o)
                if not quiet: print(f'  {key}: objective {o} hint "{h}" dropped (different objectives)')


def apply_reviews(out):
    files = sorted(glob.glob(os.path.join(ROOT, 'notes', 'wowhead_review', 'r[0-9]*.txt')))
    keyof = {}
    for key, n in out.items():
        if key.startswith('_') or n.get('match'): continue
        for i in key.split(','): keyof[int(i)] = key
    count = 0
    own = {}   # key -> the hint fields a review block covering exactly that key's quests set
    for f in files:
        for b in parse_review(f):
            ids = b['ids']
            q = next((DB[i] for i in ids if i in DB), None)
            if not q: continue
            dm = defmap(q)
            for st in (b.get('steps') or []) + (b.get('via') or []) + (b.get('escortPath') or []):
                if st['uiMap'] is None:
                    if not dm: REVIEW_ERRORS.append(f"{b['where']}: no default map; give @zone"); continue
                    st['uiMap'] = dm
            olds = {keyof[i] for i in ids if i in keyof}
            key = next((k for k in olds if set(int(x) for x in k.split(',')) == set(ids)), None)
            if key is None:
                key = ','.join(map(str, ids))
                e = {}
                for k in sorted(olds): e.update(json.loads(json.dumps(out[k])))   # covers more quests: copy theirs
                drop_unshared_hints({key: e}, {}, quiet=True)   # ...but not hints about another quest's NPC
                e.setdefault('replaces', []); e.setdefault('steps', [])
                out[key] = e
                for i in ids: keyof[i] = key
            e = out[key]
            e['source'] = (e.get('source', '') + '; ' if e.get('source') and 'Wowhead review' not in e.get('source', '') else '') \
                + 'Wowhead review: ' + b['source'] if 'Wowhead review' not in e.get('source', '') else e['source']
            if 'steps' in b:
                e['steps'] = b['steps']
                rep = {o['name'] for i in ids if i in DB for o in DB[i]['objectives']
                       if o['kind'] in ('item', 'kill', 'killcredit', 'object') and not o.get('locations') and o.get('name')}
                rep |= {st['objName'] for st in b['steps'] if st.get('objName')}
                rep |= {r for st in b['steps'] for r in st.pop('_rep', []) if r}
                e['replaces'] = sorted(rep)
            for k in ('via', 'viaLeash', 'hints', 'objUse', 'accept', 'turnin', 'escort', 'escortPath', 'diesOnPurpose', 'run'):
                if k in b: e[k] = b[k]
            own.setdefault(key, set()).update(k for k in ('accept', 'turnin') if k in b)
            own[key].update('hint' + o for o in b.get('hints') or {})
            count += 1
    drop_unshared_hints(out, own)
    if REVIEW_ERRORS:
        print(f'{len(REVIEW_ERRORS)} review lines skipped:')
        for x in REVIEW_ERRORS: print('  ' + x)
    return count


def main():
    allnotes, allun, alltags = {}, [], {}
    for p in sorted(glob.glob(os.path.join(ROOT, 'notes', 'quest_steps', '*.txt'))):
        n, u, g = parse(p); allnotes.update(n); allun += u; alltags.update(g)
    with open(os.path.join(ROOT, 'data', 'dungeon_tags.json'), 'w', encoding='utf-8') as fh:
        json.dump({str(k): v for k, v in sorted(alltags.items())}, fh, indent=1)
    path = os.path.join(ROOT, 'data', 'quest_notes.json')
    out = json.load(open(path, encoding='utf-8'))
    done = set()
    for key, n in allnotes.items():
        q = next((DB[i] for i in n['ids'] if i in DB), None)
        dm = defmap(q) if q else None
        for st in n['steps']:
            if st['uiMap'] is None:
                assert dm, (n['where'], 'no default map; give @zone')
                st['uiMap'] = dm
        rep = sorted({o['name'] for i in n['ids'] if i in DB for o in DB[i]['objectives']
                      if o['kind'] in ('item', 'kill', 'killcredit', 'object') and not o.get('locations') and o.get('name')})
        e = {'source': n['source'], 'replaces': rep, 'steps': n['steps']}
        if n.get('turnin'): e['turnin'] = n['turnin']
        if n.get('diesOnPurpose'): e['diesOnPurpose'] = True
        assert n['steps'], (n['where'], 'no steps')
        out[key] = e; done.update(n['ids'])
    nrev = apply_reviews(out)
    json.dump(out, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(f'{nrev} quest entries from the Wowhead review (notes/wowhead_review/r*.txt)')
    with open(os.path.join(ROOT, 'notes', 'unsolved_quests.md'), 'w', encoding='utf-8') as fh:
        fh.write('# Quests still without steps\n\nFrom notes/quest_steps (Wowhead comments + web lookups). Generated by tools/merge_quest_steps.py.\n\n')
        fh.write('"Dungeon mode" = tagged in notes/quest_steps/dungeons.txt: routed as part of that dungeon\'s run when '
                 '"Allow dungeon quests" is on.\n\n')
        fh.write('| Quest | Name | Why | Dungeon mode |\n|---|---|---|---|\n')
        for i, why in sorted(set(allun), key=lambda t: (t[1], t[0])):
            if i in done: continue
            dn = DUN[str(alltags[i]['dungeon'])] if i in alltags else ''
            fh.write(f"| [{i}](https://www.wowhead.com/forever/quest={i}) | {(DB.get(i) or {}).get('name', '?')} | {why} | {dn} |\n")
    un = set(i for i, _ in allun) - done
    print(f'{len(done)} quests with steps, {len(un)} unsolved, {len(un & set(alltags))} of them dungeon-tagged')


if __name__ == '__main__':
    main()
