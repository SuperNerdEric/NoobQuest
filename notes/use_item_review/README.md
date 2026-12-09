# Hand review: every step done by using an item carries that item

The addon's quest window shows one line per quest step. When a step is done by **using an item** (throw the pouch,
drink the potion, use the cage on the pup, plant the banner, read the scroll, use the staff on a corpse, open the
crate with the key, ring the bell, wear the disguise...), the step must carry that item: the window then shows the
item's icon as a clickable button (like Questie's tracker) and clicking the step's verb uses it.

Packets: `scratch/use_items/p###.txt` (`python tools/use_item_review_packets.py`). For each quest the addon carries:

- the quest's items (provided at accept, needed by the objectives, the item that starts it)
- every objective (`O<n>`) and hand-written note step (`N<n>`), whether the guide shows it as a step, its arrow icon
  (from an earlier hand read; `Use` hints at an item, but it is not the answer) and **`-> uses:`** the item that
  step's click uses now (`NONE` = no item)
- the Wowhead quest text and description

## What to decide, for every quest

Read the objectives text, the quest text and the description. Decide whether doing any shown step needs the player
to **use an item from their bags** (right-click it / use it on a target / at a place). Then compare with `-> uses:`.

- A step is done by using an item and `uses:` is NONE or a different item -> `U` line.
- A step's `uses:` names an item that the step does not need to use (a letter you only carry to the end NPC, an
  objective item you only loot) -> `X` line.
- An item must be used but no shown step can carry it (the only step is "no step", the use happens before or
  between steps, or it is a different step entirely) -> `M` line. Skip it when the objective is inside a dungeon
  (the dungeon run covers it).
- Not an item use: looting, killing, talking, buying, carrying a letter to the end NPC, an item that only has to be
  in your bags, a spell or class ability, clicking a world object with no item (a chest, a book on a table, a
  wanted poster). Gathering herbs/ore with a skill is not an item either.

Item IDs must come from the packet (provided / needed / start item / a `uses:` item). If the item that is used is
not in the packet with an ID, write its exact name in double quotes instead of an ID.

Most quests need nothing. Be careful and literal: only report what the quest text or description clearly says or
what clearly follows from it (an "Empty X" turns into the "Filled X" objective by using it at the spot).

## Output (`notes/use_item_review/<reader>_<NNN>.txt`)

Only quests that need a change get a block. Lines:

    # Batch NNN: <n> quests read
    Q <questID> | <quest name>
    U O<n> <itemID or "Item Name">    the step should use this item
    U N<n> <itemID or "Item Name">
    X O<n>                            the step should not use the item it uses now
    X N<n>
    M <itemID or "Item Name"> | <what the player does with it, <= 12 words>
    ? <one line: what you are unsure about>
    # DONE

Write the file progressively (create it after the first few quests, append as you go), `# DONE` only at the end.
Read the whole packet with the Read tool, page by page (offset/limit) to the end. No scripts, no grep, no
keyword filters: read every quest like a person would.
