"""Writes story.json for 「星が落ちてくる世界🌠」 (star-fall, JP video #9).
usage: python projects/jp/star-fall/make_story.py   (run from the studio folder)
Cues: P(line, prefix) / L(line) count caption phrases (chunks.txt). WD(phrase) / UF(fraction) are local frames.
New engine pieces (src/engine/vfx/skies.ts): stars (falling / drift / rise / sky / points), starling (Potsu),
starDeer (the Star Herder). Kira = cast "kira"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_story_head.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "..", "_jp4_common.py"), encoding="utf-8").read())

STARRY = json.loads(json.dumps(NIGHT)); STARRY["sky"]["cloudCover"] = 0.15
BLACK = json.loads(json.dumps(NEWMOON)); BLACK["sky"]["cloudCover"] = 0.0; BLACK["lights"]["hemi"]["intensity"] = 1.25
GLOW = json.loads(json.dumps(NIGHT)); GLOW["sky"].update(top="#16205a", horizon="#4a4a8a", cloudCover=0.1); GLOW["lights"]["hemi"]["intensity"] = 1.7
DARKROOM = {"lights": {"hemi": {"sky": "#5a6290", "ground": "#22202e", "intensity": 1.05}, "key": {"color": "#c8d0ff", "intensity": 1.3, "from": [0.4, 0.6, 0.7], "shadow": True}}, "post": ROOM_L["post"]}
SCENES.update({
    "street": dict(set="japanStreet", setParams={"night": True}, look="DAY_SUN", lookOverrides=STARRY, shadow=SH),
    "black":  dict(set="japanStreet", setParams={"night": True, "lit": 0.2}, look="DAY_SUN", lookOverrides=BLACK, shadow=SH),
    "glow":   dict(set="japanStreet", setParams={"night": True}, look="DAY_SUN", lookOverrides=GLOW, shadow=SH),
    "myroom": dict(set="kitchen", setParams=ROOM, look="INTERIOR_NEUTRAL", lookOverrides=DARKROOM, shadow={"focus": [-4, 3, -4], "extent": 26}),
})
# star lamps along the lane: a pole with a glass cage; the caught star glows inside
LAMP_XZ = [(sx * 5.4, z) for z in (-4, -16, -28, -40) for sx in (-1, 1)]
LAMP_PTS = [[x, 6.9, z] for x, z in LAMP_XZ]
LAMPS = [dict(shape="cyl", pos=[x, 3.0, z], size=[0.14, 6.0], color="#3a3a44") for x, z in LAMP_XZ] + [dict(shape="box", pos=[x, 6.9, z], size=[1.0, 1.2, 1.0], color="#cfe0ff", opacity=0.35) for x, z in LAMP_XZ] + \
        [dict(shape="box", pos=[x, 7.6, z], size=[1.2, 0.2, 1.2], color="#3a3a44") for x, z in LAMP_XZ]
STALL = [dict(shape="box", pos=[0, 1.3, -9], size=[6, 2.6, 2], color="#5a3a5a"), dict(shape="box", pos=[0, 5.4, -9.2], size=[7, 0.3, 3.2], color="#22306a", rotX=10),
         dict(shape="cyl", pos=[-3.2, 2.7, -8.2], size=[0.15, 5.4], color="#3a2a3a"), dict(shape="cyl", pos=[3.2, 2.7, -8.2], size=[0.15, 5.4], color="#3a2a3a")] + \
        [dict(shape="cyl", pos=[-2.4 + k * 0.8, 3.0 + (k % 2) * 0.1, -8.6], size=[0.32, 0.8], color="#cfe8ff", opacity=0.35) for k in range(7)] + \
        [dict(shape="cyl", pos=[-2.0 + k * 0.8, 4.1, -9.4], size=[0.32, 0.8], color="#cfe8ff", opacity=0.35) for k in range(6)]
JARS = [[-2.4 + k * 0.8, 3.0, -8.6] for k in range(7)] + [[-2.0 + k * 0.8, 4.1, -9.4] for k in range(6)]
for k in ("street", "black", "glow"): DRESS[k] = LAMPS
DRESS["myroom"] = [dict(shape="box", pos=[-6.2, 1.1, -3.5], size=[3.4, 0.9, 6.4], color="#6a5a8a"), dict(shape="box", pos=[-6.2, 1.7, -5.8], size=[3.2, 0.5, 1.4], color="#e8e4f0"),
                   dict(shape="box", pos=[2.6, 1.4, -5.6], size=[3, 2.8, 1.6], color="#8a6a48"), dict(shape="box", pos=[2.6, 4.6, -5.8], size=[1.4, 0.06, 0.06], color="#3a3a44")]
NET = lambda x, z, yaw=0: [dict(shape="cyl", pos=[x + 0.9, 4.2, z + 0.5], size=[0.08, 3.4], color="#a8844a", rotZ=-20), dict(shape="cyl", pos=[x + 1.5, 5.9, z + 0.5], size=[0.55, 0.06], color="#e8e8ee", rotX=70)]

def FALL(n=36, c=(0, 16, -24), box=(44, 24, 30), **kw): return {"type": "stars", "mode": "fall", "count": n, "centre": list(c), "box": list(box), **kw}
def LAMPLIGHT(**kw): return {"type": "stars", "mode": "drift", "points": LAMP_PTS, "count": len(LAMP_PTS), "size": [0.8, 1.0], "glow": 0.8, **kw}
def SKY(c=(0, 0, -40), n=140, **kw): return {"type": "stars", "mode": "sky", "count": n, "centre": list(c), "radius": 110, "size": [0.9, 2.0], "glow": 0.75, **kw}
def POTS(pos=None, path=None, size=0.42, **kw):
    d = {"type": "starling", "size": size, "hum": True, **kw}
    if path: d["path"] = [{"f": f, "pos": list(p)} for f, p in path]
    else: d["pos"] = list(pos)
    return d
def DEER(**kw): return {"type": "starDeer", "pos": [0, 0, -105], "size": 1.25, "yaw": 0, "antler": 0.25, **kw}
DEER_HEAD = (0, 56, -78)   # where the head is with DEER() standing at z -105 (size 1.25)
HAND = lambda x, z, y=3.5: [x + 0.15, y, z + 1.25]
KIRA = lambda x, z, yaw=0, face="smug", **kw: A("kira", x, z, yaw, face, **kw)
MAYOR = lambda x, z, yaw=0, face="neutralTalk", **kw: A("mayor", x, z, yaw, face, **kw)

# ================================================================ 1. the law (lines 1-4)
S("law", L(1), "street", [Y(0, -6, 15, "deadpan", talk=False, look=[0.1, 0.3])], cam([0, 7, -12], [2.6, 3.0, 4], push=0.2, rise=1),
  vfx=[FALL(30, (0, 15, -26), (34, 18, 20)), LAMPLIGHT()], crowds=CROWD(1, "cheer", cheer=0.2, n=14, area=(-5, -30, 5, -12)), sound="whoosh", sfx=[{"type": "riser", "at": 0, "gain": -10}, pop(WD(P(1, "星は")))])
S("shower", P(1, "落ちて"), "street", [], cam([0, 12, -34], [9, 16, 6], push=0.12), vfx=[FALL(50, (0, 16, -30), (50, 26, 40)), LAMPLIGHT()], crowds=CROWD(2, "cheer", cheer=0.3, n=20), sfx=[{"type": "whoosh_air", "at": 4, "gain": -8}])
S("nets", L(2), "street", [A("mom", 1.4, -8, -15, "happyArcs", talk=False, look=[0, 0.4], clips=[HELD("castUpBoth")])], med(1.4, -8, side=-2.6, push=0.15),
  vfx=[FALL(24, (0, 14, -14), (24, 16, 16)), props(*NET(1.4, -8)), LAMPLIGHT()], crowds=CROWD(3, "cheer", cheer=0.5, n=18, area=(-5, -30, 5, -14), walk=0.5), sfx=[CHEER(-14), pop(WD(P(2, "アミ")))])
S("firefly", L(3), "street", [A("grandma", 0, -6, 10, "dotSmile", talk=False, look=[0.2, 0.1], clips=[HELD("presentPlate")])], close(0, -6, side=1.6, push=0.05),
  vfx=[{"type": "stars", "mode": "drift", "count": 14, "centre": [0.4, 4.2, -4.8], "box": [3, 2, 1.6], "size": [0.25, 0.4], "glow": 0.9}, LAMPLIGHT()], sfx=[pop(4), pop(WD(P(3, "つかまえる")))])
S("lamps", P(3, "大きい"), "street", [], cam([0, 6, -24], [3, 4.5, 2], push=0.15), vfx=[LAMPLIGHT(size=[1.2, 1.4], glow=0.9)], crowds=CROWD(4, "calm", n=16, walk=0.4), sfx=[{"type": "bell_pop", "at": WD(P(3, "灯り"))}])
POT = [dict(shape="box", pos=[-3, 2.4, -6.4], size=[3, 0.3, 1.8], color="#5a5a62"), dict(shape="cyl", pos=[-3, 3.2, -6.4], size=[0.9, 1.1], color="#2a2a30"), dict(shape="cyl", pos=[-3, 3.8, -6.4], size=[0.95, 0.12], color="#4a4a52")]
S("rice", L(4), "home", [A("mom", -1.2, -4.4, -40, "happyArcs", talk=False, look=[-0.3, -0.1])], cam([-2.4, 3.4, -5.6], [1.6, 5.2, 2.4], push=0.12),
  vfx=[props(*POT), {"type": "stars", "mode": "drift", "points": [[-3, 2.0, -6.4]], "count": 1, "size": [1.1, 1.1], "glow": 1.0}, {"type": "steam", "pos": [-3, 4.2, -6.4], "count": 8, "spread": 0.5, "rise": 3, "size": 1.4, "color": "#f2efe9", "opacity": 0.6}],
  sfx=[{"type": "transition", "at": 0}, pop(WD(P(4, "たく")))])
S("roof", P(4, "たまに"), "street", [], cam([-9, 8, -22], [4, 5, -4], push=0.1), vfx=[{"type": "stars", "mode": "path", "path": [{"f": 0, "pos": [8, 40, -40]}, {"f": 22, "pos": [-10, 9, -22]}], "size": [2.2, 2.2], "tail": 6},
  {"type": "steam", "pos": [-10, 9, -22], "count": 12, "spread": 2, "rise": 5, "size": 3, "color": "#c8c4d0", "opacity": 0.6}, LAMPLIGHT()], sound="hit", sfx=[{"type": "whoosh_air", "at": 0}, {"type": "hit", "at": 22}])

# ================================================================ 2. Yuki and Potsu (lines 5-9)
S("name", L(5), "street", [Y(0, -6, 10, "neutralTalk", faces=[(P(5, "星を"), "deadpan")])], close(0, -6, side=1.4), vfx=[FALL(16, (0, 12, -14), (20, 14, 12)), props(*NET(0, -6)), LAMPLIGHT()], sfx=[pop(0), {"type": "pop_soft", "at": WD(P(5, "下手"))}])
S("grey", L(6), "street", [Y(0, -6, 10, "deadpan", talk=False, look=[0.15, 0.25])], cam([0.4, 4.6, -6], [2.4, 4.8, 2.4], push=0.06),
  vfx=[props(*NET(0, -6)), POTS((1.5, 5.85, -5.4), size=0.36), FALL(14, (0, 14, -16), (24, 14, 12))], sfx=[pop(WD(P(6, "星だけ"))), {"type": "pop_soft", "at": WD(P(6, "ブーン"))}])
S("hum", P(6, "灰色"), "street", [], cam([1.5, 5.85, -5.4], [1.2, 6.0, -3.0], push=0.04), vfx=[props(*NET(0, -6)), POTS((1.5, 5.85, -5.4), size=0.36)], sfx=[{"type": "pop_soft", "at": WD(P(6, "ハミング"))}])
S("room", L(7), "myroom", [Y(-3, -3, 30, "deadpan", talk=False, look=[0.4, 0.05])], cam([-1.4, 3.8, -3.6], [-3.4, 4.6, 5], push=0.12),
  vfx=[POTS((-1.6, 4.4, -4.8), size=0.4, glow=0.25)], sfx=[{"type": "transition", "at": 0}, pop(WD(P(7, "ポツ"))), {"type": "click", "at": WD(P(7, "暗い"))}])
S("kira", L(8), "street", [KIRA(0, -6.6, 0, "smug", clips=[("presentPlate", P(8, "明るい"))])], med(0, -7, side=2, push=0.15, ty=3.8),
  vfx=[props(*STALL), {"type": "stars", "mode": "drift", "points": JARS, "count": len(JARS), "size": [0.5, 0.65], "glow": 1.0}, LAMPLIGHT()], crowds=CROWD(5, "calm", n=10, area=(-6, -30, 6, -16)),
  sfx=[{"type": "money", "at": WD(P(8, "集めて"))}, pop(4)])
S("grandma", L(9), "street", [A("grandma", 0, -6, -10, "neutralTalk", talk=True, faces=[(P(9, "星飼い"), "dotSmile")])], close(0, -6, side=-1.4, push=0.05),
  vfx=[SKY((0, 0, -40), 100, glow=0.6), LAMPLIGHT()], sfx=[pop(2)])

# ================================================================ 3. no stars, the Star Herder (lines 10-13)
S("wait", L(10), "black", [Y(0, -6, 10, "deadpan", talk=False, look=[0, 0.45]), A("mom", 2.2, -7.6, -20, "worried", talk=False, look=[0, 0.45])], med(1, -7, side=2.4, push=0.15),
  vfx=[props(*NET(0, -6)), LAMPLIGHT(glow=0.6)], crowds=CROWD(6, "worried", n=14, area=(-5, -30, 5, -14), walk=0.0), sfx=[{"type": "riser_fear", "at": WD(P(10, "星が")), "gain": -8}])
S("blackout", L(11), "black", [], cam([0, 10, -30], [6, 3, 4], push=0.12, rise=3), vfx=[LAMPLIGHT(glow=0.6)], crowds=CROWD(7, "worried", n=16, walk=0.0), sfx=[{"type": "hit", "at": WD(P(11, "真っ黒"))}])
S("deer_in", L(12), "black", [], cam([0, 30, -90], [2, 3, -4], push=0.08), vfx=[DEER(path=[{"f": 0, "pos": [0, 0, -140]}, {"f": 140, "pos": [0, 0, -105]}], walk=True), LAMPLIGHT(glow=0.6)],
  crowds=CROWD(8, "panic", n=16, area=(-5, -40, 5, -20), walk=0.2), sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -6}, {"type": "hit", "at": 40, "gain": -8}, {"type": "hit", "at": 90, "gain": -8}])
S("antlers", P(12, "角に"), "black", [], cam([DEER_HEAD[0], DEER_HEAD[1] + 6, DEER_HEAD[2]], [14, 44, -40], push=0.08), vfx=[DEER()], sfx=[{"type": "bell_pop", "at": WD(P(12, "星座"))}, pop(WD(P(12, "星飼い")))])
S("empty", L(13), "black", [], cam([DEER_HEAD[0], DEER_HEAD[1] + 5, DEER_HEAD[2]], [-18, 50, -46], push=0.06), vfx=[DEER(antler=0.12)], sfx=[{"type": "pop_soft", "at": WD(P(13, "空っぽ"))}])

# ================================================================ 4. the stars go home (lines 14-17)
S("call", L(14), "black", [], cam([0, 30, -100], [-3, 5, -14], push=0.08, shake=TREMBLE(rel(P(14, "鳴いた"), L(14)), 30)), vfx=[DEER(call=WD(P(14, "鳴いた")))],
  sound="hit", sfx=[{"type": "whoosh_air", "at": WD(P(14, "鳴いた"))}, {"type": "riser", "at": 0, "gain": -8}])
S("lamps_out", P(14, "すると"), "black", [], cam([0, 7, -18], [4, 3.2, 4], push=0.15), vfx=[{"type": "stars", "mode": "rise", "points": LAMP_PTS, "count": len(LAMP_PTS), "f0": rel(P(14, "飛び出した"), P(14, "すると")) - 10, "f1": UF(1.0), "to": 50, "size": [1.0, 1.2]}],
  crowds=CROWD(9, "panic", n=16, area=(-5, -32, 5, -14), walk=0.1), sfx=[pop(WD(P(14, "飛び出した"))), {"type": "whoosh_quick", "at": WD(P(14, "飛び出した"))}])
S("jars", L(15), "black", [KIRA(0, -6.6, 0, "hollowShock", talk=False, look=[0, 0.4])], med(0, -7, side=-2, push=0.12, ty=3.8),
  vfx=[props(*STALL), {"type": "stars", "mode": "rise", "points": JARS, "count": len(JARS), "f0": rel(P(15, "割れた"), L(15)) - 6, "f1": UF(1.0), "to": 40, "size": [0.5, 0.7]}], sfx=[{"type": "pop_b", "at": WD(P(15, "割れた"))}, {"type": "pop_c", "at": rel(P(15, "割れた"), L(15)) + 3}])
S("thousands", P(15, "何千"), "black", [], cam([0, 6, -30], [12, 2, 6], push=0.1, rise=5), vfx=[{"type": "stars", "mode": "rise", "count": 140, "centre": [0, 6, -30], "box": [40, 6, 40], "f0": 0, "f1": UF(1.0), "to": 70, "size": [0.6, 1.2]}, DEER(antler=0.2)],
  crowds=CROWD(10, "cheer", cheer=0.2, n=18, walk=0.0), sfx=[{"type": "whoosh_air", "at": 0, "gain": -8}, CHEER(-18)])
S("still_dark", L(16), "black", [Y(0, -6, 10, "deadpan", talk=False, look=[0, 0.5])], cam([0, 9, -14], [2, 3, 3], push=0.12), vfx=[SKY(glow=0.2)], sfx=[{"type": "pop_soft", "at": WD(P(16, "暗い"))}])
S("search", L(17), "black", [], cam([0, 26, -80], [3, 6, -16], push=0.1), vfx=[DEER(path=[{"f": 0, "pos": [-10, 0, -100]}, {"f": 200, "pos": [6, 0, -96]}], walk=True, turn0=0, turn1=60, turnTo=-30, eyes=1.6)],
  sfx=[{"type": "hit", "at": 20, "gain": -12}, {"type": "hit", "at": 70, "gain": -12}])

# ================================================================ 5. the first star (lines 18-20)
S("first", L(18), "black", [], cam([0, 50, -120], [0, 8, -20], push=0.06, rise=4), vfx=[SKY((0, 0, -60), 160, glow=0.22), {"type": "orbs", "mode": "drift", "centre": [0, 60, -150], "box": [2, 2, 2], "count": 1, "colors": ["#8a8aa6"], "size": [6, 6], "glow": 0.25}],
  sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "bell_pop", "at": WD(P(18, "最初"))}])
S("kira_offer", L(19), "black", [KIRA(0, -6.6, 10, "worried", talk=False, look=[0, 0.5], clips=[HELD("presentPlate")])], cam([0, 6, -6.6], [1.6, 3.4, 3], push=0.08),
  vfx=[{"type": "stars", "mode": "drift", "points": [HAND(0, -6.6, 3.9)], "count": 1, "size": [0.9, 0.9], "glow": 1.1}, DEER(pos=[0, 0, -60])], sfx=[pop(WD(P(19, "さし出した")))])
S("no", P(19, "シカは"), "black", [], cam([0, 42, -40], [10, 38, -6], push=0.05), vfx=[DEER(pos=[0, 0, -60], turn0=0, turn1=10, turnTo=-25)], sfx=[{"type": "whoosh_short", "at": 4}])
S("mayor", L(20), "black", [MAYOR(0, -6.6, -10, "nervous", talk=False, look=[0, 0.5], clips=[HELD("presentPlate")])], cam([0, 6, -6.6], [-1.6, 3.4, 3], push=0.08),
  vfx=[{"type": "stars", "mode": "drift", "points": [HAND(0, -6.6, 3.9)], "count": 1, "size": [1.0, 1.0], "glow": 1.1, "colors": ["#ffcf3a"]}, DEER(pos=[0, 0, -60], turn=25)], sfx=[{"type": "money", "at": 4}, {"type": "pop_b", "at": WD(P(20, "ちがった"))}])

# ================================================================ 6. Potsu (lines 21-25)
S("pocket", L(21), "black", [Y(0, -6, 10, "hollowShock", talk=False, look=[0.2, -0.35])], close(0, -6, side=1.4, push=0.05), vfx=[POTS((0.95, 2.6, -5.1), size=0.3)],
  sfx=[{"type": "pop_soft", "at": WD(P(21, "ブーン"))}, {"type": "pop_soft", "at": WD(P(21, "鳴った"))}])
S("potsu", L(22), "black", [], cam([0.95, 2.8, -3.6], [0.95, 2.6, -5.1], push=0.04, whip=4), vfx=[POTS((0.95, 2.6, -5.1), size=0.3)], sfx=[whoosh(), {"type": "bell_pop", "at": 6}])
S("turn", L(23), "black", [Y(0, -6, 180, "deadpan", talk=False, look=[0, 0.5])], cam([0, 30, -60], [2.5, 3.2, 2], push=0.04), vfx=[DEER(pos=[0, 0, -64], turn0=0, turn1=UF(0.9), turnTo=0, bow=None, eyes=1.6)],
  sfx=[{"type": "riser", "at": 0, "gain": -10}])
S("palm", L(24), "black", [Y(0, -6, 10, "deadpan", talk=False, look=[0, -0.3], clips=[HELD("presentPlate")])], close(0, -6, side=-1.4, push=0.04), vfx=[POTS(HAND(0, -6), size=0.34)], sfx=[pop(WD(P(24, "のせた")))])
S("sorry", L(25), "black", [Y(0, -6, 10, "eyesClosedTalk", talk=True, clips=[HELD("presentPlate")], faces=[(P(25, "言って"), "dotSmile")])], cam([0, 4.2, -6], [0.8, 4.4, 2], push=0.04),
  vfx=[POTS(HAND(0, -6), size=0.34)], sfx=[{"type": "pop_soft", "at": 4}])

# ================================================================ 7. the sky lights up (lines 26-30)
RISE = [(0, HAND(0, -6)), (40, (0.4, 6.5, -7)), (110, (0.8, 18, -20)), (200, (0, 40, -50))]
S("rise", L(26), "black", [Y(0, -6, 10, "dotSmile", talk=False, look=[0, 0.5])], track([0.2, 5, -7], [2, 3.4, 3], [0, 10, -10], push=0.0), vfx=[POTS(path=RISE, size=0.34, glowFrom=0.1, glowTo=0.4, f0=40, f1=200)],
  sfx=[{"type": "pop_soft", "at": WD(P(26, "ハミング"))}, {"type": "whoosh_air", "at": WD(P(26, "空へ"))}])
S("brighter", L(27), "black", [], cam([0, 26, -40], [4, 6, 4], push=0.1), vfx=[POTS(path=[(0, (0, 20, -30)), (90, (0, 38, -60))], size=0.9, glowFrom=0.3, glowTo=1.0, f0=0, f1=UF(1.0))], sfx=[{"type": "riser", "at": 0, "gain": -8}])
S("white", L(28), "glow", [], cam([0, 60, -120], [0, 10, -10], push=0.06), vfx=[POTS((0, 62, -120), size=4.0, glow=1.0), SKY((0, 0, -60), 40, light0=0, light1=UF(1.0), **{"from": [0, 62, -120]})],
  sound="hit", sfx=[{"type": "bell_pop", "at": WD(P(28, "白く"))}])
S("light_up", L(29), "glow", [Y(0, -6, 10, "happyArcs", talk=False, look=[0, 0.5])], cam([0, 18, -40], [2, 2.2, 4], push=0.1), vfx=[POTS((0, 62, -120), size=4.0, glow=1.0), SKY((0, 0, -60), 180, light0=0, light1=UF(0.95), **{"from": [0, 62, -120]}), LAMPLIGHT(glow=0.4)],
  sfx=[pop(10), pop(30), pop(50), {"type": "bell_pop", "at": WD(P(29, "もって"))}])
S("bow", L(30), "glow", [Y(0, -6, 180, "dotSmile", talk=False, look=[0, 0.5])], cam([0, 30, -60], [2.5, 3.2, 2], push=0.04), vfx=[DEER(pos=[0, 0, -64], antler=1.0, bow0=0, bow1=WD(P(30, "空へ")), rise0=WD(P(30, "空へ")), rise1=rel(L(31), L(30)) + 30), SKY(glow=0.8)],
  sfx=[{"type": "bell_pop", "at": WD(P(30, "さげて"))}, {"type": "whoosh_air", "at": WD(P(30, "空へ"))}])

# ================================================================ 8. now (lines 31-34)
S("dimmest", L(31), "glow", [], cam([0, 7, -24], [5, 3, 4], push=0.15), vfx=[SKY(glow=0.85), FALL(14, (0, 18, -30), (40, 20, 30), glow=0.7), LAMPLIGHT(glow=0.4)], crowds=CROWD(11, "cheer", cheer=0.4, n=18, walk=0.2),
  sfx=[CHEER(-16)])
S("no_lamp", L(32), "myroom", [Y(-3, -3, 30, "deadpan", talk=False, look=[0.3, 0.1])], cam([-1.4, 3.8, -3.6], [-3.4, 4.6, 5], push=0.12), sfx=[{"type": "transition", "at": 0}, {"type": "click", "at": WD(P(32, "灯り"))}])
S("window", L(33), "myroom", [Y(-1, -2.6, 180, "deadpan", talk=False, look=[0.2, 0.1])], cam([0.4, 6.4, -6.6], [-1.6, 5.2, 0.8], push=0.08), vfx=[POTS((0.4, 7.4, -6.6), size=0.24, sleepy=True, glow=0.2)],
  sfx=[{"type": "pop_soft", "at": WD(P(33, "ハミング"))}])
S("lookalike", L(34), "myroom", [Y(-1, -2.6, 20, "dotSmile", talk=False, look=[0.3, 0.3])], close(-1, -2.6, side=-1.4, push=0.05, whip=-6), vfx=[POTS((0.8, 6.0, -4.0), size=0.22, glow=0.2)], sfx=[whoosh(), {"type": "pop_soft", "at": 10}])

finish("star-fall")
