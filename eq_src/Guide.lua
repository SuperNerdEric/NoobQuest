-- NoobQuest guide engine: decides the current step list.
--  * Cached mode: follow the precomputed route (Data/Route_<faction>_<race>.lua) while it fits the character.
--  * Live mode: the router plans from the current state (skips, quests done out of order, level off the route).
-- Step rows: {type, id, uiMap, x, y, level, continent, worldX, worldY, label, minutes [, itemID, count, itemName (buy)]}
local EQ = NoobQuest
local G = {}
EQ.Guide = G

local F, STEP = EQ.F, EQ.STEP
local floor, abs = math.floor, math.abs

G.mode = "cached"     -- or "live"
G.steps = {}          -- upcoming steps (index 1 = current)
local lastNav

local function questName(id)
	local q = EQ.Q[id]
	return q and q[F.NAME] or ("quest " .. tostring(id))
end

-- text for a step
-- the step's verb ("Accept", "Turn in", "Kill", ...) and the rest of its text, for the clickable verb
function G.Parts(s)
	local d = G.Describe(s)
	if d:sub(1, 8) == "Turn in " then return "Turn in", d:sub(9) end
	local verb, rest = d:match("^([%a']+)%s+(.*)$")
	if not verb then return nil, d end
	return verb, rest
end

-- object spawns of an objective step (clusters {uiMap, x, y, cont, wx, wy}), for "arrow to the nearest"
function G.ObjectSpots(s)
	local q = s[1] == STEP.OBJ and EQ.Q[s[2]]
	if not q then return nil end
	for _, p in ipairs(q[F.OBJ] or {}) do
		if p[12] == s[15] and type(p[15]) == "table" and #p[15] > 0 then return p[15], p[12] end
	end
end

-- point the arrow at the nearest spawn of the step's object
function G.NavigateNearest(s)
	local spots, name = G.ObjectSpots(s)
	local pos = EQ.state.pos
	if not spots or not pos then return end
	local best, bd
	for _, c in ipairs(spots) do
		if c[4] == pos[1] then
			local dx, dy = c[5] - pos[2], c[6] - pos[3]
			local d = dx * dx + dy * dy
			if not bd or d < bd then best, bd = c, d end
		end
	end
	best = best or spots[1]
	local api = ShortestPathForever and ShortestPathForever.API
	if api and api.Navigate and not InCombatLockdown() then
		pcall(api.Navigate, "NoobQuest", best[1], best[2] / 100, best[3] / 100, tostring(name))
		EQ.Print("arrow: nearest " .. tostring(name) .. string.format(" (%.0f yd)", math.sqrt(bd or 0)))
	end
end

-- the NPC(s) a step is about ("A;B") and whether they are hostile; nil when there is nobody to target
function G.Target(s)
	local t = s[1]
	if t == STEP.SETHEARTH then
		for _, inn in ipairs(EQ.W.inns or {}) do if inn[1] == s[2] then return inn[2], false end end
		return nil
	end
	local name = s[20]
	if (not name or name == "" or name == 0) and EQ.Q[s[2]] then   -- older precomputed rows: derive it
		local q = EQ.Q[s[2]]
		if t == STEP.ACCEPT then name = q[EQ.F.SNAME] elseif t == STEP.TURNIN then name = q[EQ.F.ENAME] end
		return (name and name ~= "") and name or nil, false
	end
	if not name or name == "" or name == 0 then return nil end
	return name, s[21] == 1
end

