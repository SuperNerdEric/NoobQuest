# A quests: Burning Steppes (46) — 56 quests

## 81953 Stonewrought Design  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441251) @ Burning Steppes 29.0,28.9
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Stonewrought Design: object Book @ Burning Steppes 29.0,28.9

## 4296 Tablet of the Seven  [ql 50 req 50] xp=2350 
- start: Maxwort Uberglint(npc 9536) @ Burning Steppes 65.2,23.9
- end: Maxwort Uberglint @ Burning Steppes 65.2,23.9
- obj: Bring the Tablet Transcript to Maxwort Uberglint in the Burning Steppes.
  - loot:Tablet Transcript: object Tablet of the Seven @ Burning Steppes 54.1,40.8

## 3801 Dark Iron Legacy  [ql 52 req 48] xp=510 DUNGEON
- start: Franclorn Forgewright(npc 8888) @ Burning Steppes 29.0,28.9
- end: Franclorn Forgewright @ Burning Steppes 29.0,28.9
- obj: Speak with Franclorn Forgewright if you are interested in obtaining a key to the city major.
- chain: nextQuestInChain=3802

## 3802 Dark Iron Legacy  [ql 52 req 48] xp=5100 DUNGEON ELITE
- start: Franclorn Forgewright(npc 8888) @ Burning Steppes 29.0,28.9
- end: Monument of Franclorn Forgewright @ ?
- obj: Slay Fineous Darkvire and recover the great hammer, Ironfel. Take Ironfel to the Shrine of Thaurissan and place it on the statue of Franclorn Forgewright.
  - drop:Ironfel: Fineous Darkvire L54-54 elite @ ?
- chain: preQuestSingle=[3801]

## 3823 Extinguish the Firegut  [ql 52 req 48] xp=5100 
- start: Oralius(npc 9177) @ Burning Steppes 84.6,68.7
- end: Oralius @ Burning Steppes 84.6,68.7
- obj: Slay 15 Firegut Ogre-Mages, 7 Firegut Ogres, and 7 Firegut Ogre Brutes, and return to Oralius when you are finished.
  - kill: Firegut Ogre Mage L51-52 normal @ Burning Steppes 80.1,42.6
  - kill: Firegut Ogre L50-51 normal @ Burning Steppes 78.9,46.9
  - kill: Firegut Brute L52-53 normal @ Burning Steppes 81.6,43.2
- chain: nextQuestInChain=3824

## 4262 Overmaster Pyron  [ql 52 req 48] xp=5100 ELITE
- start: Jalinda Sprig(npc 9561) @ Burning Steppes 85.4,70.1
- end: Jalinda Sprig @ Burning Steppes 85.4,70.1
- obj: Slay Overmaster Pyron and return to Jalinda Sprig.
- obj: 
  - kill: Overmaster Pyron L52-52 elite @ Eastern Kingdoms 46.8,67.7
- chain: nextQuestInChain=4263

## 4726 Broodling Essence  [ql 52 req 50] xp=5100 
- start: Tinkee Steamboil(npc 10267) @ Burning Steppes 65.2,24.0
- end: Tinkee Steamboil @ Burning Steppes 65.2,24.0
- obj: Bring 8 Broodling Essence and the Draco-Incarcinatrix 900 to Tinkee Steamboil at the Flame Crest in the Burning Steppes.
  - loot:Broodling Essence: object Broodling Essence @ Burning Steppes 61.6,45.6
- chain: nextQuestInChain=4808

## 3824 Gor'tesh the Brute Lord  [ql 53 req 48] xp=5250 
- start: Oralius(npc 9177) @ Burning Steppes 84.6,68.7
- end: Oralius @ Burning Steppes 84.6,68.7
- obj: Find Gor'tesh, somewhere to the west of Dreadmaul Rock. Kill Gor'tesh and then take Gor'tesh's Lopped Off Head back to Oralius in Burning Steppes.
- obj: 
  - drop:Gor'tesh's Lopped Off Head: Gor'tesh L54-54 normal @ Burning Steppes 39.3,55.3
  - drop:Gor'tesh's Lopped Off Head: Grubbub L60-60 normal @ Burning Steppes 55.7,54.1
