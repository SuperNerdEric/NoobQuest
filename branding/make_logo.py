"""Draw the NoobQuest logo (project avatar for CurseForge and the like).

Original art, drawn only from shapes (no fonts, no game assets): a friendly robot on a night-blue badge whose antenna
is a golden quest "!" (the dot is the knob on its head). The robot stands for the automatic part: NoobQuest plans,
re-routes and walks you to each quest by itself.

    python branding/make_logo.py

Writes branding/logo_1024.png (master), logo_512.png and logo_400.png next to this script.
"""
import math
import os

from PIL import Image, ImageChops, ImageDraw, ImageFilter

S = 2048  # drawing size; downsampled for clean anti-aliasing
HERE = os.path.dirname(os.path.abspath(__file__))
OUTLINE = (40, 20, 4, 255)


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(len(a)))


def vgrad(stops, y0=0.0, y1=1.0):
    """Vertical gradient over the canvas; stops are (t, rgb) with t running from y0 to y1 (fractions of S)."""
    img = Image.new("RGBA", (S, S))
    d = ImageDraw.Draw(img)
    for y in range(S):
        t = min(1.0, max(0.0, (y / S - y0) / (y1 - y0)))
        for i in range(len(stops) - 1):
            (t0, c0), (t1, c1) = stops[i], stops[i + 1]
            if t0 <= t <= t1:
                c = lerp(c0, c1, (t - t0) / ((t1 - t0) or 1))
                break
        d.line([(0, y), (S, y)], fill=c + (255,))
    return img


