# Quest data fixes: what the count readers found besides counts (December 2026)

While every quest's saved Wowhead Forever page was read by hand for its objective counts (`notes/quest_counts/`), the
readers also noted problems that are not counts: wrong ids, objectives our data lacks or has too many of, wrong item
sources, a wrong side or level, quests that are not in WoW Forever. This folder is how those were checked and fixed.

## How they were checked

1. The readers' notes were gathered into case packets (`scratch/fixes/c1.txt`-`c4.txt`, not kept): what was flagged,
   our built data, the QuestieDB entry, our local data for its ids, and the whole Wowhead Forever page.
2. Four readers checked every case against the page by hand (`READER.md`): `f1.jsonl`-`f4.jsonl`, one line per case:
   is it real, the fix in our ids, the quotes it rests on, how sure.
3. Every proposed fix was then re-read by hand against the page (and its siblings where the same mistake could recur),
   and checked online where the page could not settle it, keeping in mind that WoW Forever is not Classic: the page's
   quick facts, objective lines and pins are Forever's own data, comments from 2026 are from Forever, older ones from
   Classic. Two reader proposals were turned down that way (below).
4. Adversarial judges re-read every fix against the pages and the built data: `j1.jsonl`-`j4.jsonl` (`verdict`,
   `problems`, `evidence`). Nothing was judged wrong; every "partly" and every follow-up they raised was read again by
   hand and fixed, or answered below (98285, 98287, 1138).

Nothing was parsed or scraped from the pages to make a fix: every value was read by a person or a reading agent.

## Where the fixes live (all edited by hand only; no tool writes them)

| File | What | Key facts |
|---|---|---|
| `data/quest_fixes.json` | the quest itself | hidden (not in Forever), side, races, classes, questLevel, requiredLevel, xp, startedBy/finishedBy, exclusiveTo, requiredSourceItems, closedBy |
| `data/quest_objective_fixes.json` | where an objective comes from | mobs, exclude, talk, gather, objects, pickpocket, carried, fish, drop, replace, name |
| `data/quest_counts.json` | how many of each objective | every count hand-read; an objective added, swapped or dropped above takes its count in or out by hand |
| `data/quest_prereqs.json` | chain links QuestieDB lacks | preQuestSingle, breadcrumbs |
| `notes/wowhead_review/r###.txt`, `notes/quest_steps/*.txt` | step text, hints, item buttons | merged by `tools/merge_quest_steps.py` |

Every entry says why, with the page's own words. `tools/build_questdb.py` only copies these values over QuestieDB's,
and stops when a count is missing or left over, or when an entry has an unknown key or no "why".

## What was fixed

- **Not in WoW Forever** (left out of both factions): the Alterac Valley turn-ins 7361, 7362, 7363, 7366, 7381, 7382,
  7424 (Wowhead Forever has no page for them); Duke Hydraxis' whole chain 6804, 6805, 6821, 6822, 6823, 6824, 7486
  (2026 comments: he offers no quests yet); the Thorium Brotherhood's 7737 Gaining Acceptance and the Neutral-to-Friendly
  repeatables 7736, 8241, 8242 (2026 comments: not offered yet); 96027, 96028 (no giver, 2026 comments: removed); 2521
  and its repeatable 2522 (replaced by 93685 / 93686).
