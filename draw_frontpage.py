#!/usr/bin/env python3
"""Draw the front page for news-image-20261127 (1024x1024 PNG).

A newspaper front page summing up Friday 27 November 2026's world news.
Own code, written for this entry. Run: python3 draw_frontpage.py
Writes entry.png in this directory.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
INK = (17, 17, 17)
PAPER = (251, 248, 240)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GRAY = (102, 102, 102)
LIGHT_RULE = (180, 175, 165)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit width (pixels); returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, y, text, fnt, fill=INK):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="ma")


def draw_graphic(draw, x0, y0, x1, y1):
    """Night scene: skyline, drone, explosion. Caption bar at bottom."""
    draw.rectangle([x0, y0, x1, y1], fill=(16, 24, 40))
    # stars
    import random
    rnd = random.Random(27)
    for _ in range(60):
        sx = rnd.randint(x0 + 4, x1 - 4)
        sy = rnd.randint(y0 + 4, y0 + (y1 - y0) // 2)
        r = rnd.choice([1, 1, 2])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(200, 210, 230))
    # skyline silhouette
    base = y1 - 26
    bx = x0 + 10
    while bx < x1 - 30:
        bw = rnd.randint(28, 62)
        bh = rnd.randint(18, 40)
        draw.rectangle([bx, base - bh, bx + bw, base], fill=(8, 12, 22))
        for _ in range(rnd.randint(2, 6)):
            wx = rnd.randint(bx + 4, bx + bw - 6)
            wy = rnd.randint(base - bh + 4, base - 8)
            draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 214, 120))
        bx += bw + rnd.randint(2, 10)
    # explosion burst (left-center)
    cx, cy = x0 + 170, y0 + 36
    for r, col in [(28, (255, 140, 40)), (21, (255, 190, 60)), (13, (255, 230, 150))]:
        pts = []
        import math
        for i in range(16):
            ang = math.pi * i / 8
            rr = r if i % 2 == 0 else r * 0.55
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        draw.polygon(pts, fill=col)
    # smoke puffs
    for ox, oy, rr in [(cx - 36, cy - 12, 10), (cx + 40, cy - 16, 8), (cx + 22, cy + 20, 9)]:
        draw.ellipse([ox - rr, oy - rr, ox + rr, oy + rr], fill=(90, 96, 110))
    # drone silhouette (upper right)
    dx, dy = x1 - 150, y0 + 30
    draw.rectangle([dx - 22, dy - 6, dx + 22, dy + 6], fill=(5, 8, 14))
    draw.ellipse([dx - 8, dy - 4, dx + 8, dy + 4], fill=(5, 8, 14))
    for sx in (-30, 30):
        draw.line([dx + sx - 14, dy - 10, dx + sx + 14, dy - 10], fill=(220, 225, 235), width=2)
        draw.ellipse([dx + sx - 4, dy - 14, dx + sx + 4, dy - 6], fill=(220, 225, 235))
    draw.line([dx, dy + 6, dx, dy + 16], fill=(220, 225, 235), width=2)
    # caption bar
    cap_h = 30
    draw.rectangle([x0, y1 - cap_h, x1, y1], fill=(10, 14, 24))
    cap = "A drone strike on a military site in Kuwait — the war's newest front"
    draw.text((x0 + 12, y1 - cap_h + 7), cap, font=font(SANS, 17), fill=(235, 235, 235))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN
    cw = x1 - x0

    # ---- Masthead ----
    y = 20
    draw_center(d, y, "THE WORLD TODAY", font(SERIF_B, 66), INK)
    y = 102
    d.line([x0, y, x1, y], fill=INK, width=4)
    d.line([x0, y + 7, x1, y + 7], fill=INK, width=1)
    y = 120
    draw_center(d, y, "FRIDAY, 27 NOVEMBER 2026", font(SANS_B, 21), INK)
    y = 150

    # ---- Lead story ----
    d.text((x0, y), "WAR WITH IRAN", font=font(SANS_B, 25), fill=RED)
    y += 32
    head_f = font(SERIF_B, 50)
    head_lines = wrap(d, "KUWAIT DRONE STRIKE KILLS TWO ITALIANS AS U.S. SAYS VICTORY IS NEAR",
                      head_f, cw)
    for ln in head_lines:
        d.text((x0, y), ln, font=head_f, fill=INK)
        y += 58
    y += 4
    deck_f = font(SERIF, 23)
    deck = ("Tehran denies any role in the attack on a military site; Washington says the "
            "end of the war is close as Gulf allies brace for more.")
    for ln in wrap(d, deck, deck_f, cw):
        d.text((x0, y), ln, font=deck_f, fill=INK)
        y += 30
    y += 8
    # ---- Graphic panel ----
    gy0 = y
    gy1 = y + 96
    draw_graphic(d, x0, gy0, x1, gy1)
    y = gy1 + 10
    d.line([x0, y, x1, y], fill=LIGHT_RULE, width=1)
    y += 10

    # ---- Two-column stories ----
    col_w = (cw - 28) // 2
    col_x = [x0, x0 + col_w + 28]
    stories = [
        [("UKRAINE", "RUSSIA FIRES 155 DRONES; ZELENSKYY WARNS OF NEW MASS STRIKE",
          "Trump says he pressed Putin to pull back; Kyiv reports hits on Russian oil and military sites."),
         ("EU SUMMIT", "NO BUDGET DEAL AFTER 12 HOURS OF TALKS",
          "Leaders back a \u20ac45bn loan for Ukraine in principle, but no final decision until December.")],
        [("UNITED STATES", "STORMS LEAVE NEARLY A MILLION WITHOUT POWER",
          "Thanksgiving storms lash both coasts; Macy's parade in New York postponed in a rare move."),
         ("NEW ZEALAND", "HUNG PARLIAMENT: COALITION ONE SEAT SHORT",
          "The ruling coalition holds 65 of 130 seats; the centrist Opportunity Party decides the next government.")],
    ]
    # measure both columns, take the taller
    top = y
    bottom = top
    for ci in range(2):
        yy = top
        for kicker, head, summ in stories[ci]:
            d.text((col_x[ci], yy), kicker, font=font(SANS_B, 19), fill=RED)
            yy += 25
            hf = font(SERIF_B, 25)
            for ln in wrap(d, head, hf, col_w):
                d.text((col_x[ci], yy), ln, font=hf, fill=INK)
                yy += 30
            yy += 2
            sf = font(SERIF, 18)
            for ln in wrap(d, summ, sf, col_w):
                d.text((col_x[ci], yy), ln, font=sf, fill=(60, 60, 60))
                yy += 23
            yy += 10
        bottom = max(bottom, yy)
    d.line([x0 + col_w + 14, top, x0 + col_w + 14, bottom - 14], fill=LIGHT_RULE, width=1)
    y = bottom + 2
    d.line([x0, y, x1, y], fill=INK, width=2)
    y += 10

    # ---- Bottom briefs + markets ----
    briefs = [
        ("HOUTHI STRIKE", "Missiles hit a Saudi Aramco refinery; one worker killed, Riyadh targeted again."),
        ("GAZA", "Israeli strikes kill 10, including a senior Hamas official — the third since Tuesday."),
        ("MARKETS", "China stocks post their biggest gain in two years; Brent crude nears $98 a barrel."),
    ]
    for kicker, text in briefs:
        kf = font(SANS_B, 18)
        tf = font(SERIF, 19)
        kw = d.textlength(kicker, font=kf)
        d.text((x0, y), kicker, font=kf, fill=RED)
        d.text((x0 + kw + 10, y), text, font=tf, fill=INK)
        y += 25
    y += 4
    d.line([x0, y, x1, y], fill=LIGHT_RULE, width=1)
    y += 8
    draw_center(d, y, "THE WORLD TODAY  •  ONE DAY, ONE PAGE, THE WORLD",
                font(SANS, 15), GRAY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
