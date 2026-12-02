# H quests: Stonetalon Mountains (406) — 42 quests

## 1061 The Spirits of Stonetalon  [ql 17 req 13] xp=315 
- start: Zor Lonetree(npc 4047) @ Orgrimmar 38.9,38.4
- end: Seereth Stonebreak @ The Barrens 35.3,27.9
- obj: Speak with Seereth Stonebreak in the Stonetalon Mountains.
- chain: nextQuestInChain=1062 breadcrumbForQuestId=1062

## 6401 Kaya's Alive  [ql 18 req 12] xp=1000 
- start: Makaba Flathoof(npc 11857) @ The Barrens 35.2,27.8
- end: Tammra Windfield @ Stonetalon Mountains 47.5,58.4
- obj: Tell Tammra Windfield in Sun Rock Retreat the good news.
- obj: 
- chain: preQuestSingle=[6523]

## 6523 Protect Kaya  [ql 18 req 12] xp=1350 
- start: Kaya Flathoof(npc 11856) @ Stonetalon Mountains 73.5,85.6
- end: Makaba Flathoof @ The Barrens 35.2,27.8
- obj: Escort Kaya Flathoof to Camp Aparaje, and then return to Makaba Flathoof near the southeastern edge of Stonetalon.
- obj: 
- chain: nextQuestInChain=6401

## 6548 Avenge My Village  [ql 18 req 12] xp=1350 
- start: Makaba Flathoof(npc 11857) @ The Barrens 35.2,27.8
- end: Makaba Flathoof @ The Barrens 35.2,27.8
- obj: Kill 8 Grimtotem Ruffians and 6 Grimtotem Mercenaries, and then return to Makaba Flathoof near the southeastern edge of Stonetalon.
- obj: 
  - kill: Grimtotem Ruffian L14-15 normal @ Stonetalon Mountains 82.0,87.2
  - kill: Grimtotem Mercenary L14-15 normal @ Stonetalon Mountains 82.2,87.9
- chain: nextQuestInChain=6629

## 6629 Kill Grundig Darkcloud  [ql 18 req 12] xp=1350 
- start: Makaba Flathoof(npc 11857) @ The Barrens 35.2,27.8
- end: Makaba Flathoof @ The Barrens 35.2,27.8
- obj: Kill Grundig Darkcloud and 6 Grimtotem Brutes, and return to Makaba Flathoof near the southeastern edge of Stonetalon.
- obj: 
  - kill: Grundig Darkcloud L18-18 normal @ Stonetalon Mountains 73.7,86.1
  - kill: Grimtotem Brute L15-16 normal @ Stonetalon Mountains 76.7,86.1
- chain: preQuestSingle=[6548]

## 1063 The Elder Crone  [ql 18 req 13] xp=680 
- start: Seereth Stonebreak(npc 4049) @ The Barrens 35.3,27.9
- end: Magatha Grimtotem @ Thunder Bluff 69.8,30.9
- obj: Speak with Magatha in Thunder Bluff.
- chain: preQuestSingle=[1062] nextQuestInChain=1064

## 6421 Boulderslide Ravine  [ql 18 req 14] xp=1350 
- start: Mor'rogal(npc 11861) @ Stonetalon Mountains 47.2,64.0
- end: Mor'rogal @ Stonetalon Mountains 47.2,64.0
- obj: Explore deep into the cave at Boulderslide Ravine and bring back 10 Resonite Crystals for Mor'rogal at Sun Rock Retreat to investigate.
  - loot:Resonite Crystal: object Resonite Crystal @ Stonetalon Mountains 59.6,91.2
  - loot:Resonite Crystal: object Resonite Crystal @ Stonetalon Mountains 59.3,91.3
  - loot:Resonite Crystal: object Resonite Crystal @ Stonetalon Mountains 59.7,91.5
- chain: nextQuestInChain=6481

## 1062 Goblin Invaders  [ql 19 req 13] xp=1450 
- start: Seereth Stonebreak(npc 4049) @ The Barrens 35.3,27.9
- end: Seereth Stonebreak @ The Barrens 35.3,27.9
- obj: Kill 15 Venture Co. Loggers, then return to Seereth Stonebreak on the border of Stonetalon and the Barrens.
  - kill: Venture Co. Logger L18-19 normal @ Stonetalon Mountains 67.2,51.9
