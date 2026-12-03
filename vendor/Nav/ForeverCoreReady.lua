local addon, host = ...
local readyCore, resources, loaded, started
local function initialize(...)

end
local function tryStart()
if loaded and readyCore and not started then
started = true
initialize(addon, host, readyCore, resources)
end
end
local frame = CreateFrame("Frame")
frame:RegisterEvent("ADDON_LOADED")
frame:SetScript("OnEvent", function(self, _, name)
if name ~= addon then return end
self:UnregisterEvent("ADDON_LOADED")
if NoobQuestNavDB == nil then NoobQuestNavDB = {} end
assert(type(NoobQuestNavDB) == "table", "account SavedVariables must be a table")
loaded = true
tryStart()
end)
NoobQuestNavCoreLoader.OnReady(function(core, selected)
if core == nil then return end
assert(core.API == 2, "incompatible NoobQuestNavCore API")
assert(type(core.Register) == "function", "NoobQuestNavCore Register unavailable")
assert(type(core.TrackerLine) == "table", "NoobQuestNavCore TrackerLine unavailable")
if selected.mode == "legacy" then
assert(type(core.TrackerLine.SetInteractive) == "function", "unsupported legacy TrackerLine")
if core.TrackerLine.template == nil then core.TrackerLine.template = "NoobQuestNavTrackerInteractiveLineTemplate" end
end
local template = core.TrackerLine.template
assert(type(template) == "string", "NoobQuestNavCore template unavailable")
resources = { template = template, mode = selected.mode, root = selected.root }
readyCore = core
tryStart()
end)
