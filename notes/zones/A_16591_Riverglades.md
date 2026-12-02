# A quests: Riverglades (16591) — 111 quests

## 94999 Eyes for the Watchman  [ql 36 req 36] xp=700 
- start: Eleanor Holmsby(npc 259050) @ Riverglades 43.4,82.4
- end: Watcher Fredericks @ Riverglades 36.4,75.8
- obj: Deliver Eleanor's care package to Watcher Fredericks at Southern Watch.

## 95059 Frazzlespark's Crate  [ql 36 req 36] xp=280 
- start: Friz Frazzlespark(npc 255897) @ Riverglades 77.1,52.9
- end: Demar Brant @ Riverglades 66.7,81.0
- obj: Deliver Frazzlespark's Crate to Knight Commander Demar Brant in Farholde Keep.

## 95147 The Lost Scout  [ql 37 req 36] xp=285 
- start: Scout Bolain(npc 260026) @ Riverglades 23.7,67.8
- end: Cedric Dalton @ Riverglades 39.6,74.7
- obj: Deliver Bolain's message to Captain Dalton at Southern Watch.
- chain: nextQuestInChain=95148

## 95148 Southern Watch Gnoll Report  [ql 37 req 36] xp=285 
- start: Cedric Dalton(npc 259353) @ Riverglades 39.6,74.7
- end: Demar Brant @ Riverglades 66.7,81.0
- obj: Deliver the Southern Watch Gnoll Report to the knight commander at Farholde Keep.
- chain: preQuestSingle=[95147]

## 95156 Stuff 'Em and Stick 'Em  [ql 37 req 36] xp=2100 
- start: Ember Bladewhisper(npc 260080) @ Riverglades 66.2,79.6
- end: Ember Bladewhisper @ Riverglades 66.2,79.6
- obj: Collect 3 Bundles of Hay for Ember at the training grounds.
  - loot:Bundle of Hay: object Hay Bale @ Riverglades 54.7,75.9
- chain: nextQuestInChain=95184

## 95330 Love Thy Neighbor  [ql 37 req 36] xp=285 
- start: Cassandra Wheeler(npc 259863) @ Riverglades 64.6,82.9
- end: Halligan Turner @ Riverglades 41.2,62.9
- obj: Deliver Cassandra's surplus farm goods to Halligan Turner at Turner's Logging Camp.

## 94613 My Kingdom for a Horse  [ql 38 req 36] xp=285 
- start: Demar Brant(npc 257558) @ Riverglades 66.7,81.0
- end: Benjy Wheeler @ Riverglades 54.9,73.0
- obj: Go to Wheeler's Grange to inquire about the missing horses.
- chain: nextQuestInChain=94615

## 94614 Freshwater Fiends  [ql 38 req 36] xp=2850 
- start: Benjy Wheeler(npc 258317) @ Riverglades 54.9,73.0
- end: Benjy Wheeler @ Riverglades 54.9,73.0
- obj: Kill 8 Mudfin Oracles and 8 Mudfin Warriors along the river near Wheeler's Grange.
  - kill: Mudfin Warrior L37-38 normal @ Riverglades 48.0,71.5
  - kill: Mudfin Oracle L36-37 normal @ Riverglades 48.1,71.6

## 94615 Foal Play  [ql 38 req 36] xp=1450 
- start: Benjy Wheeler(npc 258317) @ Riverglades 54.9,73.0
- end: Benjy Wheeler @ Riverglades 54.9,73.0
- obj: Search near the stables at Wheeler's Grange for evidence of the missing horses' whereabouts.
  - loot:Pawprint Tracing: object Track @ Riverglades 54.5,78.1
- chain: preQuestSingle=[94613] nextQuestInChain=94617

## 94617 Coyote Huntin'  [ql 38 req 36] xp=2850 
- start: Benjy Wheeler(npc 258317) @ Riverglades 54.9,73.0
- end: Benjy Wheeler @ Riverglades 54.9,73.0
- obj: Kill the coyote known as Sootfur, and bring its pelt back to Benjy Wheeler.
  - drop:Sootfur's Pelt: Sootfur L38-38 normal @ Riverglades 54.7,85.0
- chain: preQuestSingle=[94615]

## 94618 Wheeler's Fleeing Steeds  [ql 38 req 36] xp=1450 
- start: Benjy Wheeler(npc 258317) @ Riverglades 54.9,73.0
- end: Lost Horse @ Riverglades 54.9,73.0
- obj: Find one of the horses that fled Wheeler's Grange after the coyote attack and give it some feed.
- chain: preQuestSingle=[94615] nextQuestInChain=94992

## 94678 Gnoll Infestation  [ql 38 req 36] xp=2850 
- start: Cedric Dalton(npc 259353) @ Riverglades 39.6,74.7
- end: Cedric Dalton @ Riverglades 39.6,74.7
- obj: Kill 8 Redridge Mystics, 8 Redridge Trappers, and 6 Redridge Brutes for Cedric Dalton at Southern Watch.
  - kill: Redridge Mystic L36-37 normal @ Riverglades 26.0,64.3
  - kill: Redridge Trapper L36-37 normal @ Riverglades 25.4,64.5
  - kill: Redridge Brute L37-38 normal @ Riverglades 25.8,64.2
- chain: exclusiveTo=[94532]

## 94842 Unsavory Plant Food  [ql 38 req 36] xp=2850 
- start: Halligan Turner(npc 256438) @ Riverglades 41.2,62.9
- end: Halligan Turner @ Riverglades 41.2,62.9
- obj: Gather 4 Jumbo Crawfish Shells, 4 pieces of Fresh Manure, and 8 Mudfin Murloc Heads for Halligan Turner.
  - drop:Jumbo Crawfish Shell: Jumbo Crawfish L38-40 normal @ Riverglades 51.1,58.1
  - loot:Fresh Manure: object Fresh Manure @ Riverglades 45.7,80.5
  - drop:Mudfin Murloc Head: Murloc Tideskimmer L37-38 normal @ Riverglades 72.2,67.6
  - drop:Mudfin Murloc Head: Mudfin Oracle L36-37 normal @ Riverglades 48.1,71.6
  - drop:Mudfin Murloc Head: Mudfin Warrior L37-38 normal @ Riverglades 48.0,71.5
- chain: nextQuestInChain=94843

## 94843 From Seed to Sprout  [ql 38 req 36] xp=2150 
- start: Halligan Turner(npc 256438) @ Riverglades 41.2,62.9
- end: Halligan Turner @ Riverglades 41.2,62.9
- obj: Plant 5 saplings around the lumber camp with Halligan Turner's tree sprouting kit.
- chain: preQuestSingle=[94842]

