"""The Flight objective icon's art: a winged boot after the game's flight-point icon, redrawn in NoobQuest's gold.

The game's flight-point icon (taxinode_neutral, 32 px) is its 128 px flight cursor shrunk about 4x and tinted gold, so
each part of the boot is traced here in the cursor's 128 px frame and mapped into the icon's 32 px frame by taxi().
The paint follows the icon's light and shade part by part, but only in our colours: black, a gold ramp (deep, lo, pale
mid-tones, hi, pale gold) and white. Everything is drawn from these shapes; no pixels are copied.
tools/make_media.py puts the result on the objective badge (Flight.tga).
"""
import math
import numpy as np
from PIL import Image, ImageDraw

# ------------------------------------------------------------------ cursor (128 px) frame -> icon (32 px) frame
TH, SC = math.radians(1.031), 0.25677
C0, M0 = (66.271, 70.964), (15.723, 16.729)


def taxi(p):
    x, y = p[0] - C0[0], p[1] - C0[1]
    c, s = math.cos(TH), math.sin(TH)
    return (M0[0] + SC * (c * x - s * y), M0[1] + SC * (s * x + c * y))


def pts(s):
    return [tuple(float(v) for v in q.split(',')) for q in s.split()]


def pull_in(ps, a=2.4):
    """The icon's two top feather tips sit about half a pixel left of where the cursor's map to: move them left."""
    sm = lambda t: 0.0 if t <= 0 else 1.0 if t >= 1 else t * t * (3 - 2 * t)
    return [(x - a * sm((x - 92) / 16) * sm((50 - y) / 8), y) for x, y in ps]


def mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(4))


