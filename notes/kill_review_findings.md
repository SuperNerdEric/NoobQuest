# Hand review: quest objectives whose kill time / droppers are wrong

Every quest in data/questdb_H.json and questdb_A.json read by hand against its Wowhead Forever page
(wowhead/quests/<id>.txt). Classes:
- GATHER: item picked up from ground objects (maybe also drops); kill time should not be charged (monsters kept for danger)
- TALK: item handed over by friendly NPCs in dialogue: not a fight
- FAR: dropper far from the quest (other zone/continent, dungeon boss) that is not how anyone gets it: drop it

## Findings
- 771 Rite of Vision: Well Stone (4808) FAR Razorlash L48 elite (Maraudon boss); GATHER from Well Stone objects at Mulgore wells. Ambercorn also kills [[1,8]] (GATHER).
- 99141 Patience: three reports TALK (Deathguard Dillinger 1496, Deathguard Kristof 251001, Gordo 10666): dialogue option, Wowhead comment.
  (correction: Ambercorn's kills are the monsters standing by the objects: legit, keep)
- 92 Redridge Goulash: Crisp Spider Meat FAR Forest Lurker L10-11 (Loch Modan); the Redridge tarantulas are the source (comments: the spiders by the wood mill)
- 90 Seasoned Wolf Kabobs: Lean Wolf Flank FAR Ghostpaw Runner (Ashenvale); keep the Duskwood wolves
- 93 Dusky Crab Cakes: Gooey Spider Leg FAR Forest Moss Creeper (Hillsbrad), Wildthorn Stalker (Ashenvale); comments: any Duskwood spider
- 38 Westfall Stew: Murloc Eye FAR Greymist Seer, Greymist Coastrunner (Darkshore); keep the Westfall murlocs
- 418 Thelsamar Blood Sausages (Loch Modan): Boar Intestines FAR Young Goretusk (Westfall); Bear Meat FAR Thistle Bear, Rabid Thistle Bear (Darkshore)
- 555 Soothing Turtle Bisque (Hillsbrad): Turtle Meat FAR Sparkleshell Tortoise, Sparkleshell Borer (Thousand Needles); keep Snapjaw
- 621 Zanzil's Secret: Zanzil's Mixture BOGUS Yenniku (2530, one captive troll) chosen as the dropper; comments: Zanzil Zombie/Witch Doctor/Naga (1488-1491)
- 703 Barbecued Buzzard Wings (Badlands): Buzzard Wing FAR Young Mesa Buzzard (Arathi) and Dread Swoop (Desolace); Wowhead pins Starving Buzzard 2829, Buzzard 2830, Giant Buzzard 2831, Zaricotl 2931 in Badlands
- 812 Need for a Cure: Venomtail Antidote charged as kills of Kor'ghan (friendly Orgrimmar NPC); it is the reward of 813 handed over by Kor'ghan -> TALK
- 881 Echeyakee: npc 3475 has maxLevel 60 in our data (L16-60), so kills charged at L38 and fight level reads 60; Wowhead: level 16 summoned cat -> MOBLEVEL 16
- 969 Luck Be With You: Frostmaul Shards charged as 13 kills of Kashoch the Reaver (rare elite); Wowhead: shards are gathered from the canyon (object 175324, 41 spawns), giants only sometimes carry them -> GATHER (keep mobs for danger)
- 1485 Vile Familiars (warlock): Vile Familiar Head charged 124 kills for 6 (rate diluted, class-only drop); Wowhead comments: 50-100% drop -> RATE ~60
- 1654 The Test of Righteousness (paladin): Jordan's Refined Ore Shipment charged as kills of Bailor Stonehand (friendly, hands it over after 1655) and Purified Kor Gem as kills of Thundris Windweaver (friendly, purifies the gem) -> TALK both
- 1858 The Shattered Hand (rogue): Tazan's Key charged 100 kills of Gamon (friendly, Orgrimmar inn); comments: pickpocket him -> TALK (no kill)

## Kill/item counts (code bug, not data)
count_for() reads counts from the objective text and (a) lets a number inside the gap count ("8 Thornweavers and 3 Hunters" -> Hunters 8),
(b) stops at "Co." ("14 Venture Co. Workers" -> default 8), (c) misses irregular plurals (Hooves, Teeth, Harpies) -> default 1/8.
Seen: 764, 827, 759, 871, 985, 1016, 1057, 1062, 1068, 1071, 1168, 1516, 1690, 1842. Fix: take the counts from the Wowhead page's "Name (N)" lines.
- 2278 The Platinum Discs: "Learn what lore the stone watcher has" is a kill of Lore Keeper of Norgannon L60 (friendly) -> fight level 60; it is a conversation -> TALK
- 2460 The Shattered Salute (rogue): emote on Shenthul L60 (friendly, Orgrimmar) counted as a kill -> TALK
- 2744 The Demon Hunter: conversation with Loramus Thalipedes L60 (friendly) counted as a kill -> TALK
- more count-bug cases: 2118 (capture 1 bear -> 8), 2500, 2581-2604 (x1 for 3/2/10)
- more conversations/emotes/waits counted as kills of a friendly NPC (fight level = NPC level) -> TALK:
  2755 Orokk Omosh L45 (dance), 2765 Galvan the Ancient L60, 2784 + 2801 Fallen Hero of the Horde L60 (listen to story),
  2843 Scooty L30 (wait for calibration), 2954 Stone Watcher of Norgannon L60, 2992 Thadius Grimshade L50 (wait for ritual)
  3141 Loramus Thalipedes L60 (story), 3321 Trenton Lighthammer L55 (watch), 3377 Zamael Lunthistle L50 (story),
  3441 + 3453 Kalaran Windblade L55 elite (story / wait), 3625 Galvan the Ancient L60 (wait), 3702 Royal Historian Archesonus L50 (story)
- 3449 Arcane Runes: Standard Issue Flare Gun charged as kills of Xiggs Fuselighter (friendly, Ironforge; he hands it out via 3451) -> TALK
- more count-bug cases: 3505 (x10 for 6), 3520, 3602 (x1 for 20), 3701 (x1 for 12)
- 3909 + 3912: Videre Elixir charged as kills of Gregan Brewspewer (friendly, Feralas; he brews it via 4041) -> TALK
- 4022 A Taste of Flame: "Proof Presented" killcredit on Cyrus Therepentous L55 elite (friendly) -> TALK (marks quest elite otherwise)
- 4185 The True Masters: Lady Katrana Prestor L62 (friendly, Stormwind; conversation) -> TALK
- 4224 The True Masters: Ragged John L57 (friendly; story) -> TALK
- checked OK: 4244 Mithril Casing (Clunk/7:XT are real, rare), 4283 Blackrock Medallion (worgs are real droppers), 1107, 1136, 1258, 1364, 1373
- 4784 (warlock): Fine Gold Thread charged as kills of Xizk Goodstitch (friendly, STV; he hands it over via 4785) -> TALK
- 4786, 4964, 4975 (warlock, L38-40): "wait for Menara Voidrender" counted as a kill of her at L50 (friendly) -> TALK
- count bug: 4971 (x10 for 15)
- 5126 Lorax's Tale: Lorax L61 (friendly; listen) -> TALK
- 5163 Are We There, Yeti?: scare Legacki L57 / Sprinkle L30 / Quixxil L53 (friendly NPCs, use the yeti on them) -> TALK
- 5211 Defenders of Darrowshire: free 15 Darrowshire Spirits L57 (friendly ghosts, you talk to them) -> TALK
- 5386 Catch of the Day: Bloodbelly Fish come from Jinar'Zillen (friendly, trade shellfish) -> TALK (no kills)
- 5621/5624/5625/5648/5650 priest Garments: heal+fortify friendly NPC L7 -> TALK
- 5727 Hidden Enemies: gauge Neeru Fireblade L37 (friendly, quest 12) -> TALK
- 5742 Redemption: listen to Tirion L61 elite (friendly) -> TALK
- 5721 Battle of Darrowshire: speak with Joseph Redpath L60 (friendly) -> TALK
- 5929/5930 Great Bear Spirit L60 (friendly, druid 10) -> TALK
- count bug: 5542 (Plaguehound 20->5, Frenzied 20->5), 5581 (portal guardian 8 -> 6 portals), 6004 (Scarlet Mage 8->2), 6042 (Monstrous 20->10), 6061/6062/6063 (tame 8->1)
- OK: 6001/6002 Lunaclaw is a real fight; 5441 Lazy Peon / 6041 Scourge Structure are low-level clicks, harmless
- 6571 Warsong Supplies: Saw Blades from Pixel L34 (friendly vendor, via 6581 Blunderbuss trade; quest 27) -> TALK Pixel
- 6627/6628 Test of Lore: answer Braug Dimspirit / Parqual Fintallas L35 (friendly, quest 30) -> TALK
- count bug: 6064/6082/6083/6084/6085/6087/6088/6101/6102 (tame 8->1), 6282 (Bloodfury Harpy 8->7)
- OK: 6128 Lost Barrens Kodo is a real Kodo Horn source (Wowhead pins); 6124/6129 curing sickly animals harmless low level; 6395 Samuel Fipps hostile; 6584 Chronalis real kill
- 6981 The Glowing Shard: speak with Sputtervalve L15 (friendly) -> TALK
- 7321 Soothing Turtle Bisque: Wowhead pins only Snapjaw (Hillsbrad); FAR Sparkleshell Tortoise/Borer (Thousand Needles), same as 555
- count bug: 7028 (carvings 15->25), 7029/7041 (Noxxious Scion 1->8)
- left alone (dungeon, not above quest level): 7201 Essence of the Elements only lists Overmaster Pyron at ~2% (491 kills); real sources are BRD golems
- left alone: AV / PvP quests (7001, 7027, 7081-7124, 7301/7302 triggers), class epics (7563, 7581, 7582, 7628 low drop rates are real), 7636 disguised demons are real fights
- 7842 Another Message to the Wildhammer: FAR Wild Gryphon 2347, Granistad 2473, Kurdros 2474 (all Hillsbrad); Wowhead pins Hinterlands Razorbeaks + Witherbark Hideskinner
- count bug: 7828 (Silvermane Stalker/Howler 10->15)
- left alone: cloth donations, ZG/AQ rep turn-ins, Darkmoon decks
- 8256 The Ichor of Undeath: FAR Zanzil Zombie / Zanzil Hunter (Stranglethorn); Wowhead pins Azshara Highborne undead (6116, 6117, 6118, 7864)
- 8286 What Tomorrow Brings: discover Anachronos L61 boss (friendly) -> TALK
- 8304 Dearest Natalia: question Frankal Stonebridge / Rutgar Glyphshaper L60 (friendly) -> TALK
- count bug: 8153 (Perfect Courser Antler 1->2)
- left alone: ZG/AB/AV rep and PvP, class quests with low but real rates (8251, 8252, 8255)
- 8410/8411 shaman Elemental Mastery: Elemental Air picked The Windreaver (rare-elite L60, Silithus) for a L52 quest; any air elemental drops it (Wowhead comments: Arathi circles of binding) -> FAR The Windreaver
- count bug: 8412 (Bloodshot Spider Eye / Thick Black Claw 1->8), 8413/8418/8425 (voodoo feathers 1->2 each), 8422 (6->2 each), 8424 (Shadowsworn Adept 8->20, Cultist 8->10, Thug 8->20)
- left alone: battleground mark turn-ins, Silithus raid-prep rep quests, 8421 low rates real
- 8505/8506/8582/8583 War Effort Purple Lotus: FAR Razorlash (Maraudon elite), same as 771 (herb, GATHER-like; objects stay)
- left alone: AQ war effort turn-ins, AQ/ZG raid gear, 8586 Deeprock Salt (Elemental Slave drop is real)
- 65597/65603/65604 The Binding (warlock incubus): Summoned Incubus count 8 -> 1 (Wowhead "slain (1)")
- 76160 Stalk With The Earthmother: Windfury Cone 1 -> 8
- 9260-9265 Investigate the Scourge of X: Dim Necrotic Stone 1 -> 3 (invasion event)
- 81790 Materials of Significance: Fiery Infernal Core 1 -> 3
- 82084 A Lesson in Literacy: Zukk'ash Resin 1 -> 5, Farraki Papyrus 1 -> 8
- OK checked: 79677 Hybrid Haunch from Hillsbrad Wild Gryphon is real (Wowhead pins + comments); 79363 Enchanter (2) vs text 7 ambiguous, left; 9364 Polymorph Clone L10 harmless; Naxx/T0.5/AQ/invasion rune quests not routed
- 91569 Blue Gold: FAR Evin Schmidtt (Tirisfal) + Lumina Windsinger (Silverpine) L20 vendors; Wowhead source is Blood Elf Arcanist 246920 Azshara -> use that mob
- 91209 Continue Your Training: TALK Shari Stilwell (L16 on L4 quest)
- 91208 Coming to Terms: TALK Frightened Paladin
- 91294 Touring the Grounds: TALK Hilda L55, Jorin L55, Ander L20, Danitha L61 elite (L11 quest)
- 91770 Bark Bite: TALK Fraxinus L60 elite (apply poultice, L56 quest)
- 86574 Stonetalon Supply Run: bundle 1 -> 6
- 86577 A Sampling of Putrescence: wolf organs 8 -> 10
- 86585 Banner of the Fallen: Headsplitter 8 -> 1
- 86926 Felfire Burn: Fel Mote 5 -> 1
- 91772 Shhh! We're Hunting Kobolds: Kobold Tracks 1 -> 6
- Left: 84211 "(Provided) (5)" unclear; 91564 Mithril Casing / 90854 Rugged Armor Kit are crafted items (profession policy)
- 91920 Wild Eyes (Silverpine): FAR Darkshore Greymist + Westfall murlocs; Wowhead source Vile Fin 1767/1768/1908/1909/1957/1958 -> use those
- 92110 My First Real Potion (Westfall): FAR drop Darkshore Greymist Seer/Coastrunner, keep Westfall murlocs
- 92553 Restocking the Larders (Zephras L6): FAR Teldrassil owls/Mulgore swoop/Darkshore+Barrens striders (L11-13); Wowhead: Zephras Hippogryphs (eggs) + Galestrider 251661 (meat)
- 92147 Highfeather Helper: Wormwing Pinfeather 1 -> 18
- 92064 Tree Free: Tree Branch is a thing to break, L60 "mob", count 8 -> TALK/no fight
- TALK: 92514 Illaya L20 + Coriella L10 (L6 quest); 92595 Illaya; 92596 Rathiril L20; 92640 Valennia L20 + Ayessa/Elaadrin L9999 elite; 92708/92709 Ayessa/Elaadrin L9999; 92679 + 92693 Aamelia/Alvarion (Ferauu stays a fight); 92643 Dead Cultist; 92434 Image of Archmage Modera L60 (L34 quest)
- Counts: 92867 Ground to Keep 1/1/1/1 -> 5/3/6/3; 92846 Outcast Necromancer 8 -> 6; 93066 Bristleback 8/8/8 -> 4/6/6; 93160 Zephyrseed 1 -> 8; 93362 Rose/Tulip/Marigold 8/8/8 -> 4/4/20; 93407 Thorn Seed 1 -> 18; 93459 Ears 1 -> 5; 93617 Predatory Hyjal Stag 1 -> 6
- TALK: 92947 Hyusaa Quickbreeze (report); 93065 Valennia; 93159 Strange Hermit; 93461 Rathiril L20 + Coriella; 92849 Fillion Flamebreeze; 93404 Woodwyrd L60 elite (extinguish with vial, L49 quest)
- Left: 92844/92873 "426 bones" odd Wowhead text; 93176 L1 critters across zones are real; 93196 Khan Jehn resurrect same level
- TALK: 93737 Riaani Nightwind L12; 93739 Exploring the Horde: Nazgrel L62 (+ instructions item), Vol'jin, Cairne, Sylvanas bosses on L13 quest; 93963 Exploring the Alliance: Randal Emerson L40 (+ instructions item), Mekkatorque, Magni, Tyrande; 93836 Talaanis Shadowsong; 93926 Peacekeeper Vaaniel
- Counts: 93833 Intact Owl Body 1 -> 5; 94013 Taming the Beast Vuldren Alpha 8 -> 1
- Left: Craftsman's Writ (profession); 93746 confront Belathaan L10 may be a fight
- 94466 Call of Fire (Alliance, Loch Modan): FAR Fire Tar from Barrens Razormane (kills 68!); Wowhead: Stonesplinter Seer 1166 + Tunnel Rat Geomancer 1174 -> use those. Reagent Pouch left (Wowhead also pins Durotar)
- TALK: 94369 + 94568 Talaanis; 94414 Halaan Hawk-Eye L10 (L2 quest); 94481 feed Rog'mar Trainees; 94748 rescue Rog'mar Scouts (+ Twilight Key 1 -> 5)
- Counts: 94638 Ur'endra 8 -> 1; 94792/94863/94864 Taming the Beast 8 -> 1
- OK: 94502 Corrupt Minor Manifestation also spawns in Westfall; 94727/94489/94897 harmless low-level friendlies
- Counts: 94978/94979 Taming the Beast 8 -> 1; 95027 Hyjal Owl Feather 1 -> 9; 95107 Chieftain Deeproar 8 -> 1; 95379 Brashann Grimdark 8 -> 1; 95426 Rog'mar Supply Crate 1 -> 8; 95319 Pristine Fel-Slime Crystal 8 -> 1
- TALK: 95034 Lumina Windsinger; 95125 Ott L32 (watch, L25 quest); 95321 confront Tazzik; 95432 recruit Ogre Miners; 95511 inspect riding sabers
- OK: 95036 Whitestone Oak Lumber really from Deadmines goblins; 95042 Kor Gem really from Blackfathom naga; 95162 Chunk of Boar Meat is generic boar meat (low-level boars, comments say buy/Durotar) left
- Left: all "Camping 101" profession trainer quests (profession-gated, policy). TALK: 96082 bandage Wounded Soldiers; 96204 escort Lumina; 96241 extract toxin from Gnawed Corpses
- Counts: 96028 Plains Prowler 8 -> 10; 96137 Black Ravager 10 -> 7; 96296 Corrupted Growth 1 -> 6
- Left: Excavation Site / Drowned City / Shaper's Terrace / Alcaz Prison mobs have no levels and no kill time (dungeon-like), counts there don't matter
- TALK: 96392 Earthseer Farsen; cooking trainers 96626 Tomas, 96629 Gremlock, 96634 Zarrin L13, 96646 Zerril L20, 96655 Cook Torka, 96658 William Pickman, 96661 Pyall; riding trainers 97018 Ultham, 97074 Jartsam L45, 97170 Randal Hunter; "inspect your first mount" 96982, 96989, 96994, 96996, 96997, 97017, 97045, 97046, 97171
- Counts: 96390 Dark Iron Spy 8 -> 10; 96779 Lord Tomas 8 -> 1
- TALK: riding trainers 97188 Binjy, 97194 Kildar, 97200 Xar'Ti, 97203 Velma, 97204 Kar Stormsinger, 97205 Genn Fairweather; 97446 inspect kodos
- Counts: 97250 Encroaching Soldier 1 -> 2; 97265 Hatefury x5 types 8 -> 2; 97284 Burning Blade x4 types 8 -> 4; 97386 Mosh'Ogg x4 types 1 -> 3
- TALK: 98067 Eyes of the Sentinels: 4 "Credit" L60 kill-credit dummies on a L11 quest (placing owls); 98166 inspect horses; 98319 find Mountaineer Cornelius
- Counts: 98070 Screeching Harpy 8 -> 5
- TALK: 99134 Discipline (punish friendly Deathguards L22+); Swift as the Wind riding trainers 99201-99209; An Epic Ride inspect mounts 99210-99218; 99326 Your First Horse; 99411 Kyle fed (use item on friendly pup)
- Counts: 98476 Mote of Unstable Magic 1 -> 5; 99108 Novice Warrior 8 -> 3; 99127 Half-Eaten Fish 1 -> 7; 99128 Murloc Streamrunner 7 -> 4
- Left: Darkspear Islands PvP marks/battles (policy); cloth donations 99191-99200 (rep turn-ins, odd object sources but no fight data worth trusting); 99187 no-level mob

## Applied (data/quest_objective_fixes.json, tools/build_questdb.py)
- Counts: no longer here. Every count now lives in data/quest_counts.json, read by hand from each quest's Wowhead page
  (notes/quest_counts/README.md); there is no count parser and the fixes file holds no counts (see "Counts" below).
- Exclusions turned into explicit dropper lists where the remaining list still held far-away mobs: 92 Crisp Spider Meat
  (Redridge tarantulas 442/505/271898), 38 + 92110 Murloc Eye (the Westfall murlocs; every Greymist one is Darkshore),
  7842 Long Elegant Feather (Hinterlands Razorbeaks + Witherbark Hideskinner; Frayfeather is Feralas).
- TALK objectives keep their NPCs as talkTo (where to go) with no kills and no fight; GATHER (969) keeps its monsters in
  the fight levels (danger) but the step is the ground objects.

## Counts: no more guessing (every count of 1 or 8 read by hand)
Superseded (2026-12-04): the Wowhead-line parser that came after the prose regex is gone too. Every count of every
quest is now read by hand from its Wowhead page (two blind readings, a judge where they differ, an audit where the count
changed) and kept in data/quest_counts.json; tools/build_questdb.py only copies it and stops when one is missing
(notes/quest_counts/README.md). A wrong count is fixed by reading the page and editing that table. What follows is the
history of the earlier fixes.

The prose regex that guessed counts (`count_for`, "no number: 8, or 1 for a named NPC") is gone. A count was the
game's own objective line on the Wowhead page ("X slain (N)", "X (N)"); with no line for the objective it was 1.
All 3440 objectives with a count of 1 or 8 were read against their pages. Wrong ones, set by hand then:
- Objective named differently from the Wowhead line: 1581 Elixir of Lion's Strength 6 ("Elixir of Minor Strength");
  2681 Servants of Razelikh 9 / Grol 3 / Allistarj 3 / Sevine 3 (all were 8); 4735 Rookery Egg 8 ("Collected Dragon
  Egg"); 7724 Greater Lava Spider 20 ("Searing Lava Spider"); 9205 Plated Armorfish 30, 89228 + 91610 Winter Squid 10
  ("Raw ..."); 93949 Skyhopper 8 ("Enchanted Skyhopper Exterminated")
- "freed / cured / awoken / rescued / destroyed (N)" lines: 5211 Darrowshire Spirit 15, 5282 Restless Soul 15,
  5441 Lazy Peon 5, 5561 Kodos Tamed 5 (was 1), 6041 Scourge Structure 8, 6124 Sickly Deer 10, 6129 Sickly Gazelle 10,
  6661 Deeprun Rat 5, 90902 Injured Deathguard 5, 92465 Roiling Winds 6, 92840 Windstone Formation 6 (was 1),
  93058 Gelkis Captive 5, 93172 Wind Hollow 10, 94411 High Order Apprentice 6, 94413 Windshaper Novice Seer 6,
  94481 Rog'mar Trainee fed 8, 94748 Rog'mar Scout 5, 95432 Ogre Miner 5 (was 1), 95602 Twilight Ritual Circle 5,
  95955 Freshwater Crocolisk 10, 96082 Wounded Soldier 3, 98386 Tarantula Egg 6, 98389 Webbed Forsaken 6 (was 1)
- "(Provided)" lines the parser skips: 84211 Patch Hampler 5, 86613 Excavation Tools 6, 95195 Bloodied Insignia 10
- Ingredient: 8317 Sandworm Meat 10 (10 Smoked Desert Dumplings, one meat each)
- Now right by the default 1 (the guess said 8 or 7): 4966 Galak Assassin, 7001/7027 Empty Stables, 7081/7082 AV
  graveyard, 92064 Tree Branch, 94489 Find Jorel Windsinger
- Left at 1, page does not say: 91753 Crude Wax Effigy (residue per disenchant), 95951 Wood Bundle (bundles per spear)
- Not a count problem, left: the "Camping 101" profession quests list their friendly trainer as a mob to kill
The fixes file's "*" entry and an objective's own entry now both apply (own keys win), so a quest can be all-talk; its
counts come from data/quest_counts.json.
- 654 Tanaris Field Sampling: the three Untested Samples read "(999)" on Wowhead (the carry cap, not the goal: 8
  Acceptable of each). Forever comments: every kill drops one, ~1 in 3 tests good; set 24 kills each at 100%.
