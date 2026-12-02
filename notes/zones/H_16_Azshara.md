# H quests: Azshara (16) — 91 quests

## 81952 Everyday Etiquette  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441250) @ Azshara 20.7,62.0
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Everyday Etiquette: object Book @ Azshara 20.7,62.0

## 5535 Spiritual Unrest  [ql 47 req 45] xp=4200 
- start: Loh'atu(npc 11548) @ Azshara 11.4,78.2
- end: Loh'atu @ Azshara 11.4,78.2
- obj: Destroy 6 Highborne Apparitions and 6 Highborne Lichlings before returning to Loh'atu in Azshara.
  - kill: Highborne Apparition L45-46 normal @ Azshara 16.2,70.5
  - kill: Highborne Lichling L46-47 normal @ Azshara 16.5,69.6

## 5536 A Land Filled with Hatred  [ql 47 req 45] xp=4200 
- start: Loh'atu(npc 11548) @ Azshara 11.4,78.2
- end: Loh'atu @ Azshara 11.4,78.2
- obj: Kill 6 Haldarr Satyr, 2 Haldarr Tricksters, 2 Haldarr Felsworn and then return to Loh'atu on the border of Ashenvale.
  - kill: Haldarr Satyr L45-46 normal @ Azshara 20.3,61.8
  - kill: Haldarr Trickster L45-47 normal @ Azshara 20.1,61.9
  - kill: Haldarr Felsworn L46-47 normal @ Azshara 19.8,61.7

## 91488 Home on the Range  [ql 48 req 45] xp=4400 
- start: Kurll(npc 3621) @ Azshara 21.8,52.1
- end: Kurll @ Azshara 21.8,52.1
- obj: Bring 5 Mosshoof Hides to Kurll at Valormok in Azshara.
  - drop:Mosshoof Hide: Mosshoof Runner L45-47 normal @ Azshara 20.4,59.1
  - drop:Mosshoof Hide: Mosshoof Stag L51-51 normal @ Azshara 25.6,79.9
  - drop:Mosshoof Hide: Mosshoof Courser L52-53 normal @ Azshara 54.4,52.8
- chain: exclusiveTo=[89001]

## 91608 Gettin' Buzzed  [ql 48 req 45] xp=4400 
- start: Kurll(npc 3621) @ Azshara 21.8,52.1
- end: Kurll @ Azshara 21.8,52.1
- obj: Gather 5 Wild Honey from Wasp Nests using Kurll's Pellet Gun.
  - drop:Wild Honey: Honey Wasp L47-49 normal @ Azshara 19.2,54.5
- chain: preQuestSingle=[89001, 91488] exclusiveTo=[89013]

## 91610 Winter Frontier Fishery  [ql 48 req 45] xp=4400 
- start: Kurll(npc 3621) @ Azshara 21.8,52.1
- end: Kurll @ Azshara 21.8,52.1
- obj: Fish up 10 Winter Squid for Kurll at Valormok.
- chain: preQuestSingle=[89001, 91488] exclusiveTo=[89228]

## 91568 Long Walks on the Beach  [ql 51 req 45] xp=4900 
- start: Izvi Gildfizz(npc 247473) @ Azshara 22.5,51.9
- end: Izvi Gildfizz @ Azshara 22.5,51.9
- obj: Dig up 10 Highborne Treasure Fragments with the Treasure Trowel 3000 for Izvi Glidfizz in Valormok.
  - drop:Highborne Treasure Fragment: Makrinni Burrower L50-51 normal @ Azshara 46.9,52.9
  - loot:Highborne Treasure Fragment: object Loose Sand @ Azshara 46.8,53.6

## 91734 Remote Contact  [ql 52 req 44] xp=510 
- start: Andron Gant(npc 6522) @ Undercity 54.8,76.3
- end: Jediga @ Azshara 22.6,51.4
- obj: Speak to Jediga in Azshara.
- chain: exclusiveTo=[91735, 91737]

## 91735 Remote Contact  [ql 52 req 44] xp=510 
- start: Jes'rimon(npc 8659) @ Orgrimmar 55.5,34.1
- end: Jediga @ Azshara 22.6,51.4
- obj: Speak to Jediga in Azshara.
- chain: exclusiveTo=[91734, 91737]

## 91737 Remote Contact  [ql 52 req 44] xp=510 
- start: Magatha Grimtotem(npc 4046) @ Thunder Bluff 69.8,30.9
- end: Jediga @ Azshara 22.6,51.4
- obj: Speak to Jediga in Azshara.
- chain: exclusiveTo=[91734, 91735]

## 3517 Stealing Knowledge  [ql 52 req 45] xp=5100 
- start: Jediga(npc 8587) @ Azshara 22.6,51.4
- end: Jediga @ Azshara 22.6,51.4
- obj: Find the Tablet of Beth'Amara, the Tablet of Jin'yael, the Tablet of Markri, and the Tablet of Sael'hai before returning to Jediga in Azshara.
  - loot:Tablet of Beth'Amara: object Tablet of Beth'Amara @ Azshara 37.0,56.0
  - loot:Tablet of Jin'yael: object Tablet of Jin'yael @ Azshara 38.4,58.1
  - loot:Tablet of Markri: object Tablet of Markri @ Azshara 37.6,53.7
  - loot:Tablet of Sael'hai: object Tablet of Sael'hai @ Azshara 37.6,55.4

## 3518 Delivery to Magatha  [ql 52 req 45] xp=2550 
- start: Jediga(npc 8587) @ Azshara 22.6,51.4
- end: Magatha Grimtotem @ Thunder Bluff 69.8,30.9
- obj: Bring the Tablet of Beth'Amara to Magatha in Thunder Bluff.
- chain: preQuestSingle=[3517] nextQuestInChain=3562

## 3541 Delivery to Jes'rimon  [ql 52 req 45] xp=2550 
- start: Jediga(npc 8587) @ Azshara 22.6,51.4
- end: Jes'rimon @ Orgrimmar 55.5,34.1
- obj: Bring the Tablet of Jin'yael to Jes'rimon in Orgrimmar.
- chain: preQuestSingle=[3517] nextQuestInChain=3563

