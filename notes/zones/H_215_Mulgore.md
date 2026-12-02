# H quests: Mulgore (215) — 110 quests

## 3091 Simple Note  [ql 1 req 1] xp=40 CLASS:1 RACE:32
- start: Grull Hawkwind(npc 2980) @ Mulgore 44.5,77.5
- end: Harutt Thunderhorn @ Mulgore 43.8,76.7
- obj: Read the Simple Note and speak to Harutt Thunderhorn in Camp Narache.
- chain: preQuestSingle=[747]

## 3092 Etched Note  [ql 1 req 1] xp=40 CLASS:4 RACE:32
- start: Grull Hawkwind(npc 2980) @ Mulgore 44.5,77.5
- end: Lanka Farshot @ Mulgore 44.0,76.3
- obj: Read the Etched Note and speak to Lanka Farshot in Red Cloud Mesa.
- chain: preQuestSingle=[747]

## 3093 Rune-Inscribed Note  [ql 1 req 1] xp=40 CLASS:64 RACE:32
- start: Grull Hawkwind(npc 2980) @ Mulgore 44.5,77.5
- end: Meela Dawnstrider @ Mulgore 44.6,76.6
- obj: Read the Rune-Inscribed Note and speak to Meela Dawnstrider in Camp Narache.
- chain: preQuestSingle=[747]

## 3094 Verdant Note  [ql 1 req 1] xp=40 CLASS:1024 RACE:32
- start: Grull Hawkwind(npc 2980) @ Mulgore 44.5,77.5
- end: Gart Mistrunner @ Mulgore 44.6,76.5
- obj: Read the Verdant Note and speak to Gart Mistrunner in Camp Narache.
- chain: preQuestSingle=[747]

## 7662 New Kodo - Teal  [ql 1 req 60] xp=None REPEAT
- start: Harb Clawhoof(npc 3685) @ Mulgore 46.6,62.1
- end: Harb Clawhoof @ Mulgore 46.6,62.1

## 7663 New Kodo - Green  [ql 1 req 60] xp=None REPEAT
- start: Harb Clawhoof(npc 3685) @ Mulgore 46.6,62.1
- end: Harb Clawhoof @ Mulgore 46.6,62.1

## 747 The Hunt Begins  [ql 2 req 1] xp=170 
- start: Grull Hawkwind(npc 2980) @ Mulgore 44.5,77.5
- end: Grull Hawkwind @ Mulgore 44.5,77.5
- obj: Grull Hawkwind in Camp Narache wants you to bring him 7 Plainstrider Feathers and 7 pieces of Plainstrider Meat.
  - drop:Plainstrider Meat: Plainstrider L1-2 normal @ Mulgore 47.5,81.2
  - drop:Plainstrider Feather: Plainstrider L1-2 normal @ Mulgore 47.5,81.2

## 752 A Humble Task  [ql 2 req 1] xp=85 
- start: Chief Hawkwind(npc 2981) @ Mulgore 43.9,76.7
- end: Greatmother Hawkwind @ Mulgore 48.8,80.9
- obj: Chief Hawkwind wants you to search for his mother near the water well to the southeast of Camp Narache.
- chain: nextQuestInChain=753 breadcrumbForQuestId=753

## 750 The Hunt Continues  [ql 3 req 1] xp=250 
- start: Grull Hawkwind(npc 2980) @ Mulgore 44.5,77.5
- end: Grull Hawkwind @ Mulgore 44.5,77.5
- obj: Grull Hawkwind in Camp Narache wants you to bring him 10 Mountain Cougar Pelts.
  - drop:Mountain Cougar Pelt: Mountain Cougar L3-3 normal @ Mulgore 47.6,88.4
- chain: preQuestSingle=[747] nextQuestInChain=780

## 753 A Humble Task  [ql 3 req 1] xp=250 
- start: Greatmother Hawkwind(npc 2991) @ Mulgore 48.8,80.9
- end: Chief Hawkwind @ Mulgore 43.9,76.7
- obj: Take a Water Pitcher from the water well.
- obj: 
  - loot:Water Pitcher: object 337 @ ?
  - loot:Water Pitcher: object Water Pitcher @ Mulgore 49.0,81.2
- chain: nextQuestInChain=755 breadcrumbs=[752]

## 755 Rites of the Earthmother  [ql 3 req 1] xp=250 
- start: Chief Hawkwind(npc 2981) @ Mulgore 43.9,76.7
- end: Seer Graytongue @ Mulgore 42.5,90.1
- obj: Travel to Seer Graytongue who lives in the hills directly south of Camp Narache.
- chain: preQuestSingle=[753] nextQuestInChain=757

## 757 Rite of Strength  [ql 4 req 1] xp=445 
- start: Seer Graytongue(npc 2982) @ Mulgore 42.5,90.1
- end: Chief Hawkwind @ Mulgore 43.9,76.7
- obj: Kill Bristlebacks in Brambleblade Ravine and bring 12 Bristleback Belts to Chief Hawkwind in Camp Narache.
  - drop:Bristleback Belt: Bristleback Quilboar L3-4 normal @ Mulgore 58.4,79.6
  - drop:Bristleback Belt: Bristleback Shaman L3-4 normal @ Mulgore 59.4,78.0
- chain: preQuestSingle=[755] nextQuestInChain=763

## 780 The Battleboars  [ql 4 req 1] xp=445 
- start: Grull Hawkwind(npc 2980) @ Mulgore 44.5,77.5
- end: Grull Hawkwind @ Mulgore 44.5,77.5
- obj: Grull Hawkwind in Camp Narache wants you to kill Battleboars and bring back 8 Battleboar Snouts and 8 Battleboar Flanks.
  - drop:Battleboar Snout: Bristleback Battleboar L4-5 normal @ Mulgore 59.1,79.5
  - drop:Battleboar Snout: Battleboar L3-4 normal @ Mulgore 53.5,82.6
  - drop:Battleboar Flank: Bristleback Battleboar L4-5 normal @ Mulgore 59.1,79.5
  - drop:Battleboar Flank: Battleboar L3-4 normal @ Mulgore 53.5,82.6
- chain: preQuestSingle=[750]

## 95805 Grace of An'she and Mu'sha  [ql 4 req 1] xp=355 RACE:48
- start: Seer Graytongue(npc 2982) @ Mulgore 42.5,90.1
- end: Ritual Fire @ Mulgore 56.6,88.7
- obj: Carry the Smoldering Incense to the shrine of An'she and Mu'sha in the southeastern hills before the incense burns to ash in ten minutes!
- chain: preQuestSingle=[755]

