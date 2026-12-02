# H quests: Tanaris (440) — 148 quests

## 95144 Overseas Delivery  [ql 38 req 36] xp=285 
- start: Innkeeper Fizzgrimble(npc 7733) @ Tanaris 52.5,27.9
- end: Friz Frazzlespark @ Riverglades 77.1,52.9
- obj: Deliver Fizzgrimble's Mysterious Crate to Friz Frazzlespark at Powderfuse Port in the Riverglades.

## 95312 Coming to Collect  [ql 40 req 36] xp=315 
- start: Tazzik(npc 260857) @ Tanaris 67.3,24.0
- end: Fizbuz Mithril @ Tanaris 51.7,27.8
- obj: Speak with Fizbuz Mithril in Gadgetzan.
- chain: preQuestSingle=[95383] nextQuestInChain=95321

## 95321 Tazzik's Dues  [ql 40 req 36] xp=3150 
- start: Fizbuz Mithril(npc 220984) @ Tanaris 51.7,27.8
- end: Tazzik @ Tanaris 67.3,24.0
- obj: Confront Tazzik in Steamwheedle Port in Tanaris.
  - kill: Tazzik L40-40 normal @ Tanaris 67.3,24.0
- chain: preQuestSingle=[95312] nextQuestInChain=95472

## 95383 Shipping and Handling  [ql 40 req 36] xp=315 
- start: Wharfmaster Steamfizzle(npc 260405) @ Tanaris 67.6,23.1
- end: Tazzik @ Tanaris 67.3,24.0
- obj: Deliver Friz's Secret Stash to Tazzik in Steamwheedle Port.
- chain: preQuestSingle=[95296] nextQuestInChain=95312

## 95472 Consolation Prize  [ql 40 req 36] xp=2350 
- start: Tazzik(npc 260857) @ Tanaris 67.3,24.0
- end: Friz Frazzlespark @ Riverglades 77.1,52.9
- obj: Bring Tazzik's Sweaty Shirt to Friz Frazzlespark in Powderfuse Port.
- chain: preQuestSingle=[95321]

## 1189 Safety First  [ql 41 req 29] xp=820 
- start: Shreev(npc 4708) @ Tanaris 51.0,27.2
- end: Razzeric @ Thousand Needles 80.3,76.1
- obj: Return the Modified Seaforium Booster to Razzeric on the Shimmering Flats.
- chain: preQuestSingle=[1188]

## 1690 Wastewander Justice  [ql 43 req 40] xp=3600 
- start: Chief Engineer Bilgewhizzle(npc 7407) @ Tanaris 52.5,28.5
- end: Chief Engineer Bilgewhizzle @ Tanaris 52.5,28.5
- obj: Take down 10 Wastewander Bandits and Thieves east of Gadgetzan, then report back to Chief Engineer Bilgewhizzle.
  - kill: Wastewander Bandit L41-42 normal @ Tanaris 62.8,29.2
  - kill: Wastewander Thief L40-41 normal @ Tanaris 62.7,29.3
- chain: nextQuestInChain=1691

## 1691 More Wastewander Justice  [ql 44 req 40] xp=3750 
- start: Chief Engineer Bilgewhizzle(npc 7407) @ Tanaris 52.5,28.5
- end: Chief Engineer Bilgewhizzle @ Tanaris 52.5,28.5
- obj: Take down 10 Wastewander Shadow Mages, 8 Wastewander Rogues, and 6 Wastewander Assassins for Chief Engineer Bilgewhizzle in Gadgetzan.
- obj: 
  - kill: Wastewander Rogue L43-44 normal @ Tanaris 62.2,37.4
  - kill: Wastewander Assassin L44-45 normal @ Tanaris 61.8,37.9
  - kill: Wastewander Shadow Mage L41-43 normal @ Tanaris 61.8,37.1
- chain: preQuestSingle=[1690]

## 1707 Water Pouch Bounty  [ql 44 req 40] xp=2800 
- start: Spigot Operator Luglunket(npc 7408) @ Tanaris 52.5,28.4
- end: Spigot Operator Luglunket @ Tanaris 52.5,28.4
- obj: Bring 5 Wastewander Water Pouches to Spigot Operator Luglunket in Gadgetzan.
  - drop:Wastewander Water Pouch: Wastewander Rogue L43-44 normal @ Tanaris 62.2,37.4
  - drop:Wastewander Water Pouch: Wastewander Thief L40-41 normal @ Tanaris 62.7,29.3
  - drop:Wastewander Water Pouch: Wastewander Shadow Mage L41-43 normal @ Tanaris 61.8,37.1
  - drop:Wastewander Water Pouch: Wastewander Bandit L41-42 normal @ Tanaris 62.8,29.2
  - drop:Wastewander Water Pouch: Wastewander Assassin L44-45 normal @ Tanaris 61.8,37.9
  - drop:Wastewander Water Pouch: Wastewander Scofflaw L45-45 normal @ Tanaris 66.2,35.0
  - drop:Wastewander Water Pouch: Andre Firebeard L45-45 normal @ Tanaris 73.4,47.1
- chain: nextQuestInChain=1878

## 1878 Water Pouch Bounty  [ql 44 req 40] xp=375 REPEAT
- start: Spigot Operator Luglunket(npc 7408) @ Tanaris 52.5,28.4
- end: Spigot Operator Luglunket @ Tanaris 52.5,28.4
  - drop:Wastewander Water Pouch: Wastewander Rogue L43-44 normal @ Tanaris 62.2,37.4
  - drop:Wastewander Water Pouch: Wastewander Thief L40-41 normal @ Tanaris 62.7,29.3
  - drop:Wastewander Water Pouch: Wastewander Shadow Mage L41-43 normal @ Tanaris 61.8,37.1
  - drop:Wastewander Water Pouch: Wastewander Bandit L41-42 normal @ Tanaris 62.8,29.2
  - drop:Wastewander Water Pouch: Wastewander Assassin L44-45 normal @ Tanaris 61.8,37.9
  - drop:Wastewander Water Pouch: Wastewander Scofflaw L45-45 normal @ Tanaris 66.2,35.0
  - drop:Wastewander Water Pouch: Andre Firebeard L45-45 normal @ Tanaris 73.4,47.1
- chain: preQuestSingle=[1707]

## 3520 Screecher Spirits  [ql 44 req 40] xp=3750 
- start: Yeh'kinya(npc 8579) @ Tanaris 67.0,22.4
- end: Yeh'kinya @ Tanaris 67.0,22.4
- obj: Capture the spirits of 3 screechers in Feralas, then return to Yeh'kinya in Steamwheedle Port.
  - kill: Screecher Spirit L1-1 normal @ Feralas 50.6,47.9
- chain: nextQuestInChain=3527

## 81949 Legends of the Tidesages  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441248) @ Tanaris 72.7,47.8
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Legends of the Tidesages: object Book @ Tanaris 72.7,47.8

## 6610 Clamlette Surprise  [ql 45 req 35] xp=3900 PROF ELITE
- start: Dirge Quikcleave(npc 8125) @ Tanaris 52.6,28.1
- end: Dirge Quikcleave @ Tanaris 52.6,28.1
- obj: Dirge Quikcleave wants you to get the following items:
- obj: 
  - drop:Giant Egg: Carrion Vulture L50-52 normal @ Western Plaguelands 31.1,58.5
  - drop:Giant Egg: Vicious Owlbeast L42-43 normal @ The Hinterlands 30.3,57.3
  - drop:Giant Egg: Primitive Owlbeast L44-45 normal @ The Hinterlands 42.4,53.2
  - drop:Giant Egg: Savage Owlbeast L46-47 normal @ The Hinterlands 58.0,50.4
  - drop:Giant Egg: Zaricotl L55-56 rare-elite @ Badlands 42.0,60.7
  - drop:Giant Egg: Roc L41-43 normal @ Tanaris 48.9,32.4
  - drop:Giant Egg: Fire Roc L43-45 normal @ Tanaris 46.7,43.2
  - drop:Giant Egg: Searing Roc L47-49 normal @ Tanaris 36.9,64.6
- chain: breadcrumbs=[6611, 6612]

## 95753 Challenge of the Desert Wolf  [ql 45 req 37] xp=1950 CLASS:64
- start: Odd Totem(npc 222856) @ Tanaris 43.0,41.3
- end: Odd Totem @ Tanaris 45.7,37.7
- obj: Reach the other Odd Totem at the end of the massive skeleton before time runs out.

## 2771 A Good Head On Your Shoulders  [ql 45 req 40] xp=3900 PROF
- start: Trenton Lighthammer(npc 7804) @ Tanaris 51.4,28.8
- end: Trenton Lighthammer @ Tanaris 51.4,28.8
- obj: Bring two Mithril Coifs and one Ornate Mithril Shoulder to Trenton Lighthammer.
- chain: preQuestSingle=[2764]

