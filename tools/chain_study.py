"""Quest chain study (data for planning, not a planner change): which chains are worth planning around, all the way to 60.

For every quest chain (quests joined by prerequisites) of every race, from static data only:
  - each step's level (the earliest level the router's rules allow it: R.Window), its XP there (quest + kills), and its
    time (work at its stops + travel between them + travel from the step before it: prerequisite turn-in -> pickup)
  - a revisit charge when a step opens more than REVISIT_GAP levels after the step before it (you leave and come back)
  - the reference: the median XP/h of standalone quests (same time model, no approach walk) whose level is within 1
  - worked backwards from the chain's last quests: surplus(step) = its XP - reference XP/h x its time, and
    worth(step) = surplus(step) + the positive worth of the steps it opens. A step is worth planning around when
    worth > 0; a chain is "do" when its first steps are, "stop at" when only a head of it is, "skip" otherwise.
    Steps of a skipped chain can still be done one by one when they pay on their own (the router decides that live).
  - with --journeys DIR (a benchmark run's base results with turn-ins): how many steps of each chain the whole 1-60
    journeys actually did

Runs in CI (.github/workflows/experiments.yml, leaderboard job). Writes chains.md and chain_verdicts.json
({"H": {"skip": [quest ids], "stopAfter": {...}}, "A": ...}): the input of the chainSkip planner variant.

Usage: python -I chain_study.py --root CHECKOUT [--journeys DIR] [--out chains.md] [--json chain_verdicts.json]
"""
import json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bench_router as B   # noqa: E402  (the same Lua loading as the benchmark)

REVISIT_GAP = 3        # levels between two steps of a chain that mean leaving and coming back
REVISIT_SECONDS = 600  # charge for coming back (a flight and a walk, roughly)

STUDY = r'''
local NQ = NoobQuest
local R, T, F = NQ.Router, NQ.Travel, NQ.F
local rules = R.Ladder()[1]
local out = {}
local function ok(p) return p and p[1] and p[1] >= 0 end
for id, q in pairs(NQ.Q) do
  if R.Usable(q) and not R.DungeonOf(q) then
    local lo = R.Window(q, rules)
    local stops = R.QuestStops(id, q, false, false, R.W(q[F.S]))
    local t, prev, good = 0, nil, lo ~= nil
    for _, st in ipairs(stops) do
      if not ok(st[3]) then good = false; break end
      if prev then t = t + T.SecondsAt(prev, st[3], lo) end
      t = t + st[4]; prev = st[3]
    end
    if good and #stops > 0 then
      local L = math.floor(lo)
      local ql = q[F.QL] > 0 and q[F.QL] or L
      local xp = NQ.QuestXP(L, ql, q[F.XP], NQ.db.restBonus)
      for _, k in ipairs(q[F.KILLS] or {}) do xp = xp + k[1] * NQ.MobXP(L, k[2]) end
      local pre = {}
      for _, p in ipairs(q[F.PREALL] or {}) do pre[#pre + 1] = p end
      for _, p in ipairs(q[F.PREANY] or {}) do pre[#pre + 1] = p end
      out[id] = { name = q[F.NAME], lo = lo, ql = ql, xp = xp, t = t, pre = pre,
                  first = stops[1][3], last = stops[#stops][3] }
    end
  end
end
-- travel from each prerequisite's turn-in to this quest's first stop
for id, e in pairs(out) do
  e.link = {}
  for _, p in ipairs(e.pre) do
    local pe = out[p]
    if pe then e.link[p] = T.SecondsAt(pe.last, e.first, e.lo) end
  end
end
return out
'''


def study_race(root, fac, race):
    import lupa
    L = lupa.luajit21.LuaRuntime(unpack_returned_tuples=True)
    L.execute(B.STUBS)
    for c in B.sources(root, fac, os.path.join(root, 'nq_src', 'Simulate.lua')): L.execute(c)
    # set up a fresh character (the build stops at once: already at its level)
    L.eval('NoobQuest.Sim.Build')(L.table_from({'faction': 'Horde' if fac == 'H' else 'Alliance', 'race': race,
                                                 'toLevel': 1, 'useCached': False}))
    raw = L.execute(STUDY)
    qs = {}
    for id_ in raw:
        e = raw[id_]
        qs[int(id_)] = {'name': e['name'], 'lo': float(e['lo']), 'ql': int(e['ql']), 'xp': float(e['xp']),
                        't': float(e['t']), 'pre': [int(e['pre'][k]) for k in e['pre']],
                        'link': {int(p): float(e['link'][p]) for p in e['link']}}
    return qs


