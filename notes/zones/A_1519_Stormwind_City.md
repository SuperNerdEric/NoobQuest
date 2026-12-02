# A quests: Stormwind City (1519) — 310 quests

## 1716 Devourer of Souls  [ql -1 req 20] xp=780 CLASS:256
- start: Gakin the Darkbinder(npc 6122) @ Stormwind City 39.2,85.2
- end: Takar the Seer @ The Barrens 49.3,57.1
- obj: Speak with Takar the Seer in the Barrens.
- chain: nextQuestInChain=1738

## 579 Stormwind Library  [ql 1 req 1] xp=None REPEAT
- start: Donyal Tovald(npc 2504) @ Stormwind City 75.0,30.1
- end: Donyal Tovald @ Stormwind City 75.0,30.1

## 332 Wine Shop Advert  [ql 2 req 1] xp=130 
- start: Renato Gallina(npc 1432) @ Stormwind City 63.8,73.6
- end: Suzetta Gallina @ Stormwind City 60.3,76.8
- obj: Go to the Gallina Winery, and bring Suzetta Gallina the Wine Ticket for a free bottle of wine.

## 333 Harlan Needs a Resupply  [ql 2 req 1] xp=85 
- start: Harlan Bagley(npc 1427) @ Stormwind City 62.3,68.0
- end: Rema Schneider @ Stormwind City 58.1,67.5
- obj: Go to the Canal Tailor Shop and bring Rema Schneider the Cloth Request from Harlan Bagley.

## 334 Package for Thurman  [ql 2 req 1] xp=130 
- start: Rema Schneider(npc 1428) @ Stormwind City 58.1,67.5
- end: Thurman Schneider @ Stormwind City 52.6,83.4
- obj: Go to the Larson Clothiers in the Stormwind Mage Quarter, and give Thurman Schneider his Sewing Kit.

## 9260 Investigate the Scourge of Stormwind  [ql 6 req 1] xp=405 
- start: Lieutenant Orrin(npc 16478) @ Stormwind City 69.0,82.9
- end: Lieutenant Orrin @ Stormwind City 69.0,82.9
- obj: Collect three Dim Necrotic Stones from the Scourge outside Stormwind and investigate the glowing runic circles near their encampment.
  - drop:Dim Necrotic Stone: Skeletal Soldier L6-7 normal @ Elwynn Forest 34.3,52.7
  - drop:Dim Necrotic Stone: Spectral Apparition L6-7 normal @ Elwynn Forest 34.0,52.7
  - drop:Dim Necrotic Stone: Spectral Spirit L9-10 normal @ Mulgore 39.3,43.8
  - drop:Dim Necrotic Stone: Skeletal Trooper L9-10 normal @ Durotar 44.9,16.8

## 1638 A Warrior's Training  [ql 10 req 10] xp=85 CLASS:1
- start: Lyria Du Lac(npc 913) @ Elwynn Forest 41.1,65.8; Ilsa Corbin(npc 5480) @ Stormwind City 80.4,59.8
- end: Harry Burlguard @ Stormwind City 77.1,53.3
- obj: Speak with Harry Burlguard.
- chain: exclusiveTo=[1678, 1683, 1639]

## 1639 Bartleby the Drunk  [ql 10 req 10] xp=85 CLASS:1
- start: Harry Burlguard(npc 6089) @ Stormwind City 77.1,53.3
- end: Bartleby @ Stormwind City 76.8,52.5
- obj: Speak with Bartleby.
- chain: nextQuestInChain=1640 exclusiveTo=[1678, 1683]

## 1640 Beat Bartleby  [ql 10 req 10] xp=210 CLASS:1
- start: Bartleby(npc 6090) @ Stormwind City 76.8,52.5
- end: Bartleby @ Stormwind City 76.8,52.5
- obj: Beat Bartleby, then talk to him.
  - kill: Bartleby L10-10 normal @ Stormwind City 76.8,52.5
- chain: preQuestSingle=[1639, 1678, 1683] nextQuestInChain=1665

## 1665 Bartleby's Mug  [ql 10 req 10] xp=420 CLASS:1
- start: Bartleby(npc 6090) @ Stormwind City 76.8,52.5
- end: Harry Burlguard @ Stormwind City 77.1,53.3
- obj: Bring Bartleby's Mug to Burlguard
- chain: preQuestSingle=[1640] nextQuestInChain=1666

## 1666 Marshal Haggard  [ql 10 req 10] xp=420 CLASS:1
- start: Harry Burlguard(npc 6089) @ Stormwind City 77.1,53.3
- end: Marshal Haggard @ Elwynn Forest 84.6,69.4
- obj: Speak with Marshal Haggard.
- chain: preQuestSingle=[1665] nextQuestInChain=1667

## 1688 Surena Caledon  [ql 10 req 10] xp=630 CLASS:256
- start: Gakin the Darkbinder(npc 6122) @ Stormwind City 39.2,85.2
- end: Gakin the Darkbinder @ Stormwind City 39.2,85.2
- obj: Retrieve Surena's Choker for Gakin the Darkbinder in Stormwind.
  - drop:Surena's Choker: Surena Caledon L9-9 normal @ Elwynn Forest 71.0,80.8
- chain: nextQuestInChain=1689 breadcrumbs=[1685]

## 1689 The Binding  [ql 10 req 10] xp=630 CLASS:256
- start: Gakin the Darkbinder(npc 6122) @ Stormwind City 39.2,85.2
- end: Gakin the Darkbinder @ Stormwind City 39.2,85.2
- obj: Using the Bloodstone Choker, summon and subdue a voidwalker, then return the Bloodstone Choker to Gakin the Darkbinder in Stormwind.
  - kill: Summoned Voidwalker L10-10 normal @ ?
- chain: preQuestSingle=[1688]

## 1861 Mirror Lake  [ql 10 req 10] xp=840 CLASS:128 RACE:4294967361
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8
- end: Jennea Cannon @ Stormwind City 49.6,85.8
- obj: Bring a Mirror Lake sample to Jennea Cannon in Stormwind.
  - loot:Mirror Lake Water Sample: object Mirror Lake Waterwall @ Elwynn Forest 28.6,61.4
- chain: exclusiveTo=[1880] breadcrumbs=[1860]

## 2206 Snatch and Grab  [ql 10 req 10] xp=840 CLASS:8
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Master Mathias Shaw @ Stormwind City 78.3,70.7
- obj: Find the Defias Dockmaster and recover the Shipping Schedule for Master Mathias Shaw.
- obj: 
  - drop:Defias Shipping Schedule: Defias Dockmaster L10-10 normal @ Elwynn Forest 48.1,87.0
- chain: preQuestSingle=[2205]

## 5631 Returning Home  [ql 10 req 10] xp=210 CLASS:16 RACE:8
- start: High Priestess Laurena(npc 376) @ Stormwind City 49.5,44.6
- end: Priestess Alathea @ Darnassus 39.5,81.2
- obj: Speak to Priestess Alathea in Darnassus.
- chain: exclusiveTo=[5627, 5628, 5629, 5630, 5632, 5633]

## 5632 Returning Home  [ql 10 req 10] xp=210 CLASS:16 RACE:8
- start: Nara Meideros(npc 11397) @ Stormwind City 35.7,63.2
- end: Priestess Alathea @ Darnassus 39.5,81.2
- obj: Speak to Priestess Alathea in Darnassus.
- chain: exclusiveTo=[5627, 5628, 5629, 5630, 5631, 5633]

## 5634 Desperate Prayer  [ql 10 req 10] xp=None CLASS:16 RACE:4
- start: High Priestess Laurena(npc 376) @ Stormwind City 49.5,44.6
- end: High Priestess Laurena @ Stormwind City 49.5,44.6
- chain: exclusiveTo=[5635, 5636, 5637, 5638, 5639, 5640]

## 5638 Desperate Prayer  [ql 10 req 10] xp=210 CLASS:16 RACE:4
- start: Nara Meideros(npc 11397) @ Stormwind City 35.7,63.2
- end: High Priestess Laurena @ Stormwind City 49.5,44.6
- obj: Speak to High Priestess Laurena in Stormwind.
- chain: exclusiveTo=[5634, 5635, 5636, 5637, 5639, 5640]

## 5924 Heeding the Call  [ql 10 req 10] xp=85 CLASS:1024 RACE:8
- start: Theridran(npc 5505) @ Stormwind City 36.1,64.4
- end: Mathrengyl Bearwalker @ Darnassus 35.4,8.4
- obj: Speak with Mathrengyl Bearwalker in the Cenarion Enclave, Darnassus.
- chain: nextQuestInChain=5921 exclusiveTo=[5923, 5925] breadcrumbForQuestId=5921

## 6073 The Hunter's Path  [ql 10 req 10] xp=85 CLASS:4 RACE:8
- start: Einris Brightspear(npc 5515) @ Stormwind City 67.3,36.2
- end: Dazalar @ Teldrassil 56.7,59.5
- obj: Speak with Dazalar in Dolanaar.
- chain: nextQuestInChain=6063 exclusiveTo=[6071, 6072, 6721, 6722] breadcrumbForQuestId=6063

## 6076 The Hunter's Path  [ql 10 req 10] xp=85 CLASS:4 RACE:4
- start: Einris Brightspear(npc 5515) @ Stormwind City 67.3,36.2
- end: Grif Wildheart @ Dun Morogh 45.8,53.0
- obj: Speak with Grif Wildheart in Kharanos.
- chain: nextQuestInChain=6064 exclusiveTo=[6074, 6075] breadcrumbForQuestId=6064

## 6261 Dungar Longdrink  [ql 10 req 10] xp=210 RACE:1
- start: Osric Strang(npc 1323) @ Stormwind City 77.2,61.0
- end: Dungar Longdrink @ Stormwind City 71.3,72.2
- obj: Bring Osric's Crate to Dungar Longdrink the gryphon master.
- chain: preQuestSingle=[6281] nextQuestInChain=6285

## 6285 Return to Lewis  [ql 10 req 10] xp=1050 RACE:1
- start: Dungar Longdrink(npc 352) @ Stormwind City 71.3,72.2
- end: Quartermaster Lewis @ Westfall 57.0,47.2
- obj: Buy a gryphon ride to Sentinel Hill from the gryphon master Dungar Longdrink, then take Osric's Crate to Lewis at Sentinel Hill.
- chain: preQuestSingle=[6261]

## 94773 Divine Grace  [ql 10 req 10] xp=None CLASS:16 RACE:1
- start: High Priestess Laurena(npc 376) @ Stormwind City 49.5,44.6
- end: High Priestess Laurena @ Stormwind City 49.5,44.6
- chain: exclusiveTo=[94774, 94775, 94776, 94777, 94778, 94779]

## 94777 Divine Grace  [ql 10 req 10] xp=210 CLASS:16 RACE:1
- start: Nara Meideros(npc 11397) @ Stormwind City 35.7,63.2
- end: High Priestess Laurena @ Stormwind City 49.5,44.6
- obj: Speak to High Priestess Laurena in Stormwind.
- chain: exclusiveTo=[94773, 94774, 94775, 94776, 94778, 94779]

## 94821 Confounding Flash  [ql 10 req 10] xp=210 CLASS:16 RACE:64
- start: High Priestess Laurena(npc 376) @ Stormwind City 49.5,44.6
- end: High Priestess Mims @ Dun Morogh 55.0,22.4
- obj: Speak to High Priestess Mims in Ironforge.
- chain: exclusiveTo=[94817, 94822, 94823, 94824, 94825, 94826]

## 94914 Moonglade  [ql 10 req 10] xp=210 CLASS:1024 RACE:4294967296
- start: Sheldras Moontree(npc 5504) @ Stormwind City 35.8,67.4
- end: Dendrite Starblaze @ Moonglade 56.2,30.6
- obj: Use the spell "Teleport: Moonglade" to travel to Moonglade. When you arrive, speak with Dendrite Starblaze in the village of Nighthaven.

## 95065 Fishin' Time  [ql 12 req 7] xp=680 
- start: Gilbert Gray(npc 267118) @ Stormwind City 26.1,47.1
- end: Gilbert Gray @ Stormwind City 26.1,47.1
- obj: Bring 1 Shiny Bauble and 3 Nightcrawlers to Gilbert Gray at the harbor in Stormwind.
  - loot:Shiny Bauble: object Fishing Hut @ Deadwind Pass 46.2,53.2
  - loot:Nightcrawlers: object Fishing Hut @ Deadwind Pass 46.2,53.2

## 1641 The Tome of Divinity  [ql 12 req 12] xp=None CLASS:2 REPEAT RACE:1
- start: Duthorian Rall(npc 6171) @ Stormwind City 50.5,47.5
- end: Duthorian Rall @ Stormwind City 50.5,47.5
- chain: nextQuestInChain=1642

## 1643 The Tome of Divinity  [ql 12 req 12] xp=455 CLASS:2 RACE:1
- start: Duthorian Rall(npc 6171) @ Stormwind City 50.5,47.5
- end: Stephanie Turner @ Stormwind City 63.8,72.2
- obj: Search the Trade District of Stormwind for Stephanie Turner.
- chain: preQuestSingle=[1642] nextQuestInChain=1644

## 1790 The Symbol of Life  [ql 12 req 12] xp=None CLASS:2 REPEAT RACE:1
- start: Duthorian Rall(npc 6171) @ Stormwind City 50.5,47.5
- end: Duthorian Rall @ Stormwind City 50.5,47.5
- chain: preQuestSingle=[1781] exclusiveTo=[1787]

## 3000 Tome of Divinity  [ql 12 req 12] xp=225 CLASS:2 RACE:4
- start: Lord Grayson Shadowbreaker(npc 928) @ Stormwind City 48.4,50.2
- end: Tiza Battleforge @ Ironforge 27.6,12.2
- obj: Speak to Tiza Battleforge in Ironforge.
- chain: nextQuestInChain=1646 exclusiveTo=[2997, 2999] breadcrumbForQuestId=1646

## 93963 Exploring the Alliance  [ql 13 req 7] xp=1150 RACE:4294967296 ELITE
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Speak with Randal Emerson in Stormwind Keep to receive further instructions. Use the instructions received to locate and speak with King Magni Bronzebeard, High Tinker Mekkatorque, and Tyrande Whisper
  - kill: Randal Emerson L40-40 normal @ Stormwind City 79.0,45.0
  - kill: High Tinker Mekkatorque L63-63 boss @ Ironforge 68.8,49.0
  - kill: King Magni Bronzebeard L63-63 boss @ Ironforge 39.1,56.2
  - kill: Tyrande Whisperwind L63-63 boss @ Darnassus 39.1,81.6
- chain: preQuestSingle=[94947]

## 94947 Welcome to Azeroth  [ql 13 req 7] xp=680 RACE:4294967296
- start: Denaaris Stargale(npc 259084) @ Alterac Mountains 12.3,56.3
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Take the Skyborne Portal to Stormwind and report to Bolvar Fordragon in Stormwind Keep.
- chain: nextQuestInChain=93963

## 98021 Journey to Sentinel Hill  [ql 13 req 7] xp=455 RACE:4294967296
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Report To Gryan Stoutmantle at Sentinel Hill in Westfall.
- chain: preQuestSingle=[94947]

## 1644 The Tome of Divinity  [ql 13 req 12] xp=910 CLASS:2 RACE:1
- start: Stephanie Turner(npc 6174) @ Stormwind City 63.8,72.2
- end: Stephanie Turner @ Stormwind City 63.8,72.2
- obj: Bring 10 Linen Cloth to Stephanie Turner in Stormwind.
  - loot:Linen Cloth: object Hidden Strongbox @ Alterac Mountains 18.5,66.5
  - loot:Linen Cloth: object 2844 @ ?
  - loot:Linen Cloth: object 2845 @ ?
  - loot:Linen Cloth: object 2847 @ ?
  - loot:Linen Cloth: object Battered Chest @ Elwynn Forest 56.2,69.2
  - loot:Linen Cloth: object Battered Chest @ Westfall 42.9,42.9
- chain: preQuestSingle=[1643] nextQuestInChain=1780

## 1780 The Tome of Divinity  [ql 13 req 12] xp=230 CLASS:2 RACE:1
- start: Stephanie Turner(npc 6174) @ Stormwind City 63.8,72.2
- end: Duthorian Rall @ Stormwind City 50.5,47.5
- obj: Speak to Duthorian Rall in Stormwind.
- chain: preQuestSingle=[1644] nextQuestInChain=1781

