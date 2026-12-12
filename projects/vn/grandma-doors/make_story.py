"""Writes story.json for 'Cửa Nào Cũng Dẫn Về Nhà Bà' (Ngày kì lạ 13, Đậu Hũ Đây).
usage: python projects/vn/grandma-doors/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (167 phrases, 127.5 s script; see the list printed by
the session that wrote this). Doors are props: a frame and a panel; an open door shows a warm glowing doorway,
which means it leads to Bà's kitchen."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

KIDS = dict(shirts=["#e5483c", "#3a7bd5", "#f2c94a", "#4dd6a8", "#f2efe9", "#8a4ad8"], legs=["#2a2a34", "#3a4a7a", "#1f1f26"])
def SCHOOL(seed=1, mood="happy", walk=0.3, area=(-16, -26, 16, -10), n=26):
    return [crowd(list(area), n, "water", 0, 0, seed, mood=mood, walk=walk, walkDir=90, bothWays=True, **KIDS)]
SCENES.update({
    "kitchen": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-2, 3, -5], "extent": 26}),
    "yard": dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=DAY, shadow={"focus": [0, 0, -6], "extent": 32}),
})
DRESS.pop("kitchen", None)

WARM = "#ffd28a"
def DOOR(x, z, color="#6a4a30", open=False, glow=True, frame="#4a3424", sign=None, awning=None):
    """a door standing at (x, z) facing +z (the camera). open: the panel swings toward the camera and the doorway
    shows warm light (Bà's kitchen) or, with glow=False, nothing but the set behind it."""
    it = [dict(shape="box", pos=[x - 1.5, 2.9, z], size=[0.3, 5.8, 0.5], color=frame), dict(shape="box", pos=[x + 1.5, 2.9, z], size=[0.3, 5.8, 0.5], color=frame),
          dict(shape="box", pos=[x, 5.95, z], size=[3.3, 0.4, 0.5], color=frame)]
    if open:
        it.append(dict(shape="box", pos=[x - 0.95, 2.8, z + 1.25], size=[2.7, 5.5, 0.18], color=color, rotY=-72))
        if glow: it.append(dict(shape="box", pos=[x, 2.85, z - 0.05], size=[2.7, 5.6, 0.06], color=WARM, glow=1.6))
    else:
        it += [dict(shape="box", pos=[x, 2.8, z], size=[2.7, 5.5, 0.18], color=color), dict(shape="cyl", pos=[x + 0.95, 2.8, z + 0.15], size=[0.13, 0.12], color="#d8b84a", rotX=90)]
    if sign: it.append(dict(shape="box", pos=[x, 4.7, z + 0.12], size=[1.3, 0.6, 0.05], color=sign))
    if awning: it += [dict(shape="box", pos=[x - 1.2 + 0.6 * k, 6.6, z + 0.9], size=[0.6, 0.18, 1.8], color=awning if k % 2 == 0 else "#f2efe9", rotX=18) for k in range(5)]
    return it
def CUP(x, z, y=3.05): return [dict(shape="cyl", pos=[x, y + 0.2, z], size=[0.3, 0.4], color="#f2efe9"), dict(shape="cyl", pos=[x, y + 0.38, z], size=[0.26, 0.04], color="#8a5a2a")]
POT = lambda x, y, z: [dict(shape="cyl", pos=[x, y, z], size=[0.55, 0.75], color="#4a8a7a"), dict(shape="cyl", pos=[x + 0.6, y + 0.1, z], size=[0.08, 0.6], color="#4a8a7a", rotZ=-50)]
TX, TZ = 1.5, -6.0          # the table in Bà's kitchen
def TABLE_SET(cups=2, cake=True, candle=True, lit=True, eaten=False):
    it = [dict(shape="box", pos=[TX, 2.75, TZ], size=[6, 0.3, 3], color="#a87a48")] + \
         [dict(shape="box", pos=[TX + sx, 1.3, TZ + sz], size=[0.35, 2.6, 0.35], color="#7a5632") for sx in (-2.7, 2.7) for sz in (-1.2, 1.2)]
    for k in range(cups): it += CUP(TX - 2.2 + 0.75 * k, TZ + 0.7 - 0.5 * (k % 2))
    if cake and not eaten:
        it += [dict(shape="cyl", pos=[TX + 1.2, 3.3, TZ - 0.2], size=[0.75, 0.8], color="#f2e2ea"), dict(shape="cyl", pos=[TX + 1.2, 3.72, TZ - 0.2], size=[0.7, 0.08], color="#e86a8a")]
        if candle:
            it.append(dict(shape="cyl", pos=[TX + 1.2, 4.05, TZ - 0.2], size=[0.06, 0.55], color="#5aa0e8"))
            if lit: it.append(dict(shape="cyl", pos=[TX + 1.2, 4.45, TZ - 0.2], size=[0.08, 0.2], color="#ffd060", glow=2.2))
    if eaten: it.append(dict(shape="cyl", pos=[TX + 1.2, 3.0, TZ - 0.2], size=[0.8, 0.05], color="#f2efe9"))
    return it
YARD_DOORS = [(-9, -14, "#3a7bd5"), (8, -16, "#e5483c"), (-3, -20, "#4dd6a8"), (13, -22, "#f2c94a"), (-14, -24, "#8a4ad8"), (3, -11, "#2f8f83")]
CLICK = lambda at=0: {"type": "click", "at": at, "gain": -2}
DOORSND = lambda at=0: [{"type": "click", "at": at, "gain": -2}, {"type": "riser_burst", "at": at + 2, "gain": -10}]
BA = lambda x, z, yaw=0, face="dotSmile", **kw: A("ba", x, z, yaw, face, **kw)
CY, CZ = 7.6, -10.35        # calendar and photo hang on the brick above the tile band, in front of the wall face
CAL = [dict(shape="box", pos=[6.5, CY, CZ], size=[2.2, 2.8, 0.08], color="#f4f1ea"), dict(shape="box", pos=[6.5, CY + 1.15, CZ + 0.05], size=[2.2, 0.5, 0.08], color="#c8382c")] + \
      [dict(shape="box", pos=[5.75 + 0.5 * (k % 4), CY + 0.45 - 0.45 * (k // 4), CZ + 0.06], size=[0.32, 0.28, 0.04], color="#c9c2b4") for k in range(16)] + \
      [dict(shape="cyl", pos=[6.75, CY - 0.45, CZ + 0.1], size=[0.3, 0.04], color="#e02a20", rotX=90)]
PHOTO = [dict(shape="box", pos=[2.4, CY, CZ], size=[2.0, 1.6, 0.08], color="#6a4a30"), dict(shape="box", pos=[2.4, CY, CZ + 0.05], size=[1.7, 1.3, 0.04], color="#bcd8e8"),
         dict(shape="box", pos=[2.1, CY - 0.1, CZ + 0.08], size=[0.55, 0.55, 0.04], color="#e2b493"), dict(shape="box", pos=[2.1, CY + 0.22, CZ + 0.09], size=[0.6, 0.18, 0.04], color="#e4e0da"),
         dict(shape="box", pos=[2.75, CY - 0.25, CZ + 0.08], size=[0.32, 0.32, 0.04], color="#e8b994"), dict(shape="box", pos=[2.75, CY - 0.06, CZ + 0.09], size=[0.36, 0.1, 0.04], color="#e4e8ee")]
KDOOR = lambda open=False, glow=True: DOOR(-9.5, -10.5, "#8a5a34", open=open, glow=glow)
def KIT(cups=2, cake=True, lit=True, eaten=False, door=False, glow=True, candle=True):
    return props(*TABLE_SET(cups, cake, candle, lit, eaten), *CAL, *PHOTO, *KDOOR(door, glow))

# positions in Bà's kitchen: B0 = Bà by the door, D0 = where Đậu Hũ lands after a door, DT = his seat at the table
B0, D0, B1, DT = (-5.4, -8.0), (-8.2, -6.6), (TX, TZ - 2.2), (TX - 2.3, TZ + 1.0)
BT = (TX + 2.3, TZ - 0.6)
ARRIVE = lambda: cam([-6.6, 4.0, -8.6], [-3.0, 5.2, 3.6], push=0.2)          # door left, Bà right
def arrive(id, cue, dface, bface="bigHappy", bclip="wave", cups=3, extra=(), sfx=None, **kw):
    S(id, cue, "kitchen", [A("dauhu", -8.0, -8.2, 30, dface, talk=False), BA(-4.6, -8.4, -40, bface, clips=[(bclip, cue)], talk=False), *extra],
      ARRIVE(), vfx=[KIT(cups=cups, door=True)], sfx=sfx if sfx is not None else DOORSND(0), **kw)
def door_shot(id, cue, scene, color, face="worried", side=-5.5, open=True, glow=True, sign=None, awning=None, extra=(), crowds=None, **kw):
    S(id, cue, scene, [A("dauhu", -2.0, -3.4, 25, face, clips=[("reachForward", cue)], talk=False), *extra], cam([-0.8, 3.9, -4.4], [abs(side) * 0.7, 4.8, 6.5], push=0.15),
      vfx=[props(*DOOR(0, -5, color, open=open, glow=glow, sign=sign, awning=awning))], crowds=crowds if crowds is not None else (TOWN(cue) if scene == "town" else SCHOOL(cue)),
      sfx=DOORSND(0) if open and glow else [CLICK(4)], **kw)
def run_shot(id, cue, face="worried", scene="town", seed=3):
    S(id, cue, scene, [A("dauhu", 2, -8, None, face, clips=[RUN()], to=[2, 6], talk=False)], track([2, 4.2, -6], [4, 5.2, 4], [0, 0, 12]), crowds=TOWN(seed), sfx=[whoosh()])
def dclose(id, cue, face, x=D0[0], z=D0[1], scene="kitchen", faces=(), side=-1.4, whip=None, vfx=None, talk=True, **kw):
    S(id, cue, scene, [A("dauhu", x, z, 30, face, faces=list(faces), talk=talk, **kw.pop("a", {}))], close(x, z, side=side, push=0.06, whip=whip),
      vfx=vfx if vfx is not None else ([KIT()] if scene == "kitchen" else []), **kw)
def bclose(id, cue, face, faces=(), talk=False, clips=(), cups=2, pot=False, x=B0[0], z=B0[1], **kw):
    S(id, cue, "kitchen", [BA(x, z, -10, face, faces=list(faces), talk=talk, clips=list(clips))], close(x, z, side=1.2, push=0.05),
      vfx=[KIT(cups=cups)] + ([props(*POT(x + 0.9, 4.0, z + 0.6))] if pot else []), **kw)
def table_shot(id, cue, cups=2, lit=True, eaten=False, candle=True, sfx=(), push=0.3):
    S(id, cue, "kitchen", [], cam([TX + 0.2, 3.4, TZ], [TX - 1.0, 5.6, TZ + 5.0], push=push), vfx=[KIT(cups=cups, lit=lit, eaten=eaten, candle=candle)], sfx=list(sfx))
HOME = dict(set="kitchen", setParams={"table": {"x": -2, "z": -5, "yaw": 0}}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-2, 3, -5], "extent": 26})
SCENES["home"] = HOME
BALL = lambda x, z: dict(shape="cyl", pos=[x, 0.55, z], size=[0.55, 1.1], color="#f2efe9")
PHONE = lambda x, y, z: dict(shape="box", pos=[x, y, z], size=[0.25, 0.5, 0.1], color="#2a2a34")
BUN = lambda x, y, z: dict(shape="cyl", pos=[x, y, z], size=[0.4, 0.45], color="#f4efe4")

# ================================================================ 1. the hook (lines 1-4)
S("yard_door", 0, "yard", [A("dauhu", 3.2, 3.2, None, "neutralTalk", clips=[WALK()], to=[0.9, 0.6], talk=False)], cam([0.6, 3.6, -1], [7.5, 4.6, 8.5], push=0.2),
  vfx=[props(*DOOR(0, -1, "#3a6a4a", open=True, sign="#f2efe9"))], crowds=SCHOOL(1), sound="whoosh", sfx=DOORSND(0))
S("step_in", 2, "kitchen", [A("dauhu", -9.4, -9.6, 0, "hollowShock", clips=[WALK()], to=[-8.2, -6.6], talk=False, look=[0.04, 0]),
                            BA(-5.4, -8.0, -30, "dotSmile", clips=[("presentPlate", 2)], talk=False)],
  ARRIVE(), vfx=[KIT(door=True, glow=False), props(*POT(-4.6, 4.0, -7.3))], sfx=[whoosh(), {"type": "bell_pop", "at": 8}])
bclose("tea", 4, "dotSmile", faces=[(5, "happyArcs")], talk=[5, 6], clips=[HELD("presentPlate")], pot=True, sfx=[pop()])
dclose("name", 7, "nervous", faces=[(9, "worried")], whip=-8, sfx=[whoosh()])
S("all_doors", 10, "yard", [A("dauhu", 0, 1, 0, "hollowShock", talk=False)], wide(0, -10, side=5, dist=26, h=9, push=0.28),
  vfx=[props(*sum([DOOR(x, z, c, open=True) for x, z, c in YARD_DOORS], []))], crowds=SCHOOL(2, "blank", 0.0, n=20), sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}])
S("far", 12, "aerial", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 190, 60], "target": [0, 0, -260]}, {"u": 1, "pos": [40, 175, 20], "target": [20, 0, -300], "ease": "linear"}]}, sfx=[whoosh()])
S("walk_hour", 15, "town", [A("dauhu", 1, -4, None, "deadpan", clips=[WALK()], to=[1, 2], talk=False)], track([1, 4.2, -4], [3.5, 5.0, 5], [0, 0, 6]), crowds=TOWN(4), sfx=[{"type": "clock_tick", "at": 0, "dur": 1.6, "gain": -6}])

