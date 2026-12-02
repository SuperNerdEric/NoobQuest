"""Vendor ShortestPathForever (GPL-3.0-or-later) into vendor/Nav as NoobQuest's own navigation ("NoobQuestNav").

    python tools/vendor_spf.py            copy the standalone addon from the client folder, then rebrand
    python tools/vendor_spf.py --rebrand  only rebrand vendor/ in place (idempotent)

The embedded copy shares nothing with the standalone ShortestPathForever, RestedXP or TomTom, so all of them can be
installed next to NoobQuest:
 - every global it defines is renamed: the API table, frame and template names, Settings variables, key bindings,
   slash words (/nqnav, /noobquestnav), the path-data table and the SavedVariables (NoobQuestNavDB / NoobQuestNavCharDB)
 - media paths point at NoobQuest\\Nav\\media, whose art is NoobQuest's own (tools/make_media.py draws it)
 - the user-facing name is "NoobQuest Navigation" (the credits keep their original wording)
 - it never follows another guide: the RestedXP, Guidelime, Dugi and Zygor followers and the TomTom shim start off
   (and are turned off once in older saves), and it never claims /way
 - while the standalone ShortestPathForever is loaded, the embedded copy does not start and NoobQuest drives the
   standalone's API instead: two navigations would fight over the game's one map waypoint (each takes the other's
   waypoint for a player pin and stops its own guide), so only one may run
"""
import os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENDOR = os.path.join(ROOT, 'vendor')
DST = os.path.join(VENDOR, 'Nav')
SKIP_DIRS = {'.git', '.github', 'docs', 'tests', 'tools'}
KEEP_NAME = ('Data/Credits.lua', 'Libs/ForeverCore/Data/Credits.lua')   # contributors' own words stay as written

GUARD = ('-- NoobQuest: do not start this embedded copy while the standalone ShortestPathForever is loaded (it loads\n'
         '-- first via OptionalDeps). Both would drive the one map waypoint; NoobQuest uses the standalone API instead.\n'
         'if C_AddOns and C_AddOns.IsAddOnLoaded and C_AddOns.IsAddOnLoaded("ShortestPathForever") then\n'
         '\tlocal _, host = ...\n\thost.ForeverCoreHostChunks = nil\n\treturn\nend\n')
OLD_GUARD = re.compile(r'-- (?:RXPGuides_ForeverSafe|NoobQuest): do not start this embedded copy.*?\nend\n', re.S)

# (file, old, new): NoobQuest's own behaviour. Each old text must be found once, unless new is already there.
PATCHES = [
    ('Core/Core.lua', '\ttomtom = true,\n', '\ttomtom = false,   -- NoobQuest: no TomTom shim (it would define a global TomTom)\n'),
    ('Core/Core.lua', '\trestedxp = true,\n', '\trestedxp = false,   -- NoobQuest: never follows another guide\n'),
    ('Core/Core.lua', '\tguidelime = true,\n', '\tguidelime = false,\n'),
    ('Core/Core.lua', '\tfor key, value in pairs(DEFAULTS) do\n\t\tif ns.db[key] == nil then\n\t\t\tns.db[key] = value\n\t\tend\n\tend\n',
     '\t-- NoobQuest: the embedded navigation follows NoobQuest only. Saves from before this turn the guide followers and\n'
     '\t-- the TomTom shim off once; a player may still turn one back on in the settings.\n'
     '\tif ns.db.noobQuestOwnGuide == nil then\n'
     '\t\tfor _, key in ipairs({ "restedxp", "guidelime", "dugi", "zygor", "tomtom", "tomtomFollow", "tomtomArrow" }) do\n'
     '\t\t\tns.db[key] = false\n'
     '\t\tend\n'
     '\t\tns.db.noobQuestOwnGuide = 1\n'
     '\tend\n'
     '\tfor key, value in pairs(DEFAULTS) do\n\t\tif ns.db[key] == nil then\n\t\t\tns.db[key] = value\n\t\tend\n\tend\n'),
    ('Core/Way.lua', 'local function WayTaken(loggedIn)\n',
     'local function WayTaken(loggedIn)\n\tdo return true end   -- NoobQuest: /way stays with TomTom or the standalone addon; /nqnav way works\n'),
]


