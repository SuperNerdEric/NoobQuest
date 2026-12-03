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

## What this points to (inputs for the plan, not decisions)

1. The real grinding pace in game decides how high the weak-quest bar should go. Measure it (kills a minute,
   downtime) before choosing between 50 and 65+.
2. Warm start is a cheap, consistent gain over long journeys.
3. The one-step chain bonus should go, or be limited to chains the study says pay. A static do / stop-at / skip list
   is feasible: the study already produces one.
4. Search effort (hubs, pilots, runtime ruin-and-recreate) gives about nothing over whole journeys. Which quests are
   worth doing at all matters more than the order.
5. Untested: errors in the model's travel and work times (model regret), several seeds, and the warm + bar 60–65 +
   no chain bonus combination under both grind assumptions.

Reproduce: `gh workflow run experiments.yml --ref <branch> -f variants='warm+minVs65,...'` (`base` always runs; `+`
combines). The daily benchmark of main (`daily-bench.yml`, history on the `bench-history` branch) tracks the shipped
router over time.
