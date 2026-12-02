# A quests: Feralas (357) — 91 quests

## 3567 To the Top  [ql 25 req 25] xp=None REPEAT
- start: Marli Wishrunner(npc 7773) @ Feralas 45.8,16.5
- end: Marli Wishrunner @ Feralas 45.8,16.5

## 98155 Pristine Pesterhide Pelts  [ql 29 req 24] xp=2350 
- start: Kristy Grant(npc 11826) @ Feralas 89.4,46.0
- end: Kristy Grant @ Feralas 89.4,46.0
- obj: Bring 5 Pristine Pesterhide Pelts to Kristy Grant.
  - drop:Pristine Pesterhide Pelt: Pesterhide Snarler L28-29 normal @ Thousand Needles 43.7,40.8
- chain: nextQuestInChain=98156

## 98156 Packaged Pristine Pelts  [ql 29 req 24] xp=2350 
- start: Kristy Grant(npc 11826) @ Feralas 89.4,46.0
- end: Kimberly Grant @ Stormwind City 37.8,64.8
- obj: Bring the Package of Pristine Pelts to Kimberly Grant.
- chain: preQuestSingle=[98155]

## 1101 The Crone of the Kraul  [ql 34 req 29] xp=3350 DUNGEON ELITE
- start: Falfindel Waywarder(npc 4048) @ Feralas 89.6,46.6
- end: Falfindel Waywarder @ Feralas 89.6,46.6
- obj: Bring Razorflank's Medallion to Falfindel Waywarder in Thalanaar.
  - drop:Razorflank's Medallion: Charlga Razorflank L33-33 elite @ ?
- chain: preQuestSingle=[1100]

## 95599 The Old Key  [ql 42 req 35] xp=3450 
- start: 
- end: Old Chest @ Feralas 79.2,49.4
- obj: Find the old chest that the key belongs to nearby in Feralas.

## 92858 WANTED: Ohk'zi  [ql 43 req 39] xp=4450 ELITE
- start: WANTED!(object 581918) @ Feralas 31.1,43.8
- end: Latronicus Moonspear @ Feralas 30.4,46.2
- obj: Bring the Staff of Ohk'zi to Latronicus Moonspear at Feathermoon Stronghold.
  - drop:Staff of Ohk'zi: Ohk'zi L43-43 elite @ Feralas 74.8,26.3

## 2866 The Ruins of Solarsal  [ql 43 req 40] xp=2700 
- start: Shandris Feathermoon(npc 3936) @ Feralas 30.3,46.2
- end: Solarsal Gazebo @ Feralas 26.3,52.3
- obj: Explore the Ruins of Solarsal and investigate the presence of the naga there.
- chain: nextQuestInChain=2867

## 2867 Return to Feathermoon Stronghold  [ql 43 req 40] xp=1800 
- start: Solarsal Gazebo(object 142179) @ Feralas 26.3,52.3
- end: Shandris Feathermoon @ Feralas 30.3,46.2
- obj: Return to Shandris Feathermoon in the Feathermoon Stronghold and report your findings.
- chain: preQuestSingle=[2866] nextQuestInChain=3130

## 2869 Against the Hatecrest  [ql 43 req 40] xp=2700 
- start: Latronicus Moonspear(npc 7877) @ Feralas 30.4,46.2
- end: Latronicus Moonspear @ Feralas 30.4,46.2
- obj: Bring 10 Hatecrest Naga Scales to Latronicus Moonspear in Feathermoon Stronghold.
  - drop:Hatecrest Naga Scale: Hatecrest Warrior L42-43 normal @ Feralas 28.8,53.5
  - drop:Hatecrest Naga Scale: Hatecrest Wave Rider L41-42 normal @ Feralas 28.5,55.1
  - drop:Hatecrest Naga Scale: Hatecrest Serpent Guard L44-45 normal @ Feralas 26.8,69.1
  - drop:Hatecrest Naga Scale: Hatecrest Myrmidon L43-44 normal @ Feralas 25.6,63.5
  - drop:Hatecrest Naga Scale: Hatecrest Screamer L41-42 normal @ Feralas 28.4,53.6
  - drop:Hatecrest Naga Scale: Hatecrest Sorceress L43-44 normal @ Feralas 26.4,67.6
  - drop:Hatecrest Naga Scale: Hatecrest Siren L42-43 normal @ Feralas 30.2,55.8
  - drop:Hatecrest Naga Scale: Lady Szallah L46-46 rare @ Feralas 28.2,67.6
- chain: preQuestSingle=[3130] nextQuestInChain=2870

## 3130 Against the Hatecrest  [ql 43 req 40] xp=360 
- start: Shandris Feathermoon(npc 3936) @ Feralas 30.3,46.2
- end: Latronicus Moonspear @ Feralas 30.4,46.2
- obj: Report to Latronicus Moonspear in Feathermoon Stronghold.
- chain: preQuestSingle=[2867] nextQuestInChain=2869

## 4124 The Missing Courier  [ql 43 req 40] xp=360 
- start: Latronicus Moonspear(npc 7877) @ Feralas 30.4,46.2
- end: Ginro Hearthkindle @ Feralas 31.9,45.1
- obj: Speak with Ginro Hearthkindle in Feathermoon Stronghold.
- chain: nextQuestInChain=4125