- chain: preQuestSingle=[3823] nextQuestInChain=3825

## 3825 Ogre Head On A Stick = Party  [ql 53 req 48] xp=5250 
- start: Oralius(npc 9177) @ Burning Steppes 84.6,68.7
- end: Oralius @ Burning Steppes 84.6,68.7
- obj: Take Gor'tesh's Lopped Off Head and place it at the top of Dreadmaul Rock. Look for a soft dirt mound to plant the pike.
- chain: preQuestSingle=[3824]

## 4136 Ribbly Screwspigot  [ql 53 req 48] xp=2650 DUNGEON ELITE
- start: Yuka Screwspigot(npc 9544) @ Burning Steppes 66.1,21.9
- end: Yuka Screwspigot @ Burning Steppes 66.1,21.9
- obj: Bring Ribbly's Head to Yuka Screwspigot in the Burning Steppes.
  - drop:Ribbly's Head: Ribbly Screwspigot L53-53 elite @ ?
- chain: breadcrumbs=[4324]

## 4182 Dragonkin Menace  [ql 54 req 48] xp=5450 ELITE
- start: Helendis Riverhorn(npc 9562) @ Burning Steppes 85.8,69.0
- end: Helendis Riverhorn @ Burning Steppes 85.8,69.0
- obj: Slay 15 Black Broodlings, 10 Black Dragonspawn, 4 Black Wyrmkin and 1 Black Drake. Return to Helendis Riverhorn when the task is complete.
  - kill: Black Broodling L51-52 normal @ Burning Steppes 87.9,38.4
  - kill: Black Dragonspawn L52-53 elite @ Burning Steppes 81.6,45.6
  - kill: Black Drake L50-52 elite @ Burning Steppes 88.1,43.1
  - kill: Black Wyrmkin L53-54 elite @ Burning Steppes 81.0,48.8
- chain: nextQuestInChain=4183

## 4183 The True Masters  [ql 54 req 48] xp=4100 
- start: Helendis Riverhorn(npc 9562) @ Burning Steppes 85.8,69.0
- end: Magistrate Solomon @ Redridge Mountains 24.9,44.5
- obj: Travel to Lakeshire and deliver Helendis Riverhorn's Letter to Magistrate Solomon.
- chain: preQuestSingle=[4182] nextQuestInChain=4184

## 4184 The True Masters  [ql 54 req 48] xp=4100 
- start: Magistrate Solomon(npc 344) @ Redridge Mountains 24.9,44.5
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Travel to Stormwind and deliver Solomon's Plea to Highlord Bolvar Fordragon.
- obj: 
- chain: preQuestSingle=[4183] nextQuestInChain=4185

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

## 4223 The True Masters  [ql 54 req 48] xp=540 
- start: Magistrate Solomon(npc 344) @ Redridge Mountains 24.9,44.5
- end: Marshal Maxwell @ Burning Steppes 84.7,69.0
- obj: Speak with Marshal Maxwell in the Burning Steppes.
- chain: preQuestSingle=[4186] nextQuestInChain=4224

## 4224 The True Masters  [ql 54 req 48] xp=540 
- start: Marshal Maxwell(npc 9560) @ Burning Steppes 84.7,69.0
- end: Marshal Maxwell @ Burning Steppes 84.7,69.0
- obj: Speak with Ragged John to learn of Marshal Windsor's fate and return to Marshal Maxwell when you have completed this task.
- obj: 
  - kill: Ragged John L57-57 normal @ Burning Steppes 65.0,23.8
- chain: preQuestSingle=[4223] nextQuestInChain=4241

## 4241 Marshal Windsor  [ql 54 req 48] xp=5450 DUNGEON
- start: Marshal Maxwell(npc 9560) @ Burning Steppes 84.7,69.0
- end: Marshal Windsor @ ?
- obj: Travel to Blackrock Mountain in the northwest and enter Blackrock Depths. Find out what became of Marshal Windsor.
- obj: 
- chain: preQuestSingle=[4224] nextQuestInChain=4242

