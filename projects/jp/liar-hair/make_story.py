"""Writes story.json for 'Lies Change Your Hair Colour' (嘘をつくと髪の色が変わる世界, Japanese narration).
usage: python projects/jp/liar-hair/make_story.py   (run from the studio folder)
Helpers (looks, cameras, actors, props, sounds) are shared with worry-clouds and live in _helpers.py.
Cues: P(line, prefix) = the first caption phrase of script line `line` starting with `prefix`."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and sets
CLASS_L = {"lights": {"hemi": {"sky": "#eef0f4", "ground": "#8a7a6a", "intensity": 1.6}, "key": {"color": "#fff2dc", "intensity": 2.6, "from": [-0.6, 0.6, 0.6], "shadow": True}},
           "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.2, "intensity": 1.0},
                    "grade": {"saturation": 1.06, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}}
CLASS_DUSK = {"lights": {"hemi": {"sky": "#c8a0a8", "ground": "#4a3030", "intensity": 1.2}, "key": {"color": "#ffb48a", "intensity": 2.4, "from": [-0.7, 0.35, 0.5], "shadow": True}},
              "post": {**NIGHT_POST, "exposure": 0.92}}
ROOM = {"chairs": [], "table": None, "wall": "#e6dcc4", "wallDark": "#d0c4aa", "mortar": "#bfb49c", "tile": "#6f9a84", "tileDark": "#557e6a",
        "stone": "#9aa498", "stoneDark": "#6e776c", "floor": "#c9a678", "floorDark": "#a8865a", "ceiling": "#d8d4cc"}
SCENES.update({
    "class":     dict(set="kitchen", setParams=ROOM, look="INTERIOR_NEUTRAL", lookOverrides=CLASS_L, shadow={"focus": [0, 3, -4], "extent": 26}),
    "classDusk": dict(set="kitchen", setParams={**ROOM, "window": {"z": -5.5, "width": 5, "y0": 6.0, "y1": 9.8, "glow": 1.0, "sky": "#f2a878"}}, look="INTERIOR_NEUTRAL",
                      lookOverrides=CLASS_DUSK, shadow={"focus": [0, 3, -4], "extent": 26}),
    "home":      dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "town":      dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [0, 0, -8], "extent": 44}),
    "lunch":     dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=DAY, shadow={"focus": [0, 0, -6], "extent": 32}),
    "roof":      dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=DAY, shadow={"focus": [0, 0, -6], "extent": 32}),
    "fairDusk":  dict(set="tabletPlaza", look="DUSK_MAGENTA", lookOverrides=DUSK, shadow={"focus": [0, 0, -6], "extent": 34}),
    "aerialDusk": dict(set="aerialKingdoms", look="DUSK_MAGENTA", lookOverrides={**DUSK, "fog": {"color": "#c8a0b0", "density": 0.0006}}, shadow={"focus": [0, 0, -600], "extent": 700}),
    "aerial":    dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={**DAY, "fog": {"color": "#cfdcf2", "density": 0.0005}}, shadow={"focus": [0, 0, -600], "extent": 700}),
})

def close(x, z, side=1.6, dist=8.0, h=4.8, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def cface(x, z, side=2.5, dist=12.5, h=5.4, ty=4.4, **kw):
    """medium shot that keeps the whole head and hair in frame"""
    return cam([x, ty, z], [x + side, h, z + dist], **kw)

# ---------------------------------------------------------------- dressing
WOOD, STEEL = "#b8895a", "#7a7e86"
def DESK(x, z):
    return [dict(shape="box", pos=[x, 2.3, z], size=[2.6, 0.18, 1.7], color=WOOD)] + \
           [dict(shape="box", pos=[x + sx, 1.15, z + sz], size=[0.14, 2.3, 0.14], color=STEEL) for sx in (-1.15, 1.15) for sz in (-0.7, 0.7)]
DESKS = [p for x in (-6.8, 6.8) for z in (-1.0, -5.0) for p in DESK(x, z)]
BOARD = [dict(shape="box", pos=[0, 5.6, -10.8], size=[13, 4.2, 0.2], color="#2f5a44"), dict(shape="box", pos=[0, 3.4, -10.6], size=[13.4, 0.2, 0.5], color="#8a6a48"),
         dict(shape="box", pos=[0, 7.8, -10.7], size=[13.4, 0.25, 0.3], color="#8a6a48"), dict(shape="box", pos=[-3, 6.2, -10.65], size=[3.4, 0.12, 0.05], color="#e8e8e0"),
         dict(shape="box", pos=[2.5, 5.2, -10.65], size=[4.6, 0.12, 0.05], color="#e8e8e0"), dict(shape="box", pos=[-1, 4.4, -10.65], size=[2.2, 0.12, 0.05], color="#e8e8e0"),
         dict(shape="cyl", pos=[9.5, 8.6, -10.7], size=[0.9, 0.12], color="#f2f2ee", rotX=90), dict(shape="box", pos=[9.5, 8.8, -10.6], size=[0.08, 0.5, 0.05], color="#2a2a2a")]
CLASS_DRESS = DESKS + BOARD
DRESS.update({"class": CLASS_DRESS, "classDusk": CLASS_DRESS, "home": KITCHEN_DRESS, "town": STREET_DRESS, "lunch": STALLS, "fairDusk": FAIR_DRESS})

def CROW(x, y, z, yaw=0, coin=True, s=1.0):
    """a crow built from boxes: body, head, beak, wings, tail; optionally a gold coin in its beak"""
    import math as m
    c, sn = m.cos(m.radians(yaw)), m.sin(m.radians(yaw))
    def at(dx, dy, dz): return [x + (dx * c + dz * sn) * s, y + dy * s, z + (-dx * sn + dz * c) * s]
    it = [dict(shape="box", pos=at(0, 0, 0), size=[0.8 * s, 0.75 * s, 1.4 * s], color="#16161c", rotY=yaw),
          dict(shape="box", pos=at(0, 0.45, 0.75), size=[0.6 * s, 0.6 * s, 0.6 * s], color="#1c1c24", rotY=yaw),
          dict(shape="box", pos=at(0, 0.38, 1.18), size=[0.22 * s, 0.18 * s, 0.4 * s], color="#e8b83a", rotY=yaw),
          dict(shape="box", pos=at(0.48, 0.1, -0.1), size=[0.12 * s, 0.6 * s, 1.3 * s], color="#24242e", rotY=yaw, rotZ=-25),
          dict(shape="box", pos=at(-0.48, 0.1, -0.1), size=[0.12 * s, 0.6 * s, 1.3 * s], color="#24242e", rotY=yaw, rotZ=25),
          dict(shape="box", pos=at(0, 0.05, -0.95), size=[0.5 * s, 0.12 * s, 0.6 * s], color="#16161c", rotY=yaw, rotX=-15),
          dict(shape="box", pos=at(0.16, 0.55, 1.0), size=[0.1 * s, 0.1 * s, 0.05 * s], color="#f2f2f2", rotY=yaw),
          dict(shape="box", pos=at(-0.16, 0.55, 1.0), size=[0.1 * s, 0.1 * s, 0.05 * s], color="#f2f2f2", rotY=yaw),
          dict(shape="cyl", pos=at(0.3, -0.5, 0.1), size=[0.05 * s, 0.5 * s], color="#3a3a3a"), dict(shape="cyl", pos=at(-0.3, -0.5, 0.1), size=[0.05 * s, 0.5 * s], color="#3a3a3a")]
    if coin: it.append(dict(shape="cyl", pos=at(0, 0.3, 1.45), size=[0.28 * s, 0.06 * s], color="#f2c94a", rotX=90, glow=0.5))
    return it
def CASHBOX(x, y, z, empty=False, coins=0):
    it = [dict(shape="box", pos=[x, y + 0.45, z], size=[2.0, 0.9, 1.3], color="#5a6a7a"), dict(shape="box", pos=[x, y + 0.92, z - 0.6], size=[2.0, 0.08, 1.2], color="#6a7a8a", rotX=-70),
          dict(shape="box", pos=[x, y + 0.85, z], size=[1.8, 0.04, 1.1], color="#1e2228" if empty else "#d8b040")]
    it += [dict(shape="cyl", pos=[x - 0.6 + 0.4 * k, y + 0.9, z + 0.2 * (k % 2)], size=[0.22, 0.06], color="#f2c94a", glow=0.4) for k in range(coins)]
    return it
def DRAWING(x, y, z, yaw=0):
    """Pip's drawing: a sheet with a brown 'horse' that looks like a chair"""
    return [dict(shape="box", pos=[x, y, z], size=[1.8, 1.4, 0.05], color="#f6f4ee", rotY=yaw), dict(shape="box", pos=[x, y + 0.05, z + 0.04], size=[0.9, 0.12, 0.02], color="#8a5a30", rotY=yaw),
            dict(shape="box", pos=[x + 0.4, y + 0.3, z + 0.04], size=[0.12, 0.55, 0.02], color="#8a5a30", rotY=yaw), dict(shape="box", pos=[x - 0.35, y - 0.25, z + 0.04], size=[0.1, 0.5, 0.02], color="#8a5a30", rotY=yaw),
            dict(shape="box", pos=[x + 0.35, y - 0.25, z + 0.04], size=[0.1, 0.5, 0.02], color="#8a5a30", rotY=yaw), dict(shape="box", pos=[x - 0.5, y + 0.5, z + 0.04], size=[0.3, 0.2, 0.02], color="#4ab06a", rotY=yaw)]
