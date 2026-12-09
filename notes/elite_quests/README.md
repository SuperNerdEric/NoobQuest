# Elite quests: Blizzard's own tag, read by hand from every quest's Wowhead page

NoobQuest treats a quest as elite only when Blizzard marks it elite: the quest's Wowhead Forever page says
`Type: Elite` in its Quick facts. Nothing else makes a quest elite: not an elite kill target, not elite packs or a boss
near the objective or the quest giver, not a unique named monster. The list lives in **`data/elite_quests.json`** and
`tools/build_questdb.py` only copies it into the quest's `eliteTarget` flag (off by default: Settings "Include elite
quests"; Zone by zone takes them only once no other quest is left anywhere).

The other way is allowed: a Blizzard-elite quest may be **downgraded** to normal when judged safe (`downgrades`: quest
id -> the reason). The list starts empty; few quests are expected.

## How it was done (December 2026)

1. **Packets** (`scratch/elite/p###.txt`, 14 batches of 400 quests): for every quest in `data/questdb_A.json` +
   `questdb_H.json`, its saved page's title line and Quick facts line unchanged (the Type lives there). Nothing
   extracted or pre-filled.
2. **First reading** (`a###.jsonl`, `AGENT.md`): one agent per packet, reading it all with the Read tool, one line per
   quest: the words after `Type:` copied, or null.
3. **Second, blind reading** (`b###.jsonl`): another agent, the same packet, told to assume the first fell into every trap.
4. **Agreement**: 5545 quests, **0 disagreements**. 18 pages whose Quick facts are laid out one per line (pages read live)
   were marked `?` by both readers and read by hand: 13 Dungeon, 1 PvP, 4 no type; none Elite. 5707-5709 (`<NYI>`),
   92111 and 100282 have no saved page: not elite.

Result: **329 Elite** quests (also 555 Dungeon, 285 Raid, 133 PvP, 150 Daily, 1 World Event: not used here; dungeon
quests keep their own flag).
