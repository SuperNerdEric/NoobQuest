# A quests: Westfall (40) — 67 quests

## 3861 CLUCK!  [ql 1 req 1] xp=10 REPEAT
- start: Chicken(npc 620) @ Westfall 48.5,40.0
- end: Chicken @ Westfall 48.5,40.0
- obj: Find some Special Chicken Feed and return to your befriended chicken. When you find it, /cheer at it before trying to give it the Special Chicken Feed.

## 184 Furlbrow's Deed  [ql 9 req 8] xp=590 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Farmer Furlbrow @ Westfall 60.0,19.4
- obj: Bring Furlbrow's Deed to Farmer Furlbrow.

## 36 Westfall Stew  [ql 10 req 9] xp=420 
- start: Verna Furlbrow(npc 238) @ Westfall 59.9,19.4
- end: Salma Saldean @ Westfall 56.4,30.5
- obj: Verna Furlbrow wants you to deliver her recipe for Westfall Stew to Salma Saldean.
- chain: nextQuestInChain=38

## 109 Report to Gryan Stoutmantle  [ql 10 req 9] xp=630 
- start: Farmer Saldean(npc 233) @ Westfall 56.0,31.2; Farmer Furlbrow(npc 237) @ Westfall 60.0,19.4; Marshal Dughan(npc 240) @ Elwynn Forest 42.1,65.9; Guard Thomas(npc 261) @ Elwynn Forest 74.0,72.2; Marshal Haggard(npc 294) @ Elwynn Forest 84.6,69.4; Deputy Rainer(npc 963) @ Elwynn Forest 24.2,74.5
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Talk to Gryan Stoutmantle. He usually can be found in the stone tower on Sentinel Hill, just off the road, in the middle of Westfall.

## 6181 A Swift Message  [ql 10 req 10] xp=210 RACE:1
- start: Quartermaster Lewis(npc 491) @ Westfall 57.0,47.2
- end: Thor @ Westfall 56.5,52.6
- obj: Bring Lewis' Note to Thor the gryphon master.
- chain: nextQuestInChain=6281

## 6261 Dungar Longdrink  [ql 10 req 10] xp=210 RACE:1
- start: Osric Strang(npc 1323) @ Stormwind City 77.2,61.0
- end: Dungar Longdrink @ Stormwind City 71.3,72.2
- obj: Bring Osric's Crate to Dungar Longdrink the gryphon master.
- chain: preQuestSingle=[6281] nextQuestInChain=6285

## 6281 Continue to Stormwind  [ql 10 req 10] xp=420 RACE:1
- start: Thor(npc 523) @ Westfall 56.5,52.6
- end: Osric Strang @ Stormwind City 77.2,61.0
- obj: Buy a gryphon ride from the gryphon master Thor, then bring Lewis' Note to Osric Strang, in the shop Limited Immunity, in the Old Town of Stormwind.
- chain: preQuestSingle=[6181] nextQuestInChain=6261

## 6285 Return to Lewis  [ql 10 req 10] xp=1050 RACE:1
- start: Dungar Longdrink(npc 352) @ Stormwind City 71.3,72.2
- end: Quartermaster Lewis @ Westfall 57.0,47.2
- obj: Buy a gryphon ride to Sentinel Hill from the gryphon master Dungar Longdrink, then take Osric's Crate to Lewis at Sentinel Hill.
- chain: preQuestSingle=[6261]

## 92109 My First Alchemy Set  [ql 10 req 10] xp=420 PROF ELITE
- start: Odd Child(npc 249713) @ Westfall 42.8,72.8
- end: Odd Child @ Westfall 42.8,72.8
- obj: Bring 5 Empty Vials, 5 Silverleaf, and 5 Peacebloom to the young, aspiring alchemist inside the barn of Moonbrook in Westfall.
  - drop:Peacebloom: Lasher Sproutling L6-7 normal @ Teldrassil 56.5,68.9
  - drop:Peacebloom: Blooming Lasher L9-10 normal @ Teldrassil 42.9,35.7
  - drop:Peacebloom: Wrathvine L8-8 rare @ Teldrassil 56.5,70.1
  - loot:Peacebloom: object Peacebloom @ The Barrens 51.0,36.4
  - loot:Peacebloom: object Peacebloom @ The Barrens 51.3,40.3
  - loot:Peacebloom: object Dented Chest @ Zephras Isle 48.4,56.8
  - loot:Peacebloom: object Peacebloom @ Durotar 49.2,44.3
  - drop:Silverleaf: Forest Spider L5-6 normal @ Elwynn Forest 37.3,69.1
- chain: nextQuestInChain=92110

