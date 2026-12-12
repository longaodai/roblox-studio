"""Writes story.json for 'Nhà Mọc Từ Hạt Giống' (Ngày kì lạ 21, Đậu Hũ Đây).
usage: python projects/vn/seed-houses/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (136 phrases, 101 s).
New engine pieces: vfx growHouse / motherTree (src/engine/vfx/nature.ts); termites = skyFish in stone colours."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
GRASS = {"dark": "#5a8a3a", "light": "#8ac04a"}
NSKY = {"top": "#0a1030", "horizon": "#2a3466", "gradientHeight": 0.55, "haze": "#2a3666", "hazeHeight": 0.05, "cloudLight": "#3a4a80", "cloudDark": "#0a0f2a", "cloudCover": 0.2, "cloudScale": 1.3, "cloudSeed": 7}
NIGHT = {"sky": NSKY, "post": NIGHT_POST, "fog": {"color": "#1a2244", "density": 0.006},
         "lights": {"hemi": {"sky": "#8a96d0", "ground": "#2a3a2a", "intensity": 1.4}, "key": {"color": "#dce6ff", "intensity": 2.2, "from": [-0.3, 0.7, 0.6], "shadow": True}}}
DAWN = {"sky": {"top": "#6a7aa8", "horizon": "#e8b8a0", "gradientHeight": 0.5, "haze": "#e0c0b0", "hazeHeight": 0.06, "cloudLight": "#f0d8d0", "cloudDark": "#8a8aa8", "cloudCover": 0.4, "cloudScale": 1.2, "cloudSeed": 4},
        "fog": {"color": "#d8c8c0", "density": 0.006}, "post": NIGHT_POST,
        "lights": {"hemi": {"sky": "#e8d0c8", "ground": "#5a5a4a", "intensity": 1.4}, "key": {"color": "#ffd8b0", "intensity": 2.2, "from": [0.5, 0.4, 0.6], "shadow": True}}}
LEGEND = {**NIGHT, "sky": {**NSKY, "top": "#2a1a40", "horizon": "#c88a4a", "haze": "#c89a6a"}, "fog": {"color": "#8a6a5a", "density": 0.004}}
SCENES.update({
    "field":  dict(set="nightField", setParams={"houses": {"count": 0}, "ground": GRASS}, look="DAY_SUN", lookOverrides={**DAY, "fog": {"color": "#cfdcf2", "density": 0.004}}, shadow={"focus": [0, 0, -14], "extent": 50}),
    "fieldn": dict(set="nightField", setParams={"houses": {"count": 0}, "ground": GRASS}, look="NIGHT_EMBER", lookOverrides=NIGHT, shadow={"focus": [0, 0, -14], "extent": 50}),
    "dawn":   dict(set="nightField", setParams={"houses": {"count": 0}, "ground": {"dark": "#6a5a3a", "light": "#8a7a5a"}}, look="DAY_SUN", lookOverrides=DAWN, shadow={"focus": [0, 0, -14], "extent": 50}),
    "legend": dict(set="nightField", setParams={"houses": {"count": 0}, "ground": {"dark": "#3a3a2a", "light": "#5a5a3a"}}, look="NIGHT_EMBER", lookOverrides=LEGEND, shadow={"focus": [0, 0, -60], "extent": 120}),
    "treed":  dict(set="nightField", setParams={"houses": {"count": 0}, "ground": GRASS}, look="DAY_SUN", lookOverrides={**DAY, "fog": {"color": "#cfdcf2", "density": 0.0015}}, shadow={"focus": [0, 40, -40], "extent": 110}),
    "treen":  dict(set="nightField", setParams={"houses": {"count": 0}, "ground": GRASS}, look="NIGHT_EMBER", lookOverrides={**NIGHT, "fog": {"color": "#1a2244", "density": 0.002}}, shadow={"focus": [0, 80, -40], "extent": 60}),
})
TOWN = [  # (x, z, storeys, wall, roof)
    (12, -18, 1, "#d8e8f0", "#3a6ac8"), (0, -32, 2, "#f0c8a0", "#c87a3a"), (-24, -34, 1, "#f4e0e8", "#8a3ac8"),
    (24, -36, 2, "#e0f0c8", "#3a9a6a"), (-8, -50, 1, "#e8d8b8", "#c8503a"), (16, -54, 1, "#d8e8f0", "#c8503a")]
MANSION = (-14, -16)
def HOUSES(grow=None, eat=None, skip_mansion=False, only=None):
    """the town's houses; grow = (f0, f1) to grow them in this shot (staggered), eat = (e0, e1) to have them eaten"""
    out = []
    for k, (x, z, st, w, r) in enumerate(TOWN):
        if only is not None and k not in only: continue
        h = {"type": "growHouse", "pos": [x, 0, z], "yaw": -10 + k * 7, "storeys": st, "wall": w, "roof": r, "seed": k + 1}
        if grow: h.update(f0=grow[0] + k * 6, f1=grow[1] + k * 6)
        if eat: h.update(eat0=eat[0] + k * 8, eat1=eat[1] + k * 8)
        out.append(h)
    if not skip_mansion:
        h = {"type": "growHouse", "pos": [MANSION[0], 0, MANSION[1]], "yaw": 15, "storeys": 3, "slide": True, "wall": "#f4f0e8", "roof": "#d83a3a", "size": 1.1, "seed": 9}
        if grow: h.update(f0=grow[0], f1=grow[1])
        if eat: h.update(eat0=eat[0], eat1=eat[1])
        out.append(h)
    return out