# ================================================================ 2. door after door (lines 5-7)
S("bye", 17, "kitchen", [A("dauhu", -8.2, -6.6, 30, "nervous", clips=[("wave", 17)], talk=False), BA(-5.4, -8.0, -30, "happyArcs", clips=[("wave", 17)], talk=False)], ARRIVE(), vfx=[KIT()])
run_shot("run1", 18, "worried", seed=5)
door_shot("wc", 20, "yard", "#3a7bd5", sign="#f2efe9", open=False)
arrive("ba_wc", 22, "blank")
run_shot("run2", 23, "angryFrown", seed=6)
door_shot("principal", 24, "yard", "#4a2a1a", face="nervous", sign="#d8b84a")
arrive("ba_pr", 26, "deadpan", bface="dotSmile", bclip="presentPlate", cups=4, sfx=DOORSND(0) + [{"type": "bell_pop", "at": 6}])
S("hungry", 27, "town", [A("dauhu", 1, -3, None, "worried", clips=[WALK()], to=[1, 1], faces=[(28, "deadpan")], talk=False)], track([1, 4.2, -3], [3.5, 5.0, 5], [0, 0, 4]), crowds=TOWN(7),
  look="DAY_SUN", lookOverrides=DAY)
door_shot("bakery", 29, "town", "#f2a0b8", face="deadpan", awning="#e86a8a", side=-5)
arrive("ba_bake", 30, "blank", bface="bigHappy", bclip="presentPlate", cups=4, extra=[], sfx=DOORSND(0))
dclose("bun", 31, "blank", faces=[(33, "bigHappy")], talk=False, vfx=[KIT(), props(BUN(-7.4, 4.0, -5.9))], sfx=[pop(rel(33, 31))])

