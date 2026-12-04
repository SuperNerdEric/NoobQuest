import json, os, sys
ROOT, OUT, BUDGET = sys.argv[1], sys.argv[2], int(sys.argv[3])
FN = {21:'Booty Bay',59:'Thorium Brotherhood',72:'Stormwind',87:'Bloodsail Buccaneers',92:'Gelkis Clan Centaur',93:'Magram Clan Centaur',
      270:'Zandalar Tribe',349:'Ravenholdt',369:'Gadgetzan',470:'Ratchet',509:'League of Arathor',510:'The Defilers',529:'Argent Dawn',
      576:'Timbermaw Hold',577:'Everlook',589:'Wintersaber Trainers',609:'Cenarion Circle',729:'Frostwolf Clan',730:'Stormpike Guard',
      889:'Warsong Outriders',890:'Silverwing Sentinels',910:'Brood of Nozdormu'}
ST = [(42000,'Exalted'),(21000,'Revered'),(9000,'Honored'),(3000,'Friendly'),(0,'Neutral'),(-3000,'Unfriendly'),(-6000,'Hostile'),(-42000,'Hated')]
def st(v): return next(n for t, n in ST if v >= t) + f' ({v})'
db = {}
for f in 'AH':
    for k, v in json.load(open(os.path.join(ROOT, 'data', f'questdb_{f}.json'))).items():
        if k in db: db[k]['_fac'] = 'Alliance+Horde'
        else: db[k] = dict(v, _fac={'A': 'Alliance', 'H': 'Horde'}[f])
ids = sorted(db, key=lambda k: (str(db[k].get('zone') or ''), int(k)))
batches, cur, size = [], [], 0
for k in ids:
    p = os.path.join(ROOT, 'wowhead', 'quests', f'{k}.txt')
    txt = open(p, encoding='utf-8').read() if os.path.exists(p) else '(no Wowhead page saved)\n'
    q = db[k]; r = q['reputation']
    cr = 'none'
    if r:
        cr = ', '.join(f"{lbl} {FN.get(r[lbl][0], 'faction ' + str(r[lbl][0]))} {st(r[lbl][1])}" for lbl in ('min', 'max') if r[lbl])
    block = (f"\n\n======== QUEST {k} \"{q['name']}\" (level {q['questLevel']}, req {q['requiredLevel']}, {q['_fac']}, zone {q.get('zone')})\n"
             f"NoobQuest's current pick-up reputation requirement: {cr}\n--- Wowhead page ---\n{txt}")
    if cur and size + len(block) > BUDGET: batches.append(cur); cur, size = [], 0
    cur.append(block); size += len(block)
if cur: batches.append(cur)
for i, b in enumerate(batches):
    open(os.path.join(OUT, f'p{i:03d}.txt'), 'w', encoding='utf-8').write(f'# Packet {i:03d}: {len(b)} quests' + ''.join(b))
print(len(batches), 'packets', len(ids), 'quests')
