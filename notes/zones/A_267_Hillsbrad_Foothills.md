# A quests: Hillsbrad Foothills (267) — 39 quests

## 98459 A Lack of Virtue  [ql 21 req 18] xp=165 
- start: Tom "Half-fish" Wilson(npc 254078) @ Hillsbrad Foothills 51.2,66.5
- end: Bart Tidewater @ Wetlands 8.7,58.1
- obj: Deliver Tom's Gift to Bart Tidewater in Menethil Harbor in the Wetlands.

## 98059 Hillsbrad's Hoard  [ql 27 req 23] xp=2200 
- start: Captain McManus(npc 251493) @ Hillsbrad Foothills 46.4,50.2
- end: Captain McManus @ Hillsbrad Foothills 46.4,50.2
- obj: Place the Sealed Company Request you were given on the bookkeeping table within Hillsbrad's town hall.

## 98071 Brewer's Trade  [ql 27 req 23] xp=2200 
- start: Brewmeister Bilger(npc 2705) @ Hillsbrad Foothills 52.1,58.7
- end: Brewmeister Bilger @ Hillsbrad Foothills 52.1,58.7
- obj: Deliver the bottles of Fallrook Varietal to Dun Garok in southeast Hillsbrad Foothills, and bring back a sack of their Homebrew Hops.

## 536 Down the Coast  [ql 30 req 25] xp=1850 
- start: Lieutenant Farren Orinelle(npc 2228) @ Hillsbrad Foothills 51.5,58.4
- end: Lieutenant Farren Orinelle @ Hillsbrad Foothills 51.5,58.4
- obj: Kill 10 Torn Fin Tidehunters and 10 Torn Fin Oracles for Lieutenant Farren Orinelle in Southshore.
  - kill: Torn Fin Tidehunter L31-32 normal @ Hillsbrad Foothills 42.6,68.6
  - kill: Torn Fin Oracle L30-31 normal @ Hillsbrad Foothills 42.1,68.3
- chain: nextQuestInChain=559 breadcrumbs=[98219]

## 555 Soothing Turtle Bisque  [ql 31 req 28] xp=2500 ELITE
- start: Chef Jessen(npc 2430) @ Hillsbrad Foothills 51.9,58.7
- end: Chef Jessen @ Hillsbrad Foothills 51.9,58.7
- obj: Bring 10 pieces of Turtle Meat and some Soothing Spices to Chef Jessen in Southshore.
  - drop:Turtle Meat: Snapjaw L29-31 normal @ Alterac Mountains 39.7,42.7
  - drop:Turtle Meat: Saltwater Snapjaw L49-50 normal @ The Hinterlands 80.8,59.0
  - drop:Turtle Meat: Sparkleshell Tortoise L30-31 normal @ Thousand Needles 76.4,58.2
  - drop:Turtle Meat: Sparkleshell Snapper L34-35 normal @ Thousand Needles 81.8,65.0
  - drop:Turtle Meat: Sparkleshell Borer L32-33 normal @ Thousand Needles 80.9,85.9
  - drop:Turtle Meat: Mudrock Tortoise L36-37 normal @ Dustwallow Marsh 60.8,23.5
  - drop:Turtle Meat: Mudrock Spikeshell L37-38 normal @ Dustwallow Marsh 61.1,18.4
  - drop:Turtle Meat: Mudrock Burrower L39-40 normal @ Dustwallow Marsh 52.9,42.0
- chain: exclusiveTo=[7321]

## 559 Farren's Proof  [ql 32 req 25] xp=2550 
- start: Lieutenant Farren Orinelle(npc 2228) @ Hillsbrad Foothills 51.5,58.4
- end: Lieutenant Farren Orinelle @ Hillsbrad Foothills 51.5,58.4
- obj: Collect 10 Murloc Heads from the murlocs on the Western Strand for Lieutenant Farren Orinelle in Southshore.
  - drop:Murloc Head: Torn Fin Muckdweller L28-29 normal @ Hillsbrad Foothills 27.0,70.5
  - drop:Murloc Head: Torn Fin Coastrunner L29-30 normal @ Hillsbrad Foothills 28.0,71.2
  - drop:Murloc Head: Torn Fin Oracle L30-31 normal @ Hillsbrad Foothills 42.1,68.3
  - drop:Murloc Head: Torn Fin Tidehunter L31-32 normal @ Hillsbrad Foothills 42.6,68.6
  - drop:Murloc Head: Scargil L30-30 rare @ Hillsbrad Foothills 29.1,73.6