## 1462 Earth Sapta  [ql 4 req 4] xp=None CLASS:64 REPEAT
- start: Seer Ravenfeather(npc 5888) @ Mulgore 44.4,76.8
- end: Seer Ravenfeather @ Mulgore 44.4,76.8
- chain: preQuestSingle=[1520]

## 1519 Call of Earth  [ql 4 req 4] xp=270 CLASS:64
- start: Seer Ravenfeather(npc 5888) @ Mulgore 44.4,76.8
- end: Seer Ravenfeather @ Mulgore 44.4,76.8
- obj: Bring 2 applications of Ritual Salve to Seer Ravenfeather in Camp Narache.
  - drop:Ritual Salve: Bristleback Shaman L3-4 normal @ Mulgore 59.4,78.0
- chain: nextQuestInChain=1520 exclusiveTo=[1516, 92466]

## 1520 Call of Earth  [ql 4 req 4] xp=180 CLASS:64
- start: Seer Ravenfeather(npc 5888) @ Mulgore 44.4,76.8
- end: Minor Manifestation of Earth @ Dun Morogh 24.8,61.9
- obj: Find Kodo Rock and drink the Earth Sapta.
- chain: preQuestSingle=[1516, 1519, 92466, 94373] nextQuestInChain=1521 exclusiveTo=[1517, 92467, 94374]

## 763 Rites of the Earthmother  [ql 5 req 1] xp=335 
- start: Chief Hawkwind(npc 2981) @ Mulgore 43.9,76.7
- end: Baine Bloodhoof @ Mulgore 46.7,63.4
- obj: Take the Totem of Hawkwind to Baine Bloodhoof in Bloodhoof Village. Follow the road out of Camp Narache.
- chain: preQuestSingle=[757] nextQuestInChain=767 breadcrumbForQuestId=767

## 1656 A Task Unfinished  [ql 5 req 1] xp=110 
- start: Antur Fallow(npc 6775) @ Mulgore 39.2,81.2
- end: Innkeeper Kauth @ Mulgore 45.9,64.2
- obj: Bring the Bundle of Furs to Innkeeper Kauth in Bloodhoof Village.

## 3376 Break Sharptusk!  [ql 5 req 3] xp=670 
- start: Brave Windfeather(npc 3209) @ Mulgore 44.2,77.0
- end: Brave Windfeather @ Mulgore 44.2,77.0
- obj: Bring the head of Chief Sharptusk Thornmantle to Brave Windfeather in Red Cloud Mesa.
  - drop:Chief Sharptusk Thornmantle's Head: Chief Sharptusk Thornmantle L5-5 normal @ Mulgore 61.0,78.0

## 748 Poison Water  [ql 5 req 4] xp=450 RACE:32
- start: Mull Thunderhorn(npc 2948) @ Mulgore 47.5,63.6
- end: Mull Thunderhorn @ Mulgore 47.5,63.6
- obj: Bring 6 Prairie Wolf Paws and 4 Plainstrider Talons to Mull Thunderhorn in Bloodhoof.
  - drop:Prairie Wolf Paw: Prairie Wolf L5-6 normal @ Mulgore 41.5,67.3
  - drop:Prairie Wolf Paw: Prairie Stalker L7-8 normal @ Mulgore 48.3,52.5
  - drop:Prairie Wolf Paw: Prairie Wolf Alpha L9-10 normal @ Mulgore 52.9,43.8
  - drop:Prairie Wolf Paw: Chakuyak L5-6 normal @ Mulgore 39.5,66.2
  - drop:Plainstrider Talon: Plainstrider L1-2 normal @ Mulgore 47.5,81.2
  - drop:Plainstrider Talon: Adult Plainstrider L6-8 normal @ Mulgore 43.3,60.7
  - drop:Plainstrider Talon: Elder Plainstrider L8-9 normal @ Mulgore 49.4,37.1
  - drop:Plainstrider Talon: Mazzranache L9-9 rare @ Mulgore 49.1,48.7
- chain: nextQuestInChain=754

## 96130 Chakuyak  [ql 5 req 4] xp=335 
- start: Yaw Sharpmane(npc 3065) @ Mulgore 46.9,59.6
- end: Yaw Sharpmane @ Mulgore 46.9,59.6
- obj: Defeat Chakuyak and bring back her pelt.
  - drop:Chakuyak's Pelt: Chakuyak L5-6 normal @ Mulgore 39.5,66.2
- chain: preQuestSingle=[757]

## 767 Rite of Vision  [ql 6 req 3] xp=55 
- start: Baine Bloodhoof(npc 2993) @ Mulgore 46.7,63.4
- end: Zarlman Two-Moons @ Mulgore 46.9,61.2
- obj: Speak with Zarlman Two-Moons in Bloodhoof Village.
- chain: nextQuestInChain=771 breadcrumbs=[763]

## 754 Winterhoof Cleansing  [ql 6 req 4] xp=540 RACE:32
- start: Mull Thunderhorn(npc 2948) @ Mulgore 47.5,63.6
- end: Mull Thunderhorn @ Mulgore 47.5,63.6
- obj: Use the Winterhoof Cleansing Totem at the Winterhoof Water Well, then return to Mull Thunderhorn.
- chain: preQuestSingle=[748] nextQuestInChain=756

## 761 Swoop Hunting  [ql 6 req 4] xp=680 
- start: Harken Windtotem(npc 2947) @ Mulgore 47.7,62.7
- end: Harken Windtotem @ Mulgore 47.7,62.7
- obj: Bring 8 Trophy Swoop Quills to Harken Windtotem in Bloodhoof Village.
  - drop:Trophy Swoop Quill: Wiry Swoop L5-7 normal @ Mulgore 41.5,67.0
  - drop:Trophy Swoop Quill: Swoop L7-9 normal @ Mulgore 47.9,51.1
  - drop:Trophy Swoop Quill: Taloned Swoop L8-10 normal @ Mulgore 50.9,33.9

## 96605 The Great Outdoors  [ql 6 req 4] xp=405 
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Kaga Wildhoof @ Mulgore 46.1,67.4
- obj: Sit near Kaga's Basic Campfire and wait until you receive the Boosted Rest buff.
- chain: exclusiveTo=[95998, 96101, 96604, 96606, 96607, 96608] breadcrumbs=[96659]

