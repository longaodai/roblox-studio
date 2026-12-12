"""Writes story.json for 'Tớ Thấy Thanh Máu Trên Đầu Mọi Người' (Ngày kì lạ 16, Đậu Hũ Đây).
usage: python projects/vn/health-bars/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (146 phrases, 109.8 s).
A health bar (HP) is a props group over an actor's head: 10 notches, green / yellow / red by how many are lit."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

KIDS = dict(shirts=["#e5483c", "#3a7bd5", "#f2c94a", "#4dd6a8", "#f2efe9", "#8a4ad8"], legs=["#2a2a34", "#3a4a7a", "#1f1f26"])
def KIDCROWD(area, n, seed, mood="calm", cheer=0.0, facing=0, **kw): return crowd(list(area), n, "water", facing, cheer, seed, mood=mood, **KIDS, **kw)
EVENING_HOME = {"lights": {"hemi": {"sky": "#f0d8c0", "ground": "#7a5a48", "intensity": 1.45}, "key": {"color": "#ffd8a8", "intensity": 2.3, "from": [0.5, 0.6, 0.7], "shadow": True}}}
SCENES.update({
    "home": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-2, 3, -5], "extent": 26}),
    "eve": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=EVENING_HOME, shadow={"focus": [-2, 3, -5], "extent": 26}),
    "school": dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=DAY, shadow={"focus": [0, 0, -6], "extent": 32}),
})
DRESS.pop("kitchen", None)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **kw)
NA = lambda x, z, yaw=0, face="dotSmile", **kw: A("na", x, z, yaw, face, **kw)
MOM = lambda x, z, yaw=0, face="dotSmile", **kw: A("me", x, z, yaw, face, **kw)

# ---------------------------------------------------------------- the health bar
def HPITEMS(x, z, n, y=6.9, w=2.6, sparkle=False):
    col = "#4ade5a" if n >= 7 else "#f7c531" if n >= 4 else "#e5483c"
    it = [dict(shape="box", pos=[x, y, z], size=[w + 0.16, 0.5, 0.08], color="#f2efe9"), dict(shape="box", pos=[x, y, z + 0.03], size=[w, 0.36, 0.06], color="#1f1f26")]
    cw = w / 10
    it += [dict(shape="box", pos=[x - w / 2 + cw * (k + 0.5), y, z + 0.07], size=[cw * 0.82, 0.3, 0.04], color=col, glow=1.8 if sparkle else 0.5) for k in range(n)]
    it.append(dict(shape="box", pos=[x - w / 2 - 0.42, y, z + 0.07], size=[0.34, 0.34, 0.04], color="#e5483c", rotZ=45))     # the heart icon
    if sparkle:
        it += [dict(shape="box", pos=[x + 1.7 * math.cos(a), y + 0.9 * math.sin(a), z + 0.1], size=[0.16, 0.16, 0.04], color="#fff4a0", rotZ=45, glow=2.5)
               for a in [k * math.pi / 4 for k in range(8)]]
    return it
def HP(x, z, n, follow=None, **kw):
    v = props(*HPITEMS(x, z, n, **kw))
    if follow is not None: v["follow"] = follow
    return v
UP = lambda at=0: {"type": "bell_pop", "at": at}
DOWN = lambda at=0: {"type": "pop_soft", "at": at, "gain": -2}

# ---------------------------------------------------------------- props
BALL = lambda x, z, y=0.55: dict(shape="cyl", pos=[x, y, z], size=[0.55, 1.1], color="#f2efe9")
def GOAL(x=0, z=-13, w=8.0, h=4.2):
    return [dict(shape="box", pos=[x - w / 2, h / 2, z], size=[0.3, h, 0.3], color="#f2efe9"), dict(shape="box", pos=[x + w / 2, h / 2, z], size=[0.3, h, 0.3], color="#f2efe9"),
            dict(shape="box", pos=[x, h, z], size=[w + 0.3, 0.3, 0.3], color="#f2efe9"), dict(shape="box", pos=[x, h / 2, z - 1.6], size=[w, h, 0.05], color="#c9ced6")]
def TABLE(x, z, bowls=True, burnt=False):
    it = [dict(shape="box", pos=[x, 2.6, z], size=[4.4, 0.2, 2.2], color="#a87a48")] + \
         [dict(shape="box", pos=[x + sx, 1.25, z + sz], size=[0.25, 2.5, 0.25], color="#7a5632") for sx in (-1.9, 1.9) for sz in (-0.9, 0.9)]
    if bowls: it += [dict(shape="cyl", pos=[x - 1.2 + 1.2 * k, 2.85, z + 0.3 * (k % 2)], size=[0.35, 0.3], color="#f2efe9") for k in range(3)]
    if burnt: it += [dict(shape="cyl", pos=[x, 3.1, z - 0.3], size=[0.7, 0.8], color="#4a4a52"), dict(shape="cyl", pos=[x, 3.52, z - 0.3], size=[0.62, 0.06], color="#3a2a20")]
    return it
SINK = [dict(shape="box", pos=[4.0, 1.5, -9.4], size=[4.0, 3.0, 1.8], color="#d8dce2"), dict(shape="box", pos=[4.0, 3.05, -9.4], size=[3.2, 0.1, 1.3], color="#8a9aa8"),
        dict(shape="cyl", pos=[4.0, 3.6, -10.1], size=[0.08, 1.0], color="#b8bcc4")]
DISHES = [dict(shape="cyl", pos=[3.2 + 0.5 * k, 3.2 + 0.12 * k, -9.3], size=[0.4, 0.08], color="#f2efe9") for k in range(4)]
BASKET = [dict(shape="cyl", pos=[0, 0.8, 0], size=[0.9, 1.6], color="#c89a62"), dict(shape="box", pos=[0.1, 1.7, 0], size=[1.2, 0.4, 0.8], color="#7ab0e8", rotZ=10)]
def MOVE(items, dx, dz): return [{**i, "pos": [i["pos"][0] + dx, i["pos"][1], i["pos"][2] + dz]} for i in items]
BROOM = lambda x, z: [dict(shape="cyl", pos=[x, 2.6, z], size=[0.07, 4.2], color="#a87a48", rotZ=20), dict(shape="box", pos=[x + 0.75, 0.35, z], size=[1.1, 0.6, 0.3], color="#d8b84a", rotZ=20)]
PLANT = lambda x, z: [dict(shape="cyl", pos=[x, 0.6, z], size=[0.6, 1.2], color="#b0603a"), dict(shape="cyl", pos=[x, 1.9, z], size=[0.9, 1.4], color="#3a9a4a")]
CUP = lambda x, y, z: dict(shape="cyl", pos=[x, y, z], size=[0.22, 0.45], color="#9ad0f0")
PEN = lambda x, y, z: dict(shape="cyl", pos=[x, y, z], size=[0.07, 0.7], color="#3a7bd5", rotZ=80)
BUN = lambda x, y, z: dict(shape="cyl", pos=[x, y, z], size=[0.4, 0.4], color="#f4e2b8")
DOOR = [dict(shape="box", pos=[-9.5, 2.9, -10.4], size=[3.3, 5.8, 0.3], color="#5a3a24"), dict(shape="box", pos=[-9.5, 2.8, -10.2], size=[2.7, 5.5, 0.12], color="#f2e2c0", glow=0.4)]

# ================================================================ 1. the hook (lines 1-3)
S("bars", 0, "town", [A("dauhu", 0, 0, 0, "hollowShock", faces=[(3, "worried")], look=[0, 0.06], talk=False), BIN(-3.4, -3.5, 20, "bigHappy", talk=False), MOM(3.6, -4.0, -20, "dotSmile", talk=False),
                      NA(-1.6, -6.5, 10, "laugh", talk=False)],
  cam([0, 4.6, -2.0], [1.2, 5.6, 11], push=0.25), vfx=[HP(0, 0, 8), HP(-3.4, -3.5, 10), HP(3.6, -4.0, 3), HP(-1.6, -6.5, 9)], crowds=TOWN(1, walk=0.3), sound="hit",
  sfx=[{"type": "loading_soft", "at": 0, "gain": -8}, UP(6)])
S("game", 4, "town", [A("dauhu", 0, 0, 0, "nervous", talk=False)], cam([0, 5.0, 0], [0.6, 5.2, 5.5 + 1.8], push=0.25), vfx=[HP(0, 0, 8)], crowds=TOWN(2), sfx=[{"type": "loading_anim", "at": 0, "gain": -8}])
S("legend", 6, "town", [], cam([0, 6.6, 0], [0, 6.6, 7.5], push=0.15), vfx=[props(*HPITEMS(-0.2, 0, 10, y=7.6), *HPITEMS(-0.2, 0, 2, y=5.6))], crowds=TOWN(3), sfx=[UP(0), DOWN(rel(9, 6))])
S("name", 12, "town", [A("dauhu", 0, 0, 15, "neutralTalk", faces=[(14, "smug")])], close(0, 0, side=-1.4, push=0.08), vfx=[HP(0, 0, 8)], crowds=TOWN(4), sfx=[pop()])

# ================================================================ 2. small things (lines 4-10)
S("goal", 16, "school", [BIN(0, 0, 0, "laugh", clips=[("cheerLoop", 16)], talk=False)], cam([0, 4.4, 0], [1.6, 5.6, 11], push=0.2), vfx=[HP(0, 0, 10), props(*GOAL(0, -9))],
  crowds=[KIDCROWD((-14, -22, 14, -12), 18, 5, mood="cheer", cheer=0.6)], sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -10}, UP(rel(17, 16))])
S("trip", 19, "school", [BIN(0, 0, 0, "scream", faces=[(21, "worried")], y=-1.0, clips=[("armsUp", 19)], talk=False)], cam([0, 3.6, 0], [1.6, 5.0, 10.5], push=0.2, shake=IMPACT(4)),
  vfx=[HP(0, 0, 5, y=5.9)], crowds=[KIDCROWD((-14, -16, 14, -8), 18, 6, mood="cheer", cheer=0.3)], sound="hit", sfx=[DOWN(rel(21, 19))])
S("help", 23, "school", [A("dauhu", -1.6, 0, 50, "dotSmile", clips=[HELD("reachForward")], talk=False), BIN(1.0, -0.4, -50, "worried", y=-1.0, faces=[(25, "dotSmile")], talk=False)],
  med(-0.3, -0.2, side=1.6, dist=12, push=0.18), vfx=[HP(1.0, -0.4, 6, y=5.9), HP(-1.6, 0, 8)], sfx=[UP(rel(25, 23))])
S("realize", 27, "school", [A("dauhu", 0, 0, 15, "blank", faces=[(28, "happyArcs"), (30, "bigHappy")], look=[0, 0.05])], close(0, 0, side=1.4, push=0.08), vfx=[HP(0, 0, 8)])
S("tour", 31, "school", [A("dauhu", 1, -6, None, "bigHappy", clips=[WALK()], to=[1, 1], talk=False)], track([1, 4.4, -6], [3.4, 5.6, 5], [0, 0, 7]), vfx=[HP(1, -6, 9, follow=0)],
  crowds=[KIDCROWD((-14, -22, 14, -10), 22, 7, walk=0.4, walkDir=90, bothWays=True)], sfx=[pop(), pop(14)])
S("pen", 37, "school", [A("dauhu", -1.4, 0, 45, "happyArcs", clips=[("presentPlate", 37)], talk=False), BIN(1.4, -0.4, -45, "blank", faces=[(38, "bigHappy")], talk=False)],
  med(0, -0.2, side=1.6, dist=11, push=0.18), vfx=[HP(1.4, -0.4, 7), props(PEN(0.1, 3.1, 0.6))], sfx=[UP(rel(38, 37))])
S("bun", 39, "school", [A("dauhu", -1.4, 0, 45, "happyArcs", clips=[("presentPlate", 39)], talk=False), NA(1.4, -0.4, -45, "blank", faces=[(40, "laugh")], talk=False)],
  med(0, -0.2, side=-1.6, dist=11, push=0.18), vfx=[HP(1.4, -0.4, 8), props(BUN(0.1, 3.1, 0.6))], sfx=[UP(rel(40, 39))])
S("tell_na", 41, "home", [A("dauhu", -1.6, -4.0, 40, "bigHappy", clips=[("shrugOut", 42)], talk=[42, 43]), NA(1.2, -4.6, -40, "happyArcs", faces=[(45, "laugh")], talk=False)],
  med(-0.2, -4.3, side=1.6, dist=12, push=0.18), vfx=[HP(1.2, -4.6, 10, sparkle=True), HP(-1.6, -4.0, 9)], sfx=[{"type": "transition", "at": 0}, UP(rel(45, 41)), {"type": "riser_burst", "at": rel(45, 41), "gain": -12}])

# ================================================================ 3. Mom (lines 11-16)
S("mom_home", 47, "eve", [MOM(-7.6, -8.6, 30, "dotSmile", clips=[WALK()], to=[-6.0, -6.6], talk=False), A("dauhu", -2.8, -4.4, -40, "happyArcs", faces=[(49, "hollowShock")], talk=False)],
  cam([-5.0, 4.0, -6.8], [-1.0, 5.2, 4.0], push=0.2), vfx=[props(*DOOR), HP(-7.6, -8.6, 1, follow=0)], sfx=[{"type": "click", "at": 0}, {"type": "riser_fear", "at": rel(49, 47), "gain": -8}])
S("red", 50, "eve", [MOM(-6.0, -6.6, 20, "dotSmile", talk=False)], cam([-6.0, 5.0, -6.6], [-5.4, 5.2, -1.2 + 1.8], push=0.25), vfx=[HP(-6.0, -6.6, 1)], sound="hit", sfx=[DOWN(rel(53, 50))])
S("smile", 54, "eve", [MOM(-6.0, -6.6, 20, "happyArcs", faces=[(56, "dotSmile")], talk=[55, 57])], cam([-6.0, 4.9, -6.6], [-4.6, 5.4, 1.4], push=0.08), vfx=[HP(-6.0, -6.6, 1)])
S("no_move", 58, "eve", [A("dauhu", -2.8, -4.4, -30, "worried", faces=[(60, "nervous")], look=[-0.04, 0.03], talk=False)], close(-2.8, -4.4, side=-1.4, push=0.06), vfx=[HP(-2.8, -4.4, 8)])
S("cook", 62, "eve", [MOM(0, -7.4, 0, "deadpan", clips=[HELD("presentPlate")], talk=False)], med(0, -7.4, side=2, dist=10, push=0.15), vfx=[HP(0, -7.4, 1), props(*TABLE(0, -5.6, bowls=False, burnt=False))], sfx=[{"type": "hiss", "at": 0, "gain": -14}])
S("dishes", 64, "eve", [MOM(4.0, -7.6, 75, "deadpan", clips=[HELD("presentPlate")], talk=False)], cam([4.0, 4.6, -7.8], [8.6, 5.4, -3.6], push=0.15), vfx=[HP(4.0, -7.6, 1, y=6.7), props(*SINK, *DISHES)],
  sfx=[{"type": "drip", "at": 3}, {"type": "click", "at": 10}])
S("laundry", 65, "eve", [MOM(-4.0, -6.0, 20, "blank", clips=[HELD("presentPlate")], talk=False)], med(-4.0, -6.0, side=-2, dist=10, push=0.15), vfx=[HP(-4.0, -6.0, 1), props(*MOVE(BASKET, -2.6, -5.0))])
S("dropping", 66, "eve", [MOM(-4.0, -6.0, 20, "deadpan", look=[0, -0.04], talk=False)], cam([-4.0, 5.0, -6.0], [-3.4, 5.2, -0.6 + 1.8], push=0.3), vfx=[HP(-4.0, -6.0, 1)], sfx=[DOWN(4), DOWN(14)])
S("every_day", 69, "eve", [A("dauhu", -1, -4, 20, "blank", faces=[(70, "worried"), (72, "nervous")], look=[-0.05, 0.02], talk=False)], close(-1, -4, side=1.4, push=0.06), vfx=[HP(-1, -4, 6)])

# ================================================================ 4. Operation Heal Mom (lines 17-21)
S("panic", 75, "eve", [A("dauhu", -1, -4, 15, "scream", faces=[(76, "worried")], talk=False)], close(-1, -4, side=-1.2, push=0.1, whip=8, shake=TREMBLE(0, 16)), vfx=[HP(-1, -4, 5)], sfx=[whoosh(), {"type": "riser_fear", "at": 0, "gain": -10}])
S("meeting", 78, "eve", [A("dauhu", -1.2, -4.0, 50, "angryTalk", talk=[78, 79]), NA(1.0, -4.4, -50, "nervous", faces=[(79, "angryFrown")], talk=False)],
  cam([-0.1, 4.2, -4.2], [0.8, 5.0, 4.6], push=0.15), sfx=[{"type": "pop_b", "at": 0}])
S("operation", 80, "eve", [A("dauhu", -1.2, -4.0, 25, "smug", clips=[("armsUp", 81)], faces=[(82, "bigHappy")], talk=False), NA(1.0, -4.4, -25, "smug", clips=[("armsUp", 81)], faces=[(82, "laugh")], talk=False)],
  med(-0.1, -4.2, side=1.4, dist=12, push=0.2), sound="hit", sfx=[{"type": "riser_burst", "at": 0, "gain": -6}])
S("sweep", 83, "home", [A("dauhu", -2.0, -4.0, 30, "angryFrown", clips=[HELD("reachForward")], faces=[(85, "smug")], talk=False), NA(3.0, -6.4, -30, "bigHappy", clips=[HELD("presentPlate")], talk=False)],
  med(0.4, -5.0, side=2, dist=13, push=0.18), vfx=[props(*BROOM(-1.2, -3.0), *PLANT(4.4, -6.0), CUP(3.6, 3.4, -5.6))], sfx=[{"type": "bell_pop", "at": 0}, whoosh(8), {"type": "drip", "at": rel(86, 83)}])
S("burnt", 87, "home", [A("dauhu", -0.4, -3.6, 20, "smug", faces=[(88, "nervous")], talk=False)], med(0, -4.8, side=1.5, dist=10, push=0.18), vfx=[props(*TABLE(0.6, -5.8, bowls=False, burnt=True))],
  sfx=[{"type": "hiss", "at": 0, "gain": -10}, {"type": "pop_c", "at": rel(88, 87)}])

# ================================================================ 5. healing (lines 22-27)
MX, MZ = 1.0, -5.0
S("mom_eyes", 89, "eve", [MOM(-6.0, -6.6, 30, "hollowShock", faces=[(91, "bigHappy")], talk=False)], cam([-6.0, 5.2, -6.6], [-4.4, 5.8, 3.0], push=0.12), vfx=[props(*DOOR), HP(-6.0, -6.6, 1)],
  sfx=[{"type": "click", "at": 0}, pop(rel(91, 89))])
S("notch1", 92, "eve", [MOM(-6.0, -6.6, 30, "bigHappy", talk=False)], cam([-6.0, 5.0, -6.6], [-5.4, 5.2, -1.2 + 1.8], push=0.2), vfx=[HP(-6.0, -6.6, 2)], sfx=[UP(4)])
S("eats", 94, "eve", [MOM(MX, MZ, 20, "deadpan", faces=[(96, "laugh")], talk=False), A("dauhu", MX - 3.0, MZ + 1.2, 50, "nervous", faces=[(96, "laugh")], talk=False)],
  med(MX - 1.2, MZ, side=1.4, dist=13, push=0.18), vfx=[HP(MX, MZ, 3), props(*TABLE(MX + 0.4, MZ - 2.2, bowls=True))], sfx=[UP(rel(97, 94)), pop(rel(96, 94))])
S("care", 98, "eve", [MOM(MX, MZ, 10, "happyArcs", talk=False), NA(MX + 0.8, MZ - 1.6, -10, "bigHappy", clips=[("castForward", 98)], talk=False),
                      A("dauhu", MX - 2.4, MZ + 1.2, 50, "happyArcs", clips=[("presentPlate", 100)], talk=False)],
  med(MX - 0.8, MZ, side=1.6, dist=13, push=0.18), vfx=[HP(MX, MZ, 4), props(CUP(MX - 1.3, 3.4, MZ + 1.9))], sfx=[pop(4), pop(12), UP(rel(101, 98))])
S("notch_up", 102, "eve", [MOM(MX, MZ, 10, "happyArcs", talk=False)], cam([MX, 5.0, MZ], [MX + 0.6, 5.2, MZ + 5.4 + 1.8], push=0.2), vfx=[HP(MX, MZ, 6)], sfx=[UP(0), UP(rel(103, 102))])
S("not_full", 105, "eve", [MOM(MX, MZ, 10, "dotSmile", talk=False), A("dauhu", MX - 2.4, MZ + 1.2, 40, "worried", look=[0.03, 0.06], talk=False)],
  med(MX - 1.0, MZ, side=1.4, dist=12, push=0.2), vfx=[HP(MX, MZ, 8)], sfx=[{"type": "clock_tick", "at": 0, "dur": 1.2, "gain": -10}])

# ================================================================ 6. full (lines 28-32)
S("hug", 107, "eve", [A("dauhu", MX - 1.2, MZ + 0.6, 55, "worried", faces=[(109, "happyArcs")], talk=[110, 111]), MOM(MX + 0.4, MZ, -50, "dotSmile", faces=[(111, "hollowShock")], talk=False)],
  cam([MX - 0.4, 4.4, MZ + 0.3], [MX + 0.6, 5.0, MZ + 9.0], push=0.15), vfx=[HP(MX + 0.4, MZ, 8)], sfx=[{"type": "bell_pop", "at": rel(109, 107)}])
S("full", 112, "eve", [MOM(MX + 0.4, MZ, -10, "bigHappy", look=[0, 0.04], talk=False)], cam([MX + 0.4, 5.0, MZ], [MX + 1.0, 5.2, MZ + 5.6 + 1.8], push=0.25), vfx=[HP(MX + 0.4, MZ, 10)],
  sound="hit", sfx=[{"type": "riser_burst", "at": 0, "gain": -4}, UP(4)])
S("level_up", 116, "eve", [MOM(MX + 0.4, MZ, -10, "laugh", clips=[("armsUp", 116)], talk=False)], cam([MX + 0.4, 5.8, MZ], [MX + 1.4, 5.8, MZ + 9.5], push=0.2), vfx=[HP(MX + 0.4, MZ, 10, sparkle=True)],
  sfx=[{"type": "money", "at": 2, "gain": -4}, {"type": "bell_pop", "at": rel(118, 116)}])
S("group", 119, "eve", [MOM(MX, MZ, 0, "laugh", clips=[("shrugOut", 119)], talk=False), A("dauhu", MX - 1.6, MZ + 0.7, 30, "bigHappy", talk=False), NA(MX + 1.6, MZ + 0.6, -30, "laugh", talk=False)],
  med(MX, MZ, side=1.2, dist=12, push=0.18), vfx=[HP(MX, MZ, 10, sparkle=True)], sfx=[{"type": "bell_pop", "at": 3}])
S("mine", 121, "eve", [A("dauhu", MX - 1.6, MZ + 0.7, 20, "blank", faces=[(123, "bigHappy")], look=[0, 0.08], talk=False)], cam([MX - 1.6, 5.8, MZ + 0.7], [MX - 0.6, 5.6, MZ + 8.6], push=0.15),
  vfx=[HP(MX - 1.6, MZ + 0.7, 10, sparkle=True)], sfx=[UP(rel(123, 121)), {"type": "riser_burst", "at": rel(123, 121), "gain": -12}])

# ================================================================ 7. coda (lines 33-37)
S("gone", 125, "home", [A("dauhu", -1, -4, 15, "blank", look=[0, 0.08], faces=[(128, "worried")], talk=False)], cam([-1, 4.4, -4], [0.2, 5.4, 6.5], push=0.15), sfx=[{"type": "transition", "at": 0}])
S("ok", 130, "home", [A("dauhu", -1, -4, 15, "dotSmile", faces=[(131, "happyArcs")])], close(-1, -4, side=-1.3, push=0.06), sfx=[pop()])
S("sink", 133, "eve", [MOM(4.6, -7.6, -55, "happyArcs", clips=[HELD("presentPlate")], talk=False), A("dauhu", 2.2, -7.2, 60, "bigHappy", clips=[HELD("presentPlate")], talk=False),
                       NA(6.6, -6.2, -40, "bigHappy", clips=[("castForward", 136)], talk=False)],
  cam([4.2, 4.4, -7.0], [3.6, 5.4, 3.4], push=0.18), vfx=[props(*SINK, *DISHES)], sfx=[{"type": "drip", "at": 4}, pop(rel(136, 133))])
S("mom_smile", 137, "eve", [MOM(0, -5, 10, "dotSmile", faces=[(139, "happyArcs"), (141, "laugh")], talk=False)], close(0, -5, side=1.3, push=0.06), sfx=[{"type": "bell_pop", "at": rel(139, 137)}])
S("question", 142, "home", [A("dauhu", 0, -3, 10, "dotSmile", faces=[(143, "neutralTalk"), (145, "happyArcs")])], close(0, -3, side=0.8, push=0.06, whip=8), sfx=[whoosh()])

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
story = {"audio": "audio/health-bars.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
