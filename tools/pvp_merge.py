"""Merge the two hand readings of every quest's PvP verdict (notes/pvp_quests/README.md).

Reads notes/pvp_quests/a###.jsonl and b###.jsonl (one line per quest of packet ###, scratch/pvp/batches.json) and
notes/pvp_quests/judged.json (the settled verdicts of the quests the readings disagree on, written by hand from the
page). It reads no page itself: it only checks that both readers covered every quest of every packet, lists the
disagreements still to judge, and writes data/pvp_quests.json: every quest both readings (or the judge) call PvP,
with the words read on the page.

  python tools/pvp_merge.py            -> data/pvp_quests.json, or the list of quests still to judge
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.join(ROOT, 'notes', 'pvp_quests')


def reading(r, n):
    p = os.path.join(NOTES, f'{r}{n:03d}.jsonl')
    if not os.path.exists(p): return None
    return {int(x['id']): x for x in (json.loads(l) for l in open(p, encoding='utf-8') if l.strip())}


def main():
    batches = json.load(open(os.path.join(ROOT, 'scratch', 'pvp', 'batches.json')))['batches']
    jp = os.path.join(NOTES, 'judged.json')
    judged = {int(k): v for k, v in json.load(open(jp, encoding='utf-8')).items()} if os.path.exists(jp) else {}
    problems, todo, out = [], [], {}
    for n, ids in enumerate(batches):
        a, b = reading('a', n), reading('b', n)
        for r, d in (('a', a), ('b', b)):
            if d is None: problems.append(f'{r}{n:03d}: missing'); continue
            miss = [i for i in ids if i not in d]
            extra = sorted(set(d) - set(ids))
            if miss or extra: problems.append(f'{r}{n:03d}: missing {miss[:10]} extra {extra[:10]}')
        if a is None or b is None: continue
        for i in ids:
            va, vb = (a.get(i) or {}).get('pvp'), (b.get(i) or {}).get('pvp')
            if i in judged:
                j = judged[i]
                if j['pvp']: out[i] = {'name': j['name'], 'why': j['why'], 'read': j['read'], 'by': 'judge'}
                continue
            if va is True and vb is True:
                x = a[i]
                out[i] = {'name': x.get('name') or b[i].get('name'), 'why': x.get('why'), 'read': x.get('read'),
                          'by': 'both readings'}
            elif not (va is False and vb is False):
                todo.append((n, i, a.get(i), b.get(i)))
    if problems:
        print('coverage problems:\n  ' + '\n  '.join(problems))
    if todo:
        print(f'{len(todo)} quests to judge:')
        for n, i, x, y in todo:
            print(f'  p{n:03d} {i}: a={json.dumps(x)}\n             b={json.dumps(y)}')
    if problems or todo:
        sys.exit(1)
    data = {'_readme': 'PvP quests, read by hand from each quest\'s Wowhead Forever page (notes/pvp_quests/README.md); '
                       'tools/build_questdb.py copies this into the pvp flag, which drops the quest from routing'}
    data.update({str(k): out[k] for k in sorted(out)})
    json.dump(data, open(os.path.join(ROOT, 'data', 'pvp_quests.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(f'data/pvp_quests.json: {len(out)} PvP quests')


if __name__ == '__main__':
    main()
