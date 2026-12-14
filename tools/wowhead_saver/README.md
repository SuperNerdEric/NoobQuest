# Wowhead Bulk Saver (Chrome extension)

Runs in your own Firefox or Chrome (your profile and cookies, not headless). It has every WoW Forever
quest built in (`quests.js`, 6073 quests from QuestieDB Forever; `<NYI>` quests left out). The
633 from `notes/wowhead_links.txt` go first, then the rest by ID. For each quest it:
1. loads the page in one reused background "worker" tab,
2. clicks **All eras** in the comments section,
3. snapshots the live page (like Save Page WE) and saves it as `quest-<id>.html`.

It can also save **mob pages with their drop rates**: pick "Mob pages with drop rates" under
**What to save**. The list (`mobs.js`) has every NPC on Wowhead's WoW Forever database, 15571 of
them (only test/placeholder NPCs left out), most useful first: Mount Hyjal's monsters (hostile,
then neutral; the zones and their Wowhead NPC IDs are in `priority_zones.json`), mobs that drop a QuestieDB item
(mostly quest items), other mobs, hostile NPCs QuestieDB misses (summoned bosses, scripted mobs),
NPCs only Wowhead knows, then everything else (vendors, trainers, critters). Stop the run whenever
you have enough; Start again resumes. For each NPC it loads
`npc=<id>#drops`, opens every loot tab (Drops, Pickpocketing, Skinning, Mining, Herbalism, …),
walks every page of each one (Wowhead shows 50 rows a page) and puts all the rows into one table.
It also saves the comments (All eras), then reopens the Drops tab. Each row keeps Wowhead's count
("14 out of 58,889") and drop %. Pages are saved as `npc-<id>.html`, and their
`<meta name="saved-from">` gets `| loot:drops=199/199,pickpocketing=11/11` (rows saved / Wowhead's
count). A page that came out short is redone on the next run. The page's script data (kept as
inert text) also holds every row's raw `count`/`outof`.

Pacing (Wowhead's human checks are triggered by how many pages load per minute):
- the gap between page loads is random, default 6-12 seconds (never under 1);
- every 30-60 pages it takes a 1-3 minute break;
- after each human check it waits 20-40 seconds, then runs 1.5x slower (up to 4x), easing back
  after 30 pages without a check.
All of these can be changed on the control page. Quests open at `#comments`, so Wowhead shows the
Comments tab itself; the tab is only clicked as a fallback.

## Install (once)
1. Go to `chrome://extensions`, turn on **Developer mode** (top right).
2. Click **Load unpacked** and pick this folder (`tools/wowhead_saver`).
3. Pin the extension and click its icon. The control page opens.

## Install in Firefox instead (128 or newer)
1. Go to `about:debugging#/runtime/this-firefox` and click **Load Temporary Add-on…**.
2. Pick `manifest.json` in this folder.
3. Click the extension's toolbar icon (it may be under the puzzle-piece menu).
   On the first **Start**, Firefox asks to allow access to wowhead.com: allow it.

Differences in Firefox:
- Temporary add-ons are removed when Firefox closes; load it again next time. (Keeping it
  permanently needs Firefox Developer Edition with `xpinstall.signatures.required` set to false,
  or signing it through addons.mozilla.org.)
- Firefox can't save straight into a chosen folder, so files go to `<Downloads>/wowhead_pages/`.
  To land them in the project, either move them into `_guide_project/wowhead_pages` afterwards, or
  temporarily set Firefox's download folder (Settings → Files and Applications) to
  `D:\World of Warcraft\_forever_\_guide_project`.

## Use
1. **Output**: choose `_guide_project/wowhead_pages`. Chrome asks once to allow edits to the folder.
   If you skip this, files go to `Downloads/wowhead_pages/`.
2. Click **Start**. Leave the control tab open. **Stop** finishes the current page and stops.

If the Comments tab isn't the one open by default, the saver opens it first. Comments are
shown 40 per page; the saver walks every page and saves them all together.

Re-running skips pages that are already saved, so you can stop and resume. It reads each saved
file's `saved-from` tag and redoes pages that missed "All eras" or were saved by v1.0 (which kept
only the first 40 comments). In Firefox, pick the `wowhead_pages` folder under
**Already-saved folder** so it can read the files; otherwise it can only go by download history.
If Wowhead shows a human check ("Let's confirm you are human"), the run pauses: the Wowhead tab comes
to the front, the control tab's title shows a warning, and it beeps (again every minute). Solve the
check and the run continues by itself with the same quest; check pages are never saved.
Failed URLs are listed at the end; press Start again to retry them.

## Saved file
- Links and images point back to wowhead.com (`<base href>`), and the stylesheets are copied into the file.
- Scripts are kept as inert text (Wowhead embeds data there) so reopening the file won't re-run them.
- `<meta name="saved-from">` records the URL, time, and whether All eras was clicked.

## Updating the quest and mob lists
Run `python build_quest_list.py` (reads `data/quests.json`) or `python build_mob_list.py` (reads
`data/npcs.json`, `data/items.json` and `wowhead_npcs.json`) in this folder, then reload the add-on.

`wowhead_npcs.json` is Wowhead's own list of every Forever NPC (15912 on 2026-12-14). To refresh it
when Wowhead adds NPCs: open https://www.wowhead.com/forever/npcs, paste `collect_wowhead_npcs.js`
into the browser console (F12), wait about 2 minutes (~35 requests), and move the downloaded
`wowhead_npcs.json` into this folder. Wowhead refuses scripts outside a browser, so it runs there.