def radial(inner, outer, cx, cy, r, n=S // 4):
    img = Image.new("RGBA", (n, n))
    px, k = img.load(), n / S
    for y in range(n):
        for x in range(n):
            t = min(1.0, math.hypot(x - cx * k, y - cy * k) / (r * k))
            px[x, y] = lerp(inner, outer, t ** 1.4) + (255,)
    return img.resize((S, S), Image.BICUBIC)


def mask(draw_fn):
    m = Image.new("L", (S, S), 0)
    draw_fn(ImageDraw.Draw(m))
    return m


def grow(m, px):
    return m.filter(ImageFilter.MaxFilter(int(px) | 1))


def fill(canvas, color_or_img, m):
    src = color_or_img if isinstance(color_or_img, Image.Image) else Image.new("RGBA", (S, S), color_or_img)
    canvas.paste(src, (0, 0), m)


def outlined(canvas, body, m, width):
    fill(canvas, OUTLINE, grow(m, width))
    fill(canvas, body, m)


def highlight(canvas, m, dx, dy, strength=0.6, color=(255, 255, 235, 255)):
    """Light sliver on the upper-left edge of a shape."""
    shifted = Image.new("L", (S, S), 0)
    shifted.paste(m, (int(dx), int(dy)))
    hl = ImageChops.subtract(m, shifted).filter(ImageFilter.GaussianBlur(S * 0.004))
    fill(canvas, color, hl.point(lambda v: int(v * strength)))


def skew(m, cx, cy, lean):
    """Lean a mask to the right by `lean` (x shift per unit of height above cy)."""
    return m.transform((S, S), Image.AFFINE, (1, lean, -lean * cy, 0, 1, 0), Image.BICUBIC)


def bang_masks(cx, top, bottom, wt, dot_cy, dot_r, lean):
    """Quest '!' : a fat bar rounded on top, tapering to a rounded point, and a round dot."""
    wb = wt * 0.32

    def bar(d):
        d.ellipse([cx - wt, top, cx + wt, top + wt * 1.5])
        d.ellipse([cx - wt, top, cx + wt, top + wt * 1.5], fill=255)
        d.polygon([(cx - wt, top + wt * 0.75), (cx + wt, top + wt * 0.75), (cx + wb, bottom), (cx - wb, bottom)],
                  fill=255)
        d.ellipse([cx - wb, bottom - wb, cx + wb, bottom + wb], fill=255)

    def dot(d):
        d.ellipse([cx - dot_r, dot_cy - dot_r, cx + dot_r, dot_cy + dot_r], fill=255)

    return skew(mask(bar), cx, dot_cy, lean), mask(dot)


def main():
    canvas = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    # Badge: gold rim, dark edge, night-blue radial background.
    inset, rad = S * 0.02, S * 0.2
    rr = lambda i, r: mask(lambda d: d.rounded_rectangle([i, i, S - i, S - i], r, fill=255))
    fill(canvas, vgrad([(0, (255, 226, 140)), (0.5, (214, 154, 46)), (1, (122, 74, 18))]), rr(inset, rad))
    fill(canvas, (40, 22, 6, 255), rr(inset + S * 0.035, rad * 0.86))
    fill(canvas, radial((48, 80, 150), (10, 14, 34), S * 0.5, S * 0.3, S * 0.8), rr(inset + S * 0.045, rad * 0.82))

    d = ImageDraw.Draw(canvas)
    for (x, y, r) in [(0.17, 0.18, 7), (0.82, 0.16, 9), (0.86, 0.38, 6), (0.13, 0.4, 5), (0.27, 0.11, 4),
                      (0.71, 0.27, 4), (0.11, 0.27, 4), (0.9, 0.26, 3)]:
        d.ellipse([x * S - r * 2, y * S - r * 2, x * S + r * 2, y * S + r * 2], fill=(220, 230, 255, 220))

    cx = S * 0.5
    OL = S * 0.022  # outline width

    # Quest '!' antenna geometry: the dot is the knob on top of the head.
    head_top, head_bot = S * 0.50, S * 0.86
    dot_r = S * 0.055
    dot_cy = head_top - dot_r * 0.55
    bar_m, dot_m = bang_masks(cx, S * 0.075, dot_cy - dot_r - S * 0.045, S * 0.095, dot_cy, dot_r, 0.07)

    # Glow behind the '!'.
    glow = Image.new("RGBA", (S, S), (255, 200, 70, 0))
    glow.putalpha(ImageChops.lighter(bar_m, dot_m).filter(ImageFilter.GaussianBlur(S * 0.05)).point(
        lambda v: int(v * 0.8)))
    canvas = Image.alpha_composite(canvas, glow)

    # Robot head.
    hw = S * 0.29
    head_m = mask(lambda d: d.rounded_rectangle([cx - hw, head_top, cx + hw, head_bot], S * 0.09, fill=255))
    ear = lambda sx: mask(lambda d: d.rounded_rectangle(
        [sx - S * 0.035, S * 0.6, sx + S * 0.035, S * 0.76], S * 0.025, fill=255))
    steel = vgrad([(0, (236, 242, 252)), (0.55, (176, 190, 214)), (1, (104, 116, 146))], head_top / S, head_bot / S)
    dark_steel = vgrad([(0, (150, 162, 190)), (1, (70, 80, 108))], 0.6, 0.76)
    for sx in (cx - hw - S * 0.02, cx + hw + S * 0.02):
        outlined(canvas, dark_steel, ear(sx), OL)
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shadow.putalpha(grow(head_m, OL * 2).filter(ImageFilter.GaussianBlur(S * 0.015)).point(lambda v: int(v * 0.6)))
    canvas = Image.alpha_composite(canvas, shadow)
    outlined(canvas, steel, head_m, OL)
    highlight(canvas, head_m, S * 0.02, S * 0.02, 0.55)

    # Visor with two glowing eyes and a smile.
    vy0, vy1, vw = S * 0.575, S * 0.745, S * 0.22
    visor_m = mask(lambda d: d.rounded_rectangle([cx - vw, vy0, cx + vw, vy1], S * 0.07, fill=255))
    fill(canvas, OUTLINE, grow(visor_m, OL * 0.8))
    fill(canvas, vgrad([(0, (20, 34, 72)), (1, (8, 14, 34))], vy0 / S, vy1 / S), visor_m)
    ey, er = (vy0 + vy1) / 2 - S * 0.005, S * 0.042
    eye_glow = Image.new("RGBA", (S, S), (90, 250, 210, 0))
    eyes_m = mask(lambda d: [d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=255)
                             for ex in (cx - S * 0.1, cx + S * 0.1)])
    eye_glow.putalpha(ImageChops.multiply(grow(eyes_m, S * 0.03).filter(ImageFilter.GaussianBlur(S * 0.02)),
                                          visor_m).point(lambda v: int(v * 0.7)))
    canvas = Image.alpha_composite(canvas, eye_glow)
    fill(canvas, (110, 255, 215, 255), eyes_m)
    d = ImageDraw.Draw(canvas)
    for ex in (cx - S * 0.1, cx + S * 0.1):  # eye shine
        d.ellipse([ex - er * 0.55, ey - er * 0.6, ex - er * 0.05, ey - er * 0.1], fill=(235, 255, 250, 255))
    # visor gloss
    gloss = mask(lambda d: d.rounded_rectangle([cx - vw * 0.85, vy0 + S * 0.012, cx + vw * 0.85, vy0 + S * 0.03],
                                               S * 0.01, fill=255))
    fill(canvas, (255, 255, 255, 255), gloss.point(lambda v: int(v * 0.18)))
    # smile
    d.arc([cx - S * 0.075, head_bot - S * 0.13, cx + S * 0.075, head_bot - S * 0.045], 20, 160,
          fill=OUTLINE, width=int(S * 0.018))
    # bolts
    for bx in (cx - hw + S * 0.055, cx + hw - S * 0.055):
        by = head_bot - S * 0.055
        d.ellipse([bx - S * 0.017, by - S * 0.017, bx + S * 0.017, by + S * 0.017], fill=(90, 100, 128, 255),
                  outline=OUTLINE, width=int(S * 0.006))

    # The '!' (drawn last so the knob sits over the head's top edge).
    stops = [(0, (255, 246, 160)), (0.3, (255, 214, 50)), (0.7, (244, 150, 14)), (1, (196, 96, 6))]
    outlined(canvas, vgrad(stops, 0.075, (dot_cy - dot_r) / S - 0.03), bar_m, OL * 1.15)
    outlined(canvas, vgrad(stops, (dot_cy - dot_r) / S, (dot_cy + dot_r) / S + 0.01), dot_m, OL * 1.15)
    for m in (bar_m, dot_m):
        highlight(canvas, m, S * 0.026, S * 0.012, 0.75)

    master = canvas.resize((1024, 1024), Image.LANCZOS)
    master.save(os.path.join(HERE, "logo_1024.png"))
    for n in (512, 400):
        master.resize((n, n), Image.LANCZOS).save(os.path.join(HERE, "logo_%d.png" % n))
    print("wrote logo_1024.png, logo_512.png, logo_400.png")


if __name__ == "__main__":
    main()