CHAIR_REAL = [dict(shape="box", pos=[2.2, 1.5, -6.5], size=[1.6, 0.15, 1.6], color="#8a5a30"), dict(shape="box", pos=[2.2, 2.5, -7.25], size=[1.6, 2.0, 0.15], color="#8a5a30")] + \
             [dict(shape="box", pos=[2.2 + sx, 0.75, -6.5 + sz], size=[0.15, 1.5, 0.15], color="#6a4220") for sx in (-0.7, 0.7) for sz in (-0.7, 0.7)]
ROOFTOP = [dict(shape="box", pos=[0, 0.3, -4], size=[30, 0.6, 14], color="#9aa0a6"), dict(shape="box", pos=[0, 1.6, 2.6], size=[30, 0.15, 0.15], color="#d8dce0"),
           dict(shape="box", pos=[0, 0.9, 2.6], size=[30, 0.15, 0.15], color="#d8dce0")] + [dict(shape="box", pos=[x, 1.0, 2.6], size=[0.15, 2.0, 0.15], color="#d8dce0") for x in range(-14, 15, 2)] + \
          [dict(shape="box", pos=[-6, 2.5, -8], size=[5, 4.4, 4], color="#c8c4bc"), dict(shape="box", pos=[-6, 1.6, -5.95], size=[1.6, 3, 0.1], color="#5a6a7a")]