## 94881 Curious Trinkets  [ql 38 req 36] xp=2850 
- start: Ashe Amberhall(npc 257591) @ Riverglades 66.8,81.1
- end: Ashe Amberhall @ Riverglades 66.8,81.1
- obj: Retrieve 25 Twilight Charms from Twilight Shadowmancers and Twilight Neophytes in Sunnyglade for Ashe Amberhall in Farholde Keep.
  - drop:Twilight Charm: Twilight Shadowmancer L39-40 normal @ Riverglades 47.3,48.0
  - drop:Twilight Charm: Twilight Neophyte L37-38 normal @ Riverglades 47.9,48.2

## 94923 Hats Off  [ql 38 req 36] xp=2150 
- start: Robbie Holmsby(npc 259049) @ Riverglades 43.3,82.7
- end: Robbie Holmsby @ Riverglades 43.3,82.7
- obj: Find Robbie's Hat somewhere along the river near the murlocs.
  - loot:Robbie's Hat: object Hollow Clam Shell @ Riverglades 49.3,78.7

## 94931 Stolen Saws  [ql 38 req 36] xp=2850 
- start: Halligan Turner(npc 256438) @ Riverglades 41.2,62.9
- end: Halligan Turner @ Riverglades 41.2,62.9
- obj: Recover 8 Saw Blades from the gnoll camps in Bristle Hills for Halligan Turner at the lumber mill.
  - loot:Saw Blade: object Stolen Tools @ Riverglades 19.8,68.5

## 94992 Rescue Roundup  [ql 38 req 36] xp=2850 
- start: Lost Horse(npc 259254) @ Riverglades 54.9,73.0
- end: Benjy Wheeler @ Riverglades 54.9,73.0
- obj: Bring the lost horse back to Wheeler's Grange.
- chain: preQuestSingle=[94618]

## 95184 The Sharpest of Blades  [ql 38 req 36] xp=2850 
- start: Ember Bladewhisper(npc 260080) @ Riverglades 66.2,79.6
- end: Ember Bladewhisper @ Riverglades 66.2,79.6
- obj: Bring 8 Solid Sharpening Stones to Ember Bladewhisper at the Farholde training grounds.
- chain: preQuestSingle=[95156]

## 95329 Out in the Field  [ql 38 req 36] xp=285 
- start: Demar Brant(npc 257558) @ Riverglades 66.7,81.0
- end: Watcher Cornelius @ Riverglades 59.5,64.0
- obj: Go to Terral's Watch to get a status report from Watcher Cornelius.
- chain: preQuestSingle=[94877]

## 95561 Apple of My Eye  [ql 38 req 36] xp=1450 
- start: Tessa Dawnbright(npc 263089) @ Riverglades 63.8,82.2
- end: Tessa Dawnbright @ Riverglades 63.8,82.2
- obj: Collect 6 Fresh Apples for Tessa Dawnbright in Farholde Keep.
  - loot:Fresh Apple: object Fresh Apple @ Riverglades 62.9,83.5
- chain: preQuestSingle=[94877] nextQuestInChain=95913

## 95603 Bats in the Belfry  [ql 38 req 36] xp=2150 
- start: Sister Rowland(npc 262031) @ Riverglades 61.8,83.1
- end: Sister Rowland @ Riverglades 61.8,83.1
- obj: Kill 5 Roosting Duskbats in the Farholde Cathedral for Sister Rowland.
  - kill: Roosting Duskbat L37-38 normal @ Riverglades 61.0,85.0
- chain: nextQuestInChain=95613

## 95613 Keeping the Light On  [ql 38 req 36] xp=2150 
- start: Sister Rowland(npc 262031) @ Riverglades 61.8,83.1
- end: Sister Rowland @ Riverglades 61.8,83.1
- obj: Bring 5 Holy Candles to Sister Rowland in Farholde Keep.
- chain: preQuestSingle=[95603] nextQuestInChain=95615

## 95615 In Memoriam  [ql 38 req 36] xp=2150 
- start: Sister Rowland(npc 262031) @ Riverglades 61.8,83.1
- end: Sister Rowland @ Riverglades 61.8,83.1
- obj: Place 3 Memorial Candles on graves in the chapel graveyard for Sister Rowland at Farholde Keep.
- chain: preQuestSingle=[95613]

## 95913 Fit for a Princess  [ql 38 req 36] xp=2850 
- start: Tessa Dawnbright(npc 263089) @ Riverglades 63.8,82.2
- end: Tessa Dawnbright @ Riverglades 63.8,82.2
- obj: Collect 3 Coyote Pelts for Tessa Dawnbright in Farholde Keep.
  - drop:Coyote Pelt: Plains Coyote L36-37 normal @ Riverglades 52.7,84.3
- chain: preQuestSingle=[95561] nextQuestInChain=95961

## 95943 Foreman's Plight  [ql 38 req 36] xp=2150 
- start: Bertrand Ironbrow(npc 260070) @ Riverglades 63.4,80.6
- end: Bertrand Ironbrow @ Riverglades 63.4,80.6
- obj: Locate the Foreman's Crate and return it to Bertrand Ironbrow in Farholde Keep.
  - loot:Foreman's Crate: object Foreman's Crate @ Riverglades 51.1,57.2
- chain: nextQuestInChain=96009

## 95957 Drink Up!  [ql 38 req 36] xp=285 
- start: Innkeeper Zizplink(npc 255894) @ Riverglades 78.8,54.0
- end: Gray Dawnbright @ Riverglades 78.8,54.2
- obj: Deliver Zizplink's Frothing Mug to Gray Dawnbright in Powderfuse Port.
- chain: preQuestSingle=[95988] nextQuestInChain=95975

## 95961 Stepped Out  [ql 38 req 36] xp=285 
- start: Tessa Dawnbright(npc 263089) @ Riverglades 63.8,82.2
- end: Gray Dawnbright @ Riverglades 78.8,54.2
- obj: Find Gray Dawnbright in Powderfuse Port.
- chain: preQuestSingle=[95913]

## 95982 Not My Circus  [ql 38 req 36] xp=2850 
- start: Jasper Geartoggle(npc 260540) @ Riverglades 76.0,52.6
- end: Jasper Geartoggle @ Riverglades 76.0,52.6
- obj: Bring 10 Briny Seafood Stew to Jasper Geartoggle in Powderfuse Port.

## 95983 A Feast for Buzzards  [ql 38 req 36] xp=710 
- start: Picked Carcass(npc 263316) @ Riverglades 61.6,58.8
- end: Watcher Cornelius @ Riverglades 59.5,64.0
- obj: Bring the Gnawed Skull to Watcher Cornelius at Terral's Watch.
- chain: nextQuestInChain=95984

