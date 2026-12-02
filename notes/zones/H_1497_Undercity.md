# H quests: Undercity (1497) — 195 quests

## 1472 Devourer of Souls  [ql -1 req 20] xp=155 CLASS:256
- start: Carendin Halgar(npc 5675) @ Undercity 85.1,26.0
- end: Godrick Farsan @ Undercity 84.8,14.8
- obj: Speak with Godrick Farsan in the Temple of the Damned.
- chain: nextQuestInChain=1476 exclusiveTo=[1507]

## 1476 Hearts of the Pure  [ql -1 req 20] xp=1550 CLASS:256
- start: Godrick Farsan(npc 5693) @ Undercity 84.8,14.8
- end: Carendin Halgar @ Undercity 85.1,26.0
- obj: Bring the hearts of Dalin Forgewright and Comar Villard to Carendin Halgar in the Temple of the Damned.
  - drop:Dalin's Heart: Dalin Forgewright L20-20 normal @ Silverpine Forest 47.6,85.7
  - drop:Comar's Heart: Comar Villard L22-22 normal @ Wetlands 49.9,12.6
- chain: preQuestSingle=[1472] nextQuestInChain=1474 exclusiveTo=[1507]

## 97583 WRIGGLE.  [ql 1 req 1] xp=10 REPEAT
- start: Excitable Slime(npc 269452) @ Undercity 57.2,64.7
- end: Excitable Slime @ Undercity 57.2,64.7
- obj: Purchase Nutritious Slime Sludge and return to your befriended excitable slime. If it seems tired, try dancing with it again to catch its attention.

## 9265 Investigate the Scourge of the Undercity  [ql 8 req 1] xp=530 
- start: Lieutenant Rukag(npc 16494) @ Undercity 66.8,21.4
- end: Lieutenant Rukag @ Undercity 66.8,21.4
- obj: Collect three Dim Necrotic Stones from the Scourge outside the Undercity and investigate the glowing runic circles near their encampment.
  - drop:Dim Necrotic Stone: Skeletal Soldier L6-7 normal @ Elwynn Forest 34.3,52.7
  - drop:Dim Necrotic Stone: Spectral Apparition L6-7 normal @ Elwynn Forest 34.0,52.7
  - drop:Dim Necrotic Stone: Spectral Spirit L9-10 normal @ Mulgore 39.3,43.8
  - drop:Dim Necrotic Stone: Skeletal Trooper L9-10 normal @ Durotar 44.9,16.8

## 357 The Lich's Identity  [ql 8 req 5] xp=530 
- start: Bethor Iceshard(npc 1498) @ Undercity 84.1,17.4
- end: Bethor Iceshard @ Undercity 84.1,17.4
- obj: Bring the Lich's Spellbook to Bethor Iceshard in the Undercity.
  - loot:The Lich's Spellbook: object Gunther's Books @ Tirisfal Glades 68.0,42.1
- chain: preQuestSingle=[405] nextQuestInChain=366

## 366 Return the Book  [ql 8 req 5] xp=350 
- start: Bethor Iceshard(npc 1498) @ Undercity 84.1,17.4
- end: Gunther Arcanus @ Tirisfal Glades 68.2,41.9
- obj: Return Gunther's Spellbook to him, on the island of Gunther's Retreat.
- chain: preQuestSingle=[357] nextQuestInChain=409

## 1471 The Binding  [ql 10 req 10] xp=630 CLASS:256 RACE:16
- start: Carendin Halgar(npc 5675) @ Undercity 85.1,26.0
- end: Carendin Halgar @ Undercity 85.1,26.0
- obj: Using the Runes of Summoning, summon and subdue a voidwalker, then return the Runes of Summoning to Carendin Halgar in the Magic Quarter of the Undercity.
  - kill: Summoned Voidwalker L10-10 normal @ ?
- chain: preQuestSingle=[1473]

## 1473 Creature of the Void  [ql 10 req 10] xp=630 CLASS:256 RACE:16
- start: Carendin Halgar(npc 5675) @ Undercity 85.1,26.0
- end: Carendin Halgar @ Undercity 85.1,26.0
- obj: Recover Egalin's Grimoire and bring it to Carendin Halgar in the Temple of the Damned.
  - loot:Egalin's Grimoire: object Perrine's Chest @ Tirisfal Glades 51.1,67.6
- chain: nextQuestInChain=1471 breadcrumbs=[1478]

## 1818 Speak with Dillinger  [ql 10 req 10] xp=85 CLASS:1
- start: Austil de Mon(npc 2131) @ Tirisfal Glades 61.9,52.5; Baltus Fowler(npc 4595) @ Undercity 47.4,17.3
- end: Deathguard Dillinger @ Tirisfal Glades 58.2,51.5
- obj: Speak with Deathguard Dillinger in Brill.
- chain: nextQuestInChain=1819 exclusiveTo=[1498] breadcrumbForQuestId=1819

## 1882 The Balnir Farmstead  [ql 10 req 10] xp=840 CLASS:128 RACE:144
- start: Anastasia Hartwell(npc 4568) @ Undercity 85.1,10.0
- end: Anastasia Hartwell @ Undercity 85.1,10.0
- obj: Bring Balnir Snapdragons to Anastasia Hartwell in the Mage Quarter of the Undercity.
  - loot:Balnir Snapdragons: object Balnir Snapdragons @ Tirisfal Glades 77.5,61.9
- chain: exclusiveTo=[1884] breadcrumbs=[1881]

## 5657 Hex of Weakness  [ql 10 req 10] xp=210 CLASS:16 RACE:128
- start: Aelthalyste(npc 4606) @ Undercity 49.3,17.1
- end: Ur'kyo @ Orgrimmar 35.6,87.8
- obj: Speak to Ur'kyo in Orgrimmar.
- chain: exclusiveTo=[5652, 5654, 5655, 5656]

## 5658 Touch of Weakness  [ql 10 req 10] xp=None CLASS:16 RACE:16
- start: Aelthalyste(npc 4606) @ Undercity 49.3,17.1
- end: Aelthalyste @ Undercity 49.3,17.1
- chain: exclusiveTo=[5660, 5661, 5662, 5663]

## 6322 Michael Garrett  [ql 10 req 10] xp=210 RACE:16
- start: Gordon Wendham(npc 4556) @ Undercity 61.5,41.8
- end: Michael Garrett @ Undercity 63.2,48.6
- obj: Bring Gordon's Crate to Michael Garrett.
- chain: preQuestSingle=[6323] nextQuestInChain=6324

## 6324 Return to Podrig  [ql 10 req 10] xp=1050 RACE:16
- start: Michael Garrett(npc 4551) @ Undercity 63.2,48.6
- end: Deathguard Podrig @ Silverpine Forest 43.4,41.7
- obj: Buy a bat ride to the Sepulcher from the bat master Michael Garrett, then bring Gordon's Crate to Deathguard Podrig in the Sepulcher.
- chain: preQuestSingle=[6322]

## 94434 A Lesson in Divinity  [ql 12 req 12] xp=910 CLASS:2 RACE:16
- start: Tanis Alderwood(npc 257648) @ Undercity 65.5,37.5
- end: Tanis Alderwood @ Undercity 65.5,37.5
- obj: Bring 10 Linen Cloth to Tanis Alderwood in the Undercity.
  - loot:Linen Cloth: object Hidden Strongbox @ Alterac Mountains 18.5,66.5
  - loot:Linen Cloth: object 2844 @ ?
  - loot:Linen Cloth: object 2845 @ ?
  - loot:Linen Cloth: object 2847 @ ?
  - loot:Linen Cloth: object Battered Chest @ Elwynn Forest 56.2,69.2
  - loot:Linen Cloth: object Battered Chest @ Westfall 42.9,42.9
- chain: preQuestSingle=[94427] nextQuestInChain=94435

## 94435 A Lesson in Divinity  [ql 12 req 12] xp=225 CLASS:2 RACE:16
- start: Tanis Alderwood(npc 257648) @ Undercity 65.5,37.5
- end: Danitha Morr @ Tirisfal Glades 22.1,44.7
- obj: Return to Danitha Morr at Bandarion Keep.
- chain: preQuestSingle=[94434] nextQuestInChain=94436

## 1886 The Deathstalkers  [ql 13 req 10] xp=680 CLASS:8 RACE:16
- start: Mennet Carkad(npc 6467) @ Undercity 83.5,69.1
- end: Mennet Carkad @ Undercity 83.5,69.1
- obj: Get Astor's Letter of Introduction and return it to Mennet Carkad in the Rogues' Quarter.
  - drop:Astor's Letter of Introduction: Astor Hadren L13-13 normal @ Silverpine Forest 49.7,32.2
- chain: nextQuestInChain=1898 breadcrumbs=[1885]

## 1898 The Deathstalkers  [ql 13 req 10] xp=230 CLASS:8 RACE:16
- start: Mennet Carkad(npc 6467) @ Undercity 83.5,69.1
- end: Andron Gant @ Undercity 54.8,76.3
- obj: Speak with Andron Gant in the Undercity.
- chain: preQuestSingle=[1886] nextQuestInChain=1899

## 1899 The Deathstalkers  [ql 13 req 10] xp=230 CLASS:8 RACE:16
- start: Andron Gant(npc 6522) @ Undercity 54.8,76.3
- end: Mennet Carkad @ Undercity 83.5,69.1
- obj: Bring Andron's Ledger to Mennet Carkad in the Rogues' Quarter of Undercity.
  - loot:Andron's Ledger: object Andron's Bookshelf @ Undercity 55.4,77.0
- chain: preQuestSingle=[1898] nextQuestInChain=1978