- chain: preQuestSingle=[536] nextQuestInChain=560

## 560 Farren's Proof  [ql 32 req 25] xp=255 
- start: Lieutenant Farren Orinelle(npc 2228) @ Hillsbrad Foothills 51.5,58.4
- end: Marshal Redpath @ Hillsbrad Foothills 49.5,58.7
- obj: Deliver the sack of murloc heads to Marshall Redpath in Southshore.
- chain: preQuestSingle=[559] nextQuestInChain=561

## 561 Farren's Proof  [ql 32 req 25] xp=255 
- start: Marshal Redpath(npc 2263) @ Hillsbrad Foothills 49.5,58.7
- end: Lieutenant Farren Orinelle @ Hillsbrad Foothills 51.5,58.4
- obj: Speak with Lieutenant Farren Orinelle in Southshore.
- chain: preQuestSingle=[560] nextQuestInChain=562

## 562 Stormwind Ho!  [ql 32 req 25] xp=1950 
- start: Lieutenant Farren Orinelle(npc 2228) @ Hillsbrad Foothills 51.5,58.4
- end: Lieutenant Farren Orinelle @ Hillsbrad Foothills 51.5,58.4
- obj: Kill 10 Daggerspine Shorehunters and 10 Daggerspine Sirens for Lieutenant Farren Orinelle in Southshore.
  - kill: Daggerspine Shorehunter L30-31 normal @ Hillsbrad Foothills 56.5,69.8
  - kill: Daggerspine Siren L31-32 normal @ Hillsbrad Foothills 57.3,68.7
- chain: preQuestSingle=[561] nextQuestInChain=563

## 563 Reassignment  [ql 32 req 25] xp=3200 
- start: Lieutenant Farren Orinelle(npc 2228) @ Hillsbrad Foothills 51.5,58.4
- end: Major Samuelson @ Stormwind City 75.8,36.7
- obj: Deliver Farren's report to Major Samuelson in Stormwind Keep.
- chain: preQuestSingle=[562]

## 505 Syndicate Assassins  [ql 33 req 26] xp=1950 
- start: Magistrate Henry Maleb(npc 2276) @ Hillsbrad Foothills 48.1,59.1
- end: Magistrate Henry Maleb @ Hillsbrad Foothills 48.1,59.1
- obj: Kill 12 Syndicate Footpads and 8 Syndicate Thieves, then return to Magistrate Henry Maleb in Southshore.
  - kill: Syndicate Footpad L32-33 normal @ Alterac Mountains 54.5,72.3
  - kill: Syndicate Thief L33-34 normal @ Alterac Mountains 53.1,75.4

## 98463 Talk of the Town  [ql 33 req 28] xp=265 
- start: Barkeep Kelly(npc 2366) @ Hillsbrad Foothills 51.6,58.6
- end: Nixxrax Fillamug @ Stranglethorn Vale 27.0,77.2
- obj: Visit Nixxrax Fillamug in the Salty Sailor Tavern in Booty Bay in Stranglethorn.

## 659 Hints of a New Plague?  [ql 33 req 30] xp=1300 
- start: Phin Odelic(npc 2711) @ Hillsbrad Foothills 50.4,59.0
- end: Quae @ Arathi Highlands 60.2,53.9
- obj: Find Quae and Kinelory near the Go'Shek Farm in the Arathi Highlands.
- chain: nextQuestInChain=658

