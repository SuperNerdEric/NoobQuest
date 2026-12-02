# A quests: Felwood (361) — 96 quests

## 8460 Timbermaw Ally  [ql 48 req 45] xp=4400 
- start: Grazle(npc 11554) @ Felwood 50.9,85.0
- end: Grazle @ Felwood 50.9,85.0
- obj: Grazle wants you to prove yourself by killing 6 Deadwood Warriors, 6 Deadwood Pathfinders, and 6 Deadwood Gardeners. Return to him in southern Felwood near the Emerald Sanctuary when you are done.
  - kill: Deadwood Warrior L48-49 normal @ Felwood 48.4,91.4
  - kill: Deadwood Pathfinder L49-50 normal @ Felwood 47.5,90.7
  - kill: Deadwood Gardener L48-49 normal @ Felwood 47.9,90.3
- chain: nextQuestInChain=8462

## 7601 What Niby Commands  [ql 50 req 50] xp=None CLASS:256
- start: Niby the Almighty(npc 14469) @ Felwood 41.4,44.9
- end: Impsy @ Felwood 41.4,45.0
- obj: Speak with Impsy in Felwood.
- chain: nextQuestInChain=7602

## 5155 Forces of Jaedenar  [ql 51 req 48] xp=4900 
- start: Greta Mosshoof(npc 10922) @ Felwood 51.2,82.1
- end: Greta Mosshoof @ Felwood 51.2,82.1
- obj: Enter Jaedenar and slay 4 Jaedenar Hounds, 4 Jaedenar Guardsmen, 6 Jaedenar Adepts, and 6 Jaedenar Cultists before returning to Greta Mosshoof in Felwood.
  - kill: Jaedenar Hound L50-51 normal @ Felwood 37.2,60.8
  - kill: Jaedenar Guardian L50-51 normal @ Felwood 37.3,60.4
  - kill: Jaedenar Adept L51-52 normal @ Felwood 37.6,60.8
  - kill: Jaedenar Cultist L51-52 normal @ Felwood 37.3,61.1
- chain: nextQuestInChain=5157

## 5157 Collection of the Corrupt Water  [ql 52 req 48] xp=3800 
- start: Greta Mosshoof(npc 10922) @ Felwood 51.2,82.1
- end: Greta Mosshoof @ Felwood 51.2,82.1
- obj: Take the Empty Canteen to the Moon Well in the center of Jaedenar and fill it before returning to Greta Mosshoof in Felwood.
  - loot:Corrupt Moonwell Water: object Corrupt Jaedenar Moonwell @ Felwood 35.2,59.8
- chain: preQuestSingle=[5155] nextQuestInChain=5158

## 5158 Seeking Spiritual Aid  [ql 52 req 48] xp=2550 
- start: Greta Mosshoof(npc 10922) @ Felwood 51.2,82.1
- end: Islen Waterseer @ The Barrens 65.8,43.8
- obj: Take the Corrupt Moon Well Water to Islen Waterseer in the Barrens.
- chain: preQuestSingle=[5157] nextQuestInChain=5159

## 8420 Hot and Itchy  [ql 52 req 50] xp=3800 CLASS:256
- start: Impsy(npc 14470) @ Felwood 41.4,45.0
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
- chain: nextQuestInChain=8421 exclusiveTo=[8419]

## 8421 The Wrong Stuff  [ql 52 req 50] xp=5100 CLASS:256
- start: Impsy(npc 14470) @ Felwood 41.4,45.0
- end: Impsy @ Felwood 41.4,45.0
- obj: Bring 10 Rotting Wood and 4 Bloodvenom Essence to Impsy in Felwood.
  - drop:Rotting Wood: Irontree Wanderer L52-53 normal @ Felwood 49.6,22.4
  - drop:Rotting Wood: Irontree Stomper L52-53 normal @ Felwood 49.8,23.2
  - drop:Rotting Wood: Withered Protector L55-56 normal @ Felwood 51.5,24.9
  - drop:Bloodvenom Essence: Tainted Ooze L51-52 normal @ Felwood 40.5,51.7
  - drop:Bloodvenom Essence: ? LNone-None  @ ?
- chain: preQuestSingle=[8419, 8420] nextQuestInChain=8422

## 8422 Trolls of a Feather  [ql 52 req 50] xp=6350 CLASS:256 ELITE
- start: Impsy(npc 14470) @ Felwood 41.4,45.0
- end: Impsy @ Felwood 41.4,45.0
- obj: Bring a total of 6 Voodoo Feathers from the trolls in sunken temple.
  - drop:Amber Voodoo Feather: Gasher L51-51 elite @ ?
  - drop:Amber Voodoo Feather: Zul'Lor L52-52 elite @ ?
  - drop:Amber Voodoo Feather: ? LNone-None  @ ?
  - drop:Amber Voodoo Feather: ? LNone-None  @ ?
  - drop:Amber Voodoo Feather: Gasher LNone-None elite @ ?
  - drop:Blue Voodoo Feather: Hukku L52-52 elite @ ?
  - drop:Blue Voodoo Feather: Mijan L52-52 elite @ ?
  - drop:Blue Voodoo Feather: ? LNone-None  @ ?
- chain: preQuestSingle=[8421]

## 82135 The Price of Hope  [ql 53 req 44] xp=6550 CLASS:2
- start: Aeonas the Vindicated(npc 221587) @ Felwood 45.1,52.1
- end: Katherine the Pure @ Stormwind City 48.5,49.1
- obj: Bring the Mannoroc Echoing Orb to Katherine the Pure in Stormwind.