## 1978 The Deathstalkers  [ql 13 req 10] xp=910 CLASS:8 RACE:16
- start: Mennet Carkad(npc 6467) @ Undercity 83.5,69.1
- end: Varimathras @ Undercity 56.2,92.2
- obj: Deliver Andron's Ledger to Varimathras in the Hall of the Dark Lady in the Undercity.
- chain: preQuestSingle=[1899]

## 450 A Recipe For Death  [ql 15 req 9] xp=1350 
- start: Master Apothecary Faranell(npc 2055) @ Undercity 48.8,69.3
- end: Apothecary Renferrel @ Silverpine Forest 42.8,40.9
- obj: Retrieve Apothecary Berard's journal from Pyrewood Village and take it to Apothecary Renferrel at the Sepulcher.
  - loot:Berard's Journal: object Berard's Bookshelf @ Silverpine Forest 43.0,73.2
- chain: preQuestSingle=[447] nextQuestInChain=451

## 1358 Sample for Helbrim  [ql 15 req 10] xp=1050 
- start: Apothecary Zinge(npc 5204) @ Undercity 50.1,68.0
- end: Apothecary Helbrim @ The Barrens 51.4,30.1
- obj: Bring the Wolf Heart Sample to Apothecary Helbrim in the Barrens.
- chain: preQuestSingle=[1359]

## 1359 Zinge's Delivery  [ql 15 req 10] xp=105 
- start: Apothecary Renferrel(npc 1937) @ Silverpine Forest 42.8,40.9
- end: Apothecary Zinge @ Undercity 50.1,68.0
- obj: Bring the Wolf Heart Samples to Apothecary Zinge in the Undercity.
- chain: preQuestSingle=[3221] nextQuestInChain=1358

## 1961 Gathering Materials  [ql 15 req 15] xp=800 CLASS:128 RACE:146
- start: Anastasia Hartwell(npc 4568) @ Undercity 85.1,10.0
- end: Josef Gregorian @ Undercity 70.8,30.7
- obj: Bring 10 Linen Cloth and 6 Dalaran Mana Gems to Josef Gregorian.
  - loot:Linen Cloth: object Hidden Strongbox @ Alterac Mountains 18.5,66.5
  - loot:Linen Cloth: object 2844 @ ?
  - loot:Linen Cloth: object 2845 @ ?
  - loot:Linen Cloth: object 2847 @ ?
  - loot:Linen Cloth: object Battered Chest @ Elwynn Forest 56.2,69.2
  - loot:Linen Cloth: object Battered Chest @ Westfall 42.9,42.9
  - drop:Dalaran Mana Gem: Dalaran Apprentice L13-14 normal @ Silverpine Forest 51.8,64.5
  - drop:Dalaran Mana Gem: Dalaran Watcher L18-19 normal @ Silverpine Forest 62.4,69.8
- chain: preQuestSingle=[1960] nextQuestInChain=1962

## 1962 Spellfire Robes  [ql 15 req 15] xp=1050 CLASS:128 RACE:144
- start: Josef Gregorian(npc 4576) @ Undercity 70.8,30.7; Victor Ward(npc 11048) @ Undercity 70.1,29.8; Rhiannon Davis(npc 11049) @ Undercity 70.0,30.6
- end: Josef Gregorian @ Undercity 70.8,30.7; Victor Ward @ Undercity 70.1,29.8; Rhiannon Davis @ Undercity 70.0,30.6
- chain: preQuestSingle=[1961]

## 5725 The Power to Destroy...  [ql 16 req 9] xp=1450 DUNGEON ELITE
- start: Varimathras(npc 2425) @ Undercity 56.2,92.2
- end: Varimathras @ Undercity 56.2,92.2
- obj: Bring the books Spells of Shadow and Incantations from the Nether to Varimathras in Undercity.
  - drop:Spells of Shadow: Searing Blade Cultist L13-15 elite @ ?
  - drop:Spells of Shadow: Searing Blade Warlock L13-15 elite @ ?
  - drop:Incantations from the Nether: Searing Blade Cultist L13-15 elite @ ?
  - drop:Incantations from the Nether: Searing Blade Warlock L13-15 elite @ ?

## 97891 Prompt Potion Runner  [ql 16 req 9] xp=1150 
- start: Alessandro Luca(npc 7683) @ Undercity 58.6,54.7
- end: Doctor Martin Felben @ Undercity 46.6,74.1
- obj: Bring the Unstable Potion to Doctor Martin Felben in the Apothecarium within the time limit.

## 446 Thule Ravenclaw  [ql 16 req 10] xp=290 
- start: Bethor Iceshard(npc 1498) @ Undercity 84.1,17.4
- end: Apothecary Renferrel @ Silverpine Forest 42.8,40.9
- obj: Bring Bethor's Scroll to Apothecary Renferrel at the Silverpine Sepulcher.
- chain: preQuestSingle=[444] nextQuestInChain=448

## 1960 Investigate the Alchemist Shop  [ql 16 req 15] xp=1150 CLASS:128 RACE:146
- start: Anastasia Hartwell(npc 4568) @ Undercity 85.1,10.0
- end: Anastasia Hartwell @ Undercity 85.1,10.0
- obj: Obtain a Cantation of Manifestation and a Chest of Containment Coffers from behind Anastasia Hartwell. Bring 3 Filled Containment Coffers, the Chest of Containment Coffers and the Cantation of Manifes
  - loot:Filled Containment Coffer: object 103574 @ ?
  - loot:Chest of Containment Coffers: object Chest of Containment Coffers @ Undercity 85.6,9.9
  - loot:Cantation of Manifestation: object Cantation of Manifestation @ Undercity 85.7,10.1
- chain: nextQuestInChain=1961 breadcrumbs=[1959]

## 1998 Fenwick Thatros  [ql 16 req 16] xp=880 CLASS:8 RACE:16
- start: Mennet Carkad(npc 6467) @ Undercity 83.5,69.1
- end: Mennet Carkad @ Undercity 83.5,69.1
- obj: Kill Fenwick Thatros and bring his head back to Mennet Carkad in the Rogues' Quarter of the Undercity.
  - drop:Fenwick's Head: Fenwick Thatros L16-16 normal @ Silverpine Forest 59.6,33.9
- chain: nextQuestInChain=1999

## 2378 Find the Shattered Hand  [ql 16 req 16] xp=115 CLASS:8
- start: Mennet Carkad(npc 6467) @ Undercity 83.5,69.1
- end: Shenthul @ Orgrimmar 43.0,53.7
- obj: Journey to Orgrimmar and speak with Shenthul at the Cleft of Shadow.
- chain: exclusiveTo=[2380]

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

## 530 A Husband's Revenge  [ql 20 req 10] xp=1550 
- start: Raleigh Andrean(npc 2050) @ Undercity 62.0,42.8
- end: Raleigh Andrean @ Undercity 62.0,42.8
- obj: Kill Valdred Moray.
- obj: 
  - drop:Valdred's Hands: Valdred Moray L21-21 normal @ Silverpine Forest 45.0,84.9
- chain: preQuestSingle=[441]

## 1999 Tools of the Trade  [ql 20 req 16] xp=1550 CLASS:8 RACE:16
- start: Mennet Carkad(npc 6467) @ Undercity 83.5,69.1
- end: Mennet Carkad @ Undercity 83.5,69.1
- obj: Find the Dalaran Status Report and return it to Mennet Carkad in the Rogues' Quarter of the Undercity.
  - loot:Dalaran Status Report: object Ambermill Strongbox @ Silverpine Forest 63.7,65.2
- chain: preQuestSingle=[1998]

## 1474 The Binding  [ql 20 req 20] xp=1550 CLASS:256
- start: Carendin Halgar(npc 5675) @ Undercity 85.1,26.0
- end: Carendin Halgar @ Undercity 85.1,26.0
- obj: Using the Pure Hearts, summon and subdue a succubus, then return the Pure Hearts to Carendin Halgar in the Magic Quarter of the Undercity.
  - kill: Summoned Succubus L20-20 normal @ ?
- chain: preQuestSingle=[1476] exclusiveTo=[1507]

## 1823 Speak with Ruga  [ql 20 req 20] xp=155 CLASS:1
- start: Torm Ragetotem(npc 3041) @ Thunder Bluff 57.2,87.4; Sorek(npc 3354) @ Orgrimmar 80.4,32.4; Baltus Fowler(npc 4595) @ Undercity 47.4,17.3
- end: Ruga Ragetotem @ The Barrens 44.7,59.4
- obj: Speak with Ruga Ragetotem.
- chain: nextQuestInChain=1824 breadcrumbForQuestId=1824

## 5643 Shadowguard  [ql 20 req 20] xp=390 CLASS:16 RACE:128
- start: Aelthalyste(npc 4606) @ Undercity 49.3,17.1
- end: Ur'kyo @ Orgrimmar 35.6,87.8
- obj: Speak to Ur'kyo in Orgrimmar.
- chain: exclusiveTo=[5642, 5680]

## 5679 Dark Sacrifice  [ql 20 req 20] xp=None CLASS:16 RACE:16
- start: Aelthalyste(npc 4606) @ Undercity 49.3,17.1
- end: Aelthalyste @ Undercity 49.3,17.1
- chain: exclusiveTo=[5644, 5646]

## 65593 Hearts of the Lovers  [ql 20 req 20] xp=1550 CLASS:256
- start: Godrick Farsan(npc 5693) @ Undercity 84.8,14.8
- end: Carendin Halgar @ Undercity 85.1,26.0
- obj: Bring the hearts of Avelina Lilly and Isaac Pearson to Carendin Halgar in the Temple of the Damned.
  - drop:Avelina's Heart: Avelina Lilly L22-22 normal @ Silverpine Forest 62.4,65.2
  - drop:Isaac's Heart: Isaac Pearson L22-22 normal @ The Barrens 61.9,38.4
