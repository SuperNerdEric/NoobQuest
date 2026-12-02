-- NoobQuest UI: step window, settings window, slash commands (/eq, /noobquest).
local EQ = NoobQuest
local UI = {}
EQ.UI = UI

local BACKDROP = { bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
	tile = true, tileSize = 16, edgeSize = 14, insets = { left = 3, right = 3, top = 3, bottom = 3 } }

local function panel(name, w, h)
	local f = CreateFrame("Frame", name, UIParent, "BackdropTemplate")
	f:SetSize(w, h)
	f:SetBackdrop(BACKDROP)
	f:SetBackdropColor(0, 0, 0, 0.75)
	f:SetMovable(true); f:EnableMouse(true); f:RegisterForDrag("LeftButton"); f:SetClampedToScreen(true)
	f:SetScript("OnDragStart", f.StartMoving)
	f:SetScript("OnDragStop", function(self) self:StopMovingOrSizing(); UI.SavePos(self) end)
	return f
end

-- Window positions live in NoobQuestDB.framePos[name] so a dragged window stays put across /reload and restarts.
-- SetUserPlaced(false): we restore it ourselves, the client's layout cache must not fight us.
function UI.SavePos(f)
	local name = f:GetName()
	if not name or not EQ.db then return end
	local point, _, relPoint, x, y = f:GetPoint(1)
	if not point then return end
	EQ.db.framePos = EQ.db.framePos or {}
	EQ.db.framePos[name] = { point, relPoint, x, y }
	if f.SetUserPlaced then f:SetUserPlaced(false) end
end

-- Puts the window where the player last left it; false when there is nothing saved (caller uses its default spot).
local function restorePos(f)
	local p = EQ.db and EQ.db.framePos and EQ.db.framePos[f:GetName()]
	if type(p) ~= "table" or not p[1] then return false end
	f:ClearAllPoints()
	f:SetPoint(p[1], UIParent, p[2] or p[1], p[3] or 0, p[4] or 0)
	return true
end

local function button(parent, text, w, onClick)
	local b = CreateFrame("Button", nil, parent, "UIPanelButtonTemplate")
	b:SetSize(w, 20); b:SetText(text)
	b:SetScript("OnClick", onClick)
	return b
end

local function text(parent, font, justify)
	local fs = parent:CreateFontString(nil, "OVERLAY", font or "GameFontHighlightSmall")
	fs:SetJustifyH(justify or "LEFT"); fs:SetWordWrap(true)
	return fs
end

-- ------------------------------------------------------------------ quest links
-- Quest names in the windows are the game's quest links: hover shows the quest tooltip, click opens it, shift-click
-- puts the link in the chat box (like the quest log and chat do).
local function questTooltipFallback(id)
	local q = EQ.Q[id]
	local F = EQ.F
	GameTooltip:SetText((q and q[F.NAME]) or ("Quest " .. id), 1, 0.82, 0)
	if q then GameTooltip:AddLine("Level " .. tostring(q[F.QL]) .. " (requires " .. tostring(q[F.RL]) .. ")", 1, 1, 1) end
	local prog = EQ.state.progress and EQ.state.progress[id]
	if EQ.state.logDone and EQ.state.logDone[id] then
		GameTooltip:AddLine("Ready to turn in", 0, 1, 0)
	elseif prog and #prog > 0 then
		for _, o in ipairs(prog) do
			local c = o.finished and 0.5 or 1
			GameTooltip:AddLine(o.text, c, c, c)
		end
	elseif q and q[F.TEXT] and q[F.TEXT] ~= "" then
		GameTooltip:AddLine(q[F.TEXT], 1, 1, 1, true)
	end
end

local function linkEnter(self, link)
	if GameTooltip:IsForbidden() then return end
	GameTooltip:SetOwner(self, "ANCHOR_CURSOR")
	local ok = pcall(GameTooltip.SetHyperlink, GameTooltip, link)
	if not ok or GameTooltip:NumLines() == 0 then
		local id = tonumber(tostring(link):match("^quest:(%d+)"))
		if not id then GameTooltip:Hide(); return end
		questTooltipFallback(id)
	end
	GameTooltip:Show()
end
local function linkLeave() GameTooltip:Hide() end
local function linkClick(self, link, text, button)
	-- shift-click with the chat box open: insert the link; otherwise the game's own handling (quest tooltip)
	if IsModifiedClick and IsModifiedClick("CHATLINK") and ChatEdit_InsertLink and ChatEdit_InsertLink(text) then return end
	pcall(SetItemRef, link, text, button, self)
