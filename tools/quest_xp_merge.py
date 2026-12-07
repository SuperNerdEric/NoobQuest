"""Bookkeeping for the hand-read level and XP of every quest (notes/quest_xp/README.md). It never reads a level or an
XP from a page: it checks the readers' files, compares the two blind readings, and lays out the packets the judges and
the auditors read, and the list of quests to check on the live Wowhead pages.

It never writes data/quest_xp.json. That table was filled once from the agreed / judged / audited readings (December
2026) and is edited by hand only from then on: to fix or add an entry, read the quest's page and edit the table
(notes/quest_xp/README.md).

  python tools/quest_xp_merge.py check               the reading files: missing, unfinished, malformed, incomplete
  python tools/quest_xp_merge.py doubts              -> scratch/xp/n###.txt: every quest a reader left a note on, with
                                                       both readings and notes, for the doubt readers (DOUBTS.md)
  python tools/quest_xp_merge.py judge [--sample N]  -> scratch/xp/j###.txt: every quest the two readings disagree on,
                                                       every quest a reader reported a 2026 comment for, every note a
                                                       doubt reader picked out, and a random sample of N quests the
                                                       readings agree on (default 100)
  python tools/quest_xp_merge.py audit               -> scratch/xp/v###.txt: every settled level or XP that differs
                                                       from what the old page extractor read (wowhead/xp.json), and
                                                       every routed quest whose level changes while it gives XP
  python tools/quest_xp_merge.py online [--partial]  -> scratch/xp/online.json: the quests with no saved page, to read
                                                       twice on the live pages, and scratch/xp/online_###.txt: the
                                                       same as lists of ids and names for the live-page readers
                                                       (notes/quest_xp/ONLINE.md); only readings still missing

Files (notes/quest_xp/): a###.jsonl first reading, b###.jsonl second (blind) reading, n###.jsonl the notes a doubt
reader picked out for the judges, j###.jsonl judge rulings,
v###.jsonl audit rulings, o###.jsonl live-page readings. A quest's level and XP come from, in this order: its live-page
reading, its audit ruling, its judge ruling, the two readings when they agree. The old data is what the build used before the hand reading
(at OLD_REF): wowhead/xp.json, the page extractor's level and Gains XP for every saved page, and data/questdb_*.json,
the level and XP the addon used (the extractor's numbers, QuestieDB's XP table, estimates for the rest, a few hand
fixes).
"""
import glob, json, os, random, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import quest_xp_packets as qp

ROOT = qp.ROOT
NOTES = os.path.join(ROOT, 'notes', 'quest_xp')
SCR = os.path.join(ROOT, 'scratch', 'xp')
FROM = ('gains', 'none', 'nopage')
FIELDS = ('level', 'xp', 'from')
OLD_REF = '090582b'


def batches():
    return json.load(open(os.path.join(SCR, 'batches.json')))


def expected():
    """quest id -> its batch"""
    return {q: b['batch'] for b in batches() for q in b['quests']}


def problems(r):
    """what is wrong with one reading or ruling"""
    p = []
    lv, xp, fr = r.get('level'), r.get('xp'), r.get('from')
    if lv is not None and not (isinstance(lv, int) and 0 < lv <= 100): p.append(f'level {lv!r}')
    if fr not in FROM: p.append(f'from {fr!r}')
    elif fr == 'gains' and not (isinstance(xp, int) and xp > 0): p.append(f'gains with xp {xp!r}')
    elif fr == 'none' and xp != 0: p.append(f'none with xp {xp!r}')
    elif fr == 'nopage' and xp is not None: p.append(f'nopage with xp {xp!r}')
    if not isinstance(r.get('read'), str) or not r['read'].strip(): p.append('nothing in read')
    if r.get('comment') is not None and not isinstance(r['comment'], dict): p.append('comment is not an object')
    return p