# ================================================================ 3. Bin (lines 8-10)
run_shot("run3", 34, "worried", seed=8)
door_shot("bin_door", 36, "town", "#c8382c", side=-5, extra=[A("bin", -2.6, -3.4, 30, "smug", talk=False)])
arrive("ba_bin", 37, "deadpan", cups=5, extra=[A("bin", -7.4, -9.6, 20, "hollowShock", talk=False)])
S("bin_laugh", 38, "kitchen", [A("bin", -7.0, -6.6, 30, "laugh", clips=[("cheerLoop", 39)], faces=[(40, "bigHappy"), (41, "laugh")], talk=[40, 41])],
  close(-7.0, -6.6, side=-1.5, push=0.06, whip=8), vfx=[KIT(cups=5)], sfx=[whoosh(), pop(rel(40, 38))])
S("bin_try", 42, "town", [A("bin", 1.7, -3.0, -150, "smug", clips=[("reachForward", 43)], talk=False), A("dauhu", -3.2, -2.0, 40, "worried", talk=False)],
  cam([0, 3.8, -4.5], [5.5, 4.7, 5.5], push=0.15), vfx=[props(*DOOR(0, -5, "#3a7bd5", open=True, glow=False))], crowds=TOWN(9), sfx=[CLICK(rel(43, 42))])
