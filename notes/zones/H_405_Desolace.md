# H quests: Desolace (405) — 77 quests

## 5421 Fish in a Bucket  [ql 25 req 25] xp=None REPEAT
- start: Jinar'Zillen(npc 11317) @ Desolace 22.4,73.1
- end: Jinar'Zillen @ Desolace 22.4,73.1
  - drop:Shellfish: Drysnap Crawler L33-34 normal @ Desolace 25.8,62.5
  - drop:Shellfish: Drysnap Pincer L34-35 normal @ Desolace 26.1,59.5
  - loot:Shellfish: object Shellfish Trap @ Desolace 20.8,78.0

## 5763 Hunting in Stranglethorn  [ql 31 req 28] xp=1250 
- start: Roon Wildmane(npc 11877) @ Desolace 25.1,72.3
- end: Hemet Nesingwary @ Stranglethorn Vale 35.7,10.8
- obj: Bring Roon's Kodo Horn to Hemet Nesingwary in Stranglethorn.

## 1366 Centaur Bounty  [ql 31 req 30] xp=3750 
- start: Felgur Twocuts(npc 5395) @ Desolace 56.2,59.6
- end: Felgur Twocuts @ Desolace 56.2,59.6
- obj: Bring 15 Centaur Ears to Felgur Twocuts in Desolace.
  - drop:Centaur Ear: Kolkar Centaur L30-31 normal @ Desolace 69.1,46.5
  - drop:Centaur Ear: Kolkar Scout L30-31 normal @ Desolace 69.2,45.0
  - drop:Centaur Ear: Kolkar Mauler L31-32 normal @ Desolace 72.1,44.9
  - drop:Centaur Ear: Kolkar Windchaser L31-32 normal @ Desolace 72.0,44.8
  - drop:Centaur Ear: Kolkar Battle Lord L32-33 normal @ Desolace 72.9,46.6
  - drop:Centaur Ear: Kolkar Destroyer L32-33 normal @ Desolace 72.9,48.0
  - drop:Centaur Ear: Magram Scout L32-33 normal @ Desolace 69.2,70.7
  - drop:Centaur Ear: Magram Outrunner L32-33 normal @ Desolace 67.7,70.2
- chain: preQuestSingle=[1365]

## 1361 Regthar Deathgate  [ql 32 req 30] xp=640 
- start: Krusk(npc 2229) @ Hillsbrad Foothills 63.2,20.7; Nazgrel(npc 3230) @ Orgrimmar 32.3,35.8; Belgrom Rockmaul(npc 4485) @ Orgrimmar 75.2,34.2
- end: Regthar Deathgate @ The Barrens 45.3,28.4
- obj: Speak with Regthar Deathgate.
- chain: nextQuestInChain=1362 breadcrumbForQuestId=1362

## 1362 The Kolkar of Desolace  [ql 32 req 30] xp=640 
- start: Regthar Deathgate(npc 3389) @ The Barrens 45.3,28.4
- end: Felgur Twocuts @ Desolace 56.2,59.6
- obj: Speak with Felgur Twocuts at Ghost Walker Post in Desolace.
- chain: breadcrumbForQuestId=1365 breadcrumbs=[1361]

## 1434 Befouled by Satyr  [ql 33 req 25] xp=2650 
- start: Takata Steelblade(npc 5641) @ Desolace 52.6,54.4
- end: Takata Steelblade @ Desolace 52.6,54.4
- obj: Slay 7 Hatefury Rogues, 7 Hatefury Felsworn, 7 Hatefury Betrayers, and 7 Hatefury Hellcallers, and return to Takata Steelblade in Desolace.
  - kill: Hatefury Rogue L31-32 normal @ Desolace 74.7,17.8
  - kill: Hatefury Felsworn L31-32 normal @ Desolace 75.3,19.6
  - kill: Hatefury Betrayer L32-33 normal @ Desolace 75.7,19.0
  - kill: Hatefury Hellcaller L32-33 normal @ Desolace 75.6,18.9
- chain: preQuestSingle=[1432]

## 1435 The Burning of Spirits  [ql 33 req 25] xp=2650 
- start: Maurin Bonesplitter(npc 4498) @ Desolace 52.2,53.4
- end: Maurin Bonesplitter @ Desolace 52.2,53.4
- obj: Return the Burning Gem and 15 Infused Burning Gems to Maurin Bonesplitter in Desolace.
  - drop:Infused Burning Gem: Burning Blade Augur L30-31 normal @ Desolace 55.3,26.6
  - drop:Infused Burning Gem: Burning Blade Reaver L30-31 normal @ Desolace 55.3,28.5
  - drop:Infused Burning Gem: Burning Blade Adept L31-32 normal @ Desolace 54.4,27.8
  - drop:Infused Burning Gem: Burning Blade Felsworn L31-32 normal @ Desolace 54.8,27.9
  - drop:Infused Burning Gem: Burning Blade Shadowmage L32-33 normal @ Desolace 54.0,27.8
  - drop:Infused Burning Gem: Burning Blade Summoner L38-39 normal @ Desolace 67.6,77.8
  - drop:Infused Burning Gem: Burning Blade Invoker L39-40 normal @ Desolace 80.7,78.3
  - drop:Infused Burning Gem: Burning Blade Seer L33-33 normal @ Desolace 55.2,30.1
- chain: preQuestSingle=[1433]