def NEST(x, y, z, loot=True):
    it = [dict(shape="cyl", pos=[x, y, z], size=[1.5, 0.6, 1.3], color="#6a4a2a"), dict(shape="cyl", pos=[x, y + 0.2, z], size=[1.1, 0.5, 1.0], color="#4a3018")] + \
         [dict(shape="box", pos=[x + 1.3 * math.cos(k), y + 0.2, z + 1.3 * math.sin(k)], size=[0.9, 0.08, 0.08], color="#7a5a34", rotY=k * 57) for k in range(10)]
    if loot: it += [dict(shape="cyl", pos=[x - 0.6 + 0.3 * k, y + 0.5 + 0.05 * (k % 3), z - 0.3 + 0.25 * (k % 3)], size=[0.24, 0.06], color="#f2c94a", glow=0.5) for k in range(6)]
    return it
TEETH = [dict(shape="box", pos=[0.8, 1.9, -1.8], size=[0.9, 0.18, 0.5], color="#e88a9a"), dict(shape="box", pos=[0.8, 2.05, -1.65], size=[0.8, 0.16, 0.12], color="#f6f4ee")]
WINDOW_FRAME = lambda z, w=8, h=9, y=4.5: [dict(shape="box", pos=[0, y + h / 2, z], size=[w, 0.4, 0.3], color="#e8e4dc"), dict(shape="box", pos=[0, y - h / 2, z], size=[w, 0.4, 0.3], color="#e8e4dc"),
                                           dict(shape="box", pos=[-w / 2, y, z], size=[0.4, h, 0.3], color="#e8e4dc"), dict(shape="box", pos=[w / 2, y, z], size=[0.4, h, 0.3], color="#e8e4dc")]

BLACKS = ["#17120f", "#2a1c14", "#1c1a1e", "#241a14"]
RAINBOW = ["#f07aa8", "#8a4ad8", "#d8282a", "#f2a0c0", "#17120f", "#b060e0", "#f07aa8"]
PINKS = ["#f07aa8", "#f2a0c0", "#e86aa0"]
UNIF = dict(shirts=["#2c3a6a", "#f2f0ea", "#2c3a6a", "#3a4a7a"], legs=["#2a2a34", "#3a3a48"])
def CLASSROOM(hairs, mood="calm", seed=1, facing=0, n=10):
    """seated-height classmates at the back desks"""
    return [crowd([-7.5, -10, 7.5, -8], n + 2, "water", facing, 0, seed, mood=mood, hairs=hairs, **UNIF), crowd([-8, -7.2, -3.6, -6], 4, "water", facing, 0, seed + 2, mood=mood, hairs=hairs, **UNIF),
            crowd([3.6, -7.2, 8, -6], 4, "water", facing, 0, seed + 4, mood=mood, hairs=hairs, **UNIF)]
def STREET(hairs, seed=1, mood="calm", walk=0.5):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True, hairs=hairs, **UNIF)
    return [crowd([-8, -70, 12, -14], 34, "water", 0, 0, seed, **w), crowd([-8, -140, 14, -74], 24, "water", 0, 0, seed + 3, **w)]
def YARD(hairs, seed=1, mood="cheer", cheer=0.2, walk=0.3):
    w = dict(mood=mood, walk=walk, walkDir=90, bothWays=True, hairs=hairs, **UNIF)
    return [crowd([-20, -26, -4, -9], 24, "water", 20, cheer, seed, **w), crowd([4, -26, 20, -9], 24, "water", -20, cheer, seed + 3, **w), crowd([-20, -46, 20, -27], 30, "water", 0, cheer, seed + 5, **w)]
