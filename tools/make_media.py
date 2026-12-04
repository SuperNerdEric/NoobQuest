"""Draw NoobQuest's own art for the embedded navigation (vendor/Nav/media and its ForeverCore media).

    python tools/make_media.py [out_root]   (default: vendor/Nav)

Every image is drawn from shapes (8x supersampled, then reduced): here, the Flight icon's winged boot in
tools/flight_art.py, the Loot icon's sack in tools/loot_art.py and the Kill icon's crossed swords in tools/kill_art.py.
So the addon ships no art copied from another addon. Map pins are gold and bronze, with a
market stall, a zeppelin, a white route dot and two dark gold-framed icons; the arrow is a notched yellow arrowhead and its centre wears an objective icon (white, gold and black: what
you do where it leads), not ShortestPathForever's notched rings or the client's arrow. Glyphs use DejaVu Serif Bold
and Sans Bold (free licences, bundled with matplotlib). Output: uncompressed 32-bit TGA, the sizes the Lua code expects.
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import flight_art
import kill_art
import loot_art

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SS = 8   # supersampling

OUTLINE = (34, 22, 28, 255)
GOLD = {'hi': (255, 226, 92, 255), 'mid': (246, 190, 24, 255), 'lo': (196, 134, 10, 255), 'deep': (140, 88, 8, 255)}
BRONZE = {'hi': (232, 160, 112, 255), 'mid': (204, 128, 84, 255), 'lo': (164, 96, 60, 255), 'deep': (116, 64, 40, 255)}
INNER = (44, 32, 26, 255)
NIGHT = (26, 26, 38, 255)


def canvas(size):
    return Image.new('RGBA', (size * SS, size * SS), (0, 0, 0, 0))


def finish(im, size):
    return im.resize((size, size), Image.LANCZOS)


def save(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, format='TGA', compression=None)


def S(*v):
    return tuple(x * SS for x in v)


def poly(d, pts, fill):
    d.polygon([(x * SS, y * SS) for x, y in pts], fill=fill)


def disc(d, cx, cy, r, fill):
    d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill=fill)


def masked(base, layer, mask_fn):
    """Composite layer onto base where mask_fn(x, y) in base pixels is true."""
    w, h = base.size
    m = Image.new('L', (w, h), 0)
    md = ImageDraw.Draw(m)
    mask_fn(md, w, h)
    base.paste(layer, (0, 0), Image.composite(layer.getchannel('A'), Image.new('L', (w, h), 0), m))


def teardrop(cx, cy, r, tip, n=96):
    """Map-pin outline: a circle of radius r at (cx, cy) closed by tangent lines to a point at (cx, tip)."""
    dy = tip - cy
    a = math.asin(r / dy)                  # half angle at the tip
    t = math.pi / 2 - a                    # tangent point angle measured from straight down
    pts = [(cx, tip)]
    start, end = math.pi / 2 + t, math.pi / 2 - t + 2 * math.pi   # sweep over the top (screen y down)
    for i in range(n + 1):
        ang = start + (end - start) * i / n
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def diamond(d, cx, cy, r, pal, outline=True):
    if outline:
        poly(d, [(cx, cy - r - 2), (cx + r + 2, cy), (cx, cy + r + 2), (cx - r - 2, cy)], OUTLINE)
    poly(d, [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], pal['mid'])
    poly(d, [(cx, cy - r), (cx, cy), (cx - r, cy)], pal['hi'])
    poly(d, [(cx, cy + r), (cx, cy), (cx + r, cy)], pal['lo'])


def pin(pal):
    """128x128 goal pin; its point is the bottom centre of the square."""
    im = canvas(128)
    d = ImageDraw.Draw(im)
    cx, cy, r = 64, 50, 40
    poly(d, teardrop(cx, cy, r + 4, 127), OUTLINE)
    body = canvas(128)
    bd = ImageDraw.Draw(body)
    poly(bd, teardrop(cx, cy, r, 121), pal['lo'])
    im.alpha_composite(body)
    light = canvas(128)
    poly(ImageDraw.Draw(light), teardrop(cx, cy, r, 121), pal['mid'])
    masked(im, light, lambda md, w, h: md.rectangle((0, 0, w // 2, h), fill=255))
    shine = canvas(128)
    sd = ImageDraw.Draw(shine)
    sd.arc(S(cx - r + 5, cy - r + 5, cx + r - 5, cy + r - 5), 200, 300, fill=pal['hi'], width=4 * SS)
    im.alpha_composite(shine)
    disc(d, cx, cy, 27, pal['deep'])
    disc(d, cx, cy, 23, OUTLINE)
    disc(d, cx, cy, 21, INNER)
    diamond(d, cx, cy, 11, pal)
    return finish(im, 128)


def ring_base():
    """64x64 gold ring with four compass points around a dark centre."""
    im = canvas(64)
    d = ImageDraw.Draw(im)
    c = 32
    for ang in (0, 90, 180, 270):   # compass points: outline, then gold
        for grow, col in ((2.2, OUTLINE), (0, GOLD['mid'])):
            a = math.radians(ang)
            tipr, baser, half = 31 + grow * 0.3, 20, 6 + grow
            ux, uy = math.cos(a), math.sin(a)
            px, py = -uy, ux
            poly(d, [(c + ux * tipr, c + uy * tipr), (c + ux * baser + px * half, c + uy * baser + py * half),
                     (c + ux * baser - px * half, c + uy * baser - py * half)], col)
    disc(d, c, c, 26, OUTLINE)
    disc(d, c, c, 24, GOLD['lo'])
    top = canvas(64)
    disc(ImageDraw.Draw(top), c, c, 24, GOLD['mid'])
    masked(im, top, lambda md, w, h: md.polygon([(0, 0), (w, 0), (0, h)], fill=255))
    shine = canvas(64)
    ImageDraw.Draw(shine).arc(S(c - 22, c - 22, c + 22, c + 22), 190, 260, fill=GOLD['hi'], width=2 * SS)
    im.alpha_composite(shine)
    disc(d, c, c, 19, OUTLINE)
    disc(d, c, c, 17.5, NIGHT)
    return im


FONT = None


def font(px):
    global FONT
    if FONT is None:
        import matplotlib
        FONT = os.path.join(os.path.dirname(matplotlib.__file__), 'mpl-data', 'fonts', 'ttf', 'DejaVuSerif-Bold.ttf')
    return ImageFont.truetype(FONT, px)


def numbered(n):
    im = ring_base()
    d = ImageDraw.Draw(im)
    text = str(n)
    f = font((29 if len(text) == 1 else 21) * SS)
    box = d.textbbox((0, 0), text, font=f, stroke_width=int(1.6 * SS))
    w, h = box[2] - box[0], box[3] - box[1]
    x, y = 32 * SS - w / 2 - box[0], 32 * SS - h / 2 - box[1]
    d.text((x, y), text, font=f, fill=GOLD['mid'], stroke_width=int(1.6 * SS), stroke_fill=OUTLINE)
    return finish(im, 64)


def ring_diamond():
    im = ring_base()
    diamond(ImageDraw.Draw(im), 32, 32, 9, GOLD)
    return finish(im, 64)


def dot():
    im = canvas(32)
    disc(ImageDraw.Draw(im), 16, 16, 15.5, (255, 255, 255, 255))
    return finish(im, 32)


def icon_frame():
    im = canvas(64)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(S(1, 1, 63, 63), radius=7 * SS, fill=(150, 104, 40, 255))
    d.rounded_rectangle(S(2.5, 2.5, 61.5, 61.5), radius=6 * SS, fill=(224, 176, 92, 255))
    d.rounded_rectangle(S(4, 4, 60, 60), radius=5 * SS, fill=(30, 20, 14, 255))
    glow = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse(S(8, 6, 56, 54), fill=(74, 54, 36, 255))
    glow = glow.filter(ImageFilter.GaussianBlur(9 * SS))
    inner = Image.new('L', im.size, 0)
    ImageDraw.Draw(inner).rounded_rectangle(S(4, 4, 60, 60), radius=5 * SS, fill=255)
    glow.putalpha(Image.composite(glow.getchannel('A'), Image.new('L', im.size, 0), inner))
    im.alpha_composite(glow)
    return im


def nav_icon():
    """The navigation's icon: a gold pin at the end of a dotted trail (gold, then blue) on a framed dark tile."""
    im = icon_frame()
    d = ImageDraw.Draw(im)
    trail = [(13, 50, 4.2, 'g'), (19, 45.5, 2.6, 'g'), (24, 42, 2.6, 'g'), (29, 38.5, 2.6, 'g'), (34, 35, 2.6, 'b'),
             (39, 32.5, 2.6, 'b'), (43.5, 31, 2.4, 'b')]
    for x, y, r, k in trail:
        disc(d, x, y, r + 0.9, OUTLINE)
        disc(d, x, y, r, (236, 180, 60, 255) if k == 'g' else (40, 170, 236, 255))
    cx, cy, r = 47, 18, 9
    poly(d, teardrop(cx, cy, r + 1.4, 35.5), OUTLINE)
    poly(d, teardrop(cx, cy, r, 33.5), (214, 158, 52, 255))
    left = canvas(64)
    poly(ImageDraw.Draw(left), teardrop(cx, cy, r, 33.5), (240, 196, 92, 255))
    masked(im, left, lambda md, w, h: md.rectangle((0, 0, cx * SS, h), fill=255))
    disc(d, cx, cy, 3.6, OUTLINE)
    disc(d, cx, cy, 2.4, (248, 212, 96, 255))
    return finish(im, 64)