def chains_of(qs):
    """weakly connected groups of 2+ quests joined by prerequisites, each with its steps' children"""
    kids = {i: [] for i in qs}
    for i, e in qs.items():
        for p in e['pre']:
            if p in qs: kids[p].append(i)
    seen, out = set(), []
    for i in qs:
        if i in seen or not (kids[i] or any(p in qs for p in qs[i]['pre'])): continue
        comp, stack = set(), [i]
        while stack:
            x = stack.pop()
            if x in comp: continue
            comp.add(x)
            stack += kids[x] + [p for p in qs[x]['pre'] if p in qs]
        seen |= comp
        if len(comp) >= 2: out.append(comp)
    return out, kids


def ref_rates(qs):
    """median standalone XP/h of quests whose level is within 1 of each level"""
    rates = [(e['lo'], 3600 * e['xp'] / max(e['t'], 30)) for e in qs.values()]
    ref = {}
    for L in range(1, 61):
        r = [x for lo, x in rates if abs(lo - L) <= 1]
        ref[L] = statistics.median(r) if r else None
    known = [L for L in ref if ref[L] is not None]
    for L in range(1, 61):   # fill gaps from the nearest level that has quests
        if ref[L] is None: ref[L] = ref[min(known, key=lambda k: abs(k - L))]
    return ref


def judge(comp, qs, kids, ref):
    """the backward pass over one chain: per step its time (with link and revisit), surplus and worth"""
    info = {}
    for i in comp:
        e = qs[i]
        link = max([e['link'].get(p, 0) for p in e['pre'] if p in comp] or [0])
        gap = max([e['lo'] - qs[p]['lo'] for p in e['pre'] if p in comp] or [0])
        t = e['t'] + link + (REVISIT_SECONDS if gap > REVISIT_GAP else 0)
        r = ref[max(1, min(60, int(e['lo'])))]
        info[i] = {'t': t, 'surplus': e['xp'] - r * t / 3600, 'revisit': gap > REVISIT_GAP, 'rate': 3600 * e['xp'] / max(t, 30),
                   'ref': r}
    worth = {}

    def w(i, depth=0):
        if i in worth: return worth[i]
        if depth > 60: return 0.0
        v = info[i]['surplus'] + sum(max(0.0, w(k, depth + 1)) for k in kids[i] if k in comp)
        worth[i] = v
        return v
    for i in comp: w(i)
    roots = [i for i in comp if not any(p in comp for p in qs[i]['pre'])]
    return info, worth, roots


def journey_steps(d):
    """quest ids each base journey turned in (from the benchmark's per-state results)"""
    out = {}
    for r in B.load(d).values():
        if 'error' not in r and r.get('turnins'): out[r['id']] = {t[0] for t in r['turnins']}
    return out