S("bin_home", 44, "town", [A("bin", 0, -6.5, 0, "bigHappy", clips=[("wave", 44)], talk=False)], cam([0, 3.8, -6], [2, 4.6, 4], push=0.15),
  vfx=[props(*DOOR(0, -7.2, "#3a7bd5", open=True, glow=False))], crowds=TOWN(10), sfx=[pop()])
dclose("only_me", 46, "angryFrown", x=0, z=0, scene="town", faces=[(48, "nervous")], whip=-8, vfx=[], crowds=TOWN(11))

# ================================================================ 4. the cups, and why (lines 11-15)
bclose("pour", 49, "happyArcs", faces=[(51, "dotSmile")], clips=[("presentPlate", 53)], cups=6, pot=True)
table_shot("cups4", 52, cups=5, sfx=[pop()], push=0.15)
table_shot("cups7", 55, cups=7, sfx=[pop(), pop(8), {"type": "bell_pop", "at": 16}])
dclose("ashamed", 56, "worried", faces=[(57, "nervous")], talk=False, a={"look": [0.04, 0.04]})
S("phone", 58, "dusk", [A("dauhu", 0, -2, None, "happyArcs", clips=[WALK(), ("handUpQuick", 59)], to=[0, 2], faces=[(60, "smug")], talk=[60, 61])],
  track([0, 4.4, 0], [3, 5.2, 11], [0, 0, 4]), vfx=[props(PHONE(0.75, 4.9, 1.7))], crowds=TOWN(12, walk=0.3), sfx=[{"type": "transition", "at": 0}])
