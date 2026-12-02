-- NoobQuest: settings, saved variables, player state (level, XP, quest log, completed quests, hearthstone,
-- position, known flight paths) and event wiring. Only Forever-verified APIs (see _guide_project/notes/api_audit.md).
local EQ = NoobQuest

EQ.defaults = {
	above = 0,          -- monsters we fight may be at most this many levels above us
	below = 8,          -- ... and at least our level minus this
	guard = 15,         -- hostile monsters within this many yards of an objective count as fights
	preferLo = 2,       -- preferred band: monsters this many levels below us ...
	preferHi = 3,       -- ... to this many
	loosen = true,      -- before grinding, loosen guard distance / low limit / allow +1
	avoidDanger = 2,    -- 0-3: extra time for quests whose surroundings hold monsters 3+ above us or near-level elites
	autoQuests = true,  -- accept planned quests and turn in completed ones at the NPC (hold Ctrl to pause)
	autoEscort = false, -- also auto-accept escort quests (off: they start at once - accept when your party is ready)
	includeElite = false, -- route elite/group quests too (elite targets, elite packs or bosses at objectives)
	includeDungeons = false, -- route dungeon quests: one run per dungeon does all its quests (run time x1.5, group XP)
	horizon = 720,      -- the plan stops at this many minutes even if it has fewer quests than lookahead
	homeUntil = 10,     -- below this level: quests in the safe region first (no zeppelins, no walking through high zones)
	safeMargin = 3,     -- safe region: zones whose minimum level is at most ours + this (cities always)
	lookahead = 200,    -- quests planned ahead (follow-ups that open inside the plan count too)
	minVsGrind = 35,    -- plan a quest only if its XP per minute (travel included) beats this % of grinding's
	replanEvery = 5,    -- re-plan in the background after this many turn-ins (the plan drifts as you level)
	logcap = 40,        -- quest log size (Forever: 40); the plan never needs more slots than this
	useCached = true,   -- follow the precomputed route while it fits; re-route otherwise
	debugRoute = true,  -- chat lines when re-routing: the repaired guide route vs a fresh plan, which won and why (/nq debug)
	autoNav = true,     -- point the navigation arrow at the current step
	restBonus = 0,      -- extra XP multiplier from Well-Rested stacks (0.01 per stack)
	maxSteps = 8,       -- steps shown in the window
	itemTooltips = true, -- item tooltips say which upcoming quests (the next `lookahead`) use the item
	scale = 1,
}

local frame = CreateFrame("Frame")
EQ.frame = frame
EQ.state = { level = 1, completed = {}, log = {}, logDone = {}, pos = nil, hsReady = true, bind = nil }

local function copyDefaults(dst, src)
	for k, v in pairs(src) do
		if dst[k] == nil then dst[k] = v end
	end
	return dst
end

function EQ.Print(msg)
	print("|cff33ccffNoobQuest|r: " .. tostring(msg))
end

-- ------------------------------------------------------------------ state
local function safe(v) -- refuse secret values (Forever addon disarmament)
	if canaccessvalue and not canaccessvalue(v) then return nil end
	return v
end

function EQ.RefreshCompleted()
	local ids = C_QuestLog.GetAllCompletedQuestIDs and C_QuestLog.GetAllCompletedQuestIDs()
	local c = EQ.state.completed
	if type(ids) == "table" then
		for _, id in ipairs(ids) do c[id] = true end
	end
end

