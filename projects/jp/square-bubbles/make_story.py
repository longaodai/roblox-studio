"""Writes story.json for 「四角い泡しか出ない世界🫧」 (square-bubbles, JP video #10).
usage: python projects/jp/square-bubbles/make_story.py   (run from the studio folder)
Cues: P(line, prefix) / L(line) count caption phrases (chunks.txt). WD(phrase) / UF(fraction) are local frames.
New engine pieces (src/engine/vfx/skies.ts): bubbles (round / square, one / float / roll / stack / blow), octopus
(Granny Hachi), hermitCrab (the plug guardian, spiral or square shell), whirlpool. Anglerfish lamp seller = cast "angler"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_story_head.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "..", "_jp4_common.py"), encoding="utf-8").read())

SEA = {"sky": {"top": "#06304e", "horizon": "#2a86a8", "gradientHeight": 0.6, "haze": "#2a8aa8", "hazeHeight": 0.25, "cloudLight": "#3a9ab8", "cloudDark": "#0a3a5a", "cloudCover": 0.0, "cloudScale": 1, "cloudSeed": 1},
       "fog": {"color": "#1e6a8a", "density": 0.016}, "post": {"toneMapping": "none", "exposure": 1.05, "bloom": {"strength": 0.3, "radius": 0.7, "threshold": 0.9}, "ao": {"radius": 1.2, "intensity": 1},
       "grade": {"saturation": 1.12, "contrast": 1.0, "lift": [0, 0.01, 0.02], "gain": [0.94, 1.0, 1.05], "gamma": 1, "vignette": 0}},
       "lights": {"hemi": {"sky": "#a8e8ff", "ground": "#3a6a6a", "intensity": 1.7}, "key": {"color": "#e0f6ff", "intensity": 2.4, "from": [0.3, 0.8, 0.5], "shadow": True}}}
DEEP = json.loads(json.dumps(SEA)); DEEP["fog"] = {"color": "#0e3a5a", "density": 0.02}; DEEP["lights"]["hemi"]["intensity"] = 1.4; DEEP["lights"]["key"]["intensity"] = 1.8
FLOOR = {"houses": {"count": 0}, "ground": {"dark": "#b89a6a", "light": "#d8c08a", "straw": "#5aa070", "strawCount": 260}}
SCENES.update({"sea": dict(set="nightField", setParams=FLOOR, look="DAY_SUN", lookOverrides=SEA, shadow={"focus": [0, 0, -10], "extent": 50}),
               "deep": dict(set="nightField", setParams=FLOOR, look="DAY_SUN", lookOverrides=DEEP, shadow={"focus": [0, 0, -10], "extent": 50})})
# the town: little houses each inside a big round bubble; kelp; coral
def HOUSE(x, z, col, roof):
    return [dict(shape="box", pos=[x, 1.6, z], size=[3.2, 3.2, 3.0], color=col), dict(shape="box", pos=[x, 3.6, z], size=[3.8, 0.9, 3.6], color=roof),
            dict(shape="box", pos=[x, 1.1, z + 1.52], size=[0.9, 2.0, 0.05], color="#5a3a24"), dict(shape="box", pos=[x + 0.9, 2.2, z + 1.52], size=[0.8, 0.8, 0.05], color="#ffe8a0", glow=0.3)]
HOUSES = [(-9, -14, "#f2e2c8", "#d86a4a"), (9, -16, "#d8f0e8", "#3a8a9a"), (-11, -28, "#f8d8e0", "#c84a6a"), (10, -30, "#fff0c0", "#e89a2a"), (-3, -38, "#e0e8ff", "#4a6ab8"), (4, -24, "#f4e8d8", "#8a5a3a")]
BAKERY = (4, -24)
KELP = [dict(shape="box", pos=[x, h / 2, z], size=[0.35, h, 0.35], color="#3a8a4a", rotZ=(x % 3 - 1) * 6) for x, z, h in [(-14, -8, 7), (-13.4, -9, 9), (14, -10, 8), (13.2, -11, 6), (-16, -22, 10), (16, -24, 9), (-6, -46, 8), (7, -44, 7)]] + \
       [dict(shape="cyl", pos=[x, 0.5, z], size=[r, 1.0], color=c) for x, z, r, c in [(-7, -6, 0.9, "#ff7a8a"), (7, -7, 0.7, "#ffb04a"), (-12, -18, 1.1, "#c86ae8"), (12, -20, 0.8, "#ff7a8a")]]
TOWN = [p for h in HOUSES for p in HOUSE(*h)] + KELP
DRESS["sea"] = DRESS["deep"] = TOWN
HOUSE_BUBBLES = [{"type": "bubbles", "mode": "one", "pos": [x, 2.6, z], "size": [7.4], "opacity": 0.22} for x, z, *_ in HOUSES]
PLUG = (34, -62)
PLUG_PROPS = [dict(shape="cyl", pos=[PLUG[0], 0.3, PLUG[1]], size=[5.4, 0.6], color="#6a6a72"), dict(shape="cyl", pos=[PLUG[0], 0.9, PLUG[1]], size=[3.6, 0.8], color="#8a5a3a"),
              dict(shape="box", pos=[PLUG[0], 1.6, PLUG[1]], size=[0.8, 1.2, 0.8], color="#c8a040")]
PLUG_OPEN = PLUG_PROPS[:1]

def ROUND(x, z, y=4.6, s=3.3, **kw): return {"type": "bubbles", "mode": "one", "pos": [x, y, z], "size": [s], **kw}
def SQ(x, z, y=4.5, s=2.7, **kw): return {"type": "bubbles", "mode": "one", "square": True, "pos": [x, y, z], "size": [s], **kw}
def FLOAT(c=(0, 6, -14), box=(26, 10, 20), n=24, sq=False, **kw): return {"type": "bubbles", "mode": "float", "count": n, "centre": list(c), "box": list(box), "square": sq, "size": [0.3, 0.8], **kw}
def FISH(c=(0, 9, -20), n=16, **kw): return {"type": "skyFish", "mode": "school", "count": n, "centre": list(c), "radius": [16, 10], "height": 4, "size": [0.8, 1.4], "colors": ["#ffb04a", "#ff7a8a", "#7ad8ff", "#ffe07a"], **kw}
def HACHI(**kw): return {"type": "octopus", "pos": [-4, 0, -22], "size": 1.4, "yaw": 20, **kw}
def CRAB(**kw): return {"type": "hermitCrab", "pos": [PLUG[0], PLUG[1]], "size": 1.6, "yaw": -40, **kw}
def SWIRL(**kw): return {"type": "whirlpool", "pos": [PLUG[0], 0, PLUG[1]], "radius": 26, "height": 22, **kw}
def ROLL(c=(0, 0, -16), box=(22, 1, 18), n=10, f0=0, f1=120, **kw): return {"type": "bubbles", "mode": "roll", "count": n, "centre": list(c), "box": list(box), "size": [2.6, 3.4], "to": [PLUG[0], 2, PLUG[1]], "f0": f0, "f1": f1, **kw}
def HOUSE_ROLL(f0=0, f1=120): return {"type": "bubbles", "mode": "roll", "count": len(HOUSES), "centre": [0, 0, -24], "box": [22, 1, 24], "size": [7.4, 7.4], "to": [PLUG[0], 3, PLUG[1]], "f0": f0, "f1": f1, "opacity": 0.22}
WALL = lambda f0=0, f1=90, grid=(6, 4, 3): {"type": "bubbles", "mode": "stack", "square": True, "grid": list(grid), "cell": 2.0, "pos": [-6, 0, -8], "f0": f0, "f1": f1}
ANG = lambda x, z, yaw=0, face="neutralTalk", **kw: A("angler", x, z, yaw, face, **kw)
MOM = lambda x, z, yaw=0, face="worried", **kw: A("mom", x, z, yaw, face, **{"talk": False, **kw})
Ys = lambda x, z, yaw=0, face="deadpan", **kw: Y(x, z, yaw, face, **kw)   # Yuki always wears his square helmet: add SQ(x, z)

# ================================================================ 1. the law (lines 1-5)
S("law", L(1), "sea", [Ys(0, -6, 15, "deadpan", talk=False, look=[0.1, 0.25])], cam([0, 6, -14], [2.4, 3.4, 4], push=0.2, rise=1),
  vfx=[SQ(0, -6), FISH(), FLOAT()] + HOUSE_BUBBLES, crowds=CROWD(1, "calm", n=12, area=(-6, -34, 6, -18)), sound="whoosh", sfx=[{"type": "riser", "at": 0, "gain": -10}, pop(WD(P(1, "海の")))])
S("town", P(1, "底に"), "sea", [], cam([0, 3, -24], [14, 16, 10], push=0.12), vfx=[FISH(n=22), FLOAT(n=30)] + HOUSE_BUBBLES, crowds=CROWD(2, "calm", n=16, walk=0.4), sfx=[{"type": "whoosh_air", "at": 4, "gain": -10}])
S("blow", L(2), "sea", [MOM(0, -6, 10, "eyesClosedTalk", talk=False)], close(0, -6, side=1.4, push=0.05), vfx=[ROUND(0, -6, grow0=WD(P(2, "ふいて")), grow1=WD(P(2, "その"))), FLOAT(n=12)],
  sfx=[{"type": "whoosh_air", "at": WD(P(2, "ふいて")), "gain": -6}, pop(WD(P(2, "中で")))])
S("pop", L(3), "sea", [MOM(0, -6, 10, "hollowShock")], med(0, -6, side=-2, push=0.12), vfx=[ROUND(0, -6, pop=WD(P(3, "われる"))), ROUND(0, -6, grow0=WD(P(3, "毎朝")), grow1=UF(1.0)), FLOAT(n=10)],
  sfx=[{"type": "pop_b", "at": WD(P(3, "われる"))}, {"type": "whoosh_air", "at": WD(P(3, "毎朝")), "gain": -8}])
S("houses", L(4), "sea", [], cam([0, 3, -24], [-10, 9, 4], push=0.12), vfx=HOUSE_BUBBLES + [FISH(n=12)], crowds=CROWD(3, "calm", n=12, walk=0.4), sfx=[pop(WD(P(4, "泡だ")))])
S("hachi", P(4, "タコの"), "sea", [], cam([-4, 7, -22], [3, 6, -6], push=0.1), vfx=[HACHI(blow=True), {"type": "bubbles", "mode": "blow", "count": 6, "from": [-4, 10, -20], "centre": [6, 5, -26], "box": [10, 4, 8], "size": [3, 5], "f0": 6, "every": 10}] + HOUSE_BUBBLES[:2],
  sound="hit", sfx=[{"type": "bell_pop", "at": WD(P(4, "ハチ"))}, pop(WD(P(4, "八本"))), {"type": "whoosh_air", "at": WD(P(4, "ふいて")), "gain": -8}])
S("bakery", L(5), "sea", [A("brock", BAKERY[0] - 1.2, BAKERY[1] + 4.6, -10, "happyArcs", talk=False, look=[0.3, 0.1])], cam([BAKERY[0], 3, BAKERY[1]], [BAKERY[0] - 5, 4.5, BAKERY[1] + 13], push=0.12),
  vfx=[HOUSE_BUBBLES[5], ROUND(BAKERY[0] - 1.2, BAKERY[1] + 4.6), {"type": "steam", "pos": [BAKERY[0], 4, BAKERY[1]], "count": 8, "spread": 1, "rise": 3, "size": 1.4, "color": "#f8e8c8", "opacity": 0.5}],
  sfx=[{"type": "pop_soft", "at": WD(P(5, "パン"))}])

# ================================================================ 2. Yuki's square bubbles (lines 6-9)
S("name", L(6), "sea", [Ys(0, -6, 10, "neutralTalk", faces=[(P(6, "ぼくの"), "deadpan")])], close(0, -6, side=1.4, dist=10), vfx=[SQ(0, -6), FLOAT(n=10)], sfx=[pop(0), {"type": "bell_pop", "at": WD(P(6, "四角"))}])
S("dice", L(7), "sea", [Ys(0, -6, 20, "eyesClosedTalk", talk=False)], med(0, -6, side=2.6, push=0.12), vfx=[SQ(0, -6), {"type": "bubbles", "mode": "blow", "square": True, "count": 6, "from": [0.4, 4.4, -5], "centre": [3, 5, -8], "box": [5, 3, 3], "size": [0.6, 1.0], "f0": 4, "every": 9}],
  sfx=[pop(4), pop(13), pop(22), pop(31), {"type": "click", "at": WD(P(7, "サイコロ"))}])
S("no_roll", L(8), "sea", [], cam([2, 1.5, -8], [5, 3, 2], push=0.08), vfx=[{"type": "bubbles", "mode": "stack", "square": True, "grid": [3, 3, 1], "cell": 1.0, "pos": [0.5, 0, -8], "f0": -10, "f1": UF(0.6)},
  ROLL((-2, 0, -8), (2, 1, 1), 1, f0=0, f1=60, size=[1.2, 1.2])], sfx=[{"type": "pop_b", "at": WD(P(8, "ただ"))}, {"type": "click", "at": WD(P(8, "積み"))}])
S("tofu", L(9), "sea", [BR(0, -6, -10, "laugh", clips=[("handUpQuick", P(9, "豆腐"))])], med(0, -6, side=-2.4, push=0.15), vfx=[ROUND(0, -6), FLOAT(n=8)], sfx=[pop(WD(P(9, "豆腐")))])

# ================================================================ 3. the plug and the crab (lines 10-11)
S("plug", L(10), "deep", [], cam([PLUG[0], 3, PLUG[1]], [PLUG[0] - 18, 9, PLUG[1] + 26], push=0.1), vfx=[CRAB(sleep=True), props(*PLUG_PROPS), FISH((PLUG[0], 10, PLUG[1]), 10)],
  sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "pop_soft", "at": WD(P(10, "ヤドカリ"))}])
S("angler", L(11), "sea", [ANG(0, -6, -10, "neutralTalk", talk=True, faces=[(P(11, "ヤドカリ"), "worried")])], close(0, -6, side=-1.4, dist=10), vfx=[ROUND(0, -6, y=4.9, s=3.6), FLOAT(n=8)],
  sfx=[pop(2), {"type": "riser_fear", "at": WD(P(11, "海が")), "gain": -10}])

# ================================================================ 4. the crab wakes, the plug pops (lines 12-16)
S("wake", L(12), "deep", [], cam([PLUG[0], 7, PLUG[1]], [PLUG[0] - 14, 12, PLUG[1] + 30], push=0.08), vfx=[CRAB(sleep=True, wake=WD(P(12, "目を"))), props(*PLUG_PROPS)], sfx=[{"type": "bell_pop", "at": WD(P(12, "さました"))}])
S("tight", L(13), "deep", [], cam([PLUG[0], 6, PLUG[1]], [PLUG[0] + 22, 12, PLUG[1] + 26], push=0.1, shake=TREMBLE(0, 30)), vfx=[CRAB(look=20), props(*PLUG_PROPS)], sfx=[{"type": "pop_b", "at": 10}, {"type": "pop_b", "at": 30}])
S("walk_off", L(14), "deep", [], cam([PLUG[0], 4, PLUG[1]], [PLUG[0] - 20, 10, PLUG[1] + 30], push=0.1), vfx=[CRAB(path=[{"f": 0, "pos": [PLUG[0], PLUG[1]]}, {"f": 160, "pos": [PLUG[0] + 22, PLUG[1] - 18]}]), props(*PLUG_PROPS)],
  sfx=[{"type": "hit", "at": 10, "gain": -12}, {"type": "hit", "at": 40, "gain": -12}, {"type": "hit", "at": 70, "gain": -12}])
S("pon", L(15), "deep", [], cam([PLUG[0], 1, PLUG[1]], [PLUG[0] - 6, 6, PLUG[1] + 12], push=0.06, shake=IMPACT(rel(P(15, "ぽんと"), L(15)))),
  vfx=[props(*PLUG_OPEN), props(dict(shape="cyl", pos=[PLUG[0], 0.9, PLUG[1]], size=[3.6, 0.8], color="#8a5a3a", vel=[0.02, 0.22, 0.05], spin=6)), SWIRL(s0=WD(P(15, "抜けた")), s1=UF(1.6))],
  sound="hit", sfx=[{"type": "pop_b", "at": WD(P(15, "ぽんと"))}, {"type": "whoosh_air", "at": WD(P(15, "抜けた"))}])
S("swirl", L(16), "deep", [], cam([PLUG[0], 6, PLUG[1]], [PLUG[0] - 30, 22, PLUG[1] + 34], push=0.08, shake=TREMBLE(0, 60)), vfx=[SWIRL(s0=-40, s1=UF(1.0)), props(*PLUG_OPEN)],
  sfx=[{"type": "riser_fear", "at": 0, "gain": -6}, {"type": "hiss", "at": 0, "dur": "shot", "gain": -10}])

# ================================================================ 5. everything round rolls away (lines 17-20)
S("roll", L(17), "deep", [], cam([0, 2, -18], [-10, 6, 6], push=0.1, shake=TREMBLE(0, 40)), vfx=[ROLL(f0=0, f1=UF(1.4)), SWIRL()], crowds=CROWD(4, "panic", n=14, walk=0.2),
  sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -10}, pop(10), pop(30)])
S("house_roll", L(18), "deep", [MOM(-2, -4, -20, "scream")], cam([0, 6, -22], [4, 7, 8], push=0.08), vfx=[HOUSE_ROLL(0, UF(1.6)), ROUND(-2, -4), SWIRL()],
  sfx=[{"type": "whoosh_air", "at": WD(P(18, "パン"))}, {"type": "whoosh_air", "at": WD(P(18, "ぼくの"))}])
S("hachi_try", L(19), "deep", [], cam([-4, 7, -22], [6, 6, -6], push=0.1, shake=TREMBLE(0, 40)), vfx=[HACHI(blow=True, worry=0), ROLL((2, 0, -18), (12, 1, 8), 6, f0=WD(P(19, "ふいた")), f1=UF(1.3))],
  sfx=[{"type": "whoosh_air", "at": WD(P(19, "ふいた")), "gain": -6}, pop(WD(P(19, "ふいたそば"))), {"type": "whoosh_short", "at": WD(P(19, "転がって"))}])
S("brock_roll", L(20), "deep", [BR(0, -6, 30, "scream", clips=[HELD("castUpBoth")], path=[{"f": 0, "pos": [0, -6]}, {"f": 90, "pos": [3, -9]}])], track([0, 4.5, -6], [-2, 5, 4], [3, 0, -3]),
  vfx=[{"type": "bubbles", "mode": "one", "path": [{"f": 0, "pos": [0, 4.6, -6]}, {"f": 90, "pos": [3, 4.6, -9]}], "size": [3.3]}, SWIRL()], sfx=[{"type": "pop_b", "at": WD(P(20, "転がり"))}, {"type": "hiss", "at": 0, "dur": "shot", "gain": -12}])

# ================================================================ 6. Yuki builds the square house (lines 21-25)
S("breath", L(21), "deep", [Ys(0, -6, 10, "deadpan", talk=False, faces=[(P(21, "すいこんだ"), "eyesClosedTalk")])], close(0, -6, side=1.4, dist=10, push=0.06), vfx=[SQ(0, -6), SWIRL()],
  sfx=[{"type": "riser", "at": 0, "gain": -8}])
S("blow_sq", L(22), "deep", [Ys(-8, -5, 50, "eyesClosedTalk", talk=False)], cam([-5.5, 4, -6.5], [-3, 5, 4], push=0.1),
  vfx=[SQ(-8, -5), WALL(WD(P(22, "四角")), UF(1.6), (6, 1, 1)), SWIRL()], sfx=[pop(WD(P(22, "四角"))), pop(WD(P(22, "もう"))), pop(WD(P(22, "もう", 2)))])
S("stay", L(23), "deep", [], cam([-3, 2, -8], [6, 3, 4], push=0.08), vfx=[WALL(-200, -100, (6, 1, 1)), ROLL((4, 0, -6), (4, 1, 4), 3, f0=0, f1=UF(1.3)), SWIRL()], sfx=[{"type": "bell_pop", "at": WD(P(23, "転がらない"))}])
S("stack", L(24), "deep", [Ys(-8, -3, 40, "neutralTalk", talk=False, clips=[("castForward", P(24, "積んだ"))])], cam([-1, 5, -10], [8, 7, 8], push=0.08), vfx=[SQ(-8, -3), WALL(-rel(L(24), L(22)), UF(1.0)), SWIRL()],
  sfx=[pop(WD(P(24, "積んだ"))), {"type": "click", "at": WD(P(24, "壁"))}, {"type": "click", "at": WD(P(24, "屋根"))}])
S("refuge", L(25), "deep", [MOM(-1, -10, 10, "happyArcs"), BR(1.5, -11, -10, "worried")], cam([0, 4, -12], [5, 5, 6], push=0.12), vfx=[WALL(-300, -200), SWIRL()],
  crowds=CROWD(5, "cheer", n=6, area=(-6, -14, 6, -8), walk=0.0), sfx=[CHEER(-14), {"type": "bell_pop", "at": WD(P(25, "逃げ"))}])

# ================================================================ 7. the crab comes back (lines 26-30)
S("back", L(26), "deep", [], cam([14, 5, -34], [-6, 6, 4], push=0.08), vfx=[CRAB(shell="none", path=[{"f": 0, "pos": [30, -50]}, {"f": 140, "pos": [14, -34]}]), WALL(-300, -200), SWIRL()],
  sfx=[{"type": "hit", "at": 10, "gain": -10}, {"type": "hit", "at": 50, "gain": -10}, {"type": "pop_soft", "at": WD(P(26, "合わ"))}])
S("biggest", L(27), "deep", [Ys(-8, -3, 60, "eyesClosedTalk", talk=False)], cam([2, 6, -18], [-12, 6, 10], push=0.08), vfx=[SQ(-8, -3), {"type": "bubbles", "mode": "one", "square": True, "pos": [6, 4.4, -22], "size": [8.6], "grow0": WD(P(27, "もう")), "grow1": WD(P(27, "四角"))},
  CRAB(shell="none", pos=[14, -34], yaw=-60), SWIRL()], sfx=[{"type": "whoosh_air", "at": WD(P(27, "もう"))}, {"type": "bell_pop", "at": WD(P(27, "四角"))}])
S("put", L(28), "deep", [], cam([14, 6, -34], [-14, 13, -4], push=0.08), vfx=[CRAB(shell="square", pos=[14, -34], yaw=-60, put0=WD(P(28, "そっと")), put1=UF(0.95)), SWIRL()],
  sfx=[{"type": "pop_soft", "at": WD(P(28, "じっと"))}, {"type": "click", "at": WD(P(28, "のせた"))}])
S("just_right", L(29), "deep", [], cam([14, 8, -34], [-2, 12, -10], push=0.05), vfx=[CRAB(shell="square", pos=[14, -34], yaw=-50, look=-20)], sfx=[{"type": "bell_pop", "at": 6}])
S("sit", L(30), "sea", [], cam([PLUG[0], 5, PLUG[1]], [PLUG[0] - 22, 12, PLUG[1] + 28], push=0.1), vfx=[CRAB(shell="square", path=[{"f": 0, "pos": [PLUG[0] - 12, PLUG[1] + 14]}, {"f": 60, "pos": [PLUG[0], PLUG[1]]}]),
  SWIRL(stop0=WD(P(30, "うずが")), stop1=UF(1.0)), props(*PLUG_OPEN)], sfx=[{"type": "hit", "at": 60, "gain": -8}, {"type": "bell_pop", "at": WD(P(30, "止まった"))}])

# ================================================================ 8. now (lines 31-33)
S("now", L(31), "sea", [Ys(-4, -4, 25, "dotSmile", talk=False, look=[0.4, 0.2])], cam([10, 6, -40], [-2, 5, 4], push=0.12), vfx=[SQ(-4, -4), CRAB(shell="square", pos=[18, -46], yaw=-30), FISH(n=14), FLOAT(n=16, sq=True)] + HOUSE_BUBBLES,
  crowds=CROWD(6, "cheer", cheer=0.3, n=12, area=(-8, -30, 8, -14)), sfx=[CHEER(-16), {"type": "bell_pop", "at": WD(P(31, "四角"))}])
S("tenant", L(32), "sea", [], cam([18, 6, -46], [-6, 13, -18], push=0.08), vfx=[CRAB(shell="square", pos=[18, -46], yaw=-30, look=10), FLOAT((18, 6, -46), (10, 8, 10), 10, sq=True)], sfx=[pop(WD(P(32, "ヤドカリ")))])
S("rent", L(33), "sea", [Ys(0, -6, 10, "deadpan", talk=False, look=[0.3, 0.1])], close(0, -6, side=-1.4, dist=10, push=0.05, whip=-6), vfx=[SQ(0, -6), FLOAT(n=8, sq=True)], sfx=[whoosh(), {"type": "money", "at": WD(P(33, "家賃"))}])

finish("square-bubbles")
