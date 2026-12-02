"""Rebuild every cached guide route (data/route_<F>_<race>[_D].json) with tools/router.py, one process per route, on
all CPU cores. Each route runs ruin-and-recreate (--lns N iterations per planning window) on top of the greedy plan.

Usage: python -I build_routes.py [--lns 60] [--jobs N] [--only Orc,Human] [--no-dungeons] [--suffix _try] [-- extra router args]
Then: python -I build_eq.py (writes Data/Route_*.lua into the addon). --suffix writes experiment files that
build_eq.py ignores, so they can be compared before replacing the real routes.
"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
RACES = [('H', 'Orc'), ('H', 'Troll'), ('H', 'Undead'), ('H', 'Tauren'), ('H', 'SkyborneH'),
         ('A', 'Human'), ('A', 'Dwarf'), ('A', 'Gnome'), ('A', 'NightElf'), ('A', 'SkyborneA')]

args = sys.argv[1:]
extra = []
if '--' in args:
    extra = args[args.index('--') + 1:]; args = args[:args.index('--')]
def opt(name, d):
    return args[args.index(name) + 1] if name in args else d
LNS = opt('--lns', '60')
JOBS = int(opt('--jobs', os.cpu_count() or 4))
ONLY = [x for x in opt('--only', '').split(',') if x]
SUFFIX = opt('--suffix', '')
VARIANTS = [False] if '--no-dungeons' in args else [False, True]

jobs = [(f, r, d) for f, r in RACES for d in VARIANTS if not ONLY or r in ONLY]


def run(job):
    f, r, d = job
    cmd = [sys.executable, '-I', os.path.join(HERE, 'router.py'), f, r, '--to', '60', '--lns', LNS] + (['--dungeons'] if d else [])
    if SUFFIX: cmd += ['--out-suffix', SUFFIX]
    t0 = time.time()
    p = subprocess.run(cmd + extra, capture_output=True, text=True, cwd=HERE)
    lines = [l for l in p.stdout.splitlines() if l.startswith(('reached', 'ruin-and-recreate'))]
    tag = f"{r}{'_D' if d else ''}"
    if p.returncode:
        return f'{tag:12s} FAILED ({p.returncode}): {p.stderr.strip().splitlines()[-1] if p.stderr.strip() else ""}'
    return f'{tag:12s} {time.time() - t0:5.0f}s  ' + ' | '.join(lines)


print(f'{len(jobs)} routes, {JOBS} at a time, ruin-and-recreate {LNS} iterations per window', flush=True)
t0 = time.time()
with ThreadPoolExecutor(JOBS) as ex:
    for line in ex.map(run, jobs):
        print(line, flush=True)
print(f'done in {(time.time() - t0) / 60:.1f} min')