- chain: preQuestSingle=[1472] nextQuestInChain=65597 exclusiveTo=[1507]

## 65597 The Binding  [ql 20 req 20] xp=1550 CLASS:256
- start: Carendin Halgar(npc 5675) @ Undercity 85.1,26.0
- end: Carendin Halgar @ Undercity 85.1,26.0
- obj: Using the Lovers' Hearts, summon and subdue an incubus, then return the Lovers' Hearts to Carendin Halgar in the Magic Quarter of the Undercity.
  - kill: Summoned Incubus L20-20 normal @ Undercity 85.0,24.1
- chain: preQuestSingle=[65593] exclusiveTo=[1507]

## 97289 Unending Torment  [ql 21 req 15] xp=1650 DUNGEON
- start: Master Apothecary Faranell(npc 2055) @ Undercity 48.8,69.3
- end: Unfinished Abomination @ Undercity 45.9,61.7
- obj: Bring the Head of the Baron to the body of Othmar in the Undercity.
- chain: preQuestSingle=[97288] nextQuestInChain=97290

## 97290 Unending Torment  [ql 21 req 15] xp=1650 
- start: Unfinished Abomination(npc 271613) @ Undercity 45.9,61.7
- end: Master Apothecary Faranell @ Undercity 48.8,69.3
- obj: Report your findings to Master Apothecary Faranell in Undercity.
- chain: preQuestSingle=[97289] nextQuestInChain=97291

## 97291 Unending Torment  [ql 21 req 15] xp=1650 DUNGEON
- start: Master Apothecary Faranell(npc 2055) @ Undercity 48.8,69.3
- end: Master Apothecary Faranell @ Undercity 48.8,69.3
- obj: Collect a Toxic Skullcap from Tawny Grisette in the Trade Quarter, Blisterweed near the Herbalism Trainer, and Essence of Agony from the poison vendor in the Rogues' Quarter for Master Apothecary Fara
  - loot:Blisterweed: object Blisterweed @ Undercity 54.0,49.3
- chain: preQuestSingle=[97290] nextQuestInChain=97292

## 97292 Unending Torment  [ql 21 req 15] xp=1650 DUNGEON
- start: Master Apothecary Faranell(npc 2055) @ Undercity 48.8,69.3
- end: Master Apothecary Faranell @ Undercity 48.8,69.3
- obj: Inject the Hissing Serum into the system above Othmar's body for Master Apothecary Faranell.
- chain: preQuestSingle=[97291]

## 92421 Light's Justice  [ql 22 req 15] xp=None DUNGEON ELITE
- start: Morbin Lightbane(npc 266484) @ Undercity 58.1,89.5
- end: Morbin Lightbane @ Undercity 58.1,89.5
- obj: Collect 25 Intact Limbs within The Ruins of Lordaeron for Morbin Lightbane in the Undercity.
  - drop:Intact Limbs: Skeleton LNone-None normal @ ?
  - drop:Intact Limbs: Cadaver LNone-None elite @ ?
  - drop:Intact Limbs: Ragged Ghoul LNone-None elite @ ?
  - drop:Intact Limbs: Mangled Cadaver LNone-None elite @ ?
  - drop:Intact Limbs: Skeletal Mage LNone-None elite @ ?
  - drop:Intact Limbs: Skeletal Soldier LNone-None elite @ ?
  - drop:Intact Limbs: Ghoul LNone-None elite @ ?
  - drop:Intact Limbs: Plague Ghoul LNone-None elite @ ?

## 95216 The New Plague  [ql 22 req 15] xp=None DUNGEON ELITE
- start: Theodore Griffs(npc 11835) @ Undercity 46.3,71.9
- end: Theodore Griffs @ Undercity 46.3,71.9
- obj: Collect the Highly Toxic Strain from Witherfang in Ruins of Lordaeron for Theodore Griffs in Undercity.
  - drop:Highly Toxic Strain: Witherfang LNone-None elite @ ?
- chain: preQuestSingle=[451]

## 9388 Flickering Flames in Kalimdor  [ql 25 req 1] xp=3050 
- start: Festival Loremaster(npc 16817) @ Teldrassil 56.5,92.2; Festival Talespinner(npc 16818) @ Undercity 66.5,37.8
- end: Festival Flamekeeper @ Teldrassil 56.6,91.9
- obj: Visit the bonfires within Ashenvale, the Barrens, Darkshore, and Stonetalon Mountains, then speak with the Festival Flamekeeper.

## 9389 Flickering Flames in the Eastern Kingdoms  [ql 25 req 1] xp=3050 
- start: Festival Loremaster(npc 16817) @ Teldrassil 56.5,92.2; Festival Talespinner(npc 16818) @ Undercity 66.5,37.8
- end: Festival Flamekeeper @ Teldrassil 56.6,91.9
- obj: Visit the bonfires within Hillsbrad Foothills, Silverpine Forest, Westfall, and the Wetlands, then speak with the Festival Flamekeeper.

## 1013 The Book of Ur  [ql 26 req 16] xp=2100 DUNGEON
- start: Keeper Bel'dugur(npc 2934) @ Undercity 53.7,54.5
- end: Keeper Bel'dugur @ Undercity 53.7,54.5
- obj: Bring the Book of Ur to Keeper Bel'dugur at the Apothecarium in the Undercity.
  - loot:The Book of Ur: object The Book of Ur @ ?

## 1943 Speak with Deino  [ql 26 req 26] xp=210 CLASS:128 RACE:144
- start: Anastasia Hartwell(npc 4568) @ Undercity 85.1,10.0
- end: Deino @ Orgrimmar 38.5,86.1
- obj: Speak with Deino.
- chain: nextQuestInChain=1944 breadcrumbForQuestId=1944

## 1846 Dragonmaw Shinbones  [ql 30 req 20] xp=1200 CLASS:1
- start: Velora Nitely(npc 6411) @ Undercity 62.1,39.1
- end: Velora Nitely @ Undercity 62.1,39.1
- obj: Bring 8 Sturdy Dragonmaw Shinbones to Velora Nitely in the Undercity.
  - drop:Sturdy Dragonmaw Shinbone: Dragonmaw Raider L26-27 normal @ Wetlands 45.6,45.0
  - drop:Sturdy Dragonmaw Shinbone: Dragonmaw Swamprunner L27-28 normal @ Wetlands 46.9,46.9
  - drop:Sturdy Dragonmaw Shinbone: Dragonmaw Centurion L28-29 normal @ Wetlands 52.0,51.5
  - drop:Sturdy Dragonmaw Shinbone: Dragonmaw Shadowwarder L28-29 normal @ Wetlands 52.6,52.9
  - drop:Sturdy Dragonmaw Shinbone: Dragonmaw Bonewarder L27-27 normal @ Wetlands 48.6,47.1
- chain: preQuestSingle=[1848] nextQuestInChain=1847 breadcrumbs=[1841]

## 1847 Brutal Legguards  [ql 30 req 20] xp=1850 CLASS:1
- start: Velora Nitely(npc 6411) @ Undercity 62.1,39.1
- end: Velora Nitely @ Undercity 62.1,39.1
- chain: preQuestSingle=[1846]

## 515 Elixir of Agony  [ql 30 req 24] xp=3050 
- start: Master Apothecary Faranell(npc 2055) @ Undercity 48.8,69.3
- end: Apothecary Lydon @ Hillsbrad Foothills 61.4,19.1
- obj: Bring the Mudsnout Mixture, a Strong Troll's Blood Potion, 5 Daggerspine Scales and 5 Torn Fin Eyes to Apothecary Lydon in Tarren Mill.
  - drop:Daggerspine Scale: Daggerspine Shorestalker L28-29 normal @ Hillsbrad Foothills 64.6,80.9
  - drop:Daggerspine Scale: Daggerspine Shorehunter L30-31 normal @ Hillsbrad Foothills 56.5,69.8
  - drop:Daggerspine Scale: Daggerspine Screamer L29-30 normal @ Hillsbrad Foothills 64.1,81.3
  - drop:Daggerspine Scale: Daggerspine Siren L31-32 normal @ Hillsbrad Foothills 57.3,68.7
  - drop:Daggerspine Scale: Lady Zephris L33-33 rare @ Hillsbrad Foothills 64.5,79.7
  - drop:Torn Fin Eye: Torn Fin Muckdweller L28-29 normal @ Hillsbrad Foothills 27.0,70.5
  - drop:Torn Fin Eye: Torn Fin Coastrunner L29-30 normal @ Hillsbrad Foothills 28.0,71.2
  - drop:Torn Fin Eye: Torn Fin Oracle L30-31 normal @ Hillsbrad Foothills 42.1,68.3
- chain: preQuestSingle=[513] nextQuestInChain=517

## 6628 Test of Lore  [ql 30 req 25] xp=245 
- start: Parqual Fintallas(npc 4488) @ Undercity 57.8,65.4
- end: Parqual Fintallas @ Undercity 57.8,65.4
- obj: Answer Parqual Fintallas' question successfully and then speak to him again. He will remain in the Undercity until you are ready.
  - kill: Parqual Fintallas L35-35 normal @ Undercity 57.8,65.4
- chain: preQuestSingle=[1160] nextQuestInChain=1394

