# Planner experiments: what the data says (2026-12-02)

Data for a future plan, not a verdict. Every method in `notes/router_plan.md` was built as an off-by-default switch
(`Router.lua` `R.X`, settings, score horizon, runtime ruin-and-recreate) and played by `.github/workflows/experiments.yml`:

- **long track (the headline):** 12 whole 1→60 journeys (10 races, plus the dungeon guide for Orc and Human)
- **short track:** 44 mid-game states, hours to gain 5 levels

Runs: round 1 [46989951237](https://github.com/SuperNerdEric/NoobQuest/actions/runs/46989951237) (37 variants), round 2
[47002011446](https://github.com/SuperNerdEric/NoobQuest/actions/runs/47002011446) (combinations, chain skip list,
slower-grinding world). Base is the router as shipped: about 180 h and about 1,020 quests per 1→60 journey. Main
changed between the rounds (reputation-grind cap), so compare within a round.

**What the numbers can and can't show.** The simulator plays the planner's own model: travel times, work times and XP.
Gains are measured inside that model. Only the grind rate was stress-tested (the world grinds at 60% of what the
planner assumes). Errors in the model's travel and work times are not tested yet (the "model regret" test in
router_plan.md). One seed per variant: the runs are deterministic but chaotic, so "faster in 12 of 12 journeys"
counts for more than a mean.

## 1. Skipping weak quests is the biggest lever

`minVsGrind` is the share of grinding XP/s a quest must beat to be planned (35 today).

| bar | 1→60 hours | journeys faster | time spent grinding | quests per journey | same bar, world grinds at 60% (against g60) |
|---|---|---|---|---|---|
| 35 (today) | 2167 h | – | 1.2% | 1022 | – |
| 50 | −5.4% | 12/12 | 3% | 964 | −4.4% |
| 57 | −9.0% | 12/12 | | | |
| 65 | −13.0% | 12/12 | 13% | 808 | −5.8% |
| 72 | −16.4% | 12/12 | | | |
| 80 | −17.9% | 12/12 | 36% | 591 | **+1.9% (slower)** |

- Even a bar of 50, which barely grinds, is faster in all 12 journeys. Many of the planned quests pay less than other
  quests that were available, so this part does not depend on the grind model.
- Above about 65 the gain comes from grinding. If grinding in game is slower than the model's 2.2 kills a minute,
  80 turns into a loss, while 65 still wins. **About 60–65 holds up under both grind assumptions.** The real grind
  pace is the open question that decides how high this can go.
- It also cuts planner CPU (fewer candidates), down to 0.6–0.8×.

## 2. Re-planning from the previous plan as well (warm start)

The previous plan becomes one more seed, kept only when it projects more XP: **−3.1%, 12/12 journeys faster** (round 1),
with no effect on the 5-level states. It adds up over a whole journey, because the plan stays consistent instead of
being rebuilt from the guide and greedy each time. On top of `minVsGrind`: warm+minVs65 −14.5% against minVs65 −13.0%.

## 3. Chains: today's one-step chain bonus pulls the planner off course

- Chain bonus off (`chainOwn`): −1.6% (10/12). The whole chain ahead with a decay: 0.5 about equal, 0.8 **+1.7%**
  (10/12 slower).
- **Chain study** (`tools/chain_study.py`): 520 chains. Each step is judged at its earliest level against the
  standalone-quest pace there, with trips back counted, working backwards from the chain's end: **146 pay all the way,
  212 only up to a point, 162 are not worth planning around.** The base journeys do **61%** of the steps of "skip"
  chains against 69% of "do" chains: the planner barely tells them apart.
- That skip list (`data/chain_verdicts.json`, used by the `chainSkip` variant: no chain bonus for those steps, still
  doable on their own) gives −2.1% (11/12), and −4.8% with warm. Turning the chain bonus off everywhere does about as
  well (warm+chainOwn −4.9%). The extra value is in dropping the bonus for bad chains, not in keeping it for good ones.

## 4. Combinations (round 2, against base 2173 h)

