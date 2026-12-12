"""Adds the channel title to the Đậu Hũ Đây banner background, inside YouTube's safe area (the middle 1546 x 423 of 2560 x 1440).
usage: python projects/vn/channel-art/add_text.py out/vn/_channel-art/channel_banner_bg.png out/vn/_channel-art/channel_banner.png
Font: Segoe UI Black (Windows), as on the VN thumbnails. Text on the left of the safe area; the cast stands on the right."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "C:/Windows/Fonts/seguibl.ttf"   # Segoe UI Black, the VN thumbnails font (has every Vietnamese mark)
src, out = sys.argv[1:3]
im = Image.open(src).convert("RGBA")
W, H = im.size
SX0, SY0 = (W - 1546) // 2, (H - 423) // 2
INK = (20, 40, 36, 255)            # dark green-black, the jacket colour
MINT = (62, 204, 150, 255)         # the jacket's mint sleeves

def text(layer, xy, s, size, fill, stroke, sw):
    f = ImageFont.truetype(FONT, size)
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0] + 8, xy[1] + 10), s, font=f, fill=(0, 0, 0, 140), stroke_width=sw, stroke_fill=(0, 0, 0, 140))
    layer.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(layer)
    d.text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
    return d.textbbox(xy, s, font=f, stroke_width=sw)

layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
x = SX0 + 30
b = text(layer, (x, SY0 + 50), "Đậu Hũ Đây", 118, (255, 255, 255, 255), INK, 12)
f2 = ImageFont.truetype(FONT, 44)
d = ImageDraw.Draw(layer)
for i, sub in enumerate(["Chuyện Roblox kì ảo"]):   # no posting times (owner, 2026-12-12: times change with the audience)
    tb = d.textbbox((0, 0), sub, font=f2)
    rw, rh = tb[2] - tb[0] + 64, 74
    ry = b[3] + 14 + i * (rh + 10)
    fill, ink = ((255, 210, 74, 255), INK) if i == 0 else (MINT, INK)
    d.rounded_rectangle((x + 6, ry, x + 6 + rw, ry + rh), radius=rh // 2, fill=fill, outline=INK, width=6)
    d.text((x + 6 + 28, ry + (rh - (tb[3] - tb[1])) // 2 - tb[1]), sub, font=f2, fill=ink)
im.alpha_composite(layer)
im.convert("RGB").save(out, quality=95)
print(f"wrote {out} ({W}x{H}); title box {b}, last ribbon bottom {ry + rh}; safe area x {SX0}-{SX0 + 1546}, y {SY0}-{SY0 + 423}")