- **Side and level**: the whole Magram chain from 92841 Valley of Bones to 93196 Khan Jehn for both sides (2026
  comments: "alliance can get the quest and the chain"; QuestieDB had 92841 / 92846 Alliance-only and the rest
  Horde-only, so neither side could finish it) and from level 35; 84204 Saving the Best for Last given its giver Mokvar,
  Horde, 58+; 93686 Kum'isha's Endeavors given its ender (Kum'isha), the Alliance side its page shows, and To Serve
  Kum'isha (93685) before it.
- **Race and class**: the dwarf shaman's Call of Fire (94465-94467) for Dwarves only; Lord Valthalak's amulet chain
  versions limited to the classes their pages show (8962-8964, 8968, 8985, 8989, 8990); 8987 / 8988 shut by 8985
  instead of 8989.
- **Experience**: quests that give only reputation now give 0 XP at their real level instead of an estimate: the six
  Craftsman's Writs (94217-94219, 94260, 94316, 94319), 593, 619, 7838, 9268.
- **Objectives**: the Darkspear Islands Mark of Honor added to Concerted Efforts (8371, 8385) and For Great Honor (8367,
  8388); Flank of Meat to Test of
  Endurance (1150, from the Harpy Foodstuffs); Rotten Apple to Nathanos' Ruse (6146, carried); the Charger's Lost Soul
  and its ender to Justice and Retribution (97185, prerequisite 97184); the Ash of Asharell in the Cinder of Cynders'
  place in Three Kings of Flame (8961); the Stormwind Seasoning Herbs dropped from Seasoned Wolf Kabobs (90); the kill
  of Syriel Nightrain dropped from Camping 101: Herbalism (97968).
- **Item sources**: pickpocketed, not killed (2206, 2242, 2359); carried, not farmed or bought (7647, 97185, 4784,
  6146); fished (1141, at the spot 2026 comments give: 40.0,31.2, not the shore by Gubber); the right droppers (91777,
  94466, the eight Valthalak amulet pieces 8966-8969 and 8989-8992, the Magister's Mantle in 9018 / 84189 / 8953 /
  84181); not from a same-id object (658).
- **Drop rates**: an item one boss kill gives is planned as one kill, not the Classic drop data's diluted rate that
  planned 7-100 kills: the Valthalak amulet pieces from the summoned spirits, and Three Kings of Flame's Incendicite,
  Ember and Ash (8961). Smoldering Coal (4784) at 40%: comments put both coals at 2-15 kills, where 0.87% planned 200.
- **No fight**: the Camping 101 trainers (talk, not kill), the injured druids of 94489 (healed by clicking; the quest
  log line "Injured Druids healed"), the specimens of 93176 (caught with the kit's net, which each step's button uses).
- **Kill credit**: every credited NPC is listed now, not the first six (the whole Pyrewood Council of nine for 452, the
  seventh injured druid of 94489). Discipline (99134) is routed to the ten Deathguards around Executor Zygand in Brill
  (all 23 the page lists still count in game; with all of them its place moved to the Deathguard Veterans out west,
  among level 5-6 darkhounds). Objectives carry the quest log's line, which the addon matches progress by:
  "Deathguards motivated" (99134), "Aid Faerleia in killing the Pyrewood Council" (452).
- **Rogue chains**: turning in one of Seek out SI: 7, Road to Salvation, The Apple Falls closes the other two unless
  they are already in the log (2205 / 2218 / 2241), and the same for their follow-ups Snatch and Grab, Simple
  Subterfugin', Destiny Calls (2206 / 2238 / 2242); the 2359 chest needs about 70 Lockpicking.
- **Chains**: The Divination Scryer (97184, Horde paladin) after Blessed Arcanite Barding (97183), as its page series
  shows.

## Checked and left as they are

- **Proposals turned down after checking**: 94218's writ item stays 8951 (Forever names it Elixir of Defense; the reader
  proposed 3389); 92846 is not Horde-only (a 2026 comment on 92841: "This questline is available for aliance too").
- **The other writs' item names** (Catseye Draught, Lesser Troll's Blood Elixir, Draught of Water Breathing, Potion of
  Demon Slaying, Draught of Detect Demon) differ from our item names (Catseye Elixir 10592, 3388, 5996, 9224, 9233);
  Forever renamed some of these potions, and the writs are never routed (daily, no experience), so the ids stay.
- **84204**: the page's turn-in items are unnamed ids 226720 / 226723, not in our data; the Classic Beaststalker's Cap
  and Tunic (16677 / 16674) stand in for them.
- **1513 The Binding**: the page still says Dogran's Pendant (6626); one 2026 reply mentions a wooden figurine that is
  not in our data. The summoning-circle step is already in the notes.
- **96296 Fetid Corruption**: the growths you remove are object 651430, not in our data; our 651409 (the quest's start
  object, same name) stands at the same spot (48.5,56.3 vs the page's 48.7,56.6), so the route is right.
- **8240 A Bijou for Zanza** needs any one bijou, which our objectives cannot say (one of each instead), and its mapped
  dropper stands in Alterac Valley; it is a Zul'Gurub (dungeon) quest and not routed.
- **Race labels on the Zephras Isle chain** (Race: High Order Skyborne on 94484, 94489, 97968 and others) are not used:
  2026-11-18 Aindoros on 94484: "I am an Orc warrior, level 19. I managed to accept this quest."
- **1138 Fruit of the Sea**: the readers' second dropper (Encrusted Tide Crawler, 18-20) is already in QuestieDB; the
  route farms the Reef Crawlers (15-17) and leaves the tougher crawlers out, which is fine, so no fix.
- **5096, 434, 93685**: the flagged objectives are already in our data (93685 only lacks its zone).
- **98285 Camping 101: Engineering** (the Strange Hermit) stays Horde-only although its page says "Side: Both | Races:
  Orc, High Order Skyborne": QuestieDB splits the quest by faction (98285 Horde and Horde Skyborne; 97918 from
  Stormwind for the Alliance and Alliance Skyborne), and Wowhead's Skyborne labels on Zephras Isle are unreliable (the
  Hermit's 93159, 93160, 93172 say "Race: High Order Skyborne" but are open to all). A profession quest, never routed.
- **98287 Camping 101: Engineering** has no giver or ender on its page or in QuestieDB, so the addon already leaves it
  out; 97918 is the Stormwind one players get (Sprite Jumpsprocket ends both).
- **Level estimates**: quests without experience data get an estimated level and XP from the level median
  (`source: level-median-estimate`: 694 quests over both factions, 146 of them not repeatable, profession, event or
  removed quests); the ones the readers found are fixed above, the rest are not checked here. (Since December 2026
  nothing is estimated: every quest's level and XP are read by hand from its page, `notes/quest_xp/README.md`, and the
  `xp` entries of `data/quest_fixes.json` moved into that table.)