| combination | 1→60 hours | faster | 5-level states | CPU |
|---|---|---|---|---|
| minVs72 | −16.4% | 12/12 | −14.1% | 0.78× |
| warm + minVs65 | −14.5% | 12/12 | −11.4% | 0.58× |
| warm + minVs50 + chainOwn + lookahead 100 | −12.1% | 12/12 | −9.4% | 0.71× |
| warm + minVs50 + chainOwn | −11.8% | 12/12 | −9.3% | 0.73× |
| warm + minVs57 | −11.0% | 12/12 | −7.8% | 0.86× |
| minVs50 + chainOwn | −10.5% | 12/12 | −8.9% | 0.84× |
| chainSkip + warm + minVs50 | −9.8% | 12/12 | −8.0% | 0.91× |
| warm + minVs50 | −7.8% | 12/12 | −5.0% | 1.07× |
| world grinds at 60%: warm + minVs65 (against g60) | −6.6% | 12/12 | | 0.76× |

The three levers stack: weak-quest bar, warm start, no (or selective) chain bonus. Not run yet: warm + minVs60–65 +
chainOwn, with and without the slower-grinding world. That's the obvious next point.

## 5. Little or no effect on whole journeys (within about ±1%)

- **Hub bundles** (hubs ranked by value over time, by quest count, or by total XP, top 4 or 8): −0.5% to +0.3%. They
  are picked often (5,000–7,000 bundles), but greedy with its shortlist already gets most of that value. Quest count
  and total XP rankings did no better than ratio.
- **Pilot hubs** (plans that open at one of the top 3 hubs, kept when they project more XP): −0.6% to −0.8%, at 1.8–2.4×
  CPU.
- **Score horizon** 4 / 9 / 12 / 20 h, horizon smoothing, the plan's own pace as the tail: about 0%. The 6-hour horizon
  isn't the problem: long-run results don't change when it does.
- **Profit pick**, **urgency** for quests about to go grey, shortlist 30 or 120, lookahead 300: about 0%.
  Lookahead 100: −1.2%, at 0.76× CPU.

## 6. Hurt, or not worth their CPU

- **Runtime ruin-and-recreate** (10 or 30 iterations per plan, new ruin moves): about 0% to +0.6% on journeys, at
  2.4–4.9× CPU and up to a 42 s plan. It raises the first plan's 6 h score (+5 to +12%) but that doesn't carry over
  to 1→60. A sign that what pays in the next few hours isn't what pays over the whole journey.