- chain: breadcrumbs=[1061]

## 6461 Blood Feeders  [ql 19 req 13] xp=1450 
- start: Xen'Zilla(npc 12816) @ Stonetalon Mountains 71.2,95.0
- end: Xen'Zilla @ Stonetalon Mountains 71.2,95.0
- obj: Xen'zilla at Malaka'Jin needs you to kill 10 Deepmoss Creepers and 7 Deepmoss Venomspitters.
  - kill: Deepmoss Creeper L16-17 normal @ Stonetalon Mountains 59.4,78.9
  - kill: Deepmoss Venomspitter L17-18 normal @ Stonetalon Mountains 55.7,61.0

## 6542 Report to Kadrak  [ql 19 req 17] xp=145 
- start: Darn Talongrip(npc 11821) @ Stonetalon Mountains 73.2,94.9
- end: Kadrak @ The Barrens 48.1,5.4
- obj: Report to Kadrak at the watch tower in northern Barrens.
- chain: nextQuestInChain=6543 breadcrumbForQuestId=6543

## 78149 Fury of the Land  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Scrolls(object 409711) @ Stonetalon Mountains 74.4,85.7
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Fury of the Land: object Scrolls @ Stonetalon Mountains 74.4,85.7

## 6481 Earthen Arise  [ql 20 req 14] xp=1550 ELITE
- start: Mor'rogal(npc 11861) @ Stonetalon Mountains 47.2,64.0
- end: Mor'rogal @ Stonetalon Mountains 47.2,64.0
- obj: Open the Resonite cask with the Enchanted Resonite Crystal, and then slay Goggeroc. Return to Mor'rogal with the news and Enchanted Resonite Crystal.
  - kill: Goggeroc L20-20 elite @ Stonetalon Mountains 57.4,89.4
- chain: preQuestSingle=[6421]

## 1511 Ken'zigla's Draught  [ql 20 req 20] xp=1550 CLASS:256
- start: Ken'zigla(npc 4197) @ Stonetalon Mountains 73.2,95.1
- end: Grunt Logmar @ The Barrens 44.6,59.3
- obj: Bring Ken'zigla's Draught to Grunt Logmar at Camp Taurajo.
- chain: preQuestSingle=[1510] nextQuestInChain=1515 exclusiveTo=[1472]

## 6284 Arachnophobia  [ql 21 req 15] xp=1650 ELITE
- start: Wanted Poster: Besseleth(object 177904) @ Stonetalon Mountains 59.1,75.7
- end: Maggran Earthbinder @ Stonetalon Mountains 47.2,61.2
- obj: Kill Besseleth and bring Besseleth's Fang to Maggran at Sun Rock Retreat.
  - drop:Besseleth's Fang: Besseleth L21-21 elite @ Stonetalon Mountains 53.3,72.5

## 1093 Super Reaper 6000  [ql 21 req 16] xp=1650 
- start: Ziz Fizziks(npc 4201) @ Stonetalon Mountains 59.0,62.6
- end: Ziz Fizziks @ Stonetalon Mountains 59.0,62.6
- obj: Get the Super Reaper 6000 Blueprints for Ziz Fizziks in the Stonetalon Mountains.
  - drop:Super Reaper 6000 Blueprints: Venture Co. Operator L19-20 normal @ Stonetalon Mountains 68.6,51.2
- chain: nextQuestInChain=1094 breadcrumbs=[1483]

## 1094 Further Instructions  [ql 21 req 16] xp=830 
- start: Ziz Fizziks(npc 4201) @ Stonetalon Mountains 59.0,62.6
- end: Sputtervalve @ The Barrens 63.0,37.2
- obj: Deliver the Sealed Envelope to Sputtervalve in the Barrens.
- chain: preQuestSingle=[1093] nextQuestInChain=1095

## 1090 Gerenzo's Orders  [ql 22 req 17] xp=2200 
- start: Piznik(npc 4276) @ Stonetalon Mountains 71.9,60.0
- end: Piznik @ Stonetalon Mountains 71.9,60.0
- obj: Get the mysterious ore from Piznik after he finishes mining it.
  - kill: Piznik L20-20 normal @ Stonetalon Mountains 71.9,60.0