## 95988 Goes Down Smooth  [ql 38 req 36] xp=2850 
- start: Innkeeper Zizplink(npc 255894) @ Riverglades 78.8,54.0
- end: Innkeeper Zizplink @ Riverglades 78.8,54.0
- obj: Gather 3 Crawler Spittle, Fresh Chum, Goblin Degreaser, and Expired Poison for Innkeeper Zizplink in Powderfuse Port.
  - drop:Crawler Spittle: Shore Crawler L39-40 normal @ Riverglades 84.5,35.5
- chain: preQuestSingle=[95961] nextQuestInChain=95957

## 96009 High Stakes  [ql 38 req 36] xp=2150 
- start: Bertrand Ironbrow(npc 260070) @ Riverglades 63.4,80.6
- end: Bertrand Ironbrow @ Riverglades 63.4,80.6
- obj: Collect 10 Wood Bundles from Turner's Logging Camp for Bertrand Ironbrow in Farholde Keep.
  - loot:Wood Bundle: object Bundle of Wood @ Riverglades 39.2,61.8
- chain: preQuestSingle=[95943]

## 96063 Gaseous Gold  [ql 38 req 36] xp=2850 
- start: Sleebo Fizzlespout(npc 263367) @ Riverglades 68.2,48.6
- end: Sleebo Fizzlespout @ Riverglades 68.2,48.6
- obj: Gather 8 Marsh Gas Vials for Sleebo Fizzlespout.
  - loot:Marsh Gas Vial: object Marsh Gas Vent @ Riverglades 61.8,58.3
- chain: nextQuestInChain=96067

## 94857 If a Tree Falls, and No One Hears...  [ql 39 req 36] xp=300 
- start: Curly(npc 258935) @ Riverglades 46.1,71.0
- end: Hurley @ Riverglades 41.4,64.5
- obj: Go to Turner's Logging Camp and get help.
- chain: nextQuestInChain=94861

## 94861 Helping Hands  [ql 39 req 36] xp=3000 
- start: Hurley(npc 258963) @ Riverglades 41.4,64.5
- end: Halligan Turner @ Riverglades 41.2,62.9
- obj: Go with Hurley to save Curly.
- chain: preQuestSingle=[94857]

## 94924 Hunting the Hunters  [ql 39 req 36] xp=3000 
- start: Watcher Cornelius(npc 259352) @ Riverglades 59.5,64.0
- end: Watcher Cornelius @ Riverglades 59.5,64.0
- obj: Kill 12 Rog'mar Poachers for Watcher Cornelius.
  - kill: Rog'mar Poacher L38-39 normal @ Riverglades 60.4,54.6

## 94925 A Fur Trade  [ql 39 req 36] xp=3000 
- start: Watcher Cornelius(npc 259352) @ Riverglades 59.5,64.0
- end: Watcher Cornelius @ Riverglades 59.5,64.0
- obj: Bring 8 Prized Lion Hides to Watcher Terral.
  - drop:Prized Lion Hide: Wildplains Patriarch L38-39 normal @ Riverglades 59.2,53.6
  - drop:Prized Lion Hide: Wildplains Huntress L38-39 normal @ Riverglades 59.2,53.5
- chain: nextQuestInChain=94928

## 94928 A Few Furs for Friz  [ql 39 req 36] xp=300 
- start: Watcher Cornelius(npc 259352) @ Riverglades 59.5,64.0
- end: Friz Frazzlespark @ Riverglades 77.1,52.9
- obj: Deliver the Bundle of Lion Hides to Friz Frazzlespark at Powderfuse Port.
- chain: preQuestSingle=[94925] nextQuestInChain=95288

## 95064 Preventative Measures  [ql 39 req 36] xp=3000 
- start: Watcher Cornelius(npc 259352) @ Riverglades 59.5,64.0
- end: Watcher Cornelius @ Riverglades 59.5,64.0
- obj: Kill 12 Rog'mar Trainees for Watcher Cornelius at Terral's Watch.
  - kill: Rog'mar Trainee L38-39 normal @ Riverglades 59.7,37.3
- chain: preQuestSingle=[94924]

## 95066 The Rog'mar Situation  [ql 39 req 36] xp=1500 
- start: Watcher Cornelius(npc 259352) @ Riverglades 59.5,64.0
- end: Demar Brant @ Riverglades 66.7,81.0
- obj: Deliver the report to Demar Brant in Farholde Keep.
- chain: preQuestGroup=[95064, 95426]

## 95326 The Big Payback  [ql 39 req 36] xp=3000 
- start: Venture Co. Ledger(object 630887) @ Stranglethorn Vale 42.8,18.5
- end: Caravaneer Ruzzgot @ Stranglethorn Vale 27.4,74.1
- obj: Kill the Venture Co. Agent and take back Ruzzgot's Shipment for him in Booty Bay.
  - drop:Ruzzgot's Shipment: Venture Co. Agent L39-39 normal @ Stranglethorn Vale 43.7,20.3
- chain: preQuestSingle=[95325] nextQuestInChain=95327

## 95426 Rog'mar Supplies  [ql 39 req 36] xp=3000 
- start: Watcher Cornelius(npc 259352) @ Riverglades 59.5,64.0
- end: Watcher Cornelius @ Riverglades 59.5,64.0
- obj: Retrieve 8 Horde Supply Shipment from the training camps north of Rog'mar.
  - loot:Rog'mar Supply Crate: object Rog'mar Supply Crate @ Riverglades 60.2,36.7
- chain: preQuestSingle=[94924]

## 95984 Song of the Strider  [ql 39 req 36] xp=3000 
- start: Watcher Cornelius(npc 259352) @ Riverglades 59.5,64.0
- end: Watcher Cornelius @ Riverglades 59.5,64.0
- obj: Bring an Intact Tallstrider Beak to Watcher Cornelius at Terral's Watch.
  - drop:Intact Tallstrider Beak: Roving Tallstrider L37-38 normal @ Riverglades 63.6,55.6
- chain: preQuestSingle=[95983] nextQuestInChain=95986

## 94679 Snargl's Snout  [ql 40 req 36] xp=3150 ELITE
- start: Cedric Dalton(npc 259353) @ Riverglades 39.6,74.7
- end: Cedric Dalton @ Riverglades 39.6,74.7
- obj: Locate Snargl in the Bristle Hills, kill him, and bring his snout to Cedric Dalton at Southern Watch.
  - drop:Snargl's Snout: Snargl L40-40 elite @ Riverglades 16.0,73.2
- chain: exclusiveTo=[94533]

