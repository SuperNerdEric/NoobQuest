"""Router benchmark: one fixed scorecard for every planner change (notes/router_plan.md, phase 0).

Plays the addon's own router (nq_src/Simulate.lua -> Router.lua) from a fixed set of mid-game character states and
records, per state:
  - hours      closed-loop hours to gain SPAN levels (plan, walk COMMIT turn-ins, plan again: as in game)
  - score      the first plan's XP 6 h ahead, by a frozen yardstick (Simulate S.RefScore), so plans built under a
               changed objective are still judged by one rule
  - cpu        planner CPU seconds (total and worst plan), work ticks, and the longest coroutine slice (the worst
               frame hitch in game)
  - rowsHash   fingerprint of every step walked: exact speedups must leave it unchanged
States come from the guide routes (data/route_*.json): a character who followed the guide to level X, skipping a
share of its quests (seeded), standing where the guide is, with its flight paths and hearthstone. A few "behind"
states stand where the guide was 8 levels earlier (off the guide's path).

Runs in CI (.github/workflows/bench.yml); it can also run locally.

Usage:
  python -I bench_router.py list
  python -I bench_router.py run --out DIR [--root CHECKOUT] [--pair BASE_CHECKOUT] [--sim Simulate.lua] [--shard i/n]
                                [--only ID,ID] [--runtime lua51|luajit] [--lns N] [--seeds K] [--fresh]
  python -I bench_router.py summary BASE_DIR HEAD_DIR [--best BEST_DIR] [--out summary.md]

--root is the checkout whose router and data are measured (its NoobQuest/Data must be built: tools/build_nq.py);
--sim the Simulate.lua to drive it with (default: the one next to this script), so an older router can be measured
with the current harness. --pair measures BASE_CHECKOUT too, alternating with --root state by state on the same
machine (results in DIR/base and DIR/head), so CPU comparisons are not runner noise. --fresh plans without the guide route (no repair). --lns/--seeds: ruin-and-recreate
iterations per plan and how many seeds; with several seeds a state keeps its best result (the best-known reference).
"""
import hashlib, json, os, random, statistics, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SPAN = 5               # levels each state plays
MAX_HOURS = 40         # cap per state (a stuck plan must not hang CI)
RACES = [('H', 'Orc'), ('H', 'Undead'), ('H', 'Tauren'), ('A', 'Human'), ('A', 'NightElf')]
LEVELS = [1, 8, 15, 22, 30, 38, 45, 52]
SKIPS = [0.0, 0.15, 0.4]
DUNGEON_RACES = {'Orc', 'Human'}
BEHIND = [('H', 'Orc', 22), ('A', 'Human', 30), ('H', 'Undead', 38), ('A', 'NightElf', 15)]
# the long track: whole 1-60 journeys (what is fast for the next few hours may not be fast over the whole climb)
JOURNEYS = [('H', 'Orc'), ('H', 'Undead'), ('H', 'Tauren'), ('H', 'Troll'), ('H', 'SkyborneH'),
            ('A', 'Human'), ('A', 'NightElf'), ('A', 'Dwarf'), ('A', 'Gnome'), ('A', 'SkyborneA')]
JOURNEY_DUNGEONS = {'Orc', 'Human'}
JOURNEY_HOURS = 600

