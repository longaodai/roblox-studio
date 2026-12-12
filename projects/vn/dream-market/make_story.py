"""Writes story.json for 'Chợ giấc mơ' (Ngày kì lạ 18, Đậu Hũ Đây).
usage: python projects/vn/dream-market/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (145 phrases, 107 s).
New engine pieces: vfx orbs (src/engine/vfx/wonder.ts), accessories mask / catTails, crowd mood "asleep"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
MAGIC_POST = {**NIGHT_POST, "bloom": {"strength": 0.5, "radius": 0.8, "threshold": 0.85}, "grade": {**NIGHT_POST["grade"], "gain": [0.98, 0.93, 1.08]}}
MARKET_L = {"post": MAGIC_POST, "fog": {"color": "#3a2a5a", "density": 0.008},
            "lights": {"hemi": {"sky": "#8a7ab0", "ground": "#3a2630", "intensity": 1.5}, "key": {"color": "#ffd8b8", "intensity": 2.4, "from": [0.35, 0.6, 0.8], "shadow": True}}}
ROOM_NIGHT = {"post": MAGIC_POST, "lights": {"hemi": {"sky": "#9aa4d8", "ground": "#4a4a60", "intensity": 1.9}, "key": {"color": "#c8d4ff", "intensity": 2.0, "from": [-0.7, 0.5, 0.4], "shadow": True}}}
ROOM_DAY = {"lights": {"hemi": {"sky": "#f0e2d0", "ground": "#8a7a6a", "intensity": 1.55}, "key": {"color": "#ffe6c0", "intensity": 2.6, "from": [-0.6, 0.6, 0.5], "shadow": True}}}
TOWN_NIGHT = {**NIGHT_L, "post": MAGIC_POST, "fog": {"color": "#2a2440", "density": 0.009}}
ROOM = {"chairs": [], "table": None}
SCENES.update({
    "market": dict(set="tabletPlaza", look="NIGHT_EMBER", lookOverrides=MARKET_L, shadow={"focus": [0, 0, -8], "extent": 34}),
    "room":   dict(set="kitchen", setParams=ROOM, look="INTERIOR_NEUTRAL", lookOverrides=ROOM_NIGHT, shadow={"focus": [-4, 3, -4], "extent": 26}),
    "roomday": dict(set="kitchen", setParams=ROOM, look="INTERIOR_NEUTRAL", lookOverrides=ROOM_DAY, shadow={"focus": [-4, 3, -4], "extent": 26}),
    "morning": dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [0, 0, -8], "extent": 44}),
    "townnight": dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.15}}, look="NIGHT_EMBER", lookOverrides=TOWN_NIGHT, shadow={"focus": [0, 0, -8], "extent": 44}),
})

# ---------------------------------------------------------------- props
JARC = {"blue": "#5ab8ff", "pink": "#ff8ad0", "black": "#1a1420", "gold": "#ffc83a", "green": "#7affb0", "violet": "#b08aff", "empty": "#cfe6ee"}
def JAR(x, y, z, col="blue", s=1.0, hang=False):
    c = JARC.get(col, col); g = 0.05 if col == "empty" else (0.0 if col == "black" else 1.3)
    it = [dict(shape="cyl", pos=[x, y, z], size=[0.42 * s, 0.85 * s], color=c, glow=g), dict(shape="cyl", pos=[x, y + 0.5 * s, z], size=[0.3 * s, 0.18 * s], color="#8a5a3a")]
    if col == "black": it.append(dict(shape="cyl", pos=[x, y, z], size=[0.44 * s, 0.6 * s], color="#4a1a5a", glow=0.4))
    if hang: it.append(dict(shape="box", pos=[x, y + 0.6 * s + 1.0, z], size=[0.04, 2.0, 0.04], color="#3a2a22"))
    return it
def SHELF(x, z, rows=3, per=5, cols=("blue", "pink", "gold", "green", "violet", "blue", "pink"), rot=0):
    it = [dict(shape="box", pos=[x, 0.9 + r * 1.4, z], size=[per * 1.1 + 0.4, 0.15, 1.0], color="#6a4a30", rotY=rot) for r in range(rows)]
    for r in range(rows):
        for k in range(per): it += JAR(x - per * 0.55 + 0.55 + k * 1.1, 1.45 + r * 1.4, z, cols[(k + r * 2) % len(cols)], 0.9)
    return it
JAR_STALLS = SHELF(-12, -15, rot=0) + SHELF(12, -16) + SHELF(-6, -24, 2, 6) + SHELF(7, -24, 2, 6)
HANGING = [j for k in range(18) for j in JAR(-14 + (k % 9) * 3.5, 9.2 - (k // 9) * 0.8 + 0.4 * math.sin(k * 1.9), -6 - (k // 9) * 9 - (k % 2) * 2, "empty", 1.0, hang=True)]
MARKET_DRESS = LANTERNS(rows=3, per=8) + STALLS + JAR_STALLS
def GLANTERN(x=0, z=-14, r=4.2, h=9.0, lid=True, lit=True):
    """the Sleep Lord's giant lantern: a red-gold frame cage (dreams spin inside, an orbs vortex), a lid on top"""
    y0 = 1.0; it = [dict(shape="cyl", pos=[x, y0 / 2, z], size=[r + 0.4, y0], color="#3a1a2a"), dict(shape="cyl", pos=[x, y0 + 0.15, z], size=[r + 0.2, 0.3], color="#e2b13c")]
    for k in range(8):
        a = k * math.pi / 4
        it.append(dict(shape="box", pos=[x + r * math.cos(a), y0 + h / 2, z + r * math.sin(a)], size=[0.35, h, 0.35], color="#8a1a2a", rotY=-math.degrees(a)))
    it += [dict(shape="cyl", pos=[x, y0 + h * 0.5, z], size=[r - 0.2, 0.15], color="#e2b13c")]
    if lit: it.append(dict(shape="cyl", pos=[x, y0 + h / 2, z], size=[r - 0.4, h - 0.6], color="#ffb86a", glow=0.35, opacity=0.28))
    if lid: it += [dict(shape="cyl", pos=[x, y0 + h + 0.3, z], size=[r + 0.4, 0.6], color="#8a1a2a"), dict(shape="cyl", pos=[x, y0 + h + 1.1, z], size=[r * 0.5, 1.0], color="#e2b13c")]
    return it
