"""Writes story.json for 'Thị Trấn Trong Quả Cầu Tuyết' (Ngày kì lạ 27, Đậu Hũ Đây).
usage: python projects/vn/snow-globe/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (155 phrases, 113 s).
New engine pieces (src/engine/vfx/tales.ts): snowGlobe (dome, crack, ice heal, tilt, shake), snow, warmlings.
Bé Khổng Lồ = cast "giant" at scale 14 outside the glass; Ông Người Tuyết = cast "snowman"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- the globe and its looks
G = (0, 0, -20); R = 60
ROOM = {"top": "#6a4a3a", "horizon": "#e8b888", "gradientHeight": 0.55, "haze": "#f0c8a0", "hazeHeight": 0.06, "cloudLight": "#f8d8b8", "cloudDark": "#8a6a5a", "cloudCover": 0.0, "cloudScale": 1.2, "cloudSeed": 3}
GL_L = {**DAY, "sky": ROOM, "fog": {"color": "#e8c8a8", "density": 0.0025},
        "lights": {"hemi": {"sky": "#e8e4ff", "ground": "#a89888", "intensity": 1.5}, "key": {"color": "#ffe2c0", "intensity": 2.4, "from": [0.4, 0.75, 0.6], "shadow": True}}}
MELT_L = {**GL_L, "sky": {**ROOM, "horizon": "#ffa86a", "haze": "#ffb07a"}, "fog": {"color": "#f0b088", "density": 0.004},
          "lights": {"hemi": {"sky": "#ffd0a8", "ground": "#8a6a5a", "intensity": 1.5}, "key": {"color": "#ffb070", "intensity": 2.6, "from": [0.4, 0.6, 0.6], "shadow": True}}}
MIST_L = {**GL_L, "fog": {"color": "#e8eef4", "density": 0.008}}
HOUSES = {"z": -62, "count": 9, "spanX": 80, "wall": "#efe4d2", "roof": "#c84a3a", "window": "#ffd9a0", "windowGain": 2.0, "lit": 0.8, "seed": 4, "height": [7, 11]}
def GS(look, sh=(0, 0, -16), ext=56): return dict(set="nightField", setParams={"houses": HOUSES, "ground": {"dark": "#6a4228", "light": "#8a5a38", "straw": "#6a4228", "strawCount": 0}},
                                                look="DAY_SUN", lookOverrides=look, shadow={"focus": list(sh), "extent": ext})
SCENES.update({"globe": GS(GL_L), "melt": GS(MELT_L), "mist": GS(MIST_L), "outside": GS({**GL_L, "fog": {"color": "#e8c8a8", "density": 0.0008}}, (0, 0, -40), 160), "top": GS(GL_L, (0, 50, -20), 40)})
def SNOWDISC(c="#f4f8ff"): return dict(shape="cyl", pos=[G[0], 0.12, G[2]], size=[R - 0.4, 0.24], color=c)
TOWER = [dict(shape="box", pos=[-12, 7, -34], size=[4.4, 14, 4.4], color="#d8ccb8"), dict(shape="box", pos=[-12, 14.6, -34], size=[5.2, 1.2, 5.2], color="#8a3a2a"),
         dict(shape="cyl", pos=[-12, 16.6, -34], size=[1.3, 2.6], color="#f0c040", glow=0.5), dict(shape="box", pos=[-12, 19, -34], size=[3.6, 1.6, 3.6], color="#8a3a2a")]
SNOWMEN = lambda c="#f4f8ff", k=1.0: [dict(shape="cyl", pos=[x, 1.1 * k, z], size=[1.4, 2.2 * k], color=c) for x, z in ((9, -14), (-7, -8), (14, -30))] + \
                                    [dict(shape="cyl", pos=[x, 2.8 * k, z], size=[0.95, 1.4 * k], color=c) for x, z in ((9, -14), (-7, -8), (14, -30))]
RIVER = lambda c, g=0.0: dict(shape="box", pos=[20, 0.3, -20], size=[6, 0.2, 60], color=c, glow=g, rotY=10)
DESK = [dict(shape="box", pos=[0, -8.5, -20], size=[400, 4, 220], color="#7a4a2a")]
def DRESS_FOR(snow="#f4f8ff", melt=False):
    return [SNOWDISC(snow)] + TOWER + SNOWMEN("#dfe8f0" if melt else "#ffffff", 0.7 if melt else 1.0) + [RIVER("#5aa8e8", 0.2) if melt else RIVER("#e8f4ff")]
DRESS.update({"globe": DRESS_FOR(), "top": DRESS_FOR(), "outside": DRESS_FOR() + DESK, "mist": DRESS_FOR(), "melt": DRESS_FOR("#c8d4e0", True)})

def GLOBE(**kw): return {"type": "snowGlobe", "pos": list(G), "r": R, "base": False, **kw}
def SNOW(n=700, **kw): return {"type": "snow", "centre": [G[0], 0, G[2]], "box": [100, 56, 100], "count": n, "size": 0.4, **kw}
CRACK_DONE = {"crack": 1}
GIANT_Z = -96
def GIANT(face="dotSmile", x=0, z=GIANT_Z, yaw=0, **kw): return A("giant", x, z, yaw, face, **{"talk": False, "scale": 14, **kw})
TOWNS = lambda mood="calm", n=10, seed=2, **kw: crowd([-14, -34, 14, -6], n, "water", 0, 0.2, seed, mood=mood, **kw)

D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **kw)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, **kw})
SM = lambda x, z, yaw=0, face="neutralTalk", **kw: A("snowman", x, z, yaw, face, **kw)
OUT = lambda push=0.08, **kw: cam([0, 26, -30], [70, 44, 120], push=push, **kw)
TOPCAM = lambda **kw: cam([0, 58, -26], [7, 52, -2], push=0.1, **kw)
TOPY = 53.4   # feet of someone hanging from the top of the dome by both hands

# ================================================================ 1. the law (lines 1-3)
S("law", 0, "globe", [D(1.5, 2, 20, "deadpan", talk=False, look=[0, 0.4]), GIANT("dotSmile")], cam([0, 18, -40], [3, 4.2, 10], push=0.15, rise=2),
  vfx=[GLOBE(), SNOW()], sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "bell_pop", "at": 8}])
S("snow_globe", 3, "outside", [GIANT("happyArcs", clips=[HELD("reachForward")])], OUT(push=0.12), vfx=[GLOBE(base=True, ), SNOW(500)], sfx=[{"type": "whoosh_air", "at": 0, "gain": -6}, pop(rel(5, 3))])
S("shake", 6, "outside", [GIANT("bigHappy", clips=[HELD("reachForward")])], cam([0, 30, -30], [-60, 36, 110], push=0.08),
  vfx=[GLOBE(base=True, shake=[rel(9, 6), rel(11, 6) + 20]), SNOW(500, swirl=[rel(9, 6), rel(11, 6) + 20])], sfx=[{"type": "whoosh_air", "at": rel(9, 6)}, {"type": "whoosh_air", "at": rel(10, 6)}])
S("snowfall", 11, "globe", [D(-2, -2, 20, "dotSmile", talk=False, look=[0, 0.5])], cam([0, 8, -30], [4, 6, 12], push=0.15),
  vfx=[GLOBE(), SNOW(900)], crowds=[TOWNS("calm", 10, 2, walk=0.4)], sfx=[{"type": "bell_pop", "at": 6, "gain": -6}])
S("marbles", 12, "globe", [BIN(-3, -10, 20, "scream", roll=70, lift=0.6), A("snowman", 3, -13, -30, "hollowShock", talk=False, roll=-50, lift=0.8)],
  cam([0, 3, -14], [4, 8, 6], push=0.1, shake=TREMBLE(0, 90)), vfx=[GLOBE(shake=[0, 90]), SNOW(600, swirl=[0, 90])], crowds=[TOWNS("falling", 10, 5, tumble=1)],
  sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -14}, pop(rel(16, 12))])

# ================================================================ 2. Đậu Hũ stands still (lines 4-7)
S("name", 17, "globe", [D(0, 0, 0, "neutralTalk", faces=[(19, "deadpan")])], close(0, 0, side=1.4, shake=TREMBLE(rel(18, 17), 70)), vfx=[GLOBE(), SNOW(500, swirl=[rel(18, 17), rel(21, 17)])],
  crowds=[crowd([-10, -14, 10, -6], 6, "water", 0, 0, 8, mood="falling", tumble=1)], sfx=[pop(0), {"type": "whoosh_air", "at": rel(18, 17)}])
S("snowman", 22, "globe", [SM(-9, -28, 20, "neutralTalk", faces=[(24, "smug")]), D(-5, -24, -110, "deadpan", talk=False)], cam([-8, 5.2, -28], [-3, 6, -17], push=0.12),
  vfx=[GLOBE(), SNOW(400)], sfx=[{"type": "bell_pop", "at": 0, "gain": -6}, pop(rel(24, 22))])
S("bin_falls", 26, "globe", [BIN(0, 0, 20, "laugh", clips=[("armsUp", 29)], lift=[{"f": 0, "y": 2.4}, {"f": 16, "y": 0, "ease": "in"}], faces=[(29, "smug")])],
  close(0, 0, side=-1.4, h=5.4), vfx=[GLOBE(), SNOW(400)], crowds=[crowd([-8, -16, 8, -8], 6, "water", 0, 0.8, 9, mood="cheer")],
  sfx=[{"type": "pop_b", "at": 16}, {"type": "crowd_cheer", "at": rel(29, 26), "dur": 1.6, "gain": -12}])
S("giant_eye", 31, "globe", [D(0, 0, 160, "blank", talk=False, look=[0, 0.6]), GIANT("dotSmile", z=-84, faces=[(35, "happyArcs")])], cam([0, 50, -84], [2, 2.6, 10], push=0.12),
  vfx=[GLOBE(), SNOW(500)], sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "bell_pop", "at": rel(36, 31)}])

# ================================================================ 3. the fall and the crack (lines 8-12)
S("slip", 38, "outside", [GIANT("hollowShock", clips=[HELD("reachForward")])], OUT(shake=IMPACT(rel(43, 38) + 10)),
  vfx=[GLOBE(base=True, tiltFrom=0, tiltTo=-24, t0=rel(41, 38), t1=rel(43, 38) + 8), SNOW(500, swirl=[rel(41, 38), rel(43, 38) + 30])], sfx=[{"type": "whoosh_short", "at": rel(41, 38)}, {"type": "thunder", "at": rel(43, 38) + 8, "gain": -6}])
S("crack", 44, "top", [D(0, -6, 180, "hollowShock", talk=False, look=[0, 0.8])], cam([0, 60, -20], [4, 4, 6], push=0.1, shake=IMPACT(0)),
  vfx=[GLOBE(crack0=0, crack1=rel(46, 44) + 10), SNOW(400)], sound="hit", sfx=[{"type": "click", "at": 2}, {"type": "click", "at": 8}, {"type": "pop_c", "at": rel(46, 44)}])
S("warmlings", 47, "melt", [D(3, 2, -20, "hollowShock", talk=False, look=[0, 0.3])], cam([0, 3, -8], [4, 5.2, 9], push=0.12),
  vfx=[GLOBE(**CRACK_DONE), {"type": "warmlings", "mode": "pour", "from": [0, 58, -20], "centre": [0, 0, -6], "box": [16, 1, 12], "count": 18, "f0": 0, "f1": rel(49, 47) + 10}],
  sfx=[{"type": "whoosh_air", "at": 0}, pop(rel(50, 47)), pop(rel(51, 47) + 4), pop(rel(52, 47))])
S("melting", 54, "melt", [SM(-2, -6, 20, "worried", talk=False, scale=0.9)], cam([0, 4, -12], [6, 6, 8], push=0.12),
  vfx=[GLOBE(**CRACK_DONE), {"type": "warmlings", "centre": [0, 0, -14], "box": [26, 1, 22], "count": 16}, {"type": "orbs", "mode": "fall", "centre": [0, 6, -14], "box": [30, 6, 26], "count": 40, "colors": ["#a8d8ff"], "size": [0.15, 0.3], "glow": 0.6}],
  sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -16}, {"type": "splash", "at": rel(56, 54), "gain": -10}])
S("warn", 58, "melt", [SM(0, 0, 10, "worried", faces=[(62, "angryTalk")], clips=[("pointUp", 62)], scale=0.92)], close(0, 0, side=1.2, ty=4.5),
  vfx=[GLOBE(**CRACK_DONE), {"type": "warmlings", "centre": [0, 0, -4], "box": [10, 1, 6], "count": 6}], sfx=[{"type": "clock_tick", "at": rel(62, 58), "dur": 1.2, "gain": -12}])

# ================================================================ 4. the hard shake (lines 13-15)
S("hard_shake", 64, "outside", [GIANT("worried", clips=[HELD("reachForward")])], cam([0, 30, -30], [50, 30, 110], push=0.06, shake=TREMBLE(rel(67, 64), 60)),
  vfx=[GLOBE(base=True, crack=1, shake=[rel(67, 64), rel(68, 64) + 40]), SNOW(400, swirl=[rel(67, 64), rel(68, 64) + 40])], sfx=[{"type": "whoosh_air", "at": rel(67, 64)}, {"type": "whoosh_air", "at": rel(68, 64)}])
S("tumble", 69, "melt", [BIN(-10, -31, 20, "scream", lift=[{"f": 0, "y": 0}, {"f": rel(74, 69), "y": 4.2}, {"f": rel(75, 69), "y": 4.2}, {"f": rel(75, 69) + 14, "y": 0, "ease": "in"}], clips=[HELD("castUpBoth")], roll=0)],
  cam([-11, 5, -32], [-5, 5.5, -19], push=0.1, shake=TREMBLE(0, 120)), vfx=[GLOBE(crack=1, shake=[0, 140]), {"type": "warmlings", "centre": [-6, 0, -26], "box": [12, 1, 10], "count": 8}],
  crowds=[crowd([0, -36, 14, -26], 8, "water", 0, 0, 11, mood="falling", tumble=1)], sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -14}, {"type": "pop_b", "at": rel(75, 69) + 14}])
S("only_one", 76, "melt", [D(0, 0, 10, "deadpan", talk=False, look=[0, 0.4])], close(0, 0, side=1.3, shake=TREMBLE(0, 100)),
  vfx=[GLOBE(crack=1, shake=[0, 110]), {"type": "warmlings", "centre": [0, 0, -4], "box": [10, 1, 6], "count": 6}],
  crowds=[crowd([-10, -14, 10, -6], 6, "water", 0, 0, 12, mood="falling", tumble=1)], sfx=[{"type": "riser", "at": 10, "gain": -8}])

# ================================================================ 5. up the glass (lines 16-20)
CLIMB = [{"f": 0, "pos": [-12, -34]}, {"f": rel(82, 80), "pos": [-12, -34]}, {"f": rel(85, 80) + 30, "pos": [-2, -22]}]
S("climb", 80, "melt", [D(-12, -34, 30, "deadpan", talk=False, clips=[HELD("castUpBoth")], path=CLIMB, lift=[{"f": 0, "y": 15.2}, {"f": rel(82, 80), "y": 15.2}, {"f": rel(82, 80) + 10, "y": 34}, {"f": rel(85, 80) + 30, "y": TOPY, "ease": "linear"}])],
  cam([-6, 36, -26], [14, 30, 6], push=0.08, rise=6), vfx=[GLOBE(crack=1, shake=[0, 200]), {"type": "warmlings", "centre": [0, 0, -20], "box": [30, 1, 24], "count": 14}],
  sfx=[{"type": "whoosh_air", "at": rel(82, 80)}, {"type": "riser", "at": rel(84, 80), "gain": -8}])
S("kittens", 86, "top", [D(0, -20, 10, "dotSmile", talk=False, clips=[HELD("castUpBoth")], y=TOPY, faces=[(89, "happyArcs")])], TOPCAM(),
  vfx=[GLOBE(crack=1), {"type": "warmlings", "mode": "huddle", "to": [0, TOPY + 1, -20], "count": 10, "size": 0.8}], sfx=[pop(rel(87, 86)), pop(rel(88, 86)), {"type": "bell_pop", "at": rel(89, 86)}])
S("crying", 92, "top", [GIANT("worried", z=-90, faces=[(95, "eyesClosedTalk")]), D(0, -20, 180, "blank", talk=False, clips=[HELD("castUpBoth")], y=TOPY, look=[0, 0.5])],
  cam([0, 63, -80], [8, 60, 4], push=0.12), vfx=[GLOBE(crack=1), {"type": "orbs", "mode": "stream", "centre": [4, 66, -86], "box": [0.5, 0.5, 0.5], "count": 1, "colors": ["#8ad8ff"], "size": [5, 5], "glow": 0.6, "to": [0, 61, -20], "f0": rel(97, 92), "f1": rel(99, 92) + 20}],
  sfx=[{"type": "riser", "at": rel(96, 92), "gain": -10}])
S("freeze", 100, "top", [D(0, -20, 180, "deadpan", talk=False, clips=[HELD("castUpBoth")], y=TOPY, faces=[(106, "eyesClosedTalk")])], cam([0, 59, -22], [4, 55, -8], push=0.1),
  vfx=[GLOBE(crack=1, heal0=rel(104, 100), heal1=rel(110, 100) + 10), {"type": "orbs", "mode": "drift", "centre": [0, 59, -20], "box": [8, 2, 8], "count": 30, "colors": ["#e8f8ff", "#a8d8ff"], "size": [0.2, 0.4], "glow": 1.0, "twinkle": 0.8}],
  sfx=[{"type": "splash", "at": 0, "gain": -6}, {"type": "click", "at": rel(104, 100)}, {"type": "riser", "at": rel(108, 100), "gain": -8}, {"type": "bell_pop", "at": rel(111, 100)}])

# ================================================================ 6. a warm winter (lines 21-23)
S("stopped", 112, "globe", [], cam([0, 10, -30], [10, 14, 26], push=0.1, rise=3), vfx=[GLOBE(), SNOW(600), {"type": "warmlings", "mode": "home", "centre": [0, 0, -22], "box": [30, 1, 20], "count": 14, "to": [0, 6, -48], "f0": rel(114, 112), "f1": rel(116, 112) + 20}],
  sfx=[{"type": "whoosh_air", "at": rel(114, 112)}, pop(rel(116, 112))])
S("warm", 117, "globe", [D(2, 0, 20, "happyArcs", talk=False), SM(-3, -2, 20, "bigHappy", talk=False)], cam([0, 4.6, -2], [3, 5.6, 11], push=0.12),
  vfx=[GLOBE(), SNOW(500), {"type": "warmlings", "mode": "huddle", "to": [-0.5, 0.2, 2], "count": 4, "size": 0.7}], crowds=[TOWNS("cheer", 10, 14)],
  sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -14}, {"type": "bell_pop", "at": rel(120, 117)}])
S("gentle", 123, "outside", [GIANT("happyArcs", clips=[HELD("reachForward")])], OUT(), vfx=[GLOBE(base=True, tiltFrom=0, tiltTo=5, t0=0, t1=40), SNOW(400)], sfx=[{"type": "bell_pop", "at": 10, "gain": -6}])
S("bin_sad", 126, "globe", [BIN(0, 0, 20, "worried", faces=[(128, "angryFrown")])], close(0, 0, side=-1.3), vfx=[GLOBE(), SNOW(300)], sfx=[{"type": "pop_soft", "at": rel(128, 126)}])

# ================================================================ 7. words on the glass (lines 24-26)
GLASS_Z = -78
S("mist", 129, "mist", [D(0, GLASS_Z + 6, 180, "blank", talk=False, look=[0, 0.2]), GIANT("worried", z=-100, y=-34)], cam([0, 16, GLASS_Z], [2, 5, GLASS_Z + 15], push=0.12),
  vfx=[GLOBE(mist=0.35), {"type": "skyText", "text": "XIN LỖI", "pos": [0, 14, GLASS_Z - 2], "height": 3.2, "color": "#8ab8e0", "appear": rel(133, 129), "billboard": True}],
  sfx=[{"type": "click", "at": rel(133, 129)}, {"type": "bell_pop", "at": rel(134, 129)}])
S("write_back", 135, "mist", [D(0, GLASS_Z + 2.5, 180, "dotSmile", talk=False, clips=[HELD("reachForward")]), GIANT("happyArcs", z=-100, y=-34)], cam([0, 6, GLASS_Z + 2], [-4, 6, GLASS_Z + 13], push=0.12),
  vfx=[GLOBE(mist=0.35), {"type": "skyText", "text": "KHÔNG SAO", "pos": [0, 7.2, GLASS_Z + 0.5], "height": 1.6, "color": "#c8a040", "appear": rel(137, 135), "billboard": True}],
  sfx=[{"type": "click", "at": rel(137, 135)}, {"type": "click", "at": rel(138, 135)}, pop(rel(140, 135))])
G2 = (150, 0, -20)
S("second", 142, "outside", [GIANT("dotSmile", x=70, z=-110, clips=[HELD("reachForward")]), A("dauhu", G2[0], G2[2] + 6, 0, "deadpan", talk=False, mirror=True)],
  cam([75, 20, -20], [75, 90, 430], push=0.1, rise=-4), vfx=[GLOBE(base=True, ), SNOW(300), {"type": "snowGlobe", "pos": list(G2), "r": R, "seed": 8, "shake": [rel(146, 142), rel(149, 142) + 30]},
  {"type": "snow", "centre": [G2[0], 0, G2[2]], "box": [100, 56, 100], "count": 400, "size": 0.4, "seed": 3, "swirl": [rel(146, 142), rel(149, 142) + 30]}, props(SNOWDISC() | {"pos": [G2[0], 0.12, G2[2]]})],
  sfx=[{"type": "riser", "at": 0, "gain": -8}, {"type": "whoosh_air", "at": rel(146, 142)}, {"type": "bell_pop", "at": rel(148, 142)}])
S("question", 150, "globe", [D(0, 0, 0, "dotSmile", faces=[(152, "neutralTalk"), (154, "happyArcs")])], close(0, 0, side=1.2, whip=8), vfx=[GLOBE(), SNOW(500)], sfx=[whoosh()])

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
story = {"audio": "audio/snow-globe.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
