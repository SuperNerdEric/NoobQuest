"""Bookkeeping for the hand count of every quest objective (notes/quest_counts/README.md). It never reads a count from a
page: it checks the readers' files, compares the two independent readings key by key, lays out a judge packet for every
quest they disagree on and an audit packet for every quest whose settled count differs from the old data, and writes the
agreed / judged / audited counts into data/quest_counts.json.

  python tools/quest_counts_merge.py check            the reading files: missing, unfinished, malformed, incomplete
  python tools/quest_counts_merge.py judge [--per N]   disagreements -> scratch/counts/j###.txt (+ j_packets.json)
  python tools/quest_counts_merge.py audit [--per N]   settled counts that differ from the old data -> scratch/counts/v###.txt
  python tools/quest_counts_merge.py table [--force]  every quest settled and audited -> data/quest_counts.json

Files (notes/quest_counts/): a###.jsonl first reading, b###.jsonl second (blind) reading, j###.jsonl judge rulings,
v###.jsonl audit rulings. The old data is data/questdb_*.json and data/quest_objective_fixes.json at OLD_REF, the main
commit the hand count started from: counts from the parser of the Wowhead objective lines (1 where it matched no line)
and a few earlier hand fixes.
"""
import glob, json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import quest_count_packets as qp

ROOT = qp.ROOT
NOTES = os.path.join(ROOT, 'notes', 'quest_counts')
SCR = os.path.join(ROOT, 'scratch', 'counts')
FROM = ('objective', 'text', 'comment', 'single')
OLD_REF = '5b8b444'


def batches():
    return json.load(open(os.path.join(SCR, 'batches.json')))


def expected():
    """quest id -> its objective keys, from the packets"""
    return {q: ks for b in batches() for q, ks in b['quests'].items()}


def read_jsonl(path, want=None):
    """-> ({quest id: record}, problems)"""
    recs, probs, done = {}, [], False
    for i, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.strip()
        if not line: continue
        try:
            r = json.loads(line)
        except ValueError as e:
            probs.append(f'{os.path.basename(path)}:{i} bad JSON ({e})'); continue
        if r.get('done'): done = True; continue
        q = str(r.get('q'))
        if q in recs: probs.append(f'{os.path.basename(path)}:{i} quest {q} twice')
        recs[q] = r
    if not done: probs.append(f'{os.path.basename(path)} not finished (no done line)')
    for q, r in recs.items():
        if want is not None and q not in want:
            probs.append(f'{os.path.basename(path)} quest {q} is not in this batch'); continue
        ks = (want or {}).get(q)
        c = r.get('counts') or {}
        for k in ks or []:
            v = c.get(k)
            if not isinstance(v, dict) or not isinstance(v.get('n'), int) or v['n'] < 1:
                probs.append(f'{os.path.basename(path)} quest {q} {k}: no valid count')
            elif v.get('from') not in FROM:
                probs.append(f'{os.path.basename(path)} quest {q} {k}: from "{v.get("from")}"')
        for k in c:
            if ks is not None and k not in ks: probs.append(f'{os.path.basename(path)} quest {q}: unknown key {k}')
    for q in want or {}:   # a file without its done line is still being written: only that is reported
        if q not in recs and done: probs.append(f'{os.path.basename(path)} quest {q} missing')
    return recs, probs


def readings(prefix):
    """every batch's reading with this prefix (a / b) -> {quest: record}, problems, batches without a file"""
    out, probs, absent = {}, [], []
    for b in batches():
        p = os.path.join(NOTES, f"{prefix}{b['batch']}.jsonl")
        if not os.path.exists(p): absent.append(b['batch']); continue
        recs, pr = read_jsonl(p, b['quests'])
        out.update(recs); probs += pr
    return out, probs, absent