## 92432 An Alarming Request  [ql 33 req 30] xp=660 
- start: Emissary Jacques(npc 247264) @ Hillsbrad Foothills 48.3,60.0
- end: Image of Archmage Modera @ Silverpine Forest 68.6,45.1
- obj: Report to the Image of Archmage Modera near the City of Dalaran.
- chain: nextQuestInChain=92458

## 565 Bartolo's Yeti Fur Cloak  [ql 34 req 29] xp=2700 
- start: Bartolo Ginsetti(npc 2438) @ Hillsbrad Foothills 49.4,55.5
- end: Bartolo Ginsetti @ Hillsbrad Foothills 49.4,55.5
- obj: Bring Bartolo Ginsetti of Southshore a Bolt of Wool, a Hillman's Cloak, Fine Thread and 10 clumps of Yeti Fur.
  - loot:Bolt of Woolen Cloth: object 2847 @ ?
  - loot:Bolt of Woolen Cloth: object Battered Chest @ Redridge Mountains 24.2,48.6
  - loot:Bolt of Woolen Cloth: object Solid Chest @ Wetlands 36.3,44.6
  - loot:Bolt of Woolen Cloth: object Solid Chest @ Duskwood 50.9,62.2
  - loot:Bolt of Woolen Cloth: object Solid Chest @ Stranglethorn Vale 35.6,18.0
  - loot:Bolt of Woolen Cloth: object 3714 @ ?
  - drop:Yeti Fur: Cave Yeti L30-31 normal @ Hillsbrad Foothills 44.9,31.1
  - drop:Yeti Fur: Ferocious Yeti L31-32 normal @ Hillsbrad Foothills 43.9,28.7

## 514 Letter to Stormpike  [ql 34 req 30] xp=1350 
- start: Loremaster Dibbs(npc 2277) @ Hillsbrad Foothills 50.6,57.1
- end: Prospector Stormpike @ Ironforge 74.6,11.7
- obj: Take the Cleverly Encrypted Letter to Prospector Stormpike in Ironforge.
- chain: preQuestSingle=[511] nextQuestInChain=525

## 564 Costly Menace  [ql 34 req 30] xp=2700 
- start: Darren Malvew(npc 2382) @ Hillsbrad Foothills 52.4,56.0
- end: Darren Malvew @ Hillsbrad Foothills 52.4,56.0
- obj: Darren Malvew of Southshore wants you to kill 8 Mountain Lions and 10 Hulking Mountain Lions.
  - kill: Mountain Lion L32-33 normal @ Alterac Mountains 41.8,77.2
  - kill: Hulking Mountain Lion L33-34 normal @ Alterac Mountains 55.4,52.0

## 512 Noble Deaths  [ql 36 req 26] xp=2800 
- start: Magistrate Henry Maleb(npc 2276) @ Hillsbrad Foothills 48.1,59.1
- end: Magistrate Henry Maleb @ Hillsbrad Foothills 48.1,59.1
- obj: Bring 7 Alterac Signet Rings to Magistrate Maleb in Southshore.
  - drop:Alterac Signet Ring: Syndicate Spy L35-36 normal @ Alterac Mountains 60.9,44.1
  - drop:Alterac Signet Ring: Syndicate Sentry L36-37 normal @ Alterac Mountains 53.4,25.2
  - drop:Alterac Signet Ring: Syndicate Saboteur L37-38 normal @ Alterac Mountains 54.9,24.6
  - drop:Alterac Signet Ring: Syndicate Assassin L38-39 normal @ Alterac Mountains 39.6,17.2
  - drop:Alterac Signet Ring: Syndicate Enforcer L39-40 normal @ Alterac Mountains 39.7,17.3
  - drop:Alterac Signet Ring: Syndicate Wizard L34-35 normal @ Alterac Mountains 61.4,45.3
  - drop:Alterac Signet Ring: Gravis Slipknot L36-36 rare @ Alterac Mountains 58.2,41.9
- chain: preQuestSingle=[510]