## 1480 The Corrupter  [ql 33 req 25] xp=1300 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Maurin Bonesplitter @ Desolace 52.2,53.4
- obj: Bring the Flayed Demon Skin to Maurin Bonesplitter in Desolace.
- chain: nextQuestInChain=1481

## 1481 The Corrupter  [ql 33 req 25] xp=2650 
- start: Maurin Bonesplitter(npc 4498) @ Desolace 52.2,53.4
- end: Maurin Bonesplitter @ Desolace 52.2,53.4
- obj: Bring a Shadowstalker Scalp to Maurin Bonesplitter in Desolace.
  - drop:Shadowstalker Scalp: Hatefury Shadowstalker L32-33 normal @ Desolace 76.3,20.8
- chain: preQuestSingle=[1480] nextQuestInChain=1482

## 97265 Hate the Hatefury  [ql 33 req 28] xp=2650 
- start: Aka'rai(npc 268705) @ Desolace 25.3,67.0
- end: Aka'rai @ Desolace 25.3,67.0
- obj: Defeat a variety of Hatefury satyr at Sargeron in Desolace and then return to Aka'rai in Shadowprey Village.
  - kill: Hatefury Trickster L31-32 normal @ Desolace 76.4,21.0
  - kill: Hatefury Hellcaller L32-33 normal @ Desolace 75.6,18.9
  - kill: Hatefury Shadowstalker L32-33 normal @ Desolace 76.3,20.8
  - kill: Hatefury Felsworn L31-32 normal @ Desolace 75.3,19.6
  - kill: Hatefury Rogue L31-32 normal @ Desolace 74.7,17.8

## 1367 Magram Alliance  [ql 33 req 30] xp=660 
- start: Gurda Wildmane(npc 5412) @ Desolace 56.3,59.7
- end: Warug @ Desolace 75.0,68.2
- obj: Gain a Friendly reputation with the Magram, then speak with Warug.
- chain: nextQuestInChain=1369

## 1368 Gelkis Alliance  [ql 33 req 30] xp=660 
- start: Gurda Wildmane(npc 5412) @ Desolace 56.3,59.7
- end: Uthek the Wise @ Desolace 36.2,79.2
- obj: Gain a Friendly reputation with the Gelkis, then speak with Uthek the Wise.
- chain: nextQuestInChain=1370

## 1369 Broken Tears  [ql 33 req 30] xp=2650 
- start: Warug(npc 5398) @ Desolace 75.0,68.2
- end: Warug @ Desolace 75.0,68.2
- obj: Maintain your reputation with the Magram, and bring 3 Broken Tears to Warug in the Magram Village.
  - loot:Broken Tears: object Tear of Theradras @ Desolace 39.7,93.7
- chain: preQuestSingle=[1367, 1386] nextQuestInChain=92743

## 1433 Alliance Relations  [ql 33 req 30] xp=265 
- start: Takata Steelblade(npc 5641) @ Desolace 52.6,54.4
- end: Maurin Bonesplitter @ Desolace 52.2,53.4
- obj: Speak to Maurin Bonesplitter in Desolace.
- chain: preQuestSingle=[1432] nextQuestInChain=1435

## 1436 Alliance Relations  [ql 33 req 30] xp=2650 
- start: Takata Steelblade(npc 5641) @ Desolace 52.6,54.4
- end: Keldran @ Orgrimmar 22.6,52.6
- obj: Speak to Keldran in Orgrimmar.
- chain: preQuestGroup=[1434, 1435]

## 5741 Sceptre of Light  [ql 33 req 30] xp=2650 
- start: Azore Aldamort(npc 11863) @ Desolace 38.9,27.2
- end: Azore Aldamort @ Desolace 38.9,27.2
- obj: Get the Sceptre of Light and then return it to Azore Aldamort at the tower in Ethel Rethor.
- obj: 
  - drop:Sceptre of Light: Burning Blade Seer L33-33 normal @ Desolace 55.2,30.1
- chain: nextQuestInChain=6027

## 5561 Kodo Roundup  [ql 34 req 30] xp=2000 
- start: Smeed Scrabblescrew(npc 11596) @ Desolace 60.9,61.9
- end: Smeed Scrabblescrew @ Desolace 60.9,61.9
- obj: Bring five Tamed Kodos and the Kodo Kombobulator back to Smeed Scrabblescrew at Scrabblescrew's Camp.
  - killcredit: Aged Kodo L34-35 normal @ Desolace 52.3,50.6
  - killcredit: Dying Kodo L35-36 normal @ Desolace 51.4,55.1
  - killcredit: Ancient Kodo L36-37 normal @ Desolace 51.8,60.3

## 79950 Demons and You  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Mysterious Book(object 423898) @ Desolace 55.0,26.2
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Demons and You: object Mysterious Book @ Desolace 55.0,26.2

## 1482 The Corrupter  [ql 35 req 25] xp=2750 
- start: Maurin Bonesplitter(npc 4498) @ Desolace 52.2,53.4
- end: Maurin Bonesplitter @ Desolace 52.2,53.4
- obj: Bring an Oracle Crystal to Maurin Bonesplitter in Desolace.
  - drop:Oracle Crystal: Slitherblade Oracle L34-35 normal @ Desolace 30.9,12.5
- chain: preQuestSingle=[1481] nextQuestInChain=1484