class Painter:
    """Paints 128-frame shapes onto a supersampled canvas: 32-frame point q lands at (ox + k*qx, oy + k*qy).

    The silhouette is filled black (the outline); everything painted after is clipped to it, shrunk by rim, except
    what goes on the top layer."""

    def __init__(self, size, k, ox, oy, black):
        self.size, self.k, self.ox, self.oy, self.black = size, k, ox, oy, black
        self.base = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        self.paint = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        self.top = Image.new('RGBA', (size, size), (0, 0, 0, 0))

    def C(self, p):
        q = taxi(p)
        return (self.ox + self.k * q[0], self.oy + self.k * q[1])

    def W(self, w):           # a 128-frame width in canvas px
        return w * SC * self.k

    def mask(self, ps):
        m = Image.new('L', (self.size, self.size), 0)
        ImageDraw.Draw(m).polygon([self.C(p) for p in ps], fill=255)
        return m

    def silhouette(self, ps, rim):
        m = self.mask(ps)
        self.base.paste(Image.new('RGBA', self.base.size, self.black), (0, 0), m)
        self.silmask = m
        clip = m.copy()
        d = ImageDraw.Draw(clip)
        q = [self.C(p) for p in ps]
        r = rim * self.k
        d.line(q + [q[0]], fill=0, width=int(round(2 * r)), joint='curve')
        for x, y in q:
            d.ellipse((x - r, y - r, x + r, y + r), fill=0)
        self.clip = clip

    def fill(self, ps, col, layer=None):
        (layer or self.paint).paste(Image.new('RGBA', self.base.size, col), (0, 0), self.mask(ps))

    def _put(self, arr, ps, layer, blend):
        im = Image.fromarray(arr.astype(np.uint8), 'RGBA')
        tgt = layer or self.paint
        if blend:             # over what is there, by the gradient's own alpha
            a = np.asarray(im.getchannel('A'), np.float32) * np.asarray(self.mask(ps), np.float32) / 255
            im.putalpha(Image.fromarray(a.astype(np.uint8)))
            tgt.alpha_composite(im)
        else:
            tgt.paste(im, (0, 0), self.mask(ps))

    def _ramp(self, t, stops):
        out = np.zeros((self.size, self.size, 4), np.float32)
        ts = [s[0] for s in stops]
        for c in range(4):
            out[..., c] = np.interp(t, ts, [s[1][c] for s in stops])
        return out

    def grad(self, ps, a, b, stops, layer=None, blend=False):
        """Linear gradient from 128-frame point a (t=0) to b (t=1); stops = [(t, rgba), ...]."""
        A, B = np.array(self.C(a)), np.array(self.C(b))
        yy, xx = np.mgrid[0:self.size, 0:self.size].astype(np.float32) + 0.5
        d = B - A
        t = np.clip(((xx - A[0]) * d[0] + (yy - A[1]) * d[1]) / float(d @ d), 0, 1)
        self._put(self._ramp(t, stops), ps, layer, blend)

    def radial(self, ps, c, r, stops, layer=None, blend=False, sx=1.0):
        """Radial gradient from 128-frame point c (t=0) out to radius r (t=1), squeezed across by sx."""
        C = np.array(self.C(c))
        yy, xx = np.mgrid[0:self.size, 0:self.size].astype(np.float32) + 0.5
        t = np.clip(np.hypot((xx - C[0]) / sx, yy - C[1]) / self.W(r), 0, 1)
        self._put(self._ramp(t, stops), ps, layer, blend)

    def stroke(self, ps, w, col, layer=None):
        q = [self.C(p) for p in ps]
        d = ImageDraw.Draw(layer or self.paint)
        d.line(q, fill=col, width=max(1, int(round(self.W(w)))), joint='curve')
        r = self.W(w) / 2
        for x, y in (q[0], q[-1]):
            d.ellipse((x - r, y - r, x + r, y + r), fill=col)

    def taper(self, ps, w0, w1, col, layer=None):
        """A stroke narrowing from width w0 at ps[0] to w1 at ps[-1] (a wedge), as one polygon."""
        n = len(ps)
        L = [0.0]
        for i in range(1, n):
            L.append(L[-1] + math.dist(ps[i - 1], ps[i]))
        left, right = [], []
        for i, p in enumerate(ps):
            a, b = ps[max(0, i - 1)], ps[min(n - 1, i + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            h = math.hypot(dx, dy) or 1
            nx, ny = -dy / h, dx / h
            w = (w0 + (w1 - w0) * L[i] / L[-1]) / 2
            left.append((p[0] + nx * w, p[1] + ny * w))
            right.append((p[0] - nx * w, p[1] - ny * w))
        self.fill(left + right[::-1], col, layer)

    def dot(self, c, r, col, layer=None):
        x, y = self.C(c)
        R = self.W(r)
        ImageDraw.Draw(layer or self.paint).ellipse((x - R, y - R, x + R, y + R), fill=col)

    def result(self):
        out = self.base.copy()
        for layer, m in ((self.paint, self.clip), (self.top, self.silmask)):
            im = layer.copy()
            a = np.asarray(im.getchannel('A'), np.float32) * np.asarray(m, np.float32) / 255
            im.putalpha(Image.fromarray(a.astype(np.uint8)))
            out.alpha_composite(im)
        return out


# ------------------------------------------------------------------ the parts, in the cursor's 128 px frame
# its silhouette, dark outline included
SIL = pull_in(pts(
    "115.5,14.4 102.5,19.1 95.5,22.6 93.5,23.1 84.5,28.1 82.5,29.9 79.5,30.8 66.5,33.3 61.5,32.0 51.5,33.0 "
    "36.5,36.2 33.5,38.7 32.1,40.5 31.7,43.5 32.1,45.5 36.5,49.8 38.9,53.5 39.8,56.5 41.1,65.5 45.2,68.5 "
    "42.7,72.5 36.4,77.5 35.5,81.5 34.4,82.5 28.5,84.8 19.5,87.1 16.5,89.8 14.3,94.5 13.4,100.5 14.1,104.5 "
    "16.0,107.5 16.2,114.5 17.5,116.3 19.5,117.1 22.5,120.5 24.5,121.9 30.5,123.4 36.5,122.9 37.5,122.2 "
    "45.5,120.7 64.5,112.9 76.5,100.2 84.5,103.5 95.5,99.8 98.5,98.1 99.8,95.5 100.6,88.5 102.9,84.5 "
    "103.1,82.5 102.9,80.5 101.2,78.5 97.9,68.5 96.0,64.5 96.4,63.5 98.5,62.9 101.0,60.5 101.6,58.5 "
    "100.9,56.5 99.2,54.5 109.5,47.0 110.0,44.5 109.5,42.5 113.5,39.7 117.9,34.5 118.2,31.5 116.9,28.5 "
    "121.7,21.5 122.5,17.5 121.7,15.5 119.5,14.2"))

# the wing, traced to the bright edge of the art (its dark outline is left to the silhouette and the seams): the
# leading edge from the corner where it folds down over the shaft up to the tip, the trailing edge with its four
# feather ends and three notches, F4's lower edge, down the strap's right side to the stud and up its left side
LEAD = pull_in(pts(
    "58,53.4 60,52 63.5,50 66,48 68.5,46 70.5,44 72.5,42 74,40 75.5,39 76.5,38 78,37 79,36 80.5,35 81.5,34 "
    "83,33 84,32 85.5,31 87,30 88.5,29 90,28 92,27 94,26 96,25 98,24 100,23 102,22 104.5,21 107.5,20 "
    "110.5,19 113,18 115.5,17"))
T1 = pull_in(pts("117.5,16.6 119.3,17.2 119.2,18.5 118.6,20 117.8,21.2 117,22.2 116.3,23.3 115.6,24.5 114.8,25.6 "
                 "113.8,26.7 112.8,27.8 111.5,28.8 110,29.6"))                     # F1's end, down to notch N1
N1, N2, N3 = pull_in([(107.4, 31.2), (99.4, 44.2), (92.4, 55.3)])
T2 = pull_in(pts("110,31.4 112,31 113.5,31.2 114.6,32.3 114.4,33.6 113.8,34.6 113,35.5 112,36.5 111,37.5 "
                 "109.6,38.5 108.4,39.5 106.8,40.5 105.5,41.4 103.8,42.3 101.8,43.3"))   # F2's end
T3 = pull_in(pts("101,44.8 103,45 106,45.1 105.5,46 104.2,46.9 103.2,47.8 101.8,48.8 100.4,49.8 99,50.6 97.6,51.5 "
                 "96.3,52.4 95.2,53.3 94.3,54.2"))                                 # F3's end
T4 = pts("94,55.9 95.5,56.3 96.8,57 97.8,58 98.2,59 97,60 95.5,60.5 92,61.2 88,61.8 84.5,62.4 81.5,63.2 "
         "79.5,64.2 78,65.5")                                                      # F4's end and lower edge
STRAP_R = pts("76.6,67 75.8,70.5 75.8,73.5")
STRAP_L = pts("69.5,73 68.3,70 66,66.5 62.5,63 61.2,60 59.5,57.5 58.3,54.5")
WING = LEAD + T1 + [N1] + T2 + [N2] + T3 + [N3] + T4 + STRAP_R + pts("72.8,79") + STRAP_L
P1 = pull_in(pts("107.4,31.2 100,33.6 92,35.8 86,38.4 81,41 76,44 71,47.5"))       # F1 over F2, notch to root
P2 = pull_in(pts("99.4,44.2 92,44.2 86,44.8 80,46.5 74,50"))                        # F2 over F3
P3 = pull_in(pts("92.4,55.3 88,54.8 82,54.5 76,55.5 71,57.5"))                      # F3 over F4
F1 = LEAD[3:] + T1 + P1
F2 = P1[::-1] + T2 + P2
F3 = P2[::-1] + T3 + P3
F4 = P3[::-1] + T4 + pts("76,64.5 72,61")
SLITS = [pull_in(pts(s)) for s in ("112.8,30 107.4,31.2", "106.8,44 99.4,44.2", "96.8,55 92.4,55.3")]
STRAP = pts("58,53.4 60,52 63.5,50 65.6,49.6 67.6,52.6 68.6,57.6 69.6,63 71.2,68.4 73.2,72.4 69.5,73 68.3,70 "
            "66,66.5 62.5,63 61.2,60 59.5,57.5 58.3,54.5")
STUD = ((72.8, 75.6), 3.9)

# the boot
CUFF = pts("29,40 34,36 40,34 46,32.5 52,31.5 57.4,31 57.4,40.6 54,41.9 48,42.9 42,43.6 36.5,44.6 30,47")
LIP = pts("33,44.6 35.6,42.2 39.8,40.4 46,38.4 52,37 56.8,36.4")                   # the cuff's rolled lip
PLATE = pts("57.4,31 64.9,31 64.9,41 64.4,46.6 62.3,50.4 58.3,52.8 57.6,47")       # the cuff's upright plate
LEATHER_TOP = pts("64.9,29.5 87,24 82.8,33 76.4,37.8 72,41.6 69,44.6 65.4,47.9 64.4,46.6")
SHAFT = pts("29,45 36.5,44.6 42,43.6 48,42.9 54,41.9 57.4,40.6 57.6,47 58.3,52.8 61,57.8 63,62.6 55,63.3 48,63.5 "
            "42.8,63.3 38,63.5 36,57 34,51 30,47.5")
INSTEP = pts("47.5,68 54,67.4 61,67.2 64.6,69.5 64.6,75.5 61.5,80.5 58.5,84.8 55,89 51.5,88.8 46,85 39,80 "
             "38.5,77.5 42.5,74 45.5,70.5")
BEVEL = pts("38.8,77.6 42,81.2 46,84.6 51.5,88.6")                                 # the instep plate's bright rim
BEVEL_IN = pts("44.2,76.6 47.5,80.4 51.5,83.6 54.5,85.6")                          # and its inner edge
LEATHER = pts("52,90 57,86 61,80 65,74.5 69.5,76.5 76,77 79.5,80 80.5,86 77,91.5 68,95.5 58,99.5 52,99.5 50,94")
TOE = pts("35,80.5 28,82.5 18.5,85 14,88.5 11.5,94.5 11,100.5 12,105.5 14.5,109 23,109.2 30,108.8 38,107.2 "
          "44,104.9 50,102.3 54,99.3 52,95 48.5,91 44,87.2 40,84.4")
WELT = pts("14.5,109.4 23,110.3 30,110.1 40,108.7 50,104.7 60,99.9 66,96.6 72.2,92.8 81.2,88.5 88.9,86.5 95,84.7 "
           "101,82.9 104,82.2")
SOLE = pts("13,107.5 16.5,109.3 23,110.7 30,110.6 40,109.2 50,105.2 60,100.4 66,97.2 72.2,93.4 77,91.6 80,95 "
           "78.5,100 73,105 68,109 65,114 55,118.5 46,122.5 37,124.5 30,125.5 23,124 19,120.5 15.5,117 14.5,113")
WAIST = pts("58,102 60,100.6 66,97.4 72.2,93.6 77,91.8 80,95 78.5,100 73,105 68,109 62,112 58,110")   # the arch
HEEL = pts("79.8,69.5 80.5,67.6 84,66.8 88,66.3 92,65.6 96,65.2 100,69 103.5,79 104.5,84.5 101,83.2 95,84.9 "
           "88.9,86.7 83,88.4 80.6,87 79.6,82 79.4,75")
BLOCK = pts("77,91.4 81.2,88.8 88.9,86.8 95,85 101,83.2 103,88 101.5,96 98.5,99.5 95.5,101.5 84.5,105 76,101.5 "
            "75.5,95")

PALE = (255, 240, 160, 255)   # pale gold, between hi and white


def gold_ramp(gold, black, white):
    """V(L): our colour at luminance L (0-100), up the ramp black, deep, lo, two pale mid-tones (less orange than
    gold mid), hi, pale gold, white."""
    lum = lambda c: (0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]) / 255 * 100
    ramp = [black, gold['deep'], gold['lo'], mix(gold['hi'], gold['lo'], 0.6), mix(gold['hi'], gold['lo'], 0.3),
            gold['hi'], PALE, white]
    ramp = [(lum(c), c) for c in ramp]

    def V(L):
        for (l0, c0), (l1, c1) in zip(ramp, ramp[1:]):
            if L <= l1:
                return mix(c0, c1, max(0.0, (L - l0) / (l1 - l0)))
        return white
    return V


def draw(p, V, white, rim):
    S = lambda *pairs: [(t, V(L)) for t, L in pairs]     # gradient stops from (t, luminance) pairs
    clear = (0, 0, 0, 0)
    p.silhouette(SIL, rim)
    p.fill(SIL, V(42))                                  # what shows between the parts: dark seams
    # ---- shaft and cuff
    p.fill(LEATHER_TOP, V(44))
    p.grad(CUFF, (44, 34), (44, 44), S((0, 58), (1, 70)))
    p.grad(PLATE, (61, 34), (61, 50), S((0, 88), (0.3, 84), (0.65, 60), (1, 48)))
    p.grad(SHAFT, (39, 50), (58, 50), S((0, 34), (0.22, 72), (0.42, 87), (0.58, 82), (0.75, 62), (1, 56)))
    p.grad(SHAFT, (50, 55), (50, 63.5), [(0, clear), (1, mix(V(50), clear, 0.45))], blend=True)
    p.stroke(pts("57,54.5 58,57.5 59.6,60.5 60.5,63.5 63,66.5 66,70"), 2.0, V(40))     # shadow along the strap
    p.stroke(pts("36.5,42.9 42,42.2 48,41.5 54,40.7 57,40.3"), 1.6, V(46))             # under the cuff's roll
    p.stroke(LIP[:3], 2.4, V(86))
    # ---- instep plate, leather, heel
    p.grad(INSTEP, (52, 67.4), (52, 89), S((0, 62), (0.14, 84), (0.45, 89), (0.8, 85), (1, 76)))
    p.grad(INSTEP, (52, 76), (65, 76), [(0, clear), (0.62, clear), (1, mix(V(48), clear, 0.25))], blend=True)
    p.stroke(BEVEL_IN, 1.0, V(66))
    p.stroke(BEVEL, 2.0, V(90))
    p.grad(LEATHER, (62, 78), (66, 98), S((0, 52), (1, 42)))
    p.radial(HEEL, (86.5, 73.5), 16, S((0, 84), (0.5, 76), (1, 58)), sx=0.8)
    p.grad(HEEL, (90, 65.5), (90, 70.5), [(0, mix(V(46), clear, 0.2)), (1, clear)], blend=True)
    p.grad(BLOCK, (88, 86), (88, 103), S((0, 56), (1, 36)))
    # ---- toe cap, sole, welt
    p.grad(SOLE, (40, 109), (40, 123), S((0, 56), (0.5, 46), (1, 28)))
    p.radial(WAIST, (72.5, 100), 9, [(0, V(22)), (0.55, V(22)), (1, clear)], blend=True)    # the arch in shadow
    p.grad(TOE, (30, 85), (30, 108), S((0, 92), (0.25, 88), (0.5, 76), (0.72, 60), (1, 50)))
    p.grad(TOE, (12, 98), (24, 98), [(0, mix(V(40), clear, 0.3)), (1, clear)], blend=True)   # its rounded front
    p.dot((24, 90), 2.2, V(97))
    p.stroke(WELT, 3.0, V(76))
    p.stroke(pts("38,109 44,106.6 50,104.7"), 2.6, V(84))
    p.stroke(pts("50,104.7 60,99.9 66,96.6 72.2,92.8"), 2.8, V(88))
    p.stroke(pts("73,92.4 79,89.4 85,87.4"), 2.4, V(86))
    # ---- wing: root in shadow, each feather brightening toward its tip, the leading edge folding down as the strap
    p.stroke(LEAD[8:] + T1 + [N1] + T2 + [N2] + T3 + [N3] + T4, 5.0, V(16))   # the wing's dark outline
    p.fill(WING, V(74))
    p.grad(F4, (72, 59), (101, 58), S((0, 74), (0.5, 80), (1, 86)))
    p.grad(F3, (73, 55), (110, 44.5), S((0, 72), (0.45, 80), (1, 88)))
    p.grad(F2, (74, 48), (118, 31), S((0, 72), (0.4, 80), (1, 88)))
    p.grad(F1, (70, 46), (121, 14), S((0, 80), (0.3, 84), (1, 90)))
    for q in (P1, P2, P3):
        p.stroke(q, 1.2, V(70))
    p.grad(STRAP, (61, 52), (71, 73), S((0, 90), (0.6, 86), (1, 82)))
    p.stroke(LEAD[:6], 2.4, V(92))
    c, r = STUD
    p.dot(c, r + 1.0, V(54))
    p.dot(c, r, V(88))
    p.dot((c[0] + 1.0, c[1] - 1.2), 1.4, white)
    for s in SLITS:
        p.taper(s, 2.2, 0.7, V(30))


def winged_boot(size, k, ox, oy, gold, black, white, rim=0.65):
    """The boot on a clear size x size canvas, its 32 px frame scaled by k and offset by (ox, oy)."""
    p = Painter(size, k, ox, oy, black)
    draw(p, gold_ramp(gold, black, white), white, rim)
    return p.result()
