"""Writes story.json for 'Đám Mây Mưa Trên Đầu Tớ' (Ngày kì lạ 14, Đậu Hũ Đây).
usage: python projects/vn/rain-cloud/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (162 phrases, 120 s).
The cloud is the engine's personal rain cloud; it follows actor 0 of the shot. Its size is his mood."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

KIDS = dict(shirts=["#e5483c", "#3a7bd5", "#f2c94a", "#4dd6a8", "#f2efe9", "#8a4ad8"], legs=["#2a2a34", "#3a4a7a", "#1f1f26"])
def SCHOOL(seed=1, mood="calm", walk=0.3, area=(-16, -26, 16, -10), n=24, cheer=0.0):
    return [crowd(list(area), n, "water", 0, cheer, seed, mood=mood, walk=walk, walkDir=90, bothWays=True, **KIDS)]
SCENES.update({
    "home": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-2, 3, -5], "extent": 26}),
    "yard": dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=DAY, shadow={"focus": [0, 0, -6], "extent": 32}),
    "garden": dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=LATE, shadow={"focus": [0, 0, -6], "extent": 32}),
})
DRESS.pop("kitchen", None)

# ---------------------------------------------------------------- props
def CL(x, z, size=3.0, rain=0.6, dark=0.35, follow=0, lag=6, y=None, **kw):
    v = {"type": "cloud", "pos": [x, y if y is not None else 7.3 + (size - 3) * 0.35, z], "size": size, "rain": rain, "dark": dark, **kw}
    if follow is not None: v.update(follow=follow, lag=lag)
    return v
RAIN = lambda g=-13: {"type": "rain_light", "at": 0, "dur": "shot", "gain": g}
POUR = lambda g=-8: {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": g}
THUNDER = lambda at=0: {"type": "thunder", "at": at, "gain": -4}
def DOOR(x, z, color="#c8382c", frame="#f2efe9"):
    return [dict(shape="box", pos=[x - 1.5, 2.9, z], size=[0.3, 5.8, 0.5], color=frame), dict(shape="box", pos=[x + 1.5, 2.9, z], size=[0.3, 5.8, 0.5], color=frame),
            dict(shape="box", pos=[x, 5.95, z], size=[3.3, 0.4, 0.5], color=frame), dict(shape="box", pos=[x, 2.8, z], size=[2.7, 5.5, 0.18], color=color),
            dict(shape="cyl", pos=[x + 0.95, 2.8, z + 0.15], size=[0.13, 0.12], color="#d8b84a", rotX=90)]
def DESK(x, z, wet=False):
    it = [dict(shape="box", pos=[x, 2.6, z], size=[3.0, 0.2, 1.8], color="#c89a62")] + \
         [dict(shape="box", pos=[x + sx, 1.25, z + sz], size=[0.2, 2.5, 0.2], color="#6a6a74") for sx in (-1.3, 1.3) for sz in (-0.7, 0.7)]
    books = [("#3a7bd5", -0.8, 0.0), ("#e5483c", 0.1, 0.2), ("#f2c94a", 0.9, -0.1)]
    it += [dict(shape="box", pos=[x + bx, 2.78, z + bz], size=[0.8, 0.16, 1.0], color=c, rotY=12 * i) for i, (c, bx, bz) in enumerate(books)]
    if wet: it.append(dict(shape="box", pos=[x, 2.71, z], size=[2.8, 0.02, 1.6], color="#9ab8d8"))
    return it
def TABLE(x, z):
    return [dict(shape="box", pos=[x, 2.6, z], size=[3.0, 0.2, 2.0], color="#a87a48")] + \
           [dict(shape="box", pos=[x + sx, 1.25, z + sz], size=[0.25, 2.5, 0.25], color="#7a5632") for sx in (-1.3, 1.3) for sz in (-0.8, 0.8)]
def BOOK(x, y, z, scribble=True):
    it = [dict(shape="box", pos=[x, y, z], size=[1.6, 0.08, 1.1], color="#f4f1ea"), dict(shape="box", pos=[x - 0.82, y, z], size=[0.06, 0.1, 1.1], color="#3a7bd5")]
    if scribble: it += [dict(shape="box", pos=[x - 0.3 + 0.25 * k, y + 0.05, z - 0.2 + 0.15 * (k % 3)], size=[0.4, 0.02, 0.06], color=c, rotY=30 * k)
                        for k, c in enumerate(["#e5483c", "#f2c94a", "#4dd6a8", "#8a4ad8", "#e86a8a"])]
    return it
CRAYON = lambda x, y, z, c="#e5483c": dict(shape="cyl", pos=[x, y, z], size=[0.08, 0.6], color=c, rotZ=80)
def UMBRELLA(x, z, y=7.2):
    return [dict(shape="cyl", pos=[x, y, z], size=[1.9, 0.35], color="#3a7bd5"), dict(shape="cyl", pos=[x, y + 0.25, z], size=[1.2, 0.25], color="#3a7bd5"),
            dict(shape="cyl", pos=[x, y - 1.6, z], size=[0.06, 3.2], color="#2a2a34")]
def PAGE(x, y, z):
    """Na's drawing, standing upright toward the camera: Đậu Hũ smiling under a big sun, a scrawled line under it."""
    it = [dict(shape="box", pos=[x, y, z], size=[3.2, 2.4, 0.06], color="#f7f4ec"),
          dict(shape="cyl", pos=[x + 0.85, y + 0.6, z + 0.05], size=[0.5, 0.05], color="#f7c531", rotX=90)]
    it += [dict(shape="box", pos=[x + 0.85 + 0.75 * dx, y + 0.6 + 0.75 * dy, z + 0.05], size=[0.28, 0.07, 0.03], color="#f7c531", rotZ=r)
           for dx, dy, r in [(1, 0, 0), (-1, 0, 0), (0, 1, 90), (0, -1, 90), (0.7, 0.7, 45), (-0.7, 0.7, -45), (0.7, -0.7, -45), (-0.7, -0.7, 45)]]
    it += [dict(shape="box", pos=[x - 0.6, y + 0.35, z + 0.05], size=[0.5, 0.18, 0.03], color="#c9ced6"),            # hair
           dict(shape="box", pos=[x - 0.6, y + 0.07, z + 0.05], size=[0.44, 0.4, 0.03], color="#e8b994"),            # face
           dict(shape="box", pos=[x - 0.6, y - 0.03, z + 0.07], size=[0.22, 0.05, 0.02], color="#c8382c"),           # smile
           dict(shape="box", pos=[x - 0.6, y - 0.45, z + 0.05], size=[0.6, 0.5, 0.03], color="#16171b"),             # jacket
           dict(shape="box", pos=[x - 1.0, y - 0.45, z + 0.05], size=[0.16, 0.45, 0.03], color="#4dd6a8"),
           dict(shape="box", pos=[x - 0.2, y - 0.45, z + 0.05], size=[0.16, 0.45, 0.03], color="#4dd6a8")]
    it += [dict(shape="box", pos=[x - 1.0 + 0.42 * k, y - 0.95 + 0.04 * (k % 2), z + 0.05], size=[0.34, 0.06, 0.02], color="#e86a8a", rotZ=8 * (k % 2) - 4) for k in range(6)]
    return it
