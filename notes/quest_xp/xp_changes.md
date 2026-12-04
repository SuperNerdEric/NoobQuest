# Quest XP: what changed

The XP the addon counted on before this change (main at 090582b, `data/questdb_*.json`) against the XP read by hand from each quest's Wowhead Forever page (`data/quest_xp.json`, `README.md`), one row per quest, Horde and Alliance together. XP is the full amount at the quest's level; WoW Forever gives 80% to a player six levels above the quest, 60% at seven and 50% from eight (`tools/xpmath.py`). **Planned**: the guide may plan the quest for Horde (H) or Alliance (A); before is what the old build let through (its filters on the old table, and XP above 0), now is what the build plans now. Made on 2026-12-04 by comparing the two built tables; nothing reads this file.

## In short

| Change | Quests | Planned before | Planned now | XP before | XP now |
|---|---:|---:|---:|---:|---:|
| Unchanged | 4,161 | 3,533 | 3,531 | 13,162,520 | 13,162,520 |
| Rounding: the page's Gains line, at most 2% off | 653 | 627 | 627 | 2,903,637 | 2,906,980 |
| Had an estimate, now 0 | 694 | 117 | 16 | 2,780,743 | 0 |
| Had QuestieDB's Classic XP, now 0 | 22 | 6 | 0 | 77,792 | 0 |
| Other: 84213 Rift Away, 98313 For Further Study | 2 | 2 | 1 | 10,805 | 1,300 |
| **All** | 5,532 | 4,285 | 4,175 | 18,935,497 | 16,070,800 |

Planned: quests the guide may plan on either side. XP before / now: the sum over the quests of the row.

What the guide may plan, the pool each route is picked from (not the XP of a route):

| Side | Quests before | Quests now | XP before | XP now |
|---|---:|---:|---:|---:|
| Horde | 2,562 | 2,488 | 9,524,392 | 9,107,260 |
| Alliance | 2,845 | 2,776 | 9,871,242 | 9,513,910 |

## Planned quests that now give no XP (124)

Their pages show no experience. Before, the guide planned them for an estimate (the median XP of quests of the same level, used when Wowhead gave none) or for QuestieDB's Classic XP. Now they drop out, unless a planned quest needs them first: then the guide keeps them for that chain (Planned now). **event**: the guide's event rule (level 60 or more with no level requirement, `tools/build_questdb.py`) leaves the quest out as well now, since its page gives level 60; the old build had no level for it when it applied the rule. **Doubt**: a judge doubts the page; the doubt is listed at the end.

| Quest | Name | Level | XP before | From | Planned before | Planned now | Doubt |
|---:|---|---:|---:|---|---|---|---|
| 96076 | In Demand - Ancient Elven Curiosities | 60 | 25,056 | estimate | H A | - |  |
| 5528 | The Gordok Taste Test | 60 | 15,675 | estimate | H A | - |  |
| 7508 | The Forging of Quel'Serrar | 60 | 15,675 | Classic XP x estimated dungeon bonus | H A | - |  |
| 7621 | A Warning | 60 | 10,550 | estimate | H A | - | yes |
| 7633 | An Introduction | 60 | 10,550 | estimate | H A | - | yes |
| 7785 | Examine the Vessel | 60 | 10,550 | estimate | H A | H A |  |
| 8303 | Anachronos | 60 | 10,550 | estimate | H A | H A |  |
| 8447 | Waking Legends | 60 | 10,550 | estimate | H A | - |  |
| 8743 | Bang a Gong! | 60 | 10,550 | estimate | H A | - |  |
| 84213 | Rift Away | 62 | 10,550 | page's hidden data | H A | - |  |
| 96075 | In Demand - Blackrock Legal Records | 60 | 10,550 | estimate | H A | - |  |
| 96088 | In Demand - Titan Relics | 60 | 10,550 | estimate | H A | - |  |
| 96912 | Field of Honor: Week 1 | 60 | 10,550 | estimate | H A | - |  |
| 99201 | Swift as the Wind | 60 | 10,550 | estimate | H | - |  |
| 99202 | Swift as the Wind | 60 | 10,550 | estimate | H | - |  |
| 99203 | Swift as the Wind | 60 | 10,550 | estimate | H A | - |  |
| 99204 | Swift as the Wind | 60 | 10,550 | estimate | H | - |  |
| 99205 | Swift as the Wind | 60 | 10,550 | estimate | A | - |  |
| 99206 | Swift as the Wind | 60 | 10,550 | estimate | A | - |  |
| 99207 | Swift as the Wind | 60 | 10,550 | estimate | A | - |  |
| 99208 | Swift as the Wind | 60 | 10,550 | estimate | H | - |  |
| 99209 | Swift as the Wind | 60 | 10,550 | estimate | A | - |  |
| 99211 | An Epic Ride | 60 | 10,550 | estimate | H | - |  |
| 99213 | An Epic Ride | 60 | 10,550 | estimate | A | - |  |
| 99215 | An Epic Ride | 60 | 10,550 | estimate | H | - |  |
| 99217 | An Epic Ride | 60 | 10,550 | estimate | H | - |  |
| 99218 | An Epic Ride | 60 | 10,550 | estimate | H | - | yes |
| 96246 | Blackmaw Pouches | 60 | 8,700 | estimate | H A | - |  |
| 9085 | Shadows of Doom | 60 | 6,600 | estimate | H A | - |  |
| 9153 | Under the Shadow | 60 | 6,600 | estimate | H A | - |  |
| 975 | Cache of Mau'ari | 60 | 6,200 | estimate | H A | - |  |
| 9272 | Dressing the Part | 55 | 5,100 | estimate | H A | - |  |
| 4324 | Yuka Screwspigot | 53 | 4,902 | Classic XP x estimated dungeon bonus | H A | - |  |
| 98476 | More Unstable Magic | 58 | 4,900 | estimate | H | - |  |
| 9122 | The Dread Citadel - Naxxramas | 60 | 4,500 | estimate | H A | - |  |
| 9123 | The Dread Citadel - Naxxramas | 60 | 4,500 | estimate | H A | - |  |
| 98462 | Shroud of the Winter Wilds | 60 | 4,500 | estimate | H A | - |  |
| 2843 | Gnomer-gooooone! | 35 | 4,394 | estimate | H | - |  |
| 7601 | What Niby Commands | 50 | 3,950 | estimate | H A | H A |  |
| 9154 | Light's Hope Chapel | 60 | 3,950 | estimate | H A | - |  |
| 98529 | Junkboxes Needed | 60 | 3,950 | estimate | H A | - |  |
| 2951 | The Sparklematic 5200! | 30 | 3,780 | estimate | H A | H A | yes |
| 1661 | The Tome of Nobility | 40 | 3,600 | estimate | A | - |  |
| 96982 | Your First Riding Kodo | 40 | 3,600 | estimate | H | - |  |
| 96989 | Your First Riding Raptor | 40 | 3,600 | estimate | H | - | yes |
| 96994 | Your First Riding Wolf | 40 | 3,600 | estimate | H | - |  |
| 96997 | A Steed in Death as They Were in Life | 40 | 3,600 | estimate | H | - |  |
| 97018 | Learning to Ride | 40 | 3,600 | estimate | A | - |  |
| 97045 | Your First Horse | 40 | 3,600 | estimate | A | - |  |
| 97074 | Learning to Ride | 40 | 3,600 | estimate | A | A |  |
| 97170 | Learning to Ride | 40 | 3,600 | estimate | A | - |  |
| 97188 | Learning to Ride | 40 | 3,600 | estimate | A | - |  |
| 97194 | Learning to Ride | 40 | 3,600 | estimate | H | - |  |
| 97200 | Learning to Ride | 40 | 3,600 | estimate | H | - |  |
| 97203 | Learning to Ride | 40 | 3,600 | estimate | H | - |  |
| 97204 | Learning to Ride | 40 | 3,600 | estimate | H | - |  |
| 97205 | Learning to Ride | 40 | 3,600 | estimate | H A | - |  |
| 97446 | Your First Riding Kodo | 40 | 3,600 | estimate | H | - |  |
| 98889 | Conflict at Darkspear Islands | 49 | 3,600 | estimate | H | - | yes |
| 98897 | Darkspear Islands Clash | 49 | 3,600 | estimate | A | - | yes |
| 5058 | Mrs. Dalson's Diary | 55 | 3,500 | estimate | H A | - |  |
| 9121 | The Dread Citadel - Naxxramas | 60 | 3,400 | estimate | H A | - |  |
| 2662 | Noggenfogger Elixir | 49 | 3,150 | estimate | H A | - |  |
| 79365 | With Wind Beneath Your Wings | 40 | 2,650 | estimate | H | - | yes |
| 93680 | Key to the City | 33 | 2,650 | estimate | H | H | yes |
| 1422 | Threat From the Sea | 45 | 2,500 | estimate | H | H |  |
| 734 | This Is Going to Be Hard | 42 | 2,150 | estimate | H A | H A |  |
| 777 | This Is Going to Be Hard | 42 | 2,150 | estimate | H A | H A |  |
| 78090 | A Second Opinion | 30 | 2,000 | estimate | A | A | yes |
| 1130 | Melor Sends Word | 30 | 1,850 | estimate | H | - | yes |
| 5679 | Dark Sacrifice | 20 | 1,850 | estimate | H | - |  |
| 5680 | Shadowguard | 20 | 1,850 | estimate | H | - |  |
| 6383 | The Ashenvale Hunt | 20 | 1,850 | estimate | H | H |  |
| 657 | Hints of a New Plague? | 36 | 1,600 | estimate | A | A |  |
| 1271 | Feast at the Blue Recluse | 37 | 1,600 | estimate | A | - |  |
| 2607 | The Touch of Zanzil | 20 | 1,600 | estimate | A | A | yes |
| 5641 | A Lack of Fear | 20 | 1,600 | estimate | A | - | yes |
| 5672 | Elune's Grace | 20 | 1,600 | estimate | A | - |  |
| 94818 | Contingency Plan | 20 | 1,600 | estimate | A | - | yes |
| 2379 | Zando'zan | 16 | 1,450 | estimate | H | H | yes |
| 8513 | The Alliance Needs Medium Leather! | 60 | 1,250 | estimate | A | - (event) |  |
| 78270 | Goblin Lockpicks | 23 | 1,250 | estimate | H A | - |  |
| 1779 | The Tome of Divinity | 13 | 800 | estimate | A | A |  |
| 1781 | The Tome of Divinity | 13 | 800 | estimate | A | A |  |
| 5627 | Stars of Elune | 10 | 700 | estimate | A | - |  |
| 5634 | Desperate Prayer | 10 | 700 | estimate | A | - |  |
| 5652 | Hex of Weakness | 10 | 700 | estimate | H | - | yes |
| 5658 | Touch of Weakness | 10 | 700 | estimate | H | - |  |
| 94773 | Divine Grace | 10 | 700 | estimate | A | - | yes |
| 94817 | Confounding Flash | 10 | 700 | estimate | A | - | yes |
| 8800 | Cenarion Battlegear | 60 | 660 | Classic XP | H A | - |  |
| 1133 | Journey to Astranaar | 20 | 390 | Classic XP | A | - |  |
| 5676 | Arcane Feedback | 20 | 390 | Classic XP | A | - |  |
| 8532 | The Horde Needs Copper Bars! | 60 | 300 | estimate | H | - (event) |  |
| 8542 | The Horde Needs Tin Bars! | 60 | 300 | estimate | H | - (event) |  |
| 8545 | The Horde Needs Mithril Bars! | 60 | 300 | estimate | H | - (event) |  |
| 8549 | The Horde Needs Peacebloom! | 60 | 300 | estimate | H | - (event) |  |
| 8588 | The Horde Needs Heavy Leather! | 60 | 300 | estimate | H | - (event) |  |
| 8590 | The Horde Needs Thick Leather! | 60 | 300 | estimate | H | - (event) |  |
| 8600 | The Horde Needs Rugged Leather! | 60 | 300 | estimate | H | - (event) |  |
| 8604 | The Horde Needs Wool Bandages! | 60 | 300 | estimate | H | - (event) |  |
| 8607 | The Horde Needs Mageweave Bandages! | 60 | 300 | estimate | H | - (event) |  |
| 8609 | The Horde Needs Runecloth Bandages! | 60 | 300 | estimate | H | - (event) |  |
| 8611 | The Horde Needs Lean Wolf Steaks! | 60 | 300 | estimate | H | - (event) |  |
| 8613 | The Horde Needs Spotted Yellowtail! | 60 | 300 | estimate | H | - (event) |  |
| 8615 | The Horde Needs Baked Salmon! | 60 | 300 | estimate | H | - (event) |  |
| 9416 | Report to General Kirika | 60 | 300 | estimate | H | - (event) | yes |
| 8492 | The Alliance Needs Copper Bars! | 60 | 250 | estimate | A | - (event) |  |
| 8494 | The Alliance Needs Iron Bars! | 60 | 250 | estimate | A | - (event) |  |
| 8499 | The Alliance Needs Thorium Bars! | 60 | 250 | estimate | A | - (event) |  |
| 8511 | The Alliance Needs Light Leather! | 60 | 250 | estimate | A | - (event) |  |
| 8515 | The Alliance Needs Thick Leather! | 60 | 250 | estimate | A | - (event) |  |
| 8517 | The Alliance Needs Linen Bandages! | 60 | 250 | estimate | A | - (event) |  |
| 8520 | The Alliance Needs Silk Bandages! | 60 | 250 | estimate | A | - (event) |  |
| 8522 | The Alliance Needs Runecloth Bandages! | 60 | 250 | estimate | A | - (event) |  |
| 8524 | The Alliance Needs Rainbow Fin Albacore! | 60 | 250 | estimate | A | - (event) |  |
| 8526 | The Alliance Needs Roast Raptor! | 60 | 250 | estimate | A | - (event) |  |
| 8528 | The Alliance Needs Spotted Yellowtail! | 60 | 250 | estimate | A | - (event) |  |
| 9415 | Report to Marshal Bluewall | 60 | 250 | estimate | A | - (event) | yes |
| 93161 | The Ancient Hilt | 60 | 250 | estimate | H A | - (event) | yes |
| 97029 | Eluvi'ana | 60 | 250 | estimate | H A | - (event) | yes |
| 97286 | Research Access | 20 | 250 | estimate | H A | - |  |
| 98372 | An Unfortunate End | 60 | 250 | estimate | H A | - (event) | yes |
| 5639 | Desperate Prayer | 10 | 210 | Classic XP | A | - |  |

## Planned before, left out now although they give XP (2)

The event rule above now catches them: their page gives level 60 and they need no level.

| Quest | Name | Level | XP before | XP now | Planned before | Planned now | Doubt |
|---:|---|---:|---:|---:|---|---|---|
| 95816 | Sign Me Up! | 60 | 660 | 660 | A | - (event) | yes |
| 95819 | Sign Me Up! | 60 | 660 | 660 | H | - (event) | yes |

## Other changes on planned quests

- **84213 Rift Away** (level 62): 10,550 → 0. Planned before: H A, now: -. The old number came from the page's hidden data; its Gains list only reputation (200 each with Undercity, Stormwind, Orgrimmar and Ironforge). An elite quest for a group, level 62, requires level 58.
- **98313 For Further Study** (level 32): 255 → 1,300. Planned before: A, now: A. The old 255 was a Questie trace (an XP gain recorded in game). The page shows no rewards, but Blizzard's 2026-11-23 hotfix gave the quest rewards and two later comments report 1,300 XP and 3 silver; one more reports 260 XP at level 31, close to the old 255. Settled by hand at 1,300; the 260 report is noted as not settled.

## Rounding on planned quests (627, net +3,275 XP)

The old number was worked out from the page's hidden XP data (times the Forever bonus for dungeon quests); the page's Gains line, which the hand reading takes, shows a rounded figure (85 to 90, 335 to 340, 6,038 to 6,050).

