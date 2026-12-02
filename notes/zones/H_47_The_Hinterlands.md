# H quests: The Hinterlands (47) — 56 quests

## 2932 Grim Message  [ql 42 req 35] xp=3450 
- start: Nimboya(npc 2497) @ Stranglethorn Vale 32.2,27.7
- end: Nimboya @ Stranglethorn Vale 32.2,27.7
- obj: Gather Witherbark Skulls and place on Nimboya's Pike. Place Nimboya's Laden Pike at one of the Witherbark Villages in the Hinterlands, then return to Nimboya in Stranglethorn.

## 2933 Venom Bottles  [ql 43 req 40] xp=3600 
- start: Venom Bottle(object 142702) @ The Hinterlands 23.5,58.8
- end: Apothecary Lydon @ Hillsbrad Foothills 61.4,19.1
- obj: Bring a Venom Bottle to an apothecary in Tarren Mill.
- chain: nextQuestInChain=2934

## 1444 Return to Fel'Zerul  [ql 44 req 38] xp=3750 
- start: Atal'ai Exile(npc 5598) @ The Hinterlands 33.8,75.2
- end: Fel'zerul @ Swamp Of Sorrows 47.9,54.8
- obj: Return to Fel'Zerul in Stonard.
- chain: preQuestSingle=[1429] nextQuestInChain=1445

## 81954 Venomous Journeys  [ql 45 req 1] xp=None 
- start: Owen Thadd(npc 211022) @ Undercity 73.4,33.0; Garion Wendell(npc 211033) @ Stormwind City 48.9,86.5; Book(object 441252) @ The Hinterlands 36.0,72.8
- end: Owen Thadd @ Undercity 73.4,33.0; Garion Wendell @ Stormwind City 48.9,86.5
  - loot:Venomous Journeys: object Book @ The Hinterlands 36.0,72.8

## 2934 Undamaged Venom Sac  [ql 45 req 40] xp=3900 
- start: Apothecary Lydon(npc 2216) @ Hillsbrad Foothills 61.4,19.1
- end: Apothecary Lydon @ Hillsbrad Foothills 61.4,19.1
- obj: Bring an Undamaged Venom Sac to Apothecary Lydon in Tarren Mill.
  - drop:Undamaged Venom Sac: Witherbark Broodguard L44-45 normal @ The Hinterlands 33.6,70.1
- chain: preQuestSingle=[2933] nextQuestInChain=2935

## 2935 Consult Master Gadrin  [ql 45 req 40] xp=2900 
- start: Apothecary Lydon(npc 2216) @ Hillsbrad Foothills 61.4,19.1
- end: Master Gadrin @ Durotar 56.0,74.7
- obj: Speak with Master Gadrin in Sen'jin Village.
- chain: preQuestSingle=[2934] nextQuestInChain=2936

## 2742 Rin'ji is Trapped!  [ql 47 req 42] xp=4200 
- start: Rin'ji(npc 7780) @ The Hinterlands 30.7,46.9
- end: Rin'ji's Secret @ The Hinterlands 86.3,59.0
- obj: Escort Rin'ji out of the Quel'Danil Lodge, then find his hidden secret at the Overlook Cliffs to the east.
- chain: nextQuestInChain=2782

## 2782 Rin'ji's Secret  [ql 47 req 42] xp=2100 
- start: Rin'ji's Secret(object 142127) @ The Hinterlands 86.3,59.0
- end: Oran Snakewrithe @ Undercity 73.1,32.9
- obj: Oran Snakewrithe, a well known scholar on matters concerning the Witherbark trolls, may be able to decipher the tablet. She is known to reside within the Magic Quarter of the Undercity.
- chain: preQuestSingle=[2742] nextQuestInChain=8273

## 8273 Oran's Gratitude  [ql 47 req 42] xp=4200 
- start: Oran Snakewrithe(npc 7825) @ Undercity 73.1,32.9
- end: Oran Snakewrithe @ Undercity 73.1,32.9
- chain: preQuestSingle=[2782]

