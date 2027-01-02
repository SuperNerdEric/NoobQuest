"""Offline test of the NoobQuest addon in Lua 5.1 (lupa) with stubbed WoW APIs.
Loads Data + NoobQuest sources (not Nav), simulates login, quest events and a live re-route, prints the steps
and timings. Usage: python -I test_nq.py [race] [level] [zone x y]"""
import os, sys, time
from lupa import lua51
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADDON = os.path.join(ROOT, 'NoobQuest')
LOGQ = []
BIND = None
PROG = None
if '--prog' in sys.argv:   # e.g. --prog "788=Mottled Boar slain: 10/10;97279=Abandoned Training Weapons: 2/6"
    i = sys.argv.index('--prog'); PROG = sys.argv[i + 1]; del sys.argv[i:i + 2]
if '--bind' in sys.argv:
    i = sys.argv.index('--bind'); BIND = sys.argv[i + 1]; del sys.argv[i:i + 2]
COMPQ = []
if '--completed' in sys.argv:   # completed quest ids: "1,2,3" or @file with ids separated by commas/whitespace
    i = sys.argv.index('--completed'); v = sys.argv[i + 1]; del sys.argv[i:i + 2]
    COMPQ = [int(x) for x in (open(v[1:]).read() if v.startswith('@') else v).replace(',', ' ').split()]
if '--log' in sys.argv:
    i = sys.argv.index('--log'); LOGQ = [int(x) for x in sys.argv[i + 1].split(',')]; del sys.argv[i:i + 2]
