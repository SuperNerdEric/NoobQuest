# Benchmark of main at 124016d (2026-12-06)

Compared with the run before: `2026-12-05_7476636` (base) → this run (head).

**Commits since then that touch code or data:**

- [`3ec8d38`](../../../../commit/3ec8d384f4603ddd10fd6b10f7a1d60238b1a480) Guide routes rebuilt for d3cb99e
- [`15b70d7`](../../../../commit/15b70d7a263f5a852dd538164195b303a7dd5e62) The planner keeps the player's rules: no quest bar against grinding, no loosening
- [`39b37ba`](../../../../commit/39b37ba8a523cb647474bc2b3a5c778fe435a96b) Guide routes rebuilt for 9a91b77
- [`9a91b77`](../../../../commit/9a91b7736e33de39e5c0f7e7c8aea4e2216e2e0b) Merge work/outer-cave-guards-20261205-234918: Uldaman outer cave monsters guard quest spots
- [`6508165`](../../../../commit/650816585a01a71eb70f3b731c32f7a60e956c48) Uldaman's outer cave monsters guard quest spots inside it
- [`f180108`](../../../../commit/f180108282f37ea0cec2d99df30e220bbf3233a4) Guide routes rebuilt for 6fcd0a5
- [`48ff1a3`](../../../../commit/48ff1a3787fa20081a2a88699a9b10acd017a65e) Keep sub-steps of objective-less quests until reached
- [`c88cabd`](../../../../commit/c88cabd1cd734bc2ef00047b8f9bb29ace5ee663) Level check also looks around object givers/turn-ins and hand-written step spots
- [`1dfc83c`](../../../../commit/1dfc83c4b42e68c85849899296ecb4aaa5912022) Guide routes rebuilt for 97fe559
- [`97fe559`](../../../../commit/97fe559c2ea9204ef1e502da440d86fdabd5a7bd) Merge work/planner-fixes-20261205-215110: fresher shortlist, kills at the projected level, gate pickups, fallback passes, exclusive seed check
- [`e7c7dc6`](../../../../commit/e7c7dc6c04256cdfc0024b972bdb95e0b9b911c5) Seed check: an exclusive quest closes a quest only when turned in before its pickup
- [`8027353`](../../../../commit/80273535b7da2781dcac6b5c9d9aa22e9397feb5) Planner: fresher shortlist, kills costed at the projected level, gate pickups after the blocker, fallback passes
- [`a88962a`](../../../../commit/a88962aec14e51c306ff79c11c4dc188a7305de8) Guide routes rebuilt for fb1a4ab
- [`5c1b963`](../../../../commit/5c1b96350309ec82cf464babcf3a69152342e7c3) Rethban Caverns entrance moved to 15.6, 28.3
- [`2dbc7f4`](../../../../commit/2dbc7f45814aefd2cca9109257ace9e27102d61d) Guide routes rebuilt for 329d779
- [`fbf2eee`](../../../../commit/fbf2eeebf3c5b7af308fb28b7978a6cefa119569) Remove "Stay in safe zones until level" and its safe zone margin
- [`19c1d01`](../../../../commit/19c1d0114dcc9c57002e4b0cf319aee72d33727a) Quest monster levels: the lowest dropper unless higher ones attack, guards only at the spot
- [`2af4bed`](../../../../commit/2af4bed9c1d3b1ac44024d90188234f3ba07e7bd) Merge work/ungoro-crystals-pin-20261205-213238: Un'Goro Power Crystals reminder
- [`20fd21b`](../../../../commit/20fd21ba14807d53302a6d7ff727777a67ebd0bb) Un'Goro: pinned reminder to collect Power Crystals until Crystals of Power is done
- [`c222c4e`](../../../../commit/c222c4ea3a5e6818a768bc799d70cd5ffa44b4a0) Guide routes rebuilt for 127f8b1
- [`b4948c6`](../../../../commit/b4948c61789d4f5db278c73ed5388c0d889a8835) Auction House buys go to your faction's auction houses, not the quest giver
- [`4426f4c`](../../../../commit/4426f4ce5d97f2cb7fd3cda0792d1a06145db9a8) Guide routes rebuilt for 627e4d9
- [`376472c`](../../../../commit/376472c513b651462126e4267c40fc6de975e646) Plan: a pass that empties the route falls through to the next rung again
- [`eeac99a`](../../../../commit/eeac99a1df25264787a36981d19d9a7a91835de7) Guide routes rebuilt for 9dcc71b
- [`f8dd8e1`](../../../../commit/f8dd8e15be644226ec5fdfaabbd8dc4e9848b4db) Review steps: give the zone where it isn't the quest giver's
- [`844e788`](../../../../commit/844e7884af32cf50f33de833e5450093715825f4) Guide routes rebuilt for 1aca2c1
- [`1aca2c1`](../../../../commit/1aca2c19abdfd7acc0b51eee29d06ab630c92329) Merge work/zone2-planner-20261205-140156: zone-first planner second try (zone2, off)
- [`06b6435`](../../../../commit/06b6435b3cad94da84ab0286ab30c4728873029d) Zone-first second try (R.X.zone2, off): border quests, stickiness, refined visits, minimum stay
- [`4371b37`](../../../../commit/4371b373056d03f2d8020bbebd6522885b743f80) Abandon log quests only where a pickup needs the slot, after the full plan

