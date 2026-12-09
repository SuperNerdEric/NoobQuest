-- NoobQuest guide builder: plays a fresh character from level 1 with the live router (R.Plan, ruin-and-recreate on)
-- and records the steps it walks: the cached guide route (Data/Route_<faction>_<race>[_D].lua). The same planner,
-- travel model and step rows as in game - tools/build_routes.py only loads this into Lua and writes the result.
--
-- The walk is the planner's own forward model (R.Play), made concrete: each stop by travel or the hearthstone, its
-- work time (the real share of a danger charge), kill XP at objective stops, quest XP at turn-ins, run XP at dungeon
-- stops, flight paths learned where the plan picks them up, the hearthstone set where it says. A plan is walked until
-- it has turned in COMMIT quests, then the router plans again from there (as the addon re-plans while you play).
-- Not loaded in game (not in the .toc).
local NQ = NoobQuest
local S = {}
NQ.Sim = S

local F, STEP = NQ.F, NQ.STEP
local floor, max, min, sqrt = math.floor, math.max, math.min, math.sqrt

S.COMMIT = 40          -- turn-ins walked per plan before planning again
S.GRIND_S = 600        -- one grind step when nothing is worth doing
S.WORK_REAL = 1        -- the world's objective work (kills, loot) against the planner's model (benchmark)
S.GRIND_REAL = 1       -- the world's grinding pace against the planner's model (benchmark: what if grinding is slower?)
S.KILL_LVL = true      -- the world's kills take time by monster level (R.KillSeconds), whatever the planner charged
S.START = {            -- first quest giver of each race: zone name, map x, y
	Orc = { "Durotar", 43.3, 68.5 }, Troll = { "Durotar", 43.3, 68.5 }, Undead = { "Tirisfal Glades", 30.2, 71.6 },
	Tauren = { "Mulgore", 44.7, 76.2 }, Human = { "Elwynn Forest", 48.2, 42.9 }, Dwarf = { "Dun Morogh", 29.7, 71.2 },
	Gnome = { "Dun Morogh", 29.7, 71.2 }, NightElf = { "Teldrassil", 58.6, 44.5 },
	SkyborneH = { "Zephras Isle", 50.0, 50.0 }, SkyborneA = { "Zephras Isle", 50.0, 50.0 },
}

local function mapPoint(zoneName, x, y)
	for map, z in pairs(NQ.W.zones) do
		if z[6] == zoneName then
			local cont, minX, minY, maxX, maxY = z[1], z[2], z[3], z[4], z[5]
			return { cont, maxX - y / 100 * (maxX - minX), maxY - x / 100 * (maxY - minY), map, x, y }
		end
	end
end

-- The benchmark's fixed yardstick: XP 6 h ahead when a plan is played from this state, then grinding at 2.2 kills a
-- minute of monsters 2 below. A frozen copy of R.Score as it was when the benchmark was made, so plans built under a
-- changed objective are still judged by one rule (R.Play is the travel and XP model, not the objective).
local REF_HOURS = 6
local function refGrindRate(L) L = floor(L); return NQ.MobXP(L, max(1, L - 2)) * 2.2 / 60 end
local function refGrindXP(L, secs)
	local x = 0
	while secs > 0 do
		local dt = min(600, secs)
		local g = refGrindRate(L) * dt
		x, L, secs = x + g, NQ.AddXP(L, g), secs - dt
	end
	return x
