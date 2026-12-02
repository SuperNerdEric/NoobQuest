# H quests: Alterac Mountains (36) — 45 quests

## 96779 Syndicate Sabotage  [ql 24 req 24] xp=1950 CLASS:8
- start: Myrokos Silentform(npc 13085) @ Alterac Mountains 84.9,80.4
- end: Myrokos Silentform @ Alterac Mountains 84.9,80.4
- obj: Find Lord Tomas inside Durnholde Keep, in Hillsbrad Foothills, and kill him. Then, return to Myrokos Silentform.
  - kill: Lord Tomas L24-24 normal @ Hillsbrad Foothills 79.5,45.9
- chain: preQuestSingle=[6681]

## 79362 Grant's Shield  [ql 25 req 18] xp=2000 CLASS:64 RACE:162
- start: Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9; Grant's Shield(item 281147) @ ?
- end: Sirra Von'Indi @ Duskwood 72.6,47.6; Bath'rah the Windwatcher @ Alterac Mountains 80.5,66.9
- obj: Find Grant's Mace on one of the skeletons in Raven Hill Cemetery then return to Sirra Von'Indie in Darkshire for more information.
  - drop:Grant's Mace: Skeletal Horror L23-24 normal @ Duskwood 43.8,51.4
  - drop:Grant's Mace: Skeletal Fiend L24-25 normal @ Duskwood 19.9,44.2
  - drop:Grant's Mace: Skeletal Healer L26-27 normal @ Duskwood 16.2,35.8

## 79363 Silvia's Sword  [ql 27 req 18] xp=2200 CLASS:64 RACE:162
- start: Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9; Silvia's Sword(item 281145) @ ?
- end: Sirra Von'Indi @ Duskwood 72.6,47.6; Bath'rah the Windwatcher @ Alterac Mountains 80.5,66.9
- obj: Defeat 7 Defias Night Blades and 7 Defias Enchanters in Addle's Stead then return to Sirra Von'Indi in Darkshire for more information.
  - kill: Defias Night Blade L25-26 normal @ Duskwood 32.4,74.1
  - kill: Defias Enchanter L26-27 normal @ Duskwood 31.2,74.2

## 97287 Shrewd Negotiations  [ql 33 req 24] xp=265 
- start: Magus Wordeen Voidglare(npc 2410) @ Hillsbrad Foothills 61.6,20.9
- end: Archmage Celindra @ Alterac Mountains 14.2,60.0; Image of Archmage Modera @ Silverpine Forest 68.6,45.1
- obj: Speak with the Image of Archmage Modera near Dalaran.
- chain: preQuestSingle=[92458, 96984]

## 79364 Eyes on the Sky  [ql 33 req 30] xp=265 CLASS:64
- start: Rau Cliffrunner(npc 4722) @ Thousand Needles 46.1,51.7; Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9
- end: Prate Cloudseer @ Thousand Needles 53.5,42.6; Bath'rah the Windwatcher @ Alterac Mountains 80.5,66.9
- obj: Speak with Prate Cloudseer in Thousand Needles.
- chain: preQuestSingle=[79360] nextQuestInChain=79361 exclusiveTo=[98338]

## 93680 Key to the City  [ql 33 req 30] xp=None 
- start: Magus Wordeen Voidglare(npc 2410) @ Hillsbrad Foothills 61.6,20.9
- end: Magus Wordeen Voidglare @ Hillsbrad Foothills 61.6,20.9
- obj: Acquire the Dalaran Sewer Key for Magus Wordeen Voidglare in Tarren Mill.
  - loot:Grimy Key: object Warden's Footlocker @ Alterac Mountains 16.3,89.3

## 535 Valik  [ql 34 req 29] xp=270 
- start: Henchman Valik(npc 2333) @ Alterac Mountains 57.2,69.5
- end: Henchman Valik @ Alterac Mountains 57.2,69.5
- obj: Bring a mug of Southshore Stout to Valik in the Syndicate camp.
  - drop:Southshore Stout: Drunken Footpad L32-33 normal @ Alterac Mountains 59.0,68.5

