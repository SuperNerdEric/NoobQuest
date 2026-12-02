# H quests: Durotar (14) — 126 quests

## 2383 Simple Parchment  [ql 1 req 1] xp=40 CLASS:1 RACE:2
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Frang @ Durotar 42.9,69.4
- obj: Read the Simple Parchment and speak to Frang in the Valley of Trials.
- chain: preQuestSingle=[788]

## 3065 Simple Tablet  [ql 1 req 1] xp=40 CLASS:1 RACE:128
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Frang @ Durotar 42.9,69.4
- obj: Read the Simple Tablet and speak to Frang in the Valley of Trials.
- chain: preQuestSingle=[788]

## 3082 Etched Tablet  [ql 1 req 1] xp=40 CLASS:4 RACE:128
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Jen'shan @ Durotar 42.8,69.3
- obj: Speak to Jen'shan in the Valley of Trials.
- chain: preQuestSingle=[788]

## 3083 Encrypted Tablet  [ql 1 req 1] xp=40 CLASS:8 RACE:128
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Rwag @ Durotar 41.3,68.0
- obj: Read the Encrypted Tablet and speak to Rwag in the Valley of Trials.
- chain: preQuestSingle=[788]

## 3084 Rune-Inscribed Tablet  [ql 1 req 1] xp=40 CLASS:64 RACE:128
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Shikrik @ Durotar 42.4,69.0
- obj: Speak to Shikrik in the Valley of Trials.
- chain: preQuestSingle=[788]

## 3085 Hallowed Tablet  [ql 1 req 1] xp=40 CLASS:16 RACE:128
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Ken'jai @ Durotar 42.4,68.8
- obj: Read the Hallowed Tablet and speak to Ken'jai outside the Den in the Valley of Trials.
- chain: preQuestSingle=[788]

## 3086 Glyphic Tablet  [ql 1 req 1] xp=40 CLASS:128 RACE:128
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Mai'ah @ Durotar 42.5,69.0
- obj: Read the Glyphic Tablet and speak with Mai'ah near the entrance to the Den in the Valley of Trials.
- chain: preQuestSingle=[788]

## 3087 Etched Parchment  [ql 1 req 1] xp=40 CLASS:4 RACE:2
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Jen'shan @ Durotar 42.8,69.3
- obj: Read the Etched Parchment and speak to Jen'shan in the Valley of Trials.
- chain: preQuestSingle=[788]

## 3088 Encrypted Parchment  [ql 1 req 1] xp=40 CLASS:8 RACE:2
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Rwag @ Durotar 41.3,68.0
- obj: Read the Encrypted Parchment and speak to Rwag in the Valley of Trials.
- chain: preQuestSingle=[788]

## 3089 Rune-Inscribed Parchment  [ql 1 req 1] xp=40 CLASS:64 RACE:2
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Shikrik @ Durotar 42.4,69.0
- obj: Read the Rune-Inscribed Parchment and speak to Shikrik in the Valley of Trials.
- chain: preQuestSingle=[788]

## 3090 Tainted Parchment  [ql 1 req 1] xp=40 CLASS:256 RACE:2
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Nartok @ Durotar 40.6,68.5
- obj: Read the Tainted Parchment and speak to Nartok inside the Den in the Valley of Trials.
- chain: preQuestSingle=[788]

## 4641 Your Place In The World  [ql 1 req 1] xp=40 
- start: Kaltunk(npc 10176) @ Durotar 43.3,68.5
- end: Gornek @ Durotar 42.1,68.3
- obj: Speak with Gornek. You recall Kaltunk marking your map with his location and mentioning that Gornek resided in the Den, a building to the west.
- chain: nextQuestInChain=788 breadcrumbForQuestId=788

## 98575 Tainted Tablet  [ql 1 req 1] xp=40 CLASS:256 RACE:128
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Nartok @ Durotar 40.6,68.5
- obj: Read the Tainted Tablet and speak to Nartok inside the Den in the Valley of Trials.
- chain: preQuestSingle=[788]

## 98576 Glyphic Parchment  [ql 1 req 1] xp=40 CLASS:128 RACE:2
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Mai'ah @ Durotar 42.5,69.0
- obj: Read the Glyphic Parchment and speak with Mai'ah near the entrance to the Den in the Valley of Trials.
- chain: preQuestSingle=[788]

## 7664 Ivory Raptor Replacement  [ql 1 req 60] xp=None REPEAT
- start: Zjolnir(npc 7952) @ Durotar 55.2,75.7
- end: Zjolnir @ Durotar 55.2,75.7

## 7665 Red Raptor Replacement  [ql 1 req 60] xp=None REPEAT
- start: Zjolnir(npc 7952) @ Durotar 55.2,75.7
- end: Zjolnir @ Durotar 55.2,75.7

## 788 Cutting Teeth  [ql 2 req 1] xp=170 
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Gornek @ Durotar 42.1,68.3
- obj: Kill 10 Mottled Boars then return to Gornek at the Den.
  - kill: Mottled Boar L1-2 normal @ Durotar 44.2,65.3
- chain: breadcrumbs=[4641]

## 97279 Wayward Weapons  [ql 2 req 1] xp=170 
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Kzan Thornslash @ Durotar 40.5,68.0
- obj: Collect 6 Abandoned Training Weapons, then return to Kzan Thornslash in the Den.
  - loot:Abandoned Training Weapon: object Abandoned Training Weapon @ Durotar 43.9,65.8

## 789 Sting of the Scorpid  [ql 3 req 1] xp=250 
- start: Gornek(npc 3143) @ Durotar 42.1,68.3
- end: Gornek @ Durotar 42.1,68.3
- obj: Get 10 Scorpid Worker Tails for Gornek in the Den.
  - drop:Scorpid Worker Tail: Scorpid Worker L3-3 normal @ Durotar 42.6,63.6
  - drop:Scorpid Worker Tail: Sarkoth L4-4 normal @ Durotar 40.5,66.8
- chain: preQuestSingle=[788]

## 4402 Galgar's Cactus Apple Surprise  [ql 3 req 1] xp=380 
- start: Galgar(npc 9796) @ Durotar 42.7,67.2
- end: Galgar @ Durotar 42.7,67.2
- obj: Bring Galgar 10 Cactus Apples. You remember him saying that they could be found near cactuses.
  - loot:Cactus Apple: object Cactus Apple @ Durotar 43.7,63.0
- chain: preQuestSingle=[788]

## 1485 Vile Familiars  [ql 4 req 1] xp=355 CLASS:256
- start: Ruzan(npc 5765) @ Durotar 42.6,69.0
- end: Ruzan @ Durotar 42.6,69.0
- obj: Bring 6 Vile Familiar Heads to Ruzan.
  - drop:Vile Familiar Head: Vile Familiar L3-4 normal @ Durotar 44.4,55.5
- chain: nextQuestInChain=1499 exclusiveTo=[1470]

## 1499 Vile Familiars  [ql 4 req 1] xp=35 CLASS:256
- start: Ruzan(npc 5765) @ Durotar 42.6,69.0
- end: Zureetha Fargaze @ Durotar 42.9,69.2
- obj: Speak with Zureetha Fargaze.
- chain: preQuestSingle=[1470, 1485] nextQuestInChain=794