| Quest | Name | Level | XP before | XP now | Change |
|---:|---|---:|---:|---:|---:|
| 166 | The Defias Brotherhood | 22 | 6,175 | 6,200 | +25 |
| 378 | The Fury Runs Deep | 27 | 5,775 | 5,800 | +25 |
| 1050 | Mythology of the Titans | 38 | 8,875 | 8,900 | +25 |
| 1053 | In the Name of the Light | 40 | 15,275 | 15,300 | +25 |
| 2198 | The Shattered Necklace | 41 | 5,775 | 5,800 | +25 |
| 2240 | The Hidden Chamber | 40 | 6,825 | 6,850 | +25 |
| 5341 | Barov Family Fortune | 60 | 15,675 | 15,700 | +25 |
| 5343 | Barov Family Fortune | 60 | 15,675 | 15,700 | +25 |
| 5382 | Doctor Theolen Krastinov, the Butcher | 60 | 15,675 | 15,700 | +25 |
| 5515 | Krastinov's Bag of Horrors | 60 | 15,675 | 15,700 | +25 |
| 5529 | Plagued Hatchlings | 58 | 14,725 | 14,750 | +25 |
| 7498 | Garona: A Study on Stealth and Treachery | 60 | 15,675 | 15,700 | +25 |
| 7499 | Codex of Defense | 60 | 15,675 | 15,700 | +25 |
| 7500 | The Arcanist's Cookbook | 60 | 15,675 | 15,700 | +25 |
| 7501 | The Light and How To Swing It | 60 | 15,675 | 15,700 | +25 |
| 7502 | Harnessing Shadows | 60 | 15,675 | 15,700 | +25 |
| 7503 | The Greatest Race of Hunters | 60 | 15,675 | 15,700 | +25 |
| 7504 | Holy Bologna: What the Light Won't Tell You | 60 | 15,675 | 15,700 | +25 |
| 7505 | Frost Shock and You | 60 | 15,675 | 15,700 | +25 |
| 7506 | The Emerald Dream... | 60 | 15,675 | 15,700 | +25 |
| 78093 | Return to Delgren | 30 | 4,575 | 4,600 | +25 |
| 84332 | A Thane's Gratitude | 59 | 12,075 | 12,100 | +25 |
| 92415 | Remember That I Love You | 22 | 6,175 | 6,200 | +25 |
| 93604 | Agamaggan's Blood | 45 | 4,875 | 4,900 | +25 |
| 95189 | Crest of Lordaeron | 22 | 6,175 | 6,200 | +25 |
| 95195 | Bloodied Insignia | 22 | 6,175 | 6,200 | +25 |
| 96774 | Ancient Gurubashi Idol | 40 | 8,775 | 8,800 | +25 |
| 98477 | Unstable Magic | 60 | 14,525 | 14,550 | +25 |
| 5723 | Testing an Enemy's Strength | 15 | 2,126 | 2,150 | +24 |
| 95775 | The Drowned City | 40 | 8,426 | 8,450 | +24 |
| 95787 | Take Two With Water | 40 | 8,426 | 8,450 | +24 |
| 95788 | Magics of the Drowned City | 40 | 8,426 | 8,450 | +24 |
| 1014 | Arugal Must Die | 27 | 8,828 | 8,850 | +22 |
| 1446 | Jammal'an the Prophet | 53 | 12,772 | 12,750 | -22 |
| 2202 | Uldaman Reagent Run | 42 | 6,728 | 6,750 | +22 |
| 2204 | Restoring the Necklace | 44 | 1,628 | 1,650 | +22 |
| 2283 | Necklace Recovery | 41 | 4,778 | 4,800 | +22 |
| 2284 | Necklace Recovery, Take 2 | 41 | 4,778 | 4,800 | +22 |
| 2318 | Translating the Journal | 42 | 6,728 | 6,750 | +22 |
| 4082 | KILL ON SIGHT: High Ranking Dark Iron Officials | 54 | 10,628 | 10,650 | +22 |
| 7067 | The Pariah's Instructions | 48 | 10,628 | 10,650 | +22 |
| 7068 | Shadowshard Fragments | 42 | 6,728 | 6,750 | +22 |
| 7070 | Shadowshard Fragments | 42 | 6,728 | 6,750 | +22 |
| 81790 | Materials of Significance | 53 | 12,772 | 12,750 | -22 |
| 95737 | Seeking Caitlin | 31 | 1,228 | 1,250 | +22 |
| 95810 | Lost Relic Carry | 31 | 1,228 | 1,250 | +22 |
| 5728 | Hidden Enemies | 16 | 2,329 | 2,350 | +21 |
| 5761 | Slaying the Beast | 16 | 2,329 | 2,350 | +21 |
| 1109 | Going, Going, Guano! | 33 | 6,930 | 6,950 | +20 |
| 1445 | The Temple of Atal'Hakkar | 50 | 10,620 | 10,600 | -20 |
| 1486 | Deviate Hides | 17 | 3,120 | 3,100 | -20 |
| 2342 | Reclaimed Treasures | 43 | 7,020 | 7,000 | -20 |
| 2922 | Save Techbot's Brain! | 26 | 4,770 | 4,750 | -20 |
| 2930 | Data Rescue | 30 | 6,570 | 6,550 | -20 |
| 3341 | Bring the End | 42 | 9,030 | 9,050 | +20 |
| 3380 | The Sunken Temple | 51 | 6,570 | 6,550 | -20 |
| 4001 | What Is Going On? | 54 | 12,580 | 12,600 | +20 |
| 4024 | A Taste of Flame | 58 | 11,470 | 11,450 | -20 |
| 4146 | Zapper Fuel | 52 | 9,180 | 9,200 | +20 |
| 4341 | Kharan Mighthammer | 59 | 11,520 | 11,500 | -20 |
| 4342 | Kharan's Tale | 59 | 2,880 | 2,900 | +20 |
| 4701 | Put Her Down | 59 | 12,480 | 12,500 | +20 |
| 4729 | Kibler's Exotic Pets | 59 | 12,480 | 12,500 | +20 |
| 4862 | En-Ay-Es-Tee-Why | 59 | 12,480 | 12,500 | +20 |
| 5001 | Bijou's Belongings | 59 | 12,480 | 12,500 | +20 |
| 5089 | General Drakkisath's Command | 60 | 12,870 | 12,850 | -20 |
| 5212 | The Flesh Does Not Lie | 60 | 14,520 | 14,500 | -20 |
| 5214 | The Great Ezra Grimm | 60 | 17,430 | 17,450 | +20 |
| 5243 | Houses of the Holy | 60 | 14,520 | 14,500 | -20 |
| 5251 | The Archivist | 60 | 17,430 | 17,450 | +20 |
| 5262 | The Truth Comes Crashing Down | 60 | 17,430 | 17,450 | +20 |
| 5282 | The Restless Souls | 60 | 17,430 | 17,450 | +20 |
| 5463 | Menethil's Gift | 60 | 14,520 | 14,500 | -20 |
| 6522 | An Unholy Alliance | 36 | 5,880 | 5,900 | +20 |
| 7044 | Legends of Maraudon | 49 | 6,630 | 6,650 | +20 |
| 79360 | Elemental Aid | 33 | 6,930 | 6,950 | +20 |
| 92401 | A Frightened Request | 22 | 4,620 | 4,600 | -20 |
| 92421 | Light's Justice | 22 | 4,620 | 4,600 | -20 |
| 92422 | The Wrath of Rath'mael | 22 | 4,620 | 4,600 | -20 |
| 95682 | Open the Maw | 31 | 6,930 | 6,950 | +20 |
| 95697 | Changing Tastes | 31 | 6,930 | 6,950 | +20 |
| 96264 | Elemental Aid | 33 | 6,930 | 6,950 | +20 |
| 96403 | Important Heirlooms | 15 | 2,970 | 2,950 | -20 |
| 98423 | The Treaty of Understanding | 16 | 2,530 | 2,550 | +20 |
| 98823 | Earthen Echo | 31 | 6,930 | 6,950 | +20 |
| 214 | Red Silk Bandanas | 17 | 2,969 | 2,950 | -19 |
| 971 | Knowledge in the Deeps | 23 | 6,531 | 6,550 | +19 |
| 1048 | Into The Scarlet Monastery | 42 | 12,231 | 12,250 | +19 |
| 1049 | Compendium of the Fallen | 38 | 8,431 | 8,450 | +19 |
| 2040 | Underground Assault | 20 | 3,681 | 3,700 | +19 |
| 2904 | A Fine Mess | 30 | 5,819 | 5,800 | -19 |
| 4771 | Dawn's Gambit | 60 | 23,631 | 23,650 | +19 |
| 5466 | The Lich, Ras Frostwhisper | 60 | 23,631 | 23,650 | +19 |
| 6921 | Amongst the Ruins | 27 | 6,531 | 6,550 | +19 |
| 7441 | Pusillin and the Elder Azj'Tordin | 58 | 20,731 | 20,750 | +19 |
| 7461 | The Madness Within | 60 | 23,631 | 23,650 | +19 |
| 79946 | A Brother In Need | 40 | 7,481 | 7,500 | +19 |
| 92456 | A Green Sample | 33 | 9,381 | 9,400 | +19 |
| 92457 | Starving Arcane | 33 | 9,381 | 9,400 | +19 |
| 92458 | Heart of Disruption | 33 | 9,381 | 9,400 | +19 |
| 92489 | Power Overwhelming | 33 | 9,381 | 9,400 | +19 |
| 94968 | Eye of Mugg | 45 | 11,519 | 11,500 | -19 |
| 94982 | Eye of Mugg | 45 | 11,519 | 11,500 | -19 |
| 96771 | Vengeance of the Highborne | 45 | 11,519 | 11,500 | -19 |
| 96800 | Past Due | 38 | 6,769 | 6,750 | -19 |
| 96984 | Heart of Disruption | 33 | 9,381 | 9,400 | +19 |
| 96986 | The Grave Knight | 33 | 9,381 | 9,400 | +19 |
| 96987 | Opportunistic Education | 33 | 9,381 | 9,400 | +19 |
| 96988 | Source of Power | 33 | 9,381 | 9,400 | +19 |
| 959 | Trouble at the Docks | 18 | 2,632 | 2,650 | +18 |
| 1013 | The Book of Ur | 26 | 5,618 | 5,600 | -18 |
| 1491 | Smart Drinks | 18 | 2,632 | 2,650 | +18 |
| 3982 | What Is Going On? | 54 | 10,082 | 10,100 | +18 |
| 5722 | Searching for the Lost Satchel | 16 | 1,782 | 1,800 | +18 |
| 6981 | The Glowing Shard | 26 | 5,168 | 5,150 | -18 |
| 7201 | The Last Element | 54 | 10,082 | 10,100 | +18 |
| 7877 | The Treasure of the Shen'dralar | 60 | 1,568 | 1,550 | -18 |
| 8232 | The Green Drake | 52 | 12,382 | 12,400 | +18 |
| 8236 | The Azure Key | 52 | 12,382 | 12,400 | +18 |
| 8253 | Destroy Morphaz | 52 | 12,382 | 12,400 | +18 |
| 8257 | Blood of Morphaz | 52 | 12,382 | 12,400 | +18 |
| 8413 | Da Voodoo | 52 | 12,382 | 12,400 | +18 |
| 8418 | Forging the Mightstone | 52 | 12,382 | 12,400 | +18 |
| 8422 | Trolls of a Feather | 52 | 12,382 | 12,400 | +18 |
| 8425 | Voodoo Feathers | 52 | 12,382 | 12,400 | +18 |
| 9053 | A Better Ingredient | 52 | 12,382 | 12,400 | +18 |
| 95789 | Shady Saltseers | 40 | 10,432 | 10,450 | +18 |
| 95791 | The Saltseer Captain | 40 | 10,432 | 10,450 | +18 |
| 97130 | Ancient Gurubashi Secrets | 40 | 10,432 | 10,450 | +18 |
| 373 | The Unsent Letter | 22 | 2,066 | 2,050 | -16 |
| 4974 | For The Horde! | 60 | 26,616 | 26,600 | -16 |
| 5102 | General Drakkisath's Demise | 60 | 26,616 | 26,600 | -16 |
| 6602 | Blood of the Black Dragon Champion | 60 | 26,616 | 26,600 | -16 |
| 387 | Quell The Uprising | 26 | 5,565 | 5,550 | -15 |
| 388 | The Color of Blood | 26 | 5,565 | 5,550 | -15 |
| 391 | The Stockade Riots | 29 | 4,935 | 4,950 | +15 |
| 962 | Serpentbloom | 18 | 3,315 | 3,300 | -15 |
| 3802 | Dark Iron Legacy | 52 | 9,435 | 9,450 | +15 |
| 3981 | Commander Gor'shak | 52 | 9,435 | 9,450 | +15 |
| 4136 | Ribbly Screwspigot | 53 | 5,565 | 5,550 | -15 |
| 4363 | The Princess's Surprise | 59 | 20,265 | 20,250 | -15 |
| 4742 | Seal of Ascension | 60 | 16,185 | 16,200 | +15 |
| 5081 | Maxwell's Mission | 60 | 16,185 | 16,200 | +15 |
| 7046 | The Scepter of Celebras | 49 | 11,115 | 11,100 | -15 |
| 93404 | Rot and Regret | 49 | 11,115 | 11,100 | -15 |
| 97288 | Unending Torment | 21 | 3,465 | 3,450 | -15 |
| 4764 | Doomrigger's Clasp | 60 | 4,414 | 4,400 | -14 |
| 5724 | Returning the Lost Satchel | 16 | 2,936 | 2,950 | +14 |
| 5725 | The Power to Destroy... | 16 | 2,936 | 2,950 | +14 |
| 95664 | Elder Knowledge | 31 | 1,386 | 1,400 | +14 |
| 17 | Uldaman Reagent Run | 42 | 6,038 | 6,050 | +12 |
| 704 | Agmond's Fate | 38 | 4,988 | 5,000 | +12 |
| 721 | A Sign of Hope | 35 | 4,812 | 4,800 | -12 |
| 722 | Amulet of Secrets | 40 | 5,512 | 5,500 | -12 |
| 1113 | Hearts of Zeal | 33 | 7,838 | 7,850 | +12 |
| 1139 | The Lost Tablets of Will | 45 | 10,238 | 10,250 | +12 |
| 1160 | Test of Lore | 36 | 4,988 | 5,000 | +12 |
| 1200 | Blackfathom Villainy | 27 | 7,838 | 7,850 | +12 |
| 1221 | Blueleaf Tubers | 26 | 4,988 | 5,000 | +12 |
| 2200 | Back to Uldaman | 42 | 4,462 | 4,450 | -12 |
| 2339 | Find the Gems and Power Source | 44 | 7,312 | 7,300 | -12 |
| 2945 | Grime-Encrusted Ring | 34 | 6,412 | 6,400 | -12 |
| 2949 | Return of the Ring | 34 | 6,412 | 6,400 | -12 |
| 3636 | Bring the Light | 42 | 10,212 | 10,200 | -12 |
| 4788 | The Final Tablets | 58 | 15,112 | 15,100 | -12 |
| 5384 | Kirtonos the Herald | 60 | 19,712 | 19,700 | -12 |
| 6561 | Blackfathom Villainy | 27 | 7,838 | 7,850 | +12 |
| 7028 | Twisted Evils | 47 | 10,238 | 10,250 | +12 |
| 7029 | Vyletongue Corruption | 47 | 10,238 | 10,250 | +12 |
| 7041 | Vyletongue Corruption | 47 | 10,238 | 10,250 | +12 |
| 7481 | Elven Legends | 60 | 19,712 | 19,700 | -12 |
| 7482 | Elven Legends | 60 | 19,712 | 19,700 | -12 |
| 94983 | Twilight Mementos | 42 | 10,212 | 10,200 | -12 |
| 96332 | A Little Payback | 53 | 9,712 | 9,700 | -12 |
| 96334 | Blood Red Bandanas | 53 | 9,712 | 9,700 | -12 |
| 99187 | The Reliquary of Tyr | 58 | 13,562 | 13,550 | -12 |
| 377 | Crime and Punishment | 26 | 4,410 | 4,400 | -10 |
| 914 | Leaders of the Fang | 22 | 4,290 | 4,300 | +10 |
| 2278 | The Platinum Discs | 47 | 8,190 | 8,200 | +10 |
| 2924 | Essential Artificials | 30 | 5,490 | 5,500 | +10 |
| 2926 | Gnogaine | 27 | 3,960 | 3,950 | -10 |
| 2928 | Gyrodrillmatic Excavationators | 30 | 4,410 | 4,400 | -10 |
| 2929 | The Grand Betrayal | 35 | 6,210 | 6,200 | -10 |
| 2947 | Return of the Ring | 34 | 4,860 | 4,850 | -10 |
| 2962 | The Only Cure is More Green Glow | 30 | 4,410 | 4,400 | -10 |
| 3373 | The Essence of Eranikus | 55 | 5,460 | 5,450 | -10 |
| 4242 | Abandoned Hope | 54 | 9,810 | 9,800 | -10 |
| 4263 | Incendius! | 56 | 10,440 | 10,450 | +10 |
| 4264 | A Crumpled Up Note | 58 | 11,160 | 11,150 | -10 |
| 4282 | A Shred of Hope | 58 | 11,160 | 11,150 | -10 |
| 4286 | The Good Stuff | 56 | 10,440 | 10,450 | +10 |
| 4724 | The Pack Mistress | 59 | 11,840 | 11,850 | +10 |
| 4981 | Operative Bijou | 59 | 11,840 | 11,850 | +10 |
| 4982 | Bijou's Belongings | 59 | 11,840 | 11,850 | +10 |
| 4983 | Bijou's Reconnaissance Report | 59 | 11,840 | 11,850 | +10 |
| 5125 | Aurius' Reckoning | 60 | 21,890 | 21,900 | +10 |
| 5263 | Above and Beyond | 60 | 18,260 | 18,250 | -10 |
| 5848 | Of Love and Family | 60 | 13,860 | 13,850 | -10 |
| 95204 | Crest of Lordaeron | 22 | 5,460 | 5,450 | -10 |
| 95216 | The New Plague | 22 | 5,460 | 5,450 | -10 |
| 96393 | Old Ironforge Incursion | 16 | 3,190 | 3,200 | +10 |
| 96394 | The Restless Dead | 15 | 2,310 | 2,300 | -10 |
| 96395 | An Ancient Grudge | 15 | 2,310 | 2,300 | -10 |
| 96772 | The Dragon's Journal | 53 | 14,410 | 14,400 | -10 |
| 96773 | The Coldbringer's Eye | 41 | 8,610 | 8,600 | -10 |
| 97196 | The Coldbringer's Eye | 41 | 8,610 | 8,600 | -10 |
| 709 | Solution to Doom | 40 | 6,142 | 6,150 | +8 |
| 95646 | Horrors in the Highland | 31 | 6,142 | 6,150 | +8 |
| 98824 | Prehistoric Prism | 31 | 6,142 | 6,150 | +8 |
| 1101 | The Crone of the Kraul | 34 | 7,956 | 7,950 | -6 |
| 1142 | Mortality Wanes | 30 | 7,244 | 7,250 | +6 |
| 1144 | Willix the Importer | 30 | 7,244 | 7,250 | +6 |
| 1199 | Twilight Falls | 25 | 6,056 | 6,050 | -6 |
| 2841 | Rig Wars | 35 | 8,194 | 8,200 | +6 |
| 3525 | Extinguishing the Idol | 37 | 10,094 | 10,100 | +6 |
| 6565 | Allegiance to the Old Gods | 26 | 6,294 | 6,300 | +6 |
| 6626 | A Host of Evil | 35 | 8,194 | 8,200 | +6 |
| 6922 | Baron Aquanis | 30 | 7,244 | 7,250 | +6 |
| 94972 | Tome of Twilight | 44 | 11,044 | 11,050 | +6 |
| 94975 | A Token of Vengeance | 42 | 8,194 | 8,200 | +6 |
| 94984 | Tome of Twilight | 44 | 11,044 | 11,050 | +6 |
| 6 | Bounty on Garrick Padfoot | 5 | 335 | 340 | +5 |
| 18 | Brotherhood of Thieves | 4 | 355 | 360 | +5 |
| 26 | A Lesson to Learn | 16 | 115 | 120 | +5 |
| 27 | A Lesson to Learn | 16 | 115 | 120 | +5 |
| 40 | A Fishy Peril | 10 | 85 | 90 | +5 |
| 54 | Report to Goldshire | 5 | 225 | 230 | +5 |
| 60 | Kobold Candles | 7 | 475 | 480 | +5 |
| 62 | The Fargodeep Mine | 7 | 475 | 480 | +5 |
| 84 | Back to Billy | 6 | 135 | 140 | +5 |
| 85 | Lost Necklace | 6 | 135 | 140 | +5 |
| 86 | Pie for Billy | 6 | 405 | 410 | +5 |
| 100 | Call of Water | 23 | 185 | 190 | +5 |
| 106 | Young Lovers | 6 | 135 | 140 | +5 |
| 107 | Note to William | 6 | 135 | 140 | +5 |
| 111 | Speak with Gramma | 6 | 135 | 140 | +5 |
| 112 | Collecting Kelp | 7 | 315 | 320 | +5 |
| 121 | Messenger to Stormwind | 14 | 245 | 250 | +5 |
| 144 | Messenger to Westfall | 14 | 245 | 250 | +5 |
| 148 | Supplies from Darkshire | 24 | 485 | 490 | +5 |
| 149 | Ghost Hair Thread | 24 | 485 | 490 | +5 |
| 154 | Return the Comb | 24 | 195 | 200 | +5 |
| 158 | Zombie Juice | 24 | 485 | 490 | +5 |
| 182 | The Troll Cave | 4 | 355 | 360 | +5 |
| 201 | Investigate the Camp | 32 | 255 | 260 | +5 |
| 227 | Morgan Ladimore | 35 | 275 | 280 | +5 |
| 229 | The Daughter Who Lived | 35 | 275 | 280 | +5 |
| 235 | The Ashenvale Hunt | 20 | 155 | 160 | +5 |
| 251 | Translate Abercrombie's Note | 30 | 245 | 250 | +5 |
| 252 | Translation to Ello | 30 | 245 | 250 | +5 |
| 282 | Senir's Observations | 5 | 335 | 340 | +5 |
| 306 | In Search of The Excavation Team | 24 | 485 | 490 | +5 |
| 310 | Bitter Rivals | 6 | 135 | 140 | +5 |
| 330 | Patrol Schedules | 37 | 285 | 290 | +5 |
| 333 | Harlan Needs a Resupply | 2 | 85 | 90 | +5 |
| 343 | Speaking of Fortitude | 24 | 195 | 200 | +5 |
| 344 | Brother Paxton | 24 | 485 | 490 | +5 |
| 345 | Ink Supplies | 24 | 485 | 490 | +5 |
| 355 | Speak with Sevren | 10 | 85 | 90 | +5 |
| 359 | Forsaken Duties | 9 | 195 | 200 | +5 |
| 361 | A Letter Undelivered | 7 | 475 | 480 | +5 |
| 380 | Night Web's Hollow | 4 | 355 | 360 | +5 |
| 381 | The Scarlet Crusade | 4 | 355 | 360 | +5 |
| 383 | Vital Intelligence | 5 | 335 | 340 | +5 |
| 389 | Bazil Thredd | 22 | 435 | 440 | +5 |
| 397 | You Have Served Us Well | 30 | 245 | 250 | +5 |
| 404 | A Putrid Task | 6 | 405 | 410 | +5 |
| 405 | The Prodigal Lich | 8 | 175 | 180 | +5 |
| 415 | Rejold's New Brew | 10 | 85 | 90 | +5 |
| 420 | Senir's Observations | 5 | 335 | 340 | +5 |
| 428 | Lost Deathstalkers | 12 | 225 | 230 | +5 |
| 444 | Rot Hide Origins | 17 | 315 | 320 | +5 |
| 454 | After the Ambush | 15 | 105 | 110 | +5 |
| 468 | Report to Mountaineer Rockgar | 21 | 165 | 170 | +5 |
| 496 | Elixir of Suffering | 22 | 175 | 180 | +5 |
| 560 | Farren's Proof | 32 | 255 | 260 | +5 |
| 561 | Farren's Proof | 32 | 255 | 260 | +5 |
| 583 | Welcome to the Jungle | 30 | 245 | 250 | +5 |
| 616 | The Haunted Isle | 37 | 285 | 290 | +5 |
| 641 | Sigil of Thoradin | 40 | 315 | 320 | +5 |
| 688 | Myzrael's Allies | 40 | 315 | 320 | +5 |
| 702 | Guile of the Raptor | 37 | 285 | 290 | +5 |
| 742 | The Ashenvale Hunt | 20 | 155 | 160 | +5 |
| 752 | A Humble Task | 2 | 85 | 90 | +5 |
| 757 | Rite of Strength | 4 | 445 | 450 | +5 |
| 763 | Rites of the Earthmother | 5 | 335 | 340 | +5 |
| 767 | Rite of Vision | 6 | 55 | 60 | +5 |
| 772 | Rite of Vision | 7 | 475 | 480 | +5 |
| 780 | The Battleboars | 4 | 445 | 450 | +5 |
| 781 | Attack on Camp Narache | 4 | 355 | 360 | +5 |
| 792 | Vile Familiars | 4 | 445 | 450 | +5 |
| 805 | Report to Sen'jin Village | 5 | 225 | 230 | +5 |
| 809 | Ak'Zeloth | 13 | 455 | 460 | +5 |
| 823 | Report to Orgnil | 7 | 315 | 320 | +5 |
| 829 | Neeru Fireblade | 12 | 455 | 460 | +5 |
| 840 | Conscript of the Horde | 12 | 455 | 460 | +5 |
| 854 | Journey to the Crossroads | 12 | 225 | 230 | +5 |
| 860 | Sergra Darkthorn | 10 | 85 | 90 | +5 |
| 886 | The Barrens Oases | 10 | 85 | 90 | +5 |
| 916 | Webwood Venom | 4 | 355 | 360 | +5 |
| 920 | Tenaron's Summons | 5 | 45 | 50 | +5 |
| 921 | Crown of the Earth | 5 | 335 | 340 | +5 |
| 922 | Rellian Greenspyre | 7 | 315 | 320 | +5 |
| 927 | The Moss-twined Heart | 12 | 455 | 460 | +5 |
| 928 | Crown of the Earth | 5 | 225 | 230 | +5 |
| 929 | Crown of the Earth | 5 | 335 | 340 | +5 |
| 990 | Trek to Ashenvale | 19 | 365 | 370 | +5 |
| 997 | Denalan's Earth | 5 | 225 | 230 | +5 |
| 1042 | The Carevin Family | 30 | 245 | 250 | +5 |
| 1061 | The Spirits of Stonetalon | 17 | 315 | 320 | +5 |
| 1085 | On Guard in Stonetalon | 21 | 165 | 170 | +5 |
| 1091 | Kaela's Update | 22 | 175 | 180 | +5 |
| 1097 | Elmore's Task | 15 | 105 | 110 | +5 |
| 1102 | A Vengeful Fate | 34 | 8,505 | 8,500 | -5 |
| 1120 | Get the Gnomes Drunk | 44 | 375 | 380 | +5 |
| 1121 | Get the Goblins Drunk | 44 | 375 | 380 | +5 |
| 1181 | Goblin Sponsorship | 37 | 285 | 290 | +5 |
| 1186 | The Eighteenth Pilot | 37 | 285 | 290 | +5 |
| 1245 | The Missing Diplomat | 30 | 245 | 250 | +5 |
| 1250 | The Missing Diplomat | 33 | 265 | 270 | +5 |
| 1259 | Lieutenant Paval Reethe | 40 | 315 | 320 | +5 |
| 1265 | The Missing Diplomat | 35 | 275 | 280 | +5 |
| 1282 | They Call Him Smiling Jim | 35 | 275 | 280 | +5 |
| 1285 | Daelin's Men | 38 | 285 | 290 | +5 |
| 1319 | The Black Shield | 35 | 275 | 280 | +5 |
| 1321 | The Black Shield | 35 | 275 | 280 | +5 |
| 1359 | Zinge's Delivery | 15 | 105 | 110 | +5 |
| 1372 | Nothing But The Truth | 42 | 345 | 350 | +5 |
| 1388 | Nothing But The Truth | 42 | 345 | 350 | +5 |
| 1433 | Alliance Relations | 33 | 265 | 270 | +5 |
| 1472 | Devourer of Souls | 20 | 155 | 160 | +5 |
| 1475 | Into The Temple of Atal'Hakkar | 50 | 13,845 | 13,850 | +5 |
| 1483 | Ziz Fizziks | 21 | 415 | 420 | +5 |
| 1484 | The Corrupter | 33 | 265 | 270 | +5 |
| 1485 | Vile Familiars | 4 | 355 | 360 | +5 |
| 1490 | Nara Wildmane | 16 | 115 | 120 | +5 |
| 1499 | Vile Familiars | 4 | 35 | 40 | +5 |
| 1505 | Veteran Uzzek | 10 | 85 | 90 | +5 |
| 1507 | Devourer of Souls | 20 | 155 | 160 | +5 |
| 1518 | Call of Earth | 4 | 445 | 450 | +5 |
| 1521 | Call of Earth | 4 | 445 | 450 | +5 |
| 1530 | Call of Water | 22 | 435 | 440 | +5 |
| 1598 | The Stolen Tome | 4 | 355 | 360 | +5 |
| 1599 | Beginnings | 4 | 355 | 360 | +5 |
| 1638 | A Warrior's Training | 10 | 85 | 90 | +5 |
| 1639 | Bartleby the Drunk | 10 | 85 | 90 | +5 |
| 1643 | The Tome of Divinity | 12 | 455 | 460 | +5 |
| 1647 | The Tome of Divinity | 12 | 455 | 460 | +5 |
| 1679 | Muren Stormpike | 10 | 85 | 90 | +5 |
| 1684 | Elanaria | 10 | 85 | 90 | +5 |
| 1698 | Yorus Barleybrew | 20 | 155 | 160 | +5 |
| 1702 | The Shieldsmith | 22 | 435 | 440 | +5 |
| 1791 | The Windwatcher | 30 | 245 | 250 | +5 |
| 1818 | Speak with Dillinger | 10 | 85 | 90 | +5 |
| 1823 | Speak with Ruga | 20 | 155 | 160 | +5 |
| 1858 | The Shattered Hand | 13 | 455 | 460 | +5 |
| 1879 | Speak with Bink | 10 | 85 | 90 | +5 |
| 1881 | Speak with Anastasia | 10 | 85 | 90 | +5 |
| 1883 | Speak with Un'thuwa | 10 | 85 | 90 | +5 |
| 1919 | Report to Jennea | 15 | 105 | 110 | +5 |
| 1947 | Journey to the Marsh | 38 | 285 | 290 | +5 |
| 1953 | Return to the Marsh | 40 | 315 | 320 | +5 |
| 1959 | Report to Anastasia | 15 | 105 | 110 | +5 |
| 2259 | Erion Shadewhisper | 16 | 115 | 120 | +5 |
| 2281 | Redridge Rendezvous | 16 | 115 | 120 | +5 |
| 2298 | Kingly Shakedown | 16 | 115 | 120 | +5 |
| 2299 | To Hulfdan! | 16 | 115 | 120 | +5 |
| 2300 | SI:7 | 16 | 115 | 120 | +5 |
| 2338 | Translating the Journal | 42 | 345 | 350 | +5 |
| 2378 | Find the Shattered Hand | 16 | 115 | 120 | +5 |
| 2380 | To Orgrimmar! | 16 | 115 | 120 | +5 |
| 2382 | Wrenix of Ratchet | 16 | 115 | 120 | +5 |
| 2399 | The Sprouted Fronds | 10 | 85 | 90 | +5 |
| 2438 | The Emerald Dreamcatcher | 6 | 405 | 410 | +5 |
| 2460 | The Shattered Salute | 20 | 155 | 160 | +5 |
| 2480 | Hinott's Assistance | 20 | 155 | 160 | +5 |
| 2519 | The Temple of the Moon | 10 | 85 | 90 | +5 |
| 2606 | In Good Taste | 49 | 455 | 460 | +5 |
| 2608 | The Touch of Zanzil | 20 | 155 | 160 | +5 |
| 2661 | Delivery for Marin | 49 | 455 | 460 | +5 |
| 2769 | The Brassbolts Brothers | 46 | 405 | 410 | +5 |
| 2842 | Chief Engineer Scooty | 35 | 275 | 280 | +5 |
| 2861 | Tabetha's Task | 46 | 405 | 410 | +5 |
| 2925 | Klockmort's Essentials | 30 | 245 | 250 | +5 |
| 2998 | Tome of Divinity | 12 | 225 | 230 | +5 |
| 3000 | Tome of Divinity | 12 | 225 | 230 | +5 |
| 3261 | Jorn Skyseer | 18 | 135 | 140 | +5 |
| 3364 | Scalding Mornbrew Delivery | 5 | 225 | 230 | +5 |
| 3446 | Into the Depths | 51 | 9,555 | 9,550 | -5 |
| 3447 | Secret of the Circle | 51 | 11,895 | 11,900 | +5 |
| 3521 | Iverron's Antidote | 4 | 355 | 360 | +5 |
| 3522 | Iverron's Antidote | 4 | 445 | 450 | +5 |
| 3528 | The God Hakkar | 53 | 15,405 | 15,400 | -5 |
| 3631 | Summon Felsteed | 40 | 315 | 320 | +5 |
| 3681 | Tome of Divinity | 12 | 225 | 230 | +5 |
| 3902 | Scavenging Deathknell | 3 | 315 | 320 | +5 |
| 3903 | Milly Osworth | 4 | 35 | 40 | +5 |
| 3905 | Grape Manifest | 4 | 355 | 360 | +5 |
| 3907 | Disharmony of Fire | 56 | 13,505 | 13,500 | -5 |
| 4081 | KILL ON SIGHT: Dark Iron Dwarves | 52 | 9,945 | 9,950 | +5 |
| 4126 | Hurley Blackbreath | 55 | 14,805 | 14,800 | -5 |
| 4127 | Boat Wreckage | 44 | 375 | 380 | +5 |
| 4129 | The Knife Revealed | 44 | 375 | 380 | +5 |
| 4130 | Psychometric Reading | 44 | 375 | 380 | +5 |
| 4143 | Haze of Evil | 52 | 9,945 | 9,950 | +5 |
| 4241 | Marshal Windsor | 54 | 11,445 | 11,450 | +5 |
| 4267 | Rise of the Silithid | 46 | 405 | 410 | +5 |
| 4362 | The Fate of the Kingdom | 59 | 16,905 | 16,900 | -5 |
| 4485 | The Tome of Nobility | 40 | 315 | 320 | +5 |
| 4486 | The Tome of Nobility | 40 | 315 | 320 | +5 |
| 4487 | Summon Felsteed | 40 | 315 | 320 | +5 |
| 4488 | Summon Felsteed | 40 | 315 | 320 | +5 |
| 4489 | Summon Felsteed | 40 | 315 | 320 | +5 |
| 4490 | Summon Felsteed | 40 | 315 | 320 | +5 |
| 4722 | Beached Sea Turtle | 13 | 455 | 460 | +5 |
| 4723 | Beached Sea Creature | 13 | 455 | 460 | +5 |
| 4761 | Thundris Windweaver | 15 | 105 | 110 | +5 |
| 4866 | Mother's Milk | 60 | 18,905 | 18,900 | -5 |
| 4867 | Urok Doomhowl | 60 | 18,905 | 18,900 | -5 |
| 4903 | Warlord's Command | 60 | 15,355 | 15,350 | -5 |
| 5047 | Pip Quickwit, At Your Service! | 60 | 17,655 | 17,650 | -5 |
| 5160 | The Matron Protectorate | 60 | 17,655 | 17,650 | -5 |
| 5261 | Eagan Peltskinner | 2 | 85 | 90 | +5 |
| 5441 | Lazy Peons | 4 | 445 | 450 | +5 |
| 5481 | Gordo's Task | 5 | 225 | 230 | +5 |
| 5518 | The Gordok Ogre Suit | 60 | 17,655 | 17,650 | -5 |
| 5525 | Free Knot! | 60 | 17,655 | 17,650 | -5 |
| 5621 | Garments of the Moon | 4 | 335 | 340 | +5 |
| 5624 | Garments of the Light | 4 | 335 | 340 | +5 |
| 5625 | Garments of the Light | 4 | 335 | 340 | +5 |
| 5648 | Garments of Spirituality | 4 | 335 | 340 | +5 |
| 5650 | Garments of Darkness | 4 | 335 | 340 | +5 |
| 5727 | Hidden Enemies | 12 | 455 | 460 | +5 |
| 5729 | Hidden Enemies | 15 | 105 | 110 | +5 |
| 5923 | Heeding the Call | 10 | 85 | 90 | +5 |
| 5924 | Heeding the Call | 10 | 85 | 90 | +5 |
| 5925 | Heeding the Call | 10 | 85 | 90 | +5 |
| 5926 | Heeding the Call | 10 | 85 | 90 | +5 |
| 5927 | Heeding the Call | 10 | 85 | 90 | +5 |
| 5928 | Heeding the Call | 10 | 85 | 90 | +5 |
| 5931 | Back to Darnassus | 10 | 85 | 90 | +5 |
| 5932 | Back to Thunder Bluff | 10 | 85 | 90 | +5 |
| 6065 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6066 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6067 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6068 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6069 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6070 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6071 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6073 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6074 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6075 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6076 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6394 | Thazz'ril's Pick | 4 | 445 | 450 | +5 |
| 6541 | Report to Kadrak | 19 | 145 | 150 | +5 |
| 6542 | Report to Kadrak | 19 | 145 | 150 | +5 |
| 6562 | Trouble in the Deeps | 22 | 435 | 440 | +5 |
| 6627 | Test of Lore | 30 | 245 | 250 | +5 |
| 6628 | Test of Lore | 30 | 245 | 250 | +5 |
| 6721 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 6722 | The Hunter's Path | 10 | 85 | 90 | +5 |
| 7064 | Corruption of Earth and Seed | 51 | 11,895 | 11,900 | +5 |
| 7065 | Corruption of Earth and Seed | 51 | 11,895 | 11,900 | +5 |
| 7066 | Seed of Life | 51 | 11,895 | 11,900 | +5 |
| 9260 | Investigate the Scourge of Stormwind | 6 | 405 | 410 | +5 |
| 79364 | Eyes on the Sky | 33 | 265 | 270 | +5 |
| 79980 | Scramble | 24 | 195 | 200 | +5 |
| 84330 | A Wee Bit O' Necromancy | 59 | 16,905 | 16,900 | -5 |
| 90902 | Rediscovering the Light | 2 | 85 | 90 | +5 |
| 91732 | Good Steel | 7 | 315 | 320 | +5 |
| 91741 | Nibbled-On Book | 2 | 85 | 90 | +5 |
| 91745 | Mining Consultant | 3 | 25 | 30 | +5 |
| 91752 | The Big Picture | 3 | 315 | 320 | +5 |
| 91758 | Follow That Kobold! | 4 | 35 | 40 | +5 |
| 91772 | Shhh! We're Hunting Kobolds | 4 | 355 | 360 | +5 |
| 91858 | Diplomatic Incident | 22 | 435 | 440 | +5 |
| 91859 | A Curious Pair | 22 | 435 | 440 | +5 |
| 91860 | A Grim Fate | 22 | 435 | 440 | +5 |
| 91861 | Into Fenris Keep | 22 | 435 | 440 | +5 |
| 92124 | Book Inventory | 2 | 15 | 20 | +5 |
| 92459 | Friend of the Kirin Tor | 33 | 265 | 270 | +5 |
| 92463 | The Cirrusfly Queen | 3 | 315 | 320 | +5 |
| 92464 | Elemental Unrest | 3 | 25 | 30 | +5 |
| 92468 | Call of Earth | 4 | 355 | 360 | +5 |
| 92469 | Return to Rorian | 4 | 35 | 40 | +5 |
| 92471 | Aetheen of the Gales | 4 | 35 | 40 | +5 |
| 92472 | The Next Step | 5 | 225 | 230 | +5 |
| 92473 | Aggressive Encroachment | 4 | 355 | 360 | +5 |
| 92474 | Falling With Style | 2 | 85 | 90 | +5 |
| 92481 | A Student of the Arcane | 2 | 85 | 90 | +5 |
| 92482 | The Way of the Hunter | 2 | 85 | 90 | +5 |
| 92483 | At Home in the Shadows | 2 | 85 | 90 | +5 |
| 92484 | Embracing the Elements | 2 | 85 | 90 | +5 |
| 92485 | A Student of Nature | 2 | 85 | 90 | +5 |
| 92514 | Welcome to Shen'dar Village | 6 | 135 | 140 | +5 |
| 92517 | The Criminal Element | 7 | 475 | 480 | +5 |
| 92532 | The Warrior's Path | 2 | 85 | 90 | +5 |
| 92553 | Restocking the Larders | 6 | 405 | 410 | +5 |
| 92579 | To Valanaar | 8 | 175 | 180 | +5 |
| 92595 | The Windshapers | 6 | 135 | 140 | +5 |
| 92596 | The High Order | 6 | 135 | 140 | +5 |
| 92646 | Confront Lorthuna | 12 | 455 | 460 | +5 |
| 92693 | Standing Our Ground | 9 | 195 | 200 | +5 |
| 92698 | What Is My Purpose? | 9 | 195 | 200 | +5 |
| 92742 | Testing the Wells | 12 | 455 | 460 | +5 |
| 92744 | Murloc Gills | 12 | 455 | 460 | +5 |
| 92750 | Detonation at a Distance | 16 | 115 | 120 | +5 |
| 92751 | Detonation at a Distance | 16 | 115 | 120 | +5 |
| 92819 | Destruction in Deadmines | 18 | 135 | 140 | +5 |
| 92841 | Valley of Bones | 40 | 315 | 320 | +5 |
| 92860 | In Service of Zephras | 12 | 225 | 230 | +5 |
| 93034 | Valley of Bones | 38 | 285 | 290 | +5 |
| 93065 | Prepare for Battle | 12 | 455 | 460 | +5 |
| 93090 | What Comes Next | 13 | 455 | 460 | +5 |
| 93319 | Pilfered Windstones | 7 | 475 | 480 | +5 |
| 93461 | Welcome to Shen'dar Village | 6 | 135 | 140 | +5 |
| 93552 | Harvesting Windstones | 4 | 355 | 360 | +5 |
| 93835 | Confront Lorthuna | 12 | 455 | 460 | +5 |
| 93836 | The Fate of Zephras | 12 | 455 | 460 | +5 |
| 93951 | A Little Beauty | 7 | 475 | 480 | +5 |
| 94375 | Call of Earth | 4 | 445 | 450 | +5 |
| 94411 | Meddlesome Mages | 6 | 405 | 410 | +5 |
| 94414 | The Anchors of Zephras | 2 | 85 | 90 | +5 |
| 94427 | A Lesson in Divinity | 12 | 225 | 230 | +5 |
| 94435 | A Lesson in Divinity | 12 | 225 | 230 | +5 |
| 94441 | A Lesson in Divinity | 12 | 225 | 230 | +5 |
| 94485 | Tears of the Lady | 12 | 225 | 230 | +5 |
| 94491 | The Fate of the Den | 12 | 455 | 460 | +5 |
| 94495 | Call of Water | 22 | 435 | 440 | +5 |
| 94503 | Call of Water | 23 | 185 | 190 | +5 |
| 94613 | My Kingdom for a Horse | 38 | 285 | 290 | +5 |
| 94727 | Digging for Answers | 40 | 315 | 320 | +5 |
| 94841 | Lost Shipping Crate | 38 | 285 | 290 | +5 |
| 94886 | The Western Front | 44 | 375 | 380 | +5 |
| 94895 | Lost Shipping Crate | 38 | 285 | 290 | +5 |
| 94929 | Deliver the Second Shipment | 38 | 285 | 290 | +5 |
| 94930 | Lost Shipping Crate | 38 | 285 | 290 | +5 |
| 95034 | The Debt | 24 | 195 | 200 | +5 |
| 95141 | Report to Rog'mar | 38 | 285 | 290 | +5 |
| 95143 | Finding Tan'jani | 38 | 285 | 290 | +5 |
| 95144 | Overseas Delivery | 38 | 285 | 290 | +5 |
| 95147 | The Lost Scout | 37 | 285 | 290 | +5 |
| 95148 | Southern Watch Gnoll Report | 37 | 285 | 290 | +5 |
| 95161 | Remember That I Love You | 22 | 175 | 180 | +5 |
| 95213 | Stolen Blasting Powder | 10 | 85 | 90 | +5 |
| 95260 | Terrors From the Deep | 42 | 345 | 350 | +5 |
| 95294 | Smuggler's Bargain | 42 | 345 | 350 | +5 |
| 95295 | I Know a Guy | 40 | 315 | 320 | +5 |
| 95296 | Shipping and Handling | 40 | 315 | 320 | +5 |
| 95312 | Coming to Collect | 40 | 315 | 320 | +5 |
| 95315 | The Riverglades Report | 38 | 285 | 290 | +5 |
| 95329 | Out in the Field | 38 | 285 | 290 | +5 |
| 95330 | Love Thy Neighbor | 37 | 285 | 290 | +5 |
| 95383 | Shipping and Handling | 40 | 315 | 320 | +5 |
| 95417 | The Purple Ones | 40 | 315 | 320 | +5 |
| 95418 | Spread the Word | 40 | 315 | 320 | +5 |
| 95420 | Land of Giants | 40 | 315 | 320 | +5 |
| 95495 | The Hermit Tanner | 18 | 135 | 140 | +5 |
| 95805 | Grace of An'she and Mu'sha | 4 | 355 | 360 | +5 |
| 95884 | The Offering Stone | 23 | 185 | 190 | +5 |
| 95924 | Panic at the Digsite | 60 | 17,655 | 17,650 | -5 |
| 95925 | Mapping the Way Forward | 60 | 17,655 | 17,650 | -5 |
| 95926 | The Dark Crystal | 60 | 17,655 | 17,650 | -5 |
| 95928 | Crystalline Elements | 60 | 17,655 | 17,650 | -5 |
| 95957 | Drink Up! | 38 | 285 | 290 | +5 |
| 95961 | Stepped Out | 38 | 285 | 290 | +5 |
| 95998 | The Great Outdoors | 6 | 405 | 410 | +5 |
| 96083 | Clerical Quarantine | 40 | 315 | 320 | +5 |
| 96101 | The Great Outdoors | 6 | 405 | 410 | +5 |
| 96130 | Chakuyak | 5 | 335 | 340 | +5 |
| 96604 | The Great Outdoors | 6 | 405 | 410 | +5 |
| 96605 | The Great Outdoors | 6 | 405 | 410 | +5 |
| 96606 | The Great Outdoors | 6 | 405 | 410 | +5 |
| 96607 | The Great Outdoors | 6 | 405 | 410 | +5 |
| 96608 | The Great Outdoors | 6 | 405 | 410 | +5 |
| 96627 | The Adventurer | 6 | 405 | 410 | +5 |
| 96628 | The Adventurer | 6 | 405 | 410 | +5 |
| 96630 | The Adventurer | 6 | 405 | 410 | +5 |
| 96638 | The Adventurer | 6 | 405 | 410 | +5 |
| 96652 | The Adventurer | 6 | 405 | 410 | +5 |
| 96656 | The Adventurer | 6 | 405 | 410 | +5 |
| 96659 | The Adventurer | 6 | 405 | 410 | +5 |
| 96776 | An'she's Radiance | 51 | 11,895 | 11,900 | +5 |
| 96822 | For Honor | 7 | 475 | 480 | +5 |
| 96895 | The Argent Emissary | 12 | 455 | 460 | +5 |
| 96899 | Bandarion Keep | 12 | 455 | 460 | +5 |
| 97049 | Essence of Seeping Slimes | 60 | 17,655 | 17,650 | -5 |
| 97197 | Fragment of the Firelands | 55 | 14,805 | 14,800 | -5 |
| 97242 | Yelmak's Medley | 15 | 105 | 110 | +5 |
| 97246 | Meal Appeal | 15 | 105 | 110 | +5 |
| 97249 | Favorite Food | 15 | 105 | 110 | +5 |
| 97263 | Your Package Has Arrived | 2 | 45 | 50 | +5 |
| 97277 | Grund and Gozwin | 6 | 405 | 410 | +5 |
| 97287 | Shrewd Negotiations | 33 | 265 | 270 | +5 |
| 98021 | Journey to Sentinel Hill | 13 | 455 | 460 | +5 |
| 98024 | Journey to the Crossroads | 13 | 455 | 460 | +5 |
| 98219 | The Shamed Lieutenant | 30 | 245 | 250 | +5 |
| 98230 | This Land Was Their Land | 29 | 235 | 240 | +5 |
| 98362 | To Thunder Bluff | 20 | 155 | 160 | +5 |
| 98389 | A Light in the Darkness | 4 | 355 | 360 | +5 |
| 98391 | The Sisterhood of Elune | 10 | 85 | 90 | +5 |
| 98397 | To Darnassus | 20 | 155 | 160 | +5 |
| 98435 | Thunderhorn's Report | 10 | 85 | 90 | +5 |
| 98459 | A Lack of Virtue | 21 | 165 | 170 | +5 |
| 98461 | Unrequited Love | 21 | 165 | 170 | +5 |
| 98463 | Talk of the Town | 33 | 265 | 270 | +5 |
| 98911 | Darkspear's Standard Care Package | 49 | 455 | 460 | +5 |
| 99073 | Easing Suffering | 10 | 85 | 90 | +5 |
| 99127 | A Net Disaster | 7 | 475 | 480 | +5 |
| 99129 | A Man About a Murloc | 7 | 65 | 70 | +5 |
| 99131 | Baited for Success | 7 | 65 | 70 | +5 |
| 99134 | Discipline | 6 | 405 | 410 | +5 |
| 99141 | Patience | 6 | 405 | 410 | +5 |
| 99143 | Bottles and Baubles | 7 | 475 | 480 | +5 |
| 99260 | Fillion's Mission | 10 | 85 | 90 | +5 |
| 7488 | Lethtendris's Web | 57 | 20,196 | 20,200 | +4 |
| 7489 | Lethtendris's Web | 57 | 20,196 | 20,200 | +4 |
| 95776 | The Only Good Brinescale... | 38 | 9,496 | 9,500 | +4 |
| 3523 | Scourge of the Downs | 37 | 677 | 680 | +3 |
| 1487 | Deviate Eradication | 21 | 3,998 | 4,000 | +2 |
| 4123 | The Heart of the Mountain | 55 | 10,452 | 10,450 | -2 |
| 4768 | The Darkstone Tablet | 60 | 22,202 | 22,200 | -2 |
| 5522 | Leonid Barthalomew | 60 | 9,652 | 9,650 | -2 |
| 5526 | Shards of the Felvine | 60 | 22,202 | 22,200 | -2 |
| 6502 | Drakefire Amulet | 60 | 22,202 | 22,200 | -2 |
| 7703 | Unfinished Gordok Business | 60 | 22,202 | 22,200 | -2 |
| 2398 | The Lost Dwarves | 40 | 551 | 550 | -1 |