- chain: nextQuestInChain=1092

## 1092 Gerenzo's Orders  [ql 22 req 17] xp=1300 
- start: Piznik(npc 4276) @ Stonetalon Mountains 71.9,60.0
- end: Ziz Fizziks @ Stonetalon Mountains 59.0,62.6
- obj: Deliver the Unidentified Ore to Ziz Fizziks in the Stonetalon Mountains.
- chain: preQuestSingle=[1090]

## 6562 Trouble in the Deeps  [ql 22 req 17] xp=435 DUNGEON
- start: Tsunaman(npc 11862) @ Stonetalon Mountains 47.4,64.2
- end: Je'neu Sancrea @ Ashenvale 11.6,34.3
- obj: Speak to Je'neu Sancrea in Ashenvale.
- chain: nextQuestInChain=6563 breadcrumbForQuestId=6563

## 78270 Goblin Lockpicks  [ql 23 req 1] xp=None CLASS:8 ELITE
- start: Veenix(npc 4086) @ Stonetalon Mountains 58.2,51.7
- end: Veenix @ Stonetalon Mountains 58.2,51.7
- obj: Find The Horn of Xelthos inside of Shadowfang Keep. Then, return it to C's dead drop near Pyrewood Village.
  - drop:Venture Co. Work Order: Venture Co. Deforester L19-20 normal @ Stonetalon Mountains 67.8,53.4
  - drop:Venture Co. Work Order: Venture Co. Operator L19-20 normal @ Stonetalon Mountains 68.6,51.2
  - drop:Venture Co. Work Order: Venture Co. Logger L18-19 normal @ Stonetalon Mountains 67.2,51.9
  - drop:Venture Co. Work Order: Venture Co. Engineer L20-21 normal @ Stonetalon Mountains 63.9,39.4
  - drop:Venture Co. Work Order: Venture Co. Machine Smith L21-22 normal @ Stonetalon Mountains 63.6,40.1
  - drop:Venture Co. Work Order: Foreman Rigger L24-24 rare-elite @ Stonetalon Mountains 66.7,52.3

## 1068 Shredding Machines  [ql 23 req 13] xp=1850 
- start: Seereth Stonebreak(npc 4049) @ The Barrens 35.3,27.9
- end: Seereth Stonebreak @ The Barrens 35.3,27.9
- obj: Kill the shredders XT:4 and XT:9, then return to Seereth Stonebreak at the border of the Stonetalon Mountains and the Barrens.
  - kill: XT:4 L23-23 normal @ Stonetalon Mountains 67.2,46.7
  - kill: XT:9 L23-23 normal @ Stonetalon Mountains 64.1,56.6
- chain: preQuestSingle=[1062]

## 6301 Cycle of Rebirth  [ql 23 req 17] xp=1400 
- start: Tammra Windfield(npc 11864) @ Stonetalon Mountains 47.5,58.4
- end: Tammra Windfield @ Stonetalon Mountains 47.5,58.4
- obj: Tammra Windfield at Sun Rock Retreat wants you to gather 10 Gaea Seeds.
  - loot:Gaea Seed: object Gaea Seed @ Stonetalon Mountains 48.8,40.7
- chain: nextQuestInChain=6381

## 79980 Scramble  [ql 24 req 14] xp=195 
- start: Pocket Litter(object 424005) @ Stonetalon Mountains 40.8,52.6
- end: Mound of Dirt @ Stonetalon Mountains 39.6,49.8
- obj: Find what awaits you.
- chain: preQuestSingle=[79192] nextQuestInChain=79974

## 6381 New Life  [ql 25 req 17] xp=2000 
- start: Tammra Windfield(npc 11864) @ Stonetalon Mountains 47.5,58.4
- end: Tammra Windfield @ Stonetalon Mountains 47.5,58.4
- obj: Plant 10 Gaea Seeds in Gaea Dirt Mounds, and then return the remaining Enchanted Gaea Seeds to Tammra at Sun Rock Retreat.
- chain: preQuestSingle=[6301]