PLOT = (3, -4)   # Đậu Hũ's plot, where nothing grows
DIRT = [dict(shape="box", pos=[PLOT[0], 0.08, PLOT[1]], size=[3.2, 0.16, 3.2], color="#6a4a2e"), dict(shape="box", pos=[PLOT[0], 0.2, PLOT[1]], size=[1.0, 0.12, 1.0], color="#5a3a22")] + \
       [dict(shape="box", pos=[PLOT[0] + dx, 0.3, PLOT[1] + dz], size=[0.3, 0.6, 0.3], color="#e8e0d0") for dx, dz in ((-1.8, -1.8), (1.8, -1.8), (-1.8, 1.8), (1.8, 1.8))]
DRESS.update({"field": DIRT, "fieldn": DIRT})
SEED = lambda x, y, z, g=1.4: dict(shape="box", pos=[x, y, z], size=[0.4, 0.55, 0.4], color="#e2b13c", glow=g, rotZ=20)
SEEDGLOW = lambda x, y, z, n=8: {"type": "orbs", "mode": "drift", "centre": [x, y, z], "box": [1.6, 1.2, 1.2], "count": n, "colors": ["#ffe07a", "#9affc8"], "size": [0.15, 0.35], "glow": 1.0, "twinkle": 0.6}
BAG = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.2, 1.5, 0.9], color="#a8844a"), dict(shape="box", pos=[x, y + 0.85, z], size=[0.7, 0.3, 0.5], color="#7a5a2a")]
CAN = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[0.8, 0.8, 1.0], color="#4a8ac8"), dict(shape="box", pos=[x, y + 0.2, z + 0.8], size=[0.18, 0.18, 0.9], color="#4a8ac8", rotX=-30)]
DROPS = lambda x, y, z: {"type": "rain", "count": 40, "box": [0.8, 1.6, 0.8], "centre": [x, y, z], "length": 0.25, "width": 0.04, "opacity": 0.7, "color": "#bfe4ff"}
NOTES = lambda c, n=6: {"type": "orbs", "mode": "drift", "centre": list(c), "box": [3, 2, 2], "count": n, "colors": ["#fff2a0", "#c8e0ff"], "size": [0.25, 0.45], "glow": 1.0, "twinkle": 0.8}
TERM = ["#6a6460", "#4a4440", "#8a8078", "#5a5048"]
def TERMITES(mode="school", **kw): return {"type": "skyFish", "mode": mode, "colors": TERM, "stripe": "#c8b8a0", "size": [0.5, 0.9], "glow": 0.0, "count": kw.pop("count", 60), **kw}
BLANKETS = [dict(shape="box", pos=[x, 0.25, z], size=[2.2, 0.5, 1.6], color=c, rotY=r) for x, z, c, r in ((-6, -6, "#c84a4a", 10), (5, -9, "#4a7ac8", -20), (-2, -12, "#e2b13c", 30), (9, -4, "#8a4ac8", 5))]
TREE = lambda **kw: {"type": "motherTree", "pos": [0, 0, -40], "height": 90, "girth": 5, "branches": 12, "seed": 3, **kw}
STARS = lambda c=(0, 110, -120), n=90: {"type": "orbs", "mode": "drift", "centre": list(c), "box": [200, 60, 30], "count": n, "colors": ["#ffffff", "#dfe8ff", "#fff4c8"], "size": [0.4, 0.9], "glow": 0.9, "twinkle": 0.7}

