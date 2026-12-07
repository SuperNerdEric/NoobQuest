"""Coverage audit: quests that fit the routing rules at some level our guides pass through, but no guide uses.

Rules (defaults match the user's spec; override with --above N --below N --guard YARDS):
  every monster we must fight is at most `above` levels over the player (0 = our level or lower)
  and at least `below` levels under... no lower than player-`below` (default 8: farther below is too easy/low XP)
  hostile monsters within `guard` yards of an objective count as monsters we must fight
  elites disqualify only when the target is elite, or 2+ elites / an elite boss sit within `guard` yards
Usage: python -I audit.py <A|H> <fromLevel> <toLevel> [--above 0] [--below 8] [--guard 15]
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb, xpmath

args = sys.argv[1:]
def opt(name, d):
    return float(args[args.index(name) + 1]) if name in args else d
fac, lo, hi = args[0], float(args[1]), float(args[2])
ABOVE, BELOW, GUARD = opt('--above', 0), opt('--below', 8), opt('--guard', 30)
T = json.load(open(os.path.join(qdb.ROOT, 'data', f'questdb_{fac}.json')))

used = set()
for f in glob.glob(os.path.join(qdb.ROOT, 'guides', 'src', '*.txt')):
    used |= set(re.findall(r'\.(?:accept|turnin|complete) (\d+)', open(f, encoding='utf-8').read()))


def window(q):
    """(minLevel, maxLevel) at which the quest satisfies the rules, or None + reason."""
    fl = q['flags']
    if fl['dungeon'] or fl['event'] or fl.get('pvp') or fl['classQuest'] or fl['profession'] or fl['repeatable']: return None, 'excluded type'
    if fl['eliteTarget']: return None, 'elite target'
    if not q['xp']['base']: return None, 'no xp data'
    if fl['itemStarted']: return None, 'item-started'
    if fl.get('unknownObjectives'): return None, 'objective data missing'
    if q['reputation']: return None, 'reputation requirement'
    fight_hi = (q['fightLevels'] or [0, 0])[1]
    fight_lo = (q['fightLevels'] or [None, None])[0]
    close = [h for h in q['nearbyHostiles'] if h['minYards'] <= GUARD]
    elites = [h for h in close if h['rank'] in ('elite', 'rare-elite', 'boss')]
    if len(elites) >= 2 or any(h['rank'] == 'boss' for h in elites): return None, 'elites on objective'
    guards = [h for h in close if h['rank'] in ('normal', 'rare')]
    if guards:
        fight_hi = max(fight_hi, max(h['maxLevel'] or 0 for h in guards))
        gl = min(h['minLevel'] or h['maxLevel'] for h in guards)
        fight_lo = gl if fight_lo is None else min(fight_lo, gl)
    a = max(q['requiredLevel'] or 1, fight_hi - ABOVE)
    b = (fight_lo + BELOW) if fight_lo else 60
    if (q['requiredMaxLevel'] or 0) > 0: b = min(b, q['requiredMaxLevel'])
    if a > b: return None, 'window empty'
    return (a, b), ''


rows, skipped = [], {}
for qid, q in T.items():
    if qid in used: continue
    w, why = window(q)
    if not w: skipped[why] = skipped.get(why, 0) + 1; continue
    a, b = w
    if b < lo or a > hi: continue
    L = max(a, lo)
    xp = xpmath.quest_xp(int(L), q['questLevel'] or int(L), q['xp']['base'])
    s = (q['start'] or [{}])[0]; sp = (s.get('spawns') or [{}])[0]
    rows.append((a, b, int(qid), q['name'], q['zone'] if isinstance(q['zone'], str) else sp.get('zone'), xp, q['minutes'],
                 q['fightLevels'], len(q['prereqAll']) + len(q['prereqAny']), s.get('kind')))
rows.sort()
out = os.path.join(qdb.ROOT, 'notes', f'audit_{fac}_{int(lo)}-{int(hi)}.md')
with open(out, 'w', encoding='utf-8') as fh:
    fh.write(f'# Coverage audit {fac} {lo}-{hi} (above={ABOVE}, below={BELOW}, guard={GUARD}yd)\n\n')
    fh.write('| ok from | ok to | id | quest | zone | xp | min | fight | prereqs |\n|---|---|---|---|---|---|---|---|---|\n')
    for r in rows: fh.write('| ' + ' | '.join(str(x) for x in r[:9]) + ' |\n')
    fh.write(f'\nSkipped (not eligible): {skipped}\n')
from collections import Counter
print('unused eligible quests:', len(rows), 'XP total', sum(r[5] for r in rows))
print('by zone:', Counter(r[4] for r in rows).most_common(20))
print('skipped:', skipped)
print('wrote', out)