def read_jsonl(path, want=None):
    """-> ({quest id: record}, problems); want: the quests the file must hold"""
    recs, probs, done = {}, [], False
    name = os.path.basename(path)
    for i, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.strip()
        if not line: continue
        try:
            r = json.loads(line)
        except ValueError as e:
            probs.append(f'{name}:{i} bad JSON ({e})'); continue
        if r.get('done'): done = True; continue
        q = str(r.get('q'))
        if q in recs: probs.append(f'{name}:{i} quest {q} twice')
        recs[q] = r
        probs += [f'{name} quest {q}: {p}' for p in problems(r)]
    if not done: probs.append(f'{name} not finished (no done line)')
    if want is not None:
        probs += [f'{name} quest {q} is not in this batch' for q in recs if q not in want]
        if done: probs += [f'{name} quest {q} missing' for q in want if q not in recs]
    return recs, probs


def readings(prefix):
    """every batch's reading with this prefix (a / b) -> {quest: record}, problems, batches without a file"""
    out, probs, absent = {}, [], []
    for b in batches():
        p = os.path.join(NOTES, f"{prefix}{b['batch']}.jsonl")
        if not os.path.exists(p): absent.append(b['batch']); continue
        recs, pr = read_jsonl(p, set(b['quests']))
        out.update(recs); probs += pr
    return out, probs, absent


def rulings(prefix):
    """judge / audit rulings / live checks: every <prefix>###.jsonl -> {quest: record} (later files win)"""
    out, probs = {}, []
    exp = expected()
    for p in sorted(glob.glob(os.path.join(NOTES, f'{prefix}[0-9][0-9][0-9].jsonl'))):
        recs, pr = read_jsonl(p)
        probs += pr
        for q, r in recs.items():
            if q not in exp and prefix != 'o': probs.append(f'{os.path.basename(p)} quest {q} is not one of ours'); continue
            out[q] = r
    return out, probs


def differ(r1, r2):
    return [f for f in FIELDS if r1.get(f) != r2.get(f)]


def online_readings():
    """every live-page reading: quest -> [(file, record)] in file order (a quest with no saved page is read twice)"""
    out = {}
    for p in sorted(glob.glob(os.path.join(NOTES, 'o[0-9][0-9][0-9].jsonl'))):
        for q, r in read_jsonl(p)[0].items(): out.setdefault(q, []).append((os.path.basename(p)[:-6], r))
    return out


def online_conflicts():
    """quests whose live-page readings disagree: settled by hand"""
    return {q: rs for q, rs in online_readings().items() if any(differ(rs[0][1], r) for _, r in rs[1:])}


def disagreements(A, B):
    return {q: differ(A[q], B[q]) for q in expected() if q in A and q in B and differ(A[q], B[q])}


def settled(audit=True, online=False):
    """quest -> (record its level and XP come from, how it was settled), quests not settled yet. audit=False: before
    the audit (the agreed reading or the judge's ruling); online=True: a live-page reading wins over everything, and the
    quests with no saved page are in too"""
    A, _, _ = readings('a')
    B, _, _ = readings('b')
    J, _ = rulings('j')
    V, _ = rulings('v') if audit else ({}, [])
    O, _ = rulings('o') if online else ({}, [])
    D = disagreements(A, B)
    out, open_ = {}, []
    for q in expected():
        if q in O: out[q] = (O[q], 'online')
        elif q in V: out[q] = (V[q], 'audit')
        elif q in J: out[q] = (J[q], 'judge')
        elif q in D: open_.append(q)
        elif q in A and q in B: out[q] = (A[q], 'both')
        else: open_.append(q)
    for q in O:
        if q not in out: out[q] = (O[q], 'online')
    return out, open_


def at_ref(path):
    return json.loads(subprocess.run(['git', '-C', ROOT, 'show', f'{OLD_REF}:{path}'], capture_output=True,
                                     check=True).stdout.decode('utf-8'))