## Router benchmark

56 states, each played 5 levels. Hours: closed-loop time to gain the levels (lower is better). Score: the first plan's XP 6 h ahead by the frozen yardstick (higher is better). Rows: whether every walked step is identical (exact speedups must say "same").

**Whole 1-60 journeys:** 2424.2 h → 2381.1 h in all (-1.78%), faster in 7, slower in 5 of 12.
**Hours to gain 5 levels:** mean -0.47%, median +0.00%; faster in 22, slower in 22, about equal in 0 of 44.
**First-plan score:** mean +13.95%, median +0.03%.
**Planner CPU:** head/base 2.78x (geometric mean). **Worst frame slice:** base 20 ms, head 20 ms (median 13 → 16 ms).
**Walked steps identical:** 0 of 44.

**Code running in slices over 15 ms (head, share of samples):** `[string "<python>"]:47 initWalks` 40%, `[string "<python>"]:1228 buildFollowups` 27%, `[string "<python>"]:182 Usable` 3%, `[string "<python>"]:210 Window` 3%, `[string "<python>"]:260 gateOf` 3%, `[string "<python>"]:301 vec` 2%, `[string "<python>"]:62 num3` 2%, `[string "<python>"]:67 find` 2%, `[string "<python>"]:64 DungeonOf` 1%, `[string "<python>"]:1253 prereqsPlanned` 1%

<details><summary>Per state</summary>

