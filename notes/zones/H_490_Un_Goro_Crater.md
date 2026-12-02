# H quests: Un Goro Crater (490) — 56 quests

## 3884 Williden's Journal  [ql 50 req 48] xp=3550 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Williden Marshal @ Un Goro Crater 44.0,7.1
- obj: Return the journal to Williden Marshal somewhere in Un'Goro Crater.

## 3882 Roll the Bones  [ql 51 req 49] xp=4900 ELITE
- start: Spark Nilminer(npc 9272) @ Un Goro Crater 43.5,7.4
- end: Spark Nilminer @ Un Goro Crater 43.5,7.4
- obj: Bring 8 Dinosaur Bones to Spark Nilminer in Un'Goro Crater.
  - drop:Dinosaur Bone: Stegodon L52-53 elite @ Un Goro Crater 34.2,70.7
  - drop:Dinosaur Bone: Plated Stegodon L52-54 elite @ Un Goro Crater 35.0,64.5
  - drop:Dinosaur Bone: Spiked Stegodon L53-54 elite @ Un Goro Crater 35.6,74.9
  - drop:Dinosaur Bone: Thunderstomp Stegodon L54-55 elite @ Un Goro Crater 31.6,70.6
  - drop:Dinosaur Bone: Young Diemetradon L49-50 normal @ Un Goro Crater 66.0,31.6
  - drop:Dinosaur Bone: Diemetradon L51-52 normal @ Un Goro Crater 52.2,59.7
  - drop:Dinosaur Bone: Elder Diemetradon L53-55 normal @ Un Goro Crater 35.1,57.9
  - loot:Dinosaur Bone: object Dinosaur Bone @ Un Goro Crater 33.3,73.2

## 4503 Shizzle's Flyer  [ql 51 req 49] xp=4900 
- start: Shizzle(npc 9998) @ Un Goro Crater 44.2,11.6
- end: Shizzle @ Un Goro Crater 44.2,11.6
- obj: Collect 8 Webbed Diemetradon Scales and 8 Webbed Pterrordax Scales for Shizzle in Marshal's Refuge.
  - drop:Webbed Diemetradon Scale: Young Diemetradon L49-50 normal @ Un Goro Crater 66.0,31.6
  - drop:Webbed Diemetradon Scale: Diemetradon L51-52 normal @ Un Goro Crater 52.2,59.7
  - drop:Webbed Diemetradon Scale: Elder Diemetradon L53-55 normal @ Un Goro Crater 35.1,57.9
  - drop:Webbed Pterrordax Scale: Fledgling Pterrordax L48-50 normal @ Un Goro Crater 76.0,44.3
  - drop:Webbed Pterrordax Scale: Pterrordax L50-52 normal @ Un Goro Crater 52.2,59.4
  - drop:Webbed Pterrordax Scale: Frenzied Pterrordax L51-54 normal @ Un Goro Crater 32.1,46.7

## 3844 It's a Secret to Everybody  [ql 52 req 47] xp=1250 
- start: A Wrecked Raft(object 161505) @ Un Goro Crater 63.0,68.6
- end: A Small Pack @ Un Goro Crater 63.1,69.1
- obj: Look around in the pond for a clue about who this wrecked raft may belong to.
- chain: nextQuestInChain=3845

## 3845 It's a Secret to Everybody  [ql 52 req 47] xp=5100 
- start: A Small Pack(object 161504) @ Un Goro Crater 63.1,69.1
- end: Linken @ Un Goro Crater 44.7,8.1
- obj: Examine the items inside the pack and bring them to their owner.
- chain: preQuestSingle=[3844] nextQuestInChain=3908

## 3908 It's a Secret to Everybody  [ql 52 req 47] xp=5100 
- start: Linken(npc 8737) @ Un Goro Crater 44.7,8.1
- end: Donova Snowden @ Winterspring 31.3,45.2
- obj: Take Linken's Sword to Donova Snowden in Winterspring.
- chain: preQuestSingle=[3845] nextQuestInChain=3909

