"""Minimal parser for generated Lua data files: returns {name: value} for every `ns.Name = {...}` or
`ns.Name[key] = {...}` assignment. Handles nested tables, [n]= / ["s"]= / name= keys, strings, numbers,
true/false/nil and -- comments. Lists come back as Python lists, mixed tables as dicts."""
import re

_tok = re.compile(r'''\s*(?:(--\[\[.*?\]\])|(--[^\n]*)|(\[\[.*?\]\])|("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|(-?0x[0-9a-fA-F]+|-?\d+\.?\d*(?:[eE][-+]?\d+)?)|([A-Za-z_][A-Za-z_0-9]*)|(\S))''', re.S)


def tokens(s):
    for m in _tok.finditer(s):
        lc, c, ls, st, num, name, sym = m.groups()
        if lc or c: continue
        if ls is not None: yield ('str', ls[2:-2]); continue
        if st is not None: yield ('str', bytes(st[1:-1], 'utf-8').decode('unicode_escape')); continue
        if num is not None: yield ('num', int(num, 16) if 'x' in num.lower() else (float(num) if ('.' in num or 'e' in num.lower()) else int(num))); continue
        if name is not None: yield ('name', name); continue
        yield ('sym', sym)


class P:
    def __init__(self, s):
        self.t = list(tokens(s)); self.i = 0

    def peek(self, k=0):
        return self.t[self.i + k] if self.i + k < len(self.t) else (None, None)

    def next(self):
        v = self.t[self.i]; self.i += 1; return v

    def value(self):
        k, v = self.next()
        if k in ('num', 'str'): return v
        if k == 'name':
            if v == 'true': return True
            if v == 'false': return False
            if v == 'nil': return None
            return ('ref', v)
        if k == 'sym' and v == '{': return self.table()
        if k == 'sym' and v == '-':
            k2, v2 = self.next(); return -v2
        raise ValueError(f'unexpected {k} {v} at {self.i}')

    def table(self):
        arr, d = [], {}
        while True:
            k, v = self.peek()
            if k == 'sym' and v == '}': self.next(); break
            if k == 'sym' and v in ',;': self.next(); continue
            if k == 'sym' and v == '[':
                self.next(); key = self.value(); self.next()  # ]
                self.next()  # =
                d[key] = self.value(); continue
            if k == 'name' and self.peek(1) == ('sym', '='):
                self.next(); self.next(); d[v] = self.value(); continue
            arr.append(self.value())
        if d and arr:
            for n, a in enumerate(arr, 1): d[n] = a
            return d
        return d if d else arr


def load(path, prefix='ns'):
    s = open(path, encoding='utf-8').read()
    out = {}
    for m in re.finditer(r'^\s*' + prefix + r'\.(\w+)(?:\[([^\]]+)\])?\s*=\s*\{', s, re.M):
        p = P(s[m.end() - 1:])
        p.next()
        val = p.table()
        name, key = m.group(1), m.group(2)
        if key is None:
            out[name] = val
        else:
            kk = key.strip().strip('"')
            kk = int(kk) if kk.lstrip('-').isdigit() else kk
            out.setdefault(name, {})[kk] = val
    return out