## 500 Crushridge Bounty  [ql 36 req 30] xp=3500 ELITE
- start: Marshal Redpath(npc 2263) @ Hillsbrad Foothills 49.5,58.7
- end: Marshal Redpath @ Hillsbrad Foothills 49.5,58.7
- obj: Gather 9 Dirty Knucklebones from Crushridge ogres in the Alterac Mountains. Bring them to Marshal Redpath in Southshore.
  - drop:Dirty Knucklebones: Crushridge Ogre L34-35 normal @ Alterac Mountains 50.0,45.0
  - drop:Dirty Knucklebones: Crushridge Brute L35-36 normal @ Alterac Mountains 49.1,45.4
  - drop:Dirty Knucklebones: Crushridge Mauler L36-37 elite @ Alterac Mountains 42.6,46.0
  - drop:Dirty Knucklebones: Crushridge Mage L37-38 elite @ Alterac Mountains 41.4,45.2
  - drop:Dirty Knucklebones: Crushridge Enforcer L38-39 elite @ Alterac Mountains 38.4,53.0
  - drop:Dirty Knucklebones: Crushridge Warmonger L39-40 elite @ Alterac Mountains 36.7,54.1
  - drop:Dirty Knucklebones: Crushridge Plunderer L36-37 elite @ Alterac Mountains 37.2,54.4
- chain: nextQuestInChain=504

## 657 Hints of a New Plague?  [ql 36 req 30] xp=None 
- start: Quae(npc 2712) @ Arathi Highlands 60.2,53.9
- end: Kinelory @ Arathi Highlands 60.2,53.9
- obj: Speak to Kinelory.
- chain: preQuestSingle=[658] nextQuestInChain=660

## 658 Hints of a New Plague?  [ql 36 req 30] xp=2800 
- start: Quae(npc 2712) @ Arathi Highlands 60.2,53.9
- end: Quae @ Arathi Highlands 60.2,53.9
- obj: Find the Forsaken Courier and bring back her Sealed Folder to Quae near the Go'Shek Farm.
  - drop:Sealed Folder: Forsaken Courier L35-35 normal @ Arathi Highlands 52.5,61.5
  - loot:Sealed Folder: object Alterac Granite @ Hillsbrad Foothills 44.0,29.3
- chain: preQuestSingle=[659] nextQuestInChain=657

## 660 Hints of a New Plague?  [ql 37 req 30] xp=2850 
- start: Kinelory(npc 2713) @ Arathi Highlands 60.2,53.9
- end: Quae @ Arathi Highlands 60.2,53.9
- obj: Protect Kinelory until she returns to Quae.
- chain: preQuestSingle=[657] nextQuestInChain=661

## 661 Hints of a New Plague?  [ql 37 req 30] xp=3550 
- start: Quae(npc 2712) @ Arathi Highlands 60.2,53.9
- end: Phin Odelic @ Hillsbrad Foothills 50.4,59.0
- obj: Find Phin Odelic in Southshore.
- chain: preQuestSingle=[660]

## 540 Preserving Knowledge  [ql 38 req 20] xp=3550 ELITE
- start: Loremaster Dibbs(npc 2277) @ Hillsbrad Foothills 50.6,57.1
- end: Loremaster Dibbs @ Hillsbrad Foothills 50.6,57.1
- obj: Bring 5 Recovered Tomes and the Worn Leather Book containing The Arm of Gri'lek to Loremaster Dibbs in Southshore.
  - drop:Recovered Tome: Crushridge Ogre L34-35 normal @ Alterac Mountains 50.0,45.0
  - drop:Recovered Tome: Crushridge Brute L35-36 normal @ Alterac Mountains 49.1,45.4
  - drop:Recovered Tome: Crushridge Mauler L36-37 elite @ Alterac Mountains 42.6,46.0
  - drop:Recovered Tome: Crushridge Mage L37-38 elite @ Alterac Mountains 41.4,45.2
  - drop:Recovered Tome: Crushridge Enforcer L38-39 elite @ Alterac Mountains 38.4,53.0
  - drop:Recovered Tome: Crushridge Warmonger L39-40 elite @ Alterac Mountains 36.7,54.1
  - drop:Recovered Tome: Crushridge Plunderer L36-37 elite @ Alterac Mountains 37.2,54.4
  - loot:Worn Leather Book: object Weathered Bookcase @ Alterac Mountains 38.4,46.4