## 92110 My First Real Potion  [ql 10 req 10] xp=420 PROF
- start: Odd Child(npc 249713) @ Westfall 42.8,72.8
- end: Odd Child @ Westfall 42.8,72.8
- obj: Gather 3 Murloc Eyes for the young, aspiring alchemist inside the barn of Moonbrook in Westfall.
  - drop:Murloc Eye: Gobbler L22-22 normal @ Wetlands 16.6,40.6
  - drop:Murloc Eye: Bluegill Raider L28-29 normal @ Wetlands 16.8,46.8
  - drop:Murloc Eye: Murloc Tidehunter L18-19 normal @ Westfall 29.9,77.1
  - drop:Murloc Eye: Greymist Hunter L16-17 normal @ Darkshore 34.6,78.7
  - drop:Murloc Eye: Greymist Oracle L18-19 normal @ Darkshore 35.2,73.8
  - drop:Murloc Eye: Murloc Oracle L16-18 normal @ Westfall 28.2,67.6
  - drop:Murloc Eye: Greymist Seer L13-14 normal @ Darkshore 38.9,39.1
  - drop:Murloc Eye: Murloc Minor Oracle L12-14 normal @ Westfall 37.2,14.3
- chain: preQuestSingle=[92109]

## 12 The People's Militia  [ql 12 req 9] xp=910 
- start: Gryan Stoutmantle(npc 234) @ Westfall 56.3,47.5
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Gryan Stoutmantle wants you to kill 15 Defias Trappers and 15 Defias Smugglers then return to him on Sentinel Hill.
  - kill: Defias Trapper L12-13 normal @ Westfall 43.2,34.7
  - kill: Defias Smuggler L11-12 normal @ Westfall 46.3,31.2
- chain: nextQuestInChain=13

## 22 Goretusk Liver Pie  [ql 12 req 9] xp=910 
- start: Salma Saldean(npc 235) @ Westfall 56.4,30.5
- end: Salma Saldean @ Westfall 56.4,30.5
- obj: Salma Saldean needs 8 Goretusk livers to make a Goretusk Liver Pie.
  - drop:Goretusk Liver: Goretusk L14-15 normal @ Westfall 44.3,54.4
  - drop:Goretusk Liver: Bellygrub L24-24 normal @ Redridge Mountains 10.6,49.3
  - drop:Goretusk Liver: Young Goretusk L12-13 normal @ Westfall 51.0,30.9
  - drop:Goretusk Liver: Great Goretusk L16-17 normal @ Redridge Mountains 24.2,55.0

## 64 The Forgotten Heirloom  [ql 12 req 9] xp=910 
- start: Farmer Furlbrow(npc 237) @ Westfall 60.0,19.4
- end: Farmer Furlbrow @ Westfall 60.0,19.4
- obj: Farmer Furlbrow wants you to retrieve his pocket watch from the wardrobe in his farmhouse at the pumpkin farm to the West.
  - loot:Furlbrow's Pocket Watch: object Furlbrow's Wardrobe @ Westfall 49.3,19.3

## 92742 Testing the Wells  [ql 12 req 9] xp=455 
- start: Alba Fairmoon(npc 253092) @ Westfall 52.5,53.0
- end: Alba Fairmoon @ Westfall 52.5,53.0
- obj: Use the Well Water Sample Kit to collect samples from the wells at the Jansen Stead and the Molsen Farm.
  - loot:Jansen Stead Water Sample: object Jansen Stead Water Well @ Westfall 56.6,18.7
  - loot:Molsen Farm Water Sample: object Molsen Farm Water Well @ Westfall 46.1,38.1

## 92744 Murloc Gills  [ql 12 req 9] xp=455 
- start: Alba Fairmoon(npc 253092) @ Westfall 52.5,53.0
- end: Alba Fairmoon @ Westfall 52.5,53.0
- obj: Alba Fairmoon wants you to collect 7 Longshore Murloc Gills along the shoreline of Westfall.
  - drop:Longshore Murloc Gill: Murloc Coastrunner L12-13 normal @ Westfall 48.3,9.5
  - drop:Longshore Murloc Gill: Murloc Tidehunter L18-19 normal @ Westfall 29.9,77.1
  - drop:Longshore Murloc Gill: Murloc Warrior L15-16 normal @ Westfall 28.5,35.7
  - drop:Longshore Murloc Gill: Murloc Minor Oracle L12-14 normal @ Westfall 37.2,14.3
  - drop:Longshore Murloc Gill: Murloc Hunter L16-17 normal @ Westfall 27.2,45.2
  - drop:Longshore Murloc Gill: Murloc Netter L14-15 normal @ Westfall 35.0,18.6
  - drop:Longshore Murloc Gill: Murloc Raider L11-12 normal @ Westfall 54.2,9.5
  - drop:Longshore Murloc Gill: Murloc Oracle L16-18 normal @ Westfall 28.2,67.6