## 1718 The Islander  [ql 30 req 30] xp=610 CLASS:1
- start: Torm Ragetotem(npc 3041) @ Thunder Bluff 57.2,87.4; Sorek(npc 3354) @ Orgrimmar 80.4,32.4; Baltus Fowler(npc 4595) @ Undercity 47.4,17.3; Kelv Sternhammer(npc 5113) @ Ironforge 70.3,90.7; Wu Shen(npc 5479) @ Stormwind City 80.5,59.9
- end: Klannoc Macleod @ The Barrens 68.6,49.2
- obj: Speak with Klannoc Macleod.
- chain: nextQuestInChain=1719

## 1803 Tome of the Cabal  [ql 30 req 30] xp=610 CLASS:256
- start: Jorah Annison(npc 6293) @ Undercity 75.9,37.9
- end: Jorah Annison @ Undercity 75.9,37.9
- obj: Retrieve the Moldy Tome and Tattered Manuscript for Jorah Annison in the Undercity.
  - loot:Moldy Tome: object Tome of the Cabal @ Hillsbrad Foothills 27.8,72.8
  - loot:Tattered Manuscript: object Damaged Chest @ Thousand Needles 43.4,32.7
- chain: preQuestSingle=[1801] nextQuestInChain=1805

## 1805 Tome of the Cabal  [ql 30 req 30] xp=2450 CLASS:256 ELITE
- start: Jorah Annison(npc 6293) @ Undercity 75.9,37.9
- end: Strahad Farsan @ The Barrens 62.6,35.5
- obj: Bring the Reconstructed Tome and 3 Rods of Channeling to Strahad Farsan in Ratchet.
  - drop:Rod of Channeling: Dragonmaw Shadowwarder L28-29 normal @ Wetlands 52.6,52.9
  - drop:Rod of Channeling: Dragonmaw Bonewarder L27-27 normal @ Wetlands 48.6,47.1
  - drop:Rod of Channeling: Dragonmaw Thaumaturgist LNone-None elite @ ?
- chain: preQuestSingle=[1803] nextQuestInChain=1795

## 3001 Seeking Strahad  [ql 30 req 30] xp=610 CLASS:256
- start: Carendin Halgar(npc 5675) @ Undercity 85.1,26.0
- end: Strahad Farsan @ The Barrens 62.6,35.5
- obj: Find Strahad Farsan in Ratchet.
- chain: nextQuestInChain=1801 breadcrumbForQuestId=1801

## 4739 In Search of Menara Voidrender  [ql 31 req 31] xp=630 CLASS:256
- start: Kaal Soulreaper(npc 4563) @ Undercity 86.2,15.9
- end: Menara Voidrender @ The Barrens 62.5,35.5
- obj: Speak to Menara Voidrender in the Barrens.
- chain: nextQuestInChain=1796 exclusiveTo=[4736, 4737, 4738] breadcrumbForQuestId=1796

## 96988 Source of Power  [ql 33 req 24] xp=None DUNGEON ELITE
- start: Doctor Martin Felben(npc 11044) @ Undercity 46.6,74.1
- end: Doctor Martin Felben @ Undercity 46.6,74.1
- obj: Collect 6 Cracked Sentry Cores in the City of Dalaran for Doctor Martin Felben in Undercity.
  - drop:Cracked Sentry Core: Fragmented Sentry LNone-None elite @ ?
  - drop:Cracked Sentry Core: Unstable Sentinel LNone-None elite @ ?
  - loot:Cracked Sentry Core: object 708078 @ ?

## 97985 Thundering Hearts  [ql 33 req 25] xp=3300 ELITE
- start: Calder Gray(npc 270038) @ Undercity 49.1,70.1
- end: Calder Gray @ Undercity 49.1,70.1
- obj: Slay Stormheart in Thousand Needles and acquire its heart.
  - drop:Stormheart's Still-beating Heart: Stormheart L30-30 elite @ Thousand Needles 60.5,57.8

## 1109 Going, Going, Guano!  [ql 33 req 30] xp=3300 DUNGEON ELITE
- start: Master Apothecary Faranell(npc 2055) @ Undercity 48.8,69.3
- end: Master Apothecary Faranell @ Undercity 48.8,69.3
- obj: Bring 1 pile of Kraul Guano to Master Apothecary Faranell in the Undercity.
  - drop:Kraul Guano: Kraul Bat L30-31 elite @ ?
  - drop:Kraul Guano: Greater Kraul Bat L32-32 elite @ ?
  - drop:Kraul Guano: Blind Hunter L32-32 rare-elite @ ?
- chain: nextQuestInChain=1113

## 1113 Hearts of Zeal  [ql 33 req 30] xp=3300 DUNGEON ELITE
- start: Master Apothecary Faranell(npc 2055) @ Undercity 48.8,69.3
- end: Master Apothecary Faranell @ Undercity 48.8,69.3
- obj: Master Apothecary Faranell in the Undercity wants 20 Hearts of Zeal.
  - drop:Heart of Zeal: Houndmaster Loksey L34-34 elite @ ?
  - drop:Heart of Zeal: Herod L40-40 elite @ ?
  - drop:Heart of Zeal: Scarlet Commander Mograine L42-42 elite @ ?
  - drop:Heart of Zeal: High Inquisitor Whitemane L42-42 elite @ ?
  - drop:Heart of Zeal: Interrogator Vishas L32-32 elite @ ?
  - drop:Heart of Zeal: Scarlet Preserver L29-30 elite @ Tirisfal Glades 82.7,31.8
  - drop:Heart of Zeal: Scarlet Scout L29-30 elite @ Tirisfal Glades 83.4,33.5
  - drop:Heart of Zeal: Scarlet Magician L29-30 elite @ Tirisfal Glades 82.9,32.2
- chain: preQuestSingle=[1109]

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

## 4969 Knowledge of the Orb of Orahil  [ql 35 req 35] xp=1350 CLASS:256
- start: Kaal Soulreaper(npc 4563) @ Undercity 86.2,15.9
- end: Menara Voidrender @ The Barrens 62.5,35.5
- obj: Speak to Menara Voidrender in the Barrens.
- chain: nextQuestInChain=1799 exclusiveTo=[4965, 4967, 4968] breadcrumbForQuestId=1799

## 1160 Test of Lore  [ql 36 req 25] xp=2100 DUNGEON
- start: Parqual Fintallas(npc 4488) @ Undercity 57.8,65.4
- end: Parqual Fintallas @ Undercity 57.8,65.4
- obj: Find The Beginnings of the Undead Threat, and return it to Parqual Fintallas in Undercity.
  - loot:Beginnings of the Undead Threat: object Beginnings of the Undead Threat @ ?
- chain: preQuestSingle=[1159] nextQuestInChain=6628

## 1394 Final Passage  [ql 36 req 25] xp=4200 
- start: Parqual Fintallas(npc 4488) @ Undercity 57.8,65.4
- end: Dorn Plainstalker @ Thousand Needles 54.0,41.5
- obj: Speak to Dorn Plainstalker in Thousand Needles.
- chain: preQuestSingle=[6628]

## 1164 To Steal From Thieves  [ql 36 req 27] xp=2800 
- start: Genavie Callow(npc 4486) @ Undercity 63.8,49.5
- end: Genavie Callow @ Undercity 63.8,49.5
- obj: Bring Kenata, Fardel, and Marcel Dabyrie's Heads to Genavie Callow in Undercity.
  - drop:Kenata's Head: Kenata Dabyrie L35-35 normal @ Arathi Highlands 56.4,36.1
  - drop:Marcel's Head: Marcel Dabyrie L34-34 normal @ Arathi Highlands 54.2,38.1
  - drop:Fardel's Head: Fardel Dabyrie L33-33 normal @ Arathi Highlands 55.7,38.5

## 6521 An Unholy Alliance  [ql 36 req 28] xp=4200 DUNGEON ELITE
- start: Varimathras(npc 2425) @ Undercity 56.2,92.2
- end: Varimathras @ Undercity 56.2,92.2
- obj: Bring Ambassador Malcin's Head to Varimathras in the Undercity.
  - drop:Ambassador Malcin's Head: Ambassador Malcin L36-36 elite @ The Barrens 48.0,93.5
- chain: preQuestSingle=[6522]

## 1947 Journey to the Marsh  [ql 38 req 30] xp=285 CLASS:128
- start: Ursyn Ghull(npc 3048) @ Thunder Bluff 25.7,14.2; Anastasia Hartwell(npc 4568) @ Undercity 85.1,10.0; Deino(npc 5885) @ Orgrimmar 38.5,86.1; Bink(npc 5144) @ Ironforge 27.2,8.3; Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Speak with Tabetha.

## 495 The Crown of Will  [ql 39 req 34] xp=300 
- start: Sharlindra(npc 2227) @ Undercity 57.6,93.8
- end: Melisara @ Hillsbrad Foothills 62.6,20.6
- obj: Report to Melisara at Tarren Mill in the Hillsbrad Foothills.
- chain: nextQuestInChain=518 breadcrumbForQuestId=518

## 737 Forbidden Knowledge  [ql 40 req 30] xp=2350 
- start: Gerrig Bonegrip(npc 2786) @ Ironforge 50.8,5.6; Keeper Bel'dugur(npc 2934) @ Undercity 53.7,54.5
- end: Theldurin the Lost @ Badlands 51.2,76.8
- obj: Bring Yagyin's Digest to Theldurin.
- chain: preQuestSingle=[735, 736]

## 1953 Return to the Marsh  [ql 40 req 35] xp=315 CLASS:128
- start: Ursyn Ghull(npc 3048) @ Thunder Bluff 25.7,14.2; Anastasia Hartwell(npc 4568) @ Undercity 85.1,10.0; Deino(npc 5885) @ Orgrimmar 38.5,86.1; Bink(npc 5144) @ Ironforge 27.2,8.3; Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Speak with Tabetha.
- chain: nextQuestInChain=1954 breadcrumbForQuestId=1954