S("mai", 62, "dusk", [A("dauhu", -1, 1, 0, "smug", talk=False)], close(-1, 1, side=1.6, push=0.08), vfx=[props(PHONE(-0.25, 4.9, 1.7))], sfx=[pop(), pop(10)])
S("game", 63, "home", [A("dauhu", -4, -3, 20, "bigHappy", faces=[(63, "laugh")], talk=False)], close(-4, -3, side=1.2, push=0.08), vfx=[props(PHONE(-3.6, 3.6, -2.2))], sfx=[{"type": "click", "at": 4}, {"type": "click", "at": 10}])
S("ball", 64, "yard", [A("dauhu", 0, 0, 30, "bigHappy", clips=[("castForward", 64)], talk=False)], med(0.5, -0.5, side=3, dist=11, push=0.2), vfx=[props(BALL(1.6, 1.0))],
  crowds=SCHOOL(13, "cheer", 0.2, n=18), sfx=[{"type": "pop_b", "at": 6}, {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -10}])
run_shot("busy", 65, "smug", seed=14)
S("mom", 66, "home", [A("me", -2, -6.5, 20, "dotSmile", faces=[(68, "happyArcs")], talk=[67, 68]), A("dauhu", -5.5, -4.5, 40, "happyArcs", faces=[(70, "deadpan")], talk=False)],
  med(-3.6, -5.5, side=2.5, dist=11, push=0.2), sfx=[pop()])
dclose("nod", 69, "happyArcs", x=-5.5, z=-4.5, scene="home", faces=[(70, "deadpan")], talk=False, vfx=[], sfx=[{"type": "pop_soft", "at": 4}])

# ================================================================ 5. no more doors (lines 16-20)
S("decide", 71, "yard", [A("dauhu", 0, 0, 0, "angryFrown", faces=[(72, "angryTalk")], clips=[("shrugOut", 73)])], close(0, 0, side=1.8, push=0.08),
  vfx=[props(*sum([DOOR(x, z, c, open=True) for x, z, c in YARD_DOORS[:4]], []))], look="DAY_COOL", lookOverrides=LATE, sfx=[{"type": "pop_b", "at": 4}])
S("stand", 75, "yard", [A("dauhu", 0, 0, 0, "angryFrown", faces=[(77, "smug")], talk=False)], wide(0, -4, side=3, dist=22, h=7, push=0.22),
  crowds=[crowd([-16, -26, 16, -10], 18, "water", 180, 0, 15, mood="happy", walk=1.0, walkDir=180, bothWays=False, **KIDS)], look="DAY_COOL", lookOverrides=LATE)
S("dark", 79, "yard", [A("dauhu", 0, 0, 0, "worried", faces=[(80, "nervous"), (81, "worried")], talk=False)], close(0, 0, side=-1.8, push=0.08), look="DUSK_MAGENTA", lookOverrides=DUSK,
  sfx=[{"type": "whoosh_air", "at": 0, "gain": -4}])
S("window", 82, "dusk", [A("dauhu", -14.2, -6, 40, "smug", clips=[("armsUp", 82)], y=1.2, talk=False)], cam([-15, 5.2, -6], [-6, 5.6, 4], push=0.15),
  vfx=[props(dict(shape="box", pos=[-16.8, 5.4, -6], size=[0.3, 3.0, 3.0], color="#f2efe9"), dict(shape="box", pos=[-16.75, 5.4, -6], size=[0.3, 2.6, 2.6], color="#2a3a4a"))], sfx=[whoosh()])