## 77 A Sticky Situation  [ql 48 req 42] xp=4400 
- start: Gilveradin Sunchaser(npc 7801) @ The Hinterlands 26.7,48.6
- end: Gilveradin Sunchaser @ The Hinterlands 26.7,48.6
- obj: Recover 10 bottles of Hinterlands Honey Ripple from the crates located around the abandoned Horde base in Skulk Rock.
  - loot:Hinterlands Honey Ripple: object Horde Supply Crate @ The Hinterlands 53.5,40.8
- chain: preQuestSingle=[650] nextQuestInChain=81

## 81 Ripple Delivery  [ql 48 req 42] xp=4400 
- start: Gilveradin Sunchaser(npc 7801) @ The Hinterlands 26.7,48.6
- end: Dran Droffers @ Orgrimmar 59.5,36.6
- obj: Deliver the barrel to Dran Droffers in Orgrimmar.
- chain: preQuestSingle=[77]

## 485 Find OOX-09/HL!  [ql 48 req 43] xp=4400 
- start: Flesh Eater(npc 3) @ Duskwood 23.8,37.1
- end: Homing Robot OOX-09/HL @ The Hinterlands 49.4,37.7
- obj: Take the distress beacon to Oglethorpe's homing robot at the head of the river in the Hinterlands, near Skulk Rock.
- chain: nextQuestInChain=836

## 836 Rescue OOX-09/HL!  [ql 48 req 43] xp=5450 
- start: Homing Robot OOX-09/HL(npc 7806) @ The Hinterlands 49.4,37.7
- end: Oglethorpe Obnoticus @ Stranglethorn Vale 28.4,76.3
- obj: Escort OOX-09/HL to the shoreline beyond Overlook Cliff, then report to Oglethorpe Obnoticus in Booty Bay.
- chain: preQuestSingle=[485]

## 7816 Gammerita, Mon!  [ql 48 req 44] xp=4400 ELITE
- start: Katoom the Angler(npc 14740) @ The Hinterlands 80.3,81.5
- end: Katoom the Angler @ The Hinterlands 80.3,81.5
- obj: Katoom the Angler at Revantusk Village in the Hinterlands wants you to kill Gammerita and retrieve Katoom's Best Lure from her corpse.
- obj: 
  - drop:Katoom's Best Lure: Gammerita L48-48 elite @ The Hinterlands 80.4,58.2

## 7828 Stalking the Stalkers  [ql 48 req 44] xp=4400 
- start: Huntsman Markhor(npc 14741) @ The Hinterlands 79.2,79.5
- end: Huntsman Markhor @ The Hinterlands 79.2,79.5
- obj: Huntsman Markhor at Revantusk Village in the Hinterlands wants you to kill 10 Silvermane Stalkers and 10 Silvermane Howlers. Return to him once the task is complete.
- obj: 
  - kill: Silvermane Stalker L47-48 normal @ The Hinterlands 65.4,52.9
  - kill: Silvermane Howler L45-46 normal @ The Hinterlands 44.3,56.1

## 7829 Hunt the Savages  [ql 48 req 44] xp=4400 
- start: Huntsman Markhor(npc 14741) @ The Hinterlands 79.2,79.5
- end: Huntsman Markhor @ The Hinterlands 79.2,79.5
- obj: Huntsman Markhor at Revantusk Village in the Hinterlands wants you to kill 20 Savage Owlbeasts. Return to him once the task is complete.
- obj: 
  - kill: Savage Owlbeast L46-47 normal @ The Hinterlands 58.0,50.4

