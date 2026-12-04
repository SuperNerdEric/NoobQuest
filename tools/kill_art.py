"""The Kill objective icon's art: two crossed swords after the game's old in-combat portrait icon, in NoobQuest's colours.

The game's portrait state icon (Interface/CharacterFrame/UI-StateIcon, its right 32 px half) shows two crossed swords:
dark steel blades, each with one bright ridge down its middle, cross above two gold hilts, each a gilded ricasso, a
curved guard whose ends curl toward the blade, a short dark grip and a round pommel. Each part is traced here in that
icon's 32 px frame. Sword A (tip upper left, in front) is drawn in its own frame A(s, t): s runs along the blade from
where the blades cross toward the pommel, t across it toward the upper right. Sword B is sword A mirrored about the
frame's middle (x = 15), and lit alike (the game's is a shade darker), so both stay clear at the 24-32 px the badge is
shown at. Only our colours are used: black, a gold ramp, white and a grey between them. Nothing is copied from the
game's pixels. tools/make_media.py puts the result on the objective badge (Kill.tga).
"""
import math
from PIL import Image, ImageDraw
from flight_art import gold_ramp, mix

R2 = math.sqrt(0.5)
CROSS = (15.0, 14.0)        # where the blades cross; the frame's middle is x = 15
EDGE = 1.0                  # the black outline's width
CROSS_EDGE = 0.42           # the thinner black edge where sword A's blade crosses B's

TIP = (-9.25, -0.45)        # the blade's point (s, t): a clipped point, on the edge away from the other blade
STEEL_END = 5.2             # where the steel ends, under the guard
FLARE = (-1.0, 3.0)         # the blade widens toward its base between these s
BLADE_HW = (0.98, 1.4)      # the blade's half-width along most of its length, and at its base
RIDGE_HW = 0.40             # the bright ridge down its middle
RICASSO = (2.8, 7.1, 0.82, 0.95)   # the gilded ricasso down the blade's middle: from s, to s, half-widths
GUARD_T = 4.45              # the guard reaches t = +-GUARD_T
GUARD_NEAR = (6.9, 1.25)    # its edge toward the blade: s in the middle, and how far its ends curl toward the tip
GUARD_FAR = (8.85, 0.45)    # its edge toward the pommel, likewise
GRIP = (8.9, 11.8, 0.92)    # from s, to s, half-width
POMMEL_S, POMMEL_R = 12.6, 1.08


def A(s, t):
    return (CROSS[0] + (s + t) * R2, CROSS[1] + (s - t) * R2)


def mirror(ps):
    return [(2 * CROSS[0] - x, y) for x, y in ps]


def guard_edge(edge, t):
    s0, curl = edge
    return s0 - curl * (t / GUARD_T) ** 2


def guard_band(off0, off1, n=24):
    """The guard between fractions off0 and off1 of the way from its pommel-side edge (-1) to its blade-side edge (1),
    ends rounded, as one polygon in sword A's frame."""
    def at(t, off):
        near, far = guard_edge(GUARD_NEAR, t), guard_edge(GUARD_FAR, t)
        mid, half = (near + far) / 2, (far - near) / 2
        return A(mid - off * half, t)
    ts = [GUARD_T * (2 * i / n - 1) for i in range(n + 1)]
    side0 = [at(t, off0) for t in ts]
    side1 = [at(t, off1) for t in ts[::-1]]
    caps = []
    for t, sign in ((GUARD_T, 1), (-GUARD_T, -1)):    # a round bulge past each end, from off1 round to off0
        near, far = guard_edge(GUARD_NEAR, t), guard_edge(GUARD_FAR, t)
        mid, half = (near + far) / 2, (far - near) / 2
        arc = [A(mid - half * math.sin(a), t + sign * 0.3 * math.cos(a))
               for a in [math.asin(max(-1, min(1, o))) for o in (off0 + (off1 - off0) * j / 6 for j in range(7))]]
        caps.append(arc)
    return side0 + caps[0][::-1] + side1 + caps[1]


def blade(scale, s1, inset=0.0):
    """The blade from its point back to s1: the edge on the point's side runs nearly straight to it, the other edge
    sweeps down to it from a third of the way along. scale shrinks it across (the ridge), inset pulls the point in."""
    (ts, tt), (h0, h1) = (TIP[0] + inset, TIP[1] * scale), BLADE_HW
    hw = lambda s: (h0 + (h1 - h0) * min(1.0, max(0.0, (s - FLARE[0]) / (FLARE[1] - FLARE[0])))) * scale
    near = [A(s, -hw(s)) for s in (s1, FLARE[1], FLARE[0], -5.0, -7.4)]   # the point's side (t < 0)
    far = [A(s, hw(s)) for s in (-4.0, FLARE[0], FLARE[1], s1)]           # the other edge
    sweep = [A(ts + (-4.0 - ts) * f, tt + (hw(-4.0) - tt) * (f ** 0.8)) for f in (0.25, 0.5, 0.75)]
    return near + [A(ts, tt)] + sweep + far