## 6393 Elemental War  [ql 25 req 19] xp=2000 
- start: Tsunaman(npc 11862) @ Stonetalon Mountains 47.4,64.2
- end: Tsunaman @ Stonetalon Mountains 47.4,64.2
- obj: Bring 10 Incendrites to Tsunaman at Sun Rock Retreat.
  - drop:Incendrites: Rogue Flame Spirit L23-24 normal @ Stonetalon Mountains 37.0,53.4
  - drop:Incendrites: Burning Ravager L24-25 normal @ Stonetalon Mountains 30.6,65.7
  - drop:Incendrites: Burning Destroyer L26-27 normal @ Stonetalon Mountains 32.9,73.2

## 1087 Cenarius' Legacy  [ql 25 req 20] xp=1500 
- start: Braelyn Firehand(npc 4198) @ Stonetalon Mountains 45.9,60.4
- end: Braelyn Firehand @ Stonetalon Mountains 45.9,60.4
- obj: Kill 4 Sons of Cenarius, 4 Daughters of Cenarius and 4 Cenarion Botanists for Braelyn Firehand near Sun Rock Retreat.
  - kill: Son of Cenarius L24-25 normal @ Stonetalon Mountains 36.5,12.6
  - kill: Daughter of Cenarius L23-25 normal @ Stonetalon Mountains 36.4,13.0
  - kill: Cenarion Botanist L23-24 normal @ Stonetalon Mountains 36.0,13.5
- chain: nextQuestInChain=1088

## 6282 Harpies Threaten  [ql 26 req 18] xp=2100 
- start: Maggran Earthbinder(npc 11860) @ Stonetalon Mountains 47.2,61.2
- end: Maggran Earthbinder @ Stonetalon Mountains 47.2,61.2
- obj: Maggran Earthbinder in Sun Rock Retreat wants you to slay 7 Bloodfury Harpies, 7 Bloodfury Ambushers, 7 Bloodfury Slayers and 7 Bloodfury Roguefeathers.
  - kill: Bloodfury Harpy L23-24 normal @ Stonetalon Mountains 33.3,60.1
  - kill: Bloodfury Ambusher L23-24 normal @ Stonetalon Mountains 30.7,61.7
  - kill: Bloodfury Slayer L25-26 normal @ Stonetalon Mountains 32.4,69.0
  - kill: Bloodfury Roguefeather L25-26 normal @ Stonetalon Mountains 33.3,68.8
- chain: nextQuestInChain=6283

## 6283 Bloodfury Bloodline  [ql 26 req 18] xp=2100 ELITE
- start: Maggran Earthbinder(npc 11860) @ Stonetalon Mountains 47.2,61.2
- end: Maggran Earthbinder @ Stonetalon Mountains 47.2,61.2
- obj: Maggran at Sun Rock Retreat wishes you to slay Bloodfury Ripper and bring her remains as proof of your deed.
  - drop:Bloodfury Ripper's Remains: Bloodfury Ripper L26-26 elite @ Stonetalon Mountains 30.8,61.9
- chain: preQuestSingle=[6282]

## 86576 Bloodfury Trinkets  [ql 26 req 18] xp=2100 ELITE
- start: Maggran Earthbinder(npc 11860) @ Stonetalon Mountains 47.2,61.2
- end: Mor'rogal @ Stonetalon Mountains 47.2,64.0
- obj: Bring 15 Glittering Sunstones to Mor'rogal.
  - drop:Glittering Sunstone: Bloodfury Harpy L23-24 normal @ Stonetalon Mountains 33.3,60.1
  - drop:Glittering Sunstone: Bloodfury Roguefeather L25-26 normal @ Stonetalon Mountains 33.3,68.8
  - drop:Glittering Sunstone: Bloodfury Slayer L25-26 normal @ Stonetalon Mountains 32.4,69.0
  - drop:Glittering Sunstone: Bloodfury Ambusher L23-24 normal @ Stonetalon Mountains 30.7,61.7
  - drop:Glittering Sunstone: Bloodfury Windcaller L24-25 normal @ Stonetalon Mountains 32.5,62.6
  - drop:Glittering Sunstone: Bloodfury Storm Witch L26-27 normal @ Stonetalon Mountains 29.4,69.0
  - drop:Glittering Sunstone: Sister Riven L28-28 rare-elite @ Stonetalon Mountains 29.6,69.4
  - drop:Glittering Sunstone: Bloodfury Ripper L26-26 elite @ Stonetalon Mountains 30.8,61.9

