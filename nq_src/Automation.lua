-- NoobQuest quest automation (like RestedXP's): at a quest NPC, accept the quests the plan picks up and turn in the
-- quests it can. Hold Ctrl to pause. Escort quests are left to the player unless "autoEscort" is on (they start at
-- once: accept when the party is ready). Rewards with a choice are left to the player.
-- Calls used here are the ones RXPGuides' QuestAutomation uses on Forever (GOSSIP_SHOW / QUEST_GREETING /
-- QUEST_DETAIL / QUEST_PROGRESS / QUEST_COMPLETE / QUEST_ACCEPT_CONFIRM).
local NQ = NoobQuest
local A = {}
NQ.Automation = A
local STEP = NQ.STEP

local function on()
	return NQ.db and NQ.db.autoQuests and not IsControlKeyDown()
end

local function isEscort(id)
	local q = NQ.Q and NQ.Q[id]
	return q and NQ.HasBit(q[NQ.F.FLAGS], NQ.FLAG.escort)
end

-- quests the plan picks up: accept steps in the live plan, or the guide route's next stretch
local function planned(id, kind)
	local G = NQ.Guide
	for _, s in ipairs(G.steps or {}) do if s[1] == kind and s[2] == id then return true end end
	if G.mode == "cached" and NQ.Route then
		local i = NQ.char.routeIndex or 1
		for k = i, math.min(#NQ.Route, i + 150) do
			local s = NQ.Route[k]
			if s[1] == kind and s[2] == id then return true end
		end
	end
	return false
end

function A.WantAccept(id)
	if not id or not on() or NQ.char.skipped[id] then return false end
	if isEscort(id) and not NQ.db.autoEscort then return false end
	return planned(id, STEP.ACCEPT)
end

-- turn in what the plan turns in, and any routable quest we finished (it only gives XP); never a skipped one
function A.WantTurnIn(id)
	if not id or not on() or NQ.char.skipped[id] then return false end
	return planned(id, STEP.TURNIN) or (NQ.Q and NQ.Q[id] ~= nil)
end

local function byName(name, set)   -- old-style greeting lists titles: find the quest id
	for id in pairs(set or {}) do
		local q = NQ.Q[id]
		if q and q[NQ.F.NAME] == name then return id end
	end
end

local handlers = {}

-- quests an NPC just showed us (detail window) or we just accepted: proof the giver offers them. Right after an accept
-- the gossip window comes back without the quest before the quest log (and NQ.state.log) has it, so the safety net
-- below must not read that as "not offered".
local seen = {}
local SEEN_FOR = 120   -- seconds
local function markSeen(id) if id and id > 0 then seen[id] = GetTime() end end
local function recentlySeen(id)
	local t = seen[id]
	return t ~= nil and GetTime() - t < SEEN_FOR
end

-- Safety net: at the giver of the current accept step, the quest is not in the NPC's list although we are high enough
-- (the data missed a rule that closes it). Leave it out from now on and plan again, so the guide never waits on a
-- quest the game will not give. ids: available quest ids (gossip), or nil with titles (old-style greeting).
-- The verdict waits RECHECK_AFTER seconds and checks again, so an accept the quest log has not caught up with yet (the
-- list comes back without the quest before QUEST_ACCEPTED) never reads as "not offered".
local RECHECK_AFTER = 2   -- seconds
local pending = {}        -- quest id -> a recheck is scheduled

-- the current accept step's quest, if it still looks missing (not taken, done, skipped, or just offered / accepted)
local function stillMissing(id)
	local G = NQ.Guide
	local s = G and G.steps and G.steps[1]
	if not s or s[1] ~= STEP.ACCEPT or s[2] ~= id then return nil end
	local q = NQ.Q and NQ.Q[id]
	if not q or NQ.state.log[id] or NQ.state.completed[id] or NQ.char.skipped[id] then return nil end
	if recentlySeen(id) then return nil end
	if C_QuestLog and C_QuestLog.IsOnQuest then
		local ok, onq = pcall(C_QuestLog.IsOnQuest, id)
		if ok and onq then return nil end
	end
	return q
end

local function offeredText(ids, titles)
	local out = {}
	for _, v in ipairs(ids or {}) do out[#out + 1] = tostring(v) end
	for _, t in ipairs(titles or {}) do out[#out + 1] = '"' .. tostring(t) .. '"' end
	return #out > 0 and table.concat(out, ", ") or "nothing"
end

local function checkOffered(ids, titles)
	local G = NQ.Guide
	local s = G and G.steps and G.steps[1]
	if not s or s[1] ~= STEP.ACCEPT then return end
	local id = s[2]
	local q = stillMissing(id)
	if not q then return end
	local npc = UnitName("npc")
	if npc == nil or (issecretvalue and issecretvalue(npc)) then return end
	if npc ~= q[NQ.F.SNAME] then return end                          -- not this quest's giver
	if math.floor(NQ.state.level) < (q[NQ.F.RL] or 1) then return end     -- too low: the level is the reason, it comes later
	for _, v in ipairs(ids or {}) do if v == id then markSeen(id); return end end
	for _, t in ipairs(titles or {}) do if t == q[NQ.F.NAME] then markSeen(id); return end end
	if pending[id] then return end
	pending[id] = true
	local offered = offeredText(ids, titles)
	C_Timer.After(RECHECK_AFTER, function()
		pending[id] = nil
		local q2 = stillMissing(id)
		if not q2 then return end
		NQ.char.skipped[id] = "closed"
		NQ.Print(npc .. " does not offer " .. q2[NQ.F.NAME] .. " to you (a quest you did closed it) - left out, re-planning"
			.. " (expected " .. id .. ", NPC offered " .. offered .. ")")
		G.steps = {}
		if G.mode == "cached" then G.Refresh() else G.Replan(true) end
	end)
end

function handlers.GOSSIP_SHOW()
	if C_GossipInfo and C_GossipInfo.GetAvailableQuests then
		local ids = {}
		for _, info in ipairs(C_GossipInfo.GetAvailableQuests() or {}) do ids[#ids + 1] = info.questID end
		pcall(checkOffered, ids)
	end
	if not on() or not C_GossipInfo then return end
	local active = C_GossipInfo.GetActiveQuests and C_GossipInfo.GetActiveQuests() or {}
	for _, info in ipairs(active) do
		if info.isComplete and A.WantTurnIn(info.questID) then return C_GossipInfo.SelectActiveQuest(info.questID) end
	end
	local avail = C_GossipInfo.GetAvailableQuests and C_GossipInfo.GetAvailableQuests() or {}
	for _, info in ipairs(avail) do
		if A.WantAccept(info.questID) then return C_GossipInfo.SelectAvailableQuest(info.questID) end
	end
end

function handlers.QUEST_GREETING()
	local titles = {}
	for i = 1, (GetNumAvailableQuests() or 0) do titles[#titles + 1] = GetAvailableTitle(i) end
	pcall(checkOffered, nil, titles)
	if not on() then return end
	for i = 1, (GetNumActiveQuests() or 0) do
		local title, isComplete = GetActiveTitle(i)
		local id = byName(title, NQ.state.log)
		if isComplete and A.WantTurnIn(id) then return SelectActiveQuest(i) end
	end
	local wanted = {}
	for _, s in ipairs(NQ.Guide.steps or {}) do if s[1] == STEP.ACCEPT then wanted[s[2]] = true end end
	for i = 1, (GetNumAvailableQuests() or 0) do
		local id = byName(GetAvailableTitle(i), wanted)
		if A.WantAccept(id) then return SelectAvailableQuest(i) end
	end
end

function handlers.QUEST_DETAIL()
	local id = GetQuestID()
	markSeen(id)
	if A.WantAccept(id) then AcceptQuest() end
end

function handlers.QUEST_ACCEPTED(id)
	markSeen(id)
end

-- a party member started an escort / shared a quest: only with autoEscort
function handlers.QUEST_ACCEPT_CONFIRM()
	if on() and NQ.db.autoEscort then ConfirmAcceptQuest() end
end

function handlers.QUEST_PROGRESS()
	local id = GetQuestID()
	if IsQuestCompletable() and A.WantTurnIn(id) then CompleteQuest() end
end

function handlers.QUEST_COMPLETE()
	local id = GetQuestID()
	if not A.WantTurnIn(id) then return end
	if (GetNumQuestChoices() or 0) <= 1 then
		GetQuestReward(1)
	else
		NQ.Print("pick your reward to finish the turn-in")
	end
end

local frame = CreateFrame("Frame")
for ev in pairs(handlers) do pcall(frame.RegisterEvent, frame, ev) end
frame:SetScript("OnEvent", function(_, ev, ...)
	local h = handlers[ev]
	if h then pcall(h, ...) end   -- never let automation break the quest window
end)
