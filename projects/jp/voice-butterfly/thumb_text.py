"""Adds the title and the hook to the thumbnail background.
usage: python projects/jp/voice-butterfly/thumb_text.py   (run from the studio folder; reads/writes in out/jp/2026-12-11-tap07-voice-butterfly/)"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BOLD = "C:/Windows/Fonts/YuGothB.ttc"
EMOJI = "C:/Windows/Fonts/seguiemj.ttf"
OUT = "out/jp/2026-12-11-tap07-voice-butterfly/"

def outlined(im, xy, s, size, fill, stroke, sw, anchor="la"):
    f = ImageFont.truetype(BOLD, size)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.text((xy[0] + size * 0.06, xy[1] + size * 0.08), s, font=f, fill=(0, 0, 0, 170), stroke_width=sw, stroke_fill=(0, 0, 0, 170), anchor=anchor)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(size * 0.06)))
    ImageDraw.Draw(im).text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor=anchor)

WHITE, YELLOW, NAVY, BLUE = (255, 255, 255, 255), (255, 214, 64, 255), (20, 30, 80, 255), (30, 90, 200, 255)
im = Image.open(OUT + "vb_thumb_tall_bg.png").convert("RGBA")
outlined(im, (540, 70), "声が蝶に", 150, WHITE, NAVY, 15, anchor="ma")
outlined(im, (540, 250), "なる世界", 150, WHITE, NAVY, 15, anchor="ma")
fe = ImageFont.truetype(EMOJI, 120); ImageDraw.Draw(im).text((540, 500), "🦋", font=fe, embedded_color=True, anchor="mm")
outlined(im, (540, 1860), "ぼくの声だけ、すり抜けた。", 74, YELLOW, BLUE, 12, anchor="ms")
im.convert("RGB").save(OUT + "voice-butterfly_thumb_tall.png", quality=95)
print("ok")
