# A quests: Elwynn Forest (12) — 167 quests

## 16 Give Gerard a Drink  [ql 1 req 1] xp=None REPEAT
- start: Gerard Tiller(npc 255) @ Elwynn Forest 43.1,85.5
- end: Gerard Tiller @ Elwynn Forest 43.1,85.5

## 783 A Threat Within  [ql 1 req 1] xp=40 
- start: Deputy Willem(npc 823) @ Elwynn Forest 48.2,42.9
- end: Marshal McBride @ Elwynn Forest 48.9,41.6
- obj: Speak with Marshal McBride.
- chain: nextQuestInChain=7

## 3100 Simple Letter  [ql 1 req 1] xp=40 CLASS:1 RACE:1
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Llane Beshere @ Elwynn Forest 50.2,42.3
- obj: Read the Simple Letter and speak to Llane Beshere in Northshire Abbey.
- chain: preQuestSingle=[7]

## 3101 Consecrated Letter  [ql 1 req 1] xp=40 CLASS:2 RACE:1
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Brother Sammuel @ Elwynn Forest 50.4,42.1
- obj: Read the Consecrated Letter and speak to Brother Sammuel in Northshire Abbey.
- chain: preQuestSingle=[7]

## 3102 Encrypted Letter  [ql 1 req 1] xp=40 CLASS:8 RACE:1
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Jorik Kerridan @ Elwynn Forest 50.3,39.9
- obj: Read the Encrypted Letter and speak to Jorik Kerridan in the stable behind Northshire Abbey.
- chain: preQuestSingle=[7]

## 3103 Hallowed Letter  [ql 1 req 1] xp=40 CLASS:16 RACE:1
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Priestess Anetta @ Elwynn Forest 49.8,39.5
- obj: Read the Hallowed Letter and speak to Priestess Anetta in Northshire Abbey.
- chain: preQuestSingle=[7]

## 3104 Glyphic Letter  [ql 1 req 1] xp=40 CLASS:128 RACE:1
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Khelden Bremen @ Elwynn Forest 49.7,39.4
- obj: Read the Glyphic Letter and speak to Khelden Bremen inside Northshire Abbey.
- chain: preQuestSingle=[7]

## 3105 Tainted Letter  [ql 1 req 1] xp=40 CLASS:256 RACE:1
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Drusilla La Salle @ Elwynn Forest 49.9,42.6
- obj: Read the Tainted Letter and speak to Drusilla La Salle next to Northshire Abbey.
- chain: preQuestSingle=[7]

## 91736 Applejack Still  [ql 1 req 1] xp=None REPEAT ELITE
- start: Applejack Still(object 562131) @ Elwynn Forest 24.6,58.0
- end: Applejack Still @ Elwynn Forest 24.6,58.0
  - drop:Shiny Red Apple: Kobold Vermin L1-2 normal @ Elwynn Forest 49.2,36.3
  - drop:Shiny Red Apple: Defias Thug L3-4 normal @ Elwynn Forest 54.2,47.3
  - drop:Shiny Red Apple: Kobold Miner L6-7 normal @ Elwynn Forest 52.9,65.5
  - drop:Shiny Red Apple: Mine Spider L7-9 elite @ Elwynn Forest 61.1,47.5
  - drop:Shiny Red Apple: Murloc Forager L9-10 normal @ Elwynn Forest 74.9,63.7
  - drop:Shiny Red Apple: Ruklar the Trapper L8-8 normal @ Elwynn Forest 64.6,56.6
  - drop:Shiny Red Apple: Kobold Laborer L3-4 normal @ Elwynn Forest 48.9,28.3
  - drop:Shiny Red Apple: Defias Cutpurse L5-6 normal @ Elwynn Forest 38.4,58.5

## 92479 A Scribbled Letter  [ql 1 req 1] xp=40 CLASS:4 RACE:1
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Tordrin Sternblade @ Elwynn Forest 51.2,40.8
- obj: Read the Scribbled Letter and speak to Tordrin Stemblade in Northshire Abbey.
- chain: preQuestSingle=[7]

## 7677 White Stallion Exchange  [ql 1 req 60] xp=None REPEAT
- start: Katie Hunter(npc 384) @ Elwynn Forest 84.2,65.5
- end: Katie Hunter @ Elwynn Forest 84.2,65.5
- obj: If you bring me your white stallion, I'll trade you for one from the new herd. The new horse will be just as fast as your old one, but have a different look to it. You can look at the swift steeds her
- obj: 

## 7678 Palomino Exchange  [ql 1 req 60] xp=None REPEAT
- start: Katie Hunter(npc 384) @ Elwynn Forest 84.2,65.5
- end: Katie Hunter @ Elwynn Forest 84.2,65.5

## 7 Kobold Camp Cleanup  [ql 2 req 1] xp=170 
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Marshal McBride @ Elwynn Forest 48.9,41.6
- obj: Kill 10 Kobold Vermin, then return to Marshal McBride.
  - kill: Kobold Vermin L1-2 normal @ Elwynn Forest 49.2,36.3
- chain: preQuestSingle=[783] nextQuestInChain=15

## 33 Wolves Across the Border  [ql 2 req 1] xp=170 
- start: Eagan Peltskinner(npc 196) @ Elwynn Forest 48.9,40.2
- end: Eagan Peltskinner @ Elwynn Forest 48.9,40.2
- obj: Bring 8 pieces of Tough Wolf Meat to Eagan Peltskinner outside Northshire Abbey.
  - drop:Tough Wolf Meat: Timber Wolf L2-2 normal @ Elwynn Forest 49.2,39.7
  - drop:Tough Wolf Meat: Young Wolf L1-1 normal @ Elwynn Forest 46.2,46.5
  - drop:Tough Wolf Meat: Ragged Timber Wolf L2-2 normal @ Dun Morogh 26.7,77.0
  - drop:Tough Wolf Meat: Ragged Young Wolf L1-1 normal @ Dun Morogh 28.8,73.8
  - drop:Tough Wolf Meat: TEST WOLF (ALPHA FIRST) L2-2 normal @ ?
  - drop:Tough Wolf Meat: TEST WOLF (ALPHA SECOND) L2-2 normal @ ?
- chain: breadcrumbs=[5261]

## 5261 Eagan Peltskinner  [ql 2 req 1] xp=85 
- start: Deputy Willem(npc 823) @ Elwynn Forest 48.2,42.9
- end: Eagan Peltskinner @ Elwynn Forest 48.9,40.2
- obj: Speak with Eagan Peltskinner.
- chain: preQuestSingle=[783] nextQuestInChain=33 breadcrumbForQuestId=33

## 91741 Nibbled-On Book  [ql 2 req 1] xp=85 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Brother Paxton @ Elwynn Forest 49.6,40.4
- obj: Return the book to Brother Paxton.
- chain: nextQuestInChain=92124

## 91743 Rascally Rodents  [ql 2 req 1] xp=170 
- start: Brother Paxton(npc 951) @ Elwynn Forest 49.6,40.4
- end: Brother Paxton @ Elwynn Forest 49.6,40.4
- obj: Retrieve 8 Stolen Books from kobolds in Northshire Valley and return them to Brother Paxton.
  - drop:Stolen Book: Kobold Vermin L1-2 normal @ Elwynn Forest 49.2,36.3
  - drop:Stolen Book: Kobold Laborer L3-4 normal @ Elwynn Forest 48.9,28.3
  - drop:Stolen Book: Kobold Worker L3-3 normal @ Elwynn Forest 48.9,34.6
  - drop:Stolen Book: ? LNone-None  @ ?
  - drop:Stolen Book: ? LNone-None  @ ?
  - drop:Stolen Book: ? LNone-None  @ ?
- chain: preQuestSingle=[92124] nextQuestInChain=91745

## 92124 Book Inventory  [ql 2 req 1] xp=15 
- start: Brother Paxton(npc 951) @ Elwynn Forest 49.6,40.4
- end: Daniel @ Elwynn Forest 49.5,40.7
- obj: Speak to Daniel, Brother Paxton's assistant in the library.
- chain: preQuestSingle=[91741] nextQuestInChain=91743

## 15 Investigate Echo Ridge  [ql 3 req 1] xp=250 
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Marshal McBride @ Elwynn Forest 48.9,41.6
- obj: Kill 10 Kobold Workers, then report back to Marshal McBride.
  - kill: Kobold Worker L3-3 normal @ Elwynn Forest 48.9,34.6
- chain: preQuestSingle=[7] nextQuestInChain=21

## 91745 Mining Consultant  [ql 3 req 1] xp=25 
- start: Brother Paxton(npc 951) @ Elwynn Forest 49.6,40.4
- end: Kelsey Fargo @ Elwynn Forest 47.2,32.2
- obj: Talk to Kelsey Fargo outside the Echo Ridge Mine in Northshire Valley.
- chain: preQuestSingle=[91743] nextQuestInChain=91752

## 91752 The Big Picture  [ql 3 req 1] xp=315 ELITE
- start: Kelsey Fargo(npc 247226) @ Elwynn Forest 47.2,32.2
- end: Marshal McBride @ Elwynn Forest 48.9,41.6
- obj: Retrieve a Sack of "Picture" Books from Shinyfinder Narf. Bring the sack to Marshal McBride just inside Northshire's Abbey.
  - drop:Sack of "Picture" Books: Shinyfinder Narf L3-3 elite @ Elwynn Forest 49.2,28.0
- chain: preQuestSingle=[91745] nextQuestInChain=91758

## 1598 The Stolen Tome  [ql 4 req 1] xp=355 CLASS:256
- start: Drusilla La Salle(npc 459) @ Elwynn Forest 49.9,42.6
- end: Drusilla La Salle @ Elwynn Forest 49.9,42.6
- obj: Retrieve the Powers of the Void for Drusilla La Salle.
  - loot:Powers of the Void: object Stolen Books @ Elwynn Forest 56.7,44.0
- chain: exclusiveTo=[1599]

## 91758 Follow That Kobold!  [ql 4 req 1] xp=35 
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Tordrin Sternblade @ Elwynn Forest 51.2,40.8
- obj: Speak to Tordrin Sternblade near the stable behind Northshire's Abbey.
- chain: preQuestSingle=[91752] nextQuestInChain=91772

