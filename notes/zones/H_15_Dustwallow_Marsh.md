# H quests: Dustwallow Marsh (15) — 60 quests

## 79952 RwlRwlRwlRwl!  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Waterlogged Book(object 423900) @ Dustwallow Marsh 57.2,20.8
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:RwlRwlRwlRwl!: object Waterlogged Book @ Dustwallow Marsh 57.2,20.8

## 1201 Theramore Spies  [ql 35 req 30] xp=2750 
- start: Nazeer Bloodpike(npc 4791) @ Dustwallow Marsh 35.2,30.7
- end: Nazeer Bloodpike @ Dustwallow Marsh 35.2,30.7
- obj: Kill 9 Theramore Infiltrators, then return to Nazeer Bloodpike in Brackenwall Village.
  - kill: Theramore Infiltrator L35-36 normal @ Dustwallow Marsh 39.9,27.6
- chain: nextQuestInChain=1202

## 1202 The Theramore Docks  [ql 35 req 30] xp=2750 
- start: Nazeer Bloodpike(npc 4791) @ Dustwallow Marsh 35.2,30.7
- end: Nazeer Bloodpike @ Dustwallow Marsh 35.2,30.7
- obj: Bring the Captain's Documents to Nazeer Bloodpike in Brackenwall Village.
  - loot:Captain's Documents: object Captain's Footlocker @ Dustwallow Marsh 71.5,51.2
- chain: preQuestSingle=[1201]

## 1203 Jarl Needs a Blade  [ql 35 req 30] xp=3450 
- start: "Swamp Eye" Jarl(npc 4792) @ Dustwallow Marsh 55.4,26.3
- end: "Swamp Eye" Jarl @ Dustwallow Marsh 55.4,26.3
- obj: Bring a Moonsteel Broadsword to Jarl in Dustwallow Marsh.
- chain: preQuestSingle=[1206] exclusiveTo=[81570]

## 1206 Jarl Needs Eyes  [ql 35 req 30] xp=2750 
- start: "Swamp Eye" Jarl(npc 4792) @ Dustwallow Marsh 55.4,26.3
- end: "Swamp Eye" Jarl @ Dustwallow Marsh 55.4,26.3
- obj: Bring 40 Unpopped Darkmist Eyes to "Swamp Eye" Jarl at the Swamplight Manor.
  - drop:Unpopped Darkmist Eye: Darkmist Spider L35-36 normal @ Dustwallow Marsh 32.8,22.2
  - drop:Unpopped Darkmist Eye: Darkmist Lurker L37-38 normal @ Dustwallow Marsh 31.6,22.0
  - drop:Unpopped Darkmist Eye: Darkmist Recluse L36-37 normal @ Dustwallow Marsh 32.4,22.3
  - drop:Unpopped Darkmist Eye: Darkmist Silkspinner L38-39 normal @ Dustwallow Marsh 33.0,22.1
  - drop:Unpopped Darkmist Eye: Darkmist Widow L40-40 rare @ Dustwallow Marsh 31.1,20.4
- chain: preQuestSingle=[1218] nextQuestInChain=1203

## 1218 Soothing Spices  [ql 35 req 30] xp=1350 
- start: "Swamp Eye" Jarl(npc 4792) @ Dustwallow Marsh 55.4,26.3
- end: "Swamp Eye" Jarl @ Dustwallow Marsh 55.4,26.3
- obj: Bring 3 Soothing Spices to "Swamp Eye" Jarl in Dustwallow Marsh.
- chain: nextQuestInChain=1206

## 1238 The Lost Report  [ql 35 req 30] xp=2050 
- start: Loose Dirt(object 20985) @ Dustwallow Marsh 55.4,25.9
- end: Nazeer Bloodpike @ Dustwallow Marsh 35.2,30.7
- obj: Bring the Spy's Report to Nazeer Bloodpike in Brackenwall Village.
- chain: nextQuestInChain=1239

