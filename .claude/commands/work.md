---
description: Do a task in its own worktree off the latest main, push it to a branch, merge it into main with a player-facing changelog line (conflicts resolved automatically), and sync the local checkout; releases go out every 6 hours from GitHub Actions when the addon changed; full guide rebuilds run afterwards on GitHub Actions and get pulled in when done
argument-hint: <what you want done>
---

# /work

The task: **$ARGUMENTS**

If the task above is empty, ask what to work on and stop. Otherwise go through every step below without stopping for approval. **Never ask the user how to resolve a merge conflict**: resolve it, merge, and report what you did.

## Ground rules

- **Don't touch the main checkout** at `C:/Users/Eric/Projects/NoobQuest` during steps 1–5. It may have uncommitted work and another session may be using it. Don't edit, stash, reset, check out, pull or commit anything there. Use only `git -C <worktree>` or `cd <worktree>`. The one exception is step 6, which fast-forwards it to the new `origin/main` and rebuilds the addon, exactly as written there.
- **Never move the local `main` branch ref except by the fast-forward in step 6.** You merge into `origin/main` only.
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

Note: `/NoobQuest/` (the built addon) is gitignored and the game's AddOns junction points at the **main checkout's** copy. A build inside the worktree doesn't change what the game loads, which is intended. Step 6 updates the main checkout and rebuilds there, so the game sees the change after `/reload`.

## 2. Do the work

Do the task as you normally would, following the repo's conventions and your memory/feedback rules. **Keep it quick and fit the checks to what changed**: a small change should be done in a few minutes. Don't re-check what is already clear from the code, and don't run slow checks that can't catch a problem in this change.

- **Text, labels, layout or other UI-only changes** (`UI.lua`, `Guide.lua` display code, strings, docs, notes, tooling): `python tools/build_nq.py` only. Its API audit catches broken calls. No `test_nq.py`.
- **Router, travel or quest data changes** (`Router.lua`, `Travel.lua`, `Data.lua`, `Core.lua`, `Simulate.lua`, questdb, `quest_notes.json`, walk costs): `python tools/build_nq.py`, then `python tools/test_nq.py` in the background (it takes several minutes), plus `tools/test_repair.py` or `tools/check_routes.py` when routing rules changed.
- **Nothing in `nq_src/` or the data pipeline changed** (docs, notes, `.claude/`, CI config): no build or test.

**Quest data is read and changed by hand, never by script.**

- **Changing quest data** (objectives, names, locations, counts, NPCs, items, notes, anything else about a quest): read each entry you change, and the source that backs the change, into your context window. Then make each edit yourself with the Edit or Write tool. Don't use python, regex, sed, jq or any other script to work out or apply the changes, even when there are many of them.
- **Reading quest information** (downloaded Wowhead pages and their comments, Questie data, any other source we have): open it with the Read tool and read the text itself. Don't use python, regex, grep or any other tool to extract, filter, summarize or classify it for you. A search may only find which file, or which place in a large file, to open; its output is never the evidence for a change.
- **Generators**: the repo's existing build steps (`build_questdb.py`, `build_nq.py`, the route rebuild) may still turn the hand-edited sources into built files. Don't add a parser or extractor to them to fill in or fix quest data. When a generator's output changes quest data, read the changed quest entries in the diff before committing; the route files are exempt.
- **Too much to read in one go**: work through it in batches, and report what was read and what is left. Don't switch to a script to finish faster.

**Why:** a script can change many quests at once with nobody checking them, so its mistakes go unnoticed. Reading every entry is the check.

Commit in logical commits with clear messages (and the attribution trailer the session tells you to use). If you can't verify something, say so in the final report. Don't hide it.

**Get the fix to the user first; full guide rebuilds come last.** **Never run `python tools/build_routes.py` on this machine** (the ~50 min rebuild of all 20 `data/route_*.json` guides), even when the change affects routing (questdb, `quest_notes.json`, router or travel code, walk costs). Commit the source and the quick generated files (`build_questdb.py` output, the addon build), leave the route files as they are on main, and go straight through steps 3–7 so the user can `/reload` and test. The in-game live route re-plans from the new data, so stale guides are fine for testing. `check_routes.py` may report guide steps that break new rules until the rebuild; note the count and move on. The guides are rebuilt on GitHub Actions (`.github/workflows/routes.yml`), which starts by itself when the merge reaches main; step 8 pulls the result in.