## 96659 The Adventurer  [ql 6 req 4] xp=405 
- start: Chief Hawkwind(npc 2981) @ Mulgore 43.9,76.7
- end: Kaga Wildhoof @ Mulgore 46.1,67.4
- obj: Deliver the Supply Bundle to Kaga Wildhoof near Bloodhoof Village.
- chain: preQuestSingle=[757] nextQuestInChain=96605 exclusiveTo=[96627, 96628, 96630, 96638, 96652, 96656] breadcrumbForQuestId=96605

## 96661 Camping 101: Cooking  [ql 6 req 4] xp=270 
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Pyall Silentstride @ Mulgore 44.9,61.7
- obj: Speak with Pyall Silentstride in Bloodhoof Village to learn to become a cook.
  - kill: Pyall Silentstride L12-12 normal @ Mulgore 44.9,61.7
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96626, 96629, 96634, 96646, 96655, 96658]

## 97927 Camping 101: Alchemy  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Kray @ Thunder Bluff 46.7,34.4
- obj: Speak with Kray in Thunder Bluff to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Kray L25-25 normal @ Thunder Bluff 46.7,34.4
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96045, 97899, 97915, 97938, 97951, 97963]

## 97928 Camping 101: Blacksmithing  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Thrag Stonehoof @ Thunder Bluff 39.4,56.7
- obj: Speak with Thrag Stonehoof in Thunder Bluff to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Thrag Stonehoof L24-24 normal @ Thunder Bluff 39.4,56.7
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96044, 97900, 97916, 97939, 97952, 97964]

## 97929 Camping 101: Enchanting  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Mot Dawnstrider @ Thunder Bluff 44.6,38.5
- obj: Speak with Mot Dawnstrider in Thunder Bluff to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Mot Dawnstrider L21-21 normal @ Thunder Bluff 44.6,38.5
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96059, 97901, 97917, 97940, 97953, 98284, 98286]

## 97930 Camping 101: Engineering  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Twizwick Sprocketgrind @ Mulgore 58.6,39.4
- obj: Speak with Twizwick Sprocketgrind in the Venture Co. Mine in Mulgore to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Twizwick Sprocketgrind L25-25 normal @ Mulgore 58.6,39.4
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96058, 97902, 97918, 97941, 97954, 98285, 98287]

## 97931 Camping 101: First Aid  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Vira Younghoof @ Mulgore 46.1,64.0
- obj: Speak with Vira Younghoof in Bloodhoof Village to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Vira Younghoof L13-13 normal @ Mulgore 46.1,64.0
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96047, 97903, 97919, 97942, 97955, 97965]

## 97932 Camping 101: Fishing  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Uthan Stillwater @ Mulgore 44.2,63.8
- obj: Speak with Uthan Stillwater in Bloodhoof Village to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Uthan Stillwater L14-14 normal @ Mulgore 44.2,63.8
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96050, 97904, 97920, 97943, 97956, 97967]

## 97933 Camping 101: Herbalism  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Komin Winterhoof @ Thunder Bluff 50.0,40.4
- obj: Speak with Komin Winterhoof in Thunder Bluff to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Komin Winterhoof L35-35 normal @ Thunder Bluff 50.0,40.4
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96055, 97905, 97921, 97944, 97957, 97968]

## 97934 Camping 101: Leatherworking  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Chaw Stronghide @ Mulgore 44.9,61.5
- obj: Speak with Chaw Stronghide in Bloodhoof Village to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Chaw Stronghide L23-23 normal @ Mulgore 44.9,61.5
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96031, 97906, 97922, 97946, 97958, 97969]

## 97935 Camping 101: Mining  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Brek Stonehoof @ Thunder Bluff 34.4,57.9
- obj: Speak with Brek Stonehoof in Thunder Bluff to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Brek Stonehoof L35-35 normal @ Thunder Bluff 34.4,57.9
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96046, 97907, 97923, 97948, 97959, 97970]

## 97936 Camping 101: Skinning  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Yonn Deepcut @ Mulgore 45.0,61.4
- obj: Speak with Yonn Deepcut in Bloodhoof Village to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Yonn Deepcut L8-8 normal @ Mulgore 45.0,61.4
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96056, 97908, 97924, 97949, 97960, 97971]

## 97937 Camping 101: Tailoring  [ql 6 req 4] xp=270 PROF
- start: Kaga Wildhoof(npc 265810) @ Mulgore 46.1,67.4
- end: Vhan @ Thunder Bluff 44.3,44.3
- obj: Speak with Vhan in Thunder Bluff to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Vhan L26-26 normal @ Thunder Bluff 44.3,44.3
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96057, 96102, 97925, 97950, 97961, 97972, 97973]

## 99108 Sparring Match  [ql 6 req 4] xp=270 
- start: Krang Stonehoof(npc 3063) @ Mulgore 48.4,63.7
- end: Krang Stonehoof @ Mulgore 48.4,63.7
- obj: Defeat 3 other players in duels or Novice Warriors for Tang Stonehoof.
  - kill: Novice Warrior L5-5 normal @ Mulgore 48.7,63.7

## 771 Rite of Vision  [ql 7 req 3] xp=630 ELITE
- start: Zarlman Two-Moons(npc 3054) @ Mulgore 46.9,61.2
- end: Zarlman Two-Moons @ Mulgore 46.9,61.2
- obj: Collect 2 Well Stones and 2 Ambercorn and bring them back to Zarlman Two-Moons in Bloodhoof Village.
  - drop:Well Stone: Razorlash L48-48 elite @ ?
  - loot:Well Stone: object Well Stone @ Mulgore 46.9,52.7
  - loot:Ambercorn: object Ambercorn @ Mulgore 47.7,57.9
- chain: preQuestSingle=[767] nextQuestInChain=772

## 772 Rite of Vision  [ql 7 req 3] xp=475 
- start: Zarlman Two-Moons(npc 3054) @ Mulgore 46.9,61.2
- end: Seer Wiserunner @ Mulgore 34.3,43.3
- obj: Consume the Water of the Seers in front of the tribal fire in Bloodhoof Village and follow the vision once it appears.
- chain: preQuestSingle=[771] nextQuestInChain=773

## 756 Thunderhorn Totem  [ql 7 req 4] xp=630 RACE:32
- start: Mull Thunderhorn(npc 2948) @ Mulgore 47.5,63.6
- end: Mull Thunderhorn @ Mulgore 47.5,63.6
- obj: Bring 6 Stalker Claws and 6 Cougar Claws to Mull Thunderhorn.
  - drop:Stalker Claws: Prairie Stalker L7-8 normal @ Mulgore 48.3,52.5
  - drop:Cougar Claws: Flatland Cougar L7-8 normal @ Mulgore 47.7,49.0