## 98021 Journey to Sentinel Hill  [ql 13 req 7] xp=455 RACE:4294967296
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Report To Gryan Stoutmantle at Sentinel Hill in Westfall.
- chain: preQuestSingle=[94947]

## 38 Westfall Stew  [ql 13 req 9] xp=910 
- start: Salma Saldean(npc 235) @ Westfall 56.4,30.5
- end: Salma Saldean @ Westfall 56.4,30.5
- obj: Salma Saldean wants 3 Stringy Vulture Meat, 3 Goretusk Snouts, 3 Murloc Eyes, 3 Okra.
  - drop:Stringy Vulture Meat: Greater Fleshripper L16-17 normal @ Westfall 52.9,53.7
  - drop:Stringy Vulture Meat: Young Fleshripper L10-11 normal @ Westfall 51.4,28.9
  - drop:Stringy Vulture Meat: Vultros L26-26 rare @ Westfall 52.6,53.9
  - drop:Stringy Vulture Meat: Fleshripper L13-14 normal @ Westfall 43.1,50.0
  - drop:Stringy Vulture Meat: Carrion Vulture L50-52 normal @ Western Plaguelands 31.1,58.5
  - drop:Stringy Vulture Meat: Salt Flats Scavenger L30-32 normal @ Thousand Needles 81.4,63.9
  - drop:Stringy Vulture Meat: Salt Flats Vulture L32-34 normal @ Thousand Needles 77.8,79.2
  - drop:Murloc Eye: Gobbler L22-22 normal @ Wetlands 16.6,40.6
- chain: preQuestSingle=[36]

## 102 Patrolling Westfall  [ql 14 req 8] xp=980 
- start: Captain Danuvin(npc 821) @ Westfall 56.4,47.6
- end: Captain Danuvin @ Westfall 56.4,47.6
- obj: Bring 8 Gnoll Paws to Captain Danuvin on Sentinel Hill.
  - drop:Gnoll Paw: Riverpaw Taskmaster L17-18 normal @ Westfall 62.0,74.4
  - drop:Gnoll Paw: Riverpaw Gnoll L11-12 normal @ Westfall 49.4,15.4
  - drop:Gnoll Paw: Riverpaw Mongrel L13-14 normal @ Westfall 32.2,48.7
  - drop:Gnoll Paw: Riverpaw Brute L15-16 normal @ Westfall 40.4,66.2
  - drop:Gnoll Paw: Riverpaw Overseer L19-19 normal @ Westfall 62.2,77.7
  - drop:Gnoll Paw: Riverpaw Bandit L16-17 normal @ Westfall 57.3,69.3
  - drop:Gnoll Paw: Riverpaw Mystic L18-19 normal @ Westfall 62.5,75.7
  - drop:Gnoll Paw: Riverpaw Scout L12-13 normal @ Westfall 43.2,20.9

## 13 The People's Militia  [ql 14 req 9] xp=980 
- start: Gryan Stoutmantle(npc 234) @ Westfall 56.3,47.5
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Gryan Stoutmantle wants you to kill 15 Defias Pillagers and 15 Defias Looters and return to him on Sentinel Hill.
  - kill: Defias Pillager L14-15 normal @ Westfall 38.5,60.7
  - kill: Defias Looter L13-14 normal @ Westfall 38.7,59.8
- chain: preQuestSingle=[12] nextQuestInChain=14

## 151 Poor Old Blanchy  [ql 14 req 9] xp=1250 
- start: Verna Furlbrow(npc 238) @ Westfall 59.9,19.4
- end: Verna Furlbrow @ Westfall 59.9,19.4
- obj: Verna Furlbrow in Westfall wants you to bring her 8 Handfuls of Oats.
  - loot:Handful of Oats: object Sack of Oats @ Westfall 48.0,38.0
  - loot:Handful of Oats: object 74731 @ ?

## 92745 The State of the Mines  [ql 14 req 9] xp=490 
- start: Alba Fairmoon(npc 253092) @ Westfall 52.5,53.0
- end: Alba Fairmoon @ Westfall 52.5,53.0
- obj: Slay 4 Kobold Diggers in the Jangolode Mine and 6 Riverpaw Miners in the Gold Coast Quarry.
  - kill: Kobold Digger L12-13 normal @ Westfall 45.3,20.0
  - kill: Riverpaw Miner L14-15 normal @ Westfall 29.8,48.1
- chain: preQuestGroup=[92742, 92744] nextQuestInChain=92747

## 144 Messenger to Westfall  [ql 14 req 14] xp=245 
- start: Gryan Stoutmantle(npc 234) @ Westfall 56.3,47.5
- end: Magistrate Solomon @ Redridge Mountains 24.9,44.5
- obj: Return to Magistrate Solomon with Gryan Stoutmantle's response.
- chain: preQuestSingle=[143] nextQuestInChain=145

