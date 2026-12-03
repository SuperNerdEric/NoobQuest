"""Saved Wowhead Forever quest pages (quest-<id>.html, ~2.7 MB each, mostly site chrome) -> plain text.

Pulls only the page's standard sections, without filtering their content:
  - title, Quick Facts, Series
  - the quest text block (objective text, the icon list of required items/kills, provided items)
  - the map pins (Mapper JSON: start / end / objective points, one coord + spawn count each)
  - Description / Progress / Completion / Rewards / Gains
  - XP from the page's scaling-reward data (base XP per level and the Forever multiplier)
  - every comment and reply (All eras), with rating, date and author

Writes wowhead/quests/<id>.txt and wowhead/xp.json ({id: {name, level, xp, mult, gain}}).

  python tools/wowhead_extract.py <folder with quest-*.html> [--only id,id]
"""
import glob, html, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'wowhead', 'quests')
DEC = json.JSONDecoder()


def text_of(fragment):
    s = re.sub(r'<script\b.*?</script>', '', fragment, flags=re.S)
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'</(li|tr|p|div|h\d)>', '\n', s)
    s = re.sub(r'<h2[^>]*>', '\n## ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s).replace('\xa0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n', s)
    return s.strip()


def js_value(s, marker):
    i = s.find(marker)
    if i < 0: return None
    try: return DEC.raw_decode(s, i + len(marker))[0]
    except ValueError: return None


def one_line(s):
    return re.sub(r'\s+', ' ', s).strip()


def extract(path):
    qid = int(re.search(r'quest-(\d+)\.html$', path).group(1))
    s = open(path, encoding='utf-8', errors='replace').read()
    out = []
    a = s.find('<div class="text">')
    m = re.search(r'<h1 class="heading-size-1">(.*?)</h1>', s[a:] if a >= 0 else s, re.S)
    name = text_of(m.group(1)) if m else '?'
    out.append(f'# Quest {qid}: {name}')
    out.append(f'https://www.wowhead.com/forever/quest={qid}')
    if re.search(r"Quest #\d+ doesn't exist", s):   # Wowhead has no Forever page: it shows a quest search instead
        out.append("\nWowhead Forever has no page for this quest (\"doesn't exist. It may have been removed from the game\").")
        os.makedirs(OUT, exist_ok=True)
        open(os.path.join(OUT, f'{qid}.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
        return qid, {'name': None, 'missing': True}

    m = re.search(r'<div id="infobox-contents-0">(.*?)</div>\s*<script', s, re.S)
    if m: out.append('Quick facts: ' + ' | '.join(l for l in text_of(m.group(1)).split('\n') if l.strip()))
    m = re.search(r'<table class="series">(.*?)</table>', s, re.S)
    if m:
        rows = re.findall(r'<tr><th>(.*?)</th><td>(.*?)</td></tr>', m.group(1), re.S)
        out.append('Series: ' + ' '.join(f'{text_of(n)} {one_line(text_of(t))}' for n, t in rows))
    for hdr in ('Requires', 'Unlocks On Accept', 'Opens Quest', 'Closes Quests', 'Requires One of'):
        m = re.search(r'<th[^>]*>' + re.escape(hdr) + r'</th>.*?<td>(.*?)</td></tr>', s, re.S)
        if m:
            t = one_line(text_of(m.group(1)))
            if t: out.append(f'{hdr}: {t}')

    if a >= 0:
        b = s.find('<h2 class="heading-size-3">Gains</h2>', a)
        b2 = s.find('<div id="quest-reward-slider"', a)
        end = min(x for x in (b2, s.find('completion-macro', a), a + 400000) if x > 0)
        seg = s[a:end]
        seg = re.sub(r'<script type="application/json"[^>]*>.*?</script>', '', seg, flags=re.S)
        mapper = js_value(seg, 'new Mapper(')
        seg_text = re.sub(r'<div id="lksjdowlha">.*?<div style="clear: left"></div>', '\n[map]\n', seg, flags=re.S)
        body = text_of(re.sub(r'<h1[^>]*>.*?</h1>', '', seg_text, count=1, flags=re.S))
        body = body.replace('Open in Experience Calculator', '')
        parts = body.split('[map]')
        out.append('\n## Quest text\n' + parts[0].strip())
        if mapper:
            out.append('\n## Map pins (wowhead)')
            for zid, z in (mapper.get('objectives') or {}).items():
                for lvl in z.get('levels') or []:
                    for p in lvl:
                        kind = {1: 'npc', 2: 'object', 3: 'item'}.get(p.get('type'), str(p.get('type')))
                        c = p.get('coord') or []
                        c = c if len(c) >= 2 else ['?', '?']
                        n = len(p.get('coords') or [])
                        out.append(f"- {z.get('zone')} [{zid}]: {p.get('point')} {kind} {p.get('id')} \"{p.get('name')}\" "
                                   f"at {c[0]},{c[1]} ({n} spawn{'s' if n != 1 else ''})")
            if mapper.get('missing'): out.append(f"- (wowhead: {mapper['missing']} objective(s) not mapped)")
        if len(parts) > 1: out.append('\n' + parts[1].strip())

    xp = js_value(s, 'WH.Wow.Quest.setupScalingRewards(')
    gq = js_value(s, '$.extend(g_quests[' + str(qid) + '], ')
    rec = {'name': name}
    if gq:
        rec['level'] = gq.get('level'); rec['reqlevel'] = gq.get('reqlevel')
        if gq.get('xp') is not None: rec['xp'] = gq['xp']
    if xp and xp.get('xp'):
        lv = xp['xp'].get('levels') or {}
        rec['mult'] = xp['xp'].get('multiplier')
        if lv:
            k = min(lv, key=lambda v: int(v)); rec['xpAtLevel'] = [int(k), lv[k]]
    m = re.search(r'<div id="quest-reward-xp">([\d,]+) experience', s)
    if m: rec['gain'] = int(m.group(1).replace(',', ''))
    out.append(f"\nXP data: {json.dumps(rec)}")

    com = js_value(s, 'var lv_comments0 = ')
    out.append(f'\n## Comments ({len(com or [])})')

    def emit(c, ind):
        flags = []
        if c.get('deleted'): flags.append('deleted')
        if c.get('outofdate'): flags.append('out of date')
        hdr = f"{ind}[{c.get('rating', 0):+d}] {str(c.get('date') or c.get('creationdate') or '')[:10]} {c.get('user') or c.get('username') or ''}" + (f" ({', '.join(flags)})" if flags else '')
        body = (c.get('body') or '').replace('\r', '').strip()
        out.append(hdr + ': ' + body.replace('\n', '\n' + ind + '  '))
        for r in c.get('replies') or []: emit(r, ind + '    > ')
    for c in com or []: emit(c, '')
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, f'{qid}.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    return qid, rec


def main():
    src = sys.argv[1]
    only = None
    if '--only' in sys.argv: only = set(sys.argv[sys.argv.index('--only') + 1].split(','))
    files = sorted(glob.glob(os.path.join(src, 'quest-*.html')))
    if only: files = [f for f in files if re.search(r'quest-(\d+)', f).group(1) in only]
    xpath = os.path.join(ROOT, 'wowhead', 'xp.json')
    allxp = json.load(open(xpath)) if os.path.exists(xpath) and only else {}
    with ProcessPoolExecutor() as ex:
        for qid, rec in ex.map(extract, files, chunksize=8):
            allxp[str(qid)] = rec
    rows = [f'"{k}": {json.dumps(allxp[k])}' for k in sorted(allxp, key=int)]
    open(xpath, 'w').write('{\n' + ',\n'.join(rows) + '\n}\n')
    print(len(files), 'pages ->', OUT)


if __name__ == '__main__':
    main()