## No-XP quests the guide keeps for their chain (16)

They give no XP but a planned quest needs them first. The router plans them for what they open, valued at half of the follow-ups' XP.

| Quest | Name | Level | XP before | Planned now | Opens |
|---:|---|---:|---:|---|---|
| 657 | Hints of a New Plague? | 36 | 1,600 | A | 660 Hints of a New Plague? (2,850) |
| 734 | This Is Going to Be Hard | 42 | 2,150 | H A | 777 This Is Going to Be Hard (0) |
| 777 | This Is Going to Be Hard | 42 | 2,150 | H A | 778 This Is Going to Be Hard (4,850) |
| 1422 | Threat From the Sea | 45 | 2,500 | H | 1426 Threat From the Sea (4,450) |
| 1779 | The Tome of Divinity | 13 | 800 | A | 1783 The Tome of Divinity (680) |
| 1781 | The Tome of Divinity | 13 | 800 | A | 1786 The Tome of Divinity (680) |
| 2379 | Zando'zan | 16 | 1,450 | H | 2382 Wrenix of Ratchet (120) |
| 2607 | The Touch of Zanzil | 20 | 1,600 | A | 2608 The Touch of Zanzil (160) |
| 2951 | The Sparklematic 5200! | 30 | 3,780 | H A | 2952 The Sparklematic 5200! (2,450) |
| 6383 | The Ashenvale Hunt | 20 | 1,850 | H | 2 Sharptalon's Claw (2,450), 23 Ursangous's Paw (1,950), 24 Shadumbra's Head (2,200) |
| 7601 | What Niby Commands | 50 | 3,950 | H A | 7602 Flawless Fel Essence (5,650) |
| 7785 | Examine the Vessel | 60 | 10,550 | H A | 7786 Thunderaan the Windseeker (9,950) |
| 8303 | Anachronos | 60 | 10,550 | H A | 8305 Long Forgotten Memories (6,600) |
| 78090 | A Second Opinion | 30 | 2,000 | A | 78091 Earning Your Salt (2,450) |
| 93680 | Key to the City | 33 | 2,650 | H | 545 Dalaran Patrols (2,050) |
| 97074 | Learning to Ride | 40 | 3,600 | A | 95511 Your First Feline Friend (1,550) |