def gem_icon():
    """The shared library's icon: a faceted gold hexagon on a framed dark tile."""
    im = icon_frame()
    d = ImageDraw.Draw(im)
    c, R, r = 32, 21, 11
    outer = [(c + R * math.cos(math.radians(90 + 60 * i)), c + R * math.sin(math.radians(90 + 60 * i))) for i in range(6)]
    inner = [(c + r * math.cos(math.radians(90 + 60 * i)), c + r * math.sin(math.radians(90 + 60 * i))) for i in range(6)]
    poly(d, [(c + (R + 1.6) * math.cos(math.radians(90 + 60 * i)), c + (R + 1.6) * math.sin(math.radians(90 + 60 * i)))
             for i in range(6)], (120, 74, 22, 255))
    shades = [(222, 160, 70), (196, 134, 54), (214, 152, 64), (246, 196, 104), (250, 210, 120), (236, 182, 88)]
    for i in range(6):
        j = (i + 1) % 6
        poly(d, [outer[i], outer[j], inner[j], inner[i]], shades[i] + (255,))
    poly(d, inner, (242, 190, 98, 255))
    for i in range(6):
        d.line([S(*outer[i]), S(*inner[i])], fill=(150, 96, 34, 255), width=int(0.8 * SS))
        d.line([S(*inner[i]), S(*inner[(i + 1) % 6])], fill=(150, 96, 34, 255), width=int(0.8 * SS))
    return finish(im, 64)


