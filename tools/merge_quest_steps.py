"""notes/quest_steps/*.txt (compact hand-written steps from Wowhead comments) -> data/quest_notes.json.

Format, one quest per block:
  Q <ids comma-sep> [| source text]
  S [@<zone name or uiMap>] <x>,<y> [minutes] | <text, <= 12 words> [| t=<target;target>] [| item=<id>] [| obj=<objective name>] [| f]
  T <turn-in reminder>        (optional)
  D                           (optional: completing it means dying)
  X <ids> | <why it cannot be solved>   (unsolved; collected into notes/unsolved_quests.md)
  G <ids> | <dungeon name or id> [| <class>]   (dungeon quest; class: for quests whose data lacks it: -> data/dungeon_tags.json, read by build_questdb.tag_dungeon;
                                         "Include dungeon quests" then batches it into that dungeon's run)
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
            d = parts[1]
            did = int(d) if d.isdigit() else DUN_BY_NAME[d.lower()]
            assert str(did) in DUN, (where, 'unknown dungeon', d)
            cls = parts[2] if len(parts) > 2 else None
            for i in parts[0].split(','):
                assert int(i) in DB, (where, 'quest not in questdb', i)
                tags[int(i)] = {'dungeon': did, **({'class': cls} if cls else {})}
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
    json.dump(out, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    with open(os.path.join(ROOT, 'notes', 'unsolved_quests.md'), 'w', encoding='utf-8') as fh:
        fh.write('# Quests still without steps\n\nFrom notes/quest_steps (Wowhead comments + web lookups). Generated by tools/merge_quest_steps.py.\n\n')
        fh.write('"Dungeon mode" = tagged in notes/quest_steps/dungeons.txt: routed as part of that dungeon\'s run when '
                 '"Include dungeon quests" is on.\n\n')
        fh.write('| Quest | Name | Why | Dungeon mode |\n|---|---|---|---|\n')
        for i, why in sorted(set(allun), key=lambda t: (t[1], t[0])):
            if i in done: continue
            dn = DUN[str(alltags[i]['dungeon'])] if i in alltags else ''
            fh.write(f"| [{i}](https://www.wowhead.com/forever/quest={i}) | {(DB.get(i) or {}).get('name', '?')} | {why} | {dn} |\n")
    un = set(i for i, _ in allun) - done
    print(f'{len(done)} quests with steps, {len(un)} unsolved, {len(un & set(alltags))} of them dungeon-tagged')


if __name__ == '__main__':
    main()
