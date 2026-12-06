# Hand review of every quest against its Wowhead Forever page

Source: the 6065 saved Wowhead Forever quest pages (2026-12-03), as text in `wowhead/quests/<id>.txt`
(`tools/wowhead_extract.py`). Every quest the addon routes (4375) is read by hand, page and all comments, in batches
(`tools/wowhead_review_packets.py` -> `scratch/review/p###.txt`, one packet per batch: NoobQuest's current data for the
quest followed by its Wowhead page). Findings go in `notes/wowhead_review/r###.txt` (same number as the packet),
merged into `data/quest_notes.json` by `tools/merge_quest_steps.py`. Progress: `progress.md`.

Nothing is found by keyword search: each quest is read and judged.

## What to look for (and what to leave alone)

Most quests are fine as they are. Only write a block for a quest when one of these applies:

1. **Missing or wrong objectives**: an objective the data lacks (common in Forever-new quests and unusual objectives:
   use an item at a place, talk to someone, click something, win a battleground...) or one with no location
   ("NO LOCATION") that the page/comments can place. Write `S` steps for them.
2. **Caves / hidden paths**: a comment gives a cave entrance, hidden path, ramp, tunnel or the like that you must go
   through to reach the giver, boss, mobs or items, and the arrow straight at the target would miss it. Write `V`
   waypoints (in walking order) - only when it really matters. Not for comments that just restate the objective
   coordinates, and not for unrelated coordinates.
3. **Using an item**: the quest is completed by using an item (provided by the giver or looted) at a place or on a
   target. Make sure a step exists for where to use it, with the item ID so the step's button uses it (`U` for a data
   objective, `use=` on an `S` step). Not for items the giver hands you that you never need to use.
4. **Height / floor**: comments say where the giver, boss, mobs or item are vertically or inside a building - top
   floor, basement, under the bridge, in the bedroom, on top of the hill, upstairs in the inn... Write a short hint
   (`H` for a data objective, `A`/`T` for the giver / turn-in, or in an `S` step's text). Under 7 words. Leave it out if
   the coordinates are enough.
5. **Object givers / objectives**: the quest starts or ends at an object (a wanted poster, a book, a chest, a brazier)
   rather than an NPC, or the objective is clicking an object, and the data does not already make that clear: say what
   to click in 5 words or fewer (`A`, `T` or `H`).
6. **Escorts**: the quest is an escort (or behaves like one: once started, you must stay with the NPC / event until it
   ends - "Lead Tooga to Torta", protect a caravan, a gauntlet that starts on accept). Mark it with `E`, and describe
   the escort as steps if the data's objective does not (e.g. "Escort Kinelory to the Hammerfall gate", "Kill the
   ambushers", "Talk to the corpse at the end"). If the escort walks a long bending path, list its turns as `P` points.

Never rewrite something that is already clear. Keep every text short and plain, never put coordinates in text.

## Output format (`r###.txt`)

First line: `# Batch ### reviewed: <n> quests` and at the very end `# DONE` (a batch without it is redone).
Then one block per quest that needs a change, nothing for the rest:

```
Q <id>[,<id>...] | Wowhead Forever quest <id> comments (<commenter names>)
S [@<zone>] <x>,<y> [minutes] | <step text, <= 12 words> [| t=<NPC;NPC>] [| item=<itemID owned when done>] [| obj=<client objective name>] [| use=<itemID to use>] [| rep=#<n>] [| f]
V [@<zone>] <x>,<y> | <go text, <= 6 words: "Enter the cave", "Take the hidden path up"> [| for=accept|turnin|obj|#<n>;S<k>]
R <yards>
H #<objective number from the packet> | <hint, < 7 words>
U #<objective number from the packet> | <itemID>
A <accept hint, < 7 words: "Wanted poster by the inn door", "upstairs in the inn">
T <turn-in hint, < 7 words>
I <dungeon quests: what to do for it inside, <= 12 words, added to the dungeon run step>
E [| #<n>;#<n> objectives the escort covers; default all]
E no                          (the data flags it as an escort but it is not one)
P [@<zone>] <x>,<y>
D
```

- `S` steps replace the quest's data objectives they stand in for (`obj=` names one; objectives with no location are
  replaced automatically). If the quest already has a note with steps (EXISTING NOTE in the packet), `S` lines replace
  all of its steps: copy the ones to keep. Leave `S` out entirely to keep the existing steps.
  `rep=#<n>[;#<n>]` = the data objective(s) the step stands in for when `obj=` holds the client's own wording.
  `t=` the monsters/NPCs to target, `f` = friendly NPC (star, not skull). minutes = time spent at the spot.
- `V` waypoints are walked in order before the targets they are `for` (default `obj`: every objective/step;
  `#2` = only data objective 2, `S1` = only the quest's first S step, several with `;` e.g. `for=#1;S2`;
  `accept` = the quest giver; `turnin` = the turn-in NPC). Use `#n`/`S<k>` when only some objectives are in the cave. Each becomes a short "go" step; it counts as reached within
  15 yards and resets once you are more than `R` yards (default 80) from the path through it to the target - give `R`
  for a big cave (e.g. `R 150`) or a small one (`R 40`).
- `H` hint: appended to the data objective's step. `U`: the item that objective is done with (its button uses it).
- `A`/`T`: appended to the accept / turn-in step.
- `I`: shown on the dungeon run step after the quest's name ("use the Amulet on Maraudos and Veng inside").
- `E` escort: once accepted nothing else is slotted in until the escort is done (monsters for other quests met right
  on the escort's path may still be counted). `P` = the escort path's turning points, in order.
- `D` = completing it means dying.
- `@<zone>` = the zone name as on Wowhead (or uiMap number) when the step is not in the quest's own start zone.
- Coordinates are the zone map's x,y as Wowhead/comments give them.
- Item IDs: from the packet ("Provided item", objectives) or the page text (`item=12345` in links/comments).

Also allowed, one per line, anywhere: `# note: <anything worth knowing that the format cannot hold>`.

## Shared NPC places (`notes/npc_places.txt`)

A hint that says where an NPC or object stands ("Upstairs in the cheese shop") belongs to the NPC, not the quest: list it
in `notes/npc_places.txt` (`npc <id> | <hint> [| was: <old wording>; ...]`) and `tools/build_nq.py` gives it to every
quest that deals with that NPC there - its one giver, its one turn-in, an objective that is that NPC or object - unless
the quest has its own hint that is not one of the `was` wordings. Changes: `npc_place_changes.md`.
A review block covering several quests (`Q a,b`) only shares an accept / turn-in / objective hint when those quests
have the same NPC there (tools/merge_quest_steps.py drops it otherwise).