## 1484 The Corrupter  [ql 35 req 25] xp=265 
- start: Maurin Bonesplitter(npc 4498) @ Desolace 52.2,53.4
- end: Takata Steelblade @ Desolace 52.6,54.4
- obj: Speak to Takata Steelblade in Desolace.
- chain: preQuestSingle=[1482] nextQuestInChain=1488

## 1365 Khan Dez'hepah  [ql 35 req 30] xp=3450 
- start: Felgur Twocuts(npc 5395) @ Desolace 56.2,59.6
- end: Felgur Twocuts @ Desolace 56.2,59.6
- obj: Bring Khan Dez'hepah's Head to Felgur Twocuts in Desolace.
  - drop:Khan Dez'hepah's Head: Khan Dez'hepah L35-35 normal @ Desolace 73.7,45.2
- chain: nextQuestInChain=1366 breadcrumbs=[1362]

## 1370 Stealing Supplies  [ql 35 req 30] xp=1350 
- start: Uthek the Wise(npc 5397) @ Desolace 36.2,79.2
- end: Uthek the Wise @ Desolace 36.2,79.2
- obj: Bring 6 bags of Crudely Dried Meat to Uthek the Wise in the Gelkis Village.
  - loot:Crudely Dried Meat: object Sack of Meat @ Desolace 70.8,76.7
- chain: preQuestSingle=[1368, 1384] nextQuestInChain=1373

## 1371 Gizmo for Warug  [ql 35 req 30] xp=2050 
- start: Warug(npc 5398) @ Desolace 75.0,68.2
- end: Warug @ Desolace 75.0,68.2
- obj: Maintain your reputation with the Magram, and bring an Advanced Target Dummy to Warug in the Magram Village in Desolace.
- chain: preQuestSingle=[1369] nextQuestInChain=1375

## 5821 Bodyguard for Hire  [ql 35 req 30] xp=2750 
- start: Cork Gizelton(npc 11625) @ Desolace 66.5,37.5
- end: Smeed Scrabblescrew @ Desolace 60.9,61.9
- obj: Escort the Gizelton Caravan past the Kolkar Centaur village. Talk with Smeed at Scrabblescrew's Camp for your reward.

## 92754 A New Need for Shadow Protection  [ql 35 req 30] xp=2050 
- start: Mirda(npc 253097) @ Desolace 70.5,70.4
- end: Mirda @ Desolace 70.5,70.4
- obj: Maintain your reputation with the Magram, and bring 3 Greater Shadow Protection Potions to Mirda in the Magram Village in Desolace.
- chain: preQuestSingle=[1369]

## 92755 Mysterious Mysticism  [ql 35 req 30] xp=2050 
- start: Halea(npc 253096) @ Desolace 69.8,78.0
- end: Halea @ Desolace 69.8,78.0
- obj: Maintain your reputation with the Gelkis, and bring 3 Greater Mystic Essences to Halea in the Gelkis Village in Desolace.
- chain: preQuestSingle=[1370]

## 92814 I Need a Tailor  [ql 35 req 30] xp=2050 
- start: Molkar(npc 253140) @ Desolace 35.7,92.2
- end: Molkar @ Desolace 35.7,92.2
- obj: Maintain your reputation with the Gelkis, and bring a White Bandit Mask to Molkar in the Gelkis Village in Desolace.
- chain: preQuestSingle=[1370]

## 92817 Leather Technique  [ql 35 req 30] xp=2050 
- start: Talra(npc 253166) @ Desolace 34.5,86.9
- end: Talra @ Desolace 34.5,86.9
- obj: Maintain your reputation with the Gelkis, and bring a Barbaric Harness to Talra in the Gelkis Village in Desolace.
- chain: preQuestSingle=[1370]

## 92818 Big, No, MASSIVE Iron Axes  [ql 35 req 30] xp=2050 
- start: Grolkar(npc 253163) @ Desolace 69.8,77.9
- end: Grolkar @ Desolace 69.8,77.9
- obj: Maintain your reputation with the Magram, and bring 2 Massive Iron Axes to Grolkar in the Magram Village in Desolace.
- chain: preQuestSingle=[1369]

## 6142 Clam Bait  [ql 35 req 31] xp=2750 
- start: Mai'Lahii(npc 12031) @ Desolace 22.6,72.0
- end: Mai'Lahii @ Desolace 22.6,72.0
- obj: Find 10 pieces of Soft-shelled Clam Meat and bring it back to Mai'Lahii at Shadowprey Village.
  - drop:Soft-shelled Clam Meat: Enraged Reef Crawler L30-32 normal @ Desolace 33.2,29.3
  - loot:Soft-shelled Clam Meat: object Giant Softshell Clam @ Desolace 31.9,30.9