## 81790 Materials of Significance  [ql 53 req 45] xp=None CLASS:2 ELITE
- start: Gregory(npc 221636) @ Felwood 44.7,52.0
- end: Gregory @ Felwood 44.7,52.0
- obj: Use the hints in Gregory's Note to determine where to find the magical components needed for the ritual. You will need help from allies for this.
  - drop:Fiery Infernal Core: Infernal Bodyguard L53-54 elite @ Felwood 42.6,40.6
  - drop:Fiery Infernal Core: Infernal Sentry L52-53 elite @ Felwood 42.9,40.2
  - loot:Shimmering Grave Dust: object Grave Mound @ ?

## 81885 The Ritual  [ql 53 req 45] xp=6550 CLASS:2
- start: Aeonas the Vindicated(npc 221587) @ Felwood 45.1,52.1
- end: Aeonas the Vindicated @ Felwood 45.1,52.1
- obj: Speak with Gregory to begin the ritual.

## 4005 Aquementas  [ql 54 req 47] xp=5450 
- start: Eridan Bluewind(npc 9116) @ Felwood 51.4,81.5
- end: J.D. Collie @ Un Goro Crater 41.9,2.7
- obj: Take the Book of Aquor, the Silvery Claws, and the Irontree Heart to Tanaris.
- obj: 
  - drop:Silver Totem of Aquementas: Aquementas L54-54 normal @ Tanaris 70.4,49.9
- chain: preQuestSingle=[4084] nextQuestInChain=3961

## 4084 Silver Heart  [ql 54 req 47] xp=5450 
- start: Eridan Bluewind(npc 9116) @ Felwood 51.4,81.5
- end: Eridan Bluewind @ Felwood 51.4,81.5
- obj: Collect 11 Silvery Claws and 1 Irontree Heart for Eridan Bluewind in Felwood.
  - drop:Silvery Claws: Angerclaw Bear L47-48 normal @ Felwood 47.6,80.0
  - drop:Silvery Claws: Angerclaw Grizzly L51-52 normal @ Felwood 55.9,18.0
  - drop:Silvery Claws: Angerclaw Mauler L49-50 normal @ Felwood 42.1,48.1
  - drop:Silvery Claws: Felpaw Wolf L47-48 normal @ Felwood 49.0,83.0
  - drop:Silvery Claws: Felpaw Scavenger L49-50 normal @ Felwood 44.4,41.9
  - drop:Silvery Claws: Felpaw Ravager L51-52 normal @ Felwood 57.2,19.9
  - drop:Silvery Claws: Death Howl L49-49 rare @ Felwood 50.6,79.8
  - drop:Silvery Claws: Mongress L50-50 rare @ Felwood 43.1,79.0
- chain: preQuestSingle=[3942] nextQuestInChain=4005

## 5156 Verifying the Corruption  [ql 54 req 48] xp=6800 
- start: Taronn Redfeather(npc 10921) @ Felwood 50.9,81.6
- end: Taronn Redfeather @ Felwood 50.9,81.6
- obj: Seek out and destroy 2 Entropic Beasts and 2 Entropic Horrors while exploring Shatter Scar Vale. After checking to see if the craters there are still filled with corrupt fel water, return to Taronn Re
  - kill: Entropic Beast L51-52 normal @ Felwood 42.5,40.3
  - kill: Entropic Horror L51-54 normal @ Felwood 42.5,40.3

## 5159 Cleansed Water Returns to Felwood  [ql 54 req 48] xp=2700 
- start: Islen Waterseer(npc 5901) @ The Barrens 65.8,43.8
- end: Greta Mosshoof @ Felwood 51.2,82.1
- obj: Take the Purified Moon Well Water to Greta Mosshoof in Felwood.
- chain: preQuestSingle=[5158] nextQuestInChain=5165

## 939 Flute of Xavaric  [ql 54 req 49] xp=5450 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Eridan Bluewind @ Felwood 51.4,81.5
- obj: Bring the Flute of Xavaric and 5 Jadefire Felbind samples to Eridan Bluewind in southern Felwood.
  - drop:Jadefire Felbind: Jadefire Satyr L49-50 normal @ Felwood 41.2,85.2
  - drop:Jadefire Felbind: Jadefire Rogue L50-51 normal @ Felwood 36.5,67.2
  - drop:Jadefire Felbind: Jadefire Trickster L52-53 normal @ Felwood 42.5,19.3
  - drop:Jadefire Felbind: Jadefire Betrayer L52-53 normal @ Felwood 41.8,18.6
  - drop:Jadefire Felbind: Jadefire Felsworn L50-51 normal @ Felwood 39.4,79.6
  - drop:Jadefire Felbind: Jadefire Shadowstalker L51-52 normal @ Felwood 35.7,67.6
  - drop:Jadefire Felbind: Jadefire Hellcaller L53-54 normal @ Felwood 40.9,21.9
- chain: nextQuestInChain=4441

## 4421 The Corruption of the Jadefire  [ql 54 req 49] xp=5450 
- start: Eridan Bluewind(npc 9116) @ Felwood 51.4,81.5
- end: Eridan Bluewind @ Felwood 51.4,81.5
- obj: Kill 11 Jadefire Felsworns, 9 Jadefire Shadowstalkers, 9 Jadefire Rogues, and Xavathras. Return to Eridan Bluewind in Felwood when the task has been completed.
  - kill: Jadefire Felsworn L50-51 normal @ Felwood 39.4,79.6
  - kill: Jadefire Shadowstalker L51-52 normal @ Felwood 35.7,67.6
  - kill: Jadefire Rogue L50-51 normal @ Felwood 36.5,67.2
  - kill: Xavathras L54-54 normal @ Felwood 32.2,67.1
- chain: nextQuestInChain=4906

