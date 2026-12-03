# Instructions for Claude

## Always use /work for changes

Whenever you are asked to do something that changes the project (fix a bug, add a feature,
edit code, data or docs, refactor, anything that would modify files), ALWAYS do it through the
`/work` skill (invoke the Skill tool with `skill: "work"`). That runs it in its own worktree off
the latest main, pushes a branch, merges into main and syncs the local checkout.

Do NOT edit files directly in this checkout.

The only exceptions:
- The user explicitly says not to use /work (e.g. "don't use /work", "just do it here", "edit it locally").
- Pure questions, reading or investigating code, or answering without changing any files.