## 1239 The Severed Head  [ql 35 req 30] xp=2050 
- start: Loose Dirt(object 20985) @ Dustwallow Marsh 55.4,25.9
- end: Nazeer Bloodpike @ Dustwallow Marsh 35.2,30.7
- obj: Bring the Defiant Orc Head to Nazeer Bloodpike in Brackenwall Village.
- chain: preQuestSingle=[1238] nextQuestInChain=1240

## 1240 The Troll Witchdoctor  [ql 35 req 30] xp=2750 
- start: Nazeer Bloodpike(npc 4791) @ Dustwallow Marsh 35.2,30.7
- end: Kin'weelay @ Stranglethorn Vale 32.3,27.7
- obj: Take the Defiant Orc Head to Kin'weelay in the Grom'gol Base Camp in Stranglethorn Vale.
- chain: preQuestSingle=[1239] nextQuestInChain=1261

## 1251 The Black Shield  [ql 35 req 30] xp=690 
- start: Black Shield(object 20992) @ Dustwallow Marsh 29.6,48.6
- end: Krog @ Dustwallow Marsh 36.4,31.9
- obj: Bring the Blackened Iron Shield to Krog in Brackenwall Village.
- chain: nextQuestInChain=1321

## 1268 Suspicious Hoofprints  [ql 35 req 30] xp=1350 
- start: Hoofprints(object 21015) @ Dustwallow Marsh 29.7,47.6; Hoofprints(object 21016) @ Dustwallow Marsh 29.7,47.6
- end: Krog @ Dustwallow Marsh 36.4,31.9
- obj: Report about the suspicious prints at the Shady Rest Inn to Krog in Brackenwall Village.

## 1321 The Black Shield  [ql 35 req 30] xp=275 
- start: Krog(npc 4926) @ Dustwallow Marsh 36.4,31.9
- end: Do'gol @ Dustwallow Marsh 36.5,30.8
- obj: Show the Blackened Iron Shield to Do'gol in Brackenwall Village.
- chain: preQuestSingle=[1251] nextQuestInChain=1322

## 81570 Jarl Needs a Blade  [ql 35 req 30] xp=None 
- start: "Swamp Eye" Jarl(npc 4792) @ Dustwallow Marsh 55.4,26.3
- end: "Swamp Eye" Jarl @ Dustwallow Marsh 55.4,26.3
- obj: Bring a Moonsteel Broadsword to Jarl in Dustwallow Marsh.
- chain: exclusiveTo=[1203]

## 1177 Hungry!  [ql 36 req 32] xp=2800 
- start: Mudcrush Durtfeet(npc 4503) @ Dustwallow Marsh 35.1,38.3
- end: Mudcrush Durtfeet @ Dustwallow Marsh 35.1,38.3
- obj: Mudcrush Durtfeet in northern Dustwallow wants 12 Mirefin Heads.
  - drop:Mirefin Head: Mirefin Oracle L37-38 normal @ Dustwallow Marsh 60.6,8.7
  - drop:Mirefin Head: Mirefin Coastrunner L36-37 normal @ Dustwallow Marsh 56.7,15.6
  - drop:Mirefin Head: Mirefin Warrior L37-38 normal @ Dustwallow Marsh 61.4,15.3
  - drop:Mirefin Head: Mirefin Puddlejumper L35-36 normal @ Dustwallow Marsh 57.1,21.4
  - drop:Mirefin Head: Mirefin Muckdweller L36-37 normal @ Dustwallow Marsh 60.5,8.8
  - drop:Mirefin Head: Mirefin Murloc L35-36 normal @ Dustwallow Marsh 56.9,17.7

## 1269 Lieutenant Paval Reethe  [ql 37 req 30] xp=710 
- start: Theramore Guard Badge(object 21042) @ Dustwallow Marsh 29.8,48.2
- end: Krog @ Dustwallow Marsh 36.4,31.9
- obj: Bring Reethe's Badge to Krog in Brackenwall Village.
- chain: nextQuestInChain=1273