## 4441 Felbound Ancients  [ql 54 req 49] xp=5450 
- start: Eridan Bluewind(npc 9116) @ Felwood 51.4,81.5
- end: Eridan Bluewind @ Felwood 51.4,81.5
- obj: Travel to Darnassus and use Eridan's Vial to collect a Vial of Blessed Water from the Temple of the Moon. Return to Eridan with the filled vial.
  - loot:Vial of Blessed Water: object Temple of the Moon Fountain @ Darnassus 39.2,85.6
- chain: preQuestSingle=[939] nextQuestInChain=4442

## 4442 Purified!  [ql 54 req 49] xp=5450 
- start: Eridan Bluewind(npc 9116) @ Felwood 51.4,81.5
- end: Eridan Bluewind @ Felwood 51.4,81.5
- obj: Speak to Eridan again in a moment.
- chain: preQuestSingle=[4441] nextQuestInChain=4261

## 4906 Further Corruption  [ql 54 req 49] xp=5450 
- start: Eridan Bluewind(npc 9116) @ Felwood 51.4,81.5
- end: Eridan Bluewind @ Felwood 51.4,81.5
- obj: Eridan Bluewind in Felwood wants you to kill 8 Jadefire Hellcallers, 8 Jadefire Betrayers, 8 Jadefire Tricksters, and Xavaric. Return to Eridan when the task is completed.
  - kill: Jadefire Hellcaller L53-54 normal @ Felwood 40.9,21.9
  - kill: Jadefire Betrayer L52-53 normal @ Felwood 41.8,18.6
  - kill: Jadefire Trickster L52-53 normal @ Felwood 42.5,19.3
  - kill: Xavaric L55-55 normal @ Felwood 39.1,22.4
- chain: preQuestSingle=[4421]

## 8461 Deadwood of the North  [ql 55 req 45] xp=5650 
- start: Nafien(npc 15395) @ Felwood 64.8,8.1
- end: Nafien @ Felwood 64.8,8.1
- obj: Nafien would like you to kill 6 Deadwood Den Watchers, 6 Deadwood Avengers, and 6 Deadwood Shamans. Return to him in northern Felwood near the entrance to Timbermaw Hold.
  - kill: Deadwood Den Watcher L53-54 normal @ Felwood 61.8,8.2
  - kill: Deadwood Avenger L54-55 normal @ Felwood 62.2,8.7
  - kill: Deadwood Shaman L53-54 normal @ Felwood 62.2,9.6
- chain: nextQuestInChain=8465

## 8462 Speak to Nafien  [ql 55 req 45] xp=560 
- start: Grazle(npc 11554) @ Felwood 50.9,85.0
- end: Nafien @ Felwood 64.8,8.1
- obj: Travel north along the main road in Felwood and speak with the furbolg named Nafien. He stands guard outside the entrance to Timbermaw Hold.
- chain: preQuestSingle=[8460]

## 8465 Speak to Salfa  [ql 55 req 45] xp=560 
- start: Nafien(npc 15395) @ Felwood 64.8,8.1
- end: Salfa @ Winterspring 27.7,34.5
- obj: Travel through Timbermaw Hold and exit into Winterspring. Speak with Salfa, who stands guard outside the entrance to Timbermaw Hold.
- chain: preQuestSingle=[8461]

## 8466 Feathers for Grazle  [ql 55 req 45] xp=560 REPEAT
- start: Grazle(npc 11554) @ Felwood 50.9,85.0
- end: Grazle @ Felwood 50.9,85.0
  - drop:Deadwood Headdress Feather: Deadwood Warrior L48-49 normal @ Felwood 48.4,91.4
  - drop:Deadwood Headdress Feather: Deadwood Gardener L48-49 normal @ Felwood 47.9,90.3
  - drop:Deadwood Headdress Feather: Deadwood Pathfinder L49-50 normal @ Felwood 47.5,90.7
  - drop:Deadwood Headdress Feather: Deadwood Den Watcher L53-54 normal @ Felwood 61.8,8.2
  - drop:Deadwood Headdress Feather: Deadwood Avenger L54-55 normal @ Felwood 62.2,8.7
  - drop:Deadwood Headdress Feather: Deadwood Shaman L53-54 normal @ Felwood 62.2,9.6
  - drop:Deadwood Headdress Feather: Chieftain Bloodmaw L56-56 normal @ Felwood 62.8,7.7
  - drop:Deadwood Headdress Feather: Overlord Ror L51-51 normal @ Felwood 48.2,94.3
- chain: preQuestSingle=[8460]

## 8467 Feathers for Nafien  [ql 55 req 45] xp=560 REPEAT
- start: Nafien(npc 15395) @ Felwood 64.8,8.1
- end: Nafien @ Felwood 64.8,8.1
  - drop:Deadwood Headdress Feather: Deadwood Warrior L48-49 normal @ Felwood 48.4,91.4
  - drop:Deadwood Headdress Feather: Deadwood Gardener L48-49 normal @ Felwood 47.9,90.3
  - drop:Deadwood Headdress Feather: Deadwood Pathfinder L49-50 normal @ Felwood 47.5,90.7
  - drop:Deadwood Headdress Feather: Deadwood Den Watcher L53-54 normal @ Felwood 61.8,8.2
  - drop:Deadwood Headdress Feather: Deadwood Avenger L54-55 normal @ Felwood 62.2,8.7
  - drop:Deadwood Headdress Feather: Deadwood Shaman L53-54 normal @ Felwood 62.2,9.6
  - drop:Deadwood Headdress Feather: Chieftain Bloodmaw L56-56 normal @ Felwood 62.8,7.7
  - drop:Deadwood Headdress Feather: Overlord Ror L51-51 normal @ Felwood 48.2,94.3
- chain: preQuestSingle=[8461]

## 8470 Deadwood Ritual Totem  [ql 55 req 45] xp=5650 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Kernda @ Felwood 65.5,3.5
- obj: Take the Deadwood Ritual Totem inside Timbermaw Hold and see if one of the furbolgs there will find a use for the item. The Timbermaw will not speak with you unless you are of Neutral reputation or gr