## 2772 The World At Your Feet  [ql 45 req 40] xp=3900 PROF
- start: Trenton Lighthammer(npc 7804) @ Tanaris 51.4,28.8
- end: Trenton Lighthammer @ Tanaris 51.4,28.8
- obj: Bring two Heavy Mithril Boots and one Ornate Mithril Pants to Trenton Lighthammer.
- obj: 
- chain: preQuestSingle=[2764]

## 2773 The Mithril Kid  [ql 45 req 40] xp=3900 PROF
- start: Trenton Lighthammer(npc 7804) @ Tanaris 51.4,28.8
- end: Trenton Lighthammer @ Tanaris 51.4,28.8
- obj: Bring two Heavy Mithril Breastplates and one Ornate Mithril Gloves to Trenton Lighthammer.
- chain: preQuestSingle=[2764]

## 2865 Scarab Shells  [ql 45 req 40] xp=3900 DUNGEON
- start: Tran'rek(npc 7876) @ Tanaris 51.6,26.8
- end: Tran'rek @ Tanaris 51.6,26.8
- obj: Bring 5 Uncracked Scarab Shells to Tran'rek in Gadgetzan.
  - drop:Uncracked Scarab Shell: Scarab L44-46 normal @ ?
- chain: breadcrumbs=[2864]

## 2872 Stoley's Debt  [ql 45 req 40] xp=390 
- start: "Sea Wolf" MacKinley(npc 2501) @ Stranglethorn Vale 27.8,77.1
- end: Stoley @ Tanaris 67.1,24.0
- obj: Speak with Stoley in Steamwheedle Port.
- chain: nextQuestInChain=2873 breadcrumbForQuestId=2873

## 2873 Stoley's Shipment  [ql 45 req 40] xp=3900 
- start: Stoley(npc 7881) @ Tanaris 67.1,24.0
- end: Stoley @ Tanaris 67.1,24.0
- obj: Bring Stoley's Shipment to Stoley in Steamwheedle Port.
  - loot:Stoley's Shipment: object Stolen Cargo @ Tanaris 72.2,46.8
- chain: nextQuestInChain=2874 breadcrumbs=[2872]

## 2874 Deliver to MacKinley  [ql 45 req 40] xp=3900 
- start: Stoley(npc 7881) @ Tanaris 67.1,24.0
- end: "Sea Wolf" MacKinley @ Stranglethorn Vale 27.8,77.1
- obj: Bring Stoley's Bottle to "Sea Wolf" MacKinley in Booty Bay.
- chain: preQuestSingle=[2873]

## 2875 WANTED: Andre Firebeard  [ql 45 req 40] xp=3900 
- start: Wanted Poster(object 142122) @ Tanaris 66.8,22.3; Wanted Poster(object 150075) @ Tanaris 51.8,27.0
- end: Security Chief Bilgewhizzle @ Tanaris 67.1,23.9
- obj: Bring Andre's Head to Security Chief Bilgewhizzle in Steamwheedle Port.
  - drop:Firebeard's Head: Andre Firebeard L45-45 normal @ Tanaris 73.4,47.1

## 2876 Ship Schedules  [ql 45 req 40] xp=4850 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Security Chief Bilgewhizzle @ Tanaris 67.1,23.9
- obj: Report the Ship Schedules to an authority in Steamwheedle Port.

## 2882 Cuergo's Gold  [ql 45 req 40] xp=None REPEAT
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Pirate's Treasure! @ Tanaris 53.4,93.6
- obj: Find Cuergo's gold!
  - drop:Cuergo's Key: Treasure Hunting Pirate L44-45 normal @ Tanaris 53.4,93.6
  - drop:Cuergo's Key: Treasure Hunting Swashbuckler L44-45 normal @ Tanaris 53.4,93.6
  - drop:Cuergo's Key: Treasure Hunting Buccaneer L44-45 normal @ Tanaris 53.4,93.6

## 3042 Troll Temper  [ql 45 req 40] xp=3900 DUNGEON ELITE
- start: Trenton Lighthammer(npc 7804) @ Tanaris 51.4,28.8
- end: Trenton Lighthammer @ Tanaris 51.4,28.8
- obj: Bring 20 Vials of Troll Temper to Trenton Lighthammer in Gadgetzan.
  - drop:Troll Temper: Sandfury Shadowcaster L43-44 elite @ ?
  - drop:Troll Temper: Sandfury Blood Drinker L44-45 elite @ ?
  - drop:Troll Temper: Sandfury Witch Doctor L44-45 elite @ ?
  - drop:Troll Temper: Sandfury Shadowhunter L45-46 elite @ ?
  - drop:Troll Temper: Sandfury Soul Eater L45-46 elite @ ?
  - drop:Troll Temper: Chief Ukorz Sandscalp L48-48 elite @ ?
  - drop:Troll Temper: Theka the Martyr L46-46 elite @ ?
  - drop:Troll Temper: Sandfury Executioner L46-46 elite @ ?

## 8365 Pirate Hats Ahoy!  [ql 45 req 40] xp=3900 
- start: Haughty Modiste(npc 15165) @ Tanaris 66.6,22.3
- end: Haughty Modiste @ Tanaris 66.6,22.3
- obj: Haughty Modiste wants you to collect 20 Southsea Pirate Hats and return them to her at Steamwheedle Port in Tanaris.
  - drop:Southsea Pirate Hat: Southsea Pirate L44-45 normal @ Tanaris 72.4,46.0
  - drop:Southsea Pirate Hat: Southsea Freebooter L44-45 normal @ Tanaris 73.3,45.8
  - drop:Southsea Pirate Hat: Southsea Dock Worker L44-45 normal @ Tanaris 74.1,47.7
  - drop:Southsea Pirate Hat: Southsea Swashbuckler L44-45 normal @ Tanaris 74.7,46.0
  - drop:Southsea Pirate Hat: Andre Firebeard L45-45 normal @ Tanaris 73.4,47.1
  - drop:Southsea Pirate Hat: Kregg Keelhaul L47-47 rare @ Tanaris 73.2,48.7

## 8366 Southsea Shakedown  [ql 45 req 40] xp=3900 
- start: Security Chief Bilgewhizzle(npc 7882) @ Tanaris 67.1,23.9
- end: Security Chief Bilgewhizzle @ Tanaris 67.1,23.9
- obj: Security Chief Bilgewhizzle of Steamwheedle Port in Tanaris wants you to kill 10 Southsea Pirates, 10 Southsea Freebooters, 10 Southsea Dock Workers and 10 Southsea Swashbucklers.
  - kill: Southsea Pirate L44-45 normal @ Tanaris 72.4,46.0
  - kill: Southsea Freebooter L44-45 normal @ Tanaris 73.3,45.8
  - kill: Southsea Dock Worker L44-45 normal @ Tanaris 74.1,47.7
  - kill: Southsea Swashbuckler L44-45 normal @ Tanaris 74.7,46.0

## 97534 Gritty Business  [ql 45 req 40] xp=2900 
- start: Quinn(npc 11756) @ Tanaris 51.1,27.9
- end: Quinn @ Tanaris 51.1,27.9
- obj: Quinn wants you to recover 7  pieces of Desert Debris and return to her in Gadgetzan.
  - loot:Desert Debris: object Gnomish Garbage @ Tanaris 54.0,35.5
- chain: exclusiveTo=[97536]

## 243 Into the Field  [ql 46 req 38] xp=2000 
- start: Apothecary Zinge(npc 5204) @ Undercity 50.1,68.0
- end: Chief Engineer Bilgewhizzle @ Tanaris 52.5,28.5
- obj: Speak to Chief Engineer Bilgewhizzle in Gadgetzan about getting a power source for the testing kit.
- chain: preQuestSingle=[238] nextQuestInChain=379

## 379 Slake That Thirst  [ql 46 req 38] xp=3050 
- start: Chief Engineer Bilgewhizzle(npc 7407) @ Tanaris 52.5,28.5
- end: Chief Engineer Bilgewhizzle @ Tanaris 52.5,28.5
- obj: Bring 5 Wastewander Water Pouches to Chief Engineer Bilgewhizzle in Gadgetzan.
  - drop:Wastewander Water Pouch: Wastewander Rogue L43-44 normal @ Tanaris 62.2,37.4
  - drop:Wastewander Water Pouch: Wastewander Thief L40-41 normal @ Tanaris 62.7,29.3
  - drop:Wastewander Water Pouch: Wastewander Shadow Mage L41-43 normal @ Tanaris 61.8,37.1
  - drop:Wastewander Water Pouch: Wastewander Bandit L41-42 normal @ Tanaris 62.8,29.2
  - drop:Wastewander Water Pouch: Wastewander Assassin L44-45 normal @ Tanaris 61.8,37.9
  - drop:Wastewander Water Pouch: Wastewander Scofflaw L45-45 normal @ Tanaris 66.2,35.0
  - drop:Wastewander Water Pouch: Andre Firebeard L45-45 normal @ Tanaris 73.4,47.1