def FESTIVAL(seed=1, mood="cheer", cheer=0.4):
    w = dict(mood=mood, walk=0.3, walkDir=90, bothWays=True, hairs=RAINBOW)
    return [crowd([-20, -26, -4, -9], 26, "fire", 20, cheer, seed, **w), crowd([4, -26, 20, -9], 26, "water", -20, cheer, seed + 3, **w), crowd([-20, -46, 20, -27], 32, "fire", 0, cheer, seed + 5, **w)]
HAIRPOP = lambda word: {"type": "bell_pop", "word": word, "gain": -2}

# ================================================================ 1. the rule (lines 1-4)
c = P(1, "この")
S("world", c, "aerial", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 190, 60], "target": [0, 0, -260]}, {"u": 1, "pos": [0, 160, 20], "target": [0, 0, -260], "ease": "linear"}]}, sound="whoosh", dress=False)
c = P(1, "嘘を")
S("lie", c, "town", [A("buddy", 0, -6, 15, "smug", talk=True)], med(0, -6, push=0.22, whip=8), crowds=STREET(BLACKS, 1), sfx=[whoosh()])
c = P(1, "色が")
S("change", c, "town", [A("buddy_pink", 0, -6, 15, "hollowShock", faces=[(P(1, "変わる"), "nervous")], look=[0, 0.08], talk=False)], cface(0, -6, push=0.1), crowds=STREET(BLACKS, 1),
  sfx=[HAIRPOP(P(1, "色が"))])
c = P(2, "小さな")
S("pink", c, "lunch", [A("girl_pink", 0, -3, -10, "nervous", faces=[(P(2, "ピンク"), "dotSmile")], talk=False)], close(0, -3, push=0.06, whip=-8), sfx=[HAIRPOP(P(2, "ピンク")), whoosh()])
c = P(2, "見栄を")
S("purple", c, "lunch", [A("boy_purple", 0, -3, 10, "smug", faces=[(P(2, "紫"), "happyArcs")], clips=[("armsUp", c)], talk=False)], close(0, -3, side=-1.6, push=0.06, whip=8),
  sfx=[HAIRPOP(P(2, "紫")), whoosh()])
c = P(2, "大きな")
S("red", c, "lunch", [A("brock_red", 0, -3, 0, "grittedAngry", faces=[(P(2, "真っ赤"), "hollowShock")], talk=False)], cam([0, 4.2, -3], [1.4, 4.6, 6], push=0.06, shake=IMPACT(rel(P(2, "真っ赤"), c))),
  sound="hit", sfx=[{"type": "pop_b", "word": P(2, "真っ赤")}])
c = P(3, "色は")
S("night", c, "aerialDusk", [], {"fov": 47, "keys": [{"u": 0, "pos": [20, 170, 40], "target": [0, 0, -260]}, {"u": 1, "pos": [0, 150, 0], "target": [0, 0, -260], "ease": "linear"}]},
  sfx=[{"type": "transition", "at": 0}, {"type": "clock_tick", "at": 0, "dur": "shot", "gain": -8}], dress=False)
c = P(3, "だから")
S("morning", c, "class", [], cam([0, 4.0, -7], [2.5, 7.5, 9], push=0.22), crowds=CLASSROOM(BLACKS, "calm", 3), sfx=[{"type": "bell_pop", "at": 0, "gain": -6}])
c = P(4, "昼休み")
S("rainbow", c, "lunch", [], wide(0, -14, side=6, dist=26, h=8, push=0.25), crowds=YARD(RAINBOW, 4), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -10}, pop(rel(P(4, "虹色"), c))])
c = P(4, "なって")
S("rainbowclose", c, "lunch", [A("girl_pink", -2.2, -4, 40, "laugh", talk=False), A("boy_purple", 2.2, -4.4, -40, "bigHappy", talk=True)], med(0, -4.2, side=0.5, dist=12, push=0.22),
  crowds=YARD(RAINBOW, 5))

# ================================================================ 2. Yuki (lines 5-11)
c = P(5, "ぼくは")
S("me", c, "lunch", [A("yuki", 0, 0, 10, "deadpan", faces=[(P(5, "ユキ"), "smug")], clips=[("handUpQuick", P(5, "ユキ"))])], cface(0, 0, side=-3, push=0.22, whip=-8),
  crowds=YARD(RAINBOW, 6, walk=0.4), sound="hit", sfx=[{"type": "bell_pop", "word": P(5, "ユキ")}])
