"""Per-zone quest research report.

Usage: python -I zone_report.py <A|H> <zoneId> [zoneId...]
Writes notes/zones/<A|H>_<zoneId>_<name>.md listing every quest available to the faction
whose giver stands in (or whose zoneOrSort is) the zone: XP, levels, givers/enders with
coords, objective mobs with levels/rank, chain links, dungeon/elite/class flags.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb


def quests_in_zone(fac, zid):
    out = []
    for qid, q in qdb.Q.items():
        if not qdb.for_faction(q, fac):
            continue
        z = q.get('zoneOrSort') or 0
        givers = qdb.giver_locs(q.get('startedBy'))
        gz = {g[3][0] for g in givers if g[3]}
        if z == zid or zid in gz:
            out.append((qid, q, givers))
    return out


def fmt_loc(l):
    return f"{qdb.zname(l[0])} {l[1]},{l[2]}" if l else '?'


def report(fac, zid):
    rows = quests_in_zone(fac, zid)
    def sk(r):
        q = r[1]
        return (q.get('questLevel') or 0, q.get('requiredLevel') or 0, int(r[0]))
    rows.sort(key=sk)
    L = [f"# {fac} quests: {qdb.zname(zid)} ({zid}) — {len(rows)} quests\n"]
    for qid, q, givers in rows:
        lvl, xp = qdb.quest_xp(qid)
        flags = []
        if qdb.is_dungeon_quest(q): flags.append('DUNGEON')
        if q.get('requiredClasses'): flags.append('CLASS:%d' % q['requiredClasses'])
        if q.get('requiredSkill'): flags.append('PROF')
        if (q.get('specialFlags') or 0) & 1: flags.append('REPEAT')
        if q.get('requiredRaces') and q['requiredRaces'] not in (qdb.ALLIANCE_MASK, qdb.HORDE_MASK, 77, 178):
            flags.append('RACE:%d' % q['requiredRaces'])
        mobs = qdb.objective_mobs(q)
        if any(m.get('rank') in ('elite', 'rare-elite', 'boss') for m in mobs): flags.append('ELITE')
        L.append(f"## {qid} {q.get('name')}  [ql {q.get('questLevel')} req {q.get('requiredLevel')}]"
                 f" xp={xp} {' '.join(flags)}")
        L.append("- start: " + '; '.join(f"{g[2]}({g[0]} {g[1]}) @ {fmt_loc(g[3])}" for g in givers))
        L.append("- end: " + '; '.join(f"{g[2]} @ {fmt_loc(g[3])}" for g in qdb.giver_locs(q.get('finishedBy'))))
        for t in (q.get('objectivesText') or [])[:2]:
            L.append(f"- obj: {t[:200]}")
        for m in mobs[:8]:
            if m.get('obj'):
                L.append(f"  - {m['kind']}: object {m['name']} @ {fmt_loc(m.get('loc'))}")
            else:
                L.append(f"  - {m['kind']}: {m['name']} L{m.get('minL')}-{m.get('maxL')} "
                         f"{m.get('rank') or ''} @ {fmt_loc(m.get('loc'))}")
        chain = []
        for k in ('preQuestSingle', 'preQuestGroup', 'nextQuestInChain', 'childQuests',
                  'exclusiveTo', 'breadcrumbForQuestId', 'breadcrumbs'):
            if q.get(k): chain.append(f"{k}={q[k]}")
        if chain: L.append("- chain: " + ' '.join(chain))
        L.append('')
    os.makedirs(os.path.join(qdb.ROOT, 'notes', 'zones'), exist_ok=True)
    fn = os.path.join(qdb.ROOT, 'notes', 'zones',
                      f"{fac}_{zid}_{qdb.zname(zid).replace(' ', '_')}.md")
    open(fn, 'w', encoding='utf-8').write('\n'.join(L))
    return fn, len(rows)


if __name__ == '__main__':
    fac = sys.argv[1]
    for z in sys.argv[2:]:
        print(*report(fac, int(z)))
