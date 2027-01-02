-- NoobQuest guide engine: decides the current step list.
--  * Cached mode: follow the precomputed route (Data/Route_<faction>_<race>.lua) while it fits the character.
--  * Live mode: the router plans from the current state (skips, quests done out of order, level off the route).
-- Step rows: {type, id, uiMap, x, y, level, continent, worldX, worldY, label, minutes [, itemID, count, itemName (buy)]}
local NQ = NoobQuest
local G = {}
NQ.Guide = G

local F, STEP = NQ.F, NQ.STEP
local floor, abs = math.floor, math.abs

-- The navigation that draws the arrow, route lines and map/minimap pins: always our embedded copy (NoobQuestNav).
-- The standalone ShortestPathForever, when installed, runs beside it with journeys of its own (shift-click, map pins,
-- its quest tracker section): our copy never touches the game's map waypoint, so neither one stops the other.
function NQ.NavAPI()
	local nav = rawget(_G, "NoobQuestNav")
	return type(nav) == "table" and nav.API or nil
end

G.mode = "cached"     -- or "live"
G.steps = {}          -- upcoming steps (index 1 = current)
G.planLevel = nil     -- live plan: projected level at the start of the current step (drift check)
G.replanWhy = nil     -- why a background re-plan runs while the current steps stay shown (the window's top line)
G.skipAbandon = {}    -- quests skipped while in the log whose slot the route needs: shown as an Abandon step first
local checkDrift, restoreLive
local lastNav

local function questName(id)
	local q = NQ.Q[id]
	return q and q[F.NAME] or ("quest " .. tostring(id))
end

-- the game's own quest link: hover shows the quest tooltip, shift-click puts it in chat. The client's GetQuestLink
-- (localized name, difficulty colour) when it gives one, else built from our data like RXPGuides does.
local function questLink(id)
	if GetQuestLink then
		local ok, link = pcall(GetQuestLink, id)
		if ok and canaccessvalue and not canaccessvalue(link) then ok = false end   -- secret value
		if ok and type(link) == "string" and link:find("|Hquest:", 1, true) then return link end
	end
	local q = NQ.Q[id]
	local name = q and q[F.NAME] or (C_QuestLog and C_QuestLog.GetTitleForQuestID and C_QuestLog.GetTitleForQuestID(id))
	if type(name) ~= "string" or name == "" then return questName(id) end
	return string.format("|cffffff00|Hquest:%d:%d|h[%s]|h|r", id, q and q[F.QL] or -1, name)
end
G.QuestLink = questLink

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
	local q = s[1] == STEP.OBJ and NQ.Q[s[2]]
	if not q then return nil end
	for _, p in ipairs(q[F.OBJ] or {}) do
		if p[12] == s[15] and type(p[15]) == "table" and #p[15] > 0 then return p[15], p[12] end
	end
end

-- item an objective step is done with (a hand-written note step's useItem, or the objective's: tools/build_nq.py
-- use_item): itemID, itemName - clicking the step's verb uses it
function G.UseItem(s)
	if not s or s[1] ~= STEP.OBJ then return nil end
	local note = s[16] and NQ.Notes[s[2]] and NQ.Notes[s[2]].steps[s[16]]
	if note then
		if (note[13] or 0) ~= 0 then return note[13], note[14] end
		return nil
	end
	local q = NQ.Q[s[2]]
	for _, p in ipairs(q and q[F.OBJ] or {}) do
		if p[12] == s[15] and (p[16] or 0) ~= 0 then return p[16], p[17] end
	end
end

-- pinned lines (Data/Notes.lua step[16]): a note step shown on top of the window while its quest is in the log and
-- the step is not done - things to do on the side while the route goes on (crates to drop out of town, an NPC to
-- watch for). The steps below and the arrow keep to the route. pin = {zone (0 = anywhere), awayContinent, awayX,
-- awayY, awayYards, nearContinent, nearX, nearY, nearYards, text, place}: shown only in that zone and within
-- nearYards of the near point (when set); greyed "leave town first" within awayYards of the away point and "ready in
-- N s" while the step's item is on cooldown. Its click: use the step's item and / or target its NPC(s).
-- 'along' steps (step[15], done along the way: Router stop.alongAt) pin by default. Each entry:
-- {step = a pseudo step for the window (UseItem finds the item), text, verb, who, hostile, ready, why}
-- zone reminders: a text-only pinned line on top while the player is in `zone`, the quest is not turned in and the
-- bags hold fewer than `need` of any of `items` (things to pick up along the way, accepted or not)
G.ZONE_PINS = {
	{ zone = 1449, quest = 4284, items = { 11184, 11185, 11186, 11188 }, need = 7,   -- Un'Goro: Crystals of Power
	  text = "While in the zone look out for Power Crystals for another quest, you need 7 of each" },
}
local function dist(pos, c, x, y) return pos[1] == c and math.sqrt((pos[2] - x) ^ 2 + (pos[3] - y) ^ 2) or math.huge end
-- a zone's name (uiMap), or nil
function G.ZoneName(z)
	local w = z and NQ.W.zones and NQ.W.zones[z]
	return w and w[6] or nil
end
-- questing mode "Specific zone": a text-only pinned line on top while the route is past the zone's quests within the
-- player's settings (the current step is marked outside, [26]), or no zone is picked, or the picked zone is done.
-- "Zone by zone": the zone route's visit we are on, or why Best XP plans instead (no route for the race, all done)
function G.ZonePin()
	local R = NQ.Router
	if R.ZoneSeqOn and R.ZoneSeqOn() then
		local seq = NQ.ZoneRoute or {}
		if R.zoneState == "noseq" then return "|cffffd100Zone by zone: no zone route for your race yet - planning Best XP|r" end
		if R.zoneState == "seqdone" then return "|cffffd100Zone by zone: every zone of the route done - planning Best XP|r" end
		local i = R.zoneSeq
		local e = i and seq[i]
		if not e then return nil end
		local nxt = seq[i + 1] and G.ZoneName(seq[i + 1][1])
		return "|cffffd100Zone by zone: " .. (G.ZoneName(e[1]) or "?") .. " (zone " .. i .. " of " .. #seq .. ")"
			.. (nxt and ("|r  |cff8a8c90next: " .. nxt) or "") .. "|r"
	end
	if not (R.SpecificOn and R.SpecificOn()) then return nil end
	local name = G.ZoneName(R.ZonePick())
	if not name then return "|cffffd100Specific zone: choose a zone in Settings > Planning|r" end
	if R.zoneState == "done" then return "|cffffd100" .. name .. ": every quest done - choose another zone in Settings > Planning|r" end
	local s = G.steps and G.steps[1]
	if s and s[26] == 1 then
		return "|cffff9933" .. name .. ": no quests left within your settings - now doing quests outside them|r"
	end
	return nil
end
function G.PinnedLines()
	local out, st, pos = {}, NQ.state, NQ.state.pos
	for id in pairs(st.log or {}) do
		local note = NQ.Notes[id]
		if note and (not st.logDone[id] or NQ.Router.DoneOnAccept(id)) and not st.completed[id] then
			for k, ns in ipairs(note.steps) do
				local p = type(ns[16]) == "table" and ns[16]
				local shown = p and not NQ.Router.NoteStepDone(id, k, ns)
					and (p[1] == 0 or (pos and pos[4] == p[1]))
					and (p[9] == 0 or (pos and dist(pos, p[6], p[7], p[8]) <= p[9]))
				if shown then
					local item, who = ns[13] or 0, ns[11] ~= "" and ns[11] or nil
					-- progress: the client's objective count, else (an along step not started) 0 of its uses
					local _, _, o = NQ.ObjProgress(id, ns[10])
					local along = type(ns[15]) == "table" and ns[15]
					local need = (o and o.need and o.need > 0 and o.need) or (along and along[1]) or 0
					local prog = need > 0 and (" (" .. (o and o.have or 0) .. "/" .. need .. ")") or ""
					local text = p[10] ~= "" and p[10]
						or item ~= 0 and ("|cffffff00" .. (ns[14] ~= "" and ns[14] or "the quest item") .. "|r" .. (p[11] ~= "" and (" " .. p[11]) or ""))
						or ns[1]
					local why
					if p[5] > 0 and pos and dist(pos, p[2], p[3], p[4]) < p[5] then
						why = "leave town first"
					elseif item ~= 0 and C_Container and C_Container.GetItemCooldown then
						local start, dur = C_Container.GetItemCooldown(item)
						local left = (start or 0) > 0 and (dur or 0) > 0 and (start + dur - GetTime()) or 0
						if left > 0.5 then why = "ready in " .. math.ceil(left) .. " s" end
					end
					local s = { STEP.OBJ, id, ns[2], ns[3], ns[4], st.level, ns[5], ns[6], ns[7], "", 0, 0, 0, "", ns[10] }
					s[16] = k
					out[#out + 1] = { step = s, text = text .. prog, verb = item ~= 0 and "Use" or who and "Target" or nil,
						who = who, hostile = ns[12] == 1, ready = not why, why = why }
				end
			end
		end
	end
	table.sort(out, function(x, y) return x.step[2] < y.step[2] or (x.step[2] == y.step[2] and x.step[16] < y.step[16]) end)
	-- zone reminders go first: text only, no click
	for i = #G.ZONE_PINS, 1, -1 do
		local z = G.ZONE_PINS[i]
		if pos and pos[4] == z.zone and not st.completed[z.quest] then
			local short = false
			for _, item in ipairs(z.items) do if NQ.ItemCount(item) < z.need then short = true; break end end
			if short then table.insert(out, 1, { text = z.text, ready = true }) end
		end
	end
	local zp = G.ZonePin()
	if zp then table.insert(out, 1, { text = zp, ready = true }) end
	return out
end

-- point the arrow at the nearest spawn of the step's object
function G.NavigateNearest(s)
	local spots, name = G.ObjectSpots(s)
	local pos = NQ.state.pos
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
	local api = NQ.NavAPI()
	if api and api.Navigate and not InCombatLockdown() then
		pcall(api.Navigate, "NoobQuest", best[1], best[2] / 100, best[3] / 100, tostring(name))
		NQ.Print("arrow: nearest " .. tostring(name) .. string.format(" (%.0f yd)", math.sqrt(bd or 0)))
	end
end

-- the NPC(s) a step is about ("A;B") and whether they are hostile; nil when there is nobody to target
function G.Target(s)
	local t = s[1]
	if t == STEP.SETHEARTH then
		for _, inn in ipairs(NQ.W.inns or {}) do if inn[1] == s[2] then return inn[2], false end end
		return nil
	end
	local name = s[20]
	if (not name or name == "" or name == 0) and NQ.Q[s[2]] then   -- older precomputed rows: derive it
		local q = NQ.Q[s[2]]
		if t == STEP.ACCEPT then name = q[NQ.F.SNAME] elseif t == STEP.TURNIN then name = q[NQ.F.ENAME] end
		return (name and name ~= "") and name or nil, false
	end
	if not name or name == "" or name == 0 then return nil end
	return name, s[21] == 1
end

-- an objective step's item other quests in the log want too (NQ.Router.ItemNeed): the whole amount to collect, so
-- the first turn-in does not leave the others short. "Chunk of Boar Meat: 8/16 (8 also for Stocking Jetsteam)"
function G.SharedText(id, q, name)
	local item, n = NQ.Router.ObjItem(q, name)
	if not item then return nil end
	local _, list = NQ.Router.ItemNeed(id, item, n)
	if not list then return nil end
	local total, others = 0, {}
	for _, e in ipairs(list) do
		total = total + e[2]
		if e[1] ~= id then others[#others + 1] = e[2] .. " for " .. questLink(e[1]) end
	end
	return name .. ": " .. math.min(NQ.ItemCount(item), total) .. "/" .. total .. " (" .. table.concat(others, ", ") .. " too)"
end

-- a timed quest's accept / turn-in line: say the clock runs, so nothing is stopped for on the way
function G.TimerWarning(id)
	local lim = NQ.Router and NQ.Router.TimeLimit(id)
	if not lim then return "" end
	return " |cffff4444- " .. (lim > 0 and (math.floor(lim / 60) .. " min timer") or "timed") .. ", go straight there|r"
end

function G.Describe(s)
	local t, id = s[1], s[2]
	if t == STEP.ACCEPT then
		local q = NQ.Q[id]
		local extra = ""
		if s[22] and s[22] ~= 0 and q then extra = " - use |cffffff00" .. (q[F.SITEMNAME] or "the item") .. "|r from your bags"
		elseif s[27] and s[27] ~= 0 and q then   -- started by a drop: loot it here first (Router.lua questStops)
			local mob = (s[20] or ""):match("^[^;]+")
			extra = " - " .. (s[28] == 1 and "get" or "loot") .. " |cffffff00" .. (q[F.SITEMNAME] or "the item") .. "|r" .. (mob and (" from " .. mob) or "") .. ", then use it"
		elseif q and NQ.HasBit(q[F.FLAGS], NQ.FLAG.escort) and not NQ.db.autoEscort then
			extra = " |cffff8800- accept it yourself when your party is ready|r"   -- escorts start at once
		end
		local note = NQ.Notes[id]
		if extra == "" and note and note.accept and note.accept ~= "" then extra = " - " .. note.accept end
		return "Accept " .. questLink(id) .. extra .. G.TimerWarning(id)
	elseif t == STEP.OBJ then
		local note = s[16] and NQ.Notes[id] and NQ.Notes[id].steps[s[16]]
		if note then return note[1] .. " (" .. questLink(id) .. ")" end
		local rep = s[17]
		if type(rep) == "table" then   -- reputation farm: {faction, target, mob, kills}
			local left = math.max(0, rep[2] - NQ.Rep(rep[1]))
			local kills = rep[5] and rep[5] > 0 and math.ceil(left / rep[5]) or rep[4]
			return questLink(id) .. ": kill " .. tostring(rep[3]) .. " for reputation - "
				.. left .. " to go (~" .. kills .. " kills)"
		end
		local q = NQ.Q[id]
		-- the objective's own name ("Fire Plume Ridge Hot Spot") when the client's line does not carry it; the whole
		-- quest text only when the objective has no name
		local text = (type(s[15]) == "string" and s[15] ~= "") and s[15] or (q and q[F.TEXT] or "")
		local _, _, o = NQ.ObjProgress(id, s[15])
		if o then text = o.text end   -- the client's own line, e.g. "Mottled Boar slain: 3/10"
		local shared = q and G.SharedText(id, q, s[15])
		if shared then text = shared end
		-- of the objective's point: [18] a short where-to hint (the Wowhead review: "upstairs in the inn"), [19] what to
		-- do in place of "Do" ("Kill Grel'borg the Miser"), both written by hand in data/quest_notes.json
		local hint, act
		for _, op in ipairs(q and q[F.OBJ] or {}) do
			if op[12] == s[15] and ((op[18] or "") ~= "" or (op[19] or "") ~= "") then
				hint = (op[18] or "") ~= "" and op[18] or nil
				act = (op[19] or "") ~= "" and op[19] or nil
				break
			end
		end
		if act then
			if (s[15] or "") == "" then text = "" end   -- no name: the text says it all, not the whole quest text again
			return act .. (text ~= "" and (": " .. text) or "") .. " (" .. questLink(id) .. ")" .. (hint and (" - " .. hint) or "")
		end
		-- done with an item (the verb click uses it): say so, "Use Krakle's Thermometer for [Finding the Source]: ..."
		local useID, useName = G.UseItem(s)
		local lead = useID and ("Use |cffffff00" .. ((useName and useName ~= "") and useName or "the quest item") .. "|r for ") or "Do "
		return lead .. questLink(id) .. (text ~= "" and (": " .. text) or "") .. (hint and (" - " .. hint) or "")
	elseif t == STEP.TURNIN then
		local note = NQ.Notes[id]
		return "Turn in " .. questLink(id) .. ((note and note.turnin ~= "") and (" - " .. note.turnin) or "") .. G.TimerWarning(id)
	elseif t == STEP.GO then return tostring(s[10]) .. " - for " .. questLink(id)
	elseif t == STEP.FP then return "Get the flight path: " .. tostring(s[10])
	elseif t == STEP.FLY then
		return "Fly to |cff00ff00" .. tostring(s[10]) .. "|r" .. (s[19] and (" from " .. s[19]) or "")
			.. (s[20] and (" (talk to " .. s[20] .. ")") or "")
	elseif t == STEP.SETHEARTH then return "Set your Hearthstone at |cff00ff00" .. tostring(s[10]) .. "|r (talk to the innkeeper)"
	elseif t == STEP.HEARTH then return "Use your Hearthstone to |cff00ff00" .. tostring(s[10] ~= "" and s[10] or "your bind point") .. "|r"
	elseif t == STEP.BUY then
		local n, item = s[13] or 1, (s[14] and s[14] ~= "") and s[14] or "the quest item"
		local _, list = NQ.Router.ItemNeed(id, s[12], n)
		local total, others = n, {}   -- other quests in the log want it too: buy for all of them
		for _, e in ipairs(list or {}) do
			if e[1] ~= id then total = total + e[2]; others[#others + 1] = e[2] .. " for " .. questLink(e[1]) end
		end
		return "Buy " .. (total > 1 and (total .. " x ") or "") .. "|cffffff00" .. item .. "|r" .. ((s[10] and s[10] ~= "") and (" " .. s[10]) or "")
			.. " (" .. (#others > 0 and (n .. " for ") or "for ") .. questLink(id)
			.. (#others > 0 and (", " .. table.concat(others, ", ")) or "") .. ")"
	elseif t == STEP.DUNGEON then
		local names = {}
		for _, qid in ipairs(type(s[12]) == "table" and s[12] or {}) do
			local run = NQ.Notes[qid] and NQ.Notes[qid].run   -- what to do for it inside (the Wowhead review)
			names[#names + 1] = questLink(qid) .. (run and (" (" .. run .. ")") or "")
		end
		local miss = {}   -- a checked dungeon ("Prioritize specific dungeons"): its quests the plan leaves out, and why
		for _, m in ipairs(type(s[25]) == "table" and s[25] or {}) do miss[#miss + 1] = questLink(m[1]) .. " (" .. tostring(m[2]) .. ")" end
		return "Run |cffff8040" .. tostring(s[10]) .. "|r (about " .. tostring(s[11]) .. " min with a group)"
			.. (#names > 0 and (" for: " .. table.concat(names, ", ")) or "")
			.. (#miss > 0 and (" |cff8a8c90- not planned: " .. table.concat(miss, ", ") .. "|r") or "")
	elseif t == STEP.ABANDON then
		if s[10] == "skipped" then
			return "Abandon " .. questLink(id) .. " - skipped, and the route needs its quest log slot - Skip to keep it"
		end
		return "Abandon " .. questLink(id) .. " - the route needs its quest log slot, not worth doing now"
			.. (s[10] == "dungeon" and " (leads to a dungeon quest)" or "") .. " - Skip to keep it"
	elseif t == STEP.GRIND then return tostring(s[10] ~= "" and s[10] or "Grind nearby monsters") .. " until the next quest opens up"
	end
	return "?"
end

-- is a step already satisfied (or no longer possible)?
local function satisfied(s)
	local st, t, id = NQ.state, s[1], s[2]
	if t == STEP.ACCEPT then return st.completed[id] or st.log[id] or NQ.char.skipped[id] end
	if t == STEP.OBJ then
		if st.completed[id] or NQ.char.skipped[id] then return true end
		-- not in the log: abandoned, except a quest picked up only once its objectives are done (its sub-steps say)
		if not st.log[id] and not NQ.Router.AcceptLast(id) then return true end
		-- complete in the log: done, except a sub-step of a quest with no objectives (complete on accept: The Hidden Key)
		if st.logDone[id] and not (s[16] and NQ.Router.DoneOnAccept(id)) then return true end
		if type(s[17]) == "table" then return NQ.Rep(s[17][1]) >= s[17][2] end   -- reputation reached
		local note = s[16] and NQ.Notes[id] and NQ.Notes[id].steps[s[16]]
		if note then
			-- a sub-step: done when its item/objective says so; a later sub-step done implies this one
			for k = s[16], #NQ.Notes[id].steps do
				if NQ.Router.NoteStepDone(id, k, NQ.Notes[id].steps[k]) then return true end
			end
			return false
		end
		local fin = NQ.ObjProgress(id, s[15])   -- this objective done, others may remain
		if fin then   -- an item other quests in the log want too: done once the bags hold its share (Router.ItemNeed)
			local sf = NQ.Router.SharedObj(id, NQ.Q[id], s[15])
			if sf ~= nil then return sf end
		end
		return fin and true or false
	end
	if t == STEP.TURNIN then return st.completed[id] or NQ.char.skipped[id] end
	if t == STEP.GO then   -- reached, or nothing left to walk in for
		if s[13] == "accept" then   -- the way in to the giver: due until the quest is picked up (not in the log yet)
			return st.completed[id] or st.log[id] or NQ.char.skipped[id] or G.ViaAt(id, s[13]) >= (s[12] or 1)
		end
		return st.completed[id] or st.logDone[id] or NQ.char.skipped[id] or not st.log[id] or G.ViaAt(id, s[13]) >= (s[12] or 1)
	end
	if t == STEP.ABANDON then return not st.log[id] or NQ.char.keepInLog[id] end
	if t == STEP.DUNGEON then
		-- done when every quest the run serves is finished (objectives complete, or turned in inside), or skipped
		local qs = type(s[12]) == "table" and s[12] or {}
		if #qs == 0 then return false end
		for _, qid in ipairs(qs) do
			if not (st.completed[qid] or st.logDone[qid] or NQ.char.skipped[qid]) then return false end
		end
		return true
	end
	if t == STEP.BUY then   -- (the route may buy before the accept: not being in the log yet is no reason to skip it)
		return st.completed[id] or st.logDone[id] or NQ.char.skipped[id]
			or NQ.HaveFor(NQ.Q[id], s[12], (NQ.Router.ItemNeed(id, s[12], s[13] or 1)))   -- (other quests wanting it take theirs first)
	end
	if t == STEP.FP then return NQ.char.knownTaxi[id] end
	if t == STEP.SETHEARTH then return NQ.db.setHearth == false or (id and id > 0 and NQ.char.bindInn == id) or st.bindName == s[10] end
	if t == STEP.HEARTH then
		local p = st.pos
		if not p or p[1] ~= s[7] then return false end
		local dx, dy = p[2] - s[8], p[3] - s[9]
		return dx * dx + dy * dy < 120 * 120
	end
	if t == STEP.GRIND then return st.level >= (s[6] or 0) + (s[11] or 10) / 60 or G.mode == "live" and false end
	return false
end
G.Satisfied = satisfied   -- (tests)

-- does a cached quest step still fit this character (rules, level)?
local function fits(s)
	local t, id = s[1], s[2]
	-- an Auction House buy of an item the quest can farm instead: not with the setting off or once skipped
	if t == STEP.BUY and NQ.Router.AhAlt(id, s[12]) then
		return NQ.db.buyAuction ~= false and not NQ.db.buyAuctionHardOnly and not NQ.Router.ahSkip[id .. ":" .. tostring(s[12])]
	end
	if t ~= STEP.ACCEPT then return true end
	local q = NQ.Q[id]
	if not q or not NQ.Router.Usable(q) then return false end
	if not NQ.Router.PrereqsMet(q, NQ.state.completed) then return false end
	local L = NQ.state.level
	for _, rules in ipairs(NQ.Router.Ladder()) do   -- same ladder the planner (and the guide builder) uses
		local lo, hi = NQ.Router.Window(q, rules)
		if lo and L >= lo - 0.05 and L <= hi then return true end   -- (no early pickup: the top monster level is a wall)
	end
	return false
end

local function cachedSteps()
	local R, out = NQ.Route, {}
	local i = NQ.char.routeIndex or 1
	-- move the pointer past satisfied steps
	while R[i] and satisfied(R[i]) do i = i + 1 end
	NQ.char.routeIndex = i
	local j = i
	while R[j] and #out < (NQ.db.maxSteps + 4) do
		local s = R[j]
		if not satisfied(s) then
			if not fits(s) then return out, false, s end
			out[#out + 1] = s
		end
		j = j + 1
	end
	return out, true
end

-- every upcoming step of the route being followed (the Full Route window): the rest of the guide route in cached
-- mode (in the guide's order; a step that stops fitting still triggers a re-route), the whole live plan otherwise
function G.FullRoute()
	if G.mode ~= "cached" then return G.steps end
	local R, out = NQ.Route, {}
	for j = NQ.char.routeIndex or 1, #R do
		if not satisfied(R[j]) then out[#out + 1] = R[j] end
	end
	return out
end

local function plain(text)
	text = text:gsub("|H[^|]*|h%[(.-)%]|h", "%1")   -- quest links -> their name
	text = text:gsub("|T.-|t", "")                  -- inline icons (the full route's chain mark)
	text = text:gsub("|H[^|]*|h(.-)|h", "%1")
	text = text:gsub("|c%x%x%x%x%x%x%x%x", "")
	text = text:gsub("|r", "")
	return text
end
G.Plain = plain

-- "go" steps (Data/Notes.lua 'via': a cave entrance or path the straight arrow would miss, e.g. the Slag Pit under
-- the Cauldron) are checkpoints, not quest progress. NQ.char.goSeen["uiMap:x:y"] = a waypoint we have reached. On a
-- quest's path a waypoint counts once we stand within VIA_YARDS of it after reaching the one before it (so walking
-- the rim above a cave mouth does not count as entering it). Reached waypoints are shared: quests going in through
-- the same entrance all see it, and other quests can be done in between. Get more than VIA_LEASH yards away from
-- every path through a waypoint (its waypoints, then the objective) and it resets, so the go steps come back.
-- Kept per character, so a /reload inside the cave does not send you back out.
local VIA_YARDS, VIA_LEASH = 15, 80
local function seen() return NQ.Router.ViaSeen() end
local function viaKey(w) return NQ.Router.ViaKey(w) end

-- a quest's path in world points {continent, x, y}: its waypoints, then where they lead: the giver (kind "accept"),
-- the turn-in (kind "turnin") or the objective spot nearest the last waypoint
local paths = {}
local function viaPath(id, via, kind)
	local pk = id .. ":" .. tostring(kind)
	if paths[pk] then return paths[pk] end
	local path = {}
	for _, w in ipairs(via) do path[#path + 1] = { w[5], w[6], w[7] } end
	local q, last, best, bd = NQ.Q[id], path[#path], nil, nil
	local ends = {}
	if q and kind == "accept" then ends[1] = q[F.S]
	elseif q and kind == "turnin" then ends[1] = q[F.E]
	else ends = (q and q[F.OBJ]) or {} end
	for _, p in ipairs(ends) do
		if type(p) == "table" and p[4] == last[1] then
			local d = (p[5] - last[2]) ^ 2 + (p[6] - last[3]) ^ 2
			if not bd or d < bd then best, bd = p, d end
		end
	end
	if best then path[#path + 1] = { best[4], best[5], best[6] } end
	paths[pk] = path
	return path
end

-- squared distance from (x, y) to the path's nearest segment (huge on another continent)
local function offPath2(path, c, x, y)
	local best = math.huge
	for i = 1, #path do
		local a, b = path[i], path[i + 1] or path[i]
		if a[1] == c and b[1] == c then
			local dx, dy = b[2] - a[2], b[3] - a[3]
			local len2 = dx * dx + dy * dy
			local t = len2 > 0 and math.max(0, math.min(1, ((x - a[2]) * dx + (y - a[3]) * dy) / len2)) or 0
			local ex, ey = a[2] + t * dx - x, a[3] + t * dy - y
			best = math.min(best, ex * ex + ey * ey)
		end
	end
	return best
end

-- kind: the waypoint list ("accept" / "turnin" / nil = the objectives'), as go step [13]
G.ViaDone = function(id, kind) return NQ.Router.ViaDone(id, kind) end   -- shared with the cached-route builder
G.ViaMark = function(id, k, kind) return NQ.Router.ViaMark(id, k, kind) end

-- standing at quest id's next waypoint: it is reached. Returns how many are reached in a row.
function G.ViaAt(id, kind)
	local at, pos = G.ViaDone(id, kind), NQ.state.pos
	local via = NQ.Router.ViaList(id, kind)
	local w = pos and via and via[at + 1]
	if w and w[5] == pos[1] and (pos[2] - w[6]) ^ 2 + (pos[3] - w[7]) ^ 2 < VIA_YARDS * VIA_YARDS then
		seen()[viaKey(w)] = true
		at = G.ViaDone(id, kind)
	end
	return at
end

-- waypoints marked reached by Skip on a go step stay reached however far away you are, until every quest they were
-- skipped for is completed or skipped (the player said they are past it; walking off must not bring it back).
-- NQ.char.goPinned["uiMap:x:y"] = {questID = true, ...}
local function pins() NQ.char.goPinned = NQ.char.goPinned or {}; return NQ.char.goPinned end
function G.ViaPin(id, k, kind)
	local via = NQ.Router.ViaList(id, kind)
	for i = 1, math.min(k, via and #via or 0) do
		local key = viaKey(via[i])
		pins()[key] = pins()[key] or {}
		pins()[key][id] = true
	end
end
local function pinned(key)
	local p = pins()[key]
	if not p then return false end
	for qid in pairs(p) do
		if NQ.state.completed[qid] or NQ.char.skipped[qid] then p[qid] = nil end
	end
	if next(p) then return true end
	pins()[key] = nil
	return false
end

-- forget reached waypoints we are now far from (farther than the leash - the note's viaLeash, else VIA_LEASH - from
-- every quest path through them), unless Skip pinned them.
-- Returns the set of forgotten keys (their go steps are due again: G.Refresh), or nil when none was.
local function checkVia()
	local pos = NQ.state.pos
	if not pos or not next(seen()) then return nil end
	local near = {}
	for key in pairs(seen()) do if pinned(key) then near[key] = true end end
	for id, n in pairs(NQ.Notes) do
		local leash = n.viaLeash or VIA_LEASH
		for kind, via in pairs({ obj = n.via, accept = n.viaAccept, turnin = n.viaTurnin }) do
			local path
			for _, w in ipairs(via) do
				local key = viaKey(w)
				if seen()[key] and not near[key] then
					path = path or viaPath(id, via, kind ~= "obj" and kind or nil)
					if offPath2(path, pos[1], pos[2], pos[3]) <= leash * leash then near[key] = true end
				end
			end
		end
	end
	local gone
	for key in pairs(seen()) do
		if not near[key] then seen()[key] = nil; gone = gone or {}; gone[key] = true end
	end
	return gone
end

-- live plan: waypoints were forgotten. A quest still ahead whose path goes through one gets its go steps back, right
-- before the step they lead to (the accept, the turn-in, or its first objective the path is for) - the rest of the
-- plan stands. Waypoints of quests not ahead in the plan are just forgotten.
local function restoreGo(gone)
	local steps = G.steps
	local function viaKeyOf(row)   -- the go-path key a row uses (as Router.ViaKindKey)
		if row[1] == STEP.ACCEPT then return "accept", nil end
		if row[1] == STEP.TURNIN then return "turnin", nil end
		if row[1] == STEP.OBJ then return "obj", row[16] and ("#" .. row[16]) or row[15] or "" end
	end
	-- (an objective of a quest not picked up yet reads as satisfied: it is still due while its accept is ahead)
	local pending = {}
	for _, s in ipairs(steps) do if s[1] == STEP.ACCEPT and not satisfied(s) then pending[s[2]] = true end end
	local done = {}   -- "id:kind" handled
	local i = 1
	while steps[i] do
		local row = steps[i]
		local kind, key = viaKeyOf(row)
		local dk = kind and (row[2] .. ":" .. kind)
		local vkind = kind ~= "obj" and kind or nil
		local via = dk and not done[dk] and NQ.Router.ViaList(row[2], vkind, key)
		if via and (not satisfied(row) or (kind == "obj" and pending[row[2]])) then
			done[dk] = true
			local hit = false
			for _, w in ipairs(via) do if gone[viaKey(w)] then hit = true; break end end
			if hit then
				-- the go steps due now replace the ones still listed for this path (a go row sits before its target)
				for k = i - 1, 1, -1 do
					local g = steps[k]
					if g[1] == STEP.GO and g[2] == row[2] and g[13] == vkind then table.remove(steps, k); i = i - 1 end
				end
				for k = #via, G.ViaDone(row[2], vkind) + 1, -1 do
					local w = via[k]
					table.insert(steps, i, { STEP.GO, row[2], w[2], w[3], w[4], row[6], w[5], w[6], w[7], w[1], 0, k, vkind })
					i = i + 1
				end
			end
		end
		i = i + 1
	end
end

-- plan the route to the step after this one ahead of time, from where you stand, so the arrow points the way the
-- moment this step is done instead of after a fresh search (the nav library's PlanAhead, vendor/Nav/Journey). Wherever
-- this step ends is where you are standing then, so it is planned again as you move: every AHEAD_EVERY s once you have
-- moved AHEAD_MOVED yd, and every AHEAD_STALE s anyway. Only while the live arrow's own search has nothing to do.
local AHEAD_EVERY, AHEAD_MOVED, AHEAD_STALE = 5, 30, 60
local ahead = { key = nil, at = 0 }
local function prefetch()
	local s = G.steps[1]
	local api = NQ.NavAPI()
	if not s or s[3] == 0 or not (api and api.PlanAhead and api.JourneyState) or InCombatLockdown() then return end
	-- the place the arrow goes next: the first later step with one that is not this step's own
	local nxt
	for k = 2, #G.steps do
		local t = G.steps[k]
		if t[3] ~= 0 and (t[3] ~= s[3] or t[4] ~= s[4] or t[5] ~= s[5]) then nxt = t; break end
	end
	if not nxt then return end
	local key = nxt[3] .. ":" .. nxt[4] .. ":" .. nxt[5]
	local pos, now = NQ.state.pos, GetTime()
	if key == ahead.key then
		local since = now - ahead.at
		if since < AHEAD_EVERY then return end
		local moved = not (pos and ahead.pos) or pos[1] ~= ahead.pos[1]
			or (pos[2] - ahead.pos[2]) ^ 2 + (pos[3] - ahead.pos[3]) ^ 2 >= AHEAD_MOVED * AHEAD_MOVED
		if not moved and since < AHEAD_STALE then return end
	end
	local ok, state = pcall(api.JourneyState)
	if not ok or not state or state.pending or state.settling then return end   -- the live arrow's search comes first
	local okP, started = pcall(api.PlanAhead, "NoobQuest", nxt[3], nxt[4] / 100, nxt[5] / 100)
	if okP and started then ahead.key, ahead.at, ahead.pos = key, now, pos end
end

-- The icon the navigation arrow wears for a step: what you do where it leads (Nav/media/Markers/<icon>, drawn by
-- tools/make_media.py). An objective's comes from the catalog (Data/ObjIcons.lua: every objective and note sub-step,
-- read and sorted by hand); the other step kinds have one each. Corpse runs and flight-master legs are the
-- navigation's own (vendor patch in tools/vendor_spf.py).
local STEP_ICON = {
	[STEP.ACCEPT] = "Accept", [STEP.TURNIN] = "TurnIn", [STEP.FP] = "Flight", [STEP.FLY] = "Flight",
	[STEP.SETHEARTH] = "Travel", [STEP.HEARTH] = "Travel", [STEP.GRIND] = "Kill", [STEP.BUY] = "Buy",
	[STEP.DUNGEON] = "Cave", [STEP.GO] = "Cave",
}
function G.IconFor(s)
	if not s then return nil end
	if s[1] == STEP.GO then   -- a waypoint can name its own marker (Notes 'via' icon: the flag for a jump spot)
		local via = NQ.Router.ViaList(s[2], s[13])
		local w = via and via[s[12] or 1]
		if w and w[8] then return w[8] end
	end
	if s[1] ~= STEP.OBJ then return STEP_ICON[s[1]] or "Travel" end
	if type(s[17]) == "table" then return "Kill" end   -- reputation farm
	local e = NQ.ObjIcon and NQ.ObjIcon[s[2]]
	local note = s[16] ~= 0 and s[16] or nil   -- sub-step number (0 / nil: none)
	if note then return e and e.n and e.n[note] or "Travel" end
	local icon = e and e.o and e.o[s[15] or ""]
	if icon then return icon end
	-- not in the catalog (a quest added since): from what the objective's data says
	local q = NQ.Q[s[2]]
	for _, p in ipairs(q and q[F.OBJ] or {}) do
		if p[12] == s[15] then
			if (p[8] or 0) ~= 0 then return "Buy" end
			if type(p[15]) == "table" and #p[15] > 0 then return "Gather" end
			if p[14] == 1 then return "Kill" end
			break
		end
	end
	return "Travel"
end

-- read by the navigation's arrow (the vendored NoobQuestNav): the current step's icon
function NQ.ArrowIcon()
	return G.IconFor(G.steps[1])
end

-- lastNav is only set once the nav library took the destination: it refuses in combat, while it is still loading
-- after login, on a taxi or in an instance. A refused one is sent again on the next refresh (every 2 s), so the
-- arrow can no longer go missing until a /reload.
local function navigate()
	local s = G.steps[1]
	if not s or not NQ.db.autoNav or s[3] == 0 then return end
	local key = s[1] .. ":" .. s[2] .. ":" .. s[3] .. ":" .. s[4] .. ":" .. s[5]
	local api = NQ.NavAPI()
	if key == lastNav then
		-- ours, but gone for a reason other than arriving (another addon took it, or a failed search): send it again
		if api and api.CurrentStop and api.Ended and not InCombatLockdown() then
			local okS, stop = pcall(api.CurrentStop, "NoobQuest")
			local okE, why = pcall(api.Ended, "NoobQuest")
			if okS and okE and not stop and why and why ~= "arrived" and why ~= "replaced" and why ~= "cancelled" then
				lastNav = nil
			end
		end
		if key == lastNav then prefetch(); return end
	end
	if not (api and api.Navigate) or InCombatLockdown() then return end
	local ok, accepted
	ok, accepted = pcall(api.Navigate, "NoobQuest", s[3], s[4] / 100, s[5] / 100, plain(G.Describe(s)))
	if ok and accepted then lastNav = key end
end

-- the flight in the nav library's current route, as a step row for the overlay: "Fly to <destination>", the verb
-- targets and marks the flight master. nil when the route to the current step has no flight in it.
local function nearestNode(place)
	local cont, wx, wy = NQ.WorldFromMap(place.map, place.x, place.y)
	if not cont then return nil end
	local best, bd = nil, 80 * 80
	for _, n in ipairs(NQ.W.nodes or {}) do   -- {id, continent, x, y, name, faction, flightMaster}
		if n[2] == cont then
			local dx, dy = n[3] - wx, n[4] - wy
			local d = dx * dx + dy * dy
			if d < bd then best, bd = n, d end
		end
	end
	return best
end

function G.FlightLine()
	local api = NQ.NavAPI()
	if not (api and api.Journey) or not G.steps[1] then return nil end
	local ok, j = pcall(api.Journey)
	if not ok or type(j) ~= "table" or j.owner ~= "NoobQuest" then return nil end
	for _, leg in ipairs(j.legs or {}) do
		if leg.mode == "flight" and leg.from and leg.to then
			local from, to = nearestNode(leg.from), nearestNode(leg.to)
			local dest = to and to[5] or (leg.text ~= "" and leg.text) or "the next flight point"
			local row = { STEP.FLY, from and from[1] or 0, leg.from.map, leg.from.x * 100, leg.from.y * 100,
				NQ.state.level, from and from[2] or -1, from and from[3] or 0, from and from[4] or 0, dest, 0 }
			row[19] = from and from[5] or nil
			if from and from[7] and from[7] ~= "" then row[20], row[21] = from[7], 0 end
			return row
		end
	end
	return nil
end

-- accept steps for quests closed for good (a quest done off the plan closed it, e.g. They Call Him Smiling Jim once
-- James Hyal is completed): leave them out and say why, once. Ordering within the plan is the planner's job.
local function dropUnoffered(steps)
	local st, any = NQ.state, false
	for _, s in ipairs(steps or {}) do
		local id = s[2]
		if s[1] == STEP.ACCEPT and not st.log[id] and not st.completed[id] and not NQ.char.skipped[id]
			and NQ.Router.ClosedForGood(id) then
			NQ.char.skipped[id] = "closed"; any = true
			NQ.Print(questLink(id) .. " is no longer offered (a quest you completed closed it) - left out")
		end
	end
	return any
end

-- A live plan projects your level at every stop ([24]). Re-plan only when the real level leaves the band the plan
-- expects for the current step (from the level after the last done stop to the level after this one) by more than
-- DRIFT levels: quests turn grey or stay out of reach, so the plan's choices no longer hold. The current steps stay
-- on screen while the new plan is worked out in the background.
local DRIFT, DRIFT_SECONDS = 1, 4
function checkDrift()
	local lo, hi = G.planLevel, nil
	for _, s in ipairs(G.steps) do if s[24] then hi = s[24]; break end end
	lo = lo or hi; hi = hi or lo
	if not lo then return end
	local lv = NQ.state.level
	local expect = lv < lo and lo or lv > hi and hi or nil
	if not expect or math.abs(lv - expect) <= DRIFT then G.driftSince = nil; return end
	-- a turn-in drops its step (raising the expected level) before its XP arrives: only a drift that lasts counts
	local now = GetTime()
	G.driftSince = G.driftSince or now
	if now - G.driftSince < DRIFT_SECONDS then return end
	G.driftSince = nil
	G.replanWhy = string.format("Level %.1f has drifted from the plan (%.1f)", lv, expect)
	G.Replan()
end

function G.Refresh()
	-- events and the 2 s ticker fire before PLAYER_ENTERING_WORLD, while the state still holds its defaults (level 1,
	-- nothing completed): a level-48 character then "fit" the start of the guide route (Dwarven Outfitters) and kept
	-- it. Nothing is planned or shown until G.Start, after the state is read.
	if not G.started then return end
	if G.restorePending and NQ.state.pos then
		G.restorePending = false
		local ok, why = restoreLive()
		if ok then
			G.announce = false
			NQ.Print("Route: your plan from last time (nothing changed since you left)")
		elseif why then
			G.replanWhy = why   -- the saved plan no longer holds: the re-plan (if any) says so
		end
	end
	if dropUnoffered(G.steps) and G.mode == "live" then G.steps = {} end
	local gone = checkVia()
	if gone then
		-- strayed off a cave path we had started on: its go steps are due again
		if G.mode == "cached" then   -- step the guide pointer back onto them (they sit right before the objective)
			local R, i = NQ.Route, NQ.char.routeIndex or 1
			for k = i - 1, math.max(1, i - 12), -1 do
				local s = R[k]
				if s and s[1] == STEP.GO and G.ViaDone(s[2], s[13]) < (s[12] or 1) then i = k end
			end
			NQ.char.routeIndex = i
		else
			restoreGo(gone)   -- live: put the go steps back in front of what they lead to (no re-plan)
		end
	end
	if G.mode == "cached" and (not NQ.Router.UseGuide() or #NQ.Route == 0) then
		G.mode = "live"   -- nothing to follow (no guide route for this character yet): plan from where you are
	end
	if G.mode == "cached" and NQ.Router.UseGuide() and #NQ.Route > 0 then
		local steps, ok, bad = cachedSteps()
		-- off track: level far from the route's expectation, or a step that no longer fits -> live routing
		local cur = steps[1]
		local farLevel = cur and abs((cur[6] or NQ.state.level) - NQ.state.level) > 1.5
		local off = (not ok and #steps == 0) or farLevel
		if off then
			G.mode = "live"; G.steps = {}   -- the guide rows shown so far are what no longer fits: plan afresh
			-- (a reason from the login check, e.g. "XP changed", stays: it is why the guide no longer fits)
			if not G.replanWhy then
				if farLevel then
					G.replanWhy = string.format("Level %.1f is far from the guide route's (%.1f)", NQ.state.level, cur[6])
				elseif bad then G.replanWhy = "A guide step no longer fits (" .. plain(G.Describe(bad)) .. ")" end
			end
		elseif #steps == 0 then
			G.mode = "live"   -- the guide route is used up
			G.replanWhy = G.replanWhy or "The guide route is used up"
		else
			G.steps = steps
			if G.announce then
				G.announce, G.replanWhy = false, nil
				NQ.Print("Route: the preplanned guide route, as is")
			end
		end
	end
	if G.mode == "live" then
		-- drop satisfied steps; re-plan when the list runs out. A quest not picked up yet reads as "not in the log",
		-- which satisfied() takes as abandoned: its objective and cave steps stay while its accept is still ahead
		-- (dropping them left only "Accept" and "Turn in", and accepting never brought the kills back)
		local pending, keep = {}, {}
		for _, s in ipairs(G.steps) do
			if s[1] == STEP.ACCEPT and not satisfied(s) and not NQ.Router.AcceptLast(s[2]) then pending[s[2]] = true end
		end
		for _, s in ipairs(G.steps) do
			local t = s[1]
			if not satisfied(s) or (pending[s[2]] and (t == STEP.OBJ or t == STEP.GO)) then
				keep[#keep + 1] = s
			elseif s[24] and #keep == 0 then
				-- projected level once this (done) stop is behind us: only stops done in order, before the first one
				-- left. A stop further on that is already done (an accept for a quest in the log) does not bring
				-- the stops before it with it: it moved the expectation levels ahead and re-planned over and over
				G.planLevel = s[24]
			end
		end
		G.steps = keep
		if not NQ.Router.Busy() then
			if #keep == 0 then
				if not G.replanWhy and G.planLevel then G.replanWhy = "The plan is done" end
				G.Replan()
			else checkDrift() end
		end
	end
	-- skipped quests still holding the log slot the route needs: their Abandon step goes first (both modes; the cached
	-- rows are rebuilt each refresh, so it is put back in front while the quest is still there)
	for id in pairs(G.skipAbandon) do
		if not NQ.state.log[id] or NQ.char.keepInLog[id] then
			G.skipAbandon[id] = nil
		else
			local there = false
			for _, s in ipairs(G.steps) do if s[1] == STEP.ABANDON and s[2] == id then there = true; break end end
			if not there then
				table.insert(G.steps, 1, { STEP.ABANDON, id, 0, 0, 0, NQ.state.level, -1, 0, 0, "skipped", 0 })
			end
		end
	end
	navigate()
	if NQ.UI then NQ.UI.Update() end
end

-- said: the caller already printed why (G.replanWhy otherwise, in one chat line)
function G.Replan(said)
	if not NQ.state.pos then NQ.RefreshPosition() end
	if not NQ.state.pos then G.replanWhy = nil; return end
	G.announce = false
	if not said then NQ.Print("Re-planning: " .. (G.replanWhy or "planning from where you are")) end
	local startLevel = NQ.state.level
	NQ.Router.Run({ pos = NQ.state.pos, level = NQ.state.level, completed = NQ.state.completed,
		log = NQ.state.log, logDone = NQ.state.logDone, logCount = NQ.state.logCount }, function(steps, rung)
		G.steps = steps or {}
		G.rung = rung
		G.planLevel = startLevel   -- the plan starts at the level it was planned from
		G.replanWhy, G.driftSince = nil, nil
		pcall(NQ.Dump, "plan")   -- snapshot for debugging (NoobQuestCharDB.dump, saved on /reload or logout)
		NQ.Print("Route: " .. G.PickedText(rung))
		navigate()
		if NQ.UI then NQ.UI.Update() end
		G.CheckStartItems()   -- an item looted while planning
	end)
end

-- the player skips the current step: quests are excluded from planning from now on
-- would the steps ahead take the quest log past its cap? Pickups add a slot, turn-ins and abandons free one (the
-- planner kept the cap along the route, counting on every turn-in in it)
local function logOverflows(rows)
	local used = NQ.state.logCount or 0
	for _, s in ipairs(rows) do
		if not satisfied(s) then
			local t = s[1]
			if t == STEP.ACCEPT then
				used = used + 1
				if used > NQ.LogCap() then return true end
			elseif t == STEP.TURNIN or t == STEP.ABANDON then
				used = used - 1
			end
		end
	end
	return false
end
G.LogOverflows = logOverflows

-- skips are kept for good on this character (NoobQuestCharDB.skipped[questID] = why: "player" (Skip on its step),
-- "dungeon" (its run skipped), "closed" (no longer offered), true (skipped before reasons were kept)); the settings'
-- Planning > Skipped quests page un-skips them (G.Unskip)
local SKIP_NOTE = " - left out for good on this character (undo it in Settings > Planning > Skipped quests, /nq skipped)"

-- take quests out of the skip list (the settings page) and plan them in again: the guide route shows its rows for
-- them once more; a live plan is worked out again in the background (the current steps stay until it is ready)
function G.Unskip(ids)
	local n = 0
	for _, id in ipairs(ids) do
		if NQ.char.skipped[id] then NQ.char.skipped[id] = nil; G.skipAbandon[id] = nil; n = n + 1 end
	end
	if n == 0 then return 0 end
	NQ.Print("un-skipped " .. (n == 1 and questLink(ids[1]) or n .. " quests") .. " - planning " .. (n == 1 and "it" or "them") .. " in again")
	if not G.started then return n end
	if G.mode == "cached" then   -- the guide route still has them ahead: it shows them again by itself
		local ahead, want = 0, {}
		for _, id in ipairs(ids) do want[id] = true end
		for k = NQ.char.routeIndex or 1, #NQ.Route do
			local r = NQ.Route[k]
			if want[r[2]] and r[1] == STEP.ACCEPT then want[r[2]] = nil; ahead = ahead + 1 end
		end
		if ahead == n then G.Refresh(); return n end
		G.mode = "live"   -- one is behind the guide pointer: a live plan from here
	end
	if not NQ.Router.Busy() then G.replanWhy = "Planning in the quests you un-skipped"; G.Replan() end
	return n
end

function G.Skip()
	local s = G.steps[1]
	if not s then return end
	local held = {}   -- skipped quests still in the log: their turn-ins leave the route, their slots stay taken
	if s[1] == STEP.DUNGEON then   -- not running it: its quests are left out from now on
		for _, qid in ipairs(type(s[12]) == "table" and s[12] or {}) do
			NQ.char.skipped[qid] = "dungeon"
			if NQ.state.log[qid] then held[#held + 1] = qid end
		end
		NQ.Print("skipped the " .. tostring(s[10]) .. " run and its quests" .. SKIP_NOTE)
	elseif s[1] == STEP.ABANDON then
		NQ.char.keepInLog[s[2]] = true   -- the player keeps it: never suggest abandoning it again
		NQ.Print("keeping " .. questLink(s[2]) .. " - it will not be suggested for abandoning again")
	elseif s[1] == STEP.GO then   -- already past it (or found another way in): the quest stays
		G.ViaMark(s[2], s[12] or 1, s[13])
		G.ViaPin(s[2], s[12] or 1, s[13])   -- and stays reached when you are far from it (checkVia)
	elseif s[1] == STEP.BUY and NQ.Router.AhAlt(s[2], s[12]) then
		-- an Auction House buy of an item that drops (or lies about) in the world: farm it instead. Remembered for
		-- this session's plans only; the quest stays
		NQ.Router.ahSkip[s[2] .. ":" .. tostring(s[12])] = true
		NQ.Print("not buying " .. tostring(s[14] ~= "" and s[14] or "the item") .. " - farming it for " .. questLink(s[2]) .. " instead")
		table.remove(G.steps, 1)
		G.mode = "live"   -- (the guide route counts on the buy: a live plan from here)
		if not NQ.Router.Busy() then G.replanWhy = "Farming instead of buying"; G.Replan() end
		G.Refresh()
		return
	elseif s[1] == STEP.ACCEPT or s[1] == STEP.OBJ or s[1] == STEP.TURNIN or s[1] == STEP.BUY then   -- (no item, no turn-in)
		NQ.char.skipped[s[2]] = "player"
		NQ.Print("skipped " .. questLink(s[2]) .. SKIP_NOTE)
		if NQ.state.log[s[2]] then held[#held + 1] = s[2] end
	end
	table.remove(G.steps, 1)
	-- (an Abandon step put in front for a skipped quest is not a guide row: the guide pointer stays)
	if G.mode == "cached" and not (s[1] == STEP.ABANDON and s[10] == "skipped") then
		NQ.char.routeIndex = (NQ.char.routeIndex or 1) + 1
	end
	-- the route counted on those turn-ins to free a slot before a later pickup: if it now overflows, abandoning the
	-- skipped quest gives the slot back (Skip on that step keeps the quest instead)
	if #held > 0 and logOverflows(G.FullRoute()) then
		for _, qid in ipairs(held) do
			if not NQ.char.keepInLog[qid] then G.skipAbandon[qid] = true end
		end
	end
	-- a quest the plan had you abandon, kept: the pickup that needed its slot no longer fits, so plan again around it
	if G.mode == "live" and s[1] == STEP.ABANDON and s[10] ~= "skipped" and logOverflows(G.steps) then
		if not NQ.Router.Busy() then G.replanWhy = "Keeping " .. plain(questLink(s[2])) .. " in the quest log"; G.Replan() end
	end
	G.Refresh()
end

-- a looted item that starts a quest we could route: slot it into the plan we follow where it pays (NQ.Router.SlotIn),
-- instead of planning again. Nothing to do when the plan already has it (the live plan's steps, or anywhere ahead on
-- the guide route). On the guide route a quest worth adding switches to a live plan: the guide's next stretch with the
-- quest in it (the guide itself is shared and fixed). A quest not worth it now is tried again a level later.
local startItems
local function planned(id)
	local S = STEP
	local rows, i = G.steps, 1
	if G.mode == "cached" and #NQ.Route > 0 then rows, i = NQ.Route, NQ.char.routeIndex or 1 end
	for k = i, #rows do
		local t = rows[k][1]
		if rows[k][2] == id and (t == S.ACCEPT or t == S.OBJ or t == S.TURNIN) then return true end
	end
	return false
end
function G.CheckStartItems()
	if not G.started then return end
	if not startItems then
		startItems = {}
		for id, q in pairs(NQ.Q) do if (q[F.SITEM] or 0) > 0 then startItems[id] = q[F.SITEM] end end
	end
	if NQ.Router.Busy() then return end   -- (checked again when that plan is ready)
	local st, tried = NQ.state, NQ.char
	tried.slotTried = tried.slotTried or {}   -- quest -> level it was last found not worth slotting in
	for id, item in pairs(startItems) do
		local t = tried.slotTried[id]
		if not st.completed[id] and not st.log[id] and not NQ.char.skipped[id] and (not t or st.level >= t + 1)
			and NQ.HaveItem(item, 1) and NQ.Router.Usable(NQ.Q[id]) and not planned(id) then
			G.SlotIn(id)
			return
		end
	end
end

function G.SlotIn(id)
	local q = NQ.Q[id]
	local name = (q[F.SITEMNAME] or "an item")
	local rows, i0, maxLevel
	local live = G.mode == "live"
	if live then
		for _, s in ipairs(G.steps) do
			-- a plan with dungeon runs or abandon suggestions is not rebuilt from its rows: plan again instead
			if s[1] == STEP.DUNGEON or s[1] == STEP.ABANDON then
				G.replanWhy = "Looted " .. name .. " (starts " .. plain(questLink(id)) .. ")"
				G.Replan()
				return
			end
		end
		rows, i0 = G.steps, 1
	else
		rows, i0 = NQ.Route, NQ.char.routeIndex or 1
		maxLevel = NQ.state.level + NQ.Router.SEED_LEVELS
	end
	if not NQ.state.pos then NQ.RefreshPosition() end
	if not NQ.state.pos or #rows == 0 then return end
	local state = { pos = NQ.state.pos, level = NQ.state.level, completed = NQ.state.completed,
		log = NQ.state.log, logDone = NQ.state.logDone, logCount = NQ.state.logCount }
	local startLevel, why = state.level, nil
	G.replanWhy = "Looted " .. name .. " (starts " .. plain(questLink(id)) .. ")"
	-- marked tried before planning: a router error never reaches the callback below, and would otherwise be retried
	-- (and printed) on every refresh; the callback clears the mark when the quest is slotted in
	NQ.char.slotTried = NQ.char.slotTried or {}
	NQ.char.slotTried[id] = startLevel
	NQ.Router.Run(state, function(steps)
		G.replanWhy = nil
		if steps then
			NQ.char.slotTried[id] = nil
			G.mode = "live"; G.steps = steps; G.planLevel = startLevel; G.driftSince = nil; lastNav = nil
			NQ.Print(string.format("looted %s - %s slotted into your route (+%.0f XP projected in %d h)%s", name,
				questLink(id), why or 0, NQ.Router.SCORE_HOURS, live and "" or "; following a live plan from the guide route"))
		else
			NQ.Print("looted " .. name .. " - it starts " .. questLink(id) .. ", not worth fitting in now (" .. tostring(why) .. "); keep the item")
		end
		G.Refresh()
		G.CheckStartItems()
	end, function()
		local steps, r = NQ.Router.SlotIn(state, id, rows, i0, maxLevel, G.rung)
		why = r
		return steps
	end, function() NQ.char.slotTried[id] = nil end)   -- cancelled: never judged, so it may be tried again
	if NQ.UI then NQ.UI.Update() end
end

-- Items the route still needs, for the bag tooltip tag (like RestedXP's): the next db.lookahead quests of the route
-- (cached mode: the guide rows from the pointer on; live mode: the plan) and what each uses - objective items,
-- items needed or given for the quest (F.ITEMS), a note step's useItem and the item that starts it (F.SITEM).
-- G.ItemUses(itemID) -> {{quest = id, n = #ahead (1 = next), role = "collect"/"needed"/"use"/"starts", count}, ...}
local ROLE = { "collect", "needed", "use" }
local itemIndex, itemKey
local function upcomingQuests()
	local out, seen = {}, {}
	local st, skipped, cap = NQ.state, NQ.char and NQ.char.skipped or {}, NQ.db.lookahead or 200
	local function add(id)
		if #out < cap and NQ.Q[id] and not seen[id] and not st.completed[id] and not skipped[id] then
			seen[id] = true; out[#out + 1] = id
		end
	end
	local rows, i = G.steps or {}, 1
	if G.mode == "cached" and #NQ.Route > 0 then rows, i = NQ.Route, NQ.char.routeIndex or 1 end
	while rows[i] and #out < cap do
		local t = rows[i][1]
		if t == STEP.ACCEPT or t == STEP.OBJ or t == STEP.TURNIN or t == STEP.BUY then add(rows[i][2]) end
		i = i + 1
	end
	return out
end
function G.ItemUses(item)
	local key = table.concat({ G.mode, NQ.char and NQ.char.routeIndex or 0, tostring(G.steps), #(G.steps or {}),
		NQ.db.lookahead or 200 }, "|")
	if key ~= itemKey then
		itemKey, itemIndex = key, {}
		local function add(iid, use)
			if not iid or iid == 0 then return end
			local list = itemIndex[iid]
			if not list then list = {}; itemIndex[iid] = list end
			for _, u in ipairs(list) do if u.quest == use.quest then return end end   -- first role per quest
			list[#list + 1] = use
		end
		for n, id in ipairs(upcomingQuests()) do
			local q = NQ.Q[id]
			if (q[F.SITEM] or 0) > 0 then add(q[F.SITEM], { quest = id, n = n, role = "starts", count = 1 }) end
			if type(q[F.ITEMS]) == "table" then
				for _, it in ipairs(q[F.ITEMS]) do add(it[1], { quest = id, n = n, role = ROLE[it[3]] or "needed", count = it[2] }) end
			end
			for _, p in ipairs(q[F.OBJ] or {}) do
				if (p[16] or 0) ~= 0 then add(p[16], { quest = id, n = n, role = "use", count = 1 }) end
			end
			local note = NQ.Notes and NQ.Notes[id]
			for _, ns in ipairs(note and note.steps or {}) do
				if (ns[13] or 0) ~= 0 then add(ns[13], { quest = id, n = n, role = "use", count = 1 }) end
			end
		end
	end
	-- a quest turned in since the index was built (the pointer moves on the next refresh) no longer counts
	local out, done = {}, NQ.state.completed
	for _, u in ipairs(itemIndex[item] or {}) do if not done[u.quest] then out[#out + 1] = u end end
	return out
end

-- the player asked for a re-route: a plan still under way (perhaps with settings changed since) is dropped for a fresh
-- one. keepRunning: leave a plan under way alone
function G.ForceReroute(keepRunning)
	if not keepRunning then NQ.Router.Cancel() end
	G.mode = "live"; G.steps = {}; lastNav = nil
	G.replanWhy = "You asked for a re-route"
	G.Replan()
end

function G.UseCached()
	if #NQ.Route == 0 then NQ.Print("there is no guide route for this character yet - using the live route"); return end
	G.mode = "cached"; lastNav = nil; G.Refresh()
end

-- The live plan survives /reload and logging off: G.SaveLive (at PLAYER_LOGOUT) keeps it in NoobQuestCharDB.liveRoute
-- with the level, position and build it was saved at. Back in the world it is shown again instead of planning afresh
-- when nothing has moved on: the same level with XP within KEEP_XP of a level, within KEEP_YARDS of where you were,
-- and the same build of the addon (NQ.BuildKey: version and data fingerprint). Otherwise the usual re-plan.
local KEEP_XP, KEEP_YARDS = 0.05, 50
G.restorePending = false   -- a saved plan waits for the first position after login to be checked

function G.SaveLive()
	local c = NQ.char
	if G.restorePending then return end   -- logged out before it was checked: keep it for next time
	c.liveRoute = nil
	local pos, key = NQ.state.pos, NQ.BuildKey()
	-- a re-plan under way means the shown steps no longer hold: nothing to keep
	if not G.started or G.mode ~= "live" or #G.steps == 0 or NQ.Router.Busy() or not pos or not key then return end
	c.liveRoute = { build = key, level = NQ.state.level, pos = { pos[1], pos[2], pos[3] },
		steps = G.steps, planLevel = G.planLevel, rung = G.rung }
end

-- the saved plan, if it still holds -> true (shown as the live plan); false, why (a chat line's reason) otherwise
function restoreLive()
	local saved = NQ.char.liveRoute
	NQ.char.liveRoute = nil
	if type(saved) ~= "table" or type(saved.steps) ~= "table" or #saved.steps == 0 then return false end
	local key, lv, pos, p = NQ.BuildKey(), NQ.state.level, NQ.state.pos, saved.pos
	if not key or saved.build ~= key then
		-- the key is "version+build": a new version, or the same version with rebuilt data
		local ov, ob = tostring(saved.build or ""):match("^([^+]*)%+?(.*)$")
		local nv, nb = tostring(key or ""):match("^([^+]*)%+?(.*)$")
		if ov ~= nv then return false, string.format("Addon updated (%s -> %s)", ov ~= "" and ov or "?", nv ~= "" and nv or "?") end
		return false, string.format("Addon data rebuilt (%s -> %s)", ob ~= "" and ob or "?", nb ~= "" and nb or "?")
	end
	if type(saved.level) ~= "number" or floor(lv) ~= floor(saved.level) or abs(lv - saved.level) > KEEP_XP then
		return false, string.format("XP changed since last time (level %.2f -> %.2f)", tonumber(saved.level) or 0, lv)
	end
	if type(p) ~= "table" or pos[1] ~= p[1] then return false, "You moved since last time (another map)" end
	local d2 = (pos[2] - p[2]) ^ 2 + (pos[3] - p[3]) ^ 2
	if d2 > KEEP_YARDS * KEEP_YARDS then return false, string.format("You moved since last time (%.0f yd)", math.sqrt(d2)) end
	G.mode, G.steps, G.planLevel, G.rung, G.driftSince, lastNav = "live", saved.steps, saved.planLevel, saved.rung, nil, nil
	return true
end

-- the chat line after a re-plan: which plan won (Router.lua withRepaired)
function G.PickedText(rung)
	local R = NQ.Router
	local s
	if R.picked == "repaired" and R.pickedInfo then
		local i = R.pickedInfo
		s = string.format("the guide route, modified (%d of its quests kept, %d dropped, %d added)", i.kept, i.dropped, i.added)
	elseif R.picked == "fallback" then s = "a newly planned route (lower-level quests: none left within your monster level limits)"
	elseif R.picked == "fresh" then s = "a newly planned route (projects more XP than the guide route modified)"
	elseif R.picked == "zone" then s = "the quests of " .. (G.ZoneName(R.ZonePick()) or "your zone") .. " (within your settings first, quickest order)"
	elseif R.picked == "zoneseq" then
		local e = R.zoneSeq and NQ.ZoneRoute and NQ.ZoneRoute[R.zoneSeq]
		s = "zone by zone: the quests of " .. (G.ZoneName(e and e[1]) or "the zone") .. " within your settings, quickest order"
	elseif R.picked == "near" then s = string.format("a nearest-first route (quests at %d%%+ of grinding XP)", NQ.db.nearPct or 50)
	elseif R.picked == "noguide" then s = "a newly planned route (no guide route to follow from here)"
	elseif #G.steps == 1 and G.steps[1][1] == STEP.GRIND then s = "no quests left within your rules - grinding"
	else s = "a newly planned route" end
	return s
end

function G.Start()
	if not G.started then G.restorePending = NQ.char.liveRoute ~= nil; G.announce = true end
	G.started = true; G.Refresh()
end
function G.OnQuest(kind) G.Refresh() end   -- (a drifting level re-plans from G.Refresh: checkDrift)
function G.OnLevel() G.Refresh() end
function G.OnMove() G.Refresh() end