## 1270 Stinky's Escape  [ql 37 req 30] xp=2850 
- start: "Stinky" Ignatz(npc 4880) @ Dustwallow Marsh 46.9,17.5
- end: Mebok Mizzyrix @ The Barrens 62.4,37.6
- obj: Escort "Stinky" Ignatz, then speak with Mebok Mizzyrix in Ratchet.

## 1273 Questioning Reethe  [ql 37 req 30] xp=3550 
- start: Ogron(npc 4983) @ Dustwallow Marsh 41.0,36.7
- end: Krog @ Dustwallow Marsh 36.4,31.9
- obj: Go with Ogron to speak with Reethe, then return to Krog in Brackenwall Village.
  - kill: Paval Reethe L35-35 normal @ Dustwallow Marsh 42.6,38.1
- chain: preQuestSingle=[1269]

## 1276 The Black Shield  [ql 37 req 30] xp=1400 
- start: Krog(npc 4926) @ Dustwallow Marsh 36.4,31.9
- end: Mosarn @ Thunder Bluff 54.0,80.8
- obj: Show the Blackened Iron Shield to Mosarn in Thunder Bluff.
- chain: preQuestGroup=[1273, 1323]

## 1322 The Black Shield  [ql 37 req 30] xp=2850 
- start: Do'gol(npc 5087) @ Dustwallow Marsh 36.5,30.8
- end: Do'gol @ Dustwallow Marsh 36.5,30.8
- obj: Acquire 6 Acidic Venom Sacs for Do'gol in Brackenwall Village.
  - drop:Acidic Venom Sac: Darkfang Lurker L36-37 normal @ ?
  - drop:Acidic Venom Sac: Darkfang Creeper L38-39 normal @ Dustwallow Marsh 42.0,48.2
  - drop:Acidic Venom Sac: Darkfang Spider L35-36 normal @ Dustwallow Marsh 49.4,18.6
  - drop:Acidic Venom Sac: Darkfang Venomspitter L37-38 normal @ Dustwallow Marsh 50.9,27.5
  - drop:Acidic Venom Sac: Giant Darkfang Spider L40-41 normal @ Dustwallow Marsh 52.7,56.7
- chain: preQuestSingle=[1321] nextQuestInChain=1323

## 1323 The Black Shield  [ql 37 req 30] xp=1400 
- start: Do'gol(npc 5087) @ Dustwallow Marsh 36.5,30.8
- end: Krog @ Dustwallow Marsh 36.4,31.9
- obj: Talk with Krog in Brackenwall Village.
- chain: preQuestSingle=[1322]

## 1949 Hidden Secrets  [ql 38 req 30] xp=1450 CLASS:128
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Magus Tirth @ Thousand Needles 78.3,75.7
- obj: Speak with Magus Tirth in the Shimmering Flats.
- chain: preQuestSingle=[1947] nextQuestInChain=1950

## 1261 Marg Speaks  [ql 40 req 30] xp=3150 
- start: Bubbling Cauldron(object 2076) @ Stranglethorn Vale 32.2,27.6
- end: Nazeer Bloodpike @ Dustwallow Marsh 35.2,30.7
- obj: Bring the Jeweled Pendant to Nazeer in Brackenwall Village.
  - drop:Jeweled Pendant: Muckshell Razorclaw L43-44 normal @ Dustwallow Marsh 55.2,63.1
  - drop:Jeweled Pendant: Muckshell Clacker L39-40 normal @ Dustwallow Marsh 56.3,51.0
  - drop:Jeweled Pendant: Muckshell Scrabbler L42-43 normal @ Dustwallow Marsh 57.2,58.3
  - drop:Jeweled Pendant: Muckshell Snapclaw L40-41 normal @ Dustwallow Marsh 60.0,52.0
  - drop:Jeweled Pendant: Muckshell Pincer L41-42 normal @ Dustwallow Marsh 59.8,65.6
  - drop:Jeweled Pendant: Lord Angler L44-44 rare @ Dustwallow Marsh 57.8,61.6