## 86814 Blackmaw Counter-Offensive  [ql 55 req 47] xp=7050 ELITE
- start: Gorn One Eye(npc 11555) @ Felwood 65.2,2.7
- end: Gatekeeper Rageroar @ Azshara 42.3,20.1
- obj: Plant the Timbermaw War Banner at the Legashi Stronghold in Azshara. Kill Prince Halanox, report your victory to Gatekeeper Rageroar at Ursolan.
  - kill: Prince Halanox L55-55 elite @ Azshara 67.0,18.9

## 87346 Chieftain Bloodmaw  [ql 55 req 47] xp=5650 
- start: Gorn One Eye(npc 11555) @ Felwood 65.2,2.7
- end: Gorn One Eye @ Felwood 65.2,2.7
- obj: Kill Chieftain Bloodmaw and bring his mace to Gorn One Eye in Timbermaw Hold.
  - drop:Bloodmaw's Basher: Chieftain Bloodmaw L56-56 normal @ Felwood 62.8,7.7

## 996 Corrupted Windblossom  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Windblossom(object 174602) @ Felwood 37.0,61.5
- end: Corrupted Windblossom @ Felwood 37.0,61.5

## 998 Corrupted Windblossom  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Windblossom(object 174603) @ Felwood 34.7,48.9
- end: Corrupted Windblossom @ Felwood 34.7,48.9

## 1514 Corrupted Windblossom  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Windblossom(object 174709) @ Felwood 57.5,20.0
- end: Corrupted Windblossom @ Felwood 57.5,20.0

## 2523 Corrupted Songflower  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Songflower(object 164886) @ Felwood 52.9,89.0
- end: Corrupted Songflower @ Felwood 52.9,89.0

## 2878 Corrupted Songflower  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Songflower(object 174594) @ Felwood 40.4,56.7
- end: Corrupted Songflower @ Felwood 40.4,56.7

## 3363 Corrupted Songflower  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Songflower(object 174595) @ Felwood 63.9,6.1
- end: Corrupted Songflower @ Felwood 63.9,6.1

## 4101 Cleansing Felwood  [ql 55 req 48] xp=5650 ELITE
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
- obj: Bring 15 Blood Amber to Arathandris Silversky in Felwood.
  - drop:Blood Amber: Warpwood Moss Flayer L52-53 normal @ Felwood 56.8,18.9
  - drop:Blood Amber: Warpwood Shredder L53-54 normal @ Felwood 58.3,20.0
  - drop:Blood Amber: Dessecus L56-56 rare-elite @ Felwood 57.8,22.3
- chain: nextQuestInChain=5882

## 4103 Salve via Hunting  [ql 55 req 48] xp=4200 REPEAT ELITE
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
  - drop:Corrupted Soul Shard: Cursed Ooze L49-50 normal @ Felwood 40.4,69.6
  - drop:Corrupted Soul Shard: Tainted Ooze L51-52 normal @ Felwood 40.5,51.7
  - drop:Corrupted Soul Shard: Vile Ooze L53-53 normal @ Felwood 37.0,48.1
  - drop:Corrupted Soul Shard: Ironbeak Owl L48-49 normal @ Felwood 47.7,81.0
  - drop:Corrupted Soul Shard: Ironbeak Screecher L52-53 normal @ Felwood 57.4,18.8
  - drop:Corrupted Soul Shard: Ironbeak Hunter L50-51 normal @ Felwood 43.0,45.6
  - drop:Corrupted Soul Shard: Warpwood Moss Flayer L52-53 normal @ Felwood 56.8,18.9
  - drop:Corrupted Soul Shard: Warpwood Shredder L53-54 normal @ Felwood 58.3,20.0
- chain: preQuestSingle=[5882]

## 4104 Salve via Mining  [ql 55 req 48] xp=4200 PROF REPEAT
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
  - loot:Tainted Vitriol: object Small Thorium Vein @ Burning Steppes 59.5,46.3
  - loot:Tainted Vitriol: object Gold Vein @ Arathi Highlands 52.6,55.9
  - loot:Tainted Vitriol: object Mithril Deposit @ Arathi Highlands 53.0,55.4
  - loot:Tainted Vitriol: object Truesilver Deposit @ Arathi Highlands 53.0,55.4
  - loot:Tainted Vitriol: object Ooze Covered Gold Vein @ Feralas 76.5,63.9
  - loot:Tainted Vitriol: object Ooze Covered Truesilver Deposit @ Silithus 44.1,20.9
- chain: preQuestSingle=[5883]

## 4105 Salve via Gathering  [ql 55 req 48] xp=4200 PROF REPEAT
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
  - loot:Fel Creep: object Arthas' Tears @ Western Plaguelands 46.9,59.7
  - loot:Fel Creep: object Gromsblood @ Felwood 45.0,46.3
  - loot:Fel Creep: object Plaguebloom @ Eastern Plaguelands 43.6,43.1
  - loot:Fel Creep: object Sungrass @ Felwood 50.1,52.1
  - loot:Fel Creep: object Gromsblood @ Felwood 48.1,46.6
  - loot:Fel Creep: object Golden Sansam @ Felwood 47.3,39.8
- chain: preQuestSingle=[5884]

## 4106 Salve via Skinning  [ql 55 req 48] xp=4200 PROF REPEAT
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
- chain: preQuestSingle=[5885]

## 4107 Salve via Disenchanting  [ql 55 req 48] xp=4200 PROF REPEAT
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
- chain: preQuestSingle=[5886]

## 4113 Corrupted Songflower  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Songflower(object 174596) @ Felwood 55.8,10.4
- end: Corrupted Songflower @ Felwood 55.8,10.4