## Level changes on quests that give XP (5)

The level decides when the XP starts to shrink (80% six levels above the quest, 60% at seven, 50% from eight). The XP itself is the same. Only the first two change anything: a player below 60 gets the full XP of a level-60 or level-61 quest either way.

| Quest | Name | XP | Level before | Level now | Full XP up to player level, before | Now |
|---:|---|---:|---:|---:|---:|---:|
| 2741 | The Super Egg-O-Matic | 4,200 | 60 | 47 | 59 | 52 |
| 7541 | Service to the Horde | 1,550 | 45 | 40 | 50 | 45 |
| 8053 | Paragons of Power: The Freethinker's Armguards | 6,600 | 61 | 60 | 59 | 59 |
| 8054 | Paragons of Power: The Freethinker's Belt | 6,600 | 61 | 60 | 59 | 59 |
| 8055 | Paragons of Power: The Freethinker's Breastplate | 6,600 | 61 | 60 | 59 | 59 |

## Quests never planned that now give no XP (593)

The guide left these out before and still does (repeatable, profession, event or removed quests, quests of dungeons it does not run, quests whose giver or turn-in it cannot place on the map), so the change does not touch a route.

| Quest | Name | Level | XP before | From |
|---:|---|---:|---:|---|
| 5519 | The Gordok Ogre Suit | 60 | 15,200 | estimate |
| 5582 | Healthy Dragon Scale | 58 | 14,725 | estimate |
| 5122 | The Medallion of Faith | 60 | 13,020 | estimate |
| 6642 | Favor Amongst the Brotherhood, Dark Iron Ore | 60 | 10,550 | estimate |
| 6643 | Favor Amongst the Brotherhood, Fiery Core | 60 | 10,550 | estimate |
| 6644 | Favor Amongst the Brotherhood, Lava Core | 60 | 10,550 | estimate |
| 6645 | Favor Amongst the Brotherhood, Core Leather | 60 | 10,550 | estimate |
| 7493 | The Journey Has Just Begun | 60 | 10,550 | estimate |
| 7497 | The Journey Has Just Begun | 60 | 10,550 | estimate |
| 7666 | Again Into the Great Ossuary | 60 | 10,550 | estimate |
| 8184 | Presence of Might | 60 | 10,550 | estimate |
| 8185 | Syncretist's Sigil | 60 | 10,550 | estimate |
| 8186 | Death's Embrace | 60 | 10,550 | estimate |
| 8187 | Falcon's Call | 60 | 10,550 | estimate |
| 8188 | Vodouisant's Vigilant Embrace | 60 | 10,550 | estimate |
| 8189 | Presence of Sight | 60 | 10,550 | estimate |
| 8190 | Hoodoo Hex | 60 | 10,550 | estimate |
| 8191 | Prophetic Aura | 60 | 10,550 | estimate |
| 8192 | Animist's Caress | 60 | 10,550 | estimate |
| 8196 | Essence Mangoes | 60 | 10,550 | estimate |
| 8243 | Zanza's Potent Potables | 60 | 10,550 | estimate |
| 8246 | Signets of the Zandalar | 60 | 10,550 | estimate |
| 8342 | Twilight Ring of Lordship | 60 | 10,550 | estimate |
| 8363 | Abyssal Signets | 60 | 10,550 | estimate |
| 8507 | Field Duty | 60 | 10,550 | estimate |
| 8508 | Field Duty Papers | 60 | 10,550 | estimate |
| 8731 | Field Duty | 60 | 10,550 | estimate |
| 8732 | Field Duty Papers | 60 | 10,550 | estimate |
| 8764 | The Changing of Paths - Protector No More | 60 | 10,550 | estimate |
| 8765 | The Changing of Paths - Invoker No More | 60 | 10,550 | estimate |
| 8766 | The Changing of Paths - Conqueror No More | 60 | 10,550 | estimate |
| 9034 | Dreadnaught Breastplate | 60 | 10,550 | estimate |
| 9036 | Dreadnaught Legplates | 60 | 10,550 | estimate |
| 9037 | Dreadnaught Helmet | 60 | 10,550 | estimate |
| 9038 | Dreadnaught Pauldrons | 60 | 10,550 | estimate |
| 9039 | Dreadnaught Sabatons | 60 | 10,550 | estimate |
| 9040 | Dreadnaught Gauntlets | 60 | 10,550 | estimate |
| 9041 | Dreadnaught Waistguard | 60 | 10,550 | estimate |
| 9042 | Dreadnaught Bracers | 60 | 10,550 | estimate |
| 9043 | Redemption Tunic | 60 | 10,550 | estimate |
| 9044 | Redemption Legguards | 60 | 10,550 | estimate |
| 9045 | Redemption Headpiece | 60 | 10,550 | estimate |
| 9046 | Redemption Spaulders | 60 | 10,550 | estimate |
| 9047 | Redemption Boots | 60 | 10,550 | estimate |
| 9048 | Redemption Handguards | 60 | 10,550 | estimate |
| 9049 | Redemption Girdle | 60 | 10,550 | estimate |
| 9050 | Redemption Wristguards | 60 | 10,550 | estimate |
| 9054 | Cryptstalker Tunic | 60 | 10,550 | estimate |
| 9055 | Cryptstalker Legguards | 60 | 10,550 | estimate |
| 9056 | Cryptstalker Headpiece | 60 | 10,550 | estimate |
| 9057 | Cryptstalker Spaulders | 60 | 10,550 | estimate |
| 9058 | Cryptstalker Boots | 60 | 10,550 | estimate |
| 9059 | Cryptstalker Handguards | 60 | 10,550 | estimate |
| 9060 | Cryptstalker Girdle | 60 | 10,550 | estimate |
| 9061 | Cryptstalker Wristguards | 60 | 10,550 | estimate |
| 9068 | Earthshatter Tunic | 60 | 10,550 | estimate |
| 9069 | Earthshatter Legguards | 60 | 10,550 | estimate |
| 9070 | Earthshatter Headpiece | 60 | 10,550 | estimate |
| 9071 | Earthshatter Spaulders | 60 | 10,550 | estimate |
| 9072 | Earthshatter Boots | 60 | 10,550 | estimate |
| 9073 | Earthshatter Handguards | 60 | 10,550 | estimate |
| 9074 | Earthshatter Girdle | 60 | 10,550 | estimate |
| 9075 | Earthshatter Wristguards | 60 | 10,550 | estimate |
| 9077 | Bonescythe Breastplate | 60 | 10,550 | estimate |
| 9078 | Bonescythe Legplates | 60 | 10,550 | estimate |
| 9079 | Bonescythe Helmet | 60 | 10,550 | estimate |
| 9080 | Bonescythe Pauldrons | 60 | 10,550 | estimate |
| 9081 | Bonescythe Sabatons | 60 | 10,550 | estimate |
| 9082 | Bonescythe Gauntlets | 60 | 10,550 | estimate |
| 9083 | Bonescythe Waistguard | 60 | 10,550 | estimate |
| 9084 | Bonescythe Bracers | 60 | 10,550 | estimate |
| 9086 | Dreamwalker Tunic | 60 | 10,550 | estimate |
| 9087 | Dreamwalker Legguards | 60 | 10,550 | estimate |
| 9088 | Dreamwalker Headpiece | 60 | 10,550 | estimate |
| 9089 | Dreamwalker Spaulders | 60 | 10,550 | estimate |
| 9090 | Dreamwalker Boots | 60 | 10,550 | estimate |
| 9091 | Dreamwalker Handguards | 60 | 10,550 | estimate |
| 9092 | Dreamwalker Girdle | 60 | 10,550 | estimate |
| 9093 | Dreamwalker Wristguards | 60 | 10,550 | estimate |
| 9095 | Frostfire Robe | 60 | 10,550 | estimate |
| 9096 | Frostfire Leggings | 60 | 10,550 | estimate |
| 9097 | Frostfire Circlet | 60 | 10,550 | estimate |
| 9098 | Frostfire Shoulderpads | 60 | 10,550 | estimate |
| 9099 | Frostfire Sandals | 60 | 10,550 | estimate |
| 9100 | Frostfire Gloves | 60 | 10,550 | estimate |
| 9101 | Frostfire Belt | 60 | 10,550 | estimate |
| 9102 | Frostfire Bindings | 60 | 10,550 | estimate |
| 9103 | Plagueheart Robe | 60 | 10,550 | estimate |
| 9104 | Plagueheart Leggings | 60 | 10,550 | estimate |
| 9105 | Plagueheart Circlet | 60 | 10,550 | estimate |
| 9106 | Plagueheart Shoulderpads | 60 | 10,550 | estimate |
| 9107 | Plagueheart Sandals | 60 | 10,550 | estimate |
| 9108 | Plagueheart Gloves | 60 | 10,550 | estimate |
| 9109 | Plagueheart Belt | 60 | 10,550 | estimate |
| 9110 | Plagueheart Bindings | 60 | 10,550 | estimate |
| 9111 | Robe of Faith | 60 | 10,550 | estimate |
| 9112 | Leggings of Faith | 60 | 10,550 | estimate |
| 9113 | Circlet of Faith | 60 | 10,550 | estimate |
| 9114 | Shoulderpads of Faith | 60 | 10,550 | estimate |
| 9115 | Sandals of Faith | 60 | 10,550 | estimate |
| 9116 | Gloves of Faith | 60 | 10,550 | estimate |
| 9117 | Belt of Faith | 60 | 10,550 | estimate |
| 9118 | Bindings of Faith | 60 | 10,550 | estimate |
| 9208 | The Savage Guard - Arcanum of Protection | 60 | 10,550 | estimate |
| 9209 | The Savage Guard - Arcanum of Rapidity | 60 | 10,550 | estimate |
| 9210 | The Savage Guard - Arcanum of Focus | 60 | 10,550 | estimate |
| 9211 | The Ice Guard | 60 | 10,550 | estimate |
| 9213 | The Shadow Guard | 60 | 10,550 | estimate |
| 9233 | Omarion's Handbook | 60 | 10,550 | estimate |
| 9338 | Allegiance to Cenarion Circle | 60 | 10,550 | estimate |
| 96913 | Field of Honor: Week 2 | 60 | 10,550 | estimate |
| 96914 | Field of Honor: Week 3 | 60 | 10,550 | estimate |
| 96915 | Field of Honor: Week 4 | 60 | 10,550 | estimate |
| 1193 | A Broken Trap | 60 | 10,331 | estimate |
| 92067 | Feeding Time! | 55 | 8,800 | estimate |
| 4463 | Libram of Rumination | 55 | 6,600 | estimate |
| 4482 | Libram of Tenacity | 55 | 6,600 | estimate |
| 4483 | Libram of Resilience | 55 | 6,600 | estimate |
| 4806 | Frostmaul E'ko | 60 | 6,600 | estimate |
| 5063 | Cap of the Scarlet Savant | 60 | 6,600 | estimate |
| 5067 | Leggings of Arcana | 60 | 6,600 | estimate |
| 5981 | Rampaging Giants | 60 | 6,600 | estimate |
| 8319 | Encrypted Twilight Texts | 60 | 6,600 | estimate |
| 8324 | Still Believing | 59 | 6,600 | estimate |
| 8333 | Medallion of Station | 60 | 6,600 | Classic XP |
| 8362 | Abyssal Crests | 60 | 6,600 | estimate |
| 9094 | Argent Dawn Gloves | 60 | 6,600 | estimate |
| 9125 | Crypt Fiend Parts | 60 | 6,600 | estimate |
| 9165 | Writ of Safe Passage | 60 | 6,600 | estimate |
| 9234 | Icebane Gauntlets | 60 | 6,600 | estimate |
| 9235 | Icebane Bracers | 60 | 6,600 | estimate |
| 9236 | Icebane Breastplate | 60 | 6,600 | estimate |
| 9237 | Glacial Cloak | 60 | 6,600 | estimate |
| 9238 | Glacial Wrists | 60 | 6,600 | estimate |
| 9239 | Glacial Gloves | 60 | 6,600 | estimate |
| 9240 | Glacial Vest | 60 | 6,600 | estimate |
| 9241 | Polar Bracers | 60 | 6,600 | estimate |
| 9242 | Polar Gloves | 60 | 6,600 | estimate |
| 9243 | Polar Tunic | 60 | 6,600 | estimate |
| 9244 | Icy Scale Bracers | 60 | 6,600 | estimate |
| 9245 | Icy Scale Gauntlets | 60 | 6,600 | estimate |
| 9246 | Icy Scale Breastplate | 60 | 6,600 | estimate |
| 9317 | Consecrated Sharpening Stones | 60 | 6,600 | estimate |
| 9318 | Blessed Wizard Oil | 60 | 6,600 | estimate |
| 9320 | Major Mana Potion | 60 | 6,600 | estimate |
| 9321 | Major Healing Potion | 60 | 6,600 | estimate |
| 9333 | Argent Dawn Gloves | 60 | 6,600 | estimate |
| 9334 | Blessed Wizard Oil | 60 | 6,600 | estimate |
| 9335 | Consecrated Sharpening Stones | 60 | 6,600 | estimate |
| 9336 | Major Healing Potion | 60 | 6,600 | estimate |
| 9337 | Major Mana Potion | 60 | 6,600 | estimate |
| 9341 | Tabard of the Argent Dawn | 60 | 6,600 | estimate |
| 9343 | Tabard of the Argent Dawn | 60 | 6,600 | estimate |
| 4804 | Chillwind E'ko | 60 | 6,400 | estimate |
| 4970 | Frostsaber Provisions | 60 | 6,400 | estimate |
| 4803 | Shardtooth E'ko | 60 | 6,200 | estimate |
| 4805 | Ice Thistle E'ko | 60 | 6,200 | estimate |
| 5201 | Winterfall Intrusion | 60 | 6,200 | estimate |
| 8798 | A Yeti of Your Own | 60 | 6,200 | estimate |
| 9142 | Craftsman's Writ | 60 | 6,200 | estimate |
| 9178 | Craftsman's Writ - Dense Weightstone | 60 | 6,200 | estimate |
| 9179 | Craftsman's Writ - Imperial Plate Chest | 60 | 6,200 | estimate |
| 9181 | Craftsman's Writ - Volcanic Hammer | 60 | 6,200 | estimate |
| 9182 | Craftsman's Writ - Huge Thorium Battleaxe | 60 | 6,200 | estimate |
| 9183 | Craftsman's Writ - Radiant Circlet | 60 | 6,200 | estimate |
| 9184 | Craftsman's Writ - Wicked Leather Headband | 60 | 6,200 | estimate |
| 9186 | Craftsman's Writ - Wicked Leather Belt | 60 | 6,200 | estimate |
| 9187 | Craftsman's Writ - Runic Leather Pants | 60 | 6,200 | estimate |
| 9188 | Craftsman's Writ - Brightcloth Pants | 60 | 6,200 | estimate |
| 9190 | Craftsman's Writ - Runecloth Boots | 60 | 6,200 | estimate |
| 9191 | Craftsman's Writ - Runecloth Bag | 60 | 6,200 | estimate |
| 9194 | Craftsman's Writ - Runecloth Robe | 60 | 6,200 | estimate |
| 9195 | Craftsman's Writ - Goblin Sapper Charge | 60 | 6,200 | estimate |
| 9196 | Craftsman's Writ - Thorium Grenade | 60 | 6,200 | estimate |
| 9197 | Craftsman's Writ - Gnomish Battle Chicken | 60 | 6,200 | estimate |
| 9198 | Craftsman's Writ - Thorium Tube | 60 | 6,200 | estimate |
| 9203 | Craftsman's Writ - Flask of Petrification | 60 | 6,200 | estimate |
| 9204 | Craftsman's Writ - Stonescale Eel | 60 | 6,200 | estimate |
| 9205 | Craftsman's Writ - Plated Armorfish | 60 | 6,200 | estimate |
| 9206 | Craftsman's Writ - Lightning Eel | 60 | 6,200 | estimate |
| 9221 | Superior Armaments of Battle - Friend of the Dawn | 60 | 6,200 | estimate |
| 9222 | Epic Armaments of Battle - Friend of the Dawn | 60 | 6,200 | estimate |
| 9223 | Superior Armaments of Battle - Honored Amongst the Dawn | 60 | 6,200 | estimate |
| 9224 | Epic Armaments of Battle - Honored Amongst the Dawn | 60 | 6,200 | estimate |
| 9225 | Epic Armaments of Battle - Revered Amongst the Dawn | 60 | 6,200 | estimate |
| 9226 | Superior Armaments of Battle - Revered Amongst the Dawn | 60 | 6,200 | estimate |
| 9227 | Superior Armaments of Battle - Exalted Amongst the Dawn | 60 | 6,200 | estimate |
| 9228 | Epic Armaments of Battle - Exalted Amongst the Dawn | 60 | 6,200 | estimate |
| 94265 | Craftsman's Writ: Goblin Rocket Fuel | 60 | 6,200 | estimate |
| 5892 | Irondeep Supplies | 55 | 5,450 | estimate |
| 5893 | Coldtooth Supplies | 55 | 5,450 | estimate |
| 6846 | Begin the Attack! | 60 | 5,450 | estimate |
| 6982 | Coldtooth Supplies | 55 | 5,450 | estimate |
| 6985 | Irondeep Supplies | 55 | 5,450 | estimate |
| 7001 | Empty Stables | 60 | 5,450 | estimate |
| 4481 | Libram of Constitution | 55 | 5,100 | estimate |
| 4484 | Libram of Voracity | 55 | 5,100 | estimate |
| 4561 | Testing for Impurities - Un'Goro Crater | 52 | 5,100 | estimate |
| 4661 | Testing for Corruption - Felwood | 52 | 5,100 | estimate |
| 9127 | Bone Fragments | 60 | 5,100 | estimate |
| 94399 | Ravasaur Provisions | 60 | 5,100 | estimate |
| 2582 | Rage of Ages | 50 | 4,900 | estimate |
| 2584 | Spirit of the Boar | 50 | 4,900 | estimate |
| 2586 | Salt of the Scorpok | 50 | 4,900 | estimate |
| 4108 | Salve via Hunting | 55 | 4,900 | estimate |
| 4109 | Salve via Mining | 55 | 4,900 | estimate |
| 4110 | Salve via Gathering | 55 | 4,900 | estimate |
| 4111 | Salve via Skinning | 55 | 4,900 | estimate |
| 4112 | Salve via Disenchanting | 55 | 4,900 | estimate |
| 5150 | Dadanga is Hungry! | 55 | 4,900 | estimate |
| 7002 | Ram Hide Harnesses | 60 | 4,900 | estimate |
| 7026 | Ram Riding Harnesses | 60 | 4,900 | estimate |
| 7027 | Empty Stables | 60 | 4,900 | estimate |
| 9202 | Craftsman's Writ - Major Healing Potion | 60 | 4,900 | estimate |
| 96602 | More Unstable Magic | 58 | 4,900 | estimate |
| 4041 | The Videre Elixir | 52 | 4,700 | estimate |
| 4381 | Crystal Restore | 53 | 4,700 | estimate |
| 4382 | Crystal Force | 53 | 4,700 | estimate |
| 4383 | Crystal Ward | 53 | 4,700 | estimate |
| 4384 | Crystal Yield | 53 | 4,700 | estimate |
| 4385 | Crystal Charge | 53 | 4,700 | estimate |
| 4386 | Crystal Spire | 53 | 4,700 | estimate |
| 9137 | Savage Fronds | 60 | 4,700 | estimate |
| 8394 | Claiming Arathi Basin | 49 | 4,550 | Classic XP |
| 8401 | Fight for Warsong Gulch | 49 | 4,550 | Classic XP |
| 8428 | Battle of Warsong Gulch | 49 | 4,550 | Classic XP |
| 8437 | Conquering Arathi Basin | 49 | 4,550 | Classic XP |
| 4801 | Frostsaber E'ko | 60 | 4,500 | estimate |
| 4807 | Wildkin E'ko | 60 | 4,500 | estimate |
| 6941 | Call of Air - Vipore's Fleet | 60 | 4,500 | estimate |
| 6942 | Call of Air - Slidore's Fleet | 60 | 4,500 | estimate |
| 9200 | Craftsman's Writ - Major Mana Potion | 60 | 4,500 | estimate |
| 2602 | Infallible Mind | 50 | 4,400 | estimate |
| 2604 | Spiritual Domination | 50 | 4,400 | estimate |
| 3421 | Return Trip | 55 | 4,400 | estimate |
| 3483 | Signal for Pickup | 52 | 4,400 | estimate |
| 3503 | Meeting with the Master | 55 | 4,400 | estimate |
| 9132 | Dark Iron Scraps | 60 | 4,400 | estimate |
| 9185 | Craftsman's Writ - Rugged Armor Kit | 60 | 4,400 | estimate |
| 94267 | Craftsman's Writ: Wildvine Potion | 60 | 4,400 | estimate |
| 94269 | Craftsman's Writ: Inlaid Mithril Cylinder | 60 | 4,400 | estimate |
| 4802 | Winterfall E'ko | 60 | 4,350 | estimate |
| 9129 | Core of Elements | 60 | 4,350 | estimate |
| 94340 | Craftsman's Writ: Truesilver Transformer | 60 | 4,350 | estimate |
| 4103 | Salve via Hunting | 55 | 4,200 | Classic XP |
| 4104 | Salve via Mining | 55 | 4,200 | Classic XP |
| 4105 | Salve via Gathering | 55 | 4,200 | Classic XP |
| 4106 | Salve via Skinning | 55 | 4,200 | Classic XP |
| 4107 | Salve via Disenchanting | 55 | 4,200 | Classic XP |
| 3375 | Replacement Phial | 42 | 4,112 | estimate |
| 4295 | Rocknot's Ale | 1 | 4,070 | estimate |
| 6741 | More Booty! | 60 | 3,950 | estimate |
| 6781 | More Armor Scraps | 60 | 3,950 | estimate |
| 6827 | Call of Air - Mulverick's Fleet | 60 | 3,950 | estimate |
| 6881 | Ivus the Forest Lord | 60 | 3,950 | estimate |
| 6943 | Call of Air - Ichman's Fleet | 60 | 3,950 | estimate |
| 7386 | Crystal Cluster | 60 | 3,950 | estimate |
| 7652 | A Blue Light Bargain | 60 | 3,950 | estimate |
| 7653 | Imperial Plate Belt | 60 | 3,950 | estimate |
| 7654 | Imperial Plate Boots | 60 | 3,950 | estimate |
| 7655 | Imperial Plate Bracer | 60 | 3,950 | estimate |
| 7656 | Imperial Plate Chest | 60 | 3,950 | estimate |
| 7657 | Imperial Plate Helm | 60 | 3,950 | estimate |
| 7658 | Imperial Plate Leggings | 60 | 3,950 | estimate |
| 7659 | Imperial Plate Shoulders | 60 | 3,950 | estimate |
| 7796 | Additional Runecloth | 60 | 3,950 | estimate |
| 7801 | Additional Runecloth | 60 | 3,950 | estimate |
| 7806 | Additional Runecloth | 60 | 3,950 | estimate |
| 7812 | Additional Runecloth | 60 | 3,950 | estimate |
| 7819 | Additional Runecloth | 60 | 3,950 | estimate |
| 7825 | Additional Runecloth | 60 | 3,950 | estimate |
| 7832 | Additional Runecloth | 60 | 3,950 | estimate |
| 7837 | Additional Runecloth | 60 | 3,950 | estimate |
| 8850 | Thirty Signets for War Supplies | 60 | 3,950 | estimate |
| 8855 | Thirty Signets for War Supplies | 60 | 3,950 | estimate |
| 98892 | Conflict at Darkspear Islands | 59 | 3,950 | estimate |
| 98900 | Darkspear Islands Clash | 59 | 3,950 | estimate |
| 99195 | Additional Runecloth | 60 | 3,950 | estimate |
| 99200 | Additional Runecloth | 60 | 3,950 | estimate |
| 2747 | An Extraordinary Egg | 60 | 3,900 | estimate |
| 2748 | A Fine Egg | 60 | 3,900 | estimate |
| 2749 | An Ordinary Egg | 60 | 3,900 | estimate |
| 2750 | A Bad Egg | 60 | 3,900 | estimate |
| 2882 | Cuergo's Gold | 45 | 3,900 | estimate |
| 8893 | The Super Egg-O-Matic | 47 | 3,900 | estimate |
| 2953 | More Sparklematic Action | 30 | 3,780 | estimate |
| 779 | Seal of the Earth | 50 | 3,600 | estimate |
| 795 | Seal of the Earth | 50 | 3,600 | estimate |
| 841 | Another Power Source? | 46 | 3,600 | estimate |
| 8849 | Twenty Signets for War Supplies | 49 | 3,600 | estimate |
| 8854 | Twenty Signets for War Supplies | 49 | 3,600 | estimate |
| 9266 | Making Amends | 60 | 3,600 | estimate |
| 98890 | Conflict at Darkspear Islands | 49 | 3,600 | estimate |
| 98898 | Darkspear Islands Clash | 49 | 3,600 | estimate |
| 99326 | Your First Horse | 40 | 3,600 | estimate |
| 5059 | Locked Away | 55 | 3,500 | estimate |
| 6646 | Favor Amongst the Brotherhood, Blood of the Mountain | 60 | 3,500 | estimate |
| 7342 | Arrows Are For Sissies | 60 | 3,500 | estimate |
| 8249 | Junkboxes Needed | 60 | 3,500 | estimate |
| 5068 | Breastplate of Bloodthirst | 60 | 3,400 | estimate |
| 7669 | Again Into the Great Ossuary | 60 | 3,400 | estimate |
| 3502 | One Draenei's Junk... | 55 | 3,150 | estimate |
| 94258 | Craftsman's Writ: Lesser Stoneshield Potion | 60 | 3,150 | estimate |
| 1714 | Essence of the Exile | 37 | 3,000 | estimate |
| 1192 | Indurium Ore | 42 | 2,800 | estimate |
| 6801 | Lokholar the Ice Lord | 60 | 2,800 | estimate |
| 6825 | Call of Air - Guse's Fleet | 60 | 2,800 | estimate |
| 6826 | Call of Air - Jeztor's Fleet | 60 | 2,800 | estimate |
| 7341 | A Fair Trade | 60 | 2,800 | estimate |
| 7385 | A Gallon of Blood | 60 | 2,800 | estimate |
| 8853 | Fifteen Signets for War Supplies | 39 | 2,650 | estimate |
| 98888 | Conflict at Darkspear Islands | 39 | 2,650 | estimate |
| 1191 | Zamek's Distraction | 41 | 2,550 | estimate |
| 5707 | <NYI> <TXT> Flirting With Darkness | 35 | 2,500 | estimate |
| 9201 | Craftsman's Writ - Greater Arcane Protection Potion | 60 | 2,450 | estimate |
| 1423 | The Lost Supplies | 40 | 2,350 | estimate |
| 8392 | Claiming Arathi Basin | 49 | 2,250 | Classic XP |
| 8406 | Fight for Warsong Gulch | 49 | 2,250 | Classic XP |
| 8433 | Battle of Warsong Gulch | 49 | 2,250 | Classic XP |
| 8441 | Conquering Arathi Basin | 49 | 2,250 | Classic XP |
| 98426 | REUSEME | 38 | 2,250 | estimate |
| 5421 | Fish in a Bucket | 25 | 2,050 | estimate |
| 4785 | Fine Gold Thread | 37 | 2,000 | estimate |
| 6581 | Warsong Saw Blades | 27 | 2,000 | estimate |
| 972 | Water Sapta | 20 | 1,850 | estimate |
| 1103 | Call of Water | 23 | 1,850 | estimate |
| 8852 | Ten Signets for War Supplies | 29 | 1,850 | estimate |
| 94233 | Craftsman's Writ: Practice Lock | 60 | 1,700 | estimate |
| 254 | Digging Through the Dirt | 35 | 1,600 | estimate |
| 349 | Stranglethorn Fever | 35 | 1,600 | estimate |
| 1559 | Flash Bomb Recipe | 37 | 1,600 | estimate |
| 1793 | The Tome of Valor | 20 | 1,600 | estimate |
| 1794 | The Tome of Valor | 20 | 1,600 | estimate |
| 3644 | Membership Card Renewal | 47 | 1,600 | estimate |
| 3645 | Membership Card Renewal | 47 | 1,600 | estimate |
| 3646 | Membership Card Renewal | 47 | 1,600 | estimate |
| 3647 | Membership Card Renewal | 47 | 1,600 | estimate |
| 8847 | Ten Signets for War Supplies | 29 | 1,600 | estimate |
| 8848 | Fifteen Signets for War Supplies | 39 | 1,600 | estimate |
| 9259 | Traitor to the Bloodsail | 60 | 1,600 | estimate |
| 92811 | Economic Warfare | 60 | 1,600 | estimate |
| 92812 | Economic Warfare | 60 | 1,600 | estimate |
| 94616 | Water Sapta | 20 | 1,600 | estimate |
| 98338 | REUSE ME | 33 | 1,600 | estimate |
| 98896 | Darkspear Islands Clash | 39 | 1,600 | estimate |
| 889 | Spirit of the Wind | 20 | 1,450 | estimate |
| 5042 | Agamaggan's Strength | 20 | 1,450 | estimate |
| 5043 | Agamaggan's Agility | 20 | 1,450 | estimate |
| 5044 | Wisdom of Agamaggan | 20 | 1,450 | estimate |
| 5045 | Rising Spirit | 20 | 1,450 | estimate |
| 5046 | Razorhide | 20 | 1,450 | estimate |
| 9267 | Mending Old Wounds | 60 | 1,350 | estimate |
| 6701 | Syndicate Emblems | 60 | 1,300 | estimate |
| 8514 | The Alliance Needs More Medium Leather! | 60 | 1,250 | estimate |
| 3567 | To the Top | 25 | 1,150 | estimate |
| 117 | Thunderbrew | 15 | 900 | estimate |
| 1641 | The Tome of Divinity | 12 | 800 | estimate |
| 1645 | The Tome of Divinity | 12 | 800 | estimate |
| 1789 | The Symbol of Life | 12 | 800 | estimate |
| 1790 | The Symbol of Life | 12 | 800 | estimate |
| 6545 | Warsong Runner Update | 19 | 800 | estimate |
| 6546 | Warsong Outrider Update | 25 | 800 | estimate |
| 6547 | Warsong Scout Update | 21 | 800 | estimate |
| 410 | The Dormant Shade | 10 | 700 | estimate |
| 431 | Candles of Beckoning | 10 | 700 | estimate |
| 1464 | Fire Sapta | 13 | 700 | estimate |
| 8846 | Five Signets for War Supplies | 19 | 700 | estimate |
| 8851 | Five Signets for War Supplies | 19 | 700 | estimate |
| 94473 | Fire Sapta | 13 | 700 | estimate |
| 94778 | Divine Grace | 10 | 700 | estimate |
| 1462 | Earth Sapta | 4 | 650 | estimate |
| 1463 | Earth Sapta | 4 | 650 | estimate |
| 94472 | Earth Sapta | 4 | 650 | estimate |
| 813 | Finding the Antidote | 9 | 400 | estimate |
| 93459 | More Al'Aketh Ears | 13 | 400 | estimate |
| 2881 | Troll Necklace Bounty | 45 | 390 | Classic XP |
| 1878 | Water Pouch Bounty | 44 | 375 | Classic XP |
| 926 | Flawed Power Stone | 14 | 300 | estimate |
| 8533 | The Horde Needs More Copper Bars! | 60 | 300 | estimate |
| 8543 | The Horde Needs More Tin Bars! | 60 | 300 | estimate |
| 8546 | The Horde Needs More Mithril Bars! | 60 | 300 | estimate |
| 8550 | The Horde Needs Peacebloom! | 60 | 300 | estimate |
| 8580 | The Horde Needs Firebloom! | 60 | 300 | estimate |
| 8581 | The Horde Needs More Firebloom! | 60 | 300 | estimate |
| 8582 | The Horde Needs Purple Lotus! | 60 | 300 | estimate |
| 8583 | The Horde Needs More Purple Lotus! | 60 | 300 | estimate |
| 8589 | The Horde Needs More Heavy Leather! | 60 | 300 | estimate |
| 8591 | The Horde Needs More Thick Leather! | 60 | 300 | estimate |
| 8601 | The Horde Needs More Rugged Leather! | 60 | 300 | estimate |
| 8605 | The Horde Needs More Wool Bandages! | 60 | 300 | estimate |
| 8608 | The Horde Needs More Mageweave Bandages! | 60 | 300 | estimate |
| 8610 | The Horde Needs More Runecloth Bandages! | 60 | 300 | estimate |
| 8612 | The Horde Needs More Lean Wolf Steaks! | 60 | 300 | estimate |
| 8614 | The Horde Needs More Spotted Yellowtail! | 60 | 300 | estimate |
| 8616 | The Horde Needs More Baked Salmon! | 60 | 300 | estimate |
| 8815 | One Commendation Signet | 60 | 300 | estimate |
| 8816 | One Commendation Signet | 60 | 300 | estimate |
| 8817 | One Commendation Signet | 60 | 300 | estimate |
| 8818 | One Commendation Signet | 60 | 300 | estimate |
| 8823 | Ten Commendation Signets | 60 | 300 | estimate |
| 8824 | Ten Commendation Signets | 60 | 300 | estimate |
| 8825 | Ten Commendation Signets | 60 | 300 | estimate |
| 8826 | Ten Commendation Signets | 60 | 300 | estimate |
| 8832 | One Commendation Signet | 60 | 300 | estimate |
| 8833 | Ten Commendation Signets | 60 | 300 | estimate |
| 8840 | One Commendation Signet | 60 | 300 | estimate |
| 8841 | Ten Commendation Signets | 60 | 300 | estimate |
| 8842 | One Commendation Signet | 60 | 300 | estimate |
| 8843 | Ten Commendation Signets | 60 | 300 | estimate |
| 8844 | One Commendation Signet | 60 | 300 | estimate |
| 8845 | Ten Commendation Signets | 60 | 300 | estimate |
| 9310 | Faint Necrotic Crystal | 60 | 300 | estimate |
| 16 | Give Gerard a Drink | 1 | 250 | estimate |
| 308 | Distracting Jarven | 7 | 250 | estimate |
| 403 | Guarded Thunderbrew Barrel | 1 | 250 | estimate |
| 579 | Stormwind Library | 1 | 250 | estimate |
| 960 | Onu is meditating | 1 | 250 | estimate |
| 961 | Onu is meditating | 1 | 250 | estimate |
| 8493 | The Alliance Needs More Copper Bars! | 60 | 250 | estimate |
| 8495 | The Alliance Needs More Iron Bars! | 60 | 250 | estimate |
| 8500 | The Alliance Needs More Thorium Bars! | 60 | 250 | estimate |
| 8503 | The Alliance Needs Stranglekelp! | 60 | 250 | estimate |
| 8504 | The Alliance Needs More Stranglekelp! | 60 | 250 | estimate |
| 8505 | The Alliance Needs Purple Lotus! | 60 | 250 | estimate |
| 8506 | The Alliance Needs More Purple Lotus! | 60 | 250 | estimate |
| 8509 | The Alliance Needs Arthas' Tears! | 60 | 250 | estimate |
| 8510 | The Alliance Needs More Arthas' Tears! | 60 | 250 | estimate |
| 8512 | The Alliance Needs Light Leather! | 60 | 250 | estimate |
| 8516 | The Alliance Needs More Thick Leather! | 60 | 250 | estimate |
| 8518 | The Alliance Needs More Linen Bandages! | 60 | 250 | estimate |
| 8521 | The Alliance Needs More Silk Bandages! | 60 | 250 | estimate |
| 8523 | The Alliance Needs More Runecloth Bandages! | 60 | 250 | estimate |
| 8525 | The Alliance Needs More Rainbow Fin Albacore! | 60 | 250 | estimate |
| 8527 | The Alliance Needs More Roast Raptor! | 60 | 250 | estimate |
| 8529 | The Alliance Needs More Spotted Yellowtail! | 60 | 250 | estimate |
| 8811 | One Commendation Signet | 60 | 250 | estimate |
| 8812 | One Commendation Signet | 60 | 250 | estimate |
| 8813 | One Commendation Signet | 60 | 250 | estimate |
| 8814 | One Commendation Signet | 60 | 250 | estimate |
| 8819 | Ten Commendation Signets | 60 | 250 | estimate |
| 8820 | Ten Commendation Signets | 60 | 250 | estimate |
| 8821 | Ten Commendation Signets | 60 | 250 | estimate |
| 8822 | Ten Commendation Signets | 60 | 250 | estimate |
| 8830 | One Commendation Signet | 60 | 250 | estimate |
| 8831 | Ten Commendation Signets | 60 | 250 | estimate |
| 8834 | One Commendation Signet | 60 | 250 | estimate |
| 8835 | Ten Commendation Signets | 60 | 250 | estimate |
| 8836 | One Commendation Signet | 60 | 250 | estimate |
| 8837 | Ten Commendation Signets | 60 | 250 | estimate |
| 8838 | One Commendation Signet | 60 | 250 | estimate |
| 8839 | Ten Commendation Signets | 60 | 250 | estimate |
| 9292 | Cracked Necrotic Crystal | 60 | 250 | estimate |
| 91736 | Applejack Still | 1 | 250 | estimate |
| 94004 | Craftsman's Writ: Elixir of Ogre's Strength | 60 | 250 | estimate |
| 94212 | Craftsman's Writ: Elixir of Wisdom | 60 | 250 | estimate |
| 94213 | Craftsman's Writ: Lesser Mana Potion | 60 | 250 | estimate |
| 94214 | Craftsman's Writ: Shadow Protection Potion | 60 | 250 | estimate |
| 94215 | Craftsman's Writ: Free Action Potion | 60 | 250 | estimate |
| 94216 | Craftsman's Writ: Elixir of Lesser Agility | 60 | 250 | estimate |
| 94220 | Craftsman's Writ: Pearl-Handled Dagger | 60 | 250 | estimate |
| 94221 | Craftsman's Writ: Golden Rod | 60 | 250 | estimate |
| 94222 | Craftsman's Writ: Iridescent Hammer | 60 | 250 | estimate |
| 94223 | Craftsman's Writ: Silver Skeleton Key | 60 | 250 | estimate |
| 94224 | Craftsman's Writ: Heavy Bronze Mace | 60 | 250 | estimate |
| 94225 | Craftsman's Writ: Rough Bronze Leggings | 60 | 250 | estimate |
| 94226 | Craftsman's Writ: Green Iron Gauntlets | 60 | 250 | estimate |
| 94227 | Craftsman's Writ: Big Bronze Knife | 60 | 250 | estimate |
| 94228 | Craftsman's Writ: Green Iron Boots | 60 | 250 | estimate |
| 94229 | Craftsman's Writ: Ornate Spyglass | 60 | 250 | estimate |
| 94230 | Craftsman's Writ: Explosive Sheep | 60 | 250 | estimate |
| 94231 | Craftsman's Writ: Moonsight Rifle | 60 | 250 | estimate |
| 94232 | Craftsman's Writ: Minor Recombobulator | 60 | 250 | estimate |
| 94234 | Craftsman's Writ: Shadow Goggles | 60 | 250 | estimate |
| 94235 | Craftsman's Writ: Gnomish Universal Remote | 60 | 250 | estimate |
| 94236 | Craftsman's Writ: Big Bronze Bomb | 60 | 250 | estimate |
| 94237 | Craftsman's Writ: Crafted Solid Shot | 60 | 250 | estimate |
| 94238 | Craftsman's Writ: Heavy Leather Ball | 60 | 250 | estimate |
| 94239 | Craftsman's Writ: Fine Leather Pants | 60 | 250 | estimate |
| 94240 | Craftsman's Writ: Herbalist's Gloves | 60 | 250 | estimate |
| 94241 | Craftsman's Writ: Dark Leather Tunic | 60 | 250 | estimate |
| 94242 | Craftsman's Writ: Pilferer's Gloves | 60 | 250 | estimate |
| 94243 | Craftsman's Writ: Heavy Quiver | 60 | 250 | estimate |
| 94244 | Craftsman's Writ: Dark Leather Shoulders | 60 | 250 | estimate |
| 94245 | Craftsman's Writ: Barbaric Gloves | 60 | 250 | estimate |
| 94246 | Craftsman's Writ: Red Whelp Gloves | 60 | 250 | estimate |
| 94247 | Craftsman's Writ: Lesser Wizard's Robe | 60 | 250 | estimate |
| 94248 | Craftsman's Writ: Blue Overalls | 60 | 250 | estimate |
| 94249 | Craftsman's Writ: Azure Silk Hood | 60 | 250 | estimate |
| 94250 | Craftsman's Writ: Small Silk Pack | 60 | 250 | estimate |
| 94251 | Craftsman's Writ: Phoenix Pants | 60 | 250 | estimate |
| 94252 | Craftsman's Writ: Red Woolen Boots | 60 | 250 | estimate |
| 94253 | Craftsman's Writ: Colorful Kilt | 60 | 250 | estimate |
| 94254 | Craftsman's Writ: Greater Adept's Robe | 60 | 250 | estimate |
| 94255 | Craftsman's Writ: Spider Silk Slippers | 60 | 250 | estimate |
| 94256 | Craftsman's Writ: Frost Protection Potion | 60 | 250 | estimate |
| 94257 | Craftsman's Writ: Lesser Invisibility Potion | 60 | 250 | estimate |
| 94259 | Craftsman's Writ: Nature Protection Potion | 60 | 250 | estimate |
| 94261 | Craftsman's Writ: Great Rage Potion | 60 | 250 | estimate |
| 94262 | Craftsman's Writ: Mana Potion | 60 | 250 | estimate |
| 94263 | Craftsman's Writ: Fire Protection Potion | 60 | 250 | estimate |
| 94264 | Craftsman's Writ: Shadow Oil | 60 | 250 | estimate |
| 94266 | Craftsman's Writ: Elixir of Agility | 60 | 250 | estimate |
| 94268 | Craftsman's Writ: Steel Plate Helm | 60 | 250 | estimate |
| 94270 | Craftsman's Writ: Steel Weapon Chain | 60 | 250 | estimate |
| 94271 | Craftsman's Writ: Ornate Mithril Shoulders | 60 | 250 | estimate |
| 94272 | Craftsman's Writ: Blue Glittering Axe | 60 | 250 | estimate |
| 94273 | Craftsman's Writ: Moonsteel Broadsword | 60 | 250 | estimate |
| 94274 | Craftsman's Writ: Golden Scale Coif | 60 | 250 | estimate |
| 94275 | Craftsman's Writ: Solid Sharpening Stone | 60 | 250 | estimate |
| 94276 | Craftsman's Writ: Wicked Mithril Blade | 60 | 250 | estimate |
| 94277 | Craftsman's Writ: Truesilver Rod | 60 | 250 | estimate |
| 94278 | Craftsman's Writ: Golden Scale Gauntlets | 60 | 250 | estimate |
| 94279 | Craftsman's Writ: Heavy Mithril Axe | 60 | 250 | estimate |
| 94280 | Craftsman's Writ: Mechanical Dragonling | 60 | 250 | estimate |
| 94281 | Craftsman's Writ: Advanced Target Dummy | 60 | 250 | estimate |
| 94282 | Craftsman's Writ: Craftsman's Monocle | 60 | 250 | estimate |
| 94283 | Craftsman's Writ: Goblin Land Mine | 60 | 250 | estimate |
| 94284 | Craftsman's Writ: Catseye Ultra Goggles | 60 | 250 | estimate |
| 94285 | Craftsman's Writ: Unstable Trigger | 60 | 250 | estimate |
| 94286 | Craftsman's Writ: Flash Bomb | 60 | 250 | estimate |
| 94287 | Craftsman's Writ: Fire Goggles | 60 | 250 | estimate |
| 94288 | Craftsman's Writ: Mithril Frag Bomb | 60 | 250 | estimate |
| 94289 | Craftsman's Writ: Gyromatic Micro-Adjuster | 60 | 250 | estimate |
| 94290 | Craftsman's Writ: Mechanical Repair Kit | 60 | 250 | estimate |
| 94291 | Craftsman's Writ: Dark Iron Bomb | 60 | 250 | estimate |
| 94292 | Craftsman's Writ: Comfortable Leather Hat | 60 | 250 | estimate |
| 94293 | Craftsman's Writ: Guardian Cloak | 60 | 250 | estimate |
| 94294 | Craftsman's Writ: Dusky Bracers | 60 | 250 | estimate |
| 94295 | Craftsman's Writ: Wild Leather Helmet | 60 | 250 | estimate |
| 94296 | Craftsman's Writ: Wild Leather Shoulders | 60 | 250 | estimate |
| 94297 | Craftsman's Writ: Quickdraw Quiver | 60 | 250 | estimate |
| 94298 | Craftsman's Writ: Swift Boots | 60 | 250 | estimate |
| 94299 | Craftsman's Writ: Nightscape Shoulders | 60 | 250 | estimate |
| 94300 | Craftsman's Writ: Big Voodoo Mask | 60 | 250 | estimate |
| 94301 | Craftsman's Writ: Big Voodoo Robe | 60 | 250 | estimate |
| 94302 | Craftsman's Writ: Turtle Scale Breastplate | 60 | 250 | estimate |
| 94303 | Craftsman's Writ: Thick Leather Ammo Pouch | 60 | 250 | estimate |
| 94304 | Craftsman's Writ: Mageweave Bag | 60 | 250 | estimate |
| 94305 | Craftsman's Writ: Shadoweave Gloves | 60 | 250 | estimate |
| 94306 | Craftsman's Writ: Crimson Silk Robe | 60 | 250 | estimate |
| 94307 | Craftsman's Writ: Shadoweave Robe | 60 | 250 | estimate |
| 94308 | Craftsman's Writ: Enchanted Mageweave Pouch | 60 | 250 | estimate |
| 94309 | Craftsman's Writ: Star Belt | 60 | 250 | estimate |
| 94310 | Craftsman's Writ: Black Mageweave Vest | 60 | 250 | estimate |
| 94311 | Craftsman's Writ: Red Mageweave Pants | 60 | 250 | estimate |
| 94312 | Craftsman's Writ: Orange Martial Shirt | 60 | 250 | estimate |
| 94313 | Craftsman's Writ: White Bandit Mask | 60 | 250 | estimate |
| 94314 | Craftsman's Writ: Cindercloth Robe | 60 | 250 | estimate |
| 94315 | Craftsman's Writ: Earthen Silk Belt | 60 | 250 | estimate |
| 94317 | Craftsman's Writ: Dreamless Sleep Potion | 60 | 250 | estimate |
| 94318 | Craftsman's Writ: Greater Fire Protection Potion | 60 | 250 | estimate |
| 94320 | Craftsman's Writ: Gift of Arthas | 60 | 250 | estimate |
| 94321 | Craftsman's Writ: Flask of Chromatic Resistance | 60 | 250 | estimate |
| 94322 | Craftsman's Writ: Limited Invulnerability Potion | 60 | 250 | estimate |
| 94323 | Craftsman's Writ: Major Rejuvenation Potion | 60 | 250 | estimate |
| 94324 | Craftsman's Writ: Distilled Firewater | 60 | 250 | estimate |
| 94325 | Craftsman's Writ: Radiant Circlet | 60 | 250 | estimate |
| 94326 | Craftsman's Writ: Radiant Belt | 60 | 250 | estimate |
| 94327 | Craftsman's Writ: Orcish War Leggings | 60 | 250 | estimate |
| 94328 | Craftsman's Writ: Mithril Spurs | 60 | 250 | estimate |
| 94329 | Craftsman's Writ: Imperial Plate Chest | 60 | 250 | estimate |
| 94330 | Craftsman's Writ: Darkrune Gauntlets | 60 | 250 | estimate |
| 94331 | Craftsman's Writ: Huge Thorium Battleaxe | 60 | 250 | estimate |
| 94332 | Craftsman's Writ: Arcanite Skeleton Key | 60 | 250 | estimate |
| 94333 | Craftsman's Writ: Ebon Shiv | 60 | 250 | estimate |
| 94334 | Craftsman's Writ: Masterwork Target Dummy | 60 | 250 | estimate |
| 94335 | Craftsman's Writ: Green Lens | 60 | 250 | estimate |
| 94336 | Craftsman's Writ: Lifelike Mechanical Toad | 60 | 250 | estimate |
| 94337 | Craftsman's Writ: Gnomish Alarm-O-Bot | 60 | 250 | estimate |
| 94338 | Craftsman's Writ: Goblin Jumper Cables XL | 60 | 250 | estimate |
| 94339 | Craftsman's Writ: Field Repair Bot 74A | 60 | 250 | estimate |
| 94341 | Craftsman's Writ: Sniper Scope | 60 | 250 | estimate |
| 94342 | Craftsman's Writ: Tranquil Mechanical Yeti | 60 | 250 | estimate |
| 94343 | Craftsman's Writ: Wicked Leather Pants | 60 | 250 | estimate |
| 94344 | Craftsman's Writ: Gordok Ogre Suit | 60 | 250 | estimate |
| 94345 | Craftsman's Writ: Volcanic Breastplate | 60 | 250 | estimate |
| 94346 | Craftsman's Writ: Runic Leather Headband | 60 | 250 | estimate |
| 94347 | Craftsman's Writ: Wicked Leather Bracers | 60 | 250 | estimate |
| 94348 | Craftsman's Writ: Chimeric Vest | 60 | 250 | estimate |
| 94349 | Craftsman's Writ: Heavy Scorpid Helm | 60 | 250 | estimate |
| 94350 | Craftsman's Writ: Runic Leather Bracers | 60 | 250 | estimate |
| 94351 | Craftsman's Writ: Frostsaber Boots | 60 | 250 | estimate |
| 94352 | Craftsman's Writ: Wizardweave Turban | 60 | 250 | estimate |
| 94353 | Craftsman's Writ: Runecloth Bag | 60 | 250 | estimate |
| 94354 | Craftsman's Writ: Runecloth Boots | 60 | 250 | estimate |
| 94355 | Craftsman's Writ: Tuxedo Jacket | 60 | 250 | estimate |
| 94356 | Craftsman's Writ: Felcloth Boots | 60 | 250 | estimate |
| 94357 | Craftsman's Writ: Cenarion Herb Bag | 60 | 250 | estimate |
| 94358 | Craftsman's Writ: Shadoweave Mask | 60 | 250 | estimate |
| 94359 | Craftsman's Writ: Ghostweave Vest | 60 | 250 | estimate |
| 94360 | Craftsman's Writ: Soul Pouch | 60 | 250 | estimate |
| 98977 | Mossheart the Elder | 60 | 250 | estimate |
| 98983 | Frostleaf the Elder | 60 | 250 | estimate |

