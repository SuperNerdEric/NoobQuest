# NoobQuest

A safety-first leveling router addon for WoW Forever. It picks, orders and re-routes quests from your current
state: level, location, quest log, objective progress and completed quests. It plans 200 quests ahead, keeps you
away from elite packs, and can optionally include elite/group quests and dungeon runs.

In game: `/noobquest` or `/nq` (also `/noobq`). Try `/nq config`, `/nq reroute`, `/nq skip`, `/nq guide` and `/nq reset`.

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
