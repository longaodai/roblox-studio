"""Adds the title and the hook to the two thumbnail backgrounds.
usage: python projects/jp/word-budget/thumb_text.py   (run from the studio folder; reads/writes in out/jp/2026-12-11-tap04-word-budget/)"""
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


im = Image.open("out/jp/2026-12-11-tap04-word-budget/wb_thumb_tall_bg.png").convert("RGBA")
outlined(im, (540, 70), "一日千文字しか", 128, WHITE, NAVY, 14, anchor="ma")
outlined(im, (540, 240), "話せない世界", 128, WHITE, NAVY, 14, anchor="ma")
fe = ImageFont.truetype(EMOJI, 120); ImageDraw.Draw(im).text((540, 480), "🤐", font=fe, embedded_color=True, anchor="mm")
outlined(im, (540, 1860), "ぼくの残り、530万文字", 92, YELLOW, RED, 12, anchor="ms")
im.convert("RGB").save("out/jp/2026-12-11-tap04-word-budget/word-budget_thumb_tall.png", quality=95)
print("ok")
