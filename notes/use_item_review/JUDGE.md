# Judge: final decisions for the item-use review

Two readers read every quest blind (README.md: what an item use is). `judge_in_<n>.txt` lists every quest where
either reader asked for a change, with both readings. You decide, quest by quest, and write the final change.

For each quest:

1. Find its block in the packet named on the Q line (search the packet for `### Quest <id> `) and read it whole:
   the steps, what each step's click uses now, the quest text and description.
2. Read the full saved Wowhead page `wowhead/quests/<id>.txt`, comments included: players say what they clicked.
3. Decide. An item use is the player using an item from their bags (right-click, use on a target, use at a spot).
   Not: looting, killing, talking, clicking a world object with no item, an item that only has to be in the bags,
   reading a letter that is not needed to finish. Readers may both be wrong: you have the last word.
4. Item IDs: an ID from the packet, or the exact item name looked up in `data/items.json` (search the name there,
   the key is the ID). Never an ID from memory. If no exact match exists, say so in a `#` line and leave it out.

## Output (`judge_out_<n>.txt`), a block for every quest in your list

    Q <questID> | <quest name>
    U O<n> <itemID>       the shown objective step O<n> uses this item
    U N<n> <itemID>       the existing note step N<n> uses this item
    X O<n> / X N<n>       the step uses no item
    S <uiMap> <x>,<y> [minutes] | <step text, <= 12 words> | use=<itemID> [| obj=<client objective name>] [| t=<NPC>]
                          a NEW note step, added after the quest's existing note steps, for an item use no shown
                          step carries (the use has to happen at a place)
    NONE | <short reason>   no change
    # <anything worth knowing>

`S` lines: the map point comes from the packet or the Wowhead page (map pins with uiMap ids in brackets, the
objective's location in data/questdb_A.json / questdb_H.json, a coordinate in a comment). Never invent one; if
there is no point, write `#` instead. Step text is a short instruction like "Use the Rod of Order on the Keystone".
Prefer `U` on an existing step over a new `S` step whenever a shown step is where the use happens (for example the
loot step of an item that is made by using the provided item, or a kill step where the item is used on the mob).
If an objective is shown only as a "no location" step it is not shown: use `S` (with `obj=` its name) instead.

Write the output progressively, `# DONE` at the end. Do not edit any other file, do not run git.
