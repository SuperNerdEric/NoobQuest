"""The Loot icon's art: a tied sack after the game's classic loot-cursor bag, redrawn in NoobQuest's gold.

The game's bag is 32 px pixel art with no larger original, so it is drawn here in that 32 px frame. The body is a
blown-up 3D surface lit the way the bag is lit (its lights were fitted to the bag's light and shade), with folds from
the tie and a cloth's mottle; over it go the flap rolled over at the top with its lit lip, the cord wound round the
neck down to its knot, and a black outline. Values are light (0-100), lifted so the sack reads on the badge's black
centre, and go through our gold ramp (flight_art.gold_ramp): black, golds, pale gold and white only. Nothing is copied:
the bag's pixels were only a reference to compare the drawing with. tools/make_media.py puts it on the badge (Loot.tga).
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import flight_art


def pts(s):
    return [tuple(float(v) for v in q.split(',')) for q in s.split()]


# ------------------------------------------------------------------ the shapes, in the bag's 32 px frame
# its silhouette, outline included
SIL = pts(
    "14.4,3.0 15.1,3.1 15.7,3.3 16.2,3.7 16.6,4.1 16.9,4.6 17.1,5.2 17.4,5.8 17.8,6.2 18.2,6.7 18.6,7.1 18.9,7.6 "
    "19.1,8.2 19.4,8.8 19.8,9.2 20.2,9.7 20.7,10.2 21.2,10.7 21.7,11.2 22.2,11.7 22.7,12.2 23.2,12.7 23.7,13.2 "
    "24.2,13.7 24.6,14.1 24.9,14.6 25.1,15.2 25.4,15.8 25.7,16.3 25.95,16.8 26.0,17.5 26.0,21.2 25.95,21.9 "
    "25.8,22.5 25.5,23.0 25.15,23.5 24.95,24.1 24.7,24.7 24.3,25.2 23.8,25.7 23.3,26.2 22.8,26.7 22.3,27.2 "
    "21.8,27.6 21.3,27.9 20.7,28.1 20.2,28.4 19.7,28.7 19.2,28.95 18.6,29.0 11.1,29.0 10.4,28.8 9.9,28.45 "
    "9.4,28.1 8.8,27.95 8.2,27.7 7.8,27.3 7.3,26.8 6.8,26.3 6.3,25.8 5.8,25.3 5.4,24.9 5.1,24.4 5.0,23.8 "
    "5.0,20.1 5.2,19.4 5.6,18.9 5.9,18.4 6.1,17.8 6.3,17.2 6.7,16.8 7.2,16.3 7.7,15.8 8.2,15.3 8.7,14.8 "
    "9.2,14.3 9.5,13.8 9.4,13.25 8.9,13.0 8.4,12.8 7.95,12.4 7.5,11.9 7.1,11.4 7.0,10.8 7.0,10.2 7.1,9.6 "
    "7.4,9.1 7.8,8.7 8.3,8.2 8.8,7.7 9.3,7.2 9.8,6.7 10.3,6.2 10.8,5.7 11.3,5.2 11.8,4.7 12.3,4.2 12.8,3.7 "
    "13.2,3.3 13.8,3.05")
CROWN = pts("8,13.7 11,13.4 13,13.1 15,12.6 17,12 18.6,11.2 19.6,10.2 21,9.6 21,0 0,0 0,13.7")   # above the tie
BODY_CUT = pts("8,13.2 11,12.7 13,12.3 15,11.8 17,11.2 18.6,10.4 19.4,9.4 21,8.6 21,0 0,0 0,13.2")   # the body's top,
#                                                                                   tucked just under the crown
FOLDS = [   # (a lit ridge, the groove beside it in shadow), running down from the tie
    (pts("13.7,13.4 13.3,14.8 12.8,16.2 12.4,17.6"), pts("14.9,13.5 14.8,15 14.5,16.6 14.2,18.2")),
    (pts("18,13.4 18.4,15 18.6,16.8"), pts("16.9,13.2 17.1,15 17.3,17 17.3,19")),
    (pts("21.2,12.9 21.9,14.2 22.6,15.6"), pts("20.1,13.2 20.8,14.7 21.6,16.4 22,18")),
]
LIP = pts("14.45,3.75 13.5,4.95 12.5,6 11.5,7 10.5,7.95 9.75,8.55")        # the flap's rolled lip, lit along its top
LIP_HI = pts("13.75,4.95 12.85,5.95 11.85,6.95 11,7.75")                     # its brightest crest
SHADOW = pts("14.75,4.9 13.85,6.25 12.85,7.55 11.7,8.55 10.45,9.4")         # the lip's shadow under it
TIP = (14.45, 4.05)                                                           # the lip's end at the very top
FLAP_RIM = pts("9.4,8.45 8.6,9.1 8.15,9.9 8.1,10.8 8.5,11.6")              # the flap's lit edge, round its end
CURL_BOTTOM = pts("9,11.8 10.2,11.55 11.4,11.4 12.6,11.2")                  # its underside
CURL = ((11.25, 9.35), 1.75, 1.2)                                            # the inside of the roll: centre, radii
SEAM = pts("8.6,12.95 10.5,12.75 12.4,12.7 13.9,12.55")                     # the flap's shadow on the body
NECK_SHADOW = pts("8.3,15.7 9.3,14.7 10.4,13.95 11.8,13.45")
FOLD_RIDGE = pts("13.45,7.9 13.55,8.9 13.6,9.9")                             # a lit fold left of the cord
STRAP = pts("15.3,6.1 16.9,6.7 18.4,8 19.7,9.4 20.6,10.6 19.2,11.7 18.3,10.8 17.2,9.5 15.9,8.4 14.4,7.7")  # the cord's
STRAP_MID = pts("15.3,7.1 16.7,7.6 17.9,8.7 19.1,10.1 19.7,10.9")           # turn down the neck's right side
STRAP_FRONT = pts("19.5,10.95 18.5,11.6 17.5,12.15")                         # and round the front to the knot
CORD_LEFT = pts("14.6,8.4 14.5,9.6 14.8,10.8")                               # the strand round the left, in shadow
KNOT = (16.6, 12.4)
KNOT_UNDER = pts("15.7,12.95 16.6,13.25 17.6,13")

# the body's lights, fitted to the bag: a key light from the upper left with a sheen, light back from the left edge and
# a rim light along the upper right (azimuth, elevation in degrees)
BODY_LIGHT = dict(amb=24.2, kd=18.5, gam=7.85, key=(-137, 4.3), beta=1.16, spec=44.0, shin=12.1,
                  left=30.2, left_dir=(165, 4.8), rim=60.0, rim_dir=(-50, -6.2), rim_g=4.18)


def lift(v):
    """The bag's light raised in the darks, so the sack reads on the badge's black centre."""
    return 26 + 0.8 * (v - 8) / 0.95


# ------------------------------------------------------------------ painting a light field
class Field:
    """Light (0-100) on a size x size canvas; frame point (x, y) sits at canvas (ox + k x, oy + k y)."""

    def __init__(self, size, k, ox, oy):
        self.size, self.k, self.ox, self.oy = size, k, ox, oy
        yy, xx = np.mgrid[0:size, 0:size].astype(np.float32) + 0.5
        self.fx, self.fy = (xx - ox) / k, (yy - oy) / k          # every canvas pixel's frame position
        self.L = np.zeros((size, size), np.float32)

    def C(self, p):
        return (self.ox + self.k * p[0], self.oy + self.k * p[1])

    def _done(self, m, soft):
        if soft:
            m = m.filter(ImageFilter.GaussianBlur(soft * self.k))
        return np.asarray(m, np.float32) / 255

    def mask(self, ps, soft=0.0):
        """Coverage (0-1) of polygon ps, its edge blurred by soft frame px."""
        m = Image.new('L', (self.size, self.size), 0)
        ImageDraw.Draw(m).polygon([self.C(p) for p in ps], fill=255)
        return self._done(m, soft)

    def line(self, ps, w, soft=0.0):
        """Coverage of a round-ended stroke w frame px wide along ps."""
        m = Image.new('L', (self.size, self.size), 0)
        d = ImageDraw.Draw(m)
        q = [self.C(p) for p in ps]
        d.line(q, fill=255, width=max(1, int(round(w * self.k))), joint='curve')
        r = w * self.k / 2
        for x, y in (q[0], q[-1]):
            d.ellipse((x - r, y - r, x + r, y + r), fill=255)
        return self._done(m, soft)

    def outline(self, w):
        """Coverage of the band w frame px wide inside the silhouette's edge."""
        m = Image.new('L', (self.size, self.size), 0)
        d = ImageDraw.Draw(m)
        q = [self.C(p) for p in SIL]
        r = w * self.k
        d.line(q + [q[0]], fill=255, width=max(1, int(round(2 * r))), joint='curve')
        for x, y in q:
            d.ellipse((x - r, y - r, x + r, y + r), fill=255)
        return np.asarray(m, np.float32) / 255

    def put(self, v, cover, raw=False):
        """Paint light v (a number or a field; lifted unless raw) where cover says, over what is there."""
        self.L = self.L * (1 - cover) + (v if raw else lift(v)) * cover

    def lin(self, a, b, stops):
        """Linear ramp from frame point a (t=0) to b (t=1) through stops [(t, value), ...]."""
        d = np.array(b, np.float32) - np.array(a, np.float32)
        t = np.clip(((self.fx - a[0]) * d[0] + (self.fy - a[1]) * d[1]) / float(d @ d), 0, 1)
        return np.interp(t, [s[0] for s in stops], [s[1] for s in stops]).astype(np.float32)

    def rad(self, c, r, stops, sx=1.0, sy=1.0):
        """Radial ramp out from frame point c to radius r, stretched sx across and sy down."""
        t = np.clip(np.hypot((self.fx - c[0]) / sx, (self.fy - c[1]) / sy) / r, 0, 1)
        return np.interp(t, [s[0] for s in stops], [s[1] for s in stops]).astype(np.float32)

    def sample(self, F, g):
        """Grid F (cell centres at (i + 0.5) / g in the frame) read at every canvas pixel, bilinearly."""
        gx, gy = self.fx * g - 0.5, self.fy * g - 0.5
        x0, y0 = np.floor(gx).astype(int), np.floor(gy).astype(int)
        tx, ty = gx - x0, gy - y0
        n = F.shape[0]
        at = lambda y, x: F[np.clip(y, 0, n - 1), np.clip(x, 0, n - 1)]
        return ((at(y0, x0) * (1 - tx) + at(y0, x0 + 1) * tx) * (1 - ty)
                + (at(y0 + 1, x0) * (1 - tx) + at(y0 + 1, x0 + 1) * tx) * ty).astype(np.float32)