## 4125 The Missing Courier  [ql 43 req 40] xp=2700 
- start: Ginro Hearthkindle(npc 7880) @ Feralas 31.9,45.1
- end: Wrecked Row Boat @ Feralas 45.4,65.0
- obj: Locate the courier's boat somewhere along the coast of Feralas.
- chain: preQuestSingle=[4124] nextQuestInChain=4127

## 2982 The High Wilderness  [ql 44 req 39] xp=3750 
- start: Angelas Moonbreeze(npc 7900) @ Feralas 31.8,45.6
- end: Angelas Moonbreeze @ Feralas 31.8,45.6
- obj: Angelas Moonbreeze wants you to kill 8 Gordunni Warlocks, 8 Gordunni Shaman, and 8 Gordunni Brutes.
  - kill: Gordunni Warlock L43-44 normal @ Feralas 59.8,64.7
  - kill: Gordunni Shaman L44-45 normal @ Feralas 60.8,67.8
  - kill: Gordunni Brute L42-43 normal @ Feralas 69.2,43.3

## 4127 Boat Wreckage  [ql 44 req 40] xp=375 
- start: Wrecked Row Boat(object 164909) @ Feralas 45.4,65.0; Wrecked Row Boat(object 186419) @ Feralas 45.8,65.7
- end: Ginro Hearthkindle @ Feralas 31.9,45.1
- obj: Return to Feathermoon Stronghold and show Ginro Hearthkindle the Discarded Knife you have found.
- chain: preQuestSingle=[4125] nextQuestInChain=4129

## 4129 The Knife Revealed  [ql 44 req 40] xp=375 
- start: Ginro Hearthkindle(npc 7880) @ Feralas 31.9,45.1
- end: Quintis Jonespyre @ Feralas 32.5,43.8
- obj: Take the Discarded Knife to Quintis Jonespyre in Feathermoon Stronghold.
- chain: preQuestSingle=[4127] nextQuestInChain=4130

## 4130 Psychometric Reading  [ql 44 req 40] xp=375 
- start: Quintis Jonespyre(npc 7879) @ Feralas 32.5,43.8
- end: Ginro Hearthkindle @ Feralas 31.9,45.1
- obj: Speak with Ginro Hearthkindle in Feathermoon Stronghold.
- chain: preQuestSingle=[4129] nextQuestInChain=4131

## 4131 The Woodpaw Gnolls  [ql 44 req 40] xp=2800 
- start: Ginro Hearthkindle(npc 7880) @ Feralas 31.9,45.1
- end: Large Leather Backpacks @ Feralas 73.3,56.3
- obj: Search the Woodpaw Gnoll camps of southern Feralas for evidence of the courier's belongings or the courier himself.
- chain: preQuestSingle=[4130] nextQuestInChain=4135

## 4281 Thalanaar Delivery  [ql 44 req 40] xp=2800 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Falfindel Waywarder @ Feralas 89.6,46.6
- obj: Bring the Undelivered Parcel to Falfindel Waywarder in Thalanaar.
- chain: preQuestSingle=[4131]

## 81951 The Liminal and the Arcane  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441249) @ Feralas 50.6,15.7
- end: 
  - loot:The Liminal and the Arcane: object Book @ Feralas 50.6,15.7

## 2847 Wild Leather Armor  [ql 45 req 30] xp=1950 PROF
- start: Pratt McGrubben(npc 7852) @ Feralas 30.6,42.7
- end: Pratt McGrubben @ Feralas 30.6,42.7
- obj: Bring 10 Thick Leather to Pratt McGrubben in Feathermoon Stronghold.

## 2848 Wild Leather Shoulders  [ql 45 req 30] xp=2900 PROF ELITE
- start: Pratt McGrubben(npc 7852) @ Feralas 30.6,42.7
- end: Pratt McGrubben @ Feralas 30.6,42.7
- obj: Bring 6 Thick Armor Kits and a Wildvine to Pratt McGrubben in Feathermoon Stronghold.
  - drop:Thick Armor Kit: Olaf L40-40 elite @ ?
  - drop:Wildvine: Felhunter L60-60 normal @ ?
  - drop:Wildvine: Bloodscalp Warrior L33-34 normal @ Stranglethorn Vale 32.3,17.2
  - drop:Wildvine: Skullsplitter Warrior L39-40 normal @ Stranglethorn Vale 45.6,36.6
  - drop:Wildvine: Skullsplitter Hunter L41-42 normal @ Stranglethorn Vale 45.8,41.7
  - drop:Wildvine: Skullsplitter Witch Doctor L41-42 normal @ Stranglethorn Vale 45.1,42.1
  - drop:Wildvine: Skullsplitter Spiritchaser L44-44 normal @ Stranglethorn Vale 47.2,43.3
  - drop:Wildvine: Skullsplitter Axe Thrower L39-40 normal @ Stranglethorn Vale 45.6,36.6
- chain: preQuestSingle=[2847]

