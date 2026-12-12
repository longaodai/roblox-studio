"""Writes story.json for 'Nuôi Sét Như Nuôi Gà' (Ngày kì lạ 28, Đậu Hũ Đây).
usage: python projects/vn/thunder-pets/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (149 phrases, 113 s).
New engine pieces (src/engine/vfx/tales.ts): bolts (lightning pets, flocks that swarm / are sucked up / dive / freeze),
stormKing (cloud with a face, a crown of lightning, strikes, shrinking). Bà Trại Sét = cast "boltgran"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
DUSK_T = {**DAY, "sky": {"top": "#3a4a7a", "horizon": "#e8a878", "gradientHeight": 0.5, "haze": "#e8b090", "hazeHeight": 0.07, "cloudLight": "#f0c0a0", "cloudDark": "#5a4a6a", "cloudCover": 0.35, "cloudScale": 1.3, "cloudSeed": 4},
          "fog": {"color": "#c8a090", "density": 0.008},
          "lights": {"hemi": {"sky": "#e8c0b0", "ground": "#5a4a4a", "intensity": 1.4}, "key": {"color": "#ffc898", "intensity": 2.2, "from": [0.6, 0.4, 0.6], "shadow": True}}}
STORM_L = {"sky": {"top": "#14161f", "horizon": "#3a3e52", "gradientHeight": 0.5, "haze": "#2a2e40", "hazeHeight": 0.06, "cloudLight": "#4a4e60", "cloudDark": "#101218", "cloudCover": 0.9, "cloudScale": 1.1, "cloudSeed": 9},
           "post": NIGHT_POST, "fog": {"color": "#22263a", "density": 0.009},
           "lights": {"hemi": {"sky": "#8a90b8", "ground": "#2a2a3a", "intensity": 2.0}, "key": {"color": "#c8d0ff", "intensity": 2.2, "from": [0.3, 0.7, 0.6], "shadow": True}}}
DARK_L = {**STORM_L, "lights": {"hemi": {"sky": "#5a6088", "ground": "#1a1a2a", "intensity": 1.5}, "key": {"color": "#9aa4e0", "intensity": 1.2, "from": [0.3, 0.7, 0.6], "shadow": True}}}
SOFT_L = {**DUSK_T, "sky": {**DUSK_T["sky"], "top": "#4a5a7a", "horizon": "#a8b8c8", "haze": "#b8c4d0", "cloudCover": 0.6}, "fog": {"color": "#a8b4c4", "density": 0.008}}
ROOM_L = {"lights": {"hemi": {"sky": "#6a7098", "ground": "#2a2430", "intensity": 1.3}, "key": {"color": "#ffe9a0", "intensity": 2.0, "from": [0.3, 0.5, 0.8], "shadow": True}}, "post": NIGHT_POST}
SCENES.update({"town": dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.8}}, look="DAY_SUN", lookOverrides=DUSK_T, shadow={"focus": [0, 0, -8], "extent": 44}),
               "storm": dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.6}}, look="NIGHT_EMBER", lookOverrides=STORM_L, shadow={"focus": [0, 0, -8], "extent": 50}),
               "dark": dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.0}}, look="NIGHT_EMBER", lookOverrides=DARK_L, shadow={"focus": [0, 0, -8], "extent": 40}),
               "soft": dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.7}}, look="DAY_SUN", lookOverrides=SOFT_L, shadow={"focus": [0, 0, -8], "extent": 44}),
               "hill": dict(set="nightField", setParams={"houses": {"count": 0}, "ground": {"dark": "#3a4048", "light": "#5a6068", "straw": "#2a2e34", "strawCount": 900}}, look="NIGHT_EMBER", lookOverrides=STORM_L, shadow={"focus": [0, 0, -10], "extent": 50}),
               "room": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=ROOM_L, shadow={"focus": [-4, 3, -3], "extent": 26})})
for k in ("town", "storm", "dark", "soft"): DRESS[k] = STREET_DRESS

# ---------------------------------------------------------------- cages, bolts, the Storm King, the rod
YEL, BLU, PNK, GRN = "#ffe95a", "#8ad8ff", "#ff8ad8", "#9affa8"
CAGE_AT = [(-6.2, -6, YEL), (6.2, -9, BLU), (-6.2, -14, PNK), (6.2, -18, GRN), (-6.2, -23, YEL), (6.2, -27, BLU)]
def CAGE(x, z, y=4.2, s=1.0):
    bars = [dict(shape="box", pos=[x + dx * s, y, z + dz * s], size=[0.08, 2.4 * s, 0.08], color="#c8a040") for dx in (-0.9, -0.3, 0.3, 0.9) for dz in (-0.9, 0.9)] + \
           [dict(shape="box", pos=[x + dx * s, y, z], size=[0.08, 2.4 * s, 1.8 * s], color="#c8a040") for dx in (-0.9, 0.9)]
    return bars + [dict(shape="box", pos=[x, y + 1.25 * s, z], size=[2 * s, 0.14, 2 * s], color="#8a5a24"), dict(shape="box", pos=[x, y - 1.25 * s, z], size=[2 * s, 0.14, 2 * s], color="#8a5a24"),
                   dict(shape="box", pos=[x, y + 1.9 * s, z], size=[0.06, 1.2, 0.06], color="#3a3030")]
def BOLT(x, y, z, color=YEL, len=1.6, size=0.7, **kw): return {"type": "bolts", "pos": [x, y, z], "len": len, "size": size, "color": color, **kw}
CAGES = props(*[b for x, z, c in CAGE_AT for b in CAGE(x, z)])
CAGED = [BOLT(x, 4.2, z, c, seed=i) for i, (x, z, c) in enumerate(CAGE_AT)]
KING = (0, 34, -62)
MOUTH = [0, 31, -54]
def KING_(**kw): return {"type": "stormKing", "pos": list(KING), **kw}
RAIN = {"type": "rain", "count": 1100, "centre": [0, 13, -10]}
ROD = (5.5, -12); ROD_H = 20
ROD_P = [dict(shape="cyl", pos=[ROD[0], ROD_H / 2, ROD[1]], size=[0.25, ROD_H], color="#8a8a94"), dict(shape="box", pos=[ROD[0], ROD_H - 0.1, ROD[1]], size=[2.4, 0.3, 2.4], color="#5a5a64"),
         dict(shape="cyl", pos=[ROD[0] + 0.9, ROD_H + 2.5, ROD[1] - 0.9], size=[0.08, 5], color="#c8c8d0", glow=0.2)]
TACH = lambda x, y, z, **kw: BOLT(x, y, z, YEL, len=0.7, size=0.32, **kw)
PY = lambda cx, cz, r=3.4, y=4.2, k=0, n=300: [{"f": f, "pos": [cx + math.cos(f / 40 + k) * r, y + math.sin(f / 23) * 1.2, cz + math.sin(f / 40 + k) * r]} for f in range(0, n + 1, 6)]
SWARM = lambda **kw: {"type": "bolts", "count": 16, "centre": [0, 24, -50], "box": [40, 10, 16], "len": 2.4, "size": 0.9, "color": YEL, **kw}

D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **kw)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, **kw})
GR = lambda x, z, yaw=0, face="neutralTalk", **kw: A("boltgran", x, z, yaw, face, **kw)
POCKET = lambda x, z: TACH(x + 0.55, 3.1, z + 0.6)   # Tách peeking out of the jacket pocket of someone at (x, z) facing +z

# ================================================================ 1. the law (lines 1-3)
S("law", 0, "town", [D(0, -2, 10, "deadpan", talk=False, look=[0, 0.2])], cam([0, 5, -12], [3, 5.6, 10], push=0.15),
  vfx=[CAGES] + CAGED, sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "click", "at": rel(4, 0)}, {"type": "click", "at": rel(5, 0)}])
S("catch", 6, "hill", [BIN(-3, -2, 150, "laugh", clips=[("reachForward", 9)]), D(3, -1, 170, "deadpan", talk=False)], cam([0, 7, -14], [2, 6, 14], push=0.12, rise=3),
  vfx=[{"type": "cloud", "pos": [0, 22, -34], "size": 30, "dark": 0.9}, {"type": "bolts", "count": 10, "centre": [0, 12, -24], "box": [30, 6, 14], "len": 1.6, "size": 0.7, "color": YEL}],
  sfx=[{"type": "thunder", "at": 0, "gain": -14}, pop(rel(9, 6)), pop(rel(10, 6))])
S("noise", 11, "town", [], cam([-6.2, 4.4, -6], [-3.2, 5.0, -1.2], push=0.12),
  vfx=[CAGES] + CAGED + [props(dict(shape="cyl", pos=[-2.5, 3.6, -6], size=[0.6, 1.2], color="#fff4c8", glow=0.6, opacity=0.5)), BOLT(-2.5, 3.6, -6, YEL, len=0.9, size=0.4, seed=40)],
  sfx=[{"type": "click", "at": rel(12, 11)}, pop(rel(13, 11)), {"type": "bell_pop", "at": rel(15, 11)}])
S("name", 16, "town", [D(0, 0, 0, "neutralTalk", faces=[(19, "deadpan")], clips=[HELD("presentPlate")])], close(0, 0, side=1.4), vfx=[TACH(0.2, 4.0, 1.2)], sfx=[pop(0), {"type": "click", "at": rel(18, 16)}])
S("tick", 22, "town", [D(0, 0, 0, "hollowShock", talk=False, faces=[(27, "deadpan")], clips=[HELD("presentPlate")])], close(0, 0, side=-1.4, shake=IMPACT(rel(23, 22))),
  vfx=[TACH(0.2, 4.0, 1.2), {"type": "orbs", "mode": "release", "centre": [0.2, 4.2, 1.2], "box": [3, 3, 2], "to": [0, 6.4, 0], "count": 18, "colors": [YEL, "#ffffff"], "size": [0.12, 0.25], "glow": 1.2, "f0": rel(23, 22), "f1": rel(23, 22) + 14}],
  sfx=[{"type": "click", "at": rel(23, 22)}, {"type": "pop_soft", "at": rel(27, 22)}])
S("python", 30, "town", [BIN(0, -6, 10, "smug", faces=[(33, "laugh")])], cam([0, 5, -6], [4, 6.4, 8], push=0.12),
  vfx=[{"type": "bolts", "path": PY(0, -6), "len": 12, "size": 2.0, "color": YEL, "seed": 7}], crowds=[crowd([-8, -22, 8, -12], 8, "water", 0, 0, 3, mood="stunned")],
  sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "click", "at": rel(33, 30)}, {"type": "camera_shutter", "at": rel(35, 30)}])
S("granny", 36, "town", [GR(0, -2, 10, "neutralTalk", faces=[(39, "smug")], clips=[("pointUp", 38)]), D(2.8, 1, -40, "deadpan", talk=False)], cam([0.6, 4.8, -1.4], [2.6, 5.6, 8], push=0.12),
  vfx=[props(*CAGE(-3, -6)), BOLT(-3, 4.2, -6, PNK, seed=12)], sfx=[pop(rel(38, 36)), {"type": "pop_soft", "at": rel(40, 36)}])

# ================================================================ 2. the Storm King (lines 8-12)
S("dark", 41, "storm", [D(0, 0, 180, "worried", talk=False, look=[0, 0.4])], cam([0, 18, -50], [3, 4.4, 9], push=0.12, rise=2),
  vfx=[KING_(sizeFrom=0.4, sizeTo=1, s0=0, s1=rel(43, 41) + 20, open=0)] + CAGED + [CAGES], sound="hit", sfx=[{"type": "thunder", "at": 0}, {"type": "riser_fear", "at": rel(43, 41)}])
S("king", 44, "storm", [], cam([0, 30, -60], [10, 6, 16], push=0.1, rise=4), vfx=[KING_(open=0.1, strikes=[{"f": 20, "to": [-12, 0, -40]}, {"f": rel(48, 44), "to": [14, 0, -46]}])],
  crowds=[crowd([-8, -26, 8, -12], 10, "water", 180, 0, 5, mood="panic")], sfx=[{"type": "thunder", "at": 20, "gain": -4}, {"type": "thunder", "at": rel(48, 44), "gain": -4}, {"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -14}])
S("roar", 50, "storm", [], cam([0, 31, -60], [8, 24, -8], push=0.1, shake=TREMBLE(0, 60)), vfx=[KING_(open0=0, open1=12, strikes=[{"f": rel(51, 50), "to": [-10, 0, -30]}, {"f": rel(53, 50), "to": [10, 0, -28]}])],
  sfx=[{"type": "thunder", "at": 0}, {"type": "riser_fear", "at": rel(53, 50) - 10, "gain": -6}])
S("suck", 54, "storm", [D(2, 2, 170, "hollowShock", talk=False, look=[0, 0.6])], cam([0, 14, -40], [5, 4.6, 12], push=0.1),
  vfx=[KING_(open=1), CAGES, {"type": "bolts", "count": 12, "centre": [0, 4.2, -16], "box": [12.4, 0.4, 22], "len": 1.6, "size": 0.7, "color": YEL, "mode": "suck", "to": MOUTH, "f0": rel(55, 54), "f1": rel(59, 54) + 20}],
  sfx=[{"type": "whoosh_air", "at": rel(55, 54)}, {"type": "riser", "at": rel(56, 54), "gain": -6}, pop(rel(58, 54))])
S("bin_chase", 60, "storm", [BIN(-2, -2, 180, "scream", talk=True, clips=[RUN(), HELD("reachForward")], path=[{"f": 0, "pos": [-2, 2]}, {"f": 200, "pos": [-1, -24]}])],
  track([-2, 5, -2], [4, 6, 12], [0, 0, -18]), vfx=[{"type": "bolts", "path": [{"f": 0, "pos": [-2, 8, -4]}, {"f": 60, "pos": [-1, 14, -14]}, {"f": 200, "pos": [0, 30, -50]}], "len": 12, "size": 2.0, "color": YEL, "seed": 7}, RAIN],
  sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -12}, {"type": "whoosh_air", "at": 10}])

# ================================================================ 3. one light left (lines 13-16)
S("blackout", 67, "dark", [D(0, 0, 10, "deadpan", talk=False, look=[0.3, -0.4])], cam([0, 4.2, 0], [1.6, 5, 8.6], push=0.12), vfx=[POCKET(0, 0), RAIN],
  sfx=[{"type": "pop_soft", "at": rel(68, 67)}, {"type": "rain_light", "at": 0, "dur": "shot", "gain": -12}, {"type": "click", "at": rel(70, 67)}])
S("unseen", 73, "storm", [D(0, 0, 180, "deadpan", talk=False, look=[0, 0.5])], cam([0, 30, -60], [-4, 3, 8], push=0.1), vfx=[KING_(open=0.2), POCKET(0, 0)],
  sfx=[{"type": "thunder", "at": 10, "gain": -10}])
S("strikes", 76, "storm", [], cam([0, 18, -40], [16, 10, 16], push=0.1, shake=TREMBLE(0, 120)),
  vfx=[KING_(open=0.6, strikes=[{"f": 8, "to": [-8, 0, -20]}, {"f": 30, "to": [8, 3, -30]}, {"f": 55, "to": [-6, 6, -12]}, {"f": 80, "to": [7, 0, -18]}, {"f": 110, "to": [-4, 0, -28]}]), SWARM(), RAIN],
  sfx=[{"type": "thunder", "at": 8}, {"type": "thunder", "at": 55, "gain": -4}, {"type": "thunder", "at": 110, "gain": -6}])
S("loudest", 82, "storm", [GR(0, 0, 10, "worried", faces=[(85, "angryTalk")]), D(2.8, 2, -40, "deadpan", talk=False)], cam([0.6, 4.8, 0.6], [2.6, 5.6, 9.6], push=0.12), vfx=[RAIN],
  sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -12}, {"type": "thunder", "at": rel(86, 82), "gain": -8}])

# ================================================================ 4. the whisper (lines 17-21)
S("rod", 87, "storm", [D(ROD[0], ROD[1] + 1.2, 180, "deadpan", talk=False, clips=[HELD("castUpBoth")], lift=[{"f": 0, "y": 0}, {"f": rel(91, 87) + 20, "y": ROD_H - 0.4, "ease": "linear"}])],
  cam([ROD[0], 12, ROD[1]], [ROD[0] - 10, 6, ROD[1] + 16], push=0.08, rise=10), vfx=[props(*ROD_P), RAIN, SWARM(centre=[0, 30, -40])], sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -12}, {"type": "riser", "at": 10, "gain": -10}])
TOPZ = ROD[1] + 0.2
S("whisper", 92, "storm", [D(ROD[0], TOPZ, 0, "deadpan", talk=False, y=ROD_H, faces=[(93, "eyesClosedTalk")], clips=[HELD("presentPlate")])], cam([ROD[0], ROD_H + 4.6, TOPZ], [ROD[0] + 1.6, ROD_H + 5, TOPZ + 7.6], push=0.12),
  vfx=[props(*ROD_P), TACH(ROD[0] + 0.2, ROD_H + 4.0, TOPZ + 1.2), RAIN], sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -10}])
S("tick_storm", 96, "storm", [D(ROD[0], TOPZ, 180, "blank", talk=False, y=ROD_H, clips=[HELD("castUpBoth")])], cam([ROD[0], ROD_H + 8, TOPZ - 10], [ROD[0] + 4, ROD_H + 2, TOPZ + 10], push=0.1, shake=TREMBLE(30, 60)),
  vfx=[props(*ROD_P), TACH(ROD[0], ROD_H + 6.4, TOPZ), KING_(open=0.8, strikes=[{"f": rel(98, 96), "to": [-10, 0, -30]}, {"f": rel(99, 96), "to": [12, 0, -36]}]), SWARM(centre=[0, 30, -40]), RAIN],
  sfx=[{"type": "click", "at": 2, "gain": 4}, {"type": "thunder", "at": rel(98, 96)}, {"type": "thunder", "at": rel(99, 96), "gain": -3}])
LOOKAT = [ROD[0], ROD_H + 4, TOPZ]
S("freeze", 100, "storm", [D(ROD[0], TOPZ, 180, "dotSmile", talk=False, y=ROD_H, clips=[HELD("castUpBoth")])], cam([ROD[0], ROD_H + 8, TOPZ - 12], [ROD[0] - 2, ROD_H + 3, TOPZ + 10], push=0.1),
  vfx=[props(*ROD_P), TACH(ROD[0], ROD_H + 6.4, TOPZ), KING_(open=0.2), {"type": "bolts", "count": 16, "centre": [ROD[0], ROD_H + 12, TOPZ - 16], "box": [30, 8, 10], "len": 2.4, "size": 0.9, "color": YEL, "mode": "freeze", "look": LOOKAT}, RAIN],
  sfx=[{"type": "pop_c", "at": rel(102, 100)}, {"type": "whoosh_quick", "at": rel(103, 100)}])
S("one_sound", 104, "storm", [D(ROD[0], TOPZ, 180, "dotSmile", talk=False, y=ROD_H, clips=[HELD("castUpBoth")])], cam([ROD[0], ROD_H, TOPZ], [ROD[0] + 8, ROD_H + 22, TOPZ + 14], push=0.1),
  vfx=[props(*ROD_P), TACH(ROD[0], ROD_H + 6.4, TOPZ), {"type": "bolts", "count": 16, "centre": [ROD[0], ROD_H + 12, TOPZ - 6], "box": [24, 6, 16], "len": 2.4, "size": 0.9, "color": YEL, "mode": "freeze", "look": LOOKAT, "seed": 2}],
  sfx=[{"type": "click", "at": rel(105, 104)}, {"type": "bell_pop", "at": rel(107, 104)}])

# ================================================================ 5. home again (lines 22-25)
S("dive", 108, "soft", [D(2, 2, 170, "happyArcs", talk=False, look=[0, 0.4])], cam([0, 10, -18], [5, 4.6, 12], push=0.1),
  vfx=[CAGES, {"type": "bolts", "count": 12, "centre": [0, 4.2, -16], "box": [12.4, 0.4, 22], "len": 1.6, "size": 0.7, "color": YEL, "mode": "dive", "to": [0, 30, -40], "f0": 0, "f1": rel(110, 108) + 20}],
  sfx=[{"type": "whoosh_air", "at": 0}, pop(rel(110, 108)), pop(rel(111, 108))])
S("bin_hug", 112, "soft", [BIN(0, -6, 10, "laugh", clips=[("armsUp", 113)])], cam([0, 5, -6], [4, 6.2, 7], push=0.12),
  vfx=[{"type": "bolts", "path": PY(0, -6, r=1.6, y=3.6), "len": 10, "size": 1.6, "color": YEL, "seed": 7}], sfx=[{"type": "click", "at": rel(114, 112)}, {"type": "click", "at": rel(114, 112) + 5}])
S("shrink", 115, "storm", [], cam([0, 30, -60], [8, 18, -10], push=0.08), vfx=[KING_(open=0.3, crownFrom=1, crownTo=0, c0=0, c1=rel(118, 115), sizeFrom=1, sizeTo=0.25, s0=rel(119, 115), s1=rel(121, 115) + 20, sad=0.6)],
  sfx=[{"type": "pop_soft", "at": rel(118, 115)}, {"type": "whoosh_air", "at": rel(119, 115), "gain": -6}])
S("pillow", 122, "soft", [D(1.6, 0, -20, "blank", talk=False, look=[-0.3, 0.1])], cam([0, 5.4, -1], [2.8, 5.8, 8], push=0.12),
  vfx=[{"type": "stormKing", "pos": [-1.4, 5.6, -2], "size": 0.08, "open": 0.3, "crown": 0, "sad": 0.8}], sfx=[pop(rel(124, 122)), {"type": "pop_soft", "at": rel(128, 122)}])
S("soft_talk", 131, "soft", [D(1.6, 0, -20, "neutralTalk", faces=[(133, "dotSmile")])], close(1.6, 0, side=1.4), vfx=[{"type": "stormKing", "pos": [-1.0, 5.4, -1.6], "size": 0.08, "open": 0.1, "crown": 0, "sad": 0.2}], sfx=[pop(rel(133, 131))])
S("whispers", 134, "soft", [], cam([0, 8, -20], [6, 9, 16], push=0.1, rise=3), vfx=[{"type": "stormKing", "pos": [0, 30, -60], "size": 0.6, "open": 0.05, "crown": 0.2}, {"type": "rain", "count": 900, "centre": [0, 13, -10]}, CAGES] + CAGED,
  sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -16}])

# ================================================================ 6. the egg (lines 26-27)
S("egg", 138, "room", [D(-1, 0, 10, "deadpan", talk=False, look=[0.4, -0.3], faces=[(141, "blank")])], cam([0.4, 3.6, -0.4], [2.4, 5.2, 7], push=0.12),
  vfx=[props(dict(shape="box", pos=[1.2, 1.2, 0.5], size=[1.8, 2.4, 1.4], color="#8a5a34")), TACH(0.8, 3.1, 0.6), props(dict(shape="cyl", pos=[1.6, 2.9, 0.8], size=[0.45, 0.95], color="#fff4a8", glow=1.2)), {"type": "orbs", "mode": "drift", "centre": [1.6, 2.9, 0.8], "box": [0.05, 0.05, 0.05], "count": 1, "colors": ["#fff4a8"], "size": [1.2, 1.2], "glow": 1.4,
       "f0": rel(141, 138)}], sfx=[{"type": "click", "at": rel(140, 138)}, {"type": "bell_pop", "at": rel(142, 138)}, {"type": "riser", "at": rel(141, 138), "gain": -8}])
S("question", 144, "town", [D(0, 0, 0, "dotSmile", faces=[(146, "neutralTalk"), (148, "happyArcs")])], close(0, 0, side=1.2, whip=8), vfx=[TACH(1.4, 6.2, 0.4)], sfx=[whoosh()])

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
story = {"audio": "audio/thunder-pets.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
