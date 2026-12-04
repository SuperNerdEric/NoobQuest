"""The live plan survives /reload and logging off (Guide.lua G.SaveLive / restoreLive): saved at PLAYER_LOGOUT and shown
again at the next login when the level (XP within 5% of a level), position (within 50 yards) and addon build all
match; otherwise the usual re-plan. Usage: python -I tools/test_restore.py (after python tools/build_nq.py)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = ['test_nq.py', 'Orc', '5.30']
src = open(os.path.join(HERE, 'test_nq.py'), encoding='utf-8').read()
__file__ = os.path.join(HERE, 'test_nq.py')
exec(src[:src.index("L.execute('fire(\"ADDON_LOADED\"")])   # stubs + data load from test_nq.py
L.execute('''
BUILD = "1.0+abc"
C_AddOns = {GetAddOnMetadata = function(a, k) if k == "Version" then return BUILD:match("^[^+]*") end
  if k == "X-Build" then return BUILD:match("+(.*)$") end end}
function settle() local n = 0; while NoobQuest.Router.Busy() and n < 50000 do runTimers(1); n = n + 1 end end
-- a /reload: the guide starts over (cached mode, nothing shown) and the client fires PLAYER_ENTERING_WORLD
-- (change: what differs at the next login - moved, XP, a new build)
function reload(change) fire("PLAYER_LOGOUT"); local G = NoobQuest.Guide
  G.started, G.mode, G.steps, G.planLevel, G.rung = false, "cached", {}, nil, nil
  change(); fire("PLAYER_ENTERING_WORLD") end
function sig(steps) local t = {}; for i, s in ipairs(steps) do t[i] = s[1] .. ":" .. s[2] end; return table.concat(t, ",") end
''')
L.execute('fire("ADDON_LOADED", "NoobQuest"); fire("PLAYER_ENTERING_WORLD"); settle()')
L.execute('NoobQuest.Guide.ForceReroute(); settle()')
G = L.eval('NoobQuest.Guide')
base = L.eval('sig(NoobQuest.Guide.steps)')
print('live plan:', G.mode, L.eval('#NoobQuest.Guide.steps'), 'steps')
fails = []
if G.mode != 'live' or not base: fails.append('no live plan to save')


def case(name, change, keep):
    """reload after change (Lua): keep = the saved plan comes back without planning"""
    L.execute('NoobQuest.Guide.ForceReroute(); settle(); P.level, P.xp, P.x, BUILD = 5, 300, 0.433, "1.0+abc"; NoobQuest.RefreshAll()')
    planned = L.eval('sig(NoobQuest.Guide.steps)')
    L.execute('reload(function() ' + change + ' end)')
    busy = L.eval('NoobQuest.Router.Busy()')   # a re-plan started at login
    kept = G.mode == 'live' and not busy and L.eval('sig(NoobQuest.Guide.steps)') == planned
    L.execute('settle()')
    print(f'  {name}: {"restored" if kept else "re-planned"}')
    if kept != keep: fails.append(f'{name}: expected {"restored" if keep else "re-planned"}')


def yards(dx):
    """world distance of moving the stub player dx (map fraction) east"""
    return L.eval(f'(function() NoobQuest.RefreshPosition(); local a = NoobQuest.state.pos; P.x = P.x + {dx}; NoobQuest.RefreshPosition();'
                  f' local b = NoobQuest.state.pos; P.x = P.x - {dx}; NoobQuest.RefreshPosition(); return math.sqrt((a[2]-b[2])^2 + (a[3]-b[3])^2) end)()')


per = yards(0.001)   # yards per 0.001 of the map
near, far = 40 / per * 0.001, 60 / per * 0.001
case('nothing changed', 'P.x = P.x', True)
case('4% of a level more XP', 'P.xp = 340; NoobQuest.RefreshLevel()', True)
case('6% of a level more XP', 'P.xp = 360; NoobQuest.RefreshLevel()', False)
case('next level', 'P.level = 6; P.xp = 0; NoobQuest.RefreshLevel()', False)
case('40 yards away', f'P.x = P.x + {near}', True)
case('60 yards away', f'P.x = P.x + {far}', False)
case('other addon build', 'BUILD = "1.0+def"', False)
case('other addon version', 'BUILD = "1.1+abc"', False)
# the guide route (cached mode) is not saved: it picks up from the guide pointer by itself
L.execute('NoobQuest.Guide.mode = "cached"; fire("PLAYER_LOGOUT")')
if L.eval('NoobQuestCharDB.liveRoute') is not None: fails.append('cached mode saved a live route')
print('OK' if not fails else 'FAIL: ' + '; '.join(fails))
sys.exit(0 if not fails else 1)