# ---------------------------------------------------------------- people
D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **kw)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, **kw})
OLD = lambda x, z, yaw=0, face="neutralTalk", **kw: A("seedbag", x, z, yaw, face, **kw)
def FOLK(seed=1, mood="calm", n=10, area=(-10, -26, 10, -10), cheer=0.0, **kw): return [crowd(list(area), n, "water", 0, cheer, seed, mood=mood, variety=24, **kw)]

# ================================================================ 1. the law (lines 1-3)
S("law", 0, "field", [D(PLOT[0], PLOT[1] + 2.4, 0, "hollowShock", talk=False, look=[0, 0.04])], cam([0, 6, -24], [6, 7, 14], push=0.15, rise=2),
  vfx=HOUSES(grow=(-30, 30)), sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}, pop(4), pop(12), pop(20)])
S("gift", 4, "field", [OLD(-1.6, -3, 30, "smug", clips=[("presentPlate", 7)], talk=False), BIN(1.6, -2.4, -30, "bigHappy", faces=[(8, "hollowShock")])],
  cam([0, 4.6, -2.8], [0.8, 5.2, 7.4], push=0.12), vfx=[props(SEED(-0.6, 3.6, -1.8), *BAG(-3.0, 0.75, -3.6)), SEEDGLOW(-0.6, 3.6, -1.8)], sfx=[pop(rel(7, 4)), {"type": "bell_pop", "at": rel(8, 4)}])
S("overnight", 9, "dawn", [], cam([0, 4, -14], [6, 5, 6], push=0.12),
  vfx=[{"type": "growHouse", "pos": [0, 0, -14], "f0": 0, "f1": rel(11, 9) + 10, "wall": "#d8e8f0", "roof": "#3a6ac8", "seed": 4}], sfx=[{"type": "riser", "at": 0, "gain": -10}, pop(rel(11, 9))])
S("mansion", 12, "field", [BIN(MANSION[0] + 5, MANSION[1] + 11, -20, "smug", clips=[HELD("castUpBoth")], faces=[(15, "laugh")])], cam([MANSION[0] + 3, 7, MANSION[1] + 4], [MANSION[0] + 14, 8, MANSION[1] + 30], push=0.15),
  vfx=HOUSES(only=[]), sfx=[{"type": "money", "at": rel(14, 12), "gain": -8}, whoosh(rel(15, 12))])

# ================================================================ 2. nothing grows (lines 4-7)
S("name", 16, "field", [D(PLOT[0] - 1.6, PLOT[1] + 1.6, 20, "neutralTalk", faces=[(17, "deadpan")])], cam([PLOT[0] - 0.6, 3.6, PLOT[1]], [PLOT[0] + 1.6, 5.6, PLOT[1] + 8], push=0.12), sfx=[pop()])
S("water", 21, "field", [D(PLOT[0] - 1.6, PLOT[1] + 1.6, 30, "dotSmile", clips=[HELD("reachForward")], talk=False, look=[0, -0.08])], cam([PLOT[0] - 0.6, 3.2, PLOT[1] + 0.6], [PLOT[0] + 4.6, 5.6, PLOT[1] + 9], push=0.1),
  vfx=[props(*CAN(PLOT[0] - 0.6, 2.9, PLOT[1] + 0.6)), DROPS(PLOT[0] - 0.4, 1.3, PLOT[1] + 0.2)], sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -12}])
S("sing", 23, "fieldn", [D(PLOT[0] - 1.6, PLOT[1] + 1.6, 30, "eyesClosedTalk", talk=True, faces=[(25, "deadpan")])], cam([PLOT[0] - 0.6, 3.4, PLOT[1] + 0.6], [PLOT[0] + 4.6, 5.6, PLOT[1] + 9], push=0.1),
  vfx=[NOTES((PLOT[0] - 0.6, 5.4, PLOT[1] + 1.2), 6), STARS((0, 40, -80), 60)], sfx=[{"type": "pop_soft", "at": 6, "gain": -10}])
