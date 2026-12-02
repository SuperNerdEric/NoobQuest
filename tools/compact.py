"""Compact one-line-per-quest listing. Usage: compact.py <A|H> <zoneId> <maxQuestLevel> [race]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb, zone_report
fac, z, mx = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
race = sys.argv[4] if len(sys.argv) > 4 else None
rows = zone_report.quests_in_zone(fac, z)
rows.sort(key=lambda r: ((r[1].get('questLevel') or 0), int(r[0])))
for qid, q, g in rows:
    if (q.get('questLevel') or 0) > mx or q.get('requiredClasses') or q.get('requiredSkill'): continue
    if race and not qdb.for_faction(q, fac, race): continue
    if (q.get('specialFlags') or 0) & 1 or qdb.is_dungeon_quest(q): continue
    lvl, xp = qdb.quest_xp(qid)
    st = ';'.join(f"{x[2]}@{x[3][1]},{x[3][2]}" + ('' if x[3][0] == z else '/' + qdb.zname(x[3][0])) for x in g if x[3])
    en = ';'.join(f"{x[2]}@{x[3][1]},{x[3][2]}" + ('' if x[3][0] == z else '/' + qdb.zname(x[3][0])) for x in qdb.giver_locs(q.get('finishedBy')) if x[3])
    mobs = qdb.objective_mobs(q)
    ms = ' '.join(f"{m['name']}[{m.get('minL')}-{m.get('maxL')}{'E' if m.get('rank') in ('elite','rare-elite','boss') else ''}]@{m['loc'][1]},{m['loc'][2]}" + ('' if m['loc'][0]==z else '/'+qdb.zname(m['loc'][0]))
                  for m in mobs[:4] if not m.get('obj') and m.get('loc') and fac not in (m.get('friendly') or ''))
    os_ = ' '.join(f"obj:{m['name']}@{m['loc'][1]},{m['loc'][2]}" for m in mobs[:3] if m.get('obj') and m.get('loc'))
    pre = q.get('preQuestSingle') or q.get('preQuestGroup') or ''
    print(f"{qid}|{q.get('name')}|q{q.get('questLevel')} r{q.get('requiredLevel')}|xp{xp}|S:{st}|E:{en}|{ms} {os_}|pre{pre}|nx{q.get('nextQuestInChain') or ''}")
