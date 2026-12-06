#!/usr/bin/env python3
"""Render the 6 December 2026 world-news front page (1024x1024).

Fresh build for make.fun news-image-20261206. Local build tool only;
the submitted program (main.py) just copies the rendered entry.png.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (251, 247, 236)   # cream / ivory
INK = (28, 26, 23)        # dark headline ink
BURG = (122, 31, 43)      # burgundy accent
NAVY = (31, 58, 95)
TEAL = (46, 107, 98)
GOLD = (192, 138, 44)
GREY = (107, 101, 92)
RULE = (196, 186, 168)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy wrap; FAIL-LOUD if a single word is wider than the box."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if draw.textlength(w, font=fnt) > max_w:
                raise SystemExit(f"OVERFLOW: word {w!r} wider than box {max_w}")
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, lh, max_h):
    """Draw lines; FAIL-LOUD if they exceed the allotted height."""
    total = len(lines) * lh
    if total > max_h:
        raise SystemExit(f"OVERFLOW: {lines!r} needs {total}px, box {max_h}px")
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def story_block(draw, x, y, w, pic, lines, sub, date, headline_f, sub_f, date_f):
    """One grid story: pictogram left, date + headline + sub right."""
    pic(draw, x, y + 4, 62)
    tx = x + 76
    tw = w - 76
    draw.text((tx, y), date, font=date_f, fill=BURG)
    hl = wrap(draw, " ".join(lines), headline_f, tw)
    y2 = draw_lines(draw, hl, tx, y + 26, headline_f, INK, 30,
                    62)
    draw.text((tx, y2 + 2), sub, font=sub_f, fill=GREY)
    return y2


# ---------------- pictograms (flat, simple, legible at thumbnail) ----------------

def p_jet(draw, x, y, s):
    # side-profile jet: long fuselage, tail fin, swept wing, cockpit
    h = s * 0.55
    draw.polygon([(x + s * 0.14, y + h * 0.30), (x + s * 0.24, y + h * 0.02),
                  (x + s * 0.32, y + h * 0.30)], fill=NAVY)
    draw.polygon([(x + s * 0.10, y + h * 0.32), (x + s * 0.97, y + h * 0.42),
                  (x + s * 0.88, y + h * 0.60), (x + s * 0.08, y + h * 0.58)],
                 fill=NAVY)
    draw.polygon([(x + s * 0.42, y + h * 0.48), (x + s * 0.54, y + h * 0.98),
                  (x + s * 0.66, y + h * 0.52)], fill=NAVY)
    draw.ellipse([x + s * 0.78, y + h * 0.40, x + s * 0.90, y + h * 0.50],
                 fill=PAPER)


def p_waves(draw, x, y, w, color=TEAL):
    for i, yy in enumerate((y, y + 12, y + 24)):
        draw.arc([x, yy, x + w, yy + 22], 180, 360, fill=color, width=5)
    draw.arc([x + w // 2, y + 6, x + w, y + 28], 180, 360, fill=color, width=5)


def p_boat(draw, x, y, s):
    draw.polygon([(x, y + s * 0.45), (x + s, y + s * 0.45),
                  (x + s * 0.82, y + s * 0.85), (x + s * 0.18, y + s * 0.85)],
                 fill=BURG)
    draw.rectangle([x + s * 0.46, y, x + s * 0.54, y + s * 0.45], fill=INK)
    draw.polygon([(x + s * 0.54, y + 2), (x + s * 0.54, y + s * 0.38),
                  (x + s * 0.86, y + s * 0.38)], fill=GOLD)


def p_missile(draw, x, y, s):
    draw.polygon([(x + s * 0.35, y + s * 0.05), (x + s * 0.65, y + s * 0.05),
                  (x + s * 0.65, y + s * 0.55), (x + s * 0.50, y + s * 0.72),
                  (x + s * 0.35, y + s * 0.55)], fill=BURG)
    draw.polygon([(x + s * 0.35, y + s * 0.25), (x + s * 0.10, y + s * 0.55),
                  (x + s * 0.35, y + s * 0.45)], fill=BURG)
    draw.polygon([(x + s * 0.65, y + s * 0.25), (x + s * 0.90, y + s * 0.55),
                  (x + s * 0.65, y + s * 0.45)], fill=BURG)
    draw.polygon([(x + s * 0.42, y + s * 0.72), (x + s * 0.58, y + s * 0.72),
                  (x + s * 0.50, y + s * 0.95)], fill=GOLD)


def p_tunnel(draw, x, y, s):
    draw.pieslice([x, y, x + s, y + s], 180, 360, fill=NAVY)
    draw.rectangle([x, y + s * 0.5, x + s, y + s * 0.92], fill=NAVY)
    draw.pieslice([x + s * 0.22, y + s * 0.22, x + s * 0.78, y + s * 0.78],
                  180, 360, fill=PAPER)
    draw.rectangle([x + s * 0.22, y + s * 0.5, x + s * 0.78, y + s * 0.92],
                   fill=PAPER)
    draw.polygon([(x + s * 0.42, y + s * 0.55), (x + s * 0.50, y + s * 0.30),
                  (x + s * 0.58, y + s * 0.55), (x + s * 0.62, y + s * 0.80),
                  (x + s * 0.38, y + s * 0.80)], fill=(214, 90, 40))


def p_lectern(draw, x, y, s):
    draw.polygon([(x + s * 0.15, y + s * 0.28), (x + s * 0.85, y + s * 0.28),
                  (x + s * 0.76, y + s * 0.44), (x + s * 0.24, y + s * 0.44)],
                 fill=BURG)
    draw.rectangle([x + s * 0.44, y + s * 0.44, x + s * 0.56, y + s * 0.88],
                   fill=NAVY)
    draw.rectangle([x + s * 0.30, y + s * 0.86, x + s * 0.70, y + s * 0.94],
                   fill=NAVY)
    draw.line([x + s * 0.58, y + s * 0.28, x + s * 0.68, y + s * 0.10],
              fill=INK, width=4)
    draw.ellipse([x + s * 0.62, y + s * 0.02, x + s * 0.74, y + s * 0.14],
                 fill=INK)


def p_columns(draw, x, y, s):
    draw.rectangle([x + s * 0.08, y + s * 0.05, x + s * 0.92, y + s * 0.18],
                   fill=BURG)
    draw.polygon([(x + s * 0.50, y), (x + s * 0.98, y + s * 0.05),
                  (x + s * 0.02, y + s * 0.05)], fill=BURG)
    for cx in (0.16, 0.38, 0.60, 0.82):
        draw.rectangle([x + s * (cx - 0.06), y + s * 0.24,
                        x + s * (cx + 0.06), y + s * 0.78], fill=NAVY)
    draw.rectangle([x + s * 0.05, y + s * 0.80, x + s * 0.95, y + s * 0.92],
                   fill=NAVY)


def p_pick(draw, x, y, s):
    draw.polygon([(x + s * 0.05, y + s * 0.55), (x + s * 0.45, y + s * 0.15),
                  (x + s * 0.55, y + s * 0.25), (x + s * 0.15, y + s * 0.65)],
                 fill=INK)
    draw.polygon([(x + s * 0.55, y + s * 0.15), (x + s * 0.95, y + s * 0.55),
                  (x + s * 0.85, y + s * 0.65), (x + s * 0.45, y + s * 0.25)],
                 fill=INK)
    draw.rectangle([x + s * 0.42, y + s * 0.30, x + s * 0.58, y + s * 0.95],
                   fill=BURG)


def p_shield(draw, x, y, s):
    draw.polygon([(x + s * 0.08, y + s * 0.10), (x + s * 0.92, y + s * 0.10),
                  (x + s * 0.92, y + s * 0.55), (x + s * 0.50, y + s * 0.95),
                  (x + s * 0.08, y + s * 0.55)], fill=NAVY)
    draw.polygon([(x + s * 0.50, y + s * 0.22), (x + s * 0.58, y + s * 0.42),
                  (x + s * 0.78, y + s * 0.44), (x + s * 0.62, y + s * 0.58),
                  (x + s * 0.68, y + s * 0.78), (x + s * 0.50, y + s * 0.66),
                  (x + s * 0.32, y + s * 0.78), (x + s * 0.38, y + s * 0.58),
                  (x + s * 0.22, y + s * 0.44), (x + s * 0.42, y + s * 0.42)],
                 fill=GOLD)


def p_tent(draw, x, y, s):
    draw.polygon([(x + s * 0.05, y + s * 0.85), (x + s * 0.50, y + s * 0.10),
                  (x + s * 0.95, y + s * 0.85)], fill=TEAL)
    draw.polygon([(x + s * 0.38, y + s * 0.85), (x + s * 0.50, y + s * 0.55),
                  (x + s * 0.62, y + s * 0.85)], fill=PAPER)
    draw.arc([x, y + s * 0.75, x + s, y + s * 1.05], 180, 360, fill=NAVY,
             width=5)


def p_dome(draw, x, y, s):
    draw.pieslice([x + s * 0.20, y + s * 0.05, x + s * 0.80, y + s * 0.65],
                  180, 360, fill=BURG)
    draw.rectangle([x + s * 0.12, y + s * 0.55, x + s * 0.88, y + s * 0.92],
                   fill=NAVY)
    draw.rectangle([x + s * 0.05, y + s * 0.85, x + s * 0.95, y + s * 0.95],
                   fill=INK)


def p_satellite(draw, x, y, s):
    draw.rectangle([x + s * 0.05, y + s * 0.35, x + s * 0.28, y + s * 0.65],
                   fill=NAVY)
    draw.rectangle([x + s * 0.72, y + s * 0.35, x + s * 0.95, y + s * 0.65],
                   fill=NAVY)
    draw.rectangle([x + s * 0.36, y + s * 0.40, x + s * 0.64, y + s * 0.60],
                   fill=BURG)
    draw.line([x + s * 0.28, y + s * 0.50, x + s * 0.36, y + s * 0.50],
              fill=INK, width=5)
    draw.line([x + s * 0.64, y + s * 0.50, x + s * 0.72, y + s * 0.50],
              fill=INK, width=5)
    draw.line([x + s * 0.50, y + s * 0.40, x + s * 0.62, y + s * 0.18],
              fill=INK, width=5)
    draw.ellipse([x + s * 0.58, y + s * 0.08, x + s * 0.72, y + s * 0.22],
                 fill=GOLD)


def p_lock(draw, x, y, s):
    draw.arc([x + s * 0.28, y + s * 0.05, x + s * 0.72, y + s * 0.55],
             180, 360, fill=INK, width=7)
    draw.rounded_rectangle([x + s * 0.15, y + s * 0.42, x + s * 0.85,
                            y + s * 0.92], radius=8, fill=BURG)
    draw.ellipse([x + s * 0.43, y + s * 0.55, x + s * 0.57, y + s * 0.69],
                 fill=GOLD)
    draw.rectangle([x + s * 0.47, y + s * 0.66, x + s * 0.53, y + s * 0.82],
                   fill=GOLD)


def p_chip(draw, x, y, s):
    draw.rectangle([x + s * 0.22, y + s * 0.22, x + s * 0.78, y + s * 0.78],
                   fill=NAVY)
    draw.rectangle([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62],
                   fill=GOLD)
    for i in range(3):
        xx = x + s * (0.32 + i * 0.18)
        draw.rectangle([xx, y, xx + 6, y + s * 0.22], fill=INK)
        draw.rectangle([xx, y + s * 0.78, xx + 6, y + s], fill=INK)
        yy = y + s * (0.32 + i * 0.18)
        draw.rectangle([x, yy, x + s * 0.22, yy + 6], fill=INK)
        draw.rectangle([x + s * 0.78, yy, x + s, yy + 6], fill=INK)


# ---------------- stories ----------------
# (pictogram, headline lines, sub, date)
STORIES = [
    (p_missile, ["Saudi coalition hits back", "as Houthis threaten Riyadh"],
     "Missile bound for Riyadh downed", "6 Dec"),
    (p_tunnel, ["Tunnel fire kills 26", "in eastern China"],
     "Truck blaze traps drivers on expressway", "6 Dec · AFP"),
    (p_columns, ["Fort Hood shooter executed", "by firing squad"],
     "First US military execution since 1961", "6 Dec · BBC"),
    (p_pick, ["Gunmen kill 8 hostages", "at Pakistan mine camp"],
     "All 7 attackers killed; dead include an Australian and 2 South Africans",
     "6 Dec"),
    (p_shield, ["600,000+ Russian troops killed,", "UK spy chief says"],
     "Toll since the full-scale invasion began", "6 Dec"),
    (p_tent, ["Gaza floods raise health risks", "for families in tents"],
     "Winter rains soak tent camps", "6 Dec · AP"),
    (p_lectern, ["Trump defends foreign policy", "at Reagan Library"],
     "Warns of 300% tariffs for firms not building in the US", "6 Dec · AP"),
    (p_dome, ["Democrats seek leverage over", "Iran war in shutdown talks"],
     "Funding deadline looms next week", "6 Dec"),
    (p_satellite, ["China tested satellite", "missile interception"],
     "Reuters: first known space-based intercept test", "6 Dec · Reuters"),
    (p_lock, ["OpenAI, Anthropic warn of flaws", "in internet cryptography"],
     "Urge faster move to post-quantum standards", "6 Dec"),
    (p_chip, ["Nvidia delays filing over", "control lapses"],
     "CEO Huang under independent investigation", "6 Dec"),
]

BRIEFS = [
    "Man Utd bus blocked by protesting fans; kickoff delayed",
    "Corgis in Christmas jumpers honour late Queen Elizabeth II",
    "Guterres condemns West Bank church attacks",
]


def grid_cell_height(draw, lines, sub, date_f, headline_f, sub_f, tw):
    hl = wrap(draw, " ".join(lines), headline_f, tw)
    sl = wrap(draw, sub, sub_f, tw)
    return 17 + 2 + len(hl) * 22 + 2 + len(sl) * 18, hl, sl


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin

    # ---------- masthead ----------
    f_title = font(FB, 50)
    f_ed = font(FR, 23)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 16), title, font=f_title, fill=INK)
    ed = "Sunday 6 December 2026  ·  Early edition"
    ew = d.textlength(ed, font=f_ed)
    d.text(((W - ew) / 2, 74), ed, font=f_ed, fill=BURG)
    d.rectangle([M, 108, W - M, 114], fill=BURG)
    d.rectangle([M, 118, W - M, 120], fill=RULE)

    # ---------- hero ----------
    f_hero_date = font(FB, 20)
    f_hero = font(FB, 34)
    f_hero_sub = font(FB, 22)
    f_hero_line = font(FR, 18)
    hx, hy = M, 134
    d.text((hx, hy), "6 Dec · AP / WSJ", font=f_hero_date, fill=BURG)
    y = draw_lines(d, ["F-16 down over", "Strait of Hormuz"], hx, hy + 30,
                   f_hero, INK, 38, 80)
    d.text((hx, y + 4), "Pilot rescued by drone boat",
           font=f_hero_sub, fill=INK)
    sub_lines = wrap(d, "US probing friendly fire; Iran claims it "
                        "recovered the rescue boat", f_hero_line, 620)
    y2 = draw_lines(d, sub_lines, hx, y + 34, f_hero_line, GREY, 22, 24)
    # hero pictogram: sky band, jet, waves, rescue boat
    px, py, pw, ph = 676, 134, 312, 168
    d.rectangle([px, py, px + pw, py + ph], fill=(232, 240, 244))
    p_jet(d, px + 28, py + 14, 180)
    p_waves(d, px + 14, py + ph - 52, pw - 28)
    p_boat(d, px + 196, py + ph - 70, 78)

    hero_bottom = max(y2, py + ph)
    d.rectangle([M, hero_bottom + 12, W - M, hero_bottom + 14], fill=RULE)

    # ---------- grid: 3 columns x 4 rows, dynamic row heights ----------
    f_date = font(FB, 17)
    f_head = font(FB, 19)
    f_sub = font(FR, 15)
    col_w = (W - 2 * M - 2 * 24) / 3
    tw_grid = col_w - 62
    gx = M
    gy = hero_bottom + 26
    row_gap = 6
    heights = []
    cells = []
    for i, (pic, lines, sub, date) in enumerate(STORIES):
        h, hl, sl = grid_cell_height(d, lines, sub, f_date, f_head, f_sub,
                                     tw_grid)
        cells.append((pic, hl, sl, date))
        if i % 3 == 0:
            heights.append(h)
        else:
            heights[-1] = max(heights[-1], h)
    grid_h = sum(heights) + row_gap * 3
    if gy + grid_h > 868:
        raise SystemExit(f"OVERFLOW: grid ends {gy + grid_h}, budget 868")
    y = gy
    for r in range(4):
        for c in range(3):
            i = r * 3 + c
            if i >= len(cells):
                continue
            pic, hl, sl, date = cells[i]
            x = gx + c * (col_w + 24)
            pic(d, x, y + 2, 50)
            tx = x + 62
            d.text((tx, y), date, font=f_date, fill=BURG)
            yy = y + 19
            for ln in hl:
                d.text((tx, yy), ln, font=f_head, fill=INK)
                yy += 22
            yy += 2
            for sln in sl:
                d.text((tx, yy), sln, font=f_sub, fill=GREY)
                yy += 18
        y += heights[r] + row_gap

    # ---------- briefs strip ----------
    by = y + 6
    d.rectangle([M, by, W - M, by + 2], fill=BURG)
    f_brief_h = font(FB, 19)
    f_brief = font(FR, 20)
    d.text((M, by + 10), "ALSO TODAY", font=f_brief_h, fill=BURG)
    for i, b in enumerate(BRIEFS):
        d.text((M, by + 36 + i * 24), "·  " + b, font=f_brief, fill=INK)

    # ---------- footer ----------
    fy = by + 36 + 3 * 24 + 6
    if fy + 30 > H - 8:
        raise SystemExit(f"OVERFLOW: footer at {fy}, canvas {H}")
    d.rectangle([M, fy, W - M, fy + 2], fill=RULE)
    f_foot = font(FR, 19)
    foot = "Sources: AP · AFP · Reuters · BBC · SCMP · PBS"
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, fy + 10), foot, font=f_foot, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