- chain: preQuestSingle=[243]

## 654 Tanaris Field Sampling  [ql 46 req 38] xp=4050 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Chief Engineer Bilgewhizzle @ Tanaris 52.5,28.5
- obj: Acquire acceptable samples for 8 basilisks, 8 hyenas, and 8 scorpions. Bring the testing kit back to Chief Engineer Bilgewhizzle in Gadgetzan before the power source runs out.
  - drop:Field Testing Kit: Alessandro Luca L35-35 normal @ Undercity 58.6,54.7
- chain: preQuestSingle=[379] nextQuestInChain=864

## 841 Another Power Source?  [ql 46 req 38] xp=None REPEAT
- start: Chief Engineer Bilgewhizzle(npc 7407) @ Tanaris 52.5,28.5
- end: Chief Engineer Bilgewhizzle @ Tanaris 52.5,28.5
- obj: Bring 10 Wastewander Water Pouches to Chief Engineer Bilgewhizzle in Gadgetzan in exchange for another power source.
  - drop:Wastewander Water Pouch: Wastewander Rogue L43-44 normal @ Tanaris 62.2,37.4
  - drop:Wastewander Water Pouch: Wastewander Thief L40-41 normal @ Tanaris 62.7,29.3
  - drop:Wastewander Water Pouch: Wastewander Shadow Mage L41-43 normal @ Tanaris 61.8,37.1
  - drop:Wastewander Water Pouch: Wastewander Bandit L41-42 normal @ Tanaris 62.8,29.2
  - drop:Wastewander Water Pouch: Wastewander Assassin L44-45 normal @ Tanaris 61.8,37.9
  - drop:Wastewander Water Pouch: Wastewander Scofflaw L45-45 normal @ Tanaris 66.2,35.0
  - drop:Wastewander Water Pouch: Andre Firebeard L45-45 normal @ Tanaris 73.4,47.1
- chain: preQuestSingle=[379] exclusiveTo=[654]

## 864 Return to Apothecary Zinge  [ql 46 req 38] xp=5050 
- start: Chief Engineer Bilgewhizzle(npc 7407) @ Tanaris 52.5,28.5
- end: Apothecary Zinge @ Undercity 50.1,68.0
- obj: Bring the Sealed Field Testing Kit to Apothecary Zinge in the Undercity.
- chain: preQuestSingle=[654]

## 992 Gadgetzan Water Survey  [ql 46 req 38] xp=3050 
- start: Senior Surveyor Fizzledowser(npc 7724) @ Tanaris 50.2,27.5
- end: Senior Surveyor Fizzledowser @ Tanaris 50.2,27.5
- obj: Use the untapped dowsing widget near the pool of water by Sandsorrow Watch. Once you have collected the sample, return the tapped dowsing widget to Senior Surveyor Fizzledowser in Gadgetzan.
  - loot:Tapped Dowsing Widget: object Sandsorrow Watch Water Hole @ Tanaris 39.0,29.0
- chain: nextQuestInChain=82

## 2781 WANTED: Caliph Scorpidsting  [ql 46 req 39] xp=5050 
- start: Wanted Poster(object 142122) @ Tanaris 66.8,22.3; Wanted Poster(object 150075) @ Tanaris 51.8,27.0
- end: Chief Engineer Bilgewhizzle @ Tanaris 52.5,28.5
- obj: Bring the head of Caliph Scorpidsting to Chief Engineer Bilgewhizzle in Gadgetzan.
  - drop:Caliph Scorpidsting's Head: Caliph Scorpidsting L46-46 normal @ Tanaris 61.8,38.2

## 3638 The Pledge of Secrecy  [ql 47 req 30] xp=420 PROF
- start: Nixx Sprocketspring(npc 8126) @ Tanaris 52.5,27.3
- end: Nixx Sprocketspring @ Tanaris 52.5,27.3
- obj: If you agree to become a Goblin Engineer, then right-click on the Pledge of Secrecy and speak once more with Nixx Sprocketspring in Gadgetzan.
- chain: preQuestSingle=[3526, 3629, 3633, 4181] nextQuestInChain=3639 exclusiveTo=[3640, 3642]

## 3639 Show Your Work  [ql 47 req 30] xp=3150 PROF
- start: Nixx Sprocketspring(npc 8126) @ Tanaris 52.5,27.3
- end: Nixx Sprocketspring @ Tanaris 52.5,27.3
- obj: Bring 20 Big Iron Bombs, 20 Solid Dynamite, and 5 Explosive Sheep to Nixx Sprocketspring in Gadgetzan.
- chain: preQuestSingle=[3638] nextQuestInChain=3644 exclusiveTo=[3640, 3641, 3642, 3643]

## 3644 Membership Card Renewal  [ql 47 req 30] xp=None PROF REPEAT
- start: Nixx Sprocketspring(npc 8126) @ Tanaris 52.5,27.3
- end: Nixx Sprocketspring @ Tanaris 52.5,27.3
- chain: preQuestSingle=[3639, 3641, 3643]

## 82 Noxious Lair Investigation  [ql 47 req 39] xp=3150 
- start: Senior Surveyor Fizzledowser(npc 7724) @ Tanaris 50.2,27.5
- end: Alchemist Pestlezugg @ Tanaris 50.9,27.0
- obj: Bring five Centipaar insect parts from the Noxious Lair to Alchemist Pestlezugg in Gadgetzan.
  - drop:Centipaar Insect Parts: Centipaar Wasp L47-48 normal @ Tanaris 33.7,44.1
  - drop:Centipaar Insect Parts: Centipaar Stinger L48-49 normal @ Tanaris 33.4,44.6
  - drop:Centipaar Insect Parts: Centipaar Swarmer L49-50 normal @ Tanaris 33.6,45.3
  - drop:Centipaar Insect Parts: Centipaar Worker L48-49 normal @ Tanaris 33.4,44.3
  - drop:Centipaar Insect Parts: Centipaar Tunneler L47-48 normal @ Tanaris 33.7,44.2
  - drop:Centipaar Insect Parts: Centipaar Sandreaver L49-50 normal @ Tanaris 33.4,44.0
- chain: preQuestSingle=[992] nextQuestInChain=10

## 2768 Divino-matic Rod  [ql 47 req 40] xp=6300 DUNGEON ELITE
- start: Chief Engineer Bilgewhizzle(npc 7407) @ Tanaris 52.5,28.5
- end: Chief Engineer Bilgewhizzle @ Tanaris 52.5,28.5
- obj: Bring the Divino-matic Rod to Chief Engineer Bilgewhizzle in Gadgetzan.
  - drop:Divino-matic Rod: Sergeant Bly L45-45 elite @ ?

## 3527 The Prophecy of Mosh'aru  [ql 47 req 40] xp=5250 DUNGEON ELITE
- start: Yeh'kinya(npc 8579) @ Tanaris 67.0,22.4
- end: Yeh'kinya @ Tanaris 67.0,22.4
- obj: Bring the First and Second Mosh'aru Tablets to Yeh'kinya in Tanaris.
  - drop:First Mosh'aru Tablet: Theka the Martyr L46-46 elite @ ?
  - drop:First Mosh'aru Tablet: Theka the Martyr Shapeshift L1-1 elite @ ?
  - drop:Second Mosh'aru Tablet: Hydromancer Velratha L46-46 elite @ ?
- chain: preQuestSingle=[3520] nextQuestInChain=4787

## 97530 Dunemaul Dues  [ql 47 req 40] xp=4200 
- start: Security Chief Bilgewhizzle(npc 7882) @ Tanaris 67.1,23.9
- end: Security Chief Bilgewhizzle @ Tanaris 67.1,23.9
- obj: Security Chief Bilgewhizzle of Steamwheedle Port in Tanaris wants you to recover a particularly shiny bangle bracelet lost near the Dunemaul ogre compound.
  - drop:Brilliantly Polished Bangle: Dunemaul Ogre L45-46 normal @ Tanaris 41.7,68.4
  - drop:Brilliantly Polished Bangle: Dunemaul Enforcer L46-47 normal @ Tanaris 40.4,58.9
  - drop:Brilliantly Polished Bangle: Dunemaul Ogre Mage L46-47 normal @ Tanaris 43.4,61.5
  - drop:Brilliantly Polished Bangle: Dunemaul Brute L46-48 normal @ Tanaris 40.9,57.3
  - drop:Brilliantly Polished Bangle: Dunemaul Warlock L47-48 normal @ Tanaris 42.8,63.5

## 2750 A Bad Egg  [ql 47 req 42] xp=None REPEAT
- start: Curgle Cranklehop(npc 7763) @ Tanaris 52.4,26.9
- end: Curgle Cranklehop @ Tanaris 52.4,26.9
- chain: preQuestSingle=[2741]