## 92434 Blood in the Streets  [ql 34 req 30] xp=270 
- start: Magus Wordeen Voidglare(npc 2410) @ Hillsbrad Foothills 61.6,20.9
- end: Image of Archmage Modera @ Silverpine Forest 68.6,45.1
- obj: Find a way into Dalaran along the Lordamere Lake.
  - kill: Image of Archmage Modera L60-60 normal @ Silverpine Forest 68.6,45.1
- chain: preQuestSingle=[545] nextQuestInChain=96984

## 79948 Defensive Magics 101  [ql 35 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Manual(object 423896) @ Alterac Mountains 48.5,57.7
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Defensive Magics 101: object Manual @ Alterac Mountains 48.5,57.7

## 545 Dalaran Patrols  [ql 35 req 30] xp=2050 
- start: Magus Wordeen Voidglare(npc 2410) @ Hillsbrad Foothills 61.6,20.9
- end: Magus Wordeen Voidglare @ Hillsbrad Foothills 61.6,20.9
- obj: Kill 6 Dalaran Summoners and 12 Elemental Slaves, then return to Magus Voidglare in Tarren Mill.
  - kill: Dalaran Summoner L32-35 normal @ Alterac Mountains 24.6,57.9
  - kill: Elemental Slave L32-34 normal @ Alterac Mountains 23.6,55.7
- chain: preQuestGroup=[544, 93680] nextQuestInChain=92434

## 6983 You're a Mean One...  [ql 35 req 30] xp=3450 ELITE
- start: Strange Snowman(npc 13636) @ Alterac Mountains 35.4,72.5
- end: Kaymard Copperpinch @ Orgrimmar 53.3,66.5
- obj: Locate and return the Stolen Treats to Kaymard Copperpinch in Orgrimmar. It was last thought to be in the possession of the Abominable Greench, found somewhere in the snowy regions of the Alterac Moun
  - drop:Stolen Treats: The Abominable Greench L36-36 elite @ Alterac Mountains 36.1,62.3
- chain: preQuestSingle=[6963] nextQuestInChain=6984

## 96781 What's the Big Idea?  [ql 36 req 24] xp=2800 CLASS:8
- start: Myrokos Silentform(npc 13085) @ Alterac Mountains 84.9,80.4
- end: Myrokos Silentform @ Alterac Mountains 84.9,80.4
- obj: Steal Barton's Scouting Report by pickpocketing it from him. Then, bring the report to Myrokos Silentform at Ravenholdt Manor.
  - drop:Barton's Scouting Report: Barton L36-36 normal @ Alterac Mountains 62.2,45.5
- chain: preQuestSingle=[6681] nextQuestInChain=96782

## 96783 A Way In  [ql 36 req 24] xp=2800 CLASS:8
- start: Myrokos Silentform(npc 13085) @ Alterac Mountains 84.9,80.4
- end: Syndicate Footlocker @ Arathi Highlands 32.3,26.6
- obj: Steal a Syndicate uniform from Northfold Manor to infiltrate Stromgarde Keep.
- chain: preQuestSingle=[6681] nextQuestInChain=96784

## 95534 Strahnbrad Mystery  [ql 36 req 25] xp=2800 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Kundric Zanden @ Hillsbrad Foothills 48.6,59.0; Shara Blazen @ Hillsbrad Foothills 63.7,21.2
- obj: Solve the mystery of Strahnbrad and report your findings in town in Hillsbrad.
  - kill: Ancient Fire Elemental L34-35 normal @ Alterac Mountains 60.1,45.6