## 91772 Shhh! We're Hunting Kobolds  [ql 4 req 1] xp=355 
- start: Tordrin Sternblade(npc 248415) @ Elwynn Forest 51.2,40.8
- end: Marshal Dughan @ Elwynn Forest 42.1,65.9
- obj: Follow the kobold tracks and report to Marshal Dughan in Goldshire with your findings and the Kobold Tracking Kit.
- chain: preQuestSingle=[91758] nextQuestInChain=91775

## 18 Brotherhood of Thieves  [ql 4 req 2] xp=355 
- start: Deputy Willem(npc 823) @ Elwynn Forest 48.2,42.9
- end: Deputy Willem @ Elwynn Forest 48.2,42.9
- obj: Bring 12 Red Burlap Bandanas to Deputy Willem outside the Northshire Abbey.
  - drop:Red Burlap Bandana: Defias Thug L3-4 normal @ Elwynn Forest 54.2,47.3
- chain: preQuestSingle=[783]

## 3903 Milly Osworth  [ql 4 req 2] xp=35 
- start: Deputy Willem(npc 823) @ Elwynn Forest 48.2,42.9
- end: Milly Osworth @ Elwynn Forest 50.7,39.4
- obj: Speak with Milly Osworth.
- chain: preQuestSingle=[18] nextQuestInChain=3904 breadcrumbForQuestId=3904

## 3904 Milly's Harvest  [ql 4 req 2] xp=180 
- start: Milly Osworth(npc 9296) @ Elwynn Forest 50.7,39.4
- end: Milly Osworth @ Elwynn Forest 50.7,39.4
- obj: Bring 8 crates of Milly's Harvest to Milly Osworth at Northshire Abbey.
  - loot:Milly's Harvest: object Milly's Harvest @ Elwynn Forest 54.0,48.9
- chain: preQuestSingle=[18] nextQuestInChain=3905 breadcrumbs=[3903]

## 3905 Grape Manifest  [ql 4 req 2] xp=355 
- start: Milly Osworth(npc 9296) @ Elwynn Forest 50.7,39.4
- end: Brother Neals @ Elwynn Forest 49.5,41.6
- obj: Bring the Grape Manifest to Brother Neals in Northshire Abbey.
- chain: preQuestSingle=[3904]

## 5623 In Favor of the Light  [ql 4 req 5] xp=90 CLASS:16 RACE:1
- start: Priestess Anetta(npc 375) @ Elwynn Forest 49.8,39.5
- end: Priestess Josetta @ Elwynn Forest 43.3,65.7
- obj: Speak to Priestess Josetta in Elwynn Forest.
- chain: nextQuestInChain=5624 breadcrumbForQuestId=5624

## 5624 Garments of the Light  [ql 4 req 5] xp=270 CLASS:16 RACE:1
- start: Priestess Josetta(npc 377) @ Elwynn Forest 43.3,65.7
- end: Priestess Josetta @ Elwynn Forest 43.3,65.7
- obj: Find Guard Roberts and heal his wounds using Lesser Heal (Rank 2). Afterwards, grant him Power Word: Fortitude and then return to Priestess Josetta in Goldshire.
  - kill: Guard Roberts L7-7 normal @ Elwynn Forest 48.1,68.0
- chain: breadcrumbs=[5623]

## 21 Skirmish at Echo Ridge  [ql 5 req 1] xp=450 
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Marshal McBride @ Elwynn Forest 48.9,41.6
- obj: Kill 12 Kobold Laborers, then return to Marshal McBride at Northshire Abbey.
  - kill: Kobold Laborer L3-4 normal @ Elwynn Forest 48.9,28.3
- chain: preQuestSingle=[15] nextQuestInChain=54

## 54 Report to Goldshire  [ql 5 req 1] xp=225 
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Marshal Dughan @ Elwynn Forest 42.1,65.9
- obj: Take Marshal McBride's Documents to Marshal Dughan in Goldshire.
- chain: preQuestSingle=[21]

## 2158 Rest and Relaxation  [ql 5 req 1] xp=110 
- start: Falkhaan Isenstrider(npc 6774) @ Elwynn Forest 45.6,47.7
- end: Innkeeper Farley @ Elwynn Forest 43.8,65.8
- obj: Speak with Innkeeper Farley at the Lion's Pride Inn.

## 6 Bounty on Garrick Padfoot  [ql 5 req 2] xp=335 
- start: Deputy Willem(npc 823) @ Elwynn Forest 48.2,42.9
- end: Deputy Willem @ Elwynn Forest 48.2,42.9
- obj: Kill Garrick Padfoot and bring his head to Deputy Willem at Northshire Abbey.
  - drop:Garrick's Head: Garrick Padfoot L5-5 normal @ Elwynn Forest 57.5,48.2
- chain: preQuestSingle=[18]

## 91775 Book Return  [ql 6 req 1] xp=680 ELITE
- start: Marshal Dughan(npc 240) @ Elwynn Forest 42.1,65.9
- end: Marshal Dughan @ Elwynn Forest 42.1,65.9
- obj: Find 6 Lost Books and "Fun with Elementals" and return them to Marshal Dughan.
  - drop:Picture Book: Fun with Elementals: Nimsy L6-6 elite @ Elwynn Forest 41.6,79.9
  - drop:Lost Book: Kobold Miner L6-7 normal @ Elwynn Forest 52.9,65.5
  - drop:Lost Book: Kobold Tunneler L5-6 normal @ Elwynn Forest 39.1,81.7
- chain: preQuestSingle=[91772] nextQuestInChain=91777

## 95998 The Great Outdoors  [ql 6 req 4] xp=405 
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Sam Sarsaparilla @ Elwynn Forest 44.9,63.4
- obj: Sit near Sam's Basic Campfire and wait until you receive the Boosted Rest buff.
- chain: exclusiveTo=[96101, 96604, 96605, 96606, 96607, 96608] breadcrumbs=[96627]

## 96626 Camping 101: Cooking  [ql 6 req 4] xp=270 
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Tomas @ Elwynn Forest 44.4,66.0
- obj: Speak with Tomas in Goldshire to learn to become a cook.
  - kill: Tomas L10-10 normal @ Elwynn Forest 44.4,66.0
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96629, 96634, 96646, 96655, 96658, 96661]

## 96627 The Adventurer  [ql 6 req 4] xp=405 
- start: Marshal McBride(npc 197) @ Elwynn Forest 48.9,41.6
- end: Sam Sarsaparilla @ Elwynn Forest 44.9,63.4
- obj: Speak to Sam Sarsparilla near Goldshire.
- chain: preQuestSingle=[21] nextQuestInChain=95998 exclusiveTo=[96628, 96630, 96638, 96652, 96656, 96659] breadcrumbForQuestId=95998

## 97915 Camping 101: Alchemy  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Alchemist Mallory @ Elwynn Forest 39.8,48.2
- obj: Speak with Alchemist Mallory in Elwynn Forest near Stormwind to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Alchemist Mallory L26-26 normal @ Elwynn Forest 39.8,48.2
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96045, 97899, 97927, 97938, 97951, 97963]

## 97916 Camping 101: Blacksmithing  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Smith Argus @ Elwynn Forest 41.7,65.5
- obj: Speak with Smith Argus in Goldshire to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Smith Argus L24-24 normal @ Elwynn Forest 41.7,65.5
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96044, 97900, 97928, 97939, 97952, 97964]

## 97917 Camping 101: Enchanting  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Betty Quin @ Stormwind City 53.0,73.7
- obj: Speak with Betty Quin in Stormwind to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Betty Quin L25-25 normal @ Stormwind City 53.0,73.7
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96059, 97901, 97929, 97940, 97953, 98284, 98286]

## 97918 Camping 101: Engineering  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Sprite Jumpsprocket @ Stormwind City 61.9,30.6
- obj: Speak with Sprite Jumpsprocket in Stormwind to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Sprite Jumpsprocket L24-24 normal @ Stormwind City 61.9,30.6
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96058, 97902, 97930, 97941, 97954, 98285, 98287]

## 97919 Camping 101: First Aid  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Michelle Belle @ Elwynn Forest 43.4,65.5
- obj: Speak with Michelle Belle in Goldshire to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Michelle Belle L11-11 normal @ Elwynn Forest 43.4,65.5
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96047, 97903, 97931, 97942, 97955, 97965]

## 97920 Camping 101: Fishing  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Lee Brown @ Elwynn Forest 47.6,62.3
- obj: Speak with Lee Brown near Goldshire to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Lee Brown L8-8 normal @ Elwynn Forest 47.6,62.3
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96050, 97904, 97932, 97943, 97956, 97967]

## 97921 Camping 101: Herbalism  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Herbalist Pomeroy @ Elwynn Forest 40.0,48.4
- obj: Speak with Herbalist Pomeroy in Elwynn Forest to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Herbalist Pomeroy L10-10 normal @ Elwynn Forest 40.0,48.4
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96055, 97905, 97933, 97944, 97957, 97968]

## 97922 Camping 101: Leatherworking  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Adele Fielder @ Elwynn Forest 46.4,62.0
- obj: Speak with Adele Fielder in Goldshire to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Adele Fielder L22-22 normal @ Elwynn Forest 46.4,62.0
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96031, 97906, 97934, 97946, 97958, 97969]

## 97923 Camping 101: Mining  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Gelman Stonehand @ Stormwind City 59.2,37.8
- obj: Speak with Gelman Stonehand in Stormwind to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Gelman Stonehand L35-35 normal @ Stormwind City 59.2,37.8
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96046, 97907, 97935, 97948, 97959, 97970]

## 97924 Camping 101: Skinning  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Helene Peltskinner @ Elwynn Forest 46.2,62.2
- obj: Speak with Helene Peltskinner in Goldshire to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Helene Peltskinner L12-12 normal @ Elwynn Forest 46.2,62.2
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96056, 97908, 97936, 97949, 97960, 97971]