## 4808 Felnok Steelspring  [ql 54 req 50] xp=2700 
- start: Tinkee Steamboil(npc 10267) @ Burning Steppes 65.2,24.0
- end: Felnok Steelspring @ Winterspring 61.6,38.6
- obj: Give Tinkee's Letter to Felnok Steelspring.
- chain: preQuestSingle=[4726] nextQuestInChain=4809

## 4022 A Taste of Flame  [ql 54 req 52] xp=5450 ELITE
- start: Cyrus Therepentous(npc 9459) @ Burning Steppes 95.1,31.6
- end: Cyrus Therepentous @ Burning Steppes 95.1,31.6
- obj: Show Cyrus Therepentous the Black Dragonflight Molt you received from Kalaran Windblade.
  - drop:Black Dragonflight Molt: Frenzied Black Drake L54-54 elite @ Burning Steppes 94.4,31.8
  - killcredit: Cyrus Therepentous L55-55 elite @ Burning Steppes 95.1,31.6
- chain: preQuestSingle=[3481] nextQuestInChain=4024 exclusiveTo=[4023]

## 4023 A Taste of Flame  [ql 54 req 52] xp=5450 ELITE
- start: Cyrus Therepentous(npc 9459) @ Burning Steppes 95.1,31.6
- end: Cyrus Therepentous @ Burning Steppes 95.1,31.6
- obj: Show Cyrus Therepentous proof of your worth.
- obj: 
  - drop:Black Dragonflight Molt: Frenzied Black Drake L54-54 elite @ Burning Steppes 94.4,31.8
- chain: nextQuestInChain=4024 exclusiveTo=[4022]

## 4123 The Heart of the Mountain  [ql 55 req 50] xp=5650 DUNGEON
- start: Maxwort Uberglint(npc 9536) @ Burning Steppes 65.2,23.9
- end: Maxwort Uberglint @ Burning Steppes 65.2,23.9
- obj: Bring the Heart of the Mountain to Maxwort Uberglint in the Burning Steppes.
  - loot:The Heart of the Mountain: object Heart of the Mountain @ ?

## 4463 Libram of Rumination  [ql 55 req 50] xp=None REPEAT ELITE
- start: Mathredis Firestar(npc 9836) @ Burning Steppes 65.0,23.6
- end: Mathredis Firestar @ Burning Steppes 65.0,23.6
  - drop:Black Diamond: Firegut Ogre Mage L51-52 normal @ Burning Steppes 80.1,42.6
  - drop:Black Diamond: Blackrock Worg L54-55 normal @ Burning Steppes 48.0,56.0
  - drop:Black Diamond: Anvilrage Overseer L48-49 elite @ ?
  - drop:Black Diamond: Anvilrage Warden L49-50 elite @ ?
  - drop:Black Diamond: Anvilrage Guardsman L50-51 elite @ ?
  - drop:Black Diamond: Anvilrage Footman L51-52 elite @ ?
  - drop:Black Diamond: Anvilrage Soldier L52-53 elite @ ?
  - drop:Black Diamond: Anvilrage Medic L52-53 elite @ ?

## 4481 Libram of Constitution  [ql 55 req 50] xp=None REPEAT ELITE
- start: Mathredis Firestar(npc 9836) @ Burning Steppes 65.0,23.6
- end: Mathredis Firestar @ Burning Steppes 65.0,23.6
  - drop:Black Diamond: Firegut Ogre Mage L51-52 normal @ Burning Steppes 80.1,42.6
  - drop:Black Diamond: Blackrock Worg L54-55 normal @ Burning Steppes 48.0,56.0
  - drop:Black Diamond: Anvilrage Overseer L48-49 elite @ ?
  - drop:Black Diamond: Anvilrage Warden L49-50 elite @ ?
  - drop:Black Diamond: Anvilrage Guardsman L50-51 elite @ ?
  - drop:Black Diamond: Anvilrage Footman L51-52 elite @ ?
  - drop:Black Diamond: Anvilrage Soldier L52-53 elite @ ?
  - drop:Black Diamond: Anvilrage Medic L52-53 elite @ ?