LANT_TOP = 1.0 + 9.0 + 0.6
BED = [dict(shape="box", pos=[-6, 0.8, -6], size=[7.5, 1.6, 4.0], color="#6a4a8a"), dict(shape="box", pos=[-6, 1.7, -6], size=[7.3, 0.3, 3.8], color="#e8e4f0"),
       dict(shape="box", pos=[-9.2, 2.1, -6], size=[1.2, 0.5, 2.6], color="#f8f6ff"), dict(shape="box", pos=[-2.2, 2.0, -6], size=[0.4, 2.4, 4.0], color="#4a3060")]
DESK = lambda x=3, z=-8: [dict(shape="box", pos=[x, 2.4, z], size=[4, 0.25, 2], color="#a87a48"), dict(shape="box", pos=[x - 1.7, 1.15, z], size=[0.3, 2.3, 1.8], color="#7a5632"),
                          dict(shape="box", pos=[x + 1.7, 1.15, z], size=[0.3, 2.3, 1.8], color="#7a5632")]
SILL = [dict(shape="box", pos=[-14.2, 4.0, -4], size=[1.6, 0.25, 5], color="#e8e0d0")]
BIKE = lambda x, z: [dict(shape="cyl", pos=[x - 1.2, 0.8, z], size=[0.8, 0.15], color="#222228", rotX=90, rotY=90), dict(shape="cyl", pos=[x + 1.2, 0.8, z], size=[0.8, 0.15], color="#222228", rotX=90, rotY=90),
                     dict(shape="box", pos=[x, 1.4, z], size=[2.4, 0.15, 0.15], color="#3a7bd5", rotZ=-10), dict(shape="box", pos=[x + 1.0, 2.1, z], size=[0.15, 1.4, 0.15], color="#3a7bd5"),
                     dict(shape="box", pos=[x + 1.0, 2.8, z], size=[0.15, 0.15, 1.4], color="#2a2a30")]
OVEN = [dict(shape="box", pos=[3.5, 2.0, -9.5], size=[5, 4, 2.6], color="#8a4a34"), dict(shape="box", pos=[3.5, 1.8, -8.15], size=[2.6, 1.8, 0.1], color="#ff8a3a", glow=1.4),
        *[dict(shape="cyl", pos=[-1 + k * 0.9, 2.7, -7.4], size=[0.35, 0.3], color="#e8b06a", rotZ=90) for k in range(4)], dict(shape="box", pos=[-0.4, 2.4, -7.4], size=[4.4, 0.2, 1.6], color="#a87a48")]
