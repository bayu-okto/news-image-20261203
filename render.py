#!/usr/bin/env python3
"""Render the make.fun news-image-20261203 entry: a one-page newspaper front
page, 1024x1024, drawn entirely in code with PIL.

Run:  python3 render.py            (writes entry.png next to this file)

The six stories are the biggest world news of Thursday 3 December 2026,
each verified against Reuters / AP / CNN / WSJ / USA Today / CoinDesk
reporting of that day (see SOURCES in README.md).
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
INK = (26, 26, 26)
PAPER = (247, 242, 231)
RED = (178, 34, 34)
NAVY = (31, 58, 95)
GOLD = (214, 178, 94)
GREY = (90, 86, 78)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width` pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, text, fnt, x, y, width, leading, color=INK):
    """Draw a wrapped paragraph; returns the y just below the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, text, fnt, x, y, width, leading):
    """Draw a headline; '\\n' forces a line break, the rest wraps."""
    for part in text.split("\n"):
        y = para(draw, part.upper(), fnt, x, y, width, leading)
    return y


def rule(draw, y, weight=2, x0=None, x1=None):
    draw.line([(x0 or MARGIN, y), (x1 or W - MARGIN, y)], fill=INK,
              width=weight)


def double_rule(draw, y):
    rule(draw, y, 3)
    rule(draw, y + 5, 1)


def kicker(draw, text, x, y, size=15):
    f = font(SANS_BOLD, size)
    draw.text((x, y), text.upper(), font=f, fill=RED)
    return y + size + 8


# ---------------------------------------------------------------- graphics

def draw_tanker(draw, x, y, w, h):
    """Oil tanker on a dark sea, a mine beside it, blast above the bow."""
    sea_top = y + int(h * 0.66)
    draw.rectangle([x, sea_top, x + w, y + h], fill=NAVY)
    # waves
    for i in range(4):
        wx = x + 10 + i * (w - 44) // 3
        draw.arc([wx, sea_top + 6, wx + 30, sea_top + 26], 180, 360,
                 fill=(120, 150, 190), width=3)
    # hull
    hull_y = sea_top - 24
    draw.polygon([(x + 10, hull_y), (x + w - 70, hull_y),
                  (x + w - 30, sea_top), (x + 10, sea_top)], fill=INK)
    draw.rectangle([x + 18, hull_y - 24, x + 52, hull_y], fill=INK)
    draw.rectangle([x + 60, hull_y - 12, x + 84, hull_y], fill=INK)
    # funnel
    draw.rectangle([x + w - 66, hull_y - 28, x + w - 44, hull_y], fill=RED)
    # explosion starburst above the bow
    cx, cy = x + w - 46, hull_y - 46
    for r, col in ((28, (232, 120, 40)), (19, (240, 170, 60)),
                   (10, (250, 220, 120))):
        pts = []
        for k in range(16):
            ang = math.pi * k / 8
            rr = r if k % 2 == 0 else r * 0.55
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        draw.polygon(pts, fill=col)
    # sea mine: spiked circle, half-submerged at the far left
    mx, my, mr = x + 26, sea_top + 6, 11
    for k in range(8):
        ang = math.pi * k / 4
        draw.line([(mx + mr * math.cos(ang), my + mr * math.sin(ang)),
                   (mx + (mr + 8) * math.cos(ang),
                    my + (mr + 8) * math.sin(ang))], fill=INK, width=3)
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=INK)