## 3542 Delivery to Andron Gant  [ql 52 req 45] xp=2550 
- start: Jediga(npc 8587) @ Azshara 22.6,51.4
- end: Andron Gant @ Undercity 54.8,76.3
- obj: Bring the Tablet of Markri to Andron Gant in Undercity.
- chain: preQuestSingle=[3517] nextQuestInChain=3564

## 3561 Delivery to Archmage Xylem  [ql 52 req 45] xp=2550 
- start: Jediga(npc 8587) @ Azshara 22.6,51.4
- end: Archmage Xylem @ Azshara 29.2,40.2
- obj: Bring the Tablet of Sael'hai to Archmage Xylem in Azshara.
- chain: preQuestSingle=[3517] nextQuestInChain=3565

## 3562 Magatha's Payment to Jediga  [ql 52 req 45] xp=6350 
- start: Magatha Grimtotem(npc 4046) @ Thunder Bluff 69.8,30.9
- end: Jediga @ Azshara 22.6,51.4
- obj: Deliver Magatha's Note to Jediga in Azshara.
- chain: preQuestSingle=[3518]

## 3563 Jes'rimon's Payment to Jediga  [ql 52 req 45] xp=6350 
- start: Jes'rimon(npc 8659) @ Orgrimmar 55.5,34.1
- end: Jediga @ Azshara 22.6,51.4
- obj: Deliver Jes'rimon's Note to Jediga in Azshara.
- chain: preQuestSingle=[3541]

## 3564 Andron's Payment to Jediga  [ql 52 req 45] xp=6350 
- start: Andron Gant(npc 6522) @ Undercity 54.8,76.3
- end: Jediga @ Azshara 22.6,51.4
- obj: Deliver Andron's Note to Jediga in Azshara.
- chain: preQuestSingle=[3542]

## 3565 Xylem's Payment to Jediga  [ql 52 req 45] xp=3800 
- start: Archmage Xylem(npc 8379) @ Azshara 29.2,40.2
- end: Jediga @ Azshara 22.6,51.4
- obj: Deliver Xylem's Note to Jediga in Azshara.
- chain: preQuestSingle=[3561]

## 8153 Courser Antlers  [ql 52 req 50] xp=5100 CLASS:4
- start: Ogtinc(npc 8405) @ Azshara 42.4,42.6
- end: Ogtinc @ Azshara 42.4,42.6
- obj: Bring a pair of Perfect Courser Antlers to Ogtinc in Azshara. Ogtinc resides atop the cliffs northeast of the Ruins of Eldarath.
  - drop:Perfect Courser Antler: Mosshoof Courser L52-53 normal @ Azshara 54.4,52.8
- chain: preQuestSingle=[8151] nextQuestInChain=8231

## 8231 Wavethrashing  [ql 52 req 50] xp=5100 CLASS:4
- start: Ogtinc(npc 8405) @ Azshara 42.4,42.6
- end: Ogtinc @ Azshara 42.4,42.6
- obj: Bring 6 Wavethrasher Scales to Ogtinc in Azshara. Ogtinc resides atop the cliffs northeast the Ruins of Eldarath.
  - drop:Wavethrasher Scales: Young Wavethrasher L51-51 normal @ Azshara 83.0,12.5
  - drop:Wavethrasher Scales: Wavethrasher L52-53 normal @ Azshara 83.4,32.6
  - drop:Wavethrasher Scales: Great Wavethrasher L53-54 normal @ Azshara 67.5,87.5
- chain: preQuestSingle=[8153] nextQuestInChain=8232

## 8232 The Green Drake  [ql 52 req 50] xp=6350 CLASS:4 ELITE
- start: Ogtinc(npc 8405) @ Azshara 42.4,42.6
- end: Ogtinc @ Azshara 42.4,42.6
- obj: Bring the Tooth of Morphaz to Ogtinc in Azshara. Ogtinc resides atop the cliffs northeast the Ruins of Eldarath.
  - drop:Tooth of Morphaz: Morphaz L52-52 elite @ ?
- chain: preQuestSingle=[8231]

## 8235 Encoded Fragments  [ql 52 req 50] xp=5100 CLASS:8
- start: Archmage Xylem(npc 8379) @ Azshara 29.2,40.2
- end: Archmage Xylem @ Azshara 29.2,40.2
- obj: Bring 10 Encoded Fragments to Archmage Xylem in Azshara.
  - drop:Encoded Fragment: Forest Ooze L52-53 normal @ Azshara 63.2,38.5
- chain: preQuestSingle=[8234] nextQuestInChain=8236

## 8236 The Azure Key  [ql 52 req 50] xp=6350 CLASS:8 ELITE
- start: Archmage Xylem(npc 8379) @ Azshara 29.2,40.2
- end: Lord Jorach Ravenholdt @ Alterac Mountains 86.0,78.9
- obj: Return the Azure Key to Lord Jorach Ravenholdt.
  - drop:Azure Key: Morphaz L52-52 elite @ ?
- chain: preQuestSingle=[8235]

## 8251 Magic Dust  [ql 52 req 50] xp=5100 CLASS:128
- start: Archmage Xylem(npc 8379) @ Azshara 29.2,40.2
- end: Archmage Xylem @ Azshara 29.2,40.2
- obj: Bring 10 Glittering Dust to Archmage Xylem.
  - drop:Glittering Dust: Blood Elf Surveyor L51-52 normal @ Azshara 57.2,28.7
  - drop:Glittering Dust: Blood Elf Reclaimer L52-53 normal @ Azshara 57.1,28.4
  - drop:Glittering Dust: Blood Elf Defender L51-51 normal @ ?
  - drop:Glittering Dust: Blood Elf Arcanist L52-53 normal @ Azshara 68.3,28.8
  - drop:Glittering Dust: Evin Schmidtt L20-20 normal @ Tirisfal Glades 21.9,44.8
  - drop:Glittering Dust: Lumina Windsinger L20-20 normal @ Silverpine Forest 43.4,41.0
- chain: nextQuestInChain=8252

