"""Writes story.json for 「凧で空を通う世界🪁」 (kite-commute, JP video #11).
usage: python projects/jp/kite-commute/make_story.py   (run from the studio folder)
Cues: P(line, prefix) / L(line) count caption phrases (chunks.txt). WD(phrase) / UF(fraction) are local frames.
New engine pieces (src/engine/vfx/skies.ts): kites (ridden: diamond / eagle / cushion / dragon, backwards), windBag,
tornado, gusts. Old Fuu = cast "fuu" (stands on a `cloud`), Hayate = cast "hayate", the postman = cast "postman"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_story_head.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "..", "_jp4_common.py"), encoding="utf-8").read())

SKY = json.loads(json.dumps(J_DAY)); SKY["fog"]["density"] = 0.0018
STORM = {"sky": {"top": "#4a5a7a", "horizon": "#a8b0b8", "gradientHeight": 0.5, "haze": "#b8bcc4", "hazeHeight": 0.08, "cloudLight": "#d8dce4", "cloudDark": "#5a6070", "cloudCover": 0.6, "cloudScale": 1.1, "cloudSeed": 9},
         "fog": {"color": "#a0a8b4", "density": 0.004}, "post": {**J_DAY["post"], "exposure": 0.98},
         "lights": {"hemi": {"sky": "#c8d0e0", "ground": "#6a6a68", "intensity": 1.3}, "key": {"color": "#f0ecdc", "intensity": 2.4, "from": [0.4, 0.6, 0.6], "shadow": True}}}
SHOPL = {**CLASS_ROOM, "wall": "#f2e6cc", "wallDark": "#e0d2b4", "mortar": "#d6c8a8", "tile": "#d8a868", "tileDark": "#c49450", "floor": "#9a7a52", "floorDark": "#7a5c3a",
         "window": {**CLASS_ROOM["window"], "sky": "#cfe4fa", "glow": 0.9}}
SCENES.update({"sky": dict(set="japanStreet", look="DAY_SUN", lookOverrides=SKY, shadow={"focus": [0, 0, -14], "extent": 60}),
               "storm": dict(set="japanStreet", look="DAY_SUN", lookOverrides=STORM, shadow={"focus": [0, 0, -14], "extent": 60}),
               "work": dict(set="kitchen", setParams=SHOPL, look="INTERIOR_NEUTRAL", lookOverrides=DAY_ROOM_L, shadow={"focus": [0, 3, -4], "extent": 26})})
SCHOOL = [dict(shape="box", pos=[0, 7, -64], size=[22, 14, 8], color="#f2f0ea"), dict(shape="box", pos=[0, 14.3, -64], size=[23, 0.6, 9], color="#8a8e96"),
          dict(shape="box", pos=[0, 16, -64], size=[5, 4, 6], color="#f2f0ea"), dict(shape="cyl", pos=[0, 16.4, -60.9], size=[1.4, 0.2], color="#ffffff", rotX=90),
          dict(shape="box", pos=[0, 16.4, -60.75], size=[0.1, 1.0, 0.05], color="#2a2a2e")] + \
         [dict(shape="box", pos=[-9 + k * 2.6, 3.5 + j * 4, -59.95], size=[1.8, 2.0, 0.05], color="#9ac8e8") for k in range(8) for j in range(3)]
for k in ("sky", "storm"): DRESS[k] = SCHOOL
WALL_KITES = [dict(shape="box", pos=[-6 + k * 3, 6.5 + (k % 2), -10.5], size=[2.0, 2.0, 0.08], color=["#e8483c", "#f6c83a", "#3a8ad8", "#46b87a", "#e86ab0"][k], rotZ=45) for k in range(5)]
DRESS["work"] = WALL_KITES + [dict(shape="box", pos=[0, 2.4, -6], size=[7, 0.3, 3], color="#a87a4a")] + [dict(shape="box", pos=[sx * 3.2, 1.2, -6], size=[0.3, 2.4, 2.6], color="#7a5632") for sx in (-1, 1)]
ROOF = [dict(shape="box", pos=[0, 3, -14], size=[8, 6, 7], color="#f4e2c8"), dict(shape="box", pos=[0, 6.6, -14], size=[9, 1.2, 8], color="#3a5a8a")]
BANNERS = [dict(shape="box", pos=[0, 9.5, z], size=[12, 0.05, 0.05], color="#4a4a50") for z in (-12, -22, -32)] + \
          [dict(shape="box", pos=[-5 + k * 1.25, 9.0, z], size=[0.7, 0.9, 0.05], color=["#e84a5a", "#f6c83a", "#4a9ae8", "#ffffff", "#7ac86a"][k % 5], rotZ=45) for z in (-12, -22, -32) for k in range(9)]

def KITE(path=None, pos=None, shape="diamond", size=3.6, cols=None, **kw):
    d = {"type": "kites", "mode": "one", "shape": shape, "size": size, "tilt": 72, **kw}
    if cols: d["colors"] = cols
    if path: d["path"] = [{"f": f, "pos": list(p)} for f, p in path]
    else: d["pos"] = list(pos)
    return d
def RIDE(ch, x0, z0, x1, z1, y, f1=240, yaw=0, face="deadpan", shape="diamond", size=3.6, cols=None, y1=None, kite_kw=None, **kw):
    """a character standing on a flying kite; returns (actor, kite)"""
    y1 = y if y1 is None else y1
    act = A(ch, x0, z0, yaw, face, path=[{"f": 0, "pos": [x0, z0]}, {"f": f1, "pos": [x1, z1]}], lift=[{"f": 0, "y": y}, {"f": f1, "y": y1, "ease": "linear"}], **kw)
    return act, KITE([(0, (x0, y - 0.05, z0)), (f1, (x1, y1 - 0.05, z1))], shape=shape, size=size, cols=cols, **(kite_kw or {}))
YC = ["#3a8ad8", "#f4f6fa"]          # Yuki's kite: blue and white
BC = ["#8a5a2a", "#f6c83a"]          # Brock's eagle
def FLOCK(c=(0, 18, -30), box=(50, 10, 40), n=18, **kw): return {"type": "kites", "mode": "flock", "count": n, "centre": list(c), "box": list(box), "shape": "mixed", "size": 2.6, **kw}
def GUSTS(c=(0, 16, -20), yaw=90, n=40, **kw): return {"type": "gusts", "centre": list(c), "yaw": yaw, "count": n, **kw}
def TWISTER(**kw): return {"type": "tornado", "pos": [-20, 0, -130], "height": 90, "radius": 30, **kw}
FUU_AT = (0, -20)   # Old Fuu's cloud, high over the town
FY = 22
def FUU(face="neutralTalk", **kw): return A("fuu", FUU_AT[0], FUU_AT[1], 10, face, y=FY, **kw)
def FCLOUD(): return {"type": "cloud", "pos": [FUU_AT[0], FY - 3.4, FUU_AT[1]], "size": 6, "dark": 0.0, "rain": 0, "glow": 0.15}
def BAG(**kw): return {"type": "windBag", "pos": [FUU_AT[0] + 3.2, FY, FUU_AT[1] - 0.6], "size": 0.55, **kw}
FUU_CAM = lambda side=4, dist=11, h=2.2, **kw: cam([FUU_AT[0] + 1.2, FY + 4.4, FUU_AT[1]], [FUU_AT[0] + side, FY + 4.4 + h, FUU_AT[1] + dist], **kw)
HAY = lambda x, z, yaw=0, face="neutralTalk", **kw: A("hayate", x, z, yaw, face, **kw)

# ================================================================ 1. the law (lines 1-4)
a, k = RIDE("yuki", 0, -6, 0, -18, 14, 300, 0, "deadpan", cols=YC, kite_kw={"backwards": True}, talk=False, look=[0, 0.1])
S("law", L(1), "sky", [a], track([0, 15.8, -6], [2.2, 17, 4], [0, 0, -4]), vfx=[k, FLOCK((0, 16, -26), (40, 8, 30), 16)], sound="whoosh", sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "whoosh_air", "at": 10, "gain": -10}])
S("flock", P(1, "空を"), "sky", [], cam([0, 12, -40], [10, 22, 10], push=0.12), vfx=[FLOCK((0, 16, -34), (60, 12, 50), 30)], crowds=CROWD(1, "calm", n=10, area=(-5, -50, 5, -20)), sfx=[pop(4), pop(14)])
S("fuu", L(2), "sky", [FUU("neutralTalk", talk=False, faces=[(P(2, "フウ"), "happyArcs")])], FUU_CAM(), vfx=[FCLOUD(), BAG()], sfx=[{"type": "bell_pop", "at": WD(P(2, "フウ"))}])
S("bag", P(2, "大きな"), "sky", [FUU("dotSmile", talk=False, clips=[HELD("castForward")])], FUU_CAM(side=-4, dist=9, h=0.5), vfx=[FCLOUD(), BAG(rip=None), GUSTS((FUU_AT[0] + 10, FY + 2, FUU_AT[1]), 80, 24)],
  sfx=[{"type": "whoosh_air", "at": WD(P(2, "風を"))}])
S("kids", L(3), "sky", [], cam([0, 9, -50], [6, 6, -22], push=0.12), vfx=[FLOCK((0, 10, -46), (24, 4, 12), 14, size=1.8, shape="diamond", speed=0.08)], sfx=[pop(WD(P(3, "学校")))])
a, k = RIDE("grandma", -4, -10, 4, -12, 8, 240, 90, "dotSmile", shape="cushion", size=4.0, cols=["#c84a6a", "#f6c83a"], talk=False)
S("granny", P(3, "おばあちゃん"), "sky", [a], track([-3, 9.5, -11], [-1, 12, 5], [4, 0, -1]), vfx=[k], sfx=[pop(4), {"type": "pop_soft", "at": WD(P(3, "ざぶとん"))}])
a, k = RIDE("postman", -14, -16, 14, -20, 12, 160, 90, "happyArcs", shape="dragon", size=4.0, cols=["#e8483c", "#f6c83a"], talk=False)
S("postman", L(4), "sky", [a], track([-12, 13.5, -17], [-12, 15, -3], [16, 0, -2]), vfx=[k], sfx=[{"type": "whoosh_quick", "at": 4}, pop(WD(P(4, "町じゅう")))])
S("jam", P(4, "朝は"), "sky", [], cam([0, 14, -30], [6, 12, -6], push=0.12), vfx=[FLOCK((0, 14, -30), (20, 5, 12), 22, speed=0.02, string=True, stringLen=14)], crowds=CROWD(2, "worried", n=10, area=(-5, -40, 5, -24)),
  sfx=[{"type": "pop_b", "at": WD(P(4, "からまって"))}, {"type": "click", "at": WD(P(4, "渋滞"))}])

# ================================================================ 2. the backwards kite (lines 5-8)
a, k = RIDE("yuki", 0, -6, 0, -10, 12, 200, 0, "neutralTalk", cols=YC, kite_kw={"backwards": True}, faces=[(P(5, "ぼくの"), "deadpan")])
S("name", L(5), "sky", [a], track([0, 16.6, -6], [1.4, 17, 2.6], [0, 0, -4]), vfx=[k], sfx=[pop(0), {"type": "bell_pop", "at": WD(P(5, "うしろ"))}])
a, k = RIDE("yuki", -7, -12, 7, -12, 13, 200, -90, "deadpan", cols=YC, kite_kw={"backwards": True}, talk=False, look=[0.3, 0])
S("backwards", P(5, "向きに"), "sky", [a], track([-6, 14, -12], [-6, 15.5, 2], [14, 0, 0]), vfx=[k], sfx=[{"type": "whoosh_short", "at": 4}])
a, k = RIDE("yuki", 0, -48, 0, -56, 10, 120, 0, "deadpan", cols=YC, kite_kw={"backwards": True}, y1=3, talk=False)
S("arrive", L(6), "sky", [a], cam([0, 9, -60], [5, 7, -36], push=0.1), vfx=[k], crowds=CROWD(3, "calm", n=8, area=(-8, -58, 8, -50), walk=0.2), sfx=[{"type": "pop_soft", "at": WD(P(6, "着く"))}])
S("never", P(6, "前を"), "sky", [Y(0, -56, 0, "deadpan", talk=False, y=3)], cam([0, 7.2, -56], [1.2, 7.6, -48], push=0.04), vfx=[KITE(pos=(0, 2.95, -56), cols=YC, backwards=True, yaw=0)], sfx=[pop(4)])
a, k = RIDE("brock", -10, -10, 10, -12, 14, 100, 90, "smug", shape="eagle", size=4.4, cols=BC, look=[-0.3, 0])
S("eagle", L(7), "sky", [a], track([-10, 15.5, -10], [-10, 17, 2], [20, 0, -2]), vfx=[k, GUSTS((0, 15, -12), 90, 16)], sfx=[{"type": "whoosh_quick", "at": 2}, {"type": "whoosh_air", "at": WD(P(7, "速い")), "gain": -6}])
S("hayate", L(8), "work", [HAY(0, -4.4, 0, "neutralTalk", talk=False, faces=[(P(8, "目を"), "nervous")], look=[0, 0]), Y(-3, -1.4, 130, "deadpan", talk=False)], cam([0, 4.2, -4.4], [2.6, 4.6, 4.4], push=0.12),
  vfx=[KITE(pos=(0, 2.7, -6), cols=YC, backwards=True, yaw=90, tilt=88, size=3.0)], sfx=[{"type": "transition", "at": 0}, {"type": "click", "at": WD(P(8, "そらす"))}])
S("tail", P(8, "しっぽ"), "work", [], cam([0, 2.8, -6], [1.4, 5.6, -2.2], push=0.04), vfx=[KITE(pos=(0, 2.7, -6), cols=YC, backwards=True, yaw=90, tilt=88, size=3.0)], sfx=[{"type": "bell_pop", "at": WD(P(8, "前に"))}, pop(WD(P(8, "ハヤテ")))])

# ================================================================ 3. the sneeze (lines 9-13)
S("festival", L(9), "sky", [], cam([0, 9, -22], [4, 4, 4], push=0.18), vfx=[FLOCK((0, 16, -30), (40, 8, 30), 22), props(*BANNERS)], crowds=CROWD(4, "cheer", cheer=0.5, n=20, area=(-5, -36, 5, -12)),
  sfx=[CHEER(-12), {"type": "bell_pop", "at": WD(P(9, "凧祭り"))}])
S("sneeze", L(10), "sky", [FUU("eyesClosedTalk", talk=False, faces=[(P(10, "くしゃみ"), "scream")])], FUU_CAM(side=2, dist=8, h=0.3, shake=IMPACT(rel(P(10, "くしゃみ"), L(10)) + 4)), vfx=[FCLOUD(), BAG()],
  sound="hit", sfx=[{"type": "whoosh_air", "at": WD(P(10, "くしゃみ"))}])
S("rip", L(11), "sky", [], cam([FUU_AT[0] + 3.2, FY + 2, FUU_AT[1] - 0.6], [FUU_AT[0] + 6, FY + 4, FUU_AT[1] + 8], push=0.05, shake=IMPACT(rel(P(11, "びりっ"), L(11)))), vfx=[FCLOUD(), BAG(rip=WD(P(11, "びりっ")))],
  sfx=[{"type": "pop_b", "at": WD(P(11, "びりっ"))}, {"type": "whoosh_quick", "at": WD(P(11, "やぶれた"))}])
S("burst", L(12), "storm", [], cam([0, 18, -30], [8, 14, 6], push=0.1, shake=TREMBLE(0, 60)), vfx=[GUSTS((0, 16, -26), 70, 70, opacity=0.6, speed=1.2), FLOCK((0, 16, -30), (40, 8, 30), 18, speed=0.4), BAG(rip=-100)],
  sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -8}, {"type": "whoosh_air", "at": 0}])
S("twister", L(13), "storm", [], cam([-20, 40, -130], [20, 14, -10], push=0.08), vfx=[TWISTER(form0=0, form1=UF(1.0)), GUSTS((0, 16, -40), 200, 40, opacity=0.5)], crowds=CROWD(5, "panic", n=16, walk=0.4),
  sfx=[{"type": "riser_fear", "at": 0, "gain": -6}, {"type": "hiss", "at": 0, "dur": "shot", "gain": -8}])

# ================================================================ 4. the tornado eats the kites (lines 14-19)
SUCK = lambda f0=0, n=22, **kw: {"type": "kites", "mode": "suck", "count": n, "centre": [0, 16, -40], "box": [50, 10, 40], "shape": "mixed", "size": 2.6, "to": [-20, 26, -130], "f0": f0, "f1": UF(1.4), **kw}
S("pulled", L(14), "storm", [], cam([-10, 20, -80], [16, 14, -4], push=0.08), vfx=[TWISTER(), SUCK()], sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -8}, {"type": "whoosh_air", "at": 10}])
a, k = RIDE("brock", 4, -10, -10, -60, 15, 70, 200, "scream", shape="eagle", size=4.4, cols=BC, y1=24, clips=[HELD("castUpBoth")])
S("brock_sucked", L(15), "storm", [a], track([4, 17, -10], [8, 18, 2], [-10, 3, -30]), vfx=[k, TWISTER(), GUSTS((0, 16, -30), 200, 30)], sfx=[{"type": "whoosh_quick", "at": 4}, {"type": "pop_b", "at": WD(P(15, "吸い"))}])
a1, k1 = RIDE("postman", -6, -20, -14, -60, 14, 90, 200, "scream", shape="dragon", size=4.0, cols=["#e8483c", "#f6c83a"], y1=22, talk=False)
a2, k2 = RIDE("hayate", 6, -16, -8, -56, 12, 90, 200, "scream", cols=["#46b87a", "#f6c83a"], y1=20, talk=False)
S("others", L(16), "storm", [a1, a2], cam([0, 14, -40], [4, 15, 4], push=0.08), vfx=[k1, k2, TWISTER()], sfx=[{"type": "whoosh_air", "at": WD(P(16, "竜の"))}, {"type": "whoosh_air", "at": WD(P(16, "ハヤテ"))}])
S("panic", L(17), "storm", [FUU("worried", talk=False, clips=[("armsUp", L(17))])], FUU_CAM(side=-3, dist=10), vfx=[FCLOUD(), BAG(rip=-100), GUSTS((FUU_AT[0] + 10, FY + 2, FUU_AT[1]), 80, 30, opacity=0.6)],
  sfx=[pop(WD(P(17, "おろおろ")))])
S("tie_or", L(18), "storm", [], cam([FUU_AT[0] + 3.2, FY + 3.2, FUU_AT[1] - 0.6], [FUU_AT[0] + 1, FY + 5, FUU_AT[1] + 7], push=0.05), vfx=[FCLOUD(), BAG(rip=-100)],
  sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "click", "at": WD(P(18, "しばら"))}])
S("cant", L(19), "storm", [], cam([0, 16, -50], [-12, 18, -14], push=0.1, shake=TREMBLE(0, 40)), vfx=[TWISTER(), SUCK(-80, 26), GUSTS((0, 16, -40), 200, 50, opacity=0.6)],
  sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -8}])

# ================================================================ 5. backwards, against the wind (lines 20-23)
a, k = RIDE("yuki", 0, -40, 0, -26, 14, 200, 0, "deadpan", cols=YC, kite_kw={"backwards": True}, talk=False)
S("away", L(20), "storm", [a], track([0, 15.6, -40], [2, 16.6, -30], [0, 0, 14]), vfx=[k, TWISTER(), GUSTS((0, 16, -40), 200, 30)], sfx=[{"type": "bell_pop", "at": WD(P(20, "凧だけ"))}])
S("rule", L(21), "storm", [], cam([0, 15, -30], [16, 16, -30], push=0.06), vfx=[KITE(path=[(0, (0, 15, -24)), (200, (0, 15, -16))], cols=YC, backwards=True, size=4.0), GUSTS((0, 15, -26), 180, 30, opacity=0.6),
  SKYTEXT("風", (0, 19.5, -34), 2.4, color="#ffffff", appear=WD(P(21, "風と"))), SKYTEXT("凧", (0, 19.5, -16), 2.4, color="#3a8ad8", appear=WD(P(21, "反対")))],
  sfx=[pop(WD(P(21, "風と"))), pop(WD(P(21, "反対")))])
a, k = RIDE("yuki", 0, -10, 0, 4, 16, 200, 0, "deadpan", cols=YC, kite_kw={"backwards": True}, talk=False)
S("into_wind", L(22), "storm", [a], track([0, 17.6, -10], [0.8, 18.6, -1], [0, 0, 14]), vfx=[k, GUSTS((0, 17, -8), 0, 40, opacity=0.6, speed=1.0)], sfx=[{"type": "hiss", "at": 0, "dur": "shot", "gain": -10}])
a, k = RIDE("yuki", 0, -6, 0, -4, 16, 120, 0, "deadpan", cols=YC, kite_kw={"backwards": True}, talk=False)
S("that_is", P(22, "つまり"), "storm", [a], cam([0, 20.4, -6], [1.2, 20.6, 1.6], push=0.04), vfx=[k, GUSTS((0, 17, -6), 0, 30, opacity=0.6, speed=1.0)], sfx=[pop(WD(P(22, "うしろ")))])
S("cloud_seen", L(23), "storm", [FUU("worried", talk=False)], cam([FUU_AT[0], FY + 3, FUU_AT[1]], [FUU_AT[0] - 6, FY + 6, FUU_AT[1] + 26], push=0.12), vfx=[FCLOUD(), BAG(rip=-100), GUSTS((FUU_AT[0] + 10, FY + 2, FUU_AT[1]), 80, 30, opacity=0.6)],
  sfx=[{"type": "bell_pop", "at": WD(P(23, "見えた"))}])

# ================================================================ 6. the knot (lines 24-27)
S("tie", L(24), "storm", [FUU("hollowShock", talk=False, faces=[(P(24, "ぐるぐる"), "happyArcs")]), A("yuki", FUU_AT[0] + 3.4, FUU_AT[1] - 0.4, -80, "deadpan", y=FY, talk=False, clips=[("castForward", P(24, "ほどいて"))])],
  FUU_CAM(side=5, dist=9, h=0.6), vfx=[FCLOUD(), BAG(rip=-100, tie0=WD(P(24, "袋の")), tie1=UF(0.95))], sfx=[{"type": "click", "at": WD(P(24, "ほどいて"))}, {"type": "click", "at": WD(P(24, "ぐるぐる"))}, {"type": "click", "at": WD(P(24, "口を"))}])
S("undo", L(25), "storm", [], cam([-20, 40, -130], [20, 16, -10], push=0.08), vfx=[TWISTER(undo0=0, undo1=UF(1.0))], sound="hit", sfx=[{"type": "whoosh_air", "at": WD(P(25, "ほどけた"))}, {"type": "bell_pop", "at": WD(P(25, "ほどけた"))}])
S("float_back", L(26), "sky", [], cam([0, 12, -40], [10, 20, 8], push=0.12), vfx=[FLOCK((0, 16, -36), (50, 10, 40), 24, speed=0.05)], crowds=CROWD(6, "cheer", cheer=0.4, n=14, area=(-5, -50, 5, -20)),
  sfx=[CHEER(-16), pop(10), pop(30)])
S("roof", L(27), "sky", [BR(0, -14, 20, "angryFrown", y=7.2, look=[0.2, 0.1])], cam([0, 9, -14], [3, 8, -3], push=0.1), vfx=[props(*ROOF), KITE(pos=(1.4, 8.4, -14.6), shape="eagle", size=4.4, cols=BC, yaw=30, tilt=30)],
  sfx=[{"type": "pop_b", "at": WD(P(27, "屋根"))}, pop(WD(P(27, "ひっかか")))])

# ================================================================ 7. the backwards day (lines 28-32)
S("thanks", L(28), "sky", [FUU("happyArcs", talk=False, clips=[("presentPlate", P(28, "お礼"))]), A("yuki", FUU_AT[0] + 3.4, FUU_AT[1] - 0.4, -80, "dotSmile", y=FY, talk=False)], FUU_CAM(side=4, dist=10, h=0.8),
  vfx=[FCLOUD(), BAG(tie0=-100, tie1=-90)], sfx=[{"type": "bell_pop", "at": WD(P(28, "お礼"))}])
S("one_day", L(29), "sky", [], cam([0, 14, -30], [12, 14, -2], push=0.1), vfx=[FLOCK((0, 16, -30), (50, 8, 30), 20, backwards=True, yaw=-90), GUSTS((0, 16, -30), -90, 40)],
  sfx=[{"type": "whoosh_air", "at": WD(P(29, "風が"))}, pop(WD(P(29, "うしろ")))])
a, k = RIDE("brock", 10, -12, -10, -12, 14, 220, 90, "angryFrown", shape="eagle", size=4.4, cols=BC, kite_kw={"backwards": True})
S("brock_back", L(30), "sky", [a], track([6, 16, -12], [6, 17, -1], [-20, 0, 0]), vfx=[k, FLOCK((0, 16, -34), (40, 8, 20), 12, backwards=True, yaw=-90)], crowds=CROWD(7, "laugh", n=10, area=(-5, -40, 5, -20)),
  sfx=[pop(WD(P(30, "町じゅう"))), {"type": "whoosh_short", "at": WD(P(30, "飛ぶ"))}])
a, k = RIDE("yuki", 0, -24, 0, -12, 14, 200, 0, "happyArcs", cols=YC, kite_kw={"backwards": True}, talk=False, look=[0, 0.05])
S("forward", L(31), "sky", [a], track([0, 15.8, -24], [1.6, 16.8, -13], [0, 0, 12]), vfx=[k, FLOCK((0, 16, -30), (40, 8, 30), 14, backwards=True, yaw=-90), GUSTS((0, 16, -26), 180, 24)],
  sfx=[{"type": "bell_pop", "at": WD(P(31, "前を"))}])
a, k = RIDE("yuki", 0, -38, 0, -48, 12, 200, 180, "dotSmile", cols=YC, kite_kw={"backwards": True}, talk=False, look=[0, -0.1])
S("school", L(32), "sky", [a], cam([0, 10, -56], [5, 16, -22], push=0.12), vfx=[k], sfx=[pop(WD(P(32, "学校")))])
S("small", P(32, "小さかった"), "sky", [], cam([0, 7, -64], [6, 30, -20], push=0.06, whip=8), vfx=[FLOCK((0, 18, -50), (40, 6, 20), 10, backwards=True, yaw=-90)], sfx=[whoosh()])

finish("kite-commute")