## 94829 What We Lost  [ql 40 req 36] xp=2350 
- start: Farmer Elbrim(npc 258697) @ Riverglades 52.8,42.4
- end: Farmer Elbrim @ Riverglades 52.8,42.4
- obj: Collect 5 Farmers' Mementos from Twilight Raiders and place them on the graves west of Elbrim's Farm.
- chain: nextQuestInChain=94858

## 94858 All That's Left  [ql 40 req 36] xp=2350 
- start: Farmer Elbrim(npc 258697) @ Riverglades 52.8,42.4
- end: Farmer Elbrim @ Riverglades 52.8,42.4
- obj: Find Farmer Elbrim's family's possessions in the nearby barn and return them to him.
  - loot:Discarded Doll: object Discarded Doll @ Riverglades 53.7,44.8
  - drop:Damaged Locket: Converted Farmer L41-41 normal @ Riverglades 53.0,44.6
- chain: preQuestSingle=[94829]

## 94877 Saving Sunnyglade  [ql 40 req 36] xp=3150 
- start: Demar Brant(npc 257558) @ Riverglades 66.7,81.0
- end: Demar Brant @ Riverglades 66.7,81.0
- obj: Defeat 8 Twilight Raiders, 8 Twilight Shadowmancers, and 8 Twilight Neophytes within Sunnyglade for Demar Brant.
  - kill: Twilight Raider L39-40 normal @ Riverglades 48.7,49.5
  - kill: Twilight Shadowmancer L39-40 normal @ Riverglades 47.3,48.0
  - kill: Twilight Neophyte L37-38 normal @ Riverglades 47.9,48.2
- chain: nextQuestInChain=95329

## 94879 Scraps of Knowledge  [ql 40 req 36] xp=3150 
- start: Ashe Amberhall(npc 257591) @ Riverglades 66.8,81.1
- end: Ashe Amberhall @ Riverglades 66.8,81.1
- obj: Collect 5 Twilight Pages from within Sunnyglade for Ashe Amberall in Farholde Keep.
  - loot:Twilight Page: object Twilight Page @ Riverglades 46.6,49.2

## 94885 Field Marshal's Log  [ql 40 req 36] xp=3150 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Demar Brant @ Riverglades 66.7,81.0
- obj: Deliver the Field Marshal's Log to Demar Brant in Farholde Keep.
  - drop:Field Marshal's Log: Twilight Shadowmancer L39-40 normal @ Riverglades 47.3,48.0
  - drop:Field Marshal's Log: Twilight Neophyte L37-38 normal @ Riverglades 47.9,48.2
  - drop:Field Marshal's Log: Twilight Raider L39-40 normal @ Riverglades 48.7,49.5
  - drop:Field Marshal's Log: Twilight Instigator L39-40 normal @ Riverglades 73.1,28.9
  - drop:Field Marshal's Log: Twilight Subjugator L41-42 normal @ Riverglades 27.3,35.4
- chain: nextQuestInChain=94887

## 94961 Biting the Hand  [ql 40 req 36] xp=2350 
- start: Fuzzle(npc 259158) @ Riverglades 47.3,51.4
- end: Fuzzle @ Riverglades 47.3,51.4
- obj: Bring 20 Twilight Finger Bones to Fuzzle.
  - drop:Twilight Finger Bone: Twilight Shadowmancer L39-40 normal @ Riverglades 47.3,48.0
  - drop:Twilight Finger Bone: Twilight Neophyte L37-38 normal @ Riverglades 47.9,48.2
  - drop:Twilight Finger Bone: Twilight Raider L39-40 normal @ Riverglades 48.7,49.5
  - drop:Twilight Finger Bone: Twilight Instigator L39-40 normal @ Riverglades 73.1,28.9
- chain: nextQuestInChain=94963

## 94963 Biting the Hand  [ql 40 req 36] xp=3150 
- start: Fuzzle(npc 259158) @ Riverglades 47.3,51.4
- end: Fuzzle's Treasure @ Riverglades 41.6,47.7
- obj: <Fuzzle snarls.>
- chain: preQuestSingle=[94961]

## 95121 A Taste of the Sea  [ql 40 req 36] xp=3150 
- start: Fimbo Greasemitz(npc 259962) @ Riverglades 79.0,54.2
- end: Fimbo Greasemitz @ Riverglades 79.0,54.2
- obj: Gather 12 Murloc Eyes and 6 pieces of Sand Crawler Meat for Fimbo Greasemitz.
  - drop:Saltwater Murloc Eye: Murloc Oracle L38-39 normal @ Riverglades 72.9,68.9
  - drop:Saltwater Murloc Eye: Murloc Tideskimmer L37-38 normal @ Riverglades 72.2,67.6
  - drop:Saltwater Murloc Eye: ? LNone-None  @ ?
  - drop:Saltwater Murloc Eye: ? LNone-None  @ ?
  - drop:Saltwater Murloc Eye: ? LNone-None  @ ?
  - drop:Saltwater Murloc Eye: Murloc Warrior L40-41 normal @ Riverglades 73.2,68.8
  - drop:Sand Crawler Meat: Sand Crawler L36-37 normal @ Riverglades 69.8,71.6
  - drop:Sand Crawler Meat: Shore Crawler L39-40 normal @ Riverglades 84.5,35.5

## 95295 I Know a Guy  [ql 40 req 36] xp=315 
- start: Friz Frazzlespark(npc 255897) @ Riverglades 77.1,52.9
- end: Caravaneer Ruzzgot @ Stranglethorn Vale 27.4,74.1
- obj: Speak to Friz's contact in Booty Bay.
- chain: preQuestSingle=[95294] nextQuestInChain=95322

## 95296 Shipping and Handling  [ql 40 req 36] xp=315 
- start: Friz Frazzlespark(npc 255897) @ Riverglades 77.1,52.9
- end: Wharfmaster Steamfizzle @ Tanaris 67.6,23.1
- obj: Speak with Wharfmaster Steamfizzle at Steamwheedle Port in Tanaris.
- chain: preQuestSingle=[95294] nextQuestInChain=95383

## 95321 Tazzik's Dues  [ql 40 req 36] xp=3150 
- start: Fizbuz Mithril(npc 220984) @ Tanaris 51.7,27.8
- end: Tazzik @ Tanaris 67.3,24.0
- obj: Confront Tazzik in Steamwheedle Port in Tanaris.
  - kill: Tazzik L40-40 normal @ Tanaris 67.3,24.0
- chain: preQuestSingle=[95312] nextQuestInChain=95472

## 95322 Get the Goods  [ql 40 req 36] xp=2350 
- start: Caravaneer Ruzzgot(npc 3945) @ Stranglethorn Vale 27.4,74.1
- end: Caravaneer Ruzzgot @ Stranglethorn Vale 27.4,74.1
- obj: Find the Bloodsail Trunk outside of Booty Bay in Stranglethorn Vale.
- chain: preQuestSingle=[95295] nextQuestInChain=95325

