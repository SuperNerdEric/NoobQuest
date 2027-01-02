# Benchmark of main at 2b3d550 (2027-01-02)

Compared with the run before: `2026-12-29_25b477e` (base) → this run (head).

**Commits since then that touch code or data:**

- [`d1c01f5`](../../../../commit/d1c01f5e9bcf002f229f0a3f54c0233858dc3e24) Guide routes rebuilt for 47c87f6
- [`6016425`](../../../../commit/60164259842558e20a27366f2f037fd8042918fb) Zone routes rebuilt for 47c87f6
- [`602258f`](../../../../commit/602258fab84176f7d67145e66111ec885e3b9f7d) Hand-written steps replace the location objectives they stand for (25 quests)
- [`7892169`](../../../../commit/7892169129c7746b29e11bd0f2abedfb5f2746b0) Guide routes rebuilt for 687f71d
- [`57097e9`](../../../../commit/57097e929d681d00d307eda15879472f6b6d823b) Zone routes rebuilt for 687f71d
- [`d808060`](../../../../commit/d808060bf9b9f6a44b81a2dd11d5e841096c9489) Merge main into the Questie refresh; chains include the quest that opens them
- [`c28f37e`](../../../../commit/c28f37ea4cfbba3eac0f184e8cc690f83fe59775) Guide routes rebuilt for 2258fcf
- [`ec56195`](../../../../commit/ec5619508b18b9c3c98f0631f76c03e72691d755) Zone routes rebuilt for 2258fcf
- [`3e34837`](../../../../commit/3e348379abd9b3c6f2672c7fe5f0bd3e48c0cf26) The Star, the Hand and the Heart: kelp steps clear when done
- [`9298507`](../../../../commit/9298507fcb4d0084ed89e1c0dae040690ab0cb81) QuestieDB refresh 2027-01-01 (v1.1.20), every change read by hand
- [`05afce1`](../../../../commit/05afce193a8e17f8f7e56a4d8390aec22c71c69a) The Star, the Hand and the Heart: steps name the monster to kill
- [`3151ca1`](../../../../commit/3151ca17e43a92297fc31a63e683e0d286a05709) Objective names written by hand from each quest's page, not worked out by the build
- [`f97cb71`](../../../../commit/f97cb71957ef57b7ff774c8b8bc7403096b0b4fc) Re-route drops the plan under way and starts a fresh one
- [`2f8e3a7`](../../../../commit/2f8e3a7c871dcb5ca024d9faf0b388736c5fbe6f) Objectives named as the client's progress line says, so each ticks off by itself
- [`f297ada`](../../../../commit/f297ada19ef3fda205dca6310372b56d17497ca3) Sub-steps end when the client counts the quest's objectives complete

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 1724.4 h → 1743.0 h in all (+1.08%), faster in 4, slower in 8 of 12.
**Hours to gain 5 levels:** mean -0.10%, median -0.19%; faster in 23, slower in 21, about equal in 0 of 44.
**First-plan score:** mean +1.23%, median -0.26%.
**Planner CPU:** head/base 0.97x (geometric mean). **Worst frame slice:** base 33 ms, head 33 ms (median 17 → 16 ms).
**Walked steps identical:** 0 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 24%, `[string "<python>"]:1930 buildFollowups` 13%, `[string "<python>"]:301 vec` 5%, `[string "<python>"]:2696 scan` 5%, `[string "<python>"]:864 objStops` 4%, `[string "<python>"]:62 num3` 4%, `[string "<python>"]:67 find` 3%, `[string "<python>"]:484 gateOf` 3%, `[string "<python>"]:3560 Play` 2%, `[string "<python>"]:1484 questStops` 2%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 2.64 | 2.31 | -12.4% | +8.5% | 12s → 9s | 15 → 14 ms | changed |
| Orc-8-s15 | 4.61 | 4.31 | -6.4% | -3.9% | 29s → 26s | 20 → 15 ms | changed |
| Orc_D-15-s40 | 6.79 | 7.23 | +6.3% | -14.4% | 53s → 52s | 20 → 16 ms | changed |
| Orc_D-22-s0 | 11.02 | 11.34 | +2.9% | -9.6% | 34s → 52s | 13 → 17 ms | changed |
| Orc_D-30-s15 | 14.91 | 15.79 | +5.9% | -5.6% | 53s → 68s | 17 → 13 ms | changed |
| Orc_D-38-s40 | 15.80 | 16.02 | +1.4% | -1.2% | 96s → 74s | 22 → 28 ms | changed |
| Orc_D-45-s0 | 19.29 | 18.55 | -3.9% | -2.4% | 94s → 80s | 17 → 15 ms | changed |
| Orc_D-52-s15 | 19.86 | 21.22 | +6.8% | -1.1% | 76s → 123s | 14 → 16 ms | changed |
| Undead-1-s0 | 2.59 | 2.54 | -1.7% | +10.2% | 12s → 10s | 15 → 14 ms | changed |
| Undead-8-s40 | 4.25 | 4.65 | +9.3% | -14.6% | 28s → 24s | 19 → 18 ms | changed |
| Undead-15-s0 | 7.84 | 7.69 | -1.9% | +2.6% | 27s → 27s | 16 → 17 ms | changed |
| Undead-22-s15 | 13.75 | 12.07 | -12.2% | +56.5% | 15s → 18s | 12 → 19 ms | changed |
| Undead-30-s40 | 15.43 | 14.26 | -7.6% | -12.5% | 47s → 34s | 19 → 20 ms | changed |
| Undead-38-s0 | 15.56 | 15.53 | -0.2% | -14.7% | 30s → 39s | 17 → 14 ms | changed |
| Undead-45-s15 | 18.88 | 18.79 | -0.5% | +12.8% | 52s → 39s | 16 → 17 ms | changed |
| Undead-52-s40 | 20.89 | 21.39 | +2.4% | +7.5% | 36s → 54s | 14 → 18 ms | changed |
| Tauren-1-s0 | 2.45 | 2.45 | +0.2% | +10.7% | 12s → 10s | 17 → 15 ms | changed |
| Tauren-8-s0 | 5.14 | 5.12 | -0.5% | +2.8% | 13s → 11s | 17 → 16 ms | changed |
| Tauren-15-s15 | 7.42 | 6.84 | -7.7% | +29.2% | 30s → 13s | 19 → 19 ms | changed |
| Tauren-22-s40 | 11.69 | 11.84 | +1.3% | -4.4% | 25s → 23s | 13 → 18 ms | changed |
| Tauren-30-s0 | 18.47 | 17.53 | -5.1% | +5.2% | 16s → 13s | 17 → 14 ms | changed |
| Tauren-38-s15 | 15.60 | 15.30 | -1.9% | -5.3% | 47s → 41s | 17 → 14 ms | changed |
| Tauren-45-s40 | 17.89 | 18.62 | +4.1% | -12.4% | 59s → 57s | 18 → 20 ms | changed |
| Tauren-52-s0 | 21.81 | 21.53 | -1.3% | +1.0% | 24s → 39s | 12 → 18 ms | changed |
| Human-1-s0 | 1.80 | 1.58 | -12.2% | +11.2% | 12s → 10s | 12 → 19 ms | changed |
| Human-8-s15 | 4.66 | 4.39 | -5.8% | -5.8% | 30s → 26s | 17 → 12 ms | changed |
| Human_D-15-s40 | 7.63 | 7.12 | -6.7% | +11.8% | 50s → 78s | 15 → 23 ms | changed |
| Human_D-22-s0 | 9.67 | 10.35 | +7.1% | -16.6% | 42s → 59s | 15 → 26 ms | changed |
| Human_D-30-s15 | 13.17 | 13.46 | +2.2% | +8.2% | 90s → 71s | 12 → 11 ms | changed |
| Human_D-38-s40 | 16.01 | 14.39 | -10.1% | +33.1% | 100s → 79s | 22 → 14 ms | changed |
| Human_D-45-s0 | 18.49 | 18.31 | -1.0% | +0.6% | 126s → 125s | 22 → 16 ms | changed |
| Human_D-52-s15 | 21.69 | 24.26 | +11.9% | -9.0% | 89s → 107s | 20 → 15 ms | changed |
| NightElf-1-s0 | 1.69 | 1.69 | -0.2% | +1.4% | 14s → 11s | 12 → 14 ms | changed |
| NightElf-8-s40 | 4.28 | 4.46 | +4.2% | -5.3% | 31s → 20s | 12 → 11 ms | changed |
| NightElf-15-s0 | 8.77 | 7.97 | -9.2% | +4.1% | 30s → 29s | 15 → 12 ms | changed |
| NightElf-22-s15 | 9.93 | 10.34 | +4.2% | -1.5% | 29s → 48s | 15 → 24 ms | changed |
| NightElf-30-s40 | 13.13 | 14.66 | +11.6% | -27.3% | 48s → 39s | 16 → 14 ms | changed |
| NightElf-38-s0 | 15.47 | 15.17 | -1.9% | +1.6% | 48s → 41s | 26 → 11 ms | changed |
| NightElf-45-s15 | 19.25 | 19.47 | +1.2% | +12.4% | 50s → 54s | 16 → 21 ms | changed |
| NightElf-52-s40 | 20.61 | 22.13 | +7.4% | -8.0% | 42s → 67s | 15 → 20 ms | changed |
| Orc-22-behind | 11.69 | 12.20 | +4.3% | +5.5% | 32s → 21s | 19 → 13 ms | changed |
| Human-30-behind | 12.48 | 13.75 | +10.2% | -2.4% | 45s → 39s | 14 → 15 ms | changed |
| Undead-38-behind | 15.66 | 14.77 | -5.7% | +2.3% | 43s → 44s | 17 → 19 ms | changed |
| NightElf-15-behind | 7.07 | 7.53 | +6.6% | -6.8% | 21s → 29s | 16 → 15 ms | changed |
| J-Orc | 144.88 | 146.34 | +1.0% | +8.5% | 138s → 176s | 24 → 15 ms | changed |
| J-Orc_D | 137.85 | 149.07 | +8.1% | +8.4% | 437s → 324s | 24 → 16 ms | changed |
| J-Undead | 145.60 | 153.74 | +5.6% | +10.2% | 105s → 149s | 14 → 15 ms | changed |
| J-Tauren | 146.46 | 149.13 | +1.8% | +10.7% | 137s → 164s | 14 → 28 ms | changed |
| J-Troll | 153.65 | 142.78 | -7.1% | +8.2% | 203s → 132s | 17 → 16 ms | changed |
| J-SkyborneH | 144.61 | 154.02 | +6.5% | +10.8% | 151s → 114s | 20 → 23 ms | changed |
| J-Human | 144.20 | 142.87 | -0.9% | +11.2% | 190s → 251s | 17 → 19 ms | changed |
| J-Human_D | 137.64 | 139.76 | +1.5% | +3.5% | 532s → 374s | 20 → 19 ms | changed |
| J-NightElf | 137.76 | 139.06 | +0.9% | +1.4% | 163s → 200s | 22 → 27 ms | changed |
| J-Dwarf | 149.08 | 143.58 | -3.7% | -1.6% | 194s → 188s | 23 → 33 ms | changed |
| J-Gnome | 140.62 | 142.08 | +1.0% | -1.6% | 258s → 182s | 19 → 21 ms | changed |
| J-SkyborneA | 142.01 | 140.54 | -1.0% | -9.9% | 203s → 155s | 33 → 22 ms | changed |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** -14.4% the run before → -14.1% now (ours 1448.9 → 1454.1 h, RestedXP 1692.3 → 1693.8 h, 10 races).

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 179.33 | 143.58 | -19.9% | 3.1 / 4.6 | 16.0 / 17.2 | 38.8 / 36.9 | 76.8 / 59.7 | 123.8 / 94.0 | 1088 | 8 | 21 quests not in our data, 6 before our prereqs, 118 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Gnome | 45 | 60 | 179.33 | 142.08 | -20.8% | 3.1 / 4.6 | 16.0 / 16.6 | 38.8 / 38.1 | 76.8 / 59.9 | 123.8 / 93.8 | 1088 | 8 | 21 quests not in our data, 6 before our prereqs, 118 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Human | 44 | 60 | 178.63 | 142.87 | -20.0% | 3.4 / 3.9 | 15.5 / 15.3 | 38.8 / 35.9 | 76.8 / 59.2 | 123.9 / 94.0 | 1095 | 0 | 23 quests not in our data, 6 before our prereqs, 116 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| NightElf | 43 | 60 | 179.20 | 139.06 | -22.4% | 3.6 / 4.8 | 15.4 / 16.4 | 38.5 / 35.9 | 76.2 / 58.0 | 123.3 / 92.4 | 1077 | 54 | 21 quests not in our data, 5 before our prereqs, 111 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (174 min) |
| Orc | 37 | 60 | 159.88 | 146.34 | -8.5% | 3.5 / 5.2 | 14.7 / 16.7 | 35.5 / 44.1 | 70.4 / 70.4 | 111.9 / 103.3 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| SkyborneA | 43 | 60 | 179.74 | 140.54 | -21.8% | 2.6 / 5.2 | 15.2 / 17.5 | 38.1 / 38.0 | 77.2 / 59.2 | 124.7 / 93.6 | 1100 | 0 | 31 quests not in our data, 6 before our prereqs, 111 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| SkyborneH | 35 | 60 | 158.66 | 154.02 | -2.9% | 2.6 / 4.9 | 14.5 / 16.6 | 35.1 / 42.9 | 69.7 / 77.9 | 111.1 / 111.4 | 953 | 0 | 19 quests not in our data, 3 before our prereqs, 74 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (180 min) |
| Tauren | 34 | 60 | 160.22 | 149.13 | -6.9% | 3.8 / 5.9 | 17.2 / 18.0 | 37.2 / 43.7 | 71.5 / 73.4 | 112.5 / 106.3 | 917 | 0 | 9 quests not in our data, 3 before our prereqs, 76 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (181 min) |
| Troll | 37 | 60 | 159.88 | 142.78 | -10.7% | 3.5 / 6.0 | 14.7 / 17.0 | 35.5 / 42.7 | 70.4 / 65.1 | 111.9 / 99.1 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| Undead | 35 | 60 | 158.94 | 153.74 | -3.3% | 3.7 / 5.8 | 15.4 / 16.6 | 35.8 / 42.0 | 70.0 / 77.5 | 111.6 / 110.9 | 946 | 0 | 8 quests not in our data, 3 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (179 min) |

**All races, to where RestedXP ends:** RestedXP 1693.8 h, ours (head) 1454.1 h (-14.1%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 1454.1 h (10 races) | 1693.8 h | -14.1% |