end

local function enableLinks(f)
	f:SetHyperlinksEnabled(true)
	f:SetScript("OnHyperlinkEnter", linkEnter)
	f:SetScript("OnHyperlinkLeave", linkLeave)
	f:SetScript("OnHyperlinkClick", linkClick)
end

-- ------------------------------------------------------------------ main window
local main, lines, status, title
-- Each step line: a small secure button holding the verb ("Accept", "Turn in", "Kill" ...) and the rest of the text
-- beside it. Clicking the verb runs /cleartarget, /targetexact <NPC> (each name) and /tm !N (star for quest NPCs,
-- skull for enemies) - addons cannot target or mark directly on Forever (SetRaidTarget is forbidden), a secure macro
-- on a click can. Lines sit in fixed slots: secure buttons cannot move, resize or change in combat, so their layout
-- and macros are only refreshed out of combat (texts still update).
local SLOT_H, TOP, WIDTH = 28, -42, 330
local layoutPending = false

local function lineButton(i)
	local b = CreateFrame("Button", "NoobQuestStepButton" .. i, main, "SecureActionButtonTemplate")
	b:SetPoint("TOPLEFT", main, "TOPLEFT", 10, TOP - (i - 1) * SLOT_H)
	b:SetSize(10, 14)
	if b.RegisterForClicks then b:RegisterForClicks("AnyUp", "AnyDown") end
	b.verb = b:CreateFontString(nil, "OVERLAY", i == 1 and "GameFontHighlight" or "GameFontHighlightSmall")
	b.verb:SetPoint("TOPLEFT", 0, 0); b.verb:SetJustifyH("LEFT"); b.verb:SetWordWrap(false)
	local hl = b:CreateTexture(nil, "HIGHLIGHT")
	hl:SetAllPoints(true); hl:SetColorTexture(1, 1, 1, 0.15)
	b:SetScript("OnEnter", function(self)
		if not self.who then return end
		GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
		GameTooltip:SetText(self.tip or ("Target and mark: " .. self.who:gsub(";", " / ")), 1, 1, 1)
		GameTooltip:Show()
	end)
	b:SetScript("OnLeave", function() GameTooltip:Hide() end)
	-- objects cannot be targeted: the click points the arrow at the nearest spawn (insecure hook after the click)
	b:HookScript("OnClick", function(self) if self.objStep then EQ.Guide.NavigateNearest(self.objStep) end end)
	b.rest = main:CreateFontString(nil, "OVERLAY", i == 1 and "GameFontHighlight" or "GameFontHighlightSmall")
	b.rest:SetJustifyH("LEFT"); b.rest:SetJustifyV("TOP"); b.rest:SetWordWrap(true)
	if b.rest.SetMaxLines then b.rest:SetMaxLines(2) end
	return b
end

local function buildMain()
	main = panel("NoobQuestFrame", WIDTH + 20, 120 + 10 * SLOT_H)
	if not restorePos(main) then main:SetPoint("RIGHT", UIParent, "RIGHT", -60, 60) end
	enableLinks(main)
	-- a frame holding secure buttons cannot be moved in combat
	main:SetScript("OnDragStart", function(self) if not InCombatLockdown() then self:StartMoving() end end)
	title = text(main, "GameFontNormal")
	title:SetPoint("TOPLEFT", 10, -8); title:SetText("NoobQuest")
	status = text(main, "GameFontDisableSmall")
	status:SetPoint("TOPLEFT", 10, -24); status:SetWidth(WIDTH)
	lines = {}
	for i = 1, 10 do lines[i] = lineButton(i) end
	local skip = button(main, "Skip", 52, function() EQ.Guide.Skip() end)
	skip:SetPoint("BOTTOMLEFT", 8, 8)
	local reroute = button(main, "Re-route", 72, function() EQ.Guide.ForceReroute() end)
	reroute:SetPoint("LEFT", skip, "RIGHT", 4, 0)
	local cached = button(main, "Guide", 54, function() EQ.Guide.UseCached() end)
	cached:SetPoint("LEFT", reroute, "RIGHT", 4, 0)
	local quests = button(main, "Quests", 62, function() UI.ToggleQuests() end)
	quests:SetPoint("LEFT", cached, "RIGHT", 4, 0)
	local opts = button(main, "Settings", 70, function() UI.ToggleSettings() end)
	opts:SetPoint("LEFT", quests, "RIGHT", 4, 0)
