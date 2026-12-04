"""Repaired guide route vs fresh greedy, on characters who followed the guide but not perfectly.

Each scenario: a character who followed data/route_<F>_<race>.json up to level X, skipping a share of its quests at
random (seeded, reproducible), standing where the guide is at that point. Runs test_nq.py on it and prints the
router's [route] debug lines: what the repair kept and dropped, both plans' projected XP, and which one was picked.
Fails if the live plan has an accept that is not offered at its point.

Usage: python -I test_repair.py                     (the default scenarios)
       python -I test_repair.py H Orc 12 0.15       (one: faction race level skipShare)
"""
import json, os, random, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT = [('H', 'Orc', 12, 0.0), ('H', 'Orc', 12, 0.15), ('H', 'Orc', 20, 0.4), ('H', 'Undead', 15, 0.15),
           ('A', 'Human', 25, 0.15), ('H', 'Tauren', 30, 0.3), ('A', 'Dwarf', 18, 0.0), ('H', 'Troll', 35, 0.1)]


def scenario(fac, race, X, skip):
    R = json.load(open(os.path.join(ROOT, 'data', f'route_{fac}_{race}.json')))
    rng = random.Random(f'{race}{X}{skip}')
    done, last = [], None
    for s in R['rows']:   # NQ.Route rows: [1] step code (3 = turn-in), [2] quest, [3..5] uiMap x y, [6] level
        if s[5] >= X: break
        if s[0] == 3 and rng.random() >= skip: done.append(s[1])
        if s[2]: last = {'uiMap': s[2], 'x': s[3], 'y': s[4]}
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as fh:
        fh.write(' '.join(map(str, done)))
    try:
        out = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'test_nq.py'), race, str(X), str(last['uiMap']),
                              str(last['x']), str(last['y']), '--completed', '@' + fh.name],
                             capture_output=True, text=True, cwd=HERE).stdout
    finally:
        os.unlink(fh.name)
    print(f'== {race} level {X}, followed the guide skipping {int(skip * 100)}% ({len(done)} quests done)')
    ok, picked = True, None
    for l in out.splitlines():
        if '[route]|r ' in l and 'planning at' not in l:
            msg = l.split('[route]|r ', 1)[1].replace('|cff33ff33', '').replace('|r', '')
            print('   ' + msg)
            if msg.startswith('picked'): picked = msg.split(':')[0][len('picked '):]
        if 'accepts not offered:' in l and not l.rstrip().endswith('none'):
            print('   ' + l); ok = False
    return ok, picked


if __name__ == '__main__':
    runs = [(sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))] if len(sys.argv) > 4 else DEFAULT
    res = [scenario(*r) for r in runs]
    print('picked:', ', '.join(f'{r[1]} {r[2]:g}: {p}' for r, (_, p) in zip(runs, res)))
    if not all(ok for ok, _ in res): sys.exit(1)