## 4482 Libram of Tenacity  [ql 55 req 50] xp=None REPEAT ELITE
- start: Mathredis Firestar(npc 9836) @ Burning Steppes 65.0,23.6
- end: Mathredis Firestar @ Burning Steppes 65.0,23.6
  - drop:Black Diamond: Firegut Ogre Mage L51-52 normal @ Burning Steppes 80.1,42.6
  - drop:Black Diamond: Blackrock Worg L54-55 normal @ Burning Steppes 48.0,56.0
  - drop:Black Diamond: Anvilrage Overseer L48-49 elite @ ?
  - drop:Black Diamond: Anvilrage Warden L49-50 elite @ ?
  - drop:Black Diamond: Anvilrage Guardsman L50-51 elite @ ?
  - drop:Black Diamond: Anvilrage Footman L51-52 elite @ ?
  - drop:Black Diamond: Anvilrage Soldier L52-53 elite @ ?
  - drop:Black Diamond: Anvilrage Medic L52-53 elite @ ?

## 4483 Libram of Resilience  [ql 55 req 50] xp=None REPEAT ELITE
- start: Mathredis Firestar(npc 9836) @ Burning Steppes 65.0,23.6
- end: Mathredis Firestar @ Burning Steppes 65.0,23.6
  - drop:Black Diamond: Firegut Ogre Mage L51-52 normal @ Burning Steppes 80.1,42.6
  - drop:Black Diamond: Blackrock Worg L54-55 normal @ Burning Steppes 48.0,56.0
  - drop:Black Diamond: Anvilrage Overseer L48-49 elite @ ?
  - drop:Black Diamond: Anvilrage Warden L49-50 elite @ ?
  - drop:Black Diamond: Anvilrage Guardsman L50-51 elite @ ?
  - drop:Black Diamond: Anvilrage Footman L51-52 elite @ ?
  - drop:Black Diamond: Anvilrage Soldier L52-53 elite @ ?
  - drop:Black Diamond: Anvilrage Medic L52-53 elite @ ?

## 4484 Libram of Voracity  [ql 55 req 50] xp=None REPEAT ELITE
- start: Mathredis Firestar(npc 9836) @ Burning Steppes 65.0,23.6
- end: Mathredis Firestar @ Burning Steppes 65.0,23.6
  - drop:Black Diamond: Firegut Ogre Mage L51-52 normal @ Burning Steppes 80.1,42.6
  - drop:Black Diamond: Blackrock Worg L54-55 normal @ Burning Steppes 48.0,56.0
  - drop:Black Diamond: Anvilrage Overseer L48-49 elite @ ?
  - drop:Black Diamond: Anvilrage Warden L49-50 elite @ ?
  - drop:Black Diamond: Anvilrage Guardsman L50-51 elite @ ?
  - drop:Black Diamond: Anvilrage Footman L51-52 elite @ ?
  - drop:Black Diamond: Anvilrage Soldier L52-53 elite @ ?
  - drop:Black Diamond: Anvilrage Medic L52-53 elite @ ?

## 4263 Incendius!  [ql 56 req 48] xp=5800 DUNGEON ELITE
- start: Jalinda Sprig(npc 9561) @ Burning Steppes 85.4,70.1
- end: Jalinda Sprig @ Burning Steppes 85.4,70.1
- obj: Find Lord Incendius in Blackrock Depths and destroy him!
  - kill: Lord Incendius L55-55 elite @ ?
- chain: preQuestSingle=[4262]