def old_data():
    """-> (quest -> {'level', 'xp'} as the page extractor read the saved page: wowhead/xp.json 'level' and 'gain', the
    Gains line, 0 when it found none; quest -> {'level', 'xp', 'source', 'flags', 'dungeon'} the addon used:
    data/questdb_*.json), both at OLD_REF"""
    ext = {q: {'level': v.get('level'), 'xp': v.get('gain') or 0}
           for q, v in at_ref('wowhead/xp.json').items() if 'missing' not in v}
    used = {}
    for f in 'AH':
        for q, v in at_ref(f'data/questdb_{f}.json').items():
            x = v.get('xp') or {}
            used.setdefault(q, {'level': v.get('questLevel'), 'xp': x.get('base') or 0, 'source': x.get('source'),
                                'flags': v.get('flags') or {}, 'dungeon': v.get('dungeon')})
    return ext, used


def routable(u):
    """the addon's quest table kept it before (tools/build_nq.py quest_rows; dungeon quests count, as the dungeon
    guides use them)"""
    fl = u['flags']
    return not (fl.get('event') or fl.get('profession') or fl.get('repeatable') or fl.get('removed') or fl.get('pvp'))


def show_level(r):
    return f"{r.get('level')}  \"{r.get('levelRead')}\""


def show_xp(r):
    return f"{r.get('xp')} ({r.get('from')})  \"{r.get('read')}\""


def block(recs, marks):
    """recs: [(tag, record)] -> lines with each field per record; marks: the fields that differ"""
    L = []
    for f, show in (('level', show_level), ('xp', show_xp)):
        m = '!' if f in marks or (f == 'xp' and 'from' in marks) else ' '
        for i, (tag, r) in enumerate(recs):
            L.append(f" {m if i == 0 else ' '} {f if i == 0 else '':<6} {tag}: {show(r)}")
    for tag, r in recs:
        c = r.get('comment')
        if c: L.append(f"   2026 comment that {tag} reported: {c.get('xp')} XP on {c.get('date')}: \"{c.get('read')}\"")
    for tag, r in recs:
        for f in ('note', 'why', 'doubt'):
            if r.get(f): L.append(f"   {f} from {tag}: {r[f]}")
    return L


