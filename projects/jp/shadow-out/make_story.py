"""Writes story.json for 「影が夜に家出する世界🌙」 (shadow-out, video #6, Japanese narration).
usage: python projects/jp/shadow-out/make_story.py   (run from the studio folder)
Cues: P(line, prefix) = first caption phrase of script line `line` starting with `prefix` (chunks.txt).
WD(phrase) / UF(fraction) inside a shot are resolved to local frames at the end; F(n) = a clip at local frame n.
Shadows are the cast's sh_* doubles; a shadow attached to its owner stands right behind them (z - 0.7)."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks
J_DAY = json.loads(json.dumps(DAY)); J_DAY["sky"]["cloudCover"] = 0.3; J_DAY["post"]["grade"]["saturation"] = 1.12
NIGHT_POST = {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.36, "radius": 0.7, "threshold": 0.88}, "ao": {"radius": 1.2, "intensity": 1}, "grade": {"saturation": 1.08, "contrast": 1.02, "lift": [0, 0, 0.012], "gain": [0.97, 1.0, 1.06], "gamma": 1, "vignette": 0}}
NIGHT = {"sky": {"top": "#0a1230", "horizon": "#28345e", "gradientHeight": 0.5, "haze": "#34406a", "hazeHeight": 0.08, "cloudLight": "#4a5a88", "cloudDark": "#141c38", "cloudCover": 0.4, "cloudScale": 1.2, "cloudSeed": 3},
         "fog": {"color": "#202c50", "density": 0.009}, "post": NIGHT_POST,
         "lights": {"hemi": {"sky": "#7a86c0", "ground": "#2a2a3a", "intensity": 1.5}, "key": {"color": "#dce4ff", "intensity": 2.2, "from": [0.4, 0.7, 0.7], "shadow": True}}}
NEWMOON = {"sky": {"top": "#04050c", "horizon": "#121628", "gradientHeight": 0.5, "haze": "#1a1e34", "hazeHeight": 0.08, "cloudLight": "#2a2e48", "cloudDark": "#0a0c18", "cloudCover": 0.2, "cloudScale": 1.2, "cloudSeed": 6},
           "fog": {"color": "#121830", "density": 0.011}, "post": {**NIGHT_POST, "exposure": 0.95},
           "lights": {"hemi": {"sky": "#6a74a8", "ground": "#22222e", "intensity": 1.35}, "key": {"color": "#c8d2ff", "intensity": 1.9, "from": [0.4, 0.7, 0.7], "shadow": True}}}
DAWN = {"sky": {"top": "#5a6eb0", "horizon": "#f6b088", "gradientHeight": 0.45, "haze": "#f8c8a0", "hazeHeight": 0.08, "cloudLight": "#ffd8c0", "cloudDark": "#8a7aa0", "cloudCover": 0.35, "cloudScale": 1.2, "cloudSeed": 4},
        "fog": {"color": "#e8c4b4", "density": 0.006}, "post": {**NIGHT_POST, "exposure": 1.0, "grade": {**NIGHT_POST["grade"], "gain": [1.04, 0.99, 0.95]}},
        "lights": {"hemi": {"sky": "#e8cfc8", "ground": "#6a5a58", "intensity": 1.3}, "key": {"color": "#ffc8a0", "intensity": 2.8, "from": [0.55, 0.3, 0.7], "shadow": True}}}
ROOM = {"chairs": [], "table": None, "wall": "#c8d2e6", "wallDark": "#b0bad0", "mortar": "#aab4ca", "tile": "#8aa0c8", "tileDark": "#7488b4",
        "stoneBand": None, "floor": "#b08a62", "floorDark": "#906c48", "ceiling": "#d8dce8", "window": {"z": -5.5, "width": 5, "y0": 5.0, "y1": 9.6, "glow": 0.25, "sky": "#101a3a"}}
ROOM_L = {"lights": {"hemi": {"sky": "#8a96c8", "ground": "#3a3448", "intensity": 1.3}, "key": {"color": "#ffd6a8", "intensity": 2.2, "from": [0.5, 0.6, 0.7], "shadow": True}},
          "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.2, "intensity": 1.0}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0.01], "gain": [0.98, 1, 1.04], "gamma": 1, "vignette": 0}}}
CLASS_ROOM = {"chairs": [], "table": None, "wall": "#eef0ec", "wallDark": "#dadcd6", "mortar": "#cfd2cc", "tile": "#8ab0d8", "tileDark": "#7096c0",
              "stoneBand": None, "floor": "#c9a678", "floorDark": "#a8865a", "ceiling": "#f0f0ec", "window": {"z": -5.5, "width": 6, "y0": 5.0, "y1": 9.8, "glow": 1.0, "sky": "#cfe4fa"}}
DAY_ROOM_L = {"lights": {"hemi": {"sky": "#eef0f4", "ground": "#8a7a6a", "intensity": 1.6}, "key": {"color": "#fff2dc", "intensity": 2.6, "from": [-0.6, 0.6, 0.6], "shadow": True}}, "post": ROOM_L["post"]}
EVE_ROOM = {**CLASS_ROOM, "wall": "#efe4cc", "wallDark": "#dccfb4", "mortar": "#d4c6aa", "tile": "#9cc4b0", "tileDark": "#86b09c", "window": {**CLASS_ROOM["window"], "sky": "#f2b48a", "glow": 0.8}}
EVE_L = {"lights": {"hemi": {"sky": "#f2dcc8", "ground": "#8a6a58", "intensity": 1.45}, "key": {"color": "#ffd2a8", "intensity": 2.4, "from": [-0.6, 0.5, 0.6], "shadow": True}}, "post": ROOM_L["post"]}
SH = {"focus": [0, 0, -8], "extent": 44}
SCENES.update({
    "night":  dict(set="japanStreet", setParams={"night": True}, look="DAY_SUN", lookOverrides=NIGHT, shadow=SH),
    "dark":   dict(set="japanStreet", setParams={"night": True, "lit": 0.35}, look="DAY_SUN", lookOverrides=NEWMOON, shadow=SH),
    "dawn":   dict(set="japanStreet", look="DAY_SUN", lookOverrides=DAWN, shadow=SH),
    "room":   dict(set="kitchen", setParams=ROOM, look="INTERIOR_NEUTRAL", lookOverrides=ROOM_L, shadow={"focus": [-4, 3, -4], "extent": 26}),
    "class":  dict(set="kitchen", setParams=CLASS_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=DAY_ROOM_L, shadow={"focus": [0, 3, -4], "extent": 26}),
    "home":   dict(set="kitchen", setParams=EVE_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=EVE_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
})
def close(x, z, side=1.6, dist=8.8, h=4.9, ty=4.25, y=0, **kw): return cam([x, ty + y, z], [x + side, h + y, z + dist], **kw)
def med(x, z, side=3.0, dist=12.0, h=4.5, ty=4.0, y=0, **kw): return cam([x, ty + y, z], [x + side, h + y, z + dist], **kw)
def WD(i): return {"W": i}
def UF(x): return {"U": x}
def F(n): return -1000 - n
def LIFT(*keys): return [{"f": k[0], "y": round(k[1], 3), **({"ease": k[2]} if len(k) > 2 else {})} for k in keys]

# ---------------------------------------------------------------- dressing
def at(x, z, yaw, lx, y, lz):
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return [x + lx * c + lz * s, y, z - lx * s + lz * c]
BED = [dict(shape="box", pos=[-4, 0.7, -6], size=[7, 1.4, 4.2], color="#8a6a4a"), dict(shape="box", pos=[-4, 1.55, -6], size=[6.8, 0.4, 4.0], color="#f2f0ea"),
       dict(shape="box", pos=[-2.6, 1.85, -6], size=[4.0, 0.25, 4.1], color="#3a6ab8"), dict(shape="box", pos=[-6.6, 1.95, -6], size=[1.4, 0.5, 2.2], color="#f6f4ee"),
       dict(shape="box", pos=[-7.6, 2.4, -6], size=[0.3, 3.2, 4.2], color="#6a4a32")]
DESKLAMP = [dict(shape="box", pos=[5, 2.4, -8.6], size=[3.6, 0.2, 2], color="#b8895a"), dict(shape="box", pos=[5, 1.2, -8.6], size=[3.4, 2.4, 1.8], color="#9a6e44"),
            dict(shape="cyl", pos=[6, 3.4, -8.6], size=[0.08, 2.0], color="#3a3a40"), dict(shape="cyl", pos=[6, 4.4, -8.4], size=[0.35, 0.5, 0.2], color="#fff0c8", glow=2.0),
            dict(shape="box", pos=[3.4, 6, -10.8], size=[2.2, 2.8, 0.1], color="#4a6aa8")]
DESK = lambda x, z: [dict(shape="box", pos=[x, 2.3, z], size=[2.6, 0.18, 1.7], color="#b8895a")] + [dict(shape="box", pos=[x + sx, 1.15, z + sz], size=[0.14, 2.3, 0.14], color="#7a7e86") for sx in (-1.15, 1.15) for sz in (-0.7, 0.7)]
BOARD = [dict(shape="box", pos=[0, 5.6, -10.8], size=[13, 4.2, 0.2], color="#2f5a44"), dict(shape="box", pos=[0, 3.4, -10.6], size=[13.4, 0.2, 0.5], color="#8a6a48")]
DRESS.update({"room": BED + DESKLAMP, "class": [p for x in (-6.8, 6.8) for z in (-1.0, -5.0) for p in DESK(x, z)] + BOARD, "home": FRIDGE})
for k in ("night", "dark", "dawn"): DRESS.pop(k, None)
CLUB = [dict(shape="box", pos=[sx, 7.4, z], size=[0.9, 0.9, 0.9], color=c, glow=2.2) for sx, z, c in ((-5.5, -10, "#ff4aa8"), (5.5, -14, "#4ad8ff"), (-5.5, -18, "#b06aff"), (5.5, -6, "#ffd24a"))] + \
       [dict(shape="cyl", pos=[sx, 3.6, z], size=[0.12, 7.2], color="#3a3a40") for sx, z in ((-5.5, -10), (5.5, -14), (-5.5, -18), (5.5, -6))]
def BROOM(x, z, yaw=0): return [dict(shape="cyl", pos=at(x, z, yaw, -1.4, 2.4, 1.2), size=[0.1, 4.2], color="#a87a48", rotX=30, rotY=yaw), dict(shape="box", pos=at(x, z, yaw, -1.4, 0.4, 2.2), size=[1.2, 0.6, 0.3], color="#d8b860", rotY=yaw)]
def TORCH(x, z, yaw=0): return [dict(shape="cyl", pos=at(x, z, yaw, -1.5, 4.0, 2.2), size=[0.18, 1.0], color="#2a2a30", rotX=90, rotY=yaw),
                                dict(shape="cyl", pos=at(x, z, yaw, -1.5, 4.6, 7.0), size=[0.2, 9.0, 1.6], color="#fff6c8", rotX=-96, rotY=yaw, glow=1.4, opacity=0.25)]
def PHONE(x, z, yaw=0, screen="#e8f0ff"):
    return [dict(shape="box", pos=at(x, z, yaw, -1.5, 4.25, 2.15), size=[0.55, 0.95, 0.1], color="#22242a", rotY=yaw, rotX=-15),
            dict(shape="box", pos=at(x, z, yaw, -1.5, 4.25, 2.22), size=[0.45, 0.8, 0.02], color=screen, rotY=yaw, rotX=-15, glow=0.4)]
def CHARMS(x0, y0, z0, n=5): return [dict(shape="box", pos=[x0 + k * 0.4, y0 + k * 0.3, z0 - k * 0.2], size=[0.5, 0.9, 0.04], color="#f8f4e8", vel=[0.06 * (k - 2), 0.08, -0.3], spin=6 + k) for k in range(n)]
CLOCK = [dict(shape="cyl", pos=[-6.6, 3.2, -9], size=[0.14, 6.4], color="#5a5e64"), dict(shape="cyl", pos=[-6.6, 6.6, -9], size=[0.9, 0.3], color="#f2f2ee", rotX=90)]

# ---------------------------------------------------------------- shadows, crowds, effects
INK = ["#1e1b36"]; INKH = ["#2c2850"]
def SHADOWS(seed=1, area=(-5, -60, 5, -10), n=22, walk=0.6, mood="cheer", run=False, cheer=0.2, facing=0, walkDir=0, both=True):
    return [crowd(list(area), n, "water", facing, cheer, seed, mood=mood, walk=walk, walkDir=walkDir, bothWays=both, run=run, skins=INK, hairs=INKH, shirts=INK, legs=INK)]
EATER = lambda **kw: {"type": "dragon", "palette": "shadow", "centre": [0, 22, -50], "length": 70, "radius": 2.6, "amp": 8, "speed": 0.7, **kw}
FOG = lambda z=-20, op=0.5: [{"type": "steam", "pos": [-12 + k * 6, 4, z - (k % 2) * 8], "count": 14, "spread": 8, "rise": 6, "size": 10, "color": "#f2e6dc", "opacity": op} for k in range(5)]
INKPUFF = lambda pos, at=0: {"type": "steam", "pos": list(pos), "count": 10, "spread": 1.2, "rise": 2.5, "size": 2.2, "color": "#0e0c18", "opacity": 0.55}
WHOOSH_L = lambda g=-10: {"type": "whoosh_air", "at": 0, "gain": g}
def Y(x, z, yaw=0, face="deadpan", **kw): return A("yuki", x, z, yaw, face, **kw)
def SY(x, z, yaw=0, face="deadpan", **kw): return A("sh_yuki", x, z, yaw, face, **kw)

# ================================================================ 1. the law (lines 1-5)
c = P(1, "この")
S("world", c, "night", [A("sh_town", 1.5, -8, 180, "happyArcs", path=[{"u": 0, "pos": [1.5, -8]}, {"u": 1, "pos": [1.5, -14]}], clips=[WALK()])], cam([0, 3.5, -16], [3, 7, 10], push=0.2, rise=1),
  crowds=SHADOWS(1), sound="whoosh", sfx=[pop(WD(P(1, "家出")))])
c = P(1, "影が")
S("slip", c, "night", [A("police", -1, -6, 15, "blank", talk=False), A("sh_police", -1, -6.7, 15, "smug", path=[{"u": 0, "pos": [-1, -6.7]}, {"u": 1, "pos": [2.6, -7.4]}], clips=[WALK()])],
  med(0.2, -6.5, side=2, push=0.18), vfx=[INKPUFF([-1, 0.5, -6.7])], sfx=[{"type": "whoosh_quick", "at": 2}])
c = P(2, "十二時")
S("midnight", c, "night", [], cam([0, 8, -20], [1.5, 4, 4], push=0.12), vfx=[{"type": "skyText", "text": "0:00", "pos": [0, 9, -18], "height": 4, "color": "#ffd86a", "appear": 0}],
  sfx=[{"type": "clock_tick", "at": 0, "gain": -2}])
c = P(2, "影は")
S("feet", c, "night", [A("mom", 0, -6, 10, "dotSmile", talk=False), A("sh_mom", 0, -6.7, 10, "happyArcs", path=[{"u": 0, "pos": [0, -6.7]}, {"u": 1, "pos": [3.2, -8.5]}], clips=[WALK()])],
  cam([1.2, 3.2, -7], [3, 3.6, 4.5], push=0.1), vfx=[INKPUFF([0.4, 0.4, -6.8])], sfx=[pop(WD(P(2, "するり")))])
c = P(2, "町へ")
S("outtown", c, "night", [A("sh_mom", -1.5, -8, 180, "happyArcs", path=[{"u": 0, "pos": [-1.5, -8]}, {"u": 1, "pos": [-1.5, -14]}], clips=[WALK()]), A("sh_pip", 1.0, -8.5, 180, "bigHappy", path=[{"u": 0, "pos": [1, -8.5]}, {"u": 1, "pos": [1, -15]}], clips=[RUN()])],
  cam([0, 3.5, -14], [1, 5, 2], push=0.15), crowds=SHADOWS(2), sfx=[whoosh()])
c = P(3, "ブロック")
S("club", c, "night", [A("sh_brock", 0, -8, 0, "bigHappy", clips=[("cheerLoop", F(0))])], close(0, -8, side=1.4, push=0.05, whip=7), vfx=[props(*CLUB)],
  crowds=SHADOWS(3, (-5, -20, 5, -10), 26, walk=0, cheer=0.9), sfx=[whoosh(), {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -10}])
c = P(3, "ママ")
S("sweep", c, "night", [A("sh_mom", 0, -7, 20, "happyArcs", path=[{"u": 0, "pos": [-1.5, -7]}, {"u": 0.5, "pos": [1, -7.5]}, {"u": 1, "pos": [-1, -8]}], clips=[WALK()])],
  med(0, -7.5, side=2.5, push=0.15), vfx=[props(*BROOM(0, -7, 20))], sfx=[{"type": "loading_soft", "at": 0, "gain": -10}, pop(WD(P(3, "掃除")))])
c = P(4, "ルール")
S("rule", c, "room", [Y(-1, -3, 10, "angryTalk", faces=[(P(4, "夜明け"), "neutralTalk")], clips=[("pointUp", P(4, "夜明け"))])], close(-1, -3, push=0.06), sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(4, "帰って")
S("dawnrun", c, "dawn", [A("sh_town", -1.5, -14, 0, "worried", path=[{"u": 0, "pos": [-1.5, -14]}, {"u": 1, "pos": [-1.5, -7]}], clips=[RUN()])], cam([0, 3.5, -8], [2, 4.5, 6], push=0.1),
  crowds=SHADOWS(4, (-5, -50, 5, -12), 20, walk=1.0, run=True, facing=0, walkDir=0, both=False, mood="worried"), sfx=[whoosh()])
c = P(5, "でも")
S("weird", c, "room", [Y(0, -3, -10, "smug", look=[0.03, 0])], close(0, -3, side=-1.4, push=0.06, whip=-7), sfx=[whoosh()])
c = P(5, "新月")
S("newmoon", c, "dark", [], cam([0, 30, -120], [2, 4, 0], push=0.1), crowds=SHADOWS(5), sfx=[{"type": "riser_fear", "at": 0, "gain": -12}])
c = P(5, "影たち")
S("early", c, "dark", [A("sh_town", 0.5, -14, 0, "nervous", path=[{"u": 0, "pos": [0.5, -14]}, {"u": 1, "pos": [0.5, -7.5]}], clips=[RUN()])], cam([0.5, 4, -9], [2.5, 4.6, 4], push=0.1),
  crowds=SHADOWS(6, (-5, -50, 5, -12), 18, walk=1.0, run=True, walkDir=0, both=False, mood="worried"), sfx=[pop(WD(P(5, "早く")))])

# ================================================================ 2. Yuki and his shadow (lines 6-10)
c = P(6, "ぼくは")
S("yuki", c, "room", [Y(0, -3, 0, "neutralTalk", faces=[(P(6, "ユキ"), "deadpan")]), SY(1.2, -4.4, -10, "deadpan", look=[-0.04, 0])], med(0.4, -3.6, side=1.5, push=0.18), sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(6, "ぼくの")
S("myshadow", c, "room", [SY(1.2, -4.4, -10, "deadpan", faces=[(P(6, "一度も"), "happyArcs")])], close(1.2, -4.4, side=1.2, push=0.05), sfx=[pop(0)])
c = P(6, "家出")
S("window", c, "night", [], cam([0, 3, -20], [-7, 9, -2], push=0.15), crowds=SHADOWS(7), vfx=[props(dict(shape="box", pos=[-9.6, 7.0, -4], size=[0.1, 2.0, 2.4], color="#ffd890", glow=1.2))])
c = P(7, "毎晩")
S("bed", c, "room", [Y(-1.0, -5.6, 0, "deadpan", lift=1.95, roll=90, talk=False), SY(-1.0, -7.0, 0, "happyArcs", lift=2.9, roll=90)], cam([-5.4, 2.6, -6], [-4.2, 3.8, 1.2], push=0.1),
  sfx=[{"type": "clock_tick", "at": 0, "gain": -10}])
c = P(7, "ぼくと")
S("bedclose", c, "room", [Y(-1.0, -5.6, 0, "deadpan", lift=1.95, roll=90, talk=False), SY(-1.0, -7.0, 0, "dotSmile", lift=2.9, roll=90)], cam([-5.6, 2.6, -6], [-5.0, 3.2, -1.8], push=0.05))
c = P(8, "ブロック")
S("brock", c, "class", [A("brock", 0, -4, -10, "smug", faces=[(P(8, "引きこもり"), "laugh")], clips=[("pointUp", P(8, "引きこもり"))], talk=[P(8, "ぼくの"), P(8, "呼ぶ")])], close(0, -4, side=-1.4, push=0.05),
  crowds=[crowd([-7.5, -10, 7.5, -8], 12, "water", 0, 0, 8, mood="cheer")], sound="whoosh", sfx=[{"type": "transition", "at": 0}, pop(WD(P(8, "引きこもり")))])
c = P(8, "今は")
S("class", c, "class", [Y(0, -3, 0, "deadpan", talk=False)], cam([0, 4.2, -5], [3, 6.5, 9], push=0.2), crowds=[crowd([-7.5, -10, 7.5, -8], 12, "water", 0, 0.3, 9, mood="cheer"), crowd([-8, -7.2, -3.6, -6], 4, "water", 0, 0.5, 10, mood="cheer")],
  sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -14}])
c = P(9, "おばあちゃん")
S("grandma", c, "home", [A("grandma", -3, -4, 25, "dotSmile", talk=True)], med(-3, -4, side=2.5, push=0.2), sfx=[{"type": "transition", "at": 0}])
c = P(9, "離れない")
S("saying", c, "home", [A("grandma", -3, -4, 25, "neutralTalk", faces=[(P(9, "強い"), "smug")], clips=[("pointUp", P(9, "強い"))], talk=True)], close(-3, -4, side=1.8, push=0.05))
c = P(10, "ただの")
S("comfort", c, "room", [Y(0, -3, -20, "deadpan", look=[0.04, 0], talk=False), SY(1.2, -4.4, -20, "deadpan", look=[0.04, 0])], close(0.4, -3.4, side=-1.6, push=0.05), sfx=[pop(WD(P(10, "思ってた")))])

# ================================================================ 3. the shadow eater (lines 11-17)
c = P(11, "そして")
S("dark", c, "dark", [], cam([0, 4, -40], [3, 6, 8], push=0.2), crowds=SHADOWS(11, n=30), sound="whoosh", sfx=[{"type": "transition", "at": 0}, {"type": "riser_fear", "at": 0, "gain": -6}])
c = P(11, "真っ暗")
S("sky", c, "dark", [], cam([0, 40, -100], [0, 4, 2], push=0.1), crowds=SHADOWS(12))
c = P(12, "山から")
S("descend", c, "dark", [], cam([0, 18, -90], [2, 5, 6], push=0.1, shake=TREMBLE(0, 40)), vfx=[EATER(centre=[0, 40, -170], appear=0, radius=4, length=110, amp=12)], crowds=SHADOWS(13), sound="hit", sfx=[{"type": "thunder", "at": 2, "gain": -6}])
c = P(12, "竜みたい")
S("eater", c, "dark", [], cam([0, 20, -40], [4, 4, 4], push=0.1), vfx=[EATER(centre=[0, 24, -60], radius=3.2)], crowds=SHADOWS(14, mood="panic", walk=1.0, run=True), sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -12}])
c = P(12, "影喰い")
S("yukisees", c, "room", [Y(-3, -4.6, -60, "hollowShock", talk=False)], cam([-3, 4.3, -4.6], [3, 5, 0.5], push=0.08), sound="hit", sfx=[{"type": "camera_shutter", "at": 0, "gain": -6}])
c = P(13, "遊んで")
S("swoop", c, "dark", [A("sh_town", 0, -10, 0, "scream", path=[{"u": 0, "pos": [0, -10]}, {"u": 1, "pos": [0, -4]}], clips=[RUN()])], cam([0, 6, -14], [3, 4, 6], push=0.05, shake=IMPACT(6)),
  vfx=[EATER(centre=[0, 12, -50], charge=[0, 40, [0, 6, -24]], radius=2.8)], crowds=SHADOWS(15, mood="panic", walk=1.0, run=True, walkDir=0, both=False), sfx=[whoosh(), {"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -8}])
c = P(13, "ひとつ")
S("gulp", c, "dark", [A("sh_town", 0, -16, 0, "scream", lift=LIFT((0, 0), (UF(1), 9, "in")), roll=30, clips=[("armsUp", F(0))])], cam([0, 7, -16], [4, 4, -2], push=0.05),
  vfx=[EATER(centre=[0, 10, -40], radius=2.6, length=60)], sfx=[pop(UF(0.8), gain=4), {"type": "hiss", "at": 0, "gain": -10}])
c = P(14, "影を")
S("selfie", c, "night", [A("pip", 0, -6, 0, "bigHappy", faces=[(P(14, "写真"), "hollowShock")], clips=[HELD("presentPlate")], talk=False)], close(0, -6, push=0.05), vfx=[props(*PHONE(0, -6, 0))], sfx=[{"type": "camera_shutter", "at": 3}])
c = P(14, "写らなく")
S("photo", c, "night", [], cam([-1.5, 4.25, -3.85], [-1.4, 4.6, -1.3], push=0.06),
  vfx=[props(*PHONE(0, -6, 0)), {"type": "skyText", "text": "？？？", "pos": [-1.5, 4.3, -3.75], "height": 0.22, "color": "#3a3a48", "billboard": False}], sound="hit")
c = P(15, "おまわり")
S("torch", c, "dark", [A("police", 1.5, -4, 180, "angryFrown", clips=[HELD("presentPlate")], talk=False)], cam([1.5, 4.6, -4], [5, 5, 6], push=0.12), vfx=[props(*TORCH(1.5, -4, 180)), EATER(centre=[0, 14, -40])], sfx=[{"type": "click", "at": 2}])
c = P(15, "影喰いは")
S("grows", c, "dark", [], cam([0, 16, -30], [2, 2, 4], push=0.0, shake=TREMBLE(0, 40)), vfx=[EATER(centre=[0, 16, -40], radius=3.0), EATER(centre=[0, 18, -46], radius=4.4, appear=10)], sound="hit", sfx=[{"type": "riser_burst", "at": 0, "gain": -6}])
c = P(16, "宮司")
S("charms", c, "dark", [A("priest", 0, -4, 180, "angryTalk", clips=[("castForward", F(2))], talk=False)], cam([0, 4.5, -4], [3.5, 5, 6], push=0.12), vfx=[props(*CHARMS(-0.6, 4.6, -5.5))], sfx=[whoosh(2)])
c = P(16, "燃えて")
S("burn", c, "dark", [], cam([0, 7, -16], [2, 5, -6], push=0.08), vfx=[{"type": "flame", "pos": [x, 6 + k * 0.6, -15 - k], "size": 0.6, "light": 3 if k == 0 else 0} for k, x in enumerate((-1.5, 0.2, 1.6))] + [EATER(centre=[0, 12, -40])],
  sfx=[{"type": "fire", "at": 0, "dur": "shot", "gain": -6}])
c = P(17, "ブロック")
S("chase", c, "dark", [A("brock", 0, -4, 180, "scream", path=[{"u": 0, "pos": [0, -4]}, {"u": 1, "pos": [0, -14]}], clips=[RUN()], talk=False),
                       A("sh_brock", 0, -9, 180, "scream", path=[{"u": 0, "pos": [0, -9]}, {"u": 1, "pos": [0, -24]}], clips=[RUN()])], track([0, 4, -8], [2, 5, 4], [0, 0, -10]), sfx=[whoosh()])
c = P(17, "追いつけ")
S("lost", c, "dark", [A("brock", 0, -10, 10, "hollowShock", look=[0.03, 0], talk=False)], close(0, -10, push=0.05), crowds=SHADOWS(17, mood="panic", walk=1.0, run=True), sfx=[pop(0)])

# ================================================================ 4. the reframe (lines 18-20)
c = P(18, "その")
S("realise", c, "room", [Y(-3, -4.6, 0, "blank", faces=[(P(18, "わかった"), "deadpan")], talk=False), SY(-1.9, -5.8, 0, "blank")], close(-2.5, -5, side=1.2, push=0.06), sfx=[{"type": "riser", "at": 0, "lead": 1.84, "gain": -4}])
c = P(18, "影喰いが")
S("rule2", c, "dark", [], cam([0, 9, -20], [5, 5, -6], push=0.08), vfx=[EATER(centre=[0, 12, -36], radius=2.6)], crowds=SHADOWS(18, mood="panic", walk=1.0, run=True))
c = P(18, "離れた")
S("attached", c, "room", [Y(-2, -4.6, 0, "deadpan", talk=False), SY(-2, -5.3, 0, "deadpan")], cam([-2, 1.4, -4.8], [-0.4, 1.0, 1.5], push=0.06), sfx=[pop(WD(P(18, "影だけ")))])
c = P(19, "ぼくの")
S("never", c, "room", [Y(-2.2, -4.6, 10, "angryFrown", talk=False), SY(-0.9, -5.4, 10, "angryFrown")], close(-1.6, -5, side=1.2, push=0.05, whip=6), sound="hit", sfx=[whoosh()])
c = P(20, "ぼくは")
S("runout", c, "dark", [Y(0, -2, 180, "angryFrown", path=[{"u": 0, "pos": [-6, -2]}, {"u": 1, "pos": [0, -8]}], clips=[RUN()], talk=False), SY(0, -2.7, 180, "angryFrown", path=[{"u": 0, "pos": [-6, -2.7]}, {"u": 1, "pos": [0, -8.7]}], clips=[RUN()])],
  track([-4, 4, -4], [-1, 5, 6], [5, 0, -5]), sfx=[whoosh(), {"type": "transition", "at": 0}])
c = P(20, "叫んだ")
S("shout", c, "dark", [Y(0, -8, 0, "scream", faces=[(P(20, "みんな"), "angryTalk")], talk=[P(20, "みんな"), P(20, "こっち")], clips=[("castUpBoth", P(20, "みんな"))]), SY(0, -8.7, 0, "scream")], close(0, -8, side=1.4, push=0.04), sound="hit")
c = P(20, "こっち")
S("turn", c, "dark", [Y(0, -8, 0, "angryTalk", clips=[HELD("castUpBoth")]), SY(0, -8.7, 0, "angryTalk")], cam([0, 4, -12], [4, 9, 8], push=0.1), crowds=SHADOWS(20, (-5, -40, 5, -16), 24, walk=1.0, run=True, walkDir=0, facing=0, both=False, mood="worried"))

# ================================================================ 5. the shelter (lines 21-23)
def DIVE(ch, x0, z0, x1, z1, peak=3.5):
    return A(ch, x0, z0, 0, "scream", path=[{"u": 0, "pos": [x0, z0]}, {"u": 1, "pos": [x1, z1]}], lift=LIFT((0, 0), (UF(0.5), peak), (UF(1), 0.2, "in")), roll=-20, clips=[("armsUp", F(0))])
c = P(21, "影たち")
S("dive", c, "dark", [Y(0, -6, 0, "deadpan", clips=[HELD("castUpBoth")], talk=False), SY(0, -6.7, 0, "deadpan"), DIVE("sh_town", -4, -18, -0.6, -7.4), DIVE("sh_police", 4, -16, 0.6, -7.4, 4.5)],
  cam([0, 4.4, -12], [2, 5, 6], push=0.1), crowds=SHADOWS(21, (-5, -40, 5, -16), 24, walk=1.0, run=True, walkDir=0, both=False, mood="worried"), sfx=[whoosh(), pop(UF(0.9))])
c = P(21, "影に")
S("absorb", c, "dark", [Y(0, -6, 0, "deadpan", talk=False), SY(0, -6.7, 0, "deadpan", scale=1.4)], cam([0, 4.2, -6], [2.5, 4.4, 5], push=0.06), vfx=[INKPUFF([0, 3, -7.4])], sfx=[pop(0), pop(WD(P(21, "飛び込")))])
c = P(21, "ひとつ")
S("one", c, "dark", [DIVE("sh_town", 3, -14, 0.3, -7.4, 4)], cam([0, 4, -8], [5, 5, 4], push=0.06), vfx=[INKPUFF([0, 2, -7.4])], sfx=[pop(UF(0.85), gain=2)])
c = P(21, "また")
S("another", c, "dark", [DIVE("sh_police", -3, -14, -0.3, -7.4, 4.5)], cam([0, 4, -8], [-5, 5, 4], push=0.06), vfx=[INKPUFF([0, 2, -7.4])], sfx=[pop(UF(0.85), gain=2)])
c = P(22, "ママ")
S("momsh", c, "dark", [DIVE("sh_mom", 3.5, -13, 0.3, -7.4, 3.6)], close(2, -10, side=1.6, push=0.03, rise=0.5), sfx=[pop(UF(0.85), gain=2)])
c = P(22, "ピップ")
S("pipsh", c, "dark", [DIVE("sh_pip", -3.5, -13, -0.3, -7.4, 4.2)], close(-2, -10, side=-1.6, push=0.03), sfx=[pop(UF(0.85), gain=2)])
c = P(22, "最後")
S("brocksh", c, "dark", [A("sh_brock", 1.2, -11, 200, "nervous", bob=0.08, path=[{"u": 0, "pos": [1.2, -11]}, {"u": 1, "pos": [0.4, -8.4]}], clips=[WALK()])], close(1, -10, side=-1.2, push=0.04),
  sfx=[{"type": "loading_soft", "at": 0, "gain": -8}])
c = P(23, "ぼくの")
S("giant", c, "dark", [Y(0, -4, 0, "deadpan", talk=False), SY(0, -8.2, 0, "deadpan", scale=4.6)], cam([0, 9, -8], [6, 1.6, 8], push=0.08, rise=1), vfx=[EATER(centre=[0, 30, -60], radius=3.4)],
  sound="hit", sfx=[{"type": "riser_burst", "at": 0, "lead": 1.0, "gain": -4}])

# ================================================================ 6. the bite (lines 24-27)
c = P(24, "影喰い")
S("jaws", c, "dark", [Y(0, -4, 0, "deadpan", talk=False), SY(0, -8.2, 0, "angryFrown", scale=4.6)], cam([0, 20, -8], [10, 8, 14], push=0.05, shake=TREMBLE(0, 30)),
  vfx=[EATER(centre=[0, 30, -60], radius=3.4, charge=[0, 30, [0, 18, -26]])], sfx=[{"type": "riser_fear", "at": 0, "gain": -6}, whoosh()])
c = P(25, "ガブッ")
S("chomp", c, "dark", [SY(0, -8.2, 0, "grittedAngry", scale=4.6)], cam([0, 19, -8], [9, 14, 12], push=0.0, shake=IMPACT(0)), vfx=[EATER(centre=[0, 18, -26], radius=3.4)], sound="hit", sfx=[{"type": "thunder", "at": 0, "gain": -4}])
c = P(26, "でも")
S("planted", c, "dark", [Y(0, -4, 0, "deadpan", talk=False), SY(0, -8.2, 0, "grittedAngry", scale=4.6)], close(0, -4, push=0.04, whip=-6), sfx=[whoosh()])
c = P(26, "足から")
S("onemm", c, "dark", [Y(0, -4, 0, "deadpan", talk=False), SY(0, -8.2, 0, "grittedAngry", scale=4.6)], cam([0, 0.8, -5], [2.2, 0.7, 1.5], push=0.06, shake=TREMBLE(0, 40)), sfx=[pop(WD(P(26, "離れない")))])
c = P(27, "影喰いは")
S("chew", c, "dark", [SY(0, -8.2, 0, "grittedAngry", scale=4.6)], cam([0, 18, -8], [-10, 9, 14], push=0.05, shake=[{"f0": 6, "f1": 16, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}, {"f0": 26, "f1": 36, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]),
  vfx=[EATER(centre=[0, 18, -24], radius=3.4, speed=1.4)], sfx=[{"type": "hit", "at": 6} if False else {"type": "pop_c", "at": 6, "gain": 2}, {"type": "pop_b", "at": 26, "gain": 2}])
c = P(27, "あきらめ")
S("giveup", c, "dark", [], cam([0, 20, -30], [4, 6, 10], push=0.05), vfx=[EATER(centre=[0, 18, -26], radius=3.4, charge=[0, 40, [0, 50, -120]])], sfx=[whoosh()])

# ================================================================ 7. dawn (lines 28-30)
c = P(28, "そして")
S("sunrise", c, "dawn", [Y(0, -4, 0, "deadpan", talk=False), SY(0, -8.2, 0, "dotSmile", scale=4.6)], cam([0, 9, -8], [6, 2, 10], push=0.1), sound="whoosh", sfx=[{"type": "transition", "at": 0}, {"type": "riser", "at": 0, "lead": 1.0, "gain": -6}])
c = P(28, "影喰いは")
S("fog", c, "dawn", [], cam([0, 20, -60], [4, 8, 6], push=0.1), vfx=[EATER(centre=[0, 30, -80], radius=3.4, vanish=0)] + FOG(-50, 0.45), sfx=[{"type": "hiss", "at": 0, "gain": -6}])
c = P(29, "町じゅう")
def OUT(ch, x1, z1): return A(ch, 0, -6.6, 0, "happyArcs", path=[{"u": 0, "pos": [0, -6.6]}, {"u": 1, "pos": [x1, z1]}], clips=[WALK()])
S("return", c, "dawn", [Y(0, -4, 0, "deadpan", talk=False), SY(0, -5.2, 0, "dotSmile", scale=1.6), OUT("sh_town", -4, -12), OUT("sh_police", 4, -13), OUT("sh_pip", 2, -16)], cam([0, 5, -8], [3, 6.5, 8], push=0.1),
  sfx=[pop(UF(0.2)), pop(UF(0.5)), pop(UF(0.8))])
c = P(29, "持ち主")
S("reunite", c, "dawn", [A("mom", -1.2, -6, 15, "laugh", talk=False), A("sh_mom", -1.2, -6.7, 15, "laugh"), A("pip", 1.6, -6.2, -15, "bigHappy", talk=False), A("sh_pip", 1.6, -6.9, -15, "bigHappy")], med(0.2, -6.4, side=1, push=0.18),
  sfx=[pop(0)])
c = P(30, "ブロック")
S("hands", c, "dawn", [SY(-1.0, -6, 30, "deadpan", clips=[HELD("reachForward")]), A("sh_brock", 1.0, -6.2, -30, "nervous", clips=[HELD("reachForward")])], med(0, -6.1, side=0.6, push=0.18, whip=6), sfx=[whoosh()])
c = P(30, "なか")
S("letgo", c, "dawn", [A("brock", 0, -5, 0, "blank", faces=[(P(30, "離さ"), "dotSmile")], talk=False), A("sh_brock", 0, -5.7, 0, "dotSmile")], close(0, -5, push=0.05), sfx=[pop(WD(P(30, "離さ")))])

# ================================================================ 8. coda (lines 31-32)
c = P(31, "今")
S("nightout", c, "night", [SY(-0.9, -8, 180, "happyArcs", path=[{"u": 0, "pos": [-0.9, -8]}, {"u": 1, "pos": [-0.9, -14]}], clips=[WALK()]), A("sh_brock", 0.9, -8, 180, "bigHappy", path=[{"u": 0, "pos": [0.9, -8]}, {"u": 1, "pos": [0.9, -14]}], clips=[WALK()])],
  cam([0, 3.6, -12], [2, 4.6, 2], push=0.12), crowds=SHADOWS(31), sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(31, "ブロック")
S("together", c, "night", [SY(-0.9, -10, 20, "happyArcs", clips=[("cheerLoop", F(0))]), A("sh_brock", 0.9, -10, -20, "laugh", clips=[("cheerLoop", F(4))])], med(0, -10, side=1, push=0.18), vfx=[props(*CLUB)],
  crowds=SHADOWS(32, (-5, -24, 5, -13), 18, walk=0, cheer=0.9), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -12}])
c = P(32, "でも")
S("home", c, "room", [Y(-1.0, -5.6, 0, "deadpan", lift=1.95, roll=90, talk=False), SY(1.0, -2.5, -60, "happyArcs", path=[{"u": 0, "pos": [1.0, -2.5]}, {"u": 1, "pos": [-0.4, -7.4]}], clips=[WALK()])],
  cam([-3.0, 2.8, -6], [0.5, 4.6, 3.5], push=0.1), sfx=[pop(UF(0.9))])
c = P(32, "いつも")
S("first", c, "room", [Y(-1.0, -5.6, 0, "deadpan", faces=[(P(32, "早い"), "happyArcs")], lift=1.95, roll=90, talk=False), SY(-1.0, -7.0, 0, "happyArcs", lift=2.9, roll=90)], cam([-5.6, 2.6, -6], [-5.0, 3.2, -1.8], push=0.05),
  sfx=[pop(WD(P(32, "早い")))])

# ---------------------------------------------------------------- resolve time tokens, liven faces, write
END = round(json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["speech_end"] * 30) + 32
def resolve(v, cue, frames):
    if isinstance(v, dict):
        if set(v) == {"W"}: return fr(v["W"]) - fr(cue)
        if set(v) == {"U"}: return round(v["U"] * (frames - 1))
        return {k: resolve(x, cue, frames) for k, x in v.items()}
    if isinstance(v, list): return [resolve(x, cue, frames) for x in v]
    return v
for i, s in enumerate(shots):
    nxt = fr(shots[i + 1]["cue"]) if i + 1 < len(shots) else END
    frames = nxt - fr(s["cue"])
    for k in ("actors", "vfx", "setParams", "sfx", "camera"):
        if k in s: s[k] = resolve(s[k], s["cue"], frames)
for i, s in enumerate(shots):
    nxt = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W) - 1
    if fr(nxt) - fr(s["cue"]) < 34 or nxt - s["cue"] < 2: continue
    for a in s["actors"]:
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR:
            a["faces"].append({"word": s["cue"] + (nxt - s["cue"] + 1) // 2, "v": PAIR[a["faces"][0]["v"]]})
for s in shots:
    s["camera"]["fov"] = round(s["camera"].get("fov", 47) * 1.12, 1)
story = {"audio": "audio/shadow-out.ja.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": 720, "height": 1280, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
