"""Vendor ShortestPathForever (GPL-3.0-or-later) into vendor/Nav as NoobQuest's own navigation ("NoobQuestNav").

    python tools/vendor_spf.py            copy the standalone addon from the client folder, then rebrand
    python tools/vendor_spf.py --rebrand  only rebrand vendor/ in place (idempotent)

The embedded copy shares nothing with the standalone ShortestPathForever, RestedXP or TomTom, so all of them can be
installed next to NoobQuest, each as if the other did not exist:
 - every global it defines is renamed: the API table, frame and template names, Settings variables, key bindings,
   slash words (/nqnav, /noobquestnav), the path-data table and the SavedVariables (NoobQuestNavDB / NoobQuestNavCharDB)
 - its ForeverCore is private: every Forever* global (the library facade, its loader registry, ForeverCoreDB, frame
   and font names) is NoobQuestNav*, and the TOC tags are X-NoobQuestNav*, so it never joins the standalone's library
   election, shares its quest log tabs or settings, or shows up as a Forever addon; no OptionalDeps on either
 - media paths point at NoobQuest\\Nav\\media, whose art is NoobQuest's own (tools/make_media.py draws it)
 - the user-facing name is "NoobQuest Navigation" (the credits keep their original wording)
 - it never follows another guide: the RestedXP, Guidelime, Dugi and Zygor followers and the TomTom shim start off
   (and are turned off once in older saves), and it never claims /way
 - it runs beside the standalone ShortestPathForever, each with its own journey (both arrows and lines may show):
   the embedded copy never writes or reacts to the game's one map waypoint or super-tracking, so neither takes the
   other's waypoint for a player pin and stops its guide
 - it only ever guides NoobQuest's steps: no journey from a shift-click on the map, a map pin, a focused quest, a
   quest menu, the Nearby services or /way; no "Shift-click to plan a journey" hints; no Journey section in the
   quest tracker and no Nearby services (tab, tracking-menu entry, /spfnear). With the standalone installed, those are its own.
"""
import os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENDOR = os.path.join(ROOT, 'vendor')
DST = os.path.join(VENDOR, 'Nav')
SKIP_DIRS = {'.git', '.github', 'docs', 'tests', 'tools'}
KEEP_NAME = ('Data/Credits.lua', 'Libs/ForeverCore/Data/Credits.lua')   # contributors' own words stay as written

OLD_GUARD = re.compile(r'-- (?:RXPGuides_ForeverSafe|NoobQuest): do not start this embedded copy.*?\nend\n', re.S)

