# A quests: Darnassus (1657) — 80 quests

## 7671 Frostsaber Replacement  [ql 1 req 60] xp=None REPEAT
- start: Lelanai(npc 4730) @ Darnassus 38.3,15.4
- end: Lelanai @ Darnassus 38.3,15.4

## 7672 Nightsaber Replacement  [ql 1 req 60] xp=None REPEAT
- start: Lelanai(npc 4730) @ Darnassus 38.3,15.4
- end: Lelanai @ Darnassus 38.3,15.4

## 923 Tumors  [ql 9 req 4] xp=980 
- start: Rellian Greenspyre(npc 3517) @ Darnassus 38.2,21.6
- end: Rellian Greenspyre @ Darnassus 38.2,21.6
- obj: Bring 5 Mossy Tumors to Rellian Greenspyre in Darnassus.
  - drop:Mossy Tumor: Timberling Trampler L8-9 normal @ Teldrassil 46.3,51.9
  - drop:Mossy Tumor: Timberling Mire Beast L9-10 normal @ Teldrassil 42.9,33.8
  - drop:Mossy Tumor: Elder Timberling L10-11 normal @ Teldrassil 43.8,27.2
- chain: preQuestSingle=[922] nextQuestInChain=2498

## 2498 Return to Denalan  [ql 9 req 4] xp=80 
- start: Rellian Greenspyre(npc 3517) @ Darnassus 38.2,21.6
- end: Denalan @ Teldrassil 60.9,68.5
- obj: Rellian Greenspyre wants you to speak with Denalan at Lake Al'Ameth.
- chain: preQuestSingle=[923] nextQuestInChain=2499

## 9262 Investigate the Scourge of Darnassus  [ql 10 req 1] xp=630 
- start: Lieutenant Beitha(npc 16495) @ Darnassus 78.2,41.4
- end: Lieutenant Beitha @ Darnassus 78.2,41.4
- obj: Collect three Dim Necrotic Stones from the Scourge outside Darnassus and investigate the glowing runic circles near their encampment.
  - drop:Dim Necrotic Stone: Skeletal Soldier L6-7 normal @ Elwynn Forest 34.3,52.7
  - drop:Dim Necrotic Stone: Spectral Apparition L6-7 normal @ Elwynn Forest 34.0,52.7
  - drop:Dim Necrotic Stone: Spectral Spirit L9-10 normal @ Mulgore 39.3,43.8
  - drop:Dim Necrotic Stone: Skeletal Trooper L9-10 normal @ Durotar 44.9,16.8

## 2519 The Temple of the Moon  [ql 10 req 5] xp=85 
- start: Sister Aquinne(npc 7316) @ Darnassus 28.9,45.8
- end: Priestess A'moora @ Darnassus 36.6,85.9
- obj: Sister Aquinne wants you to speak with Priestess A'moora in the Temple of the Moon.
- chain: nextQuestInChain=2518 breadcrumbForQuestId=2518 breadcrumbs=[98391]

## 98391 The Sisterhood of Elune  [ql 10 req 5] xp=85 
- start: Laurna Morninglight(npc 3600) @ Teldrassil 55.6,56.8
- end: Sister Aquinne @ Darnassus 28.9,45.8
- obj: Speak to Sister Aquinne in Darnassus.
- chain: nextQuestInChain=2519 exclusiveTo=[2518] breadcrumbForQuestId=2519

## 1683 Vorlus Vilehoof  [ql 10 req 10] xp=840 CLASS:1
- start: Elanaria(npc 4088) @ Darnassus 57.3,34.6
- end: Elanaria @ Darnassus 57.3,34.6
- obj: Bring the Horn of Vorlus to Elanaria in Darnassus.
  - drop:Horn of Vorlus: Vorlus Vilehoof L10-10 normal @ Teldrassil 47.2,63.6
- chain: nextQuestInChain=1686 exclusiveTo=[1639, 1678]

## 1686 The Shade of Elura  [ql 10 req 10] xp=840 CLASS:1
- start: Elanaria(npc 4088) @ Darnassus 57.3,34.6
- end: Elanaria @ Darnassus 57.3,34.6
- obj: Bring 8 loads of Elunite Ore and the Medallion of Elura to Elanaria in Darnassus.
  - loot:Elunite Ore: object Crate of Elunite @ Darkshore 32.5,44.6
  - drop:Elura's Medallion: Shade of Elura L11-11 normal @ Darkshore 31.6,44.9
- chain: preQuestSingle=[1683, 1678, 1639] nextQuestInChain=1692