## 4114 Corrupted Songflower  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Songflower(object 174597) @ Felwood 62.9,21.8
- end: Corrupted Songflower @ Felwood 62.9,21.8

## 4115 Corrupted Windblossom  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Windblossom(object 173327) @ Felwood 44.8,41.7
- end: Corrupted Windblossom @ Felwood 44.8,41.7

## 4116 Corrupted Songflower  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Songflower(object 174598) @ Felwood 50.6,13.9
- end: Corrupted Songflower @ Felwood 50.6,13.9

## 4117 Corrupted Whipper Root  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Whipper Root(object 164888) @ Felwood 45.2,21.6
- end: Corrupted Whipper Root @ Felwood 45.2,21.6

## 4118 Corrupted Songflower  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Songflower(object 174712) @ Felwood 56.0,10.7
- end: Corrupted Songflower @ Felwood 56.0,10.7

## 4119 Corrupted Night Dragon  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Night Dragon(object 164885) @ Felwood 52.5,86.1
- end: Corrupted Night Dragon @ Felwood 52.5,86.1

## 4221 Corrupted Windblossom  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Windblossom(object 174599) @ Felwood 55.2,23.5
- end: Corrupted Windblossom @ Felwood 55.2,23.5

## 4222 Corrupted Windblossom  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Windblossom(object 174600) @ Felwood 39.1,22.5
- end: Corrupted Windblossom @ Felwood 39.1,22.5

## 4343 Corrupted Windblossom  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Windblossom(object 164887) @ Felwood 50.0,80.0
- end: Corrupted Windblossom @ Felwood 50.0,80.0

## 4401 Corrupted Songflower  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Songflower(object 174713) @ Felwood 63.8,6.9
- end: Corrupted Songflower @ Felwood 63.8,6.9

## 4403 Corrupted Windblossom  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Windblossom(object 174601) @ Felwood 45.2,18.5
- end: Corrupted Windblossom @ Felwood 45.2,18.5

## 4443 Corrupted Whipper Root  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Whipper Root(object 173284) @ Felwood 50.6,18.3
- end: Corrupted Whipper Root @ Felwood 50.6,18.3

## 4444 Corrupted Whipper Root  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Whipper Root(object 174605) @ Felwood 49.4,12.2
- end: Corrupted Whipper Root @ Felwood 49.4,12.2

## 4445 Corrupted Whipper Root  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Whipper Root(object 174606) @ Felwood 40.6,20.4
- end: Corrupted Whipper Root @ Felwood 40.6,20.4

## 4446 Corrupted Whipper Root  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Whipper Root(object 174607) @ Felwood 50.6,18.2
- end: Corrupted Whipper Root @ Felwood 50.6,18.2

## 4447 Corrupted Night Dragon  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Night Dragon(object 173324) @ Felwood 49.0,87.5
- end: Corrupted Night Dragon @ Felwood 49.0,87.5

## 4448 Corrupted Night Dragon  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Night Dragon(object 174608) @ Felwood 42.9,14.0
- end: Corrupted Night Dragon @ Felwood 42.9,14.0

## 4461 Corrupted Whipper Root  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Whipper Root(object 174686) @ Felwood 49.6,12.1
- end: Corrupted Whipper Root @ Felwood 49.6,12.1

## 4462 Corrupted Night Dragon  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Night Dragon(object 174684) @ Felwood 35.2,59.1
- end: Corrupted Night Dragon @ Felwood 35.2,59.1

## 4464 Corrupted Songflower  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Songflower(object 171942) @ Felwood 48.5,76.7
- end: Corrupted Songflower @ Felwood 48.5,76.7

## 4465 Corrupted Songflower  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Songflower(object 171939) @ Felwood 46.2,85.5
- end: Corrupted Songflower @ Felwood 46.2,85.5

## 4466 Corrupted Windblossom  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Windblossom(object 174604) @ Felwood 44.8,41.6
- end: Corrupted Windblossom @ Felwood 44.8,41.6

## 4467 Corrupted Windblossom  [ql 55 req 48] xp=560 REPEAT
- start: Corrupted Windblossom(object 174708) @ Felwood 55.0,22.6
- end: Corrupted Windblossom @ Felwood 55.0,22.6

## 5165 Dousing the Flames of Protection  [ql 55 req 48] xp=5650 
- start: Greta Mosshoof(npc 10922) @ Felwood 51.2,82.1
- end: Greta Mosshoof @ Felwood 51.2,82.1
- obj: Using the Purified Moon Well Water, douse the flames of the four braziers of protection within Shadow Hold in Felwood, then return to Greta Mosshoof in the Emerald Sanctuary.
- chain: preQuestSingle=[5159] nextQuestInChain=5242

## 5882 Salve via Hunting  [ql 55 req 48] xp=4200 ELITE
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
  - drop:Corrupted Soul Shard: Cursed Ooze L49-50 normal @ Felwood 40.4,69.6
  - drop:Corrupted Soul Shard: Tainted Ooze L51-52 normal @ Felwood 40.5,51.7
  - drop:Corrupted Soul Shard: Vile Ooze L53-53 normal @ Felwood 37.0,48.1
  - drop:Corrupted Soul Shard: Ironbeak Owl L48-49 normal @ Felwood 47.7,81.0
  - drop:Corrupted Soul Shard: Ironbeak Screecher L52-53 normal @ Felwood 57.4,18.8
  - drop:Corrupted Soul Shard: Ironbeak Hunter L50-51 normal @ Felwood 43.0,45.6
  - drop:Corrupted Soul Shard: Warpwood Moss Flayer L52-53 normal @ Felwood 56.8,18.9
  - drop:Corrupted Soul Shard: Warpwood Shredder L53-54 normal @ Felwood 58.3,20.0
