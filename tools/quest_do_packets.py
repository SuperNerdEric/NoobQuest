"""Reading packets for the hand-written "what to do" text of every objective step that only says "Do"
(notes/quest_do/README.md).

One packet per batch: for each quest with such a step, what the step shows now and what our data holds for the objective
(number, name, monsters / NPCs the click targets, objects, hint), followed by the quest's Wowhead Forever page
(wowhead/quests/<id>.txt) unchanged. Nothing is suggested or pre-filled: the reader reads the page and writes the text.
Lines over 1500 characters are split at spaces so the Read tool shows them whole.

  python tools/quest_do_packets.py [--budget 300000] [--max-quests 45] [--start 100]
      -> scratch/do/p###.txt (numbered from --start) + batches.json
  python tools/quest_do_packets.py --names   -> data/quest_do_names.json: the objective name every text was written for
      (new texts only; the build leaves a text out when its objective has another name after a data refresh)
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_nq as B

OUT = os.path.join(B.ROOT, 'scratch', 'do')


def arg(name, default):
    return int(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def steps():
    """{quest id: {'q': quest, 'fac': 'A' / 'H' / 'AH', 'objs': [(number, objective, point)]}}: the objective points
    G.Describe words with "Do" (not bought, not replaced by a hand-written step, not done with an item, no text yet)"""
    out = {}
    for fac in 'AH':
        db = B.load_questdb(fac)
        for qid, r in B.quest_rows(fac):
            q, n = db[str(qid)], B.NOTES.get(qid) or {}
            rep, points = {x.lower() for x in n.get('replaces') or []}, {}
            for p in r[14]: points.setdefault(p[11], p + [''] * (19 - len(p)))
            did = q.get('dungeon') if str(q.get('dungeon')) in B.DUNGEONS else None
            objs = []
            for i, o in enumerate(q['objectives'], 1):
                p = points.get(o.get('name') or '')
                if not p or (did and o.get('inDungeon')) or not o.get('locations') or o.get('buy'): continue
                if (o.get('name') or '').lower() in rep or p[15] or p[18] or B.do_text(qid, i, o.get('name')) is not None: continue
                objs.append((i, o, p))
            if objs:
                e = out.setdefault(qid, {'q': q, 'fac': '', 'objs': objs})
                e['fac'] += fac
    return out


def names(lst):
    return ', '.join(dict.fromkeys(str(x.get('name')) for x in lst or []))


def packet_entry(qid, e):
    L = [f'######## QUEST {qid}: {e["q"]["name"]} ({"Alliance and Horde" if len(e["fac"]) > 1 else {"A": "Alliance", "H": "Horde"}[e["fac"]]})',
         'Steps that say "Do" now (number: what the line shows after the quest name):']
    for i, o, p in e['objs']:
        L.append(f'  {i}: "{o.get("name") or "(no name: the whole quest text)"}" x{o.get("count") or 1} [{o["kind"]}]'
                 + (f' | hint shown after it: "{p[17]}"' if p[17] else ''))
        if p[12]: L.append(f'     the click targets: {p[12].replace(";", ", ")} ({"enemy" if p[13] else "friendly"})')
        if o.get('mobs'): L.append(f'     monsters in our data: {names(o["mobs"])}')
        if o.get('objects'): L.append(f'     objects in our data: {names(o["objects"])}')
        l = o['locations'][0]
        L.append(f'     the arrow leads to: {l.get("zone")} {l["x"]}, {l["y"]}')
    n = B.NOTES.get(qid) or {}
    for k, st in enumerate(n.get('steps') or [], 1): L.append(f'  (hand-written step {k}, already worded: "{st["text"]}")')
    L.append('-------- PAGE')
    for line in open(os.path.join(B.ROOT, 'wowhead', 'quests', f'{qid}.txt'), encoding='utf-8').read().split('\n'):
        while len(line) > 1500:
            cut = line.rfind(' ', 1, 1500)
            if cut < 1: cut = 1500
            L.append(line[:cut]); line = line[cut:]
        L.append(line)
    return '\n'.join(L) + '\n\n'


def record_names():
    path = os.path.join(B.ROOT, 'data', 'quest_do_names.json')
    names = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
    dbs, added = [B.load_questdb(f) for f in 'AH'], 0
    for qid, texts in sorted(B.load_do().items()):
        objs = next((db[str(qid)]['objectives'] for db in dbs if str(qid) in db), None) or []
        for i in texts:
            if int(i) > len(objs): print(f'quest {qid} step {i}: no such objective'); continue
            e = names.setdefault(str(qid), {})
            if i not in e: e[i] = objs[int(i) - 1].get('name') or ''; added += 1
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('{\n' + ',\n'.join(f'"{q}": {json.dumps(names[q], ensure_ascii=False)}' for q in sorted(names, key=int)) + '\n}\n')
    print(f'{added} objective names added -> {path}')


def main():
    if '--names' in sys.argv: return record_names()
    budget, most = arg('--budget', 300000), arg('--max-quests', 45)
    start, todo = arg('--start', 0), dict(sorted(steps().items()))
    os.makedirs(OUT, exist_ok=True)
    batches, text, ids = [], '', []
    for qid, e in todo.items():
        t = packet_entry(qid, e)
        if ids and (len(text) + len(t) > budget or len(ids) >= most):
            batches.append((ids, text)); text, ids = '', []
        text += t; ids.append(qid)
    if ids: batches.append((ids, text))
    index = []
    for n, (ids, text) in enumerate(batches, start):
        with open(os.path.join(OUT, f'p{n:03d}.txt'), 'w', encoding='utf-8') as fh: fh.write(text)
        index.append({'batch': n, 'quests': ids, 'chars': len(text), 'lines': text.count('\n'),
                      'steps': sum(len(todo[i]['objs']) for i in ids)})
    json.dump(index, open(os.path.join(OUT, 'batches.json'), 'w'), indent=0)
    print(f'{len(todo)} quests, {sum(b["steps"] for b in index)} steps, {len(index)} packets, '
          f'{sum(b["chars"] for b in index)} characters -> {OUT}')


if __name__ == '__main__':
    main()