DRESS.update({"market": MARKET_DRESS, "room": BED + DESK() + SILL, "roomday": BED + DESK() + SILL, "morning": STREET_DRESS, "townnight": STREET_DRESS})
def ORBS(mode="drift", centre=(0, 7, -10), **kw): return {"type": "orbs", "mode": mode, "centre": list(centre), **kw}
def SMOKE_P(x, z, n=3): return [{"type": "steam", "pos": [x, 2 + k * 2.5, z], "count": 8, "spread": 1.6, "rise": 4, "size": 2.6, "color": "#8a4ab8", "opacity": 0.5} for k in range(n)]

# ---------------------------------------------------------------- people
D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **kw)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, **kw})
MUOP = lambda x, z, yaw=0, face="smug", **kw: A("muop", x, z, yaw, face, **{"talk": False, "scale": 0.62, **kw})
LORD = lambda x, z, yaw=0, face="neutralTalk", **kw: A("chucho", x, z, yaw, face, **{"talk": False, "scale": 1.3, **kw})
BAKER = lambda x, z, yaw=0, face="eyesClosedTalk", **kw: A("baker", x, z, yaw, face, **{"talk": False, **kw})
def MCROWD(seed=1, mood="calm", n=16, area=(-16, -26, 16, -12), cheer=0.0, facing=0, **kw):
    return [crowd(list(area), n, "water", facing, cheer, seed, mood=mood, variety=24, **kw)]
def SLEEPERS(seed=1, n=14, area=(-10, -40, 10, -14)): return [crowd(list(area), n, "water", 0, 0.0, seed, mood="asleep", variety=24)]
ZZZ = lambda at=0: {"type": "pop_soft", "at": at, "gain": -6}

# ================================================================ 1. the law (lines 1-4)
S("law", 0, "market", [D(0, -2, 10, "bigHappy", look=[0.02, -0.03], talk=False)], cam([0, 5.4, -3], [2.2, 6.0, 9.5], push=0.2),
  vfx=[ORBS("drift", (0, 7, -8), box=[22, 6, 14], count=50), props(*HANGING)], crowds=MCROWD(1, n=10, area=(-16, -26, 16, -16)), sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}, pop(8)])
S("night_market", 2, "market", [], wide(0, -14, side=5, dist=34, h=12, ty=6, push=0.15), vfx=[ORBS("rise", (0, 10, -16), box=[34, 14, 20], count=60)],
  crowds=MCROWD(2, n=22, area=(-18, -26, 18, -6), walk=0.3, walkDir=90, bothWays=True), sfx=[pop(), {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -18}])
S("bottle", 3, "roomday", [BIN(-3.5, -3, 35, "happyArcs", clips=[HELD("presentPlate")], look=[0.03, 0.04], faces=[(6, "bigHappy")])], med(-3.2, -3, side=1.6, dist=11, h=5.0, ty=4.4, push=0.15),
  vfx=[props(*JAR(-2.6, 3.2, -1.6, "blue")), ORBS("stream", (-3.5, 6.5, -3), box=[2, 1, 2], to=[-2.6, 3.4, -1.6], f0=4, f1=rel(7, 3), count=12, size=[0.3, 0.6])],
  sfx=[{"type": "pop_soft_in", "at": rel(6, 3)}, {"type": "click", "at": rel(7, 3)}])
S("blue", 8, "market", [], cam([0, 3.6, -2], [0.4, 3.9, 3.0], push=0.2), vfx=[props(*JAR(0, 3.6, -2, "blue", 2.4)), ORBS("drift", (0, 3.8, -2), box=[1.2, 1.2, 1.2], count=6, colors=["#8ad8ff"], size=[0.3, 0.5])],
  sfx=[pop()])
S("pink", 10, "market", [], cam([0, 3.6, -2], [-0.4, 3.9, 3.0], push=0.2), vfx=[props(*JAR(0, 3.6, -2, "pink", 2.4)), ORBS("drift", (0, 3.8, -2), box=[1.2, 1.2, 1.2], count=6, colors=["#ffb0e0"], size=[0.3, 0.5])],
  sfx=[pop()])