## 95325 We've Been Robbed!  [ql 40 req 36] xp=2350 
- start: Caravaneer Ruzzgot(npc 3945) @ Stranglethorn Vale 27.4,74.1
- end: Venture Co. Ledger @ Stranglethorn Vale 42.8,18.5
- obj: Find the Venture Co. Ledger in the Venture Co. Camp near Lake Nezferiti in Stranglethorn.
- chain: preQuestSingle=[95322] nextQuestInChain=95326

## 95642 Abominable Magics  [ql 40 req 36] xp=3150 
- start: Apprentice Claire(npc 256831) @ Riverglades 47.7,47.3
- end: Apprentice Claire @ Riverglades 47.7,47.3
- obj: Absorb 25 samples into the Crystal Catalyst from Twilight's Hammer cultists and Twilight Ritual Circles in the cave underneath Sunnyglade for Apprentice Claire.

## 95643 Indiscriminate Purge  [ql 40 req 36] xp=3150 
- start: Apprentice Claire(npc 256831) @ Riverglades 47.7,47.3
- end: Apprentice Claire @ Riverglades 47.7,47.3
- obj: Kill 5 Twilight Ritualists and 5 Empowered Brutes within the caves underneath Sunnyglade.
  - kill: Empowered Brute L38-39 normal @ Riverglades 47.9,49.9
  - kill: Twilight Ritualist L39-41 normal @ Riverglades 48.0,49.5

## 96067 Rock 'em and Sock 'em  [ql 40 req 36] xp=2350 
- start: Sleebo Fizzlespout(npc 263367) @ Riverglades 68.2,48.6
- end: Sleebo Fizzlespout @ Riverglades 68.2,48.6
- obj: Help Sleebo test his creation.
  - kill: G45-B4G L38-38 normal @ Riverglades 68.2,48.7
- chain: preQuestSingle=[96063]

## 96081 Wound Dressings  [ql 40 req 36] xp=1550 
- start: Brother Lowley(npc 263613) @ Riverglades 65.5,79.0
- end: Brother Lowley @ Riverglades 65.5,79.0
- obj: Gather 20 Mageweave Cloth for Brother Lowley at Farholde Keep.
  - loot:Mageweave Cloth: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Mageweave Cloth: object Solid Chest @ Arathi Highlands 39.4,67.4
  - loot:Mageweave Cloth: object Solid Chest @ Stranglethorn Vale 39.3,57.9
  - loot:Mageweave Cloth: object 105570 @ ?
  - loot:Mageweave Cloth: object Horde Chest @ Arathi Highlands 61.0,57.0
- chain: preQuestSingle=[94877] nextQuestInChain=96082

## 96082 Doctor's Orderly  [ql 40 req 36] xp=1550 
- start: Brother Lowley(npc 263613) @ Riverglades 65.5,79.0
- end: Brother Lowley @ Riverglades 65.5,79.0
- obj: Bandage up 3 Wounded Soldiers for Brother Lowley.
  - kill: Wounded Soldier L40-40 normal @ Riverglades 65.4,79.2
- chain: preQuestSingle=[96081] nextQuestInChain=96083

## 96083 Clerical Quarantine  [ql 40 req 36] xp=315 
- start: Brother Lowley(npc 263613) @ Riverglades 65.5,79.0
- end: Sister Rowland @ Riverglades 61.8,83.1
- obj: Speak to Sister Rowland at the chapel in Farholde Keep.
- chain: preQuestSingle=[96082] nextQuestInChain=96084

## 96084 Something's in the Water  [ql 40 req 36] xp=3150 
- start: Sister Rowland(npc 262031) @ Riverglades 61.8,83.1
- end: Sister Rowland @ Riverglades 61.8,83.1
- obj: Collect a sample of drinking water from the plains for Sister Rowland at the chapel in Farholde Keep.
- chain: preQuestSingle=[96083] nextQuestInChain=96085

## 94884 An Unsettling Discovery  [ql 41 req 36] xp=1650 
- start: Apprentice Claire(npc 256831) @ Riverglades 47.7,47.3
- end: Ashe Amberhall @ Riverglades 66.8,81.1
- obj: Bring the Filled Crystal Catalyst to Ashe Amberhall in Farholde Keep.
- chain: preQuestSingle=[95562]

## 95118 Saltwater Savages  [ql 41 req 36] xp=3300 
- start: Wharfmaster Whizzbuzz(npc 259961) @ Riverglades 79.5,52.7
- end: Wharfmaster Whizzbuzz @ Riverglades 79.5,52.7
- obj: Kill 8 Murloc Oracles and 8 Murloc Warriors along the Eastwind Shore.
  - kill: Murloc Warrior L40-41 normal @ Riverglades 73.2,68.8
  - kill: Murloc Oracle L38-39 normal @ Riverglades 72.9,68.9

## 95562 Cut Off the Heads  [ql 41 req 36] xp=3300 ELITE
- start: Apprentice Claire(npc 256831) @ Riverglades 47.7,47.3
- end: Apprentice Claire @ Riverglades 47.7,47.3
- obj: Kill Chogg'Zac in the caves beneath Sunnyglade and retrieve their heads for Apprentice Claire.
  - drop:Chogg's Head: Chogg'Zac L41-41 elite @ Riverglades 44.9,51.2
  - drop:Zac's Head: Chogg'Zac L41-41 elite @ Riverglades 44.9,51.2
- chain: preQuestGroup=[95642, 95643] nextQuestInChain=94884

## 95975 Her World  [ql 41 req 36] xp=3300 
- start: Gray Dawnbright(npc 263120) @ Riverglades 78.8,54.2
- end: Tessa Dawnbright @ Riverglades 63.8,82.2
- obj: Gather 20 Wildflowers and deliver them to Tessa Dawnbright in Farholde Keep.
  - loot:Wildflower: object Wildflower @ Riverglades 63.7,58.7
- chain: preQuestSingle=[95957]

## 95986 King of the Wild Plains  [ql 41 req 36] xp=3300 ELITE
- start: Watcher Cornelius(npc 259352) @ Riverglades 59.5,64.0
- end: Watcher Cornelius @ Riverglades 59.5,64.0
- obj: Use the Tallstrider Call to call forth the leader of the lion pride. Slay the beast and retrieve its hide for Watcher Cornelius at Terral's Watch.
  - drop:Ombassa's Hide: Ombassa L41-41 elite @ Riverglades 59.4,53.9
- chain: preQuestSingle=[95984]