race = sys.argv[1] if len(sys.argv) > 1 else 'Orc'
level = float(sys.argv[2]) if len(sys.argv) > 2 else 1
pos = (sys.argv[3], float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else None

L = lua51.LuaRuntime(unpack_returned_tuples=True)
STUBS = r'''
-- WoW's string.format refuses an integer conversion of inf/nan ("integer overflow attempting to store inf");
-- stock Lua 5.1 prints garbage instead, so check it here the way the client does
do
  local fmt = string.format
  string.format = function(f, ...)
    local args, n = {...}, 0
    for flags, conv in tostring(f):gmatch("%%([-+ #0%d%.]*)(.)") do
      if conv ~= "%" then
        n = n + 1
        local v = args[n]
        if (conv == "d" or conv == "i" or conv == "x" or conv == "X" or conv == "c" or conv == "o" or conv == "u")
          and type(v) == "number" and (v ~= v or v == math.huge or v == -math.huge) then
          error("bad argument #" .. (n + 1) .. " to 'format' (integer overflow attempting to store " .. tostring(v) .. ")", 2)
        end
      end
    end
    return fmt(f, ...)
  end
end
local clock = 1000
function GetTime() return clock end
function debugprofilestop() return os.clock() * 1000 end
function advance(s) clock = clock + s end
local tickers = {}
C_Timer = {}
function C_Timer.After(s, f) tickers[#tickers+1] = {f=f, once=true} end
function C_Timer.NewTicker(s, f) local t = {f=f}; function t:Cancel() self.dead = true end; tickers[#tickers+1] = t; return t end
function runTimers(n) for _=1,n do for _, t in ipairs(tickers) do if not t.dead then t.f(t); if t.once then t.dead = true end end end end end
local events = {}
local function frameObj()
  local f = {scripts={}, shown=true}
  local m = {}
  function m.RegisterEvent(self, ev) events[#events+1] = {self, ev} end
  function m.SetScript(self, k, fn) self.scripts[k] = fn end
  function m.CreateFontString(self) return frameObj() end
  function m.CreateTexture(self) return frameObj() end
  function m.IsShown(self) return self.shown end
  function m.Show(self) self.shown = true end
  function m.Hide(self) self.shown = false end
  function m.SetText(self, t) self.text = t end
  function m.GetText(self) return rawget(self, 'text') end
  function m.GetChecked(self) return self.checked end
  function m.SetChecked(self, v) self.checked = v end
  function m.GetValue(self) return 0 end
  function m.GetStringWidth(self) return #(rawget(self, 'text') or '') * 6 end
  function m.SetAttribute(self, k, v) local a = rawget(self, 'attr') or {}; rawset(self, 'attr', a); a[k] = v end
  function m.GetAttribute(self, k) local a = rawget(self, 'attr'); return a and a[k] end
  function m.SetPoint(self, ...) rawset(self, 'pt', {...}) end
  function m.ClearAllPoints(self) rawset(self, 'pt', nil) end
  function m.GetPoint(self) local p = rawget(self, 'pt'); if p then return p[1], p[2], p[3], p[4], p[5] end end
  function m.GetName(self) return rawget(self, 'name') end
  setmetatable(f, {__index = function(t, k) return m[k] or function() end end})
  return f
end
function CreateFrame(_, name) local f = frameObj(); if name then _G[name] = f; rawset(f, 'name', name) end; return f end
UISpecialFrames = {}; tinsert = tinsert or table.insert; tremove = tremove or table.remove   -- Escape closes these
UIParent = frameObj()
SlashCmdList = {}
function IsSecureCmd(c) return c:upper() == '/EQ' end
Settings = {RegisterCanvasLayoutCategory = function(f, n) REG = n; return {} end, RegisterAddOnCategory = function() end}
function fire(ev, ...) for _, e in ipairs(events) do if e[2] == ev and e[1].scripts.OnEvent then e[1].scripts.OnEvent(e[1], ev, ...) end end end
P = {faction="Horde", race="Orc", class="WARRIOR", level=1, xp=0, map=1411, x=0.433, y=0.685, completed={}, log={}, bind="Razor Hill"}
function UnitFactionGroup() return P.faction end
function UnitRace() return P.race, (P.race == "Undead" and "Scourge" or P.race) end   -- the client says Scourge
function UnitClass() return P.class, P.class end
function UnitLevel() return P.level end
function UnitXP() return P.xp end
function UnitXPMax() return 1000 end
function InCombatLockdown() return false end
function canaccessvalue() return true end
function GetBindLocation() return P.bind end
C_Map = {}
function C_Map.GetBestMapForUnit() return P.map end
function C_Map.GetPlayerMapPosition() return {GetXY=function() return P.x, P.y end} end
function C_Map.GetMapInfo() return {parentMapID=0} end
function CreateVector2D(x, y) return {x = x, y = y} end
-- Shen'dralas (2652) has no offline bounds: approximate the client from the SPF ZoneCells box (x -3200..-2112, y 256..1600)
function C_Map.GetWorldPosFromMapPos(map, v)
  if map == 2652 then return 1, {GetXY = function() return -2112 - v.y * 1088, 1600 - v.x * 1344 end} end
end
C_GameRules = {IsHardcoreActive = function() return P.hardcore == true end}
C_TaxiMap = {GetAllTaxiNodes=function() return {} end}
C_Container = {GetItemCooldown=function() return 0, 0, 1 end}
C_Item = {GetItemCount=function() return 1 end}
C_QuestLog = {}
function C_QuestLog.GetAllCompletedQuestIDs() local t={} for id in pairs(P.completed) do t[#t+1]=id end return t end
P.collapsed = {}   -- quests under a collapsed zone header: left out of the listing, as the client does
function C_QuestLog.GetNumQuestLogEntries() local n=0 for id in pairs(P.log) do if not P.collapsed[id] then n=n+1 end end return n, n end
function C_QuestLog.GetInfo(i) local k=0 for id in pairs(P.log) do if not P.collapsed[id] then k=k+1 if k==i then return {questID=id, isHeader=false} end end end end
function C_QuestLog.IsOnQuest(id) return P.log[id] ~= nil end
function C_QuestLog.IsComplete(id) return P.log[id] == "done" end
P.prog = {}
function C_QuestLog.GetQuestObjectives(id) return P.prog[id] or {} end
'''
L.execute(STUBS)
if os.environ.get('NQ_TAXI'):   # flight paths the navigation addon knows (ShortestPathForeverCharDB.taxi)
    L.execute('ShortestPathForeverCharDB = {taxi = {' + ','.join(f'[{x}] = true' for x in os.environ['NQ_TAXI'].split(',')) + '}}')
L.execute(f'P.race = "{race}"')
if race in ('Human', 'Dwarf', 'Gnome', 'NightElf', 'SkyborneA'): L.execute('P.faction = "Alliance"; P.bind = "Stormwind City"')
if race == 'Undead': L.execute('P.map, P.x, P.y = 1420, 0.302, 0.716')
if race == 'Tauren': L.execute('P.map, P.x, P.y = 1412, 0.447, 0.762')
if pos: L.execute(f'P.map, P.x, P.y = {pos[0]}, {pos[1] / 100}, {pos[2] / 100}')
L.execute(f'P.level = {int(level)}; P.xp = {int((level - int(level)) * 1000)}')
for q in LOGQ: L.execute(f'P.log[{q}] = "accepted"')
for q in COMPQ: L.execute(f'P.completed[{q}] = true')
REPS = {}
if '--rep' in sys.argv:   # standings, e.g. --rep "93=-10000,92=5000"
    i = sys.argv.index('--rep'); REPS = dict(x.split('=') for x in sys.argv[i + 1].split(',')); del sys.argv[i:i + 2]
L.execute('''P.rep = {}; C_Reputation = {GetFactionDataByID = function(f)
  local v = P.rep[f] or 0
  local r = v >= 42000 and 8 or v >= 21000 and 7 or v >= 9000 and 6 or v >= 3000 and 5 or v >= 0 and 4 or v >= -3000 and 3 or v >= -6000 and 2 or 1
  return {factionID = f, name = "Faction " .. f, currentStanding = v, reaction = r} end}''')
for f, v in REPS.items(): L.execute(f'P.rep[{int(f)}] = {int(v)}')
DONEQ = []
if '--done' in sys.argv:   # quests in the log that are complete (ready to turn in)
    i = sys.argv.index('--done'); DONEQ = [int(x) for x in sys.argv[i + 1].split(',')]; del sys.argv[i:i + 2]
for q in DONEQ: L.execute(f'P.log[{q}] = "done"')
if PROG:
    for part in PROG.split(';'):
        qid, text = part.split('=', 1)
        have, need = text.rsplit(' ', 1)[1].split('/')
        L.execute(f'P.prog[{qid}] = P.prog[{qid}] or {{}}; table.insert(P.prog[{qid}], {{text = "{text}", numFulfilled = {have}, numRequired = {need}, finished = {str(have == need).lower()}}})')
L.execute('HAVE = {}; C_Item.GetItemCount = function(id) return HAVE[id] or 0 end')

order = ['Data/World.lua', 'Data/Quests_H.lua', 'Data/Quests_A.lua', 'Data/Notes.lua', 'Data/ObjIcons.lua', 'Data/Walks.lua', f'Data/Route_H_{race}.lua', f'Data/Route_A_{race}.lua', 'Data.lua', 'Core.lua', 'Travel.lua', 'Router.lua', 'Guide.lua', 'Automation.lua', 'UI.lua']
t0 = time.time()
for f in order:
    p = os.path.join(ADDON, f)
    if os.path.exists(p):
        L.execute(open(p, encoding='utf-8').read())
print(f'loaded in {time.time() - t0:.2f}s (Lua parse+exec)')
# settings are per character: a character that played before takes one copy of the old account-wide settings
# (NoobQuestDB), a new character starts on the defaults, and changing one character's settings leaves the other's alone
_t0 = time.time()
_perchar = L.execute('''
local NQ, fails = NoobQuest, {}
local loadData, placeInns = NQ.LoadData, NQ.PlaceInns
NQ.LoadData, NQ.PlaceInns = function() end, function() end   -- settings only: the real load comes after
local shared = { maxSteps = 5, lookahead = 77, framePos = { NoobQuestFrame = { "TOP", "TOP", 1, 2 } } }
NoobQuestDB, NoobQuestCharDB = shared, { skipped = {} }   -- an old character, from before settings were per character
fire("ADDON_LOADED", "NoobQuest")
local old = NoobQuestCharDB
if NQ.db ~= old.settings then fails[#fails+1] = "NQ.db is not the character's settings" end
if NQ.db.maxSteps ~= 5 or NQ.db.lookahead ~= 77 then fails[#fails+1] = "old character lost its shared settings" end
if NQ.db.framePos == shared.framePos or NQ.db.framePos.NoobQuestFrame == shared.framePos.NoobQuestFrame then fails[#fails+1] = "framePos shared, not copied" end
if NQ.db.logLimit ~= NQ.defaults.logLimit then fails[#fails+1] = "missing setting not defaulted" end
NQ.db.maxSteps = 6
NoobQuestCharDB = nil   -- a new character on the same account
fire("ADDON_LOADED", "NoobQuest")
if NQ.db.maxSteps ~= NQ.defaults.maxSteps or NQ.db.lookahead ~= NQ.defaults.lookahead then fails[#fails+1] = "new character did not start on defaults" end
if old.settings.maxSteps ~= 6 or shared.maxSteps ~= 5 then fails[#fails+1] = "settings leaked between characters" end
NoobQuestCharDB = old   -- the old character logs back in: its own settings, not copied again
fire("ADDON_LOADED", "NoobQuest")
if NQ.db.maxSteps ~= 6 then fails[#fails+1] = "old character's own setting not kept" end
NoobQuestDB, NoobQuestCharDB = nil, nil
NQ.LoadData, NQ.PlaceInns = loadData, placeInns
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print(f'per-character settings: {_perchar} ({time.time() - _t0:.2f}s)')
if _perchar != 'ok': sys.exit(1)
# a character deleted and made again with the same name: the save's progress is the old one's (keyed by name)
_t0 = time.time()
_recreated = L.execute('''
local NQ, fails = NoobQuest, {}
local loadData, placeInns = NQ.LoadData, NQ.PlaceInns
NQ.LoadData, NQ.PlaceInns = function() end, function() end
local print0 = NQ.Print; NQ.Print = function() end
local guid = "Player-1-0000AAAA"
UnitGUID = function() return guid end
NoobQuestCharDB = { routeIndex = 6, skipped = { [1] = "player" }, noteDone = { ["1:1"] = true }, knownTaxi = { [2] = true },
  liveRoute = {}, bindInn = 5, mustDungeons = { [3] = true }, settings = { maxSteps = 7 } }
NoobQuestNavCharDB = { taxi = { [2] = true }, avoided = {} }
local navTaxi = NoobQuestNavCharDB.taxi
fire("ADDON_LOADED", "NoobQuest")
NQ.CheckRecreated()   -- no GUID saved yet (from before this check): just recorded
if NQ.char.routeIndex ~= 6 or NQ.char.guid ~= guid then fails[#fails+1] = "first GUID not just recorded" end
NQ.CheckRecreated()
if NQ.char.routeIndex ~= 6 then fails[#fails+1] = "same character lost its progress" end
guid = "Player-1-0000BBBB"   -- re-created
NQ.CheckRecreated()
local c = NQ.char
if c ~= NoobQuestCharDB then fails[#fails+1] = "NQ.char no longer the save" end
if c.routeIndex ~= 1 or next(c.skipped) or next(c.noteDone) or next(c.knownTaxi) or c.liveRoute or c.bindInn then fails[#fails+1] = "old progress kept" end
if not c.mustDungeons[3] or c.settings.maxSteps ~= 7 then fails[#fails+1] = "settings or dungeon picks lost" end
if c.guid ~= guid then fails[#fails+1] = "new GUID not saved" end
if next(navTaxi) or NoobQuestNavCharDB.taxi ~= navTaxi then fails[#fails+1] = "navigation's taxi list not cleared in place" end
UnitGUID, NoobQuestCharDB, NoobQuestNavCharDB = nil, nil, nil
NQ.LoadData, NQ.PlaceInns, NQ.Print = loadData, placeInns, print0
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print(f're-created character: {_recreated} ({time.time() - _t0:.2f}s)')
if _recreated != 'ok': sys.exit(1)
L.execute('fire("ADDON_LOADED", "NoobQuest"); fire("PLAYER_ENTERING_WORLD")')
NQ = L.eval('NoobQuest')
print('quests loaded', L.eval('(function() local n=0 for _ in pairs(NoobQuest.Q) do n=n+1 end return n end)()'), 'route rows', L.eval('#NoobQuest.Route'))
print('mode', L.eval('NoobQuest.Guide.mode'), 'state level', L.eval('NoobQuest.state.level'))
desc = L.eval('function(i) local s = NoobQuest.Guide.steps[i]; return s and NoobQuest.Guide.Plain(NoobQuest.Guide.Describe(s)) end')
for i in range(1, 7):
    d = desc(i)
    if d: print('  ', i, d)

# simulate: accept + complete + turn in the first quest via events
L.execute('''
local s = NoobQuest.Guide.steps[1]
if s and s[1] == NoobQuest.STEP.ACCEPT then
  P.log[s[2]] = "accepted"; fire("QUEST_ACCEPTED", s[2])
  P.log[s[2]] = "done"; fire("QUEST_LOG_UPDATE")
  P.log[s[2]] = nil; P.completed[s[2]] = true; fire("QUEST_TURNED_IN", s[2], 0, 0)
end''')
print('after first quest ->', desc(1))

# live re-route timing
t0 = time.time()
if os.environ.get('NQ_ELITE'): L.execute('NoobQuest.db.includeElite = true')
if os.environ.get('NQ_DUNG'): L.execute('NoobQuest.db.includeDungeons = true')
if os.environ.get('NQ_DPRIO'): L.execute('NoobQuest.db.prioritizeDungeons = true')
if os.environ.get('NQ_LUA'): L.execute(os.environ['NQ_LUA'])   # any setup, e.g. router constants
L.execute('NoobQuest.Guide.ForceReroute()')
n = 0
while L.eval('NoobQuest.Router.Busy()') and n < 20000:
    L.execute('runTimers(1)'); n += 1
print(f'live plan: {n} timer slices, {time.time() - t0:.2f}s CPU (lupa), steps', L.eval('#NoobQuest.Guide.steps'), 'mode', L.eval('NoobQuest.Guide.mode'))
for i in range(1, int(os.environ.get('NQ_STEPS') or 8) + 1):   # NQ_STEPS: how many steps to list
    d = desc(i)
    if d: print('  ', i, d)
zones = L.eval('function() local t = {} for i, s in ipairs(NoobQuest.Guide.steps) do local z = NoobQuest.W.zones[s[3]]; t[#t+1] = z and z[6] or tostring(s[3]) end return table.concat(t, ", ") end')()
print('   zones of planned steps:', ', '.join(dict.fromkeys(zones.split(', '))))

if LOGQ:
    for i in range(1, 80):
        d = desc(i)
        if d and 'Buy' in d: print('  step', i, d)
    print('--- bag now holds the bought items -> buy steps drop out')
    L.execute('for i = 1, #NoobQuest.Guide.steps do local s = NoobQuest.Guide.steps[i]; if s[1] == 8 then HAVE[s[12]] = s[13] end end; fire("BAG_UPDATE_DELAYED")')
    left = [desc(i) for i in range(1, 80) if desc(i) and 'Buy' in desc(i)]
    print('   buy steps left:', left)

if BIND:
    L.execute(f'P.bind = "{BIND}"; fire("HEARTHSTONE_BOUND")')
    print('bound: GetBindLocation =', BIND, '-> bindInn', L.eval('NoobQuestCharDB.bindInn'), 'alias', L.eval(f'NoobQuestCharDB.bindAlias["{BIND}"]'),
          '| status:', L.eval('NoobQuest.state.bindName'))
    L.execute('P.map, P.x, P.y = 1420, 0.5, 0.5; NoobQuest.RefreshPosition(); NoobQuest.RefreshHearth()')
    print('after walking away, still bound to', L.eval('NoobQuestCharDB.bindInn'))

print('options page registered as:', L.eval('REG'), '| slash:', L.eval('SLASH_NOOBQUEST1'), L.eval('SLASH_NOOBQUEST2'), L.eval('SLASH_NOOBQUEST3'))

if os.environ.get('NQ_DUMP'):
    rows = L.eval('''function()
      local t = {}
      for i, s in ipairs(NoobQuest.Guide.steps) do
        if s[1] == 1 or s[1] == 3 then
          local q = NoobQuest.Q[s[2]]; local z = NoobQuest.W.zones[s[3]]
          t[#t+1] = (s[1] == 1 and "A " or "T ") .. q[1] .. " | ql " .. q[2] .. " | " .. (z and z[6] or "?")
        end
      end
      return table.concat(t, string.char(10)) end''')()
    lines = rows.split(chr(10))
    print(len([l for l in lines if l.startswith('T ')]), 'turn-ins planned')
    low = [l for l in lines if l.startswith('T ') and int(l.split('| ql ')[1].split(' ')[0]) < 38]
    print('turn-ins of quests below level 38:', len(low)); print('\n'.join(low[:25]))

if os.environ.get('NQ_RUNS'):   # dungeon runs in the live plan: level there, the dungeon's XP cap, quests done there
    print('dungeon runs in the live plan:')
    print(L.eval('''function()
      local NQ, R, t = NoobQuest, NoobQuest.Router, {}
      local steps = NQ.Guide.steps
      for i, s in ipairs(steps) do
        if s[1] == NQ.STEP.DUNGEON then
          local d = NQ.W.dungeons[s[2]]
          local at = (steps[i - 1] and steps[i - 1][24]) or NQ.state.level
          t[#t+1] = string.format("  step %d %s: level %.1f (range %d-%d, XP cap %d), %d quests", i, d[1], at, d[2], d[3],
            R.DungeonCap(s[2]), #(s[12] or {}))
          for _, m in ipairs(type(s[25]) == "table" and s[25] or {}) do t[#t+1] = "      not planned: " .. NQ.Q[m[1]][1] .. " - " .. m[2] end
        end
      end
      local last = steps[#steps]
      t[#t+1] = string.format("  plan: %d steps, ends at level %.1f", #steps, last and last[24] or 0)
      local p = R.picks or {}
      t[#t+1] = string.format("  picks: dungeon %d (%d quests), must %d (%d quests)", p.dungeon or 0, p.dungeonQuests or 0, p.must or 0, p.mustQuests or 0)
      return table.concat(t, string.char(10)) end''')())

if os.environ.get('NQ_LINES'):
    L.execute('NoobQuest.db.hidden = false; NoobQuest.UI.Update()')
    for i in range(1, 9):
        b = L.eval(f'_G.NoobQuestStepButton{i}')
        if b is None: break
        verb = L.eval(f'rawget(NoobQuestStepButton{i}.verb, "text")'); rest = L.eval(f'rawget(NoobQuestStepButton{i}.rest, "text")')
        mac = L.eval(f'NoobQuestStepButton{i}:GetAttribute("type") and NoobQuestStepButton{i}:GetAttribute("macrotext")')
        if verb or rest: print(f'  line {i}: [{verb}] {rest}' + (('   => ' + mac.replace(chr(10), ' | ')) if mac else '   (no target)'))

# every accept in the live plan offered at its point (Questie's rules against what is completed / in the log there)
_bad = L.execute('''
local NQ, S = NoobQuest, NoobQuest.STEP
local done = setmetatable({}, {__index = NQ.state.completed})
local active, bad, lv = {}, {}, NQ.state.level
for id in pairs(NQ.state.log) do active[id] = true end
for _, s in ipairs(NQ.Guide.steps or {}) do
  local t, id = s[1], s[2]
  if t == S.ACCEPT then
    local q = NQ.Q[id]
    if q and not NQ.Router.PrereqsMet(q, done, active) then bad[#bad + 1] = id .. " " .. q[1] end
    if q and lv + 1e-9 < (q[3] or 1) then bad[#bad + 1] = string.format("%d level %.2f<%d", id, lv, q[3]) end
    active[id] = true
  elseif t == S.TURNIN then
    active[id] = nil; done[id] = true
    local q = NQ.Q[id]
    if q then   -- projected level: quest XP + its kill XP (same as the planner's scan)
      local x = NQ.QuestXP(math.floor(lv), q[2] > 0 and q[2] or math.floor(lv), q[5], NQ.db.restBonus)
      if not NQ.state.logDone[id] then for _, k in ipairs(q[18] or {}) do x = x + k[1] * NQ.MobXP(math.floor(lv), k[2]) end end
      if not NQ.state.logDone[id] then x = x + NQ.Router.PathReal(q, lv) end   -- the share of its walk's kills the plan counts
      lv = NQ.AddXP(lv, x)
    end
  elseif t == S.OBJ and type(s[17]) == "table" then   -- reputation farm: its kills' XP (same as the planner's scan)
    local rp, ml = NQ.Q[id] and NQ.Q[id][26], 0
    for _, src in ipairs(type(rp) == "table" and rp[3] or {}) do if src[13] == s[17][3] then ml = math.floor((src[3] + src[4]) / 2) end end
    lv = NQ.AddXP(lv, s[17][4] * NQ.MobXP(math.floor(lv), ml))
  elseif t == S.ABANDON then active[id] = nil
  elseif t == S.DUNGEON then   -- the run's kill XP and the quests done inside it (same as the planner's scan)
    lv = NQ.AddXP(lv, NQ.DungeonRunXP(s[2], lv))
    for _, x in ipairs(type(s[12]) == "table" and s[12] or {}) do
      local q = NQ.Q[x]
      if q and q[25] == 1 then
        done[x] = true; active[x] = nil
        lv = NQ.AddXP(lv, NQ.QuestXP(math.floor(lv), q[2] > 0 and q[2] or math.floor(lv), q[5], NQ.db.restBonus))
      end
    end
  end
end
return table.concat(bad, ", ")
''')
print('live plan accepts not offered:', _bad or 'none')

# shared kills: a stop that doubles up with the stop before it (same monsters, same camp) costs only the extra work
_share = L.execute('''
local R = NoobQuest.Router
local function hunt(names) return { "obj", 1, {1, 0, 0}, 0, {0,0,0,0,0,0, 0, 0,0,"","","x", names, 1} } end
local a = hunt("Mottled Boar"); a[2], a[4] = 101, 120
local b = hunt("Mottled Boar;Bristleback Quilboar"); b[2], b[4] = 102, 200
local c = hunt("Scorpid Worker"); c[2], c[4] = 103, 150
local fails = {}
local W = function(r, i, sp, acc) return R.SharedWork(r, i, sp, sp[3], R.HuntNames(sp), acc) end
local w, g = W({ a }, 2, b, 0)
if not (g and w == 80) then fails[#fails+1] = "same camp: " .. tostring(w) end          -- 200 - 120 = 80
w, g = W({ a }, 2, c, 0);  if g then fails[#fails+1] = "other monster glued" end
w, g = W({ a }, 2, b, 1);  if g then fails[#fails+1] = "glued before its accept" end
local b2 = hunt("Mottled Boar"); b2[2], b2[4] = 102, 100
w, g = W({ a }, 2, b2, 0); if not (g and w == 25) then fails[#fails+1] = "floor: " .. tostring(w) end   -- 25% of 100

-- the live plan: every glued stop follows a matching stop of another quest, picked up (or in the log) before it
local route = R.lastRoute or {}
local acc, n, saved = {}, 0, 0
for id in pairs(NoobQuest.state.log) do acc[id] = true end
for i, st in ipairs(route) do
  if st[1] == "accept" then acc[st[2]] = true end
  if st.glued then
    n = n + 1; saved = saved + st.full - st[4]
    local p = route[i - 1]
    local pn, sn = p and R.HuntNames(p), R.HuntNames(st)
    local same = false
    if pn and sn then for k in pairs(sn) do if pn[k] then same = true end end end
    if not same or p[2] == st[2] then fails[#fails+1] = "pair " .. i .. " does not share monsters" end
    if not acc[st[2]] then fails[#fails+1] = "pair " .. i .. " before its accept" end
  end
end
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. string.format(" | live plan: %d shared stops, %.0f s saved", n, saved)
''')
print('shared kills:', _share)
if not _share.startswith('ok'): sys.exit(1)

# escorts (Wowhead review): once accepted, nothing is slotted in before the escort's objective stops but monsters
# right on its path; cave waypoints for the giver / turn-in / only some objectives (viaAccept, viaTurnin, viaOnly)
_esc = L.execute('''
local NQ = NoobQuest
local R, F = NQ.Router, NQ.F
local fails = {}
-- an escort quest of this faction outside dungeons: its objective stops are chained, with a path
local eid
for id, q in pairs(NQ.Q) do
  if R.IsEscort(id, q) and #(q[F.OBJ] or {}) > 0 and R.W(q[F.S]) and R.W(q[F.OBJ][1]) then eid = id; break end
end
if not eid then return "no escort quest to check" end
local q = NQ.Q[eid]
local stops = R.QuestStops(eid, q, false, false, R.W(q[F.S]))
local chained = 0
for _, st in ipairs(stops) do
  if st.chain then chained = chained + 1; if not (st.epath and #st.epath >= 2) then fails[#fails+1] = "chained stop without a path" end end
end
if chained == 0 then fails[#fails+1] = "escort " .. eid .. " has no chained stops" end
-- a route of the escort alone, then another quest's hunt far off its path and one right on it
local route = R.InsertStops({}, stops, R.W(q[F.S]))
if not route then return "escort stops could not be placed" end
local ci
for i, st in ipairs(route) do if st.chain then ci = i; break end end
local c = route[ci]
local a, b = c.epath[1], c.epath[#c.epath]
local function hunt(id, x, y)
  local op = { 0, 0, 0, a[1], x, y, 0, 0, 0, "", "", "x", "Test Boar", 1 }
  return { "obj", id, R.W(op), 30, op }
end
local mx, my = (a[2] + b[2]) / 2, (a[3] + b[3]) / 2
local on, off = hunt(-1, mx + 5, my), hunt(-2, mx + 900, my + 900)
if not R.AlongEscort(on, on[3], c) then fails[#fails+1] = "a hunt on the path is not allowed into the escort" end
if R.AlongEscort(off, off[3], c) then fails[#fails+1] = "a hunt far off the path is allowed into the escort" end
local r2 = R.InsertStops(route, { off }, R.W(q[F.S]))
if r2 then
  for i, st in ipairs(r2) do
    if st[2] == -2 and r2[i + 1] and r2[i + 1].chain then fails[#fails+1] = "a hunt off the path went into the escort" end
  end
end
-- waypoint lists
local nAcc, nOnly = 0, 0
for id, n in pairs(NQ.Notes) do
  if n.viaAccept then nAcc = nAcc + 1; if R.ViaList(id, "accept") ~= n.viaAccept then fails[#fails+1] = "viaAccept " .. id end end
  if n.viaOnly and n.via then
    nOnly = nOnly + 1
    if R.ViaList(id, nil, "no such objective") then fails[#fails+1] = "viaOnly " .. id .. " applies to other objectives" end
    local k = next(n.viaOnly)
    if R.ViaList(id, nil, k) ~= n.via then fails[#fails+1] = "viaOnly " .. id .. " misses its objective" end
  end
end
return (#fails == 0 and "ok" or table.concat(fails, "; "))
  .. string.format(" | escort %d: %d chained stops; %d giver waypoint lists, %d scoped", eid, chained, nAcc, nOnly)
''')
print('escorts and scoped waypoints:', _esc)
if not _esc.startswith('ok'): sys.exit(1)

# timed quests (Notes 'timer', questdb timed flag): everything after the accept is chained to it, nothing goes in
# between (not even a hunt right on the way), and a placement slower than TIMED_SPARE of a known limit is refused
_timed = L.execute('''
local NQ = NoobQuest
local R, F = NQ.Router, NQ.F
local fails = {}
local tid
for id, q in pairs(NQ.Q) do
  if R.TimeLimit(id, q) and not R.DungeonOf(q) and R.W(q[F.S]) and R.W(q[F.E]) then tid = id; break end
end
if not tid then return "no timed quest to check" end
local q = NQ.Q[tid]
local stops = R.QuestStops(tid, q, false, false, R.W(q[F.S]))
for _, st in ipairs(stops) do
  if st[1] ~= "accept" and st[1] ~= "buy" and not st.chain then fails[#fails+1] = st[1] .. " stop not chained" end
end
local route = R.InsertStops({}, stops, R.W(q[F.S]))
if not route then return "timed stops could not be placed" end
local a, e = R.W(q[F.S]), R.W(q[F.E])
local op = { 0, 0, 0, a[1], (a[2] + e[2]) / 2, (a[3] + e[3]) / 2, 0, 0, 0, "", "", "x", "Test Boar", 1 }
local r2 = R.InsertStops(route, { { "obj", -1, R.W(op), 30, op } }, R.W(q[F.S]))
if r2 then
  local acc
  for i, st in ipairs(r2) do
    if st[2] == tid and st[1] == "accept" then acc = i end
    if st[2] == -1 and acc and i > acc and r2[i + 1] and r2[i + 1][2] == tid then fails[#fails+1] = "a stop went in after the accept" end
  end
end
local n = NQ.Notes[tid] or {}
local was, had = n.timer, NQ.Notes[tid]
NQ.Notes[tid] = n; n.timer = 1
if R.TimedFits(route, tid, q, 1, #route) and #route > 1 then fails[#fails+1] = "a 1 s timer fits" end
n.timer = 1000000
if not R.TimedFits(route, tid, q, 1, #route) then fails[#fails+1] = "a huge timer does not fit" end
n.timer = was; NQ.Notes[tid] = had
if NQ.Guide.TimerWarning(tid) == "" then fails[#fails+1] = "no timer warning" end
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. " | quest " .. tid
''')
print('timed quests:', _timed)
if not _timed.startswith('ok'): sys.exit(1)

# shared caves: waypoints of different quests at one place share one key (build_nq.snap_vias), so reaching it for one
# quest ticks off every other quest's "go" step there; the way in to a giver stays due until the quest is picked up
_cave = L.execute('''
local NQ = NoobQuest
local R, G, STEP = NQ.Router, NQ.Guide, NQ.STEP
local fails = {}
local pts, near = {}, 0
for id, n in pairs(NQ.Notes) do
  for kind, via in pairs({ obj = n.via, accept = n.viaAccept, turnin = n.viaTurnin }) do
    for k, w in ipairs(via) do pts[#pts+1] = { id = id, kind = kind ~= "obj" and kind or nil, k = k, w = w } end
  end
end
local shareA, shareB
for i = 1, #pts do
  for j = i + 1, #pts do
    local a, b = pts[i], pts[j]
    if a.id ~= b.id and a.w[5] == b.w[5] and a.w[5] >= 0 then
      local d = math.sqrt((a.w[6] - b.w[6]) ^ 2 + (a.w[7] - b.w[7]) ^ 2)
      if d <= 20 then
        if R.ViaKey(a.w) ~= R.ViaKey(b.w) then
          fails[#fails+1] = string.format("%d and %d have waypoints %.0f yd apart at two places", a.id, b.id, d)
        elseif a.k == 1 and b.k == 1 and not shareA then shareA, shareB = a, b; near = near + 1
        else near = near + 1 end
      end
    end
  end
end
NQ.char.goSeen, NQ.char.goPinned = {}, {}
if shareA then
  R.ViaMark(shareA.id, 1, shareA.kind)
  if R.ViaDone(shareB.id, shareB.kind) < 1 then fails[#fails+1] = "reaching " .. shareA.id .. "'s entrance did not tick off " .. shareB.id .. "'s" end
  NQ.char.goSeen = {}
end
-- the way in to a giver: due before the accept, reached by standing there, done once the quest is in the log
local gid
for id, n in pairs(NQ.Notes) do if n.viaAccept and n.viaAccept[1][5] >= 0 and not NQ.state.log[id] and not NQ.state.completed[id] then gid = id; break end end
if gid then
  local w = NQ.Notes[gid].viaAccept[1]
  local go = { STEP.GO, gid, w[2], w[3], w[4], 1, w[5], w[6], w[7], w[1], 0, 1, "accept" }
  local pos = NQ.state.pos
  NQ.state.pos = { w[5], w[6] + 500, w[7] + 500 }
  if G.Satisfied(go) then fails[#fails+1] = "giver waypoint of " .. gid .. " counted done before the accept" end
  NQ.state.pos = { w[5], w[6] + 3, w[7] }
  if not G.Satisfied(go) then fails[#fails+1] = "standing at the giver waypoint of " .. gid .. " did not reach it" end
  NQ.char.goSeen = {}
  NQ.state.pos = { w[5], w[6] + 500, w[7] + 500 }
  NQ.state.log[gid] = "accepted"
  if not G.Satisfied(go) then fails[#fails+1] = "giver waypoint of " .. gid .. " still due after the accept" end
  NQ.state.log[gid] = nil
  NQ.state.pos = pos
else fails[#fails+1] = "no giver waypoint to check" end
NQ.char.goSeen, NQ.char.goPinned = {}, {}
return (#fails == 0 and "ok" or table.concat(fails, "; "))
  .. string.format(" | %d waypoints, %d cross-quest pairs at one place%s; giver waypoint %s", #pts, near,
    shareA and (" (" .. shareA.id .. " ticks off " .. shareB.id .. ")") or "", tostring(gid))
''')
print('shared caves and giver waypoints:', _cave)
if not _cave.startswith('ok'): sys.exit(1)

# reputation to pick up (data/quest_rep.json): Encroaching Corruption (86799) needs Neutral with Timbermaw Hold; the
# repeatable Kirin Tor turn-in is offered only below Honored; a faction not met yet reads as its starting standing
_rep = L.execute('''
local NQ, R = NoobQuest, NoobQuest.Router
local fails = {}
local q = NQ.Q[86799]
if not q then return "no quest 86799" end
local rr = q[NQ.F.REPREQ]
if not (type(rr) == "table" and rr[1] == 576 and rr[2] == 0) then fails[#fails + 1] = "86799 has no Timbermaw Neutral requirement" end
local function planned(standing)
  P.rep[576] = standing; NQ.ResetRep()
  local st = {}
  for k, v in pairs(NQ.state) do st[k] = v end
  st.level = 51; st.completed = {}; st.log = {}; st.logDone = {}; st.logCount = 0
  local s = q[NQ.F.S]
  st.pos = { s[4], s[5], s[6], s[1], s[2], s[3] }
  local route = R.PlanWindow(st, R.Ladder()[1], nil, { only = { [86799] = true }, lookahead = 1000 })
  for _, stop in ipairs(route or {}) do if stop[2] == 86799 then return true end end
  return false
end
local hostile, neutral = planned(-3500), planned(0)
if hostile then fails[#fails + 1] = "planned at Hostile" end
if not neutral then fails[#fails + 1] = "not planned at Neutral" end
P.rep[576] = nil; NQ.ResetRep()
-- not met yet: the client reads 0 without a Neutral reaction -> the starting standing (Hostile)
local real = C_Reputation.GetFactionDataByID
C_Reputation.GetFactionDataByID = function(f) return { factionID = f, currentStanding = 0 } end
NQ.ResetRep()
local unmet = NQ.Rep(576)
C_Reputation.GetFactionDataByID = real; NQ.ResetRep()
if unmet >= 0 then fails[#fails + 1] = "unmet Timbermaw reads " .. unmet end
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. string.format(" | 86799 at Hostile: %s, at Neutral: %s; unmet Timbermaw %d",
  tostring(hostile), tostring(neutral), unmet)
''')
print('reputation to pick up:', _rep)
if not _rep.startswith('ok'): sys.exit(1)

# aura sub-steps (note 'buff'): Scarlet Subterfuge's "get the Scarlet Illusion" is done only while the aura is on
_aura = L.execute('''
local NQ, R = NoobQuest, NoobQuest.Router
local fails = {}
local n = NQ.Notes[5862]
if not (n and n.buff and n.buff[1] and n.buff[1][1] == 17961) then return "5862 has no Scarlet Illusion step" end
local st = n.steps[1]
local real = C_UnitAuras
local on = false
C_UnitAuras = { GetPlayerAuraBySpellID = function(id) if on and id == 17961 then return { name = "Scarlet Illusion", spellId = id } end end,
  GetAuraDataByIndex = function() return nil end }
local a = R.NoteStepDone(5862, 1, st)
on = true
local b = R.NoteStepDone(5862, 1, st)
on = false
local c = R.NoteStepDone(5862, 1, st)
C_UnitAuras = real
if a then fails[#fails + 1] = "done without the aura" end
if not b then fails[#fails + 1] = "not done with the aura" end
if c then fails[#fails + 1] = "still done after the aura dropped" end
if NQ.char.noteDone["5862:1"] then fails[#fails + 1] = "remembered as done" end
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. string.format(" | without %s, with %s, after %s", tostring(a), tostring(b), tostring(c))
''')
print('aura sub-steps:', _aura)
if not _aura.startswith('ok'): sys.exit(1)

# quest links: step lines and the quest log panel carry |Hquest links; plain text strips them
_links = L.execute('''
local G, UI = NoobQuest.Guide, NoobQuest.UI
local fails = {}
local s = G.steps[1]
for _, st in ipairs(G.steps) do   -- the first quest step (the plan may open with a flight path or hearth)
  if (st[1] == NoobQuest.STEP.ACCEPT or st[1] == NoobQuest.STEP.OBJ or st[1] == NoobQuest.STEP.TURNIN) and NoobQuest.Q[st[2]] then s = st; break end
end
local verb, rest = G.Parts(s)
if not (rest and rest:find("|Hquest:%d+:%-?%d+|h%[")) then fails[#fails+1] = "step text has no quest link: " .. tostring(rest) end
if G.Plain(G.Describe(s)):find("|H", 1, true) then fails[#fails+1] = "Plain kept the link" end
P.log[s[2]] = "accepted"; P.log[4402] = "done"; fire("QUEST_LOG_UPDATE")
UI.ToggleQuests()
local q = NoobQuestQuests
if not (q and q:IsShown()) then fails[#fails+1] = "quest panel not shown" end
local out = {}
for id in pairs(NoobQuest.state.log) do out[#out+1] = G.Plain(G.QuestLink(id)) end
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. " | " .. G.Plain(G.Describe(s)) .. " | log: " .. table.concat(out, ", ")
''')
print('quest links:', _links)
if not _links.startswith('ok'): sys.exit(1)

# window positions: a dragged window is saved to the character's settings and put back there when it is built again (after a restart)
_pos = L.execute('''
local UI, db = NoobQuest.UI, NoobQuest.db
local fails = {}
local main = NoobQuestFrame
main:SetPoint("TOPLEFT", UIParent, "TOPLEFT", 123, -45)   -- the player drags it here
main.scripts.OnDragStop(main)
local p = db.framePos and db.framePos.NoobQuestFrame
if not (p and p[1] == "TOPLEFT" and p[3] == 123 and p[4] == -45) then fails[#fails+1] = "drag not saved" end
db.framePos.NoobQuestSettings = { "BOTTOM", "BOTTOM", 10, 200 }   -- saved last session
UI.ToggleSettings()
local sp = NoobQuestSettings and NoobQuestSettings.pt
if not (sp and sp[1] == "BOTTOM" and sp[2] == UIParent and sp[4] == 10 and sp[5] == 200) then fails[#fails+1] = "settings not restored" end
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('window positions:', _pos)
if not _pos.startswith('ok'): sys.exit(1)

# the settings window builds (sub-option rows included) and the "Prioritize specific dungeons" list fills
L.execute('NoobQuest.UI.ShowSettings()')
_dl = L.eval('NoobQuest.UI.ShowDungeonList()')
_first = L.eval('(function() local l = NoobQuest.Router.DungeonList(); local e = l[1]; return e and (e[2] .. " " .. e[3] .. "-" .. e[4] .. ", up to " .. e[5] .. " quests") end)()')
print('dungeon list:', 'ok' if _dl and _dl > 0 else 'EMPTY', '|', _dl, 'dungeons, first:', _first)
if not (_dl and _dl > 0): sys.exit(1)
# the list is a page of the settings window (no window of its own): a back arrow and OK go back to the settings list,
# and so does Escape there (only on the main page does Escape close the window)
_nav = L.eval('''(function()
local fails, S = {}, NoobQuestSettings
local function escape()   -- the game's CloseSpecialWindows: hide every listed frame that is shown
  for _, n in ipairs(UISpecialFrames) do local f = _G[n]
    if f and f.shown then f.shown = false; if f.scripts.OnHide then f.scripts.OnHide(f) end end end
end
if NoobQuestDungeons then fails[#fails+1] = "separate dungeon window" end
NoobQuest.UI.ShowSettings(); S.scripts.OnShow(S)
if NoobQuest.UI.ShowDungeonList() <= 0 then fails[#fails+1] = "page empty" end
escape(); runTimers(1)
if not S.shown then fails[#fails+1] = "Escape on the page closed the window" end
if NoobQuestSettingsBack.shown then fails[#fails+1] = "Escape did not go back" end
NoobQuest.UI.ShowDungeonList(); escape(); runTimers(1); escape()
if S.shown then fails[#fails+1] = "Escape on the main page did not close the window" end
return #fails == 0 and "ok" or table.concat(fails, "; ")
end)()''')
print('settings pages:', _nav)
if _nav != 'ok': sys.exit(1)

# settings search: same box as the full route window; 2+ letters keep the settings whose label, description or
# section holds the text (a sub-option brings the options it hangs from), with a count line; clearing shows all
_ss = L.eval('''(function()
local fails, UI = {}, NoobQuest.UI
local all, info = UI.SettingsSearch("")
if #all < 15 or info then fails[#fails+1] = "unsearched: " .. #all .. " settings, info " .. tostring(info) end
if #UI.SettingsSearch("a") ~= #all then fails[#fails+1] = "one-letter search filtered the list" end
local k, info2 = UI.SettingsSearch("ARROW")   -- label/description text, case ignored
if not (#k == 1 and k[1] == "autoNav") then fails[#fails+1] = "'arrow' found " .. table.concat(k, ",") end
-- (the count line totals every setting: the other questing modes' sub-options, hidden under the dropdown, too)
local total = info2 and tonumber(info2:match("^1 of (%d+)"))
if not (total and total >= #all) then fails[#fails+1] = "count line: " .. tostring(info2) end
k = UI.SettingsSearch("right now")   -- through colour codes; its parents come along, in order
if table.concat(k, ",") ~= "prioritizeDungeons,prioritizeSpecific,dungeonNow" then fails[#fails+1] = "'right now' found " .. table.concat(k, ",") end
k = UI.SettingsSearch("safety")      -- a section's name finds all of it
if #k ~= 1 then fails[#fails+1] = "'safety' found " .. #k end
local none, info3 = UI.SettingsSearch("zzqqxxnothing")
if #none ~= 0 or not (info3 and info3:find("Clear shows every setting", 1, true)) then fails[#fails+1] = "nonsense search: " .. #none .. ", " .. tostring(info3) end
NoobQuestSettings.scripts.OnHide(NoobQuestSettings); NoobQuestSettings.scripts.OnShow(NoobQuestSettings)
if #UI.SettingsSearch("zzqqxxnothing") ~= 0 then fails[#fails+1] = "search lost on reopen" end
if #UI.SettingsSearch("") ~= #all then fails[#fails+1] = "clearing the search did not restore the list" end
return #fails == 0 and "ok" or table.concat(fails, "; ")
end)()''')
print('settings search:', _ss)
if _ss != 'ok': sys.exit(1)

# use-item steps: clicking the verb of a step done with an item uses that item (after targeting the step's NPC)
_use = L.execute('''
local G, UI, STEP = NoobQuest.Guide, NoobQuest.UI, NoobQuest.STEP
local fails = {}
local note = { STEP.OBJ, 92872 }; note[16] = 1          -- Dutiful Steps: throw the Pouch of Tomb Dust (hand-written note)
local id = G.UseItem(note)
if id ~= 278543 then fails[#fails+1] = "note step item " .. tostring(id) end
UI.SetLine(1, note, "the Pouch", "Use", nil, false)
local a = NoobQuestStepButton1.attr or {}
if a.type ~= "macro" or a.macrotext ~= "/use item:278543" then fails[#fails+1] = "note click: " .. tostring(a.macrotext) end
local obj = { STEP.OBJ, 9051 }; obj[15] = "Devilsaur"   -- Toxic Test: stab a Devilsaur with the Devilsaur Barb
UI.SetLine(1, obj, "Devilsaur", "Kill", "Devilsaur", true)
a = NoobQuestStepButton1.attr or {}
if not (a.macrotext or ""):find("/targetexact Devilsaur\\n/tm !8\\n/use item:22432", 1, true) then
	fails[#fails+1] = "objective click: " .. tostring(a.macrotext) end
local dowse = { STEP.OBJ, 992 }; dowse[15] = "Tapped Dowsing Widget"   -- Gadgetzan Water Survey: use the untapped widget
UI.SetLine(1, dowse, "Tapped Dowsing Widget", "Do", nil, false)        -- at the pool (an item objective from an object)
a = NoobQuestStepButton1.attr or {}
if a.type ~= "macro" or a.macrotext ~= "/use item:8584" then fails[#fails+1] = "item-objective click: " .. tostring(a.macrotext) end
local hot = { STEP.OBJ, 974 }; hot[15] = "Fire Plume Ridge Hot Spot"   -- Finding the Source: the thermometer, named
local hd = G.Plain(G.Describe(hot))
if not hd:find("^Use Krakle's Thermometer for .-Finding the Source.-: Fire Plume Ridge Hot Spot") or hd:find("Krakle in Un'Goro", 1, true) then
	fails[#fails+1] = "use-item text: " .. hd end
-- The Star, the Hand and the Heart: names the monster to kill, and the click targets it and marks it with a skull
local star, F = NoobQuest.Q[735] and 735 or 736, NoobQuest.F
local kills = { ["Star of Xil'yeh"] = { "Grel'borg the Miser" }, ["The Legacy Heart"] = { "Mogh the Undying" } }
for item, m in pairs(kills) do
	local s = { STEP.OBJ, star }; s[15] = item
	for _, p in ipairs(NoobQuest.Q[star][F.OBJ]) do if p[12] == item then s[20], s[21] = p[13], p[14] end end
	local verb, rest = G.Parts(s)
	if verb ~= "Kill" or not G.Plain(rest):find(m[1] .. ": " .. item, 1, true) then
		fails[#fails+1] = "kill text: " .. G.Plain(G.Describe(s)) end
	local who, hostile = G.Target(s)
	UI.SetLine(1, s, rest, verb, who, hostile)
	a = NoobQuestStepButton1.attr or {}
	if a.type ~= "macro" or a.macrotext ~= "/cleartarget\\n/targetexact " .. m[1] .. "\\n/tm !8" then
		fails[#fails+1] = "kill click: " .. tostring(a.macrotext) end
end
for k, ns in ipairs(NoobQuest.Notes[star].steps) do   -- its kelp / Dagun steps: the click targets those monsters too
	if ns[11] ~= "" and ns[13] == 0 then
		local s = { STEP.OBJ, star }; s[16], s[20], s[21] = k, ns[11], ns[12]
		local verb, rest = G.Parts(s)
		local who, hostile = G.Target(s)
		UI.SetLine(1, s, rest, verb, who, hostile)
		a = NoobQuestStepButton1.attr or {}
		if verb ~= "Kill" or a.macrotext ~= "/cleartarget\\n/targetexact " .. ns[11] .. "\\n/tm !8" then
			fails[#fails+1] = "note kill click: " .. tostring(verb) .. " " .. tostring(a.macrotext) end
	end
end
local plain = { STEP.OBJ, 92102 }; plain[16] = nil; plain[15] = "nothing"
if G.UseItem(plain) then fails[#fails+1] = "item on a step without one" end
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('use-item steps:', _use)
if not _use.startswith('ok'): sys.exit(1)

# items used along the way (Gnomish Garbage: drop the Crate of Radioactive Refuse 5 times, 30 s apart, out of
# Gadgetzan). Router: no stop of its own when the route is out in Tanaris anyway, the old spot and waits when not.
# Window: a pinned line on top - greyed in town / on cooldown, a click uses the crate when ready, gone when done.
_along = L.execute('''
local NQ = NoobQuest
local R, G, UI = NQ.Router, NQ.Guide, NQ.UI
local fails = {}
local ns = NQ.Notes[97536] and NQ.Notes[97536].steps[1]
if not (ns and ns[15]) then return "no along note for 97536" end
local town = { 1, -7112, -3828, 1446, 52.3, 26.89 }    -- Jhordy Lapforge, inside Gadgetzan
local out = { 1, -7191, -4600, 1446, 63.6, 29.6 }      -- open desert ~800 yd east (toward Steamwheedle Port)
local function stops()
	local p = { ns[2], ns[3], ns[4], ns[5], ns[6], ns[7], ns[8], 0, 0, "", "", ns[10] }
	local s = R.AlongStop({ "obj", 97536, R.W(p), ns[8], p, note = 1 }, 97536, ns)
	return { { "accept", 97536, town, 5 }, s, { "turnin", 97536, town, 5 } }
end
local function find(r) for _, st in ipairs(r) do if st[1] == "obj" and st[2] == 97536 then return st end end end
-- 1) the route already goes out into Tanaris: done there, only the uses (the leg back covers the cooldowns)
local r1 = R.InsertStops({ { "obj", 1, out, 60 }, { "obj", 2, town, 60 } }, stops(), town, 1)
local a = r1 and find(r1)
if not (a and a.alongAt) then fails[#fails+1] = "not placed along the way"
elseif a[4] > 60 then fails[#fails+1] = "along work " .. a[4] .. " s" end
-- 2) the route stays in town: the old spot, waiting out the cooldowns there
local r2 = R.InsertStops({ { "obj", 2, town, 60 } }, stops(), town, 1)
local b = r2 and find(r2)
if not b or b.alongAt then fails[#fails+1] = "town-only route used along"
elseif b[4] < 120 then fails[#fails+1] = "fallback work " .. b[4] .. " s" end
-- 3) the pinned line, never a step of its own
local ok, steps = pcall(R.ToSteps, r1, { pos = town, level = 45, completed = {}, log = {}, logDone = {}, logCount = 0 })
if not ok then fails[#fails+1] = "ToSteps: " .. tostring(steps)
else for _, s in ipairs(steps) do if s[1] == NQ.STEP.OBJ and s[2] == 97536 then fails[#fails+1] = "along stop got a step" end end end
local st, saved = NQ.state, { NQ.state.pos, C_Container.GetItemCooldown }
st.log[97536] = true
st.progress = st.progress or {}
st.progress[97536] = { { low = "experimental refuse discarded: 2/5", text = "Experimental Refuse discarded: 2/5", have = 2, need = 5, finished = false } }
local function line() UI.Update(); return NoobQuestStepButton1, (NoobQuestStepButton1.rest.text or "") end
st.pos = town
local btn, txt = line()
if not txt:find("leave town first", 1, true) then fails[#fails+1] = "in town: " .. txt end
if (btn.attr or {}).type ~= nil then fails[#fails+1] = "in town but clickable" end
st.pos = out
btn, txt = line()
if not (txt:find("(2/5)", 1, true) and txt:find("outside Gadgetzan", 1, true)) then fails[#fails+1] = "ready text: " .. txt end
if (btn.attr or {}).macrotext ~= "/use item:278194" then fails[#fails+1] = "ready click: " .. tostring((btn.attr or {}).macrotext) end
C_Container.GetItemCooldown = function() return GetTime() - 10, 30, 1 end
btn, txt = line()
if not txt:find("ready in 20 s", 1, true) then fails[#fails+1] = "cooldown: " .. txt end
C_Container.GetItemCooldown = saved[2]
st.pos = { 1, -7191, -4600, 1440, 50, 50 }   -- another zone: no line
if #G.PinnedLines() ~= 0 then fails[#fails+1] = "line outside the zone" end
st.pos = out
st.progress[97536][1].have, st.progress[97536][1].finished = 5, true
if #G.PinnedLines() ~= 0 then fails[#fails+1] = "line after 5/5" end
st.log[97536], st.progress[97536], st.pos = nil, nil, saved[1]
NQ.char.noteDone["97536:1"] = nil
UI.Update()
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. string.format(" | along %.0f s, at the spot %.0f s", a and a[4] or -1, b and b[4] or -1)
''')
print('along-the-way items:', _along)
if not _along.startswith('ok'): sys.exit(1)

# pinned lines in general (note step 'pin'): a target-only pin shown near its point (the click targets and marks the
# NPC), a text-only pin shown in its zone (no click), both gone once done / out of place
_pin = L.execute('''
local NQ = NoobQuest
local G, UI = NQ.Guide, NQ.UI
local fails, st = {}, NQ.state
local nl = string.char(10)
NQ.Notes[990001] = { replaces = {}, turnin = "", accept = "", steps = {
	{ "Watch for Marin Noggenfogger.", 1446, 51, 28, 1, -7150, -3800, 60, 0, "Marin found", "Marin Noggenfogger", 0, 0, "", 0,
	  { 0, 0, 0, 0, 0, 1, -7150, -3800, 300, "", "" } },
	{ "Mind the patrol on the road.", 1446, 51, 28, 1, -7150, -3800, 60, 0, "", "", 1, 0, "", 0,
	  { 1446, 0, 0, 0, 0, 0, 0, 0, 0, "Mind the patrol on the road", "" } } } }
local saved = st.pos
st.log[990001] = true
st.pos = { 1, -7150, -3850, 1446, 51, 29 }   -- 50 yd from the point: both
local lines = G.PinnedLines()
if #lines ~= 2 then fails[#fails+1] = "near: " .. #lines .. " lines" end
UI.Update()
local b1, b2 = NoobQuestStepButton1, NoobQuestStepButton2
if (b1.attr or {}).macrotext ~= "/cleartarget" .. nl .. "/targetexact Marin Noggenfogger" .. nl .. "/tm !1" then
	fails[#fails+1] = "target click: " .. tostring((b1.attr or {}).macrotext) end
if not (b1.verb.text or ""):find("Target", 1, true) then fails[#fails+1] = "target verb: " .. tostring(b1.verb.text) end
if (b2.rest.text or "") ~= "Mind the patrol on the road" then fails[#fails+1] = "text pin: " .. tostring(b2.rest.text) end
if (b2.attr or {}).type ~= nil then fails[#fails+1] = "text pin clickable" end
st.pos = { 1, -7150, -4400, 1446, 60, 29 }   -- 600 yd away, same zone: the text pin only
lines = G.PinnedLines()
if not (#lines == 1 and lines[1].step[16] == 2) then fails[#fails+1] = "far: " .. #lines .. " lines" end
st.pos = { 1, -7150, -3850, 1440, 51, 29 }   -- another zone (the target pin's point still near): the target pin only
lines = G.PinnedLines()
if not (#lines == 1 and lines[1].step[16] == 1) then fails[#fails+1] = "other zone: " .. #lines .. " lines" end
NQ.char.noteDone["990001:1"] = true          -- Marin found
st.pos = { 1, -7150, -3850, 1446, 51, 29 }
lines = G.PinnedLines()
if not (#lines == 1 and lines[1].step[16] == 2) then fails[#fails+1] = "after done: " .. #lines .. " lines" end
st.log[990001], NQ.Notes[990001], NQ.char.noteDone["990001:1"], st.pos = nil, nil, nil, saved
-- zone reminder: Un'Goro Power Crystals while Crystals of Power is not turned in and any colour is short of 7
local savedCount, savedDone = NQ.ItemCount, st.completed[4284]
local bag = { [11184] = 7, [11185] = 7, [11186] = 7, [11188] = 3 }
NQ.ItemCount = function(i) return bag[i] or 0 end
st.completed[4284] = nil
st.pos = { 1, -7100, -1000, 1449, 50, 50 }
lines = G.PinnedLines()
if not (#lines == 1 and lines[1].text:find("Power Crystals", 1, true) and not lines[1].step) then fails[#fails+1] = "ungoro short: " .. #lines end
UI.Update()
if not (NoobQuestStepButton1.rest.text or ""):find("Power Crystals", 1, true) then fails[#fails+1] = "ungoro line: " .. tostring(NoobQuestStepButton1.rest.text) end
bag[11188] = 7
if #G.PinnedLines() ~= 0 then fails[#fails+1] = "ungoro with 7 of each" end
bag[11188] = 0
st.completed[4284] = true
if #G.PinnedLines() ~= 0 then fails[#fails+1] = "ungoro after turn-in" end
st.completed[4284] = nil
st.pos = { 1, -7150, -3850, 1446, 51, 29 }
if #G.PinnedLines() ~= 0 then fails[#fails+1] = "crystals outside Un'Goro" end
NQ.ItemCount, st.completed[4284], st.pos = savedCount, savedDone, saved
UI.Update()
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('pinned lines:', _pin)
if not _pin.startswith('ok'): sys.exit(1)

# collapsed quest log header: its quests are missing from the listing but still in the log - their objectives
# must not count as done (Skulk Rock Clean-up showed only "Turn in" while the kills were 0/10)
_col = L.execute('''
local NQ = NoobQuest
local fails = {}
P.log[2877] = "accepted"
P.prog[2877] = { {text = "Green Sludge slain: 0/10", numFulfilled = 0, numRequired = 10, finished = false} }
NQ.RefreshLog()
if not NQ.state.log[2877] then fails[#fails+1] = "not in the log while expanded" end
P.collapsed[2877] = true
NQ.RefreshLog()
if not NQ.state.log[2877] then fails[#fails+1] = "lost under a collapsed header" end
if NQ.state.logDone[2877] then fails[#fails+1] = "counted as complete" end
if NQ.ObjProgress(2877, "Green Sludge") then fails[#fails+1] = "kills counted as done" end
-- one objective's name inside another's line (Demon Dogs): each step gets its own line, whatever the order
P.log[5542] = "accepted"
P.prog[5542] = { {text = "Plaguehound Runt slain: 14/20", numFulfilled = 14, numRequired = 20, finished = false},
	{text = "Plaguehound slain: 3/5", numFulfilled = 3, numRequired = 5, finished = false},
	{text = "Frenzied Plaguehound slain: 5/5", numFulfilled = 5, numRequired = 5, finished = true} }
NQ.RefreshLog()
local _, _, oP = NQ.ObjProgress(5542, "Plaguehound")
local _, _, oR = NQ.ObjProgress(5542, "Plaguehound Runt")
local fF = NQ.ObjProgress(5542, "Frenzied Plaguehound")
if not (oP and oP.text == "Plaguehound slain: 3/5") then fails[#fails+1] = "Plaguehound matched " .. tostring(oP and oP.text) end
if not (oR and oR.text == "Plaguehound Runt slain: 14/20") then fails[#fails+1] = "Plaguehound Runt matched " .. tostring(oR and oR.text) end
if not fF then fails[#fails+1] = "Frenzied Plaguehound not done" end
P.log[5542] = nil; P.prog[5542] = nil
P.log[2877] = nil; P.collapsed[2877] = nil; P.prog[2877] = nil
NQ.RefreshLog()
if NQ.state.log[2877] or NQ.char.logSeen[2877] then fails[#fails+1] = "kept after it left the log" end
P.log[2878] = "accepted"; P.collapsed[2878] = true   -- accepted straight into a collapsed header
NQ.RefreshLog(2878)
if not NQ.state.log[2878] then fails[#fails+1] = "accepted quest under a collapsed header not found" end
P.log[2878] = nil; P.collapsed[2878] = nil; NQ.RefreshLog()
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('collapsed log header:', _col)
if not _col.startswith('ok'): sys.exit(1)

# a quest with no objectives is complete the moment it is accepted (The Hidden Key 328): its hand-written sub-steps
# ("Enter the Kurzen cave", "Open the strongbox") must stay due until reached, not vanish straight to the turn-in
_noobj = L.execute('''
local NQ, STEP, F = NoobQuest, NoobQuest.STEP, NoobQuest.F
local G, R, st = NQ.Guide, NQ.Router, NQ.state
local fails = {}
local id = 999328
NQ.Q[id] = { "Test Hidden Key", 37, 30 }; NQ.Q[id][F.OBJ] = {}
NQ.Notes[id] = { replaces = {}, steps = {
	{ "Enter the cave.", 1434, 45, 8, 0, -11509, -650, 60, 0, "", "", 1, 0, "" },
	{ "Open the strongbox.", 1434, 49.6, 7.6, 0, -11492, -944, 60, 0, "", "", 1, 2719, "Small Brass Key" } } }
local savedPos = st.pos
st.log[id], st.logDone[id] = true, true
st.pos = { 0, -11000, -900, 1434, 50, 50 }
local function step(k) local s = { STEP.OBJ, id, 1434, 45, 8, 30, 0, -11509, -650, "", 0, 0, 0, "", "" }; s[16] = k; return s end
if not R.NoObjectives(id) then fails[#fails+1] = "not seen as objective-less" end
if G.Satisfied(step(1)) then fails[#fails+1] = "cave step done while far away" end
if G.Satisfied(step(2)) then fails[#fails+1] = "strongbox step done while far away" end
local stops = 0
for _, s in ipairs(R.QuestStops(id, NQ.Q[id], true, true, st.pos)) do if s[1] == "obj" then stops = stops + 1 end end
if stops ~= 2 then fails[#fails+1] = "planner kept " .. stops .. " sub-step stops" end
st.pos = { 0, -11505, -652, 1434, 45, 8 }   -- at the cave mouth
if not G.Satisfied(step(1)) then fails[#fails+1] = "cave step not done on arrival" end
st.pos = { 0, -11492, -944, 1434, 49.6, 7.6 }   -- at the strongbox: using the key is the turn-in, not arriving
if G.Satisfied(step(2)) then fails[#fails+1] = "item step done by standing there" end
-- our data lacks its objectives but the client counts them (From Seed to Sprout: "Sapling planted: 5/5"): complete in
-- the log is real then. The item a quest hands over to carry ("1/1" from the accept on) says nothing
local function planned()
	local n = 0
	for _, s in ipairs(R.QuestStops(id, NQ.Q[id], true, true, st.pos)) do if s[1] == "obj" then n = n + 1 end end
	return n
end
local savedProg = st.progress
st.pos = { 0, -11000, -900, 1434, 50, 50 }
NQ.char.noteDone[id .. ":1"] = nil
st.progress = { [id] = { { text = "Small Brass Key: 1/1", low = "small brass key: 1/1", have = 1, need = 1, finished = true, type = "item" } } }
if G.Satisfied(step(2)) or planned() ~= 2 then fails[#fails+1] = "carried item read as the sub-steps done" end
st.progress = { [id] = { { text = "Sapling planted: 5/5", low = "sapling planted: 5/5", have = 5, need = 5, finished = true, type = "object" } } }
if not G.Satisfied(step(2)) then fails[#fails+1] = "sub-step kept after the client counted it complete" end
if planned() ~= 0 then fails[#fails+1] = "planner kept sub-steps the client counted complete" end
st.progress = savedProg
st.completed[id] = true
if not G.Satisfied(step(2)) then fails[#fails+1] = "item step not done after the turn-in" end
NQ.Q[id], NQ.Notes[id], st.log[id], st.logDone[id], st.completed[id], st.pos = nil, nil, nil, nil, nil, savedPos
NQ.char.noteDone[id .. ":1"], NQ.char.noteDone[id .. ":2"] = nil, nil
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('objective-less sub-steps:', _noobj)
if not _noobj.startswith('ok'): sys.exit(1)

# The Star, the Hand and the Heart (735 / 736): the kelp that summons Dagun is no client objective, so the bags tell it is
# found; used up on the altar it stays found, and the Hand of Dagun clears every step of the summoning
_kelp = L.execute('''
local NQ, STEP = NoobQuest, NoobQuest.STEP
local G, R, st = NQ.Guide, NQ.Router, NQ.state
local fails, id = {}, NQ.Q[735] and 735 or 736
local n = #NQ.Notes[id].steps
local sLog, sDone, sProg, sComp, sCount = st.log[id], st.logDone[id], st.progress, st.completed[id], NQ.ItemCount
local kelp = 0
NQ.ItemCount = function(i) return i == 4639 and kelp or 0 end
st.log[id], st.logDone[id], st.completed[id] = true, nil, nil
for k = 1, n do NQ.char.noteDone[id .. ":" .. k] = nil end
local function line(name, have) return { text = have .. "/1 " .. name, low = (have .. "/1 " .. name):lower(), have = have, need = 1, finished = have == 1, type = "item" } end
local function bags(k, star, hand, heart)
	kelp = k
	st.progress = { [id] = { line("Star of Xil'yeh", star), line("Hand of Dagun", hand), line("The Legacy Heart", heart) } }
end
local function check(what, due, stops)   -- due: the hand-written steps still due, stops: objective stops planned
	local got, planned = 0, 0
	for k = 1, n do
		local s = { STEP.OBJ, id }; s[15], s[16] = NQ.Notes[id].steps[k][10], k
		if not G.Satisfied(s) then got = got + 1 end
	end
	for _, s in ipairs(R.QuestStops(id, NQ.Q[id], true, false, st.pos)) do if s[1] == "obj" then planned = planned + 1 end end
	if got ~= due or planned ~= stops then fails[#fails+1] = what .. ": " .. got .. " due, " .. planned .. " planned" end
end
bags(0, 0, 0, 0); check("nothing yet", n, n + 2)
bags(0, 0, 0, 1); check("Heart first", n, n + 1)
bags(1, 0, 0, 1); check("kelp found", n - 1, n)
bags(0, 0, 0, 1); check("kelp used", n - 1, n)
bags(0, 0, 1, 1); check("Hand looted", 0, 1)
for k = 1, n do NQ.char.noteDone[id .. ":" .. k] = nil end
st.log[id], st.logDone[id], st.progress, st.completed[id], NQ.ItemCount = sLog, sDone, sProg, sComp, sCount
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('kelp steps:', _kelp)
if _kelp != 'ok': sys.exit(1)

# objectives the data names alike ("Cannon Ammunition" three times: See Ya, Scallywags! 95165) carry the client's own
# lines (tools/build_nq.py load_questdb), so each step ticks off by itself
_lines = L.execute('''
local NQ, STEP, F = NoobQuest, NoobQuest.STEP, NoobQuest.F
local G, R, st = NQ.Guide, NQ.Router, NQ.state
local fails, id = {}, 95165
local q = NQ.Q[id]
if not q then return "quest 95165 is not in the data" end
local function line(n, have) local t = n .. " Ship Charge planted: " .. have .. "/1"
	return { text = t, low = t:lower(), have = have, need = 1, finished = have == 1, type = "object" } end
local savedProg, savedLog = st.progress, st.log[id]
st.log[id] = true
st.progress = { [id] = { line("First", 1), line("Second", 1), line("Third", 0) } }
for k, want in ipairs({ true, true, false }) do
	local p = q[F.OBJ][k]
	local s = { STEP.OBJ, id, p[1], p[2], p[3], 44, p[4], p[5], p[6], "", 0, 0, 0, "", p[12] }
	if (G.Satisfied(s) and true or false) ~= want then fails[#fails+1] = p[12] .. " done: " .. tostring(not want) end
	if not want and not G.Describe(s):find("Third Ship Charge planted: 0/1", 1, true) then fails[#fails+1] = "text: " .. G.Describe(s) end
end
local left = {}
for _, s in ipairs(R.QuestStops(id, q, true, false, st.pos)) do if s[1] == "obj" then left[#left+1] = s[5][12] end end
if #left ~= 1 or left[1] ~= "Third Ship Charge planted" then fails[#fails+1] = "planned: " .. table.concat(left, ", ") end
st.progress, st.log[id] = savedProg, savedLog
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('objectives named alike:', _lines)
if not _lines.startswith('ok'): sys.exit(1)

# quests not picked up yet keep their objective steps in a live plan: "not in the log" must not read as done before
# the accept (Slay the Spitelash / Skulk Rock Clean-up showed only Accept and Turn in, the kills were dropped)
_pend = L.execute('''
local NQ, STEP = NoobQuest, NoobQuest.STEP
local G = NQ.Guide
-- a fixed live list built from guide-route rows: a quest not picked up yet, with its accept, objectives and turn-in
local rows, pick = NQ.Route, nil
for i, s in ipairs(rows) do
	local id = s[2]
	if s[1] == STEP.ACCEPT and not NQ.state.log[id] and not NQ.state.completed[id] and not NQ.char.skipped[id] then
		local list = { s }
		for j = i + 1, math.min(#rows, i + 60) do
			local r = rows[j]
			if r[2] == id and (r[1] == STEP.OBJ or r[1] == STEP.TURNIN) then list[#list + 1] = r end
			if r[2] == id and r[1] == STEP.TURNIN then break end
		end
		if #list >= 3 and list[2][1] == STEP.OBJ and (list[2][16] or 0) == 0 and type(list[2][17]) ~= "table" then pick = list; break end
	end
end
if not pick then return "no guide-route quest with accept, objectives and turn-in to check" end
local id = pick[1][2]
local function count()
	local n = 0
	for _, s in ipairs(G.steps) do if s[1] == STEP.OBJ and s[2] == id then n = n + 1 end end
	return n
end
local fails, want = {}, #pick - 2
G.mode = "live"; G.steps = { unpack(pick) }
G.Refresh(); G.Refresh()
if count() ~= want then fails[#fails + 1] = "dropped before the accept (" .. count() .. "/" .. want .. ")" end
P.log[id] = "accepted"; NQ.RefreshLog(id); G.Refresh()
if count() ~= want then fails[#fails + 1] = "dropped after the accept (" .. count() .. "/" .. want .. ")" end
P.log[id] = nil; NQ.RefreshLog(); G.Refresh()   -- abandoned: its accept is gone, so its objectives go too
if count() ~= 0 then fails[#fails + 1] = "kept after abandoning" end
G.ForceReroute()
for _ = 1, 20000 do if not NQ.Router.Busy() then break end runTimers(1) end
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. " | " .. NQ.Q[id][NQ.F.NAME] .. ", " .. want .. " objective steps"
''')
print('steps before the accept:', _pend)
if not _pend.startswith('ok'): sys.exit(1)

# skipping a quest still in a full log: the route counted on its turn-in to free the slot for the next pickup, so an
# Abandon step for it goes first (Tooga's Quest skipped at 40/40 left "Accept Dunemaul Dues" -> "quest log full")
_skipfull = L.execute('''
local NQ, STEP = NoobQuest, NoobQuest.STEP
local G = NQ.Guide
local A, B = 2877, 2878
local lv = NQ.state.level
local function row(t, id) return { t, id, 1446, 50, 50, lv, 1, 0, 0, "", 1 } end
local function list() return { row(STEP.OBJ, A), row(STEP.TURNIN, A), row(STEP.ACCEPT, B), row(STEP.TURNIN, B) } end
local fails = {}
P.log[A] = "accepted"; NQ.RefreshLog(A)
-- room to spare: nothing to abandon
G.mode = "live"; G.steps = list(); NQ.state.logCount = 30
G.Skip()
if G.steps[1] and G.steps[1][1] == STEP.ABANDON then fails[#fails + 1] = "abandon suggested with room in the log" end
-- full log: the pickup after the skipped turn-in would be one too many
NQ.char.skipped[A] = nil
G.steps = list(); NQ.state.logCount = NQ.LOG_CAP
G.Skip()
local s = G.steps[1]
if not (s and s[1] == STEP.ABANDON and s[2] == A and s[10] == "skipped") then fails[#fails + 1] = "no abandon step first"
elseif not G.Plain(G.Describe(s)):find("needs its quest log slot", 1, true) then fails[#fails + 1] = "text: " .. G.Plain(G.Describe(s)) end
if not (G.steps[2] and G.steps[2][1] == STEP.ACCEPT and G.steps[2][2] == B) then fails[#fails + 1] = "accept not next" end
G.Refresh()
local n = 0
for _, st in ipairs(G.steps) do if st[1] == STEP.ABANDON then n = n + 1 end end
if n ~= 1 then fails[#fails + 1] = n .. " abandon steps after a refresh" end
-- abandoned in game: the step goes
P.log[A] = nil; NQ.RefreshLog(); NQ.state.logCount = NQ.LOG_CAP - 1; G.Refresh()
if G.steps[1] and G.steps[1][1] == STEP.ABANDON then fails[#fails + 1] = "abandon step kept after abandoning" end
-- Skip on the abandon step keeps the quest: not suggested again
NQ.char.skipped[A] = nil
P.log[A] = "accepted"; NQ.RefreshLog(A)
G.steps = list(); NQ.state.logCount = NQ.LOG_CAP
G.Skip(); G.Skip()
if G.steps[1] and G.steps[1][1] == STEP.ABANDON then fails[#fails + 1] = "abandon step back after keeping it" end
if not NQ.char.keepInLog[A] then fails[#fails + 1] = "not marked kept" end
NQ.char.keepInLog[A] = nil; NQ.char.skipped[A] = nil; NQ.char.skipped[B] = nil
P.log[A] = nil; NQ.RefreshLog()
G.ForceReroute()
for _ = 1, 20000 do if not NQ.Router.Busy() then break end runTimers(1) end
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('skip with a full log:', _skipfull)
if not _skipfull.startswith('ok'): sys.exit(1)

# the quest log at its cap: the finished route gets an Abandon step only where a pickup would overflow it, one per
# slot it needs (no fixed slack), from the log quests it does not use - skipped-for-good first (Brutal Politics was
# never suggested), kept ones never; with none left, the quest worth least to the route there leaves it
_abskip = L.execute('''
local NQ = NoobQuest
local R = NQ.Router
local F, FLAG = NQ.F, NQ.FLAG
local pick = {}   -- quests that are not dungeon or elite quests
for id, q in pairs(NQ.Q) do
	if #pick < 6 and not R.DungeonOf(q) and not NQ.HasBit(q[F.FLAGS], FLAG.eliteTarget) and not NQ.DungeonChain[id] then pick[#pick + 1] = id end
end
table.sort(pick)
local A, B, C, D, E, G = pick[1], pick[2], pick[3], pick[4], pick[5], pick[6]
local fails = {}
local savedDrop, savedSkip, savedKeep = R.dropped, NQ.char.skipped, NQ.char.keepInLog
local town = { 1, -7112, -3828, 1446, 52.3, 26.89 }
local cap = NQ.LogCap()
local function st(n) return { log = { [A] = true, [B] = true, [C] = true }, logDone = {}, completed = {}, level = NQ.state.level, logCount = n, pos = town } end
local function route() return { { "accept", D, town, 5 }, { "turnin", D, town, 5 }, { "accept", E, town, 5 }, { "accept", G, town, 5 },
	{ "turnin", E, town, 5 }, { "turnin", G, town, 5 } } end
local function abandons(at) local n = 0; for _, l in pairs(at) do n = n + #l end; return n end
NQ.char.skipped, NQ.char.keepInLog, R.dropped = { [A] = true }, {}, {}
-- one under the cap: the second of two open pickups (stop 4) needs a slot; the skipped quest goes, right there
local r, at = R.FitLog(route(), st(cap - 1))
if abandons(at) ~= 1 then fails[#fails + 1] = abandons(at) .. " abandons (want 1)" end
if not (at[4] and at[4][1][1] == A and at[4][1][2] == "skipped") then fails[#fails + 1] = "skipped quest not abandoned before the overflowing pickup" end
if #r ~= 6 then fails[#fails + 1] = "route changed: " .. #r .. " stops" end
-- at the cap: one at the first pickup, one more at the second (skipped first, then a log quest the route does not use)
r, at = R.FitLog(route(), st(cap))
if abandons(at) ~= 2 then fails[#fails + 1] = "at the cap: " .. abandons(at) .. " abandons (want 2)" end
if not (at[1] and at[1][1][1] == A) then fails[#fails + 1] = "skipped quest not first" end
if not (at[4] and (at[4][1][1] == B or at[4][1][1] == C)) then fails[#fails + 1] = "no unused log quest at the second pickup" end
-- room in the log: nothing
r, at = R.FitLog(route(), st(cap - 2))
if abandons(at) ~= 0 then fails[#fails + 1] = "room in the log: " .. abandons(at) .. " abandons" end
-- the route uses B: never abandoned
r, at = R.FitLog({ { "accept", D, town, 5 }, { "turnin", B, town, 5 }, { "turnin", D, town, 5 } }, st(cap))
for _, l in pairs(at) do for _, a in ipairs(l) do if a[1] == B then fails[#fails + 1] = "abandons a quest the route uses" end end end
-- a log quest dropped as unsafe is not abandoned for the route
R.dropped = { { B, "unsafe" }, { C, "value" } }
NQ.char.skipped = {}
r, at = R.FitLog(route(), st(cap - 1))
if not (at[4] and at[4][1][1] == C) then fails[#fails + 1] = "unsafe quest abandoned (or none)" end
R.dropped = {}
-- every log quest kept: the route itself gives way (one pickup goes, no abandon)
NQ.char.keepInLog = { [A] = true, [B] = true, [C] = true }
r, at = R.FitLog(route(), st(cap - 1))
if abandons(at) ~= 0 then fails[#fails + 1] = "kept quest abandoned" end
local accepts = 0
for _, s in ipairs(r) do if s[1] == "accept" then accepts = accepts + 1 end end
if accepts ~= 2 then fails[#fails + 1] = "kept log: " .. accepts .. " pickups left (want 2)" end
-- the Abandon step lands right before its pickup in the step rows
NQ.char.keepInLog = {}
NQ.char.skipped = { [A] = true }
local s0 = st(cap - 1)
local rr, steps = R.Finish(route(), s0)
local ai, gi
for i, s in ipairs(steps) do
	if s[1] == NQ.STEP.ABANDON and s[2] == A then ai = i end
	if s[1] == NQ.STEP.ACCEPT and s[2] == G then gi = gi or i end
end
if not (ai and gi and ai == gi - 1) then fails[#fails + 1] = "abandon row not right before the pickup (" .. tostring(ai) .. ", " .. tostring(gi) .. ")" end
R.dropped, NQ.char.skipped, NQ.char.keepInLog = savedDrop, savedSkip, savedKeep
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('quest log fit:', _abskip)
if not _abskip.startswith('ok'): sys.exit(1)

# a complete dungeon / elite quest in the log is just its turn-in: planned with "Allow dungeon quests" and "Include
# elite quests" off, as long as the turn-in is outside the dungeon (it was dropped as "unsafe")
_doneTurnin = L.execute('''
local NQ = NoobQuest
local R, F, FLAG = NQ.Router, NQ.F, NQ.FLAG
local savedInc, savedPri, savedElite = NQ.db.includeDungeons, NQ.db.prioritizeDungeons, NQ.db.includeElite
NQ.db.includeDungeons, NQ.db.prioritizeDungeons, NQ.db.includeElite = false, false, false
local fails = {}
local function pickQ(test)
	local best
	for id, q in pairs(NQ.Q) do
		local fl = q[F.FLAGS]
		if test(q, fl) and not NQ.HasBit(fl, FLAG.diesOnPurpose) and not NQ.HasBit(fl, FLAG.repeatable)
			and (q[F.RACE] or 0) == 0 and (q[F.CLASS] or 0) == 0 and (not best or id < best) then best = id end
	end
	return best
end
local cases = {
	{ "dungeon", pickQ(function(q, fl) return NQ.HasBit(fl, FLAG.dungeon) and q[F.EIN] ~= 1 end), true },
	{ "elite", pickQ(function(q, fl) return NQ.HasBit(fl, FLAG.eliteTarget) and not NQ.HasBit(fl, FLAG.dungeon) and (q[F.NEAR] or 0) == 0 end), true },
	{ "turn-in inside", pickQ(function(q, fl) return NQ.HasBit(fl, FLAG.dungeon) and q[F.EIN] == 1 end), false },
}
for _, c in ipairs(cases) do
	local id = c[2]
	if not id then fails[#fails + 1] = c[1] .. ": no such quest"
	else
		local q = NQ.Q[id]
		local lv = math.max(q[F.QL] or 1, q[F.RL] or 1)
		local state = { pos = NQ.state.pos, level = lv, completed = {}, log = { [id] = true }, logDone = { [id] = true }, logCount = 1 }
		local route = R.PlanWindow(state, R.Ladder()[1]) or {}
		local turned = false
		for _, st in ipairs(route) do if st[1] == "turnin" and st[2] == id then turned = true end end
		if turned ~= c[3] then fails[#fails + 1] = c[1] .. " " .. id .. (turned and ": turned in" or ": no turn-in") end
	end
end
NQ.db.includeDungeons, NQ.db.prioritizeDungeons, NQ.db.includeElite = savedInc, savedPri, savedElite
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('complete dungeon/elite turn-ins:', _doneTurnin)
if not _doneTurnin.startswith('ok'): sys.exit(1)

# an objective done with an item looted in the dungeon (note afterRun) goes after the run: Rot and Regret's Vial of
# Earth Song Water comes from Maraudon, then puts out Woodwyrd's burning tree. With the vial in hand, no second run.
_afterRun = L.execute('''
local NQ = NoobQuest
local R, F = NQ.Router, NQ.F
local id = 93404
local q, n = NQ.Q[id], NQ.Notes[id]
if not q then return "ok (not this faction)" end
if not (n and n.afterRun and n.runObjs) then return "no afterRun note" end
local savedInc, savedPri, savedLog, savedProg = NQ.db.includeDungeons, NQ.db.prioritizeDungeons, NQ.state.log, NQ.state.progress
NQ.db.includeDungeons, NQ.db.prioritizeDungeons = true, false
local fails = {}
local function plan(vial)
	NQ.state.log = { [id] = true }
	NQ.state.progress = { [id] = { { low = "vial of earth song water: " .. (vial and "1/1" or "0/1"), need = 1, have = vial and 1 or 0, finished = vial },
		{ low = "woodwyrd extinguished: 0/1", need = 1, have = 0, finished = false } } }
	local state = { pos = NQ.state.pos, level = 50, completed = {}, log = { [id] = true }, logDone = {}, logCount = 1 }
	local at = {}
	for i, st in ipairs(R.PlanWindow(state, R.Ladder()[1]) or {}) do
		local k = st[1] == "dungeon" and (st[2] == q[F.DUNGEON] and "run") or (st[2] == id and st[1]) or nil
		if k and not at[k] then at[k] = i end
	end
	return at
end
local a = plan(false)
if not (a.run and a.obj and a.turnin) then fails[#fails + 1] = string.format("no vial: run %s obj %s turnin %s", tostring(a.run), tostring(a.obj), tostring(a.turnin))
elseif not (a.run < a.obj and a.obj < a.turnin) then fails[#fails + 1] = string.format("no vial: run %d, tree %d, turn-in %d", a.run, a.obj, a.turnin) end
local b = plan(true)
for _, qid in ipairs((R.runQuests or {})[q[F.DUNGEON]] or {}) do
	if qid == id then fails[#fails + 1] = "vial in hand: Maraudon planned again for it" end
end
if not (b.obj and b.turnin and b.obj < b.turnin) then fails[#fails + 1] = "vial in hand: tree / turn-in missing" end
NQ.db.includeDungeons, NQ.db.prioritizeDungeons, NQ.state.log, NQ.state.progress = savedInc, savedPri, savedLog, savedProg
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('objective after the dungeon run:', _afterRun)
if not _afterRun.startswith('ok'): sys.exit(1)

# Locked Away (5060): the Locked Cabinet offers the quest only with the Dalson Cabinet Key in the bags (note acceptLast):
# the key's sub-steps come first, then the accept and the turn-in; with the key in hand only those two are left
_acceptLast = L.execute('''
local NQ = NoobQuest
local R, F = NQ.Router, NQ.F
local id = 5060
local q = NQ.Q[id]
if not q then return "ok (not this faction)" end
if not R.AcceptLast(id) then return "no acceptLast note" end
local function kinds()
	NQ.char.noteDone = {}
	local out = {}
	for _, st in ipairs(R.QuestStops(id, q, false, false, R.W(q[F.S]))) do out[#out + 1] = st[1] end
	return table.concat(out, ",")
end
local fails = {}
local a = kinds()
if a ~= "obj,obj,obj,accept,turnin" then fails[#fails + 1] = "no key: " .. a end
HAVE[12739] = 1
local b = kinds()
HAVE[12739] = nil
NQ.char.noteDone = {}
if b ~= "accept,turnin" then fails[#fails + 1] = "key in the bags: " .. b end
if not (R.StopRank({ "accept", id }) > R.StopRank({ "obj", id }) and R.StopRank({ "accept", id }) < R.StopRank({ "turnin", id })) then
	fails[#fails + 1] = "accept not ranked between the objectives and the turn-in"
end
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('accept after the objectives (Locked Away):', _acceptLast)
if not _acceptLast.startswith('ok'): sys.exit(1)

# The Pariah's Instructions: the Nameless Prophet's amulet first, then the three Khans in the outer caves, all before
# the Maraudon run; the run step says the other two Khans are inside
_pariah = L.execute('''
local NQ = NoobQuest
local R, F, G = NQ.Router, NQ.F, NQ.Guide
local id = 7067
local q, n = NQ.Q[id], NQ.Notes[id]
if not q then return "ok (not this faction)" end
local fails = {}
if not (n and n.run and n.run:find("Maraudos") and n.run:find("Veng")) then fails[#fails + 1] = "no run text" end
local d = G.Describe({ NQ.STEP.DUNGEON, q[F.DUNGEON], 0, 0, 0, 0, 0, 0, 0, "Maraudon", 135, { id } })
if not d:find("Veng", 1, true) then fails[#fails + 1] = "run step: " .. d end
local savedInc, savedPri, savedLog, savedProg = NQ.db.includeDungeons, NQ.db.prioritizeDungeons, NQ.state.log, NQ.state.progress
NQ.db.includeDungeons, NQ.db.prioritizeDungeons = true, false
NQ.state.log, NQ.state.progress = { [id] = true }, {}
local state = { pos = NQ.state.pos, level = 50, completed = {}, log = { [id] = true }, logDone = {}, logCount = 1 }
local notes, run = {}, nil
-- (only this quest: the test is the order of its steps, not whether the greedy picks Maraudon over other quests)
for i, st in ipairs(R.PlanWindow(state, R.Ladder()[1], nil, { only = { [id] = true } }) or {}) do
	if st[2] == id and st.note then notes[#notes + 1] = st.note .. "@" .. i end
	if st[1] == "dungeon" and st[2] == q[F.DUNGEON] and not run then run = i end
end
local order = table.concat(notes, " ")
local ks = {}
for k, at in order:gmatch("(%d+)@(%d+)") do ks[#ks + 1] = { tonumber(k), tonumber(at) } end
if #ks ~= 4 then fails[#fails + 1] = "sub-steps planned: " .. order end
for j = 2, #ks do if ks[j][1] ~= ks[j - 1][1] + 1 then fails[#fails + 1] = "sub-steps out of order: " .. order end end
if run and ks[#ks] and ks[#ks][2] > run then fails[#fails + 1] = "Khans after the run: " .. order .. " run@" .. run end
NQ.db.includeDungeons, NQ.db.prioritizeDungeons, NQ.state.log, NQ.state.progress = savedInc, savedPri, savedLog, savedProg
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print("pariah's instructions steps:", _pariah)
if not _pariah.startswith('ok'): sys.exit(1)

# "Route hearthstone changes" off: the plan adds no bind step at the inn it keeps returning to, and a guide's bind step
# counts as done (skipped)
_sethearth = L.execute('''
local NQ = NoobQuest
local R, G, STEP = NQ.Router, NQ.Guide, NQ.STEP
local inn
for _, i in ipairs(NQ.W.inns or {}) do
	if i[4]:find(NQ.faction == "Horde" and "H" or "A", 1, true) and i[1] ~= NQ.char.bindInn then inn = i; break end
end
if not inn then return "no own-faction inn" end
local p = { inn[8], inn[9] + 20, inn[10], inn[5], inn[6], inn[7] }
local route = {}
for k = 1, 5 do route[k] = { "obj", k, p, 60 } end
local state = { pos = p, level = 20, completed = {}, log = {}, logDone = {}, logCount = 0 }
local function binds()
	local ok, steps = pcall(R.ToSteps, route, state)
	if not ok then return "ToSteps: " .. tostring(steps) end
	for _, s in ipairs(steps) do if s[1] == STEP.SETHEARTH then return s end end
	return false
end
local saved, fails = NQ.db.setHearth, {}
NQ.db.setHearth = true
local on = binds()
if type(on) == "string" then fails[#fails+1] = on elseif not on then fails[#fails+1] = "on: no bind step" end
NQ.db.setHearth = false
local off = binds()
if type(off) == "string" then fails[#fails+1] = off elseif off then fails[#fails+1] = "off: bind step planned" end
if type(on) == "table" then
	-- a guide route holding the bind step: shown with the setting on, passed over with it off
	local sv = { G.mode, NQ.Route, NQ.char.routeIndex }
	G.mode, NQ.Route, NQ.char.routeIndex = "cached", { on }, 1
	if #G.FullRoute() ~= 0 then fails[#fails+1] = "off: guide bind step still due" end
	NQ.db.setHearth = true
	if #G.FullRoute() ~= 1 then fails[#fails+1] = "on: guide bind step not due" end
	G.mode, NQ.Route, NQ.char.routeIndex = sv[1], sv[2], sv[3]
end
NQ.db.setHearth = saved
return #fails == 0 and ("ok | inn " .. tostring(inn[3])) or table.concat(fails, "; ")
''')
print('set hearth setting:', _sethearth)
if not _sethearth.startswith('ok'): sys.exit(1)

# skips are kept for good on the character: Skip says so in chat and where to undo it; the settings' Skipped quests
# page lists them with why, and an unchecked quest is un-skipped when the page is left (planned in again)
_unskip = L.execute('''
local NQ, STEP = NoobQuest, NoobQuest.STEP
local G, UI = NQ.Guide, NQ.UI
local A, B = 2877, 2878
local lv = NQ.state.level
local function row(t, id) return { t, id, 1446, 50, 50, lv, 1, 0, 0, "", 1 } end
local fails = {}
local said, print0 = {}, NQ.Print
NQ.Print = function(m) said[#said + 1] = m end
local saved = NQ.char.skipped
NQ.char.skipped = { [B] = true }   -- one from before reasons were kept
G.mode = "live"; G.steps = { row(STEP.ACCEPT, A), row(STEP.TURNIN, A), row(STEP.ACCEPT, 2879) }
G.Skip()
if NQ.char.skipped[A] ~= "player" then fails[#fails + 1] = "skip reason " .. tostring(NQ.char.skipped[A]) end
local line = said[#said] or ""
if not (line:find("for good on this character", 1, true) and line:find("Settings > Planning > Skipped quests", 1, true)) then
  fails[#fails + 1] = "chat line: " .. line
end
UI.ShowSettings(); NoobQuestSettings.scripts.OnShow(NoobQuestSettings)
local n = UI.ShowSkipped()
if n ~= 2 then fails[#fails + 1] = n .. " rows listed, want 2" end
local ra
for i = 1, n do local r = UI.SkippedRow(i); if r.qid == A then ra = r end end
if not ra then fails[#fails + 1] = "skipped quest not listed"
else
  if not (ra.info.text or ""):find("you skipped it", 1, true) then fails[#fails + 1] = "why: " .. tostring(ra.info.text) end
  if not ra.box.on then fails[#fails + 1] = "skipped quest shown unchecked" end
  ra.box.scripts.OnClick(ra.box)   -- uncheck: still skipped until the page is left
  if not NQ.char.skipped[A] then fails[#fails + 1] = "un-skipped before leaving the page" end
  ra.box.scripts.OnClick(ra.box); ra.box.scripts.OnClick(ra.box)   -- checked back, then unchecked again
  NoobQuestSettings.scripts.OnHide(NoobQuestSettings)   -- the window closes on the page
  if NQ.char.skipped[A] then fails[#fails + 1] = "still skipped after leaving the page" end
  if not NQ.char.skipped[B] then fails[#fails + 1] = "the checked quest was un-skipped too" end
  if not (said[#said] or ""):find("un-skipped", 1, true) then fails[#fails + 1] = "no un-skip line: " .. tostring(said[#said]) end
  if not NQ.Router.Busy() then fails[#fails + 1] = "no re-plan after un-skipping" end
end
-- Clear all skips: every listed quest unchecked, all un-skipped when the page is left
for _ = 1, 20000 do if not NQ.Router.Busy() then break end runTimers(1) end
NQ.char.skipped[A] = "player"; NQ.char.skipped[2879] = "closed"
UI.ShowSettings(); NoobQuestSettings.scripts.OnShow(NoobQuestSettings)
local m = UI.ShowSkipped()
local clr = UI.SkippedClearButton()
if not (clr and clr.shown) then fails[#fails + 1] = "no Clear all skips button" else
  clr.scripts.OnClick(clr)
  for i = 1, m do if UI.SkippedRow(i).box.on then fails[#fails + 1] = "row " .. i .. " still checked after Clear all" end end
  if not NQ.char.skipped[A] then fails[#fails + 1] = "cleared before leaving the page" end
  NoobQuestSettings.scripts.OnHide(NoobQuestSettings)
  if next(NQ.char.skipped) then fails[#fails + 1] = "skips left after Clear all" end
  UI.ShowSettings(); NoobQuestSettings.scripts.OnShow(NoobQuestSettings)
  if UI.ShowSkipped() ~= 0 or clr.shown then fails[#fails + 1] = "empty page still lists quests or shows Clear all" end
  NoobQuestSettings.scripts.OnHide(NoobQuestSettings)
end
NQ.Print = print0
for _ = 1, 20000 do if not NQ.Router.Busy() then break end runTimers(1) end
NQ.char.skipped = saved
G.ForceReroute()
for _ = 1, 20000 do if not NQ.Router.Busy() then break end runTimers(1) end
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('skipped quests page:', _unskip)
if not _unskip.startswith('ok'): sys.exit(1)

# Escape menu: our button goes under Options/Shop, the buttons below it move down and the menu grows by one row
# per layout (a second layout must not grow it again)
_menu = L.execute('''
local UI = NoobQuest.UI
local fails = {}
local hooks = {}
function hooksecurefunc(t, k, fn) hooks[#hooks+1] = fn end
function HideUIPanel(f) f.shown = false end
BLIZZARD_STORE, GAMEMENU_OPTIONS = "Shop", "Options"
local function btn(text, idx, y)
  local b = CreateFrame("Button"); b.text = text; b.layoutIndex = idx; b:SetPoint("TOP", nil, "TOP", 0, y)
  b.GetText = function(self) return self.text end; b.GetWidth = function() return 200 end; b.GetHeight = function() return 36 end
  return b
end
local pool = { btn("Options", 1, -48), btn("Shop", 2, -84), btn("Macros", 3, -140), btn("Log Out", 4, -196) }
local h = 300
GameMenuFrame = CreateFrame("Frame")
GameMenuFrame.buttonPool = { EnumerateActive = function() local i = 0; return function() i = i + 1; return pool[i] end end }
GameMenuFrame.Layout = function() end
GameMenuFrame.GetHeight = function() return h end
GameMenuFrame.SetHeight = function(_, v) h = v end
UI.AddMenuButton()
local mb = NoobQuestGameMenuButton
if not mb or #hooks ~= 1 then return "button not added" end
hooks[1]()
local p = mb.pt
if not (p and p[2] == pool[2] and p[5] == -12) then fails[#fails+1] = "not anchored under Shop" end
if select(5, pool[3]:GetPoint()) ~= -180 then fails[#fails+1] = "Macros not moved down" end
if select(5, pool[1]:GetPoint()) ~= -48 then fails[#fails+1] = "Options moved" end
if h ~= 340 then fails[#fails+1] = "height " .. h end
pool[3]:SetPoint("TOP", nil, "TOP", 0, -140); pool[4]:SetPoint("TOP", nil, "TOP", 0, -196)   -- the next layout re-anchors
hooks[1]()
if h ~= 340 then fails[#fails+1] = "height grew again: " .. h end
GameMenuFrame.shown = true
mb.scripts.OnClick(mb)
if GameMenuFrame.shown or not NoobQuestSettings:IsShown() then fails[#fails+1] = "click did not open settings" end
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('escape menu button:', _menu)
if not _menu.startswith('ok'): sys.exit(1)

# item tooltips: an item an upcoming route quest uses gets a "NoobQuest: ..." line; a quest past the lookahead or
# completed does not tag it. Checked on the live plan and on the guide route (cached mode).
_tip = L.execute(r'''
local G, F = NoobQuest.Guide, NoobQuest.F
local db = NoobQuest.db
local function tip() local t = {lines = {}}; function t:AddLine(s) self.lines[#self.lines+1] = s end; return t end
local function check(mode)
  local fails, keepMode = {}, G.mode
  G.mode = mode
  -- the first upcoming quest with an item objective, and how many distinct quests come before it
  local first, item, ahead
  local seen, n = {}, 0
  local rows, i = G.steps, 1
  if mode == "cached" then rows, i = NoobQuest.Route, NoobQuest.char.routeIndex or 1 end
  while rows[i] do
    local id, t = rows[i][2], rows[i][1]
    if (t == 1 or t == 2 or t == 3 or t == 8) and NoobQuest.Q[id] and not seen[id] and not NoobQuest.state.completed[id]
      and not NoobQuest.char.skipped[id] then
      seen[id] = true; n = n + 1
      local its = NoobQuest.Q[id][F.ITEMS]
      if type(its) == "table" and its[1][3] == 1 then first, item, ahead = id, its[1][1], n; break end
    end
    i = i + 1
  end
  if not first then G.mode = keepMode; return nil end
  local t = tip(); NoobQuest.UI.TagItem(t, item)
  local name = NoobQuest.Q[first][F.NAME]
  local hit = false
  for _, l in ipairs(t.lines) do if l:find("Collect 0/", 1, true) and l:find(name, 1, true) then hit = true end end
  if not hit then fails[#fails+1] = mode .. ": no tag for item " .. item .. ": " .. tostring(t.lines[1]) end
  local keep = db.lookahead
  db.lookahead = ahead - 1
  t = tip(); NoobQuest.UI.TagItem(t, item)
  for _, l in ipairs(t.lines) do if l:find(name, 1, true) then fails[#fails+1] = mode .. ": tagged past the lookahead" end end
  db.lookahead = keep
  NoobQuest.state.completed[first] = true
  t = tip(); NoobQuest.UI.TagItem(t, item)
  for _, l in ipairs(t.lines) do if l:find(name, 1, true) then fails[#fails+1] = mode .. ": completed quest still tags it" end end
  NoobQuest.state.completed[first] = nil
  db.itemTooltips = false
  t = tip(); NoobQuest.UI.TagItem(t, item)
  if #t.lines > 0 then fails[#fails+1] = mode .. ": tagged with the setting off" end
  db.itemTooltips = true
  t = tip(); NoobQuest.UI.TagItem(t, 1)
  if #t.lines > 0 then fails[#fails+1] = mode .. ": unrelated item tagged" end
  G.mode = keepMode
  if #fails > 0 then return table.concat(fails, "; ") end
  return "ok", mode .. ": " .. name .. " (item " .. item .. ", quest " .. ahead .. " ahead)"
end
local out, checked = {}, 0
for _, mode in ipairs({"live", "cached"}) do
  if mode == "live" or #NoobQuest.Route > 0 then
    local r, what = check(mode)
    if r and r ~= "ok" then return r end
    if r then checked = checked + 1; out[#out+1] = what end
  end
end
if checked == 0 then return "no upcoming quest with an item objective" end
return "ok | " .. table.concat(out, " | ")
''')
print('item tooltips:', _tip)
if not str(_tip).startswith('ok'): sys.exit(1)

# Bag glow: a slot holding an item an upcoming quest uses glows, an unrelated item or an empty slot does not, and the
# setting switches it off (and back on) through the repaint the window update runs.
_glow = L.execute(r'''
local UI, G, F, db = NoobQuest.UI, NoobQuest.Guide, NoobQuest.F, NoobQuest.db
local item
for _, row in ipairs(G.steps) do
  local q = NoobQuest.Q[row[2]]
  if q and type(q[F.ITEMS]) == "table" and #G.ItemUses(q[F.ITEMS][1][1]) > 0 then item = q[F.ITEMS][1][1]; break end
end
if not item then return "no upcoming quest item" end
local hit, other, empty = CreateFrame("Frame"), CreateFrame("Frame"), CreateFrame("Frame")
local function glow(h) local k = rawget(h, "kids"); return k and k[1] end
local cf = CreateFrame
CreateFrame = function(t, n, parent) local f = cf(t, n, parent); if parent then local k = rawget(parent, "kids") or {}; rawset(parent, "kids", k); k[#k+1] = f end; return f end
UI.PaintBagGlow(hit, item); UI.PaintBagGlow(other, 1); UI.PaintBagGlow(empty, nil)
CreateFrame = cf
local g = glow(hit)
if not (g and g:IsShown()) then return "needed item does not glow" end
if glow(other) or glow(empty) then return "unrelated item or empty slot glows" end
db.bagGlow = false; UI.CheckBagGlow()
if g:IsShown() then return "still glows with the setting off" end
db.bagGlow = true; UI.CheckBagGlow()
if not g:IsShown() then return "no glow after switching it back on" end
return "ok | item " .. item
''')
print('bag glow:', _glow)
if not str(_glow).startswith('ok'): sys.exit(1)

# Full Route window: every upcoming step of the route, starting with the overlay's current step
_route = L.execute('''
local UI, G = NoobQuest.UI, NoobQuest.Guide
local n, liveMin, liveDings = UI.ToggleRoute()
local fails = {}
if not (NoobQuestRoute and NoobQuestRoute:IsShown()) then fails[#fails+1] = "window not shown" end
if not n or n < #G.steps - 5 then fails[#fails+1] = "only " .. tostring(n) .. " of " .. #G.steps .. " steps listed" end
if #G.FullRoute() < #G.steps then fails[#fails+1] = "full route shorter than the overlay's steps" end
local mode = G.mode
G.mode = "cached"   -- following the guide: the rest of the precomputed route, far more than the overlay holds
local cached, cachedMin, cachedDings = UI.UpdateRoute(true)
if #NoobQuest.Route > 0 and (not cached or cached < 50) then fails[#fails+1] = "guide route: only " .. tostring(cached) .. " steps" end
-- time left comes from the routes' own timelines: the planner's for a live plan, the guide builder's for the guide
if not liveMin or liveMin <= 0 then fails[#fails+1] = "live plan: no time left (" .. tostring(liveMin) .. ")" end
-- level-up markers: the live plan's projected levels, the guide's simulated ones (the guide runs to 60)
if not liveDings or liveDings < 1 then fails[#fails+1] = "live plan: no level-up markers" end
local lastLv = 0
for _, s in ipairs(G.steps) do if s[24] and s[24] < lastLv - 1e-6 then fails[#fails+1] = "projected level goes down" break end; lastLv = s[24] or lastLv end
if #NoobQuest.Route > 0 and (not cachedDings or cachedDings < 50) then fails[#fails+1] = "guide route: " .. tostring(cachedDings) .. " level-ups" end
local R, ri = NoobQuest.Route, NoobQuest.char.routeIndex or 1
G.mode = "cached"
local full = G.FullRoute()
G.mode = mode
local last = full[#full]
local want = last and last[23] and (last[23] - (ri > 1 and R[ri - 1][23] or 0))
if want and not (cachedMin and math.abs(cachedMin - want) < 1) then
  fails[#fails+1] = "guide route: " .. tostring(cachedMin) .. " min left, want " .. tostring(want)
end
-- virtual list: a few dozen row frames however long the route; scrolling puts them on the lines in view
local frames, lines, shown = UI.RouteRows()
if frames > 40 or shown > frames then fails[#fails+1] = "virtual list: " .. frames .. " row frames for " .. lines .. " lines" end
local _, _, shownMid, first, top = UI.RouteRows(20000)
if not (first and first > 100 and top <= 20000 and shownMid > 10) then fails[#fails+1] = "scrolling: first line " .. tostring(first) .. " at " .. tostring(top) end
if UI.RouteRows() > 40 then fails[#fails+1] = "scrolling created more row frames" end
UI.RouteRows(0)
-- search: matching steps keep their route numbers, under their zone headings, no level-up markers
G.mode = "cached"; UI.UpdateRoute(true)
local all = UI.RouteSearch("")
local nAll, pick = 0, nil
for _, it in ipairs(all) do if it.kind == "step" then nAll = nAll + 1; if nAll == 40 then pick = it end end end
if pick and pick.zone then
  local z = UI.RouteSearch(pick.zone:upper())   -- a zone's name finds its steps (case ignored)
  local steps, lastNum, lastTop, sawHead = 0, 0, -1, false
  for _, it in ipairs(z) do
    if it.kind == "ding" then fails[#fails+1] = "search shows level-up markers" break end
    if it.top <= lastTop then fails[#fails+1] = "search lines out of place" break end
    lastTop = it.top
    if it.kind == "zone" then sawHead = true
    elseif it.kind == "step" then
      steps = steps + 1
      if not sawHead then fails[#fails+1] = "search: step without its zone heading" break end
      if it.num <= lastNum then fails[#fails+1] = "search: step numbers not the route's" break end
      lastNum = it.num
    end
  end
  if steps == 0 or steps >= nAll then fails[#fails+1] = "zone search: " .. steps .. " of " .. nAll .. " steps" end
  local frag = G.Plain(pick.text):sub(1, 14)
  local found = false
  for _, it in ipairs(UI.RouteSearch(frag)) do if it.num == pick.num and it.kind == "step" then found = true end end
  if not found then fails[#fails+1] = "search for '" .. frag .. "' missed step " .. pick.num end
  local none = UI.RouteSearch("zzqqxxnothing")
  local _, _, shownNone = UI.RouteRows()
  if #none ~= 0 or shownNone ~= 0 then fails[#fails+1] = "nonsense search shows " .. #none .. " lines" end
  if #UI.RouteSearch("w") ~= #all then fails[#fails+1] = "one-letter search filtered the list" end
  UI.RouteSearch(frag); UI.UpdateRoute(true)   -- a rebuild keeps the search on
  local kept = 0
  for _, it in ipairs(UI.RouteSearch(frag)) do if it.kind == "step" then kept = kept + 1 end end
  if kept == 0 or kept >= nAll then fails[#fails+1] = "search lost on rebuild" end
  UI.RouteSearch("")
  if #UI.RouteSearch("") ~= #all then fails[#fails+1] = "clearing the search did not restore the list" end
elseif #NoobQuest.Route > 0 then fails[#fails+1] = "search: no 40th step with a zone" end
-- quest chains: the chain mark follows the quest's name in chained steps (a link the search ignores); its window
-- lists the whole chain in order (each quest after what it needs), the quest it was opened from current and in view
G.mode = "cached"; UI.UpdateRoute(true)
local marked, chainId = 0, nil
for _, it in ipairs(UI.RouteSearch("")) do
  if it.kind == "step" and it.text:find("|Hnqchain:", 1, true) then
    marked = marked + 1
    if G.Plain(it.text):find("|", 1, true) then fails[#fails+1] = "chain mark left in the search text" break end
    if not chainId and marked >= 5 then chainId = tonumber(it.text:match("|Hnqchain:(%d+)")) end
  end
end
if #NoobQuest.Route > 0 and marked < 20 then fails[#fails+1] = "only " .. marked .. " chained steps marked" end
if chainId then
  local ids, cur = UI.ShowChain(chainId)
  if not (NoobQuestChain and NoobQuestChain:IsShown()) then fails[#fails+1] = "chain window not shown" end
  if not ids or #ids < 2 or ids[cur] ~= chainId then fails[#fails+1] = "chain window: quest " .. chainId .. " not current" end
  local at = {}
  for k, id in ipairs(ids or {}) do at[id] = k end
  for k, id in ipairs(ids or {}) do
    for _, p in ipairs(NoobQuest.Chains[id][5]) do
      if at[p] and at[p] > k then fails[#fails+1] = "chain order: " .. id .. " before its prerequisite " .. p end
    end
  end
  -- every quest that needs the chain's quests is in it (the chain runs on past the route)
  for q, c in pairs(NoobQuest.Chains) do
    for _, p in ipairs(c[5]) do
      if at[p] and not at[q] and (c[3] == 0 or NoobQuest.HasBit(c[3], NoobQuest.RACE_BITS[NoobQuest.race])) and (c[4] == 0 or NoobQuest.HasBit(c[4], NoobQuest.CLASS_BITS[NoobQuest.class])) then
        fails[#fails+1] = "chain of " .. chainId .. " misses " .. q break
      end
    end
  end
  -- Escape: while the chain window is open it alone is in UISpecialFrames (one press closes just it); once it
  -- hides, the full route window is back in the list for the next press
  local function listed(name) for _, n in ipairs(UISpecialFrames) do if n == name then return true end end return false end
  NoobQuestChain.scripts.OnShow(NoobQuestChain)   -- (the stub's Show does not run it)
  if not listed("NoobQuestChain") or listed("NoobQuestRoute") then fails[#fails+1] = "Escape with the chain window open would close the full route too" end
  NoobQuestChain:Hide(); if NoobQuestChain.scripts.OnHide then NoobQuestChain.scripts.OnHide(NoobQuestChain) end
  runTimers(1)
  if not listed("NoobQuestRoute") then fails[#fails+1] = "full route not closed by Escape after the chain window" end
  chainSummary = #ids .. "-quest chain of " .. chainId
elseif #NoobQuest.Route > 0 then fails[#fails+1] = "no chained step to open" end
G.mode = mode
UI.ToggleRoute()
if NoobQuestRoute:IsShown() then fails[#fails+1] = "toggle did not hide it" end
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. " | " .. tostring(chainSummary) .. ", " .. tostring(n) .. " steps live (" .. string.format("%.0f", liveMin or -1) .. " min, " .. tostring(liveDings) .. " level-ups), " .. tostring(cached) .. " on the guide route (" .. string.format("%.0f", cachedMin or -1) .. " min, " .. tostring(cachedDings) .. " level-ups)"
''')
print('full route window:', _route)
if not _route.startswith('ok'): sys.exit(1)

# level drift: the live plan re-plans only when the real level leaves the plan's projection by over a level for a
# few seconds (a turn-in's XP lands after its step drops), in the background: the steps stay, one line on top says why
_drift = L.execute('''
local G, R, UI = NoobQuest.Guide, NoobQuest.Router, NoobQuest.UI
local fails = {}
G.mode = "live"; NoobQuest.db.hidden = false
local w = 0
while R.Busy() and w < 20000 do runTimers(1); w = w + 1 end   -- (an earlier test's re-plan may still be running)
if not G.steps[1] then return "no live steps" end
local lv = NoobQuest.state.level
NoobQuest.state.level = lv + 3
G.Refresh()
if R.Busy() then fails[#fails+1] = "re-planned on a drift that had not lasted" end
advance(5); G.Refresh()
if not R.Busy() then fails[#fails+1] = "no re-plan after a lasting drift" end
if not G.steps[1] then fails[#fails+1] = "steps wiped during the re-plan" end
local top = rawget(NoobQuestStepButton1.rest, "text") or ""
if not top:find("drifted") then fails[#fails+1] = "top line: " .. top end
local v2 = rawget(NoobQuestStepButton2.verb, "text") or ""
if not v2:find("^> ") then fails[#fails+1] = "current step not marked below the banner: " .. v2 end
local n = 0
while R.Busy() and n < 20000 do runTimers(1); n = n + 1 end
if G.replanWhy then fails[#fails+1] = "reason kept after the re-plan" end
if (rawget(NoobQuestStepButton1.rest, "text") or ""):find("drifted") then fails[#fails+1] = "banner kept after the re-plan" end
G.Refresh()
if R.Busy() then fails[#fails+1] = "re-planned again right after a fresh plan" end
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('level drift re-plan:', _drift)
if _drift != 'ok': sys.exit(1)

# a stop further on that is already done (the plan after abandoning re-accepted a quest still in the log) must not move
# the drift baseline ahead: it set the expected level to that stop's projection and re-planned forever (level 29.8,
# "drifted from the plan (31.1)" with a quest log limit of 20)
_driftAhead = L.execute('''
local NQ, STEP = NoobQuest, NoobQuest.STEP
local G, R = NQ.Guide, NQ.Router
local F, FLAG = NQ.F, NQ.FLAG
local pick = {}
for id, q in pairs(NQ.Q) do
	if #pick < 2 and not R.DungeonOf(q) and not NQ.state.log[id] and not NQ.state.completed[id] and not NQ.DungeonChain[id] then pick[#pick + 1] = id end
end
local A, B = pick[1], pick[2]
local lv = NQ.state.level
local function row(t, id, at) local r = { t, id, 1446, 50, 50, lv, 1, 0, 0, "", 1 }; r[24] = at; return r end
P.log[B] = "accepted"; NQ.RefreshLog(B)
local fails = {}
G.mode = "live"; G.planLevel = lv; G.driftSince = nil
G.steps = { row(STEP.ACCEPT, A, lv + 0.1), row(STEP.TURNIN, A, lv + 0.3), row(STEP.ACCEPT, B, lv + 1.5), row(STEP.TURNIN, B, lv + 1.8) }
G.Refresh(); advance(5); G.Refresh()
if math.abs((G.planLevel or 0) - lv) > 1e-6 then fails[#fails + 1] = "baseline moved to " .. tostring(G.planLevel) end
if R.Busy() or G.replanWhy then fails[#fails + 1] = "re-planned: " .. tostring(G.replanWhy) end
-- done in order: the baseline does follow
P.log[A] = "accepted"; NQ.RefreshLog(A); G.Refresh()
if math.abs((G.planLevel or 0) - (lv + 0.1)) > 1e-6 then fails[#fails + 1] = "baseline not moved by the first stop: " .. tostring(G.planLevel) end
P.log[A] = nil; P.log[B] = nil; NQ.RefreshLog()
while R.Busy() do runTimers(1) end
G.ForceReroute()
for _ = 1, 20000 do if not R.Busy() then break end runTimers(1) end
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('drift baseline ignores done stops further on:', _driftAhead)
if _driftAhead != 'ok': sys.exit(1)

# Re-route while a plan is under way: that plan is dropped (it never becomes the route) and a fresh one starts with the
# settings as they are now; any other re-plan leaves a plan under way alone
_rerouteBusy = L.execute('''
local NQ = NoobQuest
local G, R = NQ.Guide, NQ.Router
local fails = {}
local function finish() for _ = 1, 200000 do if not R.Busy() then return end runTimers(1) end fails[#fails + 1] = "never finished" end
finish()
local plan0, print0, slice0, look0 = R.Plan, NQ.Print, R.SLICE_MS, NQ.db.lookahead
local started, ended, routes = {}, {}, 0
R.Plan = function(st)
  started[#started + 1] = NQ.db.lookahead
  local n = #started
  local steps, li = plan0(st)
  ended[#ended + 1] = n
  return steps, li
end
NQ.Print = function(m) if tostring(m):find("^Route: ") then routes = routes + 1 end end
R.SLICE_MS = -1   -- yield at every check, so a plan takes many slices
NQ.db.lookahead = 20
G.ForceReroute(); runTimers(3)
if not R.Busy() or #started ~= 1 then fails[#fails + 1] = "first plan not under way" end
G.Replan(); G.ForceReroute(true); runTimers(1)
if #started ~= 1 then fails[#fails + 1] = "another re-plan restarted it" end
NQ.db.lookahead = 10
R.nowPlan, R.riderRoute = true, {}
G.ForceReroute()
if R.nowPlan or R.riderRoute then fails[#fails + 1] = "state of the dropped plan left" end
if not R.Busy() then fails[#fails + 1] = "no fresh plan" end
R.SLICE_MS = slice0
finish()
if #started ~= 2 or started[2] ~= 10 then fails[#fails + 1] = "plans started: " .. table.concat(started, ",") end
if #ended ~= 1 or ended[1] ~= 2 then fails[#fails + 1] = "plans finished: " .. table.concat(ended, ",") end
if routes ~= 1 then fails[#fails + 1] = routes .. " routes shown" end
if #G.steps == 0 then fails[#fails + 1] = "no steps" end
-- a looted quest item being slotted in when Re-route is pressed is not marked as tried
local dropped = 0
R.Run({}, function() fails[#fails + 1] = "done called after a cancel" end, function() coroutine.yield() end, function() dropped = dropped + 1 end)
runTimers(1); R.Cancel(); runTimers(2); R.Cancel()
if dropped ~= 1 or R.Busy() then fails[#fails + 1] = "cancelled called " .. dropped .. " times" end
R.Plan, NQ.Print, NQ.db.lookahead = plan0, print0, look0
G.ForceReroute(); finish()
return #fails == 0 and "ok" or table.concat(fails, "; ")
''')
print('re-route drops the plan under way:', _rerouteBusy)
if _rerouteBusy != 'ok': sys.exit(1)

# go steps (cave waypoints) on a live plan: Skip on one keeps it reached however far away you are (it came back and
# the whole route was re-planned the moment you were far from the cave); a waypoint forgotten after walking away puts
# its go steps back in front of what they lead to, without a re-plan; one no quest ahead uses is just forgotten
_go = L.execute('''
local NQ = NoobQuest
local G, R, S = NQ.Guide, NQ.Router, NQ.STEP
local fails = {}
local id, via, other
for qid, n in pairs(NQ.Notes) do
  if n.viaAccept and #n.viaAccept >= 1 and NQ.Q[qid] and not NQ.state.completed[qid] and not NQ.state.log[qid] then
    if not id then id, via = qid, n.viaAccept elseif not other and n.viaAccept[1] ~= via[1] then other = qid end
  end
end
if not (id and other) then return "no quests with giver waypoints to check" end
local saved = { steps = G.steps, mode = G.mode, pos = NQ.state.pos }
local seen, key = R.ViaSeen(), R.ViaKey
local function goRows()
  local t = {}
  for k = 1, #via do local w = via[k]; t[#t+1] = { S.GO, id, w[2], w[3], w[4], NQ.state.level, w[5], w[6], w[7], w[1], 0, k, "accept" } end
  return t
end
local acc = { S.ACCEPT, id, via[1][2], via[1][3], via[1][4], NQ.state.level, via[1][5], via[1][6], via[1][7], "", 0 }
local tin = { S.TURNIN, id, via[1][2], via[1][3], via[1][4], NQ.state.level, via[1][5], via[1][6], via[1][7], "", 0 }
local function reset()
  for k in pairs(seen) do seen[k] = nil end
  NQ.char.goPinned = {}
  local t = goRows(); t[#t+1] = acc; t[#t+1] = tin
  G.mode = "live"; G.steps = t
end
NQ.state.pos = { via[1][5], via[1][6] + 5000, via[1][7] + 5000 }   -- far from every waypoint
local function count(t, sid, k)
  local n = 0
  for _, s in ipairs(G.steps) do if s[1] == t and s[2] == sid and (not k or s[12] == k) then n = n + 1 end end
  return n
end
-- 1. Skip on the first go step, far from the cave
reset()
G.Skip()
if R.Busy() then fails[#fails+1] = "skip on a go step re-planned the route" end
if count(S.GO, id, 1) > 0 then fails[#fails+1] = "skipped go step came back" end
if count(S.ACCEPT, id) ~= 1 then fails[#fails+1] = "the quest's accept left the plan" end
if NQ.char.skipped[id] then fails[#fails+1] = "skip on a go step skipped the quest" end
G.Refresh(); G.Refresh()
if not seen[key(via[1])] then fails[#fails+1] = "skipped waypoint forgotten when far away" end
if count(S.GO, id, 1) > 0 or R.Busy() then fails[#fails+1] = "skipped go step back after a refresh" end
-- 2. a waypoint reached by walking, then walked away from: its go step comes back in front of the accept, no re-plan
reset()
table.remove(G.steps, 1)
R.ViaMark(id, 1, "accept")
G.Refresh()
if R.Busy() then fails[#fails+1] = "a forgotten waypoint re-planned the route" end
if seen[key(via[1])] then fails[#fails+1] = "walked-away waypoint not forgotten" end
local acc0, accAt = 0, nil
for i, s in ipairs(G.steps) do
  if s[1] == S.GO and s[2] == id and s[13] == "accept" then acc0 = acc0 + 1 end
  if s[1] == S.ACCEPT and s[2] == id then accAt = i end
end
if acc0 ~= #via then fails[#fails+1] = "giver go steps doubled or missing: " .. acc0 end
if not (G.steps[1][1] == S.GO and G.steps[1][2] == id and G.steps[1][12] == 1 and G.steps[1][13] == "accept")
  or accAt ~= #via + 1 then
  local d = {} for _, s in ipairs(G.steps) do d[#d+1] = s[1] .. ":" .. s[2] .. ":" .. tostring(s[12]) .. ":" .. tostring(s[13]) end
  fails[#fails+1] = "go steps not put back in front of the accept (" .. table.concat(d, " ") .. ")"
end
-- 3. a forgotten waypoint of a quest not in the plan: nothing changes
reset()
R.ViaMark(other, 1, "accept")
local n0 = #G.steps
G.Refresh()
if R.Busy() then fails[#fails+1] = "another quest's waypoint re-planned the route" end
if #G.steps ~= n0 then fails[#fails+1] = "steps changed for a quest not in the plan" end
-- 4. a pin ends once its quest is completed
reset()
G.ViaPin(id, 1, "accept"); R.ViaMark(id, 1, "accept")
NQ.state.completed[id] = true
G.Refresh()
NQ.state.completed[id] = nil
if seen[key(via[1])] then fails[#fails+1] = "pin kept after the quest was completed" end
local n = 0
while R.Busy() and n < 20000 do runTimers(1); n = n + 1 end
for k in pairs(seen) do seen[k] = nil end
NQ.char.goPinned = {}
G.steps, G.mode, NQ.state.pos = saved.steps, saved.mode, saved.pos
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. " | quest " .. id .. ", " .. #via .. " waypoints"
''')
print('go steps (skip, walk away):', _go)
if not _go.startswith('ok'): sys.exit(1)

# a looted item that starts a quest: slotted into the plan being followed where it pays (no full re-plan, the steps stay
# on screen meanwhile), left out when it does not pay; a quest already ahead on the guide route needs nothing
_slot = L.execute('''
local G, R, Q, F, S = NoobQuest.Guide, NoobQuest.Router, NoobQuest.Q, NoobQuest.F, NoobQuest.STEP
local fails, got = {}, {}
local st = NoobQuest.state
local function inSteps(id) for _, s in ipairs(G.steps) do if s[2] == id and s[1] == S.ACCEPT then return true end end end
-- the guide route has it ahead: nothing to do
local mode, ri = G.mode, NoobQuestCharDB.routeIndex
G.mode = "cached"
for k = (NoobQuestCharDB.routeIndex or 1), #NoobQuest.Route do
  local r = NoobQuest.Route[k]
  local q = Q[r[2]]
  if r[1] == S.ACCEPT and q and (q[F.SITEM] or 0) > 0 and not st.completed[r[2]] then
    HAVE[q[F.SITEM]] = 1
    G.CheckStartItems()
    if R.Busy() then fails[#fails+1] = "worked on " .. q[F.NAME] .. ", already ahead on the guide" end
    HAVE[q[F.SITEM]] = nil
    got[#got+1] = "guide has " .. q[F.NAME]
    break
  end
end
G.mode = mode
-- live plan: item-started quests for this character up to a few levels above it, nearest level first
local cands = {}
for id, q in pairs(Q) do
  if (q[F.SITEM] or 0) > 0 and not st.completed[id] and not st.log[id] and (q[F.RL] or 1) <= st.level + 4 then
    HAVE[q[F.SITEM]] = 1
    if R.Usable(q) and not inSteps(id) then cands[#cands+1] = id end
    HAVE[q[F.SITEM]] = nil
  end
end
table.sort(cands, function(a, b) return (Q[a][F.RL] or 1) < (Q[b][F.RL] or 1) end)
local slotted, declined = 0, 0
for k = 1, math.min(#cands, 6) do
  local id = cands[k]
  local q = Q[id]
  local before = #G.steps
  -- (each quest's place in the plan: slot-in re-plans only the first db.lookahead quests, so the plan's last ones
  -- falling off its end when it grows is its horizon, not a quest pushed out)
  local had, order, nq = {}, {}, 0
  for _, s in ipairs(G.steps) do
    if (s[1] == S.ACCEPT or s[1] == S.TURNIN or s[1] == S.OBJ) and not order[s[2]] then nq = nq + 1; order[s[2]] = nq end
    if s[1] == S.ACCEPT or s[1] == S.TURNIN then had[s[2]] = true end
  end
  local cap = NoobQuest.db.lookahead or 200
  HAVE[q[F.SITEM]] = 1
  G.CheckStartItems()
  if not R.Busy() then fails[#fails+1] = q[F.NAME] .. ": nothing tried"; HAVE[q[F.SITEM]] = nil; break end
  local n, wiped = 0, false
  while R.Busy() and n < 20000 do
    if not G.steps[1] then wiped = true end
    runTimers(1); n = n + 1
  end
  if wiped then fails[#fails+1] = q[F.NAME] .. ": steps wiped while slotting in" end
  if inSteps(id) then slotted = slotted + 1; got[#got+1] = q[F.NAME] .. " slotted in (" .. before .. " -> " .. #G.steps .. " steps)"
  elseif NoobQuestCharDB.slotTried and NoobQuestCharDB.slotTried[id] then declined = declined + 1; got[#got+1] = q[F.NAME] .. " declined"
  else fails[#fails+1] = q[F.NAME] .. ": neither slotted in nor declined" end
  if G.mode ~= "live" then fails[#fails+1] = "left the live plan" end
  local now = {}
  for _, s in ipairs(G.steps) do now[s[2]] = true end
  for qid in pairs(had) do
    if not now[qid] then
      if order[qid] < cap then fails[#fails+1] = q[F.NAME] .. " pushed " .. Q[qid][F.NAME] .. " out of the plan (quest " .. order[qid] .. " of " .. nq .. ")"
      else got[#got+1] = Q[qid][F.NAME] .. " fell off the plan's end (quest " .. order[qid] .. " of " .. nq .. ")" end
    end
  end
end
for k = 1, math.min(#cands, 6) do HAVE[Q[cands[k]][F.SITEM]] = nil end
-- on the guide route: slotted in means a live plan from the guide's next stretch with the quest; else the guide stays
local function guideHas(id)
  for k = (NoobQuestCharDB.routeIndex or 1), #NoobQuest.Route do if NoobQuest.Route[k][2] == id then return true end end
end
for k = 7, #cands do
  local id = cands[k]
  local q = Q[id]
  if not guideHas(id) then
    local ri0 = NoobQuestCharDB.routeIndex
    for r = 1, #NoobQuest.Route do if (NoobQuest.Route[r][6] or 0) >= st.level then NoobQuestCharDB.routeIndex = r; break end end
    G.mode = "cached"; G.Refresh()
    if G.mode ~= "cached" then got[#got+1] = "guide route does not fit this state (level " .. st.level .. ")"; NoobQuestCharDB.routeIndex = ri0
    else
      HAVE[q[F.SITEM]] = 1
      G.CheckStartItems()
      if not R.Busy() then fails[#fails+1] = "guide: nothing tried for " .. q[F.NAME] end
      local n = 0
      while R.Busy() and n < 20000 do
        if not G.steps[1] then fails[#fails+1] = "guide: steps wiped"; break end
        runTimers(1); n = n + 1
      end
      while R.Busy() and n < 20000 do runTimers(1); n = n + 1 end
      if inSteps(id) then
        if G.mode ~= "live" then fails[#fails+1] = "guide: slotted in but not on a live plan" end
        got[#got+1] = "guide: " .. q[F.NAME] .. " slotted in, live plan of " .. #G.steps .. " steps"
      elseif NoobQuestCharDB.slotTried[id] then
        if G.mode ~= "cached" then fails[#fails+1] = "guide: declined but left the guide" end
        got[#got+1] = "guide: " .. q[F.NAME] .. " declined, still on the guide"
      else fails[#fails+1] = "guide: " .. q[F.NAME] .. " neither slotted in nor declined" end
      HAVE[q[F.SITEM]] = nil
      NoobQuestCharDB.routeIndex = ri0
    end
    break
  end
end
G.mode = "live"
if #cands == 0 then got[#got+1] = "no item-started quest near this level" end
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. " | " .. table.concat(got, "; ")
''')
# the "does not offer" safety net: the verdict waits for a recheck, so the gossip list that comes back right after an accept
# (before the quest log has it) never closes the quest; a quest really missing is left out, the message naming the ids
_offer = L.execute('''
local NQ, G, STEP, F = NoobQuest, NoobQuest.Guide, NoobQuest.STEP, NoobQuest.F
local id, q
for k, v in pairs(NQ.Q) do
  if v[F.SNAME] and not NQ.state.log[k] and not NQ.state.completed[k] and not NQ.char.skipped[k]
    and (v[F.RL] or 1) <= math.floor(NQ.state.level) then id, q = k, v; break end
end
if not id then return "ok | no quest to try" end
local fails, said, replans = {}, {}, 0
local print0, steps0, replan0, refresh0, mode0 = NQ.Print, G.steps, G.Replan, G.Refresh, G.mode
NQ.Print = function(m) said[#said + 1] = m end
G.Replan = function() replans = replans + 1 end; G.Refresh = G.Replan
G.mode = "live"
local offered = {}
UnitName = function() return q[F.SNAME] end
C_GossipInfo = {GetAvailableQuests = function() local t = {} for _, v in ipairs(offered) do t[#t + 1] = {questID = v} end return t end,
  GetActiveQuests = function() return {} end}
-- 1: accepted, the list comes back without it, the log catches up before the recheck
G.steps = {{STEP.ACCEPT, id}}
fire("GOSSIP_SHOW")
P.log[id] = "accepted"; NQ.state.log[id] = true
runTimers(1)
if NQ.char.skipped[id] then fails[#fails + 1] = "closed a quest accepted before the recheck" end
P.log[id] = nil; NQ.state.log[id] = nil
-- 2: really not offered: left out after the recheck, the message names the expected and offered ids
G.steps = {{STEP.ACCEPT, id}}; offered = {991, 1030}
fire("GOSSIP_SHOW")
if NQ.char.skipped[id] then fails[#fails + 1] = "closed before the recheck" end
fire("GOSSIP_SHOW")   -- a second list before the recheck schedules nothing more
runTimers(1)
if NQ.char.skipped[id] ~= "closed" then fails[#fails + 1] = "not left out after the recheck" end
local n = 0
for _, m in ipairs(said) do if m:find("does not offer", 1, true) then n = n + 1 end end
if n ~= 1 then fails[#fails + 1] = n .. " not-offered messages" end
if replans == 0 then fails[#fails + 1] = "no re-plan" end
local msg = said[#said] or ""
if not msg:find("expected " .. id .. ", NPC offered 991, 1030", 1, true) then fails[#fails + 1] = "message: " .. msg end
NQ.char.skipped[id] = nil
NQ.Print, G.steps, G.Replan, G.Refresh, G.mode = print0, steps0, replan0, refresh0, mode0
UnitName, C_GossipInfo = nil, nil
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. " | quest " .. id
''')
print('not-offered safety net:', _offer)
if not _offer.startswith('ok'): sys.exit(1)

# an item two quests in the log want (Chunk of Boar Meat: Pie for Billy 86 and Stocking Jetsteam 317, 4 each): the
# client counts the whole stack for both, so 4 in the bags must not finish both - the first in turn-in order takes its
# 4, the other needs 8 - and the step text asks for the whole amount
_shared = L.execute('''
local R, NQ, F, STEP, G = NoobQuest.Router, NoobQuest, NoobQuest.F, NoobQuest.STEP, NoobQuest.Guide
local fails = {}
local a, b, item = 86, 317, 769
local qa, qb = NQ.Q[a], NQ.Q[b]
if not (qa and qb) then return "ok | skipped (not this faction)" end
local name = "Chunk of Boar Meat"
local was = { NQ.state.log, NQ.state.logDone, NQ.state.progress, G.steps, P.log[a], P.log[b], P.prog[a], P.prog[b] }
local function prog(have) return { { text = name .. ": " .. math.min(have, 4) .. "/4", numFulfilled = math.min(have, 4), numRequired = 4, finished = have >= 4 } } end
local function setBags(n)
  HAVE[item] = n
  P.prog[a], P.prog[b] = prog(n), prog(n)
  P.log[a] = n >= 4 and "done" or "accepted"; P.log[b] = P.log[a]
  NQ.RefreshLog()
end
G.steps = { { STEP.TURNIN, b, 1, 50, 50, 1, 0, 0, 0, "", 0 }, { STEP.TURNIN, a, 1, 50, 50, 1, 0, 0, 0, "", 0 } }
setBags(4)
-- b turns in first: its 4 are its own; a needs 8
if R.ItemNeed(b, item, 4) ~= 4 or R.ItemNeed(a, item, 4) ~= 8 then fails[#fails+1] = "need " .. R.ItemNeed(b, item, 4) .. "/" .. R.ItemNeed(a, item, 4) end
if not NQ.state.logDone[b] then fails[#fails+1] = "first quest not complete with its 4" end
if NQ.state.logDone[a] then fails[#fails+1] = "second quest complete on the first's 4" end
local objA = { STEP.OBJ, a, 1, 50, 50, 1, 0, 0, 0, "", 0, 0, 0, "", name }
local objB = { STEP.OBJ, b, 1, 50, 50, 1, 0, 0, 0, "", 0, 0, 0, "", name }
if G.Satisfied(objA) then fails[#fails+1] = "second quest's collect step done on 4" end
if not G.Satisfied(objB) then fails[#fails+1] = "first quest's collect step not done on 4" end
local d = G.Plain(G.Describe(objA))
if not d:find("4/8", 1, true) then fails[#fails+1] = "step text: " .. d end
local stops = R.QuestStops(a, qa, true, false, R.W(qa[F.S]))
local farm = false
for _, st in ipairs(stops) do if st[1] == "obj" and st[5] and (st[5][12] or ""):lower() == name:lower() then farm = true end end
if not farm then fails[#fails+1] = "no collect stop for the second quest" end
setBags(8)
if not (NQ.state.logDone[a] and NQ.state.logDone[b]) then fails[#fails+1] = "both not complete with 8" end
if not G.Satisfied(objA) then fails[#fails+1] = "second quest's collect step not done on 8" end
-- only one quest in the log: its own count, as before
P.log[b] = nil; HAVE[item] = 4; P.prog[a] = prog(4); P.log[a] = "done"; NQ.RefreshLog()
if R.ItemNeed(a, item, 4) ~= 4 or not NQ.state.logDone[a] then fails[#fails+1] = "unshared item changed" end
HAVE[item] = nil
P.log[a], P.log[b], P.prog[a], P.prog[b] = was[5], was[6], was[7], was[8]
NQ.RefreshLog()
G.steps = was[4]
return #fails == 0 and ("ok | " .. d) or table.concat(fails, "; ")
''')
print('shared quest items:', _shared)
if not _shared.startswith('ok'): sys.exit(1)

# two quests that each buy the same item before their accepts (Mageweave Cloth off the Auction House): the stack bought
# for one must not finish the other's buy step too
_sharedBuy = L.execute('''
local R, NQ, STEP, G = NoobQuest.Router, NoobQuest, NoobQuest.STEP, NoobQuest.Guide
local fails = {}
local a, b, item = nil, nil, 4338   -- any two quests of this faction not done (the buy steps alone make them share)
for qid in pairs(NQ.Q) do
  if not NQ.state.completed[qid] then if not a then a = qid elseif not b and qid ~= a then b = qid end end
end
if a > b then a, b = b, a end
local was = { G.steps, P.log[a], P.log[b] }
P.log[a], P.log[b] = nil, nil; NQ.RefreshLog()
local buyA = { STEP.BUY, a, 1, 50, 50, 1, 0, 0, 0, "", 0, item, 10, "Mageweave Cloth" }
local buyB = { STEP.BUY, b, 1, 50, 50, 1, 0, 0, 0, "", 0, item, 10, "Mageweave Cloth" }
G.steps = { buyA, buyB, { STEP.TURNIN, a, 1, 50, 50, 1, 0, 0, 0, "", 0 }, { STEP.TURNIN, b, 1, 50, 50, 1, 0, 0, 0, "", 0 } }
HAVE[item] = 10
if not G.Satisfied(buyA) then fails[#fails+1] = "first buy not done on 10" end
if G.Satisfied(buyB) then fails[#fails+1] = "second buy done on the first's 10" end
local d = G.Plain(G.Describe(buyA))
if not d:find("20 x", 1, true) then fails[#fails+1] = "step text: " .. d end
HAVE[item] = 20
if not G.Satisfied(buyB) then fails[#fails+1] = "second buy not done on 20" end
HAVE[item] = nil
P.log[a], P.log[b] = was[2], was[3]; NQ.RefreshLog()
G.steps = was[1]
return #fails == 0 and ("ok | " .. d) or table.concat(fails, "; ")
''')
print('shared buys:', _sharedBuy)
if not _sharedBuy.startswith('ok'): sys.exit(1)

# the arrow's objective icon: every step of the guide route (and the live plan) gets one, and every objective step's comes from the
# catalog (data/objective_icons.json), not the fallback for quests it does not know
_icons = L.execute('''
local G, STEP, NQ = NoobQuest.Guide, NoobQuest.STEP, NoobQuest
local ok = { Accept=1, TurnIn=1, Kill=1, Loot=1, Gather=1, Talk=1, Use=1, Escort=1, Cave=1, Corpse=1,
  Flight=1, Buy=1, Travel=1 }
local n, miss, count = 0, {}, {}
local rows = {}
for _, s in ipairs(NQ.Route) do rows[#rows+1] = s end
for _, s in ipairs(G.steps) do rows[#rows+1] = s end
for _, s in ipairs(rows) do
  local icon = G.IconFor(s)
  if not ok[icon] then miss[#miss+1] = "bad icon " .. tostring(icon) end
  n = n + 1; count[icon] = (count[icon] or 0) + 1
  if s[1] == STEP.OBJ and type(s[17]) ~= "table" then
    local e = NQ.ObjIcon[s[2]]
    local note = s[16] ~= 0 and s[16] or nil
    local from = e and (note and e.n and e.n[note] or not note and e.o and e.o[s[15] or ""])
    if not from then miss[#miss+1] = s[2] .. (note and (" N" .. note) or (" " .. tostring(s[15]))) end
  end
end
local parts = {}
for k, v in pairs(count) do parts[#parts+1] = k .. " " .. v end
table.sort(parts)
return n .. " steps: " .. table.concat(parts, ", ") .. (#miss > 0 and (" | NOT IN CATALOG: " .. table.concat(miss, "; ")) or "")
''')
print('arrow icons:', _icons)
if 'NOT IN CATALOG' in _icons: sys.exit(1)

# "Buy items on the Auction House" off: quests needing an item only the Auction House sells are not plannable;
# on (the default): they are, as before
_ah = L.execute('''
local R, NQ, F = NoobQuest.Router, NoobQuest, NoobQuest.F
local id
for qid, q in pairs(NQ.Q) do if R.NeedsAuction(q) and R.Usable(q) then id = qid; break end end
if not id then return "no usable Auction House quest found" end
local q = NQ.Q[id]
NQ.db.buyAuction = false
local off = R.Usable(q)
NQ.db.buyAuction = true
local on = R.Usable(q)
if off then return "quest " .. id .. " still usable with the option off" end
if not on then return "quest " .. id .. " not usable with the option on" end
return "ok | quest " .. id .. " (" .. q[1] .. ")"
''')
print('auction house option:', _ah)
if not _ah.startswith('ok'): sys.exit(1)

# a needed item the player can do without (notes orHave): Strahnbrad Mystery's dynamite is an Auction House buy for a
# warrior with empty bags, not for a mage (fire spells) nor for anyone carrying a fire wand
_oh = L.execute('''
local R, NQ = NoobQuest.Router, NoobQuest
local q = NQ.Q[95534]
if not q then return "Strahnbrad Mystery (95534) not loaded" end
if not q.orHave then return "95534 has no orHave" end
local cls = P.class
P.class = "WARRIOR"
local warrior = R.NeedsAuction(q)
HAVE[5213] = 1   -- Scorching Wand
local wand = R.NeedsAuction(q)
HAVE[5213] = nil
P.class = "MAGE"
local mage = R.NeedsAuction(q)
P.class = cls
if not warrior then return "a warrior with no fire item is not sent to buy dynamite" end
if wand then return "a Scorching Wand in the bags still buys dynamite" end
if mage then return "a mage still buys dynamite" end
return "ok"
''')
print('fire stand-ins (orHave):', _oh)
if not _oh.startswith('ok'): sys.exit(1)

# items the Auction House sells too (F.AHALT): the farm stop carries the buy as its alternative, the insertion keeps the
# cheaper (farming credited its kills' XP at the grind rate), the setting off drops the alternative, and skipping the
# buy step farms instead for this session without skipping the quest
_ahalt = L.execute('''
local R, NQ, F, STEP, G = NoobQuest.Router, NoobQuest, NoobQuest.F, NoobQuest.STEP, NoobQuest.Guide
local fails = {}
local id, q
for qid, qq in pairs(NQ.Q) do
  if type(qq[F.AHALT]) == "table" and R.Usable(qq) and not NQ.state.log[qid] then
    if not id or qid < id then id, q = qid, qq end
  end
end
if not id then return "no quest with an Auction House alternative" end
local a = q[F.AHALT][1]
local function farmStop(stops) for _, st in ipairs(stops) do if st[1] == "obj" and st.ah then return st end end end
local pos = R.W(q[F.S])
local stops = R.QuestStops(id, q, false, false, pos)
local fs = farmStop(stops)
if not fs then return "quest " .. id .. ": no farm stop with a buy alternative" end
if not (fs.ah[1] == "buy" and fs.ah.alts and #fs.ah.alts > 0 and fs.ah.farmWork == fs[4]) then fails[#fails+1] = "bad buy alternative" end
-- the choice: both variants tried, the cheaper kept after the kill credit
local function variant(useBuy)
  local out = {}
  for _, st in ipairs(stops) do
    if st == fs then
      if useBuy then out[#out+1] = st.ah else local c = {} for k, v in pairs(st) do c[k] = v end c.ah = nil out[#out+1] = c end
    else out[#out+1] = st end
  end
  return out
end
local ahPos = R.W(fs.ah.alts[1])
for _, base in ipairs({ { { "obj", 1, ahPos, 60 } }, {} }) do
  local _, a1 = R.InsertStops(base, variant(false), pos, 1)
  local _, a2 = R.InsertStops(base, variant(true), pos, 1)
  local r, add = R.InsertStops(base, stops, pos, 1)
  local L, xp = R.planLevel or NQ.state.level, 0
  for _, kk in ipairs(a[4]) do xp = xp + kk[1] * NQ.MobXP(math.floor(L), kk[2]) end
  local wantBuy = a2 < a1 - xp / R.GrindRate(L)
  local bought = false
  for _, st in ipairs(r or {}) do if st[1] == "buy" and st[2] == id then bought = true end end
  if bought ~= wantBuy then fails[#fails+1] = "picked " .. (bought and "buy" or "farm") .. " (farm " .. math.floor(a1) .. " s - kill credit " .. math.floor(xp / R.GrindRate(L)) .. " s, buy " .. math.floor(a2) .. " s)" end
  if bought then for _, st in ipairs(r) do if st[1] == "buy" and st[2] == id and st.farmWork ~= fs[4] then fails[#fails+1] = "placed buy lost farmWork" end end end
end
-- the setting off: no alternative
NQ.db.buyAuction = false
if farmStop(R.QuestStops(id, q, false, false, pos)) then fails[#fails+1] = "alternative with the setting off" end
NQ.db.buyAuction = true
-- only items that can't be obtained easily: no alternative, the quest stays plannable
NQ.db.buyAuctionHardOnly = true
if farmStop(R.QuestStops(id, q, false, false, pos)) then fails[#fails+1] = "alternative with 'only hard items' on" end
if not R.Usable(q) then fails[#fails+1] = "'only hard items' made the quest unusable" end
NQ.db.buyAuctionHardOnly = false
-- skip the buy step: farmed from now on, the quest stays
local was = { G.mode, G.steps, NQ.char.skipped[id] }
G.mode = "live"
G.steps = { { STEP.BUY, id, 1, 50, 50, NQ.state.level, 1, 0, 0, "at the X Auction House", 0, a[2], a[3], "item" } }
G.Skip()
if not R.ahSkip[id .. ":" .. a[2]] then fails[#fails+1] = "skip not remembered" end
if NQ.char.skipped[id] then fails[#fails+1] = "skipping the buy skipped the quest" end
if farmStop(R.QuestStops(id, q, false, false, pos)) then fails[#fails+1] = "alternative after the skip" end
R.ahSkip = {}
while R.Busy() do runTimers(1) end
G.mode, G.steps, NQ.char.skipped[id] = was[1], was[2], was[3]
return #fails == 0 and ("ok | quest " .. id .. " (" .. q[1] .. "), " .. tostring(a[5][1][10])) or table.concat(fails, "; ")
''')
print('auction house alternative:', _ahalt)
if not _ahalt.startswith('ok'): sys.exit(1)

# every Auction House buy of a plan is one trip (R.GroupBuys): quests going in one after another join it, it moves in
# front of the first turn-in that needs one, nothing is slotted into it, and two trips are merged into one
_ahtrip = L.execute('''
local R, NQ, F = NoobQuest.Router, NoobQuest, NoobQuest.F
local fails, ids = {}, {}
for id, q in pairs(NQ.Q) do
  if R.NeedsAuction(q) and R.Usable(q) and not NQ.state.log[id] and not R.DungeonOf(q) and not R.IsEscort(id, q)
    and not R.TimeLimit(id, q) and R.W(q[F.S]) and R.W(q[F.E]) and R.W(q[F.S])[1] >= 0 and R.W(q[F.E])[1] >= 0 then ids[#ids+1] = id end
end
table.sort(ids)
local pos, route, n = NQ.state.pos, {}, 0
local function check(r, what)
  local turned, buys = {}, 0
  for _, st in ipairs(r) do
    if st[1] == "turnin" then turned[st[2]] = true end
    if R.IsAhBuy(st) then
      buys = buys + 1
      if turned[st[2]] then fails[#fails+1] = what .. ": quest " .. st[2] .. " buys after its turn-in" end
    end
  end
  if R.AhTrips(r) ~= 1 then fails[#fails+1] = what .. ": " .. R.AhTrips(r) .. " trips" end
  return buys
end
for k = 1, math.min(#ids, 6) do
  local id = ids[k * math.floor(#ids / math.min(#ids, 6))]
  local r, add, first, last = R.InsertStops(route, R.QuestStops(id, NQ.Q[id], false, false, pos), pos, 1)
  if r then
    if #r <= #route then fails[#fails+1] = "quest " .. id .. " added no stops" end
    if r[first][2] ~= id or r[first][1] == "buy" then fails[#fails+1] = "first stop index off for " .. id end
    if r[last][2] ~= id or r[last][1] ~= "turnin" then fails[#fails+1] = "last stop index off for " .. id end
    route, n = r, n + 1
    check(route, "after quest " .. id)
  end
end
if n < 2 then return "only " .. n .. " quests with an Auction House buy to try" end
local buys = check(route, "all")
-- a trip taken apart (a buy moved to the front, a stop at the other end between) is put together again, none lost
local apart, late = {}, {}
for _, st in ipairs(route) do if R.IsAhBuy(st) and #apart == 0 then apart[1] = st else late[#late+1] = st end end
for _, st in ipairs(late) do apart[#apart+1] = st end
table.insert(apart, 2, { "obj", 1, R.W(NQ.Q[ids[1]][F.S]), 60 })
local one = R.OneTrip(apart, pos)
if check(one, "merged") ~= buys then fails[#fails+1] = "buys lost in the merge" end
if #one ~= #route + 1 then fails[#fails+1] = "stops lost in the merge" end
-- the plan followed now
local live, nl = R.lastRoute or {}, 0
for _, st in ipairs(live) do if R.IsAhBuy(st) then nl = nl + 1 end end
if R.AhTrips(live) > 1 then fails[#fails+1] = "live plan: " .. R.AhTrips(live) .. " trips" end
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. string.format(" | %d quests, %d buys in one trip; live plan: %d buys, %d trips", n, buys, nl, R.AhTrips(live))
''')
print('auction house trip:', _ahtrip)
if not _ahtrip.startswith('ok'): sys.exit(1)

print('looted quest items:', _slot)
if not _slot.startswith('ok'): sys.exit(1)
_w = NQ.Travel.stats
_n = sum(_w[k] for k in ('exact', 'anchors', 'snapped', 'network', 'formula')) or 1
print('baked walks: ' + ', '.join(f"{k} {100 * _w[k] / _n:.0f}%" for k in ('exact', 'anchors', 'snapped', 'network', 'formula'))
      + f' of {_n} distinct walks')


# quests that give no XP (data/quest_xp.json says 0) are kept only for the chain they open (tools/build_nq.py
# chain_links): each lists the kept quests it opens (F.OPENS), and is usable only while one of those is (R.Usable)
_nox = L.execute('''
local R, NQ, F = NoobQuest.Router, NoobQuest, NoobQuest.F
local n, usable, bad = 0, 0, {}
for id, q in pairs(NQ.Q) do
  local op = q[F.OPENS]
  if (q[F.XP] or 0) > 0 then
    if op ~= 0 then bad[#bad + 1] = id .. ": gives XP but has an OPENS list" end
  elseif type(op) ~= "table" or #op == 0 then
    bad[#bad + 1] = id .. ": gives no XP and opens nothing"
  else
    n = n + 1
    for _, f in ipairs(op) do if not NQ.Q[f] then bad[#bad + 1] = id .. ": opens " .. f .. ", which is not kept" end end
    if R.Usable(q) then
      usable = usable + 1
      local any = false
      for _, f in ipairs(op) do if NQ.Q[f] and R.Usable(NQ.Q[f]) then any = true end end
      if not any then bad[#bad + 1] = id .. ": usable though nothing it opens is" end
      q[F.OPENS] = 0
      if R.Usable(q) then bad[#bad + 1] = id .. ": usable with nothing to open" end
      q[F.OPENS] = op
    end
  end
end
if n == 0 then return "no quest without XP kept" end
if #bad > 0 then return table.concat(bad, "; ") end
return "ok | " .. n .. " kept, " .. usable .. " usable for this character"
''')
print('quests without XP:', _nox)
if not _nox.startswith('ok'): sys.exit(1)

# elite packs at an objective block it within the player's objective radius (NQ.db.guard), whatever radius the rules
# passed to R.Window say. Release Them 3372 (Searing Gorge): Highlord Mastrogonde and Twilight elites 11-15 yd from the
# artifact were planned with elites off under the old loosened rules (guard 5 yd). The rule ladder and the fallback
# never lower the guard radius now: checked too.
_elitepack = L.execute('''
local NQ, R, F = NoobQuest, NoobQuest.Router, NoobQuest.F
local fails = {}
if NQ.defaults.guard ~= 30 then fails[#fails + 1] = "default objective radius " .. tostring(NQ.defaults.guard) end
local base
for _, q in pairs(NQ.Q) do
  if R.Usable(q) and not R.DungeonOf(q) and not R.NearMust(q) and (q[F.RL] or 1) <= 50 and (q[F.RMAX] or 0) == 0 then base = q; break end
end
if not base then return "no plain quest to copy" end
local q = {}
for k, v in pairs(base) do q[k] = v end
q[F.FHI], q[F.FLO] = 0, -1
q[F.GUARDS] = { { 51, 51, 11, 2 }, { 51, 49, 11, 1 }, { 50, 49, 12, 1 }, { 49, 48, 15, 1 } }   -- {maxL, minL, yards, rank}
local db = NQ.db
local saved = { db.guard, db.includeElite, db.above }
db.includeElite, db.above = false, 3
local function win(guardSetting, ruleGuard)
  db.guard = guardSetting
  return R.Window(q, { above = 3, below = 99, guard = ruleGuard }) ~= nil
end
-- only Blizzard makes a quest elite: elite packs at the objective never block a quest
if not win(30, 30) then fails[#fails + 1] = "an elite pack at the objective blocks a normal quest" end
if not win(10, 5) then fails[#fails + 1] = "blocked with a small radius" end
db.includeElite = true
if not win(30, 30) then fails[#fails + 1] = "blocked with elite quests on" end
db.guard, db.includeElite, db.above = saved[1], saved[2], saved[3]
local ladder = R.Ladder()
if #ladder ~= 1 then fails[#fails + 1] = "rule ladder has " .. #ladder .. " rungs (the player's rules are never loosened)" end
for _, rules in ipairs({ ladder[1], R.FallbackRules(ladder[1]) }) do
  if rules.guard ~= db.guard then fails[#fails + 1] = "rules lower the guard radius to " .. tostring(rules.guard) end
  if rules.above ~= db.above then fails[#fails + 1] = "rules change the top monster level to " .. tostring(rules.above) end
end
local rt = NQ.Q[3372]   -- Release Them: Blizzard elite (Alliance data only)
if rt and not NQ.HasBit(rt[F.FLAGS], NQ.FLAG.eliteTarget) then fails[#fails + 1] = "3372 not elite" end
local dis = NQ.Q[99134]   -- Discipline: not Blizzard elite (Horde data only)
if dis and NQ.HasBit(dis[F.FLAGS], NQ.FLAG.eliteTarget) then fails[#fails + 1] = "99134 elite" end
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. " | copied quest " .. tostring(base[F.ID] or "?")
''')
print('elite packs at objectives:', _elitepack)
if not _elitepack.startswith('ok'): sys.exit(1)

# questing mode "Shortest near me": only quests at nearPct % of grinding XP/s (travel included), walked nearest first.
# The re-ordered route holds the same stops, keeps every quest's rules (R.RouteOk) and each quest's stop order, opens
# with the closest stop it may, takes fewer quests at a higher bar, and never follows the guide route.
_near = L.execute('''
local NQ, R = NoobQuest, NoobQuest.Router
local db = NQ.db
local saved = { db.questMode, db.nearPct, db.includeDungeons, db.prioritizeDungeons }
db.includeDungeons, db.prioritizeDungeons = false, false
local fails = {}
if NQ.defaults.questMode ~= "best" then fails[#fails + 1] = "default questing mode " .. tostring(NQ.defaults.questMode) end
local function st0() return { pos = NQ.state.pos, level = NQ.state.level, completed = {}, log = {}, logDone = {}, logCount = 0 } end
local function quests(r) local s, n = {}, 0; for _, x in ipairs(r) do if x[1] ~= "dungeon" and not s[x[2]] then s[x[2]] = true; n = n + 1 end end; return n end
db.questMode = "near"
if R.UseGuide() then fails[#fails + 1] = "near mode follows the guide route" end
db.nearPct = 0
local lo = R.PlanWindow(st0(), R.Ladder()[1]) or {}
db.nearPct = 150
local hi = R.PlanWindow(st0(), R.Ladder()[1]) or {}
db.nearPct = 100
local route = R.PlanWindow(st0(), R.Ladder()[1]) or {}
if #route < 2 then fails[#fails + 1] = "near plan has " .. #route .. " stops" end
if quests(hi) > quests(lo) then fails[#fails + 1] = "a higher bar took more quests (" .. quests(hi) .. " > " .. quests(lo) .. ")" end
local state = st0()
local out = R.NearOrder(route, state)
local function key(x) return x[1] .. ":" .. x[2] .. ":" .. tostring(x.note) end
local cnt = {}
for _, x in ipairs(route) do cnt[key(x)] = (cnt[key(x)] or 0) + 1 end
for _, x in ipairs(out) do cnt[key(x)] = (cnt[key(x)] or 0) - 1 end
for k, v in pairs(cnt) do if v ~= 0 then fails[#fails + 1] = "stop " .. k .. " count off by " .. v; break end end
local planned = {}
for _, x in ipairs(out) do if x[1] ~= "dungeon" then planned[x[2]] = true end end
if not R.RouteOk(out, {}, {}, planned, state.level, {}) then fails[#fails + 1] = "re-ordered route breaks R.RouteOk" end
local seen = {}
for _, x in ipairs(out) do
	local rk = R.StopRank(x)
	if rk and x[1] ~= "buy" then
		if rk < (seen[x[2]] or -1) then fails[#fails + 1] = "quest " .. x[2] .. " stops out of order"; break end
		seen[x[2]] = rk
	end
end
local T = NQ.Travel.SecondsAt
if out[1] and route[1] and T(state.pos, out[1][3], state.level) > T(state.pos, route[1][3], state.level) + 1e-6 then
	fails[#fails + 1] = "first stop is farther than the plan's own first stop"
end
db.questMode, db.nearPct, db.includeDungeons, db.prioritizeDungeons = saved[1], saved[2], saved[3], saved[4]
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. string.format(" | %d stops, quests %d at 0%%, %d at 100%%, %d at 150%%", #out, quests(lo), quests(route), quests(hi))
''')
print('shortest near me:', _near)
if not _near.startswith('ok'): sys.exit(1)

# questing modes "Specific zone": the zone the player picks (R.ZonePlan): its quests within the rules first, in the least
# time, then its other quests strictly after (marked: step [26]); the picker's list (R.ZoneList); no zone picked or a
# character above the zone: Best XP's plan, or only quests outside the rules, with the window's pinned line; "Zone by zone": the race's zone route (R.ZoneSeqPlan) followed in order
_zone = L.execute('''
local NQ, R, G = NoobQuest, NoobQuest.Router, NoobQuest.Guide
local db = NQ.db
local saved = { db.questMode, db.includeDungeons, db.prioritizeDungeons, NQ.char.zonePick }
db.includeDungeons, db.prioritizeDungeons = false, false
local fails = {}
db.questMode = "specific"
NQ.char.zonePick = nil
if R.UseGuide() then fails[#fails + 1] = "zone mode follows the guide route" end
local state = { pos = NQ.state.pos, level = NQ.state.level, completed = {}, log = {}, logDone = {}, logCount = 0 }
local rules = R.Ladder()[1]
-- no zone picked: Best XP's plan and a pinned line asking for one
if R.ZonePlan(state, rules) ~= nil or R.zoneState ~= "none" then fails[#fails + 1] = "a plan with no zone picked" end
if not (G.ZonePin() or ""):find("choose a zone") then fails[#fails + 1] = "no pinned line asking for a zone" end
local t0 = os.clock()
local list = R.ZoneList(state)
local listSecs = os.clock() - t0
local here = state.pos and state.pos[4]
local pick
for _, e in ipairs(list) do
	if not (e.z and e.name and e.fit and e.all and e.all.n >= e.fit.n) then fails[#fails + 1] = "bad list entry " .. tostring(e.z) end
	if e.z == here and e.fit.n > 0 then pick = e end
end
pick = pick or list[1]
if not pick then return "no zone in the list" end
NQ.char.zonePick = pick.z
t0 = os.clock()
local route = R.ZonePlan(state, rules) or {}
local planSecs = os.clock() - t0
local qs = R.ZoneLead(state, rules, pick.z)
local set = R.ZoneSet(pick.z)
local nIn, nOut, outSeen, planned = 0, 0, false, {}
for _, st in ipairs(route) do
	if st[1] ~= "dungeon" then
		planned[st[2]] = true
		if qs[st[2]] == nil then fails[#fails + 1] = "quest " .. st[2] .. " is not the zone's"; break end
		if st.outside then outSeen = true elseif outSeen then fails[#fails + 1] = "a quest within the rules after one outside them"; break end
	end
end
for id in pairs(planned) do if qs[id] then nIn = nIn + 1 else nOut = nOut + 1 end end
if #route == 0 then fails[#fails + 1] = "empty zone plan" end
if not R.RouteOk(route, {}, {}, planned, state.level, {}) then fails[#fails + 1] = "the zone plan breaks R.RouteOk" end
local steps = R.Plan(state)
if R.picked ~= "zone" then fails[#fails + 1] = "R.Plan picked " .. tostring(R.picked) end
local stepOut = false
for _, s in ipairs(steps) do
	if s[26] == 1 then stepOut = true elseif stepOut and (s[1] == NQ.STEP.ACCEPT or s[1] == NQ.STEP.TURNIN) then fails[#fails + 1] = "steps within the rules after the marker"; break end
end
-- a level 30 character in the zone: none of its quests within the rules, all of them after the marker
local hi = { pos = state.pos, level = 30, completed = {}, log = {}, logDone = {}, logCount = 0 }
local r2 = R.ZonePlan(hi, rules) or {}
local nOut2 = 0
for _, st in ipairs(r2) do
	if st[1] ~= "dungeon" then
		local lo, top = R.Window(NQ.Q[st[2]], rules)
		local within = lo ~= nil and top >= 30
		if st.outside then nOut2 = nOut2 + 1 end
		if not st.outside and not within then fails[#fails + 1] = "level 30: quest " .. st[2] .. " below the rules planned as within them"; break end
	end
end
if pick.low > 0 and pick.high < 20 and nOut2 == 0 then fails[#fails + 1] = "level 30: no quest of " .. pick.name .. " outside the rules" end
-- an item sold only outside the zone (Badlands has no Auction House near: Coolant Heads Prevail's Frost Oil) does not
-- take the quest, and the chain behind it up to the Nifty Stopwatch (778), out of the zone: the plan goes to buy it
local iters0 = R.ZONE_ITERS
R.ZONE_ITERS, NQ.char.zonePick = 0, 1418
local bl = { pos = { 0, -6767.6, -3133.7, 1418, 42.4, 52.9 }, level = 40, completed = {}, log = {}, logDone = {}, logCount = 0 }
local bq, bought, stopwatch = R.ZoneQuests(bl, rules)[1418] or {}, false, false
for _, id in ipairs({ 713, 714, 715, 716, 734, 777, 778 }) do
	if bq[id] == nil then fails[#fails + 1] = "Badlands lacks quest " .. id end
end
for _, st in ipairs(R.ZonePlan(bl, rules) or {}) do
	if st[1] == "buy" and st[2] == 713 then bought = true end
	if st[1] == "turnin" and st[2] == 778 then stopwatch = true end
end
if not (bought and stopwatch) then fails[#fails + 1] = "Badlands plan: Frost Oil bought " .. tostring(bought) .. ", 778 done " .. tostring(stopwatch) end
-- quests elsewhere that lead into the zone are its too, with every step before them: Martek the Exiled (1106, from
-- Thousand Needles) and what opens it (1104, 1105) before the Badlands' Indurium (1108)
local lead, at = R.ZoneLead(bl, rules, 1418), {}
for i, st in ipairs(R.ZonePlan(bl, rules) or {}) do if st[1] == "turnin" then at[st[2]] = i end end
for _, id in ipairs({ 1104, 1105, 1106 }) do
	if lead[id] == nil then fails[#fails + 1] = "Badlands lacks the lead-in quest " .. id end
	if not at[id] or (at[1108] and at[id] > at[1108]) then fails[#fails + 1] = "Badlands plan: lead-in " .. id .. " missing or late" end
end
R.ZONE_ITERS, NQ.char.zonePick = iters0, pick.z
local savedSteps = G.steps
G.steps = { { NQ.STEP.ACCEPT, 1, 0, 0, 0, 30, 0, 0, 0, "", 0 } }
G.steps[1][26] = 1
R.zoneState = "outside"
if not (G.ZonePin() or ""):find("outside") then fails[#fails + 1] = "no pinned line past the quests within the rules" end
G.steps = savedSteps
db.questMode = "best"
if R.SpecificOn() or R.ZoneSeqOn() then fails[#fails + 1] = "best mode plays a zone planner" end
-- zone by zone: the race's zone route followed in order; a visit with nothing to plan passed; no route: Best XP
db.questMode = "zone"
local seq0, idx0 = NQ.ZoneRoute, NQ.char.zoneSeqIdx
local empty   -- a named zone with no quest for this character
for z, w in pairs(NQ.W.zones) do
	if w[6] and w[6] ~= "" and not R.ZoneQuests(state, rules)[z] then empty = z; break end
end
NQ.ZoneRoute = { { empty or pick.z, 1, 2, 0, 0 }, { pick.z, 1, 10, 10, 60 }, { pick.z, 10, 12, 1, 10 } }
NQ.char.zoneSeqIdx = nil
local zs = R.Plan(state)
if R.picked ~= "zoneseq" then fails[#fails + 1] = "zone by zone: R.Plan picked " .. tostring(R.picked) end
if R.zoneSeq ~= (empty and 2 or 1) or NQ.char.zoneSeqIdx ~= R.zoneSeq then fails[#fails + 1] = "zone by zone: on visit " .. tostring(R.zoneSeq) end
if not (G.ZonePin() or ""):find("zone " .. tostring(R.zoneSeq) .. " of 3") then fails[#fails + 1] = "zone by zone: pinned line " .. tostring(G.ZonePin()) end
for _, s in ipairs(zs) do if s[26] == 1 then fails[#fails + 1] = "zone by zone: a quest outside the rules"; break end end
local zq = R.ZoneQuests(state, rules)[pick.z] or {}
for _, st in ipairs(R.lastRoute or {}) do
	if st[1] ~= "dungeon" and zq[st[2]] ~= true then fails[#fails + 1] = "zone by zone: quest " .. st[2] .. " not the zone's within the rules"; break end
end
for _, s in ipairs(zs) do if s[1] == NQ.STEP.GRIND then fails[#fails + 1] = "zone by zone: a grind step"; break end end
-- a visit of tier 2 (no quest within the rules left anywhere): any monster level; tier 3 elites too, for its plan only
local t2 = R.ZoneTierRules(rules, 2)
if t2.above ~= 99 or R.zoneElite then fails[#fails + 1] = "zone by zone: tier 2 rules" end
local t3 = R.ZoneTierRules(rules, 3)
if not (R.EliteOn() and t3.above == 99) then fails[#fails + 1] = "zone by zone: tier 3 rules" end
R.Plan(state)
if R.zoneElite then fails[#fails + 1] = "zone by zone: elites left on after a plan" end
NQ.ZoneRoute = {}
R.Plan(state)
if R.zoneState ~= "noseq" or not (G.ZonePin() or ""):find("no zone route") then fails[#fails + 1] = "zone by zone with no route" end
NQ.ZoneRoute, NQ.char.zoneSeqIdx = seq0, idx0
db.questMode, db.includeDungeons, db.prioritizeDungeons, NQ.char.zonePick = saved[1], saved[2], saved[3], saved[4]
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. string.format(" | %d zones listed (%.1f s); %s: %d quests within the rules, %d outside, %d stops (%.1f s); level 30: %d stops; zone by zone: %d steps",
	#list, listSecs, pick.name, nIn, nOut, #route, planSecs, #r2, #zs)
''')
print('zone modes:', _zone)
if not _zone.startswith('ok'): sys.exit(1)

# "Attunement/Chain": with a chain checked (In Dreams, R.CHAINS) the plan is that chain and nothing else (R.PlanNow),
# with dungeon and elite quests off: every step at level 55 and 60, its elite escort, its Stratholme step with the run.
# Unchecked, In Dreams (elite) is not planned and the guide may be followed again.
_chain = L.execute('''
local NQ, R = NoobQuest, NoobQuest.Router
local db = NQ.db
local saved = { db.chainQuests, db.includeDungeons, db.prioritizeDungeons, db.includeElite, NQ.char.mustChains[5944] }
db.includeDungeons, db.prioritizeDungeons, db.includeElite = false, false, false
local fails = {}
local chain = R.ChainQuests(5944)
if #chain ~= 11 or chain[#chain] ~= 5944 then fails[#fails + 1] = "In Dreams chain has " .. #chain .. " quests" end
local inChain = {}
for _, id in ipairs(chain) do inChain[id] = true end
local rules = R.Ladder()[1]
db.chainQuests, NQ.char.mustChains[5944] = false, nil
local s55 = { pos = NQ.state.pos, level = 55, completed = {}, log = {}, logDone = {}, logCount = 0 }
for _, st in ipairs(R.PlanPair(s55, rules, nil)) do
	if st[2] == 5944 and st[1] ~= "dungeon" then fails[#fails + 1] = "In Dreams planned with the chain unchecked"; break end
end
db.chainQuests, NQ.char.mustChains[5944] = true, true
if R.UseGuide() then fails[#fails + 1] = "a checked chain follows the guide route" end
if not R.NowOn() then fails[#fails + 1] = "a checked chain does not plan right now" end
local info = {}
for _, lv in ipairs({ 55, 60 }) do
	local state = { pos = NQ.state.pos, level = lv, completed = {}, log = {}, logDone = {}, logCount = 0 }
	local t0 = os.clock()
	R.Plan(state)
	local got, run, other = {}, false, nil
	for _, st in ipairs(R.lastRoute or {}) do
		if st[1] == "dungeon" then run = run or st[2] == 2017
		elseif inChain[st[2]] then got[st[2]] = true
		else other = other or st[2] end
	end
	if other then fails[#fails + 1] = "level " .. lv .. ": quest " .. other .. " planned besides the chain" end
	for _, id in ipairs(chain) do if not got[id] then fails[#fails + 1] = "level " .. lv .. ": quest " .. id .. " not planned" end end
	if not run then fails[#fails + 1] = "level " .. lv .. ": no Stratholme run" end
	info[#info + 1] = string.format("level %d: %d stops (%.1f s)", lv, #(R.lastRoute or {}), os.clock() - t0)
end
-- the faction-picked chains: The Key to Scholomance (Horde 5511 / Alliance 5505) and the Onyxia Attunement (6602 /
-- 6502) and the Seal of Ascension (4743, both) the Shadowforge Key (3802, both), the Scepter of Celebras (7046, both) and the
-- Dalaran Sewer Key (97287 / 92459), never both versions (Tier 0.5 below: per class); every step planned (a stop of its own, or done in a run: A Shred of Hope), nothing else
NQ.char.mustChains[5944] = nil
local horde = NQ.Q[5511] and true or false
for _, t in ipairs({ { "Skeleton Key", horde and 5511 or 5505, 8 }, { "Drakefire Amulet", horde and 6602 or 6502, horde and 15 or 16 }, { "Seal of Ascension", 4743, 2 }, { "Shadowforge Key", 3802, 2 },
	{ "Scepter of Celebras", 7046, 2 }, { "Dalaran Sewer Key", horde and 97287 or 92459, horde and 6 or 3 },
	{ "Cozy Sleeping Bag", 79976, 6 } }) do
	local name, key, size = t[1], t[2], t[3]
	local nKey = 0
	for _, c in ipairs(R.ChainList()) do
		if c[2] == name then nKey = nKey + 1; if c[1] ~= key then fails[#fails + 1] = name .. " chain is " .. c[1] end end
	end
	if nKey ~= 1 then fails[#fails + 1] = nKey .. " " .. name .. " chains listed" end
	NQ.char.mustChains[key] = true
	local kChain = R.ChainQuests(key)
	if #kChain ~= size then fails[#fails + 1] = name .. " chain has " .. #kChain .. " quests" end
	R.Plan({ pos = NQ.state.pos, level = 58, completed = {}, log = {}, logDone = {}, logCount = 0 })
	local kGot, kIn = {}, {}
	for _, id in ipairs(kChain) do kIn[id] = true end
	for _, ids in pairs(R.runQuests or {}) do for _, id in ipairs(ids) do kGot[id] = true end end
	for _, st in ipairs(R.lastRoute or {}) do
		if st[1] ~= "dungeon" then
			kGot[st[2]] = true
			if not kIn[st[2]] then fails[#fails + 1] = name .. ": quest " .. st[2] .. " planned besides the chain"; break end
		end
	end
	for _, id in ipairs(kChain) do if not kGot[id] then fails[#fails + 1] = name .. ": quest " .. id .. " not planned" end end
	NQ.char.mustChains[key] = nil
end
-- Tier 0.5 (the Dungeon Set 2 chain): one version per class, picked by the character's class (and faction): its class
-- steps (An Earnest Proposition ... Saving the Best for Last, the class-pair amulet quests), 29 quests, every one planned
-- with its several Dire Maul and Blackrock Spire runs; the Dungeon Set 1 hand-ins (ownGear) only with the chain checked
local T05 = horde and { DRUID = 84203, HUNTER = 84204, MAGE = 84205, PALADIN = 97414, PRIEST = 84206, ROGUE = 84207,
	SHAMAN = 84208, WARLOCK = 84209, WARRIOR = 84210 } or { DRUID = 84195, HUNTER = 84196, MAGE = 84197, PALADIN = 84198,
	PRIEST = 84199, ROGUE = 84200, SHAMAN = 97450, WARLOCK = 84201, WARRIOR = 84202 }
local class0 = NQ.class
for cls, key in pairs(T05) do
	NQ.class = cls
	R.ResetChainCache()
	local nKey = 0
	for _, c in ipairs(R.ChainList()) do
		if c[2] == "Tier 0.5" then nKey = nKey + 1; if c[1] ~= key then fails[#fails + 1] = cls .. " Tier 0.5 chain is " .. c[1] end end
	end
	if nKey ~= 1 then fails[#fails + 1] = nKey .. " Tier 0.5 chains listed for " .. cls end
	local kChain = R.ChainQuests(key)
	if #kChain ~= 29 then fails[#fails + 1] = cls .. " Tier 0.5 chain has " .. #kChain .. " quests" end
	local gear = kChain[#kChain]
	if R.Usable(NQ.Q[gear]) then fails[#fails + 1] = cls .. ": Saving the Best for Last usable with the chain unchecked" end
	NQ.char.mustChains[key] = true
	if not R.Usable(NQ.Q[gear]) then fails[#fails + 1] = cls .. ": Saving the Best for Last not usable in the chain" end
	R.Plan({ pos = NQ.state.pos, level = 60, completed = {}, log = {}, logDone = {}, logCount = 0 })
	local kGot, kIn, runs = {}, {}, {}
	for _, id in ipairs(kChain) do kIn[id] = true end
	for _, ids in pairs(R.runQuests or {}) do for _, id in ipairs(ids) do kGot[id] = true end end
	for _, st in ipairs(R.lastRoute or {}) do
		if st[1] == "dungeon" then runs[st[2]] = (runs[st[2]] or 0) + 1
		else
			kGot[st[2]] = true
			if not kIn[st[2]] then fails[#fails + 1] = cls .. " Tier 0.5: quest " .. st[2] .. " planned besides the chain"; break end
		end
	end
	for _, id in ipairs(kChain) do if not kGot[id] then fails[#fails + 1] = cls .. " Tier 0.5: quest " .. id .. " not planned" end end
	NQ.char.mustChains[key] = nil
	if cls == "WARRIOR" then info[#info + 1] = string.format("T0.5 warrior: %d Dire Maul, %d Spire runs", runs[2557] or 0, runs[1583] or 0) end
end
NQ.class = class0
R.ResetChainCache()
db.chainQuests, NQ.char.mustChains[5944] = false, nil
if R.NowOn() then fails[#fails + 1] = "right now left on with no chain checked" end
local n, done = R.ChainOffer(5944)
db.chainQuests, db.includeDungeons, db.prioritizeDungeons, db.includeElite, NQ.char.mustChains[5944] = saved[1], saved[2], saved[3], saved[4], saved[5]
return (#fails == 0 and "ok" or table.concat(fails, "; ")) .. " | " .. table.concat(info, ", ") .. string.format(", offer %d/%d", done, n)
''')
print('attunement/chain:', _chain)
if not _chain.startswith('ok'): sys.exit(1)