## 1058 Jin'Zil's Forest Magic  [ql 26 req 20] xp=2100 ELITE
- start: Witch Doctor Jin'Zil(npc 3995) @ Stonetalon Mountains 74.5,97.9
- end: Witch Doctor Jin'Zil @ Stonetalon Mountains 74.5,97.9
- obj: Witch Doctor Jin'Zil at Malaka'jin wants 5 portions of Stonetalon Sap, 5 Twilight Whiskers, 30 Courser Eyes and a Fey Dragon Scale.
  - drop:Stonetalon Sap: Sap Beast L22-23 normal @ Stonetalon Mountains 36.3,17.5
  - drop:Twilight Whisker: Twilight Runner L23-24 normal @ Stonetalon Mountains 33.6,10.9
  - drop:Courser Eye: Antlered Courser L22-23 normal @ Stonetalon Mountains 43.8,20.5
  - drop:Courser Eye: Great Courser L24-25 normal @ Stonetalon Mountains 38.8,11.1
  - drop:Fey Dragon Scale: Fey Dragon L24-25 normal @ Stonetalon Mountains 38.6,17.3
  - drop:Fey Dragon Scale: Wily Fey Dragon L26-27 normal @ Stonetalon Mountains 33.1,13.2
  - drop:Fey Dragon Scale: Nal'taszar L30-30 rare-elite @ Stonetalon Mountains 25.6,11.5

## 97538 Pigments for Paints  [ql 26 req 20] xp=2100 
- start: Tah Winterhoof(npc 3024) @ Thunder Bluff 54.1,47.0
- end: Tah Winterhoof @ Thunder Bluff 54.1,47.0
- obj: Tah Winterhoof in Thunder Bluff wants 30 Mirkweed Pods from Mirkfallon Lake.
  - loot:Mirkweed Pods: object Mirkweed @ Stonetalon Mountains 48.5,40.2
  - loot:Mirkweed Pods: object Dried Mirkweed Pile @ Stonetalon Mountains 48.6,39.7

## 1095 Further Instructions  [ql 27 req 16] xp=1100 
- start: Sputtervalve(npc 3442) @ The Barrens 63.0,37.2
- end: Ziz Fizziks @ Stonetalon Mountains 59.0,62.6
- obj: Bring the new orders to Ziz Fizziks in the Stonetalon Mountains.
- chain: preQuestSingle=[1094] nextQuestInChain=1096

## 1096 Gerenzo Wrenchwhistle  [ql 27 req 16] xp=2200 
- start: Ziz Fizziks(npc 4201) @ Stonetalon Mountains 59.0,62.6
- end: Ziz Fizziks @ Stonetalon Mountains 59.0,62.6
- obj: Bring Gerenzo Wrenchwhistle's Mechanical Arm to Ziz Fizziks in the Stonetalon Mountains.
  - drop:Gerenzo's Mechanical Arm: Gerenzo Wrenchwhistle L27-27 normal @ Stonetalon Mountains 63.5,40.0
- chain: preQuestSingle=[1095]

## 5881 Calling in the Reserves  [ql 28 req 23] xp=1150 
- start: Maggran Earthbinder(npc 11860) @ Stonetalon Mountains 47.2,61.2
- end: Grish Longrunner @ Thousand Needles 31.9,21.7
- obj: Maggran wishes you to deliver a letter to Grish Longrunner at the Great Lift in the Barrens.

## 1088 Ordanus  [ql 29 req 20] xp=2350 
- start: Braelyn Firehand(npc 4198) @ Stonetalon Mountains 45.9,60.4
- end: Braelyn Firehand @ Stonetalon Mountains 45.9,60.4
- obj: Bring Ordanus' head to Braelyn Firehand near Sun Rock Retreat.
  - drop:Ordanus' Head: Keeper Ordanus L29-29 normal @ Ashenvale 62.0,51.4
- chain: preQuestSingle=[1087] nextQuestInChain=1089