## 1692 Smith Mathiel  [ql 10 req 10] xp=420 CLASS:1
- start: Elanaria(npc 4088) @ Darnassus 57.3,34.6
- end: Mathiel @ Darnassus 59.5,45.4
- obj: Bring the Case of Elunite to Smith Mathiel.
- chain: preQuestSingle=[1686] nextQuestInChain=1693

## 1693 Weapons of Elunite  [ql 10 req 10] xp=630 CLASS:1
- start: Mathiel(npc 6142) @ Darnassus 59.5,45.4
- end: Mathiel @ Darnassus 59.5,45.4
- chain: preQuestSingle=[1692]

## 2242 Destiny Calls  [ql 10 req 10] xp=840 CLASS:8
- start: Syurna(npc 4163) @ Darnassus 37.0,21.9
- end: Syurna @ Darnassus 37.0,21.9
- obj: Find Sethir the Ancient and bring back any clues that you may discover to Syurna.
- obj: 
  - drop:Sethir's Journal: Sethir the Ancient L12-12 normal @ Teldrassil 37.1,22.8
- chain: preQuestSingle=[2241]

## 5627 Stars of Elune  [ql 10 req 10] xp=None CLASS:16 RACE:8
- start: Priestess Alathea(npc 11401) @ Darnassus 39.5,81.2
- end: Priestess Alathea @ Darnassus 39.5,81.2
- chain: preQuestSingle=[5628, 5629, 5630, 5631, 5632, 5633] exclusiveTo=[5628, 5629, 5630, 5631, 5632, 5633]

## 5640 Desperate Prayer  [ql 10 req 10] xp=None CLASS:16 RACE:4
- start: Priestess Alathea(npc 11401) @ Darnassus 39.5,81.2
- end: High Priestess Laurena @ Stormwind City 49.5,44.6
- obj: Speak to High Priestess Laurena in Stormwind.
- chain: exclusiveTo=[5634, 5635, 5636, 5637, 5638, 5639]

## 5921 Moonglade  [ql 10 req 10] xp=210 CLASS:1024 RACE:8
- start: Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4
- end: Dendrite Starblaze @ Moonglade 56.2,30.6
- obj: Use the spell "Teleport: Moonglade" to travel to Moonglade. When you arrive, speak with Dendrite Starblaze in the village of Nighthaven.
- chain: nextQuestInChain=5929 breadcrumbs=[5923, 5924, 5925]

## 5923 Heeding the Call  [ql 10 req 10] xp=85 CLASS:1024 RACE:8
- start: Denatharion(npc 4218) @ Darnassus 34.8,7.4
- end: Mathrengyl Bearwalker @ Darnassus 35.4,8.4
- obj: Speak with Mathrengyl Bearwalker in the Cenarion Enclave, Darnassus.
- chain: nextQuestInChain=5921 exclusiveTo=[5924, 5925] breadcrumbForQuestId=5921

## 6001 Body and Heart  [ql 10 req 10] xp=840 CLASS:1024 RACE:8
- start: Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4
- end: Mathrengyl Bearwalker @ Darnassus 35.4,8.4
- obj: Use the Cenarion Moondust on the Moonkin Stone of Auberdine to bring forth Lunaclaw. From there, you must face Lunaclaw and earn the strength of body and heart it possesses.
- obj: 
  - kill: Lunaclaw Spirit L13-13 normal @ ?
- chain: preQuestSingle=[5931]

## 6071 The Hunter's Path  [ql 10 req 10] xp=85 CLASS:4 RACE:8
- start: Jocaste(npc 4146) @ Darnassus 40.4,8.6
- end: Dazalar @ Teldrassil 56.7,59.5
- obj: Speak with Dazalar in Dolanaar.
- chain: nextQuestInChain=6063 exclusiveTo=[6072, 6073, 6721, 6722] breadcrumbForQuestId=6063

## 6344 Nessa Shadowsong  [ql 10 req 10] xp=210 RACE:8
- start: Mydrannul(npc 4241) @ Darnassus 70.7,45.4
- end: Nessa Shadowsong @ Teldrassil 56.3,92.4
- obj: Speak with Nessa Shadowsong.
- chain: nextQuestInChain=6341 breadcrumbForQuestId=6341

## 98046 Crown of the Earth  [ql 11 req 1] xp=90 
- start: Arch Druid Fandral Staghelm(npc 3516) @ Darnassus 34.8,9.3
- end: Lariia @ Darnassus 40.4,88.7
- obj: Bring the Drained Vessel to Lariia in the Temple of the Moon in Darnassus.
- chain: preQuestSingle=[935] nextQuestInChain=98065