## 506 Blackmoore's Legacy  [ql 36 req 29] xp=2100 
- start: Gol'dir(npc 2316) @ Alterac Mountains 60.0,43.7
- end: Krusk @ Hillsbrad Foothills 63.2,20.7
- obj: Return the information gathered by Gol'dir to Krusk in Tarren Mill.
- chain: preQuestSingle=[503] nextQuestInChain=507

## 1714 Essence of the Exile  [ql 37 req 30] xp=None CLASS:1 REPEAT
- start: Bath'rah's Cauldron(object 89931) @ Alterac Mountains 79.3,66.8
- end: Bath'rah's Cauldron @ Alterac Mountains 79.3,66.8
  - drop:Thundering Charm: Drywhisker Kobold L35-36 normal @ Arathi Highlands 78.9,38.3
  - drop:Thundering Charm: Drywhisker Surveyor L37-38 normal @ Arathi Highlands 84.8,31.5
  - drop:Thundering Charm: Drywhisker Digger L36-37 normal @ Arathi Highlands 84.6,32.6
  - drop:Thundering Charm: Thundering Exile L38-39 normal @ Arathi Highlands 51.9,50.6
  - drop:Burning Charm: Drywhisker Kobold L35-36 normal @ Arathi Highlands 78.9,38.3
  - drop:Burning Charm: Drywhisker Surveyor L37-38 normal @ Arathi Highlands 84.8,31.5
  - drop:Burning Charm: Drywhisker Digger L36-37 normal @ Arathi Highlands 84.6,32.6
  - drop:Burning Charm: Burning Exile L38-39 normal @ Arathi Highlands 25.6,30.4

## 508 Taretha's Gift  [ql 40 req 29] xp=3900 
- start: Elysa(npc 2317) @ Alterac Mountains 39.3,14.3
- end: Krusk @ Hillsbrad Foothills 63.2,20.7
- obj: Return Taretha's pendant to Krusk in Tarren Mill.
- chain: preQuestSingle=[507]

## 1712 Cyclonian  [ql 40 req 30] xp=2350 CLASS:1
- start: Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9
- end: Bath'rah the Windwatcher @ Alterac Mountains 80.5,66.9
- obj: Bring the items on Bath'rah's Parchment to Bath'rah the Windwatcher in Alterac.
  - loot:Liferoot: object Liferoot @ Stranglethorn Vale 32.4,33.8
  - drop:Bloodscalp Tusk: Bloodscalp Warrior L33-34 normal @ Stranglethorn Vale 32.3,17.2
  - drop:Bloodscalp Tusk: Bloodscalp Scout L34-35 normal @ Stranglethorn Vale 24.8,11.7
  - drop:Bloodscalp Tusk: Bloodscalp Hunter L34-35 normal @ Stranglethorn Vale 25.0,11.2
  - drop:Bloodscalp Tusk: Bloodscalp Berserker L36-37 normal @ Stranglethorn Vale 22.5,10.5
  - drop:Bloodscalp Tusk: Bloodscalp Witch Doctor L37-37 normal @ Stranglethorn Vale 22.0,11.3
  - drop:Bloodscalp Tusk: Bloodscalp Headhunter L36-37 normal @ Stranglethorn Vale 23.0,10.1
  - drop:Bloodscalp Tusk: Bloodscalp Axe Thrower L33-34 normal @ Stranglethorn Vale 32.0,17.4
- chain: preQuestSingle=[1791] nextQuestInChain=1713 childQuests=[1714]

## 1713 The Summoning  [ql 40 req 30] xp=2350 CLASS:1 ELITE
- start: Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9
- end: Bath'rah the Windwatcher @ Alterac Mountains 80.5,66.9
- obj: Bring the Whirlwind Heart to Bath'rah Windwatcher.
  - drop:Whirlwind Heart: Cyclonian L40-40 elite @ Alterac Mountains 80.3,62.1
- chain: preQuestSingle=[1712] nextQuestInChain=1792