- chain: preQuestSingle=[1240] nextQuestInChain=1262

## 1262 Report to Zor  [ql 40 req 30] xp=3150 
- start: Nazeer Bloodpike(npc 4791) @ Dustwallow Marsh 35.2,30.7
- end: Zor Lonetree @ Orgrimmar 38.9,38.4
- obj: Bring the Jeweled Pendant to Zor Lonetree in Orgrimmar.
- chain: preQuestSingle=[1261] nextQuestInChain=7541

## 1948 Items of Power  [ql 40 req 30] xp=3150 CLASS:128
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Bring 1 Jade and the Bolt Charged Bramble to Tabetha in Dustwallow Marsh.
  - loot:Jade: object Tin Vein @ Arathi Highlands 49.3,58.6
  - loot:Jade: object Gold Vein @ Arathi Highlands 52.6,55.9
  - loot:Jade: object Iron Deposit @ Arathi Highlands 49.1,58.3
  - loot:Jade: object Tin Vein @ Redridge Mountains 13.9,18.6
  - loot:Jade: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Jade: object Solid Chest @ Duskwood 50.9,62.2
  - loot:Bolt Charged Bramble: object Bolt Charged Bramble @ Arathi Highlands 52.0,50.8
- chain: preQuestSingle=[1947]

## 1952 Mage's Wand  [ql 40 req 30] xp=3150 CLASS:128
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Speak with Tabetha after her ritual.
- chain: preQuestGroup=[1948, 1951]

## 7541 Service to the Horde  [ql 40 req 30] xp=1950 
- start: Zor Lonetree(npc 4047) @ Orgrimmar 38.9,38.4
- end: Zor Lonetree @ Orgrimmar 38.9,38.4
- chain: preQuestSingle=[1262]

## 1954 The Infernal Orb  [ql 40 req 35] xp=2350 CLASS:128
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Bring an Infernal Orb to Tabetha in Dustwallow Marsh.
  - drop:Infernal Orb: Burning Blade Summoner L38-39 normal @ Desolace 67.6,77.8
- chain: nextQuestInChain=1955 breadcrumbs=[1953]

## 1955 The Exorcism  [ql 40 req 35] xp=2350 CLASS:128 ELITE
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Kill the Demon of the Orb, then speak with Tabetha.
  - kill: Demon of the Orb L40-40 elite @ Dustwallow Marsh 45.8,57.0
- chain: preQuestSingle=[1954] nextQuestInChain=1956

## 1956 Power in Uldaman  [ql 40 req 35] xp=3900 CLASS:128 ELITE
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Retrieve an Obsidian Power Source and bring it to Tabetha in Dustwallow Marsh.
  - drop:Obsidian Power Source: Obsidian Sentinel L42-42 elite @ ?
- chain: preQuestSingle=[1955] nextQuestInChain=1957

## 1957 Mana Surges  [ql 40 req 35] xp=2350 CLASS:128
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Kill 12 Mana Surges in the allowed time limit.
  - kill: Mana Surge L40-40 normal @ Dustwallow Marsh 45.8,56.9
- chain: preQuestSingle=[1956] nextQuestInChain=1958

## 1958 Celestial Power  [ql 40 req 35] xp=3150 CLASS:128
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- chain: preQuestSingle=[1957]

## 4961 Cleansing of the Orb of Orahil  [ql 40 req 35] xp=2350 CLASS:256 ELITE
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Kill the Demon of the Orb, then speak with Tabetha.
  - kill: Demon of the Orb L40-40 elite @ Dustwallow Marsh 45.8,57.0
- chain: preQuestGroup=[1799, 4962] nextQuestInChain=4976

## 4976 Returning the Cleansed Orb  [ql 40 req 35] xp=1550 CLASS:256
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Menara Voidrender @ The Barrens 62.5,35.5
- obj: Return the Cleansed Infernal Orb to Menara Voidrender in the Barrens.
- chain: preQuestSingle=[4961]

