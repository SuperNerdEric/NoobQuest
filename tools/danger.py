"""Screen a zone's quests by real danger: highest-level hostile mob near the quest giver, the
turn-in NPC and every objective location (radius in map %), plus the objective mobs themselves.

Usage: python -I danger.py <A|H> <zoneId> [maxDanger] [radius]
Prints quests sorted by danger with XP, so a route at player level L can take everything with
danger <= L-2 (or L-3). Elites/rares near a spot are reported separately (often wanderers).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb, zone_report

_cache = {}
# Critters and neutral town guards that Questie lacks faction data for (Forever-new NPCs).
IGNORE = {'Cat', 'Ratchet Enforcer', 'Booty Bay Bruiser', 'Gadgetzan Bruiser', 'Everlook Bruiser'}


def near(zone, x, y, r, fac):
    key = (zone, round(x), round(y), r, fac)
    if key not in _cache:
        _cache[key] = qdb.mobs_near(zone, x, y, r, fac)
    return _cache[key]


def danger(q, fac, r):
    spots = []
    for g in qdb.giver_locs(q.get('startedBy')) + qdb.giver_locs(q.get('finishedBy')):
        if g[3]: spots.append(g[3])
    normal_hi, elite = 0, set()
    for m in qdb.objective_mobs(q):
        if m.get('loc'): spots.append(m['loc'])
        if not m.get('obj') and m.get('maxL') and fac not in (m.get('friendly') or ''):
            if m.get('rank') in ('elite', 'rare-elite', 'boss'):
                elite.add(f"{m['name']}{m['maxL']}")
            else:
                normal_hi = max(normal_hi, m['maxL'])
    for (z, x, y) in spots:
        for name, lo, hi, rank, cnt in near(z, x, y, r, fac):
            if not hi or hi > 70 or name in IGNORE: continue
            if lo and hi - lo > 10:
                hi = lo + 2  # implausible range (scripted/quest spawn); use its low end
            if rank in ('elite', 'rare-elite', 'boss', 'rare'):
                if cnt >= 1: elite.add(f'{name}{hi}')
            elif cnt >= 2:
                normal_hi = max(normal_hi, hi)
    return normal_hi, elite


def main():
    fac, z = sys.argv[1], int(sys.argv[2])
    mx = int(sys.argv[3]) if len(sys.argv) > 3 else 99
    r = float(sys.argv[4]) if len(sys.argv) > 4 else 4.0
    rows = []
    for qid, q, g in zone_report.quests_in_zone(fac, z):
        if q.get('requiredClasses') or q.get('requiredSkill') or (q.get('specialFlags') or 0) & 1:
            continue
        if qdb.is_dungeon_quest(q):
            continue
        lvl, xp = qdb.quest_xp(qid)
        if not xp: continue
        d, el = danger(q, fac, r)
        if d <= mx:
            rows.append((d, q.get('questLevel') or 0, int(qid), q.get('name'), xp, q.get('requiredLevel'), sorted(el)))
    rows.sort()
    for d, ql, qid, name, xp, rq, el in rows:
        print(f"danger {d:2d} | q{ql} r{rq} | {qid} {name} | xp {xp}" + (f" | elites/rares: {', '.join(el)}" if el else ''))
    print('total xp', sum(r[4] for r in rows), 'quests', len(rows))


if __name__ == '__main__':
    main()