## 3909 The Videre Elixir  [ql 52 req 47] xp=5100 
- start: Donova Snowden(npc 9298) @ Winterspring 31.3,45.2
- end: Donova Snowden @ Winterspring 31.3,45.2
- obj: Seek out Gregan Brewspewer in northern Feralas. From him, learn how you may acquire the Videre Elixir, then return to Donova Snowden in Winterspring.
  - drop:Videre Elixir: Gregan Brewspewer L45-45 normal @ Feralas 45.1,25.6
- chain: preQuestSingle=[3908] nextQuestInChain=3912 childQuests=[4041]

## 3912 Meet at the Grave  [ql 52 req 47] xp=5100 
- start: Donova Snowden(npc 9298) @ Winterspring 31.3,45.2
- end: Gaeriyan @ Tanaris 53.9,23.3
- obj: Go to the graveyard outside Gadgetzan, and use the Videre Elixir. Follow the rest of Donova's instructions to find Gaeriyan.
- chain: preQuestSingle=[3909] nextQuestInChain=3913

## 3913 A Grave Situation  [ql 52 req 47] xp=2550 
- start: Gaeriyan(npc 9299) @ Tanaris 53.9,23.3
- end: A Conspicuous Gravestone @ Tanaris 53.8,29.1
- obj: Resurrect, then look for the gravestone that Gaeriyan told you to find.
- chain: preQuestSingle=[3912] nextQuestInChain=3914

## 3914 Linken's Sword  [ql 52 req 47] xp=5100 
- start: A Conspicuous Gravestone(object 148504) @ Tanaris 53.8,29.1
- end: Linken @ Un Goro Crater 44.7,8.1
- obj: Deliver Linken's Superior Sword to Linken in Un'Goro Crater.
- chain: preQuestSingle=[3913] nextQuestInChain=3941

## 3941 A Gnome's Assistance  [ql 52 req 47] xp=1250 
- start: Linken(npc 8737) @ Un Goro Crater 44.7,8.1
- end: J.D. Collie @ Un Goro Crater 41.9,2.7
- obj: Find J.D. Collie in the cave at Marshal's Refuge.
- chain: preQuestSingle=[3914] nextQuestInChain=3942

## 4145 Larion and Muigin  [ql 52 req 47] xp=5100 
- start: Larion(npc 9118) @ Un Goro Crater 45.5,8.7
- end: Larion @ Un Goro Crater 45.5,8.7
- obj: Hunt 5 Bloodpetal Lashers, 5 Bloodpetal Threshers, 5 Bloodpetal Flayers and 5 Bloodpetal Trappers for Larion at Marshal's Refuge.
  - kill: Bloodpetal Lasher L48-49 normal @ Un Goro Crater 68.0,33.7
  - kill: Bloodpetal Trapper L52-53 normal @ Un Goro Crater 35.0,48.2
  - kill: Bloodpetal Flayer L51-52 normal @ Un Goro Crater 54.0,47.4
  - kill: Bloodpetal Thresher L49-50 normal @ Un Goro Crater 67.5,37.5
- chain: nextQuestInChain=4147

## 4146 Zapper Fuel  [ql 52 req 47] xp=5100 ELITE
- start: Liv Rizzlefix(npc 8496) @ The Barrens 62.5,38.7
- end: Larion @ Un Goro Crater 45.5,8.7
- obj: Deliver the Unloaded Zapper and 5 samples of Atal'ai Haze to Larion in Marshal's Refuge.
  - drop:Atal'ai Haze: Murk Worm L47-48 elite @ ?
  - drop:Atal'ai Haze: Saturated Ooze L47-48 elite @ ?
  - drop:Atal'ai Haze: Deep Lurker L47-49 elite @ ?
- chain: preQuestSingle=[4147] nextQuestInChain=4148

## 4147 Marvon's Workshop  [ql 52 req 47] xp=2550 
- start: Larion(npc 9118) @ Un Goro Crater 45.5,8.7
- end: Liv Rizzlefix @ The Barrens 62.5,38.7
- obj: Travel to Marvon Rivetseeker's workshop in Ratchet.
- chain: preQuestSingle=[4145] nextQuestInChain=4146