## 1792 Whirlwind Weapon  [ql 40 req 30] xp=3900 CLASS:1
- start: Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9
- end: Bath'rah the Windwatcher @ Alterac Mountains 80.5,66.9
- chain: preQuestSingle=[1713]

## 79365 With Wind Beneath Your Wings  [ql 40 req 30] xp=None CLASS:64 RACE:34
- start: Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9
- end: Rau Cliffrunner @ Thousand Needles 46.1,51.7
- obj: Return to Rau Cliffrunner in Thousand Needles at Freewind Post.

## 79361 Storm, Earth, and Fire  [ql 43 req 30] xp=3600 CLASS:64 ELITE
- start: Prate Cloudseer(npc 5905) @ Thousand Needles 53.5,42.6; Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9
- end: Prate Cloudseer @ Thousand Needles 53.5,42.6; Bath'rah the Windwatcher @ Alterac Mountains 80.5,66.9
- obj: Collect 5 Twisted Fire Totems, 5 Twisted Earth Totems, 5 Twisted Air Totems, and 5 Twisted Water Totems for Prate Cloudseer in Thousand Needles.
  - drop:Twisted Water Totem: Mirefin Puddlejumper L35-36 normal @ Dustwallow Marsh 57.1,21.4
  - drop:Twisted Water Totem: Mirefin Murloc L35-36 normal @ Dustwallow Marsh 56.9,17.7
  - drop:Twisted Water Totem: Mirefin Warrior L37-38 normal @ Dustwallow Marsh 61.4,15.3
  - drop:Twisted Water Totem: Mirefin Muckdweller L36-37 normal @ Dustwallow Marsh 60.5,8.8
  - drop:Twisted Water Totem: Mirefin Coastrunner L36-37 normal @ Dustwallow Marsh 56.7,15.6
  - drop:Twisted Water Totem: Mirefin Oracle L37-38 normal @ Dustwallow Marsh 60.6,8.7
  - drop:Twisted Earth Totem: Lost One Mudlurker L34-35 normal @ Swamp Of Sorrows 48.5,31.1
  - drop:Twisted Earth Totem: Lost One Fisherman L35-36 normal @ Swamp Of Sorrows 52.1,31.1
- chain: preQuestSingle=[79364] nextQuestInChain=79366

## 80411 The Talisman of Kazdor  [ql 50 req 45] xp=4700 CLASS:8
- start: Fahrad(npc 6707) @ Alterac Mountains 84.5,80.3
- end: Fahrad @ Alterac Mountains 84.5,80.3
- obj: Find The Talisman of Kazdor inside of Zul'Farrak. Then, bring it to Fahrad at Ravenholdt Manor. You must complete the job alone.
  - loot:Talisman of Kazdor: object Spellbound War Chest @ ?
- chain: preQuestSingle=[80526]

## 80453 Best Laid Plans  [ql 50 req 45] xp=470 CLASS:8
- start: Fahrad(npc 6707) @ Alterac Mountains 84.5,80.3
- end: Zan Shivsproket @ Alterac Mountains 86.0,80.0
- obj: Bring the Talisman of Kazdor to Zan Shivsprocket in the basement of Ravenholdt Manor.

## 80454 One Last Drop  [ql 50 req 45] xp=4700 CLASS:8
- start: Zan Shivsproket(npc 6777) @ Alterac Mountains 86.0,80.0
- end: Dead Drop @ Silverpine Forest 47.1,71.0
- obj: Take the Modified Talisman to Caius' dead drop near Pyrewood Village.

## 80526 Fool Me Twice  [ql 50 req 45] xp=470 CLASS:8
- start: Fahrad(npc 6707) @ Alterac Mountains 84.5,80.3
- end: Fahrad @ Alterac Mountains 84.5,80.3
- obj: Speak to Fahrad when you're ready to hear his plan.
- chain: nextQuestInChain=80411

