"""Merge Questie quest XP: classic base, Forever traces override. -> data/questxp.json {id:[lvl,xp,src]}"""
import re, json, sys
base = sys.argv[1]
out = {}
for fn, tag in (('xpDB-classic.lua', 'classic'), ('xpDB-traces.lua', 'trace')):
    s = open(base + '/' + fn, encoding='utf-8').read()
    for m in re.finditer(r'\[(\d+)\]\s*=\s*\{(-?\d+),\s*(\d+)\}', s):
        out[m.group(1)] = [int(m.group(2)), int(m.group(3)), tag]
json.dump(out, open('data/questxp.json', 'w'))
from collections import Counter
print(len(out), Counter(v[2] for v in out.values()))