## 3883 Alien Ecology  [ql 52 req 48] xp=5100 
- start: Hol'anyee Marshal(npc 9271) @ Un Goro Crater 43.9,7.2
- end: Hol'anyee Marshal @ Un Goro Crater 43.9,7.2
- obj: Use the Scraping Vial to collect a Hive Wall Sample from one of the Gorishi hive hatcheries in Un'Goro Crater. Look for the chambers with the hanging larval spawns.
- obj: 
  - loot:Hive Wall Sample: object Gorishi Hive Hatchery @ Un Goro Crater 48.7,85.3

## 9051 Toxic Test  [ql 52 req 50] xp=5100 CLASS:1024 ELITE
- start: Torwa Pathfinder(npc 9619) @ Un Goro Crater 71.6,76.0
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Stab a Devilsaur with the Devilsaur Barb. Return to Torwa Pathfinder in Un'Goro Crater when you have completed this task.
  - killcredit: Devilsaur L54-55 elite @ Un Goro Crater 41.0,27.5
  - killcredit: Ironhide Devilsaur L54-56 elite @ Un Goro Crater 57.3,61.8
  - killcredit: Tyrant Devilsaur L54-55 elite @ Un Goro Crater 62.2,46.9
- chain: preQuestSingle=[9052] nextQuestInChain=9053

## 9052 Bloodpetal Poison  [ql 52 req 50] xp=5100 CLASS:1024
- start: Torwa Pathfinder(npc 9619) @ Un Goro Crater 71.6,76.0
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Collect 8 Bloodcap and 8 Gorishi Stings, and return to Torwa Pathfinder in Un'Goro Crater.
  - drop:Gorishi Sting: Gorishi Wasp L51-52 normal @ Un Goro Crater 50.1,78.9
  - drop:Gorishi Sting: Gorishi Stinger L52-53 normal @ Un Goro Crater 47.0,83.6
  - loot:Bloodcap: object Bloodpetal Sprout @ Un Goro Crater 49.2,45.1
- chain: nextQuestInChain=9051 breadcrumbs=[9063]

## 9053 A Better Ingredient  [ql 52 req 50] xp=6350 CLASS:1024 ELITE
- start: Torwa Pathfinder(npc 9619) @ Un Goro Crater 71.6,76.0
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Retrieve a Putrid Vine from the guardian at the bottom of the Sunken Temple and return to Torwa Pathfinder.
  - drop:Putrid Vine: Atal'alarion L50-50 elite @ ?
- chain: preQuestSingle=[9051]

## 4148 Bloodpetal Zapper  [ql 53 req 47] xp=3950 ELITE
- start: Larion(npc 9118) @ Un Goro Crater 45.5,8.7
- end: Larion @ Un Goro Crater 45.5,8.7
  - drop:Bloodpetal Sprout: Devilsaur L54-55 elite @ Un Goro Crater 41.0,27.5
  - drop:Bloodpetal Sprout: Ironhide Devilsaur L54-56 elite @ Un Goro Crater 57.3,61.8
  - drop:Bloodpetal Sprout: Tyrant Devilsaur L54-55 elite @ Un Goro Crater 62.2,46.9
  - drop:Bloodpetal Sprout: Stegodon L52-53 elite @ Un Goro Crater 34.2,70.7
  - drop:Bloodpetal Sprout: Plated Stegodon L52-54 elite @ Un Goro Crater 35.0,64.5
  - drop:Bloodpetal Sprout: Spiked Stegodon L53-54 elite @ Un Goro Crater 35.6,74.9
  - drop:Bloodpetal Sprout: Ravasaur L48-49 normal @ Un Goro Crater 63.1,72.4
  - drop:Bloodpetal Sprout: Ravasaur Runner L49-50 normal @ Un Goro Crater 63.5,72.9
- chain: preQuestSingle=[4146]

## 4284 Crystals of Power  [ql 53 req 47] xp=5250 
- start: J.D. Collie(npc 9117) @ Un Goro Crater 41.9,2.7
- end: J.D. Collie @ Un Goro Crater 41.9,2.7
- obj: Collect 7 Power Crystals of each color: red, blue, yellow, and green. Bring them to J.D. Collie at Marshal's Refuge.
  - loot:Red Power Crystal: object Red Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Red Power Crystal: object Red Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Yellow Power Crystal: object Yellow Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Yellow Power Crystal: object Yellow Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Green Power Crystal: object Green Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Green Power Crystal: object Green Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Blue Power Crystal: object Blue Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Blue Power Crystal: object Blue Power Crystal @ Un Goro Crater 56.0,49.5