def main(args):
    def opt(name, d=None): return args[args.index(name) + 1] if name in args else d
    root = os.path.abspath(opt('--root', B.ROOT))
    jdone = journey_steps(opt('--journeys')) if opt('--journeys') else {}
    verdicts, lines, allrows = {}, [], []
    for fac in ('H', 'A'):
        races = [r for f, r in B.JOURNEYS if f == fac]
        merged, refs = {}, {}
        for race in races:
            qs = study_race(root, fac, race)
            ref = ref_rates(qs)
            refs[race] = ref
            comps, kids = chains_of(qs)
            for comp in comps:
                info, worth, roots = judge(comp, qs, kids, ref)
                key = min(comp)
                if key in merged: continue   # the same chain from another race of the faction
                order = sorted(comp, key=lambda i: (qs[i]['lo'], i))
                jkey = [j for j in jdone if j.split('-')[1].split('_')[0] in races]
                did = {j: sum(1 for i in comp if i in jdone[j]) for j in jkey}
                merged[key] = {'fac': fac, 'race': race, 'n': len(comp), 'roots': roots, 'order': order,
                               'lo': qs[order[0]]['lo'], 'hi': qs[order[-1]]['lo'],
                               'xp': sum(qs[i]['xp'] for i in comp), 't': sum(info[i]['t'] for i in comp),
                               'worth': max(worth[r] for r in roots), 'revisits': sum(info[i]['revisit'] for i in comp),
                               'steps': [{'id': i, 'name': qs[i]['name'], 'lo': qs[i]['lo'], 'xp': round(qs[i]['xp']),
                                          'min': round(info[i]['t'] / 60, 1), 'rate': round(info[i]['rate']),
                                          'ref': round(info[i]['ref']), 'worth': round(worth[i]),
                                          'revisit': info[i]['revisit']} for i in order],
                               'journeys': did}
        skip, stop = [], {}
        for key, c in merged.items():
            bad = [s['id'] for s in c['steps'] if s['worth'] <= 0]
            c['verdict'] = 'skip' if c['worth'] <= 0 else ('stop at' if bad else 'do')
            if c['verdict'] == 'skip': skip += [s['id'] for s in c['steps']]
            elif bad: stop[key] = bad; skip += bad
            allrows.append(c)
        verdicts[fac] = {'skip': sorted(set(skip)), 'stopAt': {str(k): v for k, v in stop.items()},
                         'ref': {r: {str(L): round(x) for L, x in ref.items()} for r, ref in refs.items()}}
    # the report
    n = len(allrows)
    by = lambda v: [c for c in allrows if c['verdict'] == v]
    L = ['## Quest chains: worth planning around?', '',
         f'{n} chains (2+ quests joined by prerequisites; Horde and Alliance, all races). Each step at the earliest level '
         'the rules allow it; time = its stops + travel from the step before (+10 min when it opens more than '
         f'{REVISIT_GAP} levels later: a trip back). Reference: median XP/h of standalone quests within 1 level. '
         '**Worth** = XP above the reference for the step and every step it opens (only the positive ones), worked '
         'backwards from the end of the chain.', '',
         f"**do** (the whole chain pays): {len(by('do'))}. **stop at** (a head pays, the rest does not): {len(by('stop at'))}. "
         f"**skip** (not worth planning around; single steps may still pay on their own): {len(by('skip'))}.", '']
    if jdone:
        L.append(f'Journeys column: steps the base 1-60 journeys did, per journey ({", ".join(sorted(jdone))}).')
        L.append('')

    def table(rows, title, k=40):
        out = [f'### {title}', '', '| chain (first quest) | fac | levels | steps | XP | hours | XP/h | worth | revisits | verdict | journeys did |',
               '|---|---|---|---|---|---|---|---|---|---|---|']
        for c in rows[:k]:
            j = ', '.join(f"{v}/{c['n']}" for _, v in sorted(c['journeys'].items())) or '–'
            out.append(f"| {c['steps'][0]['name']} ({c['steps'][0]['id']}) | {c['fac']} | {c['lo']:.0f}-{c['hi']:.0f} | {c['n']} "
                       f"| {c['xp']:.0f} | {c['t'] / 3600:.1f} | {3600 * c['xp'] / max(c['t'], 1):.0f} | {c['worth']:+.0f} "
                       f"| {c['revisits']} | {c['verdict']} | {j} |")
        return out + ['']
    ranked = sorted(allrows, key=lambda c: -c['worth'])
    L += table(ranked, 'Most worth planning around')
    L += table(sorted(allrows, key=lambda c: c['worth']), 'Least worth (skip first)')
    # long chains: where they stop paying
    longc = sorted((c for c in allrows if c['n'] >= 4), key=lambda c: -c['n'])
    L += ['### Long chains, step by step (worth from each step on; ✗ = stop before this step)', '']
    for c in longc[:25]:
        L.append(f"- **{c['steps'][0]['name']}** ({c['fac']}, {c['n']} steps, levels {c['lo']:.0f}-{c['hi']:.0f}, {c['verdict']}): "
                 + ' → '.join(f"{'✗ ' if s['worth'] <= 0 else ''}{s['name']} L{s['lo']:.0f} {s['rate']}/{s['ref']} XP/h"
                              f"{' (trip back)' if s['revisit'] else ''}" for s in c['steps'][:12])
                 + (' …' if c['n'] > 12 else ''))
    text = '\n'.join(L) + '\n'
    if opt('--out'): open(opt('--out'), 'w', encoding='utf-8').write(text)
    if opt('--json'): json.dump(verdicts, open(opt('--json'), 'w'), indent=0)
    if opt('--all'): json.dump(allrows, open(opt('--all'), 'w'))
    print(text[:6000])


if __name__ == '__main__':
    main(sys.argv[1:])
