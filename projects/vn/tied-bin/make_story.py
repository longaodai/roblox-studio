"""Writes story.json for 'Bị Trói Chung Với Bin' (Ngày kì lạ 15, Đậu Hũ Đây).
usage: python projects/vn/tied-bin/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (166 phrases, 119.5 s).
The glowing rope is a props box drawn hand to hand between the two actors (ROPE)."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

KIDS = dict(shirts=["#e5483c", "#3a7bd5", "#f2c94a", "#4dd6a8", "#f2efe9", "#8a4ad8"], legs=["#2a2a34", "#3a4a7a", "#1f1f26"])
def KIDCROWD(area, n, seed, mood="cheer", cheer=0.6, facing=0, **kw): return crowd(list(area), n, "water", facing, cheer, seed, mood=mood, **KIDS, **kw)
NIGHT_HOME = {"lights": {"hemi": {"sky": "#6a78a8", "ground": "#2a2630", "intensity": 1.0}, "key": {"color": "#b8c8ff", "intensity": 1.4, "from": [0.5, 0.6, 0.7], "shadow": True}}}
EVENING_HOME = {"lights": {"hemi": {"sky": "#f0d8c0", "ground": "#7a5a48", "intensity": 1.45}, "key": {"color": "#ffd8a8", "intensity": 2.3, "from": [0.5, 0.6, 0.7], "shadow": True}}}
SCENES.update({
    "home": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=EVENING_HOME, shadow={"focus": [-2, 3, -5], "extent": 26}),
    "binhome": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=NIGHT_HOME, shadow={"focus": [-2, 3, -5], "extent": 26}),
    "pitch": dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=DAY, shadow={"focus": [0, 0, -6], "extent": 32}),
    "pitchlate": dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=LATE, shadow={"focus": [0, 0, -6], "extent": 32}),
})
DRESS.pop("kitchen", None)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **kw)
NA = lambda x, z, yaw=0, face="dotSmile", **kw: A("na", x, z, yaw, face, **kw)
MOM = lambda x, z, yaw=0, face="dotSmile", **kw: A("me", x, z, yaw, face, **kw)

# ---------------------------------------------------------------- props
def ROPE(a, b, y=2.7, reach=1.05, follow=None, glow=1.8):
    """a glowing rope from the hand of the actor standing at a to the hand of the one at b (x, z)."""
    dx, dz = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dz) or 1
    ha = (a[0] + dx / d * reach, a[1] + dz / d * reach); hb = (b[0] - dx / d * reach, b[1] - dz / d * reach)
    L = max(0.2, math.hypot(hb[0] - ha[0], hb[1] - ha[1]))
    it = [dict(shape="box", pos=[(ha[0] + hb[0]) / 2, y, (ha[1] + hb[1]) / 2], size=[L, 0.14, 0.14], color="#7ff0ff", glow=glow, rotY=-math.degrees(math.atan2(dz, dx)))]
    it += [dict(shape="cyl", pos=[h[0], y, h[1]], size=[0.32, 0.3], color="#bff8ff", glow=glow) for h in (ha, hb)]
    v = props(*it)
    if follow is not None: v["follow"] = follow
    return v
BALL = lambda x, z, y=0.55: dict(shape="cyl", pos=[x, y, z], size=[0.55, 1.1], color="#f2efe9")
BALLDOT = lambda x, z, y=0.55: dict(shape="cyl", pos=[x, y, z + 0.56], size=[0.2, 0.04], color="#1f1f26", rotX=90)
def GOAL(x=0, z=-13, w=8.0, h=4.2):
    return [dict(shape="box", pos=[x - w / 2, h / 2, z], size=[0.3, h, 0.3], color="#f2efe9"), dict(shape="box", pos=[x + w / 2, h / 2, z], size=[0.3, h, 0.3], color="#f2efe9"),
            dict(shape="box", pos=[x, h, z], size=[w + 0.3, 0.3, 0.3], color="#f2efe9"), dict(shape="box", pos=[x, h / 2, z - 1.6], size=[w, h, 0.05], color="#c9ced6")]
def SCISSORS(x, y, z):
    return [dict(shape="box", pos=[x, y, z], size=[1.4, 0.1, 0.12], color="#b8bcc4", rotZ=18), dict(shape="box", pos=[x, y, z], size=[1.4, 0.1, 0.12], color="#b8bcc4", rotZ=-18),
            dict(shape="cyl", pos=[x - 0.75, y + 0.25, z], size=[0.2, 0.1], color="#e5483c", rotX=90), dict(shape="cyl", pos=[x - 0.75, y - 0.25, z], size=[0.2, 0.1], color="#e5483c", rotX=90)]
def CERTS(y=6.9, z=-10.35):
    it = []
    for k in range(8):
        x = -6.5 + 1.7 * (k % 4) + (0.8 if k >= 4 else 0); yy = y + (1.3 if k < 4 else -0.1)
        it += [dict(shape="box", pos=[x, yy, z], size=[1.3, 1.0, 0.06], color="#d8b84a"), dict(shape="box", pos=[x, yy, z + 0.04], size=[1.1, 0.8, 0.04], color="#f4f1ea"),
               dict(shape="cyl", pos=[x, yy + 0.05, z + 0.08], size=[0.18, 0.03], color="#1f1f26", rotX=90)]
    return it
WINDOW = [dict(shape="box", pos=[2.5, 6.6, -10.4], size=[4.0, 3.2, 0.08], color="#5a4a3a"), dict(shape="box", pos=[2.5, 6.6, -10.33], size=[3.6, 2.8, 0.06], color="#1a2448"),
          dict(shape="cyl", pos=[3.4, 7.3, -10.28], size=[0.45, 0.05], color="#fff2c0", rotX=90, glow=2.0),
          dict(shape="box", pos=[2.5, 6.6, -10.28], size=[0.12, 2.8, 0.05], color="#5a4a3a"), dict(shape="box", pos=[2.5, 6.6, -10.28], size=[3.6, 0.12, 0.05], color="#5a4a3a")]
def TABLE(x, z):
    return [dict(shape="box", pos=[x, 2.6, z], size=[4.4, 0.2, 2.2], color="#a87a48")] + \
           [dict(shape="box", pos=[x + sx, 1.25, z + sz], size=[0.25, 2.5, 0.25], color="#7a5632") for sx in (-1.9, 1.9) for sz in (-0.9, 0.9)] + \
           [dict(shape="cyl", pos=[x - 1.5 + 1.0 * k, 2.85, z + 0.3 * (k % 2)], size=[0.35, 0.3], color="#f2efe9") for k in range(4)] + \
           [dict(shape="cyl", pos=[x, 2.9, z - 0.3], size=[0.6, 0.35], color="#e8a040")]
def BANNER(x, y, z):
    it = [dict(shape="box", pos=[x, y, z], size=[5.0, 1.8, 0.08], color="#c8382c")]
    it += [dict(shape="box", pos=[x + 1.3, y, z + 0.06], size=[0.32, 1.3, 0.04], color="#f7c531"), dict(shape="box", pos=[x + 1.15, y + 0.5, z + 0.06], size=[0.4, 0.22, 0.04], color="#f7c531", rotZ=35),
           dict(shape="box", pos=[x + 1.3, y - 0.62, z + 0.06], size=[0.8, 0.18, 0.04], color="#f7c531")]
    W_ = "#f2efe9"
    it += [dict(shape="box", pos=[x - 1.75, y, z + 0.06], size=[0.2, 1.2, 0.04], color=W_)]                                     # B
    it += [dict(shape="box", pos=[x - 1.5, y + dy, z + 0.06], size=[0.5, 0.16, 0.04], color=W_) for dy in (0.52, 0, -0.52)]
    it += [dict(shape="box", pos=[x - 1.25, y + dy, z + 0.06], size=[0.18, 0.5, 0.04], color=W_) for dy in (0.26, -0.26)]
    it += [dict(shape="box", pos=[x - 0.75, y, z + 0.06], size=[0.2, 1.2, 0.04], color=W_)]                                     # I
    it += [dict(shape="box", pos=[x + dx, y, z + 0.06], size=[0.2, 1.2, 0.04], color=W_) for dx in (-0.35, 0.25)]              # N
    it.append(dict(shape="box", pos=[x - 0.05, y, z + 0.06], size=[1.32, 0.2, 0.04], color="#f2efe9", rotZ=-63))
    return it
FLASH = lambda x, y, z: dict(shape="cyl", pos=[x, y, z], size=[3.0, 0.2], color="#fffbe8", glow=4.0, rotX=90)
CHEER = lambda g=-9: {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": g}

# ================================================================ 1. the hook (lines 1-3)
A0, B0 = (-2.4, 0.0), (2.4, -0.4)
S("tied", 0, "town", [A("dauhu", *A0, 25, "angryFrown", clips=[HELD("reachForward")], talk=False), BIN(*B0, -25, "angryFrown", clips=[HELD("reachForward")], talk=False)],
  cam([0, 2.6, -0.2], [1.2, 4.2, 11.5], push=0.25), vfx=[ROPE(A0, B0)], crowds=TOWN(1), sound="hit", sfx=[{"type": "riser_burst", "at": 0, "gain": -10}])
S("rope", 3, "town", [A("dauhu", *A0, 25, "angryFrown", talk=False), BIN(*B0, -25, "angryFrown", talk=False)], cam([0, 2.8, -0.2], [0.8, 3.6, 5.2], push=0.3), vfx=[ROPE(A0, B0)],
  crowds=TOWN(2), sfx=[{"type": "hiss", "at": 0, "gain": -14}])
S("apart", 6, "town", [A("dauhu", -1.0, 0, None, "smug", clips=[WALK()], to=[-3.6, 0.2], talk=False), BIN(1.0, -0.4, None, "smug", clips=[WALK()], to=[3.6, -0.6], talk=False)],
  wide(0, -1, side=2, dist=18, h=6, push=0.2), vfx=[ROPE((-3.6, 0.2), (3.6, -0.6))], crowds=TOWN(3), sfx=[{"type": "pop_b", "at": rel(8, 6)}])
S("crash", 10, "town", [A("dauhu", -0.75, 0, 50, "scream", talk=False), BIN(0.75, -0.2, -50, "scream", talk=False)], close(0, -0.1, side=1.2, push=0.06, whip=8, shake=IMPACT(1)),
  vfx=[ROPE((-0.75, 0), (0.75, -0.2), reach=0.4)], crowds=TOWN(4), sound="hit", sfx=[whoosh(), {"type": "pop_b", "at": 1, "gain": 3}])
S("name", 13, "town", [A("dauhu", 0, 0, 15, "neutralTalk", faces=[(14, "deadpan")])], close(0, 0, side=-1.4, push=0.08), crowds=TOWN(5), sfx=[pop()])
S("fight", 15, "pitch", [A("dauhu", -1.6, 0, 70, "angryFrown", clips=[("reachForward", 16)], talk=False), BIN(1.6, -0.2, -70, "angryFrown", clips=[("reachForward", 16)], talk=False)],
  med(0, -0.2, side=2, dist=12, push=0.2), vfx=[props(BALL(0, -0.1, 2.9))], crowds=[KIDCROWD((-14, -24, 14, -14), 14, 6, mood="calm", cheer=0.0, walk=0.3, walkDir=90, bothWays=True)],
  sfx=[{"type": "transition", "at": 0}])
S("flash", 18, "pitch", [A("dauhu", -1.6, 0, 70, "hollowShock", talk=False), BIN(1.6, -0.2, -70, "hollowShock", talk=False)], med(0, -0.2, side=2, dist=12, push=0.1, shake=TREMBLE(0, 20)),
  vfx=[props(FLASH(0, 2.9, 0.4))], sfx=[{"type": "riser_burst", "at": 0, "gain": -4}])

# ================================================================ 2. stuck (lines 4-7)
A1, B1 = (-1.7, 0.0), (1.7, -0.3)
S("wake", 20, "pitch", [A("dauhu", *A1, 30, "hollowShock", faces=[(22, "worried")], look=[0.02, -0.05], talk=False), BIN(*B1, -30, "blank", faces=[(23, "hollowShock")], look=[-0.02, -0.05], talk=False)],
  med(0, -0.2, side=-1.5, dist=11, push=0.2), vfx=[ROPE(A1, B1)], sfx=[{"type": "bell_pop", "at": rel(22, 20)}])
S("tug", 25, "pitch", [A("dauhu", -2.2, 0, -40, "angryFrown", clips=[HELD("reachForward")], talk=False), BIN(2.2, -0.3, 40, "angryFrown", clips=[HELD("reachForward")], talk=False)],
  med(0, -0.2, side=1.5, dist=12, push=0.15, shake=TREMBLE(0, 30)), vfx=[ROPE((-2.2, 0), (2.2, -0.3))], sfx=[whoosh(), whoosh(rel(26, 25))])
S("scissors", 27, "pitch", [], cam([0, 2.8, -0.15], [0.6, 3.4, 4.6], push=0.2), vfx=[ROPE(A1, B1), props(*SCISSORS(0.1, 2.9, 0.1))],
  sfx=[{"type": "click", "at": 4}, {"type": "click", "at": 10}, {"type": "pop_c", "at": rel(28, 27)}])
S("street", 29, "town", [A("dauhu", -2.0, 0, 30, "angryTalk", clips=[("castForward", 29)], talk=[29, 29]), BIN(2.0, -0.3, -30, "angryTalk", clips=[("castForward", 30)], talk=[30, 31])],
  med(0, -0.2, side=1.5, dist=13, push=0.2), vfx=[ROPE((-2.0, 0), (2.0, -0.3))], crowds=TOWN(7), sfx=[pop(), pop(rel(30, 29))])
S("tugwar", 32, "town", [A("dauhu", -2.4, 0, -50, "scream", clips=[HELD("reachForward")], talk=False), BIN(2.4, -0.3, 50, "angryFrown", clips=[HELD("reachForward")], talk=False)],
  wide(0, -1, side=3, dist=17, h=6, push=0.2, shake=TREMBLE(0, 30)), vfx=[ROPE((-2.4, 0), (2.4, -0.3))], crowds=TOWN(8), sfx=[whoosh()])

# ================================================================ 3. the pitch (lines 7-10)
DS, BS = (-4.2, 1.0), (-1.4, 0.2)
S("watch", 34, "pitchlate", [A("dauhu", *DS, 35, "deadpan", y=-0.9, talk=False), BIN(*BS, -10, "smug", talk=False)], cam([-2.6, 3.2, 0.2], [2.2, 4.8, 11.5], push=0.2),
  vfx=[ROPE(DS, BS), props(*GOAL(), BALL(0.6, 0.6), BALLDOT(0.6, 0.6))], sfx=[{"type": "clock_tick", "at": 0, "dur": 1.5, "gain": -8}])
S("miss", 39, "pitchlate", [BIN(0, 0, 180, "angryFrown", clips=[("castForward", 39)], talk=False)], cam([0, 2.6, -9], [3.5, 6.2, 9.5], push=0.15),
  vfx=[props(*GOAL(), BALL(5.2, -13.2, 1.2))], sfx=[{"type": "pop_b", "at": 2}, {"type": "click", "at": 8}])
S("laugh", 40, "pitchlate", [A("dauhu", *DS, 35, "laugh", y=-0.9, clips=[("cheerLoop", 40)], talk=False)], close(*DS, side=1.3, push=0.06, whip=8), sfx=[whoosh(), pop(4)])
S("try", 41, "pitchlate", [BIN(*BS, -40, "angryTalk", clips=[("castForward", 42)], talk=[42, 43]), A("dauhu", *DS, 35, "smug", y=-0.9, talk=False)],
  med(-2.8, 0.6, side=2, dist=11, push=0.18), vfx=[ROPE(DS, BS)])
S("dmiss", 44, "pitchlate", [A("dauhu", 0, 0, 180, "smug", clips=[("castForward", 44)], faces=[(45, "deadpan")], talk=False)], cam([0, 2.6, -9], [-3.5, 6.2, 9.5], push=0.15),
  vfx=[props(*GOAL(), BALL(-6.2, -12.8, 0.8))], sfx=[{"type": "pop_b", "at": 2}, {"type": "pop_soft", "at": rel(45, 44)}])
S("both_laugh", 46, "pitchlate", [A("dauhu", -1.1, 0, 40, "deadpan", faces=[(47, "laugh")], talk=False), BIN(1.1, -0.3, -40, "laugh", clips=[("cheerLoop", 46)], talk=False)],
  cam([0, 4.4, -0.2], [0.6, 5.0, 9.5], push=0.15), vfx=[ROPE((-1.1, 0), (1.1, -0.3))], sfx=[pop(), {"type": "bell_pop", "at": rel(48, 46)}])

# ================================================================ 4. dinner and Bin's house (lines 11-16)
S("dinner", 50, "home", [MOM(-3.4, -7.2, 20, "happyArcs", talk=False), NA(0.6, -7.4, -10, "bigHappy", talk=False), A("dauhu", -2.6, -3.4, 30, "deadpan", talk=False), BIN(0.2, -3.6, -20, "nervous", talk=False)],
  med(-1.2, -5.2, side=1.5, dist=14, push=0.18), vfx=[props(*TABLE(-1.2, -5.6)), ROPE((-2.6, -3.4), (0.2, -3.6))], sfx=[{"type": "transition", "at": 0}, pop(rel(53, 50))])
S("na_asks", 56, "home", [NA(0.6, -7.4, -10, "bigHappy", faces=[(58, "happyArcs")], talk=[57, 58])], close(0.6, -7.4, side=-1.3, push=0.06), vfx=[props(*TABLE(-1.2, -5.6))], sfx=[pop()])
S("not_friend", 59, "home", [A("dauhu", -2.6, -3.4, 25, "angryTalk", talk=[59, 60], faces=[(60, "nervous")]), BIN(0.2, -3.6, -25, "blank", faces=[(60, "worried")], talk=False)],
  med(-1.2, -3.6, side=1.5, dist=11, push=0.15), vfx=[ROPE((-2.6, -3.4), (0.2, -3.6))], sfx=[whoosh()])
S("walk", 61, "dusk", [A("dauhu", -1.3, -6, None, "deadpan", clips=[WALK()], to=[-1.3, 0], talk=False), BIN(1.3, -6.3, None, "dotSmile", clips=[WALK()], to=[1.3, -0.3], talk=False)],
  track([0, 4.2, -6], [2.2, 5.0, 5], [0, 0, 6]), vfx=[ROPE((-1.3, -6), (1.3, -6.3), follow=0)], crowds=TOWN(9, walk=0.2), sfx=[{"type": "transition", "at": 0}])
S("dark", 65, "binhome", [A("dauhu", -1.4, -4.0, 30, "worried", look=[0.03, 0.02], talk=False), BIN(1.2, -4.4, -20, "blank", talk=False)], med(-0.1, -4.2, side=1.5, dist=13, push=0.2),
  vfx=[ROPE((-1.4, -4.0), (1.2, -4.4))], sound="hit", sfx=[{"type": "click", "at": 2}])
S("parents", 67, "binhome", [BIN(1.2, -4.4, -15, "neutralTalk", faces=[(69, "worried"), (71, "nervous")], talk=[68, 72])], close(1.2, -4.4, side=-1.3, push=0.06))
S("certs", 73, "binhome", [], cam([-3.6, 7.4, -10.3], [-2.6, 6.4, -3.0], push=0.3), vfx=[props(*CERTS())], sfx=[{"type": "pop_soft", "at": 4}, {"type": "pop_soft", "at": 12}])
S("nobody", 76, "binhome", [A("dauhu", -1.4, -6.0, 10, "worried", look=[0.02, 0.07], talk=False)], cam([-1.4, 5.4, -6.0], [-0.2, 5.6, 2.6], push=0.15), vfx=[props(*CERTS())])

# ================================================================ 5. why Bin teases (lines 17-22)
S("who", 79, "binhome", [A("dauhu", -1.4, -4.0, 35, "worried", talk=[80, 81]), BIN(1.2, -4.4, -35, "blank", clips=[("shrugOut", 82)], faces=[(83, "deadpan")], talk=[83, 83])],
  med(-0.1, -4.2, side=1.5, dist=11, push=0.18), vfx=[ROPE((-1.4, -4.0), (1.2, -4.4))])
S("alone", 84, "pitchlate", [BIN(0, -1, 10, "deadpan", faces=[(88, "worried")], talk=False)], wide(0, -4, side=3, dist=20, h=6, push=0.25), vfx=[props(*GOAL(), BALL(1.2, -0.4), BALLDOT(1.2, -0.4))],
  look="DUSK_MAGENTA", lookOverrides=DUSK, sfx=[{"type": "transition", "at": 0}, {"type": "whoosh_air", "at": 0, "gain": -10}])
S("tease", 91, "pitch", [BIN(1.4, -0.8, -30, "smug", clips=[("castForward", 91)], faces=[(93, "worried")], talk=False), A("dauhu", -1.6, 0, 30, "angryFrown", talk=False)],
  med(0, -0.4, side=1.5, dist=12, push=0.15), sfx=[pop()])
S("bin_eyes", 93, "pitchlate", [BIN(0, 0, 10, "worried", faces=[(95, "nervous")], look=[0, -0.04], talk=False)], close(0, 0, side=1.3, push=0.06), look="DUSK_MAGENTA", lookOverrides=DUSK)
S("window", 96, "binhome", [A("dauhu", 1.2, -8.0, 160, "dotSmile", y=-0.9, talk=False), BIN(3.8, -8.2, 200, "happyArcs", y=-0.9, talk=False)],
  cam([2.5, 4.8, -9.0], [2.2, 5.6, 1.5], push=0.15), vfx=[props(*WINDOW), ROPE((1.2, -8.0), (3.8, -8.2), y=1.8)], sfx=[{"type": "transition", "at": 0}])
S("final", 100, "binhome", [BIN(3.0, -7.0, 30, "bigHappy", y=-0.9, faces=[(102, "happyArcs"), (104, "worried")], talk=[100, 105])], close(3.0, -7.0, side=-1.3, h=4.0, ty=3.9, push=0.06), vfx=[props(*WINDOW)])
S("quiet", 106, "binhome", [A("dauhu", 0.6, -7.0, 30, "worried", y=-0.9, look=[0.04, 0], talk=False)], close(0.6, -7.0, side=1.3, h=4.0, ty=3.9, push=0.06), vfx=[props(*WINDOW)])

# ================================================================ 6. the rope is gone (lines 23-24)
S("morning", 107, "home", [A("dauhu", -2, -4, 25, "blank", faces=[(109, "hollowShock")], look=[0, -0.06], talk=False)], cam([-2, 3.6, -4], [-0.2, 5.0, 7.5], push=0.15),
  sfx=[{"type": "bell_pop", "at": 0}, {"type": "pop_soft_in", "at": rel(109, 107)}])
S("wrist", 109, "home", [A("dauhu", -2, -4, 25, "hollowShock", talk=False)], cam([-1.0, 2.8, -3.6], [0.2, 3.6, 1.2], push=0.25), sfx=[{"type": "whoosh_air", "at": 0, "gain": -6}])
S("empty", 111, "home", [A("dauhu", -2, -4, 25, "happyArcs", faces=[(113, "blank"), (114, "worried")], talk=False)], close(-2, -4, side=-1.4, push=0.06))

# ================================================================ 7. the final (lines 25-31)
S("final_walk", 116, "pitch", [BIN(0, -2, None, "nervous", clips=[WALK()], to=[0, 2], talk=False)], wide(0, -2, side=-3, dist=22, h=7, push=0.25), vfx=[props(*GOAL(0, -16))],
  crowds=[KIDCROWD((-16, 14, 16, 18), 3, 10, mood="calm", cheer=0.0, facing=180)], sfx=[{"type": "transition", "at": 0}, {"type": "whoosh_air", "at": 0, "gain": -10}])
STANDS = lambda seed, n=30, cheer=0.7: [KIDCROWD((-12, -14, 12, -5), n, seed, mood="cheer", cheer=cheer)]
S("shout", 120, "pitch", [A("dauhu", 0, -1.2, 0, "angryTalk", clips=[("armsUp", 123)], faces=[(123, "bigHappy")], talk=[123, 124])], cam([0, 4.4, -1.2], [1.4, 5.4, 9.5], push=0.2),
  crowds=STANDS(11, 6, 0.2), sfx=[{"type": "riser", "at": 0, "gain": -10}])
S("reveal", 125, "pitch", [A("dauhu", 0, -1, 0, "bigHappy", clips=[("cheerLoop", 125)], talk=False), NA(-2.6, -1.6, 15, "laugh", clips=[("cheerLoop", 126)], talk=False),
                           MOM(2.6, -1.8, -15, "bigHappy", clips=[("wave", 127)], talk=False)], wide(0, -5, side=2, dist=17, h=6, push=0.2),
  crowds=STANDS(12), sound="hit", sfx=[CHEER(-6)])
S("banner", 130, "pitch", [A("dauhu", -1.8, -1.2, 10, "bigHappy", clips=[HELD("castUpBoth")], talk=False), NA(1.8, -1.4, -10, "laugh", clips=[HELD("castUpBoth")], talk=False)],
  cam([0, 5.6, -1.3], [0.8, 5.8, 10.5], push=0.2), vfx=[props(*BANNER(0, 7.6, -1.2))], crowds=STANDS(13), sfx=[CHEER(-8), {"type": "bell_pop", "at": rel(133, 130)}])
S("freeze", 134, "pitch", [BIN(0, 0, 0, "hollowShock", faces=[(136, "blank"), (137, "worried")], look=[0, 0.06], talk=False)], close(0, 0, side=1.3, push=0.05),
  sfx=[{"type": "clock_tick", "at": rel(136, 134), "dur": 1.0, "gain": -6}])
S("run_up", 138, "pitch", [BIN(0, 6, None, "angryFrown", clips=[RUN()], to=[0, 0.8], talk=False)], cam([0, 3.4, -1], [3.2, 4.4, -9], push=0.1), vfx=[props(*GOAL(0, -16), BALL(0, -0.2), BALLDOT(0, -0.2))],
  sfx=[whoosh()])
S("goal", 141, "pitch", [], cam([0.8, 2.2, -16.5], [5.0, 3.2, -6.0], push=0.3, shake=IMPACT(2)), vfx=[props(*GOAL(0, -16), BALL(1.6, -17.2, 1.4))], sound="hit", sfx=[{"type": "pop_b", "at": 0, "gain": 3}, CHEER(-4)])
S("jump", 142, "pitch", [A("dauhu", 0, -1, 0, "laugh", clips=[("cheerLoop", 142)], talk=False), NA(-2.6, -1.6, 15, "bigHappy", clips=[("cheerLoop", 142)], talk=False),
                         MOM(2.6, -1.8, -15, "laugh", clips=[("armsUp", 142)], talk=False)], wide(0, -5, side=-2, dist=16, h=6, push=0.2), crowds=STANDS(14, cheer=1.0), sfx=[CHEER(-5), {"type": "riser_burst", "at": 0, "gain": -10}])

# ================================================================ 8. the hand (lines 32-36)
S("runs_over", 144, "pitch", [BIN(4, -6, None, "bigHappy", clips=[RUN()], to=[1.3, -0.6], talk=False), A("dauhu", -1.3, 0, 30, "bigHappy", talk=False)], med(0, -1.2, side=2, dist=13, push=0.2),
  crowds=STANDS(15, cheer=0.4), sfx=[whoosh()])
S("hand", 147, "pitch", [BIN(1.3, -0.4, -45, "happyArcs", clips=[HELD("reachForward")], talk=False), A("dauhu", -1.3, 0, 45, "blank", clips=[("reachForward", 150)], faces=[(150, "happyArcs")], talk=False)],
  cam([0, 3.0, -0.2], [0.8, 4.0, 6.5], push=0.25), crowds=STANDS(16, cheer=0.3), sfx=[{"type": "pop_soft", "at": rel(148, 147)}, {"type": "bell_pop", "at": rel(151, 147)}])
S("argue", 152, "pitch", [A("dauhu", -1.3, 0, 35, "angryTalk", talk=[153, 154]), BIN(1.3, -0.3, -35, "angryTalk", talk=[154, 154])], med(0, -0.2, side=1.5, dist=11, push=0.18), sfx=[pop(), pop(8)])
S("play", 155, "pitchlate", [A("dauhu", -3, 4, None, "laugh", clips=[RUN()], to=[-1.5, -4], talk=False), BIN(1.5, 4.5, None, "bigHappy", clips=[RUN()], to=[2.5, -3.5], talk=False)],
  cam([0, 3.6, -2], [0, 4.8, -14], push=0.1), vfx=[props(*GOAL(0, 10), BALL(0.4, -1.2), BALLDOT(0.4, -1.2))], sfx=[whoosh(), {"type": "pop_b", "at": 14}])
S("unseen", 158, "pitchlate", [A("dauhu", -1.2, -2, 25, "happyArcs", talk=False), BIN(1.2, -2.3, -25, "happyArcs", talk=False)], wide(0, -3, side=1, dist=20, h=5, push=0.25),
  vfx=[ROPE((-1.2, -2), (1.2, -2.3), glow=0.6), props(BALL(2.2, -1.4), BALLDOT(2.2, -1.4))], look="DUSK_MAGENTA", lookOverrides=DUSK, sfx=[{"type": "riser", "at": 0, "gain": -14}])
S("question", 161, "pitch", [A("dauhu", 0, 0, 10, "dotSmile", faces=[(163, "neutralTalk"), (165, "happyArcs")])], close(0, 0, side=0.8, push=0.06, whip=8), sfx=[whoosh()])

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
story = {"audio": "audio/tied-bin.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