## 7830 Avenging the Fallen  [ql 48 req 44] xp=4400 
- start: Huntsman Markhor(npc 14741) @ The Hinterlands 79.2,79.5
- end: Huntsman Markhor @ The Hinterlands 79.2,79.5
- obj: Huntsman Markhor at Revantusk Village in the Hinterlands wants you to kill a Razorbeak Skylord and retrieve its Skylord Plume. Return to him once the task is complete.
- obj: 
  - drop:Skylord Plume: Razorbeak Skylord L46-48 normal @ The Hinterlands 58.7,49.7

## 7839 Vilebranch Hooligans  [ql 48 req 44] xp=4400 
- start: Smith Slagtree(npc 14737) @ The Hinterlands 77.2,80.1
- end: Smith Slagtree @ The Hinterlands 77.2,80.1
- obj: Smith Slagtree at Revantusk Village in the Hinterlands wants you to find Slagtree's Lost Tools. Return to him once this task is complete.
- obj: 
  - loot:Slagtree's Lost Tools: object Slagtree's Lost Tools @ The Hinterlands 63.0,45.1

## 7841 Message to the Wildhammer  [ql 48 req 44] xp=4400 
- start: Otho Moji'ko(npc 14738) @ The Hinterlands 79.4,79.1
- end: Otho Moji'ko @ The Hinterlands 79.4,79.1
- obj: Otho Moji'ko at Revantusk Village in the Hinterlands wants you to slaughter 15 Highvale Outrunners, 15 Highvale Scouts, 15 Highvale Marksman and 15 Highvale Rangers. Return to him when this task is co
- obj: 
  - kill: Highvale Scout L44-45 normal @ The Hinterlands 32.1,48.2
  - kill: Highvale Outrunner L43-44 normal @ The Hinterlands 32.3,48.7
  - kill: Highvale Ranger L46-47 normal @ The Hinterlands 30.2,46.4
  - kill: Highvale Marksman L45-46 normal @ The Hinterlands 30.7,46.6
- chain: nextQuestInChain=7842

## 7842 Another Message to the Wildhammer  [ql 48 req 44] xp=5450 
- start: Otho Moji'ko(npc 14738) @ The Hinterlands 79.4,79.1
- end: Otho Moji'ko @ The Hinterlands 79.4,79.1
- obj: Otho Moji'ko at Revantusk Village in the Hinterlands wants you to bring him 10 Long Elegant Feathers from the gryphons that inhabit the Hinterlands. Return to him once this task is complete.
- obj: 
  - drop:Long Elegant Feather: Wild Gryphon L40-40 normal @ Hillsbrad Foothills 83.0,38.3
  - drop:Long Elegant Feather: Granistad L40-40 normal @ Hillsbrad Foothills 84.2,32.8
  - drop:Long Elegant Feather: Kurdros L40-40 normal @ Hillsbrad Foothills 83.9,32.2
  - drop:Long Elegant Feather: Witherbark Hideskinner L42-43 normal @ The Hinterlands 30.8,58.4
  - drop:Long Elegant Feather: Trained Razorbeak L40-42 normal @ The Hinterlands 17.8,51.9
  - drop:Long Elegant Feather: Razorbeak Gryphon L43-45 normal @ The Hinterlands 45.1,51.8
  - drop:Long Elegant Feather: Razorbeak Skylord L46-48 normal @ The Hinterlands 58.7,49.7
  - drop:Long Elegant Feather: Frayfeather Hippogryph L43-44 normal @ Feralas 56.0,62.5
- chain: preQuestSingle=[7841] nextQuestInChain=7843

## 7844 Cannibalistic Cousins  [ql 48 req 44] xp=4400 
- start: Mystic Yayo'jin(npc 14739) @ The Hinterlands 78.8,78.2
- end: Mystic Yayo'jin @ The Hinterlands 78.8,78.2
- obj: Mystic Yayo'jin at Revantusk Village in the Hinterlands wants you to kill 30 Vilebranch Scalpers and 15 Vilebranch Soothsayers. Return to her when this task is complete.
- obj: 
  - kill: Vilebranch Scalper L46-47 normal @ The Hinterlands 58.9,52.1
  - kill: Vilebranch Soothsayer L46-47 normal @ The Hinterlands 53.0,59.5

