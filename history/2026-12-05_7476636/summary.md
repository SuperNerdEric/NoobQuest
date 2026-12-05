# Benchmark of main at 7476636 (2026-12-05)

Compared with the run before: `2026-12-04_f701e15` (base) → this run (head).

**Commits since then that touch code or data:**

- [`a2cdf3d`](../../../../commit/a2cdf3daa889511eea56d398a4a9a7ad96cf46de) Guide routes rebuilt for 7824d79
- [`7824d79`](../../../../commit/7824d797e1023a726bcdab58bb4c92449524ad60) Merge work/fire-plume-via-20261205-000956: Fire Plume Ridge summit quests take the real path up
- [`18de25d`](../../../../commit/18de25d427b279b9d6ae8e86268658abb4f4188c) Route Fire Plume Ridge summit quests up the real path (974, 4502)
- [`7b7ec34`](../../../../commit/7b7ec3477ab54cfae1400a9da7428f303f732757) Zone-first planner experiment (R.X.zone, off) and zone switches in the benchmark
- [`e51911e`](../../../../commit/e51911eb0d8c9d2b1a7865a14c8ea87cbafb0220) Objective steps done with an item say Use <item>; show the objective name, not the whole quest text
- [`cf82b44`](../../../../commit/cf82b44a76b7c476ca0e6031f00b22d2878b9aab) Guide routes rebuilt for 5383a3d
- [`5fde0c7`](../../../../commit/5fde0c75d85e8d81a9b1b9d294a9c4d7ec51bb58) Arrow icon for the Stone Circle chest step (quest 3444 N1)
- [`ef4ec0b`](../../../../commit/ef4ec0bdddd0737747e15d92f961e61cfd92aab6) Plan the next step's route ahead so the arrow points the way at once
- [`38a6dd2`](../../../../commit/38a6dd2651992e04d1da9107cc0059ec6cf95ba1) Guide routes rebuilt for ce450f8
- [`0f2c5a7`](../../../../commit/0f2c5a72f752a99f9754720332f6477e53a09a3a) Drop the guide/live route label from the main panel header
- [`1ba0e05`](../../../../commit/1ba0e05532499ea49b58688eab5bba8f211eb51d) The Stone Circle: step to loot it from Marvon's Chest outside the workshop
- [`793a119`](../../../../commit/793a119c9f6ce4ca6feaf423b75f3cc69ea1a52e) Merge work/drop-not-planned-lines-20261204-164732: no 'not planned' chat lines after a re-plan
- [`daa5312`](../../../../commit/daa5312b58884fe5652d3b591430a00c7f509024) Drop the 'not planned: ...' chat lines after a re-plan
- [`671724f`](../../../../commit/671724f3f1d089e7923614d9f8105762521746fb) Guide routes rebuilt for bdef714
- [`29c2ce7`](../../../../commit/29c2ce7aaf5bb435cbb2bc17d148b148da608e80) Quieter re-plan chat: one line why, one line which route
- [`00e7a07`](../../../../commit/00e7a07c24df1ca118d3667499ba9a017233c63f) Chain window: Escape closes it alone, the next Escape the full route
- [`0ad509c`](../../../../commit/0ad509c2ecc92b8445bb90acc0c323b1fa57cc7d) Guide routes rebuilt for 3ec0940
- [`f9ad118`](../../../../commit/f9ad118686ae0fe170d0d4e6e5fc2b1569267029) Full route: chain mark after chained quests opens a quest chain window
- [`b820920`](../../../../commit/b8209205751f9919adc978e7ab4351df691f113f) Guide routes rebuilt for b94700a
- [`638091d`](../../../../commit/638091d87156d7d4a085118f16ba8dc2921f0aaa) Pamela's Doll: hand-entered fight level for the Ghost of the Past (55) that looting the doll pieces spawns
- [`f83e075`](../../../../commit/f83e0750fc9ecb59d08c2537d246efdc5edf5357) Guide routes rebuilt for 9345f17
- [`9345f17`](../../../../commit/9345f17a6cb58952fd3c2654ac4c487aec8b746d) Merge work/drop-yields-20261204-144316: dropped quest items counted by their real stack size
- [`721f280`](../../../../commit/721f280a3f1dc1ac44ce9fbadec0d0668b027537) Drop yields: hand-read drop rate and stack size per item, and a check for big unread farms
- [`7a57441`](../../../../commit/7a57441df433e5320636ee06e1583c3def7917bd) Guide routes rebuilt for 356a2e5
- [`a3d7dc4`](../../../../commit/a3d7dc4f70de8eccb41e8c294f627e463fb98cb9) Quest DB rebuilt: hostiles out to 100 yd
- [`60186a5`](../../../../commit/60186a5307c7fef018f6407f629c47f2c815d279) Elite packs count within the player's objective radius; radius default 30 yd, up to 100

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 2297.3 h → 2424.2 h in all (+5.53%), faster in 0, slower in 12 of 12.
**Hours to gain 5 levels:** mean +17.05%, median +12.01%; faster in 5, slower in 37, about equal in 2 of 44.
**First-plan score:** mean -4.78%, median -5.84%.
**Planner CPU:** head/base 0.64x (geometric mean). **Worst frame slice:** base 19 ms, head 20 ms (median 14 → 13 ms).
**Walked steps identical:** 2 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:301 vec` 19%, `[string "<python>"]:62 num3` 12%, `[string "<python>"]:47 initWalks` 12%, `[string "<python>"]:67 find` 9%, `[string "<python>"]:1234 buildFollowups` 8%, `[string "<python>"]:156 walkYards` 5%, `[string "<python>"]:182 Usable` 4%, `[string "<python>"]:590 objStops` 3%, `[string "<python>"]:351 secondsKeyed` 3%, `[string "<python>"]:518 viaStop` 2%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 3.68 | 3.52 | -4.5% | +7.2% | 2s → 2s | 9 → 11 ms | changed |
| Orc-8-s15 | 5.18 | 6.26 | +20.7% | +12.7% | 5s → 5s | 17 → 17 ms | changed |
| Orc_D-15-s40 | 8.35 | 9.59 | +14.8% | -7.1% | 10s → 7s | 15 → 14 ms | changed |
| Orc_D-22-s0 | 17.14 | 21.88 | +27.6% | -2.5% | 11s → 1s | 14 → 12 ms | changed |
| Orc_D-30-s15 | 17.98 | 21.73 | +20.8% | -9.4% | 6s → 7s | 11 → 17 ms | changed |
| Orc_D-38-s40 | 18.09 | 19.33 | +6.9% | -11.9% | 21s → 18s | 14 → 17 ms | changed |
| Orc_D-45-s0 | 20.26 | 23.36 | +15.3% | -8.8% | 19s → 8s | 15 → 13 ms | changed |
| Orc_D-52-s15 | 23.33 | 34.93 | +49.7% | -21.6% | 33s → 12s | 13 → 12 ms | changed |
| Undead-1-s0 | 3.63 | 3.75 | +3.2% | -3.4% | 2s → 2s | 12 → 11 ms | changed |
| Undead-8-s40 | 5.00 | 6.21 | +24.1% | -19.5% | 5s → 1s | 14 → 16 ms | changed |
| Undead-15-s0 | 8.76 | 10.07 | +14.9% | -22.6% | 8s → 4s | 12 → 13 ms | changed |
| Undead-22-s15 | 14.15 | 19.57 | +38.3% | -20.5% | 10s → 2s | 14 → 12 ms | changed |
| Undead-30-s40 | 18.35 | 18.64 | +1.6% | +6.3% | 11s → 9s | 10 → 20 ms | changed |
| Undead-38-s0 | 20.45 | 20.30 | -0.7% | -18.9% | 10s → 12s | 14 → 14 ms | changed |
| Undead-45-s15 | 20.52 | 21.25 | +3.5% | +2.8% | 16s → 11s | 16 → 13 ms | changed |
| Undead-52-s40 | 24.73 | 28.12 | +13.7% | +34.2% | 25s → 20s | 13 → 14 ms | changed |
| Tauren-1-s0 | 2.22 | 2.22 | +0.0% | +0.0% | 0s → 0s | 8 → 13 ms | same |
| Tauren-8-s0 | 5.22 | 6.46 | +23.8% | -14.9% | 1s → 5s | 10 → 15 ms | changed |
| Tauren-15-s15 | 9.86 | 10.58 | +7.4% | -5.9% | 9s → 5s | 16 → 13 ms | changed |
| Tauren-22-s40 | 11.73 | 21.89 | +86.5% | -32.6% | 9s → 4s | 14 → 12 ms | changed |
| Tauren-30-s0 | 23.25 | 20.30 | -12.7% | +22.9% | 8s → 3s | 11 → 10 ms | changed |
| Tauren-38-s15 | 19.20 | 20.22 | +5.3% | -6.2% | 10s → 13s | 14 → 15 ms | changed |
| Tauren-45-s40 | 20.10 | 20.62 | +2.6% | +2.5% | 22s → 15s | 17 → 15 ms | changed |
| Tauren-52-s0 | 27.52 | 38.86 | +41.2% | +5.9% | 22s → 3s | 13 → 12 ms | changed |
| Human-1-s0 | 3.44 | 3.42 | -0.7% | -9.7% | 3s → 2s | 13 → 9 ms | changed |
| Human-8-s15 | 4.72 | 4.51 | -4.6% | +5.8% | 5s → 5s | 11 → 11 ms | changed |
| Human_D-15-s40 | 7.33 | 8.58 | +17.1% | -6.6% | 10s → 12s | 17 → 10 ms | changed |
| Human_D-22-s0 | 10.94 | 13.94 | +27.5% | -2.1% | 11s → 9s | 15 → 13 ms | changed |
| Human_D-30-s15 | 14.54 | 16.33 | +12.3% | -6.1% | 14s → 11s | 13 → 17 ms | changed |
| Human_D-38-s40 | 18.70 | 19.83 | +6.0% | +5.4% | 20s → 30s | 16 → 12 ms | changed |
| Human_D-45-s0 | 21.56 | 35.23 | +63.4% | +9.1% | 26s → 10s | 14 → 11 ms | changed |
| Human_D-52-s15 | 27.63 | 42.31 | +53.1% | -36.6% | 30s → 8s | 16 → 11 ms | changed |
| NightElf-1-s0 | 2.80 | 2.80 | +0.0% | +4.5% | 3s → 2s | 16 → 10 ms | same |
| NightElf-8-s40 | 5.14 | 5.74 | +11.6% | -9.4% | 5s → 5s | 12 → 10 ms | changed |
| NightElf-15-s0 | 7.90 | 8.31 | +5.1% | +7.8% | 14s → 10s | 14 → 13 ms | changed |
| NightElf-22-s15 | 10.95 | 12.72 | +16.2% | -10.4% | 10s → 8s | 15 → 13 ms | changed |
| NightElf-30-s40 | 15.50 | 15.63 | +0.8% | -4.3% | 12s → 10s | 13 → 9 ms | changed |
| NightElf-38-s0 | 19.40 | 20.06 | +3.4% | +1.2% | 18s → 12s | 12 → 14 ms | changed |
| NightElf-45-s15 | 21.38 | 36.17 | +69.2% | -5.7% | 23s → 12s | 15 → 16 ms | changed |
| NightElf-52-s40 | 27.02 | 30.44 | +12.6% | -7.4% | 29s → 22s | 14 → 12 ms | changed |
| Orc-22-behind | 14.45 | 18.51 | +28.1% | -31.4% | 7s → 2s | 12 → 11 ms | changed |
| Human-30-behind | 15.00 | 16.05 | +7.0% | +9.5% | 15s → 15s | 13 → 12 ms | changed |
| Undead-38-behind | 18.47 | 20.64 | +11.8% | -5.2% | 12s → 10s | 16 → 13 ms | changed |
| NightElf-15-behind | 7.52 | 7.97 | +5.9% | -7.8% | 9s → 7s | 15 → 11 ms | changed |
| J-Orc | 200.24 | 204.16 | +2.0% | +7.2% | 64s → 32s | 16 → 19 ms | changed |
| J-Orc_D | 190.41 | 195.91 | +2.9% | +7.2% | 81s → 37s | 15 → 10 ms | changed |
| J-Undead | 199.18 | 207.39 | +4.1% | -3.4% | 69s → 24s | 15 → 19 ms | changed |
| J-Tauren | 192.74 | 195.45 | +1.4% | +0.0% | 58s → 30s | 17 → 10 ms | changed |
| J-Troll | 197.31 | 202.42 | +2.6% | +3.4% | 62s → 33s | 19 → 19 ms | changed |
| J-SkyborneH | 198.06 | 200.32 | +1.1% | +9.7% | 42s → 28s | 17 → 13 ms | changed |
| J-Human | 181.60 | 199.17 | +9.7% | -9.7% | 92s → 60s | 16 → 18 ms | changed |
| J-Human_D | 193.06 | 203.45 | +5.4% | -9.7% | 111s → 58s | 18 → 14 ms | changed |
| J-NightElf | 179.96 | 200.32 | +11.3% | +4.5% | 102s → 43s | 15 → 12 ms | changed |
| J-Dwarf | 193.02 | 204.50 | +5.9% | +0.6% | 80s → 49s | 11 → 14 ms | changed |
| J-Gnome | 195.11 | 204.47 | +4.8% | +0.6% | 99s → 61s | 13 → 13 ms | changed |
| J-SkyborneA | 176.63 | 206.69 | +17.0% | -4.6% | 61s → 50s | 14 → 11 ms | changed |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** +3.5% the run before → +9.5% now (ours 1913.8 → 2024.9 h, RestedXP 1848.3 → 1848.9 h, 10 races).

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 197.66 | 204.50 | +3.5% | 3.4 / 8.1 | 17.9 / 23.1 | 45.9 / 55.3 | 83.8 / 92.1 | 132.7 / 142.7 | 1076 | 24 | 22 quests not in our data, 4 before our prereqs, 127 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Gnome | 45 | 60 | 197.66 | 204.47 | +3.4% | 3.4 / 8.1 | 17.9 / 23.1 | 45.9 / 55.3 | 83.8 / 92.1 | 132.7 / 142.5 | 1076 | 24 | 22 quests not in our data, 4 before our prereqs, 127 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Human | 44 | 60 | 198.01 | 199.17 | +0.6% | 5.5 / 8.4 | 19.0 / 24.1 | 47.3 / 52.6 | 84.8 / 88.6 | 133.7 / 137.7 | 1084 | 4 | 24 quests not in our data, 4 before our prereqs, 125 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| NightElf | 43 | 60 | 198.01 | 200.32 | +1.2% | 4.5 / 8.2 | 18.1 / 22.8 | 46.0 / 53.2 | 83.4 / 89.9 | 132.7 / 138.9 | 1065 | 82 | 22 quests not in our data, 3 before our prereqs, 121 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Orc | 37 | 60 | 172.55 | 204.16 | +18.3% | 4.4 / 12.9 | 17.8 / 29.1 | 39.1 / 59.1 | 74.7 / 102.5 | 119.4 / 144.1 | 961 | 13 | 11 quests not in our data, 5 before our prereqs, 86 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (182 min) |
| SkyborneA | 43 | 60 | 197.87 | 206.69 | +4.5% | 3.5 / 11.3 | 18.1 / 25.0 | 45.4 / 56.4 | 84.1 / 92.0 | 133.4 / 145.3 | 1088 | 0 | 32 quests not in our data, 4 before our prereqs, 120 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| SkyborneH | 35 | 60 | 170.68 | 200.32 | +17.4% | 4.3 / 11.9 | 17.3 / 28.3 | 38.4 / 58.7 | 73.5 / 97.0 | 118.3 / 137.4 | 964 | 0 | 23 quests not in our data, 4 before our prereqs, 83 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (178 min) |
| Tauren | 34 | 60 | 172.59 | 195.45 | +13.2% | 4.1 / 6.1 | 19.0 / 24.0 | 39.6 / 54.2 | 74.9 / 92.5 | 119.6 / 132.8 | 931 | 3 | 12 quests not in our data, 4 before our prereqs, 85 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (179 min) |
| Troll | 37 | 60 | 172.55 | 202.42 | +17.3% | 4.4 / 12.7 | 17.8 / 30.0 | 39.1 / 60.3 | 74.7 / 98.7 | 119.4 / 139.1 | 961 | 13 | 11 quests not in our data, 5 before our prereqs, 86 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (182 min) |
| Undead | 35 | 60 | 171.30 | 207.39 | +21.1% | 4.5 / 12.0 | 18.1 / 28.7 | 39.3 / 59.4 | 74.1 / 101.3 | 119.0 / 142.4 | 959 | 0 | 11 quests not in our data, 4 before our prereqs, 86 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (177 min) |

**All races, to where RestedXP ends:** RestedXP 1848.9 h, ours (head) 2024.9 h (+9.5%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 2024.9 h (10 races) | 1848.9 h | +9.5% |
