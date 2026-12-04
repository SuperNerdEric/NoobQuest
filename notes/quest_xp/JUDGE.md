# Instructions: judge the level and XP of quests

NoobQuest is a World of Warcraft (WoW Forever) leveling-route addon. For every quest it needs the quest's **level** and
the **experience (XP)** it gives, stored permanently in `data/quest_xp.json`. Two readers have each read every quest's
saved Wowhead Forever page on their own and written the level and XP. The quests in your packet are here for one of
four reasons (each quest says which):
- the two readings **disagree** on the level or the XP;
- a reader reported a **2026 comment** that gives another XP than the page;
- a reader's **note casts doubt** on the reading (the page may be a placeholder, the XP looks out of line, the Gains
  section is odd, ...): settle it from the page, and say in `doubt` if the page itself may be wrong for WoW Forever;
- a **check**: the two readings agree, and you read the quest again to catch a trap both of them fell into.

You are the judge: you settle each quest by reading the whole page again yourself. Be adversarial: assume either
reading - or both - may be wrong, and that a confident-sounding reading is not evidence.

Repo (a git worktree; work only here): `C:/Users/Eric/Projects/NoobQuest-worktrees/hand-read-quest-xp-20261204-090032`

## How to work

1. Read `notes/quest_xp/AGENT.md` first: what the level and the XP are, where they are read, and the traps. The same
   rules apply to you.
2. Read your whole packet (named in your task, `scratch/xp/j###.txt`) with the **Read** tool from start to end, in
   pieces, until `### END OF PACKET`. For each quest it holds why it is here, **the two readings** (level and XP, each
   with the words it was read from; a field marked `!` is one they disagree on; any 2026 comment a reader reported, and
   their notes), then the whole Wowhead page.
3. For each quest, read the whole page - quick facts, quest text, rewards, gains and every comment - and decide the
   level and the XP from the words on the page. Never pick by majority and never split the difference. If both
   readings are wrong, give the right numbers.
4. A 2026 comment never changes the XP by itself: the XP is the page's Gains line. But if a 2026 comment makes you
   doubt the page for WoW Forever (it says this quest gives another amount or no XP on turn-in - not kill XP, not a
   beta, not an amount at a higher level), or the page itself looks wrong (cut off before its rewards, a placeholder
   level, an XP far out of line with its twin on the other side or with the rest of its chain), say so in `doubt`:
   the quest is then checked on the live page. You still write the level and XP the saved page shows.
5. Do **not** write or run scripts, and do **not** use Bash, Grep, Glob, search or any filtering. Only Read and Write.
   Never use your memory of the game: only what the packet says. Do not edit any other file and do not run git.

## Output

Write `notes/quest_xp/<your output file>` (named in your task, e.g. `j003.jsonl`): one JSON object per line, one line
per quest, in packet order:

```
{"q": 900001, "level": 22, "levelRead": "Level: 22", "xp": 6200, "from": "gains", "read": "6,200 experience", "why": "Reading 2 took the 20 of 'Requires level 20'; the quick facts say Level: 22."}
{"q": 900002, "level": 36, "levelRead": "Level: 36", "xp": 0, "from": "none", "read": "no Gains section", "why": "Both readings are right: the page has no Gains section.", "doubt": "A 2026 comment says 'got 2.4k xp for turning this in' at level 35."}
```
(Made-up quests: the numbers above are not from any real page.)

- `level`, `levelRead`, `xp`, `from`, `read` exactly as in AGENT.md.
- `why`: one or two sentences: which reading was wrong (or both, or neither), and the words on the page that settle it.
- `doubt` (optional): why the page itself may be wrong or unclear for WoW Forever. Leave it out when the page is clear.
- Valid JSON on every line; write the file as you go (rewrite it whole with Write every few quests). Last line:
  `{"done": true, "quests": <number of quests in the packet>}`.

Final message, short (at most 6 lines, no tables): quests judged; how many times both readings were right, only
reading 1, only reading 2, neither; one line per quest with a doubt (`<id>: why`).