## 97925 Camping 101: Tailoring  [ql 6 req 4] xp=270 PROF
- start: Sam Sarsaparilla(npc 263399) @ Elwynn Forest 44.9,63.4
- end: Eldrin @ Elwynn Forest 79.2,69.0
- obj: Speak with Eldrin in the Eastvale Logging Camp in Elwynn Forest to learn to craft a camping item for your profession once you have shown proficiency in your skill.
  - kill: Eldrin L22-22 normal @ Elwynn Forest 79.2,69.0
- chain: preQuestSingle=[95998, 96101, 96604, 96605, 96606, 96607, 96608] exclusiveTo=[96057, 96102, 97937, 97950, 97961, 97972, 97973]

## 84 Back to Billy  [ql 6 req 5] xp=135 
- start: "Auntie" Bernice Stonefield(npc 246) @ Elwynn Forest 34.5,84.2
- end: Billy Maclure @ Elwynn Forest 43.1,85.7
- obj: Bring the Pork Belly Pie to Billy Maclure at the Maclure Vineyards.
- chain: preQuestSingle=[86] nextQuestInChain=87

## 85 Lost Necklace  [ql 6 req 5] xp=135 
- start: "Auntie" Bernice Stonefield(npc 246) @ Elwynn Forest 34.5,84.2
- end: Billy Maclure @ Elwynn Forest 43.1,85.7
- obj: Speak with Billy Maclure.
- chain: nextQuestInChain=86

## 86 Pie for Billy  [ql 6 req 5] xp=405 
- start: Billy Maclure(npc 247) @ Elwynn Forest 43.1,85.7
- end: "Auntie" Bernice Stonefield @ Elwynn Forest 34.5,84.2
- obj: Bring 4 Chunks of Boar Meat to Auntie Bernice Stonefield at the Stonefield's Farm.
  - drop:Chunk of Boar Meat: Stonetusk Boar L5-6 normal @ Elwynn Forest 37.7,82.5
  - drop:Chunk of Boar Meat: Longsnout L10-11 normal @ Elwynn Forest 25.0,84.1
  - drop:Chunk of Boar Meat: Goretusk L14-15 normal @ Westfall 44.3,54.4
  - drop:Chunk of Boar Meat: Princess L9-9 normal @ Elwynn Forest 69.7,79.2
  - drop:Chunk of Boar Meat: Porcine Entourage L7-7 normal @ Elwynn Forest 69.7,79.2
  - drop:Chunk of Boar Meat: Young Goretusk L12-13 normal @ Westfall 51.0,30.9
  - drop:Chunk of Boar Meat: Rockhide Boar L7-8 normal @ Elwynn Forest 57.6,78.9
  - drop:Chunk of Boar Meat: Great Goretusk L16-17 normal @ Redridge Mountains 24.2,55.0
- chain: preQuestSingle=[85] nextQuestInChain=84

## 106 Young Lovers  [ql 6 req 5] xp=135 
- start: Maybell Maclure(npc 251) @ Elwynn Forest 43.1,89.6
- end: Tommy Joe Stonefield @ Elwynn Forest 29.8,86.0
- obj: Give Maybell's Love Letter to Tommy Joe Stonefield.
- chain: nextQuestInChain=111

## 107 Note to William  [ql 6 req 5] xp=135 
- start: Gramma Stonefield(npc 248) @ Elwynn Forest 34.9,83.9
- end: William Pestle @ Elwynn Forest 43.3,65.7
- obj: Take Gramma Stonefield's Note to William Pestle.
- chain: preQuestSingle=[111] nextQuestInChain=112

## 111 Speak with Gramma  [ql 6 req 5] xp=135 
- start: Tommy Joe Stonefield(npc 252) @ Elwynn Forest 29.8,86.0
- end: Gramma Stonefield @ Elwynn Forest 34.9,83.9
- obj: Speak with Gramma Stonefield.
- chain: preQuestSingle=[106] nextQuestInChain=107

## 91777 Rare Books  [ql 7 req 1] xp=790 ELITE
- start: Marshal Dughan(npc 240) @ Elwynn Forest 42.1,65.9
- end: Brother Paxton @ Elwynn Forest 49.6,40.4
- obj: Recover "Geomancy for Curious Young Wizards" and "Arcane Explainer: Magical Stuff in Simple Words" and return them to Brother Paxton inside Northshire's Abbey.
  - drop:Geomancy for Curious Young Wizards: Geosculptor Yip L7-7 elite @ Elwynn Forest 61.4,48.9
  - drop:Geomancy for Curious Young Wizards: Kobold Geomancer L7-8 normal @ Elwynn Forest 62.9,55.2
  - drop:Arcane Explainer: Magical Stuff in Simple Words: Mother Fang L7-10 elite @ Elwynn Forest 62.1,48.0
  - drop:Arcane Explainer: Magical Stuff in Simple Words: Kobold Geomancer L7-8 normal @ Elwynn Forest 62.9,55.2
- chain: preQuestSingle=[91775]

## 60 Kobold Candles  [ql 7 req 3] xp=475 ELITE
- start: William Pestle(npc 253) @ Elwynn Forest 43.3,65.7
- end: William Pestle @ Elwynn Forest 43.3,65.7
- obj: Bring 8 Large Candles to William Pestle in Goldshire.
  - drop:Large Candle: Kobold Miner L6-7 normal @ Elwynn Forest 52.9,65.5
  - drop:Large Candle: Goldtooth L8-8 normal @ Elwynn Forest 41.7,78.0
  - drop:Large Candle: Kobold Tunneler L5-6 normal @ Elwynn Forest 39.1,81.7
  - drop:Large Candle: Kobold Geomancer L7-8 normal @ Elwynn Forest 62.9,55.2
  - drop:Large Candle: Nimsy L6-6 elite @ Elwynn Forest 41.6,79.9
  - drop:Large Candle: Geosculptor Yip L7-7 elite @ Elwynn Forest 61.4,48.9
- chain: nextQuestInChain=61

## 61 Shipment to Stormwind  [ql 7 req 3] xp=790 
- start: William Pestle(npc 253) @ Elwynn Forest 43.3,65.7
- end: Morgan Pestle @ Stormwind City 63.2,74.4
- obj: Bring William's Shipment to Morgan Pestle in the Stormwind Trade District.
- chain: preQuestSingle=[60]

## 47 Gold Dust Exchange  [ql 7 req 4] xp=630 ELITE
- start: Remy "Two Times"(npc 241) @ Elwynn Forest 42.1,67.3
- end: Remy "Two Times" @ Elwynn Forest 42.1,67.3
- obj: Bring 10 Gold Dust to Remy "Two Times" in Goldshire. Gold Dust is gathered from Kobolds in Elwynn Forest.
  - drop:Gold Dust: Kobold Miner L6-7 normal @ Elwynn Forest 52.9,65.5
  - drop:Gold Dust: Goldtooth L8-8 normal @ Elwynn Forest 41.7,78.0
  - drop:Gold Dust: Kobold Tunneler L5-6 normal @ Elwynn Forest 39.1,81.7
  - drop:Gold Dust: Kobold Geomancer L7-8 normal @ Elwynn Forest 62.9,55.2
  - drop:Gold Dust: Nimsy L6-6 elite @ Elwynn Forest 41.6,79.9
  - drop:Gold Dust: Geosculptor Yip L7-7 elite @ Elwynn Forest 61.4,48.9

## 62 The Fargodeep Mine  [ql 7 req 4] xp=475 
- start: Marshal Dughan(npc 240) @ Elwynn Forest 42.1,65.9
- end: Marshal Dughan @ Elwynn Forest 42.1,65.9
- obj: Explore the Fargodeep Mine, then return to Marshal Dughan in Goldshire.
- chain: nextQuestInChain=76

## 99127 A Net Disaster  [ql 7 req 4] xp=475 
- start: Jason Mathers(npc 383) @ Elwynn Forest 47.5,62.2
- end: Jason Mathers @ Elwynn Forest 47.5,62.2
- obj: Check the fishing traps in Crystal Lake.
  - loot:Half-Eaten Fish: object Fishing Trap @ Elwynn Forest 48.4,64.4
- chain: nextQuestInChain=99128

## 99128 Slimy Menace  [ql 7 req 4] xp=630 
- start: Jason Mathers(npc 383) @ Elwynn Forest 47.5,62.2
- end: Jason Mathers @ Elwynn Forest 47.5,62.2
- obj: Kill 7 Murlocs and 4 Murloc Streamrunner at Crystal Lake, then return to Jason Mathers.
  - kill: Murloc L6-7 normal @ Elwynn Forest 54.2,66.7
  - kill: Murloc Streamrunner L6-7 normal @ Elwynn Forest 53.9,66.1
- chain: preQuestSingle=[99127] nextQuestInChain=99129

## 99129 A Man About a Murloc  [ql 7 req 4] xp=65 
- start: Jason Mathers(npc 383) @ Elwynn Forest 47.5,62.2
- end: Remy "Two Times" @ Elwynn Forest 42.1,67.3
- obj: Speak with Remy "Two Times" about Jason's murloc problems.
- chain: preQuestSingle=[99128] nextQuestInChain=99130

## 99130 An Enticing Offer  [ql 7 req 4] xp=630 
- start: Remy "Two Times"(npc 241) @ Elwynn Forest 42.1,67.3
- end: Remy "Two Times" @ Elwynn Forest 42.1,67.3
- obj: Collect 6 Vials of Animal Blood and 18 Duskweed Petals for murloc bait, then return to Remy "Two Times" in Goldshire.
  - drop:Vial of Animal Blood: Stonetusk Boar L5-6 normal @ Elwynn Forest 37.7,82.5
  - drop:Vial of Animal Blood: Young Forest Bear L8-9 normal @ Elwynn Forest 60.0,75.4
  - loot:Duskweed Petal: object Overgrown Duskweed @ Elwynn Forest 37.8,86.3
- chain: preQuestSingle=[99129] nextQuestInChain=99131

## 99131 Baited for Success  [ql 7 req 4] xp=65 
- start: Remy "Two Times"(npc 241) @ Elwynn Forest 42.1,67.3
- end: Jason Mathers @ Elwynn Forest 47.5,62.2
- obj: Return to Jason Mathers.
- chain: preQuestSingle=[99130]

