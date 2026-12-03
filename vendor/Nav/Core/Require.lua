local NoobQuestNavCoreHostChunk = function(...) local addonName, ns = ...

-- The one client icon this addon shows for itself in game, declared once in the TOC and read here so no other file
-- repeats the path. The leaderboard tab and every other identity surface draw this value.
ns.Icon = C_AddOns.GetAddOnMetadata(addonName, "X-NoobQuestNav-Icon")

-- The game refuses to load this addon when NoobQuestNavCore is absent (## Dependencies), but an older NoobQuestNavCore still
-- loads. Its API version stays at 1 while it adds members, so a core is out of date when a member this addon calls is
-- missing, never because of a version comparison.
--
-- API 1 has the tracker host, the map and settings openers, the
-- text helper, the quest log tabs and the context menu, all of which this addon calls. The API kit arrived after it
-- (NoobQuestNavCore 1.1.0), and Core/API.lua builds this addon's own API on its Hub and NotReady. The tracker section and
-- line arrived after it too (NoobQuestNavCore 1.2.0), and UI/Tracker.lua builds its section with Section.Create and
-- Section.UpdateText and makes its objectives clickable with Line.SetInteractive. Publishing to the suite's list
-- (APIKit.Publish) is guarded by the kit's minor, so an older kit is not a reason to stop. The step markers arrived in
-- NoobQuestNavCore 1.11.0 (Art minor 2): UI/Art.lua's NumberFile is Art.Marker and UI/Arrow.lua's no-number centre is
-- Art.Diamond, so the addon's own media/Numbers art is gone. QuestLogTabs.SetTabShown arrived in NoobQuestNavCore 1.12.0,
-- and UI/ServicesPanel.lua calls it unguarded once the world map loads, so a 1.11 core stopped the addon with a Lua
-- error instead of this line (#1060). Members the addon checks where it calls them (Credits, SettingsSections,
-- APIKit.Publish) stay out. The tracker map menu requires NoobQuestNavCore.Open.
--
-- The warning itself is Core/ForeverRequire.lua, shared by every Forever addon: one line on screen, never a chat
-- message, naming the addon to update and never NoobQuestNavCore.
local ready = NoobQuestNavCore ~= nil
	and type(NoobQuestNavCore.Open) == "function"
	and type(NoobQuestNavCore.APIKit) == "table"
	and type(NoobQuestNavCore.APIKit.Hub) == "function"
	and type(NoobQuestNavCore.APIKit.NotReady) == "function"
	and type(NoobQuestNavCore.TrackerSection) == "table"
	and type(NoobQuestNavCore.TrackerSection.Create) == "function"
	and type(NoobQuestNavCore.TrackerSection.UpdateText) == "function"
	and type(NoobQuestNavCore.TrackerLine) == "table"
	and type(NoobQuestNavCore.TrackerLine.SetInteractive) == "function"
	and type(NoobQuestNavCore.Art) == "table"
	and type(NoobQuestNavCore.Art.Marker) == "function"
	and type(NoobQuestNavCore.Art.Diamond) == "function"
	and type(NoobQuestNavCore.QuestLogTabs) == "table"
	and type(NoobQuestNavCore.QuestLogTabs.SetTabShown) == "function"

-- UI/Settings.lua's slash words (tests/core_dependency_spec.lua keeps the two lists equal). A stopped addon still
-- answers them with the line that names the fix, as its addon compartment entry does (#996).
ns.Slash = { key = "NOOBQUESTNAV", "/nqnav", "/noobquestnav" }

ns.NoobQuestNavRequire(ready, ns.Slash)

end local _, NoobQuestNavCoreHostNs = ... if type(NoobQuestNavCoreHostNs) == "table" and type(NoobQuestNavCoreHostNs.NoobQuestNavCoreHostChunks) == "table" then local chunks = NoobQuestNavCoreHostNs.NoobQuestNavCoreHostChunks chunks[#chunks + 1] = NoobQuestNavCoreHostChunk else return NoobQuestNavCoreHostChunk(...) end