def POTF(x, z, bloom=False):
    it = [dict(shape="cyl", pos=[x, 0.6, z], size=[0.7, 1.2], color="#b0603a"), dict(shape="cyl", pos=[x, 1.22, z], size=[0.66, 0.06], color="#4a3020")]
    if bloom:
        it += [dict(shape="box", pos=[x, 2.0, z], size=[0.12, 1.6, 0.12], color="#3a9a4a"),
               dict(shape="box", pos=[x - 0.35, 1.7, z], size=[0.6, 0.12, 0.3], color="#4dbf5a", rotZ=25), dict(shape="box", pos=[x + 0.35, 1.9, z], size=[0.6, 0.12, 0.3], color="#4dbf5a", rotZ=-25)]
        it += [dict(shape="cyl", pos=[x + 0.32 * dx, 2.95 + 0.32 * dy, z + 0.05], size=[0.26, 0.08], color="#f07aa8", rotX=90) for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (0.7, 0.7), (-0.7, 0.7), (0.7, -0.7), (-0.7, -0.7)]]
        it.append(dict(shape="cyl", pos=[x, 2.95, z + 0.12], size=[0.22, 0.1], color="#f7c531", rotX=90))
    else:
        it += [dict(shape="box", pos=[x + 0.25, 1.75, z], size=[0.12, 1.1, 0.12], color="#8a8a3a", rotZ=-25),
               dict(shape="box", pos=[x + 0.75, 2.05, z], size=[0.12, 0.6, 0.12], color="#8a8a3a", rotZ=-80),
               dict(shape="cyl", pos=[x + 1.05, 1.7, z], size=[0.22, 0.25], color="#b08a6a"),
               dict(shape="box", pos=[x - 0.3, 1.35, z], size=[0.5, 0.1, 0.25], color="#9a9a4a", rotZ=-30)]
    return it
