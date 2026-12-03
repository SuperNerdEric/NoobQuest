"""Build the cached guide routes with the addon's own Lua router (nq_src/Simulate.lua -> Router.lua), one process per
route on every core. A thin wrapper: it loads the Lua into LuaJIT (lupa), stubs the few WoW calls the router touches
at load time, calls NoobQuest.Sim.Build and writes data/route_<F>_<race>[_D].json (rows in the addon's NQ.Route
format). No routing logic lives here. Then python -I build_nq.py packs them into Data/Route_*.lua.

Usage: python -I build_routes.py [--lns 30] [--jobs N] [--only Orc,Human] [--no-dungeons | --dungeons-only] [--to 60]
       [--suffix _try] [--debug]   (--suffix writes experiment files build_nq.py ignores; --debug prints the router's [route] lines)
       [--variant NAME]   (a planner variant as tools/bench_router.py names them, e.g. wK+warm+minVs57: test builds only)
"""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'nq_src')
DATA = os.path.join(ROOT, 'NoobQuest', 'Data')    # quest / world tables built by build_nq.py
RACES = [('H', 'Orc'), ('H', 'Troll'), ('H', 'Undead'), ('H', 'Tauren'), ('H', 'SkyborneH'),
         ('A', 'Human'), ('A', 'Dwarf'), ('A', 'Gnome'), ('A', 'NightElf'), ('A', 'SkyborneA')]

STUBS = r'''
local function frameObj()
  local f = {}
  setmetatable(f, {__index = function() return function() end end})
  return f
end
function CreateFrame() return frameObj() end
C_Timer = {After = function() end, NewTicker = function() return {Cancel = function() end} end}
function GetTime() return 0 end
-- the client's map -> world call, for the one map our data has no bounds for: Shen'dralas (2652), approximated from
-- the nav addon's zone box (x -3200..-2112, y 256..1600) as tools/test_nq.py does
function CreateVector2D(x, y) return {x = x, y = y} end
C_Map = {GetWorldPosFromMapPos = function(map, v)
  if map == 2652 then return 1, {GetXY = function() return -2112 - v.y * 1088, 1600 - v.x * 1344 end} end
end}
'''


def to_py(v):
    """a Lua row -> list (holes as 0, nested tables as lists)"""
    if hasattr(v, 'keys'):
        keys = list(v.keys())
        if keys and all(isinstance(k, int) for k in keys):
            out = [0] * max(keys)
            for k in keys: out[k - 1] = to_py(v[k])
            return out
        return {str(k): to_py(v[k]) for k in keys}
    return v


def sources(fac):
    """the Lua the builder runs, read once up front (a build_nq.py run meanwhile rewrites NoobQuest/Data)"""
    out = [open(os.path.join(DATA, f), encoding='utf-8').read() for f in ('World.lua', f'Quests_{fac}.lua', 'Notes.lua', 'Walks.lua')
           if os.path.exists(os.path.join(DATA, f))]
    return out + [open(os.path.join(SRC, f), encoding='utf-8').read()
                  for f in ('Data.lua', 'Core.lua', 'Travel.lua', 'Router.lua', 'Simulate.lua')]


def build(job):
    fac, race, dungeons, lns, to, debug, code, var = job
    from lupa import luajit21
    L = luajit21.LuaRuntime(unpack_returned_tuples=True)
    L.execute(STUBS)
    for c in code: L.execute(c)
    if var:   # a planner variant (tools/bench_router.py): its Lua, R.X switches; its settings go in opts.db
        for c in var['lua']: L.execute(c)
        X = L.eval('NoobQuest.Router.X')
        for k, v in var['x'].items(): X[k] = v
    tag = f"{race}{'_D' if dungeons else ''}"
    logs = []
    opts = L.table_from({'faction': 'Horde' if fac == 'H' else 'Alliance', 'race': race, 'dungeons': dungeons, 'lns': lns,
                         'toLevel': to, 'seed': sum(map(ord, tag)), 'debug': debug,
                         'log': lambda m: logs.append(m), **({'db': L.table_from(var['db'])} if var and var['db'] else {})})
    if debug: L.globals().print = lambda *a: print(tag, *a, flush=True)
    t0 = time.time()
    rows, summary = L.eval('NoobQuest.Sim.Build')(opts)
    times = L.eval('NoobQuest.Sim.times')
    walks = to_py(L.eval('NoobQuest.Travel.stats'))
    rows = [to_py(rows[i]) for i in range(1, len(rows) + 1)]
    out = {'faction': fac, 'race': race, 'class': 'Warrior', 'dungeons': dungeons, 'toLevel': to, 'builder': 'nq_src/Simulate.lua',
           **{k: to_py(summary[k]) for k in summary.keys()}, 'cpu': round(time.time() - t0, 1), 'walks': walks,
           'rows': rows, 't': [round(times[i] / 60, 1) for i in range(1, len(rows) + 1)]}
    return tag, out


def walk_share(w):
    """how the travel model answered the distinct walks it was asked (nq_src/Travel.lua T.stats)"""
    n = sum(w.values()) or 1
    return ' '.join(f"{k} {100 * w.get(k, 0) / n:.0f}%" for k in ('exact', 'anchors', 'snapped', 'network', 'formula'))


def main():
    args = sys.argv[1:]
    def opt(name, d): return args[args.index(name) + 1] if name in args else d
    lns, jobs_n, to = int(opt('--lns', 30)), int(opt('--jobs', os.cpu_count() or 4)), float(opt('--to', 60))
    only = [x for x in opt('--only', '').split(',') if x]
    suffix, debug = opt('--suffix', ''), '--debug' in args
    var = None
    if opt('--variant', ''):
        sys.path.insert(0, HERE)
        import bench_router
        var = bench_router.variant(opt('--variant', ''))
    variants = [False] if '--no-dungeons' in args else [True] if '--dungeons-only' in args else [False, True]
    # dungeon routes plan two alternatives per window: start them first so they do not finish last
    code = {f: sources(f) for f in ('H', 'A')}
    jobs = [(f, r, d, lns, to, debug, code[f], var) for d in reversed(variants) for f, r in RACES if not only or r in only]
    print(f'{len(jobs)} routes, {jobs_n} at a time, ruin-and-recreate {lns} per plan', flush=True)
    t0, failed = time.time(), False
    with ProcessPoolExecutor(jobs_n) as ex:
        futs = {ex.submit(build, j): j for j in jobs}
        for fu in as_completed(futs):
            j = futs[fu]
            try:
                tag, out = fu.result()
            except Exception as e:
                print(f'{j[1]}{"_D" if j[2] else ""}: FAILED {e}', flush=True); failed = True; continue
            path = os.path.join(ROOT, 'data', f"route_{j[0]}_{tag}{suffix}.json")
            json.dump(out, open(path, 'w'), separators=(',', ':'))
            print(f"{tag:12s} level {out['level']:.2f} in {out['hours']:.1f} h, {out['quests']} quests, grind {out['grindMinutes']:.0f} min, "
                  f"{out['windows']} plans, ruin-and-recreate kept {out['lnsKept']} of {out['lnsTried']}, cpu {out['cpu']:.0f}s, "
                  f"walks {walk_share(out['walks'])}", flush=True)
    print(f'done in {(time.time() - t0) / 60:.1f} min')
    if failed: sys.exit(1)


if __name__ == '__main__':
    main()