- chain: preQuestSingle=[754] nextQuestInChain=758

## 99411 Kyle's Gone Missing!  [ql 7 req 5] xp=630 
- start: Ahab Wheathoof(npc 277182) @ Mulgore 47.3,57.6
- end: Ahab Wheathoof @ Mulgore 47.3,57.6
- obj: Ahab Wheathoof at Bloodhoof Village in Mulgore wants you to feed his prized puppy, Kyle the Frenzied.
- obj: 
  - kill: Kyle the Frenzied L12-12 normal @ Mulgore 46.3,62.3

## 745 Sharing the Land  [ql 8 req 1] xp=700 
- start: Baine Bloodhoof(npc 2993) @ Mulgore 46.7,63.4
- end: Baine Bloodhoof @ Mulgore 46.7,63.4
- obj: Kill 10 Palemane Tanners, 8 Palemane Skinners, and 5 Palemane Poachers, then return to Baine Bloodhoof in Bloodhoof Village.
  - kill: Palemane Tanner L5-6 normal @ Mulgore 42.3,68.9
  - kill: Palemane Skinner L6-7 normal @ Mulgore 41.1,68.7
  - kill: Palemane Poacher L7-8 normal @ Mulgore 39.8,67.8

## 98430 The Longwalkers  [ql 8 req 1] xp=700 
- start: Perith Stormhoof(npc 272203) @ Mulgore 33.1,65.9
- end: Cairne Bloodhoof @ Thunder Bluff 60.3,51.7
- obj: Help Perith Stormhoof escape Palemane Rock, and report his safety to Cairne Bloodhoof in Thunder Bluff.

## 758 Thunderhorn Cleansing  [ql 8 req 4] xp=700 RACE:32
- start: Mull Thunderhorn(npc 2948) @ Mulgore 47.5,63.6
- end: Mull Thunderhorn @ Mulgore 47.5,63.6
- obj: Use the Thunderhorn Cleansing Totem at the Thunderhorn Water Well, then return to Mull.
- chain: preQuestSingle=[756] nextQuestInChain=759

## 743 Dangers of the Windfury  [ql 8 req 5] xp=700 
- start: Ruul Eagletalon(npc 2985) @ Mulgore 46.5,64.9
- end: Ruul Eagletalon @ Mulgore 46.5,64.9
- obj: Bring 8 Windfury Talons to Ruul Eagletalon in Bloodhoof Village.
  - drop:Windfury Talon: Windfury Harpy L7-8 normal @ Mulgore 51.2,63.1
  - drop:Windfury Talon: Windfury Wind Witch L8-9 normal @ Mulgore 49.2,60.8

## 749 The Ravaged Caravan  [ql 8 req 5] xp=530 
- start: Morin Cloudstalker(npc 2988) @ Mulgore 54.8,64.3
- end: Sealed Supply Crate @ Mulgore 51.9,53.4
- obj: Morin Cloudstalker wants you to examine the contents of a supply crate at the Ravaged Caravan.
- chain: nextQuestInChain=751

## 751 The Ravaged Caravan  [ql 8 req 5] xp=530 
- start: Sealed Supply Crate(object 2908) @ Mulgore 51.9,53.4
- end: Morin Cloudstalker @ Mulgore 54.8,64.3
- obj: Return the Venture Co. Documents to Morin Cloudstalker near Bloodhoof Village.
- chain: preQuestSingle=[749]

## 766 Mazzranache  [ql 8 req 5] xp=700 
- start: Maur Raincaller(npc 3055) @ Mulgore 46.2,60.8
- end: Maur Raincaller @ Mulgore 46.2,60.8
- obj: Bring a Prairie Wolf Heart, Flatland Cougar Femur, Plainstrider Scale and Swoop Gizzard to Maur Raincaller at Bloodhoof Village.
  - drop:Prairie Wolf Heart: Prairie Wolf L5-6 normal @ Mulgore 41.5,67.3
  - drop:Prairie Wolf Heart: Prairie Stalker L7-8 normal @ Mulgore 48.3,52.5
  - drop:Prairie Wolf Heart: Prairie Wolf Alpha L9-10 normal @ Mulgore 52.9,43.8
  - drop:Prairie Wolf Heart: Chakuyak L5-6 normal @ Mulgore 39.5,66.2
  - drop:Flatland Cougar Femur: Flatland Cougar L7-8 normal @ Mulgore 47.7,49.0
  - drop:Plainstrider Scale: Adult Plainstrider L6-8 normal @ Mulgore 43.3,60.7
  - drop:Plainstrider Scale: Elder Plainstrider L8-9 normal @ Mulgore 49.4,37.1
  - drop:Plainstrider Scale: Mazzranache L9-9 rare @ Mulgore 49.1,48.7

## 746 Dwarven Digging  [ql 8 req 6] xp=700 
- start: Baine Bloodhoof(npc 2993) @ Mulgore 46.7,63.4
- end: Baine Bloodhoof @ Mulgore 46.7,63.4
- obj: Collect 5 Prospector's Picks.
- obj: 
  - loot:Broken Tools: object Forge @ Mulgore 33.1,54.8

## 99079 Longwalker Malah  [ql 9 req 4] xp=80 
- start: Brave Wildrunner(npc 3222) @ Mulgore 46.7,63.8
- end: Malah Longwind @ Mulgore 57.6,63.2
- obj: Find Longwalker Malah Longwind east of Bloodhoof Village, near the edge of Mulgore.
- chain: nextQuestInChain=99081

## 99081 Grim Tidings  [ql 9 req 4] xp=80 
- start: Malah Longwind(npc 275789) @ Mulgore 57.6,63.2
- end: Brave Wildrunner @ Mulgore 46.7,63.8
- obj: Bring Longwalker Malah's Report to Brave Wildrunner in Bloodhoof Village.
- chain: preQuestSingle=[99079] nextQuestInChain=99101

## 99101 Our Ancient Enemy  [ql 9 req 4] xp=80 RACE:48
- start: Brave Wildrunner(npc 3222) @ Mulgore 46.7,63.8
- end: Baine Bloodhoof @ Mulgore 46.7,63.4
- obj: Bring Longwalker Malah's Report to Baine Bloodhoof.
- chain: preQuestSingle=[99081] nextQuestInChain=99080