def RAINBOW(cx, cy, cz, R=3.2, n=17):
    it = []
    for b, c in enumerate(["#e5483c", "#f2913a", "#f7c531", "#4dbf5a", "#3a7bd5", "#8a4ad8"]):
        r = R - 0.26 * b
        for k in range(n):
            a = math.pi * k / (n - 1)
            it.append(dict(shape="box", pos=[cx + r * math.cos(a), cy + r * math.sin(a), cz], size=[0.27, 0.6 * r / R, 0.06], color=c, rotZ=math.degrees(a), glow=0.25))
    return it
import math
GRADE = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.0, 1.3, 0.04], color="#f4f1ea"), dict(shape="cyl", pos=[x + 0.2, y + 0.25, z + 0.04], size=[0.28, 0.03], color="#e02a20", rotX=90)]

# camera that keeps the face high and the cloud in frame
def CM(x, z, side=2.0, dist=12.5, push=0.18, **kw): return cam([x, 3.9, z], [x + side, 5.6, z + dist], push=push, **kw)
NA = lambda x, z, yaw=0, face="dotSmile", **kw: A("na", x, z, yaw, face, **kw)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **kw)
MOM = lambda x, z, yaw=0, face="dotSmile", **kw: A("me", x, z, yaw, face, **kw)

# ================================================================ 1. the hook (lines 1-3)
S("sunny", 0, "town", [A("dauhu", 0, 0, 0, "deadpan", faces=[(2, "worried")], look=[0, 0.05], talk=False)], CM(0, 0, side=3, push=0.25),
  vfx=[CL(0, 0, 3.0, 0.8)], crowds=TOWN(1, walk=0.5), sound="hit", sfx=[RAIN(-10)])
S("only_me", 2, "town", [A("dauhu", 0, 0, 20, "worried", talk=False, look=[0.02, 0.06])], close(0, 0, side=1.4, push=0.08, whip=8), vfx=[CL(0, 0, 3.0, 0.8)], crowds=TOWN(2), sfx=[whoosh(), RAIN(-10)])
S("cloud_close", 4, "town", [A("dauhu", 0, 0, 0, "nervous", talk=False)], cam([0, 6.8, 0], [2.2, 6.2, 7.5], push=0.25), vfx=[CL(0, 0, 3.0, 0.8, dark=0.4)], crowds=TOWN(3), sfx=[RAIN(-8), {"type": "drip", "at": 10}])
S("name", 9, "town", [A("dauhu", 0, 0, 15, "neutralTalk", faces=[(11, "nervous"), (14, "worried")])], CM(0, 0, side=-2), vfx=[CL(0, 0, 3.0, 0.6)], crowds=TOWN(4), sfx=[RAIN()])

# ================================================================ 2. the yell (lines 4-6)
S("na_draws", 15, "home", [NA(-3.2, -5.4, 35, "bigHappy", clips=[("castForward", 18)], faces=[(19, "happyArcs")])], med(-2.2, -5.4, side=2, dist=11, push=0.2),
  vfx=[props(*TABLE(-0.6, -5.4), *BOOK(-0.8, 2.74, -5.2), CRAYON(0.2, 2.78, -4.8))], sfx=[{"type": "transition", "at": 0}])