## 792 Vile Familiars  [ql 4 req 2] xp=445 CLASS:1247
- start: Zureetha Fargaze(npc 3145) @ Durotar 42.9,69.2
- end: Zureetha Fargaze @ Durotar 42.9,69.2
- obj: Kill 12 Vile Familiars.
- obj: 
  - kill: Vile Familiar L3-4 normal @ Durotar 44.4,55.5
- chain: nextQuestInChain=794

## 5441 Lazy Peons  [ql 4 req 3] xp=445 
- start: Foreman Thazz'ril(npc 11378) @ Durotar 44.6,68.7
- end: Foreman Thazz'ril @ Durotar 44.6,68.7
- obj: Use the Foreman's Blackjack on Lazy Peons when they're sleeping. Wake up 5 peons, then return the Foreman's Blackjack to Foreman Thazz'ril in the Valley of Trials.
  - kill: Lazy Peon L4-4 normal @ Durotar 43.9,64.5
- chain: nextQuestInChain=6394

## 6394 Thazz'ril's Pick  [ql 4 req 3] xp=445 
- start: Foreman Thazz'ril(npc 11378) @ Durotar 44.6,68.7
- end: Foreman Thazz'ril @ Durotar 44.6,68.7
- obj: Bring Thazz'ril's Pick to Foreman Thazz'ril.
  - loot:Thazz'ril's Pick: object Thazz'ril's Pick @ Durotar 43.7,53.8
- chain: preQuestSingle=[5441]

## 1463 Earth Sapta  [ql 4 req 4] xp=None CLASS:64 REPEAT
- start: Canaga Earthcaller(npc 5887) @ Durotar 42.4,69.2
- end: Canaga Earthcaller @ Durotar 42.4,69.2
- chain: preQuestSingle=[1517]

## 1516 Call of Earth  [ql 4 req 4] xp=270 CLASS:64
- start: Canaga Earthcaller(npc 5887) @ Durotar 42.4,69.2
- end: Canaga Earthcaller @ Durotar 42.4,69.2
- obj: Bring 2 Felstalker Hooves to Canaga Earthcaller in the Valley of Trials.
  - drop:Felstalker Hoof: Felstalker L3-4 normal @ Durotar 44.0,53.9
- chain: nextQuestInChain=1517 exclusiveTo=[1519, 92466]

## 1517 Call of Earth  [ql 4 req 4] xp=270 CLASS:64
- start: Canaga Earthcaller(npc 5887) @ Durotar 42.4,69.2
- end: Minor Manifestation of Earth @ Dun Morogh 24.8,61.9
- obj: Find Spirit Rock and drink the Earth Sapta.
- chain: preQuestSingle=[1516, 1519, 92466, 94373] nextQuestInChain=1518 exclusiveTo=[1520, 92467, 94374]

## 5648 Garments of Spirituality  [ql 4 req 5] xp=270 CLASS:16 RACE:128
- start: Tai'jin(npc 3706) @ Durotar 54.3,42.9
- end: Tai'jin @ Durotar 54.3,42.9
- obj: Find Grunt Kor'ja and heal her wounds using Lesser Heal (Rank 2). Afterwards, grant her Power Word: Fortitude and then return to Tai'jin at Razor Hill.
  - kill: Grunt Kor'ja L7-7 normal @ Durotar 53.1,46.5
- chain: breadcrumbs=[5649]

## 5649 In Favor of Spirituality  [ql 4 req 5] xp=90 CLASS:16 RACE:128
- start: Ken'jai(npc 3707) @ Durotar 42.4,68.8
- end: Tai'jin @ Durotar 54.3,42.9
- obj: Speak to Tai'jin in Durotar.
- chain: nextQuestInChain=5648 breadcrumbForQuestId=5648

## 790 Sarkoth  [ql 5 req 1] xp=450 
- start: Hana'zua(npc 3287) @ Durotar 40.6,62.6
- end: Hana'zua @ Durotar 40.6,62.6
- obj: Kill Sarkoth and bring his claw back to Hana'zua.
  - drop:Sarkoth's Mangled Claw: Sarkoth L4-4 normal @ Durotar 40.5,66.8
- chain: nextQuestInChain=804

## 794 Burning Blade Medallion  [ql 5 req 1] xp=670 
- start: Zureetha Fargaze(npc 3145) @ Durotar 42.9,69.2
- end: Zureetha Fargaze @ Durotar 42.9,69.2
- obj: Bring the Burning Blade Medallion to Zureetha Fargaze, outside The Den.
  - drop:Burning Blade Medallion: Yarrog Baneshadow L5-5 normal @ Durotar 42.7,53.0
- chain: preQuestSingle=[792, 1499] nextQuestInChain=805

## 804 Sarkoth  [ql 5 req 1] xp=110 
- start: Hana'zua(npc 3287) @ Durotar 40.6,62.6
- end: Gornek @ Durotar 42.1,68.3
- obj: Bring the news of Hana'zua's plight to Gornek at the Den.
- chain: preQuestSingle=[790]

## 805 Report to Sen'jin Village  [ql 5 req 1] xp=225 
- start: Zureetha Fargaze(npc 3145) @ Durotar 42.9,69.2
- end: Master Gadrin @ Durotar 56.0,74.7
- obj: Speak with Master Gadrin in Sen'jin Village.
- chain: preQuestSingle=[794]

## 2161 A Peon's Burden  [ql 5 req 1] xp=110 
- start: Ukor(npc 6786) @ Durotar 52.1,68.3
- end: Innkeeper Grosk @ Durotar 51.5,41.6
- obj: Bring Ukor's Burden to Innkeeper Grosk in Razor Hill.

## 96821 Legging It  [ql 6 req 1] xp=540 
- start: Vel'rin Fang(npc 3194) @ Durotar 56.0,73.9
- end: Gar'Thok @ Durotar 52.0,43.5
- obj: Kill 6 Ridgeshade Creepers and 6 Ridgeshade Lurkers in southern Durotar, then report to Gar'thok in Razor Hill.
  - kill: Ridgeshade Creeper L5-6 normal @ Durotar 51.9,57.4
  - kill: Ridgeshade Lurker L5-6 normal @ Durotar 51.3,49.5

## 96825 This Fruit Could Bite Back  [ql 6 req 3] xp=540 
- start: Cook Torka(npc 3191) @ Durotar 51.1,42.5
- end: Cook Torka @ Durotar 51.1,42.5
- obj: Cook Torka in Razor Hill wants you to collect 8 Prickly Pear Fruit from the Razormane Grounds west of town.
  - loot:Prickly Pear Fruit: object Prickly Pear Fruit @ Durotar 46.6,49.5

## 96102 Camping 101: Tailoring  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Snang @ Orgrimmar 62.9,49.2
- obj: Speak with Snang in Orgrimmar to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Snang L24-24 normal @ Orgrimmar 62.9,49.2
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96057, 97925, 97937, 97950, 97961, 97972, 97973]