## 94981 Key Ingredients  [ql 41 req 38] xp=3300 DUNGEON
- start: Alphonse Dumas(npc 259250) @ Riverglades 64.5,82.0
- end: Alphonse Dumas @ Riverglades 64.5,82.0
- obj: Bring 4 Thick Leather and 12 Iron Bars to Alphonse Dumas.
- chain: preQuestSingle=[94980]

## 95219 From Port to Port  [ql 41 req 40] xp=330 
- start: Friz Frazzlespark(npc 255897) @ Riverglades 77.1,52.9
- end: Mardrack Greenwell @ Feralas 31.0,43.1
- obj: Deliver the Cask of Powderfuse Port to Mardrack Greenwell at Feathermoon Stronghold in Feralas.

## 95120 WANTED: Old Rot-Chum  [ql 42 req 36] xp=4300 ELITE
- start: WANTED!(object 628948) @ Riverglades 78.5,53.9
- end: Wharfmaster Whizzbuzz @ Riverglades 79.5,52.7
- obj: Bring proof of Old Rot-Chum's demise to Wharfmaster Whizzbuzz.
  - drop:Rot-Covered Harpoon: Old Rot-Chum L42-42 elite @ Riverglades 77.2,72.8

## 95254 WANTED: Trapclaw  [ql 42 req 36] xp=3450 
- start: WANTED!(object 628948) @ Riverglades 78.5,53.9
- end: Fimbo Greasemitz @ Riverglades 79.0,54.2
- obj: Bring Trapclaw's Pincer to Fimbo Greasemitz.
  - drop:Trapclaw's Pincer: Trapclaw L42-42 normal @ Riverglades 84.4,51.2

## 95792 Clear 'em Out  [ql 42 req 36] xp=3450 
- start: Gelinda Coppergleam(npc 262399) @ Riverglades 30.2,69.1
- end: Gelinda Coppergleam @ Riverglades 30.2,69.1
- obj: Kill 8 Cinderscale Whelps and 4 Cinderscale Warriors for Gelinda Coppergleam.
  - kill: Cinderscale Whelp L39-40 normal @ Riverglades 30.1,72.7
  - kill: Cinderscale Warrior L41-42 normal @ Riverglades 30.0,73.1

## 95934 Proof of Profit  [ql 42 req 36] xp=3450 
- start: Gelinda Coppergleam(npc 262399) @ Riverglades 30.2,69.1
- end: Gelinda Coppergleam @ Riverglades 30.2,69.1
- obj: Find a piece of Cubic Draconia for Gelinda Coppergleam.
  - loot:Cubic Draconia: object Cubic Draconia @ Riverglades 30.1,73.3

## 96085 Upstream Contamination  [ql 42 req 36] xp=4300 
- start: Sister Rowland(npc 262031) @ Riverglades 61.8,83.1
- end: Sister Rowland @ Riverglades 61.8,83.1
- obj: Find whatever creature is causing the drinking water contamination and eliminate it. Then, return to Sister Rowland at the chapel in Farholde Keep.
- chain: preQuestSingle=[96084]

## 94983 Twilight Mementos  [ql 42 req 38] xp=None DUNGEON ELITE
- start: Sergeant Riftan(npc 258023) @ Riverglades 30.7,49.1
- end: Sergeant Riftan @ Riverglades 30.7,49.1
- obj: Collect 8 Cultist Bangles from the Twilight's Hammer in Krol'dok Stronghold.
  - drop:Twilight Bangle: Twilight Grunt LNone-None elite @ ?
  - drop:Twilight Bangle: Twilight Warlock LNone-None elite @ ?
  - drop:Twilight Bangle: Twilight Outrider LNone-None elite @ ?
  - drop:Twilight Bangle: Twilight Lieutenant LNone-None elite @ ?
  - drop:Twilight Bangle: Twilight Commander Zarmok LNone-None elite @ ?
  - drop:Twilight Bangle: Zalfan Moonshadow LNone-None elite @ ?
- chain: preQuestSingle=[94890] nextQuestInChain=94997

## 94997 Lingering Essence  [ql 42 req 38] xp=3450 DUNGEON
- start: Sergeant Riftan(npc 258023) @ Riverglades 30.7,49.1
- end: Ashe Amberhall @ Riverglades 66.8,81.1
- obj: Bring the Satchel of Cursed Mementos to Ashe Amberhall in Farholde Keep.
- chain: preQuestSingle=[94983] nextQuestInChain=94998

## 94998 Curios of Curiosity  [ql 42 req 38] xp=3450 DUNGEON
- start: Ashe Amberhall(npc 257591) @ Riverglades 66.8,81.1
- end: Melanie Sable @ Riverglades 66.2,83.4
- obj: Bring the Satchel of Mementos to Melanie Sable.
- chain: preQuestSingle=[94997]

## 95260 Terrors From the Deep  [ql 42 req 38] xp=345 
- start: Painted Hide(object 629761) @ Riverglades 72.4,61.9
- end: Argo Brinewhistle @ Riverglades 80.0,52.5
- obj: Find someone at Powderfuse Port who can identify the monster from the painted hide.
- chain: nextQuestInChain=95261

## 95261 It Takes Guts  [ql 42 req 38] xp=3450 
- start: Argo Brinewhistle(npc 260231) @ Riverglades 80.0,52.5
- end: Argo Brinewhistle @ Riverglades 80.0,52.5
- obj: Collect 15 Beast Entrails and 8 Rotflesh Mushrooms for Argo Brinewhistle.
  - drop:Beast Entrails: Mature Paletusk L38-39 normal @ Riverglades 69.3,38.7
  - drop:Beast Entrails: Sand Crawler L36-37 normal @ Riverglades 69.8,71.6
  - drop:Beast Entrails: Shore Crawler L39-40 normal @ Riverglades 84.5,35.5
  - drop:Beast Entrails: Twilight Worg L37-38 normal @ Riverglades 47.1,47.7
  - drop:Beast Entrails: Young Paletusk L36-37 normal @ Riverglades 56.7,56.8
  - drop:Beast Entrails: Sootfur L38-38 normal @ Riverglades 54.7,85.0
  - drop:Beast Entrails: Snort L38-38 normal @ Riverglades 66.6,17.3
  - drop:Beast Entrails: Freshwater Crocolisk L38-39 normal @ Riverglades 52.0,57.6
- chain: preQuestSingle=[95260] nextQuestInChain=95267

## 95267 The Monster Surfaces  [ql 42 req 38] xp=3450 
- start: Argo Brinewhistle(npc 260231) @ Riverglades 80.0,52.5
- end: Argo Brinewhistle @ Riverglades 80.0,52.5
- obj: Use the Big Ball o' Bait to lure out the sea monster. Then, bring its head to Argo Brinewhistle.
  - drop:Sea Monster's Head: Monstrous Threshadon L42-42 normal @ Riverglades 74.4,72.6