- chain: preQuestSingle=[4101] nextQuestInChain=4103

## 5883 Salve via Mining  [ql 55 req 48] xp=4200 PROF
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
  - loot:Tainted Vitriol: object Small Thorium Vein @ Burning Steppes 59.5,46.3
  - loot:Tainted Vitriol: object Gold Vein @ Arathi Highlands 52.6,55.9
  - loot:Tainted Vitriol: object Mithril Deposit @ Arathi Highlands 53.0,55.4
  - loot:Tainted Vitriol: object Truesilver Deposit @ Arathi Highlands 53.0,55.4
  - loot:Tainted Vitriol: object Ooze Covered Gold Vein @ Feralas 76.5,63.9
  - loot:Tainted Vitriol: object Ooze Covered Truesilver Deposit @ Silithus 44.1,20.9
- chain: preQuestSingle=[4101] nextQuestInChain=4104

## 5884 Salve via Gathering  [ql 55 req 48] xp=4200 PROF
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
  - loot:Fel Creep: object Arthas' Tears @ Western Plaguelands 46.9,59.7
  - loot:Fel Creep: object Gromsblood @ Felwood 45.0,46.3
  - loot:Fel Creep: object Plaguebloom @ Eastern Plaguelands 43.6,43.1
  - loot:Fel Creep: object Sungrass @ Felwood 50.1,52.1
  - loot:Fel Creep: object Gromsblood @ Felwood 48.1,46.6
  - loot:Fel Creep: object Golden Sansam @ Felwood 47.3,39.8
- chain: preQuestSingle=[4101] nextQuestInChain=4105

## 5885 Salve via Skinning  [ql 55 req 48] xp=4200 PROF
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
- chain: preQuestSingle=[4101] nextQuestInChain=4106

## 5886 Salve via Disenchanting  [ql 55 req 48] xp=4200 PROF
- start: Arathandris Silversky(npc 9528) @ Felwood 54.1,86.8
- end: Arathandris Silversky @ Felwood 54.1,86.8
- chain: preQuestSingle=[4101] nextQuestInChain=4107

## 86577 A Sampling of Putrescence  [ql 55 req 48] xp=5650 
- start: Kelek Skykeeper(npc 10920) @ Felwood 51.1,81.8
- end: Kelek Skykeeper @ Felwood 51.1,81.8
- obj: Bring 8 Putrescent Bear Organs and 10 Putrescent Wolf Organs to Kelek Skykeeper.
  - drop:Putrescent Bear Organs: Angerclaw Bear L47-48 normal @ Felwood 47.6,80.0
  - drop:Putrescent Bear Organs: Angerclaw Grizzly L51-52 normal @ Felwood 55.9,18.0
  - drop:Putrescent Bear Organs: Angerclaw Mauler L49-50 normal @ Felwood 42.1,48.1
  - drop:Putrescent Wolf Organs: Felpaw Wolf L47-48 normal @ Felwood 49.0,83.0
  - drop:Putrescent Wolf Organs: Felpaw Scavenger L49-50 normal @ Felwood 44.4,41.9
  - drop:Putrescent Wolf Organs: Felpaw Ravager L51-52 normal @ Felwood 57.2,19.9

## 86611 Stag Lord's Bauble  [ql 55 req 48] xp=2800 
- start: Statue of Malorne(object 661778) @ Felwood 42.1,47.3
- end: Golhine the Hooded @ Felwood 61.9,24.5
- obj: Take the Stag Lord's Bauble to someone in Talonbranch Glade who may know about it.
- chain: exclusiveTo=[86612]

## 5202 A Strange Red Key  [ql 55 req 49] xp=5650 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Captured Arko'narin @ Felwood 36.2,55.5
- obj: Search through Jaedenar to discover what the Blood Red Key is used for.
- chain: nextQuestInChain=5203

## 5203 Rescue From Jaedenar  [ql 55 req 49] xp=5650 
- start: Captured Arko'narin(npc 11016) @ Felwood 36.2,55.5
- end: Jessir Moonbow @ Felwood 51.4,82.0
- obj: Escort Arko'narin to where Lightforge and her equipment are being held, and then protect her as you escape Shadow Hold. Afterwards, seek out Jessir Moonbow in Felwood to let her know what's happened t
- chain: preQuestSingle=[5202] nextQuestInChain=5204

## 6031 Runecloth  [ql 55 req 50] xp=5650 
- start: Meilosh(npc 11557) @ Felwood 65.7,2.8
- end: Meilosh @ Felwood 65.7,2.8
- obj: Bring 30 Runecloth to Meilosh in Timbermaw Hold.
  - loot:Runecloth: object 181800 @ ?
  - loot:Runecloth: object 181802 @ ?
  - loot:Runecloth: object 181804 @ ?

## 6032 Sacred Cloth  [ql 55 req 50] xp=5650 PROF
- start: Meilosh(npc 11557) @ Felwood 65.7,2.8
- end: Meilosh @ Felwood 65.7,2.8
- obj: Bring 2 Mooncloth to Meilosh in Timbermaw Hold.

## 7602 Flawless Fel Essence  [ql 55 req 50] xp=5650 CLASS:256
- start: Impsy(npc 14470) @ Felwood 41.4,45.0
- end: Impsy @ Felwood 41.4,45.0
- obj: Impsy in Felwood has asked that you bring him three Flawless Fel Essences originating from three distinct locations.
- obj: 
  - drop:Flawless Fel Essence (Azshara): Legashi Satyr L51-52 normal @ Azshara 61.4,20.9
  - drop:Flawless Fel Essence (Azshara): Legashi Rogue L51-53 normal @ Azshara 61.1,20.5
  - drop:Flawless Fel Essence (Azshara): Legashi Hellcaller L52-53 normal @ Azshara 61.0,20.1
  - drop:Flawless Fel Essence (Azshara): Legashi Soulstealer L53-54 normal @ Azshara 65.5,18.3
  - drop:Flawless Fel Essence (Azshara): Legashi Hellraiser L53-54 normal @ Azshara 65.6,18.3
  - drop:Flawless Fel Essence (Azshara): Legashi Blackguard L53-54 normal @ Azshara 65.9,17.7
  - drop:Flawless Fel Essence (Azshara): ? LNone-None  @ ?
  - drop:Flawless Fel Essence (Jaedenar): Jaedenar Legionnaire L55-55 normal @ Felwood 37.6,50.2