## 9 The Killing Fields  [ql 15 req 8] xp=1050 
- start: Farmer Saldean(npc 233) @ Westfall 56.0,31.2
- end: Farmer Saldean @ Westfall 56.0,31.2
- obj: Farmer Saldean wants you to kill 20 Harvest Watchers.
  - kill: Harvest Watcher L14-15 normal @ Westfall 45.9,37.4

## 92909 Harvesting the Harvesters  [ql 15 req 8] xp=800 ELITE
- start: Ozwin Ironsprocket(npc 253395) @ Westfall 51.5,32.3
- end: Ozwin Ironsprocket @ Westfall 51.5,32.3
- obj: Ozwin Ironsprocket at Saldean's Farm wants you to bring him 14 Golem Isosprings and 5 Harvester Gyrostabilizers.
  - drop:Golem Isospring: Harvest Golem L11-12 normal @ Westfall 45.3,43.1
  - drop:Golem Isospring: Harvest Watcher L14-15 normal @ Westfall 45.9,37.4
  - drop:Golem Isospring: Harvest Reaper L17-18 normal @ Westfall 63.8,60.8
  - drop:Golem Isospring: Rusty Harvest Golem L9-10 normal @ Westfall 56.2,21.9
  - drop:Golem Isospring: Decrepit Harvester L8-8 rare @ Tirisfal Glades 53.4,57.3
  - drop:Harvester Gyrostabilizer: Harvest Golem L11-12 normal @ Westfall 45.3,43.1
  - drop:Harvester Gyrostabilizer: Harvest Watcher L14-15 normal @ Westfall 45.9,37.4
  - drop:Harvester Gyrostabilizer: Harvest Reaper L17-18 normal @ Westfall 63.8,60.8

## 92910 Harvesting the Harvesters  [ql 15 req 8] xp=800 PROF
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Ozwin Ironsprocket @ Westfall 51.5,32.3
- obj: Bring the Precessive Autocognition Assembly to Ozwin Ironsprocket at Saldean's Farm.
- chain: nextQuestInChain=92911

## 92911 Harvesting the Harvesters  [ql 15 req 8] xp=1050 PROF ELITE
- start: Ozwin Ironsprocket(npc 253395) @ Westfall 51.5,32.3
- end: Ozwin Ironsprocket @ Westfall 51.5,32.3
- obj: Ozwin Ironsprocket at Saldean's Farm wants you to bring him 8 Golem Isosprings, 4 Copper Modulators, and a Crude Scope.
  - drop:Golem Isospring: Harvest Golem L11-12 normal @ Westfall 45.3,43.1
  - drop:Golem Isospring: Harvest Watcher L14-15 normal @ Westfall 45.9,37.4
  - drop:Golem Isospring: Harvest Reaper L17-18 normal @ Westfall 63.8,60.8
  - drop:Golem Isospring: Rusty Harvest Golem L9-10 normal @ Westfall 56.2,21.9
  - drop:Golem Isospring: Decrepit Harvester L8-8 rare @ Tirisfal Glades 53.4,57.3
  - drop:Copper Modulator: Harvest Golem L11-12 normal @ Westfall 45.3,43.1
  - drop:Copper Modulator: Harvest Watcher L14-15 normal @ Westfall 45.9,37.4
  - drop:Copper Modulator: Harvest Reaper L17-18 normal @ Westfall 63.8,60.8
- chain: preQuestSingle=[92910]

## 92747 Moonbrook Espionage  [ql 15 req 9] xp=800 
- start: Alba Fairmoon(npc 253092) @ Westfall 52.5,53.0
- end: Alba Fairmoon @ Westfall 52.5,53.0
- obj: Collect 8 Suspicious Industrial Supplies from Moonbrook.
  - loot:Suspicious Industrial Supplies: object Suspicious Crate @ Westfall 43.2,68.8
- chain: preQuestSingle=[92745] nextQuestInChain=92748

## 117 Thunderbrew  [ql 15 req 10] xp=None REPEAT
- start: Grimbooze Thunderbrew(npc 239) @ Westfall 44.6,80.2
- end: Grimbooze Thunderbrew @ Westfall 44.6,80.2
- obj: Bring Grimbooze Thunderbrew 5 hops to complete his special brew.
  - drop:Hops: Harvest Golem L11-12 normal @ Westfall 45.3,43.1
  - drop:Hops: Harvest Watcher L14-15 normal @ Westfall 45.9,37.4
  - drop:Hops: Harvest Reaper L17-18 normal @ Westfall 63.8,60.8
  - drop:Hops: Rusty Harvest Golem L9-10 normal @ Westfall 56.2,21.9
  - drop:Hops: Foe Reaper 4000 L20-20 rare @ Westfall 48.5,46.8
  - drop:Hops: Decrepit Harvester L8-8 rare @ Tirisfal Glades 53.4,57.3