# Planner variants (Router.lua R.X switches, settings, score horizon, runtime ruin-and-recreate): name -> lua run before
# the build, R.X switches, db setting overrides, ruin-and-recreate iterations per plan. 'base' is the router as shipped.
VARIANTS = {
    'base': {},
    'minVs20': {'db': {'minVsGrind': 20}}, 'minVs50': {'db': {'minVsGrind': 50}},
    'minVs65': {'db': {'minVsGrind': 65}}, 'minVs80': {'db': {'minVsGrind': 80}},
    'H4': {'lua': 'NoobQuest.Router.SCORE_HOURS = 4'}, 'H9': {'lua': 'NoobQuest.Router.SCORE_HOURS = 9'},
    'H12': {'lua': 'NoobQuest.Router.SCORE_HOURS = 12'}, 'H20': {'lua': 'NoobQuest.Router.SCORE_HOURS = 20'},
    'short30': {'x': {'short': 30}}, 'short120': {'x': {'short': 120}},
    'look100': {'db': {'lookahead': 100}}, 'look300': {'db': {'lookahead': 300}},
    'bar0.8': {'x': {'bar': 0.8}}, 'bar1.0': {'x': {'bar': 1.0}},
    'profit0.5': {'x': {'profit': 0.5}}, 'profit1.0': {'x': {'profit': 1.0}},
    'urg0.5': {'x': {'urgency': 0.5}}, 'urg1.5': {'x': {'urgency': 1.5}},
    'tailOwn0.8': {'x': {'tailOwn': 0.8}}, 'smooth': {'x': {'smooth': True}},
    'hubs4': {'x': {'hubs': 4}}, 'hubs8': {'x': {'hubs': 8}}, 'hubs4c2000': {'x': {'hubs': 4, 'hubCell': 2000}},
    'pilot3': {'x': {'pilot': 3}}, 'warm': {'x': {'warm': True}},
    'lns10': {'lns': 10}, 'lns30': {'lns': 30},
    'lns10worst': {'lns': 10, 'x': {'lnsWorst': 0.3}}, 'lns10hub': {'lns': 10, 'x': {'lnsHub': 0.3}},
    # hubs ranked by how many quests they have / by all their quests' XP, against greedy (bundles compete with
    # single picks) and as pilots (plans that open with one of the top 3 hubs, kept when they project more XP)
    'hubCount4': {'x': {'hubs': 4, 'hubRank': 'count'}}, 'hubXP4': {'x': {'hubs': 4, 'hubRank': 'xp'}},
    'pilotCount3': {'x': {'pilot': 3, 'hubRank': 'count'}}, 'pilotXP3': {'x': {'pilot': 3, 'hubRank': 'xp'}},
    # chain value: none (each quest on its own), the whole chain ahead with a decay per step, or no chain bonus for
    # the chains the chain study says skip (data/chain_verdicts.json, tools/chain_study.py)
    'chainOwn': {'x': {'chainOwn': True}}, 'chainDeep0.5': {'x': {'chainDecay': 0.5}},
    'chainDeep0.8': {'x': {'chainDecay': 0.8}}, 'chainSkip': {'chainSkip': True},
    'minVs57': {'db': {'minVsGrind': 57}}, 'minVs72': {'db': {'minVsGrind': 72}},
    # the simulated world grinds at 60% of the planner's grind model (combine with others: is a gain real or does it
    # lean on optimistic grinding?)
    'g60': {'lua': 'NoobQuest.Sim.GRIND_REAL = 0.6'},
    # "Prioritize dungeon quests" (Router.lua dungeon priority): changes only the dungeon states and journeys (_D)
    'dprio': {'db': {'prioritizeDungeons': True}},
    # dungeon quests picked up only once the run's level is reached (as before the pickup / run split), not up to
    # R.DUNGEON_EARLY levels ahead
    'early0': {'lua': 'NoobQuest.Router.DUNGEON_EARLY = 0'},
    # kill time by monster level (Router.lua R.KillSeconds): the world (wK, as shipped: the simulator's kills take time
    # by level whatever the planner charged; wFlat: every kill 30 s) and the planner (killLvl as shipped, killFlat).
    # fallback: any quest that gives XP (any monster level below, one above) instead of a grind step (as shipped;
    # noFallback: grind). warm is shipped too (noWarm: off). The on-names stay so older variant lists still run.
    'wK': {'lua': 'NoobQuest.Sim.KILL_LVL = true'}, 'wFlat': {'lua': 'NoobQuest.Sim.KILL_LVL = false'},
    'killLvl': {'x': {'killLvl': True}}, 'killFlat': {'x': {'killLvl': False}},
    'fallback': {'x': {'fallback': True}}, 'noFallback': {'x': {'fallback': False}}, 'noWarm': {'x': {'warm': False}},
    'fbNoWarm': {'x': {'fbNoWarm': True}},
    # a plan that ran out early filled on to db.lookahead with the fallback's bars (extendFb: a fallback plan too)
    'extend': {'x': {'extend': True}}, 'extendFb': {'x': {'extendFb': True}},
    'noExtend': {'x': {'extend': False, 'extendFb': False}},
    # Auction House / vendor buys only between a quest's accept and its turn-in (as before), not anywhere before the
    # turn-in (Router.lua insertBuys)
    'ahLate': {'x': {'ahLate': True}},
    # rollout lookahead: the k best first picks each followed by 2 more greedy picks, the first pick of the sequence
    # with the best value over added time taken (Router.lua X.rollout)
    'roll3': {'x': {'rollout': 3}}, 'roll5': {'x': {'rollout': 5}},
    # zone first (Router.lua R.ZonePlan): pick a zone visit by XP/s with one visit of lookahead, plan only that visit.
    # zoneKeep: the zone plan still competes with the repaired guide / warm start / hindsight by the 6 h projection.
    # zoneNoLook: no lookahead (best visit by its own XP/s); zoneStay<N>: leave when the zone pays under N% of the
    # best other zone (default 95); zoneTop<N>: zones looked at (default 6)
    'zone': {'x': {'zone': True}}, 'zoneKeep': {'x': {'zone': True, 'zoneKeep': True}},
    'zoneNoLook': {'x': {'zone': True}, 'lua': 'NoobQuest.Router.ZONE.beam = 0'},
    # zone first, second try (R.X.zone2): border quests count as the zone's, stay put while it pays 85% of the best, the
    # visit refined (warm start, hindsight) inside the zone. zone2Keep: competes with the normal plan as zoneKeep does.
    # zone2NoPolish: no refining; zone2Sticky<N> (%, 100 = off) / zone2Reach<N> (yd, 0 = off) / zone2MinStay<N> (min)
    'zone2': {'x': {'zone2': True}}, 'zone2Keep': {'x': {'zone2': True, 'zoneKeep': True}},
    'zone2NoPolish': {'x': {'zone2': True}, 'lua': 'NoobQuest.Router.ZONE.polish = false'},
}


def numeric(part):
    """variants spelled with a number: minVs<N> (weak-quest bar), g<N> (world grinds at N% of the model), look<N>
    (lookahead), lns<N> (ruin-and-recreate per plan), H<N> (score horizon, hours), k<N> (in the world every kill and
    objective takes N% of the planner's time, and grinding runs at the matching pace: a slower or faster killer)"""
    import re
    m = re.fullmatch(r'fbp(\d+(?:_\d+)*)', part)   # progressive fallback: bars in turn, e.g. fbp40_20_0
    if m: return {'x': {'fallback': True}, 'lua': 'NoobQuest.Router.FALLBACK_STEPS = {' + m.group(1).replace('_', ',') + '}'}
    m = re.fullmatch(r'zone2(Sticky|Reach|MinStay)(\d+)', part)   # zone first, second try: its knobs
    if m:
        k, n = m.group(1), int(m.group(2))
        val = {'Sticky': n / 100, 'Reach': n, 'MinStay': n}[k]
        return {'x': {'zone2': True}, 'lua': f'NoobQuest.Router.ZONE.{k[0].lower() + k[1:]} = {val}'}
    m = re.fullmatch(r'zone(Stay|Top)(\d+)', part)   # zone first: leave bar (% of the best other zone) / zones looked at
    if m:
        k, n = m.group(1), int(m.group(2))
        return {'x': {'zone': True}, 'lua': f'NoobQuest.Router.ZONE.{"stay" if k == "Stay" else "top"} = {n / 100 if k == "Stay" else n}'}
    m = re.fullmatch(r'(minVs|g|look|lns|H|k|fb|fq)(\d+(?:\.\d+)?)', part)
    if not m: raise KeyError(f'unknown variant {part}')
    k, n = m.group(1), float(m.group(2))
    if k == 'minVs': return {'db': {'minVsGrind': n}}
    if k == 'fq': return {'lua': f'NoobQuest.Router.FALLBACK_QUESTS = {int(n)}'}   # quests in a fallback plan
    if k == 'fb': return {'x': {'fallback': True}, 'lua': f'NoobQuest.Router.FALLBACK_STEPS = {{{n}}}'}   # fallback, one bar N
    if k == 'k': return {'lua': f'NoobQuest.Sim.WORK_REAL = {n / 100}; NoobQuest.Sim.GRIND_REAL = {100 / n}'}
    if k == 'g': return {'lua': f'NoobQuest.Sim.GRIND_REAL = {n / 100}'}
    if k == 'look': return {'db': {'lookahead': int(n)}}
    if k == 'lns': return {'lns': int(n)}
    return {'lua': f'NoobQuest.Router.SCORE_HOURS = {n}'}