def write_packets(prefix, todo, label, lines, per_budget=150000, most=25):
    """packets scratch/xp/<prefix>###.txt for the quests in todo ({quest: (why it is here, fields to rule on)}) that no
    earlier packet holds: per quest why it is here, lines(q) (what was read so far), then the whole Wowhead page"""
    db = qp.load()
    mp = os.path.join(SCR, f'{prefix}_packets.json')
    before = json.load(open(mp)) if os.path.exists(mp) else []
    queued = {q for m in before for q in m['quests']}
    qs = sorted((q for q in todo if q not in queued), key=lambda k: (str(db[k].get('zone') or 'zzz'), int(k)))
    out, cur, size = [], [], 0
    for q in qs:
        n = len(qp.page(q).encode('utf-8'))
        if cur and (size + n > per_budget or len(cur) >= most): out.append(cur); cur, size = [], 0
        cur.append(q); size += n
    if cur: out.append(cur)
    meta = []
    for i, group in enumerate(out):
        name = f'{prefix}{len(before) + i:03d}'
        parts = []
        for q in group:
            v = db[q]
            parts.append('=' * 100 + f"\n### QUEST {q} \"{v['name']}\" ({v['_fac']}, zone {v.get('zone')})\n"
                         f'### Why it is here: {todo[q][0]}\n### {label} (a field marked ! differs)\n'
                         + '\n'.join(lines(q)) + f'\n### Wowhead page (wowhead/quests/{q}.txt)\n' + qp.wrap(qp.page(q)))
        parts.append('=' * 100 + f'\n### END OF PACKET {name}: {len(group)} quests\n')
        open(os.path.join(SCR, f'{name}.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(parts))
        meta.append({'packet': name, 'quests': {q: todo[q][1] for q in group}})
    json.dump(before + meta, open(mp, 'w'), indent=0)
    print(f'{len(qs)} quests in {len(out)} packets: ' + ' '.join(m['packet'] for m in meta))


def complete_readings():
    A, pa, xa = readings('a')
    B, pb, xb = readings('b')
    if pa or pb or xa or xb: sys.exit('the readings are not complete: run check')
    return A, B


def cmd_check():
    A, pa, xa = readings('a')
    B, pb, xb = readings('b')
    J, pj = rulings('j')
    V, pv = rulings('v')
    O, po = rulings('o')
    for p in pa + pb + pj + pv + po: print('  ' + p)
    for q, rs in online_conflicts().items():
        print(f'  quest {q}: the live-page readings disagree: ' + '; '.join(
            f"{f} level {r.get('level')} xp {r.get('xp')} ({r.get('from')})" for f, r in rs))
    exp = expected()
    print(f'{len(exp)} quests in {len(batches())} batches')
    print(f'first reading: {len(A)} quests, batches without a file: {len(xa)}' + (f' ({" ".join(xa[:60])})' if xa else ''))
    print(f'second reading: {len(B)} quests, batches without a file: {len(xb)}' + (f' ({" ".join(xb[:60])})' if xb else ''))
    D = disagreements(A, B)
    both = [q for q in exp if q in A and q in B]
    fields = {}
    for v in D.values():
        for f in v: fields[f] = fields.get(f, 0) + 1
    print(f'read twice: {len(both)} quests; disagree: {len(D)} {fields}; judged: {len(J)}; audited: {len(V)}; '
          f'checked online: {len(O)}')
    zero = [q for q in both if q not in D and A[q]['xp'] == 0]
    print(f'agreed no XP on the page: {len(zero)}; reported a 2026 comment: '
          f'{len([q for q in both if A[q].get("comment") or B[q].get("comment")])}')
    return not (pa or pb or pj or pv or po)


def noted(A, B):
    """the quests read twice where a reader left a note, in packet order (zone, then id)"""
    db = qp.load()
    return sorted((q for q in expected() if q in A and q in B and (A[q].get('note') or B[q].get('note'))),
                  key=lambda k: (str(db[k].get('zone') or 'zzz'), int(k)))


def cmd_doubts(per_budget=110000):
    """doubt packets scratch/xp/n###.txt: every quest a reader left a note on, with the two readings and their notes
    (no page). The doubt readers (notes/quest_xp/DOUBTS.md) pick out the notes that cast doubt on the level or the XP;
    those quests go to the judges."""
    A, B = complete_readings()
    db = qp.load()
    out, cur, size = [], [], 0
    for q in noted(A, B):
        v = db[q]
        text = ('=' * 60 + f"\n### QUEST {q} \"{v['name']}\" ({v['_fac']}, zone {v.get('zone')})\n"
                + '\n'.join(block([('reading 1', A[q]), ('reading 2', B[q])], differ(A[q], B[q]))) + '\n')
        n = len(text.encode('utf-8'))
        if cur and size + n > per_budget: out.append(cur); cur, size = [], 0
        cur.append((q, text)); size += n
    if cur: out.append(cur)
    meta = []
    for i, group in enumerate(out):
        name = f'n{i:03d}'
        open(os.path.join(SCR, f'{name}.txt'), 'w', encoding='utf-8', newline='\n').write(
            ''.join(t for _, t in group) + '=' * 60 + f'\n### END OF PACKET {name}: {len(group)} quests\n')
        meta.append({'packet': name, 'quests': [q for q, _ in group]})
    json.dump(meta, open(os.path.join(SCR, 'n_packets.json'), 'w'), indent=0)
    print(f'{sum(len(g) for g in out)} quests with a note in {len(out)} packets: ' + ' '.join(m['packet'] for m in meta))


def doubts():
    """the doubt readers' picks: quest -> why a judge should read it; problems (a file missing, unfinished, a quest
    that is not in its packet)"""
    mp = os.path.join(SCR, 'n_packets.json')
    if not os.path.exists(mp): return {}, ['no doubt packets yet: run doubts']
    out, probs = {}, []
    for m in json.load(open(mp)):
        p = os.path.join(NOTES, f"{m['packet']}.jsonl")
        if not os.path.exists(p): probs.append(f"{m['packet']}.jsonl missing"); continue
        want, done = set(m['quests']), None
        for i, line in enumerate(open(p, encoding='utf-8'), 1):
            line = line.strip()
            if not line: continue
            try:
                r = json.loads(line)
            except ValueError as e:
                probs.append(f"{m['packet']}.jsonl:{i} bad JSON ({e})"); continue
            if r.get('done'): done = r.get('quests'); continue
            q = str(r.get('q'))
            if q not in want: probs.append(f"{m['packet']}.jsonl:{i} quest {q} is not in this packet")
            elif not isinstance(r.get('why'), str) or not r['why'].strip(): probs.append(f"{m['packet']}.jsonl:{i} no why")
            else: out[q] = r['why']
        if done is None: probs.append(f"{m['packet']}.jsonl not finished (no done line)")
        elif done != len(want): probs.append(f"{m['packet']}.jsonl done line says {done} quests, the packet has {len(want)}")
    return out, probs


def cmd_judge(n_sample, seed=1):
    """judge packets: the disagreements, the reported 2026 comments, the notes the doubt readers picked out, and a
    random sample of agreed quests"""
    A, B = complete_readings()
    N, pn = doubts()
    if pn: sys.exit('the doubt readings are not complete:\n  ' + '\n  '.join(pn))
    D = disagreements(A, B)
    todo = {q: ('the two readings disagree', f) for q, f in D.items()}
    for q in expected():
        if q not in todo and (A[q].get('comment') or B[q].get('comment')):
            todo[q] = ('a reader reported a 2026 comment that gives another XP', [])
    for q, why in N.items():
        if q not in todo: todo[q] = ('a note casts doubt on the reading: ' + why, [])
        else: todo[q] = (todo[q][0] + '; a note casts doubt on the reading: ' + why, todo[q][1])
    agreed = sorted((q for q in expected() if q not in todo), key=int)
    rng = random.Random(seed)
    zero = [q for q in agreed if A[q]['xp'] == 0]
    some = [q for q in agreed if A[q]['xp']]
    k0 = min(len(zero), n_sample // 4)
    for q in rng.sample(zero, k0) + rng.sample(some, min(len(some), n_sample - k0)):
        todo[q] = ('a check of a quest the two readings agree on', [])
    write_packets('j', todo, 'Two independent readings',
                  lambda q: block([('reading 1', A[q]), ('reading 2', B[q])], todo[q][1]))


def cmd_audit():
    """audit packets: every settled level or XP that differs from what the page extractor read, and every quest the
    addon routes whose level changes while it still gives XP. (Routable quests whose XP becomes 0 are checked on the
    live page instead: cmd_online. XP that only rounds differently, the page's Gains number against the addon's
    hidden XP times the dungeon multiplier, is left to the judges' sample.)"""
    out, open_ = settled(audit=False)
    if open_: sys.exit(f'{len(open_)} quests not settled yet (first: {open_[:20]})')
    ext, used = old_data()
    todo = {}
    for q, (r, how) in out.items():
        e, u = ext.get(q), used.get(q)
        if e is None: continue   # the extractor found no page: the live check covers it
        f = [k for k in ('level', 'xp') if r.get(k) != e.get(k)]
        if f: todo[q] = ('the hand-read ' + ' and '.join(f) + ' differ from what the old page extractor read', f)
        elif (u and routable(u) and r.get('xp') and r.get('level') is not None and u.get('level') is not None
              and r['level'] != u['level']):
            todo[q] = (f"the hand-read level differs from the level the addon used ({u['level']})", ['level'])

    def lines(q):
        r, how = out[q]
        e, u = ext[q], used.get(q) or {}
        L = block([('hand-read', r)], todo[q][1])
        L.append(f"   old: the page extractor read level {e['level']}, Gains XP {e['xp']} (0: no experience line found); "
                 f"the addon used level {u.get('level')}, XP {u.get('xp')} (source: {u.get('source')})")
        L.append('   hand-read by: ' + {'both': 'two blind readers, who agreed',
                                         'judge': 'a judge (the two blind readers disagreed, or a check)'}[how])
        return L
    write_packets('v', todo, 'Hand-read and old values', lines)


def cmd_online(per_list=25, partial=False):
    """the quests to read on the live Wowhead pages: the quests with no saved page, twice. The readers' lists
    (online_###.txt) hold only each quest's id and name, so that the live page is read blind. A quest already read on
    the live page or already on a list is not listed again; run it only while no live-page reader is at work.
    (December 2026: the routed quests whose XP becomes 0 and the judges' doubts were meant for the live pages too, but
    Wowhead blocks automated readers after a few pages, and the live page shows Wowhead's same data as the saved one:
    the doubts stay in the table, notes/quest_xp/README.md.)"""
    out, open_ = settled()
    if open_ and not partial: sys.exit(f'{len(open_)} quests not settled yet (first: {open_[:20]})')
    O, _ = rulings('o')
    db = qp.load()
    exp = expected()
    todo = {}
    for q in db:
        if q not in exp: todo[q] = 'no saved page: read twice on the live page'
    mp = os.path.join(SCR, 'online_lists.json')
    before = json.load(open(mp)) if os.path.exists(mp) else []
    # a quest needs one live reading (two with no saved page): count the readings written, in any o###.jsonl, and the
    # lists whose reader has not written its file yet; a list whose reader stopped early (a blocked page) leaves its
    # unread quests to be listed again
    have = {os.path.basename(p)[:-6] for p in glob.glob(os.path.join(NOTES, 'o[0-9][0-9][0-9].jsonl'))}
    listed, pending = {}, {}
    for m in before:
        for q in m['quests']:
            listed[q] = listed.get(q, 0) + 1
            if 'o' + m['list'][len('online_'):] not in have: pending[q] = pending.get(q, 0) + 1
    nread = {q: len(rs) for q, rs in online_readings().items()}
    rp = os.path.join(SCR, 'online.json')
    rows = {r['q']: r for r in (json.load(open(rp, encoding='utf-8')) if os.path.exists(rp) else [])}
    new, again = [], []
    for q, w in sorted(todo.items(), key=lambda t: int(t[0])):
        need = (1 if q in exp else 2) - nread.get(q, 0) - pending.get(q, 0)
        if need <= 0: continue
        rows[q] = {'q': q, 'name': db[q]['name'], 'why': w,
                   'saved': {k: out[q][0].get(k) for k in ('level', 'xp', 'from', 'read')} if q in out else None}
        new.append(q)
        if need > 1: again.append(q)
    # a quest read twice goes on two different lists: its second time on the last list, or on a list of its own
    if again and len(new) <= per_list: new += [None] * (per_list - len(new))
    new += again
    meta = []
    for i in range(0, len(new), per_list):
        name = f'online_{len(before) + i // per_list:03d}'
        group = [q for q in new[i:i + per_list] if q is not None]
        open(os.path.join(SCR, f'{name}.txt'), 'w', encoding='utf-8', newline='\n').write(
            ''.join(f"{q}\t{db[q]['name']}\n" for q in group))
        meta.append({'list': name, 'quests': group})
    json.dump(before + meta, open(mp, 'w'), indent=0)
    json.dump(sorted(rows.values(), key=lambda r: int(r['q'])), open(rp, 'w', encoding='utf-8'), indent=0)
    print(f'{len([q for q in new if q is not None])} quests to read on the live pages in {len(meta)} lists: '
          + ' '.join(m['list'] for m in meta) + f' (already read online: {len(O)}, listed before: {len(listed)})')

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check': sys.exit(0 if cmd_check() else 1)
    elif cmd == 'doubts': cmd_doubts()
    elif cmd == 'judge': cmd_judge(int(sys.argv[sys.argv.index('--sample') + 1]) if '--sample' in sys.argv else 100)
    elif cmd == 'audit': cmd_audit()
    elif cmd == 'online': cmd_online(partial='--partial' in sys.argv)
    else: sys.exit(__doc__)