S("nightmare", 12, "market", [BIN(1.8, -1.6, -40, "disgust", look=[-0.04, 0.03])], cam([0.6, 4.2, -2], [0.8, 4.8, 6.0], push=0.15), vfx=[props(*JAR(-0.6, 3.2, -1.0, "black", 1.4))],
  sfx=[{"type": "riser_fear", "at": 0, "gain": -12}, {"type": "pop_c", "at": rel(13, 12)}])
S("trade", 14, "market", [BIN(-2.2, -2, 50, "bigHappy", clips=[HELD("presentPlate")], talk=[16, 17]), BAKER(2.2, -2.4, -50, "dotSmile", clips=[HELD("presentPlate")])],
  med(0, -2.2, side=1.6, dist=12, push=0.18), vfx=[props(*JAR(-1.1, 3.1, -0.9, "blue"), *JAR(1.1, 3.1, -1.2, "pink"))], crowds=MCROWD(3, n=14, area=(-16, -24, 16, -10), walk=0.3, walkDir=90, bothWays=True),
  sfx=[{"type": "money", "at": rel(17, 14), "gain": -8}])

# ================================================================ 2. Đậu Hũ never dreams (lines 5-7)
S("name", 18, "market", [D(0, -2, 10, "neutralTalk", clips=[HELD("presentPlate")], faces=[(19, "deadpan")])], close(0, -2, side=1.3, push=0.08), vfx=[props(*JAR(0.6, 3.15, -0.8, "empty"))], sfx=[pop()])
S("sleep", 22, "room", [D(-2.6, -6, 0, "eyesClosedTalk", roll=90, y=2.2, talk=False, faces=[(23, "blank")])], cam([-7.0, 2.8, -6], [-5.8, 4.2, 1.6], push=0.15),
  vfx=[props(*BED)], dress=False, sfx=[ZZZ(4), {"type": "bell_pop", "at": rel(23, 22)}])
S("empty_jar", 24, "roomday", [D(5.2, -6.0, -60, "deadpan", look=[-0.03, 0.05], faces=[(26, "blank")], talk=False)], cam([3.4, 3.8, -7.4], [0.6, 5.0, -1.0], push=0.15),
  vfx=[props(*JAR(2.6, 3.0, -7.6, "empty", 1.2))], sfx=[{"type": "click", "at": rel(26, 24)}])
S("bin_air", 27, "market", [BIN(-1.6, -2, 30, "laugh", clips=[("handUpQuick", 27)], talk=[28, 29], faces=[(29, "bigHappy")]), D(1.8, -2.4, -30, "deadpan", talk=False)],
  med(0, -2.2, side=1.6, dist=11, push=0.18), vfx=[props(*JAR(-0.9, 5.2, -1.2, "empty"))], crowds=MCROWD(4, "laugh", n=8, area=(-14, -22, 14, -12)), sfx=[{"type": "pop_b", "at": 4}, {"type": "pop_c", "at": 10}])

# ================================================================ 3. the masked buyer (lines 8-10)
S("new_seller", 30, "market", [LORD(0, -14, 0, "neutralTalk", clips=[WALK()], to=[0, -8])], cam([0, 6, -11], [4, 5.4, 8], push=0.15),
  vfx=[{"type": "steam", "pos": [0, 1, -14], "count": 14, "spread": 5, "rise": 2, "size": 6, "color": "#5a3a8a", "opacity": 0.5}], crowds=MCROWD(5, "stunned", n=12, area=(-16, -22, 16, -4)),
  sfx=[{"type": "riser_fear", "at": 0, "gain": -10}])
S("mask", 33, "market", [LORD(0, -8, 0, "neutralTalk", clips=[HELD("presentPlate")])], cam([0, 6.1, -8], [1.0, 6.4, 1.6], push=0.12), sfx=[{"type": "bell_pop", "at": rel(34, 33)}])
S("double", 35, "market", [LORD(0, -8, 20, "neutralTalk", clips=[("shrugOut", 35)]), BAKER(3, -4, -140, "bigHappy", clips=[HELD("presentPlate")])],
  med(1.2, -6, side=-2, dist=13, h=6, ty=5, push=0.18), vfx=[props(*JAR(2.2, 3.1, -4.9, "pink")), {"type": "props", "items": [dict(shape="cyl", pos=[-1.4 + k * 0.7, 6.2 + k * 0.3, -6.5], size=[0.3, 0.08], color="#ffd84a", rotX=90, glow=0.6) for k in range(5)]}],
  sfx=[{"type": "money", "at": rel(36, 35)}])
