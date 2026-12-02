"""Global feasibility planner: ignoring travel, how much grinding is unavoidable if every quest is done
only once its objective mobs are no higher than the player (+allow), respecting prerequisites?

Usage: python -I planner.py <A|H> <startLevel> <endLevel> [allow] [--list]
  allow = how many levels above the player an objective mob may be (default 0)
Quests already used in guides/src are treated as done. Dungeon quests, class/profession quests,
item-started quests (unreliable drops) and quests whose objective is an elite are excluded.
"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb, xpmath, danger

fac = sys.argv[1]; L = float(sys.argv[2]); END = float(sys.argv[3])
allow = int(sys.argv[4]) if len(sys.argv) > 4 and not sys.argv[4].startswith('--') else 0
LIST = '--list' in sys.argv
KILLS_PER_OBJ = 8          # rough kills per kill/drop objective, incl. a few extra on the way
GRIND_MIN_PER_KILL = 0.45

done = set()
EXCL = [x for x in os.environ.get('PLANNER_EXCLUDE', '').split(',') if x]
for f in glob.glob(os.path.join(qdb.ROOT, 'guides', 'src', '*.txt')):
    if any(os.path.basename(f).startswith(x + '_') for x in EXCL): continue
    done |= set(re.findall(r'\.(?:turnin|complete) (\d+)', open(f, encoding='utf-8').read()))

pool = {}
for qid, q in qdb.Q.items():
    if qid in done or not qdb.for_faction(q, fac): continue
    if q.get('requiredClasses') or q.get('requiredSkill') or qdb.is_dungeon_quest(q): continue
    lvl, xp = qdb.quest_xp(qid)
    if not xp or lvl < 10 or lvl >= 50 or (q.get('requiredLevel') or 0) <= 1: continue
    if re.search(r'Flickering Flames|Needs Your Help|Honoring a Hero|Scouring the Desert|Festival|Midsummer', q.get('name') or ''): continue
    sb = qdb.giver_locs(q.get('startedBy'))
    if not sb or sb[0][0] == 'item' or sb[0][2] == 'Flesh Eater': continue
    objs = qdb.objective_mobs(q)
    if any(m.get('rank') in ('elite', 'rare-elite', 'boss') for m in objs): continue
    txt0 = ' '.join(q.get('objectivesText') or [])
    if not objs and not re.match(r'\s*(Speak|Report|Deliver|Take|Travel|Give|Talk|Return|Bring [^.]* to (?!.*\d))', txt0):
        continue                                  # objective data missing and not a plain delivery: unknown fighting
    guard = 0
    for m in objs:
        if not m.get('obj'): continue
        e = qdb.O.get(str(m.get('id')))
        for z, x, y in (qdb.spawn_list(e) if e else [])[:6]:
            near = [r for r in qdb.mobs_near(z, x, y, 1.2, fac) if r[3] == 'normal' and r[1] and r[2] and r[2] < 70]
            if near: guard = max(guard, min(max(r[2] for r in near), max(r[1] for r in near) + 1))
    mob_lv = [m.get('maxL') for m in objs if m.get('maxL') and not m.get('obj')] + ([guard] if guard else [])
    mob_lo = [m.get('minL') or m.get('maxL') for m in objs if m.get('maxL') and not m.get('obj')]
    # quests that only drop from many mob types: use the easiest dropper's level
    if objs and all((m.get('kind') or '').startswith('drop') for m in objs if not m.get('obj')) and mob_lo:
        gate = min(mob_lv)
    else:
        gate = max(mob_lv) if mob_lv else 0
    d, _el = danger.danger(q, fac, 3.0)
    txt = ' '.join(q.get('objectivesText') or [])
    no_kills = not mob_lv
    # nearby non-objective mobs only matter where you cannot pick your fights: escorts and pure object/delivery quests
    # only the monsters we fight count. Escorts: the ambushers are the local mobs, so use the area's level.
    around = (d - allow) if d and re.search(r'[Ee]scort|[Pp]rotect|[Dd]efend', txt) else 0
    safe = max(q.get('requiredLevel') or 1, gate - allow, around)
    nkill = len({m.get('kind') for m in objs if not m.get('obj')})
    pool[qid] = dict(name=q.get('name'), ql=lvl, xp=xp, safe=safe, mob=(min(mob_lo) if mob_lo else None),
                     nk=nkill, pre=[str(p) for p in (q.get('preQuestSingle') or []) + (q.get('preQuestGroup') or [])],
                     zone=qdb.zname(sb[0][3][0]) if sb[0][3] else '?')

def add(xpv):
    global L
    while xpv > 0:
        lv = int(L); need = xpmath.XP_TO_NEXT[lv] * (1 - (L - lv))
        if xpv >= need: xpv -= need; L = lv + 1.0
        else: L += xpv / xpmath.XP_TO_NEXT[lv]; xpv = 0

grind = {}
log = []
while L < END:
    avail = [k for k, v in pool.items() if v['safe'] <= int(L) and all(p in done for p in v['pre'])]
    if not avail:
        lv = int(L)
        per = xpmath.mob_xp(lv, max(1, lv - 1))
        add(per * 10); grind[lv] = grind.get(lv, 0) + 10 * GRIND_MIN_PER_KILL
        continue
    k = max(avail, key=lambda k: pool[k]['xp'])
    v = pool.pop(k); done.add(k)
    qx = xpmath.quest_xp(int(L), v['ql'], v['xp'])
    kx = v['nk'] * KILLS_PER_OBJ * xpmath.mob_xp(int(L), v['mob']) if v['mob'] else 0
    log.append((round(L, 2), k, v['name'], v['zone'], v['ql'], v['safe'], int(qx), int(kx)))
    add(qx + kx)

if LIST:
    for r in log: print(*r)
print('reached', round(L, 2), 'quests used', len(log))
print('unavoidable grind minutes by level:', {k: round(v) for k, v in sorted(grind.items())}, 'total', round(sum(grind.values())))
from collections import Counter
print('quests by zone:', Counter(r[3] for r in log).most_common(15))
