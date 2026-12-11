#!/usr/bin/env python3
# og.png 1200x630 for Reham's Cake Gallery (t_5d1f9595) — warm bakery card, Georgia type.
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
img = Image.new("RGB", (W, H), "#faf5ec")
d = ImageDraw.Draw(img)

# soft two-band background
d.rectangle([0, 0, W, 210], fill="#f3ead9")
d.rectangle([0, H - 16, W, H], fill="#c08a2d")

FB = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
FR = "/System/Library/Fonts/Supplemental/Georgia.ttf"
f_title = ImageFont.truetype(FB, 78)
f_sub = ImageFont.truetype(FR, 36)
f_small = ImageFont.truetype(FR, 27)

def center(text, font, y, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)

center("Reham\u2019s Cake Gallery", f_title, 190, "#33211b")
center("Egyptian & Mediterranean sweets, baked from scratch", f_sub, 300, "#5c4437")
center("Baklava  \u00b7  Cakes  \u00b7  Cookies  \u00b7  Kunafa", f_sub, 356, "#77855a")
center("Alderwood Mall  \u00b7  Lynnwood, WA  \u00b7  opening soon", f_small, 430, "#b4536b")

# baklava diamond motif, left and right
def diamond(cx, cy, s, fill, stroke):
    d.polygon([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)], fill=fill, outline=stroke, width=3)

diamond(120, 320, 52, "#d9a441", "#8a5a1d")
diamond(1080, 320, 52, "#d9a441", "#8a5a1d")
d.ellipse([108, 308, 132, 332], fill="#77855a")
d.ellipse([1068, 308, 1092, 332], fill="#77855a")

img.save("/Users/rleon/.hermes/projects/websites/sites/rehams-cake-gallery/public/og.png")
print("og.png written", img.size)