## 97884 Armory of Sunnyglade  [ql 40 req 36] xp=3150 
- start: Mirelle Tremayne(npc 5819) @ Undercity 61.6,28.9
- end: Mirelle Tremayne @ Undercity 61.6,28.9
- obj: Travel to Sunnyglade in the Riverglades and recover the tome of Tremayne Family Blacksmithing Techniques.
  - loot:Tremayne Family Blacksmithing Techniques: object Tremayne Family Blacksmithing Techniques @ Riverglades 46.9,49.9

## 4489 Summon Felsteed  [ql 40 req 40] xp=315 CLASS:256
- start: Kaal Soulreaper(npc 4563) @ Undercity 86.2,15.9
- end: Strahad Farsan @ The Barrens 62.6,35.5
- obj: Speak to Strahad Farsan in Ratchet.
- chain: nextQuestInChain=4490 exclusiveTo=[3631, 4487, 4488]

## 97022 Report to Danitha  [ql 40 req 40] xp=780 CLASS:2 RACE:16
- start: Garen Largo(npc 260093) @ Undercity 47.5,15.0; Alodan the Hopeful(npc 246344) @ Thunder Bluff 25.4,14.6
- end: Danitha Morr @ Tirisfal Glades 22.1,44.7
- obj: Speak with Danitha Morr at Bandarion Keep.
- chain: nextQuestInChain=94971

## 1048 Into The Scarlet Monastery  [ql 42 req 33] xp=5150 DUNGEON ELITE
- start: Varimathras(npc 2425) @ Undercity 56.2,92.2
- end: Varimathras @ Undercity 56.2,92.2
- obj: Kill High Inquisitor Whitemane, Scarlet Commander Mograine, Herod, the Scarlet Champion and Houndmaster Loksey and then report back to Varimathras in the Undercity.
  - kill: High Inquisitor Whitemane L42-42 elite @ ?
  - kill: Scarlet Commander Mograine L42-42 elite @ ?
  - kill: Herod L40-40 elite @ ?
  - kill: Houndmaster Loksey L34-34 elite @ ?

## 3341 Bring the End  [ql 42 req 37] xp=4300 DUNGEON ELITE
- start: Andrew Brownell(npc 2308) @ Undercity 74.0,33.3
- end: Andrew Brownell @ Undercity 74.0,33.3
- obj: Andrew Brownell wants you to kill Amnennar the Coldbringer and return his skull.
  - drop:Skull of the Coldbringer: Amnennar the Coldbringer L41-41 elite @ ?

## 2342 Reclaimed Treasures  [ql 43 req 33] xp=3600 DUNGEON
- start: Patrick Garrett(npc 5651) @ Undercity 62.3,48.6
- end: Patrick Garrett @ Undercity 62.3,48.6
- obj: Get Patrick Garrett's family treasure from their family chest in the South Common Hall of Uldaman, and bring it to him in the Undercity.
  - loot:Garrett Family Treasure: object Garrett Family Chest @ Badlands 34.2,18.6

## 736 The Star, the Hand and the Heart  [ql 44 req 30] xp=5600 ELITE
- start: Keeper Bel'dugur(npc 2934) @ Undercity 53.7,54.5
- end: Keeper Bel'dugur @ Undercity 53.7,54.5
- obj: Bring the items on Bel'dugur's Note to Keeper Bel'dugur in the Undercity.
  - drop:Star of Xil'yeh: Grel'borg the Miser L39-39 elite @ Alterac Mountains 35.6,54.4
  - drop:Hand of Dagun: Dagun the Ravenous L43-43 elite @ Dustwallow Marsh 59.7,10.1
  - drop:The Legacy Heart: Mogh the Undying L44-44 elite @ Stranglethorn Vale 47.7,44.2
- chain: preQuestSingle=[728] nextQuestInChain=737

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

## 232 Errand for Apothecary Zinge  [ql 45 req 38] xp=390 
- start: Apothecary Zinge(npc 5204) @ Undercity 50.1,68.0
- end: Alessandro Luca @ Undercity 58.6,54.7
- obj: Take the purchase order to Alessandro Luca in the Undercity.
- chain: nextQuestInChain=238

## 238 Errand for Apothecary Zinge  [ql 45 req 38] xp=390 
- start: Alessandro Luca(npc 7683) @ Undercity 58.6,54.7
- end: Apothecary Zinge @ Undercity 50.1,68.0
- obj: Bring the Field Sampling Kit to Apothecary Zinge in the Undercity.
- chain: preQuestSingle=[232] nextQuestInChain=243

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

## 243 Into the Field  [ql 46 req 38] xp=2000 
- start: Apothecary Zinge(npc 5204) @ Undercity 50.1,68.0
- end: Chief Engineer Bilgewhizzle @ Tanaris 52.5,28.5
- obj: Speak to Chief Engineer Bilgewhizzle in Gadgetzan about getting a power source for the testing kit.
- chain: preQuestSingle=[238] nextQuestInChain=379

## 864 Return to Apothecary Zinge  [ql 46 req 38] xp=5050 
- start: Chief Engineer Bilgewhizzle(npc 7407) @ Tanaris 52.5,28.5
- end: Apothecary Zinge @ Undercity 50.1,68.0
- obj: Bring the Sealed Field Testing Kit to Apothecary Zinge in the Undercity.
- chain: preQuestSingle=[654]

## 2861 Tabetha's Task  [ql 46 req 40] xp=405 DUNGEON
- start: Anastasia Hartwell(npc 4568) @ Undercity 85.1,10.0; Bink(npc 5144) @ Ironforge 27.2,8.3; Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Deino(npc 5885) @ Orgrimmar 38.5,86.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Speak with Tabetha in Dustwallow Marsh.
- chain: nextQuestInChain=2846 breadcrumbForQuestId=2846

## 3526 Goblin Engineering  [ql 47 req 30] xp=420 PROF
- start: Graham Van Talen(npc 4586) @ Undercity 75.3,73.1
- end: Nixx Sprocketspring @ Tanaris 52.5,27.3
- obj: If you wish to learn more about Goblin Engineering, take the Manual of Engineering Disciplines to Nixx Sprocketspring in Gadgetzan.
- chain: nextQuestInChain=3638 exclusiveTo=[3629, 3633, 4181, 3640, 3642]

## 3635 Gnome Engineering  [ql 47 req 30] xp=420 PROF
- start: Graham Van Talen(npc 4586) @ Undercity 75.3,73.1
- end: Oglethorpe Obnoticus @ Stranglethorn Vale 28.4,76.3
- obj: If you wish to learn more about Gnome Engineering, take the Manual of Engineering Disciplines to Oglethorpe Obnoticus in Booty Bay.
- chain: nextQuestInChain=3642 exclusiveTo=[3630, 3632, 3634, 3637, 3638, 3640]

## 2995 Lines of Communication  [ql 47 req 42] xp=3150 
- start: Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9
- end: Oran Snakewrithe @ Undercity 73.1,32.9
- obj: Oran Snakewrithe in Undercity wants you to travel to the Hinterlands and burn the Highvale Records, Highvale Report, and Highvale Notes.

## 8273 Oran's Gratitude  [ql 47 req 42] xp=4200 
- start: Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9
- end: Oran Snakewrithe @ Undercity 73.1,32.9
- chain: preQuestSingle=[2782]

## 3784 Assisting Arch Druid Runetotem  [ql 50 req 47] xp=470 
- start: Innkeeper Norman(npc 6741) @ Undercity 67.7,37.9
- end: Arch Druid Hamuul Runetotem @ Thunder Bluff 78.6,28.6
- obj: Speak with Arch Druid Hamuul Runetotem in Thunder Bluff.
- chain: nextQuestInChain=3761 exclusiveTo=[936, 3762] breadcrumbForQuestId=3761

## 5094 A Call to Arms: The Plaguelands!  [ql 50 req 50] xp=470 
- start: Harbinger Balthazad(npc 10879) @ Undercity 63.9,44.1
- end: High Executor Derrington @ Tirisfal Glades 83.1,68.9
- obj: Seek out High Executor Derrington. His base camp is located at the Bulwark, east of Tirisfal Glade and the Undercity.
- chain: nextQuestInChain=5096 exclusiveTo=[5093, 5095] breadcrumbForQuestId=5096

## 8417 A Troubled Spirit  [ql 50 req 50] xp=510 CLASS:1
- start: Torm Ragetotem(npc 3041) @ Thunder Bluff 57.2,87.4; Sorek(npc 3354) @ Orgrimmar 80.4,32.4; Christoph Walker(npc 4593) @ Undercity 46.9,15.2; Kelv Sternhammer(npc 5113) @ Ironforge 70.3,90.7; Wu Shen(npc 5479) @ Stormwind City 80.5,59.9; Darnath Bladesinger(npc 7315) @ Darnassus 58.9,35.4
- end: Fallen Hero of the Horde @ Swamp Of Sorrows 34.3,66.1
- obj: Speak with the Fallen Hero of the Horde at the entrance to the Blasted Lands.
- chain: nextQuestInChain=8423 breadcrumbForQuestId=8423

## 91734 Remote Contact  [ql 52 req 44] xp=510 
- start: Andron Gant(npc 6522) @ Undercity 54.8,76.3
- end: Jediga @ Azshara 22.6,51.4
- obj: Speak to Jediga in Azshara.
- chain: exclusiveTo=[91735, 91737]