def town_group():
    """64x64 market stall: striped awning over a stone counter with a sack on it."""
    im = canvas(64)
    d = ImageDraw.Draw(im)
    wood, wood_dk = (120, 78, 52, 255), (82, 52, 36, 255)
    stone, stone_dk, stone_lt = (168, 162, 150, 255), (120, 114, 106, 255), (196, 190, 178, 255)
    # back wall and posts
    d.rectangle(S(12, 22, 52, 40), fill=OUTLINE)
    d.rectangle(S(13.5, 23, 50.5, 40), fill=(70, 56, 50, 255))
    for x in (11, 50):
        d.rectangle(S(x - 1.2, 18, x + 4.2, 56), fill=OUTLINE)
        d.rectangle(S(x, 18, x + 3, 55), fill=wood)
        d.rectangle(S(x + 2, 18, x + 3, 55), fill=wood_dk)
    # awning: slanted roof of alternating stripes, scalloped front edge
    stripes = 7
    x0, x1, ytop, yfront = 7, 57, 8, 22
    poly(d, [(x0 + 3, ytop - 1.5), (x1 - 3, ytop - 1.5), (x1 + 1.5, yfront + 1.5), (x0 - 1.5, yfront + 1.5)], OUTLINE)
    for i in range(stripes):
        a, b = i / stripes, (i + 1) / stripes
        top_a, top_b = x0 + 3 + (x1 - x0 - 6) * a, x0 + 3 + (x1 - x0 - 6) * b
        bot_a, bot_b = x0 + (x1 - x0) * a, x0 + (x1 - x0) * b
        col = (196, 52, 44, 255) if i % 2 == 0 else (238, 226, 204, 255)
        poly(d, [(top_a, ytop), (top_b, ytop), (bot_b, yfront), (bot_a, yfront)], col)
        cx, w = (bot_a + bot_b) / 2, (bot_b - bot_a) / 2
        d.ellipse(S(cx - w - 0.9, yfront - w - 0.4, cx + w + 0.9, yfront + w + 1.4), fill=OUTLINE)
        d.pieslice(S(cx - w, yfront - w, cx + w, yfront + w), 0, 180, fill=col)
    d.line([S(x0 + 3, ytop + 2), S(x1 - 3, ytop + 2)], fill=(255, 255, 255, 70), width=SS)
    # counter
    d.rectangle(S(6, 38, 58, 57), fill=OUTLINE)
    d.rectangle(S(7.5, 39.5, 56.5, 44), fill=stone_lt)
    d.rectangle(S(7.5, 44, 56.5, 55.5), fill=stone)
    for y in (49.5,):
        d.line([S(7.5, y), S(56.5, y)], fill=stone_dk, width=SS)
    for x, y0, y1 in ((20, 44, 49.5), (36, 44, 49.5), (50, 44, 49.5), (14, 49.5, 55.5), (28, 49.5, 55.5), (44, 49.5, 55.5)):
        d.line([S(x, y0), S(x, y1)], fill=stone_dk, width=SS)
    # sack on the counter
    d.ellipse(S(21.5, 28.5, 32.5, 41.5), fill=OUTLINE)
    d.ellipse(S(23, 30, 31, 40.5), fill=(186, 160, 120, 255))
    d.rectangle(S(25, 27.5, 29, 31), fill=OUTLINE)
    d.rectangle(S(25.8, 28.2, 28.2, 30.5), fill=(150, 124, 90, 255))
    return finish(im, 64)


