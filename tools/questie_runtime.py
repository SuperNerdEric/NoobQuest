"""Questie's runtime-only quest rules on Forever, which the QuestieDB TOC data does not hold:

  - QuestieQuestBlacklist:Load() (Questie/Database/Corrections): quests Questie never offers (not in the game,
    duplicates, removed, "replaced by ... on Forever"). On Forever Questie runs as Era content (Expansions.Current = Era,
    Questie.IsForever = true); entries that evaluate to false are dropped (BlacklistFilter.filterExpansion), every
    other value (true, HIDE_ON_MAP) hides the quest from IsDoable. Load() also hides the quests of content phases Forever has
    not reached (Corrections/ContentPhases, activePhases.Forever) and the Scourge Invasion's while it is inactive.
  - QuestieDB's dynamic quest corrections (src/corrections/Forever): per-faction overrides of quest fields (givers,
    chain links, races) applied at query time, later files winning field by field as in config.ownedCorrections:
    legacy/classicQuestFixes.lua LoadFactionFixes, traces/foreverQuestDynamicTraces.lua LoadDynamic (from player
    traces), foreverQuestFixes.lua LoadDynamic (by hand).

Evaluated with lupa against small stubs. Writes data/questie_runtime.json:
  {"hidden": {qid: reason}, "fixes": {"H": {qid: {field: value}}, "A": {...}}}
"""
import json, os, re, sys
from lupa import lua51

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADDONS = os.path.join(os.environ.get('NOOBQUEST_WOW', r'D:\World of Warcraft\_forever_'), 'Interface', 'AddOns')
BLACKLIST = os.path.join(ADDONS, 'Questie', 'Database', 'Corrections', 'QuestieQuestBlacklist.lua')
QDB_SRC = os.path.join(ADDONS, 'QuestieDB', 'src')
# (file, module, function), lowest precedence first
FIXES = [('legacy/classicQuestFixes.lua', 'QuestieQuestFixes', 'LoadFactionFixes'),
         ('traces/foreverQuestDynamicTraces.lua', 'ForeverQuestDynamicTraces', 'LoadDynamic'),
         ('foreverQuestFixes.lua', 'ForeverQuestFixes', 'LoadDynamic')]
ENUMS = ['constants', 'items', 'quests', 'npcs', 'professions', 'factions', 'zones', 'phases', 'icons', 'waypoints', 'expansions']
# Forever's content phases: quests of a phase later than activePhases.Forever are hidden too
PHASES = [os.path.join(ADDONS, 'Questie', 'Database', 'Corrections', 'ContentPhases', f) for f in ('ContentPhases.lua', 'Forever.lua')]
ZONES = os.path.join(ADDONS, 'QuestieDB', 'src', 'corrections', 'enum', 'zones.lua')

STUBS = r'''
local mods = {}
QuestieLoader = {}
function QuestieLoader:CreateModule(n) mods[n] = mods[n] or {}; return mods[n] end
function QuestieLoader:ImportModule(n) mods[n] = mods[n] or {}; return mods[n] end
local E = QuestieLoader:CreateModule("Expansions")
E.Era, E.Tbc, E.Wotlk, E.Cata, E.MoP = 1, 2, 3, 4, 5
E.Current = 1                                   -- WOW_PROJECT_CAMELOT (Forever) uses Era content
Questie = setmetatable({ IsForever = true, Debug = function() end, DEBUG_DEVELOP = 0 },
	{ __index = function() return false end })  -- IsSoD, IsTBC, IsHardcore, IsTitanReforged, ... are all false
local QDB = QuestieLoader:CreateModule("QuestieDB")
-- field keys stay names (the output is keyed by them); races, classes, factions ... are Questie's own numbers
QDB.questKeys = setmetatable({}, { __index = function(_, k) return k end })
local function pick(n) return ENUM[n] or ENUM.byExpansion.Forever[n] or ENUM.byExpansion.Classic[n] end
for _, n in ipairs({ "raceKeys", "classKeys", "sortKeys", "specialFlags", "factionIDs" }) do QDB[n] = assert(pick(n), n) end
local PROF = QuestieLoader:CreateModule("QuestieProfessions")
for _, n in ipairs({ "professionKeys", "specializationKeys", "rankNames" }) do PROF[n] = assert(pick(n), n) end
local QC = QuestieLoader:CreateModule("QuestieCorrections")
local sink = { __index = function(t, k) local v = {}; rawset(t, k, v); return v end }
setmetatable(QC, sink)
QuestieLoader:CreateModule("ZoneDB").zoneIDs = ZONEIDS
FACTION = "Horde"
function UnitFactionGroup() return FACTION end
function UnitClassBase() return "WARRIOR", 1 end
'''


def lua_to_py(v):
    if lua51.LuaRuntime and hasattr(v, 'items'):
        d = {k: lua_to_py(x) for k, x in v.items()}
        if d and all(isinstance(k, int) for k in d) and sorted(d) == list(range(1, len(d) + 1)):
            return [d[i] for i in range(1, len(d) + 1)]
        return d
    return v


def main():
    L = lua51.LuaRuntime(unpack_returned_tuples=True)
    zones = {m.group(1): int(m.group(2)) for m in re.finditer(r'^\s*([A-Z0-9_]+)\s*=\s*(-?\d+)', open(ZONES, encoding='utf-8').read(), re.M)}
    zt = L.table_from(zones)
    L.globals().ZONEIDS = zt
    L.execute('ENUM = {}; function LOADENUM(src) local ns = { Enum = ENUM }; assert(loadstring(src))("QuestieDB", ns); ENUM = ns.Enum end')
    for n in ENUMS:
        L.globals().LOADENUM(open(os.path.join(QDB_SRC, 'corrections', 'enum', n + '.lua'), encoding='utf-8').read())
    L.execute(STUBS)
    for p in PHASES: L.execute(open(p, encoding='utf-8').read())
    L.execute(open(BLACKLIST, encoding='utf-8').read())
    bl = L.eval('QuestieLoader:ImportModule("QuestieQuestBlacklist"):Load()')
    hidden = {}
    for k, v in bl.items():
        if v is False: continue
        hidden[str(k)] = 'map' if v == 'HIDE_ON_MAP' else 'blacklist'
    for f, _, _ in FIXES: L.execute(open(os.path.join(QDB_SRC, 'corrections', 'Forever', f), encoding='utf-8').read())
    fixes = {}
    for fac, name in (('H', 'Horde'), ('A', 'Alliance')):
        L.globals().FACTION = name
        out_f = fixes[fac] = {}
        for _, mod, fn in FIXES:
            for k, v in L.eval(f'QuestieLoader:ImportModule("{mod}"):{fn}()').items():
                v = lua_to_py(v)
                ops = [f for f in v if f.endswith(('_add', '_remove'))]   # tablePatch.lua list operations
                if ops: sys.exit(f'quest {k}: {mod} uses {ops}: list operations are not supported here yet')
                out_f.setdefault(str(k), {}).update(v)
    out = {'hidden': hidden, 'fixes': fixes}
    path = os.path.join(ROOT, 'data', 'questie_runtime.json')
    json.dump(out, open(path, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    print(f"hidden {len(hidden)} ({sum(1 for v in hidden.values() if v == 'map')} hide-on-map), "
          f"faction fixes H {len(fixes['H'])} A {len(fixes['A'])} -> {path}")


if __name__ == '__main__':
    main()