c = P(5, "髪は")
S("silver", c, "lunch", [A("yuki", 0, 0, 10, "deadpan", look=[0, 0.08], talk=False)], cam([0, 4.2, 0], [1.4, 5.6, 6.5], push=0.06), crowds=YARD(RAINBOW, 6), sfx=[{"type": "pop_soft", "word": P(5, "銀色")}])
c = P(6, "つまり")
S("never", c, "lunch", [A("yuki", 0, -2, 0, "deadpan", talk=False)], wide(0, -6, side=5, dist=20, h=7, ty=5, push=0.25), crowds=YARD(RAINBOW, 7, mood="stunned", walk=0.1))
c = P(6, "嘘を")
S("never2", c, "lunch", [A("yuki", 0, -2, 0, "dotSmile", talk=False)], cam([0, 4.2, -2], [1.2, 1.6, 6], push=0.12), crowds=YARD(RAINBOW, 7), sound="hit")
c = P(7, "聞こえ")
S("sounds", c, "class", [A("yuki", 0, -3, 15, "neutralTalk", talk=True)], close(0, -3, push=0.06), crowds=CLASSROOM(RAINBOW, "calm", 8))
c = P(7, "実際")
S("inconv", c, "class", [A("yuki", 0, -3, 15, "deadpan", faces=[(P(7, "不便"), "blank")], talk=False)], cface(0, -3, side=-2.5, push=0.2, whip=-8), crowds=CLASSROOM(RAINBOW, "calm", 8), sfx=[whoosh()])
c = P(8, "妹の")
S("pip", c, "home", [A("pip", -1.5, -5, 35, "bigHappy", clips=[("presentPlate", P(8, "絵を"))], talk=False)], med(-0.5, -5, side=1, dist=11, push=0.22, whip=-8),
  vfx=[props(*DRAWING(-0.4, 3.6, -3.8, -20))], sound="whoosh", sfx=[{"type": "transition", "at": 0}, pop(rel(P(8, "絵を"), c))])
c = P(8, "うまい")
S("good", c, "home", [A("pip", -1.5, -5, 35, "laugh", talk=True)], close(-1.5, -5, push=0.06), vfx=[props(*DRAWING(-0.4, 3.6, -3.8, -20))])
c = P(9, "ぼくは")
S("drawing", c, "home", [], cam([-0.4, 3.6, -3.8], [0.6, 3.9, 0.2], push=0.12), vfx=[props(*DRAWING(-0.4, 3.6, -3.8, -20))], dress=False)
c = P(9, "馬が")
S("horse", c, "home", [A("yuki", 2.5, -4, -40, "deadpan", talk=True)], close(2.5, -4, push=0.06, whip=8), sfx=[whoosh()])
c = P(9, "見える")
S("chair", c, "home", [], cam([2.2, 2.2, -6.5], [4.5, 4.0, -1.5], push=0.15), vfx=[props(*CHAIR_REAL)], sfx=[{"type": "pop_c", "at": 2}])
c = P(10, "ピップは")
S("sulk", c, "home", [A("pip", -1.5, -5, 200, "angryFrown", faces=[(P(10, "口を"), "grittedAngry")], talk=False), A("yuki", 2.5, -4, -40, "blank", talk=False)],
  cam([0.5, 4.4, -5], [2, 5.0, 7], push=0.2), sfx=[{"type": "clock_tick", "at": 0, "dur": "shot", "gain": -6}])
