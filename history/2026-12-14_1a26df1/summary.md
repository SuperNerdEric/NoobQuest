# Benchmark of main at 1a26df1 (2026-12-14)

Compared with the run before: `2026-12-10_cf7c7b9` (base) → this run (head).

**Commits since then that touch code or data:**

- [`086a6c9`](../../../../commit/086a6c9efbe88bf70407c2f435b2a5b3d9b270bf) Arrow icons for Notes on Draenethyst, Visions of Another and Blind Vengeance
- [`1b9ce30`](../../../../commit/1b9ce30b38dc2182e1f3cac37708046f676df60a) Guide routes rebuilt for 471b8d8
- [`3f720c6`](../../../../commit/3f720c6aef3497376b161452f70a89b6998f7744) Zone routes rebuilt for 471b8d8
- [`096c9f2`](../../../../commit/096c9f256be55d041796622bc2b68e30013bee63) Strahnbrad Mystery: buy EZ-Thro Dynamite unless the player has a fire source
- [`ef94220`](../../../../commit/ef94220c4a270e69c1ed6f7ddec257b3ccfd2ab3) Zone plans: quests of two bordering zones belong to their zones
- [`5283450`](../../../../commit/5283450b08740f9bc0c570e8a623d780807f34b5) Brewer's Trade: hops sack is on the floor between the fireplace room's stairs

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 1446.1 h → 1453.2 h in all (+0.49%), faster in 6, slower in 4 of 10.
**Hours to gain 5 levels:** mean +0.24%, median +0.00%; faster in 10, slower in 11, about equal in 23 of 44.
**First-plan score:** mean -0.16%, median +0.00%.
**Planner CPU:** head/base 1.09x (geometric mean). **Worst frame slice:** base 31 ms, head 30 ms (median 15 → 16 ms).
**Walked steps identical:** 23 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 25%, `[string "<python>"]:1632 buildFollowups` 15%, `[string "<python>"]:695 objStops` 6%, `[string "<python>"]:2384 scan` 5%, `[string "<python>"]:3232 Play` 3%, `[string "<python>"]:1186 questStops` 3%, `[string "<python>"]:301 vec` 3%, `[string "<python>"]:67 find` 3%, `[string "<python>"]:62 num3` 2%, `[string "<python>"]:1132 PathXP` 2%

