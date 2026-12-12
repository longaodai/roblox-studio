"""Writes story.json for 'Cầu Vồng Để Đi Bộ' (Ngày kì lạ 23, Đậu Hũ Đây).
usage: python projects/vn/rainbow-bridge/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (154 phrases, 107 s).
New engine pieces: vfx rainbow (src/engine/vfx/nature.ts), accessories rainbowHair / wings (Granny Bridgekeeper, the Grey Crow).
Cloud islands are props; characters stand on them (y) and walk on rainbows with RB_WALK (path + lift along the arc)."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
SKY_L = {**DAY, "fog": {"color": "#d8e8f8", "density": 0.0012}}
GREY_L = {**SKY_L, "sky": {**BLUE_SKY, "top": "#8a90a0", "horizon": "#c8ccd4", "cloudCover": 0.6}, "post": {**NIGHT_POST, "grade": {**NIGHT_POST["grade"], "saturation": 0.12}}}
STORM_L = {"sky": {"top": "#1a1c24", "horizon": "#4a4e5a", "gradientHeight": 0.5, "haze": "#5a5e6a", "hazeHeight": 0.08, "cloudLight": "#6a6e7a", "cloudDark": "#1a1c24", "cloudCover": 0.9, "cloudScale": 1.1, "cloudSeed": 9},
           "fog": {"color": "#3a3e4a", "density": 0.006}, "post": {**NIGHT_POST, "grade": {**NIGHT_POST["grade"], "saturation": 0.35}},
           "lights": {"hemi": {"sky": "#b8c0d8", "ground": "#4a4c56", "intensity": 2.0}, "key": {"color": "#e8eef8", "intensity": 2.6, "from": [-0.4, 0.7, 0.5], "shadow": True}}}
WET_L = {**SKY_L, "sky": {**BLUE_SKY, "top": "#5a8ad8", "horizon": "#d8e8f8", "cloudCover": 0.45}}
def AIR(look): return dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides=look, shadow={"focus": [0, 20, -10], "extent": 60})
SCENES.update({"sky": AIR(SKY_L), "grey": AIR(GREY_L), "storm": dict(AIR(STORM_L), look="NIGHT_EMBER"), "wet": AIR(WET_L)})
def ISLAND(x, y, z, r=7, grass="#7ac85a", house=None):
    """a cloud island: a grassy top at height y on a puff of cloud boxes"""
    it = [dict(shape="cyl", pos=[x, y - 0.4, z], size=[r, 0.8], color=grass), dict(shape="cyl", pos=[x, y - 1.6, z], size=[r * 0.95, 1.6], color="#8a6a4a")]
    for k in range(7):
        a = k / 7 * math.tau; it.append(dict(shape="box", pos=[x + math.cos(a) * r * 0.75, y - 3 - (k % 3), z + math.sin(a) * r * 0.75], size=[r * 0.8, 3 + k % 2, r * 0.8], color="#f4f6fa", rotY=k * 23))
    it.append(dict(shape="box", pos=[x, y - 5, z], size=[r * 1.1, 4, r * 1.1], color="#eef2f8"))
    if house:
        hx, hz, c = house; it += [dict(shape="box", pos=[x + hx, y + 1.6, z + hz], size=[4, 3.2, 3.6], color="#f0e0c8"), dict(shape="cyl", pos=[x + hx, y + 4.0, z + hz], size=[0.01, 1.8, 3.2], color=c)]
    return it
HOME = (0, 20, 0); NEXT = (40, 26, -44); FAR_I = (-46, 30, -60); NEST = (30, 64, -150)
ISLANDS = ISLAND(*HOME, 9, house=(-4, -3, "#3a6ac8")) + ISLAND(*NEXT, 8, house=(3, -2, "#c8503a")) + ISLAND(*FAR_I, 7, house=(0, -2, "#8a3ac8")) + ISLAND(60, 16, 20, 6)
DRESS.update({k: ISLANDS for k in ("sky", "grey", "wet")})
RB_A = dict(fr=(5, HOME[1], -4), to=(NEXT[0] - 5, NEXT[1], NEXT[2] + 4), h=12)      # home -> next
RB_B = dict(fr=(-5, HOME[1], -3), to=(FAR_I[0] + 4, FAR_I[1], FAR_I[2] + 4), h=14)  # home -> far
RB_C = dict(fr=(NEXT[0] + 4, NEXT[1], NEXT[2] - 4), to=(NEST[0], NEST[1] - 1, NEST[2] + 6), h=26)   # next -> the crow's nest
def RB(r, **kw): return {"type": "rainbow", "from": list(r["fr"]), "to": list(r["to"]), "height": r["h"], "width": 3.5, "seed": 1, **kw}
def RB_PT(r, u):
    a, b = r["fr"], r["to"]; return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + 4 * r["h"] * u * (1 - u) + 0.2, a[2] + (b[2] - a[2]) * u]
def RB_WALK(r, u0, u1, f1, n=8):
    """path + lift keys to walk along rainbow r from u0 to u1 during frames 0..f1"""
    pts = [(k / n, RB_PT(r, u0 + (u1 - u0) * k / n)) for k in range(n + 1)]
    return dict(path=[{"f": round(t * f1), "pos": [p[0], p[2]]} for t, p in pts], lift=[{"f": round(t * f1), "y": p[1], "ease": "linear"} for t, p in pts])
def RB_YAW(r, sign=1): a, b = r["fr"], r["to"]; return math.degrees(math.atan2((b[0] - a[0]) * sign, (b[2] - a[2]) * sign))
def ON(r, u): p = RB_PT(r, u); return dict(pos=p, y=p[1])
RAINBOWS = lambda **kw: [RB(RB_A, **kw), RB(RB_B, seed=2, **kw), {"type": "rainbow", "from": [60, 16, 20], "to": [44, 26, -38], "height": 10, "width": 3.0, "seed": 3, **kw}]
COLS7 = ["#e8403a", "#f08a30", "#f2d040", "#4cbf5a", "#3a8ae0", "#4a4ab8", "#9a4ac8"]
CONE = lambda x, y, z, melt=False: [dict(shape="cyl", pos=[x, y, z], size=[0.28, 0.7, 0.05], color="#d8a860"), dict(shape="box", pos=[x, y + 0.55, z], size=[0.6, 0.5, 0.6], color="#ffb8d0", glow=0.1)] if not melt else \
    [dict(shape="box", pos=[x, y, z], size=[1.6, 0.25, 1.6], color="#ffb8d0"), dict(shape="cyl", pos=[x + 0.2, y + 0.4, z], size=[0.28, 0.7, 0.05], color="#d8a860", rotZ=160)]
BAG = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.6, 1.8, 1.2], color="#2a2c34"), dict(shape="box", pos=[x, y + 1.0, z], size=[0.9, 0.3, 0.7], color="#4a4c56")]
NESTP = lambda: [dict(shape="cyl", pos=[NEST[0], NEST[1] - 0.6, NEST[2]], size=[6, 1.2], color="#4a3a2a")] + \
    [dict(shape="box", pos=[NEST[0] + math.cos(k / 12 * math.tau) * 5.6, NEST[1] + 0.3, NEST[2] + math.sin(k / 12 * math.tau) * 5.6], size=[0.5, 1.4, 3.2], color="#3a2c20", rotY=-k * 30 + 90) for k in range(12)] + \
    [dict(shape="box", pos=[NEST[0] + x, NEST[1] - 4, NEST[2] + z], size=[10, 5, 10], color="#3a3c46", rotY=r) for x, z, r in ((0, 0, 0), (6, -4, 30), (-6, 3, 15))]
STORMCLOUD = lambda c, n=12: [dict(shape="box", pos=[c[0] + (k % 4 - 1.5) * 9, c[1] + (k // 4) * 3, c[2] - (k % 3) * 8], size=[12, 5, 10], color="#6a6e7a", opacity=0.85, rotY=k * 17) for k in range(n)]
FLASH = lambda f: {"type": "orbs", "mode": "drift", "centre": [NEST[0], NEST[1] + 20, NEST[2] - 30], "box": [40, 10, 10], "count": 3, "colors": ["#e8f0ff"], "size": [6, 10], "glow": 1.0, "twinkle": 1.0}
COLORORBS = lambda mode, **kw: {"type": "orbs", "mode": mode, "colors": COLS7, "size": [0.5, 1.0], "glow": 1.0, "twinkle": 0.3, **kw}
RAIN = lambda c, n=300: {"type": "rain", "count": n, "box": [60, 30, 60], "centre": list(c), "length": 0.6, "width": 0.03, "opacity": 0.45, "color": "#dfeaf6"}

# ---------------------------------------------------------------- people
HY = HOME[1]
D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **{"y": HY, **kw})
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, "y": HY, **kw})
GRAN = lambda x, z, yaw=0, face="neutralTalk", ch="keeper", **kw: A(ch, x, z, yaw, face, **{"y": HY, **kw})
CROW = lambda x, z, yaw=0, face="angryFrown", ch="crow", **kw: A(ch, x, z, yaw, face, **{"talk": False, **kw})
def ACT(ch, r, u, yaw, face, **kw):
    p = RB_PT(r, u); return A(ch, p[0], p[2], yaw, face, **({**kw} if "path" in kw else {"y": p[1], **kw}))   # RB_WALK lift is absolute
CHC = lambda x, y, z, side=1.4, dist=7.6, **kw: cam([x, y + 4.6, z], [x + side, y + 4.9, z + dist], **kw)          # close-up at height y
MC = lambda x, y, z, side=2.6, dist=11, **kw: cam([x, y + 4.2, z], [x + side, y + 5.2, z + dist], **kw)

# ================================================================ 1. the law (lines 1-3)
S("law", 0, "wet", [ACT("bin", RB_A, 0.45, RB_YAW(RB_A), "bigHappy", clips=[RUN()], talk=False, **RB_WALK(RB_A, 0.3, 0.7, 100))], cam([20, 30, -22], [-8, 40, 40], push=0.12, rise=2),
  vfx=RAINBOWS(), sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}, {"type": "bell_pop", "at": 6}])
S("after_rain", 3, "wet", [ACT("villager", RB_A, 0.2, RB_YAW(RB_A), "dotSmile", clips=[WALK()], talk=False, **RB_WALK(RB_A, 0.12, 0.42, 200))],
  cam([RB_PT(RB_A, 0.3)[0], RB_PT(RB_A, 0.3)[1] + 2, RB_PT(RB_A, 0.3)[2]], [RB_PT(RB_A, 0.3)[0] + 16, RB_PT(RB_A, 0.3)[1] + 6, RB_PT(RB_A, 0.3)[2] + 14], push=0.12),
  vfx=RAINBOWS(g0=0, g1=rel(5, 3)) + [RAIN((10, 40, -20), 200)], sfx=[{"type": "rain_light", "at": 0, "dur": 1.6, "gain": -10}, {"type": "riser", "at": 0, "gain": -12}])
FALLER = RB_PT(RB_B, 0.4)
S("fall_through", 10, "sky", [A("villager", FALLER[0], FALLER[2], RB_YAW(RB_B), "blank", talk=False, faces=[(14, "hollowShock")], clips=[("armsUp", 16)],
                                lift=[{"f": 0, "y": FALLER[1]}, {"f": fr(16) - fr(10), "y": FALLER[1]}, {"f": fr(16) - fr(10) + 24, "y": FALLER[1] - 14, "ease": "in"}])],
  cam([FALLER[0], FALLER[1] + 3, FALLER[2]], [FALLER[0] + 12, FALLER[1] + 6, FALLER[2] + 14], push=0.1), vfx=RAINBOWS(), sfx=[{"type": "whoosh_short", "at": fr(16) - fr(10)}, {"type": "pop_c", "at": fr(16) - fr(10)}])

# ================================================================ 2. only grey (lines 4-6)
S("name", 17, "sky", [D(1, 4, 20, "neutralTalk", faces=[(19, "deadpan")])], CHC(1, HY, 4), vfx=RAINBOWS(), sfx=[pop()])
S("grey_eyes", 19, "grey", [D(3, -2, 200, "deadpan", talk=False, look=[0, 0.04])], cam([3, HY + 4.4, -2], [6, HY + 5.6, -10], push=0.15), vfx=RAINBOWS(grey=1), sfx=[{"type": "whoosh_air", "at": 0, "gain": -6}])
S("smoke_stairs", 20, "grey", [], cam(RB_PT(RB_A, 0.4), [RB_PT(RB_A, 0.1)[0] - 4, HY + 4, 6], push=0.12),
  vfx=RAINBOWS(grey=1, glow=0.1) + [{"type": "orbs", "mode": "drift", "centre": RB_PT(RB_A, 0.3), "box": [20, 8, 20], "count": 40, "colors": ["#c8ccd4"], "size": [1.5, 3.0], "glow": 0.2}], sfx=[{"type": "hiss", "at": 0, "gain": -14}])
S("never_left", 24, "sky", [D(5.2, 4.2, 150, "deadpan", talk=False, look=[0, 0.02], faces=[(26, "worried")])], cam([20, HY - 4, -20], [0, HY + 8.5, 13], push=0.15), vfx=RAINBOWS(),
  sfx=[{"type": "clock_tick", "at": 0, "dur": 1.6, "gain": -14}])

# ================================================================ 3. Bin and the Bridgekeeper (lines 6-7)
BTOP = RB_PT(RB_A, 0.5)
S("ice_cream", 27, "sky", [ACT("bin", RB_A, 0.5, RB_YAW(RB_A) - 60, "bigHappy", clips=[HELD("presentPlate")], talk=False, faces=[(31, "laugh")])],
  cam([BTOP[0], BTOP[1] + 4.4, BTOP[2]], [BTOP[0] + 6, BTOP[1] + 6, BTOP[2] + 8], push=0.12), vfx=RAINBOWS() + [props(*CONE(BTOP[0] + 0.9, BTOP[1] + 3.6, BTOP[2] + 0.7))],
  sfx=[pop(rel(31, 27)), {"type": "whoosh_quick", "at": 0}])
S("keeper", 32, "sky", [GRAN(-2, -1, 20, "dotSmile", talk=False, faces=[(34, "happyArcs")])], CHC(-2, HY, -1, side=1.2), vfx=RAINBOWS(), sfx=[{"type": "bell_pop", "at": rel(34, 32)}])
S("comb", 35, "sky", [GRAN(-2, -1, 30, "eyesClosedTalk", talk=False, clips=[("handUpQuick", 36)])], cam([-6, HY + 8, -14], [5, HY + 5.5, 9], push=0.12),
  vfx=RAINBOWS() + [{"type": "rainbow", "from": [-2, HY + 4.5, -1.4], "to": [-30, 34, -90], "height": 18, "width": 3.0, "seed": 4, "g0": rel(37, 35), "g1": rel(39, 35) + 20}],
  sfx=[{"type": "riser", "at": rel(37, 35), "gain": -6}, {"type": "bell_pop", "at": rel(39, 35)}])

# ================================================================ 4. the Grey Crow (lines 8-11)
CTOP = RB_PT(RB_A, 0.55)
S("crow_comes", 40, "sky", [ACT("crow", RB_A, 0.55, -40, "angryFrown", talk=False, lift=[{"f": 0, "y": 14}, {"f": 30, "y": 0, "ease": "out"}])],
  cam([CTOP[0], CTOP[1] + 5, CTOP[2]], [CTOP[0] + 10, CTOP[1] + 7, CTOP[2] + 14], push=0.12),
  vfx=RAINBOWS() + [props(*STORMCLOUD((CTOP[0], CTOP[1] + 18, CTOP[2] - 20), 8))], sound="hit", sfx=[{"type": "thunder", "at": 0, "gain": -8}, {"type": "whoosh_air", "at": 4}])
S("cloak_bag", 42, "sky", [ACT("crow", RB_A, 0.55, -40, "smug", talk=False, clips=[HELD("presentPlate")])], CHC(CTOP[0], CTOP[1], CTOP[2], side=-1.6, dist=8.6),
  vfx=RAINBOWS() + [props(*BAG(CTOP[0] - 0.6, CTOP[1] + 3.2, CTOP[2] + 1.2))], sfx=[pop(rel(45, 42))])
PECK0 = fr(50) - fr(47)
S("peck", 47, "sky", [ACT("crow", RB_A, 0.55, -40, "angryFrown", talk=False, clips=[("reachForward", 48)])], cam([CTOP[0], CTOP[1] + 3, CTOP[2]], [CTOP[0] + 14, CTOP[1] + 8, CTOP[2] + 16], push=0.1),
  vfx=[RB(RB_A, drain=True, f0=PECK0, f1=fr(57) - fr(47)), RB(RB_B, seed=2, drain=True, f0=PECK0, f1=fr(57) - fr(47)),
       props(*BAG(CTOP[0] - 0.6, CTOP[1] + 3.2, CTOP[2] + 1.2)), COLORORBS("stream", centre=RB_PT(RB_A, 0.3), box=[30, 10, 30], to=[CTOP[0] - 0.6, CTOP[1] + 3.6, CTOP[2] + 1.2], f0=PECK0, f1=fr(57) - fr(47), count=70)],
  sfx=[pop(fr(w) - fr(47)) for w in range(50, 57)])
S("white_hair", 57, "grey", [GRAN(-2, -1, 20, "worried", ch="keeper_white", talk=False, faces=[(59, "hollowShock")])], CHC(-2, HY, -1, side=1.2), vfx=RAINBOWS(grey=1),
  sfx=[{"type": "riser_fear", "at": 0, "gain": -10}])

# ================================================================ 5. grey bridges (lines 12-15)
FP = RB_PT(RB_A, 0.35)
S("fall", 60, "grey", [A("villager", FP[0], FP[2], RB_YAW(RB_A), "hollowShock", talk=False, clips=[HELD("armsUp")], lift=[{"f": 0, "y": FP[1]}, {"f": rel(62, 60), "y": FP[1]}, {"f": rel(64, 60) + 10, "y": FP[1] - 16, "ease": "in"}])],
  cam([FP[0], FP[1] - 3, FP[2]], [FP[0] + 12, FP[1] + 2, FP[2] + 14], push=0.1), vfx=RAINBOWS(grey=1) + [props(*ISLAND(FP[0] + 2, FP[1] - 16, FP[2], 4))],
  sfx=[{"type": "whoosh_short", "at": rel(63, 60)}, {"type": "crowd_panic", "at": rel(63, 60), "dur": 1.2, "gain": -14}])
BC = (FP[0] - 8, FP[1] - 10, FP[2] + 6)
S("bin_cloud", 67, "grey", [A("bin", BC[0], BC[2], 30, "angryFrown", talk=False, y=BC[1], faces=[(70, "deadpan")])], CHC(BC[0], BC[1], BC[2], side=1.0),
  vfx=RAINBOWS(grey=1) + [props(*[dict(shape="box", pos=[BC[0] + dx, BC[1] - 1.2, BC[2] + dz], size=[3.4, 2.2, 3.0], color="#f4f6fa") for dx, dz in ((0, 0), (1.6, 1), (-1.4, 0.8), (0.4, -1.4))],
                                 *CONE(BC[0] + 0.1, BC[1] + 6.1, BC[2] + 0.1, melt=True))], sfx=[{"type": "pop_b", "at": rel(70, 67)}, {"type": "drip", "at": rel(70, 67) + 6}])
S("grey_world", 72, "grey", [], cam([0, 30, -30], [50, 44, 50], push=0.12), vfx=RAINBOWS(grey=1) + [RB(RB_C, grey=1, seed=5)], sfx=[{"type": "whoosh_air", "at": 0, "gain": -8}])
S("used_to_grey", 76, "grey", [D(4.6, -2.6, 140, "smug", talk=False, faces=[(78, "dotSmile")], look=[0, 0.03])], CHC(4.6, HY, -2.6, side=-1.4, dist=8), vfx=RAINBOWS(grey=1), sfx=[pop(rel(78, 76))])

# ================================================================ 6. walking on grey (lines 16-18)
S("first_step", 80, "grey", [ACT("dauhu", RB_A, 0.02, RB_YAW(RB_A), "nervous", clips=[WALK()], talk=False, faces=[(83, "hollowShock"), (85, "bigHappy")], **RB_WALK(RB_A, 0.0, 0.1, 120))],
  cam([RB_PT(RB_A, 0.06)[0], RB_PT(RB_A, 0.06)[1] + 3, RB_PT(RB_A, 0.06)[2]], [RB_PT(RB_A, 0.06)[0] + 11, RB_PT(RB_A, 0.06)[1] + 6, RB_PT(RB_A, 0.06)[2] + 8], push=0.12),
  vfx=RAINBOWS(grey=1), sfx=[{"type": "click", "at": rel(83, 80)}, {"type": "click", "at": rel(84, 80)}, {"type": "bell_pop", "at": rel(85, 80)}])
S("run_pull", 87, "grey", [ACT("dauhu", RB_B, 0.9, RB_YAW(RB_B), "bigHappy", clips=[HELD("reachForward")], talk=False),
                           A("villager", RB_PT(RB_B, 0.96)[0] + 1.6, RB_PT(RB_B, 0.96)[2] + 1.6, RB_YAW(RB_B) + 180, "hollowShock", talk=False, clips=[HELD("armsUp")], faces=[(90, "bigHappy")],
                             lift=[{"f": 0, "y": FAR_I[1] - 6}, {"f": rel(90, 87) + 10, "y": FAR_I[1], "ease": "out"}])],
  cam([RB_PT(RB_B, 0.93)[0], RB_PT(RB_B, 0.93)[1] + 2, RB_PT(RB_B, 0.93)[2]], [RB_PT(RB_B, 0.93)[0] - 6, RB_PT(RB_B, 0.93)[1] + 8, RB_PT(RB_B, 0.93)[2] + 20], push=0.1), vfx=RAINBOWS(grey=1),
  sfx=[{"type": "whoosh_quick", "at": 0}, {"type": "pop_soft_in", "at": rel(90, 87) + 10}])
S("to_storm", 91, "storm", [ACT("dauhu", RB_C, 0.2, RB_YAW(RB_C), "neutralTalk", clips=[WALK()], talk=False, **RB_WALK(RB_C, 0.15, 0.3, 200))],
  cam([NEST[0], NEST[1] - 10, NEST[2]], [NEXT[0] + 30, NEXT[1] + 10, NEXT[2] + 34], push=0.12),
  vfx=[RB(RB_C, grey=1, glow=0.1), props(*NESTP(), *STORMCLOUD((NEST[0], NEST[1] + 6, NEST[2] - 10)), *ISLAND(*NEXT, 8)), FLASH(0)], sound="hit",
  sfx=[{"type": "thunder", "at": 10, "gain": -6}, {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -16}])

# ================================================================ 7. the crow's nest (lines 19-21)
NC = (NEST[0], NEST[1], NEST[2])
NESTV = lambda: [props(*NESTP(), *STORMCLOUD((NEST[0], NEST[1] + 16, NEST[2] - 26))), FLASH(0)]
S("crying", 97, "storm", [CROW(NC[0], NC[2], 30, "worried", y=NC[1], clips=[HELD("presentPlate")], faces=[(100, "eyesClosedTalk")])], CHC(NC[0], NC[1], NC[2], side=1.4, dist=8.4),
  vfx=NESTV() + [props(*BAG(NC[0] + 0.6, NC[1] + 2.6, NC[2] + 1.4))], sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -14}, {"type": "pop_soft", "at": rel(100, 97), "gain": -10}])
S("one_colour", 101, "storm", [CROW(NC[0], NC[2], 10, "worried", y=NC[1], talk=True, faces=[(104, "eyesClosedTalk")])], CHC(NC[0], NC[1], NC[2], side=-1.2, dist=7.4), vfx=NESTV(),
  sfx=[pop(rel(104, 101))])
S("i_know", 107, "storm", [D(NC[0] + 2.2, NC[2] + 1.4, -60, "dotSmile", y=NC[1], faces=[(110, "neutralTalk")]), CROW(NC[0] - 1.6, NC[2] - 0.4, 60, "worried", y=NC[1], faces=[(111, "hollowShock")])],
  cam([NC[0], NC[1] + 4.4, NC[2]], [NC[0] + 1, NC[1] + 5.4, NC[2] + 9.6], push=0.12), vfx=NESTV() + [props(*BAG(NC[0] - 0.8, NC[1] + 2.6, NC[2] + 0.9))], sfx=[pop(rel(110, 107))])
S("burst", 114, "storm", [D(NC[0] + 2.2, NC[2] + 1.4, -60, "bigHappy", y=NC[1], talk=False, clips=[("armsUp", 117)]), CROW(NC[0] - 1.6, NC[2] - 0.4, 60, "hollowShock", y=NC[1], clips=[HELD("presentPlate")])],
  cam([NC[0], NC[1] + 6, NC[2]], [NC[0] + 2, NC[1] + 4.6, NC[2] + 13], push=0.1, rise=3, shake=IMPACT(rel(115, 114))),
  vfx=NESTV() + [COLORORBS("release", centre=[NC[0] - 0.8, NC[1] + 3, NC[2] + 0.9], to=[NC[0], NC[1] + 30, NC[2]], box=[30, 40, 30], count=140, f0=rel(115, 114), f1=rel(119, 114) + 20)],
  sound="hit", sfx=[{"type": "riser_burst", "at": rel(115, 114) - 4}, {"type": "whoosh_air", "at": rel(117, 114)}])

# ================================================================ 8. colour rain (lines 22-24)
S("colour_rain", 120, "sky", [], cam([20, 30, -22], [-8, 40, 40], push=0.12),
  vfx=[RB(RB_A, greyFrom=1, greyTo=0, f0=0, f1=40), RB(RB_B, seed=2, greyFrom=1, greyTo=0, f0=6, f1=46), COLORORBS("rise", fall=True, centre=[10, 40, -20], box=[80, 50, 80], count=200, size=[0.4, 0.8])],
  sfx=[{"type": "bell_pop", "at": 0}, {"type": "bell_pop", "at": 14, "gain": -4}, {"type": "bell_pop", "at": 28, "gain": -8}])
S("hair_back", 123, "sky", [GRAN(-2, -1, 20, "bigHappy", talk=False, faces=[(125, "laugh")])], CHC(-2, HY, -1, side=1.2), vfx=[COLORORBS("rise", fall=True, centre=[-2, HY + 6, -1], box=[8, 8, 8], count=40, size=[0.2, 0.4])],
  sfx=[{"type": "pop_soft_in", "at": 0}])
S("crow7", 125, "storm", [CROW(NC[0], NC[2], 10, "hollowShock", ch="crow7", y=NC[1], faces=[(127, "nervous")])], CHC(NC[0], NC[1], NC[2], side=1.2, dist=8),
  vfx=[props(*NESTP()), COLORORBS("rise", fall=True, centre=[NC[0], NC[1] + 6, NC[2]], box=[8, 8, 8], count=40, size=[0.2, 0.4])], sfx=[{"type": "bell_pop", "at": 0}, pop(rel(127, 125))])
S("hide", 131, "sky", [CROW(NEXT[0], NEXT[2], 200, "nervous", ch="crow7", y=NEXT[1], lift=[{"f": 0, "y": 0}, {"f": 50, "y": 24, "ease": "in"}], path=[{"f": 0, "pos": [NEXT[0], NEXT[2]]}, {"f": 50, "pos": [NEXT[0] - 20, NEXT[2] - 40]}])],
  cam([NEXT[0], NEXT[1] + 8, NEXT[2] - 10], [NEXT[0] + 12, NEXT[1] + 7, NEXT[2] + 14], push=0.1), vfx=RAINBOWS(), sfx=[{"type": "whoosh_air", "at": 4}, {"type": "pop_b", "at": 2}])

# ================================================================ 9. still walking (lines 25-28)
S("still_walk", 133, "sky", [ACT("dauhu", RB_A, 0.3, RB_YAW(RB_A), "bigHappy", clips=[WALK()], talk=False, faces=[(135, "hollowShock"), (137, "laugh")], **RB_WALK(RB_A, 0.25, 0.4, 130))],
  cam([RB_PT(RB_A, 0.33)[0], RB_PT(RB_A, 0.33)[1] + 3, RB_PT(RB_A, 0.33)[2]], [RB_PT(RB_A, 0.33)[0] + 11, RB_PT(RB_A, 0.33)[1] + 5, RB_PT(RB_A, 0.33)[2] + 9], push=0.12), vfx=RAINBOWS(), sfx=[{"type": "bell_pop", "at": rel(135, 133)}])
S("truly_want", 138, "sky", [GRAN(-2, -1, 30, "smug", talk=True), D(1.4, 0, -30, "dotSmile", talk=False, faces=[(141, "happyArcs")])], MC(-0.3, HY, -0.6, side=0.6, dist=9.6), vfx=RAINBOWS(), sfx=[pop(rel(141, 138))])
WT = RB_PT(RB_A, 0.18)
S("waiting", 143, "wet", [ACT("crow7", RB_A, 0.18, RB_YAW(RB_A) + 180, "dotSmile", talk=False, faces=[(147, "happyArcs")]),
                          ACT("dauhu", RB_A, 0.05, RB_YAW(RB_A), "bigHappy", clips=[WALK()], talk=False, **RB_WALK(RB_A, 0.02, 0.12, 120))],
  cam([WT[0] - 2, WT[1] + 3, WT[2] + 2], [WT[0] + 13, WT[1] + 6, WT[2] + 12], push=0.12), vfx=RAINBOWS() + [RAIN((10, 40, -20), 120)], sfx=[{"type": "rain_light", "at": 0, "dur": 1.4, "gain": -14}, {"type": "bell_pop", "at": rel(146, 143)}])
S("question", 149, "sky", [D(1, 4, 20, "dotSmile", faces=[(151, "neutralTalk"), (153, "happyArcs")])], CHC(1, HY, 4, whip=8), vfx=RAINBOWS(), sfx=[whoosh()])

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
story = {"audio": "audio/rainbow-bridge.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