## Rounding on quests never planned (26, net +68 XP)

| Quest | Name | Level | XP before | XP now | Change |
|---:|---|---:|---:|---:|---:|
| 81766 | The Bloody Missive | 50 | 5,875 | 5,900 | +25 |
| 95647 | Lost in the Thicket Things | 31 | 4,875 | 4,900 | +25 |
| 96603 | Unstable Magic | 60 | 14,525 | 14,550 | +25 |
| 79963 | By The Light's Grace | 40 | 5,581 | 5,600 | +19 |
| 95250 | Abominable Creatures | 21 | 3,919 | 3,900 | -19 |
| 95309 | No Orc Left Behind | 53 | 12,118 | 12,100 | -18 |
| 95454 | The Honor of the Kor'kron | 53 | 12,118 | 12,100 | -18 |
| 95262 | The Secret Prison | 53 | 14,410 | 14,400 | -10 |
| 95263 | Somber News | 53 | 2,860 | 2,850 | -10 |
| 96335 | The Man in the Iron Chains | 53 | 2,860 | 2,850 | -10 |
| 95772 | Songblade Search | 31 | 6,142 | 6,150 | +8 |
| 95795 | Fallen in the Fen | 31 | 6,142 | 6,150 | +8 |
| 95809 | Heartwoven | 31 | 6,142 | 6,150 | +8 |
| 1579 | Gaffer Jacks | 12 | 455 | 460 | +5 |
| 1655 | Bailor's Ore Shipment | 22 | 435 | 440 | +5 |
| 7864 | Sentinel Standard Care Package | 44 | 375 | 380 | +5 |
| 7867 | Outrider Standard Care Package | 44 | 375 | 380 | +5 |
| 8261 | Arathor Standard Care Package | 44 | 375 | 380 | +5 |
| 8264 | Defiler's Standard Care Package | 44 | 375 | 380 | +5 |
| 82062 | Ever After | 56 | 8,395 | 8,400 | +5 |
| 91753 | An Enchanting Lesson | 7 | 475 | 480 | +5 |
| 95181 | Twilight Scouting Report | 42 | 345 | 350 | +5 |
| 95483 | Thrall Needs to Know | 53 | 2,405 | 2,400 | -5 |
| 95790 | Digestible Research | 60 | 17,655 | 17,650 | -5 |
| 96369 | Bad News for Folkar | 53 | 2,405 | 2,400 | -5 |
| 98914 | Darkspear's Standard Care Package | 49 | 455 | 460 | +5 |