## 98065 Crown of the Earth  [ql 11 req 1] xp=90 RACE:8
- start: Lariia(npc 4092) @ Darnassus 40.4,88.7
- end: Tyrande Whisperwind @ Darnassus 39.1,81.6
- obj: Bring the Moonwell Remnants to Tyrande Whisperwind in the Temple of the Moon in Darnassus.
- chain: preQuestSingle=[98046]

## 98067 Eyes of the Sentinels  [ql 11 req 1] xp=660 
- start: Sentinel Dalia Sunblade(npc 8396) @ Darnassus 39.6,89.5
- end: Sentinel Dalia Sunblade @ Darnassus 39.6,89.5
- obj: Place Sentinel Owls at the entrance to the Cenarion Hold depths, the Darnassus Bank, the Craftsman's Terrace Inn, and the City Gate for Sentinel Dalia Sunblade in the Temple of the Moon in Darnassus.
  - kill: Credit L60-60 normal @ Darnassus 33.4,16.8
  - kill: Credit L60-60 normal @ Darnassus 41.0,43.5
  - kill: Credit L60-60 normal @ Darnassus 66.5,15.3
  - kill: Credit L60-60 normal @ Darnassus 89.1,34.8

## 2518 Tears of the Moon  [ql 12 req 5] xp=1150 
- start: Priestess A'moora(npc 7313) @ Darnassus 36.6,85.9
- end: Priestess A'moora @ Darnassus 36.6,85.9
- obj: Priestess A'moora in the Temple of the Moon at Darnassus wants you to bring her Lady Sathrah's Silvery Spinnerets.
  - drop:Silvery Spinnerets: Lady Sathrah L12-12 normal @ Teldrassil 43.3,25.4
- chain: nextQuestInChain=2520 breadcrumbs=[2519]

## 2520 Sathrah's Sacrifice  [ql 12 req 5] xp=910 
- start: Priestess A'moora(npc 7313) @ Darnassus 36.6,85.9
- end: Priestess A'moora @ Darnassus 36.6,85.9
- obj: Priestess A'moora wants you to place Lady Sathrah's silvery spinnerets at the fountain inside the temple, and then return to her.
- chain: preQuestSingle=[2518]

## 730 Trouble In Darkshore?  [ql 14 req 14] xp=490 
- start: Chief Archaeologist Greywhisker(npc 2912) @ Darnassus 31.2,84.5
- end: Archaeologist Hollee @ Darkshore 37.4,41.8
- obj: Travel to Auberdine and look for signs of the dwarven excavation team.
- chain: nextQuestInChain=729 breadcrumbForQuestId=729

## 6121 Lessons Anew  [ql 14 req 14] xp=100 CLASS:1024 RACE:4294967304
- start: Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4; Alfina Nightgaze(npc 270459) @ Alterac Mountains 11.8,56.6
- end: Dendrite Starblaze @ Moonglade 56.2,30.6
- obj: Travel to Moonglade and speak with Dendrite Starblaze in the village of Nighthaven.
- chain: nextQuestInChain=6122

## 26 A Lesson to Learn  [ql 16 req 16] xp=115 CLASS:1024 RACE:8
- start: Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4
- end: Dendrite Starblaze @ Moonglade 56.2,30.6
- obj: Speak with Dendrite Starblaze in the village of Nighthaven, Moonglade.
- chain: nextQuestInChain=29

## 2260 Erion's Behest  [ql 16 req 16] xp=580 CLASS:8
- start: Erion Shadewhisper(npc 4214) @ Darnassus 34.5,25.9
- end: Renzik "The Shiv" @ Stormwind City 78.3,71.1
- obj: Travel to Stormwind City and seek council with Renzik "The Shiv."
- obj: 
- chain: breadcrumbs=[2259]

## 952 Grove of the Ancients  [ql 17 req 6] xp=1250 
- start: Arch Druid Fandral Staghelm(npc 3516) @ Darnassus 34.8,9.3
- end: Onu @ Darkshore 43.5,76.3
- obj: Deliver Fandral's message to Onu in the Grove of the Ancients in Darkshore, south of Auberdine.
- chain: preQuestSingle=[940]

## 1582 Moonglow Vest  [ql 18 req 8] xp=1350 PROF
- start: Lotherias(npc 6034) @ Darnassus 64.4,22.2
- end: Lotherias @ Darnassus 64.4,22.2
- obj: Bring 1 Embossed Leather Gloves, 5 Embossed Leather Boots and 5 Embossed Leather Cloaks to Lotherias in Darnassus.

