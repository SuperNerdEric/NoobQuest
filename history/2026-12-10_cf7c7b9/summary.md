# Benchmark of main at cf7c7b9 (2026-12-10)

Compared with the run before: `2026-12-08_764d624` (base) → this run (head).

**Commits since then that touch code or data:**

- [`2faff08`](../../../../commit/2faff085ee706b84b3e404ecadb04c80f599eb0a) Arrow icons for Among the Faithful and Arch Absolution; icon edits start no route rebuild
- [`e56440f`](../../../../commit/e56440f653d9b46a4704a749134514923037c854) Guide routes rebuilt for b83c6cf
- [`f2f843a`](../../../../commit/f2f843a8ab55f3bc6649a9d5398a8fdb4403bba1) Zone routes rebuilt for b83c6cf
- [`094a034`](../../../../commit/094a034d5cc34fc9fae5de1af58a34560aef2fb4) Only Blizzard makes a quest elite, in every mode
- [`cf95b68`](../../../../commit/cf95b682806d155733bbcd944605db9c1c6b2764) Elite quests: Blizzard's tag, read by hand from every quest page
- [`c8305e7`](../../../../commit/c8305e7141c8cc8f7ec01033bb69f4ed479d7fea) Merge work/zone-by-zone-no-grind-20261209-121352: Zone by zone levels on quests alone, never grinding
- [`540868a`](../../../../commit/540868a21bf1af253468f7bf222f82a9377dae30) Zone by zone never grinds: quests of a wider tier instead
- [`dd8c565`](../../../../commit/dd8c5657310d924997233601a63848c50ed229d5) Rebuild questdb
- [`3a09ade`](../../../../commit/3a09ade25732013d1988e1846a21c32037c99b70) Hand fixes: talk-to objectives and Linen Cloth from chests
- [`0f3ad0c`](../../../../commit/0f3ad0c7ec9eae6543aea792f6887f15b3a6f338) Questdb: shops, enemy capitals, summoned incubus and Menethil's dancers no longer raise quest levels
- [`d5296ba`](../../../../commit/d5296ba39572b9b2c542c6c340f62f6fb9b13675) Merge work/quest-use-item-icons-20261209-115719: step lines show the item to use as a Questie-style icon; every quest hand-checked for its item
- [`712e3b7`](../../../../commit/712e3b702dc9dec19a6f51d9bb387616f50827ba) Step item button: UI fields instead of new file locals (UI.lua is at Lua's 200-locals limit)
- [`65d90bc`](../../../../commit/65d90bca0684168f9fd967a9e7142697ea89e8c1) Hand review: every quest step done with an item carries that item
- [`c9e6195`](../../../../commit/c9e6195887f051370df49df6f67a75917e7236d4) Merge work/forever-mounts-townsfolk-20261209-114246: stable mounts and tavern patrons no longer count as monsters
- [`950e5a6`](../../../../commit/950e5a65fcaba8ffe617927e415a4532cc0cc5bf) Questdb: stable mounts on show and tavern patrons are not hostile
- [`1897211`](../../../../commit/1897211500176b75ea6c646a9fecff2c0e4eb6d8) Zone routes rebuilt for 1b96b47
- [`7c2ba38`](../../../../commit/7c2ba3809e65bb06448b64832a902c33b24f3a71) Step lines show the item they use as an icon button, like Questie
- [`e0d0b66`](../../../../commit/e0d0b66853b103c2ff7715870a2193eb0fa7f07c) Tests pass again: settings count line and missing arrow icons
- [`cfc4b31`](../../../../commit/cfc4b31992fff09733bbb2713bac9d93b80f69b7) Questdb: summoning-circle NPCs stay hostile
- [`05a4bfb`](../../../../commit/05a4bfb2f5501a4f889e5a18f704e7a47bee13e9) Zone by zone: the zone route that reaches 60 soonest, not the fewest zones
- [`95eeb83`](../../../../commit/95eeb8388755549ac7eddb4fed645217c64241d0) Plan quests started by an item monsters drop
- [`0be9dd7`](../../../../commit/0be9dd7598c34fc8563191b54af6ae569a7c6459) Questdb: factionless NPCs spawning in both sides' capitals are not hostile
- [`27e6e95`](../../../../commit/27e6e9508b24651dee27d47719538f8d20b070c6) Settings: Questing mode description wraps clear of its dropdown
- [`78b7777`](../../../../commit/78b77773dd363d6187f7af4b891fc869f144ed59) Guide routes rebuilt for accc0cd
- [`c507092`](../../../../commit/c50709238cd28f72a73461abfa82745d84e22504) Settings: Questing mode is a dropdown; each mode's sub-options show only under it
- [`21d21c0`](../../../../commit/21d21c0ab9b33196752c5c6bc2953385604529f0) Zone routes rebuilt for accc0cd
- [`ef554fb`](../../../../commit/ef554fb30e2d708f8816fb2fb9e26e5fe313d7a5) Zone by zone: each race's 1-60 route through the fewest zone visits; the zone picker is now Specific zone
- [`1ef0c7b`](../../../../commit/1ef0c7bb6fbe8962fbc4e42a36a700b3ad6c0dab) Guide routes rebuilt for 04768be
- [`344479d`](../../../../commit/344479d1dca7c857bf3976a59a68e044dfdfc537) Zone by zone: only quests the game gives at our level (or in the log)
- [`f23004e`](../../../../commit/f23004e04fe797b6f01cfafde1d55604fa65f29c) Zone picker as a table: Zone, Levels, and quests, XP, XP/h within the settings and for all quests
- [`a814bcd`](../../../../commit/a814bcd186a128239a7918d1c37c631ecd5a7739) Zone and dungeon pickers colour each name by its level range against ours, like quest colours
- [`6fd8f0b`](../../../../commit/6fd8f0b3f3377156e7625668630931fa0913e37d) Guide routes rebuilt for 209120f
- [`9d12b1e`](../../../../commit/9d12b1ef32605d2410d541d2581dd155d4612d78) Zone by zone: the player picks one zone; its quests within the settings first, quickest order, then the rest
- [`2431d10`](../../../../commit/2431d10815bc3fff682e6e2680ff68a08a594892) Guide routes rebuilt for fdc7791
- [`2114c2f`](../../../../commit/2114c2fe939cf571b069727fb3c285e9738ccf0c) Zone by zone picks zones by a blend of XP per hour and total XP
- [`8a6d541`](../../../../commit/8a6d5410e57892537e754161ba6bfa00e568642d) Zone by zone finishes the zone: every quest the player's rules allow, no leaving early
- [`a69cc61`](../../../../commit/a69cc617354d523806a939dd1cb72611b832635d) Bench: weak-quest bar switch R.X.minVs; variants bestBar50 and modeNear0 split Shortest near me's gain

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 2088.7 h → 1736.5 h in all (-16.86%), faster in 12, slower in 0 of 12.
**Hours to gain 5 levels:** mean -12.08%, median -11.63%; faster in 38, slower in 6, about equal in 0 of 44.
**First-plan score:** mean +11.15%, median +6.69%.
**Planner CPU:** head/base 1.58x (geometric mean). **Worst frame slice:** base 27 ms, head 31 ms (median 14 → 15 ms).
**Walked steps identical:** 0 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 16%, `[string "<python>"]:1632 buildFollowups` 10%, `[string "<python>"]:301 vec` 8%, `[string "<python>"]:2384 scan` 7%, `[string "<python>"]:695 objStops` 5%, `[string "<python>"]:62 num3` 5%, `[string "<python>"]:67 find` 4%, `[string "<python>"]:3539 warmSeed` 4%, `[string "<python>"]:3232 Play` 4%, `[string "<python>"]:1186 questStops` 3%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 2.57 | 2.64 | +2.5% | +37.8% | 10s → 8s | 14 → 13 ms | changed |
| Orc-8-s15 | 5.49 | 4.61 | -16.0% | +25.2% | 13s → 15s | 11 → 10 ms | changed |
| Orc_D-15-s40 | 8.53 | 6.55 | -23.2% | +52.1% | 23s → 47s | 15 → 18 ms | changed |
| Orc_D-22-s0 | 13.67 | 11.69 | -14.5% | -2.7% | 4s → 46s | 15 → 13 ms | changed |
| Orc_D-30-s15 | 15.75 | 13.53 | -14.1% | +19.8% | 15s → 39s | 17 → 14 ms | changed |
| Orc_D-38-s40 | 15.48 | 14.66 | -5.3% | +5.4% | 60s → 43s | 10 → 13 ms | changed |
| Orc_D-45-s0 | 24.41 | 18.52 | -24.1% | +22.8% | 30s → 80s | 12 → 17 ms | changed |
| Orc_D-52-s15 | 30.57 | 22.83 | -25.3% | +6.3% | 32s → 59s | 12 → 11 ms | changed |
| Undead-1-s0 | 2.65 | 2.59 | -2.6% | +42.3% | 11s → 9s | 14 → 13 ms | changed |
| Undead-8-s40 | 4.98 | 4.25 | -14.5% | +31.3% | 13s → 14s | 11 → 10 ms | changed |
| Undead-15-s0 | 8.05 | 7.84 | -2.7% | +6.0% | 7s → 25s | 12 → 22 ms | changed |
| Undead-22-s15 | 14.59 | 13.15 | -9.8% | -15.3% | 3s → 15s | 12 → 11 ms | changed |
| Undead-30-s40 | 20.26 | 15.65 | -22.7% | +22.4% | 14s → 31s | 16 → 13 ms | changed |
| Undead-38-s0 | 16.59 | 15.18 | -8.5% | +3.6% | 23s → 22s | 14 → 10 ms | changed |
| Undead-45-s15 | 20.70 | 18.99 | -8.2% | +7.3% | 14s → 34s | 12 → 16 ms | changed |
| Undead-52-s40 | 24.72 | 20.21 | -18.2% | -14.6% | 24s → 37s | 12 → 18 ms | changed |
| Tauren-1-s0 | 2.40 | 2.45 | +2.0% | +42.6% | 11s → 9s | 13 → 15 ms | changed |
| Tauren-8-s0 | 5.22 | 5.14 | -1.5% | +4.2% | 13s → 7s | 12 → 10 ms | changed |
| Tauren-15-s15 | 7.85 | 7.42 | -5.5% | +9.7% | 6s → 27s | 14 → 16 ms | changed |
| Tauren-22-s40 | 13.49 | 11.90 | -11.8% | +35.3% | 6s → 21s | 13 → 12 ms | changed |
| Tauren-30-s0 | 18.86 | 19.67 | +4.3% | -35.9% | 14s → 11s | 17 → 14 ms | changed |
| Tauren-38-s15 | 16.11 | 14.21 | -11.8% | +1.5% | 27s → 24s | 11 → 16 ms | changed |
| Tauren-45-s40 | 19.97 | 17.64 | -11.7% | -5.0% | 31s → 50s | 14 → 28 ms | changed |
| Tauren-52-s0 | 28.94 | 22.07 | -23.7% | +18.8% | 6s → 23s | 12 → 13 ms | changed |
| Human-1-s0 | 1.84 | 1.67 | -8.9% | +1.3% | 11s → 8s | 14 → 12 ms | changed |
| Human-8-s15 | 4.37 | 4.28 | -2.1% | -1.0% | 16s → 15s | 15 → 17 ms | changed |
| Human_D-15-s40 | 7.79 | 7.64 | -1.9% | +9.2% | 65s → 47s | 21 → 15 ms | changed |
| Human_D-22-s0 | 11.10 | 9.25 | -16.7% | +7.4% | 32s → 37s | 17 → 15 ms | changed |
| Human_D-30-s15 | 14.93 | 13.20 | -11.6% | +16.5% | 63s → 70s | 15 → 14 ms | changed |
| Human_D-38-s40 | 15.41 | 15.44 | +0.2% | -0.2% | 52s → 54s | 11 → 13 ms | changed |
| Human_D-45-s0 | 26.47 | 19.51 | -26.3% | +15.8% | 28s → 111s | 12 → 17 ms | changed |
| Human_D-52-s15 | 31.50 | 23.19 | -26.4% | +1.5% | 28s → 96s | 11 → 15 ms | changed |
| NightElf-1-s0 | 1.71 | 1.72 | +0.2% | +5.9% | 12s → 9s | 14 → 15 ms | changed |
| NightElf-8-s40 | 4.52 | 4.09 | -9.4% | +6.7% | 16s → 16s | 11 → 11 ms | changed |
| NightElf-15-s0 | 8.63 | 7.67 | -11.1% | -4.6% | 33s → 28s | 11 → 14 ms | changed |
| NightElf-22-s15 | 12.83 | 10.03 | -21.8% | +43.7% | 12s → 26s | 19 → 15 ms | changed |
| NightElf-30-s40 | 15.54 | 12.81 | -17.6% | +53.9% | 39s → 47s | 15 → 13 ms | changed |
| NightElf-38-s0 | 16.80 | 16.19 | -3.7% | -14.2% | 21s → 26s | 12 → 17 ms | changed |
| NightElf-45-s15 | 29.15 | 20.80 | -28.6% | +7.0% | 13s → 44s | 10 → 13 ms | changed |
| NightElf-52-s40 | 30.69 | 21.02 | -31.5% | -6.3% | 27s → 40s | 20 → 19 ms | changed |
| Orc-22-behind | 14.29 | 11.04 | -22.8% | -10.6% | 5s → 17s | 17 → 14 ms | changed |
| Human-30-behind | 16.33 | 12.56 | -23.1% | +28.1% | 21s → 23s | 9 → 11 ms | changed |
| Undead-38-behind | 16.29 | 15.62 | -4.1% | +6.7% | 32s → 41s | 13 → 16 ms | changed |
| NightElf-15-behind | 7.83 | 8.04 | +2.7% | +3.0% | 30s → 18s | 11 → 11 ms | changed |
| J-Orc | 171.93 | 153.44 | -10.8% | +37.8% | 103s → 134s | 16 → 15 ms | changed |
| J-Orc_D | 168.13 | 148.52 | -11.7% | +37.9% | 307s → 388s | 15 → 16 ms | changed |
| J-Undead | 171.88 | 146.52 | -14.8% | +42.3% | 78s → 123s | 13 → 24 ms | changed |
| J-Tauren | 170.31 | 148.81 | -12.6% | +42.6% | 73s → 197s | 16 → 19 ms | changed |
| J-Troll | 176.33 | 142.45 | -19.2% | +37.8% | 89s → 182s | 17 → 27 ms | changed |
| J-SkyborneH | 174.36 | 145.29 | -16.7% | +49.2% | 96s → 147s | 22 → 30 ms | changed |
| J-Human | 177.28 | 142.78 | -19.5% | +1.3% | 133s → 187s | 18 → 13 ms | changed |
| J-Human_D | 168.14 | 139.89 | -16.8% | +5.5% | 401s → 457s | 15 → 21 ms | changed |
| J-NightElf | 174.16 | 132.69 | -23.8% | +5.9% | 110s → 180s | 14 → 25 ms | changed |
| J-Dwarf | 179.03 | 145.15 | -18.9% | +7.1% | 90s → 258s | 14 → 31 ms | changed |
| J-Gnome | 178.46 | 147.90 | -17.1% | +7.1% | 127s → 300s | 15 → 24 ms | changed |
| J-SkyborneA | 178.70 | 143.04 | -20.0% | +14.2% | 143s → 194s | 27 → 30 ms | changed |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** +3.0% the run before → -14.4% now (ours 1752.4 → 1448.1 h, RestedXP 1700.9 → 1692.3 h, 10 races).

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 179.56 | 145.15 | -19.2% | 3.1 / 4.5 | 16.0 / 16.2 | 38.0 / 36.7 | 76.0 / 58.9 | 123.8 / 95.4 | 1079 | 8 | 17 quests not in our data, 4 before our prereqs, 119 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Gnome | 45 | 60 | 179.56 | 147.90 | -17.6% | 3.1 / 4.5 | 16.0 / 16.2 | 38.0 / 36.1 | 76.0 / 65.6 | 123.8 / 100.0 | 1079 | 8 | 17 quests not in our data, 4 before our prereqs, 119 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| Human | 44 | 60 | 178.21 | 142.78 | -19.9% | 3.4 / 4.8 | 15.5 / 16.1 | 37.9 / 36.4 | 75.7 / 59.5 | 123.2 / 94.8 | 1086 | 0 | 19 quests not in our data, 4 before our prereqs, 117 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| NightElf | 43 | 60 | 179.03 | 132.69 | -25.9% | 3.6 / 4.3 | 15.4 / 15.7 | 37.7 / 37.0 | 75.5 / 53.2 | 123.2 / 86.5 | 1068 | 54 | 17 quests not in our data, 3 before our prereqs, 112 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (174 min) |
| Orc | 37 | 60 | 159.53 | 153.44 | -3.8% | 3.5 / 5.7 | 15.0 / 17.3 | 35.9 / 42.1 | 70.5 / 76.2 | 112.3 / 109.3 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| SkyborneA | 43 | 60 | 179.30 | 143.04 | -20.2% | 2.6 / 5.0 | 15.2 / 17.1 | 37.3 / 37.7 | 76.1 / 59.3 | 124.2 / 96.0 | 1091 | 0 | 27 quests not in our data, 4 before our prereqs, 112 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (176 min) |
| SkyborneH | 35 | 60 | 158.25 | 145.29 | -8.2% | 2.6 / 5.7 | 14.5 / 17.2 | 35.4 / 42.3 | 69.7 / 70.7 | 111.5 / 103.5 | 953 | 0 | 19 quests not in our data, 3 before our prereqs, 74 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (180 min) |
| Tauren | 34 | 60 | 160.38 | 148.81 | -7.2% | 3.8 / 5.7 | 17.2 / 17.5 | 37.5 / 43.4 | 71.6 / 73.1 | 112.9 / 106.3 | 917 | 0 | 9 quests not in our data, 3 before our prereqs, 76 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (181 min) |
| Troll | 37 | 60 | 159.53 | 142.45 | -10.7% | 3.5 / 5.5 | 15.0 / 17.3 | 35.9 / 42.4 | 70.5 / 68.9 | 112.3 / 102.6 | 949 | 14 | 8 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (184 min) |
| Undead | 35 | 60 | 158.94 | 146.52 | -7.8% | 3.6 / 5.8 | 15.3 / 16.7 | 35.9 / 43.3 | 70.0 / 71.0 | 111.9 / 103.6 | 946 | 0 | 8 quests not in our data, 3 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (179 min) |

**All races, to where RestedXP ends:** RestedXP 1692.3 h, ours (head) 1448.1 h (-14.4%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 1448.1 h (10 races) | 1692.3 h | -14.4% |