## 7840 Lard Lost His Lunch  [ql 49 req 44] xp=4550 
- start: Lard(npc 14731) @ The Hinterlands 78.1,81.4
- end: Lard @ The Hinterlands 78.1,81.4
- obj: Lard at Revantusk Village in the Hinterlands wants you to find Lard's Lunch. Return to him when this task is complete.
- obj: 
  - drop:Lard's Lunch: Vilebranch Kidnapper L49-49 normal @ The Hinterlands 84.6,41.2
  - loot:Lard's Lunch: object Lard's Picnic Basket @ The Hinterlands 84.5,41.2

## 98203 Witch Doctor Ti'ik  [ql 49 req 45] xp=5700 
- start: Qujo(npc 270780) @ The Hinterlands 78.0,77.8
- end: Qujo @ The Hinterlands 78.0,77.8
- obj: Kill the Witherbark witch doctor known as Ti'ik in a cave west of Hiri'watha and return with his head.
  - drop:Ti'ik's Head: Witch Doctor Ti'ik L49-49 normal @ The Hinterlands 25.7,65.7

## 4787 The Ancient Egg  [ql 50 req 40] xp=5900 
- start: Yeh'kinya(npc 8579) @ Tanaris 67.0,22.4
- end: Yeh'kinya @ Tanaris 67.0,22.4
- obj: Bring the Ancient Egg to Yeh'kinya in Tanaris.
  - loot:Ancient Egg: object Ancient Egg @ The Hinterlands 57.6,86.8
- chain: preQuestSingle=[3527] nextQuestInChain=3528

## 7815 Snapjaws, Mon!  [ql 50 req 44] xp=4700 
- start: Katoom the Angler(npc 14740) @ The Hinterlands 80.3,81.5
- end: Katoom the Angler @ The Hinterlands 80.3,81.5
- obj: Katoom the Angler at Revantusk Village in the Hinterlands wants you to kill 15 Saltwater Snapjaw turtles. Return to him when you have completed this task.
  - kill: Saltwater Snapjaw L49-50 normal @ The Hinterlands 80.8,59.0

## 7843 The Final Message to the Wildhammer  [ql 50 req 44] xp=5900 
- start: Otho Moji'ko(npc 14738) @ The Hinterlands 79.4,79.1
- end: Otho Moji'ko @ The Hinterlands 79.4,79.1
- obj: Otho Moji'ko at Revantusk Village in the Hinterlands wants you to travel to Aerie Peak in the western region of the Hinterlands and place the Final Message to the Wildhammer by the well in the center 
- obj: 
- chain: preQuestSingle=[7842]

## 7849 Separation Anxiety  [ql 50 req 46] xp=5900 
- start: Huntsman Markhor(npc 14741) @ The Hinterlands 79.2,79.5
- end: Huntsman Markhor @ The Hinterlands 79.2,79.5
- obj: Huntsman Markhor at Revantusk Village in the Hinterlands wants you to recover his twin brother's remains. Find and return Huntsman Malkhor's Skull and Huntsman Malkhor's Bones to Huntsman Markhor.
- obj: 
  - loot:Huntsman Malkhor's Skull: object Pile of Skulls @ The Hinterlands 58.6,64.8
  - loot:Huntsman Malkhor's Bones: object Pile of Bones @ The Hinterlands 62.1,75.3

## 7850 Dark Vessels  [ql 50 req 46] xp=5900 
- start: Primal Torntusk(npc 14736) @ The Hinterlands 78.2,81.2
- end: Primal Torntusk @ The Hinterlands 78.2,81.2
- obj: Primal Torntusk at Revantusk Village in the Hinterlands wants you to recover 10 Vessels of Tainted Blood from Jintha'alor. Return to Primal Torntusk when this task is complete.
  - loot:Vessel of Tainted Blood: object Vessel of Tainted Blood @ The Hinterlands 63.7,73.2

