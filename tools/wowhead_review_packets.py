"""Review packets for the hand review of every quest against its Wowhead Forever page (notes/wowhead_review/README.md).

One packet per batch: for each quest, what NoobQuest has now (giver, objectives and their points, provided item, flags,
the hand-written note if any) followed by the Wowhead page text (wowhead/quests/<id>.txt) unchanged.
Batches group quests by zone, then ID, up to --budget bytes of Wowhead text each.

  python tools/wowhead_review_packets.py [--budget 200000]   -> scratch/review/p###.txt + scratch/review/batches.json
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'scratch', 'review')


def load():
    db = {}
    for f in 'AH':
        for k, v in json.load(open(os.path.join(ROOT, 'data', f'questdb_{f}.json'))).items():
            if k in db: db[k]['_fac'] = 'both'
            else: db[k] = dict(v, _fac=f)
    notes = json.load(open(os.path.join(ROOT, 'data', 'quest_notes.json'), encoding='utf-8'))
    items = json.load(open(os.path.join(ROOT, 'data', 'items.json'), encoding='utf-8'))
    by_q = {}
    for key, n in notes.items():
        if key.startswith('_'): continue
        if n.get('match'):
            for qid, q in db.items():
                if q['name'] == n['match']['name'] and any(o.get('name') == n['match']['objective'] for o in q['objectives']):
                    by_q[qid] = (key, n)
        else:
            for i in key.split(','): by_q[i.strip()] = (key, n)
    return db, by_q, items


def pt(s):
    return f"{s.get('zone')} {s.get('x')},{s.get('y')}" if s else '?'


def summary(q, note, items):
    L = [f"### NoobQuest data: quest {q['id']} \"{q['name']}\" (level {q['questLevel']}, req {q['requiredLevel']}, "
         f"{'Alliance+Horde' if q['_fac'] == 'both' else {'A': 'Alliance', 'H': 'Horde'}[q['_fac']]}, zone {q.get('zone')})"]
    def giver(lbl, gs):
        for g in gs or []:
            sp = g.get('spawns') or []
            L.append(f"{lbl}: {g.get('kind')} \"{g.get('name')}\" at {pt(sp[0]) if sp else 'no spawn'}"
                     + (f" (+{len(sp) - 1} more spawns)" if len(sp) > 1 else ''))
    giver('Start', q['start']); giver('End', q['end'])
    L.append('Objectives (each becomes a step; the step text shown is the client objective line):')
    for i, o in enumerate(q['objectives'], 1):
        loc = o.get('locations') or []
        who = [str(m.get('name')) for m in (o.get('mobs') or [])][:3] + [str(x.get('name')) for x in (o.get('objects') or [])][:3]
        line = f"  #{i} {o['kind']}: \"{o.get('name') or o.get('text') or ''}\""
        if o.get('count'): line += f" x{o['count']}"
        if who: line += f" from {', '.join(who)}"
        if o.get('buy'): line += ' (bought from a vendor)'
        line += f" at {pt(loc[0])}" + (f" (+{len(loc) - 1} more points)" if len(loc) > 1 else '') if loc else ' - NO LOCATION'
        if o.get('inDungeon'): line += ' [inside dungeon]'
        L.append(line)
    if not q['objectives']: L.append('  (none: talk to the end NPC)')
    it = q.get('items') or {}
    if it.get('provided'):
        L.append(f"Provided item: {it['provided']} \"{(items.get(str(it['provided'])) or {}).get('name', '?')}\"")
    if it.get('required'):
        L.append('Required items: ' + ', '.join(f"{i} \"{(items.get(str(i)) or {}).get('name', '?')}\"" for i in it['required']))
    fl = [k for k, v in (q.get('flags') or {}).items() if v]
    if fl: L.append('Flags: ' + ', '.join(fl))
    if q.get('dungeon') or q.get('nearDungeon'): L.append(f"Dungeon: {q.get('dungeon') or ''} near: {q.get('nearDungeon') or ''}")
    L.append(f"Objectives text: {q.get('objectivesText') or ''}")
    if note:
        key, n = note
        L.append(f"EXISTING NOTE (data/quest_notes.json key '{key}'): " + json.dumps(
            {k: v for k, v in n.items() if k not in ('source',)}, ensure_ascii=False))
    return '\n'.join(L)


def main():
    budget = int(sys.argv[sys.argv.index('--budget') + 1]) if '--budget' in sys.argv else 200000
    db, by_q, items = load()
    dun = json.load(open(os.path.join(ROOT, 'data', 'dungeons.json')))
    def routed(q):   # the quests tools/build_nq.py puts in the addon (the router never offers the rest)
        fl = q['flags']
        return not ((fl['dungeon'] and str(q.get('dungeon')) not in dun) or fl['event'] or fl.get('pvp') or fl['profession']
                    or fl['repeatable'] or fl.get('removed') or not q['xp']['base'])
    ids = [k for k in db if routed(db[k]) and os.path.exists(os.path.join(ROOT, 'wowhead', 'quests', f'{k}.txt'))]
    ids.sort(key=lambda k: (str(db[k].get('zone') or 'zzz'), int(k)))
    os.makedirs(OUT, exist_ok=True)
    batches, cur, size = [], [], 0
    for k in ids:
        n = os.path.getsize(os.path.join(ROOT, 'wowhead', 'quests', f'{k}.txt'))
        if cur and size + n > budget: batches.append(cur); cur, size = [], 0
        cur.append(k); size += n
    if cur: batches.append(cur)
    meta = []
    for b, qs in enumerate(batches):
        parts = []
        for k in qs:
            wh = open(os.path.join(ROOT, 'wowhead', 'quests', f'{k}.txt'), encoding='utf-8').read()
            parts.append('=' * 100 + '\n' + summary(db[k], by_q.get(k), items) + '\n\n### Wowhead page\n' + wh)
        open(os.path.join(OUT, f'p{b:03d}.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(parts))
        meta.append({'batch': f'{b:03d}', 'quests': [int(k) for k in qs],
                     'zones': sorted({str(db[k].get('zone')) for k in qs})})
    json.dump(meta, open(os.path.join(OUT, 'batches.json'), 'w'), indent=0)
    print(len(ids), 'quests in', len(batches), 'batches ->', OUT)


if __name__ == '__main__':
    main()
