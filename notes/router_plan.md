# Router plan: getting closer to optimal routes in game

Written 2026-12-02. Ten workers each proposed an approach. They then voted, splitting 20 points each, with at most 4 to their own idea. This is the merged plan.

## The vote

| Rank | Proposal | Points | Verdict |
|---|---|---|---|
| 1 | P9 Measure first (benchmark harness) | 39 | Phase 0; every later merge has to pass it |
| 2 | P10 Speed (profiled, exact speedups) | 36 | Phase 0–2 |
| 3 | P2 Hub bundles in the greedy loop | 31 | Phase 2, the main quality fix |
| 4 | P8 Opportunity-cost bar / objective | 27 | Phase 1 |
| 5 | P6 Offline precompute | 15 | Keep only the GuideRate(L) curve and the hub table |
| 5 | P7 Anytime background ALNS | 15 | Phase 3, only if the benchmark still shows a gap |
| 7 | P4 Pilot rollouts at the root | 12 | Phase 3, only if the remaining gap is at zone moves |
| 8 | P1 Hierarchical hub beam search | 10 | Deferred |
| 9 | P3 OR methods | 9 | Folded into P10 (A), P2 (B) and P7 (C); the bound goes into P9 |
| 10 | P5 Population / pheromone | 6 | Cut, except the warm start, which goes into P7 |

### Points each worker gave

| Voter | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 |
|---|---|---|---|---|---|---|---|---|---|---|
| P1 | 2 | 3 | 0 | 2 | 1 | 2 | 1 | 2 | 4 | 3 |
| P2 | 1 | 3 | 1 | 2 | 0 | 2 | 1 | 3 | 4 | 3 |
| P3 | 1 | 4 | 2 | 0 | 0 | 1 | 1 | 3 | 4 | 4 |
| P4 | 1 | 3 | 1 | 2 | 0 | 2 | 1 | 2 | 4 | 4 |
| P5 | 1 | 3 | 0 | 2 | 2 | 0 | 1 | 3 | 4 | 4 |
| P6 | 1 | 3 | 0 | 1 | 0 | 2 | 2 | 4 | 4 | 3 |
| P7 | 1 | 3 | 1 | 0 | 2 | 1 | 2 | 2 | 4 | 4 |
| P8 | 1 | 3 | 2 | 0 | 0 | 2 | 2 | 3 | 4 | 3 |
| P9 | 0 | 3 | 1 | 1 | 0 | 2 | 2 | 3 | 4 | 4 |
| P10 | 1 | 3 | 1 | 2 | 1 | 1 | 2 | 2 | 3 | 4 |

9 of 10 workers gave P9 the maximum 4 points; P10's author gave it 3.

## The finding that shaped the vote

The one measurement on record (the deleted PROGRESS.md, `git show c6a54c9 -- PROGRESS.md`): 40 offline ruin-and-recreate iterations per window cut hours to 60 by only about 1.7% on average, and made 4 of 20 routes slower. So either greedy is already near the best our model can find, or the search optimizes the wrong objective. The 6 h `R.Score` and hours to 60 don't line up, and the 35%-of-grind bar sits inside both the greedy and the search. The workers agreed that more search is not the first step. The first steps are to measure, fix the objective, and give the planner the hub-level moves it can't see today.

## Rules that apply to everything

1. **One harness gates every merge.** Every change reports, on a fixed set of states: projected XP at 6 h, closed-loop hours to 60, lua51 CPU time, the largest frame slice, and the spread across seeds. Exact speedups must also produce byte-identical routes.
2. **One objective.** Greedy's pick rule, `R.Score`, the dungeon-run bar, hub bundles, rollouts and ALNS acceptance all use the same value function and the same time price λ. If they differ, search and greedy pull against each other.
3. **One hub definition.** A static `Data/Hubs.lua` built in tools/, with a hub-to-hub travel matrix. Every feature that reasons about hubs uses it.
4. **One scheduler.** A single per-frame driver budgeted in milliseconds runs greedy, rollouts and ALNS. Only one planner coroutine touches the shared `R.*` state at a time (`mountAt`, `R.dropped`, `R.runQuests`, `R.blocked`); better still, return these in a result table.
5. **Forward-only.** λ and GuideRate come from the plan's own projection or from static offline data, never from the player's past pace.
6. **Never worse by projection.** The final plan is always the best by `R.Score` of fresh greedy, the repaired guide, and any new candidates. Switching plans needs a margin (about 0.5–1%) so the route doesn't flip back and forth.