| state | hours base | hours head | Δ hours | Δ score | plan cpu base → head | worst slice base → head | rows |
|---|---|---|---|---|---|---|---|
| Orc-1-s0 | 3.52 | 2.98 | -15.4% | +127.2% | 2s → 9s | 11 → 16 ms | changed |
| Orc-8-s15 | 6.26 | 6.06 | -3.1% | -16.8% | 5s → 18s | 17 → 16 ms | changed |
| Orc_D-15-s40 | 9.59 | 8.59 | -10.4% | +2.8% | 7s → 12s | 14 → 12 ms | changed |
| Orc_D-22-s0 | 21.88 | 14.22 | -35.0% | -7.3% | 1s → 5s | 12 → 16 ms | changed |
| Orc_D-30-s15 | 21.73 | 21.42 | -1.4% | -47.2% | 7s → 12s | 17 → 15 ms | changed |
| Orc_D-38-s40 | 19.33 | 21.29 | +10.1% | -9.8% | 18s → 62s | 17 → 16 ms | changed |
| Orc_D-45-s0 | 23.36 | 24.23 | +3.7% | +0.2% | 8s → 10s | 13 → 13 ms | changed |
| Orc_D-52-s15 | 34.93 | 37.48 | +7.3% | +26.4% | 12s → 36s | 12 → 14 ms | changed |
| Undead-1-s0 | 3.75 | 2.94 | -21.5% | +162.6% | 2s → 10s | 11 → 16 ms | changed |
| Undead-8-s40 | 6.21 | 5.81 | -6.4% | +20.8% | 1s → 18s | 16 → 18 ms | changed |
| Undead-15-s0 | 10.07 | 10.84 | +7.7% | +19.5% | 4s → 7s | 13 → 12 ms | changed |
| Undead-22-s15 | 19.57 | 17.96 | -8.3% | +1.4% | 2s → 5s | 12 → 16 ms | changed |
| Undead-30-s40 | 18.64 | 26.72 | +43.3% | -37.4% | 9s → 16s | 20 → 14 ms | changed |
| Undead-38-s0 | 20.30 | 20.60 | +1.5% | +23.5% | 12s → 27s | 14 → 16 ms | changed |
| Undead-45-s15 | 21.25 | 24.88 | +17.1% | +2.5% | 11s → 15s | 13 → 12 ms | changed |
| Undead-52-s40 | 28.12 | 31.50 | +12.0% | -17.9% | 20s → 45s | 14 → 17 ms | changed |
| Tauren-1-s0 | 2.22 | 2.54 | +14.6% | +8.8% | 0s → 9s | 13 → 16 ms | changed |
| Tauren-8-s0 | 6.46 | 5.41 | -16.2% | +21.2% | 5s → 11s | 15 → 15 ms | changed |
| Tauren-15-s15 | 10.58 | 9.30 | -12.2% | +27.5% | 5s → 9s | 13 → 12 ms | changed |
| Tauren-22-s40 | 21.89 | 17.48 | -20.1% | -8.1% | 4s → 6s | 12 → 16 ms | changed |
| Tauren-30-s0 | 20.30 | 19.87 | -2.1% | -28.8% | 3s → 8s | 10 → 15 ms | changed |
| Tauren-38-s15 | 20.22 | 19.09 | -5.6% | +9.9% | 13s → 30s | 15 → 15 ms | changed |
| Tauren-45-s40 | 20.62 | 23.03 | +11.7% | +3.1% | 15s → 26s | 15 → 11 ms | changed |
| Tauren-52-s0 | 38.86 | 30.18 | -22.3% | -14.0% | 3s → 6s | 12 → 16 ms | changed |
| Human-1-s0 | 3.42 | 2.45 | -28.3% | +161.0% | 2s → 10s | 9 → 17 ms | changed |
| Human-8-s15 | 4.51 | 4.88 | +8.2% | -4.1% | 5s → 24s | 11 → 16 ms | changed |
| Human_D-15-s40 | 8.58 | 8.92 | +3.9% | -5.8% | 12s → 55s | 10 → 14 ms | changed |
| Human_D-22-s0 | 13.94 | 13.27 | -4.8% | -9.4% | 9s → 35s | 13 → 16 ms | changed |
| Human_D-30-s15 | 16.33 | 19.62 | +20.2% | -22.5% | 11s → 49s | 17 → 17 ms | changed |
| Human_D-38-s40 | 19.83 | 20.89 | +5.4% | -6.9% | 30s → 103s | 12 → 16 ms | changed |
| Human_D-45-s0 | 35.23 | 34.83 | -1.1% | -0.3% | 10s → 35s | 11 → 14 ms | changed |
| Human_D-52-s15 | 42.31 | 35.71 | -15.6% | +44.7% | 8s → 47s | 11 → 16 ms | changed |
| NightElf-1-s0 | 2.80 | 1.88 | -33.0% | +227.1% | 2s → 10s | 10 → 11 ms | changed |
| NightElf-8-s40 | 5.74 | 4.89 | -14.8% | +11.9% | 5s → 23s | 10 → 16 ms | changed |
| NightElf-15-s0 | 8.31 | 9.34 | +12.4% | -2.2% | 10s → 16s | 13 → 13 ms | changed |
| NightElf-22-s15 | 12.72 | 17.11 | +34.5% | -3.6% | 8s → 23s | 13 → 16 ms | changed |
| NightElf-30-s40 | 15.63 | 18.56 | +18.7% | -18.1% | 10s → 27s | 9 → 15 ms | changed |
| NightElf-38-s0 | 20.06 | 20.29 | +1.1% | +7.1% | 12s → 21s | 14 → 12 ms | changed |
| NightElf-45-s15 | 36.17 | 34.76 | -3.9% | -10.1% | 12s → 25s | 16 → 13 ms | changed |
| NightElf-52-s40 | 30.44 | 31.82 | +4.5% | +1.3% | 22s → 51s | 12 → 20 ms | changed |
| Orc-22-behind | 18.51 | 15.38 | -16.9% | +10.2% | 2s → 3s | 11 → 15 ms | changed |
| Human-30-behind | 16.05 | 19.83 | +23.5% | -32.2% | 15s → 22s | 12 → 17 ms | changed |
| Undead-38-behind | 20.64 | 21.58 | +4.5% | -4.4% | 10s → 21s | 13 → 16 ms | changed |
| NightElf-15-behind | 7.97 | 8.90 | +11.7% | -0.1% | 7s → 32s | 11 → 16 ms | changed |
| J-Orc | 204.16 | 187.49 | -8.2% | +127.2% | 32s → 49s | 19 → 12 ms | changed |
| J-Orc_D | 195.91 | 200.08 | +2.1% | +124.6% | 37s → 191s | 10 → 12 ms | changed |
| J-Undead | 207.39 | 189.99 | -8.4% | +162.6% | 24s → 52s | 19 → 12 ms | changed |
| J-Tauren | 195.45 | 189.79 | -2.9% | +8.8% | 30s → 77s | 10 → 12 ms | changed |
| J-Troll | 202.42 | 186.21 | -8.0% | +135.7% | 33s → 67s | 19 → 13 ms | changed |
| J-SkyborneH | 200.32 | 191.87 | -4.2% | +133.8% | 28s → 71s | 13 → 11 ms | changed |
| J-Human | 199.17 | 202.87 | +1.9% | +161.0% | 60s → 76s | 18 → 16 ms | changed |
| J-Human_D | 203.45 | 197.85 | -2.8% | +161.0% | 58s → 324s | 14 → 14 ms | changed |
| J-NightElf | 200.32 | 203.63 | +1.7% | +227.1% | 43s → 75s | 12 → 18 ms | changed |
| J-Dwarf | 204.50 | 208.16 | +1.8% | +173.3% | 49s → 106s | 14 → 13 ms | changed |
| J-Gnome | 204.47 | 218.44 | +6.8% | +173.3% | 61s → 124s | 13 → 18 ms | changed |
| J-SkyborneA | 206.69 | 204.72 | -1.0% | +210.2% | 50s → 117s | 11 → 18 ms | changed |