## 153 Red Leather Bandanas  [ql 15 req 10] xp=1050 
- start: Scout Galiaan(npc 878) @ Westfall 54.0,53.0
- end: Scout Galiaan @ Westfall 54.0,53.0
- obj: Bring 15 Red Leather Bandanas to Scout Galiaan at Sentinel Hill.
  - drop:Red Leather Bandana: Defias Smuggler L11-12 normal @ Westfall 46.3,31.2
  - drop:Red Leather Bandana: Defias Pathstalker L15-16 normal @ Westfall 43.2,75.1
  - drop:Red Leather Bandana: Defias Highwayman L17-18 normal @ Westfall 46.6,77.2
  - drop:Red Leather Bandana: Defias Knuckleduster L15-17 normal @ Westfall 45.2,74.6
  - drop:Red Leather Bandana: Defias Renegade Mage L18-19 normal @ Westfall 37.1,78.9
  - drop:Red Leather Bandana: Defias Footpad L10-11 normal @ Westfall 56.6,19.3
  - drop:Red Leather Bandana: Benny Blaanco L15-15 normal @ Westfall 49.5,19.0
  - drop:Red Leather Bandana: Defias Trapper L12-13 normal @ Westfall 43.2,34.7

## 93928 Of Mice and Milk  [ql 15 req 15] xp=105 
- start: Mouse(npc 6271) @ Westfall 45.1,61.4
- end: Hemet Nesingwary @ Stranglethorn Vale 35.7,10.8
- obj: Get the mouse a cookie.

## 92748 Explosive Consultation  [ql 16 req 9] xp=580 
- start: Alba Fairmoon(npc 253092) @ Westfall 52.5,53.0
- end: Sprite Jumpsprocket @ Stormwind City 61.9,30.6
- obj: Travel to the Dwarven District in Stormwind and find an engineer who can help.
- chain: preQuestSingle=[92747]

## 92749 A Dynamite Plan  [ql 16 req 9] xp=580 
- start: Sprite Jumpsprocket(npc 11026) @ Stormwind City 61.9,30.6
- end: Sprite Jumpsprocket @ Stormwind City 61.9,30.6
- obj: Obtain 10 Rough Dynamite from crafting, trading, or the auction house, then return to Sprite Jumpsprocket in the Dwarven District of Stormwind.
- chain: preQuestSingle=[92748]

## 92750 Detonation at a Distance  [ql 16 req 9] xp=115 
- start: Sprite Jumpsprocket(npc 11026) @ Stormwind City 61.9,30.6
- end: Jasper Fel @ Stormwind City 80.3,70.1
- obj: Talk to someone in Stormwind Intelligence about acquiring a remote detonator.
- chain: preQuestSingle=[92748] nextQuestInChain=92751

## 92751 Detonation at a Distance  [ql 16 req 9] xp=115 
- start: Jasper Fel(npc 1325) @ Stormwind City 80.3,70.1
- end: Sprite Jumpsprocket @ Stormwind City 61.9,30.6
- obj: Bring the Remote Detonator Kit to Sprite Jumpsprocket in the Dwarven District of Stormwind.
- chain: preQuestSingle=[92750]

## 92752 Explosive Consultation  [ql 16 req 9] xp=580 
- start: Sprite Jumpsprocket(npc 11026) @ Stormwind City 61.9,30.6
- end: Alba Fairmoon @ Westfall 52.5,53.0
- obj: Return to Alba Fairmoon in Westfall.
- chain: preQuestGroup=[92749, 92751] nextQuestInChain=92753

## 103 Keeper of the Flame  [ql 16 req 10] xp=1150 ELITE
- start: Captain Grayson(npc 392) @ Westfall 30.0,86.0
- end: Captain Grayson @ Westfall 30.0,86.0
- obj: Bring 5 Flasks of Oil to Captain Grayson at the Westfall Lighthouse.
  - drop:Flask of Oil: Harvest Golem L11-12 normal @ Westfall 45.3,43.1
  - drop:Flask of Oil: Harvest Watcher L14-15 normal @ Westfall 45.9,37.4
  - drop:Flask of Oil: Harvest Reaper L17-18 normal @ Westfall 63.8,60.8
  - drop:Flask of Oil: Rusty Harvest Golem L9-10 normal @ Westfall 56.2,21.9
  - drop:Flask of Oil: Foe Reaper 4000 L20-20 rare @ Westfall 48.5,46.8
  - drop:Flask of Oil: Black Slime L20-21 normal @ Wetlands 58.9,68.3
  - drop:Flask of Oil: Crimson Ooze L24-25 normal @ Wetlands 44.4,24.8
  - drop:Flask of Oil: Black Ooze L23-24 normal @ Wetlands 48.5,34.1