## 3. Push the branch

```bash
git -C "$WT" push -u origin "$BRANCH"
```

## 4. Merge into main

Do the merge in the worktree on a detached HEAD at the newest `origin/main`, so the merge commit on main records the work branch coming in:

```bash
git -C "$WT" fetch origin --tags --force
git -C "$WT" checkout --detach origin/main
git -C "$WT" merge --no-ff "$BRANCH" -m "Merge $BRANCH: <one-line summary>" -m "Changelog: <what a player notices>"
```

**The `Changelog:` line is the release notes** players see on CurseForge and GitHub (`tools/changelog.py` collects
them). Write it for a player, not a developer: what they will notice in game, in plain words, one short sentence
(e.g. `Changelog: Quest arrows now lead to the cave entrance for Lost in the Thicket`). Give several `Changelog:` lines
for several separate changes. Use `Changelog: none` when players get nothing different: tooling, benchmarks, notes,
experiments that are off in game, refactors with no visible effect. Keep `Co-Authored-By` out of the merge message.

### If there are conflicts, resolve them all yourself

In this merge, `ours`/HEAD is `main` and `theirs` is the work branch, which is the newer change being merged in.

For each conflicted file (`git diff --name-only --diff-filter=U`):

1. Read both sides and find out **why** each one changed. Use `git log -p origin/main --not "$BRANCH" -- <file>` for main's side and `git log -p "$BRANCH" --not origin/main -- <file>` for yours.
2. **Keep the goal of both sides.** Combine them so both behaviors survive: keep both additions, apply both fixes, rename consistently, and so on. This is the default.
3. **Only when the two truly can't coexist**, prefer the work branch (`theirs`), the more recent change being merged in. Write down what main's side lost.
4. **Generated files**: don't merge them line by line. Resolve the sources, then rerun the quick generators (`python tools/build_questdb.py`, `python tools/build_nq.py`) and stage their output. **Route files** (`data/route_*.json`) are the exception: take main's version (`git checkout --ours -- data/route_*.json`) and let the Actions rebuild replace them, so the merge doesn't wait. If any other generator can't run, take `theirs` and flag it.
5. Make sure no conflict markers remain (`git grep -nE '^(<<<<<<<|=======|>>>>>>>)'` on the touched files), then `git add` the files.

After resolving, run the step 2 checks that fit the merged files on the merged result. If they fail because of the merge, fix the problem on this merge (amend the merge commit, or add a follow-up commit on the detached HEAD). Then finish with `git commit --no-edit` (or `git merge --continue`).

Note each conflict for the report: the file, what each side wanted, how you resolved it, and whether it's **risky**. A conflict is risky when one side's behavior was dropped or changed, when logic was combined in a non-obvious way, when a generated file couldn't be regenerated, or when tests couldn't confirm it.

### No version bump or tag here

`/work` doesn't release. `.github/workflows/scheduled-release.yml` runs every 6 hours: if the built addon differs from
the last release, it bumps `VERSION`, tags it, publishes the GitHub release and uploads to CurseForge with the
`Changelog:` lines since the last release. Don't touch `VERSION` (except a deliberate minor or major bump the user
asks for) and don't push `v*` tags. If a `VERSION` conflict comes up, take main's side.

### Push to main

```bash
git -C "$WT" push origin HEAD:main
```

If the push is rejected because `main` moved in the meantime, redo the merge: run `git fetch origin --tags --force`, then `git checkout --detach origin/main`, then `git merge --no-ff "$BRANCH"` again with the same conflict rules and the same message. Don't rebase. Retry until the push lands. Never force.

Then update the remote work branch so it contains the merge: `git -C "$WT" push origin HEAD:"$BRANCH"`. This only fast-forwards, so it's safe.

## 5. Clean up

```bash
git -C "$REPO" worktree remove "$WT"
```

Keep the branch on origin. If removal fails because of leftover untracked build output, use `--force`, but only after confirming everything you meant to keep is committed and pushed.

## 6. Sync the main checkout so the game can `/reload`

Bring the main checkout's `main` up to the new `origin/main`, keep any uncommitted local work, rebuild the addon there and make sure the game's AddOns junction points at it. Git here is 2.20: no `git switch`, `branch --show-current` or `merge --autostash`, so use `checkout --detach`, `symbolic-ref` and a manual stash.