## 1166 Overlord Mok'Morokk's Concern  [ql 43 req 38] xp=4450 
- start: Overlord Mok'Morokk(npc 4500) @ Dustwallow Marsh 36.3,31.4
- end: Overlord Mok'Morokk @ Dustwallow Marsh 36.3,31.4
- obj: Overlord Mok'Morokk in Brackenwall Village wants you to retrieve his grog, snuff and strongbox in Dustwallow Swamp.
  - loot:Mok'Morokk's Snuff: object Mok'Morokk's Snuff @ Dustwallow Marsh 44.5,66.0
  - loot:Mok'Morokk's Grog: object Mok'Morokk's Grog @ Dustwallow Marsh 38.7,65.6
  - loot:Mok'Morokk's Strongbox: object Mok'Morokk's Strongbox @ Dustwallow Marsh 36.6,69.6

## 1168 Army of the Black Dragon  [ql 43 req 38] xp=3600 
- start: Tharg(npc 4502) @ Dustwallow Marsh 37.4,31.4
- end: Tharg @ Dustwallow Marsh 37.4,31.4
- obj: Tharg in Brackenwall Village wants you to kill 10 Firemane Scouts, 10 Firemane Ash Tails, and 5 Firemane Scalebanes.
  - kill: Firemane Scout L41-42 normal @ Dustwallow Marsh 42.8,69.6
  - kill: Firemane Ash Tail L42-43 normal @ Dustwallow Marsh 42.4,68.4
  - kill: Firemane Scalebane L43-44 normal @ Dustwallow Marsh 49.2,74.3

## 1169 Identifying the Brood  [ql 43 req 38] xp=5350 
- start: Draz'Zilb(npc 4501) @ Dustwallow Marsh 37.1,33.1
- end: Draz'Zilb @ Dustwallow Marsh 37.1,33.1
- obj: Draz'Zilb in Brackenwall Village would like you to bring him 15 Searing Tongues and 15 Searing Hearts.
  - drop:Searing Tongue: Searing Hatchling L41-42 normal @ Dustwallow Marsh 46.2,73.3
  - drop:Searing Tongue: Searing Whelp L42-43 normal @ Dustwallow Marsh 45.7,73.7
  - drop:Searing Heart: Searing Hatchling L41-42 normal @ Dustwallow Marsh 46.2,73.3
  - drop:Searing Heart: Searing Whelp L42-43 normal @ Dustwallow Marsh 45.7,73.7
- chain: nextQuestInChain=1170

## 1170 The Brood of Onyxia  [ql 43 req 38] xp=360 
- start: Draz'Zilb(npc 4501) @ Dustwallow Marsh 37.1,33.1
- end: Overlord Mok'Morokk @ Dustwallow Marsh 36.3,31.4
- obj: Speak with Overlord Mok'Morokk in Brackenwall Village.
- chain: preQuestSingle=[1169] nextQuestInChain=1171

## 1171 The Brood of Onyxia  [ql 43 req 38] xp=360 
- start: Overlord Mok'Morokk(npc 4500) @ Dustwallow Marsh 36.3,31.4
- end: Draz'Zilb @ Dustwallow Marsh 37.1,33.1
- obj: Speak with Draz'Zilb in Brackenwall Village.
- chain: preQuestSingle=[1170] nextQuestInChain=1172

## 98192 Skin Careful, Skin Sharp  [ql 43 req 38] xp=3600 
- start: Krak(npc 4883) @ Dustwallow Marsh 36.4,30.9
- end: Krak @ Dustwallow Marsh 36.4,30.9
- obj: Bring 8 Intact Raptor Hides to Krak in Brackenwall Village.
  - drop:Intact Raptor Hide: Bloodfen Razormaw L39-40 normal @ Dustwallow Marsh 33.7,67.6
  - drop:Intact Raptor Hide: Bloodfen Lashtail L40-41 normal @ Dustwallow Marsh 34.0,67.0