S("dud", 26, "field", [BIN(-0.8, -1.6, 30, "laugh", talk=[26, 28]), D(PLOT[0] - 0.4, PLOT[1] + 1.8, -30, "deadpan", talk=False)], cam([1.2, 4.6, -2.4], [1.6, 5.2, 7.6], push=0.12), sfx=[pop(rel(28, 26))])
S("roots", 29, "field", [OLD(0, -3, 0, "smug", clips=[("handUpQuick", 30)], faces=[(32, "dotSmile")])], cam([0, 4.4, -3], [1.4, 4.6, 4.2], push=0.08),
  vfx=[props(*BAG(-1.8, 0.75, -3.6)), SEEDGLOW(0, 5.5, -3, 5)], sfx=[pop(rel(32, 29))])

# ================================================================ 3. the stone termites (lines 8-11)
S("rattle", 36, "fieldn", [D(PLOT[0] - 1.6, PLOT[1] + 1.6, 0, "hollowShock", talk=False, look=[0, 0.08])], cam([0, 18, -40], [6, 4, 10], push=0.12, shake=TREMBLE(rel(37, 36), 40)),
  vfx=HOUSES() + [TERMITES("school", centre=[0, 30, -60], radius=[40, 10], height=10, count=90, seed=3), STARS((0, 50, -100), 40)], sound="hit",
  sfx=[{"type": "rain_heavy", "at": rel(37, 36), "dur": "shot", "gain": -10}])
S("termites", 40, "fieldn", [], cam([0, 9, -4], [3, 7, 8], push=0.12),
  vfx=[TERMITES("stream", centre=[0, 9, -6], yaw=160, box=[14, 8, 40], count=70, speed=0.25, seed=4), STARS((0, 50, -100), 40)], sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -8}, whoosh(rel(41, 40))])
S("eat_one", 45, "fieldn", [], cam([12, 4, -18], [20, 7, -4], push=0.12),
  vfx=HOUSES(eat=(10, 60), only=[0], skip_mansion=True) + [TERMITES("gather", centre=[12, 10, -18], to=[12, 4, -18], f0=0, f1=20, box=[30, 10, 30], count=60, seed=5)],
  sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -8}, {"type": "crowd_panic", "at": 10, "dur": "shot", "gain": -16}])
S("eat_mansion", 48, "fieldn", [BIN(MANSION[0] + 5, MANSION[1] + 11, -20, "scream", clips=[("armsUp", 48)])], cam([MANSION[0] + 3, 7, MANSION[1] + 4], [MANSION[0] + 14, 8, MANSION[1] + 30], push=0.1, shake=TREMBLE(10, 40)),
  vfx=HOUSES(eat=(4, rel(51, 48) + 10), only=[]) + [TERMITES("gather", centre=[MANSION[0], 12, MANSION[1]], to=[MANSION[0], 6, MANSION[1]], f0=0, f1=16, box=[30, 12, 30], count=70, seed=6)],
  sound="hit", sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -6}, {"type": "pop_c", "at": rel(51, 48)}])

# ================================================================ 4. no houses left (lines 12-15)
S("morning", 52, "dawn", [], cam([0, 6, -30], [8, 9, 14], push=0.12), vfx=HOUSES(eat=(-200, -100)), crowds=FOLK(1, "stunned", 12), sfx=[{"type": "riser_fear", "at": 0, "gain": -12}])
S("blankets", 56, "dawn", [BIN(-1.6, -4, 20, "worried", faces=[(59, "nervous")]), D(1.8, -3.4, -20, "deadpan", talk=False, look=[-0.04, 0])], cam([0, 4.2, -4], [1.0, 5.0, 6], push=0.12),
  vfx=[props(*BLANKETS, dict(shape="box", pos=[-1.6, 2.8, -3.3], size=[2.4, 1.6, 0.4], color="#c84a4a"))], crowds=FOLK(2, "worried", 8, area=(-10, -20, 10, -10)), sfx=[pop(rel(59, 56))])