**Errors:**
- `J-Troll`: base ok, head missing
- `J-Gnome`: base ok, head missing

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 2.64 | 2.64 | +0.0% | +0.0% | 8s → 8s | 13 → 14 ms | same |
| Orc-8-s15 | 4.61 | 4.61 | +0.0% | +0.0% | 15s → 23s | 10 → 16 ms | same |
| Orc_D-15-s40 | 6.55 | 6.55 | +0.0% | +0.0% | 47s → 30s | 18 → 19 ms | same |
| Orc_D-22-s0 | 11.69 | 11.69 | +0.0% | +0.0% | 46s → 68s | 13 → 17 ms | same |
| Orc_D-30-s15 | 13.53 | 14.95 | +10.4% | -23.4% | 39s → 62s | 14 → 15 ms | changed |
| Orc_D-38-s40 | 14.66 | 15.33 | +4.6% | -6.4% | 43s → 72s | 13 → 15 ms | changed |
| Orc_D-45-s0 | 18.52 | 17.65 | -4.7% | -2.5% | 80s → 54s | 17 → 14 ms | changed |
| Orc_D-52-s15 | 22.83 | 21.49 | -5.9% | +6.2% | 59s → 94s | 11 → 14 ms | changed |
| Undead-1-s0 | 2.59 | 2.59 | +0.0% | +0.0% | 9s → 9s | 13 → 11 ms | same |
| Undead-8-s40 | 4.25 | 4.25 | +0.0% | +0.0% | 14s → 23s | 10 → 16 ms | same |
| Undead-15-s0 | 7.84 | 7.84 | +0.0% | +0.0% | 25s → 15s | 22 → 12 ms | same |
| Undead-22-s15 | 13.15 | 13.15 | +0.0% | +0.0% | 15s → 21s | 11 → 14 ms | same |
| Undead-30-s40 | 15.65 | 15.66 | +0.1% | +0.0% | 31s → 28s | 13 → 12 ms | changed |
| Undead-38-s0 | 15.18 | 15.33 | +1.0% | -3.5% | 22s → 36s | 10 → 16 ms | changed |
| Undead-45-s15 | 18.99 | 18.93 | -0.3% | -2.2% | 34s → 24s | 16 → 11 ms | changed |
| Undead-52-s40 | 20.21 | 19.45 | -3.8% | +8.4% | 37s → 48s | 18 → 14 ms | changed |
| Tauren-1-s0 | 2.45 | 2.45 | +0.0% | +0.0% | 9s → 8s | 15 → 13 ms | same |
| Tauren-8-s0 | 5.14 | 5.14 | +0.0% | +0.0% | 7s → 10s | 10 → 16 ms | same |
| Tauren-15-s15 | 7.42 | 7.42 | +0.0% | +0.0% | 27s → 17s | 16 → 12 ms | same |
| Tauren-22-s40 | 11.90 | 11.90 | +0.0% | +0.0% | 21s → 30s | 12 → 16 ms | same |
| Tauren-30-s0 | 19.67 | 19.67 | +0.0% | +0.0% | 11s → 10s | 14 → 14 ms | same |
| Tauren-38-s15 | 14.21 | 14.36 | +1.1% | +5.8% | 24s → 35s | 16 → 16 ms | changed |
| Tauren-45-s40 | 17.64 | 17.57 | -0.4% | +7.5% | 50s → 24s | 28 → 12 ms | changed |
| Tauren-52-s0 | 22.07 | 22.30 | +1.0% | -7.8% | 23s → 30s | 13 → 15 ms | changed |
| Human-1-s0 | 1.67 | 1.67 | +0.0% | +0.0% | 8s → 8s | 12 → 14 ms | same |
| Human-8-s15 | 4.28 | 4.28 | +0.0% | +0.0% | 15s → 22s | 17 → 20 ms | same |
| Human_D-15-s40 | 7.64 | 7.64 | +0.0% | +0.0% | 47s → 31s | 15 → 10 ms | same |
| Human_D-22-s0 | 9.25 | 9.25 | +0.0% | +0.0% | 37s → 52s | 15 → 17 ms | same |
| Human_D-30-s15 | 13.20 | 13.68 | +3.6% | +3.5% | 70s → 62s | 14 → 14 ms | changed |
| Human_D-38-s40 | 15.44 | 15.32 | -0.8% | -0.4% | 54s → 78s | 13 → 15 ms | changed |
| Human_D-45-s0 | 19.51 | 19.19 | -1.6% | -5.3% | 111s → 70s | 17 → 24 ms | changed |
| Human_D-52-s15 | 23.19 | 23.90 | +3.1% | -3.4% | 96s → 130s | 15 → 15 ms | changed |
| NightElf-1-s0 | 1.72 | 1.72 | +0.0% | +0.0% | 9s → 8s | 15 → 19 ms | same |
| NightElf-8-s40 | 4.09 | 4.09 | +0.0% | +0.0% | 16s → 22s | 11 → 22 ms | same |
| NightElf-15-s0 | 7.67 | 7.67 | +0.0% | +0.0% | 28s → 18s | 14 → 18 ms | same |
| NightElf-22-s15 | 10.03 | 10.03 | +0.0% | +0.0% | 26s → 37s | 15 → 22 ms | same |
| NightElf-30-s40 | 12.81 | 12.59 | -1.7% | +0.0% | 47s → 30s | 13 → 22 ms | changed |
| NightElf-38-s0 | 16.19 | 16.51 | +2.0% | +2.8% | 26s → 42s | 17 → 20 ms | changed |
| NightElf-45-s15 | 20.80 | 20.32 | -2.3% | -2.0% | 44s → 41s | 13 → 19 ms | changed |
| NightElf-52-s40 | 21.02 | 21.44 | +2.0% | +17.0% | 40s → 54s | 19 → 23 ms | changed |
| Orc-22-behind | 11.04 | 11.04 | +0.0% | +0.0% | 17s → 15s | 14 → 14 ms | same |
| Human-30-behind | 12.56 | 13.55 | +7.9% | -2.9% | 23s → 36s | 11 → 12 ms | changed |
| Undead-38-behind | 15.62 | 14.87 | -4.8% | +1.5% | 41s → 25s | 16 → 11 ms | changed |
| NightElf-15-behind | 8.04 | 8.04 | +0.0% | +0.0% | 18s → 24s | 11 → 21 ms | same |
| J-Orc | 153.44 | 153.26 | -0.1% | +0.0% | 134s → 202s | 15 → 19 ms | changed |
| J-Orc_D | 148.52 | 147.96 | -0.4% | +0.0% | 388s → 404s | 16 → 16 ms | changed |
| J-Undead | 146.52 | 147.26 | +0.5% | +0.0% | 123s → 175s | 24 → 17 ms | changed |
| J-Tauren | 148.81 | 148.68 | -0.1% | +0.0% | 197s → 180s | 19 → 24 ms | changed |
| J-SkyborneH | 145.29 | 145.23 | -0.0% | +0.0% | 147s → 146s | 30 → 16 ms | changed |
| J-Human | 142.78 | 141.50 | -0.9% | +0.0% | 187s → 261s | 13 → 26 ms | changed |
| J-Human_D | 139.89 | 141.13 | +0.9% | +0.0% | 457s → 491s | 21 → 18 ms | changed |
| J-NightElf | 132.69 | 139.34 | +5.0% | +0.0% | 180s → 261s | 25 → 30 ms | changed |
| J-Dwarf | 145.15 | 146.47 | +0.9% | +0.0% | 258s → 266s | 31 → 21 ms | changed |
| J-SkyborneA | 143.04 | 142.34 | -0.5% | +0.0% | 194s → 203s | 30 → 24 ms | changed |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** -14.4% the run before → -14.0% now (ours 1448.1 → 1164.1 h, RestedXP 1692.3 → 1353.2 h, 8 races).

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 179.56 | 146.47 | -18.4% | 3.1 / 4.5 | 16.0 / 16.2 | 38.0 / 36.7 | 76.0 / 65.3 | 123.8 / 100.4 | 1079 | 8 | 17 quests not in our data, 4 before our prereqs, 119 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Gnome | 45 | 60 | 179.56 | – | – | – | – | – | – | – | 1079 | 8 | 17 quests not in our data, 4 before our prereqs, 119 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Human | 44 | 60 | 178.21 | 141.50 | -20.6% | 3.4 / 4.8 | 15.5 / 16.1 | 37.9 / 36.4 | 75.7 / 59.2 | 123.2 / 93.8 | 1086 | 0 | 19 quests not in our data, 4 before our prereqs, 117 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| NightElf | 43 | 60 | 179.03 | 139.34 | -22.2% | 3.6 / 4.3 | 15.4 / 15.7 | 37.7 / 37.0 | 75.5 / 59.0 | 123.2 / 92.6 | 1068 | 54 | 17 quests not in our data, 3 before our prereqs, 112 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (174 min) |
| Orc | 37 | 60 | 159.53 | 153.26 | -3.9% | 3.5 / 5.7 | 15.0 / 17.3 | 35.9 / 42.1 | 70.5 / 76.2 | 112.3 / 110.3 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| SkyborneA | 43 | 60 | 179.30 | 142.34 | -20.6% | 2.6 / 5.0 | 15.2 / 17.1 | 37.3 / 37.7 | 76.1 / 59.7 | 124.2 / 94.2 | 1091 | 0 | 27 quests not in our data, 4 before our prereqs, 112 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| SkyborneH | 35 | 60 | 158.25 | 145.23 | -8.2% | 2.6 / 5.7 | 14.5 / 17.2 | 35.4 / 42.3 | 69.7 / 70.7 | 111.5 / 103.4 | 953 | 0 | 19 quests not in our data, 3 before our prereqs, 74 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (180 min) |
| Tauren | 34 | 60 | 160.38 | 148.68 | -7.3% | 3.8 / 5.7 | 17.2 / 17.5 | 37.5 / 43.4 | 71.6 / 72.9 | 112.9 / 106.1 | 917 | 0 | 9 quests not in our data, 3 before our prereqs, 76 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (181 min) |
| Troll | 37 | 60 | 159.53 | – | – | – | – | – | – | – | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| Undead | 35 | 60 | 158.94 | 147.26 | -7.3% | 3.6 / 5.8 | 15.3 / 16.7 | 35.9 / 43.3 | 70.0 / 70.9 | 111.9 / 105.1 | 946 | 0 | 8 quests not in our data, 3 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (179 min) |

**All races, to where RestedXP ends:** RestedXP 1353.2 h, ours (head) 1164.1 h (-14.0%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 1164.1 h (8 races) | 1353.2 h | -14.0% |
