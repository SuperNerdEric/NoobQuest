local _, host = ...
host.NoobQuestNavCoreCopy:Define(function(_, ns)
ns.TrackerLine.template = "NoobQuestNav_ForeverCore_ForeverTrackerInteractiveLineTemplate"
end)
local sealed, reason = host.NoobQuestNavCoreCopy:Seal()
assert(sealed or reason == "late", reason)