## 4285 The Northern Pylon  [ql 53 req 47] xp=3950 
- start: J.D. Collie(npc 9117) @ Un Goro Crater 41.9,2.7
- end: J.D. Collie @ Un Goro Crater 41.9,2.7
- obj: Discover the location of the Northern Crystal Pylon in Un'Goro Crater.
- chain: preQuestSingle=[4284]

## 4287 The Eastern Pylon  [ql 53 req 47] xp=3950 
- start: J.D. Collie(npc 9117) @ Un Goro Crater 41.9,2.7
- end: J.D. Collie @ Un Goro Crater 41.9,2.7
- obj: Discover the location of the Eastern Crystal Pylon in Un'Goro Crater.
- chain: preQuestSingle=[4284]

## 4288 The Western Pylon  [ql 53 req 47] xp=3950 
- start: J.D. Collie(npc 9117) @ Un Goro Crater 41.9,2.7
- end: J.D. Collie @ Un Goro Crater 41.9,2.7
- obj: Discover the location of the Western Crystal Pylon.
- chain: preQuestSingle=[4284]

## 4321 Making Sense of It  [ql 53 req 47] xp=530 
- start: J.D. Collie(npc 9117) @ Un Goro Crater 41.9,2.7
- end: J.D. Collie @ Un Goro Crater 41.9,2.7
- obj: Speak with J.D. Collie in a moment.
- chain: preQuestGroup=[4285, 4287, 4288]

## 4381 Crystal Restore  [ql 53 req 47] xp=None REPEAT
- start: Northern Crystal Pylon(object 164955) @ Un Goro Crater 56.5,12.5
- end: Northern Crystal Pylon @ Un Goro Crater 56.5,12.5
  - loot:Yellow Power Crystal: object Yellow Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Yellow Power Crystal: object Yellow Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Green Power Crystal: object Green Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Green Power Crystal: object Green Power Crystal @ Un Goro Crater 56.0,49.5
- chain: preQuestSingle=[4321]

## 4382 Crystal Force  [ql 53 req 47] xp=None REPEAT
- start: Eastern Crystal Pylon(object 164957) @ Un Goro Crater 77.2,50.0
- end: Eastern Crystal Pylon @ Un Goro Crater 77.2,50.0
  - loot:Green Power Crystal: object Green Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Green Power Crystal: object Green Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Blue Power Crystal: object Blue Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Blue Power Crystal: object Blue Power Crystal @ Un Goro Crater 56.0,49.5
- chain: preQuestSingle=[4321]

## 4383 Crystal Ward  [ql 53 req 47] xp=None REPEAT
- start: Western Crystal Pylon(object 164956) @ Un Goro Crater 23.9,59.2
- end: Western Crystal Pylon @ Un Goro Crater 23.9,59.2
  - loot:Red Power Crystal: object Red Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Red Power Crystal: object Red Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Green Power Crystal: object Green Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Green Power Crystal: object Green Power Crystal @ Un Goro Crater 56.0,49.5
- chain: preQuestSingle=[4321]

## 4384 Crystal Yield  [ql 53 req 47] xp=None REPEAT
- start: Western Crystal Pylon(object 164956) @ Un Goro Crater 23.9,59.2
- end: Western Crystal Pylon @ Un Goro Crater 23.9,59.2
  - loot:Red Power Crystal: object Red Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Red Power Crystal: object Red Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Blue Power Crystal: object Blue Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Blue Power Crystal: object Blue Power Crystal @ Un Goro Crater 56.0,49.5
- chain: preQuestSingle=[4321]

## 4385 Crystal Charge  [ql 53 req 47] xp=None REPEAT
- start: Northern Crystal Pylon(object 164955) @ Un Goro Crater 56.5,12.5
- end: Northern Crystal Pylon @ Un Goro Crater 56.5,12.5
  - loot:Red Power Crystal: object Red Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Red Power Crystal: object Red Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Yellow Power Crystal: object Yellow Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Yellow Power Crystal: object Yellow Power Crystal @ Un Goro Crater 56.0,49.5
