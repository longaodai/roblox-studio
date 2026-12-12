"""Adds the title and the hook to the two thumbnail backgrounds.
usage: python projects/jp/steam-mood/thumb_text.py   (run from the studio folder; reads out/jp/2026-12-08-tap01-steam-mood/thumb_*_bg.png, writes out/jp/2026-12-08-tap01-steam-mood/thumb_*.png)"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BOLD = "C:/Windows/Fonts/YuGothB.ttc"
EMOJI = "C:/Windows/Fonts/seguiemj.ttf"

def outlined(im, xy, s, size, fill, stroke, sw, anchor="la", font=BOLD, emoji=None):
    """bold text with a thick outline and a soft shadow; `emoji` is drawn in colour right after the text"""
    f = ImageFont.truetype(font, size)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.text((xy[0] + size * 0.06, xy[1] + size * 0.08), s, font=f, fill=(0, 0, 0, 170), stroke_width=sw, stroke_fill=(0, 0, 0, 170), anchor=anchor)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(size * 0.06)))
    d = ImageDraw.Draw(im)
    d.text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor=anchor)
    box = d.textbbox(xy, s, font=f, stroke_width=sw, anchor=anchor)
    if emoji:
        fe = ImageFont.truetype(EMOJI, int(size * 0.8))
        ImageDraw.Draw(im).text((box[2] + size * 0.05, (box[1] + box[3]) / 2), emoji, font=fe, embedded_color=True, anchor="lm")
    return box

WHITE, YELLOW, NAVY, RED = (255, 255, 255, 255), (255, 214, 64, 255), (20, 40, 90, 255), (210, 40, 40, 255)

# 16:9 (1280 x 720): title across the top, the hook bottom-left, a name tag on Yuki
im = Image.open("out/jp/2026-12-08-tap01-steam-mood/thumb_wide_bg.png").convert("RGBA")
outlined(im, (640, 28), "気持ちが湯気になる世界", 92, WHITE, NAVY, 10, anchor="ma", emoji="♨️")
outlined(im, (40, 690), "ぼくだけ出ない…？", 80, YELLOW, RED, 9, anchor="ls")
outlined(im, (640, 268), "ユキ", 40, WHITE, (40, 120, 200, 255), 6, anchor="ms")
im.convert("RGB").save("out/jp/2026-12-08-tap01-steam-mood/thumb_wide.png", quality=95)

# 9:16 (1080 x 1920): the title in two big lines at the top, the hook under it, the characters below
im = Image.open("out/jp/2026-12-08-tap01-steam-mood/thumb_tall_bg.png").convert("RGBA")
outlined(im, (540, 150), "気持ちが", 150, WHITE, NAVY, 14, anchor="ma")
outlined(im, (540, 330), "湯気になる世界", 140, WHITE, NAVY, 14, anchor="ma")
fe = ImageFont.truetype(EMOJI, 130); ImageDraw.Draw(im).text((540, 610), "♨️", font=fe, embedded_color=True, anchor="mm")
outlined(im, (540, 760), "ぼくだけ出ない…？", 110, YELLOW, RED, 12, anchor="ma")
outlined(im, (540, 880), "ユキ", 56, WHITE, (40, 120, 200, 255), 8, anchor="ms")
im.convert("RGB").save("out/jp/2026-12-08-tap01-steam-mood/thumb_tall.png", quality=95)
print("wrote out/jp/2026-12-08-tap01-steam-mood/thumb_wide.png and out/jp/2026-12-08-tap01-steam-mood/thumb_tall.png")
