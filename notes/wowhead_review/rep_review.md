# Hand review: reputation needed to pick a quest up (2026-12-03)

Every quest in the database (5554 quests in `data/questdb_A.json` and `data/questdb_H.json`) was read by hand. Each quest's Wowhead Forever page was read in full, comments included, looking for a reputation standing needed before the giver offers it.

- **Packets:** `rep/rep_packets.py` built 93 packets of about 420 KB each. Each holds NoobQuest's current requirement plus the Wowhead page. There was one reader per packet, following `rep/INSTRUCTIONS.md`.
- **Findings:** `rep/o000.txt` to `rep/o092.txt`. Each one's quest count matches its packet.
- **Kept:** `data/quest_rep.json` (43 quests). `tools/build_questdb.py` merges it over QuestieDB's requirements for both factions.

## Kept

| Quests | Requirement | Evidence |
|---|---|---|
| 86799 Encroaching Corruption, 86752, 86777, 86796, 92065, 92066 (Forever Azshara/Felwood Timbermaw chains) | Neutral with Timbermaw Hold | Several comments: picked up at Neutral, unavailable at Unfriendly or Hostile |
| 8470, 8471 (Deadwood/Winterfall Ritual Totem, item-started) | Neutral with Timbermaw Hold | Kernda takes the totem only at Neutral, per the page and a 2026 Forever comment |
| 91698 Barkskin Breakout, 93834 Burrow Beetles | Unfriendly with Barkskin Burrow | Not offered at Hostile, offered at Unfriendly |
| 93833 Wicked Wisdom | Neutral with Barkskin Burrow | "Requires neutral" |
| 96602 / 98476 More Unstable Magic (repeatable) | below Honored with Kirin Tor / Earthen Ring | Offered only until Honored |
| 9229, 9232 | Revered with Argent Dawn | Not offered at 11700/12000 Honored, offered on reaching Revered |
| 8572 Veteran's Battlegear | Honored with Cenarion Circle | Page text; "not eligible" at Friendly |
| 8053-8079 Paragons of Power | Friendly, Honored or Revered with Zandalar Tribe | Page text for each piece |

## Left out (weak or contradicted)

These are left out because the evidence is weak, or because the comments disagree with each other:

7645, 7604, 6822, 4903, 2783, 82, 5057, 5068, 5727, 6182, 7725, 8318, 8319, 8659, 8779, 8802, 9178, 9188, 9248, and 92070 (necklace drop).

The Forever Magram/Gelkis quests whose objective says "maintain your reputation" are left out too. That is a reputation objective the data already models.

Some "wrong" claims against Questie's requirements came from single 2006 comments: 9079, 9089 and 9121 (Naxxramas) all keep Questie's values. 1036, 4621, 9259, 9266 and 9267 needed no change. They are max-standing quests (offered only below the value), and the router now reads "max" that way.

## Addon

- **Live routing:** a quest whose standing isn't met is not planned. Its reason is "needs reputation" (Router `repneed`).
- **Factions not met yet:** some factions start below Neutral: Timbermaw Hold (Hostile, -3500), Barkskin Burrow (Hostile) and Bloodsail Buccaneers. If the client reads 0 for one of these without a Neutral reaction, it counts as the starting standing, not Neutral.
- **Guide simulation:** it starts every faction at its starting standing. It also earns the reputation that quest turn-ins give with factions some quest needs (quest row field 36), so the guides take Timbermaw quests only after earning Neutral.