## 942 The Absent Minded Prospector  [ql 20 req 15] xp=1550 
- start: Chief Archaeologist Greywhisker(npc 2912) @ Darnassus 31.2,84.5
- end: Archaeologist Flagongut @ Wetlands 10.8,60.4
- obj: Take the mysterious fossil to Archaeologist Flagongut in Menethil Harbor.
- chain: preQuestSingle=[741] nextQuestInChain=943

## 1698 Yorus Barleybrew  [ql 20 req 20] xp=155 CLASS:1
- start: Kelv Sternhammer(npc 5113) @ Ironforge 70.3,90.7; Wu Shen(npc 5479) @ Stormwind City 80.5,59.9; Darnath Bladesinger(npc 7315) @ Darnassus 58.9,35.4
- end: Yorus Barleybrew @ Redridge Mountains 21.5,44.7
- obj: Speak with Yorus Barleybrew.
- chain: nextQuestInChain=1699 breadcrumbForQuestId=1699

## 5647 A Lack of Fear  [ql 20 req 20] xp=390 CLASS:16 RACE:4
- start: Priestess Alathea(npc 11401) @ Darnassus 39.5,81.2
- end: High Priest Rohan @ Ironforge 24.7,8.2
- obj: Speak to High Priest Rohan in Ironforge.
- chain: exclusiveTo=[5641, 5645]

## 5672 Elune's Grace  [ql 20 req 20] xp=None CLASS:16 RACE:8
- start: Priestess Alathea(npc 11401) @ Darnassus 39.5,81.2
- end: Priestess Alathea @ Darnassus 39.5,81.2
- chain: exclusiveTo=[5673, 5674, 5675]

## 5678 Arcane Feedback  [ql 20 req 20] xp=390 CLASS:16 RACE:1
- start: Priestess Alathea(npc 11401) @ Darnassus 39.5,81.2
- end: High Priestess Laurena @ Stormwind City 49.5,44.6
- obj: Speak to High Priestess Laurena in Stormwind.
- chain: exclusiveTo=[5676, 5677]

## 94820 Contingency Plan  [ql 20 req 20] xp=390 CLASS:16 RACE:64
- start: Priestess Alathea(npc 11401) @ Darnassus 39.5,81.2
- end: High Priestess Mims @ Dun Morogh 55.0,22.4
- obj: Speak to High Priestess Mims in Ironforge.
- chain: exclusiveTo=[94818, 94819]

## 98393 The Great Cat Spirit  [ql 20 req 20] xp=390 CLASS:1024 RACE:4294967304
- start: Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4
- end: Dendrite Starblaze @ Moonglade 56.2,30.6
- obj: Speak with Dendrite Starblaze in the village of Nighthaven, Moonglade.
- chain: nextQuestInChain=98394 exclusiveTo=[98340]

## 1198 In Search of Thaelrid  [ql 24 req 18] xp=2400 DUNGEON
- start: Dawnwatcher Shaedlass(npc 4786) @ Darnassus 55.4,25.0
- end: Argent Guard Thaelrid @ ?
- obj: Seek out Argent Guard Thaelrid in Blackfathom Deeps.
- chain: nextQuestInChain=1200

## 1199 Twilight Falls  [ql 25 req 20] xp=2550 DUNGEON ELITE
- start: Argent Guard Manados(npc 4784) @ Darnassus 55.2,24.0
- end: Argent Guard Manados @ Darnassus 55.2,24.0
- obj: Bring 10 Twilight Pendants to Argent Guard Manados in Darnassus.
  - drop:Twilight Pendant: Twilight Acolyte L24-25 elite @ ?
  - drop:Twilight Pendant: Twilight Reaver L25-26 elite @ ?
  - drop:Twilight Pendant: Twilight Aquamancer L25-26 elite @ ?
  - drop:Twilight Pendant: Twilight Loreseeker L24-25 elite @ ?
  - drop:Twilight Pendant: Twilight Shadowmage L26-27 elite @ ?
  - drop:Twilight Pendant: Twilight Elementalist L26-27 elite @ ?

## 1710 Sunscorched Shells  [ql 30 req 20] xp=1850 CLASS:1
- start: Mathiel(npc 6142) @ Darnassus 59.5,45.4
- end: Mathiel @ Darnassus 59.5,45.4
- obj: Bring 20 Sunscorched Shells to Mathiel in Darnassus.
  - loot:Sunscorched Shell: object Sunscorched Shell @ Thousand Needles 12.0,37.1
- chain: preQuestSingle=[1782] nextQuestInChain=1711 breadcrumbs=[1703]

