# H quests: Silverpine Forest (130) — 76 quests

## 421 Prove Your Worth  [ql 10 req 9] xp=880 
- start: Dalar Dawnweaver(npc 1938) @ Silverpine Forest 44.2,39.8
- end: Dalar Dawnweaver @ Silverpine Forest 44.2,39.8
- obj: Dalar Dawnweaver at the Sepulcher wants you to kill 5 Moonrage Whitescalps.
  - kill: Moonrage Whitescalp L10-11 normal @ Silverpine Forest 52.8,30.0
- chain: nextQuestInChain=422

## 6321 Supplying the Sepulcher  [ql 10 req 10] xp=210 RACE:16
- start: Deathguard Podrig(npc 6389) @ Silverpine Forest 43.4,41.7
- end: Karos Razok @ Silverpine Forest 45.6,42.6
- obj: Bring Podrig's Order to Karos Razok.
- chain: nextQuestInChain=6323

## 6322 Michael Garrett  [ql 10 req 10] xp=210 RACE:16
- start: Gordon Wendham(npc 4556) @ Undercity 61.5,41.8
- end: Michael Garrett @ Undercity 63.2,48.6
- obj: Bring Gordon's Crate to Michael Garrett.
- chain: preQuestSingle=[6323] nextQuestInChain=6324

## 6323 Ride to the Undercity  [ql 10 req 10] xp=420 RACE:16
- start: Karos Razok(npc 2226) @ Silverpine Forest 45.6,42.6
- end: Gordon Wendham @ Undercity 61.5,41.8
- obj: Buy a bat ride to the Undercity from the bat master Karos Razok, then take Podrig's Order to Gordon Wendham in the Undercity.
- chain: preQuestSingle=[6321] nextQuestInChain=6322

## 6324 Return to Podrig  [ql 10 req 10] xp=1050 RACE:16
- start: Michael Garrett(npc 4551) @ Undercity 63.2,48.6
- end: Deathguard Podrig @ Silverpine Forest 43.4,41.7
- obj: Buy a bat ride to the Sepulcher from the bat master Michael Garrett, then bring Gordon's Crate to Deathguard Podrig in the Sepulcher.
- chain: preQuestSingle=[6322]

## 422 Arugal's Folly  [ql 11 req 9] xp=880 
- start: Dalar Dawnweaver(npc 1938) @ Silverpine Forest 44.2,39.8
- end: Dalar Dawnweaver @ Silverpine Forest 44.2,39.8
- obj: Retrieve the Remedy of Arugal for Dalar Dawnweaver at the Sepulcher.
  - loot:Remedy of Arugal: object Dusty Spellbooks @ Silverpine Forest 52.8,28.6
- chain: preQuestSingle=[421] nextQuestInChain=423

## 429 Wild Hearts  [ql 11 req 10] xp=440 
- start: Rane Yorick(npc 1950) @ Silverpine Forest 53.5,13.4
- end: Apothecary Renferrel @ Silverpine Forest 42.8,40.9
- obj: Gather 6 discolored worg hearts and bring them to Apothecary Renferrel at the Sepulcher.
  - drop:Discolored Worg Heart: Worg L10-11 normal @ Silverpine Forest 62.6,14.8
  - drop:Discolored Worg Heart: Mottled Worg L11-12 normal @ Silverpine Forest 54.6,15.2
  - drop:Discolored Worg Heart: Bloodsnout Worg L16-17 normal @ Silverpine Forest 49.7,79.3
  - drop:Discolored Worg Heart: Gorefang L13-13 rare @ Silverpine Forest 59.5,7.6
- chain: nextQuestInChain=430 breadcrumbs=[428]

## 430 Return to Quinn  [ql 11 req 10] xp=660 
- start: Apothecary Renferrel(npc 1937) @ Silverpine Forest 42.8,40.9
- end: Quinn Yorick @ Silverpine Forest 53.4,12.6
- obj: Bring Quinn's potion to Quinn Yorick at the Ivar Patch, north of the Sepulcher.
- chain: preQuestSingle=[429] nextQuestInChain=91920

## 435 Escorting Erland  [ql 11 req 10] xp=880 
- start: Deathstalker Erland(npc 1978) @ Silverpine Forest 56.2,9.2
- end: Rane Yorick @ Silverpine Forest 53.5,13.4
- obj: Escort Erland through the wolves, to Rane Yorick.
- chain: nextQuestInChain=449

## 449 The Deathstalkers' Report  [ql 11 req 10] xp=440 
- start: Rane Yorick(npc 1950) @ Silverpine Forest 53.5,13.4
- end: High Executor Hadrec @ Silverpine Forest 43.4,40.9
- obj: Bring the Deathstalker Report to High Executor Hadrec at the Sepulcher.
- chain: preQuestSingle=[435] nextQuestInChain=3221