S("book_close", 19, "home", [], cam([-0.8, 2.8, -5.2], [0.4, 5.2, -2.2], push=0.3), vfx=[props(*TABLE(-0.6, -5.4), *BOOK(-0.8, 2.74, -5.2), CRAYON(0.2, 2.78, -4.8), CRAYON(0.0, 2.78, -5.6, "#4dd6a8"))], sfx=[pop()])
S("yell", 22, "home", [A("dauhu", -1.6, -3.4, 30, "angryTalk", clips=[("handUpQuick", 23)], talk=[22, 25]), NA(1.4, -5.0, -40, "hollowShock", faces=[(24, "worried")], talk=False)],
  med(-0.2, -4.2, side=2.5, dist=11, push=0.15, shake=IMPACT(rel(23, 22))), vfx=[props(*TABLE(2.6, -6.4), *BOOK(2.4, 2.74, -6.2))], sound="hit")
S("slam", 26, "home", [], cam([0, 3.4, -9.5], [1.4, 4.0, -3.5], push=0.1, shake=IMPACT(3)), vfx=[props(*DOOR(0, -10.2, "#8a5a34", "#5a3a24"))], sfx=[{"type": "click", "at": 0}, {"type": "pop_b", "at": 2, "gain": 2}])
S("pop", 27, "home", [A("dauhu", -2, -4, 25, "angryFrown", faces=[(28, "hollowShock")], look=[0, 0.07], talk=False)], CM(-2, -4, side=1.6, push=0.1),
  vfx=[CL(-2, -4, 3.0, 0.6, appear=rel(27, 27) + 3)], sfx=[pop(3), {"type": "bell_pop", "at": 6}, RAIN(-14)])

# ================================================================ 3. it follows (lines 7-9)
S("umbrella", 29, "town", [A("dauhu", 0, 0, 10, "smug", clips=[HELD("castUpBoth")], talk=False)], cam([0, 5.0, 0], [2.4, 6.0, 14], push=0.15),
  vfx=[props(*UMBRELLA(0, 0)), CL(0, 0, 2.6, 0.9, y=8.8, follow=None)], crowds=TOWN(5), sfx=[{"type": "pop_c", "at": 0}, RAIN(-11)])
S("under", 30, "town", [A("dauhu", 0, 0, 10, "smug", faces=[(31, "deadpan")], clips=[HELD("castUpBoth")], talk=False)], close(0, 0, side=1.4, push=0.08),
  vfx=[props(*UMBRELLA(0, 0)), CL(0, 0, 1.9, 0.8, y=6.0, follow=None)], crowds=TOWN(6), sfx=[whoosh(), RAIN(-10)])
S("run", 32, "town", [A("dauhu", 1, -9, None, "worried", clips=[RUN()], to=[1, 5], talk=False)], track([1, 4.4, -7], [3.5, 5.6, 4], [0, 0, 12]),
  vfx=[CL(1, -9, 2.8, 0.7, lag=3)], crowds=TOWN(7), sfx=[whoosh(), RAIN(-12)])
S("faster", 33, "town", [A("dauhu", -6, -2, None, "scream", clips=[RUN()], to=[6, -2], talk=False)], track([-5, 4.4, -2], [-4, 5.4, 9], [11, 0, 0]),
  vfx=[CL(-6, -2, 2.8, 0.7, lag=0)], crowds=TOWN(8), sfx=[whoosh(rel(34, 33)), RAIN(-12)])
S("classroom", 36, "yard", [A("dauhu", -1.4, -1.0, 25, "nervous", faces=[(38, "hollowShock")], look=[0.04, 0.05], talk=False)], med(0, -1.6, side=2.5, dist=12, push=0.2),
  vfx=[props(*DESK(1.4, -1.8)), CL(1.4, -1.8, 2.8, 1.0, follow=None, appear=rel(38, 36))], crowds=SCHOOL(9), sfx=[pop(rel(38, 36)), RAIN(-10)])