def variant(name):
    """a variant by name; '+' combines several (later ones win on the same setting)"""
    out = {'lua': [], 'db': {}, 'x': {}, 'lns': 0, 'chainSkip': False}
    for part in name.split('+'):
        v = VARIANTS[part] if part in VARIANTS else numeric(part)
        out['chainSkip'] = out['chainSkip'] or v.get('chainSkip', False)
        if v.get('lua'): out['lua'].append(v['lua'])
        out['db'].update(v.get('db', {})); out['x'].update(v.get('x', {}))
        out['lns'] = max(out['lns'], v.get('lns', 0))
    return out

STUBS = r'''
local function frameObj()
  local f = {}
  setmetatable(f, {__index = function() return function() end end})
  return f
end
function CreateFrame() return frameObj() end
C_Timer = {After = function() end, NewTicker = function() return {Cancel = function() end} end}
function GetTime() return 0 end
function debugprofilestop() return os.clock() * 1000 end
function CreateVector2D(x, y) return {x = x, y = y} end
C_Map = {GetWorldPosFromMapPos = function(map, v)
  if map == 2652 then return 1, {GetXY = function() return -2112 - v.y * 1088, 1600 - v.x * 1344 end} end
end}
'''


def states():
    """the fixed state list: [{id, fac, race, level, skip, dungeons, behind}]"""
    out = []
    for ri, (fac, race) in enumerate(RACES):
        for li, lv in enumerate(LEVELS):
            skip = SKIPS[(ri + li) % 3] if lv > 1 else 0.0
            d = race in DUNGEON_RACES and lv >= 15
            out.append({'id': f"{race}{'_D' if d else ''}-{lv}-s{int(skip * 100)}", 'fac': fac, 'race': race, 'level': lv,
                        'skip': skip, 'dungeons': d, 'behind': 0})
    for fac, race, lv in BEHIND:
        out.append({'id': f'{race}-{lv}-behind', 'fac': fac, 'race': race, 'level': lv, 'skip': 0.15, 'dungeons': False,
                    'behind': 8})
    return out


def journeys():
    """the long track: a fresh character of each race played from level 1 to 60"""
    out = []
    for fac, race in JOURNEYS:
        for d in ([False, True] if race in JOURNEY_DUNGEONS else [False]):
            out.append({'id': f"J-{race}{'_D' if d else ''}", 'fac': fac, 'race': race, 'level': 1, 'skip': 0.0,
                        'dungeons': d, 'behind': 0, 'to': 60.0, 'maxHours': JOURNEY_HOURS})
    return out


_RXP = []


def rxp_routes():
    """the RestedXP routes: the whole 1-60 one (free and paid guides, data/rxp_routes_full.json.enc, decrypted with
    $RXP_KEY, the Actions secret) when the key is there, else the free guides alone (data/rxp_routes.json, to 21-22).
    The paid route is never written out in the clear: this repository and its artifacts are public."""
    if _RXP: return _RXP[0]
    enc, p = os.path.join(ROOT, 'data', 'rxp_routes_full.json.enc'), os.path.join(ROOT, 'data', 'rxp_routes.json')
    R = None
    if os.environ.get('RXP_KEY') and os.path.exists(enc):
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import rxp_extract
        R = json.loads(rxp_extract.crypt(open(enc, 'rb').read(), os.environ['RXP_KEY'], True))
        R['full'] = True
    elif os.path.exists(p): R = json.load(open(p, encoding='utf-8'))
    _RXP.append(R)
    return R


def rxp_states():
    """the RestedXP reference: each race's RestedXP Forever guides (non-dungeon, rxp_routes()) followed step by step
    from level 1 in the same simulated world, no planning (tools/rxp_extract.py; Simulate.lua opts.follow)"""
    R = rxp_routes()
    if not R: return []
    return [{'id': f'RXP-{race}', 'fac': r['fac'], 'race': race, 'level': 1, 'skip': 0.0, 'dungeons': False, 'behind': 0,
             'to': 60.0, 'maxHours': JOURNEY_HOURS, 'rxp': True, 'full': bool(R.get('full')), 'guides': r['guides']}
            for race, r in R['races'].items()]


def rxp_steps(race):
    return rxp_routes()['races'][race]['steps']


def start_of(st, root):
    """the character at state st, from the guide route it followed: completed quests, position, flight paths, bind"""
    if st['level'] <= 1: return None
    R = json.load(open(os.path.join(root, 'data', f"route_{st['fac']}_{st['race']}{'_D' if st['dungeons'] else ''}.json")))
    rng = random.Random(f"{st['race']}{st['level']}{st['skip']}")
    done, taxi, bind, pos, posBehind = [], [], None, None, None
    for s in R['rows']:   # [1] step (1 accept 3 turn-in 4 fp 5 sethearth), [2] id, [3..5] uiMap x y, [6] level, [7..9] world
        if s[5] >= st['level']: break
        if s[0] == 3 and rng.random() >= st['skip']: done.append(s[1])
        elif s[0] == 4: taxi.append(s[1])
        elif s[0] == 5: bind = ([s[6], s[7], s[8], s[2], s[3], s[4]], s[1])
        if s[2] and s[6] is not None and s[6] >= 0:
            pos = [s[6], s[7], s[8], s[2], s[3], s[4]]
            if s[5] <= st['level'] - st['behind']: posBehind = pos
    if st['behind'] and posBehind: pos = posBehind
    return {'level': float(st['level']), 'completed': done, 'pos': pos, 'taxi': taxi,
            'bind': bind[0] if bind else None, 'bindInn': bind[1] if bind else None}