## 99143 Bottles and Baubles  [ql 7 req 4] xp=475 
- start: Lee Brown(npc 1651) @ Elwynn Forest 47.6,62.3
- end: Lee Brown @ Elwynn Forest 47.6,62.3
- obj: Collect 6 pieces of shiny junk from the nearby Murloc camp.
  - loot:Shiny Junk: object Junk Pile @ Elwynn Forest 56.0,66.7

## 112 Collecting Kelp  [ql 7 req 5] xp=315 
- start: William Pestle(npc 253) @ Elwynn Forest 43.3,65.7
- end: William Pestle @ Elwynn Forest 43.3,65.7
- obj: Bring 4 Crystal Kelp Fronds to William Pestle in Goldshire.
  - drop:Crystal Kelp Frond: Murloc L6-7 normal @ Elwynn Forest 54.2,66.7
  - drop:Crystal Kelp Frond: Murloc Streamrunner L6-7 normal @ Elwynn Forest 53.9,66.1
- chain: preQuestSingle=[107] nextQuestInChain=114

## 114 The Escape  [ql 7 req 5] xp=790 
- start: William Pestle(npc 253) @ Elwynn Forest 43.3,65.7
- end: Maybell Maclure @ Elwynn Forest 43.1,89.6
- obj: Take the Invisibility Liquor to Maybell Maclure.
- chain: preQuestSingle=[112]

## 91753 An Enchanting Lesson  [ql 7 req 5] xp=475 PROF
- start: Kitta Firewind(npc 11072) @ Elwynn Forest 64.9,70.7
- end: Kitta Firewind @ Elwynn Forest 64.9,70.7
- obj: Kitta Firewind in the Tower of Azora wants you to collect 3 Luminous Residue.
- obj: 

## 91732 Good Steel  [ql 7 req 6] xp=315 
- start: Hagar Lowe(npc 248266) @ Elwynn Forest 82.5,63.8
- end: Hagar Lowe @ Elwynn Forest 82.5,63.8
- obj: Collect 4 Mining Tools from Jasperlode Mine, then return to Hagar Lowe in Eastvale Logging Camp.
  - loot:Mining Tools: object Mining Tools @ Elwynn Forest 61.1,51.7

## 87 Goldtooth  [ql 8 req 5] xp=880 
- start: Billy Maclure(npc 247) @ Elwynn Forest 43.1,85.7
- end: "Auntie" Bernice Stonefield @ Elwynn Forest 34.5,84.2
- obj: Bring Bernice's Necklace to "Auntie" Bernice Stonefield at the Stonefield Farm.
  - drop:Bernice's Necklace: Goldtooth L8-8 normal @ Elwynn Forest 41.7,78.0
- chain: preQuestSingle=[84]

## 91751 Rough Wolf Pelts  [ql 8 req 5] xp=700 PROF
- start: Helene Peltskinner(npc 6306) @ Elwynn Forest 46.2,62.2
- end: Helene Peltskinner @ Elwynn Forest 46.2,62.2
- obj: Skin wolves around Elwynn Forest to obtain 7 Rough Wolf Pelts, then deliver them to Helene Peltskinner near Goldshire.
  - drop:Rough Wolf Pelt: Prowler L9-10 normal @ Elwynn Forest 80.5,66.7
  - drop:Rough Wolf Pelt: Gray Forest Wolf L7-8 normal @ Elwynn Forest 65.3,64.4

## 91723 Delicate Instruments  [ql 8 req 6] xp=530 
- start: Hamish Bergwort(npc 248242) @ Elwynn Forest 65.1,69.8
- end: Hamish Bergwort @ Elwynn Forest 65.1,69.8
- obj: Kill 8 Kobold Geomancers in Jasperlode Mine, then return to Hamish Bergwort in the Tower of Azora.
  - kill: Kobold Geomancer L7-8 normal @ Elwynn Forest 62.9,55.2
- chain: nextQuestInChain=91724

## 83 Red Linen Goods  [ql 9 req 4] xp=780 
- start: Sara Timberlain(npc 278) @ Elwynn Forest 79.5,68.8
- end: Sara Timberlain @ Elwynn Forest 79.5,68.8
- obj: Bring 6 Red Linen Bandanas to Sara Timberlain at the Eastvale Logging Camp.
  - drop:Red Linen Bandana: Defias Bandit L8-9 normal @ Elwynn Forest 49.7,70.8
  - drop:Red Linen Bandana: Morgan the Collector L10-10 normal @ Elwynn Forest 71.1,80.7
  - drop:Red Linen Bandana: Defias Rogue Wizard L9-10 normal @ Elwynn Forest 64.4,54.6
  - drop:Red Linen Bandana: Defias Ambusher L8-9 normal @ Elwynn Forest 34.1,55.6
  - drop:Red Linen Bandana: Erlan Drudgemoor L8-8 normal @ Elwynn Forest 71.0,80.6
  - drop:Red Linen Bandana: Surena Caledon L9-9 normal @ Elwynn Forest 71.0,80.8
  - drop:Red Linen Bandana: Defias Dockmaster L10-10 normal @ Elwynn Forest 48.1,87.0
  - drop:Red Linen Bandana: Defias Bodyguard L10-10 normal @ Elwynn Forest 48.2,87.4

## 5545 A Bundle of Trouble  [ql 9 req 5] xp=780 
- start: Supervisor Raelen(npc 10616) @ Elwynn Forest 81.4,66.1
- end: Supervisor Raelen @ Elwynn Forest 81.4,66.1
- obj: Bring 8 Bundles of Wood to Raelen at the Eastvale Logging Camp.
  - loot:Bundle of Wood: object Bundle of Wood @ Elwynn Forest 80.3,59.7

## 88 Princess Must Die!  [ql 9 req 6] xp=780 
- start: Ma Stonefield(npc 244) @ Elwynn Forest 34.7,84.5
- end: Ma Stonefield @ Elwynn Forest 34.7,84.5
- obj: Kill Princess, grab her collar, then bring it back to Ma Stonefield at the Stonefield Farm.
  - drop:Brass Collar: Princess L9-9 normal @ Elwynn Forest 69.7,79.2

## 76 The Jasperlode Mine  [ql 10 req 4] xp=840 
- start: Marshal Dughan(npc 240) @ Elwynn Forest 42.1,65.9
- end: Marshal Dughan @ Elwynn Forest 42.1,65.9
- obj: Explore the Jasperlode Mine, then report back to Marshal Dughan in Goldshire.
- chain: preQuestSingle=[62] nextQuestInChain=239

## 11 Riverpaw Gnoll Bounty  [ql 10 req 6] xp=840 
- start: Deputy Rainer(npc 963) @ Elwynn Forest 24.2,74.5
- end: Deputy Rainer @ Elwynn Forest 24.2,74.5
- obj: Bring 8 Painted Gnoll Armbands to Deputy Rainer at the Barracks.
  - drop:Painted Gnoll Armband: Riverpaw Runt L8-9 normal @ Elwynn Forest 47.8,64.7
  - drop:Painted Gnoll Armband: Riverpaw Outrunner L9-10 normal @ Elwynn Forest 46.0,67.3
- chain: preQuestSingle=[76] breadcrumbs=[239]

## 239 Westbrook Garrison Needs Help!  [ql 10 req 6] xp=210 
- start: Marshal Dughan(npc 240) @ Elwynn Forest 42.1,65.9
- end: Deputy Rainer @ Elwynn Forest 24.2,74.5
- obj: Go to the Westbrook Garrison and speak with Deputy Rainer.
- chain: preQuestSingle=[76] nextQuestInChain=11 breadcrumbForQuestId=11

## 95771 A Taste of Darkness  [ql 10 req 6] xp=None CLASS:2
- start: Ada Gelhardt(npc 205153) @ Duskwood 4.4,28.4
- end: Ada Gelhardt @ Duskwood 4.4,28.4

## 35 Further Concerns  [ql 10 req 7] xp=420 
- start: Marshal Dughan(npc 240) @ Elwynn Forest 42.1,65.9
- end: Guard Thomas @ Elwynn Forest 74.0,72.2
- obj: Marshal Dughan wants you to speak with Guard Thomas.
- chain: preQuestSingle=[40] nextQuestInChain=37

## 37 Find the Lost Guards  [ql 10 req 7] xp=210 
- start: Guard Thomas(npc 261) @ Elwynn Forest 74.0,72.2
- end: A half-eaten body @ Elwynn Forest 72.7,60.3
- obj: Guard Thomas wants you to travel north up the river and search for the two lost guards, Rolf and Malakai.
- chain: preQuestSingle=[35] nextQuestInChain=45

## 39 Deliver Thomas' Report  [ql 10 req 7] xp=1050 
- start: Guard Thomas(npc 261) @ Elwynn Forest 74.0,72.2
- end: Marshal Dughan @ Elwynn Forest 42.1,65.9
- obj: Report to Marshal Dughan in Goldshire.
- chain: preQuestSingle=[71] nextQuestInChain=59

## 40 A Fishy Peril  [ql 10 req 7] xp=85 
- start: Remy "Two Times"(npc 241) @ Elwynn Forest 42.1,67.3
- end: Marshal Dughan @ Elwynn Forest 42.1,65.9
- obj: Remy "Two Times" wants you to speak with Marshal Dughan in Goldshire.
- chain: nextQuestInChain=35

## 45 Discover Rolf's Fate  [ql 10 req 7] xp=420 
- start: A half-eaten body(object 55) @ Elwynn Forest 72.7,60.3
- end: Rolf's corpse @ Elwynn Forest 79.8,55.5
- obj: Search the murloc village for Rolf, or signs of his death.
- chain: preQuestSingle=[37] nextQuestInChain=71

## 46 Bounty on Murlocs  [ql 10 req 7] xp=840 ELITE
- start: Guard Thomas(npc 261) @ Elwynn Forest 74.0,72.2
- end: Guard Thomas @ Elwynn Forest 74.0,72.2
- obj: Bring 8 Torn Murloc Fins to Guard Thomas at the east Elwynn bridge.
  - drop:Torn Murloc Fin: Murloc Forager L9-10 normal @ Elwynn Forest 74.9,63.7
  - drop:Torn Murloc Fin: Murloc Lurker L9-10 normal @ Elwynn Forest 79.2,69.5
  - drop:Torn Murloc Fin: Croaky L11-11 elite @ Elwynn Forest 76.3,84.4
  - drop:Torn Murloc Fin: Elder Finseer L11-11 rare @ Elwynn Forest 79.2,54.0