# (file, old, new): NoobQuest's own behaviour. Each old text must be found once, unless new is already there.
PATCHES = [
    ('Core/Core.lua', '\ttomtom = true,\n', '\ttomtom = false,   -- NoobQuest: no TomTom shim (it would define a global TomTom)\n'),
    ('Core/Core.lua', '\trestedxp = true,\n', '\trestedxp = false,   -- NoobQuest: never follows another guide\n'),
    ('Core/Core.lua', '\tguidelime = true,\n', '\tguidelime = false,\n'),
    ('Core/Core.lua', '\tfor key, value in pairs(DEFAULTS) do\n\t\tif ns.db[key] == nil then\n\t\t\tns.db[key] = value\n\t\tend\n\tend\n',
     '\t-- NoobQuest: the embedded navigation follows NoobQuest only. Saves from before this turn the guide followers and\n'
     '\t-- the TomTom shim off once; a player may still turn one back on in the settings.\n'
     '\tif ns.db.noobQuestOwnGuide == nil then\n'
     '\t\tfor _, key in ipairs({ "restedxp", "guidelime", "dugi", "zygor", "tomtom", "tomtomFollow", "tomtomArrow" }) do\n'
     '\t\t\tns.db[key] = false\n'
     '\t\tend\n'
     '\t\tns.db.noobQuestOwnGuide = 1\n'
     '\tend\n'
     '\tfor key, value in pairs(DEFAULTS) do\n\t\tif ns.db[key] == nil then\n\t\t\tns.db[key] = value\n\t\tend\n\tend\n'),
    ('Core/Way.lua', 'local function WayTaken(loggedIn)\n',
     'local function WayTaken(loggedIn)\n\tdo return true end   -- NoobQuest: /way stays with TomTom or the standalone addon; /nqnav way works\n'),
    # --- NoobQuest: runs beside the standalone ShortestPathForever, guiding NoobQuest's steps only ---
    ('Core/Core.lua', '\tfor key, value in pairs(DEFAULTS) do\n\t\tif ns.db[key] == nil then\n\t\t\tns.db[key] = value\n\t\tend\n\tend\n',
     '\tfor key, value in pairs(DEFAULTS) do\n\t\tif ns.db[key] == nil then\n\t\t\tns.db[key] = value\n\t\tend\n\tend\n'
     '\t-- NoobQuest: no Nearby tab or map button (their picks would plan a journey of the player\'s own), no Journey\n'
     '\t-- section in the quest tracker, no map-pin or focused-quest journeys and no "Shift-click to plan" hints.\n'
     '\tfor key, value in pairs({ nearbyTab = false, nearbyMapButton = false, journeyTracker = false, tracker = false,\n'
     '\t\tfocusedQuest = false, mapPinRoutes = false, journeyHint = false, minimapHint = false }) do\n'
     '\t\tns.db[key] = value\n'
     '\tend\n'),
    ('Core/API.lua', 'local function NavigateRoute(owner, stops, options, checked)\n',
     'local function NavigateRoute(owner, stops, options, checked)\n'
     '\tif owner ~= "NoobQuest" then   -- NoobQuest: only NoobQuest\'s own steps are guided\n'
     '\t\treturn false\n'
     '\tend\n'),
    ('Core/API.lua', 'function ns.JourneyOwner()\n\treturn route and route.owner\nend\n',
     'function ns.JourneyOwner()\n\treturn route and route.owner\nend\n\n'
     '-- NoobQuest: a journey starts only for a stop of the route NoobQuest submitted (or the goal it is already on).\n'
     '-- A player\'s click, pin, quest or Nearby pick is a new point of no route, so it never replaces NoobQuest\'s.\n'
     '---@param point SPFPoint?\n'
     '---@return boolean\n'
     'function ns.NoobQuestOwnsPoint(point)\n'
     '\tif not (point and route and route.owner == "NoobQuest") then\n'
     '\t\treturn false\n'
     '\tend\n'
     '\tif point == ns.JourneyGoal() then\n'
     '\t\treturn true\n'
     '\tend\n'
     '\tfor _, p in ipairs(route.points) do\n'
     '\t\tif p == point or p == point.stop then\n'
     '\t\t\treturn true\n'
     '\t\tend\n'
     '\tend\n'
     '\treturn false\n'
     'end\n'),
    ('Journey/Journey.lua', 'function ns.StartJourney(point, policy)\n\tForgetPendingFocus()\n',
     'function ns.StartJourney(point, policy)\n'
     '\tif not ns.NoobQuestOwnsPoint(point) then   -- NoobQuest: no journey of the player\'s own\n'
     '\t\treturn false\n'
     '\tend\n'
     '\tForgetPendingFocus()\n'),
    # the game's one map waypoint and super-tracking are left to the player and the standalone addon
    ('Journey/Journey.lua', '\tdriver:RegisterEvent("SUPER_TRACKING_CHANGED")\n\tdriver:RegisterEvent("USER_WAYPOINT_UPDATED")\n',
     '\t-- NoobQuest: never reacts to the game\'s map waypoint or super-tracking (another addon\'s or the player\'s)\n'),
    ('Journey/JourneyGuide.lua', 'local function GuideWaypoint(point, fading)\n',
     'local function GuideWaypoint(point, fading)\n'
     '\tdo return false end   -- NoobQuest: never writes the game\'s map waypoint; the arrow leads\n'),
    ('Journey/JourneyGuide.lua', 'local function HideGuideWaypointPin(provider)\n',
     'local function HideGuideWaypointPin(provider)\n'
     '\tdo return end   -- NoobQuest: the game\'s waypoint pin is not ours to show or hide\n'),
    ('Journey/JourneyGuide.lua', 'local function RefreshNativeMarker()\n',
     'local function RefreshNativeMarker()\n'
     '\tdo return end   -- NoobQuest: the game\'s waypoint marker is not ours to restyle\n'),
    ('Journey/JourneyGuide.lua', 'function Guide.TrackingChanged(event, waypointOwner)\n',
     'function Guide.TrackingChanged(event, waypointOwner)\n'
     '\tdo return end   -- NoobQuest: another waypoint never stops our guide\n'),
    ('Journey/JourneyGuide.lua', 'local function ClearOrphanWaypoint()\n',
     'local function ClearOrphanWaypoint()\n'
     '\tif ns.charDB then   -- NoobQuest: we write no waypoint; one saved by an older build is left alone\n'
     '\t\tns.charDB.guideWaypoint = nil\n'
     '\tend\n'
     '\tdo return end\n'),
    # no shift-click (or alt-click) journeys, no hints about them, no quest-menu entries
    ('Journey/JourneyInput.lua', 'function ns.JourneyKeyDown()\n',
     'function ns.JourneyKeyDown()\n\tdo return false end   -- NoobQuest: map clicks are the game\'s (or the standalone\'s)\n'),
    ('Journey/JourneyInput.lua', 'function ns.JourneyClickHint(format)\n',
     'function ns.JourneyClickHint(format)\n\tdo return nil end   -- NoobQuest: no click plans a journey\n'),
    ('Journey/JourneyInput.lua', 'function ns.AddQuestMenuEntry(root, questID)\n',
     'function ns.AddQuestMenuEntry(root, questID)\n\tdo return end   -- NoobQuest: no "Plan journey" menu entries\n'),
    ('Journey/CompanionPins.lua', 'function Pins.ShiftRouteModifier()\n',
     'function Pins.ShiftRouteModifier()\n\tdo return false end   -- NoobQuest: no shift-click journeys\n'),
    # no Journey section in the quest tracker
    ('UI/Tracker.lua', 'ns.Init(function()\n\t-- The shared column builds the section',
     'ns.Init(function()\n\tdo return end   -- NoobQuest: no Journey section in the quest tracker\n\t-- The shared column builds the section'),
    # NoobQuest's own arrow and objective icons (tools/make_media.py), looked up in our folder: ForeverCore's numbered
    # rings come from whichever ForeverCore copy is elected, which is ShortestPathForever's when it is installed, and
    # the client's arrow atlas is the one it draws too. The icon in the arrow's centre (and on the stop pin and the
    # compass) says what you do where it leads: NoobQuest's current step (NoobQuest.ArrowIcon, from its objective
    # catalog), a corpse run's gravestone, or a wing on the leg to a flight master.
    ('UI/Art.lua', 'function ns.NumberFile(number)\n\treturn ForeverCore.Art.Marker(number)\nend\n',
     '-- NoobQuest: the objective icon for where the arrow leads (Nav/media/Markers/<icon>)\n'
     'local MARKERS = [[Interface\\AddOns\\NoobQuest\\Nav\\media\\Markers\\]]\n'
     'function ns.NoobQuestMarker(stop, goal)\n'
     '\tlocal icon\n'
     '\tif (goal and goal.corpse) or (stop and stop.corpse) then\n'
     '\t\ticon = "Corpse"\n'
     '\telseif stop and stop.kind == "taxi" then\n'
     '\t\ticon = "Flight"\n'
     '\telse\n'
     '\t\tlocal nq = rawget(_G, "NoobQuest")\n'
     '\t\tlocal ok, got = pcall(function()\n'
     '\t\t\treturn type(nq) == "table" and nq.ArrowIcon and nq.ArrowIcon()\n'
     '\t\tend)\n'
     '\t\ticon = ok and type(got) == "string" and got or nil\n'
     '\tend\n'
     '\treturn MARKERS .. (icon or "Travel")\n'
     'end\n\n'
     '-- NoobQuest: stop pins and the compass wear the same icon as the arrow (NoobQuest guides one stop at a time)\n'
     'function ns.NumberFile(number)\n'
     '\treturn ns.NoobQuestMarker()\n'
     'end\n\n'
     'ns.GOAL_MARKER_FILE = MARKERS .. "Travel"\n'),
    ('UI/Arrow.lua', 'local file = (stepEnd and ns.NumberFile(stepEnd.number)) or ForeverCore.Art.Diamond()\n',
     'local file = ns.NoobQuestMarker(stepEnd, destination)   -- NoobQuest: the objective icon\n'),
    ('UI/Arrow.lua', '\tframe.iconFile = ForeverCore.Art.Diamond()\n', '\tframe.iconFile = ns.GOAL_MARKER_FILE\n'),
    ('UI/Arrow.lua', '\tframe.Arrow:SetAtlas("Navigation-Tracked-Arrow", true)\n',
     '\tframe.Arrow:SetTexture([[Interface\\AddOns\\NoobQuest\\Nav\\media\\Arrow]])   -- NoobQuest: own arrow\n'
     '\tframe.Arrow:SetSize(26, 26)\n'),
    # NoobQuest: the goal pin on the world map, the minimap and the floating destination pin wears the same objective
    # icon as the arrow, centred on the spot (a round badge, not a pin standing on its point).
    ('UI/Art.lua', '\tif active == nil then\n\t\tactive = ns.GoalPinActive()\n\tend\n'
     '\treturn active and ns.PIN_FILE or (ns.PIN_INACTIVE_FILE or ns.PIN_FILE)\n',
     '\treturn ns.NoobQuestMarker(nil, ns.JourneyGoal and ns.JourneyGoal())   -- NoobQuest: the objective icon\n'),
    ('UI/StopPin.lua', '\t\tself.Texture:SetPoint("BOTTOM", self, "CENTER")\n'
     '\t\tself:SetHitRectInsets(0, 0, -goalSize / 2, goalSize / 2)\n',
     '\t\tself.Texture:SetPoint("CENTER")   -- NoobQuest: a round icon, centred on the goal\n'
     '\t\tself:SetHitRectInsets(0, 0, 0, 0)\n'),
    ('UI/Route.lua', '\t\tif ringed ~= self.goalRinged then\n\t\t\tself.goalRinged = ringed\n',
     '\t\tlocal goalFile = not ringed and ns.GoalPinFile() or nil   -- NoobQuest: redraw when the step\'s icon changes\n'
     '\t\tif ringed ~= self.goalRinged or goalFile ~= self.goalFile then\n'
     '\t\t\tself.goalRinged, self.goalFile = ringed, goalFile\n'),
    # NoobQuest: the goal pin's tooltip is headed NoobQuest, with the step under it; no "Journey" wording, and no
    # pointer to the journey tracker, which NoobQuest does not show.
    ('Journey/Journey.lua', '\treturn string.format(L["Journey to %s"], place(ns.PlaceLabel(point)))\n',
     '\treturn place(ns.PlaceLabel(point))   -- NoobQuest: no "Journey to"\n'),
    ('UI/StopPin.lua', '\t\t\tif i == 1 then\n\t\t\t\tAddTitleLine(count, left)\n',
     '\t\t\tif i == 1 then\n\t\t\t\tAddTitleLine("NoobQuest", left)\n'
     '\t\t\t\tGameTooltip_AddNormalLine(GameTooltip, count)\n'),
    ('UI/StopPin.lua', '\t\tAddTitleLine(title, left)\n\t\tAddGround(1)\n',
     '\t\tAddTitleLine("NoobQuest", left)\n'
     '\t\tGameTooltip_AddColoredLine(GameTooltip, title, HIGHLIGHT_FONT_COLOR)\n\t\tAddGround(1)\n'),
    ('UI/StopPin.lua', '\tGameTooltip_AddNormalLine(GameTooltip, L["Right-click to clear"])\n'
     '\tGameTooltip_AddNormalLine(\n\t\tGameTooltip,\n'
     '\t\tstring.format(L["Or choose %s in the journey tracker menu."], L["Clear journey"])\n\t)\n',
     '\tGameTooltip_AddNormalLine(GameTooltip, L["Right-click to clear"])   -- NoobQuest: no journey tracker\n'),
    ('UI/DestinationPin.lua', '\tpin.Distance:SetPoint("TOP", pin, "TOP", 0, -PIN_SIZE + 4)\n',
     '\tpin.Distance:SetPoint("TOP", pin, "TOP", 0, -PIN_SIZE - 1)   -- NoobQuest: under the round icon\n'),
    # NoobQuest: no Nearby services anywhere: no quest log tab (the standalone registers the same tab), no submenu in
    # the map and minimap tracking menus, no /spfnear (the standalone's own slash word).
    ('UI/ServicesPanel.lua', '\tEventUtil.ContinueOnAddOnLoaded("Blizzard_WorldMap", Attach)\n',
     '\t-- NoobQuest: no Nearby services tab in the quest log (Attach is never run)\n'),
    ('UI/Nearby.lua', 'ns.Init(function()\n\tns.ModifyMenu("MENU_WORLD_MAP_TRACKING", "nearby", AddTrackingEntry)\n',
     'ns.Init(function()\n\tdo return end   -- NoobQuest: no Nearby services menu entry or slash word\n'
     '\tns.ModifyMenu("MENU_WORLD_MAP_TRACKING", "nearby", AddTrackingEntry)\n'),
]