def sources(root, fac, sim):
    data = os.path.join(root, 'NoobQuest', 'Data')
    src = os.path.join(root, 'nq_src')
    names = ['World.lua', f'Quests_{fac}.lua', 'Notes.lua', 'Walks.lua']
    out = [open(os.path.join(data, f), encoding='utf-8').read() for f in names if os.path.exists(os.path.join(data, f))]
    for f in os.listdir(data):   # the guide routes the repair seeds from (Route_<F>_<race>[_D].lua)
        if f.startswith(f'Route_{fac}_'): out.append(open(os.path.join(data, f), encoding='utf-8').read())
    out += [open(os.path.join(src, f), encoding='utf-8').read() for f in ('Data.lua', 'Core.lua', 'Travel.lua', 'Router.lua')]
    return out + [open(sim, encoding='utf-8').read()]


def zone_switches(walked):
    """zone changes along a walked route: the maps of its accept / objective / turn-in rows, runs of fewer than 3 rows
    (a cave, a one-off stop) folded into the run before, then the changes between runs counted"""
    runs = []
    for w in walked:
        if w[0] in (1, 2, 3) and w[2]:
            if runs and runs[-1][0] == w[2]: runs[-1][1] += 1
            else: runs.append([w[2], 1])
    kept = []
    for m, n in runs:
        if kept and kept[-1][0] == m: kept[-1][1] += n
        elif kept and n < 3: continue
        else: kept.append([m, n])
    return max(0, len(kept) - 1)


def run_state(st, root, sim, runtime, lns, seed, fresh, var=None):
    import lupa
    rt = getattr(lupa, 'luajit21' if runtime == 'luajit' else 'lua51')
    L = rt.LuaRuntime(unpack_returned_tuples=True)
    L.execute(STUBS)
    for c in sources(root, st['fac'], sim): L.execute(c)
    var = var or variant('base')
    for code in var['lua']: L.execute(code)
    for k, v in var['x'].items(): L.eval('NoobQuest.Router.X')[k] = v
    if var['chainSkip']:   # the chain study's skip list for this faction (in the harness checkout)
        skip = json.load(open(os.path.join(ROOT, 'data', 'chain_verdicts.json')))[st['fac']]['skip']
        L.eval('NoobQuest.Router.X')['chainSkip'] = L.table_from({i: True for i in skip})
    lns = max(lns, var['lns'])
    plans, slow = [], {}

    def on_plan(info):
        plans.append({k: info[k] for k in ('window', 'level', 'clock', 'cpu', 'ticks', 'slices', 'maxSlice', 'score')}
                     | {'keyHash': hashlib.sha1(str(info['key']).encode()).hexdigest()[:12]})
        sl = info['slow']
        for k in (sl.keys() if sl else []): slow[k] = slow.get(k, 0) + sl[k]

    def lt(v):   # python -> Lua table (lists 1-based)
        if isinstance(v, dict): return L.table_from({k: lt(x) for k, x in v.items() if x is not None})
        if isinstance(v, list): return L.table_from([lt(x) for x in v])
        return v
    start = start_of(st, root)
    opts = {'faction': 'Horde' if st['fac'] == 'H' else 'Alliance', 'race': st['race'], 'dungeons': st['dungeons'],
            'lns': lns, 'seed': seed, 'toLevel': st.get('to', min(60.0, st['level'] + SPAN)), 'useCached': not fresh,
            'maxHours': st.get('maxHours', MAX_HOURS), 'onPlan': on_plan}
    if var['db']: opts['db'] = L.table_from(var['db'])
    if start: opts['start'] = lt(start)
    if st.get('rxp'): opts['follow'], opts['useCached'] = lt(rxp_steps(st['race'])), False
    t0 = time.process_time()
    rows, summary = L.eval('NoobQuest.Sim.Build')(L.table_from(opts))
    cpu = time.process_time() - t0
    walked = [[rows[i][k] for k in range(1, 7)] for i in range(1, len(rows) + 1)]
    lc = L.eval('NoobQuest.Sim.levelClock')   # (older harness: none)
    fol = summary['follow']
    return {
        'id': st['id'], 'state': st, 'runtime': runtime, 'lns': lns, 'seed': seed, 'fresh': fresh,
        'hours': summary['hours'], 'levelReached': summary['level'], 'quests': summary['quests'],
        'windows': summary['windows'], 'grindMinutes': summary['grindMinutes'],
        'score': plans[0]['score'] if plans else None, 'firstPlanHash': plans[0]['keyHash'] if plans else None,
        'planCpu': sum(p['cpu'] for p in plans), 'planCpuMax': max((p['cpu'] for p in plans), default=0),
        'maxSliceMs': 1000 * max((p['maxSlice'] for p in plans), default=0), 'ticks': sum(p['ticks'] for p in plans),
        'cpu': cpu, 'rowsHash': hashlib.sha1(json.dumps(walked).encode()).hexdigest()[:12], 'plans': plans,
        'slowSpots': dict(sorted(slow.items(), key=lambda kv: -kv[1])[:20]),
        # what the greedy loop took (single quests, dungeon runs, hub bundles) and, on whole journeys, each turn-in
        'picks': {k: v for k, v in (L.eval('NoobQuest.Router.picks') or {}).items()},   # older routers: none
        # (not for the RestedXP routes: the paid guides' quest order stays out of the public artifacts)
        'turnins': [[w[1], w[5]] for w in walked if w[0] == 3] if st.get('to') and not st.get('rxp') else None,
        # whole journeys and the RestedXP reference: hours played when each level was reached
        'levelHours': {int(k): v / 3600 for k, v in lc.items()} if lc and st.get('to') else None,
        'follow': {k: fol[k] for k in fol} if fol else None,
        'zoneSwitches': zone_switches(walked),
        'zoneStats': {k: v for k, v in (L.eval('NoobQuest.Router.ZS') or {}).items()},   # older routers: none
    }