## 773 Rite of Wisdom  [ql 10 req 3] xp=840 
- start: Seer Wiserunner(npc 2984) @ Mulgore 34.3,43.3
- end: Ancestral Spirit @ Mulgore 58.3,30.7
- obj: Travel to Red Rocks east of Thunder Bluff and speak with the Ancestral Spirit.
- chain: preQuestSingle=[772] nextQuestInChain=775

## 775 Journey into Thunder Bluff  [ql 10 req 3] xp=420 
- start: Ancestral Spirit(npc 2994) @ Mulgore 58.3,30.7
- end: Cairne Bloodhoof @ Thunder Bluff 60.3,51.7
- obj: Speak with Cairne Bloodhoof in Thunder Bluff.
- chain: preQuestSingle=[773] nextQuestInChain=776

## 759 Wildmane Totem  [ql 10 req 4] xp=840 RACE:32
- start: Mull Thunderhorn(npc 2948) @ Mulgore 47.5,63.6
- end: Mull Thunderhorn @ Mulgore 47.5,63.6
- obj: Bring 8 Prairie Alpha Teeth to Mull Thunderhorn in Bloodhoof Village.
  - drop:Prairie Alpha Tooth: Prairie Wolf Alpha L9-10 normal @ Mulgore 52.9,43.8
- chain: preQuestSingle=[758] nextQuestInChain=760

## 760 Wildmane Cleansing  [ql 10 req 4] xp=1050 RACE:32
- start: Mull Thunderhorn(npc 2948) @ Mulgore 47.5,63.6
- end: Mull Thunderhorn @ Mulgore 47.5,63.6
- obj: Use the Wildmane Cleansing Totem at the Wildmane Water Well, then return to Mull Thunderhorn.
- chain: preQuestSingle=[759] nextQuestInChain=98435

## 76156 Stalk With The Earthmother  [ql 10 req 4] xp=630 RACE:32
- start: Boarton Shadetotem(npc 205729) @ Thunder Bluff 39.4,65.8
- end: Boarton Shadetotem @ Thunder Bluff 39.4,65.8
- obj: Sneak into the Venture Company mine southeast of Thunder Bluff and collect 5 Seaforium Mining Charges from carts of blasting supplies, then return them to Boarton Shadetotem in Thunder Bluff.
  - loot:Seaforium Mining Charge: object Blasting Supplies @ Mulgore 58.9,48.2
- chain: nextQuestInChain=76160

## 98435 Thunderhorn's Report  [ql 10 req 4] xp=85 
- start: Mull Thunderhorn(npc 2948) @ Mulgore 47.5,63.6
- end: Arch Druid Hamuul Runetotem @ Thunder Bluff 78.6,28.6
- obj: Bring Thunderhorn's Report to Arch Druid Hamuul Runetotem in Thunder Bluff.
- chain: preQuestSingle=[760]

## 764 The Venture Co.  [ql 10 req 5] xp=630 
- start: Morin Cloudstalker(npc 2988) @ Mulgore 54.8,64.3
- end: Morin Cloudstalker @ Mulgore 54.8,64.3
- obj: Kill 14 Venture Co. Workers and 6 Venture Co. Supervisors for Morin Cloudstalker at Bloodhoof Village.
  - kill: Venture Co. Worker L8-9 normal @ Mulgore 57.7,45.8
  - kill: Venture Co. Supervisor L9-10 normal @ Mulgore 57.8,45.7
- chain: preQuestSingle=[751]

## 98424 Fizsprocket's Notes  [ql 10 req 5] xp=840 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Morin Cloudstalker @ Mulgore 54.8,64.3
- obj: Collect the rest of Supervisor Fizsprocket's pages inside The Venture Co. Mine and bring them to Morin Cloudstalker near Bloodhoof Village.
  - loot:Shredder Operation Instructions: object Shredder Operation Instructions @ Mulgore 58.6,47.3
  - loot:Barrens Operations Best Practices: object Barrens Operations Best Practices @ Mulgore 61.7,47.3
  - loot:One "Gerenzo", of Stonetalon: object One "Gerenzo", of Stonetalon @ Mulgore 59.0,46.4
- chain: nextQuestInChain=98427

## 833 A Sacred Burial  [ql 10 req 7] xp=630 
- start: Lorekeeper Raintotem(npc 3233) @ Mulgore 57.0,34.5
- end: Lorekeeper Raintotem @ Mulgore 57.0,34.5
- obj: Lorekeeper Raintotem wants you to kill 8 Bristleback Interlopers at Red Rocks.
  - kill: Bristleback Interloper L9-10 normal @ Mulgore 58.1,30.8

## 861 The Hunter's Way  [ql 10 req 10] xp=840 
- start: Skorn Whitecloud(npc 3052) @ Mulgore 46.0,63.4
- end: Melor Stonehoof @ Thunder Bluff 61.5,80.9
- obj: Bring 4 Flatland Prowler Claws to Melor Stonehoof in Thunder Bluff.
  - drop:Flatland Prowler Claw: Flatland Prowler L9-9 normal @ Mulgore 48.6,29.0
- chain: nextQuestInChain=860 exclusiveTo=[844]

## 1505 Veteran Uzzek  [ql 10 req 10] xp=85 CLASS:1
- start: Torm Ragetotem(npc 3041) @ Thunder Bluff 57.2,87.4; Krang Stonehoof(npc 3063) @ Mulgore 48.4,63.7; Tarshaw Jaggedscar(npc 3169) @ Durotar 54.2,42.5; Sorek(npc 3354) @ Orgrimmar 80.4,32.4
- end: Uzzek @ The Barrens 61.4,21.1
- obj: Speak with Uzzek at Far Watch Post.
- chain: nextQuestInChain=1498 exclusiveTo=[1819] breadcrumbForQuestId=1498

## 2984 Call of Fire  [ql 10 req 10] xp=420 CLASS:64
- start: Narm Skychaser(npc 3066) @ Mulgore 47.4,62.5
- end: Kranal Fiss @ The Barrens 56.0,19.9
- obj: Find Kranal Fiss in the Barrens.
- chain: nextQuestInChain=1524 exclusiveTo=[1522, 1523, 2983] breadcrumbForQuestId=1524

## 5655 Hex of Weakness  [ql 10 req 10] xp=210 CLASS:16 RACE:128
- start: Var'jun(npc 11407) @ Mulgore 46.2,62.3
- end: Ur'kyo @ Orgrimmar 35.6,87.8
- obj: Speak to Ur'kyo in Orgrimmar.
- chain: exclusiveTo=[5652, 5654, 5656, 5657]