- chain: preQuestSingle=[95261]

## 95293 Smuggler's Special  [ql 42 req 38] xp=1700 
- start: Friz Frazzlespark(npc 255897) @ Riverglades 77.1,52.9
- end: Captain Bentcoin @ Riverglades 91.3,39.7
- obj: Deliver The Friz Special to Captain Bentcoin in Eastwind Shore.
- chain: preQuestSingle=[95288] nextQuestInChain=95294

## 95294 Smuggler's Bargain  [ql 42 req 38] xp=345 
- start: Captain Haynes(npc 260391) @ Riverglades 91.2,39.8
- end: Friz Frazzlespark @ Riverglades 77.1,52.9
- obj: Return to Friz Frazzlespark in Powderfuse Port.
- chain: preQuestSingle=[95293] nextQuestInChain=95296

## 95912 WANTED: Blademaster Kaijo  [ql 42 req 38] xp=4300 ELITE
- start: Wanted(object 707245) @ Riverglades 65.9,81.1
- end: Ember Bladewhisper @ Riverglades 66.2,79.6
- obj: Bring the Blademaster's Banner to Ember Bladewhisper in Farholde Keep.
  - drop:Blademaster's Banner: Blademaster Kaijo L42-42 elite @ Riverglades 58.6,39.0

## 95991 WANTED: Ghostmaw  [ql 42 req 38] xp=4300 ELITE
- start: WANTED!(object 645166) @ Riverglades 65.6,80.8
- end: Wheatley @ Riverglades 63.5,85.1
- obj: Bring Ghostmaw's Fang to Wheatley in Farholde Keep.
  - drop:Ghostmaw's Fang: Ghostmaw L42-42 elite @ Riverglades 52.8,54.8

## 95935 Hail the Dragonslayer  [ql 43 req 36] xp=4450 ELITE
- start: 
- end: Cedric Dalton @ Riverglades 39.6,74.7
- obj: Take the Head of Scaldaron to Cedric Dalton at the Southern Watch.
  - drop:Head of Scaldaron: Scaldaron L43-43 rare-elite @ Riverglades 30.4,72.3

## 95119 Unfriendly Competition  [ql 43 req 38] xp=3600 
- start: Wharfmaster Whizzbuzz(npc 259961) @ Riverglades 79.5,52.7
- end: Wharfmaster Whizzbuzz @ Riverglades 79.5,52.7
- obj: Kill 10 Eastsea Buccaneers and 10 Eastsea Musketeers along the Eastwind Shore, north of Powderfuse Port.
  - kill: Eastsea Buccaneer L41-42 normal @ Riverglades 86.3,36.4
  - kill: Eastsea Musketeer L42-43 normal @ Riverglades 86.4,36.4

## 95288 Smuggler's Paradise  [ql 43 req 38] xp=3600 
- start: Friz Frazzlespark(npc 255897) @ Riverglades 77.1,52.9
- end: Friz Frazzlespark @ Riverglades 77.1,52.9
- obj: Collect 8 Smuggled Goods for Friz Frazzlespark at Powderfuse Port.
  - drop:Smuggled Goods: Eastsea Buccaneer L41-42 normal @ Riverglades 86.3,36.4
  - drop:Smuggled Goods: Eastsea Musketeer L42-43 normal @ Riverglades 86.4,36.4
- chain: preQuestSingle=[93976, 94928] nextQuestInChain=95293

## 96015 A Miner Problem  [ql 43 req 38] xp=3600 
- start: Sergeant Riftan(npc 258023) @ Riverglades 30.7,49.1
- end: Sergeant Riftan @ Riverglades 30.7,49.1
- obj: Defeat 5 Ogre Miners and 5 Twilight Subjugators in the cave near the Twilight's Shroud for Sergeant Riftan.
  - kill: Ogre Miner L42-43 normal @ Riverglades 26.5,35.6
  - kill: Twilight Subjugator L41-42 normal @ Riverglades 27.3,35.4
- chain: preQuestSingle=[94886]

## 96125 In Need of Relief  [ql 43 req 38] xp=360 
- start: Watcher Cornelius(npc 259352) @ Riverglades 59.5,64.0
- end: Dunston Willis @ Riverglades 68.5,12.8
- obj: Find Dunston Willis somewhere among the ogres in Bolder'ok.
- chain: preQuestGroup=[94924, 94925] nextQuestInChain=96126

## 94907 A Small Favor  [ql 44 req 36] xp=3750 
- start: Ashe Amberhall(npc 257591) @ Riverglades 66.8,81.1
- end: Ashe Amberhall @ Riverglades 66.8,81.1
- obj: Summon a Twilight's Thrall from a conduit within the Twilight Shroud and capture it with Amberhall's Soulstone.
  - kill: Twilight Thrall L44-44 normal @ Riverglades 26.6,47.8
- chain: preQuestSingle=[94881] nextQuestInChain=94984

## 94886 The Western Front  [ql 44 req 38] xp=375 
- start: Demar Brant(npc 257558) @ Riverglades 66.7,81.0
- end: Sergeant Riftan @ Riverglades 30.7,49.1
- obj: Find Sergeant Riftan near the Twilight's Shroud to the west.
- chain: preQuestSingle=[94879]

## 94888 No Soldier Left Behind  [ql 44 req 38] xp=3750 
- start: Sergeant Riftan(npc 258023) @ Riverglades 30.7,49.1
- end: Sergeant Riftan @ Riverglades 30.7,49.1
- obj: Rescue 5 Farholde Scouts within the Twilight's Shroud for Sergeant Riftan.
- chain: preQuestSingle=[94886]

## 94889 Carving a Path  [ql 44 req 38] xp=3750 
- start: Sergeant Riftan(npc 258023) @ Riverglades 30.7,49.1
- end: Sergeant Riftan @ Riverglades 30.7,49.1
- obj: Defeat 8 Twilight Fanatics, 8 Twilight Corrupters, and 8 Twilight Champions within the Twilight's Shroud for Sergeant Riftan.
  - kill: Twilight Fanatic L42-43 normal @ Riverglades 29.5,43.0
  - kill: Twilight Corrupter L42-43 normal @ Riverglades 27.9,43.1
  - kill: Twilight Champion L43-44 normal @ Riverglades 28.7,43.2
- chain: preQuestSingle=[94886]

## 94927 Dunston Checks Out  [ql 44 req 38] xp=4650 
- start: Dunston Willis(npc 259057) @ Riverglades 68.5,12.8
- end: Watcher Cornelius @ Riverglades 59.5,64.0
- obj: Help Dunston break out of Bolder'ok then return to Watcher Cornelius.
- chain: preQuestSingle=[96126]