- chain: preQuestSingle=[538] nextQuestInChain=542

## 542 Return to Milton  [ql 38 req 20] xp=3550 
- start: Loremaster Dibbs(npc 2277) @ Hillsbrad Foothills 50.6,57.1
- end: Milton Sheaf @ Stormwind City 77.1,30.2
- obj: Bring the Tomes of Alterac to Milton Sheaf in Stormwind.
- chain: preQuestSingle=[540]

## 554 Stormpike's Deciphering  [ql 40 req 28] xp=1550 
- start: Loremaster Dibbs(npc 2277) @ Hillsbrad Foothills 50.6,57.1
- end: Prospector Stormpike @ Ironforge 74.6,11.7
- obj: Take the Ensorcelled Parchment to Prospector Stormpike in Ironforge.
- chain: preQuestSingle=[551]

## 504 Crushridge Warmongers  [ql 40 req 30] xp=4700 ELITE
- start: Marshal Redpath(npc 2263) @ Hillsbrad Foothills 49.5,58.7
- end: Marshal Redpath @ Hillsbrad Foothills 49.5,58.7
- obj: Slay 15 Crushridge Warmongers, then return to Marshal Redpath in Southshore.
  - kill: Crushridge Warmonger L39-40 elite @ Alterac Mountains 36.7,54.1
- chain: preQuestSingle=[500]

## 523 Baron's Demise  [ql 40 req 30] xp=3900 
- start: Magistrate Henry Maleb(npc 2276) @ Hillsbrad Foothills 48.1,59.1
- end: Magistrate Henry Maleb @ Hillsbrad Foothills 48.1,59.1
- obj: Bring the Head of Baron Vardus to Magistrate Maleb in Southshore.
  - drop:Head of Baron Vardus: Baron Vardus L40-40 normal @ Alterac Mountains 55.2,27.4
- chain: preQuestSingle=[522]

## 537 Dark Council  [ql 40 req 30] xp=3150 
- start: Magistrate Henry Maleb(npc 2276) @ Hillsbrad Foothills 48.1,59.1
- end: Magistrate Henry Maleb @ Hillsbrad Foothills 48.1,59.1
- obj: Kill 4 Argus Shadow Mages.
- obj: 
  - kill: Argus Shadow Mage L35-36 normal @ Alterac Mountains 57.9,35.1
  - drop:Head of Nagaz: Nagaz L40-40 normal @ Alterac Mountains 39.2,14.3
- chain: preQuestSingle=[525]

## 95787 Take Two With Water  [ql 40 req 30] xp=None DUNGEON
- start: Loremaster Dibbs(npc 2277) @ Hillsbrad Foothills 50.6,57.1
- end: Loremaster Dibbs @ Hillsbrad Foothills 50.6,57.1
- obj: Use the hide and charcoal to create rubbings of the tablets found in the Drowned City.
  - loot:The First Tablet of I'lalai: object 642943 @ ?
  - loot:The Second Tablet of I'lalai: object 642944 @ ?
  - loot:The Third Tablet of I'lalai: object 642945 @ ?
  - loot:The Fourth Tablet of I'lalai: object 642946 @ ?
- chain: preQuestSingle=[95786]

## 95788 Magics of the Drowned City  [ql 40 req 30] xp=None DUNGEON ELITE
- start: Loremaster Dibbs(npc 2277) @ Hillsbrad Foothills 50.6,57.1
- end: Loremaster Dibbs @ Hillsbrad Foothills 50.6,57.1
- obj: Collect 5 I'lalai Fetishes from trolls in the Drowned City.
  - drop:I'lalai Fetish: Risen Sentry LNone-None elite @ ?
  - drop:I'lalai Fetish: Profane Necromancer LNone-None elite @ ?
  - drop:I'lalai Fetish: Undying Offering LNone-None elite @ ?
