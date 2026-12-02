# A quests: Redridge Mountains (44) — 64 quests

## 120 Messenger to Stormwind  [ql 14 req 14] xp=490 
- start: Magistrate Solomon(npc 344) @ Redridge Mountains 24.9,44.5
- end: General Marcus Jonathan @ Stormwind City 69.2,82.7
- obj: Magistrate Solomon has given you a report which must be delivered to General Marcus Jonathan in Stormwind. The judge wants you to return to him as soon as the delivery has been made.
- chain: nextQuestInChain=121

## 121 Messenger to Stormwind  [ql 14 req 14] xp=245 
- start: General Marcus Jonathan(npc 466) @ Stormwind City 69.2,82.7
- end: Magistrate Solomon @ Redridge Mountains 24.9,44.5
- obj: Take General Marcus Jonathan's letter of response to Magistrate Solomon in Lakeshire.
- chain: preQuestSingle=[120] nextQuestInChain=143

## 143 Messenger to Westfall  [ql 14 req 14] xp=490 
- start: Magistrate Solomon(npc 344) @ Redridge Mountains 24.9,44.5
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Magistrate Solomon wants you to take his written plea to Gryan Stoutmantle in Westfall.
- chain: preQuestSingle=[121] nextQuestInChain=144

## 144 Messenger to Westfall  [ql 14 req 14] xp=245 
- start: Gryan Stoutmantle(npc 234) @ Westfall 56.3,47.5
- end: Magistrate Solomon @ Redridge Mountains 24.9,44.5
- obj: Return to Magistrate Solomon with Gryan Stoutmantle's response.
- chain: preQuestSingle=[143] nextQuestInChain=145

## 1097 Elmore's Task  [ql 15 req 9] xp=105 
- start: Verner Osgood(npc 415) @ Redridge Mountains 25.9,47.3; Smith Argus(npc 514) @ Elwynn Forest 41.7,65.5
- end: Grimand Elmore @ Stormwind City 59.7,33.8
- obj: Speak with Grimand Elmore.
- chain: nextQuestInChain=353 breadcrumbForQuestId=353

## 116 Dry Times  [ql 15 req 12] xp=1050 
- start: Barkeep Daniels(npc 346) @ Redridge Mountains 21.4,44.0
- end: Barkeep Daniels @ Redridge Mountains 21.4,44.0
- obj: Barkeep Daniels of Lakeshire needs a keg of Thunderbrew Lager, a cask of Merlot, a bottle of Moonshine and a skin of Sweet Rum.

## 129 A Free Lunch  [ql 15 req 12] xp=540 
- start: Darcy(npc 379) @ Redridge Mountains 21.5,44.3
- end: Guard Parker @ Redridge Mountains 10.4,71.3
- obj: Bring Parker's lunch to Guard Parker. He patrols the road leading to Darkshire.
- chain: nextQuestInChain=130

## 130 Visit the Herbalist  [ql 15 req 12] xp=270 
- start: Guard Parker(npc 464) @ Redridge Mountains 10.4,71.3
- end: Martie Jainrose @ Redridge Mountains 16.8,46.3
- obj: Speak with the Redridge Herbalist, Martie Jainrose.
- chain: preQuestSingle=[129] nextQuestInChain=131

## 131 Delivering Daffodils  [ql 15 req 12] xp=270 
- start: Martie Jainrose(npc 342) @ Redridge Mountains 16.8,46.3
- end: Darcy @ Redridge Mountains 21.5,44.3
- obj: Give Darcy the Daffodil Bouquet.
- chain: preQuestSingle=[130]

## 3741 Hilary's Necklace  [ql 15 req 12] xp=1350 
- start: Shawn(npc 8965) @ Redridge Mountains 24.2,53.6
- end: Hilary @ Redridge Mountains 24.1,53.6
- obj: Find Hilary's Necklace, and return it to Hilary in Lakeshire.
  - loot:Hilary's Necklace: object Glinting Mud @ Redridge Mountains 23.9,53.9

## 244 Encroaching Gnolls  [ql 16 req 11] xp=290 
- start: Guard Parker(npc 464) @ Redridge Mountains 10.4,71.3
- end: Deputy Feldon @ Redridge Mountains 25.6,60.0
- obj: Report to Deputy Feldon.
- chain: nextQuestInChain=246