S("empty_bag", 60, "dawn", [OLD(0, -3, 0, "worried", clips=[("reachForward", 61)], faces=[(62, "hollowShock")])], cam([0, 4.0, -3], [1.6, 4.8, 4.4], push=0.1),
  vfx=[props(*[dict(b, pos=[b["pos"][0], b["pos"][1] + 2.4, b["pos"][2]], rotZ=170) for b in BAG(0, 0.75, -1.6)])], sfx=[{"type": "whoosh_short", "at": rel(61, 60)}, {"type": "pop_b", "at": rel(62, 60)}])
S("my_seed", 63, "dawn", [D(0, -2, 0, "blank", clips=[HELD("presentPlate")], talk=False, faces=[(65, "neutralTalk")], look=[0, -0.08])], close(0, -2, ty=4.2),
  vfx=[props(SEED(0.6, 3.5, -0.9)), SEEDGLOW(0.6, 3.6, -0.9)], sfx=[{"type": "bell_pop", "at": rel(65, 63)}])
S("mother_seed", 66, "dawn", [OLD(-1.4, -3.4, 30, "blank", talk=False, faces=[(68, "hollowShock"), (70, "neutralTalk")]), D(1.6, -2.6, -30, "blank", talk=False, clips=[HELD("presentPlate")])],
  cam([0, 4.2, -3], [0.6, 4.8, 6.4], push=0.15), vfx=[props(SEED(2.2, 3.4, -1.5, 2.4)), SEEDGLOW(2.2, 3.5, -1.5, 14)], sfx=[{"type": "clock_tick", "at": 0, "dur": 1.4, "gain": -12}, {"type": "riser", "at": rel(70, 66), "gain": -6}])

# ================================================================ 5. the Mother Tree legend (lines 17-19)
S("legend", 72, "legend", [], cam([0, 50, -120], [30, 20, 40], push=0.1, rise=6),
  vfx=[TREE(pos=[0, 0, -120], height=130, girth=8, houses=False, glow=0.5, leaves="#5ad070"), {"type": "orbs", "mode": "rise", "fall": True, "centre": [0, 60, -110], "box": [70, 110, 40], "count": 70, "colors": ["#ffe07a", "#9affc8"], "size": [0.4, 0.8], "glow": 1.0}],
  sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}, {"type": "bell_pop", "at": rel(75, 72)}])
S("only_when", 78, "dawn", [OLD(0, -3.4, 0, "neutralTalk", talk=True)], cam([0, 4.0, -3.4], [-1.4, 4.6, 3.8], push=0.08), vfx=HOUSES(eat=(-200, -100), only=[1, 2]), sfx=[pop()])
S("whole_town", 82, "dawn", [OLD(-1.4, -3.4, 30, "neutralTalk", talk=True, faces=[(84, "smug")]), D(1.6, -2.6, -30, "blank", talk=False, clips=[HELD("presentPlate")])], cam([0, 6, -8], [2, 7, 10], push=0.15),
  vfx=[props(SEED(2.2, 3.4, -1.5, 2.4)), SEEDGLOW(2.2, 3.5, -1.5, 10)], crowds=FOLK(3, "calm", 12, area=(-9, -16, 9, -7)), sfx=[pop(rel(84, 82))])
S("hands", 86, "dawn", [BIN(-2.4, -3.6, 40, "worried", clips=[HELD("reachForward")], faces=[(88, "dotSmile")]), D(0, -2.4, 0, "dotSmile", clips=[HELD("reachForward")], talk=False), OLD(2.4, -3.6, -40, "smug", clips=[HELD("reachForward")], talk=False)],
  cam([0, 3.6, -3.4], [0.6, 6.4, 6], push=0.12), vfx=[{"type": "orbs", "mode": "rise", "centre": [0, 1, -4], "box": [10, 2, 6], "count": 40, "colors": ["#ffe07a", "#9affc8"], "size": [0.2, 0.5], "glow": 1.0}],
  crowds=FOLK(4, "calm", 10, area=(-9, -14, 9, -7)), sfx=[{"type": "riser", "at": rel(89, 86), "gain": -6}])

