# Forever "Safe Leveling" Guide Project — progress log

Goal (user request, 2026-11-30): build our own 1-60 leveling guides for every starting
race on WoW Forever, as RestedXP (RXPGuides) guides.
Requirements:
- Safety first: prefer mobs >= 3 levels below player (from ~lvl 7-11 on). Judge danger by
  actual mob levels at/around the objective, not quest level.
- Estimate player level through the guide using XP tables (quest XP + mob kills on the way).
  Account for travel time; kill things on the way when convenient.
- Use ShortestPathForever travel data for routes.
- Prefer zones that give "Might of Stormwind" (and the Horde equivalent) buff.
- Use Questie (QuestieDB Forever) for quest lists. Max 40 quests in log. Respect chains.
- Elite quests allowed but marked optional; XP estimates assume most are skipped.
- No dungeon quests at all.
- Learn pathing patterns (no doubling back, batching) from the paid-guide dump — learn
  patterns only, write our own steps (don't copy steps verbatim).
- Double-check against Forever-specific sources (lots changed vs classic).

## Key decisions
- DELIVERY FORMAT: RXP import strings must be RC4-encrypted with a key derived from the
  user's BattleTag (GuideLoader.lua CheckDataIntegrity/ReadCacheData). Reimplementing that
  = building a DRM decryptor, so we do NOT do it. Instead ship a companion addon
  `Interface/AddOns/RXPGuides_ForeverSafe` that calls `RXPGuides.RegisterGuide([[...]])`
  (the officially supported path RXP's own free guides use). Tell the user this.
- Reference free open-source guides: RXPGuides/Guides/forever/*.lua (starting zones).
- Paid dump: C:\Users\Eric\Downloads\Forever Leveling Guide - dump.txt (v26, 221 guides).

## Data sources
- QuestieDB Forever: QuestieDB/QuestieDB_Forever.toc holds "## X-<Entity>-<id>-<field>"
  metadata, base64 CBOR (IDS header is base64 + zlib/deflate + CBOR). Field schemas in
  QuestieDB/src/meta/*Meta.lua. Runtime corrections in QuestieDB/src/corrections/Forever/.
- Forever quest XP: QuestieDB/support/Forever/QuestXP/xpDB-traces.lua (+ xpDB-classic.lua).
- ShortestPathForever: has its own CLAUDE.md describing the routing data.

## Research findings
- Quest XP: data/questxp.json (Forever traces override classic). Traced Forever XP == classic
  for 98% of shared quests -> classic quest-XP rules hold. 1492 Forever-only quest ids (>90000).
- Level XP curve == Classic (4,084,700 total to 60). Only dungeon XP changed (irrelevant).
  New zones: Zephras Isle (1-12), Riverglades (~36-44, 150+ quests; RXP groups "RestedXP
  Riverglades (A/H)").
- World buffs (sources: classicwowforever.com/guides/wow-forever-world-buffs, wowforeveratlas
  .com/world-buffs, method.gg): Might of Stormwind / Warchief's Blessing = +300 HP, 15% haste,
  10 mp5, 1h, ends on death (since 17 Nov hotfix), persists through zone changes (23 Nov).
  Triggered only when someone turns in Rend's head; given to players standing in TOWNS:
  Alliance: Stormwind, Goldshire, Sentinel Hill, Lakeshire. Horde: Orgrimmar, Crossroads,
  Razor Hill. => Prefer Elwynn/Westfall/Redridge (A) and Durotar/Barrens (H) hubs, route
  turn-ins through those towns; add tip steps "if buff announced, be in town".
- Coordinates: RXP free guides use `.goto <uiMapID>/0,<worldY>,<worldX>`. Convert Questie
  zone % with ShortestPathForever/Data/Zones.lua bounds:
  worldY = maxY - pctX/100*(maxY-minY); worldX = maxX - pctY/100*(maxX-minX). Verified on
  Deputy Willem (Elwynn). CAUTION: eraToForever.lua says Mulgore(1412), EPL(1423),
  Redridge(1433), Stormwind(1453) maps changed -> verify Questie coords there.
- Travel: SPF Data/Taxi.lua (nodes + measured flight durations), Walks.lua, Transports.lua,
  TravelSpeeds.lua (riding 60%/100%). Zones.lua also has zone level ranges.

- Mob kill XP (tools/xpmath.py): classic for same/higher mobs; Forever uses MOB level as base
  for lower mobs (bug report lvl10 vs lvl5 = 40 rested vs 54 classic; fits exactly). Mobs 3
  below give ~65-76% of same-level XP. Sources: wowforever.be/news/green-mobs-give-less-
  experience-than-in-classic, icy-veins (403 to fetch).
- Mount: level 40 (60%, ~100g), 60 (100%). Run speed 7 yd/s, mount 11.2 yd/s.
- Races / start zones: A: Human (Northshire), Dwarf+Gnome (Coldridge), Night Elf (Shadowglen),
  Skyborne-A (Zephras Isle, uiMap 2521). H: Orc+Troll (Valley of Trials), Tauren (Camp
  Narache), Undead (Deathknell), Skyborne-H (Zephras Isle). Skyborne = paid Heroic Pack race,
  either faction, Zephras Isle 1-12 (free RXP guide "RestedXP-Skyborne V2.lua" 1-9, 9-13).
- RXP syntax: free guides use `.goto <uiMapID>,<x%>,<y%>` (zone percent) — simpler, use it.
  Full vocabulary tally from dump: .goto .target .mob .complete .turnin .accept .isOnQuest
  .isQuestTurnedIn .xp .zoneskip .collect .use .train .fly .zone .unitscan .vendor .hs .home
  .fp .abandon .itemcount .skipgossip .maxlevel .link; headers #completewith #label #optional
  #loop #sticky #requires #name #group #subgroup #next #defaultfor #displayname #version
  #forever #disabledungeons. Race/class filters: `step << Human`, `<< Alliance !Hunter`.
- Paid route zone order (speedrun pace; ours should run ~3 levels later per zone):
  A 20+: Stonetalon/Ashenvale 21-23, Wetlands 23-24, Duskwood/Redridge 24-27, Wetlands/
  Hillsbrad 27-29, Duskwood 29-32, Hillsbrad/Arathi 32-33, 1K Needles 33-34, STV 34-35,
  Desolace 35-37, STV 36-38, Swamp 38-39, Riverglades 38-40, Alterac/Arathi 39-40, Dustwallow
  40, Desolace 40-41, Badlands 41, STV/Swamp 41-43, Riverglades 42-44, Tanaris 43-44, Feralas
  44-48, Tanaris/Hinterlands 48-49, Tanaris/Un'Goro 49-50, STV 50, Searing Gorge 50-51,
  Blasted 51, WPL 51-52, Felwood 52, Feralas 52-53, Azshara 53, Un'Goro 53-54, Felwood/
  Winterspring 54-56, Burning Steppes 56-57, W/E Plaguelands 57-59, Winterspring/Silithus 59-60.
  H 22+: Hillsbrad 22-24, S.Barrens/Stonetalon 24-26, Ashenvale 26-28, 1K Needles 28-30,
  Hillsbrad/Arathi 30-33, Shimmering Flats 33-34, Desolace 34-35, N.STV 35-37, Swamp 37-38,
  Dustwallow 38, Alterac/Arathi 38-39, Badlands 39-40, Riverglades 40-42, STV 42, Tanaris/
  Dustwallow 42-43, Riverglades II 43-44, Feralas 44-45, S.STV 45-46, Tanaris 46-48,
  Hinterlands 48-49, Feralas/Un'Goro 49-50, STV/Blasted 50-51, Searing/Burning 51-52, Azshara
  52-53, Felwood 53-54, Un'Goro 54-55, Felwood/Winterspring 55-56, Plaguelands 56-58,
  Winterspring/Silithus 58-60.

## Checkpoints
- [x] CP0  Decide delivery format; set up project folder
- [x] CP1  Extract QuestieDB to JSON (tools/qdb_extract.py -> data/{quests,npcs,objects,items}.json)
- [~] CP2  Travel: decided model = straight-line yards * 1.35 detour / 7 yd/s on foot (11.2
           mounted >=40) + SPF Taxi.lua measured flight durations + boats/zeppelin wait ~2.5min.
           TODO: parse Taxi.lua (nodes, durations) into data/taxi.json.
- [x] CP3  XP research: quest XP (tools/xp_extract.py), mob XP + curve (tools/xpmath.py), buffs
- [x] CP3b Research library tools/qdb.py (zones, dungeons incl. Forever-new instances, faction/
           race/class masks, objective mobs w/ levels+rank, mobs_near) and tools/zone_report.py
           -> notes/zones/{A,H}_<zoneId>_<name>.md for every leveling zone (78 reports).
           New Forever areas: Riverglades 16591 (uiMap 2548, 36-58), Zephras Isle 16593 (2521),
           Darkspear Islands 16606 (2524, 39-60 outdoor), Shen'dralas 16651 (2652, 38-45),
           Elderwild 16848 (2482, 56-57). New instances excluded: Hall of Thanes, Ruins of
           Lordaeron, Excavation Site: Wetlands, City of Dalaran, Drowned City, Krol'dok,
           Alcaz Prison, Blackmaw Hold(assumed).
           Known data quirk: CBOR maps with keys 1..n decode as arrays (qdb._zmap handles).
- [x] CP4  Pattern study -> notes/patterns.md (rules for pathing, safety, syntax). build.py packager written (untested).
- [~] CP5  Tooling. DONE: tools/sim.py (level/time/log/safety simulator). Ports RXP applies()
           condition logic (--race Human|Dwarf|Gnome|NightElf|Skyborne|Orc|Troll|Tauren|Undead,
           --class, --faction A|H); handles `.goto uiMap,x,y` and `.goto uiMap/0,wy,wx`; dedupes
           turn-ins and (quest,objective) completes; banks kills per mob id within a zone visit
           (overlapping objectives); friendly NPC objectives ignored; drop objectives x1.7 using
           lowest local droppers; KILL_SCALE default 0.85 (env SIM_KILL_SCALE).
           CALIBRATED vs free RXP guides' `.xp N >> Grind` targets: within ±0.3 lvl mostly
           (Northshire, Elwynn, Skyborne 1-9/9-13), late Elwynn +0.9 (targets are minimums).
           Bias is intentionally low (safer). Prints CAL list when guide has .xp targets.
           Known gaps: SPF Zones.lua lacks new uiMaps (2521 Zephras etc.) -> no travel time
           there; cross-zone travel needs `--sim travel=<min>`; taxi not parsed yet.
           TODO: guides/build.py packager (strip --sim lines, wrap RegisterGuide, write addon).
- [ ] CP6+ One checkpoint per guide segment (see "Guide segments" below)
- [ ] Final: companion addon packaging + in-game test notes

## Guide status (Alliance; sim = Warrior unless noted)
Route H: A01 Northshire 1-5.8 -> A02 Elwynn West (variant Human) 5.8-9.0 -> A04 Dun Morogh West
  (variant Human, via tram) 9.0-11.2 -> A05 Elwynn East 11.2-12.8 -> A06 Dun Morogh East 12.7-13.7
  -> A07 Loch Modan I 13.7-14.4 -> [TODO] Westfall 16-19 -> Redridge/Loch Modan II ...
Route D/G: A03 Coldridge 1-4.9 -> A04 DM West (variant D/G) 4.9-9.3 -> A02 Elwynn West (variant
  D/G) 9.3-10.9 -> A05 Elwynn East 10.9-12.6 -> A06 -> A07 (D/G extra: Honor Students/IF chain).
Build: tools/build.py supports `#variant <cond> | <name> | <next>` (one source -> per-race guides)
and checks #next targets + API audit. Files: guides/src/A01..A07.
KEY FINDING: strict margin 3 at levels 10-20 is not reachable from quests alone; margins are
~2 there. Plan: add `.xp N >> Grind <low mobs at loc>` gates (with --sim grind=min) before
harder areas instead of fighting closer-level mobs. Tell the user.
NEXT: Westfall (zone 40, uiMap 1436) 'name 16-19 Westfall (Safe)' -- north part mobs 10-14,
  south 15-19 (Defias Pillagers/Looters 13-15 Moonbrook, Harvest Watchers 14-15). Then Redridge
  (uiMap 1433, Lakeshire buff) + Loch Modan II (crocs 14-15, buzzards 15-16, troggs 13-16,
  Ironband 17-20, 418 sausages, 6392 D/G turn-in, 385, 257/258, 237/263/217, 2038).
  Then Night Elf (Teldrassil 1-12 -> Darkshore), Skyborne-A (Zephras 2521), Horde side.
WAITING ON USER: choice for walking-directions feature (see Feature request section).

## Guide segments (plan; refine in CP5)
Guide groups: "Forever Safe (A)" / "Forever Safe (H)", chained with #next, race #defaultfor.
A: 1-12 Northshire+Elwynn (Human) | 1-12 Coldridge+Dun Morogh (Dwarf/Gnome) | 1-12 Shadowglen+
   Teldrassil (NE) | 1-12 Zephras Isle (Skyborne A) -> shared 12+ route, skewed to Westfall/
   Redridge/Elwynn (Might of Stormwind towns) then mid/high zones ~3 levels later than paid.
H: 1-12 Valley of Trials+Durotar (Orc/Troll) | Camp Narache+Mulgore (Tauren) | Deathknell+
   Tirisfal (Undead) | Zephras Isle (Skyborne H) -> Barrens (Crossroads buff) heavy 12-25.
Next-session procedure for each segment:
 1. read notes/zones reports for candidate zones; pick quests whose objective mobs (and mobs
    near objective) are <= estimated player level - 3 (from ~lvl 8 on); skip DUNGEON; mark
    ELITE as #optional with "skip if solo" and exclude their XP from sim.
 2. order by geography (one sweep per zone, batch accepts/turn-ins, no doubling back), respect
    chains (preQuest*), quest log <= 40 (count with sim).
 3. write guide text in guides/src/<segment>.txt (RXP syntax, `.goto <uiMap>,x,y`).
 4. run simulator (tools/sim.py TODO) -> level estimate per step, safety warnings, log count.
 5. record level in/out here.

## Log
- 2026-11-30: CP0-CP4 done, sim calibrated, Human 1-11 pilot built. Next: user test, then Westfall 12-15 etc.

## Feature request (2026-11-30, user): built-in "lite shortest path" + remember flight paths
Findings: ShortestPathForever (GPL-3) already auto-follows RXP steps (README "Follow your guide");
API in SPF Core/API.lua (Navigate, NavigateRoute, Estimate, EstimateDetail). RXP already stores
known FPs per character in RXPCData.flightPaths (functions.lua ~2824) and uses them for .fp/.fly.
Proposed (awaiting user choice): (a) build-time road waypoints: tools read SPF Data/RoadEdges.lua
+ RoadCells to insert intermediate `.goto x,y,radius,0` waypoints along roads for long walks, plus
small runtime module in our addon: FP store (TAXIMAP_OPENED -> C_TaxiMap.GetAllTaxiNodes ->
SavedVariables) and "fly if known else walk" guide steps; SPF as OptionalDeps. (b) port SPF pathfinder.

## API safety (user request 2026-11-30)
notes/api_audit.md = researched allowlist (Forever UI source + wiki + working addons). tools/build.py
audits every .lua in the addon and FAILS the build on any call not in ALLOWED_CALLS (tested: catches
GetTaxiMapID, SetRaidTarget). Any new runtime Lua (FP tracker etc.) must pass this audit; research
new APIs before adding them to ALLOWED_CALLS.

## DECISION NEEDED (2026-11-30): safety margin vs grind time
Westfall I sim: 14.4 -> 15.9 from quests. Gate `.xp 17` before Harvest Watchers (14-15) would need
~26k XP of grinding at L-3 mobs = ~65 XP/kill (Forever low-mob nerf) = ~400 kills ~3h. Strict
margin 3 at 15-20 is impractical. Options put to user: margin 3 + grind gates / margin 2 (~1 lvl
grind per zone) / margin 3 until 10 then 2. Guides A01-A08 written; A08 gate currently .xp 17.
USER DECISION (2026-11-30): "quest more instead of grinding; 2 levels below is okay sometimes".
=> Policy: target margin 3, accept 2 where needed; avoid long grind gates; get XP by adding more
quest zones per level band (A 15-25: Westfall, Redridge, Loch Modan II, Darkshore, Duskwood edge,
Wetlands; H similar). Grind gates only short (<15 min) and on mobs >= 2 below.
USER DECISION: port the full ShortestPathForever pathfinder into our addon (GPL-3 -> our addon
must ship GPL-3 notice). Proposed as a separate session; must pass notes/api_audit.md (research
every API it calls on Forever first). Keep runtime code in its own subfolder; build.py must not
delete it (only regenerates guides_*.lua and the .toc file list -> add nav files to TOC).

## Pathfinder port DONE (2026-11-30, first pass, untested in game)
tools/vendor_spf.py copies SPF 1.51.4 into RXPGuides_ForeverSafe/Nav (media paths, SVs renamed to
ForeverSafeNavDB/CharDB, guard in Nav/ForeverCoreRun.lua: idle if standalone SPF loaded, Bindings.xml
to root). build.py merges Nav TOC, writes LICENSE (GPL-3) + NOTICE.md, Version 0.2.0-spf<ver>.
Audit: notes/api_audit_nav.md. Re-run vendor_spf.py after SPF updates. User should disable standalone
ShortestPathForever to use the embedded copy.

## Status at end of session 1 (2026-11-30)
Guides A01-A09 written+simmed (Human/Dwarf/Gnome 1 -> ~16.1). A08 Westfall I now 14.4-15.5 (Watchers
deferred to Westfall II, accepted 13 Peoples Militia II). A09 Redridge I 15.5-16.1 (thin XP, margins 0-1).
NEXT (A10 "18-20 Westfall (Part 2)" referenced by A09 #next): fly Stormwind->Sentinel Hill, turn in
6285 Return to Lewis, Watchers (9, 92909), Moonbrook (13, 153, 92747), 65 Defias chain -> Wiley
(Redridge) etc. Then Redridge II (119 turn-in, 121->143/144 messenger chain, lake 125/3741, murlocs
150/127, gnolls 124/89, Blackrock 20/98387) ~19-22.
ALLIANCE 15-20 XP GAP: Darkshore (mobs 11-20) is the main extra safe content. Boats (SPF Routes.lua):
Menethil<->Auberdine (295), Menethil->Southshore->Auberdine (11167, Forever-new), Rut theran<->Auberdine
(293), Menethil<->Theramore (292), Alliance zeppelin 11398 (EK 544,424 <-> Kalimdor -802,366; Forever-new,
investigate). Problem: Menethil via Wetlands road passes Dragonmaw 19-21 -> do Darkshore at ~18+ or
find a safer route (new zeppelin?). Night Elves do Darkshore naturally 11-16.
NOT STARTED: Night Elf, Skyborne-A, all Horde, 20-60 both factions.

## Status update (2026-11-30, session 1 cont.)
Alliance EK chain now: A01..A14 (Human ~1 -> 20.7). Order: A10 Westfall II -> A11 Darkshore (via Wetlands
road + Menethil boat; NE skip travel steps) -> A12 Loch Modan II -> A13 Redridge II -> A14 Westfall Defias
+coast. A14 #next "21-24 Duskwood (Safe)" (TODO). Margins 16-21 mostly 2 (user ok).
NEXT: Alliance 21-30: Duskwood I (Darkshire north road mobs 18-22), Ashenvale (Astranaar 18-25),
Wetlands (Menethil 20-25), Hillsbrad/Southshore. Then NE + Skyborne-A starts, Horde.

TOOL: tools/danger.py <A|H> <zone> [maxDanger] [radius] = per-quest real danger (max hostile mob level near
giver/ender/objectives, elites listed). Use it to pick zones. Findings at 21-23 (A): Ashenvale ~25k XP danger<=22,
Stonetalon ~19k, Wetlands/Darkshire delivery chains danger ~0-1. DUSKWOOD IS DANGEROUS on Forever: new wandering
"Lost Stalker/Watcher/Knight" 24-25 and "Disturbed Ghoul" 30 all over (even near Jitters/Abercrombie/Lars) ->
Duskwood at 26+. A14 #next should become "21-24 Ashenvale (Safe)" (via Menethil boat->Auberdine->south road).
A15 Ashenvale I written (20.7->21.5, margins 0-1: naga/murlocs 18-21). Deferred Ashenvale: 1033 Elunes Tear (21-23),
1034 Stardust (22-24), 1025/1054 Raene later parts, 1009 Ruuzel, 1134 Pridewings. A15 #next "22-25 Stonetalon Mountains (Safe)" TODO
(1070->1085 Kaela/Gaxim, 1056 Albagorm, Windshear covert ops 1079/1080, 1071, 1093, 1075-1077, 1090-1092; danger 19-22).
A16 Stonetalon (Windshear) 21.5->21.9. Sim fix: objective counts capped <=40 ("Super Reaper 6000" bug).
NEXT: A17 "23-26 Wetlands (Safe)" (A16 #next). danger.py shows many Wetlands quests danger~1 but CAUTION: collect
quests whose item droppers are missing in Questie look safe falsely -> verify each (e.g. 293, 322, 98197, 98221).
Carry-over quests in log: 1075 Scroll from Mauren (SW Mage Quarter, Collin Mauren 53.0,86.6) -> 1076 Dust Devils
(Westfall 18-19) -> 1077 back to Gaxim (Stonetalon).
A17 Wetlands I 21.9->22.8 (margins ~0: Bluegills/crocs/gnolls 20-22). Alliance 20-25 is the weakest band: all
remaining content is mobs 20-25. Total Human 1->22.8 ~15h sim. NEXT: 24-27 (A17 #next placeholder): SW turn-ins
(98190 Bolvar, 1075 Mauren->1076 Dust Devils Westfall 18-19 (safe XP!)->1077 Gaxim), Duskwood 26+ (Lost* 24-25),
Ashenvale II (Elunes Tear/Stardust/Raene 1025,1054), Hillsbrad/Southshore (danger tool showed 0 for 267 -> check zone id),
Wetlands II (Fire Taboo, raptors, oozes, whelps). Then NE/Skyborne starts and Horde.
A18 SW deliveries+Dust Devils 22.8->22.9; A19 Ashenvale II 22.9->~23.4. Hillsbrad SKIPPED for Alliance: Forever-new
"Tarren Mill Elite" (id 275089, lvl 55, Horde-friendly) spawn in a line from Tarren Mill into Southshore (event?
unverified; web search found nothing). A19 #next "24-27 Duskwood (Safe)" TODO: use Stalvan delivery chain (danger 1-15),
Doomed Fleet 270, Blessed Arm 322 (Wetlands?), Sirra 401; Lost* 24-25 wanderers everywhere.

## Session update (2026-11-30, later)
- FOREVER-NEW BOAT: Stormwind Harbor (SW 21.8,56.8) <-> Auberdine (Darkshore 30.5,40.9), SPF route 11616 Alliance.
  A11/A15/A19 now use it (no more Wetlands road run). A17 adds Menethil FP at start (boat Auberdine->Menethil).
- Missed SW->Auberdine deliveries 97926/97894 added (A10 SW end, A11 Auberdine).
- A18 SW deliveries+Dust Devils (22.8->22.9), A19 Ashenvale II (22.9->23.2). Hillsbrad skipped (Tarren Mill Elite 55).
- NIGHT ELF: A20 Shadowglen 1->4.8, A21 Teldrassil 4.8->~9.5 (Oracle Glade added; Rut theran quests optional
  at 10+), boat Rut theran->Auberdine->SW harbor, then variants: A02 "9-11 Elwynn Forest West (Night Elf)"
  (9.5->11.1) -> A04 "11-12 Dun Morogh West (Night Elf)" (->12.5) -> A05 Elwynn East -> shared chain.
  A04 conditions now Human/NightElf for tram steps, Dwarf/Gnome for Coldridge follow-ups.
- NEXT: Skyborne-A Zephras Isle (uiMap 2521, danger <=13, 91 quests ~44k XP; free RXP guide leaves to SW at 13
  via "13-15 Westfall") -> join at Elwynn East/Dun Morogh East. Then A 24-27 Duskwood. Then all Horde.

- SKYBORNE-A: A22 Zephras 1->7.7, A23 Zephras 7.7->12.5 (exit: What Comes Next -> zeppelin S dock 65.8,83.4 ->
  Dalaran (Alterac uiMap1416, Denaaris 12.3,56.3) -> Skyborne portal -> Bolvar 94947) -> A02 variant
  "12-13 Elwynn Forest West (Skyborne)" (->13.4) -> A05 Elwynn East (->14.5) -> shared chain.

- A24 Duskwood delivery tour (Stalvan chain to part 97, crab cakes, Jitters, messenger 145/146) 23.2->~23.6;
  Night Watch optional at 24+. A24 #next "25-28 Next zone (coming soon)" TODO. Alliance 23-30 remains thin:
  candidates Wetlands II (gnolls/raptors/oozes 22-26), Ashenvale III (furbolgs 23-25, elementals), STV north
  (Nesingwary 30?), Thousand Needles (A via Thalanaar?), Duskwood mid (Lost* 24-25). Then Horde side entirely.

## HORDE (started 2026-11-30)
Group "Forever Safe Leveling (H)". Blocks: DS=Durotar South (5-9), DN=Durotar North (TODO: Echo Isles 8-10,
Razormane W 8-10, Skull Rock/Burning Blade 8-11, Spitelash 9-11, Thunder Ridge 9-11, Drygulch), TS=Tirisfal Brill
(5-9), TN=Tirisfal North (TODO: Agamand 9-11, Scarlet captains 11-12, Bandarion 10-12, Garren 9-11), Mulgore TODO.
Routes: Orc/Troll H01 Valley(1-5.35) -> H02 DS (5.35-8.25) -> H04 TS variant (8.3-10.3) -> DN -> Barrens.
Undead H03 Deathknell (1-4.96) -> H04 TS (4.96-8.4) -> H02 DS variant "9-11 Durotar South (Undead)" -> DN.
Tauren: Narache -> Mulgore -> H02 DS variant (Tauren) -> DN -> Barrens. Skyborne-H: Zephras (H variant TODO).
HORDE 1-13 DONE (sim, Warrior):
- Orc/Troll: H01 Valley 1-5.35 -> H02 DS 5.35-8.25 -> H04 Tirisfal Brill variant 8.3-10.3 -> H05 DN 10.3-12.46
- Undead: H03 Deathknell 1-4.96 -> H04 Brill 4.96-8.4 -> H02 DS variant 8.4-10.0 -> H05 DN ~10-12.2
- Tauren: H06 Narache 1-5.09 -> H07 Mulgore 5.1-7.8 -> H08 Mulgore North 7.8-10.43 (Galak at end; road to
  Crossroads FP + Org) -> H02 DS variant 10.4-11.54 -> H05 DN 11.2-13.1
- H05 #next "13-16 The Barrens (Safe)" TODO. Skyborne-H TODO (Zephras H variant of A22/A23; check H quest ids).
- Not covered yet in Horde: Tirisfal North (Agamand/Bandarion/Scarlet captains 9-13) -> could be inserted for
  Undead/Orc at 12-14 before Barrens for margin. Silverpine (10-20) is a Horde alternative to Barrens.
- SKYBORNE-H DONE: A22/A23 are now faction-aware (per-line << Alliance/<< Horde) and registered twice via
  build.py faction-override variants ("#variant Horde Skyborne | name | next" swaps header + group to (H)).
  Horde differences: 92598 Skysight (vs 92597 leylines), 92514/92595/94411 Windshapers (vs 93461/92596/94413),
  92579->92700 Ayessa, 92708, Broken Construct 93735/93737/93738, 93736 Unwelcome Spirits, 93746 Firm Response,
  93740 Blood for Blood, 92871, 92646, 93836, 93090, 95349 skycutter -> Mulgore (Alaana 33.4,22.6) -> TB FP ->
  Crossroads -> "13-16 The Barrens (Safe)". No Missing Scholar/Unwelcome Visitors/Stolen Supplies for Horde.
  Note: Questie race masks for 92700/92646 read 32 (Tauren) - likely data quirk; treated as Horde Skyborne.
  Sim: A 1->7.7->12.6, H 1->7.7->12.6.

- BARRENS: H09 "13-16 The Barrens (Safe)" part 1 written: 12.5->15.0 (1.5h). Crossroads hub, Razormane, Forgotten
  Pools, Kolkar west (855), Org wind-rider errand, Ratchet (pirates, parts, deliveries), Samophlange north (gate 15).
  Skipped: 848 Fungal Spores (WC entrance elite Deviates), 924 Demon Seed, Echeyakee/Scytheclaws (16-18), Stolen
  Booty/Longshore (deep pirate camp), harpies 867 (14-18), Vrang (18). H09 #next "16-20 Next zone (coming soon)".
  Danger tool now ignores critters/neutral guards (IGNORE set) and implausible level ranges (Forever-new NPCs lack
  faction data). Theramore Elite (55, Alliance) guard Northwatch area 63-64,58-59 -> avoid.
  NEXT Horde: Barrens part 2 (16-19: harpies 867/875, Stagnant Oasis 877/880, Echeyakee 881/905, Kolkar 850/851,
  pirates 888/895, Samophlange 902 turnin, raptor horns 865, Vrang chain, Thunder Lizards south) then Stonetalon/
  Silverpine/Hillsbrad (Horde) etc.
- H10 Barrens part 2 "15-18 The Barrens (Part 2)": 15.0->16.2 (Stagnant Oasis/snapjaws, Barak, harpies 14-16,
  Vrang lion hides + traps + hermit, Samophlange turnin, Stolen Booty + Longshore (gate 16)). DEFERRED to Barrens III
  (~19): Echeyakee 881 -> 905 Scytheclaws + 865 Raptor Horns, 875 Harpy Lieutenants (log), Verog 851, Adamore 95621.
  H10 #next "18-21 Next zone (coming soon)". Suggested next Horde zone: SILVERPINE (Sepulcher; mobs 10-20, lots of
  safe content at 16 = margin 3+), then Barrens III/Stonetalon (Sun Rock)/Ashenvale (Splintertree)/Hillsbrad.
- H11 Silverpine "16-18 Silverpine Forest (Safe)": 16.2->17.35 (Sepulcher hub, Dead Fields, Ivar Patch escort + worg
  hearts, Moonrage north, Decrepit Ferry, Grimson, Dalaran crate, UC/Brill delivery loop). FOREVER: ALL Pyrewood
  villagers + council are ELITE (13-15) -> Pyrewood Ambush, Arugal 99/98298, Recipe for Death 450 optional/skipped.
  Skipped: Wild Eyes/Ivar chain (murloc eye data unreliable), Rot Hide Ichor (16-19 Fenris), Ambermill (22).
  SIM FIX: --sim skip now applies to whole step (lookahead). Northshire re-sims 5.55 (Narf skipped properly).
  H11 #next "17-20 Next zone (coming soon)". Next Horde: Stonetalon (Sun Rock) / Barrens III / Ashenvale Splintertree.
- H12 Stonetalon "17-19 Stonetalon Mountains (Safe)": 17.35->18.0 (Makaba/Seereth at Barrens W border 35,28; Grimtotem
  14-15 near Camp Aparaje + Kaya escort; Blood Feeders (Malaka Jin); Sun Rock FP/hearth; Cycle of Rebirth + New Life;
  Boulderslide crystals (gate 18)). Carried to Barrens III (~19-20): Grundig 6629 (18, Aparaje), Kaya s Alive 6401
  (Sun Rock), Goblin Invaders 1062 (loggers 18-19), Report to Kadrak 6542, plus deferred Echeyakee/Scytheclaws/
  Raptor Horns/Harpy Lieutenants/Verog. Skipped: Earthen Arise (Goggeroc 20), Arachnophobia (Besseleth 21).
  H12 #next "19-21 Next zone (coming soon)" -> Barrens III.
- H13 Barrens III "18-20 The Barrens (Part 3)": 18.0->18.9 (Echeyakee, Wizzlecrank escort Ignition/Escape, Kadrak
  deliveries, harpy Slayers, Scytheclaws + horns, Beaten Corpse (Lost in Battle), Taurajo FP + Blood Shards; Tribes at
  War optional 19+; Olgra raiders note 20+; Adamore optional). Still not done: Grundig 6629/Kaya 6401/Goblin Invaders
  1062 (Stonetalon), Verog 851, Ishamuhale chain, Thunder lizards 907, Serena 876, Warsong Reports 6543.
  H13 #next "20-22 Next zone (coming soon)". Horde total ~1->18.9 in ~9h sim.
  NEXT Horde 19-25 candidates: Ashenvale (Splintertree; Horde), Hillsbrad (Tarren Mill), Thousand Needles, Stonetalon II.
- H14 Stonetalon II "20-22 Stonetalon (Part 2)": 18.9->19.48 (Ziz delivery, Kaya turnin, Windshear loggers+operators,
  Grundig, Makaba/Seereth turnins, Elder Crone TB). Thin. User chose Stonetalon II then Ashenvale, but Horde Ashenvale
  is 23-27 (margins -3 at 19.5). Remaining 16-20 content is in the Barrens south (Taurajo): Tribes at War 878,
  Ishamuhale 882 (via 3261 Jorn), Thunder Lizards 907 (Stormsnout 18-19), Thunderhawk 913, Olgra 95774, Verog 851,
  Hezrul 852, Consumed by Hatred 899, Serena 876, Warsong Reports 6543 -> proposed "Barrens IV" before Ashenvale.
- H15 Barrens IV "19-21 The Barrens (Part 4)": 19.48->20.37 (Jorn chain: Ishamuhale -> Stormsnouts -> Thunderhawk hatchling
  -> Mahren delivery; Olgra raiders; Verog -> Hezrul; ends with Ashenvale Hunt delivery). Margins 0-1.
- H16 Ashenvale I "21-24 Ashenvale (Safe)": 20.37->20.91 (Splintertree FP + hunt turnin, Vaxug bears/stags 21-22 + eye
  escort (Forever-new), Zoramgar FP/hearth, Zoram naga 18-21, Vorsha optional 22+). HORDE 20-25 SAME PROBLEM AS
  ALLIANCE: remaining content 23-27. Horde total ~1->20.9 ~11h sim. H16 #next "22-25 Next zone (coming soon)".

## POLICY 21-30 (user: "as safe as possible without huge waste of time; no excessive grinding; route in more
## quests from other places") - decided 2026-11-30
- Packs/normal mobs: <= player-1 (prefer -2+). Never packs at/above player level.
- Single named mobs / escorts: player level OK with warning + "pull alone" note.
- Quests needing tougher mobs: defer (revisit later) or #optional with .xp <N,1 gating.
- Grind gates only if short (<~10 min). Bigger gaps -> route in quests from other zones/continents.
- Mention (not counted in sim): campfire rested XP, XP food.
- H17 Silverpine II "21-22 Silverpine Forest (Part 2)": 20.9->21.26 (Rot Hide Ichor shore 16-19, Ambermill pendants
  14-18 + Watching the Roads 18-20, UC delivery loop; Weaver optional 22+; Beren s Peril optional). Excluded: Fenris
  Isle (Thule 24 elite), Offering quests (elite spirits), A Husband s Revenge (elite Sons of Arugal), Resting in Pieces.
  PACE NOTE: Horde 21+ guides yield ~0.3-0.9 lvl each; remaining Horde content is 22+. Next Horde: Stonetalon III
  (Windshear mine 21-22 Gerenzo, Further Instructions 1095 delivery, sap beasts 22-23), Barrens V south (Field to Clear,
  Wrongly Blamed, Gann s Reclamation 21-23), then Ashenvale II (23-26) ~23-24, Hillsbrad/1K Needles ~25.
- H18 Stonetalon III "22-24 Stonetalon (Part 3)": 21.26->21.47 sim (quest 4600 + travel; the Piznik defense wave
  kills, Windshear Diggers/Overlords 21-22 and Geomancers 20-21, are NOT counted by the sim, so expect about +0.1).
  The route is Sepulcher -> UC -> zeppelin -> Org -> fly to Sun Rock -> Ziz (1095) -> Piznik defend (1090/1092) -> fly to Camp Taurajo.
  Arachnophobia (Besseleth 21) and Earthen Arise (Goggeroc 20) are ELITE in QuestieDB (rank 1), so they are #optional and sim-skipped.
  Jin'Zil's Forest Magic was dropped: Mirkfallon/Cenarion mobs nearby are 26-30 (d27). The guide ends at Camp Taurajo, and its
  #next is the placeholder "22-24 The Barrens (Part 5)". Note: tools/pool.py lists the unused quest pool by danger.
- H19 Barrens V "22-24 The Barrens (Part 5)": 21.47->22.1 sim. Route: Taurajo -> Ratchet (turn in Deepmoss Eggs 1069, accept Miner's Fortune
  896) -> Crossroads, set home here (Consumed by Hatred 899, Serena 876, Stolen Silver 3281) -> Serena 20 -> Walton/Terry 19
  (95508) -> Kadrak accepts The Warsong Reports 6543 (messengers are in Ashenvale; do them in Ashenvale II) -> Sludge Fen
  emerald (14-18) -> Darsok -> Stolen Silver (58,54; warn: Northwatch elites 55 to the east) -> Ratchet -> hearth -> Gazrog
  -> Bristleback tusks (16-20) -> Mankrik.
  Also added: H15 accepts 1069 at Mebok, and H18 collects the eggs (Stonetalon 62.1,56.7, spiders 17-18).
  Deferred (d23-25, retry at ~24): Field to Clear 98093, Wrongly Blamed 97250 (the Outraged Pillager is ELITE), Egg Hunt 868,
  and Shredding Machines 1068. Skipped: Guns of Northwatch / Free From the Hold (elite 55 guards), WANTED: Bruuz (elite),
  Smart Drinks (elite ectoplasms), Counterattack! (elite).
  NEXT for Horde: "23-25 Ashenvale (Part 2)" (placeholder #next), starting at ~22.1. It will need more 22-23 content
  routed in (Hillsbrad? Thousand Needles 1K Needles r23+ deliveries 4542/5881).
- 22-24 GAP (2026-11-30): I checked every zone. Hillsbrad is unsafe for Horde too: Forever's "Southshore Defender" (lvl 55,
  hostile, 38 spawns) stands on the Tarren Mill road and inside Tarren Mill. Riverglades and Shen Dralas (Forever zones)
  are 35+. Unused quests that are safe at 22-23 come to only about 15k XP: Letter to Jin'Zil 1060 (now accepted in H19),
  A Husband's Revenge 530 + Stop the Spread 98299 (south Silverpine 45,85; elite Sons of Arugal roam), UC Prompt Potion
  Runner 97891 / Unending Torment 97290, Pigments for Paints 97538, Needles deliveries 5881/4542, then Egg Hunt 868 and
  Shredding Machines 1068 at 23. Reaching 24 needs about 54k XP. Later (~26): Betrayal from Within 879/906 (Lok Orcbane 25).
  The Warsong Reports were removed from H19: the Outrider stands at Ashenvale 81.8,53.5 next to lvl 41 "Dreamfire" mobs.
  User: "route in more quests, add whole zones if needed". Waiting on the user's decision for the remaining gap.
## POLICY 22-25 (user decided 2026-11-30: "Quests, then level mobs")
- Do every leftover safe quest first. After that, quest mobs AT player level are OK when they are spread-out beasts/elementals
  or single named mobs pulled one at a time. Humanoid camps (furbolg villages, Alliance soldiers, centaur camps) still need
  player >= top mob level + 1. Elites stay optional. The sim's SAFETY warnings for this band are expected.
- Reading of the 22-25 policy (my call, reported to the user): humanoid camps are OK once the player reaches the camp's LOWER
  level (Thistlefur 23-24 -> 23). Dense caves (Thistlefur Hold) wait until the TOP level (24).
- H20 "22-23 Stonetalon & Southern Barrens": 22.12 -> 23.0. TB Pigments accept -> Sun Rock -> Mirkweed (Mirkfallon Lake) ->
  Windshear -> Seereth (accept Shredding Machines) -> Jin'Zil (letter) -> XT:4/XT:9 (23, named) -> Seereth -> Crossroads
  (Egg Hunt) -> Taurajo -> silithid mounds (20-22) -> Field to Clear (beasts 22-23) -> GRIND GATE to 23 at Sulhasa's
  beasts (sim grind=40; sim uses lvl-3 mobs and reaches 22.81, but at-level beasts give about 35% more) -> hearth -> Korran.
- H21 "23-25 Ashenvale (Part 2)": 23.0 -> 23.34 sim. TB Pigments turn-in -> Zoram'gar (Thistlefur 216, Troll Charm 6462) ->
  Thistlefur Village (23-24) -> [Troll Charm in the Hold + Ruul escort, optional at 24, sim-skipped] -> hearth -> fly
  Splintertree -> Stonetalon Standstill (elementals 23-25) -> Mastok. #next is the placeholder "25-28 Next zone (coming soon)".
  Still deferred: King of the Foulweald (24-27 camp), Wrongly Blamed (elite Pillager), Torek's Assault, Outrunners, Warsong
  Supplies, Satyr Horns. NEXT: 23.3 -> 25. Candidates: Thousand Needles deliveries (5881 Sun Rock, 4542 Great Lift, r23) and
  Needles 25+, Betrayal from Within 879/906 at ~25.
- H22 "23-25 Stonetalon & Bael Modan" (displayed as 23-24): 23.34 -> 24.13 sim (~73 min; kill XP is about half of it).
  Route: Splintertree -> Sun Rock (Bloodfury Trinkets 86576 on harpies 23-25, Elemental War 6393 on flame spirits 23-24),
  hearth Sun Rock -> Taurajo (Weapons of Choice 893, Betrayal 879) -> Gann's Reclamation 843 (21-23) -> Kuz 21 / Nak 23 and
  Razormane items -> xp 24 gate (sim reaches 23.92, about 3 min short) -> Revenge of Gann 846 (soldiers/riflemen 23-25) -> Warfrenzy
  shield -> [Lok 25, flying machine 849: optional at 25, sim-skipped] -> hearth Taurajo -> turn-ins.
  NEW HAZARDS: Razorfen Kraul elites 33-34 (Battleguard/Thornweaver/Death's Head) at Barrens 46-49,88-96, just south of
  Bael Modan and around the Great Lift road, so Calling in the Reserves 5881 is skipped. Silverwing elites 25 at Ashenvale
  73-74,72-75 (the Outrunners spot) and 59-61,70-73 (the Sacred Flame moonwell), plus Severed Druids 28 at 75-78,73-76, so
  Outrunners 6503, Torek 6544 and Sacred Flame 1195 are skipped. Thousand Needles: Forever "Ravaging" elementals 38-40 elite
  and Ailgrha Splittusk 38 elite around the central Needles (35-43,35-39), and the lift->Freewind road has 25-27 mobs.
  NEXT (24.1 ->): Lok 879/906 at 25, flying machine 849 at 25, Harpies Threaten 6282 (25-26), Cenarius' Legacy 1087 (23-25
  camp), King of the Foulweald 6621 (needs 216 + accept at Zoram'gar), Troll Charm/Ruul at 24, Pacify the Centaur (Galak 24-26).
- H23 "24-26 Stonetalon & Ashenvale" (displayed as 24-25): 24.13 -> 24.68 sim (~62 min). Crossroads -> Malaka'jin (accept Jin'Zil's
  Forest Magic 1058) -> Webwinder Path -> Sun Rock (Cenarius' Legacy 1087, hearth) -> coursers/sap beasts/fey dragon/twilight
  runners + druid camp (23-25) -> hearth -> Braelyn -> Malaka'jin turn-in -> Crossroads -> fly Zoram'gar (King of the Foulweald
  accept, Troll Charm) -> Thistlefur Hold (Troll Charm + Ruul escort, 23-24) -> hearth -> fly Splintertree (Yama) -> [King of
  the Foulweald optional at 26]. Harpies Threaten SKIPPED: "Primordial Anomaly" (lvl 25 ELITE, 16 spawns) at Stonetalon 32-33,69.
- H24 "25-27 Southern Barrens & Thousand Needles" (displayed as 24-25): 24.68 -> 25.08 sim (~31 min + about 5 min at the Lok gate).
  Taurajo -> flying machine 849 (camp rule at 24) -> Great Lift -> Message to Freewind 4542 -> Freewind (FP, hearth) -> Pacify the
  Centaur 4841 on the EAST Galak camps (x>43) -> hearth -> fly Taurajo -> Lok 879 (xp 25 gate) -> Mangletooth -> Crossroads 906.
  Needles hazards: Forever Shaman-ritual elementals ("Ravaging" 38-40 elite + Ailgrha Splittusk 38 elite) spawn at Needles x33-41,
  y33-45; third-party guides describe them as the event waves (epiccarry/expcarry), but they are treated as always there. Razorfen
  Downs undead 34-37 at Needles ~55,40 (so Test of Faith 1149 is skipped). Galak Hold north of the road (26-30).
  NEXT: 25.1 -> 27+: Thousand Needles from Freewind (Alien Egg at 26, Free at Last 4904, Wind Rider 4767, Stolen Freewind
  Supplies 98069 / Stop the Screeching 98070 at 28-30, Homeward Bound 4770), plus King of the Foulweald at 26. Pace is still
  ~0.4-0.6 lvl/hour.
## POLICY 25-30 (user chose 2026-11-30: "Allow +1 in Needles")
- Spread-out beasts and single named mobs may be 1 level ABOVE the player. Camps of humanoids at player level or lower.
  Elites stay optional. Target is about 20-30 min of grinding in total for 25-27.
- H25 "25-27 Ashenvale, Needles & Barrens" (#name matches H24's #next): 25.08 -> 25.6 sim + gate. King of the Foulweald (Murgut 26)
  -> Zoram'gar -> Freewind (Alien Egg 4821, accept Serpent Wild 4865) -> Taurajo -> Tear of the Moons 857 (Feegly 49,86 next to
  RFK, strongbox in the Bael'dun keep) -> xp 26 GATE (sim reaches 25.3, so about 24k XP = ~55-60 min of grinding) -> Ratchet: Isha Awak 873 (27) ->
  Sun Rock -> Gerenzo 1096 (27; a lvl 40 "Compact Harvest Reaper" is near Windshear Mine) -> fly Freewind.
  #next placeholder: "27-29 Thousand Needles West" (Free at Last 4904, Serpent Wild delivery, Wind Rider 4767 at 28,
  harpies 98069/98070, Arnak 5147, Steelsnap 1131; Mulgore Forever "Gloomrise" quests 96241/96259/96260 at 28-30).
- HILLSBRAD RE-CHECK: the games.gg Forever Hillsbrad guide (third-party, 2026-09-22) treats Horde Hillsbrad as normal 20-30 content
  and never mentions lvl 55 guards. The Questie "spawns" for Southshore Defender / Tarren Mill Elite form LINES along the road
  from Southshore to Tarren Mill (50,69 -> 51,47 -> 55,31 -> 59-62,19-22), which looks like a recorded PATROL ROUTE, not standing
  guards. If an in-game check shows they only patrol or are an occasional raid, Hillsbrad's ~98k XP of Horde 20-30 quests fills
  the 22-28 gap. User asked to verify this in game.
- HILLSBRAD LOOKED UP (2026-11-30, Wowhead Forever pages rendered in the browser):
  * Southshore Defender (275086): lvl 55, humanoid, NOT elite (classification 0), patch 1.60.1. Wowhead (sniffed) shows 3 spawns at
    Southshore's north edge: 49,64.2 / 52,57.9 / 52.8,58. Abilities include Strike, Dazed, Shoot (ranged).
  * Tarren Mill Elite (275089): lvl 55, NOT elite, react A (hostile to Alliance). Wowhead shows 6 spawns IN Tarren Mill (61,17-24).
  * So both are TOWN GUARDS. Questie's extra positions along the road (x49-55, y30-69) and of Defenders inside Tarren Mill come from player
    sightings, which suggests the guards sometimes walk the road / fight each other (a "Battle of Hillsbrad" world PvP video exists but
    could not be read). Plan if Hillsbrad is used: stay off the TM-Southshore road corridor, never approach Southshore, cross the
    corridor only in the north (y<30) and only quickly.
- REWORK (user: "Yes, use Hillsbrad"):
  * NEW H25 "25-26 Hillsbrad Foothills": 25.08 -> 25.91 sim (~70 min). Crossroads -> TB (Forsaken Aid 1064 -> Journey to TM 1065)
    -> Org -> zeppelin -> UC -> Sepulcher -> Lesh (Time To Strike 494) -> past the farms, crossing the road once at ~51,27 -> Tarren Mill
    (FP, hearth; accepts 527/1066/496/498/549) -> farms (527) -> hearth -> 528/546/98094 -> south fields (peasants + skulls) -> hearth
    -> 528 turn-in -> east: gray bears/creepers (496), Durnholde (549, 1066 vials, 498 jailors/cells, skulls) -> Masoj (98094)
    -> hearth -> turn-ins (546, 549, 498, 1066 -> 1067, 496 -> 499 Umpi) -> fly UC -> zeppelin -> TB (1067; accept 1086).
    Skipped: 529+ Battle of Hillsbrad (blacksmith 26, then toward Southshore), Valuable Vantages 98095 (Alterac peak has 33-34
    lions), Elixir of Pain 501 (lions along the corridor), Infiltration 533 (34). Hazards noted: Dalaran ruins NW (Kirin Tor 55,
    Arcane Sentry 55 elite at ~28-32,22-26), Darrow Hill yetis 30-31 (40-44,24-32).
  * Old H25 renamed to H26 "26-27 Ashenvale, Needles & Barrens": now starts in TB, 25.91 -> 26.47 sim. The xp 26 gate is met (26.12).
    It now includes The Flying Machine Airport 1086 (Venture Co. Copter Pad, Stonetalon 66.5,45.5) and a TB turn-in before Freewind.
  * H24 #next -> "25-26 Hillsbrad Foothills". Build: 60 guides, audit OK.
  POSSIBLE FOLLOW-UP: Hillsbrad's 20-23 content (Durnholde Syndicate 20-22, gray bears) could also replace the 40-min grind
  gate in H20 (22-23) if the Hillsbrad visit were split earlier. Not done yet.
- HILLSBRAD SPLIT (user: "Yes, split Hillsbrad"):
  * H20 grind gate removed (it now ends 22.12 -> 22.48 at the Crossroads) and #next -> "22-23 Hillsbrad Foothills (Part 1)".
  * NEW H20b "22-23 Hillsbrad Foothills (Part 1)": 22.48 -> 23.53 sim (~63 min). TB (Pigments turn-in moved here, Forsaken Aid ->
    Journey to TM) -> UC -> Sepulcher -> Lesh -> Tarren Mill (FP) -> farms 527 -> skulls 546 / Syndicate 549 / vials 1066 / bears 496
    -> xp 23 gate (met, 23.13) -> jailors/cells 498 -> TM turn-ins -> UC -> TB (1067, accept 1086).
  * H21 now starts in TB (fly Zoram'gar). The Pigments turn-in was removed from it.
  * H25 rewritten as "Hillsbrad Foothills (Part 2)" (25.45 -> 25.89, ~34 min): Crossroads -> Org -> UC -> fly TM -> 528 peasants,
    501 Elixir of Pain (lions west of the road) -> 529 blacksmith (Verringtan 26) + 502 Stanley -> 98094 Masoj -> UC -> TB.
  * Chain sim (Orc Warrior): H20 22.12->22.48, H20b ->23.53, H21 ->23.79, H22 ->24.53, H23 ->25.08, H24 ->25.45, H25 ->25.89,
    H26 ->26.45. Every xp gate is met by quests alone; no grinding remains in 22-27.
- H27 "27-29 Thousand Needles West" (displayed as 26-27 ... & Gloomrise): 26.45 -> ~27.45 with the gate (sim without grinding: 26.94; ~31 min
  questing). Freewind (hearth; Wind Rider 4767, WANTED Arnak 5147) -> road to the lift -> Whitereach (Serpent Wild 4865 turn-in)
  -> XP 27 GATE (sim reaches 26.49, so about 18.5k XP = ~40 min on Pesterhide Hyenas 26-27 / Crag Stalkers) -> Highperch eggs (wyverns 28-29)
  -> Darkcloud: Free at Last 4904 escort -> [Arnak 29 optional at 28] -> hearth -> turn-ins -> fly TB -> Mulgore Gloomrise
  (Forever, 27-29 spiders): 96241 / 96259 / 96260. Skipped: Sacred Fire (agave in the ritual area), Hypercapacitor Gizmo (elite
  panther), Homeward Bound (Rok'Alim 30 elite on the path), The Broodmother 96261 (30 elite), Stolen Freewind Supplies /
  Stop the Screeching (harpy camp 28-31) -> next part at 29-30.
  REMAINING HORDE POOL for 27-30: Arnak 5147 (28), Ordanus 1088 -> The Den 1089 (29; Ashenvale 62,51 + Stonetalon), Elixir of Agony
  509/513 (Hillsbrad gnolls 26-28) -> 515/517/524, Dangerous! 567, Steelsnap 1131 (30), harpies 98069/98070, A New Ore Sample 1153
  (Gravelsnout 28-30), Shimmering Flats (30+), Satyr Horns 6441 (Xavian 28-30 camp), Warsong Supplies 6571.
- H28 "27-29 Hillsbrad, Ashenvale & Needles": 27.45 -> ~28.4 (sim 27.94 + the gate). Mulgore -> TB -> Org -> UC -> fly TM: Elixir of
  Agony 509 (Mudsnout blossoms; gnolls 26-28, east of the road) -> 513 accept -> cross at 51,27 -> Dangerous! 567 (Wilkes 25, Kalaba 25,
  Horrace 26 in Hillsbrad town; Magistrate 30 avoided) -> XP 28 GATE (sim 27.55, so ~17.5k XP = ~35 min on Hillsbrad Miners 26-27
  outside Azurelode) -> Miner Hackett 29 -> hearth -> TM -> UC (513 turn-in) -> Org -> Sun Rock (Ordanus 1088) -> Splintertree
  -> Raynewood Retreat (Ordanus 29) -> Sun Rock -> Taurajo (accept A New Ore Sample 1153) -> Freewind (hearth) -> Arnak 29 ->
  Gravelsnout Diggers (ore) -> hearth -> Arnak turn-in. The Den 1089 skipped (elite druids/dryads 25-29 at the Talon Den).
  Grinding in 25-30 so far: H27 ~40 min + H28 ~35 min.
  NEXT 28.4 -> 30: ore turn-in (Taurajo), Steelsnap 1131 (30, Needles 17.8,19.8 among Galak 26-28), Freewind harpies 98069/98070
  (camp 28-31) at 30, Hillsbrad 532/539 (Magistrate/Bonds 30, named) at 29, 515 (Torn Fin 31-32) at 31, Satyr Horns 6441 (30).
  At 29 the +1 rule opens 30-level zones: Shimmering Flats, STV (Grom'gol), Desolace, Arathi (Hammerfall) - research needed.
## ELITE RULE (user, 2026-11-30): only skip for elite PACKS or an elite BOSS right on the objective; a lone elite patrol or
## elites 50+ yd away are fine (warn in the step). Saved to memory as elite-avoidance-rule.
- Re-measured the elite-based skips (yards from objective spawns to elite spawns):
  ADDED BACK: Guns of Northwatch 891 + Free From the Hold 898 -> H19 (Theramore Elites stand in the SE corner 63-64,58-59; nearest objective
  95 yd; escort start 234 yd); Ashenvale Outrunners 6503 -> end of H23 (2/20 spawns within 50 yd of Silverwing Outpost);
  Calling in the Reserves 5881 -> accepted in H23 (Sun Rock), delivered in H24 (Grish at the lift bottom); Harpies Threaten 6282 -> H26
  (median 58 yd from the Primordial Anomalies, pull away; Ripper is a lone patrol); Grimtotem Spying 5064 -> H28 (74 yd; ritual
  elementals are event-only); Homeward Bound 4770 -> H27 (Rok'Alim/Heartrazor are lone patrols).
  STILL SKIPPED (elites on top or the objective itself is elite): Stop the Spread / A Husband's Revenge (Sons of Arugal 3-12 yd), Sacred
  Fire / Sacred Flame moonwell (2-17 yd), The Den, Torek's Assault, Wrongly Blamed (Pillager elite), Counterattack, Bloodfury
  Bloodline, Hypercapacitor Gizmo, Broodmother, Pyrewood, Beren's Peril, Fenris Isle.
- New chain sim (Orc Warrior): H18 21.26->21.47, H19 ->22.29, H20 ->22.65, H20b ->23.66, H21 ->23.92, H22 ->24.65, H23 ->25.28,
  H24 ->25.69, H25 ->26.12, H26 ->26.77, H27 (gate 27 at 26.81, ~7k XP / ~15 min) -> ~27.5, H28 (gate 28 at ~27.6, ~15k XP / ~30 min)
  -> ~28.4. Total grinding 21-28: ~45 min (was ~75).
- H29 "28-30 Needles, Hillsbrad & Freewind" (displayed as 28-29): 28.4 -> ~29.6 (sim 29.0 + the gate). XP 29 GATE at the start (sim 28.4, so ~25k XP
  = ~35-40 min on Needles Cougars 27-28 / Pesterhide Snarlers 28-29 east of Freewind; nothing left in reach is level 28) -> Taurajo
  (Ore 1153) -> Crossroads (Swarm Grows 1145) -> Org (Belgrom; 1146 accept, train) -> UC -> TM: Battle of Hillsbrad 532
  (Magistrate 30, councilmen, proclamation, registry) -> 539 (Foreman Bonds 30 + 10 miners) -> UC -> Org -> TB (Steelsnap 1131) ->
  Freewind (hearth) -> Steelsnap (30, NW canyons) -> Jandia harpies 98069/98070 (roost 28-31; allowed at 29 with warnings) -> Moktar
  Krin (1146 delivery, edge of the Flats) -> TB Steelsnap turn-in.
  Dropped after checking: Satyr Horns 6441 (Forever "Dreamfire" lvl 41 mobs mixed into the Xavian camp), Warsong Supplies 6571 (one item
  is in STV), The Lost Pages 6504 (no objective data; Gurda next to Silverwing Outpost), Hillsbrad 541/547 (Dun Garok elite dwarves).
  NEXT 29.6 -> 32: Shimmering Flats (Hardened Shells 1105, Load Lightening 1176, Rocket Car Parts 1110, A Bump in the Road 1175,
  Salt Flat Venom 1104, Nesingwary delivery 5762 -> STV), Org Alliance Relations 1431/1432 -> Desolace (Ghost Walker Post,
  Kolkar 30-32, Hatefury 31-33), Regthar Deathgate 1361 -> 1362, STV Grom'gol (Tiger/Panther Mastery 30-33), Hillsbrad 515->524
  (Daggerspine / Torn Fin 28-32), Arathi Hammerfall (32+).
- H30 "29-31 Shimmering Flats & Stranglethorn" (#subgroup 30-40): 29.6 -> 30.02 sim. TB -> Freewind -> Mirage Raceway (Rocket Car Parts 1110,
  Hardened Shells 1105, Load Lightening 1176, accept Nesingwary 5762) -> tortoises 30-31 -> scavengers 30-32 -> rubble -> turn-ins
  (+ Goblin Sponsorship 1178) -> hearth Freewind -> Ratchet (Gazlowe) -> Org (train) -> zeppelin -> Grom'gol (FP) -> Nesingwary
  (Welcome 583, Hemet 5762, Tiger 185 / Panther 190 Mastery 30-31) -> zeppelin back to Org.
- 30-32 PROBLEM: Desolace is NOT usable at 30-32. North (Thunder Axe Burning Blade 30-32 with Flameseer Dubelen 35 elite patrol; Sargeron
  Hatefury 31-33) is OK, but every giver is at Ghost Walker Post (52-56,53-60: Carrion Horrors 35-37 around) or Shadowprey (path past
  Ambereye 40-41 ELITES at ~30,66); the north->center road crosses 33-38 mobs. Desolace -> ~34+. Remaining 30-32 quests:
  STV Tiger/Panther 2 (32-33), Supply and Demand (crocs 30-31, Booty Bay), Arathi Hammerfall (Foul Magics 30-33, Raising
  Spirits 30-34), Helcular's Revenge (yetis 30-33), Family Tree 5361 (delivery) = ~18k quest XP vs ~98k needed for 30->32.
  Asked the user how to handle it (relax to +2, grind ~2h, or allow dungeon quests e.g. Scarlet Monastery).
## PLANNER (2026-11-30) - tools/planner.py: whole-world, travel-free feasibility planner
- User rules confirmed: only the monsters we FIGHT count (not quest-giver surroundings); elites matter only as packs/bosses on the
  objective; travel between zones repeatedly is fine; look for hearth opportunities.
- planner: objective mob level (+ guards within ~1.2 units of object objectives), escorts use area level, excludes dungeon/class/
  item-started/elite-objective/event quests and quests with missing objective data unless plainly a delivery.
  Usage: python -I tools/planner.py H <start> <end> <allow> [--list]; PLANNER_EXCLUDE=H27,H28 ignores those guides' quests.
- Results: 30-40 grind with perfect routing: +0 ~6.2 h, +1 ~2.9 h. 30-32.5 at +1: ~4-50 min. 26.5-30 at +1: ~72 min (current guides ~80,
  so near-optimal). 22-30 from scratch at +0: ~158 min.
- NEXT: write 30-32 from the +1 planner list (29.6 -> 32.4), routed by geography. Picks include: Elixir of Agony 515/517 (Hillsbrad),
  Helcular's Revenge 552/553, Stone Tokens 556, Prison Break In 544 (Hillsbrad/Dalaran); Foul Magics 671, Raising Spirits 672 (Arathi);
  Dustwallow Brackenwall chain 1238/1239/1240/1218/1268/1269/1251; Darkspear Islands 98906/98887 (Barrens); deliveries 1111/1112/1114/1115,
  1180, 1361/1362, 1431/1432, 5763; STV Supply and Demand 575, Singing Blue Shards 605; Desolace Carved Centaur Totems 93225, Clam Bait
  6142, Burning of Spirits 1435, Rackmore's Treasure 6161; Report to Helgrum 1420. REVIEW before use: The Den 1089 (elite druid packs),
  Satyr Horns 6441 (Dreamfire 41s), Warsong Supplies 6571 (STV item), Sacred Flame 1195 (moonwell beside Silverwing elites),
  My Little Friends 93176 (Swamp), Valuable Vantages 98095 (Alterac 33-34 lions) - planner can't see these hazards.
## NEW APPROACH (user, 2026-12-01): master quest table -> coverage audit -> router -> EasyQuest addon (/eq)
User rules: monsters we fight <= our level and >= our level-8 (unless a wanted chain); prefer 2-3 below; add zones if short;
then allow +1; then grind (and before grinding, loosen guard distance / low-level limit). Everything configurable in the GUI.
Rename addon -> EasyQuest, commands /eq and /easyquest. Router: precomputed cached route + dynamic re-routing (skips,
off-track), look-ahead >= 200 quests (to the end of chains), hearth cooldown, items to buy, chains, doubling back. Performance first.
DONE (phase 1-3):
- Forever quest XP formula found in Questie (Questie/Database/QuestXP/QuestieXP.lua, IsForever): mult = clamp(2*(ql-pl)+20,5,10)/10
  -> 100% to ql+5, 80%, 60%, then a 50% FLOOR (classic 10%); rounding 5/10/25/50. Buffs: Well-Rested sleeping bag +1%/stack
  (spell 429959). tools/xpmath.quest_xp updated (old sims undervalued gray quests).
- tools/luatable.py: parser for generated Lua data (SPF data, Questie drop tables).
- tools/zonegraph.py -> data/zonegraph.json: 50 zones (continent, level range, bounds), 84 zone borders (shared 64-yd cells from
  SPF ZoneCells), 67 flight nodes + 288 timed flight paths, 67 transport legs (boat/zeppelin/lift/tram, ride + avg wait), portals,
  dungeon entrances.
- tools/build_questdb.py -> data/questdb_{H,A}.json (+ .csv for review): 3926 Horde / 4241 Alliance quests with requirements
  (level, max level, races, classes, rep, skill, spell), chains (all/any prereqs, exclusive, breadcrumbs, next, parent/child),
  start/end givers with all spawns (zone, map %, world yards) and PATROL paths (100 Horde quests have patrolling givers),
  objectives (kind, target ids/levels/rank, parsed counts, wowhead DROP RATES -> kills needed, location clusters, vendors to
  BUY from), hostile monsters near objectives (hostility from FactionTemplate EnemyGroup; neutral mobs excluded), escort
  area levels, reward items, base XP + source, flags (repeatable, dungeon, escort, timed, event, item-started, elite target,
  class, profession, unknown objectives) and a work-time estimate (minutes, excl. travel).
- tools/audit.py -> notes/audit_H_1-29.md: 128 unused Horde quests (~125k XP) fit the rules within 1-29.6 - mostly Forever-added
  quests in Orgrimmar/Durotar/Mulgore/Tirisfal/Thunder Bluff + Needles/Barrens leftovers. Defaults: above 0, below 8, guard 15 yd.
NEXT: router (Python, offline cached route) -> Lua data chunks -> EasyQuest addon (rename, /eq GUI, in-game router).
- (2026-12-01) User chose EasyQuest's OWN step window (not RXP). APIs for it verified (notes/api_audit.md "EasyQuest additions";
  memory wow-forever-allowed-apis updated).
- tools/router.py v1 (offline router -> data/route_H_<race>.json): rolling-horizon cheapest insertion with precedence
  (accept<obj<turnin), projected level for eligibility, rules ladder (guard 15->5, below 8->12, above 0->1, then grind),
  preferred 2-3-below bonus, quest log cap 20, travel = walking (7 yd/s x1.35 path factor, mount 40) + learned flight paths
  (Floyd over taxi+dock nodes, numpy) + boats/zeppelins (avg wait + ride) + hearthstone (60 min CD), FP learned when a stop
  is within 350 yd of a flight master, precedence-safe relocate pass. Orc 1->20: 31.1 h simulated, 177 quests, 0 grind,
  ~1 s CPU. Travel still ~55% of time (22 continent hops) -> needs tuning (zone stickiness, better work-time model,
  hearth binding at hubs, compare against hand guides). Bind/set-hearth decisions not modelled yet (bind stays at start).
NEXT: (1) router tuning + compare vs hand guides, (2) export compact Lua chunks (quests, zone graph, cached route),
(3) EasyQuest addon (rename from RXPGuides_ForeverSafe, /eq + /easyquest, step window, settings GUI, Lua router).
Testing Lua offline needs a Lua runtime (none installed) - asked the user about installing `lupa` from PyPI.
## EasyQuest addon v0.3.0 (2026-12-01) - Interface/AddOns/EasyQuest (built by tools/build_eq.py from eq_src/*.lua)
- lupa 2.8 installed (user OK) -> tools/test_eq.py runs the addon in Lua 5.1 with stubbed WoW APIs.
- Data: World.lua (zones/bounds, taxi nodes+paths, transport legs, inns with bind names, xp table), Quests_H/A.lua (2222/2500
  routable quests, compact rows, loader per faction), Route_H_<race>.lua (router.py routes 1-60 for Orc/Troll/Undead/Tauren/
  SkyborneH; ~240 h simulated, ~20 h grind - needs tuning).
- Code: Data.lua (layout, Forever XP math), Core.lua (settings, SavedVariables EasyQuestDB/EasyQuestCharDB, state: level/xp,
  quest log, completed, position->world, HEARTH: cooldown via C_Container.GetItemCooldown(6948) + bind via GetBindLocation()
  matched to inn town names, known flight paths via C_TaxiMap on TAXIMAP_OPENED), Travel.lua (walk/flight/transport/hearth
  model, Floyd on ~100 nodes, cached vectors), Router.lua (live planner port, coroutine-sliced; rules ladder; set-hearth
  step insertion), Guide.lua (cached route while it fits; off-track/skip -> live; step completion; Nav arrow via
  ShortestPathForever.API.Navigate), UI.lua (step window: Skip / Re-route / Guide / Settings; settings sliders+checks;
  /eq, /easyquest, /eq config|reroute|skip|guide|reset). API audit (build_eq.py ALLOWED/METHODS) passes.
- Tests: Orc 1 at Valley of Trials -> cached steps OK, events advance steps; live plan 35 steps / 0.05 s CPU / 16 slices;
  level-25 Orc at Crossroads -> live mode, sets hearth at The Crossroads, Barrens quests.
- Data fixes: item objectives without any source -> unknownObjectives (The Lost Pages); NPC-given items -> NPC locations are
  objectives (Warsong Reports); escorts with 2+ elites within 120 yd -> eliteTarget; Zephras Isle bounds from SPF Landmasses.
- KNOWN TODO: hand-written guides (H01-H30, A01-A24) not yet converted into EasyQuest cached steps (they are better than the
  router for 1-30); router tuning (zone stickiness, travel ~55%); item purchase steps (buyable data present, no BUY step yet);
  patrolling quest givers (flag present, no special handling yet); Wrongly Blamed still passes (elite Pillager check);
  in-game test pending. Disable RXPGuides_ForeverSafe (it embeds a second copy of the navigation).

## EasyQuest: kill XP, drop rates, buy steps, Mount Hyjal (2026-12-01)
User asked: buy steps; is 20 h of grinding real; is mob XP counted; are drop rates 100%?
- Drop rates were already real (Wowhead rates for 1399/1731 item objectives, 35% assumed otherwise). Mob XP was
  counted but flat-discounted 15%, missed killcredit objectives and monsters cleared around objects/ground items.
- Data fixes (build_questdb.py):
  - Item objectives are rated by the droppers you'd actually farm: has spawns, drop rate >= 40% of the best, normal rank,
    lowest-level group (+2). Previously the highest-level dropper set the quest's monster level.
  - Per-objective `kills` [[n, level]] and `minutes`; incidental kills for objects/ground items guarded by normal mobs.
  - `spawnCount` on nearby hostiles; a named single monster (<= 2 spawns) counts like an elite patrol (one is fine).
  - Buyable items: only real shops (npcFlags & 4) not hostile to us; objective goes to the vendor (`buy` block).
  - unknownObjectives: any objective with no location (crafted items, missing spawns) blocks the quest; quests with no
    objectives are talk quests unless the text asks for an action (use/kill/find/fill/retrieve/collect/numbers...).
  - Neutral beasts count as fights (Questie marks them friendlyToFaction 'AH', so that flag is not used).
- Mount Hyjal had no map rectangle in the SPF export -> 101 quests (378k XP) were unroutable. Calibrated in
  zonegraph.py from two flight masters (Fayran Elthas = Summit of Eternity, Bluebell = Tainted Foothills); minX matches
  the ZoneCells edge. Shen'dralas (19 quests) still has no calibration pair. The embedded Nav arrow still lacks Hyjal.
- Router: per-objective stops/work/kill XP (no 15% discount); BUY stops (offline + in-game: STEP.BUY = 8, "Buy N x Item
  from Vendor (for Quest)", ticks off on BAG_UPDATE_DELAYED via C_Item.GetItemCount, skipped if already in bags);
  bug fixed: finished objectives of quests carried across planning windows were re-visited (could loop forever).
- Addon: cached-route "fits" check now uses the same rule ladder as the planner (was rejecting Cutting Teeth).
- Result (Horde 1-60, all races): ~202 h, grind ~10 h (was 240 h / 20 h before; 29 h in the re-measured old model).
  XP: quests 2.07M, kills 1.70M, grind 0.32M. Remaining grind: 28-31 (~3 h: chains not open yet, elite/race/rep
  quests) and 52-59 (~7 h: endgame pool is mostly dungeon/elite). Not modelled: rested XP.

## Auction-house buys (2026-12-01)
User: items with no world source (Light Leather, crafted goods) are fine - buy them at the AH. Own-faction AHs only.
- build_questdb.py: AUCTION_HOUSES[fac] = one auctioneer per city with npcFlags & 4096 and friendlyToFaction exactly
  'H' or 'A' (Horde: Undercity, Orgrimmar, Thunder Bluff; Alliance: Darnassus, Stormwind, Ironforge). Neutral 'AH'
  auctioneers (Booty Bay, Gadgetzan, Everlook, Zephras, the Forever one north of the Crossroads) are never used.
- An item objective with no location (no droppers with spawns, no objects, no shop, no talk-to NPC) gets a `buy` block
  with auction=True when tradeable(): not quest class 12, item level > 1 (level-1 quest pieces are soulbound), not a
  quest-reward-only item. Vendors carry a `label` ("from X" / "at the Orgrimmar Auction House") used by router + addon.
- Routing treats AH buys like vendor buys (nearest AH city to the quest giver, cheapest insertion). Not modelled: gold.
- Winter Veil quests (Great-father Winter) now flagged event.
- Fix: the client reports Undead as "Scourge" -> EasyQuest loaded no cached route for Undead. Normalized (and
  Skyborne gets its H/A suffix). Test harness now returns "Scourge" like the client.
- Result: Horde 1-60 ~201 h, grind ~9 h. Orc route uses 10 AH buys (Frost Oil, Briny Seafood Stew, Bolt of Runecloth...).
- Router tuning note: the Undead route leaves Tirisfal at level 1.4 for Durotar starter quests (legal in Forever data:
  open to all Horde races) - needs zone stickiness / start-zone preference.

## Innkeepers: all 61 from Wowhead Forever (2026-12-01)
User supplied Wowhead's Forever innkeeper list (61). zonegraph.py now uses exactly that list (INN_FACTION):
- Added: Kurll (Valormok, Azshara, Horde; Questie has no Innkeeper title), Agriel Firebrew (Wetlands, Alliance),
  Caliel Brightwillow + Afsaneh Asrar (Dalaran assistant innkeepers), Adarien (Shen'dralas, both factions).
- Faction per inn from Wowhead's React line (green = friendly, yellow = neutral but usable): 43 read from NPC pages,
  18 from the list's single-letter column (Wowhead rate-limited further page reads). Fixes: Barracks Master Harlan
  (was no faction -> usable by Horde) = Alliance; Agriel Firebrew = Alliance (Questie said both).
- Excluded flag-only helpers not on the list: Melika Isenstrider, Tannok Frosthammer. A warning prints if Questie ever
  has an <Innkeeper> missing from the list; an assert fails if a listed innkeeper is missing from the data.
- Adarien (Shen'dralas, no map rectangle) is kept with continent -1; the addon places it in game with
  C_Map.GetWorldPosFromMapPos (EQ.PlaceInns). RefreshPosition uses the same call on maps without our bounds.
- Hearth tracking: HEARTHSTONE_BOUND -> EQ.LearnBind records the inn you are standing at (<= 80 yd) under the name the
  client reports (char.bindAlias), so towns whose bind name differs from ours (Undercity vs "Ruins of Lordaeron",
  Dalaran, the Hyjal inns) still track. Set-hearth steps carry the inn npc id and tick off by id.
- NearestInn now requires the inn to be own-faction or shared (an empty faction no longer counts as usable).
- Off-route message now says when the reason is level ("you are level 40, the guide route expects 1").

## Live router uses quest-log progress (2026-12-01)
Already used: player position, completed quests (GetAllCompletedQuestIDs), quests in the log, quests complete.
Added:
- RefreshLog reads C_QuestLog.GetQuestObjectives per log quest -> state.progress (text, numFulfilled/numRequired,
  finished). EQ.ObjProgress(id, name) matches our objective name inside the client's line ("Mottled Boar slain: 3/10").
- Objective points carry the objective name (quest row point [12]); route rows for obj steps carry it at [15]
  (router.py 'objName').
- Planning: finished objectives are dropped, partly done ones get work x (1 - done fraction).
- Steps: an objective step ticks off when that objective is finished (not only when the whole quest is); the window
  shows the client's progress line and lists each objective once.
- Skipped quests still sitting in the log are no longer planned; the log-slot cap counts every quest in the log.
Test: test_eq.py --log 788,97279 --prog "788=Mottled Boar slain: 10/10;97279=Abandoned Training Weapons: 2/6".

## Low-level zone hopping fixed (2026-12-01)
Problem: level 1-3 characters were sent across continents (Undead to Durotar at 1.4, Orc to Tirisfal at 2), because
the strict rules ("no monster above me") emptied the home list early and the router then searched the whole world;
same-continent hops (Durotar <-> Mulgore) also walked through the level-10+ Barrens.
- Safe region (router.py safe_region / Router.lua R.SafeRegion): zones reachable on foot from the current zone without
  entering a zone whose minimum level > ours + safeMargin (3); cities always safe; city <-> the zone it stands in.
- Below homeUntil (10) the whole rule ladder runs inside the safe region first, then the whole world (so loosening at
  home comes before crossing the world at these levels; above 10 the old order: rules ladder over the world).
- Boats/zeppelins cost +120 s (dock walk, loading, missed departures) in both routers.
- Settings: "Stay in safe nearby zones until level" (homeUntil), "Safe zone: minimum level at most mine +" (safeMargin).
- Result: Orc stays Durotar/Orgrimmar to ~6.9, Tauren Mulgore to ~7, Undead Tirisfal to ~8.6, Skyborne Zephras to ~6.
  1-60 ~201-205 h, grind ~9 h (unchanged). Later cross-continent trips (Orc to Zephras at 7.6, Tirisfal at 11) happen
  when the safe region has no quests left within the rules: another race's starter area instead of grinding.

## In-game feedback round 1 (2026-12-01): Alliance 46.87, Desolace, hearth Stormwind
User report: /eq did nothing; EasyQuest missing from Options > AddOns; "No step - press Re-route" and Re-route seemed
to do nothing; once routed, step 1 was "Buy 10 x Briny Seafood Stew at the Ironforge Auction House" (the arrow then
hearthed to Stormwind) before the Desolace quest in front of them.
Causes and fixes:
- /eq is Blizzard's secure shortcut for /equip (Blizzard_ChatFrameBase SlashCommandsRegistry: secure commands are
  always consulted first) -> no addon can own it. Commands now /easyquest, /easyq, /eqr; login warns if any is taken
  (IsSecureCmd). TOC notes updated.
- Options > AddOns: EasyQuest page (Settings.RegisterCanvasLayoutCategory + RegisterAddOnCategory, the LayerSwap
  pattern; InterfaceOptions_AddCategory fallback) with show/hide, settings and re-route buttons.
- No guide route for Alliance yet -> cached mode had nothing and never switched. Now: no route rows (or route used up)
  -> live planning starts by itself; the Guide button says there is no guide route instead of blanking.
- Planning progress: Router.progress/stage shown in the window ("Planning your route... 30% / Ordering the quests in
  your log (6/6) [nearby zones]"), chat "route ready: N steps (x s)".
- Ordering bug: quests already in the log were appended in quest-log order and only lightly reshuffled; the AH city
  for a buy was fixed up front (nearest to the player before ordering). Now each log quest is cheapest-inserted
  (insertStops), and buy steps carry every shop/AH location as alternatives so insertion picks the one that fits.
  Repro (test_eq.py Human 46.87 1443 50 60 --log ...): Desolace first, then Tanaris, then the Eastern Kingdoms with the
  AH buy in Stormwind on the way.
- Quest points without offline world positions (Shen'dralas) are placed via C_Map.GetWorldPosFromMapPos in game.
Open: the planner does not model the hearthstone (the navigation arrow decides hearth use per leg); Alliance guide
routes not built yet.

## Live planner v2: log quests compete, real 200-quest lookahead, chains (2026-12-01)
User: Raid on the Kolkar (all grey mobs) was planned first - log quests should slot in like any other quest (benefit:
no pickup). Are we really looking 200+ quests ahead?
Findings: log quests were mandatory and inserted first; db.lookahead was never read (2 h horizon, 20-quest log cap,
45 candidates chosen once, follow-ups ignored).
Router.lua PlanWindow rewritten:
- Pool = quests in the log (no window check; value = turn-in XP + kill XP still ahead) + quests we could pick up.
  Log quests not chosen -> R.dropped -> chat "not planned: X - not worth the time... you can abandon it" (or "cannot
  place it on the map" when its turn-in has no position).
- Plans up to db.lookahead quests (200) capped at db.horizon minutes (now 720; saved settings migrated, v2).
- Chains: a follow-up is eligible once its prerequisite is planned; its accept goes after the prereq's turn-in.
  Value includes 0.5 x the XP of follow-ups the quest opens. Exclusive groups respected inside the plan.
- Quest-log cap tracked along the route (accept +1, turn-in -1), starting from the real log count.
- Projected level includes kill XP; a quest is inserted no earlier than where the plan reaches its level.
- Value floor: a quest must earn >= minVsGrind % (35) of grinding XP/min (MobXP(L, L-2) x 2.2 kills/min), travel
  included - drops junk like level-10 deliveries for a level-47 character. Same floor in router.py (--min-vs-grind).
- Speed: insertion tries only positions next to the 6 nearest stops (+ ends); improve() limited to the first 150
  stops; 1500 ops per slice. Level-47 Alliance with 6 log quests: ~120 quests / 300 steps, 1.8 s CPU in lupa.
- Re-plans in the background every 5 turn-ins (replanEvery). Settings: "Plan ahead (quests)", "Plan at most
  (minutes)", "Skip quests paying under this % of grinding XP/min".
- Precomputed routes with the 35% floor: Horde 1-60 ~175-177 h (grind ~12 h), Alliance ~178-179 h (grind ~18 h);
  before: ~202 h / 9 h. Trade-off table (Orc): 0% 202/9, 20% 191/10, 35% 177/12, 45% 166/16.5, 60% 153/26 (h total/h grind).
- Fixed: router.py level projection crashed past level 60 (KeyError 60) for some Alliance races.
Open: plans end where no quest is eligible under the rules (e.g. level 2 in Durotar: most quests need 4-9); a plan
could bridge such gaps with grind steps. router.py (cached routes) still uses the 2 h rolling horizon without chains.

## Abandon suggestions when the quest log is full (2026-12-01)
User: suggest quests to abandon when the log (40 on Forever) is full; drop non-dungeon quests (and chains that lead
to non-dungeons) first - the player may want dungeon quests for runs outside the guide.
- build_eq.py writes DungeonChain_<fac>: dungeon quests plus every quest whose prerequisite chain leads to one
  (followed backwards); EQ.DungeonChain in game.
- PlanWindow sets R.blocked when a quest worth planning did not fit the log cap. R.Plan then takes R.AbandonList:
  log quests the plan left out for value, not kept by the player; non-dungeon-chain first, least XP first; dungeon-chain
  last; dungeon quests (not in Q) never. Enough to leave 8 slots open (logCount - (logcap - 8), at least 1). Re-plans
  without them and puts ABANDON steps (STEP 9) first: "Abandon X - quest log full, not worth doing now - Skip to keep it"
  (+ "(leads to a dungeon quest)"). Satisfied when the quest leaves the log; Skip sets char.keepInLog (never again).
  EasyQuest never abandons by itself.
- logcap default 40 (migration v3 lifts a saved 20), slider "Quest log size (abandon suggestions when full)".
- Chat: one summary per kind - not worth the time / kept for dungeon runs / no map position.
- Test: Human 46.93 with 40 quests (6 real + 5 dungeon-chain + 29 low-level): 8 abandon steps, all non-dungeon;
  the 5 dungeon-chain quests kept; 6-quest log gets none.

## Elite quests in the log; hidden required items (2026-12-01)
User pasted Wowhead for Khan Hratha (1380 Gelkis / 1381 Magram): Elite, level-42 elite boss + waves, War Horn
Mouthpiece needed - yet the live plan put "Do Khan Hratha" first.
- Cause: questdb already flags 1381 eliteTarget (fragment drops only from elite Khan Hratha), but the v2 planner let
  log quests skip all safety checks. Now log quests pass the same rules as pickups: no elite/dungeon targets, no
  monsters above us (Window lo; grey is fine, it only costs value), and a log quest is placed no earlier than the plan
  reaches its level. Unsafe ones -> R.dropped "unsafe" -> chat "not planned (elite/group quest or monsters above your
  level - kept for a group)"; never suggested for abandoning.
- requiredSourceItems (items a quest needs but does not list: keys, picks, the War Horn Mouthpiece) unless the giver
  provides them are now extra item objectives (count 1) in build_questdb: farmed with real drop rates (mouthpiece 9.1%
  -> 11 kills), bought, or -> unknownObjectives when sourceless (Children's Week Orphan Whistle quests).
  42 Horde / 30 Alliance routable quests had such hidden items (The Rescue keys, Prospector's Pick, Zhevra Carcass...).
- Routes rebuilt: Horde 175-178 h (grind ~12 h), Alliance 177-181 h (grind ~19-21 h).

## Setting: include elite/group quests (2026-12-01)
db.includeElite (default false), checkbox "Include elite/group quests (elite targets, elite packs or bosses near
objectives)". On: Router.Usable accepts eliteTarget quests, Window no longer rejects elite packs/bosses at objectives,
log quests with elite targets are no longer "unsafe". Dungeon quests stay excluded. The precomputed guide routes are
always built without elites (with the option on, elite quests come in through live planning).
Test: level-47 Desolace log - off: Khan Hratha reported as kept for a group; on: planned first.
- User: "include" must never mean priority - everything follows the optimal routing. Audit: the only fixed-order steps
  are ABANDON (zero time, first) and SETHEARTH (at the first visit near that inn); every quest is chosen by value per
  added second and placed by cheapest insertion. Khan Hratha was step 1 only because the test stood next to it - but
  elite objectives were costed like normal kills (2 kills for waves + an elite boss), so elite quests looked too cheap.
  Now elite-target objectives cost 3x their work time (XP not raised: conservative). Result with the option on: Khan
  Hratha falls under the 35% value floor and is not planned. Elite quests are never suggested for abandoning.

## Precomputed routes: 200-quest lookahead (2026-12-01)
router.py now uses plan_lookahead (same design as the in-game PlanWindow): up to --lookahead 200 quests (cap
--plan-hours 12), chains through planned prerequisites, quest-log cap 40 along the route, kill XP in the level
projection, level-gated insertion, MIN_VS_GRIND floor (35%), follow-up value (0.5 x XP), insertion next to the 6
nearest stops, improve over the first 150 stops. The simulation follows each plan for --commit-turnins 40 turn-ins,
then re-plans; log quests the new plan does not use are abandoned. ~8-14 s CPU per race.
Data fixes found on the way (build_questdb.py):
- count_for: an item name ending in a number ("Page 16") no longer takes a count from the text ("pages 10, 11, 14 and
  16" had made Page 16 x14 -> 1377 kills).
- Objectives fed by the same monsters overlap (book pages from the same trolls; kill X + loot Y from X): the group's
  kills = max(kills) x H(m) for m random drops (waiting for the last of m drops), counted once (others sharedKills).
  Chapter II: 841 min -> 108 min.
Result: Horde 1-60 156-158 h (grind ~10 h) vs 175-178 h (~12 h); Alliance 164-167 h (~14 h) vs 177-181 h (~19-21 h).

## Dungeon quests in routing (2026-12-01)
Setting "Include dungeon quests" (db.includeDungeons, default off). One run per dungeon per plan does all of that
dungeon's quests: pickups before the run, turn-ins after; pickups/turn-ins inside the dungeon happen during the run.
Research (2026-12-01):
- Forever dungeon kill XP: cut at launch (~25-30% of Classic per player measurements), +20% Oct 8, +50% Nov 8 ->
  ~40-60% of Classic depending on source (timesaver.gg, pcgamer, method.gg, finalboss.io). Used: 0.5 (FOREVER_DUNGEON_KILL).
- No XP when the highest party member is > 12 levels above the mob (Nov 14 hotfix) - not modelled (we run dungeons
  at their level). Dungeon quest bonus XP was halved Oct 1; quest XP comes from Questie's Forever traces anyway.
- Classic party XP: XP x 1.4 / 5 per member in a 5-player group (warcraft.wiki.gg Mob experience, "best guess");
  elites x2. Used PARTY_SHARE = 0.28.
- Run times: only a 2019 Blizzard forum thread (worst-case PUG: RFC 30, WC 75, DM 60, SFK 45, BFD 60, Gnomer 90,
  Stocks 60/10-15, SM GY 25, Lib 20), Icy Veins ZF ~1 h, wowx5 RFK 50-70 min. Everything else is an estimate
  (marked in tools/dungeons.py). All x1.5 (RUN_FACTOR) as asked.
- Level ranges: method.gg (Blizzard's for the 9 new dungeons). Entrances: QuestieDB Forever Zones/dungeons.lua + SPF
  Entrances. No entrance found for Krol'dok Stronghold, Alcaz Prison, Blackmaw Hold, The Drowned City (left out).
Model: tools/dungeons.py -> data/dungeons.json: kills per run = 2/min x base minutes (optimal path, not full clear;
dungeon spawns in QuestieDB have no positions/counts); per kill = mob_xp(L, mob) x 2 (elite) x 0.28 x 0.5, averaged
over the dungeon's monster types (new dungeons have no NPC levels: middle of the range assumed).
Result: run kill XP ~40-55 XP/min per member vs ~180-290 XP/min solo grinding at the same levels -> a run is worth it
only for the quests it finishes.
Quest data: build_questdb tags dungeon quests (dungeon id, objectives inDungeon, startInDungeon/endInDungeon); inside
objectives no longer mark quests unknown. 239 Horde / 241 Alliance quests in 21 dungeons.
Routers (router.py --dungeons, Router.lua): the run is a shared stop ('dungeon', id, entrance, run seconds); the first
quest of a dungeon brings it and its kill XP into its value; others add only their stops; a joining quest may also move
the run later (after its pickups, before every planned turn-in for that dungeon) when that is cheaper. Window = the
dungeon's level range; inside kills are not counted twice; finished dungeon quests keep their turn-in at any level.
Guide step "Run X (about N min with a group) for: a, b, c" - done when those quests are finished; Skip drops them.
Precomputed: route_<fac>_<race>_D.json via tools/route_dungeons.py: greedy can pick runs that cost time over 1-60, so it
rebuilds without each used dungeon and keeps the faster route until no exclusion helps (never slower than without).
Grouping check: runs serve 3-6 quests each, pickups gathered before (e.g. Stockade at 25-28: 4 quests; ZF ~43: 5-6).

## Dungeon routing audit (2026-12-01): two router mistakes, run-time x1 experiment
User doubted that so few runs are worth it and asked for x1.0 run times (experiment only - dungeons.json stays x1.5).
Mistakes found (router.py; Router.lua still has them - to port):
1. Single-quest judging: the first quest of a dungeon had to pay the whole run with its own XP; the other quests that
   ride along almost free were not counted. Fix: bundle() - each dungeon without a run in the plan is also evaluated as
   all its eligible quests + one run, scored on total XP / total added time.
2. No real opportunity cost: the only bar was 35% of grinding (a junk filter). With bundles the router took 12-20 runs at
   ~250-430 XP/min while questing averages ~415 (and ~730 at 56-60) -> 1-60 got 10-17 h slower. A first fix used the
   plan's own average, but every plan starts empty (no check in its first rounds, where bundles were taken). Fix: a run
   must beat max(plan average, recent real leveling pace) - st.rate, smoothed XP/s of the last executed stretch.
Results (1-60 hours; plain = no dungeon quests: Human 164.2, Orc 156.4):
  single-quest judging x1.5: Human 165.5 (Stockade, ZF) / Orc 159.1 (RFC, SFK)
  bundles, no opportunity cost x1.5: Human 178.8 (12 runs) / Orc 171.1 (12)   x1.0: 180.9 (20) / 167.6 (16)
  bundles + pace x1.5: Human 164.7 (Stockade) / Orc 156.6 (BRS 15 quests)
  bundles + pace x1.0: Human 163.1 (Stockade, BRS 8) / Orc 157.8 (SFK, BRS 10)
Model biases to keep in mind (all against dungeons): run times are worst-case PUG figures x1.5 while questing kill
times (30 s/kill) and grinding (2.2 kills/min) are optimistic; group-finding time is not modelled (would cut the other
way); Forever's new dungeons' quests have no XP in Questie's data yet (0) so their runs are only worth kill XP.
Follow-up (user: "the bundles fix made it slower?"): measured every combination on all 10 races (1-60 h, x1.5 runs):
  race       plain  single  single+pace  bundles  bundles+pace
  Orc        156.4  159.1   156.8        171.1    156.6
  Troll      157.9  159.5   157.8        171.1    157.3
  Undead     156.8  158.2   156.7        167.2    156.3
  Tauren     158.4  160.0   157.2        170.5    156.8
  SkyborneH  158.5  159.0   160.2        170.4    159.7
  Human      164.2  165.5   165.4        178.7    164.7
  Dwarf      165.1  165.7   163.9        179.6    166.0
  Gnome      165.1  165.7   163.9        179.6    166.0
  NightElf   164.9  164.4   163.7        179.4    163.7
  SkyborneA  167.4  167.4   165.8        184.4    166.8
  average    161.5  162.5   161.1        174.2    161.4
Decision: the pace check (a run must beat the leveling pace) is a real fix (-1.4 h vs the old way, beats plain);
bundles are not (no gain over pace alone, harmful without it) -> off by default (router.py --bundles to experiment),
not ported. Addon: Router.lua requires a run (the quest that adds it) to beat R.Pace(level) = XP/s of the race's
precomputed no-dungeon route at that level (W.pace, built by build_eq.py) - stable, not thrown off by AFK time.
route_dungeons.py keeps comparing against the plain route, so the dungeon guide routes are never slower than it.
Rebuild with the pace check (default): no race takes a dungeon run at x1.5. Dungeon variants of Troll, Undead, Tauren,
Dwarf, Gnome, NightElf, SkyborneA came out 0.02-1.6 h faster than plain with zero runs (planner noise from dungeon
quests in the candidate list); Orc, SkyborneH, Human fell back to the plain route. Addon rebuilt (quests H=2411
A=2692, 20 routes, W.pace), API audit OK, all Lua tests pass; live planner with dungeons on also plans no run for the
Orc at Ragefire / Human at the Stockade test cases.
Open question for the user: the model's solo-questing pace may be optimistic (30 s/kill incl. rest) vs worst-case x1.5
dungeon times - calibrating those would change the dungeon verdict more than anything in the router.

## Quest sub-steps (notes) - Khan Hratha (2026-12-01)
User: Khan Hratha's step was vague; use the Wowhead comments/coordinates they pasted; keep each instruction < 20 words;
split into steps in the table for computation.
- data/quest_notes.json: per quest (or quest list) {replaces: [objective names], steps: [{text, uiMap, x, y, minutes,
  haveItem, objName}]}, source noted. Khan Hratha 1380/1381 (Gelkis and Magram versions): mouthpiece camp 32.9,54.4
  (droppers' data cluster, ~9%), War Horn 29.4,53.0 (Wowhead comments 29-30,53), waves (2 guards; 2 + advisor; Khan +
  guards, advisors heal), loot the fragment at once (corpse can vanish). 15.5 min of work total.
- build_eq.py write_notes -> Data/Notes.lua (world coords from zone bounds; asserts < 20 words and a mapped zone).
- Router objStops: note steps replace the named objectives, one stop each (own point/work), kept in order
  (orderOk checks stop.note sequence). Done when haveItem is in the bags, objName finished, or a later step is done;
  done steps are remembered (char.noteDone) so the used-up mouthpiece does not bring step 1 back.
- Guide shows "Khan Hratha: <note>"; UI lists each sub-step. test_eq.py loads Data/Notes.lua.
- Note: Router.lua had been extended by another session (dungeon routing: R.DungeonOf, R.Pace, insertQuest, "dungeon"
  stops, includeDungeons); the notes patch was adapted on top of it, nothing reverted.
- With realistic costs Khan Hratha is still not planned by default (elite) and, even with "Include elite/group quests"
  on, loses to better quests in a 12 h plan (~4,300 XP for 15.5 min + travel, about half the grind rate at 47).
- In-game follow-up: the player's Khan Hratha was Forever's own version, quest 96222 (Umarak; Wowhead Forever: Elite,
  needs the War Horn Mouthpiece, horn "atop the highest peak"), which the notes keyed by 1380/1381 missed. Notes can
  now match by quest name + objective ("match"), so every variant gets them: Data/Notes.lua has 1380, 1381, 96222.
  build_eq asserts a match finds at least one quest. Tested with 96222 in the log: the four sub-steps show.

## Bug: complete log quests judged on their full work (2026-12-01)
In game: standing at Uthek the Wise with Raid on the Kolkar complete (1,300 XP), EasyQuest said "not worth the time".
Root cause (structural): the candidate pre-score (which picks the 60 quests that get the full insertion evaluation)
estimated time as travel to the quest + q[F.WORK], the catalog work time of the whole quest (Kolkar: 2,130 s, 68
kills for the charms), ignoring progress. Complete / partly done log quests ranked far too low, never reached the
full evaluation (which does use progress) and were reported as dropped for value. Brutal Politics hit the same.
Fix:
- Pre-score now uses the same stops the insertion places (questStops: only what is left for a log quest; a complete
  one is its turn-in; note sub-steps and elite costing included): travel to the first stop + stop work + travel
  between stops. One cost model for both stages.
- Every quest in the log is always in the evaluated set (top 60 + all log quests, at most 40).
- logValue = turn-in XP + remaining kill XP + half the XP of follow-ups it opens (same rule as new quests; was
  missing the follow-ups); the level projection only counts the remaining kill XP of partly done log quests.
Test (test_eq.py --done 1384, at 36.29,79.29): step 1 "Turn in Raid on the Kolkar"; Brutal Politics planned again.
Kolkar at 0/10 and 9/10 charms (trip to Kolkar Village and back for 1,300 XP at 47) still below the 35% floor.

## Why the router said "dungeons are rarely worth it" - discrepancy with guides (2026-12-01)
User: Hall of Thanes alone is 5 quests = 13,300 XP + ~3,175 kill XP; guides recommend one run per dungeon with all
quests picked up. Are we comparing to grinding? Also: bundles must simply be how it works; dungeon quest monsters may be
up to 2 levels above us. Findings, biggest first:
1. Quest XP data was wrong for dungeon quests. QuestieDB's XP tables (classic + Forever traces) hold the BASE reward;
   Forever multiplies dungeon quests server-side. Wowhead's Forever quest pages carry it: setupScalingRewards
   {"xp":{"multiplier":X}} - 1.75 (Uldaman) .. 2.375 (Deadmines, BFD, SM) .. 2.675 (SFK, Drowned City, Shaper's) ..
   3.25 (In the Name of the Light); some dungeon quests are 1.0 (Oh Brother..., Egg Collection). 74 dungeon quests
   (all of the new dungeons) and 489 other Forever-new quests had NO XP at all -> excluded from routing entirely.
   Fix: data/wowhead_forever_xp.json (fetched in the browser; 66 so far, the rest is slow - Wowhead rate-limits and the
   hidden browser pane throttles timers) + build_questdb finalize_xp(): fetched value x multiplier; else the dungeon's
   multiplier (median of its fetched quests) or the median of all; no base XP -> median XP of quests of its level
   (level from Wowhead, else the quest's monsters, else required level + 3). Quests with no XP: ~1000 -> 11 per faction.
2. The decision compared to questing, not grinding (the grind floor is only a junk filter) - but the bar was
   max(plan average, noisy recent pace) = biased high (spikes to 2x). Now: XP/s over the last 5 hours played.
3. Bundles only judged dungeons whose quests reached the 60-candidate shortlist; distant givers rarely do. Now every
   dungeon with a quest fitting the plan's level span is judged as a bundle each round (router.py + Router.lua).
4. Level rule (user): dungeon quests' monsters (needed bosses included) may be up to 2 levels above us; quests with no
   monster data use the dungeon's published range (its max level was set by outlier monsters, e.g. Gnomeregan 40+,
   which kept its quests out until 38).
5. Bundles are standard (no flag) in both routers.
Still modelled conservatively: run times x1.5 (kept on purpose), kill XP 0.5 x Classic x 0.28 party share (research:
40-50% of Classic after the Nov 8 buff; party 1.4/5 confirmed by warcrafttavern), no group-finding time.
Research sources: conquestcapped dungeon leveling route (quest XP totals per dungeon, beta-measured), method.gg,
timesaver.gg, warcrafttavern (party formula, Nov 13/14 hotfixes), expcarry; questing XP/h ~17.8k (one beta report).

## Phantasmal Problems (93450, Shen'dralas): completed by dying (2026-12-01)
Source: Wowhead Forever 93450 + comments, pasted by the user. Steps (notes): loot the Unfinished Masterwork Sword
(258734) from the anvil in front of Vindael (42.0,79.0) first; unequip durability gear, jump off the platform beside
him; release spirit (the sword becomes the Phantasmal Blade, objective completes), resurrect, re-equip; turn in alive.
Prereq chain (pylons, "Meeting the Magister" 93394) was already in the data.
- Notes may sit on maps without offline bounds (continent -1, placed in game via GetWorldPosFromMapPos).
- Notes can add a turn-in reminder ('turnin') and mark 'diesOnPurpose'.
- build_eq: a noted quest whose unplaceable objectives are all covered by the notes loses unknownObjectives (the blade
  only appears on death); new quest flag diesOnPurpose (1024).
- EQ.IsHardcore() (C_GameRules.IsHardcoreActive, pcall-guarded; unverified on Forever -> false if absent): such
  quests are never routed on Hardcore, also when already in the log; chat "not planned (completing it means dying -
  not on a Hardcore realm)".
- test_eq.py stubs CreateVector2D / C_Map.GetWorldPosFromMapPos (Shen'dralas from the ZoneCells box) and C_GameRules.

## Delivery quests that say "Find <NPC>" (2026-12-01)
User pasted Crossroads Conscription (842): no objectives in the data, text "...Find Sergra Darkthorn at the
Crossroads" -> the action-word rule ("find") marked it undoable. build_questdb.finds_turnin_npc: a quest without
objectives whose text names its own turn-in NPC/object is a talk/delivery quest unless the text also asks for an
action (use/kill/destroy/eliminate/collect/.../numbers) or names a dungeon. ~90 quests became doable (spot-checked:
Call of Water, Sister Pamela, To Winterspring!, ...; blocked: Upstream Contamination, Horn of Xelthos in SFK,
A Brother In Need in SM). notes/undoable_quests.md regenerated.
Routes rebuilt (with fork 2's reputation work in place): Horde ~148-152 h (grind 18-36 min), Alliance ~152-172 h
(grind 2.5-5.4 h).

## Reputation calculator (2026-12-01)
In game: Brutal Politics ("Gain a Friendly reputation with the Magram") was shown as "Turn in" while the player was
Hated with the Magram. Cause: reputation objectives had no locations/cost, so the planner treated them as free.
- data/kill_reputation.json: reputation per kill (AzerothCore creature_onkill_reputation, user approved the download):
  creature -> [[faction, value, maxStanding]]. 2,065 creatures. Forever-only creatures are not covered.
- build_questdb: reputation objectives get target standing + sources (farmable monsters: >= 3 spawns, not elite;
  rep per kill, cap rank, side effects e.g. -100 Gelkis per Gelkis kill, locations); the top source's monsters count
  in fightLevels; a reputation objective without sources -> unknownObjectives (e.g. Forever care packages).
- Addon: quest rows F.REP = 26 {faction, target, sources}, F.REPREQ = 27 (pickup standing). EQ.Rep(faction) =
  C_Reputation.GetFactionDataByID().currentStanding (AllowedWhenUntainted on Forever), cache reset on UPDATE_FACTION.
- R.RepPlan(q, L): need = target - standing; per source (cap allows the target, monsters not above us): kills =
  ceil(need / (perKill x 1.1 Human)), time = kills x 30 s, XP = kills x MobXP at L (grey = 0); best XP/s.
  Feeds the farm stop (work), R.Value and logValue (XP), level projection. repProblem: pickup standing not met
  (repneed), unreachable safely (rep), kills would drop another faction below what a log quest needs (repconflict).
  Step text: "<quest>: kill <mob> for reputation - N to go (~K kills)", recomputed as standing rises; done at target.
- router.py (offline routes): st.rep standings (start Neutral); reputation objectives are farm stops scaled by the
  standing still needed (rep_share); pickup requirements checked (rep_ok) instead of excluding those quests.
- Tests (test_eq.py --rep): level 47 Magram Hated -> 591 grey kills, ~5 h, 0 XP -> not planned; level 33 Neutral ->
  137 Gelkis kills, 68 min, ~25.6k kill XP -> planned first; holding Raid on the Kolkar (Gelkis Friendly) -> conflict.
- Fixed along the way: logValue ignored reputation kill XP (log quests looked worthless).
- Coordination: session "fork 2" rebuilt data concurrently at 11:17 (crashed one router run, gave a bogus 100.5 h
  Human route). Re-run after it went idle: Horde 153-156 h, Alliance 171-178 h (Human 172.9 h, deterministic).

## Removed content, gathering professions, phantom monsters (2026-12-01)
User: "Feralas Mission X: Moonroot" (pasted Wowhead SoD page) needs Herbalism 250 and sits among aggressive elites
(Jademir Oracle) - why was it routed?
- It is Season of Discovery content, gone on Forever ("no longer available"); Moonroot has no source, so the AH
  fallback "bought" it. Fixes in build_questdb.py:
  - flags.removed: text "no longer available", any "Nightmare Incursion" text/name, or "<Zone> Mission <roman>:" names
    (Wowhead Forever confirms e.g. 81730 Duskwood Mission I is no longer available). 55 per faction. Excluded in
    build_eq quest_rows and router.py eligible_static.
  - AH fallback only for item classes 0/5/7 (consumables, reagents, trade goods): no armor/weapons (dungeon BoP set
    pieces were being "bought"), no misc (15).
  - Gathering professions: an objective herb (7/9) or ore/stone (7/7) available only from nodes (no monsters, no shop)
    -> flags.profession (142 H / 152 A).
  - Elite packs at quest givers/turn-ins: 2+ common elites (5+ spawns) within 25 yd -> eliteTarget (Dream Bough's
    Jademir Oracles/Boughguards, Strahnbrad Syndicate, Dun Modr, Hearthglen).
  - present_hostile(): the monster scans ignore QuestieDB's Season of Discovery NPCs without a faction template (ids
    200000-239999: Harvest Golem V000-A, Undying Laborer, Dark Rider...) and placeholders ('Unknown', no level,
    level-1 tents). These were blocking ordinary quests (Sentinel Hill, Goldshire...).
- Routes rebuilt: Horde 153-156 h (grind 2.5-3 h), Alliance 157-161 h (grind 4 h) - except Human 104.5 h / 0 grind:
  kill XP 3.42M vs 0.70M from objective kills; traced to the reputation-grind objectives another session added to
  router.py (QuestPlan rep o2 / obj_kill_xp x rep_share). Reported to that session; not changed here.
- Human outlier fixed (diagnosis by the parallel session "fork 2" [9ff3ee8d]; rep code by fork 2 [32fcd9]):
  (1) execute charged the planned stop time (rep_share at plan time, often ~0 -> 15 s) but credited kill XP with the
  share at execution time (often >= 1 after the other clan's penalty) -> ~2.7M free kill XP. Now a reputation
  objective charges obj_work(o, ws) at execution (same share as its XP).
  (2) the route farmed Gelkis and Magram back and forth (12 farms), each undoing the other. rep_needs / rep_hurts /
  rep_conflict: plan_window skips quests conflicting with done+log; plan_lookahead with done+log+planned (log quests
  exempt). Human now stays with Magram.
  Routes now: Horde 171-172 h (grind ~2.5-3 h), Alliance 180.7-182.5 h (grind ~5-6.5 h) - every race lost some of that
  free XP, so these are the honest numbers.
- Follow-up (fork 2 [b756b2] fixed in router.py: rep farm time/XP share mismatch, Gelkis/Magram ping-pong via
  rep_needs/rep_hurts/rep_conflict). Found: plan_lookahead.rescore() never checked pickup reputation (rep_ok), so the
  routes accepted Avast Ye, Scallywag (Bloodsail Friendly + Booty Bay Hated) and The Dread Citadel (Argent Dawn
  Exalted, ~10.5 h farm at 60) and other reputation-locked quests. Fixed; 10 routes + addon rebuilt (11:38-11:41):
  Horde 153-154 h, Alliance 160.5-163.5 h. Audit: every reputation-locked pickup in them comes after the route earned
  the standing. The dungeon-variant routes (*_D, *_try) from fork 2 predate the fix; asked fork 2 to rebuild them.

## Flight paths were never known; FP pickups; state dump (2026-12-01)
User (Alliance 47.83 at Feathermoon): plan's first step "Accept It's a Secret to Everybody" sends a long walk to
Un'Goro's SE pond (arrow: Feathermoon -> Thalanaar -> 11 min walk); no flight path pickups. Asked whether it is optimal,
and for an automatic state dump.
Findings:
- BUG: EasyQuestCharDB.knownTaxi was empty -> the planner costed every leg as walking (even swimming off Feathermoon),
  while the arrow (standalone ShortestPathForever) flew. EQ.LearnTaxi asked C_TaxiMap.GetAllTaxiNodes for the zone
  map, which lists nothing on this client. Fix: EQ.SyncTaxi merges <DB>.taxi from ShortestPathForeverCharDB /
  EasyQuestNavCharDB / ForeverSafeNavCharDB (the nav addon scans flight masters slot by slot) at login, 1 s after
  TAXIMAP_OPENED and on TAXIMAP_CLOSED.
- GAP: the live planner never added flight-path pickups (router.py's cached routes did). R.ToSteps now inserts
  "Get the flight path: X" the first time the route passes within 350 yd of an unknown own-faction/neutral master.
  The player knows neither Gadgetzan (39) nor Marshal's Refuge (79) - hence the arrow's long walk.
- The quest: 3844 part 1 = 1,250 XP (raft at Un'Goro 63.0,68.6, pack in the pond). Part 2 (3845, 5,100 XP) is wrongly
  unknownObjectives: its compass/map/key come out of the pack (start object), so the chain bonus was missing.
  With the player's 19 flight paths a fresh Feathermoon plan slots part 1 inside an Un'Goro session (between
  Expedition Salvation and The Fare of Lar'korwi), not as a trip of its own; the player's own plan was built on
  walking-only travel and without their log/completed set, so it could not be judged exactly.
- Safety gap (not fixed): above level 10 the planner does not consider monsters along the walking path (Un'Goro has
  50-55 mobs and elite dinosaur patrols); only the objective spots are checked.
- EQ.Dump(reason) -> EasyQuestCharDB.dump: position, level, faction/race/class, bind, log with objective progress and
  dungeon-chain flag, completed IDs, known flight paths, mode/rung/stage, first 60 steps with map coords, dropped
  quests with reasons. Taken after every plan and at PLAYER_LOGOUT; "/eqr dump" on demand (written on /reload).

## Items from a quest's start object; danger around quest spots (2026-12-01)
User: fix It's a Secret to Everybody part 2's data, and make walking paths avoid high-level monsters.
- build_questdb: an item objective with no source, in a quest that starts at the object where a prerequisite quest
  ended (you opened it), comes out of that object (fromStartObject; location = the object). 3845 now doable.
  6 quests match (first try without the prerequisite condition also caught Felwood's corrupted flowers - wrong).
- build_questdb 'approach': unique hostile spawns within 250 yd of a quest's giver/ender/objective spots, grouped
  [level, elite, count] (field 28 APPROACH in the addon). The router charges extra time at the quest's first stop:
  normal monsters 3+ levels above us and elites from 3 below us up, per spawn, capped per quest. Checking the actual
  walking line between stops was rejected as too slow in game; the 250 yd ring covers walking in and out.
- Setting avoidDanger 0-3 (default 2 = medium: 5 s / 20 s, cap 5 min; light 3/15/3 min; strong 10/30/10 min).
  router.py --danger N (--no-danger); the simulator counts 30% of the charge as real time (detours, extra pulls).
  Orc trade-off: off 154.7 h / 3.3 h grind, light 159.4 / 3.9, medium 161.2 / 4.5, strong 169.4 / 5.7.
- Routes rebuilt at medium: Horde 159-163 h (grind 4.4-4.8 h), Alliance 170-173 h (grind 4.8-5.9 h).
- Feathermoon test (47.83, player's flight paths): Marshal's Refuge FP at step 42, the whole It's a Secret chain at
  45-50 inside the Un'Goro session, Gadgetzan FP at 59. Danger for 3844 at 47.8: 185 s.
- Note: the other session (dungeons/reputation/notes in build_eq, plan_lookahead in router.py) keeps extending the
  same files; these changes were made on top of its current state.

## Forward-looking dungeon decisions, no past pace (2026-12-01)
User: "XP/s over the last 5 hours of play" is wrong (a player who just started has none) and the point of the project is
forward-looking planning from the current state.
New rule (router.py plan_pair / Router.lua R.PlanPair), with dungeons on, at every planning step:
1. Plan the questing-only alternative from the current state (no dungeon runs).
2. Plan again with runs allowed; a run (bundle or single quest that adds one) must beat the alternative's XP/s, measured
   by PLAYING it forward (play(): each leg by travel or the hearthstone when off cooldown, work time, quest + kill XP).
3. Play both plans forward and keep the one with more XP when the shorter one ends (a run displaces the rest of the
   plan and greys out later quests - a per-second bar alone does not see that). No questing alternative: the plan with
   runs must beat grinding (a missing alternative had left the bar at 0 and let 1-quest runs through).
Findings on the way: summing insertion costs overstated questing time by 10-40% vs execution (hearthstone, learned
flight paths), and a +-1-level window was dominated by the repositioning at a plan's start - both set the bar too low
(2.1 XP/s vs 3.3 achieved at level 23). Removed: st.rate/5 h history (router.py), R.Pace/W.pace use (Router.lua).
Test: Human 173.0 plain -> 171.8 with 4 runs (ZF, BRS 14, DM 9, Shaper's); Orc 161.2 -> 157.0 with 5 runs (SFK, BFD,
ZF, BRS 16, DM 11), no exclusion search needed. Live planner: Undead L25 in Silverpine plans an SFK run for its 3 quests.
Plain routes are slower than before (Human 160.5 -> 173.0 h) because 327 real Wowhead quest XP values replaced estimates
that were too generous; ~400 quests still use estimates (the browser fetch stopped when the pane closed).

## Clickable step verbs: target + mark the NPC (2026-12-01)
User: in the window, "Do/Kill/Turn in/Accept" should be a link-sized button that targets the relevant NPC and marks it.
- Forever forbids SetRaidTarget/TargetUnit from addon code; a SecureActionButtonTemplate macro on a click works
  (RXPGuides Targeting.lua pattern): "/cleartarget", "/targetexact <name>" per candidate, "/tm !1" (star, quest NPCs,
  vendors, innkeepers) or "/tm !8" (skull, monsters); "!" sets instead of toggling.
- UI.lua: each line = secure button holding the verb (blue when it has a target; tooltip "Target and mark: ...") +
  the rest of the text. Fixed 28 px slots (2 lines max) because secure buttons cannot move/resize/change attributes
  in combat: in combat only texts update; layout + macros refresh on PLAYER_REGEN_ENABLED. Window show/hide and
  dragging are blocked in combat (message).
- Targets: quest row fields 29/30 = giver / turn-in NPC name (first giver with spawns, NPCs only); objective point
  [13] = up to 3 monsters by drop rate (or talk-to NPCs, or the vendor for buys), [14] hostile flag. Notes steps:
  optional target/friendly (Khan Hratha: mouthpiece step targets Windchaser/Mauler/Stormer; waves + loot target Khan
  Hratha; the horn step has none). Step rows carry [20] target, [21] hostile; router.py records them; build_eq fills
  them for existing route JSONs from the quest table (derive_target) so the dungeon (_D) routes are not re-routed.
- Guide.Parts (verb / rest) and Guide.Target; note steps now read "<verb> ... (Quest)".
- No target: flight-path steps (flight master names not in the data), objects (the War Horn), abandon, grind.
Final rebuild (forward decisions, 327 Wowhead XP values, all 20 routes + addon; router.py guard for quests picked up
inside a dungeon in the fork-added target names). 1-60 hours, plain -> with dungeons:
  Orc 161.2 -> 157.0 | Troll 162.2 -> 163.0 | Undead 161.2 -> 156.4 | Tauren 159.3 -> 161.9 | SkyborneH 162.6 -> 158.9
  Human 173.0 -> 171.8 | Dwarf 170.5 -> 168.4 | Gnome 170.6 -> 167.4 | NightElf 171.2 -> 168.3 | SkyborneA 171.9 -> 170.0
  average 166.4 -> 164.3 h; 4-8 runs per race (SFK, BFD, Hall of Thanes, Stockade, Gnomeregan, Dalaran, ZF, BRS, DM...).
Troll and Tauren come out slower with dungeons: the forward comparison only sees the current plan's lookahead, not
all of 1-60. Open: finish the Wowhead XP fetch (~400 quests estimated).

## Quest automation, escorts, item-started quests, flight-master/object clicks (2026-12-01)
- eq_src/Automation.lua (new, TOC after Guide.lua): like RXPGuides' QuestAutomation, same calls (used by RXP on
  Forever): GOSSIP_SHOW (C_GossipInfo.Get/SelectActive|AvailableQuest), QUEST_GREETING (old titles), QUEST_DETAIL ->
  AcceptQuest, QUEST_PROGRESS -> CompleteQuest, QUEST_COMPLETE -> GetQuestReward(1) only with <= 1 reward choice
  (else "pick your reward"), QUEST_ACCEPT_CONFIRM -> ConfirmAcceptQuest only with autoEscort. Accepts quests the plan
  picks up (live steps or the next 150 guide-route rows); turns in planned or any routable quest; never skipped ones.
  Hold Ctrl to pause. Settings: autoQuests (on), autoEscort (off).
- Escort accept steps (autoEscort off): "- accept it yourself when your party is ready" (8 words).
- Item-started quests: build_questdb.giver read sparse startedBy {'3': [items]} as NPC id 3 ("Flesh Eater") for every
  item-started quest - fixed (slots 1 npcs, 2 objects, 3 items). Quest rows 31/32 = start item id/name (102 Horde).
  Router.Usable allows them when the item is in the bags (C_Item.GetItemCount); the accept stop is "where you are"
  (5 s, no travel), so the value-per-time insertion favours them by itself. Step: "Accept X - use <item> from your
  bags"; the verb is a secure type=item button (using an item needs a click; auto-accept then takes the quest).
  BAG_UPDATE_DELAYED -> Guide.CheckStartItems: a newly looted start item for a routable quest re-plans (guide mode
  switches to live). Test: Befouled Water Globe at Splintertree -> accept at step 2.
- Flight paths: World nodes [7] = flight master (QuestieDB npcFlags & 8 or a flight-master title within 80 yd of the
  taxi node): all 67 nodes matched; FP steps target them (star).
- Objects cannot be targeted in WoW: object objectives carry their spawn clusters (point [15]); clicking the verb
  points the arrow at the nearest one (insecure HookScript on the secure button). Wayward Weapons test: 43 yd.

## Quest availability = Questie's rules (They Call Him Smiling Jim, 2026-12-01)
Report: EasyQuest said accept "They Call Him Smiling Jim" (1282) from Guard Byron; not offered - the player had
completed James Hyal (1302). Root cause: QuestieDB gives 1282 `availableUntilCompleted = 1302`; our routers only
read preQuestSingle/preQuestGroup/exclusiveTo and ignored the rest of Questie's IsDoable. Audit of the old routes
(tools/check_routes.py) found ~63 accepts per route the game would not offer, from four gaps:
- IsDoable fields not read: availableUntilCompleted, nextQuestInChain, breadcrumbForQuestId / breadcrumbs,
  exclusiveTo while in the log, disabledByQuest, parentQuest, availableStartingWith, preQuestGroup exclusive
  alternatives and negative entries, "preQuestGroup only when no preQuestSingle".
- Questie's quest blacklist (Questie/Database/Corrections/QuestieQuestBlacklist.lua) never applied: 2588 quests
  on Forever (Era + IsForever), e.g. Khan Hratha 1380/1381 "replaced by 96222 on Forever", 1318 "not in the
  game", duplicates, event quests. ~10 per old route.
- QuestieDB's dynamic Forever corrections (per faction: givers, chain links) not applied.
- Required level with slack (accept at 29.96 for required 30); improve_head / improve moved follow-up accepts
  before their prerequisite's turn-in (order check covered only a quest's own stops).
Fix:
- tools/questie_runtime.py (lupa) evaluates the blacklist and LoadDynamic -> data/questie_runtime.json.
  build_questdb skips hidden quests, merges faction fixes, exports `gate` {blockDone, blockActive, needActive,
  needStarted, altFor}; build_eq row field 33 GATE.
- router.py / Router.lua: prereqs_met = Questie's IsDoable against completed + in-log; route_ok / R.RouteOk
  replays a candidate route and checks every accept where it happens (used for gated quests at insertion and in
  the tidy pass); required level strict; dropped log quests are now `abandon` steps in cached routes (a breadcrumb
  left in the log closed its target, e.g. Jitters' Growling Gut / Raven Hill); execute() stops at the target level
  (runs at 60 were counted).
- Addon safety nets: accept steps closed for good (completed quest closes them) are left out with a chat line;
  at the planned giver (GOSSIP_SHOW / QUEST_GREETING, NPC name), a quest missing from its list while we meet the
  level is left out and the plan redone.
Result: tools/check_routes.py: 0 unoffered accepts in all 20 routes (was 1263). Live plan check in test_eq.py:
none, including the reporter's character (714 completed, 32 in log, L47.8; no Smiling Jim).
Hours 1-60 plain / dungeons: Orc 161.9/157.7, Troll 162.8/158.1, Undead 161.3/164.0, Tauren 161.6/158.3,
SkyborneH 163.8/163.4, Human 172.3/171.6, Dwarf 167.3/172.2, Gnome 168.5/169.4, NightElf 175.5/175.1,
SkyborneA 172.3/169.7. Open: Dwarf_D and Undead_D slower than plain (forward comparison picks runs that execute worse).

## Steps for the 633 "undoable" quests from downloaded Wowhead pages (2026-12-01)
User downloaded the Wowhead Forever pages for notes/wowhead_links.txt (Downloads/wowhead_pages; comments are lv_comments0 JSON).
- notes/quest_steps/*.txt: compact hand-written steps per quest (Q/S/X lines, format in tools/merge_quest_steps.py),
  each step ~12 words or fewer with map coords from comments/map pins. tools/merge_quest_steps.py -> data/quest_notes.json
  ('replaces' = every item/kill/object objective without a location) and notes/unsolved_quests.md.
- 397 quests got steps (all 633 reviewed); 236 unsolved: dungeon/raid items, BoP dungeon-set upgrades, AQ/Brood rep,
  profession crafting, removed content (Nightmare Incursions, AQ war effort), ~10 with no info anywhere.
- Web lookups: Lunar Festival elder coords (warcraft.wiki.gg), Beads for Brerufa / Burrow Bonding (conquestcapped).
- "Buy on the Auction House" steps for BoE requirements (Moonsteel Broadsword, T0 bracers, motes, Morrowgrain...).
- build_eq OK (Data/Notes.lua 399 entries), test_eq OK.
- Dungeon tags (notes/quest_steps/dungeons.txt, `G <ids> | <dungeon> [| <class>]`): 48 of the unsolved quests are
  done by one 5-player dungeon run but Questie files them under a class/holiday/chain, so they lacked the dungeon flag.
  merge_quest_steps.py -> data/dungeon_tags.json -> build_questdb.tag_dungeon: dungeon flag + id, unplaced objectives
  inside, unknownObjectives cleared; optional class fixes the Forever Just Compensation copies (no class in the data).
  Only these 71 faction rows changed. Raids and multi-dungeon quests (Anthion, Saving the Best, Three Kings...) left out.
  Check: Troll Mage --dungeons batches A Lesson in Literacy into Zul'Farrak and Shards of the Felvine into Dire Maul.
  The cached *_D guide routes (Warrior) were not rebuilt; the live router picks the tags up.

## Shared kills, repaired guide route vs fresh greedy, offline ruin-and-recreate (2026-12-01)
- Shared kills (Router.lua + router.py): an objective stop placed right after another quest's stop on the same monsters
  (<= 60 s apart, its quest picked up before) costs only max(own - other, 25% own, 15 s); the pair is glued (never split
  or moved), its kill XP counted once (scan, value, play/R.Play, execute). Offline effect is inside greedy noise.
- Greedy noise: min-vs-grind 0.35 -> 0.36 moves hours-to-60 by -1.4..+3.8 h per race. Compare many races, not one.
- play() now mirrors execute() (kill XP at objective stops, only DANGER_REAL of danger as time): it was 20-40% low per
  window (RCHECK=1 prints executed vs projected). Lua R.Play got the same two fixes.
- router.py --lns N: per window, ruin (around a spot / a stretch / random few of the head) + randomized greedy recreate
  (plan_lookahead seed=, noise=), kept if the XP projected SCORE_H (6) h ahead is higher. Forward only, no past pace.
  To level 30, 10 races: lns 30 ~ -0.2 h (noise), lns 100 -0.6 h avg (-1.4%), 8 of 9 better. build_routes.py runs all
  20 routes in parallel (12 cores).
- Live (Router.lua R.Plan -> withRepaired): every plan also builds the guide route repaired for this character
  (R.CachedSeed: guide from ~2 levels below us to 3 above, done/skipped/dungeon quests out, stops rebuilt from our
  state; PlanWindow opts.seed drops what does not fit - a guide quest fits if any ladder rung allows it, as Guide.fits
  - then greedy fills/extends) and keeps whichever projects more XP 6 h ahead (R.Score). Debug lines in chat
  (/nq debug, default on): both plans' projections, what the repair dropped and why, which won.
- tools/test_repair.py: characters who followed the guide to level X skipping a share of it; prints the debug lines.
  Before the route rebuild: repaired wins 2 of 8 (Dwarf 18 +2.1%, Troll 35 +23.5%), fresh greedy the rest (-6..-23%).

## Quest links in the window + quest log panel (2026-12-01)
User: quest names should be the game's quest links (tooltip on hover, shift-click links them in chat).
- Forever has native quest links (Questie's ChatFilter matches |Hquest:id:level|h; EllesmereUI uses GetQuestLink(questID)).
- Guide.QuestLink(id): GetQuestLink(id) when it returns a link (pcall, secret-value check), else built like RXPGuides:
  |cffffff00|Hquest:id:level|h[name]|h|r. Every quest name in step text and NoobQuest chat lines is a link now.
  G.Plain / Core plainText strip links to their name (arrow titles, dumps, test output).
- UI.lua: main window and quest panel SetHyperlinksEnabled; enter = GameTooltip:SetHyperlink (fallback: our name,
  level, log objectives), click = ChatEdit_InsertLink on shift with chat open, else SetItemRef.
- "Quests" button (/nq quests): panel left of the window, every log quest as a link in plan order with
  ready to turn in / step N / skipped / why not planned (R.dropped reason).
- Fix: the settings window and new panel start hidden (new frames are shown, so the first toggle hid them).
- test_eq.py "quest links" check. Not verified in the client yet.

## Arrow retry, next-leg prefetch, Fly line (2026-12-01)
User: the arrow sometimes never shows until /reload; precompute the next path when idle; show flights as a step.
- Guide.lua navigate(): lastNav was set before API.Navigate, which refuses in combat, while Nav loads after login, on a
  taxi or in an instance - the step then never got its arrow. Now set only when Navigate returns true (retried every
  2 s refresh), and cleared when our journey ended for a reason other than arrived/replaced/cancelled.
- prefetch(): when JourneyState is neither pending nor settling, API.PlanRoute("NoobQuest-ahead") from this step's
  place to the next one's, result discarded: warms the next area's grids, flight/boat plan and endpoint costs. The
  walk from the player's real position is still searched live (it cannot be known ahead). Not measured in the client.
- STEP.FLY (shown only): G.FlightLine() reads API.Journey(); a "flight" leg in our journey becomes a top line
  "Fly to <dest> from <node> (talk to <flight master>)", matched to W.nodes within 80 yd; the verb targets + stars him.
- Checked offline with a stubbed Nav API (refuse -> retry, no resend while alive/after arrival, resend after error,
  fly line text/target, other owner ignored). Not verified in the client yet.

## Mount speed from projected level 40 inside a plan (2026-12-01)
- Travel.lua keeps one model per speed (foot 7 yd/s, mount 11.2 yd/s; own node table + caches each). T.SecondsAt(a, b,
  level) uses the mount from 40 on. Used by R.Play (scoring) and by insertStops from the route index the scan projects
  at 40+ (mountAt). Before, a plan used the speed of the level it was made at for its whole length.
- router.py: Travel.at(level) (mounted twin, rebuilt with the base when flight paths are learned); play(), execute()
  (mid-window too, FP/bind detours) and insert_stops (MOUNT_AT from plan_lookahead's scan) use it.
- Troll to 46 offline: identical to 40, 40->46 in 19.2 h instead of 20.0 h (96.2 -> 95.4 h). Small because offline
  windows already re-planned at mount speed once a window started at 40+. Guide routes not rebuilt yet.

## One router: guide routes built by the addon's own Lua (2026-12-02)
- tools/router.py and tools/route_dungeons.py are gone. Guide routes come from eq_src/Simulate.lua (not in the .toc):
  it plays a fresh character from level 1 with R.Plan and walks each plan the way R.Play models it (travel or the
  hearthstone, real share of danger time, kill XP at objective stops, quest XP at turn-ins, run XP, flight paths and
  the hearthstone set where ToSteps puts them, log quests the plan drops abandoned), 40 turn-ins per plan. The rows it
  records are ToSteps rows, i.e. exactly the addon's EQ.Route format.
- Ruin-and-recreate lives in Router.lua (R.Improve; R.LNS.iters, 0 in game): ruin around a spot / a stretch / a random
  few of the next 80 turn-ins, refill with PlanWindow opts.seed + opts.noise (Park-Miller RNG, seeded per route),
  keep if R.Score (XP projected 6 h ahead) is higher. Dungeon quests stay with their run (opts.keepDungeons).
- tools/build_routes.py is the thin wrapper: LuaJIT (lupa.luajit21), a few load-time stubs, one process per route,
  writes data/route_*.json {summary, rows, t}. build_eq.py packs rows as they are (old W.pace table and R.Pace removed:
  nothing read them). check_routes.py and test_repair.py read rows.
- Speed: a 1-60 route without search 15-25 s (dungeon variants ~60 s); all 20 routes in ~1 min without search.
  Search (Lua model, hours to 60): 40 iterations per plan faster in 16 of 20 routes, -3.0 h avg (-1.7%); 11.2 min for
  all 20 on 12 cores, so the default is 30.