- **Speed bar** (re-plan dropping quests below 0.8–1.0× the plan's own pace): +0.8%. The fixed weak-quest bar works;
  a bar tied to the plan's own pace doesn't.
- Lowering the weak-quest bar to 20: +2%.

## 7. Round 3: which settings hold up when the world differs from the model

The planner's time model is a guess: 30 s per quest kill, 2.2 kills a minute when grinding, no level, class or gear
scaling. Round 3 runs every combination in simulated worlds that differ from that guess, each judged against the
unchanged planner in the same world (1-60 journey hours Δ over 12 journeys; `.` = not run in that world):

- **1.0**: the world matches the model (runs 47006316850, 47006327710).
- **g80 / g60 / g45**: grinding earns 80 / 60 / 45% of the modelled XP an hour (47006341103, 47006353018,
  47006364434).
- **k130 / k170**: every kill and objective takes 130 / 170% of the planner's estimate, grinding slowed to match
  (47007015215, 47007029261).

| variant | 1.0 | g80 | g60 | g45 | k130 | k170 | worst | mean |
|---|---|---|---|---|---|---|---|---|
| `warm+minVs57` | −11.0% | −9.6% | −7.9% | −5.5% | −9.1% | −7.4% | −5.5% | −8.4% |
| `warm+minVs50` | −7.8% | −7.2% | −6.4% | −5.2% | −6.5% | −5.4% | −5.2% | −6.4% |
| `warm+minVs72` | −16.9% | −12.2% | −4.7% | . | −12.6% | −8.6% | −4.7% | −11.0% |
| `warm+minVs50+chainSkip` | −9.8% | −8.5% | −6.3% | −3.6% | . | . | −3.6% | −7.1% |
| `warm+minVs57+chainSkip` | −12.8% | −10.3% | −7.1% | −2.6% | . | . | −2.6% | −8.2% |
| `warm+minVs50+chainOwn` | −11.8% | −9.4% | −6.2% | −1.3% | −9.2% | −6.7% | −1.3% | −7.4% |
| `warm+minVs65` | −14.5% | −11.4% | −6.6% | −1.1% | −11.5% | −9.0% | −1.1% | −9.0% |
| `warm+minVs57+chainOwn` | −14.8% | −11.2% | −6.0% | +0.7% | −11.4% | −7.8% | +0.7% | −8.4% |
| `warm+minVs65+chainSkip` | −16.0% | −12.2% | −6.3% | +1.8% | . | . | +1.8% | −8.2% |
| `warm+minVs72+chainOwn` | −18.6% | −10.0% | +5.1% | . | −11.5% | −4.9% | +5.1% | −8.0% |
| `warm+minVs65+chainOwn` | −17.6% | −11.6% | −1.8% | +11.3% | −12.4% | −7.4% | +11.3% | −6.6% |

- **Holds up everywhere:** `warm+minVs57` (never worse than −5.5%, mean −8.4%) and `warm+minVs50` (never worse
  than −5.2%). Both were faster on all 12 journeys in every world.
- **Best when the model is right, fragile when it isn't:** high bars with the one-step chain bonus off. In the 1.0
  world `warm+minVs80+chainOwn` is −19.3% (the best seen), but `warm+minVs65+chainOwn` goes from −17.6% to +11.3%
  (all 12 journeys slower) when grinding earns 45%, and `warm+minVs72+chainOwn` is +5.1% at 60%.
- **Slower kills don't change the order much:** at 130% and 170% kill time, bars 65–72 still lead (−7.5 to −12.6%).
  Slower kills cost quests and grinding alike, so the trade between them barely moves. What breaks high bars is
  grinding being worse *relative to* questing (the g worlds), not slowness in general.
- **Chain bonus off (`chainOwn`)** helps most with a high bar in the model's world and hurts most in weak-grind
  worlds. The static skip list (`chainSkip`) sits in between.
- **Extras on `warm+minVs65+chainOwn`** (pilots, profit pick, horizon 9/12 h, ruin-and-recreate 10, urgency,
  smoothing, shortlist 30/120, lookahead 60/300, deeper chain): all within ±0.5%. Hubs (by count or by XP): about
  +1.5 to +1.8 points slower. Warm start without a higher bar: −4.3 to −4.8%. The bar without warm start is about one
  point behind the same bar with it.
- **Lookahead 100:** within ±0.6% everywhere.

### Round 4: filling the gaps (runs 47024106976, 47024112106, 47024116919, 47024121612, 47024126133, 47024130101)

The bar settings with warm start in every world (1-60 journey hours Δ against base in the same world):

| variant | 1.0 | g80 | g60 | g45 | k130 | k170 | worst | mean |
|---|---|---|---|---|---|---|---|---|
| `warm+minVs50` | −7.8% | −7.2% | −6.4% | −5.2% | −6.5% | −5.4% | −5.2% | −6.4% |
| `warm+minVs54` | −10.2% | −8.5% | −7.6% | −5.9% | −8.3% | −7.1% | −5.9% | −7.9% |
| `warm+minVs57` | −11.0% | −9.6% | −7.9% | −5.5% | −9.1% | −7.4% | −5.5% | −8.4% |
| `warm+minVs60` | −12.6% | −10.9% | −8.0% | −4.0% | −10.2% | −8.5% | −4.0% | −9.0% |
| `warm+minVs65` | −14.5% | −11.4% | −6.6% | −1.1% | −11.5% | −9.0% | −1.1% | −9.0% |
| `warm+minVs72` | −16.9% | −12.2% | −4.7% | +5.4% | −12.6% | −8.6% | +5.4% | −8.3% |
| `warm+minVs80` | −18.6% | −11.4% | +0.3% | +15.1% | −12.7% | −7.2% | +15.1% | −5.8% |
| `warm+minVs80+chainOwn` | −19.3% | −7.6% | +12.5% | . | −10.7% | −2.0% | +12.5% | −5.4% |
| `warm+minVs57+chainSkip` | −12.8% | −10.3% | −7.1% | −2.6% | −10.1% | −7.5% | −2.6% | −8.4% |
| `warm+minVs65+chainSkip` | −16.0% | −12.2% | −6.3% | +1.8% | −12.2% | −8.6% | +1.8% | −8.9% |

- **The bar is a clean trade between upside and safety.** Each step up gains more when the model is right and loses
  more when grinding is weak. 54–57 has the best worst case (−5.5 to −5.9%); 60–65 has the best mean (−9.0%);
  80 is best only when the model is right.
- **When the model is right, the gain levels off at 80–90:** `warm+minVs90` −19.4%, `warm+minVs90+chainOwn` −18.6%,
  `warm+minVs100+chainOwn` −17.2%.
- **Kill speed (k worlds) changes little.** What decides the bar is how well grinding pays compared with questing.
- **chainSkip and chainOwn add upside but cut the worst case at every bar.** Without measured paces, plain
  `warm+minVsN` is the safer family.

### The kill-time model is the next thing to measure

Every planner decision rests on one flat guess: 30 s per quest kill (`tools/build_questdb.py`, `w += n * 0.5`),
2.2 kills a minute grinding (`R.GrindRate`), 30 s per reputation kill, 0.4 min per item or object. Nothing scales
with level, mob type, elites, class or gear, and nothing counts eating or resting. The best weak-quest bar depends
mainly on how fast grinding really is compared with questing, so measuring that ratio in game (per level band,
maybe per class) is worth more than any search change tested here.

## 8. Kill time by monster level, and a fallback instead of grinding (runs 47050229086, 47050233647, 47050238306, 47053578706, 47053587644)

**Kill time model** (`R.KillSeconds`). The data charges 30 s for every kill, grey monsters included. The new model:
- a fixed 8 s to find, walk to and loot the next monster;
- a 16 s fight, scaled by the monster's health against a same-level monster's;
- 6 s of rest, scaled by health × damage.

Health and damage come from the server emulators' normal creature tables (`creature_classlevelstats` basehp0 /
damage_base). Above your level, add 5% a level for misses and glancing blows. Some values:

