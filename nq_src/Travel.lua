-- NoobQuest travel model: walking (real path yards baked offline, else run speed x path factor), known flight paths,
-- boats/zeppelins/lifts (average wait + ride) and the hearthstone. The guide builder (Simulate.lua) uses this same
-- model, so cached and live routes agree.
-- The node-to-node table is rebuilt (Floyd-Warshall, ~100 nodes) only when known flight paths change.
local NQ = NoobQuest
local T = {}
NQ.Travel = T

local sqrt, huge, floor, abs = math.sqrt, math.huge, math.floor, math.abs
local RUN, MOUNT40, PATH = 7.0, 11.2, 1.35
T.HS_CAST = 25

T.MOUNT_LEVEL = 40
-- one model per speed (on foot, mounted), each with its own node-to-node table and caches; nodes are shared
local nodes, taxiIndex, nodesDirty = nil, {}, true
local models = {}
local speed = RUN   -- the default model's speed (the player's level now)

local function dist(ax, ay, bx, by)
	local dx, dy = ax - bx, ay - by
	return sqrt(dx * dx + dy * dy)
end

local function key(p) return p[1] .. ":" .. floor(p[2]) .. ":" .. floor(p[3]) end
local WEAK = { __mode = "k" }   -- caches keyed by point tables: a point no longer used can be collected

