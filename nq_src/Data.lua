-- NoobQuest: data access, field layout and XP math (Forever rules).
-- Quest row layout (built by _guide_project/tools/build_nq.py):
--  1 name, 2 questLevel, 3 requiredLevel, 4 requiredMaxLevel, 5 base XP, 6 fightLo (-1 none), 7 fightHi,
--  8 flags, 9 race mask, 10 class mask, 11 prereq all {}, 12 prereq any {}, 13 exclusive {},
--  14 start point, 15 objective points {}, 16 end point, 17 work seconds, 18 kills {{count, mobLevel}},
--  19 nearby hostiles {{maxL, minL, yards, rank}}, 20 buy {{item, uiMap, x, y}}, 21 patrolling giver, 22 objective text
-- Point: {uiMap, x (0-100), y (0-100), continent, worldX, worldY}
-- Route row: {stepType, id, uiMap, x, y, level, continent, worldX, worldY, label, minutes}

NoobQuest = NoobQuest or {}
local NQ = NoobQuest

NQ.F = { NAME = 1, QL = 2, RL = 3, RMAX = 4, XP = 5, FLO = 6, FHI = 7, FLAGS = 8, RACE = 9, CLASS = 10,
	PREALL = 11, PREANY = 12, EXCL = 13, S = 14, OBJ = 15, E = 16, WORK = 17, KILLS = 18, GUARDS = 19, BUY = 20,
	PATROL = 21, TEXT = 22, DUNGEON = 23, SIN = 24, EIN = 25,
	REP = 26,      -- reputation objective {faction, target, {{perKill, maxStanding, minL, maxL, uiMap, x, y, cont, wx, wy, sideFaction, sideValue, mob}}}
	REPREQ = 27,
	APPROACH = 28, SNAME = 29, ENAME = 30, SITEM = 31, SITEMNAME = 32,
	GATE = 33,
	ITEMS = 34,
	NEAR = 35,
	REPGAIN = 36,
	AHALT = 37,
	OPENS = 38,
	PATH = 39,     -- monsters that block the quest's walk (camps, dense fields; lone ones left out) {{npcId, level, elite 0/1, count}} or 0 (Router.lua R.Danger, R.PathBonus)
	TARGETS = 40,  -- npc ids its kill/drop objectives count {id, ...} or 0 (another quest's walk through them helps it along)
	ALTDUN = 41,   -- a quest of several dungeons {did, ...} or 0: it joins one of their runs the plan has (Router.lua R.Riders)
	SDROP = 42 }   -- started by an item a monster out in the world drops {farmSeconds, kills, mobLevel, "Mob;Mob", friendly} or 0 (friendly = 1: a friendly NPC hands it over, a talk): F.S is where it drops (Router.lua questStops)
    -- 38: a quest that gives no XP: the quests that need it first {id, ...} (it is worth only its chain), else 0   -- 37: items farmed in the world the Auction House sells too {{objName, item, count, kills, {buy points}}} or 0 (Router.lua objStops)   -- 36: standing the turn-in gives with factions some quest needs {{faction, amount}} or 0 (guide simulation)   -- 35: the dungeon it is filed under although nothing of it is inside (an ordinary quest; Router.lua QuestsOfDungeon)
   -- 34: items the quest uses {{itemID, count, role [, objectiveName]}} or 0; role 1 objective (with its objective name), 2 needed, 3 given to use   -- 33: when the quest is offered (Questie's IsDoable): 0 or {blockDone {}, blockActive {}, needActive, needStarted, altFor {[pre] = {exclusive alternatives}}}   -- 31/32: item that starts the quest (bags)   -- 29/30: quest giver / turn-in NPC name (clickable verbs)  -- monsters within 250 yd of the quest's spots {{level, elite 0/1, count}, ...} (walking in and out)  -- reputation to pick it up {minFaction, minStanding, maxFaction, maxStanding}   -- dungeon id, giver / ender inside the dungeon
NQ.FLAG = { repeatable = 1, dungeon = 2, escort = 4, timed = 8, event = 16, itemStarted = 32, eliteTarget = 64,
	classQuest = 128, profession = 256, unknownObjectives = 512, diesOnPurpose = 1024,
	ownGear = 2048 }   -- (ownGear: hands in gear farmed before, Tier 0.5's Dungeon Set pieces: only in a checked chain)

-- Hardcore realm? (dying is permanent: quests completed by dying are never routed). Unknown API -> false.
function NQ.IsHardcore()
	if C_GameRules and C_GameRules.IsHardcoreActive then
		local ok, v = pcall(C_GameRules.IsHardcoreActive)
		return ok and v == true
	end
	return false
end
NQ.STEP = { ACCEPT = 1, OBJ = 2, TURNIN = 3, FP = 4, SETHEARTH = 5, HEARTH = 6, GRIND = 7, BUY = 8, ABANDON = 9, DUNGEON = 10, FLY = 11, GO = 12 }   -- FLY: shown only, from the nav route (Guide.FlightLine); GO: walk to a cave entrance (Data/Notes.lua 'via')

-- how many of an item the bags hold (C_Item.GetItemCount; nil-safe, 0 when unknown)
function NQ.ItemCount(item)
	if not item then return 0 end
	local ok, c = pcall(C_Item.GetItemCount, item)
	return ok and type(c) == "number" and c or 0
end
-- do the bags hold at least n of an item?
function NQ.HaveItem(item, n)
	if not item then return false end
	return NQ.ItemCount(item) >= (n or 1)
end
-- does the player have an item the quest needs, or what stands in for it (Data/Notes.lua orHave: a class with the
-- spell for it, another item in the bags)? q: the quest (NQ.Q row; LoadData gives it its note's orHave)
function NQ.HaveFor(q, item, n)
	if NQ.HaveItem(item, n) then return true end
	local o = q and q.orHave and q.orHave[item]
	if not o then return false end
	local ok, _, class = pcall(UnitClass, "player")
	if ok and class and NQ.HasBit(o[1], NQ.CLASS_BITS[class] or 0) then return true end
	for _, it in ipairs(o[2]) do
		if NQ.HaveItem(it, 1) then return true end
	end
	return false
end
NQ.RACE_BITS = { Human = 1, Orc = 2, Dwarf = 4, NightElf = 8, Scourge = 16, Undead = 16, Tauren = 32, Gnome = 64,
	Troll = 128, SkyborneA = 4294967296, SkyborneH = 8589934592 }
NQ.CLASS_BITS = { WARRIOR = 1, PALADIN = 2, HUNTER = 4, ROGUE = 8, PRIEST = 16, SHAMAN = 64, MAGE = 128,
	WARLOCK = 256, DRUID = 1024 }

local floor = math.floor

-- bit test without the bit library (masks can exceed 32 bits: Skyborne)
function NQ.HasBit(mask, b)
	if not mask or mask == 0 then return false end
	return floor(mask / b) % 2 == 1
end

function NQ.LoadData(faction, race)
	local L = NoobQuestDataLoaders or {}
	NQ.W = {}
	if L.World then L.World(NQ.W) end
	NQ.Q = {}
	local f = faction == "Horde" and "H" or "A"
	if L["Quests_" .. f] then L["Quests_" .. f](NQ.Q) end
	NQ.Walks = {}   -- real walking yards between quest places, baked offline (Data/Walks.lua; NQ.Travel reads it)
	if L.Walks then L.Walks(NQ.Walks) end
	NQ.Notes = {}   -- hand-written sub-steps for quests whose data alone gives vague steps (Data/Notes.lua)
	if L.Notes then L.Notes(NQ.Notes) end
	for id, n in pairs(NQ.Notes) do   -- items the quest can do without (NQ.HaveFor)
		if n.orHave and NQ.Q[id] then NQ.Q[id].orHave = n.orHave end
	end
	NQ.ObjIcon = {}   -- the arrow's icon per objective / note sub-step (Data/ObjIcons.lua; Guide.ArrowIcon reads it)
	if L.ObjIcons then L.ObjIcons(NQ.ObjIcon) end
	NQ.DungeonChain = {}   -- dungeon quests and quests whose chain leads to one (kept when the log is full)
	if L["DungeonChain_" .. f] then L["DungeonChain_" .. f](NQ.DungeonChain) end
	NQ.Chains = {}   -- quest chain graph for the full route's chain window: {name, questLevel, race, class, {needs first}}
	if L["Chains_" .. f] then L["Chains_" .. f](NQ.Chains) end
	NQ.Route = {}
	-- the guide route built with dungeon runs when "Allow dungeon quests" is on (needs /reload to switch)
	local loader = (NQ.db and (NQ.db.includeDungeons or NQ.db.prioritizeDungeons) and L["Route_" .. f .. "_" .. (race or "") .. "_D"]) or L["Route_" .. f .. "_" .. (race or "")]
	if loader then
		local chunks = {}
		loader(chunks)
		for _, chunk in ipairs(chunks) do
			for _, row in ipairs(chunk) do NQ.Route[#NQ.Route + 1] = row end
		end
	end
	-- questing mode "Zone by zone": the race's zone route, {uiMap, level in, level out, quests, minutes} per visit
	-- (Data/Zones_<F>_<race>.lua, built by tools/build_zone_routes.py: Simulate.lua S.ZoneSearch)
	NQ.ZoneRoute = {}
	local zl = L["Zones_" .. f .. "_" .. (race or "")]
	if zl then zl(NQ.ZoneRoute) end
	-- free the loaders: their tables are now built
	NoobQuestDataLoaders = nil
end

-- ---------------------------------------------------------------- XP (Forever)
local function zeroDiff(pl)
	if pl <= 7 then return 5 elseif pl <= 9 then return 6 elseif pl <= 11 then return 7 elseif pl <= 15 then return 8
	elseif pl <= 19 then return 9 elseif pl <= 29 then return 11 elseif pl <= 39 then return 12 elseif pl <= 44 then return 13
	elseif pl <= 49 then return 14 elseif pl <= 54 then return 15 elseif pl <= 59 then return 16 end
	return 17
end

local function grayLevel(pl)
	if pl <= 5 then return 0 elseif pl <= 39 then return pl - floor(pl / 10) - 5 elseif pl <= 59 then return pl - floor(pl / 5) - 1 end
	return pl - 9
end

function NQ.MobXP(pl, ml)
	if ml <= grayLevel(pl) then return 0 end
	local xp
	if ml >= pl then
		xp = (pl * 5 + 45) * (1 + 0.05 * math.min(ml - pl, 4))
	else
		xp = (ml * 5 + 45) * (1 - (pl - ml) / zeroDiff(pl))
	end
	return math.max(0, floor(xp))
end

-- kill XP per party member for one dungeon run at level L: kills x average monster (elites x2) x 1.4/5 (5-player
-- party bonus, split) x 0.5 (Forever's dungeon kill XP, ~40-60% of Classic after the Nov 8 buff). tools/dungeons.py
NQ.PARTY_SHARE, NQ.FOREVER_DUNGEON_KILL = 1.4 / 5, 0.5
function NQ.DungeonRunXP(did, L)
	local d = NQ.W.dungeons and NQ.W.dungeons[did]
	if not d or #d[7] == 0 then return 0 end
	local sum = 0
	for _, m in ipairs(d[7]) do sum = sum + NQ.MobXP(floor(L), m[1]) * (m[2] == 1 and 2 or 1) end
	return d[5] * sum / #d[7] * NQ.PARTY_SHARE * NQ.FOREVER_DUNGEON_KILL
end

-- Forever quest XP: 100% up to questLevel+5, then 80%, 60%, and a 50% floor; client rounding.
function NQ.QuestXP(pl, ql, full, bonus)
	if pl >= 60 then return 0 end
	local m = 2 * (ql - pl) + 20
	if m < 5 then m = 5 elseif m > 10 then m = 10 end
	local xp = full * m / 10
	if xp <= 100 then xp = 5 * floor((xp + 2) / 5)
	elseif xp <= 500 then xp = 10 * floor((xp + 5) / 10)
	elseif xp <= 1000 then xp = 25 * floor((xp + 12) / 25)
	else xp = 50 * floor((xp + 25) / 50) end
	return floor(xp * (1 + (bonus or 0)))
end

-- fractional level after gaining xp
function NQ.AddXP(level, xp)
	local T = NQ.W.xpToNext
	while xp > 0 and level < 60 do
		local lv = floor(level)
		local need = T[lv] * (1 - (level - lv))
		if xp >= need then xp = xp - need; level = lv + 1
		else level = level + xp / T[lv]; xp = 0 end
	end
	return level
end
