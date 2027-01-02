-- NoobQuest UI: step window, settings window, slash commands (/eq, /noobquest).
local NQ = NoobQuest
local UI = {}
NQ.UI = UI

-- One flat look for every NoobQuest window: nearly opaque dark panel, 1-pixel square border, a darker header band
-- with a thin accent line under it, a footer band with flat buttons. Only plain colour textures and the game's fonts.
local WHITE = "Interface\\Buttons\\WHITE8X8"
local C = {
	bg = { 0.067, 0.071, 0.078, 0.97 }, header = { 0.094, 0.098, 0.110, 1 }, border = { 0.20, 0.21, 0.23, 1 },
	row = { 1, 1, 1, 0.035 }, track = { 0.20, 0.21, 0.23, 1 }, knobOff = { 0.55, 0.56, 0.58, 1 },
	accent = { 1.00, 0.76, 0.25, 1 }, dim = { 0.60, 0.61, 0.64 }, button = { 0.14, 0.145, 0.16, 1 },
}
local ACCENT_HEX = "|cffffc240"
local WARN_ART = "Interface\\AddOns\\NoobQuest\\media\\Warning"   -- tools/make_media.py

local function tex(parent, layer, color)
	local t = parent:CreateTexture(nil, layer or "BACKGROUND")
	t:SetColorTexture(color[1], color[2], color[3], color[4] or 1)
	return t
end

local function flatBackdrop(f, bg, border)
	f:SetBackdrop({ bgFile = WHITE, edgeFile = WHITE, edgeSize = 1 })
	f:SetBackdropColor(bg[1], bg[2], bg[3], bg[4] or 1)
	f:SetBackdropBorderColor(border[1], border[2], border[3], border[4] or 1)
end

local function flatButton(parent, label, w, primary, onClick)
	local b = CreateFrame("Button", nil, parent, "BackdropTemplate")
	b:SetSize(w, 26)
	flatBackdrop(b, primary and C.accent or C.button, primary and C.accent or C.border)
	local fs = b:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
	fs:SetPoint("CENTER"); fs:SetText(label)
	if primary then fs:SetTextColor(0.08, 0.08, 0.08) end
	local hl = b:CreateTexture(nil, "HIGHLIGHT"); hl:SetAllPoints(true); hl:SetColorTexture(1, 1, 1, 0.12)
	b:SetScript("OnClick", onClick)
	return b
end

-- header band: darker strip across the top, thin accent line under it, an X on the right when onClose is given
local function headerBand(f, h, onClose)
	local head = CreateFrame("Frame", nil, f)
	head:SetPoint("TOPLEFT", 1, -1); head:SetPoint("TOPRIGHT", -1, -1); head:SetHeight(h)
	tex(head, "BACKGROUND", C.header):SetAllPoints(true)
	local sep = tex(head, "ARTWORK", C.accent); sep:SetHeight(1); sep:SetAlpha(0.7)
	sep:SetPoint("BOTTOMLEFT", 0, 0); sep:SetPoint("BOTTOMRIGHT", 0, 0)
	if onClose then
		local x = CreateFrame("Button", nil, head)
		x:SetSize(h - 10, h - 10); x:SetPoint("RIGHT", -5, 0)
		local xs = x:CreateFontString(nil, "OVERLAY", "GameFontHighlightLarge"); xs:SetPoint("CENTER"); xs:SetText("x")
		xs:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
		local xhl = x:CreateTexture(nil, "HIGHLIGHT"); xhl:SetAllPoints(true); xhl:SetColorTexture(1, 1, 1, 0.08)
		x:SetScript("OnEnter", function() xs:SetTextColor(1, 1, 1) end)
		x:SetScript("OnLeave", function() xs:SetTextColor(C.dim[1], C.dim[2], C.dim[3]) end)
		x:SetScript("OnClick", onClose)
	end
	return head
end

-- footer band: darker strip across the bottom with a border-coloured line on top (holds the flat buttons)
local function footerBand(f, h)
	local foot = CreateFrame("Frame", nil, f)
	foot:SetPoint("BOTTOMLEFT", 1, 1); foot:SetPoint("BOTTOMRIGHT", -1, 1); foot:SetHeight(h)
	tex(foot, "BACKGROUND", C.header):SetAllPoints(true)
	local sep = tex(foot, "ARTWORK", C.border); sep:SetHeight(1)
	sep:SetPoint("TOPLEFT", 0, 0); sep:SetPoint("TOPRIGHT", 0, 0)
	return foot
end

-- scrolling body between a header and a footer, with a thin scroll bar on the right (hidden when everything
-- fits) and the mouse wheel; scroll:SetContentHeight(h) after filling the content frame
local function scrollArea(f, top, bottom, viewH, pad)
	local scroll = CreateFrame("ScrollFrame", nil, f)
	scroll:SetPoint("TOPLEFT", pad, -top); scroll:SetPoint("BOTTOMRIGHT", -(pad + 12), bottom)
	local content = CreateFrame("Frame", nil, scroll)
	scroll:SetScrollChild(content)
	local bar = CreateFrame("Slider", nil, f)
	bar:SetOrientation("VERTICAL"); bar:SetWidth(6)
	bar:SetPoint("TOPRIGHT", f, "TOPRIGHT", -pad + 4, -(top + 7))
	bar:SetPoint("BOTTOMRIGHT", f, "BOTTOMRIGHT", -pad + 4, bottom + 7)
	local track = tex(bar, "BACKGROUND", C.track); track:SetAllPoints(true); track:SetAlpha(0.6)
	local thumb = tex(bar, "OVERLAY", C.accent); thumb:SetAlpha(0.8); thumb:SetSize(6, 28)
	bar:SetThumbTexture(thumb)
	bar:SetValueStep(1); bar:SetMinMaxValues(0, 0); bar:SetValue(0)
	local range = 0
	bar:SetScript("OnValueChanged", function(_, v)
		scroll:SetVerticalScroll(v)
		if scroll.OnScrolled then scroll.OnScrolled(v) end   -- virtual lists move their rows onto the lines in view
	end)
	scroll:EnableMouseWheel(true)
	scroll:SetScript("OnMouseWheel", function(_, delta)
		bar:SetValue(math.max(0, math.min(range, (bar:GetValue() or 0) - delta * 48)))
	end)
	function scroll.SetContentHeight(_, h)
		content:SetHeight(h)
		range = math.max(0, h - viewH)
		thumb:SetHeight(math.max(28, (viewH - 16) * viewH / math.max(h, 1)))
		bar:SetMinMaxValues(0, range)
		if (bar:GetValue() or 0) > range then bar:SetValue(range) end
		if range <= 0 then bar:Hide() else bar:Show() end
	end
	function scroll.ScrollToTop() bar:SetValue(0) end
	function scroll.ScrollTo(v) bar:SetValue(math.max(0, math.min(range, v))) end
	return scroll, content
end

local function panel(name, w, h)
	local f = CreateFrame("Frame", name, UIParent, "BackdropTemplate")
	f:SetSize(w, h)
	flatBackdrop(f, C.bg, C.border)
	f:SetMovable(true); f:EnableMouse(true); f:RegisterForDrag("LeftButton"); f:SetClampedToScreen(true)
	f:SetScript("OnDragStart", f.StartMoving)
	f:SetScript("OnDragStop", function(self) self:StopMovingOrSizing(); UI.SavePos(self) end)
	return f
end

-- Window positions live in NQ.db.framePos[name] (per character) so a dragged window stays put across /reload and restarts.
-- SetUserPlaced(false): we restore it ourselves, the client's layout cache must not fight us.
function UI.SavePos(f)
	local name = f:GetName()
	if not name or not NQ.db then return end
	local point, _, relPoint, x, y = f:GetPoint(1)
	if not point then return end
	NQ.db.framePos = NQ.db.framePos or {}
	NQ.db.framePos[name] = { point, relPoint, x, y }
	if f.SetUserPlaced then f:SetUserPlaced(false) end
end

-- Puts the window where the player last left it; false when there is nothing saved (caller uses its default spot).
local function restorePos(f)
	local p = NQ.db and NQ.db.framePos and NQ.db.framePos[f:GetName()]
	if type(p) ~= "table" or not p[1] then return false end
	f:ClearAllPoints()
	f:SetPoint(p[1], UIParent, p[2] or p[1], p[3] or 0, p[4] or 0)
	return true
end