## 4283 FIFTY! YEP!  [ql 56 req 50] xp=5800 ELITE
- start: Oralius(npc 9177) @ Burning Steppes 84.6,68.7
- end: Oralius @ Burning Steppes 84.6,68.7
- obj: Oralius wants 50 Blackrock Medallions. Chances are high that these medallions can be found on the orcs in the Burning Steppes.
  - drop:Blackrock Medallion: Blackrock Soldier L55-56 normal @ Burning Steppes 46.8,54.6
  - drop:Blackrock Medallion: Blackrock Sorcerer L55-56 normal @ Burning Steppes 48.8,52.1
  - drop:Blackrock Medallion: Blackrock Slayer L56-57 normal @ Burning Steppes 46.5,46.3
  - drop:Blackrock Medallion: Blackrock Warlock L56-57 normal @ Burning Steppes 36.5,37.6
  - drop:Blackrock Medallion: Blackrock Battlemaster L57-58 normal @ Burning Steppes 40.2,34.1
  - drop:Blackrock Medallion: Blackrock Worg L54-55 normal @ Burning Steppes 48.0,56.0
  - drop:Blackrock Medallion: Ember Worg L51-52 normal @ Burning Steppes 87.4,49.8
  - drop:Blackrock Medallion: Slavering Ember Worg L53-54 normal @ Burning Steppes 64.7,57.2

## 4286 The Good Stuff  [ql 56 req 50] xp=5800 DUNGEON ELITE
- start: Oralius(npc 9177) @ Burning Steppes 84.6,68.7
- end: Oralius @ Burning Steppes 84.6,68.7
- obj: Travel to Blackrock Depths and recover 20 Dark Iron Fanny Packs. Return to Oralius when you have completed this task. You assume that the Dark Iron dwarves inside Blackrock Depths carry these 'fanny p
- obj: 
  - drop:Dark Iron Fanny Pack: Anvilrage Overseer L48-49 elite @ ?
  - drop:Dark Iron Fanny Pack: Anvilrage Warden L49-50 elite @ ?
  - drop:Dark Iron Fanny Pack: Anvilrage Guardsman L50-51 elite @ ?
  - drop:Dark Iron Fanny Pack: Anvilrage Footman L51-52 elite @ ?
  - drop:Dark Iron Fanny Pack: Anvilrage Soldier L52-53 elite @ ?
  - drop:Dark Iron Fanny Pack: Anvilrage Medic L52-53 elite @ ?
  - drop:Dark Iron Fanny Pack: Anvilrage Officer L53-54 elite @ ?
  - drop:Dark Iron Fanny Pack: Shadowforge Peasant L52-54 normal @ ?

## 4024 A Taste of Flame  [ql 58 req 52] xp=6200 DUNGEON ELITE
- start: Cyrus Therepentous(npc 9459) @ Burning Steppes 95.1,31.6
- end: Cyrus Therepentous @ Burning Steppes 95.1,31.6
- obj: Travel to Blackrock Depths and slay Bael'Gar.
- obj: 
  - drop:Encased Fiery Essence: Bael'Gar L54-54 elite @ ?
- chain: preQuestSingle=[4022, 4023]

## 7563 Rage of Blood  [ql 58 req 60] xp=7750 CLASS:256
- start: Mor'zul Bloodbringer(npc 14436) @ Burning Steppes 12.7,31.6
- end: Mor'zul Bloodbringer @ Burning Steppes 12.7,31.6
- obj: Bring 30 bottles of Raging Beast's Blood to Mor'zul Bloodbringer in the Burning Steppes.
  - drop:Raging Beast's Blood: Ragged Owlbeast L53-55 normal @ Winterspring 43.0,39.3
  - drop:Raging Beast's Blood: Raging Owlbeast L54-56 normal @ Winterspring 58.1,31.4
  - drop:Raging Beast's Blood: Crazed Owlbeast L56-57 normal @ Winterspring 64.2,39.9
  - drop:Raging Beast's Blood: Moontouched Owlbeast L57-58 normal @ Winterspring 64.4,38.3
  - drop:Raging Beast's Blood: Berserk Owlbeast L58-59 normal @ Winterspring 64.8,28.2
- chain: nextQuestInChain=7564 breadcrumbs=[7562]

## 7564 Wildeyes  [ql 58 req 60] xp=3100 CLASS:256
- start: Mor'zul Bloodbringer(npc 14436) @ Burning Steppes 12.7,31.6
- end: Gorzeeki Wildeyes @ Burning Steppes 12.4,31.6
- obj: Bring the Case of Blood to Gorzeeki Wildeyes in the Burning Steppes.
- chain: preQuestSingle=[7563]

