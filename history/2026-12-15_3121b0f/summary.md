# Benchmark of main at 3121b0f (2026-12-15)

Compared with the run before: `2026-12-14_1a26df1` (base) → this run (head).

**Commits since then that touch code or data:**

- [`3121b0f`](../../../../commit/3121b0f66770262c02bf521e2b28bcac6889cc9a) Guide routes rebuilt for 71b0cd0
- [`3f09a2d`](../../../../commit/3f09a2ddc7b8cc872061ed8e37f12b9833f28c4d) Zone routes rebuilt for 71b0cd0
- [`a465a1f`](../../../../commit/a465a1f0f248339c587e0e1e9199961bd97e0983) Start items handed out by friendly NPCs: nearest same-faction giver, no kill farm
- [`b55bbb7`](../../../../commit/b55bbb7e3abe2830c5dbded0f625256a6d132a71) Wowhead Bulk Saver: Mount Hyjal monsters first in the mob list
- [`6d71035`](../../../../commit/6d710353ec4f22aaad70ef7d9664933ac3e943ca) Wowhead Bulk Saver: mob list covers every Forever NPC on Wowhead
- [`3222c71`](../../../../commit/3222c719f7d21ac63db768c3af7df8a9042014fb) Wowhead Bulk Saver: save mob pages with every page of their drop tables
- [`1b6be9c`](../../../../commit/1b6be9c08a9fdd2511d078974ecf16ca56cb90cc) Guide routes rebuilt for edb45f0
- [`25dbb56`](../../../../commit/25dbb560a6bf0ec7a9a55656159c845f5afe9fb5) Zone routes rebuilt for edb45f0
- [`564b7ab`](../../../../commit/564b7aba0325eab3500bc7bde24beb9e3561e669) Attunement/Chain: Tier 0.5 titled Tier 0.5
- [`1de793f`](../../../../commit/1de793fe6ae31e4e96be95c2995b001acaec5680) Attunement/Chain: the game's item or quest name, the common name in grey
- [`50205ec`](../../../../commit/50205ec6797ee2e91b2e03eef21fa7a899fc316e) Zone routes rebuilt for 12ef30b
- [`c40e5f0`](../../../../commit/c40e5f0c54dd1da283b6f4d6b0bd8e189b214f55) Attunement/Chain page: the chain's note on its own line
- [`12ef30b`](../../../../commit/12ef30b17282569024827a8bf3fecdac2d4142cb) Merge work/tier05-class-chain-20261213-225134: Tier 0.5 Dungeon Set chain, picked by class
- [`7730073`](../../../../commit/7730073a05c02f5903a6746e04c9db56d6f018e0) Attunement/Chain: Tier 0.5 Dungeon Set chain, picked by class
- [`770c9b0`](../../../../commit/770c9b0a68eadf9cd1adcb9c39d0b4889ab05ddd) Zone routes rebuilt for 6d218bd
- [`fa88d67`](../../../../commit/fa88d67627b3e7010034b4a2c9f7ba277ceb6203) Attunement/Chain: Scepter of Celebras and the Dalaran Sewer Key
- [`56880f6`](../../../../commit/56880f69e63761aa8643eb519758e0d3c98f23ab) Attunement/Chain: Shadowforge Key (Dark Iron Legacy)
- [`8ad9c67`](../../../../commit/8ad9c67049b1f38da6aa58a54cc7b45a6c20ad23) Objective progress: the closest-fitting log line, not the first one holding the name
- [`1fb8d0b`](../../../../commit/1fb8d0b5e5d5db1e56ef0ea2a2da695f9f01081a) Attunement/Chain: Seal of Ascension, the Upper Blackrock Spire key
- [`0dfa1af`](../../../../commit/0dfa1af37122c850d3cb8d3d75e4caf324b75d7b) Attunement/Chain: Onyxia Attunement, each faction's version picked automatically
- [`bd9c949`](../../../../commit/bd9c9491b8b0e95315e4f36965ee5de213f3f11c) Attunement/Chain: The Key to Scholomance, each faction's version picked automatically
- [`d8ca9a5`](../../../../commit/d8ca9a529170fb5b886e33fb652666f55f62409c) Attunement/Chain: a checked chain plans only that chain, right now
- [`b7d2840`](../../../../commit/b7d2840add7fb90c5be089ef8fb1f46adde66fb4) Attunement/Chain option: checked chains planned first, In Dreams the first chain

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 1453.2 h → 1448.3 h in all (-0.34%), faster in 4, slower in 5 of 10.
**Hours to gain 5 levels:** mean +0.21%, median +0.00%; faster in 7, slower in 10, about equal in 27 of 44.
**First-plan score:** mean +0.75%, median +0.00%.
**Planner CPU:** head/base 0.85x (geometric mean). **Worst frame slice:** base 30 ms, head 30 ms (median 16 → 15 ms).
**Walked steps identical:** 27 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 27%, `[string "<python>"]:1777 buildFollowups` 18%, `[string "<python>"]:301 vec` 9%, `[string "<python>"]:62 num3` 7%, `[string "<python>"]:67 find` 4%, `[string "<python>"]:156 walkYards` 3%, `[string "<python>"]:395 Usable` 2%, `[string "<python>"]:840 objStops` 2%, `[string "<python>"]:429 Window` 2%, `[string "<python>"]:2538 scan` 2%

