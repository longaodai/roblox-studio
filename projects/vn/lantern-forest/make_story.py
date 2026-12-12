"""Writes story.json for 'Rừng Đèn Lồng' (Ngày kì lạ 24, Đậu Hũ Đây).
usage: python projects/vn/lantern-forest/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (149 phrases, 109 s).
New engine pieces (src/engine/vfx/realms.ts): lanternTree, lantern, shadowBeast. Cô Đom Đóm = cast "firefly"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
MOSS = {"dark": "#1a2a22", "light": "#2e4a3a", "straw": "#4a6a4a", "strawCount": 700}
NSKY = {"top": "#070a1c", "horizon": "#1a2244", "gradientHeight": 0.55, "haze": "#1a2a44", "hazeHeight": 0.05, "cloudLight": "#2a3460", "cloudDark": "#070a1c", "cloudCover": 0.15, "cloudScale": 1.3, "cloudSeed": 3}
FOREST_L = {"sky": NSKY, "post": NIGHT_POST, "fog": {"color": "#141c34", "density": 0.009},
            "lights": {"hemi": {"sky": "#7a88c0", "ground": "#24302a", "intensity": 1.5}, "key": {"color": "#c8d4ff", "intensity": 1.8, "from": [-0.3, 0.7, 0.6], "shadow": True}}}
BLACK_L = {**FOREST_L, "fog": {"color": "#05060c", "density": 0.02}, "lights": {"hemi": {"sky": "#3a3a5a", "ground": "#101018", "intensity": 0.9}, "key": {"color": "#8a8ab0", "intensity": 0.7, "from": [-0.3, 0.7, 0.6], "shadow": True}}}
INSIDE_L = {"sky": {**NSKY, "top": "#12061e", "horizon": "#2a0e3a", "haze": "#2a1040"}, "post": NIGHT_POST, "fog": {"color": "#1a0a2a", "density": 0.02},
            "lights": {"hemi": {"sky": "#8a6ac0", "ground": "#1a0a24", "intensity": 1.6}, "key": {"color": "#d8c0ff", "intensity": 1.4, "from": [0.3, 0.8, 0.5], "shadow": True}}}
SILVER_L = {**FOREST_L, "fog": {"color": "#2a3458", "density": 0.006}, "lights": {"hemi": {"sky": "#c8d4ff", "ground": "#3a4a54", "intensity": 2.0}, "key": {"color": "#e8eeff", "intensity": 2.2, "from": [-0.3, 0.7, 0.6], "shadow": True}}}
MORN_L = {**DAY, "fog": {"color": "#cfe0e8", "density": 0.006}}
def FIELD(look, ground=MOSS, sh=(0, 0, -10), ext=50): return dict(set="nightField", setParams={"houses": {"count": 0}, "ground": ground}, look="NIGHT_EMBER", lookOverrides=look, shadow={"focus": list(sh), "extent": ext})
SCENES.update({"forest": FIELD(FOREST_L), "black": FIELD(BLACK_L), "inside": FIELD(INSIDE_L, {"dark": "#14081e", "light": "#2a1438", "straw": "#3a1a4a", "strawCount": 300}),
               "silver": FIELD(SILVER_L), "morning": dict(FIELD(MORN_L, {"dark": "#3a5a3a", "light": "#5a8a4a", "straw": "#8aa85a", "strawCount": 700}), look="DAY_SUN")})

TREES = [(-9, -10), (9, -13), (-17, -24), (16, -27), (1, -32), (-28, -42), (27, -45), (-8, -54), (11, -60), (-20, 6), (22, 2)]
WARM = ["yellow", "red", "blue", "yellow", "yellow", "red"]
BEAST = (0, 0, -78); BS = 1.6; MOUTH = [BEAST[0], 20.5, BEAST[2] + 13]
def FOREST(sel=None, **kw):
    """the lantern trees; kw goes to every tree (dark0/dark1, purple0/purple1, silver0/silver1, lit, eat)"""
    return [{"type": "lanternTree", "pos": [x, 0, z], "height": 13 + (k * 7) % 6, "lanterns": 12, "colors": WARM[k % 3:] + WARM[:k % 3], "seed": 11 + k, **kw}
            for k, (x, z) in enumerate(TREES) if sel is None or k in sel]
FLIES = lambda c=(0, 5, -12), n=50, box=(30, 10, 30): {"type": "orbs", "mode": "drift", "centre": list(c), "box": list(box), "count": n, "colors": ["#e8ff8a", "#c8f060"], "size": [0.15, 0.3], "glow": 1.0, "twinkle": 0.9}
STARS = {"type": "orbs", "mode": "drift", "centre": [0, 90, -150], "box": [220, 50, 30], "count": 80, "colors": ["#ffffff", "#dfe8ff"], "size": [0.3, 0.7], "glow": 0.8, "twinkle": 0.7}
def LAMP(x, y, z, color="yellow", **kw): return {"type": "lantern", "pos": [x, y, z], "color": color, **kw}
def HLAMP(x, y, z, color="yellow", **kw): return LAMP(x, y + 0.2, z + 0.2, color, **{"size": 0.65, **kw})   # a lantern held in the hands
HAND = lambda x, z, side=0.9: (x + side, 3.1, z + 1.3)   # a lantern held in front (presentPlate) by an actor at x,z facing +z
def SHADOW(**kw): return {"type": "shadowBeast", "pos": list(BEAST), "size": BS, "seed": 4, **kw}

D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **kw)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, **kw})
FLY = lambda x, z, yaw=0, face="dotSmile", **kw: A("firefly", x, z, yaw, face, **{"lift": 1.2, "bob": 0.25, **kw})
VIL = lambda x, z, yaw=0, face="dotSmile", **kw: A("villager", x, z, yaw, face, **{"talk": False, **kw})

# ================================================================ 1. the law (lines 1-4)
S("law", 0, "forest", [D(0, 2, 180, "deadpan", talk=False, clips=[WALK()], path=[{"f": 0, "pos": [0, 4]}, {"f": 120, "pos": [0, -4]}])],
  cam([0, 9, -20], [3, 4, 14], push=0.15, rise=6), vfx=FOREST() + [STARS, FLIES()], sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "bell_pop", "at": 8}])
S("on_trees", 3, "forest", [], cam([-9, 10, -10], [-3, 9, 1], push=0.15), vfx=FOREST([0, 1, 2]) + [FLIES((-9, 9, -10), 30, (10, 6, 10))], sfx=[{"type": "bell_pop", "at": rel(3, 3)}])
S("pick", 5, "forest", [VIL(-7.4, -7.6, 200, "bigHappy", clips=[("reachForward", 7)], faces=[(8, "laugh")])], cam([-7.6, 5.0, -8.6], [-0.6, 5.6, -10.4], push=0.12),
  vfx=FOREST([0, 1, 2, 3]) + [LAMP(-8, 6.6, -9.6, "off", path=[{"f": 0, "pos": [-8, 6.6, -9.6]}, {"f": rel(8, 5), "pos": [-8, 6.6, -9.6]}, {"f": rel(8, 5) + 18, "pos": [-7.4, 3.4, -6.6]}],
                                           colorTo="yellow", c0=rel(10, 5), c1=rel(10, 5) + 15)], sfx=[pop(rel(8, 5)), {"type": "bell_pop", "at": rel(10, 5)}])
VX, VZ = 2, 0
S("colours", 12, "forest", [VIL(VX, VZ, 0, "bigHappy", clips=[HELD("presentPlate")], faces=[(13, "angryTalk"), (14, "worried")])], close(VX, VZ, side=1.0, dist=8.4),
  vfx=FOREST([0, 1, 3]) + [HLAMP(*HAND(VX, VZ, 0.0), "yellow", colorTo="red", c0=rel(13, 12) - 4, c1=rel(13, 12) + 4),
                           HLAMP(*HAND(VX, VZ, 0.0), "yellow", glow=0)],
  sfx=[pop(0), pop(rel(13, 12)), pop(rel(14, 12))])
shots[-1]["vfx"][-2]["colorTo"] = "red"
# the blue part: a second lantern effect takes over (red -> blue) from the "buồn" phrase
shots[-1]["vfx"][-2].update(path=[{"f": 0, "pos": list(HAND(VX, VZ, 0.0))}, {"f": rel(14, 12) - 1, "pos": list(HAND(VX, VZ, 0.0))}, {"f": rel(14, 12), "pos": [VX, -40, VZ]}])
shots[-1]["vfx"][-1].update(color="red", colorTo="blue", c0=rel(14, 12), c1=rel(14, 12) + 8, glow=1, path=[{"f": 0, "pos": [VX, -40, VZ]}, {"f": rel(14, 12) - 1, "pos": [VX, -40, VZ]}, {"f": rel(14, 12), "pos": list(HAND(VX, VZ, 0.0))}])
S("bin_red", 16, "forest", [BIN(-4, 6, 90, "smug", clips=[RUN()], path=[{"f": 0, "pos": [-8, 6]}, {"f": 150, "pos": [8, 6]}], faces=[(19, "laugh")])],
  track([-8, 3.6, 6], [-8, 5, 16], [16, 0, 0]), vfx=FOREST([0, 1, 9, 10]) + [LAMP(-7, 3.2, 7.2, "red", glow=1.4, path=[{"f": 0, "pos": [-7, 3.2, 7.2]}, {"f": 150, "pos": [9, 3.2, 7.2]}])],
  sfx=[whoosh(0), pop(rel(19, 16))])
S("name", 22, "forest", [D(0, 0, 0, "neutralTalk", clips=[HELD("presentPlate")], faces=[(24, "deadpan")])], close(0, 0, side=1.2), vfx=FOREST([0, 1]) + [HLAMP(*HAND(0, 0, 0.0), "off", glow=0.1)],
  sfx=[pop(0)])
S("not_lit", 25, "forest", [D(0, 0, 0, "deadpan", talk=False, clips=[HELD("presentPlate")], look=[0, 0.2])], cam([0.0, 3.6, 1.3], [0.6, 4.6, 6.2], push=0.08),
  vfx=FOREST([0, 1]) + [HLAMP(*HAND(0, 0, 0.0), "off", glow=0.08)], sfx=[{"type": "click", "at": 0}, {"type": "click", "at": rel(26, 25)}, {"type": "click", "at": rel(27, 25)}])
S("firefly", 28, "forest", [FLY(-1.6, -1, 25, "dotSmile", talk=True, faces=[(32, "smug")]), D(2, 0.4, -40, "deadpan", talk=False, clips=[HELD("presentPlate")])],
  cam([0.2, 4.8, -0.4], [1.0, 5.6, 9.4], push=0.12), vfx=FOREST([0, 1, 3]) + [FLIES((-1.6, 4, -1), 40, (6, 4, 6)), HLAMP(*HAND(2, 0.4, -0.6), "off", glow=0.08)],
  sfx=[{"type": "bell_pop", "at": 0}, pop(rel(32, 28))])

# ================================================================ 2. the Moonless Night and the Hungry Shadow (lines 7-13)
S("moonless", 35, "forest", [], cam([0, 18, -40], [6, 3, 16], push=0.12, rise=2), vfx=FOREST() + [STARS], sfx=[{"type": "whoosh_air", "at": 0, "gain": -6}, {"type": "clock_tick", "at": 10, "dur": 1.2, "gain": -14}])
S("rises", 39, "forest", [VIL(-3, 6, 180, "hollowShock", look=[0, 0.3]), D(3, 7, 180, "deadpan", talk=False, look=[0, 0.3])],
  cam([0, 16, -50], [2, 4.6, 20], push=0.1, shake=TREMBLE(10, 60)), vfx=FOREST() + [SHADOW(rise0=0, rise1=rel(41, 39) + 20, open=0.2)], sound="hit",
  sfx=[{"type": "riser_fear", "at": 0}, {"type": "thunder", "at": rel(41, 39), "gain": -8}])
S("eats_light", 43, "forest", [], cam([0, 22, -66], [6, 17, -30], push=0.12), vfx=FOREST([4, 7, 8]) + [SHADOW(open0=0, open1=20)], sfx=[{"type": "riser", "at": 0, "gain": -8}])
SW = rel(49, 45) + 20
S("swallow", 45, "forest", [], cam([2, 14, -48], [24, 10, 4], push=0.1),
  vfx=FOREST([0, 2, 3, 5, 6, 7, 9, 10]) + FOREST([1, 4], dark0=rel(45, 45), dark1=rel(47, 45) + 30, eat=MOUTH) + FOREST([8], dark0=rel(48, 45), dark1=SW, eat=MOUTH) + [SHADOW(open=0.8)],
  sfx=[{"type": "whoosh_short", "at": rel(46, 45)}, {"type": "whoosh_air", "at": rel(47, 45)}, {"type": "riser", "at": rel(48, 45), "gain": -6}])
PX, PZ = 0, 0
S("fear_purple", 50, "forest", [VIL(PX, PZ, 0, "hollowShock", clips=[HELD("presentPlate")], faces=[(52, "scream")]), ],
  close(PX, PZ, side=-1.2, dist=8.6, shake=TREMBLE(0, 30)), vfx=FOREST([0, 1]) + [HLAMP(*HAND(PX, PZ, 0.0), "yellow", colorTo="purple", c0=rel(52, 50), c1=rel(54, 50), glowFrom=1, glowTo=0.35, g0=rel(53, 50), g1=rel(54, 50) + 10)],
  crowds=[crowd([-14, -24, 14, -8], 14, "water", 0, 0, 3, mood="panic", walk=0.8, run=True, bothWays=True)],
  sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -10}])
S("grows", 55, "forest", [], cam([0, 22, -70], [-20, 8, 6], push=0.1), vfx=FOREST(purple0=0, purple1=20, lit=0.8) + [SHADOW(open=0.4, grow0=rel(57, 55), grow1=rel(58, 55) + 20, growTo=1.35)],
  sfx=[{"type": "riser_fear", "at": rel(57, 55), "gain": -6}, {"type": "crowd_panic", "at": rel(58, 55), "dur": 1.0, "gain": -12}])
BX, BZ = 0, 0
S("bin_scare", 59, "forest", [BIN(BX, BZ, 180, "angryFrown", clips=[HELD("presentPlate"), ("armsUp", 61)], faces=[(62, "hollowShock")])],
  cam([-1.0, 6.5, -14], [3.8, 4.6, 14], push=0.08, shake=IMPACT(rel(62, 59))),
  vfx=FOREST([0, 1], purple0=0, purple1=1, lit=0.6) + [SHADOW(open=0.9, growTo=1.35, grow0=-2, grow1=-1, burp=[rel(63, 59)]),
                                                         LAMP(0, 3.1, -1.3, "red", glow=1.5, path=[{"f": 0, "pos": [0, 3.1, -1.3]}, {"f": rel(61, 59), "pos": [0, 5.6, -1.0]}, {"f": rel(62, 59), "pos": [0, 5.6, -1.0]}, {"f": rel(62, 59) + 14, "pos": MOUTH}])],
  sfx=[{"type": "whoosh_short", "at": rel(62, 59)}, {"type": "pop_b", "at": rel(63, 59)}])
S("ink", 64, "black", [], cam([0, 10, -30], [10, 8, 20], push=0.1), vfx=FOREST(dark0=0, dark1=rel(66, 64) + 10, eat=MOUTH, purple0=0, purple1=1) + [SHADOW(open=0.5, growTo=1.35, grow0=-2, grow1=-1)],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "hiss", "at": 10, "gain": -16}])

# ================================================================ 3. the silver lantern (lines 14-17)
S("notice", 67, "black", [D(0, 0, 0, "blank", talk=False, clips=[HELD("presentPlate")], look=[0, 0.25], faces=[(69, "hollowShock")])], close(0, 0, side=1.2),
  vfx=[HLAMP(*HAND(0, 0, 0.0), "silver", glowFrom=0.05, glowTo=0.6, g0=rel(70, 67), g1=rel(72, 67) + 10)], sfx=[{"type": "bell_pop", "at": rel(71, 67)}])
S("silver", 73, "black", [D(0, 0, 0, "deadpan", talk=False, clips=[HELD("presentPlate")], look=[0, 0.2])], cam([0.0, 3.4, 1.3], [0.8, 4.4, 6.4], push=0.1),
  vfx=[HLAMP(*HAND(0, 0, 0.0), "silver", glow=0.7), FLIES((0, 3, 1), 12, (4, 3, 4))], sfx=[{"type": "riser", "at": 0, "gain": -12}])
S("whisper", 80, "black", [FLY(-1.6, -0.6, 30, "worried", talk=True, faces=[(83, "dotSmile")], lift=0.6), D(1.6, 0.4, -30, "deadpan", talk=False, clips=[HELD("presentPlate")])],
  cam([0, 4.6, 0], [0.6, 5.4, 9.2], push=0.12), vfx=[HLAMP(*HAND(1.6, 0.4, -0.5), "silver", glow=0.6), FLIES((-1.6, 4, -0.6), 14, (3, 3, 3))], sfx=[pop(rel(84, 80))])

# ================================================================ 4. inside the Shadow (lines 17-21)
S("walk_in", 87, "black", [D(0, 0, 180, "deadpan", talk=False, clips=[WALK()], path=[{"f": 0, "pos": [0, 6]}, {"f": 160, "pos": [0, -14]}])],
  track([0, 9, -10], [3, 4, 16], [0, 0, -12]), vfx=[SHADOW(open=1.0, growTo=1.35, grow0=-2, grow1=-1), LAMP(0.9, 3.1, 4.6, "silver", glow=0.6, path=[{"f": 0, "pos": [0.9, 3.1, 4.6]}, {"f": 160, "pos": [0.9, 3.1, -15.4]}])],
  sound="hit", sfx=[{"type": "riser_fear", "at": 0, "gain": -6}])
FLOAT = [LAMP(-6 + (k % 5) * 3, 2.5 + (k * 7 % 9), -6 - (k // 5) * 5, ["yellow", "red", "blue", "purple"][k % 4], glow=0.6 + 0.1 * (k % 3), bob=0.6, seed=k,
              path=[{"f": 0, "pos": [-6 + (k % 5) * 3, 2.5 + (k * 7 % 9), -6 - (k // 5) * 5]}, {"f": 400, "pos": [-6 + (k % 5) * 3 + (2 if k % 2 else -2), 3 + (k * 7 % 9), -6 - (k // 5) * 5]}]) for k in range(20)]
S("inside", 91, "inside", [D(0, 2, 180, "blank", talk=False, look=[0, 0.3], faces=[(93, "hollowShock")]), ], cam([0, 6, -8], [2, 3.6, 12], push=0.12),
  vfx=FLOAT + [LAMP(0.9, 3.1, 3.3, "silver", glow=0.6), {"type": "orbs", "mode": "drift", "centre": [0, 6, -10], "box": [26, 10, 24], "count": 50, "colors": ["#ffcf4a", "#ff4a3a", "#7ad0ff"], "size": [0.2, 0.4], "glow": 0.8}],
  sfx=[{"type": "whoosh_air", "at": 0, "gain": -6}, {"type": "bell_pop", "at": rel(96, 91), "gain": -6}])
OLD = (0, 3.4, -4)
S("crying", 98, "inside", [], cam([OLD[0], OLD[1] + 0.3, OLD[2]], [OLD[0] + 0.8, OLD[1] + 1.2, OLD[2] + 5.4], push=0.1),
  vfx=FLOAT[:8] + [LAMP(*OLD, "#8a6a4a", glow=0.25, size=1.3, face=True, tears=True, bob=0.1)], sfx=[{"type": "drip", "at": rel(101, 98)}, {"type": "drip", "at": rel(102, 98)}])
LONE = (0, 0, -6)
S("never_picked", 103, "inside", [], cam([0, 7, -6], [4, 6, 9], push=0.15),
  vfx=[{"type": "lanternTree", "pos": list(LONE), "height": 12, "lanterns": 1, "colors": ["#8a6a4a"], "lit": 0.3, "leaves": "#2a1a34", "seed": 3},
       {"type": "orbs", "mode": "drift", "centre": [0, 8, -10], "box": [30, 12, 20], "count": 30, "colors": ["#c8b8e8"], "size": [0.2, 0.3], "glow": 0.4, "twinkle": 0.8}],
  sfx=[{"type": "clock_tick", "at": 0, "dur": "shot", "gain": -12}])
S("it_was", 110, "black", [], cam([0, 21, -64], [6, 14, -22], push=0.1), vfx=[SHADOW(open=0.1, growTo=1.35, grow0=-2, grow1=-1)], sfx=[{"type": "riser", "at": 0, "gain": -14}])

# ================================================================ 5. picked (lines 22-24)
S("pick_down", 115, "inside", [D(0.6, -1.4, 180, "dotSmile", talk=False, clips=[("reachForward", 115), HELD("presentPlate")])], cam([0, 4, -3], [-2.6, 5.6, -11], push=0.1),
  vfx=FLOAT[:6] + [LAMP(*OLD, "#8a6a4a", glow=0.3, size=1.0, face=True, path=[{"f": 0, "pos": list(OLD)}, {"f": 30, "pos": [0.0, 3.1, -2.8]}]), LAMP(1.6, 3.1, -2.8, "silver", glow=0.6)],
  sfx=[pop(10), {"type": "pop_soft_in", "at": 30}])
S("burst", 118, "inside", [D(0.6, -1.4, 180, "hollowShock", talk=False, clips=[HELD("presentPlate")], faces=[(120, "bigHappy")])], cam([0.6, 3.6, -2.8], [-1.6, 4.6, -9], push=0.12, shake=IMPACT(rel(120, 118))),
  vfx=FLOAT[:6] + [LAMP(0.0, 3.1, -2.8, "#8a6a4a", colorTo="#fff0c8", c0=rel(120, 118), c1=rel(120, 118) + 6, glowFrom=0.3, glowTo=2.4, g0=rel(120, 118), g1=rel(120, 118) + 6, face=True, wobble=[rel(119, 118)]),
                   LAMP(1.6, 3.1, -2.8, "silver", glow=0.6)],
  sound="hit", sfx=[{"type": "riser_burst", "at": rel(120, 118) - 6}])
S("shatter", 121, "black", [], cam([0, 18, -70], [8, 8, -10], push=0.1), vfx=[SHADOW(open=0.4, growTo=1.35, grow0=-2, grow1=-1, shatter=4)],
  sfx=[{"type": "whoosh_air", "at": 4}, {"type": "bell_pop", "at": 10}, {"type": "bell_pop", "at": 24, "gain": -5}])
S("return", 124, "silver", [], cam([0, 12, -30], [14, 8, 12], push=0.12),
  vfx=FOREST(silver0=rel(127, 124), silver1=rel(129, 124)) + [{"type": "orbs", "mode": "rise", "fall": True, "centre": [0, 18, -30], "box": [60, 30, 50], "count": 70, "colors": ["#ffcf4a", "#ff4a3a", "#7ad0ff", "#e8f0ff"], "size": [0.4, 0.7], "glow": 1.0}],
  sfx=[{"type": "bell_pop", "at": 0}, {"type": "bell_pop", "at": rel(127, 124)}, {"type": "riser", "at": rel(127, 124), "gain": -8}])
S("silver_forest", 127, "silver", [D(0, 4, 180, "bigHappy", talk=False, clips=[HELD("presentPlate")]), VIL(-4, 2, 160, "laugh", clips=[("armsUp", 128)]), BIN(4, 3, 200, "laugh", clips=[("armsUp", 128)])],
  cam([0, 10, -24], [2, 6, 18], push=0.12, rise=3), vfx=FOREST(silver0=-2, silver1=-1) + [STARS, FLIES((0, 6, -10), 60, (40, 10, 30))],
  crowds=[crowd([-16, -20, 16, -6], 12, "water", 0, 0.6, 5, mood="cheer")], sfx=[{"type": "crowd_cheer", "at": 6, "dur": "shot", "gain": -10}])

# ================================================================ 6. two lanterns, the new moon (lines 25-27)
S("two_lanterns", 130, "morning", [D(0, 2, 20, "happyArcs", talk=False, clips=[WALK()], path=[{"f": 0, "pos": [-3, 4]}, {"f": 120, "pos": [3, 0]}])],
  track([-3, 4.4, 4], [-6, 5.4, 15], [6, 0, -4]), vfx=FOREST([0, 1, 9, 10], lit=0.3) + [LAMP(-2.1, 3.1, 5.3, "silver", glow=0.5, path=[{"f": 0, "pos": [-2.1, 3.1, 5.3]}, {"f": 120, "pos": [3.9, 3.1, 1.3]}]),
                                                                                      LAMP(-3.9, 3.1, 5.3, "#fff0c8", glow=0.5, face=True, size=0.8, path=[{"f": 0, "pos": [-3.9, 3.1, 5.3]}, {"f": 120, "pos": [2.1, 3.1, 1.3]}])],
  sfx=[{"type": "bell_pop", "at": 6}])
S("new_moon", 133, "forest", [D(0, 4, 180, "dotSmile", talk=False, look=[0, 0.4])], cam([0, 26, -50], [3, 3.8, 14], push=0.08, rise=2),
  vfx=FOREST(silver0=-2, silver1=-1, lit=0.7) + [STARS, LAMP(0, 6, -10, "#fff0c8", face=True, size=1.0, glow=1.2, path=[{"f": 0, "pos": [0, 6, -10]}, {"f": rel(136, 133) + 10, "pos": [0, 40, -60]}]),
                                                LAMP(0, 40, -60, "#fff6d8", size=7, glow=0.0, glowFrom=0, glowTo=1.6, g0=rel(137, 133), g1=rel(137, 133) + 20, bob=0.4)],
  sfx=[{"type": "whoosh_air", "at": 4}, {"type": "riser", "at": rel(136, 133), "gain": -8}, {"type": "bell_pop", "at": rel(137, 133)}])
S("pocket", 139, "morning", [D(0, 0, 0, "happyArcs", talk=False, look=[0, 0.3])], close(0, 0, side=1.4), vfx=[LAMP(-0.55, 4.0, 0.62, "#fff0c8", size=0.35, glow=0.4, face=True, bob=0.03)],
  sfx=[{"type": "pop_soft", "at": rel(140, 139)}])
S("question", 143, "silver", [D(0, 0, 0, "dotSmile", clips=[HELD("presentPlate")], faces=[(145, "neutralTalk"), (148, "happyArcs")])], close(0, 0, side=1.2, whip=8),
  vfx=FOREST([0, 1, 3], silver0=-2, silver1=-1) + [HLAMP(*HAND(0, 0, -0.5), "silver", glow=0.6), HLAMP(*HAND(0, 0, 0.5), "#fff0c8", glow=0.7, face=True, size=0.8)], sfx=[whoosh()])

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
story = {"audio": "audio/lantern-forest.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