## 8411 Mastering the Elements  [ql 50 req 50] xp=3800 CLASS:64 ELITE
- start: Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9
- end: Bath'rah the Windwatcher @ Alterac Mountains 80.5,66.9
- obj: Bring the elements earth, air, fire and water to Bath'rah the Windwatcher.
  - drop:Elemental Air: Dust Devil L18-19 normal @ Westfall 46.5,49.1
  - drop:Elemental Air: Thundering Exile L38-39 normal @ Arathi Highlands 51.9,50.6
  - drop:Elemental Air: Cyclonian L40-40 elite @ Alterac Mountains 80.3,62.1
  - drop:Elemental Air: Gusting Vortex L43-45 normal @ Tanaris 44.6,51.5
  - drop:Elemental Air: Swirling Vortex L33-34 normal @ Thousand Needles 74.9,66.8
  - drop:Elemental Air: Living Storm L48-48 normal @ Tanaris 40.1,73.4
  - drop:Elemental Air: Whirlwind Ripper L32-34 normal @ Desolace 52.8,40.7
  - drop:Elemental Air: Whirlwind Stormwalker L35-37 normal @ Desolace 50.7,47.7
- chain: nextQuestInChain=8412 exclusiveTo=[8410]

## 8234 Sealed Azure Bag  [ql 52 req 50] xp=5100 CLASS:8
- start: Lord Jorach Ravenholdt(npc 6768) @ Alterac Mountains 86.0,78.9
- end: Archmage Xylem @ Azshara 29.2,40.2
- obj: Retrieve the Sealed Azure Bag from the Timbermaw Shaman in Azshara. Then take the bag to Archmage Xylem, also found in Azshara.
  - drop:Sealed Azure Bag: Timbermaw Shaman L50-51 normal @ Azshara 44.1,24.2
  - drop:Sealed Azure Bag: Blackmaw Shaman L50-51 normal @ Azshara 45.1,25.4
- chain: nextQuestInChain=8235 breadcrumbs=[8233]

## 8412 Spirit Totem  [ql 52 req 50] xp=5100 CLASS:64 ELITE
- start: Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9
- end: Bath'rah the Windwatcher @ Alterac Mountains 80.5,66.9
- obj: Bring the pieces for the spirit totem to Bath'rah the Windwatcher.
  - drop:Bloodshot Spider Eye: Carrion Vulture L50-52 normal @ Western Plaguelands 31.1,58.5
  - drop:Bloodshot Spider Eye: Carrion Lurker L52-53 normal @ Western Plaguelands 47.4,45.1
  - drop:Bloodshot Spider Eye: Venom Mist Lurker L50-51 normal @ Western Plaguelands 33.8,61.4
  - drop:Bloodshot Spider Eye: Plague Lurker L54-55 normal @ Western Plaguelands 59.9,52.8
  - drop:Bloodshot Spider Eye: Rotting Condor L53-55 normal @ ?
  - drop:Bloodshot Spider Eye: Plaguewing Vulture L56-58 normal @ ?
  - drop:Bloodshot Spider Eye: Tarantula LNone-None elite @ ?
  - drop:Thick Black Claw: Carrion Vulture L50-52 normal @ Western Plaguelands 31.1,58.5
- chain: preQuestSingle=[8410, 8411] nextQuestInChain=8413

## 8413 Da Voodoo  [ql 52 req 50] xp=6350 CLASS:64 ELITE
- start: Bath'rah the Windwatcher(npc 6176) @ Alterac Mountains 80.5,66.9
- end: Bath'rah the Windwatcher @ Alterac Mountains 80.5,66.9
- obj: Bring the voodoo feathers to Bath'rah the Windwatcher.
  - drop:Amber Voodoo Feather: Gasher L51-51 elite @ ?
  - drop:Amber Voodoo Feather: Zul'Lor L52-52 elite @ ?
  - drop:Amber Voodoo Feather: ? LNone-None  @ ?
  - drop:Amber Voodoo Feather: ? LNone-None  @ ?
  - drop:Amber Voodoo Feather: Gasher LNone-None elite @ ?
  - drop:Blue Voodoo Feather: Hukku L52-52 elite @ ?
  - drop:Blue Voodoo Feather: Mijan L52-52 elite @ ?
  - drop:Blue Voodoo Feather: ? LNone-None  @ ?