- chain: preQuestSingle=[4321]

## 4386 Crystal Spire  [ql 53 req 47] xp=None REPEAT
- start: Eastern Crystal Pylon(object 164957) @ Un Goro Crater 77.2,50.0
- end: Eastern Crystal Pylon @ Un Goro Crater 77.2,50.0
  - loot:Blue Power Crystal: object Blue Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Blue Power Crystal: object Blue Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Yellow Power Crystal: object Yellow Power Crystal @ Un Goro Crater 56.0,49.5
  - loot:Yellow Power Crystal: object Yellow Power Crystal @ Un Goro Crater 56.0,49.5
- chain: preQuestSingle=[4321]

## 3881 Expedition Salvation  [ql 53 req 48] xp=5250 
- start: Williden Marshal(npc 9270) @ Un Goro Crater 44.0,7.1
- end: Williden Marshal @ Un Goro Crater 44.0,7.1
- obj: Bring a Crate of Foodstuffs and Research Equipment to Williden Marshal in Un'Goro Crater.
  - loot:Crate of Foodstuffs: object Crate of Foodstuffs @ Un Goro Crater 68.5,36.5
  - loot:Research Equipment: object Research Equipment @ Un Goro Crater 38.5,66.1

## 4243 Chasing A-Me 01  [ql 53 req 48] xp=2650 
- start: Karna Remtravel(npc 9618) @ Un Goro Crater 46.4,13.4
- end: A-Me 01 @ Un Goro Crater 67.7,16.8
- obj: Find A-Me 01 in Un'Goro Crater.
- chain: nextQuestInChain=4244

## 4244 Chasing A-Me 01  [ql 53 req 48] xp=3950 ELITE
- start: A-Me 01(npc 9623) @ Un Goro Crater 67.7,16.8
- end: A-Me 01 @ Un Goro Crater 67.7,16.8
- obj: Find a Mithril Casing and return to A-Me 01 in Un'Goro Crater.
  - drop:Mithril Casing: Clunk L48-48 elite @ Searing Gorge 34.7,51.9
  - drop:Mithril Casing: Frostwolf Shredder Unit L60-60 elite @ ?
  - drop:Mithril Casing: Stormpike Shredder Unit L60-60 elite @ ?
  - drop:Mithril Casing: 7:XT L41-41 rare @ Badlands 28.2,69.1
- chain: preQuestSingle=[4243] nextQuestInChain=4245

## 4245 Chasing A-Me 01  [ql 53 req 48] xp=6550 
- start: A-Me 01(npc 9623) @ Un Goro Crater 67.7,16.8
- end: Karna Remtravel @ Un Goro Crater 46.4,13.4
- obj: Escort A-Me 01 back to Karna Remtravel in Un'Goro Crater.
- chain: preQuestSingle=[4244]

## 4290 The Fare of Lar'korwi  [ql 53 req 48] xp=5250 
- start: Torwa Pathfinder(npc 9619) @ Un Goro Crater 71.6,76.0
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Find the carcass of Lar'korwi's freshest kill and steal a Piece of Threshadon Carcass before returning to Torwa Pathfinder in Un'Goro Crater.
  - loot:Piece of Threshadon Carcass: object Fresh Threshadon Carcass @ Un Goro Crater 68.7,56.7
- chain: nextQuestInChain=4291

## 4291 The Scent of Lar'korwi  [ql 53 req 48] xp=5250 
- start: Torwa Pathfinder(npc 9619) @ Un Goro Crater 71.6,76.0
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Bring 2 Ravasaur Pheromone Glands to Torwa Pathfinder near the entrance to Un'Goro Crater.
  - drop:Ravasaur Pheromone Gland: Lar'korwi Mate L49-50 normal @ Un Goro Crater 64.9,68.2
- chain: preQuestSingle=[4290] nextQuestInChain=4292

## 3942 Linken's Memory  [ql 54 req 47] xp=5450 
- start: J.D. Collie(npc 9117) @ Un Goro Crater 41.9,2.7
- end: Eridan Bluewind @ Felwood 51.4,81.5
- obj: Find Eridan Bluewind in southern Felwood.
- chain: preQuestSingle=[3941] nextQuestInChain=4084