- chain: preQuestSingle=[39]

## 52 Protect the Frontier  [ql 10 req 7] xp=630 
- start: Guard Thomas(npc 261) @ Elwynn Forest 74.0,72.2
- end: Guard Thomas @ Elwynn Forest 74.0,72.2
- obj: Kill 8 Prowlers and 5 Young Forest Bears, and then return to Guard Thomas at the east Elwynn bridge.
  - kill: Prowler L9-10 normal @ Elwynn Forest 80.5,66.7
  - kill: Young Forest Bear L8-9 normal @ Elwynn Forest 60.0,75.4

## 59 Cloth and Leather Armor  [ql 10 req 7] xp=210 
- start: Marshal Dughan(npc 240) @ Elwynn Forest 42.1,65.9
- end: Sara Timberlain @ Elwynn Forest 79.5,68.8
- obj: Give Sara Timberlain the Stormwind Armor Marker.
- chain: preQuestSingle=[39]

## 71 Report to Thomas  [ql 10 req 7] xp=210 
- start: Rolf's corpse(object 56) @ Elwynn Forest 79.8,55.5
- end: Guard Thomas @ Elwynn Forest 74.0,72.2
- obj: Deliver Rolf and Malakai's Medallions to Guard Thomas at the eastern Elwynn bridge.
- chain: preQuestSingle=[45] nextQuestInChain=39

## 123 The Collector  [ql 10 req 7] xp=210 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Marshal Dughan @ Elwynn Forest 42.1,65.9
- obj: Go to Marshal Dughan in Goldshire and give him The Collector's Schedule.
- chain: nextQuestInChain=147

## 147 Manhunt  [ql 10 req 7] xp=840 
- start: Marshal Dughan(npc 240) @ Elwynn Forest 42.1,65.9
- end: Marshal Dughan @ Elwynn Forest 42.1,65.9
- obj: Find and kill "the Collector" then return to Marshal Dughan with The Collector's Ring.
  - drop:The Collector's Ring: Morgan the Collector L10-10 normal @ Elwynn Forest 71.1,80.7
- chain: preQuestSingle=[123]

## 91724 Delicate Instruments  [ql 10 req 7] xp=840 
- start: Hamish Bergwort(npc 248242) @ Elwynn Forest 65.1,69.8
- end: Hamish Bergwort @ Elwynn Forest 65.1,69.8
- obj: Kill 8 Defias Rogue Wizards at Stone Cairn Lake, then return to Hamish Bergwort in the Tower of Azora.
  - kill: Defias Rogue Wizard L9-10 normal @ Elwynn Forest 64.4,54.6
- chain: preQuestSingle=[91723]

## 91725 Stolen Enchanting Supplies  [ql 10 req 7] xp=630 
- start: Blixie Fitzwink(npc 248248) @ Elwynn Forest 63.2,72.6
- end: Blixie Fitzwink @ Elwynn Forest 63.2,72.6
- obj: Collect 5 Stolen Enchanting Supplies from gnoll camps around Stone Cairn Lake, then return to Blixie Fitzwink near the Tower of Azora.
  - loot:Stolen Enchanting Supplies: object Stolen Enchanting Supplies @ Elwynn Forest 67.5,42.0

## 91733 Downstream  [ql 10 req 7] xp=630 
- start: Ormin Pelford(npc 248265) @ Elwynn Forest 76.5,71.9
- end: Ormin Pelford @ Elwynn Forest 76.5,71.9
- obj: Collect the Waterlogged Axe, Waterlogged Saw, and Waterlogged Toolbox that have washed downstream from Eastvale Logging Camp, then return to Ormin Pelford.
  - loot:Waterlogged Axe: object Waterlogged Axe @ Elwynn Forest 76.7,82.5
  - loot:Waterlogged Saw: object Waterlogged Saw @ Elwynn Forest 74.2,76.4
  - loot:Waterlogged Toolbox: object Waterlogged Toolbox @ Elwynn Forest 77.3,86.8

## 91738 An Apple Treat  [ql 10 req 7] xp=630 
- start: Sergeant De Vries(npc 955) @ Elwynn Forest 24.1,73.2
- end: Sergeant De Vries @ Elwynn Forest 24.1,73.2

## 109 Report to Gryan Stoutmantle  [ql 10 req 9] xp=630 
- start: Farmer Saldean(npc 233) @ Westfall 56.0,31.2; Farmer Furlbrow(npc 237) @ Westfall 60.0,19.4; Marshal Dughan(npc 240) @ Elwynn Forest 42.1,65.9; Guard Thomas(npc 261) @ Elwynn Forest 74.0,72.2; Marshal Haggard(npc 294) @ Elwynn Forest 84.6,69.4; Deputy Rainer(npc 963) @ Elwynn Forest 24.2,74.5
- end: Gryan Stoutmantle @ Westfall 56.3,47.5
- obj: Talk to Gryan Stoutmantle. He usually can be found in the stone tower on Sentinel Hill, just off the road, in the middle of Westfall.

## 1638 A Warrior's Training  [ql 10 req 10] xp=85 CLASS:1
- start: Lyria Du Lac(npc 913) @ Elwynn Forest 41.1,65.8; Ilsa Corbin(npc 5480) @ Stormwind City 80.4,59.8
- end: Harry Burlguard @ Stormwind City 77.1,53.3
- obj: Speak with Harry Burlguard.
- chain: exclusiveTo=[1678, 1683, 1639]

## 1667 Dead-tooth Jack  [ql 10 req 10] xp=840 CLASS:1
- start: Marshal Haggard(npc 294) @ Elwynn Forest 84.6,69.4
- end: Marshal Haggard @ Elwynn Forest 84.6,69.4
- obj: Retrieve Haggard's Badge from Dead-tooth Jack's camp, and return to Marshal Haggard.
  - loot:Marshal Haggard's Badge: object Dead-tooth's Strongbox @ Elwynn Forest 89.3,78.9
- chain: preQuestSingle=[1666]

## 1685 Gakin's Summons  [ql 10 req 10] xp=420 CLASS:256
- start: Remen Marcot(npc 6121) @ Elwynn Forest 44.5,66.3
- end: Gakin the Darkbinder @ Stormwind City 39.2,85.2
- obj: Report to Gakin the Darkbinder in the Mage Quarter of Stormwind.
- chain: nextQuestInChain=1688 breadcrumbForQuestId=1688

## 1860 Speak with Jennea  [ql 10 req 10] xp=420 CLASS:128 RACE:65
- start: Zaldimar Wefhellt(npc 328) @ Elwynn Forest 43.2,66.2
- end: Jennea Cannon @ Stormwind City 49.6,85.8
- obj: Speak with Jennea Cannon in Stormwind.
- chain: nextQuestInChain=1861 exclusiveTo=[1880] breadcrumbForQuestId=1861

## 2205 Seek out SI: 7  [ql 10 req 10] xp=210 CLASS:8
- start: Keryn Sylvius(npc 917) @ Elwynn Forest 43.9,65.9
- end: Master Mathias Shaw @ Stormwind City 78.3,70.7
- obj: Deliver Keryn Sylvius's package to Master Mathias Shaw at the Stormwind Barracks.
- chain: nextQuestInChain=2206

## 5628 Returning Home  [ql 10 req 10] xp=210 CLASS:16 RACE:8
- start: Priestess Josetta(npc 377) @ Elwynn Forest 43.3,65.7
- end: Priestess Alathea @ Darnassus 39.5,81.2
- obj: Speak to Priestess Alathea in Darnassus.
- chain: exclusiveTo=[5627, 5629, 5630, 5631, 5632, 5633]

## 5635 Desperate Prayer  [ql 10 req 10] xp=210 CLASS:16 RACE:4
- start: Priestess Josetta(npc 377) @ Elwynn Forest 43.3,65.7
- end: High Priestess Laurena @ Stormwind City 49.5,44.6
- obj: Speak to High Priestess Laurena in Stormwind.
- chain: exclusiveTo=[5634, 5636, 5637, 5638, 5639, 5640]

## 94774 Divine Grace  [ql 10 req 10] xp=210 CLASS:16 RACE:1
- start: Priestess Josetta(npc 377) @ Elwynn Forest 43.3,65.7
- end: High Priestess Laurena @ Stormwind City 49.5,44.6
- obj: Speak to High Priestess Laurena in Stormwind.
- chain: exclusiveTo=[94773, 94775, 94776, 94777, 94778, 94779]

## 94792 Taming the Beast  [ql 10 req 10] xp=840 CLASS:4
- start: Josephine Carson(npc 251507) @ Elwynn Forest 41.1,66.2
- end: Josephine Carson @ Elwynn Forest 41.1,66.2
- obj: Use the Taming Rod to tame a Rockhide Boar. Practice your skills, then return the Taming Rod to Josephine Carson.
  - kill: Rockhide Boar L7-8 normal @ Elwynn Forest 57.6,78.9
- chain: nextQuestInChain=94863

## 94793 Training the Beast  [ql 10 req 10] xp=420 CLASS:4
- start: Josephine Carson(npc 251507) @ Elwynn Forest 41.1,66.2
- end: Isaac Chan @ Elwynn Forest 41.8,66.4
- obj: Speak to Isaac Chan in Goldshire.
- chain: preQuestSingle=[94864]

## 94822 Confounding Flash  [ql 10 req 10] xp=210 CLASS:16 RACE:64
- start: Priestess Josetta(npc 377) @ Elwynn Forest 43.3,65.7
- end: High Priestess Mims @ Dun Morogh 55.0,22.4
- obj: Speak to High Priestess Mims in Ironforge.
- chain: exclusiveTo=[94817, 94821, 94823, 94824, 94825, 94826]