## 95122 Unchecked Expansion  [ql 44 req 38] xp=3750 
- start: Wharfmaster Whizzbuzz(npc 259961) @ Riverglades 79.5,52.7
- end: Wharfmaster Whizzbuzz @ Riverglades 79.5,52.7
- obj: Kill 8 Eastsea Raiders and 8 Eastsea Bombardiers for Wharfmaster Whizzbuzz.
  - kill: Eastsea Raider L44-45 normal @ Riverglades 81.1,33.7
  - kill: Eastsea Bombardier L43-44 normal @ Riverglades 81.0,33.7
- chain: preQuestSingle=[95119]

## 95123 A Blast Ye Scurvy Dogs!  [ql 44 req 38] xp=3750 
- start: Wharfmaster Whizzbuzz(npc 259961) @ Riverglades 79.5,52.7
- end: Wharfmaster Whizzbuzz @ Riverglades 79.5,52.7
- obj: Steal 5 Eastsea Powder Kegs for Wharfmaster Whizzbuzz.
  - loot:Eastsea Powder Keg: object Powder Keg @ Riverglades 78.8,34.3
- chain: preQuestSingle=[95119]

## 95165 See Ya, Scallywags!  [ql 44 req 38] xp=3750 
- start: Wharfmaster Whizzbuzz(npc 259961) @ Riverglades 79.5,52.7
- end: Wharfmaster Whizzbuzz @ Riverglades 79.5,52.7
- obj: Plant a remote explosive charge on each of the Eastsea's three boats.
- chain: preQuestSingle=[95123]

## 96126 An Ogre's Captive  [ql 44 req 38] xp=3750 
- start: Dunston Willis(npc 259057) @ Riverglades 68.5,12.8
- end: Dunston Willis @ Riverglades 68.5,12.8
- obj: Find Gronok the Butcher, kill him, and bring Dunston the key to his shackles.
  - drop:Gronok's Key: Gronok the Butcher L44-44 normal @ Riverglades 66.8,18.6
- chain: preQuestSingle=[96125] nextQuestInChain=94927

## 94984 Tome of Twilight  [ql 44 req 39] xp=None DUNGEON ELITE
- start: Ashe Amberhall(npc 257591) @ Riverglades 66.8,81.1
- end: Ashe Amberhall @ Riverglades 66.8,81.1
- obj: Kill Nar'gurk within Krol'dok Stronghold and recover any valuable information.
  - drop:Tome of Twilight: Nar'gurk LNone-None elite @ ?
- chain: preQuestSingle=[94907]

## 94894 The Twilight Threat  [ql 45 req 38] xp=4850 
- start: Demar Brant(npc 257558) @ Riverglades 66.7,81.0
- end: Highlord Bolvar Fordragon @ Stormwind City 80.2,38.4
- obj: Deliver Kilgar's Head to Bolvar Fordragon within Stormwind Keep in Stormwind City.
- chain: preQuestSingle=[94891]

## 94926 Drop the Hammer  [ql 45 req 38] xp=4850 ELITE
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Demar Brant @ Riverglades 66.7,81.0
- obj: Take Komuk's Maul to Farholde Keep as proof of the ogre's demise.
  - drop:Komuk's Warmaul: Komuk L45-45 elite @ Riverglades 68.4,35.0

## 95124 Admiral Lamora  [ql 45 req 38] xp=3900 
- start: Wharfmaster Whizzbuzz(npc 259961) @ Riverglades 79.5,52.7
- end: Wharfmaster Whizzbuzz @ Riverglades 79.5,52.7
- obj: Slay Admiral Lamora, locate his stash of loot, and return it to Wharfmaster Whizzbuzz.
  - kill: Admiral Lamora L45-45 normal @ Riverglades 90.6,30.3
  - loot:Lamora's Loot: object Admiral's Treasure Chest @ Riverglades 90.5,29.3
- chain: preQuestSingle=[95123]

## 94982 Eye of Mugg  [ql 45 req 40] xp=None DUNGEON ELITE
- start: Demar Brant(npc 257558) @ Riverglades 66.7,81.0
- end: Demar Brant @ Riverglades 66.7,81.0
- obj: Infiltrate Krol'dok Stronghold and return to Commander Brant with proof of their leader's demise.
  - drop:Eye of Mugg: Overlord Mugg LNone-None elite @ ?

## 94890 Bring Me His Head  [ql 46 req 38] xp=5050 ELITE
- start: Sergeant Riftan(npc 258023) @ Riverglades 30.7,49.1
- end: Sergeant Riftan @ Riverglades 30.7,49.1
- obj: Defeat Overlord Kilgar within the Twilight's Shroud and bring his head to Sergeant Riftan.
  - drop:Kilgar's Head: Overlord Kilgar L46-46 elite @ Riverglades 25.9,44.2
- chain: preQuestGroup=[94888, 94889] nextQuestInChain=94891

## 94891 News to Farholde  [ql 46 req 38] xp=4050 
- start: Sergeant Riftan(npc 258023) @ Riverglades 30.7,49.1
- end: Ashe Amberhall @ Riverglades 66.8,81.1
- obj: Return to Ashe Amberhall in Farholde Keep.
- chain: preQuestSingle=[94890]

## 94887 Saving Marshal Ryan  [ql 47 req 36] xp=2100 
- start: Demar Brant(npc 257558) @ Riverglades 66.7,81.0
- end: Marshal Ryan @ Riverglades 26.1,40.8
- obj: Find Marshal Ryan within the Twilight's Shroud.
- chain: preQuestSingle=[94885] nextQuestInChain=94892

## 94892 Dying Wish  [ql 47 req 36] xp=4200 
- start: Marshal Ryan(npc 257250) @ Riverglades 26.1,40.8
- end: Demar Brant @ Riverglades 66.7,81.0
- obj: Return Marshal Ryan's crest to Knight Commander Demar Brant in Farholde Keep.
- chain: preQuestSingle=[94887] nextQuestInChain=94893

## 94893 Delivering Closure  [ql 47 req 36] xp=4200 
- start: Demar Brant(npc 257558) @ Riverglades 66.7,81.0
- end: Abigail Lawson @ Stormwind City 50.1,51.5
- obj: Deliver Marshal Ryan's Crest to Abigail Lawson in the Cathedral Square of Stormwind City.
- chain: preQuestSingle=[94892]

## 94832 Belle's Ring  [ql 58 req 54] xp=620 
- start: Sefira Everbright(npc 244517) @ Mount Hyjal 15.7,54.7
- end: Daythor Brellan @ Mount Hyjal 15.6,52.1
- obj: Show the ring to Daythor Brellan.
- chain: preQuestSingle=[95218] nextQuestInChain=96077