## 98205 Whelps are the Worst!  [ql 44 req 39] xp=3750 
- start: Drazzit Dripvalve(npc 270723) @ Dustwallow Marsh 41.0,75.7
- end: Drazzit Dripvalve @ Dustwallow Marsh 41.0,75.7
- obj: Slay 8 Searing Hatchlings and 8 Searing Whelps.
  - kill: Searing Hatchling L41-42 normal @ Dustwallow Marsh 46.2,73.3
  - kill: Searing Whelp L42-43 normal @ Dustwallow Marsh 45.7,73.7

## 98215 Dragon Scales, Post Burnt Tails  [ql 44 req 39] xp=3750 
- start: Drazzit Dripvalve(npc 270723) @ Dustwallow Marsh 41.0,75.7
- end: Drazzit Dripvalve @ Dustwallow Marsh 41.0,75.7
- obj: Bring 20 Shed Dark Dragonscales to Drazzit Dripvalve.
  - drop:Shed Dark Dragonscale: Searing Hatchling L41-42 normal @ Dustwallow Marsh 46.2,73.3
  - drop:Shed Dark Dragonscale: Searing Whelp L42-43 normal @ Dustwallow Marsh 45.7,73.7
  - drop:Shed Dark Dragonscale: Firemane Scout L41-42 normal @ Dustwallow Marsh 42.8,69.6
  - drop:Shed Dark Dragonscale: Firemane Ash Tail L42-43 normal @ Dustwallow Marsh 42.4,68.4
  - loot:Shed Dark Dragonscale: object Shed Dark Dragonscale @ Dustwallow Marsh 44.9,75.1

## 98231 Active Ingredient  [ql 44 req 39] xp=3750 
- start: Gizzix Grimegurgle(npc 270727) @ Dustwallow Marsh 41.0,75.7
- end: Gizzix Grimegurgle @ Dustwallow Marsh 41.0,75.7
- obj: Bring 10 Wyrmtail to Gizzix Grimegurgle.
  - loot:Wyrmtail: object Wyrmtail @ Dustwallow Marsh 46.4,75.2

## 1205 Deadmire  [ql 45 req 35] xp=3900 
- start: Melor Stonehoof(npc 3441) @ Thunder Bluff 61.5,80.9
- end: Melor Stonehoof @ Thunder Bluff 61.5,80.9
- obj: Bring Deadmire's Tooth to Melor in Thunder Bluff.
  - drop:Deadmire's Tooth: Deadmire L45-45 normal @ Dustwallow Marsh 50.2,52.7
- chain: nextQuestInChain=97378

## 6607 Nat Pagle, Angler Extreme  [ql 45 req 35] xp=3900 PROF
- start: Nat Pagle(npc 12919) @ Dustwallow Marsh 58.6,60.1
- end: Nat Pagle @ Dustwallow Marsh 58.6,60.1
- obj: Nat Pagle wants you to catch the following fish:
- obj: 
  - loot:Feralas Ahi: object Feralas Ahi Fishing Location @ Feralas 62.8,51.6
  - loot:Misty Reed Mahi Mahi: object Misty Reed Mahi Mahi Fishing Location @ Swamp Of Sorrows 87.1,61.4
  - loot:Sar'theris Striker: object Sar'theris Striker Fishing Location @ Desolace 28.8,62.1
  - loot:Savage Coast Blue Sailfin: object Savage Coast Blue Sailfin Fishing Location @ Stranglethorn Vale 28.5,34.6
- chain: breadcrumbs=[6608, 6609]

## 1172 The Brood of Onyxia  [ql 45 req 38] xp=4850 
- start: Draz'Zilb(npc 4501) @ Dustwallow Marsh 37.1,33.1
- end: Draz'Zilb @ Dustwallow Marsh 37.1,33.1
- obj: Draz'Zilb in Brackenwall Village wants you to destroy 5 Eggs of Onyxia.
- chain: preQuestSingle=[1171] nextQuestInChain=1173