-- quest log: which quests, which are complete, how many slots are used, and each objective's progress
-- (C_QuestLog.GetQuestObjectives: {text = "Mottled Boar slain: 3/10", numFulfilled, numRequired, finished})
-- The listing leaves out quests under a collapsed zone header, so every quest we know of (seen in the log before,
-- just accepted, or in the plan) is also asked about by ID. Without that, a collapsed header made its quests look
-- abandoned: their objective steps counted as done and only the turn-ins were left on screen.
function EQ.RefreshLog(acceptedID)
	local log, done, progress, count = {}, {}, {}, 0
	local seen = EQ.char and EQ.char.logSeen
	local function add(id)
		count = count + 1
		log[id] = true
		if C_QuestLog.IsComplete(id) then
			done[id] = true
		elseif C_QuestLog.GetQuestObjectives then
			local ok, objs = pcall(C_QuestLog.GetQuestObjectives, id)
			if ok and type(objs) == "table" then
				local list = {}
				for _, o in ipairs(objs) do
					local text = safe(o.text)
					if type(text) == "string" then
						list[#list + 1] = { text = text, low = text:lower(), have = safe(o.numFulfilled) or 0,
							need = safe(o.numRequired) or 0, finished = safe(o.finished) and true or false }
					end
				end
				progress[id] = list
			end
		end
	end
	local n = C_QuestLog.GetNumQuestLogEntries and select(1, C_QuestLog.GetNumQuestLogEntries()) or 0
	for i = 1, (safe(n) or 0) do
		local info = C_QuestLog.GetInfo(i)
		if info and not info.isHeader and info.questID then
			local id = safe(info.questID)
			if id and not log[id] then add(id) end
		end
	end
	if C_QuestLog.IsOnQuest then
		local ask = {}
		for id in pairs(EQ.state.log or {}) do ask[id] = true end
		if seen then for id in pairs(seen) do ask[id] = true end end
		if type(acceptedID) == "number" then ask[acceptedID] = true end
		local steps = EQ.Guide and EQ.Guide.steps
		if steps then for _, s in ipairs(steps) do if type(s[2]) == "number" and EQ.Q and EQ.Q[s[2]] then ask[s[2]] = true end end end
		for id in pairs(ask) do
			if not log[id] then
				local ok, on = pcall(C_QuestLog.IsOnQuest, id)
				if ok and safe(on) then add(id) end
			end
		end
	end
	if seen then   -- remember what is in the log now; forget what left it
		for id in pairs(seen) do if not log[id] then seen[id] = nil end end
		for id in pairs(log) do seen[id] = true end
	end
	EQ.state.log, EQ.state.logDone, EQ.state.progress, EQ.state.logCount = log, done, progress, count
end

-- progress of one objective of a quest in the log, matched by our objective name in the client's line.
-- Returns finished, fraction done (0..1); nil when unknown.
function EQ.ObjProgress(id, name)
	local list = EQ.state.progress and EQ.state.progress[id]
	if not list or not name or name == "" then return nil end
	name = name:lower()
	for _, o in ipairs(list) do
		if o.low:find(name, 1, true) then
			local frac = o.need > 0 and math.min(1, o.have / o.need) or (o.finished and 1 or 0)
			return o.finished or frac >= 1, frac, o
		end
	end
	return nil
end

-- reputation standing with a faction (C_Reputation.GetFactionDataByID().currentStanding: Neutral 0, Friendly 3000,
-- Honored 9000, Revered 21000, Exalted 42000; Hated below -6000). Cached; cleared on UPDATE_FACTION. Unknown -> 0.
local repCache = {}
function EQ.Rep(faction)
	local v = repCache[faction]
	if v == nil then
		v = 0
		if C_Reputation and C_Reputation.GetFactionDataByID then
			local ok, d = pcall(C_Reputation.GetFactionDataByID, faction)
			if ok and type(d) == "table" then v = safe(d.currentStanding) or 0 end
		end
		repCache[faction] = v
	end
	return v
end
function EQ.ResetRep() repCache = {} end

function EQ.RefreshLevel()
	local lv = safe(UnitLevel("player")) or 1
	local xp, max = safe(UnitXP("player")) or 0, safe(UnitXPMax("player")) or 1
	EQ.state.level = lv + (max > 0 and xp / max or 0)
end