## 8252 The Siren's Coral  [ql 52 req 50] xp=5100 CLASS:128
- start: Archmage Xylem(npc 8379) @ Azshara 29.2,40.2
- end: Archmage Xylem @ Azshara 29.2,40.2
- obj: Collect 6 Enchanted Coral and return them to Archmage Xylem.
  - drop:Enchanted Coral: Spitelash Siren L50-52 normal @ Azshara 43.3,54.2
- chain: preQuestSingle=[8251] nextQuestInChain=8253

## 8253 Destroy Morphaz  [ql 52 req 50] xp=6350 CLASS:128 ELITE
- start: Archmage Xylem(npc 8379) @ Azshara 29.2,40.2
- end: Archmage Xylem @ Azshara 29.2,40.2
- obj: Retrieve the Arcane Shard from Morphaz and return to Archmage Xylem.
  - drop:Arcane Shard: Morphaz L52-52 elite @ ?
- chain: preQuestSingle=[8252]

## 8255 Of Coursers We Know  [ql 52 req 50] xp=5100 CLASS:16
- start: Ogtinc(npc 8405) @ Azshara 42.4,42.6
- end: Ogtinc @ Azshara 42.4,42.6
- obj: Acquire 4 Healthy Courser Glands and bring them to Ogtinc in Azshara. Ogtinc resides atop the cliffs northeast the Ruins of Eldarath.
  - drop:Healthy Courser Gland: Mosshoof Courser L52-53 normal @ Azshara 54.4,52.8
- chain: preQuestSingle=[8254] nextQuestInChain=8256

## 8256 The Ichor of Undeath  [ql 52 req 50] xp=5100 CLASS:16 ELITE
- start: Ogtinc(npc 8405) @ Azshara 42.4,42.6
- end: Ogtinc @ Azshara 42.4,42.6
- obj: Acquire an Ichor of Undeath for Ogtinc in Azshara. Ogtinc resides atop the cliffs northeast the Ruins of Eldarath.
  - drop:Ichor of Undeath: Zanzil Zombie L43-44 normal @ Stranglethorn Vale 37.7,55.5
  - drop:Ichor of Undeath: Zanzil Hunter L43-44 normal @ Stranglethorn Vale 36.9,55.5
  - drop:Ichor of Undeath: Skeletal Flayer L50-51 normal @ Western Plaguelands 43.7,67.3
  - drop:Ichor of Undeath: Skeletal Sorcerer L51-52 normal @ Western Plaguelands 44.5,65.9
  - drop:Ichor of Undeath: Skeletal Terror L52-54 normal @ Western Plaguelands 46.8,50.7
  - drop:Ichor of Undeath: Skeletal Executioner L53-55 normal @ Western Plaguelands 44.5,68.6
  - drop:Ichor of Undeath: Skeletal Warlord L56-57 elite @ Western Plaguelands 44.0,68.4
  - drop:Ichor of Undeath: Skeletal Acolyte L55-56 normal @ Western Plaguelands 44.5,67.9
- chain: preQuestSingle=[8255] nextQuestInChain=8257

## 8257 Blood of Morphaz  [ql 52 req 50] xp=6350 CLASS:16 ELITE
- start: Ogtinc(npc 8405) @ Azshara 42.4,42.6
- end: Greta Mosshoof @ Felwood 51.2,82.1
- obj: Kill Morphaz in the sunken temple of Atal'Hakkar, and return his blood to Greta Mosshoof in Felwood. The entrance to the sunken temple can be found in the Swamp of Sorrows.
  - drop:Blood of Morphaz: Morphaz L52-52 elite @ ?
- chain: preQuestSingle=[8256]

## 3505 Betrayed  [ql 53 req 44] xp=3950 
- start: Ag'tor Bloodfist(npc 8576) @ Azshara 22.3,51.5
- end: Kaldorei Tome of Summoning @ Azshara 59.5,31.3
- obj: Kill 10 Blood Elf Reclaimers, and 10 Blood Elf Surveyors before seeking out Magus Rimtori's camp. Once you've found it, look for something that might be important to her that can be used to draw her i
  - kill: Blood Elf Reclaimer L52-53 normal @ Azshara 57.1,28.4
  - kill: Blood Elf Surveyor L51-52 normal @ Azshara 57.2,28.7
- chain: preQuestSingle=[3504] nextQuestInChain=91497

## 91497 Seals of the Sin'dorei  [ql 53 req 44] xp=5250 
- start: Sin'dorei Tome of Summoning(npc 247449) @ Azshara 59.5,31.3
- end: Sin'dorei Tome of Summoning @ Azshara 59.5,31.3
- obj: Bring the Seal of the Warden, Seal of the Warrior, and Seal of the Ranger to the Sin'dorei Tome of Summoning.
  - drop:Seal of the Warden: Lieutenant Suncrest L53-53 normal @ Azshara 66.8,27.8
  - drop:Seal of the Warrior: Magister Hawkhelm L53-53 normal @ Azshara 56.7,28.2
  - drop:Seal of the Ranger: Ranger Lydrea L53-53 normal @ Azshara 70.1,29.8
  - drop:Seal of the Ranger: ? LNone-None  @ ?
- chain: preQuestSingle=[3505] nextQuestInChain=91500

## 91569 Blue Gold  [ql 53 req 45] xp=3950 
- start: Izvi Gildfizz(npc 247473) @ Azshara 22.5,51.9
- end: Izvi Gildfizz @ Azshara 22.5,51.9
- obj: Bring a Mana-Siphoning Wand to Izvi Gildfizz at Valormok.
  - drop:Mana-Siphoning Wand: Blood Elf Arcanist L52-53 normal @ Azshara 68.3,28.8
  - drop:Mana-Siphoning Wand: Evin Schmidtt L20-20 normal @ Tirisfal Glades 21.9,44.8
  - drop:Mana-Siphoning Wand: Lumina Windsinger L20-20 normal @ Silverpine Forest 43.4,41.0
- chain: nextQuestInChain=91685

