#!/usr/bin/env python3
"""Draw the Dec 5 2026 world-news front page (1024x1024 PNG) from scratch.

PIL shapes and text only: no photos, no copied art, no network.
Run:  python3 draw_image.py   (writes entry.png next to this file)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (22, 22, 22)
RED = (158, 27, 27)
MUTED = (90, 88, 80)
RULE = (40, 40, 40)
BLUE = (44, 74, 110)
GOLD = (176, 124, 32)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left", max_w=None):
    """Draw wrapped lines; returns y after the last line."""
    if leading is None:
        leading = int(fnt.size * 1.18)
    for line in lines:
        if align == "center":
            w = draw.textlength(line, font=fnt)
            draw.text((x + (max_w - w) / 2, y), line, font=fnt, fill=fill)
        else:
            draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hrule(draw, x0, x1, y, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_lead_scene(draw, x0, y0, x1, y1):
    """Stylised night scene: research complex silhouettes under a blast."""
    draw.rectangle([x0, y0, x1, y1], fill=(24, 34, 58))
    # dusk band
    draw.rectangle([x0, y0 + (y1 - y0) * 2 // 3, x1, y1], fill=(58, 48, 66))
    # stars
    for sx, sy in [(0.12, 0.15), (0.3, 0.08), (0.55, 0.2), (0.78, 0.1), (0.9, 0.28),
                   (0.05, 0.4), (0.42, 0.3), (0.66, 0.05)]:
        px, py = x0 + int((x1 - x0) * sx), y0 + int((y1 - y0) * sy)
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(240, 235, 210))
    # blast cloud, right of centre
    cx, cy = x0 + int((x1 - x0) * 0.68), y0 + int((y1 - y0) * 0.58)
    for r, col in [(72, (214, 84, 32)), (54, (232, 128, 40)), (38, (246, 178, 60)),
                   (22, (252, 220, 110))]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    # embers
    for ex, ey, er in [(0.5, 0.38, 5), (0.82, 0.45, 4), (0.58, 0.66, 5),
                       (0.76, 0.32, 3), (0.9, 0.58, 4)]:
        px, py = x0 + int((x1 - x0) * ex), y0 + int((y1 - y0) * ey)
        draw.ellipse([px - er, py - er, px + er, py + er], fill=(252, 200, 80))
    # smoke puffs rising
    for sx, sy, r in [(0.58, 0.22, 22), (0.64, 0.14, 17), (0.72, 0.2, 19), (0.68, 0.07, 13)]:
        px, py = x0 + int((x1 - x0) * sx), y0 + int((y1 - y0) * sy)
        draw.ellipse([px - r, py - r, px + r, py + r], fill=(120, 116, 112))
    # facility silhouettes along the bottom
    base = y1
    for bx, bw, bh in [(0.0, 0.16, 0.30), (0.16, 0.10, 0.44), (0.26, 0.20, 0.26),
                       (0.46, 0.12, 0.38), (0.58, 0.14, 0.24), (0.72, 0.13, 0.34),
                       (0.85, 0.15, 0.28)]:
        px = x0 + int((x1 - x0) * bx)
        pw = int((x1 - x0) * bw)
        ph = int((y1 - y0) * bh)
        draw.rectangle([px, base - ph, px + pw, base], fill=(12, 14, 20))
    # lit windows
    for wx, wy in [(0.05, 0.82), (0.19, 0.72), (0.31, 0.84), (0.5, 0.76),
                   (0.63, 0.86), (0.78, 0.78), (0.9, 0.84)]:
        px, py = x0 + int((x1 - x0) * wx), y0 + int((y1 - y0) * wy)
        draw.rectangle([px, py, px + 7, py + 9], fill=(246, 200, 90))


def draw_kyiv_scene(draw, x0, y0, x1, y1):
    """City skyline with a smoke plume and a small fire."""
    draw.rectangle([x0, y0, x1, y1], fill=(206, 214, 222))
    draw.rectangle([x0, y0 + (y1 - y0) * 3 // 5, x1, y1], fill=(150, 158, 168))
    # smoke plume
    for sx, sy, r in [(0.62, 0.18, 20), (0.68, 0.30, 26), (0.60, 0.44, 22), (0.7, 0.55, 18)]:
        px, py = x0 + int((x1 - x0) * sx), y0 + int((y1 - y0) * sy)
        draw.ellipse([px - r, py - r, px + r, py + r], fill=(96, 98, 102))
    # skyline
    base = y1
    for bx, bw, bh in [(0.0, 0.18, 0.42), (0.18, 0.12, 0.58), (0.30, 0.16, 0.36),
                       (0.46, 0.14, 0.5), (0.60, 0.16, 0.4), (0.76, 0.12, 0.55),
                       (0.88, 0.12, 0.34)]:
        px = x0 + int((x1 - x0) * bx)
        pw = int((x1 - x0) * bw)
        ph = int((y1 - y0) * bh)
        draw.rectangle([px, base - ph, px + pw, base], fill=(52, 58, 66))
    # dome on one tower
    dx = x0 + int((x1 - x0) * 0.24)
    draw.ellipse([dx - 12, base - int((y1 - y0) * 0.58) - 14, dx + 12,
                  base - int((y1 - y0) * 0.58) + 8], fill=(52, 58, 66))
    # flame at the base of the plume, drawn last so it shows
    fx, fy = x0 + int((x1 - x0) * 0.66), y0 + int((y1 - y0) * 0.78)
    draw.polygon([(fx - 16, fy + 12), (fx - 6, fy - 16), (fx + 2, fy + 2),
                  (fx + 10, fy - 20), (fx + 18, fy + 12)], fill=(214, 84, 32))
    draw.polygon([(fx - 8, fy + 12), (fx - 3, fy - 6), (fx + 4, fy + 4),
                  (fx + 9, fy + 12)], fill=(246, 178, 60))


def icon_flame(draw, cx, cy, s):
    draw.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.28, cy - s * 0.15),
                  (cx - s * 0.05, cy + s * 0.2), (cx + s * 0.18, cy - s * 0.55),
                  (cx + s * 0.45, cy + s * 0.5)], fill=(255, 255, 255))
    draw.polygon([(cx - s * 0.2, cy + s * 0.5), (cx - s * 0.1, cy + s * 0.05),
                  (cx + s * 0.12, cy + s * 0.3), (cx + s * 0.22, cy + s * 0.5)],
                 fill=(246, 178, 60))


def icon_flags(draw, cx, cy, s):
    draw.line([(cx - s * 0.4, cy - s * 0.5), (cx - s * 0.4, cy + s * 0.5)],
              fill=(255, 255, 255), width=4)
    draw.line([(cx + s * 0.4, cy - s * 0.5), (cx + s * 0.4, cy + s * 0.5)],
              fill=(255, 255, 255), width=4)
    draw.polygon([(cx - s * 0.4, cy - s * 0.5), (cx - s * 0.02, cy - s * 0.32),
                  (cx - s * 0.4, cy - s * 0.14)], fill=(200, 40, 40))
    draw.polygon([(cx + s * 0.4, cy - s * 0.5), (cx + s * 0.78, cy - s * 0.32),
                  (cx + s * 0.4, cy - s * 0.14)], fill=(200, 40, 40))
    for fx, fy in [(cx - s * 0.22, cy - s * 0.32), (cx + s * 0.58, cy - s * 0.32)]:
        draw.ellipse([fx - 3, fy - 3, fx + 3, fy + 3], fill=(255, 220, 80))


def icon_dove(draw, cx, cy, s):
    draw.ellipse([cx - s * 0.5, cy - s * 0.05, cx + s * 0.5, cy + s * 0.35],
                 fill=(255, 255, 255))
    draw.ellipse([cx + s * 0.32, cy - s * 0.42, cx + s * 0.62, cy - s * 0.12],
                 fill=(255, 255, 255))
    draw.polygon([(cx + s * 0.58, cy - s * 0.32), (cx + s * 0.85, cy - s * 0.24),
                  (cx + s * 0.58, cy - s * 0.18)], fill=(255, 200, 60))
    draw.ellipse([cx + s * 0.42, cy - s * 0.36, cx + s * 0.46, cy - s * 0.32],
                 fill=(22, 22, 22))
    draw.polygon([(cx - s * 0.3, cy - s * 0.02), (cx + s * 0.05, cy - s * 0.55),
                  (cx + s * 0.3, cy - s * 0.02)], fill=(235, 235, 235))
    # olive sprig
    draw.line([(cx - s * 0.55, cy + s * 0.45), (cx - s * 0.05, cy + s * 0.55)],
              fill=(90, 140, 70), width=3)
    for lx in (-0.45, -0.3, -0.15):
        draw.ellipse([cx + s * lx, cy + s * 0.42, cx + s * (lx + 0.14),
                      cy + s * 0.58], fill=(90, 140, 70))


def icon_chart(draw, cx, cy, s):
    bars = [0.3, 0.5, 0.42, 0.72, 0.95]
    bw = s * 0.26
    for i, h in enumerate(bars):
        bx = cx - s * 0.7 + i * s * 0.3
        draw.rectangle([bx, cy + s * 0.5 - h * s, bx + bw, cy + s * 0.5],
                       fill=(255, 255, 255))
    draw.line([(cx - s * 0.75, cy + s * 0.5 - s * 0.95),
               (cx + s * 0.75, cy - s * 0.35)], fill=(246, 178, 60), width=5)
    draw.polygon([(cx + s * 0.75, cy - s * 0.35), (cx + s * 0.45, cy - s * 0.35),
                  (cx + s * 0.75, cy - s * 0.05)], fill=(246, 178, 60))


def icon_capitol(draw, cx, cy, s):
    draw.rectangle([cx - s * 0.62, cy + s * 0.2, cx + s * 0.62, cy + s * 0.5],
                   fill=(255, 255, 255))
    draw.ellipse([cx - s * 0.3, cy - s * 0.42, cx + s * 0.3, cy + s * 0.28],
                 fill=(255, 255, 255))
    draw.rectangle([cx - s * 0.05, cy - s * 0.62, cx + s * 0.05, cy - s * 0.4],
                   fill=(255, 255, 255))
    for i in range(-2, 3):
        bx = cx + i * s * 0.22
        draw.rectangle([bx - 4, cy - s * 0.02, bx + 4, cy + s * 0.2],
                       fill=(44, 74, 110))


def icon_cubs(draw, cx, cy, s):
    # paw print: one pad, four toes — reads as an animal at small size
    draw.ellipse([cx - s * 0.28, cy - s * 0.05, cx + s * 0.28, cy + s * 0.45],
                 fill=(255, 255, 255))
    for tx, ty in [(-0.32, -0.32), (-0.11, -0.42), (0.11, -0.42), (0.32, -0.32)]:
        draw.ellipse([cx + s * tx - 9, cy + s * ty - 9, cx + s * tx + 9,
                      cy + s * ty + 9], fill=(255, 255, 255))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    L, R = 36, 988  # margins

    # --- top strip: date left, edition right ---
    f_top = font(SANS_B, 23)
    d.text((L, 26), "SATURDAY 5 DECEMBER 2026", font=f_top, fill=INK)
    right = "WORLD NEWS  •  ONE DAY, ONE PAGE"
    d.text((R - d.textlength(right, font=f_top), 26), right, font=f_top, fill=INK)
    hrule(d, L, R, 60, 2)

    # --- masthead ---
    f_mast = font(SERIF_B, 98)
    title = "THE WORLD TODAY"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 66), title,
           font=f_mast, fill=INK)
    hrule(d, L, R, 178, 5)
    hrule(d, L, R, 184, 1)

    # --- kicker line ---
    f_kick = font(SANS_B, 22)
    kick = "THE DAY'S WORLD NEWS IN ONE PICTURE"
    d.text(((W - d.textlength(kick, font=f_kick)) / 2, 196), kick,
           font=f_kick, fill=RED)
    hrule(d, L, R, 230, 2)

    # --- lead story: Sarov (left) + Kyiv (right) ---
    lead_y, lead_h = 246, 332
    mid_x = 648
    # left: illustration
    d.rectangle([L, lead_y, mid_x - 24, lead_y + 148], outline=INK, width=2)
    draw_lead_scene(d, L + 2, lead_y + 2, mid_x - 26, lead_y + 146)
    f_lab = font(SANS_B, 19)
    d.text((L, lead_y + 156), "RUSSIA  •  LEAD STORY", font=f_lab, fill=RED)
    f_lead = font(SERIF_B, 40)
    y = lead_y + 182
    y = text_block(d, L, y, wrap(d, "BLAST AT SAROV NUCLEAR CENTRE KILLS FIVE",
                                 f_lead, mid_x - 24 - L), f_lead, leading=44)
    f_deck = font(SERIF, 24)
    y = text_block(d, L, y + 4, wrap(
        d, "Fire at the weapons research site; officials say there is no radiation risk.",
        f_deck, mid_x - 24 - L), f_deck, leading=28)

    # divider
    d.line([(mid_x, lead_y), (mid_x, lead_y + lead_h)], fill=RULE, width=1)
    # right: Kyiv
    kx0, kx1 = mid_x + 24, R
    d.rectangle([kx0, lead_y, kx1, lead_y + 120], outline=INK, width=2)
    draw_kyiv_scene(d, kx0 + 2, lead_y + 2, kx1 - 2, lead_y + 118)
    d.text((kx0, lead_y + 128), "UKRAINE", font=f_lab, fill=RED)
    f_kiev = font(SERIF_B, 38)
    y = lead_y + 154
    y = text_block(d, kx0, y, wrap(d, "KYIV STRIKES KILL 25", f_kiev, kx1 - kx0),
                   f_kiev, leading=42)
    f_kdeck = font(SERIF, 23)
    y = text_block(d, kx0, y + 4, wrap(
        d, "German embassy damaged; Berlin summons Russia's envoy.",
        f_kdeck, kx1 - kx0), f_kdeck, leading=28)

    # --- section rule ---
    hrule(d, L, R, 578, 3)

    # --- six-card grid ---
    cards = [
        ("PAPUA RIOTS KILL 62", "Self-rule protests turn deadly in Indonesia.",
         (158, 27, 27), icon_flame),
        ("KIM BACK FROM CHINA", "Xi: Beijing and Pyongyang agree to tighten ties.",
         (44, 74, 110), icon_flags),
        ("CONGO-RWANDA 'PEACE'", "Treaty signed in Washington; fighting resumes in hours.",
         (44, 90, 74), icon_dove),
        ("INDIA HIKES RATES", "Repo rate up 50bp to 6% to tame inflation.",
         (120, 84, 20), icon_chart),
        ("EPSTEIN FILES BILL", "Senate lets victims sue; bill goes to Trump.",
         (70, 60, 90), icon_capitol),
        ("CHEETAH HAS CUBS", "Botswana cheetah gives birth to four cubs at Kuno park.",
         (150, 90, 30), icon_cubs),
    ]
    gx, gy = L, 604
    cw, ch, gap = 300, 148, 26
    for i, (head, deck, band, icon) in enumerate(cards):
        cx0 = gx + (i % 3) * (cw + gap)
        cy0 = gy + (i // 3) * (ch + gap)
        cx1, cy1 = cx0 + cw, cy0 + ch
        # icon band
        d.rectangle([cx0, cy0, cx1, cy0 + 52], fill=band)
        icon(d, cx0 + 30, cy0 + 26, 34)
        f_ch = font(SERIF_B, 25)
        # headline to the right of the icon inside the band? No: headline below band
        y = cy0 + 60
        y = text_block(d, cx0, y, wrap(d, head, f_ch, cw), f_ch, leading=28)
        f_cd = font(SERIF, 21)
        text_block(d, cx0, y + 2, wrap(d, deck, f_cd, cw), f_cd, leading=25)
        if i % 3 < 2:
            d.line([(cx1 + 13, cy0), (cx1 + 13, cy1)], fill=(180, 176, 164), width=1)

    # --- footer ticker ---
    fy = 936
    hrule(d, L, R, fy, 3)
    f_foot = font(SANS_B, 20)
    d.text((L, fy + 12), "ALSO TODAY:", font=f_foot, fill=RED)
    f_ft = font(SANS, 20)
    also = ("Joshua Wong appeals 10-year sentence  •  Trump may close Kennedy Center  •  "
            "South Korea to gain nuclear submarines  •  Iran holds missile drills  •  "
            "Flu surges across the US")
    y = fy + 12
    y = text_block(d, L + 140, y, wrap(d, also, f_ft, R - L - 140), f_ft, leading=25)
    hrule(d, L, R, 1004, 2)
    f_col = font(SANS, 15)
    col = "THE WORLD TODAY  •  SATURDAY 5 DECEMBER 2026  •  ALL STORIES FIRST REPORTED ON 5 DECEMBER 2026"
    d.text(((W - d.textlength(col, font=f_col)) / 2, 1008), col, font=f_col, fill=MUTED)

    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    print(f"wrote {OUT}: {img.size} {size} bytes ({size / 1048576:.2f} MiB)")
    return OUT


if __name__ == "__main__":
    build()
