local addon, host = ...
host.NoobQuestNavCoreCopy = NoobQuestNavCoreLoader.Begin(addon, 1017008, "b03729599b086c5b400dcf3aacfdcf8138d41741a0297894039bd5d39acdbf11", 38)
local offered, reason = NoobQuestNavCoreLoader.OfferStore(addon, "NoobQuestNavDB")
assert(offered or reason == "late", reason)
