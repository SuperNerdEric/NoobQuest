# Benchmark of main at 25b477e (2026-12-29)

Compared with the run before: `2026-12-27_bae386f` (base) → this run (head).

**Commits since then that touch code or data:**

- [`c2c9b2f`](../../../../commit/c2c9b2f466022110fc66000450b9e8fb05ee6502) Guide routes rebuilt for 4c6b26a
- [`582ca42`](../../../../commit/582ca420ea5afa578ac0df9d4fad59ecde94a2dd) Zone routes rebuilt for 4c6b26a
- [`42e4bd4`](../../../../commit/42e4bd411bea1e911be2ce268ce6934bba68b4f6) Test: one Auction House trip per plan
- [`5834741`](../../../../commit/5834741790a54d2387239ec3c2f2fd9cb137f631) Auction House buys of a plan are one trip, at one city, before the first turn-in that needs one

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 1738.9 h → 1724.4 h in all (-0.84%), faster in 9, slower in 3 of 12.
**Hours to gain 5 levels:** mean +0.38%, median +0.00%; faster in 15, slower in 19, about equal in 10 of 44.
**First-plan score:** mean -0.26%, median +0.00%.
**Planner CPU:** head/base 1.09x (geometric mean). **Worst frame slice:** base 30 ms, head 33 ms (median 17 → 17 ms).
**Walked steps identical:** 9 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 19%, `[string "<python>"]:1917 buildFollowups` 13%, `[string "<python>"]:301 vec` 10%, `[string "<python>"]:62 num3` 8%, `[string "<python>"]:67 find` 7%, `[string "<python>"]:2678 scan` 5%, `[string "<python>"]:851 objStops` 4%, `[string "<python>"]:1471 questStops` 2%, `[string "<python>"]:156 walkYards` 2%, `[string "<python>"]:3542 Play` 2%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 2.64 | 2.64 | +0.0% | +0.0% | 9s → 12s | 18 → 15 ms | same |
| Orc-8-s15 | 4.61 | 4.61 | +0.0% | +0.0% | 17s → 29s | 27 → 20 ms | same |
| Orc_D-15-s40 | 6.79 | 6.79 | +0.0% | +0.0% | 52s → 53s | 18 → 20 ms | same |
| Orc_D-22-s0 | 10.99 | 11.02 | +0.3% | +0.8% | 45s → 34s | 15 → 13 ms | changed |
| Orc_D-30-s15 | 14.73 | 14.91 | +1.2% | -9.0% | 73s → 53s | 15 → 17 ms | changed |
| Orc_D-38-s40 | 15.70 | 15.80 | +0.6% | -0.6% | 52s → 96s | 12 → 22 ms | changed |
| Orc_D-45-s0 | 18.05 | 19.29 | +6.9% | -3.5% | 91s → 94s | 23 → 17 ms | changed |
| Orc_D-52-s15 | 22.12 | 19.86 | -10.2% | +4.3% | 99s → 76s | 20 → 14 ms | changed |
| Undead-1-s0 | 2.59 | 2.59 | +0.0% | +0.0% | 10s → 12s | 15 → 15 ms | same |
| Undead-8-s40 | 4.25 | 4.25 | +0.0% | +0.0% | 17s → 28s | 12 → 19 ms | same |
| Undead-15-s0 | 7.84 | 7.84 | +0.0% | +0.0% | 29s → 27s | 25 → 16 ms | same |
| Undead-22-s15 | 13.45 | 13.75 | +2.2% | +6.5% | 21s → 15s | 17 → 12 ms | changed |
| Undead-30-s40 | 14.89 | 15.43 | +3.6% | +8.3% | 40s → 47s | 17 → 19 ms | changed |
| Undead-38-s0 | 15.55 | 15.56 | +0.0% | +12.8% | 26s → 30s | 13 → 17 ms | changed |
| Undead-45-s15 | 18.37 | 18.88 | +2.8% | +1.6% | 55s → 52s | 23 → 16 ms | changed |
| Undead-52-s40 | 20.50 | 20.89 | +1.9% | -15.4% | 52s → 36s | 16 → 14 ms | changed |
| Tauren-1-s0 | 2.45 | 2.45 | +0.0% | +0.0% | 11s → 12s | 24 → 17 ms | same |
| Tauren-8-s0 | 5.14 | 5.14 | +0.0% | +0.0% | 8s → 13s | 14 → 17 ms | same |
| Tauren-15-s15 | 7.42 | 7.42 | +0.0% | +0.0% | 29s → 30s | 26 → 19 ms | same |
| Tauren-22-s40 | 11.90 | 11.69 | -1.8% | -2.8% | 31s → 25s | 17 → 13 ms | changed |
| Tauren-30-s0 | 19.67 | 18.47 | -6.1% | -8.5% | 13s → 16s | 20 → 17 ms | changed |
| Tauren-38-s15 | 14.36 | 15.60 | +8.7% | -5.1% | 26s → 47s | 14 → 17 ms | changed |
| Tauren-45-s40 | 17.57 | 17.89 | +1.8% | +1.5% | 40s → 59s | 18 → 18 ms | changed |
| Tauren-52-s0 | 22.18 | 21.81 | -1.7% | -7.4% | 34s → 24s | 19 → 12 ms | changed |
| Human-1-s0 | 1.67 | 1.80 | +7.5% | -2.4% | 10s → 12s | 18 → 12 ms | changed |
| Human-8-s15 | 4.28 | 4.66 | +8.8% | +9.1% | 16s → 30s | 16 → 17 ms | changed |
| Human_D-15-s40 | 7.64 | 7.63 | -0.1% | +6.2% | 52s → 50s | 19 → 15 ms | changed |
| Human_D-22-s0 | 9.25 | 9.67 | +4.6% | +18.7% | 55s → 42s | 24 → 15 ms | changed |
| Human_D-30-s15 | 13.68 | 13.17 | -3.8% | -19.0% | 80s → 90s | 18 → 12 ms | changed |
| Human_D-38-s40 | 15.32 | 16.01 | +4.5% | -12.0% | 56s → 100s | 10 → 22 ms | changed |
| Human_D-45-s0 | 20.55 | 18.49 | -10.0% | +6.3% | 121s → 126s | 16 → 22 ms | changed |
| Human_D-52-s15 | 18.60 | 21.69 | +16.6% | -3.4% | 95s → 89s | 25 → 20 ms | changed |
| NightElf-1-s0 | 1.72 | 1.69 | -1.4% | -7.2% | 10s → 14s | 15 → 12 ms | changed |
| NightElf-8-s40 | 4.09 | 4.28 | +4.7% | +3.7% | 17s → 31s | 12 → 12 ms | changed |
| NightElf-15-s0 | 7.67 | 8.77 | +14.4% | +8.5% | 29s → 30s | 26 → 15 ms | changed |
| NightElf-22-s15 | 10.03 | 9.93 | -1.0% | -5.1% | 39s → 29s | 17 → 15 ms | changed |
| NightElf-30-s40 | 12.59 | 13.13 | +4.4% | -2.2% | 38s → 48s | 17 → 16 ms | changed |
| NightElf-38-s0 | 16.51 | 15.47 | -6.3% | +13.6% | 33s → 48s | 11 → 26 ms | changed |
| NightElf-45-s15 | 20.32 | 19.25 | -5.3% | -11.1% | 72s → 50s | 16 → 16 ms | changed |
| NightElf-52-s40 | 21.39 | 20.61 | -3.6% | -0.7% | 55s → 42s | 13 → 15 ms | changed |
| Orc-22-behind | 12.79 | 11.69 | -8.6% | -1.4% | 23s → 32s | 18 → 19 ms | changed |
| Human-30-behind | 13.55 | 12.48 | -7.9% | -0.2% | 27s → 45s | 16 → 14 ms | changed |
| Undead-38-behind | 15.52 | 15.66 | +0.9% | -7.0% | 42s → 43s | 21 → 17 ms | changed |
| NightElf-15-behind | 8.04 | 7.07 | -12.0% | +10.5% | 26s → 21s | 13 → 16 ms | changed |
| J-Orc | 152.16 | 144.88 | -4.8% | +0.0% | 125s → 138s | 15 → 24 ms | changed |
| J-Orc_D | 141.86 | 137.85 | -2.8% | +0.0% | 353s → 437s | 19 → 24 ms | changed |
| J-Undead | 146.35 | 145.60 | -0.5% | +0.0% | 132s → 105s | 14 → 14 ms | changed |
| J-Tauren | 149.19 | 146.46 | -1.8% | +0.0% | 151s → 137s | 17 → 14 ms | changed |
| J-Troll | 153.77 | 153.65 | -0.1% | +0.0% | 196s → 203s | 18 → 17 ms | changed |
| J-SkyborneH | 145.46 | 144.61 | -0.6% | +0.0% | 113s → 151s | 15 → 20 ms | changed |
| J-Human | 139.77 | 144.20 | +3.2% | -2.4% | 186s → 190s | 21 → 17 ms | changed |
| J-Human_D | 143.61 | 137.64 | -4.2% | +1.5% | 458s → 532s | 18 → 20 ms | changed |
| J-NightElf | 140.90 | 137.76 | -2.2% | -7.2% | 202s → 163s | 14 → 22 ms | changed |
| J-Dwarf | 146.42 | 149.08 | +1.8% | +0.0% | 219s → 194s | 23 → 23 ms | changed |
| J-Gnome | 136.88 | 140.62 | +2.7% | +0.0% | 272s → 258s | 30 → 19 ms | changed |
| J-SkyborneA | 142.56 | 142.01 | -0.4% | -0.2% | 176s → 203s | 15 → 33 ms | changed |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** -14.1% the run before → -14.4% now (ours 1453.4 → 1448.9 h, RestedXP 1692.3 → 1692.3 h, 10 races).

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 179.56 | 149.08 | -17.0% | 3.1 / 4.6 | 16.0 / 16.5 | 38.0 / 36.1 | 76.0 / 65.7 | 123.8 / 100.8 | 1079 | 8 | 17 quests not in our data, 4 before our prereqs, 119 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Gnome | 45 | 60 | 179.56 | 140.62 | -21.7% | 3.1 / 4.6 | 16.0 / 16.6 | 38.0 / 37.4 | 76.0 / 60.1 | 123.8 / 95.1 | 1079 | 8 | 17 quests not in our data, 4 before our prereqs, 119 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Human | 44 | 60 | 178.21 | 144.20 | -19.1% | 3.4 / 4.8 | 15.5 / 16.6 | 37.9 / 36.4 | 75.7 / 59.9 | 123.2 / 95.2 | 1086 | 0 | 19 quests not in our data, 4 before our prereqs, 117 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| NightElf | 43 | 60 | 179.03 | 137.76 | -23.1% | 3.6 / 4.5 | 15.4 / 16.1 | 37.7 / 36.6 | 75.5 / 58.5 | 123.2 / 92.5 | 1068 | 54 | 17 quests not in our data, 3 before our prereqs, 112 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (174 min) |
| Orc | 37 | 60 | 159.53 | 144.88 | -9.2% | 3.5 / 5.7 | 15.0 / 17.3 | 35.9 / 41.2 | 70.5 / 70.4 | 112.3 / 103.3 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| SkyborneA | 43 | 60 | 179.30 | 142.01 | -20.8% | 2.6 / 5.0 | 15.2 / 16.9 | 37.3 / 37.1 | 76.1 / 58.1 | 124.2 / 93.3 | 1091 | 0 | 27 quests not in our data, 4 before our prereqs, 112 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| SkyborneH | 35 | 60 | 158.25 | 144.61 | -8.6% | 2.6 / 5.7 | 14.5 / 17.2 | 35.4 / 42.4 | 69.7 / 70.9 | 111.5 / 102.9 | 953 | 0 | 19 quests not in our data, 3 before our prereqs, 74 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (180 min) |
| Tauren | 34 | 60 | 160.38 | 146.46 | -8.7% | 3.8 / 5.7 | 17.2 / 17.5 | 37.5 / 42.9 | 71.6 / 72.4 | 112.9 / 104.6 | 917 | 0 | 9 quests not in our data, 3 before our prereqs, 76 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (181 min) |
| Troll | 37 | 60 | 159.53 | 153.65 | -3.7% | 3.5 / 5.5 | 15.0 / 17.3 | 35.9 / 42.6 | 70.5 / 78.0 | 112.3 / 112.0 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| Undead | 35 | 60 | 158.94 | 145.60 | -8.4% | 3.6 / 5.8 | 15.3 / 16.7 | 35.9 / 43.0 | 70.0 / 71.8 | 111.9 / 104.8 | 946 | 0 | 8 quests not in our data, 3 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (179 min) |

**All races, to where RestedXP ends:** RestedXP 1692.3 h, ours (head) 1448.9 h (-14.4%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 1448.9 h (10 races) | 1692.3 h | -14.4% |
