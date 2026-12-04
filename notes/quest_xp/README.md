# Quest level and XP: read by hand from every quest's Wowhead page

The router needs each quest's level and the experience it gives. Both used to be made by programs:
`tools/xp_extract.py` pulled them out of the data hidden in the saved Wowhead Forever pages
(`data/wowhead_forever_xp.json`, `wowhead/xp.json`), QuestieDB's Classic XP table (`data/questxp.json`) filled the
gaps, and the rest was estimated from the median of quests of the same level. All of that is gone. Every quest's level
and XP now live in **`data/quest_xp.json`**, read by hand from the quest's Wowhead Forever page, and
`tools/build_questdb.py` only copies them: a quest without an entry stops the build.

## What the numbers are

- **level**: the `Level: N` of the page's quick facts (not `Requires level N`, not the `Difficulty:` colours). `null`
  when the quick facts have none; the build then uses QuestieDB's `questLevel`. A `questLevel` in
  `data/quest_fixes.json` still wins over both.
- **xp**: the `N experience` line of the page's Gains section (`Upon completion of this quest you will gain:`): what WoW
  Forever gives for the quest at its level, the dungeon bonus included. The router lowers it for a player more than five
  levels above the quest (`tools/xpmath.py`).
- **0** when the page shows no experience: no Gains section, or a Gains section with reputation only. This is a real
  answer, not a gap: riding lessons, reputation and cloth turn-ins, repeatable hand-ins and many chain steps give none.
  A page without Gains ends its last section in the "See if you've already completed this by typing:" tip; that is how
  every page ends (after the Gains lines when there are some), not a sign of a page cut short.
- Comments dated 2026 are from WoW Forever; older ones are from Classic. A comment never changed a number by itself: a
  2026 comment that gives another amount sent the quest to a judge, and only a ruling (below) can change the number.
- **doubt**: why the page itself may be wrong for WoW Forever (a placeholder level, an XP far out of line with the
  same quest for the other side, a 2026 comment that reports another amount): a judge's finding, or one added by hand.
  The number is still the page's; the doubt says what to check in game.

## Scope

Every quest in NoobQuest's tables (`data/questdb_A.json` + `questdb_H.json`): 5,532 quests. 5,528 have a saved page
(`wowhead/quests/<id>.txt`, saved on 2026-12-03); the 4 without one (5707, 5708, 5709, 92111) were each read twice on
the live page (below).

## How it was done

1. **Packets** (`tools/quest_xp_packets.py` -> `scratch/xp/p###.txt`, 196 batches of at most 60 quests / 200 KB of
   page text): per quest its id, name, side and zone (no level, no XP), then the saved page, comments included, less
   the one machine line an older page extractor had appended (`XP data: {...}`, the old program's numbers). Nothing is
   extracted or pre-filled.
2. **First reading** (`a###.jsonl`, `AGENT.md`): one agent per batch reads the whole packet with the Read tool (no
   scripts, no search, no filtering) and writes each quest's level and XP with the exact words they were read from,
   any 2026 comment that gives another XP, and notes.
3. **Second, blind reading** (`b###.jsonl`): a different agent reads the same packet without seeing the first reading,
   told to assume the first reader fell into every trap. The two readings agree on the level and the XP of all 5,528
   quests.
4. **Doubts** (`n###.jsonl`, `DOUBTS.md`): the readers left notes on 2,416 quests. Twelve agents read every note (both
   readings side by side, not the pages) and picked the 399 quests whose notes doubt the level or the XP: a page that
   looks like a placeholder or another quest's, an XP out of line with the same quest for the other side or with the
   rest of its chain, an odd Gains section, a 2026 comment.
5. **Judges** (`j###.jsonl`, `JUDGE.md`): 507 quests: every quest a reader reported a 2026 comment for (46), the
   doubts (361 more), and a random sample of 100 quests the readings agree on (25 of them no-XP quests). The judge sees
   both readings and the whole page and settles the quest from the words on the page, never by majority. Every judge
   kept the readings: no level or XP changed. The judges raised 137 doubts about the pages themselves (78 of them on
   quests the guide plans); each is kept in the quest's `doubt` (98313's in its ruling, below).