## 3564 Andron's Payment to Jediga  [ql 52 req 45] xp=6350 
- start: Andron Gant(npc 6522) @ Undercity 54.8,76.3
- end: Jediga @ Azshara 22.6,51.4
- obj: Deliver Andron's Note to Jediga in Azshara.
- chain: preQuestSingle=[3542]

## 3568 Seeping Corruption  [ql 52 req 45] xp=2550 
- start: Chemist Cuely(npc 8390) @ Undercity 48.7,71.4
- end: Chemist Cuely @ Undercity 48.7,71.4
- obj: Fill all 4 Empty Vials at the tide pools along the coast of the Ruins of Eldarath in Azshara before returning to Chemist Cuely.
  - loot:Filled Vial Labeled #1: object the First Tide Pool @ Azshara 48.0,61.0
  - loot:Filled Vial Labeled #2: object the Second Tide Pool @ Azshara 47.8,51.4
  - loot:Filled Vial Labeled #3: object the Third Tide Pool @ Azshara 48.6,48.5
  - loot:Filled Vial Labeled #4: object the Fourth Tide Pool @ Azshara 47.4,46.2
- chain: nextQuestInChain=3569

## 3569 Seeping Corruption  [ql 52 req 45] xp=510 
- start: Chemist Cuely(npc 8390) @ Undercity 48.7,71.4
- end: Thersa Windsong @ Undercity 49.0,70.8
- obj: Give Cuely's Elixir to Thersa Windsong in Undercity.
- chain: preQuestSingle=[3568] nextQuestInChain=3570

## 3570 Seeping Corruption  [ql 52 req 45] xp=5100 
- start: Chemist Cuely(npc 8390) @ Undercity 48.7,71.4
- end: Chemist Cuely @ Undercity 48.7,71.4
- chain: preQuestSingle=[3569]

## 4293 A Sample of Slime...  [ql 52 req 48] xp=5100 
- start: Chemist Fuely(npc 10136) @ Undercity 47.5,73.3
- end: Chemist Fuely @ Undercity 47.5,73.3
- obj: Gather Felwood Slime Samples from any of the slimes in Felwood. Then, using the Testing Equipment next to Chemist Fuely in Undercity, see which of your samples are the most corrupt. Bring 5 of the Cor
  - loot:Corrupted Felwood Sample: object Testing Equipment @ Undercity 47.9,73.5
- chain: childQuests=[4661]

## 4561 Testing for Impurities - Un'Goro Crater  [ql 52 req 48] xp=None REPEAT
- start: Testing Equipment(object 175265) @ Undercity 47.7,73.6
- end: Testing Equipment @ Undercity 47.7,73.6
  - drop:Un'Goro Slime Sample: Muculent Ooze L48-50 normal @ Un Goro Crater 67.7,37.8
  - drop:Un'Goro Slime Sample: Primal Ooze L50-52 normal @ Un Goro Crater 52.0,55.4
  - drop:Un'Goro Slime Sample: Glutinous Ooze L52-54 normal @ Un Goro Crater 35.3,53.1

## 4661 Testing for Corruption - Felwood  [ql 52 req 48] xp=None REPEAT
- start: Testing Equipment(object 174848) @ Undercity 47.9,73.5
- end: Testing Equipment @ Undercity 47.9,73.5
  - drop:Felwood Slime Sample: Cursed Ooze L49-50 normal @ Felwood 40.4,69.6
  - drop:Felwood Slime Sample: Tainted Ooze L51-52 normal @ Felwood 40.5,51.7
  - drop:Felwood Slime Sample: The Ongar L51-51 rare @ Felwood 42.2,49.9
  - drop:Felwood Slime Sample: ? LNone-None  @ ?

## 5049 The Jeremiah Blues  [ql 52 req 50] xp=5100 
- start: Royal Overseer Bauhaus(npc 10781) @ Undercity 69.8,43.2
- end: Jeremiah Payson @ Undercity 67.6,44.2
- obj: Find Jeremiah Payson in the Undercity and see if he is in fact Jeremiah Felstone. If he is, then perhaps he'd like the package Janice Felstone made for him.
- chain: preQuestSingle=[5023] nextQuestInChain=5050

## 5050 Good Luck Charm  [ql 52 req 50] xp=2550 
- start: Ol' Emma(npc 3520) @ Stormwind City 60.2,57.0; Jeremiah Payson(npc 8403) @ Undercity 67.6,44.2
- end: Janice Felstone @ Western Plaguelands 38.4,54.0
- obj: Return to Janice Felstone in Western Plaguelands her Good Luck Half-Charm.
- chain: preQuestSingle=[5048, 5049] nextQuestInChain=5051

## 8233 A Simple Request  [ql 52 req 50] xp=510 CLASS:8
- start: Osborne the Night Man(npc 918) @ Stormwind City 77.4,65.3; Ormok(npc 3328) @ Orgrimmar 43.9,54.6; Syurna(npc 4163) @ Darnassus 37.0,21.9; Miles Dexter(npc 4583) @ Undercity 85.2,71.6; Hulfdan Blackbeard(npc 5165) @ Ironforge 52.0,14.8; Fenthwick(npc 5167) @ Ironforge 51.5,15.3
- end: Lord Jorach Ravenholdt @ Alterac Mountains 86.0,78.9
- obj: Speak with Lord Jorach Ravenholdt in Ravenholdt Manor.
- chain: nextQuestInChain=8234 breadcrumbForQuestId=8234

## 8250 Magecraft  [ql 52 req 50] xp=510 CLASS:128
- start: Maginor Dumas(npc 331) @ Stormwind City 49.2,87.8; Archmage Shymm(npc 3047) @ Thunder Bluff 22.8,14.5; Pierce Shackleton(npc 4567) @ Undercity 85.5,13.5; Uthel'nay(npc 7311) @ Orgrimmar 39.2,86.3; Dink(npc 7312) @ Ironforge 27.2,8.6
- end: Sanath Lim-yo @ Azshara 28.1,50.1
- obj: Seek out Sanath Lim-yo and gain passage to see Archmage Xylem.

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

## 4642 Melding of Influences  [ql 55 req 48] xp=7050 
- start: Chemist Fuely(npc 10136) @ Undercity 47.5,73.3
- end: Chemist Fuely @ Undercity 47.5,73.3
- obj: Bring a Merged Ooze Sample to Chemist Fuely in Undercity.
  - drop:Merged Ooze Sample: Primal Ooze L50-52 normal @ Un Goro Crater 52.0,55.4
  - drop:Merged Ooze Sample: Gargantuan Ooze L50-51 normal @ Un Goro Crater 53.7,38.8
- chain: preQuestGroup=[4293, 4294]

## 4133 Vivian Lagrave  [ql 55 req 50] xp=560 DUNGEON
- start: Apothecary Zinge(npc 5204) @ Undercity 50.1,68.0
- end: Shadowmage Vivian Lagrave @ Badlands 2.9,47.8
- obj: Speak with Shadowmaster Vivian Lagrave in Kargath.
- chain: nextQuestInChain=4134 breadcrumbForQuestId=4134

## 1004 The New Frontier  [ql 55 req 54] xp=560 
- start: Harbinger Balthazad(npc 10879) @ Undercity 63.9,44.1
- end: Arch Druid Hamuul Runetotem @ Thunder Bluff 78.6,28.6
- obj: Speak with Arch Druid Hamuul Runetotem on the Elder Rise of Thunder Bluff about the Cenarion Circle's call to explore the frontiers of Kalimdor.
- chain: nextQuestInChain=1123 exclusiveTo=[1000, 1018]

## 4294 ... and a Batch of Ooze  [ql 56 req 48] xp=5800 
- start: Chemist Fuely(npc 10136) @ Undercity 47.5,73.3
- end: Chemist Fuely @ Undercity 47.5,73.3
- obj: Gather Un'Goro Slime Samples from any of the slimes in Un'Goro Crater. Then, using the Testing Equipment next to Chemist Fuely in Undercity, see which of your samples are the most pure. Bring 5 of the
  - loot:Pure Un'Goro Sample: object Testing Equipment @ Undercity 47.7,73.6
- chain: childQuests=[4561]

## 5961 The Champion of the Banshee Queen  [ql 56 req 54] xp=1450 
- start: Lady Sylvanas Windrunner(npc 10181) @ Undercity 58.0,91.8
- end: Nathanos Blightcaller @ Eastern Plaguelands 22.2,63.5
- obj: Speak with Nathanos Blightcaller in the Eastern Plaguelands. He is said to have taken up residence at the Marris Stead.
- obj: 

## 7492 Camp Mojache  [ql 57 req 54] xp=1500 DUNGEON
- start: Harbinger Balthazad(npc 10879) @ Undercity 63.9,44.1; Warcaller Gorlach(npc 10880) @ Orgrimmar 37.7,75.2; Bluff Runner Windstrider(npc 10881) @ Thunder Bluff 44.3,58.8
- end: Talo Thornhoof @ Feralas 76.2,43.8
- obj: Speak with Talo Thornhoof at Camp Mojache in Feralas.
- chain: nextQuestInChain=7489 breadcrumbForQuestId=7489

## 97000 Grain of Memory  [ql 57 req 54] xp=3000 
- start: Abigail Sawyer(npc 4604) @ Undercity 54.7,38.8
- end: Old Wardrobe @ Mount Hyjal 33.3,41.0
- obj: Search Hyjal's destroyed Alliance camps for signs of Abigail Sawyer's father, Lawrence.

## 97007 Wood Remains  [ql 57 req 54] xp=4500 
- start: Royal Overseer Bauhaus(npc 10781) @ Undercity 69.8,43.2
- end: Abigail Sawyer @ Undercity 54.7,38.8
- obj: Return the notarized Sawyer Family Ledger to Abigail Sawyer in the War Quarter.

