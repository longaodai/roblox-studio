"""Adds the channel title to the banner background, inside YouTube's safe area (the middle 1546 x 423 of 2560 x 1440).
usage: python projects/jp/channel-art/add_text.py out/jp/_channel-art/channel_banner_bg.png out/jp/_channel-art/channel_banner.png
Font: the system's Yu Gothic Bold (Windows). The text sits in the left part of the safe area; the cast is on the right."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

src, out = sys.argv[1:3]
im = Image.open(src).convert("RGBA")
W, H = im.size
SX0, SY0 = (W - 1546) // 2, (H - 423) // 2           # safe area top-left
FONT = "C:/Windows/Fonts/YuGothB.ttc"

def text(layer, xy, s, size, fill, stroke, sw, shadow=True):
    f = ImageFont.truetype(FONT, size)
    d = ImageDraw.Draw(layer)
    if shadow:   # a soft drop shadow so the white title reads on the bright sky
        sh = Image.new("RGBA", layer.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + 8, xy[1] + 10), s, font=f, fill=(0, 0, 0, 150), stroke_width=sw, stroke_fill=(0, 0, 0, 150))
        layer.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d.text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
    return d.textbbox(xy, s, font=f, stroke_width=sw)

layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
x = SX0 + 20
b = text(layer, (x, SY0 + 70), "ユキくんの物語", 118, (255, 255, 255, 255), (26, 70, 130, 255), 12)
# the subtitle on a rounded ribbon
f2 = ImageFont.truetype(FONT, 46)
sub = "ふしぎな世界のショートストーリー"
d = ImageDraw.Draw(layer)
tb = d.textbbox((0, 0), sub, font=f2)
rw, rh = tb[2] - tb[0] + 70, tb[3] - tb[1] + 40
ry = b[3] + 22
d.rounded_rectangle((x + 6, ry, x + 6 + rw, ry + rh), radius=rh // 2, fill=(255, 200, 60, 255), outline=(26, 70, 130, 255), width=6)
d.text((x + 6 + 35, ry + 20 - tb[1]), sub, font=f2, fill=(26, 50, 90, 255))
im.alpha_composite(layer)
im.convert("RGB").save(out, quality=95)
print(f"wrote {out} ({W}x{H}); title box {b}, safe area x {SX0}-{SX0 + 1546}, y {SY0}-{SY0 + 423}")