## 96604 The Great Outdoors  [ql 6 req 4] xp=405 
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Brakk @ Durotar 52.0,47.3
- obj: Sit near Brakk's Basic Campfire and wait until you receive the Boosted Rest buff.
- chain: exclusiveTo=[95998, 96101, 96605, 96606, 96607, 96608] breadcrumbs=[96652]

## 96652 The Adventurer  [ql 6 req 4] xp=405 
- start: Lost Journal(object 654925) @ Durotar 42.8,69.1
- end: Brakk @ Durotar 52.0,47.3
- obj: Bring the journal to Brakk near Razor Hill.
- chain: preQuestSingle=[794] nextQuestInChain=96604 exclusiveTo=[96627, 96628, 96630, 96638, 96656, 96659] breadcrumbForQuestId=96604

## 96655 Camping 101: Cooking  [ql 6 req 4] xp=270 
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Cook Torka @ Durotar 51.1,42.5
- obj: Speak with Cook Torka in Razor Hill to learn to become a cook.
  - kill: Cook Torka L6-6 normal @ Durotar 51.1,42.5
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96626, 96629, 96634, 96646, 96658, 96661]

## 97899 Camping 101: Alchemy  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Whuut @ Orgrimmar 55.8,32.9
- obj: Speak with Whuut in Orgrimmar to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Whuut L23-23 normal @ Orgrimmar 55.8,32.9
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96045, 97915, 97927, 97938, 97951, 97963]

## 97900 Camping 101: Blacksmithing  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Dwukk @ Durotar 52.0,40.7
- obj: Speak with Dwukk in Razor Hill to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Dwukk L27-27 normal @ Durotar 52.0,40.7
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96044, 97916, 97928, 97939, 97952, 97964]

## 97901 Camping 101: Enchanting  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Jhag @ Orgrimmar 53.5,38.5
- obj: Speak with Jhag in Orgrimmar to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Jhag L26-26 normal @ Orgrimmar 53.5,38.5
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96059, 97917, 97929, 97940, 97953, 98284, 98286]

## 97902 Camping 101: Engineering  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Mukdrak @ Durotar 52.2,40.8
- obj: Speak with Mukdrak in Razor Hill to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Mukdrak L26-26 normal @ Durotar 52.2,40.8
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96058, 97918, 97930, 97941, 97954, 98285, 98287]

## 97903 Camping 101: First Aid  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Rawrk @ Durotar 54.2,41.9
- obj: Speak with Rawrk in Razor Hill to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Rawrk L15-15 normal @ Durotar 54.2,41.9
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96047, 97919, 97931, 97942, 97955, 97965]

## 97904 Camping 101: Fishing  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Lau'Tiki @ Durotar 53.2,81.6
- obj: Speak with Lau'Tiki near Sen'jin Village to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Lau'Tiki L14-14 normal @ Durotar 53.2,81.6
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96050, 97920, 97932, 97943, 97956, 97967]

## 97905 Camping 101: Herbalism  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Jandi @ Orgrimmar 55.6,39.5
- obj: Speak with Jandi in Orgrimmar to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Jandi L35-35 normal @ Orgrimmar 55.6,39.5
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96055, 97921, 97933, 97944, 97957, 97968]

## 97906 Camping 101: Leatherworking  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Karolek @ Orgrimmar 62.8,44.1
- obj: Speak with Karolek in Orgrimmar to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Karolek L35-35 normal @ Orgrimmar 62.8,44.1
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96031, 97922, 97934, 97946, 97958, 97969]

## 97907 Camping 101: Mining  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Krunn @ Durotar 51.8,40.9
- obj: Speak with Krunn in Razor Hill to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Krunn L16-16 normal @ Durotar 51.8,40.9
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96046, 97923, 97935, 97948, 97959, 97970]

## 97908 Camping 101: Skinning  [ql 6 req 4] xp=270 PROF
- start: Brakk(npc 265809) @ Durotar 52.0,47.3
- end: Thuwd @ Orgrimmar 63.4,45.4
- obj: Speak with Thuwd in Orgrimmar to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Thuwd L35-35 normal @ Orgrimmar 63.4,45.4
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96056, 97924, 97936, 97949, 97960, 97971]

## 830 The Admiral's Orders  [ql 7 req 1] xp=630 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Gar'Thok @ Durotar 52.0,43.5
- obj: Take Admiral Proudmoore's Orders to Gar'Thok in Razor Hill.
- chain: nextQuestInChain=831

## 831 The Admiral's Orders  [ql 7 req 1] xp=630 
- start: Gar'Thok(npc 3139) @ Durotar 52.0,43.5
- end: Nazgrel @ Orgrimmar 32.3,35.8
- obj: Deliver Admiral Proudmoore's Orders to Nazgrel in Thrall's chamber in Orgrimmar.
- chain: preQuestSingle=[830]

## 784 Vanquish the Betrayers  [ql 7 req 3] xp=630 
- start: Gar'Thok(npc 3139) @ Durotar 52.0,43.5
- end: Gar'Thok @ Durotar 52.0,43.5
- obj: Kill 10 Kul Tiras Sailors, 8 Kul Tiras Marines and Lieutenant Benedict and return to Gar'Thok in Razor Hill.
  - kill: Kul Tiras Sailor L5-6 normal @ Durotar 57.7,56.1
  - kill: Kul Tiras Marine L6-7 normal @ Durotar 59.1,56.6
  - kill: Lieutenant Benedict L8-8 normal @ Durotar 59.7,58.3
- chain: nextQuestInChain=825

## 96822 For Honor  [ql 7 req 3] xp=475 
- start: Turroc(npc 266940) @ Durotar 54.0,42.6
- end: Turroc @ Durotar 54.0,42.6
- obj: Collect the Raider's Battleaxe, Raider's Bow, and Raider's Shield from the Tiragarde Keep outskirts, then return them to Turroc in Razor Hill.
  - loot:Raider's Bow: object Raider's Bow @ Durotar 59.4,56.4
  - loot:Raider's Battleaxe: object Raider's Battleaxe @ Durotar 57.4,56.4
  - loot:Raider's Shield: object Raider's Shield @ Durotar 56.5,53.0

## 791 Carry Your Weight  [ql 7 req 4] xp=630 
- start: Furl Scornbrow(npc 3147) @ Durotar 49.9,40.4
- end: Furl Scornbrow @ Durotar 49.9,40.4
- obj: Furl Scornbrow in the Razor Hill watchtower wants 8 Canvas Scraps.
  - drop:Canvas Scraps: Kolkar Drudge L6-7 normal @ Durotar 49.9,79.5
  - drop:Canvas Scraps: Kolkar Outrunner L7-8 normal @ Durotar 48.0,79.2
  - drop:Canvas Scraps: Kul Tiras Sailor L5-6 normal @ Durotar 57.7,56.1
  - drop:Canvas Scraps: Kul Tiras Marine L6-7 normal @ Durotar 59.1,56.6
  - drop:Canvas Scraps: Lieutenant Benedict L8-8 normal @ Durotar 59.7,58.3
  - drop:Canvas Scraps: Warlord Kolkanis L9-9 rare @ Durotar 48.1,79.0
  - drop:Canvas Scraps: Watch Commander Zalaphil L9-9 rare @ Durotar 59.6,58.8

