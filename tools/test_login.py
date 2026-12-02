"""Regression: a level-48 Human whose guide pointer sits on Dwarven Outfitters (route row 10). Client events fire
before PLAYER_ENTERING_WORLD while the state still says level 1; the guide must not show (or keep) that level-1
quest once the real state is read. Usage: python -I tools/test_login.py (after python tools/build_nq.py)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = ['test_nq.py', 'Human', '48.4', '1453', '50', '50']
src = open(os.path.join(HERE, 'test_nq.py'), encoding='utf-8').read()
__file__ = os.path.join(HERE, 'test_nq.py')
exec(src[:src.index("L.execute('fire(\"ADDON_LOADED\"")])   # stubs + data load from test_nq.py
L.execute('fire("ADDON_LOADED", "NoobQuest"); NoobQuestCharDB.routeIndex = 10')
L.execute('fire("QUEST_LOG_UPDATE"); fire("BAG_UPDATE_DELAYED"); runTimers(1)')   # before PEW: level still 1
pre = L.eval('#NoobQuest.Guide.steps')
L.execute('fire("PLAYER_ENTERING_WORLD")')
n = 0
while L.eval('NoobQuest.Router.Busy()') and n < 20000:
    L.execute('runTimers(1)'); n += 1
desc = L.eval('function(i) local s = NoobQuest.Guide.steps[i]; return s and NoobQuest.Guide.Plain(NoobQuest.Guide.Describe(s)) end')
print('steps before login', pre, '| after:', L.eval('NoobQuest.Guide.mode'), L.eval('#NoobQuest.Guide.steps'), 'steps, first:', desc(1))
low = L.eval('function() for _, s in ipairs(NoobQuest.Guide.steps) do if s[2] == 179 then return true end end return false end')()
ok = pre == 0 and not low and L.eval('#NoobQuest.Guide.steps') > 5
print('OK' if ok else 'FAIL: stale level-1 guide steps at login')
sys.exit(0 if ok else 1)