## 1781 The Tome of Divinity  [ql 13 req 12] xp=None CLASS:2 RACE:1
- start: Duthorian Rall(npc 6171) @ Stormwind City 50.5,47.5
- end: Gazin Tenorm @ Stormwind City 49.5,45.0
- obj: Take the Symbol of Life to Gazin Tenorm in Stormwind.
- chain: preQuestSingle=[1780] nextQuestInChain=1786

## 1786 The Tome of Divinity  [ql 13 req 12] xp=680 CLASS:2 RACE:1
- start: Gazin Tenorm(npc 6173) @ Stormwind City 49.5,45.0
- end: Henze Faulk @ Elwynn Forest 72.6,51.4
- obj: Take the Symbol of Life and resurrect Henze Faulk in Elwynn.
  - kill: Henze Faulk L10-10 normal @ Elwynn Forest 72.6,51.4
- chain: preQuestSingle=[1781] nextQuestInChain=1787

## 1788 The Tome of Divinity  [ql 13 req 12] xp=1150 CLASS:2 RACE:1
- start: Gazin Tenorm(npc 6173) @ Stormwind City 49.5,45.0
- end: Duthorian Rall @ Stormwind City 50.5,47.5
- obj: Speak to Duthorian Rall in Stormwind.
- chain: preQuestSingle=[1787]

## 121 Messenger to Stormwind  [ql 14 req 14] xp=245 
- start: General Marcus Jonathan(npc 466) @ Stormwind City 69.2,82.7
- end: Magistrate Solomon @ Redridge Mountains 24.9,44.5
- obj: Take General Marcus Jonathan's letter of response to Magistrate Solomon in Lakeshire.
- chain: preQuestSingle=[120] nextQuestInChain=143

## 353 Stormpike's Delivery  [ql 15 req 9] xp=1050 
- start: Grimand Elmore(npc 1416) @ Stormwind City 59.7,33.8
- end: Mountaineer Stormpike @ Loch Modan 24.8,18.4
- obj: Deliver the Package for Stormpike to Mountaineer Stormpike in Loch Modan.
- chain: breadcrumbs=[1097]

## 1097 Elmore's Task  [ql 15 req 9] xp=105 
- start: Verner Osgood(npc 415) @ Redridge Mountains 25.9,47.3; Smith Argus(npc 514) @ Elwynn Forest 41.7,65.5
- end: Grimand Elmore @ Stormwind City 59.7,33.8
- obj: Speak with Grimand Elmore.
- chain: nextQuestInChain=353 breadcrumbForQuestId=353

## 97220 Philmor's Favor  [ql 15 req 9] xp=540 
- start: Manifest Clerk Philmor(npc 268511) @ Stormwind City 30.5,28.8
- end: Elaine Trias @ Stormwind City 66.6,73.4
- obj: Bring the Gatehouse Shipment to the stockroom entrance located in Trias' Cheese shop in the Trade District.
- chain: nextQuestInChain=97222

## 97222 Gatehouse Goods  [ql 15 req 9] xp=270 
- start: Elaine Trias(npc 483) @ Stormwind City 66.6,73.4
- end: Elaine Trias @ Stormwind City 66.6,73.4
- obj: Carry the Gatehouse Shipment up the stairs in Trias' shop and leave it outside the door.
- chain: preQuestSingle=[97220]

## 399 Humble Beginnings  [ql 15 req 10] xp=1050 
- start: Baros Alexston(npc 1646) @ Stormwind City 57.7,47.9
- end: Baros Alexston @ Stormwind City 57.7,47.9
- obj: Go to Baros Alexston's house in Westfall and search for his compass, then return it to him in Cathedral Square of Stormwind.
  - loot:A Simple Compass: object Alexston's Chest @ Westfall 36.2,54.5

## 1921 Gathering Materials  [ql 15 req 15] xp=800 CLASS:128 RACE:4294967361
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8
- end: Wynne Larson @ Stormwind City 51.8,83.5
- obj: Bring 10 Linen Cloth and the 6 Charged Rift Gems to Wynne Larson in Stormwind.
  - loot:Linen Cloth: object Hidden Strongbox @ Alterac Mountains 18.5,66.5
  - loot:Linen Cloth: object 2844 @ ?
  - loot:Linen Cloth: object 2845 @ ?
  - loot:Linen Cloth: object 2847 @ ?
  - loot:Linen Cloth: object Battered Chest @ Elwynn Forest 56.2,69.2
  - loot:Linen Cloth: object Battered Chest @ Westfall 42.9,42.9
  - loot:Charged Rift Gem: object Miners' League Crates @ Loch Modan 35.5,24.3
- chain: preQuestSingle=[1920] nextQuestInChain=1941

## 1941 Manaweave Robe  [ql 15 req 15] xp=1050 CLASS:128 RACE:65
- start: Wynne Larson(npc 1309) @ Stormwind City 51.8,83.5
- end: Wynne Larson @ Stormwind City 51.8,83.5
- chain: preQuestSingle=[1921]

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

## 1920 Investigate the Blue Recluse  [ql 16 req 15] xp=1150 CLASS:128 RACE:4294967361
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8
- end: Jennea Cannon @ Stormwind City 49.6,85.8
- obj: Obtain a Cantation of Manifestation and a Chest of Containment coffers from behind Jennea Cannon. Bring 3 Filled Containment Coffers to Jennea at the Wizard's Sanctum.
  - loot:Filled Containment Coffer: object 103574 @ ?
  - loot:Chest of Containment Coffers: object Chest of Containment Coffers @ Undercity 85.6,9.9
  - loot:Cantation of Manifestation: object Cantation of Manifestation @ Undercity 85.7,10.1
- chain: nextQuestInChain=1921 breadcrumbs=[1919]

## 2281 Redridge Rendezvous  [ql 16 req 16] xp=115 CLASS:8
- start: Renzik "The Shiv"(npc 6946) @ Stormwind City 78.3,71.1
- end: Lucius @ Redridge Mountains 23.0,52.0
- obj: Venture forth to Lakeshire in the Redridge Mountains and speak with Lucius.
- obj: 
- chain: nextQuestInChain=2282

## 97894 Business in Auberdine  [ql 17 req 13] xp=630 
- start: Borgus Steelhand(npc 7232) @ Stormwind City 59.4,34.3
- end: Gorbold Steelhand @ Darkshore 38.1,41.2
- obj: Check on Gorbold Steelhand in Auberdine in Darkshore.
- obj: 
- chain: nextQuestInChain=982 breadcrumbForQuestId=982

## 97914 Expanding Horizons  [ql 17 req 13] xp=630 
- start: Thundris Windweaver(npc 3649) @ Darkshore 37.4,40.1
- end: Baros Alexston @ Stormwind City 57.7,47.9
- obj: Bring Thundris' Letter to Baros Alexston in Stormwind.
- obj: 
- chain: nextQuestInChain=97926

## 97926 Making Do  [ql 17 req 13] xp=630 
- start: Baros Alexston(npc 1646) @ Stormwind City 57.7,47.9
- end: Thundris Windweaver @ Darkshore 37.4,40.1
- obj: Bring Alexston's Reply to Thundris Windweaver in Auberdine in Darkshore.
- chain: preQuestSingle=[97914]

## 97234 Reading Room  [ql 18 req 13] xp=680 
- start: Roy Lewells(npc 268568) @ Stormwind City 38.8,62.4
- end: Donyal Tovald @ Stormwind City 75.0,30.1
- obj: Bring the wrapped reading material to the Stormwind library.
- chain: nextQuestInChain=97237

## 97237 Shelf Picked  [ql 18 req 13] xp=680 
- start: Donyal Tovald(npc 2504) @ Stormwind City 75.0,30.1
- end: Roy Lewells @ Stormwind City 38.8,62.4
- obj: Find each of the reading materials located somewhere in the library and then return to Roy Lewells in Stormwind's Park.
  - loot:Field Accounts of Horde Razings: object Field Accounts of Horde Razings @ Stormwind City 76.0,31.0
  - loot:Trollbane Conquests: object Trollbane Conquests @ Stormwind City 75.6,30.5
  - loot:The Forsaken Ally: object The Forsaken Ally @ Stormwind City 76.5,30.4
  - loot:Cycles of Morality: object Cycles of Morality @ Stormwind City 76.2,29.2
- chain: preQuestSingle=[97234]

## 141 The Defias Brotherhood  [ql 18 req 14] xp=340 
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Take Shaw's report to Gryan Stoutmantle in Westfall.
- chain: preQuestSingle=[135] nextQuestInChain=142

## 168 Collecting Memories  [ql 18 req 14] xp=1350 DUNGEON ELITE
- start: Wilder Thistlenettle(npc 656) @ Stormwind City 70.3,40.8
- end: Wilder Thistlenettle @ Stormwind City 70.3,40.8
- obj: Retrieve 4 Miners' Union Cards and return them to Wilder Thistlenettle in Stormwind.
  - drop:Miners' Union Card: Skeletal Miner L17-18 elite @ Westfall 41.2,81.9
  - drop:Miners' Union Card: Undead Excavator L17-18 elite @ Westfall 41.3,82.1
  - drop:Miners' Union Card: Undead Dynamiter L17-18 elite @ Westfall 41.6,82.4

## 78124 Nar'thalas Almanac  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Scrolls(object 409496) @ Darkshore 59.6,22.2
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Nar'thalas Almanac, Vol. 74: object Scrolls @ Darkshore 59.6,22.2

## 78127 The Dalaran Digest  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Dalaran Digest(object 409501) @ Silverpine Forest 63.5,63.2
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:The Dalaran Digest, Vol. 23: object Dalaran Digest @ Silverpine Forest 63.5,63.2

## 78142 Bewitchments and Glamours  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Spellbook(object 409562) @ Westfall 45.4,70.4
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Bewitchments and Glamours: object Spellbook @ Westfall 45.4,70.4

## 78143 Secrets of the Dreamers  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Scrolls(object 409692) @ The Barrens 49.3,33.0
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Secrets of the Dreamers: object Scrolls @ The Barrens 49.3,33.0

## 78145 Arcanic Systems Manual  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Manual(object 409700) @ The Barrens 56.3,8.8
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Arcanic Systems Manual: object Manual @ The Barrens 56.3,8.8

## 78146 Goaz Scrolls  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Scrolls(object 409717) @ Wetlands 33.6,47.9
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Goaz Scrolls: object Scrolls @ Wetlands 33.6,47.9

## 78147 Crimes Against Anatomy  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Spellbook(object 409735) @ Duskwood 16.7,28.4
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Crimes Against Anatomy: object Spellbook @ Duskwood 16.7,28.4

## 78148 Runes of the Sorcerer-Kings  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Scrolls(object 409731) @ Loch Modan 77.4,14.0
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Runes of the Sorcerer-Kings: object Scrolls @ Loch Modan 77.4,14.0

## 78149 Fury of the Land  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Scrolls(object 409711) @ Stonetalon Mountains 74.4,85.7
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Fury of the Land: object Scrolls @ Stonetalon Mountains 74.4,85.7

## 78150 Friend of the Library  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5

## 79091 Archmage Antonidas: The Unabridged Autobiography  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Library Book(object 386691) @ Ironforge 76.0,10.4
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Archmage Antonidas: The Unabridged Autobiography: object Library Book @ Ironforge 76.0,10.4

## 79092 Archmage Theocritus' Research Journal  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Library Book(object 386759) @ Elwynn Forest 65.4,70.1
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Archmage Theocritus' Research Journal: object Library Book @ Elwynn Forest 65.4,70.1

## 79093 Rumi of Gnomeregan: The Collected Works  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Gnomish Tome(object 408014) @ Loch Modan 35.6,48.9
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Rumi of Gnomeregan: The Collected Works: object Gnomish Tome @ Loch Modan 35.6,48.9

## 79094 The Lessons of Ta'zo  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Mural of Ta'zo(object 405149) @ Orgrimmar 38.7,78.4
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:The Lessons of Ta'zo: object Mural of Ta'zo @ Orgrimmar 38.7,78.4

## 79095 The Apothecary's Metaphysical Primer  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Apothecary Society Primer(object 405879) @ Tirisfal Glades 59.4,52.3
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:The Apothecary's Metaphysical Primer: object Apothecary Society Primer @ Tirisfal Glades 59.4,52.3

## 79096 Ataeric: On Arcane Curiosities  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Arcane Secrets(object 410299) @ Silverpine Forest 43.4,41.2
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Ataeric: On Arcane Curiosities: object Arcane Secrets @ Silverpine Forest 43.4,41.2

## 79097 Baxtan: On Destructive Magics  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Goblin Tome(object 407566) @ The Barrens 62.7,36.3
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Baxtan: On Destructive Magics: object Goblin Tome @ The Barrens 62.7,36.3

## 97286 Research Access  [ql 20 req 1] xp=None CLASS:128
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
- chain: preQuestSingle=[78124, 78127, 78142, 78143, 78145, 78146, 78147, 78148, 78149, 79091, 79092, 79093, 79094, 79095, 79096, 79097, 79535, 79947, 79948, 79949, 79950, 79951, 79952, 79953, 81947, 81949, 81951, 81952, 81953, 81954, 81955, 81956, 84395, 84396, 84397, 84398, 84399, 84400, 84401, 84402]

## 167 Oh Brother. . .  [ql 20 req 15] xp=1550 DUNGEON ELITE
- start: Wilder Thistlenettle(npc 656) @ Stormwind City 70.3,40.8
- end: Wilder Thistlenettle @ Stormwind City 70.3,40.8
- obj: Bring Foreman Thistlenettle's Explorers' League Badge to Wilder Thistlenettle in Stormwind.
  - drop:Thistlenettle's Badge: Foreman Thistlenettle L20-20 elite @ Westfall 42.2,82.6

## 2040 Underground Assault  [ql 20 req 15] xp=1550 DUNGEON ELITE
- start: Shoni the Shilent(npc 6579) @ Stormwind City 62.6,34.1
- end: Shoni the Shilent @ Stormwind City 62.6,34.1
- obj: Retrieve the Gnoam Sprecklesprocket from the Deadmines and return it to Shoni the Shilent in Stormwind.
  - drop:Gnoam Sprecklesprocket: Sneed's Shredder L20-20 elite @ ?
- chain: breadcrumbs=[2041]

## 1698 Yorus Barleybrew  [ql 20 req 20] xp=155 CLASS:1
- start: Kelv Sternhammer(npc 5113) @ Ironforge 70.3,90.7; Wu Shen(npc 5479) @ Stormwind City 80.5,59.9; Darnath Bladesinger(npc 7315) @ Darnassus 58.9,35.4
- end: Yorus Barleybrew @ Redridge Mountains 21.5,44.7
- obj: Speak with Yorus Barleybrew.
- chain: nextQuestInChain=1699 breadcrumbForQuestId=1699

## 1739 The Binding  [ql 20 req 20] xp=1150 CLASS:256
- start: Gakin the Darkbinder(npc 6122) @ Stormwind City 39.2,85.2
- end: Gakin the Darkbinder @ Stormwind City 39.2,85.2
- obj: Using the Heartswood Core, summon and subdue a succubus, then return the Heartswood Core to Gakin the Darkbinder in the Slaughtered Lamb.
  - kill: Summoned Succubus L20-20 normal @ ?
- chain: preQuestSingle=[1738]

## 1793 The Tome of Valor  [ql 20 req 20] xp=None CLASS:2 REPEAT RACE:5
- start: Duthorian Rall(npc 6171) @ Stormwind City 50.5,47.5
- end: Duthorian Rall @ Stormwind City 50.5,47.5
- chain: nextQuestInChain=1649

## 2360 Mathias and the Defias  [ql 20 req 20] xp=390 CLASS:8
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Agent Kearnen @ Westfall 68.5,70.1
- obj: Travel to Westfall and find Agent Kearnen for your debriefing.
- chain: nextQuestInChain=2359

## 2607 The Touch of Zanzil  [ql 20 req 20] xp=None CLASS:8
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Doc Mixilpixil @ Stormwind City 80.1,69.9
- obj: Speak with Doc Mixilpixil in the cellar of the Barracks.
- chain: preQuestSingle=[2359] nextQuestInChain=2608