def cmd_run(args):
    def opt(name, d=None): return args[args.index(name) + 1] if name in args else d
    out = opt('--out', 'bench_out')
    root = os.path.abspath(opt('--root', ROOT))
    pair = os.path.abspath(opt('--pair')) if opt('--pair') else None   # also measure this checkout, as the base
    sim = os.path.abspath(opt('--sim', os.path.join(ROOT, 'nq_src', 'Simulate.lua')))
    runtime, lns, seeds, fresh = opt('--runtime', 'lua51'), int(opt('--lns', 0)), int(opt('--seeds', 1)), '--fresh' in args
    var = opt('--variant')
    todo = rxp_states() if '--rxp' in args else journeys() if '--journeys' in args else states()
    if '--rxp' in args: var = None   # a fixed route: no planner variant
    if opt('--only'): todo = [s for s in todo if s['id'] in opt('--only').split(',')]
    if opt('--shard'):
        i, n = map(int, opt('--shard').split('/'))
        todo = todo[i::n]
    sides = [('base', pair), ('head', root)] if pair else [('rxp' if '--rxp' in args else var or '', root)]
    for side, _ in sides: os.makedirs(os.path.join(out, side), exist_ok=True)
    print(f'{len(todo)} states, {runtime}, lns {lns} x {seeds} seed(s){", fresh" if fresh else ""}, router from '
          + ', '.join(f'{n or "this run"} {r}' for n, r in sides), flush=True)
    for st in todo:
        for side, rt_root in sides:   # base then head on the same machine, state by state: runner noise cancels
            run_one(st, side, rt_root, sim, runtime, lns, seeds, fresh, out, variant(var) if var else None)


def run_one(st, side, root, sim, runtime, lns, seeds, fresh, out, var=None):
    best = None
    for k in range(seeds):
        try:
            r = run_state(st, root, sim, runtime, lns, 1 + k * 7919, fresh, var)
        except Exception as e:   # a crash is a result too: the summary shows it
            r = {'id': st['id'], 'state': st, 'error': f'{type(e).__name__}: {e}'[:2000]}
        if 'error' in r: best = best or r; continue
        if best is None or 'error' in best: best = r
        else:   # several seeds: keep the best of each measure (the best-known reference)
            best['hours'] = min(best['hours'], r['hours'])
            best['score'] = max(best['score'], r['score'])
    json.dump(best, open(os.path.join(out, side, st['id'] + '.json'), 'w'))
    if 'error' in best: print(f"{side:4s} {st['id']:24s} ERROR {best['error'][:300]}", flush=True)
    else:
        print(f"{side:4s} {st['id']:24s} {best['hours']:6.2f} h to {best['levelReached']:.1f}, score {best['score'] or 0:9.0f}, "
              f"{best['windows']} plans, plan cpu {best['planCpu']:6.1f}s (worst {best['planCpuMax']:.1f}s), "
              f"slice {best['maxSliceMs']:.0f} ms", flush=True)


def load(d):
    out = {}
    for f in sorted(os.listdir(d)) if d and os.path.isdir(d) else []:
        if f.endswith('.json'):
            r = json.load(open(os.path.join(d, f)))
            out[r['id']] = r
    return out


def pct(a, b): return 100.0 * (a - b) / b if b else 0.0


