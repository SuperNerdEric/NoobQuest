"""Reading packets for the hand count of every quest objective (notes/quest_counts/README.md).

One packet per batch: for each quest with an objective that has a count (kill, item, object, killcredit), NoobQuest's
objectives for it (kind:id key, name, where it comes from, NO count) followed by the quest's Wowhead Forever page
(wowhead/quests/<id>.txt) unchanged. Nothing is extracted or pre-filled: the reader reads the page and writes the count.
Lines over 1500 characters (a few long comments) are split at spaces so the Read tool shows them whole.

  python tools/quest_count_packets.py [--budget 180000] [--max-quests 40]   -> scratch/counts/p###.txt + batches.json
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'scratch', 'counts')
COUNTED = ('kill', 'item', 'object', 'killcredit')


def load():
    db = {}
    for f in 'AH':
        for k, v in json.load(open(os.path.join(ROOT, 'data', f'questdb_{f}.json'), encoding='utf-8')).items():
            if k in db: db[k]['_fac'] = 'Alliance and Horde'
            else: db[k] = dict(v, _fac={'A': 'Alliance', 'H': 'Horde'}[f])
    raw = json.load(open(os.path.join(ROOT, 'data', 'quests.json'), encoding='utf-8'))
    items = json.load(open(os.path.join(ROOT, 'data', 'items.json'), encoding='utf-8'))
    return db, raw, items


def keys(q):
    """the objective keys of a quest, in order: kind:id, and kind:id#2 for the second objective with the same kind:id"""
    out, seen = [], {}
    for o in q['objectives']:
        if o.get('kind') not in COUNTED: continue
        k = f"{o['kind']}:{o['id']}"
        seen[k] = seen.get(k, 0) + 1
        out.append((k if seen[k] == 1 else f"{k}#{seen[k]}", o))
    return out


def listed_items(rq):
    obj = (rq or {}).get('objectives') or []
    if isinstance(obj, dict): obj = [obj.get(str(i)) for i in range(1, 7)]
    obj = [(list(g.values()) if isinstance(g, dict) else g) for g in obj]
    return {o[0] for o in (obj[2] if len(obj) > 2 and obj[2] else []) if o}


def names(lst, n=3):
    return ', '.join(str(x.get('name')) for x in (lst or [])[:n]) + (f' (+{len(lst) - n} more)' if len(lst or []) > n else '')


def describe(k, o, q, rq):
    kind = o['kind']
    s = f"  {k:<22} \"{o.get('name')}\""
    if kind == 'kill':
        s += ' - an NPC: kill it (or, if friendly, whatever the quest does to it)'
    elif kind == 'killcredit':
        s += f" - credit for: {names(o.get('mobs'), 6)}"
    elif kind == 'object':
        s += ' - an object in the world: use / click / loot it'
    elif kind == 'item':
        src = []
        if o.get('mobs'): src.append('dropped by ' + names(o['mobs']))
        if o.get('objects'): src.append('from objects ' + names(o['objects']))
        if o.get('buy'): src.append('bought ' + ('at the auction house' if o['buy'].get('auction') else 'from ' + names(o['buy'].get('vendors'))))
        if o.get('talkTo'): src.append('handed over by ' + names(o['talkTo']))
        s += ' - an item' + (': ' + '; '.join(src) if src else '')
        req = (q.get('items') or {}).get('required') or []
        if o['id'] in req and o['id'] not in listed_items(rq):
            s += '  [NOT one of the quest\'s listed objectives: the game requires you to have it to finish]'
        if o['id'] == (q.get('items') or {}).get('provided'):
            s += '  [the quest giver hands you this item]'
    return s


def wrap(text, width=1500):
    out = []
    for line in text.split('\n'):
        while len(line) > width:
            cut = line.rfind(' ', 0, width)
            if cut < width // 2: cut = width
            out.append(line[:cut]); line = line[cut:].lstrip(' ')
        out.append(line)
    return '\n'.join(out)


def summary(qid, q, rq, items):
    L = ['=' * 100,
         f"### QUEST {qid} \"{q['name']}\" (level {q['questLevel']}, requires {q['requiredLevel']}, {q['_fac']}, zone {q.get('zone')})",
         f"Quest log text (QuestieDB): {q.get('objectivesText') or '(none)'}"]
    prov = (q.get('items') or {}).get('provided')
    if prov: L.append(f"The quest giver hands you item {prov} \"{(items.get(str(prov)) or {}).get('name', '?')}\"")
    L.append('NoobQuest objectives - write a count for every key below:')
    for k, o in keys(q): L.append(describe(k, o, q, rq))
    return '\n'.join(L)


def main():
    budget = int(sys.argv[sys.argv.index('--budget') + 1]) if '--budget' in sys.argv else 180000
    most = int(sys.argv[sys.argv.index('--max-quests') + 1]) if '--max-quests' in sys.argv else 40
    db, raw, items = load()
    ids = [k for k, q in db.items() if keys(q)]
    missing = [k for k in ids if not os.path.exists(os.path.join(ROOT, 'wowhead', 'quests', f'{k}.txt'))]
    if missing: sys.exit(f'no Wowhead page for {missing}')
    ids.sort(key=lambda k: (str(db[k].get('zone') or 'zzz'), int(k)))
    os.makedirs(OUT, exist_ok=True)
    batches, cur, size = [], [], 0
    for k in ids:
        n = os.path.getsize(os.path.join(ROOT, 'wowhead', 'quests', f'{k}.txt'))
        if cur and (size + n > budget or len(cur) >= most): batches.append(cur); cur, size = [], 0
        cur.append(k); size += n
    if cur: batches.append(cur)
    meta = []
    for b, qs in enumerate(batches):
        parts = []
        for k in qs:
            wh = open(os.path.join(ROOT, 'wowhead', 'quests', f'{k}.txt'), encoding='utf-8').read()
            parts.append(summary(k, db[k], raw.get(k), items) + '\n\n### Wowhead page (wowhead/quests/' + k + '.txt)\n' + wrap(wh))
        parts.append('=' * 100 + f'\n### END OF PACKET {b:03d}: {len(qs)} quests\n')
        open(os.path.join(OUT, f'p{b:03d}.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(parts))
        meta.append({'batch': f'{b:03d}', 'quests': {k: [kk for kk, _ in keys(db[k])] for k in qs}})
    json.dump(meta, open(os.path.join(OUT, 'batches.json'), 'w'), indent=0)
    print(len(ids), 'quests,', sum(len(keys(db[k])) for k in ids), 'objectives in', len(batches), 'batches ->', OUT)


if __name__ == '__main__':
    main()
