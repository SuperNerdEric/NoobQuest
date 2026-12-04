# Drop yields: how many of a quest item one kill gives

`tools/build_questdb.py` turns an item objective into kills: count ÷ (drop rate × items per drop). It used to assume
one item per drop, and a 35% drop rate when it had none (WoW Forever's own items are not in the Classic drop table).
Mountain of Bones (92844) needs 426 Gently Cursed Bones, so it came out at 1,218 kills. An Undead Ravager drops them in
piles of up to 66 (about 246 kills). Proof of Concept (92873) also came out at 1,218 kills; it is really two skeletons
that drop 213 bones each.

## The table

**`data/drop_yields.json`**, item id ->

- **rate**: % of the monster's kills that drop the item: the item page's `Drop Chance`, or the Dropped by tab's
  `count out of N`.
- **stack [lo, hi]**: items per drop: the number printed on the item's icon in the monster's drops tab (`0-66`).
  [1, 1] when the icon has no number. When the monster's page can't be read, a comment that says how many one kill
  gives, with the inference spelled out in `read`.
- **mob**: the monster read (its drop rate is set to `rate`).
- **read**: the exact words and numbers, **by**: who read it, **why**: what it changes and any doubts.
- **unread: true**: on the backlog, not read yet. The build keeps the old estimate and prints how many are left.

Typed by hand only: no program fills in numbers.

## The check

An item objective must have an entry when it comes out at more than 150 kills, or when it has no drop rate and a count
of 15 or more. Otherwise the build stops and lists them. An entry no built quest uses also stops the build.

## How a reading is done

1. Open `https://www.wowhead.com/forever/item=<id>` in the built-in browser. Read the Quick Facts (`Progressive loot`,
   `Max Stack`), the `Drop Chance`, and the Dropped by tab (count out of N per monster).
2. Open the main monster's page and find the item's row in its drops tab: the number on the icon is the stack.
3. Read the quest's comments for how people farmed it.
4. Save what was read in `pages/` (page text, by hand), and have a second reader read the saved pages blind and report
   the same fields. Only numbers both readings agree on go into the table.

Wowhead blocks the browser after a handful of pages (403 "Request blocked"): read a few at a time.

## Status (2026-12-04)

- Read twice and agreed: 254663 Gently Cursed Bone, 254842 Well Cursed Bone (`pages/`).
- **To revisit: Gently Cursed Bone (Mountain of Bones) is planned at 246 kills (~2 h)**, from the page's 5.25% and
  0-66 stack. That is probably too many: the 5.25% counts kills by players not on the quest, and the comments prefer
  killing Ravagers over ~29 ground piles of 10-20 bones. Kept as read for now; read the item and npc=11561 again once
  Wowhead has more data, or measure bones per kill in game.
- Backlog: the other 60 entries marked `unread`. The biggest are Blackrock Bracer (8994, 1,183 kills), Black
  Dragonscale (7628), Core of Elements (9128/9129), Dragonmaw Shinbone (1846) and Silithid Carapace Fragment
  (8301/8302, 200 needed, probably dropped several at a time).