## 94863 Taming the Beast  [ql 10 req 10] xp=840 CLASS:4
- start: Josephine Carson(npc 251507) @ Elwynn Forest 41.1,66.2
- end: Josephine Carson @ Elwynn Forest 41.1,66.2
- obj: Use the Taming Rod to tame a Gray Forest Wolf. Practice your skills, then return the Taming Rod to Josephine Carson.
  - kill: Gray Forest Wolf L7-8 normal @ Elwynn Forest 65.3,64.4
- chain: preQuestSingle=[94792] nextQuestInChain=94864

## 94864 Taming the Beast  [ql 10 req 10] xp=840 CLASS:4
- start: Josephine Carson(npc 251507) @ Elwynn Forest 41.1,66.2
- end: Josephine Carson @ Elwynn Forest 41.1,66.2
- obj: Use the Taming Rod to tame a Young Forest Bear. Practice your skills, then return the Taming Rod to Josephine Carson.
  - kill: Young Forest Bear L8-9 normal @ Elwynn Forest 60.0,75.4
- chain: preQuestSingle=[94863] nextQuestInChain=94793

## 176 WANTED: "Hogger"  [ql 11 req 5] xp=880 ELITE
- start: Wanted Poster(object 68) @ Elwynn Forest 24.6,74.7; Wanted Poster(object 156561) @ Elwynn Forest 24.6,78.2
- end: Marshal Dughan @ Elwynn Forest 42.1,65.9
- obj: Slay the gnoll Hogger and bring his Huge Gnoll Claw to Marshal Dughan.
  - drop:Huge Gnoll Claw: Hogger L11-11 elite @ Elwynn Forest 25.0,92.9

## 91740 Croaky's Head  [ql 11 req 7] xp=880 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Merell Ross @ Elwynn Forest 84.8,79.3
- obj: Deliver Croaky's Head to Merell Ross at Ridgepoint Tower.

## 91746 Elmpaw's Head  [ql 12 req 7] xp=910 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Helene Peltskinner @ Elwynn Forest 46.2,62.2
- obj: Deliver Elmpaw's Head to Helene Peltskinner near Goldshire.

## 2998 Tome of Divinity  [ql 12 req 12] xp=225 CLASS:2 RACE:1
- start: Brother Wilhelm(npc 927) @ Elwynn Forest 41.1,66.0
- end: Duthorian Rall @ Stormwind City 50.5,47.5
- obj: Speak to Duthorian Rall in Stormwind.
- chain: nextQuestInChain=1642 exclusiveTo=[3681] breadcrumbForQuestId=1642

## 1787 The Tome of Divinity  [ql 13 req 12] xp=680 CLASS:2 RACE:1
- start: Henze Faulk(npc 6172) @ Elwynn Forest 72.6,51.4
- end: Gazin Tenorm @ Stormwind City 49.5,45.0
- obj: Retrieve a Defias Script from the Defias Rogue Wizards in Elwynn, and return to Gazin Tenorm in Stormwind.
  - drop:Defias Script: Defias Rogue Wizard L9-10 normal @ Elwynn Forest 64.4,54.6
  - drop:Defias Script: Defias Bodyguard L10-10 normal @ Elwynn Forest 48.2,87.4
- chain: preQuestSingle=[1786] nextQuestInChain=1788

## 1097 Elmore's Task  [ql 15 req 9] xp=105 
- start: Verner Osgood(npc 415) @ Redridge Mountains 25.9,47.3; Smith Argus(npc 514) @ Elwynn Forest 41.7,65.5
- end: Grimand Elmore @ Stormwind City 59.7,33.8
- obj: Speak with Grimand Elmore.
- chain: nextQuestInChain=353 breadcrumbForQuestId=353

## 1919 Report to Jennea  [ql 15 req 15] xp=105 CLASS:128 RACE:65
- start: Zaldimar Wefhellt(npc 328) @ Elwynn Forest 43.2,66.2; Magis Sparkmantle(npc 1228) @ Dun Morogh 47.5,52.1; Dink(npc 7312) @ Ironforge 27.2,8.6
- end: Jennea Cannon @ Stormwind City 49.6,85.8
- obj: Speak with Jennea Cannon in Stormwind.
- chain: nextQuestInChain=1920 breadcrumbForQuestId=1920

## 2300 SI:7  [ql 16 req 16] xp=115 CLASS:8
- start: Keryn Sylvius(npc 917) @ Elwynn Forest 43.9,65.9
- end: Renzik "The Shiv" @ Stormwind City 78.3,71.1
- obj: Travel to Stormwind and seek out Renzik "The Shiv."
- obj: 

## 119 Return to Verner  [ql 18 req 13] xp=680 
- start: Smith Argus(npc 514) @ Elwynn Forest 41.7,65.5
- end: Verner Osgood @ Redridge Mountains 25.9,47.3
- obj: Return to Verner Osgood in Redridge. Give him the Crate of Horseshoes.
- chain: preQuestSingle=[118]

## 79092 Archmage Theocritus' Research Journal  [ql 20 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Library Book(object 386759) @ Elwynn Forest 65.4,70.1
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Archmage Theocritus' Research Journal: object Library Book @ Elwynn Forest 65.4,70.1

## 94 A Watchful Eye  [ql 21 req 20] xp=1250 
- start: Theocritus(npc 313) @ Elwynn Forest 65.2,69.7
- end: Old Lion Statue @ Redridge Mountains 79.4,46.8
- obj: Take the Glyph of Azora to the Lion Statue near the Tower of Ilgalar in Redridge.
- chain: nextQuestInChain=248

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

## 249 Morganth  [ql 27 req 20] xp=2750 ELITE
- start: Theocritus(npc 313) @ Elwynn Forest 65.2,69.7; Old Lion Statue(object 31) @ Redridge Mountains 79.4,46.8
- end: Theocritus @ Elwynn Forest 65.2,69.7
- obj: Defeat Morganth.
- obj: 
  - drop:Pendant of Shadow: Morganth L26-26 elite @ Redridge Mountains 75.0,49.5
- chain: preQuestSingle=[248]

## 70 The Legend of Stalvan  [ql 28 req 22] xp=1700 
- start: Innkeeper Farley(npc 295) @ Elwynn Forest 43.8,65.8
- end: Caretaker Folsom @ Stormwind City 42.5,72.4
- obj: Retrieve Stalvan's Undelivered Letter from the chest and deliver it to the Canal District in Stormwind.
  - loot:An Undelivered Letter: object Storage Chest @ Elwynn Forest 44.3,65.8
- chain: preQuestSingle=[69] nextQuestInChain=72

## 75 The Legend of Stalvan  [ql 28 req 22] xp=1150 
- start: Marshal Haggard(npc 294) @ Elwynn Forest 84.6,69.4
- end: Marshal Haggard @ Elwynn Forest 84.6,69.4
- obj: Marshal Haggard wants you to check the chest upstairs for the Faded Journal Page.
  - loot:A Faded Journal Page: object Marshal Haggard's Chest @ Elwynn Forest 85.7,69.5
- chain: preQuestSingle=[74] nextQuestInChain=78

## 78 The Legend of Stalvan  [ql 28 req 22] xp=570 
- start: Marshal Haggard(npc 294) @ Elwynn Forest 84.6,69.4
- end: Tavernkeep Smitts @ Duskwood 73.8,44.5
- obj: Take the Faded Journal Page to Tavernkeep Smitts.
- chain: preQuestSingle=[75] nextQuestInChain=79

## 97045 Your First Horse  [ql 40 req 40] xp=None RACE:1
- start: Katie Hunter(npc 384) @ Elwynn Forest 84.2,65.5
- end: Katie Hunter @ Elwynn Forest 84.2,65.5
- obj: Inspect the riding horses to choose your first mount.
  - kill: Pinto L1-1 normal @ Elwynn Forest 84.0,64.9
  - kill: Brown Horse L1-1 normal @ Elwynn Forest 84.2,64.6
  - kill: Chestnut Mare L1-1 normal @ Elwynn Forest 84.8,64.9
- chain: exclusiveTo=[95511, 96982, 96989, 96994, 96996, 96997, 97017, 97046, 97171, 97446, 98166, 99326]

## 97170 Learning to Ride  [ql 40 req 40] xp=None RACE:1
- start: Randal Hunter(npc 4732) @ Elwynn Forest 84.3,64.9
- end: Katie Hunter @ Elwynn Forest 84.2,65.5
- obj: Learn the Apprentice Riding skill from Randal Hunter.
  - kill: Randal Hunter L10-10 normal @ Elwynn Forest 84.3,64.9
- chain: exclusiveTo=[97018, 97074, 97188, 97194, 97200, 97203, 97204, 97205]

## 7881 Carnival Boots  [ql 60 req 1] xp=None REPEAT
- start: Chronos(npc 14833) @ Elwynn Forest 43.6,70.8
- end: Chronos @ Elwynn Forest 43.6,70.8

## 7889 Coarse Weightstone  [ql 60 req 1] xp=None REPEAT
- start: Kerri Hicks(npc 14832) @ Elwynn Forest 40.5,69.9
- end: Kerri Hicks @ Elwynn Forest 40.5,69.9

## 7894 Copper Modulator  [ql 60 req 1] xp=None REPEAT ELITE
- start: Rinling(npc 14841) @ Elwynn Forest 41.7,70.7
- end: Rinling @ Elwynn Forest 41.7,70.7
  - drop:Copper Modulator: Harvest Golem L11-12 normal @ Westfall 45.3,43.1
  - drop:Copper Modulator: Harvest Watcher L14-15 normal @ Westfall 45.9,37.4
  - drop:Copper Modulator: Harvest Reaper L17-18 normal @ Westfall 63.8,60.8
  - drop:Copper Modulator: Murloc Hunter L16-17 normal @ Westfall 27.2,45.2
  - drop:Copper Modulator: Rusty Harvest Golem L9-10 normal @ Westfall 56.2,21.9
  - drop:Copper Modulator: Foe Reaper 4000 L20-20 rare @ Westfall 48.5,46.8
  - drop:Copper Modulator: Defias Pillager L14-15 normal @ Westfall 38.5,60.7
  - drop:Copper Modulator: Defias Looter L13-14 normal @ Westfall 38.7,59.8