- chain: preQuestSingle=[7601] nextQuestInChain=7603

## 7603 Kroshius' Infernal Core  [ql 55 req 50] xp=7050 CLASS:256 ELITE
- start: Impsy(npc 14470) @ Felwood 41.4,45.0
- end: Niby the Almighty @ Felwood 41.4,44.9
- obj: Search Shatter Scar Vale in Felwood for the remains of Kroshius. When you locate the remains, use the Fel Fire near them and await Kroshius' return. When the infernal has awoken, slay him and take fro
- obj: 
  - kill: Kroshius L55-55 elite @ Felwood 45.7,34.8
  - drop:Kroshius' Infernal Core: Kroshius L55-55 elite @ Felwood 45.7,34.8
- chain: preQuestSingle=[7602]

## 91952 The Source of the Corruption  [ql 55 req 55] xp=560 
- start: Greta Mosshoof(npc 10922) @ Felwood 51.2,82.1
- end: Ketharas @ Mount Hyjal 73.3,81.9
- obj: Find the hermit Ketharas on Mount Hyjal.

## 4261 Ancient Spirit  [ql 56 req 49] xp=7300 
- start: Arei(npc 9598) @ Felwood 49.6,29.6
- end: Kayneth Stillwind @ Ashenvale 85.2,44.7
- obj: Escort Arei to safety, then speak with Kayneth Stillwind in Forest Song, in eastern Ashenvale.
- chain: preQuestSingle=[4442]

## 8469 Beads for Salfa  [ql 56 req 50] xp=580 REPEAT ELITE
- start: Salfa(npc 11556) @ Winterspring 27.7,34.5
- end: Salfa @ Winterspring 27.7,34.5
  - drop:Winterfall Spirit Beads: Winterfall Ursa L57-58 normal @ Winterspring 66.8,38.0
  - drop:Winterfall Spirit Beads: Winterfall Shaman L56-57 normal @ Winterspring 68.0,37.3
  - drop:Winterfall Spirit Beads: Winterfall Den Watcher L55-56 normal @ Winterspring 58.1,35.9
  - drop:Winterfall Spirit Beads: Winterfall Totemic L54-55 normal @ Winterspring 36.2,40.4
  - drop:Winterfall Spirit Beads: Winterfall Pathfinder L53-54 normal @ Winterspring 36.5,39.6
  - drop:Winterfall Spirit Beads: High Chief Winterfall L59-59 elite @ Winterspring 69.6,38.3
  - drop:Winterfall Spirit Beads: Winterfall Runner L57-57 normal @ Winterspring 27.9,34.5
- chain: preQuestSingle=[8464]

## 5085 Mystery Goo  [ql 56 req 52] xp=4350 
- start: Deadwood Cauldron(object 176091) @ Felwood 60.2,5.8
- end: Donova Snowden @ Winterspring 31.3,45.2
- obj: Report back to Donova Snowden with your findings.
- chain: preQuestSingle=[5084] nextQuestInChain=5086

## 5249 To Winterspring!  [ql 56 req 53] xp=580 
- start: Ivy Leafrunner(npc 10924) @ Felwood 51.0,81.6
- end: Wynd Nightchaser @ Winterspring 52.0,30.4
- obj: Find Starfall Village in Winterspring and speak with Wynd Nightchaser.
- chain: nextQuestInChain=5244 exclusiveTo=[5250] breadcrumbForQuestId=5244

## 5204 Retribution of the Light  [ql 57 req 49] xp=4500 
- start: Jessir Moonbow(npc 11019) @ Felwood 51.4,82.0
- end: Remains of Trey Lightforge @ Felwood 38.5,50.4
- obj: Return to Jaedenar and kill the succubus Rakaiah before finding the Remains of Trey Lightforge.
  - kill: Rakaiah L56-56 normal @ Felwood 38.3,50.5
- chain: preQuestSingle=[5203] nextQuestInChain=5385

## 5385 The Remains of Trey Lightforge  [ql 57 req 49] xp=7550 
- start: Remains of Trey Lightforge(npc 11020) @ Felwood 38.5,50.4
- end: Jessir Moonbow @ Felwood 51.4,82.0
- obj: Return the Remains of Trey Lightforge to Jessir Moonbow in Felwood.
- chain: preQuestSingle=[5204]

## 5242 A Final Blow  [ql 58 req 48] xp=9300 
- start: Greta Mosshoof(npc 10922) @ Felwood 51.2,82.1
- end: Greta Mosshoof @ Felwood 51.2,82.1
- obj: Kill Moora and Salia, and bring Shadow Lord Fel'dan's Head to Greta Mosshoof in Felwood.
  - kill: Moora L52-52 normal @ Felwood 38.8,46.9
  - kill: Salia L54-54 normal @ Felwood 38.8,46.7
  - drop:Shadow Lord Fel'dan's Head: Shadow Lord Fel'dan L57-57 normal @ Felwood 38.8,46.8
- chain: preQuestSingle=[5165]