## 7623 Lord Banehollow  [ql 58 req 60] xp=6200 CLASS:256
- start: Gorzeeki Wildeyes(npc 14437) @ Burning Steppes 12.4,31.6
- end: Lord Banehollow @ Felwood 35.9,44.4
- obj: Purchase Shadowy Potions from Gorzeeki in the Burning Steppes.
- obj: 
- chain: nextQuestInChain=7624

## 4701 Put Her Down  [ql 59 req 55] xp=6400 DUNGEON ELITE
- start: Helendis Riverhorn(npc 9562) @ Burning Steppes 85.8,69.0
- end: Helendis Riverhorn @ Burning Steppes 85.8,69.0
- obj: Travel to Blackrock Spire and destroy the source of the worg menace. As you left Helendis, he shouted a name: Halycon. It is what the orcs refer to in regards to the worg.
  - kill: Halycon L59-59 elite @ ?

## 4729 Kibler's Exotic Pets  [ql 59 req 55] xp=6400 DUNGEON
- start: Kibler(npc 10260) @ Burning Steppes 65.9,21.9
- end: Kibler @ Burning Steppes 65.9,21.9
- obj: Travel to Blackrock Spire and find Bloodaxe Worg Pups. Use the cage to carry the ferocious little beasts. Bring back a Caged Worg Pup to Kibler.

## 4862 En-Ay-Es-Tee-Why  [ql 59 req 55] xp=6400 DUNGEON
- start: Kibler(npc 10260) @ Burning Steppes 65.9,21.9
- end: Kibler @ Burning Steppes 65.9,21.9
- obj: Travel to Blackrock Spire and collect 15 Spire Spider Eggs for Kibler.
- obj: 
  - loot:Spire Spider Egg: object Spire Spider Egg @ ?
  - loot:Spire Spider Egg: object Spire Spider Egg @ ?

## 8636 Rumblerock the Elder  [ql 60 req 1] xp=None 
- start: Elder Rumblerock(npc 15557) @ Burning Steppes 82.2,46.5
- end: Elder Rumblerock @ Burning Steppes 82.2,46.5

## 8683 Dawnstrider the Elder  [ql 60 req 1] xp=None 
- start: Elder Dawnstrider(npc 15585) @ Burning Steppes 64.5,23.9
- end: Elder Dawnstrider @ Burning Steppes 64.5,23.9

## 84396 Magma or Lava?  [ql 60 req 1] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9; Book(object 463206) @ Burning Steppes 26.4,24.4
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9
  - loot:Magma or Lava?: object Book @ Burning Steppes 26.4,24.4

## 6402 Stormwind Rendezvous  [ql 60 req 50] xp=660 
- start: Marshal Maxwell(npc 9560) @ Burning Steppes 84.7,69.0
- end: Reginald Windsor @ Stormwind City 73.6,91.0
- obj: Travel to Stormwind City and venture to the city gates. Speak with Squire Rowe so that he may let Marshal Windsor know that you have arrived.
- chain: preQuestSingle=[4322] nextQuestInChain=6403

## 4866 Mother's Milk  [ql 60 req 55] xp=9950 DUNGEON
- start: Ragged John(npc 9563) @ Burning Steppes 65.0,23.8
- end: Ragged John @ Burning Steppes 65.0,23.8
- obj: In the heart of Blackrock Spire you will find Mother Smolderweb. Engage her and get her to poison you. Chances are good that you will have to kill her as well. Return to Ragged John when you are poiso
  - kill: Ragged John L57-57 normal @ Burning Steppes 65.0,23.8

## 5081 Maxwell's Mission  [ql 60 req 55] xp=8300 DUNGEON ELITE
- start: Marshal Maxwell(npc 9560) @ Burning Steppes 84.7,69.0
- end: Marshal Maxwell @ Burning Steppes 84.7,69.0
- obj: Travel to Blackrock Spire and destroy War Master Voone, Highlord Omokk, and Overlord Wyrmthalak. Return to Marshal Maxwell when the job is done.
  - kill: War Master Voone L58-58 elite @ ?
  - kill: Highlord Omokk L59-59 elite @ ?
  - kill: Overlord Wyrmthalak L60-60 elite @ ?
