# Benchmark of main at 764d624 (2026-12-08)

Compared with the run before: `2026-12-07_4a3ac36` (base) → this run (head).

**Commits since then that touch code or data:**

- [`764d624`](../../../../commit/764d624a6660104b569540e1485013e1800bfb57) Guide routes rebuilt for 644a58a
- [`240cbb8`](../../../../commit/240cbb8d4cd3f4ba1d5c2537001d9c21aa133fd9) Drop the zone-first experiment switches; bench variants modeZone / modeNear
- [`4e8a89a`](../../../../commit/4e8a89a3f23df4ab8980ed93ce182486741b7fd8) Zone by zone: value a quest's chain with follow-ups in any zone
- [`6e85c3b`](../../../../commit/6e85c3b9c841cdc84fe489e2f47d216c66ffa569) Zone by zone: log quests count where their objectives are; zones compete by their planned visits
- [`a501176`](../../../../commit/a5011762360f99708e477c9a9f793ebaa5d68281) Merge work/questie-refresh-20261208-105815: QuestieDB data refreshed
- [`d8a08c3`](../../../../commit/d8a08c321529accf9c91fff319bb00c0930b98f5) Arrow icons: Strange Pylons and Power Wash got object/item objectives in the Questie refresh (all Travel, like their old explore objective)
- [`bba7dde`](../../../../commit/bba7dded4f049970200b0728ff302d7308c7b344) Zone by zone: plan visit after visit up to the Plan ahead quest count
- [`b8e1d73`](../../../../commit/b8e1d73dd9aedaed20de6459485c853640976424) Questie refresh: last 14 quests read on live pages; zone 1216 as quest zone is Timbermaw Hold, not a dungeon
- [`b063ca8`](../../../../commit/b063ca8a0a34a5e8e99af17dd10da7295bc64578) Questing mode: Zone by zone (the zone-first planner, second try) and a segmented mode picker
- [`b190d40`](../../../../commit/b190d400cf8f5e3257ae3d7feca2343065720e26) Questie refresh (WIP): re-extract QuestieDB Forever; hand-read counts for 60 quests, XP for 5 live pages
- [`3c69f02`](../../../../commit/3c69f02481444bdf88a247a1a1007c0928ad5d52) Crypts, cellars, basements and the catacombs wear the cave icon again
- [`958ab65`](../../../../commit/958ab655f66825a18466489f6c668367926af4b7) Merge work/cave-icon-audit-20261208-104545: non-cave waypoints use the flag icon
- [`9e1b651`](../../../../commit/9e1b651f7a0d426e0a897f61db8ad93e97c2d60d) Waypoints that aren't caves wear the flag icon, not the cave
- [`bf426b9`](../../../../commit/bf426b99efe3bbc954b9368b090995f3047e60e8) Praise: Thousand Needles one is Horde, Redridge one Alliance; both need Anywhere But Here first
- [`a7d0df8`](../../../../commit/a7d0df821e943fbaca8d71a1305202cd5bda9a76) Shortest near me: default XP threshold 50% (characters on the old 100% default move to it)
- [`d5d06be`](../../../../commit/d5d06bef9b2761037f624f4b2d5e76a2f82692a3) Questing mode row: shorter buttons and description so neither is cut off
- [`e82142e`](../../../../commit/e82142e1f9e1d602b7302003eb16b8bba24dcbee) Quests of several dungeons: ride along with whichever run the plan has
- [`9de174f`](../../../../commit/9de174f6b07ac26f5925c415343f45eda7fc6518) Merge work/show-me-the-money-real-20261208-085931: Show Me the Money! needs a Tarnished Undermine Real from Blackrock Depths
- [`5b3bf20`](../../../../commit/5b3bf2063b0a5e9204859eba94a1fcfe4ca74eea) Show Me the Money!: needs a Tarnished Undermine Real, looted in the BRD run
- [`30551df`](../../../../commit/30551df8ede450d5f9a51b321cdfd3443fb44d94) Questing mode setting: Best XP (default) or Shortest near me
- [`3b159c6`](../../../../commit/3b159c67f036fd5cacc2465efa11e8f52f311131) Guide routes rebuilt for cef818e
- [`cef818e`](../../../../commit/cef818ea325b0217bdba5bfc2a1fe30851ba1695) Merge work/must-dungeon-chains-20261207-231001: checked dungeons fit quests behind a chain in one run
- [`6e73105`](../../../../commit/6e73105890b2bbd6e1ca7ecf4c8a2f95652f1bc0) Prioritize specific dungeons: fit quests behind a chain in the checked dungeon's run
- [`a710fc9`](../../../../commit/a710fc974a4269df8473eadf13c68c560f3b6ada) Old Habits: offered only once Defeat Nek'rosh is in the log or done
- [`19998f6`](../../../../commit/19998f69a9d79fee0e2ecb08e2e39105548653e9) Prioritize specific dungeons: shorter description that fits on one line
- [`4ae60d9`](../../../../commit/4ae60d972682a959a61af1cd1d9b90334124b4b2) Merge work/only-checked-dungeons-20261207-223930: with dungeons checked under Prioritize specific dungeons, only those are routed
- [`49aa8c7`](../../../../commit/49aa8c72f2f92d10fb3c2be0e9f673d2beb89c0f) Merge work/brm-points-20261207-222817: Blackrock Mountain NPC points at their Wowhead pins
- [`3d594bd`](../../../../commit/3d594bdb3c181315bafd31356c470e03c1f61319) Prioritize specific dungeons: with any dungeon checked, only the checked dungeons are routed
- [`d0bc14d`](../../../../commit/d0bc14d9a3939b89ce3f51f19565345f8a4d8829) Blackrock Mountain points: Bodley and Overmaster Pyron at their Wowhead pins, Scarshield Quartermaster not a dropper
- [`fcd00b5`](../../../../commit/fcd00b558d1e094939a2881fa03fc3fbec4b8fe2) Sub-steps with an item to loot or an objective to watch are not done on arrival
- [`f73c818`](../../../../commit/f73c818ed65e9139ba03d183c7d73799525e9f05) Merge work/pyron-point-20261207-220941: Overmaster Pyron's kill spot; in-log chain steps of checked dungeons planned
- [`d44406f`](../../../../commit/d44406f43eb7ad0cb307ba90160d5ed22321d804) Guide routes rebuilt for 032c68d
- [`32bd7ac`](../../../../commit/32bd7acc9d50fc0ac3aa0b158fdb202f4207b8ca) Overmaster Pyron: kill step in front of the BRD entrance; in-log chain steps of checked dungeons are not unsafe
- [`0b30d5a`](../../../../commit/0b30d5aee839a8b34daf64d5faacd0bc770da68c) Locked Away: arrow icons for its three note steps (diary, Wandering Skeleton, Farmer Dalson)
- [`c1095b6`](../../../../commit/c1095b61753a7902c675a998f719f0a3bd5a168e) Quests picked up inside a checked dungeon: objectives after one run, hand-in on the next
- [`bcec188`](../../../../commit/bcec18866842c6d1f94cf9bb58aca33d9d615d9d) Attunement to the Core is not in WoW Forever yet: hidden
- [`0e39704`](../../../../commit/0e39704518db768b0acff6e3bc712d46f4a23f06) Checked dungeons get as many runs as their quests need
- [`7acf8ad`](../../../../commit/7acf8ad6cc5a52c476d4e0d774b95a836a0a3b95) Reset per-character progress when a character is re-created with the same name

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 2071.5 h → 2088.7 h in all (+0.83%), faster in 3, slower in 9 of 12.
**Hours to gain 5 levels:** mean +1.32%, median +0.85%; faster in 21, slower in 23, about equal in 0 of 44.
**First-plan score:** mean +3.54%, median +0.93%.
**Planner CPU:** head/base 1.02x (geometric mean). **Worst frame slice:** base 23 ms, head 27 ms (median 13 → 14 ms).
**Walked steps identical:** 0 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 25%, `[string "<python>"]:1616 buildFollowups` 15%, `[string "<python>"]:692 objStops` 6%, `[string "<python>"]:2373 scan` 5%, `[string "<python>"]:245 Usable` 4%, `[string "<python>"]:3221 Play` 3%, `[string "<python>"]:333 gateOf` 3%, `[string "<python>"]:74 DungeonOf` 3%, `[string "<python>"]:62 num3` 2%, `[string "<python>"]:792 nearPositions` 2%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 2.55 | 2.57 | +1.1% | -0.5% | 11s → 10s | 14 → 14 ms | changed |
| Orc-8-s15 | 5.29 | 5.49 | +3.8% | +3.0% | 12s → 13s | 12 → 11 ms | changed |
| Orc_D-15-s40 | 8.28 | 8.53 | +3.0% | -7.9% | 15s → 23s | 11 → 15 ms | changed |
| Orc_D-22-s0 | 13.35 | 13.67 | +2.4% | -32.4% | 4s → 4s | 12 → 15 ms | changed |
| Orc_D-30-s15 | 18.54 | 15.75 | -15.0% | +57.6% | 29s → 15s | 17 → 17 ms | changed |
| Orc_D-38-s40 | 16.05 | 15.48 | -3.5% | +4.2% | 55s → 60s | 12 → 10 ms | changed |
| Orc_D-45-s0 | 21.48 | 24.41 | +13.6% | -0.1% | 30s → 30s | 11 → 12 ms | changed |
| Orc_D-52-s15 | 24.30 | 30.57 | +25.8% | -9.3% | 32s → 32s | 11 → 12 ms | changed |
| Undead-1-s0 | 2.72 | 2.65 | -2.3% | -4.5% | 10s → 11s | 12 → 14 ms | changed |
| Undead-8-s40 | 4.49 | 4.98 | +10.9% | -22.3% | 14s → 13s | 12 → 11 ms | changed |
| Undead-15-s0 | 8.22 | 8.05 | -2.0% | +1.8% | 5s → 7s | 12 → 12 ms | changed |
| Undead-22-s15 | 14.82 | 14.59 | -1.5% | -35.1% | 3s → 3s | 12 → 12 ms | changed |
| Undead-30-s40 | 21.26 | 20.26 | -4.7% | +2.6% | 16s → 14s | 18 → 16 ms | changed |
| Undead-38-s0 | 16.93 | 16.59 | -2.0% | +2.5% | 25s → 23s | 12 → 14 ms | changed |
| Undead-45-s15 | 21.39 | 20.70 | -3.2% | +16.2% | 16s → 14s | 12 → 12 ms | changed |
| Undead-52-s40 | 22.33 | 24.72 | +10.7% | +6.6% | 27s → 24s | 13 → 12 ms | changed |
| Tauren-1-s0 | 2.29 | 2.40 | +4.9% | -5.3% | 10s → 11s | 17 → 13 ms | changed |
| Tauren-8-s0 | 4.83 | 5.22 | +8.1% | -10.1% | 11s → 13s | 13 → 12 ms | changed |
| Tauren-15-s15 | 8.14 | 7.85 | -3.6% | +4.2% | 5s → 6s | 12 → 14 ms | changed |
| Tauren-22-s40 | 14.46 | 13.49 | -6.7% | +22.5% | 4s → 6s | 12 → 13 ms | changed |
| Tauren-30-s0 | 18.12 | 18.86 | +4.1% | -1.0% | 6s → 14s | 16 → 17 ms | changed |
| Tauren-38-s15 | 16.90 | 16.11 | -4.7% | +5.9% | 24s → 27s | 13 → 11 ms | changed |
| Tauren-45-s40 | 18.86 | 19.97 | +5.9% | +12.0% | 23s → 31s | 13 → 14 ms | changed |
| Tauren-52-s0 | 31.56 | 28.94 | -8.3% | +27.9% | 5s → 6s | 11 → 12 ms | changed |
| Human-1-s0 | 1.95 | 1.84 | -5.6% | -4.6% | 10s → 11s | 16 → 14 ms | changed |
| Human-8-s15 | 4.66 | 4.37 | -6.2% | -1.8% | 16s → 16s | 17 → 15 ms | changed |
| Human_D-15-s40 | 8.14 | 7.79 | -4.3% | -14.9% | 52s → 65s | 12 → 21 ms | changed |
| Human_D-22-s0 | 11.73 | 11.10 | -5.3% | +12.0% | 28s → 32s | 17 → 17 ms | changed |
| Human_D-30-s15 | 16.12 | 14.93 | -7.4% | +12.3% | 71s → 63s | 16 → 15 ms | changed |
| Human_D-38-s40 | 16.32 | 15.41 | -5.6% | +3.6% | 81s → 52s | 13 → 11 ms | changed |
| Human_D-45-s0 | 22.55 | 26.47 | +17.4% | +0.9% | 30s → 28s | 14 → 12 ms | changed |
| Human_D-52-s15 | 29.79 | 31.50 | +5.7% | +0.2% | 51s → 28s | 12 → 11 ms | changed |
| NightElf-1-s0 | 1.66 | 1.71 | +3.4% | -0.8% | 10s → 12s | 16 → 14 ms | changed |
| NightElf-8-s40 | 4.37 | 4.52 | +3.2% | -0.4% | 16s → 16s | 11 → 11 ms | changed |
| NightElf-15-s0 | 8.42 | 8.63 | +2.4% | +4.0% | 21s → 33s | 13 → 11 ms | changed |
| NightElf-22-s15 | 13.37 | 12.83 | -4.1% | +3.5% | 12s → 12s | 15 → 19 ms | changed |
| NightElf-30-s40 | 15.10 | 15.54 | +2.9% | -7.6% | 38s → 39s | 16 → 15 ms | changed |
| NightElf-38-s0 | 16.70 | 16.80 | +0.6% | +20.6% | 21s → 21s | 10 → 12 ms | changed |
| NightElf-45-s15 | 26.85 | 29.15 | +8.6% | -1.3% | 11s → 13s | 12 → 10 ms | changed |
| NightElf-52-s40 | 25.89 | 30.69 | +18.5% | -4.2% | 24s → 27s | 10 → 20 ms | changed |
| Orc-22-behind | 14.46 | 14.29 | -1.2% | +92.2% | 4s → 5s | 16 → 17 ms | changed |
| Human-30-behind | 15.72 | 16.33 | +3.9% | -3.3% | 22s → 21s | 12 → 9 ms | changed |
| Undead-38-behind | 16.10 | 16.29 | +1.2% | +5.9% | 27s → 32s | 14 → 13 ms | changed |
| NightElf-15-behind | 8.41 | 7.83 | -7.0% | +0.9% | 27s → 30s | 12 → 11 ms | changed |
| J-Orc | 170.59 | 171.93 | +0.8% | -0.5% | 105s → 103s | 19 → 16 ms | changed |
| J-Orc_D | 162.67 | 168.13 | +3.4% | -0.5% | 320s → 307s | 17 → 15 ms | changed |
| J-Undead | 174.35 | 171.88 | -1.4% | -4.5% | 72s → 78s | 21 → 13 ms | changed |
| J-Tauren | 174.67 | 170.31 | -2.5% | -5.3% | 73s → 73s | 16 → 16 ms | changed |
| J-Troll | 175.11 | 176.33 | +0.7% | -0.5% | 104s → 89s | 19 → 17 ms | changed |
| J-SkyborneH | 171.19 | 174.36 | +1.9% | -7.0% | 103s → 96s | 21 → 22 ms | changed |
| J-Human | 174.86 | 177.28 | +1.4% | -4.6% | 167s → 133s | 17 → 18 ms | changed |
| J-Human_D | 172.91 | 168.14 | -2.8% | -2.6% | 458s → 401s | 17 → 15 ms | changed |
| J-NightElf | 172.17 | 174.16 | +1.2% | -0.8% | 109s → 110s | 13 → 14 ms | changed |
| J-Dwarf | 172.97 | 179.03 | +3.5% | -3.1% | 106s → 90s | 14 → 14 ms | changed |
| J-Gnome | 172.83 | 178.46 | +3.3% | -3.1% | 164s → 127s | 19 → 15 ms | changed |
| J-SkyborneA | 177.23 | 178.70 | +0.8% | +7.1% | 163s → 143s | 23 → 27 ms | changed |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** +1.5% the run before → +3.0% now (ours 1736.0 → 1752.4 h, RestedXP 1710.5 → 1700.9 h, 10 races).

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 180.57 | 179.03 | -0.8% | 3.0 / 5.1 | 16.5 / 17.1 | 39.1 / 46.2 | 77.1 / 71.6 | 123.6 / 117.8 | 1079 | 8 | 17 quests not in our data, 4 before our prereqs, 119 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Gnome | 45 | 60 | 180.57 | 178.46 | -1.2% | 3.0 / 5.1 | 16.5 / 18.3 | 39.1 / 46.6 | 77.1 / 73.7 | 123.6 / 117.6 | 1079 | 8 | 17 quests not in our data, 4 before our prereqs, 119 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Human | 44 | 60 | 180.91 | 177.28 | -2.0% | 5.0 / 5.0 | 17.7 / 18.5 | 40.8 / 46.1 | 78.4 / 73.8 | 124.7 / 117.9 | 1086 | 0 | 19 quests not in our data, 4 before our prereqs, 117 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| NightElf | 43 | 60 | 180.20 | 174.16 | -3.4% | 3.7 / 4.8 | 15.8 / 17.9 | 38.9 / 46.1 | 76.5 / 72.7 | 123.0 / 116.5 | 1068 | 54 | 17 quests not in our data, 3 before our prereqs, 112 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (174 min) |
| Orc | 37 | 60 | 159.88 | 171.93 | +7.5% | 3.5 / 5.8 | 15.0 / 20.8 | 35.7 / 47.5 | 70.2 / 76.3 | 112.6 / 114.3 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| SkyborneA | 43 | 60 | 180.30 | 178.70 | -0.9% | 2.6 / 5.4 | 15.6 / 18.4 | 38.5 / 45.7 | 77.1 / 72.2 | 124.0 / 118.1 | 1091 | 0 | 27 quests not in our data, 4 before our prereqs, 112 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| SkyborneH | 35 | 60 | 158.80 | 174.36 | +9.8% | 2.6 / 6.2 | 14.7 / 18.6 | 35.4 / 46.3 | 69.6 / 75.5 | 111.9 / 116.5 | 953 | 0 | 19 quests not in our data, 3 before our prereqs, 74 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (180 min) |
| Tauren | 34 | 60 | 160.62 | 170.31 | +6.0% | 3.8 / 6.1 | 17.1 / 18.8 | 37.2 / 47.3 | 71.1 / 76.5 | 113.1 / 114.9 | 917 | 0 | 9 quests not in our data, 3 before our prereqs, 76 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (181 min) |
| Troll | 37 | 60 | 159.88 | 176.33 | +10.3% | 3.5 / 6.1 | 15.0 / 20.0 | 35.7 / 47.7 | 70.2 / 75.7 | 112.6 / 117.0 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| Undead | 35 | 60 | 159.20 | 171.88 | +8.0% | 3.6 / 5.8 | 15.3 / 18.7 | 35.6 / 47.7 | 69.5 / 75.2 | 112.1 / 114.6 | 946 | 0 | 8 quests not in our data, 3 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (179 min) |

**All races, to where RestedXP ends:** RestedXP 1700.9 h, ours (head) 1752.4 h (+3.0%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 1752.4 h (10 races) | 1700.9 h | +3.0% |