## 5661 Touch of Weakness  [ql 10 req 10] xp=210 CLASS:16 RACE:16
- start: Var'jun(npc 11407) @ Mulgore 46.2,62.3
- end: Aelthalyste @ Undercity 49.3,17.1
- obj: Speak to Aelthalyste in the Undercity.
- chain: exclusiveTo=[5658, 5660, 5662, 5663]

## 5928 Heeding the Call  [ql 10 req 10] xp=85 CLASS:1024 RACE:32
- start: Gennia Runetotem(npc 3064) @ Mulgore 47.5,63.0
- end: Turak Runetotem @ Thunder Bluff 76.5,27.2
- obj: Speak with Turak Runetotem on the Elder Rise of Thunder Bluff.
- chain: nextQuestInChain=5922 exclusiveTo=[5926, 5927] breadcrumbForQuestId=5922

## 6061 Taming the Beast  [ql 10 req 10] xp=840 CLASS:4 RACE:32
- start: Yaw Sharpmane(npc 3065) @ Mulgore 46.9,59.6
- end: Yaw Sharpmane @ Mulgore 46.9,59.6
- obj: Use the Taming Rod to tame an Adult Plainstrider. Practice your skills, then return the Taming Rod to Yaw Sharpmane in Bloodhoof Village.
  - kill: Adult Plainstrider L6-8 normal @ Mulgore 43.3,60.7
- chain: nextQuestInChain=6087 breadcrumbs=[6065, 6066, 6067]

## 6087 Taming the Beast  [ql 10 req 10] xp=840 CLASS:4 RACE:32
- start: Yaw Sharpmane(npc 3065) @ Mulgore 46.9,59.6
- end: Yaw Sharpmane @ Mulgore 46.9,59.6
- obj: Use the Taming Rod to tame a Prairie Stalker. Practice your skills, then return the Taming Rod to Yaw Sharpmane in Bloodhoof Village.
  - kill: Prairie Stalker L7-8 normal @ Mulgore 48.3,52.5
- chain: preQuestSingle=[6061] nextQuestInChain=6088

## 6088 Taming the Beast  [ql 10 req 10] xp=840 CLASS:4 RACE:32
- start: Yaw Sharpmane(npc 3065) @ Mulgore 46.9,59.6
- end: Yaw Sharpmane @ Mulgore 46.9,59.6
- obj: Use the Taming Rod to tame a Swoop. Practice your skills, then return the Taming Rod to Yaw Sharpmane in Bloodhoof Village.
  - kill: Swoop L7-9 normal @ Mulgore 47.9,51.1
- chain: preQuestSingle=[6087] nextQuestInChain=6089

## 6089 Training the Beast  [ql 10 req 10] xp=420 CLASS:4 RACE:32
- start: Yaw Sharpmane(npc 3065) @ Mulgore 46.9,59.6
- end: Holt Thunderhorn @ Thunder Bluff 57.3,89.8
- obj: Speak with Holt Thunderhorn on Hunter Rise in Thunder Bluff.
- chain: preQuestSingle=[6088]

## 94911 Child of Nature  [ql 10 req 10] xp=840 CLASS:1024 RACE:8589934592
- start: Muln Earthfury(npc 259118) @ Mulgore 33.4,22.6
- end: Turak Runetotem @ Thunder Bluff 76.5,27.2
- obj: Speak with Turak Runetotem in Thunder Bluff.

## 76160 Stalk With The Earthmother  [ql 11 req 4] xp=660 RACE:32
- start: Boarton Shadetotem(npc 205729) @ Thunder Bluff 39.4,65.8
- end: Boarton Shadetotem @ Thunder Bluff 39.4,65.8
- obj: Gather 8 Windfury Cones north of Thunder Bluff, use them with the Mortar and Pestle, then return to Boarton Shadetotem in Thunder Bluff with the result.
- chain: preQuestSingle=[76156] nextQuestInChain=76240

## 76240 Stalk With The Earthmother  [ql 11 req 4] xp=880 RACE:32
- start: Boarton Shadetotem(npc 205729) @ Thunder Bluff 39.4,65.8
- end: Boarton Shadetotem @ Thunder Bluff 39.4,65.8
- obj: Buy or catch a Raw Brilliant Smallfish, then use the Knife Set to fillet it in front of Boarton Shadetotem in Thunder Bluff.
- chain: preQuestSingle=[76160]

## 99080 Drive Them Out  [ql 11 req 4] xp=880 
- start: Baine Bloodhoof(npc 2993) @ Mulgore 46.7,63.4
- end: Baine Bloodhoof @ Mulgore 46.7,63.4
- obj: Kill 6 Galak Centaurs, 4 Galak Outrunners, and bring the head of Herak the Pillager to Baine Bloodhoof.
  - kill: Galak Centaur L8-9 normal @ Mulgore 63.8,62.6
  - kill: Galak Outrunner L9-10 normal @ Mulgore 63.8,62.6
  - drop:Herak's Head: Herak the Pillager L11-11 normal @ Mulgore 60.3,60.4
- chain: preQuestSingle=[99101] nextQuestInChain=99082

## 99082 The High Chieftain  [ql 11 req 4] xp=90 
- start: Baine Bloodhoof(npc 2993) @ Mulgore 46.7,63.4
- end: Cairne Bloodhoof @ Thunder Bluff 60.3,51.7
- obj: Seek audience with High Chieftain Cairne Bloodhoof in Thunder Bluff.
- chain: preQuestSingle=[99080]

## 765 Supervisor Fizsprocket  [ql 12 req 5] xp=910 
- start: Morin Cloudstalker(npc 2988) @ Mulgore 54.8,64.3
- end: Morin Cloudstalker @ Mulgore 54.8,64.3
- obj: Kill Supervisor Fizsprocket and return his clipboard to Morin Cloudstalker at Bloodhoof Village.
  - drop:Fizsprocket's Clipboard: Supervisor Fizsprocket L12-12 normal @ Mulgore 61.2,49.3
- chain: preQuestSingle=[751]

## 98427 Ceasing Operations  [ql 12 req 5] xp=1150 ELITE
- start: Morin Cloudstalker(npc 2988) @ Mulgore 54.8,64.3
- end: Morin Cloudstalker @ Mulgore 54.8,64.3
- obj: Bring the Clearcutter Key to Morin Cloudstalker outside Bloodhoof Village.
  - drop:Clearcutter Key: Venture Co. Clearclutter L12-12 elite @ Mulgore 56.8,42.8
- chain: preQuestSingle=[98424]