S("sold_out", 37, "market", [LORD(0, -12, 0, "neutralTalk", clips=[HELD("castUpBoth")])], wide(0, -10, side=4, dist=26, h=9, ty=6, push=0.15),
  vfx=[ORBS("stream", (0, 4, -2), box=[24, 2, 10], to=[0, 10, -12], f0=0, f1=50, count=60)], crowds=MCROWD(6, "cheer", n=18, area=(-16, -6, 16, 0), facing=180),
  sfx=[{"type": "money", "at": 4, "gain": -6}, {"type": "money", "at": 14, "gain": -10}, {"type": "whoosh_air", "at": 20}])
S("bin_sells", 39, "market", [BIN(-1.8, -2, 50, "bigHappy", clips=[HELD("presentPlate")]), LORD(2.6, -3, -50, "neutralTalk", clips=[HELD("reachForward")])],
  med(0.4, -2.5, side=1.6, dist=13, h=5.6, ty=4.8, push=0.18),
  vfx=[ORBS("stream", (-0.8, 3.4, -1.2), box=[0.5, 0.5, 0.5], to=[2.0, 5.6, -1.8], f0=rel(40, 39), f1=rel(41, 39) + 10, count=14, colors=["#ffd84a", "#fff0a0"], size=[0.4, 0.8])],
  sfx=[{"type": "pop_soft_in", "at": rel(40, 39)}, {"type": "bell_pop", "at": rel(41, 39)}])

# ================================================================ 4. nobody wakes (lines 11-13)
S("no_wake", 42, "morning", [], wide(0, -20, side=6, dist=30, h=7, ty=4, push=0.15), crowds=SLEEPERS(1, n=16, area=(-10, -36, 10, -12)),
  sfx=[{"type": "transition", "at": 0, "gain": -6}, {"type": "clock_tick", "at": rel(43, 42), "dur": 1.4, "gain": -12}])
S("bin_bike", 44, "morning", [BIN(0, -4, 60, "eyesClosedTalk", roll=-18, y=0.6)], med(0, -4, side=2, dist=10, push=0.15), vfx=[props(*BIKE(0, -4))], sfx=[ZZZ(6)])
S("baker", 46, "roomday", [BAKER(-1.0, -6.2, 20, "eyesClosedTalk", roll=14)], med(0, -7, side=2.4, dist=11, push=0.15), vfx=[props(*OVEN), {"type": "steam", "pos": [3.5, 4.5, -8], "count": 8, "spread": 1, "rise": 3, "size": 2, "color": "#f2efe9", "opacity": 0.5}],
  dress=False, sfx=[ZZZ(8), {"type": "hiss", "at": 0, "gain": -16}])
S("awake", 48, "morning", [D(0, -6, 0, "blank", faces=[(49, "worried"), (51, "nervous")], look=[-0.04, 0], talk=False)], cam([0, 4.6, -6], [2.6, 5.6, 6], push=0.2),
  crowds=SLEEPERS(2, n=12, area=(-10, -30, 10, -10)), sfx=[{"type": "riser_fear", "at": 0, "gain": -12}])

# ================================================================ 5. Mướp (lines 14-16)
S("knock", 52, "room", [MUOP(-13.6, -4, 60, "smug", y=4.1, look=[0.04, 0], clips=[("handUpQuick", 54)]), D(-5, -1, -110, "blank", faces=[(54, "hollowShock")], talk=False)],
  cam([-11, 5.6, -3], [-6.5, 6.4, 6], push=0.15), sfx=[{"type": "click", "at": rel(54, 52)}, {"type": "click", "at": rel(54, 52) + 6}, {"type": "click", "at": rel(55, 52)}])
S("muop", 56, "room", [MUOP(-13.6, -4, 50, "neutralTalk", y=4.1, talk=[56, 58], faces=[(58, "smug")])], cam([-13.2, 7.0, -4.0], [-10.4, 7.4, 1.2], push=0.1),
  vfx=[ORBS("drift", (-13, 7, -4), box=[4, 3, 4], count=6, colors=["#ffd84a"], size=[0.2, 0.4])], sfx=[pop()])