## 2849 Wild Leather Vest  [ql 45 req 30] xp=2900 PROF
- start: Pratt McGrubben(npc 7852) @ Feralas 30.6,42.7
- end: Pratt McGrubben @ Feralas 30.6,42.7
- obj: Bring 2 Turtle Scale Breastplates, 2 Turtle Scale Gloves, and a Wildvine to Pratt McGrubben in Feathermoon Stronghold.
  - drop:Wildvine: Felhunter L60-60 normal @ ?
  - drop:Wildvine: Bloodscalp Warrior L33-34 normal @ Stranglethorn Vale 32.3,17.2
  - drop:Wildvine: Skullsplitter Warrior L39-40 normal @ Stranglethorn Vale 45.6,36.6
  - drop:Wildvine: Skullsplitter Hunter L41-42 normal @ Stranglethorn Vale 45.8,41.7
  - drop:Wildvine: Skullsplitter Witch Doctor L41-42 normal @ Stranglethorn Vale 45.1,42.1
  - drop:Wildvine: Skullsplitter Spiritchaser L44-44 normal @ Stranglethorn Vale 47.2,43.3
  - drop:Wildvine: Skullsplitter Axe Thrower L39-40 normal @ Stranglethorn Vale 45.6,36.6
  - drop:Wildvine: Bloodscalp Mystic L34-35 normal @ Stranglethorn Vale 25.3,11.4
- chain: preQuestSingle=[2847] exclusiveTo=[82657]

## 2850 Wild Leather Helmet  [ql 45 req 30] xp=2900 PROF
- start: Pratt McGrubben(npc 7852) @ Feralas 30.6,42.7
- end: Pratt McGrubben @ Feralas 30.6,42.7
- obj: Bring 2 Nightscape Tunics, 2 Nightscape Headbands, and a Wildvine to Pratt McGrubben in Feathermoon Stronghold.
  - drop:Wildvine: Felhunter L60-60 normal @ ?
  - drop:Wildvine: Bloodscalp Warrior L33-34 normal @ Stranglethorn Vale 32.3,17.2
  - drop:Wildvine: Skullsplitter Warrior L39-40 normal @ Stranglethorn Vale 45.6,36.6
  - drop:Wildvine: Skullsplitter Hunter L41-42 normal @ Stranglethorn Vale 45.8,41.7
  - drop:Wildvine: Skullsplitter Witch Doctor L41-42 normal @ Stranglethorn Vale 45.1,42.1
  - drop:Wildvine: Skullsplitter Spiritchaser L44-44 normal @ Stranglethorn Vale 47.2,43.3
  - drop:Wildvine: Skullsplitter Axe Thrower L39-40 normal @ Stranglethorn Vale 45.6,36.6
  - drop:Wildvine: Bloodscalp Mystic L34-35 normal @ Stranglethorn Vale 25.3,11.4
- chain: preQuestSingle=[2847]

## 2851 Wild Leather Boots  [ql 45 req 30] xp=2900 PROF
- start: Pratt McGrubben(npc 7852) @ Feralas 30.6,42.7
- end: Pratt McGrubben @ Feralas 30.6,42.7
- obj: Bring 2 Nightscape Pants, 2 Nightscape Boots, and 2 Wildvines to Pratt McGrubben in Feathermoon Stronghold.
  - drop:Wildvine: Felhunter L60-60 normal @ ?
  - drop:Wildvine: Bloodscalp Warrior L33-34 normal @ Stranglethorn Vale 32.3,17.2
  - drop:Wildvine: Skullsplitter Warrior L39-40 normal @ Stranglethorn Vale 45.6,36.6
  - drop:Wildvine: Skullsplitter Hunter L41-42 normal @ Stranglethorn Vale 45.8,41.7
  - drop:Wildvine: Skullsplitter Witch Doctor L41-42 normal @ Stranglethorn Vale 45.1,42.1
  - drop:Wildvine: Skullsplitter Spiritchaser L44-44 normal @ Stranglethorn Vale 47.2,43.3
  - drop:Wildvine: Skullsplitter Axe Thrower L39-40 normal @ Stranglethorn Vale 45.6,36.6
  - drop:Wildvine: Bloodscalp Mystic L34-35 normal @ Stranglethorn Vale 25.3,11.4
- chain: preQuestGroup=[2848, 2849, 2850]

## 2852 Wild Leather Leggings  [ql 45 req 30] xp=2900 PROF
- start: Pratt McGrubben(npc 7852) @ Feralas 30.6,42.7
- end: Pratt McGrubben @ Feralas 30.6,42.7
- obj: Bring 2 Turtle Scale Helms, 2 Turtle Scale Bracers, and 2 Wildvines to Pratt McGrubben in Feathermoon Stronghold.
  - drop:Wildvine: Felhunter L60-60 normal @ ?
  - drop:Wildvine: Bloodscalp Warrior L33-34 normal @ Stranglethorn Vale 32.3,17.2
  - drop:Wildvine: Skullsplitter Warrior L39-40 normal @ Stranglethorn Vale 45.6,36.6
  - drop:Wildvine: Skullsplitter Hunter L41-42 normal @ Stranglethorn Vale 45.8,41.7
  - drop:Wildvine: Skullsplitter Witch Doctor L41-42 normal @ Stranglethorn Vale 45.1,42.1
  - drop:Wildvine: Skullsplitter Spiritchaser L44-44 normal @ Stranglethorn Vale 47.2,43.3
  - drop:Wildvine: Skullsplitter Axe Thrower L39-40 normal @ Stranglethorn Vale 45.6,36.6
  - drop:Wildvine: Bloodscalp Mystic L34-35 normal @ Stranglethorn Vale 25.3,11.4
- chain: preQuestGroup=[2848, 2849, 2850]