</details>


## Against the RestedXP guides

**Gap to RestedXP:** +9.5% the run before → +7.3% now (ours 2024.9 → 1983.2 h, RestedXP 1848.9 → 1848.0 h, 10 races).

Each race's RestedXP Forever speedrun guides (non-dungeon, Warrior; the whole 1-60 route, free and paid guides, `data/rxp_routes_full.json.enc`, from `tools/rxp_extract.py`) followed step by step from level 1 in the same simulated world as our journeys (same travel, kill, quest-XP and grind model; steps skipped by level and quest checks as RestedXP does), against our journey (`head`, no dungeons) to the same level. Lower is better; Δ is ours against RestedXP. Checkpoints: hours to reach that level, RestedXP / ours.

| race | RXP guides | RXP ends at | RXP hours | ours | Δ | to 10 | to 20 | to 30 | to 40 | to 50 | RXP quests | RXP grind min | RXP route fidelity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dwarf | 45 | 60 | 198.53 | 208.16 | +4.8% | 3.4 / 5.2 | 17.7 / 20.0 | 46.0 / 56.0 | 84.5 / 99.7 | 134.2 / 147.2 | 1076 | 24 | 22 quests not in our data, 4 before our prereqs, 120 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Gnome | 45 | 60 | 198.53 | 218.44 | +10.0% | 3.4 / 5.0 | 17.7 / 19.4 | 46.0 / 58.4 | 84.5 / 91.5 | 134.2 / 157.6 | 1076 | 24 | 22 quests not in our data, 4 before our prereqs, 120 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Human | 44 | 60 | 198.95 | 202.87 | +2.0% | 5.5 / 5.6 | 19.0 / 20.1 | 47.4 / 56.8 | 85.6 / 92.6 | 135.4 / 141.3 | 1084 | 4 | 24 quests not in our data, 4 before our prereqs, 118 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| NightElf | 43 | 60 | 198.52 | 203.63 | +2.6% | 4.4 / 5.2 | 17.8 / 19.6 | 46.0 / 56.7 | 84.1 / 87.1 | 133.9 / 140.6 | 1065 | 82 | 22 quests not in our data, 3 before our prereqs, 113 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| Orc | 37 | 60 | 171.46 | 187.49 | +9.3% | 4.4 / 6.7 | 17.6 / 21.8 | 38.7 / 53.7 | 74.6 / 85.6 | 119.2 / 128.9 | 961 | 13 | 11 quests not in our data, 5 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (182 min) |
| SkyborneA | 43 | 60 | 198.79 | 204.72 | +3.0% | 3.5 / 7.0 | 18.0 / 21.4 | 45.5 / 59.6 | 84.9 / 91.9 | 135.0 / 143.0 | 1088 | 0 | 32 quests not in our data, 4 before our prereqs, 113 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 9128 (262 min) |
| SkyborneH | 35 | 60 | 169.80 | 191.87 | +13.0% | 4.2 / 7.7 | 17.1 / 23.4 | 38.0 / 55.2 | 73.4 / 86.6 | 117.9 / 131.7 | 964 | 0 | 23 quests not in our data, 4 before our prereqs, 74 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (178 min) |
| Tauren | 34 | 60 | 171.63 | 189.79 | +10.6% | 4.1 / 6.1 | 18.8 / 22.3 | 39.3 / 51.3 | 74.8 / 84.1 | 119.4 / 127.8 | 931 | 3 | 12 quests not in our data, 4 before our prereqs, 76 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (179 min) |
| Troll | 37 | 60 | 171.46 | 186.21 | +8.6% | 4.4 / 6.7 | 17.6 / 22.4 | 38.7 / 52.5 | 74.6 / 84.9 | 119.2 / 127.9 | 961 | 13 | 11 quests not in our data, 5 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (182 min) |
| Undead | 35 | 60 | 170.28 | 189.99 | +11.6% | 4.5 / 7.2 | 17.8 / 22.2 | 38.7 / 51.6 | 73.8 / 83.1 | 118.5 / 126.9 | 959 | 0 | 11 quests not in our data, 4 before our prereqs, 77 objectives done at the turn-in, 0 min ground for a quest's level; slowest quest 1712 (177 min) |

**All races, to where RestedXP ends:** RestedXP 1848.0 h, ours (head) 1983.2 h (+7.3%).

| variant | hours to RestedXP's end levels | RestedXP | against RestedXP |
|---|---|---|---|
| head | 1983.2 h (10 races) | 1848.0 h | +7.3% |