def zeppelin():
    """32x32 gold zeppelin facing right, with ribs, tail fins and a gondola."""
    im = canvas(128)   # drawn at 128 then reduced to 32 (on top of supersampling)
    d = ImageDraw.Draw(im)
    gold, gold_dk, gold_lt = GOLD['mid'], GOLD['lo'], GOLD['hi']

    def P(*v):
        return tuple(x * SS for x in v)
    # tail fins
    for pts in (((22, 50), (4, 30), (14, 30), (34, 46)), ((22, 74), (4, 96), (14, 96), (34, 78))):
        d.polygon([(x * SS, y * SS) for x, y in pts], fill=OUTLINE)
        d.polygon([(x * SS + 2 * SS, y * SS) for x, y in pts[:1]] + [(x * SS + 4 * SS, y * SS) for x, y in pts[1:3]]
                  + [(pts[3][0] * SS, pts[3][1] * SS)], fill=gold_dk)
    # gondola
    d.rounded_rectangle(P(48, 82, 84, 98), radius=5 * SS, fill=OUTLINE)
    d.rounded_rectangle(P(51, 84, 81, 95), radius=4 * SS, fill=gold_dk)
    for x in (58, 66, 74):
        d.rectangle(P(x - 2, 87, x + 2, 91), fill=OUTLINE)
    d.line([P(56, 76), P(54, 84)], fill=OUTLINE, width=3 * SS)
    d.line([P(76, 76), P(78, 84)], fill=OUTLINE, width=3 * SS)
    # envelope
    d.ellipse(P(12, 30, 124, 86), fill=OUTLINE)
    d.ellipse(P(16, 34, 120, 82), fill=gold_dk)
    d.ellipse(P(18, 34, 118, 72), fill=gold)
    d.ellipse(P(36, 38, 104, 52), fill=gold_lt)
    for x in (36, 56, 76, 96):   # ribs
        h = 23 * math.sqrt(max(0.0, 1 - ((x - 68) / 52) ** 2))
        d.arc(P(x - 8, 58 - h, x + 8, 58 + h), 270, 90, fill=OUTLINE, width=2 * SS)
    d.line([P(16, 58), P(120, 58)], fill=(120, 76, 8, 255), width=2 * SS)
    im = finish(im, 128)
    return im.resize((32, 32), Image.LANCZOS)


def back_arrow():
    """Settings window back button: a white left arrow (shaft and open head, round ends), tinted in Lua."""
    im = canvas(64)
    d = ImageDraw.Draw(im)
    w, white = 7, (255, 255, 255, 255)
    tip = (15, 32)
    for a, b in ((tip, (50, 32)), (tip, (31, 16)), (tip, (31, 48))):
        d.line([S(*a), S(*b)], fill=white, width=w * SS)
        for x, y in (a, b):
            disc(d, x, y, w / 2, white)
    return finish(im, 64)


def warning():
    """A warning sign: a white triangle with rounded corners and a cut-out "!", tinted in Lua."""
    im = canvas(64)
    d = ImageDraw.Draw(im)
    white, clear, r = (255, 255, 255, 255), (0, 0, 0, 0), 5
    pts = [(32, 7), (59, 55), (5, 55)]
    poly(d, pts, white)
    for i, (x, y) in enumerate(pts):   # round the corners with fat edges
        x2, y2 = pts[(i + 1) % 3]
        d.line([S(x, y), S(x2, y2)], fill=white, width=2 * r * SS)
        disc(d, x, y, r, white)
    d.rounded_rectangle(S(28.5, 22, 35.5, 41), radius=3 * SS, fill=clear)
    disc(d, 32, 48.5, 4, clear)
    return finish(im, 64)


def chain_icon():
    """Quest chain mark (full route, beside a quest that is part of a chain): two interlocked gold links on a
    diagonal, dark outline, lit on top like the map pins. Full colour: the text shows it as is (|T...|t)."""
    def link(cx):
        lay = canvas(64)
        d = ImageDraw.Draw(lay)
        box = (cx - 16, 21, cx + 16, 43)
        d.rounded_rectangle(S(*box), radius=11 * SS, outline=OUTLINE, width=int(9.5 * SS))
        d.rounded_rectangle(S(box[0] + 1.5, box[1] + 1.5, box[2] - 1.5, box[3] - 1.5), radius=9.5 * SS, outline=GOLD['lo'], width=int(6.5 * SS))
        d.rounded_rectangle(S(box[0] + 1.5, box[1] + 1.5, box[2] - 1.5, box[3] - 1.5), radius=9.5 * SS, outline=GOLD['mid'], width=int(4.5 * SS))
        hi = Image.new('RGBA', lay.size, (0, 0, 0, 0))
        hd = ImageDraw.Draw(hi)
        hd.rounded_rectangle(S(box[0] + 2, box[1] + 1.8, box[2] - 2, box[3] - 2.4), radius=9 * SS, outline=GOLD['hi'], width=int(2 * SS))
        masked(lay, hi, lambda md, w, h: md.rectangle((0, 0, w, 32 * SS), fill=255))   # light on the upper half
        return lay
    a, b = link(20), link(44)
    im = canvas(64)
    im.alpha_composite(a)
    im.alpha_composite(b)
    # interlock: the left link passes back over the right one on the lower crossing
    masked(im, a, lambda md, w, h: md.rectangle(S(26, 32, 38, 46), fill=255))
    im = im.rotate(40, resample=Image.BICUBIC, center=(32 * SS, 32 * SS))
    return finish(im, 64)


