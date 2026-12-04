# Benchmark of main at f701e15 (2026-12-04)

Compared with the run before: `2026-12-04_ea2e719` (base) → this run (head).

**Commits since then that touch code or data:**

- [`f701e15`](../../../../commit/f701e15e150e124ad488314d6273d4d71de4b9d3) Guide routes rebuilt for 8a6d317
- [`14e784b`](../../../../commit/14e784bd0914acac3b1a3cdfebd72287452e8d37) test_repair: read only whole [route] debug lines
- [`dd1a28a`](../../../../commit/dd1a28ab762dfc83a94d565ba83831df4dcd04f5) Router: score chain quests by their best stretch, and a hindsight pass over the finished plan
- [`9b41224`](../../../../commit/9b41224e6843e3f50397e4de051cf54f7b032665) Guide routes rebuilt for 97c53a2
- [`97c53a2`](../../../../commit/97c53a2dd722342c3af27e046b6a42f6fa632763) test_nq: quests without XP are kept only for the chain they open
- [`c32bf4f`](../../../../commit/c32bf4f1d5164c7eaf686c67f1abc986901f9f07) Merge work/hand-read-quest-xp-20261204-090032: quest XP and levels read by hand from every quest page
- [`20f3520`](../../../../commit/20f3520415df6d0199893cad469dcaf7e4c44923) Guide routes rebuilt for 28a68e1
- [`8151391`](../../../../commit/8151391a9b54776cda7856c2771e93797bf94c0a) Share out items several quests in the log ask for
- [`a9be6e3`](../../../../commit/a9be6e35a933a73361575545b67bc9e9914b57d6) Router: plan a no-XP quest for the chain it opens
- [`761a4ff`](../../../../commit/761a4fff57d4f836120b66755a28d7a42b5679af) Quest XP: the build reads the hand-read table, no program makes XP
- [`3ff15fd`](../../../../commit/3ff15fdb403eb35c618e2564db7e4139ef98bbf7) Quest XP: data/quest_xp.json, every quest's level and XP read by hand
- [`8312dba`](../../../../commit/8312dba86c943c91ec539c17ab420ca5e28370bd) Quest XP: reading packets, bookkeeping and the readers' instructions
- [`08993a8`](../../../../commit/08993a8479e379add6723f5c0b8ea1c425a6f7f4) Guide routes rebuilt for 2ddc902
- [`8435e5b`](../../../../commit/8435e5b87e1613dc092c28bf41c13ced7dc2e426) Setting: Only buy items on the Auction House that can't be obtained easily
- [`a2a3abd`](../../../../commit/a2a3abdb8fc7ad24ede6f31b0ee45b8b0ed18322) Keep the live route over /reload and logging off
- [`f7db0eb`](../../../../commit/f7db0ebb8971640ea08c2bcb73f887e4a6fe09e5) Router: farm or buy at the Auction House, whichever costs the route less
- [`3ed88d9`](../../../../commit/3ed88d9d27b2a40bfe9532ac3f8d2a11c23b212e) Quest data: Auction House as an alternative for farmable tradeable items
- [`c312a62`](../../../../commit/c312a6207cff57adf8549988480296fe95dd522b) Guide routes rebuilt for 4e1cfad
- [`cd69de3`](../../../../commit/cd69de302c96f116a700b49fc2a19c02aa73cd4b) Setting: Buy items on the Auction House (on by default)
- [`bf2b66b`](../../../../commit/bf2b66bb79dac5f0976903b417789f65f04184ee) Guide routes rebuilt for ac33d25
- [`8c5b6aa`](../../../../commit/8c5b6aa246083c3594b13c1bd0241bda790697cd) This Light of Mine: an escort step so the route walks Tuttle to the Harborage
- [`9c1b4d8`](../../../../commit/9c1b4d86a72105bef0eaf2abf56027fe895f2764) Guide routes rebuilt for 8390048
- [`45457d0`](../../../../commit/45457d0015ce0034a898d377c37174556d0ef518) Arrow icon catalog follows the hand-fixed objectives
- [`f10ff21`](../../../../commit/f10ff218f3c02ea35ececbb14d5842409a4e2d6d) Guide routes rebuilt for 5ded7fd
- [`ca55960`](../../../../commit/ca55960cf2efaa829262fea091e60304ede07dfd) Quest data fixes: the judges' findings, each read again by hand
- [`01e77d0`](../../../../commit/01e77d040fc267f4f40ff824e43c48f10307fdf8) Quest data fixes from the count readers' notes, every one checked by hand
- [`ac80d62`](../../../../commit/ac80d624dcb33a988460509805bfb6473c082ecc) Kill credit objectives take a hand list of the NPCs to route to
- [`6bc4905`](../../../../commit/6bc49053178711279f307ee9de8bcf8541d78160) Hand fix tables: quest fixes, new objective fix keys, no tool writes the counts table
- [`2bacd41`](../../../../commit/2bacd4149e4738e2333c8d13ca136eeb9f85e737) Guide routes rebuilt for f6e7239
- [`f6e7239`](../../../../commit/f6e72393b2bb9f40748a00273ce7002cc4b07308) Merge work/manual-quest-counts-20261204-003925: objective counts read by hand from every quest's Wowhead page
- [`630d734`](../../../../commit/630d734c456a5e3a614c49213188426d807a362e) Quest database rebuilt from the hand-read counts
- [`9c8a855`](../../../../commit/9c8a855c7473326420d3fc6d56bd2cd0bf8f1b96) Objective counts come from a hand-read table; the Wowhead count parser is gone
- [`c0a4874`](../../../../commit/c0a4874a16d0f475b17c97e223dfd2d665fa062d) Hand-read quest counts: reading tools, instructions and every reading

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 2258.8 h → 2297.3 h in all (+1.71%), faster in 2, slower in 10 of 12.
**Hours to gain 5 levels:** mean -0.61%, median -3.42%; faster in 29, slower in 15, about equal in 0 of 44.
**First-plan score:** mean +2.23%, median +3.88%.
**Planner CPU:** head/base 1.27x (geometric mean). **Worst frame slice:** base 25 ms, head 19 ms (median 13 → 14 ms).
**Walked steps identical:** 0 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 26%, `[string "<python>"]:1230 buildFollowups` 19%, `[string "<python>"]:301 vec` 8%, `[string "<python>"]:62 num3` 7%, `[string "<python>"]:67 find` 6%, `[string "<python>"]:586 objStops` 3%, `[string "<python>"]:2861 ?` 2%, `[string "<python>"]:24 key` 2%, `[string "<python>"]:156 walkYards` 2%, `[string "<python>"]:2538 Play` 2%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 2.59 | 3.68 | +42.0% | -30.6% | 0s → 2s | 12 → 9 ms | changed |
| Orc-8-s15 | 6.08 | 5.18 | -14.8% | +22.1% | 1s → 5s | 11 → 17 ms | changed |
| Orc_D-15-s40 | 8.95 | 8.35 | -6.7% | -5.3% | 6s → 10s | 12 → 15 ms | changed |
| Orc_D-22-s0 | 13.67 | 17.14 | +25.5% | -25.2% | 8s → 11s | 12 → 14 ms | changed |
| Orc_D-30-s15 | 18.86 | 17.98 | -4.7% | -0.3% | 7s → 6s | 12 → 11 ms | changed |
| Orc_D-38-s40 | 18.55 | 18.09 | -2.5% | +21.3% | 16s → 21s | 10 → 14 ms | changed |
| Orc_D-45-s0 | 20.92 | 20.26 | -3.2% | -2.0% | 10s → 19s | 16 → 15 ms | changed |
| Orc_D-52-s15 | 28.49 | 23.33 | -18.1% | +31.0% | 23s → 33s | 11 → 13 ms | changed |
| Undead-1-s0 | 3.09 | 3.63 | +17.5% | +6.9% | 3s → 2s | 12 → 12 ms | changed |
| Undead-8-s40 | 5.80 | 5.00 | -13.8% | +24.1% | 4s → 5s | 11 → 14 ms | changed |
| Undead-15-s0 | 9.14 | 8.76 | -4.1% | +4.5% | 6s → 8s | 12 → 12 ms | changed |
| Undead-22-s15 | 12.54 | 14.15 | +12.8% | -27.4% | 6s → 10s | 23 → 14 ms | changed |
| Undead-30-s40 | 17.51 | 18.35 | +4.8% | -14.1% | 15s → 11s | 15 → 10 ms | changed |
| Undead-38-s0 | 18.95 | 20.45 | +7.9% | +8.1% | 7s → 10s | 12 → 14 ms | changed |
| Undead-45-s15 | 20.49 | 20.52 | +0.2% | -3.4% | 12s → 16s | 25 → 16 ms | changed |
| Undead-52-s40 | 26.21 | 24.73 | -5.6% | -9.2% | 21s → 25s | 12 → 13 ms | changed |
| Tauren-1-s0 | 3.40 | 2.22 | -34.7% | +45.9% | 0s → 0s | 13 → 8 ms | changed |
| Tauren-8-s0 | 5.10 | 5.22 | +2.3% | +5.3% | 4s → 1s | 13 → 10 ms | changed |
| Tauren-15-s15 | 10.28 | 9.86 | -4.1% | +4.1% | 9s → 9s | 12 → 16 ms | changed |
| Tauren-22-s40 | 12.65 | 11.73 | -7.2% | +4.3% | 10s → 9s | 19 → 14 ms | changed |
| Tauren-30-s0 | 20.82 | 23.25 | +11.7% | -29.7% | 10s → 8s | 15 → 11 ms | changed |
| Tauren-38-s15 | 19.41 | 19.20 | -1.1% | +14.6% | 13s → 10s | 12 → 14 ms | changed |
| Tauren-45-s40 | 20.04 | 20.10 | +0.3% | +16.4% | 15s → 22s | 13 → 17 ms | changed |
| Tauren-52-s0 | 29.66 | 27.52 | -7.2% | +20.5% | 13s → 22s | 11 → 13 ms | changed |
| Human-1-s0 | 1.85 | 3.44 | +86.0% | -46.4% | 4s → 3s | 12 → 13 ms | changed |
| Human-8-s15 | 5.18 | 4.72 | -8.9% | +5.9% | 4s → 5s | 12 → 11 ms | changed |
| Human_D-15-s40 | 8.17 | 7.33 | -10.3% | +11.7% | 7s → 10s | 16 → 17 ms | changed |
| Human_D-22-s0 | 12.54 | 10.94 | -12.8% | -1.9% | 8s → 11s | 12 → 15 ms | changed |
| Human_D-30-s15 | 14.28 | 14.54 | +1.9% | -6.7% | 17s → 14s | 17 → 13 ms | changed |
| Human_D-38-s40 | 19.44 | 18.70 | -3.8% | +13.8% | 30s → 20s | 16 → 16 ms | changed |
| Human_D-45-s0 | 23.73 | 21.56 | -9.1% | -7.5% | 19s → 26s | 21 → 14 ms | changed |
| Human_D-52-s15 | 28.35 | 27.63 | -2.5% | +1.8% | 22s → 30s | 21 → 16 ms | changed |
| NightElf-1-s0 | 4.78 | 2.80 | -41.4% | +29.3% | 0s → 3s | 12 → 16 ms | changed |
| NightElf-8-s40 | 5.20 | 5.14 | -1.1% | -0.9% | 3s → 5s | 12 → 12 ms | changed |
| NightElf-15-s0 | 8.56 | 7.90 | -7.7% | -3.6% | 6s → 14s | 11 → 14 ms | changed |
| NightElf-22-s15 | 11.76 | 10.95 | -6.9% | +16.4% | 10s → 10s | 13 → 15 ms | changed |
| NightElf-30-s40 | 14.64 | 15.50 | +5.8% | -13.3% | 14s → 12s | 14 → 13 ms | changed |
| NightElf-38-s0 | 20.14 | 19.40 | -3.7% | +7.1% | 13s → 18s | 13 → 12 ms | changed |
| NightElf-45-s15 | 22.99 | 21.38 | -7.0% | +17.4% | 15s → 23s | 25 → 15 ms | changed |
| NightElf-52-s40 | 26.43 | 27.02 | +2.2% | -8.4% | 18s → 29s | 12 → 14 ms | changed |
| Orc-22-behind | 13.83 | 14.45 | +4.4% | -2.3% | 9s → 7s | 15 → 12 ms | changed |
| Human-30-behind | 15.02 | 15.00 | -0.2% | -15.3% | 9s → 15s | 12 → 13 ms | changed |
| Undead-38-behind | 18.91 | 18.47 | -2.3% | +15.1% | 7s → 12s | 12 → 16 ms | changed |
| NightElf-15-behind | 8.08 | 7.52 | -6.9% | +3.7% | 10s → 9s | 15 → 15 ms | changed |
| J-Orc | 189.08 | 200.24 | +5.9% | -30.6% | 36s → 64s | 11 → 16 ms | changed |
| J-Orc_D | 182.40 | 190.41 | +4.4% | -30.6% | 81s → 81s | 16 → 15 ms | changed |
| J-Undead | 188.12 | 199.18 | +5.9% | +6.9% | 50s → 69s | 14 → 15 ms | changed |
| J-Tauren | 189.97 | 192.74 | +1.5% | +45.9% | 78s → 58s | 22 → 17 ms | changed |
| J-Troll | 189.13 | 197.31 | +4.3% | -30.6% | 55s → 62s | 21 → 19 ms | changed |
| J-SkyborneH | 191.89 | 198.06 | +3.2% | +9.6% | 38s → 42s | 10 → 17 ms | changed |
| J-Human | 180.40 | 181.60 | +0.7% | -46.4% | 55s → 92s | 16 → 16 ms | changed |
| J-Human_D | 187.01 | 193.06 | +3.2% | -46.4% | 96s → 111s | 14 → 18 ms | changed |
| J-NightElf | 206.41 | 179.96 | -12.8% | +29.3% | 70s → 102s | 20 → 15 ms | changed |
| J-Dwarf | 179.60 | 193.02 | +7.5% | +24.7% | 92s → 80s | 24 → 11 ms | changed |
| J-Gnome | 179.12 | 195.11 | +8.9% | +24.7% | 81s → 99s | 17 → 13 ms | changed |
| J-SkyborneA | 195.64 | 176.63 | -9.7% | -4.3% | 52s → 61s | 12 → 14 ms | changed |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** +2.4% the run before → +3.5% now (ours 1889.4 → 1913.8 h, RestedXP 1844.3 → 1848.3 h, 10 races).

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 197.60 | 193.02 | -2.3% | 3.4 / 9.1 | 17.9 / 22.8 | 45.9 / 47.1 | 83.8 / 81.0 | 132.7 / 125.0 | 1076 | 24 | 22 quests not in our data, 4 before our prereqs, 127 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Gnome | 45 | 60 | 197.60 | 195.11 | -1.3% | 3.4 / 9.1 | 17.9 / 23.1 | 45.9 / 46.9 | 83.8 / 78.6 | 132.7 / 121.5 | 1076 | 24 | 22 quests not in our data, 4 before our prereqs, 127 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Human | 44 | 60 | 197.95 | 181.60 | -8.3% | 5.5 / 8.7 | 19.0 / 22.9 | 47.3 / 47.2 | 84.8 / 79.2 | 133.7 / 122.0 | 1084 | 4 | 24 quests not in our data, 4 before our prereqs, 125 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| NightElf | 43 | 60 | 197.95 | 179.96 | -9.1% | 4.5 / 7.5 | 18.1 / 22.7 | 46.0 / 48.0 | 83.4 / 85.6 | 132.7 / 124.1 | 1065 | 82 | 22 quests not in our data, 3 before our prereqs, 121 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Orc | 37 | 60 | 172.50 | 200.24 | +16.1% | 4.4 / 12.4 | 17.8 / 27.2 | 39.1 / 64.4 | 74.7 / 111.3 | 119.4 / 145.6 | 961 | 13 | 11 quests not in our data, 5 before our prereqs, 86 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (182 min) |
| SkyborneA | 43 | 60 | 197.81 | 176.63 | -10.7% | 3.5 / 10.0 | 18.1 / 23.6 | 45.4 / 49.0 | 84.1 / 82.3 | 133.4 / 123.3 | 1088 | 0 | 32 quests not in our data, 4 before our prereqs, 120 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| SkyborneH | 35 | 60 | 170.63 | 198.06 | +16.1% | 4.3 / 11.1 | 17.3 / 26.7 | 38.4 / 61.7 | 73.5 / 98.3 | 118.3 / 134.7 | 964 | 0 | 23 quests not in our data, 4 before our prereqs, 83 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (178 min) |
| Tauren | 34 | 60 | 172.54 | 192.74 | +11.7% | 4.1 / 5.9 | 19.0 / 21.3 | 39.6 / 59.1 | 74.9 / 106.8 | 119.6 / 139.9 | 931 | 3 | 12 quests not in our data, 4 before our prereqs, 85 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (179 min) |
| Troll | 37 | 60 | 172.50 | 197.31 | +14.4% | 4.4 / 11.8 | 17.8 / 29.2 | 39.1 / 63.3 | 74.7 / 100.2 | 119.4 / 137.3 | 961 | 13 | 11 quests not in our data, 5 before our prereqs, 86 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (182 min) |
| Undead | 35 | 60 | 171.25 | 199.18 | +16.3% | 4.5 / 12.6 | 18.1 / 28.4 | 39.3 / 62.5 | 74.1 / 101.2 | 119.0 / 138.7 | 959 | 0 | 11 quests not in our data, 4 before our prereqs, 86 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (177 min) |

**All races, to where RestedXP ends:** RestedXP 1848.3 h, ours (head) 1913.8 h (+3.5%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 1913.8 h (10 races) | 1848.3 h | +3.5% |
