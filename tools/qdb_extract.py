"""Extract the baked QuestieDB Forever metadata store into plain JSON.

Usage: python -I qdb_extract.py <QuestieDB_Forever.toc> <outdir>
Writes quests.json, npcs.json, objects.json, items.json keyed by id, using field names
from QuestieDB/src/meta/*Meta.lua. Runtime corrections are NOT applied here
(see corrections step).
"""
import base64, json, os, re, struct, sys, zlib

QUEST = ['name', 'startedBy', 'finishedBy', 'requiredLevel', 'questLevel', 'requiredRaces',
         'requiredClasses', 'objectivesText', 'triggerEnd', 'objectives', 'sourceItemId',
         'preQuestGroup', 'preQuestSingle', 'childQuests', 'inGroupWith', 'exclusiveTo',
         'zoneOrSort', 'requiredSkill', 'requiredMinRep', 'requiredMaxRep',
         'requiredSourceItems', 'nextQuestInChain', 'questFlags', 'specialFlags',
         'parentQuest', 'reputationReward', 'breadcrumbForQuestId', 'breadcrumbs',
         'extraObjectives', 'requiredSpell', 'requiredSpecialization', 'requiredMaxLevel',
         'availableUntilCompleted', 'availableStartingWith', 'requiredRanks',
         'disabledByQuest']
NPC = ['name', 'minLevelHealth', 'maxLevelHealth', 'minLevel', 'maxLevel', 'rank', 'spawns',
       'waypoints', 'zoneID', 'questStarts', 'questEnds', 'factionID', 'friendlyToFaction',
       'subName', 'npcFlags']
OBJECT = ['name', 'questStarts', 'questEnds', 'spawns', 'zoneID', 'factionID', 'waypoints']
ITEM = ['name', 'npcDrops', 'objectDrops', 'itemDrops', 'startQuest', 'questRewards', 'flags',
        'foodType', 'itemLevel', 'requiredLevel', 'ammoType', 'class', 'subClass', 'vendors',
        'relatedQuests', 'teachesSpell']


class CBOR:
    def __init__(self, b):
        self.b, self.i = b, 0

    def arg(self, ai):
        b = self.b
        if ai < 24:
            return ai
        n = {24: 1, 25: 2, 26: 4, 27: 8}[ai]
        v = int.from_bytes(b[self.i:self.i + n], 'big')
        self.i += n
        return v

    def read(self):
        ib = self.b[self.i]; self.i += 1
        mt, ai = ib >> 5, ib & 31
        if mt == 0:
            return self.arg(ai)
        if mt == 1:
            return -1 - self.arg(ai)
        if mt in (2, 3):
            n = self.arg(ai)
            s = self.b[self.i:self.i + n]; self.i += n
            return s.decode('utf-8', 'replace')
        if mt == 4:
            return [self.read() for _ in range(self.arg(ai))]
        if mt == 5:
            d = {}
            for _ in range(self.arg(ai)):
                k = self.read(); d[k] = self.read()
            return d
        if mt == 6:
            self.arg(ai); return self.read()
        # mt == 7
        if ai == 20: return False
        if ai == 21: return True
        if ai in (22, 23): return None
        if ai == 25:
            v = struct.unpack('>e', self.b[self.i:self.i + 2])[0]; self.i += 2; return v
        if ai == 26:
            v = struct.unpack('>f', self.b[self.i:self.i + 4])[0]; self.i += 4; return v
        if ai == 27:
            v = struct.unpack('>d', self.b[self.i:self.i + 8])[0]; self.i += 8; return v
        raise ValueError('bad cbor simple %d' % ai)


def cbor(b):
    return CBOR(b).read()


def b64(s):
    return base64.b64decode(s + '=' * (-len(s) % 4))


def load_meta(toc):
    meta = {}
    with open(toc, encoding='utf-8', errors='replace') as f:
        for line in f:
            if line.startswith('## X-'):
                k, _, v = line[5:].rstrip('\r\n').partition(': ')
                meta[k] = v
    return meta


def get(meta, key):
    v = meta.get(key)
    if v is None:
        return None
    m = re.fullmatch(r'~(\d+)~', v)
    if m:
        return ''.join(meta[f'{key}-{i}'] for i in range(1, int(m.group(1)) + 1))
    return v


def jsonable(x):
    if isinstance(x, dict):
        # CBOR int-keyed maps that are really 1..n arrays become lists? keep as dict w/ str keys
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, list):
        return [jsonable(v) for v in x]
    return x


def extract(meta, prefix, fields):
    ids_raw = b64(get(meta, prefix + 'IDS'))
    for wb in (15, -15, 31):
        try:
            ids = cbor(zlib.decompress(ids_raw, wb)); break
        except zlib.error:
            continue
    out = {}
    for eid in ids:
        s = get(meta, f'{prefix}{eid}-S')
        if s is None:
            continue
        row = cbor(b64(s))
        if isinstance(row, list):   # a row with only its first fields set is packed as an array
            row = {i: v for i, v in enumerate(row, 1) if v is not None}
        rec = {}
        p = row.get('p', 0) if isinstance(row, dict) else 0
        for idx, name in enumerate(fields, 1):
            if isinstance(row, dict) and idx in row:
                rec[name] = row[idx]
            elif p and (p >> (idx - 1)) & 1:
                t = get(meta, f'{prefix}{eid}-{idx}')
                if t is not None:
                    rec[name] = cbor(b64(t))
        out[eid] = jsonable(rec)
    return out


def main():
    toc, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    meta = load_meta(toc)
    for prefix, fields, fn in (('Quest-', QUEST, 'quests'), ('Npc-', NPC, 'npcs'),
                               ('Object-', OBJECT, 'objects'), ('Item-', ITEM, 'items')):
        data = extract(meta, prefix, fields)
        with open(os.path.join(outdir, fn + '.json'), 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False)
        print(fn, len(data))


if __name__ == '__main__':
    main()