def ui_media():
    """NoobQuest's own window art (nq_src/media, copied to <addon>/media by build_nq.py)."""
    save(chain_icon(), os.path.join(ROOT, 'nq_src', 'media', 'Chain.tga'))
    save(back_arrow(), os.path.join(ROOT, 'nq_src', 'media', 'Back.tga'))
    save(warning(), os.path.join(ROOT, 'nq_src', 'media', 'Warning.tga'))


# --- NoobQuest's own arrow (yellow, a notched arrowhead) and objective icons: not the notched rings or the client's
# arrow ShortestPathForever draws, and never loaded from its folder.
RIM = (255, 240, 170, 255)   # the arrow's pale yellow rim


# Objective icons for the arrow's centre, the stop pin and the compass: what you do where the arrow leads.
# White, gold and black only. Names must match tools/build_nq.py ICONS.
BLACK = (16, 12, 10, 255)
INK = (34, 26, 22, 255)          # the badge's black centre, a touch lifted so the outline reads against it
WHITE = (255, 255, 255, 255)
SHADE = (214, 214, 214, 255)     # white's shaded side (minor gradient)
STONE = (172, 172, 172, 255)     # white in deeper shade: the inside of the cave's mouth


def badge_base():
    """64x64 objective icon base: gold ring, black outline, black centre the symbol sits on."""
    im = canvas(64)
    d = ImageDraw.Draw(im)
    c = 32
    disc(d, c, c, 31.5, BLACK)
    disc(d, c, c, 30, GOLD['lo'])
    top = canvas(64)
    disc(ImageDraw.Draw(top), c, c, 30, GOLD['mid'])
    masked(im, top, lambda md, w, h: md.polygon([(0, 0), (w, 0), (0, h)], fill=255))
    shine = canvas(64)
    ImageDraw.Draw(shine).arc(S(c - 29, c - 29, c + 29, c + 29), 195, 255, fill=GOLD['hi'], width=int(1.5 * SS))
    im.alpha_composite(shine)
    disc(d, c, c, 27, BLACK)
    disc(d, c, c, 26, INK)
    return im


def line(d, a, b, w, col):
    d.line([S(*a), S(*b)], fill=col, width=int(w * SS))
    for x, y in (a, b):
        disc(d, x, y, w / 2, col)


def outlined_poly(d, pts, fill, edge=1.8):
    """A polygon filled with fill and outlined in black, edge px wide, outside it."""
    q = [S(*p) for p in pts]
    d.polygon(q, fill=BLACK)
    d.line(q + [q[0]], fill=BLACK, width=int(2 * edge * SS), joint='curve')
    for x, y in q:
        d.ellipse((x - edge * SS, y - edge * SS, x + edge * SS, y + edge * SS), fill=BLACK)
    d.polygon(q, fill=fill)


def icon_font(px, serif=False):
    import matplotlib
    name = 'DejaVuSerif-Bold.ttf' if serif else 'DejaVuSans-Bold.ttf'
    return ImageFont.truetype(os.path.join(os.path.dirname(matplotlib.__file__), 'mpl-data', 'fonts', 'ttf', name), px)


def glyph(text, col, px=34, dy=0):
    im = badge_base()
    d = ImageDraw.Draw(im)
    f = icon_font(px * SS)
    box = d.textbbox((0, 0), text, font=f, stroke_width=int(1.8 * SS))
    w, h = box[2] - box[0], box[3] - box[1]
    d.text((32 * SS - w / 2 - box[0], (32 + dy) * SS - h / 2 - box[1]), text, font=f, fill=col,
           stroke_width=int(1.8 * SS), stroke_fill=BLACK)
    return finish(im, 64)


def accept():
    return glyph('!', GOLD['mid'], 36)


def turnin():
    return glyph('?', GOLD['mid'], 34)