# ================================================================ 6. the tree grows (lines 21-23)
GROW_F1 = None
S("shoot", 91, "treed", [D(6, 6, -150, "hollowShock", talk=False, look=[0, 0.1])], cam([0, 30, -40], [16, 3, 18], push=0.1, rise=26, shake=TREMBLE(0, 50)),
  vfx=[TREE(f0=0, f1=rel(97, 91) + 20, bloom0=999, bloom1=1000)], crowds=FOLK(5, "stunned", 10, area=(-14, -20, 14, 4)), sound="hit",
  sfx=[{"type": "thunder", "at": 0, "gain": -6}, {"type": "riser_burst", "at": rel(96, 91)}])
S("bloom", 98, "treed", [], cam([0, 60, -40], [40, 54, 30], push=0.12), vfx=[TREE(bloom0=0, bloom1=rel(101, 98) + 10)], sfx=[pop(8), pop(16), pop(24), pop(32), {"type": "bell_pop", "at": rel(101, 98)}])
S("charge", 102, "treed", [], cam([0, 30, -40], [30, 26, 0], push=0.1, shake=IMPACT(rel(104, 102))),
  vfx=[TREE(), TERMITES("gather", centre=[50, 36, 10], to=[5, 30, -33], f0=0, f1=rel(104, 102), box=[40, 16, 40], count=90, size=[1.2, 1.8], seed=7)], sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -8}, {"type": "pop_c", "at": rel(104, 102)}])
S("flee", 106, "treed", [D(6, 6, -150, "laugh", talk=False, clips=[("armsUp", 106)])], cam([4, 30, -40], [16, 4, 16], push=0.1),
  vfx=[TREE(), TERMITES("stream", centre=[30, 40, -80], yaw=-60, box=[30, 14, 120], count=70, speed=0.5, seed=8), {"type": "props", "items": [dict(shape="box", pos=[x, 30 + x * 0.3, -34], size=[0.3, 0.5, 0.3], color="#f4f0e0", vel=[0.02 * x, -0.15, 0.1]) for x in (-3, -1, 1, 3)]}],
  crowds=FOLK(6, "cheer", 10, area=(-14, -20, 14, 4), cheer=0.8), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -10}, whoosh(4)])

# ================================================================ 7. life on the tree (lines 24-28)
S("tree_town", 108, "treed", [], cam([0, 50, -40], [70, 30, 70], push=0.1), vfx=[TREE(), {"type": "skyFish", "mode": "school", "centre": [0, 70, -40], "radius": [30, 30], "count": 6, "colors": ["#f4f4f4"], "size": [0.8, 1.0]}],
  sfx=[{"type": "bell_pop", "at": 10, "gain": -6}])
SLIDE_TOP, SLIDE_BOT = (-8, 30, -36), (-38, 6, -10)
S("slide", 111, "treed", [BIN(SLIDE_TOP[0], SLIDE_TOP[2], -49, "laugh", clips=[HELD("armsUp")], lift=[{"f": 0, "y": SLIDE_TOP[1] + 0.3}, {"f": 128, "y": SLIDE_BOT[1] + 0.3, "ease": "linear"}],
                               path=[{"f": 0, "pos": [SLIDE_TOP[0], SLIDE_TOP[2]]}, {"f": 128, "pos": [SLIDE_BOT[0], SLIDE_BOT[2]]}])],
  cam([(SLIDE_TOP[0] + SLIDE_BOT[0]) / 2, (SLIDE_TOP[1] + SLIDE_BOT[1]) / 2 + 3, (SLIDE_TOP[2] + SLIDE_BOT[2]) / 2], [SLIDE_BOT[0] - 6, SLIDE_BOT[1] + 6, SLIDE_BOT[2] + 14], push=0.1),
  vfx=[TREE(), props(*[dict(shape="box", pos=[SLIDE_TOP[0] + (SLIDE_BOT[0] - SLIDE_TOP[0]) * (k + 0.5) / 60, SLIDE_TOP[1] + (SLIDE_BOT[1] - SLIDE_TOP[1]) * (k + 0.5) / 60 - 0.8,
                                      SLIDE_TOP[2] + (SLIDE_BOT[2] - SLIDE_TOP[2]) * (k + 0.5) / 60], size=[2.2, 1.6, math.dist(SLIDE_TOP, SLIDE_BOT) / 60 * 1.1], color="#6a4a2e",
                                 rotY=math.degrees(math.atan2(SLIDE_BOT[0] - SLIDE_TOP[0], SLIDE_BOT[2] - SLIDE_TOP[2]))) for k in range(60)])],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "whoosh_quick", "at": 30}, {"type": "crowd_cheer", "at": 50, "dur": 1.2, "gain": -14}])