- chain: preQuestSingle=[8412]

## 9029 A Bubbling Cauldron  [ql 60 req 1] xp=None 
- start: Fragrant Cauldron(object 181073) @ Alterac Mountains 89.4,75.1
- end: Fragrant Cauldron @ Alterac Mountains 89.4,75.1
- chain: preQuestSingle=[8984, 9028]

## 6701 Syndicate Emblems  [ql 60 req 24] xp=None CLASS:8 REPEAT ELITE
- start: Ravenholdt Guard(npc 6766) @ Alterac Mountains 83.7,77.9
- end: Ravenholdt Guard @ Alterac Mountains 83.7,77.9
  - drop:Syndicate Emblem: Syndicate Assassin L38-39 normal @ Alterac Mountains 39.6,17.2
  - drop:Syndicate Emblem: Syndicate Conjuror L35-36 elite @ Arathi Highlands 27.2,63.7
  - drop:Syndicate Emblem: Syndicate Footpad L32-33 normal @ Alterac Mountains 54.5,72.3
  - drop:Syndicate Emblem: Syndicate Highwayman L30-31 normal @ Arathi Highlands 32.4,28.9
  - drop:Syndicate Emblem: Syndicate Mercenary L31-32 normal @ Arathi Highlands 32.3,28.3
  - drop:Syndicate Emblem: Syndicate Pathstalker L32-33 normal @ Arathi Highlands 32.0,28.5
  - drop:Syndicate Emblem: Syndicate Prowler L36-37 elite @ Arathi Highlands 27.7,63.8
  - drop:Syndicate Emblem: Syndicate Spy L35-36 normal @ Alterac Mountains 60.9,44.1
- chain: preQuestSingle=[6681]

## 8249 Junkboxes Needed  [ql 60 req 50] xp=None DUNGEON REPEAT
- start: Fahrad(npc 6707) @ Alterac Mountains 84.5,80.3
- end: Fahrad @ Alterac Mountains 84.5,80.3
  - drop:Heavy Junkbox: Theramore Guard L53-57 normal @ Dustwallow Marsh 67.3,50.5
  - drop:Heavy Junkbox: Irondeep Trogg L52-53 normal @ Alterac Valley 51.2,6.8
  - drop:Heavy Junkbox: Irondeep Skullthumper L54-55 normal @ Alterac Valley 51.4,7.4
  - drop:Heavy Junkbox: Taskmaster Snivvle L58-58 normal @ Alterac Valley 44.2,68.4

## 98529 Junkboxes Needed  [ql 60 req 50] xp=None 
- start: Fahrad(npc 6707) @ Alterac Mountains 84.5,80.3
- end: Fahrad @ Alterac Mountains 84.5,80.3

## 7082 The Graveyards of Alterac  [ql 60 req 51] xp=6600 DUNGEON
- start: Corporal Teeka Bloodsnarl(npc 13776) @ Alterac Mountains 65.5,55.1
- end: Corporal Teeka Bloodsnarl @ Alterac Mountains 65.5,55.1
- obj: Assault a graveyard, then return to Corporal Teeka Bloodsnarl in the Alterac Mountains.
  - kill: PvP Graveyard Credit Marker L1-1 normal @ Alterac Valley 48.9,48.1

## 7101 Towers and Bunkers  [ql 60 req 51] xp=6600 DUNGEON
- start: Corporal Teeka Bloodsnarl(npc 13776) @ Alterac Mountains 65.5,55.1
- end: Corporal Teeka Bloodsnarl @ Alterac Mountains 65.5,55.1
- obj: Capture an enemy tower, then return to Corporal Teeka Bloodsnarl in the Alterac Mountains.
  - kill: PvP Tower Credit Marker L1-1 normal @ ?