## 91920 Wild Eyes  [ql 11 req 10] xp=440 
- start: Quinn Yorick(npc 1951) @ Silverpine Forest 53.4,12.6
- end: Apothecary Renferrel @ Silverpine Forest 42.8,40.9
- obj: Gather 3 murloc eyes and bring them to Apothecary Renferrel at the Sepulcher.
  - drop:Murloc Eye: Gobbler L22-22 normal @ Wetlands 16.6,40.6
  - drop:Murloc Eye: Bluegill Raider L28-29 normal @ Wetlands 16.8,46.8
  - drop:Murloc Eye: Murloc Tidehunter L18-19 normal @ Westfall 29.9,77.1
  - drop:Murloc Eye: Greymist Hunter L16-17 normal @ Darkshore 34.6,78.7
  - drop:Murloc Eye: Greymist Oracle L18-19 normal @ Darkshore 35.2,73.8
  - drop:Murloc Eye: Murloc Oracle L16-18 normal @ Westfall 28.2,67.6
  - drop:Murloc Eye: Greymist Seer L13-14 normal @ Darkshore 38.9,39.1
  - drop:Murloc Eye: Murloc Minor Oracle L12-14 normal @ Westfall 37.2,14.3
- chain: preQuestSingle=[430] nextQuestInChain=91921

## 91921 Return to Quinn (Again)  [ql 11 req 10] xp=660 
- start: Apothecary Renferrel(npc 1937) @ Silverpine Forest 42.8,40.9
- end: Quinn Yorick @ Silverpine Forest 53.4,12.6
- obj: Bring Quinn's potion to Quinn Yorick at the Ivar Patch, north of the Sepulcher.
- chain: preQuestSingle=[91920] nextQuestInChain=425

## 447 A Recipe For Death  [ql 12 req 9] xp=910 ELITE
- start: Apothecary Renferrel(npc 1937) @ Silverpine Forest 42.8,40.9
- end: Master Apothecary Faranell @ Undercity 48.8,69.3
- obj: Collect 6 Grizzled Bear Hearts and 6 samples of Skittering Blood and deliver them to Master Apothecary Faranell in the Undercity.
  - drop:Grizzled Bear Heart: Ferocious Grizzled Bear L11-12 normal @ Silverpine Forest 49.2,32.9
  - drop:Grizzled Bear Heart: Giant Grizzled Bear L12-13 normal @ Silverpine Forest 46.6,40.2
  - drop:Grizzled Bear Heart: Old Vicejaw L14-14 rare @ Silverpine Forest 53.9,51.9
  - drop:Grizzled Bear Heart: Elmpaw L12-12 elite @ Elwynn Forest 79.6,62.6
  - drop:Skittering Blood: Moss Stalker L12-13 normal @ Silverpine Forest 35.4,14.5
  - drop:Skittering Blood: Mist Creeper L13-14 normal @ Silverpine Forest 35.2,9.6
  - drop:Skittering Blood: Krethis Shadowspinner L15-15 rare @ Silverpine Forest 35.7,8.2
- chain: nextQuestInChain=450

## 425 Ivar the Foul  [ql 12 req 10] xp=680 
- start: Rane Yorick(npc 1950) @ Silverpine Forest 53.5,13.4
- end: Rane Yorick @ Silverpine Forest 53.5,13.4
- obj: Kill Ivar the Foul, and bring Ivar's Head to Rane Yorick at the Ivar Patch.
  - drop:Ivar's Head: Ivar the Foul L13-13 normal @ Silverpine Forest 51.5,13.9
- chain: preQuestSingle=[91921]

## 428 Lost Deathstalkers  [ql 12 req 10] xp=225 
- start: High Executor Hadrec(npc 1952) @ Silverpine Forest 43.4,40.9
- end: Rane Yorick @ Silverpine Forest 53.5,13.4
- obj: Find the Deathstalkers Quinn and Rane Yorick.
- chain: nextQuestInChain=429 breadcrumbForQuestId=429

## 3221 Speak with Renferrel  [ql 12 req 10] xp=90 
- start: High Executor Hadrec(npc 1952) @ Silverpine Forest 43.4,40.9
- end: Apothecary Renferrel @ Silverpine Forest 42.8,40.9
- obj: Speak with Apothecary Renferrel at the Sepulcher.
- chain: preQuestSingle=[449] nextQuestInChain=1359

## 423 Arugal's Folly  [ql 14 req 9] xp=980 
- start: Dalar Dawnweaver(npc 1938) @ Silverpine Forest 44.2,39.8
- end: Dalar Dawnweaver @ Silverpine Forest 44.2,39.8
- obj: Bring 6 Glutton Shackles and 3 Darksoul Shackles to Dalar Dawnweaver at the Sepulcher.
  - drop:Glutton Shackle: Moonrage Glutton L12-13 normal @ Silverpine Forest 47.4,31.1
  - drop:Darksoul Shackle: Moonrage Darksoul L13-14 normal @ Silverpine Forest 49.3,35.8
- chain: preQuestSingle=[422] nextQuestInChain=424

## 437 The Dead Fields  [ql 14 req 10] xp=980 
- start: High Executor Hadrec(npc 1952) @ Silverpine Forest 43.4,40.9
- end: High Executor Hadrec @ Silverpine Forest 43.4,40.9
- obj: Kill rot hide gnolls at the Dead Fields.
- obj: 
  - drop:Essence of Nightlash: Nightlash L14-14 normal @ Silverpine Forest 44.7,20.7