## 3601 Kim'jael Indeed!  [ql 53 req 47] xp=6550 
- start: Kim'jael(npc 8420) @ Azshara 53.5,21.8
- end: Kim'jael @ Azshara 53.5,21.8
- obj: Search the Thalassian Base Camp for Kim'jael's Compass, Scope, Stuffed Chicken and Wizzlegoober, then return them to him in Azshara.
  - loot:Kim'Jael's Compass: object Kim'jael's Equipment @ Azshara 57.8,27.9
  - loot:Kim'Jael's Scope: object Kim'jael's Equipment @ Azshara 57.8,27.9
  - loot:Kim'Jael's Stuffed Chicken: object Kim'jael's Equipment @ Azshara 57.8,27.9
  - loot:Kim'Jael's Wizzlegoober: object Kim'jael's Equipment @ Azshara 57.8,27.9
- chain: nextQuestInChain=5534

## 5534 Kim'jael's "Missing" Equipment  [ql 53 req 47] xp=6550 
- start: Kim'jael(npc 8420) @ Azshara 53.5,21.8
- end: Kim'jael @ Azshara 53.5,21.8
- obj: Find Some Rune that the naga have in their possession in the Ruins of Eldarath and return it to Kim'jael in Azshara.
  - drop:Some Rune: Spitelash Siren L50-52 normal @ Azshara 43.3,54.2
  - drop:Some Rune: Spitelash Myrmidon L50-51 normal @ Azshara 46.5,53.6
  - drop:Some Rune: Spitelash Battlemaster L53-54 normal @ Azshara 68.4,86.6
  - drop:Some Rune: Spitelash Enchantress L54-55 normal @ Azshara 69.4,84.5
- chain: preQuestSingle=[3601]

## 86746 The Legashi Threat  [ql 53 req 47] xp=5250 
- start: Ekkal(npc 235903) @ Azshara 42.0,38.9
- end: Ekkal @ Azshara 42.0,38.9
- obj: Kill 5 Legashi Satyr, 5 Legashi Rogues, and 5 Legashi Hellcallers for Ekkal at the Ruins of Eldarth.
  - kill: Legashi Satyr L51-52 normal @ Azshara 61.4,20.9
  - kill: Legashi Rogue L51-53 normal @ Azshara 61.1,20.5
  - kill: Legashi Hellcaller L52-53 normal @ Azshara 61.0,20.1
- chain: nextQuestInChain=86747

## 86752 Report to Rageroar  [ql 53 req 47] xp=530 
- start: Ekkal(npc 235903) @ Azshara 42.0,38.9
- end: Gatekeeper Rageroar @ Azshara 42.3,20.1
- obj: Speak with Gatekeeper Rageroar at Ursolan.

## 86777 Master Feardred  [ql 53 req 47] xp=5250 
- start: Korsa(npc 236770) @ Azshara 63.0,21.4
- end: Korsa @ Azshara 63.0,21.4
- obj: Kill Master Feardred, and bring his amulet to Korsa.
  - drop:Feardred's Amulet: Master Feardred L53-53 normal @ Azshara 61.5,25.0

## 86791 Missing Blackmaw Scouts  [ql 53 req 47] xp=530 
- start: Gatekeeper Rageroar(npc 236573) @ Azshara 42.3,20.1
- end: Korsa @ Azshara 63.0,21.4
- obj: Find the Blackmaw scouting party near the Legashi camps east of Ursolan.

## 86797 Return to Rageroar  [ql 53 req 47] xp=530 
- start: Korsa(npc 236770) @ Azshara 63.0,21.4
- end: Gatekeeper Rageroar @ Azshara 42.3,20.1
- obj: Return to Gatekeeper Rageroar at Ursolan.

## 86799 Encroaching Corruption  [ql 53 req 47] xp=530 
- start: Furze(npc 235909) @ Azshara 45.3,22.3
- end: Elder Bramblesnap @ Azshara 41.7,19.5
- obj: Speak to Elder Bramblesnap about Furze's illness.

## 86804 An Unlikely Source  [ql 53 req 47] xp=3950 
- start: Elder Bramblesnap(npc 235906) @ Azshara 41.7,19.5
- end: Legashi Cauldron @ Azshara 57.7,21.0
- obj: Find a way to get Legashi Firewater in the Legashi Encampment.

## 86812 Transmuted Tincture  [ql 53 req 47] xp=3950 
- start: Elder Bramblesnap(npc 235906) @ Azshara 41.7,19.5
- end: Elder Bramblesnap @ Azshara 41.7,19.5
- obj: Use the Satyrweed Tincture on 3 Mosshoof Coursers or Thunderhead Skystormers after weakening them.

## 86813 Potential Panacea  [ql 53 req 47] xp=2650 
- start: Elder Bramblesnap(npc 235906) @ Azshara 41.7,19.5
- end: Elder Bramblesnap @ Azshara 41.7,19.5
- obj: Administer Bramblesnap's Panacea to Furze.

## 86925 Toil and Trouble  [ql 53 req 47] xp=5250 
- start: Legashi Cauldron(object 506307) @ Azshara 57.7,21.0
- end: Legashi Cauldron @ Azshara 57.7,21.0
- obj: Find a Legashi Firewater Recipe from satyr in the Legashi Encampment.
  - drop:Legashi Firewater Recipe: Legashi Satyr L51-52 normal @ Azshara 61.4,20.9
  - drop:Legashi Firewater Recipe: Legashi Rogue L51-53 normal @ Azshara 61.1,20.5
  - drop:Legashi Firewater Recipe: Legashi Hellcaller L52-53 normal @ Azshara 61.0,20.1
  - drop:Legashi Firewater Recipe: Legashi Soulstealer L53-54 normal @ Azshara 65.5,18.3
  - drop:Legashi Firewater Recipe: Legashi Hellraiser L53-54 normal @ Azshara 65.6,18.3
  - drop:Legashi Firewater Recipe: Legashi Blackguard L53-54 normal @ Azshara 65.9,17.7
  - drop:Legashi Firewater Recipe: ? LNone-None  @ ?

## 86926 Felfire Burn, Cauldron Bubble  [ql 53 req 47] xp=5250 
- start: Legashi Cauldron(object 506307) @ Azshara 57.7,21.0
- end: Legashi Cauldron @ Azshara 57.7,21.0
- obj: Bring 5 Satyrweed and a Fel Mote to the Legashi Cauldron in the Legashi Encampment.
  - loot:Satyrweed: object Satyrweed Bramble @ Azshara 59.5,22.9
  - loot:Fel Mote: object Fel Mote @ Azshara 61.5,25.1

