# Benchmark of main at 4a3ac36 (2026-12-07)

Compared with the run before: `2026-12-06_124016d` (base) → this run (head).

**Commits since then that touch code or data:**

- [`4a3ac36`](../../../../commit/4a3ac36c381fd6b3e829777b367604a7c0cc9c83) Guide routes rebuilt for a96914d
- [`b373d3c`](../../../../commit/b373d3cd1f52b6ff895c33f26b97c5018d9e1888) PvP quests read by hand from every Wowhead page; the pattern is gone
- [`8614c43`](../../../../commit/8614c433eb2fdf385f59c641a19627c5cdf07227) Never route PvP quests: battleground zones and mark-of-honor objectives get a pvp flag
- [`53757c7`](../../../../commit/53757c762ef56e32d49ac8b0bc6dcaf60398a695) Locked Away: read Mrs. Dalson's Diary before the key hunt
- [`c3b357a`](../../../../commit/c3b357a91a10e524cb17714f2b5938f8ef7a3080) Locked Away: get the cabinet key before the accept
- [`906a0b0`](../../../../commit/906a0b00d6422acdd7e82db8e7ce2e23a1a6b6d4) Buy steps of the same item share the bags' stack before the accepts
- [`2c37de7`](../../../../commit/2c37de7f88bf9555057d5fdd0eb2b7ee8ea17f7d) Guide routes rebuilt for bf00b92
- [`ee83c36`](../../../../commit/ee83c36e6333a77236dab73645ff8a691105ea6b) test_nq: plan only The Pariah's Instructions in its step-order test
- [`1f8c592`](../../../../commit/1f8c59229f70fd43aeea06ae480e52fcf5c11dce) Router: a quest is too low by its own level or its monsters'
- [`5019cb1`](../../../../commit/5019cb13a4231ee6ad23a641efab5159a6b86e53) Quest DB: level 1 credit NPCs are no fight
- [`0a86fa8`](../../../../commit/0a86fa838626f40a40496a6f58c4a7df469f11c1) Guide routes rebuilt for 5e15463
- [`951ccb8`](../../../../commit/951ccb895e81bf766c0bb14f9bb38ae37a9bc418) Dungeon list: show The Temple of Atal'Hakkar as (Sunken Temple) too
- [`ba6259f`](../../../../commit/ba6259fccea609ab59cf47c38c527780e2c5a99f) The Pariah's Instructions: Nameless Prophet, the three outer Khans, the two inside
- [`d74c39b`](../../../../commit/d74c39bd1e4a9fef1ac484520477bee38b84deb5) Router: objectives done with an item from the dungeon go after the run
- [`6bfccc4`](../../../../commit/6bfccc4e74ba131a0b5fa1e92b386383fddc85ec) Merge work/remove-plan-extension-20261206-145232: remove the lower-level plan extension
- [`7ea6d65`](../../../../commit/7ea6d65c230ff200b6d909f5af9deb754e658b0d) Router: remove the plan extension (R.ExtendPlan)
- [`463fe19`](../../../../commit/463fe19a6b1e8b5310057cca339112dc4fdb59bb) Merge work/alcaz-prison-quests-20261206-144011: Alcaz Prison quests routed, State Secrets waits for the Document Box
- [`1abded3`](../../../../commit/1abded3515d285fd797cb34f33ad7283540fcf65) Alcaz Prison: route the in-prison quests; State Secrets after the Document Box
- [`085f68b`](../../../../commit/085f68bb9054ef230cb17ad64d7f8faffa3d5e5a) Merge work/test-path-real-20261206-144641: test level projection matches the planner's path-kill XP
- [`2e7f49d`](../../../../commit/2e7f49d9dbda979999c502996ae5dae1573c498b) test_nq: the not-offered check counts the path-kill XP share the planner's scan counts
- [`8b075d7`](../../../../commit/8b075d79ddab7a27410b223fd3fe942a17f52397) Merge work/extend-not-at-60-20261206-142748: no lower-level extension for plans that reach 60
- [`e04b713`](../../../../commit/e04b71315fb5ea75219ce382154e2b8ed3e64571) Router: don't extend a plan with lower-level quests when it already reaches level 60
- [`12cb62b`](../../../../commit/12cb62bbd6d96a11d54ab08a0af9c2dd995568be) Slot-in: buy rows kept apart when the plan is rebuilt from its steps
- [`18beb2d`](../../../../commit/18beb2d2ef924c113dbac6ad55e401a1596bc1b6) Merge work/strip-note-coords-20261206-135913: no coordinates in player-visible quest notes
- [`29526a5`](../../../../commit/29526a55049789696c5d5515139e2b284ffe17b7) Quest notes: no coordinates in what the player reads
- [`726190d`](../../../../commit/726190dc815f7cbf307a2ceccb751fbf1f9252be) Merge work/rhapsody-no-hill-dir-20261206-135541: no hill path waypoint at Shindigger's Camp
- [`32aa72f`](../../../../commit/32aa72fc28a11b381ed8b0369d43a4d6e5e6da1b) Drop the hill path waypoint at Shindigger's Camp
- [`8c2a62a`](../../../../commit/8c2a62a6f84492746d1db3ec06d876fdece7671e) Path monsters: choosing counts 75% of their XP (was 150%); projection stays 25%
- [`56c9b4d`](../../../../commit/56c9b4df34e1da23b0c73e33d57e5e67bad3d3a6) Merge work/path-kills-danger-20261206-133218: blocking monsters steer quest choice; danger scales with level
- [`54aa3c4`](../../../../commit/54aa3c4eeddd1c11dbca309a761c8279bd1ba36d) Avoid dangerous areas: tooltip says what it now counts
- [`6db9066`](../../../../commit/6db90667a7c94e9ffd95ebfec7c2f33f5cecfbd3) Router: monsters blocking a quest's walk steer the choice; danger scales with level, unavoidable only
- [`16dd4b6`](../../../../commit/16dd4b63ee780594257e764be84be5b5389b8745) Guide routes rebuilt for b21dc66
- [`cc862eb`](../../../../commit/cc862eb0a7db7bb9a10c82f209b4e68408bd171c) Hand-read time limits for every timed quest
- [`f7db2d4`](../../../../commit/f7db2d4c834792321a4a2c3d5404fb6af9dcacbd) Timed quests: nothing between the accept and the turn-in, limit checked, warned on accept
- [`41f5905`](../../../../commit/41f5905b4a32fa865435309f96b3665d1f8a9ed5) Go-step waypoints can name their own arrow marker; MacKreel's jump spot shows the flag
- [`0caba32`](../../../../commit/0caba32b71e2c512e19bffdf2b01ae7af2b44bad) MacKreel's Moonshine: walk to the bridge's right edge and jump before the pickup

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 2381.1 h → 2071.5 h in all (-13.00%), faster in 12, slower in 0 of 12.
**Hours to gain 5 levels:** mean -15.57%, median -15.51%; faster in 43, slower in 1, about equal in 0 of 44.
**First-plan score:** mean +18.55%, median +13.97%.
**Planner CPU:** head/base 1.02x (geometric mean). **Worst frame slice:** base 20 ms, head 23 ms (median 16 → 13 ms).
**Walked steps identical:** 0 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 26%, `[string "<python>"]:1372 buildFollowups` 14%, `[string "<python>"]:2042 scan` 7%, `[string "<python>"]:616 objStops` 6%, `[string "<python>"]:67 find` 3%, `[string "<python>"]:2870 Play` 3%, `[string "<python>"]:3174 warmSeed` 2%, `[string "<python>"]:1098 questStops` 2%, `[string "<python>"]:301 vec` 2%, `[string "<python>"]:62 num3` 2%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 2.98 | 2.55 | -14.4% | +15.3% | 9s → 11s | 16 → 14 ms | changed |
| Orc-8-s15 | 6.06 | 5.29 | -12.8% | +11.4% | 18s → 12s | 16 → 12 ms | changed |
| Orc_D-15-s40 | 8.59 | 8.28 | -3.6% | -2.0% | 12s → 15s | 12 → 11 ms | changed |
| Orc_D-22-s0 | 14.22 | 13.35 | -6.1% | +88.4% | 5s → 4s | 16 → 12 ms | changed |
| Orc_D-30-s15 | 21.42 | 18.54 | -13.5% | +60.9% | 12s → 29s | 15 → 17 ms | changed |
| Orc_D-38-s40 | 21.29 | 16.05 | -24.6% | +36.7% | 62s → 55s | 16 → 12 ms | changed |
| Orc_D-45-s0 | 24.23 | 21.48 | -11.3% | +4.3% | 10s → 30s | 13 → 11 ms | changed |
| Orc_D-52-s15 | 37.48 | 24.30 | -35.1% | +5.0% | 36s → 32s | 14 → 11 ms | changed |
| Undead-1-s0 | 2.94 | 2.72 | -7.6% | +19.9% | 10s → 10s | 16 → 12 ms | changed |
| Undead-8-s40 | 5.81 | 4.49 | -22.8% | +40.4% | 18s → 14s | 18 → 12 ms | changed |
| Undead-15-s0 | 10.84 | 8.22 | -24.2% | +0.1% | 7s → 5s | 12 → 12 ms | changed |
| Undead-22-s15 | 17.96 | 14.82 | -17.5% | +82.6% | 5s → 3s | 16 → 12 ms | changed |
| Undead-30-s40 | 26.72 | 21.26 | -20.5% | +44.3% | 16s → 16s | 14 → 18 ms | changed |
| Undead-38-s0 | 20.60 | 16.93 | -17.8% | +14.4% | 27s → 25s | 16 → 12 ms | changed |
| Undead-45-s15 | 24.88 | 21.39 | -14.0% | -11.8% | 15s → 16s | 12 → 12 ms | changed |
| Undead-52-s40 | 31.50 | 22.33 | -29.1% | +23.9% | 45s → 27s | 17 → 13 ms | changed |
| Tauren-1-s0 | 2.54 | 2.29 | -10.0% | +13.5% | 9s → 10s | 16 → 17 ms | changed |
| Tauren-8-s0 | 5.41 | 4.83 | -10.7% | +15.3% | 11s → 11s | 15 → 13 ms | changed |
| Tauren-15-s15 | 9.30 | 8.14 | -12.5% | -5.3% | 9s → 5s | 12 → 12 ms | changed |
| Tauren-22-s40 | 17.48 | 14.46 | -17.3% | +1.3% | 6s → 4s | 16 → 12 ms | changed |
| Tauren-30-s0 | 19.87 | 18.12 | -8.8% | +132.5% | 8s → 6s | 15 → 16 ms | changed |
| Tauren-38-s15 | 19.09 | 16.90 | -11.5% | +5.7% | 30s → 24s | 15 → 13 ms | changed |
| Tauren-45-s40 | 23.03 | 18.86 | -18.1% | -9.1% | 26s → 23s | 11 → 13 ms | changed |
| Tauren-52-s0 | 30.18 | 31.56 | +4.6% | -12.4% | 6s → 5s | 16 → 11 ms | changed |
| Human-1-s0 | 2.45 | 1.95 | -20.5% | +20.2% | 10s → 10s | 17 → 16 ms | changed |
| Human-8-s15 | 4.88 | 4.66 | -4.4% | +5.6% | 24s → 16s | 16 → 17 ms | changed |
| Human_D-15-s40 | 8.92 | 8.14 | -8.7% | +19.9% | 55s → 52s | 14 → 12 ms | changed |
| Human_D-22-s0 | 13.27 | 11.73 | -11.6% | +17.2% | 35s → 28s | 16 → 17 ms | changed |
| Human_D-30-s15 | 19.62 | 16.12 | -17.9% | +23.8% | 49s → 71s | 17 → 16 ms | changed |
| Human_D-38-s40 | 20.89 | 16.32 | -21.9% | +21.0% | 103s → 81s | 16 → 13 ms | changed |
| Human_D-45-s0 | 34.83 | 22.55 | -35.3% | +2.1% | 35s → 30s | 14 → 14 ms | changed |
| Human_D-52-s15 | 35.71 | 29.79 | -16.6% | +10.7% | 47s → 51s | 16 → 12 ms | changed |
| NightElf-1-s0 | 1.88 | 1.66 | -11.6% | +4.2% | 10s → 10s | 11 → 16 ms | changed |
| NightElf-8-s40 | 4.89 | 4.37 | -10.5% | +2.2% | 23s → 16s | 16 → 11 ms | changed |
| NightElf-15-s0 | 9.34 | 8.42 | -9.9% | +2.5% | 16s → 21s | 13 → 13 ms | changed |
| NightElf-22-s15 | 17.11 | 13.37 | -21.9% | -14.4% | 23s → 12s | 16 → 15 ms | changed |
| NightElf-30-s40 | 18.56 | 15.10 | -18.6% | +16.4% | 27s → 38s | 15 → 16 ms | changed |
| NightElf-38-s0 | 20.29 | 16.70 | -17.7% | +12.6% | 21s → 21s | 12 → 10 ms | changed |
| NightElf-45-s15 | 34.76 | 26.85 | -22.8% | +16.1% | 25s → 11s | 13 → 12 ms | changed |
| NightElf-52-s40 | 31.82 | 25.89 | -18.6% | +19.6% | 51s → 24s | 20 → 10 ms | changed |
| Orc-22-behind | 15.38 | 14.46 | -6.0% | -8.1% | 3s → 4s | 15 → 16 ms | changed |
| Human-30-behind | 19.83 | 15.72 | -20.7% | +39.0% | 22s → 22s | 17 → 12 ms | changed |
| Undead-38-behind | 21.58 | 16.10 | -25.4% | +18.8% | 21s → 27s | 16 → 14 ms | changed |
| NightElf-15-behind | 8.90 | 8.41 | -5.5% | +11.5% | 32s → 27s | 16 → 12 ms | changed |
| J-Orc | 187.49 | 170.59 | -9.0% | +15.3% | 49s → 105s | 12 → 19 ms | changed |
| J-Orc_D | 200.08 | 162.67 | -18.7% | +16.7% | 191s → 320s | 12 → 17 ms | changed |
| J-Undead | 189.99 | 174.35 | -8.2% | +19.9% | 52s → 72s | 12 → 21 ms | changed |
| J-Tauren | 189.79 | 174.67 | -8.0% | +13.5% | 77s → 73s | 12 → 16 ms | changed |
| J-Troll | 186.21 | 175.11 | -6.0% | +15.3% | 67s → 104s | 13 → 19 ms | changed |
| J-SkyborneH | 191.87 | 171.19 | -10.8% | +19.0% | 71s → 103s | 11 → 21 ms | changed |
| J-Human | 202.87 | 174.86 | -13.8% | +20.2% | 76s → 167s | 16 → 17 ms | changed |
| J-Human_D | 197.85 | 172.91 | -12.6% | +18.4% | 324s → 458s | 14 → 17 ms | changed |
| J-NightElf | 203.63 | 172.17 | -15.4% | +4.2% | 75s → 109s | 18 → 13 ms | changed |
| J-Dwarf | 208.16 | 172.97 | -16.9% | +24.9% | 106s → 106s | 13 → 14 ms | changed |
| J-Gnome | 218.44 | 172.83 | -20.9% | +24.9% | 124s → 164s | 18 → 19 ms | changed |
| J-SkyborneA | 204.72 | 177.23 | -13.4% | +17.3% | 117s → 163s | 18 → 23 ms | changed |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** +7.3% the run before → +1.5% now (ours 1983.2 → 1736.0 h, RestedXP 1848.0 → 1710.5 h, 10 races).

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 182.17 | 172.97 | -5.0% | 3.0 / 4.8 | 17.0 / 18.1 | 40.4 / 47.1 | 78.8 / 73.0 | 125.2 / 116.8 | 1075 | 8 | 22 quests not in our data, 4 before our prereqs, 118 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Gnome | 45 | 60 | 182.17 | 172.83 | -5.1% | 3.0 / 4.8 | 17.0 / 17.8 | 40.4 / 45.5 | 78.8 / 71.7 | 125.2 / 116.1 | 1075 | 8 | 22 quests not in our data, 4 before our prereqs, 118 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Human | 44 | 60 | 182.59 | 174.86 | -4.2% | 5.0 / 4.8 | 18.2 / 18.0 | 41.9 / 45.8 | 80.1 / 72.8 | 126.4 / 117.7 | 1083 | 0 | 24 quests not in our data, 4 before our prereqs, 116 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| NightElf | 43 | 60 | 181.33 | 172.17 | -5.1% | 3.7 / 4.7 | 15.8 / 17.8 | 39.4 / 45.1 | 77.7 / 71.2 | 124.2 / 112.8 | 1064 | 54 | 22 quests not in our data, 3 before our prereqs, 111 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (174 min) |
| Orc | 37 | 60 | 160.39 | 170.59 | +6.4% | 3.5 / 5.6 | 15.0 / 19.0 | 35.5 / 48.7 | 70.4 / 77.6 | 112.6 / 115.2 | 946 | 14 | 11 quests not in our data, 5 before our prereqs, 75 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| SkyborneA | 43 | 60 | 181.91 | 177.23 | -2.6% | 2.6 / 5.6 | 16.2 / 18.3 | 40.4 / 46.4 | 78.8 / 73.6 | 125.6 / 116.1 | 1087 | 0 | 32 quests not in our data, 4 before our prereqs, 111 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| SkyborneH | 35 | 60 | 159.64 | 171.19 | +7.2% | 3.0 / 6.1 | 15.1 / 19.7 | 35.6 / 47.6 | 70.1 / 77.8 | 112.3 / 115.3 | 949 | 0 | 23 quests not in our data, 4 before our prereqs, 72 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (180 min) |
| Tauren | 34 | 60 | 160.66 | 174.67 | +8.7% | 3.8 / 6.3 | 17.2 / 18.8 | 37.2 / 48.0 | 71.4 / 75.3 | 113.1 / 115.5 | 914 | 0 | 12 quests not in our data, 4 before our prereqs, 74 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (181 min) |
| Troll | 37 | 60 | 160.39 | 175.11 | +9.2% | 3.5 / 5.6 | 15.0 / 19.0 | 35.5 / 49.3 | 70.4 / 78.8 | 112.6 / 117.5 | 946 | 14 | 11 quests not in our data, 5 before our prereqs, 75 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| Undead | 35 | 60 | 159.21 | 174.35 | +9.5% | 3.6 / 6.1 | 15.2 / 19.9 | 35.6 / 50.7 | 69.8 / 80.0 | 112.0 / 117.3 | 943 | 0 | 11 quests not in our data, 4 before our prereqs, 75 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (179 min) |

**All races, to where RestedXP ends:** RestedXP 1710.5 h, ours (head) 1736.0 h (+1.5%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 1736.0 h (10 races) | 1710.5 h | +1.5% |