## 8893 The Super Egg-O-Matic  [ql 47 req 42] xp=None REPEAT
- start: Egg-O-Matic(object 142071) @ Tanaris 52.4,27.0
- end: Egg-O-Matic @ Tanaris 52.4,27.0
  - loot:Hippogryph Egg: object Hippogryph Egg @ Feralas 57.1,76.3
- chain: preQuestSingle=[2741]

## 10 The Scrimshank Redemption  [ql 48 req 39] xp=4400 
- start: Senior Surveyor Fizzledowser(npc 7724) @ Tanaris 50.2,27.5
- end: Senior Surveyor Fizzledowser @ Tanaris 50.2,27.5
- obj: Discover the fate of Junior Surveyor Scrimshank, and bring either him or his surveying equipment to Senior Surveyor Fizzledowser in Gadgetzan.
  - loot:Scrimshank's Surveying Gear: object Scrimshank's Surveying Gear @ Tanaris 56.0,71.2
- chain: preQuestSingle=[82] nextQuestInChain=110

## 32 Rise of the Silithid  [ql 48 req 39] xp=5450 
- start: Senior Surveyor Fizzledowser(npc 7724) @ Tanaris 50.2,27.5
- end: Zilzibin Drumlore @ Orgrimmar 56.3,46.7
- obj: Take the report to Zilzibin Drumlore in Orgrimmar.
- chain: preQuestSingle=[113]

## 110 Insect Part Analysis  [ql 48 req 39] xp=440 
- start: Senior Surveyor Fizzledowser(npc 7724) @ Tanaris 50.2,27.5
- end: Alchemist Pestlezugg @ Tanaris 50.9,27.0
- obj: Check in Gadgetzan for Alchemist Pestlezugg and his analysis of the insect parts.
- chain: preQuestSingle=[10] nextQuestInChain=113

## 113 Insect Part Analysis  [ql 48 req 39] xp=440 
- start: Alchemist Pestlezugg(npc 5594) @ Tanaris 50.9,27.0
- end: Senior Surveyor Fizzledowser @ Tanaris 50.2,27.5
- obj: Deliver the report to Senior Surveyor Fizzledowser in Gadgetzan. Be sure he gives you a copy of the report, as Alchemist Pestlezugg has requested.
- chain: preQuestSingle=[110]

## 351 Find OOX-17/TN!  [ql 48 req 43] xp=4400 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Homing Robot OOX-17/TN @ Tanaris 60.2,64.7
- obj: Bring the distress beacon to Oglethorpe's homing robot.
- chain: nextQuestInChain=648

## 648 Rescue OOX-17/TN!  [ql 48 req 43] xp=5450 
- start: Homing Robot OOX-17/TN(npc 7784) @ Tanaris 60.2,64.7
- end: Oglethorpe Obnoticus @ Stranglethorn Vale 28.4,76.3
- obj: Escort OOX-17/TN to Steamwheedle Port, then report to Oglethorpe Obnoticus in Booty Bay.
- chain: preQuestSingle=[351]

## 3161 Gahz'ridian  [ql 48 req 43] xp=4400 
- start: Marvon Rivetseeker(npc 7771) @ Tanaris 52.7,45.9
- end: Marvon Rivetseeker @ Tanaris 52.7,45.9
- obj: Marvon Rivetseeker in Tanaris wants you to collect 30 Gahz'ridian Ornaments.
  - loot:Gahz'ridian Ornament: object Gahz'ridian @ Tanaris 46.6,54.9

## 2605 The Thirsty Goblin  [ql 49 req 44] xp=4550 
- start: Marin Noggenfogger(npc 7564) @ Tanaris 51.8,28.7
- end: Marin Noggenfogger @ Tanaris 51.8,28.7
- obj: Collect a Laden Dew Gland and bring it to Marin Noggenfogger in Gadgetzan.
  - drop:Laden Dew Gland: Thistleshrub Dew Collector L47-48 normal @ Tanaris 29.3,65.9
- chain: nextQuestInChain=2606

## 2606 In Good Taste  [ql 49 req 44] xp=455 
- start: Marin Noggenfogger(npc 7564) @ Tanaris 51.8,28.7
- end: Sprinkle @ Tanaris 51.1,26.9
- obj: Marin Noggenfogger wants you to speak with Sprinkle in Gadgetzan.
- chain: preQuestSingle=[2605] nextQuestInChain=2641

## 2641 Sprinkle's Secret Ingredient  [ql 49 req 44] xp=4550 
- start: Sprinkle(npc 7583) @ Tanaris 51.1,26.9
- end: Sprinkle @ Tanaris 51.1,26.9
- obj: Sprinkle in Gadgetzan wants you to collect a Violet Tragan and return it to her.
  - loot:Violet Tragan: object Violet Tragan @ The Hinterlands 40.6,59.7
- chain: preQuestSingle=[2606] nextQuestInChain=2661

## 2661 Delivery for Marin  [ql 49 req 44] xp=455 
- start: Sprinkle(npc 7583) @ Tanaris 51.1,26.9
- end: Marin Noggenfogger @ Tanaris 51.8,28.7
- obj: Sprinkle wants to you take the Violet Powder to Marin Noggenfogger in Gadgetzan.
- chain: preQuestSingle=[2641] nextQuestInChain=2662

## 2662 Noggenfogger Elixir  [ql 49 req 44] xp=None 
- start: Marin Noggenfogger(npc 7564) @ Tanaris 51.8,28.7
- end: Marin Noggenfogger @ Tanaris 51.8,28.7
- obj: Marin Noggenfogger wants you to speak to him again after he creates his elixir.
- chain: preQuestSingle=[2661]

## 5863 The Dunemaul Compound  [ql 49 req 44] xp=4550 
- start: Andi Lynn(npc 11758) @ Tanaris 52.8,27.4
- end: Andi Lynn @ Tanaris 52.8,27.4
- obj: Andi Lynn in Gadgetzan wants you to destroy the Dunemaul Compound by killing 10 Dunemaul Brutes, 10 Dunemaul Enforcers, and Gor'marok the Ravager.
  - kill: Dunemaul Brute L46-48 normal @ Tanaris 40.9,57.3
  - kill: Dunemaul Enforcer L46-47 normal @ Tanaris 40.4,58.9
  - kill: Gor'marok the Ravager L49-49 normal @ Tanaris 41.5,57.8

## 1560 Tooga's Quest  [ql 50 req 40] xp=5900 
- start: Tooga(npc 5955) @ Tanaris 30.3,67.4
- end: Torta @ Tanaris 66.6,25.7
- obj: Show Tooga the way back to his wife, Torta.
  - kill: Torta L45-45 normal @ Tanaris 66.6,25.7

## 3321 Did You Lose This?  [ql 50 req 40] xp=7100 PROF
- start: Trenton Lighthammer(npc 7804) @ Tanaris 51.4,28.8
- end: Trenton Lighthammer @ Tanaris 51.4,28.8
- obj: Wait for Trenton to finish his work.
  - kill: Trenton Lighthammer L55-55 normal @ Tanaris 51.4,28.8
- chain: preQuestGroup=[2771, 2772, 2773]

## 4787 The Ancient Egg  [ql 50 req 40] xp=5900 
- start: Yeh'kinya(npc 8579) @ Tanaris 67.0,22.4
- end: Yeh'kinya @ Tanaris 67.0,22.4
- obj: Bring the Ancient Egg to Yeh'kinya in Tanaris.
  - loot:Ancient Egg: object Ancient Egg @ The Hinterlands 57.6,86.8
- chain: preQuestSingle=[3527] nextQuestInChain=3528

## 97540 Oasis  [ql 50 req 40] xp=3550 
- start: Tooga(npc 5955) @ Tanaris 30.3,67.4
- end: Tooga @ Tanaris 30.3,67.4
- obj: Show the newly quenched Tooga the way back to his wife, Torta.

## 2954 The Stone Watcher  [ql 50 req 45] xp=4700 
- start: Stone Watcher of Norgannon(npc 7918) @ Tanaris 37.6,81.4; Uldum Pedestal(object 142343) @ Tanaris 37.6,81.4
- end: Uldum Pedestal @ Tanaris 37.6,81.4
- obj: Learn the purpose of the Stone Watcher of Norgannon, and then interact with the Uldum Pedestal in the Tanaris desert.
  - kill: Stone Watcher of Norgannon L60-60 normal @ Tanaris 37.6,81.4
- chain: preQuestSingle=[2946, 2966]

## 2967 Return to Thunder Bluff  [ql 50 req 45] xp=470 
- start: Uldum Pedestal(object 142343) @ Tanaris 37.6,81.4
- end: Nara Wildmane @ Thunder Bluff 75.7,31.6
- obj: Speak with Nara Wildmane in Thunder Bluff.
- chain: preQuestSingle=[2954] nextQuestInChain=2968

