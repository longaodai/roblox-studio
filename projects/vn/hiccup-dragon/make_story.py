"""Writes story.json for 'Ngọn Núi Bị Nấc Cụt' (Ngày kì lạ 22, Đậu Hũ Đây).
usage: python projects/vn/hiccup-dragon/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (137 phrases, 106 s).
New engine pieces: vfx sleepDragon (src/engine/vfx/nature.ts), accessory shell (Master Turtle); seasons = orbs falling."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
GRASS = {"dark": "#5a8a3a", "light": "#8ac04a"}
SNOWG = {"dark": "#d8e0ea", "light": "#f4f8fc"}
COLD = {**DAY, "sky": {**BLUE_SKY, "top": "#7a90b8", "horizon": "#d8e0ec", "cloudCover": 0.6}, "fog": {"color": "#e0e8f0", "density": 0.0025},
        "lights": {"hemi": {"sky": "#e0e8ff", "ground": "#a0a8b8", "intensity": 1.6}, "key": {"color": "#e8f0ff", "intensity": 2.0, "from": [-0.3, 0.6, 0.6], "shadow": True}}}
HOT = {**DAY, "sky": {**BLUE_SKY, "top": "#3a7ae8", "horizon": "#f8e8a0", "cloudCover": 0.05}, "fog": {"color": "#f8e8c0", "density": 0.0015},
       "lights": {"hemi": {"sky": "#fff0c0", "ground": "#a08050", "intensity": 1.5}, "key": {"color": "#fff0b0", "intensity": 2.8, "from": [0.2, 0.9, 0.4], "shadow": True}}}
PINK = {**DAY, "sky": {**BLUE_SKY, "top": "#8ab0e8", "horizon": "#f8d8e8"}, "fog": {"color": "#f4dce8", "density": 0.0015}}
AUTUMN = {**DAY, "sky": {**BLUE_SKY, "top": "#5a6aa8", "horizon": "#f0b070", "cloudCover": 0.35}, "fog": {"color": "#e8c090", "density": 0.002},
          "lights": {"hemi": {"sky": "#f0d0a0", "ground": "#6a4a2a", "intensity": 1.4}, "key": {"color": "#ffc070", "intensity": 2.4, "from": [0.6, 0.35, 0.5], "shadow": True}}}
THROAT = {"sky": {"top": "#1a0408", "horizon": "#4a1018", "gradientHeight": 0.5, "haze": "#5a1a22", "hazeHeight": 0.1, "cloudLight": "#6a2a30", "cloudDark": "#1a0408", "cloudCover": 0.0, "cloudScale": 1, "cloudSeed": 1},
          "fog": {"color": "#5a1a24", "density": 0.03}, "post": {**NIGHT_POST, "bloom": {"strength": 0.4, "radius": 0.8, "threshold": 0.85}},
          "lights": {"hemi": {"sky": "#ff9a8a", "ground": "#6a1a2a", "intensity": 1.4}, "key": {"color": "#ffb090", "intensity": 1.8, "from": [0.3, 0.8, 0.5], "shadow": True}}}
NSKY = {"top": "#0a1030", "horizon": "#2a3466", "gradientHeight": 0.55, "haze": "#2a3666", "hazeHeight": 0.05, "cloudLight": "#3a4a80", "cloudDark": "#0a0f2a", "cloudCover": 0.2, "cloudScale": 1.3, "cloudSeed": 7}
NIGHT = {"sky": NSKY, "post": NIGHT_POST, "fog": {"color": "#1a2244", "density": 0.003},
         "lights": {"hemi": {"sky": "#8a96d0", "ground": "#2a3a2a", "intensity": 1.4}, "key": {"color": "#dce6ff", "intensity": 2.2, "from": [-0.3, 0.7, 0.6], "shadow": True}}}
def FIELD(ground=GRASS, look=None): return dict(set="nightField", setParams={"houses": {"count": 0}, "ground": ground}, look="DAY_SUN", lookOverrides=look or {**DAY, "fog": {"color": "#cfdcf2", "density": 0.003}}, shadow={"focus": [0, 0, -8], "extent": 50})
def STREET(look=None): return dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=look or {**DAY, "fog": {"color": "#cfdcf2", "density": 0.001}}, shadow={"focus": [0, 0, -8], "extent": 44})
SCENES.update({"village": STREET(), "vsnow": STREET(COLD), "vhot": STREET(HOT), "vpink": STREET(PINK), "vfall": STREET(AUTUMN),
               "vnight": dict(STREET(NIGHT), look="NIGHT_EMBER"),
               "nose": FIELD(), "nosesnow": FIELD(SNOWG, COLD), "spring": FIELD(GRASS, PINK),
               "throat": dict(set="nightField", setParams={"houses": {"count": 0}, "ground": {"dark": "#8a2a3a", "light": "#b84a5a"}}, look="NIGHT_EMBER", lookOverrides=THROAT, shadow={"focus": [0, 0, -8], "extent": 40})})
FAR = lambda **kw: {"type": "sleepDragon", "pos": [0, 0, -190], "size": 3.2, "seed": 2, **kw}          # the mountain at the end of the street
NEAR = lambda **kw: {"type": "sleepDragon", "pos": [0, 0, -14], "size": 1, "seed": 2, **kw}           # its snout tip lands at about z -8.5
def FALLING(cols, n=140, c=(0, 12, -14), box=(40, 26, 40), size=(0.25, 0.5), glow=0.0):
    return {"type": "orbs", "mode": "rise", "fall": True, "centre": list(c), "box": list(box), "count": n, "colors": cols, "size": list(size), "glow": glow, "twinkle": 0.0}
SNOW = lambda **kw: FALLING(["#ffffff", "#eef4ff"], glow=0.35, **kw)
PETALS = lambda **kw: FALLING(["#ffb8d0", "#ffd8e4", "#ff98b8"], glow=0.4, **kw)
LEAVES = lambda **kw: FALLING(["#f0a030", "#e87a20", "#f2c040"], glow=0.35, **kw)
HEAT = lambda: {"type": "orbs", "mode": "rise", "centre": [0, 6, -14], "box": [30, 12, 30], "count": 40, "colors": ["#fff4c0"], "size": [0.3, 0.6], "glow": 0.5, "twinkle": 0.3}
CARP = lambda c, r=0.6, **kw: {"type": "skyFish", "mode": "school", "centre": list(c), "radius": [r, r], "height": 0.4, "count": 1, "colors": ["#f2b020"], "stripe": "#ff7a20", "size": [2.6, 2.6], "glow": 0.5, "speed": 0.3, **kw}
RIBS = [dict(shape="box", pos=[sx * 7, 5, z], size=[1.2, 12, 1.4], color="#c85a6a", rotZ=-sx * 18) for z in (-4, -12, -20, -28, -36) for sx in (-1, 1)] + \
       [dict(shape="box", pos=[0, 10.6, z], size=[12, 1.2, 1.4], color="#c85a6a") for z in (-4, -12, -20, -28, -36)]
FISH_RACK = [dict(shape="box", pos=[x, 1.6, -12.4], size=[0.5, 1.0, 0.2], color="#c8d8e0") for x in (8.6, 9.4, 10.2, 11.0)] + [dict(shape="box", pos=[9.8, 2.2, -12.4], size=[3.4, 0.12, 0.12], color="#6a4a2e")]
CUP = lambda x, y, z: dict(shape="cyl", pos=[x, y, z], size=[0.35, 0.7], color="#bfe4ff", glow=0.2)
LEMON = lambda x, y, z: dict(shape="box", pos=[x, y, z], size=[0.6, 0.45, 0.45], color="#f2e040", glow=0.15)

# ---------------------------------------------------------------- people
D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **kw)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, **kw})
MASK = lambda x, z, yaw=0, face="smug", **kw: A("binmask", x, z, yaw, face, **{"talk": False, **kw})
TUR = lambda x, z, yaw=0, face="neutralTalk", **kw: A("turtle", x, z, yaw, face, **kw)
def HIC(f, h=0.5): return [{"f": 0, "y": 0}, {"f": f, "y": 0}, {"f": f + 4, "y": h, "ease": "out"}, {"f": f + 10, "y": 0, "ease": "in"}]
def FOLK(seed=1, mood="calm", n=10, area=(-6, -30, 6, -12), cheer=0.0, **kw): return [crowd(list(area), n, "water", 0, cheer, seed, mood=mood, variety=24, **kw)]
VCAM = lambda **kw: cam([0, 22, -120], [3, 7, 12], **kw)    # down the street to the mountain

# ================================================================ 1. the law (lines 1-3)
S("law", 0, "village", [D(1.4, 1.5, 10, "dotSmile", talk=False, look=[0, 0.05])], VCAM(push=0.12, rise=2), vfx=[FAR()], crowds=FOLK(1, "calm", 10),
  sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}])
S("summer", 4, "vhot", [], cam([0, 18, -150], [8, 10, -20], push=0.15), vfx=[FAR(), HEAT()], sfx=[{"type": "whoosh_air", "at": 4}])
S("winter", 6, "vsnow", [], cam([0, 18, -150], [8, 10, -20], push=0.15), vfx=[FAR(), SNOW(c=(0, 14, -40), box=(50, 30, 80))], sfx=[{"type": "whoosh_short", "at": 0}])
S("rice", 10, "nose", [], cam([0, 16, -40], [26, 26, 2], push=0.12),
  vfx=[NEAR(), props(*FISH_RACK)], crowds=[crowd([-10, -50, 10, -40], 6, "water", 0, 0.0, 2, mood="calm", variety=24)], sfx=[pop(rel(12, 10))])
S("hush", 14, "nose", [A("bin", -3, -3, 100, "nervous", talk=False, clips=[WALK()], path=[{"f": 0, "pos": [-6, -3]}, {"f": 60, "pos": [-2, -3]}]), D(2, -2, 100, "nervous", talk=False, clips=[WALK()], path=[{"f": 0, "pos": [-1, -2]}, {"f": 60, "pos": [3, -2]}])], cam([0, 4.6, -3], [-3, 6.0, 13], push=0.12), vfx=[NEAR()], sfx=[{"type": "pop_soft", "at": 6, "gain": -12}])

# ================================================================ 2. my hiccups (lines 4-6)
S("name", 17, "village", [D(0, -2, 0, "neutralTalk", lift=HIC(rel(19, 17) + 4), faces=[(19, "deadpan")])], close(0, -2), vfx=[FAR()], sfx=[pop(), {"type": "pop_c", "at": rel(19, 17) + 4}])
S("hic", 23, "village", [D(0, -2, 0, "deadpan", talk=False, lift=HIC(2, 0.7), faces=[(24, "neutralTalk")])], close(0, -2, side=1.0, dist=6.6, push=0.05), vfx=[FAR()],
  sfx=[{"type": "pop_b", "at": 2}], sound="hit")
S("upside", 25, "village", [D(0, -2, 0, "nervous", talk=False, clips=[HELD("presentPlate")], lift=HIC(rel(28, 25), 0.6), faces=[(27, "deadpan")])], close(0, -2),
  vfx=[FAR(), props(CUP(0.6, 3.7, -1.0))], sfx=[{"type": "splash", "at": 10, "gain": -10}, {"type": "pop_b", "at": rel(28, 25)}])
S("lemon", 29, "village", [D(0, -2, 0, "smug", talk=False, clips=[HELD("presentPlate")], faces=[(30, "angryFrown"), (31, "deadpan")], lift=HIC(rel(31, 29), 0.6))], close(0, -2),
  vfx=[FAR(), props(LEMON(0.6, 3.6, -1.0))], sfx=[{"type": "pop_c", "at": rel(30, 29)}, {"type": "pop_b", "at": rel(31, 29)}])

# ================================================================ 3. the dragon hiccups (lines 7-10)
S("shake", 32, "village", [D(1.4, 1.5, 10, "hollowShock", talk=False, look=[0, 0.05])], VCAM(push=0.1, shake=IMPACT(rel(34, 32))), vfx=[FAR(hiccups=[rel(34, 32)])], crowds=FOLK(2, "panic", 10),
  sound="hit", sfx=[{"type": "thunder", "at": rel(34, 32), "gain": -6}, {"type": "crowd_panic", "at": rel(34, 32), "dur": 1.4, "gain": -12}])
S("dragon_hic", 37, "nose", [], cam([0, 7, -16], [14, 8, 8], push=0.12, shake=IMPACT(rel(38, 37))), vfx=[NEAR(hiccups=[rel(38, 37)])], sound="hit", sfx=[{"type": "pop_c", "at": rel(38, 37)}])
DUO = lambda face1, face2: [D(1.4, -2.2, -20, face1, talk=False), A("bin", -1.6, -2.8, 20, face2, talk=False)]
DCAM = lambda **kw: cam([0, 4.4, -2.6], [0.6, 5.0, 8], push=0.12, **kw)
S("seasons", 39, "vpink", DUO("hollowShock", "nervous"), DCAM(shake=IMPACT(0)), vfx=[FAR(hiccups=[0]), PETALS(c=(0, 10, -6), box=(16, 14, 16))], sfx=[{"type": "pop_b", "at": 0}])
S("snow", 41, "vsnow", DUO("worried", "hollowShock"), DCAM(shake=IMPACT(0)), vfx=[FAR(hiccups=[0]), SNOW(c=(0, 10, -6), box=(16, 14, 16))], sfx=[{"type": "pop_c", "at": 0}, {"type": "whoosh_short", "at": 0}])
S("sun", 42, "vhot", DUO("nervous", "worried"), DCAM(shake=IMPACT(0)), vfx=[FAR(hiccups=[0]), HEAT()], sfx=[{"type": "pop_b", "at": 0}, {"type": "hiss", "at": 4, "gain": -12}])
S("blossom", 43, "vpink", DUO("dotSmile", "blank"), DCAM(shake=IMPACT(0)), vfx=[FAR(hiccups=[0]), PETALS(c=(0, 10, -6), box=(16, 14, 16))], sfx=[{"type": "pop_c", "at": 0}, {"type": "bell_pop", "at": 6, "gain": -8}])
S("leaves", 44, "vfall", DUO("deadpan", "angryFrown"), DCAM(shake=IMPACT(0)), vfx=[FAR(hiccups=[0]), LEAVES(c=(0, 10, -6), box=(16, 14, 16))], sfx=[{"type": "pop_b", "at": 0}, {"type": "whoosh_air", "at": 4, "gain": -6}])
S("confused_rice", 45, "nose", [], cam([0, 12, -26], [34, 18, 16], push=0.12), vfx=[NEAR(hiccups=[12, 50]), SNOW(c=(0, 22, -46), box=(30, 14, 20), n=60), LEAVES(c=(0, 22, -46), box=(30, 14, 20), n=50)],
  sfx=[{"type": "pop_b", "at": 12}, {"type": "pop_c", "at": 50}])

# ================================================================ 4. Master Turtle and Bin (lines 11-14)
S("turtle", 49, "village", [TUR(0, -4, 20, "neutralTalk", talk=False, clips=[WALK()], path=[{"f": 0, "pos": [-4, -6]}, {"f": 90, "pos": [0, -3.6]}], faces=[(52, "smug")])],
  cam([-1, 4.0, -4], [2.4, 4.8, 5], push=0.1), vfx=[FAR()], crowds=FOLK(3, "calm", 8), sfx=[pop(rel(50, 49)), {"type": "clock_tick", "at": 0, "dur": 1.6, "gain": -14}])
S("scare", 53, "village", [TUR(0, -3.6, 0, "neutralTalk", talk=True, clips=[("pointUp", 54)])], cam([0, 3.8, -3.6], [1.4, 4.4, 3.6], push=0.08), vfx=[FAR()], sfx=[pop(rel(54, 53))])
S("volunteer", 56, "village", [MASK(0, -2.6, 0, "smug", clips=[("armsUp", 56)], talk=False)], close(0, -2.6), vfx=[FAR()], sfx=[{"type": "pop_b", "at": rel(57, 56)}, {"type": "riser", "at": rel(58, 56), "gain": -10}])
S("boo", 59, "nose", [MASK(0, -6, 180, "scream", clips=[("armsUp", 59)], path=[{"f": 0, "pos": [4, -2]}, {"f": 14, "pos": [0, -6]}])], cam([0, 5, -8], [8, 6, 4], push=0.1, shake=TREMBLE(rel(61, 59), 20)),
  vfx=[NEAR()], sfx=[{"type": "whoosh_quick", "at": 0}, {"type": "crowd_cheer", "at": rel(61, 59), "dur": 0.8, "gain": -10}])
S("sneeze", 62, "nose", [MASK(0, -6, 180, "hollowShock", lift=[{"f": 0, "y": 0}, {"f": 8, "y": 0}, {"f": 40, "y": 40, "ease": "out"}], path=[{"f": 8, "pos": [0, -6]}, {"f": 40, "pos": [0, 60]}])],
  cam([0, 8, -10], [22, 10, 14], push=0.05, shake=IMPACT(4)), vfx=[NEAR(sneeze=2)], sound="hit", sfx=[{"type": "whoosh_air", "at": 2}, {"type": "thunder", "at": 2, "gain": -10}])
LAKE = [dict(shape="box", pos=[40, 0.05, -60], size=[40, 0.1, 30], color="#4a9ad8", glow=0.15)] + [dict(shape="box", pos=[x, h / 2, -60], size=[16, h, 14], color="#5a9a4a") for x, h in ((-30, 8), (-8, 12), (14, 9))]
S("three_hills", 63, "nose", [MASK(-50, -60, 90, "scream", clips=[HELD("armsUp")], roll=0, lift=[{"f": 0, "y": 20}, {"f": rel(65, 63), "y": 22, "ease": "out"}, {"f": rel(65, 63) + 14, "y": 0, "ease": "in"}],
                                path=[{"f": 0, "pos": [-50, -60]}, {"f": rel(65, 63) + 14, "pos": [40, -60]}])],
  cam([0, 10, -60], [0, 18, 10], push=0.05), vfx=[props(*LAKE)],
  sfx=[{"type": "whoosh_quick", "at": 4}, {"type": "whoosh_short", "at": 20}, {"type": "splash", "at": rel(65, 63) + 14}])

# ================================================================ 5. into the dragon (lines 14-17)
S("still_hic", 66, "nosesnow", [TUR(2.4, -2.6, -30, "worried", talk=False, faces=[(68, "deadpan")])], cam([0, 6, -12], [8, 6, 6], push=0.1, shake=IMPACT(rel(67, 66))),
  vfx=[NEAR(hiccups=[rel(67, 66)]), SNOW(c=(0, 10, -8), box=(30, 18, 24))], sfx=[{"type": "pop_c", "at": rel(67, 66)}, {"type": "whoosh_short", "at": rel(68, 66)}])
S("last_way", 69, "nosesnow", [TUR(0, -3.6, 0, "deadpan", talk=True, faces=[(71, "neutralTalk")])], cam([0, 3.8, -3.6], [-1.4, 4.4, 3.6], push=0.08), vfx=[SNOW(c=(0, 8, -4), box=(14, 10, 12))], sfx=[pop(rel(71, 69))])
S("look_at_me", 75, "vsnow", [D(0, -2, 0, "hollowShock", talk=False, lift=HIC(rel(77, 75), 0.6), faces=[(77, "deadpan")])], cam([0, 5.2, -2], [1.0, 5.6, 9], push=0.15),
  vfx=[FAR(), SNOW(c=(0, 10, -6), box=(20, 14, 20))], crowds=[crowd([-7, -14, 7, -7], 10, "water", 0, 0.0, 4, mood="stunned", variety=24)], sfx=[{"type": "whoosh_short", "at": 0}, {"type": "pop_b", "at": rel(77, 75)}])
S("walk_in", 79, "nose", [D(0, -4.6, 180, "nervous", talk=False, clips=[WALK()], path=[{"f": 0, "pos": [3, 2]}, {"f": 60, "pos": [0, -6.5]}], lift=[{"f": 0, "y": 0}, {"f": 60, "y": 2.0}])],
  cam([0, 5, -10], [12, 6, 6], push=0.1), vfx=[NEAR(mouth=1)], sfx=[{"type": "riser_fear", "at": 0, "gain": -10}, {"type": "pop_soft", "at": 20, "gain": -12}, {"type": "pop_soft", "at": 40, "gain": -12}])
S("cave", 81, "throat", [D(0, 0, 180, "hollowShock", talk=False, look=[0, 0.06])], cam([0, 6, -20], [3, 4.6, 8], push=0.12),
  vfx=[props(*RIBS), {"type": "orbs", "mode": "rise", "centre": [0, 6, -14], "box": [14, 10, 30], "count": 50, "colors": ["#ffd0b0", "#ffb0a0"], "size": [0.4, 0.8], "glow": 0.6}],
  sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -14}, {"type": "transition", "at": 0, "gain": -8}])
S("carp", 84, "throat", [D(0, -10, 180, "hollowShock", talk=False)], cam([0, 4, -16], [3.6, 5.2, -4], push=0.12, shake=TREMBLE(rel(88, 84), 30)),
  vfx=[props(*RIBS), CARP((0, 3.4, -18), r=0.8)], sound="hit", sfx=[{"type": "splash", "at": rel(88, 84), "gain": -8}])
S("swallowed", 89, "throat", [D(0, -10, 180, "neutralTalk", talk=False, look=[0, -0.04])], cam([0, 3.6, -18], [-4, 5.4, -8], push=0.1, shake=IMPACT(rel(92, 89))),
  vfx=[props(*RIBS), CARP((0, 3.4, -18), r=0.8)], sfx=[{"type": "splash", "at": rel(91, 89), "gain": -10}, {"type": "pop_c", "at": rel(92, 89)}])
S("hug", 93, "throat", [D(0, -16.4, 180, "eyesClosedTalk", talk=False, clips=[HELD("presentPlate")], lift=HIC(rel(95, 93), 0.8), faces=[(95, "hollowShock")])],
  cam([0, 4.4, -16.4], [-2.0, 5.0, -24], push=0.08, shake=IMPACT(rel(96, 93))), vfx=[props(*RIBS), CARP((2.0, 2.8, -17.2), r=0.15)],
  sfx=[{"type": "pop_b", "at": rel(95, 93)}, {"type": "thunder", "at": rel(96, 93), "gain": -12}])
S("firework", 97, "nose", [D(0, -6, 0, "laugh", talk=False, clips=[HELD("armsUp")], lift=[{"f": 0, "y": 4}, {"f": 50, "y": 34, "ease": "out"}], path=[{"f": 0, "pos": [0, -6]}, {"f": 50, "pos": [0, 20]}])],
  cam([0, 14, 0], [18, 6, 22], push=0.05, shake=IMPACT(0)),
  vfx=[NEAR(mouth=1, hiccups=[0]), CARP((0, 10, -2), r=3, speed=0.4), {"type": "orbs", "mode": "release", "centre": [0, 6, -6], "to": [0, 16, 4], "box": [40, 30, 30], "count": 120, "f0": 0, "f1": 40,
                                                                     "colors": ["#ffe07a", "#ff9a5a", "#ffffff"], "size": [0.3, 0.7], "glow": 1.0}],
  sound="hit", sfx=[{"type": "riser_burst", "at": 0}, {"type": "crowd_cheer", "at": 20, "dur": 1.6, "gain": -10}])

# ================================================================ 6. spring and a star (lines 22-24)
S("spring", 103, "vpink", [D(1.4, 1.5, 10, "bigHappy", talk=False, look=[0, 0.05])], VCAM(push=0.12, rise=2), vfx=[FAR(), PETALS(c=(0, 14, -40), box=(30, 28, 90), n=200)],
  crowds=FOLK(4, "cheer", 12, cheer=0.6), sfx=[{"type": "riser_burst", "at": 0, "gain": -8}, {"type": "crowd_cheer", "at": 10, "dur": "shot", "gain": -12}])
S("star", 109, "vnight", [D(0, 0, 180, "hollowShock", talk=False, look=[0, 0.1], faces=[(111, "bigHappy")])], cam([0, 40, -80], [3, 4.6, 8], push=0.1, rise=6),
  vfx=[{"type": "skyFish", "mode": "gather", "centre": [0, 6, -4], "to": [0, 46, -90], "f0": 0, "f1": rel(111, 109), "box": [2, 2, 2], "count": 1, "colors": ["#f2b020"], "size": [2.6, 2.6], "glow": 0.6},
       {"type": "orbs", "mode": "drift", "centre": [0, 46, -90], "box": [0.5, 0.5, 0.5], "count": 3, "colors": ["#ffe07a"], "size": [6, 8], "glow": 1.0, "twinkle": 0.4},
       {"type": "orbs", "mode": "drift", "centre": [0, 60, -140], "box": [200, 60, 30], "count": 70, "colors": ["#ffffff", "#fff4c8"], "size": [0.4, 0.9], "glow": 0.9, "twinkle": 0.7}],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "bell_pop", "at": rel(111, 109)}])
S("one_eye", 113, "spring", [D(4, -2, -40, "hollowShock", talk=False, look=[-0.04, 0.03], faces=[(116, "dotSmile")])], cam([0, 7, -14], [10, 7.6, 2], push=0.1),
  vfx=[NEAR(eyeOpen=[0, rel(116, 113) + 20, 1]), PETALS(c=(0, 8, -8), box=(24, 14, 20), n=60)], sfx=[{"type": "pop_soft_in", "at": 6}, {"type": "pop_soft", "at": rel(116, 113) + 10, "gain": -8}])

# ================================================================ 7. the hiccup moved (lines 25-29)
S("no_hic", 117, "spring", [D(0, -2, 0, "blank", faces=[(120, "hollowShock")])], close(0, -2), vfx=[PETALS(c=(0, 8, -4), box=(16, 10, 12), n=50)], sfx=[pop(rel(120, 117))])
S("quiet", 121, "spring", [D(0, -2, 0, "nervous", talk=True, faces=[(123, "worried")])], close(0, -2, side=-1.0, dist=6.8, push=0.12), sfx=[{"type": "clock_tick", "at": 0, "dur": 2.0, "gain": -12}])
S("mountain", 125, "village", [D(1.4, 1.5, 10, "blank", talk=False, look=[0, 0.05], faces=[(129, "hollowShock")])], VCAM(push=0.08, shake=IMPACT(rel(129, 125))), vfx=[FAR(hiccups=[rel(129, 125)])],
  crowds=FOLK(5, "calm", 8), sfx=[{"type": "pop_c", "at": rel(129, 125)}, {"type": "thunder", "at": rel(129, 125), "gain": -12}])
S("moved", 130, "village", [D(0, -2, 0, "smug", faces=[(132, "dotSmile")])], close(0, -2), vfx=[FAR(hiccups=[rel(132, 130) + 6])], sfx=[{"type": "pop_b", "at": rel(132, 130) + 6}])
S("question", 133, "village", [D(0, -2, 0, "dotSmile", faces=[(135, "neutralTalk"), (136, "happyArcs")])], close(0, -2, whip=8), vfx=[FAR()], sfx=[whoosh()])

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
story = {"audio": "audio/hiccup-dragon.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