## 2853 Master of the Wild Leather  [ql 45 req 30] xp=3900 PROF
- start: Pratt McGrubben(npc 7852) @ Feralas 30.6,42.7
- end: Telonis @ Darnassus 64.4,21.5
- obj: Give Pratt's Letter to Telonis, the master leatherworker of Darnassus.
- chain: preQuestGroup=[2851, 2852] nextQuestInChain=5143

## 82657 Wild Leather Vest  [ql 45 req 30] xp=None CLASS:1036
- start: Pratt McGrubben(npc 7852) @ Feralas 30.6,42.7
- end: Pratt McGrubben @ Feralas 30.6,42.7
- obj: Bring 2 Turtle Scale Breastplates, 2 Turtle Scale Gloves, and a Wildvine to Pratt McGrubben in Feathermoon Stronghold.
- chain: exclusiveTo=[2849]

## 2766 Find OOX-22/FE!  [ql 45 req 40] xp=3900 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Homing Robot OOX-22/FE @ Feralas 53.4,55.7
- obj: Take the distress beacon to Oglethorpe's homing robot in a cave near Feral Scar Vale.
- chain: nextQuestInChain=2767

## 2767 Rescue OOX-22/FE!  [ql 45 req 40] xp=4850 
- start: Homing Robot OOX-22/FE(npc 7807) @ Feralas 53.4,55.7
- end: Oglethorpe Obnoticus @ Stranglethorn Vale 28.4,76.3
- obj: Escort OOX-22/FE to the dock along the Forgotten Coast, then report to Oglethorpe Obnoticus in Booty Bay.
- chain: preQuestSingle=[2766]

## 2870 Against Lord Shalzaru  [ql 45 req 40] xp=2900 
- start: Latronicus Moonspear(npc 7877) @ Feralas 30.4,46.2
- end: Latronicus Moonspear @ Feralas 30.4,46.2
- obj: Eliminate Lord Shalzaru, and then bring the Mysterious Relic he uncovered to Latronicus Moonspear in Feathermoon Stronghold.
  - drop:Mysterious Relic: Lord Shalzaru L47-47 normal @ Feralas 28.5,70.5
- chain: preQuestSingle=[2869] nextQuestInChain=2871

## 2871 Delivering the Relic  [ql 45 req 40] xp=3900 
- start: Latronicus Moonspear(npc 7877) @ Feralas 30.4,46.2
- end: Vestia Moonspear @ Feralas 30.1,45.1
- obj: Deliver the Mysterious Relic to Vestia Moonspear in Feathermoon Stronghold.
- chain: preQuestSingle=[2870]

## 2821 The Mark of Quality  [ql 46 req 40] xp=4050 
- start: Pratt McGrubben(npc 7852) @ Feralas 30.6,42.7
- end: Pratt McGrubben @ Feralas 30.6,42.7
- obj: Bring 10 Thick Yeti Hides to Pratt McGrubben in Feathermoon Stronghold.
  - drop:Thick Yeti Hide: Feral Scar Yeti L43-44 normal @ Feralas 54.6,56.7
  - drop:Thick Yeti Hide: Hulking Feral Scar L45-46 normal @ Feralas 51.8,59.5
  - drop:Thick Yeti Hide: Enraged Feral Scar L44-45 normal @ Feralas 51.9,58.3
  - drop:Thick Yeti Hide: Bloodroar the Stalker L48-48 rare @ Feralas 52.0,60.9
  - drop:Thick Yeti Hide: Lurking Feral Scar L46-46 normal @ Feralas 55.3,53.8
- chain: nextQuestInChain=7733

## 4135 The Writhing Deep  [ql 46 req 40] xp=3050 
- start: Large Leather Backpacks(object 164953) @ Feralas 73.3,56.3
- end: Zukk'ash Pod @ Feralas 72.1,63.7
- obj: Now that Raschal's last known whereabouts have been discovered, continue your search for him or his remains in the Writhing Deep. According to the note, it is located to the south of the Woodpaw gnoll
- chain: preQuestSingle=[4131] nextQuestInChain=4265

## 4265 Freed from the Hive  [ql 46 req 40] xp=4050 
- start: Zukk'ash Pod(object 164954) @ Feralas 72.1,63.7
- end: Ginro Hearthkindle @ Feralas 31.9,45.1
- obj: Free Raschal from the Zukk'ash hive.
- obj: 
- chain: preQuestSingle=[4135] nextQuestInChain=4266

## 4266 A Hero's Welcome  [ql 46 req 40] xp=6050 
- start: Ginro Hearthkindle(npc 7880) @ Feralas 31.9,45.1
- end: Shandris Feathermoon @ Feralas 30.3,46.2
- obj: Speak with Shandris Feathermoon in Feathermoon Stronghold.
- chain: preQuestSingle=[4265] nextQuestInChain=4267

## 4267 Rise of the Silithid  [ql 46 req 40] xp=405 
- start: Shandris Feathermoon(npc 3936) @ Feralas 30.3,46.2
- end: Gracina Spiritmight @ Darnassus 41.8,85.6
- obj: Bring Raschal's Report to Gracina Spiritmight in Darnassus.
- chain: preQuestSingle=[4266]

## 2969 Freedom for All Creatures  [ql 47 req 38] xp=3150 
- start: Kindal Moonweaver(npc 7956) @ Feralas 65.9,45.6
- end: Kindal Moonweaver @ Feralas 65.9,45.6
- obj: Using the Bamboo Cage Key, free the Sprite Darters from the pen in the Grimtotem camp. At least 6 Sprite Darters and Kindal Moonweaver must survive.
- obj: 
- chain: nextQuestInChain=2970