## 1711 Mathiel's Armor  [ql 30 req 20] xp=3050 CLASS:1
- start: Mathiel(npc 6142) @ Darnassus 59.5,45.4
- end: Mathiel @ Darnassus 59.5,45.4
- chain: preQuestSingle=[1710]

## 2925 Klockmort's Essentials  [ql 30 req 24] xp=245 DUNGEON
- start: Mathiel(npc 6142) @ Darnassus 59.5,45.4
- end: Klockmort Spannerspan @ Ironforge 67.9,46.1
- obj: Speak with Klockmort Spannerspan in Ironforge.
- chain: nextQuestInChain=2924 breadcrumbForQuestId=2924

## 1038 Velinde's Effects  [ql 30 req 25] xp=610 
- start: Thyn'tel Bladeweaver(npc 8026) @ Darnassus 61.8,39.2
- end: Thyn'tel Bladeweaver @ Darnassus 61.8,39.2
- obj: Search through Velinde's chest for her journal, then return it along with the key to Thyn'tel Bladeweaver in Darnassus.
  - loot:Velinde's Journal: object Velinde's Locker @ Darnassus 62.3,83.3
- chain: preQuestSingle=[1037] nextQuestInChain=1039

## 1039 The Barrens Port  [ql 30 req 25] xp=1200 
- start: Thyn'tel Bladeweaver(npc 8026) @ Darnassus 61.8,39.2
- end: Wharfmaster Dizzywig @ The Barrens 63.4,38.5
- obj: Speak with Wharfmaster Dizzywig in Ratchet.
- chain: preQuestSingle=[1038] nextQuestInChain=1040

## 95511 Your First Feline Friend  [ql 40 req 40] xp=1550 RACE:8
- start: Lelanai(npc 4730) @ Darnassus 38.3,15.4
- end: Lelanai @ Darnassus 38.3,15.4
- obj: Inspect the riding sabers to choose your first mount.
  - kill: Riding Striped Frostsaber L40-40 normal @ Darnassus 38.6,15.6
  - kill: Riding Striped Nightsaber L40-40 normal @ Darnassus 38.8,15.7
  - kill: Riding Spotted Frostsaber L1-2 normal @ Darnassus 38.9,15.8
  - kill: Riding Striped Dawnsaber L40-40 normal @ Darnassus 38.9,15.7
- chain: preQuestSingle=[97074] exclusiveTo=[96982, 96989, 96994, 96996, 96997, 97017, 97045, 97046, 97171, 97446, 98166, 99326]

## 97074 Learning to Ride  [ql 40 req 40] xp=None RACE:8
- start: Jartsam(npc 4753) @ Darnassus 38.7,15.8
- end: Lelanai @ Darnassus 38.3,15.4
- obj: Learn the Apprentice Riding skill from Jartsam.
  - kill: Jartsam L45-45 normal @ Darnassus 38.7,15.8
- chain: exclusiveTo=[97018, 97170, 97188, 97194, 97200, 97203, 97204, 97205]

## 98096 Sisters In Duty  [ql 47 req 45] xp=420 
- start: Sentinel Dalia Sunblade(npc 8396) @ Darnassus 39.6,89.5
- end: Commander Truesong @ Azshara 11.8,78.4
- obj: Seek out Commander Truesong at Talrendis Point in Azshara for information about Keldara Sunblade's whereabouts.
- chain: preQuestSingle=[98067]

## 3763 Assisting Arch Druid Staghelm  [ql 50 req 47] xp=470 
- start: Innkeeper Saelienne(npc 6735) @ Darnassus 67.4,15.7
- end: Arch Druid Fandral Staghelm @ Darnassus 34.8,9.3
- obj: Speak with Arch Druid Fandral Staghelm in Darnassus.
- chain: nextQuestInChain=3764 exclusiveTo=[3789, 3790] breadcrumbForQuestId=3764

## 3764 Un'Goro Soil  [ql 50 req 47] xp=4700 
- start: Arch Druid Fandral Staghelm(npc 3516) @ Darnassus 34.8,9.3
- end: Jenal @ Darnassus 31.5,8.2
- obj: Bring 20 Un'Goro Soil samples to Jenal at the Cenarion Enclave in Darnassus.
  - loot:Un'Goro Soil: object Un'Goro Dirt Pile @ Un Goro Crater 47.1,54.0
- chain: nextQuestInChain=3781 breadcrumbs=[3763, 3789, 3790]