**Errors:**
- `J-Troll`: base missing, head ok
- `J-Gnome`: base missing, head ok

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 2.64 | 2.64 | +0.0% | +0.0% | 8s → 6s | 14 → 10 ms | same |
| Orc-8-s15 | 4.61 | 4.61 | +0.0% | +0.0% | 23s → 18s | 16 → 12 ms | same |
| Orc_D-15-s40 | 6.55 | 6.79 | +3.7% | +3.5% | 30s → 34s | 19 → 13 ms | changed |
| Orc_D-22-s0 | 11.69 | 10.99 | -6.0% | +20.8% | 68s → 38s | 17 → 15 ms | changed |
| Orc_D-30-s15 | 14.95 | 14.73 | -1.5% | +12.5% | 62s → 49s | 15 → 12 ms | changed |
| Orc_D-38-s40 | 15.33 | 15.70 | +2.4% | -8.7% | 72s → 54s | 15 → 11 ms | changed |
| Orc_D-45-s0 | 17.65 | 18.05 | +2.3% | -1.3% | 54s → 55s | 14 → 11 ms | changed |
| Orc_D-52-s15 | 21.49 | 22.12 | +2.9% | -4.3% | 94s → 82s | 14 → 14 ms | changed |
| Undead-1-s0 | 2.59 | 2.59 | +0.0% | +0.0% | 9s → 7s | 11 → 12 ms | same |
| Undead-8-s40 | 4.25 | 4.25 | +0.0% | +0.0% | 23s → 17s | 16 → 12 ms | same |
| Undead-15-s0 | 7.84 | 7.84 | +0.0% | +0.0% | 15s → 17s | 12 → 11 ms | same |
| Undead-22-s15 | 13.15 | 13.45 | +2.2% | +3.0% | 21s → 18s | 14 → 23 ms | changed |
| Undead-30-s40 | 15.66 | 14.89 | -4.9% | -1.2% | 28s → 27s | 12 → 23 ms | changed |
| Undead-38-s0 | 15.33 | 15.55 | +1.4% | -8.5% | 36s → 26s | 16 → 13 ms | changed |
| Undead-45-s15 | 18.93 | 18.37 | -3.0% | -4.9% | 24s → 33s | 11 → 12 ms | changed |
| Undead-52-s40 | 19.45 | 20.50 | +5.4% | +15.0% | 48s → 44s | 14 → 14 ms | changed |
| Tauren-1-s0 | 2.45 | 2.45 | +0.0% | +0.0% | 8s → 7s | 13 → 18 ms | same |
| Tauren-8-s0 | 5.14 | 5.14 | +0.0% | +0.0% | 10s → 8s | 16 → 12 ms | same |
| Tauren-15-s15 | 7.42 | 7.42 | +0.0% | +0.0% | 17s → 19s | 12 → 12 ms | same |
| Tauren-22-s40 | 11.90 | 11.90 | +0.0% | +0.0% | 30s → 28s | 16 → 18 ms | same |
| Tauren-30-s0 | 19.67 | 19.67 | +0.0% | +0.0% | 10s → 8s | 14 → 10 ms | same |
| Tauren-38-s15 | 14.36 | 14.36 | +0.0% | +0.0% | 35s → 28s | 16 → 12 ms | same |
| Tauren-45-s40 | 17.57 | 17.57 | +0.0% | +0.0% | 24s → 28s | 12 → 14 ms | same |
| Tauren-52-s0 | 22.30 | 22.18 | -0.5% | +3.3% | 30s → 29s | 15 → 13 ms | changed |
| Human-1-s0 | 1.67 | 1.67 | +0.0% | +0.0% | 8s → 6s | 14 → 17 ms | same |
| Human-8-s15 | 4.28 | 4.28 | +0.0% | +0.0% | 22s → 17s | 20 → 20 ms | same |
| Human_D-15-s40 | 7.64 | 7.64 | +0.0% | +0.0% | 31s → 35s | 10 → 12 ms | same |
| Human_D-22-s0 | 9.25 | 9.25 | +0.0% | +0.0% | 52s → 47s | 17 → 21 ms | same |
| Human_D-30-s15 | 13.68 | 13.68 | +0.0% | +0.0% | 62s → 51s | 14 → 12 ms | same |
| Human_D-38-s40 | 15.32 | 15.32 | +0.0% | +0.0% | 78s → 59s | 15 → 12 ms | same |
| Human_D-45-s0 | 19.19 | 20.55 | +7.1% | -2.2% | 70s → 89s | 24 → 18 ms | changed |
| Human_D-52-s15 | 23.90 | 18.60 | -22.2% | +19.0% | 130s → 82s | 15 → 24 ms | changed |
| NightElf-1-s0 | 1.72 | 1.72 | +0.0% | +0.0% | 8s → 6s | 19 → 14 ms | same |
| NightElf-8-s40 | 4.09 | 4.09 | +0.0% | +0.0% | 22s → 17s | 22 → 16 ms | same |
| NightElf-15-s0 | 7.67 | 7.67 | +0.0% | +0.0% | 18s → 20s | 18 → 16 ms | same |
| NightElf-22-s15 | 10.03 | 10.03 | +0.0% | +0.0% | 37s → 34s | 22 → 22 ms | same |
| NightElf-30-s40 | 12.59 | 12.59 | +0.0% | +0.0% | 30s → 24s | 22 → 17 ms | same |
| NightElf-38-s0 | 16.51 | 16.51 | +0.0% | +0.0% | 42s → 33s | 20 → 19 ms | same |
| NightElf-45-s15 | 20.32 | 20.32 | +0.0% | +0.0% | 41s → 48s | 19 → 16 ms | same |
| NightElf-52-s40 | 21.44 | 21.39 | -0.2% | +0.0% | 54s → 48s | 23 → 16 ms | changed |
| Orc-22-behind | 11.04 | 12.79 | +15.9% | -7.3% | 15s → 14s | 14 → 12 ms | changed |
| Human-30-behind | 13.55 | 13.55 | +0.0% | +0.0% | 36s → 27s | 12 → 19 ms | same |
| Undead-38-behind | 14.87 | 15.52 | +4.3% | -5.6% | 25s → 28s | 11 → 11 ms | changed |
| NightElf-15-behind | 8.04 | 8.04 | +0.0% | +0.0% | 24s → 23s | 21 → 20 ms | same |
| J-Orc | 153.26 | 152.16 | -0.7% | +0.0% | 202s → 152s | 19 → 20 ms | changed |
| J-Orc_D | 147.96 | 141.86 | -4.1% | +0.0% | 404s → 283s | 16 → 15 ms | changed |
| J-Undead | 147.26 | 146.35 | -0.6% | +0.0% | 175s → 116s | 17 → 17 ms | changed |
| J-Tauren | 148.68 | 149.19 | +0.3% | +0.0% | 180s → 126s | 24 → 18 ms | changed |
| J-SkyborneH | 145.23 | 145.46 | +0.2% | +0.0% | 146s → 120s | 16 → 14 ms | changed |
| J-Human | 141.50 | 139.77 | -1.2% | +0.0% | 261s → 213s | 26 → 30 ms | changed |
| J-Human_D | 141.13 | 143.61 | +1.8% | +0.0% | 491s → 341s | 18 → 17 ms | changed |
| J-NightElf | 139.34 | 140.90 | +1.1% | +0.0% | 261s → 179s | 30 → 21 ms | changed |
| J-Dwarf | 146.47 | 146.42 | -0.0% | +0.0% | 266s → 188s | 21 → 24 ms | changed |
| J-SkyborneA | 142.34 | 142.56 | +0.2% | +0.0% | 203s → 166s | 24 → 20 ms | changed |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** -14.0% the run before → -14.1% now (ours 1164.1 → 1453.4 h, RestedXP 1353.2 → 1692.3 h, 10 races).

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