## 2970 Doling Justice  [ql 47 req 38] xp=3150 
- start: Jer'kai Moonweaver(npc 7957) @ Feralas 66.0,45.6
- end: Jer'kai Moonweaver @ Feralas 66.0,45.6
- obj: Kill 12 Grimtotem Naturalists, 10 Grimtotem Raiders, and 6 Grimtotem Shamans before returning to Jer'kai Moonweaver in Feralas.
  - kill: Grimtotem Naturalist L41-42 normal @ Feralas 68.0,41.0
  - kill: Grimtotem Raider L42-43 normal @ Feralas 67.7,43.3
  - kill: Grimtotem Shaman L43-44 normal @ Feralas 67.9,43.5
- chain: preQuestSingle=[2969] nextQuestInChain=2972

## 2972 Doling Justice  [ql 47 req 38] xp=5250 
- start: Jer'kai Moonweaver(npc 7957) @ Feralas 66.0,45.6
- end: Tyrande Whisperwind @ Darnassus 39.1,81.6
- obj: Take Jer'kai's Signet Ring to High Priestess Tyrande Whisperwind in Darnassus.
- chain: preQuestSingle=[2970] nextQuestInChain=3841

## 3841 An Orphan Looking For a Home  [ql 47 req 38] xp=1050 
- start: Kindal Moonweaver(npc 7956) @ Feralas 65.9,45.6
- end: Quentin @ Thousand Needles 78.3,74.7
- obj: Speak to Quentin in Thousand Needles.
- chain: preQuestSingle=[2972] nextQuestInChain=3842

## 3842 A Short Incubation  [ql 47 req 38] xp=2100 
- start: Quentin(npc 9238) @ Thousand Needles 78.3,74.7
- end: Quentin @ Thousand Needles 78.3,74.7
- obj: Bring 2 Elixirs of Lesser Fortitude to Quentin in Thousand Needles.
- chain: preQuestSingle=[3841] nextQuestInChain=3843

## 3843 The Newest Member of the Family  [ql 47 req 38] xp=4200 
- start: Quentin(npc 9238) @ Thousand Needles 78.3,74.7
- end: Agnar Beastamer @ The Hinterlands 14.2,43.6
- obj: Take your Fragile Sprite Darter Egg to the Hinterlands and speak to Agnar Beastamer, but hurry, you only have 1 hour to find him before the hatchling within the egg dies.
- chain: preQuestSingle=[3842] nextQuestInChain=4297

## 4297 Food for Baby  [ql 47 req 38] xp=4200 
- start: Agnar Beastamer(npc 9660) @ The Hinterlands 14.2,43.6
- end: Agnar Beastamer @ The Hinterlands 14.2,43.6
- obj: Bring 5 Silvermane Stalker Flanks to Agnar Beastamer in Hinterlands.
  - drop:Silvermane Stalker Flank: Silvermane Stalker L47-48 normal @ The Hinterlands 65.4,52.9
- chain: preQuestSingle=[3843] nextQuestInChain=4298

## 2939 In Search of Knowledge  [ql 47 req 42] xp=420 
- start: Troyas Moonbreeze(npc 7764) @ Feralas 31.8,45.5
- end: Daryn Lightwind @ Teldrassil 55.4,92.2
- obj: Talk to Daryn Lightwind in Rut'theran Village.
- chain: nextQuestInChain=2940

## 2940 Feralas: A History  [ql 47 req 42] xp=420 
- start: Feralas: A History(object 142958) @ Teldrassil 55.2,91.5
- end: Daryn Lightwind @ Teldrassil 55.4,92.2
- obj: Ask Daryn Lightwind if you may borrow her book.
- chain: preQuestSingle=[2939] nextQuestInChain=2941

## 4298 Becoming a Parent  [ql 48 req 37] xp=440 
- start: Agnar Beastamer(npc 9660) @ The Hinterlands 14.2,43.6
- end: Agnar Beastamer @ The Hinterlands 14.2,43.6
- obj: Speak to Agnar Beastamer in the Hinterlands.
- chain: preQuestSingle=[4297]

## 7733 Improved Quality  [ql 48 req 40] xp=4400 
- start: Pratt McGrubben(npc 7852) @ Feralas 30.6,42.7
- end: Pratt McGrubben @ Feralas 30.6,42.7
- obj: Bring 10 Rage Scar Yeti Hides to Pratt McGrubben at Feathermoon Stronghold, Feralas.
  - drop:Rage Scar Yeti Hide: Rage Scar Yeti L46-47 normal @ Feralas 53.4,31.6
  - drop:Rage Scar Yeti Hide: Elder Rage Scar L48-49 normal @ Feralas 55.0,32.9
  - drop:Rage Scar Yeti Hide: Ferocious Rage Scar L47-48 normal @ Feralas 53.0,32.0
  - drop:Rage Scar Yeti Hide: Lurking Feral Scar L46-46 normal @ Feralas 55.3,53.8
- chain: preQuestSingle=[2821]

