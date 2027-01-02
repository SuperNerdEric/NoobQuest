-- NoobQuest router: the one planner. Plans live in game and, through Simulate.lua, builds the cached guide routes.
-- Rolling-horizon cheapest insertion with precedence (accept < objectives < turn-in), projected level for eligibility,
-- quest-log cap, rule ladder (guard -> below; the top monster level never moves) before grinding, preferred 2-3-below band, chains (prereqs).
-- Runs as a coroutine in small slices (NQ.Router.Run) so planning never stalls a frame.
local NQ = NoobQuest
local R = {}
NQ.Router = R

local F, FLAG = NQ.F, NQ.FLAG
local huge, floor, max, min, sqrt = math.huge, math.floor, math.max, math.min, math.sqrt
local HasBit = NQ.HasBit
-- Planner switches (tools/bench_router.py variants, notes/router_plan.md, notes/router_experiments.md). On in game:
-- warm (re-plan from the previous plan too), killLvl (kills take time by monster level, R.KillSeconds), fallback (when
-- no quest fits the player's rules, quests with monsters below their low limit instead of a grind step). The rest are
-- experiments, off in game, and off means
-- the planner behaves exactly as without them. short: shortlist size; hubs: hub bundles judged together (top N grid cells);
-- urgency: rank boost for quests about to leave their window; bar / profit: re-plan with a bar or a profit pick at
-- that share of the plan's own projected XP/s; pilot: N plans each opening with one of the top hubs; warm: re-plan
-- from the previous plan too; tailOwn / smooth: score variants; lnsWorst / lnsHub: extra ruin moves; rollout: each
-- pick judged by the k best first picks each followed by rollDepth (2) greedy picks.
R.X = { warm = true, killLvl = true, fallback = true, hindsight = true }
-- Auction House buys the player skipped ("questID:itemID" -> true): farm those items instead. This session only;
-- the plans made from now on leave the buy out (Guide.lua G.Skip)
R.ahSkip = {}
R.picks = {}   -- what the greedy loop took, by kind (single / dungeon / hub / pilotHub): counts for the benchmark
-- Time-budgeted slices: a planning coroutine yields once its slice has run SLICE_MS (checked every CHECK ticks), and
-- R.Run resumes it every frame, so a frame never carries more than about SLICE_MS of planning.
R.SLICE_MS = 5
local CHECK = 16
local now = debugprofilestop or function() return 0 end   -- (milliseconds; offline tools without it never yield by time)
local ops = 0
local ticks = 0   -- all ticks ever (benchmark work counter: NQ.Router.TickCount)
local sliceStart = 0

local function tick()
	ops = ops + 1
	ticks = ticks + 1
	if ops >= CHECK then
		ops = 0
		if coroutine.running and coroutine.running() and now() - sliceStart >= R.SLICE_MS then coroutine.yield() end
	end
end

-- start a slice's clock (call right before each coroutine.resume of a planning coroutine)
function R.BeginSlice() sliceStart = now() end
-- yield now if the slice is used up (for long loops elsewhere, such as the travel model's build)
function R.MaybeYield()
	if coroutine.running and coroutine.running() and now() - sliceStart >= R.SLICE_MS then coroutine.yield() end
end

function R.TickCount() return ticks end

-- static usability for this character (type, race, class, data)
R.DUNGEON_ABOVE = 2   -- dungeon quests: monsters may be up to this many levels above us (group content)
R.DUNGEON_EARLY = 5   -- ... picked up at most this many levels before the run's level (each holds a log slot till then)

-- dungeon quests are routed when "Allow dungeon quests" or "Prioritize dungeon quests" is on
function R.DungeonsOn() return (NQ.db.includeDungeons or NQ.db.prioritizeDungeons) and true or false end

-- a dungeon quest we may route: the option is on and we know its dungeon (entrance, run). A quest filed under a
-- dungeon but done outside (F.NEAR) with elite monsters (in front of the portal: the Deadmines' tunnel, the Wailing
-- Caverns' outer cave) goes with the run's group too; with dungeon quests off it is an ordinary elite quest
local function nearElite(q) return (q[F.NEAR] or 0) > 0 and HasBit(q[F.FLAGS], FLAG.eliteTarget) end
-- A quest of several dungeons (F.ALTDUN: Show Me the Money!, whose coin drops from the bosses of every 55+ dungeon)
-- has no dungeon of its own and never brings a run: while a plan is built (R.riderRoute, PlanWindow) it goes with the
-- first run of one of them the route already has (insertQuest puts its pickup before that run), and once the plan is
-- made with the run it was given (R.riders: {[quest row] = did}). No such run: it is not planned.
R.riders = {}
local function riderRun(alt, route)
	for _, st in ipairs(route or {}) do
		if st[1] == "dungeon" then for _, d in ipairs(alt) do if d == st[2] then return d end end end
	end
end
function R.DungeonOf(q)
	local did = q[F.DUNGEON]
	local alt = q[F.ALTDUN]
	if alt and alt ~= 0 then did = R.riderRoute and riderRun(alt, R.riderRoute) or R.riders[q] end
	if not (did and did > 0) and nearElite(q) then did = q[F.NEAR] end
	-- (a checked chain's step inside a dungeon brings its run even with dungeon quests off: "Attunement/Chain")
	if did and did > 0 and (R.DungeonsOn() or R.ChainQuest(q)) and NQ.W.dungeons and NQ.W.dungeons[did] then return did end
end

-- a quest filed under a dungeon although nothing of it is inside (F.NEAR: in the caves and tunnels in front of the
-- portal, or a talk step of its chain) is an ordinary quest; while its dungeon is checked ("Prioritize specific
-- dungeons") its elite monsters are fine, like the run's
function R.NearMust(q)
	local n = q[F.NEAR]
	return n and n > 0 and R.IsMust(n) or false
end

-- an earlier step of a checked dungeon's chain (Dragonkin Menace and the True Masters before Marshal Windsor,
-- Overmaster Pyron before Incendius!): group content like the dungeon itself, so its elite monsters do not keep it out
-- of the plan. {[quest row] = true}, rebuilt when the checked dungeons change
local feeders, feedersKey
function R.MustFeeder(q)
	if not R.MustOn() then return false end
	local key = ""
	for did, on in pairs(NQ.char.mustDungeons or {}) do if on then key = key .. did .. "," end end
	if key ~= feedersKey then
		feeders, feedersKey = {}, key
		local seen = {}
		local function mark(id, depth)
			if seen[id] or depth > 30 then return end
			seen[id] = true
			local fq = NQ.Q[id]
			if not fq then return end
			for _, list in ipairs({ fq[F.PREALL] or {}, fq[F.PREANY] or {} }) do
				for _, p in ipairs(list) do
					if NQ.Q[p] then feeders[NQ.Q[p]] = true end
					mark(p, depth + 1)
				end
			end
		end
		for did, on in pairs(NQ.char.mustDungeons or {}) do
			if on and NQ.W.dungeons[did] then for _, id in ipairs(R.QuestsOfDungeon(did, true)) do mark(id, 0) end end
		end
	end
	return feeders[q] or false
end

-- ------------------------------------------------------------------ attunements and chains
-- "Attunement/Chain" (db.chainQuests): long chains the player wants done now, picked on their own page
-- (NQ.char.mustChains = {[last quest] = true}, per character). Like "I need to do the dungeon right now", with a chain
-- checked the plan is that chain and nothing else (R.PlanNow, R.NowSet): each checked chain's steps (the last quest
-- and every quest it needs first, PREALL and one way in through PREANY) that the game offers at our level, at only
-- the game's own level limits. They are group content like a checked dungeon's: elite steps are fine and a step inside
-- a dungeon brings its run even with dungeon quests off.
-- R.CHAINS: {{last quest, ...}, name, note}: the last quest of each faction's version (the one in this character's
-- quest data is used: NQ.Q holds only our faction's quests, so the player never picks a faction).
-- In Dreams: Tirion Fordring's story (Western and Eastern Plaguelands, one Stratholme step, an elite escort out of
-- Hearthglen; both factions). The Key to Scholomance: Alliance from Chillwind Camp (Clear the Way ... 5505), Horde
-- from the Bulwark (Scarlet Diversions ... 5511); both through Gadgetzan, Un'Goro's Fire Plume Ridge and Araj.
-- Onyxia Attunement: Alliance from Dragonkin Menace (Burning Steppes) through Blackrock Depths, Stormwind and Blackrock
-- Spire to Drakefire Amulet (6502); Horde from Blood and Thunder and Warlord's Command through Blackrock Spire, Desolace and Dustwallow
-- Marsh to Blood of the Black Dragon Champion (6602).
-- Seal of Ascension: the Upper Blackrock Spire key (both factions): the three gemstones and the Unadorned Seal from
-- Lower Blackrock Spire (4742, from Vaelan inside), then Emberstrife in Dustwallow Marsh charges the seal (4743).
-- Shadowforge Key: Dark Iron Legacy (both factions): Franclorn Forgewright's ghost in Blackrock Mountain (3801), then
-- Fineous Darkvire's hammer Ironfel in Blackrock Depths, placed on Franclorn's statue there (3802).
-- Scepter of Celebras (both factions): Legends of Maraudon (7044, the Celebrian Rod and Diamond inside), then
-- Celebras the Redeemed makes the scepter (7046): the portal inside Maraudon.
-- Dalaran Sewer Key (WoW Forever's City of Dalaran): the Image of Archmage Modera by the sewer entrance hands it over
-- with Heart of Disruption. Alliance: An Alarming Request (Southshore) ... Friend of the Kirin Tor (92459); Horde:
-- Prison Break In and Key to the City (the Grimy Key) for Dalaran Patrols, Blood in the Streets ... Shrewd
-- Negotiations (97287), all from Magus Wordeen Voidglare in Tarren Mill
R.CHAINS = {   -- {last quests (first one this character can take), the game's own item or quest name, the common name}
	{ { 5944 }, "In Dreams", "Tirion Fordring's chain, through Stratholme" },
	{ { 5505, 5511 }, "Skeleton Key", "Scholomance key" },
	{ { 6502, 6602 }, "Drakefire Amulet", "Onyxia attunement" },
	{ { 4743 }, "Seal of Ascension", "Upper Blackrock Spire key" },
	{ { 3802 }, "Shadowforge Key", "Blackrock Depths key" },
	{ { 7046 }, "Scepter of Celebras", "Maraudon teleport staff" },
	{ { 92459, 97287 }, "Dalaran Sewer Key", "City of Dalaran key" },
	{ { 84195, 84196, 84197, 84198, 84199, 84200, 84201, 84202, 97450,     -- Alliance, Druid ... Warrior, Shaman
		84203, 84204, 84205, 84206, 84207, 84208, 84209, 84210, 97414 },   -- Horde, Druid ... Warrior, Paladin
		"Tier 0.5", "Dungeon Set 2 for your class" },   -- (its last quest, Saving the Best for Last, would confuse)
	{ { 79976 }, "Cozy Sleeping Bag", "sleeping bag chain, Westfall or the Barrens to Arathi" },
}
-- the chains this character's faction has: {{last quest, name, note}, ...} (NQ.char.mustChains is keyed by that quest)
local chainList
-- a quest this character can take: in our faction's data, and our race and class (the Tier 0.5 chain has a version
-- of its set-piece quests per class, and class-pair variants of Lord Valthalak's amulet steps)
local function chainOurs(id)
	local q = NQ.Q and NQ.Q[id]
	if not q then return false end
	local rm, cm = q[F.RACE], q[F.CLASS]
	if rm and rm > 0 and not HasBit(rm, NQ.RACE_BITS[NQ.race] or 0) then return false end
	if cm and cm > 0 and not HasBit(cm, NQ.CLASS_BITS[NQ.class] or 0) then return false end
	return true
end
function R.ChainList()
	if chainList then return chainList end
	local list = {}
	for _, c in ipairs(R.CHAINS) do
		for _, id in ipairs(c[1]) do
			if chainOurs(id) then list[#list + 1] = { id, c[2], c[3] }; break end
		end
	end
	if NQ.class and NQ.race then chainList = list end   -- (not kept before the character is known)
	return list
end
function R.ChainOn() return NQ.db.chainQuests and true or false end
-- a chain's quests this character could do, earlier steps first: {questID, ...}
local chainLists = {}
function R.ChainQuests(last)
	if chainLists[last] then return chainLists[last] end
	local out, seen = {}, {}
	local function walk(id, depth)
		if seen[id] or depth > 40 then return end
		seen[id] = true
		local q = NQ.Q[id]
		if not q then return end
		for _, p in ipairs(q[F.PREALL] or {}) do walk(p, depth + 1) end
		-- offered only once another quest is in the log (Warlord's Command: Blood and Thunder first, 98325)
		local g = q[F.GATE]
		if g and g ~= 0 and g[4] and g[4] ~= 0 then walk(g[4], depth + 1) end
		local py = q[F.PREANY]
		if py and #py > 0 then   -- one way in: the first step this character can take (our class's variant)
			for _, p in ipairs(py) do if chainOurs(p) then walk(p, depth + 1); break end end
		end
		out[#out + 1] = id
	end
	walk(last, 0)
	chainLists[last] = out
	return out
end
-- every quest of the checked chains: {[quest row] = true}, rebuilt when the checked chains change
local chainSet, chainKey, chainDungeons
function R.ChainQuest(q)
	if not (R.ChainOn() and NQ.char and NQ.char.mustChains) then return false end
	local key = ""
	for _, c in ipairs(R.ChainList()) do if NQ.char.mustChains[c[1]] then key = key .. c[1] .. "," end end
	if key ~= chainKey then
		chainSet, chainKey, chainDungeons = {}, key, {}
		for _, c in ipairs(R.ChainList()) do
			if NQ.char.mustChains[c[1]] then
				for _, id in ipairs(R.ChainQuests(c[1])) do
					local cq = NQ.Q[id]
					if cq then
						chainSet[cq] = true
						local did = cq[F.DUNGEON]
						if did and did > 0 then chainDungeons[did] = true end
					end
				end
			end
		end
	end
	return chainSet[q] or false
end
-- a dungeon a checked chain goes through: like a checked dungeon it gets as many runs as the chain needs (the
-- Onyxia attunement meets Marshal Windsor in Blackrock Depths, is handed in outside, then goes back in for the
-- jail break) and a step starting from an item dropped inside is picked up in the run (A Crumpled Up Note)
function R.ChainDungeon(did)
	if not R.AnyChain() then return false end
	R.ChainQuest(nil)   -- (builds the sets)
	return chainDungeons and chainDungeons[did] or false
end
-- a checked dungeon ("Prioritize specific dungeons") or one a checked chain goes through
function R.MustRun(did) return did and (R.IsMust(did) or R.ChainDungeon(did)) or false end
-- forget the chains worked out for this character (the offline test plays several classes in one session)
function R.ResetChainCache() chainList, chainLists, chainKey = nil, {}, nil end
-- at least one chain is checked
function R.AnyChain()
	if not (R.ChainOn() and NQ.char and NQ.char.mustChains) then return false end
	for _, c in ipairs(R.ChainList()) do if NQ.char.mustChains[c[1]] then return true end end
	return false
end
-- a chain's quests this character could ever do (faction, race, class) and how many of them are done
function R.ChainOffer(last)
	local n, done = 0, 0
	local comp = NQ.state and NQ.state.completed or {}
	for _, id in ipairs(R.ChainQuests(last)) do
		local q = NQ.Q[id]
		local rm, cm = q[F.RACE], q[F.CLASS]
		if not (rm and rm > 0 and not HasBit(rm, NQ.RACE_BITS[NQ.race] or 0))
			and not (cm and cm > 0 and not HasBit(cm, NQ.CLASS_BITS[NQ.class] or 0)) then
			n = n + 1
			if comp[id] then done = done + 1 end
		end
	end
	return n, done
end

-- a quest started by an item normal monsters out in the world drop (The Collector's Gold Pickup Schedule from the
-- Riverpaw gnolls), not yet in the bags: its accept is a stop where they live, farming the drop (F.SDROP)
function R.DropFarm(q)
	local d = q[F.SDROP]
	return d and d ~= 0 and (q[F.SITEM] or 0) > 0 and not NQ.HaveItem(q[F.SITEM], 1) or false
end

-- a checked dungeon's quest that starts from an item dropped inside (A Crumpled Up Note): picked up during the run
function R.DropInside(q)
	local did = R.DungeonOf(q)
	return did and q[F.SIN] == 1 and (q[F.SITEM] or 0) > 0 and R.MustRun(did) and not NQ.HaveItem(q[F.SITEM], 1) or false
end

-- Items several quests ask for (two quests each wanting 8 Chunks of Boar Meat). The client counts the whole stack in
-- the bags towards every quest wanting it ("Chunk of Boar Meat: 8/8" on both with 8 in the bags), and the first
-- turn-in takes them away. So the stack is shared out: the quests in the log that want the item take their counts
-- from it in turn-in order (the guide's steps, then quest id), and a quest's objective is done only once the bags hold
-- its own count on top of what the quests before it take. ObjItem: the item and count of a quest's item objective by
-- its objective name (F.ITEMS role 1). ItemSharers: {{questID, count}, ...} of the quests wanting the item - in the
-- log, with a buy step of it in the guide (bought before the accept), and quest id itself - in turn-in order; nil when
-- id is the only one.
function R.ObjItem(q, name)
	if type(q[F.ITEMS]) ~= "table" or not name or name == "" then return nil end
	name = name:lower()
	for _, it in ipairs(q[F.ITEMS]) do
		if it[3] == 1 and type(it[4]) == "string" and it[4]:lower() == name then return it[1], it[2] end
	end
end
local function itemCount(q, item)
	for _, it in ipairs(type(q[F.ITEMS]) == "table" and q[F.ITEMS] or {}) do
		if it[1] == item and it[3] == 1 then return it[2] end
	end
	for _, p in ipairs(q[F.OBJ] or {}) do if p[8] == item then return p[9] or 1 end end
	return nil
end
function R.ItemSharers(id, item, n)
	local st = NQ.state
	if not item or item <= 0 or not st or not st.log then return nil end
	local list = { { id, n } }
	for qid in pairs(st.log) do
		local q = qid ~= id and not (st.completed and st.completed[qid]) and NQ.Q[qid]
		local c = q and itemCount(q, item)
		if c then list[#list + 1] = { qid, c } end
	end
	local steps = NQ.Guide and NQ.Guide.steps or {}
	-- quests not in the log yet with a buy step for the item (the route may buy before the accept): the stack bought
	-- for one is not the other's too. (Not the simulator's: its bags credit each buy apart, R.SHARED_DROPS)
	if R.SHARED_DROPS then
		local seen = {}
		for _, e in ipairs(list) do seen[e[1]] = true end
		for _, s in ipairs(steps) do
			local qid = s[2]
			if s[1] == NQ.STEP.BUY and s[12] == item and not seen[qid] and not st.log[qid]
				and not (st.completed and st.completed[qid]) and not (NQ.char and NQ.char.skipped and NQ.char.skipped[qid]) then
				seen[qid] = true
				list[#list + 1] = { qid, s[13] or 1 }
			end
		end
	end
	if #list < 2 then return nil end
	local turnAt = {}   -- the guide's turn-in order; quests without a turn-in step after, by quest id
	for i, s in ipairs(steps) do
		if s[1] == NQ.STEP.TURNIN and not turnAt[s[2]] then turnAt[s[2]] = i end
	end
	table.sort(list, function(a, b)
		local ta, tb = turnAt[a[1]] or 1e9, turnAt[b[1]] or 1e9
		if ta ~= tb then return ta < tb end
		return a[1] < b[1]
	end)
	return list
end
-- how many of the item the bags must hold for quest id's n to be its own (n when no other quest wants it), and the
-- sharers (nil when none)
function R.ItemNeed(id, item, n)
	n = n or 1
	local list = R.ItemSharers(id, item, n)
	if not list then return n, nil end
	local before = 0
	for _, e in ipairs(list) do
		if e[1] == id then break end
		before = before + e[2]
	end
	return before + n, list
end
-- a shared item objective of a quest in the log, by the bags (nil when the item is not shared: trust the client's
-- progress): finished, fraction done, have (the quest's share of the stack), need, sharers
-- R.SHARED_DROPS off (the simulator: its world credits every quest its own farm and keeps no looted items): the client's
-- progress is trusted as it is
R.SHARED_DROPS = true
function R.SharedObj(id, q, name)
	if not R.SHARED_DROPS then return nil end
	local item, n = R.ObjItem(q, name)
	if not item then return nil end
	local need, list = R.ItemNeed(id, item, n)
	if not list then return nil end
	local have = max(0, min(n, NQ.ItemCount(item) - (need - n)))
	return have >= n, have / max(1, n), have, n, list, item
end
-- the client says quest id is complete, but an item objective of it shares its stack with quests turned in before
-- it (R.ItemNeed) and its own share is short: not complete for the route
function R.ShortShared(id)
	local q = NQ.Q and NQ.Q[id]
	if not q or not R.SHARED_DROPS then return false end
	for _, it in ipairs(type(q[F.ITEMS]) == "table" and q[F.ITEMS] or {}) do
		if it[3] == 1 and type(it[4]) == "string" then
			local fin = R.SharedObj(id, q, it[4])
			if fin == false then return true end
		end
	end
	return false
end

-- an item the quest needs that only the Auction House sells (buy points labelled "at the <city> Auction House") and that
-- the bags don't hold enough of: with "Buy items on the Auction House" off, such a quest can't be done
function R.NeedsAuction(q)
	for _, p in ipairs(q[F.OBJ] or {}) do
		local item = p[8]
		if item and item > 0 and type(p[10]) == "string" and p[10]:find("Auction House$")
			and not NQ.HaveFor(q, item, p[9] or 1) then return true end
	end
	return false
end

-- is the item one the quest can also farm (F.AHALT), so an Auction House buy of it may be skipped for farming?
function R.AhAlt(id, item)
	local q = NQ.Q[id]
	for _, a in ipairs(q and type(q[F.AHALT]) == "table" and q[F.AHALT] or {}) do
		if a[2] == item then return true end
	end
	return false
end

-- Blizzard's elite quests: the player's setting, or a Zone by zone visit of the
-- third tier (R.zoneElite, set for that visit's plan only: R.ZoneTierRules; cleared at every R.Plan)
function R.EliteOn() return NQ.db.includeElite or R.zoneElite end
function R.Usable(q, depth)
	local fl = q[F.FLAGS]
	if NQ.db.buyAuction == false and R.NeedsAuction(q) then return false end
	local dq = R.DungeonOf(q) or R.NearMust(q) or R.MustFeeder(q) or R.ChainQuest(q)
	-- "Prioritize specific dungeons" with dungeons checked: no other dungeon's quests are planned (a checked chain's
	-- step still is)
	if dq and R.DungeonOf(q) and R.AnyMust() and not R.IsMust(R.DungeonOf(q)) and not R.ChainQuest(q) then return false end
	if (HasBit(fl, FLAG.dungeon) and not dq) or HasBit(fl, FLAG.event) or HasBit(fl, FLAG.profession) or HasBit(fl, FLAG.repeatable)
		or (HasBit(fl, FLAG.itemStarted) and not ((q[F.SITEM] or 0) > 0 and NQ.HaveItem(q[F.SITEM], 1))   -- the item is in our bags
			and not R.DropInside(q)   -- (or it drops in the run of a checked dungeon)
			and not R.DropFarm(q))   -- (or monsters out in the world drop it: looted where they live)
		or HasBit(fl, FLAG.unknownObjectives)
		or (HasBit(fl, FLAG.diesOnPurpose) and NQ.IsHardcore())
		or (HasBit(fl, FLAG.ownGear) and not R.ChainQuest(q))   -- (Dungeon Set pieces: only when the chain is checked)
		or (HasBit(fl, FLAG.eliteTarget) and not R.EliteOn() and not dq) then return false end
	local rm = q[F.RACE]
	if rm and rm > 0 and not HasBit(rm, NQ.RACE_BITS[NQ.race] or 0) then return false end
	local cm = q[F.CLASS]
	if cm and cm > 0 and not HasBit(cm, NQ.CLASS_BITS[NQ.class] or 0) then return false end
	if q[F.XP] and q[F.XP] > 0 then return true end
	-- no XP of its own (many quests give none: a step of a chain, a quest for reputation): worth only the chain it
	-- opens, so usable while a quest that needs it first (F.OPENS) is (it scores as part of a chain stretch)
	local op = q[F.OPENS]
	if op and op ~= 0 and (depth or 0) < 8 then
		for _, f in ipairs(op) do
			local fq = NQ.Q[f]
			if fq and R.Usable(fq, (depth or 0) + 1) then return true end
		end
	end
	return false
end

-- level window {lo, hi, fightLo} under rules r = {above, below, guard}. A dungeon quest also returns runLo, the level
-- the run needs; lo is its pickup: from the game's required level, up to R.DUNGEON_EARLY levels before the run
function R.Window(q, r)
	local did = R.DungeonOf(q)
	if R.nowPlan then   -- "the dungeon right now" (R.PlanNow chose the quests): only the game's own level limit
		local lo = q[F.RL] or 1
		return lo, 99, nil, did and lo or nil
	end
	if did then
		-- group content: the quest's monsters (the bosses it needs included) may be up to 2 levels above us at the run,
		-- and not grey; quests without monster data use the dungeon's published range
		local fl, fh = q[F.FLO], q[F.FHI]
		-- a quest of several dungeons: its monsters are every one of their bosses; the run it joins is the measure
		if q[F.ALTDUN] and q[F.ALTDUN] ~= 0 then fl, fh = NQ.W.dungeons[did][2], NQ.W.dungeons[did][2] end
		if not fl or fl < 0 or not fh or fh <= 0 then   -- no monster data: the dungeon's published range
			fl, fh = NQ.W.dungeons[did][2], NQ.W.dungeons[did][3]
		end
		local runLo = max(fh - R.DUNGEON_ABOVE, q[F.RL] or 1)
		-- too low: the quest's own level or its monsters', whichever is higher, is r.below under us (the game greys a
		-- quest by its level; a level 1 credit NPC or stand-in never makes a level 53 quest look grey)
		local hi = max(fl, (q[F.QL] or 0) > 0 and q[F.QL] or fl) + r.below
		if runLo > hi then return nil end
		return max(q[F.RL] or 1, runLo - R.DUNGEON_EARLY), hi, fl, runLo
	end
	local fh, fl = q[F.FHI] or 0, q[F.FLO]
	if fl and fl < 0 then fl = nil end
	-- only Blizzard makes a quest elite (the eliteTarget flag, data/elite_quests.json): elite packs, bosses and unique
	-- named monsters near the objective never do, and do not set its monster levels either (rank 1-3 skipped)
	for _, g in ipairs(q[F.GUARDS] or {}) do -- {maxL, minL, yards, rank}
		if g[4] == 1 or g[4] == 2 or g[4] == 3 then
		elseif g[3] <= r.guard and g[1] > 0 then
			if g[1] > fh then fh = g[1] end
			local gl = g[2] > 0 and g[2] or g[1]
			if not fl or gl < fl then fl = gl end
		end
	end
	-- (above may be negative: monsters must then be below us; a quest with no monsters has no such floor)
	-- the player's top monster level is a hard wall: no rung, fallback or extension raises it
	local lo = q[F.RL] or 1
	-- (the player's top monster level is a wall, whatever the rules passed in, except for zone by zone's quests outside
	-- the player's settings: r.past, R.ZonePlan)
	if fh > 0 then lo = max(lo, fh - (r.past and r.above or min(r.above, NQ.db.above or 0))) end
	-- too low: by the quest's own level or its monsters', whichever is higher (as in the dungeon case above)
	local hi = fl and (max(fl, (q[F.QL] or 0) > 0 and q[F.QL] or fl) + r.below) or 60
	if (q[F.RMAX] or 0) > 0 then hi = min(hi, q[F.RMAX]) end
	if lo > hi then return nil end
	return lo, hi, fl
end

-- Questie's IsDoable from quests completed (done) and in the log (active): prerequisites (a preQuestGroup entry is also
-- met by a quest exclusive to it), then the gate (F.GATE): quests whose completion or presence in the log closes it
-- (exclusive, the next step of its chain, its breadcrumb target, availableUntilCompleted, disabledByQuest), a parent
-- quest that must be in the log, a quest it is available starting with
local function gateOf(q) local g = q[F.GATE]; return g ~= 0 and g or nil end
local function prereqsMet(q, done, active)
	local g = gateOf(q)
	local alt = g and g[5]
	local pa = q[F.PREALL]
	if pa then
		for _, p in ipairs(pa) do
			if not done[p] then
				local ok = false
				for _, a in ipairs(alt and alt[p] or {}) do if done[a] then ok = true; break end end
				if not ok then return false end
			end
		end
	end
	local py = q[F.PREANY]
	if py and #py > 0 then
		local any = false
		for _, p in ipairs(py) do if done[p] then any = true; break end end
		if not any then return false end
	end
	local ex = q[F.EXCL]
	if ex then for _, p in ipairs(ex) do if done[p] then return false end end end
	if g then
		for _, x in ipairs(g[1]) do if done[x] then return false end end
		if active then
			for _, x in ipairs(g[2]) do if active[x] then return false end end
			if g[3] > 0 and not active[g[3]] then return false end
			if g[4] > 0 and not done[g[4]] and not active[g[4]] then return false end
		end
	end
	return true
end
R.PrereqsMet = prereqsMet

-- closed for good: a quest whose completion closes it is completed (exclusive, the next step of its chain, its
-- breadcrumb target, availableUntilCompleted) - no plan order can bring it back
function R.ClosedForGood(id)
	local q = NQ.Q and NQ.Q[id]
	local g = q and gateOf(q)
	if not g then return false end
	local done = NQ.state.completed or {}
	for _, x in ipairs(g[1]) do if done[x] then return true end end
	return false
end

-- every accept in the route offered at its point: prerequisites and gates against what is completed / in the log there.
-- With a start level L0 (and logDone): also not below its required level, by the level projected along the route
-- (quest + kill XP at turn-ins, run XP at dungeon stops - the planner's scan)
function R.RouteOk(route, done0, log0, planned, L0, logDone)
	local done, active = setmetatable({}, { __index = done0 }), {}
	for id in pairs(log0) do active[id] = true end
	local lv, db = L0, NQ.db
	local function qxp(q) return NQ.QuestXP(floor(lv), q[F.QL] > 0 and q[F.QL] or floor(lv), q[F.XP], db.restBonus) end
	-- several runs of one dungeon (a checked chain's steps: Tier 0.5 goes into Dire Maul three times): a quest is done
	-- in the run that serves it, not the first (done at the first, it would close its own earlier chain steps)
	local serveAt = R.RunServes(route, planned)
	for i, st in ipairs(route) do
		local k, id = st[1], st[2]
		if k == "dungeon" then
			if lv then lv = NQ.AddXP(lv, NQ.DungeonRunXP(id, lv)) end
			for _, qid in ipairs(R.QuestsOfDungeon(id)) do
				if planned[qid] and NQ.Q[qid][F.EIN] == 1 and (not serveAt or (serveAt[qid] or i) == i) then
					done[qid] = true; active[qid] = nil
					if lv then lv = NQ.AddXP(lv, qxp(NQ.Q[qid])) end
				end
			end
		elseif k == "accept" then
			local q = NQ.Q[id]
			if q and not prereqsMet(q, done, active) then return false end
			if q and lv and lv < (q[F.RL] or 1) then return false end
			active[id] = true
		elseif k == "turnin" then
			active[id] = nil; done[id] = true
			local q = NQ.Q[id]
			if q and lv then
				local x = qxp(q)
				if not (logDone and logDone[id]) then
					for _, kk in ipairs(q[F.KILLS] or {}) do x = x + kk[1] * NQ.MobXP(floor(lv), kk[2]) end
				end
				lv = NQ.AddXP(lv, x)
			end
		end
	end
	return true
end

-- Reputation calculator. Standing where each rank starts (0 Hated ... 7 Exalted); kills from a source stop counting at
-- the end of its maxStanding rank. KILL_S = seconds per kill (same pace as kill objectives and grinding).
local STAND = { -42000, -6000, -3000, 0, 3000, 9000, 21000, 42000, 43000 }
local KILL_S = 30
-- For a quest's reputation objective at level L: the cheapest safe way to reach the target standing.
-- false = no reputation objective; nil = cannot be done (no source reaches it, or its monsters are above us);
-- else {kills, seconds, xp, faction, target, mob, ml, point, sideFaction, sideLoss} (ml = the monsters' level, for their
-- XP at a projected level). Picks the source with the best XP per second.
function R.RepPlan(q, L, above)
	local rp = q[F.REP]
	if not rp or rp == 0 then return false end
	local need = rp[2] - NQ.Rep(rp[1])
	if need <= 0 then return { kills = 0, seconds = 0, xp = 0, faction = rp[1], target = rp[2] } end
	local mult = (NQ.race == "Human") and 1.1 or 1   -- Diplomacy: +10% reputation
	above = min(above or NQ.db.above or 0, NQ.db.above or 0)   -- the top monster level is a hard wall
	local best
	for _, s in ipairs(rp[3]) do
		local cap = STAND[(s[2] or 7) + 2] or STAND[9]
		if rp[2] <= cap and s[4] <= L + above then
			local kills = math.ceil(need / (s[1] * mult))
			local secs = kills * KILL_S
			local xp = kills * NQ.MobXP(floor(L), floor((s[3] + s[4]) / 2))
			local rate = xp / secs
			if not best or rate > best.rate or (rate == best.rate and secs < best.seconds) then
				best = { kills = kills, seconds = secs, xp = xp, rate = rate, faction = rp[1], target = rp[2], mob = s[13], perKill = s[1] * mult,
					ml = floor((s[3] + s[4]) / 2),
					point = { s[5], s[6], s[7], s[8], s[9], s[10] }, sideFaction = s[11] or 0, sideLoss = (s[12] or 0) * -kills }
			end
		end
	end
	return best
end

function R.Value(q, L, fl, db)
	local xp = NQ.QuestXP(floor(L), q[F.QL] > 0 and q[F.QL] or floor(L), q[F.XP], db.restBonus)
	local bonus = 1
	if fl then
		local d = L - fl
		if d >= db.preferLo and d <= db.preferHi then bonus = 1.25 elseif d < 1 then bonus = 0.9 end
	end
	local kills = 0   -- kills the objectives take (drop rates included) plus monsters cleared around objects
	for _, k in ipairs(q[F.KILLS] or {}) do kills = kills + k[1] * NQ.MobXP(floor(L), k[2]) end
	local rp = R.RepPlan(q, L)
	if rp then kills = kills + rp.xp end   -- reputation kills (grey ones give nothing)
	return (xp + kills) * bonus, xp, kills
end

-- each planned quest of several dungeons (F.ALTDUN) keeps the first run of one of them after its pickup (in the
-- log: the first one); the rest have none. At the end of each plan pass and on the plan picked (R.Finish)
function R.AssignRiders(route, log)
	R.riderRoute = nil
	R.riders = {}
	for i, st in ipairs(route) do
		local q = st[1] ~= "dungeon" and NQ.Q[st[2]]
		if q and type(q[F.ALTDUN]) == "table" and not R.riders[q] then
			local d
			for j = log[st[2]] and 1 or i, #route do
				local rs = route[j]
				if rs[1] == "dungeon" then for _, a in ipairs(q[F.ALTDUN]) do if a == rs[2] then d = a end end end
				if d then break end
			end
			R.riders[q] = d
		end
	end
end

-- quests of each dungeon (built once from the quest table)
local byDungeon
-- the quests of a dungeon (F.DUNGEON, and the elite ones in front of its portal: R.DungeonOf); with near, also the
-- rest of those filed under it but done outside (F.NEAR: talk steps of its chains, ordinary monsters)
local byNear
function R.QuestsOfDungeon(did, near)
	if not byDungeon then
		byDungeon, byNear = {}, {}
		for id, q in pairs(NQ.Q) do
			local d = q[F.DUNGEON]
			if not (d and d > 0) and nearElite(q) then d = q[F.NEAR] end
			if d and d > 0 then byDungeon[d] = byDungeon[d] or {}; table.insert(byDungeon[d], id) end
			d = q[F.NEAR]
			if d and d > 0 and not nearElite(q) then byNear[d] = byNear[d] or {}; table.insert(byNear[d], id) end
		end
		for d, l in pairs(byNear) do for _, id in ipairs(byDungeon[d] or {}) do table.insert(l, id) end end
	end
	return (near and byNear[did] or byDungeon[did]) or {}
end

-- every stop of the quest inside the region (bought items: at least one of the shops; anyShop, or a zone plan's region
-- (region.anyShop, R.ZoneRegion): shops anywhere)
local function inRegion(q, region, anyShop)
	if not region then return true end
	anyShop = anyShop or region.anyShop
	if not region[q[F.S][1]] or not region[q[F.E][1]] then return false end
	local buyOk = {}
	for _, p in ipairs(q[F.OBJ] or {}) do
		local item = p[8]
		if item and item > 0 then
			if region[p[1]] then buyOk[item] = true elseif buyOk[item] == nil then buyOk[item] = false end
		elseif not region[p[1]] then return false end
	end
	if anyShop then return true end
	for _, ok in pairs(buyOk) do if not ok then return false end end
	return true
end

-- stops: {kind ("accept"/"obj"/"turnin"), questID, point, workSeconds}
-- quest points are {uiMap, x, y, continent, wx, wy}; travel points are {continent, wx, wy, uiMap, x, y}
local wcache = setmetatable({}, { __mode = "k" })
local function W(p)
	if not p then return nil end
	local w = wcache[p]
	if not w then
		local c, x, y = p[4], p[5], p[6]
		if (not c or c < 0) and p[1] and p[1] > 0 then   -- no offline position (Shen'dralas): ask the client
			local cc, wx, wy = NQ.WorldFromMap(p[1], p[2] / 100, p[3] / 100)
			if cc then c, x, y = cc, wx, wy end
		end
		w = { c, x, y, p[1], p[2], p[3] }; wcache[p] = w
	end
	return w
end
R.W = W

local function placed(p) local w = W(p); return w and w[1] and w[1] >= 0 end   -- quest point with a world position

-- objective stops: one per objective point. Buy objectives list every vendor / auction house location for the item as
-- alternatives (stop.alts); the insertion picks the one that costs the route least. Dropped when the bags hold enough.
-- Stop: {kind, questID, travelPoint, workSeconds, objPoint [, alts = {objPoint...}]}
-- a note step is done once its item is in the bags, its client objective is finished, or it was seen done before
function R.NoteStepDone(id, k, st)
	local bf = R.NoteBuff(id, k)
	if bf then return NQ.HasAura(bf[1], bf[2]) end   -- while the aura is on (it can drop: due again)
	if NQ.char.noteDone[id .. ":" .. k] then return true end
	local dq = NQ.Notes[id] and NQ.Notes[id].doneQuest and NQ.Notes[id].doneQuest[k]   -- that quest turned in
	if dq and NQ.state and NQ.state.completed and NQ.state.completed[dq] then return true end
	if st[10] ~= "" and NQ.ObjProgress(id, st[10]) then return true end
	if st[9] > 0 and NQ.HaveItem(st[9], 1) then NQ.char.noteDone[id .. ":" .. k] = true; return true end
	-- a quest with no objectives of its own has nothing else to tell its sub-steps are done: reaching the spot does
	-- (The Hidden Key: "Enter the Kurzen cave" is done at the cave mouth). A step with an item to use waits for the
	-- turn-in instead - standing at the strongbox is not opening it. So does a step with an item to loot or a client
	-- objective to watch: those say when it is done (Brewer's Trade: the hops lie 11 yd from the fireplace, and
	-- reaching them must not tick off the hops, and with them the case not yet placed there)
	if R.NoObjectives(id) and (st[13] or 0) == 0 and st[9] == 0 and st[10] == "" then
		local p = NQ.state.pos
		if p and p[1] == st[5] and st[6] and (p[2] - st[6]) ^ 2 + (p[3] - st[7]) ^ 2 <= R.NOTE_ARRIVE ^ 2 then
			NQ.char.noteDone[id .. ":" .. k] = true; return true
		end
	end
	return false
end
R.NOTE_ARRIVE = 15   -- yards from a sub-step's spot that count as reaching it
-- a sub-step done only while an aura is on the player (note 'buff'): {spellID, name} or nil
function R.NoteBuff(id, k)
	local n = NQ.Notes[id]
	return n and n.buff and n.buff[k] or nil
end
-- a quest the client lists with no objectives: complete the moment it is accepted (The Hidden Key 328), so "complete"
-- says nothing about its hand-written sub-steps (Data/Notes.lua): they stay due until reached or turned in
-- a quest the giver offers only once its objectives are done (note acceptLast: the Locked Cabinet of Locked Away opens
-- with its key in the bags): its sub-steps come first, then the accept and the turn-in at the same spot
function R.AcceptLast(id)
	local n = NQ.Notes[id]
	return n ~= nil and n.acceptLast == true
end
-- a stop's place in its quest's order: accept 0, objectives and buys 1, turn-in 2 (an acceptLast accept: 1.5)
local STOP_RANK = { accept = 0, obj = 1, buy = 1, turnin = 2 }
function R.StopRank(st)
	if st[1] == "accept" and R.AcceptLast(st[2]) then return 1.5 end
	return STOP_RANK[st[1]]
end
function R.NoObjectives(id)
	local q = NQ.Q[id]
	return q ~= nil and NQ.Notes[id] ~= nil and #(q[F.OBJ] or {}) == 0
end
-- is "complete" in the log no proof its sub-steps are done? Our data lacks the objectives of some quests the client
-- does count (From Seed to Sprout 94843: "Sapling planted: 5/5"): a finished count there means complete is real. Item
-- lines don't say so: a quest that hands over the item to carry has "1/1" from the accept on
function R.DoneOnAccept(id)
	if not R.NoObjectives(id) then return false end
	for _, o in ipairs(NQ.state and NQ.state.progress and NQ.state.progress[id] or {}) do
		if o.finished and o.need > 0 and o.type and o.type ~= "item" then return false end
	end
	return true
end

-- a quest with Data/Notes.lua 'via' waypoints (a cave entrance far from the spot above the objective): its objective
-- stops are travelled to at the first waypoint not yet reached, and the walk from there through the others to the
-- objective and back out is added to the work. ToSteps shows each waypoint as its own "go" step.
local VIA_RUN, VIA_PATH = 7.0, 1.35   -- yd/s on foot inside, path factor over straight line (as Travel.lua)
-- reached go-step waypoints, shared by every quest through the same point (NQ.char.goSeen["uiMap:x:y"]; the guide
-- marks and resets them: Guide.ViaAt / checkVia)
function R.ViaSeen() NQ.char.goSeen = NQ.char.goSeen or {}; return NQ.char.goSeen end
function R.ViaKey(w) return w[2] .. ":" .. w[3] .. ":" .. w[4] end
-- the waypoint list a stop goes through: kind "accept" (viaAccept: the giver is inside), "turnin" (viaTurnin), else
-- the objectives' (via; viaOnly = the objective names / note steps "#k" it is for, nil = every one; key = the stop's)
function R.ViaList(id, kind, key)
	local n = NQ.Notes[id]
	if not n then return nil end
	if kind == "accept" then return n.viaAccept end
	if kind == "turnin" then return n.viaTurnin end
	if n.via and n.viaOnly and key and not n.viaOnly[key] then return nil end
	return n.via
end
-- how many of a waypoint list are reached in a row (quest id's objective list when given an id)
function R.ViaDone(id, kind)
	local via = R.ViaList(id, kind)
	if not via then return 0 end
	local at, seen = 0, R.ViaSeen()
	while via[at + 1] and seen[R.ViaKey(via[at + 1])] do at = at + 1 end
	return at
end
-- mark waypoints 1..k of quest id's list reached (Skip on a go step; the cached-route builder walking one)
function R.ViaMark(id, k, kind)
	local via, seen = R.ViaList(id, kind), R.ViaSeen()
	for i = 1, min(k, via and #via or 0) do seen[R.ViaKey(via[i])] = true end
end
local function viaFirst(id, kind, key)
	local via = R.ViaList(id, kind, key)
	if not via then return nil end
	local at = R.ViaDone(id, kind)   -- waypoints reached in a row (shared by quests through the same entrance)
	if at >= #via then return nil end
	return via, at + 1
end
local function viaStop(id, p, work, kind, key)
	local via, k = viaFirst(id, kind, key)
	local wp = W(p)
	if not via or not wp then return wp, work end
	local yd, a = 0, nil
	for j = k, #via do
		local w = via[j]
		if a and a[5] == w[5] then yd = yd + sqrt((a[6] - w[6]) ^ 2 + (a[7] - w[7]) ^ 2) end
		a = w
	end
	if a[5] == wp[1] then yd = yd + sqrt((a[6] - wp[2]) ^ 2 + (a[7] - wp[3]) ^ 2) end
	local e = via[k]
	via.pts = via.pts or {}
	via.pts[k] = via.pts[k] or W({ e[2], e[3], e[4], e[5], e[6], e[7] })
	return via.pts[k], work + 2 * yd * VIA_PATH / VIA_RUN
end
-- the waypoint kind / key of a route stop (ToSteps, Guide): accept, turnin, or an objective (its name / note step)
local function viaKindKey(st)
	if st[1] == "accept" then return "accept", nil end
	if st[1] == "turnin" then return "turnin", nil end
	if st.note then return nil, "#" .. st.note end
	return nil, st[5] and st[5][12] or ""
end
R.ViaKindKey = viaKindKey

-- note steps done along the way (Data/Notes.lua step[15] 'along' = {uses, cooldown, uiMap, continent, worldX, worldY,
-- yards, place}): use the item `uses` times, `cooldown` s apart, anywhere in that zone at least `yards` from the town
-- point. Insertion also tries every position right after a stop already out there: no walk (the player is there
-- anyway), work = the uses plus the cooldown waits the next leg does not cover. Otherwise the step's own spot, waiting
-- out every cooldown there. stop.along = {usesLeft, cooldown, uiMap, continent, worldX, worldY, yards}
local ALONG_CAST = 3   -- seconds per use (cast, loot / drop animation)
function R.AlongStop(s, id, st)
	local a = st[15]
	local _, _, o = NQ.ObjProgress(id, st[10])
	local left = max(1, a[1] - (o and o.have or 0))
	s.along = { left, a[2], a[3], a[4], a[5], a[6], a[7] }
	s[4] = s[4] - st[8] + left * ALONG_CAST + (left - 1) * a[2]   -- at the spot: every use, every wait
	return s
end
-- is world point p out in the stop's area (the zone, away from the town)?
function R.AlongIn(a, p)
	if not p or p[1] ~= a[4] or (p[4] and p[4] ~= a[3]) then return false end
	return sqrt((p[2] - a[5]) ^ 2 + (p[3] - a[6]) ^ 2) >= a[7]
end
-- work when done from a stop already in the area, with `leg` seconds of travel after it (cooldowns run meanwhile)
function R.AlongWork(a, leg)
	return a[1] * ALONG_CAST + max(0, (a[1] - 1) * a[2] - (leg or 0))
end

-- Kill time by monster level (R.X.killLvl, on; the simulated world: Sim.KILL_LVL). The quest data charges every kill a flat
-- 30 s whatever the monster's level. Here a kill is: a fixed part (find, walk to and loot the next monster), the fight,
-- and the rest it costs afterwards. The fight scales with the monster's health against a same-level monster's (a
-- character's damage keeps pace with same-level health: same-level kills take about as long at every level), the rest
-- also with the damage it deals. Health and damage per level: normal warrior-type creatures, server emulator tables
-- (creature_classlevelstats basehp0 / damage_base). Above the character's level, misses and glancing blows add about
-- 5% a level. At the same level 8 + 16 + 6 = 30 s, as the data charges; 12 below at 28 about 16 s; level 2 at 28: 9 s.
R.MOB_HP = { 42, 55, 71, 86, 102, 120, 137, 156, 176, 198, 222, 247, 273, 300, 328, 356, 386, 417, 449, 484, 521, 562, 605, 651, 699, 750, 800, 853, 905, 955, 1006, 1057, 1110, 1163, 1220, 1277, 1336, 1395, 1459, 1524, 1585, 1651, 1716, 1782, 1848, 1919, 1990, 2062, 2138, 2215, 2292, 2371, 2453, 2533, 2614, 2699, 2784, 2871, 2961, 3052, 3144, 3237, 3331 }
R.MOB_DMG = { 0.13, 0.29, 0.55, 0.94, 1.37, 2.07, 2.77, 3.2, 3.7, 4.11, 4.7, 5.46, 5.94, 6.59, 7.2, 7.67, 8.22, 8.55, 8.94, 9.68, 9.97, 10.42, 10.81, 11.24, 11.75, 12.05, 12.62, 12.8, 13.34, 13.93, 14.2, 14.7, 14.99, 15.49, 15.86, 16.3, 16.8, 17.19, 17.73, 18.3, 19.2, 20.34, 21.71, 23.59, 24.68, 25.17, 25.71, 26.21, 27.0, 27.59, 28.13, 28.88, 29.44, 30.05, 30.72, 31.24, 31.95, 32.6, 33.2, 33.96, 34.57, 35.24, 35.78 }
R.KILL_OVER, R.KILL_FIGHT, R.KILL_REST = 8, 16, 6
function R.KillSeconds(L, ml)
	L, ml = min(63, max(1, floor(L))), min(63, max(1, floor(ml)))
	local h, d = R.MOB_HP[ml] / R.MOB_HP[L], R.MOB_DMG[ml] / R.MOB_DMG[L]
	local miss = ml > L and 1 + 0.05 * (ml - L) or 1
	return R.KILL_OVER + R.KILL_FIGHT * h * miss + R.KILL_REST * h * d * miss
end
-- seconds the quest's kills take by level minus what the data charges for them (negative: easy monsters)
function R.KillDelta(q, L)
	local d = 0
	for _, k in ipairs(q[F.KILLS] or {}) do d = d + k[1] * (R.KillSeconds(L, k[2]) - 30) end
	return d
end

local function objStops(id, q, ref, out)
	local objs = q[F.OBJ] or {}
	local per = (q[F.WORK] or 60) / max(1, #objs)
	-- the kill-time correction, shared by the objectives that fight (by their work), else by all but purchases
	local kd, kw, hostileOnly = R.KillDelta(q, R.planLevel or (NQ.state and NQ.state.level) or 1), 0, false
	for _, p in ipairs(objs) do if p[14] == 1 then hostileOnly = true; break end end
	for _, p in ipairs(objs) do
		if not (p[8] and p[8] > 0) and (p[14] == 1 or not hostileOnly) then kw = kw + (p[7] or per) end
	end
	local buys, order = {}, {}
	-- items the Auction House sells too (F.AHALT): their objective's farm stop carries a buy stop as its alternative
	-- (stop.ah), insertStops keeps whichever costs the route less. Not with the setting (or its 'only items that can't
	-- be obtained easily') off/on, nor once the player
	-- skipped that buy (R.ahSkip, this session's plans only)
	local ahAlt
	if NQ.db.buyAuction ~= false and not NQ.db.buyAuctionHardOnly and type(q[F.AHALT]) == "table" then
		for _, a in ipairs(q[F.AHALT]) do
			if not R.ahSkip[id .. ":" .. a[2]] then ahAlt = ahAlt or {}; ahAlt[a[1]:lower()] = a end
		end
	end
	-- hand-written sub-steps (Data/Notes.lua): one stop each, in order, instead of the objectives they replace
	local note, replaced = NQ.Notes[id], {}
	if note then
		for _, name in ipairs(note.replaces) do replaced[name:lower()] = true end
		local later = false
		for k = #note.steps, 1, -1 do   -- a later step done means the earlier ones are too (the mouthpiece is used up)
			local st = note.steps[k]
			if R.NoteBuff(id, k) then   -- an aura step is never remembered as done: it holds only while the aura does
			elseif later or R.NoteStepDone(id, k, st) then later = true; NQ.char.noteDone[id .. ":" .. k] = true end
		end
		for k, st in ipairs(note.steps) do
			if not NQ.char.noteDone[id .. ":" .. k] and not (R.NoteBuff(id, k) and R.NoteStepDone(id, k, st)) then
				local p = { st[2], st[3], st[4], st[5], st[6], st[7], st[8], 0, 0, "", "", st[10] }
				local tp, work = viaStop(id, p, st[8], nil, "#" .. k)
				local s = { "obj", id, tp, work, p, note = k }
				if type(st[15]) == "table" then R.AlongStop(s, id, st) end
				out[#out + 1] = s
			end
		end
	end
	for _, p in ipairs(objs) do
		if note and replaced[(p[12] or ""):lower()] then p = nil end
		if p then
		local item = p[8]
		if item and item > 0 then
			if not NQ.HaveFor(q, item, (R.ItemNeed(id, item, p[9] or 1))) and placed(p) then   -- (shared: see R.ItemNeed)
				if not buys[item] then buys[item] = {}; order[#order + 1] = item end
				table.insert(buys[item], p)
			end
		else
			-- in the log already: skip objectives the client says are finished, shorten partly done ones
			local finished, frac = NQ.ObjProgress(id, p[12])
			if finished ~= nil then   -- an item other quests in the log want too: done by the bags' share (R.ItemNeed)
				local sf, sfrac = R.SharedObj(id, q, p[12])
				if sf ~= nil then finished, frac = sf, sfrac end
			end
			local alt = ahAlt and ahAlt[(p[12] or ""):lower()]
			if not finished and type(q[F.AHALT]) == "table" then   -- (bought or farmed before the accept: in the bags)
				for _, a in ipairs(q[F.AHALT]) do
					if a[1]:lower() == (p[12] or ""):lower() and NQ.HaveItem(a[2], (R.ItemNeed(id, a[2], a[3]))) then finished = true end
				end
			end
			if not finished then
				-- elite/group objectives (waves, an elite boss, finding help) take far longer than the kill count says
				local slow = HasBit(q[F.FLAGS], FLAG.eliteTarget) and 3 or 1
				local left = slow * (1 - (frac or 0))
				local w0 = (p[7] or per) * left
				local share = (kw > 0 and (p[14] == 1 or not hostileOnly)) and kd * (p[7] or per) / kw * left or 0
				local flat, lvl = max(15, w0), max(15, w0 + share)
				local tp, work = viaStop(id, p, R.X.killLvl and lvl or flat, nil, p[12] or "")
				-- kfix: kill time by level minus flat; kon: the planner charged it (the simulator swaps in its world's)
				local s = { "obj", id, tp, work, p, kfix = lvl - flat, kon = R.X.killLvl and true or false }
				if alt then
					s.ah = { "buy", id, W(alt[5][1]), 30, alt[5][1], alts = alt[5], ahKills = alt[4], farmWork = work }
				end
				out[#out + 1] = s
			end
		end
		end
	end
	for _, item in ipairs(order) do
		local alts = buys[item]
		out[#out + 1] = { "buy", id, W(alts[1]), 30, alts[1], alts = alts }
	end
	local rp = R.RepPlan(q, R.curLevel or NQ.state.level or 1, R.curAbove)
	if rp and rp.kills > 0 then
		local p = rp.point
		out[#out + 1] = { "obj", id, W(p), rp.seconds, { p[1], p[2], p[3], p[4], p[5], p[6], rp.seconds, 0, 0, "", "", "" },
			rep = { rp.faction, rp.target, rp.mob, rp.kills, rp.perKill }, repML = rp.ml }
	end
	return out
end

R.progress = nil   -- {text, fraction} while planning, for the window
R.dropped = nil    -- quests in the log the plan leaves out (not worth doing now)

local NEAR_K = 6   -- insertion is tried next to the K route stops nearest the new stop (and at the ends)

-- insertion positions worth trying for travel point tp in route r from index lo: next to the K nearest stops on the
-- same continent (straight line), plus lo and the end. Keeps long plans (hundreds of stops) fast.
-- top: the last position allowed (a buy stop: up to its quest's turn-in); the nearest stops are looked for below it
local function nearPositions(r, tp, lo, top)
	local n = #r
	local e = top and min(top, n + 1) or n + 1
	if e - 1 - lo < 2 * NEAR_K + 2 then
		local all = {}
		for i = lo, e do all[#all + 1] = i end
		return all
	end
	local bestI, bestD = {}, {}
	local c, x, y = tp[1], tp[2], tp[3]
	for i = max(lo - 1, 1), e - 1 do
		local p = r[i][3]
		if p[1] == c then
			local dx, dy = p[2] - x, p[3] - y
			local d = dx * dx + dy * dy
			if #bestI < NEAR_K or d < bestD[#bestD] then
				local k = #bestI + 1
				if k > NEAR_K then k = NEAR_K end
				bestI[k], bestD[k] = i, d
				while k > 1 and bestD[k] < bestD[k - 1] do
					bestI[k], bestI[k - 1] = bestI[k - 1], bestI[k]
					bestD[k], bestD[k - 1] = bestD[k - 1], bestD[k]
					k = k - 1
				end
			end
		end
	end
	local seen, out = {}, {}
	local function add(i) if i >= lo and i <= e and not seen[i] then seen[i] = true; out[#out + 1] = i end end
	add(lo); add(e)
	for _, i in ipairs(bestI) do add(i); add(i + 1) end
	return out
end

-- Shared kills: two quests that want the same monsters at the same camp. Killing for one counts for the other when
-- both are in the log, so an objective stop placed right after a matching stop of another quest (accepted before it)
-- only costs the extra work. That stop is "glued" to the one before it: nothing is inserted between them and the
-- tidy pass leaves both in place, so the discount stays true.
local SHARE_SECONDS = 60     -- the two stops are at most this far apart (travel seconds)
local SHARE_MIN = 0.25       -- a glued stop still costs at least this share of its own work (extra drops, looting)
local nameSets = {}
local function huntNames(st)
	local s
	if st.dropFarm then   -- an accept that loots its starting item: its droppers (F.SDROP), shared like an objective's
		local q = NQ.Q[st[2]]
		local d = q and q[F.SDROP]
		s = d and d ~= 0 and d[5] ~= 1 and d[4]   -- a friendly giver (d[5] = 1) is no hunt
	else
		if st[1] ~= "obj" or st.note or st.rep then return nil end
		local p = st[5]
		s = p and p[14] == 1 and p[13]
	end
	if not s or s == "" then return nil end
	local set = nameSets[s]
	if not set then
		set = {}
		for n in s:gmatch("[^;]+") do set[n] = true end
		nameSets[s] = set
	end
	return set
end
local function sameHunt(a, b)
	for n in pairs(a) do if b[n] then return true end end
	return false
end
-- seconds a stop costs at position i of r: its own work, or only the extra work when it doubles up with r[i - 1]
-- (needs the quest picked up before that stop: index accAt, 0 when it is already in the log)
local function sharedWork(r, i, sp, tp, names, accAt)
	local ps = names and i > accAt + 1 and r[i - 1]
	if not ps or ps[2] == sp[2] then return sp[4] end
	local pn = huntNames(ps)
	if not pn or not sameHunt(names, pn) or NQ.Travel.Seconds(ps[3], tp) > SHARE_SECONDS then return sp[4] end
	local w = max(15, SHARE_MIN * sp[4], sp[4] - (ps.full or ps[4]))
	if w >= sp[4] then return sp[4] end
	return w, true
end
R.SharedWork = sharedWork
R.HuntNames = huntNames

-- quest id -> share of its kill XP already earned by the stop its glued stops double up with (counted once)
local function sharedKillShare(route)
	local work, saved, out = {}, {}, {}
	for _, st in ipairs(route) do
		if st[1] == "obj" then
			local full = st.full or st[4]
			work[st[2]] = (work[st[2]] or 0) + full
			if st.glued then saved[st[2]] = (saved[st[2]] or 0) + full - st[4] end
		end
	end
	for id, s in pairs(saved) do out[id] = s / max(work[id], 1) end
	return out
end
R.SharedKillShare = sharedKillShare

-- recheck every shared-kill pair after stops were removed or reordered (a seeded plan): a stop keeps its discount
-- only while the stop before it still hunts the same monsters and its own quest is picked up before that
local function copyStop(s)
	local c = {}
	for k, v in pairs(s) do c[k] = v end
	return c
end
function R.Reglue(route, log)
	local out, acc = {}, {}
	for _, s0 in ipairs(route) do
		local s = s0
		if s.glued then s = copyStop(s0); s[4], s.full, s.glued = s0.full, nil, nil end
		if s[1] == "accept" then acc[s[2]] = #out + 1 end
		local q = NQ.Q[s[2]]
		local names = q and not R.DungeonOf(q) and huntNames(s)
		if names then
			-- (a drop farm needs nothing in the log: its kills loot the item whoever asks for them)
			local w, g = sharedWork(out, #out + 1, s, s[3], names, (s.dropFarm or log[s[2]]) and 0 or acc[s[2]] or #out + 1)
			if g then local c = copyStop(s); c[4], c.full, c.glued = w, s[4], true; s = c end
		end
		out[#out + 1] = s
	end
	return out
end

-- Escorts (and events that keep you busy from the moment you accept: a defense, a timed fight): once accepted,
-- nothing else is slotted in until the escort is done. Its objective stops are chained: each goes right after the
-- quest's stop before it (the accept; the front of the route when it is already in the log). Only an objective stop
-- of another quest that hunts monsters right on the escort's path (within ESCORT_ALONG yards of it: they attack the
-- escort, or stand on the road) may go in between - killing them is part of walking the escort.
local ESCORT_ALONG = 45
-- Timed quests (Notes 'timer': the limit in seconds; the questdb's timed flag: a limit we do not know, 0): the timer
-- runs from the accept, so the quest's objective and turn-in stops are chained right after it like an escort's (the
-- front of the route when it is already in the log) and nothing is slotted in between, not even monsters along the
-- way. A placement whose accept-to-turn-in time is over TIMED_SPARE of a known limit is refused.
R.TIMED_SPARE = 0.75
function R.TimeLimit(id, q)
	local n = NQ.Notes[id]
	if n and n.timer then return n.timer end
	q = q or NQ.Q[id]
	if q and HasBit(q[F.FLAGS], FLAG.timed) then return 0 end
	return nil
end
function R.IsEscort(id, q)
	q = q or NQ.Q[id]
	return q and HasBit(q[F.FLAGS], FLAG.escort) and not R.DungeonOf(q) or false
end
-- squared distance from world point (c, x, y) to a path of world points (huge on another continent)
local function offPath2(path, c, x, y)
	local best = huge
	for i = 1, #path do
		local a, b = path[i], path[i + 1] or path[i]
		if a[1] == c and b[1] == c then
			local dx, dy = b[2] - a[2], b[3] - a[3]
			local len2 = dx * dx + dy * dy
			local t = len2 > 0 and max(0, min(1, ((x - a[2]) * dx + (y - a[3]) * dy) / len2)) or 0
			local ex, ey = a[2] + t * dx - x, a[3] + t * dy - y
			best = min(best, ex * ex + ey * ey)
		end
	end
	return best
end
R.OffPath2 = offPath2
-- may stop sp (travel point tp) go right before chained stop c (another quest's escort leg)?
local function alongEscort(sp, tp, c)
	if not c.epath or sp[2] == c[2] or sp[1] ~= "obj" or not huntNames(sp) or not tp then return false end
	return offPath2(c.epath, tp[1], tp[2], tp[3]) <= ESCORT_ALONG * ESCORT_ALONG
end
R.AlongEscort = alongEscort

-- cheapest insertion of a quest's stops into a route copy, keeping their order (accept < objectives < turn-in) and
-- starting no earlier than index lo0. Returns the new route, the added seconds, the index of the first and of the
-- last inserted stop; nil if a stop cannot be placed.
-- route index from which the plan being built is projected at level 40+ (mounted travel); set by PlanWindow's scan.
-- Indices shift as stops go in, so it is a close estimate until the next scan.
local mountAt = huge

-- One Auction House trip: every Auction House buy of a plan is made in one visit, at one city's house. The buys stand
-- next to each other in the route (st.ahBuy; nothing is slotted in between, the tidy pass leaves them) at the place and
-- city that cost the least travel, before the first turn-in that needs one of the items. Shops are not part of it.
-- Off with R.X.ahLate (buys in order with the objectives).
function R.IsAhBuy(st)
	local p = st[1] == "buy" and st[5]
	return p and type(p[10]) == "string" and p[10]:find("Auction House$") ~= nil or false
end
-- would a stop put at index i split the trip?
function R.InTrip(r, i) return i > 1 and r[i] and r[i].ahBuy and r[i - 1].ahBuy or false end
-- how many visits the route's Auction House buys take
function R.AhTrips(route)
	local n, prev = 0, nil
	for _, st in ipairs(route) do
		local at = R.IsAhBuy(st) and st[5][10] or nil
		if at and at ~= prev then n = n + 1 end
		prev = at
	end
	return n
end
-- route with its Auction House buys, and the new ones (allowed up to route index `up`), as one trip. Returns the route
-- and the seconds it adds; nil when there is no place for it (an escort or timed quest under way holds the front of
-- the route, or no city sells them all)
function R.GroupBuys(route, pos, new, up)
	local S, spd = NQ.Travel.Seconds, NQ.Travel.SpeedAt
	local group, base, cur = {}, {}, {}
	local old, top, before = 0, nil, nil   -- top: the last base index the trip may go at
	local turnAt, runs = {}, {}
	for i, st in ipairs(route) do
		if up and i == up then top = #base + 1 end
		if R.IsAhBuy(st) then
			group[#group + 1] = st; cur[#group] = #base + 1
			before = before or (i > 1 and route[i - 1][3] or pos)   -- (the stop the visit starts from)
			local nxt = route[i + 1]
			local v = i >= mountAt and spd(NQ.Travel.MOUNT_LEVEL) or nil
			old = old + S(i > 1 and route[i - 1][3] or pos, st[3], v) + st[4]
			if not (nxt and R.IsAhBuy(nxt)) then
				if nxt then old = old + S(st[3], nxt[3], v) - S(before, nxt[3], v) end
				before = nil
			end
		else
			base[#base + 1] = st
			if st[1] == "turnin" then turnAt[st[2]] = turnAt[st[2]] or #base
			elseif st[1] == "dungeon" then runs[#runs + 1] = #base end
		end
	end
	top = top or #base + 1
	for k, st in ipairs(group) do
		local lim, q = turnAt[st[2]], NQ.Q[st[2]]
		if not lim or (q and R.DungeonOf(q)) then   -- a dungeon quest's: in hand before its run
			local run = cur[k]
			for _, i in ipairs(runs) do if i >= cur[k] then run = i; break end end
			lim = min(lim or huge, run)
		end
		top = min(top, lim)
	end
	for _, st in ipairs(new or {}) do group[#group + 1] = st end
	if #group == 0 then return route, 0 end
	local function altsOf(st) return st.ahAlts or st.alts or { st[5] } end
	local function altAt(st, label)
		for _, p in ipairs(altsOf(st)) do if p[10] == label and placed(p) then return p end end
	end
	local work = 0
	for _, st in ipairs(group) do work = work + st[4] end
	local bestI, bestC, bestLabel
	for _, p in ipairs(altsOf(group[1])) do
		local all = placed(p)
		for _, st in ipairs(group) do if not altAt(st, p[10]) then all = false; break end end
		if all then
			local tp = W(p)
			local function look(i)
				if i > top or (base[i] and (base[i].glued or base[i].chain)) then return end
				local prev, nxt = i > 1 and base[i - 1][3] or pos, base[i] and base[i][3]
				local v = i >= mountAt and spd(NQ.Travel.MOUNT_LEVEL) or nil
				local c = S(prev, tp, v) + work + (nxt and (S(tp, nxt, v) - S(prev, nxt, v)) or 0)
				tick()
				if not bestC or c < bestC then bestI, bestC, bestLabel = i, c, p[10] end
			end
			for _, i in ipairs(nearPositions(base, tp, 1, top)) do look(i) end
			if not bestI then for i = 1, top do look(i) end end
		end
	end
	if not bestI or bestC >= huge then return nil end
	local out = {}
	for i = 1, #base + 1 do
		if i == bestI then
			for _, st in ipairs(group) do
				local c, p = copyStop(st), altAt(st, bestLabel)
				c.ahAlts, c.alts = altsOf(st), nil
				c[3], c[5], c.ahBuy = W(p), p, true
				out[#out + 1] = c
			end
		end
		out[#out + 1] = base[i]
	end
	return out, bestC - old
end
-- the route's own buys as one trip (unchanged when there is no place for it)
function R.OneTrip(route, pos)
	if R.X.ahLate then return route end
	return R.GroupBuys(route, pos) or route
end

local insertBuys
local function insertStops(route, stops, pos, lo0, hi0, keepBuys)
	-- farm or buy at the Auction House (stop.ah): both are tried, the cheaper kept. Farming earns the kills' XP, counted
	-- as the seconds grinding would take for it at the plan's level
	for k, sp in ipairs(stops) do
		if sp.ah then
			local farm, buy = {}, {}
			for j, o in ipairs(stops) do
				if j == k then
					local f = {}
					for kk, v in pairs(o) do f[kk] = v end
					f.ah = nil
					farm[j], buy[j] = f, o.ah
				else farm[j], buy[j] = o, o end
			end
			local r1, a1, f1, l1 = insertStops(route, farm, pos, lo0, hi0, keepBuys)
			local r2, a2, f2, l2 = insertStops(route, buy, pos, lo0, hi0, keepBuys)
			if not r1 then return r2, a2, f2, l2 end
			if not r2 then return r1, a1, f1, l1 end
			local L, xp = R.planLevel or (NQ.state and NQ.state.level) or 1, 0
			for _, kk in ipairs(sp.ah.ahKills or {}) do xp = xp + kk[1] * NQ.MobXP(floor(L), kk[2]) end
			if a2 < a1 - xp / max(R.GrindRate(L), 1e-6) then return r2, a2, f2, l2 end
			return r1, a1, f1, l1
		end
	end
	-- buy stops are not tied to the accept: they go in after the quest's other stops, anywhere from lo0 up to its
	-- turn-in (insertBuys). Off: R.X.ahLate (in order with the objectives, after the accept, as before)
	if not keepBuys and not R.X.ahLate then
		local rest, buys = {}, nil
		for _, sp in ipairs(stops) do
			if sp[1] == "buy" then buys = buys or {}; buys[#buys + 1] = sp else rest[#rest + 1] = sp end
		end
		if buys then return insertBuys(route, rest, buys, pos, lo0, hi0) end
	end
	local Seconds = NQ.Travel.Seconds
	local spd = NQ.Travel.SpeedAt
	local r = {}
	for k = 1, #route do r[k] = route[k] end
	local lo, add, first, hi = lo0 or 1, 0, nil, hi0
	local accAt = 0
	for _, sp in ipairs(stops) do
		local bestI, bestC, bestP, bestW
		local sq = NQ.Q[sp[2]]
		local names = not sp.alts and not (sq and R.DungeonOf(sq)) and huntNames(sp)
		for _, op in ipairs(sp.alts or { sp[5] or false }) do
			local tp = op and W(op) or sp[3]
			if tp and tp[1] and tp[1] >= 0 then
				-- an escort leg goes right after the quest's stop before it (the accept; the front when in the log)
				for _, i in ipairs(sp.chain and { lo } or nearPositions(r, tp, lo, sp.alts and hi)) do
					-- stops that must precede a dungeon run stay before it; a glued pair is never split; nothing goes
					-- into an escort but monsters right on its path
					if not (hi and i > hi) and not (r[i] and r[i].glued) and not R.InTrip(r, i)
						and not (r[i] and r[i].chain and not alongEscort(sp, tp, r[i])) then
						local prev = i > 1 and r[i - 1][3] or pos
						local nxt = r[i] and r[i][3]
						local w, glued = sharedWork(r, i, sp, tp, names, accAt)
						local v = i >= mountAt and spd(NQ.Travel.MOUNT_LEVEL) or nil
						local c = Seconds(prev, tp, v) + w + (nxt and (Seconds(tp, nxt, v) - Seconds(prev, nxt, v)) or 0)
						tick()
						if not bestC or c < bestC then bestI, bestC, bestP, bestW = i, c, op, glued and w end
					end
				end
			end
		end
		-- done along the way: right after any stop already out in the area, no walk; only the uses and the cooldown
		-- waits the next leg does not cover
		local alongAt
		if sp.along then
			for i = lo, #r + 1 do
				if not (hi and i > hi) and not (r[i] and (r[i].glued or r[i].chain)) and not R.InTrip(r, i) then
					local prev = i > 1 and r[i - 1][3] or pos
					if R.AlongIn(sp.along, prev) then
						local nxt = r[i] and r[i][3]
						local v = i >= mountAt and spd(NQ.Travel.MOUNT_LEVEL) or nil
						local c = R.AlongWork(sp.along, nxt and Seconds(prev, nxt, v) or 0)
						tick()
						if not bestC or c < bestC then bestI, bestC, bestP, bestW, alongAt = i, c, nil, nil, prev end
					end
				end
			end
		end
		if not bestI or bestC >= huge then return nil end
		local st = sp
		if sp.alts then st = { sp[1], sp[2], W(bestP), sp[4], bestP, ahKills = sp.ahKills, farmWork = sp.farmWork } end
		if alongAt then
			st = {}
			for k, v in pairs(sp) do st[k] = v end
			st[3], st[4], st.alongAt = alongAt, bestC, true   -- where the player already is; shown as the pinned line only
		end
		if bestW then
			st = {}
			for k, v in pairs(sp) do st[k] = v end
			st[4], st.full, st.glued = bestW, sp[4], true
		end
		if sp.note then st.note = sp.note end
		if sp.chain then st.chain, st.epath = true, sp.epath end
		if sp.byItem then st.byItem = sp.byItem end
		if sp.dropFarm then st.dropFarm = sp.dropFarm end
		if sp.rep then st.rep, st.repML = sp.rep, sp.repML end
		if sp[1] == "accept" then accAt = bestI end
		table.insert(r, bestI, st); lo = bestI + 1; add = add + bestC
		if hi then hi = hi + 1 end
		first = first or bestI
	end
	return r, add, first, lo - 1
end
-- a quest's buy stops (Auction House / vendor) after its other stops: each wherever it costs least from lo0 on, before
-- the accept too (shopping on a city visit the plan makes anyway), up to right before its turn-in. With no turn-in in
-- this call (a dungeon quest's pickups), no later than right after the last stop placed (or hi0). Auction House buys
-- join the plan's one trip (R.GroupBuys), which moves with them: the seconds added are the whole trip's. Returns as
-- insertStops; first = the first non-buy stop (where the quest is picked up), last = the last stop placed.
function insertBuys(route, rest, buys, pos, lo0, hi0)
	local r, add, first, last = route, 0, nil, (lo0 or 1) - 1
	if #rest > 0 then
		r, add, first, last = insertStops(route, rest, pos, lo0, hi0, true)
		if not r then return nil end
	end
	local function upTo(sp)
		local up = hi0 or #r + 1
		if first then up = min(up, last + 1) end
		for i = first or last + 1, last do
			if r[i][1] == "turnin" and r[i][2] == sp[2] then up = i; break end
		end
		return up
	end
	local shop, ah = {}, {}
	for _, sp in ipairs(buys) do
		if R.IsAhBuy(sp) then ah[#ah + 1] = sp else shop[#shop + 1] = sp end
	end
	if #ah > 0 then
		local r2, a2 = R.GroupBuys(r, pos, ah, upTo(ah[1]))
		if r2 then   -- (the trip may have moved: the indices of the quest's stops and of hi0 again)
			local s1, s2, hiSt = first and r[first], first and r[last], hi0 and r[hi0]
			local i1, i2, trip, hi2 = nil, nil, 0, hi0 and #r2 + 1
			for i, st in ipairs(r2) do
				if s1 and st == s1 then i1 = i end
				if s2 and st == s2 then i2 = i end
				if hiSt and st == hiSt then hi2 = i end
				if st.ahBuy then trip = i end
			end
			first, last = i1, max(i2 or (lo0 or 1) - 1, trip)
			r, add, hi0 = r2, add + a2, hi2
		else shop = buys end
	end
	for _, sp in ipairs(shop) do
		local up = upTo(sp)
		local r2, a2, at = insertStops(r, { sp }, pos, lo0, up, true)
		if not r2 then return nil end
		if first and at <= first then first = first + 1 end
		if at <= last then last = last + 1 else last = at end
		if hi0 then hi0 = hi0 + 1 end
		r, add = r2, add + a2
	end
	return r, add, first, last
end
R.InsertStops = insertStops

-- walking in and out past dangerous monsters: extra seconds at level L. Only the monsters that block the quest's
-- walk count (F.PATH, tools/build_questdb.py path_mobs: on the line giver -> objectives -> turn-in or at an
-- objective spot, and in a camp or dense field - a lone monster off to the side is walked around). A normal monster
-- above the player's monster levels ("above" setting) costs more the higher it is: base x k(k+1)/2 seconds for k
-- levels over (1, 3, 6, 10, 15 x base): a little over is a detour, far over means pulls, dazes and corpse runs.
-- Elites from 3 below us up cost their seconds each. Capped per quest.
-- db.avoidDanger: 0 off, 1 light (2 s base / 15 s elite, 8 min), 2 medium (3 s / 20 s, 12 min), 3 strong (5 s / 30 s, 20 min)
local DANGER_LEVELS = { { 2, 15, 480 }, { 3, 20, 720 }, { 5, 30, 1200 } }
function R.Danger(q, L)
	local lvlSetting = tonumber(NQ.db.avoidDanger) or 0
	local d = DANGER_LEVELS[lvlSetting]
	if not d then return 0 end
	local t, lv = 0, floor(L)
	local top = lv + min(R.curAbove or NQ.db.above or 0, NQ.db.above or 0)   -- (the top monster level is a hard wall)
	local path = q[F.PATH]
	for _, g in ipairs((path and path ~= 0) and path or {}) do -- {npcId, level, elite, count}
		if g[3] == 1 then
			if g[2] >= lv - 3 then t = t + d[2] * g[4] end
		elseif g[2] > top then
			local k = g[2] - top
			t = t + d[1] * k * (k + 1) / 2 * g[4]
		end
	end
	return min(t, d[3])
end

-- monsters within the player's monster levels that block the quest's walk (F.PATH): you kill them on the way.
-- R.PathXP is their XP. Choosing quests counts it strongly (R.PATH_SHARE, try: added to a pick's value); the projected
-- XP and level count only a small share (R.PATH_REAL: scan, R.Play, the guide simulation), so the plan never thinks
-- we are higher than we will be when fewer of them get killed. Monsters some other planned quest needs (exclude:
-- npc id -> true) are left out of the choice: their kills help that quest along instead (R.PathOverlap).
R.PATH_KILLS = 12      -- at most this many on one quest's walk
R.PATH_SHARE = 0.75    -- share of their XP choosing quests counts (0: off)
R.PATH_REAL = 0.25     -- share counted as earned in the projected XP and level (0: none)
function R.PathXP(q, L, exclude)
	local lv = floor(L)
	local top, low = lv + min(R.curAbove or NQ.db.above or 0, NQ.db.above or 0), lv - (NQ.db.below or 8)
	local left, xp = R.PATH_KILLS, 0
	local path = q[F.PATH]
	for _, g in ipairs((path and path ~= 0) and path or {}) do   -- (most first)
		if left <= 0 then break end
		if g[3] ~= 1 and g[2] <= top and g[2] >= low and not (exclude and exclude[g[1]]) then
			local n = min(left, g[4])
			xp = xp + n * NQ.MobXP(lv, g[2]); left = left - n
		end
	end
	return xp
end
function R.PathBonus(q, L, exclude) return R.PATH_SHARE > 0 and R.PathXP(q, L, exclude) * R.PATH_SHARE or 0 end
function R.PathReal(q, L) return R.PATH_REAL > 0 and R.PathXP(q, L) * R.PATH_REAL or 0 end

-- kills on one quest's walk that another planned quest needs (its F.TARGETS): seconds of that quest's hunting saved
-- ({npcId, level, count} groups of a's walk that b counts). Steers the choice only, like R.PathBonus.
function R.PathOverlap(a, b, L)
	local ta, pb = b[F.TARGETS], a[F.PATH]
	if not ta or ta == 0 or not pb or pb == 0 then return 0 end
	local need = 0
	for _, k in ipairs(b[F.KILLS] or {}) do need = need + k[1] end
	local lv = floor(L)
	local top = lv + min(R.curAbove or NQ.db.above or 0, NQ.db.above or 0)
	local secs = 0
	for _, g in ipairs(pb) do
		if need <= 0 then break end
		if g[3] ~= 1 and g[2] <= top then
			for _, t in ipairs(ta) do
				if t == g[1] then
					local n = min(need, g[4])
					secs = secs + n * R.KillSeconds(lv, g[2]); need = need - n
					break
				end
			end
		end
	end
	return secs
end
R.planLevel = 1

-- a dungeon quest with objectives done outside with an item looted in the run (note afterRun: Rot and Regret's vial
-- from Maraudon puts out the burning tree): the run is done once its in-dungeon objectives are (the quest log says so)
function R.RunDone(id)
	local n = NQ.Notes[id]
	if not (n and n.afterRun and n.runObjs and NQ.state and NQ.state.log and NQ.state.log[id]) then return false end
	for _, nm in ipairs(n.runObjs) do
		if not NQ.ObjProgress(id, nm) then return false end
	end
	return true
end

local function questStops(id, q, inLog, logDone, pos)
	local s = {}
	local did = R.DungeonOf(q)
	if not inLog and R.DropFarm(q) then
		-- loot the item where its monsters live, then use it from the bags
		local tp, work = viaStop(id, q[F.S], q[F.SDROP][1], "accept")
		s[1] = { "accept", id, tp, work, dropFarm = q[F.SITEM] }
	elseif not inLog and (q[F.SITEM] or 0) > 0 and pos and not R.DropInside(q) then
		s[1] = { "accept", id, pos, 5, byItem = q[F.SITEM] }   -- use the item from the bags: no walk to a giver
	elseif not inLog and not (did and q[F.SIN] == 1) then
		local tp, work = viaStop(id, q[F.S], 5, "accept")   -- the giver inside a cave: walk in through its waypoints
		s[1] = { "accept", id, tp, work }
	end
	if not logDone or R.DoneOnAccept(id) then objStops(id, q, W(q[F.S]), s) end   -- (its sub-steps: until reached)
	if s[1] and s[1][1] == "accept" and R.AcceptLast(id) then   -- offered once the objectives are done: accept after them
		table.insert(s, table.remove(s, 1))
	end
	-- objectives done with an item from the run go after it (insertQuest), until the run is done
	local aft = did and NQ.Notes[id] and NQ.Notes[id].afterRun
	if aft and not R.RunDone(id) then
		local names = {}
		for _, nm in ipairs(aft) do names[nm:lower()] = true end
		for _, st in ipairs(s) do
			if st[1] == "obj" and names[((st[5] and st[5][12]) or ""):lower()] then st.afterRun = true end
		end
	end
	-- picked up inside a checked dungeon with objectives outside (The Love Potion: Mistress Nagmara in the Grim
	-- Guzzler hands over the vial, the veins and the water are far away): taken in one run (an accept stop right
	-- after it, insertQuest), its objectives done after it, handed in on a later run
	if did and not inLog and q[F.SIN] == 1 and R.MustRun(did) and NQ.W.dungeons[did] then
		local outside = false
		for _, st in ipairs(s) do if st[1] == "obj" and not st.afterRun then outside = true end end
		if outside then table.insert(s, 1, { "accept", id, W(NQ.W.dungeons[did][6]), 0, inRun = did }) end
	end
	-- escort: chain its objective stops (all of them, or the ones the note's 'escort' names) to the stop before
	if not logDone and R.IsEscort(id, q) then
		local n = NQ.Notes[id]
		local names
		if n and type(n.escort) == "table" then names = {}; for _, nm in ipairs(n.escort) do names[nm] = true end end
		local prev = (not inLog) and s[1] and W(q[F.S]) or nil
		for _, st in ipairs(s) do
			if st[1] == "obj" and not st.rep and not st.alongAt then
				local nm = st[5] and st[5][12] or ""
				if not names or names[nm] then
					st.chain = true
					local op = W(st[5]) or st[3]
					local path = {}
					if prev then path[1] = { prev[1], prev[2], prev[3] } end
					for _, e in ipairs(n and n.escortPath or {}) do path[#path + 1] = e end
					if op then path[#path + 1] = { op[1], op[2], op[3] } end
					st.epath = path
					prev = op or prev
				end
			end
		end
	end
	if not (did and q[F.EIN] == 1) then
		local tp, work = viaStop(id, q[F.E], 5, "turnin")
		s[#s + 1] = { "turnin", id, tp, work }
	end
	if R.TimeLimit(id, q) then   -- timed: everything after the accept follows it at once (epath-less: no hunting in between)
		for _, st in ipairs(s) do if st[1] ~= "accept" and st[1] ~= "buy" then st.chain, st.epath = true, nil end end
	end
	local danger = (not did) and R.Danger(q, R.planLevel) or 0
	if danger > 0 and s[1] then
		local first = {}
		for k, v in pairs(s[1]) do first[k] = v end
		first[4] = first[4] + danger   -- charged at the first stop of the quest
		first.danger = danger          -- R.Play counts only DANGER_REAL of it as time (the rest steers choices)
		s[1] = first
	end
	return s
end

local function runAt(route, did)
	for i, st in ipairs(route) do if st[1] == "dungeon" and (did == nil or st[2] == did) then return i end end   -- (nil: any)
end

-- a checked dungeon gets as many runs as its quests need: a follow-up that opens only after one run's turn-ins (The
-- Fate of the Kingdom after The Bearer of Bad News) goes in a later run. Other dungeons keep one run.
local function multiRun(did) return R.MustRun(did) end

-- the run indices of each dungeon in route ({did = {i, ...}}), and whether any dungeon has more than one
local function runsOf(route)
	local runs, many = {}, false
	for i, st in ipairs(route) do
		if st[1] == "dungeon" then
			local l = runs[st[2]] or {}; runs[st[2]] = l; l[#l + 1] = i
			if #l > 1 then many = true end
		end
	end
	return runs, many
end

-- which run of its dungeon serves each dungeon quest of ids ({[questID] = true} or a list): the first run after its
-- own stops that come before a run (pickup, objectives outside) and after its earlier chain steps (their turn-in, or
-- the run that serves one done inside: the same run may take both). also: other quests (planned) that may be earlier
-- chain steps. Returns {[questID] = route index}; nil when no dungeon has more than one run (each quest: its one run).
function R.RunServes(route, ids, also)
	local runs, many = runsOf(route)
	if not many then return nil end
	local Q = NQ.Q
	local lastBefore, turnIdx, pickIn = {}, {}, {}
	for i, st in ipairs(route) do
		if st[1] == "turnin" then turnIdx[st[2]] = turnIdx[st[2]] or i
		elseif st[1] ~= "dungeon" and not st.afterRun then lastBefore[st[2]] = i end
		if st.inRun then pickIn[st[2]] = i end
	end
	local set = {}
	for k, v in pairs(ids or {}) do set[type(k) == "number" and v == true and k or v] = true end
	local out, busy = {}, {}
	local function serve(id)
		if out[id] ~= nil then return out[id] or nil end
		local q = Q[id]
		local did = q and R.DungeonOf(q)
		local list = did and runs[did]
		if not list or busy[id] then return nil end
		busy[id] = true
		local lo = lastBefore[id] or 0
		-- picked up in a run, handed in outside: that run is the one it is in
		if pickIn[id] and q[F.EIN] ~= 1 then lo = 0; for _, k in ipairs(list) do if k < pickIn[id] then lo = k - 1 end end end
		local function bound(p)   -- the route index p's completion is at (nil: done already / not in the plan)
			if turnIdx[p] then return turnIdx[p] end
			if set[p] or (also and also[p]) then
				local s = serve(p)
				if s then return s - 1 end   -- (done inside that run: the follow-up may come in the same run)
			end
		end
		for _, p in ipairs(q[F.PREALL] or {}) do local b = bound(p); if b then lo = max(lo, b) end end
		local py = q[F.PREANY]
		if py and #py > 0 then
			local best
			for _, p in ipairs(py) do local b = bound(p); if b and (not best or b < best) then best = b end end
			if best then lo = max(lo, best) end
		end
		busy[id] = nil
		local at = list[#list]
		for _, k in ipairs(list) do if k > lo then at = k; break end end
		out[id] = at
		return at
	end
	for id in pairs(set) do serve(id) end
	for id in pairs(also or {}) do if out[id] == nil then serve(id) end end
	return out
end

-- the quests the run at route[i] serves (of R.runQuests' list for its dungeon). serveAt: R.RunServes' result
function R.RunList(route, i, serveAt, runQuests)
	local all = (runQuests or R.runQuests or {})[route[i][2]] or {}
	if not serveAt then return all end
	local out = {}
	for _, id in ipairs(all) do if (serveAt[id] or i) == i then out[#out + 1] = id end end
	return out
end

-- insert a quest. A dungeon quest needs its dungeon's run between its pickup / outside objectives and its turn-in;
-- the run is shared: the first quest of that dungeon brings it (and its kill XP), the others only add their stops.
-- Returns route, added seconds, first index, last index, runAdded; nil if it cannot be placed.
-- runFrom/runTo: a new or moved run goes between route[runFrom] (where we reach the level the run needs; pickups may be
-- earlier) and route[runTo] (soon after: a run pushed to the end would hold back every quest before it, R.CapOk)
-- the dungeon right now: index after the last stop of an earlier chain step (R.nowFeeds) in r; a run goes after it
local function feedEnd(r)
	if not (R.nowPlan and R.nowFeeds) then return 1 end
	for i = #r, 1, -1 do if r[i][1] ~= "dungeon" and R.nowFeeds[r[i][2]] then return i + 1 end end
	return 1
end

-- a timed quest placed at r[first] (its accept) .. r[last] (its turn-in): done within TIMED_SPARE of its limit
function R.TimedFits(r, id, q, first, last)
	local lim = R.TimeLimit(id, q)
	if not lim or lim <= 0 or not first or not last then return true end
	local S, t = NQ.Travel.Seconds, 0
	for i = first + 1, last do
		local a, b = r[i - 1][3], r[i][3]
		if a and b then t = t + S(a, b) end
		t = t + (r[i][4] or 0)
	end
	return t <= lim * R.TIMED_SPARE
end

local function insertQuest(route, id, q, inLog, logDone, pos, from, runFrom, runTo)
	if R.riderRoute then R.riderRoute = route end   -- (a quest of several dungeons: a run of this route)
	local stops = questStops(id, q, inLog, logDone, pos)
	local did = R.DungeonOf(q)
	if not did or logDone or R.RunDone(id) then
		-- (the dungeon right now: an earlier step of a chain into the dungeon, Hamuul Runetotem and Nara Wildmane before
		-- Leaders of the Fang, comes before the run, or its follow-up could not join the run)
		local hi
		if R.nowPlan and R.nowFeeds and R.nowFeeds[id] then
			hi = runAt(route, nil)
			if hi and from and from > hi then
				-- (past the first run: a later run of a checked dungeon may still take its follow-up)
				hi = nil
				for i = from, #route do if route[i][1] == "dungeon" then hi = i; break end end
			end
		end
		local r, add, first, last = insertStops(route, stops, pos, from, hi)
		if r and not inLog and not R.TimedFits(r, id, q, first, last) then return nil end
		return r, add, first, last, false
	end
	local before, after = {}, {}
	for _, st in ipairs(stops) do
		if st[1] == "turnin" or st.afterRun then after[#after + 1] = st else before[#before + 1] = st end
	end
	local k = runAt(route, did)
	-- a quest of several dungeons only joins a run that is there (R.DungeonOf): it never brings one
	if not k and q[F.ALTDUN] and q[F.ALTDUN] ~= 0 then return nil end
	-- index in r of route[at] (r: route with stops added; skip: a stop taken out; nil: the end)
	local function runLo(r, skip, at)
		at = at or runFrom
		if not at then return 1 end
		local anchor = route[at]
		if anchor == skip then anchor = route[at + 1] end
		if not anchor then return #r + 1 end
		for i, st in ipairs(r) do if st == anchor then return i end end
		return #r + 1
	end
	-- picked up inside, objectives outside (questStops: an accept stop marked inRun): the accept right after a run
	-- (one there is, or a new one), the objectives after it, then a later run (one there is, or a new one) to hand it
	-- in, or its turn-in outside when that is not inside
	if before[1] and before[1].inRun then
		local d = NQ.W.dungeons[did]
		local acc, mid = before[1], {}
		for i = 2, #before do mid[#mid + 1] = before[i] end
		local einside = q[F.EIN] == 1
		local cands = {}
		for _, kk in ipairs((runsOf(route))[did] or {}) do
			if kk >= (from or 1) - 1 then cands[#cands + 1] = { route, kk, 0, false } end
		end
		if #cands == 0 then
			local lo = max(from or 1, runLo(route), feedEnd(route))
			local hi = runTo and max(lo, runLo(route, nil, runTo)) or nil
			local r0, a0, k0 = insertStops(route, { { "dungeon", did, W(d[6]), d[4] } }, pos, lo, hi)
			if r0 then cands[1] = { r0, k0, a0, true } end
		end
		local best
		for _, c in ipairs(cands) do
			local r, kk, add, newR = c[1], c[2], c[3], c[4]
			local r1, a1, f1 = insertStops(r, { acc }, pos, kk + 1, kk + 1)
			-- where it is handed in: before each later run there is (its objectives in between), or a new run after them
			local outs = {}
			if r1 and einside then
				for i = f1 + 1, #r1 do if r1[i][1] == "dungeon" and r1[i][2] == did then outs[#outs + 1] = r1[i] end end
			end
			outs[#outs + 1] = false
			for _, runSt in ipairs(r1 and outs or {}) do
				local hiM
				if runSt then for i, st in ipairs(r1) do if st == runSt then hiM = i end end end
				local r2, a2, l2 = r1, 0, f1
				if #mid > 0 then
					local x, ax, _, lx = insertStops(r1, mid, pos, f1 + 1, hiM)
					r2, a2, l2 = x, ax, lx
				end
				if r2 then
					local r3, a3, k2, nr = r2, 0, l2, newR
					if einside and runSt then
						for i, st in ipairs(r2) do if st == runSt then k2 = i end end
					elseif einside then
						local x, ax, kx = insertStops(r2, { { "dungeon", did, W(d[6]), d[4] } }, pos, l2 + 1)
						r3, a3, k2, nr = x, ax, kx, true
					end
					if r3 then
						local r4, a4, l4 = r3, 0, k2
						if #after > 0 then
							local x, ax, _, lx = insertStops(r3, after, pos, k2 + 1)
							r4, a4, l4 = x, ax, lx
						end
						if r4 then
							local tot = add + a1 + a2 + a3 + (a4 or 0)
							if not best or tot < best[2] then best = { r4, tot, f1, l4, nr } end
						end
					end
				end
			end
		end
		if not best then return nil end
		return best[1], best[2], best[3], best[4], best[5]
	end
	-- a new run, later than the pickups (and, for another run of a checked dungeon, after this quest's earlier chain
	-- steps: from)
	local function newRun()
		local d = NQ.W.dungeons[did]
		local r1, add1, first, last1 = route, 0, nil, (from or 1) - 1
		if #before > 0 then
			r1, add1, first, last1 = insertStops(route, before, pos, from)
			if not r1 then return nil end
		end
		local lo = max(last1 + 1, runLo(r1), feedEnd(r1))
		local hi = runTo and max(lo, runLo(r1, nil, runTo)) or nil
		local r2, add2, kr = insertStops(r1, { { "dungeon", did, W(d[6]), d[4] } }, pos, lo, hi)
		if not r2 then return nil end
		local r3, add3, l3 = r2, 0, kr
		if #after > 0 then
			local r4, a4, _, l4 = insertStops(r2, after, pos, kr + 1)
			if not r4 then return nil end
			r3, add3, l3 = r4, a4, l4
		end
		return r3, add1 + add2 + add3, first or kr, l3, true
	end
	if not k and ((runFrom and runFrom > (from or 1)) or R.nowPlan) then return newRun() end
	if not k then
		local d = NQ.W.dungeons[did]
		local all = {}
		for _, st in ipairs(before) do all[#all + 1] = st end
		all[#all + 1] = { "dungeon", did, W(d[6]), d[4] }
		for _, st in ipairs(after) do all[#all + 1] = st end
		local r, add, first, last = insertStops(route, all, pos, from)
		return r, add, first, last, true
	end
	-- (A) join the run where it is: pickups before it, turn-ins after it. A checked dungeon may have several runs: any
	-- of them that comes after the quest's earlier chain steps (from; one done inside a run may share that run)
	local bestR, bestAdd, bestFirst, bestLast
	local multi = multiRun(did)
	local joinAt = { k }
	if multi then joinAt = (runsOf(route))[did] end
	for _, kk in ipairs(joinAt) do
		local can = not (kk < (from or 1) and #before > 0)
		if multi and #before == 0 and kk < (from or 1) - 1 then can = false end
		if can then
			local r, add, first = route, 0, kk
			local ok = true
			if #before > 0 then
				r, add, first = insertStops(route, before, pos, from, kk)
				ok = r ~= nil
			end
			if ok then
				local k2 = kk
				local run = route[kk]
				for i, st in ipairs(r) do if st == run then k2 = i; break end end
				local last = k2
				if #after > 0 then
					local r2, add2, _, l2 = insertStops(r, after, pos, k2 + 1)
					if r2 then r, add, last = r2, add + add2, l2 else ok = false end
				end
				if ok and (not bestAdd or add < bestAdd) then bestR, bestAdd, bestFirst, bestLast = r, add, first, last end
			end
		end
	end
	-- (B) move the run later: take it out, insert this quest's pickups, put the run back after them (and after every
	-- planned pickup for this dungeon, before every planned turn-in for it), then the turn-ins (one run only)
	if #before > 0 and #joinAt == 1 then
		local S = NQ.Travel.Seconds
		local run = route[k]
		local prev = k > 1 and route[k - 1][3] or pos
		local nxt = route[k + 1] and route[k + 1][3]
		local gain = S(prev, run[3]) + run[4] + (nxt and (S(run[3], nxt) - S(prev, nxt)) or 0)
		local r0 = {}
		for i = 1, #route do if i ~= k then r0[#r0 + 1] = route[i] end end
		local r1, add1, first, last1 = insertStops(r0, before, pos, from)
		if r1 then
			local lo, hi = max(last1 + 1, runLo(r1, run), feedEnd(r1)), runTo and runLo(r1, run, runTo) or #r1 + 1
			hi = max(hi, lo)
			for i, st in ipairs(r1) do
				local sq = NQ.Q[st[2]]
				if st[1] ~= "dungeon" and sq and st[2] ~= id and R.DungeonOf(sq) == did then
					if st[1] == "turnin" or st.afterRun then hi = min(hi, i) else lo = max(lo, i + 1) end
				end
			end
			if lo <= hi then
				local r2, add2, kr = insertStops(r1, { run }, pos, lo, hi)
				if r2 then
					local r3, add3, l3 = r2, 0, kr
					if #after > 0 then
						local r4, a4, _, l4 = insertStops(r2, after, pos, kr + 1)
						r3, add3, l3 = r4, a4, l4
					end
					if r3 then
						local addB = add1 + add2 + add3 - gain
						if not bestAdd or addB < bestAdd then bestR, bestAdd, bestFirst, bestLast = r3, addB, first, l3 end
					end
				end
			end
		end
	end
	-- (C) a checked dungeon: another run, after this quest's pickups, when it cannot join or move the runs there are
	if not bestR and multi then return newRun() end
	if not bestR then return nil end
	return bestR, max(bestAdd, 0), bestFirst, bestLast, false
end

-- order check: accept before obj before turnin for every quest; a buy anywhere before the turn-in (R.X.ahLate: after
-- the accept, as an objective)
local function orderOk(r)
	local seen, noteAt = {}, {}
	for _, st in ipairs(r) do
		local rk = R.StopRank(st) or -1
		if st[1] == "buy" and not R.X.ahLate then
			if (seen[st[2]] or -1) >= 2 then return false end
			rk = -1
		end
		if rk < 0 then rk = nil end
		if rk and rk < (seen[st[2]] or -1) then return false end
		if rk and rk > (seen[st[2]] or -1) then seen[st[2]] = rk end
		if st.note then
			if st.note < (noteAt[st[2]] or 0) then return false end   -- sub-steps stay in order
			noteAt[st[2]] = st.note
		end
	end
	return true
end

-- relocate single stops to cheaper places (first IMPROVE_N stops: the part the player is about to walk)
local IMPROVE_N = 150
local function improve(route, pos, ok)
	local S = NQ.Travel.Seconds
	local function leg(a, b) return b and S(a, b) or 0 end
	for _ = 1, 2 do
		local improved = false
		for i = 1, min(#route, IMPROVE_N) do
			local st = route[i]
			-- dungeon runs and the stops of dungeon quests keep the order insertion gave them; so do both stops of a
			-- shared-kill pair (moving either one would cost the discount the plan was built on)
			-- a stop done along the way belongs where the route is out in its area (its point is the stop before it)
			local fixed = st[1] == "dungeon" or (NQ.Q[st[2]] and R.DungeonOf(NQ.Q[st[2]]))
				or st.glued or (route[i + 1] and route[i + 1].glued) or st.alongAt or st.ahBuy   -- (the trip: R.OneTrip)
				or st.chain or (route[i + 1] and route[i + 1].chain)   -- an escort and what leads into it stay put
			local prev = i > 1 and route[i - 1][3] or pos
			local nxt = route[i + 1] and route[i + 1][3]
			local gain = leg(prev, st[3]) + leg(st[3], nxt) - leg(prev, nxt)
			local r2 = {}
			for k = 1, #route do if k ~= i then r2[#r2 + 1] = route[k] end end
			local bestJ, bestC = nil, gain - 1
			for _, j in ipairs(fixed and {} or nearPositions(r2, st[3], 1)) do
				if j <= IMPROVE_N + 1 and not (r2[j] and r2[j].glued) and not R.InTrip(r2, j)
					and not (r2[j] and r2[j].chain and not alongEscort(st, st[3], r2[j])) then
					local p = j > 1 and r2[j - 1][3] or pos
					local n = r2[j] and r2[j][3]
					local c = leg(p, st[3]) + leg(st[3], n) - leg(p, n)
					tick()
					if c < bestC then
						table.insert(r2, j, st)
						if orderOk(r2) and (not ok or ok(r2)) then bestJ, bestC = j, c end
						table.remove(r2, j)
					end
				end
			end
			if bestJ then table.insert(r2, bestJ, st); route = r2; improved = true end
		end
		if not improved then break end
	end
	return route
end

-- follow-up quests: quests that list `id` as a prerequisite (built once)
local followups
local gated   -- quests whose availability depends on other quests' order: gated ones and the quests their gates name
local function buildFollowups()
	followups, gated = {}, {}
	for id, q in pairs(NQ.Q) do
		local g = gateOf(q)
		if g then
			gated[id] = true
			for _, x in ipairs(g[1]) do gated[x] = true end
			for _, x in ipairs(g[2]) do gated[x] = true end
			if g[3] > 0 then gated[g[3]] = true end
			if g[4] > 0 then gated[g[4]] = true end
			for _, v in pairs(g[5]) do for _, x in ipairs(v) do gated[x] = true end end
		end
		for _, list in ipairs({ q[F.PREALL] or {}, q[F.PREANY] or {} }) do
			for _, p in ipairs(list) do
				followups[p] = followups[p] or {}
				table.insert(followups[p], id)
			end
		end
	end
end

-- prerequisites met by quests done or planned; returns ok and the route index the accept must come after
-- at: where the quest is picked up in the route, when known (a seed route being checked): a quest that closes this one
-- (exclusive) only counts when its turn-in comes before that pickup - The Hunter's Way picked up before Plainstrider
-- Menace (exclusive to it) is turned in is fine. Without at (the greedy, adding a quest) any planned one counts.
local function prereqsPlanned(q, done, turnAt, log, at)
	local after = 0
	local g = gateOf(q)
	local pa = q[F.PREALL]
	if pa then
		for _, p in ipairs(pa) do
			local alts = g and g[5][p] or {}
			local met = done[p]
			for _, a in ipairs(alts) do if done[a] then met = true end end
			if not met then
				local t = turnAt[p]
				for _, a in ipairs(alts) do if turnAt[a] and (not t or turnAt[a] < t) then t = turnAt[a] end end
				if not t then return false end
				after = max(after, t)
			end
		end
	end
	local py = q[F.PREANY]
	if py and #py > 0 then
		local best
		for _, p in ipairs(py) do
			if done[p] then best = 0; break end
			if turnAt[p] and (not best or turnAt[p] < best) then best = turnAt[p] end
		end
		if not best then return false end
		after = max(after, best)
	end
	local ex = q[F.EXCL]
	if ex then for _, p in ipairs(ex) do if done[p] or (turnAt[p] and (not at or turnAt[p] < at)) then return false end end end
	if g then
		for _, x in ipairs(g[1]) do if done[x] then return false end end   -- closed for good
		log = log or {}
		if g[3] > 0 and not log[g[3]] and not turnAt[g[3]] then return false end
		if g[4] > 0 and not (done[g[4]] or log[g[4]]) then
			-- offered only once that quest was taken: the pickup goes after its turn-in. Without a place in the order the
			-- two tie at one NPC (Blood and Thunder and Warlord's Command, both Goretooth) and R.RouteOk throws it away
			if not turnAt[g[4]] then return false end
			after = max(after, turnAt[g[4]])
		end
	end
	return true, after
end

-- ------------------------------------------------------------------ chain stretches
-- A quest of a chain is scored by the best stretch of it: the quest alone, or with up to R.STRETCH_STEPS follow-ups
-- after it, as their XP over their time together (each one's stops: work, the walks between them, and the walk from
-- one quest's last stop to the next one's first). A follow-up counts only when the plan could take it: usable, not
-- done or planned, its other prerequisites met, and the player's level settings (fits) allow it now or within
-- R.STRETCH_SLACK levels. A step that gives no XP scores only as part of a stretch.
R.STRETCH_STEPS = 3
R.STRETCH_SLACK = 1
local stopCache = {}   -- a quest's stops (picked up fresh), per plan and per level they are costed at (R.planLevel)
local function stopsOf(id, q)
	local key = id * 100 + floor(R.planLevel or 1)
	local s = stopCache[key]
	if not s then s = questStops(id, q, false, false, nil); stopCache[key] = s end
	return s
end
-- the time a quest's stops take (work and the walks between them), its first and its last point
local function stopsTime(stops)
	local t, first, last = 0, nil, nil
	for _, st in ipairs(stops) do
		local p = st[3]
		if p and p[1] and p[1] >= 0 then
			if last then t = t + NQ.Travel.Seconds(last, p) end
			t = t + st[4]; first = first or p; last = p
		end
	end
	return t, first, last
end

-- the follow-ups a stretch may take, under the rules (and region) a plan is made with: fits(id, q, L)
local function fitsFor(rules, region, skipped, log)
	return function(f, fq, Lv)
		if (skipped and skipped[f]) or (log and log[f]) or R.DungeonOf(fq) then return false end
		if not R.Usable(fq) or (region and not inRegion(fq, region)) then return false end
		local lo, hi = R.Window(fq, rules)
		if not lo then return false end
		return max(lo, fq[F.RL] or 1) <= Lv + R.STRETCH_SLACK and hi >= Lv
	end
end

-- the best stretch from quest id (own: its value; ownStops: its stops when not a fresh pickup). Returns the stretch's
-- rate (XP/s), the quest's own time and the follow-ups of the best stretch (nil: the quest alone is best)
local function bestStretch(id, q, own, L, db, done, planned, fits, ownStops)
	local t0, _, last0 = stopsTime(ownStops or stopsOf(id, q))
	t0 = max(t0, 30)
	local best, bestPath = own / t0, nil
	if not fits then return best, t0 end
	local path, inPath = {}, { [id] = true }
	local function met(p) return done[p] or (planned and planned[p]) or inPath[p] end
	local function preOk(fq)
		for _, p in ipairs(fq[F.PREALL] or {}) do if not met(p) then return false end end
		local py = fq[F.PREANY]
		if py and #py > 0 then
			for _, p in ipairs(py) do if met(p) then return true end end
			return false
		end
		return true
	end
	local function walk(cur, last, xp, t, depth)
		if depth > R.STRETCH_STEPS then return end
		for k, f in ipairs(followups[cur] or {}) do
			if k > 6 then break end
			local fq = NQ.Q[f]
			if fq and not inPath[f] and not done[f] and not (planned and planned[f]) and fits(f, fq, L) and preOk(fq) then
				local ft, ff, fl = stopsTime(stopsOf(f, fq))
				if ff then
					local x = xp + R.Value(fq, L, nil, db)
					local tt = t + ft + (last and NQ.Travel.Seconds(last, ff) or 0)
					inPath[f] = true; path[#path + 1] = f
					if x / tt > best then
						best, bestPath = x / tt, {}
						for i, v in ipairs(path) do bestPath[i] = v end
					end
					walk(f, fl, x, tt, depth + 1)
					path[#path] = nil; inPath[f] = nil
				end
			end
		end
	end
	walk(id, last0, own, t0, 1)
	return best, t0, bestPath
end
R.BestStretch = function(...) return bestStretch(...) end

-- value of a quest at level L: XP (+ kills), raised to its best chain stretch's rate over its own time
local function chainValue(id, q, L, fl, db, done, planned, fits)
	local v = R.Value(q, L, fl, db)
	local X = R.X
	if X.chainOwn or (X.chainSkip and X.chainSkip[id]) then return v end   -- experiment: no chain bonus
	if X.chainDecay then   -- experiment: the whole chain ahead, each step down by chainDecay
		local seen, front, w = { [id] = true }, { id }, 1
		for _ = 1, 30 do
			w = w * X.chainDecay
			local nxt = {}
			for _, c in ipairs(front) do
				for _, f in ipairs(followups[c] or {}) do
					local fq = NQ.Q[f]
					if fq and not seen[f] and not done[f] and R.Usable(fq) then
						seen[f] = true; nxt[#nxt + 1] = f
						local ql = fq[F.QL] > 0 and fq[F.QL] or floor(L)
						v = v + w * NQ.QuestXP(max(floor(L), ql), ql, fq[F.XP], db.restBonus)
					end
				end
			end
			if #nxt == 0 then break end
			front = nxt
		end
		return v
	end
	local rate, t0 = bestStretch(id, q, v, L, db, done, planned, fits)
	return max(v, rate * t0)
end

-- value of finishing a quest already in the log: turn-in XP plus the kill XP still ahead (no pickup needed)
-- share of a log quest's objectives still to do (client progress), 0 when it is complete
local function leftShare(id, q, logDone)
	if logDone then return 0 end
	local n, sum = 0, 0
	for _, p in ipairs(q[F.OBJ] or {}) do
		local fin, frac = NQ.ObjProgress(id, p[12])
		if fin ~= nil then
			local sf, sfrac = R.SharedObj(id, q, p[12])   -- an item other quests in the log want too: the bags' share
			if sf ~= nil then frac = sfrac end
			n = n + 1; sum = sum + (frac or 0)
		end
	end
	return n > 0 and (1 - sum / n) or 1
end
R.LeftShare = leftShare

-- value of finishing a quest already in the log: turn-in XP, the kill XP still ahead, raised to the best chain
-- stretch's rate over the time its stops still take (the same rule as for a new quest - only the pickup is done)
local function logValue(id, q, L, db, logDone, done, planned, fits)
	local xp = NQ.QuestXP(floor(L), q[F.QL] > 0 and q[F.QL] or floor(L), q[F.XP], db.restBonus)
	local kills = 0
	for _, k in ipairs(q[F.KILLS] or {}) do kills = kills + k[1] * NQ.MobXP(floor(L), k[2]) end
	local v = xp + kills * leftShare(id, q, logDone)
	local rp = not logDone and R.RepPlan(q, L)
	if rp then v = v + rp.xp end   -- reputation still to farm: its kills' XP (same rule as a new quest)
	if R.X.chainOwn or not fits then return v end
	local rate, t0 = bestStretch(id, q, v, L, db, done or {}, planned, fits, questStops(id, q, true, logDone, nil))
	return max(v, rate * t0)
end

-- ------------------------------------------------------------------ dungeon priority
-- "Prioritize dungeon quests" (db.prioritizeDungeons; it also allows dungeon quests). Instead of each dungeon having
-- to beat questing on its own, the plan gathers as many of a dungeon's quests as it can - the chains that lead to them
-- included - before one run, at most R.PRIORITY_OPEN dungeons at a time. A dungeon is taken on once the plan reaches
-- the level where its quests open (and not below R.DungeonFloor), and its run stays where most of its monsters still
-- give XP (R.DungeonCap): quests that would push us past that are not put in front of the run. Runs come only with
-- their bundle (a single pick never adds one). When the quest log would overflow, ordinary quests picked up latest in
-- the plan make room (a few per dungeon). The guide route is not followed in this mode (it was not built this way):
-- R.UseGuide. A dungeon needs R.PRIORITY_NEAR of its quests picked up in zones the plan already goes to (no detours
-- for a dungeon off the plan's path). When nothing else would be picked, an unchecked dungeon need not wait for its
-- last quests' level (the plan would end short of it): it goes with the quests the plan's level reaches. A dungeon
-- quest is picked up from its required level (up to R.DUNGEON_EARLY levels before the run); its monsters' level, the
-- floor and the cap apply at the run. Nothing here is a fixed list: it all comes from the quest and dungeon data at
-- plan time.
-- PlanWindow calls R.PriorityBundle from its dungeon loop and R.CapOk from try(); scan() keeps R.RunSlack.
R.PRIORITY_OPEN = 2     -- dungeons whose quests are gathered at the same time
R.PRIORITY_BOOST = 3    -- a dungeon's bundle ranks this many times its XP per second against ordinary picks
R.PRIORITY_STICKY = 1.5 -- ... and this much more once one of its quests is in the log (no switching dungeons)
R.PRIORITY_CULL = 6     -- ordinary quests one dungeon may take out of the plan to make room in the log
R.PRIORITY_NEAR = 2     -- a dungeon is taken on only when this many of its quests (chain steps included) are
                        -- picked up in zones the plan already goes to (or are in the log): no detours for it

R.MUST_CULL = 40        -- a checked dungeon ("Prioritize specific dungeons") may take out this many ordinary quests

function R.Prioritize() return (R.DungeonsOn() and NQ.db.prioritizeDungeons and not R.nowPlan) and true or false end
-- "Prioritize specific dungeons": the dungeons checked in its list (NQ.char.mustDungeons, per character) are a must.
-- Each round they are tried before any ordinary pick, with every quest of theirs that fits; no near-zone rule, not
-- counted among R.PRIORITY_OPEN, up to R.MUST_CULL ordinary quests culled for log room. Their run step names the quests
-- still missing and why (R.mustMissing). With any dungeon checked, unchecked dungeons' quests are not planned at all
-- (R.AnyMust, R.Usable); with none checked, every dungeon keeps the plain priority rules.
function R.MustOn() return (R.DungeonsOn() and NQ.db.prioritizeDungeons and NQ.db.prioritizeSpecific) and true or false end
-- "I need to do the dungeon right now" (under "Prioritize specific dungeons"): the plan is the checked dungeons' quests
-- and nothing else (R.PlanNow)
function R.DungeonNowOn() return (R.MustOn() and NQ.db.dungeonNow) and true or false end
-- ... or a chain checked under "Attunement/Chain": the plan is only those chains (and dungeons), right now
function R.NowOn() return R.DungeonNowOn() or R.AnyChain() end
function R.IsMust(did)
	return R.MustOn() and NQ.char and NQ.char.mustDungeons and NQ.char.mustDungeons[did] and true or false
end
-- at least one dungeon is checked: then only the checked dungeons' quests are planned (R.Usable)
function R.AnyMust()
	if not (R.MustOn() and NQ.char and NQ.char.mustDungeons) then return false end
	for did, on in pairs(NQ.char.mustDungeons) do if on and NQ.W.dungeons and NQ.W.dungeons[did] then return true end end
	return false
end

-- every quest of a dungeon this character could ever do (faction, race, class; not events, professions, repeatables),
-- whatever its level, chain or progress: count and how many are done (the list of "Prioritize specific dungeons")
function R.DungeonOffer(did)
	local n, done = 0, 0
	local comp = NQ.state and NQ.state.completed or {}
	for _, id in ipairs(R.QuestsOfDungeon(did, true)) do
		local q = NQ.Q[id]
		local fl, rm, cm = q[F.FLAGS], q[F.RACE], q[F.CLASS]
		if not (HasBit(fl, FLAG.event) or HasBit(fl, FLAG.profession) or HasBit(fl, FLAG.repeatable))
			and not (rm and rm > 0 and not HasBit(rm, NQ.RACE_BITS[NQ.race] or 0))
			and not (cm and cm > 0 and not HasBit(cm, NQ.CLASS_BITS[NQ.class] or 0)) then
			n = n + 1
			if comp[id] then done = done + 1 end
		end
	end
	return n, done
end

-- the dungeons with at least one such quest, by level: {{did, name, levelLo, levelHi, quests, done}, ...}
function R.DungeonList()
	local out = {}
	for did, d in pairs(NQ.W.dungeons or {}) do
		local n, done = R.DungeonOffer(did)
		if n > 0 then out[#out + 1] = { did, d[1], d[2], d[3], n, done } end
	end
	table.sort(out, function(a, b) if a[3] ~= b[3] then return a[3] < b[3] end return a[2] < b[2] end)
	return out
end
function R.UseGuide() return NQ.db.useCached and not NQ.db.prioritizeDungeons and not R.AnyChain() and (NQ.db.questMode or "best") == "best" end

-- the highest level at which most of the dungeon's monsters still give XP (not grey, and Forever's rule: none from
-- monsters more than 12 levels below us)
local capCache = {}
function R.DungeonCap(did)
	if capCache[did] then return capCache[did] end
	local d = NQ.W.dungeons[did]
	local mobs, cap = d[7] or {}, d[3]
	for lv = d[2], 60 do
		local n = 0
		for _, m in ipairs(mobs) do if lv - m[1] <= 12 and NQ.MobXP(lv, m[1]) > 0 then n = n + 1 end end
		if n * 2 > #mobs then cap = lv else break end
	end
	capCache[did] = cap
	return cap
end

-- XP from (fractional) level lv up to level target
local function xpTo(lv, target)
	local T, xp = NQ.W.xpToNext, 0
	while lv < target and lv < 60 do
		local f = floor(lv)
		xp = xp + T[f] * (1 - (lv - f)); lv = f + 1
	end
	return xp
end

-- per run in the route: the XP we may still gain before it and stay at or below its cap ({did = xp}, nil = none).
-- A run already past its cap is not held back.
function R.RunSlack(route, levels)
	local s
	for i, st in ipairs(route) do
		if st[1] == "dungeon" and levels[i] < R.DungeonCap(st[2]) + 1 then
			s = s or {}
			s[st[2]] = xpTo(levels[i], R.DungeonCap(st[2]) + 1)
		end
	end
	return s
end

-- a quest turned in before a run must not use up that run's slack
function R.CapOk(r, last, q, at, slack)
	local gain
	for did, s in pairs(slack) do
		local ri = runAt(r, did)
		if ri and last and last < ri then
			gain = gain or R.Value(q, at, nil, NQ.db)
			if gain > s then return false end
		end
	end
	return true
end

-- most dungeons gathered at once along a route: from a dungeon's first pickup (or the start, for one in the log) to
-- its run
local function mostOpen(r, log)
	local first, run = {}, {}
	for id in pairs(log) do
		local d = NQ.Q[id] and R.DungeonOf(NQ.Q[id])
		if d then first[d] = 0 end
	end
	for i, st in ipairs(r) do
		if st[1] == "dungeon" then
			if not R.IsMust(st[2]) then run[st[2]] = run[st[2]] or i end   -- (checked dungeons are not counted)
		elseif st[1] == "accept" then
			local d = NQ.Q[st[2]] and R.DungeonOf(NQ.Q[st[2]])
			if d and not first[d] then first[d] = i end
		end
	end
	local spans, most = {}, 0
	for d, ri in pairs(run) do spans[#spans + 1] = { first[d] or ri, ri } end
	for _, a in ipairs(spans) do
		local n = 0
		for _, b in ipairs(spans) do if b[1] <= a[1] and a[1] <= b[2] then n = n + 1 end end
		most = max(most, n)
	end
	return most
end

-- the quests to gather for a dungeon, in insertion order, and the level the plan must reach before the dungeon is
-- taken on (where its quests open, up to its cap; for a checked dungeon also where the earlier steps of their chains
-- open, so the run comes after the whole chain). Its quests go highest level first (the run then lands after the
-- last of them, and the lower ones fit in front of it), then most XP; each after the quests its chain needs first
-- (prerequisites not done or planned; one of an "any of" group).
function R.PrioritySet(did, P)
	local Q, out, seen = NQ.Q, {}, {}
	local cap, need, ready = R.DungeonCap(did), {}, R.DungeonFloor(did)
	local function add(id, depth)
		if seen[id] or depth > 25 then return end
		seen[id] = true
		local q = Q[id]
		if not q or P.done[id] or P.planned[id] or P.skipped[id] then return end
		local d = R.DungeonOf(q)
		if d and d ~= did then return end   -- another dungeon's quest: it comes with that dungeon's run
		if not P.log[id] then
			if not R.Usable(q) then return end
			for _, p in ipairs(q[F.PREALL] or {}) do add(p, depth + 1) end
			local py = q[F.PREANY]
			if py and #py > 0 then
				local met = false
				for _, p in ipairs(py) do if P.done[p] or P.planned[p] then met = true; break end end
				if not met then
					for _, p in ipairs(py) do if Q[p] and R.Usable(Q[p]) then add(p, depth + 1); break end end
				end
			end
		end
		out[#out + 1] = id
	end
	-- a checked dungeon waits for its quests' whole chains: the level the earlier steps of id's chain (not done,
	-- planned or in the log; outside this dungeon) open at, 0 for none, nil when one of them can't be done at all
	-- (Troll Witchery at 42 before Take Two With Water, whose own run level is 38)
	local must = R.IsMust(did)
	local function chainNeed(id, depth, vis)
		if vis[id] or depth > 25 then return 0 end
		vis[id] = true
		local q = Q[id]
		if not q or P.done[id] or P.planned[id] or P.log[id] then return 0 end
		if P.skipped[id] or not R.Usable(q) then return nil end
		local d, lv = R.DungeonOf(q), 0
		if depth > 0 then
			if d and d ~= did then return nil end
			if not d then lv = R.Window(q, P.rules); if not lv then return nil end end
		end
		for _, p in ipairs(q[F.PREALL] or {}) do
			local n = chainNeed(p, depth + 1, vis)
			if not n then return nil end
			lv = max(lv, n)
		end
		local py = q[F.PREANY]
		if py and #py > 0 then
			local met, low = false, nil
			for _, p in ipairs(py) do if P.done[p] or P.planned[p] or P.log[p] then met = true; break end end
			if not met then
				for _, p in ipairs(py) do
					local n = chainNeed(p, depth + 1, vis)
					if n and (not low or n < low) then low = n end
				end
				if not low then return nil end
				lv = max(lv, low)
			end
		end
		return lv
	end
	local roots = {}
	for _, id in ipairs(R.QuestsOfDungeon(did, must)) do
		local q = Q[id]
		if not (P.done[id] or P.planned[id] or P.skipped[id]) and (P.log[id] or R.Usable(q)) then
			local lo, _, _, runLo = R.Window(q, P.rules)   -- (the run's level: pickups may come earlier)
			if lo then
				need[id] = runLo or lo
				if must then   -- (sorted by it too: the chain's quests go in first and the run lands after the chain)
					local cn = chainNeed(id, 0, {})
					if cn and cn > need[id] and cn <= cap then need[id] = cn end
				end
				if need[id] <= cap then roots[#roots + 1] = id; ready = max(ready, need[id]) end
			end
		end
	end
	table.sort(roots, function(a, b)
		if need[a] ~= need[b] then return need[a] > need[b] end
		return (Q[a][F.XP] or 0) > (Q[b][F.XP] or 0)
	end)
	for _, id in ipairs(roots) do add(id, 0) end
	return out, ready
end

-- make room in the log for a quest that overflowed it (`full`: the route with it): of the ordinary quests holding a
-- slot where the log first overflows, take out the one picked up latest (not in the log, not toward a dungeon, nothing
-- planned after it in its chain). Returns the route without it and its id, or nil.
local function cullFor(rt, full, P, keep)
	local used, k = P.logCount, nil
	for i, st in ipairs(full) do
		if st[1] == "accept" then used = used + 1; if used > P.cap then k = i; break end
		elseif st[1] == "turnin" then used = used - 1 end
	end
	if not k then return nil end
	local acc, open = {}, {}
	for i = 1, k do
		local st = full[i]
		if st[1] == "accept" then acc[st[2]] = i; open[st[2]] = true
		elseif st[1] == "turnin" then open[st[2]] = nil end
	end
	local pick
	for id in pairs(open) do
		local ok = not keep[id] and not P.log[id] and not NQ.DungeonChain[id] and not R.DungeonOf(NQ.Q[id])
		if ok then for _, f in ipairs(followups[id] or {}) do if P.planned[f] or keep[f] then ok = false; break end end end
		if ok and (not pick or acc[id] > acc[pick]) then pick = id end
	end
	if not pick then return nil end
	local r2 = {}
	for _, st in ipairs(rt) do if st[1] == "dungeon" or st[2] ~= pick then r2[#r2 + 1] = st end end
	return R.Reglue(r2, P.log), pick
end

-- the lowest level we take a dungeon on at: its published minimum, less the levels group content allows above us
function R.DungeonFloor(did) return NQ.W.dungeons[did][2] - R.DUNGEON_ABOVE end

-- a run in route r (as last scanned) pushed past its cap (of those in `under`, {did = true}), or did's run below its
-- floor
local function runOff(r, P, under, did)
	for i, st in ipairs(r) do
		if st[1] == "dungeon" then
			if under[st[2]] and P.level(i) >= R.DungeonCap(st[2]) + 1 then return true end
			if st[2] == did and P.level(i) < R.DungeonFloor(did) then return true end
		end
	end
	return false
end

-- quests of ids that are in the log, or picked up (from a giver or an item in the bags) in a zone route r visits
local function nearCount(ids, r, P)
	local zones = {}
	for _, st in ipairs(r) do
		if st[1] ~= "dungeon" and st[3] and st[3][4] then zones[st[3][4]] = true end
	end
	local n = 0
	for _, id in ipairs(ids) do
		local q = NQ.Q[id]
		local s = W(q[F.S])
		if P.log[id] or (q[F.SITEM] or 0) > 0 or (s and zones[s[4]]) then n = n + 1 end
	end
	return n
end

-- one dungeon's bundle, once the plan has reached the level where its quests open (force: now, with the quests whose
-- run level the plan already reaches - when nothing else would be picked): its quests inserted one by one (each kept
-- only while every run stays under its cap), the log made room for where it overflows. A checked dungeon (R.IsMust)
-- may also add to its run already planned. P: PlanWindow's view {route(), setRoute(r) (re-scans), try, level(i),
-- endLevel(), routeOk(r, ids), rules, done, planned, skipped, log, logCount, cap}. Returns {ratio, ids, route, added
-- seconds, level at the first stop, value, culled ids} or nil (not yet, no run, too many dungeons at once, off the
-- plan's path, or the plan no longer holds together).
function R.PriorityBundle(P, did, force)
	local must = R.IsMust(did)
	local list, ready = R.PrioritySet(did, P)
	if #list == 0 or (not force and P.endLevel() < ready) then return nil end
	local route0 = P.route()
	local under = { [did] = true }
	for d in pairs(R.RunSlack(route0, setmetatable({}, { __index = function(_, i) return P.level(i) end })) or {}) do under[d] = true end
	local keep = {}
	for _, id in ipairs(list) do keep[id] = true end
	local rt, addT, valT, got, firstAt, culled = route0, 0, 0, {}, nil, {}
	for _, qid in ipairs(list) do
		local r, add, v, at = P.try(qid, rt)
		while not r and add == "log" and #culled < (must and R.MUST_CULL or R.PRIORITY_CULL) do   -- (try: nil, "log", route)
			local r2, cid = cullFor(rt, v, P, keep)
			if not r2 then break end
			culled[#culled + 1] = cid; P.planned[cid] = nil
			rt = r2; P.setRoute(rt)
			r, add, v, at = P.try(qid, rt)
		end
		if r then
			P.setRoute(r)
			if runOff(r, P, under, did) then
				P.setRoute(rt)   -- it would put a run past its cap, or this run below its floor: leave it out
			else
				rt, addT, valT = r, addT + add, valT + v
				got[#got + 1] = qid; firstAt = firstAt or at
			end
		end
	end
	for _, cid in ipairs(culled) do P.planned[cid] = true end   -- restored; taken out for real when the bundle is picked
	P.setRoute(route0)
	if not runAt(rt, did) then return nil end
	if not must and mostOpen(rt, P.log) > max(R.PRIORITY_OPEN, mostOpen(route0, P.log)) then return nil end
	if not must and nearCount(got, route0, P) < R.PRIORITY_NEAR then return nil end   -- out of the plan's way
	if #culled > 0 and not P.routeOk(rt, got, culled) then return nil end   -- culling left a later pickup under its level
	return { valT / max(addT, 30), got, rt, addT, firstAt, valT, culled }
end

-- the checked dungeon to add this round, before any ordinary pick: the bundle with the most quests (then the best
-- XP per second), for a dungeon with no run yet or one whose run can take more of its quests. nil = none.
function R.MustPick(P)
	if not R.MustOn() then return nil end
	local best
	for did in pairs(NQ.char.mustDungeons or {}) do
		if NQ.W.dungeons[did] and (runAt(P.route(), did) or R.DungeonCap(did) >= P.L) then
			tick()
			local b = R.PriorityBundle(P, did)
			if b and #b[2] > 0 and (not best or #b[2] > #best[2] or (#b[2] == #best[2] and b[1] > best[1])) then best = b end
		end
	end
	return best
end

-- a quest the game does not offer because of another quest (its gate, Questie's IsDoable): why, or nil. Ragnar
-- Thunderbrew is not offered once Hurley Blackbreath (the other way into that chain) is in the log or done.
local function questTitle(x)
	local q = NQ.Q[x]
	return (q and q[F.NAME]) or (C_QuestLog and C_QuestLog.GetTitleForQuestID and C_QuestLog.GetTitleForQuestID(x))
		or ("quest " .. x)
end
local function gateWhy(q, C)
	local g = gateOf(q)
	if not g then return nil end
	for _, x in ipairs(g[1]) do
		if C.done[x] then return "no longer offered: you did " .. questTitle(x) end
	end
	for _, x in ipairs(g[2]) do
		if C.log[x] then return "not offered while " .. questTitle(x) .. " is in your log" end
	end
	if g[3] > 0 and not C.log[g[3]] and not C.planned[g[3]] then
		return "offered only while " .. questTitle(g[3]) .. " is in your log"
	end
	return nil
end

-- the quests of each checked dungeon with a run in the plan that the plan still leaves out, and why:
-- R.mustMissing[did] = {{questID, why}, ...} (shown on the run step). C: {route, planned, done, skipped, log, turnAt,
-- rules}
function R.MustMissing(C)
	R.mustMissing = {}
	if not R.MustOn() then return end
	for did in pairs(NQ.char.mustDungeons or {}) do
		if NQ.W.dungeons[did] and runAt(C.route, did) then
			local cap, list = R.DungeonCap(did), {}
			for _, id in ipairs(R.QuestsOfDungeon(did, true)) do
				local q = NQ.Q[id]
				local fl, rm, cm = q[F.FLAGS], q[F.RACE], q[F.CLASS]
				local ours = not (HasBit(fl, FLAG.event) or HasBit(fl, FLAG.profession) or HasBit(fl, FLAG.repeatable))
					and not (rm and rm > 0 and not HasBit(rm, NQ.RACE_BITS[NQ.race] or 0))
					and not (cm and cm > 0 and not HasBit(cm, NQ.CLASS_BITS[NQ.class] or 0))
				if ours and not C.planned[id] and not C.done[id] then
					local why
					local lo, _, _, runLo = R.Window(q, C.rules)
					if C.skipped[id] then why = "you skipped it"
					elseif R.nowPlan and not C.log[id] and (q[F.RL] or 1) > (R.planLevel or 1) then
						why = string.format("needs level %d", q[F.RL] or 1)
					elseif not lo then why = "its monsters are grey or too high by then"
					elseif runLo and runLo > cap then why = string.format("needs level %d, past where the run gives XP", runLo)
					elseif not C.log[id] and (q[F.SITEM] or 0) > 0 and not R.Usable(q) then why = "it starts from an item you don't have yet"
					elseif not C.log[id] and NQ.db.buyAuction == false and R.NeedsAuction(q) then why = "it needs an Auction House item"
					elseif not C.log[id] and not R.Usable(q) then why = "it can't be picked up yet"
					elseif not C.log[id] and gateWhy(q, C) then why = gateWhy(q, C)
					elseif not C.log[id] and not prereqsPlanned(q, C.done, C.turnAt, C.log) then why = "an earlier quest of its chain can't be fitted"
					else why = "it doesn't fit the route" end
					list[#list + 1] = { id, why }
				end
			end
			if #list > 0 then R.mustMissing[did] = list end
		end
	end
end

-- Plan from the current state: db.lookahead quests (default 200; chains extend through follow-ups that open inside
-- the plan), or fewer only when no quest is left that can be done within the rules. No time cap. Quests already in the log compete like any other quest (no pickup
-- needed); the ones not worth doing now are left out (R.dropped). The quest-log cap is kept along the route.
-- state: {pos, level, completed, log, logDone, logCount}
-- opts: {noDungeons = true} plans the questing-only alternative; {rate = XP/s} is that alternative's rate, the bar a
-- dungeon run must beat (forward-looking: from this state, no past pace)
-- "I need to do the dungeon right now": the checked dungeons' quests the game offers us at our level now, each with
-- the earlier steps of its chain (themselves offered now; another dungeon's quest only if that dungeon is checked too),
-- and those in the log. Returns {[questID] = true} and the earlier chain steps among them ({[questID] = true}: the plan
-- takes those first, so a follow-up never finds its run already placed before it opens)
function R.NowSet(state)
	local Q, out, ok, feeds = NQ.Q, {}, {}, {}
	local done, log, skipped, L = state.completed, state.log, NQ.char.skipped, state.level
	local function can(id, depth)   -- doable now, earlier chain steps first
		if done[id] then return true end
		if ok[id] ~= nil then return ok[id] end
		ok[id] = false   -- (until shown otherwise: also guards loops)
		local q = Q[id]
		if not q or skipped[id] or depth > 25 then return false end
		local d = R.DungeonOf(q)
		if d and not R.IsMust(d) and not R.ChainQuest(q) then return false end
		if not log[id] then
			if not R.Usable(q) or (q[F.RL] or 1) > L then return false end
			for _, p in ipairs(q[F.PREALL] or {}) do if not can(p, depth + 1) then return false end end
			local py = q[F.PREANY]
			if py and #py > 0 then
				local met = false
				for _, p in ipairs(py) do if done[p] or ok[p] then met = true; break end end
				if not met then for _, p in ipairs(py) do if can(p, depth + 1) then met = true; break end end end
				if not met then return false end
			end
		end
		ok[id], out[id] = true, true
		return true
	end
	if R.DungeonNowOn() then
		for did in pairs(NQ.char.mustDungeons or {}) do
			if NQ.W.dungeons[did] then for _, id in ipairs(R.QuestsOfDungeon(did, true)) do can(id, 0) end end
		end
	end
	if R.AnyChain() then   -- "Attunement/Chain": the checked chains' steps
		for _, c in ipairs(R.ChainList()) do
			if NQ.char.mustChains[c[1]] then for _, id in ipairs(R.ChainQuests(c[1])) do can(id, 0) end end
		end
	end
	-- a quest in the log that keeps one of the set from being offered until it is handed in (the breadcrumb Yuka
	-- Screwspigot before Ribbly Screwspigot): its turn-in goes first
	local hold = {}
	for id in pairs(out) do
		local g = not log[id] and Q[id] and gateOf(Q[id])
		for _, x in ipairs(g and g[2] or {}) do if log[x] and Q[x] and not skipped[x] then hold[x] = true end end
	end
	for x in pairs(hold) do out[x] = true end
	-- the earlier chain steps of the set's quests (marked once the whole set is known: a step may be in it on its own)
	for id in pairs(out) do
		if not log[id] then
			local q = Q[id]
			for _, p in ipairs(q[F.PREALL] or {}) do if out[p] then feeds[p] = true end end
			for _, p in ipairs(q[F.PREANY] or {}) do if out[p] then feeds[p] = true end end
		end
	end
	for x in pairs(hold) do feeds[x] = true end
	return out, feeds
end

-- the plan "right now": only R.NowSet's quests, at the levels the game allows (R.Window), runs as soon as their quests
-- are in hand; no guide, no other quests, no comparison with grinding. The run steps name what is left out (MustMissing).
function R.PlanNow(state)
	R.stage = R.DungeonNowOn() and "the dungeon right now" or "the chain right now"
	NQ.Travel.SetLevel(state.level)
	R.nowPlan = true
	local set
	set, R.nowFeeds = R.NowSet(state)
	local route = R.PlanWindow(state, R.Ladder()[1], nil, { only = set, lookahead = 1000 })
	local steps
	if #route > 0 then route, steps = R.Finish(route, state) end
	R.nowPlan = false
	if steps then R.lastRoute = route; return steps, 1 end
	return { { NQ.STEP.GRIND, 0, 0, 0, 0, state.level, -1, 0, 0,
		R.DungeonNowOn() and "Nothing for your checked dungeons" or "Nothing for your checked chains", 10 } }, 1
end

function R.PlanWindow(state, rules, region, opts)
	opts = opts or {}
	local noise = opts.noise or 0   -- ruin-and-recreate: each pick by ratio x (1 + noise x random)
	local db, Q = NQ.db, NQ.Q
	local skipped = state.skipped or NQ.char.skipped   -- state.skipped: the plan after abandoning also leaves those out
	local pos, L = state.pos, state.level
	R.planLevel = L
	mountAt = huge
	if not followups then buildFollowups() end
	local done = state.completed
	local route, planned, nPlanned = {}, {}, 0
	R.riderRoute = opts.seed or route   -- (quests of several dungeons: the runs of the route being built)
	stopCache = {}
	local fits = fitsFor(rules, region, skipped, state.log)   -- follow-ups a chain stretch may take
	local lookahead = opts.lookahead or R.lookOver or db.lookahead or 200
	local cap = NQ.LogCap()
	-- log quests the plan may have the player abandon (R.FreeableLog): each one the route does not use frees a slot
	-- where the log would overflow (R.FitLog puts the Abandon step there), so the route may count on it. The cap stays
	-- hard for everything the route itself holds
	local freeable = R.FreeableLog(state)
	local unsafe, unplaceable = {}, {}   -- (filled below: log quests the plan cannot take now are not freed for it)
	local function freeIn(r)   -- freeable log quests route r does not use
		local inR, n = {}, 0
		for _, st in ipairs(r) do if st[1] ~= "dungeon" then inR[st[2]] = true end end
		for id in pairs(freeable) do
			if not inR[id] and not unsafe[id] and not unplaceable[id] then n = n + 1 end
		end
		return n
	end
	-- opts.only = {[questID] = true}: the greedy adds only these quests (R.SlotIn: one looted quest into a seed plan)
	local pool = Q
	if opts.only then pool = {}; for id in pairs(opts.only) do pool[id] = Q[id] end end
	-- every quest within the rules may go in, best XP per second first: no bar against grinding (opts.bar: the bar
	-- experiment's, R.X.bar)
	local X = R.X
	local function minRatio(lv)
		if R.nowPlan or opts.all then return -huge end   -- (the dungeon right now, zone by zone: every quest goes in)
		if R.NearOn() then return max(opts.bar or 0, R.NearBar(lv or L)) end   -- (questing mode "Shortest near me")
		if X.minVs then return max(opts.bar or 0, X.minVs * R.GrindRate(lv or L)) end   -- experiment: a weak-quest bar
		return opts.bar or 0
	end
	-- the rank a pick competes by (ratio unless an experiment switch says otherwise)
	local function rankOf(ratio, v, add, at, hi)
		local rk = ratio
		if opts.lambda then rk = v - opts.lambda * max(add, 30) end
		if X.urgency and hi and hi < 90 then rk = rk * (1 + X.urgency * max(0, 1 - (hi - at) / 4)) end
		return rk
	end

	-- per-round route facts: projected level at each stop, turn-in index per quest, log occupancy
	local levels, turnAt, occ, maxOcc, capSlack   -- (capSlack: dungeon priority, R.RunSlack)
	-- the route's quests by monster: pathNpc[npc] = quests whose walk passes it (F.PATH), tgtNpc[npc] = quests with
	-- hunting left that count it (F.TARGETS) - kills on one quest's walk that help another along (R.PathOverlap)
	local pathNpc, tgtNpc = {}, {}
	local curCap = cap   -- the cap for the route as last scanned: its own slots plus the log quests it would free
	local function scan()
		levels, turnAt, occ = {}, {}, {}
		pathNpc, tgtNpc = {}, {}
		curCap = cap + freeIn(route)
		local shared = sharedKillShare(route)
		local lv, used = L, state.logCount or 0
		maxOcc = used
		mountAt = huge
		local serveAt = R.RunServes(route, planned)   -- (several runs of a checked dungeon: which one each quest is in)
		for i, st in ipairs(route) do
			levels[i] = lv
			if mountAt == huge and lv >= NQ.Travel.MOUNT_LEVEL then mountAt = i end
			if st[1] == "dungeon" then
				lv = NQ.AddXP(lv, NQ.DungeonRunXP(st[2], lv))
				for pid in pairs(planned) do
					local pq = Q[pid]
					if pq[F.EIN] == 1 and R.DungeonOf(pq) == st[2] and (not serveAt or (serveAt[pid] or i) == i) then
						lv = NQ.AddXP(lv, NQ.QuestXP(floor(lv), pq[F.QL] > 0 and pq[F.QL] or floor(lv), pq[F.XP], db.restBonus))
						turnAt[pid] = i
					end
				end
			elseif st[1] == "accept" then used = used + 1
				local pq = Q[st[2]]
				for _, g in ipairs((pq and pq[F.PATH] ~= 0 and pq[F.PATH]) or {}) do
					local l = pathNpc[g[1]] or {}; pathNpc[g[1]] = l; l[#l + 1] = st[2]
				end
			elseif st[1] == "obj" and st.rep then   -- reputation farm: its kills' XP
				lv = NQ.AddXP(lv, st.rep[4] * NQ.MobXP(floor(lv), st.repML or 0))
			elseif st[1] == "turnin" then
				local q = Q[st[2]]
				if state.log[st[2]] and not state.logDone[st[2]] then   -- (in the log: its walk is still ahead too)
					for _, g in ipairs((q[F.PATH] ~= 0 and q[F.PATH]) or {}) do
						local l = pathNpc[g[1]] or {}; pathNpc[g[1]] = l; l[#l + 1] = st[2]
					end
				end
				-- turn-in XP plus the quest's kill XP (about 40% of all XP: leaving it out made plans think we stay low)
				local kills = 0
				local left = state.log[st[2]] and leftShare(st[2], q, state.logDone[st[2]]) or 1
				if left > 0 then
					for _, k in ipairs(q[F.KILLS] or {}) do kills = kills + k[1] * NQ.MobXP(floor(lv), k[2]) end
					kills = kills * left
					kills = kills * (1 - (shared[st[2]] or 0))
				end
				if not state.logDone[st[2]] then kills = kills + R.PathReal(q, lv) end   -- (a small share of its walk's kills)
				lv = NQ.AddXP(lv, NQ.QuestXP(floor(lv), q[F.QL] > 0 and q[F.QL] or floor(lv), q[F.XP], db.restBonus) + kills)
				turnAt[st[2]] = i
				used = used - 1
			end
			if st[1] == "obj" and not st.rep and st[5] and st[5][14] == 1 then   -- hunting left: kills on other walks help
				local tq = Q[st[2]]
				for _, t in ipairs((tq and tq[F.TARGETS] ~= 0 and tq[F.TARGETS]) or {}) do
					local l = tgtNpc[t] or {}
					if l[#l] ~= st[2] then l[#l + 1] = st[2] end
					tgtNpc[t] = l
				end
			end
			occ[i] = used
			if used > maxOcc then maxOcc = used end
		end
		levels[#route + 1] = lv
		capSlack = R.Prioritize() and R.RunSlack(route, levels) or nil
	end
	local function logFits(r)   -- quest-log cap along a candidate route (with the log quests it leaves out freed)
		local used, c = state.logCount or 0, cap + freeIn(r)
		for _, st in ipairs(r) do
			if st[1] == "dungeon" then -- no log slot
			elseif st[1] == "accept" then used = used + 1; if used > c then return false end
			elseif st[1] == "turnin" then used = used - 1 end
		end
		return true
	end

	-- the candidate pool: quests in the log, and quests we could pick up (rules, region, prerequisites done or planned)
	R.curLevel, R.curAbove = L, rules.above
	-- reputation the quests in the log must keep (their reputation objectives): {faction = highest target}
	local repKeep = {}
	for lid in pairs(state.log) do
		local lq = Q[lid]
		local rp = lq and lq[F.REP]
		if rp and rp ~= 0 and not skipped[lid] then repKeep[rp[1]] = max(repKeep[rp[1]] or -99999, rp[2]) end
	end
	-- the reputation side of a quest: nil = fine; else a reason it cannot be planned now
	local function repProblem(id, q)
		local rr = q[F.REPREQ]
		if not state.log[id] and rr and rr ~= 0 then   -- standing needed to pick it up
			if rr[1] > 0 and NQ.Rep(rr[1]) < rr[2] then return "repneed" end
			if rr[3] > 0 and NQ.Rep(rr[3]) >= rr[4] then return "repneed" end   -- offered only below it (RequiredMaxRepValue)
		end
		local rp = R.RepPlan(q, L, rules.above)
		if rp == nil then return "rep" end           -- no safe way to reach the standing it needs
		if rp and rp.seconds > (db.repMaxMin or 90) * 60 then return "replong" end   -- hours of one monster: opt-in only
		if rp and (rp.sideLoss or 0) > 0 and repKeep[rp.sideFaction] and rp.sideFaction ~= rp.faction
			and NQ.Rep(rp.sideFaction) - rp.sideLoss < repKeep[rp.sideFaction] then
			return "repconflict"                       -- those kills would cost standing another quest in the log needs
		end
	end
	local function eligible(id, q)
		if planned[id] or done[id] or skipped[id] then return nil end
		local why = repProblem(id, q)
		if why then
			if state.log[id] then unsafe[id] = why end
			return nil
		end
		if state.log[id] then
			-- in the log: same safety rules as a new pickup (no elite/dungeon targets, no monsters above us);
			-- grey monsters are fine here (they only cost value), so no upper level limit
			local fl = q[F.FLAGS]
			if R.DungeonOf(q) then
				if state.logDone[id] then return 0, 99, nil end
				local lo, _, _, runLo = R.Window(q, rules)
				if not lo then return nil end
				return lo, 99, nil, runLo
			end
			-- complete: only its turn-in is left, so elite or dungeon monsters no longer matter (dungeon quests off,
			-- elites off) as long as the turn-in is outside the dungeon
			if state.logDone[id] and q[F.EIN] ~= 1 and not (HasBit(fl, FLAG.diesOnPurpose) and NQ.IsHardcore()) then
				return 0, 99, nil
			end
			-- (a checked dungeon's quest done outside, or an earlier step of its chain: group content like the run)
			local grp = R.NearMust(q) or R.MustFeeder(q) or R.ChainQuest(q)
			if (HasBit(fl, FLAG.eliteTarget) and not R.EliteOn() and not grp) or (HasBit(fl, FLAG.dungeon) and not grp)
				or (HasBit(fl, FLAG.diesOnPurpose) and NQ.IsHardcore()) then
				unsafe[id] = HasBit(fl, FLAG.diesOnPurpose) and "hardcore" or true; return nil
			end
			local lo, _, flo = R.Window(q, rules)
			if not lo then unsafe[id] = true; return nil end
			return lo, 99, flo
		end
		if opts.noDungeons and R.DungeonOf(q) and not R.ChainQuest(q) then return nil end
		if not R.Usable(q) or not inRegion(q, region) then return nil end
		local lo, hi, fl, runLo = R.Window(q, rules)
		if not lo then return nil end
		return lo, hi, fl, runLo
	end
	local cand, shortlist, hubs
	local shortLevel   -- the projected level the shortlist was built at
	local function rescore()
		R.riderRoute = route
		cand = {}
		local anchors = { pos }
		local step = max(1, floor(#route / 12))
		for k = 1, #route, step do anchors[#anchors + 1] = route[k][3] end
		local Lnow = levels and levels[#levels] or L
		shortLevel = Lnow
		local planLevel0 = R.planLevel
		R.planLevel = Lnow   -- kills and danger costed at the level the plan has reached (the quests go in from there)
		-- dungeon priority: a dungeon's quests join one by one only once its run is planned (the bundle brings the run)
		local runIn = R.Prioritize() and {} or nil
		if runIn then for _, st in ipairs(route) do if st[1] == "dungeon" then runIn[st[2]] = true end end end
		for id, q in pairs(pool) do
			tick()
			local lo, hi, fl, runLo = eligible(id, q)
			if lo and runIn and not state.log[id] then
				local d = R.DungeonOf(q)
				if d and not runIn[d] then lo = nil end
			end
			if lo and state.log[id] then
				local e = W(q[F.E])
				if not e or not e[1] or e[1] < 0 then unplaceable[id] = true; lo = nil end   -- no map position for its turn-in
			end
			if lo then
				local ok = prereqsPlanned(q, done, turnAt or {}, state.log)
				local inLog = state.log[id]
				if inLog or (ok and (runLo or lo) <= Lnow + 1 and hi >= L) then   -- (a dungeon quest: by its run's level)
					-- time = travel to its first stop + its stops' work + travel between them: the stops the insertion
					-- will place (only what is left for a quest in the log; a complete one is just its turn-in)
					local stops = questStops(id, q, inLog, state.logDone[id], pos)
					local est, prev = 0, nil
					for _, st in ipairs(stops) do
						if st[3] and st[3][1] and st[3][1] >= 0 then
							if prev then est = est + NQ.Travel.Seconds(prev, st[3]) end
							est = est + st[4]; prev = st[3]
						end
					end
					local first = stops[1] and stops[1][3]
					local near = huge
					if first then for _, a in ipairs(anchors) do near = min(near, NQ.Travel.Seconds(a, first)) end end
					local v = inLog and logValue(id, q, L, db, state.logDone[id], done, planned, fits) or chainValue(id, q, Lnow, fl, db, done, planned, fits)
					cand[#cand + 1] = { id, v / max(near + est, 30), inLog, first, v, est, near }
				end
			end
		end
		R.planLevel = planLevel0
		table.sort(cand, function(a, b) return a[2] > b[2] end)
		-- the best 60 by that estimate, plus every quest in the log (at most 40): those always get the full evaluation
		shortlist = {}
		local nShort = X.short or 60
		for k = 1, #cand do
			if k <= nShort or cand[k][3] then shortlist[#shortlist + 1] = cand[k][1] end
		end
		-- hubs (experiment): grid cells of quest starts; each its best few quests, ranked by their value over the
		-- travel to the cell once plus their own work
		hubs = nil
		if X.hubs or opts.forceHub then
			local G, per = X.hubCell or 1200, X.hubMax or 8
			local cells, list = {}, {}
			for _, c in ipairs(cand) do
				local f = c[4]
				if f and f[1] and f[1] >= 0 and f[2] then
					local key = f[1] .. ":" .. floor(f[2] / G) .. ":" .. floor(f[3] / G)
					local h = cells[key]
					if not h then h = { ids = {}, v = 0, est = 0, near = huge, n = 0, vall = 0 }; cells[key] = h; list[#list + 1] = h end
					h.n, h.vall = h.n + 1, h.vall + c[5]
					if #h.ids < per then
						h.ids[#h.ids + 1] = c[1]; h.v = h.v + c[5]; h.est = h.est + c[6]; h.near = min(h.near, c[7])
					end
				end
			end
			for _, h in ipairs(list) do
				-- ranked by value over time (default), by how many quests it has, or by all its quests' XP
				h.r = X.hubRank == "count" and h.n + h.vall * 1e-9 or X.hubRank == "xp" and h.vall or h.v / max(h.near + h.est, 30)
			end
			table.sort(list, function(a, b) return a.r > b.r end)
			hubs = {}
			local want = max(X.hubs or 0, opts.forceHub or 0)
			for _, h in ipairs(list) do
				if #h.ids >= 2 then hubs[#hubs + 1] = h; if #hubs >= want then break end end
			end
		end
	end

	R.blocked = false
	local sinceRescore = 0
	if opts.seed then
		-- start from a given route (the repaired guide route): drop the quests that no longer fit - done, skipped,
		-- outside this rung's rules or the region, prerequisites not turned in before their pickup, picked up below
		-- their level or above their window, stops out of order - until all that is left fits; then the greedy loop
		-- below fills the gaps and extends it
		route = R.Reglue(opts.seed, state.log)
		R.seedDropped, R.seedWhy, R.seedEx = 0, {}, {}
		local function drop(bad, id, why)
			if not bad[id] then bad[id] = why end
		end
		for _ = 1, 25 do
			scan()
			local first, acc, bad, any, rank = {}, {}, {}, false, {}
			for i, st in ipairs(route) do
				tick()
				local id = st[2]
				if st[1] == "buy" and not R.X.ahLate then
					-- bought anywhere before the turn-in (the quest's level checks go by its other stops)
					if (rank[id] or -1) >= 2 then drop(bad, id, "order"); any = true end
				elseif st[1] ~= "dungeon" then
					if not first[id] then first[id] = i end
					if st[1] == "accept" then acc[id] = i end
					local rk = R.StopRank(st) or 1
					if rk < (rank[id] or -1) then drop(bad, id, "order"); any = true end
					rank[id] = max(rank[id] or -1, rk)
				end
			end
			for id, i0 in pairs(first) do
				tick()
				local q = Q[id]
				local why = (not q or done[id] or skipped[id]) and "done" or (R.DungeonOf(q) and not opts.keepDungeons and "dungeon") or nil
				if not why then
					-- a guide quest fits when any rung of the rule ladder allows it there (the guide was built with that
					-- ladder; cached mode follows it by the same rule: Guide.lua fits())
					local lo, hi = eligible(id, q)
					local rules0 = rules
					for _, rung in ipairs(R.Ladder()) do
						rules = rung
						local l2, h2 = eligible(id, q)
						if l2 then lo, hi = min(lo or l2, l2), max(hi or h2, h2) end
					end
					rules = rules0
					-- opts.trustSeed (R.SlotIn: the plan being followed): its quests stay unless the giver will not offer one
					-- yet (below its required level), whatever this projection makes of its level window
					if opts.trustSeed then lo, hi = lo or 0, 99 end
					if not lo then why = "rules"
					else
						if not state.log[id] then
							local ok, after = prereqsPlanned(q, done, turnAt, state.log, acc[id])
							if not acc[id] then why = "no pickup"
							elseif not ok or acc[id] <= (after or 0) then why = "prerequisite" end
						end
						local need = state.log[id] and lo - 0.05 or max(lo - 0.05, q[F.RL] or 1)
						if opts.trustSeed then need = state.log[id] and 0 or (q[F.RL] or 1) end
						if not why and levels[i0] < need then
							why = "level low"
							if #R.seedEx < 4 then
								R.seedEx[#R.seedEx + 1] = string.format("%s needs %.1f, plan has you %.1f there (guide had %.1f)",
									q[F.NAME], need, levels[i0], route[i0].gl or 0)
							end
						end
						if not why and levels[i0] > hi then why = "level high" end
					end
				end
				if why then drop(bad, id, why); any = true end
			end
			if not any and not logFits(route) then   -- the quest log overflows: give up the latest pickup
				local last
				for id, i in pairs(acc) do if not last or i > acc[last] then last = id end end
				if last then drop(bad, last, "log full"); any = true end
			end
			if not any then
				local set = {}
				for id in pairs(first) do set[id] = true end
				if not R.RouteOk(route, done, state.log, set) then   -- a gated quest not offered at its pickup
					local last
					for id, i in pairs(first) do if gated[id] and (not last or i > first[last]) then last = id end end
					if last then drop(bad, last, "not offered"); any = true end
				end
			end
			if not any then break end
			local r2 = {}
			for _, st in ipairs(route) do
				if st[1] == "dungeon" or not bad[st[2]] then r2[#r2 + 1] = st end
			end
			for _, why in pairs(bad) do R.seedDropped = R.seedDropped + 1; R.seedWhy[why] = (R.seedWhy[why] or 0) + 1 end
			route = R.Reglue(r2, state.log)
		end
		for _, st in ipairs(route) do
			if st[1] ~= "dungeon" and not planned[st[2]] then planned[st[2]] = true; nPlanned = nPlanned + 1 end
		end
		-- runs left without a quest go; dungeon quests done wholly inside a run (no stop of their own) ride along
		local runs, alive = {}, {}
		for id in pairs(planned) do local d = R.DungeonOf(Q[id]); if d then alive[d] = true end end
		for id in pairs(opts.seedPlanned or {}) do
			local d = Q[id] and R.DungeonOf(Q[id])
			if d then alive[d] = alive[d] or false end
		end
		local r2 = {}
		for _, st in ipairs(route) do
			if st[1] ~= "dungeon" or alive[st[2]] ~= nil then r2[#r2 + 1] = st; if st[1] == "dungeon" then runs[st[2]] = true end end
		end
		route = r2
		-- several runs of one dungeon: a run no planned quest is in goes too
		local serveAt = R.RunServes(route, planned)
		if serveAt then
			local used = {}
			for id, i in pairs(serveAt) do if planned[id] then used[i] = true end end
			local per = runsOf(route)
			r2 = {}
			for i, st in ipairs(route) do
				if st[1] ~= "dungeon" or #per[st[2]] == 1 or used[i] then r2[#r2 + 1] = st end
			end
			route = r2
		end
		for id in pairs(opts.seedPlanned or {}) do
			local d = Q[id] and R.DungeonOf(Q[id])
			if d and runs[d] and not planned[id] and not done[id] then planned[id] = true; nPlanned = nPlanned + 1 end
		end
		R.seedKept = nPlanned
		route = R.OneTrip(route, pos)
	end
	scan()
	rescore()
	while nPlanned < lookahead do
		-- (lookahead may be math.huge (R.SlotIn): WoW's string.format refuses %d of inf, so no cap is shown then)
		if lookahead < huge then
			R.progress = { string.format("Choosing quests (%d of up to %d)", nPlanned, lookahead), 0.05 + 0.85 * nPlanned / lookahead }
		else
			R.progress = { string.format("Choosing quests (%d)", nPlanned), 0.5 }
		end
		local best
		-- the choice's value of the quest's walk: XP of the monsters within our levels that block it (R.PathBonus) and the
		-- hunting it saves other planned quests, or they save it (R.PathOverlap), at the plan's pace. The projected XP
		-- and level (R.Play, scan) count only R.PATH_REAL of the first and none of the second.
		local function pathValue(id, q, at)
			local path, tg = q[F.PATH], q[F.TARGETS]
			if (not path or path == 0) and (not tg or tg == 0) then return 0 end
			local excl, saved, seen = {}, 0, {}
			for _, g in ipairs((path ~= 0 and path) or {}) do
				for _, b in ipairs(tgtNpc[g[1]] or {}) do
					if b ~= id and not seen[b] then seen[b] = true; excl[g[1]] = true; saved = saved + R.PathOverlap(q, Q[b], at) end
				end
			end
			seen = {}
			for _, t in ipairs((tg ~= 0 and tg) or {}) do
				for _, a in ipairs(pathNpc[t] or {}) do
					if a ~= id and not seen[a] then seen[a] = true; saved = saved + R.PathOverlap(Q[a], q, at) end
				end
			end
			local rate = max(opts.rate or 0, R.GrindRate(at))
			return R.PathBonus(q, at, excl) + saved * rate * R.PATH_SHARE
		end
		-- insert one quest into route rt; returns r, add, value, level at its start, runAdded (nil if it does not fit;
		-- nil, "log", r when it fits but overflows the quest log)
		local function try(id, rt)
			local q = Q[id]
			local inLog = state.log[id]
			local lo, hi, fl, runLo = eligible(id, q)
			if not lo then return nil end
			local ok, after = true, 0
			if not inLog then ok, after = prereqsPlanned(q, done, turnAt, state.log) end
			if not ok then return nil end
			-- not before the point in the plan where we are high enough for it
			local from = (after or 0) + 1
			-- (the giver does not offer it below its required level: no slack there)
			local need = inLog and lo - 0.05 or max(lo - 0.05, q[F.RL] or 1)
			if levels[min(from, #levels)] < need then
				from = nil
				for i = (after or 0) + 1, #levels do if levels[i] >= need then from = i; break end end
				if not from then return nil end
			end
			-- not offered while a planned quest in its gate's blockActive list is in the log (The Adventurer, the breadcrumb
			-- of The Great Outdoors, handed in to the same NPC): the pickup goes after that quest's turn-in. Without this
			-- the two stops tie at the one NPC, the pickup lands first and R.RouteOk throws the whole insertion away.
			-- A blocker that also closes the quest once done (blockDone: The Hunter's Way and its 844 / 860) is not waited
			-- for: after its turn-in the quest is gone for good
			local g = not inLog and gateOf(q)
			if g and #g[2] > 0 then
				local block, closes = {}, {}
				for _, x in ipairs(g[1] or {}) do closes[x] = true end
				for _, x in ipairs(g[2]) do if not closes[x] and (planned[x] or state.log[x]) then block[x] = true end end
				if next(block) then
					for i = #rt, 1, -1 do
						local st = rt[i]
						if st[1] == "turnin" and block[st[2]] then from = max(from, i + 1); break end
					end
				end
			end
			local runFrom, runTo   -- a dungeon quest: the run where the plan reaches the level its monsters need
			if runLo and not state.logDone[id] and not R.RunDone(id) then
				for i = 1, #levels do if levels[i] >= runLo - 0.05 then runFrom = i; break end end
				if not runFrom then return nil end
				-- (the dungeon right now: the run may come anywhere after its quests are in hand)
				if not R.nowPlan then for i = runFrom, #levels do if levels[i] >= runLo + 1 then runTo = i; break end end end
			end
			-- its kills and danger are costed at the level it is done at, as its XP is: first at the level the plan has
			-- reached (most quests go in near its end), again at the level it landed at when that is another one (the
			-- plan's starting level made level-6 Wendigos at a projected 7 cost 88 minutes, as if fought at level 1)
			local planLevel0 = R.planLevel
			local lvIns = max(levels[#levels] or L, need)
			R.planLevel = lvIns
			-- the index in rt (levels) of r[i], counted without the Auction House trip: it may have moved (nil: no trip)
			local function lvIndex(r, i)
				local n, trip = 1, false
				for j, st in ipairs(r) do
					if st.ahBuy then trip = true
					elseif j < i and (st[1] == "dungeon" or st[2] ~= id) then n = n + 1 end
				end
				if not trip then return nil end
				for j, st in ipairs(rt) do
					if not st.ahBuy then n = n - 1; if n == 0 then return j end end
				end
				return #rt + 1
			end
			local r, add, first, last, runAdded = insertQuest(rt, id, q, inLog, state.logDone[id], pos, from, runFrom, runTo)
			if r then
				local lvAt = levels[min(first and lvIndex(r, first) or first or from, #levels)] or L
				if floor(lvAt) ~= floor(lvIns) then
					R.planLevel = lvAt
					r, add, first, last, runAdded = insertQuest(rt, id, q, inLog, state.logDone[id], pos, from, runFrom, runTo)
				end
			end
			R.planLevel = planLevel0
			if not r and inLog then unplaceable[id] = true end
			if not r then return nil end
			-- log full (maxOcc: the route as last scanned). A freeable log quest taken into the route is one slot less to free
			local fr = inLog and freeable[id] and not unsafe[id] and not unplaceable[id]
			if not ((inLog and not fr) or maxOcc < curCap - (fr and 1 or 0) or logFits(r)) then R.blocked = true; return nil, "log", r end
			local at = levels[min(first and lvIndex(r, first) or first or from, #levels)] or L
			if at < need or at > hi then return nil end
			if capSlack and not R.CapOk(r, last, q, at, capSlack) then return nil end   -- would outlevel a run
			if runLo then   -- a dungeon quest: picked up from its required level, but the run comes in its monsters' window
				local did = R.DungeonOf(q)
				local ri = did and runAt(r, did)
				local sv = ri and R.RunServes(r, { [id] = true }, planned)
				if sv and sv[id] then ri = sv[id] end
				if ri then
					local k = 0   -- (this quest's stops before the run add no XP: the run's level is the route's there)
					for j = 1, ri - 1 do if r[j][2] == id and r[j][1] ~= "dungeon" then k = k + 1 end end
					local lr = levels[min(lvIndex(r, ri) or ri - k, #levels)] or L
					if lr < runLo - 0.05 or lr > hi then return nil end
				end
			end
			if gated[id] then   -- offered at its accept, and nothing planned closes another planned quest too early
				local was = planned[id]; planned[id] = true
				local okR = R.RouteOk(r, done, state.log, planned)
				planned[id] = was
				if not okR then return nil end
			end
			local planLevel1 = R.planLevel
			R.planLevel = max(at, L)   -- (the chain's follow-ups costed at that level too)
			local v = inLog and logValue(id, q, at, db, state.logDone[id], done, planned, fits) or chainValue(id, q, max(at, L), fl, db, done, planned, fits)
			R.planLevel = planLevel1
			if runAdded then v = v + NQ.DungeonRunXP(R.DungeonOf(q), at) end   -- the run's kill XP comes with it
			-- shared kills: their XP is already counted with the other quest (the cost was cut the same way)
			local work, saved = 0, 0
			for k = first or 1, last or #r do
				local st = r[k]
				if st[2] == id and st[1] == "obj" then
					work = work + (st.full or st[4])
					if st.glued then saved = saved + st.full - st[4] end
				end
			end
			if saved > 0 then
				local kills = 0
				for _, k in ipairs(q[F.KILLS] or {}) do kills = kills + k[1] * NQ.MobXP(floor(at), k[2]) end
				if inLog then kills = kills * leftShare(id, q, state.logDone[id]) end
				v = v - kills * saved / max(work, 1)
			end
			if not runLo and not state.logDone[id] then v = v + pathValue(id, q, at) end
			return r, add, v, at, runAdded, hi
		end
		-- a hub's quests inserted one after another (best first): the prefix with the best combined ratio (2+ quests)
		local function bundle(h)
			local rt, addT, valT, got, firstAt, bestK = route, 0, 0, {}, nil, nil
			for _, qid in ipairs(h.ids) do
				if not planned[qid] then
					local r, add, v, at, runAdded = try(qid, rt)
					if r and not runAdded then
						rt, addT, valT = r, addT + add, valT + v
						got[#got + 1] = qid; firstAt = firstAt or at
						local ratio = valT / max(addT, 30)
						if #got >= 2 and (not bestK or ratio > bestK[1]) and logFits(rt) then
							local ids = {}
							for k = 1, #got do ids[k] = got[k] end
							bestK = { ratio, ids, rt, addT, firstAt, valT }
						end
					end
				end
			end
			return bestK
		end
		local forced = false
		if opts.forceHub and not opts.forcedDone then   -- pilot: this plan opens with that hub, whatever its ratio
			opts.forcedDone = true
			local h = hubs and hubs[opts.forceHub]
			local b = h and bundle(h)
			if not b then R.forceMissing = true; break end
			best = { b[1], b[2], b[3], b[4], b[1], kind = "pilotHub" }
			forced = true
		end
		local prio = R.Prioritize()
		local P = prio and { route = function() return route end, setRoute = function(r) route = r; scan() end, try = try,
			level = function(i) return levels[i] end, endLevel = function() return levels[#levels] end, rules = rules,
			done = done, planned = planned, skipped = skipped, log = state.log, logCount = state.logCount or 0, cap = curCap, L = L,
			routeOk = function(r, ids, out)   -- every pickup offered and at its level, with ids planned and out not
				local was = {}
				for _, id in ipairs(ids) do was[id] = planned[id]; planned[id] = true end
				for _, id in ipairs(out) do was[id] = planned[id]; planned[id] = nil end
				local ok = R.RouteOk(r, done, state.log, planned, L, state.logDone)
				for id, w in pairs(was) do planned[id] = w end
				return ok
			end }
		-- dungeon priority: a checked dungeon ("Prioritize specific dungeons") comes before any ordinary pick
		local dungeonsOk = R.DungeonsOn() and not opts.noDungeons and not forced and not opts.only
		local function mustPass()
			local b = prio and dungeonsOk and R.MustPick(P)
			if b then best = { b[1], b[2], b[3], b[4], huge, kind = "must", culled = b[7] } end
		end
		mustPass()
		if best and best.kind == "must" then forced = true end   -- (nothing else is weighed this round)
		-- the best single pick on route rt from the shortlist: {ratio, {id}, r, add, rk, v}; into cands (when given) every
		-- pick that beats the bar
		local function bestSingle(rt, cands)
			local b
			for _, id in ipairs(shortlist) do
				if not planned[id] then
					local r, add, v, at, runAdded, hi = try(id, rt)
					if r and not (runAdded and R.Prioritize()) then   -- (dungeon priority: runs come only with their bundle)
						local ratio = v / max(add, 30)
						-- a run is a big block of time: it must beat the pace we level at by questing (opportunity cost)
						if runAdded and ratio < (opts.rate or 0) then ratio = -1 end
						local rk = rankOf(ratio, v, add, at, hi)
						rk = noise > 0 and rk * (1 + noise * opts.rng()) or rk
						if R.nowPlan and R.nowFeeds[id] then rk = rk + 1e9 end   -- (the dungeon right now: earlier chain steps first)
						if ratio >= minRatio(at) then
							local c = { ratio, { id }, r, add, rk, v }
							if cands then cands[#cands + 1] = c end
							if not b or rk > b[5] then b = c end
						end
					end
				end
			end
			return b
		end
		-- rollout (experiment, X.rollout = k): the k best first picks each followed by X.rollDepth (2) more plain greedy
		-- picks; the first pick of the sequence with the best value over added time is taken (only that one: the next
		-- round looks again). It keeps the first pick's own rank against hub and dungeon bundles.
		local rollK = X.rollout and not forced and not opts.only and not R.nowPlan and X.rollout or 0
		local cands = rollK > 1 and {} or nil
		local single = not forced and bestSingle(route, cands)
		if single and cands and #cands > 1 then
			table.sort(cands, function(a, b) return a[5] > b[5] end)
			-- (the trial tries leave no trace: the log-full flag and unplaceable marks are put back as they were)
			local route0, depth, blocked0, unpl0 = route, X.rollDepth or 2, R.blocked, {}
			for id, v in pairs(unplaceable) do unpl0[id] = v end
			local bestSeq, bestC
			for k = 1, min(rollK, #cands) do
				local c = cands[k]
				local vT, addT, got = c[6], c[4], {}
				route = c[3]; planned[c[2][1]] = true; scan()
				for _ = 1, depth do
					local n = bestSingle(route)
					if not n then break end
					vT, addT = vT + n[6], addT + n[4]
					got[#got + 1] = n[2][1]
					route = n[3]; planned[n[2][1]] = true; scan()
				end
				planned[c[2][1]] = nil
				for _, g in ipairs(got) do planned[g] = nil end
				local s = vT / max(addT, 30)
				if not bestSeq or s > bestSeq then bestSeq, bestC = s, c end
			end
			route = route0; scan()
			R.blocked = blocked0
			for id in pairs(unplaceable) do unplaceable[id] = unpl0[id] end
			R.picks.rollChanged = (R.picks.rollChanged or 0) + (bestC ~= single and 1 or 0)
			R.picks.rollRounds = (R.picks.rollRounds or 0) + 1
			single = { bestC[1], bestC[2], bestC[3], bestC[4], single[5] }
		end
		if single and (not best or single[5] > best[5]) then best = { single[1], single[2], single[3], single[4], single[5] } end
		-- dungeons without a run in the plan: every eligible quest of the dungeon + one run, judged together (the first
		-- quest alone would have to pay for the whole run while the others ride along almost free)
		local runIn = {}
		for _, st in ipairs(route) do if st[1] == "dungeon" then runIn[st[2]] = true end end
		-- every dungeon with a quest that fits the plan's level span (distant quest givers rarely reach the shortlist)
		for _, h in ipairs((X.hubs and not forced and hubs) or {}) do
			local b = bundle(h)
			if b then
				local rk = rankOf(b[1], b[6], b[4], b[5], nil)
				rk = noise > 0 and rk * (1 + noise * opts.rng()) or rk
				if b[1] >= minRatio(b[5]) and (not best or rk > best[5]) then best = { b[1], b[2], b[3], b[4], rk, kind = "hub" } end
			end
		end
		local function dungeonPass(force)
			for did in pairs((dungeonsOk and not forced) and NQ.W.dungeons or {}) do
				local fits = false
				if not runIn[did] and not (prio and (R.DungeonCap(did) < L or R.IsMust(did))) then
					tick()
					for _, qid in ipairs(R.QuestsOfDungeon(did)) do
						if not planned[qid] and not done[qid] and Q[qid] and R.Usable(Q[qid]) then
							local lo, hi, _, runLo = R.Window(Q[qid], rules)
							if lo and (runLo or lo) <= levels[#levels] + 1 and hi >= L then fits = true; break end
						end
					end
				end
				if fits and prio then   -- dungeon priority: as many of its quests as fit, ranked above ordinary picks
					local b = R.PriorityBundle(P, did, force)
					if b and #b[2] > 0 then
						local rk = rankOf(b[1], b[6], b[4], b[5], nil) * R.PRIORITY_BOOST
						for _, qid in ipairs(b[2]) do if state.log[qid] then rk = rk * R.PRIORITY_STICKY; break end end
						rk = noise > 0 and rk * (1 + noise * opts.rng()) or rk
						if not best or rk > best[5] then best = { b[1], b[2], b[3], b[4], rk, kind = "dungeon", culled = b[7] } end
					end
				elseif fits then
					local qs = {}
					for _, qid in ipairs(R.QuestsOfDungeon(did)) do
						if not planned[qid] and not done[qid] and not skipped[qid] then qs[#qs + 1] = qid end
					end
					table.sort(qs, function(a, b) return (Q[a][F.XP] or 0) > (Q[b][F.XP] or 0) end)
					local rt, addT, valT, got, firstAt = route, 0, 0, {}, nil
					for _, qid in ipairs(qs) do
						local r, add, v, at = try(qid, rt)
						if r then rt, addT, valT = r, addT + add, valT + v; got[#got + 1] = qid; firstAt = firstAt or at end
					end
					if #got > 0 then
						local ratio = valT / max(addT, 30)
						local rk = rankOf(ratio, valT, addT, firstAt, nil)
						rk = noise > 0 and rk * (1 + noise * opts.rng()) or rk
						if ratio >= minRatio(firstAt) and ratio >= (opts.rate or 0) and (not best or rk > best[5]) then
							best = { ratio, got, rt, addT, rk, kind = "dungeon" }
						end
					end
				end
			end
		end
		dungeonPass(false)
		-- nothing else to pick: a dungeon need not wait for the level its last quests open at (the plan would end
		-- short of it), it goes with the quests whose run level is reached
		-- (a checked dungeon still waits: it goes with all its quests, in a later plan if this one ends short of them)
		if not best and prio then dungeonPass(true) end
		if not best then
			if sinceRescore == 0 then break end
			rescore(); sinceRescore = 0          -- the shortlist ran dry: look again from the plan's end state
		else
			route = best[3]
			local kind = best.kind or "single"
			R.picks[kind] = (R.picks[kind] or 0) + 1
			R.picks[kind .. "Quests"] = (R.picks[kind .. "Quests"] or 0) + #best[2]
			for _, pid in ipairs(best[2]) do planned[pid] = true; nPlanned = nPlanned + 1 end
			for _, cid in ipairs(best.culled or {}) do   -- made room in the log for a dungeon's quests
				if planned[cid] then planned[cid] = nil; nPlanned = nPlanned - 1 end
			end
			scan()
			sinceRescore = sinceRescore + 1
			-- follow-ups opened, level moved on (the dungeon right now: every pick, the next chain step comes first).
			-- The shortlist is rebuilt at once when the pick opens a follow-up quest or the projected level has moved a
			-- quarter level since it was built: quests that just became available compete from the next pick on (a
			-- list built before Dwarven Outfitters was planned hid A New Threat and sent the plan to Northshire)
			local stale = levels and shortLevel and levels[#levels] >= shortLevel + 0.25
			if not stale and X.shortFresh ~= false then
				for _, pid in ipairs(best[2]) do
					for _, f in ipairs(followups[pid] or {}) do
						if pool[f] and not planned[f] and not done[f] then stale = true; break end
					end
					if stale then break end
				end
			elseif X.shortFresh == false then stale = false end
			if stale or sinceRescore >= (R.nowPlan and 1 or 10) then rescore(); sinceRescore = 0 end
		end
	end
	-- quests in the log that did not earn a place: tell the player they can drop them
	R.dropped = {}
	for id in pairs(state.log) do
		if Q[id] and not planned[id] and not skipped[id] then
			local u = unsafe[id]
			R.dropped[#R.dropped + 1] = { id, (u == "hardcore" or u == "rep" or u == "repconflict" or u == "repneed" or u == "replong") and u
				or u and "unsafe" or unplaceable[id] and "place" or "value" }
		end
	end
	R.AssignRiders(route, state.log)
	-- which planned quests each run serves (shown on the run step)
	R.runQuests = {}
	for pid in pairs(planned) do
		local did = R.DungeonOf(Q[pid])
		if did and not state.logDone[pid] and not R.RunDone(pid) then
			R.runQuests[did] = R.runQuests[did] or {}
			table.insert(R.runQuests[did], pid)
		end
	end
	R.MustMissing({ route = route, planned = planned, done = done, skipped = skipped, log = state.log, turnAt = turnAt,
		rules = rules })
	R.progress = { "Tidying the route", 0.95 }
	-- the tidy pass may move an accept earlier: still offered there, and not below its required level
	mountAt = huge
	route = improve(R.OneTrip(route, pos), pos, function(r) return R.RouteOk(r, done, state.log, planned, L, state.logDone) end)
	return R.OneTrip(route, pos)
end

-- Log quests the plan may have the player abandon when the log would overflow: in the log, not kept by the player
-- (Skip on an Abandon step), not dungeon quests and not elite/group quests (kept for groups, like dungeons).
-- Returns {[questID] = true}
function R.FreeableLog(state)
	local Q, keep = NQ.Q, NQ.char.keepInLog or {}
	local out = {}
	for id in pairs(state.log or {}) do
		local q = Q[id]
		if q and not keep[id] and not R.DungeonOf(q) and not HasBit(q[F.FLAGS], FLAG.eliteTarget) then out[id] = true end
	end
	return out
end

-- Fit the finished route to the quest log cap. The planner counted on freeing slots by abandoning log quests it does
-- not use (R.FreeableLog); here, walking the route, each pickup that would take the log past the cap gets one of those
-- abandoned right before it: quests the player skipped for good first, then the least valuable, quests in a chain
-- toward a dungeon last. Only as many as the route needs, each where its slot is needed (nothing up front "to make
-- room"). Should no such quest be left (later passes may have used one), the quest that is worth least to the route at
-- that point goes - its stops and its follow-ups in the route - by what it adds: its XP less the route's XP per second
-- over the time it takes. Returns the route and {[stop index] = {{questID, why}, ...}} (why: "skipped", "dungeon", "")
function R.FitLog(route, state)
	local db, Q = NQ.db, NQ.Q
	local cap = NQ.LogCap()
	local skipped = NQ.char.skipped or {}
	if not followups then buildFollowups() end
	local bad = {}   -- log quests the plan left out for a reason other than their value: not abandoned for it
	for _, d in ipairs(R.dropped or {}) do if d[2] ~= "value" then bad[d[1]] = true end end
	local fits
	for _ = 1, 40 do
		local inR = {}
		for _, st in ipairs(route) do if st[1] ~= "dungeon" then inR[st[2]] = true end end
		local list = {}
		for id in pairs(R.FreeableLog(state)) do
			if not inR[id] and not bad[id] then
				if skipped[id] then list[#list + 1] = { id, "skipped", -1, 0 }
				else
					fits = fits or fitsFor(R.Ladder()[1], nil, skipped, state.log)
					local chain = NQ.DungeonChain[id] and true or false
					list[#list + 1] = { id, chain and "dungeon" or "", chain and 1 or 0,
						logValue(id, Q[id], state.level, db, state.logDone[id], state.completed, nil, fits) }
				end
			end
		end
		table.sort(list, function(a, b)
			if a[3] ~= b[3] then return a[3] < b[3] end   -- skipped first, dungeon chains last
			if a[4] ~= b[4] then return a[4] < b[4] end   -- then the least XP first
			return a[1] < b[1]
		end)
		local at, used, k, over = {}, state.logCount or 0, 1, nil
		for i, st in ipairs(route) do
			tick()
			if st[1] == "accept" then
				used = used + 1
				if used > cap then
					local a = list[k]
					if not a then over = i; break end
					k = k + 1
					at[i] = at[i] or {}
					at[i][#at[i] + 1] = { a[1], a[2] }
					used = used - 1
				end
			elseif st[1] == "turnin" then used = used - 1 end
		end
		if not over then return route, at end
		-- nothing left to abandon: take out the quest worth least to the route among those holding a slot there
		local open = {}
		for id in pairs(state.log) do if inR[id] then open[id] = true end end
		for i = 1, over do
			local st = route[i]
			if st[1] == "accept" then open[st[2]] = true elseif st[1] == "turnin" then open[st[2]] = nil end
		end
		local function without(id)   -- the route without id and its follow-ups in it
			local gone, todo = { [id] = true }, { id }
			while #todo > 0 do
				local x = table.remove(todo)
				for _, f in ipairs(followups[x] or {}) do
					if inR[f] and not gone[f] then gone[f] = true; todo[#todo + 1] = f end
				end
			end
			local r2 = {}
			for _, st in ipairs(route) do if st[1] == "dungeon" or not gone[st[2]] then r2[#r2 + 1] = st end end
			return R.Reglue(r2, state.log), gone
		end
		local full = R.Play(route, state, R.runQuests)
		local tEnd, xEnd = full[#full] and full[#full][1] or 0, full[#full] and full[#full][2] or 0
		local rate = tEnd > 0 and xEnd / tEnd or 0
		local pick, pickR, pickCost
		for id in pairs(open) do
			local q = Q[id]
			if q and not R.DungeonOf(q) and not NQ.DungeonChain[id] and not (NQ.char.keepInLog or {})[id] then
				local r2, gone = without(id)
				local ok = true
				for g in pairs(gone) do if Q[g] and R.DungeonOf(Q[g]) then ok = false; break end end
				if ok then
					local c = R.Play(r2, state, R.runQuests)
					local t2, x2 = c[#c] and c[#c][1] or 0, c[#c] and c[#c][2] or 0
					local cost = (xEnd - x2) - rate * (tEnd - t2)   -- what the route loses without it
					if not pickCost or cost < pickCost or (cost == pickCost and id < pick) then pick, pickR, pickCost = id, r2, cost end
				end
			end
		end
		if not pick then return route, at end   -- (nothing that may go: the route stays as it is)
		R.Debug("quest log: %s taken out of the route to keep the log under %d (worth %.0f XP to it)",
			Q[pick][F.NAME] or tostring(pick), cap, pickCost)
		route = pickR
	end
	return route, {}
end

-- the finished route as step rows: fitted to the quest log first (R.FitLog), its Abandon steps where their slots are
-- needed
function R.Finish(route, state)
	local at
	R.AssignRiders(route, state.log)
	if R.AhTrips(route) > 1 then route = R.OneTrip(route, state.pos) end   -- (a zone plan's two parts, each with its own)
	route, at = R.FitLog(route, state)
	return route, R.ToSteps(route, state, at)
end

-- Full plan with the rule ladder. Returns steps (route rows like the cached route) or a grind step.
-- the rule ladder: the player's rules, never loosened (the guard distance and the top monster level are walls; only
-- the fallback, when no quest fits at all, lowers the low limit: R.FallbackRules)
function R.Ladder()
	local db = NQ.db
	return { { above = db.above, below = db.below, guard = db.guard } }
end
-- the fallback's rules: the player's, with monsters of any level below allowed (safer, only less XP)
function R.FallbackRules(base)
	return { above = base.above, below = 99, guard = base.guard }
end

-- grinding XP/s at level L (2.2 kills a minute of monsters 2 levels below: the same model the guide builder plays)
function R.GrindRate(L)
	L = floor(L)
	return NQ.MobXP(L, max(1, L - 2)) * 2.2 / 60
end

-- play a plan forward from the state: each leg by travel or the hearthstone (when off cooldown), work time, kill XP at
-- the objective stops (each its share of the quest's kills by work; a glued stop only its extra kills), quest XP at
-- turn-ins, run XP (and inside turn-ins) at dungeon stops. Returns cumulative {{seconds, xp}, ...}. Kill XP lands where
-- the kills happen, so a cut at any time T sees the XP earned by then (comparing plans at a fixed time ahead).
function R.Play(route, state, runQuests)
	local db, Q = NQ.db, NQ.Q
	local L, t, pos, xp, out = state.level, 0, state.pos, 0, {}
	local hsIn = NQ.state.hsReady and 0 or max(0, (NQ.state.hsReadyAt or 0) - GetTime())
	local bind = NQ.state.bind
	local work = {}
	for _, st in ipairs(route) do
		if st[1] == "obj" and not st.rep then work[st[2]] = (work[st[2]] or 0) + (st.full or st[4]) end
		-- an item bought instead of farmed: its share of the kills is never earned (but still counts in the whole)
		if st[1] == "buy" and st.farmWork then work[st[2]] = (work[st[2]] or 0) + st.farmWork end
	end
	local function killXP(q, id, lv)
		if state.logDone[id] then return 0 end
		local k = 0
		for _, kk in ipairs(q[F.KILLS] or {}) do k = k + kk[1] * NQ.MobXP(floor(lv), kk[2]) end
		return k * (state.log[id] and leftShare(id, q, state.logDone[id]) or 1)
	end
	local runIds = {}
	for _, ids in pairs(runQuests or {}) do for _, id in ipairs(ids) do runIds[id] = true end end
	local serveAt = R.RunServes(route, runIds)   -- (several runs of one dungeon: which run each quest is in)
	for i, st in ipairs(route) do
		tick()
		local leg = NQ.Travel.SecondsAt(pos, st[3], L)   -- mounted once the projected level reaches 40
		if bind and t >= hsIn then
			local h = NQ.Travel.HS_CAST + NQ.Travel.SecondsAt(bind, st[3], L)
			if h + 60 < leg then leg, hsIn = h, t + 3600 end
		end
		t = t + leg + st[4] - (1 - R.DANGER_REAL) * (st.danger or 0); pos = st[3]
		local dxp = 0
		local q = Q[st[2]]
		if st[1] == "obj" and st.rep then   -- reputation farm: its kills' XP (the greedy values it the same way)
			dxp = st.rep[4] * NQ.MobXP(floor(L), st.repML or 0)
		elseif st[1] == "obj" and q and not st.rep and work[st[2]] then
			local full = st.full or st[4]
			dxp = killXP(q, st[2], L) * full / max(work[st[2]], 1) * (st.glued and st[4] / full or 1)
		elseif st[1] == "turnin" and q then
			dxp = NQ.QuestXP(floor(L), q[F.QL] > 0 and q[F.QL] or floor(L), q[F.XP], db.restBonus)
			if not work[st[2]] then dxp = dxp + killXP(q, st[2], L) end   -- no objective stop left: kills come with it
			if not state.logDone[st[2]] then dxp = dxp + R.PathReal(q, L) end   -- a small share of its walk's kills
		elseif st[1] == "dungeon" then
			dxp = NQ.DungeonRunXP(st[2], L)
			for _, qid in ipairs(R.RunList(route, i, serveAt, runQuests)) do
				local rq = Q[qid]
				if rq and rq[F.EIN] == 1 then dxp = dxp + NQ.QuestXP(floor(L), rq[F.QL] > 0 and rq[F.QL] or floor(L), rq[F.XP], db.restBonus) end
			end
		end
		xp = xp + dxp
		if dxp > 0 then L = NQ.AddXP(L, dxp) end
		out[#out + 1] = { t, xp, L }   -- seconds, XP and projected level at the end of the stop
	end
	return out
end

local function xpAt(curve, T)
	local pt, px = 0, 0
	for _, c in ipairs(curve) do
		if c[1] >= T then return px + (c[2] - px) * (c[1] > pt and (T - pt) / (c[1] - pt) or 1) end
		pt, px = c[1], c[2]
	end
	return px
end

-- projected XP SCORE_HOURS ahead when a plan is played from this state; a plan that ends sooner is followed by
-- grinding at the level it ends on. Forward only (static quest/monster XP and travel times, no past pace).
R.SCORE_HOURS = 6
R.DANGER_REAL = 0.3   -- share of a danger charge that is real time (detours, extra pulls)
-- XP from grinding `secs` seconds from level L, levelling up as it goes (10-minute steps): at one fixed rate, a short
-- plan ending at a low level would be followed by hours of low-level grinding at its rate and could outscore questing
local function grindXP(L, secs)
	local x = 0
	while secs > 0 do
		local dt = min(600, secs)
		local g = R.GrindRate(L) * dt
		x, L, secs = x + g, NQ.AddXP(L, g), secs - dt
	end
	return x
end

local function scoreAt(c, state, T)
	if #c == 0 then return grindXP(state.level, T) end
	local x, e = xpAt(c, T), c[#c]
	if e[1] < T then
		local g = grindXP(NQ.AddXP(state.level, e[2]), T - e[1])
		-- experiment: the plan's own pace carries on past its end (when better than grinding)
		if R.X.tailOwn and e[1] > 0 then g = max(g, R.X.tailOwn * e[2] / e[1] * (T - e[1])) end
		x = x + g
	end
	return x
end

local function scoreCurve(c, state)
	local T = R.SCORE_HOURS * 3600
	local x = scoreAt(c, state, T)
	if R.X.smooth then   -- experiment: the mean of three horizons, each scaled to T
		x = (x + scoreAt(c, state, T / 2) * 2 + scoreAt(c, state, T * 2) / 2) / 3
	end
	return x
end

function R.Score(route, state, runQuests)
	local T = R.SCORE_HOURS * 3600
	local c = R.Play(route, state, runQuests)
	local x = scoreAt(c, state, T)
	if R.X.smooth then   -- experiment: the mean of three horizons, each scaled to T
		x = (x + scoreAt(c, state, T / 2) * 2 + scoreAt(c, state, T * 2) / 2) / 3
	end
	return x, #c > 0 and c[#c][1] or 0
end

-- With dungeons on: plan the questing-only alternative from this state, plan again with runs allowed (a run must beat
-- the alternative's XP/s), then play both forward and keep the one with more XP by the time the shorter one ends (a run
-- displaces the rest of the plan). No questing alternative: the plan with runs must beat grinding.
function R.PlanPair(state, rules, region)
	R.lastOpts = {}   -- how the returned plan was built: ruin-and-recreate rebuilds it the same way
	if not R.DungeonsOn() then return R.PlanWindow(state, rules, region) end
	if R.Prioritize() then return R.PlanWindow(state, rules, region) end   -- runs need not beat questing: no comparison
	local base = R.PlanWindow(state, rules, region, { noDungeons = true })
	local bDrop, bRun, bBlocked = R.dropped, R.runQuests, R.blocked
	local bc = R.Play(base, state, bRun)
	local rate = (#bc > 0 and bc[#bc][1] > 0) and bc[#bc][2] / bc[#bc][1] or R.GrindRate(state.level)
	R.stage = (R.stage or "") .. ", with dungeon runs"
	local with = R.PlanWindow(state, rules, region, { rate = rate })
	R.lastOpts = { rate = rate }
	local hasRun = false
	for _, st in ipairs(with) do if st[1] == "dungeon" then hasRun = true; break end end
	if not hasRun then return with end
	local wc = R.Play(with, state, R.runQuests)
	local keep
	if #bc > 0 then
		local T = min(wc[#wc][1], bc[#bc][1])
		keep = xpAt(wc, T) >= xpAt(bc, T)
	else
		keep = #wc > 0 and wc[#wc][2] / max(wc[#wc][1], 1) >= R.GrindRate(state.level)
	end
	if keep then return with end
	R.dropped, R.runQuests, R.blocked = bDrop, bRun, bBlocked
	R.lastOpts = { noDungeons = true }
	return base
end

-- The guide route (Data/Route_*.lua, built offline with ruin-and-recreate) as a seed for this character: start where
-- the guide is about 2 levels below us (quests we skipped there may still pay), take its next `lookahead` quests in
-- the guide's order, leave out what we completed or skipped and dungeon quests (their runs are planned live), and
-- rebuild each quest's stops from our state (only what is left for a quest in the log). PlanWindow then drops what
-- does not fit and fills the gaps greedily. Returns seed stops and {entry, entryLevel, quests} or nil.
R.SEED_LEVELS = 3
function R.CachedSeed(state)
	local rows = NQ.Route
	if not rows or #rows == 0 then return nil end
	local entry
	for i, s in ipairs(rows) do if (s[6] or 0) >= state.level - 2 then entry = i; break end end
	if not entry then return nil end
	local out, kept, considered = R.SeedFromRows(rows, entry, state.level + R.SEED_LEVELS, state)
	return out, { entry = entry, entryLevel = rows[entry][6] or 0, quests = kept, considered = considered }
end

-- Step rows (a guide route's, or a live plan's G.steps: the format R.ToSteps makes) from index i0, up to the row whose
-- level passes maxLevel (nil: all), as seed stops for PlanWindow: each quest's stops rebuilt from this state (only what
-- is left for a quest in the log) at the rows where the rows have them. Completed, skipped and dungeon quests are left
-- out. Returns seed stops, quests kept, quests considered.
function R.SeedFromRows(rows, i0, maxLevel, state)
	local STEP = NQ.STEP
	local info, order, cap = {}, {}, NQ.db.lookahead or 200
	for i = i0, #rows do
		local s = rows[i]
		if maxLevel and (s[6] or 0) > maxLevel then break end   -- the guide's next few levels; greedy extends it
		local t, id = s[1], s[2]
		if t == STEP.ACCEPT or t == STEP.OBJ or t == STEP.TURNIN or t == STEP.BUY then
			local e = info[id]
			if not e and #order < cap then e = { obj = {}, buy = {} }; info[id] = e; order[#order + 1] = id end
			if e then
				if t == STEP.ACCEPT then e.acc = e.acc or i
				elseif t == STEP.TURNIN then e.turn = e.turn or i
				elseif t == STEP.BUY then e.buy[#e.buy + 1] = i   -- (apart: a buy may come before the accept)
				else e.obj[#e.obj + 1] = i end
			end
		end
	end
	local seed, kept = {}, 0
	for _, id in ipairs(order) do
		local q, e = NQ.Q[id], info[id]
		local inLog = state.log[id]
		if q and e.turn and (inLog or e.acc) and not state.completed[id] and not (state.skipped or NQ.char.skipped)[id] and not R.DungeonOf(q) then
			local used, k = {}, 0
			for _, st in ipairs(questStops(id, q, inLog, state.logDone[id], state.pos)) do
				local at
				if st[1] == "accept" then at = e.acc
				elseif st[1] == "turnin" then at = e.turn
				elseif st[1] == "buy" then   -- the buy row of the same item, else the next unused buy row (any time
					-- before the turn-in: buys may come before the accept)
					local item = st[5] and st[5][8]
					if item then for _, ri in ipairs(e.buy) do if not used[ri] and rows[ri][12] == item then at = ri; break end end end
					if not at then for _, ri in ipairs(e.buy) do if not used[ri] then at = ri; break end end end
					if at then used[at] = true else at = e.turn - 0.5 end
				else   -- the objective row of the same objective (by name), else the next unused one; never before the
					-- accept (a buy row placed ahead of it once took an objective there and the quest fell out of the plan)
					local name, after = st[5] and st[5][12], (not inLog and e.acc) or 0
					if name and name ~= "" then
						for _, ri in ipairs(e.obj) do if not used[ri] and ri > after and rows[ri][15] == name then at = ri; break end end
					end
					if not at then for _, ri in ipairs(e.obj) do if not used[ri] and ri > after then at = ri; break end end end
					if at then used[at] = true else at = e.turn - 0.5 end
				end
				k = k + 1
				st.gl = rows[floor(at)] and rows[floor(at)][6]   -- the rows' level there (debug lines)
				seed[#seed + 1] = { at, k, st }
			end
			kept = kept + 1
		end
	end
	table.sort(seed, function(a, b) if a[1] ~= b[1] then return a[1] < b[1] end return a[2] < b[2] end)
	local out = {}
	for i, x in ipairs(seed) do out[i] = x[3] end
	return out, kept, #order
end

-- A looted item starts quest `id`: slot it into the plan being followed instead of planning again. The plan (step rows
-- from i0 up to maxLevel) is rebuilt as a seed; PlanWindow then adds only this quest, by the planner's own rules (its
-- level window at the plan's projected level there, prerequisites, quest-log cap, quests that close each other, worth
-- it against grinding), each of its stops at the cheapest point of the whole route (the accept is the item: now, where
-- you are). Kept only when the plan with it projects more XP SCORE_HOURS ahead than the plan without (R.Score:
-- forward only). Returns steps (R.ToSteps) or nil, and a reason / the projected gain.
function R.SlotIn(state, id, rows, i0, maxLevel, rung)
	local q = NQ.Q[id]
	if not q then return nil, "unknown quest" end
	local ladder = R.Ladder()
	local rules = ladder[rung or 1] or ladder[1]
	NQ.Travel.SetLevel(state.level)
	local region = nil   -- (every zone)
	local seed = R.SeedFromRows(rows, i0, maxLevel, state)
	if #seed == 0 then return nil, "no plan to slot it into" end
	local keep = { R.dropped, R.runQuests, R.blocked }
	local function restore() R.dropped, R.runQuests, R.blocked = keep[1], keep[2], keep[3] end
	R.stage = "slotting in " .. (q[F.NAME] or "the quest")
	-- the plan as it is (the same tidy pass the plan with the quest gets, so the two compare fairly) and with the quest
	local base = R.PlanWindow(state, rules, region, { seed = seed, only = {}, noDungeons = true, trustSeed = true })
	local bs = R.Score(base, state, R.runQuests)
	R.progress = { "Slotting in " .. (q[F.NAME] or "the quest"), 0.5 }
	local with = R.PlanWindow(state, rules, region, { seed = seed, only = { [id] = true }, noDungeons = true, lookahead = huge, trustSeed = true })
	local has = false
	for _, st in ipairs(with) do if st[2] == id and st[1] ~= "dungeon" then has = true; break end end
	if not has then restore(); return nil, "no place where it pays" end
	local ws = R.Score(with, state, R.runQuests)
	if ws <= bs + 1e-6 then restore(); return nil, string.format("the plan projects %.0f XP less with it", bs - ws) end
	local steps
	with, steps = R.Finish(with, state)
	R.lastRoute = with
	return steps, ws - bs
end

-- debug lines in chat (/nq debug toggles): which plan was picked and why
local function dbg(fmt, ...)
	if NQ.db.debugRoute then NQ.Print("|cff999999[route]|r " .. string.format(fmt, ...)) end
end
R.Debug = dbg

-- The repaired guide route against the fresh greedy plan, same rules and region: both played forward from this state
-- and judged by the XP projected SCORE_HOURS ahead. Never worse than greedy alone (by that projection).
local function withRepaired(fresh, state, rules, region)
	local seed, meta = nil, nil
	if R.UseGuide() and NQ.Route and #NQ.Route > 0 then seed, meta = R.CachedSeed(state) end
	local t0 = GetTime()
	local fs, fEnd = R.Score(fresh, state, R.runQuests)
	local seenF, nF = {}, 0
	for _, st in ipairs(fresh) do
		if st[1] ~= "dungeon" and not seenF[st[2]] then seenF[st[2]] = true; nF = nF + 1 end
	end
	dbg("fresh greedy: %d quests, %d stops, %.0f XP projected in %d h (%.0f XP/h), plan %.1f h",
		nF, #fresh, fs, R.SCORE_HOURS, fs / R.SCORE_HOURS, fEnd / 3600)
	if not seed or #seed == 0 then
		dbg("no guide route to repair (%s) - using fresh greedy", seed and "guide has nothing left from here" or "none for this character")
		R.picked = "noguide"
		return fresh
	end
	local fDrop, fRun, fBlocked = R.dropped, R.runQuests, R.blocked
	local opts = { seed = seed }
	if R.DungeonsOn() then opts.rate = R.GrindRate(state.level) else opts.noDungeons = true end
	R.stage = (R.stage or "") .. ", repairing the guide route"
	local rep = R.PlanWindow(state, rules, region, opts)
	local kept, dropped = R.seedKept or 0, R.seedDropped or 0
	local rs, rEnd = R.Score(rep, state, R.runQuests)
	local seen, nQ = {}, 0
	for _, st in ipairs(rep) do
		if st[1] ~= "dungeon" and not seen[st[2]] then seen[st[2]] = true; nQ = nQ + 1 end
	end
	local gain = 100 * (rs - fs) / max(fs, 1)
	local whys = {}
	for why, n in pairs(R.seedWhy or {}) do whys[#whys + 1] = why .. " " .. n end
	table.sort(whys)
	if #whys > 0 then dbg("guide quests dropped: %s", table.concat(whys, ", ")) end
	for _, ex in ipairs(R.seedEx or {}) do dbg("  e.g. %s", ex) end
	dbg("repaired guide: entry step %d (guide level %.1f, you %.1f); of the guide's next %d quests %d usable, %d kept, %d dropped as not fitting; plan %d quests (%d from the guide, %d added by greedy), %d stops, %.0f XP projected in %d h (%.0f XP/h), plan %.1f h",
		meta.entry, meta.entryLevel, state.level, meta.considered, meta.quests, kept, dropped, nQ, kept, nQ - kept, #rep,
		rs, R.SCORE_HOURS, rs / R.SCORE_HOURS, rEnd / 3600)
	if rs > fs then
		dbg("picked |cff33ff33repaired guide|r: %+.1f%% projected XP over fresh greedy (compared in %.1f s)", gain, GetTime() - t0)
		R.picked = "repaired"
		R.pickedInfo = { kept = kept, dropped = dropped, added = nQ - kept }
		return rep
	end
	dbg("picked |cff33ff33fresh greedy|r: repaired guide projects %+.1f%% (compared in %.1f s)", gain, GetTime() - t0)
	R.picked = "fresh"
	R.dropped, R.runQuests, R.blocked = fDrop, fRun, fBlocked
	return fresh
end

-- Experiment: the previous plan as a seed (each quest's stops rebuilt from this state, in the old plan's order)
local function warmSeed(prev, state)
	local info, order = {}, {}
	for i, st in ipairs(prev) do
		if st[1] ~= "dungeon" then
			local id = st[2]
			local e = info[id]
			if not e then e = { obj = {}, buy = {} }; info[id] = e; order[#order + 1] = id end
			if st[1] == "accept" then e.acc = e.acc or i
			elseif st[1] == "turnin" then e.turn = e.turn or i
			elseif st[1] == "buy" then e.buy[st[5] and st[5][8] or 0] = i   -- (apart: a buy may come before the accept)
			else e.obj[#e.obj + 1] = i end
		end
	end
	local seed = {}
	for _, id in ipairs(order) do
		local q, e = NQ.Q[id], info[id]
		local inLog = state.log[id]
		if q and e.turn and (inLog or e.acc) and not state.completed[id] and not (state.skipped or NQ.char.skipped)[id] and not R.DungeonOf(q) then
			local k, oi = 0, 0
			for _, st in ipairs(questStops(id, q, inLog, state.logDone[id], state.pos)) do
				local at
				if st[1] == "accept" then at = e.acc
				elseif st[1] == "turnin" then at = e.turn
				elseif st[1] == "buy" then at = e.buy[st[5] and st[5][8] or 0] or (e.turn - 0.5)
				else oi = oi + 1; at = e.obj[oi] or (e.turn - 0.5) end
				k = k + 1
				seed[#seed + 1] = { at, k, st }
			end
		end
	end
	table.sort(seed, function(a, b) if a[1] ~= b[1] then return a[1] < b[1] end return a[2] < b[2] end)
	local out = {}
	for i, x in ipairs(seed) do out[i] = x[3] end
	return out
end

-- Experiment switches that re-plan (R.X bar / profit / pilot / warm): each alternative is played forward and kept only
-- when it projects more XP (R.Score), so these never pick a plan worse by that projection.
function R.Variants(route, state, rules, region, prev)
	local X = R.X
	if not (X.bar or X.profit or X.pilot or X.warm) then return route end
	local best, bestS = route, R.Score(route, state, R.runQuests)
	local keep = { R.dropped, R.runQuests, R.blocked }
	local base = R.lastOpts or {}
	local function alt(extra)
		local o = { noDungeons = base.noDungeons, rate = base.rate }
		for k, v in pairs(extra) do o[k] = v end
		R.forceMissing = nil
		local r = R.PlanWindow(state, rules, region, o)
		if R.forceMissing or #r == 0 then return end
		local sc = R.Score(r, state, R.runQuests)
		if sc > bestS + 1e-6 then best, bestS = r, sc; keep = { R.dropped, R.runQuests, R.blocked } end
	end
	local rate = bestS / (R.SCORE_HOURS * 3600)   -- this plan's projected XP/s: the bar alternatives are judged by
	if X.bar then alt({ bar = X.bar * rate }) end
	if X.profit then alt({ lambda = X.profit * rate }) end
	for k = 1, X.pilot or 0 do alt({ forceHub = k }) end
	if X.warm and prev and #prev > 0 then
		local seed = warmSeed(prev, state)
		if #seed > 0 then alt({ seed = seed }) end
	end
	R.dropped, R.runQuests, R.blocked = keep[1], keep[2], keep[3]
	return best
end

-- ------------------------------------------------------------------ ruin and recreate
-- Greedy insertion commits early and never takes a choice back. Ruin-and-recreate does: take a related group of quests
-- out of the plan (around one spot, one stretch, or a random few - from the part about to be walked), let a randomized
-- greedy fill the gap again from that seed (PlanWindow opts.seed / opts.noise), and keep the result only if it projects
-- more XP R.SCORE_HOURS ahead (R.Score: forward only). Off in game by default (R.LNS.iters = 0); the guide builder
-- (Simulate.lua) turns it on.
R.LNS = { iters = 0, head = 80, kept = 0, tried = 0, gain = 0, windows = 0 }
local rngState = 1
local function rnd()   -- Park-Miller: deterministic, exact in doubles, the same in every Lua
	rngState = (rngState * 16807) % 2147483647
	return rngState / 2147483647
end
function R.SeedRandom(n) rngState = (floor(n) % 2147483646) + 1 end
local function rint(a, b) return a + floor(rnd() * (b - a + 1)) end
R.QuestStops = function(...) return questStops(...) end

-- the quests to take out: all from the head (stops up to the R.LNS.head-th turn-in); dungeon quests stay (their run
-- binds them). Returns a set.
local function ruinPick(route)
	local head, nt = #route, 0
	for i, st in ipairs(route) do
		if st[1] == "turnin" then nt = nt + 1; if nt >= R.LNS.head then head = i; break end end
	end
	head = max(min(head, #route), min(#route, 20))
	if head == 0 then return {} end
	local function movable(st) return st[1] ~= "dungeon" and NQ.Q[st[2]] and not R.DungeonOf(NQ.Q[st[2]]) end
	local out, n = {}, 0
	if R.X.lnsWorst and rnd() < R.X.lnsWorst then
		-- experiment: the quests that pay least for their time (value over the time their stops cost, a little noise)
		local cost, order = {}, {}
		for i = 1, head do
			local st = route[i]
			if movable(st) then
				local p, nx = route[i - 1] and route[i - 1][3], route[i + 1] and route[i + 1][3]
				local c = st[4]
				if p then c = c + NQ.Travel.Seconds(p, st[3]) end
				if nx then c = c + NQ.Travel.Seconds(st[3], nx) end
				if p and nx then c = c - NQ.Travel.Seconds(p, nx) end
				if not cost[st[2]] then cost[st[2]] = 0; order[#order + 1] = st[2] end
				cost[st[2]] = cost[st[2]] + c
			end
		end
		local L, rk = floor(R.curLevel or 1), {}
		for _, id in ipairs(order) do
			local q = NQ.Q[id]
			local v = NQ.QuestXP(L, q[F.QL] > 0 and q[F.QL] or L, q[F.XP], NQ.db.restBonus)
			for _, k in ipairs(q[F.KILLS] or {}) do v = v + k[1] * NQ.MobXP(L, k[2]) end
			rk[#rk + 1] = { v / max(cost[id], 30) * (1 + 0.3 * rnd()), id }
		end
		table.sort(rk, function(a, b) return a[1] < b[1] end)
		for k = 1, min(#rk, rint(3, 10)) do out[rk[k][2]] = true end
		return out
	end
	local i0, mode = rint(1, head), rnd()
	if mode < 0.4 then   -- around one spot
		local c = route[i0][3]
		local rad = ({ 250, 500, 900 })[rint(1, 3)]
		local near = {}
		for i = 1, head do
			local st = route[i]
			if movable(st) and st[3][1] == c[1] then
				local dx, dy = st[3][2] - c[2], st[3][3] - c[3]
				local d = dx * dx + dy * dy
				if d <= rad * rad then near[#near + 1] = { d, st[2] } end
			end
		end
		table.sort(near, function(a, b) return a[1] < b[1] end)
		local cap = rint(4, 20)
		for _, x in ipairs(near) do
			if not out[x[2]] then out[x[2]] = true; n = n + 1; if n >= cap then break end end
		end
	elseif mode < 0.75 then   -- one stretch
		for i = i0, min(#route, i0 + rint(6, 30) - 1) do
			if movable(route[i]) then out[route[i][2]] = true end
		end
	else                      -- a random few
		local qs, seen = {}, {}
		for i = 1, head do
			local st = route[i]
			if movable(st) and not seen[st[2]] then seen[st[2]] = true; qs[#qs + 1] = st[2] end
		end
		for _ = 1, min(#qs, rint(3, 12)) do
			local k = rint(1, #qs)
			out[qs[k]] = true; qs[k] = qs[#qs]; qs[#qs] = nil
		end
	end
	return out
end

local NOISE = { 0, 0.05, 0.15, 0.3 }
function R.Improve(route, state, rules, region)
	local L = R.LNS
	local base = R.lastOpts or {}
	local best, bestS = route, R.Score(route, state, R.runQuests)
	local s0, kept = bestS, 0
	local keep = { R.dropped, R.runQuests, R.blocked }
	for _ = 1, L.iters do
		local out = ruinPick(best)
		if next(out) then
			local seed, sp = {}, {}
			for _, st in ipairs(best) do
				if st[1] == "dungeon" or not out[st[2]] then seed[#seed + 1] = st end
			end
			for _, ids in pairs(R.runQuests or {}) do for _, id in ipairs(ids) do sp[id] = true end end
			local o = { seed = seed, seedPlanned = sp, keepDungeons = true,
				noise = NOISE[rint(1, #NOISE)], rng = rnd, noDungeons = base.noDungeons, rate = base.rate }
			if R.X.lnsHub and rnd() < R.X.lnsHub then o.forceHub = rint(1, 4) end   -- experiment: refill opens at a hub
			R.forceMissing = nil
			local r = R.PlanWindow(state, rules, region, o)
			if R.forceMissing then r = best end
			local sc = R.Score(r, state, R.runQuests)
			if sc > bestS + 1e-6 then
				best, bestS, kept = r, sc, kept + 1
				keep = { R.dropped, R.runQuests, R.blocked }
			end
		end
	end
	R.dropped, R.runQuests, R.blocked = keep[1], keep[2], keep[3]
	L.windows, L.tried, L.kept, L.gain = L.windows + 1, L.tried + L.iters, L.kept + kept, L.gain + (bestS - s0)
	dbg("ruin-and-recreate: %.0f -> %.0f XP projected in %d h (%+.2f%%), %d of %d kept",
		s0, bestS, R.SCORE_HOURS, 100 * (bestS - s0) / max(s0, 1), kept, L.iters)
	return best
end

-- ------------------------------------------------------------------ hindsight
-- The greedy scores a quest by what it sees ahead (a chain stretch it may never finish); with the whole plan in hand
-- this pass looks back. From the last quest the score sees (R.SCORE_HOURS) back to the first, each one is taken out
-- with the planned quests that need it, and that is kept when the plan then projects more XP (R.Score, the levels
-- played again). Then the best chain starts the plan leaves out are tried with their stretch (PlanWindow inserts them
-- by its rules) and kept on the same test. The player's level settings hold throughout: a change is kept only when
-- no quest or run still in the plan falls out of its level window (where it fitted before) and every pickup is still
-- offered where it is (R.RouteOk). Quests in the log and dungeon quests stay. On by default (R.X.hindsight).
R.HS = { dropped = 0, pulled = 0, plans = 0, gain = 0 }
R.HINDSIGHT_PULL = 3   -- chain starts tried per plan

local function questSet(route)
	local s = {}
	for _, st in ipairs(route) do if st[1] ~= "dungeon" then s[st[2]] = true end end
	return s
end

-- the plan played forward (R.Play): the level at each quest's first stop and at each run, the time each quest starts
local function levelsAt(route, state)
	local c = R.Play(route, state, R.runQuests)
	local at, runAt, t0 = {}, {}, {}
	for i, st in ipairs(route) do
		local lv = i > 1 and c[i - 1][3] or state.level
		if st[1] == "dungeon" then runAt[st[2]] = runAt[st[2]] or lv
		elseif not at[st[2]] then at[st[2]] = lv; t0[st[2]] = i > 1 and c[i - 1][1] or 0 end
	end
	return { at = at, runAt = runAt, t0 = t0, curve = c }
end

-- no quest or run that fitted its level window under the rules (in base) falls out of it (in nw)
local function levelsHold(base, nw, state, rules)
	local function under(lv, b, need) return b >= need and lv < need end
	for id, lv in pairs(nw.at) do
		local q, b = NQ.Q[id], base.at[id]
		if q and b and not state.log[id] and not R.DungeonOf(q) then
			local lo, hi = R.Window(q, rules)
			if lo then
				local need = max(lo - 0.05, q[F.RL] or 1)
				if under(lv, b, need) then return false end
				if lv > hi and b <= hi then return false end
			elseif under(lv, b, q[F.RL] or 1) then return false end
		end
	end
	for did, lv in pairs(nw.runAt) do
		local b = base.runAt[did]
		if b then
			for _, qid in ipairs((R.runQuests and R.runQuests[did]) or {}) do
				local q = NQ.Q[qid]
				if q then
					local _, hi, _, runLo = R.Window(q, rules)
					if runLo and under(lv, b, runLo - 0.05) then return false end
					if hi and lv > hi and b <= hi then return false end
				end
			end
		end
	end
	return true
end

function R.Hindsight(route, state, rules, region)
	if #route == 0 then return route end
	if not followups then buildFollowups() end
	local db, Q = NQ.db, NQ.Q
	local done, log = state.completed, state.log
	local skipped = state.skipped or NQ.char.skipped or {}
	local function ok(r) return R.RouteOk(r, done, log, questSet(r), state.level, state.logDone) end
	if not ok(route) then dbg("hindsight: skipped (the plan does not pass its own checks)"); return route end
	local inRun = {}
	for _, ids in pairs(R.runQuests or {}) do for _, id in ipairs(ids) do inRun[id] = true end end
	local base = levelsAt(route, state)
	local bestS = scoreCurve(base.curve, state)
	local s0, nDrop, nPull = bestS, 0, 0
	local T = R.SCORE_HOURS * 3600
	local function fixed(id) return log[id] or inRun[id] or not Q[id] or R.DungeonOf(Q[id]) end

	-- 1. drop: from the last quest the score sees back to the first
	local order, seen = {}, {}
	for i = #route, 1, -1 do
		local id = route[i][2]
		if route[i][1] ~= "dungeon" and not seen[id] then
			seen[id] = true
			if (base.t0[id] or huge) < T and not fixed(id) then order[#order + 1] = id end
		end
	end
	for _, id in ipairs(order) do
		tick()
		local set = questSet(route)
		if set[id] then
			-- the quest and the planned quests that need it (follow-ups with no other way in)
			local drop, more = { [id] = true }, true
			while more do
				more = false
				for x in pairs(set) do
					if not drop[x] and not log[x] then
						local q = Q[x]
						local lost = false
						for _, p in ipairs(q[F.PREALL] or {}) do if drop[p] and not done[p] then lost = true end end
						local py = q[F.PREANY]
						if not lost and py and #py > 0 then
							local any, hit = false, false
							for _, p in ipairs(py) do
								if done[p] or (set[p] and not drop[p]) then any = true end
								if drop[p] then hit = true end
							end
							lost = hit and not any
						end
						if lost then drop[x] = true; more = true end
					end
				end
			end
			local bad = false
			for x in pairs(drop) do if fixed(x) then bad = true end end
			if not bad then
				local r2 = {}
				for _, st in ipairs(route) do if st[1] == "dungeon" or not drop[st[2]] then r2[#r2 + 1] = st end end
				r2 = R.Reglue(r2, log)
				local nw = levelsAt(r2, state)
				local sc = scoreCurve(nw.curve, state)
				if sc > bestS + 1e-6 and levelsHold(base, nw, state, rules) and ok(r2) then
					for _ in pairs(drop) do nDrop = nDrop + 1 end
					route, base, bestS = r2, nw, sc
				end
			end
		end
	end

	-- 2. pull in: chain starts the plan leaves out whose stretch (with its follow-ups) pays, best rate first
	local set = questSet(route)
	local fits = fitsFor(rules, region, skipped, log)
	local chainFits = fitsFor(rules, region, skipped, log)
	local top = state.level
	for _, lv in pairs(base.at) do top = max(top, lv) end
	local cands = {}
	stopCache = {}
	for id, q in pairs(Q) do
		if followups[id] and not set[id] and not done[id] and not skipped[id] and not log[id] then
			tick()
			if fits(id, q, state.level) or fits(id, q, top) then
				local lo = R.Window(q, rules)
				local Lq = min(top, max(state.level, lo or state.level, q[F.RL] or 1))
				local own = R.Value(q, Lq, nil, db)
				local rate, _, path = bestStretch(id, q, own, Lq, db, done, set, chainFits)
				if path and rate >= 0 then
					cands[#cands + 1] = { rate, id, path }
				end
			end
		end
	end
	table.sort(cands, function(a, b) if a[1] ~= b[1] then return a[1] > b[1] end return a[2] < b[2] end)
	local keep = { R.dropped, R.runQuests, R.blocked }
	local sp = {}
	for _, ids in pairs(R.runQuests or {}) do for _, id in ipairs(ids) do sp[id] = true end end
	for k = 1, min(#cands, R.HINDSIGHT_PULL) do
		local c = cands[k]
		local only = { [c[2]] = true }
		for _, f in ipairs(c[3]) do only[f] = true end
		local r = R.PlanWindow(state, rules, region, { seed = route, only = only, trustSeed = true, keepDungeons = true,
			noDungeons = true, seedPlanned = sp, lookahead = huge })
		R.runQuests = keep[2]
		local got = questSet(r)
		if got[c[2]] then
			local lost = false
			for id in pairs(questSet(route)) do if not got[id] then lost = true; break end end
			if not lost then
				local nw = levelsAt(r, state)
				local sc = scoreCurve(nw.curve, state)
				if sc > bestS + 1e-6 and levelsHold(base, nw, state, rules) and ok(r) then
					route, base, bestS, nPull = r, nw, sc, nPull + 1
					keep[1], keep[3] = R.dropped, R.blocked
				end
			end
		end
	end
	R.dropped, R.runQuests, R.blocked = keep[1], keep[2], keep[3]
	local H = R.HS
	H.plans, H.dropped, H.pulled, H.gain = H.plans + 1, H.dropped + nDrop, H.pulled + nPull, H.gain + (bestS - s0)
	dbg("hindsight: %d quests dropped, %d chain starts pulled in: %.0f -> %.0f XP projected in %d h (%+.2f%%)",
		nDrop, nPull, s0, bestS, R.SCORE_HOURS, 100 * (bestS - s0) / max(s0, 1))
	return route
end

R.FALLBACK_QUESTS = 16  -- quests in a fallback plan (once a few are done the player's rules usually find quests again)

-- ------------------------------------------------------------------ questing modes "Specific zone" and "Zone by zone"
-- Specific zone (settings: questMode = "specific", the zone picked in Settings > Planning > Zone: NQ.char.zonePick,
-- one at a time).
-- The plan holds that zone's quests only (every stop in the zone or the cities next to it: zoneSet; a quest of two
-- bordering zones: homesOf, R.ZoneRegion), and in Specific zone the quests elsewhere that lead into it (R.ZoneLead):
-- first every
-- quest the player's rules allow, in the least time (zoneOrder), then the zone's other quests (any monster level,
-- only the game's own level limits; a reputation grind longer than the rules allow), strictly after. Their stops are marked (st.outside, step [26] = 1: the full
-- route's marker and the window's pinned line). No zone picked, or the zone done: the plan is Best XP's
-- (R.zoneState says which, for the window's pinned line).
function R.SpecificOn() return NQ.db.questMode == "specific" end
function R.ZonePick()
	local z = NQ.char and NQ.char.zonePick
	return (z and NQ.W.zones and NQ.W.zones[z]) and z or nil
end
R.ZS = { plans = 0, used = 0 }

local zoneSets = {}
-- a zone and its adjacent cities (their quests and turn-ins count as the zone's)
local function zoneSet(z)
	local s = zoneSets[z]
	if s then return s end
	s = { [z] = true }
	local Wd = NQ.W
	for _, v in ipairs((Wd.adj and Wd.adj[z]) or {}) do
		local zi = Wd.zoneInfo and Wd.zoneInfo[v]
		if zi and zi[2] == 1 then s[v] = true end
	end
	zoneSets[z] = s
	return s
end
R.ZoneSet = zoneSet

-- the rules of the zone's quests outside the player's: monsters of any level (past the player's top monster level
-- too: r.past, R.Window), the game's own level limits still hold
local function outsideRules(rules) return { above = 99, below = 99, guard = rules.guard, past = true } end

local function isCity(z)
	local i = NQ.W.zoneInfo and NQ.W.zoneInfo[z]
	return i and i[2] == 1
end

-- a zone with the zones bordering it, and all their cities (a quest of two zones: R.ZoneRegion)
local wideSets = {}
local function wideSet(z)
	local s = wideSets[z]
	if s then return s end
	s = {}
	for k in pairs(zoneSet(z)) do s[k] = true end
	for _, v in ipairs((NQ.W.adj and NQ.W.adj[z]) or {}) do
		if not isCity(v) then for k in pairs(zoneSet(v)) do s[k] = true end end
	end
	wideSets[z] = s
	return s
end

-- the zones (not cities) a quest's stops are in, and the zones next to its cities (noShops: shops left out)
local function stopZones(q, noShops)
	local zs, seen = {}, {}
	local function add(z)
		if not z or seen[z] then return end
		seen[z] = true
		if isCity(z) then
			for _, v in ipairs((NQ.W.adj and NQ.W.adj[z]) or {}) do add(v) end
		else zs[#zs + 1] = z end
	end
	add(q[F.S] and q[F.S][1])
	add(q[F.E] and q[F.E][1])
	for _, p in ipairs(q[F.OBJ] or {}) do
		if not (noShops and p[8] and p[8] > 0) then add(p[1]) end
	end
	return zs
end

-- the zones a quest belongs to: every one (not a city) holding all its stops with its cities. A quest of two zones
-- (given and turned in at Southshore, its monsters in Alterac Mountains): each zone of its stops whose borders hold
-- the rest (that zone with the zones bordering it: wideSet); its plan walks into them (R.ZoneRegion). A quest with no
-- such zone only because its item is sold elsewhere (Badlands has no Auction House near: Coolant Heads Prevail) belongs
-- to the zones of its other stops: the plan goes to the shop
local homesCache = setmetatable({}, { __mode = "k" })
local function homesOf(q)
	local h = homesCache[q]
	if h then return h end
	h = {}
	local s = q[F.S] and q[F.S][1]
	if s then
		local cands = { s }
		if isCity(s) then cands = (NQ.W.adj and NQ.W.adj[s]) or {} end
		for pass = 1, 2 do
			local anyShop = pass == 2
			for _, z in ipairs(cands) do
				if not isCity(z) and inRegion(q, zoneSet(z), anyShop) then h[#h + 1] = z end
			end
			if not h[1] then
				for _, z in ipairs(stopZones(q, anyShop)) do
					if inRegion(q, wideSet(z), anyShop) then h[#h + 1] = z; h.wide = true end
				end
			end
			if h[1] then break end
		end
	end
	homesCache[q] = h
	return h
end

-- the zones a zone's plan may go to: the zone and its cities, and the bordering zones its quests of two zones go to
local regions, regionsOf = {}, nil
function R.ZoneRegion(z)
	if regionsOf ~= NQ.Q then regions, regionsOf = {}, NQ.Q end
	local r = regions[z]
	if r then return r end
	r = { anyShop = true }   -- (inRegion: an item may be bought anywhere)
	for k in pairs(zoneSet(z)) do r[k] = true end
	for _, q in pairs(NQ.Q) do
		local h = homesOf(q)
		if h.wide then
			for _, hz in ipairs(h) do
				if hz == z then
					local zs = { q[F.S] and q[F.S][1], q[F.E] and q[F.E][1] }
					for _, p in ipairs(q[F.OBJ] or {}) do zs[#zs + 1] = p[1] end
					local w = wideSet(z)   -- (an item that drops elsewhere too: only where inRegion found it)
					for _, v in pairs(zs) do if v and w[v] then r[v] = true end end
					break
				end
			end
		end
	end
	regions[z] = r
	return r
end

-- every zone's quests for this character: {[zone] = {[questID] = fits}}: not done or skipped, usable, no dungeon's,
-- its reputation within reach (the standing to pick it up, a safe way to the standing it asks for), its own stops
-- under R.ZONE_MAX_WORK (a rare spawn or a drop that takes days: the planner never places it either), and doable once
-- the zone's other quests are (its prerequisites done, or quests of the zone). Only quests the game gives at our level
-- now (or in the log): one whose required level is still above us joins when we reach it (the cache keys the level). fits: the player's rules allow it now
-- or at a later level (its window is not below us) and its reputation grind is within "Longest reputation grind".
-- Cached per state.
R.ZONE_MAX_WORK = 3 * 3600
local zqCache, zqKey, zqLead
-- can the character do quest id at its level now? nil: no; else whether the player's rules allow it (fits, above)
local function zoneFits(id, state, rules, skipped)
	local q = NQ.Q[id]
	if not q or state.completed[id] or skipped[id] or R.DungeonOf(q) or not R.Usable(q) then return nil end
	-- closed for good: a quest exclusive to it done, or one that closes its gate
	local g = gateOf(q)
	for _, x in ipairs(q[F.EXCL] or {}) do if state.completed[x] then return nil end end
	for _, x in ipairs(g and g[1] or {}) do if state.completed[x] then return nil end end
	local inLog = state.log[id]
	local rr = q[F.REPREQ]
	-- the game gives it at our level (not yet in the log): its required level reached, its max level not passed
	local Lv = floor(state.level)
	if not inLog and ((q[F.RL] or 1) > Lv or ((q[F.RMAX] or 0) > 0 and q[F.RMAX] < Lv)) then return nil end
	if not inLog and rr and rr ~= 0 then
		if rr[1] > 0 and NQ.Rep(rr[1]) < rr[2] then return nil end
		if rr[3] > 0 and NQ.Rep(rr[3]) >= rr[4] then return nil end
	end
	local rp = R.RepPlan(q, state.level, rules.above)
	if rp == nil then return nil end
	if stopsTime(questStops(id, q, inLog, state.logDone[id], nil)) > R.ZONE_MAX_WORK then return nil end
	local lo, hi = R.Window(q, rules)
	return (lo and hi >= state.level and not (rp and rp.seconds > (NQ.db.repMaxMin or 90) * 60)) and true or false
end
function R.ZoneQuests(state, rules)
	local nDone = 0
	for _ in pairs(state.completed) do nDone = nDone + 1 end
	local key = nDone .. ":" .. (state.logCount or 0) .. ":" .. floor(state.level * 4) .. ":" .. rules.above .. ":" .. rules.below
		.. ":" .. rules.guard .. ":" .. tostring(R.EliteOn())
	if key == zqKey then return zqCache end
	local skipped = state.skipped or (NQ.char and NQ.char.skipped) or {}
	local by, lead = {}, {}
	local planLevel0 = R.planLevel
	R.planLevel = state.level   -- (kills costed at our level)
	for id, q in pairs(NQ.Q) do
		tick()
		if not state.completed[id] and not skipped[id] and not R.DungeonOf(q) and R.Usable(q) then
			local homes = homesOf(q)
			if homes[1] then
				local fits = zoneFits(id, state, rules, skipped)
				if fits ~= nil then
					for _, z in ipairs(homes) do
						by[z] = by[z] or {}
						by[z][id] = fits
					end
				end
			end
		end
	end
	for z, qs in pairs(by) do   -- (as found, before the cut below: R.ZoneLead starts from these)
		lead[z] = {}
		for id, fits in pairs(qs) do lead[z][id] = fits end
	end
	-- quests whose prerequisites lie outside the zone (and are not done) can never be picked up there
	for _, qs in pairs(by) do
		local changed = true
		while changed do
			changed = false
			for id in pairs(qs) do
				local q = NQ.Q[id]
				local function have(p) return state.completed[p] or qs[p] ~= nil end
				local ok = state.log[id] and true or false
				if not ok then
					ok = true
					for _, p in ipairs(q[F.PREALL] or {}) do if not have(p) then ok = false; break end end
					local any = q[F.PREANY]
					if ok and type(any) == "table" and #any > 0 then
						ok = false
						for _, p in ipairs(any) do if have(p) then ok = true; break end end
					end
				end
				if not ok then qs[id] = nil; changed = true end
			end
		end
	end
	R.planLevel = planLevel0
	for z, qs in pairs(by) do if not next(qs) then by[z] = nil end end
	zqCache, zqKey, zqLead = by, key, { from = lead, sets = {}, memo = {} }
	return by
end

-- "Specific zone": zone z's quests with the quests elsewhere that lead into it, {[questID] = fits} as R.ZoneQuests:
-- quests turned in there (Arathi's Theldurin the Lost sends you to the Badlands), and every earlier step, wherever it
-- is, of the zone's quests and of those. One that needs a step the character cannot do now (its level, a dungeon) is
-- left out with that step. Zone by zone's visits do not take them (its route was found without). Cached with
-- R.ZoneQuests.
function R.ZoneLead(state, rules, z)
	R.ZoneQuests(state, rules)
	local lead = zqLead
	if lead.sets[z] then return lead.sets[z] end
	local skipped = state.skipped or (NQ.char and NQ.char.skipped) or {}
	local planLevel0 = R.planLevel
	R.planLevel = state.level
	local function fitsOf(id)
		local v = lead.memo[id]
		if v == nil then
			v = zoneFits(id, state, rules, skipped)
			if v == nil then v = "no" end
			lead.memo[id] = v
		end
		if v == "no" then return nil end
		return v
	end
	-- need(id): the quests to do for id, itself included ({[id] = true}), or nil when one of them cannot be done
	local needs, busy = {}, {}
	local need
	local function join(into, set) for k in pairs(set) do into[k] = true end end
	local function size(set) local n = 0; for _ in pairs(set) do n = n + 1 end return n end
	local function cheapest(list)   -- any one of these quests: the one with the fewest steps left
		local best, bestN
		for _, p in ipairs(list) do if state.completed[p] then return {} end end
		for _, p in ipairs(list) do
			local s = need(p)
			local n = s and size(s)
			if s and (not best or n < bestN) then best, bestN = s, n end
		end
		return best
	end
	function need(id)
		if needs[id] ~= nil then return needs[id] or nil end
		if busy[id] then return nil end   -- (a loop in the data)
		if fitsOf(id) == nil then needs[id] = false; return nil end
		local q, out = NQ.Q[id], { [id] = true }
		if not state.log[id] then
			busy[id] = true
			local g, ok = gateOf(q), true
			for _, p in ipairs(q[F.PREALL] or {}) do
				local any = { p }
				for _, a in ipairs(g and g[5] and g[5][p] or {}) do any[#any + 1] = a end
				local s = cheapest(any)
				if not s then ok = false; break end
				join(out, s)
			end
			local py = q[F.PREANY]
			if ok and type(py) == "table" and #py > 0 then
				local s = cheapest(py)
				if s then join(out, s) else ok = false end
			end
			busy[id] = nil
			if not ok then needs[id] = false; return nil end
		end
		needs[id] = out
		return out
	end
	local set = {}
	local function take(id)
		local s = need(id)
		if s then for k in pairs(s) do set[k] = fitsOf(k) end end
	end
	for id in pairs(lead.from[z] or {}) do take(id) end
	for id, q in pairs(NQ.Q) do
		tick()
		if q[F.E] and q[F.E][1] == z and set[id] == nil then take(id) end
	end
	R.planLevel = planLevel0
	lead.sets[z] = set
	return set
end

-- the zone picker's numbers for each zone: {z, name, low, high, fit = {n, xp, secs}, all = {n, xp, secs}}, lowest
-- level first. XP at the current level (quest and kill XP); time: each quest's stops (work and the walks between
-- them) plus a nearest-first walk from quest to quest: an estimate, not a plan
local function zoneEstimate(ids, state)
	local L = state.level
	local xp, t, pts = 0, 0, {}
	for _, id in ipairs(ids) do
		local q = NQ.Q[id]
		xp = xp + R.Value(q, L, nil, NQ.db)
		local st, first = stopsTime(questStops(id, q, state.log[id], state.logDone[id], nil))
		t = t + st
		if first then pts[#pts + 1] = first end
	end
	-- nearest first, straight lines to choose; the walks themselves by the travel model
	local used, cur = {}, pts[1]
	if cur then used[1] = true end
	for _ = 2, #pts do
		local bi, bd
		for j, p in ipairs(pts) do
			if not used[j] then
				local d = p[1] == cur[1] and ((p[2] - cur[2]) ^ 2 + (p[3] - cur[3]) ^ 2) or 1e12
				if not bd or d < bd then bi, bd = j, d end
			end
		end
		used[bi] = true
		t = t + NQ.Travel.Seconds(cur, pts[bi])
		cur = pts[bi]
	end
	return { n = #ids, xp = xp, secs = t }
end
function R.ZoneList(state)
	state = state or NQ.state
	local rules = R.Ladder()[1]
	NQ.Travel.SetLevel(state.level)
	local out = {}
	local zq = R.ZoneQuests(state, rules)
	local planLevel0 = R.planLevel
	R.planLevel = state.level   -- (kills costed at our level)
	for z in pairs(zq) do
		local qs = R.ZoneLead(state, rules, z)   -- (as Specific zone plans it)
		local fit, all = {}, {}
		for id, fits in pairs(qs) do all[#all + 1] = id; if fits then fit[#fit + 1] = id end end
		local zi = NQ.W.zoneInfo and NQ.W.zoneInfo[z] or {}
		local zw = NQ.W.zones[z]
		if zw and zw[6] and zw[6] ~= "" then
			out[#out + 1] = { z = z, name = zw[6], low = zi[1] or 0, high = zi[3] or 0,
				fit = zoneEstimate(fit, state), all = zoneEstimate(all, state) }
		end
	end
	R.planLevel = planLevel0
	table.sort(out, function(a, b)
		if a.low ~= b.low then return a.low < b.low end
		return a.name < b.name
	end)
	return out
end

-- the character where a part of the plan ends: level, position, quests done, the log
local function stateAfter(state, r, c)
	local s2 = {}
	for k, v in pairs(state) do s2[k] = v end
	local done, log, logDone = {}, {}, {}
	for k, v in pairs(state.completed) do done[k] = v end
	for k, v in pairs(state.log) do log[k] = v end
	for k, v in pairs(state.logDone) do logDone[k] = v end
	local turned = {}
	for _, s in ipairs(r) do
		if s[1] == "accept" then log[s[2]] = true
		elseif s[1] == "turnin" then log[s[2]], logDone[s[2]], done[s[2]] = nil, nil, true; turned[s[2]] = true end
	end
	for _, s in ipairs(r) do
		if (s[1] == "accept" or s[1] == "obj") and log[s[2]] and not turned[s[2]] then logDone[s[2]] = true end
	end
	local n = 0
	for _ in pairs(log) do n = n + 1 end
	s2.completed, s2.log, s2.logDone, s2.logCount = done, log, logDone, n
	s2.level = c[#c] and c[#c][3] or state.level
	s2.pos = r[#r] and r[#r][3] or state.pos
	return s2
end

local function questCount(route)
	local n, seen = 0, {}
	for _, st in ipairs(route) do if st[1] ~= "dungeon" and not seen[st[2]] then seen[st[2]] = true; n = n + 1 end end
	return n
end

-- quests `only` in the least time: the greedy taking every one (cheapest insertion first: rank = -time added), then
-- ruin-and-recreate keeping a rebuild that holds as many quests and ends sooner (R.ZONE_ITERS rounds)
R.ZONE_ITERS = 40
local function zoneOrder(state, rules, region, only)
	local function opts(extra)
		local o = { only = only, noDungeons = true, all = true, lambda = 1e6, lookahead = 1000 }
		for k, v in pairs(extra or {}) do o[k] = v end
		return o
	end
	local function cost(r)
		local c = R.Play(r, state, nil)
		return c[#c] and c[#c][1] or huge, questCount(r)
	end
	local best = R.PlanWindow(state, rules, region, opts())
	if #best == 0 then return best end
	local bestT, bestN = cost(best)
	local keep = { R.dropped, R.runQuests, R.blocked }
	for _ = 1, R.ZONE_ITERS do
		local out = ruinPick(best)
		if next(out) then
			local seed = {}
			for _, st in ipairs(best) do if not out[st[2]] then seed[#seed + 1] = st end end
			local r = R.PlanWindow(state, rules, region, opts({ seed = seed, noise = NOISE[rint(1, #NOISE)], rng = rnd }))
			local t, n = cost(r)
			if n > bestN or (n == bestN and t < bestT - 1) then
				best, bestT, bestN = r, t, n
				keep = { R.dropped, R.runQuests, R.blocked }
			end
		end
	end
	R.dropped, R.runQuests, R.blocked = keep[1], keep[2], keep[3]
	return best
end

-- the plan for zone z (default: the picked zone; nil: no zone picked, or nothing left in it; R.zoneState says which).
-- inOnly: only its quests within the rules (Zone by zone's visits)
function R.ZonePlan(state, rules, z, inOnly)
	z = z or R.ZonePick()
	if not z then R.zoneState = "none"; return nil end
	R.ZS.plans = R.ZS.plans + 1
	local qs = inOnly and (R.ZoneQuests(state, rules)[z] or {}) or R.ZoneLead(state, rules, z)
	local fitOnly, outOnly = {}, {}
	for id, fits in pairs(qs) do if fits then fitOnly[id] = true else outOnly[id] = true end end
	local region = inOnly and R.ZoneRegion(z) or nil   -- (Specific zone: the quests that lead into it are anywhere)
	local stage = R.stage
	R.stage = "zone, quests within your settings"
	local r1 = next(fitOnly) and zoneOrder(state, rules, region, fitOnly) or {}
	local keep = { R.dropped, R.runQuests, R.blocked }
	local s2 = #r1 > 0 and stateAfter(state, r1, R.Play(r1, state, nil)) or state
	-- quests within the rules the first part could not take (not yet offered, the log full) go with the rest
	local in1 = questSet(r1)
	for id in pairs(fitOnly) do if not in1[id] and not s2.completed[id] then outOnly[id] = true end end
	R.stage = "zone, quests outside your settings"
	local r2 = (not inOnly and next(outOnly)) and zoneOrder(s2, outsideRules(rules), region, outOnly) or {}
	R.stage = stage
	local planned = questSet(r1)
	for id in pairs(questSet(r2)) do planned[id] = true end
	local dropped = {}
	for _, d in ipairs(keep[1] or {}) do if qs[d[1]] ~= nil and not planned[d[1]] and d[2] ~= "value" then dropped[#dropped + 1] = d end end
	R.dropped, R.runQuests, R.blocked = dropped, {}, keep[3]
	local route = {}
	for _, st in ipairs(r1) do route[#route + 1] = st end
	for _, st in ipairs(r2) do st.outside = true; route[#route + 1] = st end
	if #route == 0 then R.zoneState = "done"; return nil end
	R.zoneState = #r1 > 0 and "on" or "outside"
	R.ZS.used = R.ZS.used + 1
	dbg("zone %d: %d quests within your settings, %d outside them", z, questCount(r1), questCount(r2))
	return route
end

R.ZoneOrder, R.StateAfter, R.QuestCount = zoneOrder, stateAfter, questCount   -- (Simulate.lua S.ZoneSearch)

-- Zone by zone (settings: questMode = "zone"): the race's zone route (NQ.ZoneRoute, Data/Zones_<F>_<race>.lua: the
-- zone visits that reach 60 soonest, found offline by Simulate.lua S.ZoneSearch with this same zone plan), followed in
-- order. Each visit is a Specific zone plan of that zone's quests of the visit's tier only (R.ZoneTierRules). Never
-- grinding: a visit with nothing to plan now is passed for good (NQ.char.zoneSeqIdx: the visit we are on). No route for the race, or every visit done: Best XP's plan
-- (R.zoneState says which, for the window's pinned line).
function R.ZoneSeqOn() return NQ.db.questMode == "zone" end
-- Zone by zone never grinds: a visit's quests are of one tier (the route's 6th field): 1 within the player's rules,
-- 2 any monster level (when no zone had a quest within the rules left: outsideRules), 3 Blizzard's elite quests too
-- (when no zone had any other quest left). The rules of tier t (and R.zoneElite for 3)
function R.ZoneTierRules(rules, tier)
	R.zoneElite = (tier or 1) >= 3 or nil
	if (tier or 1) <= 1 then return rules end
	local r = outsideRules(rules)
	return r
end
function R.ZoneSeqPlan(state, rules)
	local seq = NQ.ZoneRoute or {}
	R.zoneSeq = nil
	if #seq == 0 then R.zoneState = "noseq"; return nil end
	local cur = max(1, NQ.char.zoneSeqIdx or 1)
	for i = cur, #seq do
		local r = R.ZonePlan(state, R.ZoneTierRules(rules, seq[i][6]), seq[i][1], true)
		if r then
			NQ.char.zoneSeqIdx, R.zoneSeq, R.zoneState = i, i, "seq"
			return r
		end
	end
	R.zoneElite = nil
	NQ.char.zoneSeqIdx = #seq + 1
	R.zoneState = "seqdone"
	return nil
end

-- R.lookOver: the fallback's plan size for PlanWindow in place of db.lookahead, without touching the saved settings
-- (and no pcall: planning yields, and Lua 5.1 cannot yield across a pcall)
-- ------------------------------------------------------------------ questing mode "Shortest near me"
-- (settings: questMode = "near", nearPct). The plan takes only quests whose XP per second, its travel included, is at
-- least nearPct % of the grinding rate at that level (PlanWindow's minRatio), and then R.NearOrder walks its stops
-- nearest first. No guide route, no improvement passes: those optimize the whole plan's XP, which this mode trades for
-- always doing what is closest.
function R.NearOn() return NQ.db.questMode == "near" end
function R.NearBar(L) return (tonumber(NQ.db.nearPct) or 50) / 100 * R.GrindRate(L) end

-- The planned route re-ordered greedily: always the closest stop (by travel time) that may go next. Stops that must
-- stay together move as one block: an escort's or timed quest's chained stops with everything between them and the
-- quest's stop before, a stop glued to the one before (shared kills), a stop done along the way. A block may go once
-- every earlier stop of its quests is taken; a pickup also once its prerequisites are met (R.PrereqsMet: done and in
-- the log as taken so far) and the projected level has reached the one the plan picked it up at; a dungeon run once
-- the pickups of its quests the plan had before it are taken; a stop of a dungeon's quest the plan had after its run
-- only after that run. A pickup that would overflow the quest log waits while anything else may go. The plan's own
-- next block may always go, so the walk never gets stuck. Should the result fail R.RouteOk, the plan stays as it was.
local NEAR_EUCLID = 10   -- the blocks closest in a straight line on our continent whose travel time is asked
function R.NearOrder(route, state)
	if #route < 2 then return route end
	local Q = NQ.Q
	local clock = R.Play(route, state, R.runQuests)
	local n = #route
	-- blocks (contiguous runs of the route)
	local blocks, blockOf = {}, {}
	local lastOf = {}   -- quest -> its latest stop index so far
	for i, st in ipairs(route) do
		tick()
		local b = blocks[#blocks]
		if b and (st.glued or st.alongAt or R.InTrip(route, i)) then   -- (the Auction House trip stays one)
			b.last = i
		elseif st.chain then
			local j = st[1] ~= "dungeon" and lastOf[st[2]] or nil
			if not j then   -- (in the log already: chained to the front of the route)
				blocks[#blocks + 1] = { first = i, last = i, front = true }
			else
				while #blocks > 1 and blocks[#blocks].first > j do   -- merge back to the block holding the stop before
					local top = table.remove(blocks)
					blocks[#blocks].last = top.last
				end
				blocks[#blocks].last = i
			end
		else
			blocks[#blocks + 1] = { first = i, last = i }
		end
		if st[1] ~= "dungeon" then lastOf[st[2]] = i end
	end
	for k, b in ipairs(blocks) do for i = b.first, b.last do blockOf[i] = k end end
	-- what each block waits for: other blocks, and a level
	local prevSame, buysOf = {}, {}
	local lastRun = {}   -- dungeon -> latest run index so far
	for i, st in ipairs(route) do
		local k = blockOf[i]
		local b = blocks[k]
		b.needs = b.needs or {}
		local function need(j) if j and blockOf[j] ~= k then b.needs[blockOf[j]] = true end end
		if st[1] == "dungeon" then
			local did = st[2]
			for j = 1, i - 1 do
				local sj = route[j]
				local qj = (sj[1] == "accept" or sj.ahBuy) and Q[sj[2]]
				if qj and R.DungeonOf(qj) == did then need(j) end
			end
			lastRun[did] = i
		elseif st.ahBuy then   -- bought whenever the walk comes by, before the turn-in
			local l = buysOf[st[2]] or {}
			buysOf[st[2]] = l; l[#l + 1] = i
		else
			need(prevSame[st[2]])
			if st[1] == "turnin" then for _, j in ipairs(buysOf[st[2]] or {}) do need(j) end end
			local q = Q[st[2]]
			local did = q and R.DungeonOf(q)
			if st.inRun then need(lastRun[st.inRun]) elseif did then need(lastRun[did]) end
			prevSame[st[2]] = i
		end
		if st[1] == "accept" or st[1] == "dungeon" then
			local lv = i > 1 and clock[i - 1] and clock[i - 1][3] or state.level
			b.level = max(b.level or 0, lv)
		end
	end
	-- the walk
	local Lv, pos, xp0 = state.level, state.pos, 0
	local done = setmetatable({}, { __index = state.completed or {} })
	local active = {}
	for id in pairs(state.log or {}) do active[id] = true end
	local inR = {}
	for _, st in ipairs(route) do if st[1] ~= "dungeon" then inR[st[2]] = true end end
	local cap = NQ.LogCap()
	for id in pairs(R.FreeableLog(state)) do if not inR[id] then cap = cap + 1 end end
	local used = state.logCount or 0
	local taken, out, left = {}, {}, #blocks
	local function ready(k, b, logOk)
		for d in pairs(b.needs) do if not taken[d] then return false end end
		if b.level and Lv + 1e-6 < b.level then return false end
		local adds = 0
		for i = b.first, b.last do
			local st = route[i]
			if st[1] == "accept" then
				local q = Q[st[2]]
				if q and i == b.first and not prereqsMet(q, done, active) then return false end
				adds = adds + 1
			end
		end
		if logOk and adds > 0 and used + adds > cap then return false end
		return true
	end
	while left > 0 do
		local pick
		-- a block chained to the front (a timed or escort quest already in the log) goes first
		for k, b in ipairs(blocks) do
			if not taken[k] and b.front and ready(k, b, false) then pick = k; break end
		end
		if not pick then
			-- the closest few in a straight line on this continent, then by travel time
			local near, far = {}, {}
			for k, b in ipairs(blocks) do
				tick()
				if not taken[k] and ready(k, b, true) then
					local p = route[b.first][3]
					if p and pos and p[1] == pos[1] and p[2] and pos[2] then
						local dx, dy = p[2] - pos[2], p[3] - pos[3]
						near[#near + 1] = { k, dx * dx + dy * dy }
					else
						far[#far + 1] = k
					end
				end
			end
			table.sort(near, function(a, c) if a[2] ~= c[2] then return a[2] < c[2] end return a[1] < c[1] end)
			local ask = {}
			for x = 1, min(#near, NEAR_EUCLID) do ask[#ask + 1] = near[x][1] end
			if #near == 0 then ask = far end
			local bestT
			for _, k in ipairs(ask) do
				local t = NQ.Travel.SecondsAt(pos, route[blocks[k].first][3], Lv)
				if not bestT or t < bestT or (t == bestT and k < pick) then pick, bestT = k, t end
			end
		end
		if not pick then   -- nothing may go by the rules above (the log is full): the plan's own next block
			for k in ipairs(blocks) do if not taken[k] then pick = k; break end end
		end
		taken[pick] = true; left = left - 1
		local b = blocks[pick]
		for i = b.first, b.last do
			local st = route[i]
			out[#out + 1] = st
			local x1 = clock[i] and clock[i][2] or xp0
			local x0 = i > 1 and clock[i - 1] and clock[i - 1][2] or 0
			if x1 > x0 then Lv = NQ.AddXP(Lv, x1 - x0) end
			if st[1] == "accept" then active[st[2]] = true; used = used + 1
			elseif st[1] == "turnin" then active[st[2]] = nil; done[st[2]] = true; used = used - 1
			elseif st[1] == "dungeon" then
				for _, qid in ipairs(R.QuestsOfDungeon(st[2])) do
					if active[qid] and Q[qid][F.EIN] == 1 then active[qid] = nil; done[qid] = true; used = used - 1 end
				end
			end
			if st[3] then pos = st[3] end
		end
	end
	local planned = {}
	for id in pairs(inR) do planned[id] = true end
	if not R.RouteOk(out, state.completed or {}, state.log or {}, planned, state.level, state.logDone) then
		dbg("shortest near me: the nearest-first order breaks a quest's rules - keeping the plan's order")
		return route
	end
	return R.Reglue(out, state.log or {})
end

function R.Plan(state)
	R.nowPlan = false   -- (in case a plan "right now" stopped half way)
	R.picked, R.pickedInfo = nil, nil   -- which plan won (withRepaired): the window's chat line after a re-plan
	R.lookOver = nil   -- (the fallback's, in case a plan errored inside it)
	R.riders = {}   -- (each quest of several dungeons gets a run of this plan: PlanWindow)
	if R.NowOn() then return R.PlanNow(state) end
	local prev = R.warmPrev   -- the previous plan (experiment R.X.warm)
	local ladder = R.Ladder()
	NQ.Travel.SetLevel(state.level)
	local db = NQ.db
	-- specific zone: the picked zone's quests (within the rules first); zone by zone: the race's zone route's visit we
	-- are on. No zone picked, the zone done, no route: Best XP's plan
	R.zoneState, R.zoneElite = nil, nil
	if R.SpecificOn() or R.ZoneSeqOn() then
		local zr
		if R.SpecificOn() then zr = R.ZonePlan(state, ladder[1]) else zr = R.ZoneSeqPlan(state, ladder[1]) end
		if zr then
			R.picked = R.SpecificOn() and "zone" or "zoneseq"
			local steps
			zr, steps = R.Finish(zr, state)
			R.lastRoute = zr
			return steps, 1
		end
	end
	for li, rules in ipairs(ladder) do
		R.stage = "all zones"
		-- (the plan may count on abandoning log quests it does not use where the log would overflow: R.FitLog puts
		-- those Abandon steps in once the whole route is known)
		local route = R.PlanPair(state, rules, nil)
		if #route > 0 then
			dbg("planning at level %.2f (%s)", state.level, R.stage or "")
			-- questing mode shortest near me (R.NearOrder)
			if R.NearOn() then
				route = R.NearOrder(route, state); R.picked = "near"
			else
				route = withRepaired(route, state, rules, nil)
				route = R.Variants(route, state, rules, nil, prev)
				if (R.LNS.iters or 0) > 0 then route = R.Improve(route, state, rules, nil) end
				if R.X.hindsight then route = R.Hindsight(route, state, rules, nil) end
			end
			-- (a later pass may leave nothing, e.g. hindsight dropping every quest where grinding projects more:
			-- then the next rung or the fallback plans instead of an empty route)
			if #route > 0 then
				local steps
				route, steps = R.Finish(route, state)
				R.lastRoute = route   -- the stops behind the steps (tests check the shared-kill pairs on it)
				if R.X.warm and not R.NearOn() then R.warmPrev = route end
				return steps, li
			end
		end
	end
	-- no quest fits the player's rules: rather than "go grind", quests however low their monsters (R.X.fallback; the
	-- guard distance and the top monster level stay the player's). Grinding only when not even that is left. A short
	-- plan (FALLBACK_QUESTS): once a few are done the player's rules usually find quests again.
	if R.X.fallback then
		local rules = R.FallbackRules(ladder[1])
		R.lookOver = R.FALLBACK_QUESTS
		R.stage = "all zones, lower-level quests"
		local route = R.PlanPair(state, rules, nil)
		R.lookOver = nil
		-- the same improvement passes as a normal plan (ruin-and-recreate, hindsight), under the fallback's rules (R.Score
		-- decides what is kept). Without them the first plan of every
		-- character (levels 1 to ~9: the normal rules find nothing at level 1) was the raw greedy, never looked at again
		-- (a Dwarf's 24-minute trip to Teldrassil for one quest 10% better than Dun Morogh's). Off: R.X.fbImprove = false
		if #route > 0 and R.NearOn() then
			route = R.NearOrder(route, state)
		elseif #route > 0 and R.X.fbImprove ~= false then
			local stage = R.stage
			if (R.LNS.iters or 0) > 0 then route = R.Improve(route, state, rules, nil) end
			if R.X.hindsight then route = R.Hindsight(route, state, rules, nil) end
			R.stage = stage
		end
		if #route > 0 then
			dbg("planning at level %.2f (%s)", state.level, R.stage)
			R.picked = "fallback"
			local steps
			route, steps = R.Finish(route, state)
			R.lastRoute = route
			if R.X.warm and not R.X.fbNoWarm and not R.NearOn() then R.warmPrev = route end
			return steps, #ladder + 1
		end
	end
	local lv = floor(state.level)
	return { { NQ.STEP.GRIND, 0, 0, 0, 0, state.level, -1, 0, 0, "Grind monsters level " .. max(1, lv - 3) .. "-" .. max(1, lv - 2) .. " nearby", 10 } }, 0
end

local KIND = { accept = NQ.STEP.ACCEPT, obj = NQ.STEP.OBJ, turnin = NQ.STEP.TURNIN, buy = NQ.STEP.BUY, dungeon = NQ.STEP.DUNGEON }
-- abandonAt (R.FitLog): {[stop index] = {{questID, why}, ...}}: Abandon steps right before that stop
function R.ToSteps(route, state, abandonAt)
	local steps, viaShown = {}, {}
	local clock = R.Play(route, state, R.runQuests)   -- {seconds, xp, level at the end of the stop}, one per stop
	local runIds = {}
	for _, ids in pairs(R.runQuests or {}) do for _, id in ipairs(ids) do runIds[id] = true end end
	local finServe = R.RunServes(route, runIds)   -- (several runs of one dungeon: the quests each one is for)
	for i, st in ipairs(route) do
		tick()
		for _, a in ipairs(abandonAt and abandonAt[i] or {}) do
			steps[#steps + 1] = { NQ.STEP.ABANDON, a[1], 0, 0, 0, state.level, -1, 0, 0, a[2], 0 }
		end
		local p = st[3]
		local via, vk = nil, nil
		local vkind, vkey = viaKindKey(st)
		if (st[1] == "obj" and st[5] and not st.rep) or ((st[1] == "accept" and not st.byItem) or st[1] == "turnin") then
			via, vk = viaFirst(st[2], vkind, vkey)
		end
		if via then
			-- travelled to at the cave entrance: show each waypoint as its own step, then the target where it is
			-- ([13] = the waypoint list: "accept" / "turnin", nil = the objectives')
			local sk = st[2] .. ":" .. tostring(vkind)
			if not viaShown[sk] then
				viaShown[sk] = true
				for k = vk, #via do
					local w = via[k]
					steps[#steps + 1] = { NQ.STEP.GO, st[2], w[2], w[3], w[4], state.level, w[5], w[6], w[7], w[1], 0, k, vkind }
				end
			end
			local q0 = NQ.Q[st[2]]
			local op = st[1] == "obj" and st[5] or (q0 and (st[1] == "accept" and q0[F.S] or q0[F.E]))
			if op then p = W(op) end
		end
		local row = { KIND[st[1]], st[2], p[4], p[5], p[6], state.level, p[1], p[2], p[3], "", 0 }
		if st[1] == "obj" and st[5] then row[12], row[13], row[14], row[15] = 0, 0, "", st[5][12] or "" end
		if st.note then row[16] = st.note end   -- sub-step number (Data/Notes.lua)
		if st.rep then row[17] = st.rep end     -- reputation farm {faction, target, mob, kills}
		if st.outside then row[26] = 1 end      -- specific zone: a quest outside the player's settings
		if st[1] == "dungeon" then
			local d = NQ.W.dungeons[st[2]]
			row[10], row[11], row[12] = d[1], floor(d[4] / 60), R.RunList(route, i, finServe)
			row[25] = R.mustMissing and R.mustMissing[st[2]] or nil   -- checked dungeon: {{questID, why}, ...} left out
		end
		if st[1] == "buy" then
			local op = st[5]   -- {.., work, itemID, count, vendor, itemName}
			row[10] = op[10] or ""; row[12] = op[8]; row[13] = op[9] or 1; row[14] = op[11] or ""
		end
		-- [20] NPC(s) the window's clickable verb targets ("A;B"), [21] 1 = hostile (skull) / 0 = friendly (star)
		local q = NQ.Q[st[2]]
		if st[1] == "accept" and q and st.byItem then row[22] = st.byItem   -- [22] item to use (starts the quest)
		elseif st[1] == "accept" and q and st.dropFarm then   -- [27] item to loot here (starts the quest); its droppers
			row[27], row[20], row[21] = st.dropFarm, q[F.SDROP][4], q[F.SDROP][5] == 1 and 0 or 1
			row[28] = q[F.SDROP][5] == 1 and 1 or nil   -- [28] 1 = a friendly NPC hands the item over
		elseif st[1] == "accept" and q then row[20], row[21] = q[F.SNAME], 0
		elseif st[1] == "turnin" and q then row[20], row[21] = q[F.ENAME], 0
		elseif st.note and NQ.Notes[st[2]] then
			local ns = NQ.Notes[st[2]].steps[st.note]
			row[20], row[21] = ns[11], ns[12]
		elseif (st[1] == "obj" or st[1] == "buy") and st[5] then row[20], row[21] = st[5][13], st[5][14]
		end
		row[23] = clock[i] and clock[i][1] / 60   -- [23] minutes from now to the end of this stop (as planned)
		row[24] = clock[i] and clock[i][3]        -- [24] projected level after this stop
		-- done along the way: no step of its own (the arrow keeps to the route); the window pins a line for it instead
		if not st.alongAt then steps[#steps + 1] = row end
	end
	-- flight paths: the first time the route comes within FP_RADIUS yards of an own-faction (or neutral) flight master
	-- we do not know, pick it up there (the guide builder walks these too)
	local FP_RADIUS = 350
	local known, fac, taken = NQ.char.knownTaxi or {}, NQ.faction, {}
	local withFp, inside = {}, {}
	for _, s in ipairs(steps) do
		tick()
		-- past a quest's cave-entrance steps we are inside: no flight path detour between them and the objective
		if s[1] == NQ.STEP.GO then inside[s[2]] = true end
		local skip = s[1] == NQ.STEP.OBJ and inside[s[2]]
		for _, n in ipairs(skip and {} or NQ.W.nodes or {}) do -- {id, continent, x, y, name, faction}
			local id = n[1]
			if not known[id] and not taken[id] and (n[6] == fac or n[6] == "Neutral") and n[2] == s[7] then
				local dx, dy = n[3] - s[8], n[4] - s[9]
				if dx * dx + dy * dy < FP_RADIUS * FP_RADIUS then
					taken[id] = true
					withFp[#withFp + 1] = { NQ.STEP.FP, id, s[3], s[4], s[5], s[6], n[2], n[3], n[4], n[5], 0 }
					local fr = withFp[#withFp]
					if n[7] and n[7] ~= "" then fr[20], fr[21] = n[7], 0 end   -- the flight master
				end
			end
		end
		withFp[#withFp + 1] = s
	end
	steps = withFp
	-- set the hearthstone where the plan keeps returning (>= 4 stops near one inn that is not our bind)
	local counts, inns = {}, {}
	for _, st in ipairs(route) do
		tick()
		local inn = NQ.Travel.NearestInn(st[3])
		if inn then counts[inn[1]] = (counts[inn[1]] or 0) + 1; inns[inn[1]] = inn end
	end
	local bestInn, n = nil, 0
	for npc, c in pairs(counts) do if c > n then bestInn, n = npc, c end end
	if NQ.db.setHearth ~= false and bestInn and n >= 4 and bestInn ~= NQ.char.bindInn then   -- (the step targets the innkeeper, inn[2])
		local inn = inns[bestInn]
		local firstNear
		for i, s in ipairs(steps) do
			local dx, dy = s[8] - inn[9], s[9] - inn[10]
			if s[7] == inn[8] and dx * dx + dy * dy < 450 * 450 then firstNear = i; break end
		end
		if firstNear then
			table.insert(steps, firstNear, { NQ.STEP.SETHEARTH, inn[1], inn[5], inn[6], inn[7], state.level, inn[8], inn[9], inn[10], inn[3], 0 })
		end
	end
	return steps
end

-- ------------------------------------------------------------------ async driver
local job, jobCancelled
-- one plan at a time: a call while one runs does nothing (R.Cancel first to start over). cancelled: called in place of
-- done when the plan is cancelled
function R.Run(state, done, work, cancelled)
	if job then return end
	ops, jobCancelled = 0, cancelled
	local co = coroutine.create(work or function() return R.Plan(state) end)
	local started, slices = GetTime(), 0
	R.progress = { "Starting", 0 }
	if NQ.UI then NQ.UI.Update() end
	-- every frame (the shortest ticker), a slice of at most about R.SLICE_MS
	job = C_Timer.NewTicker(0.01, function(t)
		R.BeginSlice()
		local ok, steps, li = coroutine.resume(co)
		slices = slices + 1
		if not ok then
			t:Cancel(); job = nil; R.progress = nil
			NQ.Print("router error: " .. tostring(steps))
			if NQ.UI then NQ.UI.Update() end
			return
		end
		if coroutine.status(co) == "dead" then
			t:Cancel(); job = nil; R.progress = nil
			if not work then dbg("route ready: %d steps (%.1f s)", #(steps or {}), GetTime() - started) end
			done(steps, li)
		elseif slices % 10 == 0 and NQ.UI then
			NQ.UI.Update()
		end
	end)
end

function R.Busy() return job ~= nil end

-- stop the plan under way, if any: its done is never called. What a half-made plan leaves set and the next one does
-- not set itself before reading it is cleared here
function R.Cancel()
	if not job then return end
	local cancelled = jobCancelled
	job:Cancel(); job, jobCancelled, R.progress = nil, nil, nil
	R.nowPlan, R.lookOver, R.zoneElite, R.riderRoute, R.forceMissing = false, nil, nil, nil, nil
	if cancelled then cancelled() end
end
