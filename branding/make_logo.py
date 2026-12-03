"""Draw the NoobQuest logo (project avatar for CurseForge and the like).

Original art, drawn only from shapes (no fonts, no game assets): a golden quest "!" on a night-blue
badge, with a dotted footpath ending in a waypoint arrow that points at it, which is what the addon does
(it walks you to your next quest).

    python branding/make_logo.py

Writes branding/logo_1024.png (master), logo_512.png and logo_400.png next to this script.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter

S = 2048  # drawing size; downsampled for clean anti-aliasing
HERE = os.path.dirname(os.path.abspath(__file__))


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(len(a)))


def radial_bg(size, inner, outer, cx, cy, r):
    img = Image.new("RGBA", (size, size))
    px = img.load()
    for y in range(size):
        for x in range(size):
            d = min(1.0, math.hypot(x - cx, y - cy) / r)
            px[x, y] = lerp(inner, outer, d ** 1.4) + (255,)
    return img


def vertical_gradient(size, stops):
    """stops: list of (t, rgb). Returns an RGBA image size x size."""
    img = Image.new("RGBA", (size, size))
    d = ImageDraw.Draw(img)
    for y in range(size):
        t = y / (size - 1)
        for i in range(len(stops) - 1):
            t0, c0 = stops[i]
            t1, c1 = stops[i + 1]
            if t0 <= t <= t1:
                c = lerp(c0, c1, (t - t0) / (t1 - t0))
                break
        d.line([(0, y), (size, y)], fill=c + (255,))
    return img


def rounded_mask(size, inset, radius):
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).rounded_rectangle([inset, inset, size - inset, size - inset], radius, fill=255)
    return m


def bang_mask(size, scale=1.0, dx=0, dy=0):
    """The '!' as a mask: a tapered, rounded bar and a round dot."""
    m = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    cx = size * 0.5 + dx
    top, bottom = size * 0.17 + dy, size * 0.60 + dy
    wt, wb = size * 0.125 * scale, size * 0.07 * scale  # half widths top / bottom
    d.polygon([(cx - wt, top + wt * 0.6), (cx + wt, top + wt * 0.6), (cx + wb, bottom), (cx - wb, bottom)], fill=255)
    d.ellipse([cx - wt, top, cx + wt, top + wt * 1.3], fill=255)  # rounded top
    d.ellipse([cx - wb, bottom - wb, cx + wb, bottom + wb], fill=255)  # rounded bottom
    r = size * 0.085 * scale
    dc = size * 0.735 + dy
    d.ellipse([cx - r, dc - r, cx + r, dc + r], fill=255)
    return m


def grow(mask, px):
    return mask.filter(ImageFilter.MaxFilter(px | 1))


def main():
    canvas = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    # Badge: night-blue radial background inside a gold rim.
    inset, radius = S * 0.02, S * 0.2
    rim = vertical_gradient(S, [(0, (255, 226, 140)), (0.5, (214, 154, 46)), (1, (122, 74, 18))])
    canvas.paste(rim, (0, 0), rounded_mask(S, inset, radius))
    dark_edge = Image.new("RGBA", (S, S), (40, 22, 6, 255))
    canvas.paste(dark_edge, (0, 0), rounded_mask(S, inset + S * 0.035, radius * 0.86))
    bg = radial_bg(S // 4, (44, 74, 140), (10, 14, 34), S // 8, S // 10, S // 4 * 0.78).resize((S, S), Image.BICUBIC)
    canvas.paste(bg, (0, 0), rounded_mask(S, inset + S * 0.045, radius * 0.82))

    # Soft golden glow behind the '!'.
    glow = Image.new("RGBA", (S, S), (255, 196, 70, 0))
    gm = bang_mask(S, 1.0).filter(ImageFilter.GaussianBlur(S * 0.06))
    gm = gm.point(lambda v: int(v * 0.75))
    glow.putalpha(gm)
    canvas = Image.alpha_composite(canvas, glow)

    # Stars.
    d = ImageDraw.Draw(canvas)
    for (x, y, r) in [(0.2, 0.2, 7), (0.8, 0.17, 9), (0.86, 0.42, 6), (0.16, 0.45, 5), (0.28, 0.12, 4),
                      (0.72, 0.28, 4), (0.12, 0.3, 4)]:
        d.ellipse([x * S - r * 2, y * S - r * 2, x * S + r * 2, y * S + r * 2], fill=(220, 230, 255, 220))

    # Dotted footpath winding from bottom-left up to the '!' dot.
    pts = []
    for i in range(0, 101):
        t = i / 100
        # cubic bezier
        p0, p1, p2, p3 = (0.14, 0.86), (0.16, 0.68), (0.27, 0.9), (0.33, 0.77)
        x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0]
        y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1]
        pts.append((x * S, y * S))
    # even spacing along the curve
    dist, last, dots = 0, pts[0], [pts[0]]
    step = S * 0.045
    for p in pts[1:]:
        dist += math.dist(p, last)
        last = p
        if dist >= step:
            dots.append(p)
            dist = 0
    dots = dots[:-1]  # the arrow takes the last spot
    for i, (x, y) in enumerate(dots):
        r = S * (0.012 + 0.008 * i / len(dots))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 220, 130, 235))

    # Waypoint arrow at the end of the path, pointing on toward the '!'.
    ax, ay = pts[-1]
    ang = math.atan2(pts[-1][1] - pts[-8][1], pts[-1][0] - pts[-8][0])
    L = S * 0.075
    def rot(px, py):
        return (ax + px * math.cos(ang) - py * math.sin(ang), ay + px * math.sin(ang) + py * math.cos(ang))
    arrow = [rot(L, 0), rot(-L * 0.7, L * 0.7), rot(-L * 0.3, 0), rot(-L * 0.7, -L * 0.7)]
    outline = [rot(L * 1.25, 0), rot(-L * 0.95, L * 0.95), rot(-L * 0.38, 0), rot(-L * 0.95, -L * 0.95)]
    d.polygon(outline, fill=(30, 16, 4, 255))
    d.polygon(arrow, fill=(110, 220, 120, 255))

    # The '!': dark outline, gold body with vertical gradient, highlight.
    m = bang_mask(S)
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shadow.putalpha(grow(m, int(S * 0.03)).filter(ImageFilter.GaussianBlur(S * 0.012)).point(lambda v: int(v * 0.8)))
    canvas = Image.alpha_composite(canvas, shadow.transform((S, S), Image.AFFINE, (1, 0, -S * 0.01, 0, 1, -S * 0.015)))
    outline_col = Image.new("RGBA", (S, S), (48, 24, 2, 255))
    canvas.paste(outline_col, (0, 0), grow(m, int(S * 0.028)))
    gold = vertical_gradient(S, [(0, (255, 244, 170)), (0.35, (255, 206, 60)), (0.65, (232, 150, 20)),
                                 (1, (170, 92, 8))])
    canvas.paste(gold, (0, 0), m)
    # highlight: left sliver of the bar and dot
    hl = Image.new("L", (S, S), 0)
    hl.paste(m, (0, 0))
    shifted = Image.new("L", (S, S), 0)
    shifted.paste(m, (int(S * 0.03), int(S * 0.01)))
    from PIL import ImageChops
    hl = ImageChops.subtract(hl, shifted).filter(ImageFilter.GaussianBlur(S * 0.004)).point(lambda v: int(v * 0.7))
    white = Image.new("RGBA", (S, S), (255, 255, 230, 255))
    canvas.paste(white, (0, 0), hl)

    master = canvas.resize((1024, 1024), Image.LANCZOS)
    master.save(os.path.join(HERE, "logo_1024.png"))
    for n in (512, 400):
        master.resize((n, n), Image.LANCZOS).save(os.path.join(HERE, "logo_%d.png" % n))
    print("wrote logo_1024.png, logo_512.png, logo_400.png")


if __name__ == "__main__":
    main()