## 86927 Running Firewater  [ql 53 req 47] xp=5250 
- start: Legashi Cauldron(object 506307) @ Azshara 57.7,21.0
- end: Elder Bramblesnap @ Azshara 41.7,19.5
- obj: Bring the Legashi Firewater to Elder Bramblesnap at Ursolan.

## 91607 Pay Dirt!  [ql 53 req 50] xp=6550 ELITE
- start: 
- end: Izvi Gildfizz @ Azshara 22.5,51.9
- obj: Find someone to appraise the Humongous Crystal.
  - drop:Humongous Crystal: Cliff Breaker L54-55 elite @ Azshara 62.0,58.1
  - drop:Humongous Crystal: Cliff Thunderer L53-54 elite @ Azshara 60.3,57.5
  - drop:Humongous Crystal: Cliff Walker L52-53 elite @ Azshara 60.1,52.8

## 91685 Ley of the Land  [ql 54 req 45] xp=6800 ELITE
- start: Izvi Gildfizz(npc 247473) @ Azshara 22.5,51.9
- end: Izvi Gildfizz @ Azshara 22.5,51.9
- obj: Use the Mana-Siphoning Wand on the Leyline Rift in Lake Mennar and bring the Tear of Mennar to Izvi Gildfizz.
  - drop:Tear of Mennar: Celegosa L54-54 elite @ Azshara 40.3,80.1
- chain: preQuestSingle=[91569]

## 86792 Thinning Their Forces  [ql 54 req 47] xp=5450 
- start: Korsa(npc 236770) @ Azshara 63.0,21.4
- end: Korsa @ Azshara 63.0,21.4
- obj: Kill 6 Legashi Hellraisers, 4 Legashi Soulstealers, and 2 Legashi Blackguards for Korsa outside Legashi Stronghold.
  - kill: Legashi Hellraiser L53-54 normal @ Azshara 65.6,18.3
  - kill: Legashi Soulstealer L53-54 normal @ Azshara 65.5,18.3
  - kill: Legashi Blackguard L53-54 normal @ Azshara 65.9,17.7

## 86796 Later, Satyr  [ql 54 req 47] xp=5450 
- start: Graal(npc 237007) @ Azshara 66.6,14.6
- end: Korsa @ Azshara 63.0,21.4
- obj: Help Graal break out of Legashi Stronghold, then inform Korsa outside Legashi Stronghold.

## 91500 An Explosive Gambit  [ql 55 req 44] xp=4200 
- start: Sin'dorei Tome of Summoning(npc 247449) @ Azshara 59.5,31.3
- end: Ag'tor Bloodfist @ Azshara 22.3,51.5
- obj: Break the Seals of the Sin'dorei, then bring Magus Rimtori's head to Ag'tor Bloodfist in Valormok.
  - drop:Head of Magus Rimtori: Magus Rimtori L55-55 normal @ Azshara 59.5,31.4
- chain: preQuestSingle=[91497] nextQuestInChain=91531

## 91531 Revenge Exacted  [ql 55 req 44] xp=5650 
- start: Ag'tor Bloodfist(npc 8576) @ Azshara 22.3,51.5
- end: Belgrom Rockmaul @ Orgrimmar 75.2,34.2
- obj: Bring the Head of Magus Rimtori to Belgrom Rockmaul in Orgrimmar.
- chain: preQuestSingle=[91500]

## 91538 Sin'dorei Tome of Summoning  [ql 55 req 44] xp=560 
- start: Sin'dorei Tome of Summoning(npc 247449) @ Azshara 59.5,31.3
- end: Jediga @ Azshara 22.6,51.4
- obj: Bring the Sin'dorei Tome of Summoning back to Jediga in Valormok.
- chain: preQuestSingle=[91497] nextQuestInChain=91547

## 91547 Sin'dorei Tome of Summoning  [ql 55 req 44] xp=560 
- start: Jediga(npc 8587) @ Azshara 22.6,51.4
- end: Zevrost @ Orgrimmar 48.5,45.4
- obj: Bring the Sin'dorei Tome of Summoning to Zevrost in Orgrimmar.
- chain: preQuestSingle=[91538] nextQuestInChain=91548

## 3421 Return Trip  [ql 55 req 45] xp=None REPEAT
- start: Nyrill(npc 8399) @ Azshara 26.5,46.3
- end: Nyrill @ Azshara 26.5,46.3

## 3503 Meeting with the Master  [ql 55 req 45] xp=None REPEAT
- start: Sanath Lim-yo(npc 8395) @ Azshara 28.1,50.1
- end: Sanath Lim-yo @ Azshara 28.1,50.1

## 92346 Beneath Nordrassil  [ql 55 req 45] xp=560 
- start: Jediga(npc 8587) @ Azshara 22.6,51.4
- end: Nara Wildmane @ Thunder Bluff 75.7,31.6
- obj: Speak to Nara Wildmane at Elder Rise in Thunder Bluff.
- chain: nextQuestInChain=92343 exclusiveTo=[92345]

## 86798 Timbermaw Reinforcements  [ql 55 req 47] xp=560 
- start: Gatekeeper Rageroar(npc 236573) @ Azshara 42.3,20.1
- end: Gorn One Eye @ Felwood 65.2,2.7
- obj: Speak to Gorn One Eye in Timbermaw Hold and ask him to provide reinforcements.

## 86814 Blackmaw Counter-Offensive  [ql 55 req 47] xp=7050 ELITE
- start: Gorn One Eye(npc 11555) @ Felwood 65.2,2.7
- end: Gatekeeper Rageroar @ Azshara 42.3,20.1
- obj: Plant the Timbermaw War Banner at the Legashi Stronghold in Azshara. Kill Prince Halanox, report your victory to Gatekeeper Rageroar at Ursolan.
  - kill: Prince Halanox L55-55 elite @ Azshara 67.0,18.9