end
function S.RefScore(route, state, runQuests)
	local T = REF_HOURS * 3600
	local c = NQ.Router.Play(route, state, runQuests)
	if #c == 0 then return refGrindXP(state.level, T) end
	local pt, px, x = 0, 0, nil
	for _, p in ipairs(c) do
		if p[1] >= T then x = px + (p[2] - px) * (p[1] > pt and (T - pt) / (p[1] - pt) or 1); break end
		pt, px = p[1], p[2]
	end
	if x then return x end
	local e = c[#c]
	return e[2] + refGrindXP(NQ.AddXP(state.level, e[2]), T - e[1])
end

-- a plan's fingerprint: its stops in order (kind and quest / dungeon id)
function S.RouteKey(route)
	local t = {}
	for i, st in ipairs(route or {}) do t[i] = st[1]:sub(1, 1) .. st[2] end
	return table.concat(t, " ")
end

-- opts: {faction = "Horde"|"Alliance", race, class = "WARRIOR", dungeons = bool, toLevel = 60, lns = iterations,
--        seed = number, log = function(msg)}. Returns rows (NQ.Route format, level at each step), summary.
-- Benchmark options (tools/bench_router.py): start (a mid-game state, below), useCached (repair the guide route as
-- in game), db (setting overrides), onPlan(info) (each plan run in a timed coroutine), maxHours (stop after this).
function S.Build(opts)
	local R, T = NQ.Router, NQ.Travel
	local log = opts.log or function() end
	-- a fresh character: default settings, nothing known, no guide route to repair (this builds it)
	NQ.db = {}
	for k, v in pairs(NQ.defaults) do NQ.db[k] = v end
	NQ.db.includeDungeons, NQ.db.useCached, NQ.db.debugRoute = opts.dungeons and true or false, opts.useCached and true or false, opts.debug or false
	for k, v in pairs(opts.db or {}) do NQ.db[k] = v end   -- setting overrides (tools/bench_router.py)
	NQ.char = { skipped = {}, keepInLog = {}, noteDone = {}, knownTaxi = {}, routeIndex = 1 }
	NQ.faction, NQ.race, NQ.class = opts.faction, opts.race, opts.class or "WARRIOR"
	NQ.LoadData(NQ.faction, NQ.race)
	-- the builder makes the guide, so it has none to repair; the benchmark plans as in game (useCached: repair it)
	if not opts.useCached then NQ.Route = {} end
	T.Dirty()
	R.LNS.iters = opts.lns or 0
	R.SeedRandom(opts.seed or 1)

	-- the world as the router reads it: quest log progress, reputation, bags, hearthstone
	local clock = 0                -- seconds played
	local objDone, rep, bags = {}, {}, {}
	local hsReadyAt = 0
	NQ.ObjProgress = function(id, name)
		local d = objDone[id]
		if d and d[(name or ""):lower()] then return true, 1 end
		return nil
	end
	NQ.Rep = function(f) return rep[f] or NQ.REP_START[f] or 0 end   -- a fresh character: everyone's starting standing
	NQ.HaveItem = function(item, n) return (bags[item] or 0) >= (n or 1) end
	NQ.ItemCount = function(item) return bags[item] or 0 end
	R.SHARED_DROPS = false   -- looted items are not kept in this world's bags: each quest is credited its own farm
	local st0 = S.START[NQ.race]
	local state = { level = 1, completed = {}, log = {}, logDone = {}, progress = {}, logCount = 0,
		pos = mapPoint(st0[1], st0[2], st0[3]), hsReady = true, hsReadyAt = 0 }
	NQ.state = state
	-- a mid-game start (tools/bench_router.py): opts.start = {level, completed = {ids}, pos = travel point,
	-- bind = travel point, bindInn = npc, taxi = {node ids}}
	local start = opts.start
	if start then
		state.level = start.level or 1
		for _, id in ipairs(start.completed or {}) do state.completed[id] = true end
		if start.pos then state.pos = start.pos end
		for _, n in ipairs(start.taxi or {}) do NQ.char.knownTaxi[n] = true end
		if start.bind then state.bind = start.bind; NQ.char.bindInn = start.bindInn end
		T.Dirty()
	end
	if not state.bind then
		local inn = T.NearestInn(state.pos, 3000)
		if inn then state.bind = { inn[8], inn[9], inn[10], inn[5], inn[6], inn[7] }; NQ.char.bindInn = inn[1] end
	end

	local rows, xpTotal, grindS, stats = {}, 0, 0, { quests = 0, windows = 0, hearths = 0 }
	local objWork = {}             -- quest -> its objective stops' work when picked up (each stop earns its share of kills)
	local boughtWork = {}          -- quest -> farm work of items bought at the Auction House before the accept (kills never earned)
	S.levelClock = {}              -- level -> seconds played when it was reached (comparing journeys level by level)
	local function addXP(x)
		local L0 = state.level
		xpTotal = xpTotal + x; state.level = NQ.AddXP(state.level, x)
		for L = floor(L0) + 1, floor(state.level) do if not S.levelClock[L] then S.levelClock[L] = clock end end
	end
	local function emit(row)
		local r = {}
		for k, v in pairs(row) do r[k] = v end
		r[6] = floor(state.level * 100 + 0.5) / 100
		rows[#rows + 1] = r
		S.times[#rows] = clock
	end
	S.times = {}
	local function killXP(q, L)
		local k = 0
		for _, kk in ipairs(q[F.KILLS] or {}) do k = k + kk[1] * NQ.MobXP(floor(L), kk[2]) end
		return k
	end
	local function hsSync()
		state.hsReady = clock >= hsReadyAt
		state.hsReadyAt = GetTime() + max(0, hsReadyAt - clock)
	end
	local function leftStops(id, q)   -- objective / buy stops still to do for a quest in the log
		local n = 0
		for _, s in ipairs(R.QuestStops(id, q, true, false, state.pos)) do
			if s[1] ~= "turnin" and s[1] ~= "accept" then n = n + 1 end
		end
		return n
	end
	local function travel(to)       -- by the faster of walking/flying and the hearthstone; returns seconds
		local leg = T.SecondsAt(state.pos, to, state.level)
		hsSync()
		if state.bind and state.hsReady then
			local h = T.HS_CAST + T.SecondsAt(state.bind, to, state.level)
			if h + 60 < leg then
				hsReadyAt = clock + 3600
				local b = state.bind
				emit({ STEP.HEARTH, 0, b[4], b[5], b[6], 0, b[1], b[2], b[3], "", 0 })
				stats.hearths = stats.hearths + 1
				return h
			end
		end
		return leg
	end
	local function abandon(id)
		if state.log[id] then
			state.log[id], state.logDone[id], objDone[id] = nil, nil, nil
			state.logCount = state.logCount - 1
		end
	end

	-- one stop of the plan, as the player does it. Returns "turnin" for a turn-in, true for any other done stop.
	-- force: accept even when our data says its prerequisites are not done (a fixed route that knows better)
	local function walk(stop, force, row)   -- row: its step row (a run's row lists the quests that run is for)
		local kind, id = stop[1], stop[2]
		local q = NQ.Q[id]
		if kind == "accept" then
			if state.completed[id] or state.log[id] or not (force or R.PrereqsMet(q, state.completed, state.log))
				or floor(state.level + 1e-9) < (q[F.RL] or 1) then return false end
		elseif kind == "obj" then
			if not state.log[id] and not R.AcceptLast(id) then return false end
		elseif kind == "buy" then   -- (may come before the accept)
			if state.completed[id] then return false end
		elseif kind == "turnin" then
			if not state.log[id] or not state.logDone[id] then return false end
		end
		local work = stop[4] + ((S.KILL_LVL and 1 or 0) - (stop.kon and 1 or 0)) * (stop.kfix or 0)
		clock = clock + travel(stop[3]) + work * (stop[1] == "obj" and S.WORK_REAL or 1) - (1 - R.DANGER_REAL) * (stop.danger or 0)
		state.pos = stop[3]
		if kind == "accept" then
			state.log[id] = true; state.logCount = state.logCount + 1
			local w = 0
			for _, s in ipairs(R.QuestStops(id, q, true, false, state.pos)) do
				if s[1] == "obj" and not s.rep then w = w + s[4] end
			end
			objWork[id] = w + (boughtWork[id] or 0)
			if leftStops(id, q) == 0 then state.logDone[id] = true end
		elseif kind == "obj" or kind == "buy" then
			local p = stop[5]
			if stop.rep then   -- the farm reaches the target standing; the same kills cost the other side standing
				local rp = stop.rep
				local plan = R.RepPlan(q, state.level, NQ.db.above)
				if plan and plan.xp then addXP(plan.xp) end
				rep[rp[1]] = max(NQ.Rep(rp[1]), rp[2])
				if plan and (plan.sideFaction or 0) ~= 0 then rep[plan.sideFaction] = NQ.Rep(plan.sideFaction) - (plan.sideLoss or 0) end   -- sideLoss: standing lost
			elseif kind == "buy" then
				if p and p[8] then bags[p[8]] = (bags[p[8]] or 0) + (p[9] or 1) end
				-- bought instead of farmed: picked up already, its farm stop is in objWork; before, it is added at the accept
				if stop.farmWork and not state.log[id] then boughtWork[id] = (boughtWork[id] or 0) + stop.farmWork end
			else
				local full = stop.full or stop[4]
				if objWork[id] and objWork[id] > 0 then
					addXP(killXP(q, state.level) * min(1, full / objWork[id]) * (stop.glued and stop[4] / full or 1))
				end
			end
			if stop.note then NQ.char.noteDone[id .. ":" .. stop.note] = true end
			objDone[id] = objDone[id] or {}
			objDone[id][((p and p[12]) or ""):lower()] = true
			if leftStops(id, q) == 0 then state.logDone[id] = true end
		elseif kind == "turnin" then
			local x = NQ.QuestXP(floor(state.level), q[F.QL] > 0 and q[F.QL] or floor(state.level), q[F.XP], NQ.db.restBonus)
			if (objWork[id] or 0) == 0 then x = x + killXP(q, state.level) end   -- no objective stop: kills come with it
			x = x + R.PathReal(q, state.level)   -- monsters in the way of its walk: the small share the router counts
			addXP(x)
			local gain = q[F.REPGAIN]   -- standing earned (gates later quests); 0 = none
			if type(gain) == "table" then for _, g in ipairs(gain) do rep[g[1]] = NQ.Rep(g[1]) + g[2] end end
			-- the items it asked for go with it (another quest wanting the same item buys its own)
			local gone = {}
			for _, p in ipairs(q[F.OBJ] or {}) do
				local it = p[8]
				if it and it > 0 and not gone[it] then gone[it] = true; bags[it] = max(0, (bags[it] or 0) - (p[9] or 1)) end
			end
			state.completed[id] = true
			abandon(id)
			stats.quests = stats.quests + 1
			return "turnin"
		elseif kind == "dungeon" then
			addXP(NQ.DungeonRunXP(id, state.level))
			for _, qid in ipairs((row and type(row[12]) == "table" and row[12]) or (R.runQuests and R.runQuests[id]) or {}) do
				local dq = NQ.Q[qid]
				if dq and not state.completed[qid] then
					if not state.log[qid] and dq[F.SIN] == 1 then state.log[qid] = true; state.logCount = state.logCount + 1 end
					local note = NQ.Notes[qid]
					if state.log[qid] and note and note.afterRun and note.runObjs then
						-- the item from the run is in hand; the objectives done with it come after the run (R.RunDone)
						objDone[qid] = objDone[qid] or {}
						for _, nm in ipairs(note.runObjs) do objDone[qid][nm:lower()] = true end
						if leftStops(qid, dq) == 0 then state.logDone[qid] = true end
					elseif state.log[qid] then
						state.logDone[qid] = true   -- its objectives are inside
						if dq[F.EIN] == 1 then
							addXP(NQ.QuestXP(floor(state.level), dq[F.QL] > 0 and dq[F.QL] or floor(state.level), dq[F.XP], NQ.db.restBonus))
							state.completed[qid] = true; abandon(qid); stats.quests = stats.quests + 1
						end
					end
				end
			end
		end
		return true
	end

	-- a fixed route instead of the router (tools/bench_router.py --rxp: the RestedXP guides, tools/rxp_extract.py),
	-- played in the same world: each step in order, skipped when its level / quest conditions fail (as RXP skips it)
	if opts.follow then
		local xpTo = NQ.W.xpToNext
		local fs = { missing = 0, prereq = 0, implicit = 0, forcedObj = 0, levelGrindMinutes = 0, steps = 0, skipped = 0 }
		local missing = {}
		local function target(lv, xp)   -- the fractional level of .xp lv(+xp)
			xp = xp or 0
			if xp < 0 then return lv - 1 + max(0, (xpTo[lv - 1] + xp) / xpTo[lv - 1]) end
			if xp >= 1 then return lv + min(0.999, xp / xpTo[lv]) end
			return lv + xp
		end
		local function grindTo(L)   -- seconds spent grinding up to level L
			local t0 = clock
			while state.level < L - 1e-9 and state.level < 60 do
				local lv = floor(state.level)
				local x = (min(L, lv + 1) - state.level) * xpTo[lv]
				clock = clock + x / (R.GrindRate(state.level) * S.GRIND_REAL)
				addXP(x + 1e-6)
			end
			grindS = grindS + (clock - t0)
			return clock - t0
		end
		local function holds(c)
			local k = c[1]
			if k == "minLevel" then return state.level + 1e-9 >= target(c[2], c[3]) end
			if k == "maxLevel" then return state.level + 1e-9 < target(c[2], c[3]) end
			for _, id in ipairs(c[2]) do
				local ok
				if k == "onQuest" then ok = state.log[id]
				elseif k == "notOnQuest" then ok = not state.log[id]
				elseif k == "turnedIn" then ok = state.completed[id]
				elseif k == "questComplete" then ok = state.log[id] and state.logDone[id]
				elseif k == "available" then ok = not state.completed[id] and not state.log[id] end
				if ok then return true end
			end
			return false
		end
		local function doObjs(id, q)
			R.planLevel = state.level
			local t0 = clock
			for _, s in ipairs(R.QuestStops(id, q, true, false, state.pos)) do
				if s[1] == "obj" or s[1] == "buy" then walk(s) end
			end
			state.logDone[id] = true   -- (objectives our data cannot place count as done)
			if clock - t0 > (fs.worstMinutes or 0) * 60 then fs.worstMinutes, fs.worstQuest = (clock - t0) / 60, id end
		end
		local function accept(id)
			local q = NQ.Q[id]
			if not q then
				if not missing[id] then missing[id] = true; fs.missing = fs.missing + 1 end
				return
			end
			if state.completed[id] or state.log[id] then return end
			if floor(state.level + 1e-9) < (q[F.RL] or 1) then fs.levelGrindMinutes = fs.levelGrindMinutes + grindTo(q[F.RL]) / 60 end
			if not R.PrereqsMet(q, state.completed, state.log) then fs.prereq = fs.prereq + 1 end
			R.planLevel = state.level
			for _, s in ipairs(R.QuestStops(id, q, false, false, state.pos)) do   -- (acceptLast: after its objectives)
				if s[1] == "accept" then walk(s, true); break end
				if s[1] == "obj" or s[1] == "buy" then walk(s) end
			end
		end
		local function turnin(id)
			local q = NQ.Q[id]
			if not q or state.completed[id] then return end
			if not state.log[id] then   -- taken where the route does not say (an item, an escort's end): take it now
				accept(id)
				if not state.log[id] then return end
				fs.implicit = fs.implicit + 1
			end
			if not state.logDone[id] then fs.forcedObj = fs.forcedObj + 1; doObjs(id, q) end
			R.planLevel = state.level
			local stops = R.QuestStops(id, q, true, true, state.pos)
			local s = stops[#stops]
			if s and s[1] == "turnin" then walk(s) end
		end
		for _, step in ipairs(opts.follow) do
			if state.level >= (opts.toLevel or 60) or clock >= (opts.maxHours or math.huge) * 3600 then break end
			local ok = true
			for _, c in ipairs(step.c or {}) do if not holds(c) then ok = false; break end end
			if not ok then fs.skipped = fs.skipped + 1 else
				fs.steps = fs.steps + 1
				for _, a in ipairs(step.a) do
					local k = a[1]
					if k == "accept" then accept(a[2])
					elseif k == "complete" then
						local q = NQ.Q[a[2]]
						if q and state.log[a[2]] and not state.logDone[a[2]] then doObjs(a[2], q) end
					elseif k == "turnin" then turnin(a[2])
					elseif k == "xp" then grindTo(target(a[2], a[3]))
					elseif k == "fp" or k == "home" then
						local p = a[2]
						if p[1] == state.pos[1] then clock = clock + travel(p); state.pos = p end
						if k == "fp" then
							local best, bd
							for _, n in ipairs(NQ.W.nodes) do   -- {id, continent, x, y, name, faction}
								if n[2] == p[1] then
									local d = sqrt((n[3] - p[2]) ^ 2 + (n[4] - p[3]) ^ 2)
									if not bd or d < bd then best, bd = n, d end
								end
							end
							if best and bd < 300 then NQ.char.knownTaxi[best[1]] = true; T.Dirty() end
						else
							local inn = T.NearestInn(p, 500)
							if inn then state.bind = { inn[8], inn[9], inn[10], inn[5], inn[6], inn[7] }; NQ.char.bindInn = inn[1] end
						end
					end
				end
			end
		end
		return rows, {
			hours = clock / 3600, level = state.level, quests = stats.quests, windows = 0, hearths = stats.hearths,
			grindMinutes = grindS / 60, xp = xpTotal, follow = fs,
		}
	end

	local KIND = { [STEP.ACCEPT] = true, [STEP.OBJ] = true, [STEP.TURNIN] = true, [STEP.BUY] = true, [STEP.DUNGEON] = true }
	local toLevel, stuck = opts.toLevel or 60, 0
	while state.level < toLevel and clock < (opts.maxHours or math.huge) * 3600 do
		stats.windows = stats.windows + 1
		hsSync()
		local steps
		if opts.onPlan then
			-- benchmark: plan in a coroutine as the addon does, timing each slice (the longest is the worst frame hitch)
			local co = coroutine.create(function() return R.Plan(state) end)
			local tc = R.TickCount or function() return 0 end   -- older routers (benchmarked as the base) lack it
			local t0, ticks0, slices, maxSlice = os.clock(), tc(), 0, 0
			-- sample the running function every 20000 VM instructions; samples from slices over 15 ms are kept, so
			-- the benchmark can name the code that runs too long without reaching a tick()
			local cur, slow = {}, {}
			if debug and debug.sethook then
				debug.sethook(co, function()
					local i = debug.getinfo(2, "Sn")
					if i then
						local k = (i.short_src or "?"):match("[^/\\]*$") .. ":" .. (i.linedefined or 0) .. " " .. (i.name or "?")
						cur[k] = (cur[k] or 0) + 1
					end
				end, "", 20000)
			end
			while true do
				local s0 = os.clock()
				if R.BeginSlice then R.BeginSlice() end
				local ok, res = coroutine.resume(co)
				local dt = os.clock() - s0
				slices = slices + 1
				if dt > maxSlice then maxSlice = dt end
				if dt > 0.015 then   -- a long slice: keep where its samples landed
					for k, n in pairs(cur) do slow[k] = (slow[k] or 0) + n end
				end
				for k in pairs(cur) do cur[k] = nil end
				if not ok then error(res) end
				if coroutine.status(co) == "dead" then steps = res; break end
			end
			opts.onPlan({ window = stats.windows, level = state.level, clock = clock, cpu = os.clock() - t0,
				ticks = tc() - ticks0, slices = slices, maxSlice = maxSlice,
				score = R.lastRoute and S.RefScore(R.lastRoute, state, R.runQuests) or S.RefScore({}, state, {}),
				key = S.RouteKey(R.lastRoute), slow = slow })
		else
			steps = R.Plan(state)
		end
		local route = R.lastRoute
		R.lastRoute = nil
		local did, turned, si = 0, 0, 1
		if steps[1] and steps[1][1] == STEP.GRIND then
			local g = R.GrindRate(state.level) * S.GRIND_S * S.GRIND_REAL
			local last = rows[#rows]
			if last and last[1] == STEP.GRIND then last[11] = last[11] + S.GRIND_S / 60
			else emit({ STEP.GRIND, 0, 0, 0, 0, 0, -1, 0, 0, steps[1][10], S.GRIND_S / 60 }) end
			clock = clock + S.GRIND_S; grindS = grindS + S.GRIND_S
			addXP(g)
			did = 1
		else
			-- log quests the plan leaves out are dropped (a quest left in the log can close others)
			for _, d in ipairs(R.dropped or {}) do
				if state.log[d[1]] then emit({ STEP.ABANDON, d[1], 0, 0, 0, 0, -1, 0, 0, "", 0 }); abandon(d[1]) end
			end
			for _, row in ipairs(steps) do
				if state.level >= toLevel then break end
				local t = row[1]
				if KIND[t] then
					-- stops done along the way have no step row (the window pins a line): do them where they fall
					while route and route[si] and route[si].alongAt do
						if not (turned >= S.COMMIT) then walk(route[si]) end
						si = si + 1
					end
					local stop = route and route[si]
					si = si + 1
					if not stop then break end
					if turned >= S.COMMIT and stop[1] ~= "turnin" then break end
					local r = walk(stop, nil, row)
					if r then
						emit(row); did = did + 1
						if r == "turnin" then turned = turned + 1 end
					end
				elseif t == STEP.ABANDON then
					if state.log[row[2]] then emit(row); abandon(row[2]) end
				elseif t == STEP.FP then
					if not NQ.char.knownTaxi[row[2]] then   -- a detour to the flight master next to the next stop
						local nxt = route and route[si] and route[si][3]
						if nxt and nxt[1] == row[7] then
							local dx, dy = row[8] - nxt[2], row[9] - nxt[3]
							clock = clock + 2 * sqrt(dx * dx + dy * dy) * 1.35 / (state.level >= T.MOUNT_LEVEL and 11.2 or 7.0)
						end
						NQ.char.knownTaxi[row[2]] = true; T.Dirty()
						emit(row)
					end
				elseif t == STEP.SETHEARTH then
					if NQ.char.bindInn ~= row[2] then
						local nxt = route and route[si] and route[si][3]
						if nxt and nxt[1] == row[7] then
							local dx, dy = row[8] - nxt[2], row[9] - nxt[3]
							clock = clock + 2 * sqrt(dx * dx + dy * dy) * 1.35 / (state.level >= T.MOUNT_LEVEL and 11.2 or 7.0) + 15
						end
						state.bind = { row[7], row[8], row[9], row[3], row[4], row[5] }
						NQ.char.bindInn = row[2]
						emit(row)
					end
				elseif t == STEP.GO then
					NQ.Router.ViaMark(row[2], row[12] or 1, row[13])
					emit(row)
				end
			end
		end
		if did == 0 then
			-- nothing of the plan could be walked (objectives the data cannot reach): drop the log and grind a little
			stuck = stuck + 1
			for id in pairs(state.log) do emit({ STEP.ABANDON, id, 0, 0, 0, 0, -1, 0, 0, "", 0 }); abandon(id); NQ.char.skipped[id] = true end
			addXP(R.GrindRate(state.level) * S.GRIND_S * S.GRIND_REAL); clock = clock + S.GRIND_S; grindS = grindS + S.GRIND_S
			if stuck > 50 then break end
		else
			stuck = 0
		end
		if stats.windows % 5 == 0 then
			log(string.format("level %.2f after %.1f h, %d quests, %d windows", state.level, clock / 3600, stats.quests, stats.windows))
		end
	end
	return rows, {
		hours = clock / 3600, level = state.level, quests = stats.quests, windows = stats.windows, hearths = stats.hearths,
		grindMinutes = grindS / 60, xp = xpTotal, lnsTried = R.LNS.tried, lnsKept = R.LNS.kept, lnsGain = R.LNS.gain,
	}
end

-- ------------------------------------------------------------------ questing mode "Zone by zone": the zone route
-- The zone visits that reach toLevel soonest for a fresh character of the race (tools/build_zone_routes.py ->
-- data/zones_<F>_<race>.json -> Data/Zones_<F>_<race>.lua, NQ.ZoneRoute). A visit is the game's Specific zone plan
-- of that zone's quests within the default settings (Router.lua R.ZonePlan's first part: R.ZoneOrder), its end state
-- the planner's own forward model (R.Play, R.StateAfter). Beam search: each state takes the `width` zones whose
-- quests within the rules we may do now give the most XP (passing zones whose plan is empty); the `beam` states that
-- would reach toLevel soonest go on (one per set of zones visited): time so far plus grinding the rest of the way
-- (forward only: the same grind rate the visits grind at, so a visit gains only where its quests beat grinding and
-- another zone's quests always win over grinding). The search goes on while a state may still beat the soonest
-- one at toLevel; that one wins, however many visits it takes.
-- Where no zone has a quest left that can be planned, the character grinds a level (not a visit). Within a visit, a
-- zone whose next quest within the rules opens within grindGap levels is ground up to it (R.ZoneGrindTo; game too).
-- opts: faction, race, toLevel, beam, width, iters, seed, grindGap (R.ZONE_GRIND_GAP), log.
function S.ZoneSearch(opts)
	local R, T = NQ.Router, NQ.Travel
	local log = opts.log or function() end
	NQ.db = {}
	for k, v in pairs(NQ.defaults) do NQ.db[k] = v end
	NQ.db.includeDungeons, NQ.db.useCached, NQ.db.debugRoute = false, false, false
	NQ.char = { skipped = {}, keepInLog = {}, noteDone = {}, knownTaxi = {}, routeIndex = 1 }
	NQ.faction, NQ.race, NQ.class = opts.faction, opts.race, "WARRIOR"
	NQ.LoadData(NQ.faction, NQ.race)
	NQ.Route = {}
	T.Dirty()
	R.SeedRandom(opts.seed or 1)
	NQ.ObjProgress = function() return nil end
	NQ.Rep = function(f) return NQ.REP_START[f] or 0 end
	NQ.HaveItem = function() return false end
	NQ.ItemCount = function() return 0 end
	R.SHARED_DROPS = false
	local st0 = S.START[NQ.race]
	local state = { level = 1, completed = {}, log = {}, logDone = {}, progress = {}, logCount = 0,
		pos = mapPoint(st0[1], st0[2], st0[3]), hsReady = true, hsReadyAt = 0 }
	local inn = T.NearestInn(state.pos, 3000)
	if inn then state.bind = { inn[8], inn[9], inn[10], inn[5], inn[6], inn[7] } end
	NQ.state = state
	R.ZONE_ITERS = opts.iters or 8
	local toLevel, B, K = opts.toLevel or 60, opts.beam or 6, opts.width or 8
	local gap = opts.grindGap or R.ZONE_GRIND_GAP
	local xpTo = NQ.W.xpToNext
	local rules = R.Ladder()[1]
	local plans = 0

	local function grind(s)   -- one level's grinding: seconds
		local lv = floor(s.level)
		local t = (lv + 1 - s.level) * (xpTo[lv] or 0) / R.GrindRate(s.level)
		s.level = lv + 1
		return t
	end
	local function children(node)
		local s = node.st
		NQ.state = s
		T.SetLevel(s.level)
		R.planLevel = s.level
		local cands = {}
		for z, qs in pairs(R.ZoneQuests(s, rules)) do
			local zw = NQ.W.zones[z]
			if zw and zw[6] and zw[6] ~= "" then
				-- ranked by the XP of its quests within the rules we may do now (by level: R.Window)
				local only, v = {}, 0
				for id, fits in pairs(qs) do
					if fits then
						only[id] = true
						local lo = R.Window(NQ.Q[id], rules)
						if lo and lo <= s.level + 1e-9 then v = v + R.Value(NQ.Q[id], s.level, nil, NQ.db) end
					end
				end
				if v > 0 then cands[#cands + 1] = { z = z, v = v, only = only } end
			end
		end
		table.sort(cands, function(a, b) if a.v ~= b.v then return a.v > b.v end return a.z < b.z end)
		local out = {}
		for i = 1, #cands do   -- (until `width` zones give a visit)
			if #out >= K then break end
			local c = cands[i]
			NQ.state = s
			T.SetLevel(s.level)
			-- a visit: the zone's plan, again from where it ends while more of its quests can be planned (a plan stops
			-- where the next quest needs a level it does not reach; in game the re-plans carry on there the same way)
			-- With grindGap, a visit whose zone has quests within the rules left that open within grindGap levels
			-- grinds there up to the first of them and carries on (R.ZoneGrindTo: the same in game)
			local s2, secs, nq, only, gs = s, 0, 0, c.only, 0
			for _ = 1, 40 do
				NQ.state = s2
				T.SetLevel(s2.level)
				R.planLevel = s2.level
				local r = R.ZoneOrder(s2, rules, R.ZoneSet(c.z), only)
				plans = plans + 1
				if #r == 0 then
					local to = nq > 0 and R.ZoneGrindTo(s2, rules, c.z, gap)
					if not to then break end
					local s3 = {}
					for k, v in pairs(s2) do s3[k] = v end
					local t = 0
					while s3.level < to - 1e-9 do
						local lv = floor(s3.level)
						local up = min(to, lv + 1)
						t = t + (up - s3.level) * (xpTo[lv] or 0) / R.GrindRate(s3.level)
						s3.level = up
					end
					s2, secs, gs = s3, secs + t, gs + t
					NQ.state = s2
					T.SetLevel(s2.level)
					R.planLevel = s2.level
					only = {}
					for id, fits in pairs((R.ZoneQuests(s2, rules))[c.z] or {}) do if fits then only[id] = true end end
					r = R.ZoneOrder(s2, rules, R.ZoneSet(c.z), only)
					plans = plans + 1
					if #r == 0 then break end
				end
				local curve = R.Play(r, s2, nil)
				secs = secs + (curve[#curve] and curve[#curve][1] or 0)
				nq = nq + R.QuestCount(r)
				s2 = R.StateAfter(s2, r, curve)
				s2.progress = {}
				if s2.level >= toLevel then break end
				only = {}
				for id, fits in pairs((R.ZoneQuests(s2, rules))[c.z] or {}) do if fits then only[id] = true end end
				if not next(only) then break end
			end
			if nq > 0 then
				local path = {}
				for j, v in ipairs(node.path) do path[j] = v end
				path[#path + 1] = { zone = c.z, name = NQ.W.zones[c.z][6], from = floor(s.level * 100) / 100,
					to = floor(min(s2.level, toLevel) * 100) / 100, quests = nq, minutes = floor(secs / 60 + 0.5), grindMinutes = floor(gs / 60 + 0.5) }
				out[#out + 1] = { st = s2, clock = node.clock + secs, path = path, grind = node.grind + gs }
			end
		end
		return out
	end

	-- seconds to grind from level L to toLevel (what a state still needs if no quest helped any more)
	local function grindLeft(L)
		local t = 0
		while L < toLevel - 1e-9 do
			local lv = floor(L)
			local up = min(toLevel, lv + 1)
			t = t + (up - L) * (xpTo[lv] or 0) / R.GrindRate(L)
			L = up
		end
		return t
	end
	local function eta(k) return k.clock + grindLeft(k.st.level) end

	local beam = { { st = state, clock = 0, path = {}, grind = 0 } }
	local won
	for depth = 1, opts.maxVisits or 100 do
		local nxt = {}
		for _, node in ipairs(beam) do
			local kids = children(node)
			-- nothing can be planned: grind a level and try again (not a visit)
			while #kids == 0 and node.st.level < toLevel do
				if opts.debugGrind then
					local ids = {}
					for id in pairs(node.st.log) do ids[#ids + 1] = id .. (node.st.logDone[id] and "d" or "") end
					log(string.format("grind at %.2f: log %d [%s]", node.st.level, node.st.logCount or -1, table.concat(ids, " ")))
				end
				local t = grind(node.st)
				node.clock, node.grind = node.clock + t, node.grind + t
				kids = children(node)
			end
			for _, k in ipairs(kids) do nxt[#nxt + 1] = k end
			-- (ground all the way to toLevel: done as it is)
			if #kids == 0 and (not won or node.clock < won.clock) then won = node end
		end
		if #nxt == 0 then break end
		local open = {}
		for _, k in ipairs(nxt) do
			if k.st.level >= toLevel - 1e-9 then
				if not won or k.clock < won.clock then won = k end
			else
				k.eta = eta(k)
				open[#open + 1] = k
			end
		end
		-- (a state goes on only while it may still beat the soonest one at toLevel)
		local live = {}
		for _, k in ipairs(open) do if not won or k.eta < won.clock then live[#live + 1] = k end end
		if #live == 0 then break end
		table.sort(live, function(a, b)
			if math.abs(a.eta - b.eta) > 1e-6 then return a.eta < b.eta end
			return a.st.level > b.st.level
		end)
		beam = {}
		local seen = {}
		for _, k in ipairs(live) do
			local zs = {}
			for _, v in ipairs(k.path) do zs[#zs + 1] = v.zone end
			table.sort(zs)
			local key = table.concat(zs, ",")
			if not seen[key] then
				seen[key] = true
				beam[#beam + 1] = k
				if #beam >= B then break end
			end
		end
		local top = beam[1]
		log(string.format("%d visits: level %.2f after %.1f h, %.1f h to go (%d plans)", depth, top.st.level, top.clock / 3600,
			(top.eta - top.clock) / 3600, plans))
	end
	if not won then   -- (toLevel not reached: the highest state)
		won = beam[1]
		for _, k in ipairs(beam) do if k.st.level > won.st.level then won = k end end
	end
	return won.path, { nvisits = #won.path, hours = won.clock / 3600, level = won.st.level, grindHours = won.grind / 3600,
		plans = plans }
end