## 770 The Demon Scarred Cloak  [ql 12 req 6] xp=910 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Skorn Whitecloud @ Mulgore 46.0,63.4
- obj: Find someone who knows of Ghost Howl.

## 854 Journey to the Crossroads  [ql 12 req 9] xp=225 RACE:32
- start: Kirge Sternhorn(npc 3418) @ The Barrens 44.9,58.6
- end: Thork @ The Barrens 51.5,30.9
- obj: Speak with Thork at the Crossroads in the Barrens.
- chain: exclusiveTo=[844]

## 95350 Welcome to Azeroth  [ql 13 req 7] xp=680 RACE:8589934592
- start: Alaana Stormwalker(npc 259119) @ Mulgore 33.4,22.6
- end: Thrall @ Orgrimmar 31.7,37.8
- obj: Travel to Orgrimmar and speak with Thrall in the Valley of Wisdom.
- chain: nextQuestInChain=93739

## 776 Rites of the Earthmother  [ql 14 req 3] xp=1250 
- start: Cairne Bloodhoof(npc 3057) @ Thunder Bluff 60.3,51.7
- end: Cairne Bloodhoof @ Thunder Bluff 60.3,51.7
- obj: Cairne Bloodhoof in Thunder Bluff wants you to bring him the Horn of Arra'chea.
  - drop:Horn of Arra'chea: Arra'chea L11-11 normal @ Mulgore 51.2,24.8
- chain: preQuestSingle=[775]

## 6126 Lessons Anew  [ql 14 req 14] xp=100 CLASS:1024 RACE:32
- start: Turak Runetotem(npc 3033) @ Thunder Bluff 76.5,27.2; Hana Lighthoof(npc 262560) @ Mulgore 33.4,22.1
- end: Dendrite Starblaze @ Moonglade 56.2,30.6
- obj: Travel to Moonglade and speak with Dendrite Starblaze in the village of Nighthaven.
- chain: nextQuestInChain=6127

## 2986 Call of Water  [ql 20 req 20] xp=780 CLASS:64
- start: Narm Skychaser(npc 3066) @ Mulgore 47.4,62.5
- end: Islen Waterseer @ The Barrens 65.8,43.8
- obj: Find Islen Waterseer in the Barrens.
- chain: nextQuestInChain=1530 exclusiveTo=[1528, 1529, 2985] breadcrumbForQuestId=1530

## 96241 Talkin' bout Toxins, Mon  [ql 29 req 23] xp=2350 
- start: Mazu'kon(npc 264074) @ Mulgore 32.5,20.7
- end: Mazu'kon @ Mulgore 32.5,20.7
- obj: Use the Toxin Extractor to gather 5 Gloomrise Toxin Samples from the Gnawed Corpses at Gloomrise.
  - drop:Gloomrise Toxin Sample: Gnawed Corpse L28-29 normal @ Mulgore 33.6,10.4

## 96259 Defending the Dead  [ql 29 req 23] xp=2350 
- start: Muln Earthfury(npc 259118) @ Mulgore 33.4,22.6
- end: Muln Earthfury @ Mulgore 33.4,22.6
- obj: Kill 10 Gloomrise Hatchlings and 5 Gloomrise Soldiers.
  - kill: Gloomrise Hatchling L27-28 normal @ Mulgore 33.7,10.9
  - kill: Gloomrise Soldier L28-29 normal @ Mulgore 33.5,10.7
- chain: nextQuestInChain=96261

## 96260 Stronger than Steel  [ql 29 req 23] xp=1750 
- start: Yorn Grimtotem(npc 264072) @ Mulgore 32.5,20.0
- end: Yorn Grimtotem @ Mulgore 32.5,20.0
- obj: Gather 3 strands of Crystalline Silk from Gloomrise Spinners.
  - drop:Crystalline Silk: Gloomrise Spinner L28-28 normal @ Mulgore 33.3,10.2

## 96261 The Broodmother  [ql 30 req 23] xp=3050 ELITE
- start: Muln Earthfury(npc 259118) @ Mulgore 33.4,22.6
- end: Muln Earthfury @ Mulgore 33.4,22.6
- obj: Kill Broodmother Valraxx at Gloomrise.
  - kill: Broodmother Valraxx L30-30 elite @ Mulgore 33.7,6.8
- chain: preQuestSingle=[96259]

## 96294 A Darker Truth  [ql 30 req 23] xp=1850 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Muln Earthfury @ Mulgore 33.4,22.6
- obj: Bring the letter you recovered from Broodmother Valraxx to Muln Earthfury at Skywatcher Plateau.

## 96136 Call of Air  [ql 35 req 30] xp=2750 CLASS:64 RACE:8589934592
- start: Alaana Stormwalker(npc 259119) @ Mulgore 33.4,22.6
- end: Prate Cloudseer @ Thousand Needles 53.5,42.6
- obj: Find Prate Cloudseer in Thousand Needles.
- chain: nextQuestInChain=79360 exclusiveTo=[1531, 1532]

## 96774 Ancient Gurubashi Idol  [ql 40 req 30] xp=None DUNGEON ELITE
- start: Mazu'kon(npc 264074) @ Mulgore 32.5,20.7
- end: Mazu'kon @ Mulgore 32.5,20.7
- obj: Recover an Ancient Gurubashi Idol from the Drowned City.
  - drop:Ancient Gurubashi Idol: Deathless Marrow LNone-None elite @ ?

## 96982 Your First Riding Kodo  [ql 40 req 40] xp=None RACE:32
- start: Harb Clawhoof(npc 3685) @ Mulgore 46.6,62.1
- end: Harb Clawhoof @ Mulgore 46.6,62.1
- obj: Inspect the riding kodos to choose your first mount.
  - kill: Grey Riding Kodo L1-1 normal @ Mulgore 46.9,62.0
  - kill: Brown Riding Kodo L1-1 normal @ Mulgore 46.8,62.0
  - kill: White Riding Kodo L1-1 normal @ Mulgore 46.9,62.0
- chain: exclusiveTo=[95511, 96989, 96994, 96996, 96997, 97017, 97045, 97046, 97171, 97446, 98166, 99326]

## 97204 Learning to Ride  [ql 40 req 40] xp=None RACE:32
- start: Kar Stormsinger(npc 3690) @ Mulgore 46.8,62.0
- end: Harb Clawhoof @ Mulgore 46.6,62.1
- obj: Learn the Apprentice Riding skill from Kar Stormsinger.
  - kill: Kar Stormsinger L44-44 normal @ Mulgore 46.8,62.0
