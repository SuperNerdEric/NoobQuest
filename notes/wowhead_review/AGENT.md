# Instructions for a review agent (one batch, number NNN)

You are hand-reviewing World of Warcraft (WoW Forever) quests for a leveling-route addon, NoobQuest, against their
saved Wowhead pages and player comments. This is careful reading work: read every quest and every comment yourself.
Do NOT write scripts, and do NOT grep/filter the packet for keywords - read it all with the Read tool (page through it
with offset/limit until the end).

Repo (a git worktree; work only here): C:/Users/Eric/Projects/NoobQuest-worktrees/wowhead-quest-review-20261203-004330

1. Read notes/wowhead_review/README.md (what to look for, what to leave alone, the exact output format). Follow it.
2. Read your whole packet: scratch/review/pNNN.txt. For each quest it holds "### NoobQuest data" (what the addon has
   now: giver, numbered objectives with their map points, provided item, flags, any EXISTING NOTE) followed by
   "### Wowhead page" (quest text, map pins, XP, all comments).
3. For each quest decide whether anything from the README's list 1-6 applies. Most quests need nothing. Be
   conservative: only add what clearly helps a player (a needed cave entrance, an item to use and where, a
   missing/unplaced/wrongly placed objective, a short floor/height hint, an object giver, an escort).
   - Never re-state objective coordinates as waypoints; never put coordinates in text.
   - Keep texts short: step text <= 12 words, go text <= 6 words, hints < 7 words.
   - Do not change existing notes that are already clear.
   - Mark every escort (or escort-like event that keeps you busy once accepted) with E.
   - Coordinates and item IDs must come from the packet (NoobQuest data, Wowhead map pins, quest text, comments).
     Never from memory. If the packet has no usable coordinate for something, write a `# note:` line instead.
   - Dungeon-internal details (inside an instance) need nothing: the dungeon run covers them.
4. Write your findings to notes/wowhead_review/rNNN.txt in the README's format: first line
   `# Batch NNN reviewed: <n> quests`, then the blocks, last line `# DONE`. Write the file progressively (create it
   after the first few quests and append as you go, `# DONE` only at the very end) so work survives an interruption.
5. Do not edit any other file, do not run git.

Final message: quests read, blocks written, one line per escort found (id, name).