- chain: preQuestSingle=[5002]

## 5102 General Drakkisath's Demise  [ql 60 req 55] xp=9950 DUNGEON ELITE
- start: Marshal Maxwell(npc 9560) @ Burning Steppes 84.7,69.0
- end: Marshal Maxwell @ Burning Steppes 84.7,69.0
- obj: Travel to Blackrock Spire and destroy General Drakkisath. Return to Marshal Maxwell when the job is done.
- obj: 
  - kill: General Drakkisath L62-62 boss @ ?
- chain: preQuestSingle=[5089]

## 4734 Egg Freezing  [ql 60 req 57] xp=8300 DUNGEON
- start: Tinkee Steamboil(npc 10267) @ Burning Steppes 65.2,24.0
- end: Tinkee Steamboil @ Burning Steppes 65.2,24.0
- obj: Use the Eggscilloscope Prototype on an egg in the Rookery.
- chain: preQuestSingle=[4810] nextQuestInChain=4735 breadcrumbs=[4907]

## 4735 Egg Collection  [ql 60 req 57] xp=9950 DUNGEON
- start: Tinkee Steamboil(npc 10267) @ Burning Steppes 65.2,24.0
- end: Tinkee Steamboil @ Burning Steppes 65.2,24.0
- obj: Bring 8 Collected Dragon Eggs and the Collectronic Module to Tinkee Steamboil at Flame Crest in the Burning Steppes.
- chain: preQuestSingle=[4734] nextQuestInChain=5522

## 4764 Doomrigger's Clasp  [ql 60 req 57] xp=1650 DUNGEON
- start: Mayara Brightwing(npc 9565) @ Burning Steppes 84.8,69.1
- end: Mayara Brightwing @ Burning Steppes 84.8,69.1
- obj: Bring Doomrigger's Clasp to Mayara Brightwing in the Burning Steppes.
  - loot:Doomrigger's Clasp: object Doomrigger's Coffer @ ?
- chain: nextQuestInChain=4765 breadcrumbs=[4766]

## 4765 Delivery to Ridgewell  [ql 60 req 57] xp=6600 DUNGEON
- start: Mayara Brightwing(npc 9565) @ Burning Steppes 84.8,69.1
- end: Count Remington Ridgewell @ Stormwind City 76.9,47.8
- obj: Bring Ridgewell's Crate to Remington Ridgewell in Stormwind.
- chain: preQuestSingle=[4764]

## 5522 Leonid Barthalomew  [ql 60 req 57] xp=4950 
- start: Tinkee Steamboil(npc 10267) @ Burning Steppes 65.2,24.0
- end: Leonid Barthalomew the Revered @ Eastern Plaguelands 71.9,48.3
- obj: Bring the Frozen Eggs to Leonid Barthalomew in the Eastern Plaguelands.
- chain: preQuestSingle=[4735] nextQuestInChain=5531

## 84211 Poacher's Den  [ql 60 req 58] xp=6600 CLASS:1
- start: Red Bag(npc 218236) @ Burning Steppes 53.0,24.4; Red Bag(object 457056) @ Burning Steppes 53.0,24.2
- end: Nami @ Mount Hyjal 60.1,61.2
- obj: Recover the rest of the materials and return to Nami in Everlook.
  - drop:Vertically Composited Patch Hampler: Harrigen L58-60 normal @ Burning Steppes 50.2,31.2
  - drop:Vertically Composited Patch Hampler: Montrose L58-60 normal @ Burning Steppes 49.9,32.8
  - drop:Vertically Composited Patch Hampler: Plio L58-60 normal @ Burning Steppes 50.1,31.7
  - drop:Vertically Composited Patch Hampler: Abel L58-60 normal @ Burning Steppes 49.6,32.6
  - drop:Vertically Composited Patch Hampler: Sulfuron Smuggler L57-58 normal @ Burning Steppes 52.4,30.0
  - drop:Vertically Composited Patch Hampler: Blackrock Bootlegger L57-58 normal @ Burning Steppes 52.0,30.2
  - drop:Vertically Composited Patch Hampler: Bonzo "The Brain" Greasepit LNone-None normal @ ?
  - drop:Vertically Composited Patch Hampler: Liu the Lookout LNone-None normal @ ?