- chain: nextQuestInChain=438

## 477 Border Crossings  [ql 14 req 10] xp=980 
- start: Shadow Priest Allister(npc 2121) @ Silverpine Forest 44.0,40.9
- end: Dalaran Crate @ Silverpine Forest 49.9,60.3
- obj: Retrieve the contents of one of the Dalaran wizards' crates. You will find Pyrewood Village to the south.
- chain: nextQuestInChain=478

## 478 Maps and Runes  [ql 14 req 10] xp=740 
- start: Dalaran Crate(object 1627) @ Silverpine Forest 49.9,60.3
- end: Shadow Priest Allister @ Silverpine Forest 44.0,40.9
- obj: Bring the strange pendant to Shadow Priest Allister at the Sepulcher.
- chain: preQuestSingle=[477] nextQuestInChain=481

## 481 Dalar's Analysis  [ql 14 req 10] xp=100 
- start: Shadow Priest Allister(npc 2121) @ Silverpine Forest 44.0,40.9
- end: Dalar Dawnweaver @ Silverpine Forest 44.2,39.8
- obj: Take the rune-inscribed pendant to Dalar Dawnweaver at the Sepulcher.
- chain: preQuestSingle=[478] nextQuestInChain=482

## 482 Dalaran's Intentions  [ql 14 req 10] xp=100 
- start: Dalar Dawnweaver(npc 1938) @ Silverpine Forest 44.2,39.8
- end: Shadow Priest Allister @ Silverpine Forest 44.0,40.9
- obj: Speak with Shadow Priest Allister at the Sepulcher.
- chain: preQuestSingle=[481] nextQuestInChain=479

## 99 Arugal's Folly  [ql 15 req 9] xp=1350 ELITE
- start: Dalar Dawnweaver(npc 1938) @ Silverpine Forest 44.2,39.8
- end: Dalar Dawnweaver @ Silverpine Forest 44.2,39.8
- obj: Bring 6 Pyrewood Shackles to Dalar Dawnweaver at the Sepulcher.
  - drop:Pyrewood Shackle: Pyrewood Watcher L13-14 elite @ Silverpine Forest 45.5,73.2
  - drop:Pyrewood Shackle: Moonrage Watcher L13-14 elite @ Silverpine Forest 46.7,72.8
  - drop:Pyrewood Shackle: Moonrage Sentry L14-15 elite @ Silverpine Forest 45.4,73.1
  - drop:Pyrewood Shackle: Pyrewood Sentry L14-15 elite @ Silverpine Forest 45.2,73.2
  - drop:Pyrewood Shackle: Pyrewood Elder L14-15 elite @ Silverpine Forest 45.5,73.4
  - drop:Pyrewood Shackle: Moonrage Elder L14-15 elite @ Silverpine Forest 45.9,73.1
  - drop:Pyrewood Shackle: Pyrewood Armorer L14-15 elite @ Silverpine Forest 46.4,71.9
  - drop:Pyrewood Shackle: Moonrage Armorer L14-15 elite @ Silverpine Forest 46.5,72.2
- chain: preQuestSingle=[424] nextQuestInChain=98298

## 424 Arugal's Folly  [ql 15 req 9] xp=1050 
- start: Dalar Dawnweaver(npc 1938) @ Silverpine Forest 44.2,39.8
- end: Dalar Dawnweaver @ Silverpine Forest 44.2,39.8
- obj: Kill Grimson the Pale and bring his head to Dalar Dawnweaver at the Sepulcher.
  - drop:Head of Grimson: Grimson the Pale L15-15 normal @ Silverpine Forest 58.6,44.9
- chain: preQuestSingle=[423] nextQuestInChain=99

## 450 A Recipe For Death  [ql 15 req 9] xp=1350 
- start: Master Apothecary Faranell(npc 2055) @ Undercity 48.8,69.3
- end: Apothecary Renferrel @ Silverpine Forest 42.8,40.9
- obj: Retrieve Apothecary Berard's journal from Pyrewood Village and take it to Apothecary Renferrel at the Sepulcher.
  - loot:Berard's Journal: object Berard's Bookshelf @ Silverpine Forest 43.0,73.2
- chain: preQuestSingle=[447] nextQuestInChain=451

## 1359 Zinge's Delivery  [ql 15 req 10] xp=105 
- start: Apothecary Renferrel(npc 1937) @ Silverpine Forest 42.8,40.9
- end: Apothecary Zinge @ Undercity 50.1,68.0
- obj: Bring the Wolf Heart Samples to Apothecary Zinge in the Undercity.
- chain: preQuestSingle=[3221] nextQuestInChain=1358

