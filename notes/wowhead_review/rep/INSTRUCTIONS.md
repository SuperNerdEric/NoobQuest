# Hand review: reputation needed to PICK UP a quest

You review one packet, `p###.txt` in this folder. It holds many quests. Each quest starts with a `======== QUEST <id>` header and NoobQuest's current pick-up reputation requirement, followed by the saved Wowhead Forever page: quick facts, description, gains and all comments.

**Read every quest's block by hand, all the way through, comments included.** Do not grep or script over the text. Read the file in order with the Read tool, using offset/limit chunks of about 800 lines, until you reach the end. Then judge each quest.

## What we want

The standing a player must have (or must not exceed) with a faction before the quest giver **offers** the quest. Example: Encroaching Corruption (86799) is offered only at Neutral or better with Timbermaw Hold. Comments say "I picked this up at Neutral" and "Unavailable at Unfriendly".

Evidence can come from:
- The page itself, such as a quick fact like "Requires Friendly with X" or a description that says the giver won't deal with you until you're trusted.
- Comments, such as "needs Honored with Cenarion Circle to get this", "not offered until Friendly", "couldn't see it at unfriendly", "only shows up once you're neutral with Timbermaw", or "must be below Friendly with the Magram to get this".
- Also quests whose giver is an NPC of a faction that won't talk to you below a standing, where comments show that blocks the quest (for example, Timbermaw furbolgs at Unfriendly).

Don't count:
- Reputation the quest **rewards** ("Gains: 250 reputation with ..."). That is not a requirement.
- A **reputation objective** (the quest's goal is to reach a standing). That is already modeled.
- Requirements on a quest **reward** item, or comments about reputation grinding in general.

Also check NoobQuest's current requirement. If the page or comments clearly contradict it (for example, data says Friendly but comments say it's offered at Neutral on Forever), report that.

## Output

Write `o###.txt` in this folder (same number as your packet). Use exactly this format:

```
# Packet ### reviewed: <number of quests read>
<qid> | min <Faction name> <Standing> | <evidence: short paraphrase + commenter name(s)>
<qid> | max <Faction name> <Standing> | <evidence>
<qid> | wrong | <the current requirement is wrong: what it should be and why>
<qid> | ? min <Faction name> <Standing> | <weak or ambiguous evidence, for the lead to judge>
# DONE
```

- One line per requirement. A quest with both a min and a max gets two lines.
- Standing is one of: Hated, Hostile, Unfriendly, Neutral, Friendly, Honored, Revered, Exalted.
  - `min X` means "X or better".
  - `max X` means "X or worse" (for example, max Unfriendly means it's only offered below Neutral).
- Use the faction name as Wowhead writes it, for example "Timbermaw Hold" or "Cenarion Circle".
- Write nothing for a quest when there is no new evidence. If NoobQuest's current requirement already matches the evidence, write nothing too.
- If no quest in the packet has a finding, write just the header line and `# DONE`.
- Don't leave out quests to save time: the header's count must equal the number of `======== QUEST` blocks.

When you finish, reply with only the packet number, the number of quests you read, and the number of lines you wrote.