```bash
git -C "$REPO" fetch origin
[ "$(git -C "$REPO" symbolic-ref --short -q HEAD)" = main ] || echo "STOP: main checkout is not on main"
STASHED=0
if [ -n "$(git -C "$REPO" status --porcelain --untracked-files=no)" ]; then
  git -C "$REPO" stash push -m "work-sync $SLUG" && STASHED=1
fi
git -C "$REPO" merge --ff-only origin/main
[ $STASHED = 1 ] && git -C "$REPO" stash pop
```

- **Not on `main`**: skip the merge and the rebuild, and tell the user.
- **`--ff-only` fails** (local `main` has commits that aren't on origin): don't merge, rebase or reset. Pop the stash if you made one and tell the user their local `main` has diverged.
- **`stash pop` conflicts**: the stash is kept (git drops it only on a clean pop). Leave the conflict markers for the user, and report the files and the stash name. Never `stash drop`, `reset` or `checkout --` to get rid of them.
- Uncommitted changes to generated files (`data/route_*.json` etc.) often conflict on pop. Still don't resolve them for the user: report them.

Then rebuild the addon (`/NoobQuest/` is gitignored build output) and check the junction:

```bash
cd "$REPO" && python tools/build_nq.py
WOW="${NOOBQUEST_WOW:-D:\\World of Warcraft\\_forever_}"
cmd //c dir "$WOW\\Interface\\AddOns" | grep -i "NoobQuest"
```

The `dir` output should show `<JUNCTION> NoobQuest [C:\Users\Eric\Projects\NoobQuest\NoobQuest]` (case doesn't matter). If it's missing, create it:

```bash
cmd //c mklink /J "$WOW\\Interface\\AddOns\\NoobQuest" "C:\\Users\\Eric\\Projects\\NoobQuest\\NoobQuest"
```

If a real folder (not a junction) is in the way, don't delete it: tell the user. If the build fails, report the error: the game still has the old build.

## 7. Report

Tell the user, briefly:

- what was done, plus the branch name and the merge commit SHA now on `origin/main`
- **release**: the `Changelog:` line(s) you wrote, and that it goes out with the next scheduled release (every 6 hours, only if the built addon changed); `gh workflow run scheduled-release.yml` releases sooner
- what was verified (builds/tests run and their results) and what wasn't
- **merge conflicts**: "none", or one line per file with how it was resolved. Put any **risky** resolution first and explain clearly what could regress and what to check.
- **local sync**: whether the main checkout was fast-forwarded and rebuilt (they can `/reload` in game now), whether their uncommitted work was stashed and restored cleanly, and any problem from step 6 (diverged `main`, pop conflicts with the stash name, build failure, junction issue).
- **guides**: the Guide routes run on GitHub Actions (link it) that step 8 is waiting on, or "not needed" when no routing input changed.

## 8. Pull in the rebuilt guides when GitHub Actions finishes

Only after step 7's report. A push to main that changes what the router plans with (`data/**` other than the routes, `nq_src/Router.lua`/`Travel.lua`/`Data.lua`/`Core.lua`/`Simulate.lua`, `tools/build_routes.py`/`build_nq.py`/`qdb.py`) starts the **Guide routes** workflow by itself: 20 runners build one guide each, then a job checks them and commits them to main as `github-actions[bot]` ("Guide routes rebuilt for <sha>"). A newer such push cancels an older run. Nothing runs on this machine.

Find the run for the merge you pushed and wait for it in the background, never in the foreground. The user's other requests come first:

```bash
MERGE=$(git -C "$REPO" rev-parse origin/main)   # the merge SHA from step 4
RUN=$(gh run list --workflow routes.yml --commit "$MERGE" --json databaseId -q '.[0].databaseId')   # may take ~10 s to appear
gh run watch "$RUN" --exit-status > /dev/null   # run in the background; you're told when it exits
```

When it exits:

- **Success**: run step 6 again (fast-forward the main checkout, `build_nq.py`, junction check), so the user's repo and addon have the new guides after `/reload`. Report in a line or two: the bot's commit, and the hours and quest counts from the run summary (`gh run view "$RUN"`).
- **Cancelled** (a newer push to main started its own run) or the commit job says main changed the route inputs: watch the newest Guide routes run on main instead.
- **Failed**: report the failing job and its log tail (`gh run view "$RUN" --log-failed | tail -40`). Don't rebuild locally.

If no run appeared, no routing input changed, so there's nothing to pull. `gh workflow run routes.yml` starts one by hand on main.