## 2608 The Touch of Zanzil  [ql 20 req 20] xp=155 CLASS:8
- start: Doc Mixilpixil(npc 7207) @ Stormwind City 80.1,69.9
- end: Doc Mixilpixil @ Stormwind City 80.1,69.9
- obj: /Lay down to be examined by Doc Mixilpixil. How can he find the cure if he can't find the cause?
- obj: 
- chain: preQuestSingle=[2607] nextQuestInChain=2609

## 2609 The Touch of Zanzil  [ql 20 req 20] xp=1150 CLASS:8 ELITE
- start: Doc Mixilpixil(npc 7207) @ Stormwind City 80.1,69.9
- end: Doc Mixilpixil @ Stormwind City 80.1,69.9
- obj: Bring Doc Mixilpixil one bundle of Simple Wildflowers, one Leaded Vial, one Bronze Tube, and one Spool of Light Chartreuse Silk Thread. The 'itis' doesn't cure itself, young <fella/lady>.
  - drop:Simple Wildflowers: Bernard Gump L30-30 normal @ Stormwind City 69.2,71.8
  - drop:Simple Wildflowers: Felicia Gump L30-30 normal @ Stormwind City 69.3,71.3
  - drop:Leaded Vial: Edna Mullby L30-30 normal @ Stormwind City 64.7,71.3
  - drop:Leaded Vial: Maria Lumere L30-30 normal @ Stormwind City 55.9,85.6
  - drop:Leaded Vial: Sloan McCoy L25-25 normal @ Stormwind City 78.6,70.9
  - drop:Leaded Vial: Keldric Boucher L30-30 normal @ Stormwind City 62.8,75.0
  - drop:Leaded Vial: Jasper Fel L30-30 normal @ Stormwind City 80.3,70.1
  - drop:Leaded Vial: Eldraeith L30-30 normal @ Stormwind City 55.8,85.3
- chain: preQuestSingle=[2608]

## 5645 A Lack of Fear  [ql 20 req 20] xp=390 CLASS:16 RACE:4
- start: High Priestess Laurena(npc 376) @ Stormwind City 49.5,44.6
- end: High Priest Rohan @ Ironforge 24.7,8.2
- obj: Speak to High Priest Rohan in Ironforge.
- chain: exclusiveTo=[5641, 5647]

## 5673 Elune's Grace  [ql 20 req 20] xp=390 CLASS:16 RACE:8
- start: High Priestess Laurena(npc 376) @ Stormwind City 49.5,44.6
- end: Priestess Alathea @ Darnassus 39.5,81.2
- obj: Speak to Priestess Alathea in Darnassus.
- chain: exclusiveTo=[5672, 5674, 5675]

## 5674 Elune's Grace  [ql 20 req 20] xp=390 CLASS:16 RACE:8
- start: Nara Meideros(npc 11397) @ Stormwind City 35.7,63.2
- end: Priestess Alathea @ Darnassus 39.5,81.2
- obj: Speak to Priestess Alathea in Darnassus.
- chain: exclusiveTo=[5672, 5673, 5675]

## 5676 Arcane Feedback  [ql 20 req 20] xp=390 CLASS:16 RACE:1
- start: High Priestess Laurena(npc 376) @ Stormwind City 49.5,44.6
- end: High Priestess Laurena @ Stormwind City 49.5,44.6
- chain: exclusiveTo=[5677, 5678]

## 65603 The Binding  [ql 20 req 20] xp=1150 CLASS:256
- start: Gakin the Darkbinder(npc 6122) @ Stormwind City 39.2,85.2
- end: Gakin the Darkbinder @ Stormwind City 39.2,85.2
- obj: Using the Wooden Figurine, summon and subdue an incubus, then return the Wooden Figurine to Gakin the Darkbinder in the Slaughtered Lamb.
  - kill: Summoned Incubus L20-20 normal @ Undercity 85.0,24.1
- chain: preQuestSingle=[65602]

## 94819 Contingency Plan  [ql 20 req 20] xp=390 CLASS:16 RACE:64
- start: High Priestess Laurena(npc 376) @ Stormwind City 49.5,44.6
- end: High Priestess Mims @ Dun Morogh 55.0,22.4
- obj: Speak to High Priestess Mims in Ironforge.
- chain: exclusiveTo=[94818, 94820]

## 1076 Devils in Westfall  [ql 21 req 17] xp=1650 
- start: Collin Mauren(npc 4078) @ Stormwind City 53.0,86.6
- end: Collin Mauren @ Stormwind City 53.0,86.6
- obj: Bring Dust Devil Debris to Collin Mauren in Stormwind.
  - drop:Dust Devil Debris: Dust Devil L18-19 normal @ Westfall 46.5,49.1
- chain: preQuestSingle=[1075] nextQuestInChain=1077

## 1077 Special Delivery for Gaxim  [ql 21 req 17] xp=830 
- start: Collin Mauren(npc 4078) @ Stormwind City 53.0,86.6
- end: Gaxim Rustfizzle @ Stonetalon Mountains 59.5,67.2
- obj: Bring the Scroll of Messaging to Gaxim Rustfizzle in Stonetalon.
- chain: preQuestSingle=[1076]

## 1653 The Test of Righteousness  [ql 21 req 20] xp=830 CLASS:2 RACE:5
- start: Duthorian Rall(npc 6171) @ Stormwind City 50.5,47.5
- end: Jordan Stilwell @ Dun Morogh 52.5,36.9
- obj: Speak to Jordan Stilwell in Ironforge
- chain: preQuestSingle=[1652] nextQuestInChain=1654

## 95161 Remember That I Love You  [ql 22 req 15] xp=175 
- start: Orphan Matron Nightingale(npc 14450) @ Stormwind City 56.3,54.0
- end: Avette Fellwood @ Duskwood 73.0,44.4
- obj: Deliver the Blood-Stained Letter to Avette Fellwood in Duskwood.
- chain: preQuestSingle=[92415]

## 373 The Unsent Letter  [ql 22 req 16] xp=870 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Baros Alexston @ Stormwind City 57.7,47.9
- obj: Deliver the Letter to the City Architect to Baros Alexston in Stormwind.
- chain: nextQuestInChain=389

## 389 Bazil Thredd  [ql 22 req 16] xp=435 
- start: Baros Alexston(npc 1646) @ Stormwind City 57.7,47.9
- end: Warden Thelwater @ Stormwind City 51.5,69.4
- obj: Speak with Warden Thelwater in the Stockade.
- chain: preQuestSingle=[373] nextQuestInChain=391

## 1650 The Tome of Valor  [ql 23 req 20] xp=1850 CLASS:2 RACE:5
- start: Duthorian Rall(npc 6171) @ Stormwind City 50.5,47.5
- end: Daphne Stilwell @ Westfall 41.7,89.2
- obj: Find Daphne Stilwell in Westfall.
- chain: preQuestSingle=[1649] nextQuestInChain=1651

## 3765 The Corruption Abroad  [ql 24 req 18] xp=1450 
- start: Argos Nightwhisper(npc 4984) @ Stormwind City 36.2,67.6
- end: Gershala Nightwhisper @ Darkshore 38.3,43.0
- obj: Travel to Gershala Nightwhisper in Auberdine.
- chain: nextQuestInChain=1275 breadcrumbForQuestId=1275

## 343 Speaking of Fortitude  [ql 24 req 20] xp=195 
- start: Brother Kristoff(npc 1444) @ Stormwind City 55.0,54.2
- end: Milton Sheaf @ Stormwind City 77.1,30.2
- obj: Go to the Royal Library in Stormwind Keep and speak with Milton Sheaf. He can find for you the book on metallurgy that Brother Kristoff needs for his speech.
- chain: nextQuestInChain=344

## 344 Brother Paxton  [ql 24 req 20] xp=485 
- start: Milton Sheaf(npc 1440) @ Stormwind City 77.1,30.2
- end: Brother Paxton @ Elwynn Forest 49.6,40.4
- obj: Speak with Brother Paxton in the Northshire Abbey.
- chain: preQuestSingle=[343] nextQuestInChain=345

## 345 Ink Supplies  [ql 24 req 20] xp=485 
- start: Brother Paxton(npc 951) @ Elwynn Forest 49.6,40.4
- end: Foreman Oslow @ Redridge Mountains 27.1,48.6
- obj: Speak with Foreman Oslow in Lakeshire and ask him for Rethban Iron Ore.
- chain: preQuestSingle=[344] nextQuestInChain=347

## 346 Return to Kristoff  [ql 24 req 20] xp=1950 
- start: Brother Paxton(npc 951) @ Elwynn Forest 49.6,40.4
- end: Brother Kristoff @ Stormwind City 55.0,54.2
- obj: Return to Brother Kristoff in the Cathedral Square. Give him the book The Stresses of Iron.
- chain: preQuestSingle=[347]

## 347 Rethban Ore  [ql 24 req 20] xp=970 
- start: Foreman Oslow(npc 341) @ Redridge Mountains 27.1,48.6
- end: Brother Paxton @ Elwynn Forest 49.6,40.4
- obj: Gather 5 loads of Rethban Ore and bring it to Brother Paxton in the Northshire Library.
  - drop:Rethban Ore: Redridge Drudger L20-21 normal @ Redridge Mountains 14.1,19.3
  - loot:Rethban Ore: object Tin Vein @ Redridge Mountains 13.9,18.6
  - loot:Rethban Ore: object Copper Vein @ Redridge Mountains 13.9,18.6
- chain: preQuestSingle=[345] nextQuestInChain=346

## 98190 A Friend of the Family  [ql 25 req 20] xp=200 
- start: Captain Stoutfist(npc 2104) @ Wetlands 9.9,57.5
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Bring the Menethil Statuette to Highlord Bolvar Fordragon in Stormwind Keep.
- chain: preQuestSingle=[98189] nextQuestInChain=98191

## 98191 A Friend of the Family  [ql 25 req 20] xp=2000 
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Lord Grayson Shadowbreaker @ Stormwind City 48.4,50.2
- obj: Bring the Menethil Statuette to Lord Grayson Shadowbreaker in the Cathedral of Light.
- chain: preQuestSingle=[98190]

## 1078 Retrieval for Mauren  [ql 26 req 17] xp=2100 
- start: Collin Mauren(npc 4078) @ Stormwind City 53.0,86.6
- end: Collin Mauren @ Stormwind City 53.0,86.6
- obj: Bring 8 Crystalized Scales to Collin Mauren in Stormwind.
  - drop:Crystalized Scales: Scorched Basilisk L27-28 normal @ Stonetalon Mountains 33.4,71.8
  - drop:Crystalized Scales: Singed Basilisk L25-26 normal @ Stonetalon Mountains 32.3,65.7
  - drop:Crystalized Scales: Blackened Basilisk L23-24 normal @ Stonetalon Mountains 38.8,49.2
  - drop:Crystalized Scales: Saltstone Basilisk L30-31 normal @ Thousand Needles 74.7,60.2

## 2923 Tinkmaster Overspark  [ql 26 req 20] xp=210 DUNGEON
- start: Brother Sarno(npc 7917) @ Stormwind City 51.0,48.4
- end: Tinkmaster Overspark @ Ironforge 69.5,50.3
- obj: Speak with Tinkmaster Overspark in Ironforge.
- chain: nextQuestInChain=2922 breadcrumbForQuestId=2922

## 387 Quell The Uprising  [ql 26 req 22] xp=2650 DUNGEON ELITE
- start: Warden Thelwater(npc 1719) @ Stormwind City 51.5,69.4
- end: Warden Thelwater @ Stormwind City 51.5,69.4
- obj: Warden Thelwater of Stormwind wants you to kill 10 Defias Prisoners, 8 Defias Convicts, and 8 Defias Insurgents in The Stockade.
  - kill: Defias Prisoner L23-24 elite @ ?
  - kill: Defias Convict L24-25 elite @ ?
  - kill: Defias Insurgent L25-26 elite @ ?

## 388 The Color of Blood  [ql 26 req 22] xp=2650 DUNGEON ELITE
- start: Nikova Raskol(npc 1721) @ Stormwind City 76.4,63.7
- end: Nikova Raskol @ Stormwind City 76.4,63.7
- obj: Nikova Raskol of Stormwind wants you to collect 10 Red Wool Bandanas.
  - drop:Red Wool Bandana: Dextren Ward L26-26 elite @ ?
  - drop:Red Wool Bandana: Defias Prisoner L23-24 elite @ ?
  - drop:Red Wool Bandana: Defias Captive L23-23 elite @ ?
  - drop:Red Wool Bandana: Defias Inmate L24-25 elite @ ?
  - drop:Red Wool Bandana: Defias Convict L24-25 elite @ ?
  - drop:Red Wool Bandana: Defias Insurgent L25-26 elite @ ?
  - drop:Red Wool Bandana: Bazil Thredd L29-29 elite @ ?
  - drop:Red Wool Bandana: Bruegal Ironknuckle L26-26 rare-elite @ ?

## 1939 High Sorcerer Andromath  [ql 26 req 26] xp=1050 CLASS:128 RACE:65
- start: Bink(npc 5144) @ Ironforge 27.2,8.3; Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8
- end: High Sorcerer Andromath @ Stormwind City 48.7,87.6
- obj: Speak with High Sorcerer Andromath.
- chain: nextQuestInChain=1938 breadcrumbForQuestId=1938

## 1940 Pristine Spider Silk  [ql 26 req 26] xp=1600 CLASS:128 RACE:4294967361
- start: High Sorcerer Andromath(npc 5694) @ Stormwind City 48.7,87.6
- end: Wynne Larson @ Stormwind City 51.8,83.5
- obj: Bring 8 Pristine Spider Silk to Wynne Larson in Stormwind.
  - drop:Pristine Spider Silk: Black Widow Hatchling L24-25 normal @ Duskwood 42.9,49.4
  - drop:Pristine Spider Silk: Carrion Recluse L25-26 normal @ Duskwood 20.0,41.2
- chain: preQuestSingle=[1938] nextQuestInChain=1942

## 1942 Astral Knot Garment  [ql 26 req 26] xp=2100 CLASS:128 RACE:65
- start: Wynne Larson(npc 1309) @ Stormwind City 51.8,83.5
- end: Wynne Larson @ Stormwind City 51.8,83.5
- chain: preQuestSingle=[1940]

## 1700 Grimand Elmore  [ql 28 req 20] xp=570 CLASS:1 RACE:1
- start: Furen Longbeard(npc 5413) @ Stormwind City 64.6,37.2
- end: Grimand Elmore @ Stormwind City 59.7,33.8
- obj: Bring Furen's Notes to Grimand Elmore.
- chain: preQuestSingle=[1782] nextQuestInChain=1705 breadcrumbForQuestId=1705

## 1701 Fire Hardened Mail  [ql 28 req 20] xp=2300 CLASS:1 ELITE
- start: Furen Longbeard(npc 5413) @ Stormwind City 64.6,37.2
- end: Furen Longbeard @ Stormwind City 64.6,37.2
- obj: Gather the materials Furen Longbeard requires, and bring them to him in Stormwind.
  - drop:Scorched Spider Fang: Leech Stalker L21-22 normal @ Wetlands 52.3,63.0
  - drop:Scorched Spider Fang: Cave Stalker L21-22 normal @ Wetlands 48.5,61.0
  - drop:Scorched Spider Fang: ? LNone-None  @ ?
  - drop:Charred Horn: Fledgling Chimaera L25-27 normal @ Stonetalon Mountains 33.0,72.1
  - drop:Charred Horn: Young Chimaera L23-25 normal @ Stonetalon Mountains 32.6,65.5
  - drop:Galvanized Horn: Chimaera Matriarch L28-28 normal @ Stonetalon Mountains 33.6,74.7
  - drop:Vial of Phlogiston: Roogug L28-28 elite @ ?
- chain: preQuestSingle=[1702] nextQuestInChain=1782

## 1703 Mathiel  [ql 28 req 20] xp=1150 CLASS:1 RACE:8
- start: Furen Longbeard(npc 5413) @ Stormwind City 64.6,37.2
- end: Mathiel @ Darnassus 59.5,45.4
- obj: Bring Furen's Notes to Mathiel.
- chain: preQuestSingle=[1782] nextQuestInChain=1710 breadcrumbForQuestId=1710

## 1704 Klockmort Spannerspan  [ql 28 req 20] xp=570 CLASS:1 RACE:68
- start: Furen Longbeard(npc 5413) @ Stormwind City 64.6,37.2
- end: Klockmort Spannerspan @ Ironforge 67.9,46.1
- obj: Bring Furen's Notes to Klockmort Spannerspan.
- chain: preQuestSingle=[1782] nextQuestInChain=1708 breadcrumbForQuestId=1708