c = P(11, "学校")
S("rule", c, "class", [A("buddy", -3, -3, 30, "worried", talk=True), A("girl_pink", 1, -3.4, -30, "nervous", talk=False)], med(-1, -3.2, side=0.5, dist=12, push=0.22),
  crowds=CLASSROOM(RAINBOW, "worried", 11), sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(11, "常識")
S("rule2", c, "class", [A("yuki", 0, -3, 0, "deadpan", look=[0.05, 0], talk=False)], cface(0, -3, side=2.5, push=0.2), crowds=CLASSROOM(RAINBOW, "worried", 12), sfx=[{"type": "pop_soft", "word": P(11, "常識")}])

# ================================================================ 3. Brock and the money (lines 12-18)
c = P(12, "ライバル")
S("brock", c, "lunch", [A("brock", 0, -3, 0, "smug", clips=[("pointUp", P(12, "ブロック"))], talk=False)], med(0, -3, push=0.22, whip=9), crowds=YARD(RAINBOW, 13), sound="whoosh")
c = P(12, "一年中")
S("cap", c, "lunch", [A("brock", 0, -3, 15, "smug", faces=[(P(12, "かぶって"), "happyArcs")], look=[0, 0.06], talk=False)], cam([0, 4.2, -3], [1.6, 5.4, 5.5], push=0.06))
c = P(13, "中身")
S("under", c, "lunch", [A("brock_red", 0, -3, 15, "nervous", faces=[(P(13, "真っ赤"), "hollowShock")], talk=False)], cam([0, 4.2, -3], [1.6, 5.4, 5.5], push=0.06, whip=6),
  sfx=[HAIRPOP(P(13, "真っ赤"))])
c = P(14, "文化祭")
S("eve", c, "class", [A("teacher", -2.5, -5, 30, "dotSmile", clips=[("presentPlate", P(14, "売上"))], talk=False), A("brock", 2, -4, -40, "bigHappy", talk=False)],
  med(0, -4.5, side=0.5, dist=13, push=0.2), vfx=[props(*DESK(-0.4, -1.0), *CASHBOX(-0.4, 2.4, -1.0, coins=4))], crowds=CLASSROOM(RAINBOW, "calm", 14), sfx=[{"type": "transition", "at": 0}, {"type": "money", "word": P(14, "売上"), "gain": -4}])
c = P(14, "預か")
S("proud", c, "class", [A("brock", 2, -4, -20, "smug", clips=[("armsUp", c)], talk=False)], close(2, -4, push=0.06))
c = P(15, "次の")
S("next", c, "class", [], cam([0, 4.0, -7], [-3, 7.5, 9], push=0.22), crowds=CLASSROOM(BLACKS, "calm", 15), sfx=[{"type": "transition", "at": 0}])
c = P(15, "金庫は")
S("empty", c, "class", [], cam([-0.4, 2.6, -1.0], [0.4, 5.2, 2.6], push=0.12, shake=IMPACT(rel(P(15, "空っぽ"), c))), vfx=[props(*DESK(-0.4, -1.0), *CASHBOX(-0.4, 2.4, -1.0, empty=True))], sound="hit",
  sfx=[{"type": "riser", "at": 0, "lead": 1.0, "gain": -6}])
c = P(16, "全員")
S("stare", c, "class", [], cam([0, 4.4, -5], [0, 6.2, 9], push=0.25), crowds=CLASSROOM(RAINBOW, "stunned", 16, facing=180), sfx=[whoosh()])
c = P(16, "オレ")
S("notme", c, "class", [A("brock_red", 0, -3, 10, "angryTalk", clips=[("armsUp", c)], talk=True)], close(0, -3, push=0.06, whip=8, shake=IMPACT(4)), sound="whoosh")
c = P(17, "でも")
S("redhair", c, "class", [A("brock_red", 0, -3, 10, "grittedAngry", faces=[(P(17, "真っ赤"), "nervous")], look=[0, 0.08], talk=False)], cam([0, 4.2, -3], [1.4, 5.6, 5.5], push=0.06),
  sfx=[{"type": "pop_b", "word": P(17, "真っ赤")}])
c = P(17, "宿題")
S("homework", c, "town", [A("brock", 0, -6, 10, "smug", talk=True), A("teacher", 3.4, -7, -40, "angryFrown", talk=False)], med(1.5, -6.5, side=-1, dist=12, push=0.2),
  crowds=STREET(BLACKS, 17), sfx=[{"type": "transition", "at": 0}])
c = P(17, "ついた")
S("homework2", c, "town", [A("brock_red", 0, -6, 10, "hollowShock", talk=False)], close(0, -6, push=0.06), crowds=STREET(BLACKS, 17), sfx=[HAIRPOP(c)])
c = P(18, "赤い")
S("noredder", c, "class", [A("brock_red", 0, -3, 0, "worried", talk=False)], cam([0, 4.2, -3], [-1.4, 5.6, 5.5], push=0.06))
c = P(18, "本当")
S("nobody", c, "class", [], cam([0, 4.4, -6], [4, 6.5, 8], push=0.22), crowds=CLASSROOM(RAINBOW, "worried", 18), sfx=[{"type": "riser_fear", "at": 0, "gain": -8}])

# ================================================================ 4. the witness (lines 19-25)
c = P(19, "先生")
S("teacher", c, "class", [A("teacher", 0, -8, 0, "worried", talk=False)], med(0, -8, push=0.22, whip=-8), crowds=CLASSROOM(RAINBOW, "worried", 19, facing=180), sound="whoosh")
c = P(19, "誰か")
S("anyone", c, "class", [A("teacher", 0, -8, 0, "neutralTalk", clips=[("shrugOut", c)], talk=True)], close(0, -8, push=0.06))
c = P(20, "何人")
S("hands", c, "class", [A("girl_pink", -3, -3, 20, "bigHappy", clips=[("handUpQuick", P(20, "手を"))], talk=False), A("buddy_pink", 1, -3.6, -10, "smug", clips=[("handUpQuick", P(20, "挙げた"))], talk=False),
                        A("boy_purple", 4.6, -4.4, -30, "dotSmile", clips=[("handUpQuick", P(20, "挙げた"))], talk=False)],
  med(0.6, -3.6, side=0, dist=14, push=0.2), crowds=CLASSROOM(PINKS, "calm", 20), sfx=[pop(rel(P(20, "手を"), c)), pop(rel(P(20, "挙げた"), c))])
c = P(20, "でも")
S("allpink", c, "class", [A("girl_pink", -3, -3, 20, "nervous", talk=False), A("buddy_pink", 1, -3.6, -10, "nervous", talk=False)], cam([-1, 4.2, -3.3], [-0.5, 6, 5], push=0.08),
  sfx=[{"type": "pop_soft", "word": P(20, "ピンク")}])
c = P(21, "銀色")
S("onlyme", c, "class", [A("yuki", 0, -3, 0, "deadpan", talk=False)], wide(0, -4, side=0, dist=18, h=9, ty=4, push=0.25), crowds=CLASSROOM(RAINBOW, "stunned", 21, facing=180),
  sound="hit", sfx=[{"type": "bell_pop", "word": P(21, "ぼくだけ")}])
c = P(22, "昨日")
S("flash", c, "classDusk", [A("yuki", -6, -3, None, "deadpan", clips=[WALK()], to=[-1, -3], talk=False)], track([-6, 4.6, -3], [-3, 4.8, 7], [5, 0, 0]),
  sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(22, "忘れ物")
S("forgot", c, "classDusk", [A("yuki", -1, -3, 200, "deadpan", look=[0, 0.05], talk=False)], close(-1, -3, push=0.06))
c = P(23, "開いた")
S("window", c, "classDusk", [], cam([-12, 7, -5.5], [-3, 6, 2], push=0.2), vfx=[props(*CROW(-12.5, 6.3, -5.5, 90))], sfx=[whoosh(), {"type": "pop_c", "word": P(23, "カラス")}])
c = P(23, "小銭")
S("crow", c, "classDusk", [], cam([-0.4, 3.0, -1.0], [2.4, 4.6, 3.0], push=0.12), vfx=[props(*DESK(-0.4, -1.0), *CASHBOX(-0.4, 2.4, -1.0, coins=2), *CROW(0.9, 3.4, -1.0, -90))],
  sfx=[{"type": "money", "word": P(23, "一枚"), "gain": -6}, {"type": "whoosh_short", "word": P(23, "運んで")}])
c = P(23, "運んで")
S("flyaway", c, "classDusk", [], cam([-12, 7.5, -5.5], [-4, 5.5, 3], push=0.15), vfx=[props(*CROW(-14, 8.4, -5.5, 90, s=0.9))], sfx=[{"type": "whoosh_air", "at": 0}])
c = P(24, "ブロック")
S("notbrock", c, "class", [A("yuki", 0, -3, 0, "neutralTalk", talk=True)], close(0, -3, push=0.06, whip=-8), sound="whoosh")
c = P(24, "犯人")
S("thecrow", c, "class", [A("yuki", 0, -3, 0, "neutralTalk", faces=[(P(24, "カラス"), "deadpan")], clips=[("pointUp", P(24, "カラス"))], talk=True)], cam([0, 4.2, -3], [-1.6, 4.8, 5], push=0.06),
  sfx=[{"type": "bell_pop", "word": P(24, "カラス")}])
c = P(25, "誰も")
S("believe", c, "class", [A("teacher", -3, -6, 30, "hollowShock", faces=[(P(25, "疑わ"), "dotSmile")], talk=False), A("brock_red", 3, -4, -30, "blank", faces=[(P(25, "疑わ"), "bigHappy")], talk=False)],
  med(0, -5, side=0.5, dist=14, push=0.2), crowds=CLASSROOM(RAINBOW, "stunned", 25, facing=180))
c = P(25, "ぼくの")
S("stillsilver", c, "class", [A("yuki", 0, -3, 0, "deadpan", look=[0, 0.08], talk=False)], cam([0, 4.2, -3], [1.4, 5.8, 3.6], push=0.06), sfx=[{"type": "pop_soft", "word": P(25, "銀色")}])

# ================================================================ 5. the nest (lines 26-28)
c = P(26, "屋上")
S("roof", c, "roof", [A("teacher", -2.5, -3, 30, "worried", talk=False), A("brock", 2.5, -3.5, -30, "worried", talk=False)], cam([0, 3.5, -3], [3, 6, 12], push=0.22),
  vfx=[props(*ROOFTOP, *NEST(0, 0.9, -1.2))], sfx=[{"type": "transition", "at": 0}], dress=False)
c = P(26, "売上金")
S("nest", c, "roof", [], cam([0, 1.2, -1.2], [1.2, 3.2, 2.4], push=0.12), vfx=[props(*ROOFTOP, *NEST(0, 0.9, -1.2))], sfx=[{"type": "money", "word": P(26, "全部"), "gain": -2}], dress=False)
c = P(27, "ついで")
S("teeth", c, "roof", [], cam([0.8, 1.9, -1.8], [1.6, 3.2, 0.6], push=0.12), vfx=[props(*ROOFTOP, *NEST(0, 0.9, -1.2), *TEETH)], sfx=[{"type": "pop_c", "word": P(27, "入れ歯")}], dress=False)
c = P(27, "入れ歯")
S("principal", c, "roof", [A("teacher", -2.5, -3, 30, "hollowShock", faces=[(P(27, "出て"), "laugh")], talk=False)], close(-2.5, -3, push=0.06), vfx=[props(*ROOFTOP)], sound="hit", dress=False)
c = P(28, "文化祭")
S("festival", c, "fair", [], wide(0, -12, side=6, dist=26, h=9, push=0.25), crowds=FESTIVAL(28), vfx=[EMBERS(n=120)], sound="whoosh",
  sfx=[{"type": "transition", "at": 0}, {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -6}])
c = P(28, "無事")
S("festival2", c, "fair", [A("pip", -2, -4, 30, "laugh", clips=[("cheerLoop", c)], talk=False), A("buddy", 2, -4.4, -30, "bigHappy", talk=False)], med(0, -4.2, side=0.5, dist=12, push=0.22),
  crowds=FESTIVAL(29), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -8}])