## 7735 Pristine Yeti Hide  [ql 48 req 40] xp=2200 REPEAT
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Pratt McGrubben @ Feralas 30.6,42.7
- obj: Bring the Pristine Yeti Hide to Pratt McGrubben at the Feathermoon Stronghold, Feralas.
- chain: preQuestSingle=[2821]

## 2941 The Borrower  [ql 48 req 42] xp=1100 
- start: Daryn Lightwind(npc 7907) @ Teldrassil 55.4,92.2
- end: Curgle Cranklehop @ Tanaris 52.4,26.9
- obj: Take the letter to Curgle Cranklehop in Tanaris.
- chain: preQuestSingle=[2940] nextQuestInChain=2944

## 2943 Return to Troyas  [ql 48 req 42] xp=3300 
- start: Daryn Lightwind(npc 7907) @ Teldrassil 55.4,92.2
- end: Troyas Moonbreeze @ Feralas 31.8,45.5
- obj: Deliver the book to Troyas Moonbreeze in Feathermoon Stronghold.
- chain: preQuestSingle=[2944] nextQuestInChain=2879

## 2944 The Super Snapper FX  [ql 48 req 42] xp=4400 ELITE
- start: Curgle Cranklehop(npc 7763) @ Tanaris 52.4,26.9
- end: Daryn Lightwind @ Teldrassil 55.4,92.2
- obj: Use the Super Snapper FX to take a snapshot of Gammerita, then return to Daryn Lightwind in Rut'theran Village.
  - drop:Snapshot of Gammerita: Gammerita L48-48 elite @ The Hinterlands 80.4,58.2
- chain: preQuestSingle=[2941] nextQuestInChain=2943

## 7003 Zapped Giants  [ql 48 req 45] xp=4400 ELITE
- start: Zorbin Fandazzle(npc 14637) @ Feralas 44.8,43.4
- end: Zorbin Fandazzle @ Feralas 44.8,43.4
- obj: Use Zorbin's Ultra-Shrinker to zap any kind of giant found in Feralas into a more manageable form. Bring 15 Miniaturization Residues found on the zapped versions of these giants to Zorbin Fandazzle at
  - drop:Miniaturization Residue: Land Walker L48-49 elite @ Feralas 39.3,22.9
  - drop:Miniaturization Residue: Cliff Giant L49-50 elite @ Feralas 39.3,22.9
  - drop:Miniaturization Residue: Shore Strider L48-49 elite @ Feralas 41.1,46.4
  - drop:Miniaturization Residue: Deep Strider L47-49 elite @ Feralas 42.9,50.8
  - drop:Miniaturization Residue: Wave Strider L47-48 elite @ Feralas 43.5,50.2
  - drop:Miniaturization Residue: Zapped Shore Strider L48-49 normal @ Feralas 41.1,46.4
  - drop:Miniaturization Residue: Zapped Land Walker L48-48 normal @ Feralas 39.1,23.1
  - drop:Miniaturization Residue: Zapped Wave Strider L47-48 normal @ Feralas 43.5,50.2
- chain: nextQuestInChain=7725

## 7721 Fuel for the Zapping  [ql 48 req 45] xp=4400 
- start: Zorbin Fandazzle(npc 14637) @ Feralas 44.8,43.4
- end: Zorbin Fandazzle @ Feralas 44.8,43.4
- obj: Collect 10 Water Elemental Cores from the Sea Elementals and Sea Sprays along the Forgotten Coast of Feralas, and bring them back to Zorbin Fandazzle who is near the dock there.
  - drop:Water Elemental Core: Sea Elemental L48-49 normal @ Feralas 43.2,48.2
  - drop:Water Elemental Core: Sea Spray L47-48 normal @ Feralas 44.2,50.7
- chain: nextQuestInChain=7726

## 2844 The Giant Guardian  [ql 49 req 44] xp=3400 
- start: Rockbiter(npc 7765) @ Feralas 42.4,22.0
- end: Shay Leafrunner @ Feralas 38.2,10.3
- obj: Locate the lost night elf girl.
- chain: nextQuestInChain=2845

## 2845 Wandering Shay  [ql 49 req 44] xp=4550 
- start: Shay Leafrunner(npc 7774) @ Feralas 38.2,10.3
- end: Rockbiter @ Feralas 42.4,22.0
- obj: Pick up Shay's Bell from the chest.
- obj: 
  - loot:Shay's Bell: object Shay's Chest @ Feralas 38.2,10.3
- chain: preQuestSingle=[2844]

## 81924 Wisdom of the Guardians  [ql 50 req 40] xp=5900 CLASS:1024 RACE:40
- start: Tyrisius(npc 221985) @ Feralas 57.2,68.9
- end: Tyrisius @ Feralas 57.2,68.9
- obj: Prove yourself to the guardian spirits of Feralas, Azshara, and the Hinterlands, then return to Tyrisius in Feralas.

## 2879 The Stave of Equinex  [ql 50 req 42] xp=4700 
- start: Troyas Moonbreeze(npc 7764) @ Feralas 31.8,45.5
- end: Equinex Monolith @ Feralas 38.8,13.2
- obj: Energize Troyas' Stave and find the Equinex Monolith.
  - loot:Stave of Equinex: object Equinex Monolith @ Feralas 38.8,13.2
- chain: preQuestSingle=[2943] nextQuestInChain=2942