## 125 The Lost Tools  [ql 16 req 15] xp=880 
- start: Foreman Oslow(npc 341) @ Redridge Mountains 27.1,48.6
- end: Foreman Oslow @ Redridge Mountains 27.1,48.6
- obj: Foreman Oslow of Lakeshire wants you to retrieve his toolbox from the bottom of Lake Everstill.
  - loot:Oslow's Toolbox: object Sunken Chest @ Redridge Mountains 36.4,54.7
- chain: nextQuestInChain=89

## 246 Assessing the Threat  [ql 17 req 11] xp=950 
- start: Deputy Feldon(npc 1070) @ Redridge Mountains 25.6,60.0
- end: Deputy Feldon @ Redridge Mountains 25.6,60.0
- obj: Kill 10 Redridge Mongrels and 6 Redridge Poachers, then report back to Deputy Feldon in Lakeshire.
  - kill: Redridge Mongrel L15-16 normal @ Redridge Mountains 21.1,72.3
  - kill: Redridge Poacher L16-17 normal @ Redridge Mountains 29.3,79.7
- chain: preQuestSingle=[244]

## 98407 Show of Force  [ql 17 req 11] xp=950 
- start: Deputy Feldon(npc 1070) @ Redridge Mountains 25.6,60.0
- end: Deputy Feldon @ Redridge Mountains 25.6,60.0
- obj: Collect 5 Spiked Collars from Redridge Thrashers for Deputy Feldon near Lakeshire.
  - drop:Spiked Collar: Redridge Thrasher L14-15 normal @ Redridge Mountains 12.5,67.3
- chain: preQuestSingle=[244]

## 119 Return to Verner  [ql 18 req 13] xp=680 
- start: Smith Argus(npc 514) @ Elwynn Forest 41.7,65.5
- end: Verner Osgood @ Redridge Mountains 25.9,47.3
- obj: Return to Verner Osgood in Redridge. Give him the Crate of Horseshoes.
- chain: preQuestSingle=[118]

## 118 The Price of Shoes  [ql 18 req 14] xp=340 
- start: Verner Osgood(npc 415) @ Redridge Mountains 25.9,47.3
- end: Smith Argus @ Elwynn Forest 41.7,65.5
- obj: Take Verner's Note to Smith Argus in Goldshire.
- chain: nextQuestInChain=119

## 122 Underbelly Scales  [ql 18 req 14] xp=1700 
- start: Verner Osgood(npc 415) @ Redridge Mountains 25.9,47.3
- end: Verner Osgood @ Redridge Mountains 25.9,47.3
- obj: Gather 6 Underbelly Whelp Scales from Black Dragon Whelps, and bring them to Verner Osgood in Redridge.
  - drop:Underbelly Whelp Scale: Black Dragon Whelp L17-18 normal @ Redridge Mountains 38.6,67.4
  - drop:Underbelly Whelp Scale: Snarlflare L18-18 rare @ Redridge Mountains 36.6,43.9
- chain: preQuestSingle=[119]

## 132 The Defias Brotherhood  [ql 18 req 14] xp=680 
- start: Wiley the Black(npc 266) @ Redridge Mountains 21.4,45.4
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Take Wiley's Note to Gryan Stoutmantle in Westfall.
- chain: preQuestSingle=[65] nextQuestInChain=135

## 92 Redridge Goulash  [ql 18 req 15] xp=1350 
- start: Chef Breanna(npc 343) @ Redridge Mountains 17.6,43.8
- end: Chef Breanna @ Redridge Mountains 17.6,43.8
- obj: Chef Breanna of Lakeshire wants five pieces of Tough Condor Meat, five Great Goretusk Snouts and five helpings of Crisp Spider Meat.
  - drop:Great Goretusk Snout: Bellygrub L24-24 normal @ Redridge Mountains 10.6,49.3
  - drop:Great Goretusk Snout: Great Goretusk L16-17 normal @ Redridge Mountains 24.2,55.0
  - drop:Great Goretusk Snout: Snort L38-38 normal @ Riverglades 66.6,17.3
  - drop:Tough Condor Meat: Dire Condor L18-19 normal @ Redridge Mountains 47.7,56.9
  - drop:Crisp Spider Meat: Venom Web Spider L19-20 normal @ Duskwood 38.5,34.2
  - drop:Crisp Spider Meat: Tarantula L15-16 normal @ Redridge Mountains 10.8,77.8
  - drop:Crisp Spider Meat: Greater Tarantula L19-20 normal @ Redridge Mountains 49.1,43.6
  - drop:Crisp Spider Meat: Pygmy Venom Web Spider L18-19 normal @ Duskwood 32.9,36.5

