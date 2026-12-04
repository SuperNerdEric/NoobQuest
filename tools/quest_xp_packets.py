"""Reading packets for the hand-read level and XP of every quest (notes/quest_xp/README.md).

One packet per batch: for each quest in NoobQuest's tables (data/questdb_A.json + questdb_H.json), a short header (id,
name, side, zone - no level, no XP) followed by the quest's Wowhead Forever page (wowhead/quests/<id>.txt) as saved,
less the one machine line the page extractor appended ("XP data: {...}", the old program's XP numbers, which is not
page content and is what the hand reading replaces). Nothing is extracted or pre-filled: the reader reads the page and
writes the level and XP. Lines over 1500 characters (a few long comments) are split at spaces so the Read tool shows
them whole.

  python tools/quest_xp_packets.py [--budget 200000] [--max-quests 60]   -> scratch/xp/p###.txt + batches.json
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'scratch', 'xp')


def load():
    db = {}
    for f in 'AH':
        for k, v in json.load(open(os.path.join(ROOT, 'data', f'questdb_{f}.json'), encoding='utf-8')).items():
            if k in db: db[k]['_fac'] = 'Alliance and Horde'
            else: db[k] = dict(v, _fac={'A': 'Alliance', 'H': 'Horde'}[f])
    return db


def page(qid):
    path = os.path.join(ROOT, 'wowhead', 'quests', f'{qid}.txt')
    lines = open(path, encoding='utf-8').read().split('\n')
    return '\n'.join(l for l in lines if not l.startswith('XP data: {'))


def wrap(text, width=1500):
    out = []
    for line in text.split('\n'):
        while len(line) > width:
            cut = line.rfind(' ', 0, width)
            if cut < width // 2: cut = width
            out.append(line[:cut]); line = line[cut:].lstrip(' ')
        out.append(line)
    return '\n'.join(out)


def main():
    budget = int(sys.argv[sys.argv.index('--budget') + 1]) if '--budget' in sys.argv else 200000
    most = int(sys.argv[sys.argv.index('--max-quests') + 1]) if '--max-quests' in sys.argv else 60
    db = load()
    have = {k for k in db if os.path.exists(os.path.join(ROOT, 'wowhead', 'quests', f'{k}.txt'))}
    print('no saved page (read by hand online):', sorted(set(db) - have, key=int))
    ids = sorted(have, key=lambda k: (str(db[k].get('zone') or 'zzz'), int(k)))
    os.makedirs(OUT, exist_ok=True)
    batches, cur, size = [], [], 0
    for k in ids:
        n = len(page(k).encode('utf-8'))
        if cur and (size + n > budget or len(cur) >= most): batches.append(cur); cur, size = [], 0
        cur.append(k); size += n
    if cur: batches.append(cur)
    for b, qs in enumerate(batches):
        parts = []
        for k in qs:
            q = db[k]
            parts.append('=' * 100 + f"\n### QUEST {k} \"{q['name']}\" ({q['_fac']}, zone {q.get('zone')})\n"
                         + f'### Wowhead page (wowhead/quests/{k}.txt)\n' + wrap(page(k)))
        parts.append('=' * 100 + f'\n### END OF PACKET {b:03d}: {len(qs)} quests\n')
        open(os.path.join(OUT, f'p{b:03d}.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(parts))
    json.dump([{'batch': f'{b:03d}', 'quests': qs} for b, qs in enumerate(batches)],
              open(os.path.join(OUT, 'batches.json'), 'w'), indent=0)
    print(len(ids), 'quests in', len(batches), 'packets ->', OUT)


if __name__ == '__main__':
    main()