## 7845 Kidnapped Elder Torntusk!  [ql 51 req 46] xp=4900 
- start: Primal Torntusk(npc 14736) @ The Hinterlands 78.2,81.2
- end: Elder Torntusk @ The Hinterlands 59.7,77.8
- obj: Primal Torntusk at Revantusk Village in the Hinterlands wants you to rescue her mate, Elder Torntusk, from Jintha'alor.
- obj: 
- chain: nextQuestInChain=7846

## 7846 Recover the Key!  [ql 51 req 46] xp=6100 ELITE
- start: Elder Torntusk(npc 14757) @ The Hinterlands 59.7,77.8
- end: Elder Torntusk @ The Hinterlands 59.7,77.8
- obj: Elder Torntusk at Jintha'alor wants you to kill Hitah'ya the Keeper to get the Shackle Key to his bindings. Return to Elder Torntusk when you have recovered the key.
  - drop:Shackle Key: Hitah'ya the Keeper L51-51 elite @ The Hinterlands 57.3,86.6
- chain: preQuestSingle=[7845] nextQuestInChain=7847

## 7847 Return to Primal Torntusk  [ql 51 req 46] xp=4900 
- start: Elder Torntusk(npc 14757) @ The Hinterlands 59.7,77.8
- end: Primal Torntusk @ The Hinterlands 78.2,81.2
- obj: Elder Torntusk at Jintha'alor wants you to return to Primal Torntusk at Revantusk Village with news of his rescue.
- chain: preQuestSingle=[7846]

## 7861 Wanted: Vile Priestess Hexx and Her Minions  [ql 51 req 46] xp=6100 ELITE
- start: Call to Arms!(object 179913) @ The Hinterlands 79.1,79.0
- end: Primal Torntusk @ The Hinterlands 78.2,81.2
- obj: You have been ordered to slay Vile Priestess Hexx and 20 Vilebranch Aman'zasi Guards. See Primal Torntusk at Revantusk Village in the Hinterlands once this task is complete.
- obj: 
  - kill: Vile Priestess Hexx L51-51 elite @ The Hinterlands 59.5,78.3
  - kill: Vilebranch Aman'zasi Guard L50-51 elite @ The Hinterlands 58.0,81.2

## 7862 Job Opening: Guard Captain of Revantusk Village  [ql 51 req 46] xp=6100 ELITE
- start: Call to Arms!(object 179913) @ The Hinterlands 79.1,79.0
- end: Primal Torntusk @ The Hinterlands 78.2,81.2
- obj: You have been tasked with the decimation of 20 Vilebranch Berserkers, 20 Vilebranch Shadow Hunters, 20 Vilebranch Blood Drinkers, and 20 Vilebranch Soul Eaters.
- obj: 
  - kill: Vilebranch Berserker L47-48 elite @ The Hinterlands 65.3,70.7
  - kill: Vilebranch Shadow Hunter L48-49 elite @ The Hinterlands 63.6,71.9
  - kill: Vilebranch Blood Drinker L49-50 elite @ The Hinterlands 63.1,76.2
  - kill: Vilebranch Soul Eater L49-50 elite @ The Hinterlands 62.1,74.1

## 81786 Hinterlands Mission I: Defeat Moonkin  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.
  - kill: Fallen Moonkin L51-51 normal @ The Hinterlands 57.3,42.5

## 81787 Hinterlands Mission II: Defeat Giant Turtles  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.
  - kill: Dreamwater Vicejaw L51-51 normal @ The Hinterlands 66.2,44.1