## 7899 Small Furry Paws  [ql 60 req 1] xp=None REPEAT
- start: Yebb Neblegear(npc 14829) @ Elwynn Forest 40.2,69.5
- end: Yebb Neblegear @ Elwynn Forest 40.2,69.5
  - drop:Small Furry Paw: Moonstalker L14-15 normal @ Darkshore 44.6,54.0
  - drop:Small Furry Paw: Moonstalker Runt L16-17 normal @ Darkshore 44.2,43.0
  - drop:Small Furry Paw: Moonstalker Matriarch L19-20 normal @ Darkshore 47.9,57.2
  - drop:Small Furry Paw: Shadowclaw L13-13 rare @ Darkshore 40.3,40.5
  - drop:Small Furry Paw: Moonstalker Sire L17-18 normal @ Darkshore 42.6,78.0
  - drop:Small Furry Paw: Savannah Patriarch L15-16 normal @ The Barrens 47.1,17.8
  - drop:Small Furry Paw: Savannah Highmane L12-13 normal @ The Barrens 52.1,23.3
  - drop:Small Furry Paw: Savannah Huntress L11-12 normal @ The Barrens 52.2,24.7

## 7946 Spawn of Jubjub  [ql 60 req 1] xp=None REPEAT ELITE
- start: Morja(npc 14871) @ Elwynn Forest 43.3,70.3
- end: Morja @ Elwynn Forest 43.3,70.3
  - drop:Dark Iron Ale Mug: Whit Wantmal L27-27 normal @ Duskwood 79.0,44.4
  - drop:Dark Iron Ale Mug: Anvilrage Officer L53-54 elite @ ?
  - drop:Dark Iron Ale Mug: Grim Patron L48-52 normal @ ?
  - drop:Dark Iron Ale Mug: Guzzling Patron L48-52 normal @ ?
  - drop:Dark Iron Ale Mug: Hammered Patron L48-52 elite @ ?
  - drop:Dark Iron Ale Mug: Ribbly's Crony L48-52 elite @ ?
  - loot:Dark Iron Ale Mug: object Dark Iron Ale Mug @ ?
  - loot:Dark Iron Ale Mug: object Grim Guzzler Boar @ ?

## 8649 Stormbrow the Elder  [ql 60 req 1] xp=None 
- start: Elder Stormbrow(npc 15565) @ Elwynn Forest 39.8,63.7
- end: Elder Stormbrow @ Elwynn Forest 39.8,63.7

## 7930 5 Tickets - Darkmoon Flower  [ql 60 req 6] xp=None REPEAT
- start: Gelvas Grimegate(npc 14828) @ Elwynn Forest 41.5,68.9
- end: Gelvas Grimegate @ Elwynn Forest 41.5,68.9

## 7934 50 Tickets - Darkmoon Storage Box  [ql 60 req 6] xp=None REPEAT
- start: Gelvas Grimegate(npc 14828) @ Elwynn Forest 41.5,68.9
- end: Gelvas Grimegate @ Elwynn Forest 41.5,68.9

## 7882 Carnival Jerkins  [ql 60 req 10] xp=None REPEAT
- start: Chronos(npc 14833) @ Elwynn Forest 43.6,70.8
- end: Chronos @ Elwynn Forest 43.6,70.8

## 7890 Heavy Grinding Stone  [ql 60 req 10] xp=None REPEAT
- start: Kerri Hicks(npc 14832) @ Elwynn Forest 40.5,69.9
- end: Kerri Hicks @ Elwynn Forest 40.5,69.9

## 7895 Whirring Bronze Gizmo  [ql 60 req 10] xp=None REPEAT ELITE
- start: Rinling(npc 14841) @ Elwynn Forest 41.7,70.7
- end: Rinling @ Elwynn Forest 41.7,70.7
  - drop:Whirring Bronze Gizmo: Blackrock Tracker L23-24 normal @ Redridge Mountains 28.6,10.7
  - drop:Whirring Bronze Gizmo: Scarlet Paladin L55-56 elite @ Western Plaguelands 44.1,16.1
  - drop:Whirring Bronze Gizmo: Narillasanz L44-44 rare-elite @ Alterac Mountains 73.7,65.3
  - drop:Whirring Bronze Gizmo: Daggerspine Raider L38-39 normal @ Arathi Highlands 22.1,87.1
  - drop:Whirring Bronze Gizmo: Stonevault Brawler L43-44 elite @ ?

## 7900 Torn Bear Pelts  [ql 60 req 10] xp=None REPEAT
- start: Yebb Neblegear(npc 14829) @ Elwynn Forest 40.2,69.5
- end: Yebb Neblegear @ Elwynn Forest 40.2,69.5
  - drop:Torn Bear Pelt: Gray Bear L21-22 normal @ Hillsbrad Foothills 50.0,31.1
  - drop:Torn Bear Pelt: Vicious Gray Bear L22-23 normal @ Hillsbrad Foothills 51.1,40.5
  - drop:Torn Bear Pelt: Elder Gray Bear L25-26 normal @ Hillsbrad Foothills 57.1,48.7
  - drop:Torn Bear Pelt: Ashenvale Bear L21-22 normal @ Ashenvale 46.4,58.9
  - drop:Torn Bear Pelt: Elder Ashenvale Bear L25-26 normal @ Ashenvale 67.2,56.6
  - drop:Torn Bear Pelt: Giant Ashenvale Bear L29-30 normal @ Ashenvale 84.8,47.4
  - drop:Torn Bear Pelt: Ursol'lok L31-31 rare @ Ashenvale 83.4,48.5
  - drop:Torn Bear Pelt: Ursangous L25-25 normal @ Ashenvale 39.8,65.2

## 7931 5 Tickets - Minor Darkmoon Prize  [ql 60 req 15] xp=None REPEAT
- start: Gelvas Grimegate(npc 14828) @ Elwynn Forest 41.5,68.9
- end: Gelvas Grimegate @ Elwynn Forest 41.5,68.9

## 7883 The World's Largest Gnome!  [ql 60 req 20] xp=None REPEAT
- start: Chronos(npc 14833) @ Elwynn Forest 43.6,70.8
- end: Chronos @ Elwynn Forest 43.6,70.8

## 7891 Green Iron Bracers  [ql 60 req 20] xp=None REPEAT
- start: Kerri Hicks(npc 14832) @ Elwynn Forest 40.5,69.9
- end: Kerri Hicks @ Elwynn Forest 40.5,69.9

## 7896 Green Fireworks  [ql 60 req 20] xp=None REPEAT
- start: Rinling(npc 14841) @ Elwynn Forest 41.7,70.7
- end: Rinling @ Elwynn Forest 41.7,70.7

## 7901 Soft Bushy Tails  [ql 60 req 20] xp=None REPEAT ELITE
- start: Yebb Neblegear(npc 14829) @ Elwynn Forest 40.2,69.5
- end: Yebb Neblegear @ Elwynn Forest 40.2,69.5
  - drop:Soft Bushy Tail: Crag Coyote L35-36 normal @ Badlands 51.1,38.6
  - drop:Soft Bushy Tail: Feral Crag Coyote L37-38 normal @ Badlands 56.7,60.8
  - drop:Soft Bushy Tail: Elder Crag Coyote L38-40 normal @ Badlands 28.1,63.5
  - drop:Soft Bushy Tail: Scarlet Tracking Hound L33-33 elite @ ?
  - drop:Soft Bushy Tail: Maraudine Bonepaw L37-38 normal @ Desolace 39.6,61.4
  - drop:Soft Bushy Tail: Magram Bonepaw L37-38 normal @ Desolace 69.4,76.3
  - drop:Soft Bushy Tail: Mana Eater L37-38 normal @ Desolace 52.2,68.1
  - drop:Soft Bushy Tail: Mage Hunter L38-39 normal @ Desolace 55.8,76.0

## 7935 10 Tickets - Last Month's Mutton  [ql 60 req 25] xp=None REPEAT
- start: Gelvas Grimegate(npc 14828) @ Elwynn Forest 41.5,68.9
- end: Gelvas Grimegate @ Elwynn Forest 41.5,68.9

## 7884 Crocolisk Boy and the Bearded Murloc  [ql 60 req 30] xp=None REPEAT
- start: Chronos(npc 14833) @ Elwynn Forest 43.6,70.8
- end: Chronos @ Elwynn Forest 43.6,70.8

## 7892 Big Black Mace  [ql 60 req 30] xp=None REPEAT
- start: Kerri Hicks(npc 14832) @ Elwynn Forest 40.5,69.9
- end: Kerri Hicks @ Elwynn Forest 40.5,69.9

## 7897 Mechanical Repair Kits  [ql 60 req 30] xp=None REPEAT
- start: Rinling(npc 14841) @ Elwynn Forest 41.7,70.7
- end: Rinling @ Elwynn Forest 41.7,70.7

## 7902 Vibrant Plumes  [ql 60 req 30] xp=None REPEAT ELITE
- start: Yebb Neblegear(npc 14829) @ Elwynn Forest 40.2,69.5
- end: Yebb Neblegear @ Elwynn Forest 40.2,69.5
  - drop:Vibrant Plume: Carrion Vulture L50-52 normal @ Western Plaguelands 31.1,58.5
  - drop:Vibrant Plume: Vicious Owlbeast L42-43 normal @ The Hinterlands 30.3,57.3
  - drop:Vibrant Plume: Primitive Owlbeast L44-45 normal @ The Hinterlands 42.4,53.2
  - drop:Vibrant Plume: Savage Owlbeast L46-47 normal @ The Hinterlands 58.0,50.4
  - drop:Vibrant Plume: Zaricotl L55-56 rare-elite @ Badlands 42.0,60.7
  - drop:Vibrant Plume: Screeching Harpy L28-29 normal @ Thousand Needles 27.2,51.3
  - drop:Vibrant Plume: Screeching Roguefeather L29-30 normal @ Thousand Needles 27.2,51.3
  - drop:Vibrant Plume: Screeching Windcaller L30-30 normal @ Thousand Needles 26.5,54.1