## 3781 Morrowgrain Research  [ql 50 req 47] xp=470 
- start: Arch Druid Fandral Staghelm(npc 3516) @ Darnassus 34.8,9.3
- end: Mathrengyl Bearwalker @ Darnassus 35.4,8.4
- obj: Take the Arch Druid's Seed Voucher to Mathrengyl Bearwalker in the Cenarion Enclave of Darnassus.
- chain: preQuestSingle=[3764] nextQuestInChain=3785

## 3785 Morrowgrain Research  [ql 50 req 47] xp=4700 
- start: Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4
- end: Mathrengyl Bearwalker @ Darnassus 35.4,8.4
- obj: Use an Evergreen Pouch with a Packet of Tharlendis Seeds and two Un'Goro Soil samples to try and cultivate samples of Morrowgrain.
- obj: 
- chain: preQuestSingle=[3781] nextQuestInChain=3803

## 5091 A Call to Arms: The Plaguelands!  [ql 50 req 50] xp=470 
- start: Herald Moonstalker(npc 10878) @ Darnassus 47.8,82.0
- end: Commander Ashlam Valorfist @ Western Plaguelands 42.7,84.0
- obj: Seek out Commander Ashlam Valorfist. His base camp is located at Chillwind Camp, north of the Alterac Mountains.
- chain: nextQuestInChain=5092 exclusiveTo=[5066, 5090] breadcrumbForQuestId=5092

## 8417 A Troubled Spirit  [ql 50 req 50] xp=510 CLASS:1
- start: Torm Ragetotem(npc 3041) @ Thunder Bluff 57.2,87.4; Sorek(npc 3354) @ Orgrimmar 80.4,32.4; Christoph Walker(npc 4593) @ Undercity 46.9,15.2; Kelv Sternhammer(npc 5113) @ Ironforge 70.3,90.7; Wu Shen(npc 5479) @ Stormwind City 80.5,59.9; Darnath Bladesinger(npc 7315) @ Darnassus 58.9,35.4
- end: Fallen Hero of the Horde @ Swamp Of Sorrows 34.3,66.1
- obj: Speak with the Fallen Hero of the Horde at the entrance to the Blasted Lands.
- chain: nextQuestInChain=8423 breadcrumbForQuestId=8423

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

## 9063 Torwa Pathfinder  [ql 52 req 50] xp=510 CLASS:1024
- start: Turak Runetotem(npc 3033) @ Thunder Bluff 76.5,27.2; Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4; Theridran(npc 5505) @ Stormwind City 36.1,64.4; Loganaar(npc 12042) @ Moonglade 52.5,40.6
- end: Torwa Pathfinder @ Un Goro Crater 71.6,76.0
- obj: Speak with Torwa Pathfinder in Un'Goro Crater.
- chain: nextQuestInChain=9052 breadcrumbForQuestId=9052

## 4493 March of the Silithid  [ql 53 req 50] xp=530 
- start: Gracina Spiritmight(npc 7740) @ Darnassus 41.8,85.6
- end: Alchemist Pestlezugg @ Tanaris 50.9,27.0
- obj: Speak to Alchemist Pestlezugg in Gadgetzan.
- chain: preQuestSingle=[162] nextQuestInChain=4496

## 4510 Calm Before the Storm  [ql 54 req 50] xp=8150 
- start: Gracina Spiritmight(npc 7740) @ Darnassus 41.8,85.6
- end: Idriana @ Darnassus 39.4,42.4
- obj: Bring the Bank Voucher to Idriana in the bank of Darnassus.
- chain: preQuestSingle=[4508]

## 92344 Get to the Roots of It  [ql 55 req 45] xp=None DUNGEON
- start: Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4
- end: Mathrengyl Bearwalker @ Darnassus 35.4,8.4
- obj: Gather 10 Nordrassil Root Caps inside Blackmaw Hold for Mathrengyl Bearwalker in Darnassus.
  - loot:Nordrassil Root Cap: object 571511 @ ?
- chain: preQuestSingle=[92345, 92346]

## 3803 Morrowgrain to Darnassus  [ql 55 req 47] xp=4200 REPEAT
- start: Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4
- end: Mathrengyl Bearwalker @ Darnassus 35.4,8.4
- chain: preQuestSingle=[3785]

## 1047 The New Frontier  [ql 55 req 54] xp=560 
- start: Herald Moonstalker(npc 10878) @ Darnassus 47.8,82.0
- end: Arch Druid Fandral Staghelm @ Darnassus 34.8,9.3
- obj: Speak with Arch Druid Fandral Staghelm at the Cenarion Enclave of Darnassus about the Cenarion Circle's call to explore the frontiers of Kalimdor.
- chain: nextQuestInChain=6761 exclusiveTo=[1015, 1019]

