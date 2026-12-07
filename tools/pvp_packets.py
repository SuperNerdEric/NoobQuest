"""Reading packets for the hand-read PvP list (notes/pvp_quests/README.md).

One packet per batch: for each quest in NoobQuest's tables (data/questdb_A.json + questdb_H.json), a header line and
the quest's saved Wowhead Forever page (wowhead/quests/<id>.txt) unchanged up to its comments. Nothing is extracted,
searched or pre-filled: the reader reads the page and decides. Comments are left out (the page's own text says what
the quest asks); lines over 1500 characters are split at spaces so the Read tool shows them whole.

  python tools/pvp_packets.py [--budget 200000]   -> scratch/pvp/p###.txt + scratch/pvp/batches.json
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'scratch', 'pvp')


def split_long(s, n=1500):
    out = []
    for line in s.split('\n'):
        while len(line) > n:
            i = line.rfind(' ', 0, n)
            i = i if i > 0 else n
            out.append(line[:i]); line = '  ' + line[i:].lstrip()
        out.append(line)
    return '\n'.join(out)


def main():
    budget = int(sys.argv[sys.argv.index('--budget') + 1]) if '--budget' in sys.argv else 200000
    db = {}
    for f in 'AH':
        for k, v in json.load(open(os.path.join(ROOT, 'data', f'questdb_{f}.json'), encoding='utf-8')).items():
            db.setdefault(int(k), (v['name'], set()))[1].add({'A': 'Alliance', 'H': 'Horde'}[f])
    os.makedirs(OUT, exist_ok=True)
    batches, cur, size, missing = [], [], 0, []
    for qid in sorted(db):
        name, facs = db[qid]
        p = os.path.join(ROOT, 'wowhead', 'quests', f'{qid}.txt')
        if not os.path.exists(p):
            missing.append(qid); continue
        page = open(p, encoding='utf-8').read()
        j = page.find('\n## Comments')
        page = page[:j] if j >= 0 else page
        block = f"\n======== QUEST {qid}: {name} (NoobQuest: {' and '.join(sorted(facs))}) ========\n{split_long(page.strip())}\n"
        if cur and size + len(block) > budget:
            batches.append(cur); cur, size = [], 0
        cur.append((qid, block)); size += len(block)
    if cur: batches.append(cur)
    index = []
    for n, b in enumerate(batches):
        with open(os.path.join(OUT, f'p{n:03d}.txt'), 'w', encoding='utf-8') as fh:
            fh.write(f'# PvP reading packet {n:03d}: {len(b)} quests\n' + ''.join(x[1] for x in b) + '\n# END OF PACKET\n')
        index.append([q for q, _ in b])
    json.dump({'batches': index, 'noPage': missing}, open(os.path.join(OUT, 'batches.json'), 'w'))
    print(f'{len(batches)} packets, {sum(map(len, index))} quests, no page: {missing}')


if __name__ == '__main__':
    main()