## 6161 Claim Rackmore's Treasure!  [ql 36 req 30] xp=2800 
- start: Rackmore's Log(object 177787) @ Desolace 36.1,30.4
- end: Rackmore's Chest @ Desolace 30.0,8.7
- obj: Find Rackmore's Silver Key. Find Rackmore's Golden Key. Find and open Rackmore's Chest.
  - drop:Rackmore's Silver Key: Drysnap Crawler L33-34 normal @ Desolace 25.8,62.5
  - drop:Rackmore's Silver Key: Drysnap Pincer L34-35 normal @ Desolace 26.1,59.5
  - drop:Rackmore's Golden Key: Slitherblade Naga L32-33 normal @ Desolace 37.0,23.0
  - drop:Rackmore's Golden Key: Slitherblade Sorceress L32-33 normal @ Desolace 33.5,20.4
  - drop:Rackmore's Golden Key: Slitherblade Warrior L33-34 normal @ Desolace 33.3,19.9
  - drop:Rackmore's Golden Key: Slitherblade Myrmidon L34-35 normal @ Desolace 31.6,14.5
  - drop:Rackmore's Golden Key: Slitherblade Razortail L35-36 normal @ Desolace 29.9,10.3
  - drop:Rackmore's Golden Key: Slitherblade Tidehunter L36-37 normal @ Desolace 30.7,10.5

## 6143 Other Fish to Fry  [ql 36 req 32] xp=2800 
- start: Drulzegar Skraghook(npc 12340) @ Desolace 23.3,72.9
- end: Drulzegar Skraghook @ Desolace 23.3,72.9
- obj: Slay 7 Slitherblade Myrmidon, 7 Slitherblade Naga, and 5 Slitherblade Sorceresses, and then talk to Drulzegar at Shadowprey in Desolace.
  - kill: Slitherblade Myrmidon L34-35 normal @ Desolace 31.6,14.5
  - kill: Slitherblade Naga L32-33 normal @ Desolace 37.0,23.0
  - kill: Slitherblade Sorceress L32-33 normal @ Desolace 33.5,20.4

## 1373 Ongeku  [ql 37 req 30] xp=2850 
- start: Uthek the Wise(npc 5397) @ Desolace 36.2,79.2
- end: Uthek the Wise @ Desolace 36.2,79.2
- obj: Maintain your reputation with the Gelkis, and bring a Draenethyst Shard to Uthek the Wise in the Gelkis Village in Desolace.
  - drop:Draenethyst Shard: Ongeku L37-37 normal @ Swamp Of Sorrows 65.1,22.0
- chain: preQuestSingle=[1370] nextQuestInChain=93034

## 1374 Khan Jehn  [ql 37 req 30] xp=2850 
- start: Uthek the Wise(npc 5397) @ Desolace 36.2,79.2
- end: Uthek the Wise @ Desolace 36.2,79.2
- obj: Bring the Khan Jehn's Head to Uthek the Wise in the Gelkis Village in Desolace.
  - drop:Khan Jehn's Head: Khan Jehn L37-42 normal @ Desolace 66.0,80.4
- chain: preQuestSingle=[1373] nextQuestInChain=1380

## 1375 Khan Shaka  [ql 37 req 30] xp=2850 
- start: Warug(npc 5398) @ Desolace 75.0,68.2
- end: Warug @ Desolace 75.0,68.2
- obj: Maintain your reputation with the Magram, and bring the Head of Khan Shaka to Warug in the Magram Village in Desolace.
  - drop:Khan Shaka's Head: Khan Shaka L37-37 normal @ Desolace 40.5,95.5
- chain: preQuestSingle=[1371] nextQuestInChain=1381

## 5386 Catch of the Day  [ql 37 req 32] xp=2100 
- start: Nataka Longhorn(npc 11259) @ Desolace 55.4,55.8
- end: Nataka Longhorn @ Desolace 55.4,55.8
- obj: Talk to Jinar'Zillen at Shadowprey Village, and then bring Nataka Longhorn 2 Bloodbelly fish.
  - drop:Bloodbelly Fish: Jinar'Zillen L37-37 normal @ Desolace 22.4,73.1

## 6027 Book of the Ancients  [ql 38 req 30] xp=3550 
- start: Azore Aldamort(npc 11863) @ Desolace 38.9,27.2
- end: Azore Aldamort @ Desolace 38.9,27.2
- obj: Get the Book of the Ancients and return it to Azore Aldamort at the tower in Ethel Rethor.
- obj: 
  - drop:Book of the Ancients: Lord Kragaru L38-38 normal @ Desolace 28.2,6.7
- chain: preQuestSingle=[5741]

## 93034 Valley of Bones  [ql 38 req 30] xp=285 
- start: Uthek the Wise(npc 5397) @ Desolace 36.2,79.2
- end: Nerlokh @ Shen Dralas 20.9,22.7
- obj: Improve your reputation with the Gelkis, and locate Nerlokh near the Valley of Bones far east of Gelkis Village.
- chain: preQuestSingle=[1373] nextQuestInChain=93035

## 5381 Hand of Iruxos  [ql 38 req 32] xp=2850 
- start: Taiga Wisemane(npc 11624) @ Desolace 25.8,68.2
- end: Taiga Wisemane @ Desolace 25.8,68.2
- obj: Retrieve the Demon Box from Thunder Axe Fortress, and return it, along with the Demon Pick to Taiga Wisemane in Shadowprey Village.
- obj: 
  - drop:Demon Box: Demon Spirit L37-37 normal @ Desolace 55.0,26.6
- chain: nextQuestInChain=5581

## 5581 Portals of the Legion  [ql 38 req 32] xp=3550 
- start: Taiga Wisemane(npc 11624) @ Desolace 25.8,68.2
- end: Taiga Wisemane @ Desolace 25.8,68.2
- obj: Banish 6 Portals at Mannoroc Coven and return to Taiga Wisemane at Shadowprey Village.
  - kill: Demon Portal Guardian L38-39 normal @ Desolace 52.0,77.0