## 6761 The New Frontier  [ql 55 req 54] xp=560 
- start: Arch Druid Fandral Staghelm(npc 3516) @ Darnassus 34.8,9.3
- end: Mathrengyl Bearwalker @ Darnassus 35.4,8.4
- obj: Speak with Mathrengyl Bearwalker at the Cenarion Enclave of Darnassus.
- chain: preQuestSingle=[1015, 1019, 1047] nextQuestInChain=6762

## 6762 Rabine Saturna  [ql 55 req 54] xp=1400 
- start: Mathrengyl Bearwalker(npc 4217) @ Darnassus 35.4,8.4
- end: Rabine Saturna @ Moonglade 51.7,45.1
- obj: Speak with Rabine Saturna in the village of Nighthaven, Moonglade. Moonglade lies between Felwood and Winterspring, accessible through a path out of Timbermaw Hold.
- chain: preQuestSingle=[6761] nextQuestInChain=1124

## 7494 Feathermoon Stronghold  [ql 57 req 54] xp=1500 DUNGEON
- start: Crier Goodman(npc 2198) @ Stormwind City 56.4,74.1; Courier Hammerfall(npc 10877) @ Ironforge 55.9,81.4; Herald Moonstalker(npc 10878) @ Darnassus 47.8,82.0
- end: Latronicus Moonspear @ Feralas 30.4,46.2
- obj: Speak with Latronicus Moonspear at the Feathermoon Stronghold in Feralas.
- chain: nextQuestInChain=7488 breadcrumbForQuestId=7488

## 8718 Bladeswift the Elder  [ql 60 req 1] xp=None 
- start: Elder Bladeswift(npc 15598) @ Darnassus 33.5,14.3
- end: Elder Bladeswift @ Darnassus 33.5,14.3

## 8797 The Alliance Needs Your Help!  [ql 60 req 1] xp=9950 
- start: Master Sergeant Moonshadow(npc 15709) @ Darnassus 39.1,38.3
- end: Field Marshal Snowfall @ Ironforge 61.3,74.2
- obj: Speak with Field Marshal Snowfall in Ironforge's Military Ward.
- chain: exclusiveTo=[8795, 8796]

## 8813 One Commendation Signet  [ql 60 req 1] xp=None REPEAT
- start: Ironforge Commendation Officer(npc 15734) @ Ironforge 61.1,77.0; Officer Lunalight(npc 15762) @ Darnassus 38.2,38.6
- end: Officer Lunalight @ Darnassus 38.2,38.6
- chain: nextQuestInChain=8836

## 8821 Ten Commendation Signets  [ql 60 req 1] xp=None REPEAT
- start: Ironforge Commendation Officer(npc 15734) @ Ironforge 61.1,77.0; Officer Lunalight(npc 15762) @ Darnassus 38.2,38.6
- end: Officer Lunalight @ Darnassus 38.2,38.6
- chain: nextQuestInChain=8837

## 8836 One Commendation Signet  [ql 60 req 1] xp=None REPEAT
- start: Officer Lunalight(npc 15762) @ Darnassus 38.2,38.6
- end: Officer Lunalight @ Darnassus 38.2,38.6
- chain: preQuestSingle=[8813]

## 8837 Ten Commendation Signets  [ql 60 req 1] xp=None REPEAT
- start: Officer Lunalight(npc 15762) @ Darnassus 38.2,38.6
- end: Officer Lunalight @ Darnassus 38.2,38.6
- chain: preQuestSingle=[8821]

## 8899 Dearest Colara,  [ql 60 req 1] xp=None 
- start: Aldris Fourclouds(npc 16001) @ Darnassus 42.0,42.3
- end: Colara Dean @ Stormwind City 61.7,75.5
- obj: Deliver the Immaculate Letter to Colara Dean outside the bank in Stormwind.
- chain: nextQuestInChain=8903 exclusiveTo=[8897, 8898] breadcrumbForQuestId=8903

## 60860 Your Reward has Arrived!  [ql 60 req 1] xp=None 
- start: Innkeeper Firebrew(npc 5111) @ Ironforge 18.1,51.5; Innkeeper Saelienne(npc 6735) @ Darnassus 67.4,15.7; Innkeeper Allison(npc 6740) @ Stormwind City 60.4,75.3; Innkeeper Norman(npc 6741) @ Undercity 67.7,37.9; Innkeeper Pala(npc 6746) @ Thunder Bluff 45.8,64.7; Innkeeper Gryshka(npc 6929) @ Orgrimmar 54.1,68.4
- end: Innkeeper Firebrew @ Ironforge 18.1,51.5; Innkeeper Saelienne @ Darnassus 67.4,15.7; Innkeeper Allison @ Stormwind City 60.4,75.3; Innkeeper Norman @ Undercity 67.7,37.9; Innkeeper Pala @ Thunder Bluff 45.8,64.7; Innkeeper Gryshka @ Orgrimmar 54.1,68.4
- chain: exclusiveTo=[60870]

