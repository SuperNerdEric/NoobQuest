-- NoobQuest quest automation (like RestedXP's): at a quest NPC, accept the quests the plan picks up and turn in the
-- quests it can. Hold Ctrl to pause. Escort quests are left to the player unless "autoEscort" is on (they start at
-- once: accept when the party is ready). Rewards with a choice are left to the player.
-- Calls used here are the ones RXPGuides' QuestAutomation uses on Forever (GOSSIP_SHOW / QUEST_GREETING /
-- QUEST_DETAIL / QUEST_PROGRESS / QUEST_COMPLETE / QUEST_ACCEPT_CONFIRM).
local EQ = NoobQuest
local A = {}
EQ.Automation = A
local STEP = EQ.STEP

local function on()
	return EQ.db and EQ.db.autoQuests and not IsControlKeyDown()
end

local function isEscort(id)
	local q = EQ.Q and EQ.Q[id]
	return q and EQ.HasBit(q[EQ.F.FLAGS], EQ.FLAG.escort)
end

-- quests the plan picks up: accept steps in the live plan, or the guide route's next stretch
local function planned(id, kind)
	local G = EQ.Guide
	for _, s in ipairs(G.steps or {}) do if s[1] == kind and s[2] == id then return true end end
	if G.mode == "cached" and EQ.Route then
		local i = EQ.char.routeIndex or 1
		for k = i, math.min(#EQ.Route, i + 150) do
			local s = EQ.Route[k]
			if s[1] == kind and s[2] == id then return true end
		end
	end
	return false
end

function A.WantAccept(id)
	if not id or not on() or EQ.char.skipped[id] then return false end
	if isEscort(id) and not EQ.db.autoEscort then return false end
	return planned(id, STEP.ACCEPT)
end

-- turn in what the plan turns in, and any routable quest we finished (it only gives XP); never a skipped one
function A.WantTurnIn(id)
	if not id or not on() or EQ.char.skipped[id] then return false end
	return planned(id, STEP.TURNIN) or (EQ.Q and EQ.Q[id] ~= nil)
end

local function byName(name, set)   -- old-style greeting lists titles: find the quest id
	for id in pairs(set or {}) do
		local q = EQ.Q[id]
		if q and q[EQ.F.NAME] == name then return id end
	end
end

local handlers = {}

-- Safety net: at the giver of the current accept step, the quest is not in the NPC's list although we are high enough
-- (the data missed a rule that closes it). Leave it out from now on and plan again, so the guide never waits on a
-- quest the game will not give. ids: available quest ids (gossip), or nil with titles (old-style greeting).
local function checkOffered(ids, titles)
	local G = EQ.Guide
	local s = G and G.steps and G.steps[1]
	if not s or s[1] ~= STEP.ACCEPT then return end
	local id = s[2]
	local q = EQ.Q and EQ.Q[id]
	if not q or EQ.state.log[id] or EQ.state.completed[id] or EQ.char.skipped[id] then return end
	local npc = UnitName("npc")
	if npc == nil or (issecretvalue and issecretvalue(npc)) then return end
	if npc ~= q[EQ.F.SNAME] then return end                          -- not this quest's giver
	if math.floor(EQ.state.level) < (q[EQ.F.RL] or 1) then return end     -- too low: the level is the reason, it comes later
	for _, v in ipairs(ids or {}) do if v == id then return end end
	for _, t in ipairs(titles or {}) do if t == q[EQ.F.NAME] then return end end
	EQ.char.skipped[id] = true
	EQ.Print(npc .. " does not offer " .. q[EQ.F.NAME] .. " to you (a quest you did closed it) - left out, re-planning")
	G.steps = {}
	if G.mode == "cached" then G.Refresh() else G.Replan() end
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
		local id = byName(title, EQ.state.log)
		if isComplete and A.WantTurnIn(id) then return SelectActiveQuest(i) end
	end
	local wanted = {}
	for _, s in ipairs(EQ.Guide.steps or {}) do if s[1] == STEP.ACCEPT then wanted[s[2]] = true end end
	for i = 1, (GetNumAvailableQuests() or 0) do
		local id = byName(GetAvailableTitle(i), wanted)
		if A.WantAccept(id) then return SelectAvailableQuest(i) end
	end
end

function handlers.QUEST_DETAIL()
	local id = GetQuestID()
	if A.WantAccept(id) then AcceptQuest() end
end

-- a party member started an escort / shared a quest: only with autoEscort
function handlers.QUEST_ACCEPT_CONFIRM()
	if on() and EQ.db.autoEscort then ConfirmAcceptQuest() end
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
		EQ.Print("pick your reward to finish the turn-in")
	end
end

local frame = CreateFrame("Frame")
for ev in pairs(handlers) do pcall(frame.RegisterEvent, frame, ev) end
frame:SetScript("OnEvent", function(_, ev, ...)
	local h = handlers[ev]
	if h then pcall(h, ...) end   -- never let automation break the quest window
end)
