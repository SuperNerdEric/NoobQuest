"""Review packets for the hand check of every quest's item-use steps (notes/use_item_review/README.md).

For every quest the addon carries: each step the guide shows (data objectives with a location, hand-written note
steps), the item clicking that step's verb uses now (tools/build_nq.py: use_item / objUse / note useItem), the
objective icon from data/objective_icons.json, the quest's items, and the Wowhead quest text and description
(wowhead/quests/<id>.txt, no comments). Readers decide by reading whether a step is done by using an item.

  python tools/use_item_review_packets.py [--per 240]   -> scratch/use_items/p###.txt + batches.json
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_nq as B

ROOT = B.ROOT
OUT = os.path.join(ROOT, 'scratch', 'use_items')


def wowhead_text(qid):
    p = os.path.join(ROOT, 'wowhead', 'quests', f'{qid}.txt')
    if not os.path.exists(p): return '(no saved Wowhead page)'
    t = open(p, encoding='utf-8').read()
    keep, out = False, []
    for line in t.splitlines():
        if line.startswith('## '):
            keep = line[3:].strip() in ('Quest text', 'Description')
        if keep: out.append(line)
    return '\n'.join(out).strip()


def iname(i):
    return B.item_name(i) or '?'


def main():
    per = int(sys.argv[sys.argv.index('--per') + 1]) if '--per' in sys.argv else 240
    B.NOTES = B.note_ids()
    notes = B.load_notes()
    icons = json.load(open(os.path.join(ROOT, 'data', 'objective_icons.json'), encoding='utf-8'))
    db = {}
    for fac in ('H', 'A'):
        for k, v in json.load(open(os.path.join(ROOT, 'data', f'questdb_{fac}.json'))).items(): db.setdefault(k, v)
    note_of = {}
    for key, n in notes.items():
        if key.startswith('_'): continue
        for i in B.note_ids_of(key, n, db): note_of[str(i)] = (key, n)
    out = []
    for qid, q in sorted(db.items(), key=lambda kv: (str(kv[1].get('zone') or 'zzz'), int(kv[0]))):
        fl = q['flags']
        did = q.get('dungeon') if str(q.get('dungeon')) in B.DUNGEONS else None
        if (fl['dungeon'] and not did) or fl['event'] or fl['profession'] or fl['repeatable'] or fl.get('removed') or fl.get('pvp'):
            continue
        key, n = note_of.get(qid, (None, {}))
        nn = B.NOTES.get(int(qid)) or {}
        ic = icons.get(qid) or {}
        rep = {r.lower() for r in n.get('replaces') or []}
        L = [f"### Quest {qid} \"{q['name']}\" (level {q['questLevel']}, zone {q.get('zone')})"]
        it = q.get('items') or {}
        if it.get('provided'): L.append(f"Provided item (given at accept): {it['provided']} \"{iname(it['provided'])}\"")
        if it.get('required'): L.append('Items the objectives need: ' + ', '.join(f"{i} \"{iname(i)}\"" for i in it['required']))
        st = next((g for g in q['start'] if g.get('kind') == 'item'), None)
        if st: L.append(f"Started by item: {st.get('id')} \"{st.get('name')}\" (its click is handled already)")
        L.append(f"Objectives text: {q.get('objectivesText') or ''}")
        L.append('Steps the guide shows, and the item the step click uses now:')
        for oi, o in enumerate(q['objectives'], 1):
            nm = o.get('name') or o.get('text') or ''
            if did and o.get('inDungeon'):
                L.append(f"  O{oi} {o['kind']} \"{nm}\" - inside the dungeon (no step)"); continue
            if nm.lower() in rep:
                L.append(f"  O{oi} {o['kind']} \"{nm}\" - replaced by the note steps below (no step)"); continue
            if not o.get('locations') and not o.get('buy'):
                L.append(f"  O{oi} {o['kind']} \"{nm}\" - no location (no step)"); continue
            b = o.get('buy')
            done_with = o['kind'] in ('explore', 'object', 'killcredit') or (
                o['kind'] == 'item' and o.get('objects') and not o.get('mobs') and B.filled_from(q, o))
            ui = B.use_item(q['objectivesText'], q) if not b and done_with else [0, '']
            ou = (nn.get('objUse') or {}).get(str(oi))
            if ou is not None and not b: ui = [int(ou), iname(ou)] if ou else [0, '']
            who = [m.get('name') for m in o.get('mobs') or []][:3] + [x.get('name') for x in o.get('objects') or []][:3]
            L.append(f"  O{oi} {o['kind']} \"{nm}\"" + (f" x{o['count']}" if o.get('count') else '')
                     + (f" from {', '.join(map(str, who))}" if who else '') + (' (bought)' if b else '')
                     + f" [icon {ic.get(f'O{oi}', '-')}] -> uses: " + (f"{ui[0]} \"{ui[1]}\"" if ui[0] else 'NONE'))
        for si, s in enumerate(n.get('steps') or [], 1):
            ui = B.use_item(s['text'], q, s.get('useItem'))
            L.append(f"  N{si} note step \"{s['text']}\" [icon {ic.get(f'N{si}', '-')}] -> uses: "
                     + (f"{ui[0]} \"{ui[1]}\"" if ui[0] else 'NONE'))
        L.append('')
        L.append(wowhead_text(qid))
        out.append((qid, '\n'.join(L)))
    os.makedirs(OUT, exist_ok=True)
    meta = []
    for b in range(0, len(out), per):
        chunk = out[b:b + per]
        num = f'{b // per:03d}'
        open(os.path.join(OUT, f'p{num}.txt'), 'w', encoding='utf-8', newline='\n').write(
            ('\n' + '=' * 80 + '\n').join(t for _, t in chunk) + '\n')
        meta.append({'batch': num, 'quests': [int(k) for k, _ in chunk]})
    json.dump(meta, open(os.path.join(OUT, 'batches.json'), 'w'), indent=0)
    print(len(out), 'quests in', len(meta), 'batches ->', OUT)


if __name__ == '__main__':
    main()