# ================================================================ 6. the first lie (lines 29-34)
c = P(29, "その")
S("evening", c, "fairDusk", [A("brock", -2.2, -3, 50, "deadpan", talk=False), A("yuki", 2.2, -3.4, -50, "deadpan", talk=False)], med(0, -3.2, side=0.5, dist=13, push=0.2),
  crowds=[crowd([-20, -40, 20, -16], 30, "fire", 0, 0.1, 30, mood="calm", walk=0.4, walkDir=90, bothWays=True, hairs=RAINBOW)], sfx=[{"type": "transition", "at": 0}])
c = P(29, "借り")
S("owe", c, "fairDusk", [A("brock", -2.2, -3, 25, "nervous", look=[0.06, 0], talk=True)], close(-2.2, -3, side=-1.6, push=0.06))
c = P(30, "正直")
S("honest", c, "fairDusk", [A("brock", -2.2, -3, 25, "angryFrown", faces=[(P(30, "苦手"), "smug")], talk=True)], close(-2.2, -3, side=-1.6, push=0.06))
c = P(30, "ブロックの")
S("black", c, "fairDusk", [A("brock", -2.2, -3, 25, "smug", look=[0, 0.08], talk=False)], cam([-2.2, 4.2, -3], [-3.6, 5.6, 5], push=0.06), sfx=[{"type": "pop_soft", "word": P(30, "黒い")}])
c = P(31, "ぼくも")
S("me2", c, "fairDusk", [A("yuki", 2.2, -3.4, -22, "deadpan", talk=False)], close(2.2, -3.4, push=0.06, whip=8), sound="whoosh")
c = P(31, "ぼくは")
S("lie1", c, "fairDusk", [A("yuki", 2.2, -3.4, -22, "neutralTalk", faces=[(P(31, "嫌い"), "dotSmile")], talk=True)], close(2.2, -3.4, side=1.2, push=0.06))
c = P(32, "頭が")
S("itch", c, "fairDusk", [A("yuki", 2.2, -3.4, -22, "blank", faces=[(P(32, "むずむず"), "nervous")], clips=[("handUpQuick", P(32, "むずむず"))], talk=False)], cam([2.2, 4.2, -3.4], [3.4, 5.6, 4], push=0.06),
  sfx=[{"type": "riser", "at": 0, "lead": 1.0, "gain": -8}])
