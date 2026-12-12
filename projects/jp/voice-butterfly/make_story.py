"""Writes story.json for 「声が蝶になる世界🦋」 (voice-butterfly, video #7, Japanese narration).
usage: python projects/jp/voice-butterfly/make_story.py   (run from the studio folder)
Looks and scenes come from _story_head.py (shared with shadow-out); cues P(line, prefix) count caption phrases (chunks.txt).
WD(phrase) / UF(fraction) inside a shot are resolved to local frames at the end; F(n) = a clip at local frame n."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_story_head.py"), encoding="utf-8").read())
SCENES["festival"] = dict(set="japanStreet", setParams={"night": True}, look="DAY_SUN", lookOverrides=NIGHT, shadow=SH)
SCENES["street"] = dict(set="japanStreet", look="DAY_SUN", lookOverrides=J_DAY, shadow=SH)

# ---------------------------------------------------------------- dressing
def at(x, z, yaw, lx, y, lz):
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return [x + lx * c + lz * s, y, z - lx * s + lz * c]
DESK = lambda x, z: [dict(shape="box", pos=[x, 2.3, z], size=[2.6, 0.18, 1.7], color="#b8895a")] + [dict(shape="box", pos=[x + sx, 1.15, z + sz], size=[0.14, 2.3, 0.14], color="#7a7e86") for sx in (-1.15, 1.15) for sz in (-0.7, 0.7)]
BOARD = [dict(shape="box", pos=[0, 5.6, -10.8], size=[13, 4.2, 0.2], color="#2f5a44"), dict(shape="box", pos=[0, 3.4, -10.6], size=[13.4, 0.2, 0.5], color="#8a6a48")]
DRESS.update({"class": [p for x in (-6.8, 6.8) for z in (-1.0, -5.0) for p in DESK(x, z)] + BOARD, "home": FRIDGE})
for k in ("street", "festival", "night", "dark", "dawn"): DRESS.pop(k, None)
def LANTERNS(z0=-6, z1=-34, rows=5, y=12):
    it, cols = [], ["#ff6a4a", "#ffd84a", "#ff9ac8", "#7ad8ff", "#f6f0e0"]
    for r in range(rows):
        z = z0 + (z1 - z0) * r / max(1, rows - 1)
        it.append(dict(shape="box", pos=[0, y + 0.8, z], size=[13, 0.05, 0.05], color="#2a2222"))
        for k in range(7): it.append(dict(shape="cyl", pos=[-5.4 + k * 1.8, y + 0.25 * math.sin(k + r), z], size=[0.3, 0.55], color=cols[(k + r) % 5], glow=0.45))
    return it
STALL = [dict(shape="box", pos=[sx * 4.6, 1.2, z], size=[2.6, 2.4, 2.2], color="#8a6a48") for sx in (-1, 1) for z in (-14, -24)] + \
        [dict(shape="box", pos=[sx * 4.6, 3.3, z], size=[3.2, 0.25, 2.8], color=c, glow=0.25, rotX=10) for (sx, z, c) in ((-1, -14, "#e84a5a"), (1, -14, "#3a8ad8"), (-1, -24, "#f6d24a"), (1, -24, "#7ad08a"))]
FEST_DRESS = LANTERNS() + STALL
KURA = [dict(shape="box", pos=[0, 5, -52], size=[14, 10, 10], color="#efebe2"), dict(shape="box", pos=[0, 1.0, -52], size=[14.2, 2.0, 10.2], color="#3a3a40"),
        dict(shape="box", pos=[0, 10.8, -52], size=[16, 1.6, 12], color="#24242a"), dict(shape="box", pos=[0, 3.6, -46.9], size=[4.6, 6.2, 0.3], color="#2a2226")]
KURA_OPEN = KURA[:3] + [dict(shape="box", pos=[-3.4, 3.6, -45.6], size=[0.3, 6.2, 2.4], color="#2a2226", rotY=60), dict(shape="box", pos=[0, 3.6, -47.05], size=[4.4, 6.0, 0.1], color="#0a0810")]
def MEGA(x, z, yaw=0):
    return [dict(shape="cyl", pos=at(x, z, yaw, -0.6, 4.4, 1.2), size=[0.55, 1.3, 0.2], color="#f2f2ee", rotX=90, rotY=yaw), dict(shape="cyl", pos=at(x, z, yaw, -0.6, 4.4, 1.9), size=[0.56, 0.1], color="#d8302a", rotX=90, rotY=yaw)]
def MIC(x, z, yaw=0):
    return [dict(shape="cyl", pos=at(x, z, yaw, -0.9, 4.0, 0.9), size=[0.1, 1.0], color="#2a2a2e", rotX=35, rotY=yaw), dict(shape="cyl", pos=at(x, z, yaw, -0.9, 4.45, 1.25), size=[0.22, 0.3], color="#8a8e96", rotY=yaw)]
SPEAKERS = [dict(shape="box", pos=[sx, 8.2, -10], size=[1.4, 2.0, 1.2], color="#2a2a2e") for sx in (-6, 6)] + [dict(shape="cyl", pos=[sx, 4.1, -10], size=[0.15, 8.2], color="#5a5a5e") for sx in (-6, 6)]
DECOR = [dict(shape="box", pos=[x, 7.8, -10.6], size=[1.6, 1.6, 0.05], color="#f4f6fa", glow=0.4, rotZ=45) for x in (-6, -2, 2, 6)]

# ---------------------------------------------------------------- butterflies, web, spider
YEL, RED, PINK, GREY = "#ffd84a", "#ff4a4a", "#ff8ac8", "#a2a2ac"
MIXED = [YEL, RED, PINK, "#7ad8ff", "#9aff8a", "#b08aff"]
WEBC = dict(centre=[0, 24, -24], radius=28, pitch=-75)
def DRIFT(c=(0, 6, -10), n=30, cols=MIXED, size=(0.6, 1.2), box=(10, 5, 10)): return {"type": "butterflies", "mode": "drift", "centre": list(c), "box": list(box), "count": n, "colors": cols, "size": list(size)}
def FLY(frm, to, cols, n=1, size=(0.4, 0.5), f0=0, f1=40): return {"type": "butterflies", "mode": "fly", "from": list(frm), "to": list(to), "count": n, "colors": cols, "size": list(size), "f0": f0, "f1": f1}
WEB = lambda **kw: {"type": "web", **WEBC, "sag": 3, **kw}
CAUGHT = lambda n=90, size=(1.4, 3.6): {"type": "butterflies", "mode": "web", **WEBC, "count": n, "colors": MIXED, "size": list(size)}
BURST = lambda t0=0: {"type": "butterflies", "mode": "burst", **WEBC, "count": 220, "colors": MIXED, "size": [1.0, 2.6], "t0": t0}
SPIDER = lambda **kw: {"type": "spider", "pos": [0, 0, -40], "size": 1.7, **kw}
MASK = [0, 5.8, -36.4]   # the mask on the spider at SPIDER()
HAIR = ["#17120f", "#2a1c14", "#3a2618", "#5a3a24", "#8a5a30", "#b08050", "#c8a878", "#6a6e74", "#d88aa8"]
def CROWD(seed=1, mood="calm", area=(-5, -30, 5, -10), n=24, walk=0.3, cheer=0.0):
    return [crowd(list(area), n, "water", 0, cheer, seed, mood=mood, walk=walk, walkDir=0, bothWays=True, hairs=HAIR)]
def CLASS(mood="cheer", seed=1): return [crowd([-7.5, -10, 7.5, -8], 12, "water", 0, 0.3, seed, mood=mood, hairs=HAIR), crowd([-8, -7.2, -3.6, -6], 4, "water", 0, 0.3, seed + 2, mood=mood, hairs=HAIR)]
MOUTH = lambda x, z, y=4.3: [x, y, z + 0.7]
def Y(x, z, yaw=0, face="deadpan", **kw): return A("yuki", x, z, yaw, face, **kw)
CHEER = lambda g=-12: {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": g}

# ================================================================ 1. the law (lines 1-4)
c = P(1, "この")
S("world", c, "street", [], cam([0, 4.5, -16], [3, 6, 8], push=0.2, rise=1), vfx=[DRIFT((0, 5.5, -12), 40, box=(12, 4, 16))], crowds=CROWD(1, "calm", walk=0.5), sound="whoosh", sfx=[pop(WD(P(1, "蝶")))])
c = P(1, "声が")
S("first", c, "street", [A("aya", -1.4, -6, 30, "neutralTalk", talk=True), A("pip", 1.4, -6.4, -30, "happyArcs")], med(0, -6.2, side=1, push=0.18),
  vfx=[FLY(MOUTH(-1.4, -6), (2, 8, -2), MIXED, 3, (0.5, 0.8), 2, 40)], crowds=CROWD(2), sfx=[pop(4)])
c = P(2, "笑い")
S("laugh", c, "street", [A("pip", 0, -6, 0, "laugh", clips=[("cheerLoop", F(0))], talk=False)], close(0, -6, push=0.05, whip=7), vfx=[FLY(MOUTH(0, -6), (0, 9, 0), [YEL], 6, (0.5, 0.8), 0, 30)], sfx=[whoosh(), pop(3)])
c = P(2, "怒鳴り")
S("shout", c, "home", [A("mom", -3, -4, 25, "angryTalk", talk=True)], close(-3, -4, side=1.8, push=0.05), vfx=[FLY(MOUTH(-3, -4), (1, 9, 3), [RED], 4, (0.9, 1.3), 0, 26)], sfx=[pop(2), {"type": "transition", "at": 0}])
c = P(2, "告白")
S("confess", c, "street", [A("aya", 0, -6, 0, "worried", faces=[(P(2, "ピンク"), "happyArcs")], talk=False)], close(0, -6, side=-1.4, push=0.05), vfx=[FLY((6, 5, -2), (0.4, 4.8, -5.2), [PINK], 1, (0.9, 1.0), 0, 30)],
  sfx=[pop(WD(P(2, "ピンク")))])
c = P(3, "大きな")
S("big", c, "street", [A("brock", 0, -7, 0, "scream", clips=[("castUpBoth", F(0))], talk=False)], med(0, -7, side=2, push=0.15), vfx=[FLY(MOUTH(0, -7), (0, 12, 2), [RED], 1, (3.4, 3.6), 2, 40)], sfx=[{"type": "whoosh_air", "at": 2}])
c = P(4, "でも")
S("weird", c, "street", [Y(0, -5, 0, "smug")], close(0, -5, push=0.06, whip=-7), vfx=[DRIFT((0, 6, -8), 10)], sfx=[whoosh()])
c = P(4, "町はずれ")
S("kura", c, "street", [], cam([0, 6, -50], [3, 6, -18], push=0.15), vfx=[props(*KURA), DRIFT((0, 6, -24), 30, box=(10, 4, 6))], sfx=[{"type": "riser_fear", "at": 0, "gain": -12}])

# ================================================================ 2. Yuki (lines 5-9)
c = P(5, "ぼくは")
S("yuki", c, "street", [Y(0, -5, 0, "neutralTalk", faces=[(P(5, "声が"), "deadpan")])], med(0, -5, side=2.5, push=0.2), vfx=[DRIFT((0, 6, -9), 14)], crowds=CROWD(5), sfx=[{"type": "transition", "at": 0}])
c = P(5, "小さい")
S("tiny", c, "street", [Y(0, -5, 0, "deadpan", talk=[P(5, "小さい"), P(5, "小さい")])], close(0, -5, push=0.04), vfx=[FLY(MOUTH(0, -5), (0.8, 5.6, -2.5), [GREY], 1, (0.35, 0.36), 0, 50)], sfx=[pop(2, gain=-6)])
c = P(5, "ぼくの")
S("fingertip", c, "street", [Y(0, -5, 0, "deadpan", look=[0.03, 0.04], talk=False)], cam([0.9, 4.6, -3.6], [1.4, 4.8, -1.6], push=0.05), vfx=[FLY((0.9, 4.6, -3.6), (1.0, 4.7, -3.5), [GREY], 1, (0.35, 0.36), 0, 5)])
c = P(6, "ブロック")
S("crow", c, "street", [A("brock", 0, -7, 15, "laugh", clips=[("cheerLoop", F(0))], talk=False)], med(0, -7, side=2, push=0.15, whip=7), vfx=[FLY(MOUTH(0, -7), (4, 9, 0), [YEL], 1, (3.0, 3.2), 0, 34)], sfx=[whoosh(), {"type": "whoosh_air", "at": 4}])
c = P(7, "ブロック")
S("moth", c, "class", [A("brock", 0, -4, -10, "smug", faces=[(P(7, "蛾"), "laugh")], clips=[("pointUp", P(7, "蛾"))], talk=[P(7, "ぼくを"), P(7, "呼ぶ")])], close(0, -4, side=-1.4, push=0.05),
  vfx=[FLY(MOUTH(0, -4), (2, 8, 0), [YEL], 2, (1.8, 2.2), 6, 30)], crowds=CLASS("cheer", 7), sound="whoosh", sfx=[{"type": "transition", "at": 0}, pop(WD(P(7, "蛾")))])
c = P(7, "今は")
S("class", c, "class", [Y(0, -3, 0, "deadpan", talk=False)], cam([0, 4.2, -5], [3, 6.5, 9], push=0.2), vfx=[DRIFT((0, 6.5, -7), 24, [YEL], box=(12, 3, 4))], crowds=CLASS("cheer", 8), sfx=[CHEER(-14)])
c = P(8, "おばあちゃん")
S("grandma", c, "home", [A("grandma", -3, -4, 25, "dotSmile", talk=True)], med(-3, -4, side=2.5, push=0.2), sfx=[{"type": "transition", "at": 0}])
c = P(8, "小さい")
S("saying", c, "home", [A("grandma", -3, -4, 25, "neutralTalk", faces=[(P(8, "届く"), "smug")], clips=[("pointUp", P(8, "遠く"))], talk=True)], close(-3, -4, side=1.8, push=0.05),
  vfx=[FLY(MOUTH(-3, -4), (-1, 9, 4), [GREY], 1, (0.4, 0.42), 4, 50)])
c = P(9, "声の")
S("bias", c, "home", [Y(0.5, -3, -20, "deadpan", look=[0.04, 0], talk=False)], close(0.5, -3, side=-1.6, push=0.05), sfx=[pop(WD(P(9, "思ってた")))])

# ================================================================ 3. the Thread Princess (lines 10-15)
c = P(10, "そして")
S("festival", c, "festival", [], cam([0, 5, -24], [3, 7, 8], push=0.18), vfx=[props(*FEST_DRESS), DRIFT((0, 6, -16), 50, box=(12, 4, 18))], crowds=CROWD(10, "cheer", (-4, -30, 4, -8), 34, cheer=0.4),
  sound="whoosh", sfx=[{"type": "transition", "at": 0}, CHEER(-10)])
c = P(10, "文化祭")
S("stalls", c, "festival", [Y(1, -7, 0, "deadpan", talk=False), A("aya", -1.5, -7.5, 20, "laugh")], med(0, -7.3, side=1, push=0.18), vfx=[props(*FEST_DRESS), DRIFT((0, 6, -10), 30)],
  crowds=CROWD(11, "cheer", (-4, -26, 4, -12), 20, cheer=0.4), sfx=[CHEER(-12)])
c = P(11, "町はずれ")
S("door", c, "festival", [], cam([0, 4, -46], [2, 4.5, -32], push=0.15), vfx=[props(*KURA)], sfx=[{"type": "riser_fear", "at": 0, "gain": -6}])
c = P(11, "ギイ")
S("creak", c, "festival", [], cam([0, 4, -46], [1.5, 4.2, -36], push=0.05, shake=TREMBLE(0, 30)), vfx=[props(*KURA_OPEN)], sound="hit", sfx=[{"type": "loading_anim", "at": 0, "gain": -6}])
c = P(12, "出てきた")
S("spider", c, "festival", [], cam([0, 7, -40], [5, 2.5, -14], push=0.08, shake=TREMBLE(4, 30)), vfx=[props(*KURA_OPEN), SPIDER(appear=0)], sound="hit",
  sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -10}])
c = P(12, "顔")
S("mask", c, "festival", [], cam(MASK, [2, 6.4, -26], push=0.08), vfx=[props(*KURA_OPEN), SPIDER()], sfx=[{"type": "camera_shutter", "at": 0, "gain": -8}])
c = P(12, "糸姫")
S("princess", c, "festival", [A("brock", 3.4, -16, 200, "hollowShock", talk=False)], cam([0, 7, -40], [-3, 3.5, -8], push=0.1), vfx=[props(*KURA_OPEN), SPIDER(eyes=0)], sound="hit")
c = P(13, "糸姫は")
S("spin", c, "festival", [], cam(WEBC["centre"], [4, 3, 10], push=0.05), vfx=[props(*FEST_DRESS), WEB(appear=0), SPIDER(pos=[0, 0, -40])], crowds=CROWD(14, "stunned", (-4, -24, 4, -6), 24, walk=0), sfx=[{"type": "riser_burst", "at": 0, "gain": -6}])
c = P(13, "銀の")
S("web", c, "festival", [], cam([0, 22, -24], [0, 3, -2], push=0.06), vfx=[props(*FEST_DRESS), WEB(), DRIFT((0, 8, -14), 30)], crowds=CROWD(15, "stunned", (-4, -24, 4, -6), 24, walk=0), sfx=[pop(4)])
c = P(14, "飛んで")
S("caught", c, "festival", [], cam([0, 18, -20], [3, 3, 4], push=0.05), vfx=[props(*FEST_DRESS), WEB(), FLY((0, 6, -12), (0, 22, -22), MIXED, 40, (1.0, 2.2), 0, 30)], crowds=CROWD(16, "stunned", n=18, walk=0), sfx=[whoosh()])
c = P(14, "ひとつ")
S("all", c, "festival", [], cam([0, 22, -24], [-3, 4, 0], push=0.06), vfx=[props(*FEST_DRESS), WEB(), CAUGHT()], sound="hit")
c = P(15, "町から")
S("silent", c, "festival", [Y(0.5, -7, 0, "deadpan", talk=False), A("aya", -1.6, -7.6, 20, "hollowShock"), A("pip", 2.2, -7.8, -20, "hollowShock")], med(0.2, -7.4, side=1, push=0.18),
  vfx=[props(*FEST_DRESS), WEB(), CAUGHT(40)], crowds=CROWD(17, "stunned", (-4, -24, 4, -12), 16, walk=0), sfx=[{"type": "hiss", "at": 0, "gain": -16}])

# ================================================================ 4. the loud ones fail (lines 16-18)
c = P(16, "ブロック")
S("brockshout", c, "festival", [A("brock", 0, -8, 0, "scream", clips=[("castUpBoth", F(0))], talk=False)], close(0, -8, push=0.04, whip=7), vfx=[props(*FEST_DRESS)], sfx=[whoosh()])
c = P(16, "カラス")
S("crowfly", c, "festival", [A("brock", 0, -8, 0, "scream", clips=[HELD("castUpBoth")], talk=False)], cam([0, 10, -14], [3, 3, 2], push=0.05), vfx=[props(*FEST_DRESS), WEB(), CAUGHT(60), FLY(MOUTH(0, -8), (2, 21, -18), [RED], 1, (3.2, 3.4), 0, 44)],
  sfx=[{"type": "whoosh_air", "at": 0}, pop(UF(0.9), gain=2)])
c = P(17, "委員長")
S("aya", c, "festival", [A("aya", 0, -7, 0, "angryTalk", clips=[HELD("presentPlate")], talk=False)], close(0, -7, side=-1.4, push=0.04, whip=-7), vfx=[props(*FEST_DRESS, *MEGA(0, -7, 0))], sfx=[whoosh()])
c = P(17, "もっと")
S("bigger", c, "festival", [A("aya", 0, -7, 0, "scream", clips=[HELD("presentPlate")], talk=False)], cam([0, 9, -12], [3, 3, 2], push=0.05), vfx=[props(*FEST_DRESS, *MEGA(0, -7, 0)), WEB(), CAUGHT(60), FLY(MOUTH(0, -7, 4.4), (-3, 21, -20), [RED], 1, (5.0, 5.2), 0, 22)],
  sfx=[{"type": "whoosh_air", "at": 0}, pop(UF(0.7), gain=2)])
c = P(18, "町長")
S("mayor", c, "festival", [A("mayor", 0, -9, 0, "angryTalk", clips=[HELD("presentPlate")], talk=False)], med(0, -9, side=2, push=0.15), vfx=[props(*FEST_DRESS, *MIC(0, -9, 0), *SPEAKERS)], sfx=[{"type": "click", "at": 2}])
c = P(18, "巣が")
S("sag", c, "festival", [], cam([0, 18, -20], [5, 2, 6], push=0.05), vfx=[props(*FEST_DRESS), WEB(sag=8), CAUGHT(120, (1.6, 4.4)), FLY((0, 6, -9), (3, 20, -22), [RED], 1, (6, 6.2), 0, 20)], sound="hit")

# ================================================================ 5. the whisper (lines 19-26)
c = P(19, "ぼくは")
S("lookup", c, "festival", [Y(0, -7, 0, "deadpan", look=[0, -0.05], talk=False)], close(0, -7, push=0.05), vfx=[props(*FEST_DRESS)], sfx=[{"type": "riser", "at": 0, "lead": 1.84, "gain": -6}])
c = P(19, "網の")
S("holes", c, "festival", [], cam([0, 24, -24], [0, 6, -14], push=0.12), vfx=[props(*FEST_DRESS), WEB(), CAUGHT(70)])
c = P(20, "わかった")
S("realise", c, "festival", [Y(0, -7, 0, "blank", faces=[(P(20, "捕まる"), "deadpan")], talk=False)], close(0, -7, side=1.4, push=0.05, whip=6), vfx=[props(*FEST_DRESS)], sound="hit", sfx=[whoosh()])
c = P(20, "捕まる")
S("onlybig", c, "festival", [], cam([0, 23, -24], [4, 12, -6], push=0.08), vfx=[WEB(), CAUGHT(90, (2.0, 4.6))])
c = P(21, "ぼくは")
S("usual", c, "festival", [Y(0, -7, 0, "deadpan", talk=False)], med(0, -7, side=2, push=0.18), vfx=[props(*FEST_DRESS), WEB(), CAUGHT(40)], crowds=CROWD(21, "stunned", (-4, -24, 4, -12), 16, walk=0))
c = P(21, "あの")
S("um", c, "festival", [Y(0, -7, 0, "deadpan", talk=True)], close(0, -7, push=0.03), vfx=[props(*FEST_DRESS), FLY(MOUTH(0, -7), (0.6, 7, -9), [GREY], 1, (0.4, 0.42), 2, 40)], sfx=[pop(2, gain=-4)])
c = P(22, "灰色")
S("greyfly", c, "festival", [], cam([0.5, 10, -12], [2.5, 8, -6], push=0.05, rise=4), vfx=[props(*FEST_DRESS), WEB(), CAUGHT(50), FLY((0.5, 8, -11), (0.5, 14, -15), [GREY], 1, (0.45, 0.46), 0, 40)])
c = P(22, "網の")
S("through", c, "festival", [], cam([0, 21.5, -20], [3, 18, -12], push=0.05), vfx=[WEB(), CAUGHT(70), FLY((0.3, 17, -16), (0.3, 27, -26), [GREY], 1, (0.5, 0.52), 0, 34)], sfx=[pop(UF(0.5), gain=2)])
c = P(23, "まっすぐ")
S("toher", c, "festival", [], cam(MASK, [3, 7, -28], push=0.05), vfx=[props(*KURA_OPEN), SPIDER(), FLY((3, 9, -28), (0.2, 6.0, -35.9), [GREY], 1, (0.5, 0.52), 0, 36)], sfx=[whoosh()])
c = P(24, "ぼくは")
S("more", c, "festival", [Y(0, -7, 0, "deadpan", look=[0, -0.03], talk=False)], close(0, -7, side=-1.4, push=0.04), vfx=[props(*FEST_DRESS)])
c = P(24, "ずっと")
S("alone", c, "festival", [Y(0, -7, 0, "dotSmile", talk=True)], close(0, -7, push=0.03), vfx=[props(*FEST_DRESS), FLY(MOUTH(0, -7), (0.6, 8, -12), [GREY], 2, (0.4, 0.42), 2, 40)], sfx=[pop(4, gain=-4)])
c = P(25, "糸姫")
S("reply", c, "festival", [], cam(MASK, [1.6, 6.0, -29], push=0.06), vfx=[props(*KURA_OPEN), SPIDER(), FLY((0, 5.3, -36.3), (1.2, 6.2, -30), [GREY], 1, (0.45, 0.46), WD(P(25, "灰色")) if False else 20, 60)], sfx=[pop(20, gain=-2)])
c = P(26, "さびしかった")
S("lonely", c, "festival", [], cam(MASK, [0.8, 5.9, -30.5], push=0.04), vfx=[props(*KURA_OPEN), SPIDER(), FLY((0, 5.3, -36.3), (0.9, 6.1, -31), [GREY], 1, (0.45, 0.46), 0, 30)])

# ================================================================ 6. release (lines 27-29)
c = P(27, "巣が")
S("undo", c, "festival", [], cam([0, 20, -22], [4, 4, 4], push=0.05), vfx=[props(*FEST_DRESS), WEB(undo=0), CAUGHT(90)], sound="hit", sfx=[{"type": "riser_burst", "at": 0, "gain": -4}])
c = P(28, "何千")
S("burst", c, "festival", [], cam([0, 18, -22], [2, 3, 6], push=0.05), vfx=[props(*FEST_DRESS), BURST(0)], crowds=CROWD(28, "cheer", (-4, -24, 4, -6), 24, walk=0, cheer=0.6), sound="whoosh",
  sfx=[{"type": "whoosh_air", "at": 0}, CHEER(-8)])
c = P(28, "いっせい")
S("sky", c, "festival", [Y(0, -7, 0, "deadpan", look=[0, -0.05], talk=False)], cam([0, 14, -16], [1.5, 2.5, -1], push=0.05), vfx=[props(*FEST_DRESS), BURST(-20)], crowds=CROWD(29, "cheer", (-4, -24, 4, -10), 20, walk=0, cheer=0.7), sfx=[CHEER(-8)])
c = P(29, "町じゅう")
S("back", c, "festival", [A("brock", -1.4, -7, 20, "laugh", clips=[("cheerLoop", F(0))]), A("aya", 1.6, -7.4, -20, "laugh", clips=[("cheerLoop", F(5))])], med(0, -7.2, side=1, push=0.18),
  vfx=[props(*FEST_DRESS), DRIFT((0, 7, -10), 60, box=(12, 5, 12))], crowds=CROWD(30, "cheer", (-4, -24, 4, -10), 24, cheer=0.6), sfx=[CHEER(-6), pop(0)])

# ================================================================ 7. coda (lines 30-33)
c = P(30, "今")
S("decor", c, "class", [Y(1.5, -3, -20, "deadpan", talk=False)], cam([-1, 5.5, -9], [3, 5.5, 4], push=0.15),
  vfx=[props(*DECOR), {"type": "web", "centre": [-4, 7.6, -10.4], "radius": 2.4, "glow": 0.3}, {"type": "spider", "pos": [-4, 0, -8], "size": 0.4}, DRIFT((0, 7, -8), 12, box=(10, 2, 3))],
  sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(30, "糸が")
S("pretty", c, "class", [], cam([-4, 7.6, -10.4], [-3, 7.4, -6], push=0.08), vfx=[props(*DECOR), {"type": "web", "centre": [-4, 7.6, -10.4], "radius": 2.4, "glow": 0.5}], sfx=[pop(4)])
c = P(31, "ブロック")
S("nomoth", c, "street", [A("brock", -1.2, -6, 25, "dotSmile", talk=False), Y(1.4, -6.2, -25, "deadpan", talk=False)], med(0.1, -6.1, side=0.5, push=0.18), vfx=[DRIFT((0, 6, -10), 14)], crowds=CROWD(31), sfx=[{"type": "transition", "at": 0}])
c = P(32, "最近")
S("lesson", c, "street", [A("brock", -1.2, -6, 25, "nervous", talk=False), Y(1.4, -6.2, -25, "deadpan", talk=False)], close(0.1, -6.1, side=0.8, dist=10, push=0.05),
  vfx=[FLY(MOUTH(-1.2, -6), (-1, 6, -2), [PINK], 1, (2.8, 3.0), WD(P(32, "小声")) if False else 14, 50)], sfx=[pop(14, gain=2)])
c = P(33, "告白")
S("forconfess", c, "street", [Y(1.4, -6.2, -25, "deadpan", faces=[(P(33, "告白"), "smug")], talk=False)], close(1.4, -6.2, side=-1.2, push=0.04), vfx=[DRIFT((1, 6, -8), 6, [PINK], (1.2, 1.6), (4, 2, 3))])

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
story = {"audio": "audio/voice-butterfly.ja.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": 720, "height": 1280, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
