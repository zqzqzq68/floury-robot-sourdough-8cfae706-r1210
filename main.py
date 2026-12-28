#!/usr/bin/env python3
"""Floury Robot Sourdough: a tiny kitchen robot proudly presents its loaf.

Draws one original 1024x1024 PNG with Pillow at 2x supersampling, then
downscales for smooth edges. Writes /output/entry.png when that directory
exists (the grader), otherwise ./entry.png beside this file for local runs.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor; design space is 1024x1024
W = 1024 * S
rng = random.Random(20261228)

CREAM = (255, 243, 219)
PEACH = (255, 214, 170)
WALL_LINE = (240, 205, 165)
WOOD = (176, 116, 72)
WOOD_DARK = (140, 86, 52)
TEAL = (64, 166, 168)
TEAL_DARK = (38, 116, 122)
TEAL_LIGHT = (150, 220, 214)
FACE = (38, 48, 66)
GLOW = (255, 236, 170)
CORAL = (244, 114, 96)
PINK = (252, 170, 160)
FLOUR = (255, 252, 244)
CRUST = (196, 116, 52)
CRUST_DARK = (150, 80, 36)
CRUST_LIGHT = (232, 168, 92)
INK = (74, 52, 40)


def sc(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for name in names:
        if os.path.exists(name):
            return ImageFont.truetype(name, sc(size))
    return ImageFont.load_default(size=sc(size))


def blob(d, cx, cy, r, fill, n=9, squash=0.72):
    for _ in range(n):
        a = rng.uniform(0, math.tau)
        dist = rng.uniform(0, r * 0.55)
        rr = rng.uniform(r * 0.35, r * 0.62)
        x = cx + math.cos(a) * dist
        y = cy + math.sin(a) * dist * squash
        d.ellipse(box(x - rr, y - rr * squash, x + rr, y + rr * squash), fill=fill)


def sparkle(d, cx, cy, r, fill):
    d.polygon(pts([(cx, cy - r), (cx + r * 0.28, cy - r * 0.28),
                   (cx + r, cy), (cx + r * 0.28, cy + r * 0.28),
                   (cx, cy + r), (cx - r * 0.28, cy + r * 0.28),
                   (cx - r, cy), (cx - r * 0.28, cy - r * 0.28)]), fill=fill)


def heart(d, cx, cy, r, fill):
    d.ellipse(box(cx - r, cy - r * 0.75, cx, cy + r * 0.25), fill=fill)
    d.ellipse(box(cx, cy - r * 0.75, cx + r, cy + r * 0.25), fill=fill)
    d.polygon(pts([(cx - r * 0.92, cy - r * 0.05), (cx + r * 0.92, cy - r * 0.05),
                   (cx, cy + r)]), fill=fill)


def background(d):
    for y in range(1024):
        t = y / 1023
        col = tuple(int(CREAM[i] + (PEACH[i] - CREAM[i]) * t) for i in range(3))
        d.line([(0, sc(y)), (W, sc(y))], fill=col, width=S)
    # faint wall tiles
    for x in range(64, 1024, 128):
        d.line([(sc(x), 0), (sc(x), sc(800))], fill=WALL_LINE, width=sc(2))
    for y in range(96, 800, 128):
        d.line([(0, sc(y)), (W, sc(y))], fill=WALL_LINE, width=sc(2))
    # round window with morning sun, upper left
    d.ellipse(box(56, 64, 300, 308), fill=(255, 250, 230), outline=WOOD, width=sc(14))
    d.ellipse(box(84, 92, 272, 280), fill=(190, 230, 240))
    d.ellipse(box(118, 116, 196, 194), fill=(255, 205, 84))
    for a in range(0, 360, 45):
        x0 = 157 + 52 * math.cos(math.radians(a))
        y0 = 155 + 52 * math.sin(math.radians(a))
        x1 = 157 + 68 * math.cos(math.radians(a))
        y1 = 155 + 68 * math.sin(math.radians(a))
        d.line(pts([(x0, y0), (x1, y1)]), fill=(255, 180, 70), width=sc(7))
    blob(d, 222, 238, 34, (255, 255, 255), n=7)
    blob(d, 128, 252, 26, (255, 255, 255), n=6)
    d.line(pts([(178, 78), (178, 294)]), fill=WOOD, width=sc(10))
    d.line(pts([(70, 186), (286, 186)]), fill=WOOD, width=sc(10))
    # shelf with jars, upper right
    d.rounded_rectangle(box(742, 252, 972, 276), radius=sc(10), fill=WOOD)
    for jx, jc, jh in [(770, CORAL, 74), (838, TEAL, 96), (908, (240, 180, 80), 64)]:
        d.rounded_rectangle(box(jx, 252 - jh, jx + 52, 252), radius=sc(12),
                            fill=jc, outline=INK, width=sc(3))
        d.rounded_rectangle(box(jx + 6, 240 - jh, jx + 46, 254 - jh), radius=sc(6),
                            fill=WOOD_DARK)
        d.ellipse(box(jx + 14, 252 - jh + 26, jx + 38, 252 - jh + 50), fill=FLOUR)
    # bunting across the top
    cols = [CORAL, (240, 180, 80), TEAL, PINK, (150, 190, 110)]
    for i in range(9):
        x = 330 + i * 52
        y = 58 + 26 * math.sin(i / 8 * math.pi)
        d.polygon(pts([(x, y), (x + 44, y + 4), (x + 22, y + 52)]), fill=cols[i % 5])
    d.arc(box(320, -60, 830, 150), start=15, end=165, fill=INK, width=sc(3))
    # counter
    d.rectangle(box(0, 812, 1024, 1024), fill=WOOD)
    d.rectangle(box(0, 812, 1024, 842), fill=WOOD_DARK)
    for y in (884, 944):
        d.line(pts([(0, y), (1024, y)]), fill=WOOD_DARK, width=sc(4))
    for x in range(40, 1024, 170):
        d.line(pts([(x, 852), (x + 90, 852)]), fill=(196, 140, 92), width=sc(5))


def props(d):
    # tipped flour sack, lower left, spilling
    d.polygon(pts([(96, 812), (128, 700), (238, 684), (268, 812)]),
              fill=(238, 220, 188), outline=INK, width=sc(4))
    d.polygon(pts([(128, 700), (238, 684), (252, 724), (116, 738)]),
              fill=(222, 198, 158), outline=INK, width=sc(3))
    blob(d, 182, 756, 42, FLOUR, n=8)
    d.text((sc(182), sc(788)), "FLOUR", font=font(25), fill=INK, anchor="mm")
    blob(d, 300, 826, 52, FLOUR, n=10)
    blob(d, 392, 842, 34, FLOUR, n=8)
    # mixing bowl with dough, lower right
    d.pieslice(box(742, 690, 962, 910), start=0, end=180, fill=CORAL, outline=INK, width=sc(4))
    d.ellipse(box(742, 772, 962, 828), fill=(255, 226, 190), outline=INK, width=sc(4))
    blob(d, 852, 794, 46, (250, 232, 196), n=8)
    d.line(pts([(902, 786), (972, 704)]), fill=WOOD_DARK, width=sc(13))
    d.ellipse(box(958, 684, 990, 716), fill=WOOD, outline=INK, width=sc(3))
    blob(d, 790, 838, 36, FLOUR, n=8)
    # rolling pin on the counter
    d.rounded_rectangle(box(636, 856, 806, 888), radius=sc(16), fill=(222, 178, 128),
                        outline=INK, width=sc(3))
    d.line(pts([(606, 872), (640, 872)]), fill=WOOD_DARK, width=sc(12))
    d.line(pts([(802, 872), (836, 872)]), fill=WOOD_DARK, width=sc(12))
    blob(d, 716, 862, 26, FLOUR, n=6)


def robot(d):
    # soft shadow
    d.ellipse(box(322, 856, 702, 916), fill=(150, 96, 60))
    # legs and shoes
    for lx in (452, 540):
        d.rounded_rectangle(box(lx, 788, lx + 34, 856), radius=sc(14), fill=TEAL_DARK)
    d.rounded_rectangle(box(414, 848, 512, 888), radius=sc(20), fill=CORAL, outline=INK, width=sc(4))
    d.rounded_rectangle(box(516, 848, 614, 888), radius=sc(20), fill=CORAL, outline=INK, width=sc(4))
    blob(d, 462, 856, 20, FLOUR, n=5)
    # body: round teal belly with a cream apron
    d.rounded_rectangle(box(372, 548, 652, 812), radius=sc(96), fill=TEAL,
                        outline=TEAL_DARK, width=sc(6))
    d.polygon(pts([(438, 600), (586, 600), (616, 796), (408, 796)]),
              fill=(255, 248, 232), outline=(226, 205, 170), width=sc(3))
    d.line(pts([(438, 600), (586, 600)]), fill=CORAL, width=sc(10))
    heart(d, 512, 712, 30, CORAL)
    blob(d, 452, 660, 30, FLOUR, n=7)
    blob(d, 584, 764, 26, FLOUR, n=6)
    blob(d, 402, 756, 22, FLOUR, n=5)
    # neck and head
    d.rectangle(box(486, 528, 538, 566), fill=TEAL_DARK)
    d.rounded_rectangle(box(330, 262, 694, 548), radius=sc(104), fill=TEAL_LIGHT,
                        outline=TEAL_DARK, width=sc(7))
    # ear dials
    for ex in (306, 682):
        d.ellipse(box(ex, 386, ex + 44, 458), fill=CORAL, outline=INK, width=sc(4))
        d.ellipse(box(ex + 14, 404, ex + 30, 440), fill=GLOW)
    # face screen
    d.rounded_rectangle(box(376, 318, 648, 506), radius=sc(76), fill=FACE)
    # proud eyes looking up toward the loaf, happy arcs under them
    for ex in (452, 552):
        d.ellipse(box(ex - 34, 372, ex + 34, 452), fill=(255, 255, 255))
        d.ellipse(box(ex - 17, 380, ex + 19, 428), fill=(30, 34, 48))
        d.ellipse(box(ex - 6, 386, ex + 10, 402), fill=(255, 255, 255))
    d.arc(box(414, 330, 490, 386), start=200, end=330, fill=GLOW, width=sc(8))
    d.arc(box(534, 322, 610, 378), start=210, end=340, fill=GLOW, width=sc(8))
    # open proud smile with a tiny tongue
    d.pieslice(box(466, 428, 558, 506), start=8, end=172, fill=(120, 52, 52))
    d.pieslice(box(486, 462, 538, 502), start=0, end=180, fill=PINK)
    d.arc(box(466, 428, 558, 506), start=8, end=172, fill=GLOW, width=sc(7))
    # blush and a flour smudge on one cheek
    d.ellipse(box(396, 440, 452, 474), fill=PINK)
    d.ellipse(box(574, 440, 630, 474), fill=PINK)
    blob(d, 606, 420, 24, FLOUR, n=6)
    blob(d, 402, 356, 20, FLOUR, n=5)
    # antenna with a star, poking through the hat
    d.line(pts([(640, 292), (676, 196)]), fill=TEAL_DARK, width=sc(9))
    sparkle(d, 684, 182, 30, (255, 205, 84))
    # tilted chef hat, dusted with flour
    hat = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hat)
    for cx, cy, r in [(430, 252, 74), (512, 218, 88), (594, 252, 74), (512, 268, 80)]:
        hd.ellipse(box(cx - r, cy - r * 0.82, cx + r, cy + r * 0.82),
                   fill=FLOUR + (255,), outline=(214, 200, 182, 255), width=sc(4))
    hd.rounded_rectangle(box(404, 268, 620, 330), radius=sc(26),
                         fill=(255, 250, 238, 255), outline=(214, 200, 182, 255), width=sc(4))
    for _ in range(26):
        x = rng.uniform(420, 610)
        y = rng.uniform(180, 300)
        r = rng.uniform(3, 9)
        hd.ellipse(box(x - r, y - r, x + r, y + r), fill=(238, 226, 204, 255))
    hat = hat.rotate(7, resample=Image.BICUBIC, center=(sc(512), sc(300)))
    return hat


def loaf_and_tray(d):
    # arms reaching forward to the tray (drawn under the tray)
    for sx, ex in [(392, 306), (632, 718)]:
        d.line(pts([(sx, 620), ((sx + ex) // 2, 676), (ex, 664)]),
               fill=TEAL_DARK, width=sc(40), joint="curve")
        d.line(pts([(sx, 620), ((sx + ex) // 2, 676), (ex, 664)]),
               fill=TEAL, width=sc(30), joint="curve")
    # the hilariously lopsided sourdough: one giant bulge, one shy flat end,
    # leaning like it is about to topple off the tray
    loaf = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ld = ImageDraw.Draw(loaf)
    body = [(330, 668), (322, 596), (368, 548), (452, 528), (540, 500),
            (648, 470), (724, 512), (742, 596), (712, 668)]
    ld.polygon(pts(body), fill=CRUST + (255,))
    ld.ellipse(box(520, 442, 756, 676), fill=CRUST + (255,))
    ld.ellipse(box(316, 536, 520, 676), fill=CRUST_LIGHT + (255,))
    ld.ellipse(box(560, 462, 724, 620), fill=CRUST_LIGHT + (255,))
    ld.ellipse(box(612, 486, 706, 566), fill=(244, 196, 120, 255))
    # scored slashes, sliding downhill with the lean
    for x, y, ln in [(392, 586, 64), (492, 548, 76), (606, 512, 84)]:
        ld.polygon(pts([(x, y), (x + ln * 0.5, y - 22), (x + ln, y - 26),
                        (x + ln * 0.5, y - 4)]), fill=(255, 238, 204, 255))
        ld.line(pts([(x + 4, y + 2), (x + ln - 4, y - 22)]),
                fill=CRUST_DARK + (255,), width=sc(4))
    # a crack with a little dough ear escaping on the big side
    ld.arc(box(646, 500, 742, 606), start=300, end=110, fill=CRUST_DARK + (255,), width=sc(7))
    ld.polygon(pts([(700, 512), (756, 478), (738, 540)]), fill=(255, 238, 204, 255),
               outline=CRUST_DARK + (255,), width=sc(4))
    for _ in range(40):
        x = rng.uniform(350, 720)
        y = rng.uniform(500, 650)
        r = rng.uniform(2, 6)
        ld.ellipse(box(x - r, y - r, x + r, y + r), fill=FLOUR + (220,))
    loaf = loaf.rotate(-6, resample=Image.BICUBIC, center=(sc(530), sc(640)))
    # tray
    d.rounded_rectangle(box(288, 662, 752, 694), radius=sc(16),
                        fill=(150, 160, 172), outline=INK, width=sc(4))
    d.rounded_rectangle(box(288, 662, 752, 676), radius=sc(7), fill=(205, 214, 224))
    # oven mitts gripping the tray ends, floury
    for mx in (292, 704):
        d.ellipse(box(mx - 34, 630, mx + 40, 706), fill=CORAL, outline=INK, width=sc(4))
        d.ellipse(box(mx - 8, 616, mx + 30, 656), fill=CORAL, outline=INK, width=sc(4))
        blob(d, mx, 664, 20, FLOUR, n=5)
    return loaf


def finishing(d, img):
    # steam curls rising off both ends of the loaf, clear of the face
    for x, y, r in [(356, 492, 18), (742, 452, 20), (700, 372, 15)]:
        d.arc(box(x - r, y - r * 1.7, x + r, y + r * 1.7), start=290, end=150,
              fill=(255, 255, 255), width=sc(9))
    heart(d, 318, 420, 16, PINK)
    heart(d, 766, 372, 15, PINK)
    sparkle(d, 330, 452, 20, (255, 205, 84))
    sparkle(d, 756, 560, 17, (255, 205, 84))
    sparkle(d, 286, 600, 14, (255, 205, 84))
    # airborne flour dust
    for _ in range(90):
        x = rng.uniform(60, 964)
        y = rng.uniform(120, 830)
        r = rng.uniform(2, 6)
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=(255, 255, 255))
    # speech bubble: the proud presentation
    d.rounded_rectangle(box(716, 96, 968, 196), radius=sc(42), fill=(255, 255, 255),
                        outline=INK, width=sc(5))
    d.polygon(pts([(752, 188), (712, 246), (806, 196)]), fill=(255, 255, 255),
              outline=INK, width=sc(5))
    d.line(pts([(758, 192), (800, 198)]), fill=(255, 255, 255), width=sc(10))
    d.text((sc(842), sc(148)), "TA-DA!", font=font(58), fill=CORAL, anchor="mm")
    # floury footprints trailing to the counter edge
    for x, y, a in [(420, 932, -18), (512, 962, 14), (604, 934, -12)]:
        fp = Image.new("RGBA", (sc(90), sc(90)), (0, 0, 0, 0))
        fd = ImageDraw.Draw(fp)
        fd.ellipse(box(28, 12, 62, 62), fill=FLOUR + (235,))
        fd.ellipse(box(32, 66, 58, 84), fill=FLOUR + (235,))
        fp = fp.rotate(a, resample=Image.BICUBIC)
        img.paste(fp, (sc(x - 45), sc(y - 45)), fp)


def main():
    img = Image.new("RGB", (W, W), CREAM)
    d = ImageDraw.Draw(img)
    background(d)
    props(d)
    hat = robot(d)
    loaf = loaf_and_tray(d)
    img.paste(loaf, (0, 0), loaf)
    d = ImageDraw.Draw(img)
    # redraw tray front edge over the loaf base, then the hat over the head
    d.rounded_rectangle(box(288, 666, 752, 694), radius=sc(14),
                        fill=(150, 160, 172), outline=INK, width=sc(4))
    for mx in (292, 704):
        d.ellipse(box(mx - 34, 640, mx + 40, 712), fill=CORAL, outline=INK, width=sc(4))
        blob(d, mx, 672, 18, FLOUR, n=5)
    img.paste(hat, (0, 0), hat)
    d = ImageDraw.Draw(img)
    finishing(d, img)
    out_img = img.resize((1024, 1024), Image.LANCZOS)
    out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(
        os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    out_img.save(path, "PNG", optimize=True)
    print(f"wrote {path} {out_img.size[0]}x{out_img.size[1]} "
          f"{os.path.getsize(path)} bytes")


if __name__ == "__main__":
    main()
