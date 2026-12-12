"""Cuts the Facebook page cover (1640 x 856) out of the finished YouTube banner (2560 x 1440).
usage: python projects/vn/channel-art/fb_cover.py out/vn/_channel-art/channel_banner.png out/vn/_channel-art/fb_cover.jpg
Facebook shows the cover at about 2.63:1 on computers (top and bottom cut) and 16:9 on phones (sides cut); what both show
is the middle ~1522 x 624 of the 1640 x 856 image. The banner's safe area (1546 x 423 at its centre) lands inside it."""
import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1:3]
im = Image.open(src).convert("RGB")
W, H = im.size
cw = 1700; ch = round(cw * 856 / 1640)
box = ((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)
cov = im.crop(box).resize((1640, 856), Image.LANCZOS)
cov.save(out, quality=92)
k = 1640 / cw; sw, sh = 1546 * k, 423 * k
print(f"wrote {out}; banner safe area in cover = {sw:.0f} x {sh:.0f} (must fit 1522 x 624)")
# preview with both crops drawn
p = cov.copy(); d = ImageDraw.Draw(p)
d.rectangle((0, (856 - 624) // 2, 1639, (856 + 624) // 2), outline=(255, 0, 0), width=4)       # computer view
d.rectangle(((1640 - 1522) // 2, 0, (1640 + 1522) // 2, 855), outline=(0, 120, 255), width=4)  # phone view
p.save(out.replace(".jpg", "_crops.jpg"), quality=85)