## 1705 Burning Blood  [ql 28 req 20] xp=2300 CLASS:1 ELITE
- start: Grimand Elmore(npc 1416) @ Stormwind City 59.7,33.8
- end: Grimand Elmore @ Stormwind City 59.7,33.8
- obj: Bring 20 vials of Burning Blood and 1 Burning Rock to Grimand Elmore in Stormwind.
  - drop:Burning Blood: Nightbane Dark Runner L28-29 normal @ Duskwood 63.8,61.3
  - drop:Burning Blood: Nightbane Vile Fang L29-30 normal @ Duskwood 70.0,73.5
  - drop:Burning Blood: Nightbane Shadow Weaver L27-28 normal @ Duskwood 63.2,54.9
  - drop:Burning Blood: Nightbane Worgen L26-27 normal @ Duskwood 61.4,41.5
  - drop:Burning Blood: Nightbane Tainted One L30-31 normal @ Duskwood 67.4,80.3
  - drop:Burning Rock: Gutspill L32-32 normal @ Duskwood 73.9,77.2
  - drop:Burning Rock: Old Fire-Eye L25-25 elite @ Silverpine Forest 49.6,86.1
- chain: preQuestSingle=[1782] nextQuestInChain=1706 breadcrumbs=[1700]

## 1782 Furen's Armor  [ql 28 req 20] xp=3400 CLASS:1
- start: Furen Longbeard(npc 5413) @ Stormwind City 64.6,37.2
- end: Furen Longbeard @ Stormwind City 64.6,37.2
- chain: preQuestSingle=[1701]

## 72 The Legend of Stalvan  [ql 28 req 22] xp=230 
- start: Caretaker Folsom(npc 297) @ Stormwind City 42.5,72.4
- end: Sealed Crate @ Stormwind City 42.5,72.0
- obj: Search through the packed up possessions for a clue.
- chain: preQuestSingle=[70] nextQuestInChain=74

## 74 The Legend of Stalvan  [ql 28 req 22] xp=1150 
- start: Sealed Crate(object 1561) @ Stormwind City 42.5,72.0
- end: Marshal Haggard @ Elwynn Forest 84.6,69.4
- obj: The Torn Journal page you discovered provides your next clue.
- chain: preQuestSingle=[72] nextQuestInChain=75

## 1938 Ur's Treatise on Shadow Magic  [ql 28 req 26] xp=2300 CLASS:128 RACE:4294967361
- start: High Sorcerer Andromath(npc 5694) @ Stormwind City 48.7,87.6
- end: High Sorcerer Andromath @ Stormwind City 48.7,87.6
- obj: Bring Ur's Treatise on Shadow Magic to High Sorcerer Andromath in Stormwind.
  - loot:Ur's Treatise on Shadow Magic: object Ur's Treatise on Shadow Magic @ Redridge Mountains 73.8,47.6
- chain: nextQuestInChain=1940 breadcrumbs=[1939]

## 1241 The Missing Diplomat  [ql 28 req 28] xp=230 
- start: Bishop DeLavey(npc 4960) @ Stormwind City 80.2,44.1
- end: Jorgen @ Stormwind City 76.3,85.1
- obj: Find Jorgen in Stormwind City.
- chain: preQuestSingle=[1274] nextQuestInChain=1242

## 1242 The Missing Diplomat  [ql 28 req 28] xp=230 
- start: Jorgen(npc 4959) @ Stormwind City 76.3,85.1
- end: Elling Trias @ Stormwind City 66.0,74.1
- obj: Delivery Jorgen's Sealed Note to Elling Trias in Stormwind City.
- chain: preQuestSingle=[1241] nextQuestInChain=1243

## 1243 The Missing Diplomat  [ql 28 req 28] xp=230 
- start: Elling Trias(npc 482) @ Stormwind City 66.0,74.1
- end: Watcher Backus @ Duskwood 74.8,44.2
- obj: Give the Sealed Note to Watcher Backus in Duskwood.
- chain: preQuestSingle=[1242] nextQuestInChain=1244

## 1274 The Missing Diplomat  [ql 28 req 28] xp=230 
- start: Thomas(npc 4982) @ Stormwind City 49.6,44.5
- end: Bishop DeLavey @ Stormwind City 80.2,44.1
- obj: Find Bishop DeLavey in Stormwind Keep.
- chain: nextQuestInChain=1241

## 391 The Stockade Riots  [ql 29 req 16] xp=2950 DUNGEON ELITE
- start: Warden Thelwater(npc 1719) @ Stormwind City 51.5,69.4
- end: Warden Thelwater @ Stormwind City 51.5,69.4
- obj: Kill Bazil Thredd and bring his head back to Warden Thelwater at the Stockade.
  - drop:Head of Bazil Thredd: Bazil Thredd L29-29 elite @ ?
- chain: preQuestSingle=[389] nextQuestInChain=392

## 392 The Curious Visitor  [ql 29 req 16] xp=590 
- start: Warden Thelwater(npc 1719) @ Stormwind City 51.5,69.4
- end: Baros Alexston @ Stormwind City 57.7,47.9
- obj: Bring the Sealed Description of Thredd's Visitor to Baros Alexston in Stormwind.
- chain: preQuestSingle=[391] nextQuestInChain=393

## 393 Shadow of the Past  [ql 29 req 16] xp=590 
- start: Baros Alexston(npc 1646) @ Stormwind City 57.7,47.9
- end: Master Mathias Shaw @ Stormwind City 78.3,70.7
- obj: Bring the Sealed Description of Thredd's Visitor to Master Mathias Shaw in Stormwind.
- chain: preQuestSingle=[392] nextQuestInChain=350

## 270 The Doomed Fleet  [ql 29 req 20] xp=1200 
- start: Bishop Farthing(npc 1212) @ Stormwind City 49.9,46.0
- end: Glorin Steelbrow @ Wetlands 10.6,60.6
- obj: Go to Menethil Harbor in the Wetlands, and speak with Glorin Steelbrow.
- chain: preQuestSingle=[269] nextQuestInChain=321

## 325 Armed and Ready  [ql 29 req 20] xp=590 
- start: Grimand Elmore(npc 1416) @ Stormwind City 59.7,33.8
- end: Sven Yorgen @ Duskwood 7.8,34.1
- obj: Bring Morbent's Bane to Sven in Duskwood.
- chain: preQuestSingle=[322] nextQuestInChain=55

## 1706 Grimand's Armor  [ql 30 req 20] xp=3050 CLASS:1
- start: Grimand Elmore(npc 1416) @ Stormwind City 59.7,33.8
- end: Grimand Elmore @ Stormwind City 59.7,33.8
- chain: preQuestSingle=[1705]

## 2928 Gyrodrillmatic Excavationators  [ql 30 req 20] xp=2450 DUNGEON ELITE
- start: Shoni the Shilent(npc 6579) @ Stormwind City 62.6,34.1
- end: Shoni the Shilent @ Stormwind City 62.6,34.1
- obj: Bring twenty-four Robo-mechanical Guts to Shoni in Stormwind.
  - drop:Robo-mechanical Guts: Caverndeep Burrower L25-27 elite @ ?
  - drop:Robo-mechanical Guts: Caverndeep Ambusher L25-27 normal @ ?
  - drop:Robo-mechanical Guts: Caverndeep Invader L25-26 elite @ Dun Morogh 20.5,35.5
  - drop:Robo-mechanical Guts: Caverndeep Reaver L27-28 elite @ ?
  - drop:Robo-mechanical Guts: Dark Iron Agent L32-33 elite @ ?
  - drop:Robo-mechanical Guts: Irradiated Invader L24-26 elite @ Dun Morogh 20.8,35.6
  - drop:Robo-mechanical Guts: Irradiated Slime L27-28 elite @ ?
  - drop:Robo-mechanical Guts: Corrosive Lurker L28-29 elite @ ?

## 98219 The Shamed Lieutenant  [ql 30 req 20] xp=245 
- start: Lord Grayson Shadowbreaker(npc 928) @ Stormwind City 48.4,50.2
- end: Lieutenant Farren Orinelle @ Hillsbrad Foothills 51.5,58.4
- obj: Speak to Lieutenant Farren Orinelle in Southshore in Hillsbrad Foothills.
- chain: preQuestSingle=[98191] nextQuestInChain=536 breadcrumbForQuestId=536

## 78090 A Second Opinion  [ql 30 req 22] xp=None CLASS:2 RACE:5
- start: Katherine the Pure(npc 5492) @ Stormwind City 48.5,49.1
- end: Ursula Deline @ Stormwind City 39.9,84.2
- obj: Find the warlock sanctum within Stormwind and seek advice on the orb.
- chain: preQuestSingle=[78089] nextQuestInChain=78091

## 78091 Earning Your Salt  [ql 30 req 22] xp=2450 CLASS:2 RACE:5 ELITE
- start: Ursula Deline(npc 5495) @ Stormwind City 39.9,84.2
- end: Ursula Deline @ Stormwind City 39.9,84.2
- obj: Collect 14 Summoner's Salt from Blackrock Summoners in Redridge Mountains, then return to Ursula Deline in Stormwind.
  - drop:Summoner's Salt: Gath'Ilzogg L26-26 elite @ Redridge Mountains 64.5,55.8
  - drop:Summoner's Salt: Blackrock Champion L24-25 normal @ Redridge Mountains 24.8,11.5
  - drop:Summoner's Salt: Blackrock Shadowcaster L22-23 elite @ Redridge Mountains 59.4,50.1
  - drop:Summoner's Salt: Blackrock Tracker L23-24 normal @ Redridge Mountains 28.6,10.7
  - drop:Summoner's Salt: Blackrock Sentry L21-22 elite @ Redridge Mountains 61.4,55.2
  - drop:Summoner's Salt: Blackrock Hunter L23-24 elite @ Redridge Mountains 64.0,56.0
  - drop:Summoner's Salt: Blackrock Summoner L22-23 normal @ Redridge Mountains 35.5,21.2
  - drop:Summoner's Salt: Blackrock Gladiator L24-25 elite @ Redridge Mountains 63.5,55.9
- chain: preQuestSingle=[78090] nextQuestInChain=78092

## 78092 It Must Be Destroyed  [ql 30 req 22] xp=3050 CLASS:2 RACE:5
- start: Ursula Deline(npc 5495) @ Stormwind City 39.9,84.2
- end: Spear of Mannoroth @ Ashenvale 89.5,77.0
- obj: Gather 12 Motes of Mannoroth from demons in Ashenvale. Bring them along with the Orb of Althalaxx to the Spear of Mannoroth at Demon Fall Canyon.
  - drop:Mote of Mannoroth: Legion Hound L29-30 normal @ Ashenvale 78.5,81.6
  - drop:Mote of Mannoroth: Searing Infernal L29-30 normal @ Ashenvale 80.8,77.5
  - drop:Mote of Mannoroth: Felguard L29-30 normal @ Ashenvale 80.3,78.4
  - drop:Mote of Mannoroth: Mannoroc Lasher L29-30 normal @ Ashenvale 80.9,80.4
  - drop:Mote of Mannoroth: ? LNone-None  @ ?
  - drop:Mote of Mannoroth: ? LNone-None  @ ?
  - drop:Mote of Mannoroth: ? LNone-None  @ ?
- chain: preQuestSingle=[78091] nextQuestInChain=78093

## 335 A Noble Brew  [ql 30 req 25] xp=2450 
- start: Zardeth of the Black Claw(npc 1435) @ Stormwind City 40.1,85.3
- end: Zardeth of the Black Claw @ Stormwind City 40.1,85.3
- obj: Zardeth the Black Claw wants you to bring him a Tear of Tilloa from Darkshire and a Musquash Root from the Wetlands.
  - loot:Tear of Tilloa: object Tear of Tilloa @ Duskwood 78.3,36.0
  - loot:Musquash Root: object Musquash Root @ Wetlands 64.8,75.3
- chain: nextQuestInChain=336

## 336 A Noble Brew  [ql 30 req 25] xp=2450 
- start: Zardeth of the Black Claw(npc 1435) @ Stormwind City 40.1,85.3
- end: Lord Baurles K. Wishock @ Stormwind City 77.9,49.0
- obj: Take the Black Claw Stout to Lord Wishock in the Hall of Petitioners.
- chain: preQuestSingle=[335] nextQuestInChain=397

## 397 You Have Served Us Well  [ql 30 req 25] xp=245 CLASS:256 RACE:65
- start: Zardeth of the Black Claw(npc 1435) @ Stormwind City 40.1,85.3
- end: Zggi @ Stormwind City 40.2,85.3
- obj: Speak with Zggi, the servant of Zardeth the Blackclaw, to claim your reward.
- chain: preQuestSingle=[336]

## 1244 The Missing Diplomat  [ql 30 req 28] xp=2450 
- start: Watcher Backus(npc 840) @ Duskwood 74.8,44.2
- end: Watcher Backus @ Duskwood 74.8,44.2
- obj: Find the Defias Docket and return it to Watcher Backus in Duskwood.
  - loot:Defias Docket: object Defias Strongbox @ Duskwood 23.9,72.1
- chain: preQuestSingle=[1243] nextQuestInChain=1245

## 1245 The Missing Diplomat  [ql 30 req 28] xp=245 
- start: Watcher Backus(npc 840) @ Duskwood 74.8,44.2
- end: Elling Trias @ Stormwind City 66.0,74.1
- obj: Bring the Defias Docket to Elling Trias in Stormwind.
- chain: preQuestSingle=[1244] nextQuestInChain=1246

## 1718 The Islander  [ql 30 req 30] xp=610 CLASS:1
- start: Torm Ragetotem(npc 3041) @ Thunder Bluff 57.2,87.4; Sorek(npc 3354) @ Orgrimmar 80.4,32.4; Baltus Fowler(npc 4595) @ Undercity 47.4,17.3; Kelv Sternhammer(npc 5113) @ Ironforge 70.3,90.7; Wu Shen(npc 5479) @ Stormwind City 80.5,59.9
- end: Klannoc Macleod @ The Barrens 68.6,49.2
- obj: Speak with Klannoc Macleod.
- chain: nextQuestInChain=1719

## 1798 Seeking Strahad  [ql 30 req 30] xp=610 CLASS:256
- start: Lago Blackwrench(npc 6120) @ Ironforge 47.6,9.3; Gakin the Darkbinder(npc 6122) @ Stormwind City 39.2,85.2
- end: Strahad Farsan @ The Barrens 62.6,35.5
- obj: Speak with Strahad Farsan in the Barrens.
- chain: nextQuestInChain=1758 breadcrumbForQuestId=1758

## 350 Look to an Old Friend  [ql 31 req 16] xp=250 
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Elling Trias @ Stormwind City 66.0,74.1
- obj: Speak to Elling Trias in Stormwind.
- chain: preQuestSingle=[393] nextQuestInChain=2745

## 394 The Head of the Beast  [ql 31 req 16] xp=250 
- start: Elling Trias(npc 482) @ Stormwind City 66.0,74.1
- end: Master Mathias Shaw @ Stormwind City 78.3,70.7
- obj: Speak to Mathias Shaw in Stormwind.
- chain: preQuestSingle=[434] nextQuestInChain=395

## 395 Brotherhood's End  [ql 31 req 16] xp=630 
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Baros Alexston @ Stormwind City 57.7,47.9
- obj: Speak with Baros Alexston in Stormwind.
- chain: preQuestSingle=[394] nextQuestInChain=396

## 396 An Audience with the King  [ql 31 req 16] xp=3750 
- start: Baros Alexston(npc 1646) @ Stormwind City 57.7,47.9
- end: Lady Katrana Prestor @ Stormwind City 80.1,38.2
- obj: Deliver Baros Alexston's report on the Defias Brotherhood to King Varian Wrynn in Stormwind Keep.
- chain: preQuestSingle=[395]

## 434 The Attack!  [ql 31 req 16] xp=1900 
- start: Tyrion(npc 7766) @ Stormwind City 73.2,35.6
- end: Elling Trias @ Stormwind City 66.0,74.1
- obj: Remain in the garden until Lord Gregor Lescovar and Marzon the Silent Blade have had their conversation. Afterwards, kill them both before returning to Elling Trias in Stormwind.
  - kill: Lord Gregor Lescovar L31-31 normal @ Stormwind City 72.4,35.1
  - kill: Marzon the Silent Blade L30-30 normal @ Stormwind City 72.1,35.3