## 145 Messenger to Darkshire  [ql 18 req 18] xp=1000 
- start: Magistrate Solomon(npc 344) @ Redridge Mountains 24.9,44.5
- end: Lord Ello Ebonlocke @ Duskwood 71.9,46.4
- obj: Magistrate Solomon wants you to take a letter to Lord Ebonlocke in Darkshire.
- chain: preQuestSingle=[144] nextQuestInChain=146

## 146 Messenger to Darkshire  [ql 18 req 18] xp=340 
- start: Lord Ello Ebonlocke(npc 263) @ Duskwood 71.9,46.4
- end: Magistrate Solomon @ Redridge Mountains 24.9,44.5
- obj: Return to Magistrate Solomon with Lord Ebonlocke's letter of response.
- chain: preQuestSingle=[145]

## 89 The Everstill Bridge  [ql 20 req 15] xp=1550 
- start: Foreman Oslow(npc 341) @ Redridge Mountains 27.1,48.6
- end: Foreman Oslow @ Redridge Mountains 27.1,48.6
- obj: Bring 5 Iron Pikes and 5 Iron Rivets to Foreman Oslow in Lakeshire.
  - drop:Iron Pike: Redridge Brute L17-18 normal @ Redridge Mountains 24.0,34.8
  - drop:Iron Pike: Redridge Mystic L18-19 normal @ Redridge Mountains 24.2,29.0
  - drop:Iron Pike: Redridge Basher L19-20 normal @ Redridge Mountains 20.9,25.4
  - drop:Iron Pike: Redridge Drudger L20-21 normal @ Redridge Mountains 14.1,19.3
  - drop:Iron Rivet: Redridge Brute L17-18 normal @ Redridge Mountains 24.0,34.8
  - drop:Iron Rivet: Redridge Mystic L18-19 normal @ Redridge Mountains 24.2,29.0
  - drop:Iron Rivet: Redridge Basher L19-20 normal @ Redridge Mountains 20.9,25.4
  - drop:Iron Rivet: Redridge Drudger L20-21 normal @ Redridge Mountains 14.1,19.3
- chain: preQuestSingle=[125] nextQuestInChain=98386

## 124 A Baying of Gnolls  [ql 20 req 15] xp=1150 
- start: Verner Osgood(npc 415) @ Redridge Mountains 25.9,47.3
- end: Verner Osgood @ Redridge Mountains 25.9,47.3
- obj: Kill 10 Redridge Brutes and 8 Redridge Mystics, then return to Verner Osgood.
  - kill: Redridge Brute L17-18 normal @ Redridge Mountains 24.0,34.8
  - kill: Redridge Mystic L18-19 normal @ Redridge Mountains 24.2,29.0
- chain: preQuestSingle=[119] nextQuestInChain=126

## 2282 Alther's Mill  [ql 20 req 16] xp=1550 CLASS:8
- start: Lucius(npc 6966) @ Redridge Mountains 23.0,52.0
- end: Lucius @ Redridge Mountains 23.0,52.0
- obj: Open Lucius's Lockbox, recover the Token of Thievery and return it to Lucius in Lakeshire.
  - loot:Token of Thievery: object Lucius's Lockbox @ Redridge Mountains 47.0,44.7
- chain: preQuestSingle=[2281]