## Doubts on the planned quests that now give no XP or are left out (25)

- **7621 A Warning**: Talk-only step (only Completion text) with no reward at all, ending in a cut-off tip like every no-Gains page here; probably genuine, but the save cannot rule out a lost Gains line, so check the live page.
- **7633 An Introduction**: Talk-only step (only Completion text) with no Rewards or Gains, ending in a cut-off 'See if you've already completed this' tip; the packet notes say the other steps of its chain (7632, 7634, 7635) give 9,950 each, so check the live page.
- **99218 An Epic Ride**: Per the packet, the Alliance quests of the same name and level (99210, 99212) give 3,300 experience while this Troll version shows only reputation; the page has no comments.
- **2951 The Sparklematic 5200!**: The page looks cut off: the Completion text ends in a broken fragment ('See if you've already completed this by typing: <pre class="tip') and jumps straight to the comments, so its Rewards and Gains may be missing; per the readings' notes its same-name follow-up 2952 of the same level shows 2,450 experience.
- **96989 Your First Riding Raptor**: Per the packet, the Dwarf and Gnome first-mount quests of the same level (97017, 97046) give 1,550 experience while this Troll version shows only reputation; the page has no comments to confirm either way.
- **98889 Conflict at Darkspear Islands**: A first-time turn-in page (full description, 150 rep) with no experience line, while the other first-time versions show XP (Level 60 98893 in this packet: 6,600; per the readers Level 39: 1,500 and Level 59: 6,400); likely a Wowhead gap. Its Alliance twin 98897 has the same gap.
- **98897 Darkspear Islands Clash**: A first-time turn-in page (full description, 150 rep) with no experience line, while the other first-time versions show XP (per the readers Level 39: 1,500 and Level 59: 6,400; Horde Level 60 98893 in this packet: 6,600); likely a Wowhead gap, same as Horde 98889.
- **79365 With Wind Beneath Your Wings**: 'Requires level 100' on a Level 40 quest looks like a placeholder or a disabled quest: 2026 comments call it unfinished, and averagejo61391 (2026-11-19) was refused the turn-in at level 48 ('not high enough level for this quest').
- **93680 Key to the City**: No experience at all on a level-33 quest with an objective (the Grimy Key) is out of line with the level-33 Dalaran quests 92432 (660) and 97287 (270) in this packet; nothing on the page or in comments confirms it gives none.
- **78090 A Second Opinion**: A level-30 middle step of a three-step chain whose other steps give XP (per the readings) shows no reward of any kind; Wowhead may lack this patch-1.60.1 quest's reward data.
- **1130 Melor Sends Word**: A level-30 breadcrumb ('Speak with Melor Stonehoof') with no XP and no reward at all is out of line with other delivery steps (1067 gives 1,400 at level 23). The same stray fragment ends whole pages (99208, 7819) right after their Gains, so the saved page is probably not cut off and Wowhead itself lists no Gains; check the live page.
- **2607 The Touch of Zanzil**: The Completion text belongs to another quest ('Just put the cheese on the table and skedaddle. Osborne will pay you on the way out.'), so this page's data looks mixed up, and a talk step with no reward at all is out of line with the other talk steps here.
- **5641 A Lack of Fear**: Start-and-end-at-Rohan version whose Rewards end in a cut-off tip with no Gains, while breadcrumbs 5645 and 5647 (same level and spell) give 390; may truly give none (no at-the-trainer page here shows Gains), but check the live page.
- **94818 Contingency Plan**: Start-and-end-at-Mims version with no Gains, while breadcrumb 94820 gives 390; may truly give none, but check the live page.
- **2379 Zando'zan**: The series' other talk-to steps give XP (2382 Wrenix of Ratchet: 120 in this packet; 2378 and 2380 per the readings) while this one shows no reward at all, and its Completion ('Perhaps Zando'zan was wrong. Zando'zan apologizes.') reads oddly for a welcome.
- **5652 Hex of Weakness**: Added by hand: the same Troll Priest quest from the other trainers (5654, 5655, 5656, 5657) gives 210 XP on each page, and this page's See also lists Exp. 210 for every Hex of Weakness. Its own saved and live pages show no Gains.
- **94773 Divine Grace**: Start-and-end-at-Laurena version with no Gains, while the readers' notes say the Divine Grace breadcrumbs 94774-94777 and 94779 give 210; may truly give none, but check the live page.
- **94817 Confounding Flash**: Start-and-end-at-Mims version with no Gains, while breadcrumbs 94822 and 94825 give 210; may truly give none, but check the live page.
- **9416 Report to General Kirika**: The Completion ends in a cut-off '<pre class="tip' fragment where Rewards/Gains would sit, and every other talk-to quest in this packet has a Gains line; confirm on the live page that this breadcrumb gives no XP.
- **9415 Report to Marshal Bluewall**: The Completion ends in a cut-off '<pre class="tip' fragment where Rewards/Gains would sit, and every other talk-to quest in this packet has a Gains line; confirm on the live page that this breadcrumb gives no XP.
- **93161 The Ancient Hilt**: Level: 60 with Requires level 1 and Difficulty: 1 56 58 63 72 on an item-started Zephras Isle quest whose series lists '(UNUSED) The Rusty Gadget' looks like a placeholder level, and the missing Gains section may go with it.
- **97029 Eluvi'ana**: Level: 60 with Requires level 1 and Difficulty: 1 56 58 63 72 on a Zephras Isle follow-up to The Ancient Hilt (2026 comments from players at level 15 and 35 trying to take it) looks like a placeholder level, and the missing Gains section may go with it.
- **98372 An Unfortunate End**: Level: 60 with Requires level 1 (Difficulty: 1 56 58 63 72) for a Duskwood corpse quest, and a 2026-11-15 comment says 'as a lvl 15 horde that I could pick it up/turn it in', so 60 may be a placeholder level.
- **95816 Sign Me Up!**: Level: 60 with Requires level 1, Side: None, no start or end NPC and Difficulty jumping from 1 to 56: the level looks like a placeholder for a quest open at any level.
- **95819 Sign Me Up!**: Level: 60 on a crafter's sign form open from level 1 may be a placeholder or level-free setting rather than the level it is done at; the page agrees with itself (Difficulty: 1 56 58 63 72) and has no comments to confirm the 660.