## 823 Report to Orgnil  [ql 7 req 4] xp=315 
- start: Master Gadrin(npc 3188) @ Durotar 56.0,74.7
- end: Orgnil Soulscar @ Durotar 52.2,43.1
- obj: Speak with Orgnil Soulscar in Razor Hill.
- chain: nextQuestInChain=806

## 818 A Solvent Spirit  [ql 7 req 5] xp=630 
- start: Master Vornal(npc 3304) @ Durotar 55.9,74.4
- end: Master Vornal @ Durotar 55.9,74.4
- obj: Bring 4 Intact Makrura Eyes and 8 vials of Crawler Mucus to Master Vornal in Sen'jin Village.
  - drop:Intact Makrura Eye: Makrura Clacker L6-7 normal @ Durotar 63.2,68.5
  - drop:Intact Makrura Eye: Makrura Shellhide L6-7 normal @ Durotar 61.6,65.2
  - drop:Intact Makrura Eye: Makrura Snapclaw L8-9 normal @ Durotar 59.6,19.6
  - drop:Intact Makrura Eye: Makrura Elder L8-8 normal @ Durotar 60.2,22.8
  - drop:Intact Makrura Eye: Slimeshell Makrura L18-19 normal @ The Barrens 64.6,44.8
  - drop:Crawler Mucus: Pygmy Surf Crawler L5-6 normal @ Durotar 59.7,63.0
  - drop:Crawler Mucus: Surf Crawler L7-8 normal @ Durotar 64.2,74.4
  - drop:Crawler Mucus: Encrusted Surf Crawler L9-10 normal @ Durotar 57.7,12.4

## 825 From The Wreckage....  [ql 8 req 3] xp=700 
- start: Gar'Thok(npc 3139) @ Durotar 52.0,43.5
- end: Gar'Thok @ Durotar 52.0,43.5
- obj: Gar'Thok of Razor Hill wants you to retrieve 3 Gnomish Tools from the wreckage off the coast.
  - loot:Gnomish Tools: object Gnomish Toolbox @ Durotar 62.9,52.2
- chain: preQuestSingle=[784]

## 99123 Lost in the Shadows  [ql 8 req 4] xp=700 
- start: Pal'juh(npc 275811) @ Durotar 46.3,78.6
- end: Master Vornal @ Durotar 55.9,74.4
- obj: Help Pal'juh escape Kolkar Crag and bring news of your success to Master Vornal in Sen'jin Village.

## 786 Thwarting Kolkar Aggression  [ql 8 req 5] xp=700 
- start: Lar Prowltusk(npc 3140) @ Durotar 54.4,74.3
- end: Lar Prowltusk @ Durotar 54.4,74.3
- obj: Lar Prowltusk outside of Sen'jin Village wants you to destroy the 3 sets of Attack Plans held within Kolkar Crag.

## 817 Practical Prey  [ql 8 req 5] xp=700 
- start: Vel'rin Fang(npc 3194) @ Durotar 56.0,73.9
- end: Vel'rin Fang @ Durotar 56.0,73.9
- obj: Bring 4 Durotar Tiger Furs to Vel'rin Fang in Sen'jin Village.
  - drop:Durotar Tiger Fur: Durotar Tiger L7-8 normal @ Durotar 64.4,84.3
  - drop:Durotar Tiger Fur: Shal'ma L9-9 rare @ Durotar 64.7,85.4

## 96873 A Pain in the Neck  [ql 8 req 5] xp=530 PROF
- start: Pa'zula(npc 266881) @ Durotar 56.7,73.7
- end: Pa'zula @ Durotar 56.7,73.7
- obj: Pa'zula in Sen'jin Village wants you to collect 3 Luminous Residue. Luminous Residue can be obtained by disenchanting Hexed Pendants dropped by trolls in the Echo Isles.

## 96876 Ukor's Lost Pack  [ql 8 req 5] xp=880 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Ukor @ Durotar 52.1,68.3
- obj: Return the pack to Ukor in southern Durotar.

## 815 Break a Few Eggs  [ql 8 req 6] xp=700 
- start: Cook Torka(npc 3191) @ Durotar 51.1,42.5
- end: Cook Torka @ Durotar 51.1,42.5
- obj: Bring 3 Taillasher Eggs to Cook Torka in Razor Hill.
  - loot:Taillasher Egg: object Taillasher Eggs @ Durotar 65.1,79.1

## 808 Minshina's Skull  [ql 9 req 4] xp=780 
- start: Master Gadrin(npc 3188) @ Durotar 56.0,74.7
- end: Master Gadrin @ Durotar 56.0,74.7
- obj: Retrieve Minshina's skull from the circle of power on the Echo Isles.
- obj: 
  - loot:Minshina's Skull: object Imprisoned Darkspear @ Durotar 67.4,87.8

## 97225 Forgotten Loa Idols  [ql 9 req 4] xp=780 
- start: Master Vornal(npc 3304) @ Durotar 55.9,74.4
- end: Master Gadrin @ Durotar 56.0,74.7
- obj: Collect 8 Forgotten Loa Idols from the Echo Isles. Bring them to Master Gadrin in Sen'jin Village.
  - loot:Forgotten Loa Idol: object Forgotten Loa Idol @ Durotar 66.8,84.5

## 97223 Bloodtalon Matriarch  [ql 9 req 5] xp=780 
- start: Xar'Ti(npc 7953) @ Durotar 55.3,75.5
- end: Xar'Ti @ Durotar 55.3,75.5
- obj: Bring Eggs of the Bloodtalon Matriarch to Xar'Ti in Sen'jin Village.
  - drop:Bloodtalon Matriarch Eggs: Bloodtalon Matriarch L9-9 normal @ Durotar 68.8,71.8

## 812 Need for a Cure  [ql 9 req 7] xp=980 
- start: Rhinag(npc 3190) @ Durotar 41.5,18.6
- end: Rhinag @ Durotar 41.5,18.6
- obj: Find Kor'ghan in Orgrimmar and get the Venomtail Antidote. Then bring the antidote to Rhinag near the northwestern border of Durotar.
  - drop:Venomtail Antidote: Kor'ghan L7-7 normal @ Orgrimmar 47.2,53.6
- chain: childQuests=[813]

## 813 Finding the Antidote  [ql 9 req 7] xp=None REPEAT
- start: Kor'ghan(npc 3189) @ Orgrimmar 47.2,53.6
- end: Kor'ghan @ Orgrimmar 47.2,53.6
- obj: Bring 4 Venomtail Poison Sacs to Kor'ghan in Orgrimmar.
  - drop:Venomtail Poison Sac: Venomtail Scorpid L9-10 normal @ Durotar 42.4,28.1
  - drop:Venomtail Poison Sac: Corrupted Scorpid L10-11 normal @ Durotar 41.4,30.6
  - drop:Venomtail Poison Sac: Death Flayer L11-11 rare @ Durotar 36.5,49.7

