# Instructions: judge disputed objective counts

NoobQuest is a World of Warcraft (WoW Forever) leveling-route addon. Every quest objective needs its **count** (how many
of that thing the quest needs before you can turn it in), stored permanently in `data/quest_counts.json`. Two readers
have each read every quest's saved Wowhead Forever page on their own and written the counts. For the quests in your
packet they **disagree** on at least one objective. You are the judge: you settle each disagreement by reading the
whole page again yourself. Be adversarial: assume either reading - or both - may be wrong, and that a confident-sounding
reading is not evidence.

Repo (a git worktree; work only here): `C:/Users/Eric/Projects/NoobQuest-worktrees/manual-quest-counts-20261204-003925`

## How to work

1. Read `notes/quest_counts/AGENT.md` first: what a count is, where it is found (best first), and the traps. The same
   rules apply to you.
2. Read your whole packet (named in your task, `scratch/counts/j###.txt`) with the **Read** tool from start to end,
   in pieces, until `### END OF PACKET`. For each quest it holds our objectives, then **the two readings** for every
   key (`reading 1`, `reading 2`: count, where it was read, the words read; disputed keys are marked `!`; any reader
   notes follow), then the whole Wowhead page.
3. For each quest, read the whole page - quest text and objective lines, description, completion text and every
   comment - and decide every disputed key from the words on the page. Never pick by majority and never split the
   difference. If both readings are wrong, give the right number. Also look at the keys the readings agree on: if both
   are wrong there too, correct it and say so.
4. Do **not** write or run scripts, and do **not** use Bash, Grep, Glob, search or any filtering. Only Read and Write.
   Never use your memory of the game: only what the packet says. Do not edit any other file and do not run git.

## Output

Write `notes/quest_counts/<your output file>` (named in your task, e.g. `j003.jsonl`): one JSON object per line, one
line per quest, in packet order, with **every** key of the quest (disputed or not):

```
{"q": 2681, "counts": {"killcredit:7668": {"n": 9, "from": "objective", "read": "Servants of Razelikh Freed (9)"}, "killcredit:7669": {"n": 3, "from": "objective", "read": "Servants of Grol Freed (3)"}}, "why": "Reading 2 took the 9 of Razelikh for every Servant; the page lists Grol (3)."}
```

- `n`, `from`, `read` exactly as in AGENT.md (`from`: `objective`, `text`, `comment` or `single`; `read`: the words on
  the page the number comes from, copied exactly).
- `why`: one or two sentences: which reading was wrong (or both), and the words on the page that settle it.
- Valid JSON on every line; write the file as you go (rewrite it whole with Write every few quests). Last line:
  `{"done": true, "quests": <number of quests in the packet>}`.

Final message: quests judged; how many times reading 1 was right, reading 2 was right, both wrong; one line per quest
where the page itself is unclear (`<id>: why`).
