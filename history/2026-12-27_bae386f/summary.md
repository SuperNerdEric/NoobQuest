# Benchmark of main at bae386f (2026-12-27)

Compared with the run before: `2026-12-20_ae0947b` (base) → this run (head).

**Commits since then that touch code or data:**

- [`0223712`](../../../../commit/0223712626bea5e506f7b08acd18dda89986f04b) Guide routes rebuilt for 6690915
- [`67db4b9`](../../../../commit/67db4b93cafd6affab56e19aa67f8f2b5884e785) Zone routes rebuilt for 6690915
- [`307b7ca`](../../../../commit/307b7ca5f653fd5e5333e3071c34288aae96395e) Specific zone takes the quests elsewhere that lead into the zone
- [`2a242e7`](../../../../commit/2a242e78faf7f006b62818dab02539d5d3e1365e) Zone plans: a shop outside the zone no longer drops the quest

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 1738.9 h → 1738.9 h in all (+0.00%), faster in 0, slower in 0 of 12.
**Hours to gain 5 levels:** mean +0.00%, median +0.00%; faster in 0, slower in 0, about equal in 44 of 44.
**First-plan score:** mean +0.00%, median +0.00%.
**Planner CPU:** head/base 0.96x (geometric mean). **Worst frame slice:** base 38 ms, head 30 ms (median 17 → 17 ms).
**Walked steps identical:** 56 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:301 vec` 18%, `[string "<python>"]:47 initWalks` 17%, `[string "<python>"]:62 num3` 12%, `[string "<python>"]:67 find` 11%, `[string "<python>"]:1789 buildFollowups` 8%, `[string "<python>"]:24 key` 3%, `[string "<python>"]:156 walkYards` 2%, `[string "<python>"]:240 buildOnce` 2%, `[string "<python>"]:3398 Play` 2%, `[string "<python>"]:851 objStops` 1%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 2.64 | 2.64 | +0.0% | +0.0% | 9s → 9s | 17 → 18 ms | same |
| Orc-8-s15 | 4.61 | 4.61 | +0.0% | +0.0% | 24s → 17s | 38 → 27 ms | same |
| Orc_D-15-s40 | 6.79 | 6.79 | +0.0% | +0.0% | 47s → 52s | 18 → 18 ms | same |
| Orc_D-22-s0 | 10.99 | 10.99 | +0.0% | +0.0% | 39s → 45s | 15 → 15 ms | same |
| Orc_D-30-s15 | 14.73 | 14.73 | +0.0% | +0.0% | 70s → 73s | 15 → 15 ms | same |
| Orc_D-38-s40 | 15.70 | 15.70 | +0.0% | +0.0% | 72s → 52s | 13 → 12 ms | same |
| Orc_D-45-s0 | 18.05 | 18.05 | +0.0% | +0.0% | 76s → 91s | 17 → 23 ms | same |
| Orc_D-52-s15 | 22.12 | 22.12 | +0.0% | +0.0% | 86s → 99s | 16 → 20 ms | same |
| Undead-1-s0 | 2.59 | 2.59 | +0.0% | +0.0% | 10s → 10s | 12 → 15 ms | same |
| Undead-8-s40 | 4.25 | 4.25 | +0.0% | +0.0% | 22s → 17s | 15 → 12 ms | same |
| Undead-15-s0 | 7.84 | 7.84 | +0.0% | +0.0% | 24s → 29s | 16 → 25 ms | same |
| Undead-22-s15 | 13.45 | 13.45 | +0.0% | +0.0% | 19s → 21s | 17 → 17 ms | same |
| Undead-30-s40 | 14.89 | 14.89 | +0.0% | +0.0% | 38s → 40s | 16 → 17 ms | same |
| Undead-38-s0 | 15.55 | 15.55 | +0.0% | +0.0% | 35s → 26s | 16 → 13 ms | same |
| Undead-45-s15 | 18.37 | 18.37 | +0.0% | +0.0% | 47s → 55s | 18 → 23 ms | same |
| Undead-52-s40 | 20.50 | 20.50 | +0.0% | +0.0% | 47s → 52s | 16 → 16 ms | same |
| Tauren-1-s0 | 2.45 | 2.45 | +0.0% | +0.0% | 10s → 11s | 22 → 24 ms | same |
| Tauren-8-s0 | 5.14 | 5.14 | +0.0% | +0.0% | 11s → 8s | 16 → 14 ms | same |
| Tauren-15-s15 | 7.42 | 7.42 | +0.0% | +0.0% | 27s → 29s | 16 → 26 ms | same |
| Tauren-22-s40 | 11.90 | 11.90 | +0.0% | +0.0% | 29s → 31s | 19 → 17 ms | same |
| Tauren-30-s0 | 19.67 | 19.67 | +0.0% | +0.0% | 12s → 13s | 18 → 20 ms | same |
| Tauren-38-s15 | 14.36 | 14.36 | +0.0% | +0.0% | 36s → 26s | 16 → 14 ms | same |
| Tauren-45-s40 | 17.57 | 17.57 | +0.0% | +0.0% | 40s → 40s | 18 → 18 ms | same |
| Tauren-52-s0 | 22.18 | 22.18 | +0.0% | +0.0% | 31s → 34s | 17 → 19 ms | same |
| Human-1-s0 | 1.67 | 1.67 | +0.0% | +0.0% | 10s → 10s | 15 → 18 ms | same |
| Human-8-s15 | 4.28 | 4.28 | +0.0% | +0.0% | 22s → 16s | 20 → 16 ms | same |
| Human_D-15-s40 | 7.64 | 7.64 | +0.0% | +0.0% | 48s → 52s | 17 → 19 ms | same |
| Human_D-22-s0 | 9.25 | 9.25 | +0.0% | +0.0% | 52s → 55s | 23 → 24 ms | same |
| Human_D-30-s15 | 13.68 | 13.68 | +0.0% | +0.0% | 77s → 80s | 16 → 18 ms | same |
| Human_D-38-s40 | 15.32 | 15.32 | +0.0% | +0.0% | 74s → 56s | 13 → 10 ms | same |
| Human_D-45-s0 | 20.55 | 20.55 | +0.0% | +0.0% | 119s → 121s | 20 → 16 ms | same |
| Human_D-52-s15 | 18.60 | 18.60 | +0.0% | +0.0% | 87s → 95s | 22 → 25 ms | same |
| NightElf-1-s0 | 1.72 | 1.72 | +0.0% | +0.0% | 10s → 10s | 14 → 15 ms | same |
| NightElf-8-s40 | 4.09 | 4.09 | +0.0% | +0.0% | 22s → 17s | 14 → 12 ms | same |
| NightElf-15-s0 | 7.67 | 7.67 | +0.0% | +0.0% | 28s → 29s | 27 → 26 ms | same |
| NightElf-22-s15 | 10.03 | 10.03 | +0.0% | +0.0% | 36s → 39s | 19 → 17 ms | same |
| NightElf-30-s40 | 12.59 | 12.59 | +0.0% | +0.0% | 37s → 38s | 18 → 17 ms | same |
| NightElf-38-s0 | 16.51 | 16.51 | +0.0% | +0.0% | 41s → 33s | 13 → 11 ms | same |
| NightElf-45-s15 | 20.32 | 20.32 | +0.0% | +0.0% | 68s → 72s | 14 → 16 ms | same |
| NightElf-52-s40 | 21.39 | 21.39 | +0.0% | +0.0% | 51s → 55s | 14 → 13 ms | same |
| Orc-22-behind | 12.79 | 12.79 | +0.0% | +0.0% | 23s → 23s | 17 → 18 ms | same |
| Human-30-behind | 13.55 | 13.55 | +0.0% | +0.0% | 35s → 27s | 17 → 16 ms | same |
| Undead-38-behind | 15.52 | 15.52 | +0.0% | +0.0% | 40s → 42s | 20 → 21 ms | same |
| NightElf-15-behind | 8.04 | 8.04 | +0.0% | +0.0% | 24s → 26s | 14 → 13 ms | same |
| J-Orc | 152.16 | 152.16 | +0.0% | +0.0% | 142s → 125s | 14 → 15 ms | same |
| J-Orc_D | 141.86 | 141.86 | +0.0% | +0.0% | 486s → 353s | 22 → 19 ms | same |
| J-Undead | 146.35 | 146.35 | +0.0% | +0.0% | 112s → 132s | 15 → 14 ms | same |
| J-Tauren | 149.19 | 149.19 | +0.0% | +0.0% | 184s → 151s | 21 → 17 ms | same |
| J-Troll | 153.77 | 153.77 | +0.0% | +0.0% | 191s → 196s | 18 → 18 ms | same |
| J-SkyborneH | 145.46 | 145.46 | +0.0% | +0.0% | 181s → 113s | 17 → 15 ms | same |
| J-Human | 139.77 | 139.77 | +0.0% | +0.0% | 210s → 186s | 15 → 21 ms | same |
| J-Human_D | 143.61 | 143.61 | +0.0% | +0.0% | 556s → 458s | 27 → 18 ms | same |
| J-NightElf | 140.90 | 140.90 | +0.0% | +0.0% | 175s → 202s | 27 → 14 ms | same |
| J-Dwarf | 146.42 | 146.42 | +0.0% | +0.0% | 265s → 219s | 18 → 23 ms | same |
| J-Gnome | 136.88 | 136.88 | +0.0% | +0.0% | 244s → 272s | 18 → 30 ms | same |
| J-SkyborneA | 142.56 | 142.56 | +0.0% | +0.0% | 245s → 176s | 32 → 15 ms | same |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** -14.1% the run before → -14.1% now (ours 1453.4 → 1453.4 h, RestedXP 1692.3 → 1692.3 h, 10 races).

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 179.56 | 146.42 | -18.5% | 3.1 / 4.5 | 16.0 / 16.2 | 38.0 / 36.7 | 76.0 / 65.3 | 123.8 / 100.4 | 1079 | 8 | 17 quests not in our data, 4 before our prereqs, 119 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Gnome | 45 | 60 | 179.56 | 136.88 | -23.8% | 3.1 / 4.5 | 16.0 / 16.2 | 38.0 / 36.1 | 76.0 / 59.2 | 123.8 / 94.1 | 1079 | 8 | 17 quests not in our data, 4 before our prereqs, 119 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Human | 44 | 60 | 178.21 | 139.77 | -21.6% | 3.4 / 4.8 | 15.5 / 16.1 | 37.9 / 36.4 | 75.7 / 59.2 | 123.2 / 93.8 | 1086 | 0 | 19 quests not in our data, 4 before our prereqs, 117 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| NightElf | 43 | 60 | 179.03 | 140.90 | -21.3% | 3.6 / 4.3 | 15.4 / 15.7 | 37.7 / 37.0 | 75.5 / 59.0 | 123.2 / 92.6 | 1068 | 54 | 17 quests not in our data, 3 before our prereqs, 112 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (174 min) |
| Orc | 37 | 60 | 159.53 | 152.16 | -4.6% | 3.5 / 5.7 | 15.0 / 17.3 | 35.9 / 42.1 | 70.5 / 77.6 | 112.3 / 110.6 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| SkyborneA | 43 | 60 | 179.30 | 142.56 | -20.5% | 2.6 / 5.0 | 15.2 / 17.1 | 37.3 / 37.7 | 76.1 / 59.7 | 124.2 / 94.2 | 1091 | 0 | 27 quests not in our data, 4 before our prereqs, 112 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| SkyborneH | 35 | 60 | 158.25 | 145.46 | -8.1% | 2.6 / 5.7 | 14.5 / 17.2 | 35.4 / 42.3 | 69.7 / 70.7 | 111.5 / 103.4 | 953 | 0 | 19 quests not in our data, 3 before our prereqs, 74 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (180 min) |
| Tauren | 34 | 60 | 160.38 | 149.19 | -7.0% | 3.8 / 5.7 | 17.2 / 17.5 | 37.5 / 43.4 | 71.6 / 72.9 | 112.9 / 106.1 | 917 | 0 | 9 quests not in our data, 3 before our prereqs, 76 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (181 min) |
| Troll | 37 | 60 | 159.53 | 153.77 | -3.6% | 3.5 / 5.5 | 15.0 / 17.3 | 35.9 / 42.4 | 70.5 / 77.3 | 112.3 / 111.2 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| Undead | 35 | 60 | 158.94 | 146.35 | -7.9% | 3.6 / 5.8 | 15.3 / 16.7 | 35.9 / 43.3 | 70.0 / 70.9 | 111.9 / 105.2 | 946 | 0 | 8 quests not in our data, 3 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (179 min) |

**All races, to where RestedXP ends:** RestedXP 1692.3 h, ours (head) 1453.4 h (-14.1%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 1453.4 h (10 races) | 1692.3 h | -14.1% |
