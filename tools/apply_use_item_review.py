"""notes/use_item_review/judge_out_*.txt (the hand review of every quest's item-use steps) -> data/quest_notes.json.

  U O<n> <item>   objective n is done with that item   -> objUse[n] = item
  U N<n> <item>   note step n is done with that item   -> steps[n-1].useItem = item
  X O<n> / X N<n> the step uses no item                -> objUse[n] = 0 / steps[n-1].useItem = 0
  S <uiMap> <x>,<y> [min] | text | use=<item> [| obj=<objective name>] [| t=<NPC>]   a new note step (appended once)

Safe to rerun: every line sets a value, and an S step whose text the note already has is skipped.
  python tools/apply_use_item_review.py
"""
import glob, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_nq as B

ROOT = B.ROOT
PATH = os.path.join(ROOT, 'data', 'quest_notes.json')


def main():
    notes = json.load(open(PATH, encoding='utf-8'))
    db = {}
    for fac in ('H', 'A'):
        for k, v in json.load(open(os.path.join(ROOT, 'data', f'questdb_{fac}.json'))).items(): db.setdefault(k, v)
    keys = {}
    for key, n in notes.items():
        if key.startswith('_'): continue
        for i in B.note_ids_of(key, n, db): keys.setdefault(str(i), []).append(key)

    def note_for(qid):
        ks = keys.get(qid) or []
        k = qid if qid in ks else (ks[-1] if ks else None)
        if k is None:
            k = qid
            notes[k] = {'source': 'use-item review', 'replaces': [], 'steps': []}
            keys[qid] = [k]
        return notes[k]

    changed, errors = 0, []
    for path in sorted(glob.glob(os.path.join(ROOT, 'notes', 'use_item_review', 'judge_out_*.txt'))):
        qid = None
        for ln, line in enumerate(open(path, encoding='utf-8'), 1):
            line = line.strip()
            where = f'{os.path.basename(path)}:{ln}'
            if not line or line.startswith('#') or line.startswith('NONE'): continue
            if line.startswith('Q '):
                qid = line[2:].split('|')[0].strip()
                if qid not in db: errors.append(f'{where}: quest {qid} not in questdb'); qid = None
                continue
            if not qid: continue
            tag, rest = line[0], line[1:].strip()
            try:
                if tag in 'UX':
                    m = re.match(r'([ON])(\d+)\s*(\d*)', rest)
                    kind, i, item = m.group(1), int(m.group(2)), int(m.group(3) or 0) if tag == 'U' else 0
                    assert tag == 'X' or (item and B.item_name(item)), 'item not in data/items.json'
                    n = note_for(qid)
                    if kind == 'O':
                        assert i <= len(db[qid]['objectives']), 'no such objective'
                        n.setdefault('objUse', {})[str(i)] = item
                    else:
                        assert i <= len(n.get('steps') or []), 'no such note step'
                        n['steps'][i - 1]['useItem'] = item
                    changed += 1
                elif tag == 'S':
                    parts = [p.strip() for p in rest.split('|')]
                    head = parts[0].split()
                    x, y = (float(v) for v in head[1].split(','))
                    st = {'text': parts[1], 'uiMap': int(head[0]), 'x': x, 'y': y,
                          'minutes': float(head[2]) if len(head) > 2 else 1}
                    for p in parts[2:]:
                        if p.startswith('use='): st['useItem'] = int(p[4:])
                        elif p.startswith('obj='): st['objName'] = p[4:]
                        elif p.startswith('t='): st['target'] = p[2:]
                        elif p: raise AssertionError('unknown field ' + p)
                    assert st.get('useItem') and B.item_name(st['useItem']), 'S needs use=<item in data/items.json>'
                    assert len(st['text'].split()) <= 12, 'step text over 12 words'
                    n = note_for(qid)
                    if all(s['text'] != st['text'] for s in n.get('steps') or []):
                        n.setdefault('steps', []).append(st)
                        if st.get('objName') and st['objName'] not in (n.get('replaces') or []):
                            n.setdefault('replaces', []).append(st['objName'])
                        changed += 1
                else:
                    raise AssertionError('bad line')
            except (AssertionError, ValueError, AttributeError, IndexError) as e:
                errors.append(f'{where}: {e}: {line}')
    with open(PATH, 'w', encoding='utf-8') as fh:   # as tools/merge_quest_steps.py writes it
        json.dump(notes, fh, indent=1, ensure_ascii=False)
    print(changed, 'changes applied')
    for e in errors: print('  ERROR', e)
    if errors: sys.exit(1)


if __name__ == '__main__':
    main()