## 1173 Challenge Overlord Mok'Morokk  [ql 45 req 38] xp=4850 
- start: Overlord Mok'Morokk(npc 4500) @ Dustwallow Marsh 36.3,31.4
- end: Draz'Zilb @ Dustwallow Marsh 37.1,33.1
- obj: Defeat Mok'Morokk and report the news to Draz'Zilb in Brackenwall Village.
- chain: preQuestSingle=[1172]

## 2846 Tiara of the Deep  [ql 46 req 40] xp=6050 DUNGEON ELITE
- start: Tabetha(npc 6546) @ Dustwallow Marsh 46.1,57.1
- end: Tabetha @ Dustwallow Marsh 46.1,57.1
- obj: Bring the Tiara of the Deep to Tabetha in Dustwallow Marsh.
  - drop:Tiara of the Deep: Hydromancer Velratha L46-46 elite @ ?
- chain: breadcrumbs=[2861]

## 626 Cortello's Riddle  [ql 51 req 35] xp=6100 
- start: Musty Scroll(object 2555) @ Dustwallow Marsh 31.1,66.1
- end: Cortello's Treasure @ The Hinterlands 80.8,46.8
- obj: Solve the riddle!
- chain: preQuestSingle=[625]

## 95283 The Missing Kor'kron  [ql 53 req 48] xp=1300 
- start: Eitrigg(npc 3144) @ Orgrimmar 34.3,39.4
- end: Nazeer Bloodpike @ Dustwallow Marsh 35.2,30.7
- obj: Speak with Nazeer Bloodspike in Brackenwall Village.

## 95284 The Elite of the Elite  [ql 53 req 48] xp=1300 
- start: Nazeer Bloodpike(npc 4791) @ Dustwallow Marsh 35.2,30.7
- end: Sergeant Ulka @ Dustwallow Marsh 70.3,18.9
- obj: Find the missing Kor'kron Elites.
- chain: nextQuestInChain=95285

## 95285 Right Place, Wrong Time  [ql 53 req 48] xp=1300 
- start: Sergeant Ulka(npc 260383) @ Dustwallow Marsh 70.3,18.9
- end: Sergeant Ulka @ Dustwallow Marsh 70.3,18.9
- obj: Speak with Sergeant Ulka to learn more about the situation on Alcaz Isle.
- chain: preQuestSingle=[95284] nextQuestInChain=95309

## 95309 No Orc Left Behind  [ql 53 req 48] xp=None DUNGEON
- start: Sergeant Ulka(npc 260383) @ Dustwallow Marsh 70.3,18.9
- end: 
- obj: Enter the Alcaz Prison and find Commander Folkar.
- chain: preQuestSingle=[95285]

## 96332 A Little Payback  [ql 53 req 48] xp=None DUNGEON
- start: Sergeant Ulka(npc 260383) @ Dustwallow Marsh 70.3,18.9
- end: Sergeant Ulka @ Dustwallow Marsh 70.3,18.9
- obj: Enter the Alcaz Prison and slay 15 Strashasz Soldiers, 8 Strashaz Enchantresses, and bring the head of Tidemistress Ca'zass to Sergeant Ulka.
- chain: preQuestSingle=[95285]

## 96334 Blood Red Bandanas  [ql 53 req 48] xp=None DUNGEON ELITE
- start: Sergeant Ulka(npc 260383) @ Dustwallow Marsh 70.3,18.9
- end: Eitrigg @ Orgrimmar 34.3,39.4
- obj: Enter Alcaz Prison and collect 8 Blood Red Bandanas from the human guards there.
  - drop:Blood Red Bandana: Alcaz Chaplain LNone-None elite @ ?
  - drop:Blood Red Bandana: Defias Truthfinder LNone-None elite @ ?
  - drop:Blood Red Bandana: Defias Mercenary LNone-None elite @ ?
  - drop:Blood Red Bandana: Defias Bounty Hunter LNone-None elite @ ?
  - drop:Blood Red Bandana: Renegade Conjurer LNone-None elite @ ?
  - drop:Blood Red Bandana: Alcaz Jailer LNone-None elite @ ?
  - drop:Blood Red Bandana: Overseer Wrex LNone-None elite @ ?
  - drop:Blood Red Bandana: The Questioner LNone-None elite @ ?