## 834 Winds in the Desert  [ql 9 req 7] xp=780 
- start: Rezlak(npc 3293) @ Durotar 46.4,22.9
- end: Rezlak @ Durotar 46.4,22.9
- obj: Retrieve 5 Sacks of Supplies and return them to Rezlak near Orgrimmar.
  - loot:Sack of Supplies: object Stolen Supply Sack @ Durotar 49.2,28.9
- chain: nextQuestInChain=835

## 99048 A Missing Hand  [ql 9 req 8] xp=80 
- start: Orgnil Soulscar(npc 3142) @ Durotar 52.2,43.1
- end: Heglan Shadeeye @ Durotar 58.6,45.6
- obj: Find Heglan Shadeeye north of Tiragarde Keep.
- chain: nextQuestInChain=99049

## 99049 Threat from Below  [ql 9 req 8] xp=390 
- start: Heglan Shadeeye(npc 275657) @ Durotar 58.6,45.6
- end: Orgnil Soulscar @ Durotar 52.2,43.1
- obj: Find signs of what attacked Heglan Shadeeye.
  - loot:Orcish Dagger: object Abandoned Dagger @ Durotar 58.9,44.4
  - loot:Banner Scrap: object Strange Debris @ Durotar 60.1,42.5
  - loot:Broken Bone Trident: object Weapon Piece @ Durotar 60.1,44.8
- chain: preQuestSingle=[99048] nextQuestInChain=99051

## 826 Zalazane  [ql 10 req 4] xp=840 
- start: Master Gadrin(npc 3188) @ Durotar 56.0,74.7
- end: Master Gadrin @ Durotar 56.0,74.7
- obj: Defeat Zalazane.
- obj: 
  - kill: Hexed Troll L8-9 normal @ Durotar 67.5,85.0
  - kill: Voodoo Troll L8-9 normal @ Durotar 67.3,85.1
  - drop:Zalazane's Head: Zalazane L10-10 normal @ Durotar 67.5,87.8

## 837 Encroachment  [ql 10 req 6] xp=630 
- start: Gar'Thok(npc 3139) @ Durotar 52.0,43.5
- end: Gar'Thok @ Durotar 52.0,43.5
- obj: Kill 4 Razormane Quilboars, 4 Razormane Scouts, 4 Razormane Dustrunners and 4 Razormane Battleguards for Gar'Thok at Razor Hill.
  - kill: Razormane Quilboar L6-7 normal @ Durotar 47.4,49.0
  - kill: Razormane Scout L7-8 normal @ Durotar 47.3,49.1
  - kill: Razormane Dustrunner L8-9 normal @ Durotar 42.1,42.8
  - kill: Razormane Battleguard L9-10 normal @ Durotar 42.0,43.3

## 96874 This Is Spinal Axe  [ql 10 req 6] xp=840 PROF ELITE
- start: Ug'thok(npc 10266) @ Orgrimmar 80.8,23.7
- end: Ug'thok @ Orgrimmar 80.8,23.7
- obj: Ug'thok in Orgrimmar wants you to collect 5 Weathered Spines from beasts in Thunder Ridge, along with 5 Rough Grinding Stones.
  - drop:Weathered Spine: Thunder Lizard L9-10 normal @ Durotar 39.7,29.2
  - drop:Weathered Spine: Lightning Hide L10-11 normal @ Durotar 41.3,24.3
  - drop:Weathered Spine: Halikor L12-12 elite @ Durotar 42.0,27.0

## 96875 Beasts of Thunder Ridge  [ql 10 req 6] xp=840 PROF ELITE
- start: Kamari(npc 5811) @ Orgrimmar 63.3,44.8
- end: Kamari @ Orgrimmar 63.3,44.8
- obj: Kamari in Orgrimmar wants you to collect 5 Rough Lizard Hide from beasts in Thunder Ridge, along with 2 Cured Light Hides.
  - drop:Rough Lizard Hide: Thunder Lizard L9-10 normal @ Durotar 39.7,29.2
  - drop:Rough Lizard Hide: Lightning Hide L10-11 normal @ Durotar 41.3,24.3
  - drop:Rough Lizard Hide: Halikor L12-12 elite @ Durotar 42.0,27.0

## 97282 Stormy Potential  [ql 10 req 6] xp=840 ELITE
- start: Rezlak(npc 3293) @ Durotar 46.4,22.9
- end: Rezlak @ Durotar 46.4,22.9
- obj: Bring 5 Charged Thunder Lizard Organs to Rezlak near Drygulch Ravine.
  - drop:Charged Thunder Lizard Organ: Thunder Lizard L9-10 normal @ Durotar 39.7,29.2
  - drop:Charged Thunder Lizard Organ: Lightning Hide L10-11 normal @ Durotar 41.3,24.3
  - drop:Charged Thunder Lizard Organ: Halikor L12-12 elite @ Durotar 42.0,27.0
- chain: preQuestSingle=[97281]

## 1505 Veteran Uzzek  [ql 10 req 10] xp=85 CLASS:1
- start: Torm Ragetotem(npc 3041) @ Thunder Bluff 57.2,87.4; Krang Stonehoof(npc 3063) @ Mulgore 48.4,63.7; Tarshaw Jaggedscar(npc 3169) @ Durotar 54.2,42.5; Sorek(npc 3354) @ Orgrimmar 80.4,32.4
- end: Uzzek @ The Barrens 61.4,21.1
- obj: Speak with Uzzek at Far Watch Post.
- chain: nextQuestInChain=1498 exclusiveTo=[1819] breadcrumbForQuestId=1498

## 1506 Gan'rul's Summons  [ql 10 req 10] xp=210 CLASS:256
- start: Ophek(npc 3294) @ Durotar 54.4,41.3
- end: Gan'rul Bloodeye @ Orgrimmar 48.2,45.3
- obj: Speak with Gan'rul Bloodeye in Orgrimmar.
- chain: nextQuestInChain=1501 breadcrumbForQuestId=1501

## 1859 Therzok  [ql 10 req 10] xp=210 CLASS:8 RACE:2
- start: Kaplak(npc 3170) @ Durotar 52.0,43.7
- end: Therzok @ Orgrimmar 42.7,53.5
- obj: Speak with Therzok in the Cleft of Shadow in Orgrimmar.
- chain: nextQuestInChain=1963 exclusiveTo=[1885] breadcrumbForQuestId=1963

## 1884 Ju-Ju Heaps  [ql 10 req 10] xp=840 CLASS:128 RACE:146
- start: Un'Thuwa(npc 5880) @ Durotar 56.3,75.1
- end: Un'Thuwa @ Durotar 56.3,75.1
- obj: Destroy 4 Ju-Ju Heaps, then return to Un'thuwa in Sen'jin Village.
- chain: exclusiveTo=[1882] breadcrumbs=[1883]

## 2983 Call of Fire  [ql 10 req 10] xp=420 CLASS:64
- start: Swart(npc 3173) @ Durotar 54.4,42.6
- end: Kranal Fiss @ The Barrens 56.0,19.9
- obj: Find Kranal Fiss in the Barrens.
- chain: nextQuestInChain=1524 exclusiveTo=[1522, 1523, 2984] breadcrumbForQuestId=1524

