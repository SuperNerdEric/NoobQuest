"""Questie's runtime-only quest rules on Forever, which the QuestieDB TOC data does not hold:

  - QuestieQuestBlacklist:Load() (Questie/Database/Corrections): quests Questie never offers (not in the game,
    duplicates, removed, "replaced by ... on Forever"). On Forever Questie runs as Era content (Expansions.Current = Era,
    Questie.IsForever = true); entries that evaluate to false are dropped (BlacklistFilter.filterExpansion), every
    other value (true, HIDE_ON_MAP) hides the quest from IsDoable.
  - QuestieDB's Forever dynamic corrections (src/corrections/Forever/foreverQuestFixes.lua LoadDynamic): per-faction
    overrides of quest fields (givers, chain links) applied at query time.

Evaluated with lupa against small stubs. Writes data/questie_runtime.json:
  {"hidden": {qid: reason}, "fixes": {"H": {qid: {field: value}}, "A": {...}}}
"""
import json, os, re
from lupa import lua51

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADDONS = os.path.join(os.environ.get('NOOBQUEST_WOW', r'D:\World of Warcraft\_forever_'), 'Interface', 'AddOns')
BLACKLIST = os.path.join(ADDONS, 'Questie', 'Database', 'Corrections', 'QuestieQuestBlacklist.lua')
FIXES = os.path.join(ADDONS, 'QuestieDB', 'src', 'corrections', 'Forever', 'foreverQuestFixes.lua')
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
local CP = QuestieLoader:CreateModule("ContentPhases")
CP.activePhases = setmetatable({}, { __index = function() return 99 end })
local QDB = QuestieLoader:CreateModule("QuestieDB")
local key = { __index = function(_, k) return k end }
QDB.questKeys = setmetatable({}, key); QDB.raceKeys = setmetatable({}, key); QDB.classKeys = setmetatable({}, key)
QDB.sortKeys = setmetatable({}, key); QDB.specialFlags = setmetatable({}, key); QDB.factionIDs = setmetatable({}, key)
local PROF = QuestieLoader:CreateModule("QuestieProfessions")
PROF.professionKeys = setmetatable({}, key); PROF.specializationKeys = setmetatable({}, key); PROF.rankNames = setmetatable({}, key)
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
    L.execute(STUBS)
    L.execute(open(BLACKLIST, encoding='utf-8').read())
    bl = L.eval('QuestieLoader:ImportModule("QuestieQuestBlacklist"):Load()')
    hidden = {}
    for k, v in bl.items():
        if v is False: continue
        hidden[str(k)] = 'map' if v == 'HIDE_ON_MAP' else 'blacklist'
    L.execute(open(FIXES, encoding='utf-8').read())
    fixes = {}
    for fac, name in (('H', 'Horde'), ('A', 'Alliance')):
        L.globals().FACTION = name
        t = L.eval('QuestieLoader:ImportModule("ForeverQuestFixes"):LoadDynamic()')
        fixes[fac] = {str(k): lua_to_py(v) for k, v in t.items()}
    out = {'hidden': hidden, 'fixes': fixes}
    path = os.path.join(ROOT, 'data', 'questie_runtime.json')
    json.dump(out, open(path, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    print(f"hidden {len(hidden)} ({sum(1 for v in hidden.values() if v == 'map')} hide-on-map), "
          f"faction fixes H {len(fixes['H'])} A {len(fixes['A'])} -> {path}")


if __name__ == '__main__':
    main()
