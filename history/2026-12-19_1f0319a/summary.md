# Benchmark of main at 1f0319a (2026-12-19)

Compared with the run before: `2026-12-15_3121b0f` (base) → this run (head).

**Commits since then that touch code or data:**

- [`d6076d7`](../../../../commit/d6076d779ebc6793ff94abc13da6217edaa11287) Guide routes rebuilt for d58e705
- [`9f96c5b`](../../../../commit/9f96c5bb7bac62913d67bb3491f6b7c8b82a9b4d) Zone routes rebuilt for d58e705
- [`d58e705`](../../../../commit/d58e705cf04660fc62ad2bd1eaefc7d24442d14e) Merge work/scarlet-disguise-text-20261218-182406: clearer Scarlet Subterfuge disguise warning
- [`00db7d3`](../../../../commit/00db7d31e8db0903ec02d9c8a3317aa04a71d67d) Scarlet Subterfuge: say what drops the disguise (mining, herbing, clicking objects)
- [`a42bd27`](../../../../commit/a42bd27084d71fbce9c0990d55fc37d0064be086) Guide routes rebuilt for 00c671c
- [`670cdde`](../../../../commit/670cdded70c5600cf0543fc1dfe77025d8f7aa47) Zone routes rebuilt for 00c671c
- [`549c4c1`](../../../../commit/549c4c1556e0dd1b983370220b381c72b9fefc41) Scarlet Subterfuge: get the Scarlet Illusion from Myranda first, a step checked by the aura

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 1738.9 h → 1738.9 h in all (+0.00%), faster in 0, slower in 0 of 12.
**Hours to gain 5 levels:** mean +0.00%, median +0.00%; faster in 0, slower in 0, about equal in 44 of 44.
**First-plan score:** mean +0.00%, median +0.00%.
**Planner CPU:** head/base 1.10x (geometric mean). **Worst frame slice:** base 30 ms, head 31 ms (median 15 → 16 ms).
**Walked steps identical:** 56 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 19%, `[string "<python>"]:1785 buildFollowups` 10%, `[string "<python>"]:847 objStops` 6%, `[string "<python>"]:2546 scan` 6%, `[string "<python>"]:301 vec` 5%, `[string "<python>"]:3701 warmSeed` 4%, `[string "<python>"]:3394 Play` 3%, `[string "<python>"]:62 num3` 3%, `[string "<python>"]:67 find` 3%, `[string "<python>"]:1285 PathXP` 3%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 2.64 | 2.64 | +0.0% | +0.0% | 6s → 8s | 10 → 16 ms | same |
| Orc-8-s15 | 4.61 | 4.61 | +0.0% | +0.0% | 18s → 17s | 12 → 31 ms | same |
| Orc_D-15-s40 | 6.79 | 6.79 | +0.0% | +0.0% | 34s → 25s | 13 → 9 ms | same |
| Orc_D-22-s0 | 10.99 | 10.99 | +0.0% | +0.0% | 38s → 44s | 15 → 15 ms | same |
| Orc_D-30-s15 | 14.73 | 14.73 | +0.0% | +0.0% | 49s → 63s | 12 → 20 ms | same |
| Orc_D-38-s40 | 15.70 | 15.70 | +0.0% | +0.0% | 54s → 55s | 11 → 12 ms | same |
| Orc_D-45-s0 | 18.05 | 18.05 | +0.0% | +0.0% | 55s → 41s | 11 → 11 ms | same |
| Orc_D-52-s15 | 22.12 | 22.12 | +0.0% | +0.0% | 82s → 98s | 14 → 15 ms | same |
| Undead-1-s0 | 2.59 | 2.59 | +0.0% | +0.0% | 7s → 8s | 12 → 14 ms | same |
| Undead-8-s40 | 4.25 | 4.25 | +0.0% | +0.0% | 17s → 19s | 12 → 14 ms | same |
| Undead-15-s0 | 7.84 | 7.84 | +0.0% | +0.0% | 17s → 14s | 11 → 12 ms | same |
| Undead-22-s15 | 13.45 | 13.45 | +0.0% | +0.0% | 18s → 21s | 23 → 16 ms | same |
| Undead-30-s40 | 14.89 | 14.89 | +0.0% | +0.0% | 27s → 34s | 23 → 12 ms | same |
| Undead-38-s0 | 15.55 | 15.55 | +0.0% | +0.0% | 26s → 28s | 13 → 15 ms | same |
| Undead-45-s15 | 18.37 | 18.37 | +0.0% | +0.0% | 33s → 25s | 12 → 10 ms | same |
| Undead-52-s40 | 20.50 | 20.50 | +0.0% | +0.0% | 44s → 52s | 14 → 16 ms | same |
| Tauren-1-s0 | 2.45 | 2.45 | +0.0% | +0.0% | 7s → 9s | 18 → 22 ms | same |
| Tauren-8-s0 | 5.14 | 5.14 | +0.0% | +0.0% | 8s → 8s | 12 → 16 ms | same |
| Tauren-15-s15 | 7.42 | 7.42 | +0.0% | +0.0% | 19s → 14s | 12 → 11 ms | same |
| Tauren-22-s40 | 11.90 | 11.90 | +0.0% | +0.0% | 28s → 31s | 18 → 17 ms | same |
| Tauren-30-s0 | 19.67 | 19.67 | +0.0% | +0.0% | 8s → 12s | 10 → 19 ms | same |
| Tauren-38-s15 | 14.36 | 14.36 | +0.0% | +0.0% | 28s → 28s | 12 → 17 ms | same |
| Tauren-45-s40 | 17.57 | 17.57 | +0.0% | +0.0% | 28s → 21s | 14 → 14 ms | same |
| Tauren-52-s0 | 22.18 | 22.18 | +0.0% | +0.0% | 29s → 34s | 13 → 16 ms | same |
| Human-1-s0 | 1.67 | 1.67 | +0.0% | +0.0% | 6s → 9s | 17 → 17 ms | same |
| Human-8-s15 | 4.28 | 4.28 | +0.0% | +0.0% | 17s → 19s | 20 → 25 ms | same |
| Human_D-15-s40 | 7.64 | 7.64 | +0.0% | +0.0% | 35s → 26s | 12 → 10 ms | same |
| Human_D-22-s0 | 9.25 | 9.25 | +0.0% | +0.0% | 47s → 55s | 21 → 20 ms | same |
| Human_D-30-s15 | 13.68 | 13.68 | +0.0% | +0.0% | 51s → 69s | 12 → 17 ms | same |
| Human_D-38-s40 | 15.32 | 15.32 | +0.0% | +0.0% | 59s → 59s | 12 → 14 ms | same |
| Human_D-45-s0 | 20.55 | 20.55 | +0.0% | +0.0% | 89s → 64s | 18 → 11 ms | same |
| Human_D-52-s15 | 18.60 | 18.60 | +0.0% | +0.0% | 82s → 95s | 24 → 25 ms | same |
| NightElf-1-s0 | 1.72 | 1.72 | +0.0% | +0.0% | 6s → 9s | 14 → 11 ms | same |
| NightElf-8-s40 | 4.09 | 4.09 | +0.0% | +0.0% | 17s → 18s | 16 → 13 ms | same |
| NightElf-15-s0 | 7.67 | 7.67 | +0.0% | +0.0% | 20s → 15s | 16 → 18 ms | same |
| NightElf-22-s15 | 10.03 | 10.03 | +0.0% | +0.0% | 34s → 38s | 22 → 18 ms | same |
| NightElf-30-s40 | 12.59 | 12.59 | +0.0% | +0.0% | 24s → 32s | 17 → 20 ms | same |
| NightElf-38-s0 | 16.51 | 16.51 | +0.0% | +0.0% | 33s → 32s | 19 → 12 ms | same |
| NightElf-45-s15 | 20.32 | 20.32 | +0.0% | +0.0% | 48s → 38s | 16 → 13 ms | same |
| NightElf-52-s40 | 21.39 | 21.39 | +0.0% | +0.0% | 48s → 54s | 16 → 16 ms | same |
| Orc-22-behind | 12.79 | 12.79 | +0.0% | +0.0% | 14s → 21s | 12 → 18 ms | same |
| Human-30-behind | 13.55 | 13.55 | +0.0% | +0.0% | 27s → 28s | 19 → 14 ms | same |
| Undead-38-behind | 15.52 | 15.52 | +0.0% | +0.0% | 28s → 22s | 11 → 13 ms | same |
| NightElf-15-behind | 8.04 | 8.04 | +0.0% | +0.0% | 23s → 26s | 20 → 16 ms | same |
| J-Orc | 152.16 | 152.16 | +0.0% | +0.0% | 152s → 193s | 20 → 17 ms | same |
| J-Orc_D | 141.86 | 141.86 | +0.0% | +0.0% | 283s → 295s | 15 → 13 ms | same |
| J-Undead | 146.35 | 146.35 | +0.0% | +0.0% | 116s → 130s | 17 → 15 ms | same |
| J-Tauren | 149.19 | 149.19 | +0.0% | +0.0% | 126s → 183s | 18 → 16 ms | same |
| J-Troll | 153.77 | 153.77 | +0.0% | +0.0% | 121s → 196s | 13 → 17 ms | same |
| J-SkyborneH | 145.46 | 145.46 | +0.0% | +0.0% | 120s → 184s | 14 → 19 ms | same |
| J-Human | 139.77 | 139.77 | +0.0% | +0.0% | 213s → 285s | 30 → 26 ms | same |
| J-Human_D | 143.61 | 143.61 | +0.0% | +0.0% | 341s → 359s | 17 → 16 ms | same |
| J-NightElf | 140.90 | 140.90 | +0.0% | +0.0% | 179s → 211s | 21 → 18 ms | same |
| J-Dwarf | 146.42 | 146.42 | +0.0% | +0.0% | 188s → 269s | 24 → 17 ms | same |
| J-Gnome | 136.88 | 136.88 | +0.0% | +0.0% | 169s → 262s | 15 → 22 ms | same |
| J-SkyborneA | 142.56 | 142.56 | +0.0% | +0.0% | 166s → 257s | 20 → 24 ms | same |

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