| You | Monster | Seconds a kill |
|---|---|---|
| 28 | 28 | 30 |
| 28 | 26 | 27 |
| 28 | 16 | 16 |
| 28 | 2 | 9 |
| 40 | 28 | 19 |
| 60 | 48 | 22 |

So 12 levels below is about half the time, not a one-shot.

- `wK` makes the benchmark world use this model.
- `killLvl` makes the planner use it.
- `fallback` / `fb<N>`: when no rung finds a quest, the planner tries up to 8 quests with bar N. It allows any monster
  level below and one level above. It grinds only if that finds nothing.

**In the level-based world (`wK`, against base in that world, 12 journeys):**

| Variant | Δ hours | Grinding h/journey |
|---|---|---|
| `wK+warm+minVs65+killLvl` | −19.4% | 20.7 |
| `wK+warm+minVs57+killLvl` | −16.2% | 8.1 |
| `wK+warm+minVs57` (planner on the flat model) | −9.2% | 9.5 |
| `wK+killLvl` | −6.4% | 2.2 |
| `wK` (base) | 0 | 2.1 |

**Fallback bar, on `wK+warm+minVs57+killLvl`:**

| Fallback bar | Δ hours | Grinding h/journey |
|---|---|---|
| none | −16.2% | 8.1 |
| 57 | −16.0% | 7.7 |
| 40 | −14.0% | 5.0 |
| 30 | −13.0% | 2.7 |
| 20 | −10.3% | 1.5 |
| 10 | −7.7% | 0.35 |
| 0 | −6.6% | 0.0 (zero in all 12 journeys) |

In a world where grinding is weak (`wK+g60`), the same setup measures −13.1% with no fallback, −12.5% at fb40 and
−10.8% at fb20.

- **The planner should know grey kills are cheap.** With the same settings, `killLvl` turns −9.2% into −16.2% in the
  level-based world.
- **Never grinding is possible but costs about 10 points.** That is roughly 16 h a journey, to replace 8 h of
  grinding. The quests left at those moments still pay far less than grinding, even with level-based kills.
- **Each hour of grinding removed costs 2–3 hours of questing.** The cheap end is fb30–40.
- Warm start from a fallback plan made no difference (`fbNoWarm`).
- **The world model decides this.** Grinding in the simulator is a steady 2.2 kills a minute with no travel. If real
  grinding is slower (finding spots, competition), the fallback's cost shrinks.

## 9. Never grind: the bar, the fallback's shape, warm start, and whole guides (shipped)

All of this is in the level-based world (`wK`), with `killLvl` on.

**Which bar, with the fallback straight to bar 0** (1-60 journeys, against base):