def kill():
    """Two crossed swords after the game's old in-combat portrait icon, steel and gold (tools/kill_art.py draws them)."""
    im = badge_base()
    k, cx, cy = 2.0, 15.0, 17.1   # the icon's 32 px frame, scaled up about (cx, cy) onto the badge's centre
    im.alpha_composite(kill_art.crossed_swords(64 * SS, k * SS, (32 - k * cx) * SS, (32 - k * cy) * SS, GOLD, BLACK, WHITE))
    return finish(im, 64)


def loot():
    """A tied sack after the game's loot-cursor bag, in our gold (tools/loot_art.py draws it)."""
    im = badge_base()
    k, cx, cy = 1.5, 15.5, 16.0   # the bag's 32 px frame, scaled up about its middle (cx, cy) onto the badge's centre
    im.alpha_composite(loot_art.sack(64 * SS, k * SS, (32 - k * cx) * SS, (32 - k * cy) * SS, GOLD, BLACK, WHITE))
    return finish(im, 64)


def gather():
    """A leafy herb sprig: white leaves on a gold stem (picking things up in the world: herbs, crates, eggs,
    ore, books, shrines)."""
    im = badge_base()
    d = ImageDraw.Draw(im)
    leaves = [((32, 18), 0, 9), ((25, 28), -50, 8), ((39, 28), 50, 8), ((25, 38), -60, 7), ((39, 38), 60, 7)]

    def leaf(cx, cy, ang, ln, g, col):
        a = math.radians(ang - 90)
        ux, uy = math.cos(a), math.sin(a)
        px, py = -uy, ux
        pts = []
        for i in range(25):
            t = i / 24
            w = math.sin(math.pi * t) * (ln * 0.45 + g)
            x = cx + ux * (t - 0.5) * (2 * ln + 2 * g)
            y = cy + uy * (t - 0.5) * (2 * ln + 2 * g)
            pts.append((x + px * w, y + py * w))
        for i in range(24, -1, -1):
            t = i / 24
            w = math.sin(math.pi * t) * (ln * 0.45 + g)
            x = cx + ux * (t - 0.5) * (2 * ln + 2 * g)
            y = cy + uy * (t - 0.5) * (2 * ln + 2 * g)
            pts.append((x - px * w, y - py * w))
        poly(d, pts, col)
    line(d, (32, 22), (32, 50), 5.4, BLACK)
    for (cx, cy), ang, ln in leaves:
        leaf(cx, cy, ang, ln, 1.6, BLACK)
    line(d, (32, 22), (32, 50), 2.6, GOLD['mid'])
    for (cx, cy), ang, ln in leaves:
        leaf(cx, cy, ang, ln, 0, WHITE)
    return finish(im, 64)


def talk():
    """A speech bubble: white, with three black dots."""
    im = badge_base()
    d = ImageDraw.Draw(im)
    for g, col in ((1.6, BLACK), (0, WHITE)):
        d.ellipse(S(15 - g, 17 - g, 49 + g, 41 + g), fill=col)
        poly(d, [(22 - g, 36), (31 + g, 39), (17 - g * 1.4, 49 + g * 1.2)], col)
    for x in (24, 32, 40):
        disc(d, x, 29, 2.6, BLACK)
    return finish(im, 64)


def use():
    """A cog: white teeth and rim, black hub with a gold centre."""
    im = badge_base()
    d = ImageDraw.Draw(im)
    c, n = 32, 8
    for g, col in ((1.6, BLACK), (0, WHITE)):
        for i in range(n):
            a = math.radians(360 / n * i + 360 / n / 2)
            ux, uy, px, py = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
            r0, r1, hw = 11, 17.5 + g, 3.4 + g
            poly(d, [(c + ux * r0 + px * (hw + 1), c + uy * r0 + py * (hw + 1)), (c + ux * r1 + px * hw, c + uy * r1 + py * hw),
                     (c + ux * r1 - px * hw, c + uy * r1 - py * hw), (c + ux * r0 - px * (hw + 1), c + uy * r0 - py * (hw + 1))], col)
        disc(d, c, c, 13 + g, col)
    disc(d, c, c, 6.4, BLACK)
    disc(d, c, c, 3.6, GOLD['mid'])
    return finish(im, 64)


def travel():
    """The generic target, a flag on a pole: white pole, gold pennant (going somewhere, exploring, hearth/inn)."""
    im = badge_base()
    d = ImageDraw.Draw(im)
    flag = [(25, 15), (46, 20.5), (25, 27.5)]
    poly(d, [(23.5, 12.5), (50, 20.5), (23.5, 30.5)], BLACK)
    line(d, (24, 13), (24, 49), 5.2, BLACK)
    poly(d, flag, GOLD['mid'])
    poly(d, [(25, 21), (46, 20.5), (25, 27.5)], GOLD['lo'])
    line(d, (24, 14), (24, 48), 2.8, WHITE)
    d.ellipse(S(17, 46.5, 31, 50.5), fill=BLACK)
    d.ellipse(S(18.5, 47.3, 29.5, 49.7), fill=WHITE)
    return finish(im, 64)


