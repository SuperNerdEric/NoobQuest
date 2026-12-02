"""Unused quests in a level window with objective mob levels and elite-pack proximity (yards).
Usage: python -I pool2.py <A|H> <minQL> <maxQL> <maxReqLevel> [zoneIds,comma]"""
import sys, re, glob, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb, zone_report, sim
fac, lo, hi, mr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
zones = [int(z) for z in sys.argv[5].split(',')] if len(sys.argv) > 5 else [int(z) for z in qdb.ZONE]
used = set()
for f in glob.glob(os.path.join(qdb.ROOT, 'guides', 'src', '*.txt')):
    used |= set(re.findall(r'\.(?:accept|turnin|complete) (\d+)', open(f, encoding='utf-8').read()))
UI = {v: k for k, v in {}.items()}
def uimap(z):
    return qdb.UIMAP.get(z)
ELITES = {}
for k, v in qdb.N.items():
    if v.get('rank') in (1, 2, 3) and not qdb.npc_friendly(int(k), 'H' if fac == 'H' else 'A'):
        for z, x, y in qdb.spawn_list(v):
            ELITES.setdefault(z, []).append((x, y, v.get('name'), v.get('minLevel')))
seen = set()
for z in zones:
    try: qs = zone_report.quests_in_zone(fac, z)
    except Exception: continue
    for qid, q, g in qs:
        if qid in used or qid in seen: continue
        seen.add(qid)
        if q.get('requiredClasses') or q.get('requiredSkill') or qdb.is_dungeon_quest(q): continue
        lvl, xp = qdb.quest_xp(qid)
        if not xp or not (lo <= lvl <= hi) or (q.get('requiredLevel') or 0) > mr: continue
        sb = qdb.giver_locs(q.get('startedBy'))
        if sb and sb[0][2] == 'Flesh Eater': continue
        objs = qdb.objective_mobs(q)
        pts = []
        for m in objs:
            e = (qdb.O if m.get('obj') else qdb.N).get(str(m.get('id')))
            if e: pts += qdb.spawn_list(e)
        el50 = set()
        for pz, px, py in pts[:80]:
            u = uimap(pz)
            for ex, ey, en, elv in ELITES.get(pz, []):
                if u and abs(ex - px) < 6 and abs(ey - py) < 6:
                    d = sim.yards(u, (px, py), (ex, ey))
                    if d is not None and d < 50: el50.add(f'{en}{elv}')
        ol = [(m.get('name'), m.get('minL'), m.get('maxL'), (m.get('rank') or '')[:1]) for m in objs][:3]
        print(f"{qdb.zname(z)[:10]:10s} {int(qid):6d} {q['name'][:28]:28s} q{lvl} r{q.get('requiredLevel')} xp{xp} pre{q.get('preQuestSingle') or q.get('preQuestGroup')} S{[(g[2][:14], g[3]) for g in sb][:1]} O{ol} EL50{sorted(el50)[:3]}")