def draw_mall(draw, x, y, w, h):
    """A small shopping centre with its roof hit: broken slab and flame."""
    base = y + h
    draw.rectangle([x + 6, y + 20, x + w - 6, base], fill=(58, 58, 58))
    draw.rectangle([x + 6, y + 20, x + w - 6, y + 28], fill=INK)
    for i in range(3):
        wx = x + 16 + i * (w - 32) // 3
        draw.rectangle([wx, y + 34, wx + (w - 52) // 3, base - 6],
                       fill=GOLD)
    # broken roof slab, tilted
    draw.polygon([(x + 16, y + 20), (x + w // 2, y + 6),
                  (x + w - 22, y + 20)], fill=INK)
    # flame
    fx = x + w // 2
    draw.polygon([(fx - 11, y + 18), (fx - 3, y - 2), (fx + 4, y + 10),
                  (fx + 11, y + 18)], fill=(232, 120, 40))
    draw.polygon([(fx - 6, y + 18), (fx - 1, y + 4), (fx + 6, y + 18)],
                 fill=(240, 190, 60))


def draw_chip(draw, x, y, w, h):
    """A small AI chip with pins and a red downward arrow."""
    s = 36
    cx, cy = x + 26, y + h // 2
    for i in range(3):
        off = -14 + i * 14
        draw.line([(cx + off, cy - s // 2 - 6), (cx + off, cy - s // 2)],
                  fill=INK, width=3)
        draw.line([(cx + off, cy + s // 2), (cx + off, cy + s // 2 + 6)],
                  fill=INK, width=3)
    draw.rectangle([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2],
                   fill=NAVY)
    draw.rectangle([cx - s // 4, cy - s // 4, cx + s // 4, cy + s // 4],
                   fill=(20, 38, 66), outline=GOLD, width=2)
    f = font(SANS_BOLD, 13)
    label = "AI"
    draw.text((cx - draw.textlength(label, font=f) / 2, cy - 9),
              label, font=f, fill=GOLD)
    # red down arrow, just right of the chip
    ax = x + 72
    draw.line([(ax, cy - 20), (ax, cy + 14)], fill=RED, width=5)
    draw.polygon([(ax - 8, cy + 8), (ax + 8, cy + 8), (ax, cy + 22)],
                 fill=RED)


# ------------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    meta = font(SANS, 15)
    d.text((MARGIN, 26), "VOL. 1 — NO. 337", font=meta, fill=INK)
    mid = "THURSDAY"
    d.text(((W - d.textlength(mid, font=meta)) / 2, 26), mid, font=meta,
           fill=INK)
    right = "ONE PICTURE A DAY"
    d.text((W - MARGIN - d.textlength(right, font=meta), 26), right,
           font=meta, fill=INK)
    rule(d, 50, 2)

    title = font(SERIF, 96)
    t = "THE WORLD TODAY"
    d.text(((W - d.textlength(t, font=title)) / 2, 58), t, font=title,
           fill=INK)
    date_f = font(SANS, 21)
    date = "T H U R S D A Y ,  3  D E C E M B E R  2 0 2 6"
    d.text(((W - d.textlength(date, font=date_f)) / 2, 158), date,
           font=date_f, fill=INK)
    double_rule(d, 190)

    # ---- lead story: Hormuz tanker (y 204-412) -------------------------
    y = 206
    y = kicker(d, "Iran war · Strait of Hormuz", MARGIN, y, 16)
    y = headline(d, "Tanker hits mine in\nthe strait, explodes",
                 font(SERIF, 48), MARGIN, y, 600, 52)
    para(d, "Iran's Revolutionary Guards say an oil tanker exploded and "
            "caught fire after hitting a sea mine while leaving the "
            "Strait of Hormuz.",
         font(SANS, 18), MARGIN, y + 8, 600, 24)
    draw_tanker(d, 668, 206, 320, 118)
    bf = font(SANS_BOLD, 32)
    d.text((668, 336), "BRENT −2.5%", font=bf, fill=RED)
    cap = font(SANS, 14)
    d.text((668, 374), "OIL SLIDES AS THE STRAIT", font=cap, fill=INK)
    d.text((668, 392), "STAYS UNDER FIRE", font=cap, fill=INK)
    rule(d, 424, 2)

    # ---- second row: Kyiv | Huang (y 440-646) --------------------------
    y0 = 440
    col_w = 452
    # Kyiv (left)
    y = kicker(d, "War in Ukraine · Kyiv", MARGIN, y0, 14)
    y = headline(d, "Kyiv mall strike\nkills at least four",
                 font(SERIF, 32), MARGIN, y, col_w, 36)
    y = para(d, "A missile hits the roof of a shopping centre in Obolon, "
                "setting it ablaze, on a third straight day of attacks on "
                "the capital.",
             font(SANS, 16), MARGIN, y + 4, col_w, 20)
    draw_mall(d, MARGIN, 602, 150, 44)
    # Huang (right)
    x2 = W - MARGIN - col_w
    y = kicker(d, "Tech · Washington", x2, y0, 14)
    y = headline(d, "Huang: Nvidia chips\nsmuggled to China",
                 font(SERIF, 32), x2, y, col_w, 36)
    y = para(d, "Nvidia's chief admits under oath he believes its AI chips "
                "are being smuggled to China, after senators grilled him "
                "over his affair with a suspected spy.",
             font(SANS, 16), x2, y + 4, col_w, 20)
    draw_chip(d, x2, 602, 150, 44)
    # vertical divider
    d.line([(W // 2, y0 + 4), (W // 2, 646)], fill=INK, width=1)
    rule(d, 658, 2)

    # ---- third row: Riyadh | Nepal | Bitcoin (y 674-850) ---------------
    y0 = 674
    cw = 296
    xs = [MARGIN, MARGIN + cw + 16, MARGIN + 2 * (cw + 16)]
    stories = [
        ("Middle East · Riyadh",
         "Missile debris hits\nRiyadh, four hurt",
         "Debris from an intercepted cruise missile hits an Olaya office "
         "tower; four hurt."),
        ("Disaster · Kathmandu",
         "Nepal declares 3,915\nflood missing dead",
         "The toll from August's glacier floods jumps as 3,915 missing "
         "are declared dead."),
        ("Markets · Crypto",
         "Bitcoin sinks to\ntwo-year low",
         "Bitcoin falls toward $51,000 as the NSA and Big Tech warn AI "
         "threatens today's encryption."),
    ]
    for (kick, head, deck), x in zip(stories, xs):
        y = kicker(d, kick, x, y0, 13)
        y = headline(d, head, font(SERIF, 25), x, y, cw, 29)
        para(d, deck, font(SANS, 15), x, y + 4, cw, 20)
    d.line([(xs[1] - 8, y0 + 4), (xs[1] - 8, 850)], fill=INK, width=1)
    d.line([(xs[2] - 8, y0 + 4), (xs[2] - 8, 850)], fill=INK, width=1)
    rule(d, 862, 2)

    # ---- the day in brief (y 876-998) ----------------------------------
    y = kicker(d, "The day in brief", MARGIN, 876, 14)
    brief_f = font(SANS, 14)
    briefs = [
        "Trump calls the Nobel committee “highly political” as its chair "
        "is ousted — a first in 125 years.",
        "Germany summons Russia's envoy after its Kyiv embassy is damaged "
        "in the strikes.",
        "Gaza peacekeepers: up to 500 troops to deploy within 60 days, "
        "from Rafah.",
        "Denmark and France sign a pact to cooperate on nuclear "
        "deterrence.",
        "Israel: PM-elect Eisenkot is back on track to unseat Netanyahu.",
        "Winter storms flood Gaza shelters; over 20,000 tents damaged.",
    ]
    col2 = W // 2 + 8
    for i, item in enumerate(briefs):
        bx = MARGIN if i < 3 else col2
        by = 898 + (i % 3) * 34
        d.text((bx, by), "▪", font=brief_f, fill=RED)
        para(d, item, brief_f, bx + 16, by, 440, 17)

    foot = font(SANS, 12)
    ftext = "THE WORLD TODAY — 3 DECEMBER 2026 · EVERY PICTURE DRAWN IN CODE"
    d.text(((W - d.textlength(ftext, font=foot)) / 2, 1006), ftext,
           font=foot, fill=GREY)
    return img


if __name__ == "__main__":
    build().save("entry.png", optimize=True)
    print("wrote entry.png")