## 92066 The Twin Bears  [ql 55 req 47] xp=None DUNGEON
- start: Lorekeeper Nok(npc 249853) @ Azshara 41.3,20.1
- end: Lorekeeper Nok @ Azshara 41.3,20.1
- obj: Find the Totem of Ursoc and the Totem of Ursol inside Blackmaw Hold. Then, return them to Lorekeeper Nok at Ursolan.
  - loot:Totem of Ursoc: object 570890 @ ?
  - loot:Totem of Ursol: object 570888 @ ?

## 91877 Demon Hunter's Hunter  [ql 55 req 55] xp=560 
- start: Loramus Thalipedes(npc 7783) @ Azshara 60.8,66.3
- end: Maerion Thaelemaches @ Mount Hyjal 63.4,26.1
- obj: Find Maerion Thaelemaches somewhere on Mount Hyjal.

## 3506 Betrayed  [ql 56 req 44] xp=4350 
- start: Kaldorei Tome of Summoning(object 151286) @ Azshara 59.5,31.3
- end: Ag'tor Bloodfist @ Azshara 22.3,51.5
- obj: Destroy the arcane focusing crystal tied to Magus Rimtori and then slay her. Afterwards, take the Head of Magus Rimtori to Ag'tor Bloodfist in Azshara.
  - drop:Head of Magus Rimtori: Magus Rimtori L55-55 normal @ Azshara 59.5,31.4
- chain: preQuestSingle=[3505] nextQuestInChain=3507

## 3507 Betrayed  [ql 56 req 44] xp=7300 
- start: Ag'tor Bloodfist(npc 8576) @ Azshara 22.3,51.5
- end: Belgrom Rockmaul @ Orgrimmar 75.2,34.2
- obj: Speak to Belgrom Rockmaul in Orgrimmar.
- chain: preQuestSingle=[3506]

## 91611 Deadliest Catch  [ql 56 req 50] xp=5800 ELITE
- start: Kurll(npc 3621) @ Azshara 21.8,52.1
- end: Kurll @ Azshara 21.8,52.1
- obj: Bring a Mammoth Shark Steak to Kurll at Valormok.
  - drop:Mammoth Shark Steak: Mammoth Shark L54-54 elite @ Azshara 72.9,58.8
  - drop:Mammoth Shark Steak: Ravenous Shark L63-63 elite @ Hillsbrad Foothills 11.2,79.0

## 6804 Poisoned Water  [ql 56 req 55] xp=4350 
- start: Duke Hydraxis(npc 13278) @ Azshara 79.3,73.7
- end: Duke Hydraxis @ Azshara 79.3,73.7
- obj: Use the Aspect of Neptulon on poisoned elementals of Eastern Plaguelands. Bring 12 Discordant Bracers and the Aspect of Neptulon to Duke Hydraxis in Azshara.
  - drop:Discordant Bracers: Blighted Surge L54-55 normal @ Eastern Plaguelands 54.0,68.7
  - drop:Discordant Bracers: Plague Ravager L55-56 normal @ Eastern Plaguelands 54.3,68.5
  - drop:Discordant Bracers: Blighted Horror L56-57 normal @ Eastern Plaguelands 51.1,36.2
  - drop:Discordant Bracers: Plague Monstrosity L57-58 normal @ Eastern Plaguelands 48.1,38.0
  - drop:Discordant Bracers: Discordant Surge L54-57 normal @ Eastern Plaguelands 53.4,33.8

## 3141 Loramus  [ql 57 req 45] xp=600 
- start: Loramus Thalipedes(npc 7783) @ Azshara 60.8,66.3
- end: Loramus Thalipedes @ Azshara 60.8,66.3
- obj: Listen to Loramus Thalipedes tell his story.
  - kill: Loramus Thalipedes L60-60 normal @ Azshara 60.8,66.3
- chain: preQuestSingle=[2744] nextQuestInChain=3508

## 3382 A Crew Under Fire  [ql 57 req 48] xp=6000 REPEAT
- start: Captain Vanessa Beltis(npc 8380) @ Azshara 53.1,87.8
- end: Captain Vanessa Beltis @ Azshara 53.1,87.8
- obj: Defend Captain Vanessa Beltis, her crew and the Horizon Scout's passengers against the naga attack. Captain Vanessa Beltis must survive.

## 6805 Stormers and Rumblers  [ql 57 req 55] xp=6000 
- start: Duke Hydraxis(npc 13278) @ Azshara 79.3,73.7
- end: Duke Hydraxis @ Azshara 79.3,73.7
- obj: Kill 15 Dust Stormers and 15 Desert Rumblers and then return to Duke Hydraxis in Azshara.
  - kill: Dust Stormer L55-57 normal @ Silithus 24.4,22.0
  - kill: Desert Rumbler L56-58 normal @ Silithus 23.3,13.7

## 3508 Breaking the Ward  [ql 58 req 45] xp=3100 
- start: Loramus Thalipedes(npc 7783) @ Azshara 60.8,66.3
- end: Loramus Thalipedes @ Azshara 60.8,66.3
- obj: Wait for Loramus to complete the enlightenment spell.
- chain: preQuestSingle=[3141] nextQuestInChain=3509

## 3509 The Name of the Beast  [ql 58 req 45] xp=6200 
- start: Loramus Thalipedes(npc 7783) @ Azshara 60.8,66.3
- end: Lord Arkkoroc @ Azshara 77.1,42.8
- obj: Speak with Lord Arkkoroc in Azshara. Begin your search at the waters edge to find the Temple of Arkkoran.
- chain: preQuestSingle=[3508] nextQuestInChain=3510

## 3510 The Name of the Beast  [ql 58 req 45] xp=6200 ELITE
- start: Lord Arkkoroc(npc 6134) @ Azshara 77.1,42.8
- end: Lord Arkkoroc @ Azshara 77.1,42.8
- obj: Slay Hetaera and bring back Hetaera's Bloodied Head, Hetaera's Beaten Head, and Hetaera's Bruised Head to Lord Arkkoroc.
  - drop:Hetaera's Beaten Head: Hetaera L55-55 elite @ Azshara 56.7,44.8
  - drop:Hetaera's Bloodied Head: Hetaera L55-55 elite @ Azshara 56.7,44.8
  - drop:Hetaera's Bruised Head: Hetaera L55-55 elite @ Azshara 56.7,44.8