- chain: preQuestSingle=[2746] nextQuestInChain=394

## 2745 Infiltrating the Castle  [ql 31 req 16] xp=250 
- start: Elling Trias(npc 482) @ Stormwind City 66.0,74.1
- end: Tyrion @ Stormwind City 73.2,35.6
- obj: Speak to Tyrion in Stormwind Castle.
- chain: preQuestSingle=[350] nextQuestInChain=2746

## 2746 Items of Some Consequence  [ql 31 req 16] xp=630 
- start: Tyrion(npc 7766) @ Stormwind City 73.2,35.6
- end: Tyrion @ Stormwind City 73.2,35.6
- obj: Bring 3 Silk Cloth and 2 of Clara's Fresh Apples to Tyrion in Stormwind.
  - loot:Silk Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Silk Cloth: object Battered Chest @ Redridge Mountains 24.2,48.6
  - loot:Silk Cloth: object Solid Chest @ Wetlands 36.3,44.6
  - loot:Silk Cloth: object Solid Chest @ Duskwood 50.9,62.2
  - loot:Silk Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Silk Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4
  - loot:Clara's Fresh Apple: object Clara's Fresh Apples @ Elwynn Forest 34.0,57.2
- chain: preQuestSingle=[2745] nextQuestInChain=434

## 1246 The Missing Diplomat  [ql 31 req 28] xp=250 
- start: Elling Trias(npc 482) @ Stormwind City 66.0,74.1
- end: Dashel Stonefist @ Stormwind City 74.3,59.2
- obj: Speak to Dashel Stonefist in Stormwind.
- chain: preQuestSingle=[1245] nextQuestInChain=1447

## 1247 The Missing Diplomat  [ql 31 req 28] xp=250 
- start: Dashel Stonefist(npc 4961) @ Stormwind City 74.3,59.2
- end: Elling Trias @ Stormwind City 66.0,74.1
- obj: Speak to Elling Trias in Stormwind.
- chain: preQuestSingle=[1447] nextQuestInChain=1248

## 1447 The Missing Diplomat  [ql 31 req 28] xp=1250 
- start: Dashel Stonefist(npc 4961) @ Stormwind City 74.3,59.2
- end: Dashel Stonefist @ Stormwind City 74.3,59.2
- obj: Defeat Dashel Stonefist in Stormwind.
  - kill: Dashel Stonefist L26-26 normal @ Stormwind City 74.3,59.2
- chain: preQuestSingle=[1246] nextQuestInChain=1247

## 4738 In Search of Menara Voidrender  [ql 31 req 31] xp=630 CLASS:256
- start: Demisette Cloyce(npc 461) @ Stormwind City 39.2,85.0
- end: Menara Voidrender @ The Barrens 62.5,35.5
- obj: Speak with Menara Voidrender in the Barrens.
- chain: nextQuestInChain=1796 exclusiveTo=[4736, 4737, 4739] breadcrumbForQuestId=1796

## 690 Malin's Request  [ql 32 req 30] xp=1950 
- start: Archmage Malin(npc 2708) @ Stormwind City 50.5,87.5
- end: Skuerto @ Arathi Highlands 46.6,47.0
- obj: Find Skuerto at Refuge Pointe in the Arathi Highlands.
- chain: nextQuestInChain=691 breadcrumbForQuestId=691

## 92456 A Green Sample  [ql 33 req 24] xp=None DUNGEON
- start: Shylamiir(npc 5502) @ Stormwind City 31.5,62.6
- end: Shylamiir @ Stormwind City 31.5,62.6
- obj: Collect a Fel Infused Blossom from the City of Dalaran for Shylamiir in Stormwind City.
  - loot:Fel Infused Blossom: object Fel Plant @ ?

## 92489 Power Overwhelming  [ql 33 req 24] xp=None DUNGEON ELITE
- start: High Sorcerer Andromath(npc 5694) @ Stormwind City 48.7,87.6
- end: High Sorcerer Andromath @ Stormwind City 48.7,87.6
- obj: Slay the Mana Elemental in the City of Dalaran for High Sorcerer Andromath in Stormwind City.
  - kill: Arcanic Enigma LNone-None elite @ Alterac Mountains 21.2,63.2

## 1248 The Missing Diplomat  [ql 33 req 28] xp=660 
- start: Elling Trias(npc 482) @ Stormwind City 66.0,74.1
- end: Mikhail @ Wetlands 10.6,60.8
- obj: Speak to Mikhail in the Wetlands.
- chain: preQuestSingle=[1247] nextQuestInChain=1249

## 1249 The Missing Diplomat  [ql 33 req 28] xp=1300 
- start: Mikhail(npc 4963) @ Wetlands 10.6,60.8
- end: Mikhail @ Wetlands 10.6,60.8
- obj: Subdue Tapoke Jahn before he escapes, and then return to Mikhail in Menethil.
  - kill: Tapoke "Slim" Jahn L34-34 normal @ Wetlands 10.5,60.3
- chain: preQuestSingle=[1248] nextQuestInChain=1250

## 1250 The Missing Diplomat  [ql 33 req 28] xp=265 
- start: Tapoke "Slim" Jahn(npc 4962) @ Wetlands 10.5,60.3
- end: Mikhail @ Wetlands 10.6,60.8
- obj: Speak to Mikhail in the Wetlands.
- chain: preQuestSingle=[1249] nextQuestInChain=1264

## 1264 The Missing Diplomat  [ql 33 req 28] xp=1300 
- start: Mikhail(npc 4963) @ Wetlands 10.6,60.8
- end: Commander Samaul @ Dustwallow Marsh 68.0,48.7
- obj: Find Commander Samaul in Dustwallow Marsh.
- chain: preQuestSingle=[1250] nextQuestInChain=1265

## 79535 Basilisks: Should Petrification be Feared?  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Research Notes(object 421526) @ Stranglethorn Vale 41.5,50.8
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Basilisks: Should Petrification be Feared?: object Research Notes @ Stranglethorn Vale 41.5,50.8

## 79947 Geomancy: The Stone-Cold Truth  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Scrolls(object 423895) @ Thousand Needles 34.5,40.1
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Geomancy: The Stone-Cold Truth: object Scrolls @ Thousand Needles 34.5,40.1

## 79948 Defensive Magics 101  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Manual(object 423896) @ Alterac Mountains 48.5,57.7
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Defensive Magics 101: object Manual @ Alterac Mountains 48.5,57.7

## 79949 A Web of Lies: Debunking Myths and Legends  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Scrolls(object 423897) @ Arathi Highlands 73.6,65.2
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:A Web of Lies: Debunking Myths and Legends: object Scrolls @ Arathi Highlands 73.6,65.2

## 79950 Demons and You  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Mysterious Book(object 423898) @ Desolace 55.0,26.2
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Demons and You: object Mysterious Book @ Desolace 55.0,26.2

## 79951 Mummies: A Guide to the Unsavory Undead  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Scrolls(object 423899) @ Badlands 56.7,39.9
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Mummies: A Guide to the Unsavory Undead: object Scrolls @ Badlands 56.7,39.9

## 79952 RwlRwlRwlRwl!  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Waterlogged Book(object 423900) @ Dustwallow Marsh 57.2,20.8
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:RwlRwlRwlRwl!: object Waterlogged Book @ Dustwallow Marsh 57.2,20.8

## 79953 A Ludite's Guide to Caring for Your Demonic Pet  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 423901) @ Swamp Of Sorrows 61.5,22.5
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5

## 79536 Greater Friend of the Library  [ql 35 req 20] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
- chain: preQuestSingle=[78150]

## 1265 The Missing Diplomat  [ql 35 req 28] xp=275 
- start: Commander Samaul(npc 4964) @ Dustwallow Marsh 68.0,48.7
- end: Archmage Tervosh @ Dustwallow Marsh 66.4,49.3
- obj: Search Sentry Point for any sign of Private Hendel.
- chain: preQuestSingle=[1264] nextQuestInChain=1266

## 1301 James Hyal  [ql 35 req 30] xp=690 
- start: Connor Rivers(npc 5081) @ Stormwind City 51.1,95.5
- end: Vincent Hyal @ Wetlands 10.8,60.4
- obj: Speak with Vincent Hyal in Menethil Harbor.
- chain: nextQuestInChain=1302 breadcrumbForQuestId=1302

## 4968 Knowledge of the Orb of Orahil  [ql 35 req 35] xp=1350 CLASS:256
- start: Demisette Cloyce(npc 461) @ Stormwind City 39.2,85.0
- end: Menara Voidrender @ The Barrens 62.5,35.5
- obj: Speak to Menara Voidrender in the Barrens.
- chain: nextQuestInChain=1799 exclusiveTo=[4965, 4967, 4969] breadcrumbForQuestId=1799

## 1266 The Missing Diplomat  [ql 36 req 28] xp=700 
- start: Archmage Tervosh(npc 4967) @ Dustwallow Marsh 66.4,49.3
- end: Private Hendel @ Dustwallow Marsh 45.2,24.6
- obj: Find Private Hendel in Dustwallow Marsh.
- chain: preQuestSingle=[1265] nextQuestInChain=1324

## 1271 Feast at the Blue Recluse  [ql 37 req 30] xp=None 
- start: Angus Stern(npc 1141) @ Stormwind City 51.8,93.6
- end: Angus Stern @ Stormwind City 51.8,93.6
- chain: preQuestSingle=[1222]

## 538 Southshore  [ql 38 req 20] xp=710 
- start: Milton Sheaf(npc 1440) @ Stormwind City 77.1,30.2
- end: Loremaster Dibbs @ Hillsbrad Foothills 50.6,57.1
- obj: Speak with Loremaster Dibbs in Southshore.
- chain: preQuestSingle=[337] nextQuestInChain=540

## 540 Preserving Knowledge  [ql 38 req 20] xp=3550 ELITE
- start: Loremaster Dibbs(npc 2277) @ Hillsbrad Foothills 50.6,57.1
- end: Loremaster Dibbs @ Hillsbrad Foothills 50.6,57.1
- obj: Bring 5 Recovered Tomes and the Worn Leather Book containing The Arm of Gri'lek to Loremaster Dibbs in Southshore.
  - drop:Recovered Tome: Crushridge Ogre L34-35 normal @ Alterac Mountains 50.0,45.0
  - drop:Recovered Tome: Crushridge Brute L35-36 normal @ Alterac Mountains 49.1,45.4
  - drop:Recovered Tome: Crushridge Mauler L36-37 elite @ Alterac Mountains 42.6,46.0
  - drop:Recovered Tome: Crushridge Mage L37-38 elite @ Alterac Mountains 41.4,45.2
  - drop:Recovered Tome: Crushridge Enforcer L38-39 elite @ Alterac Mountains 38.4,53.0
  - drop:Recovered Tome: Crushridge Warmonger L39-40 elite @ Alterac Mountains 36.7,54.1
  - drop:Recovered Tome: Crushridge Plunderer L36-37 elite @ Alterac Mountains 37.2,54.4
  - loot:Worn Leather Book: object Weathered Bookcase @ Alterac Mountains 38.4,46.4
- chain: preQuestSingle=[538] nextQuestInChain=542

## 542 Return to Milton  [ql 38 req 20] xp=3550 
- start: Loremaster Dibbs(npc 2277) @ Hillsbrad Foothills 50.6,57.1
- end: Milton Sheaf @ Stormwind City 77.1,30.2
- obj: Bring the Tomes of Alterac to Milton Sheaf in Stormwind.
- chain: preQuestSingle=[540]

## 1267 The Missing Diplomat  [ql 38 req 28] xp=4300 
- start: Lady Jaina Proudmoore(npc 4968) @ Dustwallow Marsh 66.3,49.0
- end: Lady Jaina Proudmoore @ Dustwallow Marsh 66.3,49.0
- obj: Speak to Jaina Proudmore in Dustwallow Swamp.
- chain: preQuestSingle=[1324]

## 1324 The Missing Diplomat  [ql 38 req 28] xp=2150 
- start: Private Hendel(npc 4966) @ Dustwallow Marsh 45.2,24.6
- end: Archmage Tervosh @ Dustwallow Marsh 66.4,49.3
- obj: Defeat Private Hendel in Dustwallow Marsh.
  - kill: Private Hendel L35-35 normal @ Dustwallow Marsh 45.2,24.6
- chain: preQuestSingle=[1266] nextQuestInChain=1267

## 1947 Journey to the Marsh  [ql 38 req 30] xp=285 CLASS:128
- start: Ursyn Ghull(npc 3048) @ Thunder Bluff 25.7,14.2; Anastasia Hartwell(npc 4568) @ Undercity 85.1,10.0; Deino(npc 5885) @ Orgrimmar 38.5,86.1; Bink(npc 5144) @ Ironforge 27.2,8.3; Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Speak with Tabetha.

## 1260 Morgan Stern  [ql 38 req 33] xp=710 
- start: Angus Stern(npc 1141) @ Stormwind City 51.8,93.6
- end: Morgan Stern @ Dustwallow Marsh 66.3,45.5
- obj: Speak with Morgan Stern in Theramore.
- chain: nextQuestInChain=1204 breadcrumbForQuestId=1204

## 6141 Brother Anton  [ql 39 req 34] xp=300 
- start: Brother Crowley(npc 12336) @ Stormwind City 52.6,43.2
- end: Brother Anton @ Desolace 66.5,7.9
- obj: Speak with Brother Anton in Desolace.
- chain: nextQuestInChain=261 breadcrumbForQuestId=261

## 543 The Perenolde Tiara  [ql 40 req 30] xp=4700 ELITE
- start: Count Remington Ridgewell(npc 2285) @ Stormwind City 76.9,47.8
- end: Count Remington Ridgewell @ Stormwind City 76.9,47.8
- obj: Bring the Perenolde Tiara to Remington Ridgewell in Stormwind.
  - drop:Perenolde Tiara: Grel'borg the Miser L39-39 elite @ Alterac Mountains 35.6,54.4

## 212 A Meal Served Cold  [ql 40 req 35] xp=3900 
- start: Angus Stern(npc 1141) @ Stormwind City 51.8,93.6
- end: Angus Stern @ Stormwind City 51.8,93.6
- obj: Kill a Cold Eye Basilisk, get a Chilled Basilisk Haunch, and return it to Angus Stern in the Blue Recluse.
  - drop:Chilled Basilisk Haunch: Cold Eye Basilisk L39-40 normal @ Stranglethorn Vale 32.6,40.5

## 1953 Return to the Marsh  [ql 40 req 35] xp=315 CLASS:128
- start: Ursyn Ghull(npc 3048) @ Thunder Bluff 25.7,14.2; Anastasia Hartwell(npc 4568) @ Undercity 85.1,10.0; Deino(npc 5885) @ Orgrimmar 38.5,86.1; Bink(npc 5144) @ Ironforge 27.2,8.3; Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Speak with Tabetha.
- chain: nextQuestInChain=1954 breadcrumbForQuestId=1954

## 79940 A Lost Brother  [ql 40 req 35] xp=2350 CLASS:2 RACE:5
- start: Katherine the Pure(npc 5492) @ Stormwind City 48.5,49.1
- end: Katherine the Pure @ Stormwind City 48.5,49.1
- obj: Speak with Katherine the Pure and learn more about the broken hammer.
- chain: preQuestSingle=[79939]

## 79946 A Brother In Need  [ql 40 req 35] xp=None CLASS:2 RACE:5
- start: Katherine the Pure(npc 5492) @ Stormwind City 48.5,49.1
- end: Aeonas @ ?
- obj: Speak with Katherine to learn more about Aeonas, and then find him in the Scarlet Monastery.
- chain: preQuestSingle=[79945]

## 96438 Battle at the Mannoroc Coven  [ql 40 req 35] xp=2350 CLASS:2
- start: Katherine the Pure(npc 5492) @ Stormwind City 48.5,49.1
- end: Broken Warhammer @ Desolace 52.7,84.8
- obj: Investigate the battle at the Mannoroc Coven in Desolace.

## 1661 The Tome of Nobility  [ql 40 req 40] xp=None CLASS:2 RACE:5
- start: Duthorian Rall(npc 6171) @ Stormwind City 50.5,47.5
- end: Duthorian Rall @ Stormwind City 50.5,47.5
- obj: Speak to Duthorian Rall in Stormwind.
- chain: breadcrumbs=[4485, 4486]

