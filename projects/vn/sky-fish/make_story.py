"""Writes story.json for 'Cá bơi trên trời' (Ngày kì lạ 17, Đậu Hũ Đây).
usage: python projects/vn/sky-fish/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (147 phrases, 107 s).
New engine pieces: vfx skyFish / whale (src/engine/vfx/wonder.ts), actor prop "rod", accessory "beard"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
DARK = {"sky": {**BLUE_SKY, "top": "#1c2440", "horizon": "#4a5a7a", "haze": "#5a6a86", "cloudLight": "#8a96b0", "cloudDark": "#2a3048", "cloudCover": 0.55},
        "fog": {"color": "#3a4660", "density": 0.006},
        "lights": {"hemi": {"sky": "#6a7aa0", "ground": "#2a2a34", "intensity": 0.9}, "key": {"color": "#a8b8e0", "intensity": 1.1, "from": [0.4, 0.7, 0.5], "shadow": True}},
        "post": {**DAY["post"], "bloom": {"strength": 0.45, "radius": 0.7, "threshold": 0.8}}}
BRIGHT = {**DAY, "sky": {**BLUE_SKY, "top": "#3f7fe0", "cloudCover": 0.25},
          "lights": {"hemi": {"sky": "#e8f0ff", "ground": "#a09a8c", "intensity": 1.1}, "key": {"color": "#fff4d8", "intensity": 3.8, "from": [0.55, 0.62, 0.6], "shadow": True}},
          "post": {**DAY["post"], "bloom": {"strength": 0.5, "radius": 0.7, "threshold": 0.82}}}
SUNRISE = {**DUSK, "sky": {**DUSK["sky"], "top": "#6a86c8", "horizon": "#ffc89a", "haze": "#ffd8b0"},
           "lights": {"hemi": {"sky": "#e8c8b0", "ground": "#6a4a40", "intensity": 1.1}, "key": {"color": "#ffd2a0", "intensity": 2.6, "from": [0.6, 0.35, 0.6], "shadow": True}}}
AIR = {"fog": {"color": "#cfdcf2", "density": 0.0007}}
SCENES.update({
    "roof":   dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [0, 6, -4], "extent": 40}),
    "street": dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [0, 0, -8], "extent": 44}),
    "dark":   dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.4}}, look="DAY_SUN", lookOverrides=DARK, shadow={"focus": [0, 6, -4], "extent": 40}),
    "bright": dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=BRIGHT, shadow={"focus": [0, 6, -4], "extent": 40}),
    "dawn":   dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.3}}, look="DUSK_MAGENTA", lookOverrides=SUNRISE, shadow={"focus": [0, 6, -4], "extent": 40}),
    "sky":    dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={**DAY, **AIR}, shadow={"focus": [0, 30, -20], "extent": 90}),
    "skydark": dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={**DARK, "fog": {"color": "#3a4660", "density": 0.002}}, shadow={"focus": [0, 30, -20], "extent": 90}),
    "skybright": dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={**BRIGHT, **AIR}, shadow={"focus": [0, 30, -20], "extent": 90}),
})
RY = 6.0   # roof height (feet of anyone on the roofs)
def ROOF(x, z, w=12, d=9, y=RY, col="#b04a36"):
    return [dict(shape="box", pos=[x, y - 0.35, z], size=[w, 0.7, d], color=col), dict(shape="box", pos=[x, y - 0.05, z], size=[w - 0.6, 0.12, d - 0.6], color="#c8624a"),
            dict(shape="box", pos=[x, y / 2 - 0.4, z], size=[w - 1.2, y - 0.8, d - 1.2], color="#d8c8a8"),
            dict(shape="box", pos=[x - w / 2 + 1.4, y + 0.9, z - d / 2 + 1.2], size=[1.0, 1.8, 1.0], color="#7a5a48")]   # chimney
ROOFS = ROOF(0, -2) + ROOF(-15, -14, 11, 8, 7.5, "#4a6aa8") + ROOF(14, -20, 12, 9, 8.5, "#3a8a6a") + ROOF(-6, -34, 13, 9, 6.5, "#b06a2a")
DRESS.update({"roof": ROOFS, "dark": ROOFS, "bright": ROOFS, "dawn": ROOFS, "street": STREET_DRESS})
def BUCKET(x, z, y=RY, full=True):
    it = [dict(shape="cyl", pos=[x, y + 0.55, z], size=[0.6, 1.1], color="#8a8e96")]
    if full: it += [dict(shape="box", pos=[x + 0.15 * k - 0.15, y + 1.2 + 0.12 * k, z], size=[0.3, 0.45, 0.8], color=["#ff8a3c", "#4ac8ff", "#ffd24a"][k], rotZ=20 * k - 20) for k in range(3)]
    return it
SCALE = [dict(shape="box", pos=[0, 0, 0], size=[0.7, 0.9, 0.1], color="#9ff2ff", rotZ=45, glow=2.2)]
def AT(items, x, y, z): return [{**i, "pos": [i["pos"][0] + x, i["pos"][1] + y, i["pos"][2] + z]} for i in items]

# ---------------------------------------------------------------- creatures
FISHC = ["#ff6a3c", "#ffd24a", "#4ac8ff", "#ff5a8a", "#7aff9a", "#b08aff", "#ff9a5a"]
def FISH(mode="school", centre=(0, 13, -6), **kw): return {"type": "skyFish", "mode": mode, "centre": list(centre), "colors": FISHC, **kw}
def WHALE(pos=(0, 40, -90), yaw=80, size=3, **kw): return {"type": "whale", **({"pos": list(pos)} if pos else {}), "yaw": yaw, "size": size, "glow": 0.18, **kw}
TANGLE = [[-14, 0, -6], [-8, RY, -2], [0, RY, -2], [6, 0, -8], [12, 8.5, -20], [-15, 7.5, -14], [-4, 0, -12], [16, 0, -4], [-20, 0, -24], [20, 0, -30]]
def CLOUDS_FALL(n=5, y=RY + 1.5): return [{"type": "steam", "pos": [-14 + k * 7, y, -16 - (k % 2) * 8], "count": 8, "spread": 3, "rise": 1.2, "size": 5, "color": "#e8ecf4", "opacity": 0.55} for k in range(n)]

# ---------------------------------------------------------------- people
D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **{"y": RY, **kw})
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"y": RY, "talk": False, **kw})
CM = lambda x, z, yaw=0, face="dotSmile", **kw: A("caumay", x, z, yaw, face, **{"y": RY, "talk": False, **kw})
def STREETCROWD(seed=1, mood="calm", up=False, n=18, area=(-12, -40, 12, -12), cheer=0.0, **kw):
    return [crowd(list(area), n, "water", 0, cheer, seed, mood=mood, variety=24, **({"walk": 0.3, "walkDir": 0, "bothWays": True} if not up else {}), **kw)]
RC = lambda tx, tz, ty=RY + 4.4, **kw: cam([tx, ty, tz], [tx + 2.6, ty + 0.8, tz + 11], **kw)        # medium shot on a roof
RCLOSE = lambda tx, tz, ty=RY + 4.7, side=1.5, **kw: cam([tx, ty, tz], [tx + side, ty + 0.3, tz + 7.6], **kw)
RISE = lambda f=0: {"type": "riser", "at": f, "gain": -8}

# ================================================================ 1. the law (lines 1-3)
S("law", 0, "roof", [D(0, -2, 10, "happyArcs", prop="rod", look=[0, -0.05], talk=False)], cam([0, 13, -6], [2.5, 8.2, 9], push=0.15, rise=1.5),
  vfx=[FISH("school", (0, 15, -8), count=34, radius=[10, 7], height=8)], sound="hit", sfx=[RISE(0), pop(10)])
S("sky_full", 3, "sky", [], cam([0, 34, -40], [6, 30, 10], push=0.2), vfx=[FISH("stream", (0, 34, -30), count=60, yaw=95, box=[70, 18, 40], size=[1.2, 2.4])], sfx=[whoosh(), pop(8)])
S("roofs", 4, "roof", [D(0, -2, 15, "dotSmile", prop="rod", talk=False), BIN(-15, -14, 20, "bigHappy", y=7.5, prop="rod"), CM(14, -20, -20, "happyArcs", y=8.5, prop="rod")],
  cam([0, 9, -14], [10, 15, 16], push=0.15), vfx=[FISH("school", (0, 18, -14), count=40, radius=[16, 10], height=6)], crowds=STREETCROWD(1, n=14, area=(-10, -44, 10, -26)), sfx=[pop(4)])
S("cast", 7, "roof", [D(0, -2, 0, "bigHappy", prop="rod", clips=[("castForward", 7)], talk=False)], RC(0, -2, push=0.18),
  vfx=[FISH("school", (0, 15, -8), count=24, radius=[8, 6], height=6)], sfx=[whoosh(), {"type": "click", "at": 10}])
S("red", 9, "sky", [], cam([0, 30, -20], [3, 31, -6], push=0.2), vfx=[FISH("stream", (0, 30, -22), count=14, colors=["#ff4a2a", "#ff7a3a"], yaw=100, box=[34, 6, 10], size=[1.4, 2.0])], sfx=[pop()])
S("blue", 10, "sky", [], cam([0, 32, -22], [-3, 32, -8], push=0.2), vfx=[FISH("stream", (0, 32, -22), count=14, colors=["#4ac8ff", "#8adcff", "#2a8ae8"], yaw=-80, box=[34, 6, 10], size=[1.2, 1.8])], sfx=[pop()])
S("sunfish", 11, "sky", [], cam([0, 32, -24], [2, 31, -6], push=0.25), vfx=[FISH("school", (0, 32, -24), count=1, colors=["#ffc82a"], size=[7, 7], radius=[2, 1], height=0, glow=0.2, speed=0.05),
  FISH("stream", (0, 30, -30), count=10, yaw=90, box=[40, 10, 12])], sfx=[{"type": "bell_pop", "at": rel(12, 11)}])

# ================================================================ 2. Đậu Hũ and his hookless line (lines 4-7)
S("name", 13, "roof", [D(0, -2, 10, "neutralTalk", prop="rod", faces=[(14, "smug")])], RCLOSE(0, -2), vfx=[FISH("school", (0, 15, -10), count=16, radius=[9, 6], height=5)], sfx=[pop()])
S("nothing", 15, "roof", [D(0, -2, 20, "deadpan", prop="rod", faces=[(17, "blank")], talk=False), BIN(-4.2, -3.2, 30, "laugh", prop="rod")],
  RC(-1.6, -2.6, push=0.18), vfx=[props(*BUCKET(-5.8, -1.8)), FISH("school", (0, 15, -8), count=18)], sfx=[pop(rel(17, 15))])
S("no_hook", 18, "roof", [D(0, -2, 0, "deadpan", prop="rod", look=[0, -0.05], talk=False)], cam([0.6, 12, -2.8], [1.4, 6.5, 5.2], push=0.12),
  vfx=[FISH("school", (0, 17, -6), count=10, radius=[5, 4], height=3)], sfx=[{"type": "click", "at": rel(20, 18)}])
S("greet", 21, "roof", [D(0, -2, 0, "dotSmile", prop="rod", faces=[(23, "bigHappy")], look=[0, -0.04], talk=[21, 21])], RC(0, -2, ty=RY + 5.2, push=0.15),
  vfx=[FISH("gather", (0, 14, -8), to=[0, RY + 6.5, -2], box=[24, 8, 14], f0=8, f1=rel(24, 21) + 6, count=12, size=[0.8, 1.2])], sfx=[pop(8), pop(18), pop(28), {"type": "bell_pop", "at": rel(24, 21)}])
S("bin_buckets", 25, "roof", [BIN(-15, -14, 15, "smug", y=7.5, prop="rod", faces=[(26, "bigHappy")])], RC(-15, -14, ty=7.5 + 4.4, push=0.18),
  vfx=[props(*BUCKET(-17, -12.6, 7.5), *BUCKET(-17.9, -13.8, 7.5), *BUCKET(-12.8, -12.8, 7.5))], sfx=[{"type": "money", "at": rel(26, 25), "gain": -6}])
S("wind_fisher", 27, "roof", [BIN(-15, -14, 25, "laugh", y=7.5, prop="rod", talk=[27, 29], faces=[(28, "smug")])], RCLOSE(-15, -14, ty=7.5 + 4.7, side=-1.4),
  vfx=[props(*BUCKET(-17, -12.6, 7.5))], sfx=[pop(rel(29, 27))])

# ================================================================ 3. Cloud Fisher and the legend (lines 8-11)
S("caumay", 30, "roof", [CM(14, -20, -10, "dotSmile", y=8.5, prop="rod", faces=[(32, "happyArcs")])], RC(14, -20, ty=8.5 + 4.4, push=0.18),
  vfx=[FISH("school", (14, 22, -24), count=12, radius=[6, 4], height=4)], sfx=[{"type": "transition", "at": 0, "gain": -6}])
S("legend", 33, "roof", [CM(14, -20, -10, "neutralTalk", y=8.5, talk=[33, 35], clips=[("pointUp", 34)]), D(10.8, -19, 30, "blank", y=8.5, look=[0.02, -0.04], talk=False)],
  cam([12.6, 8.5 + 4.4, -19.6], [11.2, 8.5 + 5.6, -8.0], push=0.15), sfx=[RISE(rel(34, 33))])
S("legend_whale", 36, "skybright", [], cam([0, 52, -110], [30, 40, -20], push=0.15, rise=4),
  vfx=[WHALE((0, 55, -120), 70, 3.4, glow=0.35), FISH("school", (0, 48, -120), count=30, radius=[40, 22], height=14, size=[1.6, 2.6])], sound="hit", sfx=[{"type": "riser_burst", "at": 0, "gain": -8}])
S("fall_warn", 39, "roof", [CM(14, -20, -10, "worried", y=8.5, talk=[39, 41])], RCLOSE(14, -20, ty=8.5 + 4.7, side=1.3),
  vfx=[FISH("fall", (14, 22, -26), t0=rel(40, 39), ground=8.5, count=14, yaw=90, box=[24, 6, 8])], sfx=[{"type": "whoosh_short", "at": rel(41, 39)}])
S("fairy_tale", 42, "roof", [D(0, -2, -10, "deadpan", prop="rod", faces=[(44, "smug")])], RCLOSE(0, -2, side=-1.4), vfx=[FISH("school", (0, 15, -10), count=12)])

# ================================================================ 4. the whale comes (lines 12-16)
S("dark", 45, "dark", [D(0, -2, 0, "blank", prop="rod", faces=[(47, "hollowShock")], look=[0, -0.06], talk=False), BIN(-4.2, -3.4, 20, "blank", prop="rod", faces=[(48, "hollowShock")], look=[0, -0.06])],
  RC(-1.6, -2.6, push=0.15), sound="hit", sfx=[{"type": "riser_fear", "at": rel(47, 45), "gain": -6}])
S("shadow", 49, "dark", [], cam([0, 40, -40], [4, 3, 18], push=0.05, fov=55), vfx=[WHALE(None, 90, 4, **{"from": [-140, 44, -40], "to": [80, 44, -40], "f0": 0, "f1": rel(54, 49)})],
  crowds=STREETCROWD(2, "worried", up=True, n=16, area=(-10, -30, 10, -8)), sfx=[{"type": "riser_fear", "at": 0, "gain": -10}, {"type": "crowd_panic", "at": rel(52, 49), "dur": "shot", "gain": -16}])
S("real", 54, "dark", [D(0, -2, -10, "hollowShock", prop="rod", faces=[(55, "bigHappy")], look=[0, -0.07], talk=False)], RCLOSE(0, -2, ty=RY + 4.9, side=1.2),
  vfx=[WHALE((10, 26, -40), 70, 3, glow=0.3)], sfx=[{"type": "bell_pop", "at": rel(55, 54)}])
S("shout", 56, "dark", [BIN(-4, -3, 10, "angryTalk", prop="rod", clips=[("castForward", 60)], talk=[57, 59], faces=[(60, "grittedAngry")]), CM(4, -4, -20, "hollowShock", prop="rod")],
  RC(0, -3.4, push=0.18), vfx=[WHALE((0, 40, -70), 80, 3.4, glow=0.3)], crowds=STREETCROWD(3, "angry", up=True, n=14, area=(-10, -40, 10, -16), cheer=0.5),
  sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -10}, whoosh(rel(60, 56))])
S("tangle", 61, "dark", [], cam([0, 30, -56], [34, 16, 24], push=0.12), vfx=[WHALE((0, 38, -60), 80, 2.2, lines=TANGLE, roll=-8, beat=1.2), props(*ROOFS)],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "whoosh_quick", "at": 8}, {"type": "whoosh_short", "at": 16}])
S("bin_pull", 64, "dark", [BIN(-4, -3, 0, "grittedAngry", prop="rod", clips=[HELD("castUpBoth")], look=[0, -0.06])], RCLOSE(-4, -3, side=1.2, shake=TREMBLE(0, 30)), vfx=[WHALE((0, 36, -60), 80, 3.2, lines=[[-4.2, RY + 9, -3]])])

# ================================================================ 5. the sky falls (lines 17-21)
S("cry", 65, "skydark", [], cam([0, 40, -70], [-34, 34, 6], push=0.12), vfx=[WHALE((0, 40, -70), 60, 2.2, lines=[[-30, 0, -40], [10, 0, -30], [30, 0, -60], [-10, 0, -20]], sing=4, spots="#6a7aa0", tilt=8, beat=1.4)],
  sfx=[{"type": "riser_fear", "at": 0, "gain": -2}])
S("falling", 68, "dark", [D(0, -2, 0, "hollowShock", prop="rod", look=[0, -0.07], talk=False)], cam([0, RY + 6, -4], [1.6, RY + 5.6, 9], push=0.18, shake=TREMBLE(0, 40)),
  vfx=[FISH("fall", (0, 22, -10), t0=2, ground=RY, count=40, box=[30, 10, 20], yaw=90)], sfx=[{"type": "whoosh_air", "at": 4}, {"type": "thunder", "at": 2, "gain": -8}])
S("fish_rain", 70, "dark", [BIN(-4, -3, 20, "scream", prop="rod", clips=[("armsUp", 70)]), CM(4, -4, -20, "hollowShock", prop="rod")], RC(0, -3.4, push=0.15, shake=TREMBLE(0, 50)),
  vfx=[FISH("fall", (0, 24, -6), t0=0, ground=RY, count=46, box=[30, 14, 18], yaw=90), *CLOUDS_FALL()], crowds=STREETCROWD(4, "scared", up=True, n=12, area=(-10, -40, 10, -18)),
  sfx=[{"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -12}, {"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -12}, pop(rel(71, 70)), pop(rel(72, 70))])
S("sun_wobble", 73, "skydark", [], cam([0, 42, -80], [10, 30, 6], push=0.1, shake=TREMBLE(0, 40)), vfx=[WHALE((0, 44, -80), 75, 2.2, lines=[[-30, 0, -40], [10, 0, -30], [30, 0, -60]], beat=1.6, roll=12),
  FISH("fall", (0, 40, -50), t0=0, ground=0, count=30, box=[60, 10, 20])], sfx=[{"type": "riser_fear", "at": 0, "gain": -10}])
S("tighter", 75, "dark", [BIN(-4, -3, 0, "grittedAngry", prop="rod", clips=[HELD("castUpBoth")], look=[0, -0.06]), D(1.2, -2, -30, "worried", prop="rod", talk=False, faces=[(77, "hollowShock")])],
  RC(-1.4, -2.6, push=0.15, shake=TREMBLE(0, 60)), vfx=[WHALE((0, 36, -60), 80, 3.2, lines=[[-4.2, RY + 9, -3], [-10, 0, -10], [8, 0, -12]], beat=1.6)],
  sfx=[{"type": "clock_tick", "at": 0, "dur": 2.0, "gain": -10}])
S("cm_shout", 78, "dark", [CM(4, -4, -20, "angryTalk", prop="rod", talk=[78, 80], faces=[(81, "worried")], clips=[("pointUp", 79)])], RCLOSE(4, -4, side=-1.4),
  vfx=[FISH("fall", (4, 22, -10), t0=0, ground=RY, count=14, box=[20, 8, 10])], sfx=[{"type": "pop_b", "at": 0}])
S("thrash", 81, "skydark", [], cam([0, 38, -64], [30, 28, 6], push=0.1, shake=IMPACT(8)), vfx=[WHALE((0, 38, -64), 70, 2.2, lines=[[-30, 0, -40], [10, 0, -30], [30, 0, -60], [-10, 0, -20]], beat=2.0, roll=-14)],
  sound="hit", sfx=[{"type": "thunder", "at": 6, "gain": -6}])
S("trust", 83, "dark", [CM(4, -4, -30, "worried", prop="rod", talk=[83, 86], faces=[(85, "dotSmile")], look=[-0.04, 0])], RCLOSE(4, -4, side=1.3),
  vfx=[FISH("fall", (4, 22, -10), t0=0, ground=RY, count=10, box=[20, 8, 10])])

# ================================================================ 6. the hookless line (lines 22-26)
S("look_me", 87, "dark", [D(0, -2, 0, "blank", prop="rod", faces=[(88, "nervous")], talk=False), BIN(-4, -3.4, 50, "hollowShock", prop="rod"), CM(4, -4, -50, "dotSmile", prop="rod")],
  RC(0, -3, push=0.2), crowds=STREETCROWD(5, "worried", up=True, n=12, area=(-10, -40, 10, -18)), sfx=[{"type": "whoosh_short", "at": rel(88, 87)}])
S("not_bad", 89, "dark", [D(0, -2, 10, "smug", prop="rod", faces=[(92, "happyArcs")])], RCLOSE(0, -2, side=-1.3), sfx=[pop(rel(92, 89))])
S("cast_up", 94, "dark", [D(0, -2, 0, "angryFrown", prop="rod", clips=[("castForward", 95)], look=[0, -0.06], talk=False)], cam([0, RY + 7, -3], [2.4, RY + 3.4, 8], push=0.15),
  vfx=[WHALE((0, 40, -70), 80, 3.2, lines=[[-30, 0, -40], [10, 0, -30]], beat=1.4)], sfx=[whoosh(rel(95, 94)), RISE(rel(96, 94))])
S("carried", 98, "dark", [D(0, -2, 0, "hollowShock", prop="rod", clips=[HELD("castUpBoth")], faces=[(100, "bigHappy")], lift=[{"f": 0, "y": 0}, {"f": rel(100, 98), "y": 0.4}, {"f": rel(101, 98) + 30, "y": 9, "ease": "in"}], talk=False)],
  cam([0, RY + 6, -2], [2.4, RY + 5.8, 12], push=0.0, rise=6),
  vfx=[FISH("gather", (0, 18, -8), to=[0, RY + 9.5, -2], box=[24, 8, 14], f0=0, f1=rel(100, 98), count=14, size=[0.8, 1.2], speed=0.3)], sfx=[pop(4), pop(10), pop(16), {"type": "riser", "at": rel(100, 98), "gain": -6}])
S("fly", 102, "skydark", [A("dauhu", 0, -20, 0, "angryFrown", clips=[HELD("castUpBoth")], y=34, bob=0.5, roll=8, faces=[(104, "bigHappy")], talk=False)],
  cam([0, 38.4, -20], [6.5, 40, -9], push=0.1), vfx=[FISH("gather", (0, 40, -26), to=[0, 41, -20], box=[16, 6, 10], f0=0, f1=10, count=10, size=[0.8, 1.2], speed=0.3),
  FISH("fall", (0, 46, -34), t0=0, ground=0, count=26, box=[40, 10, 20]), {"type": "steam", "pos": [-6, 36, -30], "count": 10, "spread": 4, "rise": -2, "size": 7, "color": "#d8dce6", "opacity": 0.7}],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "whoosh_quick", "at": rel(104, 102)}])
S("on_back", 105, "skydark", [A("dauhu", 0, -10, 15, "blank", y=50.1, faces=[(106, "worried")], look=[0, 0.04], talk=False)],
  cam([0, 53.5, -10], [7, 56, 1], push=0.15), vfx=[WHALE((0, 44, -6), 0, 2.2, lines=[[-30, 0, 10], [20, 0, -30], [0, 0, 40]], beat=0.6)], sfx=[{"type": "pop_soft", "at": 2}])

# ================================================================ 7. untangling (lines 27-29)
S("eye", 107, "skydark", [A("dauhu", 9.0, 6.0, -25, "hollowShock", y=41.0, faces=[(108, "worried")], look=[-0.04, 0], talk=False)], cam([7.0, 43.4, 9.5], [21, 45, 22], push=0.15),
  vfx=[WHALE((0, 44, 0), 0, 2.2, lines=[[-30, 0, 10], [30, 0, -10]], beat=0.4),
       props(*[dict(shape="box", pos=[6.0, 42.6 - 1.2 * k, 12.9], size=[0.18, 0.4, 0.18], color="#9ad8ff", glow=1.4) for k in range(3)])], sfx=[{"type": "drip", "at": rel(109, 107)}])
S("untie", 110, "skydark", [A("dauhu", 0, -6, 20, "angryFrown", y=50.1, clips=[HELD("reachForward")], faces=[(112, "dotSmile")], talk=False)],
  cam([0, 54, -6], [6, 56, 4], push=0.15), vfx=[WHALE((0, 44, -6), 0, 2.2, lines=[[-30, 0, 10], [20, 0, -30], [0, 0, 40], [-20, 0, -40]], snap=rel(111, 110), beat=0.3)],
  sfx=[{"type": "click", "at": 6}, {"type": "click", "at": rel(111, 110)}, {"type": "click", "at": rel(112, 110)}])
S("last_line", 114, "skydark", [A("dauhu", 0, -6, 20, "angryFrown", y=50.1, clips=[("castForward", 114)], faces=[(115, "bigHappy")], talk=False)],
  cam([0, 54, -6], [5, 55.5, 3], push=0.15), vfx=[WHALE((0, 44, -6), 0, 2.2, lines=[[30, 0, 20]], snap=rel(115, 114), beat=0.3)], sfx=[{"type": "pop_c", "at": rel(115, 114)}])
S("sing", 116, "sky", [A("dauhu", 0, -6, 20, "bigHappy", y=50.1, clips=[("armsUp", 117)], talk=False)], cam([0, 50, 24], [30, 46, 70], push=0.15),
  vfx=[WHALE((0, 44, -6), 0, 2.2, sing=2, beat=0.6, glow=0.5)], sound="hit", sfx=[{"type": "riser_burst", "at": 0, "gain": -2}, {"type": "bell_pop", "at": 12}])

# ================================================================ 8. the sky comes back (lines 30-32)
S("sky_back", 118, "skybright", [], cam([0, 48, -40], [40, 40, 40], push=0.15, rise=6),
  vfx=[WHALE((0, 48, -40), 40, 3.4, sing=0, glow=0.5, tilt=10, **{"from": [0, 40, -40], "to": [0, 58, -60], "f0": 0, "f1": 120}),
       FISH("school", (0, 46, -40), count=60, radius=[34, 22], height=20, size=[1.4, 2.6], glow=0.3)],
  sfx=[{"type": "riser_burst", "at": 0, "gain": -6}, {"type": "whoosh_air", "at": rel(121, 118)}])
S("bright_town", 124, "bright", [BIN(-4, -3, 10, "hollowShock", prop="rod", faces=[(125, "bigHappy")]), CM(4, -4, -10, "laugh", prop="rod", clips=[("armsUp", 125)])],
  cam([0, 12, -6], [3, 11, 14], push=0.15), vfx=[FISH("school", (0, 18, -10), count=34, radius=[14, 8], height=6, glow=0.25), WHALE((0, 70, -150), 80, 3.4, glow=0.4)],
  crowds=STREETCROWD(6, "cheer", up=True, n=14, area=(-10, -40, 10, -18), cheer=0.8), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -8}])
S("set_down", 127, "bright", [D(0, -2, 0, "happyArcs", clips=[HELD("presentPlate")], lift=[{"f": 0, "y": 6}, {"f": rel(128, 127) + 6, "y": 0, "ease": "out"}], faces=[(129, "bigHappy")], talk=False)],
  cam([0, RY + 5, -2], [2.0, RY + 5.6, 10], push=0.12), vfx=[WHALE((0, 36, -70), 90, 2.0, glow=0.4), {**props(*AT(SCALE, 1.0, RY + 3.4, -1.2)), "follow": 0}],
  sfx=[{"type": "pop_soft_in", "at": rel(128, 127)}, {"type": "bell_pop", "at": rel(130, 127)}])
S("scale", 130, "bright", [D(0, -2, 10, "bigHappy", clips=[HELD("presentPlate")], look=[0.02, 0.04], talk=False)], RCLOSE(0, -2, ty=RY + 4.2, side=1.0),
  vfx=[props(*AT(SCALE, 0.9, RY + 3.4, -0.6))], sfx=[{"type": "riser_burst", "at": 0, "gain": -14}])

# ================================================================ 9. coda (lines 33-36)
S("mornings", 131, "dawn", [D(0, -2, 0, "dotSmile", prop="rod", clips=[("castForward", 132)], look=[0, -0.05])], cam([0, 12, -8], [3, 9, 9], push=0.15),
  vfx=[FISH("school", (0, 16, -8), count=20, radius=[9, 6], height=5)], sfx=[{"type": "transition", "at": 0, "gain": -6}, whoosh(rel(132, 131))])
S("visit", 135, "dawn", [D(0, -2, 20, "happyArcs", prop="rod", look=[0.02, -0.06], talk=False)], cam([0, 18, -40], [4, RY + 6, 6], push=0.1, rise=3),
  vfx=[WHALE((-20, 40, -110), 70, 3.4, glow=0.45, sing=rel(138, 135)), FISH("school", (0, 16, -10), count=16)], sfx=[{"type": "bell_pop", "at": rel(138, 135)}])
S("bin_hook", 140, "dawn", [BIN(-15, -14, 15, "nervous", y=7.5, prop="rod", clips=[HELD("reachForward")], look=[0, 0.05], faces=[(142, "smug")])], RCLOSE(-15, -14, ty=7.5 + 4.6, side=1.4),
  vfx=[FISH("gather", (-15, 16, -20), to=[-15, 7.5 + 6.5, -14], box=[20, 6, 10], f0=10, f1=60, count=6)], sfx=[pop(rel(141, 140)), {"type": "click", "at": rel(142, 140)}])
S("question", 144, "dawn", [D(0, -2, 10, "dotSmile", prop="rod", faces=[(145, "neutralTalk"), (146, "happyArcs")])], RCLOSE(0, -2, side=0.8, whip=8),
  vfx=[FISH("school", (0, 15, -6), count=14, radius=[6, 5], height=4)], sfx=[whoosh()])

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
story = {"audio": "audio/sky-fish.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