S("desk", 39, "yard", [], cam([1.4, 2.9, -1.8], [3.4, 5.6, 3.0], push=0.3), vfx=[props(*DESK(1.4, -1.8, wet=True)), CL(1.4, -1.8, 2.8, 1.2, follow=None)], crowds=SCHOOL(10), sfx=[RAIN(-7), {"type": "drip", "at": 6}, {"type": "splash", "at": 14, "gain": -8}])

# ================================================================ 4. bigger and bigger (lines 10-13)
S("class_laugh", 41, "yard", [], wide(0, -6, side=3, dist=17, h=6, push=0.2), crowds=[crowd([-9, -10, 9, -3], 22, "water", 0, 0.6, 11, mood="cheer", **KIDS)], sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -8}])
S("bin", 43, "yard", [BIN(0, -2, 10, "laugh", clips=[("castForward", 43)], faces=[(44, "smug"), (46, "laugh")], talk=[44, 46])], close(0, -2, side=-1.4, push=0.06, whip=-8), sfx=[whoosh(), pop(rel(46, 43))])
S("mad", 47, "yard", [A("dauhu", 0, 0, 15, "angryFrown", faces=[(48, "angryTalk")], talk=False, look=[0, 0.05])], CM(0, 0, side=2, push=0.12, shake=IMPACT(rel(50, 47))),
  vfx=[CL(0, 0, 2.8, 0.7, vanish=rel(48, 47), follow=None), CL(0, 0.2, 5.2, 1.0, dark=0.75, appear=rel(48, 47) + 4, follow=None)], crowds=SCHOOL(12), sfx=[THUNDER(rel(50, 47)), RAIN(-10)])
