"""Writes story.json for 'Thư viện sách bay' (Ngày kì lạ 20, Đậu Hũ Đây).
usage: python projects/vn/flying-books/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (154 phrases, 110 s).
New engine pieces: vfx books (src/engine/vfx/wonder.ts), accessory beak (the owl)."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
LIB_L = {"lights": {"hemi": {"sky": "#f0dcc0", "ground": "#7a5a40", "intensity": 1.5}, "key": {"color": "#ffd9a0", "intensity": 2.4, "from": [0.4, 0.8, 0.5], "shadow": True}},
         "post": {**NIGHT_POST, "bloom": {"strength": 0.3, "radius": 0.7, "threshold": 0.9}}}
LIBN_L = {"lights": {"hemi": {"sky": "#7a80c8", "ground": "#2a2030", "intensity": 1.1}, "key": {"color": "#c8b0ff", "intensity": 1.6, "from": [0.4, 0.8, 0.5], "shadow": True}},
          "post": {**NIGHT_POST, "bloom": {"strength": 0.45, "radius": 0.8, "threshold": 0.85}}}
PAGE_SKY = {"top": "#1a1030", "horizon": "#5a3a7a", "gradientHeight": 0.5, "haze": "#6a4a8a", "hazeHeight": 0.08, "cloudLight": "#8a6aa8", "cloudDark": "#2a1a40", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 3}
INSIDE_L = {"sky": PAGE_SKY, "post": {**NIGHT_POST, "bloom": {"strength": 0.5, "radius": 0.8, "threshold": 0.82}}, "fog": {"color": "#4a3a6a", "density": 0.008},
            "lights": {"hemi": {"sky": "#d8c8ff", "ground": "#8a7a60", "intensity": 1.4}, "key": {"color": "#ffe8b0", "intensity": 2.0, "from": [0.3, 0.7, 0.6], "shadow": True}}}
NSKY = {"top": "#0a1030", "horizon": "#2a3466", "gradientHeight": 0.55, "haze": "#2a3666", "hazeHeight": 0.05, "cloudLight": "#3a4a80", "cloudDark": "#0a0f2a", "cloudCover": 0.2, "cloudScale": 1.3, "cloudSeed": 7}
TOWNN_L = {"sky": NSKY, "post": NIGHT_POST, "fog": {"color": "#1a2244", "density": 0.008},
           "lights": {"hemi": {"sky": "#8a96d0", "ground": "#2a2a3a", "intensity": 1.3}, "key": {"color": "#dce6ff", "intensity": 2.2, "from": [-0.3, 0.7, 0.6], "shadow": True}}}
SCENES.update({
    "lib":    dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=LIB_L, shadow={"focus": [0, 3, -4], "extent": 26}),
    "libn":   dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=LIBN_L, shadow={"focus": [0, 3, -4], "extent": 26}),
    "island": dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={**DAY, "fog": {"color": "#cfdcf2", "density": 0.0005}}, shadow={"focus": [0, 0, -600], "extent": 700}),
    "islandn": dict(set="aerialKingdoms", look="NIGHT_EMBER", lookOverrides={**TOWNN_L, "fog": {"color": "#1a2244", "density": 0.0009}}, shadow={"focus": [0, 30, -20], "extent": 90}),
    "townd":  dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [0, 0, -8], "extent": 44}),
    "townn":  dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.7}}, look="NIGHT_EMBER", lookOverrides=TOWNN_L, shadow={"focus": [0, 0, -8], "extent": 44}),
    "inside": dict(set="nightField", setParams={"houses": {"count": 0}, "ground": {"dark": "#d8ccb0", "light": "#f4ecd8"}}, look="NIGHT_EMBER", lookOverrides=INSIDE_L, shadow={"focus": [0, 0, -8], "extent": 50}),
})
BOOKCOLS = ["#c8382c", "#2f6fd8", "#2f8f5a", "#e2a83c", "#7a3aa8", "#d85a8a", "#3a3a4a", "#e07a3a"]
def SHELF(x0=-12, x1=12, z=-9.6, rows=5, h=9.5):
    it = [dict(shape="box", pos=[(x0 + x1) / 2, h / 2, z - 0.4], size=[x1 - x0, h, 0.4], color="#5a3a24")]
    for r in range(rows + 1): it.append(dict(shape="box", pos=[(x0 + x1) / 2, 0.2 + r * (h - 0.4) / rows, z], size=[x1 - x0, 0.25, 1.4], color="#6a4428"))
    k = 0
    for r in range(rows):
        y0 = 0.35 + r * (h - 0.4) / rows; x = x0 + 0.3
        while x < x1 - 0.6:
            w = 0.35 + (k * 37 % 5) * 0.08; hh = 1.0 + (k * 13 % 4) * 0.12
            if (k * 7) % 11 != 0: it.append(dict(shape="box", pos=[x + w / 2, y0 + hh / 2, z], size=[w, hh, 1.0], color=BOOKCOLS[k % len(BOOKCOLS)]))
            x += w + 0.04; k += 1
    return it
LIB_DRESS = SHELF() + [dict(shape="box", pos=[x, 3.5, -9.0 + 0 * x], size=[0.6, 7, 0.6], color="#4a2e1c") for x in (-12, 12)] + \
    [dict(shape="box", pos=[-8, 0.05, -1], size=[10, 0.06, 7], color="#8a2a2a")]
PEDESTAL = [dict(shape="cyl", pos=[0, 1.0, -6], size=[1.6, 2.0], color="#4a2e1c"), dict(shape="box", pos=[0, 2.1, -6], size=[3.6, 0.3, 2.6], color="#6a4428")]
def BIGBOOK(x=0, y=2.3, z=-6, s=1.0, open_=False, glow=0.0):
    """the Book of Names: dark red leather, gold corners and a gold title band; open_ = covers lying flat, pages up."""
    W, H, T = 1.6 * s, 2.2 * s, 0.5 * s
    gold = dict(color="#e2b13c", glow=0.4 + glow)
    if not open_:
        return [dict(shape="box", pos=[x, y + T / 2, z], size=[W * 1.02, T, H], color="#7a1a22", glow=glow * 0.2), dict(shape="box", pos=[x - W * 0.02, y + T / 2, z], size=[W * 0.98, T * 0.8, H * 0.97], color="#f4ecd8"),
                dict(shape="box", pos=[x, y + T + 0.01, z - H * 0.25], size=[W * 0.7, 0.03, H * 0.12], **gold)] + \
               [dict(shape="box", pos=[x + sx * W * 0.45, y + T + 0.02, z + sz * H * 0.45], size=[W * 0.14, 0.03, H * 0.1], **gold) for sx in (-1, 1) for sz in (-1, 1)]
    return [dict(shape="box", pos=[x + sx * W / 2, y + 0.05, z], size=[W, 0.1, H], color="#7a1a22") for sx in (-1, 1)] + \
           [dict(shape="box", pos=[x + sx * W * 0.48, y + 0.18 + 0.06 * s, z], size=[W * 0.94, 0.2 * s, H * 0.95], color="#f4ecd8", glow=0.3 + glow, rotZ=-sx * 4) for sx in (-1, 1)]
LOCKS = lambda x=0, y=2.3, z=-6: [dict(shape="box", pos=[x + dx, y + 0.35, z + 1.15], size=[0.36, 0.42, 0.2], color="#c8a040", glow=0.3) for dx in (-0.5, 0, 0.5)] + \
                                 [dict(shape="cyl", pos=[x + dx, y + 0.65, z + 1.15], size=[0.11, 0.28], color="#8a8a90") for dx in (-0.5, 0, 0.5)]
DRESS.update({"lib": LIB_DRESS, "libn": LIB_DRESS})
def SIGNS(glow=0.4):  # shop signs and door plaques on the street (the names fly off them)
    return [dict(shape="box", pos=[-6.4, 5.2, -12], size=[0.2, 1.2, 4], color="#e2b13c", glow=glow), dict(shape="box", pos=[6.4, 5.0, -16], size=[0.2, 1.1, 3.6], color="#d85a8a", glow=glow),
            dict(shape="box", pos=[-6.4, 2.8, -20], size=[0.15, 0.6, 1.2], color="#f4ecd8", glow=glow), dict(shape="box", pos=[6.4, 2.8, -9], size=[0.15, 0.6, 1.2], color="#f4ecd8", glow=glow)]
LETTERS = lambda c, mode="drift", **kw: {"type": "orbs", "mode": mode, "centre": list(c), "count": kw.pop("count", 40), "colors": ["#fff2c0", "#ffd060", "#ffffff"], "size": [0.12, 0.28], "glow": 1.0, "twinkle": 0.5, **kw}
BOOKS = lambda **kw: {"type": "books", **kw}
ISLE = [0, 40, -300]   # the library island (aerial set)

# ---------------------------------------------------------------- people
D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **kw)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, **kw})
OWL = lambda x, z, yaw=0, face="neutralTalk", **kw: A("owl", x, z, yaw, face, **{"scale": 0.85, **kw})
TOWNCROWD = lambda seed=1, mood="calm", n=12, area=(-6, -34, 6, -14), **kw: [crowd(list(area), n, "water", 0, 0.0, seed, mood=mood, variety=24, **kw)]

# ================================================================ 1. the law (lines 1-3)
S("law", 0, "lib", [D(0, -1, 0, "hollowShock", talk=False, look=[0, 0.08])], cam([0, 6, -4], [2, 3.2, 9], push=0.12, rise=1),
  vfx=[BOOKS(mode="school", centre=[0, 7, -4], radius=[8, 4], height=4, count=26, seed=1), LETTERS((0, 7, -5), count=20, box=[20, 6, 8])], sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}, whoosh(10)])
S("lands", 2, "lib", [A("baker", 0, -2, 10, "dotSmile", talk=False, look=[0.04, 0], faces=[(6, "bigHappy")])], cam([0, 4.6, -2], [2.6, 5.2, 6.4], push=0.12),
  vfx=[BOOKS(mode="land", centre=[-8, 8, -4], to=[0, 3.7 * 1.0 + 1.0, -2], f0=0, f1=rel(7, 2), count=1, size=[1.0, 1.0], seed=4), BOOKS(mode="school", centre=[0, 8, -5], radius=[7, 3], count=10, seed=2)],
  sfx=[whoosh(0), {"type": "pop_soft_in", "at": rel(7, 2)}])
S("sad_lost", 8, "townd", [A("baker", -1.6, -3, 20, "worried", talk=False, faces=[(9, "laugh")]), A("me", 1.8, -3.4, -20, "nervous", talk=False, faces=[(11, "bigHappy")])],
  med(0, -3.2, side=1.0, dist=10, h=5.0, ty=4.4, push=0.15),
  vfx=[BOOKS(mode="land", centre=[-10, 9, -6], to=[-1.6, 4.7, -3], f0=0, f1=rel(9, 8) + 10, count=1, colors=["#e2a83c"], seed=5),
       BOOKS(mode="land", centre=[10, 9, -6], to=[1.8, 4.7, -3.4], f0=rel(10, 8), f1=rel(11, 8) + 10, count=1, colors=["#2f6fd8"], seed=6)],
  crowds=TOWNCROWD(1, n=8), sfx=[pop(rel(9, 8)), pop(rel(11, 8))])

# ================================================================ 2. no book for me (lines 4-6)
S("name", 12, "lib", [D(0, -1, 0, "neutralTalk", faces=[(14, "deadpan")])], close(0, -1, ty=4.6),
  vfx=[BOOKS(mode="stream", centre=[0, 6, -3], yaw=90, box=[30, 3, 6], count=12, seed=3)], sfx=[pop()])
S("tree", 17, "lib", [D(0, -1, 0, "deadpan", clips=[HELD("armsUp")], talk=False, faces=[(22, "blank")])], cam([0, 4.6, -1], [2, 5.4, 10], push=0.15),
  vfx=[BOOKS(mode="school", centre=[0, 5, -1], radius=[4.6, 3.2], height=3, count=18, seed=7)], sfx=[{"type": "clock_tick", "at": 0, "dur": 1.4, "gain": -12}, whoosh(rel(22, 17))])
S("peacock", 24, "lib", [BIN(-2, -2, 30, "smug", clips=[WALK()], path=[{"f": 0, "pos": [-5, -3]}, {"f": 70, "pos": [1, -1]}], faces=[(26, "laugh")])], cam([-1.4, 4.6, -2], [0.4, 5.6, 8], push=0.1),
  vfx=[BOOKS(mode="land", centre=[-4, 9, -6], to=[-5, 4.7, -3], f0=-80, f1=-60, count=4, seed=8)], sfx=[pop(rel(26, 24))])

# ================================================================ 3. the island and the owl (lines 7-8)
S("island", 27, "island", [], cam(ISLE, [ISLE[0] + 90, ISLE[1] + 40, ISLE[2] + 210], push=0.12),
  vfx=[BOOKS(mode="stream", centre=[ISLE[0] + 20, ISLE[1] + 30, ISLE[2] + 120], yaw=70, box=[160, 30, 40], count=40, size=[2.4, 3.4], seed=9)], sfx=[{"type": "whoosh_air", "at": 0}, {"type": "bell_pop", "at": rel(29, 27)}])
S("owl", 30, "lib", [OWL(0, -4, 0, "neutralTalk", talk=False, clips=[("presentPlate", 32)], faces=[(32, "smug")])], cam([0, 3.8, -4], [1.6, 4.4, 3.4], push=0.1),
  vfx=[BOOKS(mode="school", centre=[0, 5.5, -4], radius=[3.4, 2], height=1.4, count=8, seed=10)], sfx=[pop(), {"type": "pop_soft", "at": rel(33, 30)}])
S("your_book", 35, "lib", [OWL(-1.6, -3, 30, "neutralTalk", talk=True), D(1.6, -2, -30, "blank", talk=False, faces=[(38, "worried")])], cam([0, 3.8, -2.6], [0.6, 4.6, 7], push=0.12),
  vfx=[BOOKS(mode="stream", centre=[0, 7.5, -6], yaw=90, box=[24, 2, 3], count=8, seed=11)], sfx=[pop(rel(38, 35))])

# ================================================================ 4. the Book of Names wakes (lines 9-12)
S("wakes", 40, "libn", [], cam([0, 3.0, -6], [2.4, 4.2, 1.6], push=0.18, shake=TREMBLE(rel(43, 40), 20)),
  vfx=[props(*PEDESTAL, *BIGBOOK(glow=0.2)), LETTERS((0, 3.6, -6), count=10, box=[3, 1, 3])], sound="hit", sfx=[{"type": "riser_fear", "at": 0, "gain": -6}, {"type": "thunder", "at": rel(43, 40), "gain": -12}])
S("book_of_names", 44, "libn", [D(3, -1, -40, "hollowShock", talk=False, look=[-0.06, 0])], cam([0, 2.8, -6], [-2, 5.5, 3], push=0.12),
  vfx=[props(*PEDESTAL, *BIGBOOK(glow=0.6)), LETTERS((0, 3.4, -6), count=24, box=[4, 2, 4])], sfx=[{"type": "bell_pop", "at": 0, "gain": -4}])
S("sucks", 48, "libn", [D(5.5, -2.5, -50, "scream", talk=False, clips=[("armsUp", 49)])], cam([0, 3.5, -6], [5, 6, 6], push=0.1, shake=TREMBLE(0, 60)),
  vfx=[props(*PEDESTAL, *BIGBOOK(open_=True, glow=0.8)), LETTERS((0, 7, -4), mode="vortex", radius=5, height=8, count=90), BOOKS(mode="vortex", centre=[0, 5, -6], radius=6, height=6, count=12, seed=12)],
  sound="hit", sfx=[{"type": "whoosh_air", "at": 0}, {"type": "riser", "at": 0, "gain": -6}, {"type": "hiss", "at": 4, "dur": "shot", "gain": -10}])
S("signs", 52, "townn", [], cam([0, 4.6, -14], [1.4, 3.6, 2], push=0.12),
  vfx=[props(*SIGNS(0.7)), LETTERS((0, 9, -14), mode="rise", box=[13, 8, 14], count=80, size=[0.25, 0.5])], sfx=[whoosh(0), {"type": "whoosh_short", "at": rel(54, 52)}])
S("heads", 56, "townn", [A("baker", -1.4, -4, 20, "blank", talk=False, faces=[(58, "hollowShock")]), A("me", 1.4, -4.6, -20, "blank", talk=False, faces=[(58, "hollowShock")])],
  med(0, -4.2, side=1.0, dist=9, h=5.2, ty=4.6, push=0.12), vfx=[LETTERS((0, 7.5, -4.3), mode="rise", box=[4, 2, 1], count=24)], sfx=[{"type": "pop_soft_in", "at": 0}])

# ================================================================ 5. a town with no names (lines 13-16)
S("mirror", 59, "lib", [BIN(-2.0, -5, 90, "blank", talk=False, faces=[(62, "hollowShock")]), BIN(2.0, -5, -90, "blank", talk=False, faces=[(62, "hollowShock")])],
  cam([0, 4.2, -5], [0, 5.4, 8.5], push=0.12), vfx=[props(dict(shape="box", pos=[0, 3.4, -5], size=[0.12, 6.4, 3.4], color="#bfd8e8", opacity=0.3), dict(shape="box", pos=[0, 6.75, -5], size=[0.3, 0.3, 3.8], color="#6a4428"), dict(shape="box", pos=[0, 0.15, -5], size=[0.3, 0.3, 3.8], color="#6a4428"))],
  sfx=[{"type": "pop_b", "at": rel(62, 59)}])
S("mom_um", 63, "townd", [A("me", -1.4, -3, 30, "nervous", talk=[63, 65], faces=[(64, "worried")]), D(1.4, -2.4, -30, "deadpan", talk=False)], cam([0, 4.6, -2.8], [0.8, 5.2, 6.6], push=0.12),
  sfx=[{"type": "pop_c", "at": rel(65, 63)}])
S("forgot", 66, "townd", [], cam([0, 4, -20], [6, 9, 10], push=0.12), crowds=TOWNCROWD(2, "stunned", n=16, area=(-7, -28, 7, -8)), sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -14}])
S("except_me", 70, "townd", [D(0, -2, 0, "dotSmile", faces=[(72, "smug")])], close(0, -2), vfx=[LETTERS((0, 7.2, -2), count=8, box=[2, 0.6, 1])], sfx=[pop(), {"type": "bell_pop", "at": rel(73, 70)}])

# ================================================================ 6. the owl comes (lines 17-19)
S("owl_down", 74, "townd", [OWL(0, -4, 0, "hollowShock", talk=False, lift=[{"f": 0, "y": 9}, {"f": 30, "y": 0, "ease": "out"}], faces=[(76, "neutralTalk")]), D(2.2, -1.6, -40, "hollowShock", talk=False, look=[0, 0.06])],
  cam([0.8, 4.6, -3], [2.6, 5.6, 7], push=0.12), vfx=[BOOKS(mode="school", centre=[0, 6, -4], radius=[3, 2], count=6, seed=13)], sfx=[{"type": "whoosh_air", "at": 0}, {"type": "pop_soft_in", "at": 28}])
S("no_name", 76, "townd", [OWL(0, -4, 0, "neutralTalk", talk=True)], cam([0, 3.9, -4], [1.4, 4.4, 3.2], push=0.08), sfx=[pop(rel(78, 76))])
S("only_you", 81, "townd", [OWL(-1.2, -4, 30, "neutralTalk", talk=True, clips=[("pointUp", 82)]), D(1.4, -2.6, -30, "blank", talk=False, faces=[(83, "hollowShock")])], cam([0, 4.4, -3.4], [1.4, 4.0, 6.0], push=0.1),
  vfx=[{"type": "orbs", "mode": "drift", "centre": [0, 30, -80], "box": [20, 6, 4], "count": 6, "colors": ["#ffd060"], "size": [1.2, 1.6], "glow": 0.8}], sfx=[{"type": "bell_pop", "at": rel(83, 81)}])

# ================================================================ 7. carried up (lines 19-21)
S("carried", 84, "townd", [D(0, -3, 0, "bigHappy", talk=False, lift=[{"f": 0, "y": 0}, {"f": 70, "y": 9, "ease": "in"}], look=[0, -0.06])], cam([0, 6, -3], [3, 4.6, 9], push=0.1, rise=4),
  vfx=[BOOKS(mode="school", centre=[0, 1.0, -3], radius=[1.8, 1.4], height=0.6, count=14, seed=14)], crowds=TOWNCROWD(3, "stunned", n=8), sfx=[{"type": "riser", "at": 0, "gain": -6}, whoosh(10)])
S("touch", 87, "island", [D(0, 0, 0, "bigHappy", talk=False, y=120, look=[0, 0.04], faces=[(88, "happyArcs")])], cam([0, 124.6, 0], [2.2, 125.4, 8], push=0.1),
  vfx=[BOOKS(mode="school", centre=[0, 121, 0], radius=[2.2, 1.6], height=1.2, count=16, seed=15)], sfx=[pop(), {"type": "bell_pop", "at": rel(89, 87)}])
S("big_book", 90, "inside", [D(0, 0, 180, "hollowShock", talk=False, look=[0, -0.08])], cam([0, 1, -12], [5, 15, 14], push=0.12),
  vfx=[props(*BIGBOOK(0, 0.1, -14, s=8, open_=True, glow=-0.25)), LETTERS((0, 8, -14), count=40, box=[20, 6, 10]), BOOKS(mode="school", centre=[0, 10, -14], radius=[14, 6], height=6, count=14, size=[1.4, 2.0], seed=16)],
  sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}, {"type": "whoosh_air", "at": rel(92, 90)}])

# ================================================================ 8. the whirlwind of letters (lines 22-27)
S("whirl", 94, "inside", [D(0, -6, 0, "hollowShock", talk=False, look=[0, 0.06])], cam([0, 7, -8], [4, 3.6, 8], push=0.12, shake=TREMBLE(0, 40)),
  vfx=[LETTERS((0, 9, -8), mode="vortex", radius=9, height=16, count=220), props(*BIGBOOK(0, 0.1, -30, s=8, open_=True, glow=-0.25))], sound="hit", sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -10}, {"type": "riser_fear", "at": 0, "gain": -10}])
S("read", 100, "inside", [D(0, -6, 0, "neutralTalk", clips=[("reachForward", 100), ("handUpQuick", 103)], faces=[(103, "bigHappy")])], cam([0, 4.6, -6], [1.6, 5.0, 2.0], push=0.08),
  vfx=[LETTERS((0, 9, -8), mode="vortex", radius=7, height=14, count=140), LETTERS((0.8, 4.8, -5), mode="stream", to=[30, 20, 10], f0=rel(103, 100), f1=rel(103, 100) + 30, count=10, box=[1, 1, 1])],
  sfx=[pop(rel(103, 100)), pop(rel(104, 100)), pop(rel(105, 100))])
S("back_home", 106, "townd", [BIN(0, -3, 0, "blank", talk=False, faces=[(109, "bigHappy")])], cam([0, 4.8, -3], [1.6, 5.2, 5.6], push=0.1),
  vfx=[LETTERS((0, 5.4, -3), mode="stream", to=[0, 5.0, -3], f0=0, f1=rel(109, 106), count=24, box=[16, 6, 4])], sfx=[{"type": "whoosh_quick", "at": 0}, {"type": "bell_pop", "at": rel(109, 106)}])
S("hoarse", 111, "inside", [D(0, -6, 0, "worried", talk=True, faces=[(113, "nervous")])], cam([0, 6, -8], [3, 4.4, 4], push=0.1),
  vfx=[LETTERS((0, 9, -8), mode="vortex", radius=9, height=16, count=220)], sfx=[{"type": "clock_tick", "at": 0, "dur": 1.6, "gain": -10}])
S("books_come", 115, "inside", [D(0, -6, 0, "hollowShock", talk=False, faces=[(117, "bigHappy")], look=[0, 0.06])], cam([0, 6, -6], [4, 4.4, 6], push=0.12),
  vfx=[BOOKS(mode="gather", centre=[0, 12, 20], box=[40, 10, 20], to=[0, 4.6, -6], f0=0, f1=rel(118, 115), count=30, seed=17), LETTERS((0, 9, -8), mode="vortex", radius=9, height=16, count=160)],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "riser", "at": 0, "gain": -8}])
S("chorus", 119, "inside", [D(0, -6, 0, "bigHappy", talk=True)], cam([0, 7, -6], [8, 6, 14], push=0.12, rise=2),
  vfx=[BOOKS(mode="school", centre=[0, 6, -6], radius=[6, 5], height=5, count=40, seed=18), LETTERS((0, 9, -8), mode="vortex", radius=9, height=16, count=160)], sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -14}])
S("burst", 121, "inside", [D(0, -6, 0, "laugh", talk=False, clips=[("armsUp", 121)])], cam([0, 8, -6], [3, 4.4, 9], push=0.1, shake=IMPACT(rel(122, 121))),
  vfx=[LETTERS((0, 8, -6), mode="release", to=[0, 8, -6], box=[60, 30, 40], count=260, f0=rel(122, 121) - 4), BOOKS(mode="school", centre=[0, 6, -6], radius=[6, 5], height=5, count=30, seed=19)],
  sound="hit", sfx=[{"type": "riser_burst", "at": rel(122, 121) - 6}])
S("star_rain", 123, "townn", [A("baker", -1.6, -4, 20, "hollowShock", talk=False, look=[0, 0.07], faces=[(125, "bigHappy")]), A("me", 1.6, -4.6, -20, "hollowShock", talk=False, look=[0, 0.07], faces=[(125, "bigHappy")])],
  cam([0, 9, -12], [2, 3.4, 6], push=0.12), vfx=[{"type": "orbs", "mode": "rise", "centre": [0, 14, -12], "box": [24, 20, 20], "count": 120, "fall": True, "colors": ["#fff2c0", "#ffd060", "#ffffff"], "size": [0.15, 0.3], "glow": 1.0}],
  crowds=TOWNCROWD(4, "cheer", n=10), sfx=[{"type": "bell_pop", "at": 6}, {"type": "bell_pop", "at": 26, "gain": -4}])

# ================================================================ 9. locks and a blank book (lines 28-33)
S("locks", 126, "libn", [OWL(2.6, -5.6, -70, "smug", talk=False, clips=[("reachForward", 130)])], cam([1.0, 3.2, -5.6], [1.6, 5.2, 2.4], push=0.12),
  vfx=[props(*PEDESTAL, *BIGBOOK(), *LOCKS())], sfx=[{"type": "click", "at": rel(130, 126)}, {"type": "click", "at": rel(131, 126)}, {"type": "click", "at": rel(132, 126)}])
S("bin_shouts", 133, "townd", [BIN(-1.4, -3, 20, "scream", clips=[("armsUp", 134)]), D(1.8, -2.4, -30, "hollowShock", talk=False, faces=[(136, "happyArcs")])],
  cam([0, 4.6, -2.8], [1.2, 5.2, 7.4], push=0.12, shake=TREMBLE(rel(134, 133), 20)), crowds=TOWNCROWD(5, "stunned", n=10),
  sfx=[{"type": "pop_b", "at": rel(134, 133)}, {"type": "crowd_cheer", "at": rel(136, 133), "dur": 1.0, "gain": -12}])
S("shoulder", 138, "lib", [D(0, -1, 0, "dotSmile", talk=False, faces=[(140, "happyArcs")], look=[0.05, -0.02])], close(0, -1, side=1.2, ty=4.4),
  vfx=[BOOKS(mode="land", centre=[-6, 8, -4], to=[-0.95, 3.8, -1], f0=0, f1=rel(140, 138), count=1, colors=["#3ac8a0"], size=[1.0, 1.0], seed=20)], sfx=[whoosh(0), {"type": "pop_soft_in", "at": rel(140, 138)}])
S("blank_page", 141, "lib", [], cam([0, 3.0, -2], [0.3, 5.6, 1.6], push=0.06),
  vfx=[props(*[dict(shape="box", pos=[sx * 0.62, 3.0, -2], size=[1.2, 0.06, 1.6], color="#3ac8a0", rotZ=-sx * 6) for sx in (-1, 1)], dict(shape="box", pos=[0.6, 3.08, -2], size=[1.1, 0.08, 1.5], color="#f8f4ea", glow=0.05, rotZ=-6),
              dict(shape="box", pos=[-0.6, 3.08, -2], size=[1.1, 0.08, 1.5], color="#f8f4ea", glow=0.05, rotZ=6), dict(shape="box", pos=[-0.6, 3.14, -2.3], size=[0.7, 0.02, 0.18], color="#2a2a34", rotZ=6)),
       LETTERS((0, 3.6, -2), count=6, box=[2, 0.6, 1.4])], sfx=[pop(), {"type": "bell_pop", "at": rel(143, 141), "gain": -6}])
S("write_it", 145, "lib", [OWL(-1.6, -3, 30, "smug", talk=True), D(1.6, -2, -30, "dotSmile", talk=False, faces=[(147, "bigHappy")])], cam([0, 3.8, -2.6], [0.6, 4.6, 7], push=0.12),
  vfx=[BOOKS(mode="school", centre=[0, 7, -4], radius=[6, 3], count=14, seed=21), BOOKS(mode="land", centre=[0, 8, -4], to=[0.65, 3.8, -2], f0=-60, f1=-40, count=1, colors=["#3ac8a0"], seed=22)], sfx=[pop(rel(147, 145))])
S("question", 148, "lib", [D(0, -1, 0, "dotSmile", faces=[(150, "neutralTalk"), (153, "happyArcs")])], close(0, -1, whip=8),
  vfx=[BOOKS(mode="school", centre=[0, 5.5, -1.5], radius=[4, 2.6], height=2, count=18, seed=23), BOOKS(mode="land", centre=[0, 8, -4], to=[-0.95, 3.8, -1], f0=-60, f1=-40, count=1, colors=["#3ac8a0"], seed=24)], sfx=[whoosh()])

# ---------------------------------------------------------------- finish
for i, s in enumerate(shots):
    nxt = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W) - 1
    if fr(nxt) - fr(s["cue"]) < 34 or nxt - s["cue"] < 2: continue
    for a in s["actors"]:
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR:
            a["faces"].append({"word": s["cue"] + (nxt - s["cue"] + 1) // 2, "v": PAIR[a["faces"][0]["v"]]})
WIDTH, HEIGHT, FOV_K = 720, 1280, 1.12
for s in shots:
    s["camera"]["fov"] = round(s["camera"].get("fov", 47) * FOV_K, 1)
story = {"audio": "audio/flying-books.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