## 8648 Darkcore the Elder  [ql 60 req 1] xp=None 
- start: Elder Darkcore(npc 15564) @ Undercity 66.6,38.2
- end: Elder Darkcore @ Undercity 66.6,38.2

## 8793 The Horde Needs Your Help!  [ql 60 req 1] xp=9950 
- start: Senior Sergeant Grimsford(npc 15703) @ Undercity 62.8,49.2
- end: Warlord Gorchuk @ Orgrimmar 30.3,67.6
- obj: Speak with Warlord Gorchuk in Orgrimmar's Valley of Spirits.
- chain: exclusiveTo=[8792, 8794]

## 8816 One Commendation Signet  [ql 60 req 1] xp=None REPEAT
- start: Darkspear Commendation Officer(npc 15737) @ Orgrimmar 30.0,70.1; Officer Gothena(npc 15768) @ Undercity 61.9,45.3
- end: Officer Gothena @ Undercity 61.9,45.3
- chain: nextQuestInChain=8840

## 8824 Ten Commendation Signets  [ql 60 req 1] xp=None REPEAT
- start: Darkspear Commendation Officer(npc 15737) @ Orgrimmar 30.0,70.1; Officer Gothena(npc 15768) @ Undercity 61.9,45.3
- end: Officer Gothena @ Undercity 61.9,45.3
- chain: nextQuestInChain=8841

## 8840 One Commendation Signet  [ql 60 req 1] xp=None REPEAT
- start: Officer Gothena(npc 15768) @ Undercity 61.9,45.3
- end: Officer Gothena @ Undercity 61.9,45.3
- chain: preQuestSingle=[8816]

## 8841 Ten Commendation Signets  [ql 60 req 1] xp=None REPEAT
- start: Officer Gothena(npc 15768) @ Undercity 61.9,45.3
- end: Officer Gothena @ Undercity 61.9,45.3
- chain: preQuestSingle=[8824]

## 8867 Lunar Fireworks  [ql 60 req 1] xp=None 
- start: Lunar Festival Harbinger(npc 15895) @ Undercity 65.6,36.0
- end: Lunar Festival Harbinger @ Undercity 65.6,36.0
- obj: Launch 8 Lunar Fireworks and 2 Cluster Fireworks and return to a Lunar Festival Harbinger at any capital city.
- chain: nextQuestInChain=8883 breadcrumbs=[8870, 8871, 8872, 8873, 8874, 8875]

## 8873 The Lunar Festival  [ql 60 req 1] xp=None 
- start: Lunar Festival Herald(npc 15891) @ Undercity 66.7,43.4
- end: Lunar Festival Harbinger @ Undercity 65.6,36.0
- obj: Talk to the Lunar Festival Harbinger in the Valley of Wisdom in Orgrimmar. You can also talk to Lunar Festival Harbingers in other capital cities.
- chain: nextQuestInChain=8867 exclusiveTo=[8874, 8875] breadcrumbForQuestId=8867

## 8883 Valadar Starsong  [ql 60 req 1] xp=660 
- start: Lunar Festival Harbinger(npc 15895) @ Undercity 65.6,36.0
- end: Valadar Starsong @ Moonglade 53.6,35.3
- obj: Use your Lunar Festival Invitation in the moonlight to travel to Moonglade. Speak with Valadar Starsong in Nighthaven when you arrive.
- chain: preQuestSingle=[8867]

## 8904 Dangerous Love  [ql 60 req 1] xp=None 
- start: Fenstad Argyle(npc 16108) @ Undercity 66.7,44.7
- end: Fenstad Argyle @ Undercity 66.7,44.7
- obj: Get a Guardian's Moldy Card and bring it to Fenstad Argyle in the Undercity.
- chain: nextQuestInChain=8979 exclusiveTo=[8900, 8901, 8902]

## 8979 Fenstad's Hunch  [ql 60 req 1] xp=None 
- start: Fenstad Argyle(npc 16108) @ Undercity 66.7,44.7
- end: Apothecary Zinge @ Undercity 50.1,68.0
- obj: Bring 1 Cologne Bottle and 1 Perfume Bottle to Apothecary Zinge in the Undercity's Apothecarium.
- chain: preQuestSingle=[8900, 8901, 8902, 8904] nextQuestInChain=8980

## 8980 Zinge's Assessment  [ql 60 req 1] xp=None 
- start: Apothecary Zinge(npc 5204) @ Undercity 50.1,68.0
- end: Fenstad Argyle @ Undercity 66.7,44.7
- obj: Return to Fenstad Argyle outside the bank in the Undercity.
- chain: preQuestSingle=[8979] nextQuestInChain=8982

## 8981 Gift Giving  [ql 60 req 1] xp=None REPEAT
- start: Kwee Q. Peddlefeet(npc 16075) @ Undercity 55.2,90.0
- end: Kwee Q. Peddlefeet @ Undercity 55.2,90.0

## 8982 Tracing the Source  [ql 60 req 1] xp=None 
- start: Fenstad Argyle(npc 16108) @ Undercity 66.7,44.7
- end: Innkeeper Norman @ Undercity 67.7,37.9
- obj: Speak with Innkeeper Norman in the Undercity.
- chain: preQuestSingle=[8980] nextQuestInChain=8983

## 8983 Tracing the Source  [ql 60 req 1] xp=None 
- start: Innkeeper Norman(npc 6741) @ Undercity 67.7,37.9
- end: Mara Rennick @ Undercity 70.7,29.2
- obj: Speak with Mara Rennick at the tailor's shop in the Undercity's Mage Quarter.
- chain: preQuestSingle=[8982] nextQuestInChain=8984

## 8984 The Source Revealed  [ql 60 req 1] xp=None 
- start: Mara Rennick(npc 16109) @ Undercity 70.7,29.2
- end: Apothecary Staffron Lerent @ Alterac Mountains 89.4,74.9
- obj: Find Apothecary Staffron Lerent in the Hillsbrad Foothills past Ravenholdt Manor.
- chain: preQuestSingle=[8983] nextQuestInChain=9029 exclusiveTo=[9028]

## 9368 The Festival of Fire  [ql 60 req 1] xp=None 
- start: Festival Talespinner(npc 16818) @ Undercity 66.5,37.8
- end: Festival Talespinner @ Undercity 66.5,37.8
- obj: Touch the bonfires within Orgrimmar, Thunder Bluff, and the Undercity, then speak to a Festival Talespinner within the capital cities.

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

## 7024 Great-father Winter is Here!  [ql 60 req 10] xp=660 
- start: Nardstrum Copperpinch(npc 13429) @ Undercity 68.2,38.9
- end: Great-father Winter @ Orgrimmar 52.5,69.2
- obj: Speak with Greatfather Winter; he is located near the Smokywood Pastures vendor area in Orgrimmar.
- chain: nextQuestInChain=6962 exclusiveTo=[6961, 7021] breadcrumbForQuestId=6962

## 8354 Chicken Clucking for a Mint  [ql 60 req 10] xp=None REPEAT
- start: Innkeeper Norman(npc 6741) @ Undercity 67.7,37.9
- end: Innkeeper Norman @ Undercity 67.7,37.9
- obj: Do a chicken emote at Innkeeper Norman, and in exchange you'll receive an Undercity Mint!
  - kill: Innkeeper Norman L30-30 normal @ Undercity 67.7,37.9

## 7813 A Donation of Wool  [ql 60 req 12] xp=660 
- start: Ralston Farnsley(npc 14729) @ Undercity 71.7,29.2
- end: Ralston Farnsley @ Undercity 71.7,29.2
  - loot:Wool Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Wool Cloth: object 2847 @ ?
  - loot:Wool Cloth: object Battered Chest @ Redridge Mountains 24.2,48.6
  - loot:Wool Cloth: object Solid Chest @ Wetlands 36.3,44.6
  - loot:Wool Cloth: object Armor Crate @ Darkshore 44.8,31.0
  - loot:Wool Cloth: object 3714 @ ?

## 7814 A Donation of Silk  [ql 60 req 26] xp=1650 
- start: Ralston Farnsley(npc 14729) @ Undercity 71.7,29.2
- end: Ralston Farnsley @ Undercity 71.7,29.2
  - loot:Silk Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Silk Cloth: object Battered Chest @ Redridge Mountains 24.2,48.6
  - loot:Silk Cloth: object Solid Chest @ Wetlands 36.3,44.6
  - loot:Silk Cloth: object Solid Chest @ Duskwood 50.9,62.2
  - loot:Silk Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Silk Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4

## 7817 A Donation of Mageweave  [ql 60 req 40] xp=3300 
- start: Ralston Farnsley(npc 14729) @ Undercity 71.7,29.2
- end: Ralston Farnsley @ Undercity 71.7,29.2
  - loot:Mageweave Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Mageweave Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 39.3,57.9
  - loot:Mageweave Cloth: object 105570 @ ?
  - loot:Mageweave Cloth: object Horde Chest @ Arathi Highlands 61.0,57.0

## 7818 A Donation of Runecloth  [ql 60 req 50] xp=6600 
- start: Ralston Farnsley(npc 14729) @ Undercity 71.7,29.2
- end: Ralston Farnsley @ Undercity 71.7,29.2
  - loot:Runecloth: object 181800 @ ?
  - loot:Runecloth: object 181802 @ ?
  - loot:Runecloth: object 181804 @ ?
- chain: preQuestGroup=[7813, 7814, 7817] nextQuestInChain=7819

## 7819 Additional Runecloth  [ql 60 req 50] xp=None REPEAT
- start: Ralston Farnsley(npc 14729) @ Undercity 71.7,29.2
- end: Ralston Farnsley @ Undercity 71.7,29.2
  - loot:Runecloth: object 181800 @ ?
  - loot:Runecloth: object 181802 @ ?
  - loot:Runecloth: object 181804 @ ?