| Bar | 35 | 45 | 50 | 57 | 65 | 72 | 80 | 90 |
|---|---|---|---|---|---|---|---|---|
| Δ hours | −2.6% | −4.9% | −4.6% | −5.1% | −4.0% | −0.9% | +0.6% | +1.8% |

With grinding at 60% of the model (`g60`), 45 and 57 tie.

**Fallback shape at bar 57, with warm start:**

| Fallback | Δ hours |
|---|---|
| Straight to bar 0, 8 quests | −5.1% |
| Progressive 40 → 20 → 0, 8 quests | −5.8% |
| Bar 0, 16 quests | −6.3% |
| Progressive 40 → 20 → 0, 16 quests | −6.4% (g60: −7.0%) |
| Progressive, 32 quests | −6.8%, but one journey grinds again |
| No fallback (grinds 6.6 h a journey) | −13.3% |

Plans of 16 quests beat 8: with 8, the plan keeps flipping between "nothing passes" and short detours.

**Warm start, with the never-grind setup:**

| Bar | With warm start | Without |
|---|---|---|
| 57 | −6.4% | −4.6% |
| 45 | −5.6% | −2.8% |

In the g60 world, bar 57 measures −7.0% with warm start and −5.2% without.

**Whole guides, built as `routes.yml` builds them** (ruin-and-recreate 30, 20 guides; `.github/workflows/guide-exp.yml`,
`build_routes.py --variant`, run 47126526966):

| Setup | Hours | Δ | Grinding per guide |
|---|---|---|---|
| Base settings | 3892 | 0 | 1.9 h |
| Warm start, bar 57, `killLvl`, `fbp40_20_0`, `fq16` | 3485 | −10.5% | 0.03 h |
| Same, without warm start | 3496 | −10.2% | 0.04 h |
| Same, without the fallback | 3254 | −16.4% | 8.6 h |

- Warm start barely matters to a guide built with ruin-and-recreate. It helps the live planner, which in game plans
  only off the guide.
- Never grinding costs about 6 points against grinding when it pays.
- A few dungeon guides keep 10–40 min of grinding: at those moments nothing is left even one level above.

**Shipped:**
- `R.X.warm`, `R.X.killLvl` and `R.X.fallback` are on.
- `R.FALLBACK_STEPS = {40, 20, 0}` and `R.FALLBACK_QUESTS = 16`.
- `minVsGrind` defaults to 57. A saved 35 migrates.
- `Sim.KILL_LVL` is on, so the guides' times use kill time by level.

**Later (2026-12-06), a product decision rather than a benchmark win:** the bar against grinding (`minVsGrind`) and
"Loosen rules" are gone. Every quest within the player's rules may be planned, best XP/s first. The guard radius and
top monster level are never loosened. The fallback only allows lower monster levels, and only when no quest fits the
player's rules. The `minVs<N>`, `fb<N>` and `fbp…` variants went with them. The measurements above were made with the bar.

Benchmark off-switches: `noWarm`, `killFlat`, `noFallback`, `wFlat`. Daily-bench hours before and after this change are
measured in different worlds.

## What this points to (inputs for the plan, not decisions)

1. The real grinding pace in game decides how high the weak-quest bar should go. Measure it (kills a minute,
   downtime) before choosing between 50 and 65+.
2. Warm start is a cheap, consistent gain over long journeys.
3. The one-step chain bonus should go, or be limited to chains the study says pay. A static do / stop-at / skip list
   is feasible: the study already produces one.
4. Search effort (hubs, pilots, runtime ruin-and-recreate) gives about nothing over whole journeys. Which quests are
   worth doing at all matters more than the order.
5. Rounds 3–4: warm start with a bar of 50–57 helps in every world tested (−5 to −11%). Bars 65–80 gain more when the
   model is right (−15 to −19%) and can lose when grinding is weaker than modelled. Choosing between them needs the
   real grind-vs-quest pace (see 7).
6. Untested: errors in travel time, several seeds, a kill-time model that scales with level / class, and a bar set
   per level band from measured pace.

Reproduce: `gh workflow run experiments.yml --ref <branch> -f variants='warm+minVs65,...'` (`base` always runs; `+`
combines). The daily benchmark of main (`daily-bench.yml`, history on the `bench-history` branch) tracks the shipped
router over time.