- chain: preQuestSingle=[95786]

## 95798 The Web of Magic  [ql 40 req 30] xp=2350 
- start: Loremaster Dibbs(npc 2277) @ Hillsbrad Foothills 50.6,57.1
- end: Abra Cadabra @ Alterac Mountains 12.0,70.5
- obj: Bring the I'lalai Fetish to Abra Cadabra in Dalaran.
- chain: preQuestSingle=[95788]

## 95799 Findings for the Explorer's League  [ql 40 req 30] xp=2350 
- start: Loremaster Dibbs(npc 2277) @ Hillsbrad Foothills 50.6,57.1
- end: Historian Karnik @ Ironforge 77.5,11.8
- obj: Bring Loremaster Dibbs' I'lalai Translations to Historian Karnik in Ironforge.
- chain: preQuestSingle=[95787]

## 1053 In the Name of the Light  [ql 40 req 34] xp=4700 DUNGEON ELITE
- start: Raleigh the Devout(npc 3980) @ Hillsbrad Foothills 51.5,58.4
- end: Raleigh the Devout @ Hillsbrad Foothills 51.5,58.4
- obj: Kill High Inquisitor Whitemane, Scarlet Commander Mograine, Herod, the Scarlet Champion and Houndmaster Loksey and then report back to Raleigh the Devout in Southshore.
  - kill: High Inquisitor Whitemane L42-42 elite @ ?
  - kill: Scarlet Commander Mograine L42-42 elite @ ?
  - kill: Herod L40-40 elite @ ?
  - kill: Houndmaster Loksey L34-34 elite @ ?
- chain: preQuestSingle=[1052]

## 99326 Your First Horse  [ql 40 req 40] xp=None 
- start: Merideth Carlson(npc 2357) @ Hillsbrad Foothills 52.2,55.5
- end: 
- obj: Inspect the riding horses to choose your first mount.
  - kill: Pinto L1-1 normal @ Hillsbrad Foothills 52.3,55.4
  - kill: Brown Horse L1-1 normal @ Hillsbrad Foothills 52.3,55.5
  - kill: Chestnut Mare L1-1 normal @ Hillsbrad Foothills 52.2,55.3
- chain: exclusiveTo=[95511, 96982, 96989, 96994, 96996, 96997, 97017, 97045, 97046, 97171, 97446, 98166]

## 81944 A Newly Discovered Purpose...  [ql 53 req 45] xp=None CLASS:2
- start: Brave Stonetorch(npc 214529) @ Hillsbrad Foothills 67.5,14.8
- end: Brave Stonetorch @ Hillsbrad Foothills 67.5,14.8

## 1658 Crashing the Wickerman Festival  [ql 60 req 25] xp=6600 
- start: Sergeant Hartman(npc 15199) @ Hillsbrad Foothills 50.0,57.4
- end: Sergeant Hartman @ Hillsbrad Foothills 50.0,57.4
- obj: Locate the Forsaken's Wickerman Festival in Tirisfal Glade. Return to Sergeant Hartman in Southshore once you've done so.

## 8373 The Power of Pine  [ql 60 req 25] xp=1650 
- start: Sergeant Hartman(npc 15199) @ Hillsbrad Foothills 50.0,57.4
- end: Sergeant Hartman @ Hillsbrad Foothills 50.0,57.4
- obj: Use a Stink Bomb Cleaner to remove any Forsaken Stink Bomb that's been dropped on Southshore. Return to Sergeant Hartman in Southshore when you're done.

## 7645 Manna-Enriched Horse Feed  [ql 60 req 60] xp=660 CLASS:2 RACE:5
- start: Merideth Carlson(npc 2357) @ Hillsbrad Foothills 52.2,55.5
- end: Merideth Carlson @ Hillsbrad Foothills 52.2,55.5
- obj: Retrieve 20 Enriched Manna Biscuits - the key ingredient in making Manna-Enriched Horse Feed - for Merideth Carlson at Southshore in the Hillsbrad Foothills. The Argent Dawn is known as the sole purve
- obj: 