## 5654 Hex of Weakness  [ql 10 req 10] xp=210 CLASS:16 RACE:128
- start: Tai'jin(npc 3706) @ Durotar 54.3,42.9
- end: Ur'kyo @ Orgrimmar 35.6,87.8
- obj: Speak to Ur'kyo in Orgrimmar.
- chain: exclusiveTo=[5652, 5655, 5656, 5657]

## 5660 Touch of Weakness  [ql 10 req 10] xp=210 CLASS:16 RACE:16
- start: Tai'jin(npc 3706) @ Durotar 54.3,42.9
- end: Aelthalyste @ Undercity 49.3,17.1
- obj: Speak to Aelthalyste in the Undercity.
- chain: exclusiveTo=[5658, 5661, 5662, 5663]

## 6062 Taming the Beast  [ql 10 req 10] xp=840 CLASS:4 RACE:130
- start: Thotar(npc 3171) @ Durotar 51.9,43.5
- end: Thotar @ Durotar 51.9,43.5
- obj: Use the Taming Rod to tame a Dire Mottled Boar. Practice your skills, then return the Taming Rod to Thotar in Razor Hill.
  - kill: Dire Mottled Boar L6-7 normal @ Durotar 49.3,47.3
- chain: nextQuestInChain=6083 breadcrumbs=[6068, 6069, 6070]

## 6067 The Hunter's Path  [ql 10 req 10] xp=85 CLASS:4 RACE:32
- start: Thotar(npc 3171) @ Durotar 51.9,43.5
- end: Yaw Sharpmane @ Mulgore 46.9,59.6
- obj: Speak with Yaw Sharpmane in Bloodhoof Village.
- chain: nextQuestInChain=6061 exclusiveTo=[6065, 6066] breadcrumbForQuestId=6061

## 6069 The Hunter's Path  [ql 10 req 10] xp=85 CLASS:4 RACE:130
- start: Kali Remik(npc 11814) @ Durotar 56.1,74.2
- end: Thotar @ Durotar 51.9,43.5
- obj: Speak with Thotar at Razor Hill.
- chain: nextQuestInChain=6062 exclusiveTo=[6068, 6070] breadcrumbForQuestId=6062

## 6081 Training the Beast  [ql 10 req 10] xp=420 CLASS:4 RACE:146
- start: Thotar(npc 3171) @ Durotar 51.9,43.5
- end: Ormak Grimshot @ Orgrimmar 66.0,18.5
- obj: Speak with Ormak Grimshot in Orgrimmar.
- chain: preQuestSingle=[6082]

## 6082 Taming the Beast  [ql 10 req 10] xp=840 CLASS:4 RACE:130
- start: Thotar(npc 3171) @ Durotar 51.9,43.5
- end: Thotar @ Durotar 51.9,43.5
- obj: Use the Taming Rod to tame an Armored Scorpid. Practice your skills, then return to Thotar at Razor Hill.
  - kill: Armored Scorpid L7-8 normal @ Durotar 46.2,35.4
- chain: preQuestSingle=[6083] nextQuestInChain=6081

## 6083 Taming the Beast  [ql 10 req 10] xp=840 CLASS:4 RACE:130
- start: Thotar(npc 3171) @ Durotar 51.9,43.5
- end: Thotar @ Durotar 51.9,43.5
- obj: Use the Taming Rod to tame a Surf Crawler. Practice your skills, then return the Taming Rod to Thotar at Razor Hill.
  - kill: Surf Crawler L7-8 normal @ Durotar 64.2,74.4
- chain: preQuestSingle=[6062] nextQuestInChain=6082

## 98517 Call of Fire  [ql 10 req 10] xp=420 CLASS:64 RACE:8589934592
- start: Swart(npc 3173) @ Durotar 54.4,42.6; Kardris Dreamseeker(npc 3344) @ Orgrimmar 38.8,36.4
- end: Sessaria Skystride @ Zephras Isle 58.3,78.5
- obj: Report to Sessaria Skystride or Aarnor Galestrike on Zephras Isle to continue your training as a Shaman.
- obj: 
- chain: nextQuestInChain=97243 breadcrumbForQuestId=97243

## 835 Securing the Lines  [ql 11 req 7] xp=880 
- start: Rezlak(npc 3293) @ Durotar 46.4,22.9
- end: Rezlak @ Durotar 46.4,22.9
- obj: Kill 12 Dustwind Savages and 8 Dustwind Storm Witches for Rezlak near Drygulch Ravine.
  - kill: Dustwind Savage L9-10 normal @ Durotar 53.2,23.9
  - kill: Dustwind Storm Witch L10-11 normal @ Durotar 52.0,21.9
- chain: preQuestSingle=[834]

## 97281 A Simmering Storm  [ql 11 req 7] xp=880 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Rezlak @ Durotar 46.4,22.9
- obj: Bring the Dull Stormy Orb to Rezlak near Drygulch Ravine.
- chain: nextQuestInChain=97282

## 816 Lost But Not Forgotten  [ql 11 req 8] xp=880 
- start: Misha Tor'kren(npc 3193) @ Durotar 43.1,30.2
- end: Misha Tor'kren @ Durotar 43.1,30.2
- obj: Bring a sign of Kron's fate to Misha Tor'kren at the farmstead northwest of Razor Hill.
  - drop:Kron's Amulet: Dreadmaw Crocolisk L9-11 normal @ Durotar 35.7,43.3
  - drop:Kron's Amulet: Corrupted Dreadmaw Crocolisk L11-12 normal @ Durotar 34.3,52.7

## 99051 Threat from Below  [ql 11 req 8] xp=880 
- start: Orgnil Soulscar(npc 3142) @ Durotar 52.2,43.1
- end: Orgnil Soulscar @ Durotar 52.2,43.1
- obj: Collect 9 Naga Spinefins.
  - drop:Naga Spinefin: Spitelash Scout L9-10 normal @ Durotar 58.7,26.3
  - drop:Naga Spinefin: Spitelash Attendant L10-11 normal @ Durotar 58.8,26.3
- chain: preQuestSingle=[99049] nextQuestInChain=99052

## 99052 Threat from Below  [ql 11 req 8] xp=1100 ELITE
- start: Orgnil Soulscar(npc 3142) @ Durotar 52.2,43.1
- end: Orgnil Soulscar @ Durotar 52.2,43.1
- obj: Kill the sea giant along Durotar's north coast and bring back proof of your accomplishment.
  - drop:Aggor's Belt: Aggor the Young L11-11 elite @ Durotar 59.2,17.6
- chain: preQuestSingle=[99051]

## 806 Dark Storms  [ql 12 req 4] xp=910 
- start: Orgnil Soulscar(npc 3142) @ Durotar 52.2,43.1
- end: Orgnil Soulscar @ Durotar 52.2,43.1
- obj: Bring Fizzle's Claw to Orgnil Soulscar in Razor Hill.
  - drop:Fizzle's Claw: Fizzle Darkstorm L12-12 normal @ Durotar 42.1,26.7
- chain: preQuestSingle=[823] nextQuestInChain=828

