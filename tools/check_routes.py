"""Replay precomputed routes and check every accept against what the game would offer at that point, by Questie's
rules (QuestieDB.IsDoable as exported in questdb's 'gate' + prerequisites), its Forever blacklist
(data/questie_runtime.json) and the quest's required level.

Usage: python -I tools/check_routes.py [route files...]   (default: every data/route_[HA]_*.json)
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RT = json.load(open(os.path.join(ROOT, 'data', 'questie_runtime.json'), encoding='utf-8'))
DB = {}


def problems(q, done, active, level):
    out = []
    qid = str(q['id'])
    if qid in RT['hidden']: out.append('Questie blacklist')
    if int(level + 1e-9) < (q['requiredLevel'] or 1): out.append(f"level {level:.2f} < required {q['requiredLevel']}")
    g = q.get('gate') or {}
    alt = g.get('altFor') or {}
    for p in q['prereqAll']:
        if p not in done and not any(a in done for a in alt.get(str(p), [])): out.append(f'prereq {p} not done')
    if q['prereqAny'] and not any(p in done for p in q['prereqAny']): out.append(f"none of {q['prereqAny']} done")
    out += [f'closed by completed {x}' for x in g.get('blockDone') or [] if x in done]
    out += [f'closed while {x} is in the log' for x in g.get('blockActive') or [] if x in active]
    if g.get('needActive') and g['needActive'] not in active: out.append(f"parent {g['needActive']} not in the log")
    if g.get('needStarted') and g['needStarted'] not in done and g['needStarted'] not in active:
        out.append(f"needs {g['needStarted']} started")
    return out


def check(path):
    r = json.load(open(path))
    fac = r['faction']
    if fac not in DB: DB[fac] = {int(k): v for k, v in json.load(open(os.path.join(ROOT, 'data', f'questdb_{fac}.json'))).items()}
    Q = DB[fac]
    done, active, bad = set(), set(), []
    # rows in the addon's EQ.Route format (eq_src/Simulate.lua): [1] step code, [2] quest, [6] level, [12] run's quests
    CODE = {1: 'accept', 3: 'turnin', 9: 'abandon', 10: 'dungeon'}
    steps = [{'type': CODE.get(x[0]), 'quest': x[1], 'level': x[5],
              'questIds': x[11] if x[0] == 10 and len(x) > 11 and isinstance(x[11], list) else []} for x in r['rows']]
    for s in steps:
        t = s['type']
        if t == 'accept':
            q = Q.get(s['quest'])
            if q is None: bad.append((s['quest'], s.get('name'), s['level'], ['not in questdb (hidden?)']))
            else:
                p = problems(q, done, active, s['level'])
                if p: bad.append((s['quest'], q['name'], s['level'], p))
            active.add(s['quest'])
        elif t == 'turnin':
            active.discard(s['quest']); done.add(s['quest'])
        elif t == 'abandon':
            active.discard(s['quest'])
        elif t == 'dungeon':
            for x in s.get('questIds') or []:
                if Q.get(x, {}).get('endInDungeon'): active.discard(x); done.add(x)
    return r, bad


def main():
    files = sys.argv[1:] or sorted(f for f in glob.glob(os.path.join(ROOT, 'data', 'route_*.json'))
                                    if re.search(r'route_[HA]_[A-Za-z]+(_D)?\.json$', f))
    total = 0
    for f in files:
        r, bad = check(f)
        total += len(bad)
        print(f"{os.path.basename(f)}: {r['hours']:.1f} h, {len(bad)} accepts not offered")
        for qid, name, lv, p in bad[:8]: print(f'   {qid} {name} @L{lv}: ' + '; '.join(p))
    print('total', total)


if __name__ == '__main__':
    main()