## 2758 The Origins of Smithing  [ql 40 req 40] xp=3150 PROF
- start: Hank the Hammer(npc 7798) @ Stormwind City 62.9,36.8
- end: Hank the Hammer @ Stormwind City 62.9,36.8
- obj: Bring six Golden Scale Bracers to Hank the Hammer in Stormwind.
- chain: nextQuestInChain=2759 exclusiveTo=[80241]

## 2759 In Search of Galvan  [ql 40 req 40] xp=1550 PROF
- start: Hank the Hammer(npc 7798) @ Stormwind City 62.9,36.8
- end: McGavan @ Stranglethorn Vale 28.9,75.4
- obj: Speak with McGavan in Booty Bay.
- chain: preQuestSingle=[2758] nextQuestInChain=2760

## 4488 Summon Felsteed  [ql 40 req 40] xp=315 CLASS:256
- start: Demisette Cloyce(npc 461) @ Stormwind City 39.2,85.0
- end: Strahad Farsan @ The Barrens 62.6,35.5
- obj: Speak to Strahad Farsan in Ratchet.
- chain: nextQuestInChain=4490 exclusiveTo=[3631, 4487, 4489]

## 80241 The Origins of Smithing  [ql 40 req 40] xp=None 
- start: Hank the Hammer(npc 7798) @ Stormwind City 62.9,36.8
- end: Hank the Hammer @ Stormwind City 62.9,36.8
- obj: Bring six Golden Scale Bracers to Hank the Hammer in Stormwind.
- chain: exclusiveTo=[2758]

## 1363 Mazen's Behest  [ql 41 req 37] xp=330 
- start: Mazen Mac'Nadir(npc 338) @ Stormwind City 51.8,74.2
- end: Acolyte Dellis @ Stormwind City 51.4,73.8
- obj: Speak with Acolyte Dellis in Stormwind.
- chain: nextQuestInChain=1364

## 1364 Mazen's Behest  [ql 41 req 37] xp=3300 
- start: Acolyte Dellis(npc 5386) @ Stormwind City 51.4,73.8
- end: Watcher Mahar Ba @ Blasted Lands 67.7,19.2
- obj: Retrieve Khadgar's Essays on Dimensional Convergence and deliver them to Watcher Mahar Ba in Nethergarde Keep.
  - drop:Khadgar's Essays on Dimensional Convergence: Swampwalker L38-39 normal @ Swamp Of Sorrows 27.7,37.0
  - drop:Khadgar's Essays on Dimensional Convergence: Swampwalker Elder L39-40 normal @ Swamp Of Sorrows 11.5,32.4
  - drop:Khadgar's Essays on Dimensional Convergence: Tangled Horror L40-41 normal @ Swamp Of Sorrows 58.4,47.1
  - drop:Khadgar's Essays on Dimensional Convergence: Mire Lord L42-42 normal @ Swamp Of Sorrows 5.5,31.4
- chain: preQuestSingle=[1363]

## 3636 Bring the Light  [ql 42 req 39] xp=4300 DUNGEON ELITE
- start: Archbishop Benedictus(npc 1284) @ Stormwind City 50.3,45.5
- end: Archbishop Benedictus @ Stormwind City 50.3,45.5
- obj: Archbishop Bendictus wants you to slay Amnennar the Coldbringer in Razorfen Downs.
  - kill: Amnennar the Coldbringer L41-41 elite @ ?

## 1448 In Search of The Temple  [ql 43 req 38] xp=3600 
- start: Brohann Caskbelly(npc 5384) @ Stormwind City 69.5,40.4
- end: Brohann Caskbelly @ Stormwind City 69.5,40.4
- obj: Brohann Caskbelly in Stormwind wants you to search for the Temple of Atal'Hakkar.
- chain: nextQuestInChain=1449

## 1449 To The Hinterlands  [ql 43 req 38] xp=1800 
- start: Brohann Caskbelly(npc 5384) @ Stormwind City 69.5,40.4
- end: Falstad Wildhammer @ The Hinterlands 11.8,46.8
- obj: Speak with High Thane Falstad Wildhammer at Aerie Peak in the Hinterlands.
- chain: preQuestSingle=[1448] nextQuestInChain=1450

## 81947 Sanguine Sorcery  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441247) @ Swamp Of Sorrows 70.0,51.0
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Sanguine Sorcery: object Book @ Swamp Of Sorrows 70.0,51.0

## 81949 Legends of the Tidesages  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441248) @ Tanaris 72.7,47.8
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Legends of the Tidesages: object Book @ Tanaris 72.7,47.8

## 81951 The Liminal and the Arcane  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441249) @ Feralas 50.6,15.7
- end: 
  - loot:The Liminal and the Arcane: object Book @ Feralas 50.6,15.7

## 81952 Everyday Etiquette  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441250) @ Azshara 20.7,62.0
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Everyday Etiquette: object Book @ Azshara 20.7,62.0

## 81953 Stonewrought Design  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441251) @ Burning Steppes 29.0,28.9
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Stonewrought Design: object Book @ Burning Steppes 29.0,28.9

## 81954 Venomous Journeys  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441252) @ The Hinterlands 36.0,72.8
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Venomous Journeys: object Book @ The Hinterlands 36.0,72.8

## 81955 A Mind of Metal  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441253) @ Searing Gorge 37.8,49.5
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:A Mind of Metal: object Book @ Searing Gorge 37.8,49.5

## 81956 Conjurer's Codex  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441254) @ Blasted Lands 55.4,32.3
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Conjurer's Codex: object Book @ Blasted Lands 55.4,32.3

## 82208 Greater Friend of the Library  [ql 45 req 35] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
- obj: You will need to hand in 25 books to complete this quest, however you can hand 1 in at any time.
- chain: preQuestSingle=[79536]

## 1477 Vital Supplies  [ql 45 req 40] xp=970 
- start: High Sorcerer Andromath(npc 5694) @ Stormwind City 48.7,87.6
- end: Watchmaster Sorigal @ Duskwood 75.8,46.2
- obj: Speak with Watchmaster Sorigal.
- chain: nextQuestInChain=1395 breadcrumbForQuestId=1395

## 82084 A Lesson in Literacy  [ql 45 req 42] xp=3900 CLASS:128 ELITE
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
- obj: Track down and collect the spellbook materials requested by the librarian.
  - drop:Pristine Owlbeast Quill: Vicious Owlbeast L42-43 normal @ The Hinterlands 30.3,57.3
  - drop:Pristine Owlbeast Quill: Primitive Owlbeast L44-45 normal @ The Hinterlands 42.4,53.2
  - drop:Pristine Owlbeast Quill: Savage Owlbeast L46-47 normal @ The Hinterlands 58.0,50.4
  - drop:Zukk'ash Resin: Zukk'ash Stinger L45-46 normal @ Feralas 75.9,63.8
  - drop:Zukk'ash Resin: Zukk'ash Wasp L44-45 normal @ Feralas 74.4,62.5
  - drop:Zukk'ash Resin: Zukk'ash Worker L44-45 normal @ Feralas 74.8,60.9
  - drop:Zukk'ash Resin: Zukk'ash Tunneler L45-46 normal @ Feralas 75.9,63.9
  - drop:Farraki Papyrus: Zul'Farrak Zombie L43-44 elite @ ?

## 2861 Tabetha's Task  [ql 46 req 40] xp=405 DUNGEON
- start: Anastasia Hartwell(npc 4568) @ Undercity 85.1,10.0; Bink(npc 5144) @ Ironforge 27.2,8.3; Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Deino(npc 5885) @ Orgrimmar 38.5,86.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Speak with Tabetha in Dustwallow Marsh.
- chain: nextQuestInChain=2846 breadcrumbForQuestId=2846

## 3630 Gnome Engineering  [ql 47 req 30] xp=420 PROF
- start: Lilliam Sparkspindle(npc 5518) @ Stormwind City 62.1,30.3
- end: Tinkmaster Overspark @ Ironforge 69.5,50.3
- obj: If you wish to learn more about Gnome Engineering, take the Manual of Engineering Disciplines to Tinkmaster Overspark in Ironforge.
- chain: nextQuestInChain=3640 exclusiveTo=[3632, 3634, 3635, 3637, 3638, 3642]

## 4181 Goblin Engineering  [ql 47 req 30] xp=420 PROF
- start: Lilliam Sparkspindle(npc 5518) @ Stormwind City 62.1,30.3
- end: Nixx Sprocketspring @ Tanaris 52.5,27.3
- obj: If you wish to learn more about Goblin Engineering, take the Manual of Engineering Disciplines to Nixx Sprocketspring in Gadgetzan.
- chain: nextQuestInChain=3638 exclusiveTo=[3526, 3629, 3633, 3640, 3642]

## 1475 Into The Temple of Atal'Hakkar  [ql 50 req 41] xp=7100 DUNGEON
- start: Brohann Caskbelly(npc 5384) @ Stormwind City 69.5,40.4
- end: Brohann Caskbelly @ Stormwind City 69.5,40.4
- obj: Gather 10 Atal'ai Tablets for Brohann Caskbelly in Stormwind.
  - loot:Atal'ai Tablet: object Atal'ai Tablet @ Swamp Of Sorrows 74.8,47.2
- chain: preQuestSingle=[1469]

## 81762 Some Good News  [ql 50 req 45] xp=2350 CLASS:2
- start: Aeonas the Vindicated(npc 218160) @ Stormwind City 48.6,49.1
- end: Katherine the Pure @ Stormwind City 48.5,49.1
- obj: Speak with Katherine the Pure at the Cathedral of Light in Stormwind.

## 81764 The Mysterious Merchant  [ql 50 req 45] xp=4700 CLASS:2
- start: Katherine the Pure(npc 5492) @ Stormwind City 48.5,49.1
- end: Elrick @ Dustwallow Marsh 66.5,45.4
- obj: Travel to Theramore and find the mysterious merchant.

## 3787 Jonespyre's Request  [ql 50 req 47] xp=1200 
- start: Tannysa(npc 5566) @ Stormwind City 54.3,84.1
- end: Quintis Jonespyre @ Feralas 32.5,43.8
- obj: Speak with Quintis Jonespyre in Feathermoon Stronghold.
- chain: preQuestSingle=[3781] nextQuestInChain=3791 exclusiveTo=[3788] breadcrumbForQuestId=3791

## 3789 Assisting Arch Druid Staghelm  [ql 50 req 47] xp=470 
- start: Innkeeper Allison(npc 6740) @ Stormwind City 60.4,75.3
- end: Arch Druid Fandral Staghelm @ Darnassus 34.8,9.3
- obj: Speak with Arch Druid Fandral Staghelm in Darnassus.
- chain: nextQuestInChain=3764 exclusiveTo=[3763, 3790] breadcrumbForQuestId=3764

## 5066 A Call to Arms: The Plaguelands!  [ql 50 req 50] xp=470 
- start: Crier Goodman(npc 2198) @ Stormwind City 56.4,74.1
- end: Commander Ashlam Valorfist @ Western Plaguelands 42.7,84.0
- obj: Seek out Commander Ashlam Valorfist. His base camp is located at Chillwind Camp, north of the Alterac Mountains.
- chain: nextQuestInChain=5092 exclusiveTo=[5090, 5091] breadcrumbForQuestId=5092

## 8417 A Troubled Spirit  [ql 50 req 50] xp=510 CLASS:1
- start: Torm Ragetotem(npc 3041) @ Thunder Bluff 57.2,87.4; Sorek(npc 3354) @ Orgrimmar 80.4,32.4; Christoph Walker(npc 4593) @ Undercity 46.9,15.2; Kelv Sternhammer(npc 5113) @ Ironforge 70.3,90.7; Wu Shen(npc 5479) @ Stormwind City 80.5,59.9; Darnath Bladesinger(npc 7315) @ Darnassus 58.9,35.4
- end: Fallen Hero of the Horde @ Swamp Of Sorrows 34.3,66.1
- obj: Speak with the Fallen Hero of the Horde at the entrance to the Blasted Lands.
- chain: nextQuestInChain=8423 breadcrumbForQuestId=8423

## 5048 Good Natured Emma  [ql 52 req 50] xp=5100 
- start: Royal Factor Bathrilor(npc 10782) @ Stormwind City 57.2,48.1
- end: Ol' Emma @ Stormwind City 60.2,57.0
- obj: Find Ol' Emma in Stormwind and see if she is in fact Emma Felstone. If she is, then perhaps she'd like the package Janice Felstone made for her.
- chain: preQuestSingle=[5022] nextQuestInChain=5050

## 5050 Good Luck Charm  [ql 52 req 50] xp=2550 
- start: Ol' Emma(npc 3520) @ Stormwind City 60.2,57.0; Jeremiah Payson(npc 8403) @ Undercity 67.6,44.2
- end: Janice Felstone @ Western Plaguelands 38.4,54.0
- obj: Return to Janice Felstone in Western Plaguelands her Good Luck Half-Charm.
- chain: preQuestSingle=[5048, 5049] nextQuestInChain=5051

## 8151 The Hunter's Charm  [ql 52 req 50] xp=510 CLASS:4
- start: Holt Thunderhorn(npc 3039) @ Thunder Bluff 57.3,89.8; Ormak Grimshot(npc 3352) @ Orgrimmar 66.0,18.5; Dorion(npc 4205) @ Darnassus 42.2,7.3; Olmin Burningbeard(npc 5116) @ Ironforge 70.9,83.6; Ulfir Ironbeard(npc 5516) @ Stormwind City 67.6,35.8
- end: Ogtinc @ Azshara 42.4,42.6
- obj: Speak to Ogtinc in Azshara.
- chain: nextQuestInChain=8153

## 8233 A Simple Request  [ql 52 req 50] xp=510 CLASS:8
- start: Osborne the Night Man(npc 918) @ Stormwind City 77.4,65.3; Ormok(npc 3328) @ Orgrimmar 43.9,54.6; Syurna(npc 4163) @ Darnassus 37.0,21.9; Miles Dexter(npc 4583) @ Undercity 85.2,71.6; Hulfdan Blackbeard(npc 5165) @ Ironforge 52.0,14.8; Fenthwick(npc 5167) @ Ironforge 51.5,15.3
- end: Lord Jorach Ravenholdt @ Alterac Mountains 86.0,78.9
- obj: Speak with Lord Jorach Ravenholdt in Ravenholdt Manor.
- chain: nextQuestInChain=8234 breadcrumbForQuestId=8234

## 8250 Magecraft  [ql 52 req 50] xp=510 CLASS:128
- start: Maginor Dumas(npc 331) @ Stormwind City 49.2,87.8; Archmage Shymm(npc 3047) @ Thunder Bluff 22.8,14.5; Pierce Shackleton(npc 4567) @ Undercity 85.5,13.5; Uthel'nay(npc 7311) @ Orgrimmar 39.2,86.3; Dink(npc 7312) @ Ironforge 27.2,8.6
- end: Sanath Lim-yo @ Azshara 28.1,50.1
- obj: Seek out Sanath Lim-yo and gain passage to see Archmage Xylem.

## 8254 Cenarion Aid  [ql 52 req 50] xp=510 CLASS:16
- start: Malakai Cross(npc 3045) @ Thunder Bluff 24.6,22.6; Brother Joshua(npc 5489) @ Stormwind City 49.5,45.2; Ur'kyo(npc 6018) @ Orgrimmar 35.6,87.8; High Priest Rohan(npc 11406) @ Ironforge 24.7,8.2
- end: Ogtinc @ Azshara 42.4,42.6
- obj: Seek out Ogtinc in Azshara.
- chain: nextQuestInChain=8255

## 8415 Chillwind Point  [ql 52 req 50] xp=510 CLASS:2 RACE:5
- start: Lord Grayson Shadowbreaker(npc 928) @ Stormwind City 48.4,50.2; Brandur Ironhammer(npc 5149) @ Ironforge 23.1,6.1
- end: Commander Ashlam Valorfist @ Western Plaguelands 42.7,84.0
- obj: Speak to Commander Ashlam Valorfist at Chillwind Camp.
- chain: nextQuestInChain=8414 breadcrumbForQuestId=8414

