# Instructions: hand-read the level and XP of one batch of quests

NoobQuest is a World of Warcraft (WoW Forever) leveling-route addon. For every quest it needs the quest's **level** and
the **experience (XP)** it gives at that level. These numbers go permanently into the addon's data table
(`data/quest_xp.json`), so they must be right. You find them by reading each quest's saved Wowhead Forever page
yourself, the way a careful person would.

Repo (a git worktree; work only here): `C:/Users/Eric/Projects/NoobQuest-worktrees/hand-read-quest-xp-20261204-090032`

## How to work

- Read your whole packet, `scratch/xp/pNNN.txt`, with the **Read** tool from start to end, in pieces (offset/limit,
  about 500-800 lines at a time) until you reach `### END OF PACKET`. Read every quest's page in full: the quick facts,
  the quest text, the rewards and gains, and every comment.
- Do **not** write or run scripts, and do **not** use Bash, Grep, Glob, search, or any filtering of the packet. Use only
  Read (to read) and Write (to write your result file). Every number must come from your own reading of the page.
- Never use your memory of the game: only what the packet says.
- Do not edit any other file and do not run git.

## The packet

For each quest:
- `### QUEST <id> "<name>" (<side>, zone <zone id>)`: which quest this is in NoobQuest's data. No level or XP is given:
  finding them is your job.
- `### Wowhead page`: the page as saved: title and link, `Quick facts: ...`, series, the quest text (objective lines,
  map pins, description, progress, completion), `## Rewards`, `## Gains`, then `## Comments (N)` with every comment.

## What to read

**Level**: the `Level: N` entry of the `Quick facts:` line (`Quick facts: Level: 22 | Requires level 14 | ...` ->
level 22). That is the quest's own level.
- `Requires level N` is the lowest level that can take the quest, **not** the quest level.
- `Difficulty: 14 18 20 25 29` are the level colours, **not** the quest level.
- If the quick facts have no `Level:` entry, the level is `null`; say so in `levelRead`.

**XP**: the `## Gains` section, which starts `Upon completion of this quest you will gain:` and lists one line per
gain. The XP is the number on the line ending in `experience` (`6,200 experience` -> 6200).
- The other lines of the section (`200 reputation with Brood of Nozdormu`, `-25 reputation with ...`) are not XP.
- If the page has **no `## Gains` section**, or its Gains section has **no `experience` line** (only reputation), the
  quest gives no XP on this page: xp is **0**. Say which in `read`. This is a real answer, not a gap: many quests give
  no experience (riding lessons, turn-ins for reputation, steps of a chain).
- If the page says Wowhead Forever has no page for the quest, xp is `null` with `"from": "nopage"`.

**Comments**: read every comment. Comments dated 2026 are from WoW Forever; older ones (2004-2025) are from other
versions of the game (Classic) and do not change what Forever gives. If a **2026** comment states an amount of
experience for this quest that is different from the Gains line (or says the quest gives XP when the page shows none,
or none when the page shows some), report it in `comment` (below) - quote it exactly, including words such as "beta",
"PTR", "at level 30", "with rested". Do not change `xp` because of a comment: `xp` is always what the Gains section
says. Comments that agree with the page, that talk about kill XP, or that give an amount someone got at a higher level
(less XP for an over-level quest) are not reported.

## Traps

- **Other numbers on the page** - money and items under Rewards, reputation amounts, `Series: 1. 2. 3.`, the
  `Difficulty:` levels, `Requires level`, coordinates, comment vote scores (`[+13]`), dates, patch numbers - are not
  the level or the XP.
- **The word "experience" elsewhere** (the quest text, a comment: "Experience really helps here") is not the Gains line.
- **Several quests with the same name** (five "Learning to Ride", a chain whose steps share a name): read each quest's
  own page; never copy the numbers of the quest before it.
- **The page's title** (`# Quest <id>: <name>`) should be the packet's quest. If the name differs (renamed, a reused
  id), still read this page, and write a note.
- Write the number without commas or spaces: `6,200` -> 6200.

## Output

Write `notes/quest_xp/<your output file>` (named in your task, e.g. `a007.jsonl`): one JSON object per line, one line
per quest, in packet order:

```
{"q": 900001, "level": 22, "levelRead": "Level: 22", "xp": 6200, "from": "gains", "read": "6,200 experience"}
{"q": 900002, "level": 60, "levelRead": "Level: 60", "xp": 0, "from": "none", "read": "Gains has only: 200 reputation with Cenarion Circle"}
{"q": 900003, "level": 36, "levelRead": "Level: 36", "xp": 0, "from": "none", "read": "no Gains section"}
{"q": 900004, "level": 24, "levelRead": "Level: 24", "xp": 2800, "from": "gains", "read": "2,800 experience", "comment": {"xp": 9900, "date": "2026-09-23", "read": "This one gives 9,900 xp in the beta."}}
```
(Made-up quests: the numbers above are not from any real page.)

- `level`: a whole number, or `null` when the quick facts have no `Level:`.
- `levelRead`: the quick-facts words the level was read from, copied exactly (`Level: 22`), or why there is none.
- `xp`: a whole number, 0 or more (`null` only for `nopage`).
- `from`: `"gains"` (the Gains section's experience line), `"none"` (the page shows no experience), or `"nopage"`.
- `read`: for `gains`, the experience line copied exactly (`6,200 experience`); for `none`, `no Gains section` or
  `Gains has only: <its lines>`.
- `comment` (optional): a 2026 comment that gives a different XP for this quest: `xp` (the number it states, or 0 for
  "gives no XP"), `date`, and `read` (its words, copied exactly, at most about 160 characters).
- `note` (optional): anything worth knowing - a doubt, a page whose title is a different quest, an odd Gains section.
- Valid JSON on every line: double quotes, and a `"` inside a string written as `\"`.

Write the file as you go: create it after the first few quests, then rewrite it whole with the Write tool (all lines so
far) every few quests, so the work survives an interruption. After the last quest add one final line:
`{"done": true, "quests": <number of quests in the packet>}`.

Final message, short (at most 6 lines, no tables): the number of quests read, how many give no XP on the page, then one
line per quest you were unsure about (`<id>: why`). Everything else belongs in the notes of your file.