## 150 Murloc Poachers  [ql 20 req 20] xp=1550 
- start: Dockmaster Baren(npc 381) @ Redridge Mountains 22.6,47.4
- end: Dockmaster Baren @ Redridge Mountains 22.6,47.4
- obj: Bring 8 Murloc Fins to Dockmaster Baren in Lakeshire.
  - drop:Murloc Fin: Murloc Flesheater L18-19 normal @ Redridge Mountains 47.3,60.9
  - drop:Murloc Fin: Murloc Nightcrawler L21-22 normal @ Redridge Mountains 76.1,59.5
  - drop:Murloc Fin: Murloc Tidecaller L19-20 normal @ Redridge Mountains 50.2,52.8
  - drop:Murloc Fin: Murloc Minor Tidecaller L17-18 normal @ Redridge Mountains 47.3,60.9
  - drop:Murloc Fin: Murloc Scout L19-20 normal @ Redridge Mountains 50.2,52.8
  - drop:Murloc Fin: Bluegill Murloc L20-21 normal @ Wetlands 15.5,40.1
  - drop:Murloc Fin: Bluegill Puddlejumper L21-22 normal @ Wetlands 13.7,37.3
  - drop:Murloc Fin: Bluegill Forager L22-23 normal @ Wetlands 20.2,38.7

## 98386 Alther's Mill  [ql 21 req 15] xp=1650 
- start: Foreman Oslow(npc 341) @ Redridge Mountains 27.1,48.6
- end: Foreman Oslow @ Redridge Mountains 27.1,48.6
- obj: Slay 12 Greater Tarantulas and destroy 6 Tarantula Eggs in Alther's Mill for Foreman Oslow in Redridge.
  - killcredit: Greater Tarantula L19-20 normal @ Redridge Mountains 49.1,43.6
  - killcredit: Greater Tarantula L18-19 normal @ Redridge Mountains 48.8,41.8
  - killcredit: ? LNone-None  @ ?
- chain: preQuestSingle=[89]

## 127 Selling Fish  [ql 21 req 16] xp=1250 
- start: Dockmaster Baren(npc 381) @ Redridge Mountains 22.6,47.4
- end: Dockmaster Baren @ Redridge Mountains 22.6,47.4
- obj: Bring 10 Spotted Sunfish to Dockmaster Baren in Lakeshire.
  - drop:Spotted Sunfish: Murloc Flesheater L18-19 normal @ Redridge Mountains 47.3,60.9
  - drop:Spotted Sunfish: Murloc Nightcrawler L21-22 normal @ Redridge Mountains 76.1,59.5
  - drop:Spotted Sunfish: Murloc Tidecaller L19-20 normal @ Redridge Mountains 50.2,52.8
  - drop:Spotted Sunfish: Murloc Minor Tidecaller L17-18 normal @ Redridge Mountains 47.3,60.9
  - drop:Spotted Sunfish: Murloc Scout L19-20 normal @ Redridge Mountains 50.2,52.8
  - drop:Spotted Sunfish: Murloc Shorestriker L16-17 normal @ Redridge Mountains 43.7,69.2
  - drop:Spotted Sunfish: Squiddic L19-19 rare @ Redridge Mountains 39.5,60.2

## 20 Blackrock Menace  [ql 21 req 18] xp=1650 ELITE
- start: Marshal Marris(npc 382) @ Redridge Mountains 28.4,49.0
- end: Marshal Marris @ Redridge Mountains 28.4,49.0
- obj: Bring 10 Battleworn Axes to Marshal Marris in Lakeshire.
  - drop:Battleworn Axe: Blackrock Champion L24-25 normal @ Redridge Mountains 24.8,11.5
  - drop:Battleworn Axe: Blackrock Shadowcaster L22-23 elite @ Redridge Mountains 59.4,50.1
  - drop:Battleworn Axe: Blackrock Renegade L21-22 normal @ Redridge Mountains 55.6,43.8
  - drop:Battleworn Axe: Blackrock Grunt L19-20 normal @ Redridge Mountains 57.2,59.1
  - drop:Battleworn Axe: Blackrock Outrunner L20-21 normal @ Redridge Mountains 59.5,59.1
  - drop:Battleworn Axe: Blackrock Tracker L23-24 normal @ Redridge Mountains 28.6,10.7
  - drop:Battleworn Axe: Blackrock Scout L20-21 elite @ Redridge Mountains 58.9,55.1
  - drop:Battleworn Axe: Blackrock Sentry L21-22 elite @ Redridge Mountains 61.4,55.2