def rewrite(text, rel):
    t = re.sub(r'AddOns([\\/]+)ShortestPathForever([\\/]+)',
               lambda m: 'AddOns' + m.group(1) + 'NoobQuest' + m.group(1) + 'Nav' + m.group(2), text)
    t = t.replace('ShortestPathForeverCharDB', 'NoobQuestNavCharDB').replace('ShortestPathForeverDB', 'NoobQuestNavDB')
    t = t.replace('ShortestPathForever', 'NoobQuestNav').replace('SHORTESTPATHFOREVER', 'NOOBQUESTNAV')
    t = t.replace('/shortestpath', '/noobquestnav')
    t = re.sub(r'(?<![\w/\\.])/path\b', '/nqnav', t)
    if rel not in KEEP_NAME:
        t = t.replace('Shortest Path Forever', 'NoobQuest Navigation').replace('Shortest Path', 'NoobQuest')
    t = OLD_GUARD.sub('', t)
    # A private ForeverCore: every Forever* global (the ForeverCore facade, its loader registry, ForeverCoreDB, frame
    # and font names such as ForeverTrackerCompanion) becomes NoobQuestNav*, so the embedded library never joins the
    # standalone's election or shares its state. File and folder names (Libs\ForeverCore\, ForeverCoreHost.lua) stay.
    t = re.sub(r'(?<![\w\\/])Forever(?=[A-Z])(?![A-Za-z0-9_]*\.(?:lua|xml|toc)\b)', 'NoobQuestNav', t)
    # The suite's TOC tags (X-Forever-Core etc.), which Forever addons read off every installed addon.
    t = t.replace('X-Forever', 'X-NoobQuestNav')
    return t