## 7124 Capture a Mine  [ql 60 req 51] xp=6600 DUNGEON
- start: Corporal Teeka Bloodsnarl(npc 13776) @ Alterac Mountains 65.5,55.1
- end: Corporal Teeka Bloodsnarl @ Alterac Mountains 65.5,55.1
- obj: Capture a mine, then return to Corporal Teeka Bloodsnarl in the Alterac Mountains.
  - kill: PvP Mine Credit Marker L1-1 normal @ Alterac Valley 48.4,37.8
- chain: breadcrumbs=[7123]

## 7142 The Battle for Alterac  [ql 60 req 51] xp=9950 DUNGEON
- start: Voggah Deathgrip(npc 13817) @ Alterac Mountains 63.8,60.5
- end: Voggah Deathgrip @ Alterac Mountains 63.8,60.5
- obj: Enter Alterac Valley and defeat the dwarven general, Vanndar Stormpike. Then, return to Voggah Deathgrip in the Alterac Mountains.
- chain: nextQuestInChain=8272

## 7161 Proving Grounds  [ql 60 req 51] xp=6600 DUNGEON
- start: Warmaster Laggrond(npc 13840) @ Alterac Mountains 62.3,58.9
- end: Warmaster Laggrond @ Alterac Mountains 62.3,58.9
- obj: Travel to the Wildpaw cavern located southeast of the main base in Alterac Valley and find the Frostwolf Banner. Return the Frostwolf Banner to Warmaster Laggrond.
  - loot:Frostwolf Banner: object Frostwolf Banner @ Alterac Valley 50.6,93.4
- chain: nextQuestInChain=7163 breadcrumbs=[7241]

## 7163 Rise and Be Recognized  [ql 60 req 51] xp=6600 DUNGEON
- start: Warmaster Laggrond(npc 13840) @ Alterac Mountains 62.3,58.9
- end: Warmaster Laggrond @ Alterac Mountains 62.3,58.9
- chain: preQuestSingle=[7161] nextQuestInChain=7164

## 7164 Honored Amongst the Clan  [ql 60 req 51] xp=6600 DUNGEON
- start: Warmaster Laggrond(npc 13840) @ Alterac Mountains 62.3,58.9
- end: Warmaster Laggrond @ Alterac Mountains 62.3,58.9
- chain: preQuestSingle=[7163] nextQuestInChain=7165

## 7165 Earned Reverence  [ql 60 req 51] xp=8300 DUNGEON
- start: Warmaster Laggrond(npc 13840) @ Alterac Mountains 62.3,58.9
- end: Warmaster Laggrond @ Alterac Mountains 62.3,58.9
- chain: preQuestSingle=[7164] nextQuestInChain=7166

## 7166 Legendary Heroes  [ql 60 req 51] xp=9950 DUNGEON
- start: Warmaster Laggrond(npc 13840) @ Alterac Mountains 62.3,58.9
- end: Warmaster Laggrond @ Alterac Mountains 62.3,58.9
- chain: preQuestSingle=[7165] nextQuestInChain=7167

## 7167 The Eye of Command  [ql 60 req 51] xp=9950 DUNGEON
- start: Warmaster Laggrond(npc 13840) @ Alterac Mountains 62.3,58.9
- end: Warmaster Laggrond @ Alterac Mountains 62.3,58.9
- chain: preQuestSingle=[7166]

## 8272 Hero of the Frostwolf  [ql 60 req 51] xp=660 DUNGEON
- start: Voggah Deathgrip(npc 13817) @ Alterac Mountains 63.8,60.5
- end: Voggah Deathgrip @ Alterac Mountains 63.8,60.5
- chain: preQuestSingle=[7142]