## 3362 Thistleshrub Valley  [ql 50 req 45] xp=4700 
- start: Tran'rek(npc 7876) @ Tanaris 51.6,26.8
- end: Tran'rek @ Tanaris 51.6,26.8
- obj: Tran'rek in Gadgetzan wants you to kill 8 Gnarled Thistleshrubs and 8 Thistleshrub Rootshapers.
  - kill: Gnarled Thistleshrub L48-49 normal @ Tanaris 29.1,65.5
  - kill: Thistleshrub Rootshaper L49-50 normal @ Tanaris 29.4,65.5

## 3444 The Stone Circle  [ql 51 req 46] xp=4900 
- start: Marvon Rivetseeker(npc 7771) @ Tanaris 52.7,45.9
- end: Marvon Rivetseeker @ Tanaris 52.7,45.9
- obj: Retrieve the Stone Circle from Marvon Rivetseeker's workshop in Ratchet.
  - loot:Stone Circle: object Marvon's Chest @ The Barrens 62.5,38.5
- chain: preQuestSingle=[3380, 3445]

## 3446 Into the Depths  [ql 51 req 46] xp=4900 DUNGEON
- start: Marvon Rivetseeker(npc 7771) @ Tanaris 52.7,45.9
- end: Altar of Hakkar @ ?
- obj: Find the Altar of Hakkar in the Sunken Temple in Swamp of Sorrows.
- chain: preQuestSingle=[3444]

## 3447 Secret of the Circle  [ql 51 req 46] xp=6100 DUNGEON
- start: Marvon Rivetseeker(npc 7771) @ Tanaris 52.7,45.9
- end: Idol of Hakkar @ ?
- obj: Travel into the Sunken Temple and discover the secret hidden in the circle of statues.
- chain: preQuestSingle=[3444]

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

## 3528 The God Hakkar  [ql 53 req 40] xp=7900 DUNGEON
- start: Yeh'kinya(npc 8579) @ Tanaris 67.0,22.4
- end: Yeh'kinya @ Tanaris 67.0,22.4
- obj: Bring the Filled Egg of Hakkar to Yeh'kinya in Tanaris.
- chain: preQuestSingle=[4787] nextQuestInChain=5065

## 4324 Yuka Screwspigot  [ql 53 req 48] xp=2650 DUNGEON
- start: Yorba Screwspigot(npc 9706) @ Tanaris 67.0,24.0
- end: Yuka Screwspigot @ Burning Steppes 66.1,21.9
- obj: Speak with Yuka Screwspigot in the Burning Steppes.
- chain: nextQuestInChain=4136 breadcrumbForQuestId=4136

## 4496 Bungle in the Jungle  [ql 53 req 50] xp=5250 
- start: Alchemist Pestlezugg(npc 5594) @ Tanaris 50.9,27.0
- end: Alchemist Pestlezugg @ Tanaris 50.9,27.0
- obj: Bring a Gorishi Scent Gland and 5 Un'Goro Soil samples to Alchemist Pestlezugg in Gadgetzan.
  - drop:Gorishi Scent Gland: Gorishi Wasp L51-52 normal @ Un Goro Crater 50.1,78.9
  - drop:Gorishi Scent Gland: Gorishi Worker L51-52 normal @ Un Goro Crater 49.0,79.8
  - drop:Gorishi Scent Gland: Gorishi Reaver L51-53 normal @ Un Goro Crater 48.5,81.4
  - drop:Gorishi Scent Gland: Gorishi Stinger L52-53 normal @ Un Goro Crater 47.0,83.6
  - drop:Gorishi Scent Gland: Gorishi Tunneler L52-53 normal @ Un Goro Crater 46.2,84.3
  - drop:Gorishi Scent Gland: Gorishi Hive Guard L54-54 normal @ Un Goro Crater 43.9,81.3
  - drop:Gorishi Scent Gland: Gorishi Hive Queen L56-56 normal @ Un Goro Crater 43.9,81.4
  - loot:Un'Goro Soil: object Un'Goro Dirt Pile @ Un Goro Crater 47.1,54.0
- chain: preQuestSingle=[4493, 4494] nextQuestInChain=4507

## 4504 Super Sticky  [ql 54 req 48] xp=5450 
- start: Tran'rek(npc 7876) @ Tanaris 51.6,26.8
- end: Tran'rek @ Tanaris 51.6,26.8
- obj: Collect 12 samples of Super Sticky Tar for Tran'rek in Gadgetzan.
  - drop:Super Sticky Tar: Tar Beast L50-51 normal @ Un Goro Crater 56.2,29.4
  - drop:Super Sticky Tar: Tar Lurker L52-54 normal @ Un Goro Crater 47.7,20.9
  - drop:Super Sticky Tar: Tar Lord L53-54 normal @ Un Goro Crater 48.6,21.8
  - drop:Super Sticky Tar: Tar Creeper L51-52 normal @ Un Goro Crater 55.7,29.8

## 4507 Pawn Captures Queen  [ql 54 req 50] xp=5450 
- start: Alchemist Pestlezugg(npc 5594) @ Tanaris 50.9,27.0
- end: Alchemist Pestlezugg @ Tanaris 50.9,27.0
- obj: Defeat the Gorishi Hive Queen once she is summoned.
- obj: 
  - drop:Gorishi Queen Brain: Gorishi Hive Queen L56-56 normal @ Un Goro Crater 43.9,81.4
- chain: preQuestSingle=[4496]

## 4509 Calm Before the Storm  [ql 54 req 50] xp=540 
- start: Alchemist Pestlezugg(npc 5594) @ Tanaris 50.9,27.0
- end: Zilzibin Drumlore @ Orgrimmar 56.3,46.7
- obj: Bring Pestlezugg's Un'Goro Report to Zilzibin Drumlore in Orgrimmar.
- chain: preQuestSingle=[4507] nextQuestInChain=4511

## 5802 Fire Plume Forged  [ql 57 req 55] xp=4500 
- start: Krinkle Goodsteel(npc 5411) @ Tanaris 51.5,28.8
- end: Apothecary Dithers @ Tirisfal Glades 83.3,69.2
- obj: Take the Skeleton Key Mold and 2 Thorium Bars to the top of Fire Plume Ridge in Un'Goro Crater. Use the Skeleton Key Mold by the lava lake to forge the Unfinished Skeleton Key.
- obj: 
  - loot:Unfinished Skeleton Key: object Fire Plume Ridge Lava Lake @ Un Goro Crater 48.9,47.0
- chain: preQuestSingle=[5514] nextQuestInChain=5804

## 4788 The Final Tablets  [ql 58 req 40] xp=7750 DUNGEON
- start: Prospector Ironboot(npc 10460) @ Tanaris 66.9,24.0
- end: Prospector Ironboot @ Tanaris 66.9,24.0
- obj: Bring the Fifth and Sixth Mosh'aru Tablets to Prospector Ironboot in Tanaris.
  - loot:Fifth Mosh'aru Tablet: object Fifth Mosh'aru Tablet @ ?
  - loot:Sixth Mosh'aru Tablet: object Sixth Mosh'aru Tablet @ ?
- chain: preQuestSingle=[5065] nextQuestInChain=8181

## 5065 The Lost Tablets of Mosh'aru  [ql 58 req 40] xp=7750 
- start: Prospector Ironboot(npc 10460) @ Tanaris 66.9,24.0
- end: Prospector Ironboot @ Tanaris 66.9,24.0
- obj: Bring the Third and Fourth Mosh'aru Tablets to Prospector Ironboot in Tanaris.
  - loot:Third Mosh'aru Tablet: object Third Mosh'aru Tablet @ Eastern Plaguelands 63.4,7.8
  - loot:Fourth Mosh'aru Tablet: object Fourth Mosh'aru Tablet @ Eastern Plaguelands 63.8,10.2
- chain: preQuestSingle=[3528] nextQuestInChain=4788

## 8181 Confront Yeh'kinya  [ql 58 req 40] xp=6200 DUNGEON
- start: Prospector Ironboot(npc 10460) @ Tanaris 66.9,24.0
- end: Yeh'kinya @ Tanaris 67.0,22.4
- obj: Speak with Yeh'kinya.
- chain: preQuestSingle=[4788] nextQuestInChain=8182

## 8182 The Hand of Rastakhan  [ql 58 req 40] xp=9300 
- start: Prospector Ironboot(npc 10460) @ Tanaris 66.9,24.0
- end: Molthor @ Stranglethorn Vale 15.0,15.1
- obj: Speak with Molthor in Stranglethorn.
- chain: preQuestSingle=[8181]

## 8671 Ragetotem the Elder  [ql 60 req 1] xp=None 
- start: Elder Ragetotem(npc 15573) @ Tanaris 36.3,80.5
- end: Elder Ragetotem @ Tanaris 36.3,80.5

## 8684 Dreamseer the Elder  [ql 60 req 1] xp=None 
- start: Elder Dreamseer(npc 15586) @ Tanaris 51.5,27.9
- end: Elder Dreamseer @ Tanaris 51.5,27.9

