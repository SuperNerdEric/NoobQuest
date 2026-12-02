"""Simulate an RXP guide source: level estimate, travel time, quest log, safety.

Usage: python -I sim.py <guide_src.txt> [--start LEVEL[.frac]] [--race Human] [--class Warrior]
       [--csv out.csv]
Guide source = RXP guide text plus optional sim comments (stripped on packaging):
  --sim kills=<n>        override objective kill count for the following .complete
  --sim grind=<minutes>  explicit grind/kill-on-the-way minutes at this point
  --sim skip             ignore XP of the step (e.g. optional elite)
  --sim mounted          from here on travel at mount speed
Model (see PROGRESS.md): quest XP w/ classic penalty; mob XP Forever formula; objective kills
from objectivesText numbers (default 8, drops x1.7); travel = straight-line * 1.35 / speed;
en-route kills: 0.6 mob per travel-minute at (level-3); same-zone .goto only (zone changes use
--sim travel=<min> or .fly/.hs steps).
"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb, xpmath

RUN, MOUNT = 7.0, 11.2
FAC = 'A'
CAL = []
SRC = {'quest': 0, 'kill': 0, 'enroute': 0, 'grind': 0}
DETOUR = 1.35
ENROUTE_PER_MIN = 0.6
KILL_TIME_MIN = 0.45     # minutes per objective kill incl. looting/regen
SAFE_MARGIN = 3
KILL_SCALE = float(os.environ.get('SIM_KILL_SCALE', '0.85'))


def zone_bounds():
    s = open(os.path.join(qdb.ADDONS, 'ShortestPathForever', 'Data', 'Zones.lua'), encoding='utf-8').read()
    b = {}
    for m in re.finditer(r'\[(\d+)\] = \{[^}]*?minX = (-?\d+), minY = (-?\d+), maxX = (-?\d+), maxY = (-?\d+)', s):
        b[int(m.group(1))] = tuple(int(m.group(i)) for i in range(2, 6))
    return b


BOUNDS = zone_bounds()


def yards(m, a, b):
    bb = BOUNDS.get(m)
    if not bb: return None
    minX, minY, maxX, maxY = bb
    dx = (a[0] - b[0]) / 100 * (maxY - minY)
    dy = (a[1] - b[1]) / 100 * (maxX - minX)
    return math.hypot(dx, dy)


AREA_OF = {}
for _a, _u in qdb.UIMAP.items():
    AREA_OF.setdefault(_u, _a)


CTX = {'race': 'Human', 'class': 'WARRIOR', 'faction': 'Alliance'}


def applies(text, level):
    """Port of RXPGuides GuideLoader.lua applies(): '/' = OR, space = AND, '!' = NOT."""
    def parse(t):
        t = re.sub(r'(!?)\(\s*(.*?)\s*\)', lambda m: CTX['class'] if parse(m.group(2)) != (m.group(1) == '!') else 'NULL', t)
        for alt in t.split('/'):
            ok = True
            for e in re.findall(r'!?[A-Za-z0-9]+', alt):
                neg = e.startswith('!'); e = e.lstrip('!')
                if e == 'Undead': e = 'Scourge'
                lv = int(e) if e.isdigit() else 0xfff
                hit = (e.upper() == CTX['class'] or e == CTX['race'] or e == CTX['faction']
                       or level >= lv or e.upper() == 'CLASSIC')
                if hit == neg:
                    ok = False; break
            if ok:
                return True
        return False
    return parse(text)


def obj_count(q, idx, nobj):
    nums = []
    for t in q.get('objectivesText') or []:
        nums += [int(x) for x in re.findall(r'(\d+)\s+[A-Z]', t or '') if 0 < int(x) <= 40]
    if idx and len(nums) >= idx and nobj > 1:
        return nums[idx - 1]
    if nums and nobj <= 1:
        return nums[0] if len(nums) == 1 else max(nums)
    return 8 if nobj <= 1 else 6


def main(argv):
    src = argv[0]
    start = 1.0; csv = None
    if '--start' in argv: start = float(argv[argv.index('--start') + 1])
    global FAC
    if '--race' in argv: CTX['race'] = argv[argv.index('--race') + 1]
    if '--class' in argv: CTX['class'] = argv[argv.index('--class') + 1].upper()
    if '--faction' in argv:
        FAC = argv[argv.index('--faction') + 1]; CTX['faction'] = 'Alliance' if FAC == 'A' else 'Horde'
    if '--csv' in argv: csv = argv[argv.index('--csv') + 1]
    p = xpmath.Player(int(start), int((start % 1) * xpmath.XP_TO_NEXT.get(int(start), 1)))
    log, warns, rows = set(), [], []
    done = set(); turned = set(); banked = {}
    step_on = True
    minutes = 0.0
    speed = RUN
    last = None  # (uiMap, (x,y))
    pending_kills = None; skip = False
    stepno = 0
    all_lines = open(src, encoding='utf-8').read().splitlines()
    skip_steps, cur = set(), 0
    for l in all_lines:
        if l.strip().startswith('step'): cur += 1
        elif l.strip().startswith('--sim') and 'skip' in l: skip_steps.add(cur)
    for ln, raw in enumerate(all_lines, 1):
        s = raw.strip()
        if s.startswith('step'):
            stepno += 1; skip = stepno in skip_steps
            m2 = re.match(r'step\s*<<\s*(.*)', s)
            step_on = applies(m2.group(1), p.level) if m2 else True
            continue
        if not step_on:
            continue
        if ' << ' in s and not s.startswith('--'):
            body, cond = s.rsplit(' << ', 1)
            if not applies(cond, p.level):
                continue
            s = body.strip()
        if s.startswith('--sim'):
            for k, v in re.findall(r'(\w+)(?:=([\d.]+))?', s[5:]):
                if k == 'kills': pending_kills = int(float(v))
                elif k == 'skip': skip = True
                elif k == 'mounted': speed = MOUNT
                elif k == 'grind':
                    mins = float(v); minutes += mins
                    n = mins / KILL_TIME_MIN
                    p.add(int(n * xpmath.mob_xp(p.level, max(1, p.level - SAFE_MARGIN))))
                elif k == 'travel':
                    minutes += float(v); last = None
            continue
        m = re.match(r'\.goto\s+(\d+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)', s)
        mw = re.match(r'\.goto\s+(\d+)/\d+\s*,\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)', s)
        if mw and int(mw.group(1)) in BOUNDS:
            u = int(mw.group(1)); minX, minY, maxX, maxY = BOUNDS[u]
            wy, wx = float(mw.group(2)), float(mw.group(3))
            m = None
            cur = (u, ((maxY - wy) / (maxY - minY) * 100, (maxX - wx) / (maxX - minX) * 100))
        elif m:
            cur = (int(m.group(1)), (float(m.group(2)), float(m.group(3))))
        if m or (mw and int(mw.group(1)) in BOUNDS):
            if last and last[0] == cur[0]:
                d = yards(cur[0], last[1], cur[1]) or 0
                tmin = d * DETOUR / speed / 60
                minutes += tmin
                if p.level >= 6:
                    _x = int(tmin * ENROUTE_PER_MIN * xpmath.mob_xp(p.level, max(1, p.level - SAFE_MARGIN))); SRC['enroute'] += _x; p.add(_x)
            if last and last[0] != cur[0]: banked.clear()
            last = cur; continue
        mx = re.match(r'\.xp\s+(\d+)(?:\+(\d+))?\s*>>', s)
        if mx:
            tgt = int(mx.group(1)) + (int(mx.group(2) or 0) / xpmath.XP_TO_NEXT.get(int(mx.group(1)), 1))
            CAL.append((ln, round(tgt, 2), round(p.flevel, 2)))
            continue
        m = re.match(r'\.(accept|turnin|complete)\s+(\d+)(?:\s*,\s*(\d+))?', s)
        if not m:
            if re.match(r'\.(hs|fly)\b', s):
                minutes += 2.5; last = None
            continue
        act, qid = m.group(1), m.group(2)
        q = qdb.Q.get(qid, {})
        name = q.get('name', '?')
        if act == 'accept':
            log.add(qid)
            if len(log) > 40: warns.append(f'L{ln}: quest log {len(log)} > 40 at accept {qid} {name}')
            if (q.get('requiredLevel') or 0) > p.level:
                warns.append(f'L{ln}: {qid} {name} needs level {q.get("requiredLevel")}, est {p.flevel:.2f}')
            if qdb.is_dungeon_quest(q):
                warns.append(f'L{ln}: {qid} {name} is a DUNGEON quest')
        elif act == 'complete':
            idx = int(m.group(3)) if m.group(3) else 1
            key = (qid, idx)
            allm = qdb.objective_mobs(q)
            mobs = [mm for mm in allm if not mm.get('obj') and mm.get('maxL') and FAC not in (mm.get('friendly') or '')]
            area = AREA_OF.get(last[0]) if last else None
            local = [mm for mm in mobs if mm.get('loc') and mm['loc'][0] == area]
            if local: mobs = local
            normal = [mm for mm in mobs if mm.get('rank') in (None, 'normal', 'rare')]
            if normal and len(normal) < len(mobs) and all(mm['kind'].startswith('drop') for mm in mobs):
                mobs = normal
            if any(mm['kind'].startswith('drop') for mm in mobs) and len(mobs) > 1:
                lo = min(mm['maxL'] for mm in mobs)
                mobs = [mm for mm in mobs if mm['maxL'] <= lo + 2]
            if key in done: mobs = []
            done.add(key)
            nobj = len({mm['kind'] if not mm['kind'].startswith('drop') else mm['kind'] for mm in allm}) or 1
            if mobs and not skip:
                hi = max(mm['maxL'] for mm in mobs)
                elite = any(mm.get('rank') in ('elite', 'rare-elite', 'boss') for mm in mobs)
                marg = 0 if p.level < 6 else 1 if p.level < 8 else 2 if p.level < 10 else SAFE_MARGIN
                if hi > p.level - marg:
                    warns.append(f'L{ln}: SAFETY {qid} {name}: mobs up to L{hi}, est player {p.flevel:.2f} (want <= {p.level - marg})')
                if elite:
                    warns.append(f'L{ln}: ELITE mobs in {qid} {name} (mark #optional / --sim skip)')
                n = pending_kills if pending_kills is not None else obj_count(q, idx, nobj)
                if any(mm['kind'].startswith('drop') for mm in mobs) and pending_kills is None:
                    n = int(n * 1.7)
                ids = [mm['id'] for mm in mobs]
                have = max([banked.get(i, 0) for i in ids] + [0])
                need = max(0, n - have)
                for i in ids: banked[i] = max(0, banked.get(i, 0) - n) + need if False else banked.get(i, 0) + need
                n = need * KILL_SCALE
                avg = sum((mm['minL'] + mm['maxL']) / 2 for mm in mobs) / len(mobs)
                per = xpmath.mob_xp(p.level, int(round(avg)))
                p.add(int(per * n)); SRC['kill'] += int(per * n); minutes += n * KILL_TIME_MIN
            pending_kills = None
        elif act == 'turnin':
            log.discard(qid)
            if not skip and qid not in turned:
                turned.add(qid)
                ql, xp = qdb.quest_xp(qid)
                if xp:
                    _x = xpmath.quest_xp(p.level, ql or q.get('questLevel') or p.level, xp); SRC['quest'] += _x; p.add(_x)
        rows.append((ln, stepno, act, qid, name, round(p.flevel, 2), len(log), round(minutes)))
    for r in rows[-1:]:
        print(f'END: level {r[5]}  log {r[6]}  ~{r[7]} min ({r[7]/60:.1f} h)')
    print('XP sources:', SRC)
    if CAL: print('CAL (line, guide target, sim):', CAL)
    for w in warns: print('WARN', w)
    if csv:
        with open(csv, 'w', encoding='utf-8') as f:
            f.write('line,step,action,quest,name,level,log,minutes\n')
            for r in rows: f.write(','.join(str(x).replace(',', ' ') for x in r) + '\n')


if __name__ == '__main__':
    main(sys.argv[1:])