S("huge", 52, "yard", [A("dauhu", 0, 0, 0, "angryFrown", talk=False)], wide(0, -2, side=4, dist=22, h=7, push=0.25),
  vfx=[CL(0, 0, 8.5, 1.2, dark=0.85, pour=rel(54, 52), follow=None)], crowds=[crowd([-14, -16, 14, -6], 20, "water", 180, 0, 13, mood="panic", walk=1.0, walkDir=180, bothWays=False, run=True, **KIDS)],
  sound="hit", sfx=[THUNDER(2), POUR(-6), {"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -12}])

# ================================================================ 5. the rule (lines 14-19)
S("joke", 55, "yard", [A("dauhu", -1.8, -0.5, 35, "angryFrown", faces=[(58, "laugh")], talk=False), BIN(1.8, -1.2, -35, "bigHappy", clips=[("shrugOut", 56)], talk=[56, 57])],
  med(0, -0.8, side=2, dist=14, push=0.18), vfx=[CL(-1.8, -0.5, 4.2, 0.9, dark=0.6)], sfx=[RAIN(-10), pop(rel(58, 55))])
S("shrink", 59, "yard", [A("dauhu", 0, 0, 20, "laugh", faces=[(60, "hollowShock")], look=[0, 0.06], talk=False)], CM(0, 0, side=1.6, push=0.1),
  vfx=[CL(0, 0, 4.2, 0.9, dark=0.6, vanish=2, follow=None), CL(0, 0, 2.4, 0.5, appear=6, follow=None)], sfx=[{"type": "pop_soft_in", "at": 4}, RAIN(-14)])
S("mood", 61, "yard", [A("dauhu", 0, 0, 15, "nervous", faces=[(63, "neutralTalk"), (65, "bigHappy"), (67, "smug")])], close(0, 0, side=-1.5, push=0.08), vfx=[CL(0, 0, 2.6, 0.5)],
  sfx=[RAIN(-14), {"type": "bell_pop", "at": rel(65, 61)}])
S("fake", 68, "yard", [A("dauhu", 0, 0, 10, "laugh", faces=[(70, "bigHappy"), (71, "deadpan")], talk=False)], CM(0, 0, side=-1.8, push=0.12), vfx=[CL(0, 0, 2.8, 0.7)],
  sfx=[pop(), {"type": "pop_b", "at": rel(70, 68)}, RAIN(-12)])
S("think", 73, "town", [A("dauhu", 1, -5, None, "happyArcs", clips=[WALK()], to=[1, 1], faces=[(75, "bigHappy"), (77, "deadpan")], talk=False)], track([1, 4.2, -5], [3.4, 5.4, 6], [0, 0, 6]),
  vfx=[CL(1, -5, 2.8, 0.7, lag=4)], crowds=TOWN(14), sfx=[pop(rel(74, 73)), pop(rel(75, 73)), pop(rel(76, 73)), RAIN(-12)])

# ================================================================ 6. Na's present (lines 20-25)
S("na_door", 78, "dusk", [A("dauhu", 4.2, -3.4, None, "worried", clips=[WALK()], to=[2.6, 0.0], talk=False), NA(-1.2, -3.6, 20, "worried", look=[-0.02, -0.05], talk=False)],
  cam([1.0, 3.9, -2.0], [1.2, 5.4, 12.0], push=0.15), vfx=[CL(4.2, -3.4, 2.8, 0.6, lag=5, glow=0.1), props(*DOOR(-1.2, -5.6))], crowds=TOWN(15, walk=0.2), sfx=[{"type": "transition", "at": 0}, RAIN(-13)])
S("na_eyes", 80, "dusk", [NA(0, -2, 10, "worried", faces=[(81, "nervous")], look=[0, -0.04], talk=False)], close(0, -2, side=1.3, push=0.06), vfx=[props(*DOOR(0, -3.8))])
S("mom", 82, "home", [MOM(1.2, -5.2, -35, "dotSmile", faces=[(84, "happyArcs")], talk=[83, 85]), A("dauhu", -1.8, -3.8, 35, "worried", talk=False)],
  med(-0.3, -4.5, side=2, dist=13, push=0.18), vfx=[CL(-1.8, -3.8, 2.8, 0.6, follow=1)], sfx=[RAIN(-14)])
S("hand", 86, "home", [MOM(1.0, -4.8, -35, "happyArcs", clips=[("presentPlate", 86)], talk=False), A("dauhu", -1.4, -3.6, 35, "blank", talk=False)],
  close(-0.2, -4.2, side=1.6, push=0.08), vfx=[CL(-1.4, -3.6, 2.8, 0.6, follow=1), props(*BOOK(-0.1, 3.7, -3.9, scribble=False))], sfx=[pop()])
S("drawing", 88, "home", [], cam([0, 4.6, -6.0], [0.2, 4.8, -0.6], push=0.3), vfx=[props(*PAGE(0, 4.6, -6.0))], sfx=[{"type": "pop_soft", "at": 4}, {"type": "bell_pop", "at": rel(91, 88)}])
S("words", 93, "home", [], cam([-0.2, 4.0, -6.0], [-0.1, 4.2, -2.4], push=0.25), vfx=[props(*PAGE(0, 4.6, -6.0))], sfx=[{"type": "pop_soft_in", "at": rel(95, 93)}])
S("grades", 97, "home", [A("dauhu", -1.4, -4.0, 30, "angryTalk", clips=[("castForward", 98)], talk=False), MOM(2.2, -5.4, -40, "worried", talk=False), NA(0.8, -6.4, -20, "nervous", talk=False)],
  med(0.3, -5.0, side=1.2, dist=13, push=0.15), vfx=[props(*GRADE(0.3, 2.9, -3.2))], look="DUSK_MAGENTA", lookOverrides={"lights": {"hemi": {"sky": "#b8a0b8", "ground": "#5a4048", "intensity": 1.3}, "key": {"color": "#ffd8c8", "intensity": 2.2, "from": [0.5, 0.6, 0.7], "shadow": True}}},
  sfx=[{"type": "transition", "at": 0}, {"type": "pop_b", "at": rel(99, 97)}])
S("na_noticed", 100, "home", [NA(0, -4, 10, "worried", look=[0.03, 0.02], talk=False)], close(0, -4, side=-1.3, push=0.06))
S("pour", 102, "dusk", [A("dauhu", 0, 0, 10, "worried", faces=[(104, "nervous"), (106, "worried")], talk=False)], CM(0, 0, side=1.8, push=0.15),
  vfx=[CL(0, 0, 3.4, 1.0, dark=0.6, pour=0, glow=0.1, follow=None)], crowds=TOWN(16, walk=0.2), sound="hit", sfx=[POUR(-7)])
S("sorry_face", 106, "dusk", [A("dauhu", 0, 0, 25, "nervous", faces=[(107, "worried")], talk=False, look=[0, -0.04])], close(0, 0, side=-1.4, push=0.06),
  vfx=[CL(0, 0, 3.4, 1.0, dark=0.6, pour=0, glow=0.1, follow=None)], sfx=[POUR(-9)])

# ================================================================ 7. the flower pot (lines 26-32)
PX, PZ = 1.2, -3.4
S("garden", 108, "garden", [A("dauhu", -3.6, 0.4, None, "worried", clips=[WALK()], to=[-2.2, -1.6], talk=False), NA(0.2, -3.8, 30, "worried", clips=[HELD("presentPlate")], look=[0.02, -0.05], talk=False)],
  cam([-0.8, 3.8, -2.4], [1.2, 5.4, 12.0], push=0.18), vfx=[CL(-3.6, 0.4, 2.8, 0.6, lag=5), props(*POTF(PX, PZ))], sfx=[{"type": "transition", "at": 0}, RAIN(-14)])
S("cup", 111, "garden", [NA(0.2, -3.8, 30, "worried", clips=[HELD("presentPlate")], talk=False)], close(0.6, -3.6, side=1.4, push=0.08),
  vfx=[props(*POTF(PX, PZ), dict(shape="cyl", pos=[0.75, 3.55, -2.8], size=[0.22, 0.4], color="#3a7bd5"))], sfx=[{"type": "drip", "at": 8}])
S("wilted", 114, "garden", [], cam([PX + 0.4, 1.7, PZ], [PX + 1.0, 3.0, PZ + 4.6], push=0.3), vfx=[props(*POTF(PX, PZ))], sfx=[{"type": "pop_soft", "at": rel(116, 114)}])
S("water", 118, "garden", [A("dauhu", PX - 1.7, PZ + 0.6, 30, "worried", faces=[(120, "dotSmile")], talk=False), NA(PX + 1.6, PZ - 0.6, -40, "blank", talk=False)],
  med(PX, PZ, side=1.5, dist=13, push=0.2), vfx=[CL(PX + 0.2, PZ, 3.0, 1.0, follow=None), props(*POTF(PX, PZ))], sfx=[RAIN(-9), {"type": "splash", "at": rel(121, 118), "gain": -8}])
S("na_laugh", 123, "garden", [NA(PX + 1.6, PZ - 0.6, -10, "hollowShock", faces=[(124, "laugh")], talk=False)], close(PX + 1.6, PZ - 0.6, side=1.4, push=0.06, whip=8),
  vfx=[props(*POTF(PX, PZ))], sfx=[whoosh(), pop(rel(124, 123)), RAIN(-15)])
S("apology", 126, "garden", [A("dauhu", PX - 1.4, PZ + 0.9, 40, "worried", faces=[(128, "nervous")], y=-0.9, talk=[127, 129]), NA(PX + 1.4, PZ - 0.2, -40, "blank", faces=[(129, "worried")], talk=False)],
  cam([PX, 3.4, PZ + 0.3], [PX + 1.0, 4.6, PZ + 11], push=0.18), vfx=[CL(PX - 1.4, PZ + 0.9, 2.6, 0.4, follow=None, y=6.3), props(*POTF(PX + 3.4, PZ - 1.6))], sfx=[RAIN(-16)])
S("hug", 130, "garden", [A("dauhu", PX - 0.7, PZ + 0.6, 50, "happyArcs", y=-0.9, talk=False), NA(PX + 0.6, PZ + 0.1, -50, "bigHappy", clips=[("shrugOut", 130)], talk=False)],
  cam([PX, 3.5, PZ + 0.3], [PX - 1.2, 4.4, PZ + 9.5], push=0.2), vfx=[CL(PX - 0.7, PZ + 0.6, 2.2, 0.3, follow=None, y=6.0), props(*POTF(PX + 3.0, PZ - 1.6))], sfx=[{"type": "bell_pop", "at": 3}])
S("melt", 132, "garden", [A("dauhu", PX - 0.7, PZ + 0.6, 50, "happyArcs", y=-0.9, look=[0, 0.07], talk=False), NA(PX + 0.6, PZ + 0.1, -50, "bigHappy", look=[0, 0.07], talk=False)],
  cam([PX, 5.0, PZ + 0.3], [PX + 0.6, 4.6, PZ + 11], push=0.15), vfx=[CL(PX - 0.7, PZ + 0.6, 2.2, 0.0, follow=None, y=6.4, vanish=rel(134, 132))], sfx=[{"type": "pop_soft", "at": rel(133, 132)}, {"type": "pop_soft", "at": rel(134, 132)}])
S("rainbow", 135, "garden", [A("dauhu", PX - 0.7, PZ + 0.6, 50, "bigHappy", y=-0.9, look=[0, 0.07], talk=False), NA(PX + 0.6, PZ + 0.1, -50, "laugh", look=[0, 0.07], talk=False)],
  cam([PX, 5.6, PZ], [PX + 0.4, 5.0, PZ + 12.5], push=0.2), vfx=[props(*RAINBOW(PX, 5.4, PZ - 0.4, R=2.6))], sfx=[{"type": "riser_burst", "at": 0, "gain": -6}, {"type": "bell_pop", "at": 6}])

# ================================================================ 8. coda (lines 33-38)
S("morning", 138, "town", [A("dauhu", 1, -6, None, "bigHappy", clips=[WALK()], to=[1, 1], faces=[(140, "happyArcs")], look=[0, 0.05], talk=False)], track([1, 4.4, -6], [3.4, 5.6, 6], [0, 0, 7]),
  crowds=TOWN(17, walk=0.5), sfx=[{"type": "transition", "at": 0}])
S("tease", 142, "yard", [BIN(1.8, -1.2, -35, "smug", clips=[("castForward", 142)]), A("dauhu", -1.8, -0.5, 35, "dotSmile", faces=[(143, "laugh")], talk=False)],
  med(0, -0.8, side=-2, dist=14, push=0.18), crowds=SCHOOL(18), sfx=[pop(), pop(rel(143, 142))])
S("bloom", 144, "garden", [], cam([PX, 2.6, PZ], [PX + 1.0, 3.6, PZ + 5.2], push=0.3), vfx=[props(*POTF(PX, PZ, bloom=True))], sfx=[{"type": "bell_pop", "at": rel(145, 144)}, {"type": "riser_burst", "at": 0, "gain": -12}])
S("temper", 147, "yard", [A("dauhu", 0, 0, 15, "angryFrown", faces=[(150, "blank"), (151, "happyArcs")], look=[0, 0.0], talk=False)], close(0, 0, side=1.5, push=0.06), crowds=SCHOOL(19),
  sfx=[{"type": "pop_b", "at": 2}])
S("sky", 150, "yard", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 5, 6], "target": [0, 9, -20]}, {"u": 1, "pos": [0, 5, 6], "target": [0, 18, -20], "ease": "easeOutQuad"}]}, crowds=SCHOOL(20),
  sfx=[{"type": "whoosh_air", "at": 0, "gain": -6}])
S("sorry_stops", 152, "garden", [A("dauhu", -1.6, -1.0, 30, "happyArcs", talk=False), NA(1.4, -1.6, -30, "bigHappy", clips=[("wave", 154)], talk=False)],
  cam([0, 4.8, -1.4], [1.0, 5.4, 12], push=0.2), vfx=[props(*POTF(3.6, -3.2, bloom=True), *RAINBOW(0, 6.0, -6.5, R=4.4, n=21))], sfx=[{"type": "bell_pop", "at": rel(155, 152)}])
S("question", 157, "garden", [A("dauhu", 0, 0, 10, "dotSmile", faces=[(159, "neutralTalk"), (161, "happyArcs")])], close(0, 0, side=0.8, push=0.06, whip=8),
  vfx=[props(*POTF(2.6, -2.2, bloom=True))], sfx=[whoosh()])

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
story = {"audio": "audio/rain-cloud.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