## 9268 War at Sea  [ql 60 req 40] xp=None REPEAT
- start: Rumsen Fizzlebrack(npc 16417) @ Tanaris 50.4,26.2
- end: Rumsen Fizzlebrack @ Tanaris 50.4,26.2
  - loot:Mageweave Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Mageweave Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 39.3,57.9
  - loot:Mageweave Cloth: object 105570 @ ?
  - loot:Mageweave Cloth: object Horde Chest @ Arathi Highlands 61.0,57.0
  - drop:Strong Flux: Dalaran Miner L15-15 normal @ Silverpine Forest 62.5,62.6
  - drop:Strong Flux: Tink Sprocketwhistle L24-24 normal @ ?

## 2741 The Super Egg-O-Matic  [ql 60 req 42] xp=4950 
- start: Egg-O-Matic(object 142071) @ Tanaris 52.4,27.0
- end: Egg-O-Matic @ Tanaris 52.4,27.0
  - loot:Hippogryph Egg: object Hippogryph Egg @ Feralas 57.1,76.3

## 2747 An Extraordinary Egg  [ql 60 req 42] xp=None REPEAT
- start: Curgle Cranklehop(npc 7763) @ Tanaris 52.4,26.9
- end: Curgle Cranklehop @ Tanaris 52.4,26.9
- chain: preQuestSingle=[2741]

## 2748 A Fine Egg  [ql 60 req 42] xp=None REPEAT
- start: Curgle Cranklehop(npc 7763) @ Tanaris 52.4,26.9
- end: Curgle Cranklehop @ Tanaris 52.4,26.9
- chain: preQuestSingle=[2741]

## 2749 An Ordinary Egg  [ql 60 req 42] xp=None REPEAT
- start: Curgle Cranklehop(npc 7763) @ Tanaris 52.4,26.9
- end: Curgle Cranklehop @ Tanaris 52.4,26.9
- chain: preQuestSingle=[2741]

## 7652 A Blue Light Bargain  [ql 60 req 50] xp=None PROF
- start: Derotain Mudsipper(npc 14567) @ Tanaris 51.4,28.7
- end: Derotain Mudsipper @ Tanaris 51.4,28.7

## 7653 Imperial Plate Belt  [ql 60 req 50] xp=None PROF
- start: Derotain Mudsipper(npc 14567) @ Tanaris 51.4,28.7
- end: Derotain Mudsipper @ Tanaris 51.4,28.7
- chain: preQuestSingle=[7652]

## 7654 Imperial Plate Boots  [ql 60 req 50] xp=None PROF
- start: Derotain Mudsipper(npc 14567) @ Tanaris 51.4,28.7
- end: Derotain Mudsipper @ Tanaris 51.4,28.7
- chain: preQuestSingle=[7652]

## 7655 Imperial Plate Bracer  [ql 60 req 50] xp=None PROF
- start: Derotain Mudsipper(npc 14567) @ Tanaris 51.4,28.7
- end: Derotain Mudsipper @ Tanaris 51.4,28.7
- chain: preQuestSingle=[7652]

## 7656 Imperial Plate Chest  [ql 60 req 50] xp=None PROF
- start: Derotain Mudsipper(npc 14567) @ Tanaris 51.4,28.7
- end: Derotain Mudsipper @ Tanaris 51.4,28.7
- chain: preQuestSingle=[7652]

## 7657 Imperial Plate Helm  [ql 60 req 50] xp=None PROF
- start: Derotain Mudsipper(npc 14567) @ Tanaris 51.4,28.7
- end: Derotain Mudsipper @ Tanaris 51.4,28.7
- chain: preQuestSingle=[7652]

## 7658 Imperial Plate Leggings  [ql 60 req 50] xp=None PROF
- start: Derotain Mudsipper(npc 14567) @ Tanaris 51.4,28.7
- end: Derotain Mudsipper @ Tanaris 51.4,28.7
- chain: preQuestSingle=[7652]

## 7659 Imperial Plate Shoulders  [ql 60 req 50] xp=None PROF
- start: Derotain Mudsipper(npc 14567) @ Tanaris 51.4,28.7
- end: Derotain Mudsipper @ Tanaris 51.4,28.7
- chain: preQuestSingle=[7652]

## 84135 Beach Bot  [ql 60 req 55] xp=1650 CLASS:1
- start: Half-Buried Mech(object 456682) @ Tanaris 59.2,91.5
- end: Access Hatch @ Tanaris 59.3,91.6
- obj: Use a rock or something to dislodge parts of the mech.

## 84137 Mechanical Romance  [ql 60 req 55] xp=4950 
- start: Half-Buried Mech(object 456682) @ Tanaris 59.2,91.5; Access Hatch(object 456685) @ Tanaris 59.3,91.6
- end: Sebastian Jurgens @ Tanaris 55.3,95.5
- obj: Find a use for the Guided Buoyancy Accelerant

## 84138 Frosty Favors  [ql 60 req 55] xp=4950 
- start: Sebastian Jurgens(npc 228956) @ Tanaris 55.3,95.5
- end: Nami @ Mount Hyjal 60.1,61.2
- obj: Explain the book situation to Doctor Jurgens' colleague, Nami, in Winterspring.

## 8921 The Ectoplasmic Distiller  [ql 60 req 58] xp=6600 
- start: Mux Manascrambler(npc 16014) @ Tanaris 52.5,27.2
- end: Mux Manascrambler @ Tanaris 52.5,27.2
- obj: Return to Mux Manascrambler in Gadgetzan with 1 Delicate Arcanite Converter, 4 Greater Eternal Essence, 10 Stonescale Oil, 25 Volcanic Ash and 40 gold.
  - loot:Volcanic Ash: object Volcanic Ash @ Burning Steppes 59.1,43.6
- chain: preQuestSingle=[8922, 8923] nextQuestInChain=8924

## 8923 A Supernatural Device  [ql 60 req 58] xp=6600 
- start: Mokvar(npc 16012) @ Orgrimmar 35.0,38.3; Mokvar(npc 230317) @ Orgrimmar 35.0,38.3
- end: Mux Manascrambler @ Tanaris 52.5,27.2
- obj: Take the Sealed Venom Container to Mux Manascrambler in Gadgetzan.
- chain: preQuestSingle=[8913, 8914, 8915, 8916, 8917, 8918, 8919, 8920] nextQuestInChain=8921

## 8924 Hunting for Ectoplasm  [ql 60 req 58] xp=6600 
- start: Mux Manascrambler(npc 16014) @ Tanaris 52.5,27.2
- end: Mux Manascrambler @ Tanaris 52.5,27.2
- obj: Use the Ectoplasmic Distiller near incorporeal undead to collect 12 Scorched Ectoplasms in Silithus, 12 Frozen Ectoplasms in Winterspring and 12 Stable Ectoplasms in the Eastern Plaguelands. Bring the
  - drop:Scorched Ectoplasm: Tortured Druid L55-56 normal @ Silithus 62.1,52.6
  - drop:Scorched Ectoplasm: Tortured Sentinel L56-57 normal @ Silithus 62.7,53.1
  - drop:Frozen Ectoplasm: Suffering Highborne L54-55 normal @ Winterspring 53.1,42.9
  - drop:Frozen Ectoplasm: Anguished Highborne L55-56 normal @ Winterspring 53.5,43.8
  - drop:Stable Ectoplasm: Unseen Servant L55-56 normal @ Eastern Plaguelands 52.9,56.5
  - drop:Stable Ectoplasm: Eyeless Watcher L57-58 normal @ Eastern Plaguelands 51.8,35.9
  - drop:Stable Ectoplasm: Torn Screamer L53-55 normal @ Eastern Plaguelands 25.5,22.8
  - drop:Stable Ectoplasm: Hate Shrieker L55-57 normal @ Eastern Plaguelands 46.9,49.2
- chain: preQuestSingle=[8921] nextQuestInChain=8925

## 8925 A Portable Power Source  [ql 60 req 58] xp=6600 
- start: Mux Manascrambler(npc 16014) @ Tanaris 52.5,27.2
- end: Mux Manascrambler @ Tanaris 52.5,27.2
- obj: Find Magma Lord Bokk in the Burning Steppes, obtain his Magma Core and bring it to Mux Manascrambler in Gadgetzan.
  - drop:Magma Core: Magma Lord Bokk L58-60 normal @ Burning Steppes 35.4,57.8
- chain: preQuestSingle=[8924] nextQuestInChain=8928

## 8928 A Shifty Merchant  [ql 60 req 58] xp=3300 
- start: Mux Manascrambler(npc 16014) @ Tanaris 52.5,27.2
- end: Mux Manascrambler @ Tanaris 52.5,27.2
- obj: Search for an imp inside a cave at the entrance of Darkwhisper Gorge in southern Winterspring, purchase a Fel Elemental Rod and return to Mux Manascrambler in Gadgetzan.
- chain: preQuestSingle=[8925]