- chain: preQuestSingle=[7818]

## 9154 Light's Hope Chapel  [ql 60 req 50] xp=None 
- start: Argent Recruiter(npc 16241) @ Ironforge 31.9,64.9; Argent Scout(npc 16255) @ Undercity 66.2,47.0
- end: Keeper of the Rolls @ Eastern Plaguelands 71.2,50.5
- obj: Deliver the Call to Arms Announcement to the Keeper of the Rolls at Light's Hope Chapel in the Eastern Plaguelands.

## 9320 Major Mana Potion  [ql 60 req 50] xp=None REPEAT ELITE
- start: Argent Outfitter(npc 16787) @ Undercity 65.2,46.1
- end: Argent Outfitter @ Undercity 65.2,46.1
  - drop:Necrotic Rune: Lumbering Horror L1-1 rare @ ?
  - drop:Necrotic Rune: Ghoul Berserker L59-60 normal @ ?
  - drop:Necrotic Rune: Shadow of Doom L60-60 elite @ Tanaris 45.9,47.9
  - drop:Necrotic Rune: Spectral Soldier L59-60 normal @ ?
  - drop:Necrotic Rune: Skeletal Shocktrooper L59-60 normal @ ?
  - drop:Necrotic Rune: Spirit of the Damned L61-61 rare @ ?
  - drop:Necrotic Rune: Bone Witch L61-61 rare @ ?
  - drop:Necrotic Rune: Flameshocker L53-55 elite @ ?
- chain: preQuestSingle=[9153]

## 9333 Argent Dawn Gloves  [ql 60 req 50] xp=None REPEAT ELITE
- start: Argent Outfitter(npc 16787) @ Undercity 65.2,46.1
- end: Argent Outfitter @ Undercity 65.2,46.1
  - drop:Necrotic Rune: Lumbering Horror L1-1 rare @ ?
  - drop:Necrotic Rune: Ghoul Berserker L59-60 normal @ ?
  - drop:Necrotic Rune: Shadow of Doom L60-60 elite @ Tanaris 45.9,47.9
  - drop:Necrotic Rune: Spectral Soldier L59-60 normal @ ?
  - drop:Necrotic Rune: Skeletal Shocktrooper L59-60 normal @ ?
  - drop:Necrotic Rune: Spirit of the Damned L61-61 rare @ ?
  - drop:Necrotic Rune: Bone Witch L61-61 rare @ ?
  - drop:Necrotic Rune: Flameshocker L53-55 elite @ ?
- chain: preQuestSingle=[9153]

## 9334 Blessed Wizard Oil  [ql 60 req 50] xp=None REPEAT ELITE
- start: Argent Outfitter(npc 16787) @ Undercity 65.2,46.1
- end: Argent Outfitter @ Undercity 65.2,46.1
  - drop:Necrotic Rune: Lumbering Horror L1-1 rare @ ?
  - drop:Necrotic Rune: Ghoul Berserker L59-60 normal @ ?
  - drop:Necrotic Rune: Shadow of Doom L60-60 elite @ Tanaris 45.9,47.9
  - drop:Necrotic Rune: Spectral Soldier L59-60 normal @ ?
  - drop:Necrotic Rune: Skeletal Shocktrooper L59-60 normal @ ?
  - drop:Necrotic Rune: Spirit of the Damned L61-61 rare @ ?
  - drop:Necrotic Rune: Bone Witch L61-61 rare @ ?
  - drop:Necrotic Rune: Flameshocker L53-55 elite @ ?
- chain: preQuestSingle=[9153]

## 9335 Consecrated Sharpening Stones  [ql 60 req 50] xp=None REPEAT ELITE
- start: Argent Outfitter(npc 16787) @ Undercity 65.2,46.1
- end: Argent Outfitter @ Undercity 65.2,46.1
  - drop:Necrotic Rune: Lumbering Horror L1-1 rare @ ?
  - drop:Necrotic Rune: Ghoul Berserker L59-60 normal @ ?
  - drop:Necrotic Rune: Shadow of Doom L60-60 elite @ Tanaris 45.9,47.9
  - drop:Necrotic Rune: Spectral Soldier L59-60 normal @ ?
  - drop:Necrotic Rune: Skeletal Shocktrooper L59-60 normal @ ?
  - drop:Necrotic Rune: Spirit of the Damned L61-61 rare @ ?
  - drop:Necrotic Rune: Bone Witch L61-61 rare @ ?
  - drop:Necrotic Rune: Flameshocker L53-55 elite @ ?
- chain: preQuestSingle=[9153]

## 9336 Major Healing Potion  [ql 60 req 50] xp=None REPEAT ELITE
- start: Argent Outfitter(npc 16787) @ Undercity 65.2,46.1
- end: Argent Outfitter @ Undercity 65.2,46.1
  - drop:Necrotic Rune: Lumbering Horror L1-1 rare @ ?
  - drop:Necrotic Rune: Ghoul Berserker L59-60 normal @ ?
  - drop:Necrotic Rune: Shadow of Doom L60-60 elite @ Tanaris 45.9,47.9
  - drop:Necrotic Rune: Spectral Soldier L59-60 normal @ ?
  - drop:Necrotic Rune: Skeletal Shocktrooper L59-60 normal @ ?
  - drop:Necrotic Rune: Spirit of the Damned L61-61 rare @ ?
  - drop:Necrotic Rune: Bone Witch L61-61 rare @ ?
  - drop:Necrotic Rune: Flameshocker L53-55 elite @ ?
- chain: preQuestSingle=[9153]

## 9339 A Thief's Reward  [ql 60 req 50] xp=None 
- start: Festival Talespinner(npc 16818) @ Undercity 66.5,37.8
- end: Festival Talespinner @ Undercity 66.5,37.8
- chain: preQuestGroup=[9330, 9331, 9332]

## 9343 Tabard of the Argent Dawn  [ql 60 req 50] xp=None REPEAT ELITE
- start: Argent Outfitter(npc 16787) @ Undercity 65.2,46.1
- end: Argent Outfitter @ Undercity 65.2,46.1
  - drop:Necrotic Rune: Lumbering Horror L1-1 rare @ ?
  - drop:Necrotic Rune: Ghoul Berserker L59-60 normal @ ?
  - drop:Necrotic Rune: Shadow of Doom L60-60 elite @ Tanaris 45.9,47.9
  - drop:Necrotic Rune: Spectral Soldier L59-60 normal @ ?
  - drop:Necrotic Rune: Skeletal Shocktrooper L59-60 normal @ ?
  - drop:Necrotic Rune: Spirit of the Damned L61-61 rare @ ?
  - drop:Necrotic Rune: Bone Witch L61-61 rare @ ?
  - drop:Necrotic Rune: Flameshocker L53-55 elite @ ?
- chain: preQuestSingle=[9153]

## 97006 Notarized Claim  [ql 60 req 54] xp=660 
- start: Abigail Sawyer(npc 4604) @ Undercity 54.7,38.8
- end: Royal Overseer Bauhaus @ Undercity 69.8,43.2
- obj: Take the Sawyer Family Ledger to Royal Overseer Bauhaus in Undercity's Trade Quarter.

## 95926 The Dark Crystal  [ql 60 req 55] xp=None 
- start: Master Apothecary Faranell(npc 2055) @ Undercity 48.8,69.3
- end: Master Apothecary Faranell @ Undercity 48.8,69.3
- obj: Gather a colorless Drained Crystal Fragment near the Achromatic Crystal in the Shaper's Terrace.
  - loot:Drained Crystal Fragment: object 648579 @ ?

## 97049 Essence of Seeping Slimes  [ql 60 req 55] xp=None ELITE
- start: Chemist Fuely(npc 10136) @ Undercity 47.5,73.3
- end: Chemist Fuely @ Undercity 47.5,73.3
- obj: Gather 8 Seeping Slime Essence in the Shaper's Terrace.
  - drop:Seeping Slime Essence: Seeping Slime LNone-None elite @ ?

## 6145 The Crimson Courier  [ql 60 req 56] xp=6600 ELITE
- start: Varimathras(npc 2425) @ Undercity 56.2,92.2
- end: Nathanos Blightcaller @ Eastern Plaguelands 22.2,63.5
- obj: Return to Eastern Plaguelands and track down the Crimson Courier. Kill the Courier and recover the Grand Crusader's Command.
- obj: 
  - drop:The Grand Crusader's Command: Crimson Courier L60-60 elite @ Eastern Plaguelands 51.4,30.6
- chain: preQuestSingle=[6144] nextQuestInChain=6146

## 4769 Vivian Lagrave and the Darkstone Tablet  [ql 60 req 57] xp=660 DUNGEON
- start: Apothecary Zinge(npc 5204) @ Undercity 50.1,68.0
- end: Shadowmage Vivian Lagrave @ Badlands 2.9,47.8
- obj: Speak with Shadowmage Vivian Lagrave.
- chain: nextQuestInChain=4768 breadcrumbForQuestId=4768

## 97174 A Worthy Endeavor  [ql 60 req 60] xp=None CLASS:2
- start: Alodan the Hopeful(npc 246344) @ Thunder Bluff 25.4,14.6; Breton Samuels(npc 246349) @ Tirisfal Glades 21.9,45.2; Garen Largo(npc 260093) @ Undercity 47.5,15.0
- end: Danitha Morr @ Tirisfal Glades 22.1,44.7
- obj: Speak with Danitha Morr at Bandarion Keep in Tirisfal Glades.
