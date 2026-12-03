# Review progress

Batches: scratch/review/batches.json (190 batches, 4375 routed quests; rebuild with `python tools/wowhead_review_packets.py --budget 180000`).
A batch is done when notes/wowhead_review/r###.txt exists and ends with `# DONE`.

Remaining after the review: merge (tools/merge_quest_steps.py), router escort/via/hint support, XP from wowhead/xp.json,
build + tests, XP change report.
