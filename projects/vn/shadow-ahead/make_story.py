"""Writes story.json for 'Bóng Đi Trước Chủ Một Phút' (Vietnamese narration, Đậu Hũ Đây).
usage: python projects/vn/shadow-ahead/make_story.py   (run from the studio folder)
Helpers (looks, cameras, actors, props, sounds) come from _helpers.py (copied from ..\\RobloxStudio's liar-hair).
Cues: P(line, prefix) = the first caption phrase of script line `line` starting with `prefix` (words.json = phrases).
Shadows are dark doubles of each person (cast keys *_sh) standing a step AHEAD of them and acting first;
Đậu Hũ's shadow is the only one that lags BEHIND him."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- shadows and crowds
DK, SKIN_SH = "#2a2640", "#433d5c"
SHC = dict(hairs=[DK], shirts=[DK, "#363050"], legs=[DK], skins=[SKIN_SH])
KIDS = dict(shirts=["#e5483c", "#3a7bd5", "#f2c94a", "#4dd6a8", "#f2efe9", "#8a4ad8"], legs=["#2a2a34", "#3a4a7a", "#1f1f26"])
def SHADOWS(area, n, facing=0, seed=1, cheer=0, **kw): return crowd(area, n, "water", facing, cheer, seed, **SHC, **kw)
def PEOPLE(area, n, facing=0, seed=1, cheer=0, **kw): return crowd(area, n, "fire", facing, cheer, seed, **kw)
def SCHOOL(seed=1, mood="laugh", walk=0.5, run=False):
    w = dict(mood=mood, walk=walk, walkDir=180, bothWays=False, run=run, **KIDS)
    return [crowd([-10, -40, 10, -12], 26, "water", 180, 0, seed, **w), crowd([-12, -70, 12, -42], 20, "water", 180, 0, seed + 3, **w)]

def ROCK(x, z): return [dict(shape="box", pos=[x, 0.35, z], size=[1.0, 0.7, 0.8], color="#8a8e94", rotY=25), dict(shape="box", pos=[x + 0.3, 0.25, z + 0.3], size=[0.6, 0.5, 0.5], color="#9aa0a6", rotY=-10)]
def SHUTTLE(x, y, z): return [dict(shape="cyl", pos=[x, y, z], size=[0.22, 0.25], color="#e5483c", rotZ=60), dict(shape="cyl", pos=[x + 0.25, y + 0.15, z], size=[0.3, 0.45], color="#f2efe9", rotZ=60)]
POLE_X, POLE_Z, DECK = 7.0, -9.0, 6.0
def POLE(drum=True):
    it = [dict(shape="cyl", pos=[POLE_X, DECK / 2, POLE_Z], size=[0.35, DECK], color="#7a4a2a"),
          dict(shape="box", pos=[POLE_X, DECK - 0.15, POLE_Z], size=[3.4, 0.3, 3.0], color="#8a5a34"),
          dict(shape="box", pos=[POLE_X, DECK + 4.4, POLE_Z - 1.2], size=[0.25, 8.8, 0.25], color="#7a4a2a")] + \
         [dict(shape="cyl", pos=[POLE_X + dx, DECK + 7.6 + dy, POLE_Z - 1.2], size=[0.5, 0.9], color=c, glow=1.5)
          for dx, dy, c in [(-1.1, 0, "#ff6a4a"), (1.1, 0.3, "#ffcf5a"), (0, 1.0, "#ff9a3c")]] + \
         [dict(shape="box", pos=[POLE_X - 0.6 + 0.3 * k, 0.9 + 0.95 * k, POLE_Z + 0.4], size=[0.9, 0.12, 0.25], color="#5a3a22") for k in range(6)]   # foot rungs
    if drum: it += [dict(shape="cyl", pos=[POLE_X + 1.0, DECK + 1.0, POLE_Z - 0.6], size=[1.05, 1.5], color="#c8302a", rotZ=90, glow=0.12),
                    dict(shape="cyl", pos=[POLE_X + 0.23, DECK + 1.0, POLE_Z - 0.6], size=[0.95, 0.04], color="#f2e6c8", rotZ=90)]
    return it
FALLEN = [dict(shape="cyl", pos=[-3 + 2.3 * k, 0.4, -6 - (k % 3) * 2.5], size=[0.45, 0.8], color=["#ff9a3c", "#ffcf5a", "#ff6a4a"][k % 3], rotZ=80 + 7 * k, glow=0.9) for k in range(7)]
STALL_DOWN = [dict(shape="box", pos=[-9, 0.9, -9], size=[4.2, 1.6, 2.6], color="#7a5a3c", rotZ=78, rotY=20), dict(shape="box", pos=[-6.8, 0.4, -9.5], size=[5.2, 0.35, 3.4], color="#c8382c", rotZ=12, rotY=30)] + \
             [dict(shape="cyl", pos=[-7 + 0.8 * k, 0.25, -7.5 + 0.4 * (k % 2)], size=[0.3, 0.3], color="#f2c94a") for k in range(5)]

SCENES.update({
    "kitchen": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "fairDusk": dict(set="tabletPlaza", look="DUSK_MAGENTA", lookOverrides=DUSK, shadow={"focus": [0, 0, -6], "extent": 34}),
})
DRESS.update({"fairDusk": FAIR_DRESS, "plaza": STALLS})
def cface(x, z, side=2.5, dist=12.5, h=5.4, ty=4.4, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.6, dist=8.0, h=4.8, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
TICK = lambda at=0: {"type": "clock_tick", "at": at, "dur": 1.6, "gain": -6}
PANIC = {"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -7}
CHEER = {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -8}
FAIR_PEOPLE = lambda seed=1, mood="cheer", cheer=0.3, walk=0.2, run=False: FAIR(seed, mood, cheer, walk, run)
def FAIR_SH(seed=1, mood="calm", walk=0.2, run=False, facing=0, n=1.0):
    w = dict(mood=mood, walk=walk, walkDir=90, bothWays=True, run=run)
    return [SHADOWS([-20, -26, -4, -9], int(22 * n), facing + 20, seed, **w), SHADOWS([4, -26, 20, -9], int(22 * n), facing - 20, seed + 3, **w)]
RUNAWAY = lambda seed=1: dict(mood="scream", walk=1.0, walkDir=180, bothWays=False, run=True, speed=0.5)

# ================================================================ 1. the world (lines 1-5)
c = P(1, "Ở")
S("world", c, "aerial", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 190, 60], "target": [0, 0, -260]}, {"u": 1, "pos": [0, 160, 20], "target": [0, 0, -260], "ease": "linear"}]},
  sound="whoosh", dress=False)
c = P(1, "cái")
S("ahead", c, "town", [A("dauhu_sh", 1.2, -2, 0, "happyArcs", clips=[WALK()], to=[1.2, 1], talk=False), A("dauhu", -1.0, -7, 0, "neutralTalk", clips=[WALK()], to=[-1.0, -3], talk=False)],
  track([0, 4.2, -5], [3.5, 5.5, 10], [0, 0, 3]), crowds=TOWN(1), sfx=[whoosh(), {"type": "bell_pop", "at": 4, "gain": -4}])
c = P(1, "bạn một")
S("oneminute", c, "town", [A("dauhu_sh", 0, -3, 10, "smug", talk=False)], close(0, -3, push=0.06, whip=8), crowds=TOWN(2), sfx=[TICK(), whoosh()])
c = P(2, "Nhìn")
S("look", c, "town", [A("dauhu", -1.4, -3, 30, "worried", look=[0.05, 0], faces=[(P(2, "biết"), "smug")]), A("dauhu_sh", 1.6, -3.6, -20, "happyArcs", talk=False)],
  med(0, -3.2, side=0.5, dist=12, push=0.22), crowds=TOWN(3))
c = P(3, "Bóng vấp")
S("trip_sh", c, "plaza", [A("bin_sh", 0.5, -1, 0, "hollowShock", clips=[("armsUp", c)], talk=False), A("bin", -1.6, -5, 10, "neutralTalk", talk=False)],
  cam([0, 4.0, -2.5], [3, 5.0, 10], push=0.2, shake=IMPACT(4)), vfx=[props(*ROCK(0.4, 0.2))], sound="hit", sfx=[{"type": "pop_b", "at": 3}])
c = P(3, "bạn bước")
S("step", c, "plaza", [A("bin", -1.0, -3, 0, "smug", clips=[WALK()], to=[0.6, 1.4], talk=False)], track([0, 3.2, -1], [3, 4.4, 8], [0.8, 0, 2]), vfx=[props(*ROCK(0.4, -0.6))],
  sfx=[{"type": "whoosh_quick", "at": 6}])
c = P(4, "Bóng cúi")
S("duck_sh", c, "plaza", [A("mayor_sh", 0.8, -1, -10, "hollowShock", clips=[("armsUp", c)], talk=False), A("mayor", -1.6, -4, 10, "neutralTalk", talk=False)],
  med(-0.2, -2.4, side=2, dist=11, push=0.22), vfx=[props(*SHUTTLE(3.5, 5.2, 0))], sfx=[whoosh(), pop()])
c = P(4, "bạn né")
S("dodge", c, "plaza", [A("mayor", -1.6, -4, 10, "smug", path=[{"u": 0, "pos": [-1.6, -4]}, {"u": 0.3, "pos": [-3.0, -4]}], talk=False)], med(-2.4, -4, side=2.5, dist=11, push=0.2),
  vfx=[props(*SHUTTLE(-0.8, 4.6, -3.6))], sfx=[whoosh(), {"type": "pop_c", "at": 8}])
c = P(5, "Và")
S("rule", c, "plaza", [], wide(0, -14, side=4, dist=24, h=7, push=0.25), crowds=[PEOPLE([-14, -24, 14, -10], 22, 0, 5, mood="calm"), SHADOWS([-13, -22, 15, -8], 22, 0, 5, mood="calm")], sound="hit")
c = P(5, "Không bao")
S("never", c, "plaza", [A("dauhu", 0, 0, 0, "angryTalk", clips=[("handUpQuick", c)])], close(0, 0, push=0.06, whip=-8), crowds=[SHADOWS([-14, -20, 14, -12], 24, 0, 5, mood="calm")],
  sfx=[whoosh(), {"type": "click", "word": P(5, "chống")}])

# ================================================================ 2. Đậu Hũ (lines 6-12)
c = P(6, "Tớ")
S("me", c, "town", [A("dauhu", 0, 0, 10, "deadpan", faces=[(c, "smug")], clips=[("wave", c)])], cface(0, 0, side=-3, push=0.22, whip=-8), crowds=TOWN(6),
  sound="hit", sfx=[{"type": "bell_pop", "at": 2}])
c = P(7, "Còn")
S("late", c, "town", [A("dauhu", 0, -2, 0, "neutralTalk", clips=[WALK()], to=[0, 3]), A("dauhu_sh", 1.6, -8, 0, "deadpan", talk=False)],
  track([0.6, 4, -3], [4, 5.5, 9], [0, 0, 5]), crowds=TOWN(7))
c = P(7, "tớ thì")
S("lateclose", c, "town", [A("dauhu_sh", 0, -3, 0, "deadpan", faces=[(P(7, "tớ thì") + 0, "blank")], talk=False)], close(0, -3, push=0.06), crowds=TOWN(8), sfx=[pop()])
c = P(8, "Tớ làm")
S("wave", c, "plaza", [A("dauhu", -1.4, -2, 20, "bigHappy", clips=[("wave", c)]), A("dauhu_sh", 1.6, -2.6, -20, "blank", talk=False)], med(0, -2.3, side=0.5, dist=12, push=0.22))
c = P(8, "một phút")
S("wavelate", c, "plaza", [A("dauhu", -1.4, -2, 20, "deadpan", talk=False), A("dauhu_sh", 1.6, -2.6, -20, "bigHappy", clips=[("wave", P(8, "nó"))], talk=False)],
  med(0.4, -2.3, side=-1, dist=11, push=0.2), sfx=[TICK(), pop(rel(P(8, "nó"), c))])
c = P(9, "Nên")
S("school", c, "plaza", [], wide(0, -30, side=5, dist=34, h=9, push=0.25), crowds=SCHOOL(9, "laugh", 1.0, True), sfx=[{"type": "transition", "at": 0}, {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -12}])
c = P(9, "cũng")
S("last", c, "plaza", [A("dauhu", 0, 2, 180, "worried", clips=[WALK()], to=[0, -4], talk=False), A("dauhu_sh", 1.2, 6, 180, "deadpan", talk=False)],
  track([0, 4, 0], [3, 5, 10], [0, 0, -5]), crowds=SCHOOL(10, "laugh", 1.0, True))
c = P(10, "Bin")
S("bin", c, "plaza", [A("bin", 0, -2, -10, "smug", faces=[(P(10, "là"), "laugh")], clips=[("handUpQuick", c)], talk=True)], close(0, -2, side=-1.6, push=0.06, whip=8),
  crowds=SCHOOL(11, "laugh", 0.2), sfx=[whoosh(), {"type": "pop_b", "word": P(10, "là")}])
c = P(10, "Giờ")
S("class", c, "plaza", [A("dauhu", 0, 0, 0, "deadpan", faces=[(P(10, "như"), "worried")], talk=False)], cface(0, 0, push=0.22),
  crowds=[crowd([-9, -8, -3, -2], 8, "water", 40, 0.2, 12, mood="laugh", **KIDS), crowd([3, -8, 9, -2], 8, "water", -40, 0.2, 13, mood="laugh", **KIDS)], sfx=[CHEER])
c = P(11, "Bà")
S("grandma", c, "kitchen", [A("ba", -4, -3, 30, "dotSmile"), A("dauhu", -1, -2.2, -40, "neutralTalk", talk=False)], cam([-2.6, 4.2, -2.6], [7, 5.4, 4], push=0.2),
  sfx=[{"type": "transition", "at": 0}], talk=None)
c = P(12, '"Phải')
S("saying", c, "kitchen", [A("ba", -4, -3, 30, "neutralTalk", faces=[(P(12, "đi"), "dotSmile")], talk=True)], cam([-4, 4.0, -3], [-0.5, 4.8, 4.5], push=0.06), sfx=[{"type": "bell_pop", "at": 2, "gain": -6}])

# ================================================================ 3. Lantern Night (lines 13-20)
c = P(13, "Rồi")
S("night", c, "fair", [], wide(0, -14, side=6, dist=28, h=10, push=0.25), vfx=[props(*POLE())], crowds=FAIR_PEOPLE(13), sound="whoosh",
  sfx=[{"type": "transition", "at": 0}, CHEER])
c = P(14, "Cả")
S("square", c, "fair", [], wide(0, -16, side=-5, dist=24, h=7, push=0.25), vfx=[props(*POLE())], crowds=FAIR_PEOPLE(14, cheer=0.5), sfx=[CHEER])
c = P(14, "kéo")
S("us", c, "fair", [A("dauhu", -1.4, -2, 25, "bigHappy", talk=False), A("ba", 1.6, -2.6, -25, "laugh", talk=False)], med(0, -2.3, side=0.5, dist=12, push=0.22),
  crowds=FAIR_PEOPLE(15, cheer=0.5), sfx=[CHEER, {"type": "riser_fear", "at": 0, "lead": 0, "gain": -6}])
c = P(15, "Bỗng")
S("turn", c, "fair", [A("bin_sh", -1.6, -2, 0, "hollowShock", talk=False), A("mayor_sh", 1.8, -3, -10, "blank", talk=False)], med(0, -2.5, side=0.5, dist=13, push=0.25), crowds=FAIR_SH(16, "blank", 0.0),
  sound="hit", sfx=[{"type": "pop_b", "at": 0}])
c = P(15, "mọi")
S("faces", c, "fair", [A("bin_sh", 0, -2, 0, "hollowShock", talk=False)], close(0, -2, push=0.06, whip=-8), crowds=FAIR_SH(18, "blank", 0.0), sfx=[whoosh()])
c = P(15, "Rồi bỏ")
S("run_sh", c, "fair", [], wide(0, -14, side=6, dist=24, h=6, push=0.3, shake=TREMBLE(0, 30)),
  crowds=[SHADOWS([-18, -30, 18, -6], 40, 180, 19, **RUNAWAY())], sfx=[whoosh(), {"type": "whoosh_air", "at": 6}])
c = P(16, "Mọi")
S("panic", c, "fair", [], wide(0, -12, side=-5, dist=22, h=6, push=0.3, shake=TREMBLE(0, 40)),
  crowds=[PEOPLE([-18, -30, 18, -6], 40, 180, 20, **RUNAWAY()), SHADOWS([-18, -60, 18, -32], 30, 180, 21, **RUNAWAY())], sound="hit", sfx=[PANIC])
c = P(16, "lên")
S("panic2", c, "fair", [], cam([0, 3, -12], [2, 6, 8], push=0.2, shake=TREMBLE(0, 40)), crowds=[PEOPLE([-12, -20, 12, -2], 34, 180, 22, **RUNAWAY())], sfx=[PANIC])
c = P(17, "Đèn")
S("lanterns", c, "fair", [], cam([0, 1, -7], [3, 3.5, 4], push=0.15, shake=IMPACT(3)), vfx=[props(*FALLEN)], crowds=[PEOPLE([-16, -30, 16, -14], 24, 180, 23, **RUNAWAY())],
  sound="hit", sfx=[PANIC, pop(4), pop(12)], dress=False)
c = P(17, "Sạp")
S("stall", c, "fair", [], cam([-8, 2, -9], [-2, 4, 2], push=0.15, shake=IMPACT(2)), vfx=[props(*(STALL_DOWN + LANTERNS() + HAY))], crowds=[PEOPLE([-4, -30, 16, -14], 20, 180, 24, **RUNAWAY())],
  sound="hit", sfx=[PANIC], dress=False)
c = P(18, "Ông")
S("mayor", c, "fair", [A("mayor", 0, -2, 0, "angryTalk", faces=[(P(18, '"Dừng'), "scream")], clips=[("handUpQuick", P(18, '"Dừng'))], talk=True)], close(0, -2, push=0.06, whip=8),
  crowds=[PEOPLE([-16, -30, 16, -10], 30, 180, 25, **RUNAWAY())], sfx=[whoosh(), PANIC])
c = P(18, "Bóng ông")
S("mayor_sh", c, "fair", [A("mayor_sh", 1, -2, 180, "blank", clips=[RUN()], to=[1, -16], talk=False), A("mayor", -1.4, 1, 180, "scream", talk=False)],
  track([0, 4, -4], [3, 5, 8], [0, 0, -4]), crowds=[PEOPLE([-16, -40, 16, -18], 24, 180, 26, **RUNAWAY())], sfx=[whoosh(), PANIC])
c = P(18, "Ông cũng")
S("mayor_run", c, "fair", [A("mayor", 0, 2, 180, "scream", clips=[RUN()], to=[0, -12], talk=False)], track([0, 4, -1], [3, 5, 9], [0, 0, -9]),
  crowds=[PEOPLE([-16, -40, 16, -18], 24, 180, 27, **RUNAWAY())], sfx=[PANIC, {"type": "whoosh_air", "at": 0}])
c = P(19, "Bin")
S("bin_hold", c, "fair", [A("bin", -1, 0, 0, "grittedAngry", clips=[("reachForward", c)], path=[{"u": 0, "pos": [-1, 0]}, {"u": 1, "pos": [-1, -2.5]}], talk=False),
                           A("bin_sh", 1.0, -3.5, 180, "blank", clips=[RUN()], path=[{"u": 0, "pos": [1.0, -3.5]}, {"u": 1, "pos": [1.0, -6]}], talk=False)],
  cam([0, 4, -2], [-3, 5, 8], push=0.15, shake=TREMBLE(0, 30)), crowds=[PEOPLE([-16, -40, 16, -18], 24, 180, 28, **RUNAWAY())], sfx=[PANIC])
c = P(19, "Bóng của")
S("bin_drag", c, "fair", [A("bin", 0, 0, 180, "scream", clips=[("armsUp", c)], to=[0, -14], talk=False), A("bin_sh", 1.2, -3, 180, "blank", clips=[RUN()], to=[1.2, -17], talk=False)],
  track([0, 4, -2], [3, 5, 9], [0, 0, -12]), crowds=[PEOPLE([-16, -40, 16, -22], 24, 180, 29, **RUNAWAY())], sfx=[PANIC, whoosh()])
c = P(20, "Không")
S("nobody", c, "fair", [], cam([0, 0, -22], [0, 22, 8], push=0.2, shake=TREMBLE(0, 30)), vfx=[props(*FALLEN)],
  crowds=[PEOPLE([-20, -40, 20, -4], 50, 180, 30, **RUNAWAY()), SHADOWS([-20, -70, 20, -42], 40, 180, 31, **RUNAWAY())], sfx=[PANIC])

# ================================================================ 4. the reframe (lines 21-25)
c = P(21, "Trừ")
S("me_still", c, "fair", [A("dauhu", 0, 0, 0, "deadpan")], cface(0, 0, push=0.22, whip=-8),
  crowds=[PEOPLE([-12, -20, -3, 8], 24, 180, 32, **RUNAWAY()), PEOPLE([3, -20, 12, 8], 24, 180, 33, **RUNAWAY())], sound="hit", sfx=[{"type": "camera_shutter", "at": 0, "gain": -4}])
c = P(22, "Bóng của")
S("my_sh", c, "fair", [A("dauhu", -1.2, 0, 160, "worried", talk=False), A("dauhu_sh", 1.4, 4, 0, "blank", faces=[(P(22, "chỗ"), "happyArcs")], talk=False)],
  cam([0, 4, 2], [-5, 5, -9], push=0.2), crowds=[PEOPLE([-14, -26, -5, -4], 16, 180, 34, **RUNAWAY()), PEOPLE([5, -26, 14, -4], 16, 180, 35, **RUNAWAY())], sfx=[pop(), PANIC])
c = P(23, "Lúc")
S("understand", c, "fair", [A("dauhu", 0, 0, 0, "blank", faces=[(P(23, "mới"), "hollowShock")], look=[0, -0.04], talk=False)], close(0, 0, push=0.08),
  sfx=[{"type": "riser", "at": 0, "lead": 0, "gain": -6}])
c = P(24, "Những")
S("they_run", c, "fair", [], track([0, 3, -6], [0, 4, 8], [0, 0, -10]), crowds=[SHADOWS([-16, -40, 16, -10], 40, 180, 36, **{**RUNAWAY(), "mood": "blank"})], sfx=[{"type": "whoosh_air", "at": 0}])
c = P(24, "Chúng")
S("first", c, "fair", [A("dauhu", 0, 0, 0, "smug", faces=[(P(24, "trước"), "deadpan")])], close(0, 0, side=-1.6, push=0.06, whip=8), sfx=[whoosh(), {"type": "click", "word": P(24, "trước")}])
c = P(25, "Bà")
S("ba_right", c, "fair", [A("ba", 0, -2, 0, "dotSmile", faces=[(c, "happyArcs")], talk=False)], cface(0, -2, push=0.2), sfx=[{"type": "bell_pop", "at": 2, "gain": -6}])
c = P(25, "Phải")
S("go", c, "fair", [A("dauhu", -1, 2, 0, "angryTalk", clips=[WALK()], to=[POLE_X - 1.5, POLE_Z + 2])], track([1, 4, 0], [-3, 4.5, 12], [POLE_X - 1, 0, POLE_Z - 0.5]),
  vfx=[props(*POLE())], sfx=[{"type": "riser_burst", "word": P(25, "đi"), "lead": 2.0, "gain": -4}])

# ================================================================ 5. the drum (lines 26-29)
c = P(26, "Tớ")
S("climb", c, "fair", [A("dauhu", POLE_X - 0.8, POLE_Z + 0.6, 180, "angryFrown", clips=[("castUpBoth", c)], path=[{"u": 0, "pos": [POLE_X - 0.8, POLE_Z + 0.6]}, {"u": 1, "pos": [POLE_X - 0.8, POLE_Z + 0.6]}],
                         talk=False, y=0.3)], cam([POLE_X - 0.8, 5.5, POLE_Z + 0.6], [POLE_X + 5, 2.5, POLE_Z + 11], push=0.15, rise=2.5), vfx=[props(*POLE())], sfx=[{"type": "whoosh_quick", "at": 0}, pop(10)])
c = P(26, "ôm")
S("drum", c, "fair", [A("dauhu", POLE_X - 0.9, POLE_Z - 0.2, 70, "grittedAngry", clips=[("reachForward", c)], talk=False, y=DECK)], cam([POLE_X, DECK + 2.6, POLE_Z - 0.4], [POLE_X + 6, DECK + 4.2, POLE_Z + 11], push=0.06),
  vfx=[props(*POLE())], sfx=[pop()])
for k, d in enumerate([P(27, "Tùng"), P(27, "Tùng", 2), P(27, "Tùng", 3)]):
    S(f"boom{k + 1}", d, "fair", [A("dauhu", POLE_X - 0.9, POLE_Z - 0.2, 70, ["grittedAngry", "angryTalk", "scream"][k], clips=[(["handUpQuick", "castForward", "castUpBoth"][k], d)], talk=False, y=DECK)],
      cam([POLE_X, DECK + 2.8, POLE_Z - 0.4], [POLE_X + 6 - k * 1.5, DECK + 4.4 - k * 1.2, POLE_Z + 12 - k * 1.5], push=0.05, shake=IMPACT(0)), vfx=[props(*POLE())], sound="hit")
c = P(28, "Mọi")
S("stopped", c, "fair", [], cam([POLE_X - 6, 3, -14], [POLE_X - 2, DECK + 6, POLE_Z + 2], push=0.15), vfx=[props(*POLE())],
  crowds=[SHADOWS([-18, -30, 4, -10], 40, 60, 37, mood="blank")] + [PEOPLE([-18, -60, 18, -34], 30, 180, 38, **RUNAWAY())], sfx=[{"type": "camera_shutter", "at": 0}])
c = P(28, "quay")
S("lookme", c, "fair", [A("bin_sh", -2, -3, 40, "blank", look=[0.05, -0.05], talk=False), A("mayor_sh", 1.5, -4, 40, "blank", look=[0.05, -0.05], talk=False)], med(0, -3.5, side=-2, dist=11, push=0.2),
  crowds=[SHADOWS([-14, -20, 6, -8], 24, 50, 39, mood="blank")], sfx=[pop()])
c = P(29, "Một")
S("minute", c, "fair", [], wide(0, -16, side=-6, dist=24, h=8, push=0.25), vfx=[props(*POLE())], crowds=FAIR_SH(40, "blank", 0.0, facing=50, n=1.2), sfx=[TICK()])
c = P(29, "cả")
S("town_look", c, "fair", [A("mayor", -2, -3, 40, "blank", faces=[(P(29, "cũng"), "bigHappy")], look=[0.05, -0.05], talk=False), A("bin", 1.5, -3.6, 40, "blank", faces=[(P(29, "cũng"), "laugh")], look=[0.05, -0.05], talk=False)],
  med(0, -3.4, side=-2, dist=12, push=0.2), crowds=[PEOPLE([-14, -22, 6, -8], 26, 50, 41, mood="cheer", cheer=0.5)], sfx=[CHEER, pop(rel(P(29, "cũng"), c))])

# ================================================================ 6. coda (lines 30-31)
c = P(30, "Giờ")
S("still_last", c, "plaza", [A("dauhu", 0, 2, 180, "deadpan", clips=[WALK()], to=[0, -3], talk=False), A("dauhu_sh", 1.2, 6, 180, "deadpan", talk=False)], track([0, 4, 0], [3, 5, 10], [0, 0, -5]),
  crowds=SCHOOL(42, "happy", 1.0, True), sfx=[{"type": "transition", "at": 0}])
c = P(31, "Nhưng")
S("parade", c, "fair", [A("dauhu", 0, 0, 0, "bigHappy", clips=[WALK()], to=[0, 5])], track([0, 4, 0], [3, 5, 12], [0, 0, 5]), vfx=[props(*POLE())],
  crowds=[crowd([-6, -24, 6, -4], 30, "fire", 0, 0.4, 43, mood="cheer", walk=1.0, walkDir=0, bothWays=False), SHADOWS([-6, -40, 6, -26], 20, 0, 44, mood="happy", walk=1.0, walkDir=0, bothWays=False)],
  sfx=[CHEER, {"type": "transition", "at": 0}])
c = P(31, "tớ đi")
S("first_end", c, "fair", [A("dauhu", 0, 0, 0, "laugh", faces=[(LAST(31), "happyArcs")], clips=[("cheerLoop", c)], talk=False)], cface(0, 0, side=-2.5, push=0.2, whip=-8),
  crowds=[crowd([-10, -14, 10, -4], 26, "fire", 0, 0.6, 45, mood="cheer")], sfx=[whoosh(), {"type": "bell_pop", "word": LAST(31)}, CHEER])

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
    s.pop("talk", None)
story = {"audio": "audio/shadow-ahead.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
