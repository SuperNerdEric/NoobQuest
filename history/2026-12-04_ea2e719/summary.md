# Benchmark of main at ea2e719 (2026-12-04)

Compared with the run before: `2026-12-03_f0aec0c` (base) → this run (head).

**Commits since then that touch code or data:**

- [`db31297`](../../../../commit/db312970ccccc401551c4e696f2c97776980444b) Daily benchmark: track the gap to the RestedXP guides over time
- [`1ae60e8`](../../../../commit/1ae60e8a5b71dea83847a218548eaec3713df360) Guide routes rebuilt for 5b8b444
- [`5b8b444`](../../../../commit/5b8b444d4e44eb25674654f441fe5b7692095e5b) Merge work/quest-654-samples-20261204-002839: Tanaris Field Sampling needs 24 kills of each animal
- [`23299fa`](../../../../commit/23299fa3874f1e0572112c5e376da01b43a23988) Quest 654 Tanaris Field Sampling: 24 kills of each animal, not 999 samples
- [`98617c9`](../../../../commit/98617c9f5aebabab415404d65a06f5126999e07a) Merge work/wall-everywhere-20261204-000549: the top monster level setting is a hard wall
- [`34fd3a1`](../../../../commit/34fd3a1971161542003d803d3f90899c28a17c13) Top monster level is a hard wall: no rung, fallback or extension raises it
- [`254f3f3`](../../../../commit/254f3f3a685940596614f7833728197df31be9fb) Experiments: the whole 1-60 RestedXP route as the reference, paid guides encrypted
- [`b193166`](../../../../commit/b193166156d4a119f636d5547a058e4b5b9fff73) Guide routes rebuilt for 8732226
- [`1719458`](../../../../commit/1719458f97ecfce586ada40b9c53bd0ab13658ee) Quest counts: drop the prose guess, default 1, hand-read every 1 and 8
- [`c2b80f9`](../../../../commit/c2b80f95142ebf30aeefda207a2d583984dfa15a) Kill icon: crossed swords after the game's old in-combat portrait icon
- [`15c86bc`](../../../../commit/15c86bc1aeb5df13d905136617b1aa313082440b) Guide routes rebuilt for 0581aae
- [`0581aae`](../../../../commit/0581aae9274123bdcac60ef56d547c10da172a2f) Merge work/quest-kill-data-review-20261203-225914: hand-checked quest objective fixes
- [`d02a21e`](../../../../commit/d02a21e772d1af8c6fdc257ca83e41401ee25c07) Quest objectives: hand-checked fixes for wrong droppers, friendly NPCs and counts
- [`a975d75`](../../../../commit/a975d75071f4e14f5c342e184cc55c0dd8ee38d2) Guide routes rebuilt for 33998cc
- [`26005d0`](../../../../commit/26005d04941ab252ab656672b669ccbb1678d797) Simulate: quests with no reputation gain (field 36 = 0) no longer crash the guide build
- [`d3a5162`](../../../../commit/d3a5162d3f88b132d1459de42cf20fb05f808043) Merge work/rep-requirements-20261203-223522: quests need the reputation the game asks before they are routed
- [`fe99946`](../../../../commit/fe99946e7aa5b261a10cb4cdd321a0f641d3116d) Router: gate pick-ups on hand-checked reputation; unmet factions start below Neutral; guide simulation earns turn-in reputation
- [`0e61217`](../../../../commit/0e612171a9bbadc5f18e30eb455e6bc3c7c7b87f) Reputation to pick up quests: hand review of all 5554 Wowhead pages
- [`6055dfd`](../../../../commit/6055dfd115fc0eebff696ba0ee92dc03d5cb9eb1) Guide routes rebuilt for 9dad62e
- [`9dad62e`](../../../../commit/9dad62e5793b63b6a66f7f0904167a9fdf1ba30a) Merge work/restedxp-reference-20261203-222820: RestedXP guides as a reference route in the planner experiments
- [`bb1344e`](../../../../commit/bb1344ead1948460d78b3ce236afb602506f39d1) Experiments: RestedXP guides as a reference route
- [`ccf39bd`](../../../../commit/ccf39bdca37cf0b7b12e40eb8e5a8c85ebebe4b9) Guide routes rebuilt for 705d3b2
- [`a87acef`](../../../../commit/a87acef4f0e98306ce6c798f83f95d0c1b17442b) Cave icon: a rocky outcrop with a cave in its flank, not a tent
- [`705d3b2`](../../../../commit/705d3b2678fe4bbb19d561c0fb14c02cd20be0e3) Merge work/batched-releases-20261203-220756: releases batched every 6 h, only when the addon changed, with player-facing changelogs
- [`5bd9f68`](../../../../commit/5bd9f68c85e565148c7501fe05eb7333d028ef78) Batched releases: every 6 h, only when the built addon changed, with player-facing changelogs
- [`73dc4e7`](../../../../commit/73dc4e74993bd9266f230592fda64269a6e60fd1) Hand-checked monster levels for kill quests QuestieDB gives no fight
- [`d55a6c7`](../../../../commit/d55a6c7dca839ab5985506b1b6589971b9fbaac8) Guide routes rebuilt for 467dcf3
- [`6cc01b9`](../../../../commit/6cc01b9b456301269d8aa04937d25858863a7cc7) Rollout lookahead experiment: the k best first picks each judged with 2 more greedy picks
- [`470168e`](../../../../commit/470168ed9c48925eb72e303a1b4fc7a29c25fd15) Guide routes rebuilt for d3b998f
- [`d6a99a6`](../../../../commit/d6a99a666742f8ad3f715a636346410666774369) Merge work/plan-extend-on-20261203-211832: plans that run out early fill on to the lookahead with the fallback's rules
- [`20708c0`](../../../../commit/20708c0faba815b068dcfac261ff1734e286b048) Plans that run out of quests early fill on to the lookahead with the fallback's rules
- [`4c84471`](../../../../commit/4c844710e6c92f4b59c6752ca9ac4210a40ad4a5) Guide routes rebuilt for 7afa914
- [`823cc23`](../../../../commit/823cc23868b8c58a359064eb274c71a6546e604b) Merge work/loot-sack-icon-20261203-211814: Loot icon redrawn as the game's loot-cursor sack in our gold
- [`4bee9a2`](../../../../commit/4bee9a274cdcf48731e4dbb4fa40bb5101dee2fb) Share where-is-the-NPC hints across every quest that uses the NPC there
- [`275a621`](../../../../commit/275a621f14ba8635fc49e850e40e864e6db85590) Loot icon: a tied sack after the game's loot-cursor bag, in our gold
- [`02dd780`](../../../../commit/02dd78040a1adbd8c51f22447b811ae0b778c466) Plan extension experiment: fill a plan that ran out early on to the lookahead with the fallback's bars (extend, extendFb)
- [`2ec57a3`](../../../../commit/2ec57a37714d91522dd3636aafed3eea0e84fb5a) Guide routes rebuilt for bedd25a
- [`bf168ff`](../../../../commit/bf168ffc9c83f7e0948aae631f0bbbac09a7dcd8) Not-offered safety net rechecks after 2 s and names the quest ids
- [`62e0a9b`](../../../../commit/62e0a9b2b773dd6e445a10873362fe32d5a23228) Merge work/seeking-caitlin-chain-20261203-205628: Seeking Caitlin is a breadcrumb for Lost in the Thicket Things
- [`73d6a51`](../../../../commit/73d6a51c2e51af67ee8cdbccc87611535d17bd52) Seeking Caitlin is a breadcrumb for Lost in the Thicket Things
- [`4214579`](../../../../commit/421457994e5fe7de74b109e5e62323f02e1e3cb3) Guide routes rebuilt for afe2e46
- [`dc8ba77`](../../../../commit/dc8ba7725ead0d828d0a4eac3e46bc2a32332824) Don't mark a quest closed when its giver's gossip returns right after the accept
- [`3694722`](../../../../commit/3694722076903403d4bb59b3c70fc512aa42f37d) Merge work/cave-waypoint-snap-20261203-204531: one shared point per cave entrance, snapping for future ones, giver waypoints due until the accept
- [`e148db2`](../../../../commit/e148db2493754336eeb7488dd6f4e2122664216d) Snap nearby waypoints of different quests together; giver waypoints due until the accept
- [`227646e`](../../../../commit/227646e9efb6687e0ed40bfee165e86e05f3496c) Cave waypoints of different quests at one place share one coordinate
- [`6f4f7f0`](../../../../commit/6f4f7f032bdce3f3b5459e3876a70174e374ba8f) Guide routes rebuilt for af57b5d
- [`d7f33d1`](../../../../commit/d7f33d16d874ab776fad54100b36369385046209) Save settings per character instead of account-wide
- [`03f0b92`](../../../../commit/03f0b92ada6344c5245a9346d086eab7dcb2cd7b) Give the search row its own side edges and a lighter idle fill
- [`1cd5a4e`](../../../../commit/1cd5a4e440a7434de5ffaa8de01ec05fdd4b5f62) Guide routes rebuilt for b7a375a
- [`3933259`](../../../../commit/3933259d648adc56f648c949876c6c6757c24a51) Merge work/hearthstone-option-label-20261203-201158: rename the hearthstone option to Route hearthstone changes
- [`7eaf6c7`](../../../../commit/7eaf6c7ff952eef86362b56366da4ce0cf05e121) Rename the hearthstone option to Route hearthstone changes
- [`0e8c675`](../../../../commit/0e8c675c4e085fcc78751ae99d8796e67f0cf7c6) Make the search row full width and flush in the route and settings windows
- [`b3a600f`](../../../../commit/b3a600f9903c6976700fec3eea296e0ac1a57836) Keep the full route window fully on top of settings
- [`6069b8a`](../../../../commit/6069b8acb560a70a9e846b4604309263fc02f75a) Guide routes rebuilt for a99381a
- [`4f9f0db`](../../../../commit/4f9f0db88a9d65bbab320c8dfa5a26abfcba497a) Stop the endless level-drift re-plan with a full quest log
- [`f9ec16f`](../../../../commit/f9ec16f8e6c9162d6354fa7b14db37d3a0c921bd) Add a setting to turn off setting the hearthstone in the route
- [`133164a`](../../../../commit/133164a8cc05f94b2cc47be59635ccec7080015a) Route the turn-in of complete dungeon and elite quests in the log with those options off
- [`bbc9a57`](../../../../commit/bbc9a57f89c2ea9b4dc402ec0ad055a98da8c02a) Guide routes rebuilt for 75ace89
- [`9afee27`](../../../../commit/9afee273c5c5433755f2c43b0d8a2a542c8feb35) Quest log limit setting: a 10-40 slider (default 40) the plan keeps the log under
- [`ed49761`](../../../../commit/ed497618376fe7e8ebf631f59138ab78d5e20ec1) Settings window gets the full route window's search box

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 2172.7 h → 2258.8 h in all (+3.96%), faster in 3, slower in 9 of 12.
**Hours to gain 5 levels:** mean +9.69%, median -3.05%; faster in 31, slower in 13, about equal in 0 of 44.
**First-plan score:** mean -1.75%, median +1.12%.
**Planner CPU:** head/base 1.69x (geometric mean). **Worst frame slice:** base 16 ms, head 25 ms (median 12 → 13 ms).
**Walked steps identical:** 0 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 17%, `[string "<python>"]:1065 buildFollowups` 11%, `[string "<python>"]:301 vec` 10%, `[string "<python>"]:67 find` 8%, `[string "<python>"]:62 num3` 7%, `[string "<python>"]:351 secondsKeyed` 4%, `[string "<python>"]:2575 warmSeed` 3%, `[string "<python>"]:821 questStops` 3%, `[string "<python>"]:156 walkYards` 3%, `[string "<python>"]:468 objStops` 3%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 1.26 | 2.59 | +105.6% | -44.5% | 0s → 0s | 14 → 12 ms | changed |
| Orc-8-s15 | 6.30 | 6.08 | -3.4% | -10.8% | 2s → 1s | 7 → 11 ms | changed |
| Orc_D-15-s40 | 9.59 | 8.95 | -6.6% | +1.5% | 4s → 6s | 10 → 12 ms | changed |
| Orc_D-22-s0 | 13.88 | 13.67 | -1.5% | -21.1% | 3s → 8s | 14 → 12 ms | changed |
| Orc_D-30-s15 | 18.78 | 18.86 | +0.4% | +6.8% | 13s → 7s | 13 → 12 ms | changed |
| Orc_D-38-s40 | 20.25 | 18.55 | -8.4% | +1.4% | 17s → 16s | 8 → 10 ms | changed |
| Orc_D-45-s0 | 23.06 | 20.92 | -9.3% | -0.8% | 6s → 10s | 11 → 16 ms | changed |
| Orc_D-52-s15 | 27.73 | 28.49 | +2.7% | +3.0% | 21s → 23s | 13 → 11 ms | changed |
| Undead-1-s0 | 1.56 | 3.09 | +98.5% | -68.5% | 0s → 3s | 14 → 12 ms | changed |
| Undead-8-s40 | 5.04 | 5.80 | +15.2% | -20.3% | 2s → 4s | 8 → 11 ms | changed |
| Undead-15-s0 | 9.35 | 9.14 | -2.3% | +12.1% | 3s → 6s | 8 → 12 ms | changed |
| Undead-22-s15 | 13.43 | 12.54 | -6.6% | +9.4% | 2s → 6s | 13 → 23 ms | changed |
| Undead-30-s40 | 18.06 | 17.51 | -3.1% | +7.4% | 7s → 15s | 12 → 15 ms | changed |
| Undead-38-s0 | 19.84 | 18.95 | -4.5% | +15.1% | 7s → 7s | 10 → 12 ms | changed |
| Undead-45-s15 | 22.34 | 20.49 | -8.3% | +13.7% | 3s → 12s | 10 → 25 ms | changed |
| Undead-52-s40 | 24.79 | 26.21 | +5.7% | -10.4% | 13s → 21s | 14 → 12 ms | changed |
| Tauren-1-s0 | 1.60 | 3.40 | +112.8% | -35.7% | 0s → 0s | 15 → 13 ms | changed |
| Tauren-8-s0 | 5.87 | 5.10 | -13.2% | +6.9% | 2s → 4s | 8 → 13 ms | changed |
| Tauren-15-s15 | 8.78 | 10.28 | +17.0% | -11.9% | 2s → 9s | 9 → 12 ms | changed |
| Tauren-22-s40 | 13.57 | 12.65 | -6.8% | +5.6% | 2s → 10s | 14 → 19 ms | changed |
| Tauren-30-s0 | 17.14 | 20.82 | +21.5% | -11.9% | 11s → 10s | 13 → 15 ms | changed |
| Tauren-38-s15 | 20.08 | 19.41 | -3.4% | +15.2% | 6s → 13s | 7 → 12 ms | changed |
| Tauren-45-s40 | 22.54 | 20.04 | -11.1% | -0.2% | 5s → 15s | 10 → 13 ms | changed |
| Tauren-52-s0 | 26.93 | 29.66 | +10.1% | -18.7% | 11s → 13s | 13 → 11 ms | changed |
| Human-1-s0 | 1.43 | 1.85 | +29.6% | -4.7% | 6s → 4s | 15 → 12 ms | changed |
| Human-8-s15 | 5.53 | 5.18 | -6.3% | -9.3% | 3s → 4s | 8 → 12 ms | changed |
| Human_D-15-s40 | 8.66 | 8.17 | -5.6% | +2.3% | 10s → 7s | 9 → 16 ms | changed |
| Human_D-22-s0 | 12.58 | 12.54 | -0.3% | +2.9% | 7s → 8s | 14 → 12 ms | changed |
| Human_D-30-s15 | 17.54 | 14.28 | -18.6% | +52.2% | 8s → 17s | 13 → 17 ms | changed |
| Human_D-38-s40 | 19.45 | 19.44 | -0.1% | -6.7% | 22s → 30s | 13 → 16 ms | changed |
| Human_D-45-s0 | 24.23 | 23.73 | -2.0% | -12.3% | 7s → 19s | 9 → 21 ms | changed |
| Human_D-52-s15 | 28.42 | 28.35 | -0.3% | +12.2% | 15s → 22s | 13 → 21 ms | changed |
| NightElf-1-s0 | 1.46 | 4.78 | +226.4% | -73.7% | 0s → 0s | 13 → 12 ms | changed |
| NightElf-8-s40 | 5.32 | 5.20 | -2.4% | -1.5% | 3s → 3s | 8 → 12 ms | changed |
| NightElf-15-s0 | 9.79 | 8.56 | -12.6% | +19.1% | 5s → 6s | 9 → 11 ms | changed |
| NightElf-22-s15 | 13.07 | 11.76 | -10.1% | +25.3% | 4s → 10s | 13 → 13 ms | changed |
| NightElf-30-s40 | 18.99 | 14.64 | -22.9% | +36.9% | 18s → 14s | 14 → 14 ms | changed |
| NightElf-38-s0 | 20.77 | 20.14 | -3.0% | -10.6% | 6s → 13s | 12 → 13 ms | changed |
| NightElf-45-s15 | 26.58 | 22.99 | -13.5% | -3.0% | 4s → 15s | 9 → 25 ms | changed |
| NightElf-52-s40 | 26.69 | 26.43 | -1.0% | +19.6% | 16s → 18s | 15 → 12 ms | changed |
| Orc-22-behind | 13.37 | 13.83 | +3.5% | -17.1% | 1s → 9s | 14 → 15 ms | changed |
| Human-30-behind | 18.41 | 15.02 | -18.4% | +25.3% | 9s → 9s | 15 → 12 ms | changed |
| Undead-38-behind | 19.94 | 18.91 | -5.2% | +0.8% | 6s → 7s | 8 → 12 ms | changed |
| NightElf-15-behind | 9.22 | 8.08 | -12.4% | +22.1% | 10s → 10s | 14 → 15 ms | changed |
| J-Orc | 177.11 | 189.08 | +6.8% | -44.5% | 30s → 36s | 11 → 11 ms | changed |
| J-Orc_D | 174.16 | 182.40 | +4.7% | -44.6% | 72s → 81s | 14 → 16 ms | changed |
| J-Undead | 173.63 | 188.12 | +8.3% | -68.5% | 26s → 50s | 16 → 14 ms | changed |
| J-Tauren | 178.78 | 189.97 | +6.3% | -35.7% | 28s → 78s | 14 → 22 ms | changed |
| J-Troll | 178.46 | 189.13 | +6.0% | -44.5% | 30s → 55s | 9 → 21 ms | changed |
| J-SkyborneH | 178.19 | 191.89 | +7.7% | -70.3% | 22s → 38s | 12 → 10 ms | changed |
| J-Human | 182.66 | 180.40 | -1.2% | -4.7% | 48s → 55s | 11 → 16 ms | changed |
| J-Human_D | 184.18 | 187.01 | +1.5% | -4.7% | 93s → 96s | 9 → 14 ms | changed |
| J-NightElf | 185.71 | 206.41 | +11.1% | -73.7% | 44s → 70s | 12 → 20 ms | changed |
| J-Dwarf | 185.16 | 179.60 | -3.0% | -75.0% | 34s → 92s | 8 → 24 ms | changed |
| J-Gnome | 186.36 | 179.12 | -3.9% | -75.0% | 40s → 81s | 11 → 17 ms | changed |
| J-SkyborneA | 188.26 | 195.64 | +3.9% | -64.8% | 27s → 52s | 10 → 12 ms | changed |

