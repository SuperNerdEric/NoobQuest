"""Build the "Zone by zone" zone routes: for each race the fewest zone visits from 1 to 60 (nq_src/Simulate.lua
S.ZoneSearch with the addon's own zone plan), one process per race. Writes data/zones_<F>_<race>.json, which
python -I build_nq.py packs into Data/Zones_<F>_<race>.lua. Like the guides, built on GitHub Actions
(.github/workflows/zones.yml), not on the dev machine.

Usage: python -I build_zone_routes.py [--only Orc,Human] [--to 60] [--beam 6] [--width 8] [--iters 8] [--gap 1] [--jobs N]
       [--db '{"includeElite": true}']   (setting overrides: experiments)
       [--suffix _try]   (--suffix writes experiment files build_nq.py ignores)
"""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_routes import STUBS, RACES, ROOT, to_py, sources   # noqa: E402


def build(job):
    fac, race, to, beam, width, iters, gap, db, code = job
    from lupa import luajit21
    L = luajit21.LuaRuntime(unpack_returned_tuples=True)
    L.execute(STUBS)
    for c in code: L.execute(c)
    t0 = time.time()
    opts = L.table_from({'faction': 'Horde' if fac == 'H' else 'Alliance', 'race': race, 'toLevel': to, 'beam': beam,
                         'width': width, 'iters': iters, 'grindGap': gap, 'seed': sum(map(ord, race)),
                         **({'db': L.table_from(db)} if db else {}),
                         'debugGrind': os.environ.get('ZS_DEBUG') == '1', 'log': lambda m: print(f'{race}: {m}', flush=True)})
    path, summary = L.eval('NoobQuest.Sim.ZoneSearch')(opts)
    visits = [to_py(path[i]) for i in range(1, len(path) + 1)]
    return {'faction': fac, 'race': race, 'toLevel': to, 'beam': beam, 'width': width, 'iters': iters, 'grindGap': gap, 'db': db,
            'builder': 'nq_src/Simulate.lua S.ZoneSearch', **{k: to_py(summary[k]) for k in summary.keys()},
            'cpu': round(time.time() - t0, 1), 'visits': visits}


def main():
    a = sys.argv[1:]
    def arg(name, d):
        return a[a.index(name) + 1] if name in a else d
    only = set(arg('--only', '').split(',')) - {''}
    to, beam, width, iters = float(arg('--to', 60)), int(arg('--beam', 6)), int(arg('--width', 8)), int(arg('--iters', 8))
    jobs, suffix, gap = int(arg('--jobs', os.cpu_count() or 1)), arg('--suffix', ''), float(arg('--gap', 1))
    races = [(f, r) for f, r in RACES if not only or r in only]
    db = json.loads(arg('--db', '{}'))
    work = [(f, r, to, beam, width, iters, gap, db, sources(f)) for f, r in races]
    with ProcessPoolExecutor(max_workers=max(1, min(jobs, len(work)))) as ex:
        futs = {ex.submit(build, w): w for w in work}
        for fu in as_completed(futs):
            out = fu.result()
            p = os.path.join(ROOT, 'data', f"zones_{out['faction']}_{out['race']}{suffix}.json")
            json.dump(out, open(p, 'w'), indent=1)
            print(f"{out['race']}: {out['nvisits']} visits, {out['hours']:.1f} h, level {out['level']:.2f} "
                  f"(grinding {out['grindHours']:.1f} h), cpu {out['cpu']:.0f} s -> {os.path.basename(p)}", flush=True)
            for v in out['visits']:
                print(f"  {v['name']:<24} {v['from']:5.2f} -> {v['to']:5.2f}  {v['quests']:3d} quests  {v['minutes']:4d} min  (grinding {v.get('grindMinutes', 0)})")


if __name__ == '__main__':
    main()