## 8978 Return to Mokvar  [ql 60 req 58] xp=6600 
- start: Mux Manascrambler(npc 16014) @ Tanaris 52.5,27.2
- end: Mokvar @ Orgrimmar 35.0,38.3; Mokvar @ Orgrimmar 35.0,38.3
- obj: Return to Mokvar in Orgrimmar with the Extra-Dimensional Ghost Revealer.
- chain: preQuestSingle=[8928]

## 8305 Long Forgotten Memories  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Crystalline Tear @ Silithus 28.7,89.1
- obj: Locate the Crystalline Tear in Silithus and gaze into its depths.
- chain: preQuestSingle=[8303] nextQuestInChain=8519

## 8555 The Charge of the Dragonflights  [ql 60 req 60] xp=660 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8519]

## 8576 Translating the Ledger  [ql 60 req 60] xp=660 
- start: Narain Soothfancy(npc 11811) @ Tanaris 65.2,18.6
- end: Narain Soothfancy @ Tanaris 65.2,18.6
- chain: preQuestSingle=[8575]

## 8577 Stewvul, Ex-B.F.F.  [ql 60 req 60] xp=6600 
- start: Narain Soothfancy(npc 11811) @ Tanaris 65.2,18.6
- end: Inconspicuous Crate @ Silverpine Forest 46.2,86.7
- obj: Narain Soothfancy wants you to find his ex-best friend forever (BFF), Stewvul, and take back the scrying goggles that Stewvul stole from him.
- chain: preQuestSingle=[8576] nextQuestInChain=8578

## 8584 Never Ask Me About My Business  [ql 60 req 60] xp=660 
- start: Narain Soothfancy(npc 11811) @ Tanaris 65.2,18.6
- end: Dirge Quikcleave @ Tanaris 52.6,28.1
- obj: Narain Soothfancy in Tanaris wants you to speak with Dirge Quikcleave in Gadgetzan.
- chain: preQuestSingle=[8576] nextQuestInChain=8585

## 8585 The Isle of Dread!  [ql 60 req 60] xp=6600 ELITE
- start: Dirge Quikcleave(npc 8125) @ Tanaris 52.6,28.1
- end: Dirge Quikcleave @ Tanaris 52.6,28.1
- obj: Recover Lakmaeran's Carcass and 20 Chimaerok Tenderloins for Dirge Quikcleave in Tanaris.
  - drop:Lakmaeran's Carcass: Lord Lakmaeran L62-62 elite @ Feralas 29.3,72.6
  - drop:Chimaerok Tenderloin: Chimaerok L60-61 elite @ Feralas 29.4,80.3
  - drop:Chimaerok Tenderloin: Arcane Chimaerok L60-62 elite @ Feralas 29.8,80.3
  - drop:Chimaerok Tenderloin: Chimaerok Devourer L61-62 elite @ Feralas 29.3,76.4
  - drop:Chimaerok Tenderloin: Lord Lakmaeran L62-62 elite @ Feralas 29.3,72.6
- chain: preQuestSingle=[8584] nextQuestInChain=8586

## 8586 Dirge's Kickin' Chimaerok Chops  [ql 60 req 60] xp=6600 ELITE
- start: Dirge Quikcleave(npc 8125) @ Tanaris 52.6,28.1
- end: Dirge Quikcleave @ Tanaris 52.6,28.1
- obj: Dirge Quikcleave in Gadgetzan wants you to bring him 20 Goblin Rocket Fuel and 20 Deeprock Salt.
  - drop:Goblin Rocket Fuel: Clunk L48-48 elite @ Searing Gorge 34.7,51.9
  - drop:Goblin Rocket Fuel: Spirestone Ogre Magus L54-55 elite @ ?
  - drop:Goblin Rocket Fuel: Tortured Druid L55-56 normal @ Silithus 62.1,52.6
  - drop:Goblin Rocket Fuel: Hive'Ashi Drone L57-58 normal @ Silithus 62.3,51.1
  - drop:Goblin Rocket Fuel: Stormpike Shredder Unit L60-60 elite @ ?
  - drop:Goblin Rocket Fuel: 7:XT L41-41 rare @ Badlands 28.2,69.1
  - drop:Deeprock Salt: Rock Elemental L39-40 normal @ Badlands 35.1,69.4
  - drop:Deeprock Salt: Felhunter L60-60 normal @ ?
- chain: preQuestSingle=[8585] nextQuestInChain=8587

## 8587 Return to Narain  [ql 60 req 60] xp=6600 
- start: Dirge Quikcleave(npc 8125) @ Tanaris 52.6,28.1
- end: Narain Soothfancy @ Tanaris 65.2,18.6
- obj: Deliver the 500 Pound Chicken to Narain Soothfancy in Tanaris.
- chain: preQuestSingle=[8586]

## 8597 Draconic for Dummies  [ql 60 req 60] xp=6600 
- start: Narain Soothfancy(npc 11811) @ Tanaris 65.2,18.6
- end: Freshly Dug Dirt @ Azeroth 30.0,89.2
- obj: Find Narain Soothfancy's book, buried on an island in the South Seas.
- chain: preQuestSingle=[8576] nextQuestInChain=8598 childQuests=[8599]

## 8598 rAnS0m  [ql 60 req 60] xp=3300 
- start: Freshly Dug Dirt(object 180652) @ Azeroth 30.0,89.2
- end: Narain Soothfancy @ Tanaris 65.2,18.6
- obj: Return the Ransom Letter to Narain Soothfancy in Tanaris.
- obj: 
- chain: preQuestSingle=[8597] nextQuestInChain=8606

## 8599 Love Song for Narain  [ql 60 req 60] xp=3300 
- start: Meridith the Mermaiden(npc 15526) @ Tanaris 59.4,96.0
- end: Narain Soothfancy @ Tanaris 65.2,18.6
- obj: Take Meridith's Love Letter to Narain Soothfancy in Tanaris.

## 8606 Decoy!  [ql 60 req 60] xp=6600 ELITE
- start: Narain Soothfancy(npc 11811) @ Tanaris 65.2,18.6
- end: Narain Soothfancy @ Tanaris 65.2,18.6
- obj: Narain Soothfancy in Tanaris wants you to travel to Winterspring and place the Bag of Gold at the drop off point documented by the booknappers.
  - kill: Number Two L61-61 elite @ Winterspring 67.2,72.6
- chain: preQuestSingle=[8598] nextQuestInChain=8620

## 8620 The Only Prescription  [ql 60 req 60] xp=6600 
- start: Narain Soothfancy(npc 11811) @ Tanaris 65.2,18.6
- end: Narain Soothfancy @ Tanaris 65.2,18.6
- obj: Recover the 8 lost chapters of Draconic for Dummies and combine them with the Magical Book Binding and return the completed book of Draconic for Dummies: Volume II to Narain Soothfancy in Tanaris.
- chain: preQuestSingle=[8606]

## 8728 The Good News and The Bad News  [ql 60 req 60] xp=6600 ELITE
- start: Narain Soothfancy(npc 11811) @ Tanaris 65.2,18.6
- end: Narain Soothfancy @ Tanaris 65.2,18.6
- obj: Narain Soothfancy in Tanaris wants you to bring him 20 Arcanite Bars, 10 Elementium Ore, 10 Azerothian Diamonds, and 10 Blue Sapphires.
  - drop:Elementium Ore: Blackwing Technician L60-60 elite @ ?
  - drop:Azerothian Diamond: Cliff Breaker L54-55 elite @ Azshara 62.0,58.1
  - drop:Azerothian Diamond: Anubisath Guardian L62-62 elite @ ?
  - loot:Azerothian Diamond: object Small Thorium Vein @ Burning Steppes 59.5,46.3
  - loot:Azerothian Diamond: object Ooze Covered Thorium Vein @ Un Goro Crater 47.4,83.0
  - loot:Azerothian Diamond: object Small Thorium Vein @ Blasted Lands 62.6,6.4
  - loot:Azerothian Diamond: object Solid Chest @ Burning Steppes 59.3,48.4
  - loot:Azerothian Diamond: object Solid Chest @ Eastern Plaguelands 62.0,41.4
- chain: preQuestGroup=[8578, 8587, 8620] nextQuestInChain=8729

## 8729 The Wrath of Neptulon  [ql 60 req 60] xp=9950 ELITE
- start: Narain Soothfancy(npc 11811) @ Tanaris 65.2,18.6
- end: Anachronos @ Tanaris 65.3,50.0
- obj: Use the Arcanite Buoy at the Swirling Maelstrom at the Bay of Storms in Azshara.
  - drop:Blue Scepter Shard: Maws L63-63 boss @ ?
- chain: preQuestSingle=[8728]