## 1089 The Den  [ql 29 req 20] xp=2950 
- start: Braelyn Firehand(npc 4198) @ Stonetalon Mountains 45.9,60.4
- end: Talon Den Hoard @ Stonetalon Mountains 26.6,10.9
- obj: Travel to the Den on Stonetalon Peak. Using the Gatekeeper's Key, obtain the druids' hidden items. Use these items to open the Talon Den Hoard.
  - loot:Sleepers' Key: object Sleepers' Cache @ Stonetalon Mountains 25.6,11.4
  - loot:Claw Key: object Druids' Cache @ Stonetalon Mountains 29.6,15.8
  - loot:Barrow Key: object Barrow Cache @ Stonetalon Mountains 28.0,13.8
- chain: preQuestSingle=[1088]

## 1154 Test of Lore  [ql 30 req 25] xp=1850 
- start: Braug Dimspirit(npc 4489) @ Stonetalon Mountains 78.8,45.7
- end: Braug Dimspirit @ Stonetalon Mountains 78.8,45.7
- obj: Find the Legacy of the Aspects and return it to Braug Dimspirit near the entrance to Talondeep Path in Stonetalon Mountains.
  - loot:Legacy of the Aspects: object The Legacy of the Aspects @ Ashenvale 75.6,74.4
- chain: preQuestSingle=[1152] nextQuestInChain=6627

## 1159 Test of Lore  [ql 30 req 25] xp=1200 
- start: Braug Dimspirit(npc 4489) @ Stonetalon Mountains 78.8,45.7
- end: Parqual Fintallas @ Undercity 57.8,65.4
- obj: Find Parqual Fintallas in Undercity.
- chain: preQuestSingle=[6627] nextQuestInChain=1160

## 6627 Test of Lore  [ql 30 req 25] xp=245 
- start: Braug Dimspirit(npc 4489) @ Stonetalon Mountains 78.8,45.7
- end: Braug Dimspirit @ Stonetalon Mountains 78.8,45.7
- obj: Answer Braug Dimspirit's question successfully and then speak to him again. He will remain in Stonetalon Mountains when you are ready.
  - kill: Braug Dimspirit L35-35 normal @ Stonetalon Mountains 78.8,45.7
- chain: preQuestSingle=[1154] nextQuestInChain=1159

## 79974 Wet Job  [ql 32 req 14] xp=2550 
- start: Mound of Dirt(object 424012) @ Stonetalon Mountains 39.6,49.8
- end: Carved Figurine @ Loch Modan 49.4,12.9
- obj: Dusting off a messenger bag emerging from the soil, you find a parchment nestled among the supplies.
- chain: preQuestSingle=[79980] nextQuestInChain=79975

## 80001 Rekindle  [ql 40 req 1] xp=None 
- start: Firepit(object 424082) @ Stonetalon Mountains 40.6,52.4
- end: Firepit @ Stonetalon Mountains 40.6,52.4
  - loot:Simple Wood: object Dirt-stained Map @ Mulgore 59.8,82.2
  - drop:Flint and Tinder: Horizon Scout Crewman L42-42 normal @ Azshara 52.6,88.3
  - loot:Flint and Tinder: object Dirt-stained Map @ Mulgore 59.8,82.2

## 97446 Your First Riding Kodo  [ql 40 req 40] xp=None RACE:32
- start: Tylana Clawhoof(npc 269152) @ Stonetalon Mountains 46.1,59.9
- end: Tylana Clawhoof @ Stonetalon Mountains 46.1,59.9
- obj: Inspect the riding kodos to choose your first mount.
  - kill: Grey Riding Kodo L1-1 normal @ Stonetalon Mountains 46.2,59.8
  - kill: Brown Riding Kodo L1-1 normal @ Stonetalon Mountains 46.3,59.8
  - kill: White Riding Kodo L1-1 normal @ Stonetalon Mountains 46.1,59.8
  - kill: Lavender Riding Kodo L1-1 normal @ Stonetalon Mountains 46.4,59.8
- chain: exclusiveTo=[95511, 96982, 96989, 96994, 96996, 96997, 97017, 97045, 97046, 97171, 98166, 99326]
