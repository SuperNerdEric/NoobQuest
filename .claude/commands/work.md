---
description: Do a task in its own worktree off the latest main, push it to a branch, and merge it into main (conflicts resolved automatically)
argument-hint: <what you want done>
---

# /work

The task: **$ARGUMENTS**

If the task above is empty, ask what to work on and stop. Otherwise go through every step below without stopping for approval. **Never ask the user how to resolve a merge conflict**: resolve it, merge, and report what you did.

## Ground rules

- **Never touch the main checkout** at `C:/Users/Eric/Projects/NoobQuest`. It may have uncommitted work and another session may be using it. Don't edit, stash, reset, check out, pull or commit anything there. Use only `git -C <worktree>` or `cd <worktree>`.
- **Never update the local `main` branch ref.** It's checked out in the main checkout. You merge into `origin/main` only.
- Other `/work` sessions may be running at the same time, so every name you create (branch, folder) must be unique.
- Never force-push to `main`, and never use `--no-verify`.

## 1. Get the latest main and create a worktree

```bash
REPO=C:/Users/Eric/Projects/NoobQuest
git -C "$REPO" fetch origin --prune
SLUG=<short-kebab-summary-of-task>-$(date +%Y%m%d-%H%M%S)
BRANCH=work/$SLUG
WT=C:/Users/Eric/Projects/NoobQuest-worktrees/$SLUG
git -C "$REPO" worktree add -b "$BRANCH" "$WT" origin/main
cd "$WT"
```

From now on, every file read, edit, build and git command runs inside `$WT`. Use absolute paths under `$WT` with the Read, Edit and Write tools, not paths under the main checkout.

Note: `/NoobQuest/` (the built addon) is gitignored and the game's AddOns junction points at the **main checkout's** copy. A build inside the worktree doesn't change what the game loads, which is intended.

## 2. Do the work

Do the task as you normally would, following the repo's conventions and your memory/feedback rules. Verify it where you can:

- `python tools/build_eq.py` when `eq_src/` or the data pipeline changed
- `python tools/test_eq.py` (and `tools/test_repair.py` or `tools/check_routes.py` when routing changed)

Commit in logical commits with clear messages (and the attribution trailer the session tells you to use). If you can't verify something, say so in the final report. Don't hide it.

## 3. Push the branch

```bash
git -C "$WT" push -u origin "$BRANCH"
```

## 4. Merge into main

Do the merge in the worktree on a detached HEAD at the newest `origin/main`, so the merge commit on main records the work branch coming in:

```bash
git -C "$WT" fetch origin
git -C "$WT" switch --detach origin/main
git -C "$WT" merge --no-ff "$BRANCH" -m "Merge $BRANCH: <one-line summary>"
```

### If there are conflicts, resolve them all yourself

In this merge, `ours`/HEAD is `main` and `theirs` is the work branch, which is the newer change being merged in.

For each conflicted file (`git diff --name-only --diff-filter=U`):

1. Read both sides and find out **why** each one changed. Use `git log -p origin/main --not "$BRANCH" -- <file>` for main's side and `git log -p "$BRANCH" --not origin/main -- <file>` for yours.
2. **Keep the goal of both sides.** Combine them so both behaviors survive: keep both additions, apply both fixes, rename consistently, and so on. This is the default.
3. **Only when the two truly can't coexist**, prefer the work branch (`theirs`), the more recent change being merged in. Write down what main's side lost.
4. **Generated files** (for example `data/route_*.json` and other build outputs): don't merge them line by line. Resolve the sources, then rerun the generator (`python tools/build_routes.py` or `python tools/build_eq.py`, whichever produces that file) and stage its output. If the generator can't run, take `theirs` and flag it.
5. Make sure no conflict markers remain (`git grep -nE '^(<<<<<<<|=======|>>>>>>>)'` on the touched files), then `git add` the files.

After resolving, run the same builds/tests as in step 2 on the merged result. If they fail because of the merge, fix the problem on this merge (amend the merge commit, or add a follow-up commit on the detached HEAD). Then finish with `git commit --no-edit` (or `git merge --continue`).

Note each conflict for the report: the file, what each side wanted, how you resolved it, and whether it's **risky**. A conflict is risky when one side's behavior was dropped or changed, when logic was combined in a non-obvious way, when a generated file couldn't be regenerated, or when tests couldn't confirm it.

### Push to main

```bash
git -C "$WT" push origin HEAD:main
```

If the push is rejected because `main` moved in the meantime, redo the merge: run `git fetch origin`, then `git switch --detach origin/main`, then `git merge --no-ff "$BRANCH"` again with the same conflict rules. Don't rebase. Retry until the push lands. Never force.

Then update the remote work branch so it contains the merge: `git -C "$WT" push origin HEAD:"$BRANCH"`. This only fast-forwards, so it's safe.

## 5. Clean up

```bash
git -C "$REPO" worktree remove "$WT"
```

Keep the branch on origin. If removal fails because of leftover untracked build output, use `--force`, but only after confirming everything you meant to keep is committed and pushed.

## 6. Report

Tell the user, briefly:

- what was done, plus the branch name and the merge commit SHA now on `origin/main`
- what was verified (builds/tests run and their results) and what wasn't
- **merge conflicts**: "none", or one line per file with how it was resolved. Put any **risky** resolution first and explain clearly what could regress and what to check.
- that their main checkout's local `main` is now behind `origin/main`, and they can run `git pull` there when it's convenient. You did not touch it.
