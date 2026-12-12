"""Writes story.json for 'Sa Mạc Biết Hát' (Ngày kì lạ 25, Đậu Hũ Đây).
usage: python projects/vn/singing-desert/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (149 phrases, 111 s).
New engine pieces (src/engine/vfx/realms.ts): camel (Leng Keng is a glass one), glassSerpent. Bà Gió = cast "wind"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
SAND = {"dark": "#c8b088", "light": "#f0e2bc", "straw": "#ffffff", "strawCount": 1400}
DSKY = {"top": "#3a78c8", "horizon": "#f4dcb0", "gradientHeight": 0.5, "haze": "#f6e4c4", "hazeHeight": 0.08, "cloudLight": "#ffffff", "cloudDark": "#d8c8b0", "cloudCover": 0.12, "cloudScale": 1.4, "cloudSeed": 8}
DES_L = {**DAY, "sky": DSKY, "fog": {"color": "#f0e0c4", "density": 0.004},
         "lights": {"hemi": {"sky": "#fff0d8", "ground": "#c8a878", "intensity": 1.1}, "key": {"color": "#fff0d0", "intensity": 3.0, "from": [0.5, 0.7, 0.6], "shadow": True}}}
DUSK_L = {**DES_L, "sky": {**DSKY, "top": "#4a3a6a", "horizon": "#e89a6a", "haze": "#e8a880", "cloudLight": "#f8c8a8", "cloudDark": "#6a4a6a"}, "fog": {"color": "#c89a80", "density": 0.006},
          "lights": {"hemi": {"sky": "#e8b8a8", "ground": "#6a4a3a", "intensity": 1.2}, "key": {"color": "#ffb888", "intensity": 2.2, "from": [0.6, 0.35, 0.5], "shadow": True}}}
GREY_L = {**DES_L, "sky": {**DSKY, "top": "#8a8a90", "horizon": "#d8d0c4", "haze": "#d8d0c4"}, "fog": {"color": "#d8d0c4", "density": 0.01}, "post": {**NIGHT_POST, "grade": {**NIGHT_POST["grade"], "saturation": 0.35}}}
def DES(look, sh=(0, 0, -10), ext=60): return dict(set="nightField", setParams={"houses": {"count": 0}, "ground": SAND}, look="DAY_SUN", lookOverrides=look, shadow={"focus": list(sh), "extent": ext})
SCENES.update({"desert": DES(DES_L), "dusk": DES(DUSK_L), "grey": DES(GREY_L), "high": DES(DES_L, (0, 20, -40), 110)})
GLASS = "#cfeef4"
def DUNE(x, z, w=26, h=6, d=14, rot=0, op=0.6):
    """a glass dune: a long low ridge of clear glass blocks"""
    return [dict(shape="box", pos=[x, h * 0.35, z], size=[w, h * 0.7, d], color=GLASS, opacity=op, glow=0.18, rotY=rot),
            dict(shape="box", pos=[x, h * 0.85, z], size=[w * 0.6, h * 0.5, d * 0.55], color="#e4f8fc", opacity=op, glow=0.22, rotY=rot)]
DUNES = DUNE(-30, -40, 40, 8, 18, 10) + DUNE(28, -48, 36, 10, 20, -12) + DUNE(0, -80, 70, 14, 26, 0) + DUNE(-40, -10, 22, 5, 12, 40) + DUNE(40, -8, 20, 5, 12, -35)
DRESS.update({k: DUNES for k in ("desert", "dusk", "grey", "high")})
COLS = ["#ff5a5a", "#ffb04a", "#ffe04a", "#5ae07a", "#4ab0ff", "#9a6aff", "#ff7ad8"]
def NOTES(mode="rise", c=(0, 6, -30), box=(60, 10, 40), n=60, cols=COLS, size=(0.35, 0.6), **kw): return {"type": "orbs", "mode": mode, "centre": list(c), "box": list(box), "count": n, "colors": cols, "size": list(size), "glow": 1.0, "twinkle": 0.5, **kw}
GREYNOTE = ["#8a8a8a", "#6a6a6a"]
SNAKE = (0, 0, -42); SS = 1.2; HEAD = [0.0, 27.0, -30.0]
def SERP(**kw): return {"type": "glassSerpent", "pos": list(SNAKE), "size": SS, "height": 24, "seed": 3, **kw}
CARAVAN = lambda f1=300, z=-4, x0=-34, x1=30, k0=0: [{"type": "camel", "glass": k == 0, "saddle": "#c8503a" if k else "#5ab0c8", "seed": k, "color": None if k == 0 else ["#c8a06a", "#b8905a", "#d0a878"][k % 3],
                                                    "path": [{"f": 0, "pos": [x0 + 10 * (3 - k), z]}, {"f": f1, "pos": [x1 + 10 * (3 - k), z]}]} for k in range(k0, 4)]
def _clean(v):
    for q in v:
        if q.get("color", 1) is None: q.pop("color")
    return v

D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **kw)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, **kw})
GW = lambda x, z, yaw=0, face="dotSmile", **kw: A("wind", x, z, yaw, face, **kw)
TR = lambda x, z, yaw=0, face="bigHappy", **kw: A("trader", x, z, yaw, face, **{"talk": False, **kw})

# ================================================================ 1. the law (lines 1-4)
S("law", 0, "desert", [D(0, -3, 180, "deadpan", talk=False, look=[0, 0.2])], cam([0, 6, -20], [4, 6.5, 14], push=0.15, rise=3),
  vfx=[NOTES("rise", (0, 4, -40), (90, 6, 50), 90)], sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}, {"type": "bell_pop", "at": 8}, {"type": "whoosh_air", "at": rel(3, 0)}])
S("sings", 3, "high", [], cam([-30, 6, -40], [-6, 3, -14], push=0.15), vfx=[NOTES("rise", (-30, 5, -40), (40, 6, 18), 70)], sfx=[{"type": "bell_pop", "at": 0}, {"type": "bell_pop", "at": 12, "gain": -4}, {"type": "bell_pop", "at": 24, "gain": -8}])
S("own_note", 6, "desert", [TR(0, 0, 0, "bigHappy", talk=True, clips=[("castUpBoth", 7)])], close(0, 0, side=1.4), vfx=[NOTES("rise", (0, 7, 0.5), (1.5, 2, 1.5), 6, ["#ffb04a"], (0.4, 0.6))],
  sfx=[{"type": "bell_pop", "at": rel(8, 6)}])
S("lost", 9, "desert", [TR(0, 0, 20, "worried", talk=True, faces=[(11, "bigHappy")], clips=[("pointUp", 13)])], cam([0, 4.6, -8], [4, 5.4, 9], push=0.12),
  vfx=[NOTES("stream", (0, 6, 0), (2, 2, 2), 30, ["#ffb04a"], to=[-20, 4, -50], f0=0, f1=rel(11, 9)), NOTES("stream", (-20, 6, -50), (6, 3, 6), 30, ["#ffb04a"], to=[0, 6, 0], f0=rel(11, 9), f1=rel(13, 9) + 20)],
  sfx=[{"type": "bell_pop", "at": rel(11, 9)}, {"type": "bell_pop", "at": rel(12, 9), "gain": -4}])
S("hide_seek", 14, "desert", [TR(-6, -4, 30, "laugh", talk=True)], cam([0, 4, -10], [4, 6, 14], push=0.15),
  vfx=[NOTES("rise", (0, 5, -10), (20, 4, 16), 30)], crowds=[crowd([-12, -16, 12, -6], 8, "fire", 0, 0.6, 4, mood="cheer", walk=0.6, run=True, bothWays=True)],
  sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -16}, pop(rel(16, 14))])
S("name", 19, "desert", [D(0, 0, 0, "neutralTalk", faces=[(20, "eyesClosedTalk")], clips=[("castUpBoth", 20)])], close(0, 0, side=1.2),
  vfx=[NOTES("rise", (0, 7, 0.5), (1.5, 2, 1.5), 5, GREYNOTE, (0.4, 0.6))], sfx=[pop(0), {"type": "click", "at": rel(20, 19)}])
S("quiet", 21, "grey", [D(0, 0, 20, "deadpan", talk=False, look=[0, 0.1])], cam([0, 4.6, -6], [3, 5.6, 10], push=0.15),
  vfx=[NOTES("stream", (0, 7, 0.4), (1, 1, 1), 6, GREYNOTE, (0.4, 0.6), to=[0, 0.4, 1.5], f0=0, f1=rel(23, 21) + 6)], sfx=[{"type": "pop_soft", "at": rel(23, 21)}, {"type": "clock_tick", "at": rel(23, 21) + 4, "dur": 1.0, "gain": -14}])
S("tail", 24, "desert", [D(-10, -4, 90, "deadpan", talk=False, clips=[WALK(), HELD("reachForward")], path=[{"f": 0, "pos": [-36.4, -4]}, {"f": 300, "pos": [27.6, -4]}])],
  track([-34, 4.5, -4], [-28, 6.5, 12], [20, 0, 0]), vfx=_clean(CARAVAN(300, -4, -32, 32)), sfx=[{"type": "whoosh_air", "at": 0, "gain": -8}])
S("bin_sings", 28, "desert", [BIN(0, 0, 0, "laugh", talk=True, clips=[("castUpBoth", 30)])], close(0, 0, side=-1.4, h=5.6),
  vfx=[NOTES("release", (0, 7, 0), (30, 12, 30), 90, size=(0.4, 0.7), to=[0, 14, -12], f0=rel(30, 28), f1=rel(32, 28) + 20), NOTES("rise", (0, 2, -30), (80, 6, 40), 80)],
  sfx=[{"type": "bell_pop", "at": rel(30, 28)}, {"type": "riser", "at": rel(32, 28), "gain": -8}])

# ================================================================ 2. Grandma Wind and Ding Dong (lines 7)
GWP = [{"f": 0, "pos": [-6, -2]}, {"f": 300, "pos": [14, -2]}]
S("grandma_wind", 34, "desert", [GW(-6, -2, 90, "dotSmile", talk=False, y=6.9, path=GWP, faces=[(36, "happyArcs")])],
  track([-6, 9.6, -2], [-2, 10.4, 10], [7, 0, 0]), vfx=[{"type": "camel", "glass": True, "saddle": "#5ab0c8", "path": GWP, "seed": 1}, NOTES("drift", (-2, 9, -2), (10, 4, 6), 14, ["#9ad8f0"], (0.2, 0.35))],
  sfx=[{"type": "bell_pop", "at": 0, "gain": -6}, {"type": "bell_pop", "at": rel(36, 34)}])
S("ding_dong", 37, "desert", [GW(0, 0, 30, "happyArcs", talk=False, y=6.9)], cam([0, 5.5, 0], [9, 7, 18], push=0.12),
  vfx=[{"type": "camel", "glass": True, "saddle": "#5ab0c8", "pos": [0, 0, 0], "yaw": 30, "bob": True, "seed": 1}], sfx=[{"type": "bell_pop", "at": rel(40, 37)}, {"type": "bell_pop", "at": rel(40, 37) + 8, "gain": -4}])

# ================================================================ 3. the Glass Serpent (lines 8-11)
S("crack", 41, "desert", [D(4, 8, 180, "hollowShock", talk=False), BIN(-3, 8, 180, "hollowShock")], cam([0, 14, -40], [5, 5, 22], push=0.1, shake=TREMBLE(0, 60)),
  vfx=_clean(CARAVAN(1, 2, -14, -14)) + [SERP(rise0=rel(43, 41), rise1=rel(44, 41) + 20, open=0)], sound="hit",
  sfx=[{"type": "thunder", "at": 0, "gain": -8}, {"type": "riser_fear", "at": rel(43, 41)}])
S("river", 44, "high", [], cam([0, 20, -36], [-14, 3, -10], push=0.1), vfx=[SERP(open=0.1)], sfx=[{"type": "whoosh_air", "at": 0}, {"type": "hiss", "at": 8, "gain": -10}])
S("eats", 46, "desert", [BIN(-3, 4, 180, "hollowShock", talk=False), TR(3, 5, 180, "hollowShock")], cam([0, 16, -36], [6, 7, 20], push=0.1),
  vfx=[SERP(open0=rel(48, 46), open1=rel(48, 46) + 10, belly0=rel(50, 46), belly1=rel(52, 46) + 20),
       NOTES("stream", (0, 6, 4), (20, 4, 10), 80, to=HEAD, f0=rel(49, 46), f1=rel(52, 46) + 10), NOTES("stream", (0, 4, -40), (90, 4, 40), 80, to=HEAD, f0=rel(49, 46), f1=rel(52, 46) + 10)],
  sfx=[{"type": "whoosh_air", "at": rel(49, 46)}, {"type": "riser", "at": rel(49, 46), "gain": -6}])
S("belly", 53, "desert", [], cam([0, 12, -40], [16, 10, -16], push=0.12), vfx=[SERP(open=0.2, belly=1)], sfx=[{"type": "bell_pop", "at": 0}, {"type": "bell_pop", "at": 10, "gain": -6}])

# ================================================================ 4. silence and circles (lines 11-15)
S("silent", 58, "grey", [D(0, 0, 180, "deadpan", talk=False, look=[0, 0.1])], cam([0, 5, -30], [3, 5.6, 10], push=0.12), vfx=[SERP(open=0, belly=1, sway=0.5)],
  sfx=[{"type": "whoosh_air", "at": 0, "dur": "shot", "gain": -10}])
LOOP = lambda k: [{"f": f, "pos": [math.cos(f / 300 * 6.28 + k * 0.5) * 22, math.sin(f / 300 * 6.28 + k * 0.5) * 22 - 20]} for f in range(0, 301, 15)]
S("circles", 62, "high", [], cam([0, 0, -20], [0, 70, 10], push=0.05), vfx=[{"type": "camel", "glass": k == 0, "seed": k, "path": LOOP(k), **({"saddle": "#c8503a"} if k else {"saddle": "#5ab0c8"})} for k in range(4)],
  sfx=[{"type": "clock_tick", "at": 0, "dur": "shot", "gain": -12}])
S("hoarse", 67, "grey", [BIN(0, 0, 180, "angryTalk", clips=[("castUpBoth", 67)], faces=[(68, "worried")])], cam([0, 6, -12], [3.5, 5.4, 11], push=0.1),
  vfx=[SERP(open=0.7, belly=1, sway=2.2), NOTES("stream", (0, 7, 0), (2, 2, 2), 30, ["#ff5a5a"], to=HEAD, f0=0, f1=rel(69, 67) + 10)], sfx=[{"type": "pop_b", "at": rel(69, 67)}])
S("only_known", 72, "grey", [GW(0, 0, 10, "neutralTalk", talk=True, faces=[(76, "smug")])], close(0, 0, side=1.2), vfx=[], sfx=[pop(rel(76, 72)), pop(rel(77, 72))])
S("look_at_me", 79, "grey", [D(0, 4, 180, "blank", talk=False), BIN(-3, -2, 0, "worried"), GW(3, -2, -10, "smug", talk=False), TR(0, -4, 0, "worried")],
  cam([0, 4.6, 4], [1, 5.4, 13], push=0.1), sfx=[{"type": "whoosh_quick", "at": rel(80, 79)}])

# ================================================================ 5. the off-key note (lines 16-20)
S("sing", 81, "grey", [D(0, 0, 180, "eyesClosedTalk", talk=False, clips=[("castUpBoth", 83)], faces=[(84, "angryTalk"), (86, "laugh")])], cam([2, 6, -12], [-3.5, 5.4, 11], push=0.12),
  vfx=[SERP(open=0.5, belly=1), NOTES("stream", (0, 7, 0), (1, 1, 1), 24, GREYNOTE, to=HEAD, f0=rel(83, 81), f1=rel(86, 81) + 20, size=(0.6, 0.9))],
  sfx=[{"type": "click", "at": rel(84, 81)}, {"type": "click", "at": rel(85, 81)}, {"type": "pop_c", "at": rel(86, 81)}])
S("freeze", 87, "grey", [], cam([0, 25, -30], [14, 22, -10], push=0.1), vfx=[SERP(open=0.9, belly=1, sway=0.1)], sfx=[{"type": "riser", "at": 0, "gain": -6}, {"type": "click", "at": rel(89, 87)}])
S("stuck", 93, "grey", [], cam([0, 25, -30], [12, 23, -12], push=0.1, shake=TREMBLE(rel(96, 93), 30)),
  vfx=[SERP(open=0.3, belly=1, sway=0.2), NOTES("drift", (0, 25.5, -30.5), (1.2, 1.2, 1.2), 5, GREYNOTE, (0.4, 0.6))], sfx=[{"type": "click", "at": rel(96, 93)}, {"type": "click", "at": rel(96, 93) + 6}])
CH = [rel(98, 98) + 4, rel(99, 98), rel(100, 98), rel(101, 98)]
S("cough", 98, "desert", [D(0, 6, 180, "hollowShock", talk=False), BIN(-3, 7, 180, "hollowShock")], cam([0, 16, -36], [4, 6, 20], push=0.1, shake=IMPACT(CH[-1])),
  vfx=[SERP(open=0.2, belly=1, coughs=CH), NOTES("release", HEAD, (70, 30, 50), 160, to=[0, 34, -20], f0=CH[-1], f1=CH[-1] + 40, size=(0.4, 0.7))], sound="hit",
  sfx=[{"type": "pop_b", "at": CH[0]}, {"type": "pop_b", "at": CH[1]}, {"type": "pop_c", "at": CH[2]}, {"type": "riser_burst", "at": CH[3] - 6}])
S("fireworks", 104, "desert", [TR(-3, 0, 180, "laugh", clips=[("armsUp", 105)]), BIN(3, 0, 180, "laugh", clips=[("armsUp", 105)]), GW(0, -3, 180, "bigHappy", talk=False)],
  cam([0, 14, -20], [0, 4, 12], push=0.1, rise=3), vfx=[NOTES("rise", (0, 20, -20), (60, 20, 40), 140, fall=True, size=(0.4, 0.7))],
  crowds=[crowd([-14, -16, 14, -6], 10, "fire", 180, 0.8, 6, mood="cheer")], sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -8}, {"type": "bell_pop", "at": rel(107, 104)}])
S("sings_again", 110, "high", [], cam([0, 10, -40], [20, 14, 20], push=0.12, rise=5), vfx=[NOTES("rise", (0, 6, -40), (100, 8, 60), 140)] + _clean(CARAVAN(300, -6, -30, 10)),
  sfx=[{"type": "riser", "at": 0, "gain": -6}, {"type": "bell_pop", "at": 6}, {"type": "bell_pop", "at": 20}])

# ================================================================ 6. the serpent's own note (lines 22-24)
S("curl", 114, "dusk", [], cam([0, 3, -42], [10, 16, -22], push=0.12), vfx=[SERP(open=0.3, belly=0, curl0=0, curl1=rel(115, 114) + 20), NOTES("rise", (0, 10, -40), (4, 2, 4), 14, GREYNOTE + ["#ffb04a"], (0.4, 0.6))],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "click", "at": rel(116, 114)}, {"type": "click", "at": rel(117, 114)}])
S("own", 119, "dusk", [D(4, -30, -110, "dotSmile", talk=False, look=[0, -0.1])], cam([2, 4, -36], [10, 8, -20], push=0.12),
  vfx=[SERP(open=0.2, belly=0, curl0=-2, curl1=-1), NOTES("rise", (0, 9, -40), (3, 2, 3), 8, GREYNOTE, (0.4, 0.6))], sfx=[pop(rel(123, 119)), {"type": "bell_pop", "at": rel(126, 119)}])
S("hill", 130, "dusk", [GW(0, 0, 20, "smug", talk=True, clips=[("pointUp", 132)])], cam([-1, 5, -8], [3, 5.6, 10], push=0.12),
  vfx=_clean(CARAVAN(200, 6, -40, 0)) + [props(dict(shape="box", pos=[-4, 3, -16], size=[0.3, 6, 0.3], color="#6a4a30"), dict(shape="box", pos=[-4, 5.6, -15.9], size=[5, 1.6, 0.2], color="#e8d8b0"))],
  sfx=[pop(rel(132, 130)), {"type": "bell_pop", "at": rel(135, 130)}])

# ================================================================ 7. lost? sing (lines 26-27)
S("lost_now", 136, "dusk", [D(0, 0, 180, "eyesClosedTalk", talk=False, clips=[("castUpBoth", 139)], faces=[(140, "happyArcs")])], cam([-2, 6, -20], [3, 5.6, 11], push=0.12),
  vfx=[NOTES("stream", (0, 7, 0), (1, 1, 1), 12, GREYNOTE, to=[0, 12, -50], f0=rel(139, 136), f1=rel(140, 136) + 10), {"type": "glassSerpent", "pos": [0, 0, -70], "size": 0.9, "height": 14, "seed": 5, "rise0": rel(140, 136), "rise1": rel(142, 136) + 10, "open": 0.4},
       NOTES("stream", (0, 14, -62), (2, 2, 2), 12, GREYNOTE, to=[0, 7, 0], f0=rel(142, 136), f1=rel(143, 136) + 20)],
  sfx=[{"type": "click", "at": rel(139, 136)}, {"type": "click", "at": rel(142, 136)}, {"type": "bell_pop", "at": rel(143, 136)}])
S("question", 144, "desert", [D(0, 0, 0, "dotSmile", faces=[(146, "neutralTalk"), (148, "happyArcs")])], close(0, 0, side=1.2, whip=8), vfx=[NOTES("rise", (0, 4, -20), (40, 6, 20), 50)], sfx=[whoosh()])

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
story = {"audio": "audio/singing-desert.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
