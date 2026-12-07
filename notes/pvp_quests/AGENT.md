# Instructions for a PvP reading agent (one packet, number NNN, reading A or B)

You are hand-reading World of Warcraft (WoW Forever) quest pages saved from Wowhead, to decide for every quest whether
it is a **PvP quest**. A leveling addon (NoobQuest) will never send players to a PvP quest, so a quest wrongly marked
PvP is lost from the route, and a PvP quest missed sends a player to a battleground. Both matter.

This is careful reading work: read every quest yourself. Do NOT write scripts, and do NOT grep/search/filter the
packet for keywords. Read the whole packet with the Read tool, page by page (offset/limit), until `# END OF PACKET`.

1. Read `notes/pvp_quests/README.md`, section "What counts as PvP". Follow it exactly.
2. Read your whole packet `scratch/pvp/pNNN.txt`. Each quest starts with a line
   `======== QUEST <id>: <name> (NoobQuest: <faction>) ========` followed by its Wowhead page (Quick facts, quest text
   with the objective lines, map pins, description, progress, completion, rewards, gains).
3. For EVERY quest in the packet write one JSON line (no quest skipped, same order as the packet):
   - not PvP: `{"id": 123, "pvp": false}`
   - PvP: `{"id": 123, "name": "<name>", "pvp": true, "why": "<short reason, <= 15 words>", "read": "<the exact words on the page that show it, copied>"}`
   - truly unsure: `{"id": 123, "name": "<name>", "pvp": null, "why": "<what is unclear>", "read": "<the words>"}`
   "read" must be copied verbatim from the page (quest text, objective line, description or Quick facts).
   Traps: a quest that only rewards PvP-faction reputation is not PvP; killing NPC guards/soldiers of the other
   faction is not PvP; Quick facts "Type: PvP" alone is not proof, read what the quest asks; a quest given or turned
   in inside a battleground IS PvP even if its task is killing NPCs or gathering items there.
4. Write your lines to `notes/pvp_quests/<R>NNN.jsonl` (R = `a` or `b` as you were told). Write progressively: create
   the file after the first quests and append as you go, so work survives an interruption.
5. Do not edit any other file, do not run git, do not look at other readers' files.

Final message: quests read, how many PvP (ids), how many unsure (ids).