c = P(33, "窓に")
S("mirror", c, "fairDusk", [A("yuki_pink", 0, -2, 0, "blank", faces=[(P(33, "ピンク"), "hollowShock")], talk=False)], cam([0, 4.9, -2], [0.4, 4.9, 7.0], push=0.04),
  vfx=[props(*WINDOW_FRAME(2.2, w=7, h=7.5, y=4.6))], sound="hit", sfx=[HAIRPOP(P(33, "ピンク"))])
c = P(34, "人生")
S("firstlie", c, "fairDusk", [A("yuki_pink", 0, -2, 0, "deadpan", faces=[(P(34, "悪くない"), "dotSmile")], talk=False)], cface(0, -2, side=-2.5, push=0.2, whip=-8),
  crowds=[crowd([-20, -40, 20, -14], 30, "fire", 0, 0.1, 34, mood="cheer", walk=0.4, walkDir=90, bothWays=True, hairs=RAINBOW)], sfx=[{"type": "pop_soft", "word": P(34, "悪くない"), "gain": 2}])

# every face must stay alive: an actor left on one expression gets a second one half-way through the shot
for i, s in enumerate(shots):
    nxt = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W) - 1
    if fr(nxt) - fr(s["cue"]) < 34 or nxt - s["cue"] < 2: continue
    for a in s["actors"]:
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR:
            a["faces"].append({"word": s["cue"] + (nxt - s["cue"] + 1) // 2, "v": PAIR[a["faces"][0]["v"]]})

WIDTH, HEIGHT, FOV_K = 720, 1280, 1.12
for s in shots:
    s["camera"]["fov"] = round(s["camera"].get("fov", 47) * FOV_K, 1)
story = {"audio": "audio/liar-hair.ja.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
