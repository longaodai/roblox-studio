"""Writes story.json for 「手紙が鶴になる世界🕊️」 (paper-cranes, JP video #8).
usage: python projects/jp/paper-cranes/make_story.py   (run from the studio folder)
Cues: P(line, prefix) / L(line) count caption phrases (chunks.txt). WD(phrase) / UF(fraction) are local frames.
New engine pieces (src/engine/vfx/skies.ts): cranes (letters that fly; perch = the Paper Keeper; crumpled foil = Yuki's),
inkCloud (the Ink Cloud). Old Shiwa = cast "shiwa"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_story_head.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "..", "_jp4_common.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
INK = {"sky": {"top": "#3a3a46", "horizon": "#6a6a74", "gradientHeight": 0.5, "haze": "#7a7a84", "hazeHeight": 0.08, "cloudLight": "#8a8a94", "cloudDark": "#2a2a34", "cloudCover": 0.7, "cloudScale": 1.1, "cloudSeed": 8},
       "fog": {"color": "#5a5a66", "density": 0.009}, "post": {**J_DAY["post"], "exposure": 0.95, "grade": {**J_DAY["post"]["grade"], "saturation": 0.9}},
       "lights": {"hemi": {"sky": "#b0b4c4", "ground": "#4a4a50", "intensity": 1.5}, "key": {"color": "#d8dce8", "intensity": 1.6, "from": [0.4, 0.7, 0.6], "shadow": True}}}
CLEAN = {**J_DAY, "sky": {**J_DAY["sky"], "top": "#5a8ee0", "horizon": "#f2d8b8", "haze": "#f6e2c8", "cloudCover": 0.25},
         "lights": {"hemi": {"sky": "#e8dcd0", "ground": "#8a7a68", "intensity": 1.05}, "key": {"color": "#ffe6c8", "intensity": 3.0, "from": [0.6, 0.45, 0.6], "shadow": True}}}
SHOP = {**CLASS_ROOM, "wall": "#efe6d2", "wallDark": "#ddd2bc", "mortar": "#d4c8ae", "tile": "#c8b490", "tileDark": "#b49e78", "floor": "#9a7a52", "floorDark": "#7a5c3a",
        "window": {**CLASS_ROOM["window"], "sky": "#cfe0f2", "glow": 0.7}}
SCENES.update({
    "town":  dict(set="japanStreet", look="DAY_SUN", lookOverrides=J_DAY, shadow=SH),
    "ink":   dict(set="japanStreet", look="DAY_SUN", lookOverrides=INK, shadow=SH),
    "clean": dict(set="japanStreet", look="DAY_SUN", lookOverrides=CLEAN, shadow=SH),
    "shop":  dict(set="kitchen", setParams=SHOP, look="INTERIOR_NEUTRAL", lookOverrides=DAY_ROOM_L, shadow={"focus": [0, 3, -4], "extent": 26}),
    "gran":  dict(set="kitchen", setParams=EVE_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=EVE_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
})
TZ = -78   # the paper tower stands in the lane far down the street
TOWER = [dict(shape="box", pos=[0, 3, TZ], size=[10, 6, 10], color="#f4f2ec"), dict(shape="box", pos=[0, 6.3, TZ], size=[11, 0.6, 11], color="#c8c2b4"),
         dict(shape="box", pos=[0, 10.5, TZ], size=[8, 8, 8], color="#f8f6f0", rotY=45), dict(shape="box", pos=[0, 14.8, TZ], size=[9, 0.6, 9], color="#c8c2b4", rotY=45),
         dict(shape="box", pos=[0, 18.5, TZ], size=[6, 7, 6], color="#f4f2ec"), dict(shape="box", pos=[0, 22.2, TZ], size=[7.4, 0.6, 7.4], color="#e84a5a"),
         dict(shape="box", pos=[0, 23.2, TZ], size=[4.5, 1.4, 4.5], color="#f8f6f0", rotY=45)] + \
        [dict(shape="box", pos=[sx * 4.1, 10.5, TZ + sz * 4.1], size=[0.5, 7, 0.5], color="#d8d2c4") for sx in (-1, 1) for sz in (-1, 1)]
KT = [0, 24.6, TZ]   # the Paper Keeper's perch
BANNERS = [dict(shape="box", pos=[0, 9.5, z], size=[12, 0.05, 0.05], color="#4a4a50") for z in (-14, -24, -34)] + \
          [dict(shape="box", pos=[-5 + k * 1.25, 9.0, z], size=[0.7, 0.9, 0.05], color=["#e84a5a", "#f6c83a", "#4a9ae8", "#ffffff", "#7ac86a"][k % 5], rotZ=45) for z in (-14, -24, -34) for k in range(9)]
for k in ("town", "ink", "clean"): DRESS[k] = TOWER
DRESS["shop"] = [dict(shape="box", pos=[0, 1.4, -6.5], size=[8, 2.8, 1.6], color="#8a6a48"), dict(shape="box", pos=[0, 2.9, -6.5], size=[8.4, 0.2, 1.9], color="#6a4a30")] + \
                [dict(shape="box", pos=[-3 + k * 1.2, 3.2 + (k % 3) * 0.15, -6.6], size=[1.0, 0.3 + (k % 3) * 0.3, 0.8], color=["#f4f2ec", "#ff9ac0", "#9ad0ff", "#ffe07a", "#a8e8a0", "#c8b0ff"][k % 6]) for k in range(6)] + \
                [dict(shape="box", pos=[-6 + k * 2.4, 6.2, -10.4], size=[2.0, 5.5, 0.9], color="#a87a4a") for k in range(6)] + \
                [dict(shape="box", pos=[-6 + k * 2.4, 4.4 + j * 1.6, -10.0], size=[1.8, 0.5, 0.6], color=["#f4f2ec", "#ff9ac0", "#9ad0ff", "#ffe07a"][(k + j) % 4]) for k in range(6) for j in range(3)]
DRESS["gran"] = [dict(shape="box", pos=[-3, 1.0, -5], size=[5, 0.3, 3.4], color="#a8784a"), dict(shape="box", pos=[-3, 0.5, -5], size=[5.4, 1.0, 3.8], color="#c84a3a"),
                 dict(shape="box", pos=[-3.6, 1.25, -5], size=[1.4, 0.2, 1.0], color="#d8d4cc")] + \
                [dict(shape="box", pos=[-4.4 + k * 0.5, 1.3, -4.6 + (k % 2) * 0.4], size=[0.35, 0.12, 0.2], color=["#e84a5a", "#f6c83a", "#c0c4cc"][k % 3]) for k in range(5)]

# ---------------------------------------------------------------- cranes
COLS = ["#ffffff", "#ff9ac0", "#9ad0ff", "#ffe07a", "#a8e8a0", "#c8b0ff", "#ffb07a"]
def STREAM(n=26, c=(0, 9, -20), box=(34, 8, 26), cols=COLS, yaw=90, **kw): return {"type": "cranes", "mode": "stream", "count": n, "centre": list(c), "box": list(box), "colors": cols, "yaw": yaw, **kw}
def SCHOOL(c, r=(10, 6), n=16, cols=COLS, h=4, **kw): return {"type": "cranes", "mode": "school", "count": n, "centre": list(c), "radius": list(r), "colors": cols, "height": h, **kw}
def ONE(path, col="#ffffff", size=1.0, **kw): return {"type": "cranes", "mode": "path", "path": [{"f": f, "pos": list(p)} for f, p in path], "colors": [col], "size": [size], **kw}
def FOIL(path, size=0.8, **kw): return ONE(path, "#d8dce4", size, foil=True, crumpled=True, hop=0.35, **kw)
def FOIL_AT(pos, size=0.7, **kw): return {"type": "cranes", "mode": "perch", "pos": list(pos), "colors": ["#d8dce4"], "size": [size], "foil": True, "crumpled": True, "spread": 0.5, **kw}
def KEEPER(**kw): return {"type": "cranes", "mode": "perch", "pos": list(KT), "colors": ["#fbfaf6"], "size": [10], "yaw": 35, "spread": 0.3, "glow": 0.08, **kw}
def GROUND(c=(0, 0, -14), box=(16, 1, 30), n=40, ink=True, **kw):
    d = {"type": "cranes", "mode": "ground", "count": n, "centre": list(c), "box": list(box), "colors": COLS, "ground": 0.12, **kw}
    if ink: d.update(ink0=-60, ink1=-59)
    return d
def CLOUD(x=0, y=26, z=-46, **kw): return {"type": "inkCloud", "pos": [x, y, z], "size": 26, **kw}
def INKRAIN(op=0.42, col="#1a1a28", n=1500): return {"type": "rain", "color": col, "count": n, "opacity": op, "box": [34, 18, 12], "centre": [0, 9, -2]}
CLEARRAIN = lambda: INKRAIN(0.14, "#e8f4ff", 400)
HANDS = lambda x, z, y=3.9: [x + 0.2, y, z + 1.55]    # just in front of someone's hands
GRAN = lambda x, z, yaw=0, face="dotSmile", **kw: A("grandma", x, z, yaw, face, **kw)
SHIWA = lambda x, z, yaw=0, face="deadpan", **kw: A("shiwa", x, z, yaw, face, **kw)

# ================================================================ 1. the law (lines 1-4)
S("law", L(1), "town", [Y(0, -6, 15, "deadpan", talk=False, look=[0.1, 0.25])], cam([0, 6.5, -10], [2.6, 3.2, 4], push=0.2, rise=1),
  vfx=[STREAM(34, (0, 9.5, -14), (30, 6, 20))], crowds=CROWD(1, "calm", n=12, area=(-5, -40, 5, -18)), sound="whoosh", sfx=[{"type": "riser", "at": 0, "gain": -10}, pop(WD(P(1, "折り鶴")))])
S("flock", P(1, "飛んで"), "town", [], cam([0, 12, -30], [1.5, 9, 0], push=0.15), vfx=[STREAM(40, (0, 11, -26), (36, 8, 30))], crowds=CROWD(2, "calm", walk=0.5), sfx=[whoosh(), {"type": "whoosh_air", "at": 10, "gain": -10}])
S("write", L(2), "gran", [Y(-3, -3.4, 15, "neutralTalk", clips=[HELD("presentPlate")], faces=[(P(2, "息を"), "eyesClosedTalk")])], close(-3, -3.4, side=1.4, push=0.05),
  vfx=[{"type": "cranes", "mode": "perch", "pos": HANDS(-3, -3.4), "colors": ["#ffffff"], "size": [0.6], "spread": 0.2, "flapFrom": WD(P(2, "ふきかける"))}], sfx=[{"type": "click", "at": 4}, pop(WD(P(2, "折って"))), {"type": "whoosh_air", "at": WD(P(2, "ふきかける")), "gain": -8}])
S("deliver", P(2, "鶴は"), "town", [], track([0, 6, -6], [3, 6.5, 4], [0, 0, -12]),
  vfx=[ONE([(0, (0, 6, -2)), (60, (0, 6, -16)), (90, (-6, 4.5, -20))], "#ffffff", 1.4)], crowds=CROWD(3, n=10, area=(-5, -60, 5, -36)), sfx=[whoosh(), pop(WD(P(2, "家まで")))])
S("love", L(3), "town", [A("mom", 1.2, -8, -20, "happyArcs", talk=False, look=[0.1, 0.2])], med(1.2, -8, side=-2, push=0.15),
  vfx=[SCHOOL((1.2, 7.2, -8), (2.2, 1.6), 5, ["#ff9ac0", "#ffb8d4"], 1)], sfx=[pop(0), {"type": "bell_pop", "at": 6}])
S("bills", P(3, "請求書"), "town", [], cam([0, 7, -16], [4, 5, 0], push=0.15), vfx=[STREAM(14, (0, 7, -16), (20, 4, 12), ["#8a8e96", "#a0a4ac"], yaw=-90, speed=0.25)],
  crowds=CROWD(4, "worried", n=14, walk=0.2), sfx=[pop(0), {"type": "whoosh_short", "at": 8}])
S("slow", P(3, "おばあちゃんの"), "town", [GRAN(-1, -7, 10, "dotSmile", talk=False, look=[0.3, 0.1])], med(-1, -7, side=2.4, push=0.12),
  vfx=[ONE([(0, (-0.2, 5.2, -6.2)), (200, (2.6, 5.6, -6.6))], "#c8e8c0", 0.9)], sfx=[pop(4), {"type": "pop_soft", "at": 30}])
S("tower", L(4), "town", [], cam([0, 16, TZ], [6, 5, -30], push=0.12, rise=2), vfx=[KEEPER(), SCHOOL((0, 22, TZ), (14, 9), 22, h=6)], crowds=CROWD(5, n=18, area=(-5, -60, 5, -36)),
  sfx=[{"type": "riser", "at": 0, "gain": -8}])
S("keeper", P(4, "家より"), "town", [], cam([KT[0], KT[1] + 1, KT[2]], [10, KT[1] + 9, TZ + 24], push=0.1, rise=1), vfx=[KEEPER(spread0=0, spread1=30), SCHOOL((0, 26, TZ), (12, 8), 14, h=4)],
  sound="hit", sfx=[{"type": "bell_pop", "at": WD(P(4, "神さま"))}, {"type": "whoosh_air", "at": 8, "gain": -8}])

# ================================================================ 2. Yuki, the worst folder (lines 5-9)
S("name", L(5), "town", [Y(0, -6, 10, "neutralTalk", faces=[(P(5, "折り紙"), "deadpan")])], close(0, -6, side=1.4), vfx=[STREAM(16, (0, 9, -16), (24, 5, 14))], sfx=[pop(0), {"type": "pop_soft", "at": WD(P(5, "下手"))}])
S("crumple", L(6), "town", [Y(0, -6, -20, "deadpan", talk=False, look=[-0.2, -0.05])], cam([-0.8, 3.6, -5], [2.4, 4.6, 3], push=0.06),
  vfx=[FOIL([(0, (-1.2, 3.6, -4.6)), (120, (-4.2, 4.4, -7))], 0.75)], sfx=[pop(WD(P(6, "くしゃ"))), {"type": "pop_b", "at": WD(P(6, "ぴょん"))}, {"type": "pop_b", "at": WD(P(6, "跳ねて"))}])
S("gold", L(7), "town", [BR(0, -6, -10, "smug", clips=[("handUpQuick", P(7, "金色"))])], med(0, -6, side=-2.4, push=0.15),
  vfx=[SCHOOL((0, 6.4, -6), (1.8, 1.4), 1, ["#f2c43a"], 0.4, size=[1.4, 1.4], glow=0.2)], sfx=[{"type": "money", "at": WD(P(7, "金色"))}, {"type": "bell_pop", "at": WD(P(7, "ぴんと"))}])
S("shop", L(8), "shop", [SHIWA(0, -5.2, 0, "deadpan", clips=[("shrugOut", P(8, "売って"))]), Y(-2.8, -1.6, 140, "deadpan", talk=False)], cam([0, 4.2, -5.2], [2.2, 4.6, 4.5], push=0.12),
  vfx=[SCHOOL((0, 6.6, -6.4), (3.4, 1.2), 5)], sfx=[{"type": "transition", "at": 0}, {"type": "click", "at": WD(P(8, "売って"))}])
S("pity", P(8, "紙が"), "shop", [SHIWA(0, -5.2, 0, "angryTalk", talk=True)], close(0, -5.2, side=-1.2, push=0.05), sfx=[pop(2)])
S("candy", L(9), "gran", [GRAN(-4.6, -5.8, 40, "dotSmile", talk=False, clips=[("presentPlate", P(9, "アメ"))]), Y(-1.6, -4.2, -60, "neutralTalk")], cam([-3.2, 3.2, -5], [-1.6, 4.6, 4.4], push=0.12),
  sfx=[{"type": "transition", "at": 0}, pop(WD(P(9, "アメ"))), {"type": "click", "at": WD(P(9, "折る"))}])
S("silver", P(9, "銀色"), "gran", [Y(-2, -4, 10, "dotSmile", talk=False, look=[0, -0.3], clips=[HELD("presentPlate")])], cam([-1.8, 3.6, -2.8], [-1.0, 4.4, 1.6], push=0.04),
  vfx=[FOIL_AT(HANDS(-2, -4), 0.7, glow=0.2)], sfx=[{"type": "bell_pop", "at": 4}])

# ================================================================ 3. the Ink Cloud (lines 10-15)
S("crane_day", L(10), "town", [], cam([0, 7, -24], [5, 4, 4], push=0.18), vfx=[STREAM(40, (0, 10, -22), (34, 8, 28)), props(*BANNERS)],
  crowds=CROWD(6, "cheer", cheer=0.4, n=24, area=(-5, -34, 5, -12)), sfx=[CHEER(-12), {"type": "bell_pop", "at": WD(P(10, "鶴の"))}])
S("cloud_in", L(11), "town", [], cam([0, 18, -50], [6, 5, -2], push=0.1), vfx=[CLOUD(-12, 28, -50), STREAM(20, (0, 10, -24))],
  crowds=CROWD(7, "worried", n=18, walk=0.1), sfx=[{"type": "riser_fear", "at": 0, "gain": -6}])
S("ink_face", P(11, "墨雲だ"), "town", [], cam([0, 27, -46], [2, 18, -12], push=0.1, whip=6), vfx=[CLOUD(tears=False)], sound="hit", sfx=[whoosh()])
S("cry", L(12), "ink", [A("mom", 1.6, -9, -10, "worried", talk=False, look=[0, 0.4]), BR(-1.4, -8, 20, "hollowShock", look=[0, 0.4])], med(0, -8.5, side=2, push=0.15),
  vfx=[CLOUD(tears=True), INKRAIN(0.3)], crowds=CROWD(8, "worried", n=14, walk=0.05, area=(-5, -30, 5, -14)), sfx=[{"type": "rain", "at": 0, "dur": "shot", "gain": -8}, {"type": "pop_b", "at": WD(P(12, "墨が"))}])
S("soak", L(13), "ink", [], cam([0, 8, -18], [4, 5, 2], push=0.15), vfx=[STREAM(36, (0, 9, -20), (30, 7, 24), ink0=0, ink1=UF(0.9)), INKRAIN()], sfx=[{"type": "rain", "at": 0, "dur": "shot", "gain": -6}])
S("drop", L(14), "ink", [], cam([0, 6, -16], [5, 4.5, 2], push=0.12), vfx=[{**STREAM(36, (0, 9, -18), (26, 6, 20), ink0=-60, ink1=-59), "mode": "fall", "t0": 0}, INKRAIN()],
  sfx=[{"type": "rain", "at": 0, "dur": "shot", "gain": -6}, {"type": "pop_b", "at": WD(P(14, "一羽"))}, {"type": "pop_b", "at": WD(P(14, "一羽", 2))}, {"type": "pop_b", "at": WD(P(14, "落ち"))}])
S("street_ink", P(14, "道に"), "ink", [], cam([0.6, 1.2, -7], [1.6, 1.6, 0], push=0.08), vfx=[GROUND((0, 0, -10), (8, 1, 14), 30), INKRAIN(0.3)], crowds=CROWD(9, "worried", n=8, walk=0.0, area=(-6, -26, 6, -14)),
  sfx=[{"type": "rain", "at": 0, "dur": "shot", "gain": -8}])
S("gold_fall", L(15), "ink", [BR(0, -6, 10, "hollowShock", look=[0, -0.3], faces=[(P(15, "落ちた"), "scream")])], med(0, -6, side=-2, push=0.12),
  vfx=[ONE([(0, (0.4, 7.4, -5)), (30, (0.6, 6.6, -5)), (60, (1.0, 0.2, -4.4))], "#f2c43a", 1.4, glow=0.2), INKRAIN(0.3)], sfx=[{"type": "pop_b", "at": WD(P(15, "落ちた"))}, {"type": "rain", "at": 0, "dur": "shot", "gain": -10}])

# ================================================================ 4. the Paper Keeper falls (lines 16-19)
S("spread", L(16), "ink", [], cam([KT[0], KT[1] + 1, KT[2]], [-10, KT[1] + 8, TZ + 26], push=0.1), vfx=[KEEPER(spread0=0, spread1=24), INKRAIN(0.35), CLOUD(0, 40, TZ - 20, tears=True)],
  sfx=[{"type": "whoosh_air", "at": 6}, {"type": "riser", "at": 0, "gain": -8}])
S("soak_keeper", L(17), "ink", [], cam([KT[0], KT[1] + 1, KT[2]], [8, KT[1] + 7, TZ + 18], push=0.06), vfx=[KEEPER(spread=1, ink0=WD(P(17, "墨が")), ink1=UF(1.0)), INKRAIN(0.35)],
  sfx=[{"type": "riser_fear", "at": 0, "gain": -10}])
S("fall", L(18), "ink", [], cam([0, 14, TZ], [10, 6, -36], push=0.08, shake=TREMBLE(40, 30)), vfx=[KEEPER(spread=1, ink0=-60, ink1=-59, fallAt=WD(P(18, "ゆっくり")), fallDur=50, drop=22), INKRAIN(0.3)],
  crowds=CROWD(10, "panic", n=18, area=(-5, -60, 5, -40), walk=0.3), sound="hit", sfx=[{"type": "whoosh_air", "at": WD(P(18, "塔から"))}, {"type": "hit", "at": WD(P(18, "落ちた") + 1)}])
S("silence", L(19), "ink", [Y(0, -6, 0, "deadpan", talk=False, look=[0, -0.2])], cam([0, 5, -10], [4, 9, 8], push=0.15), vfx=[GROUND((0, 0, -12), (12, 1, 22), 40), INKRAIN(0.3)],
  sfx=[{"type": "rain", "at": 0, "dur": "shot", "gain": -6}])

# ================================================================ 5. the foil crane (lines 20-23)
S("rustle", L(20), "ink", [Y(0, -6, 10, "deadpan", talk=False, look=[0, -0.35], clips=[HELD("presentPlate")])], close(0, -6, side=1.2, push=0.04),
  vfx=[FOIL_AT(HANDS(0, -6), 0.7, flapFrom=WD(P(20, "カサカサ")), glow=0.25), INKRAIN(0.25)], sfx=[{"type": "pop_soft", "at": WD(P(20, "カサカサ"))}, {"type": "pop_soft", "at": WD(P(20, "動いて"))}])
S("shed", L(21), "ink", [Y(0, -6, 10, "deadpan", talk=False, look=[0, -0.35], clips=[HELD("presentPlate")])], cam([0.2, 3.9, -4.45], [1.2, 4.4, -0.6], push=0.03),
  vfx=[FOIL_AT(HANDS(0, -6), 0.7, glow=0.25), INKRAIN(0.3), {"type": "orbs", "mode": "drift", "centre": [0.2, 3.6, -4.8], "box": [0.9, 0.4, 0.6], "count": 6, "colors": ["#e8f0ff"], "size": [0.1, 0.18], "glow": 0.3}],
  sfx=[{"type": "bell_pop", "at": WD(P(21, "はじく"))}])
S("write2", L(22), "ink", [Y(0, -6, 10, "neutralTalk", clips=[HELD("presentPlate")], faces=[(P(22, "あて先"), "deadpan")])], close(0, -6, side=-1.2, push=0.05),
  vfx=[FOIL_AT(HANDS(0, -6), 0.7, glow=0.25), INKRAIN(0.25)], sfx=[{"type": "click", "at": WD(P(22, "書いた"))}])
S("addr", P(22, "墨雲"), "ink", [], cam([0, 27, -46], [3, 17, -14], push=0.08), vfx=[CLOUD(tears=True), INKRAIN(0.3)], sfx=[pop(0)])
UP = [(0, (0.2, 3.6, -4.8)), (40, (1.0, 8.0, -9)), (80, (1.2, 13, -16)), (140, (0.6, 20, -30))]
S("hop_up", L(23), "ink", [Y(0, -6, 10, "dotSmile", talk=False, look=[0, 0.4])], track([0.4, 5, -7], [2.4, 3.6, 3], [0.4, 9, -10], push=0.0),
  vfx=[FOIL(UP, 0.8, glow=0.3), INKRAIN(0.3)], sfx=[{"type": "pop_b", "at": WD(P(23, "跳ね"))}, {"type": "pop_b", "at": WD(P(23, "空へ"))}, {"type": "whoosh_air", "at": WD(P(23, "のぼって"))}])

# ================================================================ 6. the letter (lines 24-27)
FACE = (0, 28.6, -39.6)   # in front of the cloud's face at CLOUD()
S("open", L(24), "ink", [], cam([0, 27, -46], [3, 23, -4], push=0.08), vfx=[CLOUD(tears=False, read0=0, read1=12), FOIL_AT((0.6, 26.2, -38.5), 0.9, spread=1, glow=0.3), INKRAIN(0.2)],
  sfx=[pop(4), {"type": "click", "at": WD(P(24, "ひらいた"))}])
S("text", L(25), "ink", [], cam([0, 26, -46], [1.4, 22, -4], push=0.06), vfx=[CLOUD(eyes="open"), SKYTEXT("どうして", (0, 25.8, -34), 2.2, appear=WD(P(25, "どうして"))),
  SKYTEXT("泣いてるの？", (0, 23.2, -34), 2.2, appear=WD(P(25, "泣いて")))], sfx=[{"type": "bell_pop", "at": WD(P(25, "どうして"))}, {"type": "pop_soft", "at": WD(P(25, "泣いて"))}])
S("quiet", L(26), "ink", [Y(0, -6, 10, "deadpan", talk=False, look=[0, 0.45])], med(0, -6, side=2.2, push=0.15, ty=5.0, h=3.0), vfx=[CLOUD(eyes="open")])
S("cry_clear", L(27), "ink", [], cam([0, 27, -46], [2, 20, -6], push=0.08), vfx=[CLOUD(tears=True, clear0=WD(P(27, "今度")), clear1=UF(1.0)), INKRAIN(0.25)],
  sfx=[{"type": "riser", "at": 0, "gain": -8}, {"type": "bell_pop", "at": WD(P(27, "すき"))}])

# ================================================================ 7. clear rain, cranes rise (lines 28-30)
S("wash", L(28), "clean", [Y(0, -6, 10, "dotSmile", talk=False, look=[0, 0.3], clips=[HELD("castUpBoth")])], med(0, -6, side=-2.4, push=0.15),
  vfx=[GROUND((0, 0, -10), (12, 1, 18), 34, wash0=0, wash1=UF(0.9)), CLEARRAIN()], sfx=[{"type": "rain", "at": 0, "dur": "shot", "gain": -10}])
S("rise", L(29), "clean", [], cam([0, 4, -14], [5, 3, 4], push=0.15), vfx=[GROUND((0, 0, -12), (14, 1, 22), 44, ink=False, rise=0), CLEARRAIN()], crowds=CROWD(11, "cheer", cheer=0.5, n=16, area=(-5, -34, 5, -20)),
  sfx=[CHEER(-12), pop(10), pop(30), pop(50)])
S("keeper_up", P(29, "紙守さま"), "clean", [], cam([0, 6, TZ + 20], [7, 5, TZ + 42], push=0.1), vfx=[KEEPER(pos=[0, 0.4, TZ + 20], spread=1, flapFrom=WD(P(29, "ふった"))), SCHOOL((0, 10, TZ + 20), (10, 6), 14, h=4)],
  crowds=CROWD(12, "cheer", cheer=0.6, n=12, area=(-6, TZ - 8, 6, TZ + 2)), sfx=[{"type": "whoosh_air", "at": WD(P(29, "ふった"))}, CHEER(-14)])
S("never", L(30), "clean", [], cam([0, 27.5, -46], [3, 22, -20], push=0.08), vfx=[CLOUD(clear0=-60, clear1=-59, eyes="open"), STREAM(16, (0, 18, -30), (28, 5, 12))], sfx=[pop(6)])

# ================================================================ 8. now (lines 31-33)
S("sold", L(31), "clean", [], cam([0, 7, -18], [4, 4, 2], push=0.15), vfx=[STREAM(30, (0, 9, -18), (30, 6, 22), cols=["#d8dce4", "#c8ccd4", "#e8eaf0"], foil=True, crumpled=True)],
  crowds=CROWD(13, "cheer", cheer=0.3, n=18, walk=0.4), sfx=[{"type": "money", "at": WD(P(31, "売り切れ"))}, pop(8)])
S("angry", P(31, "シワ"), "shop", [SHIWA(0, -5.2, 0, "angryTalk", talk=True, clips=[("armsUp", P(31, "怒って"))])], close(0, -5.2, side=1.4, push=0.05), sfx=[{"type": "transition", "at": 0}, pop(WD(P(31, "怒って")))])
GIANT = lambda path, **kw: {"type": "cranes", "mode": "path", "path": [{"f": f, "pos": list(p)} for f, p in path], "colors": ["#eef2fa"], "size": [14], "glow": 0.25, **kw}
S("reply", L(32), "clean", [Y(0, -6, 10, "deadpan", talk=False, look=[0, 0.45], faces=[(P(32, "返事"), "hollowShock")])], cam([0, 7, -10], [2.4, 3.2, 4], push=0.15),
  vfx=[GIANT([(0, (-40, 34, -70)), (200, (6, 24, -40))])], sfx=[{"type": "riser", "at": 0, "gain": -8}, {"type": "bell_pop", "at": WD(P(32, "返事"))}])
S("cloud_crane", P(32, "雲で"), "clean", [], cam([0, 22, -40], [3, 5, 6], push=0.1), vfx=[GIANT([(0, (-10, 30, -54)), (160, (14, 22, -30))]), STREAM(18, (0, 12, -24))],
  crowds=CROWD(14, "cheer", cheer=0.5, n=18, area=(-5, -30, 5, -10)), sound="hit", sfx=[{"type": "whoosh_air", "at": 6}, CHEER(-14)])
S("unread", L(33), "clean", [Y(0, -6, 10, "deadpan", talk=False, look=[0.1, 0.2])], close(0, -6, side=1.6, push=0.05),
  vfx=[{"type": "cranes", "mode": "perch", "pos": [3.4, 6.4, -9], "colors": ["#eef2fa"], "size": [4.5], "spread": 0.4, "glow": 0.25, "yaw": -40}], sfx=[pop(4)])
S("rain_ink", P(33, "雨で"), "clean", [Y(0, -6, 0, "dotSmile", talk=False, look=[0, 0.3])], close(0, -6, side=-1.2, push=0.05, whip=-6), vfx=[STREAM(12, (0, 10, -16), (20, 4, 10))], sfx=[whoosh(), {"type": "rain", "at": 0, "dur": "shot", "gain": -12}])

finish("paper-cranes")