S("lord_name", 59, "market", [LORD(0, -12, 0, "neutralTalk", clips=[HELD("castUpBoth")])], cam([0, 9, -12], [2, 6, 6], push=0.15, fov=52),
  vfx=[props(*GLANTERN(0, -18)), ORBS("vortex", (0, 6, -18), radius=3.2, height=7.5, count=50)], sound="hit", sfx=[{"type": "riser_fear", "at": 0, "gain": -6}])
S("lantern_burns", 62, "market", [], cam([0, 6, -18], [5, 4.6, 6], push=0.15), vfx=[props(*GLANTERN(0, -18)), ORBS("vortex", (0, 6, -18), radius=3.2, height=7.5, count=70),
  ORBS("stream", (0, 4, -4), box=[24, 3, 8], to=[0, 6, -18], f0=0, f1=40, count=20)], sfx=[{"type": "whoosh_air", "at": 0}, {"type": "fire", "at": 0, "dur": "shot", "gain": -14}])
S("deeper", 65, "townnight", [], wide(0, -18, side=5, dist=26, h=6, ty=4, push=0.15), vfx=[ORBS("drift", (0, 12, -40), box=[30, 4, 10], count=12, colors=["#ffb86a"])], crowds=SLEEPERS(3, n=14),
  sfx=[ZZZ(4), ZZZ(20)])

# ================================================================ 6. across the market (lines 17-18)
S("cross", 68, "market", [D(-2, -2, None, "angryFrown", clips=[WALK()], path=[{"f": 0, "pos": [-2, 2]}, {"f": 70, "pos": [-2, -10]}], faces=[(70, "blank")], talk=False),
                          MUOP(0, -0.5, None, "neutralTalk", clips=[WALK()], path=[{"f": 0, "pos": [0, 3]}, {"f": 70, "pos": [0, -9]}])],
  track([-1, 4.4, 2], [3, 6.5, 14], [0, 0, -12]), vfx=[props(*HANGING)], sfx=[{"type": "pop_soft", "at": 10}, {"type": "pop_soft", "at": 30}])
S("jars", 70, "market", [], cam([0, 8.6, -10], [2, 6.4, 2], push=0.2), vfx=[props(*HANGING)], sfx=[{"type": "click", "at": 3, "gain": -6}, {"type": "click", "at": 12, "gain": -8}])
S("giant", 72, "market", [D(-1.6, -2, -10, "hollowShock", look=[0, -0.06], talk=False), MUOP(1.2, -2.6, -10, "worried", look=[0, -0.05])], cam([0, 7.5, -16], [3.0, 3.0, 10], push=0.12, fov=55),
  vfx=[props(*GLANTERN(0, -16)), ORBS("vortex", (0, 6, -16), radius=3.2, height=7.5, count=90)], sound="hit", sfx=[{"type": "riser_burst", "at": 0, "gain": -6}])

# ================================================================ 7. invisible (lines 19-22)
S("turns", 77, "market", [LORD(0, -9, 0, "neutralTalk"), D(-3.4, -4.5, 30, "nervous", talk=False)], cam([-0.6, 6.4, -8], [1.4, 7.0, 2.5], push=0.12),
  vfx=[props(*GLANTERN(0, -18))], sfx=[{"type": "whoosh_short", "at": 0}])
S("looks", 79, "market", [LORD(0, -7, 25, "neutralTalk", look=[0.05, 0]), D(-1.4, -3.4, 10, "blank", faces=[(80, "smug")], talk=False)], med(-0.6, -5, side=-2.4, dist=12, h=6, ty=5, push=0.18),
  sfx=[{"type": "clock_tick", "at": 0, "dur": 1.5, "gain": -12}])
S("whisper", 81, "market", [MUOP(0, -2, -20, "neutralTalk", talk=[82, 84], look=[-0.04, 0], faces=[(84, "smug")])], cam([0, 2.8, -2], [-0.6, 3.1, 3.6], push=0.1), sfx=[pop()])
S("realize", 85, "market", [D(0, -2, 10, "blank", faces=[(87, "smug"), (89, "bigHappy")])], close(0, -2, side=-1.3, push=0.08),
  vfx=[ORBS("drift", (0, 6, -2), box=[6, 3, 4], count=8, colors=["#c8b8ff"], size=[0.3, 0.6])], sfx=[{"type": "bell_pop", "at": rel(89, 85)}])