- chain: preQuestSingle=[95285]

## 6570 Emberstrife  [ql 60 req 55] xp=4950 
- start: Myranda the Hag(npc 11872) @ Western Plaguelands 50.8,77.8
- end: Emberstrife @ Dustwallow Marsh 56.7,87.7
- obj: Travel to the Wyrmbog in Dustwallow Marsh and seek out Emberstrife's Den. Once inside, wear the Amulet of Draconic Subversion and speak with Emberstrife.
- obj: 
- chain: preQuestSingle=[6569]

## 6582 The Test of Skulls, Scryer  [ql 60 req 55] xp=6600 ELITE
- start: Emberstrife(npc 10321) @ Dustwallow Marsh 56.7,87.7
- end: Emberstrife @ Dustwallow Marsh 56.7,87.7
- obj: You must find the blue dragonflight drake champion, Scryer, and slay him. Pry his skull from his corpse and return it to Emberstrife.
- obj: 
  - drop:The Skull of Scryer: Scryer L60-60 elite @ Winterspring 52.7,55.9
  - drop:The Skull of Scryer: Icemaw LNone-None elite @ ?
- chain: preQuestSingle=[6570]

## 6583 The Test of Skulls, Somnus  [ql 60 req 55] xp=6600 ELITE
- start: Emberstrife(npc 10321) @ Dustwallow Marsh 56.7,87.7
- end: Emberstrife @ Dustwallow Marsh 56.7,87.7
- obj: Destroy the drake champion of the Green Flight, Somnus. Take his skull and return it to Emberstrife.
  - drop:The Skull of Somnus: Somnus L62-62 elite @ Swamp Of Sorrows 76.0,66.6
- chain: preQuestSingle=[6570]

## 6584 The Test of Skulls, Chronalis  [ql 60 req 55] xp=6600 ELITE
- start: Emberstrife(npc 10321) @ Dustwallow Marsh 56.7,87.7
- end: Emberstrife @ Dustwallow Marsh 56.7,87.7
- obj: Guarding the Caverns of Time in the Tanaris Desert is Chronalis, child of Nozdormu. Destroy him and return his skull to Emberstrife.
  - drop:The Skull of Chronalis: Chronalis L61-61 elite @ Tanaris 64.2,48.5
- chain: preQuestSingle=[6570]

## 6585 The Test of Skulls, Axtroz  [ql 60 req 55] xp=6600 ELITE
- start: Emberstrife(npc 10321) @ Dustwallow Marsh 56.7,87.7
- end: Emberstrife @ Dustwallow Marsh 56.7,87.7
- obj: Travel to Grim Batol and track down Axtroz, drake champion of the Red Flight. Destroy him and take his skull. Return the skull to Emberstrife.
  - drop:The Skull of Axtroz: Axtroz L62-62 elite @ Wetlands 81.8,48.2
- chain: preQuestGroup=[6582, 6583, 6584] nextQuestInChain=6601

## 6601 Ascension...  [ql 60 req 55] xp=4950 
- start: Emberstrife(npc 10321) @ Dustwallow Marsh 56.7,87.7
- end: Rexxar @ Desolace 54.0,2.0
- obj: It would appear as if the charade is over. You know that the Amulet of Draconic Subversion that Myranda the Hag created for you will not function inside Blackrock Spire. Perhaps you should find Rexxar
- chain: preQuestSingle=[6585] nextQuestInChain=6602