## 2942 The Morrow Stone  [ql 50 req 42] xp=4700 
- start: Equinex Monolith(object 144063) @ Feralas 38.8,13.2
- end: Troyas Moonbreeze @ Feralas 31.8,45.5
- obj: Return the Sparkling Stone and the Stave of Equinex to Troyas Moonbreeze in Feathermoon Stronghold.
- chain: preQuestSingle=[2879]

## 3788 Jonespyre's Request  [ql 50 req 47] xp=470 
- start: Innkeeper Shyria(npc 7736) @ Feralas 31.0,43.5
- end: Quintis Jonespyre @ Feralas 32.5,43.8
- obj: Speak with Quintis Jonespyre in Feathermoon Stronghold.
- chain: preQuestSingle=[3781] nextQuestInChain=3791 exclusiveTo=[3787] breadcrumbForQuestId=3791

## 3791 The Mystery of Morrowgrain  [ql 50 req 47] xp=4700 
- start: Quintis Jonespyre(npc 7879) @ Feralas 32.5,43.8
- end: Quintis Jonespyre @ Feralas 32.5,43.8
- obj: Bring 10 Morrowgrain to Quintis Jonespyre in Feathermoon Stronghold.
- chain: preQuestSingle=[3781] nextQuestInChain=3792 breadcrumbs=[3787, 3788]

## 3445 The Sunken Temple  [ql 51 req 46] xp=3650 
- start: Angelas Moonbreeze(npc 7900) @ Feralas 31.8,45.6
- end: Marvon Rivetseeker @ Tanaris 52.7,45.9
- obj: Find Marvon Rivetseeker in Tanaris.
- chain: nextQuestInChain=3444

## 4041 The Videre Elixir  [ql 52 req 47] xp=None REPEAT
- start: Gregan Brewspewer(npc 7775) @ Feralas 45.1,25.6
- end: Gregan Brewspewer @ Feralas 45.1,25.6
  - loot:Evoroot: object Evoroot @ Feralas 44.6,10.2

## 4143 Haze of Evil  [ql 52 req 47] xp=5100 ELITE
- start: Gregan Brewspewer(npc 7775) @ Feralas 45.1,25.6
- end: Muigin @ Un Goro Crater 42.9,9.6
- obj: Collect 5 samples of Atal'ai Haze, then return to Muigin in Un'Goro Crater.
  - drop:Atal'ai Haze: Murk Worm L47-48 elite @ ?
  - drop:Atal'ai Haze: Saturated Ooze L47-48 elite @ ?
  - drop:Atal'ai Haze: Deep Lurker L47-49 elite @ ?
- chain: preQuestSingle=[4142] nextQuestInChain=4144

## 81855 Feralas Mission I: Defeat Children of Cenarius  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - kill: Lost Daughter L51-51 normal @ Feralas 45.4,18.1
  - kill: Vengeful Son L51-51 normal @ Feralas 44.8,18.9

## 81856 Feralas Mission II: Defeat Harpies  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - kill: Dreamspring Roguefeather L51-51 normal @ Feralas 39.9,12.5
  - kill: Dreamspring Stormcaller L49-50 normal @ Feralas 40.2,11.5

## 81857 Feralas Mission III: Defeat Dragonkin  [ql 52 req 47] xp=None ELITE
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - kill: Frenzied Whelp L51-51 normal @ Feralas 50.4,16.6
  - kill: Wyrmkin Berserker L51-51 elite @ Feralas 51.1,13.7

## 81858 Feralas Mission IV: Dragon Intelligence  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.

## 81859 Feralas Mission V: Cenarion Intelligence  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.

## 81860 Feralas Mission VI: Harpy Intelligence  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.

## 81861 Feralas Mission VII: Recover Moonglow Dragonegg  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - loot:Moonglow Dragonegg: object Moonglow Dragon Egg @ Feralas 50.7,17.2

## 81863 Feralas Mission VIII: Recover Keeper's Notes  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - loot:Mad Keeper's Notes: object Mad Keeper's Notes @ Feralas 45.8,19.5

## 81864 Feralas Mission IX: Recover Harpy Screed  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - loot:Harpy Screed: object Harpy Screed @ Feralas 38.6,15.0

## 81865 Feralas Mission X: Moonroot  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.

## 81866 Feralas Mission XI: Greater Moonstone  [ql 52 req 47] xp=None ELITE
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - drop:Greater Moonstone: The Giant L52-52 elite @ Feralas 46.9,17.5

## 81867 Feralas Mission XII: Greater Moondragon Scales  [ql 52 req 47] xp=None ELITE
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - drop:Moondragon Scale: Wyrmkin Berserker L51-51 elite @ Feralas 51.1,13.7
  - drop:Moondragon Scale: Frenzied Whelp L51-51 normal @ Feralas 50.4,16.6

## 81868 Feralas Mission XIII: Defeat Tyrannikus  [ql 52 req 47] xp=None ELITE
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - kill: Tyrannikus L9999-9999 elite @ Feralas 52.4,14.8

## 81870 Feralas Mission XIV: Defeat Alondrius  [ql 52 req 47] xp=None ELITE
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - kill: Alondrius L9999-9999 elite @ Feralas 47.3,15.6

## 81871 Feralas Mission XV: Defeat Slirena  [ql 52 req 47] xp=None ELITE
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.
  - kill: Slirena L9999-9999 elite @ Feralas 39.0,13.7

## 81872 Feralas Mission XVI: Rescue Mellias Earthtender  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.

