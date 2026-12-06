#!/usr/bin/env python3
"""Draw entry.png for news-image-20261206: a newspaper front page for
Sunday 6 December 2026. All text is real rendered text; all illustrations
are flat shapes drawn from scratch with PIL. Deterministic output."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
INK = (20, 20, 20)
PAPER = (247, 242, 231)
RED = (179, 39, 30)
NAVY = (27, 42, 74)
GOLD = (217, 164, 65)
TEAL = (46, 110, 106)
GREY = (74, 74, 74)
WHITE = (255, 255, 255)
CREAM2 = (238, 228, 208)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_burst(d, cx, cy, r1, r2, n, color):
    import math
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=color)


def flame(d, x, y, s, color):
    d.polygon([(x, y - 2.2 * s), (x + 0.9 * s, y - 0.4 * s), (x + 0.5 * s, y + 0.6 * s),
               (x, y), (x - 0.5 * s, y + 0.6 * s), (x - 0.9 * s, y - 0.4 * s)], fill=color)


def tanker(d, x0, y0, w, h, hull, deck):
    d.polygon([(x0, y0), (x0 + w, y0), (x0 + w - 12, y0 + h), (x0 + 12, y0 + h)], fill=hull)
    d.rectangle([x0 + w * 0.62, y0 - 26, x0 + w * 0.86, y0], fill=deck)
    for i in range(4):
        d.rectangle([x0 + 14 + i * 22, y0 - 18, x0 + 32 + i * 22, y0], fill=deck)


def skyline(d, x0, ybase, heights, color):
    x = x0
    for h in heights:
        w = 26
        d.rectangle([x, ybase - h, x + w, ybase], fill=color)
        for wy in range(ybase - h + 8, ybase - 6, 14):
            d.rectangle([x + 6, wy, x + 11, wy + 7], fill=(255, 220, 120))
            d.rectangle([x + 16, wy, x + 21, wy + 7], fill=(255, 220, 120))
        x += w + 6


def capitol(d, cx, base, s, color):
    # dome
    d.pieslice([cx - 0.55 * s, base - 0.95 * s, cx + 0.55 * s, base - 0.05 * s], 180, 360, fill=color)
    d.rectangle([cx - 0.55 * s, base - 0.45 * s, cx + 0.55 * s, base - 0.40 * s], fill=color)
    d.rectangle([cx - 3, base - 1.25 * s, cx + 3, base - 0.95 * s], fill=color)
    d.ellipse([cx - 5, base - 1.32 * s, cx + 5, base - 1.22 * s], fill=color)
    for i in range(-2, 3):
        d.rectangle([cx + i * 0.28 * s - 8, base - 0.40 * s, cx + i * 0.28 * s + 8, base], fill=color)


def f1car(d, x, y, s, body, wheel):
    d.polygon([(x, y), (x + 2.6 * s, y - 0.25 * s), (x + 4.6 * s, y - 0.05 * s),
               (x + 5.2 * s, y + 0.35 * s), (x + 0.4 * s, y + 0.45 * s)], fill=body)
    d.polygon([(x + 2.2 * s, y - 0.25 * s), (x + 2.9 * s, y - 0.75 * s),
               (x + 3.4 * s, y - 0.25 * s)], fill=body)
    # rear wing (left end) and front wing (right end) mark it as an F1 car
    d.rectangle([x - 0.15 * s, y - 0.55 * s, x + 0.05 * s, y + 0.1 * s], fill=body)
    d.polygon([(x + 5.2 * s, y + 0.3 * s), (x + 5.6 * s, y + 0.3 * s),
               (x + 5.6 * s, y + 0.5 * s), (x + 5.2 * s, y + 0.5 * s)], fill=body)
    for wx in (x + 0.7 * s, x + 4.3 * s):
        d.ellipse([wx - 0.42 * s, y + 0.05 * s, wx + 0.42 * s, y + 0.89 * s], fill=wheel)
        d.ellipse([wx - 0.18 * s, y + 0.29 * s, wx + 0.18 * s, y + 0.65 * s], fill=(200, 200, 200))


def courthouse(d, x0, base, w, color):
    d.polygon([(x0, base - 70), (x0 + w / 2, base - 105), (x0 + w, base - 70)], fill=color)
    d.rectangle([x0 + 6, base - 70, x0 + w - 6, base - 58], fill=color)
    for i in range(4):
        cx = x0 + 22 + i * (w - 44) / 3
        d.rectangle([cx - 7, base - 58, cx + 7, base], fill=color)
    d.rectangle([x0, base - 6, x0 + w, base], fill=color)


STORIES = [
    dict(kicker="MIDDLE EAST", bg=NAVY,
         head="HAMAS MILITARY CHIEF KILLED IN GAZA",
         summ="Israel says Hamas armed-wing chief Nafez Sbeih died in an overnight strike.",
         art="gaza", place="GAZA"),
    dict(kicker="MIDDLE EAST", bg=TEAL,
         head="IRAN SAYS FIVE TANKERS ABLAZE IN HORMUZ",
         summ="Five oil tankers exploded and caught fire in the strait, Iran says; unverified.",
         art="hormuz", place="STRAIT OF HORMUZ"),
    dict(kicker="ASIA", bg=GOLD,
         head="EIGHT HOSTAGES KILLED AT PAKISTAN MINE",
         summ="Gunmen kill 8 hostages at the Reko Diq mine after a 2,000-kg car bomb explodes nearby.",
         art="pakistan", place="REKO DIQ, PAKISTAN"),
    dict(kicker="UNITED STATES", bg=NAVY,
         head="FIRST U.S. MILITARY EXECUTION SINCE 1961",
         summ="Nidal Hasan was executed by firing squad on Saturday.",
         art="texas", place="FORT HOOD, TEXAS"),
    dict(kicker="UNITED STATES", bg=RED,
         head="SCHUMER TO RETIRE IN 2028",
         summ="The New York Democrat tells the New York Times he will not seek re-election in 2028.",
         art="schumer", place="WASHINGTON"),
    dict(kicker="SPORT", bg=INK,
         head="VERSTAPPEN WINS ABU DHABI FINALE",
         summ="Verstappen passes Piastri on the penultimate lap; champion Antonelli finishes third.",
         art="f1", place="ABU DHABI"),
]


def draw_art(d, kind, x, y, w, h):
    if kind == "gaza":
        skyline(d, x + 18, y + 118, [52, 78, 44, 66, 58], (12, 20, 40))
        draw_burst(d, x + w - 62, y + 62, 40, 16, 9, (255, 110, 40))
        draw_burst(d, x + w - 62, y + 62, 24, 10, 9, (255, 176, 32))
        d.ellipse([x + w - 74, y + 50, x + w - 50, y + 74], fill=(255, 240, 180))
    elif kind == "hormuz":
        # five tankers in a row, each burning — the count must match the headline
        for i in range(5):
            tx = x + 12 + i * 60
            d.polygon([(tx, y + 96), (tx + 48, y + 96), (tx + 42, y + 116), (tx + 6, y + 116)],
                      fill=(20, 20, 20))
            d.rectangle([tx + 30, y + 82, tx + 42, y + 96], fill=(255, 255, 255))
            flame(d, tx + 16, y + 86, 9, (255, 176, 32) if i % 2 == 0 else (255, 110, 40))
        for i in range(2):
            yy = y + 112 + i * 9
            d.line([x + 8, yy, x + w - 8, yy], fill=(255, 255, 255), width=3)
    elif kind == "pakistan":
        # open-pit mine: terraced pit, headframe tower, blast outside the pit
        d.polygon([(x + 10, y + 30), (x + w - 10, y + 30), (x + w - 60, y + 118),
                   (x + 60, y + 118)], fill=(122, 84, 40))
        d.polygon([(x + 40, y + 52), (x + w - 40, y + 52), (x + w - 70, y + 118),
                   (x + 70, y + 118)], fill=(94, 64, 30))
        d.polygon([(x + 70, y + 74), (x + w - 70, y + 74), (x + w - 80, y + 118),
                   (x + 80, y + 118)], fill=(70, 48, 22))
        d.line([x + 24, y + 44, x + w - 24, y + 44], fill=(217, 164, 65), width=3)
        d.line([x + 52, y + 66, x + w - 52, y + 66], fill=(217, 164, 65), width=3)
        draw_burst(d, x + 48, y + 96, 24, 10, 8, (255, 110, 40))
    elif kind == "texas":
        courthouse(d, x + 56, y + 118, 200, (247, 242, 231))
        draw_burst(d, x + 240, y + 40, 22, 9, 5, GOLD)
    elif kind == "schumer":
        capitol(d, x + w // 2, y + 118, 130, (255, 255, 255))
        d.rectangle([x + w // 2 - 2, y + 12, x + w // 2 + 2, y + 34], fill=(255, 255, 255))
        d.polygon([(x + w // 2 + 2, y + 12), (x + w // 2 + 26, y + 19), (x + w // 2 + 2, y + 26)],
                  fill=(255, 255, 255))
    elif kind == "f1":
        for i in range(4):
            for j in range(2):
                c = (255, 255, 255) if (i + j) % 2 == 0 else (20, 20, 20)
                d.rectangle([x + 14 + i * 16, y + 12 + j * 16, x + 30 + i * 16, y + 28 + j * 16], fill=c)
        f1car(d, x + 42, y + 76, 38, RED, (20, 20, 20))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28
    # ---- masthead ----
    d.rectangle([M, 22, W - M, 24], fill=INK)
    f_small = font(SANS_B, 19)
    t = "THE WORLD IN ONE PAGE"
    d.text(((W - d.textlength(t, font=f_small)) / 2, 34), t, font=f_small, fill=RED)
    f_date = font(SERIF, 62)
    t = "SUNDAY 6 DECEMBER 2026"
    d.text(((W - d.textlength(t, font=f_date)) / 2, 60), t, font=f_date, fill=INK)
    d.rectangle([M, 132, W - M, 136], fill=INK)
    d.rectangle([M, 140, W - M, 142], fill=INK)
    f_sub = font(SERIF_R, 24)
    t = "Six stories that defined the day"
    d.text(((W - d.textlength(t, font=f_sub)) / 2, 150), t, font=f_sub, fill=INK)
    # ---- grid ----
    gap = 16
    pw = (W - 2 * M - 2 * gap) // 3
    ph = 378
    top = 192
    for idx, s in enumerate(STORIES):
        col, row = idx % 3, idx // 3
        x = M + col * (pw + gap)
        y = top + row * (ph + gap)
        d.rectangle([x, y, x + pw, y + ph], outline=INK, width=2)
        d.rectangle([x, y, x + pw, y + 150], fill=s["bg"])
        draw_art(d, s["art"], x, y, pw, 150)
        # place label inside the illustration: dark caption bar at the
        # bottom of the art area, so it stays readable over any drawing
        f_p = font(SANS_B, 15)
        d.rectangle([x, y + 150 - 26, x + pw, y + 150], fill=INK)
        d.text((x + 10, y + 150 - 24), s["place"], font=f_p, fill=WHITE)
        ty = y + 162
        f_k = font(SANS_B, 17)
        d.text((x + 12, ty), s["kicker"], font=f_k, fill=RED)
        f_h = font(SERIF, 28)
        lines = wrap(d, s["head"], f_h, pw - 24)
        hy = ty + 26
        for ln in lines:
            d.text((x + 12, hy), ln, font=f_h, fill=INK)
            hy += 32
        d.rectangle([x + 12, hy + 4, x + pw - 12, hy + 6], fill=GOLD)
        f_s = font(SANS, 20)
        lines = wrap(d, s["summ"], f_s, pw - 24)
        sy = hy + 16
        for ln in lines:
            d.text((x + 12, sy), ln, font=f_s, fill=GREY)
            sy += 23
    # ---- footer ----
    fy = top + 2 * ph + gap + 8
    f_f = font(SANS, 15)
    t = "Sources: Reuters · Associated Press · The New York Times  —  Stories reported Sunday 6 December 2026"
    d.text(((W - d.textlength(t, font=f_f)) / 2, fy), t, font=f_f, fill=GREY)
    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