## 452 Pyrewood Ambush  [ql 15 req 12] xp=1350 ELITE
- start: Deathstalker Faerleia(npc 2058) @ Silverpine Forest 46.5,74.4
- end: Deathstalker Faerleia @ Silverpine Forest 46.5,74.4
- obj: Help Deathstalker Faerleia kill the Pyrewood Council.
  - killcredit: Councilman Smithers L12-12 elite @ Silverpine Forest 46.5,74.1
  - killcredit: Councilman Thatcher L13-13 elite @ Silverpine Forest 46.5,74.0
  - killcredit: Councilman Hendricks L13-13 elite @ Silverpine Forest 46.5,74.0
  - killcredit: Councilman Wilhelm L13-13 elite @ Silverpine Forest 46.5,74.0
  - killcredit: Councilman Hartin L13-13 elite @ Silverpine Forest 46.5,74.0
  - killcredit: Councilman Cooper L13-13 elite @ Silverpine Forest 46.5,74.0
  - killcredit: Councilman Higarth L13-13 elite @ Silverpine Forest 46.5,74.0
  - killcredit: Councilman Brunswick L13-13 elite @ Silverpine Forest 46.5,74.0

## 98298 Arugal's Folly  [ql 16 req 9] xp=1150 
- start: Dalar Dawnweaver(npc 1938) @ Silverpine Forest 44.2,39.8
- end: Dalar Dawnweaver @ Silverpine Forest 44.2,39.8
- obj: Bring 6 Worgen Bits to Dalar Dawnweaver in The Sepulcher.
  - drop:Worgen Bits: Moonrage Bloodhowler L15-16 normal @ Silverpine Forest 51.8,72.2
- chain: preQuestSingle=[99]

## 438 The Decrepit Ferry  [ql 16 req 10] xp=880 
- start: High Executor Hadrec(npc 1952) @ Silverpine Forest 43.4,40.9
- end: Corpse Laden Boat @ Silverpine Forest 58.4,34.9
- obj: Go to the Decrepit Ferry.
- obj: 
- chain: preQuestSingle=[437] nextQuestInChain=439

## 439 Rot Hide Clues  [ql 16 req 10] xp=290 
- start: Corpse Laden Boat(object 1593) @ Silverpine Forest 58.4,34.9
- end: High Executor Hadrec @ Silverpine Forest 43.4,40.9
- obj: Bring Deliah's Ring to High Executor Hadrec at the Sepulcher.
- chain: preQuestSingle=[438] nextQuestInChain=443

## 440 The Engraved Ring  [ql 16 req 10] xp=580 
- start: High Executor Hadrec(npc 1952) @ Silverpine Forest 43.4,40.9
- end: Magistrate Sevren @ Tirisfal Glades 61.3,50.8
- obj: Bring Deliah's Ring to Magistrate Sevren in Brill.
- chain: preQuestSingle=[439] nextQuestInChain=441

## 441 Raleigh and the Undercity  [ql 16 req 10] xp=580 
- start: Magistrate Sevren(npc 1499) @ Tirisfal Glades 61.3,50.8
- end: Raleigh Andrean @ Undercity 62.0,42.8
- obj: Bring Deliah's Ring to Raleigh.
- chain: preQuestSingle=[440] nextQuestInChain=530

## 446 Thule Ravenclaw  [ql 16 req 10] xp=290 
- start: Bethor Iceshard(npc 1498) @ Undercity 84.1,17.4
- end: Apothecary Renferrel @ Silverpine Forest 42.8,40.9
- obj: Bring Bethor's Scroll to Apothecary Renferrel at the Silverpine Sepulcher.
- chain: preQuestSingle=[444] nextQuestInChain=448

## 448 Report to Hadrec  [ql 16 req 10] xp=580 
- start: Apothecary Renferrel(npc 1937) @ Silverpine Forest 42.8,40.9
- end: High Executor Hadrec @ Silverpine Forest 43.4,40.9
- obj: Report to High Executor Hadrec at the Sepulcher.
- chain: preQuestSingle=[446] nextQuestInChain=442

## 479 Ambermill Investigations  [ql 16 req 10] xp=1150 
- start: Shadow Priest Allister(npc 2121) @ Silverpine Forest 44.0,40.9
- end: Shadow Priest Allister @ Silverpine Forest 44.0,40.9
- obj: Obtain 8 Dalaran Pendants for Shadow Priest Allister at the Sepulcher.
  - drop:Dalaran Pendant: Dalaran Protector L14-15 normal @ Silverpine Forest 58.7,63.2
  - drop:Dalaran Pendant: Dalaran Mage L15-16 normal @ Silverpine Forest 60.3,65.4
  - drop:Dalaran Pendant: Dalaran Conjuror L17-18 normal @ Silverpine Forest 63.2,64.0
- chain: preQuestSingle=[482]

## 443 Rot Hide Ichor  [ql 17 req 10] xp=1250 
- start: High Executor Hadrec(npc 1952) @ Silverpine Forest 43.4,40.9
- end: Apothecary Renferrel @ Silverpine Forest 42.8,40.9
- obj: Bring 8 bottles of rot hide ichor to Apothecary Renferrel at the Sepulcher.
  - drop:Rot Hide Ichor: Rot Hide Brute L16-17 normal @ Silverpine Forest 66.1,29.0
  - drop:Rot Hide Ichor: Rot Hide Plague Weaver L17-18 normal @ Silverpine Forest 67.0,28.8
  - drop:Rot Hide Ichor: Rot Hide Savage L18-19 normal @ Silverpine Forest 65.8,24.2
  - drop:Rot Hide Ichor: Raging Rot Hide L18-19 normal @ Silverpine Forest 65.8,24.0
  - drop:Rot Hide Ichor: Rot Hide Bruiser L22-22 rare @ Silverpine Forest 64.7,23.1