S("pass_by", 90, "market", [LORD(0.6, -8, 70, "neutralTalk", look=[0.05, 0]), D(-4, -6, None, "smug", clips=[WALK()], path=[{"f": 0, "pos": [-4, -6]}, {"f": 90, "pos": [5, -6.5]}], talk=False)],
  cam([0.6, 5.2, -7], [0.6, 6.0, 6], push=0.15), vfx=[props(*GLANTERN(0, -20))], sfx=[{"type": "pop_soft", "at": 8}, {"type": "pop_soft", "at": 30}, {"type": "pop_soft", "at": 52}])

# ================================================================ 8. the lid (lines 23-25)
S("climb", 94, "market", [D(0.6, -16, 0, "angryFrown", y=LANT_TOP, clips=[HELD("reachForward")], faces=[(96, "grittedAngry")], talk=False)],
  cam([0.6, LANT_TOP + 3.6, -16], [5.6, LANT_TOP + 7, -3], push=0.15), vfx=[props(*GLANTERN(0, -16, lid=False)), ORBS("vortex", (0, 6, -16), radius=3.2, height=7.5, count=60)], sfx=[{"type": "whoosh_short", "at": 0}, {"type": "riser", "at": rel(96, 94), "gain": -6}])
S("burst", 98, "market", [D(0.6, -16, 0, "bigHappy", y=LANT_TOP, clips=[("armsUp", 98)], talk=False)], cam([0.6, 10, -16], [5, 4, 8], push=0.1, rise=8),
  vfx=[props(*GLANTERN(0, -16, lid=False)), ORBS("release", (0, 8, -16), to=[0, 34, -16], box=[50, 26, 40], f0=0, f1=70, count=160, size=[0.6, 1.4])],
  sound="hit", sfx=[{"type": "riser_burst", "at": 0}, {"type": "crowd_cheer", "at": 10, "dur": "shot", "gain": -16}])
S("backwards", 100, "townnight", [], wide(0, -24, side=4, dist=30, h=4, ty=16, push=0.1),
  vfx=[ORBS("rise", (0, 22, -40), box=[50, 40, 30], count=140, size=[0.8, 1.6])], sfx=[{"type": "whoosh_air", "at": 0}, pop(10), pop(20)])
S("home_bin", 102, "townnight", [], cam([-8.5, 6, -20], [-1, 6.5, -4], push=0.15),
  vfx=[ORBS("stream", (0, 18, -10), box=[10, 6, 6], to=[-8.5, 5.5, -20], f0=0, f1=40, count=14, colors=["#5ab8ff", "#8ad8ff"], size=[0.6, 1.0])], sfx=[{"type": "pop_soft_in", "at": 30}])
S("windows", 104, "townnight", [], wide(0, -22, side=8, dist=24, h=6, ty=7, push=0.15),
  vfx=[ORBS("stream", (0, 22, -20), box=[30, 8, 16], to=[-8, 5, -26], f0=0, f1=70, count=40), ORBS("stream", (0, 22, -14), box=[30, 8, 16], to=[-8, 5, -14], f0=0, f1=70, count=40, seed=3)],
  crowds=SLEEPERS(4, n=10, area=(-6, -40, 10, -16)), sfx=[pop(14), pop(26), pop(38)])

# ================================================================ 9. the Sleep Lord falls (line 26)
S("scream", 107, "market", [LORD(0, -10, 0, "neutralTalk", clips=[("armsUp", 107)], lift=[{"f": 0, "y": 0}, {"f": rel(109, 107) + 20, "y": -6, "ease": "in"}])],
  cam([0, 7, -10], [2.4, 7.4, 4], push=0.1, shake=TREMBLE(0, 40)), vfx=[*SMOKE_P(0, -10, 3)], sound="hit", sfx=[{"type": "riser_fear", "at": 0}, {"type": "hiss", "at": rel(109, 107), "gain": -4}])
S("smoke", 110, "market", [], cam([0, 3, -10], [1.4, 4.6, 3], push=0.15), vfx=[*SMOKE_P(0, -10, 2), props(dict(shape="box", pos=[0, 0.1, -9.4], size=[1.1, 0.08, 1.05], color="#f6f0e4", rotY=20))],
  sfx=[{"type": "pop_c", "at": 8}])