- chain: preQuestSingle=[5381]

## 5943 Gizelton Caravan  [ql 38 req 32] xp=2850 
- start: Rigger Gizelton(npc 11626) @ Desolace 45.4,75.3
- end: Smeed Scrabblescrew @ Desolace 60.9,61.9
- obj: Escort the Gizelton Caravan through Mannoroc Coven. Talk with Smeed at Scrabblescrew's Camp for your reward.

## 93045 Test Your Theory  [ql 38 req 35] xp=710 
- start: Uthek the Wise(npc 5397) @ Desolace 36.2,79.2
- end: Nerlokh @ Shen Dralas 20.9,22.7
- obj: Maintain your reputation with the Gelkis, and dispel the necromantic curse present on the Accursed Skull. Once successful, report back to Nerlokh near the Valley of Bones.
- chain: preQuestSingle=[93044]

## 94895 Lost Shipping Crate  [ql 38 req 36] xp=285 
- start: Lost Shipping Crate(object 658115) @ Desolace 23.4,72.6
- end: Friz Frazzlespark @ Riverglades 77.1,52.9
- obj: Deliver the Lost Shipping Crate to Friz Frazzlespark at Powderfuse Port in the Riverglades.
- chain: exclusiveTo=[93443, 94841, 94930]

## 5501 Bone Collector  [ql 39 req 33] xp=2250 
- start: Bibbly F'utzbuckle(npc 11438) @ Desolace 62.3,39.0
- end: Bibbly F'utzbuckle @ Desolace 62.3,39.0
- obj: Bring 10 Kodo Bones from the Kodo Graveyard to Bibbly F'utzbuckle at Kormek's Hut.
  - loot:Kodo Bone: object Kodo Bones @ Desolace 51.6,59.9
  - loot:Kodo Bone: object Kodo Bones @ Desolace 51.3,59.1

## 6132 Get Me Out of Here!  [ql 39 req 34] xp=2250 
- start: Melizza Brimbuzzle(npc 12277) @ Desolace 34.0,53.5
- end: Hornizz Brimbuzzle @ Desolace 47.8,61.8
- obj: Escort Melizza Brimbuzzle, then speak with Hornizz Brimbuzzle at the Kodo Graveyard in Desolace.

## 6134 Ghost-o-plasm Round Up  [ql 39 req 34] xp=2250 
- start: Hornizz Brimbuzzle(npc 6019) @ Desolace 47.8,61.8
- end: Hornizz Brimbuzzle @ Desolace 47.8,61.8
- obj: Bring 8 Ghost-o-plasms and the Crate of Ghost Magnets to Hornizz Brimbuzzle in Desolace.
  - drop:Ghost-o-plasm: Magrami Spectre L38-39 normal @ Desolace 64.2,91.6

## 1488 The Corrupter  [ql 40 req 25] xp=3900 ELITE
- start: Takata Steelblade(npc 5641) @ Desolace 52.6,54.4
- end: Takata Steelblade @ Desolace 52.6,54.4
- obj: Slay Lord Azrethoc and Jugkar Grim'rod and return to Takata Steelblade in Desolace.
  - kill: Lord Azrethoc L40-40 elite @ Desolace 57.0,75.7
  - kill: Jugkar Grim'rod L40-40 normal @ Desolace 55.9,77.8
- chain: preQuestSingle=[1484]

## 79229 Highway Robbery  [ql 40 req 30] xp=1550 
- start: Extinguished Campfire(object 417353) @ Desolace 47.5,54.6
- end: Bibbly F'utzbuckle @ Desolace 62.3,39.0
- obj: Find someone in Desolace who knows about the pillaged campsite.
- chain: nextQuestInChain=79235

## 79235 On the Lam  [ql 40 req 30] xp=1550 
- start: Bibbly F'utzbuckle(npc 11438) @ Desolace 62.3,39.0
- end: Tokal @ Stranglethorn Vale 27.0,77.3
- obj: Find one of the Desolace marauders.
- chain: preQuestSingle=[79229] nextQuestInChain=79236

## 79236 Cherry for Your Thoughts?  [ql 40 req 30] xp=1550 
- start: Tokal(npc 215643) @ Stranglethorn Vale 27.0,77.3
- end: Tokal @ Stranglethorn Vale 27.0,77.3
- obj: Bring a Cherry Grog to Tokal, in Booty Bay, to hear the rest of her story.
- chain: preQuestSingle=[79235] nextQuestInChain=79242

## 79242 No Honor Among Thieves  [ql 40 req 30] xp=3900 
- start: Tokal(npc 215643) @ Stranglethorn Vale 27.0,77.3
- end: Illari's Loot Cache @ Arathi Highlands 94.2,69.3
- obj: Find Illari Duskfeather on the coast of Arathi Highlands, and get access to her cache of stolen loot.
- chain: preQuestSingle=[79236]

## 92743 A Conqueror's Crown  [ql 40 req 30] xp=3150 
- start: Warug(npc 5398) @ Desolace 75.0,68.2
- end: Warug @ Desolace 75.0,68.2
- obj: Maintain your reputation with the Magram, and return a Conqueror's Crown from the Badlands to Warug in Magram Village.
  - loot:Conqueror's Helm: object Conqueror's Helm @ Badlands 57.1,40.1