## 81873 Feralas Mission XVII: Rescue Nerene Brooksinger  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.

## 81874 Feralas Mission XVIII: Rescue Jamniss Treemender  [ql 52 req 47] xp=None 
- start: Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Arunnel @ Feralas 48.5,12.4
- obj: This quest is no longer available within the game.

## 82068 Fight the Nightmare Incursions  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5; Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5; Field Captain Arunnel @ Feralas 48.5,12.4
- obj: Complete a Nightmare Incursion mission in Feralas or Hinterlands and then report to Field Captain Korlian or Field Captain Arunnel.

## 5143 Tribal Leatherworking  [ql 55 req 40] xp=4200 PROF
- start: Caryssia Moonhunter(npc 7870) @ Feralas 89.4,46.5
- end: Caryssia Moonhunter @ Feralas 89.4,46.5
- obj: Bring a Wild Leather Vest and a Wild Leather Helmet to Caryssia Moonhunter in Feralas.
- obj: 
- chain: preQuestSingle=[2853] exclusiveTo=[5141, 5144]

## 7725 Again With the Zapped Giants  [ql 55 req 45] xp=560 REPEAT ELITE
- start: Zorbin Fandazzle(npc 14637) @ Feralas 44.8,43.4
- end: Zorbin Fandazzle @ Feralas 44.8,43.4
- obj: Use Zorbin's Ultra-Shrinker to zap any kind of giant found in Feralas into a more manageable form. Bring 10 Miniaturization Residues found on the zapped versions of these giants to Zorbin Fandazzle at
  - drop:Miniaturization Residue: Land Walker L48-49 elite @ Feralas 39.3,22.9
  - drop:Miniaturization Residue: Cliff Giant L49-50 elite @ Feralas 39.3,22.9
  - drop:Miniaturization Residue: Shore Strider L48-49 elite @ Feralas 41.1,46.4
  - drop:Miniaturization Residue: Deep Strider L47-49 elite @ Feralas 42.9,50.8
  - drop:Miniaturization Residue: Wave Strider L47-48 elite @ Feralas 43.5,50.2
  - drop:Miniaturization Residue: Zapped Shore Strider L48-49 normal @ Feralas 41.1,46.4
  - drop:Miniaturization Residue: Zapped Land Walker L48-48 normal @ Feralas 39.1,23.1
  - drop:Miniaturization Residue: Zapped Wave Strider L47-48 normal @ Feralas 43.5,50.2
- chain: preQuestSingle=[7003]

## 7726 Refuel for the Zapping  [ql 55 req 45] xp=560 REPEAT
- start: Zorbin Fandazzle(npc 14637) @ Feralas 44.8,43.4
- end: Zorbin Fandazzle @ Feralas 44.8,43.4
- obj: Collect 6 Water Elemental Cores from the Sea Elementals and Sea Sprays along the Forgotten Coast of Feralas, and bring them back to Zorbin Fandazzle who is near the dock there.
  - drop:Water Elemental Core: Sea Elemental L48-49 normal @ Feralas 43.2,48.2
  - drop:Water Elemental Core: Sea Spray L47-48 normal @ Feralas 44.2,50.7
- chain: preQuestSingle=[7721]

## 3792 Morrowgrain to Feathermoon Stronghold  [ql 55 req 47] xp=560 REPEAT
- start: Quintis Jonespyre(npc 7879) @ Feralas 32.5,43.8
- end: Quintis Jonespyre @ Feralas 32.5,43.8
- chain: preQuestSingle=[3791]

## 7488 Lethtendris's Web  [ql 57 req 54] xp=7550 DUNGEON ELITE
- start: Latronicus Moonspear(npc 7877) @ Feralas 30.4,46.2
- end: Latronicus Moonspear @ Feralas 30.4,46.2
- obj: Bring Lethtendris' Web to Latronicus Moonspear at the Feathermoon Stronghold in Feralas.
  - drop:Lethtendris's Web: Lethtendris L57-57 elite @ ?
- chain: breadcrumbs=[7494]

## 7441 Pusillin and the Elder Azj'Tordin  [ql 58 req 54] xp=7750 DUNGEON ELITE
- start: Azj'Tordin(npc 14355) @ Feralas 76.9,37.4
- end: Azj'Tordin @ Feralas 76.9,37.4
- obj: Travel to Dire Maul and locate the Imp, Pusillin. Convince Pusillin to give you Azj'Tordin's Book of Incantations through any means necessary.
- obj: 
  - drop:Book of Incantations: Pusillin L57-57 elite @ ?

## 8679 Grimtotem the Elder  [ql 60 req 1] xp=None 
- start: Elder Grimtotem(npc 15581) @ Feralas 76.7,37.9
- end: Elder Grimtotem @ Feralas 76.7,37.9

## 8685 Mistwalker the Elder  [ql 60 req 1] xp=None 
- start: Elder Mistwalker(npc 15587) @ Feralas 62.6,31.0
- end: Elder Mistwalker @ Feralas 62.6,31.0

## 7482 Elven Legends  [ql 60 req 54] xp=8300 DUNGEON
- start: Scholar Runethorn(npc 14374) @ Feralas 31.6,43.5
- end: Scholar Runethorn @ Feralas 31.6,43.5
- obj: Search Dire Maul for Telmius Dreamseeker. Report back to Scholar Runethorn at Feathermoon with whatever information that you may find.