## 136 Captain Sander's Hidden Treasure  [ql 16 req 10] xp=580 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Captain's Footlocker @ Westfall 25.9,47.8
- obj: Find Captain Sanders' footlocker and search it for the next clue.
- chain: nextQuestInChain=138

## 138 Captain Sander's Hidden Treasure  [ql 16 req 10] xp=580 
- start: Captain's Footlocker(object 35) @ Westfall 25.9,47.8
- end: Broken Barrel @ Westfall 40.5,47.8
- obj: Find the old barrel near the ruined chimney and search it for your next clue.
- chain: preQuestSingle=[136] nextQuestInChain=139

## 139 Captain Sander's Hidden Treasure  [ql 16 req 10] xp=580 
- start: Broken Barrel(object 36) @ Westfall 40.5,47.8
- end: Old Jug @ Westfall 40.6,17.0
- obj: Search the empty jug next to the windmill for the next clue.
- chain: preQuestSingle=[138] nextQuestInChain=140

## 140 Captain Sander's Hidden Treasure  [ql 16 req 10] xp=1150 
- start: Old Jug(object 34) @ Westfall 40.6,17.0
- end: Locked Chest @ Westfall 26.0,16.9
- obj: Locate Captain Sanders' chest and open it for your reward.
- chain: preQuestSingle=[139]

## 14 The People's Militia  [ql 17 req 9] xp=1600 
- start: Gryan Stoutmantle(npc 234) @ Westfall 56.3,47.5
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Gryan Stoutmantle wants you to kill 15 Defias Highwaymen, 5 Defias Pathstalkers and 5 Defias Knuckledusters then return to him on Sentinel Hill.
  - kill: Defias Highwayman L17-18 normal @ Westfall 46.6,77.2
  - kill: Defias Pathstalker L15-16 normal @ Westfall 43.2,75.1
  - kill: Defias Knuckleduster L15-17 normal @ Westfall 45.2,74.6
- chain: preQuestSingle=[13]

## 214 Red Silk Bandanas  [ql 17 req 14] xp=1250 DUNGEON ELITE
- start: Scout Riell(npc 820) @ Westfall 56.7,47.4
- end: Scout Riell @ Westfall 56.7,47.4
- obj: Scout Riell at the Sentinel Hill Tower wants you to bring her 10 Red Silk Bandanas.
  - drop:Red Silk Bandana: Defias Henchman L15-16 elite @ Westfall 42.9,75.2
  - drop:Red Silk Bandana: Defias Miner L18-18 normal @ ?
  - drop:Red Silk Bandana: Defias Conjurer L15-16 elite @ Westfall 42.0,76.2
  - drop:Red Silk Bandana: Defias Overseer L17-18 elite @ ?
  - drop:Red Silk Bandana: Defias Blackguard L19-20 elite @ ?
  - drop:Red Silk Bandana: Defias Pirate L19-20 elite @ ?
  - drop:Red Silk Bandana: Defias Digger L15-16 normal @ Westfall 42.5,75.9
  - drop:Red Silk Bandana: Defias Watchman L16-18 elite @ Westfall 40.8,79.0
- chain: preQuestSingle=[155]

## 92753 Destruction in Deadmines  [ql 18 req 9] xp=None DUNGEON
- start: Alba Fairmoon(npc 253092) @ Westfall 52.5,53.0
- end: Alba Fairmoon @ Westfall 38.7,83.7
- obj: Find the forge hidden in the Deadmines, and plant the Extra-Destructive Explosives nearby. Then, meet up with Alba Fairmoon at the Deadmines exit.
  - kill: [DNT] Kill Credit: Place Explosives LNone-None normal @ ?
- chain: preQuestSingle=[92752] nextQuestInChain=92819

## 92819 Destruction in Deadmines  [ql 18 req 9] xp=135 
- start: Alba Fairmoon(npc 253279) @ Westfall 38.7,83.7
- end: Alba Fairmoon @ Westfall 38.7,83.7
- obj: Use the detonator.
- chain: preQuestSingle=[92753]

## 65 The Defias Brotherhood  [ql 18 req 14] xp=1350 
- start: Gryan Stoutmantle(npc 234) @ Westfall 56.3,47.5
- end: Wiley the Black @ Redridge Mountains 21.4,45.4
- obj: Gryan Stoutmantle wants you to talk to Wiley in Lakeshire.
- chain: nextQuestInChain=132

## 132 The Defias Brotherhood  [ql 18 req 14] xp=680 
- start: Wiley the Black(npc 266) @ Redridge Mountains 21.4,45.4
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Take Wiley's Note to Gryan Stoutmantle in Westfall.
- chain: preQuestSingle=[65] nextQuestInChain=135