## 7932 12 Tickets - Lesser Darkmoon Prize  [ql 60 req 30] xp=None REPEAT
- start: Gelvas Grimegate(npc 14828) @ Elwynn Forest 41.5,68.9
- end: Gelvas Grimegate @ Elwynn Forest 41.5,68.9

## 7885 Armor Kits  [ql 60 req 40] xp=None REPEAT
- start: Chronos(npc 14833) @ Elwynn Forest 43.6,70.8
- end: Chronos @ Elwynn Forest 43.6,70.8
  - drop:Rugged Armor Kit: Rabid Blisterpaw L47-48 normal @ Tanaris 38.2,63.4
  - drop:Rugged Armor Kit: Scorching Elemental L53-54 normal @ Un Goro Crater 50.8,48.6
  - drop:Rugged Armor Kit: Larion L51-51 normal @ Un Goro Crater 45.5,8.7

## 7893 Rituals of Strength  [ql 60 req 40] xp=None REPEAT
- start: Kerri Hicks(npc 14832) @ Elwynn Forest 40.5,69.9
- end: Kerri Hicks @ Elwynn Forest 40.5,69.9

## 7898 Thorium Widget  [ql 60 req 40] xp=None REPEAT ELITE
- start: Rinling(npc 14841) @ Elwynn Forest 41.7,70.7
- end: Rinling @ Elwynn Forest 41.7,70.7
  - drop:Thorium Widget: Anvilrage Marshal L54-55 elite @ ?
  - drop:Thorium Widget: Rage Talon Dragonspawn L58-59 elite @ ?
  - drop:Thorium Widget: Blackhand Iron Guard L60-61 elite @ ?
  - drop:Thorium Widget: Thuzadin Shadowcaster L58-59 elite @ ?
  - drop:Thorium Widget: Gordok Warlock L59-60 elite @ ?
  - drop:Thorium Widget: Wildspawn Shadowstalker L56-56 elite @ ?

## 7903 Evil Bat Eyes  [ql 60 req 40] xp=None REPEAT ELITE
- start: Yebb Neblegear(npc 14829) @ Elwynn Forest 40.2,69.5
- end: Yebb Neblegear @ Elwynn Forest 40.2,69.5
  - drop:Evil Bat Eye: Plaguebat L53-55 normal @ Eastern Plaguelands 31.1,65.2
  - drop:Evil Bat Eye: Noxious Plaguebat L54-56 normal @ Eastern Plaguelands 52.4,51.0
  - drop:Evil Bat Eye: Monstrous Plaguebat L56-58 normal @ Eastern Plaguelands 41.8,27.5
  - drop:Evil Bat Eye: Dark Screecher L50-52 normal @ ?
  - drop:Evil Bat Eye: Bloodseeker Bat L59-60 normal @ ?
  - drop:Evil Bat Eye: Duskwing L60-60 elite @ Eastern Plaguelands 26.1,59.0
  - drop:Evil Bat Eye: Gurubashi Bat Rider L61-61 elite @ ?

## 7939 More Dense Grinding Stones  [ql 60 req 40] xp=None REPEAT
- start: Kerri Hicks(npc 14832) @ Elwynn Forest 40.5,69.9
- end: Kerri Hicks @ Elwynn Forest 40.5,69.9

## 7941 More Armor Kits  [ql 60 req 40] xp=None REPEAT
- start: Chronos(npc 14833) @ Elwynn Forest 43.6,70.8
- end: Chronos @ Elwynn Forest 43.6,70.8
  - drop:Rugged Armor Kit: Rabid Blisterpaw L47-48 normal @ Tanaris 38.2,63.4
  - drop:Rugged Armor Kit: Scorching Elemental L53-54 normal @ Un Goro Crater 50.8,48.6
  - drop:Rugged Armor Kit: Larion L51-51 normal @ Un Goro Crater 45.5,8.7

## 7942 More Thorium Widgets  [ql 60 req 40] xp=None REPEAT ELITE
- start: Rinling(npc 14841) @ Elwynn Forest 41.7,70.7
- end: Rinling @ Elwynn Forest 41.7,70.7
  - drop:Thorium Widget: Anvilrage Marshal L54-55 elite @ ?
  - drop:Thorium Widget: Rage Talon Dragonspawn L58-59 elite @ ?
  - drop:Thorium Widget: Blackhand Iron Guard L60-61 elite @ ?
  - drop:Thorium Widget: Thuzadin Shadowcaster L58-59 elite @ ?
  - drop:Thorium Widget: Gordok Warlock L59-60 elite @ ?
  - drop:Thorium Widget: Wildspawn Shadowstalker L56-56 elite @ ?

## 7943 More Bat Eyes  [ql 60 req 40] xp=None REPEAT ELITE
- start: Yebb Neblegear(npc 14829) @ Elwynn Forest 40.2,69.5
- end: Yebb Neblegear @ Elwynn Forest 40.2,69.5
  - drop:Evil Bat Eye: Plaguebat L53-55 normal @ Eastern Plaguelands 31.1,65.2
  - drop:Evil Bat Eye: Noxious Plaguebat L54-56 normal @ Eastern Plaguelands 52.4,51.0
  - drop:Evil Bat Eye: Monstrous Plaguebat L56-58 normal @ Eastern Plaguelands 41.8,27.5
  - drop:Evil Bat Eye: Dark Screecher L50-52 normal @ ?
  - drop:Evil Bat Eye: Bloodseeker Bat L59-60 normal @ ?
  - drop:Evil Bat Eye: Duskwing L60-60 elite @ Eastern Plaguelands 26.1,59.0
  - drop:Evil Bat Eye: Gurubashi Bat Rider L61-61 elite @ ?

## 8222 Glowing Scorpid Blood  [ql 60 req 40] xp=None REPEAT
- start: Yebb Neblegear(npc 14829) @ Elwynn Forest 40.2,69.5
- end: Yebb Neblegear @ Elwynn Forest 40.2,69.5
  - drop:Glowing Scorpid Blood: Scorpok Stinger L50-51 normal @ Blasted Lands 48.7,24.5
  - drop:Glowing Scorpid Blood: Clack the Reaver L53-53 rare @ Blasted Lands 54.6,35.1
  - drop:Glowing Scorpid Blood: Deep Stinger L50-52 normal @ ?
  - drop:Glowing Scorpid Blood: Venomtip Scorpid L52-53 normal @ Burning Steppes 88.8,40.5
  - drop:Glowing Scorpid Blood: Deathlash Scorpid L54-54 normal @ Burning Steppes 62.1,46.3
  - drop:Glowing Scorpid Blood: Firetail Scorpid L56-57 normal @ Burning Steppes 28.8,57.3
  - drop:Glowing Scorpid Blood: Spire Scorpid L58-58 normal @ ?
  - drop:Glowing Scorpid Blood: Stonelash Scorpid L54-55 normal @ Silithus 56.0,28.7

## 8223 More Glowing Scorpid Blood  [ql 60 req 40] xp=None REPEAT
- start: Yebb Neblegear(npc 14829) @ Elwynn Forest 40.2,69.5
- end: Yebb Neblegear @ Elwynn Forest 40.2,69.5
  - drop:Glowing Scorpid Blood: Scorpok Stinger L50-51 normal @ Blasted Lands 48.7,24.5
  - drop:Glowing Scorpid Blood: Clack the Reaver L53-53 rare @ Blasted Lands 54.6,35.1
  - drop:Glowing Scorpid Blood: Deep Stinger L50-52 normal @ ?
  - drop:Glowing Scorpid Blood: Venomtip Scorpid L52-53 normal @ Burning Steppes 88.8,40.5
  - drop:Glowing Scorpid Blood: Deathlash Scorpid L54-54 normal @ Burning Steppes 62.1,46.3
  - drop:Glowing Scorpid Blood: Firetail Scorpid L56-57 normal @ Burning Steppes 28.8,57.3
  - drop:Glowing Scorpid Blood: Spire Scorpid L58-58 normal @ ?
  - drop:Glowing Scorpid Blood: Stonelash Scorpid L54-55 normal @ Silithus 56.0,28.7

## 7933 40 Tickets - Greater Darkmoon Prize  [ql 60 req 45] xp=None REPEAT
- start: Gelvas Grimegate(npc 14828) @ Elwynn Forest 41.5,68.9
- end: Gelvas Grimegate @ Elwynn Forest 41.5,68.9

## 7936 50 Tickets - Last Year's Mutton  [ql 60 req 45] xp=None REPEAT
- start: Gelvas Grimegate(npc 14828) @ Elwynn Forest 41.5,68.9
- end: Gelvas Grimegate @ Elwynn Forest 41.5,68.9

## 7940 1200 Tickets - Orb of the Darkmoon  [ql 60 req 55] xp=None REPEAT
- start: Gelvas Grimegate(npc 14828) @ Elwynn Forest 41.5,68.9
- end: Gelvas Grimegate @ Elwynn Forest 41.5,68.9

## 7981 1200 Tickets - Amulet of the Darkmoon  [ql 60 req 55] xp=None REPEAT
- start: Gelvas Grimegate(npc 14828) @ Elwynn Forest 41.5,68.9
- end: Gelvas Grimegate @ Elwynn Forest 41.5,68.9

## 99206 Swift as the Wind  [ql 60 req 60] xp=None RACE:1
- start: Randal Hunter(npc 4732) @ Elwynn Forest 84.3,64.9
- end: Katie Hunter @ Elwynn Forest 84.2,65.5
- obj: Learn the Journeyman Riding skill from Randal Hunter.
  - kill: Randal Hunter L10-10 normal @ Elwynn Forest 84.3,64.9

## 99213 An Epic Ride  [ql 60 req 60] xp=None RACE:1
- start: Katie Hunter(npc 384) @ Elwynn Forest 84.2,65.5
- end: Katie Hunter @ Elwynn Forest 84.2,65.5
- obj: Inspect the armored riding horses to choose your epic mount.
  - kill: Swift Brown Steed L1-2 normal @ Elwynn Forest 84.8,65.0
  - kill: Swift Palomino L1-2 normal @ Elwynn Forest 84.2,65.4
  - kill: Swift White Steed L1-2 normal @ Elwynn Forest 84.8,64.8
