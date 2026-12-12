"""Writes story.json for 'Only 1,000 Letters A Day' (一日千文字しか話せない世界, Japanese narration).
usage: python projects/jp/word-budget/make_story.py   (run from the studio folder)
Helpers (looks, cameras, actors, props, sounds) come from _helpers.py (shared with liar-hair).
Cues: P(line, prefix) = the first caption phrase of script line `line` starting with `prefix`.
Every outdoor scene is the modern Japanese street set `japanStreet` (owner's request, 2026-12-10)."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks
J_DAY = json.loads(json.dumps(DAY)); J_DAY["sky"]["cloudCover"] = 0.3; J_DAY["post"]["grade"]["saturation"] = 1.12
J_STORM = {"sky": {"top": "#4a5670", "horizon": "#8a96aa", "gradientHeight": 0.5, "haze": "#9aa4b4", "hazeHeight": 0.1, "cloudLight": "#9aa4b8", "cloudDark": "#3a4458", "cloudCover": 0.85, "cloudScale": 1.1, "cloudSeed": 7},
           "fog": {"color": "#8a94a6", "density": 0.012},
           "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.2, "intensity": 1}, "grade": {"saturation": 1.05, "contrast": 1.02, "lift": [0, 0, 0], "gain": [0.98, 1.0, 1.04], "gamma": 1, "vignette": 0}},
           "lights": {"hemi": {"sky": "#b8c4dc", "ground": "#5a5a64", "intensity": 1.3}, "key": {"color": "#e4ecff", "intensity": 1.6, "from": [0.4, 0.7, 0.7], "shadow": True}}}
J_NIGHT = {"sky": {"top": "#0a1330", "horizon": "#2a3a62", "gradientHeight": 0.5, "haze": "#3a4a70", "hazeHeight": 0.08, "cloudLight": "#5a6a90", "cloudDark": "#1a2240", "cloudCover": 0.7, "cloudScale": 1.2, "cloudSeed": 3},
           "fog": {"color": "#2a3656", "density": 0.012},
           "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.45, "radius": 0.7, "threshold": 0.85}, "ao": {"radius": 1.2, "intensity": 1}, "grade": {"saturation": 1.1, "contrast": 1.02, "lift": [0, 0, 0.01], "gain": [0.96, 1.0, 1.06], "gamma": 1, "vignette": 0}},
           "lights": {"hemi": {"sky": "#6a7ab0", "ground": "#2a2a3a", "intensity": 1.4}, "key": {"color": "#d8e4ff", "intensity": 2.0, "from": [0.4, 0.7, 0.7], "shadow": True}}}
J_DARK = json.loads(json.dumps(J_NIGHT)); J_DARK["lights"]["hemi"]["intensity"] = 1.0; J_DARK["post"]["exposure"] = 0.85   # after the power cut
J_LATE = {**LATE, "sky": J_DAY["sky"]}
HOME_ROOM = {"chairs": [], "table": None, "wall": "#efe4cc", "wallDark": "#dccfb4", "mortar": "#d4c6aa", "tile": "#9cc4b0", "tileDark": "#86b09c",
             "stoneBand": None, "floor": "#c9a678", "floorDark": "#a8865a", "ceiling": "#e8e4dc", "window": {"z": -5.5, "width": 5, "y0": 6.0, "y1": 9.8, "glow": 1.0, "sky": "#cfe4fa"}}
CLASS_ROOM = {"chairs": [], "table": None, "wall": "#eef0ec", "wallDark": "#dadcd6", "mortar": "#cfd2cc", "tile": "#8ab0d8", "tileDark": "#7096c0",
              "stoneBand": None, "floor": "#c9a678", "floorDark": "#a8865a", "ceiling": "#f0f0ec", "window": {"z": -5.5, "width": 6, "y0": 5.0, "y1": 9.8, "glow": 1.0, "sky": "#cfe4fa"}}
GYM_ROOM = {"chairs": [], "table": None, "width": 34, "depth": 24, "height": 13, "wall": "#e6d2a8", "wallDark": "#d0bc92", "mortar": "#c4b088", "tile": "#3a6ac0", "tileDark": "#2c5aa8",
            "tileBand": [3.0, 3.6], "stoneBand": None, "floor": "#d8a868", "floorDark": "#c08c50", "ceiling": "#9aa0a8", "window": {"z": -5.5, "width": 6, "y0": 8.0, "y1": 11.5, "glow": 0.6, "sky": "#1a2440"}}
ROOM_L = {"lights": {"hemi": {"sky": "#eef0f4", "ground": "#8a7a6a", "intensity": 1.6}, "key": {"color": "#fff2dc", "intensity": 2.6, "from": [-0.6, 0.6, 0.6], "shadow": True}},
          "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.2, "intensity": 1.0},
                   "grade": {"saturation": 1.08, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}}
GYM_L = {"lights": {"hemi": {"sky": "#f4f0e8", "ground": "#8a7a6a", "intensity": 1.7}, "key": {"color": "#fff6e8", "intensity": 2.4, "from": [0.3, 0.8, 0.6], "shadow": True}}, "post": ROOM_L["post"]}

SH = {"focus": [0, 0, -8], "extent": 44}
SCENES.update({
    "street":  dict(set="japanStreet", look="DAY_SUN", lookOverrides=J_DAY, shadow=SH),
    "storm":   dict(set="japanStreet", look="DAY_SUN", lookOverrides=J_STORM, shadow=SH),
    "night":   dict(set="japanStreet", setParams={"night": True}, look="DAY_SUN", lookOverrides=J_NIGHT, shadow=SH),
    "dark":    dict(set="japanStreet", setParams={"night": True, "lit": 0.0}, look="DAY_SUN", lookOverrides=J_DARK, shadow=SH),
    "late":    dict(set="japanStreet", look="DAY_SUN", lookOverrides=J_LATE, shadow=SH),
    "home":    dict(set="kitchen", setParams=HOME_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=ROOM_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "class":   dict(set="kitchen", setParams=CLASS_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=ROOM_L, shadow={"focus": [0, 3, -4], "extent": 26}),
    "gym":     dict(set="kitchen", setParams=GYM_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=GYM_L, shadow={"focus": [0, 3, -4], "extent": 30}),
})
def close(x, z, side=1.6, dist=8.8, h=4.9, ty=4.25, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def cface(x, z, side=2.5, dist=12.5, h=5.4, ty=4.4, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wrist(x, z, **kw):
    """close on the left-wrist counter of an actor at (x, z) facing the camera"""
    return cam([x + 1.5, 2.6, z + 0.5], [x + 2.6, 3.3, z + 4.6], push=0.06, **kw)

# ---------------------------------------------------------------- dressing
def at(x, z, yaw, lx, y, lz):
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return [x + lx * c + lz * s, y, z - lx * s + lz * c]
def PHONE(x, z, yaw=0):
    """a phone held out in the right hand (actor plays presentPlate)"""
    return [dict(shape="box", pos=at(x, z, yaw, -1.5, 4.25, 2.15), size=[0.55, 0.95, 0.1], color="#22242a", rotY=yaw, rotX=-15),
            dict(shape="box", pos=at(x, z, yaw, -1.5, 4.25, 2.22), size=[0.45, 0.8, 0.02], color="#8ad0ff", rotY=yaw, rotX=-15, glow=0.6)]
def TORCH(x, z, yaw=0):
    return [dict(shape="cyl", pos=at(x, z, yaw, -1.5, 4.0, 2.2), size=[0.18, 1.0], color="#e8c030", rotX=90, rotY=yaw),
            dict(shape="cyl", pos=at(x, z, yaw, -1.5, 4.0, 2.75), size=[0.26, 0.12], color="#fff6c8", rotX=90, rotY=yaw, glow=3.0)]
def MEGAPHONE(x, z, yaw=0):
    return [dict(shape="cyl", pos=at(x, z, yaw, -0.6, 4.4, 1.2), size=[0.55, 1.3, 0.2], color="#f2f2ee", rotX=90, rotY=yaw),
            dict(shape="cyl", pos=at(x, z, yaw, -0.6, 4.4, 1.9), size=[0.56, 0.1], color="#d8302a", rotX=90, rotY=yaw)]
def FLOOD(y=0.45, z=-60): return {"type": "water", "pos": [0, y, z], "size": [44, 260], "deep": "#3a3a30", "light": "#6a6248", "line": "#8a846e", "lineAmount": 0.22, "foamAmount": 0.1}
def RAIN(c=(0, 9, -12), n=2600, box=(34, 18, 12), op=0.42): return {"type": "rain", "count": n, "box": list(box), "centre": list(c), "length": 1.2, "opacity": op}
def RAINV(heavy=False): return RAIN(n=2000 if heavy else 1400, op=0.36 if heavy else 0.3)
TABLE_JP = [dict(shape="box", pos=[-2, 2.2, -4.5], size=[6, 0.3, 3], color="#b8895a")] + [dict(shape="box", pos=[-2 + sx, 1.05, -4.5 + sz], size=[0.3, 2.1, 0.3], color="#8a6038") for sx in (-2.7, 2.7) for sz in (-1.2, 1.2)] + \
           [dict(shape="cyl", pos=[-3, 2.45, -4.3], size=[0.55, 0.2], color="#f4f2ee"), dict(shape="cyl", pos=[-1, 2.45, -4.6], size=[0.5, 0.35, 0.4], color="#c83a3a"), dict(shape="box", pos=[-0.3, 2.4, -4.0], size=[0.06, 0.06, 1.2], color="#8a5a30")]
HOME_DRESS = FRIDGE + [dict(shape="box", pos=[3, 1.6, -9.8], size=[3.4, 3.2, 2], color="#f0eee8"), dict(shape="cyl", pos=[2.4, 3.55, -9.8], size=[0.6, 0.7], color="#c0c4ca"),
                       dict(shape="box", pos=[8.5, 4.6, -10.6], size=[4.2, 0.2, 0.9], color="#a87a48"), dict(shape="cyl", pos=[7.4, 5.1, -10.6], size=[0.4, 0.8], color="#f07a8a"),
                       dict(shape="box", pos=[-2, 0.03, -4], size=[11, 0.06, 7], color="#6a9a7a"), dict(shape="cyl", pos=[-2, 9.1, -5], size=[0.35, 0.7, 1.0], color="#f6e0a8", glow=0.5),
                       dict(shape="box", pos=[6, 6.5, -10.8], size=[2.2, 2.8, 0.1], color="#f2b8c8"), dict(shape="cyl", pos=[-6, 7.5, -10.8], size=[0.9, 0.12], color="#f4f2ee", rotX=90)]
WOOD, STEEL = "#b8895a", "#7a7e86"
def DESK(x, z): return [dict(shape="box", pos=[x, 2.3, z], size=[2.6, 0.18, 1.7], color=WOOD)] + [dict(shape="box", pos=[x + sx, 1.15, z + sz], size=[0.14, 2.3, 0.14], color=STEEL) for sx in (-1.15, 1.15) for sz in (-0.7, 0.7)]
BOARD = [dict(shape="box", pos=[0, 5.6, -10.8], size=[13, 4.2, 0.2], color="#2f5a44"), dict(shape="box", pos=[0, 3.4, -10.6], size=[13.4, 0.2, 0.5], color="#8a6a48"),
         dict(shape="box", pos=[-3, 6.2, -10.65], size=[3.4, 0.12, 0.05], color="#e8e8e0"), dict(shape="box", pos=[2.5, 5.2, -10.65], size=[4.6, 0.12, 0.05], color="#e8e8e0"),
         dict(shape="cyl", pos=[9.5, 8.6, -10.7], size=[0.9, 0.12], color="#f2f2ee", rotX=90)]
CLASS_DRESS = [p for x in (-6.8, 6.8) for z in (-1.0, -5.0) for p in DESK(x, z)] + BOARD
GYM_DRESS = [dict(shape="box", pos=[0, 3.0, -11.4], size=[18, 6, 1.0], color="#8a2a3a"), dict(shape="box", pos=[0, 1.0, -10.6], size=[20, 2.0, 2.4], color="#a87a48"),
             dict(shape="box", pos=[-13, 7.5, -11.0], size=[0.2, 2.4, 3.2], color="#f4f2ee"), dict(shape="cyl", pos=[-12.4, 6.6, -11.0], size=[0.6, 0.08], color="#f07a2a"),
             dict(shape="box", pos=[13, 7.5, -11.0], size=[0.2, 2.4, 3.2], color="#f4f2ee"), dict(shape="cyl", pos=[12.4, 6.6, -11.0], size=[0.6, 0.08], color="#f07a2a"),
             dict(shape="cyl", pos=[0, 10.8, -11.3], size=[1.0, 0.15], color="#f4f2ee", rotX=90), dict(shape="box", pos=[0, 0.04, -2], size=[0.2, 0.02, 20], color="#f4f2ee")] + \
            [dict(shape="box", pos=[-15 + k * 1.2, 0.6 + (k % 3) * 0.3, -9.5], size=[1.0, 0.25, 0.7], color=["#5aa0e8", "#f2c230", "#f06a8a", "#7ad08a"][k % 4]) for k in range(6)]
DRESS.update({"home": HOME_DRESS, "class": CLASS_DRESS, "gym": GYM_DRESS})
for k in ("street", "storm", "night", "dark", "late"): DRESS.pop(k, None)

# ---------------------------------------------------------------- crowds
JP_HAIR = ["#17120f", "#2a1c14", "#3a2618", "#1c1a1e", "#5a3a24"]
JP_SHIRT = ["#f2f0ea", "#2c3a6a", "#e8a0b0", "#f6d24a", "#7ab8e8", "#8ad0a0", "#f08a5a", "#b08ad8"]
JP = dict(hairs=JP_HAIR, shirts=JP_SHIRT, legs=["#2a2a34", "#3a4a6a", "#6a5a4a", "#c8b48a"])
UNIF = dict(hairs=JP_HAIR, shirts=["#2c3a6a", "#f2f0ea", "#2c3a6a", "#3a4a7a"], legs=["#2a2a34", "#3a3a48"])
def LANE(seed=1, mood="calm", walk=0.5, z1=-14, n=16):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True, **JP)
    return [crowd([-4.5, -60, 4.5, z1], n, "water", 0, 0, seed, **w), crowd([-4.5, -130, 4.5, -62], 12, "water", 0, 0, seed + 3, **w)]
def RUSH(seed=1, z1=-12, n=26):
    """everyone heading up the lane, away from the camera, towards the school"""
    w = dict(mood="panic", walk=1.0, walkDir=180, bothWays=False, run=True, **JP)
    return [crowd([-4.5, -50, 4.5, z1], n, "water", 180, 0, seed, **w), crowd([-4.5, -110, 4.5, -52], 18, "water", 180, 0, seed + 3, **w)]
def CLASSROOM(mood="calm", seed=1, facing=0, n=10):
    return [crowd([-7.5, -10, 7.5, -8], n + 2, "water", facing, 0, seed, mood=mood, **UNIF), crowd([-8, -7.2, -3.6, -6], 4, "water", facing, 0, seed + 2, mood=mood, **UNIF),
            crowd([3.6, -7.2, 8, -6], 4, "water", facing, 0, seed + 4, mood=mood, **UNIF)]
def GYMCROWD(mood="stunned", cheer=0.0, seed=1):
    return [crowd([-14, -9, 14, -6], 22, "water", 0, cheer, seed, mood=mood, **JP), crowd([-14, -5, -4, -1], 8, "water", 30, cheer, seed + 2, mood=mood, **JP),
            crowd([4, -5, 14, -1], 8, "water", -30, cheer, seed + 4, mood=mood, **JP)]
RAIN_L = lambda g=-8: {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": g}
PANIC = lambda g=-10: {"type": "crowd_panic", "at": 0, "dur": "shot", "gain": g}
THUNDER = lambda word=None, at=0: ({"type": "thunder", "word": word} if word is not None else {"type": "thunder", "at": at})
BEEP = lambda word, g=-4: {"type": "click", "word": word, "gain": g}

# ================================================================ 1. the law (lines 1-6)
c = P(1, "この")
S("world", c, "street", [], cam([0, 3, -40], [3, 11, 16], push=0.25), crowds=LANE(1, walk=0.6, z1=-8, n=22), sound="whoosh")
c = P(1, "千文字")
S("wrist", c, "street", [A("yuki", 0, -4, 0, "neutralTalk", look=[0.03, 0.08], talk=False)], wrist(0, -4), crowds=LANE(2), sfx=[BEEP(c), pop(2)])
c = P(2, "手首")
S("green", c, "street", [A("brock_green", 0, -5, 10, "bigHappy", talk=True)], close(0, -5, push=0.06, whip=8), crowds=LANE(3), sfx=[whoosh(), BEEP(P(2, "緑"))])
c = P(2, "黄色")
S("yellow", c, "street", [A("brock_yellow", 0, -5, 10, "neutralTalk", talk=True)], close(0, -5, side=-1.6, push=0.06), crowds=LANE(3), sfx=[pop(0)])
c = P(2, "赤に")
S("red", c, "street", [A("brock", 0, -5, 10, "nervous", faces=[(P(2, "変わる"), "worried")], talk=True)], wrist(0, -5), crowds=LANE(3), sound="hit", sfx=[BEEP(c, -2)])
c = P(3, "ゼロ")
S("zero", c, "class", [A("teacher", 0, -7, 0, "angryTalk", talk=True)], med(0, -7, push=0.22, whip=-8), crowds=CLASSROOM("calm", 4, facing=180), sfx=[{"type": "transition", "at": 0}])
c = P(3, "口は")
S("mouth", c, "class", [A("teacher", 0, -7, 0, "scream", faces=[(P(3, "声は"), "hollowShock")], clips=[("shrugOut", P(3, "声は"))], talk=False)], close(0, -7, push=0.06),
  sfx=[{"type": "pop_soft", "word": P(3, "出ない")}])
c = P(4, "だから")
S("texts", c, "street", [A("yuki", -2, -6, 20, "deadpan", look=[0, 0.08], clips=[HELD("presentPlate")], talk=False), A("brock_yellow", 2.2, -6.4, -20, "smug", look=[0, 0.08], clips=[HELD("presentPlate")], talk=False)],
  med(0, -6.2, side=0.5, dist=12, push=0.22), vfx=[props(*PHONE(-2, -6, 20), *PHONE(2.2, -6.4, -20))], crowds=LANE(5, z1=-16), sfx=[{"type": "click", "word": P(4, "スマホ")}, {"type": "pop_c", "word": P(4, "話す")}])
c = P(5, "ルール")
S("rule", c, "home", [A("grandma", -1.5, -5, 30, "angryTalk", clips=[("pointUp", P(5, "ひとつ"))], talk=True)], med(-1, -5, side=1, dist=11, push=0.22, whip=-8),
  sfx=[{"type": "transition", "at": 0}, {"type": "bell_pop", "word": P(5, "ひとつ")}])
c = P(5, "夜の")
S("rule2", c, "home", [A("grandma", -1.5, -5, 30, "dotSmile", talk=True)], close(-1.5, -5, push=0.06))
c = P(6, "でも")
S("weird", c, "street", [A("yuki", 0, -5, 0, "smug", talk=True)], cface(0, -5, side=-2.5, push=0.2, whip=8), crowds=LANE(6), sfx=[whoosh()])
c = P(6, "使わ")
S("where", c, "late", [], cam([0, 9, -60], [2, 4, 6], push=0.1, rise=6), crowds=LANE(7, walk=0.3), sfx=[{"type": "riser", "at": 0, "lead": 0.5, "gain": -10}])
c = P(6, "誰も")
S("nobody", c, "late", [A("teacher", -2, -6, 20, "worried", clips=[("shrugOut", c)], talk=False), A("mayor", 2.2, -6.4, -20, "blank", clips=[("shrugOut", c)], talk=False)],
  med(0, -6.2, side=0.5, dist=12, push=0.22), crowds=LANE(8, z1=-16), sfx=[pop(2)])

# ================================================================ 2. Yuki (lines 7-13)
c = P(7, "ぼくは")
S("me", c, "street", [A("yuki", 0, -4, 10, "deadpan", faces=[(P(7, "ユキ"), "smug")], clips=[("handUpQuick", P(7, "ユキ"))])], cface(0, -4, side=-3, push=0.22, whip=-8),
  crowds=LANE(9), sound="hit", sfx=[{"type": "bell_pop", "word": P(7, "ユキ")}])
c = P(7, "一日")
S("ten", c, "street", [A("yuki", 0, -4, 0, "deadpan", look=[0.03, 0.08], talk=False)], wrist(0, -4), crowds=LANE(9), sfx=[BEEP(P(7, "10"))])
c = P(8, "おはよう")
S("morning", c, "home", [A("yuki", 1.5, -4, -30, "neutralTalk", talk=True), A("mom", -2.5, -5.5, 40, "dotSmile", talk=False)], med(-0.5, -4.8, side=1.5, dist=12, push=0.2),
  sfx=[{"type": "transition", "at": 0}, pop(2)])
c = P(8, "ごちそう")
S("thanks", c, "home", [A("yuki", 1.5, -2.5, -60, "dotSmile", talk=True)], med(0, -3.5, side=3, dist=11, push=0.2), vfx=[props(*TABLE_JP)], sfx=[pop(0)])
c = P(8, "それだけ")
S("thatsit", c, "home", [A("yuki", 1.5, -2.5, -20, "deadpan", look=[0.04, 0], talk=False)], close(1.5, -2.5, push=0.06), vfx=[props(*TABLE_JP)])
c = P(9, "ブロック")
S("mute", c, "class", [A("brock", -2.5, -3.5, 40, "smug", clips=[("pointUp", P(9, "ミュート"))], talk=True), A("yuki", 2.5, -4, -30, "deadpan", talk=False)], med(0, -3.8, side=0.5, dist=13, push=0.2),
  crowds=CLASSROOM("calm", 11), sound="whoosh", sfx=[{"type": "transition", "at": 0}, {"type": "pop_b", "word": P(9, "ミュート")}])
c = P(9, "今は")
S("class", c, "class", [], cam([0, 4.0, -7], [3, 7.5, 9], push=0.22), crowds=CLASSROOM("cheer", 12, facing=0), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -12}])
c = P(10, "ブロック")
S("stream", c, "street", [A("brock_yellow", 0, -5, 10, "bigHappy", faces=[(P(10, "毎朝"), "laugh")], clips=[HELD("presentPlate")], talk=True)], cface(0, -5, side=2.5, push=0.2, whip=8),
  vfx=[props(*PHONE(0, -5, 10))], crowds=LANE(13, z1=-15), sfx=[whoosh(), {"type": "camera_shutter", "word": P(10, "毎朝")}])
c = P(10, "朝ごはん")
S("redby", c, "street", [A("brock", 0, -5, 10, "bigHappy", faces=[(P(10, "真っ赤"), "hollowShock")], talk=True)], wrist(0, -5), crowds=LANE(13), sfx=[{"type": "pop_b", "word": P(10, "真っ赤")}])
c = P(11, "ママ")
S("mom", c, "home", [A("mom", -1.5, -5, 30, "angryTalk", clips=[("pointUp", P(11, "もっと"))], talk=True)], close(-1.5, -5, side=-1.6, push=0.06, whip=-8), sound="whoosh")
c = P(12, "おばあちゃん")
S("gran", c, "home", [A("grandma", -1.5, -5, 30, "dotSmile", talk=False), A("yuki", 2.5, -4, -40, "blank", talk=False)], med(0.5, -4.5, side=0.5, dist=12, push=0.2), sfx=[pop(0)])
c = P(12, "言わなかった")
S("saying", c, "home", [A("grandma", -1.5, -5, 30, "dotSmile", faces=[(P(12, "たまって"), "happyArcs")], talk=True)], close(-1.5, -5, push=0.06),
  sfx=[{"type": "loading_soft", "word": P(12, "たまって"), "gain": -8}])
c = P(13, "根に")
S("grudge", c, "home", [A("yuki", 2.5, -4, -30, "deadpan", faces=[(P(13, "思って"), "blank")], talk=False)], close(2.5, -4, push=0.06, whip=8), sfx=[whoosh()])

# ================================================================ 3. the typhoon (lines 14-21)
c = P(14, "そして")
S("typhoon", c, "storm", [], cam([0, 6, -40], [-3, 12, 14], push=0.2, shake=TREMBLE(0, 40)), vfx=[RAINV(True)], sound="hit",
  sfx=[{"type": "transition", "at": 0}, RAIN_L(-6), THUNDER(P(14, "台風"))])
c = P(14, "台風")
S("typhoon2", c, "storm", [A("yuki", 0, -5, 0, "worried", look=[0, -0.06], talk=False)], cface(0, -5, push=0.2, shake=TREMBLE(0, 30)), vfx=[RAINV()], sfx=[RAIN_L()])
c = P(15, "町じゅう")
S("allstream", c, "storm", [A("brock_yellow", -2.2, -6, 20, "laugh", clips=[HELD("presentPlate")], talk=True), A("teacher", 2.2, -6.4, -20, "bigHappy", clips=[HELD("presentPlate")], talk=False)],
  med(0, -6.2, side=0.5, dist=12, push=0.22), vfx=[RAINV(), props(*PHONE(-2.2, -6, 20), *PHONE(2.2, -6.4, -20))], crowds=LANE(15, mood="cheer", walk=0.2, z1=-15), sfx=[RAIN_L(), {"type": "camera_shutter", "at": 3}])
c = P(15, "風やばい")
S("wow", c, "storm", [A("brock_yellow", 0, -5, 10, "laugh", clips=[HELD("presentPlate")], talk=True)], close(0, -5, push=0.06), vfx=[RAINV(), props(*PHONE(0, -5, 10))], sfx=[RAIN_L(), {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -12}])
c = P(16, "夜十一時")
S("elevenpm", c, "night", [], cam([0, 4, -40], [3, 9, 14], push=0.25), vfx=[RAINV()], crowds=LANE(16, mood="worried", walk=0.2, z1=-10), sound="whoosh",
  sfx=[{"type": "transition", "at": 0}, RAIN_L(), {"type": "clock_tick", "at": 0, "dur": "shot", "gain": -8}])
c = P(16, "町の")
S("allred", c, "night", [A("teacher", -2.2, -6, 20, "worried", look=[0, 0.08], talk=False), A("mayor", 2.2, -6.4, -20, "nervous", look=[0, 0.08], talk=False)], med(0, -6.2, side=0.5, dist=12, push=0.22),
  vfx=[RAINV()], crowds=LANE(17, mood="worried", walk=0.1, z1=-15), sfx=[RAIN_L()])
c = P(16, "真っ赤")
S("allred2", c, "night", [A("brock", 0, -5, 10, "hollowShock", look=[0.03, 0.08], talk=False)], wrist(0, -5), vfx=[RAINV()], sfx=[RAIN_L(), {"type": "pop_b", "at": 0}])
c = P(17, "十一時")
S("lit", c, "night", [], cam([0, 5, -30], [-2.5, 6, 10], push=0.15), vfx=[RAINV()], crowds=LANE(18, mood="worried", walk=0.1, z1=-12), sfx=[RAIN_L()])
c = P(17, "停電")
S("blackout", c, "dark", [], cam([0, 5, -30], [-2.5, 6, 10], push=0.06, shake=IMPACT(0)), vfx=[RAINV()], crowds=LANE(18, mood="stunned", walk=0, z1=-12), sound="hit",
  sfx=[RAIN_L(), {"type": "click", "at": 0, "gain": 0}, THUNDER(at=4)])
c = P(17, "電波")
S("nosignal", c, "dark", [A("brock", 0, -5, 10, "worried", faces=[(P(17, "止まった"), "hollowShock")], look=[0, 0.08], clips=[HELD("presentPlate")], talk=False)], close(0, -5, push=0.06),
  vfx=[RAINV(), props(*PHONE(0, -5, 10))], sfx=[RAIN_L(), {"type": "loading_anim", "at": 0, "gain": -8}])
c = P(18, "そして")
S("river", c, "dark", [], cam([0, 2, -30], [3, 5, 8], push=0.2, shake=TREMBLE(0, 40)), vfx=[RAINV(True), FLOOD(0.35)], crowds=RUSH(19, z1=-14, n=18), sound="hit",
  sfx=[RAIN_L(-6), {"type": "splash", "at": 2}, PANIC(-8)])
c = P(18, "堤防")
S("levee", c, "dark", [], cam([0, 1.2, -12], [1.5, 2.6, 2], push=0.15, shake=TREMBLE(0, 30)), vfx=[RAINV(True), FLOOD(0.6, -40)], sfx=[RAIN_L(-6), {"type": "splash", "word": P(18, "越えた")}])
c = P(19, "ブロック")
S("brockrun", c, "dark", [A("brock", -1, 2, 180, "angryTalk", clips=[RUN()], to=[-1, -6], talk=False)], track([-1, 4.4, 1], [2.5, 5, 10], [0, 0, -7]), vfx=[RAINV(), FLOOD(0.3)], sfx=[RAIN_L(), whoosh(0)])
c = P(19, "口が")
S("silent", c, "dark", [A("brock", 0, -5, 10, "scream", talk=False)], close(0, -5, push=0.06, shake=IMPACT(3)), vfx=[RAINV(), FLOOD(0.3)], sfx=[RAIN_L()])
c = P(19, "何も")
S("nothing", c, "dark", [A("brock", 0, -5, 10, "hollowShock", look=[0.03, 0.08], talk=False)], wrist(0, -5), vfx=[RAINV(), FLOOD(0.3)], sfx=[RAIN_L(), {"type": "pop_soft", "at": 2}])
c = P(20, "先生")
S("teacher", c, "dark", [A("teacher", 0, -5, -10, "scream", clips=[("armsUp", c)], talk=False)], close(0, -5, side=-1.6, push=0.06, whip=-8), vfx=[RAINV(), FLOOD(0.3)], sfx=[RAIN_L(), whoosh()])
c = P(20, "町長")
S("mayor", c, "dark", [A("mayor", 0, -5, 10, "scream", faces=[(P(20, "同じ"), "hollowShock")], talk=False)], close(0, -5, push=0.06, whip=8), vfx=[RAINV(), FLOOD(0.3), props(*MEGAPHONE(0, -5, 10))],
  sfx=[RAIN_L(), whoosh(), {"type": "pop_soft", "word": P(20, "同じ")}])
c = P(21, "リセット")
S("countdown", c, "dark", [], cam([0, 3, -30], [-3, 7, 10], push=0.25), vfx=[RAINV(True), FLOOD(0.5)], crowds=RUSH(21, z1=-12, n=20), sfx=[RAIN_L(), {"type": "clock_tick", "at": 0, "dur": "shot", "gain": -4}, PANIC(-10)])
c = P(21, "水は")
S("wontwait", c, "dark", [], cam([0, 1.0, -10], [1.0, 2.0, 2], push=0.15, shake=TREMBLE(0, 30)), vfx=[RAINV(True), FLOOD(0.7, -40)], sfx=[RAIN_L(-6), {"type": "riser_fear", "at": 0, "gain": -6}])

# ================================================================ 4. the reframe (lines 22-25)
c = P(22, "ぼくは")
S("look", c, "dark", [A("yuki", 0, -4, 0, "worried", look=[0.03, 0.08], talk=False)], cface(0, -4, push=0.2, whip=-8), vfx=[RAINV(), FLOOD(0.3)], sfx=[RAIN_L(), whoosh()])
c = P(22, "まだ")
S("stillgreen", c, "dark", [A("yuki", 0, -4, 0, "blank", look=[0.03, 0.08], talk=False)], wrist(0, -4), vfx=[RAINV(), FLOOD(0.3)], sfx=[RAIN_L(-10), {"type": "bell_pop", "word": P(22, "緑")}])
c = P(23, "初めて")
S("press", c, "dark", [A("yuki", 0, -4, 0, "blank", look=[0.03, 0.08], clips=[("presentPlate", P(23, "ボタン"))], talk=False)], wrist(0, -4), vfx=[RAINV(), FLOOD(0.3)],
  sfx=[RAIN_L(-10), {"type": "click", "word": P(23, "押した"), "gain": 0}])
c = P(24, "残り")
S("left", c, "dark", [A("yuki", 0, -4, 0, "blank", faces=[(P(24, "530"), "hollowShock")], talk=False)], cam([0, 4.0, -4], [1.2, 4.6, 6], push=0.06, shake=IMPACT(rel(P(24, "530"), c))),
  vfx=[RAINV(), FLOOD(0.3)], sound="hit", sfx=[RAIN_L(-12), {"type": "riser_burst", "word": P(24, "530"), "gain": -4}, {"type": "money", "word": P(24, "530"), "gain": -6}])
c = P(25, "言わなかった")
S("flashback", c, "home", [A("grandma", -1.5, -5, 30, "happyArcs", talk=False)], close(-1.5, -5, push=0.06), sfx=[{"type": "transition", "at": 0}, {"type": "loading_soft", "at": 0, "gain": -10}])
c = P(25, "十五年")
S("fifteen", c, "dark", [A("yuki", 0, -4, 0, "blank", faces=[(P(25, "たまって"), "angryFrown")], talk=False)], cface(0, -4, side=-2.5, push=0.2), vfx=[RAINV(), FLOOD(0.3)], sfx=[RAIN_L()])

# ================================================================ 5. the act (lines 26-31)
c = P(26, "ぼくは")
S("run", c, "dark", [A("yuki", 1, 3, 180, "angryFrown", clips=[RUN()], to=[1, -6], talk=False)], track([1, 4.4, 2], [-2.5, 5, 11], [0, 0, -8]), vfx=[RAINV(True), FLOOD(0.3)], sound="whoosh",
  sfx=[RAIN_L(-6), {"type": "splash", "at": 4, "gain": -6}])
c = P(26, "逃げて")
S("shout1", c, "dark", [A("yuki", 0, -5, 0, "angryTalk", clips=[("castForward", c)], talk=True)], close(0, -5, push=0.06), vfx=[RAINV(True), FLOOD(0.3)], sfx=[RAIN_L(-6)])
c = P(27, "小さ")
S("tiny", c, "dark", [A("yuki", 0, -5, 0, "worried", talk=False)], cam([0, 4, -5], [4, 14, 22], push=0.1), vfx=[RAINV(True), FLOOD(0.3)], sfx=[RAIN_L(-4), THUNDER(at=2)])
c = P(27, "叫んだ")
S("never", c, "dark", [A("yuki", 0, -5, 0, "nervous", look=[0.04, 0.05], talk=False)], close(0, -5, side=-1.6, push=0.06), vfx=[RAINV(True), FLOOD(0.3)], sfx=[RAIN_L()])
c = P(28, "もう")
S("again", c, "dark", [A("yuki", 0, -5, 0, "grittedAngry", talk=False)], cam([0, 4.0, -5], [1.2, 4.6, 5.5], push=0.06, whip=6), vfx=[RAINV(True), FLOOD(0.3)], sfx=[RAIN_L(), {"type": "riser", "at": 0, "lead": 1.0, "gain": -6}])
c = P(28, "丘の")
S("shout2", c, "dark", [A("yuki", 0, -5, 0, "scream", clips=[("castUpBoth", c)], talk=True)], cface(0, -5, push=0.2, shake=IMPACT(2)), vfx=[RAINV(True), FLOOD(0.3)], sound="hit", sfx=[RAIN_L()])
c = P(29, "ドアが")
S("door1", c, "dark", [A("mom", -4.2, -10, 90, "hollowShock", clips=[WALK()], to=[-2.5, -10], talk=False)], cam([-3, 4, -10], [2, 5, 2], push=0.2), vfx=[RAINV(), FLOOD(0.3)],
  sfx=[RAIN_L(), {"type": "pop_c", "word": P(29, "開いた")}])
c = P(29, "またひとつ")
S("door2", c, "dark", [A("teacher", 4.2, -9, -90, "worried", clips=[WALK()], to=[2.5, -9], talk=False), A("grandma", -4.2, -13, 90, "worried", clips=[WALK()], to=[-2.8, -13], talk=False)],
  cam([0, 4, -11], [-2, 5, 2], push=0.2), vfx=[RAINV(), FLOOD(0.3)], sfx=[RAIN_L(), pop(0), pop(8)])
c = P(29, "そして")
S("everyone", c, "dark", [], cam([0, 3, -30], [3, 8, 6], push=0.25), vfx=[RAINV(), FLOOD(0.3)], crowds=RUSH(29, z1=-8, n=30), sound="whoosh", sfx=[RAIN_L(), PANIC(-8)])
c = P(30, "ブロック")
S("brockjoins", c, "dark", [A("yuki", 1.5, -5, -20, "angryTalk", talk=False), A("brock", -4, 1, 150, "angryFrown", clips=[RUN()], to=[-1.6, -4.6], talk=False)], med(0, -5, side=0.5, dist=12, push=0.2),
  vfx=[RAINV(), FLOOD(0.3)], sfx=[RAIN_L(), {"type": "splash", "at": 3, "gain": -8}])
c = P(30, "懐中")
S("torch", c, "dark", [A("brock", 0, -5, -10, "angryFrown", clips=[HELD("presentPlate")], talk=False)], close(0, -5, push=0.06), vfx=[RAINV(), FLOOD(0.3), props(*TORCH(0, -5, -10))],
  sfx=[RAIN_L(), {"type": "click", "word": P(30, "懐中"), "gain": -2}])
c = P(31, "ぼくが")
S("team1", c, "dark", [A("yuki", 0, -5, 10, "angryTalk", clips=[("castForward", c)], talk=True)], close(0, -5, side=-1.6, push=0.06, whip=-8), vfx=[RAINV(), FLOOD(0.3)], sfx=[RAIN_L(), whoosh()])
c = P(31, "ブロック")
S("team2", c, "dark", [A("brock", 0, -5, -10, "angryFrown", clips=[HELD("presentPlate")], talk=False)], close(0, -5, push=0.06, whip=8), vfx=[RAINV(), FLOOD(0.3), props(*TORCH(0, -5, -10))], sfx=[RAIN_L(), whoosh()])
c = P(31, "通りから")
S("streets", c, "dark", [A("yuki", 1.2, 2, 180, "angryTalk", clips=[RUN()], to=[1.2, -8], talk=True), A("brock", -1.4, 3, 180, "angryFrown", clips=[RUN()], to=[-1.4, -7], talk=False)],
  track([0, 4.4, 1], [3, 5.5, 11], [0, 0, -9]), vfx=[RAINV(), FLOOD(0.3)], crowds=RUSH(31, z1=-16, n=20), sfx=[RAIN_L(), {"type": "splash", "at": 6, "gain": -8}])
c = P(31, "四十分")
S("forty", c, "dark", [], cam([0, 2, -40], [4, 16, 14], push=0.2), vfx=[RAINV(), FLOOD(0.3)], crowds=RUSH(32, z1=-6, n=30), sfx=[RAIN_L(), {"type": "clock_tick", "at": 0, "dur": "shot", "gain": -6}])

# ================================================================ 6. midnight and the coda (lines 32-36)
c = P(32, "真夜中")
S("gym", c, "gym", [], cam([0, 4, -6], [3, 9, 14], push=0.25), crowds=GYMCROWD("worried", 0, 33), sound="whoosh", sfx=[{"type": "transition", "at": 0}, {"type": "clock_tick", "at": 0, "dur": "shot", "gain": -6}])
c = P(32, "一斉")
S("reset", c, "gym", [], cam([0, 4.5, -6], [-2, 6, 9], push=0.22, shake=IMPACT(rel(P(32, "リセット"), c))), crowds=GYMCROWD("cheer", 0.5, 34), sound="hit",
  sfx=[{"type": "bell_pop", "word": P(32, "リセット")}, {"type": "crowd_cheer", "word": P(32, "リセット"), "dur": "shot", "gain": -2}])
c = P(33, "ブロック")
S("first", c, "gym", [A("brock_green", -2, -3, 40, "nervous", talk=False), A("yuki", 2.2, -3.4, -40, "deadpan", talk=False)], med(0, -3.2, side=0.5, dist=13, push=0.2), crowds=GYMCROWD("cheer", 0.2, 35),
  sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -14}])
c = P(33, "ありがと")
S("thanks", c, "gym", [A("brock_green", -2, -3, 30, "smug", faces=[(P(33, "ミュート"), "happyArcs")], talk=True)], close(-2, -3, side=-1.6, push=0.06))
c = P(33, "それから")
S("yuki", c, "gym", [A("brock_green", -2, -3, 30, "nervous", look=[0.05, 0.03], faces=[(P(33, "ユキ"), "dotSmile")], talk=True)], close(-2, -3, side=-1.2, push=0.06), sfx=[{"type": "pop_soft", "word": P(33, "ユキ"), "gain": 2}])
c = P(34, "使った")
S("next", c, "street", [A("yuki", 0, -4, 0, "deadpan", look=[0.03, 0.08], talk=False)], wrist(0, -4), crowds=LANE(36), sfx=[{"type": "transition", "at": 0}, BEEP(P(34, "3万"))])
c = P(34, "まだ")
S("millions", c, "street", [A("yuki", 0, -4, 10, "smug", talk=False)], cface(0, -4, side=-2.5, push=0.2), crowds=LANE(37), sfx=[{"type": "money", "word": P(34, "500"), "gain": -6}])
c = P(35, "だから")
S("talkmore", c, "street", [A("yuki", 1.8, -5, -30, "bigHappy", talk=True), A("brock_green", -2.2, -5.5, 30, "blank", faces=[(P(35, "多く"), "laugh")], talk=False)], med(-0.2, -5.2, side=0.5, dist=12, push=0.2),
  crowds=LANE(38, z1=-15), sound="whoosh")
c = P(36, "ママ")
S("momend", c, "home", [A("mom", -1.5, -5, 30, "dotSmile", talk=False), A("yuki", 2.5, -4, -40, "bigHappy", talk=True)], med(0.5, -4.5, side=0.5, dist=12, push=0.2), sfx=[{"type": "transition", "at": 0}])
c = P(36, "ユキ")
S("quiet", c, "home", [A("mom", -1.5, -5, 30, "angryTalk", faces=[(P(36, "して"), "laugh")], clips=[("pointUp", P(36, "静か"))], talk=True)], close(-1.5, -5, push=0.06),
  sfx=[{"type": "pop_b", "word": P(36, "静か")}])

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
story = {"audio": "audio/word-budget.ja.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
