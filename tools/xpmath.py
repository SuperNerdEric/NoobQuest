"""XP math for WoW Forever (classic curve + Forever low-level-mob change).

Sources / assumptions:
- Level curve identical to Classic (sum 1->60 = 4,084,700).
- Quest XP: the full value is what the quest's Wowhead Forever page gives at the quest's level (data/quest_xp.json,
  read by hand); the level penalty applies when player level > quest level + 5.
- Mob XP: classic formula for same/higher level mobs. For LOWER level mobs Forever uses the
  mob's level for the base (bug report: lvl10 vs lvl5 mob -> 40 XP Forever vs 54 Classic,
  both rested-doubled; matches base=mobLvl*5+45). Elites x2.
"""

XP_TO_NEXT = {1: 400, 2: 900, 3: 1400, 4: 2100, 5: 2800, 6: 3600, 7: 4500, 8: 5400, 9: 6500,
              10: 7600, 11: 8800, 12: 10100, 13: 11400, 14: 12900, 15: 14400, 16: 16000,
              17: 17700, 18: 19400, 19: 21300, 20: 23200, 21: 25200, 22: 27300, 23: 29400,
              24: 31700, 25: 34000, 26: 36400, 27: 38900, 28: 41400, 29: 44300, 30: 47400,
              31: 50800, 32: 54500, 33: 58600, 34: 62800, 35: 67100, 36: 71600, 37: 76100,
              38: 80800, 39: 85700, 40: 90700, 41: 95800, 42: 101000, 43: 106300, 44: 111800,
              45: 117500, 46: 123200, 47: 129100, 48: 135100, 49: 141200, 50: 147500,
              51: 153900, 52: 160400, 53: 167100, 54: 173900, 55: 180800, 56: 187900,
              57: 195000, 58: 202300, 59: 209800}
assert sum(XP_TO_NEXT.values()) == 4084700


def zero_diff(pl):
    if pl <= 7: return 5
    if pl <= 9: return 6
    if pl <= 11: return 7
    if pl <= 15: return 8
    if pl <= 19: return 9
    if pl <= 29: return 11
    if pl <= 39: return 12
    if pl <= 44: return 13
    if pl <= 49: return 14
    if pl <= 54: return 15
    if pl <= 59: return 16
    return 17


def gray_level(pl):
    """Highest mob level that is gray (no XP) for player level pl."""
    if pl <= 5: return 0
    if pl <= 39: return pl - pl // 10 - 5
    if pl <= 59: return pl - pl // 5 - 1
    return pl - 9


def mob_xp(pl, ml, elite=False):
    if ml <= gray_level(pl):
        return 0
    if ml >= pl:
        xp = (pl * 5 + 45) * (1 + 0.05 * min(ml - pl, 4))
    else:
        xp = (ml * 5 + 45) * (1 - (pl - ml) / zero_diff(pl))  # Forever: mob-level base
    xp = max(xp, 0)
    return int(xp * (2 if elite else 1))


def quest_xp(pl, ql, full, bonus=0.0):
    """Forever quest XP (Questie QuestieXP.lua, IsForever branch): multiplier = clamp(2*(ql-pl)+20, 5, 10)/10,
    i.e. 100% up to ql+5, then 80%, 60%, and a 50% floor (classic floors at 10%). Rounded like the client:
    <=100 to 5, <=500 to 10, <=1000 to 25, else to 50. bonus = extra multiplier (e.g. 0.01/stack Well-Rested)."""
    if pl >= 60: return 0
    m = max(5, min(10, 2 * (ql - pl) + 20))
    xp = full * m / 10
    if xp <= 100: xp = 5 * ((xp + 2) // 5)
    elif xp <= 500: xp = 10 * ((xp + 5) // 10)
    elif xp <= 1000: xp = 25 * ((xp + 12) // 25)
    else: xp = 50 * ((xp + 25) // 50)
    return int(xp * (1 + bonus))


class Player:
    def __init__(self, level=1, xp=0):
        self.level, self.xp = level, xp

    @property
    def flevel(self):
        if self.level >= 60: return 60.0
        return self.level + self.xp / XP_TO_NEXT[self.level]

    def add(self, amount):
        self.xp += amount
        while self.level < 60 and self.xp >= XP_TO_NEXT[self.level]:
            self.xp -= XP_TO_NEXT[self.level]
            self.level += 1
        if self.level >= 60:
            self.xp = 0


if __name__ == '__main__':
    print('lvl10 vs lvl5 mob:', mob_xp(10, 5), '(x2 rested =', 2 * mob_xp(10, 5), ', expect 40)')
    for pl in (10, 20, 30, 40, 50):
        print(pl, [mob_xp(pl, pl - d) for d in range(0, 6)], 'gray<=', gray_level(pl))