## 7626 Bell of Dethmoora  [ql 60 req 60] xp=6600 CLASS:256
- start: Mor'zul Bloodbringer(npc 14436) @ Burning Steppes 12.7,31.6
- end: Gorzeeki Wildeyes @ Burning Steppes 12.4,31.6
- obj: Bring 10 Elixirs of Shadow Power to Gorzeeki Wildeyes in the Burning Steppes.
- chain: preQuestSingle=[7564]

## 7627 Wheel of the Black March  [ql 60 req 60] xp=6600 CLASS:256
- start: Mor'zul Bloodbringer(npc 14436) @ Burning Steppes 12.7,31.6
- end: Gorzeeki Wildeyes @ Burning Steppes 12.4,31.6
- obj: Bring 6 Large Brilliant Shards and 25 Dark Iron Ore to Gorzeeki in the Burning Steppes.
  - loot:Dark Iron Ore: object Dark Iron Deposit @ Burning Steppes 59.5,46.4
- chain: preQuestSingle=[7564]

## 7628 Doomsday Candle  [ql 60 req 60] xp=6600 CLASS:256 ELITE
- start: Mor'zul Bloodbringer(npc 14436) @ Burning Steppes 12.7,31.6
- end: Gorzeeki Wildeyes @ Burning Steppes 12.4,31.6
- obj: Bring 35 Black Dragonscales to Gorzeeki Wildeyes in the Burning Steppes.
  - drop:Black Dragonscale: Black Dragonspawn L52-53 elite @ Burning Steppes 81.6,45.6
  - drop:Black Dragonscale: Black Wyrmkin L53-54 elite @ Burning Steppes 81.0,48.8
  - drop:Black Dragonscale: Flamescale Dragonspawn L56-57 elite @ Burning Steppes 29.1,58.3
  - drop:Black Dragonscale: Flamescale Wyrmkin L57-58 elite @ Burning Steppes 30.8,56.2
  - drop:Black Dragonscale: Black Drake L50-52 elite @ Burning Steppes 88.1,43.1
  - drop:Black Dragonscale: Black Broodling L51-52 normal @ Burning Steppes 87.9,38.4
  - drop:Black Dragonscale: Rage Talon Dragonspawn L58-59 elite @ ?
  - drop:Black Dragonscale: Rage Talon Flamescale L58-59 elite @ ?
- chain: preQuestSingle=[7564]

## 7629 Imp Delivery  [ql 60 req 60] xp=6600 CLASS:256
- start: Gorzeeki Wildeyes(npc 14437) @ Burning Steppes 12.4,31.6
- end: Gorzeeki Wildeyes @ Burning Steppes 12.4,31.6
- obj: Bring the Imp in a Jar to the alchemy lab in the Scholomance. After the parchment is created, return the jar to Gorzeeki Wildeyes.
  - kill: J'eevee L58-58 normal @ ?
- chain: preQuestSingle=[7625]

## 7630 Arcanite  [ql 60 req 60] xp=6600 CLASS:256
- start: Gorzeeki Wildeyes(npc 14437) @ Burning Steppes 12.4,31.6
- end: Gorzeeki Wildeyes @ Burning Steppes 12.4,31.6
- obj: Bring 3 Arcanite Bar to Gorzeeki in the Burning Steppes.
- chain: preQuestGroup=[7626, 7627, 7628]

## 7631 Dreadsteed of Xoroth  [ql 60 req 60] xp=6600 CLASS:256 ELITE
- start: Mor'zul Bloodbringer(npc 14436) @ Burning Steppes 12.7,31.6
- end: Dreadsteed Spirit @ ?
- obj: Read Mor'zul's Instructions. Summon a Xorothian Dreadsteed, defeat it, then bind its spirit to you.
  - kill: Xorothian Dreadsteed L62-62 elite @ ?
- chain: preQuestGroup=[7629, 7630]