def cmd_summary(args):
    def opt(name, d=None): return args[args.index(name) + 1] if name in args else d
    pos = [a for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or not args[i - 1].startswith('--'))]
    base, head, best = load(pos[0]), load(pos[1]), load(opt('--best'))
    ids = [s['id'] for s in states() + journeys() if s['id'] in base or s['id'] in head]
    L = ['## Router benchmark', '',
         f'{len(ids)} states, each played {SPAN} levels. Hours: closed-loop time to gain the levels (lower is better). '
         'Score: the first plan\'s XP 6 h ahead by the frozen yardstick (higher is better). '
         'Rows: whether every walked step is identical (exact speedups must say "same").', '']
    hd, sd, cr, same, errs, gaps, hgaps, bslice, hslice = [], [], [], 0, [], [], [], [], []
    jset, jb, jh = {s['id'] for s in journeys()}, [], []
    rows = ['| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |'
            + (' gap to best (score / hours) |' if best else ''),
            '|---|---|---|---|---|---|---|---|' + ('---|' if best else '')]
    for i in ids:
        b, h = base.get(i), head.get(i)
        if not b or not h or 'error' in b or 'error' in h:
            errs.append(f"- `{i}`: base {'missing' if not b else b.get('error', 'ok')}, head {'missing' if not h else h.get('error', 'ok')}")
            continue
        dh, ds = pct(h['hours'], b['hours']), pct(h['score'], b['score'])
        if i in jset: jb.append(b['hours']); jh.append(h['hours'])   # whole journeys: their own line
        else: hd.append(dh); sd.append(ds)
        if b['planCpu'] > 0: cr.append(h['planCpu'] / b['planCpu'])
        bslice.append(b['maxSliceMs']); hslice.append(h['maxSliceMs'])
        eq = h['rowsHash'] == b['rowsHash']
        same += eq
        line = (f"| {i} | {b['hours']:.2f} | {h['hours']:.2f} | {dh:+.1f}% | {ds:+.1f}% | {b['planCpu']:.0f}s → {h['planCpu']:.0f}s "
                f"| {b['maxSliceMs']:.0f} → {h['maxSliceMs']:.0f} ms | {'same' if eq else 'changed'} |")
        k = best.get(i)
        if best:
            if k and 'error' not in k:
                g, gh = 100 * (1 - h['score'] / k['score']), pct(h['hours'], k['hours'])
                gaps.append(g); hgaps.append(gh)
                line += f' {g:+.1f}% / {gh:+.1f}% |'
            else: line += ' – |'
        rows.append(line)
    n = len(hd)
    if jb:
        L.append(f'**Whole 1-60 journeys:** {sum(jb):.1f} h → {sum(jh):.1f} h in all ({pct(sum(jh), sum(jb)):+.2f}%), '
                 f'faster in {sum(h < b - 0.05 for b, h in zip(jb, jh))}, slower in {sum(h > b + 0.05 for b, h in zip(jb, jh))} of {len(jb)}.')
    if n:
        geo = statistics.geometric_mean(cr) if cr and all(x > 0 for x in cr) else float('nan')
        L += [f'**Hours to gain {SPAN} levels:** mean {statistics.mean(hd):+.2f}%, median {statistics.median(hd):+.2f}%; '
              f'faster in {sum(x < -0.05 for x in hd)}, slower in {sum(x > 0.05 for x in hd)}, about equal in '
              f'{sum(abs(x) <= 0.05 for x in hd)} of {n}.',
              f'**First-plan score:** mean {statistics.mean(sd):+.2f}%, median {statistics.median(sd):+.2f}%.',
              f'**Planner CPU:** head/base {geo:.2f}x (geometric mean). '
              f'**Worst frame slice:** base {max(bslice):.0f} ms, head {max(hslice):.0f} ms (median {statistics.median(bslice):.0f} → {statistics.median(hslice):.0f} ms).',
              f'**Walked steps identical:** {same} of {n}.']
        if gaps:
            L.append(f'**Gap to best-known:** score {statistics.mean(gaps):.2f}% below on average (worst {max(gaps):.1f}%), '
                     f'hours {statistics.mean(hgaps):+.2f}% on average (worst {max(hgaps):+.1f}%).')
    spots = {}
    for i in ids:
        for k, v in (head.get(i) or {}).get('slowSpots', {}).items(): spots[k] = spots.get(k, 0) + v
    if spots:
        tot = sum(spots.values())
        L += ['', '**Code running in slices over 15 ms (head, share of samples):** ' + ', '.join(
            f'`{k}` {100 * v / tot:.0f}%' for k, v in sorted(spots.items(), key=lambda kv: -kv[1])[:10])]
    if errs: L += ['', '**Errors:**'] + errs
    L += ['', '<details><summary>Per state</summary>', ''] + rows + ['', '</details>', '']
    # the RestedXP reference (daily benchmark: <dir>/rxp), against the head run's journeys, and the gap the run before
    hr, br = load(os.path.join(pos[1], 'rxp')), load(os.path.join(pos[0], 'rxp'))
    if hr:
        tb, th = rxp_totals(br, base), rxp_totals(hr, head)
        sec = rxp_section(hr, {'head': head}, 'head', ['head'])
        if th and tb:
            sec[2:2] = ['', f'**Gap to RestedXP:** {pct(tb[1], tb[0]):+.1f}% the run before → {pct(th[1], th[0]):+.1f}% '
                            f'now (ours {tb[1]:.1f} → {th[1]:.1f} h, RestedXP {tb[0]:.1f} → {th[0]:.1f} h, {th[2]} races).']
        L += sec
    text = '\n'.join(L)
    if opt('--out'): open(opt('--out'), 'w', encoding='utf-8').write(text)
    print(text)


def rxp_totals(rxp, data):
    """(RestedXP hours, our hours, races): summed over the races both reached RestedXP's end level, at that level"""
    a = b = 0.0; n = 0
    for sid, r in (rxp or {}).items():
        o = (data or {}).get('J-' + sid[4:])
        if 'error' in r or not o or 'error' in o or not r.get('levelHours') or not o.get('levelHours'): continue
        k = int(r['levelReached'] + 1e-9)
        x, y = r['levelHours'].get(str(k), r['levelHours'].get(k)), o['levelHours'].get(str(k), o['levelHours'].get(k))
        if x is None or y is None: continue
        a += x; b += y; n += 1
    return (a, b, n) if n else None


def cmd_history_row(args):
    """one line of the daily history table (bench-history branch, HISTORY.md) for one run's results"""
    def opt(name, d=None): return args[args.index(name) + 1] if name in args else d
    header = ['| date | main at | 1-60 journeys, total hours | 5-level states, total hours | first-plan score, total '
              '| planner CPU s | errors | against RestedXP (ours / RestedXP hours to its end level) '
              '| compared with the run before |', '|---|---|---|---|---|---|---|---|---|']
    if '--header' in args:
        print('\n'.join(header))
        return
    if '--fix-header' in args:   # HISTORY.md from before the RestedXP column: the new header, old rows keep '–'
        p = opt('--fix-header')
        t = open(p, encoding='utf-8').read().split('\n')
        i = next((k for k, s in enumerate(t) if s.startswith('| date |')), None)
        if i is not None and 'RestedXP' not in t[i]:
            t[i:i + 2] = header
            for k in range(i + 2, len(t)):   # the old rows: an empty RestedXP cell before the last one
                if t[k].startswith('|'): t[k] = t[k].rsplit(' | ', 1)[0] + ' | – | ' + t[k].rsplit(' | ', 1)[1]
            open(p, 'w', encoding='utf-8').write('\n'.join(t))
        return
    d = load(args[0])
    tot = rxp_totals(load(os.path.join(args[0], 'rxp')), d)
    vs = f'{pct(tot[1], tot[0]):+.1f}% ({tot[1]:.1f} / {tot[0]:.1f}, {tot[2]} races)' if tot else '–'
    ok = [r for r in d.values() if 'error' not in r]
    jids = {s['id'] for s in journeys()}
    jt = sum(r['hours'] for r in ok if r['id'] in jids)
    st = sum(r['hours'] for r in ok if r['id'] not in jids)
    sc = sum(r['score'] or 0 for r in ok if r['id'] not in jids)
    cpu = sum(r['planCpu'] for r in ok)
    sha = opt('--sha', '')
    print(f"| {opt('--date', '')} | [{sha[:7]}](../../commit/{sha}) | {jt:.1f} ({sum(r['id'] in jids for r in ok)}) "
          f"| {st:.2f} ({sum(r['id'] not in jids for r in ok)}) | {sc:.0f} | {cpu:.0f} | {len(d) - len(ok)} "
          f"| {vs} | [summary]({opt('--link', '')}) |")


