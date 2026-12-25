#!/usr/bin/env python3
"""Generate /og.png for AFK Toys and Games share card (1200x630).

Identity only — evergreen pine field, dice-pip stripes, wordmark, hours, phone.
No builder names, no preview or claim markers (Ramon ruling 2026-11-12, UID 3034).
Phone is parsed from public/index.html (never hand-typed).
"""
import re
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent
HTML = (ROOT / "public" / "index.html").read_text()
OUT = ROOT / "public" / "og.png"

W, H = 1200, 630
PINE = (28, 58, 46)       # evergreen field
PINE_DK = (19, 42, 32)
EMBER = (200, 80, 46)     # rust red
AMBER = (227, 168, 87)    # amber hairlines
CREAM = (248, 243, 231)
MUTE = (185, 176, 152)

m = re.search(r'\+1[-\s]?(\d{3})[-\s]?(\d{3})[-\s]?(\d{4})', HTML)
phone = "(%s) %s-%s" % m.groups() if m else ""

CANDIDATES = [
    ("/System/Library/Fonts/Supplemental/Avenir Next.ttc", 0),
    ("/System/Library/Fonts/Supplemental/Avenir Next.ttc", 1),
    ("/System/Library/Fonts/Supplemental/Helvetica.dvi.ttc", 0),
    ("/System/Library/Fonts/Supplemental/Georgia.ttf", 0),
    ("/System/Library/Fonts/Supplemental/Georgia Bold.ttf", 0),
]

def font(sz, bold=False):
    for path, idx in CANDIDATES:
        try:
            f = ImageFont.truetype(path, sz, index=idx)
            if bold and "Bold" not in path and path.endswith(".ttf"):
                continue
            return f
        except OSError:
            continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), PINE)
d = ImageDraw.Draw(img)

# top + bottom dice-pip stripes
def stripes(y):
    x = 0
    while x < W:
        d.rounded_rectangle((x, y, x + 34, y + 10), radius=5, fill=EMBER if (x // 34) % 2 else AMBER)
        x += 46
    # scattered cream pips
    for i, px in enumerate(range(30, W, 190)):
        d.ellipse((px, y + 18 + (i % 2) * 8, px + 8, y + 26 + (i % 2) * 8), fill=CREAM)

stripes(30)
stripes(H - 52)

d.text((70, 92), "TOYS  ·  BOARD GAMES  ·  TABLETOP  ·  BATTLE ROOM",
       font=font(24), fill=AMBER)
d.text((66, 150), "AFK TOYS AND GAMES", font=font(88), fill=CREAM)
d.text((70, 268), "All For Kids — 918 Idaho Ave, Libby, Montana",
       font=font(38), fill=EMBER)
d.text((70, 340), "Board games, puzzles, tabletop gaming, Hot Wheels, RC, crafts, STEM.",
       font=font(26), fill=MUTE)
d.text((70, 380), "Open seven days a week.", font=font(26), fill=MUTE)

if phone:
    d.rectangle((70, 462, 74, 534), fill=AMBER)
    d.text((96, 460), "Mon–Sat 10–6  ·  Sun 11–5  ·  Call " + phone,
           font=font(32), fill=CREAM)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, img.size, "phone:", phone or "NONE FOUND")