def grid_mask(ps, g):
    m = Image.new('L', (32 * g, 32 * g), 0)
    ImageDraw.Draw(m).polygon([(x * g, y * g) for x, y in ps], fill=255)
    return np.asarray(m) > 127


def inflate(mask, s, iters=1000):
    """The mask blown up like a balloon: solve laplacian(u) = -1 inside, u = 0 outside (conjugate gradients);
    the height is 2 sqrt(u), so a disc becomes a hemisphere. s: frame px per cell."""
    M = mask.astype(np.float64)

    def A(u):
        u = u * M
        out = 4 * u
        out[1:] -= u[:-1]; out[:-1] -= u[1:]; out[:, 1:] -= u[:, :-1]; out[:, :-1] -= u[:, 1:]
        return out * M
    u = np.zeros_like(M)
    r = M * s * s
    p, rr = r.copy(), (r * r).sum()
    for _ in range(iters):
        Ap = A(p)
        a = rr / (p * Ap).sum()
        u += a * p
        r -= a * Ap
        rn = (r * r).sum()
        if rn < 1e-14:
            break
        p, rr = r + (rn / rr) * p, rn
    return 2 * np.sqrt(np.maximum(u, 0))


def unit(az, el):
    a, e = math.radians(az), math.radians(el)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def lit(H, g, P):
    """Light on height field H (cells 1/g frame px across)."""
    hy, hx = np.gradient(H * P['beta'], 1.0 / g)
    nz = 1 / np.sqrt(1 + hx * hx + hy * hy)
    nx, ny = -hx * nz, -hy * nz
    dot = lambda l: np.clip(nx * l[0] + ny * l[1] + nz * l[2], 0, 1)
    key = unit(*P['key'])
    half = key + np.array([0, 0, 1.0])
    half /= np.linalg.norm(half)
    return (P['amb'] + P['kd'] * dot(key) ** P['gam'] + P['spec'] * dot(half) ** P['shin']
            + P['left'] * dot(unit(*P['left_dir'])) + P['rim'] * dot(unit(*P['rim_dir'])) ** P['rim_g'])


