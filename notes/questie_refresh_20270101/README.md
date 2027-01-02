# QuestieDB refresh, 2027-01-01 (v1.1.20, Questie 12.23.1)

`data/quests|npcs|objects|items.json` and `data/questie_runtime.json` re-extracted from the installed addons. The last
refresh was 2026-12-08.

## How the changes were read

1. Everything that differs between the old and the new data was listed, unjudged: 2,090 quests, 3,383 NPCs, 2,216
   objects, 2,198 items, 1,210 runtime rules (2.3 MB of text, 22 packets, not kept).
2. 18 agents read every line of the packets by hand and checked doubtful changes against the saved Wowhead Forever
   pages. Findings: one `.jsonl` per packet here (`rec`, `what`, `why`, `fix`, `sure`); the last line says what was read.
3. 62 quests with new objectives or no XP entry were read twice blind (`counts_saved_a|b.jsonl`): every number agrees.
4. Each finding was decided by hand against the data before it was written into a table. Not every finding held: 1086,
   1273, 590 and 273 did not lose their objective (it is listed; Questie only dropped a duplicate place).

## Fixed in our tools

- `tools/qdb_extract.py`: rows with only their first fields set are packed as an array; they were read as empty. 3,618
  NPCs, objects and items had no name (1,890 NPCs, 1,723 objects, 5 items of the old data too).
- `tools/questie_runtime.py`: reads Questie's Forever content phases (quests of unreleased raids are hidden), all three
  per-faction quest correction files instead of one, and the real race / class / faction numbers.
- `tools/dungeons.py`: The Shaper's Terrace quests moved to area 16667; placeholder level 9999 bosses, credit markers and
  Season of Discovery raid monsters are no dungeon monsters (they put Gnomeregan's average monster level at 668).
- `tools/build_questdb.py`: a quest for some races of both sides keeps its races (Praise 93551 / 92102); a stub
  without giver and ender needs no XP entry; drop rates read for quests of a later content phase are kept.
- `nq_src/Router.lua`: an Attunement/Chain includes the quest that must be in the log first (Horde Onyxia: Blood and
  Thunder 98325 before Warlord's Command 4903, page 98325, comment 2026-11-17 Deags).
- `data/entity_fixes.json` (new, `tools/qdb.py`): NPC reactions Questie lost, object places it has wrong.

## Decided against

- Reputation: Wildhammer Clan (471) missing from 2990-2992, 3843, 4297, 4298; a flat 5 on six quests; writs 100 above
  their pages. Nothing we plan is gated by these factions.
- 93551 / 92102 Praise: our old side fixes misread the race masks. The split is by home continent: Night Elves go with
  the Horde races (92102), Undead with the Alliance ones (93551).
- Barkskin Cub (249779) and Venomhide Ravasaur (269206) lost their friendliness too; nothing says which is right.

## Still open

- Wowhead refused pages after seven (403), so 43 new quests are `"from": "unread"` in `data/quest_xp.json` (no XP, so
  never planned for their own sake); the counts of those with objectives come from QuestieDB's quest log text (`"by":
  "log text"`). 42 need level 60, are PvP or are deliveries of level 60; **7741 Praise from the Emerald Circle** (level
  52+, after 5128) is the one a levelling player meets. Read them when Wowhead allows.
- 5634-5637 Desperate Prayer: text says Rohan, ender is Laurena. 84318: Orthas (228619) probably starts it near
  Eastern Plaguelands 23.9,73.2. 84213: the Mech Arm's Tirisfal place is missing.
- Craftsman's Writs (94004, 94212-94360) lost QuestieDB's repeatable flag though their pages say 'Type: Daily'. They
  give no XP, so none is planned.
- 1920 / 1960: the coffers' per-faction places (legacy/classicObjectFixes.lua) are not loaded.