## 827 Skull Rock  [ql 12 req 4] xp=910 
- start: Margoz(npc 3208) @ Durotar 56.4,20.0
- end: Margoz @ Durotar 56.4,20.0
- obj: Gather Searing Collars from the cultists in Skull Rock.
- obj: 
  - drop:Searing Collar: Burning Blade Thug L8-9 normal @ Durotar 52.9,28.4
  - drop:Searing Collar: Burning Blade Neophyte L9-10 normal @ Durotar 52.4,26.8
  - drop:Searing Collar: Burning Blade Fanatic L9-10 normal @ Durotar 51.1,12.4
  - drop:Searing Collar: Burning Blade Apprentice L10-11 normal @ Durotar 51.5,11.6
  - drop:Searing Collar: Burning Blade Cultist L10-11 normal @ Durotar 52.4,25.5
- chain: preQuestSingle=[828] nextQuestInChain=829

## 828 Margoz  [ql 12 req 4] xp=90 
- start: Orgnil Soulscar(npc 3142) @ Durotar 52.2,43.1
- end: Margoz @ Durotar 56.4,20.0
- obj: Speak with Margoz.
- chain: preQuestSingle=[806] nextQuestInChain=827

## 829 Neeru Fireblade  [ql 12 req 4] xp=455 
- start: Margoz(npc 3208) @ Durotar 56.4,20.0
- end: Neeru Fireblade @ Orgrimmar 49.5,50.6
- obj: Bring an Example Collar to Neeru Fireblade in Orgrimmar.
- chain: preQuestSingle=[827] nextQuestInChain=809

## 832 Burning Shadows  [ql 12 req 4] xp=680 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Neeru Fireblade @ Orgrimmar 49.5,50.6
- obj: Take this eye to Neeru Fireblade.

## 96877 Halikor's Hoof  [ql 12 req 6] xp=1150 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Kamari @ Orgrimmar 63.3,44.8
- obj: Deliver Halikor's Hoof to Orgrimmar.

## 840 Conscript of the Horde  [ql 12 req 10] xp=455 
- start: Takrin Pathseeker(npc 3336) @ Durotar 50.8,43.6
- end: Kargal Battlescar @ The Barrens 62.3,19.4
- obj: Follow the western road from Razor Hill to the Barrens over a bridge.
- obj: 
- chain: nextQuestInChain=842

## 842 Crossroads Conscription  [ql 12 req 10] xp=910 
- start: Kargal Battlescar(npc 3337) @ The Barrens 62.3,19.4
- end: Sergra Darkthorn @ The Barrens 52.2,31.0
- obj: Follow the western road from Kargal's Far Watch Outpost.
- obj: 
- chain: preQuestSingle=[840]

## 1525 Call of Fire  [ql 12 req 10] xp=910 CLASS:64
- start: Telf Joolam(npc 5900) @ Durotar 38.5,59.0
- end: Telf Joolam @ Durotar 38.5,59.0
- obj: Bring 1 Fire Tar and 1 Reagent Pouch to Telf Joolam in Durotar.
  - drop:Fire Tar: Razormane Water Seeker L10-11 normal @ The Barrens 54.8,26.2
  - drop:Fire Tar: Razormane Thornweaver L10-11 normal @ The Barrens 55.0,26.0
  - drop:Fire Tar: Razormane Geomancer L12-13 normal @ The Barrens 58.0,24.7
  - drop:Fire Tar: Razormane Mystic L13-14 normal @ The Barrens 58.5,26.8
  - drop:Fire Tar: Tunnel Rat Geomancer L12-13 normal @ Loch Modan 35.8,23.8
  - drop:Fire Tar: Razormane Seer L23-24 normal @ The Barrens 42.1,81.0
  - drop:Reagent Pouch: Burning Blade Cultist L10-11 normal @ Durotar 52.4,25.5
  - drop:Reagent Pouch: Stonesplinter Seer L13-14 normal @ Loch Modan 38.2,64.5
- chain: preQuestSingle=[1524] nextQuestInChain=1526

## 809 Ak'Zeloth  [ql 13 req 4] xp=455 
- start: Neeru Fireblade(npc 3216) @ Orgrimmar 49.5,50.6
- end: Ak'Zeloth @ The Barrens 62.3,20.1
- obj: Speak with Ak'Zeloth in the Barrens.
- chain: preQuestSingle=[829] nextQuestInChain=924

## 1464 Fire Sapta  [ql 13 req 10] xp=None CLASS:64 REPEAT
- start: Telf Joolam(npc 5900) @ Durotar 38.5,59.0
- end: Telf Joolam @ Durotar 38.5,59.0
- chain: preQuestSingle=[1525]

## 1526 Call of Fire  [ql 13 req 10] xp=1150 CLASS:64
- start: Telf Joolam(npc 5900) @ Durotar 38.5,59.0
- end: Brazier of the Dormant Flame @ Durotar 39.0,58.2
- obj: Defeat the Minor Manifestation of Fire, and place the Glowing Ember in the brazier atop the Shrine of Eternal Flame.
  - drop:Glowing Ember: Minor Manifestation of Fire L12-12 normal @ Durotar 38.7,58.3
  - drop:Glowing Ember: Manifestation of Flames L12-12 normal @ Zephras Isle 50.9,85.4
- chain: preQuestSingle=[1525] nextQuestInChain=1527

## 1527 Call of Fire  [ql 13 req 10] xp=1150 CLASS:64
- start: Brazier of the Dormant Flame(object 61934) @ Durotar 39.0,58.2
- end: Kranal Fiss @ The Barrens 56.0,19.9
- obj: Bring the Torch of Eternal Flame to Kranal Fiss in the Barrens.
- chain: preQuestSingle=[1526]

## 926 Flawed Power Stone  [ql 14 req 1] xp=None REPEAT
- start: Flawed Power Stone(object 5619) @ The Barrens 62.3,20.0; Flawed Power Stones(object 5620) @ The Barrens 62.3,20.0; Flawed Power Stones(object 5621) @ The Barrens 62.3,20.0
- end: Flawed Power Stone @ The Barrens 62.3,20.0; Flawed Power Stones @ The Barrens 62.3,20.0; Flawed Power Stones @ The Barrens 62.3,20.0

## 924 The Demon Seed  [ql 14 req 9] xp=1250 
- start: Ak'Zeloth(npc 3521) @ The Barrens 62.3,20.1
- end: Ak'Zeloth @ The Barrens 62.3,20.1
- obj: Grab a Flawed Power Stone. Bring it to the Altar of Fire before the stone expires, then return to Ak'Zeloth.
- chain: preQuestSingle=[809] childQuests=[926]

## 1959 Report to Anastasia  [ql 15 req 15] xp=105 CLASS:128 RACE:144
- start: Cain Firesong(npc 2128) @ Tirisfal Glades 62.0,52.5; Thurston Xane(npc 3049) @ Thunder Bluff 25.2,21.0; Un'Thuwa(npc 5880) @ Durotar 56.3,75.1; Uthel'nay(npc 7311) @ Orgrimmar 39.2,86.3
- end: Anastasia Hartwell @ Undercity 85.1,10.0
- obj: Speak with Anastasia Hartwell.
- chain: nextQuestInChain=1960 breadcrumbForQuestId=1960