def rebrand():
    n_rw = 0
    for root, _, files in os.walk(DST):
        for fn in files:
            if not fn.endswith(('.lua', '.xml', '.json')):
                continue
            p = os.path.join(root, fn)
            rel = os.path.relpath(p, DST).replace(os.sep, '/')
            s = open(p, encoding='utf-8', errors='surrogateescape').read()
            t = rewrite(s, rel)
            if t != s:
                n_rw += 1
                open(p, 'w', encoding='utf-8', errors='surrogateescape', newline='').write(t)
    for rel, old, new in PATCHES:
        old, new = rewrite(old, rel), rewrite(new, rel)   # patches are written against upstream names
        p = os.path.join(DST, rel)
        s = open(p, encoding='utf-8').read()
        if new in s:
            continue
        if s.count(old) != 1:
            sys.exit(f'patch for {rel} no longer applies: {old[:60]!r}')
        open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
        n_rw += 1
    for p in (os.path.join(VENDOR, 'Bindings.xml'), os.path.join(VENDOR, 'nav_toc.txt')):
        s = open(p, encoding='utf-8-sig').read()
        t = rewrite(s, '')
        if p.endswith('nav_toc.txt'):   # loads after nothing of the standalone's: not it, not ForeverCore, not RXP
            t = re.sub(r'(## OptionalDeps: )([^\n]*)', lambda m: m.group(1) + ', '.join(
                d for d in m.group(2).split(', ')
                if d not in ('NoobQuestNav', 'ShortestPathForever', 'NoobQuestNavCore', 'ForeverCore', 'RXPGuides')), t)
        if t != s:
            n_rw += 1
            open(p, 'w', encoding='utf-8', newline='').write(t)
    print(f'rebranded vendor/: {n_rw} files changed')