function G.Describe(s)
	local t, id = s[1], s[2]
	if t == STEP.ACCEPT then
		local q = EQ.Q[id]
		local extra = ""
		if s[22] and s[22] ~= 0 and q then extra = " - use |cffffff00" .. (q[F.SITEMNAME] or "the item") .. "|r from your bags"
		elseif q and EQ.HasBit(q[F.FLAGS], EQ.FLAG.escort) and not EQ.db.autoEscort then
			extra = " |cffff8800- accept it yourself when your party is ready|r"   -- escorts start at once
		end
		return "Accept |cffffff00" .. questName(id) .. "|r" .. extra
	elseif t == STEP.OBJ then
		local note = s[16] and EQ.Notes[id] and EQ.Notes[id].steps[s[16]]
		if note then return note[1] .. " |cff999999(" .. questName(id) .. ")|r" end
		local rep = s[17]
		if type(rep) == "table" then   -- reputation farm: {faction, target, mob, kills}
			local left = math.max(0, rep[2] - EQ.Rep(rep[1]))
			local kills = rep[5] and rep[5] > 0 and math.ceil(left / rep[5]) or rep[4]
			return "|cffffff00" .. questName(id) .. "|r: kill " .. tostring(rep[3]) .. " for reputation - "
				.. left .. " to go (~" .. kills .. " kills)"
		end
		local q = EQ.Q[id]
		local text = q and q[F.TEXT] or ""
		local _, _, o = EQ.ObjProgress(id, s[15])
		if o then text = o.text end   -- the client's own line, e.g. "Mottled Boar slain: 3/10"
		return "Do |cffffff00" .. questName(id) .. "|r" .. (text ~= "" and (": " .. text) or "")
	elseif t == STEP.TURNIN then
		local note = EQ.Notes[id]
		return "Turn in |cffffff00" .. questName(id) .. "|r" .. ((note and note.turnin ~= "") and (" - " .. note.turnin) or "")
	elseif t == STEP.FP then return "Get the flight path: " .. tostring(s[10])
	elseif t == STEP.SETHEARTH then return "Set your Hearthstone at |cff00ff00" .. tostring(s[10]) .. "|r (talk to the innkeeper)"
	elseif t == STEP.HEARTH then return "Use your Hearthstone to |cff00ff00" .. tostring(s[10] ~= "" and s[10] or "your bind point") .. "|r"
	elseif t == STEP.BUY then
		local n, item = s[13] or 1, (s[14] and s[14] ~= "") and s[14] or "the quest item"
		return "Buy " .. (n > 1 and (n .. " x ") or "") .. "|cffffff00" .. item .. "|r" .. ((s[10] and s[10] ~= "") and (" " .. s[10]) or "")
			.. " (for " .. questName(id) .. ")"
	elseif t == STEP.DUNGEON then
		local names = {}
		for _, qid in ipairs(type(s[12]) == "table" and s[12] or {}) do names[#names + 1] = questName(qid) end
		return "Run |cffff8040" .. tostring(s[10]) .. "|r (about " .. tostring(s[11]) .. " min with a group)"
			.. (#names > 0 and (" for: " .. table.concat(names, ", ")) or "")
	elseif t == STEP.ABANDON then
		return "Abandon |cffff8040" .. questName(id) .. "|r - quest log full, not worth doing now"
			.. (s[10] == "dungeon" and " (leads to a dungeon quest)" or "") .. " - Skip to keep it"
	elseif t == STEP.GRIND then return tostring(s[10] ~= "" and s[10] or "Grind nearby monsters") .. " until the next quest opens up"
	end
	return "?"
end

-- is a step already satisfied (or no longer possible)?
local function satisfied(s)
	local st, t, id = EQ.state, s[1], s[2]
	if t == STEP.ACCEPT then return st.completed[id] or st.log[id] or EQ.char.skipped[id] end
	if t == STEP.OBJ then
		if st.completed[id] or st.logDone[id] or EQ.char.skipped[id] or not st.log[id] then return true end
		if type(s[17]) == "table" then return EQ.Rep(s[17][1]) >= s[17][2] end   -- reputation reached
		local note = s[16] and EQ.Notes[id] and EQ.Notes[id].steps[s[16]]
		if note then
			-- a sub-step: done when its item/objective says so; a later sub-step done implies this one
			for k = s[16], #EQ.Notes[id].steps do
				if EQ.Router.NoteStepDone(id, k, EQ.Notes[id].steps[k]) then return true end
			end
			return false
		end
		return (EQ.ObjProgress(id, s[15])) and true or false   -- this objective done, others may remain
	end
	if t == STEP.TURNIN then return st.completed[id] or EQ.char.skipped[id] end
	if t == STEP.ABANDON then return not st.log[id] or EQ.char.keepInLog[id] end
	if t == STEP.DUNGEON then
		-- done when every quest the run serves is finished (objectives complete, or turned in inside), or skipped
		local qs = type(s[12]) == "table" and s[12] or {}
		if #qs == 0 then return false end
		for _, qid in ipairs(qs) do
			if not (st.completed[qid] or st.logDone[qid] or EQ.char.skipped[qid]) then return false end
		end
		return true
	end
	if t == STEP.BUY then
		return st.completed[id] or st.logDone[id] or EQ.char.skipped[id] or not st.log[id] or EQ.HaveItem(s[12], s[13] or 1)
	end
	if t == STEP.FP then return EQ.char.knownTaxi[id] end
	if t == STEP.SETHEARTH then return (id and id > 0 and EQ.char.bindInn == id) or st.bindName == s[10] end
	if t == STEP.HEARTH then
		local p = st.pos
		if not p or p[1] ~= s[7] then return false end
		local dx, dy = p[2] - s[8], p[3] - s[9]
		return dx * dx + dy * dy < 120 * 120
	end
	if t == STEP.GRIND then return st.level >= (s[6] or 0) + (s[11] or 10) / 60 or G.mode == "live" and false end
	return false
end

-- does a cached quest step still fit this character (rules, level)?
local function fits(s)
	local t, id = s[1], s[2]
	if t ~= STEP.ACCEPT then return true end
	local q = EQ.Q[id]
	if not q or not EQ.Router.Usable(q) then return false end
	if not EQ.Router.PrereqsMet(q, EQ.state.completed) then return false end
	local L = EQ.state.level
	for _, rules in ipairs(EQ.Router.Ladder()) do   -- same ladder the planner (and the offline router) uses
		local lo, hi = EQ.Router.Window(q, rules)
		if lo and L >= lo - 0.25 and L <= hi then return true end
	end
	return false
end

local function cachedSteps()
	local R, out = EQ.Route, {}
	local i = EQ.char.routeIndex or 1
	-- move the pointer past satisfied steps
	while R[i] and satisfied(R[i]) do i = i + 1 end
	EQ.char.routeIndex = i
	local j = i
	while R[j] and #out < (EQ.db.maxSteps + 4) do
		local s = R[j]
		if not satisfied(s) then
			if not fits(s) then return out, false, s end
			out[#out + 1] = s
		end
		j = j + 1
	end
	return out, true
end

local function plain(text)
	text = text:gsub("|c%x%x%x%x%x%x%x%x", "")
	text = text:gsub("|r", "")
	return text
end
G.Plain = plain

local function navigate()
	local s = G.steps[1]
	if not s or not EQ.db.autoNav or s[3] == 0 then return end
	local key = s[1] .. ":" .. s[2] .. ":" .. s[3]
	if key == lastNav then return end
	lastNav = key
	local api = ShortestPathForever and ShortestPathForever.API
	if api and api.Navigate and not InCombatLockdown() then
		pcall(api.Navigate, "NoobQuest", s[3], s[4] / 100, s[5] / 100, plain(G.Describe(s)))
	end
end

-- accept steps for quests closed for good (a quest done off the plan closed it, e.g. They Call Him Smiling Jim once
-- James Hyal is completed): leave them out and say why, once. Ordering within the plan is the planner's job.
local function dropUnoffered(steps)
	local st, any = EQ.state, false
	for _, s in ipairs(steps or {}) do
		local id = s[2]
		if s[1] == STEP.ACCEPT and not st.log[id] and not st.completed[id] and not EQ.char.skipped[id]
			and EQ.Router.ClosedForGood(id) then
			EQ.char.skipped[id] = true; any = true
			EQ.Print(questName(id) .. " is no longer offered (a quest you completed closed it) - left out")
		end
	end
	return any
end

function G.Refresh()
	if dropUnoffered(G.steps) and G.mode == "live" then G.steps = {} end
	if G.mode == "cached" and (not EQ.db.useCached or #EQ.Route == 0) then
		G.mode = "live"   -- nothing to follow (no guide route for this character yet): plan from where you are
	end
	if G.mode == "cached" and EQ.db.useCached and #EQ.Route > 0 then
		local steps, ok, bad = cachedSteps()
		-- off track: level far from the route's expectation, or a step that no longer fits -> live routing
		local cur = steps[1]
		local farLevel = cur and abs((cur[6] or EQ.state.level) - EQ.state.level) > 1.5
		local off = (not ok and #steps == 0) or farLevel
		if off then
			G.mode = "live"
			if farLevel then
				EQ.Print(string.format("you are level %.1f, the guide route expects %.1f here - planning from where you are", EQ.state.level, cur[6]))
			elseif bad then EQ.Print("route step no longer fits (" .. plain(G.Describe(bad)) .. ") - re-routing") end
		elseif #steps == 0 then
			G.mode = "live"   -- the guide route is used up
		else
			G.steps = steps
		end
	end
	if G.mode == "live" then
		-- drop satisfied steps; re-plan when the list runs out
		local keep = {}
		for _, s in ipairs(G.steps) do if not satisfied(s) then keep[#keep + 1] = s end end
		G.steps = keep
		if #keep == 0 and not EQ.Router.Busy() then G.Replan() end
	end
	navigate()
	if EQ.UI then EQ.UI.Update() end
end

function G.Replan()
	if not EQ.state.pos then EQ.RefreshPosition() end
	if not EQ.state.pos then return end
	EQ.Router.Run({ pos = EQ.state.pos, level = EQ.state.level, completed = EQ.state.completed,
		log = EQ.state.log, logDone = EQ.state.logDone, logCount = EQ.state.logCount }, function(steps, rung)
		G.steps = steps or {}
		G.rung = rung
		G.turnins = 0
		pcall(EQ.Dump, "plan")   -- snapshot for debugging (NoobQuestCharDB.dump, saved on /reload or logout)
		if rung and rung > 1 then EQ.Print("rules loosened (step " .. rung .. " of the ladder) to find quests") end
		-- quests in the log that are not worth their time now (e.g. all-grey monsters): say so once per quest
		G.toldDropped = G.toldDropped or {}
		-- one summary line per kind, each quest mentioned once; abandon steps already speak for themselves
		local abandoning = {}
		for _, st in ipairs(G.steps) do if st[1] == STEP.ABANDON then abandoning[st[2]] = true end end
		local low, dungeon, noplace, unsafe, hardcore, rep = {}, {}, {}, {}, {}, {}
		for _, d in ipairs(EQ.Router.dropped or {}) do
			local id, why = d[1], d[2]
			if not G.toldDropped[id] and not abandoning[id] then
				G.toldDropped[id] = true
				if why == "place" then noplace[#noplace + 1] = questName(id)
				elseif why == "unsafe" then unsafe[#unsafe + 1] = questName(id)
				elseif why == "hardcore" then hardcore[#hardcore + 1] = questName(id)
				elseif why == "rep" or why == "repconflict" or why == "repneed" then
					rep[#rep + 1] = questName(id) .. (why == "repconflict" and " (would cost reputation a quest in your log needs)"
						or why == "repneed" and " (reputation too low to continue)" or " (reputation out of reach safely)")
				elseif EQ.DungeonChain[id] then dungeon[#dungeon + 1] = questName(id)
				else low[#low + 1] = questName(id) end
			end
		end
		if #low > 0 then EQ.Print("not planned (not worth the time at your level now): " .. table.concat(low, ", ")) end
		if #dungeon > 0 then EQ.Print("not planned, kept for dungeon runs: " .. table.concat(dungeon, ", ")) end
		if #rep > 0 then EQ.Print("not planned: " .. table.concat(rep, ", ")) end
		if #hardcore > 0 then EQ.Print("not planned (completing it means dying - not on a Hardcore realm): " .. table.concat(hardcore, ", ")) end
		if #noplace > 0 then EQ.Print("not planned (no map position, do by hand): " .. table.concat(noplace, ", ")) end
		if #unsafe > 0 then EQ.Print("not planned (elite/group quest or monsters above your level - kept for a group; Settings: 'Include elite/group quests' routes them): " .. table.concat(unsafe, ", ")) end
		navigate()
		if EQ.UI then EQ.UI.Update() end
	end)
end

-- the player skips the current step: quests are excluded from planning from now on
function G.Skip()
	local s = G.steps[1]
	if not s then return end
	if s[1] == STEP.DUNGEON then   -- not running it: its quests are left out from now on
		for _, qid in ipairs(type(s[12]) == "table" and s[12] or {}) do EQ.char.skipped[qid] = true end
		EQ.Print("skipped the " .. tostring(s[10]) .. " run and its quests")
	elseif s[1] == STEP.ABANDON then
		EQ.char.keepInLog[s[2]] = true   -- the player keeps it: never suggest abandoning it again
		EQ.Print("keeping " .. questName(s[2]) .. " - it will not be suggested for abandoning again")
	elseif s[1] == STEP.ACCEPT or s[1] == STEP.OBJ or s[1] == STEP.TURNIN then
		EQ.char.skipped[s[2]] = true
		EQ.Print("skipped " .. questName(s[2]))
	end
	table.remove(G.steps, 1)
	if G.mode == "cached" then EQ.char.routeIndex = (EQ.char.routeIndex or 1) + 1 end
	G.Refresh()
end

-- a looted item that starts a quest we could route: plan again so it slots in where it is best (its pickup is free)
local startItems, seenStart
function G.CheckStartItems()
	if not startItems then
		startItems, seenStart = {}, {}
		for id, q in pairs(EQ.Q) do if (q[F.SITEM] or 0) > 0 then startItems[id] = q[F.SITEM] end end
	end
	local st = EQ.state
	for id, item in pairs(startItems) do
		if not seenStart[id] and not st.completed[id] and not st.log[id] and EQ.HaveItem(item, 1) then
			seenStart[id] = true
			if EQ.Router.Usable(EQ.Q[id]) then
				EQ.Print("looted " .. (EQ.Q[id][F.SITEMNAME] or "an item") .. " - it starts " .. questName(id) .. "; re-planning")
				if G.mode == "cached" then G.mode = "live"; G.steps = {} end
				if not EQ.Router.Busy() then G.Replan() end
				return
			end
		end
	end
end

function G.ForceReroute()
	G.mode = "live"; G.steps = {}; lastNav = nil
	G.Replan()
end

function G.UseCached()
	if #EQ.Route == 0 then EQ.Print("there is no guide route for this character yet - using the live route"); return end
	G.mode = "cached"; lastNav = nil; G.Refresh()
end

function G.Start() G.Refresh() end
function G.OnQuest(kind)
	G.Refresh()
	-- a long plan drifts as you level: re-plan in the background every few turn-ins (current steps stay until ready)
	if kind == "turnin" and G.mode == "live" then
		G.turnins = (G.turnins or 0) + 1
		if G.turnins >= (EQ.db.replanEvery or 5) and not EQ.Router.Busy() then G.turnins = 0; G.Replan() end
	end
end
function G.OnLevel() G.Refresh() end
function G.OnMove() G.Refresh() end
