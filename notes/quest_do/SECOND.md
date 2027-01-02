# Second reader of batch NNN

Work in this worktree only; commit nothing, touch no files but your four. Do not spawn other agents.

1. Read README.md (this folder) and follow it exactly.
2. Read all of `scratch/do/pNNN.txt` with the Read tool: up to 300,000 characters, in parts by offset, skipping nothing.
   Do not open `aNNN.json` / `aNNN.md` yet: your reading is independent.
3. Write `notes/quest_do/bNNN.json` by hand with the Write tool.
4. Only now read `aNNN.json` and `aNNN.md`. Go through every step. Where the two differ in meaning (other monsters, other
   action, other place, one is ""), read that quest's part of the packet again and decide from the page, not by taste and
   not by who wrote it. Look hard for mistakes in both, also where they agree: a monster that does not count, a misspelled
   name, an action the game does not ask for. Where they only differ in words, take the plainer, shorter one.
5. Write `data/quest_do/NNN.json` (the settled texts, every quest and step of the packet) by hand with the Write tool, and
   `notes/quest_do/NNN.md` as README.md says, with the data problems of both readers that the page bears out.
6. Check with a script only that the final file is valid JSON, has exactly the packet's quests and step numbers, and that
   no text is over 12 words.
7. Reply with one line: quests and steps, how many differed in meaning, how many left "".