def rewrite(text, rel):
    t = re.sub(r'AddOns([\\/]+)ShortestPathForever([\\/]+)',
               lambda m: 'AddOns' + m.group(1) + 'NoobQuest' + m.group(1) + 'Nav' + m.group(2), text)
    t = t.replace('ShortestPathForeverCharDB', 'NoobQuestNavCharDB').replace('ShortestPathForeverDB', 'NoobQuestNavDB')
    t = t.replace('ShortestPathForever', 'NoobQuestNav').replace('SHORTESTPATHFOREVER', 'NOOBQUESTNAV')
    t = t.replace('/shortestpath', '/noobquestnav')
    t = re.sub(r'(?<![\w/\\.])/path\b', '/nqnav', t)
    if rel not in KEEP_NAME:
        t = t.replace('Shortest Path Forever', 'NoobQuest Navigation').replace('Shortest Path', 'NoobQuest')
    t = OLD_GUARD.sub('', t)
    return t


def rebrand():
    n_rw = 0
    for root, _, files in os.walk(DST):
        for fn in files:
            if not fn.endswith(('.lua', '.xml', '.json')):
                continue
            p = os.path.join(root, fn)
            rel = os.path.relpath(p, DST).replace(os.sep, '/')
            s = open(p, encoding='utf-8', errors='surrogateescape').read()
            t = rewrite(s, rel)
            if rel == 'ForeverCoreRun.lua':
                t = GUARD + t
            if t != s:
                n_rw += 1
                open(p, 'w', encoding='utf-8', errors='surrogateescape', newline='').write(t)
    for rel, old, new in PATCHES:
        p = os.path.join(DST, rel)
        s = open(p, encoding='utf-8').read()
        if new in s:
            continue
        if s.count(old) != 1:
            sys.exit(f'patch for {rel} no longer applies: {old[:60]!r}')
        open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
        n_rw += 1
    for p in (os.path.join(VENDOR, 'Bindings.xml'), os.path.join(VENDOR, 'nav_toc.txt')):
        s = open(p, encoding='utf-8-sig').read()
        t = rewrite(s, '')
        if p.endswith('nav_toc.txt'):   # the standalone loads first, so the guard sees it; RXP need not
            t = re.sub(r'(## OptionalDeps: )([^\n]*)', lambda m: m.group(1) + ', '.join(
                'ShortestPathForever' if d == 'NoobQuestNav' else d for d in m.group(2).split(', ') if d != 'RXPGuides'), t)
            if 'ShortestPathForever' not in t:
                t = t.replace('## OptionalDeps: ', '## OptionalDeps: ShortestPathForever, ', 1)
        if t != s:
            n_rw += 1
            open(p, 'w', encoding='utf-8', newline='').write(t)
    print(f'rebranded vendor/: {n_rw} files changed')


def vendor():
    import qdb
    spf = os.path.join(qdb.ADDONS, 'ShortestPathForever')
    if os.path.isdir(DST):
        shutil.rmtree(DST)
    shutil.copytree(spf, DST, ignore=lambda d, names: [n for n in names if n in SKIP_DIRS])
    for f in ('media', os.path.join('Libs', 'ForeverCore', 'media')):   # never ship their art: make_media.py draws ours
        shutil.rmtree(os.path.join(DST, f), ignore_errors=True)
    toc = open(os.path.join(spf, 'ShortestPathForever.toc'), encoding='utf-8-sig').read().splitlines()
    files, meta = [], []
    for line in toc:
        s = line.strip()
        if not s or s.startswith('#') and not s.startswith('## '):
            continue
        if s.startswith('## '):
            key = s[3:].split(':', 1)[0].strip()
            if key in ('Interface', 'Title', 'Notes', 'Author', 'Version', 'Category', 'IconTexture', 'SavedVariables',
                       'SavedVariablesPerCharacter', 'AddonCompartmentFunc', 'X-Curse-Project-ID', 'X-Website',
                       'X-Donate', 'X-License'):
                continue
            meta.append(s)
        else:
            files.append('Nav\\' + s)
    open(os.path.join(VENDOR, 'nav_toc.txt'), 'w', encoding='utf-8').write('\n'.join(meta + files) + '\n')
    if os.path.exists(os.path.join(spf, 'Bindings.xml')):
        shutil.copy(os.path.join(spf, 'Bindings.xml'), os.path.join(VENDOR, 'Bindings.xml'))
    print(f'vendored SPF -> {DST}; {len(files)} TOC entries')
    rebrand()
    import make_media
    make_media.main()


if __name__ == '__main__':
    rebrand() if '--rebrand' in sys.argv else vendor()