## 8742 The Might of Kalimdor  [ql 60 req 60] xp=9950 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestGroup=[8729, 8730, 8741]

## 8747 The Path of the Protector  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: nextQuestInChain=8748 exclusiveTo=[8752, 8757]

## 8748 The Path of the Protector  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8747] nextQuestInChain=8749 exclusiveTo=[8752, 8757]

## 8749 The Path of the Protector  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8748] nextQuestInChain=8750 exclusiveTo=[8752, 8757]

## 8750 The Path of the Protector  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8749] nextQuestInChain=8751 exclusiveTo=[8752, 8757]

## 8751 The Protector of Kalimdor  [ql 60 req 60] xp=9950 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8750] nextQuestInChain=8764 exclusiveTo=[8752, 8757]

## 8752 The Path of the Conqueror  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: nextQuestInChain=8753 exclusiveTo=[8747, 8757]

## 8753 The Path of the Conqueror  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8752] nextQuestInChain=8754 exclusiveTo=[8747, 8757]

## 8754 The Path of the Conqueror  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8753] nextQuestInChain=8755 exclusiveTo=[8747, 8757]

## 8755 The Path of the Conqueror  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8754] nextQuestInChain=8756 exclusiveTo=[8747, 8757]

## 8756 The Qiraji Conqueror  [ql 60 req 60] xp=9950 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8755] nextQuestInChain=8766 exclusiveTo=[8747, 8757]

## 8757 The Path of the Invoker  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: nextQuestInChain=8758 exclusiveTo=[8747, 8752]

## 8758 The Path of the Invoker  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8757] nextQuestInChain=8759 exclusiveTo=[8747, 8752]

## 8759 The Path of the Invoker  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8758] nextQuestInChain=8760 exclusiveTo=[8747, 8752]

## 8760 The Path of the Invoker  [ql 60 req 60] xp=6600 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8759] nextQuestInChain=8761 exclusiveTo=[8747, 8752]

## 8761 The Grand Invoker  [ql 60 req 60] xp=9950 
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- chain: preQuestSingle=[8760] nextQuestInChain=8765 exclusiveTo=[8747, 8752]

## 8764 The Changing of Paths - Protector No More  [ql 60 req 60] xp=None REPEAT ELITE
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
  - drop:Stone Scarab: Vekniss Soldier L61-61 elite @ ?
  - drop:Stone Scarab: Vekniss Warrior L61-61 elite @ ?
  - drop:Stone Scarab: Vekniss Guardian L61-61 elite @ ?
  - drop:Stone Scarab: Vekniss Stinger L62-62 elite @ ?
  - drop:Stone Scarab: Vekniss Wasp L60-60 elite @ ?
  - drop:Stone Scarab: Vekniss Hive Crawler L62-62 elite @ ?
  - drop:Stone Scarab: Qiraji Mindslayer L61-61 elite @ ?
  - drop:Stone Scarab: Qiraji Brainwasher L61-61 elite @ ?
- chain: preQuestSingle=[8751]

## 8765 The Changing of Paths - Invoker No More  [ql 60 req 60] xp=None REPEAT ELITE
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
  - drop:Bronze Scarab: Vekniss Soldier L61-61 elite @ ?
  - drop:Bronze Scarab: Vekniss Warrior L61-61 elite @ ?
  - drop:Bronze Scarab: Vekniss Guardian L61-61 elite @ ?
  - drop:Bronze Scarab: Vekniss Stinger L62-62 elite @ ?
  - drop:Bronze Scarab: Vekniss Wasp L60-60 elite @ ?
  - drop:Bronze Scarab: Vekniss Hive Crawler L62-62 elite @ ?
  - drop:Bronze Scarab: Qiraji Mindslayer L61-61 elite @ ?
  - drop:Bronze Scarab: Qiraji Brainwasher L61-61 elite @ ?
- chain: preQuestSingle=[8761]

## 8766 The Changing of Paths - Conqueror No More  [ql 60 req 60] xp=None REPEAT ELITE
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
  - drop:Bone Scarab: Vekniss Soldier L61-61 elite @ ?
  - drop:Bone Scarab: Vekniss Warrior L61-61 elite @ ?
  - drop:Bone Scarab: Vekniss Guardian L61-61 elite @ ?
  - drop:Bone Scarab: Vekniss Stinger L62-62 elite @ ?
  - drop:Bone Scarab: Vekniss Wasp L60-60 elite @ ?
  - drop:Bone Scarab: Vekniss Hive Crawler L62-62 elite @ ?
  - drop:Bone Scarab: Qiraji Mindslayer L61-61 elite @ ?
  - drop:Bone Scarab: Qiraji Brainwasher L61-61 elite @ ?
- chain: preQuestSingle=[8756]

## 9251 Atiesh, the Befouled Greatstaff  [ql 60 req 60] xp=9950 CLASS:1424 ELITE
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- obj: Anachronos at the Caverns of Time in Tanaris wants the Staff Head of Atiesh and the Base of Atiesh.
  - drop:Staff Head of Atiesh: Kel'Thuzad L63-63 boss @ ?
  - drop:Base of Atiesh: C'Thun L63-63 boss @ ?
- chain: preQuestSingle=[9250]

## 9257 Atiesh, Greatstaff of the Guardian  [ql 60 req 60] xp=9950 CLASS:16 ELITE
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- obj: Anachronos at the Caverns of Time in Tanaris wants you to take Atiesh, Greatstaff of the Guardian to Stratholme and use it on Consecrated Earth. Defeat the entity that is exorcised from the staff and 
  - kill: Atiesh L63-63 boss @ ?
- chain: preQuestSingle=[9251] exclusiveTo=[9269, 9270, 9271]

## 9269 Atiesh, Greatstaff of the Guardian  [ql 60 req 60] xp=9950 CLASS:1024 ELITE
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- obj: Anachronos at the Caverns of Time in Tanaris wants you to take Atiesh, Greatstaff of the Guardian to Stratholme and use it on Consecrated Earth. Defeat the entity that is exorcised from the staff and 
  - kill: Atiesh L63-63 boss @ ?
- chain: preQuestSingle=[9251] exclusiveTo=[9257, 9270, 9271]

## 9270 Atiesh, Greatstaff of the Guardian  [ql 60 req 60] xp=9950 CLASS:128 ELITE
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- obj: Anachronos at the Caverns of Time in Tanaris wants you to take Atiesh, Greatstaff of the Guardian to Stratholme and use it on Consecrated Earth. Defeat the entity that is exorcised from the staff and 
  - kill: Atiesh L63-63 boss @ ?
- chain: preQuestSingle=[9251] exclusiveTo=[9257, 9269, 9271]

## 9271 Atiesh, Greatstaff of the Guardian  [ql 60 req 60] xp=9950 CLASS:256 ELITE
- start: Anachronos(npc 15192) @ Tanaris 65.3,50.0
- end: Anachronos @ Tanaris 65.3,50.0
- obj: Anachronos at the Caverns of Time in Tanaris wants you to take Atiesh, Greatstaff of the Guardian to Stratholme and use it on Consecrated Earth. Defeat the entity that is exorcised from the staff and 
  - kill: Atiesh L63-63 boss @ ?
- chain: preQuestSingle=[9251] exclusiveTo=[9257, 9269, 9270]

## 96912 Field of Honor: Week 1  [ql 60 req 60] xp=None 
- start: Wizzik Dustfizz(npc 267525) @ Tanaris 51.9,27.2
- end: Wizzik Dustfizz @ Tanaris 51.9,27.2
- obj: Win 10 duels.

## 96913 Field of Honor: Week 2  [ql 60 req 60] xp=None DUNGEON
- start: Wizzik Dustfizz(npc 267525) @ Tanaris 51.9,27.2
- end: Wizzik Dustfizz @ Tanaris 51.9,27.2
- obj: Complete 3 Warsong Gulch battles.

## 96914 Field of Honor: Week 3  [ql 60 req 60] xp=None DUNGEON
- start: Wizzik Dustfizz(npc 267525) @ Tanaris 51.9,27.2
- end: Wizzik Dustfizz @ Tanaris 51.9,27.2
- obj: Kill 25 players of the enemy faction in Warsong Gulch.

## 96915 Field of Honor: Week 4  [ql 60 req 60] xp=None DUNGEON
- start: Wizzik Dustfizz(npc 267525) @ Tanaris 51.9,27.2
- end: Wizzik Dustfizz @ Tanaris 51.9,27.2
- obj: Complete 3 Arathi Basin battles.

## 84213 Rift Away  [ql 62 req 58] xp=10550 CLASS:1
- start: Sebastian Jurgens(npc 228956) @ Tanaris 55.3,95.5
- end: Mech Arm @ Tirisfal Glades 53.6,57.2
- obj: Use the Distant Communication Device to send the signal to Jurgens at either Tirisfal Glades or Westfall
- obj: Then, assist him in demonstrating the capabilities of his elecro transmitter.
