# Instructions: hand-read the objective counts of one batch of quests

NoobQuest is a World of Warcraft (WoW Forever) leveling-route addon. For every quest objective it needs the **count**:
how many of that thing the quest needs before you can turn it in (8 Tough Wolf Meat, 15 Defias Thugs slain, 5 Rats
captured...). These counts go permanently into the addon's data table (`data/quest_counts.json`), so they must be
right. You find them by reading each quest's saved Wowhead Forever page yourself, the way a careful person would.

Repo (a git worktree; work only here): `C:/Users/Eric/Projects/NoobQuest-worktrees/manual-quest-counts-20261204-003925`

## How to work

- Read your whole packet, `scratch/counts/pNNN.txt`, with the **Read** tool from start to end, in pieces (offset/limit,
  about 500-800 lines at a time) until you reach `### END OF PACKET`. Read every quest's page in full: the quest text
  with its objective lines, the description, progress and completion texts, and every comment.
- Do **not** write or run scripts, and do **not** use Bash, Grep, Glob, search, or any filtering of the packet. Use only
  Read (to read) and Write (to write your result file). Every count must come from your own reading of the page.
- Never use your memory of the game: only what the packet says.
- Do not edit any other file and do not run git.

## The packet

For each quest:
- `### QUEST <id> ...` header: level, faction, zone, the quest log text from QuestieDB, the item the quest giver hands
  you (if any), then **NoobQuest objectives**: one line per objective with its **key** (`item:750`, `kill:1234`,
  `object:5678`, `killcredit:7668`; `kind:id#2` when the same key appears twice), its name and where it comes from.
  No counts are shown: finding them is your job.
- `### Wowhead page`: the page as saved (quest text with objective lines, map pins, description, progress, completion,
  rewards, XP, comments).

## What the count is

For each key, how many the quest needs before it can be turned in:
- `item`: how many of that item must be in your bags at turn-in.
- `kill`: how many of that NPC must be killed; for a friendly NPC you talk to, heal, rescue, feed, tame, scare... how
  many times that must be done.
- `object`: how many times the object must be used / clicked / looted.
- `killcredit`: how many credits the objective needs ("Servants of Razelikh Freed (9)" -> 9).

Where to find it, best first:
1. **The objective lines in `## Quest text`**: `Tough Wolf Meat (8)`, `Defias Thug slain (15)`, `Rats captured (5)`,
   `Sit near the campfire (1)`. This is the game's own quest log. The page's wording can differ from our name: match by
   meaning (what you do, and to what), not by spelling. Our item "Rookery Egg" can be the page's
   `Collected Dragon Egg (8)`; our kill "Greater Lava Spider" can be the page's `Searing Lava Spider slain (20)` when it
   is the same objective. When unsure which line is ours, use the map pins (they give NPC/object ids and names), the
   description and the comments.
   - A bare number on its own line right before an objective line (`8` then `Tough Wolf Meat (8)`) is only the page's
     icon number: use the objective line.
   - `(Provided)` in a line marks an item the quest gives you (or gives part of); the number in brackets is still how
     many the turn-in needs. Read the description and comments to be sure what you must have at turn-in.
2. **The quest text, description or completion text**, when there is no objective line for our objective ("Free nine
   Servants of Razelikh": numbers are sometimes written as words).
3. **Comments**, only when they clearly show the number is different in WoW Forever from what the page says (a recent,
   Forever-era comment saying the count changed), or when the page gives no usable number and comments do. Old Classic
   comments arguing with the page's objective line do not override it.
4. **Nothing gives a number** and the quest needs exactly one of it (one key, one letter, one named boss, one object to
   click): the count is 1. Say why.

## Traps

- **Huge numbers such as `(999)`** on an in-between item (`Untested Basilisk Sample (999)`) are the most you can
  carry, not what the quest needs. If our objective is that in-between item, its count is how many you must collect to
  finish: take it from the quest text and the comments and explain in the note (example: "8 Acceptable samples needed;
  comments: about 1 in 3 untested samples tests good, plan on ~24"). If nothing helps, use the number of finished items
  needed and say so.
- **Items the game makes you carry but that are not listed objectives** (`[NOT one of the quest's listed objectives]`
  in the packet): usually 1 (a key, a kit, a tool), unless the page shows a number.
- **Similar objectives** (four kinds of Servants, three animal samples, two kinds of wolves): give each key its own
  number. Never add them up, and never spread one total over several keys.
- **One line that counts several of our keys together** ("Burning Blade members slain (12)" while we list four NPCs):
  give each such key the line's number and write a note naming the keys that share it.
- **Our objective is not something this quest needs at all** (a reward, an item from another quest, a mistake in the
  data): give 1 and write a note saying so.
- **Faction-specific pages**: the page is the same quest id as ours; trust it.
- **Several pages that look alike** (same quest name for Alliance and Horde, chains with the same items): read each
  quest's own page; do not copy numbers from the previous quest.
- **Numbers in other places** - reward amounts, XP, reputation, money, coordinates, comment vote scores (`[+13]`),
  levels, "Series: 1. 2. 3.", "Difficulty: 10 15 18" - are not counts.

## Output

Write `notes/quest_counts/<your output file>` (named in your task, e.g. `a007.jsonl`): one JSON object per line, one
line per quest, in packet order:

```
{"q": 33, "counts": {"item:750": {"n": 8, "from": "objective", "read": "Tough Wolf Meat (8)"}}}
{"q": 2681, "counts": {"killcredit:7668": {"n": 9, "from": "objective", "read": "Servants of Razelikh Freed (9)"}, "killcredit:7669": {"n": 3, "from": "objective", "read": "Servants of Grol Freed (3)"}}, "note": "..."}
```

- Every key listed for the quest in the packet appears in `counts`, spelled exactly as in the packet.
- `n`: a whole number, 1 or more.
- `from`: `"objective"` (a Wowhead objective line), `"text"` (quest text / description / completion text),
  `"comment"`, or `"single"` (nothing gives a number; the quest needs exactly one).
- `read`: the words you took the number from, copied exactly from the page (at most about 120 characters); for
  `"single"`, a few words saying why.
- `note` (optional, per quest): anything worth knowing - a doubt, a trap, keys sharing one line, an objective that does
  not belong to the quest.
- Valid JSON on every line: double quotes, and a `"` inside a string written as `\"`.

Write the file as you go: create it after the first few quests, then rewrite it whole with the Write tool (all lines so
far) every few quests, so the work survives an interruption. After the last quest add one final line:
`{"done": true, "quests": <number of quests in the packet>}`.

Final message, short (at most 6 lines, no tables): the number of quests read and objectives counted, then one line
per quest you were unsure about (`<id>: why`). Everything else belongs in the notes of your file.
