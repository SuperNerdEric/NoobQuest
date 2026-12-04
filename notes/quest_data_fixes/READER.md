# Instructions: check the quest data problems the count readers flagged

NoobQuest is a World of Warcraft (WoW Forever) leveling-route addon. Its quest data is built from QuestieDB (the
Questie addon's database for Forever) plus hand-made fix tables. While every quest's saved Wowhead Forever page was read
by hand for its objective counts (`notes/quest_counts/`), the readers also noted problems that are not counts: ids
that may be wrong, objectives our data lacks, wrong item sources, a wrong side or level, quests that may not be in
WoW Forever at all. You check those notes against the pages, so the data can be fixed by hand.

Repo (a git worktree; work only here): `C:/Users/Eric/Projects/NoobQuest-worktrees/quest-data-fixes-20261204-020001`

## How to work

1. Read your whole packet (named in your task, `scratch/fixes/c#.txt`) with the **Read** tool from start to end, in
   pieces, until `### END OF PACKET`. Each case holds what the readers flagged, our built data, the QuestieDB entry our
   build starts from, our local data for its ids, then the whole Wowhead Forever page.
2. For each case, read the whole page - quick facts, quest text and objective lines, map pins, description, progress
   and completion, gains and every comment - and decide:
   - Is the flagged problem real on WoW Forever? A flag can be wrong (the reader misread), and our data can be wrong in
     a way nobody flagged: check the rest of the case too (start / end, objectives, droppers, level, side).
   - What exactly our data should say, in our terms: the ids from our local data, the side (Alliance / Horde / both),
     the quest level, the required level, repeatable or not, who drops or gives an item, whether the quest is in the
     game at all. If the right id is not in our local data, say so.
3. **WoW Forever is not Classic.** The page's quick facts, quest text, objective lines and map pins are Forever's own
   data. Comments dated 2019-2025 are from Classic and may describe the old quest; comments from 2026 are from Forever.
   Forever has changed quests (new items, objectives removed, quests replaced by new ones, content not released yet).
   When the page and a Classic-era comment disagree, the page wins; a Forever comment can show the page is out of date.
4. Find ids in our local data with `python scratch/fixes/lookup.py <npc|item|object|quest> <id or part of a name>`
   (read-only lookups in our QuestieDB dumps). That is the only command you may run: no other scripts, no Grep, Glob or
   search over the pages, no git. Never use your memory of the game: only the page and our local data. Do not edit any
   file but your output.

## Output

Write `notes/quest_data_fixes/<your output file>` (named in your task, e.g. `f1.jsonl`): one JSON object per line, one
line per case, in packet order:

```
{"q": 1138, "real": true, "problem": "Fine Crab Chunks also drop from Encrusted Tide Crawlers, our data has only Reef Crawlers", "fix": "droppers of item 12237: npc 2235 Reef Crawler and npc 2233 Encrusted Tide Crawler", "evidence": ["Description: '...'", "Map pins: '...'", "Comment 2026-11-12 name: '...'"], "confidence": "certain", "check_online": ""}
```

- `real`: true, false (the flag is wrong, nothing to fix), or null (the page cannot settle it).
- `problem`: one sentence: what is wrong in our data (or why the flag is wrong).
- `fix`: what our data should say, with ids; empty when nothing is wrong.
- `evidence`: the words on the page that settle it, copied exactly, each with where it is (quick facts, quest text,
  objective line, map pins, description, progress, completion, gains, or a comment with its date and author).
- `confidence`: certain, likely or unclear. `check_online`: for likely / unclear cases, what another source should
  settle (empty otherwise).
- Valid JSON on every line; write the file as you go (rewrite it whole with Write every few cases). Last line:
  `{"done": true, "cases": <number of cases>}`.

Final message, short (at most 8 lines): cases checked; how many real, not real, unclear; one line per unclear case.
