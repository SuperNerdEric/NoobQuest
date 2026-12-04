# Instructions: pick out the reader notes that doubt a level or an XP

NoobQuest is a World of Warcraft (WoW Forever) leveling-route addon. For every quest it needs the quest's **level** and
the **experience (XP)** it gives, stored permanently in `data/quest_xp.json`. Two readers each read every quest's
saved Wowhead Forever page on their own and wrote the level and XP. They agreed on almost every quest, but they also
left notes, and some notes say a reader was not sure the page shows the right level or XP for WoW Forever. A judge
will read those quests again. Your job is to pick them out: read every note in your packet, the way a careful person
would, and list each quest whose notes give a reason to doubt its level or XP.

Repo (a git worktree; work only here): `C:/Users/Eric/Projects/NoobQuest-worktrees/hand-read-quest-xp-20261204-090032`

## How to work

1. Read `notes/quest_xp/AGENT.md` first: what the level and the XP are, where they are read, and the traps.
2. Read your whole packet (named in your task, `scratch/xp/n###.txt`) with the **Read** tool from start to end, in
   pieces, until `### END OF PACKET`. For each quest it holds the two readings (level and XP, each with the words it
   was read from) and both readers' notes. It does not hold the page: decide from the notes alone.
3. Pick a quest when a note gives a reason to doubt its level or XP, for example:
   - a reader says they are unsure, or the two readers' notes describe the page differently;
   - the page looks like a placeholder or another quest's page: a level that cannot fit (`Level: 60` with
     `Requires level 1` on a starting-zone quest), no start or end NPC, a description copied from another quest, a
     title that is a different quest (not just other capital letters);
   - the XP looks out of line: far below or above other quests of the same level, or different from a twin quest
     (same name and level, the other side) or from the other steps of its chain;
   - the Gains section is odd: two experience lines, an amount outside the Gains section, stray text inside it;
   - a **2026** comment says the quest now gives other rewards, no XP, or that the page is wrong, even without a number.
4. Do not pick a quest for these alone: old (2004-2025) comments with another amount; a title that differs only in
   capital letters; quests with the same name read each from its own page; the side in the packet header differing
   from the page's `Side:`; reputation listed beside the XP; a chain total in a comment that matches the pages; and a
   page with no Gains section whose Rewards end in a `<pre class="tip` / "See if you've already completed this" tip
   (every page without Gains ends that way: on its own it is not a doubt).
5. When unsure whether a note is a real doubt, pick the quest: a judge reading it again costs little.
6. Do **not** write or run scripts, and do **not** use Bash, Grep, Glob, search or any filtering. Only Read and Write.
   Do not edit any other file and do not run git.

## Output

Write `notes/quest_xp/<your output file>` (named in your task, e.g. `n003.jsonl`): one JSON object per line for each
quest you pick, in packet order, then the done line with the number of quests in the whole packet (picked or not):

```
{"q": 900001, "why": "Reading 2's note: Level: 60 with Requires level 1 on a starting-zone quest; the level may be a placeholder."}
{"q": 900002, "why": "Both notes: 90 experience here, 460 on the Horde quest of the same name and level."}
{"done": true, "quests": 143}
```
(Made-up quests.)

- `why`: one sentence: the doubt, in the notes' own words where you can.
- Valid JSON on every line. If you pick no quest, the file holds only the done line.

Final message, short (at most 4 lines): quests read, quests picked.