-- a frame named in UISpecialFrames is hidden by Escape; listed or not
local function escapeCloses(name, on)
	if not UISpecialFrames then return end
	for i = #UISpecialFrames, 1, -1 do if UISpecialFrames[i] == name then tremove(UISpecialFrames, i) end end
	if on then tinsert(UISpecialFrames, name) end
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
	local q = NQ.Q[id]
	local F = NQ.F
	GameTooltip:SetText((q and q[F.NAME]) or ("Quest " .. id), 1, 0.82, 0)
	if q then GameTooltip:AddLine("Level " .. tostring(q[F.QL]) .. " (requires " .. tostring(q[F.RL]) .. ")", 1, 1, 1) end
	local prog = NQ.state.progress and NQ.state.progress[id]
	if NQ.state.logDone and NQ.state.logDone[id] then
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
	local chainOf = tonumber(tostring(link):match("^nqchain:(%d+)"))   -- the chain mark after a quest (full route)
	if chainOf then
		local ids = UI.Chain(chainOf) or {}
		GameTooltip:SetText("Quest chain", C.accent[1], C.accent[2], C.accent[3])
		local at = 0
		for k, id in ipairs(ids) do if id == chainOf then at = k end end
		GameTooltip:AddLine(string.format("Quest %d of %d in its chain", at, #ids), 1, 1, 1)
		GameTooltip:AddLine("Click to see the whole chain", C.dim[1], C.dim[2], C.dim[3])
		GameTooltip:Show()
		return
	end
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
	local chainOf = tonumber(tostring(link):match("^nqchain:(%d+)"))
	if chainOf then UI.ShowChain(chainOf); return end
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
-- one line per objective / sub-step: an objective's later visits (the route comes back to it) share this key
local function objKey(s)
	return s[1] == NQ.STEP.OBJ and (s[2] .. ":" .. tostring(s[15] or "") .. ":" .. tostring(s[16] or ""))
end

local main, lines, status, title
-- Each step line: a small secure button holding the verb ("Accept", "Turn in", "Kill" ...) and the rest of the text
-- beside it. Clicking the verb runs /cleartarget, /targetexact <NPC> (each name) and /tm !N (star for quest NPCs,
-- skull for enemies) - addons cannot target or mark directly on Forever (SetRaidTarget is forbidden), a secure macro
-- on a click can. Lines sit in fixed slots: secure buttons cannot move, resize or change in combat, so their layout
-- and macros are only refreshed out of combat (texts still update).
local SLOT_H, TOP, WIDTH, MAIN_HEAD, MAIN_FOOT = 28, -48, 330, 40, 38
local layoutPending = false
UI.ITEM_SIZE = 20   -- a step's item button (UI.SetLine), left of the verb (a field: UI.lua is at Lua's 200-locals limit)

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
	b:HookScript("OnClick", function(self) if self.objStep then NQ.Guide.NavigateNearest(self.objStep) end end)
	b.rest = main:CreateFontString(nil, "OVERLAY", i == 1 and "GameFontHighlight" or "GameFontHighlightSmall")
	b.rest:SetJustifyH("LEFT"); b.rest:SetJustifyV("TOP"); b.rest:SetWordWrap(true)
	if b.rest.SetMaxLines then b.rest:SetMaxLines(2) end
	-- the item the step uses, as a square icon button left of the verb (like Questie's tracker): click uses it,
	-- hover shows the item, a cooldown spiral and the count in the bags (greyed when none)
	local ib = CreateFrame("Button", "NoobQuestStepItem" .. i, main, "SecureActionButtonTemplate")
	ib:SetSize(UI.ITEM_SIZE, UI.ITEM_SIZE)
	ib:SetPoint("TOPLEFT", main, "TOPLEFT", 10, TOP - (i - 1) * SLOT_H + 3)
	if ib.RegisterForClicks then ib:RegisterForClicks("AnyUp", "AnyDown") end
	tex(ib, "BACKGROUND", C.border):SetAllPoints(true)
	ib.icon = ib:CreateTexture(nil, "ARTWORK")
	ib.icon:SetPoint("TOPLEFT", 1, -1); ib.icon:SetPoint("BOTTOMRIGHT", -1, 1)
	ib.icon:SetTexCoord(0.08, 0.92, 0.08, 0.92)
	ib.cd = CreateFrame("Cooldown", nil, ib, "CooldownFrameTemplate")
	ib.cd:SetAllPoints(ib.icon)
	ib.count = ib:CreateFontString(nil, "OVERLAY", "NumberFontNormalSmall")
	ib.count:SetPoint("BOTTOMRIGHT", 1, 0)
	local ihl = ib:CreateTexture(nil, "HIGHLIGHT"); ihl:SetAllPoints(ib.icon); ihl:SetColorTexture(1, 1, 1, 0.2)
	ib:SetScript("OnEnter", function(self)
		if not self.itemID then return end
		GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
		GameTooltip:SetItemByID(self.itemID)
		GameTooltip:Show()
	end)
	ib:SetScript("OnLeave", function() GameTooltip:Hide() end)
	ib:Hide()
	b.item = ib
	return b
end

-- icon, count and cooldown of a line's item button (not secure: also fine in combat)
function UI.ItemIcon(id)
	if C_Item and C_Item.GetItemIconByID then
		local ok, icon = pcall(C_Item.GetItemIconByID, id)
		if ok and icon then return icon end
	end
	return "Interface\\Icons\\INV_Misc_QuestionMark"
end

function UI.RefreshItem(ib)
	local id = ib.itemID
	if not id then return end
	ib.icon:SetTexture(UI.ItemIcon(id))
	local n = NQ.ItemCount and NQ.ItemCount(id) or 0
	ib.count:SetText(n > 1 and n or "")
	ib.icon:SetDesaturated(n == 0 or ib.off)
	ib.icon:SetAlpha((n == 0 or ib.off) and 0.6 or 1)
	if C_Container and C_Container.GetItemCooldown then
		local start, dur, enable = C_Container.GetItemCooldown(id)
		if start and dur and dur > 1.5 and enable ~= 0 and enable ~= false then ib.cd:SetCooldown(start, dur) else ib.cd:Clear() end
	end
end

local function buildMain()
	main = panel("NoobQuestFrame", WIDTH + 20, 120 + 10 * SLOT_H)
	if not restorePos(main) then main:SetPoint("RIGHT", UIParent, "RIGHT", -60, 60) end
	enableLinks(main)
	-- a frame holding secure buttons cannot be moved in combat
	main:SetScript("OnDragStart", function(self) if not InCombatLockdown() then self:StartMoving() end end)
	local head = headerBand(main, MAIN_HEAD, function() UI.Toggle() end)
	title = text(head, "GameFontNormalLarge")
	title:SetPoint("TOPLEFT", 9, -5); title:SetText(ACCENT_HEX .. "Noob|r|cffffffffQuest|r")
	status = text(head, "GameFontHighlightSmall")
	status:SetPoint("TOPLEFT", 9, -23); status:SetWidth(WIDTH - 24); status:SetWordWrap(false)
	status:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	lines = {}
	for i = 1, 10 do lines[i] = lineButton(i) end
	local foot = footerBand(main, MAIN_FOOT)
	local skip = flatButton(foot, "Skip", 50, false, function() NQ.Guide.Skip() end)
	skip:SetPoint("LEFT", 8, 0)
	local reroute = flatButton(foot, "Re-route", 76, true, function() NQ.Guide.ForceReroute() end)
	reroute:SetPoint("LEFT", skip, "RIGHT", 5, 0)
	local full = flatButton(foot, "Full Route", 84, false, function() UI.ToggleRoute() end)
	full:SetPoint("LEFT", reroute, "RIGHT", 5, 0)
	local opts = flatButton(foot, "Settings", 72, false, function() UI.ToggleSettings() end)
	opts:SetPoint("LEFT", full, "RIGHT", 5, 0)
end

local function hearthText()
	local st = NQ.state
	local name = st.bindName or "?"
	if st.hsReady then return "Hearth: " .. name .. " (ready)" end
	local left = (st.hsReadyAt or 0) - GetTime()
	return "Hearth: " .. name .. " (" .. math.max(0, math.ceil(left / 60)) .. " min)"
end

-- zone name of a uiMap, from our zone table; a map we do not list (a city district, a cave) takes its parent's
local function mapZoneName(map)
	if not map then return nil end
	local z = NQ.W.zones and NQ.W.zones[map]
	if not z and C_Map and C_Map.GetMapInfo then
		local info = C_Map.GetMapInfo(map)
		z = info and NQ.W.zones and NQ.W.zones[info.parentMapID]
	end
	return z and z[6]
end

-- " (Zone)" after a step that happens in another zone than the one we stand in
local function zoneSuffix(s)
	local pos = NQ.state.pos
	local here, there = mapZoneName(pos and pos[4]), mapZoneName(s and s[3])
	if not here or not there or here == there then return "" end
	return " |cff999999(" .. there .. ")|r"
end

function UI.Update()
	if UI.UpdateQuests then UI.UpdateQuests() end
	if UI.CheckBagGlow then UI.CheckBagGlow() end
	if UI.UpdateRoute then UI.UpdateRoute() end
	if not main or not main:IsShown() then return end
	local G = NQ.Guide
	local lv = NQ.state.level or 1
	local P = NQ.Router.progress
	status:SetText(string.format("Level %.2f  |  %s", lv, hearthText()))
	local busy = NQ.Router.Busy()
	UI.firstStep = 1
	if busy and P and not G.steps[1] then
		-- planning with nothing to follow yet: say what it is doing and how far along
		UI.SetLine(1, nil, string.format("Planning your route... %d%%", math.floor((P[2] or 0) * 100)))
		UI.SetLine(2, nil, "   " .. (P[1] or "") .. (NQ.Router.stage and ("  [" .. NQ.Router.stage .. "]") or ""))
		for i = 3, #lines do UI.SetLine(i, nil, nil) end
		return
	end
	-- re-planning in the background: the current steps stay, one line on top says why and how far along
	local top = 0
	if busy and G.steps[1] then
		top = 1
		UI.firstStep = 2
		UI.SetLine(1, nil, string.format("|cffffd100%s - recalculating... %d%%|r", G.replanWhy or "Updating the route",
			math.floor(((P and P[2]) or 0) * 100)) .. (NQ.Router.stage and ("  [" .. NQ.Router.stage .. "]") or ""))
	end
	-- pinned lines (Guide.PinnedLines: crates to drop out of town, an NPC to watch for ...) while their quest is open;
	-- the click does the step's action, greyed with the reason while it cannot. The steps below (and the arrow) keep
	-- to the route.
	for _, a in ipairs(G.PinnedLines and G.PinnedLines() or {}) do
		if top >= #lines - 1 then break end
		top = top + 1
		-- no action (a text-only pin): no step either, so the click never turns into "point the arrow"
		UI.SetLine(top, a.verb and a.step or nil, a.ready and a.text or ("|cff888888" .. G.Plain(a.text) .. " - " .. a.why .. "|r"),
			a.verb, a.who, a.hostile, not a.ready)
	end
	UI.firstStep = top + 1
	local n = math.min(#lines, NQ.db.maxSteps) - top
	local shown, seenObj, k = {}, {}, 1
	-- the route to the current step takes a flight: that is what to do first, so it goes on top
	local fly = G.FlightLine and G.FlightLine()
	if fly then shown[1] = fly end
	while #shown < n and G.steps[k] do
		local s = G.steps[k]
		local key = objKey(s)
		if not (key and seenObj[key]) then shown[#shown + 1] = s end
		if key then seenObj[key] = true end
		k = k + 1
	end
	for i = 1, #lines - top do
		local s = shown[i]
		if s then
			local verb, rest = G.Parts(s)
			local who, hostile = G.Target(s)
			UI.SetLine(i + top, s, (rest or "") .. zoneSuffix(s), verb, who, hostile)
		else
			UI.SetLine(i + top, nil, nil)
		end
	end
	if not G.steps[1] then UI.SetLine(UI.firstStep, nil, NQ.Router.Busy() and "Planning your route..." or "No step yet - press Re-route") end
end

-- one line: verb (a link-coloured secure button when there is an NPC to target) + rest of the text
local LINK, PLAIN = "|cff66bbff", "|cffffffff"
local GREY = "|cff888888"
-- off: shown but not clickable (a pinned item that cannot be used right now)
function UI.SetLine(i, s, rest, verb, who, hostile, off)
	local b = lines[i]
	local prefix = (i == (UI.firstStep or 1) and "> " or "")   -- the current step (below the re-plan line if shown)
	local useID, useName = NQ.Guide.UseItem(s)
	local startItem = s and s[1] == NQ.STEP.ACCEPT and s[22] and s[22] ~= 0 and s[22]
	local shownItem = useID or startItem   -- the icon: shown greyed (not usable) on an 'off' line too
	if off then s, who, useID = nil, nil, nil end
	local clickable = who or useID or (s and s[1] == NQ.STEP.ACCEPT and s[22] and s[22] ~= 0) or (s and NQ.Guide.ObjectSpots(s))
	b.verb:SetText(verb and (prefix .. (off and GREY or clickable and LINK or PLAIN) .. verb .. "|r") or prefix)
	b.rest:SetText(rest or "")
	local ib = b.item
	if ib.itemID and ib.itemID == shownItem and ib:IsShown() then ib.off = off; UI.RefreshItem(ib) end
	if InCombatLockdown() then layoutPending = true; return end   -- secure button: size and macro after combat
	local x0 = 10
	if shownItem then
		ib.itemID, ib.off = shownItem, off
		ib:SetAttribute("type", not off and "item" or nil)
		ib:SetAttribute("item", "item:" .. shownItem)
		UI.RefreshItem(ib)
		ib:Show()
		x0 = 10 + UI.ITEM_SIZE + 4
	else
		ib.itemID = nil
		ib:SetAttribute("type", nil)
		ib:Hide()
	end
	local w = verb and (b.verb:GetStringWidth() + 2) or (prefix ~= "" and b.verb:GetStringWidth() or 1)
	b:SetSize(math.max(w, 1), 14)
	b:ClearAllPoints()
	b:SetPoint("TOPLEFT", main, "TOPLEFT", x0, TOP - (i - 1) * SLOT_H)
	b.rest:ClearAllPoints()
	b.rest:SetPoint("TOPLEFT", main, "TOPLEFT", x0 + w + (verb and 3 or 0), TOP - (i - 1) * SLOT_H)
	b.rest:SetWidth(WIDTH - w - 3 - (x0 - 10))
	b.who, b.tip, b.objStep = who, nil, nil
	local item = s and s[1] == NQ.STEP.ACCEPT and s[22] and s[22] ~= 0 and s[22]
	local spots, oname = nil, nil
	if s and not who and not item and not useID then spots, oname = NQ.Guide.ObjectSpots(s) end
	if useID then
		-- the step is done by using an item (throw the pouch, drink the sapta): the click uses it, after targeting
		-- the step's NPC when it has one (use it on that target)
		local macro = ""
		if who then
			macro = "/cleartarget"
			for name in who:gmatch("[^;]+") do macro = macro .. "\n/targetexact " .. name end
			macro = macro .. "\n/tm !" .. (hostile and 8 or 1) .. "\n"
		end
		b:SetAttribute("type", "macro")
		b:SetAttribute("macrotext", macro .. "/use item:" .. useID)
		b.tip = (who and ("Target " .. who:gsub(";", " / ") .. " and use ") or "Use ") .. (useName ~= "" and useName or "the quest item")
		b.who = b.who or "item"
		b:EnableMouse(true)
	elseif item then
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
-- the step items' counts and cooldown spirals follow the bags
regen:RegisterEvent("BAG_UPDATE_COOLDOWN")
regen:RegisterEvent("BAG_UPDATE_DELAYED")
regen:SetScript("OnEvent", function(_, event)
	if event ~= "PLAYER_REGEN_ENABLED" then
		for _, b in ipairs(lines or {}) do if b.item.itemID and b.item:IsShown() then UI.RefreshItem(b.item) end end
		return
	end
	if layoutPending then layoutPending = false; UI.Update() end
end)

function UI.Toggle()
	if InCombatLockdown() then NQ.Print("the window can be shown or hidden after combat"); return end
	if not main then buildMain() end
	if main:IsShown() then main:Hide(); NQ.db.hidden = true else main:Show(); NQ.db.hidden = false; UI.Update() end
end

-- ------------------------------------------------------------------ quest log panel
-- Every quest in the log as a quest link, in plan order, with what the plan does with it.
local qpanel, qrows, qtitle
local QROW_H, QWIDTH = 15, 300
local WHY = { value = "not worth it now", unsafe = "unsafe for you", place = "no known location",
	hardcore = "means dying", rep = "reputation", repconflict = "reputation conflict", repneed = "needs reputation",
	replong = "reputation grind too long" }

local function buildQuests()
	qpanel = panel("NoobQuestQuests", QWIDTH + 20, 60)
	if not restorePos(qpanel) then qpanel:SetPoint("TOPRIGHT", main, "TOPLEFT", -4, 0) end
	qpanel:Hide()   -- new frames start shown; the toggle shows it
	enableLinks(qpanel)
	local head = headerBand(qpanel, 38, function() qpanel:Hide() end)
	qtitle = text(head, "GameFontNormalLarge")
	qtitle:SetPoint("TOPLEFT", 9, -4)
	local hint = text(head, "GameFontHighlightSmall")
	hint:SetPoint("TOPLEFT", 9, -22); hint:SetText("Hover for details, shift-click to link in chat")
	hint:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	qrows = {}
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
	local st, G, STEP = NQ.state, NQ.Guide, NQ.STEP
	local first = {}   -- quest -> its first step in the plan
	for k, s in ipairs(G.steps or {}) do
		local t = s[1]
		if (t == STEP.ACCEPT or t == STEP.OBJ or t == STEP.TURNIN) and not first[s[2]] then first[s[2]] = k end
	end
	local why = {}
	for _, d in ipairs(NQ.Router.dropped or {}) do why[d[1]] = d[2] end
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
		elseif NQ.char.skipped and NQ.char.skipped[id] then note = "|cff999999skipped|r"
		elseif first[id] then note = "|cff999999step " .. first[id] .. "|r"
		elseif why[id] then note = "|cffff8040" .. (WHY[why[id]] or why[id]) .. "|r"
		else note = "|cff999999not planned|r" end
		if st.logDone and st.logDone[id] and first[id] then note = note .. " |cff999999(step " .. first[id] .. ")|r" end
		local fs = questRow(i)
		fs:SetText(G.QuestLink(id) .. "  " .. note)
		fs:Show()
	end
	for i = #ids + 1, #qrows do qrows[i]:Hide() end
	qtitle:SetText(string.format("|cffffffffQuest log|r  %s%d/%d|r", ACCENT_HEX, st.logCount or #ids, NQ.LogCap()))
	qpanel:SetHeight(50 + math.max(1, #ids) * QROW_H)
end

function UI.ToggleQuests()
	if not main then buildMain() end
	if not qpanel then buildQuests() end
	if qpanel:IsShown() then qpanel:Hide() else qpanel:Show(); UI.UpdateQuests() end
end

-- ------------------------------------------------------------------ search row
-- The search row of the full route and settings windows (one look for both): the row itself is the box, edge to edge
-- across the window and flush between the header's accent line and the list, no margin of its own. It is a lighter
-- grey than the window so it reads as a field to click and type in (lighter still under the mouse); a dim hint shows
-- while empty and its text lines up with the list's (pad). It filters as you type (onChange(text)). Enter, Escape or
-- a click elsewhere leaves it (the search stays; Escape again closes the window as usual); its Clear (a word, not an
-- x: the window's close x sits just above) empties the search. Its left, right and bottom edges are its own 1px
-- lines drawn over the window's border (so they show at any UI scale): border grey, all accent while typing.
local SEARCH_H = 36
local SEARCH_BG = { 0.165, 0.170, 0.188, 1 }        -- idle: a lighter grey field
local SEARCH_BG_HOT = { 0.195, 0.200, 0.220, 1 }    -- under the mouse
local SEARCH_BG_FOCUS = { 0.130, 0.135, 0.150, 1 }  -- typing: darker, so the text and accent outline stand out
local function searchBox(parent, top, pad, hintText, onChange)
	local box = CreateFrame("EditBox", nil, parent)
	box:SetPoint("TOPLEFT", parent, "TOPLEFT", 0, -(top + 1))   -- just under the header's accent line, over the
	box:SetPoint("TOPRIGHT", parent, "TOPRIGHT", 0, -(top + 1))  -- window's side borders (its edges redraw them)
	box:SetHeight(SEARCH_H - 1)
	box:SetFontObject(GameFontHighlight); box:SetTextInsets(pad, 64, 0, 0)
	box:SetAutoFocus(false); box:SetMaxLetters(60)
	local bg = tex(box, "BACKGROUND", SEARCH_BG); bg:SetAllPoints(true)
	local line = tex(box, "ARTWORK", C.border); line:SetHeight(1)   -- (the line under the row)
	line:SetPoint("TOPLEFT", box, "BOTTOMLEFT", 0, 0); line:SetPoint("TOPRIGHT", box, "BOTTOMRIGHT", 0, 0)
	local left = tex(box, "ARTWORK", C.border); left:SetWidth(1)
	left:SetPoint("TOPLEFT", 0, 0); left:SetPoint("BOTTOMLEFT", line, "BOTTOMLEFT", 0, 0)
	local right = tex(box, "ARTWORK", C.border); right:SetWidth(1)
	right:SetPoint("TOPRIGHT", 0, 0); right:SetPoint("BOTTOMRIGHT", line, "BOTTOMRIGHT", 0, 0)
	local hint = text(box, "GameFontHighlight"); hint:SetPoint("LEFT", pad, 0)
	hint:SetText(hintText)
	hint:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	local clear = CreateFrame("Button", nil, box)
	clear:SetPoint("TOPRIGHT", -1, 0); clear:SetPoint("BOTTOMRIGHT", -1, 0); clear:SetWidth(60)
	local cx = clear:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall"); cx:SetPoint("CENTER"); cx:SetText("Clear")
	cx:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	local chl = clear:CreateTexture(nil, "HIGHLIGHT"); chl:SetAllPoints(true); chl:SetColorTexture(1, 1, 1, 0.06)
	clear:SetScript("OnClick", function() box:SetText(""); box:ClearFocus() end)
	clear:Hide()
	local hot = false   -- the mouse is over the row (Clear included)
	local function refreshBox()
		local focus, empty = box:HasFocus(), (box:GetText() or "") == ""
		hint:SetShown(not focus and empty); clear:SetShown(not empty)
		local c = focus and SEARCH_BG_FOCUS or hot and SEARCH_BG_HOT or SEARCH_BG
		bg:SetColorTexture(c[1], c[2], c[3], c[4])
		local l = focus and C.accent or C.border
		for _, e in ipairs({ line, left, right }) do e:SetColorTexture(l[1], l[2], l[3], 1) end
	end
	box:SetScript("OnTextChanged", function(self) onChange(self:GetText()); refreshBox() end)
	box:SetScript("OnEditFocusGained", refreshBox)
	box:SetScript("OnEditFocusLost", refreshBox)
	box:SetScript("OnEnter", function() hot = true; refreshBox() end)
	box:SetScript("OnLeave", function() hot = false; refreshBox() end)
	clear:SetScript("OnEnter", function() cx:SetTextColor(1, 1, 1); hot = true; refreshBox() end)
	clear:SetScript("OnLeave", function() cx:SetTextColor(C.dim[1], C.dim[2], C.dim[3]); hot = false; refreshBox() end)
	box:SetScript("OnEnterPressed", function(self) self:ClearFocus() end)
	box:SetScript("OnEscapePressed", function(self) self:ClearFocus() end)
	return box
end

-- a search as typed, ready to match: lower case, trimmed; "" below 2 letters (too short to filter)
local function searchQuery(q)
	q = (q or ""):lower():gsub("^%s+", ""):gsub("%s+$", "")
	return #q < 2 and "" or q
end

-- ------------------------------------------------------------------ quest chains
-- A quest's chain: every quest it needs first (all the way back) and every quest that needs it (all the way on), that
-- this character's race and class can take, from NQ.Chains (tools/build_nq.py write_chains: prerequisites and
-- Questie's next-in-chain, kept or not by the router). In order: a quest after everything it needs, ties by quest
-- level then id. nil when the quest has no chain. Static data, so each quest's chain is worked out once.
local chainCache, chainNext = {}, nil
local function chainOK(id)
	local c = NQ.Chains and NQ.Chains[id]
	if not c then return false end
	if c[3] and c[3] > 0 and not NQ.HasBit(c[3], NQ.RACE_BITS[NQ.race] or 0) then return false end
	if c[4] and c[4] > 0 and not NQ.HasBit(c[4], NQ.CLASS_BITS[NQ.class] or 0) then return false end
	return true
end

function UI.Chain(id)
	if chainCache[id] ~= nil then return chainCache[id] or nil end
	local CH = NQ.Chains or {}
	if not chainNext then   -- the quests each quest opens (reverse of "needs first")
		chainNext = {}
		for q, c in pairs(CH) do
			for _, p in ipairs(c[5]) do
				chainNext[p] = chainNext[p] or {}
				table.insert(chainNext[p], q)
			end
		end
	end
	if not chainOK(id) then chainCache[id] = false; return nil end
	local set, n = { [id] = true }, 1
	local function walk(start, edges)
		local todo = { start }
		while #todo > 0 do
			local q = table.remove(todo)
			for _, o in ipairs(edges(q) or {}) do
				if not set[o] and chainOK(o) then set[o] = true; n = n + 1; todo[#todo + 1] = o end
			end
		end
	end
	walk(id, function(q) return CH[q] and CH[q][5] end)   -- back: what it needs first
	walk(id, function(q) return chainNext[q] end)          -- on: what it opens
	if n < 2 then chainCache[id] = false; return nil end
	-- order: Kahn's sort inside the chain, the lowest level (then id) of the quests ready next goes first
	local need, ready, out = {}, {}, {}
	for q in pairs(set) do
		local k = 0
		for _, p in ipairs(CH[q][5]) do if set[p] then k = k + 1 end end
		need[q] = k
		if k == 0 then ready[#ready + 1] = q end
	end
	local function before(a, b)
		local la, lb = CH[a][2], CH[b][2]
		if la ~= lb then return la < lb end
		return a < b
	end
	while #ready > 0 do
		table.sort(ready, before)
		local q = table.remove(ready, 1)
		out[#out + 1] = q
		for _, o in ipairs(chainNext[q] or {}) do
			if set[o] then
				need[o] = need[o] - 1
				if need[o] == 0 then ready[#ready + 1] = o end
			end
		end
	end
	for q in pairs(set) do if need[q] > 0 then out[#out + 1] = q end end   -- (a loop in the data: keep them, last)
	chainCache[id] = out
	return out
end

local CHAIN_MARK = "|TInterface\\AddOns\\NoobQuest\\media\\Chain:16:16:0:-1|t"
local CHAIN_STEPS = { [NQ.STEP.ACCEPT] = true, [NQ.STEP.OBJ] = true, [NQ.STEP.TURNIN] = true }
-- a step's text with the chain mark (a link: hover tells where in its chain, click opens the chain window) right
-- after the quest's name, when the quest is part of a chain
function UI.WithChainMark(s, rest)
	if not (s and rest and CHAIN_STEPS[s[1]] and UI.Chain(s[2])) then return rest end
	local mark = " |Hnqchain:" .. s[2] .. "|h" .. CHAIN_MARK .. "|h"
	local link = NQ.Guide.QuestLink(s[2])
	local _, e = rest:find(link, 1, true)
	if e then return rest:sub(1, e) .. mark .. rest:sub(e + 1) end
	return rest .. mark
end

-- the chain window: every quest of one chain, numbered in order, done ones ticked off, the quest it was opened from
-- marked as the current one (scrolled into view), quests still ahead tagged with their step in the full route
local cpanel, cscroll, ccontent, ctitle, csub
local crows, chainShown = {}, nil
local CH_W, CH_H, CH_HEAD, CH_PAD, CH_ROW = 400, 440, 44, 12, 22
local CH_VIEW = CH_H - CH_HEAD - 6 - 34
local CH_CONTENT_W = CH_W - 2 * CH_PAD - 12

local function chainRow(i)
	local r = crows[i]
	if r then return r end
	r = CreateFrame("Frame", nil, ccontent)
	r:SetSize(CH_CONTENT_W, CH_ROW)
	r:SetPoint("TOPLEFT", 0, -(i - 1) * CH_ROW)
	enableLinks(r)
	r.bg = r:CreateTexture(nil, "BACKGROUND"); r.bg:SetAllPoints(true)
	r.bar = tex(r, "ARTWORK", C.accent); r.bar:SetWidth(3)
	r.bar:SetPoint("TOPLEFT", 0, 0); r.bar:SetPoint("BOTTOMLEFT", 0, 0)
	r.num = text(r, "GameFontHighlightSmall", "RIGHT"); r.num:SetPoint("LEFT", 0, 0); r.num:SetWidth(26)
	r.mark = r:CreateTexture(nil, "ARTWORK"); r.mark:SetPoint("CENTER", r, "LEFT", 38, 0)
	r.tag = text(r, "GameFontHighlightSmall", "RIGHT"); r.tag:SetPoint("RIGHT", -6, 0); r.tag:SetWordWrap(false)
	r.txt = text(r, "GameFontHighlight"); r.txt:SetPoint("LEFT", 48, 0); r.txt:SetWordWrap(false)
	r.txt:SetPoint("RIGHT", r.tag, "LEFT", -8, 0)
	crows[i] = r
	return r
end

-- a chain row's status mark: done (the client's green tick), current (our gold arrow, pointing right), still ahead
-- (a white dot; "step N" beside it when the route has it), not in the route (a small dim dot)
local DOT = "Interface\\AddOns\\NoobQuest\\Nav\\media\\Dot"
local function setMark(t, kind)
	t:SetTexCoord(0, 1, 0, 1); t:SetVertexColor(1, 1, 1, 1)
	if kind == "done" then
		t:SetTexture("Interface\\RaidFrame\\ReadyCheck-Ready"); t:SetSize(14, 14)
	elseif kind == "current" then
		t:SetTexture("Interface\\AddOns\\NoobQuest\\media\\Back"); t:SetSize(13, 13)
		t:SetTexCoord(1, 0, 0, 1); t:SetVertexColor(C.accent[1], C.accent[2], C.accent[3], 1)
	elseif kind == "ahead" then
		t:SetTexture(DOT); t:SetSize(7, 7); t:SetVertexColor(0.85, 0.85, 0.85, 1)
	else
		t:SetTexture(DOT); t:SetSize(5, 5); t:SetVertexColor(0.35, 0.36, 0.38, 1)
	end
end

-- quest -> its number in the full route (first step of it), from the list the route window shows
local function routeNumbers()
	local at = {}
	for i, s in ipairs(UI.RouteList and UI.RouteList() or {}) do
		if CHAIN_STEPS[s[1]] and not at[s[2]] then at[s[2]] = i end
	end
	return at
end

function UI.UpdateChain()
	if not cpanel or not cpanel:IsShown() or not chainShown then return end
	local ids = UI.Chain(chainShown) or { chainShown }
	local done, log = NQ.state.completed or {}, NQ.state.log or {}
	local at = routeNumbers()
	local nDone, nRoute, nOut, cur = 0, 0, 0, 1
	for i, id in ipairs(ids) do
		local c = NQ.Chains[id] or {}
		local r = chainRow(i)
		local name = (NQ.Q[id] and NQ.Q[id][NQ.F.NAME]) or c[1] or ("Quest " .. id)
		local color, mark, tag
		local isCur = id == chainShown
		if done[id] then
			nDone = nDone + 1
			color, mark, tag = "|cff8fbf8f", "done", "|cff6fd36fdone|r"
		elseif isCur then
			color, mark = "|cffffffff", "current"
			tag = ACCENT_HEX .. "current" .. (at[id] and (" - step " .. at[id]) or "") .. "|r"
		elseif at[id] then
			color, mark = "|cffffffff", "ahead"
			tag = (log[id] and "|cffffffffin your log|r  " or "") .. "|cffd8d8d8step " .. at[id] .. "|r"
		elseif log[id] then
			color, mark, tag = "|cffffffff", "ahead", "|cffffffffin your log|r"
		else
			color, mark, tag = "|cff8a8c90", "out", "|cff6a6c70not in route|r"
			nOut = nOut + 1
		end
		if at[id] and not done[id] then nRoute = nRoute + 1 end
		if isCur then cur = i end
		r.num:SetText(i .. "."); r.num:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
		setMark(r.mark, mark); r.tag:SetText(tag)
		r.txt:SetText(string.format("%s|Hquest:%d:%d|h[%s]|h|r", color, id, c[2] or -1, name))
		r.bar:SetShown(isCur)
		if isCur then r.bg:SetColorTexture(C.accent[1], C.accent[2], C.accent[3], 0.12)
		elseif i % 2 == 0 then r.bg:SetColorTexture(1, 1, 1, 0.025)
		else r.bg:SetColorTexture(0, 0, 0, 0) end
		r:Show()
	end
	for i = #ids + 1, #crows do crows[i]:Hide() end
	local first = NQ.Chains[ids[1]]
	ctitle:SetText("|cffffffffQuest chain|r  |cff8a8c90" .. ((first and first[1]) or "") .. "|r")
	csub:SetText(string.format("%d quests  -  %s%d done|r  -  %d more in the route  -  %d not in the route",
		#ids, "|cff6fd36f", nDone, nRoute, nOut))
	cscroll:SetContentHeight(#ids * CH_ROW + 4)
	return ids, cur
end

local function buildChain()
	cpanel = panel("NoobQuestChain", CH_W, CH_H)
	if not restorePos(cpanel) then cpanel:SetPoint("CENTER", 280, 0) end
	cpanel:SetFrameStrata("DIALOG"); cpanel:SetToplevel(true)
	cpanel:Hide()
	-- Escape closes it first: while it is open the full route window is out of UISpecialFrames, so the same press
	-- does not close that too; it goes back in the next frame after this one hides (the game's Escape loop may still
	-- be walking the list), so the next Escape closes the full route
	escapeCloses("NoobQuestChain", true)
	local head = headerBand(cpanel, CH_HEAD, function() cpanel:Hide() end)
	ctitle = text(head, "GameFontNormalLarge"); ctitle:SetPoint("TOPLEFT", CH_PAD, -6); ctitle:SetWidth(CH_W - 50)
	ctitle:SetWordWrap(false)
	csub = text(head, "GameFontHighlightSmall"); csub:SetPoint("TOPLEFT", CH_PAD, -26); csub:SetWidth(CH_W - 50)
	csub:SetTextColor(C.dim[1], C.dim[2], C.dim[3]); csub:SetWordWrap(false)
	cscroll, ccontent = scrollArea(cpanel, CH_HEAD + 6, 34, CH_VIEW, CH_PAD)
	ccontent:SetWidth(CH_CONTENT_W)
	-- legend along the bottom
	local foot = footerBand(cpanel, 28)
	local legend = text(foot, "GameFontHighlightSmall"); legend:SetPoint("LEFT", CH_PAD, 0)
	legend:SetText("|cff6fd36fdone|r     " .. ACCENT_HEX .. "current|r     |cffd8d8d8step N|r = still ahead in the full route     "
		.. "|cff6a6c70not in route|r")
	legend:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	cpanel:SetScript("OnShow", function(self) self:Raise(); escapeCloses("NoobQuestRoute", false) end)
	cpanel:SetScript("OnHide", function()
		C_Timer.After(0, function() if not cpanel:IsShown() then escapeCloses("NoobQuestRoute", true) end end)
	end)
end

-- opens the chain window on a quest's chain, scrolled so that quest is in view
function UI.ShowChain(id)
	if not UI.Chain(id) then return end
	if not cpanel then buildChain() end
	chainShown = id
	cpanel:Show()
	local ids, cur = UI.UpdateChain()
	cscroll.ScrollTo((cur - 1) * CH_ROW - (CH_VIEW - CH_ROW) / 2)
	return ids, cur
end

-- ------------------------------------------------------------------ full route window
-- Every step still ahead in the route being followed, numbered, grouped under the zone it happens in, the current
-- step highlighted, level-up markers where the route expects the next level; quest names are links.
-- The list can run to ~2000 lines, so it is virtual: each line's text and height are worked out once when the route
-- changes (ritems), and only the few row frames that fit in the window exist; scrolling moves them onto the lines
-- in view. Between route changes, every few seconds just the first lines' texts are refreshed (objective counts).
-- The search box filters the list: rall holds every line, ritems the lines shown (rall itself, or the matching steps
-- under their zone headings, keeping their route numbers; no level-up markers). Each step's search text (plain text
-- and zone, lower case) is made the first time a search needs it, so the window costs nothing extra unsearched.
local rpanel, rscroll, rcontent, rsub, rmeasure, rbox
local rrows, ritems, rall, rallH = {}, {}, {}, 0
local rquery, rsubText = "", ""
local R_W, R_H, R_HEAD, R_PAD = 540, 660, 44, 14
local R_CONTENT_W = R_W - 2 * R_PAD - 12
local R_VIEW = R_H - R_HEAD - SEARCH_H - 10
local R_TXT_W = R_CONTENT_W - 44
local lastSig, lastBuilt = nil, 0
local rlist, rminutes, rdings, roff, rfirst = {}, nil, 0, 0, 1
function UI.RouteList() return rlist end   -- (the chain window numbers its quests by it)
local FRESH = 12                 -- lines refreshed in place between full rebuilds

local function stepText(i, s)
	local verb, rest = NQ.Guide.Parts(s)
	rest = UI.WithChainMark(s, rest)
	return verb and ((i == 1 and ACCENT_HEX or "|cffffffff") .. verb .. "|r " .. rest) or rest
end

local function routeRow(i)
	local r = rrows[i]
	if r then return r end
	r = CreateFrame("Frame", nil, rcontent)
	r:SetWidth(R_CONTENT_W)
	enableLinks(r)
	r:SetScript("OnMouseDown", function() if rbox then rbox:ClearFocus() end end)   -- a click in the list leaves the search box
	r.bg = r:CreateTexture(nil, "BACKGROUND"); r.bg:SetAllPoints(true)
	r.num = text(r, "GameFontHighlightSmall", "RIGHT"); r.num:SetPoint("TOPLEFT", 0, -4); r.num:SetWidth(30)
	r.num:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	r.txt = text(r, "GameFontHighlight"); r.txt:SetPoint("TOPLEFT", 38, -3); r.txt:SetWidth(R_TXT_W)
	r.zone = text(r, "GameFontNormal"); r.zone:SetPoint("BOTTOMLEFT", 4, 5)
	r.zone:SetTextColor(C.accent[1], C.accent[2], C.accent[3])
	r.line = tex(r, "ARTWORK", C.border); r.line:SetHeight(1)
	r.line:SetPoint("LEFT", r.zone, "RIGHT", 8, 0); r.line:SetPoint("RIGHT", r, "RIGHT", -4, 0)
	r.bar = tex(r, "ARTWORK", C.accent); r.bar:SetWidth(3)
	r.bar:SetPoint("TOPLEFT", 0, 0); r.bar:SetPoint("BOTTOMLEFT", 0, 0); r.bar:Hide()
	rrows[i] = r
	return r
end

-- one line of the list onto a row frame: "zone" heading, "step" (numbered, striped / highlighted), "ding" marker or
-- "outside" marker (zone by zone: the quests outside the player's settings start here)
local OUTSIDE_RGB = { 1, 0.6, 0.2 }
local function fillRow(r, it)
	local marker = it.kind == "ding" or it.kind == "outside"
	r.zone:SetShown(it.kind == "zone"); r.line:SetShown(it.kind == "zone"); r.bar:SetShown(marker)
	if it.kind == "outside" then r.bar:SetColorTexture(OUTSIDE_RGB[1], OUTSIDE_RGB[2], OUTSIDE_RGB[3], 1)
	else r.bar:SetColorTexture(C.accent[1], C.accent[2], C.accent[3], 1) end
	if it.kind == "zone" then
		r.num:SetText(""); r.txt:SetText(""); r.zone:SetText(it.text); r.bg:SetColorTexture(0, 0, 0, 0)
		return
	end
	r.num:SetText(it.num and (it.num .. ".") or ""); r.txt:SetText(it.text)
	if it.kind == "ding" then r.bg:SetColorTexture(C.accent[1], C.accent[2], C.accent[3], 0.16)
	elseif it.kind == "outside" then r.bg:SetColorTexture(OUTSIDE_RGB[1], OUTSIDE_RGB[2], OUTSIDE_RGB[3], 0.16)
	elseif it.num == 1 then r.bg:SetColorTexture(C.accent[1], C.accent[2], C.accent[3], 0.10)
	elseif it.num % 2 == 0 then r.bg:SetColorTexture(1, 1, 1, 0.025)
	else r.bg:SetColorTexture(0, 0, 0, 0) end
end

-- put row frames on the lines between the scroll offset and the bottom of the window
local function renderRoute()
	local off = roff or 0
	local lo, hi = 1, #ritems
	while lo < hi do   -- first line whose bottom is below the top of the view
		local mid = math.floor((lo + hi) / 2)
		local it = ritems[mid]
		if it.top + it.h <= off then lo = mid + 1 else hi = mid end
	end
	local k = 0
	rfirst = lo
	for i = lo, #ritems do
		local it = ritems[i]
		if it.top >= off + R_VIEW then break end
		k = k + 1
		local r = routeRow(k)
		fillRow(r, it)
		r:ClearAllPoints(); r:SetPoint("TOPLEFT", rcontent, "TOPLEFT", 0, -it.top); r:SetHeight(it.h); r:Show()
	end
	for i = k + 1, #rrows do rrows[i]:Hide() end
end

-- a shown line: the line itself (unfiltered) or a stand-in at its place in the filtered list (reads through to the
-- line, so the in-place refreshes of the first lines' texts show up)
local function placed(it, top) return setmetatable({ top = top }, { __index = it }) end

-- shows rall, or the steps matching the search (2+ letters), and the subtitle; resetScroll: back to the top
local function applyFilter(resetScroll)
	local q = searchQuery(rquery)
	local h, nMatch
	if q == "" then
		ritems, h = rall, rallH
	else
		local out, y, zoneIt, shownZone, steps = {}, 0, nil, nil, 0
		nMatch = 0
		for _, it in ipairs(rall) do
			if it.kind == "zone" then
				zoneIt = it
			elseif it.kind == "step" then
				steps = steps + 1
				if not it.find then it.find = (NQ.Guide.Plain(it.text) .. "\n" .. (it.zone or "")):lower() end
				if it.find:find(q, 1, true) then
					if zoneIt and zoneIt ~= shownZone then
						out[#out + 1] = placed(zoneIt, y); y = y + zoneIt.h
						shownZone = zoneIt
					end
					out[#out + 1] = placed(it, y); y = y + it.h
					nMatch = nMatch + 1
				end
			end
		end
		ritems, h = out, y
		rsub:SetText(nMatch .. " of " .. steps .. " steps match" .. (nMatch == 0 and "  -  |cff8a8c90Clear shows every step|r" or ""))
	end
	if not nMatch then rsub:SetText(rsubText) end
	rscroll:SetContentHeight(math.max(1, h + 6))   -- (clamps the scroll offset, which re-renders)
	if resetScroll then roff = 0; rscroll.ScrollToTop() end
	renderRoute()
end

local function setQuery(q)
	q = q or ""
	if q == rquery then return end
	rquery = q
	if rpanel and rpanel:IsShown() then applyFilter(true) end
end

-- height of a step line's text (wrapped to the row's width)
local function textHeight(s)
	rmeasure:SetText(s)
	return math.max(rmeasure:GetStringHeight() or 0, 14) + 7
end

-- level the route expects after a step: the planner's projection on a live plan ([24]), the guide builder's
-- simulated level on the guide route ([6])
local function stepLevel(s, cached)
	return tonumber(s[24]) or (cached and tonumber(s[6])) or nil
end

local function zoneName(s)
	local z = NQ.W.zones and NQ.W.zones[s[3]]
	return z and z[6]
end

local function duration(min)
	min = math.floor(min + 0.5)
	if min < 60 then return min .. " min" end
	return math.floor(min / 60) .. " h " .. (min % 60) .. " min"
end

-- refills the list; returns how many steps it shows, the minutes left (nil when the route has no timeline) and the
-- number of level-ups marked
function UI.UpdateRoute(force)
	if not rpanel or not rpanel:IsShown() then return end
	local G = NQ.Guide
	local steps = G.FullRoute()
	local sig = G.mode .. ":" .. tostring(NQ.char.routeIndex) .. ":" .. #steps .. ":" .. tostring(steps[1]) .. ":" .. tostring(G.steps[1])
	if not force and sig == lastSig then
		if GetTime() - lastBuilt < 3 then return end
		lastBuilt = GetTime()
		for _, it in ipairs(rall) do   -- the first lines' texts (objective counts); heights stay
			if it.num and it.kind == "step" then
				if it.num > FRESH then break end
				it.text = stepText(it.num, rlist[it.num]); it.find = nil
			end
		end
		renderRoute()
		return #rlist, rminutes, rdings
	end
	lastSig, lastBuilt = sig, GetTime()
	local list, seenObj, listLv, listT = {}, {}, {}, {}
	local cached = G.mode == "cached"
	local fly = G.FlightLine and G.FlightLine()
	if fly then list[1] = fly end
	-- time left: the route's own timeline ([23], minutes to the end of each step: the guide builder's simulation for
	-- the guide route, the planner's for a live plan), from the step before the current one to the last step
	local firstT, lastT, startT
	for _, s in ipairs(steps) do
		local key = objKey(s)
		if not (key and seenObj[key]) then list[#list + 1] = s end
		if key then seenObj[key] = true end
		local t = tonumber(s[23])
		if t then firstT = firstT or t; lastT = t end
		local lv = stepLevel(s, cached)
		if #list > 0 then
			if lv then listLv[#list] = math.max(listLv[#list] or 0, lv) end
			if t then listT[#list] = t end
		end
	end
	if cached then   -- the guide route: from the end of the step before the current one
		local prev = NQ.Route[(NQ.char.routeIndex or 1) - 1]
		startT = prev and tonumber(prev[23])
	end
	startT = startT or firstT   -- (live plan: the current step's own time is not counted)
	local minutes = (lastT and startT) and math.max(0, lastT - startT) or nil
	local items, y, lastZone = {}, 0, nil
	local level, dings = NQ.state.level or 1, 0
	local function add(it) it.top = y; items[#items + 1] = it; y = y + it.h end
	local outside = false
	for i, s in ipairs(list) do
		-- zone by zone: one marker where the quests outside the player's settings start (they all come after)
		if s[26] == 1 and not outside then
			outside = true
			add({ kind = "outside", h = 24,
				text = "|cffff9933Outside your settings from here|r  |cff8a8c90the zone's quests within them are done|r" })
		end
		local zone = zoneName(s)
		if zone and zone ~= lastZone then
			add({ kind = "zone", text = zone:upper(), h = 30 })
			lastZone = zone
		end
		local txt = stepText(i, s)
		add({ kind = "step", num = i, text = txt, h = textHeight(txt), zone = zone })
		-- level-up marker after the step that should bring the next level
		local lv = listLv[i]
		if lv and math.floor(lv) > math.floor(level) then
			local reached = math.floor(lv)
			local first = math.floor(level) + 1
			local when = (listT[i] and startT) and ("  |cff8a8c90about " .. duration(math.max(0, listT[i] - startT)) .. " from now|r") or ""
			add({ kind = "ding", h = 24,
				text = ACCENT_HEX .. "Level " .. (reached > first and (first .. "-" .. reached) or reached) .. "|r" .. when })
			dings = dings + (reached - first + 1)
			level = lv
		elseif lv and lv > level then
			level = lv
		end
	end
	rall, rallH, rlist, rminutes, rdings = items, y, list, minutes, dings
	if #list == 0 then
		rsubText = NQ.Router.Busy() and "Planning your route..." or "No route yet - press Re-route"
	else
		rsubText = #list .. " steps  -  " .. (minutes and ("about " .. duration(minutes) .. " left  -  ") or "")
			.. (dings > 0 and (string.format("level %d at the end", math.floor(level)) .. "  -  ") or "")
			.. (cached and "guide route" or "live route")
	end
	applyFilter(false)   -- (the search stays on across route changes)
	UI.UpdateChain()
	return #list, minutes, dings
end

local function buildRoute()
	rpanel = panel("NoobQuestRoute", R_W, R_H)
	if not restorePos(rpanel) then rpanel:SetPoint("CENTER") end
	rpanel:SetFrameStrata("DIALOG")
	-- the route and settings windows share the DIALOG strata: toplevel lifts the one shown or clicked, children
	-- and all, fully above the other (else their child frame levels interleave)
	rpanel:SetToplevel(true)
	rpanel:Hide()   -- new frames start shown; the toggle shows it
	if UISpecialFrames then tinsert(UISpecialFrames, "NoobQuestRoute") end   -- Escape closes it
	local head = headerBand(rpanel, R_HEAD, function() rpanel:Hide() end)
	local title = text(head, "GameFontNormalLarge"); title:SetPoint("TOPLEFT", R_PAD, -6)
	title:SetText(ACCENT_HEX .. "Noob|r|cffffffffQuest|r  |cff8a8c90Full route|r")
	rsub = text(head, "GameFontHighlightSmall"); rsub:SetPoint("TOPLEFT", R_PAD, -26); rsub:SetWidth(R_W - 80)
	rsub:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	rbox = searchBox(rpanel, R_HEAD, R_PAD, "Search steps, quests or zones...", setQuery)
	rpanel:SetScript("OnMouseDown", function() rbox:ClearFocus() end)
	rpanel:SetScript("OnHide", function() rbox:ClearFocus() end)
	-- invisible twin of a row's text, to measure how tall each line wraps to
	rmeasure = text(rpanel, "GameFontHighlight"); rmeasure:SetPoint("TOPLEFT", 0, 0); rmeasure:SetWidth(R_TXT_W)
	rmeasure:SetAlpha(0)
	rscroll, rcontent = scrollArea(rpanel, R_HEAD + SEARCH_H + 1, 8, R_VIEW, R_PAD)
	rcontent:SetWidth(R_CONTENT_W)
	rscroll.OnScrolled = function(v) roff = v; renderRoute() end
	rpanel:SetScript("OnShow", function() rpanel:Raise(); UI.UpdateRoute(true) end)
end

-- (for the offline test) row frames in use, lines in the list and the first line in view, after scrolling to off
function UI.RouteRows(off)
	if off then roff = off; renderRoute() end
	local shown = 0
	for _, r in ipairs(rrows) do if r:IsShown() then shown = shown + 1 end end
	return #rrows, #ritems, shown, rfirst, ritems[rfirst] and ritems[rfirst].top
end

-- (for the offline test) types q in the search box; returns the lines shown (each one's kind, num, text, top)
function UI.RouteSearch(q)
	if rbox then rbox:SetText(q) end
	setQuery(q)
	return ritems
end

function UI.ToggleRoute()
	if not rpanel then buildRoute() end
	if rpanel:IsShown() then rpanel:Hide() else rpanel:Show(); return UI.UpdateRoute(true) end
end

-- ------------------------------------------------------------------ settings window
-- A flat, nearly opaque window: header (drag to move, X to close), the settings grouped in sections inside a
-- scrolling area with its own thin scroll bar, and a footer with Apply / Defaults / Close. Built only from plain
-- colour textures and the game's fonts (no art files).
local settings
local SET_W, SET_H, HEAD_H, FOOT_H, PAD = 600, 740, 40, 46, 14
local CONTENT_W = SET_W - 2 * PAD - 12        -- room for the scroll bar on the right
local VIEW_H = SET_H - HEAD_H - FOOT_H - 2    -- visible height of the scrolling area

local DANGER = { [0] = "Off", "Light", "Medium", "Strong" }
-- { key, label, description, min, max, step, format(v) }  /  { key, label, description } for on/off switches  /
-- { key, label, description, range = { min, max, lo = {min, max}, hi = {min, max}, keys, get(db), set(db, lo, hi) } }
-- for a level range (two thumbs on one track). Extras: parent = key (a sub-option, greyed out while that switch is
-- off), page = name (a switch with a drill-down page, PAGES[name], opened from its "Choose" button), summary = fn
-- (beside that button: fn() -> text, empty; empty with the switch on is shown as a warning), button = label (with
-- page: no switch and no setting of its own, the row is a button to the page)
local SECTIONS = {
	{ "Monsters", {
		-- level ranges: one track, two thumbs, monster level relative to yours (left = further below you)
		{ "below", "Allowed monster levels", "Quests whose monsters fall outside this range are skipped. A quest stays on offer until it is that many levels below you by its own level or its monsters', whichever is higher.", range = {
			min = -15, max = 3, lo = { -15, -2 }, hi = { -3, 3 }, keys = { "below", "above" },
			get = function(db) return -db.below, db.above end,
			set = function(db, lo, hi) db.below, db.above = -lo, hi end } },
		{ "preferHi", "Favoured monster levels", "Quests whose monsters fall in this range get a bonus.", range = {
			min = -8, max = 0, lo = { -8, 0 }, hi = { -6, 0 }, keys = { "preferHi", "preferLo" },
			get = function(db) return -db.preferHi, -db.preferLo end,
			set = function(db, lo, hi) db.preferHi, db.preferLo = -lo, -hi end } },
		{ "guard", "Objective radius", "Hostile monsters this close to an objective count as fights; 2+ elites this close make it an elite quest.", 0, 100, 5, function(v) return v .. " yd" end },
	} },
	{ "Elite and Dungeon Quests", {
		{ "includeElite", "Elite quests", "Quests Blizzard marks Elite." },
		{ "includeDungeons", "Allow dungeon quests", "One run does all of a dungeon's quests. /reload to load the guide route." },
		{ "prioritizeDungeons", "Prioritize dungeon quests", "Gather most of a dungeon's quests and chains before its run." },
		{ "prioritizeSpecific", "Prioritize specific dungeons", "Route only the dungeons you check, with all their quests.",
			parent = "prioritizeDungeons", page = "dungeons", summary = function()
				local n = 0
				for did in pairs(NQ.char and NQ.char.mustDungeons or {}) do if NQ.W.dungeons[did] then n = n + 1 end end
				return n == 0 and "No dungeons checked" or n .. (n == 1 and " dungeon" or " dungeons") .. " checked", n == 0
			end },
		{ "dungeonNow", "I need to do the dungeon |cffff6040right now|r", "Plan only the checked dungeons' quests you can get now, then the run.",
			parent = "prioritizeSpecific" },
	} },
	{ "Attunements and Chains", {
		{ "chainQuests", "Attunement/Chain", "Plan only the checked chains' quests you can get now, nothing else.",
			page = "chains", summary = function()
				local n = 0
				for _, c in ipairs(NQ.Router.ChainList()) do if NQ.char and NQ.char.mustChains and NQ.char.mustChains[c[1]] then n = n + 1 end end
				return n == 0 and "No chains checked" or n .. (n == 1 and " chain" or " chains") .. " checked", n == 0
			end },
	} },
	{ "Safety", {
		{ "avoidDanger", "Avoid dangerous areas", "Steer clear of quests whose way is blocked by monsters above your monster levels (the higher, the more) or near-level elites.", 0, 3, 1, function(v) return DANGER[v] or tostring(v) end },
	} },
	{ "Planning", {
		{ "questMode", "Questing mode", "Best XP: the most XP overall. Shortest near me: always the closest objective. Zone by zone: your race's 1-60 route zone by zone, on quests alone (never grinding). Specific zone: the quests of a zone you choose, and those elsewhere that lead into it.",
			choice = { { "best", "Best XP" }, { "near", "Shortest near me" }, { "zone", "Zone by zone" }, { "specific", "Specific zone" } } },
		{ "nearPct", "XP threshold", "Only quests giving at least this share of grinding XP per hour, travel included.", 0, 200, 5,
			function(v) return v .. "%" end, parent = "questMode", parentIs = "near" },
		{ "zonePick", "Zone", "Its quests within your settings first, in the quickest order; then its other quests.",
			page = "zones", button = "Choose", parent = "questMode", parentIs = "specific", summary = function()
				local name = NQ.Guide.ZoneName(NQ.Router.ZonePick())
				return name or "No zone chosen", name == nil
			end },
		{ "logLimit", "Quest log limit", "The plan keeps at most this many quests in your log at once.", 10, 40, 1, function(v) return v .. " quests" end },
		{ "lookahead", "Plan ahead", "The plan holds this many quests, unless fewer are left to do.", 20, 300, 10, function(v) return v .. " quests" end },
		{ "repMaxMin", "Longest reputation grind", "Skip quests whose reputation objective takes longer than this.", 0, 600, 15, function(v) return v == 0 and "None" or v < 60 and v .. " min" or string.format("%g h", v / 60) end },
		{ "buyAuction", "Buy items on the Auction House", "Buy quest items there when only it sells them, or when faster than farming." },
		{ "buyAuctionHardOnly", "Only buy items on the Auction House that can't be obtained easily", "Farm items monsters drop or the world holds; buy only the rest.",
			parent = "buyAuction" },
		{ "setHearth", "Route hearthstone changes", "Re-bind at inns the route keeps returning to, so hearthing saves travel." },
		{ "useCached", "Follow the precomputed route", "Use the built-in route while it fits; re-route otherwise." },
		{ "skippedQuests", "Skipped quests", "Quests skipped on this character are never planned. Un-skip them here.",
			page = "skipped", button = "Manage", summary = function()
				local n = 0
				for _ in pairs(NQ.char and NQ.char.skipped or {}) do n = n + 1 end
				return n == 0 and "None" or n .. (n == 1 and " quest" or " quests"), false
			end },
	} },
	{ "Automation", {
		{ "autoQuests", "Accept and turn in automatically", "Hold Ctrl at the quest giver to pause it." },
		{ "autoEscort", "Also accept escort quests", "Escorts start at once - only when your party is ready." },
		{ "autoNav", "Navigation arrow", "Point the navigation arrow at the current step." },
	} },
	{ "Display", {
		{ "maxSteps", "Steps shown", "Steps listed in the NoobQuest window.", 3, 10, 1, tostring },
		{ "itemTooltips", "Tag quest items", "Item tooltips name the upcoming quests that use the item." },
		{ "bagGlow", "Mark quest items in bags", "Bag items upcoming quests use get the gold quest border." },
	} },
}

-- on/off switch: grey track with the knob left, accent track with the knob right
local function switch(parent, onToggle)
	local s = CreateFrame("Button", nil, parent)
	s:SetSize(36, 18)
	s.track = tex(s, "ARTWORK", C.track); s.track:SetAllPoints(true)
	s.knob = tex(s, "OVERLAY", C.knobOff); s.knob:SetSize(14, 14)
	function s.Set(_, on)
		s.on = on and true or false
		local c = s.on and C.accent or C.track
		s.track:SetColorTexture(c[1], c[2], c[3], 1)
		s.knob:ClearAllPoints()
		if s.on then s.knob:SetPoint("RIGHT", -2, 0); s.knob:SetColorTexture(1, 1, 1, 1)
		else s.knob:SetPoint("LEFT", 2, 0); s.knob:SetColorTexture(C.knobOff[1], C.knobOff[2], C.knobOff[3], 1) end
	end
	s:SetScript("OnClick", function() s:Set(not s.on); onToggle(s.on) end)
	return s
end

-- flat horizontal slider: thin track, accent fill up to the thumb, small accent thumb
local function flatSlider(parent, lo, hi, step, onChange)
	local s = CreateFrame("Slider", nil, parent)
	s:SetOrientation("HORIZONTAL"); s:SetSize(200, 16)
	s:SetMinMaxValues(lo, hi); s:SetValueStep(step); s:SetObeyStepOnDrag(true)
	local track = tex(s, "BACKGROUND", C.track)
	track:SetPoint("LEFT", 0, 0); track:SetPoint("RIGHT", 0, 0); track:SetHeight(4)
	local thumb = tex(s, "OVERLAY", C.accent); thumb:SetSize(8, 16)
	s:SetThumbTexture(thumb)
	local fill = tex(s, "ARTWORK", C.accent)
	fill:SetAlpha(0.55); fill:SetHeight(4)
	fill:SetPoint("LEFT", track, "LEFT"); fill:SetPoint("RIGHT", thumb, "CENTER")
	s:SetScript("OnValueChanged", function(_, v) onChange(math.floor(v / step + 0.5) * step) end)
	return s
end

-- flat range slider: one track, two thumbs that cannot cross, accent fill between them, a dim tick at 0 (your
-- level). A press grabs the nearer thumb (on a tie: the one the drag first moves toward) and drags it; each thumb
-- also keeps to its own limits (r.lo, r.hi). onChange(lo, hi) on every change.
local RANGE_W, THUMB_W = 200, 8
local function rangeSlider(parent, r, onChange)
	local s = CreateFrame("Frame", nil, parent)
	s:SetSize(RANGE_W, 16); s:EnableMouse(true)
	local track = tex(s, "BACKGROUND", C.track)
	track:SetPoint("LEFT", 0, 0); track:SetPoint("RIGHT", 0, 0); track:SetHeight(4)
	local span, usable = r.max - r.min, RANGE_W - THUMB_W
	if r.min < 0 and r.max > 0 then   -- 0 inside the track: mark it
		local tick = tex(s, "BORDER", C.dim); tick:SetSize(1, 10)
		tick:SetPoint("CENTER", s, "LEFT", THUMB_W / 2 + (0 - r.min) / span * usable, 0)
	end
	local thumbs = { tex(s, "OVERLAY", C.accent), tex(s, "OVERLAY", C.accent) }
	for _, t in ipairs(thumbs) do t:SetSize(THUMB_W, 16) end
	local fill = tex(s, "ARTWORK", C.accent)
	fill:SetAlpha(0.55); fill:SetHeight(4)
	fill:SetPoint("LEFT", thumbs[1], "CENTER"); fill:SetPoint("RIGHT", thumbs[2], "CENTER")
	local vals = { r.min, r.max }
	local function place()
		for i, t in ipairs(thumbs) do
			t:ClearAllPoints(); t:SetPoint("CENTER", s, "LEFT", THUMB_W / 2 + (vals[i] - r.min) / span * usable, 0)
		end
	end
	function s.Set(_, lo, hi) vals[1], vals[2] = lo, hi; place() end
	local function cursorValue()
		local x = GetCursorPosition() / s:GetEffectiveScale() - (s:GetLeft() or 0)
		local v = r.min + math.floor((x - THUMB_W / 2) / usable * span + 0.5)
		return math.max(r.min, math.min(r.max, v))
	end
	local grab   -- 1 or 2 while dragging; 0 while the two thumbs sit together and the drag has not picked one yet
	local function move(v)
		local i = grab
		if i == 0 then
			if v == vals[1] then return end
			i = v < vals[1] and 1 or 2; grab = i
		end
		local lim = i == 1 and r.lo or r.hi
		v = math.max(lim[1], math.min(lim[2], v))
		if i == 1 then v = math.min(v, vals[2]) else v = math.max(v, vals[1]) end
		if v ~= vals[i] then vals[i] = v; place(); onChange(vals[1], vals[2]) end
	end
	s:SetScript("OnMouseDown", function()
		local v = cursorValue()
		local d1, d2 = math.abs(v - vals[1]), math.abs(v - vals[2])
		grab = d1 < d2 and 1 or d2 < d1 and 2 or (vals[1] == vals[2] and 0 or (v < vals[1] and 1 or 2))
		move(v)
		s:SetScript("OnUpdate", function() move(cursorValue()) end)
	end)
	s:SetScript("OnMouseUp", function() grab = nil; s:SetScript("OnUpdate", nil) end)
	s:SetScript("OnHide", function() grab = nil; s:SetScript("OnUpdate", nil) end)
	return s
end

local function signed(v) return v > 0 and "+" .. v or tostring(v) end
local function rangeText(lo, hi) return lo == hi and signed(lo) or signed(lo) .. " to " .. signed(hi) end

local sbox, squery = nil, ""   -- the settings search box (main page) and what is typed in it
local sentries, sinfo, sfill   -- main page: its lines (headers and setting rows), the match count line, its layout
local srelayout   -- main page: lays it out again (a choice shows only its own sub-options)
local setSettingsQuery

-- a sub-option hangs under a choice set to another value: hidden, not just greyed out
local function settingHidden(def)
	local c, p = def, def._up
	while p do
		if p.choice and NQ.db[p[1]] ~= c.parentIs then return true end
		c, p = p, p._up
	end
	return false
end

-- a sub-option is usable while every option it hangs from is on (a choice: set to its parentIs value)
local function settingEnabled(def)
	local c, p = def, def._up
	while p do
		if p.choice then if NQ.db[p[1]] ~= c.parentIs then return false end
		elseif not NQ.db[p[1]] then return false end
		c, p = p, p._up
	end
	return true
end

-- one setting: label and its control on the first line, a grey description under it; returns the row height
local function settingRow(content, y, def, controls)
	local key, label, desc = def[1], def[2], def[3]
	local row = CreateFrame("Frame", nil, content)
	row:SetPoint("TOPLEFT", 0, y); row:SetWidth(CONTENT_W)
	local hl = row:CreateTexture(nil, "BACKGROUND"); hl:SetAllPoints(true); hl:SetColorTexture(C.row[1], C.row[2], C.row[3], C.row[4]); hl:Hide()
	row:SetScript("OnEnter", function() hl:Show() end); row:SetScript("OnLeave", function() hl:Hide() end)
	row:EnableMouse(true)
	row:SetScript("OnMouseDown", function() if sbox then sbox:ClearFocus() end end)   -- a click in the list leaves the search box
	local depth = 0   -- a sub-option sits under its parent, indented one step per level
	do local p = def._up; while p do depth = depth + 1; p = p._up end end
	local indent = 28 * depth
	local fs = text(row, "GameFontHighlight"); fs:SetPoint("TOPLEFT", 10 + indent, -8)
	fs:SetWidth(((def[4] or def.range) and CONTENT_W - 310 or (def.page or def.choice) and CONTENT_W - 330 or CONTENT_W - 80) - indent)
	fs:SetText(label)
	local d = text(row, "GameFontHighlightSmall"); d:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	d:SetPoint("TOPLEFT", fs, "BOTTOMLEFT", 0, -3); d:SetWidth(CONTENT_W - (def.choice and 210 or 20) - indent); d:SetText(desc)   -- (a choice: wraps clear of its dropdown)
	if def.parent then   -- a thin accent bar ties it to the option above
		local bar = tex(row, "ARTWORK", C.accent); bar:SetSize(2, 26); bar:SetAlpha(0.5); bar:SetPoint("TOPLEFT", 16 + 28 * (depth - 1), -8)
	end
	local h = 8 + math.max(fs:GetStringHeight() or 0, 16) + 3 + math.max(d:GetStringHeight() or 0, 11) + 9
	row:SetHeight(h)
	if def.button then   -- a way into its page: the button (or a click anywhere on the row) opens it
		local b = flatButton(row, def.button, 84, false, function() UI.OpenSettingsPage(def.page) end)
		b:SetHeight(22); b:SetPoint("TOPRIGHT", row, "TOPRIGHT", -10, -5)
		row:SetScript("OnMouseUp", function() UI.OpenSettingsPage(def.page) end)
		local sumFs = text(row, "GameFontHighlightSmall", "RIGHT"); sumFs:SetWidth(140)
		sumFs:SetPoint("RIGHT", b, "LEFT", -10, 0); sumFs:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
		controls[#controls + 1] = function()
			sumFs:SetText((def.summary()))
			local on = settingEnabled(def)   -- (greyed out while its parent is off)
			row:SetAlpha(on and 1 or 0.4); b:EnableMouse(on); row:EnableMouse(on)
		end
	elseif def.range then
		local r = def.range
		local value = text(row, "GameFontHighlight", "RIGHT"); value:SetWidth(80)
		value:SetPoint("TOPRIGHT", row, "TOPRIGHT", -10, -8); value:SetTextColor(C.accent[1], C.accent[2], C.accent[3])
		local s = rangeSlider(row, r, function(lo, hi) r.set(NQ.db, lo, hi); value:SetText(rangeText(lo, hi)) end)
		s:SetPoint("RIGHT", value, "LEFT", -10, 0)
		controls[#controls + 1] = function() local lo, hi = r.get(NQ.db); s:Set(lo, hi); value:SetText(rangeText(lo, hi)) end
	elseif def[4] then
		local fmt, step = def[7], def[6]
		local value = text(row, "GameFontHighlight", "RIGHT"); value:SetWidth(70)
		value:SetPoint("TOPRIGHT", row, "TOPRIGHT", -10, -8); value:SetTextColor(C.accent[1], C.accent[2], C.accent[3])
		local s = flatSlider(row, def[4], def[5], step, function(v)
			NQ.db[key] = v; value:SetText(fmt(v))
		end)
		s:SetPoint("RIGHT", value, "LEFT", -10, 0)
		controls[#controls + 1] = function()
			s:SetValue(NQ.db[key]); value:SetText(fmt(NQ.db[key]))
			local on = settingEnabled(def)   -- (greyed out while its parent is off)
			row:SetAlpha(on and 1 or 0.4); s:EnableMouse(on)
		end
	elseif def.choice then   -- one of a few values: a dropdown on the right, its list opening under it
		local function labelOf(v) for _, o in ipairs(def.choice) do if o[1] == v then return o[2] end end return "" end
		local dd = CreateFrame("Button", nil, row, "BackdropTemplate")
		dd:SetSize(180, 22); dd:SetPoint("TOPRIGHT", row, "TOPRIGHT", -10, -5)
		flatBackdrop(dd, C.button, C.border)
		local ddText = dd:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
		ddText:SetPoint("LEFT", 8, 0); ddText:SetPoint("RIGHT", -22, 0); ddText:SetJustifyH("LEFT")
		local arrow = dd:CreateTexture(nil, "OVERLAY"); arrow:SetTexture("Interface\\Buttons\\UI-SortArrow")
		arrow:SetSize(9, 8); arrow:SetPoint("RIGHT", -8, 0); arrow:SetTexCoord(0, 0.5625, 0, 1)
		arrow:SetVertexColor(C.accent[1], C.accent[2], C.accent[3])
		local ddhl = dd:CreateTexture(nil, "HIGHLIGHT"); ddhl:SetAllPoints(true); ddhl:SetColorTexture(1, 1, 1, 0.10)
		-- the list: over everything, closed by a pick, a click anywhere else or the window hiding
		local catcher = CreateFrame("Button", nil, UIParent)
		catcher:SetAllPoints(UIParent); catcher:SetFrameStrata("FULLSCREEN_DIALOG"); catcher:Hide()
		local list = CreateFrame("Frame", nil, catcher, "BackdropTemplate")
		list:SetPoint("TOPRIGHT", dd, "BOTTOMRIGHT", 0, -2); list:SetWidth(180)
		flatBackdrop(list, C.header, C.border)
		catcher:SetScript("OnClick", function() catcher:Hide() end)
		row:HookScript("OnHide", function() catcher:Hide() end)
		local items = {}
		for k, opt in ipairs(def.choice) do
			local b = CreateFrame("Button", nil, list)
			b:SetSize(178, 22); b:SetPoint("TOPLEFT", 1, -1 - 22 * (k - 1))
			b.label = b:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
			b.label:SetPoint("LEFT", 8, 0); b.label:SetText(opt[2])
			local hl = b:CreateTexture(nil, "HIGHLIGHT"); hl:SetAllPoints(true); hl:SetColorTexture(1, 1, 1, 0.10)
			b:SetScript("OnClick", function()
				catcher:Hide()
				if NQ.db[key] == opt[1] then return end
				NQ.db[key] = opt[1]
				for _, f in ipairs(controls) do f() end   -- sub-options follow at once
				if srelayout then srelayout() end   -- and only the chosen mode's show
			end)
			items[k] = b
		end
		list:SetHeight(22 * #def.choice + 2)
		dd:SetScript("OnClick", function()
			if catcher:IsShown() then catcher:Hide(); return end
			for k, b in ipairs(items) do
				if NQ.db[key] == def.choice[k][1] then b.label:SetTextColor(C.accent[1], C.accent[2], C.accent[3])
				else b.label:SetTextColor(0.85, 0.86, 0.88) end
			end
			catcher:Show()
		end)
		controls[#controls + 1] = function() ddText:SetText(labelOf(NQ.db[key])) end
	else
		local sw = switch(row, function(on)
			NQ.db[key] = on
			if UI.CheckBagGlow then UI.CheckBagGlow() end
			for _, f in ipairs(controls) do f() end   -- sub-options follow their parent at once
		end)
		sw:SetPoint("TOPRIGHT", row, "TOPRIGHT", -10, -7)
		local enabled = true
		row:SetScript("OnMouseUp", function() if enabled then sw:Click() end end)   -- the whole row flips the switch
		local choose
		if def.page then   -- drills into its page
			-- (always takes the click while the row is usable, so a click on it never falls through to the row's switch)
			choose = flatButton(row, "Choose", 84, false, function() if enabled then UI.OpenSettingsPage(def.page) end end)
			choose:SetHeight(22); choose:SetPoint("RIGHT", sw, "LEFT", -10, 0)
		end
		local sumFs, warnIcon
		if def.summary then   -- e.g. how many dungeons are checked; red with a warning sign when on with none
			sumFs = text(row, "GameFontHighlightSmall", "RIGHT"); sumFs:SetWidth(140)
			sumFs:SetPoint("RIGHT", choose or sw, "LEFT", -10, 0)
			warnIcon = row:CreateTexture(nil, "ARTWORK"); warnIcon:SetTexture(WARN_ART); warnIcon:SetSize(14, 14)
			warnIcon:SetVertexColor(1, 0.3, 0.3)
		end
		controls[#controls + 1] = function()
			sw:Set(NQ.db[key])
			enabled = settingEnabled(def)   -- greyed out while its parent (or theirs) is off
			row:SetAlpha(enabled and 1 or 0.4); sw:EnableMouse(enabled)
			if choose then choose:EnableMouse(enabled) end
			if sumFs then
				local t, empty = def.summary()
				local warn = empty and NQ.db[key] and enabled
				sumFs:SetText(t)
				if warn then sumFs:SetTextColor(1, 0.3, 0.3) else sumFs:SetTextColor(C.dim[1], C.dim[2], C.dim[3]) end
				warnIcon:ClearAllPoints(); warnIcon:SetPoint("RIGHT", sumFs, "RIGHT", -(sumFs:GetStringWidth() or 0) - 5, 0)
				if warn then warnIcon:Show() else warnIcon:Hide() end
			end
		end
	end
	return h, row
end

local SECTION_H = 34
local function sectionHeader(content, y, title)
	local f = CreateFrame("Frame", nil, content)
	f:SetPoint("TOPLEFT", 0, y); f:SetSize(CONTENT_W, SECTION_H)
	local fs = text(f, "GameFontNormal"); fs:SetPoint("TOPLEFT", 4, -14)
	fs:SetText(title:upper()); fs:SetTextColor(C.accent[1], C.accent[2], C.accent[3])
	local line = tex(f, "ARTWORK", C.border); line:SetHeight(1)
	line:SetPoint("LEFT", fs, "RIGHT", 8, 0); line:SetPoint("RIGHT", f, "RIGHT", -4, 0)
	return SECTION_H, f
end

local controls = {}
local function refreshSettings() for _, f in ipairs(controls) do f() end end

-- Pages: the settings window shows one page at a time in its scrolling body. "main" is the list of SECTIONS; a
-- setting with page = name drills into PAGES[name]: the header shows a back arrow and the page's title after
-- "Settings /", the footer only an OK button (back too), and Escape goes back instead of closing the window.
-- PAGES[name] = { title, build(content, width) -> fill } where fill() (run each time the page opens) lays the page
-- out and returns its content height. A page is built the first time it opens.
local PAGES = {}
local pages, current = {}, nil   -- built pages: name -> {holder, scroll, fill}; the page shown
local titleFs, backBtn, mainButtons, okBtn, escBack
local BACK_ART = "Interface\\AddOns\\NoobQuest\\media\\Back"   -- tools/make_media.py

-- The main page has the same search row as the full route window: typing 2+ letters shows only the settings whose
-- label, description or section name holds the text, under their section headings (a sub-option brings the options
-- it hangs from along, since they switch it on), with a count line on top. The search stays on when the window closes.
PAGES.main = { "Settings", search = true, function(content, _, holder, scroll)
	local byKey = {}
	for _, sec in ipairs(SECTIONS) do
		for _, def in ipairs(sec[2]) do byKey[def[1]] = def; def._up = def.parent and byKey[def.parent] or nil end
	end
	local plain = NQ.Guide and NQ.Guide.Plain or function(t) return t end
	sentries = {}
	local nSettings = 0
	for _, sec in ipairs(SECTIONS) do
		local h, f = sectionHeader(content, 0, sec[1])
		local head = { kind = "section", frame = f, h = h }
		sentries[#sentries + 1] = head
		for _, def in ipairs(sec[2]) do
			local rh, row = settingRow(content, 0, def, controls)
			nSettings = nSettings + 1
			sentries[#sentries + 1] = { kind = "row", frame = row, h = rh, def = def, head = head,
				find = (plain(def[2]) .. "\n" .. plain(def[3]) .. "\n" .. sec[1]):lower() }
		end
	end
	sinfo = text(content, "GameFontHighlightSmall"); sinfo:SetPoint("TOPLEFT", 4, -8); sinfo:SetWidth(CONTENT_W - 8)
	sinfo:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	setSettingsQuery = function(q)
		q = q or ""
		if q == squery then return end
		squery = q
		if current == "main" then scroll:SetContentHeight(sfill()); scroll.ScrollToTop() end
	end
	sbox = searchBox(holder, HEAD_H, PAD, "Search settings...", setSettingsQuery)
	srelayout = function() if current == "main" then scroll:SetContentHeight(sfill()) end end
	-- lays the page out for the search; returns its content height
	sfill = function()
		local q = searchQuery(squery)
		local show = {}
		local nMatch = 0
		if q ~= "" then
			for _, e in ipairs(sentries) do
				if e.kind == "row" and e.find:find(q, 1, true) then
					nMatch = nMatch + 1
					show[e] = true; show[e.head] = true
					local p = e.def._up   -- the options it hangs from
					while p do
						for _, o in ipairs(sentries) do if o.def == p then show[o] = true end end
						p = p._up
					end
				end
			end
		end
		local y = 0
		if q ~= "" then
			sinfo:SetText(nMatch .. " of " .. nSettings .. " settings match"
				.. (nMatch == 0 and "  -  |cff8a8c90Clear shows every setting|r" or ""))
			sinfo:Show()
			y = -26
		else
			sinfo:Hide()
		end
		local any = false
		for _, e in ipairs(sentries) do
			if (q == "" or show[e]) and not (e.def and settingHidden(e.def)) then
				if e.kind == "section" and any then y = y - 6 end   -- a gap before each section after the first
				any = true
				e.frame:ClearAllPoints(); e.frame:SetPoint("TOPLEFT", content, "TOPLEFT", 0, y); e.frame:Show()
				y = y - e.h
			else
				e.frame:Hide()
			end
		end
		return 8 - y + (any and 6 or 0)
	end
	return sfill
end }

-- a page's leave() (PAGES[name].leave) runs when another page opens or the window closes
local function leavePage()
	local d = current and PAGES[current]
	if d and d.leave then d.leave() end
end

local function openPage(name)
	local def = PAGES[name]
	if not def then return end
	if current ~= name then leavePage() end
	if sbox then sbox:ClearFocus() end
	local p = pages[name]
	if not p then
		local holder = CreateFrame("Frame", nil, settings); holder:SetAllPoints(true)   -- (hiding it hides its scroll bar too)
		local top = HEAD_H + (def.search and SEARCH_H or 0)   -- (def.search: the page has a search row under the header)
		local scroll, content = scrollArea(holder, top + 1, FOOT_H + 1, VIEW_H - (top - HEAD_H), PAD)
		content:SetWidth(CONTENT_W)
		p = { holder = holder, scroll = scroll }
		p.fill = def[2](content, CONTENT_W, holder, scroll)
		pages[name] = p
	end
	current = name
	for n, o in pairs(pages) do if n ~= name then o.holder:Hide() end end
	p.holder:Show()
	p.scroll:SetContentHeight(p.fill())
	local main = name == "main"
	titleFs:SetText(ACCENT_HEX .. "Noob|r|cffffffffQuest|r  |cff8a8c90Settings"
		.. (main and "|r" or " /|r  |cffffffff" .. def[1] .. "|r"))
	titleFs:ClearAllPoints()
	for _, b in ipairs(mainButtons) do if main then b:Show() else b:Hide() end end
	if main then
		backBtn:Hide(); okBtn:Hide(); titleFs:SetPoint("LEFT", PAD, 0)
	else
		backBtn:Show(); okBtn:Show(); titleFs:SetPoint("LEFT", backBtn, "RIGHT", 12, 0)
	end
	-- Escape: on the main page it closes the window; on a drill-down page it hides escBack instead, which goes back
	escapeCloses("NoobQuestSettings", main)
	if main then escBack:Hide() else escBack:Show() end
end
local function goBack() openPage("main"); refreshSettings() end

-- back button: our white arrow art and "Back", one clickable button, dim until hovered (like the close X)
local function backArrow(parent, onClick)
	local b = CreateFrame("Button", nil, parent)
	local hl = b:CreateTexture(nil, "HIGHLIGHT"); hl:SetAllPoints(true); hl:SetColorTexture(1, 1, 1, 0.08)
	local a = b:CreateTexture(nil, "ARTWORK"); a:SetTexture(BACK_ART); a:SetSize(16, 16); a:SetPoint("LEFT", 6, 0)
	local fs = text(b, "GameFontHighlight"); fs:SetPoint("LEFT", a, "RIGHT", 5, 0); fs:SetText("Back")
	b:SetSize(6 + 16 + 5 + math.max(fs:GetStringWidth() or 0, 30) + 8, 28)
	local function tint(c) a:SetVertexColor(c[1], c[2], c[3]); fs:SetTextColor(c[1], c[2], c[3]) end
	tint(C.dim)
	b:SetScript("OnEnter", function() tint(C.accent) end)
	b:SetScript("OnLeave", function() tint(C.dim) end)
	b:SetScript("OnClick", onClick)
	return b
end

local function buildSettings()
	settings = CreateFrame("Frame", "NoobQuestSettings", UIParent, "BackdropTemplate")
	settings:SetSize(SET_W, SET_H)
	flatBackdrop(settings, C.bg, C.border)
	settings:SetMovable(true); settings:EnableMouse(true); settings:SetClampedToScreen(true)
	settings:SetFrameStrata("DIALOG")
	settings:SetToplevel(true)   -- (see buildRoute)
	if not restorePos(settings) then settings:SetPoint("CENTER") end
	settings:Hide()   -- new frames start shown; the toggle shows it
	-- Escape closes it (openPage keeps it in UISpecialFrames on the main page); on a drill-down page Escape hides
	-- this stand-in instead, and that goes back to the main page
	escBack = CreateFrame("Frame", "NoobQuestSettingsBack", UIParent); escBack:Hide()
	escapeCloses("NoobQuestSettingsBack", true)
	-- (next frame: going back puts the window into UISpecialFrames again, which the game's Escape loop is still walking)
	escBack:SetScript("OnHide", function()
		if settings:IsShown() and current ~= "main" then C_Timer.After(0, function() if current ~= "main" then goBack() end end) end
	end)

	-- header: drag handle, a back button (on a drill-down page), branded title with the page, close X
	local head = headerBand(settings, HEAD_H, function() settings:Hide() end)
	head:EnableMouse(true); head:RegisterForDrag("LeftButton")
	head:SetScript("OnDragStart", function() settings:StartMoving() end)
	head:SetScript("OnDragStop", function() settings:StopMovingOrSizing(); UI.SavePos(settings) end)
	backBtn = backArrow(head, goBack)
	backBtn:SetPoint("LEFT", PAD - 6, 0)
	titleFs = text(head, "GameFontNormalLarge")

	-- footer
	local foot = footerBand(settings, FOOT_H)
	local apply = flatButton(foot, "Apply and re-route", 160, true, function() settings:Hide(); NQ.Guide.ForceReroute() end)
	apply:SetPoint("LEFT", PAD, 0)
	local close = flatButton(foot, "Close", 80, false, function() settings:Hide() end)
	close:SetPoint("RIGHT", -PAD, 0)
	local defaults = flatButton(foot, "Defaults", 90, false, function()
		for _, sec in ipairs(SECTIONS) do
			for _, def in ipairs(sec[2]) do
				for _, k in ipairs(def.button and {} or def.range and def.range.keys or { def[1] }) do NQ.db[k] = NQ.defaults[k] end
			end
		end
		refreshSettings()
	end)
	defaults:SetPoint("RIGHT", close, "LEFT", -8, 0)
	mainButtons = { apply, close, defaults }   -- (a drill-down page has only OK)
	okBtn = flatButton(foot, "OK", 80, true, goBack)
	okBtn:SetPoint("RIGHT", -PAD, 0)

	openPage("main")
	-- reopened: back on the main page; values may have changed (slash commands, other characters)
	settings:SetScript("OnShow", function() settings:Raise(); openPage("main"); refreshSettings() end)
	settings:SetScript("OnHide", function() escBack:Hide(); leavePage(); if sbox then sbox:ClearFocus() end end)
	settings:SetScript("OnMouseDown", function() if sbox then sbox:ClearFocus() end end)   -- a click elsewhere leaves the search box
	refreshSettings()
end

function UI.ShowSettings()
	if not settings then buildSettings() end
	settings:Show()
end

function UI.ToggleSettings()
	if not settings then buildSettings() end
	if settings:IsShown() then settings:Hide() else settings:Show() end
end

-- (for the offline test) types q in the settings search box; returns the keys of the settings shown, in order, and
-- the match count line (nil while not searching)
function UI.SettingsSearch(q)
	UI.ShowSettings(); openPage("main")
	sbox:SetText(q)
	setSettingsQuery(q)
	local keys = {}
	for _, e in ipairs(sentries) do if e.kind == "row" and e.frame:IsShown() then keys[#keys + 1] = e.def[1] end end
	return keys, sinfo:IsShown() and sinfo:GetText() or nil
end

-- the settings window, open on a drill-down page (PAGES[name])
function UI.OpenSettingsPage(name)
	UI.ShowSettings()
	openPage(name)
end

-- ------------------------------------------------------------------ page: dungeon list ("Prioritize specific dungeons")
-- Every dungeon with a quest this character could ever do (NQ.Router.DungeonList), its level range, how many of its
-- quests that is (and how many are done), and a check box; the checked ones are saved per character
-- (NoobQuestCharDB.mustDungeons) and the planner treats them as a must (Router.lua "dungeon priority").
local DL_ROW, DL_TOP = 30, 30
local dungeonCount = 0

-- a zone's or dungeon's level range coloured like the game colours quests, against our level: inside the range
-- yellow; below it by its lowest level (yellow up to 2 above us, orange 3-4, red 5+), above it by its highest level
-- (yellow within 2, then green, grey once the game counts it trivial: Classic's grey level). Returns r, g, b.
function UI.LevelColor(low, high)
	local L = math.floor(NQ.state.level or UnitLevel("player") or 1)
	high = math.max(high or low, low)
	if low <= 0 or (L >= low and L <= high) then return 1, 0.82, 0 end
	if L < low then
		local d = low - L
		if d >= 5 then return 1, 0.1, 0.1 elseif d >= 3 then return 1, 0.5, 0.25 end
		return 1, 0.82, 0
	end
	local grey = L <= 5 and 0 or L < 40 and (L - math.floor(L / 10) - 5) or (L - math.floor(L / 5) - 1)
	if high <= grey then return 0.5, 0.5, 0.5 end
	if L - high <= 2 then return 1, 0.82, 0 end
	return 0.25, 0.75, 0.25
end

local function checkBox(parent, onToggle)
	local b = CreateFrame("Button", nil, parent, "BackdropTemplate")
	b:SetSize(16, 16)
	flatBackdrop(b, C.track, C.border)
	b.mark = tex(b, "OVERLAY", C.accent); b.mark:SetPoint("TOPLEFT", 3, -3); b.mark:SetPoint("BOTTOMRIGHT", -3, 3)
	function b.Set(_, on) b.on = on and true or false; if b.on then b.mark:Show() else b.mark:Hide() end end
	b:SetScript("OnClick", function() b:Set(not b.on); onToggle(b.on) end)
	return b
end

PAGES.dungeons = { "Prioritize specific dungeons", function(content, width)
	local intro = text(content, "GameFontHighlightSmall"); intro:SetPoint("TOPLEFT", 4, -8); intro:SetWidth(width - 8)
	intro:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	intro:SetText("Only checked dungeons are routed: each gets every quest that fits your level planned before its run. Other dungeons are left out.")
	local rows = {}
	local AKA = { [1477] = "Sunken Temple" }   -- common names, shown after the dungeon's own
	return function()   -- (counts follow quests done since the page last opened)
		local list = NQ.Router.DungeonList()
		local must = NQ.char.mustDungeons
		for i, e in ipairs(list) do
			local r = rows[i]
			if not r then
				r = CreateFrame("Button", nil, content)
				r:SetSize(width, DL_ROW)
				local hl = r:CreateTexture(nil, "BACKGROUND"); hl:SetAllPoints(true); hl:SetColorTexture(C.row[1], C.row[2], C.row[3], C.row[4]); hl:Hide()
				r:SetScript("OnEnter", function() hl:Show() end); r:SetScript("OnLeave", function() hl:Hide() end)
				r.box = checkBox(r, function(on) NQ.char.mustDungeons[r.did] = on or nil end)
				r.box:SetPoint("LEFT", 8, 0)
				r:SetScript("OnClick", function() r.box:Click() end)   -- the whole row toggles it
				r.name = text(r, "GameFontHighlight"); r.name:SetPoint("LEFT", r.box, "RIGHT", 10, 0)
				r.info = text(r, "GameFontHighlightSmall", "RIGHT"); r.info:SetPoint("RIGHT", -8, 0)
				r.info:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
				rows[i] = r
			end
			r:SetPoint("TOPLEFT", 0, -(DL_TOP + (i - 1) * DL_ROW))
			r.did = e[1]
			r.name:SetText(e[2] .. (AKA[e[1]] and (" (" .. AKA[e[1]] .. ")") or "") .. "  |cff8a8c90" .. e[3] .. "-" .. e[4] .. "|r")
			r.name:SetTextColor(UI.LevelColor(e[3], e[4]))
			r.info:SetText("up to " .. e[5] .. (e[5] == 1 and " quest" or " quests") .. (e[6] > 0 and (" (" .. e[6] .. " done)") or ""))
			r.box:Set(must[e[1]])
			r:Show()
		end
		for i = #list + 1, #rows do rows[i]:Hide() end
		dungeonCount = #list
		return DL_TOP + #list * DL_ROW + 4
	end
end }

-- the dungeon list page; returns how many dungeons it lists
function UI.ShowDungeonList()
	UI.OpenSettingsPage("dungeons")
	return dungeonCount
end

-- ------------------------------------------------------------------ page: chain list ("Attunement/Chain")
-- Every chain NoobQuest knows for our faction (NQ.Router.ChainList): its name, what it is, how many of its quests are done, and a check
-- box; the checked ones are saved per character (NoobQuestCharDB.mustChains) and the planner puts their steps first
-- (Router.lua "attunements and chains").
PAGES.chains = { "Attunement/Chain", function(content, width)
	local intro = text(content, "GameFontHighlightSmall"); intro:SetPoint("TOPLEFT", 4, -8); intro:SetWidth(width - 8)
	intro:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	intro:SetText("With a chain checked the plan is only that chain: every step the game offers you now, elite and dungeon steps included. Nothing else is planned.")
	local rows, CH_ROW = {}, 38   -- (two lines a row: the name and its count, the note under them)
	return function()   -- (counts follow quests done since the page last opened)
		local must = NQ.char.mustChains
		for i, c in ipairs(NQ.Router.ChainList()) do
			local r = rows[i]
			if not r then
				r = CreateFrame("Button", nil, content)
				r:SetSize(width, CH_ROW)
				local hl = r:CreateTexture(nil, "BACKGROUND"); hl:SetAllPoints(true); hl:SetColorTexture(C.row[1], C.row[2], C.row[3], C.row[4]); hl:Hide()
				r:SetScript("OnEnter", function() hl:Show() end); r:SetScript("OnLeave", function() hl:Hide() end)
				r.box = checkBox(r, function(on) NQ.char.mustChains[r.last] = on or nil end)
				r.box:SetPoint("TOPLEFT", 8, -6)
				r:SetScript("OnClick", function() r.box:Click() end)   -- the whole row toggles it
				r.info = text(r, "GameFontHighlightSmall", "RIGHT"); r.info:SetPoint("TOPRIGHT", -8, -7)
				r.info:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
				r.name = text(r, "GameFontHighlight"); r.name:SetPoint("TOPLEFT", r.box, "TOPRIGHT", 10, 4)
				r.name:SetPoint("RIGHT", r.info, "LEFT", -12, 0)
				r.note = text(r, "GameFontHighlightSmall"); r.note:SetPoint("TOPLEFT", r.name, "BOTTOMLEFT", 0, -3)
				r.note:SetPoint("RIGHT", r, "RIGHT", -8, 0)
				r.note:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
				r.name:SetWordWrap(false); r.note:SetWordWrap(false)
				rows[i] = r
			end
			r:SetPoint("TOPLEFT", 0, -(DL_TOP + (i - 1) * CH_ROW))
			r.last = c[1]
			local n, done = NQ.Router.ChainOffer(c[1])
			r.name:SetText(c[2])
			r.note:SetText(c[3])
			r.info:SetText(done .. " of " .. n .. " quests done")
			r.box:Set(must[c[1]])
			r:Show()
		end
		return DL_TOP + #NQ.Router.ChainList() * CH_ROW + 4
	end
end }

-- ------------------------------------------------------------------ page: zone picker ("Zone by zone" > Zone)
-- Every zone with a quest this character can still do (NQ.Router.ZoneList) as a table: the zone, its level range, and
-- for the quests within the player's settings and for all of them: how many, their XP and an estimate of XP per hour
-- (Router.lua zoneEstimate). A column's header sorts the rows by it (again: the other way); lowest level first at
-- the start. One zone at a time (NoobQuestCharDB.zonePick); a new pick re-routes when the page is left.
do   -- (its own block: the file is near Lua 5.1's 200 locals)
	local ZL_ROW, ZL_INTRO = 22, 46
	local ZL_HEAD = ZL_INTRO + 36   -- rows start under the intro, the group titles and the column headers
	local zoneRows, zonePicked0 = 0, nil
	local SORT_ART = "Interface\\Buttons\\UI-SortArrow"

	local function kxp(v)
		if v >= 1000 then return string.format("%.1fk", v / 1000) end
		return tostring(math.floor(v + 0.5))
	end
	local function rate(s) return s.secs > 0 and (s.xp / s.secs * 3600) or 0 end
	-- the columns: x, width, header, the value it sorts by, its cell text; numbers sort highest first at first click
	local COLS = {
		{ 32, 160, "Zone", function(e) return e.name end, nil, asc = true },
		{ 192, 50, "Levels", function(e) return e.low * 100 + e.high end,
			function(e) return e.low > 0 and (e.low .. (e.high > e.low and ("-" .. e.high) or "")) or "" end, asc = true },
	}
	for g, part in ipairs({ "fit", "all" }) do
		local x = 250 + (g - 1) * 152
		COLS[#COLS + 1] = { x, 40, "Quests", function(e) return e[part].n end, function(e) return tostring(e[part].n) end }
		COLS[#COLS + 1] = { x + 40, 52, "XP", function(e) return e[part].xp end, function(e) return kxp(e[part].xp) end }
		COLS[#COLS + 1] = { x + 92, 56, "XP/h", function(e) return rate(e[part]) end,
			function(e) return e[part].n > 0 and kxp(rate(e[part])) or "-" end }
	end
	local sortCol, sortAsc = 2, true

	PAGES.zones = { "Specific zone: choose a zone", function(content, width)
		local intro = text(content, "GameFontHighlightSmall"); intro:SetPoint("TOPLEFT", 4, -8); intro:SetWidth(width - 8)
		intro:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
		intro:SetText("One zone at a time. Its quests within your settings come first, in the quickest order; then the rest of "
			.. "its quests. Numbers are for quests you can still do. XP per hour is an estimate. Click a column to sort by it.")
		for g, label in ipairs({ "Within your settings", "All quests" }) do
			local x = COLS[3 + (g - 1) * 3][1]
			local fs = text(content, "GameFontNormalSmall", "CENTER"); fs:SetWordWrap(false)
			fs:SetPoint("TOPLEFT", x, -ZL_INTRO); fs:SetWidth(148); fs:SetText(label)
			local line = tex(content, "ARTWORK", C.border); line:SetHeight(1)
			line:SetPoint("TOPLEFT", x + 4, -(ZL_INTRO + 14)); line:SetWidth(140)
		end
		local rows, heads, list = {}, {}, {}
		local function refresh()
			for _, r in ipairs(rows) do if r:IsShown() then r.box:Set(NQ.char.zonePick == r.z) end end
		end
		local function draw()
			local c = COLS[sortCol]
			local key = c[4]
			local sorted = {}
			for i, e in ipairs(list) do sorted[i] = e end
			table.sort(sorted, function(a, b)
				local ka, kb = key(a), key(b)
				if ka ~= kb then if sortAsc then return ka < kb end return ka > kb end
				if a.low ~= b.low then return a.low < b.low end
				return a.name < b.name
			end)
			for i, h in ipairs(heads) do
				local on = i == sortCol
				local col = on and C.accent or C.dim
				h.fs:SetTextColor(col[1], col[2], col[3])
				if on then
					h.arrow:SetTexCoord(0, 0.5625, sortAsc and 1 or 0, sortAsc and 0 or 1)
					h.arrow:Show()
				else h.arrow:Hide() end
			end
			for i, e in ipairs(sorted) do
				local r = rows[i]
				r:SetPoint("TOPLEFT", 0, -(ZL_HEAD + (i - 1) * ZL_ROW))
				r.z = e.z
				local cr, cg, cb = UI.LevelColor(e.low, e.high)
				r.cells[1]:SetText(e.name .. (e.z == r.here and "  |cff8a8c90(here)|r" or ""))
				r.cells[1]:SetTextColor(cr, cg, cb)
				for j = 2, #COLS do r.cells[j]:SetText(COLS[j][5](e)) end
				r.cells[2]:SetTextColor(cr, cg, cb)
				for j = 3, #COLS do
					local dim = e[j <= 5 and "fit" or "all"].n == 0
					local col = dim and C.dim or { 1, 1, 1 }
					r.cells[j]:SetTextColor(col[1], col[2], col[3])
				end
			end
			refresh()
		end
		for i, c in ipairs(COLS) do
			local h = CreateFrame("Button", nil, content)
			h:SetPoint("TOPLEFT", c[1], -(ZL_INTRO + 18)); h:SetSize(c[2], 16)
			local hl = h:CreateTexture(nil, "HIGHLIGHT"); hl:SetAllPoints(true); hl:SetColorTexture(1, 1, 1, 0.08)
			h.fs = text(h, "GameFontHighlightSmall", i == 1 and "LEFT" or "RIGHT"); h.fs:SetWordWrap(false)
			h.fs:SetText(c[3])
			h.arrow = h:CreateTexture(nil, "ARTWORK"); h.arrow:SetTexture(SORT_ART); h.arrow:SetSize(9, 8)
			if i == 1 then
				h.fs:SetPoint("LEFT", 0, 0)
				h.arrow:SetPoint("LEFT", h.fs, "RIGHT", 3, 0)
			else
				h.fs:SetPoint("RIGHT", -4, 0)
				h.arrow:SetPoint("RIGHT", h.fs, "LEFT", -2, 0)
			end
			h:SetScript("OnClick", function()
				if sortCol == i then sortAsc = not sortAsc else sortCol, sortAsc = i, c.asc or false end
				draw()
			end)
			heads[i] = h
		end
		return function()
			zonePicked0 = zonePicked0 == nil and (NQ.char.zonePick or false) or zonePicked0
			list = NQ.Router.ZoneList(NQ.state)
			local here = NQ.state.pos and NQ.state.pos[4]
			for i = 1, #list do
				local r = rows[i]
				if not r then
					r = CreateFrame("Button", nil, content)
					r:SetSize(width, ZL_ROW)
					local hl = r:CreateTexture(nil, "BACKGROUND"); hl:SetAllPoints(true); hl:SetColorTexture(C.row[1], C.row[2], C.row[3], C.row[4]); hl:Hide()
					r:SetScript("OnEnter", function() hl:Show() end); r:SetScript("OnLeave", function() hl:Hide() end)
					r.box = checkBox(r, function() NQ.char.zonePick = r.z; refresh() end)   -- (one at a time: a click picks)
					r.box:SetPoint("LEFT", 8, 0)
					r:SetScript("OnClick", function() r.box:Click() end)   -- the whole row picks it
					r.cells = {}
					for j, c in ipairs(COLS) do
						local fs = text(r, j == 1 and "GameFontHighlight" or "GameFontHighlightSmall", j == 1 and "LEFT" or "RIGHT")
						fs:SetWordWrap(false); fs:SetWidth(c[2] - 4)
						fs:SetPoint("LEFT", c[1], 0)
						r.cells[j] = fs
					end
					rows[i] = r
				end
				r.here = here
				r:Show()
			end
			for i = #list + 1, #rows do rows[i]:Hide() end
			draw()
			zoneRows = #list
			return ZL_HEAD + #list * ZL_ROW + 4
		end
	end, leave = function()
		local was = zonePicked0
		zonePicked0 = nil
		if was ~= nil and (NQ.char.zonePick or false) ~= was and NQ.Router.SpecificOn() then NQ.Guide.ForceReroute(true) end
	end }

	-- the zone picker page; returns how many zones it lists
	function UI.ShowZones()
		UI.OpenSettingsPage("zones")
		return zoneRows
	end
end

-- ------------------------------------------------------------------ page: skipped quests ("Skipped quests")
-- Every quest skipped on this character (NoobQuestCharDB.skipped), lowest level first, with why it was left out and a
-- check box: checked = still skipped. Unchecked ones are un-skipped when the page is left (Back, OK, Escape or the
-- window closing) and planned in again (Guide.Unskip); until then a box can be checked back.
local SK_WHY = { player = "you skipped it", dungeon = "its dungeon run was skipped", closed = "no longer offered to you" }
local skippedRows, skippedList, skippedClear = 0, nil, nil
local SK_TOP = 40   -- rows start under the intro and the Clear all skips button
local unskip = {}   -- quest -> true: unchecked on the page, un-skipped when it is left

PAGES.skipped = { "Skipped quests", function(content, width)
	-- Clear all skips: unchecks every quest listed (un-skipped when the page is left, like unchecking each one)
	local rows = {}
	local clear = flatButton(content, "Clear all skips", 120, false, function()
		for id in pairs(NQ.char.skipped) do unskip[id] = true end
		for _, r in ipairs(rows) do if r:IsShown() then r.box:Set(false) end end
	end)
	clear:SetHeight(22); clear:SetPoint("TOPRIGHT", content, "TOPRIGHT", -8, -6)
	skippedClear = clear
	local intro = text(content, "GameFontHighlightSmall"); intro:SetPoint("TOPLEFT", 4, -8); intro:SetWidth(width - 8 - 135)
	intro:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
	intro:SetText("Checked quests stay skipped. Uncheck a quest to plan it again; it is put back when you leave this page.")
	local empty = text(content, "GameFontHighlight"); empty:SetPoint("TOPLEFT", 8, -(SK_TOP + 8))
	empty:SetText("No skipped quests on this character.")
	skippedList = rows
	return function()
		local list = {}
		for id, why in pairs(NQ.char.skipped) do list[#list + 1] = { id, why } end
		for id in pairs(unskip) do if not NQ.char.skipped[id] then unskip[id] = nil end end
		local Q, F = NQ.Q, NQ.F
		local function name(id) local q = Q[id]; return q and q[F.NAME] or ("Quest " .. id) end
		table.sort(list, function(a, b)
			local qa, qb = Q[a[1]], Q[b[1]]
			local la, lb = qa and qa[F.QL] or 0, qb and qb[F.QL] or 0
			if la ~= lb then return la < lb end
			return name(a[1]) < name(b[1])
		end)
		for i, e in ipairs(list) do
			local r = rows[i]
			if not r then
				r = CreateFrame("Button", nil, content)
				r:SetSize(width, DL_ROW)
				local hl = r:CreateTexture(nil, "BACKGROUND"); hl:SetAllPoints(true); hl:SetColorTexture(C.row[1], C.row[2], C.row[3], C.row[4]); hl:Hide()
				r:SetScript("OnEnter", function() hl:Show() end); r:SetScript("OnLeave", function() hl:Hide() end)
				r.box = checkBox(r, function(on) unskip[r.qid] = (not on) or nil end)
				r.box:SetPoint("LEFT", 8, 0)
				r:SetScript("OnClick", function() r.box:Click() end)   -- the whole row toggles it
				r.name = text(r, "GameFontHighlight"); r.name:SetPoint("LEFT", r.box, "RIGHT", 10, 0)
				r.info = text(r, "GameFontHighlightSmall", "RIGHT"); r.info:SetPoint("RIGHT", -8, 0)
				r.info:SetTextColor(C.dim[1], C.dim[2], C.dim[3])
				rows[i] = r
			end
			r:SetPoint("TOPLEFT", 0, -(SK_TOP + (i - 1) * DL_ROW))
			r.qid = e[1]
			local q = Q[e[1]]
			r.name:SetText(name(e[1]) .. (q and q[F.QL] and ("  |cff8a8c90" .. q[F.QL] .. "|r") or ""))
			r.info:SetText(SK_WHY[e[2]] or "")
			r.box:Set(not unskip[e[1]])
			r:Show()
		end
		for i = #list + 1, #rows do rows[i]:Hide() end
		if #list == 0 then empty:Show(); clear:Hide() else empty:Hide(); clear:Show() end
		skippedRows = #list
		return SK_TOP + math.max(#list, 1) * DL_ROW + 4
	end
end, leave = function()
	local ids = {}
	for id in pairs(unskip) do ids[#ids + 1] = id end
	unskip = {}
	if #ids > 0 then NQ.Guide.Unskip(ids) end
end }

-- the skipped quests page; returns how many quests it lists
function UI.ShowSkipped()
	UI.OpenSettingsPage("skipped")
	return skippedRows
end
-- row i of the page as last filled ({qid, box, name, info}; tools/test_nq.py)
function UI.SkippedRow(i) return skippedList and skippedList[i] end
-- the page's Clear all skips button (tools/test_nq.py)
function UI.SkippedClearButton() return skippedClear end

-- ------------------------------------------------------------------ Escape menu button
-- A "NoobQuest" button in the game menu under Options / Shop (under EllesmereUI's buttons when that addon put
-- some there). Our own button parented to the menu, never one of Blizzard's pooled buttons (those run Logout/Quit
-- and must stay untainted); after every layout the buttons below ours move down and the menu grows to fit.
local menuBtn, menuBase, menuSet
local MENU_EXTRA = 40
local function layoutMenuButton()
	local gm = GameMenuFrame
	if InCombatLockdown() then menuBtn:Hide(); return end
	local anchor
	for b in gm.buttonPool:EnumerateActive() do
		local t = b:GetText()
		if t == BLIZZARD_STORE then anchor = b; break
		elseif t == GAMEMENU_OPTIONS then anchor = b end
	end
	if not anchor or not anchor.layoutIndex then menuBtn:Hide(); return end
	local below, gap = anchor, -12
	for _, name in ipairs({ "EllesmereUI_UnlockMenuButton", "EllesmereUI_GameMenuButton" }) do
		local e = _G[name]
		if e and e:IsShown() and e:GetParent() == gm then below, gap = e, -4; break end
	end
	menuBtn:SetSize(anchor:GetWidth(), anchor:GetHeight())
	-- match the look of the menu's own buttons (skinned flat by a UI addon, or Blizzard's red ones)
	local flat = type(anchor.Left) == "table" and anchor.Left:GetAlpha() == 0
	for _, k in ipairs({ "Left", "Middle", "Right" }) do if type(menuBtn[k]) == "table" then menuBtn[k]:SetAlpha(flat and 0 or 1) end end
	if flat then menuBtn.flatBg:Show() else menuBtn.flatBg:Hide() end
	local afs, ofs = anchor:GetFontString(), menuBtn:GetFontString()
	if afs and ofs then
		local font, size, flags = afs:GetFont()
		if font then ofs:SetFont(font, size, flags or "") end
	end
	menuBtn:SetText(ACCENT_HEX .. "Noob|r|cffffffffQuest|r")
	menuBtn:ClearAllPoints(); menuBtn:SetPoint("TOP", below, "BOTTOM", 0, gap)
	menuBtn:Show()
	for b in gm.buttonPool:EnumerateActive() do
		if b.layoutIndex and b.layoutIndex > anchor.layoutIndex then
			local p, rel, rp, px, py = b:GetPoint(1)
			if p then b:ClearAllPoints(); b:SetPoint(p, rel, rp, px, (py or 0) - MENU_EXTRA) end
		end
	end
	-- grow by our row once per layout, whether or not the layout itself reset the height
	local h = gm:GetHeight()
	if menuSet and math.abs(h - menuSet) < 0.5 then h = menuBase end
	menuBase, menuSet = h, h + MENU_EXTRA
	gm:SetHeight(menuSet)
end

function UI.AddMenuButton()
	local gm = GameMenuFrame
	if menuBtn or not gm or not gm.buttonPool or not gm.Layout then return end
	menuBtn = CreateFrame("Button", "NoobQuestGameMenuButton", gm, "MainMenuFrameButtonTemplate")
	menuBtn:SetSize(200, 36)
	menuBtn.flatBg = menuBtn:CreateTexture(nil, "BACKGROUND")
	menuBtn.flatBg:SetPoint("TOPLEFT", 2, -2); menuBtn.flatBg:SetPoint("BOTTOMRIGHT", -2, 2)
	menuBtn.flatBg:SetColorTexture(0.1, 0.1, 0.1, 0.8); menuBtn.flatBg:Hide()
	menuBtn:SetScript("OnClick", function()
		HideUIPanel(gm)
		UI.ShowSettings()
	end)
	menuBtn:Hide()
	hooksecurefunc(gm, "Layout", layoutMenuButton)
end

-- ------------------------------------------------------------------ slash commands
-- "/eq" is Blizzard's secure shortcut for /equip, and secure commands always run first, so an addon can never own it.
SLASH_NOOBQUEST1, SLASH_NOOBQUEST2, SLASH_NOOBQUEST3 = "/noobquest", "/nq", "/noobq"
local SLASHES = { "/noobquest", "/nq", "/noobq" }
SlashCmdList.NOOBQUEST = function(msg)
	msg = (msg or ""):lower()
	if msg == "config" or msg == "settings" or msg == "options" then UI.ToggleSettings()
	elseif msg == "reroute" then NQ.Guide.ForceReroute()
	elseif msg == "debug" then NQ.db.debugRoute = not NQ.db.debugRoute; NQ.Print("route debug lines " .. (NQ.db.debugRoute and "on" or "off"))
	elseif msg == "dump" then NQ.Dump("manual"); NQ.Print("state saved - /reload to write it to SavedVariables")
	elseif msg == "quests" or msg == "log" then UI.ToggleQuests()
	elseif msg == "skip" then NQ.Guide.Skip()
	elseif msg == "skipped" or msg == "unskip" then UI.ShowSkipped()
	elseif msg == "guide" then NQ.Guide.UseCached()
	elseif msg == "reset" then NQ.char.skipped = {}; NQ.char.routeIndex = 1; NQ.Guide.UseCached(); NQ.Print("skips and route position reset")
	else UI.Toggle() end
end

-- ------------------------------------------------------------------ Options > AddOns page
local function buildOptionsPage()
	local o = CreateFrame("Frame")
	o.name = "NoobQuest"
	local t = text(o, "GameFontNormalLarge"); t:SetPoint("TOPLEFT", 16, -16); t:SetText("NoobQuest")
	local d = text(o, "GameFontHighlight"); d:SetPoint("TOPLEFT", t, "BOTTOMLEFT", 0, -8); d:SetWidth(560)
	d:SetText("Safety-first leveling router: picks, orders and re-routes quests for you.\n\n" ..
		"Commands: /noobquest, /nq or /noobq (window), /nq config, /nq reroute, /nq skip, /nq skipped, /nq guide, /nq reset, /nq debug, /nq quests.\n" ..
		"(/eq is the game's own shortcut for /equip, so it cannot open NoobQuest.)")
	local b1 = button(o, "Show / hide the NoobQuest window", 240, function() UI.Toggle() end)
	b1:SetPoint("TOPLEFT", d, "BOTTOMLEFT", 0, -16)
	local b2 = button(o, "Open NoobQuest settings", 240, function() UI.ShowSettings() end)
	b2:SetPoint("TOPLEFT", b1, "BOTTOMLEFT", 0, -8)
	local b3 = button(o, "Re-route now", 240, function() NQ.Guide.ForceReroute() end)
	b3:SetPoint("TOPLEFT", b2, "BOTTOMLEFT", 0, -8)
	if Settings and Settings.RegisterCanvasLayoutCategory and Settings.RegisterAddOnCategory then
		local ok, category = pcall(Settings.RegisterCanvasLayoutCategory, o, "NoobQuest")
		if ok and category then pcall(Settings.RegisterAddOnCategory, category) end
	elseif InterfaceOptions_AddCategory then
		pcall(InterfaceOptions_AddCategory, o)
	end
end
buildOptionsPage()

-- ------------------------------------------------------------------ item tooltips
-- Like RestedXP: an item the next db.lookahead quests of the route use gets a line per quest in its tooltip (bags,
-- loot, vendor, links), so it is not sold or destroyed. NQ.Guide.ItemUses says which quests and how.
local TIP_MAX = 4
local function tagItem(tip, item)
	if not (NQ.db and NQ.db.itemTooltips ~= false and NQ.Q and NQ.Guide and NQ.Guide.started) then return end
	if not item or (canaccessvalue and not canaccessvalue(item)) then return end
	item = tonumber(item)
	local uses = item and NQ.Guide.ItemUses(item)
	if not uses or #uses == 0 then return end
	local F = NQ.F
	for k, u in ipairs(uses) do
		if k > TIP_MAX then
			tip:AddLine("|cff33ccffNoobQuest|r: and " .. (#uses - TIP_MAX) .. " more upcoming quests", 1, 1, 1)
			break
		end
		local what
		if u.role == "collect" then
			local ok, have = pcall(C_Item.GetItemCount, item)
			have = ok and type(have) == "number" and have or 0
			what = "Collect " .. math.min(have, u.count) .. "/" .. u.count .. " for"
		elseif u.role == "starts" then what = "Starts"
		elseif u.role == "use" then what = "Used in"
		else what = "Needed for" end
		tip:AddLine("|cff33ccffNoobQuest|r: " .. what .. " |cffffff00" .. (NQ.Q[u.quest][F.NAME] or ("quest " .. u.quest)) .. "|r", 1, 1, 1)
	end
	if tip.Show then tip:Show() end   -- resize to the added lines
end
UI.TagItem = tagItem
if TooltipDataProcessor and TooltipDataProcessor.AddTooltipPostCall and Enum and Enum.TooltipDataType then
	pcall(TooltipDataProcessor.AddTooltipPostCall, Enum.TooltipDataType.Item, function(tip, data)
		if tip and not tip:IsForbidden() and type(data) == "table" then tagItem(tip, data.id) end
	end)
else   -- older tooltips: the item from the tooltip's link
	for _, tip in ipairs({ GameTooltip, ItemRefTooltip }) do
		if tip and tip.HookScript then
			tip:HookScript("OnTooltipSetItem", function(self)
				local ok, _, link = pcall(self.GetItem, self)
				if ok and type(link) == "string" and (not canaccessvalue or canaccessvalue(link)) then
					tagItem(self, link:match("item:(%d+)"))
				end
			end)
		end
	end
end

-- ------------------------------------------------------------------ bag glow
-- A bag item the tooltip tag would name (NQ.Guide.ItemUses) also gets the client's own quest-item border (the gold
-- frame the default bags put on quest items; the "!" one when the item starts an upcoming quest), so it stands out
-- before you hover it, quest item or not. Painted through EllesmereUIBags' public overlay API (EUI_Bags.
-- RegisterItemOverlayIcon) and on the client's own container frames. The borders are our own frames over the slot:
-- nothing is written onto the (secure) item buttons. NQ.db.bagGlow switches it off.
local BORDER = TEXTURE_ITEM_QUEST_BORDER or "Interface\ContainerFrame\UI-Icon-QuestBorder"
local BANG = TEXTURE_ITEM_QUEST_BANG or "Interface\ContainerFrame\UI-Icon-QuestBang"
local glows = setmetatable({}, { __mode = "k" })   -- host frame -> border frame
local items = setmetatable({}, { __mode = "k" })   -- host frame -> itemID shown in it (false: empty)

-- nil: not needed; else whether an upcoming quest starts from it
local function wanted(item)
	if not (item and NQ.db and NQ.db.bagGlow ~= false and NQ.Q and NQ.Guide and NQ.Guide.started) then return nil end
	if canaccessvalue and not canaccessvalue(item) then return nil end
	item = tonumber(item)
	local uses = item and NQ.Guide.ItemUses(item)
	if not uses or #uses == 0 then return nil end
	for _, u in ipairs(uses) do if u.role == "starts" then return true end end
	return false
end

local function glowFor(host)
	local g = glows[host]
	if g then return g end
	g = CreateFrame("Frame", nil, host)
	g:SetAllPoints(host)
	g.art = g:CreateTexture(nil, "OVERLAY", nil, 7)
	g.art:SetAllPoints(g)
	g:Hide()
	glows[host] = g
	return g
end

local function paint(host, item)
	items[host] = item or false
	local starts = wanted(item)
	local g = starts ~= nil and glowFor(host) or glows[host]
	if not g then return end
	if starts ~= nil then
		g.art:SetTexture(starts and BANG or BORDER)
		g:Show()
	else g:Hide() end
end
UI.PaintBagGlow = paint

-- every slot painted so far, again (the route moved on, a quest was done, the setting changed)
function UI.RefreshBagGlow()
	for host, item in pairs(items) do paint(host, item or nil) end
end

-- EllesmereUIBags: its painter runs for every slot it draws (bags, reagent bag, bank; grid and list views)
local function hookEllesmere()
	if UI.eui or not (EUI_Bags and type(EUI_Bags.RegisterItemOverlayIcon) == "function") then return end
	UI.eui = true
	EUI_Bags.RegisterItemOverlayIcon("NoobQuest", function(btn, data)
		local host = btn and btn._textOverlay
		if host then paint(host, data and data.info and data.info.itemID or nil) end
	end)
end

-- the client's own bags: each open container frame's item buttons
local function blizzardFrame(frame)
	if not (frame and frame.IsShown and frame:IsShown() and frame.EnumerateValidItems) then return end
	local ok, iter, st, ctl = pcall(frame.EnumerateValidItems, frame)
	if not ok or type(iter) ~= "function" then return end
	for _, btn in iter, st, ctl do
		local bag = btn.GetBagID and btn:GetBagID()
		local slot = btn.GetID and btn:GetID()
		local item
		if bag and slot and C_Container and C_Container.GetContainerItemID then
			local ok2, id = pcall(C_Container.GetContainerItemID, bag, slot)
			if ok2 then item = id end
		end
		paint(btn, item)
	end
end
local function blizzardFrames()
	local frames = { ContainerFrameCombinedBags }
	for i = 1, 13 do frames[#frames + 1] = _G["ContainerFrame" .. i] end
	return frames
end
local function blizzardAll()
	for _, fr in ipairs(blizzardFrames()) do blizzardFrame(fr) end
end
local function hookBlizzard()
	if UI.blizzBags then return end
	UI.blizzBags = true
	for _, fr in ipairs(blizzardFrames()) do
		fr:HookScript("OnShow", function() C_Timer.After(0, function() blizzardFrame(fr) end) end)
		if fr.UpdateItems then pcall(hooksecurefunc, fr, "UpdateItems", blizzardFrame) end
	end
end

local glowEvents = CreateFrame("Frame")
glowEvents:RegisterEvent("PLAYER_LOGIN")
glowEvents:RegisterEvent("BAG_UPDATE_DELAYED")
glowEvents:SetScript("OnEvent", function(_, ev)
	if ev == "BAG_UPDATE_DELAYED" then C_Timer.After(0, blizzardAll); return end
	hookEllesmere(); hookBlizzard()
end)

-- what is needed follows the route: repaint when the upcoming quests changed (checked on each window update)
local glowKey
function UI.CheckBagGlow()
	local G = NQ.Guide
	if not (G and NQ.db) then return end
	local key = table.concat({ tostring(NQ.db.bagGlow ~= false), tostring(G.started), G.mode or "",
		NQ.char and NQ.char.routeIndex or 0, tostring(G.steps), #(G.steps or {}), NQ.db.lookahead or 200 }, "|")
	if key ~= glowKey then glowKey = key; UI.RefreshBagGlow() end
end

-- show the window on login unless the player hid it
local f = CreateFrame("Frame")
f:RegisterEvent("PLAYER_ENTERING_WORLD")
local warned
f:SetScript("OnEvent", function()
	if not NQ.db then return end
	if not warned then
		warned = true
		C_Timer.After(0, UI.AddMenuButton)   -- after other addons' PLAYER_LOGIN game-menu hooks (EllesmereUI), so ours runs last
		-- tell the player if a built-in (secure) command shadows one of ours
		for _, cmd in ipairs(SLASHES) do
			local ok, taken = pcall(IsSecureCmd, cmd)
			if ok and taken then NQ.Print(cmd .. " is taken by the game - use /noobquest") end
		end
	end
	if not main then buildMain() end
	if NQ.db.hidden then main:Hide() else main:Show(); UI.Update() end
end)