def vendor():
    import qdb
    spf = os.path.join(qdb.ADDONS, 'ShortestPathForever')
    if os.path.isdir(DST):
        shutil.rmtree(DST)
    shutil.copytree(spf, DST, ignore=lambda d, names: [n for n in names if n in SKIP_DIRS])
    for f in ('media', os.path.join('Libs', 'ForeverCore', 'media')):   # never ship their art: make_media.py draws ours
        shutil.rmtree(os.path.join(DST, f), ignore_errors=True)
    toc = open(os.path.join(spf, 'ShortestPathForever.toc'), encoding='utf-8-sig').read().splitlines()
    files, meta = [], []
    for line in toc:
        s = line.strip()
        if not s or s.startswith('#') and not s.startswith('## '):
            continue
        if s.startswith('## '):
            key = s[3:].split(':', 1)[0].strip()
            if key in ('Interface', 'Title', 'Notes', 'Author', 'Version', 'Category', 'IconTexture', 'SavedVariables',
                       'SavedVariablesPerCharacter', 'AddonCompartmentFunc', 'X-Curse-Project-ID', 'X-Website',
                       'X-Donate', 'X-License'):
                continue
            meta.append(s)
        else:
            files.append('Nav\\' + s)
    open(os.path.join(VENDOR, 'nav_toc.txt'), 'w', encoding='utf-8').write('\n'.join(meta + files) + '\n')
    if os.path.exists(os.path.join(spf, 'Bindings.xml')):
        shutil.copy(os.path.join(spf, 'Bindings.xml'), os.path.join(VENDOR, 'Bindings.xml'))
    print(f'vendored SPF -> {DST}; {len(files)} TOC entries')
    rebrand()
    import make_media
    make_media.main()


if __name__ == '__main__':
    rebrand() if '--rebrand' in sys.argv else vendor()