- chain: preQuestSingle=[439] nextQuestInChain=444

## 444 Rot Hide Origins  [ql 17 req 10] xp=315 
- start: Apothecary Renferrel(npc 1937) @ Silverpine Forest 42.8,40.9
- end: Bethor Iceshard @ Undercity 84.1,17.4
- obj: Bring the Sample Ichor to Bethor Iceshard in the Undercity.
- chain: preQuestSingle=[443] nextQuestInChain=446

## 460 Resting in Pieces  [ql 17 req 12] xp=630 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Shallow Grave @ Silverpine Forest 67.9,24.9
- obj: Bring Alaric's Head to his grave.
- chain: nextQuestInChain=461

## 451 A Recipe For Death  [ql 18 req 9] xp=2050 
- start: Apothecary Renferrel(npc 1937) @ Silverpine Forest 42.8,40.9
- end: Master Apothecary Faranell @ Undercity 48.8,69.3
- obj: Bring 6 samples of Lake Creeper Moss, 6 samples of Lake Skulker Moss and a Hardened Tumor to Master Apothecary Faranell in the Undercity.
  - drop:Lake Skulker Moss: Lake Skulker L15-16 normal @ Silverpine Forest 71.3,36.1
  - drop:Lake Skulker Moss: Elder Lake Skulker L16-16 normal @ Silverpine Forest 74.0,34.9
  - drop:Lake Creeper Moss: Lake Creeper L17-18 normal @ Silverpine Forest 77.4,27.1
  - drop:Lake Creeper Moss: Elder Lake Creeper L18-19 normal @ Silverpine Forest 76.3,22.0
  - drop:Hardened Tumor: Vile Fin Shredder L12-13 normal @ Silverpine Forest 60.7,17.7
  - drop:Hardened Tumor: Vile Fin Tidehunter L13-14 normal @ Silverpine Forest 61.1,17.3
  - drop:Hardened Tumor: Vile Fin Oracle L19-20 normal @ Silverpine Forest 69.6,26.6
  - drop:Hardened Tumor: Vile Fin Lakestalker L18-19 normal @ Silverpine Forest 69.6,26.0
- chain: preQuestSingle=[450]

## 461 The Hidden Niche  [ql 18 req 12] xp=680 
- start: Shallow Grave(object 1599) @ Silverpine Forest 67.9,24.9; Shallow Grave(object 556683) @ Silverpine Forest 67.9,24.9
- end: Dusty Shelf @ Silverpine Forest 65.4,24.8
- obj: Take Alaric to the hidden alcove.
- chain: preQuestSingle=[460] nextQuestInChain=491

## 491 Wand to Bethor  [ql 18 req 12] xp=1700 
- start: Dusty Shelf(object 112888) @ Silverpine Forest 65.4,24.8
- end: Bethor Iceshard @ Undercity 84.1,17.4
- obj: Take the Woven Wand to Bethor Iceshard in the Magic Quarter of the Undercity.
- chain: preQuestSingle=[461]

## 78127 The Dalaran Digest  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Dalaran Digest(object 409501) @ Silverpine Forest 63.5,63.2
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:The Dalaran Digest, Vol. 23: object Dalaran Digest @ Silverpine Forest 63.5,63.2

## 79096 Ataeric: On Arcane Curiosities  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Arcane Secrets(object 410299) @ Silverpine Forest 43.4,41.2
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Ataeric: On Arcane Curiosities: object Arcane Secrets @ Silverpine Forest 43.4,41.2

## 98299 Stop the Spread  [ql 20 req 9] xp=1550 
- start: Dalar Dawnweaver(npc 1938) @ Silverpine Forest 44.2,39.8
- end: Dalar Dawnweaver @ Silverpine Forest 44.2,39.8
- obj: Slay 5 Sickly Refugees and 5 Haggard Refugees for Dalar Dawnweaver in The Sepulcher.
  - kill: Haggard Refugee L18-19 normal @ Silverpine Forest 46.1,85.5
  - kill: Sickly Refugee L19-20 normal @ Silverpine Forest 45.8,85.3
- chain: preQuestSingle=[99]

## 530 A Husband's Revenge  [ql 20 req 10] xp=1550 
- start: Raleigh Andrean(npc 2050) @ Undercity 62.0,42.8
- end: Raleigh Andrean @ Undercity 62.0,42.8
- obj: Kill Valdred Moray.
- obj: 
  - drop:Valdred's Hands: Valdred Moray L21-21 normal @ Silverpine Forest 45.0,84.9
- chain: preQuestSingle=[441]

## 95981 Watching the Roads  [ql 20 req 10] xp=1550 
- start: Shadow Priest Allister(npc 2121) @ Silverpine Forest 44.0,40.9
- end: Shadow Priest Allister @ Silverpine Forest 44.0,40.9
- obj: Slay 8 Dalaran Wizards and 8 Dalaran Watchers for Shadow Priest Allister in the Sepulcher.
  - kill: Dalaran Watcher L18-19 normal @ Silverpine Forest 62.4,69.8
  - kill: Dalaran Wizard L19-20 normal @ Silverpine Forest 63.9,65.2
