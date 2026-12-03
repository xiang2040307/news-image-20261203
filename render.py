#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news infographic (1024x1024 PNG).

Fresh design for this day only: six verified stories of Thursday
3 December 2026 plus an "Also today" strip. Sources checked against
OneTurn / SCMP / Business Standard / Qatar Tribune briefs of 3 Dec 2026.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (12, 26, 51)
CARD = (255, 255, 255)
INK = (15, 23, 42)
GREY = (88, 98, 116)
GOLD = (214, 178, 58)
STRIP = (23, 43, 77)

FD = "/usr/share/fonts/truetype/dejavu/"


def f(name, size):
    return ImageFont.truetype(FD + name, size)


F_TITLE = f("DejaVuSans-Bold.ttf", 62)
F_DATE = f("DejaVuSans-Bold.ttf", 33)
F_SIDE = f("DejaVuSans-Bold.ttf", 22)
F_TAG = f("DejaVuSans-Bold.ttf", 20)
F_HEAD = f("DejaVuSans-Bold.ttf", 26)
F_BODY = f("DejaVuSans.ttf", 20)
F_FOOT = f("DejaVuSans.ttf", 19)

STORIES = [
    ("UKRAINE", (24, 80, 146),
     "Strikes kill 25; embassy hit",
     "Russian strikes kill at least 25 across Ukraine and damage the "
     "German embassy in Kyiv."),
    ("BUSINESS", (120, 72, 20),
     "Buffett dies at 96",
     "Warren Buffett, the 'Oracle of Omaha' who built Berkshire "
     "Hathaway, dies aged 96."),
    ("USA", (146, 32, 32),
     "Senate passes Epstein files bill",
     "The Senate unanimously passes a bill forcing the release of more "
     "Epstein files; it now heads to Trump's desk."),
    ("CHINA", (150, 96, 10),
     "Kim meets Xi in Beijing",
     "North Korea's Kim Jong Un holds talks with Xi Jinping on his "
     "first state visit to China."),
    ("TECH", (28, 112, 92),
     "Nvidia chief grilled on China chips",
     "Jensen Huang faces Congress over AI chips reaching China after "
     "hours of closed testimony."),
    ("HEALTH", (96, 58, 140),
     "Congo Ebola vaccine trial",
     "Doctors in Congo begin testing a vaccine against an Ebola strain "
     "that has killed more than 6,000 people."),
]

ALSO = ("Also today:  Nepal flood toll nearly doubles to 5,366  \u00b7  "
        "November 2.05\u00b0C above pre-industrial, first past 2\u00b0C  \u00b7  "
        "El Salvador mass trial of 500+ suspects  \u00b7  "
        "Houthi debris injures four in Riyadh  \u00b7  "
        "Record storm floods California")

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.text((36, 24), "WORLD NEWS", font=F_TITLE, fill=(255, 255, 255))
d.text((36, 98), "THURSDAY  \u00b7  3 DECEMBER 2026", font=F_DATE, fill=GOLD)
d.text((W - 36, 42), "ONE DAY", font=F_SIDE, fill=(255, 255, 255), anchor="ra")
d.text((W - 36, 74), "IN THE WORLD", font=F_SIDE, fill=(255, 255, 255), anchor="ra")
d.text((W - 36, 106), "6 STORIES", font=F_SIDE, fill=GOLD, anchor="ra")
d.rectangle([0, 146, W, 152], fill=GOLD)

# ---- story cards: 2 columns x 3 rows ----
GX, GY = 28, 174
CW, CH, GAP = 474, 210, 18
for i, (tag, colour, head, body) in enumerate(STORIES):
    x = GX + (i % 2) * (CW + GAP)
    y = GY + (i // 2) * (CH + GAP)
    d.rounded_rectangle([x, y, x + CW, y + CH], radius=14, fill=CARD)
    d.rectangle([x, y, x + 10, y + CH], fill=colour)
    d.text((x + 28, y + 15), tag, font=F_TAG, fill=colour)
    ty = y + 45
    for ln in textwrap.wrap(head, width=25)[:2]:
        d.text((x + 28, ty), ln, font=F_HEAD, fill=INK)
        ty += 33
    by = ty + 8
    for ln in textwrap.wrap(body, width=37)[:3]:
        d.text((x + 28, by), ln, font=F_BODY, fill=GREY)
        by += 26

# ---- also today strip ----
ay = GY + 3 * CH + 2 * GAP + 14
d.rounded_rectangle([GX, ay, W - GX, ay + 118], radius=12, fill=STRIP)
d.text((GX + 24, ay + 12), "ALSO TODAY", font=F_TAG, fill=GOLD)
by = ay + 42
for ln in textwrap.wrap(ALSO, width=84)[:3]:
    d.text((GX + 24, by), ln, font=F_FOOT, fill=(226, 232, 240))
    by += 24

# ---- footer ----
d.text((36, H - 34), "make.fun  \u00b7  One image, one day of world news.",
       font=F_FOOT, fill=(148, 163, 184))
d.text((W - 36, H - 34), "3 DEC 2026", font=F_FOOT,
       fill=(148, 163, 184), anchor="ra")

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
