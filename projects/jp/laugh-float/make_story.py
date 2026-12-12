"""Writes story.json for 「笑うと体が浮く世界🎈」 (laugh-float, video #5, Japanese narration).
usage: python projects/jp/laugh-float/make_story.py   (run from the studio folder)
Helpers come from _helpers.py (copied from word-budget). Cues: P(line, prefix) = the first caption phrase of script
line `line` starting with `prefix` (see chunks.txt). Times inside a shot may be written as W(phrase) (the frame that
phrase starts, local to the shot) or U(fraction of the shot); they are resolved to frames at the end."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks
J_DAY = json.loads(json.dumps(DAY)); J_DAY["sky"]["cloudCover"] = 0.3; J_DAY["post"]["grade"]["saturation"] = 1.12
NIGHT = {"sky": {"top": "#0a1238", "horizon": "#3a3a6a", "gradientHeight": 0.5, "haze": "#4a4070", "hazeHeight": 0.08, "cloudLight": "#5a6090", "cloudDark": "#1a1a3a", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 3},
         "fog": {"color": "#2a2a4a", "density": 0.006},
         "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.38, "radius": 0.7, "threshold": 0.88}, "ao": {"radius": 1.2, "intensity": 1}, "grade": {"saturation": 1.1, "contrast": 1.02, "lift": [0, 0, 0.01], "gain": [1.0, 0.98, 1.02], "gamma": 1, "vignette": 0}},
         "lights": {"hemi": {"sky": "#7a80c0", "ground": "#3a2a2a", "intensity": 1.5}, "key": {"color": "#ffd8b8", "intensity": 2.4, "from": [0.4, 0.7, 0.7], "shadow": True}}}
SKYHIGH = json.loads(json.dumps(NIGHT)); SKYHIGH["fog"]["density"] = 0.0022      # high above: see far
BLUE = json.loads(json.dumps(NIGHT)); BLUE["lights"]["key"] = {"color": "#a8d4ff", "intensity": 2.6, "from": [0.3, 0.6, 0.8], "shadow": True}   # lit by fox-fire
HOME_ROOM = {"chairs": [], "table": None, "wall": "#efe4cc", "wallDark": "#dccfb4", "mortar": "#d4c6aa", "tile": "#9cc4b0", "tileDark": "#86b09c",
             "stoneBand": None, "floor": "#c9a678", "floorDark": "#a8865a", "ceiling": "#e8e4dc", "window": {"z": -5.5, "width": 5, "y0": 6.0, "y1": 9.8, "glow": 1.0, "sky": "#cfe4fa"}}
EVE_ROOM = {**HOME_ROOM, "window": {**HOME_ROOM["window"], "sky": "#f2b48a", "glow": 0.8}}
CLASS_ROOM = {"chairs": [], "table": None, "wall": "#eef0ec", "wallDark": "#dadcd6", "mortar": "#cfd2cc", "tile": "#8ab0d8", "tileDark": "#7096c0",
              "stoneBand": None, "floor": "#c9a678", "floorDark": "#a8865a", "ceiling": "#f0f0ec", "window": {"z": -5.5, "width": 6, "y0": 5.0, "y1": 9.8, "glow": 1.0, "sky": "#cfe4fa"}}
ROOM_L = {"lights": {"hemi": {"sky": "#eef0f4", "ground": "#8a7a6a", "intensity": 1.6}, "key": {"color": "#fff2dc", "intensity": 2.6, "from": [-0.6, 0.6, 0.6], "shadow": True}},
          "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.2, "intensity": 1.0},
                   "grade": {"saturation": 1.08, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}}
EVE_L = {"lights": {"hemi": {"sky": "#f2dcc8", "ground": "#8a6a58", "intensity": 1.45}, "key": {"color": "#ffd2a8", "intensity": 2.4, "from": [-0.6, 0.5, 0.6], "shadow": True}}, "post": ROOM_L["post"]}
J_LATE = {**LATE, "sky": J_DAY["sky"]}
SH = {"focus": [0, 0, -8], "extent": 44}
SCENES.update({
    "street":    dict(set="japanStreet", look="DAY_SUN", lookOverrides=J_DAY, shadow=SH),
    "late":      dict(set="japanStreet", look="DAY_SUN", lookOverrides=J_LATE, shadow=SH),
    "shrineDay": dict(set="shrine", setParams={"night": False, "lanterns": False, "stalls": False, "town": False}, look="DAY_SUN", lookOverrides=J_DAY, shadow={"focus": [0, 0, -8], "extent": 40}),
    "fest":      dict(set="shrine", look="NIGHT_EMBER", lookOverrides=NIGHT, shadow={"focus": [0, 0, -8], "extent": 40}),
    "foxlit":    dict(set="shrine", look="NIGHT_EMBER", lookOverrides=BLUE, shadow={"focus": [0, 0, -8], "extent": 40}),
    "high":      dict(set="shrine", setParams={"stalls": True}, look="NIGHT_EMBER", lookOverrides=SKYHIGH, shadow={"focus": [0, 0, -8], "extent": 60}),
    "stairs":    dict(set="shrine", look="NIGHT_EMBER", lookOverrides=BLUE, shadow={"focus": [0, -8, 22], "extent": 40}),
    "class":     dict(set="kitchen", setParams=CLASS_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=ROOM_L, shadow={"focus": [0, 3, -4], "extent": 26}),
    "home":      dict(set="kitchen", setParams=EVE_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=EVE_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "morning":   dict(set="kitchen", setParams=HOME_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=ROOM_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
})
def close(x, z, side=1.6, dist=8.8, h=4.9, ty=4.25, y=0, **kw): return cam([x, ty + y, z], [x + side, h + y, z + dist], **kw)
def cface(x, z, side=2.5, dist=12.5, h=5.4, ty=4.4, y=0, **kw): return cam([x, ty + y, z], [x + side, h + y, z + dist], **kw)
def med(x, z, side=3.0, dist=12.0, h=4.5, ty=4.0, y=0, **kw): return cam([x, ty + y, z], [x + side, h + y, z + dist], **kw)

# ---------------------------------------------------------------- time tokens
def WD(i): return {"W": i}
def UF(x): return {"U": x}
def F(n): return -1000 - n   # a clip at local frame n (A() reads ints >= 0 as word indices)
def LIFT(*keys):   # (t, y) or (t, y, ease); t is a frame, W(i) or U(x)
    return [{"f": k[0], "y": round(k[1], 3), **({"ease": k[2]} if len(k) > 2 else {})} for k in keys]
sy = lambda z: -(z - 13) * 0.6   # height of the stair step at z

# ---------------------------------------------------------------- dressing
def at(x, z, yaw, lx, y, lz):
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return [x + lx * c + lz * s, y, z - lx * s + lz * c]
def PHONE(x, z, yaw=0, y=0):
    return [dict(shape="box", pos=at(x, z, yaw, -1.5, 4.25 + y, 2.15), size=[0.55, 0.95, 0.1], color="#22242a", rotY=yaw, rotX=-15),
            dict(shape="box", pos=at(x, z, yaw, -1.5, 4.25 + y, 2.22), size=[0.45, 0.8, 0.02], color="#ff6a9a", rotY=yaw, rotX=-15, glow=0.3)]
def MIC(x, z, yaw=0):
    return [dict(shape="cyl", pos=at(x, z, yaw, -0.9, 4.0, 0.9), size=[0.1, 1.0], color="#2a2a2e", rotX=35, rotY=yaw),
            dict(shape="cyl", pos=at(x, z, yaw, -0.9, 4.45, 1.25), size=[0.22, 0.3], color="#8a8e96", rotY=yaw)]
SPEAKERS = [dict(shape="box", pos=[sx, 9.2, -3], size=[1.4, 2.0, 1.2], color="#2a2a2e") for sx in (-7.5, 7.5)] + [dict(shape="cyl", pos=[sx, 4.6, -3], size=[0.15, 9.2], color="#5a5a5e") for sx in (-7.5, 7.5)]
def STRING(a, b):
    """a thin string from point a to point b (in the x-y plane; z from a)"""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
    return dict(shape="cyl", pos=[(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a[2]], size=[0.04, L], color="#f4f2ee", rotZ=-math.degrees(math.atan2(dx, dy)))
LADDER = [dict(shape="box", pos=[3.5 + sx, 6, -6], size=[0.25, 13, 0.25], color="#c8c8cc", rotZ=-14) for sx in (-0.7, 0.7)] + \
         [dict(shape="box", pos=[3.5 + k * 0.32, 1 + k * 1.3, -6], size=[1.6, 0.18, 0.18], color="#c8c8cc", rotZ=-14) for k in range(9)]
DESK = lambda x, z: [dict(shape="box", pos=[x, 2.3, z], size=[2.6, 0.18, 1.7], color="#b8895a")] + [dict(shape="box", pos=[x + sx, 1.15, z + sz], size=[0.14, 2.3, 0.14], color="#7a7e86") for sx in (-1.15, 1.15) for sz in (-0.7, 0.7)]
BOARD = [dict(shape="box", pos=[0, 5.6, -10.8], size=[13, 4.2, 0.2], color="#2f5a44"), dict(shape="box", pos=[0, 3.4, -10.6], size=[13.4, 0.2, 0.5], color="#8a6a48"),
         dict(shape="box", pos=[-3, 6.2, -10.65], size=[3.4, 0.12, 0.05], color="#e8e8e0"), dict(shape="box", pos=[2.5, 5.2, -10.65], size=[4.6, 0.12, 0.05], color="#e8e8e0")]
HOME_DRESS = FRIDGE + [dict(shape="box", pos=[3, 1.6, -9.8], size=[3.4, 3.2, 2], color="#f0eee8"), dict(shape="cyl", pos=[2.4, 3.55, -9.8], size=[0.6, 0.7], color="#c0c4ca"),
                       dict(shape="box", pos=[8.5, 4.6, -10.6], size=[4.2, 0.2, 0.9], color="#a87a48"), dict(shape="box", pos=[-2, 0.03, -4], size=[11, 0.06, 7], color="#6a9a7a"),
                       dict(shape="cyl", pos=[-2, 9.1, -5], size=[0.35, 0.7, 1.0], color="#f6e0a8", glow=0.5), dict(shape="box", pos=[6, 6.5, -10.8], size=[2.2, 2.8, 0.1], color="#f2b8c8")]
KOTATSU = [dict(shape="box", pos=[-2, 1.6, -4.5], size=[5, 0.3, 3.4], color="#b8895a"), dict(shape="box", pos=[-2, 0.8, -4.5], size=[5.6, 1.5, 4.0], color="#d86a5a")]
DRESS.update({"class": [p for x in (-6.8, 6.8) for z in (-1.0, -5.0) for p in DESK(x, z)] + BOARD, "home": HOME_DRESS, "morning": HOME_DRESS + KOTATSU})
for k in ("street", "late"): DRESS.pop(k, None)

# ---------------------------------------------------------------- crowds and effects
JP = dict(hairs=["#17120f", "#2a1c14", "#3a2618", "#1c1a1e", "#5a3a24"], shirts=["#2a3a7a", "#f2f0ea", "#e87a9a", "#4a8aca", "#f6d24a", "#c8402a", "#8ad0a0", "#b08ad8"], legs=["#2a2a34", "#3a4a6a", "#6a5a4a"])
UNIF = dict(hairs=JP["hairs"], shirts=["#2c3a6a", "#f2f0ea", "#2c3a6a", "#3a4a7a"], legs=["#2a2a34", "#3a3a48"])
def FEST(seed=1, mood="cheer", area=(-8, -14, 8, 4), n=36, walk=0.25):
    return [crowd(list(area), n, "water", 0, 0.25, seed, mood=mood, walk=walk, walkDir=90, bothWays=True, **JP)]
def FLOAT(seed=1, lo=1, hi=8, rise=0.0, mood="laugh", area=(-12, -14, 12, 6), n=40, tumble=0.35):
    return [crowd(list(area), n, "water", 0, 0, seed, mood=mood, lift=[lo, hi], rise=rise, tumble=tumble, **JP)]
def STREETF(seed=1, lo=0.2, hi=3.0, n=18):
    return [crowd([-4.5, -50, 4.5, -10], n, "water", 0, 0, seed, mood="laugh", lift=[lo, hi], tumble=0.15, **JP), crowd([-4.5, -110, 4.5, -52], 12, "water", 0, 0, seed + 3, mood="calm", walk=0.5, walkDir=0, bothWays=True, **JP)]
def CLASSF(seed=1, lo=0.3, hi=2.5):
    return [crowd([-7.5, -10, 7.5, -8], 12, "water", 0, 0, seed, mood="laugh", lift=[lo, hi], tumble=0.2, **UNIF), crowd([-8, -7.2, -3.6, -6], 4, "water", 0, 0, seed + 2, mood="laugh", lift=[lo, hi], tumble=0.2, **UNIF)]
STATUE = lambda eyes=None, rope=True: {"type": "foxStatue", "pos": [5.5, 0, -13], "yaw": -30, "rope": rope, **({"eyes": eyes} if eyes is not None else {})}
def BIGFOX(**kw): return {"type": "fox", "pos": [0, 0, -12], "size": 3.0, "fire": True, "eyes": -1, **kw}
FW = lambda c=(0, 40, -60), every=9: {"type": "fireworks", "centre": list(c), "box": [90, 18, 20], "every": every}
FWT = lambda: FW((0, 30, 140), 8)          # fireworks over the town (looking +Z)
LEAVES = lambda c=(0, 10, -4): {"type": "embers", "count": 160, "box": [30, 20, 30], "centre": list(c), "size": 0.3, "gain": 0.9, "rise": -1.6, "hot": "#f2a42a", "cool": "#d8401c", "wind": [0.8, 0.2]}
FOXFIRE = lambda pos, size=0.6: {"type": "flame", "pos": list(pos), "size": size, "palette": "fox", "gain": 1.0, "light": 4}
CHEER = lambda g=-10: {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": g}
PANIC = lambda g=-10: {"type": "crowd_panic", "at": 0, "dur": "shot", "gain": g}
FIRE = lambda g=-12: {"type": "fire", "at": 0, "dur": "shot", "gain": g}
BELL = lambda at=0, g=3: {"type": "bell_pop", "at": at, "gain": g}
def Y(x, z, yaw=0, face="deadpan", **kw): return A("yuki", x, z, yaw, face, **kw)

# ================================================================ 1. the law (lines 1-4)
c = P(1, "この")
S("world", c, "street", [], cam([0, 4, -30], [3, 6, 12], push=0.22, rise=1.5), crowds=STREETF(1, 0.3, 4.0, 22), sound="whoosh", sfx=[pop(WD(P(1, "浮く")))])
c = P(1, "笑うと")
S("pipup", c, "street", [A("pip", 0, -6, 10, "bigHappy", faces=[(P(1, "浮く"), "laugh")], lift=LIFT((0, 0), (WD(P(1, "浮く")), 0.1), (UF(1), 2.4, "out")), bob=0.15, talk=False)],
  close(0, -6, side=1.0, h=4.4, ty=4.5, push=0.04, whip=7, rise=1.6), crowds=STREETF(2), sfx=[whoosh(), pop(WD(P(1, "浮く")))])
c = P(2, "くすっと")
S("giggle", c, "street", [A("mom", 0, -6, 0, "dotSmile", faces=[(P(2, "笑えば"), "laugh")], lift=LIFT((0, 0), (WD(P(2, "笑えば")), 0), (UF(1), 0.3, "out")), talk=False)],
  cam([0, 2.8, -6], [2.4, 2.4, 5.0], push=0.1), crowds=STREETF(3), sfx=[pop(WD(P(2, "5センチ")))])
c = P(2, "大笑い")
S("roar", c, "street", [A("brock", -2, -8, 20, "laugh", lift=LIFT((0, 0), (UF(1), 9.5, "out")), bob=0.2, clips=[("armsUp", F(4))], talk=False)],
  cam([-2, 6, -8], [4, 3, 8], push=0.0, to=[3, 9.5, 8], pan=[-4, 11, -8]), crowds=STREETF(4), sound="whoosh", sfx=[{"type": "riser_burst", "at": 0, "gain": -6}])
c = P(2, "屋根の")
S("roof", c, "street", [A("brock", -11, -12, 40, "laugh", lift=10.4, bob=0.25, clips=[("cheerLoop", F(0))], talk=False)], cam([-11, 13, -12], [-2, 12, 6], push=0.12), crowds=STREETF(5), sfx=[pop(0)])
c = P(3, "神社の")
S("shrine", c, "shrineDay", [], cam([0, 3, 4], [2, sy(44) + 3, 44], push=0.18, rise=2), sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(3, "キツネが")
S("statue", c, "shrineDay", [], cam([5.2, 6.3, -12.6], [1.5, 7.2, -3.5], push=0.14), vfx=[STATUE()], sfx=[pop(0)])
c = P(3, "力だ")
S("blessing", c, "shrineDay", [A("priest", -2, -6, 20, "dotSmile", talk=False)], med(-2, -6, side=3, push=0.18), vfx=[STATUE()], crowds=FLOAT(7, 0.2, 2.0, n=16, area=(-8, -16, 8, -8)))
c = P(4, "でも")
S("weird", c, "shrineDay", [Y(0, -2, 0, "smug")], close(0, -2, push=0.06, whip=-7), vfx=[STATUE()], sfx=[whoosh()])
c = P(4, "キツネの")
S("rope", c, "shrineDay", [], cam([5.3, 5.8, -12.3], [3.4, 6.6, -7.9], push=0.12), vfx=[STATUE()], sound="hit")
c = P(4, "理由は")
S("shrug", c, "shrineDay", [A("priest", 1.4, -7, -20, "worried", clips=[("shrugOut", P(4, "誰も"))], talk=False)], med(1.4, -7, side=-2.5, push=0.18), vfx=[STATUE()], sfx=[pop(WD(P(4, "知らない")))])

# ================================================================ 2. Yuki (lines 5-10)
c = P(5, "ぼくは")
S("yuki", c, "street", [Y(0, -5, 0, "neutralTalk", faces=[(P(5, "笑わない"), "deadpan")])], med(0, -5, side=2.5, push=0.2, whip=8), crowds=STREETF(8, 0.5, 3.5), sfx=[whoosh(), {"type": "transition", "at": 0}])
c = P(5, "一度も")
S("feet", c, "street", [Y(0, -6, 10, "deadpan", talk=False), A("mom", -2.6, -7, 20, "laugh", lift=1.6, bob=0.2), A("pip", 2.6, -7.5, -20, "laugh", lift=2.4, bob=0.25)],
  cam([0, 1.6, -7], [1.2, 0.8, 2.5], push=0.1), crowds=STREETF(9), sfx=[pop(WD(P(5, "浮いた")))])
c = P(6, "ブロック")
S("brockceil", c, "class", [A("brock", -2, -6, 15, "laugh", faces=[(P(6, "石と"), "smug")], lift=5.2, bob=0.3, clips=[("pointUp", P(6, "石と"))], talk=[P(6, "ぼくを"), P(6, "呼ぶ")])],
  med(-2, -6, side=2, h=7.5, ty=8.6, dist=11, push=0.18), crowds=CLASSF(10), sound="whoosh", sfx=[{"type": "transition", "at": 0}, pop(WD(P(6, "石と")))])
c = P(6, "今は")
S("class", c, "class", [Y(0, -3, 0, "deadpan", talk=False)], cam([0, 4.2, -5], [3, 6.5, 9], push=0.2), crowds=CLASSF(11, 0.6, 4.0), sfx=[CHEER(-14)])
c = P(7, "神社の")
S("mikoto", c, "class", [A("mikoto", 1, -4, -10, "happyArcs", faces=[(P(7, "なんでも"), "laugh")], lift=LIFT((0, 0.3), (UF(1), 1.4)), bob=0.2, talk=False)],
  close(1, -4, side=-1.4, y=0.8, push=0.05, whip=-7), crowds=CLASSF(12), sfx=[whoosh(), pop(WD(P(7, "笑う")))])
c = P(7, "特に")
S("myface", c, "class", [Y(0, -4, 0, "deadpan", look=[0, 0], talk=False)], close(0, -4, push=0.05), sfx=[{"type": "camera_shutter", "at": 0, "gain": -4}])
c = P(7, "顔を")
S("mikotoup", c, "class", [A("mikoto", 1, -4, -10, "laugh", lift=LIFT((0, 0.8), (UF(1), 4.4, "out")), bob=0.25, clips=[("armsUp", F(2))], talk=False)],
  cam([1, 6.5, -4], [-1.5, 5, 7], push=0.05, rise=2.2), crowds=CLASSF(13), sfx=[pop(0), {"type": "whoosh_air", "at": 2, "gain": -3}])
pip_lift = 4.2
c = P(8, "妹の")
S("pipstring", c, "home", [A("pip", -1.5, -4, 20, "laugh", lift=pip_lift, bob=0.12, clips=[("cheerLoop", F(0))], talk=False), A("mom", -4.6, -4, 30, "dotSmile", clips=[HELD("reachForward")], talk=False)],
  cam([-3, 5.5, -4], [4.5, 5.5, 8.5], push=0.18), vfx=[props(STRING([-4.9, 2.4, -2.9], [-1.5, pip_lift + 0.4, -4]))], sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(8, "ママに")
S("momstring", c, "home", [A("mom", -4.6, -4, 30, "dotSmile", faces=[(P(8, "ひも"), "happyArcs")], look=[0.02, -0.05], clips=[HELD("reachForward")], talk=False)],
  close(-4.6, -4, side=1.8, push=0.05), vfx=[props(STRING([-4.9, 2.4, -2.9], [-1.5, pip_lift + 0.4, -4]))], sfx=[pop(WD(P(8, "ひも")))])
c = P(9, "おばあちゃん")
S("grandma", c, "home", [A("grandma", -3, -4, 25, "dotSmile", talk=True)], med(-3, -4, side=2.5, push=0.2), sfx=[pop(0)])
c = P(9, "笑わない")
S("saying", c, "home", [A("grandma", -3, -4, 25, "neutralTalk", faces=[(P(9, "キツネに"), "smug")], clips=[("pointUp", P(9, "キツネに"))], talk=True)], close(-3, -4, side=1.8, push=0.05))
c = P(9, "化か")
S("glint", c, "fest", [], cam([5.2, 6.3, -12.6], [2.4, 7.2, -5], push=0.1), vfx=[STATUE(eyes=WD(P(9, "されない")))], setParams={"stalls": False, "lanterns": False}, sound="hit")
c = P(10, "ぼくへの")
S("joke", c, "home", [Y(1, -3, -20, "deadpan", look=[0.04, 0], talk=False)], close(1, -3, side=-1.6, push=0.05), sfx=[pop(WD(P(10, "思ってた")))])

# ================================================================ 3. the festival (lines 11-16)
c = P(11, "そして")
S("night", c, "high", [], cam([0, 6, -8], [16, 26, 34], push=0.15), vfx=[FW()], crowds=FEST(20, "cheer", n=40), sound="whoosh", sfx=[{"type": "transition", "at": 0}, CHEER(-12)])
c = P(11, "秋祭り")
S("fest", c, "fest", [Y(1.2, 0, 0, "deadpan", talk=False), A("mikoto", -1.2, 0.5, 20, "laugh", lift=0.6, bob=0.15)], cam([0, 4.6, -6], [3, 7.5, 12], push=0.2), vfx=[FW()], crowds=FEST(21), sfx=[CHEER(-12)])
c = P(12, "ブロック")
S("stream", c, "fest", [A("brock", 3, -8, 15, "smug", clips=[HELD("presentPlate")], talk=True)], cam([3, 5.2, -9], [4.5, 6.2, 2], push=0.15, whip=-7), vfx=[STATUE(), props(*PHONE(3, -8, 15))], crowds=FEST(22, n=20, area=(-8, -6, 8, 4)), sfx=[whoosh(), CHEER(-16)])
c = P(12, "一万")
S("likes", c, "fest", [A("brock", 3, -8, 200, "bigHappy", faces=[(P(12, "切る"), "smug")], clips=[("pointUp", P(12, "縄を"))], talk=True)], close(3, -8, side=-1.2, dist=-8.8, h=4.9, push=0.05),
  vfx=[STATUE()], sfx=[pop(WD(P(12, "切る")))])
c = P(13, "一万")
S("counter", c, "fest", [], cam([3.0, 4.25, -10.2], [2.6, 4.5, -7.5], push=0.08), vfx=[props(*PHONE(3, -8, -150)), {"type": "skyText", "text": "♥ 10,000", "pos": [2.75, 4.3, -10.0], "height": 0.32, "color": "#ff6a9a", "appear": 2}],
  sfx=[{"type": "money", "at": 3, "gain": -4}])
c = P(13, "チョキン")
S("snip", c, "fest", [], cam([5.3, 5.8, -12.3], [3.2, 6.2, -8.2], push=0.05, shake=IMPACT(3)), vfx=[STATUE()], sound="hit", sfx=[{"type": "click", "at": 0, "gain": 2}])
c = P(14, "石の")
S("eyes", c, "fest", [], cam([5.2, 6.4, -12.6], [2.6, 7.0, -6.2], push=0.12, shake=TREMBLE(rel(P(14, "光り"), c))), vfx=[STATUE(eyes=WD(P(14, "光り")), rope=False)], sfx=[{"type": "riser", "at": 0, "lead": 1.2, "gain": -2}])
c = P(14, "バスほど")
S("fox", c, "foxlit", [Y(1.5, 5, 180, "blank", talk=False)], cam([0, 9, -12], [11, 5, 16], push=0.08, shake=IMPACT(2)), vfx=[BIGFOX(appear=0)], crowds=FEST(23, "stunned"), sound="hit", sfx=[FIRE(-10)])
c = P(14, "出てきた")
S("brockshock", c, "foxlit", [A("brock", 2, 3, 15, "scream", look=[-0.03, -0.05], talk=False)], close(2, 3, side=1.6, push=0.04), vfx=[BIGFOX()], sfx=[PANIC(-12)])
c = P(14, "九本")
S("tails", c, "foxlit", [], cam([0, 13, -17], [-15, 15, 2], push=0.12), vfx=[BIGFOX(yaw=0)], sfx=[FIRE(-6), whoosh()])
c = P(14, "青い")
S("yukiblue", c, "foxlit", [Y(1.5, 5, 180, "deadpan", look=[0, -0.05], talk=False)], close(1.5, 5, side=-1.2, dist=-8.8, push=0.05), vfx=[BIGFOX(), FOXFIRE([3.5, 6, 3])], sfx=[FIRE(-10)])
c = P(15, "百年")
S("speaks", c, "foxlit", [], cam([0, 13.4, -5], [3.5, 13.0, 9], push=0.1), vfx=[BIGFOX()], sound="hit", sfx=[FIRE(-12)])
c = P(15, "さあ")
S("wink", c, "foxlit", [], cam([0, 13.6, -5], [2.2, 13.4, 5], push=0.06), vfx=[BIGFOX(wink=WD(P(15, "笑え")))], sfx=[pop(WD(P(15, "笑え")), gain=2)])
c = P(16, "ちょうちん")
S("lanterns", c, "fest", [], cam([0, 7.4, -3], [2, 3.5, 8], push=0.1, rise=1), vfx=[FW()], sfx=[pop(WD(P(16, "踊る"))), CHEER(-16)])
c = P(16, "タヌキ")
S("tanuki", c, "fest", [A("tanuki", -3, -4, 20, "laugh", clips=[("cheerLoop", F(0))]), A("tanuki", 0, -5, 0, "bigHappy", clips=[("cheerLoop", F(4))]), A("tanuki", 3, -4, -20, "laugh", clips=[("cheerLoop", F(8))])],
  cam([0, 3.8, -4.5], [1.5, 4.5, 8], push=0.2), vfx=[{"type": "steam", "pos": [0, 3, -4.5], "count": 18, "spread": 6, "rise": 4, "size": 3, "color": "#fff4e0", "opacity": 0.5}], sfx=[pop(0), pop(4), pop(8), CHEER(-12)])
c = P(16, "花火")
S("fireworks", c, "high", [], cam([0, 30, -60], [1, 4, 4], push=0.1), vfx=[FW(every=6)], crowds=FEST(24, "cheer"), sound="whoosh", sfx=[{"type": "thunder", "at": 2, "gain": -10}, CHEER(-12)])
c = P(16, "ギャグ")
S("pun", c, "high", [], cam([0, 30, -40], [2, 10, 12], push=0.1), vfx=[FW(every=7), {"type": "skyText", "text": "ふとんが", "pos": [0, 33.5, -40], "height": 5.2, "appear": 0}, {"type": "skyText", "text": "ふっとんだ", "pos": [0, 27.5, -40], "height": 5.2, "appear": 6}], crowds=FEST(25, "laugh"), sfx=[{"type": "riser_burst", "at": 0, "gain": -6}, CHEER(-10)])

# ================================================================ 4. everyone floats (lines 17-19)
c = P(17, "祭り")
S("laughall", c, "fest", [], cam([0, 3.5, -6], [2.5, 5, 10], push=0.2), vfx=[FW()], crowds=FEST(26, "laugh", n=40), sfx=[CHEER(-8), pop(WD(P(17, "浮いた")))])
c = P(17, "浮いた")
S("liftoff", c, "high", [], cam([0, 6, -6], [10, 5, 22], push=0.0, to=[10, 13, 22], pan=[0, 14, -6]), vfx=[FW()], crowds=FLOAT(27, 0.5, 5, rise=0.09, n=50), sound="whoosh", sfx=[{"type": "whoosh_air", "at": 0}, CHEER(-8)])
c = P(17, "ピップ")
S("mompip", c, "high", [A("pip", -0.4, 0, 0, "laugh", lift=LIFT((0, 7), (UF(1), 10)), bob=0.3), A("mom", -2.8, 0.5, 15, "bigHappy", lift=LIFT((0, 3.4), (UF(1), 6.4)), bob=0.25, clips=[HELD("reachForward")])],
  cam([-1.6, 9.5, 0], [2.5, 6, 12], push=0.0, to=[2.5, 9, 12], pan=[-1.6, 12.5, 0]), vfx=[FW()], crowds=FLOAT(28, 2, 10, rise=0.05, n=24, area=(-10, -10, 10, -2)), sfx=[pop(0), CHEER(-12)])
c = P(17, "空へ")
S("sky", c, "high", [], cam([0, 14, 20], [-8, 34, -34], push=0.1), vfx=[FWT()], crowds=FLOAT(29, 8, 30, rise=0.06, n=80, area=(-16, -16, 16, 16)), sound="hit", sfx=[{"type": "riser_burst", "at": 0, "lead": 1.0, "gain": -4}, CHEER(-10)])
c = P(18, "おまわり")
S("police", c, "fest", [A("police", 0, -2, 15, "laugh", lift=LIFT((0, 0), (UF(0.3), 0), (UF(1), 3.2, "in")), clips=[("castForward", F(0)), ("armsUp", F(14))], talk=False)],
  med(0, -2, side=2.5, push=0.15, rise=1.5), vfx=[props(dict(shape="cyl", pos=[1.5, 5, 0], size=[0.12, 6], color="#d8c690", rotZ=-60))], crowds=FLOAT(30, 3, 12, rise=0.04, n=20, area=(-10, -14, 10, -6)), sfx=[whoosh(), pop(12)])
c = P(18, "消防士")
S("fireman", c, "fest", [A("firefighter", 4.5, -6, -20, "laugh", lift=LIFT((0, 6), (UF(1), 9)), bob=0.2, clips=[("armsUp", F(0))])], cam([4.5, 9.5, -6], [-1, 6, 6], push=0.15), vfx=[props(*LADDER)],
  crowds=FLOAT(31, 4, 14, rise=0.04, n=20), sfx=[pop(0)])
c = P(18, "宮司")
S("priest", c, "fest", [A("priest", 0, -10, 10, "laugh", faces=[(P(18, "笑わされて"), "laugh")], lift=LIFT((0, 0), (UF(0.35), 0.2), (UF(1), 3.5, "in")), clips=[("armsUp", P(18, "笑わされて"))])],
  close(0, -10, side=1.4, y=1.0, push=0.05), vfx=[FOXFIRE([-1.3, 4.6, -8.8], 0.4), STATUE()], sfx=[pop(0), {"type": "whoosh_air", "at": WD(P(18, "浮いた"))}])
c = P(18, "浮いた")
S("allup", c, "high", [], cam([0, 10, -6], [4, 3, 18], push=0.1), vfx=[FW()], crowds=FLOAT(32, 6, 22, rise=0.07, n=60), sfx=[CHEER(-10)])
c = P(19, "ミコト")
S("shout", c, "high", [A("mikoto", 0, -2, 0, "worried", faces=[(P(19, "叫んだ"), "angryTalk")], lift=14, bob=0.3, clips=[("pointUp", P(19, "鈴を"))], talk=[P(19, "鈴を"), P(19, "三回")])],
  cam([0, 17.6, -2], [1.6, 13.5, 7], push=0.05), vfx=[FW()], crowds=FLOAT(33, 8, 26, rise=0.03, n=40), sfx=[whoosh()])
c = P(19, "鈴を")
S("bell", c, "fest", [], cam([0, 6.6, -18.4], [2.5, 4.8, -10.5], push=0.22), setParams={"stalls": False}, sound="hit", sfx=[BELL(2, -4)])

# ================================================================ 5. the reframe and the climb (lines 20-24)
c = P(20, "わかった")
S("realise", c, "foxlit", [Y(0.5, 6, 180, "blank", faces=[(P(20, "笑わない"), "deadpan")], look=[0, -0.03], talk=False)], close(0.5, 6, side=-1.2, dist=-8.8, push=0.06), vfx=[BIGFOX()],
  crowds=FLOAT(34, 8, 24, n=30), sfx=[{"type": "riser", "at": 0, "lead": 1.84, "gain": -4}])
c = P(20, "化か")
S("grandmaecho", c, "home", [A("grandma", -3, -4, 25, "dotSmile", talk=False)], close(-3, -4, side=1.8, push=0.06), lookOverrides=EVE_L, sfx=[{"type": "transition", "at": 0}])
c = P(20, "冗談じゃ")
S("resolve", c, "foxlit", [Y(0.5, 6, 180, "angryFrown", talk=False)], close(0.5, 6, side=1.4, dist=-8.8, push=0.06, whip=6), vfx=[BIGFOX()], sound="hit", sfx=[whoosh()])
c = P(21, "ぼくは")
S("steps", c, "stairs", [Y(0, 40, 180, "deadpan", lift=LIFT((0, sy(40)), (UF(1), sy(36))), path=[{"u": 0, "pos": [0, 40]}, {"u": 1, "pos": [0, 36]}], clips=[WALK()], talk=False)],
  cam([0, -8, 26], [3, sy(48) + 4, 48], push=0.1), vfx=[FW((0, 20, -40), 12)], sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(21, "石段")
S("climb", c, "stairs", [Y(0, 30, 180, "deadpan", lift=LIFT((0, sy(30)), (UF(1), sy(27))), path=[{"u": 0, "pos": [0, 30]}, {"u": 1, "pos": [0, 27]}], clips=[WALK()], talk=False)],
  track([0, sy(30) + 4.3, 30], [2.5, sy(30) + 5.2, 38], [0, sy(27) - sy(30), -3]))
c = P(22, "キツネは")
S("dragonup", c, "stairs", [Y(0, 26, 180, "blank", lift=sy(26), talk=False)], cam([0, 4, 12], [3, sy(44) + 4, 44], push=0.1, shake=TREMBLE(4)),
  vfx=[{"type": "dragon", "centre": [0, 3, 2], "length": 44, "radius": 1.7, "amp": 5, "appear": 0}], sound="hit", sfx=[FIRE(-6), {"type": "riser_fear", "at": 0, "gain": -8}])
c = P(22, "竜に")
S("charge", c, "stairs", [Y(0, 26, 180, "deadpan", lift=sy(26), talk=False)], cam([0, sy(26) + 4.3, 26], [2, sy(36) + 5, 36], push=0.05, shake=IMPACT(10)),
  vfx=[{"type": "dragon", "centre": [0, 3, 2], "length": 44, "radius": 1.7, "amp": 5, "charge": [0, 22, [0, sy(26) + 3, 12]]}], sfx=[whoosh(), FIRE(-4)])
c = P(22, "ぼくは")
S("through", c, "stairs", [Y(0, 24, 180, "deadpan", lift=LIFT((0, sy(24)), (UF(1), sy(19))), path=[{"u": 0, "pos": [0, 24]}, {"u": 1, "pos": [0, 19]}], clips=[WALK()], talk=False)],
  track([0, sy(24) + 4.3, 24], [-2.5, sy(24) + 5, 32], [0, sy(19) - sy(24), -5]), vfx=[{"type": "dragon", "centre": [0, sy(22) + 3, 6], "length": 40, "radius": 1.7, "amp": 3.5, "speed": 1.6}], sfx=[FIRE(-6)])
c = P(22, "ただの")
S("onlylight", c, "stairs", [Y(0, 18, 180, "deadpan", lift=sy(18), talk=False)], close(0, 18, side=-1.4, dist=-8.8, y=sy(18), push=0.05), vfx=[FOXFIRE([2.5, sy(18) + 4, 15], 0.8), FOXFIRE([-2.5, sy(18) + 3, 16], 0.6)], sfx=[pop(WD(P(22, "光だ")))])
c = P(23, "次は")
S("fakegran", c, "foxlit", [A("grandma_fox", 0, 8, 0, "dotSmile", talk=True)], close(0, 8, side=1.2, push=0.05, whip=6), sound="whoosh", sfx=[pop(0)])
c = P(23, "メガネ")
S("glasses", c, "foxlit", [Y(0.5, 12.5, 180, "deadpan", talk=True), A("grandma_fox", -0.6, 8, 10, "dotSmile", faces=[(P(23, "忘れ"), "nervous")])], cam([0, 4.4, 10.5], [3.5, 5.6, 20], push=0.12),
  sfx=[pop(WD(P(23, "忘れ")))])
c = P(24, "化か")
S("smaller", c, "foxlit", [Y(0.5, 2, 180, "deadpan", path=[{"u": 0, "pos": [0.5, 2]}, {"u": 1, "pos": [0.4, -2]}], clips=[WALK()], talk=False)], cam([0, 6, -12], [8, 6, 10], push=0.1),
  vfx=[BIGFOX(sizeKeys=[{"f": 0, "s": 0.75}, {"f": UF(1), "s": 0.45}], fireSize=0.4)], sfx=[pop(WD(P(24, "キツネは")))])
c = P(24, "小さく")
S("shrink", c, "foxlit", [], cam([0, 3, -12], [4, 4, -2], push=0.1), vfx=[BIGFOX(sizeKeys=[{"f": 0, "s": 0.42}, {"f": UF(1), "s": 0.26}], fireSize=0.35)], sfx=[pop(4), {"type": "loading_soft", "at": 0, "gain": -8}])

# ================================================================ 6. the bell (lines 25-28)
for k, (id_, camr) in enumerate([("ring1", cam([0, 5, -18], [5, 4.5, -9], push=0.12)), ("ring2", cam([0, 6.6, -18.4], [2, 5.2, -12.5], push=0.08)), ("ring3", cam([0, 5, -18], [-6, 7, -6], push=0.1, shake=IMPACT(2)))]):
    c = P(25, "カラン", k + 1)
    S(id_, c, "fest", [Y(0.3, -16.6, 180, "deadpan", clips=[("armsUp", F(0)), ("rest", F(9))], talk=False)], camr, setParams={"stalls": False, "ring": [2]},
      vfx=[{"type": "fox", "pos": [-3.5, 0, -14.5], "yaw": 40, "size": 0.3 - k * 0.04, "fire": True, "fireSize": 0.3, "eyes": -1}], sound="hit" if k == 2 else None, sfx=[BELL(2, 4)])
c = P(26, "青い")
S("fireout", c, "fest", [Y(0.3, -15, 160, "deadpan", look=[0, 0.05], talk=False)], cam([-2, 3.2, -15], [1, 3.2, -8], push=0.1), vfx=[{"type": "fox", "pos": [-2, 0, -15.5], "yaw": 20, "size": 0.38, "eyes": -1}],
  setParams={"stalls": False}, sfx=[{"type": "hiss", "at": 0, "gain": -6}])
c = P(26, "キツネは")
S("cat", c, "fest", [], cam([-2, 1.4, -15.5], [-0.4, 1.6, -11.6], push=0.06), vfx=[{"type": "fox", "pos": [-2, 0, -15.5], "yaw": 25, "size": 0.38, "eyes": -1}], setParams={"stalls": False}, sfx=[pop(WD(P(26, "猫")))])
c = P(27, "術が")
S("stop", c, "high", [], cam([0, 18, -4], [6, 14, 20], push=0.1), crowds=FLOAT(40, 10, 26, rise=0.0, mood="stunned", n=50), sfx=[{"type": "riser_fear", "at": 0, "gain": -6}])
c = P(27, "空の")
S("faces", c, "high", [A("mom", -1.6, 0, 10, "hollowShock", lift=12, bob=0.1), A("pip", 0.6, 0.4, -10, "blank", lift=12.6, bob=0.1), A("brock", 2.8, -0.4, -20, "hollowShock", lift=11.4, bob=0.1)],
  cam([0.6, 16.4, 0], [1.5, 16.0, 12], push=0.08), crowds=FLOAT(41, 8, 22, n=24, mood="stunned", area=(-10, -14, 10, -4)))
c = P(28, "そして")
S("fall", c, "high", [], cam([0, 14, -6], [8, 22, 24], push=0.0, shake=TREMBLE(0, 30)), crowds=FLOAT(42, 16, 30, rise=-0.35, mood="falling", n=60, tumble=0.8), sound="whoosh", sfx=[PANIC(-6), {"type": "whoosh_air", "at": 0}])

# ================================================================ 7. the flattest voice (lines 29-31)
c = P(29, "ゆっくり")
S("brockfall", c, "high", [A("brock", 0, 0, 10, "scream", lift=LIFT((0, 18), (UF(1), 9, "in")), roll=20, clips=[("armsUp", F(0))])], cam([0, 22, 0], [2, 24, 12], push=0.0, to=[2, 15, 12], pan=[0, 13, 0]), crowds=FLOAT(43, 10, 24, rise=-0.3, mood="falling", n=30, tumble=0.8), sfx=[PANIC(-8)])
c = P(29, "くすっと")
S("think", c, "fest", [Y(0, -2, 0, "deadpan", look=[0.03, -0.05], talk=False)], close(0, -2, push=0.06, whip=-7), crowds=FLOAT(44, 12, 26, rise=-0.25, mood="falling", n=30), sfx=[whoosh(), PANIC(-14)])
c = P(30, "マイク")
S("mic", c, "fest", [Y(0, -2, 0, "deadpan", clips=[HELD("presentPlate")], talk=False)], med(0, -2, side=2.5, push=0.18), vfx=[props(*MIC(0, -2, 0), *SPEAKERS)], sfx=[{"type": "click", "at": 3}])
c = P(30, "平らな")
S("flat", c, "fest", [Y(0, -2, 0, "deadpan", talk=False)], close(0, -2, push=0.05), vfx=[props(*MIC(0, -2, 0))], sfx=[{"type": "clock_tick", "at": 0, "gain": -6}])
c = P(31, "こちら")
S("announce", c, "fest", [Y(0, -2, 0, "deadpan", talk=True)], close(0, -2, side=-1.4, push=0.04), vfx=[props(*MIC(0, -2, 0))])
c = P(31, "みなさん")
S("falling", c, "high", [], cam([0, 14, -6], [10, 6, 24], push=0.1, shake=TREMBLE(0, 30)), crowds=FLOAT(45, 10, 24, rise=-0.25, mood="falling", n=60, tumble=0.8), sfx=[PANIC(-10)])
c = P(31, "以上")
S("over", c, "fest", [Y(0, -2, 0, "deadpan", talk=True)], close(0, -2, push=0.03), vfx=[props(*MIC(0, -2, 0))], sfx=[{"type": "click", "at": WD(P(31, "以上"))}])

# ================================================================ 8. the giggle (lines 32-34)
c = P(32, "最初に")
S("mikotolaugh", c, "high", [A("mikoto", 0, 0, 0, "scream", faces=[(P(32, "笑った"), "laugh")], lift=LIFT((0, 13), (WD(P(32, "笑った")), 10.5), (UF(1), 10, "out")), roll=10, bob=0.2)],
  close(0, 0, side=1.4, y=10.6, push=0.03), crowds=FLOAT(46, 8, 24, rise=-0.12, mood="falling", n=24), sfx=[pop(WD(P(32, "笑った")), gain=3)])
c = P(32, "やっぱり")
S("ofcourse", c, "fest", [Y(0, -2, 0, "smug", talk=False)], close(0, -2, side=1.2, push=0.05), vfx=[props(*MIC(0, -2, 0))], sfx=[pop(0)])
c = P(33, "次に")
S("brocklaugh", c, "high", [A("brock", 0, 0, -10, "laugh", lift=LIFT((0, 9), (UF(1), 8.4)), bob=0.25, roll=-10, clips=[("cheerLoop", F(0))])], close(0, 0, side=-1.4, y=8.6, push=0.04), crowds=FLOAT(47, 6, 18, rise=-0.04, n=24), sfx=[pop(0), CHEER(-14)])
c = P(33, "ママ")
S("momlaugh", c, "high", [A("mom", -1.2, 0, 10, "laugh", lift=LIFT((0, 7), (UF(1), 6.4)), bob=0.25), A("pip", 1.2, 0.3, -10, "laugh", lift=LIFT((0, 8), (UF(1), 7.3)), bob=0.3)],
  cam([0, 11, 0], [1.5, 11.2, 11], push=0.06), crowds=FLOAT(48, 5, 16, rise=-0.04, n=24), sfx=[pop(0)])
c = P(33, "そして")
S("everyone", c, "high", [], cam([0, 8, -6], [12, 12, 24], push=0.1), vfx=[FW()], crowds=FLOAT(49, 3, 18, rise=-0.05, mood="laugh", n=70), sfx=[CHEER(-6)])
c = P(34, "5センチ")
S("drift", c, "fest", [], cam([0, 4, -6], [3, 6, 12], push=0.18), vfx=[FW(), LEAVES()], crowds=FLOAT(50, 0.5, 9, rise=-0.04, mood="laugh", n=40, tumble=0.15), sfx=[CHEER(-10)])
c = P(34, "木の葉")
S("land", c, "fest", [A("mom", -1.4, -2, 15, "laugh", lift=LIFT((0, 1.6), (UF(1), 0, "out")), bob=0.1), A("pip", 1.2, -2.4, -15, "bigHappy", lift=LIFT((0, 2.4), (UF(1), 0.2, "out")))],
  med(0, -2, side=1.2, push=0.18), vfx=[LEAVES((0, 8, -2))], sfx=[pop(UF(0.9))])

# ================================================================ 9. coda (lines 35-37)
c = P(35, "今")
S("kitchen", c, "morning", [Y(0.5, -2.5, -30, "deadpan", talk=False)], cam([-1.5, 3.6, -4.5], [6, 5.5, 6.5], push=0.15), vfx=[{"type": "fox", "pos": [-2.4, 1.75, -4.5], "yaw": 50, "size": 0.32, "eyes": -1}],
  sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(35, "毎朝")
S("tricks", c, "morning", [Y(0.5, -2.5, -30, "deadpan", talk=False)], cam([-2.4, 2.6, -4.5], [0, 3.2, -0.5], push=0.05),
  vfx=[{"type": "fox", "pos": [-2.4, 1.75, -4.5], "yaw": 40, "size": 0.32, "eyes": -1, "wink": WD(P(35, "笑わせ"))}, {"type": "skyText", "text": "ｗ", "pos": [-1.6, 3.6, -4.2], "height": 0.6, "color": "#7fd8ff", "appear": WD(P(35, "笑わせ"))}],
  sfx=[pop(WD(P(35, "笑わせ")))])
c = P(36, "ミコト")
S("school", c, "late", [A("mikoto", -1.4, -6, 20, "happyArcs", faces=[(P(36, "見て"), "laugh")], lift=LIFT((0, 0), (WD(P(36, "浮く")), 0.1), (UF(1), 1.4, "out")), bob=0.1), Y(1.6, -6.4, -20, "deadpan", talk=False)],
  med(0.1, -6.2, side=0.4, push=0.18), crowds=[crowd([-4.5, -60, 4.5, -14], 12, "water", 0, 0, 51, mood="calm", walk=0.5, walkDir=0, bothWays=True, **JP)], sfx=[pop(WD(P(36, "浮く")))])
c = P(37, "昨日")
S("me", c, "late", [Y(0.5, -6, 0, "deadpan", faces=[(P(37, "浮いた"), "happyArcs")], talk=False)], close(0.5, -6, push=0.06), sfx=[pop(WD(P(37, "浮いた")))])
c = P(37, "5センチ")
S("fivecm", c, "late", [Y(0.5, -6, 0, "happyArcs", lift=LIFT((0, 0), (8, 0.3, "out")), bob=0.04, talk=False), A("mikoto", -2.4, -6.6, 25, "laugh", lift=1.2, bob=0.1)],
  cam([0, 1.2, -6.2], [1.6, 0.7, 0.6], push=0.08), sfx=[pop(4)])

# ---------------------------------------------------------------- resolve time tokens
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
    for k in ("actors", "vfx", "setParams", "sfx"):
        if k in s: s[k] = resolve(s[k], s["cue"], frames)
    s["camera"] = resolve(s["camera"], s["cue"], frames)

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
story = {"audio": "audio/laugh-float.ja.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