- chain: preQuestSingle=[482]

## 493 Journey to Hillsbrad Foothills  [ql 20 req 19] xp=1150 
- start: Apothecary Renferrel(npc 1937) @ Silverpine Forest 42.8,40.9
- end: Apothecary Lydon @ Hillsbrad Foothills 61.4,19.1
- obj: Deliver Apothecary Renferrel's findings to Apothecary Lydon in the town of Tarren Mill in the Hillsbrad Foothills.

## 516 Beren's Peril  [ql 21 req 16] xp=1250 
- start: Shadow Priest Allister(npc 2121) @ Silverpine Forest 44.0,40.9
- end: Shadow Priest Allister @ Silverpine Forest 44.0,40.9
- obj: Locate Beren's Peril, then kill 6 Ravenclaw Drudgers and 6 Ravenclaw Guardians, then return to Shadow Priest Allister at the Sepulcher.
  - kill: Ravenclaw Drudger L19-20 normal @ Silverpine Forest 59.0,71.4
  - kill: Ravenclaw Guardian L20-21 normal @ Silverpine Forest 58.5,71.0

## 480 The Weaver  [ql 22 req 10] xp=1750 
- start: Shadow Priest Allister(npc 2121) @ Silverpine Forest 44.0,40.9
- end: Shadow Priest Allister @ Silverpine Forest 44.0,40.9
- obj: Kill the Dalaran archmage, then retrieve his staff for Shadow Priest Allister at the Sepulcher.
  - drop:Ataeric's Staff: Archmage Ataeric L22-22 normal @ Silverpine Forest 63.4,64.3
- chain: preQuestGroup=[479, 95981]

## 92401 A Frightened Request  [ql 22 req 15] xp=None DUNGEON
- start: Tabitha Heartweaver(npc 250686) @ Silverpine Forest 44.5,43.0
- end: Tabitha Heartweaver @ Silverpine Forest 44.5,43.0
- obj: Investigate the disappearance of Edward Heartweaver in the Ruins of Lordaeron.

## 91859 A Curious Pair  [ql 22 req 18] xp=435 CLASS:2
- start: Trevan Rol(npc 248840) @ Silverpine Forest 43.4,41.1
- end: Deathguard Baldren @ Silverpine Forest 45.8,41.9
- obj: Speak with Deathguard Baldren about the mysterious Earthen Ring travelers who recently passed through The Sepulcher.
- chain: preQuestSingle=[91858] nextQuestInChain=91860

## 91860 A Grim Fate  [ql 22 req 18] xp=435 CLASS:2
- start: Deathguard Baldren(npc 259611) @ Silverpine Forest 45.8,41.9
- end: Charred Remains @ Silverpine Forest 65.0,34.1
- obj: Investigate Fenris Isle to the east and learn the fate of the Earthen Ring traveling party.
- chain: preQuestSingle=[91859] nextQuestInChain=91861

## 91861 Into Fenris Keep  [ql 22 req 18] xp=435 CLASS:2 RACE:16
- start: Charred Remains(object 566037) @ Silverpine Forest 65.0,34.1
- end: Lumina Windsinger @ Silverpine Forest 65.5,23.3
- obj: Investigate Fenris Keep to the north and attempt to locate the missing member of the Earthen Ring party.
- chain: preQuestSingle=[91860] nextQuestInChain=91862

## 91862 Lumina Windsinger  [ql 22 req 18] xp=1750 CLASS:2
- start: Lumina Windsinger(npc 248755) @ Silverpine Forest 65.5,23.3
- end: Lumina Windsinger @ Silverpine Forest 65.5,23.3
- obj: Retrieve the Fenris Isle Key from the Rot Hide Gnolls and use it to free Lumina Windsinger.
  - drop:Fenris Isle Key: Rot Hide Savage L18-19 normal @ Silverpine Forest 65.8,24.2
  - drop:Fenris Isle Key: Raging Rot Hide L18-19 normal @ Silverpine Forest 65.8,24.0
  - drop:Fenris Isle Key: Rot Hide Bruiser L22-22 rare @ Silverpine Forest 64.7,23.1
  - drop:Fenris Isle Key: Snarlmane L23-23 rare @ Silverpine Forest 65.1,25.1
- chain: preQuestSingle=[91861] nextQuestInChain=96204

## 96204 The Windshaper's Wrath  [ql 22 req 18] xp=1750 CLASS:2
- start: Lumina Windsinger(npc 248755) @ Silverpine Forest 65.5,23.3
- end: Lumina Windsinger @ Silverpine Forest 43.4,41.0
- obj: Accompany Lumina Windsinger and help her escape Fenris Keep.
  - kill: Lumina Windsinger L20-20 normal @ Silverpine Forest 65.5,23.3
- chain: preQuestSingle=[91862] nextQuestInChain=95034