- chain: preQuestSingle=[1369] nextQuestInChain=92841

## 93225 Carved Centaur Totems  [ql 40 req 30] xp=2350 
- start: Gurda Wildmane(npc 5412) @ Desolace 56.3,59.7
- end: Gurda Wildmane @ Desolace 56.3,59.7
- obj: Acquire 5 Carved Centaur Totems by slaying centaur of any clan throughout Desolace, then return them to Gurda Wildmane at Ghost Walker Post.
  - drop:Carved Centaur Totem: Kolkar Centaur L30-31 normal @ Desolace 69.1,46.5
  - drop:Carved Centaur Totem: Kolkar Scout L30-31 normal @ Desolace 69.2,45.0
  - drop:Carved Centaur Totem: Kolkar Mauler L31-32 normal @ Desolace 72.1,44.9
  - drop:Carved Centaur Totem: Kolkar Windchaser L31-32 normal @ Desolace 72.0,44.8
  - drop:Carved Centaur Totem: Kolkar Battle Lord L32-33 normal @ Desolace 72.9,46.6
  - drop:Carved Centaur Totem: Kolkar Destroyer L32-33 normal @ Desolace 72.9,48.0
  - drop:Carved Centaur Totem: Magram Scout L32-33 normal @ Desolace 69.2,70.7
  - drop:Carved Centaur Totem: Magram Outrunner L32-33 normal @ Desolace 67.7,70.2
- chain: exclusiveTo=[93224]

## 93465 Notes on Draenethyst  [ql 40 req 30] xp=3150 
- start: Azore Aldamort(npc 11863) @ Desolace 38.9,27.2
- end: Azore Aldamort @ Desolace 38.9,27.2
- obj: Take Gimashi's notes on Draenethyst, and bring them back to Azore Aldamort.
  - drop:Gimashi's Findings: Gimashi L40-40 normal @ Desolace 80.1,76.6
- chain: preQuestSingle=[93464] nextQuestInChain=93678

## 93678 Abridged Notes on Draenethyst  [ql 40 req 30] xp=1550 
- start: Azore Aldamort(npc 11863) @ Desolace 38.9,27.2
- end: Magtoor @ Swamp Of Sorrows 26.0,31.4
- obj: Take Azore's transcribed notes back to Magtoor at the Harborage in Swamp of Sorrows.
- chain: preQuestSingle=[93465] nextQuestInChain=93679

## 92894 Bone Raising  [ql 40 req 35] xp=2350 
- start: Orgrul(npc 253136) @ Desolace 65.4,84.2
- end: Orgrul @ Desolace 65.4,84.2
- obj: Maintain your reputation with the Magram Clan, and use the Enhanced Necromancy Staff to fully raise undead that are struggling to emerge throughout the Valley of Bones. Return to Orgrul once the Magra
- chain: preQuestSingle=[92873]

## 92873 Proof of Concept  [ql 41 req 35] xp=2450 
- start: Orgrul(npc 253136) @ Desolace 65.4,84.2
- end: Orgrul @ Desolace 65.4,84.2
- obj: Maintain your reputation with the Magram Clan, then bring 426 Well Cursed Bones from a successful ritual back to Orgrul.
  - drop:Well Cursed Bone: Nascent Undead Ravager L40-41 normal @ Desolace 67.8,83.2
- chain: preQuestSingle=[92847] nextQuestInChain=92894

## 1380 Khan Hratha  [ql 42 req 30] xp=4300 ELITE
- start: Uthek the Wise(npc 5397) @ Desolace 36.2,79.2
- end: Uthek the Wise @ Desolace 36.2,79.2
- obj: Maintain your reputation with the Gelkis, and bring the Maraudine Key Fragment to Uthek the Wise in the Gelkis Village.
  - drop:Maraudine Key Fragment: Khan Hratha L42-42 elite @ Desolace 29.6,52.0
- chain: preQuestSingle=[1374]

## 1381 Khan Hratha  [ql 42 req 30] xp=4300 ELITE
- start: Warug(npc 5398) @ Desolace 75.0,68.2
- end: Warug @ Desolace 75.0,68.2
- obj: Maintain your Magram reputation, and bring the Maraudine Key Fragment to Warug in the Magram Village in Desolace.
  - drop:Maraudine Key Fragment: Khan Hratha L42-42 elite @ Desolace 29.6,52.0
- chain: preQuestSingle=[1375]

## 92844 Mountain of Bones  [ql 42 req 35] xp=3450 
- start: Orgrul(npc 253136) @ Desolace 65.4,84.2
- end: Orgrul @ Desolace 65.4,84.2
- obj: Maintain your reputation with the Magram, and bring 426 Gently Cursed Bones to Orgrul south of the Magram Village in Desolace.
  - drop:Gently Cursed Bone: Undead Ravager L37-38 normal @ Desolace 63.3,88.6
  - loot:Gently Cursed Bone: object Valley Bone @ Shen Dralas 32.3,24.0
  - loot:Gently Cursed Bone: object Valley Bone @ Shen Dralas 32.3,23.6
  - loot:Gently Cursed Bone: object Valley Bones @ Shen Dralas 32.3,23.9
  - loot:Gently Cursed Bone: object Valley Bones @ Shen Dralas 32.4,23.8
- chain: preQuestSingle=[92841]