def strip(s0, s1, t0, t1):
    return [A(s0, t0), A(s1, t0), A(s1, t1), A(s0, t1)]


class Canvas:
    """Draws 32-frame shapes on a size x size canvas: frame point q lands at (ox + k*qx, oy + k*qy)."""

    def __init__(self, size, k, ox, oy):
        self.im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.k, self.ox, self.oy = k, ox, oy

    def C(self, p):
        return (self.ox + self.k * p[0], self.oy + self.k * p[1])

    def poly(self, ps, col):
        self.d.polygon([self.C(p) for p in ps], fill=col)

    def outline(self, ps, edge, col):
        """ps grown by edge on every side (the polygon, a round-jointed border and round corners)."""
        q = [self.C(p) for p in ps]
        r = edge * self.k
        self.d.polygon(q, fill=col)
        self.d.line(q + [q[0]], fill=col, width=max(1, int(round(2 * r))), joint='curve')
        for x, y in q:
            self.d.ellipse((x - r, y - r, x + r, y + r), fill=col)

    def disc(self, c, r, col):
        x, y = self.C(c)
        R = r * self.k
        self.d.ellipse((x - R, y - R, x + R, y + R), fill=col)


def parts(flip):
    """Sword A's parts (flip False) or sword B's, in the 32 px frame."""
    f = mirror if flip else (lambda ps: ps)
    pommel = A(POMMEL_S, 0)
    return {
        'blade': f(blade(1.0, STEEL_END)),
        'ridge': f(blade(RIDGE_HW / BLADE_HW[0], RICASSO[0] + 0.4, 0.9)),
        'ricasso': f([A(RICASSO[0] - 0.5, 0), A(RICASSO[0], -RICASSO[2]), A(RICASSO[1], -RICASSO[3]),
                      A(RICASSO[1], RICASSO[3]), A(RICASSO[0], RICASSO[2])]),
        'ricasso_lit': f([A(RICASSO[0] - 0.2, 0), A(RICASSO[0] + 0.3, -0.36), A(RICASSO[1], -0.42),
                          A(RICASSO[1], 0.42), A(RICASSO[0] + 0.3, 0.36)]),      # its ridge, in the light
        'guard': f(guard_band(1, -1)),
        'guard_top': f(guard_band(1, 0.05)),                  # the face toward the blade, in the light
        'guard_under': f(guard_band(-0.45, -1)),             # the far edge, in shade
        'grip': f(strip(GRIP[0], GRIP[1], -GRIP[2], GRIP[2])),
        'grip_lit': f(strip(GRIP[0], GRIP[1], -0.25, 0.25)),
        'wraps': [f(strip(s - 0.22, s + 0.22, -GRIP[2], GRIP[2])) for s in (9.7, 10.9)],
        'pommel': (mirror([pommel])[0] if flip else pommel),
    }


STEEL = 0.35                # the blade's flats: a dark grey, this far from black to white, as the game's are

# What each part is painted with: a level on the gold ramp (0 black .. 100 white), or one of our named colours.
TONES = {
    'blade': 'steel', 'ridge': 'white',
    'grip': 40, 'grip_lit': 54, 'wraps': 24, 'ricasso': 66, 'ricasso_lit': 88,
    'guard': 70, 'guard_top': 86, 'guard_under': 52, 'pommel': 62, 'pommel_mid': 76, 'pommel_lit': 92,
}


def crossed_swords(size, k, ox, oy, gold, black, white):
    """Both swords on a clear size x size canvas, the icon's 32 px frame scaled by k and offset by (ox, oy)."""
    V = gold_ramp(gold, black, white)
    named = {'white': white, 'steel': mix(black, white, STEEL)}
    col = lambda key: named[TONES[key]] if isinstance(TONES[key], str) else V(TONES[key])
    cv = Canvas(size, k, ox, oy)
    A_, B_ = parts(False), parts(True)
    for p in (B_, A_):                                    # every outline first, so the hilts sit in one black edge
        for key in ('blade', 'guard', 'grip'):
            cv.outline(p[key], EDGE, black)
        cv.disc(p['pommel'], POMMEL_R + EDGE, black)
    for p in (B_, A_):                                    # B behind, then A in front
        if p is A_:                                       # a thin black edge where sword A's blade crosses B's
            cv.outline(p['blade'], CROSS_EDGE, black)
        for key in ('blade', 'ridge', 'grip', 'grip_lit'):
            cv.poly(p[key], col(key))
        for w in p['wraps']:
            cv.poly(w, col('wraps'))
        for key in ('ricasso', 'ricasso_lit', 'guard', 'guard_top', 'guard_under'):
            cv.poly(p[key], col(key))
        x, y = p['pommel']
        cv.disc((x, y), POMMEL_R, col('pommel'))
        cv.disc((x - 0.18, y - 0.2), POMMEL_R * 0.72, col('pommel_mid'))
        cv.disc((x - 0.42, y - 0.45), POMMEL_R * 0.34, col('pommel_lit'))
    return cv.im
