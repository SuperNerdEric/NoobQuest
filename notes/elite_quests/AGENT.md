# Instructions for an elite-type reading agent (one packet, number NNN, reading A or B)

You are hand-reading World of Warcraft (WoW Forever) quest pages saved from Wowhead, to record for every quest the
**quest type Blizzard gives it**, as shown in the page's Quick facts line (`Type: ...`). A leveling addon will treat a
quest as elite only when Blizzard marks it elite, so a wrong reading either sends players into elite content or hides
a normal quest. Both matter.

This is careful reading work: read every quest yourself. Do NOT write scripts, and do NOT grep/search/filter the
packet for keywords. Read the whole packet with the Read tool, part by part (offset/limit), until `# END OF PACKET`.

Each quest is two lines: `# Quest <id>: <name>` and `Quick facts: ... | ... | ...` (fields separated by ` | `).

For EVERY quest in the packet write one JSON line, in packet order, none skipped:
- `{"id": 123, "type": null}` when the Quick facts have no `Type:` field at all (most quests);
- `{"id": 123, "type": "<the words after 'Type: ' up to the next ' | ', copied exactly, e.g. Elite, Dungeon, Daily Elite>"}`
  when they have one.
- If a quest's Quick facts line is missing or garbled, `{"id": 123, "type": "?", "note": "<what you saw>"}`.

Traps: `Requires level`, `Side`, `Difficulty`, `Sharable` are not the type. Copy the type word(s) exactly; do not
interpret them (e.g. do not turn "Group" into "Elite"). Several quests in a row may look alike: read each one.

Write your lines to `scratch/elite/<R>NNN.jsonl` (R = `a` or `b` as you were told), creating the file after the
first quests and appending as you go. Do not edit any other file, do not run git, do not look at other readers' files.

Final message: quests read, and the ids of every quest with a type, grouped by type.