## 3961 Linken's Adventure  [ql 54 req 47] xp=2700 
- start: J.D. Collie(npc 9117) @ Un Goro Crater 41.9,2.7
- end: Linken @ Un Goro Crater 44.7,8.1
- obj: Take the Silver Totem of Aquementas to Linken in Marshal's Refuge.
- chain: preQuestSingle=[4005] nextQuestInChain=3962

## 4005 Aquementas  [ql 54 req 47] xp=5450 
- start: Eridan Bluewind(npc 9116) @ Felwood 51.4,81.5
- end: J.D. Collie @ Un Goro Crater 41.9,2.7
- obj: Take the Book of Aquor, the Silvery Claws, and the Irontree Heart to Tanaris.
- obj: 
  - drop:Silver Totem of Aquementas: Aquementas L54-54 normal @ Tanaris 70.4,49.9
- chain: preQuestSingle=[4084] nextQuestInChain=3961

## 4084 Silver Heart  [ql 54 req 47] xp=5450 
- start: Eridan Bluewind(npc 9116) @ Felwood 51.4,81.5
- end: Eridan Bluewind @ Felwood 51.4,81.5
- obj: Collect 11 Silvery Claws and 1 Irontree Heart for Eridan Bluewind in Felwood.
  - drop:Silvery Claws: Angerclaw Bear L47-48 normal @ Felwood 47.6,80.0
  - drop:Silvery Claws: Angerclaw Grizzly L51-52 normal @ Felwood 55.9,18.0
  - drop:Silvery Claws: Angerclaw Mauler L49-50 normal @ Felwood 42.1,48.1
  - drop:Silvery Claws: Felpaw Wolf L47-48 normal @ Felwood 49.0,83.0
  - drop:Silvery Claws: Felpaw Scavenger L49-50 normal @ Felwood 44.4,41.9
  - drop:Silvery Claws: Felpaw Ravager L51-52 normal @ Felwood 57.2,19.9
  - drop:Silvery Claws: Death Howl L49-49 rare @ Felwood 50.6,79.8
  - drop:Silvery Claws: Mongress L50-50 rare @ Felwood 43.1,79.0
- chain: preQuestSingle=[3942] nextQuestInChain=4005

## 87494 Microcrystal Contamination  [ql 55 req 45] xp=5650 
- start: Torwa Pathfinder(npc 9619) @ Un Goro Crater 71.6,76.0
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Take the Crystal Infused Scale to Torwa Pathfinder.
  - drop:Crystal Infused Scale: Ravasaur L48-49 normal @ Un Goro Crater 63.1,72.4
  - drop:Crystal Infused Scale: Ravasaur Runner L49-50 normal @ Un Goro Crater 63.5,72.9
  - drop:Crystal Infused Scale: Ravasaur Hunter L49-50 normal @ Un Goro Crater 66.7,52.7
  - drop:Crystal Infused Scale: Venomhide Ravasaur L50-51 normal @ Un Goro Crater 68.3,52.2
  - drop:Crystal Infused Scale: Young Diemetradon L49-50 normal @ Un Goro Crater 66.0,31.6
  - drop:Crystal Infused Scale: Diemetradon L51-52 normal @ Un Goro Crater 52.2,59.7
  - drop:Crystal Infused Scale: Elder Diemetradon L53-55 normal @ Un Goro Crater 35.1,57.9
  - drop:Crystal Infused Scale: Fledgling Pterrordax L48-50 normal @ Un Goro Crater 76.0,44.3

## 4289 The Apes of Un'Goro  [ql 55 req 47] xp=5650 
- start: Torwa Pathfinder(npc 9619) @ Un Goro Crater 71.6,76.0
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Bring 2 Un'Goro Gorilla Pelts, 2 Un'Goro Stomper Pelts, and 2 Un'Goro Thunderer Pelts to Torwa Pathfinder at the entrance of Un'Goro Crater.
  - drop:Un'Goro Gorilla Pelt: Un'Goro Gorilla L50-51 normal @ Un Goro Crater 66.1,16.1
  - drop:Un'Goro Gorilla Pelt: Un'Goro Gorilla L50-51 normal @ ?
  - drop:Un'Goro Stomper Pelt: Un'Goro Stomper L51-52 normal @ Un Goro Crater 66.1,16.1
  - drop:Un'Goro Thunderer Pelt: Un'Goro Thunderer L52-53 normal @ Un Goro Crater 66.1,16.1