## 98387 Blackrock Blockade  [ql 21 req 18] xp=1650 
- start: Marshal Marris(npc 382) @ Redridge Mountains 28.4,49.0
- end: Marshal Marris @ Redridge Mountains 28.4,49.0
- obj: Bring 8 Stolen Weapons and 10 Blackrock Supplies to Marshal Marris in Lakeshire.
  - loot:Stolen Weapon: object Weapon Rack @ Redridge Mountains 71.2,77.4
  - loot:Stolen Weapon: object Stolen Weapon @ Redridge Mountains 69.0,77.5
  - loot:Blackrock Supplies: object Meat Haunch @ Redridge Mountains 70.9,77.7
  - loot:Blackrock Supplies: object Water Barrel @ Redridge Mountains 70.4,74.3
  - loot:Blackrock Supplies: object Blackrock Supplies @ Redridge Mountains 70.3,78.0

## 94 A Watchful Eye  [ql 21 req 20] xp=1250 
- start: Theocritus(npc 313) @ Elwynn Forest 65.2,69.7
- end: Old Lion Statue @ Redridge Mountains 79.4,46.8
- obj: Take the Glyph of Azora to the Lion Statue near the Tower of Ilgalar in Redridge.
- chain: nextQuestInChain=248

## 2358 Horns of Nez'ra  [ql 22 req 16] xp=1750 CLASS:8 ELITE
- start: Arantir(npc 7009) @ Redridge Mountains 23.0,52.3
- end: Arantir @ Redridge Mountains 23.0,52.3
- obj: Return the Horns of Nez'ra to Arantir's Shadow in Lakeshire.
  - drop:Horns of Nez'ra: Gath'Ilzogg L26-26 elite @ Redridge Mountains 64.5,55.8
  - drop:Horns of Nez'ra: Blackrock Champion L24-25 normal @ Redridge Mountains 24.8,11.5
  - drop:Horns of Nez'ra: Blackrock Shadowcaster L22-23 elite @ Redridge Mountains 59.4,50.1
  - drop:Horns of Nez'ra: Blackrock Renegade L21-22 normal @ Redridge Mountains 55.6,43.8
  - drop:Horns of Nez'ra: Blackrock Grunt L19-20 normal @ Redridge Mountains 57.2,59.1
  - drop:Horns of Nez'ra: Blackrock Outrunner L20-21 normal @ Redridge Mountains 59.5,59.1
  - drop:Horns of Nez'ra: Tharil'zun L24-24 elite @ Redridge Mountains 64.4,59.4
  - drop:Horns of Nez'ra: Blackrock Tracker L23-24 normal @ Redridge Mountains 28.6,10.7

## 248 Looking Further  [ql 22 req 20] xp=1300 
- start: Old Lion Statue(object 31) @ Redridge Mountains 79.4,46.8
- end: An Empty Jar @ Redridge Mountains 58.2,49.8
- obj: Climb the intact watch tower beside Stonewatch Keep.
- obj: 
- chain: preQuestSingle=[94] nextQuestInChain=249

## 1699 The Rethban Gauntlet  [ql 22 req 20] xp=1300 CLASS:1
- start: Yorus Barleybrew(npc 6166) @ Redridge Mountains 21.5,44.7
- end: Yorus Barleybrew @ Redridge Mountains 21.5,44.7
- obj: Enter the Rethban Caverns, reach the first fork, and return to Yorus Barleybrew within the time allowed.
- obj: 
- chain: nextQuestInChain=1702 breadcrumbs=[1698]

## 1702 The Shieldsmith  [ql 22 req 20] xp=435 CLASS:1
- start: Yorus Barleybrew(npc 6166) @ Redridge Mountains 21.5,44.7
- end: Furen Longbeard @ Stormwind City 64.6,37.2
- obj: Bring the Cask of Scalder to Furen Longbeard.
- chain: preQuestSingle=[1699] nextQuestInChain=1701

## 178 Theocritus' Retrieval  [ql 23 req 15] xp=1400 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Theocritus @ Elwynn Forest 65.2,69.7
- obj: Bring the Faded Shadowhide Pendant to Theocritus the Mage.