## 135 The Defias Brotherhood  [ql 18 req 14] xp=680 
- start: Gryan Stoutmantle(npc 234) @ Westfall 56.3,47.5
- end: Master Mathias Shaw @ Stormwind City 78.3,70.7
- obj: Take Wiley's Note to Mathias Shaw in Stormwind.
- chain: preQuestSingle=[132] nextQuestInChain=141

## 141 The Defias Brotherhood  [ql 18 req 14] xp=340 
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Take Shaw's report to Gryan Stoutmantle in Westfall.
- chain: preQuestSingle=[135] nextQuestInChain=142

## 142 The Defias Brotherhood  [ql 18 req 14] xp=1350 
- start: Gryan Stoutmantle(npc 234) @ Westfall 56.3,47.5
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Track down the Defias Messenger in Westfall and bring his message to Stoutmantle.
  - drop:A Mysterious Message: Defias Messenger L14-15 normal @ Westfall 45.1,69.3
- chain: preQuestSingle=[141] nextQuestInChain=155

## 155 The Defias Brotherhood  [ql 18 req 14] xp=1700 
- start: The Defias Traitor(npc 467) @ Westfall 55.7,47.5
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Escort the Defias Traitor to the secret hideout of the Defias Brotherhood. Once the Defias Traitor shows you where VanCleef and his men are hiding out, return to Gryan Stoutmantle with the information
- chain: preQuestSingle=[142] nextQuestInChain=166

## 152 The Coast Isn't Clear  [ql 19 req 10] xp=1450 
- start: Captain Grayson(npc 392) @ Westfall 30.0,86.0
- end: Captain Grayson @ Westfall 30.0,86.0
- obj: Kill 7 Tidehunters, 7 Warriors, 7 Oracles and 7 Coastrunners and return to Captain Grayson at the Westfall Lighthouse.
  - kill: Murloc Coastrunner L12-13 normal @ Westfall 48.3,9.5
  - kill: Murloc Warrior L15-16 normal @ Westfall 28.5,35.7
  - kill: Murloc Tidehunter L18-19 normal @ Westfall 29.9,77.1
  - kill: Murloc Oracle L16-18 normal @ Westfall 28.2,67.6

## 78142 Bewitchments and Glamours  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Spellbook(object 409562) @ Westfall 45.4,70.4
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Bewitchments and Glamours: object Spellbook @ Westfall 45.4,70.4

## 104 The Coastal Menace  [ql 20 req 15] xp=1550 
- start: Captain Grayson(npc 392) @ Westfall 30.0,86.0
- end: Captain Grayson @ Westfall 30.0,86.0
- obj: Bring a scale of Old Murk-Eye to Captain Grayson at the Westfall Lighthouse.
  - drop:Scale of Old Murk-Eye: Old Murk-Eye L20-20 normal @ Westfall 29.3,76.0

## 166 The Defias Brotherhood  [ql 22 req 14] xp=2600 DUNGEON ELITE
- start: Gryan Stoutmantle(npc 234) @ Westfall 56.3,47.5
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Kill Edwin VanCleef and bring his head to Gryan Stoutmantle.
  - drop:Head of VanCleef: Edwin VanCleef L21-21 elite @ ?
- chain: preQuestSingle=[155]

## 79008 ... and that note you found  [ql 22 req 14] xp=1750 
- start: Burned-Out Remains(object 415107) @ Westfall 37.4,50.7
- end: Burned-Out Remains @ The Barrens 46.4,73.9; Nailed Plank @ The Barrens 46.4,73.8
- obj: Charred remains of the note serve as your only guide.
- chain: nextQuestInChain=79192

## 94503 Call of Water  [ql 23 req 20] xp=185 CLASS:64 RACE:4
- start: Forgotten Shrine(object 619896) @ Westfall 45.6,59.9
- end: Minor Manifestation of Water @ Silverpine Forest 38.6,44.6
- obj: Speak to the Minor Manifestation of Water in Westfall.
- chain: preQuestSingle=[94502] nextQuestInChain=94505

## 79192 Stepping Stones  [ql 24 req 14] xp=1950 
- start: Nailed Plank(object 417072) @ The Barrens 46.4,73.8; Nailed Plank(object 424010) @ Westfall 37.4,50.8
- end: Pocket Litter @ Stonetalon Mountains 40.8,52.6
- obj: You tear the note from the plank and read the scrawled writing.
- chain: preQuestSingle=[79007, 79008] nextQuestInChain=79980

## 2359 Klaven's Tower  [ql 24 req 20] xp=1950 CLASS:8
- start: Agent Kearnen(npc 7024) @ Westfall 68.5,70.1
- end: Master Mathias Shaw @ Stormwind City 78.3,70.7
- obj: Steal the Defias Tower Key, break into the Defias Tower and uncover the contents of the Duskwood Chest. Take whatever information you find back to Mathias Shaw in Stormwind. Read Kearnen's Journal to 
- obj: 
  - loot:Klaven Mortwake's Journal: object Duskwood Chest @ Westfall 70.4,73.9
  - drop:Defias Tower Key: Malformed Defias Drone L23-24 normal @ Westfall 69.5,74.0