- chain: exclusiveTo=[97018, 97074, 97170, 97188, 97194, 97200, 97203, 97205]

## 97196 The Coldbringer's Eye  [ql 41 req 34] xp=None DUNGEON
- start: Sutara Plainstalker(npc 264078) @ Mulgore 34.6,23.0
- end: Sutara Plainstalker @ Mulgore 34.6,23.0
- obj: Recover The Coldbringer's Eye from Razorfen Downs.
  - loot:The Coldbringer's Eye: object The Coldbringer's Eye @ ?

## 96775 Zum'rah's Head  [ql 46 req 42] xp=None DUNGEON ELITE
- start: Mazu'kon(npc 264074) @ Mulgore 32.5,20.7
- end: Mazu'kon @ Mulgore 32.5,20.7
- obj: Slay Witch Doctor Zum'rah and bring Zum'rah's Head to Mazu'kon in Mulgore.
  - drop:Zum'rah's Head: Witch Doctor Zum'rah L46-46 elite @ ?
  - drop:Zum'rah's Head: ? LNone-None  @ ?

## 96776 An'she's Radiance  [ql 51 req 43] xp=None DUNGEON
- start: Olana Brighthoof(npc 268557) @ Mulgore 32.6,24.2
- end: Olana Brighthoof @ Mulgore 32.6,24.2
- obj: Recover the crystal known as An'she's Radiance from Maraudon.
  - loot:An'she's Radiance: object 660652 @ ?

## 97197 Fragment of the Firelands  [ql 55 req 46] xp=None DUNGEON ELITE
- start: Alaana Stormwalker(npc 259119) @ Mulgore 33.4,22.6
- end: Alaana Stormwalker @ Mulgore 33.4,22.6
- obj: Recover a Fragment of the Firelands from Blackrock Depths for Alaana Stormwalker in Mulgore.
  - drop:Fragment of the Firelands: Magmus L57-57 elite @ ?

## 98476 More Unstable Magic  [ql 58 req 48] xp=None 
- start: Nuara Tremorhoof(npc 272633) @ Mulgore 33.5,22.7
- end: Nuara Tremorhoof @ Mulgore 33.5,22.7
- chain: preQuestSingle=[98477]

## 97198 Blackmaw Magic  [ql 59 req 52] xp=None DUNGEON ELITE
- start: Muln Earthfury(npc 259118) @ Mulgore 33.4,22.6
- end: Muln Earthfury @ Mulgore 33.4,22.6
- obj: Recover a Blackmaw Ritual Totem from Blackmaw Hold.
  - drop:Blackmaw Ritual Totem: Elder Shaman Bloodmane LNone-None elite @ ?

## 8673 Bloodhoof the Elder  [ql 60 req 1] xp=None 
- start: Elder Bloodhoof(npc 15575) @ Mulgore 47.5,57.8
- end: Elder Bloodhoof @ Mulgore 47.5,57.8

## 99196 A Donation of Wool  [ql 60 req 12] xp=None 
- start: Oura Stormspinner(npc 276171) @ Mulgore 34.2,22.4
- end: Oura Stormspinner @ Mulgore 34.2,22.4
  - loot:Wool Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Wool Cloth: object 2847 @ ?
  - loot:Wool Cloth: object Battered Chest @ Redridge Mountains 24.2,48.6
  - loot:Wool Cloth: object Solid Chest @ Wetlands 36.3,44.6
  - loot:Wool Cloth: object Armor Crate @ Darkshore 44.8,31.0
  - loot:Wool Cloth: object 3714 @ ?

## 99197 A Donation of Silk  [ql 60 req 26] xp=None 
- start: Oura Stormspinner(npc 276171) @ Mulgore 34.2,22.4
- end: Oura Stormspinner @ Mulgore 34.2,22.4
  - loot:Silk Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Silk Cloth: object Battered Chest @ Redridge Mountains 24.2,48.6
  - loot:Silk Cloth: object Solid Chest @ Wetlands 36.3,44.6
  - loot:Silk Cloth: object Solid Chest @ Duskwood 50.9,62.2
  - loot:Silk Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Silk Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4

## 99198 A Donation of Mageweave  [ql 60 req 40] xp=None 
- start: Oura Stormspinner(npc 276171) @ Mulgore 34.2,22.4
- end: Oura Stormspinner @ Mulgore 34.2,22.4
  - loot:Mageweave Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Mageweave Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 39.3,57.9
  - loot:Mageweave Cloth: object 105570 @ ?
  - loot:Mageweave Cloth: object Horde Chest @ Arathi Highlands 61.0,57.0

## 98477 Unstable Magic  [ql 60 req 48] xp=None 
- start: Nuara Tremorhoof(npc 272633) @ Mulgore 33.5,22.7
- end: Nuara Tremorhoof @ Mulgore 33.5,22.7
- obj: Bring 10 Motes of Unstable Magic to Nuara Tremorhoof.

## 95928 Crystalline Elements  [ql 60 req 55] xp=None 
- start: Mayena Earthseeker(npc 263445) @ Mulgore 35.0,22.1
- end: Mayena Earthseeker @ Mulgore 35.0,22.1
- obj: Bring Mayena Earthseeker a Moist Crystal, a Charged Crystal, a Noxious Crystal and a Fiery Crystal from Shaper's Terrace.
  - loot:Fiery Crystal: object 649099 @ ?
  - loot:Charged Crystal: object 649097 @ ?
  - loot:Noxious Crystal: object 649100 @ ?
  - loot:Moist Crystal: object 649103 @ ?

## 99202 Swift as the Wind  [ql 60 req 60] xp=None RACE:32
- start: Kar Stormsinger(npc 3690) @ Mulgore 46.8,62.0
- end: Harb Clawhoof @ Mulgore 46.6,62.1
- obj: Learn the Journeyman Riding skill from Kar Stormsinger.
  - kill: Kar Stormsinger L44-44 normal @ Mulgore 46.8,62.0

## 99217 An Epic Ride  [ql 60 req 60] xp=None RACE:32
- start: Harb Clawhoof(npc 3685) @ Mulgore 46.6,62.1
- end: Harb Clawhoof @ Mulgore 46.6,62.1
- obj: Inspect the armored riding kodos to choose your epic mount.
  - kill: Great Gray Kodo L1-2 normal @ Mulgore 46.6,62.1
  - kill: Great Brown Kodo L1-2 normal @ Mulgore 46.7,62.1
  - kill: Great White Kodo L1-2 normal @ Mulgore 46.6,62.1