S("not_door", 84, "dusk", [A("dauhu", -14.2, -6, 40, "smug", y=1.2, faces=[(86, "bigHappy")])], cam([-14.5, 5.6, -6], [-9, 6.0, 0], push=0.1),
  vfx=[props(dict(shape="box", pos=[-16.8, 5.4, -6], size=[0.3, 3.0, 3.0], color="#f2efe9"), dict(shape="box", pos=[-16.75, 5.4, -6], size=[0.3, 2.6, 2.6], color="#2a3a4a"))])
S("fall", 87, "kitchen", [A("dauhu", -3.5, -4.0, 20, "scream", faces=[(89, "blank")], talk=False), BA(TX, TZ - 2.2, -30, "dotSmile", talk=False)],
  cam([-1.5, 3.6, -5.5], [6.5, 5.0, 7], push=0.15, shake=IMPACT(3)), vfx=[KIT(cups=2, lit=False)], sound="hit", sfx=[{"type": "whoosh_air", "at": 0}])

# ================================================================ 6. looking closely (lines 21-26)
dclose("look", 90, "worried", x=-3.5, z=-4.0, faces=[(92, "blank")], talk=False, vfx=[KIT(lit=False)], a={"look": [0.05, 0.03]})
table_shot("two_cups", 93, cups=2, lit=False, sfx=[pop(rel(94, 93)), pop(rel(95, 93)), pop(rel(96, 93))], push=0.2)
S("cake", 97, "kitchen", [], cam([TX + 1.2, 3.8, TZ - 0.2], [TX + 0.4, 5.0, TZ + 4.0], push=0.3), vfx=[KIT(lit=False)], sfx=[{"type": "bell_pop", "at": rel(99, 97)}])
S("photo", 101, "kitchen", [], cam([2.4, 7.4, -10.3], [1.8, 6.6, -4.0], push=0.35), vfx=[KIT(lit=False)], sfx=[{"type": "pop_soft", "at": 4}])
S("calendar", 104, "kitchen", [], cam([6.6, 7.4, -10.3], [5.6, 6.6, -3.5], push=0.35), vfx=[KIT(lit=False)], sfx=[{"type": "riser_fear", "at": 0, "gain": -8}, {"type": "pop_c", "at": rel(106, 104)}])
dclose("birthday", 108, "hollowShock", x=-3.5, z=-4.0, faces=[(110, "worried")], talk=[110, 110], whip=-8, vfx=[KIT(lit=False)], sound="hit")

# ================================================================ 7. sorry (lines 27-30)
S("sorry", 111, "kitchen", [A("dauhu", -1.6, -5.4, 40, "worried", faces=[(113, "nervous")], talk=[114, 115]), BA(0.6, -6.6, -40, "dotSmile", talk=False)],
  med(-0.5, -6.0, side=2, dist=11, push=0.18), vfx=[KIT(lit=False)])
S("pat", 116, "kitchen", [BA(0.4, -6.4, -50, "dotSmile", clips=[("reachForward", 117)], faces=[(118, "happyArcs")], talk=[119, 121]), A("dauhu", -1.2, -5.4, 40, "worried", faces=[(118, "blank")], talk=False)],
  cam([-0.4, 4.4, -6.0], [3.2, 5.2, 2.0], push=0.12), vfx=[KIT(lit=False)], sfx=[pop(rel(117, 116))])
dclose("understand", 122, "blank", x=-1.2, z=-5.4, faces=[(124, "worried")], side=-1.6, vfx=[KIT(lit=False)])
S("door_quiet", 124, "kitchen", [], cam([-9.5, 3.4, -10.5], [-6.5, 4.4, -3.5], push=0.25), vfx=[KIT(lit=False)])
S("too_long", 126, "kitchen", [A("dauhu", -2.6, -4.6, 40, "worried", look=[0.05, 0.04], talk=False), BA(TX, TZ - 2.2, -40, "dotSmile", talk=False)],
  med(-0.6, -5.4, side=-2.5, dist=12, push=0.2), vfx=[KIT(lit=False)])
S("door_glow", 129, "kitchen", [], cam([-9.5, 3.4, -10.5], [-5.0, 4.6, -1.0], push=0.2), vfx=[KIT(lit=False, door=True)], sfx=[{"type": "riser", "at": 0, "gain": -10}])

