"""Remaining-quest pool across all zones for a faction: quests not used in any guide yet,
bucketed by real danger (tools/danger.py). Answers "where is the next safe XP?".

Usage: python -I pool.py <A|H> <maxDanger> [radius]
"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb, danger, zone_report

fac, mx = sys.argv[1], int(sys.argv[2])
r = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
used = set()
for f in glob.glob(os.path.join(qdb.ROOT, 'guides', 'src', '*.txt')):
    used |= set(re.findall(r'\.(?:accept|turnin|complete) (\d+)', open(f, encoding='utf-8').read()))
ZONES = [1, 3, 4, 8, 10, 11, 12, 14, 15, 16, 17, 28, 33, 36, 38, 40, 44, 45, 46, 47, 51, 85, 130, 139,
         141, 148, 215, 267, 331, 357, 361, 400, 405, 406, 440, 490, 618, 1377, 16591, 16606, 16651]
rows = []
seen = set()
for z in ZONES:
    for qid, q, g in zone_report.quests_in_zone(fac, z):
        if qid in used or qid in seen: continue
        seen.add(qid)
        if q.get('requiredClasses') or q.get('requiredSkill') or (q.get('specialFlags') or 0) & 1: continue
        if qdb.is_dungeon_quest(q): continue
        lvl, xp = qdb.quest_xp(qid)
        if not xp: continue
        d, el = danger.danger(q, fac, r)
        if d <= mx and (q.get('requiredLevel') or 0) <= mx + 2:
            hard_el = [e for e in el if not re.search(r'(\d+)$', e) or int(re.search(r'(\d+)$', e).group(1)) > d]
            rows.append((d, qdb.zname(z), int(qid), q.get('name'), xp, q.get('requiredLevel'), q.get('questLevel')))
rows.sort()
from collections import defaultdict
byzone = defaultdict(int)
for d, zn, qid, name, xp, rq, ql in rows:
    print(f"d{d:2d} {zn[:18]:18s} {qid:6d} {name[:40]:40s} q{ql} r{rq} xp{xp}")
    byzone[zn] += xp
print('--- XP by zone:', sorted(byzone.items(), key=lambda x: -x[1]))
print('total', sum(byzone.values()))