-- ------------------------------------------------------------------ baked walks
-- Real walking yards between the places the router travels between (Data/Walks.lua, baked offline by
-- tools/bake_walks.py with the embedded navigation's own collision-map search). Yards, not seconds: the same path
-- serves every speed. K.p: flat {continent, x, y, ...} (place id = position / 3); K.c[id]: the place's costs,
-- 6-symbol records (target id, yards) sorted by target id; K.a[id]: its nearest hubs / fast-travel points (3 symbols
-- each), the stepping stones for pairs not baked directly.
-- A place matches by its exact world position; any other point (where the player stands) snaps to the nearest place
-- within SNAP yd and walks that bit by the straight-line estimate. Only what neither reaches uses straight line x PATH.
T.MOUNT_UP = 2      -- seconds to mount for a walking leg when mounted (legs over 30 yd)
local SNAP = 150
local SYM = {}
do
	local abc = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
	for i = 1, 64 do SYM[string.byte(abc, i)] = i - 1 end
end
local byte = string.byte
local walkId, walkGrid, walkCost, walkAnch, walkPts   -- built on first use from NQ.Walks
local snapCache, snapCount, ydCache, ydCount = {}, 0, {}, 0
T.stats = { exact = 0, anchors = 0, snapped = 0, network = 0, formula = 0 }   -- how each distinct pair was answered

local function initWalks()
	walkId, walkGrid = {}, {}
	local K = NQ.Walks
	if not (K and K.p) then return end
	walkPts, walkCost, walkAnch = K.p, K.c or {}, K.a or {}
	for i = 1, #walkPts / 3 do
		local c, x, y = walkPts[3 * i - 2], walkPts[3 * i - 1], walkPts[3 * i]
		walkId[c .. ":" .. x .. ":" .. y] = i
		local g = c .. ":" .. floor(x / SNAP) .. ":" .. floor(y / SNAP)
		local cell = walkGrid[g]
		if not cell then cell = {}; walkGrid[g] = cell end
		cell[#cell + 1] = i
	end
end

local function num3(s, i)
	local a, b, c = byte(s, i, i + 2)
	return SYM[a] * 4096 + SYM[b] * 64 + SYM[c]
end

local function find(s, tid)
	local lo, hi = 1, #s / 6
	while lo <= hi do
		local mid = floor((lo + hi) / 2)
		local t = num3(s, mid * 6 - 5)
		if t == tid then return num3(s, mid * 6 - 2) elseif t < tid then lo = mid + 1 else hi = mid - 1 end
	end
end
-- yards from place ia to place ib as baked (the reverse pair when only that one is), nil when not baked
local function baked(ia, ib)
	if ia == ib then return 0 end
	local s = walkCost[ia]
	local y = s and find(s, ib)
	if y then return y end
	s = walkCost[ib]
	return s and find(s, ia)
end

-- the place a point is (exact) or snaps to, and the straight yards to it
local function resolve(p)
	local k = key(p)
	local id = walkId[k]
	if id then return id, 0 end
	local hit = snapCache[k]
	if hit then return hit[1], hit[2] end
	local c, gx, gy = p[1], floor(p[2] / SNAP), floor(p[3] / SNAP)
	local best, bd = nil, SNAP * SNAP
	for i = -1, 1 do
		for j = -1, 1 do
			for _, q in ipairs(walkGrid[c .. ":" .. (gx + i) .. ":" .. (gy + j)] or {}) do
				local dx, dy = walkPts[3 * q - 1] - p[2], walkPts[3 * q] - p[3]
				local d = dx * dx + dy * dy
				if d < bd then best, bd = q, d end
			end
		end
	end
	local d = best and sqrt(bd) or 0
	if snapCount > 5000 then snapCache, snapCount = {}, 0 end
	snapCache[k] = { best, d }; snapCount = snapCount + 1
	return best, d
end

-- ia to ib through their nearest hubs / fast-travel points: walk to one, its baked yards to one near ib, walk on
-- (a place's anchors with its yards to them, and anchor-to-anchor yards, are decoded once: few places, reused a lot)
local anchOf, anchPair, anchPairCount = {}, {}, 0
local function anchorsOf(i)
	local l = anchOf[i]
	if l then return l end
	l = {}
	local A = walkAnch[i]
	for j = 1, A and #A or 0, 3 do
		local a = num3(A, j)
		local y = baked(i, a)
		if y then l[#l + 1] = a; l[#l + 1] = y end
	end
	anchOf[i] = l
	return l
end
local NOPAIR = -1
local function anchorYards(a, b)
	local k = a * 65536 + b
	local y = anchPair[k]
	if not y then
		y = baked(a, b) or NOPAIR
		if anchPairCount > 100000 then anchPair, anchPairCount = {}, 0 end
		anchPair[k] = y; anchPairCount = anchPairCount + 1
	end
	return y
end
local function viaAnchors(ia, ib)
	local A, B = anchorsOf(ia), anchorsOf(ib)   -- {anchor, yards between it and the place, ...}
	local best
	for i = 1, #A, 2 do
		local a, y1 = A[i], A[i + 1]
		for j = 1, #B, 2 do
			local y2 = anchorYards(a, B[j])
			if y2 >= 0 then
				local y = y1 + y2 + B[j + 1]
				if not best or y < best then best = y end
			end
		end
	end
	return best
end

-- walking yards from a to b on one continent: baked where it can be, else straight line x PATH.
-- direct = true: only a pair baked directly (no stepping stones), for the network's many point-to-node walks.
-- Second result `weak`: two known places with no baked way between them (far apart, or no walk at all, such as an
-- island): the straight-line yards would flatter them, so T.Seconds asks the flight / boat network first.
local function walkYards(a, b, direct)
	if walkId == nil then initWalks() end
	local straight = dist(a[2], a[3], b[2], b[3])
	if straight < 1 then return 0, false end
	local k = (direct and "d" or "") .. key(a) .. ">" .. key(b)
	local c = ydCache[k]
	if c then return abs(c), c < 0 end   -- weak ones are kept negative
	local y, how
	local ia, da = resolve(a)
	local ib, db = resolve(b)
	local known = ia and ib and (da + db == 0 or straight > SNAP)   -- two points close together: a snap is no help
	if known then
		local yb = baked(ia, ib)
		if not yb and not direct then
			yb = viaAnchors(ia, ib)
			if yb then how = "anchors" end
		end
		if yb then
			y = yb + (da + db) * PATH
			how = (da + db > 0) and "snapped" or how or "exact"
		end
	end
	local weak = false
	if not y then
		y, how = straight * PATH, "formula"
		weak = known and not direct and straight > SNAP
		if weak then how = "network" end
	end
	if not direct then T.stats[how] = T.stats[how] + 1 end
	if ydCount > 60000 then ydCache, ydCount = {}, 0 end
	ydCache[k] = weak and -y or y; ydCount = ydCount + 1
	return y, weak
end
T.WalkYards = walkYards

-- walking seconds at speed spd (mounted: plus the time to mount), and walkYards' weak flag
local function walkSeconds(a, b, spd, direct)
	local y, weak = walkYards(a, b, direct)
	return y / spd + ((spd > RUN and y > 30) and T.MOUNT_UP or 0), weak
end

local generation = 0   -- bumped by T.Dirty: a model build that yielded meanwhile starts over
function T.Dirty() nodesDirty = true; models = {}; generation = generation + 1 end

-- let a planning coroutine yield here if its frame slice is used up (NQ.Router.MaybeYield; nothing outside one)
local function maybeYield() local y = NQ.Router and NQ.Router.MaybeYield; if y then y() end end

function T.SetLevel(level)
	speed = level >= T.MOUNT_LEVEL and MOUNT40 or RUN
end

-- the speed for a projected level: plans played forward switch to the mount from level 40 on
function T.SpeedAt(level) return (level and level >= T.MOUNT_LEVEL) and MOUNT40 or speed end

local legs
local function buildNodes()
	local W, fac = NQ.W, NQ.faction
	nodes, taxiIndex = {}, {}
	for _, n in ipairs(W.nodes) do -- {id, continent, x, y, name, faction}
		if n[6] == fac or n[6] == "Neutral" then
			nodes[#nodes + 1] = { n[2], n[3], n[4], "taxi", n[1], n[5] }
			taxiIndex[n[1]] = #nodes
		end
	end
	local docks = {}
	local function dock(c, x, y, site)
		local key = c .. ":" .. floor(x) .. ":" .. floor(y)
		if not docks[key] then
			nodes[#nodes + 1] = { c, x, y, "dock", key, site }
			docks[key] = #nodes
		end
		return docks[key]
	end
	legs = {}
	for _, l in ipairs(W.legs) do -- {kind, faction, c1, x1, y1, c2, x2, y2, seconds, site}
		if l[2] == fac or l[2] == "Neutral" then
			legs[#legs + 1] = { dock(l[3], l[4], l[5], l[10]), dock(l[6], l[7], l[8], l[10]), l[9] }
		end
	end
	nodesDirty = false
end

-- the network model at speed spd: all-pairs seconds between nodes. Yields between rows when planning (the biggest
-- single piece of work in a plan); if the network changed meanwhile (T.Dirty), it starts over.
local function buildOnce(spd)
	if nodesDirty or not nodes then buildNodes() end
	local gen = generation
	local W = NQ.W
	local n = #nodes
	local D = {}
	for i = 1, n do
		local row, a = {}, nodes[i]
		for j = 1, n do
			local b = nodes[j]
			if i == j then row[j] = 0
			elseif a[1] == b[1] then row[j] = walkSeconds(a, b, spd, true)
			else row[j] = huge end
		end
		D[i] = row
		maybeYield()
		if gen ~= generation then return nil end
	end
	local known = NQ.char and NQ.char.knownTaxi or {}
	for _, p in ipairs(W.paths) do -- {from, to, seconds}
		local i, j = taxiIndex[p[1]], taxiIndex[p[2]]
		if i and j and known[p[1]] and known[p[2]] then
			local s = p[3] + 15
			if s < D[i][j] then D[i][j] = s end
		end
	end
	for _, l in ipairs(legs) do
		if l[3] < D[l[1]][l[2]] then D[l[1]][l[2]] = l[3] end
	end
	for k = 1, n do
		local Dk = D[k]
		for i = 1, n do
			local Di = D[i]
			local dik = Di[k]
			if dik < huge then
				for j = 1, n do
					local v = dik + Dk[j]
					if v < Di[j] then Di[j] = v end
				end
			end
		end
		maybeYield()
		if gen ~= generation then return nil end
	end
	local m = { D = D, speed = spd, vec = {}, vecCount = 0, pair = {}, pairCount = 0,
		idPair = setmetatable({}, WEAK), idCount = 0 }
	models[spd] = m
	return m
end
local function build(spd)
	while true do
		local m = buildOnce(spd)
		if m then return m end
	end
end

local function model(spd) return models[spd] or build(spd) end
local secondsKeyed   -- defined below T.Seconds (its slow path)

-- best time from point p to every node via the network, and walk time from every node to p (pairs baked directly,
-- else straight line: these are many walks, and a node far from p is rarely the one that wins)
local function vec(m, p)
	local k = key(p)
	local v = m.vec[k]
	if v then return v end
	local n = #nodes
	local walkTo, walkFrom, via = {}, {}, {}
	for i = 1, n do
		local nd = nodes[i]
		if nd[1] == p[1] then
			walkTo[i] = walkSeconds(nd, p, m.speed, true)
			walkFrom[i] = walkSeconds(p, nd, m.speed, true)
		else
			walkTo[i], walkFrom[i] = huge, huge
		end
	end
	for j = 1, n do
		local best = huge
		for i = 1, n do
			local w = walkFrom[i]
			if w < best then
				local t = w + m.D[i][j]
				if t < best then best = t end
			end
		end
		via[j] = best
	end
	v = { walkTo, via }
	if m.vecCount > 3000 then m.vec, m.vecCount = {}, 0 end
	m.vec[k] = v; m.vecCount = m.vecCount + 1
	return v
end

-- seconds from point a to point b; points are {continent, worldX, worldY, ...}. spd: a model's speed (T.SpeedAt), else
-- the player's speed now
function T.Seconds(a, b, spd)
	if not a or not b then return 600 end
	local m = model(spd or speed)
	-- fast path: the same two point tables asked again (the planner reuses its point tables: no key strings to build).
	-- A miss falls through to the position-keyed cache, so the answer is the same either way.
	local row = m.idPair[a]
	local c = row and row[b]
	if c then return c end
	c = secondsKeyed(m, a, b)
	if m.idCount > 60000 then m.idPair, m.idCount = setmetatable({}, WEAK), 0; row = nil end
	if not row then row = setmetatable({}, WEAK); m.idPair[a] = row end
	row[b] = c; m.idCount = m.idCount + 1
	return c
end

-- the position-keyed cache and the computation behind T.Seconds
function secondsKeyed(m, a, b)
	local k = key(a) .. ">" .. key(b)
	local c = m.pair[k]
	if c then return c end
	local walk, weak = huge, false
	if a[1] == b[1] then walk, weak = walkSeconds(a, b, m.speed) end
	local best = weak and huge or walk   -- no baked way: the network's walks (baked to its nodes) decide first
	if best > 90 then
		local va, vb = vec(m, a)[2], vec(m, b)[1]
		for j = 1, #nodes do
			local t = va[j] + vb[j]
			if t < best then best = t end
		end
	end
	if best == huge then best = walk end   -- nothing reaches it: the straight-line estimate after all
	if m.pairCount > 60000 then m.pair, m.pairCount = {}, 0 end
	m.pair[k] = best; m.pairCount = m.pairCount + 1
	return best
end

-- the same at a projected level (mounted from level 40 on)
function T.SecondsAt(a, b, level) return T.Seconds(a, b, T.SpeedAt(level)) end

-- travel option including the hearthstone (if ready at time `at`, seconds from now)
function T.Best(a, b, hsReadyIn, bind)
	local s = T.Seconds(a, b)
	if bind and (hsReadyIn or huge) <= 0 then
		local h = T.HS_CAST + T.Seconds(bind, b)
		if h + 60 < s then return h, "hearth" end
	end
	return s, "travel"
end

function T.NearestInn(p, radius)
	local best, bd = nil, radius or 450
	for _, inn in ipairs(NQ.W.inns or {}) do -- {npc, name, town, faction, uiMap, x, y, continent, wx, wy}
		if inn[8] == p[1] and inn[4]:find(NQ.faction == "Horde" and "H" or "A", 1, true) then   -- own-faction or shared inns only
			local d = dist(inn[9], inn[10], p[2], p[3])
			if d < bd then best, bd = inn, d end
		end
	end
	return best, bd
end
