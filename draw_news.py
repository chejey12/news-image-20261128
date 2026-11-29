"""Draw the 28 November 2026 world-news poster.

Everything here is deterministic: fixed geometry, fixed palette, no clock and no randomness.
The generated entry.png is committed to the repository and main.ts copies it to /output.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (11, 18, 32)
PANEL = (21, 35, 56)
PANEL_EDGE = (39, 60, 88)
WHITE = (245, 246, 240)
MUTED = (164, 179, 199)
GOLD = (241, 189, 76)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


def text(d, xy, s, size, fill=WHITE, bold=True, anchor=None):
    d.text(xy, s, font=font(size, bold), fill=fill, anchor=anchor)


def fit_lines(d, s, size, max_width):
    words = s.split()
    lines, cur = [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if d.textlength(trial, font=font(size)) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines[:3]


def icon(d, cx, cy, kind, accent):
    """Small flat pictogram, drawn from primitives so it stays crisp when shrunk."""
    r = 34
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(accent[0] // 3, accent[1] // 3, accent[2] // 3), outline=accent, width=3)
    w = WHITE
    if kind == "ship":
        d.polygon([(cx - 23, cy + 8), (cx + 23, cy + 8), (cx + 15, cy + 20), (cx - 15, cy + 20)], fill=w)
        d.line((cx, cy + 8, cx, cy - 22), fill=w, width=4)
        d.polygon([(cx + 1, cy - 21), (cx + 17, cy - 13), (cx + 1, cy - 6)], fill=accent)
        d.line((cx - 26, cy + 26, cx - 12, cy + 26, cx - 4, cy + 22, cx + 8, cy + 28, cx + 26, cy + 24), fill=accent, width=3)
    elif kind == "shield":
        d.polygon([(cx, cy - 24), (cx + 21, cy - 15), (cx + 18, cy + 12), (cx, cy + 25), (cx - 18, cy + 12), (cx - 21, cy - 15)], outline=w, width=4)
        d.line((cx - 9, cy + 2, cx + 9, cy - 5), fill=accent, width=4)
        d.polygon([(cx + 9, cy - 10), (cx + 17, cy - 6), (cx + 9, cy - 1)], fill=accent)
    elif kind == "plane":
        d.polygon([(cx - 24, cy + 4), (cx + 14, cy - 8), (cx + 24, cy - 8), (cx + 16, cy - 1), (cx + 20, cy + 6),
                   (cx + 10, cy + 10), (cx + 2, cy + 3), (cx - 8, cy + 13), (cx - 14, cy + 12), (cx - 8, cy + 2)], fill=w)
        for a in range(0, 360, 60):
            import math
            x = cx + int(26 * math.cos(math.radians(a)))
            y = cy + 16 + int(12 * math.sin(math.radians(a)))
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=accent)
    elif kind == "clinic":
        d.rounded_rectangle((cx - 20, cy - 20, cx + 20, cy + 20), radius=5, outline=w, width=4)
        d.rectangle((cx - 5, cy - 14, cx + 5, cy + 14), fill=accent)
        d.rectangle((cx - 14, cy - 5, cx + 14, cy + 5), fill=accent)
    elif kind == "ballot":
        d.rounded_rectangle((cx - 19, cy - 20, cx + 19, cy + 19), radius=4, outline=w, width=4)
        d.line((cx - 11, cy - 10, cx - 2, cy - 1, cx + 12, cy - 15), fill=accent, width=5, joint="curve")
        d.line((cx - 12, cy + 11, cx + 12, cy + 11), fill=w, width=3)
    elif kind == "parliament":
        d.polygon([(cx - 25, cy - 16), (cx, cy - 28), (cx + 25, cy - 16)], fill=accent)
        for x in range(-22, 23, 11):
            d.rectangle((cx + x - 3, cy - 12, cx + x + 3, cy + 18), fill=w)
        d.rectangle((cx - 26, cy + 20, cx + 26, cy + 25), fill=w)
    elif kind == "crowd":
        for dx, dy in [(-18, 4), (0, -2), (18, 4)]:
            d.ellipse((cx + dx - 6, cy + dy - 12, cx + dx + 6, cy + dy), fill=w)
            d.line((cx + dx, cy + dy, cx + dx, cy + dy + 18), fill=w, width=5)
        d.line((cx - 28, cy - 18, cx - 16, cy - 28), fill=accent, width=4)
        d.line((cx + 28, cy - 18, cx + 16, cy - 28), fill=accent, width=4)
        d.line((cx, cy - 16, cx, cy - 30), fill=accent, width=4)
    elif kind == "bank":
        d.polygon([(cx - 26, cy - 10), (cx, cy - 26), (cx + 26, cy - 10)], fill=accent)
        for x in range(-21, 22, 10):
            d.rectangle((cx + x - 3, cy - 6, cx + x + 3, cy + 17), fill=w)
        d.rectangle((cx - 27, cy + 20, cx + 27, cy + 25), fill=w)
    elif kind == "trophy":
        d.rounded_rectangle((cx - 15, cy - 20, cx + 15, cy + 6), radius=5, outline=w, width=4)
        d.arc((cx - 26, cy - 16, cx - 8, cy + 2), 80, 280, fill=w, width=4)
        d.arc((cx + 8, cy - 16, cx + 26, cy + 2), 260, 100, fill=w, width=4)
        d.line((cx, cy + 6, cx, cy + 15), fill=w, width=4)
        d.line((cx - 11, cy + 20, cx + 11, cy + 20), fill=accent, width=5)
    elif kind == "blast":
        d.polygon([(cx - 3, cy + 22), (cx - 16, cy - 3), (cx - 5, cy - 3), (cx - 10, cy - 24),
                   (cx + 10, cy - 7), (cx + 2, cy - 7), (cx + 17, cy + 16)], fill=accent)
    elif kind == "bus":
        d.rounded_rectangle((cx - 24, cy - 14, cx + 18, cy + 12), radius=4, outline=w, width=4)
        d.line((cx - 24, cy - 2, cx + 18, cy - 2), fill=w, width=3)
        for x in (-14, 0, 12):
            d.ellipse((cx + x - 4, cy + 11, cx + x + 4, cy + 19), fill=accent)
    elif kind == "gavel":
        d.line((cx - 14, cy - 20, cx + 12, cy + 6), fill=w, width=5)
        d.polygon([(cx + 6, cy - 20), (cx + 22, cy - 8), (cx + 13, cy + 1), (cx - 3, cy - 11)], fill=accent)
        d.line((cx - 24, cy + 20, cx + 18, cy + 20), fill=w, width=4)


def tile(d, x, y, accent, kind, place, headline, detail):
    d.rounded_rectangle((x, y, x + 304, y + 224), radius=14, fill=PANEL, outline=PANEL_EDGE, width=2)
    d.rounded_rectangle((x, y, x + 8, y + 224), radius=4, fill=accent)
    icon(d, x + 58, y + 64, kind, accent)
    text(d, (x + 104, y + 24), place.upper(), 20, accent)
    lines = fit_lines(d, headline, 24, 184)
    for i, line in enumerate(lines):
        text(d, (x + 104, y + 56 + 31 * i), line, 24)
    d.line((x + 22, y + 174, x + 282, y + 174), fill=PANEL_EDGE, width=2)
    text(d, (x + 22, y + 186), detail, 18, MUTED, bold=False)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # quiet vertical wash
    for y in range(H):
        v = int(4 * (1 - y / H))
        d.line((0, y, W, y), fill=(BG[0] + v, BG[1] + v, BG[2] + v))

    text(d, (44, 20), "THE WORLD ON", 26, GOLD)
    text(d, (40, 48), "28 NOV 2026", 86)
    text(d, (986, 36), "SATURDAY", 30, WHITE, anchor="ra")
    text(d, (986, 76), "ONE DAY / WORLD NEWS", 22, MUTED, False, "ra")
    d.line((44, 148, 980, 148), fill=GOLD, width=3)

    tiles = [
        ((237, 108, 74), "ship", "Hormuz", "TANKERS ATTACKED", "Iran blockade enforced"),
        ((243, 176, 72), "shield", "Saudi Arabia", "MISSILES STOPPED", "Houthis claim airport hit"),
        ((214, 86, 86), "plane", "Myanmar", "AIRSTRIKES / 60+ DEAD", "Mobye, Rakhine and Magway"),
        ((96, 178, 168), "clinic", "Gaza City", "MSF GUARDS KILLED", "Clinic staff struck by drone"),
        ((110, 156, 226), "ballot", "Taiwan", "LOCAL ELECTIONS", "DPP 10, KMT 12"),
        ((122, 190, 120), "parliament", "Victoria", "WILSON WINS", "First millennial premier"),
        ((196, 118, 202), "crowd", "Tirana", "PROTESTS CLASH", "Tear gas; 30 injured"),
        ((96, 162, 214), "bank", "United States", "BANK FAILS", "United Fidelity: $5.9bn"),
        ((236, 186, 80), "trophy", "Libertadores", "PALMEIRAS WIN", "Fourth title, 1-0"),
    ]
    for i, t in enumerate(tiles):
        tile(d, 44 + (i % 3) * 318, 168 + (i // 3) * 238, *t)

    d.line((44, 884, 980, 884), fill=GOLD, width=2)
    small = [
        ("blast", "AFGHANISTAN", "Explosion kills 10 students"),
        ("bus", "HONDURAS", "Bus crash kills 9"),
        ("gavel", "FALKLANDS", "Court rejects Argentina oil bid"),
    ]
    for i, (kind, place, detail) in enumerate(small):
        x = 44 + i * 318
        d.rounded_rectangle((x, 900, x + 304, 1014), radius=12, fill=PANEL, outline=PANEL_EDGE, width=2)
        icon(d, x + 44, 957, kind, MUTED)
        text(d, (x + 92, 918), place, 19, GOLD)
        for j, line in enumerate(fit_lines(d, detail, 20, 196)):
            text(d, (x + 92, 948 + 26 * j), line, 20, WHITE, bold=False)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