6. **Audit** (`v###.jsonl`, `AUDIT.md`): the settled numbers against what the old page extractor read from the same
   pages (`wowhead/xp.json` as of 090582b): the same level and Gains XP for all 5,528 quests. The audit therefore read
   only the 5 planned quests whose level differs from the level the addon used before (QuestieDB's Classic level).
   Each keeps the level of its page's quick facts: 7541 `Level: 40`, 2741 `Level: 47`, 8053 to 8055 `Level: 60` (the
   addon had 45, 60 and 61).
7. **Live pages** (`o###.jsonl`, `ONLINE.md`): `https://www.wowhead.com/forever/quest=<id>` in the built-in browser,
   read blind (the reader's list holds only ids and names). Planned: the 4 quests without a saved page, every judge's
   doubt and the 157 planned quests whose XP becomes 0. Wowhead blocks automated readers (2026-12-04: a 403 "Request
   blocked" after half a dozen pages read 15 seconds apart, twice), and a block is waited out, never got around. So the
   live reading was cut down to the 4 quests without a saved page, each read twice, a minute between pages: 5707
   (level 35, no experience), 5708 and 5709 (level 35, 690 XP), 92111 (level 57, 600 XP). Before the block, 9 quests
   with a saved page were read live too (98313, 593, 619, 657, 734, 349, 5652, 7497, 9154); each live page shows
   what its saved page shows. The other planned quests whose XP becomes 0 rest on their saved pages: both readings
   found no experience on each.
8. The table was filled once from the settled readings, in this order: live page, audit, judge, the two readings
   when they agree (`by`: online, audit, judge, both), with the words each number was read from. The command that
   wrote it is gone: no tool writes `data/quest_xp.json`, and every later change is a hand edit.
9. **Hand edits** after the fill:
   - **98313 For Further Study**: 1,300 XP (`by: "hand"`, the one ruling; its `why` gives the sources). Its saved and
     live pages show no rewards, but Blizzard's 2026-11-23 hotfix notes say the quest "now has rewards", and two 2026
     comments report "1300 XP and 3 silver" after it (one more reports 260 XP at level 31, which fits neither; the
     ruling notes it).
   - 5708 and 5709 from their two live readings, which finished after the fill.
   - The judge's doubt on 349 and 7497, which the fill had left out when the live reading took over, with what the
     live page showed.
   - A doubt on 5652 Hex of Weakness: no experience on its saved or live page, while the same Troll Priest quest from
     the other four trainers gives 210.

`tools/quest_xp_merge.py` only keeps the books: it checks the reading files, compares the two readings, and lays out
the doubt, judge and audit packets and the live-page lists. It never reads a number from a page and never writes the
table.

## Result (December 2026)

- **5,532 quests**: 4,803 give XP, 729 give none. Settled by (`by`): both readings 5,011, a judge 503, the live page
  12, the audit 5, a hand ruling 1. 137 carry a `doubt`, 77 of them quests the guide plans.
- **Against the XP the addon used before** (090582b, one count per quest):
  - 4,161 unchanged.
  - 653 differ by rounding only, at most 2% (335 to 340, 6,038 to 6,050): the old number was worked out from the
    page's hidden XP data, the hand reading takes the page's Gains line.
  - 694 had an estimate (the median XP of quests of the same level, when Wowhead gave none) and now give 0.
  - 22 had QuestieDB's Classic XP and now give 0: their Forever pages show no experience.
  - 84213 Rift Away (level 62, an elite quest for a group) loses the 10,550 XP the old extractor took from the page's
    hidden data: its Gains list only reputation.
  - 98313 For Further Study goes from 255 to 1,300 (the hand ruling).
- **Levels**: 653 quests change level. 5 of them give XP: the audited ones, above. The other 648 give none; 647 now
  take their page's level, and 91736, whose page gives none, QuestieDB's.
- **No-XP quests in the guide**: of the no-XP quests that pass the guide's other filters (66 Horde, 64 Alliance),
  the chain rule below keeps the 10 Horde and 12 Alliance ones a planned quest needs first, among them 734 and 777
  This Is Going to Be Hard, 1779 and 1781 The Tome of Divinity, 8303 Anachronos and 97074 Learning to Ride, and drops
  the rest. The guide plans 2,488 Horde and 2,776 Alliance quests.
- **The event rule**: `tools/build_questdb.py` leaves out a quest of level 60 or more that needs no level. The old
  build applied it before it knew the level of quests missing from Questie's XP table, so it planned 18 Horde and 17
  Alliance quests whose page gives level 60 and no level requirement. Those are the Ahn'Qiraj war-effort turn-ins,
  9415, 9416, 93161, 97029 and 98372 (mostly at level 4, for an estimated 250 or 300 XP) and Sign Me Up! (95816,
  95819). The rule now leaves them out. All give no XP except Sign Me Up!, 660 XP at level 60. Counted with its own
  flags, the old guide planned 2,562 Horde and 2,845 Alliance quests; `xp_changes.md` lists every change, quest by
  quest.

## The doubts

The pages agree with themselves; what the judges doubt is whether Wowhead's data is what WoW Forever gives. The main
kinds, each kept in the quest's `doubt` for a check in game:

- **The same quest for the other side, another class or race gives other XP**: 93089 / 94369 (Alliance, 90) against
  93090 / 93836 (Horde, 460) on Zephras Isle; 2947 / 2949 Return of the Ring (4,850 / 6,400); 1101 / 1102 (7,950 /
  8,500); 97173 / 97198 Blackmaw Magic (12,800 / 16,100, the money differs alike); the patch 1.60.1 Mokvar quests
  (84159, 84160 at 6,600 against 97411 at 13,200); the Horde Warsong Gulch first turn-ins (about half the Alliance
  ones); the Troll riding quests 96989 and 99218 (reputation only, the Dwarf and Gnome ones give 1,550 / 3,300).
- **XP out of line with the rest of a chain**: 2204 (1,650 between steps of 5,800 and 5,600), 93045, 1530, 1703.
- **Pages with no XP where one is expected**: the level-49 Warsong Gulch and Arathi Basin turn-ins, talk-to steps such
  as 1130, 2379, 7633, 9415, 9416, 78090.
- **Placeholder levels**: `Level: 60` with `Requires level 1` or `10` (95816, 95819, 98247, 98248, 98372, 93161, 97029):
  the addon used these levels before too.
- **2026 comments with another amount**: most are within a few percent of the page (3,900 / 4,017, 1,550 / 1,596,
  3,650 / 3,760: about 3% more, a personal XP bonus, not another quest XP) or fit a turn-in above the quest's level
  (98192: 2,900 of 3,600 is the 80% of a player six levels above). Larger ones: 2844 (one comment: no reward at all),
  95144 (140 against 290, no level given), 93604 (8,150 to 10,800, all before the quest was changed on 2026-11-17).

## Quests that give no XP

A quest with no XP is not planned for its own sake. `tools/build_nq.py` keeps it only while a quest the guide keeps
needs it first (a prerequisite: the first steps of a chain, a quest whose only reward is the next quest), through other
no-XP steps, and drops the rest; a breadcrumb with no XP is dropped, since its follow-up can be taken without it. The
router (`R.Usable` in `nq_src/Router.lua`) plans it for what it opens, valued at half the follow-up's XP.

## Adding or fixing an entry

Read the quest's Wowhead Forever page and edit its line in `data/quest_xp.json` by hand: `level`, `levelRead`, `xp`,
`from`, `read`, `by: "hand"` and a `why` (the page's words, or the 2026 comment with its date). A quest new to the
tables (a QuestieDB update, a hand fix that unhides one) stops `tools/build_questdb.py` with the list of quests to
read. No script fills or rewrites the table, and nothing is parsed from the pages. The saved pages still carry an
`XP data:` line from an older version of `tools/wowhead_extract.py`; nothing reads it.
