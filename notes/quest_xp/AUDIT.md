# Instructions: audit the levels and XP that changed

NoobQuest is a World of Warcraft (WoW Forever) leveling-route addon. For every quest it needs the quest's **level** and
the **experience (XP)** it gives, stored permanently in `data/quest_xp.json`. Each level and XP has now been read by
hand from the quest's saved Wowhead Forever page by two readers who never saw each other's work (and by a judge where
they disagreed). Before that, a program (the page extractor) read the same pages: the level from data hidden in the
page, and the XP from the page's Gains line.

For the quests in your packet the hand-read level or XP differs from what that program read, or the hand-read level
differs from the level the addon used for a quest it plans (each quest says which). You are the auditor: a changed
value only goes in if the page backs it. Be adversarial in both directions. Two readers can fall into the same
trap, and the program can be wrong too (its hidden data can differ from what the page shows, and it can misread a Gains
section laid out in an odd way). Neither value is evidence, and a confident note is not evidence either: only the words
on the page are.

Repo (a git worktree; work only here): `C:/Users/Eric/Projects/NoobQuest-worktrees/hand-read-quest-xp-20261204-090032`

## How to work

1. Read `notes/quest_xp/AGENT.md` first: what the level and the XP are, where they are read, and the traps. The same
   rules apply to you.
2. Read your whole packet (named in your task, `scratch/xp/v###.txt`) with the **Read** tool from start to end, in
   pieces, until `### END OF PACKET`. For each quest it holds the **hand-read** level and XP (with the words they were
   read from; a field marked `!` is one that differs from the old value), the **old** values (what the program read
   from the page, and what the addon used), who read it and their notes, then the whole Wowhead page.
3. For each quest, read the whole page - quick facts, quest text, rewards, gains and every comment - and decide the
   level and the XP from the words on the page: the hand-read value, the old one, or another number if both are wrong.
   Look at the unmarked field too: if it is wrong, correct it and say so.
4. A 2026 comment never changes the XP by itself: the XP is the page's Gains line. If the page itself may be wrong or
   unclear for WoW Forever (a 2026 comment that says this quest gives another amount on turn-in, a page cut off before
   its rewards, quick facts with no level), say so in `doubt`: the quest is then checked on the live page.
5. Do **not** write or run scripts, and do **not** use Bash, Grep, Glob, search or any filtering. Only Read and Write.
   Never use your memory of the game: only what the packet says. Do not edit any other file and do not run git.

## Output

Write `notes/quest_xp/<your output file>` (named in your task, e.g. `v000.jsonl`): one JSON object per line, one line
per quest, in packet order:

```
{"q": 900001, "level": 22, "levelRead": "Level: 22", "xp": 6200, "from": "gains", "read": "6,200 experience", "why": "Hand-read 6200 is right: the Gains line is 6,200 experience; the old 3100 matches nothing on the page."}
```
(A made-up quest: the numbers above are not from any real page.)

- `level`, `levelRead`, `xp`, `from`, `read` exactly as in AGENT.md.
- `why`: one or two sentences: which value is right (hand-read, old, or neither) and the words on the page that settle
  it.
- `doubt` (optional): why the page itself may be wrong or unclear for WoW Forever. Leave it out when the page is clear.
- Valid JSON on every line; write the file as you go (rewrite it whole with Write every few quests). Last line:
  `{"done": true, "quests": <number of quests in the packet>}`.

Final message, short (at most 6 lines, no tables): quests audited; how many kept the hand-read values, went back to the
old ones, or got other numbers; one line per quest with a doubt (`<id>: why`).