def blur(a, sigma):
    """Gaussian blur of a 2-D array, wrapping round at the edges."""
    x = np.arange(-int(3 * sigma) - 1, int(3 * sigma) + 2)
    w = np.exp(-x * x / (2 * sigma * sigma))
    w /= w.sum()
    out = sum(wi * np.roll(a, xi, axis=0) for xi, wi in zip(x, w))
    return sum(wi * np.roll(out, xi, axis=1) for xi, wi in zip(x, w)).astype(np.float32)


def mottle(seed=11, g=4):
    """A cloth's mottle: smooth noise a pixel or two across, the same on every build (fixed seed)."""
    rs = np.random.RandomState(seed)
    nz = np.zeros((32 * g, 32 * g), np.float32)
    for sigma, w in ((2, 1.0), (4, 0.6)):
        r = blur(rs.standard_normal((32 * g, 32 * g)).astype(np.float32), sigma)
        nz += w * r / r.std()
    return nz


# ------------------------------------------------------------------ the sack
def paint(f, rim=0.85, g=8):
    # the body, lit, with the tie's folds (each fading down the body) and the cloth's mottle
    body = grid_mask(SIL, g) & ~grid_mask(BODY_CUT, g)
    shade = f.sample(lit(inflate(body, 1.0 / g), g, BODY_LIGHT).astype(np.float32), g)
    for ridge, groove in FOLDS:
        fade = f.lin(groove[0], groove[-1], [(0, 1), (0.5, 0.8), (1, 0)])
        shade += 14 * f.line(ridge, 1.1, soft=0.45) * fade - 10 * f.line(groove, 1.2, soft=0.45) * fade
    shade += 4 * f.sample(mottle(), 4)
    f.L[:] = lift(shade)
    # the crown above the tie in shadow, the mouth's far rim catching a little light
    crown = f.mask(CROWN, soft=0.35)
    f.put(25, crown)
    f.put(39, f.rad((15.2, 4.9), 1.4, [(0, 1), (0.4, 0.8), (1, 0)], sx=0.8) * crown)
    # the flap rolls under at its end: its lit edge comes round the left, its inside is in deep shadow
    f.put(f.lin(FLAP_RIM[0], FLAP_RIM[-1], [(0, 46), (0.5, 38), (1, 28)]), f.line(FLAP_RIM, 0.95, soft=0.35))
    f.put(32, f.line(CURL_BOTTOM, 0.8, soft=0.35))
    (cx, cy), rx, ry = CURL
    f.put(18, f.rad((cx, cy), 1.0, [(0, 1), (0.55, 0.85), (1, 0)], sx=rx, sy=ry))
    f.put(12, f.line(SEAM, 0.9, soft=0.35))
    f.put(5, f.line(NECK_SHADOW, 0.9, soft=0.25))
    # the lip's shadow, a dark band under it all the way down, deepest where the roll turns under
    t = f.lin(SHADOW[0], SHADOW[-1], [(0, 0), (1, 1)])
    f.put(np.interp(t, [0, 0.35, 0.62, 0.75, 1], [28, 20, 8, 4, 14]).astype(np.float32),
          f.line(SHADOW, 1.0, soft=0.3) * np.interp(t, [0, 0.15, 1], [0.5, 1, 0.8]).astype(np.float32))
    f.put(64, f.line(FOLD_RIDGE, 0.75, soft=0.3) * f.lin(FOLD_RIDGE[0], FOLD_RIDGE[-1],
                                                            [(0, 0.3), (0.35, 1), (0.7, 1), (1, 0.2)]))
    # the lip, brightest along its crest
    f.put(f.lin(LIP[0], LIP[-1], [(0, 62), (0.25, 86), (0.5, 92), (0.75, 78), (1, 50)]), f.line(LIP, 1.5, soft=0.18))
    f.put(96, f.line(LIP_HI, 0.55, soft=0.22) * f.lin(LIP_HI[0], LIP_HI[-1], [(0, 0.6), (0.4, 1), (1, 0.4)]))
    # the cord: pale gold edged dark, down the neck's right side and round the front to the knot; the strand round
    # the left in shadow
    f.put(6, f.mask(STRAP, soft=0.12))
    f.put(6, f.line(STRAP_FRONT, 1.35, soft=0.12))
    f.put(f.lin((15.4, 6.95), (19.0, 9.75), [(0, 92), (0.5, 84), (1, 70)]), f.line(STRAP_MID, 0.75, soft=0.25))
    f.put(66, f.line(STRAP_FRONT, 0.7, soft=0.25))
    f.put(15, f.line(CORD_LEFT, 0.55, soft=0.25))
    # the knot: one lump, lit from above, set in shadow
    f.put(8, f.rad((KNOT[0] + 0.05, KNOT[1] + 0.05), 1.0, [(0, 1), (0.6, 1), (1, 0)], sx=1.3, sy=0.95))
    f.put(f.lin((16.4, 11.8), (16.8, 13.0), [(0, 86), (0.5, 72), (1, 44)]),
          f.rad(KNOT, 1.0, [(0, 1), (0.55, 1), (1, 0)], sx=0.95, sy=0.62))
    f.put(12, f.line(KNOT_UNDER, 0.55, soft=0.25))
    # the outline, thinner at the tip so the lip's end shows
    f.put(0, f.outline(rim), raw=True)
    f.put(60, f.rad(TIP, 0.75, [(0, 1), (0.5, 0.9), (1, 0)]) * (1 - f.outline(0.45)) * f.mask(SIL))
    return f


def sack(size, k, ox, oy, gold, black, white, rim=0.85):
    """The sack on a clear size x size canvas, its 32 px frame scaled by k and offset by (ox, oy)."""
    f = paint(Field(size, k, ox, oy), rim)
    V = flight_art.gold_ramp(gold, black, white)
    Ls = np.linspace(0, 100, 401)
    tab = np.array([V(v) for v in Ls], np.float32)
    out = np.empty((size, size, 4), np.float32)
    for c in range(3):
        out[..., c] = np.interp(f.L, Ls, tab[:, c])
    out[..., 3] = f.mask(SIL) * 255
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8), 'RGBA')