-- world position of a map point (x, y in 0..1) from the client, for maps our data has no rectangle for
-- (Shen'dralas). Same call the embedded Nav uses. Returns continent, worldX, worldY or nil.
function EQ.WorldFromMap(map, x, y)
	if not (C_Map.GetWorldPosFromMapPos and CreateVector2D) then return nil end
	local ok, cont, world = pcall(C_Map.GetWorldPosFromMapPos, map, CreateVector2D(x, y))
	if not ok or not cont or not world then return nil end
	local wx, wy = world:GetXY()
	wx, wy = safe(wx), safe(wy)
	if not wx or not wy then return nil end
	return cont, wx, wy
end

-- inns the offline data could not place (continent -1): ask the client once
function EQ.PlaceInns()
	for _, inn in ipairs(EQ.W.inns or {}) do
		if inn[8] == -1 and inn[5] and inn[5] > 0 then
			local cont, wx, wy = EQ.WorldFromMap(inn[5], inn[6] / 100, inn[7] / 100)
			if cont then inn[8], inn[9], inn[10] = cont, wx, wy end
		end
	end
end

-- player world position {continent, worldX, worldY, uiMap, x, y} via our zone bounds (client fallback)
function EQ.RefreshPosition()
	local map = C_Map.GetBestMapForUnit("player")
	if not map then return end
	local pos = C_Map.GetPlayerMapPosition(map, "player")
	if not pos then return end
	local x, y = pos:GetXY()
	x, y = safe(x), safe(y)
	if not x or not y then return end
	local z = EQ.W.zones[map]
	if not z then
		local cont, wx, wy = EQ.WorldFromMap(map, x, y)
		if cont then EQ.state.pos = { cont, wx, wy, map, x * 100, y * 100 }; return end
		local info = C_Map.GetMapInfo(map)
		z = info and EQ.W.zones[info.parentMapID]
		if not z then return end
	end
	local cont, minX, minY, maxX, maxY = z[1], z[2], z[3], z[4], z[5]
	EQ.state.pos = { cont, maxX - y * (maxX - minX), maxY - x * (maxY - minY), map, x * 100, y * 100 }
end

-- hearthstone: cooldown and current bind (GetBindLocation gives the town name; matched to our inn table)
local HEARTHSTONE = 6948
function EQ.RefreshHearth()
	local st = EQ.state
	local start, duration = C_Container.GetItemCooldown(HEARTHSTONE)
	start, duration = safe(start) or 0, safe(duration) or 0
	st.hsReadyAt = (start > 0 and duration > 1.5) and (start + duration) or 0
	st.hsReady = st.hsReadyAt <= GetTime()
	local name = GetBindLocation and safe(GetBindLocation())
	if name and name ~= "" then
		st.bindName = name
		local char = NoobQuestCharDB
		char.bindAlias = char.bindAlias or {}
		-- which inn: one we learned for this name (by standing at it when binding), the last known bind if its town
		-- still matches, else the first inn whose town is this name
		local inn
		for _, row in ipairs(EQ.W.inns or {}) do
			if row[1] == char.bindAlias[name] then inn = row; break end
		end
		if not inn then
			for _, row in ipairs(EQ.W.inns or {}) do
				if row[3] == name and (not inn or row[1] == char.bindInn) then inn = row end
			end
		end
		if inn then
			st.bind = { inn[8], inn[9], inn[10], inn[5], inn[6], inn[7] }
			char.bindInn = inn[1]
		end
	end
end

-- the hearthstone was just bound: we are standing at that innkeeper, so the nearest inn of ours is the bind.
-- Remember the client's name for it, so inns whose town name differs from GetBindLocation still track.
function EQ.LearnBind()
	EQ.RefreshPosition()
	local p, name = EQ.state.pos, GetBindLocation and safe(GetBindLocation())
	if p and name and name ~= "" and EQ.Travel then
		local inn = EQ.Travel.NearestInn(p, 80)
		if inn then
			NoobQuestCharDB.bindAlias = NoobQuestCharDB.bindAlias or {}
			NoobQuestCharDB.bindAlias[name] = inn[1]
			NoobQuestCharDB.bindInn = inn[1]
		end
	end
	EQ.RefreshHearth()
end

function EQ.RefreshAll()
	EQ.RefreshLevel(); EQ.RefreshLog(); EQ.RefreshPosition(); EQ.RefreshHearth()
end

-- flight paths. Our own scan used the zone map, which lists no flight master's nodes on this client, so it never
-- learned any. Our embedded navigation (and the standalone ShortestPathForever, if installed) scans flight masters
-- slot by slot and saves the known nodes per character in <DB>.taxi: merge every such table into ours.
local TAXI_DBS = { "NoobQuestNavCharDB", "ShortestPathForeverCharDB" }   -- read only
function EQ.SyncTaxi()
	local known, changed = NoobQuestCharDB.knownTaxi, false
	for _, name in ipairs(TAXI_DBS) do
		local db = _G[name]
		local t = type(db) == "table" and db.taxi
		if type(t) == "table" then
			for nodeID, v in pairs(t) do
				if v and type(nodeID) == "number" and not known[nodeID] then known[nodeID] = true; changed = true end
			end
		end
	end
	if changed and EQ.Travel then EQ.Travel.Dirty() end
	return changed
end

-- the navigation addon scans the flight master when the map opens; read its result a moment later
function EQ.LearnTaxi()
	C_Timer.After(1, function() if EQ.SyncTaxi() and EQ.Guide then EQ.Guide.OnQuest("fp") end end)
end

-- ------------------------------------------------------------------ state dump
-- A snapshot of everything the planner sees, written to NoobQuestCharDB.dump (SavedVariables: saved on /reload or
-- logout). Taken automatically after every plan and at logout; /nq dump takes one now.
local function plainText(t) return (tostring(t or ""):gsub("|H[^|]*|h%[(.-)%]|h", "%1"):gsub("|c%x%x%x%x%x%x%x%x", ""):gsub("|r", "")) end
function EQ.Dump(reason)
	local st, G, R = EQ.state, EQ.Guide, EQ.Router
	local d = { reason = reason, when = date and date("%Y-%m-%d %H:%M:%S") or "", level = st.level, faction = EQ.faction,
		race = EQ.race, class = EQ.class, bind = st.bindName, bindInn = EQ.char.bindInn, hearthReady = st.hsReady,
		mode = G and G.mode, rung = G and G.rung, stage = R and R.stage, logCount = st.logCount }
	local p = st.pos
	if p then d.pos = { continent = p[1], worldX = p[2], worldY = p[3], uiMap = p[4], x = p[5], y = p[6] } end
	d.log = {}
	for id in pairs(st.log or {}) do
		local q = EQ.Q[id]
		local objs = {}
		for _, o in ipairs((st.progress or {})[id] or {}) do objs[#objs + 1] = o.text end
		d.log[id] = { name = q and q[EQ.F.NAME] or "(not routable: dungeon/class/profession/event...)", done = st.logDone[id] and true or nil,
			objectives = objs, dungeonChain = EQ.DungeonChain and EQ.DungeonChain[id] or nil }
	end
	local done = {}
	for id in pairs(st.completed or {}) do done[#done + 1] = id end
	table.sort(done)
	d.completed = done
	local taxi = {}
	for id in pairs(EQ.char.knownTaxi or {}) do taxi[#taxi + 1] = id end
	table.sort(taxi)
	d.knownTaxi = taxi
	d.steps = {}
	for i, s in ipairs(G and G.steps or {}) do
		if i > 60 then break end
		d.steps[i] = string.format("%s @ %s %.1f,%.1f (lvl %.2f)", plainText(G.Describe(s)), tostring(s[3]), s[4] or 0, s[5] or 0, s[6] or 0)
	end
	d.dropped = {}
	for _, x in ipairs(R and R.dropped or {}) do
		local q = EQ.Q[x[1]]
		d.dropped[#d.dropped + 1] = x[1] .. " " .. (q and q[EQ.F.NAME] or "?") .. " (" .. tostring(x[2]) .. ")"
	end
	EQ.char.dump = d
	return d
end

-- ------------------------------------------------------------------ events
local handlers = {}

function handlers.ADDON_LOADED(name)
	if name ~= "NoobQuest" then return end
	NoobQuestDB = copyDefaults(NoobQuestDB or {}, EQ.defaults)
	if (NoobQuestDB.version or 1) < 2 then   -- v2: horizon is now a cap behind the 200-quest lookahead
		NoobQuestDB.horizon = EQ.defaults.horizon; NoobQuestDB.version = 2
	end
	if NoobQuestDB.version < 3 then           -- v3: the quest log holds 40 on Forever
		if (NoobQuestDB.logcap or 20) == 20 then NoobQuestDB.logcap = 40 end
		NoobQuestDB.version = 3
	end
	if type(NoobQuestDB.avoidDanger) ~= "number" then NoobQuestDB.avoidDanger = EQ.defaults.avoidDanger end   -- was a checkbox briefly
	NoobQuestCharDB = NoobQuestCharDB or {}
	local c = NoobQuestCharDB
	c.skipped = c.skipped or {}
	c.keepInLog = c.keepInLog or {}
	c.logSeen = c.logSeen or {}       -- quests seen in the log or accepted (found again under a collapsed header)
	c.noteDone = c.noteDone or {}     -- quest sub-steps already done ("questID:step"), e.g. the mouthpiece was found   -- quests the player chose to keep when NoobQuest suggested abandoning them
	c.knownTaxi = c.knownTaxi or {}
	c.routeIndex = c.routeIndex or 1
	EQ.db, EQ.char = NoobQuestDB, NoobQuestCharDB
	EQ.faction = UnitFactionGroup("player")
	-- the client's race token -> our data key: Undead report "Scourge"; Skyborne get the faction suffix (SkyborneH/A)
	local _, race = UnitRace("player")
	race = race == "Scourge" and "Undead" or race
	if race and race:find("^Skyborne") and not race:find("[HA]$") then race = "Skyborne" .. (EQ.faction == "Horde" and "H" or "A") end
	EQ.race = race
	EQ.LoadData(EQ.faction, race)
	EQ.PlaceInns()
	local _, class = UnitClass("player")
	EQ.class = class
end

function handlers.PLAYER_ENTERING_WORLD()
	EQ.SyncTaxi()
	EQ.RefreshCompleted(); EQ.RefreshAll()
	if EQ.Guide then EQ.Guide.Start() end
end

function handlers.QUEST_ACCEPTED(id)
	EQ.RefreshLog(id); if EQ.Guide then EQ.Guide.OnQuest("accept", id) end
end

function handlers.QUEST_TURNED_IN(id)
	if id then EQ.state.completed[id] = true end
	EQ.RefreshLog(); if EQ.Guide then EQ.Guide.OnQuest("turnin", id) end
end

function handlers.QUEST_REMOVED(id)
	EQ.RefreshLog(); if EQ.Guide then EQ.Guide.OnQuest("removed", id) end
end

function handlers.QUEST_LOG_UPDATE()
	EQ.RefreshLog(); if EQ.Guide then EQ.Guide.OnQuest("update") end
end

function handlers.PLAYER_LEVEL_UP() EQ.RefreshLevel(); if EQ.Guide then EQ.Guide.OnLevel() end end
function handlers.PLAYER_XP_UPDATE() EQ.RefreshLevel(); if EQ.Guide then EQ.Guide.OnLevel() end end
function handlers.BAG_UPDATE_DELAYED()   -- buy steps tick off; a looted quest-starting item re-plans
	EQ.RefreshHearth()
	if EQ.Guide then EQ.Guide.Refresh(); EQ.Guide.CheckStartItems() end
end
function handlers.ZONE_CHANGED_NEW_AREA() EQ.RefreshPosition(); EQ.RefreshHearth(); if EQ.Guide then EQ.Guide.OnMove() end end
function handlers.TAXIMAP_OPENED() EQ.LearnTaxi(); if EQ.Guide then EQ.Guide.OnQuest("fp") end end
function handlers.UPDATE_FACTION() EQ.ResetRep(); if EQ.Guide then EQ.Guide.Refresh() end end   -- reputation steps tick off
function handlers.HEARTHSTONE_BOUND() EQ.LearnBind(); if EQ.Guide then EQ.Guide.OnQuest("bind") end end
function handlers.TAXIMAP_CLOSED() if EQ.SyncTaxi() and EQ.Guide then EQ.Guide.OnQuest("fp") end end
function handlers.PLAYER_LOGOUT() if EQ.db then pcall(EQ.Dump, "logout") end end

for ev in pairs(handlers) do pcall(frame.RegisterEvent, frame, ev) end -- tolerate events this client lacks
frame:SetScript("OnEvent", function(_, ev, ...)
	local h = handlers[ev]
	if h then h(...) end
end)

-- position / hearth refresh every 2 s (cheap) so steps advance on arrival
C_Timer.NewTicker(2, function()
	if not EQ.W then return end
	EQ.RefreshPosition(); EQ.RefreshHearth()
	if EQ.Guide then EQ.Guide.OnMove() end
end)