## 81788 Hinterlands Mission III: Defeat Dragonkin  [ql 52 req 47] xp=None ELITE
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.
  - kill: Wrath Whelp L51-51 normal @ The Hinterlands 47.2,39.8
  - kill: Wyrmkin Starhunter L51-51 elite @ The Hinterlands 48.1,40.7

## 81789 Hinterlands Mission IV: Dragon Intelligence  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.

## 81817 Hinterlands Mission V: Turtle Intelligence  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.

## 81820 Hinterlands Mission VI: Moonkin Intelligence  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.

## 81826 Hinterlands Mission VII: Recover Star-Touched Dragonegg  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.
  - loot:Star-Touched Dragonegg: object Star-Touched Dragon Egg @ The Hinterlands 45.5,38.8

## 81830 Hinterlands Mission VIII: Recover Elunar Relic  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.
  - loot:Elunar Relic: object Humming Box @ The Hinterlands 56.9,43.0

## 81832 Hinterlands Mission IX: Recover Dreampearl  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.
  - loot:Dreampearl: object Dreampearl @ The Hinterlands 72.5,54.2

## 81833 Hinterlands Mission X: Star Lotus  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.

## 81834 Hinterlands Mission XI: Starsilver Ore  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.

## 81835 Hinterlands Mission XII: Starshells  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.
  - drop:Starshell: Dreamwater Vicejaw L51-51 normal @ The Hinterlands 66.2,44.1

## 81837 Hinterlands Mission XIII: Defeat Florius  [ql 52 req 47] xp=None ELITE
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.
  - kill: Florius L9999-9999 elite @ The Hinterlands 46.2,39.0

## 81838 Hinterlands Mission XIV: Defeat Doomkin  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.
  - kill: Doomkin L9999-9999 rare @ The Hinterlands 56.9,42.7

## 81839 Hinterlands Mission XV: Defeat Ghamoo-Raja  [ql 52 req 47] xp=None ELITE
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.
  - kill: Ghamoo-Raja L9999-9999 elite @ The Hinterlands 70.0,46.5

## 81850 Hinterlands Mission XVI: Rescue Elianar Shadowdrinker  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.

## 81851 Hinterlands Mission XVII: Rescue Serlina Starbright  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.

## 81852 Hinterlands Mission XVIII: Rescue Veanna Cloudsleeper  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5
- obj: This quest is no longer available within the game.

## 82068 Fight the Nightmare Incursions  [ql 52 req 47] xp=None 
- start: Field Captain Korlian(npc 221479) @ The Hinterlands 61.4,34.5; Field Captain Arunnel(npc 221480) @ Feralas 48.5,12.4
- end: Field Captain Korlian @ The Hinterlands 61.4,34.5; Field Captain Arunnel @ Feralas 48.5,12.4
- obj: Complete a Nightmare Incursion mission in Feralas or Hinterlands and then report to Field Captain Korlian or Field Captain Arunnel.

## 1446 Jammal'an the Prophet  [ql 53 req 38] xp=6550 DUNGEON ELITE
- start: Atal'ai Exile(npc 5598) @ The Hinterlands 33.8,75.2
- end: Atal'ai Exile @ The Hinterlands 33.8,75.2
- obj: The Atal'ai Exile in The Hinterlands wants the Head of Jammal'an.
  - drop:Head of Jammal'an: Jammal'an the Prophet L54-54 elite @ ?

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

## 2938 Venom to the Undercity  [ql 55 req 40] xp=8450 
- start: Apothecary Lydon(npc 2216) @ Hillsbrad Foothills 61.4,19.1
- end: Master Apothecary Faranell @ Undercity 48.8,69.3
- obj: Bring Faranell's Parcel to Master Apothecary Faranell in the Undercity.
- chain: preQuestSingle=[2937]

## 8643 Highpeak the Elder  [ql 60 req 1] xp=None 
- start: Elder Highpeak(npc 15559) @ The Hinterlands 50.0,48.0
- end: Elder Highpeak @ The Hinterlands 50.0,48.0