## 78261 The Horn of Xelthos  [ql 23 req 1] xp=1850 CLASS:8
- start: Dead Drop(object 410369) @ Silverpine Forest 47.1,71.0
- end: Dead Drop @ Silverpine Forest 47.1,71.0
- obj: Find The Horn of Xelthos inside of Shadowfang Keep. Then, return it to C's dead drop near Pyrewood Village. You must complete the job alone.
- chain: nextQuestInChain=78307 childQuests=[78270]

## 78307 The Horn of Xelthos  [ql 23 req 1] xp=None CLASS:8
- start: Dead Drop(object 410369) @ Silverpine Forest 47.1,71.0
- end: Dead Drop @ Silverpine Forest 47.1,71.0
- obj: Log
- chain: preQuestSingle=[78261] nextQuestInChain=78676

## 96 Call of Water  [ql 23 req 20] xp=2750 CLASS:64
- start: Minor Manifestation of Water(npc 5895) @ Silverpine Forest 38.6,44.6
- end: Islen Waterseer @ The Barrens 65.8,43.8
- obj: Bring the Shard of Water to Islen Waterseer in the Barrens.
- chain: preQuestSingle=[100]

## 100 Call of Water  [ql 23 req 20] xp=185 CLASS:64
- start: Brazier of Everfount(object 113791) @ Silverpine Forest 38.3,44.6
- end: Minor Manifestation of Water @ Silverpine Forest 38.6,44.6
- obj: Speak to the Minor Manifestation of Water in Silverpine Forest.
- chain: preQuestSingle=[63] nextQuestInChain=96

## 1103 Call of Water  [ql 23 req 20] xp=None CLASS:64 REPEAT
- start: Tiev Mordune(npc 7007) @ Silverpine Forest 37.3,44.1
- end: Tiev Mordune @ Silverpine Forest 37.3,44.1
- obj: Bring a Water Sapta to Tiev Mordune in Silverpine Forest if you failed to speak to the Minor Manifestation of Water.
- chain: preQuestSingle=[63]

## 95883 The Tortured Soul  [ql 23 req 20] xp=1400 
- start: Offering Stone(object 645153) @ Silverpine Forest 58.1,69.8
- end: Offering Stone @ Silverpine Forest 58.1,69.8
- obj: Collect a Tortured Soul from the nearby undead in Beren's Peril in Silverpine Forest.
  - drop:Tortured Soul: Ravenclaw Guardian L20-21 normal @ Silverpine Forest 58.5,71.0
  - drop:Tortured Soul: Ravenclaw Drudger L19-20 normal @ Silverpine Forest 59.0,71.4
- chain: preQuestSingle=[95884] nextQuestInChain=95885

## 95884 The Offering Stone  [ql 23 req 20] xp=185 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Offering Stone @ Silverpine Forest 58.1,69.8
- obj: Find the Offering Stone in Beren's Peril in Silverpine Forest.
  - drop:Note Scrap: Ravenclaw Guardian L20-21 normal @ Silverpine Forest 58.5,71.0
  - drop:Note Scrap: Ravenclaw Drudger L19-20 normal @ Silverpine Forest 59.0,71.4
- chain: nextQuestInChain=95883

## 95885 The Offering of Blood  [ql 23 req 20] xp=1850 ELITE
- start: Offering Stone(object 645153) @ Silverpine Forest 58.1,69.8
- end: Offering Stone @ Silverpine Forest 58.1,69.8
- obj: Use the Tortured Soul to give an offering of blood at the Offering Stone in Beren's Peril.
  - kill: Tortured Soul L20-20 elite @ Silverpine Forest 58.2,69.8
- chain: preQuestSingle=[95883]

## 442 Assault on Fenris Isle  [ql 24 req 10] xp=1950 ELITE
- start: High Executor Hadrec(npc 1952) @ Silverpine Forest 43.4,40.9
- end: High Executor Hadrec @ Silverpine Forest 43.4,40.9
- obj: Bring Thule's Head to High Executor Hadrec at the Sepulcher.
  - drop:Thule's Head: Thule Ravenclaw L24-24 elite @ Silverpine Forest 65.7,23.7
- chain: preQuestSingle=[448]

## 95034 The Debt  [ql 24 req 18] xp=195 CLASS:2 RACE:16
- start: Lumina Windsinger(npc 259620) @ Silverpine Forest 43.4,41.0
- end: Lumina Windsinger @ Silverpine Forest 43.4,41.0
- obj: Speak with Lumina Windsinger in the Sepulcher.
  - kill: Lumina Windsinger L20-20 normal @ Silverpine Forest 43.4,41.0
- chain: preQuestSingle=[96204] nextQuestInChain=95036

## 1098 Deathstalkers in Shadowfang  [ql 25 req 18] xp=2000 DUNGEON
- start: High Executor Hadrec(npc 1952) @ Silverpine Forest 43.4,40.9
- end: Deathstalker Vincent @ ?
- obj: Find the Deathstalker Adamant and Deathstalker Vincent.