# ================================================================ 10. morning and the golden dream (lines 27-34)
S("wake", 111, "morning", [BIN(-1.6, -4, 20, "eyesClosedTalk", clips=[("armsUp", 113)], faces=[(115, "blank")]), BAKER(2.0, -5, -20, "eyesClosedTalk", clips=[("armsUp", 113)], faces=[(115, "happyArcs")])],
  med(0, -4.5, side=1.6, dist=12, push=0.18), crowds=MCROWD(7, "calm", n=12, area=(-10, -36, 10, -14), walk=0.3, walkDir=0, bothWays=True), sfx=[{"type": "transition", "at": 0, "gain": -6}, {"type": "bell_pop", "at": rel(113, 111)}])
S("superstar", 116, "morning", [BIN(0, -4, 10, "bigHappy", clips=[("cheerLoop", 116)], talk=[116, 118])], close(0, -4, side=1.3, push=0.08),
  vfx=[{"type": "props", "items": [dict(shape="box", pos=[1.6 * math.cos(a), 7.6 + 0.8 * math.sin(a), -4 + 0.4], size=[0.3, 0.3, 0.05], color="#fff4a0", rotZ=45, glow=2.4) for a in [k * math.pi / 4 for k in range(8)]]}],
  sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -14}])
S("first_dream", 119, "room", [D(-2.6, -6, 0, "eyesClosedTalk", roll=90, y=2.2, talk=False, faces=[(123, "dotSmile")])], cam([-7.0, 3.0, -6], [-5.8, 4.4, 1.6], push=0.15),
  vfx=[props(*BED), ORBS("drift", (-5.4, 4.6, -6), box=[0.6, 0.4, 0.6], count=1, colors=["#ffc83a"], size=[1.6, 1.6], twinkle=0.6)], dress=False,
  sfx=[ZZZ(4), {"type": "riser_burst", "at": rel(123, 119), "gain": -12}])
S("dream_muop", 124, "market", [MUOP(0, -4, 0, "happyArcs", clips=[HELD("presentPlate")]), D(-3.8, -2.2, 60, "blank", talk=False)],
  cam([-0.8, 3.6, -4], [0.6, 4.8, 6.0], push=0.15), vfx=[props(*SHELF(0, -5.6, 2, 4)), ORBS("drift", (0, 4, -4), box=[10, 5, 6], count=20, colors=["#ffc83a", "#fff0a0"])],
  lookOverrides={"fog": {"color": "#c8a8e8", "density": 0.02}}, sfx=[{"type": "pop_soft_in", "at": 6}])
S("gold_jar", 129, "roomday", [D(5.2, -6.0, -60, "blank", look=[-0.03, 0.05], faces=[(132, "bigHappy")], talk=False)], cam([3.4, 3.8, -7.4], [0.6, 5.0, -1.0], push=0.15),
  vfx=[props(*JAR(2.6, 3.0, -7.6, "gold", 1.2)), ORBS("drift", (2.6, 3.4, -7.6), box=[0.6, 0.6, 0.6], count=5, colors=["#ffe07a"], size=[0.2, 0.4])],
  sfx=[{"type": "bell_pop", "at": rel(132, 129)}, {"type": "money", "at": rel(133, 129), "gain": -10}])
S("keep", 134, "roomday", [D(-2, -4, 20, "smug", clips=[HELD("presentPlate")], faces=[(136, "happyArcs")])], close(-2, -4, side=1.3, push=0.08),
  vfx=[props(*JAR(-1.4, 3.2, -2.8, "gold"))], sfx=[pop(rel(136, 134))])
S("wait", 138, "roomday", [D(-2, -4, -30, "blank", faces=[(139, "nervous")], look=[-0.05, 0], talk=False)], close(-2, -4, side=1.3, push=0.08), vfx=[props(*JAR(-1.4, 3.2, -2.8, "gold"))],
  sfx=[{"type": "riser_fear", "at": rel(139, 138), "gain": -10}])
S("wink", 140, "roomday", [MUOP(-13.6, -4, 50, "smug", y=4.1, look=[0.04, 0], faces=[(141, "happyArcs")])], cam([-13.2, 7.0, -4.0], [-10.4, 7.4, 1.2], push=0.12), sfx=[{"type": "pop_c", "at": 2}])
S("question", 142, "roomday", [D(-2, -4, 10, "dotSmile", faces=[(143, "neutralTalk"), (144, "happyArcs")])], close(-2, -4, side=0.8, push=0.06, whip=8), vfx=[props(*JAR(-1.4, 3.2, -2.8, "gold"))],
  sfx=[whoosh()])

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
story = {"audio": "audio/dream-market.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
