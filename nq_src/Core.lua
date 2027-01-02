-- NoobQuest: settings, saved variables, player state (level, XP, quest log, completed quests, hearthstone,
-- position, known flight paths) and event wiring. Only Forever-verified APIs (see _guide_project/notes/api_audit.md).
local NQ = NoobQuest

NQ.LOG_CAP = 40   -- quest log size on Forever (fixed by the game); the plan never needs more slots
-- the slots the plan may fill: the "Quest log limit" setting (10..LOG_CAP), so a few stay free for your own quests
function NQ.LogCap()
	local v = tonumber(NQ.db and NQ.db.logLimit) or NQ.LOG_CAP
	return math.max(10, math.min(NQ.LOG_CAP, math.floor(v)))
end

NQ.defaults = {
	above = 0,          -- -3..3: monsters we fight may be at most this many levels above us (negative: below us)
	below = 8,          -- ... and at least our level minus this
	guard = 30,         -- hostile monsters within this many yards of an objective count as fights (their levels; elites never make a quest elite)
	preferLo = 2,       -- preferred band: monsters this many levels below us ...
	preferHi = 3,       -- ... to this many
	avoidDanger = 2,    -- 0-3: extra time for quests whose walk is blocked by monsters above our monster levels or near-level elites
	autoQuests = true,  -- accept planned quests and turn in completed ones at the NPC (hold Ctrl to pause)
	autoEscort = false, -- also auto-accept escort quests (off: they start at once - accept when your party is ready)
	includeElite = false, -- route Blizzard's elite quests too (data/elite_quests.json)
	includeDungeons = false, -- route dungeon quests: one run per dungeon does all its quests (run time x1.5, group XP)
	prioritizeSpecific = false,
	dungeonNow = false,         -- ... and the plan is only those dungeons' quests, right now (Router.lua R.PlanNow) -- ... and the dungeons checked in its list (NoobQuestCharDB.mustDungeons) are a must
	chainQuests = false,        -- "Attunement/Chain": the chains checked on its page (NoobQuestCharDB.mustChains) are a must (Router.lua "attunements and chains")
	prioritizeDungeons = false, -- gather each dungeon's quests (and their chains) for one run, before it goes grey (Router.lua "dungeon priority")
	questMode = "best", -- "best": the most XP over the plan (the guide route while it fits); "near": "Shortest near me" (Router.lua R.NearOrder); "specific": "Specific zone", the zone picked (NoobQuestCharDB.zonePick, R.ZonePlan); "zone": "Zone by zone", the race's zone route (R.ZoneSeqPlan)
	nearPct = 50,       -- "near": quests must give at least this % of the grinding XP rate (their travel included)
	logLimit = 40,      -- quest log slots the plan may fill (10-40; the game's log holds 40)
	lookahead = 200,    -- quests planned ahead (follow-ups that open inside the plan count too)
	repMaxMin = 90,     -- plan a reputation objective only if its kills take at most this many minutes (0: none)
	buyAuction = true,  -- quests may need an item bought at the Auction House (off: those quests are skipped unless it's in the bags)
	buyAuctionHardOnly = false, -- ... only items nothing in the world gives (never instead of farming: Router.lua objStops)
	setHearth = true,   -- the plan may add a step to set the hearthstone at an inn it keeps returning to
	useCached = true,   -- follow the precomputed route while it fits; re-route otherwise
	debugRoute = false, -- chat lines when re-routing: the repaired guide route vs a fresh plan, which won and why (/nq debug)
	autoNav = true,     -- point the navigation arrow at the current step
	restBonus = 0,      -- extra XP multiplier from Well-Rested stacks (0.01 per stack)
	maxSteps = 8,       -- steps shown in the window
	itemTooltips = true, -- item tooltips say which upcoming quests (the next `lookahead`) use the item
	bagGlow = true,      -- those items get the quest-item border in the bags (EllesmereUIBags or the client's own bags)
	scale = 1,
}

local frame = CreateFrame("Frame")
NQ.frame = frame
NQ.state = { level = 1, completed = {}, log = {}, logDone = {}, pos = nil, hsReady = true, bind = nil }

local function copyDefaults(dst, src)
	for k, v in pairs(src) do
		if dst[k] == nil then dst[k] = v end
	end
	return dst
end

function NQ.Print(msg)
	print("|cff33ccffNoobQuest|r: " .. tostring(msg))
end

-- ------------------------------------------------------------------ state
local function safe(v) -- refuse secret values (Forever addon disarmament)
	if canaccessvalue and not canaccessvalue(v) then return nil end
	return v
end

function NQ.RefreshCompleted()
	local ids = C_QuestLog.GetAllCompletedQuestIDs and C_QuestLog.GetAllCompletedQuestIDs()
	local c = NQ.state.completed
	if type(ids) == "table" then
		for _, id in ipairs(ids) do c[id] = true end
	end
end

-- quest log: which quests, which are complete, how many slots are used, and each objective's progress
-- (C_QuestLog.GetQuestObjectives: {text = "Mottled Boar slain: 3/10", numFulfilled, numRequired, finished})
-- The listing leaves out quests under a collapsed zone header, so every quest we know of (seen in the log before,
-- just accepted, or in the plan) is also asked about by ID. Without that, a collapsed header made its quests look
-- abandoned: their objective steps counted as done and only the turn-ins were left on screen.
function NQ.RefreshLog(acceptedID)
	local log, done, progress, count = {}, {}, {}, 0
	local seen = NQ.char and NQ.char.logSeen
	local function add(id)
		count = count + 1
		log[id] = true
		if C_QuestLog.IsComplete(id) then done[id] = true end
		if C_QuestLog.GetQuestObjectives then   -- (complete ones too: a shared item may still be short, below)
			local ok, objs = pcall(C_QuestLog.GetQuestObjectives, id)
			if ok and type(objs) == "table" then
				local list = {}
				for _, o in ipairs(objs) do
					local text = safe(o.text)
					if type(text) == "string" then
						list[#list + 1] = { text = text, low = text:lower(), have = safe(o.numFulfilled) or 0,
							need = safe(o.numRequired) or 0, finished = safe(o.finished) and true or false, type = safe(o.type) }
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
		for id in pairs(NQ.state.log or {}) do ask[id] = true end
		if seen then for id in pairs(seen) do ask[id] = true end end
		if type(acceptedID) == "number" then ask[acceptedID] = true end
		local steps = NQ.Guide and NQ.Guide.steps
		if steps then for _, s in ipairs(steps) do if type(s[2]) == "number" and NQ.Q and NQ.Q[s[2]] then ask[s[2]] = true end end end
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
	NQ.state.log, NQ.state.logDone, NQ.state.progress, NQ.state.logCount = log, done, progress, count
	-- complete by the client's count, but an item other quests in the log want too is short of this quest's share
	-- (the client counts the whole stack for each; NQ.Router.ItemNeed): still to collect
	if NQ.Router and NQ.Router.ShortShared then
		for id in pairs(done) do if NQ.Router.ShortShared(id) then done[id] = nil end end
	end
end

-- progress of one objective of a quest in the log, matched by our objective name in the client's line.
-- Returns finished, fraction done (0..1); nil when unknown. Of the lines holding the name, the one with the least
-- else in it (its counts left out): Demon Dogs' "Plaguehound" is in "Plaguehound Runt slain: 14/20" too, and the first
-- such line made the Plaguehound step show and count the runts
function NQ.ObjProgress(id, name)
	local list = NQ.state.progress and NQ.state.progress[id]
	if not list or not name or name == "" then return nil end
	name = name:lower()
	local best, bestExtra
	for _, o in ipairs(list) do
		if o.low:find(name, 1, true) then
			local extra = #(o.low:gsub("[%d%s:/]", "")) - #(name:gsub("[%d%s:/]", ""))
			if not best or extra < bestExtra then best, bestExtra = o, extra end
		end
	end
	if not best then return nil end
	local frac = best.need > 0 and math.min(1, best.have / best.need) or (best.finished and 1 or 0)
	return best.finished or frac >= 1, frac, best
end

-- reputation standing with a faction (C_Reputation.GetFactionDataByID().currentStanding: Neutral 0, Friendly 3000,
-- Honored 9000, Revered 21000, Exalted 42000; Hated below -6000). Cached; cleared on UPDATE_FACTION. Unknown -> the
-- standing everyone starts at: Neutral, but below it for the factions that start lower (a faction not met yet must
-- not pass a quest's "Neutral with Timbermaw Hold").
NQ.REP_START = { [576] = -3500, [87] = -6500, [2747] = -6000 }   -- Timbermaw Hold (Unfriendly), Bloodsail Buccaneers (Hated), Barkskin Burrow (Hostile)
local repCache = {}
function NQ.Rep(faction)
	local v = repCache[faction]
	if v == nil then
		v = NQ.REP_START[faction] or 0
		if C_Reputation and C_Reputation.GetFactionDataByID then
			local ok, d = pcall(C_Reputation.GetFactionDataByID, faction)
			if ok and type(d) == "table" then
				local cur = safe(d.currentStanding)
				-- a faction not met yet may read 0 (Neutral): trust 0 only with a Neutral reaction (4)
				if cur and not (cur == 0 and NQ.REP_START[faction] and safe(d.reaction) ~= 4) then v = cur end
			end
		end
		repCache[faction] = v
	end
	return v
end
function NQ.ResetRep() repCache = {} end

-- is an aura on the player? By spell ID, else by name (a client whose ID differs). Unreadable -> false.
function NQ.HasAura(spell, name)
	if not C_UnitAuras then return false end
	if spell and C_UnitAuras.GetPlayerAuraBySpellID then
		local ok, a = pcall(C_UnitAuras.GetPlayerAuraBySpellID, spell)
		if ok and type(a) == "table" then return true end
	end
	if name and C_UnitAuras.GetAuraDataByIndex then
		for i = 1, 40 do
			local ok, a = pcall(C_UnitAuras.GetAuraDataByIndex, "player", i, "HELPFUL")
			if not ok or type(a) ~= "table" then break end
			local n = safe(a.name)
			if n == name or safe(a.spellId) == spell then return true end
		end
	end
	return false
end

-- this build of the addon: "<Version>+<X-Build>" from the TOC (tools/build_nq.py stamps X-Build with a fingerprint of
-- the code and data), nil when the client cannot say
function NQ.BuildKey()
	local get = (C_AddOns and C_AddOns.GetAddOnMetadata) or rawget(_G, "GetAddOnMetadata")
	if not get then return nil end
	local ok, v = pcall(get, "NoobQuest", "Version")
	if not ok or not v then return nil end
	local okB, b = pcall(get, "NoobQuest", "X-Build")
	return tostring(v) .. "+" .. tostring(okB and b or "")
end

function NQ.RefreshLevel()
	local lv = safe(UnitLevel("player")) or 1
	local xp, max = safe(UnitXP("player")) or 0, safe(UnitXPMax("player")) or 1
	NQ.state.level = lv + (max > 0 and xp / max or 0)
end

-- world position of a map point (x, y in 0..1) from the client, for maps our data has no rectangle for
-- (Shen'dralas). Same call the embedded Nav uses. Returns continent, worldX, worldY or nil.
function NQ.WorldFromMap(map, x, y)
	if not (C_Map.GetWorldPosFromMapPos and CreateVector2D) then return nil end
	local ok, cont, world = pcall(C_Map.GetWorldPosFromMapPos, map, CreateVector2D(x, y))
	if not ok or not cont or not world then return nil end
	local wx, wy = world:GetXY()
	wx, wy = safe(wx), safe(wy)
	if not wx or not wy then return nil end
	return cont, wx, wy
end

-- inns the offline data could not place (continent -1): ask the client once
function NQ.PlaceInns()
	for _, inn in ipairs(NQ.W.inns or {}) do
		if inn[8] == -1 and inn[5] and inn[5] > 0 then
			local cont, wx, wy = NQ.WorldFromMap(inn[5], inn[6] / 100, inn[7] / 100)
			if cont then inn[8], inn[9], inn[10] = cont, wx, wy end
		end
	end
end

-- player world position {continent, worldX, worldY, uiMap, x, y} via our zone bounds (client fallback)
function NQ.RefreshPosition()
	local map = C_Map.GetBestMapForUnit("player")
	if not map then return end
	local pos = C_Map.GetPlayerMapPosition(map, "player")
	if not pos then return end
	local x, y = pos:GetXY()
	x, y = safe(x), safe(y)
	if not x or not y then return end
	local z = NQ.W.zones[map]
	if not z then
		local cont, wx, wy = NQ.WorldFromMap(map, x, y)
		if cont then NQ.state.pos = { cont, wx, wy, map, x * 100, y * 100 }; return end
		local info = C_Map.GetMapInfo(map)
		z = info and NQ.W.zones[info.parentMapID]
		if not z then return end
	end
	local cont, minX, minY, maxX, maxY = z[1], z[2], z[3], z[4], z[5]
	NQ.state.pos = { cont, maxX - y * (maxX - minX), maxY - x * (maxY - minY), map, x * 100, y * 100 }
end

-- hearthstone: cooldown and current bind (GetBindLocation gives the town name; matched to our inn table)
local HEARTHSTONE = 6948
function NQ.RefreshHearth()
	local st = NQ.state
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
		for _, row in ipairs(NQ.W.inns or {}) do
			if row[1] == char.bindAlias[name] then inn = row; break end
		end
		if not inn then
			for _, row in ipairs(NQ.W.inns or {}) do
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
function NQ.LearnBind()
	NQ.RefreshPosition()
	local p, name = NQ.state.pos, GetBindLocation and safe(GetBindLocation())
	if p and name and name ~= "" and NQ.Travel then
		local inn = NQ.Travel.NearestInn(p, 80)
		if inn then
			NoobQuestCharDB.bindAlias = NoobQuestCharDB.bindAlias or {}
			NoobQuestCharDB.bindAlias[name] = inn[1]
			NoobQuestCharDB.bindInn = inn[1]
		end
	end
	NQ.RefreshHearth()
end

function NQ.RefreshAll()
	NQ.RefreshLevel(); NQ.RefreshLog(); NQ.RefreshPosition(); NQ.RefreshHearth()
end

-- flight paths. Our own scan used the zone map, which lists no flight master's nodes on this client, so it never
-- learned any. Our embedded navigation scans flight masters slot by slot and saves the known nodes per character in
-- NoobQuestNavCharDB.taxi: merge it into ours. (Never another addon's save: NoobQuest works as if no other existed.)
local TAXI_DBS = { "NoobQuestNavCharDB" }   -- read only
function NQ.SyncTaxi()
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
	if changed and NQ.Travel then NQ.Travel.Dirty() end
	return changed
end

-- the navigation addon scans the flight master when the map opens; read its result a moment later
function NQ.LearnTaxi()
	C_Timer.After(1, function() if NQ.SyncTaxi() and NQ.Guide then NQ.Guide.OnQuest("fp") end end)
end

-- ------------------------------------------------------------------ state dump
-- A snapshot of everything the planner sees, written to NoobQuestCharDB.dump (SavedVariables: saved on /reload or
-- logout). Taken automatically after every plan and at logout; /nq dump takes one now.
local function plainText(t) return (tostring(t or ""):gsub("|H[^|]*|h%[(.-)%]|h", "%1"):gsub("|c%x%x%x%x%x%x%x%x", ""):gsub("|r", "")) end
function NQ.Dump(reason)
	local st, G, R = NQ.state, NQ.Guide, NQ.Router
	local d = { reason = reason, when = date and date("%Y-%m-%d %H:%M:%S") or "", level = st.level, faction = NQ.faction,
		race = NQ.race, class = NQ.class, bind = st.bindName, bindInn = NQ.char.bindInn, hearthReady = st.hsReady,
		mode = G and G.mode, rung = G and G.rung, stage = R and R.stage, logCount = st.logCount }
	local p = st.pos
	if p then d.pos = { continent = p[1], worldX = p[2], worldY = p[3], uiMap = p[4], x = p[5], y = p[6] } end
	d.log = {}
	for id in pairs(st.log or {}) do
		local q = NQ.Q[id]
		local objs = {}
		for _, o in ipairs((st.progress or {})[id] or {}) do objs[#objs + 1] = o.text end
		d.log[id] = { name = q and q[NQ.F.NAME] or "(not routable: dungeon/class/profession/event...)", done = st.logDone[id] and true or nil,
			objectives = objs, dungeonChain = NQ.DungeonChain and NQ.DungeonChain[id] or nil }
	end
	local done = {}
	for id in pairs(st.completed or {}) do done[#done + 1] = id end
	table.sort(done)
	d.completed = done
	local taxi = {}
	for id in pairs(NQ.char.knownTaxi or {}) do taxi[#taxi + 1] = id end
	table.sort(taxi)
	d.knownTaxi = taxi
	d.steps = {}
	for i, s in ipairs(G and G.steps or {}) do
		if i > 60 then break end
		d.steps[i] = string.format("%s @ %s %.1f,%.1f (lvl %.2f)", plainText(G.Describe(s)), tostring(s[3]), s[4] or 0, s[5] or 0, s[6] or 0)
	end
	d.dropped = {}
	for _, x in ipairs(R and R.dropped or {}) do
		local q = NQ.Q[x[1]]
		d.dropped[#d.dropped + 1] = x[1] .. " " .. (q and q[NQ.F.NAME] or "?") .. " (" .. tostring(x[2]) .. ")"
	end
	NQ.char.dump = d
	return d
end

-- ------------------------------------------------------------------ events
local handlers = {}

-- the per-character progress tables, filled in where missing
local function initChar(c)
	c.skipped = c.skipped or {}
	c.keepInLog = c.keepInLog or {}       -- quests the player chose to keep when NoobQuest suggested abandoning them
	c.mustDungeons = c.mustDungeons or {}   -- "Prioritize specific dungeons": {[dungeonID] = true}
	c.mustChains = c.mustChains or {}       -- "Attunement/Chain": {[the chain's last quest] = true}
	-- c.zonePick: questing mode "Specific zone", the zone picked (uiMap) or nil; c.zoneSeqIdx: "Zone by zone", the
	-- zone route's visit we are on (R.ZoneSeqPlan)
	c.logSeen = c.logSeen or {}       -- quests seen in the log or accepted (found again under a collapsed header)
	c.noteDone = c.noteDone or {}     -- quest sub-steps already done ("questID:step"), e.g. the mouthpiece was found
	c.knownTaxi = c.knownTaxi or {}
	c.routeIndex = c.routeIndex or 1
end

-- The per-character save is keyed by name and realm, so a character deleted and made again with the same name got
-- the old one's progress: a fresh level 1 started its guide route at a turn-in the old character had worked toward.
-- The save remembers the character's GUID; a different one wipes the progress (settings and the dungeon picks stay).
-- (UnitGUID may not be known at ADDON_LOADED: checked at PLAYER_ENTERING_WORLD, before the guide starts.)
local KEEP = { settings = true, mustDungeons = true, mustChains = true, bindAlias = true, zonePick = true }
local function checkRecreated()
	local c, guid = NoobQuestCharDB, UnitGUID and UnitGUID("player")
	if type(c) ~= "table" or type(guid) ~= "string" then return end
	if c.guid and c.guid ~= guid then
		for k in pairs(c) do if not KEEP[k] then c[k] = nil end end
		initChar(c)
		local nav = type(NoobQuestNavCharDB) == "table" and NoobQuestNavCharDB.taxi   -- (cleared in place: the
		if type(nav) == "table" then for k in pairs(nav) do nav[k] = nil end end    -- navigation holds this table)
		NQ.Print("New character with this name: the old one's route progress was reset")
	end
	c.guid = guid
end
NQ.CheckRecreated = checkRecreated   -- (tests)

function handlers.ADDON_LOADED(name)
	if name ~= "NoobQuest" then return end
	-- Settings are per character (NoobQuestCharDB.settings). They used to be shared by the whole account
	-- (NoobQuestDB): a character that already played NoobQuest takes one copy of those shared settings, so nothing
	-- changes for it; a new character starts on the defaults.
	local played = NoobQuestCharDB ~= nil
	NoobQuestCharDB = NoobQuestCharDB or {}
	local c = NoobQuestCharDB
	if type(c.settings) ~= "table" then
		c.settings = {}
		if played and type(NoobQuestDB) == "table" then
			for k, v in pairs(NoobQuestDB) do
				if type(v) == "table" then   -- framePos, hidden: a copy, not the shared table
					local t = {}
					for k2, v2 in pairs(v) do
						if type(v2) == "table" then local t2 = {}; for i, x in pairs(v2) do t2[i] = x end; v2 = t2 end
						t[k2] = v2
					end
					v = t
				end
				c.settings[k] = v
			end
		end
	end
	local db = copyDefaults(c.settings, NQ.defaults)
	if (db.version or 1) < 2 then db.version = 2 end
	db.horizon = nil   -- the plan's time cap is gone: it plans lookahead quests, or until none is left
	if db.version < 3 then db.version = 3 end
	db.logcap = nil    -- an old setting (now logLimit, which starts fresh at 40)
	if db.version < 4 then db.version = 4 end
	-- old settings: the weak-quest bar against grinding and loosening the rules are gone (every quest within the
	-- player's rules may be planned; the guard distance and top monster level are never loosened)
	db.minVsGrind, db.loosen = nil, nil
	-- v5: the objective radius default went from 15 to 30 yd (elite camps 11-15 yd from an objective slipped through):
	-- a saved value still at the old default moves with it; one the player chose stays
	if db.version < 5 then
		if db.guard == 15 then db.guard = NQ.defaults.guard end
		db.version = 5
	end
	-- v6: the route debug lines went from on to off by default (a wall of chat at every login): a saved value
	-- still on moves with it; /nq debug turns them back on
	if db.version < 6 then
		db.debugRoute = false
		db.version = 6
	end
	if db.version < 7 then   -- "Shortest near me" threshold: the first default (100%) is now 50%
		if db.nearPct == 100 then db.nearPct = 50 end
		db.version = 7
	end
	if db.version < 8 then   -- "Zone by zone" (one picked zone) is now "Specific zone"; "zone" is the zone route
		if db.questMode == "zone" then db.questMode = "specific" end
		db.version = 8
	end
	if type(db.avoidDanger) ~= "number" then db.avoidDanger = NQ.defaults.avoidDanger end   -- was a checkbox briefly
	-- the level ranges were two separate sliders each and could cross (an empty range): put them back in order
	if db.preferLo > db.preferHi then db.preferLo, db.preferHi = db.preferHi, db.preferLo end
	if -db.below > db.above then db.below = -db.above end
	if db.questMode ~= "best" and db.questMode ~= "near" and db.questMode ~= "zone" and db.questMode ~= "specific" then db.questMode = NQ.defaults.questMode end
	initChar(c)
	NQ.db, NQ.char = db, NoobQuestCharDB
	NQ.faction = UnitFactionGroup("player")
	-- the client's race token -> our data key: Undead report "Scourge"; Skyborne get the faction suffix (SkyborneH/A)
	local _, race = UnitRace("player")
	race = race == "Scourge" and "Undead" or race
	if race and race:find("^Skyborne") and not race:find("[HA]$") then race = "Skyborne" .. (NQ.faction == "Horde" and "H" or "A") end
	NQ.race = race
	NQ.LoadData(NQ.faction, race)
	NQ.PlaceInns()
	local _, class = UnitClass("player")
	NQ.class = class
end

function handlers.PLAYER_ENTERING_WORLD()
	checkRecreated()
	NQ.SyncTaxi()
	NQ.RefreshCompleted(); NQ.RefreshAll()
	if NQ.Guide then NQ.Guide.Start() end
end

function handlers.QUEST_ACCEPTED(id)
	NQ.RefreshLog(id); if NQ.Guide then NQ.Guide.OnQuest("accept", id) end
	local lim = id and NQ.Router and NQ.Router.TimeLimit(id)
	if lim then   -- a timed quest: the player may not see the timer start
		local q = NQ.Q[id]
		local msg = tostring(q and q[NQ.F.NAME] or "This quest") .. " is timed"
			.. (lim > 0 and (" (" .. math.floor(lim / 60) .. " min)") or "") .. " - go straight to the turn-in!"
		NQ.Print("|cffff4444" .. msg .. "|r")
		if RaidNotice_AddMessage and RaidWarningFrame then RaidNotice_AddMessage(RaidWarningFrame, msg, ChatTypeInfo["RAID_WARNING"]) end
	end
end

function handlers.QUEST_TURNED_IN(id)
	if id then NQ.state.completed[id] = true end
	NQ.RefreshLog(); if NQ.Guide then NQ.Guide.OnQuest("turnin", id) end
end

function handlers.QUEST_REMOVED(id)
	NQ.RefreshLog(); if NQ.Guide then NQ.Guide.OnQuest("removed", id) end
end

function handlers.QUEST_LOG_UPDATE()
	NQ.RefreshLog(); if NQ.Guide then NQ.Guide.OnQuest("update") end
end

function handlers.PLAYER_LEVEL_UP() NQ.RefreshLevel(); if NQ.Guide then NQ.Guide.OnLevel() end end
function handlers.PLAYER_XP_UPDATE() NQ.RefreshLevel(); if NQ.Guide then NQ.Guide.OnLevel() end end
function handlers.BAG_UPDATE_DELAYED()   -- buy steps tick off; a looted quest-starting item re-plans
	NQ.RefreshHearth()
	if NQ.Guide then NQ.Guide.Refresh(); NQ.Guide.CheckStartItems() end
end
function handlers.ZONE_CHANGED_NEW_AREA() NQ.RefreshPosition(); NQ.RefreshHearth(); if NQ.Guide then NQ.Guide.OnMove() end end
function handlers.TAXIMAP_OPENED() NQ.LearnTaxi(); if NQ.Guide then NQ.Guide.OnQuest("fp") end end
-- quests in the log with a sub-step done only while an aura is on (note 'buff'): gaining it ticks the step off,
-- losing it (Scarlet Illusion drops when gathering) re-plans so the step comes back
local auraOn = {}
function handlers.UNIT_AURA(unit)
	if unit ~= "player" or not NQ.Notes or not NQ.state or not NQ.state.log then return end
	local changed, lost = false, false
	for id in pairs(NQ.state.log) do
		local n = NQ.Notes[id]
		if n and n.buff then
			for k, b in pairs(n.buff) do
				local key, on = id .. ":" .. k, NQ.HasAura(b[1], b[2])
				if (auraOn[key] or false) ~= on then changed = true; lost = lost or not on; auraOn[key] = on end
			end
		end
	end
	if changed and NQ.Guide then
		if lost then NQ.Guide.replanWhy = "your disguise wore off"; NQ.Guide.Replan() else NQ.Guide.Refresh() end
	end
end
function handlers.UPDATE_FACTION() NQ.ResetRep(); if NQ.Guide then NQ.Guide.Refresh() end end   -- reputation steps tick off
function handlers.HEARTHSTONE_BOUND() NQ.LearnBind(); if NQ.Guide then NQ.Guide.OnQuest("bind") end end
function handlers.TAXIMAP_CLOSED() if NQ.SyncTaxi() and NQ.Guide then NQ.Guide.OnQuest("fp") end end
function handlers.PLAYER_LOGOUT()   -- (also fires on /reload, before SavedVariables are written)
	if NQ.db then pcall(NQ.Dump, "logout") end
	if NQ.Guide and NQ.char then pcall(NQ.Guide.SaveLive) end
end

for ev in pairs(handlers) do pcall(frame.RegisterEvent, frame, ev) end -- tolerate events this client lacks
frame:SetScript("OnEvent", function(_, ev, ...)
	local h = handlers[ev]
	if h then h(...) end
end)

-- position / hearth refresh every 2 s (cheap) so steps advance on arrival
C_Timer.NewTicker(2, function()
	if not NQ.W then return end
	NQ.RefreshPosition(); NQ.RefreshHearth()
	if NQ.Guide then NQ.Guide.OnMove() end
end)
