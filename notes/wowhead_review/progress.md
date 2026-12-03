# Review progress

Batches: scratch/review/batches.json (190 batches, 4375 routed quests; rebuild with `python tools/wowhead_review_packets.py --budget 180000`).
A batch is done when notes/wowhead_review/r###.txt exists and ends with `# DONE`.

Status 2026-12-03: all 190 batches done (r000-r189), 1287 quest blocks, merged into data/quest_notes.json with no errors.
Lines written: S 479, V 275, H 337, T 290, A 163, U 183, E 105 (95 escorts, 10 `E no`), R 72, P 2, D 1.
Done afterwards: router escort chaining + accept/turn-in waypoints + objective hints, XP from wowhead/xp.json
(report: xp_changes.md), kill objectives without a count default to 1 for named/rare/few-spawn NPCs (build_questdb),
QA pass over over-long texts and `rep=` for client-worded steps.
Not reviewed: quests the router never routes (events, professions, PvP, class-only chains outside the route).