## 91 Solomon's Law  [ql 23 req 17] xp=1850 
- start: Bailiff Conacher(npc 900) @ Redridge Mountains 24.6,44.3
- end: Bailiff Conacher @ Redridge Mountains 24.6,44.3
- obj: Bring 10 Shadowhide Pendants to Bailiff Conacher in the Lakeshire Town Hall.
  - drop:Shadowhide Pendant: Shadowhide Darkweaver L25-26 normal @ Redridge Mountains 75.0,48.2
  - drop:Shadowhide Pendant: Shadowhide Slayer L25-26 normal @ Redridge Mountains 75.2,49.7
  - drop:Shadowhide Pendant: Shadowhide Brute L23-24 normal @ Redridge Mountains 73.5,41.3
  - drop:Shadowhide Pendant: Shadowhide Gnoll L22-23 normal @ Redridge Mountains 69.0,50.1
  - drop:Shadowhide Pendant: Rabid Shadowhide Gnoll L21-22 normal @ Redridge Mountains 68.9,50.3
  - drop:Shadowhide Pendant: Shadowhide Warrior L24-25 normal @ Redridge Mountains 73.6,41.2
  - drop:Shadowhide Pendant: Shadowhide Assassin L23-24 normal @ Redridge Mountains 74.5,51.7
  - drop:Shadowhide Pendant: Lieutenant Fangore L26-26 normal @ Redridge Mountains 75.1,37.1

## 115 Shadow Magic  [ql 23 req 18] xp=2300 ELITE
- start: Marshal Marris(npc 382) @ Redridge Mountains 28.4,49.0
- end: Marshal Marris @ Redridge Mountains 28.4,49.0
- obj: Bring 3 Midnight Orbs to Marshal Marris in Lakeshire.
  - drop:Midnight Orb: Blackrock Shadowcaster L22-23 elite @ Redridge Mountains 59.4,50.1
- chain: preQuestGroup=[20, 98387]

## 34 An Unwelcome Guest  [ql 24 req 18] xp=1950 
- start: Martie Jainrose(npc 342) @ Redridge Mountains 16.8,46.3
- end: Martie Jainrose @ Redridge Mountains 16.8,46.3
- obj: Martie Jainrose of Lakeshire wants you to kill Bellygrub. Bring her his tusk as proof.
  - drop:Bellygrub's Tusk: Bellygrub L24-24 normal @ Redridge Mountains 10.6,49.3

## 347 Rethban Ore  [ql 24 req 20] xp=970 
- start: Foreman Oslow(npc 341) @ Redridge Mountains 27.1,48.6
- end: Brother Paxton @ Elwynn Forest 49.6,40.4
- obj: Gather 5 loads of Rethban Ore and bring it to Brother Paxton in the Northshire Library.
  - drop:Rethban Ore: Redridge Drudger L20-21 normal @ Redridge Mountains 14.1,19.3
  - loot:Rethban Ore: object Tin Vein @ Redridge Mountains 13.9,18.6
  - loot:Rethban Ore: object Copper Vein @ Redridge Mountains 13.9,18.6
- chain: preQuestSingle=[345] nextQuestInChain=346

## 126 Howling in the Hills  [ql 25 req 15] xp=2000 
- start: Verner Osgood(npc 415) @ Redridge Mountains 25.9,47.3
- end: Verner Osgood @ Redridge Mountains 25.9,47.3
- obj: Bring Yowler's Paw to Verner Osgood in Lakeshire.
  - drop:Yowler's Paw: Yowler L25-25 normal @ Redridge Mountains 22.6,21.4
- chain: preQuestSingle=[124]

## 95999 WANTED: Incinerator Gar'im  [ql 25 req 16] xp=2550 ELITE
- start: Wanted: Incinerator Gar'im(object 649051) @ Redridge Mountains 24.3,46.2
- end: Magistrate Solomon @ Redridge Mountains 24.9,44.5
- obj: Deliver the Broken Staff of Incinerator Gar'im to Magistrate Solomon in Lakeshire.
  - drop:Broken Staff of Incinerator Gar'im: Incinerator Gar'im L23-23 elite @ Redridge Mountains 72.8,86.3

## 19 Tharil'zun  [ql 25 req 18] xp=2550 ELITE
- start: Marshal Marris(npc 382) @ Redridge Mountains 28.4,49.0
- end: Marshal Marris @ Redridge Mountains 28.4,49.0
- obj: Bring Tharil'zun's Head to Marshal Marris in Redridge.
  - drop:Tharil'zun's Head: Tharil'zun L24-24 elite @ Redridge Mountains 64.4,59.4