## 8419 An Imp's Request  [ql 52 req 50] xp=3800 CLASS:256
- start: Demisette Cloyce(npc 461) @ Stormwind City 39.2,85.0; Zevrost(npc 3326) @ Orgrimmar 48.5,45.4; Kaal Soulreaper(npc 4563) @ Undercity 86.2,15.9; Briarthorn(npc 5172) @ Ironforge 50.4,5.7
- end: Impsy @ Felwood 41.4,45.0
- obj: Bring a piece of felcloth to Impsy in Felwood.
  - drop:Felcloth: Felhunter L60-60 normal @ ?
  - drop:Felcloth: Felguard Sentry L54-55 normal @ Blasted Lands 58.5,51.2
  - drop:Felcloth: Legashi Satyr L51-52 normal @ Azshara 61.4,20.9
  - drop:Felcloth: Legashi Rogue L51-53 normal @ Azshara 61.1,20.5
  - drop:Felcloth: Legashi Hellcaller L52-53 normal @ Azshara 61.0,20.1
  - drop:Felcloth: Master Feardred L52-52 rare @ Azshara 63.1,22.0
  - drop:Felcloth: Jadefire Rogue L50-51 normal @ Felwood 36.5,67.2
  - drop:Felcloth: Jadefire Trickster L52-53 normal @ Felwood 42.5,19.3
- chain: nextQuestInChain=8421 exclusiveTo=[8420]

## 9063 Torwa Pathfinder  [ql 52 req 50] xp=510 CLASS:1024
- start: Turak Runetotem(npc 3033) @ Thunder Bluff 76.5,27.2; Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4; Theridran(npc 5505) @ Stormwind City 36.1,64.4; Loganaar(npc 12042) @ Moonglade 52.5,40.6
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Speak with Torwa Pathfinder in Un'Goro Crater.
- chain: nextQuestInChain=9052 breadcrumbForQuestId=9052

## 96476 In Search of Aeonas  [ql 53 req 45] xp=2650 CLASS:2
- start: Katherine the Pure(npc 5492) @ Stormwind City 48.5,49.1
- end: Aeonas the Vindicated @ Felwood 45.1,52.1
- obj: Search for signs of Aeonas the Vindicated at the Emerald Sanctuary in Felwood.

## 95194 Our Man in Theramore  [ql 53 req 48] xp=1300 
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Sully McCleary @ Dustwallow Marsh 66.2,45.1
- obj: Seek out the SI:7 agent stationed on Theramore Isle.
- chain: nextQuestInChain=95196

## 95264 Shaw Needs To Know  [ql 53 req 48] xp=1300 
- start: Sully McCleary(npc 260271) @ Dustwallow Marsh 63.5,42.3
- end: Master Mathias Shaw @ Stormwind City 78.3,70.7
- obj: Bring the news to Matthias Shaw in Stormwind.
- chain: preQuestSingle=[95263]

## 96377 State Secrets  [ql 53 req 48] xp=None DUNGEON
- start: Renzik "The Shiv"(npc 6946) @ Stormwind City 78.3,71.1
- end: Renzik "The Shiv" @ Stormwind City 78.3,71.1
- chain: exclusiveTo=[96376, 96379]

## 4185 The True Masters  [ql 54 req 48] xp=540 
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Speak with Highlord Bolvar Fordragon after speaking with Lady Katrana Prestor.
  - kill: Lady Katrana Prestor L62-62 normal @ Stormwind City 80.1,38.2
- chain: preQuestSingle=[4184] nextQuestInChain=4186

## 4186 The True Masters  [ql 54 req 48] xp=5450 
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Magistrate Solomon @ Redridge Mountains 24.9,44.5
- obj: Take Bolvar's Decree to Magistrate Solomon in Lakeshire.
- obj: 
- chain: preQuestSingle=[4185] nextQuestInChain=4223

## 1015 The New Frontier  [ql 55 req 54] xp=560 
- start: Crier Goodman(npc 2198) @ Stormwind City 56.4,74.1
- end: Arch Druid Fandral Staghelm @ Darnassus 34.8,9.3
- obj: Speak with Arch Druid Fandral Staghelm at the Cenarion Enclave of Darnassus about the Cenarion Circle's call to explore the frontiers of Kalimdor.
- chain: nextQuestInChain=6761 exclusiveTo=[1047, 1019]

## 7494 Feathermoon Stronghold  [ql 57 req 54] xp=1500 DUNGEON
- start: Crier Goodman(npc 2198) @ Stormwind City 56.4,74.1; Courier Hammerfall(npc 10877) @ Ironforge 55.9,81.4; Herald Moonstalker(npc 10878) @ Darnassus 47.8,82.0
- end: Latronicus Moonspear @ Feralas 30.4,46.2
- obj: Speak with Latronicus Moonspear at the Feathermoon Stronghold in Feralas.
- chain: nextQuestInChain=7488 breadcrumbForQuestId=7488

## 84394 Greater Friend of the Library  [ql 58 req 50] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9

## 7562 Mor'zul Bloodbringer  [ql 58 req 60] xp=620 CLASS:256
- start: Spackle Thornberry(npc 5520) @ Stormwind City 39.5,84.5; Kurgul(npc 5815) @ Orgrimmar 47.5,46.7; Jubahl Corpseseeker(npc 6382) @ Ironforge 52.7,6.1; Greshka(npc 12807) @ Swamp Of Sorrows 48.6,55.3
- end: Mor'zul Bloodbringer @ Burning Steppes 12.7,31.6
- obj: Speak with Mor'zul Bloodbringer in the Burning Steppes.
- chain: nextQuestInChain=7563 breadcrumbForQuestId=7563

## 96676 Unsealing Blackthorne Pact  [ql 59 req 54] xp=8050 
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Johun "Punchy" Dillas @ Mount Hyjal 43.9,37.8
- obj: Bring the Alliance Equipment to Johun "Punchy" Dillas in Hyjal.
- chain: preQuestSingle=[96529]

## 8646 Hammershout the Elder  [ql 60 req 1] xp=None 
- start: Elder Hammershout(npc 15562) @ Stormwind City 36.3,66.1
- end: Elder Hammershout @ Stormwind City 36.3,66.1

## 8796 The Alliance Needs Your Help!  [ql 60 req 1] xp=9950 
- start: Master Sergeant Maclure(npc 15708) @ Stormwind City 61.5,70.6
- end: Field Marshal Snowfall @ Ironforge 61.3,74.2
- obj: Speak with Field Marshal Snowfall in Ironforge's Military Ward.
- chain: exclusiveTo=[8795, 8797]

## 8811 One Commendation Signet  [ql 60 req 1] xp=None REPEAT
- start: Darnassus Commendation Officer(npc 15731) @ Ironforge 61.2,69.4; Officer Maloof(npc 15766) @ Stormwind City 62.4,74.5
- end: Officer Maloof @ Stormwind City 62.4,74.5
- chain: nextQuestInChain=8830

## 8819 Ten Commendation Signets  [ql 60 req 1] xp=None REPEAT
- start: Darnassus Commendation Officer(npc 15731) @ Ironforge 61.2,69.4; Officer Maloof(npc 15766) @ Stormwind City 62.4,74.5
- end: Officer Maloof @ Stormwind City 62.4,74.5
- chain: nextQuestInChain=8831

## 8830 One Commendation Signet  [ql 60 req 1] xp=None REPEAT
- start: Officer Maloof(npc 15766) @ Stormwind City 62.4,74.5
- end: Officer Maloof @ Stormwind City 62.4,74.5
- chain: preQuestSingle=[8811]

## 8831 Ten Commendation Signets  [ql 60 req 1] xp=None REPEAT
- start: Officer Maloof(npc 15766) @ Stormwind City 62.4,74.5
- end: Officer Maloof @ Stormwind City 62.4,74.5
- chain: preQuestSingle=[8819]

## 8870 The Lunar Festival  [ql 60 req 1] xp=None 
- start: Lunar Festival Emissary(npc 15892) @ Stormwind City 61.7,75.7
- end: Lunar Festival Harbinger @ Undercity 65.6,36.0
- obj: Talk to the Lunar Festival Harbinger in the Mystic Ward of Ironforge. You can also talk to Lunar Festival Harbingers in other capital cities.
- chain: nextQuestInChain=8867 exclusiveTo=[8871, 8872] breadcrumbForQuestId=8867

## 8897 Dearest Colara,  [ql 60 req 1] xp=None 
- start: Lieutenant Jocryn Heldric(npc 16005) @ Stormwind City 63.8,70.5
- end: Colara Dean @ Stormwind City 61.7,75.5
- obj: Deliver Lieutenant Heldric's Carefully Penned Note to Colara Dean outside the bank in Stormwind.
- chain: nextQuestInChain=8903 exclusiveTo=[8898, 8899] breadcrumbForQuestId=8903

## 8903 Dangerous Love  [ql 60 req 1] xp=None 
- start: Aristan Mottar(npc 16105) @ Stormwind City 61.9,75.0
- end: Aristan Mottar @ Stormwind City 61.9,75.0
- obj: Get a Stormwind Guard's Card and return it to Aristan Mottar in Stormwind.
- chain: nextQuestInChain=9024 breadcrumbs=[8897, 8898, 8899]

## 9024 Aristan's Hunch  [ql 60 req 1] xp=None 
- start: Aristan Mottar(npc 16105) @ Stormwind City 61.9,75.0
- end: Morgan Pestle @ Stormwind City 63.2,74.4
- obj: Bring 1 Cologne Bottle and 1 Perfume Bottle to Morgan Pestle in the Trade District of Stormwind.
- chain: preQuestSingle=[8903] nextQuestInChain=9025

## 9025 Morgan's Discovery  [ql 60 req 1] xp=None 
- start: Morgan Pestle(npc 279) @ Stormwind City 63.2,74.4
- end: Aristan Mottar @ Stormwind City 61.9,75.0
- obj: Return to Aristan Mottar outside the bank in Stormwind's Trade District.
- chain: preQuestSingle=[9024] nextQuestInChain=9026

## 9026 Tracing the Source  [ql 60 req 1] xp=None 
- start: Aristan Mottar(npc 16105) @ Stormwind City 61.9,75.0
- end: Innkeeper Allison @ Stormwind City 60.4,75.3
- obj: Speak with Innkeeper Allison at The Gilded Rose in Stormwind's Trade District.
- chain: preQuestSingle=[9025] nextQuestInChain=9027

## 9027 Tracing the Source  [ql 60 req 1] xp=None 
- start: Innkeeper Allison(npc 6740) @ Stormwind City 60.4,75.3
- end: Evert Sorisam @ Stormwind City 50.5,60.8
- obj: Speak with Evert Sorisam at The Finest Thread along Stormwind's Canals.
- chain: preQuestSingle=[9026] nextQuestInChain=9028

## 9028 The Source Revealed  [ql 60 req 1] xp=None 
- start: Evert Sorisam(npc 16106) @ Stormwind City 50.5,60.8
- end: Apothecary Staffron Lerent @ Alterac Mountains 89.4,74.9
- obj: Find Apothecary Staffron Lerent in the Hillsbrad Foothills behind Ravenholdt Manor.
- chain: preQuestSingle=[9027] nextQuestInChain=9029 exclusiveTo=[8984]

## 60860 Your Reward has Arrived!  [ql 60 req 1] xp=None 
- start: Innkeeper Firebrew(npc 5111) @ Ironforge 18.1,51.5; Innkeeper Saelienne(npc 6735) @ Darnassus 67.4,15.7; Innkeeper Allison(npc 6740) @ Stormwind City 60.4,75.3; Innkeeper Norman(npc 6741) @ Undercity 67.7,37.9; Innkeeper Pala(npc 6746) @ Thunder Bluff 45.8,64.7; Innkeeper Gryshka(npc 6929) @ Orgrimmar 54.1,68.4
- end: Innkeeper Firebrew @ Ironforge 18.1,51.5; Innkeeper Saelienne @ Darnassus 67.4,15.7; Innkeeper Allison @ Stormwind City 60.4,75.3; Innkeeper Norman @ Undercity 67.7,37.9; Innkeeper Pala @ Thunder Bluff 45.8,64.7; Innkeeper Gryshka @ Orgrimmar 54.1,68.4
- chain: exclusiveTo=[60870]

## 84395 Undead Potatoes  [ql 60 req 1] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9; Book(object 463213) @ Western Plaguelands 38.2,54.6
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9
  - loot:Undead Potatoes: object Book @ Western Plaguelands 38.2,54.6

## 84396 Magma or Lava?  [ql 60 req 1] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9; Book(object 463206) @ Burning Steppes 26.4,24.4
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9
  - loot:Magma or Lava?: object Book @ Burning Steppes 26.4,24.4

## 84397 Northern Kalimdor - A Comprehensive Guide  [ql 60 req 1] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9; Book(object 463209) @ Felwood 65.2,3.3
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9
  - loot:Northern Kalimdor - A Comprehensive Guide: object Book @ Felwood 65.2,3.3

## 84398 A Study of the Light  [ql 60 req 1] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9; Book(object 463207) @ Eastern Plaguelands 71.9,48.3
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9
  - loot:A Study of the Light: object Book @ Eastern Plaguelands 71.9,48.3

## 84399 Ka-Boom!  [ql 60 req 1] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9; Book(object 463214) @ Winterspring 60.7,37.7
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9
  - loot:Ka-Boom!: object Book @ Winterspring 60.7,37.7

## 84400 The Knight and the Lady  [ql 60 req 1] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9; Book(object 463208) @ Eastern Plaguelands 47.3,42.2
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9
  - loot:The Knight and the Lady: object Book @ Eastern Plaguelands 47.3,42.2

## 84401 Scourge: Undead Menace or Misunderstood?  [ql 60 req 1] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9; Book(object 463212) @ Eastern Plaguelands 26.4,15.1
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9
  - loot:Scourge: Undead Menace or Misunderstood?: object Book @ Eastern Plaguelands 26.4,15.1

## 84402 Necromancy 101  [ql 60 req 1] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9; Book(object 463211) @ Western Plaguelands 69.4,72.8
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9
  - loot:Necromancy 101: object Book @ Western Plaguelands 69.4,72.8

## 171 A Warden of the Alliance  [ql 60 req 10] xp=1650 
- start: Human Orphan(npc 14305) @ Stormwind City 56.3,54.3
- end: Orphan Matron Nightingale @ Stormwind City 56.3,54.0
- obj: Return your ward to the Stormwind orphanage by handing in the Human Orphan Whistle to Orphan Matron Nightingale in the Cathedral District.
- chain: preQuestGroup=[558, 4822]

## 558 Jaina's Autograph  [ql 60 req 10] xp=660 ELITE
- start: Human Orphan(npc 14305) @ Stormwind City 56.3,54.3
- end: Human Orphan @ Stormwind City 56.3,54.3
- obj: Travel to Theramore to see about getting Lady Jaina Proudmoore's autograph for your ward.
  - drop:Jaina's Autograph: Lady Jaina Proudmoore L63-63 boss @ Dustwallow Marsh 66.3,49.0
- chain: preQuestGroup=[1687, 1479, 1558]

## 1468 Children's Week  [ql 60 req 10] xp=None 
- start: Orphan Matron Nightingale(npc 14450) @ Stormwind City 56.3,54.0
- end: Human Orphan @ Stormwind City 56.3,54.3
- obj: Use the Human Orphan Whistle to talk with the child you will be looking after during Children's Week.

## 1479 The Bough of the Eternals  [ql 60 req 10] xp=660 
- start: Human Orphan(npc 14305) @ Stormwind City 56.3,54.3
- end: Human Orphan @ Stormwind City 56.3,54.3
- obj: Take the orphan to the bank of Darnassus. The bank itself is hollowed out of a tree known as the Bough of the Eternals.
- chain: preQuestSingle=[1468]

## 1558 The Stonewrought Dam  [ql 60 req 10] xp=660 
- start: Human Orphan(npc 14305) @ Stormwind City 56.3,54.3
- end: Human Orphan @ Stormwind City 56.3,54.3
- obj: Take the orphan to the Stonewrought Dam in Loch Modan. You should take him to the middle of the dam so he can see out over the giant waterfall.
- chain: preQuestSingle=[1468]

## 1687 Spooky Lighthouse  [ql 60 req 10] xp=660 
- start: Human Orphan(npc 14305) @ Stormwind City 56.3,54.3
- end: Human Orphan @ Stormwind City 56.3,54.3
- obj: Take the orphan to see the lighthouse off the coast of Westfall.
- obj: 
- chain: preQuestSingle=[1468]

## 4822 You Scream, I Scream...  [ql 60 req 10] xp=660 
- start: Human Orphan(npc 14305) @ Stormwind City 56.3,54.3
- end: Human Orphan @ Stormwind City 56.3,54.3
- obj: Get some Strawberry Ice Cream for your ward. The lad seems to prefer Tigule's brand ice cream.
- chain: preQuestGroup=[1479, 1558, 1687]