## 2380 To Orgrimmar!  [ql 16 req 16] xp=115 CLASS:8
- start: Kaplak(npc 3170) @ Durotar 52.0,43.7
- end: Shenthul @ Orgrimmar 43.0,53.7
- obj: Speak with Shenthul at the Cleft of Shadow in Orgrimmar.
- chain: exclusiveTo=[2378]

## 2985 Call of Water  [ql 20 req 20] xp=780 CLASS:64
- start: Swart(npc 3173) @ Durotar 54.4,42.6
- end: Islen Waterseer @ The Barrens 65.8,43.8
- obj: Find Islen Waterseer in the Barrens.
- chain: nextQuestInChain=1530 exclusiveTo=[1528, 1529, 2986] breadcrumbForQuestId=1530

## 1842 Satyr Hooves  [ql 30 req 20] xp=1200 CLASS:1
- start: Ula'elek(npc 6408) @ Durotar 56.3,74.3
- end: Ula'elek @ Durotar 56.3,74.3
- obj: Bring 7 Uncloven Satyr Hooves to Ula'elek at Sen'jin Village in Durotar.
  - drop:Uncloven Satyr Hoof: Xavian Rogue L29-30 normal @ Ashenvale 78.3,45.3
  - drop:Uncloven Satyr Hoof: Xavian Betrayer L28-29 normal @ Ashenvale 78.3,46.0
  - drop:Uncloven Satyr Hoof: Xavian Felsworn L28-29 normal @ Ashenvale 78.4,45.6
  - drop:Uncloven Satyr Hoof: Xavian Hellcaller L29-30 normal @ Ashenvale 78.2,44.6
  - drop:Uncloven Satyr Hoof: Felmusk Satyr L25-26 normal @ Ashenvale 67.3,53.2
  - drop:Uncloven Satyr Hoof: Felmusk Rogue L26-27 normal @ Ashenvale 66.7,54.8
  - drop:Uncloven Satyr Hoof: Felmusk Felsworn L25-26 normal @ Ashenvale 67.1,54.3
  - drop:Uncloven Satyr Hoof: Felmusk Shadowstalker L26-27 normal @ Ashenvale 67.2,55.6
- chain: preQuestSingle=[1848] nextQuestInChain=1843 breadcrumbs=[1839]

## 1843 Brutal Gauntlets  [ql 30 req 20] xp=1850 CLASS:1
- start: Ula'elek(npc 6408) @ Durotar 56.3,74.3
- end: Ula'elek @ Durotar 56.3,74.3
- chain: preQuestSingle=[1842]

## 96989 Your First Riding Raptor  [ql 40 req 40] xp=None RACE:128
- start: Zjolnir(npc 7952) @ Durotar 55.2,75.7
- end: Zjolnir @ Durotar 55.2,75.7
- obj: Inspect the riding raptors to choose your first mount.
  - kill: Emerald Riding Raptor L1-1 normal @ Durotar 55.2,75.6
  - kill: Turquoise Riding Raptor L1-1 normal @ Durotar 55.2,75.3
  - kill: Violet Riding Raptor L1-1 normal @ Durotar 55.1,75.7
- chain: exclusiveTo=[95511, 96982, 96994, 96996, 96997, 97017, 97045, 97046, 97171, 97446, 98166, 99326]

## 97200 Learning to Ride  [ql 40 req 40] xp=None RACE:128
- start: Xar'Ti(npc 7953) @ Durotar 55.3,75.5
- end: Zjolnir @ Durotar 55.2,75.7
- obj: Learn the Apprentice Riding skill from Xar'ti.
  - kill: Xar'Ti L50-50 normal @ Durotar 55.3,75.5
- chain: exclusiveTo=[97018, 97074, 97170, 97188, 97194, 97203, 97204, 97205]

## 2936 The Spider God  [ql 45 req 40] xp=4850 DUNGEON
- start: Master Gadrin(npc 3188) @ Durotar 56.0,74.7
- end: Master Gadrin @ Durotar 56.0,74.7
- obj: Read from the Tablet of Theka to learn the name of the Witherbark spider god, then return to Master Gadrin.
- chain: preQuestSingle=[2935] nextQuestInChain=2937

## 2937 Summoning Shadra  [ql 55 req 40] xp=8450 ELITE
- start: Master Gadrin(npc 3188) @ Durotar 56.0,74.7
- end: Apothecary Lydon @ Hillsbrad Foothills 61.4,19.1
- obj: Defeat Shadra at the altar of Shadra'Alor, then bring her venom to Apothecary Lydon in Tarren Mill.
  - drop:Shadra's Venom: Shadra L55-55 elite @ The Hinterlands 33.8,73.0
  - drop:Shadra's Venom: ? LNone-None  @ ?
  - drop:Shadra's Venom: ? LNone-None  @ ?
  - drop:Shadra's Venom: ? LNone-None  @ ?
  - drop:Shadra's Venom: ? LNone-None  @ ?
  - drop:Shadra's Venom: ? LNone-None  @ ?
  - drop:Shadra's Venom: Gonk LNone-None elite @ ?
- chain: preQuestSingle=[2936] nextQuestInChain=2938

## 8670 Runetotem the Elder  [ql 60 req 1] xp=None 
- start: Elder Runetotem(npc 15572) @ Durotar 53.2,43.7
- end: Elder Runetotem @ Durotar 53.2,43.7

## 8358 Incoming Gumdrop  [ql 60 req 10] xp=None REPEAT
- start: Kali Remik(npc 11814) @ Durotar 56.1,74.2
- end: Kali Remik @ Durotar 56.1,74.2
- obj: Do a train emote at Kali Remik, and in exchange you'll receive a Darkspear Gumdrop!
  - kill: Kali Remik L12-12 normal @ Durotar 56.1,74.2

## 8150 Honoring a Hero  [ql 60 req 30] xp=6600 
- start: Javnir Nashak(npc 15012) @ Durotar 46.1,13.8
- end: Javnir Nashak @ Durotar 46.1,13.8
- obj: Travel to Grom's Monument in the Demon Fall Canyon of Ashenvale and use Grom's Tribute at the base of the monument. Return to Javnir Nashak outside Orgrimmar before the Harvest Festival is over.

## 99201 Swift as the Wind  [ql 60 req 60] xp=None RACE:128
- start: Xar'Ti(npc 7953) @ Durotar 55.3,75.5
- end: Zjolnir @ Durotar 55.2,75.7
- obj: Learn the Journeyman Riding skill from Xar'ti.
  - kill: Xar'Ti L50-50 normal @ Durotar 55.3,75.5

## 99218 An Epic Ride  [ql 60 req 60] xp=None RACE:128
- start: Zjolnir(npc 7952) @ Durotar 55.2,75.7
- end: Zjolnir @ Durotar 55.2,75.7
- obj: Inspect the armored riding raptors to choose your epic mount.
  - kill: Swift Blue Raptor L1-2 normal @ Durotar 55.2,75.4
  - kill: Swift Olive Raptor L1-2 normal @ Durotar 55.2,75.4
  - kill: Swift Orange Raptor L1-2 normal @ Durotar 55.2,75.5