# ================================================================ 8. the birthday (lines 31-33)
S("stay", 132, "kitchen", [A("dauhu", DT[0], DT[1], 55, "happyArcs", talk=False), BA(BT[0], BT[1], -55, "bigHappy", talk=False)],
  cam([TX, 4.2, TZ], [TX + 0.8, 6.0, TZ + 15], push=0.15), vfx=[KIT()], sfx=[{"type": "bell_pop", "at": rel(134, 132)}])
dclose("sing", 135, "bigHappy", x=-1.2, z=-3.0, faces=[(136, "laugh")], side=1.4, vfx=[KIT()], sfx=[pop()])
bclose("story", 137, "happyArcs", faces=[(138, "neutralTalk"), (139, "laugh")], talk=[137, 139], clips=[("shrugOut", 138)], x=B1[0], z=B1[1])
S("laugh", 140, "kitchen", [A("dauhu", DT[0], DT[1], 40, "laugh", faces=[(141, "bigHappy")], talk=False)], close(DT[0], DT[1], side=-1.2, push=0.06), vfx=[KIT()], sfx=[pop(), pop(12)])
S("ate", 142, "kitchen", [A("dauhu", DT[0], DT[1], 55, "happyArcs", talk=False), BA(BT[0], BT[1], -55, "laugh", talk=False)],
  cam([TX, 4.2, TZ], [TX - 1.2, 6.0, TZ + 15], push=0.15), vfx=[KIT(eaten=True)], sfx=[pop()])
table_shot("tea_cold", 144, cups=2, eaten=True, push=0.15)

# ================================================================ 9. coda (lines 34-38)
S("leave", 146, "dusk", [A("dauhu", 0, -5, None, "happyArcs", clips=[WALK()], to=[0, -1], talk=False)], track([0, 4.4, -5], [2.5, 5.0, 4], [0, 0, 4]),
  vfx=[props(*DOOR(0, -6.5, "#8a5a34", open=True, glow=False))], crowds=TOWN(16, walk=0.3), sfx=[{"type": "transition", "at": 0}, CLICK(rel(147, 146))])
door_shot("morning", 150, "yard", "#3a6a4a", face="nervous", open=True, glow=False, sign="#f2efe9", side=5.5, crowds=SCHOOL(17))
S("normal", 153, "yard", [A("dauhu", 0, 1, 0, "bigHappy", clips=[("cheerLoop", 154)], talk=False)], wide(0, -8, side=-5, dist=24, h=8, push=0.25),
  vfx=[props(*sum([DOOR(x, z, c, open=False) for x, z, c in YARD_DOORS[:4]], []))], crowds=SCHOOL(18, "happy", 0.6), sfx=[{"type": "pop_b", "at": 4}])
S("sunday", 156, "dusk", [A("dauhu", -4.6, -1.6, None, "dotSmile", clips=[WALK()], to=[-2.2, -3.4], talk=False)], cam([-1.4, 3.9, -4.0], [4.2, 5.0, 9.5], push=0.15),
  vfx=[props(*DOOR(0, -5, "#8a5a34", open=False))], crowds=TOWN(19, walk=0.3), sfx=[{"type": "transition", "at": 0}, CLICK(rel(159, 156))])
S("hug", 159, "kitchen", [A("dauhu", -1.6, -5.4, 40, "bigHappy", talk=False), BA(0.6, -6.2, -40, "laugh", clips=[("shrugOut", 159)], talk=False)],
  med(-0.5, -5.8, side=2, dist=11, push=0.2), vfx=[KIT(cups=2, door=True)], sfx=[{"type": "bell_pop", "at": 2}])
S("no_magic", 161, "kitchen", [A("dauhu", DT[0], DT[1], 55, "happyArcs", talk=False), BA(BT[0], BT[1], -55, "dotSmile", talk=False)],
  cam([TX, 4.2, TZ], [TX + 0.8, 6.0, TZ + 15], push=0.15), vfx=[KIT(cups=2, candle=False)])
dclose("question", 163, "dotSmile", x=-3.5, z=-4.0, faces=[(165, "neutralTalk"), (166, "happyArcs")], side=0.6, whip=8, vfx=[KIT(candle=False)], sfx=[whoosh()])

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
story = {"audio": "audio/grandma-doors.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
