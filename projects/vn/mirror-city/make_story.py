"""Writes story.json for 'Thành Phố Gương' (Ngày kì lạ 26, Đậu Hũ Đây).
usage: python projects/vn/mirror-city/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (149 phrases, 109 s).
New engine pieces: vfx bigMirror (see-through, cracks that spread and heal) and clock (src/engine/vfx/realms.ts);
actor flag `mirror` (a left-right flipped double). Nữ Hoàng Gương = cast "queen"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
DAYT = {**DAY, "fog": {"color": "#cfdcf2", "density": 0.006}}
MIR_SKY = {"top": "#5a4a9a", "horizon": "#c8b8f0", "gradientHeight": 0.5, "haze": "#d8ccf4", "hazeHeight": 0.07, "cloudLight": "#e8e0ff", "cloudDark": "#7a6aa8", "cloudCover": 0.5, "cloudScale": 1.2, "cloudSeed": 2}
MIR_L = {**DAY, "sky": MIR_SKY, "fog": {"color": "#bcb0e8", "density": 0.012},
         "lights": {"hemi": {"sky": "#d8d0ff", "ground": "#6a5a8a", "intensity": 1.3}, "key": {"color": "#e8e0ff", "intensity": 2.4, "from": [-0.55, 0.62, 0.6], "shadow": True}},
         "post": {**NIGHT_POST, "grade": {**NIGHT_POST["grade"], "saturation": 0.9, "gain": [0.96, 0.96, 1.06]}}}
NIGHT_L2 = {"sky": {"top": "#0a1030", "horizon": "#2a3466", "gradientHeight": 0.55, "haze": "#2a3666", "hazeHeight": 0.05, "cloudLight": "#3a4a80", "cloudDark": "#0a0f2a", "cloudCover": 0.2, "cloudScale": 1.3, "cloudSeed": 7},
            "post": NIGHT_POST, "fog": {"color": "#1a2244", "density": 0.01},
            "lights": {"hemi": {"sky": "#8a96d0", "ground": "#2a2a3a", "intensity": 1.6}, "key": {"color": "#ffe0c0", "intensity": 2.0, "from": [0.4, 0.6, 0.7], "shadow": True}}}
SCENES.update({"street": dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=DAYT, shadow={"focus": [0, 0, -8], "extent": 44}),
               "mirror": dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.6}}, look="DAY_SUN", lookOverrides=MIR_L, shadow={"focus": [0, 0, -8], "extent": 50}),
               "night": dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.9}}, look="NIGHT_EMBER", lookOverrides=NIGHT_L2, shadow={"focus": [0, 0, -6], "extent": 40})})
DRESS.update({"street": STREET_DRESS})

MZ = -2.0   # the plane of the mirror in pair shots
def MIR(x=0, z=MZ, w=3.4, h=6.4, **kw): return {"type": "bigMirror", "pos": [x, 0, z], "w": w, "h": h, "opacity": 0.32, "glow": 0.12, **kw}
def PAIR2(ch, x, d=2.2, face="dotSmile", rface=None, clips=(), rclips=None, rlag=0, **kw):
    """a person in front of the mirror at MZ (facing it) and their mirror person behind the glass (facing out, flipped)"""
    me = A(ch, x, MZ + d, 180, face, **{"talk": False, "clips": list(clips), **kw})
    rc = list(rclips if rclips is not None else clips)
    you = A(ch, x, MZ - d, 0, rface or face, **{"talk": False, "mirror": True, "clips": rc, **{k: v for k, v in kw.items() if k not in ("faces",)}})
    if "faces" in kw: you["faces"] = me["faces"] if rface is None else you["faces"]
    return [me, you]
OVER = lambda x, d=2.2, side=2.2, dist=7.5: cam([x, 4.6, MZ - d], [x + side, 5.6, MZ + d + dist], push=0.12)
SPARK = lambda c, n=20, box=(4, 5, 1): {"type": "orbs", "mode": "drift", "centre": list(c), "box": list(box), "count": n, "colors": ["#ffffff", "#cfe6f8"], "size": [0.15, 0.3], "glow": 1.0, "twinkle": 0.9}
STREET_MIRRORS = lambda **kw: [MIR(-7, -8, yaw=40, **kw), MIR(7, -11, yaw=-40, **kw), MIR(-7, -20, yaw=40, seed=3, **kw), MIR(7, -24, yaw=-40, seed=4, **kw), MIR(0, -34, 5, 9, seed=5, **kw)]
GREAT = (0, 0, -24)
def GREATM(**kw): return {"type": "bigMirror", "pos": list(GREAT), "w": 14, "h": 30, "opacity": 0.4, "glow": 0.25, "cracks": 30, "seed": 9, "frame": "#d8c890", **kw}
UPRAIN = {"type": "orbs", "mode": "rise", "centre": [0, 0, -14], "box": [40, 30, 40], "count": 160, "colors": ["#cfe0ff", "#a8c8ff"], "size": [0.12, 0.25], "glow": 0.6, "speed": 0.5}
CLOCKS = [{"type": "clock", "pos": [-4.5, 8, -10], "yaw": 30, "r": 2.0, "speed": -14}, {"type": "clock", "pos": [4.5, 10, -16], "yaw": -30, "r": 2.4, "speed": -10}]
FOUNTAIN = [dict(shape="cyl", pos=[0, 0.6, -6], size=[4.4, 1.2], color="#c8c0b8"), dict(shape="cyl", pos=[0, 1.15, -6], size=[3.9, 0.1], color="#9ad0f0", glow=0.4, opacity=0.85),
            dict(shape="cyl", pos=[0, 2, -6], size=[0.5, 2.4], color="#c8c0b8")]

D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **kw)
DM = lambda x, z, yaw=0, face="worried", **kw: A("dauhu", x, z, yaw, face, **{"mirror": True, "talk": False, **kw})
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, **kw})
BM = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, "mirror": True, **kw})
Q = lambda x, z, yaw=0, face="neutralTalk", **kw: A("queen", x, z, yaw, face, **kw)

# ================================================================ 1. the law (lines 1-3)
S("law", 0, "street", PAIR2("villager", 0, face="bigHappy", clips=[("wave", 0)]), OVER(0, side=2.6, dist=8), vfx=[MIR(seed=1), SPARK((0, 4, MZ))], sound="hit",
  sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "bell_pop", "at": 6}])
S("other_side", 3, "street", PAIR2("villager", 0, face="dotSmile"), OVER(0, side=-3.0, dist=8), vfx=[MIR(seed=1)], sfx=[{"type": "whoosh_air", "at": 0, "gain": -6}])
S("copy", 7, "street", PAIR2("villager", 0, face="dotSmile", clips=[("handUpQuick", 7)], faces=[(9, "eyesClosedTalk")]), OVER(0, side=-2.4), vfx=[MIR(seed=1)],
  sfx=[pop(rel(7, 7)), pop(rel(8, 7)), {"type": "pop_soft", "at": rel(9, 7)}])
S("keep_right", 11, "street", [], cam([0, 5, -18], [3, 7, 12], push=0.12), vfx=STREET_MIRRORS(), crowds=[crowd([-6, -30, 6, -4], 10, "water", 0, 0, 2, mood="calm", walk=0.5, bothWays=True)],
  sfx=[{"type": "bell_pop", "at": rel(12, 11)}])
S("uses", 14, "street", PAIR2("girl", 0, face="happyArcs", clips=[("handUpQuick", 14), ("cheerLoop", 15)]), OVER(0, side=2.0, dist=7), vfx=[MIR(seed=1), SPARK((0, 4, MZ))],
  sfx=[pop(rel(14, 14)), pop(rel(15, 14)), pop(rel(16, 14))])

# ================================================================ 2. nobody in Đậu Hũ's mirror (lines 4-6)
S("name", 20, "street", [D(0, MZ + 2.2, 180, "neutralTalk", faces=[(22, "deadpan")])], OVER(0, side=2.2, dist=7), vfx=[MIR(seed=1)], sfx=[pop(0), {"type": "click", "at": rel(23, 20)}])
S("empty", 24, "street", [D(1.6, 0.6, -20, "deadpan", talk=False, look=[-0.2, 0])], close(1.2, 0.6, side=1.4), vfx=[MIR(-1.6, -1.4, 2.2, 4.4, yaw=20, seed=2)],
  sfx=[{"type": "clock_tick", "at": 0, "dur": "shot", "gain": -14}])
S("bin", 30, "street", PAIR2("bin", 0, face="smug", clips=[("pointUp", 31)], faces=[(33, "laugh")]), OVER(0, side=2.4), vfx=[MIR(seed=1), SPARK((0, 4, MZ), 30)],
  sfx=[{"type": "bell_pop", "at": rel(32, 30)}, {"type": "camera_shutter", "at": rel(33, 30)}])

# ================================================================ 3. the cracks (lines 7-11)
S("cracks", 35, "street", [], cam([0, 5, -18], [3, 7, 12], push=0.12), vfx=STREET_MIRRORS(crackFrom=0, crackTo=1, f0=rel(37, 35), f1=rel(38, 35) + 20),
  sound="hit", sfx=[{"type": "click", "at": rel(37, 35)}, {"type": "click", "at": rel(37, 35) + 5}, {"type": "pop_c", "at": rel(38, 35)}])
S("wrong", 39, "street", [A("bin", 0, MZ + 2.2, 180, "laugh", talk=False), BM(0, MZ - 2.2, 0, "smug", faces=[(41, "worried"), (42, "angryFrown")])], OVER(0, side=2.8, dist=8),
  vfx=[MIR(seed=1, crack=0.6)], sfx=[pop(rel(41, 39)), {"type": "pop_b", "at": rel(42, 39)}])
S("step_out", 44, "street", [A("villager", 0.8, MZ + 2.6, 180, "hollowShock", talk=False),
                              A("villager", -0.8, MZ - 2.2, 0, "angryFrown", talk=False, mirror=True, clips=[WALK()], path=[{"f": 0, "pos": [-0.8, MZ - 2.2]}, {"f": rel(47, 44), "pos": [-0.8, MZ - 2.2]}, {"f": rel(48, 44) + 30, "pos": [-0.8, MZ + 4]}])],
  cam([0, 4.4, MZ], [5, 5.2, MZ + 9], push=0.1), vfx=[MIR(seed=1, crack=0.8)], sfx=[{"type": "whoosh_short", "at": rel(47, 44)}, {"type": "pop_c", "at": rel(48, 44)}])
DOUBLES = [A(["villager", "girl", "bin", "villager", "girl"][k], -6 + k * 3, -6 - (k % 2) * 4, 0, ["angryFrown", "smug", "angryTalk", "smug", "angryFrown"][k], talk=False, mirror=True,
             clips=[WALK()], path=[{"f": 0, "pos": [-6 + k * 3, -14 - (k % 2) * 4]}, {"f": 200, "pos": [-6 + k * 3, -2 - (k % 2) * 4]}]) for k in range(5)]
S("hundreds", 49, "street", DOUBLES, cam([0, 4.6, -6], [2, 6, 12], push=0.1), vfx=STREET_MIRRORS(crack=1),
  crowds=[crowd([-7, -40, 7, -16], 18, "water", 0, 0, 7, mood="worried", walk=0.6, walkDir=0)], sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -14}])
S("bin_inside", 54, "street", [BM(2.4, MZ + 2.6, 20, "smug", faces=[(58, "laugh")]), A("bin", -0.4, MZ - 1.2, 0, "hollowShock", talk=False, clips=[("handUpQuick", 58), ("handUpQuick", 59)], faces=[(59, "angryTalk")])],
  cam([0.4, 4.4, MZ], [-2.4, 5.2, MZ + 10], push=0.1, shake=IMPACT(rel(59, 54))), vfx=[MIR(seed=1, crack=1)],
  sfx=[{"type": "whoosh_short", "at": rel(56, 54)}, {"type": "click", "at": rel(59, 54)}, {"type": "click", "at": rel(59, 54) + 8}])

# ================================================================ 4. the Mirror Queen (lines 12-14)
S("queen", 60, "street", [Q(0, -6, 0, "neutralTalk", talk=False, y=1.2, lift=[{"f": 0, "y": -5}, {"f": 30, "y": 0, "ease": "out"}], faces=[(63, "worried")])],
  cam([0, 5.6, -6], [2, 6.2, 4.4], push=0.1), vfx=[props(*FOUNTAIN), SPARK((0, 5, -6), 40, (6, 8, 4)), {"type": "orbs", "mode": "rise", "centre": [0, 1, -6], "box": [5, 8, 5], "count": 30, "colors": ["#cfe6f8"], "size": [0.2, 0.4], "glow": 0.9}],
  sfx=[{"type": "splash", "at": 0, "gain": -8}, {"type": "bell_pop", "at": 20}])
S("breaking", 64, "street", [Q(0, -6, 0, "worried", talk=True, y=1.2, faces=[(67, "hollowShock")])], close(0, -6, side=1.2, ty=6.0, h=6.2),
  vfx=[props(*FOUNTAIN), SPARK((0, 5, -6), 30, (6, 8, 4))], sfx=[{"type": "riser_fear", "at": rel(66, 64), "gain": -8}])
S("only_one", 69, "street", [Q(0, -6, 10, "neutralTalk", talk=True, y=1.2, clips=[("pointUp", 71)]), D(3.6, -1, 40, "blank", talk=False, faces=[(76, "deadpan")])],
  cam([1.6, 5, -4], [6, 6, 6], push=0.12), vfx=[props(*FOUNTAIN), SPARK((0, 5, -6), 20, (6, 8, 4))], sfx=[pop(rel(71, 69)), {"type": "bell_pop", "at": rel(76, 69)}])

# ================================================================ 5. through the glass (lines 15-19)
S("step_in", 79, "street", [D(0, MZ + 3, 180, "deadpan", talk=False, clips=[WALK()], path=[{"f": 0, "pos": [0, MZ + 4]}, {"f": 50, "pos": [0, MZ - 3]}])], cam([0, 4.4, MZ], [3, 5.4, MZ + 10], push=0.1),
  vfx=[MIR(seed=1, crack=1, w=4, h=7), SPARK((0, 4, MZ), 40)], sfx=[{"type": "whoosh_air", "at": 20}, {"type": "riser", "at": 10, "gain": -8}])
S("backwards", 80, "mirror", [D(0, 4, 20, "hollowShock", talk=False, look=[0, 0.3])], cam([0, 6, -8], [3, 5.6, 13], push=0.12),
  vfx=[UPRAIN] + CLOCKS + [props(dict(shape="box", pos=[-7.4, 6, -6], size=[0.3, 1.6, 4], color="#e8d8b0"), dict(shape="box", pos=[7.4, 6, -9], size=[0.3, 1.6, 4], color="#e8d8b0"))],
  sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -14}, {"type": "clock_tick", "at": rel(84, 80), "dur": 1.4, "gain": -8}])
S("great_mirror", 85, "mirror", [D(0, 6, 180, "hollowShock", talk=False, look=[0, 0.4])], cam([0, 14, -24], [4, 3, 16], push=0.1, rise=3), vfx=[GREATM(crack=0.85), UPRAIN, SPARK((0, 12, -24), 60, (16, 24, 2))],
  sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -6}])
HOLD = (0, -22.6)
S("holding", 89, "mirror", [DM(HOLD[0], HOLD[1], 180, "worried", clips=[HELD("reachForward")])], cam([0, 5, -24], [6, 6, -10], push=0.1, shake=TREMBLE(0, 40)),
  vfx=[GREATM(crack=0.85), SPARK((0, 6, -24), 30, (10, 10, 2))], sfx=[{"type": "hiss", "at": 0, "gain": -16}, {"type": "click", "at": 30}])
S("like_me", 94, "mirror", [DM(0, 0, 0, "worried", look=[0.1, 0], faces=[(97, "nervous")])], close(0, 0, side=-1.4), vfx=[SPARK((0, 5, 0), 12, (3, 3, 2))], sfx=[pop(rel(96, 94))])
S("seven_years", 99, "mirror", [DM(-1.6, -20.6, 30, "worried", faces=[(103, "eyesClosedTalk")], clips=[HELD("reachForward")]), D(2.2, -18, -40, "hollowShock", talk=False)],
  cam([0, 5, -20], [2, 6, -9], push=0.12), vfx=[GREATM(crack=0.85)], sfx=[{"type": "clock_tick", "at": rel(103, 99), "dur": 1.2, "gain": -12}])
S("sorry", 105, "mirror", [DM(0, 0, 0, "worried", talk=True, faces=[(108, "nervous")])], close(0, 0, side=1.4), vfx=[SPARK((0, 5, 0), 12, (3, 3, 2))], sfx=[pop(rel(108, 105))])
S("half", 110, "mirror", [D(0, 0, 0, "dotSmile", faces=[(111, "smug")])], close(0, 0, side=-1.4), vfx=[], sfx=[{"type": "bell_pop", "at": rel(111, 110)}])

# ================================================================ 6. holding it together (lines 22-23)
HEAL0, HEAL1 = rel(118, 113), rel(120, 113) + 30
S("together", 113, "mirror", [DM(-1.2, GREAT[2] - 1.0, 0, "worried", clips=[HELD("reachForward")], faces=[(118, "happyArcs")]), D(1.2, GREAT[2] + 1.0, 180, "dotSmile", talk=False, clips=[HELD("reachForward")])],
  cam([0, 6, GREAT[2]], [7, 7, GREAT[2] + 15], push=0.1, rise=2), vfx=[GREATM(crackFrom=0.85, crackTo=0, f0=HEAL0, f1=HEAL1), SPARK((0, 8, GREAT[2]), 60, (14, 16, 2))],
  sfx=[{"type": "riser", "at": HEAL0 - 10, "gain": -6}, {"type": "bell_pop", "at": HEAL1}])
S("pulled_back", 121, "street", [A("bin", 0, MZ + 2, 180, "hollowShock", talk=False, lift=[{"f": 0, "y": 2.5}, {"f": rel(125, 121), "y": 2.5}, {"f": rel(125, 121) + 12, "y": 0, "ease": "in"}],
                                  path=[{"f": 0, "pos": [0, MZ - 1]}, {"f": rel(124, 121), "pos": [0, MZ - 1]}, {"f": rel(125, 121) + 12, "pos": [0, MZ + 2.5]}], faces=[(126, "blank")])],
  cam([0, 4, MZ], [4, 5.4, MZ + 10], push=0.1, shake=IMPACT(rel(125, 121) + 12)), vfx=[MIR(seed=1, crackFrom=1, crackTo=0, f0=0, f1=30), SPARK((0, 4, MZ), 30)],
  crowds=[crowd([-8, -24, 8, -10], 10, "water", 0, 0.4, 3, mood="cheer")], sfx=[{"type": "whoosh_quick", "at": 0}, {"type": "pop_b", "at": rel(125, 121) + 12}])

# ================================================================ 7. one second late (lines 24-27)
S("that_night", 128, "night", PAIR2("dauhu", 0, face="deadpan", rface="deadpan", clips=[("wave", 132)], rclips=[("wave", 132)]), OVER(0, side=2.4, dist=7.5), vfx=[MIR(seed=1)],
  sfx=[{"type": "clock_tick", "at": 0, "dur": 1.0, "gain": -14}, {"type": "bell_pop", "at": rel(132, 128)}])
LATE1 = -1000 - (rel(136, 134) + 30)
S("late", 134, "night", [D(0, MZ + 2.2, 180, "dotSmile", talk=False, clips=[("wave", 136)]), DM(0, MZ - 2.2, 0, "dotSmile", clips=[("wave", LATE1)])], OVER(0, side=2.8, dist=8),
  vfx=[MIR(seed=1)], sfx=[{"type": "click", "at": rel(136, 134)}, {"type": "click", "at": rel(136, 134) + 30}])
S("on_purpose", 138, "night", [DM(0, 0, 0, "smug", faces=[(140, "happyArcs")])], close(0, 0, side=1.4), vfx=[SPARK((0, 5, 0), 14, (3, 3, 2))], sfx=[pop(rel(140, 138))])
S("question", 143, "street", [D(0, 0, 0, "dotSmile", faces=[(145, "neutralTalk"), (148, "happyArcs")])], close(0, 0, side=1.2, whip=8), vfx=[MIR(-3.2, -3, 3, 6, yaw=25, seed=2)], sfx=[whoosh()])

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
story = {"audio": "audio/mirror-city.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
