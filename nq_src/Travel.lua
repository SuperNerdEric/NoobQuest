-- NoobQuest travel model: walking (run speed x path factor), known flight paths, boats/zeppelins/lifts (average wait
-- + ride) and the hearthstone. The guide builder (Simulate.lua) uses this same model, so cached and live routes agree.
-- The node-to-node table is rebuilt (Floyd-Warshall, ~100 nodes) only when known flight paths change.
local NQ = NoobQuest
local T = {}
NQ.Travel = T

local sqrt, huge, floor = math.sqrt, math.huge, math.floor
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

function T.Dirty() nodesDirty = true; models = {} end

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

local function build(spd)
	if nodesDirty or not nodes then buildNodes() end
	local W = NQ.W
	local n = #nodes
	local D = {}
	for i = 1, n do
		local row, a = {}, nodes[i]
		for j = 1, n do
			local b = nodes[j]
			if i == j then row[j] = 0
			elseif a[1] == b[1] then row[j] = dist(a[2], a[3], b[2], b[3]) * PATH / spd
			else row[j] = huge end
		end
		D[i] = row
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
	end
	local m = { D = D, speed = spd, vec = {}, vecCount = 0, pair = {}, pairCount = 0 }
	models[spd] = m
	return m
end

local function model(spd) return models[spd] or build(spd) end

local function key(p) return p[1] .. ":" .. floor(p[2]) .. ":" .. floor(p[3]) end

-- best time from point p to every node via the network, and walk time from every node to p
local function vec(m, p)
	local k = key(p)
	local v = m.vec[k]
	if v then return v end
	local n = #nodes
	local walk, via = {}, {}
	for i = 1, n do
		local nd = nodes[i]
		walk[i] = nd[1] == p[1] and dist(nd[2], nd[3], p[2], p[3]) * PATH / m.speed or huge
	end
	for j = 1, n do
		local best = huge
		for i = 1, n do
			local w = walk[i]
			if w < best then
				local t = w + m.D[i][j]
				if t < best then best = t end
			end
		end
		via[j] = best
	end
	v = { walk, via }
	if m.vecCount > 3000 then m.vec, m.vecCount = {}, 0 end
	m.vec[k] = v; m.vecCount = m.vecCount + 1
	return v
end

-- seconds from point a to point b; points are {continent, worldX, worldY, ...}. spd: a model's speed (T.SpeedAt), else
-- the player's speed now
function T.Seconds(a, b, spd)
	if not a or not b then return 600 end
	local m = model(spd or speed)
	local k = key(a) .. ">" .. key(b)
	local c = m.pair[k]
	if c then return c end
	local best = a[1] == b[1] and dist(a[2], a[3], b[2], b[3]) * PATH / m.speed or huge
	if best > 90 then
		local va, vb = vec(m, a)[2], vec(m, b)[1]
		for j = 1, #nodes do
			local t = va[j] + vb[j]
			if t < best then best = t end
		end
	end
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
