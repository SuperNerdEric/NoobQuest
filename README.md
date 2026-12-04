# NoobQuest

A safety-first leveling router addon for WoW Forever. It picks, orders and re-routes quests from your current
state: level, location, quest log, objective progress and completed quests. It plans 200 quests ahead, keeps you
away from elite packs, and can optionally include elite/group quests and dungeon runs.

In game: `/noobquest` or `/nq` (also `/noobq`). Try `/nq config`, `/nq reroute`, `/nq skip`, `/nq guide` and `/nq reset`.

## Install

1. Open [Releases](https://github.com/SuperNerdEric/NoobQuest/releases) and download `NoobQuest.zip` from the newest one
   (not "Source code": that is not the addon).
2. Unzip it. You get a folder called `NoobQuest`.
3. Move that folder into `World of Warcraft\_forever_\Interface\AddOns\`.
4. Check: `AddOns\NoobQuest\NoobQuest.toc` must exist. If you see `AddOns\NoobQuest\NoobQuest\NoobQuest.toc`, move the
   inner folder up one level.
5. Start the game, make sure NoobQuest is ticked under AddOns on the character screen, then type `/nq`.

To update, delete the old `NoobQuest` folder and repeat. Your settings are kept.

## Releasing

Automatic and batched: `/work` merges into main don't release. Every 6 hours
`.github/workflows/scheduled-release.yml` builds the addon at main and at the last `v*` tag; only if the files differ
(and no Guide routes rebuild is still running) does it bump the patch number in `VERSION`, tag it and run
`.github/workflows/release.yml`, which publishes `NoobQuest.zip` as the Latest release and uploads it to
[CurseForge](https://www.curseforge.com/wow/addons/noobquest) (project 1849670) for the newest WoW Forever game
version. The changelog is `tools/changelog.py`: the `Changelog:` lines of the commits on main since the last release
(`/work` writes one per merge, for players; `Changelog: none` for changes they don't see), plus a line when the guides
were rebuilt. The upload uses the `CF_API_TOKEN` repo secret; replace it with `gh secret set CF_API_TOKEN` if the
token is ever regenerated. Bump the minor or major number in `VERSION` by hand when you want to; the next release
continues from there.

Release now instead of waiting: `gh workflow run scheduled-release.yml` (add `-f force=true` to release even when the
built addon is unchanged).

By hand (the tag must match `VERSION`):

```powershell
git tag v0.3.0
git push origin v0.3.0
```

## Layout

- `nq_src/`: addon Lua sources
- `tools/`: Python data pipeline (`build_questdb.py`, `build_nq.py`), the guide-route wrapper `build_routes.py` (runs the addon's own Lua router) and the walking-cost baker `bake_walks.py` and the Lua test harness (`test_nq.py`)
- `data/`: extracted quest, NPC and item data, Forever XP data, and precomputed routes
- `vendor/`: embedded ShortestPathForever navigation (GPL-3.0-or-later), rebranded as NoobQuest Navigation by
  `tools/vendor_spf.py` (own globals `NoobQuestNav*`, `/nqnav`, own SavedVariables; RestedXP/Guidelime/TomTom
  followers off) so it runs next to the standalone ShortestPathForever, RestedXP and TomTom without clashing. It
  only guides NoobQuest's steps: it never uses the game's map waypoint, plans no journey from a shift-click or map
  pin and adds no Journey section to the quest tracker, so the standalone addon's own journeys run alongside it.
  Its art is NoobQuest's own, drawn by `tools/make_media.py`.
- `NoobQuest/`: the built addon (git-ignored)

## Build and develop

```powershell
python tools/build_nq.py
python tools/test_nq.py
```

### Baked walking costs

The router's travel times use real walking paths, baked offline with the embedded navigation's own collision-map
search: flight masters, docks, inns, quest hubs and quest points within about 1000 yd of each other
(`data/walk_costs.json.gz`, packed into `Data/Walks.lua` by `build_nq.py`). Rebake after quest data or navigation data
changes. It is time-boxed to 9 minutes (`--budget` seconds) and bakes the most valuable pairs first. Pairs already in
the cache are reused, so a rebake spends its time on new places first and then on further tiers (a navigation data
change starts over). Then rebuild the guide routes, since they use the same travel model.

```powershell
python tools/bake_walks.py
python tools/build_nq.py
python tools/build_routes.py
```

`Interface/AddOns/NoobQuest` in the WoW Forever client is a junction to `NoobQuest/`, so after a build a `/reload` in
game picks up the change. The tools read QuestieDB and ShortestPathForever from the client folder, which defaults to
`D:\World of Warcraft\_forever_`. Set `NOOBQUEST_WOW` to use another one.

To set up the junction on a new machine:

```powershell
cmd /c mklink /J "<WoW>\_forever_\Interface\AddOns\NoobQuest" "<repo>\NoobQuest"
```

## License

GPL-3.0-or-later. It embeds ShortestPathForever by cjber, and its quest data is derived from QuestieDB (GPL-3.0).
