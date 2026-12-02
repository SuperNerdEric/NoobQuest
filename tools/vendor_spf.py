"""Vendor ShortestPathForever (GPL-3.0-or-later) into RXPGuides_ForeverSafe/Nav.

Re-run after updating the standalone ShortestPathForever addon. Steps:
 1. copy the SPF folder to <our addon>/Nav (code, data, media, license)
 2. rewrite hard-coded media paths  Interface\\AddOns\\ShortestPathForever\\  -> ...\\RXPGuides_ForeverSafe\\Nav\\
 3. rename SavedVariables ShortestPathForeverDB/CharDB -> ForeverSafeNavDB/CharDB so the two
    addons never overwrite each other's settings
 4. guard ForeverCoreRun.lua: if the standalone ShortestPathForever is loaded, our copy does
    not start (no double arrows/tracker)
 5. write data/nav_manifest.json: TOC file list (prefixed Nav\\) and the ## metadata lines
    build.py must merge into our TOC; copy Bindings.xml to the addon root.
"""
import json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qdb

SPF = os.path.join(qdb.ADDONS, 'ShortestPathForever')
OURS = os.path.join(qdb.ADDONS, 'RXPGuides_ForeverSafe')
DST = os.path.join(OURS, 'Nav')
SKIP_DIRS = {'.git', '.github', 'docs', 'tests', 'tools'}

GUARD = ('-- RXPGuides_ForeverSafe: do not start this embedded copy while the standalone\n'
         '-- ShortestPathForever addon is loaded (it loads first via OptionalDeps).\n'
         'if C_AddOns and C_AddOns.IsAddOnLoaded and C_AddOns.IsAddOnLoaded("ShortestPathForever") then\n'
         '\tlocal _, host = ...\n\thost.ForeverCoreHostChunks = nil\n\treturn\nend\n')


def main():
    if os.path.isdir(DST):
        shutil.rmtree(DST)
    shutil.copytree(SPF, DST, ignore=lambda d, names: [n for n in names if n in SKIP_DIRS])
    n_rw = 0
    for root, _, files in os.walk(DST):
        for fn in files:
            if not fn.endswith(('.lua', '.xml')):
                continue
            p = os.path.join(root, fn)
            s = open(p, encoding='utf-8', errors='surrogateescape').read()
            t = re.sub(r'AddOns([\\/]+)ShortestPathForever([\\/]+)',
                       lambda m: 'AddOns' + m.group(1) + 'RXPGuides_ForeverSafe' + m.group(1) + 'Nav' + m.group(2), s)
            t = t.replace('ShortestPathForeverCharDB', 'ForeverSafeNavCharDB') \
                 .replace('ShortestPathForeverDB', 'ForeverSafeNavDB')
            if fn == 'ForeverCoreRun.lua' and root == DST:
                t = GUARD + t
            if t != s:
                n_rw += 1
                open(p, 'w', encoding='utf-8', errors='surrogateescape', newline='').write(t)
    toc = open(os.path.join(SPF, 'ShortestPathForever.toc'), encoding='utf-8').read().splitlines()
    files, meta = [], []
    for line in toc:
        s = line.strip()
        if not s or s.startswith('#') and not s.startswith('## '):
            continue
        if s.startswith('## '):
            key = s[3:].split(':', 1)[0].strip()
            if key in ('Interface', 'Title', 'Notes', 'Author', 'Version', 'Category', 'IconTexture',
                       'AddonCompartmentFunc', 'X-Curse-Project-ID', 'X-Website', 'X-Donate'):
                continue
            s = s.replace('ShortestPathForeverCharDB', 'ForeverSafeNavCharDB').replace('ShortestPathForeverDB', 'ForeverSafeNavDB')
            meta.append(s)
        else:
            files.append('Nav\\' + s)
    if os.path.exists(os.path.join(SPF, 'Bindings.xml')):
        shutil.copy(os.path.join(SPF, 'Bindings.xml'), os.path.join(OURS, 'Bindings.xml'))
    json.dump({'files': files, 'meta': meta, 'spf_version': next(
        (l.split(':', 1)[1].strip() for l in toc if l.startswith('## Version')), '?')},
        open(os.path.join(qdb.DATA, 'nav_manifest.json'), 'w'), indent=1)
    print(f'vendored SPF -> {DST}; rewrote {n_rw} files; {len(files)} TOC entries; meta {meta}')


if __name__ == '__main__':
    main()