TOP = (0, 98, -38)
TOPHOUSE = [dict(shape="box", pos=[TOP[0], TOP[1] - 0.5, TOP[2]], size=[9, 1, 7], color="#6a4a2e"), dict(shape="box", pos=[TOP[0] - 2.4, TOP[1] + 1.2, TOP[2] - 1.2], size=[2.6, 2.4, 2.4], color="#e8d8b8"),
            dict(shape="cyl", pos=[TOP[0] - 2.4, TOP[1] + 2.9, TOP[2] - 1.2], size=[0.01, 1.2, 2.2], color="#3ac8a0"), dict(shape="box", pos=[TOP[0] - 1.7, TOP[1] + 1.3, TOP[2] + 0.02], size=[0.6, 0.6, 0.05], color="#ffe08a", glow=0.9)] + \
           [dict(shape="box", pos=[TOP[0] + dx, TOP[1] + 1.6 + dy, TOP[2] - 3 + dz], size=[3, 2.2, 3], color=c) for dx, dy, dz, c in ((3.6, 0, 0, "#3f9a4a"), (-4.6, 1, 1, "#5ab84a"), (1, 3.4, -1.6, "#2f7a3a"))]
S("top", 118, "treen", [D(TOP[0] + 1.2, TOP[2] + 1.2, -20, "dotSmile", y=TOP[1], talk=False, faces=[(121, "happyArcs")], look=[0, 0.06])], cam([TOP[0], TOP[1] + 3.6, TOP[2]], [TOP[0] + 4, TOP[1] + 5.4, TOP[2] + 9], push=0.12),
  vfx=[props(*TOPHOUSE), STARS((0, TOP[1] + 20, TOP[2] - 40), 120)], sfx=[{"type": "bell_pop", "at": rel(121, 118)}])
S("whisper", 123, "treen", [D(TOP[0] + 1.2, TOP[2] + 1.2, -20, "eyesClosedTalk", y=TOP[1], talk=False, faces=[(126, "dotSmile")])], cam([TOP[0] + 1.2, TOP[1] + 4.6, TOP[2] + 1.2], [TOP[0] + 2.6, TOP[1] + 5.0, TOP[2] + 7], push=0.08),
  vfx=[props(*TOPHOUSE), {"type": "orbs", "mode": "drift", "centre": [TOP[0], TOP[1] + 4, TOP[2]], "box": [8, 4, 6], "count": 20, "colors": ["#9affc8", "#ffe07a"], "size": [0.2, 0.4], "glow": 1.0, "twinkle": 0.8}],
  sfx=[{"type": "pop_soft_in", "at": 8, "gain": -10}])
S("far_forest", 126, "legend", [], cam([0, 60, -300], [10, 70, 20], push=0.12),
  vfx=[TREE(pos=[x, 0, z], height=h, girth=h / 18, houses=False, glow=0.6, leaves="#5ad070", seed=s) for x, z, h, s in ((-80, -320, 140, 1), (40, -380, 170, 2), (130, -300, 120, 5), (-10, -460, 200, 6))] +
       [{"type": "orbs", "mode": "drift", "centre": [0, 80, -300], "box": [300, 100, 100], "count": 60, "colors": ["#9affc8", "#ffe07a"], "size": [0.8, 1.6], "glow": 1.0, "twinkle": 0.8}],
  sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}])
S("question", 130, "treen", [D(TOP[0] + 1.2, TOP[2] + 1.2, -20, "dotSmile", y=TOP[1], faces=[(132, "neutralTalk"), (135, "happyArcs")])], cam([TOP[0] + 1.2, TOP[1] + 4.6, TOP[2] + 1.2], [TOP[0] + 2.4, TOP[1] + 5.0, TOP[2] + 8], push=0.1, whip=8),
  vfx=[props(*TOPHOUSE), STARS((0, TOP[1] + 20, TOP[2] - 40), 100)], sfx=[whoosh()])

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
story = {"audio": "audio/seed-houses.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