- chain: preQuestGroup=[20, 98387]

## 219 Missing In Action  [ql 25 req 19] xp=2550 
- start: Corporal Keeshan(npc 349) @ Redridge Mountains 23.3,12.6
- end: Marshal Marris @ Redridge Mountains 28.4,49.0
- obj: Protect Corporal Keeshan on the journey back to Redridge.

## 128 Blackrock Bounty  [ql 25 req 20] xp=2000 
- start: Guard Howe(npc 903) @ Redridge Mountains 26.4,57.9
- end: Guard Howe @ Redridge Mountains 26.4,57.9
- obj: Kill 15 Blackrock Champions and Guard Howe in Lakeshire will reward you.
  - kill: Blackrock Champion L24-25 normal @ Redridge Mountains 24.8,11.5

## 386 What Comes Around...  [ql 25 req 22] xp=2000 DUNGEON ELITE
- start: Guard Berton(npc 859) @ Redridge Mountains 21.2,46.6
- end: Guard Berton @ Redridge Mountains 21.2,46.6
- obj: Bring the head of Targorr the Dread to Guard Berton in Lakeshire.
  - drop:Head of Targorr: Targorr the Dread L24-24 elite @ ?

## 169 WANTED: Gath'Ilzogg  [ql 26 req 15] xp=2650 ELITE
- start: Wanted: Gath'Ilzogg(object 60) @ Redridge Mountains 24.5,46.2
- end: Magistrate Solomon @ Redridge Mountains 24.9,44.5
- obj: Kill Gath'Ilzogg and bring his head to Magistrate Solomon in Lakeshire for the reward.
  - drop:Head of Gath'Ilzogg: Gath'Ilzogg L26-26 elite @ Redridge Mountains 64.5,55.8

## 180 WANTED: Lieutenant Fangore  [ql 26 req 15] xp=2650 
- start: Wanted: Lieutenant Fangore(object 47) @ Redridge Mountains 21.7,46.4
- end: Magistrate Solomon @ Redridge Mountains 24.9,44.5
- obj: Kill Lieutenant Fangore and return to Magistrate Solomon in Lakeshire with his paw.
  - drop:Fangore's Paw: Lieutenant Fangore L26-26 normal @ Redridge Mountains 75.1,37.1

## 249 Morganth  [ql 27 req 20] xp=2750 ELITE
- start: Theocritus(npc 313) @ Elwynn Forest 65.2,69.7; Old Lion Statue(object 31) @ Redridge Mountains 79.4,46.8
- end: Theocritus @ Elwynn Forest 65.2,69.7
- obj: Defeat Morganth.
- obj: 
  - drop:Pendant of Shadow: Morganth L26-26 elite @ Redridge Mountains 75.0,49.5
- chain: preQuestSingle=[248]

## 95772 Songblade Search  [ql 31 req 24] xp=None DUNGEON
- start: Dorin Songblade(npc 956) @ Redridge Mountains 25.8,46.4
- end: 
- obj: Look for Dorin Songblade's brother, Daewyn, in Whelgar's Excavation Site.

## 4184 The True Masters  [ql 54 req 48] xp=4100 
- start: Magistrate Solomon(npc 344) @ Redridge Mountains 24.9,44.5
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Travel to Stormwind and deliver Solomon's Plea to Highlord Bolvar Fordragon.
- obj: 
- chain: preQuestSingle=[4183] nextQuestInChain=4185

## 4223 The True Masters  [ql 54 req 48] xp=540 
- start: Magistrate Solomon(npc 344) @ Redridge Mountains 24.9,44.5
- end: Marshal Maxwell @ Burning Steppes 84.7,69.0
- obj: Speak with Marshal Maxwell in the Burning Steppes.
- chain: preQuestSingle=[4186] nextQuestInChain=4224

## 93551 Praise  [ql 58 req 54] xp=6200 
- start: Veteran of the Third War(npc 255305) @ Redridge Mountains 30.5,57.0
- end: Veteran of the Third War @ Mount Hyjal 27.5,50.9
- obj: Use the Embroidered Scabbard to meet the Veteran of the Third War in Mount Hyjal near the broken cannon in Mourning's Rest.