def escort():
    """A shield: white field with a gold cross."""
    im = badge_base()
    d = ImageDraw.Draw(im)

    def shield(g):
        pts = [(18 - g, 15 - g), (46 + g, 15 - g), (46 + g, 29)]
        for i in range(17):
            t = i / 16
            a = math.pi * t
            pts.append((32 + (14 + g) * math.cos(a), 29 + (21 + g) * math.sin(a)))
        pts.append((18 - g, 29))
        return pts
    poly(d, shield(1.8), BLACK)
    poly(d, shield(0), WHITE)
    right = canvas(64)
    poly(ImageDraw.Draw(right), shield(0), SHADE)
    masked(im, right, lambda md, w, h: md.rectangle((32 * SS, 0, w, h), fill=255))
    d.rectangle(S(29.5, 18, 34.5, 45), fill=GOLD['mid'])
    d.rectangle(S(21, 25.5, 43, 30.5), fill=GOLD['mid'])
    return finish(im, 64)


def cave():
    """A rocky outcrop with a cave in its flank: craggy white rock with cracks, a ragged black mouth whose inner wall
    is in shade with two drips hanging in it, a boulder at its foot, gold ground line. (A smooth hill with a round
    arch read as a tent.)"""
    im = badge_base()
    d = ImageDraw.Draw(im)
    outlined_poly(d, [(11, 46), (12, 40), (15.5, 34.5), (18, 33), (20, 26.5), (24.5, 21.5), (28, 21), (31.5, 16),
                      (36, 15), (40, 18.5), (43.5, 19.5), (47, 25), (49.5, 31), (52.5, 37), (53.5, 46)], WHITE)
    poly(d, [(36, 15), (40, 18.5), (43.5, 19.5), (47, 25), (49.5, 31), (52.5, 37), (53.5, 46), (45, 46),
             (43.5, 36.5), (40.5, 27), (37.5, 21)], SHADE)                  # the faces turned from the light
    poly(d, [(12, 40), (15.5, 34.5), (18, 33), (20.5, 36.5), (16, 40.5)], SHADE)
    for crack in ([(36, 15), (37.5, 21), (40.5, 27)], [(24.5, 21.5), (27.5, 26)], [(18, 33), (20.5, 36.5)]):
        d.line([S(*p) for p in crack], fill=BLACK, width=int(1.0 * SS), joint='curve')
    poly(d, [(21, 46), (21.5, 40.5), (24, 35), (28, 31.5), (32.5, 30.5), (37, 31.8), (40.5, 35.5), (42.5, 40.5),
             (43, 46)], BLACK)                                               # the mouth
    poly(d, [(21.5, 46), (21.8, 40.7), (24.3, 35.4), (28.1, 32.1), (26.6, 36.2), (25.6, 41), (25.5, 46)], STONE)
    poly(d, [(29.5, 31.3), (31.8, 30.6), (30.7, 35.2)], STONE)            # drips hanging from its roof
    poly(d, [(35.0, 31.0), (37.3, 32.0), (36.2, 34.4)], STONE)
    outlined_poly(d, [(43.5, 46), (44.5, 41.5), (47.5, 40), (50.5, 42), (51, 46)], WHITE, edge=1.2)   # a boulder
    poly(d, [(47.5, 40), (50.5, 42), (51, 46), (48, 46), (48.2, 42.5)], SHADE)
    d.rectangle(S(12, 45, 52, 48.5), fill=BLACK)
    d.rectangle(S(13.5, 45.8, 50.5, 47.7), fill=GOLD['mid'])
    return finish(im, 64)


def corpse():
    """A gravestone: white stone with a black cross carved in it, on gold ground."""
    im = badge_base()
    d = ImageDraw.Draw(im)
    for g, col in ((1.8, BLACK), (0, WHITE)):
        d.pieslice(S(20 - g, 13 - g, 44 + g, 37 + g), 180, 360, fill=col)
        d.rectangle(S(20 - g, 25, 44 + g, 46 + g), fill=col)
    right = canvas(64)
    rd = ImageDraw.Draw(right)
    rd.pieslice(S(20, 13, 44, 37), 180, 360, fill=SHADE)
    rd.rectangle(S(20, 25, 44, 46), fill=SHADE)
    masked(im, right, lambda md, w, h: md.rectangle((36 * SS, 0, w, h), fill=255))
    d.rectangle(S(30, 18.5, 34, 39), fill=BLACK)
    d.rectangle(S(24.5, 23.5, 39.5, 27.5), fill=BLACK)
    d.rectangle(S(13, 45, 51, 49), fill=BLACK)
    d.rectangle(S(14.5, 45.8, 49.5, 48), fill=GOLD['mid'])
    return finish(im, 64)


