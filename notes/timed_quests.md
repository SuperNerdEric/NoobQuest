# Timed quests (hand-read limits)

Recorded as `"timer": <minutes>` in `data/quest_notes.json`; `build_nq.py` stores them in seconds for `Router.TimeLimit`.

Found from: Wowhead Forever quest filter "Timer (seconds) > 0" (27 quests), the local Wowhead copies
(`wowhead/quests/<id>.txt`, 27 files with `| Timer:` in Quick facts, same 27), the questdb `timed` flag
(257, 258, 1957, 3522, 95753, 853, 97891) and a search of quest text for time phrases.

Read 1: the Quick facts line of each `wowhead/quests/<id>.txt` (patch 1.60.1 quests: quest text and comments).
Read 2 (adversarial): the Timer field again, against the quest's own text and comments, and the live Wowhead Forever
page for 28, 29, 647, 1119, 1560, 1957, 4491 and 5321.

| ID | Quest | Side | Read 1 | Read 2 | Corroboration |
|---|---|---|---|---|---|
| 28 | Trial of the Lake (Tauren druid) | H | 30 min | 30 min | live page 30 min |
| 29 | Trial of the Lake (Night Elf druid) | A | 30 min | 30 min | live page 30 min |
| 212 | A Meal Served Cold | A | 30 min | 30 min | |
| 257 | A Hunter's Boast | A | 15 min | 15 min | text: "within 15 minutes" |
| 258 | A Hunter's Challenge | A | 12 min | 12 min | text: "within 12 minutes" |
| 647 | MacKreel's Moonshine | A | 15 min | 15 min | text: "15 minutes left"; live page 15 min |
| 812 | Need for a Cure | H | 45 min | 45 min | |
| 853 | Apothecary Zamah | H | 45 min | 45 min | text: "before the time limit is up" |
| 938 | Mist | A | 9 min | 9 min | comment: "9 minutes, I think" |
| 1119 | Zanzil's Mixture and a Fool's Stout | both | 2 h | 2 h | live page 2 hours |
| 1120 | Get the Gnomes Drunk | both | 2 h | 2 h | comment: "2 hour time limit" |
| 1121 | Get the Goblins Drunk | both | 2 h | 2 h | |
| 1560 | Tooga's Quest | both | 30 min | 30 min | live page 30 min |
| 1699 | The Rethban Gauntlet (warrior) | A | 1 h | 1 h | text: "within the time allowed" |
| 1719 | The Affray (warrior) | both | 10 min | 10 min | |
| 1824 | Trial at the Field of Giants (warrior) | H | 30 min | 30 min | |
| 1955 | The Exorcism (mage) | both | 3 min | 3 min | |
| 1957 | Mana Surges (mage) | both | 10 min | 10 min | live page 10 min |
| 2845 | Wandering Shay | A | 15 min | 15 min | comment: "time limit is actually 15 minutes" |
| 2863 | Alpha Strike | H | 1 h | 1 h | text: "within one hour" |
| 2969 | Freedom for All Creatures | A | 6 min | 6 min | comment: "You have 6 minutes" |
| 3364 | Scalding Mornbrew Delivery | A | 5 min | 5 min | text: "cold in five minutes" |
| 3522 | Iverron's Antidote | A | 5 min | 5 min | text: "before the time limit is up" |
| 3843 | The Newest Member of the Family | A | 1 h | 1 h | text: "you only have 1 hour" |
| 4491 | A Little Help From My Friends | both | 25 min | 25 min | live page 25 min |
| 4961 | Cleansing of the Orb of Orahil (warlock) | both | 3 min | 3 min | |
| 5321 | The Sleeper Has Awakened | A | 25 min | 25 min | live page 25 min |
| 95805 | Grace of An'she and Mu'sha | H | 10 min | 10 min | quest text only ("burns to ash in ten minutes"); no Quick facts timer (1.60.1) |
| 97891 | Prompt Potion Runner | H | 5 min | 5 min | one comment only ("the timer is 5 minutes"); no Quick facts timer (1.60.1) |

## Timed, limit unknown (no timer recorded)

- 95753 Challenge of the Desert Wolf (shaman, 1.60.1): "before time runs out", no number on Wowhead. Keeps the
  questdb `timed` flag (limit 0: kept together, not checked against a clock).
- 97257 Call of Fire (Horde shaman, 1.60.1): "before the timer runs out", no number on Wowhead. The questdb regex
  misses it ("before the timer"), so it is not flagged timed at all.

## Not quest timers

- 6022 To Kill With Purpose: the 10 minutes is on the Living Rot items (the timer starts when you loot).
- 2962 The Only Cure is More Green Glow: the fallout item decays; no quest timer.
