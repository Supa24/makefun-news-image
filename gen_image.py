#!/usr/bin/env python3
"""Generate entry.png: a newspaper front-page infographic summing up the
world news of Thursday 3 December 2026.

Deterministic: fixed layout, fixed fonts, fixed palette, no timestamps,
no randomness, no network. Rendered with PIL (DejaVu fonts shipped with
the OS) into a 1024x1024 PNG.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (20, 20, 20)
NAVY = (22, 35, 63)
NAVY_LIGHT = (38, 56, 94)
GOLD = (232, 193, 90)
RED = (179, 32, 44)
RULE = (190, 180, 158)
PANEL_BG = (255, 253, 247)
PANEL_EDGE = (206, 196, 172)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def circle_icon(draw, cx, cy, r, colour, glyph, gfont, gfill=(255, 255, 255)):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255), width=3)
    tw = draw.textlength(glyph, font=gfont)
    th = gfont.size
    draw.text((cx - tw / 2, cy - th / 2 - 2), glyph, font=gfont, fill=gfill)


def star(draw, cx, cy, r, colour):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=colour)


def fit_lines(draw, text, max_w, start_size, min_size, max_lines=2):
    """Shrink the font until the wrapped text fits in max_lines lines."""
    for size in range(start_size, min_size - 1, -1):
        fnt = font(SANS_B, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
    fnt = font(SANS_B, min_size)
    return fnt, wrap(draw, text, fnt, max_w)[:max_lines]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.rectangle([0, 168, W, 172], fill=GOLD)
    f_mast = font(SERIF_B, 78)
    f_date = font(SANS_B, 52)
    f_sub = font(SANS_B, 22)
    title = "THE WORLD"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 6), title, font=f_mast, fill=(255, 255, 255))
    date = "3 DECEMBER 2026"
    tw = d.textlength(date, font=f_date)
    d.text(((W - tw) / 2, 84), date, font=f_date, fill=GOLD)
    sub = "THURSDAY  •  THE DAY'S WORLD NEWS IN ONE PAGE"
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, 140), sub, font=f_sub, fill=(200, 210, 230))

    # ---- Lead story: Ukraine --------------------------------------------
    lx, ly, lw, lh = 28, 188, W - 56, 138
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=PANEL_BG, outline=PANEL_EDGE, width=2)
    d.rectangle([lx, ly, lx + 10, ly + lh], fill=RED)
    f_kick = font(SANS_B, 21)
    f_lead = font(SANS_B, 38)
    d.text((lx + 118, ly + 14), "UKRAINE  —  LEAD STORY", font=f_kick, fill=RED)
    lead_lines = [
        "Russian strikes kill 24 across Ukraine;",
        "German embassy in Kyiv damaged",
    ]
    draw_lines(d, lead_lines, lx + 118, ly + 44, f_lead, INK, 46)
    # explosion icon
    cx, cy = lx + 62, ly + lh // 2
    d.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], fill=RED)
    d.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], outline=(255, 255, 255), width=3)
    star(d, cx, cy, 30, GOLD)

    # ---- Grid: six stories ----------------------------------------------
    stories = [
        ("NATO", (30, 80, 140), "N",
         "NATO split over shooting down Russian missiles"),
        ("GAZA", (20, 120, 90), "G",
         "Floods swamp 20,000+ refugee tents in Gaza"),
        ("NEPAL", (140, 90, 40), "▲",
         "Nepal declares ~4,000 missing in floods dead"),
        ("FAMINE", (170, 120, 30), "F",
         "UN warns of famine in Sudan, S. Sudan, Somalia"),
        ("USA  •  NVIDIA", (20, 110, 60), "■",
         "Nvidia chief Jensen Huang testifies to US Senate"),
        ("SAUDI ARABIA", (120, 60, 30), "R",
         "Houthi missile debris injures 4 in Riyadh"),
    ]
    gx, gy = 28, 342
    cw, ch, gap = 474, 164, 18
    f_k = font(SANS_B, 20)
    f_g = font(SANS_B, 34)
    for i, (kicker, colour, glyph, headline) in enumerate(stories):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], fill=PANEL_BG, outline=PANEL_EDGE, width=2)
        d.rectangle([x, y, x + cw, y + 6], fill=colour)
        d.text((x + 96, y + 20), kicker, font=f_k, fill=colour)
        f_h, lines = fit_lines(d, headline, cw - 96 - 14, 29, 24)
        draw_lines(d, lines, x + 96, y + 50, f_h, INK, f_h.size + 9)
        circle_icon(d, x + 52, y + ch // 2 + 6, 34, colour, glyph, f_g)

    # ---- Bottom strip: El Nino + Word of the Year ------------------------
    by = gy + 3 * ch + 2 * gap + 8  # 878
    bh = 96
    bw = 474
    f_bk = font(SANS_B, 20)
    f_bh = font(SANS_B, 24)
    # El Nino
    x = 28
    d.rectangle([x, by, x + bw, by + bh], fill=NAVY, outline=NAVY, width=2)
    d.text((x + 88, by + 10), "CLIMATE", font=f_bk, fill=GOLD)
    draw_lines(d, ["Strongest El Niño on record", "peaks Dec–Jan, WMO says"],
               x + 88, by + 36, f_bh, (255, 255, 255), 30)
    circle_icon(d, x + 48, by + bh // 2, 30, (232, 193, 90), "E", f_g, gfill=NAVY)
    # Word of the Year
    x = 28 + bw + gap
    d.rectangle([x, by, x + bw, by + bh], fill=NAVY, outline=NAVY, width=2)
    d.text((x + 88, by + 10), "WORD OF THE YEAR", font=f_bk, fill=GOLD)
    draw_lines(d, ["Oxford picks “slopaganda”", "as Word of the Year 2026"],
               x + 88, by + 36, f_bh, (255, 255, 255), 30)
    circle_icon(d, x + 48, by + bh // 2, 30, (232, 193, 90), "W", f_g, gfill=NAVY)

    # ---- Footer ----------------------------------------------------------
    f_f = font(SANS, 19)
    foot = "All events reported on Thursday 3 December 2026  •  Sources: wire reports"
    tw = d.textlength(foot, font=f_f)
    d.text(((W - tw) / 2, 988), foot, font=f_f, fill=(110, 100, 80))

    return img


def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = build()
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({os.path.getsize(out)} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