def rulings(prefix):
    """judge / audit rulings: every j###.jsonl (or v###.jsonl) -> {quest: record} (later files win)"""
    out, probs = {}, []
    exp = expected()
    for p in sorted(glob.glob(os.path.join(NOTES, f'{prefix}[0-9][0-9][0-9].jsonl'))):
        recs, pr = read_jsonl(p, None)
        probs += pr
        for q, r in recs.items():
            if q not in exp: probs.append(f'{os.path.basename(p)} quest {q} is not one of ours'); continue
            for k in exp[q]:
                v = (r.get('counts') or {}).get(k)
                if not isinstance(v, dict) or not isinstance(v.get('n'), int) or v['n'] < 1:
                    probs.append(f'{os.path.basename(p)} quest {q} {k}: no valid count')
                elif v.get('from') not in FROM:
                    probs.append(f'{os.path.basename(p)} quest {q} {k}: from "{v.get("from")}"')
            for k in r.get('counts') or {}:
                if k not in exp[q]: probs.append(f'{os.path.basename(p)} quest {q}: unknown key {k}')
            out[q] = r
    return out, probs


def disagreements(A, B):
    exp = expected()
    return {q: [k for k in ks if A[q]['counts'][k]['n'] != B[q]['counts'][k]['n']]
            for q, ks in exp.items() if q in A and q in B
            if any(A[q]['counts'][k]['n'] != B[q]['counts'][k]['n'] for k in ks)}


def settled(audit=True):
    """quest -> (record the count comes from, how it was settled), quests not settled yet. audit=False: before the
    audit (the agreed reading or the judge's ruling)"""
    A, _, _ = readings('a')
    B, _, _ = readings('b')
    J, _ = rulings('j')
    V, _ = rulings('v') if audit else ({}, [])
    D = disagreements(A, B)
    out, open_ = {}, []
    for q in expected():
        if q in V: out[q] = (V[q], 'audit')
        elif q in D:
            if q in J: out[q] = (J[q], 'judge')
            else: open_.append(q)
        elif q in A and q in B: out[q] = (A[q], 'agreed')
        else: open_.append(q)
    return out, open_


def old_data():
    """the counts before the hand table: quest -> {key: old count}, quest -> {key: the earlier hand fix that set it}"""
    def at_ref(path):
        return json.loads(subprocess.run(['git', '-C', ROOT, 'show', f'{OLD_REF}:{path}'], capture_output=True,
                                         check=True).stdout.decode('utf-8'))
    db = {}
    for f in 'AH':
        for q, v in at_ref(f'data/questdb_{f}.json').items(): db.setdefault(q, v)
    fixes = at_ref('data/quest_objective_fixes.json')
    old, fixed = {}, {}
    for q, v in db.items():
        ks = qp.keys(v)
        if not ks: continue
        old[q] = {k: o.get('count') for k, o in ks}
        for oid, f in (fixes.get(q) or {}).items():
            if not (isinstance(f, dict) and 'count' in f): continue
            for k, o in ks:
                if str(o['id']) == oid or (oid == '*' and o['kind'] in ('kill', 'item')):
                    fixed.setdefault(q, {})[k] = f"count {f['count']}, why: {fixes[q].get('why', '')}"
    return old, fixed


def changed(out, old):
    """quest -> the keys whose settled count differs from the old data"""
    exp = expected()
    ch = {}
    for q, (r, how) in out.items():
        ks = [k for k in exp[q] if r['counts'][k]['n'] != (old.get(q) or {}).get(k)]
        if ks: ch[q] = ks
    return ch


def cmd_check():
    A, pa, xa = readings('a')
    B, pb, xb = readings('b')
    J, pj = rulings('j')
    V, pv = rulings('v')
    for p in pa + pb + pj + pv: print('  ' + p)
    exp = expected()
    print(f'{len(exp)} quests in {len(batches())} batches')
    print(f'first reading: {len(A)} quests, batches without a file: {len(xa)}' + (f' ({" ".join(xa[:40])})' if xa else ''))
    print(f'second reading: {len(B)} quests, batches without a file: {len(xb)}' + (f' ({" ".join(xb[:40])})' if xb else ''))
    D = disagreements(A, B)
    both = [q for q in exp if q in A and q in B]
    nk = sum(len(exp[q]) for q in both)
    dk = sum(len(v) for v in D.values())
    print(f'read twice: {len(both)} quests, {nk} objectives; disagree: {len(D)} quests, {dk} objectives; judged: {len([q for q in D if q in J])}')
    out, open_ = settled(audit=False)
    if not open_:
        C = changed(out, old_data()[0])
        print(f'settled: {len(out)} quests; differ from the old data: {len(C)} quests, {sum(map(len, C.values()))} objectives; '
              f'audited: {len([q for q in C if q in V])}')
    return not (pa or pb or pj or pv)