def cmd_matrix(args):
    """the experiment job matrix (JSON for GitHub Actions): every variant x (short-track shards + journey shards)"""
    def opt(name, d=None): return args[args.index(name) + 1] if name in args else d
    want = opt('--variants', 'all')
    names = list(VARIANTS) if want in ('', 'all') else [v.strip() for v in want.split(',') if v.strip()]
    base = opt('--base', 'base')   # what the others are judged against (e.g. g60: the same slower-grinding world)
    if base not in names: names = [base] + names
    for n in names: variant(n)   # an unknown name fails here, before any job starts
    ns, nl = int(opt('--short', 2)), int(opt('--long', 4))
    parts = ([(f's{i}', f'--shard {i}/{ns}', f'mid-game states (part {i + 1} of {ns})') for i in range(ns)]
             + [(f'j{i}', f'--journeys --shard {i}/{nl}', f'1-60 journeys (part {i + 1} of {nl})') for i in range(nl)])
    inc = [{'variant': n, 'part': p, 'args': a, 'label': f'{n}: {d}'} for n in names for p, a, d in parts]
    if rxp_states():   # the RestedXP reference, once (no planner: the same for every variant)
        inc.append({'variant': 'rxp', 'part': 'r0', 'args': '--rxp', 'label': 'RestedXP guides (reference)'})
    print(json.dumps({'include': inc}))


def cmd_leaderboard(args):
    """every variant against base: long track (whole 1-60 journeys) first, then the short track"""
    def opt(name, d=None): return args[args.index(name) + 1] if name in args else d
    res = args[0]
    best = load(opt('--best'))
    names = sorted(d for d in os.listdir(res) if os.path.isdir(os.path.join(res, d)) and d != 'rxp')
    rxp = load(os.path.join(res, 'rxp'))
    data = {n: load(os.path.join(res, n)) for n in names}
    bname = opt('--base', 'base')
    base = data.get(bname, {})
    sids, jids = [s['id'] for s in states()], [s['id'] for s in journeys()]

    def ok(r): return bool(r) and 'error' not in r

    def row(n):
        d = data[n]
        both = lambda ids: [i for i in ids if ok(d.get(i)) and ok(base.get(i))]
        sb, jb = both(sids), both(jids)
        sh = [pct(d[i]['hours'], base[i]['hours']) for i in sb]
        sc = [pct(d[i]['score'], base[i]['score']) for i in sb if base[i]['score']]
        jt, jbt = sum(d[i]['hours'] for i in jb), sum(base[i]['hours'] for i in jb)
        cpu = [d[i]['planCpu'] / base[i]['planCpu'] for i in sb + jb if base[i]['planCpu'] > 0 and d[i]['planCpu'] > 0]
        gap = [pct(d[i]['hours'], best[i]['hours']) for i in sids if ok(d.get(i)) and ok(best.get(i))]
        nan = float('nan')
        return {'name': n, 'long': pct(jt, jbt) if jbt else nan, 'longH': jt, 'nLong': len(jb),
                'longWins': sum(d[i]['hours'] < base[i]['hours'] - 0.05 for i in jb),
                'longLosses': sum(d[i]['hours'] > base[i]['hours'] + 0.05 for i in jb),
                'longWorst': max((pct(d[i]['hours'], base[i]['hours']) for i in jb), default=nan),
                'short': statistics.mean(sh) if sh else nan, 'shortMed': statistics.median(sh) if sh else nan,
                'wins': sum(x < -0.05 for x in sh), 'losses': sum(x > 0.05 for x in sh), 'nShort': len(sh),
                'score': statistics.mean(sc) if sc else nan,
                'cpu': statistics.geometric_mean(cpu) if cpu else nan,
                'worstPlan': max((d[i]['planCpuMax'] for i in d if ok(d[i])), default=0),
                'errors': sum(1 for i in d if not ok(d[i])), 'gap': statistics.mean(gap) if gap else nan,
                'picks': {k: sum((d[i].get('picks') or {}).get(k, 0) for i in d if ok(d[i]))
                          for k in ('single', 'dungeon', 'hub', 'pilotHub', 'hubQuests', 'pilotHubQuests', 'rollRounds', 'rollChanged')},
                'perJourney': {i: d[i]['hours'] for i in jids if ok(d.get(i))},
                'zoneSw': statistics.mean([d[i]['zoneSwitches'] for i in jb if 'zoneSwitches' in d[i]] or [nan]),
                'zoneUsed': sum((d[i].get('zoneStats') or {}).get('used', 0) for i in jb),
                'plansLong': sum(d[i].get('windows', 0) for i in jb)}
    key = lambda r: (r['long'] if r['long'] == r['long'] else 999, r['short'] if r['short'] == r['short'] else 999)
    rows = sorted((row(n) for n in names), key=key)
    L = ['## Planner variants against base', '',
         f'**1-60**: total hours of {len(jids)} whole journeys, level 1 to 60 (lower is better: the headline), and in how '
         f'many journeys the variant was faster / slower. **5 levels**: {len(sids)} mid-game states, hours to gain {SPAN} '
         'levels against base (mean / median). **Score**: first plan, frozen 6 h yardstick. **CPU**: planner time against '
         'base (geometric mean, different runners: ±15% is noise). **Worst plan**: the longest single plan (s). **Zone '
         'switches**: per 1-60 journey (map changes between runs of 3+ quest steps), and how many of the journeys\' plans '
         'were zone visits (R.ZonePlan).', '',
         '| variant | 1-60 hours Δ | 1-60 faster / slower (worst) | 5-level Δ mean / median | faster / slower | score Δ | 5-level gap to best-known | CPU × | worst plan s | zone switches / journey (zone plans of all) | picks: single / dungeon / hub (quests) | errors |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        L.append(f"| {r['name']} | {r['long']:+.2f}% ({r['longH']:.0f} h, {r['nLong']}) | {r['longWins']} / {r['longLosses']} "
                 f"({r['longWorst']:+.1f}%) | {r['short']:+.2f}% / {r['shortMed']:+.2f}% | {r['wins']} / {r['losses']} of "
                 f"{r['nShort']} | {r['score']:+.2f}% | {r['gap']:+.2f}% | {r['cpu']:.2f} | {r['worstPlan']:.1f} "
                 f"| {r['zoneSw']:.0f} ({r['zoneUsed']} of {r['plansLong']}) "
                 f"| {r['picks']['single']} / {r['picks']['dungeon']} / {r['picks']['hub'] + r['picks']['pilotHub']} "
                 f"({r['picks']['hubQuests'] + r['picks']['pilotHubQuests']})"
                 + (f"; rollout changed {r['picks']['rollChanged']} of {r['picks']['rollRounds']}" if r['picks']['rollRounds'] else '')
                 + f" | {r['errors']} |")
    if base:
        L += ['', '<details><summary>1-60 hours per journey</summary>', '',
              '| variant | ' + ' | '.join(jids) + ' |', '|---|' + '---|' * len(jids)]
        for r in rows:
            L.append(f"| {r['name']} | " + ' | '.join(f"{r['perJourney'][i]:.1f}" if i in r['perJourney'] else '–'
                                                  for i in jids) + ' |')
        L += ['', '</details>']
    L += rxp_section(rxp, data, bname, [r['name'] for r in rows])
    errs = [f"- {n} `{i}`: {d[i]['error'][:300]}" for n, d in list(data.items()) + [('rxp', rxp)] for i in d if 'error' in d[i]]
    if errs: L += ['', '**Errors:**'] + errs[:40]
    text = '\n'.join(L) + '\n'
    if opt('--out'): open(opt('--out'), 'w', encoding='utf-8').write(text)
    if opt('--json'): json.dump(rows, open(opt('--json'), 'w'))
    print(text)