- chain: nextQuestInChain=4301

## 5150 Dadanga is Hungry!  [ql 55 req 47] xp=None REPEAT ELITE
- start: Dadanga(npc 9274) @ Un Goro Crater 43.6,7.2
- end: Dadanga @ Un Goro Crater 43.6,7.2
  - drop:Bloodpetal Sprout: Devilsaur L54-55 elite @ Un Goro Crater 41.0,27.5
  - drop:Bloodpetal Sprout: Ironhide Devilsaur L54-56 elite @ Un Goro Crater 57.3,61.8
  - drop:Bloodpetal Sprout: Tyrant Devilsaur L54-55 elite @ Un Goro Crater 62.2,46.9
  - drop:Bloodpetal Sprout: Stegodon L52-53 elite @ Un Goro Crater 34.2,70.7
  - drop:Bloodpetal Sprout: Plated Stegodon L52-54 elite @ Un Goro Crater 35.0,64.5
  - drop:Bloodpetal Sprout: Spiked Stegodon L53-54 elite @ Un Goro Crater 35.6,74.9
  - drop:Bloodpetal Sprout: Ravasaur L48-49 normal @ Un Goro Crater 63.1,72.4
  - drop:Bloodpetal Sprout: Ravasaur Runner L49-50 normal @ Un Goro Crater 63.5,72.9

## 4501 Beware of Pterrordax  [ql 55 req 49] xp=5650 
- start: Beware of Pterrordax(object 174682) @ Un Goro Crater 43.5,8.4
- end: Spraggle Frock @ Un Goro Crater 43.6,8.5
- obj: Kill 10 Pterrordax and 15 Frenzied Pterrordax, then speak to Spraggle Frock at Marshal's Refuge.
  - kill: Pterrordax L50-52 normal @ Un Goro Crater 52.2,59.4
  - kill: Frenzied Pterrordax L51-54 normal @ Un Goro Crater 32.1,46.7

## 4502 Volcanic Activity  [ql 55 req 49] xp=5650 ELITE
- start: Liv Rizzlefix(npc 8496) @ The Barrens 62.5,38.7
- end: Liv Rizzlefix @ The Barrens 62.5,38.7
- obj: Collect 9 samples of Un'Goro Ash from the fire elementals around the volcano in Un'Goro Crater, and return them to Liv Rizzlefix in Ratchet.
  - drop:Un'Goro Ash: Scorching Elemental L53-54 normal @ Un Goro Crater 50.8,48.6
  - drop:Un'Goro Ash: Living Blaze L54-55 normal @ Un Goro Crater 50.0,49.4
  - drop:Un'Goro Ash: Blazerunner L56-56 elite @ Un Goro Crater 49.4,49.3
  - drop:Un'Goro Ash: Blazing Invader L54-56 normal @ Un Goro Crater 43.8,47.8
  - drop:Un'Goro Ash: Baron Charr L58-58 rare-elite @ Un Goro Crater 43.8,48.1

## 4301 The Mighty U'cha  [ql 55 req 50] xp=5650 
- start: Torwa Pathfinder(npc 9619) @ Un Goro Crater 71.6,76.0
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Bring U'cha's Pelt to Torwa Pathfinder at the entrance of Un'Goro Crater.
  - drop:U'cha's Pelt: U'cha L55-55 normal @ Un Goro Crater 68.1,12.6
- chain: preQuestSingle=[4289]

## 4491 A Little Help From My Friends  [ql 55 req 50] xp=5650 
- start: Ringo(npc 9999) @ Un Goro Crater 51.9,49.9
- end: Spraggle Frock @ Un Goro Crater 43.6,8.5
- obj: Lead Ringo to Spraggle Frock at Marshal's Refuge.
- obj: 
- chain: preQuestSingle=[4492]

