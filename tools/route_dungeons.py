"""Build the dungeon-variant cached route (data/route_<fac>_<race>_D.json) and check its dungeon choices.

The planner is greedy: a run that looks good locally can cost time over 1-60. So: build with dungeons, then for each
dungeon the route uses, rebuild without it; keep the faster route; repeat until no exclusion helps. Excluding every
dungeon reproduces the plain route, so the result is never slower than routing without dungeons.
Usage: python -I route_dungeons.py H Orc
"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fac, race = sys.argv[1], sys.argv[2]
ROUTER = os.path.join(ROOT, 'tools', 'router.py')


def run(excl, suffix):
    cmd = [sys.executable, '-I', ROUTER, fac, race, '--to', '60', '--dungeons', '--out-suffix', suffix]
    if excl: cmd += ['--exclude-dungeons', ','.join(map(str, sorted(excl)))]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    path = os.path.join(ROOT, 'data', f'route_{fac}_{race}_D{suffix}.json')
    r = json.load(open(path))
    return r, path


best_ex = set()
best, best_path = run(best_ex, '')
log = [(sorted(best_ex), best['hours'])]
improved = True
while improved:
    improved = False
    used = sorted({s['id'] for s in best['steps'] if s['type'] == 'dungeon'})
    for did in used:
        r, path = run(best_ex | {did}, '_try')
        log.append((sorted(best_ex | {did}), r['hours']))
        if r['hours'] < best['hours'] - 0.05:
            best, best_ex, improved = r, best_ex | {did}, True
            os.replace(path, best_path)
            break
try: os.remove(os.path.join(ROOT, 'data', f'route_{fac}_{race}_D_try.json'))
except OSError: pass
# the plain route (no dungeon quests in the pool at all) is a candidate too: excluding every dungeon is not quite the
# same, because dungeon quests still take shortlist places while planning
plain_path = os.path.join(ROOT, 'data', f'route_{fac}_{race}.json')
if os.path.exists(plain_path):
    plain = json.load(open(plain_path))
    log.append(('no dungeon quests', plain['hours']))
    if plain['hours'] < best['hours'] - 0.05:
        best, best_ex = dict(plain, dungeons=True), {'all'}
best['excludedDungeons'] = sorted(map(str, best_ex)); best['dungeonSearch'] = log
json.dump(best, open(best_path, 'w'), indent=0)
runs = [(s['name'], round(s['level'], 1), len(s['quests'])) for s in best['steps'] if s['type'] == 'dungeon']
print(f"{fac} {race}: {best['hours']} h, excluded {sorted(map(str, best_ex))}, runs {runs}; tried {log}")