- chain: preQuestSingle=[3509] nextQuestInChain=3511

## 3511 The Name of the Beast  [ql 58 req 45] xp=3100 
- start: Lord Arkkoroc(npc 6134) @ Azshara 77.1,42.8
- end: Loramus Thalipedes @ Azshara 60.8,66.3
- obj: Take the temper back to Loramus Thalipedes.
- obj: 
- chain: preQuestSingle=[3510] nextQuestInChain=3602

## 3602 Azsharite  [ql 58 req 45] xp=7750 
- start: Loramus Thalipedes(npc 7783) @ Azshara 60.8,66.3
- end: Loramus Thalipedes @ Azshara 60.8,66.3
- obj: Recover twenty Crystallized Azsharite from southern Azshara. You may use the Felhound to assist you in 'sniffing' out the location of cleverly hidden deposits.
- obj: 
  - loot:Crystallized Azsharite: object Azsharite Formation @ Azshara 53.9,78.5
  - loot:Crystallized Azsharite: object Azsharite Formation @ Azshara 56.2,86.3
  - loot:Crystallized Azsharite: object Azsharite Formation @ Azshara 54.5,83.8
  - loot:Crystallized Azsharite: object Azsharite Formation @ Azshara 53.0,79.6
- chain: preQuestSingle=[3511] nextQuestInChain=3621

## 3621 The Formation of Felbane  [ql 58 req 45] xp=4650 
- start: Loramus Thalipedes(npc 7783) @ Azshara 60.8,66.3
- end: Galvan the Ancient @ Stranglethorn Vale 50.6,20.5
- obj: Take the Shipment to Galvan the Ancient in Stranglethorn Vale.
- chain: preQuestSingle=[3602] nextQuestInChain=3625

## 92069 Claws That Rend, Tusks that Gore  [ql 58 req 45] xp=None DUNGEON ELITE
- start: Ogtinc(npc 8405) @ Azshara 42.4,42.6
- end: Ogtinc @ Azshara 42.4,42.6
- obj: Bring the Claws of the Great Bear and the Tusks of the Unbroken to Ogtinc, in Azshara.
  - drop:Claws of the Great Bear: Withermaw LNone-None elite @ ?
  - drop:Tusks of the Unbroken: Bonesnout the Unbroken LNone-None elite @ ?

## 8720 Skygleam the Elder  [ql 60 req 1] xp=None 
- start: Elder Skygleam(npc 15600) @ Azshara 72.5,85.2
- end: Elder Skygleam @ Azshara 72.5,85.2

## 94316 Craftsman's Writ: Potion of Demonslaying  [ql 60 req 1] xp=None REPEAT ELITE
- start: Archmage Xylem(npc 8379) @ Azshara 29.2,40.2; Craftsman's Writ: Potion of Demonslaying(item 264116) @ ?
- end: Archmage Xylem @ Azshara 29.2,40.2
- obj: Acquire the items requested by the customer and deliver them to the location marked on your map. This writ must be in your possession to complete the transaction.
  - drop:Elixir of Demonslaying: Vilebranch Soul Eater L49-50 elite @ The Hinterlands 62.1,74.1
  - drop:Elixir of Demonslaying: Scorpok Stinger L50-51 normal @ Blasted Lands 48.7,24.5
  - drop:Elixir of Demonslaying: Frenzied Plaguehound L57-58 normal @ Eastern Plaguelands 45.8,28.5
  - drop:Elixir of Demonslaying: Twilight's Hammer Torturer L50-51 elite @ ?
  - drop:Elixir of Demonslaying: Smolderthorn Shadow Priest L55-56 elite @ ?
  - drop:Elixir of Demonslaying: Scholomance Adept L58-59 elite @ ?
  - drop:Elixir of Demonslaying: Sand Skitterer L55-56 normal @ Silithus 55.5,28.1

## 92065 Blackmaw Reclamation  [ql 60 req 47] xp=None DUNGEON ELITE
- start: Gatekeeper Rageroar(npc 236573) @ Azshara 42.3,20.1
- end: Gatekeeper Rageroar @ Azshara 42.3,20.1
- obj: Bring Varrox Bleakhoof's Head to Gatekeeper Rageroar at Ursolan.
  - drop:Head of Varrox Bleakhoof: Varrox Bleakhoof LNone-None elite @ ?

## 96246 Blackmaw Pouches  [ql 60 req 55] xp=None DUNGEON ELITE
- start: Ekkal(npc 235903) @ Azshara 42.0,38.9
- end: Ekkal @ Azshara 42.0,38.9
  - drop:Blackmaw Pouch: Withermaw LNone-None elite @ ?
  - drop:Blackmaw Pouch: Bonesnout the Unbroken LNone-None elite @ ?
  - drop:Blackmaw Pouch: Impaan the Imprisoner LNone-None elite @ ?
  - drop:Blackmaw Pouch: Elder Shaman Bloodmane LNone-None elite @ ?
  - drop:Blackmaw Pouch: Unbound Spirit LNone-None elite @ ?
  - drop:Blackmaw Pouch: Legashi Subjugator LNone-None elite @ ?
  - drop:Blackmaw Pouch: Blackmaw Berserker L55-57 elite @ Azshara 35.2,24.7
  - drop:Blackmaw Pouch: Legashi Summoner LNone-None elite @ ?
- chain: preQuestSingle=[97327]

## 97327 Blackmaw Pouches  [ql 60 req 55] xp=None DUNGEON ELITE
- start: Ekkal(npc 235903) @ Azshara 42.0,38.9
- end: Ekkal @ Azshara 42.0,38.9
- obj: Enter Blackmaw Hold and recover 5 Blackmaw Pouches for Ekkal at the Ruins of Eldarath in Azshara.
  - drop:Blackmaw Pouch: Withermaw LNone-None elite @ ?
  - drop:Blackmaw Pouch: Bonesnout the Unbroken LNone-None elite @ ?
  - drop:Blackmaw Pouch: Impaan the Imprisoner LNone-None elite @ ?
  - drop:Blackmaw Pouch: Elder Shaman Bloodmane LNone-None elite @ ?
  - drop:Blackmaw Pouch: Unbound Spirit LNone-None elite @ ?
  - drop:Blackmaw Pouch: Legashi Subjugator LNone-None elite @ ?
  - drop:Blackmaw Pouch: Blackmaw Berserker L55-57 elite @ Azshara 35.2,24.7
  - drop:Blackmaw Pouch: Legashi Summoner LNone-None elite @ ?