## 4492 Lost!  [ql 55 req 50] xp=2800 
- start: Spraggle Frock(npc 9997) @ Un Goro Crater 43.6,8.5
- end: Ringo @ Un Goro Crater 51.9,49.9
- obj: Find Ringo at Fire Plume Ridge.
- chain: nextQuestInChain=4491

## 87492 Uncanny Crystal  [ql 55 req 50] xp=5650 
- start: Torwa Pathfinder(npc 9619) @ Un Goro Crater 71.6,76.0
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Bring 1 Damaged Blue Crystal back to Torwa Pathfinder.
  - loot:Damaged Blue Crystal: object Damaged Blue Crystal @ Un Goro Crater 66.2,75.1

## 974 Finding the Source  [ql 55 req 51] xp=5650 
- start: Krakle(npc 10302) @ Un Goro Crater 30.9,50.4
- end: Krakle @ Un Goro Crater 30.9,50.4
- obj: Krakle in Un'Goro Crater wants you to find the hottest area of Fire Plume Ridge.
- obj: 
- chain: nextQuestInChain=980

## 980 The New Springs  [ql 55 req 51] xp=2800 
- start: Krakle(npc 10302) @ Un Goro Crater 30.9,50.4
- end: Donova Snowden @ Winterspring 31.3,45.2
- obj: Travel to Winterspring and speak with Donova Snowden.
- chain: preQuestSingle=[974] nextQuestInChain=4842

## 92020 Hol'anyee's Big Book of Big Lizards  [ql 55 req 55] xp=560 
- start: Hol'anyee Marshal(npc 9271) @ Un Goro Crater 43.9,7.2
- end: Tiala Whitemane @ Mount Hyjal 68.8,50.6
- obj: Take Hol'anyee's Big Book of Big Lizards to a druid at the summit of Mount Hyjal.

## 3962 It's Dangerous to Go Alone  [ql 56 req 47] xp=7300 ELITE
- start: Linken(npc 8737) @ Un Goro Crater 44.7,8.1
- end: Linken @ Un Goro Crater 44.7,8.1
- obj: Travel to Fire Plume Ridge, south of Marshal's Refuge.
- obj: 
  - kill: Blazerunner L56-56 elite @ Un Goro Crater 49.4,49.3
  - loot:Golden Flame: object Ornate Chest @ Un Goro Crater 50.3,50.0
- chain: preQuestSingle=[3961]

## 4292 The Bait for Lar'korwi  [ql 56 req 48] xp=7300 
- start: Torwa Pathfinder(npc 9619) @ Un Goro Crater 71.6,76.0
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Using the contents of Torwa's Pouch, summon Lar'korwi and defeat him. Then bring Lar'korwi's Head to Torwa Pathfinder near the entrance to Un'Goro Crater.
  - drop:Lar'korwi's Head: Lar'korwi L56-56 normal @ Un Goro Crater 79.7,49.8
- chain: preQuestSingle=[4291]

## 8681 Thunderhorn the Elder  [ql 60 req 1] xp=None 
- start: Elder Thunderhorn(npc 15583) @ Un Goro Crater 50.4,76.1
- end: Elder Thunderhorn @ Un Goro Crater 50.4,76.1

## 94399 Ravasaur Provisions  [ql 60 req 58] xp=None 
- start: Mor'vek(npc 11701) @ ?
- end: Mor'vek @ ?
- obj: Collect 5 Diemetradon Meats and 5 Pterrodax Meats for Mor'vek in Un'Goro Crater.
  - drop:Diemetradon Meat: Young Diemetradon L49-50 normal @ Un Goro Crater 66.0,31.6
  - drop:Diemetradon Meat: Diemetradon L51-52 normal @ Un Goro Crater 52.2,59.7
  - drop:Diemetradon Meat: Elder Diemetradon L53-55 normal @ Un Goro Crater 35.1,57.9
  - drop:Pterrordax Meat: Fledgling Pterrordax L48-50 normal @ Un Goro Crater 76.0,44.3
  - drop:Pterrordax Meat: Pterrordax L50-52 normal @ Un Goro Crater 52.2,59.4
  - drop:Pterrordax Meat: Frenzied Pterrordax L51-54 normal @ Un Goro Crater 32.1,46.7