## 92847 Corrupting Tears  [ql 42 req 35] xp=3450 
- start: Orgrul(npc 253136) @ Desolace 65.4,84.2
- end: Orgrul @ Desolace 65.4,84.2
- obj: Maintain your reputation with the Magram, and bring 3 Petrified Bark and 3 Imbued Tears back to Orgrul.
  - loot:Petrified Bark: object Petrified Tree @ Shen Dralas 48.0,31.7
- chain: preQuestGroup=[92844, 92846] nextQuestInChain=92873

## 92893 No Mercy for the Weak  [ql 42 req 35] xp=2550 
- start: Orgrul(npc 253136) @ Desolace 65.4,84.2
- end: Orgrul @ Desolace 65.4,84.2
- obj: Maintain your reputation with the Magram Clan, and slay 5 Gelkis Captives scattered around the Valley of Bones. Return to Orgrul after the task is complete.
  - kill: Gelkis Captive L39-42 normal @ Shen Dralas 51.4,27.9
- chain: preQuestSingle=[92873]

## 93128 Khan Jehn  [ql 42 req 35] xp=3450 
- start: Nerlokh(npc 253177) @ Shen Dralas 20.9,22.7
- end: Uthek the Wise @ Desolace 36.2,79.2
- obj: Maintain your reputation with the Gelkis, and slay Khan Jhen at Magram Village. Once you have succeeded, report to Uthek the Wise in Gelkis Village in Desolace.
  - kill: Khan Jehn L37-42 normal @ Desolace 66.0,80.4
- chain: preQuestSingle=[93122]

## 93196 Khan Jehn  [ql 42 req 35] xp=3450 
- start: Orgrul(npc 253136) @ Desolace 65.4,84.2
- end: Khan Jehn @ Desolace 73.8,73.9
- obj: Maintain your reputation with the Magram and perform a necromancy ritual to resurrect Khan Jehn. The ritual site can be found in a tent at the central lake of Magram Village.
  - kill: Khan Jehn L42-42 normal @ Desolace 73.8,73.9
- chain: preQuestSingle=[93188]

## 96222 Khan Hratha  [ql 42 req 35] xp=4300 ELITE
- start: Umarak(npc 253066) @ Desolace 43.5,78.9
- end: Umarak @ Desolace 43.5,78.9
- obj: Bring the Maraudine Key Fragment to Umarak in the Desolace.
  - drop:Maraudine Key Fragment: Khan Hratha L42-42 elite @ Desolace 29.6,52.0

## 93066 Bristleback Retreat  [ql 43 req 35] xp=3600 
- start: Orgrul(npc 253136) @ Desolace 65.4,84.2
- end: Hagiak @ Shen Dralas 59.3,53.9
- obj: Maintain your reputation with the Magram, and slay quilboar at Bristleback Retreat. Then report to Hagiak at the Magram Front on the other side of Valley of Bones in Desolace.
  - kill: Bristleback Nomad L42-43 normal @ Shen Dralas 67.3,27.0
  - kill: Bristleback Thornweaver L42-43 normal @ Shen Dralas 69.3,31.4
  - kill: Bristleback Skullcrusher L42-43 normal @ Shen Dralas 64.3,27.8
- chain: preQuestGroup=[92893, 92894] nextQuestInChain=93072

## 94872 Buying Friendship: Magram  [ql 45 req 30] xp=390 
- start: Gurda Wildmane(npc 5412) @ Desolace 56.3,59.7
- end: Gorhak @ Desolace 66.2,79.4
- obj: Bring the Totem Tote to the Magram Quartermaster at Magram Village in the Desolace to significantly increase your reputation with that clan. You must be of at least Neutral standing with the Magram Cl
- chain: preQuestSingle=[93224, 93225] exclusiveTo=[93226, 93227, 94873]

## 94873 Buying Friendship: Gelkis  [ql 45 req 30] xp=390 
- start: Gurda Wildmane(npc 5412) @ Desolace 56.3,59.7
- end: Molkar @ Desolace 35.7,92.2
- obj: Bring the Totem Tote to the Gelkis Quartermaster at Gelkis Village in the Desolace to significantly increase your reputation with that clan.  You must be of at least Neutral standing with the Gelkis C
- chain: preQuestSingle=[93224, 93225] exclusiveTo=[93226, 93227, 94872]

## 7028 Twisted Evils  [ql 47 req 41] xp=5250 DUNGEON ELITE
- start: Willow(npc 13656) @ Desolace 62.2,39.6
- end: Willow @ Desolace 62.2,39.6
- obj: Collect 15 Theradric Crystal Carvings for Willow in Desolace.
  - drop:Theradric Crystal Carving: Cursed Centaur L43-43 rare @ Desolace 30.4,60.2
  - drop:Theradric Crystal Carving: Putridus Satyr L43-44 elite @ ?
  - drop:Theradric Crystal Carving: Putridus Trickster L43-45 elite @ ?
  - drop:Theradric Crystal Carving: Putridus Shadowstalker L42-43 elite @ ?
  - drop:Theradric Crystal Carving: Celebrian Dryad L45-46 elite @ ?
  - drop:Theradric Crystal Carving: Sister of Celebrian L45-47 elite @ ?
  - drop:Theradric Crystal Carving: Princess Theradras L51-51 elite @ ?
  - drop:Theradric Crystal Carving: Landslide L50-50 elite @ ?