- chain: preQuestSingle=[2360] nextQuestInChain=2607

## 1651 The Tome of Valor  [ql 25 req 20] xp=1000 CLASS:2 RACE:5
- start: Daphne Stilwell(npc 6182) @ Westfall 41.7,89.2
- end: Daphne Stilwell @ Westfall 41.7,89.2
- obj: Defend Daphne Stilwell from the Defias attack.
- obj: 
- chain: preQuestSingle=[1650] nextQuestInChain=1652

## 1652 The Tome of Valor  [ql 25 req 20] xp=2550 CLASS:2 RACE:5
- start: Daphne Stilwell(npc 6182) @ Westfall 41.7,89.2
- end: Duthorian Rall @ Stormwind City 50.5,47.5
- obj: Speak to Duthorian Rall in Stormwind.
- chain: preQuestSingle=[1651] nextQuestInChain=1653

## 68 The Legend of Stalvan  [ql 28 req 22] xp=1700 
- start: Old Footlocker(object 3643) @ Westfall 41.5,66.7
- end: Clerk Daltry @ Duskwood 72.5,46.9
- obj: Take the Dusty Unsent Letter to Clerk Daltry.
- chain: preQuestSingle=[67] nextQuestInChain=69

## 48 Sweet Amber  [ql 44 req 40] xp=3750 
- start: Grimbooze Thunderbrew(npc 239) @ Westfall 44.6,80.2
- end: Grimbooze Thunderbrew @ Westfall 44.6,80.2
- obj: Bring Holy Spring Water to Grimbooze Thunderbrew.
  - loot:Holy Spring Water: object The Holy Spring @ Stranglethorn Vale 29.0,61.9
- chain: nextQuestInChain=49

## 49 Sweet Amber  [ql 44 req 40] xp=4650 
- start: Grimbooze Thunderbrew(npc 239) @ Westfall 44.6,80.2
- end: Grimbooze Thunderbrew @ Westfall 44.6,80.2
- obj: Grimbooze Thunderbrew wants a Sack of Barley, a Sack of Rye and a Sack of Corn.
  - loot:Sack of Barley: object Sack of Barley @ Swamp Of Sorrows 62.5,23.1
  - loot:Sack of Corn: object Sack of Corn @ Tanaris 65.7,36.7
  - loot:Sack of Rye: object Sack of Rye @ The Hinterlands 40.0,66.3
- chain: preQuestSingle=[48] nextQuestInChain=50

## 50 Sweet Amber  [ql 44 req 40] xp=4650 
- start: Grimbooze Thunderbrew(npc 239) @ Westfall 44.6,80.2
- end: Grimbooze Thunderbrew @ Westfall 44.6,80.2
- obj: Grimbooze Thunderbrew wants Truesilver.
  - loot:Truesilver Bar: object Solid Chest @ Stranglethorn Vale 39.3,57.9
  - loot:Truesilver Bar: object Solid Chest @ The Hinterlands 61.5,62.9
  - loot:Truesilver Bar: object Solid Chest @ Burning Steppes 59.3,48.4
  - loot:Truesilver Bar: object Solid Chest @ Eastern Plaguelands 62.0,41.4
  - loot:Truesilver Bar: object 181798 @ ?
  - loot:Truesilver Bar: object 181800 @ ?
- chain: preQuestSingle=[49] nextQuestInChain=51

## 51 Sweet Amber  [ql 44 req 40] xp=4650 
- start: Grimbooze Thunderbrew(npc 239) @ Westfall 44.6,80.2
- end: Grimbooze Thunderbrew @ Westfall 44.6,80.2
- obj: Bring a Sycamore Branch to Grimbooze Thunderbrew.
  - drop:A Sycamore Branch: Cursed Sycamore L45-45 normal @ Feralas 56.8,74.9
- chain: preQuestSingle=[50] nextQuestInChain=53

## 53 Sweet Amber  [ql 44 req 40] xp=5600 
- start: Grimbooze Thunderbrew(npc 239) @ Westfall 44.6,80.2
- end: Grimbooze Thunderbrew @ Westfall 44.6,80.2
- obj: Bring Grimbooze Thunderbrew a bundle of Charred Oak.
  - loot:Bundle of Charred Oak: object The Charred Oak @ Searing Gorge 54.5,50.5
- chain: preQuestSingle=[51]

## 8675 Skychaser the Elder  [ql 60 req 1] xp=None 
- start: Elder Skychaser(npc 15577) @ Westfall 56.6,47.1
- end: Elder Skychaser @ Westfall 56.6,47.1