def flight():
    """A winged boot after the game's flight-point icon, in our gold (tools/flight_art.py draws it)."""
    im = badge_base()
    k, cx, cy = 1.30, 16.6, 15.6   # the boot's 32 px frame, scaled up about its middle (cx, cy) onto the badge's centre
    im.alpha_composite(flight_art.winged_boot(64 * SS, k * SS, (32 - k * cx) * SS, (32 - k * cy) * SS,
                                              GOLD, BLACK, WHITE))
    return finish(im, 64)


def buy():
    """A gold coin with a white sheen and a black-edged rim."""
    im = badge_base()
    d = ImageDraw.Draw(im)
    disc(d, 32, 32, 16.5, BLACK)
    disc(d, 32, 32, 15, GOLD['lo'])
    top = canvas(64)
    disc(ImageDraw.Draw(top), 32, 32, 15, GOLD['mid'])
    masked(im, top, lambda md, w, h: md.polygon([(0, 0), (w, 0), (0, h)], fill=255))
    disc(d, 32, 32, 11, BLACK)
    disc(d, 32, 32, 10, GOLD['mid'])
    f = icon_font(15 * SS, serif=True)
    box = d.textbbox((0, 0), 'G', font=f)
    w, h = box[2] - box[0], box[3] - box[1]
    d.text((32 * SS - w / 2 - box[0], 32 * SS - h / 2 - box[1]), 'G', font=f, fill=BLACK)
    ImageDraw.Draw(im).arc(S(19, 19, 45, 45), 200, 250, fill=WHITE, width=int(1.8 * SS))
    return finish(im, 64)


OBJECTIVE_ICONS = {'Accept': accept, 'TurnIn': turnin, 'Kill': kill, 'Loot': loot, 'Gather': gather, 'Talk': talk, 'Use': use,
         'Escort': escort, 'Cave': cave, 'Corpse': corpse, 'Flight': flight, 'Buy': buy, 'Travel': travel}


def nav_arrow():
    """64x64 yellow arrowhead pointing up (rotated in Lua), pale-rimmed with a notched tail."""
    im = canvas(64)
    d = ImageDraw.Draw(im)
    outer = [(32, 2), (60, 58), (32, 44), (4, 58)]
    poly(d, outer, OUTLINE)
    poly(d, [(32, 7), (55.5, 54), (32, 41), (8.5, 54)], RIM)
    body = [(32, 13), (50, 49), (32, 37.5), (14, 49)]
    poly(d, body, GOLD['lo'])
    poly(d, [(32, 13), (32, 37.5), (14, 49)], GOLD['mid'])
    poly(d, [(32, 13), (32, 24), (23, 38)], GOLD['hi'])
    return finish(im, 64)


def nav_markers(media):
    """NoobQuest's objective icons and arrow, under Nav/media where only our copy looks them up."""
    folder = os.path.join(media, 'Markers')
    if os.path.isdir(folder):
        for f in os.listdir(folder):   # numbered badges from an older build
            if f.endswith('.tga') and os.path.splitext(f)[0] not in OBJECTIVE_ICONS:
                os.remove(os.path.join(folder, f))
    for name, draw in OBJECTIVE_ICONS.items():
        save(draw(), os.path.join(folder, f'{name}.tga'))
    save(nav_arrow(), os.path.join(media, 'Arrow.tga'))


def main(out=None):
    out = out or os.path.join(ROOT, 'vendor', 'Nav')
    media, core = os.path.join(out, 'media'), os.path.join(out, 'Libs', 'ForeverCore', 'media')
    save(dot(), os.path.join(media, 'Dot.tga'))
    save(nav_icon(), os.path.join(media, 'Icon.tga'))
    save(pin(GOLD), os.path.join(media, 'Pin.tga'))
    save(pin(BRONZE), os.path.join(media, 'PinInactive.tga'))
    save(town_group(), os.path.join(media, 'TownGroup.tga'))
    save(zeppelin(), os.path.join(media, 'Zeppelin.tga'))
    nav_markers(media)
    save(gem_icon(), os.path.join(core, 'Icon.tga'))
    for n in range(1, 26):
        save(numbered(n), os.path.join(core, 'Numbers', f'{n}.tga'))
    save(finish(ring_base(), 64), os.path.join(core, 'Numbers', 'Ring.tga'))
    save(ring_diamond(), os.path.join(core, 'Numbers', 'Diamond.tga'))
    for stale in ('icon-400.png', 'icon.svg'):   # unused upstream art
        p = os.path.join(core, stale)
        if os.path.exists(p):
            os.remove(p)
    ui_media()
    print(f'drew NoobQuest media into {out} and nq_src/media')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
