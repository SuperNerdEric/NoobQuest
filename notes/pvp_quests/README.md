# PvP quests: read by hand from every quest's Wowhead page

NoobQuest never routes a PvP quest. Which quests are PvP is decided by reading each quest's saved Wowhead Forever page
(`wowhead/quests/<id>.txt`) by hand, not by a pattern: the result lives in **`data/pvp_quests.json`** and
`tools/build_questdb.py` only copies it into the quest's `pvp` flag (the build drops flagged quests like removed and
event quests).

## What counts as PvP

A quest is PvP when a player cannot finish it, or cannot even pick it up, without PvP:

- it is given, done or turned in **inside a battleground** (Alterac Valley, Warsong Gulch, Arathi Basin, Darkspear
  Islands or any other battleground), including the battlegrounds' supply, care-package and reputation quests;
- it asks for **battleground items**: Marks of Honor, AV/WSG/AB tokens, anything only earned in a battleground;
- it asks for **honor or honorable kills**, killing enemy players, or a **world PvP** objective (capturing or
  holding a tower or banner against the other faction);
- it needs a **standing that only PvP gives** (Stormpike Guard, Frostwolf Clan, Silverwing Sentinels, Warsong
  Outriders, League of Arathor, The Defilers and the like) to be offered.

Not PvP: a quest that only *rewards* reputation with a PvP faction, mentions the war with the other faction in its
story, is given by a soldier, or has you kill NPCs of the other faction (Alliance guards, Horde grunts). Wowhead's
"Type: PvP" in Quick facts is a hint, not the decision: decide from what the quest asks.

## How it was done

1. **Packets** (`tools/pvp_packets.py` -> `scratch/pvp/p###.txt`, 51 batches of about 200 KB): every quest in
   `data/questdb_A.json` + `questdb_H.json` with its Wowhead page unchanged up to the comments (the page's own text
   says what the quest asks; comments are left out). Nothing is extracted or pre-filled. Quests 5707, 5708, 5709
   (`<NYI>` Flirting With Darkness) and 92111 (Of Friend and Fur) have no saved page.
2. **First reading** (`a###.jsonl`, `AGENT.md`): one agent per packet reads it all with the Read tool, no scripts, no
   search, and writes one line per quest.
3. **Second, blind reading** (`b###.jsonl`): a different agent reads the same packet without seeing the first
   reading, told to assume the first reader fell into every trap.
4. **Judging**: every quest where the readings differ is settled from the words on the page.
5. **Check against the old pattern**: every quest the old build-time pattern flagged (battleground zone, or
   "Mark of Honor / battleground / honorable kill / AV / WSG / AB" in the objectives) was compared with the hand list.

## Result (December 2026)

5528 quests read twice (51 packets x 2 readers), 7 disagreements judged from the page (`judged.json`):

- PvP: 7241 / 7261 (the Alterac Valley enlistment quests: a talk to the battleground's warmaster outside the tunnel,
  filed PvP by Wowhead, whose only purpose is joining the battleground) and 7838 (Arena Grandmaster: Gurubashi Arena
  trinkets, won in the free-for-all arena).
- Not PvP: 8507 / 8508 (Field Duty: the PvP line is a warning), 97270 (Brawl at the Maul: the fights are monsters),
  99108 (Sparring Match: NPC novices count).

**169 PvP quests** in `data/pvp_quests.json`. Against the old pattern: it flagged nothing the hand reading did not,
and missed 7: 9664 / 9665 (Eastern Plaguelands tower captures) and 98919 (Conquering the Island), which nothing
else kept off the route, plus 9419 / 9422 (Scouring the Desert, already an event), 96912 (Field of Honor: Week 1,
win 10 duels) and 7838.

`tools/pvp_merge.py` rebuilds `data/pvp_quests.json` from the readings: it checks both readers covered every quest
and stops on any disagreement not in `judged.json`.
