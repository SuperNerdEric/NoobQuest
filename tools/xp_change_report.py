"""Quest XP before/after report: compares the final XP (base x Forever multiplier) the router uses in
data/questdb_{H,A}.json at a git revision (default HEAD) with the working tree, ordered by % change.
Usage: python tools/xp_change_report.py [rev] > notes/wowhead_review/xp_changes.md"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rev=None):
    out = {}
    for f in 'HA':
        path = f'data/questdb_{f}.json'
        raw = subprocess.check_output(['git', 'show', f'{rev}:{path}'], cwd=ROOT) if rev else open(os.path.join(ROOT, path), 'rb').read()
        for k, q in json.loads(raw).items():
            x = q.get('xp') or {}
            out[k] = (q.get('name'), q.get('questLevel'), x.get('base'), x.get('source'))
    return out


def main():
    rev = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
    old, new = load(rev), load()
    rows = []
    for k, (name, lvl, xp, src) in new.items():
        o = old.get(k)
        ox, osrc = (o[2], o[3]) if o else (None, None)
        if xp and ox != xp:
            pct = (xp - ox) / ox * 100 if ox else None
            rows.append((pct, int(k), name, lvl, ox, xp, osrc))
    rows.sort(key=lambda r: (r[0] is not None, -abs(r[0] or 0), r[1]))
    p = print
    p('# Quest XP changes from the Wowhead Forever pages (2026-12-03)\n')
    p(f'Final XP the router uses (base x Forever multiplier), {rev} -> now, largest % change first. {len(rows)} of '
      f'{len(new)} quests changed. Source: `wowhead/xp.json` -> `data/wowhead_forever_xp.json` -> '
      '`tools/build_questdb.py` (finalize_xp). "Old source" is where the old number came from.\n')
    p('| % change | Quest | Name | Level | Before | After | Old source |')
    p('|---:|---:|---|---:|---:|---:|---|')
    for pct, k, name, lvl, ox, xp, osrc in rows:
        p(f"| {'new' if pct is None else '%+.1f%%' % pct} | {k} | {name} | {lvl} | {ox} | {xp} | {osrc} |")


if __name__ == '__main__':
    main()