## 7023 Greatfather Winter is Here!  [ql 60 req 10] xp=660 
- start: Khole Jinglepocket(npc 13435) @ Stormwind City 62.2,70.3
- end: Greatfather Winter @ Ironforge 33.2,65.4
- obj: Speak with Greatfather Winter; he is located near the Smokywood Pastures vendor area in Ironforge.
- chain: exclusiveTo=[7022]

## 8311 Hallow's End Treats for Jesper!  [ql 60 req 10] xp=1650 
- start: Jesper(npc 15310) @ Stormwind City 56.5,51.8
- end: Jesper @ Stormwind City 56.5,51.8
- obj: Speak with the innkeepers of Stormwind, Ironforge, and Darnassus, as well as Talvash del Kissel in Ironforge. Perform the tricks they ask of you in exchange for the treats they offer.
- obj: 
  - drop:Stormwind Nougat: Innkeeper Allison L30-30 normal @ Stormwind City 60.4,75.3
  - drop:Gnomeregan Gumdrop: Talvash del Kissel L50-50 normal @ Ironforge 36.4,3.6
  - drop:Ironforge Mint: Innkeeper Firebrew L30-30 normal @ Ironforge 18.1,51.5
  - drop:Darnassus Marzipan: Innkeeper Saelienne L30-30 normal @ Darnassus 67.4,15.7
- chain: childQuests=[8353, 8355, 8356, 8357]

## 8356 Flexing for Nougat  [ql 60 req 10] xp=None REPEAT
- start: Innkeeper Allison(npc 6740) @ Stormwind City 60.4,75.3
- end: Innkeeper Allison @ Stormwind City 60.4,75.3
- obj: Do a flex emote at Innkeeper Allison, and in exchange you'll receive Stormwind Nougat!
  - kill: Innkeeper Allison L30-30 normal @ Stormwind City 60.4,75.3

## 7791 A Donation of Wool  [ql 60 req 12] xp=660 
- start: Clavicus Knavingham(npc 14722) @ Stormwind City 53.9,81.7
- end: Clavicus Knavingham @ Stormwind City 53.9,81.7
  - loot:Wool Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Wool Cloth: object 2847 @ ?
  - loot:Wool Cloth: object Battered Chest @ Redridge Mountains 24.2,48.6
  - loot:Wool Cloth: object Solid Chest @ Wetlands 36.3,44.6
  - loot:Wool Cloth: object Armor Crate @ Darkshore 44.8,31.0
  - loot:Wool Cloth: object 3714 @ ?

## 7793 A Donation of Silk  [ql 60 req 26] xp=1650 
- start: Clavicus Knavingham(npc 14722) @ Stormwind City 53.9,81.7
- end: Clavicus Knavingham @ Stormwind City 53.9,81.7
  - loot:Silk Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Silk Cloth: object Battered Chest @ Redridge Mountains 24.2,48.6
  - loot:Silk Cloth: object Solid Chest @ Wetlands 36.3,44.6
  - loot:Silk Cloth: object Solid Chest @ Duskwood 50.9,62.2
  - loot:Silk Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Silk Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4

## 7794 A Donation of Mageweave  [ql 60 req 40] xp=3300 
- start: Clavicus Knavingham(npc 14722) @ Stormwind City 53.9,81.7
- end: Clavicus Knavingham @ Stormwind City 53.9,81.7
  - loot:Mageweave Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Mageweave Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 39.3,57.9
  - loot:Mageweave Cloth: object 105570 @ ?
  - loot:Mageweave Cloth: object Horde Chest @ Arathi Highlands 61.0,57.0

## 6402 Stormwind Rendezvous  [ql 60 req 50] xp=660 
- start: Marshal Maxwell(npc 9560) @ Burning Steppes 84.7,69.0
- end: Reginald Windsor @ Stormwind City 73.6,91.0
- obj: Travel to Stormwind City and venture to the city gates. Speak with Squire Rowe so that he may let Marshal Windsor know that you have arrived.
- chain: preQuestSingle=[4322] nextQuestInChain=6403

## 6403 The Great Masquerade  [ql 60 req 50] xp=9950 
- start: Reginald Windsor(npc 12580) @ Stormwind City 73.6,91.0
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Follow Reginald Windsor through Stormwind. Protect him from harm!
- chain: preQuestSingle=[6402] nextQuestInChain=6501 exclusiveTo=[99435]

## 6501 The Dragon's Eye  [ql 60 req 50] xp=6600 
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Haleh @ Winterspring 54.5,51.2
- obj: You must search the world for a being capable of restoring the power to the Fragment of the Dragon's Eye. The only information you possess about such a being is that they exist.
- chain: preQuestSingle=[6403] nextQuestInChain=6502

## 7795 A Donation of Runecloth  [ql 60 req 50] xp=6600 
- start: Clavicus Knavingham(npc 14722) @ Stormwind City 53.9,81.7
- end: Clavicus Knavingham @ Stormwind City 53.9,81.7
  - loot:Runecloth: object 181800 @ ?
  - loot:Runecloth: object 181802 @ ?
  - loot:Runecloth: object 181804 @ ?
- chain: preQuestGroup=[7791, 7793, 7794] nextQuestInChain=7796

## 7796 Additional Runecloth  [ql 60 req 50] xp=None REPEAT
- start: Clavicus Knavingham(npc 14722) @ Stormwind City 53.9,81.7
- end: Clavicus Knavingham @ Stormwind City 53.9,81.7
  - loot:Runecloth: object 181800 @ ?
  - loot:Runecloth: object 181802 @ ?
  - loot:Runecloth: object 181804 @ ?
- chain: preQuestSingle=[7795]

## 99435 The Great Masquerade  [ql 60 req 50] xp=9950 
- start: Squire Rowe(npc 17804) @ Stormwind City 74.2,90.3
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Follow Reginald Windsor through Stormwind. Protect him from harm!
- obj: 
- chain: preQuestSingle=[6402] exclusiveTo=[6403]

## 6182 The First and the Last  [ql 60 req 56] xp=660 
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Master Mathias Shaw @ Stormwind City 78.3,70.7
- obj: Speak with Mathias Shaw in Old Town Stormwind. He resides in the Barracks.
- chain: nextQuestInChain=6183

## 6183 Honor the Dead  [ql 60 req 56] xp=660 
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Master Mathias Shaw @ Stormwind City 78.3,70.7
- obj: Speak with Mathias Shaw again if you wish to accept his task.
- chain: preQuestSingle=[6182] nextQuestInChain=6184

## 6184 Flint Shadowmore  [ql 60 req 56] xp=4950 
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Flint Shadowmore @ Western Plaguelands 43.6,84.5
- obj: Travel to Chillwind Camp in the Western Plaguelands and meet up with your contact, Flint Shadowmore.
- obj: 
- chain: preQuestSingle=[6183] nextQuestInChain=6185

## 6186 The Blightcaller Cometh  [ql 60 req 56] xp=6600 
- start: Flint Shadowmore(npc 12425) @ Western Plaguelands 43.6,84.5
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Return to Stormwind and inform Highlord Bolvar Fordragon of the fate of Nathanos Marris.
- chain: preQuestSingle=[6185] nextQuestInChain=6187

## 6187 Order Must Be Restored  [ql 60 req 56] xp=9950 ELITE
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Assemble an army and travel to the Eastern Plaguelands. Launch a full assault on Nathanos Blightcaller and any Horde filth that may attempt to protect him.
- obj: 
  - kill: Nathanos Blightcaller L62-62 elite @ Eastern Plaguelands 22.2,63.5
- chain: preQuestSingle=[6186]

## 4766 Mayara Brightwing  [ql 60 req 57] xp=660 DUNGEON
- start: Count Remington Ridgewell(npc 2285) @ Stormwind City 76.9,47.8
- end: Mayara Brightwing @ Burning Steppes 84.8,69.1
- obj: Speak with Mayara Brightwing in the Burning Steppes.
- chain: nextQuestInChain=4764 breadcrumbForQuestId=4764

## 7495 Victory for the Alliance  [ql 60 req 60] xp=9950 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Take the Head of Onyxia to Highlord Bolvar Fordragon in Stormwind.
- chain: preQuestSingle=[6502] nextQuestInChain=7496

## 7496 Celebrating Good Times  [ql 60 req 60] xp=9950 
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Major Mattingly @ Stormwind City 67.2,85.5
- obj: Seek out Major Mattingly in the Valley of Heroes.
- chain: preQuestSingle=[7495] nextQuestInChain=7497

## 7497 The Journey Has Just Begun  [ql 60 req 60] xp=None PROF
- start: Major Mattingly(npc 14394) @ Stormwind City 67.2,85.5
- end: Major Mattingly @ Stormwind City 67.2,85.5
- chain: preQuestSingle=[7496]

## 7637 Emphasis on Sacrifice  [ql 60 req 60] xp=660 CLASS:2 RACE:5
- start: Lord Grayson Shadowbreaker(npc 928) @ Stormwind City 48.4,50.2
- end: High Priest Rohan @ Ironforge 24.7,8.2
- obj: Travel to Ironforge and get High Priest Rohan's Exorcism Censer. You will need to make a donation of 150 gold in order to secure it.
- chain: preQuestSingle=[7638] nextQuestInChain=7639

## 7638 Lord Grayson Shadowbreaker  [ql 60 req 60] xp=660 CLASS:2 RACE:5
- start: Duthorian Rall(npc 6171) @ Stormwind City 50.5,47.5
- end: Lord Grayson Shadowbreaker @ Stormwind City 48.4,50.2
- obj: Speak with Lord Grayson Shadowbreaker in Stormwind's Cathedral District.

## 7640 Exorcising Terrordale  [ql 60 req 60] xp=6600 CLASS:2 RACE:5
- start: Lord Grayson Shadowbreaker(npc 928) @ Stormwind City 48.4,50.2
- end: Lord Grayson Shadowbreaker @ Stormwind City 48.4,50.2
- obj: Use the Exorcism Censer to drive out the spirits that torment Terrordale. When you have slain 25 Terrordale Spirits, return to Lord Grayson Shadowbreaker in the Cathedral District of Stormwind.
  - kill: Terrordale Spirit L59-60 normal @ Eastern Plaguelands 11.6,21.2
- chain: preQuestSingle=[7639]

## 7641 The Work of Grimand Elmore  [ql 60 req 60] xp=660 CLASS:2 RACE:5
- start: Lord Grayson Shadowbreaker(npc 928) @ Stormwind City 48.4,50.2
- end: Grimand Elmore @ Stormwind City 59.7,33.8
- obj: Speak with Grimand Elmore in Stormwind's Dwarven District.
- chain: preQuestSingle=[7640] nextQuestInChain=7642

## 7642 Collection of Goods  [ql 60 req 60] xp=1650 CLASS:2 RACE:5
- start: Grimand Elmore(npc 1416) @ Stormwind City 59.7,33.8
- end: Grimand Elmore @ Stormwind City 59.7,33.8
- obj: Bring 40 Runecloth, 6 Arcanite Bars, 10 Arthas' Tears, 5 Stratholme Holy Water vials, and 150 gold to Grimand Elmore in the Dwarven District of Stormwind.
  - loot:Stratholme Holy Water: object Supply Crate @ ?
  - loot:Stratholme Holy Water: object Stratholme Supply Crate @ ?
  - loot:Arthas' Tears: object Arthas' Tears @ Western Plaguelands 46.9,59.7
  - loot:Arthas' Tears: object Arthas' Tears @ Felwood 44.5,52.2
  - loot:Runecloth: object 181800 @ ?
  - loot:Runecloth: object 181802 @ ?
  - loot:Runecloth: object 181804 @ ?
- chain: preQuestSingle=[7641]

## 7643 Ancient Equine Spirit  [ql 60 req 60] xp=4950 CLASS:2 RACE:5
- start: Lord Grayson Shadowbreaker(npc 928) @ Stormwind City 48.4,50.2
- end: Ancient Equine Spirit @ ?
- obj: Acquire special horse feed used for feeding a spirit horse. Merideth Carlson in Southshore apparently is the source for such food.
- obj: 
- chain: preQuestSingle=[7642] nextQuestInChain=7644 childQuests=[7645]

## 7646 The Divination Scryer  [ql 60 req 60] xp=3300 CLASS:2 RACE:5 ELITE
- start: Lord Grayson Shadowbreaker(npc 928) @ Stormwind City 48.4,50.2
- end: Lord Grayson Shadowbreaker @ Stormwind City 48.4,50.2
- obj: Bring an Azerothian Diamond and a Pristine Black Diamond to Lord Grayson Shadowbreaker in the Cathedral District of Stormwind.
  - drop:Azerothian Diamond: Cliff Breaker L54-55 elite @ Azshara 62.0,58.1
  - drop:Azerothian Diamond: Anubisath Guardian L62-62 elite @ ?
  - loot:Azerothian Diamond: object Small Thorium Vein @ Burning Steppes 59.5,46.3
  - loot:Azerothian Diamond: object Ooze Covered Thorium Vein @ Un Goro Crater 47.4,83.0
  - loot:Azerothian Diamond: object Small Thorium Vein @ Blasted Lands 62.6,6.4
  - loot:Azerothian Diamond: object Solid Chest @ Burning Steppes 59.3,48.4
  - loot:Azerothian Diamond: object Solid Chest @ Eastern Plaguelands 62.0,41.4
  - loot:Azerothian Diamond: object Rich Thorium Vein @ Burning Steppes 59.0,46.5
- chain: preQuestSingle=[7644] nextQuestInChain=7647

## 7647 Judgment and Redemption  [ql 60 req 60] xp=9950 CLASS:2 RACE:5 ELITE
- start: Lord Grayson Shadowbreaker(npc 928) @ Stormwind City 48.4,50.2
- end: Darkreaver's Fallen Charger @ ?
- obj: Use the Divination Scryer in the heart of the Great Ossuary's basement in the Scholomance. Doing so will bring forth the spirits you must judge. Defeating these spirits will summon forth Death Knight 
- obj: 
  - drop:Blessed Arcanite Barding: Risen Construct L58-61 elite @ ?
  - drop:Blessed Arcanite Barding: Petrified Treant L57-59 elite @ ?
- chain: preQuestSingle=[7646]

## 7648 Grimand's Finest Work  [ql 60 req 60] xp=6600 CLASS:2 RACE:5
- start: Grimand Elmore(npc 1416) @ Stormwind City 59.7,33.8
- end: Lord Grayson Shadowbreaker @ Stormwind City 48.4,50.2
- obj: Take the Arcanite Barding to Lord Grayson Shadowbreaker in Stormwind's Cathedral District for his inspection.
- chain: preQuestSingle=[7642]

## 7666 Again Into the Great Ossuary  [ql 60 req 60] xp=None CLASS:2 REPEAT RACE:5
- start: Lord Grayson Shadowbreaker(npc 928) @ Stormwind City 48.4,50.2
- end: Lord Grayson Shadowbreaker @ Stormwind City 48.4,50.2
- chain: preQuestSingle=[7647]

## 7781 The Lord of Blackrock  [ql 60 req 60] xp=9950 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Return the Head of Nefarian to Highlord Bolvar Fordragon in Stormwind.
- chain: nextQuestInChain=7782

## 7782 The Lord of Blackrock  [ql 60 req 60] xp=9950 
- start: Highlord Bolvar Fordragon(npc 1748) @ Stormwind City 80.2,38.4
- end: Field Marshal Stonebridge @ Stormwind City 71.5,80.5
- obj: Venture to the Valley of Heroes in Stormwind City and speak with Field Marshal Afrasiabi.
- chain: preQuestSingle=[7781]

## 84377 End of the Dark Horde  [ql 60 req 60] xp=None 
- start: 
- end: Master Mathias Shaw @ Stormwind City 78.3,70.7; General Marcus Jonathan @ Stormwind City 69.2,82.7
- obj: Take the Head of Rend Blackhand to Master Mathias Shaw in Stormwind.

## 97883 End of the Dark Horde  [ql 60 req 60] xp=None 
- start: Master Mathias Shaw(npc 332) @ Stormwind City 78.3,70.7
- end: Major Mattingly @ Stormwind City 67.2,85.5
- obj: Bring the Head of Rend Blackhand to Major Mattingly in Stormwind.