## 95036 A Moon-Kissed Blade  [ql 25 req 20] xp=None CLASS:2 RACE:16 ELITE
- start: Lumina Windsinger(npc 259620) @ Silverpine Forest 43.4,41.0
- end: Trevan Rol @ Silverpine Forest 43.4,41.1
- obj: Speak with Trevan Rol in the Sepulcher and bring him the materials he requires.
  - drop:Whitestone Oak Lumber: Goblin Woodcarver L18-19 elite @ ?
  - loot:Enchanted Silver Ingot: object 629065 @ ?
- chain: preQuestSingle=[95034] nextQuestInChain=95111 childQuests=[95042]

## 95111 An Underrated Talent  [ql 25 req 20] xp=1000 CLASS:2
- start: Trevan Rol(npc 248840) @ Silverpine Forest 43.4,41.1
- end: Ott @ Hillsbrad Foothills 60.4,26.2
- obj: Speak with Ott and ask him to forge your blade.
- chain: preQuestSingle=[95036] nextQuestInChain=95125

## 95140 Old Fire-Eye  [ql 26 req 20] xp=2650 CLASS:2 RACE:16 ELITE
- start: Lumina Windsinger(npc 259620) @ Silverpine Forest 43.4,41.0
- end: Lumina Windsinger @ Silverpine Forest 43.4,41.0
- obj: Use the Moonsilver Blade to destroy Old Fire-Eye in Silverpine Forest.
  - kill: Old Fire-Eye L25-25 elite @ Silverpine Forest 49.6,86.1
- chain: preQuestSingle=[95126]

## 1014 Arugal Must Die  [ql 27 req 18] xp=3300 DUNGEON ELITE
- start: Dalar Dawnweaver(npc 1938) @ Silverpine Forest 44.2,39.8
- end: Dalar Dawnweaver @ Silverpine Forest 44.2,39.8
- obj: Kill Arugal and bring his head to Dalar Dawnweaver at the Sepulcher.
  - drop:Head of Arugal: Archmage Arugal L26-26 elite @ ?
  - drop:Head of Arugal: Arugal L26-26 elite @ ?

## 96984 Heart of Disruption  [ql 33 req 24] xp=None DUNGEON ELITE
- start: Image of Archmage Modera(npc 269127) @ Silverpine Forest 68.6,45.1
- end: Magus Wordeen Voidglare @ Hillsbrad Foothills 61.6,20.9
- obj: Collect the Arcane Mote in the City of Dalaran for Magus Wordeen Voidglare in Tarren Mill.
  - drop:Arcane Mote: Shade of the Archmage LNone-None elite @ ?
- chain: preQuestSingle=[92434] nextQuestInChain=97287 exclusiveTo=[92458]

## 78676 The Eye of Bhossca  [ql 35 req 25] xp=3450 CLASS:8
- start: Dead Drop(object 410369) @ Silverpine Forest 47.1,71.0
- end: Dead Drop @ Silverpine Forest 47.1,71.0
- obj: Find The Eye of Bhossca inside of the Scarlet Monastery. Then, return it to C's dead drop near Pyrewood Village. You must complete the job alone.
  - loot:Eye of Bhossca: object Padlocked Reliquary @ ?
- chain: preQuestSingle=[78307] nextQuestInChain=78699

## 78699 The Eye of Bhossca  [ql 35 req 25] xp=None CLASS:8
- start: Dead Drop(object 410369) @ Silverpine Forest 47.1,71.0
- end: Dead Drop @ Silverpine Forest 47.1,71.0
- obj: Log
- chain: preQuestSingle=[78676]

## 80455 Biding Our Time  [ql 50 req 45] xp=None CLASS:8
- start: Dead Drop(object 410369) @ Silverpine Forest 47.1,71.0
- end: Fahrad @ Alterac Mountains 84.5,80.3
- obj: Report back to Fahrad at Ravenholdt Manor.

## 8645 Obsidian the Elder  [ql 60 req 1] xp=None 
- start: Elder Obsidian(npc 15561) @ Silverpine Forest 45.0,41.1
- end: Elder Obsidian @ Silverpine Forest 45.0,41.1

## 8578 Scrying Goggles? No Problem!  [ql 60 req 60] xp=8300 DUNGEON ELITE
- start: Inconspicuous Crate(object 180642) @ Silverpine Forest 46.2,86.7
- end: Narain Soothfancy @ Tanaris 65.2,18.6
- obj: Find Narain's Scrying Goggles and return them to Narain Soothfancy in Tanaris.
  - drop:Narain's Scrying Goggles: Ragnaros L63-63 boss @ ?
  - drop:Narain's Scrying Goggles: Flamewaker L62-62 elite @ ?
  - drop:Narain's Scrying Goggles: Magmadar L63-63 boss @ ?
  - drop:Narain's Scrying Goggles: Golemagg the Incinerator L63-63 boss @ ?
  - drop:Narain's Scrying Goggles: Baron Geddon L63-63 boss @ ?
  - drop:Narain's Scrying Goggles: Garr L63-63 boss @ ?
  - drop:Narain's Scrying Goggles: Sulfuron Harbinger L63-63 boss @ ?
  - drop:Narain's Scrying Goggles: Lucifron L63-63 boss @ ?
- chain: preQuestSingle=[8577]