def rxp_section(rxp, data, bname, order):
    """our whole journeys against the RestedXP guides, played in the same world: hours to reach the level each race's
    RestedXP guides end at (60 with the paid guides, 21-22 with the free ones alone), and at checkpoints on the way"""
    if not rxp: return []
    full = any((r.get('state') or {}).get('full') for r in rxp.values())
    def at(r, lv):
        if not r or 'error' in r or not r.get('levelHours'): return None
        lh = r['levelHours']
        return lh.get(str(lv), lh.get(lv))
    base = data.get(bname, {})
    L = ['', '## Against the RestedXP guides', '',
         'Each race\'s RestedXP Forever speedrun guides (non-dungeon, Warrior; '
         + ('the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`' if full else
            'the free guides only, `data/rxp_routes.json`: no RXP_KEY secret, so the paid guides past 21-22 are left out')
         + ', from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same '
         'travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our '
         f'journey (`{bname}`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. '
         'Checkpoints: hours to reach that level, RestedXP / ours.', '',
         '| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    tr = to = 0.0
    ends = {}
    for sid in sorted(rxp):
        r = rxp[sid]; race = sid[4:]
        if 'error' in r: L.append(f'| {race} | error |' + ' |' * 12); continue
        k = int(r['levelReached'] + 1e-9)
        ends[race] = k
        b = base.get(f'J-{race}')
        rh, oh = at(r, k), at(b, k)
        cell = lambda lv: f"{at(r, lv):.1f} / {at(b, lv):.1f}" if at(r, lv) is not None and at(b, lv) is not None else '–'
        f = r.get('follow') or {}
        fid = (f"{f.get('missing', 0):.0f} quests not in our data, {f.get('prereq', 0):.0f} before our prereqs, "
               f"{f.get('forcedObj', 0):.0f} objectives done at the turn-in, {f.get('levelGrindMinutes', 0):.0f} min ground for a quest's level"
               + (f"; slowest quest {f['worstQuest']:.0f} ({f['worstMinutes']:.0f} min)" if f.get('worstQuest') else ''))
        fmt = lambda h: f'{h:.2f}' if h is not None else '–'
        d = f'{pct(oh, rh):+.1f}%' if rh and oh is not None else '–'
        if rh is not None and oh is not None: tr += rh; to += oh
        L.append(f"| {race} | {len(r['state'].get('guides') or [])} | {k} | {fmt(rh)} | {fmt(oh)} | {d} | "
                 + ' | '.join(cell(lv) for lv in (10, 20, 30, 40, 50))
                 + f" | {r['quests']} | {r['grindMinutes']:.0f} | {fid} |")
    if tr:
        L += ['', f'**All races, to where RestedXP ends:** RestedXP {tr:.1f} h, ours ({bname}) {to:.1f} h ({pct(to, tr):+.1f}%).']
    vs = []
    for n in order:
        d = data.get(n, {})
        pairs = [(at(rxp.get(f'RXP-{race}'), k), at(d.get(f'J-{race}'), k)) for race, k in ends.items()]
        pairs = [(a, b) for a, b in pairs if a is not None and b is not None]
        if pairs:
            a, b = sum(p[0] for p in pairs), sum(p[1] for p in pairs)
            vs.append(f'| {n} | {b:.1f} h ({len(pairs)} races) | {a:.1f} h | {pct(b, a):+.1f}% |')
    if vs:
        L += ['', '| variant | hours to RestedXP\'s end levels | RestedXP | against RestedXP |', '|---|---|---|---|'] + vs
    return L


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] == 'list':
        for s in states(): print(s['id'])
    elif a[0] == 'run': cmd_run(a[1:])
    elif a[0] == 'summary': cmd_summary(a[1:])
    elif a[0] == 'matrix': cmd_matrix(a[1:])
    elif a[0] == 'history-row': cmd_history_row(a[1:])
    elif a[0] == 'leaderboard': cmd_leaderboard(a[1:])
    else: print(__doc__)