## 7624 Ulathek the Traitor  [ql 58 req 60] xp=6200 CLASS:256
- start: Lord Banehollow(npc 9516) @ Felwood 35.9,44.4
- end: Lord Banehollow @ Felwood 35.9,44.4
- obj: Confront Ulathek, then bring The Traitor's Heart to Lord Banehollow in Jaedenar.
  - drop:The Traitor's Heart: Ulathek L57-57 normal @ Felwood 40.8,48.4
- chain: preQuestSingle=[7623] nextQuestInChain=7625

## 8723 Nightwind the Elder  [ql 60 req 1] xp=None 
- start: Elder Nightwind(npc 15603) @ Felwood 37.6,53.0
- end: Elder Nightwind @ Felwood 37.6,53.0

## 84397 Northern Kalimdor - A Comprehensive Guide  [ql 60 req 1] xp=None 
- start: Jennea Cannon(npc 5497) @ Stormwind City 49.6,85.8; Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9; Book(object 463209) @ Felwood 65.2,3.3
- end: Jennea Cannon @ Stormwind City 49.6,85.8; Oran Snakewrithe @ Undercity 73.1,32.9
  - loot:Northern Kalimdor - A Comprehensive Guide: object Book @ Felwood 65.2,3.3

## 8481 The Root of All Evil  [ql 60 req 45] xp=6600 
- start: Gorn One Eye(npc 11555) @ Felwood 65.2,2.7
- end: Gorn One Eye @ Felwood 65.2,2.7
- obj: Plant the Demon Summoning Torch in the mouth of High Chief Winterfall's cave in the Winterfall furbolg village. Defeat the demon and retrieve the Essence of Xandivious for Gorn One Eye in Timbermaw Ho
  - loot:Essence of Xandivious: object 180671 @ ?

## 8484 The Brokering of Peace  [ql 60 req 45] xp=9950 
- start: Gorn One Eye(npc 11555) @ Felwood 65.2,2.7
- end: King Magni Bronzebeard @ Ironforge 39.1,56.2
- obj: Bring the Timbermaw Offering of Peace to King Magni Bronzebeard in Ironforge.
- chain: preQuestSingle=[8481]

## 7625 Xorothian Stardust  [ql 60 req 60] xp=6600 CLASS:256
- start: Lord Banehollow(npc 9516) @ Felwood 35.9,44.4
- end: Gorzeeki Wildeyes @ Burning Steppes 12.4,31.6
- obj: Purchase Xorothian Stardust from Ur'dan. Bring it to Gorzeeki Wildeyes in the Burning Steppes.
- chain: preQuestSingle=[7624]

## 7633 An Introduction  [ql 60 req 60] xp=None CLASS:4
- start: Vartrus the Ancient(npc 14524) @ Felwood 47.8,24.1
- end: Vartrus the Ancient @ Felwood 47.8,24.1
- chain: preQuestSingle=[7632]

## 7634 Ancient Sinew Wrapped Lamina  [ql 60 req 60] xp=9950 CLASS:4 ELITE
- start: Hastat the Ancient(npc 14526) @ Felwood 46.7,24.1
- end: Hastat the Ancient @ Felwood 46.7,24.1
- obj: Hastat the Ancient has asked that you bring him a Mature Blue Dragon Sinew. Should you find this sinew, return it to Hastat in Felwood.
  - drop:Mature Blue Dragon Sinew: Azuregos L63-63 boss @ Azshara 53.3,80.4
  - drop:Mature Blue Dragon Sinew: Cobalt Wyrmkin L55-56 elite @ Winterspring 57.0,51.3
  - drop:Mature Blue Dragon Sinew: Cobalt Scalebane L56-57 elite @ Winterspring 56.2,51.8
  - drop:Mature Blue Dragon Sinew: Cobalt Mageweaver L57-58 elite @ Winterspring 57.2,51.4
  - drop:Mature Blue Dragon Sinew: General Colbatann L57-57 rare-elite @ Winterspring 56.4,49.9
  - drop:Mature Blue Dragon Sinew: Manaclaw L58-58 elite @ Winterspring 53.2,54.2
  - drop:Mature Blue Dragon Sinew: Scryer L60-60 elite @ Winterspring 52.7,55.9
- chain: preQuestSingle=[7632]

## 7635 A Proper String  [ql 60 req 60] xp=9950 CLASS:4 ELITE
- start: Stoma the Ancient(npc 14525) @ Felwood 48.4,22.3
- end: Stoma the Ancient @ Felwood 48.4,22.3
- obj: Stoma the Ancient has asked that you bring him a Mature Black Dragon Sinew. Should you find this sinew, return it to Stoma in Felwood.
  - drop:Mature Black Dragon Sinew: Onyxia L63-63 boss @ ?
- chain: preQuestSingle=[7632]

## 7636 Stave of the Ancients  [ql 60 req 60] xp=9950 CLASS:4 ELITE
- start: Vartrus the Ancient(npc 14524) @ Felwood 47.8,24.1
- end: Vartrus the Ancient @ Felwood 47.8,24.1
- obj: You must find and destroy these four demonic corrupters:
- obj: 
  - drop:Simone's Head: Simone the Inconspicuous L60-60 elite @ Un Goro Crater 34.3,40.8
  - drop:Simone's Head: Simone the Seductress L60-60 elite @ ?
  - drop:Klinfran's Head: Klinfran the Crazed L60-60 elite @ ?
  - drop:Klinfran's Head: Franklin the Friendly L60-60 elite @ Burning Steppes 24.8,65.9
  - drop:Solenor's Head: Nelson the Nice L60-60 elite @ Silithus 24.7,76.0
  - drop:Solenor's Head: Solenor the Slayer L60-60 elite @ ?
  - drop:Artorius's Head: Artorius the Amiable L60-60 elite @ Winterspring 60.3,13.2
  - drop:Artorius's Head: Artorius the Doombringer L60-60 elite @ ?
- chain: preQuestSingle=[7632]