## 91899 A Sealed Crate  [ql 60 req 1] xp=None REPEAT
- start: Dokimi(npc 256386) @ The Barrens 50.1,29.4; Marcy Baker(npc 256390) @ Redridge Mountains 9.7,70.9
- end: Dokimi @ The Barrens 50.1,29.4; Marcy Baker @ Redridge Mountains 9.7,70.9

## 91900 A Sealed Crate  [ql 60 req 1] xp=None REPEAT
- start: Dokimi(npc 256386) @ The Barrens 50.1,29.4; Marcy Baker(npc 256390) @ Redridge Mountains 9.7,70.9
- end: Dokimi @ The Barrens 50.1,29.4; Marcy Baker @ Redridge Mountains 9.7,70.9

## 91901 A Sealed Crate  [ql 60 req 1] xp=None REPEAT
- start: Dokimi(npc 256386) @ The Barrens 50.1,29.4; Marcy Baker(npc 256390) @ Redridge Mountains 9.7,70.9
- end: Dokimi @ The Barrens 50.1,29.4; Marcy Baker @ Redridge Mountains 9.7,70.9

## 91902 A Sealed Crate  [ql 60 req 1] xp=None REPEAT
- start: Dokimi(npc 256386) @ The Barrens 50.1,29.4; Marcy Baker(npc 256390) @ Redridge Mountains 9.7,70.9
- end: Dokimi @ The Barrens 50.1,29.4; Marcy Baker @ Redridge Mountains 9.7,70.9

## 91903 A Sealed Crate  [ql 60 req 1] xp=None REPEAT
- start: Dokimi(npc 256386) @ The Barrens 50.1,29.4; Marcy Baker(npc 256390) @ Redridge Mountains 9.7,70.9
- end: Dokimi @ The Barrens 50.1,29.4; Marcy Baker @ Redridge Mountains 9.7,70.9

## 91904 A Sealed Crate  [ql 60 req 1] xp=None REPEAT
- start: Dokimi(npc 256386) @ The Barrens 50.1,29.4; Marcy Baker(npc 256390) @ Redridge Mountains 9.7,70.9
- end: Dokimi @ The Barrens 50.1,29.4; Marcy Baker @ Redridge Mountains 9.7,70.9

## 91905 A Sealed Crate  [ql 60 req 1] xp=None REPEAT
- start: Dokimi(npc 256386) @ The Barrens 50.1,29.4; Marcy Baker(npc 256390) @ Redridge Mountains 9.7,70.9
- end: Dokimi @ The Barrens 50.1,29.4; Marcy Baker @ Redridge Mountains 9.7,70.9

## 91906 A Sealed Crate  [ql 60 req 1] xp=None REPEAT
- start: Dokimi(npc 256386) @ The Barrens 50.1,29.4; Marcy Baker(npc 256390) @ Redridge Mountains 9.7,70.9
- end: Dokimi @ The Barrens 50.1,29.4; Marcy Baker @ Redridge Mountains 9.7,70.9

## 91907 A Sealed Crate  [ql 60 req 1] xp=None REPEAT
- start: Dokimi(npc 256386) @ The Barrens 50.1,29.4; Marcy Baker(npc 256390) @ Redridge Mountains 9.7,70.9
- end: Dokimi @ The Barrens 50.1,29.4; Marcy Baker @ Redridge Mountains 9.7,70.9

## 93862 Crate Return  [ql 60 req 1] xp=None 
- start: Dokimi(npc 256386) @ The Barrens 50.1,29.4; Marcy Baker(npc 256390) @ Redridge Mountains 9.7,70.9
- end: Dokimi @ The Barrens 50.1,29.4; Marcy Baker @ Redridge Mountains 9.7,70.9

## 95816 Sign Me Up!  [ql 60 req 1] xp=None 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Elaine Compton @ Redridge Mountains 10.2,70.9
- obj: Bring the completed form to Elaine Compton in Redridge Mountains.

## 98247 Shipping Label  [ql 60 req 10] xp=660 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Marcy Baker @ Redridge Mountains 9.7,70.9
- obj: Deliver the Shipping Label to someone at the Azeroth Commerce Authority trade hub in Redridge Mountains.
- chain: exclusiveTo=[98248]