</details>


## Against the RestedXP guides

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 197.66 | 179.60 | -9.1% | 3.4 / 10.0 | 18.3 / 24.9 | 46.1 / 48.8 | 84.4 / 75.0 | 132.4 / 117.1 | 1080 | 20 | 18 quests not in our data, 4 before our prereqs, 130 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Gnome | 45 | 60 | 197.66 | 179.12 | -9.4% | 3.4 / 10.0 | 18.3 / 24.9 | 46.1 / 48.8 | 84.4 / 74.8 | 132.4 / 116.0 | 1080 | 20 | 18 quests not in our data, 4 before our prereqs, 130 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Human | 44 | 60 | 197.99 | 180.40 | -8.9% | 5.5 / 6.9 | 19.4 / 21.8 | 47.7 / 45.7 | 85.3 / 73.1 | 133.6 / 114.2 | 1088 | 0 | 20 quests not in our data, 4 before our prereqs, 128 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| NightElf | 43 | 60 | 197.97 | 206.41 | +4.3% | 4.5 / 24.5 | 18.5 / 38.5 | 46.4 / 61.8 | 84.0 / 94.3 | 132.5 / 137.7 | 1069 | 78 | 18 quests not in our data, 3 before our prereqs, 124 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Orc | 37 | 60 | 171.74 | 189.08 | +10.1% | 4.4 / 7.0 | 17.7 / 23.5 | 39.0 / 54.1 | 74.1 / 95.1 | 118.8 / 133.6 | 963 | 13 | 8 quests not in our data, 5 before our prereqs, 88 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (149 min) |
| SkyborneA | 43 | 60 | 197.77 | 195.64 | -1.1% | 3.5 / 9.1 | 18.4 / 23.7 | 45.6 / 46.7 | 84.8 / 79.8 | 133.0 / 123.7 | 1092 | 0 | 28 quests not in our data, 4 before our prereqs, 123 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| SkyborneH | 35 | 60 | 169.78 | 191.89 | +13.0% | 4.3 / 12.0 | 17.3 / 28.0 | 38.3 / 59.4 | 72.9 / 98.3 | 117.5 / 137.0 | 966 | 0 | 20 quests not in our data, 4 before our prereqs, 85 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (145 min) |
| Tauren | 34 | 60 | 171.64 | 189.97 | +10.7% | 4.1 / 7.4 | 18.9 / 23.9 | 39.4 / 57.1 | 74.3 / 95.5 | 119.0 / 134.2 | 932 | 12 | 9 quests not in our data, 4 before our prereqs, 88 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (146 min) |
| Troll | 37 | 60 | 171.74 | 189.13 | +10.1% | 4.4 / 7.0 | 17.7 / 24.3 | 39.0 / 57.9 | 74.1 / 95.8 | 118.8 / 133.5 | 963 | 13 | 8 quests not in our data, 5 before our prereqs, 88 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (149 min) |
| Undead | 35 | 60 | 170.34 | 188.12 | +10.4% | 4.5 / 9.6 | 18.3 / 25.3 | 39.1 / 55.9 | 73.4 / 94.1 | 118.2 / 131.3 | 960 | 0 | 8 quests not in our data, 4 before our prereqs, 88 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (145 min) |

**All races, to where RestedXP ends:** RestedXP 1844.3 h, ours (head) 1889.4 h (+2.4%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 1889.4 h (10 races) | 1844.3 h | +2.4% |
