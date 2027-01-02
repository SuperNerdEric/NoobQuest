# Objective counts: read by hand from every quest's Wowhead page

QuestieDB has no objective counts (how many wolf meats, how many Defias Thugs). They used to be guessed at build time,
first from the quest prose (`count_for`), then by parsing the Wowhead page's objective lines (`wowhead_counts`). Both
are gone. Every count now lives in **`data/quest_counts.json`**, written by reading each quest's saved Wowhead Forever
page (`wowhead/quests/<id>.txt`) by hand, and `tools/build_questdb.py` only copies it: an objective without a hand
count stops the build.

## Scope

Every quest in NoobQuest's tables (`data/questdb_A.json` + `questdb_H.json`) with an objective that has a count: kill,
item (listed objectives and the items the game makes you carry), object, killcredit. 3449 quests, 5744 objectives,
each with its Wowhead Forever page. (Reputation objectives carry their standing from QuestieDB; explore and spell
objectives have no count; quests with none of these need no count.)

## How it was done

1. **Packets** (`tools/quest_count_packets.py` -> `scratch/counts/p###.txt`, 169 batches of at most 40 quests /
   180 KB of page text): per quest, NoobQuest's objectives (key, name, where it comes from - **no count**), then the
   Wowhead page unchanged (comments included). Nothing is extracted or pre-filled.
2. **First reading** (`a###.jsonl`): one agent per batch reads the whole packet with the Read tool, no scripts, no
   search, and writes every count with where it was read and the exact words (`AGENT.md`).
3. **Second, blind reading** (`b###.jsonl`): a different agent reads the same packet without seeing the first
   reading, told to assume the first reader fell into every trap.
4. **Judges** (`j###.jsonl`, `JUDGE.md`): every quest where the two readings differ on any count goes to a judge, who
   sees both readings and the page and settles it from the words on the page (never by majority).
5. **Audit** (`v###.jsonl`, `AUDIT.md`): every settled count that differs from the old parser-made data (as of
   5b8b444) is re-read once more by an adversarial auditor, who sees the hand-read and the old count side by side and
   keeps either one, or a third number, only from the words on the page. Quests that share an objective (the
   Morrowgrain quests' soil and seeds, the slime samples of 4293 / 4294) sit in one audit packet, so they are counted
   the same way.
6. The table was filled once from the agreed / judged / audited readings (`by`: both, judge, audit), with the words
   each count was read from. The command that wrote it is gone: no tool writes `data/quest_counts.json`, and every
   later change is a hand edit.

## Result (December 2026)

- 3449 quests and 5744 objectives, each read twice. The two blind readings agreed on 3445 quests; 4 quests
  (3786, 3791, 4513, 5206; 6 objectives) went to a judge.
- 17 quests (21 objectives) came out different from the old data, and all 17 were audited: 15 kept the hand-read
  count, and 3785 / 3786 got a third number so that all three Morrowgrain quests (3785, 3786, 3791) share one plan
  of 26 Un'Goro Soil and 13 Tharlendris Seed packets (the auditor also corrected 3785's seed count, which the readers
  had left at 1, so 22 objectives changed in the end). None went back to the old count. In the table those 17 are
  `by: audit`, the other 3432 `by: both`.
- Where the counts were read: 5529 from the objective line, 162 single items with no number anywhere (count 1),
  35 from player comments, 18 from the quest text.
- Some counts from comments are plan-on estimates, not fixed amounts: the untested samples, bones, skulls and
  bundles you turn into the real quest item (654 Tanaris Field Sampling 24 of each, 1846 Dragonmaw Shinbones 45,
  4293 / 4294 30 slime samples, 5206 Marauders of Darrowshire 11 skulls, 95951 Fetch 'n' Fletch 10 wood bundles)
  and the Morrowgrain soil and seeds.
- 99108 Sparring Match needs a look in game: its objective line says `(1)` but the quest text says "Defeat 3"; the
  table has 1, the old hand fix had 3.
- The readers' notes in `a###` / `b###.jsonl` also list problems that are not counts (wrong item or object ids,
  missing objectives, quests not in Forever); those are left for a separate fix.

## QuestieDB refresh (2026-12-08)

`data/quests|npcs|objects|items.json` were re-extracted from the installed QuestieDB Forever (19 new quests, 631
changed). 72 quests got 122 objectives without a count; each was read twice blind from its page
(`refresh_20261208/r00?a|b.jsonl`, `s00?a|b.jsonl`) and the two readings agreed on every count, so no judge was needed.
14 quests had no saved page: 13 were read on the live page (saved as `wowhead/quests/<id>.txt`, marked "read live"),
and 100282 has no Wowhead page at all. Plan-on counts from comments: 96018 Coalesced Mana Crystal 8 (4 per pylon), 5386
Shellfish 10 (5 per Bloodbelly Fish). 99366 / 99367 An Epic Ride list three horses with no number; each is 1, though
inspecting only the chosen one may be enough.

## Adding or fixing a count

Read the quest's Wowhead page and edit its entry in `data/quest_counts.json` by hand (`n`, `from`, `read`). New quests
or objectives (a QuestieDB update, or a hand fix that swaps or adds an objective) make `tools/build_questdb.py` stop
with the list of objectives to read; a count left behind for an objective the quest no longer has stops it too. No
script fills or rewrites the table, and nothing is parsed from the pages: every entry is a person's (or a reading
agent's) reading of the page.

## QuestieDB refresh (2027-01-01)

62 quests with new objectives were read twice blind (`notes/questie_refresh_20270101/counts_saved_a|b.jsonl`), all
agreeing; 5 on their live page (`by: online`). 29 quests whose page Wowhead refused have counts from QuestieDB's quest
log text (`by: log text`): check them against the page when it can be read.