## 7029 Vyletongue Corruption  [ql 47 req 41] xp=5250 DUNGEON
- start: Vark Battlescar(npc 11823) @ Desolace 23.2,70.3
- end: Vark Battlescar @ Desolace 23.2,70.3
- obj: Fill the Coated Cerulean Vial at the orange crystal pool in Maraudon.
- obj: 
  - kill: Noxxious Scion L45-46 normal @ ?
  - loot:Filled Cerulean Vial: object Maraudon Orange Crystal Pool @ Desolace 33.2,65.7
- chain: exclusiveTo=[7041]

## 7067 The Pariah's Instructions  [ql 48 req 39] xp=5450 DUNGEON
- start: Centaur Pariah(npc 13717) @ Desolace 50.4,86.7
- end: Centaur Pariah @ Desolace 50.4,86.7
- obj: Read the Pariah's Instructions. Afterwards, obtain the Amulet of Union from Maraudon and return it to the Centaur Pariah in southern Desolace.

## 7044 Legends of Maraudon  [ql 49 req 41] xp=3400 DUNGEON ELITE
- start: Cavindra(npc 13697) @ Desolace 31.9,63.8
- end: Celebras the Redeemed @ ?
- obj: Recover the two parts of the Scepter of Celebras: the Celebrian Rod and the Celebrian Diamond.
- obj: 
  - drop:Celebrian Diamond: Lord Vyletongue L47-47 elite @ ?
  - drop:Celebrian Rod: Noxxion L48-48 elite @ ?
  - drop:Celebrian Rod: Noxxion's Spawn L46-46 normal @ ?
- chain: nextQuestInChain=7046

## 7064 Corruption of Earth and Seed  [ql 51 req 45] xp=6100 DUNGEON ELITE
- start: Selendra(npc 13699) @ Desolace 26.9,77.7
- end: Selendra @ Desolace 26.9,77.7
- obj: Slay Princess Theradras and return to Selendra near Shadowprey Village in Desolace.
  - kill: Princess Theradras L51-51 elite @ ?
- chain: exclusiveTo=[7065]

## 92811 Economic Warfare  [ql 60 req 1] xp=None REPEAT
- start: Gorhak(npc 253139) @ Desolace 66.2,79.4
- end: Gorhak @ Desolace 66.2,79.4
  - drop:Carved Centaur Totem: Kolkar Centaur L30-31 normal @ Desolace 69.1,46.5
  - drop:Carved Centaur Totem: Kolkar Scout L30-31 normal @ Desolace 69.2,45.0
  - drop:Carved Centaur Totem: Kolkar Mauler L31-32 normal @ Desolace 72.1,44.9
  - drop:Carved Centaur Totem: Kolkar Windchaser L31-32 normal @ Desolace 72.0,44.8
  - drop:Carved Centaur Totem: Kolkar Battle Lord L32-33 normal @ Desolace 72.9,46.6
  - drop:Carved Centaur Totem: Kolkar Destroyer L32-33 normal @ Desolace 72.9,48.0
  - drop:Carved Centaur Totem: Magram Scout L32-33 normal @ Desolace 69.2,70.7
  - drop:Carved Centaur Totem: Magram Outrunner L32-33 normal @ Desolace 67.7,70.2
- chain: preQuestSingle=[93226, 94872]

## 92812 Economic Warfare  [ql 60 req 1] xp=None REPEAT
- start: Molkar(npc 253140) @ Desolace 35.7,92.2
- end: Molkar @ Desolace 35.7,92.2
  - drop:Carved Centaur Totem: Kolkar Centaur L30-31 normal @ Desolace 69.1,46.5
  - drop:Carved Centaur Totem: Kolkar Scout L30-31 normal @ Desolace 69.2,45.0
  - drop:Carved Centaur Totem: Kolkar Mauler L31-32 normal @ Desolace 72.1,44.9
  - drop:Carved Centaur Totem: Kolkar Windchaser L31-32 normal @ Desolace 72.0,44.8
  - drop:Carved Centaur Totem: Kolkar Battle Lord L32-33 normal @ Desolace 72.9,46.6
  - drop:Carved Centaur Totem: Kolkar Destroyer L32-33 normal @ Desolace 72.9,48.0
  - drop:Carved Centaur Totem: Magram Scout L32-33 normal @ Desolace 69.2,70.7
  - drop:Carved Centaur Totem: Magram Outrunner L32-33 normal @ Desolace 67.7,70.2
- chain: preQuestSingle=[93227, 94873]

## 6568 The Testament of Rexxar  [ql 60 req 55] xp=4950 
- start: Rexxar(npc 10182) @ Desolace 54.0,2.0
- end: Myranda the Hag @ Western Plaguelands 50.8,77.8
- obj: Deliver Rexxar's Letter to Myranda the Hag in the Western Plaguelands.
- chain: preQuestSingle=[6567] nextQuestInChain=6569

## 6602 Blood of the Black Dragon Champion  [ql 60 req 55] xp=9950 DUNGEON ELITE
- start: Rexxar(npc 10182) @ Desolace 54.0,2.0
- end: Rexxar @ Desolace 54.0,2.0
- obj: Travel to Blackrock Spire and slay General Drakkisath. Gather his blood and return it to Rexxar.
  - drop:Blood of the Black Dragon Champion: General Drakkisath L62-62 boss @ ?
- chain: preQuestSingle=[6601]