## 6821 Eye of the Emberseer  [ql 60 req 56] xp=8300 ELITE
- start: Duke Hydraxis(npc 13278) @ Azshara 79.3,73.7
- end: Duke Hydraxis @ Azshara 79.3,73.7
- obj: Bring the Eye of the Emberseer to Duke Hydraxis in Azshara.
  - drop:Eye of the Emberseer: Pyroguard Emberseer L60-60 boss @ ?
- chain: preQuestGroup=[6804, 6805] nextQuestInChain=6822

## 6822 The Molten Core  [ql 60 req 57] xp=9950 ELITE
- start: Duke Hydraxis(npc 13278) @ Azshara 79.3,73.7
- end: Duke Hydraxis @ Azshara 79.3,73.7
- obj: Kill 1 Fire Lord, 1 Molten Giant, 1 Ancient Core Hound and 1 Lava Surger, then return to Duke Hydraxis in Azshara.
  - kill: Molten Giant L62-62 elite @ ?
  - kill: Firelord L61-62 elite @ ?
  - kill: Ancient Core Hound L62-62 elite @ ?
  - kill: Lava Surger L61-62 elite @ ?
- chain: preQuestSingle=[6821] nextQuestInChain=6823

## 6823 Agent of Hydraxis  [ql 60 req 60] xp=9950 
- start: Duke Hydraxis(npc 13278) @ Azshara 79.3,73.7
- end: Duke Hydraxis @ Azshara 79.3,73.7
- obj: Earn an Honored faction with the Hydraxian Waterlords, then talk to Duke Hydraxis in Azshara.
- chain: preQuestSingle=[6822] nextQuestInChain=6824

## 6824 Hands of the Enemy  [ql 60 req 60] xp=9950 ELITE
- start: Duke Hydraxis(npc 13278) @ Azshara 79.3,73.7
- end: Duke Hydraxis @ Azshara 79.3,73.7
- obj: Bring the Hands of Lucifron, Sulfuron, Gehennas and Shazzrah to Duke Hydraxis in Azshara.
  - drop:Hand of Shazzrah: Shazzrah L63-63 boss @ ?
  - drop:Hand of Lucifron: Lucifron L63-63 boss @ ?
  - drop:Hand of Lucifron: Lucifriend LNone-None boss @ ?
  - drop:Hand of Gehennas: Gehennas L63-63 boss @ ?
  - drop:Hand of Sulfuron: Sulfuron Harbinger L63-63 boss @ ?
- chain: preQuestSingle=[6823] nextQuestInChain=7486

## 7486 A Hero's Reward  [ql 60 req 60] xp=9950 
- start: Duke Hydraxis(npc 13278) @ Azshara 79.3,73.7
- end: Hydraxis' Coffer @ Azshara 79.2,74.9
- obj: Claim your reward from Hydraxis' Coffer.
- chain: preQuestSingle=[6824]

## 8575 Azuregos's Magical Ledger  [ql 60 req 60] xp=6600 
- start: Spirit of Azuregos(npc 15481) @ Azshara 53.0,81.7
- end: Narain Soothfancy @ Tanaris 65.2,18.6
- obj: Deliver Azuregos's Magical Ledger to Narain Soothfancy in Tanaris.
- chain: preQuestSingle=[8555] nextQuestInChain=8576

## 8729 The Wrath of Neptulon  [ql 60 req 60] xp=9950 ELITE
- start: Narain Soothfancy(npc 11811) @ Tanaris 65.2,18.6
- end: Anachronos @ Tanaris 65.3,50.0
- obj: Use the Arcanite Buoy at the Swirling Maelstrom at the Bay of Storms in Azshara.
  - drop:Blue Scepter Shard: Maws L63-63 boss @ ?
- chain: preQuestSingle=[8728]

## 9362 Warlord Krellian  [ql 60 req 60] xp=9950 CLASS:128 ELITE
- start: Archmage Xylem(npc 8379) @ Azshara 29.2,40.2
- end: Archmage Xylem @ Azshara 29.2,40.2
- obj: Retrieve the Prismatic Shell for Archmage Xylem. The Archmage resides in a tower atop the cliffs of Azshara.
  - drop:Prismatic Shell: Warlord Krellian L55-55 normal @ Azshara 41.0,53.0
  - drop:Prismatic Shell: Scalebeard L52-52 rare-elite @ Azshara 52.6,47.4
  - drop:Prismatic Shell: Scalebeard L55-55 normal @ Azshara 53.2,48.5
- chain: nextQuestInChain=9364

## 9364 Fragmented Magic  [ql 60 req 60] xp=None CLASS:128
- start: Archmage Xylem(npc 8379) @ Azshara 29.2,40.2
- end: Archmage Xylem @ Azshara 29.2,40.2
- obj: Polymorph the Spitelash of Azshara and kill the clones that appear several seconds later. When you have slain 50 Polymorph Clones, return to Archmage Xylem in Azshara.
  - kill: Polymorph Clone L10-10 normal @ Azshara 33.0,54.0
- chain: preQuestSingle=[9362]

## 90789 Scalebeard  [ql 60 req 60] xp=None CLASS:128 ELITE
- start: Archmage Xylem(npc 8379) @ Azshara 29.2,40.2
- end: Archmage Xylem @ Azshara 29.2,40.2
- obj: Retrieve the Prismatic Shell for Archmage Xylem.  The Archmage resides in a tower atop the cliffs of Azshara.
  - drop:Prismatic Shell: Warlord Krellian L55-55 normal @ Azshara 41.0,53.0
  - drop:Prismatic Shell: Scalebeard L52-52 rare-elite @ Azshara 52.6,47.4
  - drop:Prismatic Shell: Scalebeard L55-55 normal @ Azshara 53.2,48.5