def fmt_reading(r, k):
    v = (r.get('counts') or {}).get(k) or {}
    return f"{v.get('n')} (from {v.get('from')}: \"{v.get('read')}\")"


def write_packets(prefix, D, per_budget, most, label, block):
    """packets scratch/counts/<prefix>###.txt to re-read the quests in D ({quest: keys to rule on}) that no earlier
    packet holds: per quest our objectives, block(q) (what was read so far), then the whole Wowhead page"""
    db, raw, items = qp.load()
    exp = expected()
    mp = os.path.join(SCR, f'{prefix}_packets.json')
    before = json.load(open(mp)) if os.path.exists(mp) else []
    queued = {q for m in before for q in m['quests']}
    todo = [q for q in D if q not in queued]
    # quests that share an objective (the same item, NPC or object: the Morrowgrain soil and seeds of 3785, 3786 and
    # 3791) go into one packet, so one reader rules them side by side
    parent = {q: q for q in todo}

    def root(q):
        while parent[q] != q: q = parent[q]
        return q
    first = {}
    for q in todo:
        for k in exp[q]:
            k = k.split('#')[0]
            if k in first: parent[root(q)] = root(first[k])
            else: first[k] = q
    groups = {}
    for q in todo: groups.setdefault(root(q), []).append(q)
    order = lambda k: (str(db[k].get('zone') or 'zzz'), int(k))
    out, cur, size = [], [], 0
    for g in sorted((sorted(g, key=order) for g in groups.values()), key=lambda g: order(g[0])):
        n = sum(os.path.getsize(os.path.join(ROOT, 'wowhead', 'quests', f'{q}.txt')) for q in g)
        if cur and (size + n > per_budget or len(cur) + len(g) > most): out.append(cur); cur, size = [], 0
        cur += g; size += n
    if cur: out.append(cur)
    meta = []
    for i, qs in enumerate(out):
        name = f'{prefix}{len(before) + i:03d}'
        parts = []
        for q in qs:
            L = [qp.summary(q, db[q], raw.get(q), items), '', f'### {label} (keys marked ! are the ones to rule on)'] + block(q)
            wh = open(os.path.join(ROOT, 'wowhead', 'quests', f'{q}.txt'), encoding='utf-8').read()
            parts.append('\n'.join(L) + '\n\n### Wowhead page (wowhead/quests/' + q + '.txt)\n' + qp.wrap(wh))
        parts.append('=' * 100 + f'\n### END OF PACKET {name}: {len(qs)} quests\n')
        open(os.path.join(SCR, f'{name}.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(parts))
        meta.append({'packet': name, 'quests': {q: D[q] for q in qs}})
    json.dump(before + meta, open(mp, 'w'), indent=0)
    print(f'{len(todo)} quests to rule on in {len(out)} packets: ' + ' '.join(m['packet'] for m in meta))


def cmd_judge(per_budget, most=25):
    """judge packets for the quests the two readings disagree on"""
    A, _, _ = readings('a')
    B, _, _ = readings('b')
    D = disagreements(A, B)
    exp = expected()

    def block(q):
        L = []
        for k in exp[q]:
            L.append(f" {'!' if k in D[q] else ' '} {k:<22} reading 1: {fmt_reading(A[q], k)}")
            L.append(f"   {'':<22} reading 2: {fmt_reading(B[q], k)}")
        return L + [f'   note from {tag}: {r["note"]}' for tag, r in (('reading 1', A[q]), ('reading 2', B[q])) if r.get('note')]
    write_packets('j', D, per_budget, most, 'Two independent readings', block)


def cmd_audit(per_budget, most=25):
    """audit packets for the quests whose settled count (agreed or judged) differs from the old data"""
    out, open_ = settled(audit=False)
    if open_: sys.exit(f'{len(open_)} quests not settled yet (first: {open_[:20]})')
    A, _, _ = readings('a')
    B, _, _ = readings('b')
    old, fixed = old_data()
    C = changed(out, old)
    exp = expected()

    def block(q):
        r, how = out[q]
        L = []
        for k in exp[q]:
            src = f'an earlier hand fix: {fixed[q][k]}' if k in fixed.get(q, {}) else \
                'the old parser of the objective lines; 1 when it matched no line'
            L.append(f" {'!' if k in C[q] else ' '} {k:<22} hand-read: {fmt_reading(r, k)}")
            L.append(f"   {'':<22} old data:  {old[q].get(k)} ({src})")
        if how == 'agreed':
            L.append('   hand-read by: two blind readers, who agreed')
            L += [f'   note from {tag}: {x["note"]}' for tag, x in (('reader 1', A[q]), ('reader 2', B[q])) if x.get('note')]
        else:
            L.append('   hand-read by: a judge, after the two blind readers disagreed')
            L += [f'   judge {f}: {r[f]}' for f in ('why', 'note') if r.get(f)]
        return L
    write_packets('v', C, per_budget, most, 'Hand-read count and old count', block)


def cmd_table(force=False):
    path = os.path.join(ROOT, 'data', 'quest_counts.json')
    if os.path.exists(path) and not force:
        sys.exit(f'{path} exists and may hold hand edits: --force to write it again from the readings')
    db, _, _ = qp.load()
    before, open_ = settled(audit=False)
    if open_: sys.exit(f'{len(open_)} quests not settled yet (first: {open_[:20]})')
    V, _ = rulings('v')
    unaudited = [q for q in changed(before, old_data()[0]) if q not in V]
    if unaudited: sys.exit(f'{len(unaudited)} quests change a count and are not audited yet (first: {unaudited[:20]})')
    out, _ = settled()
    A, _, _ = readings('a')
    B, _, _ = readings('b')
    lines = ['{', ' "_doc": ' + json.dumps(
        'How many of each objective a quest needs, read by hand from every quest\'s Wowhead Forever page '
        '(notes/quest_counts/README.md). quest id -> objective key ("item:750", "kill:1234", "object:5678", '
        '"killcredit:<first credited NPC>", "<key>#2" for a second objective with the same key) -> n: the count; from: '
        'where on the page it was read (objective = the quest\'s objective line, text = quest text / description, '
        'comment = a player comment, single = no number anywhere, the quest needs one); read: the words read. '
        '"by": both = two independent readings agreed, judge = they disagreed and a judge re-read the page, audit = '
        're-read again because the count differs from the old parser-made data. tools/build_questdb.py copies n and '
        'stops when an objective has none.') + ',']
    rows = []
    for q in sorted(out, key=int):
        r, how = out[q]
        rec = {'name': db[q]['name'], 'by': {'agreed': 'both', 'judge': 'judge', 'audit': 'audit'}[how]}
        for k, _ in qp.keys(db[q]):
            v = r['counts'][k]
            rec[k] = {'n': v['n'], 'from': v.get('from'), 'read': v.get('read')}
        notes = [x.get('note') for x in ((r,) if how != 'agreed' else (A[q], B[q])) if x.get('note')]
        if how != 'agreed' and r.get('why'): notes.insert(0, r['why'])
        if notes: rec['note'] = ' | '.join(dict.fromkeys(notes))
        rows.append(f' {json.dumps(q)}: {json.dumps(rec, ensure_ascii=False)}')
    lines.append(',\n'.join(rows))
    lines.append('}')
    open(path, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    json.load(open(path, encoding='utf-8'))
    hows = {}
    for r, how in out.values(): hows[how] = hows.get(how, 0) + 1
    print(f'{len(out)} quests -> {path}: {hows}')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    per = int(sys.argv[sys.argv.index('--per') + 1]) if '--per' in sys.argv else 100000
    if cmd == 'check': sys.exit(0 if cmd_check() else 1)
    elif cmd == 'judge': cmd_judge(per)
    elif cmd == 'audit': cmd_audit(per)
    elif cmd == 'table': cmd_table('--force' in sys.argv)
    else: sys.exit(__doc__)
