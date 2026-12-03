"""Draw NoobQuest's own art for the embedded navigation (vendor/Nav/media and its ForeverCore media).

    python tools/make_media.py [out_root]   (default: vendor/Nav)

Every image is drawn here from shapes (8x supersampled, then reduced), so the addon ships no art copied from another
addon. Map pins are gold and bronze, with a market stall, a zeppelin, a white route dot and two dark gold-framed
icons; the step markers and the arrow are NoobQuest's own sky blue, unlike ShortestPathForever's gold rings and the
client's gold arrow. Digits use DejaVu Serif Bold or Sans Bold (free licences, bundled with matplotlib). Output: uncompressed 32-bit TGA, the sizes the Lua code expects.
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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


def ui_media():
    """NoobQuest's own window art (nq_src/media, copied to <addon>/media by build_nq.py)."""
    save(back_arrow(), os.path.join(ROOT, 'nq_src', 'media', 'Back.tga'))
    save(warning(), os.path.join(ROOT, 'nq_src', 'media', 'Warning.tga'))


# --- NoobQuest's own step markers and arrow (sky blue, the addon's chat colour): unlike the gold notched rings and
# the client's gold arrow ShortestPathForever draws, so the two navigations never look alike when both run.
SKY = {'hi': (150, 228, 255, 255), 'mid': (51, 204, 255, 255), 'lo': (20, 138, 214, 255), 'deep': (10, 72, 128, 255)}
WHITE = (255, 255, 255, 255)


def badge():
    """64x64 round sky-blue badge: dark outline, white rim, blue body lit from the top left, dark centre."""
    im = canvas(64)
    d = ImageDraw.Draw(im)
    c = 32
    disc(d, c, c, 30.5, OUTLINE)
    disc(d, c, c, 28.5, WHITE)
    disc(d, c, c, 25.5, SKY['lo'])
    top = canvas(64)
    disc(ImageDraw.Draw(top), c, c, 25.5, SKY['mid'])
    masked(im, top, lambda md, w, h: md.polygon([(0, 0), (w, 0), (0, h)], fill=255))
    shine = canvas(64)
    ImageDraw.Draw(shine).arc(S(c - 23, c - 23, c + 23, c + 23), 195, 255, fill=SKY['hi'], width=2 * SS)
    im.alpha_composite(shine)
    disc(d, c, c, 20, SKY['deep'])
    return im


def sans(px):
    import matplotlib
    return ImageFont.truetype(os.path.join(os.path.dirname(matplotlib.__file__), 'mpl-data', 'fonts', 'ttf',
                                           'DejaVuSans-Bold.ttf'), px)


def badge_number(n):
    im = badge()
    d = ImageDraw.Draw(im)
    text = str(n)
    f = sans((27 if len(text) == 1 else 20) * SS)
    box = d.textbbox((0, 0), text, font=f, stroke_width=int(1.4 * SS))
    w, h = box[2] - box[0], box[3] - box[1]
    d.text((32 * SS - w / 2 - box[0], 32 * SS - h / 2 - box[1]), text, font=f, fill=WHITE,
           stroke_width=int(1.4 * SS), stroke_fill=OUTLINE)
    return finish(im, 64)


def badge_star():
    """The badge for a target with no step number: a white four-point star."""
    im = badge()
    d = ImageDraw.Draw(im)
    c, R, r = 32, 13, 4.5
    for grow, col in ((1.8, OUTLINE), (0, WHITE)):
        pts = []
        for i in range(8):
            a = math.radians(-90 + 45 * i)
            rad = (R if i % 2 == 0 else r) + grow
            pts.append((c + rad * math.cos(a), c + rad * math.sin(a)))
        poly(d, pts, col)
    return finish(im, 64)


def nav_arrow():
    """64x64 sky-blue arrowhead pointing up (rotated in Lua), white-rimmed with a notched tail."""
    im = canvas(64)
    d = ImageDraw.Draw(im)
    outer = [(32, 2), (60, 58), (32, 44), (4, 58)]
    poly(d, outer, OUTLINE)
    poly(d, [(32, 7), (55.5, 54), (32, 41), (8.5, 54)], WHITE)
    body = [(32, 13), (50, 49), (32, 37.5), (14, 49)]
    poly(d, body, SKY['lo'])
    poly(d, [(32, 13), (32, 37.5), (14, 49)], SKY['mid'])
    poly(d, [(32, 13), (32, 24), (23, 38)], SKY['hi'])
    return finish(im, 64)


def nav_markers(media):
    """NoobQuest's step markers and arrow, under Nav/media where only our copy looks them up."""
    for n in range(1, 26):
        save(badge_number(n), os.path.join(media, 'Markers', f'{n}.tga'))
    save(badge_star(), os.path.join(media, 'Markers', 'Goal.tga'))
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