end

local function hearthText()
	local st = EQ.state
	local name = st.bindName or "?"
	if st.hsReady then return "Hearth: " .. name .. " (ready)" end
	local left = (st.hsReadyAt or 0) - GetTime()
	return "Hearth: " .. name .. " (" .. math.max(0, math.ceil(left / 60)) .. " min)"
end

function UI.Update()
	if UI.UpdateQuests then UI.UpdateQuests() end
	if not main or not main:IsShown() then return end
	local G = EQ.Guide
	local lv = EQ.state.level or 1
	local P = EQ.Router.progress
	status:SetText(string.format("Level %.2f  |  %s  |  %s", lv, hearthText(),
		G.mode == "cached" and "guide route" or "live route"))
	if EQ.Router.Busy() and P then
		-- planning: say what it is doing and how far along
		UI.SetLine(1, nil, string.format("Planning your route... %d%%", math.floor((P[2] or 0) * 100)))
		UI.SetLine(2, nil, "   " .. (P[1] or "") .. (EQ.Router.stage and ("  [" .. EQ.Router.stage .. "]") or ""))
		for i = 3, #lines do UI.SetLine(i, nil, nil) end
		return
	end
	local n = math.min(#lines, EQ.db.maxSteps)
	local shown, seenObj, k = {}, {}, 1
	-- the route to the current step takes a flight: that is what to do first, so it goes on top
	local fly = G.FlightLine and G.FlightLine()
	if fly then shown[1] = fly end
	while #shown < n and G.steps[k] do
		local s = G.steps[k]
		local key = s[1] == EQ.STEP.OBJ and (s[2] .. ":" .. tostring(s[15] or "") .. ":" .. tostring(s[16] or "")) -- one line per objective / sub-step
		if not (key and seenObj[key]) then shown[#shown + 1] = s end
		if key then seenObj[key] = true end
		k = k + 1
	end
	for i = 1, #lines do
		local s = shown[i]
		if s then
			local verb, rest = G.Parts(s)
			local who, hostile = G.Target(s)
			UI.SetLine(i, s, rest, verb, who, hostile)
		else
			UI.SetLine(i, nil, nil)
		end
	end
	if not G.steps[1] then UI.SetLine(1, nil, EQ.Router.Busy() and "Planning your route..." or "No step yet - press Re-route") end
end

-- one line: verb (a link-coloured secure button when there is an NPC to target) + rest of the text
local LINK, PLAIN = "|cff66bbff", "|cffffffff"
function UI.SetLine(i, s, rest, verb, who, hostile)
	local b = lines[i]
	local prefix = (i == 1 and "> " or "")
	local clickable = who or (s and s[1] == EQ.STEP.ACCEPT and s[22] and s[22] ~= 0) or (s and EQ.Guide.ObjectSpots(s))
	b.verb:SetText(verb and (prefix .. (clickable and LINK or PLAIN) .. verb .. "|r") or prefix)
	b.rest:SetText(rest or "")
	if InCombatLockdown() then layoutPending = true; return end   -- secure button: size and macro after combat
	local w = verb and (b.verb:GetStringWidth() + 2) or (prefix ~= "" and b.verb:GetStringWidth() or 1)
	b:SetSize(math.max(w, 1), 14)
	b.rest:ClearAllPoints()
	b.rest:SetPoint("TOPLEFT", main, "TOPLEFT", 10 + w + (verb and 3 or 0), TOP - (i - 1) * SLOT_H)
	b.rest:SetWidth(WIDTH - w - 3)
	b.who, b.tip, b.objStep = who, nil, nil
	local item = s and s[1] == EQ.STEP.ACCEPT and s[22] and s[22] ~= 0 and s[22]
	local spots, oname = nil, nil
	if s and not who and not item then spots, oname = EQ.Guide.ObjectSpots(s) end
	if item then
		-- quest started by an item in the bags: the click uses it (the quest window opens, auto-accept takes it)
		b:SetAttribute("type", "item")
		b:SetAttribute("item", "item:" .. item)
		b.who, b.tip = "item", "Use the item to start the quest"
		b:EnableMouse(true)
	elseif spots then
		b:SetAttribute("type", nil)
		b.objStep, b.who, b.tip = s, "object", "Point the arrow at the nearest " .. tostring(oname)
		b:EnableMouse(true)
	elseif who then
		local macro = "/cleartarget"
		for name in who:gmatch("[^;]+") do macro = macro .. "\n/targetexact " .. name end
		macro = macro .. "\n/tm !" .. (hostile and 8 or 1)   -- skull on enemies, star on quest NPCs; ! = set, not toggle
		b:SetAttribute("type", "macro")
		b:SetAttribute("macrotext", macro)
		b:EnableMouse(true)
	else
		b:SetAttribute("type", nil)
		b:EnableMouse(false)
	end
	if rest or verb then b:Show() else b:Hide() end
end

-- secure buttons were not touched in combat: lay them out now
local regen = CreateFrame("Frame")
regen:RegisterEvent("PLAYER_REGEN_ENABLED")
regen:SetScript("OnEvent", function() if layoutPending then layoutPending = false; UI.Update() end end)

function UI.Toggle()
	if InCombatLockdown() then EQ.Print("the window can be shown or hidden after combat"); return end
	if not main then buildMain() end
	if main:IsShown() then main:Hide(); EQ.db.hidden = true else main:Show(); EQ.db.hidden = false; UI.Update() end
end

-- ------------------------------------------------------------------ quest log panel
-- Every quest in the log as a quest link, in plan order, with what the plan does with it.
local qpanel, qrows, qtitle
local QROW_H, QWIDTH = 15, 300
local WHY = { value = "not worth it now", unsafe = "unsafe for you", place = "no known location",
	hardcore = "means dying", rep = "reputation", repconflict = "reputation conflict", repneed = "needs reputation" }

local function buildQuests()
	qpanel = panel("NoobQuestQuests", QWIDTH + 20, 60)
	if not restorePos(qpanel) then qpanel:SetPoint("TOPRIGHT", main, "TOPLEFT", -4, 0) end
	qpanel:Hide()   -- new frames start shown; the toggle shows it
	enableLinks(qpanel)
	qtitle = text(qpanel, "GameFontNormal")
	qtitle:SetPoint("TOPLEFT", 10, -8)
	local hint = text(qpanel, "GameFontDisableSmall")
	hint:SetPoint("TOPLEFT", 10, -24); hint:SetText("Hover for details, shift-click to link in chat")
	qrows = {}
	local close = CreateFrame("Button", nil, qpanel, "UIPanelCloseButton")
	close:SetPoint("TOPRIGHT", 2, 2)
	close:SetScript("OnClick", function() qpanel:Hide() end)
end

local function questRow(i)
	if not qrows[i] then
		local fs = text(qpanel)
		fs:SetPoint("TOPLEFT", 10, -42 - (i - 1) * QROW_H); fs:SetWidth(QWIDTH); fs:SetWordWrap(false)
		qrows[i] = fs
	end
	return qrows[i]
end

function UI.UpdateQuests()
	if not qpanel or not qpanel:IsShown() then return end
	local st, G, STEP = EQ.state, EQ.Guide, EQ.STEP
	local first = {}   -- quest -> its first step in the plan
	for k, s in ipairs(G.steps or {}) do
		local t = s[1]
		if (t == STEP.ACCEPT or t == STEP.OBJ or t == STEP.TURNIN) and not first[s[2]] then first[s[2]] = k end
	end
	local why = {}
	for _, d in ipairs(EQ.Router.dropped or {}) do why[d[1]] = d[2] end
	local ids = {}
	for id in pairs(st.log or {}) do ids[#ids + 1] = id end
	table.sort(ids, function(a, b)
		local fa, fb = first[a] or 1e9, first[b] or 1e9
		if fa ~= fb then return fa < fb end
		return a < b
	end)
	for i, id in ipairs(ids) do
		local note
		if st.logDone and st.logDone[id] then note = "|cff00ff00ready to turn in|r"
		elseif EQ.char.skipped and EQ.char.skipped[id] then note = "|cff999999skipped|r"
		elseif first[id] then note = "|cff999999step " .. first[id] .. "|r"
		elseif why[id] then note = "|cffff8040" .. (WHY[why[id]] or why[id]) .. "|r"
		else note = "|cff999999not planned|r" end
		if st.logDone and st.logDone[id] and first[id] then note = note .. " |cff999999(step " .. first[id] .. ")|r" end
		local fs = questRow(i)
		fs:SetText(G.QuestLink(id) .. "  " .. note)
		fs:Show()
	end
	for i = #ids + 1, #qrows do qrows[i]:Hide() end
	qtitle:SetText(string.format("Quest log (%d/%d)", st.logCount or #ids, EQ.db.logcap or 40))
	qpanel:SetHeight(50 + math.max(1, #ids) * QROW_H)
end

function UI.ToggleQuests()
	if not main then buildMain() end
	if not qpanel then buildQuests() end
	if qpanel:IsShown() then qpanel:Hide() else qpanel:Show(); UI.UpdateQuests() end
end

-- ------------------------------------------------------------------ settings window
local settings
local SLIDERS = {
	{ "above", "Monsters may be above me by", 0, 3, 1 },
	{ "below", "Monsters at most this far below me", 2, 15, 1 },
	{ "guard", "Count monsters within (yards) of objectives", 0, 40, 5 },
	{ "preferLo", "Preferred band: from this many below", 0, 6, 1 },
	{ "preferHi", "Preferred band: to this many below", 0, 8, 1 },
	{ "lookahead", "Plan ahead (quests)", 20, 300, 10 },
	{ "horizon", "Plan at most (minutes)", 60, 1440, 60 },
	{ "minVsGrind", "Skip quests paying under this % of grinding XP/min", 0, 100, 5 },
	{ "avoidDanger", "Avoid dangerous areas (0 off, 1 light, 2 medium, 3 strong)", 0, 3, 1 },
	{ "homeUntil", "Stay in safe nearby zones until level", 0, 20, 1 },
	{ "safeMargin", "Safe zone: minimum level at most mine +", 0, 10, 1 },
	{ "logcap", "Quest log size (abandon suggestions when full)", 5, 40, 1 },
	{ "maxSteps", "Steps shown", 3, 10, 1 },
}
local CHECKS = {
	{ "loosen", "Loosen rules before grinding" },
	{ "autoQuests", "Accept and turn in quests automatically (hold Ctrl to pause)" },
	{ "autoEscort", "Also accept escort quests automatically" },
	{ "includeElite", "Include elite/group quests (elite targets, elite packs or bosses near objectives)" },
	{ "includeDungeons", "Include dungeon quests (one run does all of a dungeon's quests; /reload for the guide route)" },
	{ "useCached", "Follow the precomputed route when it fits" },
	{ "autoNav", "Point the navigation arrow at the current step" },
}

local function buildSettings()
	settings = panel("NoobQuestSettings", 360, 120 + #SLIDERS * 44 + #CHECKS * 26)
	if not restorePos(settings) then settings:SetPoint("CENTER") end
	settings:SetFrameStrata("DIALOG")
	settings:Hide()   -- new frames start shown; the toggle shows it
	local t = text(settings, "GameFontNormal"); t:SetPoint("TOPLEFT", 12, -10); t:SetText("NoobQuest settings")
	local y = -40
	for _, def in ipairs(SLIDERS) do
		local key, label, lo, hi, step = def[1], def[2], def[3], def[4], def[5]
		local fs = text(settings); fs:SetPoint("TOPLEFT", 14, y); fs:SetWidth(330)
		local s = CreateFrame("Slider", nil, settings, "OptionsSliderTemplate")
		s:SetPoint("TOPLEFT", 16, y - 16); s:SetWidth(300)
		s:SetMinMaxValues(lo, hi); s:SetValueStep(step); s:SetObeyStepOnDrag(true)
		s:SetValue(EQ.db[key])
		local function label2(v) fs:SetText(label .. ": |cffffff00" .. v .. "|r") end
		label2(EQ.db[key])
		s:SetScript("OnValueChanged", function(_, v)
			v = math.floor(v + 0.5); EQ.db[key] = v; label2(v)
		end)
		y = y - 44
	end
	for _, def in ipairs(CHECKS) do
		local key, label = def[1], def[2]
		local c = CreateFrame("CheckButton", nil, settings, "UICheckButtonTemplate")
		c:SetPoint("TOPLEFT", 12, y); c:SetSize(24, 24)
		c:SetChecked(EQ.db[key])
		local fs = text(settings); fs:SetPoint("LEFT", c, "RIGHT", 4, 0); fs:SetText(label)
		c:SetScript("OnClick", function(self) EQ.db[key] = self:GetChecked() and true or false end)
		y = y - 26
	end
	local apply = button(settings, "Apply and re-route", 140, function() settings:Hide(); EQ.Guide.ForceReroute() end)
	apply:SetPoint("BOTTOMLEFT", 12, 10)
	local close = button(settings, "Close", 70, function() settings:Hide() end)
	close:SetPoint("BOTTOMRIGHT", -12, 10)
end

function UI.ToggleSettings()
	if not settings then buildSettings() end
	if settings:IsShown() then settings:Hide() else settings:Show() end
end

-- ------------------------------------------------------------------ slash commands
-- "/eq" is Blizzard's secure shortcut for /equip, and secure commands always run first, so an addon can never own it.
SLASH_NOOBQUEST1, SLASH_NOOBQUEST2, SLASH_NOOBQUEST3 = "/noobquest", "/nq", "/noobq"
local SLASHES = { "/noobquest", "/nq", "/noobq" }
SlashCmdList.NOOBQUEST = function(msg)
	msg = (msg or ""):lower()
	if msg == "config" or msg == "settings" or msg == "options" then UI.ToggleSettings()
	elseif msg == "reroute" then EQ.Guide.ForceReroute()
	elseif msg == "debug" then EQ.db.debugRoute = not EQ.db.debugRoute; EQ.Print("route debug lines " .. (EQ.db.debugRoute and "on" or "off"))
	elseif msg == "dump" then EQ.Dump("manual"); EQ.Print("state saved - /reload to write it to SavedVariables")
	elseif msg == "quests" or msg == "log" then UI.ToggleQuests()
	elseif msg == "skip" then EQ.Guide.Skip()
	elseif msg == "guide" then EQ.Guide.UseCached()
	elseif msg == "reset" then EQ.char.skipped = {}; EQ.char.routeIndex = 1; EQ.Guide.UseCached(); EQ.Print("skips and route position reset")
	else UI.Toggle() end
end

-- ------------------------------------------------------------------ Options > AddOns page
local function buildOptionsPage()
	local o = CreateFrame("Frame")
	o.name = "NoobQuest"
	local t = text(o, "GameFontNormalLarge"); t:SetPoint("TOPLEFT", 16, -16); t:SetText("NoobQuest")
	local d = text(o, "GameFontHighlight"); d:SetPoint("TOPLEFT", t, "BOTTOMLEFT", 0, -8); d:SetWidth(560)
	d:SetText("Safety-first leveling router: picks, orders and re-routes quests for you.\n\n" ..
		"Commands: /noobquest, /nq or /noobq (window), /nq config, /nq reroute, /nq skip, /nq guide, /nq reset, /nq debug, /nq quests.\n" ..
		"(/eq is the game's own shortcut for /equip, so it cannot open NoobQuest.)")
	local b1 = button(o, "Show / hide the NoobQuest window", 240, function() UI.Toggle() end)
	b1:SetPoint("TOPLEFT", d, "BOTTOMLEFT", 0, -16)
	local b2 = button(o, "Open NoobQuest settings", 240, function() UI.ToggleSettings() end)
	b2:SetPoint("TOPLEFT", b1, "BOTTOMLEFT", 0, -8)
	local b3 = button(o, "Re-route now", 240, function() EQ.Guide.ForceReroute() end)
	b3:SetPoint("TOPLEFT", b2, "BOTTOMLEFT", 0, -8)
	if Settings and Settings.RegisterCanvasLayoutCategory and Settings.RegisterAddOnCategory then
		local ok, category = pcall(Settings.RegisterCanvasLayoutCategory, o, "NoobQuest")
		if ok and category then pcall(Settings.RegisterAddOnCategory, category) end
	elseif InterfaceOptions_AddCategory then
		pcall(InterfaceOptions_AddCategory, o)
	end
end
buildOptionsPage()

-- show the window on login unless the player hid it
local f = CreateFrame("Frame")
f:RegisterEvent("PLAYER_ENTERING_WORLD")
local warned
f:SetScript("OnEvent", function()
	if not EQ.db then return end
	if not warned then
		warned = true
		-- tell the player if a built-in (secure) command shadows one of ours
		for _, cmd in ipairs(SLASHES) do
			local ok, taken = pcall(IsSecureCmd, cmd)
			if ok and taken then EQ.Print(cmd .. " is taken by the game - use /noobquest") end
		end
	end
	if not main then buildMain() end
	if EQ.db.hidden then main:Hide() else main:Show(); UI.Update() end
end)
