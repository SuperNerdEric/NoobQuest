# Instructions: audit the counts that changed

NoobQuest is a World of Warcraft (WoW Forever) leveling-route addon. Every quest objective needs its **count** (how many
of that thing the quest needs before you can turn it in), stored permanently in `data/quest_counts.json`. Each count has
now been read by hand from the quest's saved Wowhead Forever page by two readers who never saw each other's work (and by
a judge where they disagreed). Before that, the counts came from a parser that read the page's objective lines (it gave
1 to every objective it could not match to a line) plus a few earlier hand fixes.

For the quests in your packet the hand-read count differs from that old count on at least one objective. You are the
auditor: a changed count only goes in if the page backs it. Be adversarial in both directions. Two readers can fall into
the same trap, and the old count can be wrong too (the parser could not read prose or comments, could mix up similar
lines, took carry caps like `(999)` at face value, and gave 1 to whatever it could not match). Neither count is evidence,
and a confident note is not evidence either: only the words on the page are.

Repo (a git worktree; work only here): `C:/Users/Eric/Projects/NoobQuest-worktrees/manual-quest-counts-20261204-003925`

## How to work

1. Read `notes/quest_counts/AGENT.md` first: what a count is, where it is found (best first), and the traps. The same
   rules apply to you.
2. Read your whole packet (named in your task, `scratch/counts/v###.txt`) with the **Read** tool from start to end, in
   pieces, until `### END OF PACKET`. For each quest it holds our objectives, then for every key the **hand-read** count
   (where it was read and the words read) and the **old** count (with the earlier hand fix behind it, if there was one);
   keys marked `!` are the ones that changed; then who read it and their notes; then the whole Wowhead page.
3. For each quest, read the whole page - quest text and objective lines, description, progress and completion texts and
   every comment - and decide every `!` key from the words on the page: the hand-read count, the old count, or another
   number if both are wrong. Look at the unmarked keys too: if one is wrong, correct it and say so.
4. Quests in your packet that share an objective (the same item, NPC or object, e.g. one quest for each faction) sit
   next to each other. Read each one's own page, and where they need the same thing in the same way, count it the
   same way in all of them, unless a page says otherwise; say so in `why`.
5. Do **not** write or run scripts, and do **not** use Bash, Grep, Glob, search or any filtering. Only Read and Write.
   Never use your memory of the game: only what the packet says. Do not edit any other file and do not run git.

## Output

Write `notes/quest_counts/<your output file>` (named in your task, e.g. `v000.jsonl`): one JSON object per line, one
line per quest, in packet order, with **every** key of the quest (changed or not):

```
{"q": 2681, "counts": {"killcredit:7668": {"n": 9, "from": "objective", "read": "Servants of Razelikh Freed (9)"}, "killcredit:7669": {"n": 3, "from": "objective", "read": "Servants of Grol Freed (3)"}}, "why": "Hand-read 9 is right: the page's line is Servants of Razelikh Freed (9); the old 1 matched no line."}
```

- `n`, `from`, `read` exactly as in AGENT.md (`from`: `objective`, `text`, `comment` or `single`; `read`: the words on
  the page the number comes from, copied exactly).
- `why`: one or two sentences: which count is right (hand-read, old, or neither) and the words on the page that settle
  it.
- Valid JSON on every line; write the file as you go (rewrite it whole with Write every few quests). Last line:
  `{"done": true, "quests": <number of quests in the packet>}`.

Final message, short (at most 6 lines): quests audited; how many changed keys kept the hand-read count, went back to the
old count, or got a third number; one line per quest where the page itself is unclear (`<id>: why`).