## 8357 Dancing for Marzipan  [ql 60 req 10] xp=None REPEAT
- start: Innkeeper Saelienne(npc 6735) @ Darnassus 67.4,15.7
- end: Innkeeper Saelienne @ Darnassus 67.4,15.7
- obj: Do a dance emote at Innkeeper Saelienne, and in exchange you'll receive Darnassus Marzipan!
  - kill: Innkeeper Saelienne L30-30 normal @ Darnassus 67.4,15.7

## 7792 A Donation of Wool  [ql 60 req 12] xp=660 
- start: Raedon Duskstriker(npc 14725) @ Darnassus 64.0,23.0
- end: Raedon Duskstriker @ Darnassus 64.0,23.0
  - loot:Wool Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Wool Cloth: object 2847 @ ?
  - loot:Wool Cloth: object Battered Chest @ Redridge Mountains 24.2,48.6
  - loot:Wool Cloth: object Solid Chest @ Wetlands 36.3,44.6
  - loot:Wool Cloth: object Armor Crate @ Darkshore 44.8,31.0
  - loot:Wool Cloth: object 3714 @ ?

## 7798 A Donation of Silk  [ql 60 req 26] xp=1650 
- start: Raedon Duskstriker(npc 14725) @ Darnassus 64.0,23.0
- end: Raedon Duskstriker @ Darnassus 64.0,23.0
  - loot:Silk Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Silk Cloth: object Battered Chest @ Redridge Mountains 24.2,48.6
  - loot:Silk Cloth: object Solid Chest @ Wetlands 36.3,44.6
  - loot:Silk Cloth: object Solid Chest @ Duskwood 50.9,62.2
  - loot:Silk Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Silk Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4

## 7799 A Donation of Mageweave  [ql 60 req 40] xp=3300 
- start: Raedon Duskstriker(npc 14725) @ Darnassus 64.0,23.0
- end: Raedon Duskstriker @ Darnassus 64.0,23.0
  - loot:Mageweave Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Mageweave Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 39.3,57.9
  - loot:Mageweave Cloth: object 105570 @ ?
  - loot:Mageweave Cloth: object Horde Chest @ Arathi Highlands 61.0,57.0

## 7800 A Donation of Runecloth  [ql 60 req 50] xp=6600 
- start: Raedon Duskstriker(npc 14725) @ Darnassus 64.0,23.0
- end: Raedon Duskstriker @ Darnassus 64.0,23.0
  - loot:Runecloth: object 181800 @ ?
  - loot:Runecloth: object 181802 @ ?
  - loot:Runecloth: object 181804 @ ?
- chain: preQuestGroup=[7792, 7798, 7799] nextQuestInChain=7801

## 7801 Additional Runecloth  [ql 60 req 50] xp=None REPEAT
- start: Raedon Duskstriker(npc 14725) @ Darnassus 64.0,23.0
- end: Raedon Duskstriker @ Darnassus 64.0,23.0
  - loot:Runecloth: object 181800 @ ?
  - loot:Runecloth: object 181802 @ ?
  - loot:Runecloth: object 181804 @ ?
- chain: preQuestSingle=[7800]

## 99205 Swift as the Wind  [ql 60 req 60] xp=None RACE:8
- start: Jartsam(npc 4753) @ Darnassus 38.7,15.8
- end: Lelanai @ Darnassus 38.3,15.4
- obj: Learn the Journeyman Riding skill from Jartsam.
  - kill: Jartsam L45-45 normal @ Darnassus 38.7,15.8

## 99214 An Epic Ride  [ql 60 req 60] xp=None RACE:8
- start: Lelanai(npc 4730) @ Darnassus 38.3,15.4
- end: Lelanai @ Darnassus 38.3,15.4
- obj: Inspect the armored riding sabers to choose your epic mount.
  - kill: Swift Stormsaber L1-2 normal @ Darnassus 38.2,15.7
  - kill: Swift Mistsaber L1-2 normal @ Darnassus 38.3,16.0
  - kill: Swift Frostsaber L1-2 normal @ Darnassus 38.1,15.6
