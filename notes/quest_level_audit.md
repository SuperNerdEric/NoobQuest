# Quest level audit (December 2026)

Every non-dungeon quest's routed level (`max(required level, the top level of its monsters and of the normal monsters
within 30 yd of its spots)`, as `R.Window` sees it with the default settings) was compared with the quest's own level
(Wowhead Forever's). 226 quests sat 3 or more levels above it; each was read by hand.

## Fixed (bugs)

- **Shops counted as quest spots** (`tools/build_questdb.py`): every vendor selling a needed item was a spot, so
  monsters around some far vendor set the level: Kodo Hide Bag 10 -> 38 (Grom'gol's Carnivorous Weeds), Valik 34 -> 52,
  Soothing Spices, Soothing Turtle Bisque. Vendors are no longer looked around.
- **The other side's capital**: The Binding (65603) for Alliance warlocks was placed at the Undercity circle among
  Undercity Guardians (20 -> 55). Objective spawns in the other side's capital are dropped when there are others.
- **The warlock's own Summoned Incubus** (185335) guarded Orgrimmar's Cleft of Shadow for other quests: Hidden
  Enemies, The Binding (1504), Need for a Cure (12/11/9 -> 20). It only exists for its own quest.
- **Menethil's Performers** (272612, level 52, no reaction on Wowhead Forever) were hostile: The Algaz Gauntlet 21 -> 52.
- **Talk-to objectives taken as fights** (`data/quest_objective_fixes.json`, `talk`): A Brief History Lesson (60),
  A Lost Brother and Orders from the Grand Crusader (Katherine the Pure, 50), Prompt Potion Runner (25), Meet the
  Elders, Praise x2 (61), Kits and Cats, A Rest Without Pain (60), The Return of the King? (57), A Cleansing Cry.
- **Linen Cloth from random chests** (`objects: []`): the item data lists Hidden Strongbox and unnamed boxes; their
  first cluster is Dalaran, among its new townsfolk (level 35). The Tome of Divinity x2, A Lesson in Divinity,
  Gathering Materials x2, Mending Old Wounds now buy at the Auction House.

## Left as they are (203)

Nearly all are real monsters of the zone a few levels above Blizzard's quest level, inside the 30 yd objective
radius (the player's setting); Blizzard's level is often below the local monsters. Raid quests (60 -> 63 bosses) and
quests whose own targets are higher (Libram quests, Elemental Leatherworking's Princess Tempestria) are as designed.
Wowhead Forever's reaction was read for every Forever-new NPC below; all are hostile unless noted.

Worth an in-game look:

- **Level 60 tameable beasts** added in Forever 1.60.1: Methuselah Crab (44 spawns, Swamp of Sorrows coast), Vale
  Screamer (179, Feralas; Vale Screecher itself has only 4 spawns left), Snickerfang Matriarch (72, Blasted Lands),
  Gargantuan Plaguebat (103, Eastern Plaguelands). Wowhead Forever says level 60, hostile to both sides; if they are
  really there, 18 quests in those zones (and Rescue OOX-22/FE's escort) are correctly at 60.
- **Goma Barkskin** (61, faction Barkskin Burrow) stands among the friendly elders of Meet the Elders, Herbs of the
  Hollow and Burrow Beetles; Wowhead shows it hostile.
- **Kurothel** (34, Ashenvale): Wowhead gives no reaction (Shared Fury, Satyr Hooves).
- **Investigate the Scourge** (9263-9265, Horde): their drops are pinned in Elwynn among Stormwind Guards; these
  invasion quests are not in any guide.
- **Random chests as item sources**: cloth, bars and gems in about 60 other quests (Donations of Silk/Wool/Mageweave,
  Silver Bar, Truesilver Bar...) list Battered/Solid Chests and Alterac Granite as sources; none of them raises a level,
  but their spots are not where the items come from.

By the monster that sets the level:

- Methuselah Crab (272377, L60-60): 1426 Threat From the Sea 43->60 H; 6607 Nat Pagle, Angler Extreme 45->60 A; 1428 Continued Threat 45->60 H
- Vale Screamer (272401, L60-60): 3520 Screecher Spirits 44->60 A; 7721 Fuel for the Zapping 48->60 A; 81924 Wisdom of the Guardians 50->60 A; 7726 Refuel for the Zapping 55->60 A
- the objective's own monsters: 2767 Rescue OOX-22/FE! 45->60 A; 5146 Elemental Leatherworking 55->60 H; 5144 Elemental Leatherworking 55->60 A; 4483 Libram of Resilience 55->60 A; 4482 Libram of Tenacity 55->60 A; 4463 Libram of Rumination 55->60 A; 92110 My First Real Potion 10->14 A; 821 Chen's Empty Keg 15->19 H; 532 Battle of Hillsbrad 26->30 H; 1705 Burning Blood 28->32 A; 1176 Load Lightening 30->34 A; 1104 Salt Flat Venom 30->34 A; 93585 This Light of Mine 34->37 A; 9271 Atiesh, Greatstaff of the Guardian 60->63 A; 9270 Atiesh, Greatstaff of the Guardian 60->63 A; 9269 Atiesh, Greatstaff of the Guardian 60->63 A; 9257 Atiesh, Greatstaff of the Guardian 60->63 A; 9251 Atiesh, the Befouled Greatstaff 60->63 A; 9248 A Humble Offering 60->63 A; 91920 Wild Eyes 11->14 H; 91777 Rare Books 7->10 A; 9051 Toxic Test 52->55 A; 9023 The Perfect Poison 60->63 A; 8735 The Nightmare's Corruption 60->63 A; 8729 The Wrath of Neptulon 60->63 A; 8620 The Only Prescription 60->63 A; 843 Gann's Reclamation 23->26 H; 8364 Abyssal Scepters 60->63 A; 8352 Scepter of the Council 60->63 A; 8315 The Calling 60->63 A; 82 Noxious Lair Investigation 47->50 A; 7786 Thunderaan the Windseeker 60->63 A; 7635 A Proper String 60->63 A; 7634 Ancient Sinew Wrapped Lamina 60->63 A; 761 Swoop Hunting 6->9 H; 748 Poison Water 5->8 H; 608 The Bloodsail Buccaneers 45->48 A; 6002 Body and Heart 10->13 H; 6001 Body and Heart 10->13 A; 5713 One Shot.  One Kill. 15->18 A; 5508 Corruptor's Scourgestones 55->58 A; 5406 Corruptor's Scourgestones 55->58 A; 5404 Corruptor's Scourgestones 55->58 A; 4809 Chillwind Horns 54->57 A; 1719 The Affray 30->33 A; 1439 Search for Tyranis 33->36 A; 1206 Jarl Needs Eyes 35->38 A; 1016 Elemental Bracers 24->27 A
- Ashenvale Sentinel (8015, L40-40): 1195 The Sacred Flame 25->40 H; 1945 Laughing Sisters 26->40 H
- Stormwind Guard (1423, L23-23): 9265 Investigate the Scourge of the Undercity 8->23 H; 9264 Investigate the Scourge of Thunder Bluff 10->23 H; 9263 Investigate the Scourge of Orgrimmar 10->23 H
- Dark Strand Voidcaller (2337, L28-29): 966 The Tower of Althalaxx 18->29 A
- Ravaging Quake Elemental (278383, L38-38): 5062 Sacred Fire 27->38 H
- Snickerfang Matriarch (272386, L60-60): 2602 Infallible Mind 50->60 A; 2601 The Basilisk's Bite 50->60 A; 2584 Spirit of the Boar 50->60 A; 2583 A Boar's Vitality 50->60 A; 2582 Rage of Ages 50->60 A; 2581 Snickerfang Jowls 50->60 A; 87295 Deflective Surface 52->60 A; 8424 War on the Shadowsworn 52->60 A; 81917 Chains That Bind 54->60 A
- Drysnap Pincer (11563, L34-35): 5421 Fish in a Bucket 25->35 H
- Disturbed Ghoul (264551, L30-30): 226 Wolves at Our Heels 21->30 A; 156 Gather Rot Blossoms 24->30 A; 79362 Grant's Shield 25->30 A; 101 The Totem of Infliction 25->30 A; 57 The Night Watch 26->30 A; 133 Ghoulish Effigy 27->30 A
- Defias Bandit (116, L8-9): 91736 Applejack Still 1->9 A
- Dust Devil (832, L18-19): 22 Goretusk Liver Pie 12->19 A; 38 Westfall Stew 13->19 A
- Elder Daggermaw (272384, L48-49): 98233 Sword in the Slime 42->49 A
- Highland Spider (260803, L27-28): 98282 Alchemical Hazards 22->28 A; 466 Search for Incendicite 22->28 A
- Magram Guardian (255560, L39-41): 1370 Stealing Supplies 35->41 A
- Owatanka (3473, L24-24): 907 Enraged Thunder Lizards 18->24 H
- Murloc Hunter (458, L16-17): 12 The People's Militia 12->17 A
- Shadowhide Darkweaver (429, L25-26): 94 A Watchful Eye 21->26 A; 248 Looking Further 22->26 A
- Marsh Crocolisk (260796, L26-26): 455 The Algaz Gauntlet 21->26 A
- Revantusk Watcher (14730, L55-55): 580 Whiskey Slim's Lost Grog 50->55 A
- Elder Thunder Lizard (4727, L37-38): 1458 Reagents for Reclaimers Inc. 33->38 A; 1434 Befouled by Satyr 33->38 H
- Surf Glider (5431, L48-50): 2882 Cuergo's Gold 45->50 A
- Murloc Tidecaller (545, L19-20): 3741 Hilary's Necklace 15->20 A
- Living Blaze (6521, L54-55): 3791 The Mystery of Morrowgrain 50->55 A; 3786 Morrowgrain Research 50->55 H; 3785 Morrowgrain Research 50->55 A; 3764 Un'Goro Soil 50->55 A; 3761 Un'Goro Soil 50->55 H
- Sea Spray (5462, L47-48): 4125 The Missing Courier 43->48 A
- Sea Elemental (5461, L48-49): 4127 Boat Wreckage 44->49 A
- Thaurissan Firewalker (7037, L53-55): 4296 Tablet of the Seven 50->55 A
- Terrordale Spirit (14564, L59-60): 5211 Defenders of Darrowshire 55->60 A
- Shadow Panther (768, L39-40): 93429 Blood of My Blood 35->40 A
- Brineshell Snapper (272315, L42-43): 95988 Goes Down Smooth 38->43 A
- Elder Murk Thresher (4390, L43-45): 1261 Marg Speaks 40->45 H
- Severed Druid (3799, L28-29): 6503 Ashenvale Outrunners 24->29 H
- Murloc Forager (46, L9-10): 86 Pie for Billy 6->10 A; 317 Stocking Jetsteam 6->10 A
- Brain Eater (570, L28-29): 90 Seasoned Wolf Kabobs 25->29 A
- Lost Stalker (272260, L24-24): 93 Dusky Crab Cakes 20->24 A
- Stormscale Beastmistress (271903, L19-20): 30 Trial of the Sea Lion 16->20 H; 272 Trial of the Sea Lion 16->20 A
- Fen Dweller (1039, L20-26): 484 Young Crocolisk Skins 22->26 A; 279 Claws from the Deep 22->26 A
- Baron Vardus (2306, L40-40): 96781 What's the Big Idea? 36->40 A; 512 Noble Deaths 36->40 A; 503 Gol'dir 36->40 H
- Greymist Seer (2203, L13-14): 983 Buzzbox 827 10->14 A
- Swirling Vortex (9377, L33-34): 1105 Hardened Shells 30->34 A
- Saltstone Gazer (4150, L34-35): 1110 Rocket Car Parts 31->35 A
- Khan Dez'hepah (5600, L35-35): 1387 Centaur Bounty 31->35 A; 1366 Centaur Bounty 31->35 H; 1386 Assault on the Kolkar 32->35 A; 1384 Raid on the Kolkar 32->35 A
- Jarquia (9916, L46-46): 1398 Driftwood 42->46 A
- Darkshore Thresher (2185, L12-14): 1686 The Shade of Elura 10->14 A
- Blackwood Totemic (2169, L17-18): 2118 Plagued Lands 14->18 A
- Blackrock Slayer (7027, L56-57): 3824 Gor'tesh the Brute Lord 53->57 A
- Gargantuan Plaguebat (272342, L60-60): 5543 Blood Tinged Skies 56->60 A; 5542 Demon Dogs 56->60 A
- Diathorus the Seeker (6072, L34-34): 78092 It Must Be Destroyed 30->34 A
- Befouled Webwood (272096, L10-11): 87288 Soft Saber Pelts 7->11 A
- Lord Sarthiss (239939, L52-52): 88807 Slay the Spitelash 48->52 A
- Goma Barkskin (250384, L61-61): 93834 Burrow Beetles 57->61 A; 93828 Herbs of the Hollow 57->61 A; 91697 Meet the Elders 57->61 A
- Cinderscale Warrior (262477, L41-42): 94678 Gnoll Infestation 38->42 A; 94535 Bristle Hills Bandits 38->42 H; 94532 Gnoll Infestation 38->42 H
- Moonstalker Runt (2070, L16-17): 98025 WANTED: Jai'vhanel 13->17 A; 6124 Curing the Sick 14->17 A
- Giant Wetlands Crocolisk (2089, L25-26): 98197 Spoils of War 22->26 A
- Kurothel (272112, L34-34): 98418 Shared Fury 30->34 A; 1842 Satyr Hooves 30->34 H
- Elder Gray Bear (2356, L25-26): 549 WANTED: Syndicate Personnel 22->26 H
- Witherbark Shadow Hunter (2557, L35-36): 677 Call to Arms 32->36 H; 92707 The Giant in the Den 33->36 H
- Withervine Rager (4385, L38-39): 1201 Theramore Spies 35->39 H
- Rift Spawn (6492, L16-17): 1899 The Deathstalkers 13->17 H
- Sunscale Scytheclaw (3256, L16-18): 6128 Gathering the Cure 14->18 H
- Eastsea Raider (257915, L44-45): 95424 Might Makes Right 41->45 H; 94734 A Boar's Delight 41->45 H
- Bolder'ok Brute (255850, L42-44): 95163 Drive Them Back 40->44 H; 95183 Step One: Rock 41->44 H; 95162 Paletusk Harvesting 41->44 H; 94670 Bloodmaster's Ring 41->44 H
- Dread Flyer (4693, L36-37): 97265 Hate the Hatefury 33->37 H
- Frayfeather Patriarch (5306, L46-47): 51 Sweet Amber 44->47 A
- Murloc Flesheater (422, L18-19): 125 The Lost Tools 16->19 A
- Frostmane Troll Whelp (706, L3-4): 179 Dwarven Outfitters 1->4 A
- Venture Co. Geologist (1096, L34-36): 186 Tiger Mastery 33->36 A
- Kurzen Elite (939, L36-37): 204 Bad Medicine 34->37 A
- Wood Lurker (1185, L17-18): 385 Crocolisk Hunting 15->18 A
- Syndicate Sentry (2243, L36-37): 564 Costly Menace 34->37 A
- Ironjaw Basilisk (1551, L43-44): 600 Venture Company Mining 41->44 A
- Rock Elemental (92, L39-40): 710 Study of the Elements: Rock 37->40 A
- Grizzled Thistle Bear (2165, L16-17): 1002 Buzzbox 323 14->17 A
- Brinescale Skirmisher (262397, L36-38): 1107 Encrusted Tail Fins 35->38 A
- Gelkis Mauler (4652, L35-36): 1369 Broken Tears 33->36 A
- Lost One Riftseeker (762, L37-38): 1389 Draenethyst Crystals 35->38 A
- Gordunni Warlord (5241, L46-47): 2982 The High Wilderness 44->47 A; 2980 The Ogres of Feralas 44->47 H
- Glutinous Ooze (6559, L52-54): 3882 Roll the Bones 51->54 A
- Jaedenar Legionnaire (9862, L55-55): 4512 A Little Slime Goes a Long Way 52->55 A
- Spectral Attendant (11873, L60-60): 964 Skeletal Fragments 57->60 H; 5537 Skeletal Fragments 57->60 A
- Carrion Horror (4695, L35-37): 5561 Kodo Roundup 34->37 A
- Stitched Horror (8543, L57-58): 5903 A Plague Upon Thee 55->58 A; 5901 A Plague Upon Thee 55->58 H
- Stormscale Siren (2180, L16-17): 6122 The Principal Source 14->17 A
- Monstrous Plaguebat (8602, L56-58): 6164 Augustus' Receipt Book 55->58 A
- Wildbreath Chimaerok (249490, L58-59): 92702 Branch Out 56->59 A; 92064 Tree Free 56->59 A
- Scrawny Ursera (250926, L3-4): 92461 Harmony in Balance 1->4 A
- Scourge Reanimator (260148, L59-60): 93925 Beads for Brerufa 57->60 A
- Headsplitter (269185, L15-17): 94466 Call of Fire 14->17 A
- Twilight Ritualist (262169, L39-41): 94881 Curious Trinkets 38->41 A
- Restless Spirit (271698, L23-23): 98404 The Great Windborne Cat Spirit 20->23 A; 98396 The Great Cat Spirit 20->23 A; 98342 The Great Cat Spirit 20->23 H
- Vile Fin Minor Oracle (1544, L8-9): 367 A New Plague 6->9 H
- Rotting Ancestor (1530, L10-11): 426 The Mills Overrun 8->11 H
- Bael'dun Officer (3378, L26-26): 862 Dig Rat Stew 23->26 H
- Hecklefang Hyena (4127, L15-16): 869 Raptor Thieves 13->16 H
- Elder Diemetradon (9164, L53-55): 4145 Larion and Muigin 52->55 H
- Elder Cloud Serpent (4119, L27-29): 4821 Alien Egg 26->29 H
- Cursed Darkhound (1548, L7-8): 5481 Gordo's Task 5->8 H
- Scorched Basilisk (4041, L27-28): 6381 New Life 25->28 H
- Wildthorn Lurker (3821, L28-29): 6441 Satyr Horns 26->29 H
- Deepmoss Matriarch (4264, L22-22): 6461 Blood Feeders 19->22 H
- Razorbeak Skylord (2659, L46-48): 6610 Clamlette Surprise 45->48 H