## Phase 0: measure, plus free speed (about 2–3 days)

**P9 benchmark, `tools/bench_router.py`**
- About 40 fixed states: 5 races, dungeons off and on, levels 1/8/15/22/30/38/45/52, with 0/15/40% of quests skipped (reusing `test_repair.py`'s `scenario()`), plus a few "standing in the wrong zone" states.
- Simulate.lua hooks:
  - `opts.start` to begin `S.Build` mid-game.
  - `S.Replay(rows, consts)` to walk a fixed route under a set of constants without replanning.
- Metrics per state:
  - Window gap = 1 − score/best-known. Best-known is 3000 LNS iterations from 5 seeds, with noise and a `minVsGrind` sweep.
  - Closed-loop hours to 60, or to start level + 10.
  - lua51 CPU time and tick count.
- A relaxation upper bound (P3-D): a fractional knapsack with one entry cost per hub, ignoring the log cap. It is only a sanity check, because it will be loose.
- Model-regret test: perturb the kill rate ±30%, the path factor 1.2–1.6, WORK ±40%, DANGER_REAL and mount speed. Build a route under the default model and one under the perturbed "truth", replay both under the truth, and take the hours difference. If model regret is larger than search regret, calibration comes before Phase 2. Known inconsistencies to fix along the way:
  - `KILL_S = 30` (2.0 kills/min) vs grind at 2.2 kills/min
  - the default `WORK or 60`

**P10 exact speedups** (byte-identical routes)
- Identity-keyed `Travel.Seconds` cache (`pair[a][b]`, no string keys). Already prototyped: 1.5x, identical routes.
- Time-budgeted driver: yield on `debugprofilestop() - sliceStart > ~5 ms` and resume on every OnUpdate. Today's slices are 50–75 ms hitches, a real bug players feel.

**Bug fix:** `logValue` adds follow-up XP without checking `not done[f]`.

**Gate:** record baseline numbers. If greedy is already within about 2% of best-known at 6 h, and hours to 60 differ by less than 2%, stop work on search and put the effort into the model.

## Phase 1: fix the objective (P8, with P6's curve)

- **Opportunity-cost bar.** Replace `minRatio` (35% of grind, Router.lua:873) with λ(L) = α · rate(L), α ≈ 0.85. `rate(L)` is the forward rate the plan can achieve at level L. Benchmark two sources and keep the better one, not both:
  - (a) the plan's own projected XP/s per level band, from the PlanPair first pass;
  - (b) a static `GuideRate(L)` table built offline from the guide simulation (P6).
- **Fallback.** When nothing clears λ, drop back to the old 35% bar for the rest of the plan instead of ending it.
- **Pick key.** Net profit `v − λ·add + β·regret`, where regret is grey-decay urgency, `v(at) − v(plan end level)`. Keep `ratio ≥ λ` as the gate. The dungeon bundle uses the same profit and λ, which replaces the `opts.rate` special case.
- **Chain value.** `max(0, v_f − λ·est_f)`, replacing the flat half of follow-up XP.
- **Score tail.** After the plan ends, value the remaining time at the same `rate(L)` (with α), not at `GrindRate`. A plan that ends in a fresh zone then beats one that ends among the dregs.
- **Horizon cliff (optional, measure first).** Score as the mean of xpAt(T/2, T, 2T).
- **Gate:** hours to 60 improve with no regression past the seed noise. Track the "drain depth" metric: the rate of the last quest taken in a zone before leaving, as a share of grind. It is about 35% today, and it should rise.

## Phase 2: hub bundles plus more speed (P2, P6 hubs, rest of P10)

- **`Data/Hubs.lua`** (tools/, next to zonegraph.py). Single-link clustering of quest givers within about 20–40 s of travel, per continent. Each hub stores a centroid and its quest ids, and a hub-to-hub travel matrix is stored alongside. Tune the radius on the benchmark.
- **Hub bundles in `PlanWindow`**, right after the dungeon-bundle loop (Router.lua:1198–1232):
  - Pre-filter hubs by a cheap upper bound, Σv / (travel to centroid + Σwork). Evaluate the top 8–10 hubs that the route hasn't visited yet.
  - Insert quests one by one with `try()`, best first. Keep the prefix with the best cumulative profit. Cap it at the free log slots minus 3.
  - Update `turnAt` inside the bundle so a chain's follow-ups can join; fix the same gap in the dungeon bundle.
  - Commit through the existing path at line 1237.
  - Bundles bypass the 60-quest shortlist, the way dungeons already do.
- **Next-hub anchors.** Add committed and nearby hub centroids to `rescore()`'s anchors (line 986), so the leftover quests in a hub can compete on their own.
- **Rest of P10:**
  - Grid index for `nearPositions`.
  - Insertion without copying the route (an overlay; copy only the winner).
  - Incremental gated `RouteOk`.
  - A static candidate pool shared by the 2–4 PlanWindows of one `R.Plan`.
  - A lazy candidate cache keyed by route version, using the same dirty flags as the hub-bundle cache. Never cache dungeon bundles or glued shared-kill pairs. Fully re-evaluate every N rounds.
  - Target: 6–10x per PlanWindow.
- **Gate:** the gap closed against best-known (expected roughly a third to a half), zone moves happen earlier, and CPU time is at or below the Phase 0 baseline.

## Phase 3: search with the time saved (only if the benchmark still shows more than ~3% gap)

- **P7 anytime ALNS.** A background improver that keeps an incumbent plan between replans.
  - Warm start: the previous plan's remaining stops become a third seed in `withRepaired`.
  - Horizon cut at about 7 h of projected time.
  - Operators:
    - far-hub insertion (uses the P2 bundles)
    - worst-removal
    - zone-removal
    - zone-swap
    - P3-C Or-opt moves of whole same-zone blocks
  - Simple record-to-record acceptance. Adopt a better plan only past the margin, and only between steps.
- **P4 root rollouts.** Only if P9 shows the remaining gap is concentrated at zone moves. K about 4–6 first moves (keep greedy, or one of the top hub bundles), each scored with a short greedy rollout, depth 1–2.
- Both use the same scheduler and the same objective. Rebuild the offline guide routes with the new objective, so the guide and the live planner agree.

## Deferred or cut

- **P1 full hub beam search:** a second planner that overlaps P2 + P4 + P7. Comes back only if the gap is still above 5% after Phase 3.
- **P5 pheromone prior and crossover; runtime GA/ACO:** too few evaluations fit the in-game budget, and the prior is hard to validate.
- **P6 route library and deviation fragments; multi-hour policy iteration:** a large data and maintenance cost for a gain P7 probably matches.
- **ALNS adaptive operator weights / simulated-annealing tuning:** not until the benchmark shows search pays beyond model error.

## Expected outcome (worker estimates, not measured)

- Phase 0: 1.5x faster now, and no more frame hitches.
- Phases 1+2: +3–8% projected XP in the windows around zone moves (levels 20–45), about 0 inside a single hub. Roughly 1–4% fewer hours to 60 overall. Larger for players who are off the guide.
- Phase 3: about +1–3% more. The ceiling depends on what P9 finds.

None of these numbers are measured yet. Phase 0 exists to replace them with real ones.
