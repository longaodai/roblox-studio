"""Writes story.json for 'Tàu lên mặt trăng' (Ngày kì lạ 19, Đậu Hũ Đây).
usage: python projects/vn/moon-train/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (142 phrases, 102 s).
New engine pieces: vfx moonFace / moonTrain (src/engine/vfx/wonder.ts), accessories lanternHead / bunnyEars."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
NIGHT_SKY = {"top": "#070b24", "horizon": "#283466", "gradientHeight": 0.55, "haze": "#2a3666", "hazeHeight": 0.05, "cloudLight": "#3a4a80", "cloudDark": "#0a0f2a", "cloudCover": 0.18, "cloudScale": 1.3, "cloudSeed": 7}
MOON_POST = {**NIGHT_POST, "bloom": {"strength": 0.42, "radius": 0.8, "threshold": 0.86}, "grade": {**NIGHT_POST["grade"], "gain": [0.95, 0.98, 1.08]}}
def NIGHT_LOOK(key=2.4, hemi=1.3, fog=0.006): return {"sky": NIGHT_SKY, "post": MOON_POST, "fog": {"color": "#1a2244", "density": fog},
    "lights": {"hemi": {"sky": "#8a96d0", "ground": "#2a2a3a", "intensity": hemi}, "key": {"color": "#dce6ff", "intensity": key, "from": [-0.3, 0.7, 0.6], "shadow": True}}}
STATION_L = {"sky": {**NIGHT_SKY, "top": "#02030c", "horizon": "#0c1030", "cloudCover": 0.0}, "post": MOON_POST, "fog": {"color": "#0c1030", "density": 0.004},
             "lights": {"hemi": {"sky": "#e8ecff", "ground": "#8a8ca0", "intensity": 1.25}, "key": {"color": "#fff6e0", "intensity": 1.9, "from": [0.4, 0.6, 0.7], "shadow": True}}}
BRIGHTNIGHT = {**NIGHT_LOOK(3.4, 2.0, 0.004), "sky": {**NIGHT_SKY, "top": "#1a2a6a", "horizon": "#6a80c8", "haze": "#7a90d0"}}
SCENES.update({
    "roof":   dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.7}}, look="NIGHT_EMBER", lookOverrides=NIGHT_LOOK(), shadow={"focus": [0, 6, -4], "extent": 40}),
    "dimroof": dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.5}}, look="NIGHT_EMBER", lookOverrides=NIGHT_LOOK(1.0, 0.8, 0.01), shadow={"focus": [0, 6, -4], "extent": 40}),
    "brightroof": dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.9}}, look="NIGHT_EMBER", lookOverrides=BRIGHTNIGHT, shadow={"focus": [0, 6, -4], "extent": 40}),
    "sky":    dict(set="aerialKingdoms", look="NIGHT_EMBER", lookOverrides={**NIGHT_LOOK(1.6, 1.0, 0.0012)}, shadow={"focus": [0, 30, -20], "extent": 90}),
    "station": dict(set="nightField", setParams={"houses": {"count": 0}, "ground": {"dark": "#bfc2d0", "light": "#eceef6"}}, look="NIGHT_EMBER", lookOverrides=STATION_L, shadow={"focus": [0, 0, -10], "extent": 50}),
})
RY = 6.0
def ROOF(x, z, w=12, d=9, y=RY, col="#8a3a30"):
    return [dict(shape="box", pos=[x, y - 0.35, z], size=[w, 0.7, d], color=col), dict(shape="box", pos=[x, y - 0.05, z], size=[w - 0.6, 0.12, d - 0.6], color="#9a4a3a"),
            dict(shape="box", pos=[x, y / 2 - 0.4, z], size=[w - 1.2, y - 0.8, d - 1.2], color="#8a8070"),
            dict(shape="box", pos=[x - w / 2 + 1.4, y + 0.9, z - d / 2 + 1.2], size=[1.0, 1.8, 1.0], color="#5a4a40")]
ROOFS = ROOF(0, -2) + ROOF(-15, -14, 11, 8, 7.5, "#3a4a7a") + ROOF(14, -20, 12, 9, 8.5, "#2a5a4a") + ROOF(-6, -34, 13, 9, 6.5, "#7a4a2a")
DRESS.update({"roof": ROOFS, "dimroof": ROOFS, "brightroof": ROOFS})
STARS = lambda c=(0, 70, -160), n=110: {"type": "orbs", "mode": "drift", "centre": list(c), "box": [260, 70, 40], "count": n, "colors": ["#ffffff", "#dfe8ff", "#fff4c8"], "size": [0.4, 0.9], "glow": 0.9, "twinkle": 0.7}
def CHIMES(x0=-16, x1=16, z=-14, n=11, y=12):
    it = []
    for k in range(n):
        x = x0 + (x1 - x0) * k / (n - 1); h = 2.5 + (k * 7 % 5)
        it += [dict(shape="box", pos=[x, y + 6 - h / 2, z - (k % 3) * 4], size=[0.04, h, 0.04], color="#c8ccd8"), dict(shape="box", pos=[x, y + 6 - h - 0.4, z - (k % 3) * 4], size=[0.7, 0.7, 0.2], color="#fff2a0", rotZ=45, glow=2.0)]
    return it
MOON = lambda **kw: {"type": "moonFace", "pos": [0, 52, -170], "size": 28, **kw}
def TRAIN(path, f0=0, f1=60, **kw): return {"type": "moonTrain", "path": path, "f0": f0, "f1": f1, **kw}
DOWN_PATH = [[-140, 90, -170], [-60, 50, -110], [-10, 24, -50]]
TICKET = lambda x, y, z: dict(shape="box", pos=[x, y, z], size=[0.9, 0.5, 0.05], color="#ffd040", glow=1.6)
NOTES = lambda c, n=6: {"type": "orbs", "mode": "drift", "centre": list(c), "box": [3, 2, 2], "count": n, "colors": ["#fff2a0", "#c8e0ff"], "size": [0.25, 0.45], "glow": 1.0, "twinkle": 0.8}

# ---------------------------------------------------------------- people
D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **{"y": RY, **kw})
BIN = lambda x, z, yaw=0, face="angryTalk", **kw: A("bin", x, z, yaw, face, **{"y": RY, "talk": False, **kw})
COND = lambda x, z, yaw=0, face="neutralTalk", **kw: A("conductor", x, z, yaw, face, **{"talk": False, **kw})
RAB = lambda x, z, yaw=0, face="dotSmile", **kw: A("rabbit", x, z, yaw, face, **{"talk": False, "scale": 0.55, **kw})
def STREETCROWD(seed=1, mood="calm", n=14, area=(-10, -40, 10, -16), cheer=0.0, **kw): return [crowd(list(area), n, "water", 0, cheer, seed, mood=mood, variety=24, **kw)]
RC = lambda tx, tz, ty=RY + 4.4, **kw: cam([tx, ty, tz], [tx + 2.6, ty + 0.8, tz + 11], **kw)
RCLOSE = lambda tx, tz, ty=RY + 4.7, side=1.5, **kw: cam([tx, ty, tz], [tx + side, ty + 0.3, tz + 7.6], **kw)
SHOUT = lambda at=0: {"type": "crowd_cheer", "at": at, "dur": "shot", "gain": -10}

# ================================================================ 1. the law (lines 1-3)
S("station_moon", 0, "roof", [D(0, -2, 10, "happyArcs", look=[0, -0.06], talk=False)], cam([0, 30, -80], [3, RY + 6, 10], push=0.1, rise=2),
  vfx=[MOON(), STARS(), TRAIN(DOWN_PATH, 0, 120)], sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -8}, {"type": "bell_pop", "at": 20}])
S("train_down", 4, "sky", [], cam([-20, 40, -80], [20, 46, -10], push=0.15), vfx=[MOON(pos=[0, 70, -260], size=40), STARS((0, 80, -240)), TRAIN([[-120, 80, -200], [-40, 50, -120], [10, 30, -60], [30, 10, -20]], 0, 110)],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "bell_pop", "at": rel(7, 4)}])
S("shout_law", 10, "roof", [BIN(-4, -3, 10, "scream", clips=[("armsUp", 10)], look=[0, -0.06]), A("dauhu", 2, -2, -10, "blank", y=RY, talk=False, look=[-0.04, 0])],
  RC(-1, -2.6, push=0.18), vfx=[MOON(), STARS(), TRAIN([[-60, 40, -80], [-6, RY + 2, -14]], 0, rel(13, 10) + 10)], crowds=STREETCROWD(1, "cheer", cheer=0.8), sfx=[SHOUT(0), {"type": "pop_b", "at": rel(12, 10)}])

# ================================================================ 2. the quietest voice (lines 4-7)
S("name", 14, "roof", [D(0, -2, 10, "neutralTalk", faces=[(15, "smug")])], RCLOSE(0, -2), vfx=[MOON(), STARS()], sfx=[pop()])
S("tiny_shout", 17, "roof", [D(0, -2, 30, "scream", clips=[("armsUp", 17)], talk=False, faces=[(19, "deadpan")]), A("bin", 2.4, -2.8, -40, "blank", y=RY, talk=False, faces=[(20, "dotSmile")], look=[-0.04, 0])],
  RC(1, -2.4, push=0.18), vfx=[MOON(), STARS(), NOTES((0.2, RY + 6.2, -1.4), 3)], sfx=[{"type": "pop_soft", "at": 4, "gain": -10}])
S("never_stops", 21, "roof", [D(0, -2, 0, "worried", look=[0, -0.06], talk=False)], cam([0, 14, -30], [1.5, RY + 4.4, 7], push=0.12),
  vfx=[MOON(), STARS(), TRAIN([[-80, 50, -100], [-20, 30, -60], [60, 40, -90]], 0, rel(24, 21) + 20)], sfx=[{"type": "whoosh_air", "at": 6}, {"type": "clock_tick", "at": rel(23, 21), "dur": 1.2, "gain": -12}])
S("bin_birds", 25, "roof", [BIN(-15, -14, 15, "scream", y=7.5, clips=[("armsUp", 25)])], RC(-15, -14, ty=7.5 + 4.4, push=0.18, shake=TREMBLE(4, 20)),
  vfx=[MOON(), STARS(),
       {"type": "props", "items": [dict(shape="box", pos=[-17.5 + k * 1.6, 13.8, -15.5], size=[0.7, 0.35, 0.4], color="#2a2a34", rotZ=30 * k, vel=[0.02 * (k - 1), -0.12, 0]) for k in range(3)]}],
  sfx=[{"type": "pop_c", "at": rel(27, 25)}])
S("bin_rides", 28, "roof", [BIN(-15, -14, 20, "smug", y=7.5, clips=[HELD("castUpBoth")], faces=[(30, "laugh")])], RCLOSE(-15, -14, ty=7.5 + 4.7, side=-1.3),
  vfx=[MOON(), STARS(), props(TICKET(-14.2, 7.5 + 5.6, -12.8))], sfx=[{"type": "money", "at": rel(29, 28), "gain": -10}])

# ================================================================ 3. the moon goes out (lines 8-10)
S("everyone", 31, "roof", [BIN(-15, -14, 15, "scream", y=7.5, clips=[("armsUp", 31)]), A("dauhu", 0, -2, 10, "nervous", y=RY, talk=False)],
  cam([0, 12, -14], [10, 15, 16], push=0.15), vfx=[MOON(), STARS()], crowds=STREETCROWD(2, "cheer", cheer=0.9, n=16), sfx=[SHOUT(0), {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -6}])
S("brakes", 35, "sky", [], cam([0, 32, -60], [24, 30, -16], push=0.1, shake=IMPACT(rel(36, 35))),
  vfx=[MOON(pos=[0, 70, -260], size=40), STARS((0, 80, -240)), TRAIN([[-120, 80, -170], [-40, 46, -90], [-6, 32, -60]], 0, rel(37, 35))],
  sound="hit", sfx=[{"type": "whoosh_air", "at": 0}, {"type": "hiss", "at": rel(36, 35), "gain": -4}])
S("fading", 38, "dimroof", [D(0, -2, 0, "hollowShock", look=[0, -0.07], talk=False)], cam([0, 24, -60], [2, RY + 4.6, 8], push=0.12),
  vfx=[MOON(brightFrom=1.0, brightTo=0.35, f0=0, f1=70, eyes=0.5, bags=0.9), STARS(n=60)], sfx=[{"type": "riser_fear", "at": 0, "gain": -6}])

# ================================================================ 4. the lantern-head conductor (lines 11-14)
S("conductor", 42, "dimroof", [COND(0, -4, 0, "neutralTalk", y=RY, clips=[WALK()], path=[{"f": 0, "pos": [0, -9]}, {"f": 50, "pos": [0, -4]}])],
  cam([0, RY + 4.8, -5], [2.4, RY + 5.6, 7], push=0.12), vfx=[TRAIN([[-24, RY + 0.4, -10], [12, RY + 0.4, -10]], -1, 0, smoke=False), MOON(bright=0.35, eyes=0.5, bags=0.9)],
  sfx=[{"type": "click", "at": 0}, {"type": "pop_soft_in", "at": rel(45, 42)}])
S("grandma_moon", 47, "dimroof", [COND(0, -4, 10, "neutralTalk", y=RY, clips=[("pointUp", 48)])], cam([0, RY + 5.4, -4], [1.6, RY + 5.6, 3.8], push=0.08),
  vfx=[MOON(bright=0.35, eyes=0.4, bags=1.0), STARS(n=60)], sfx=[pop()])
S("tired_moon", 50, "sky", [], cam([0, 60, -230], [6, 50, -120], push=0.18), vfx=[MOON(pos=[0, 60, -240], size=40, bright=0.4, eyes=0.35, bags=1.0), STARS((0, 70, -260))],
  sfx=[{"type": "clock_tick", "at": 0, "dur": 1.6, "gain": -10}, {"type": "crowd_cheer", "at": rel(51, 50), "dur": "shot", "gain": -16}])
S("forever", 54, "dimroof", [D(0, -2, 0, "hollowShock", look=[0, -0.07], talk=False), BIN(-4, -3, 10, "hollowShock", look=[0, -0.07])], RC(-1.6, -2.6, push=0.15),
  vfx=[MOON(brightFrom=0.35, brightTo=0.2, f0=0, f1=40, eyes=0.3, bags=1.0)], sfx=[{"type": "riser_fear", "at": 0, "gain": -8}])
S("lullaby_job", 57, "dimroof", [COND(0, -4, 0, "neutralTalk", y=RY, clips=[("shrugOut", 57)], faces=[(61, "neutralTalk")])], cam([0, RY + 5.4, -4], [-1.6, RY + 5.6, 4.0], push=0.08),
  vfx=[MOON(bright=0.25, eyes=0.3, bags=1.0), NOTES((0, RY + 7.4, -3.6), 4)], sfx=[{"type": "pop_soft", "at": rel(61, 57)}])

# ================================================================ 5. Bin sings (lines 15-16)
S("push_bin", 63, "dimroof", [BIN(-1.6, -2.8, 20, "smug", clips=[("handUpQuick", 65)], faces=[(65, "angryTalk")]), COND(2.6, -3.4, -40, "neutralTalk", y=RY)],
  RC(0.4, -3, push=0.18), crowds=STREETCROWD(3, "cheer", cheer=0.6, n=12), sfx=[{"type": "crowd_cheer", "at": 0, "dur": 1.2, "gain": -10}])
S("bin_sings", 66, "dimroof", [BIN(-1.6, -2.8, 10, "scream", clips=[("armsUp", 66)])], RCLOSE(-1.6, -2.8, side=1.3, shake=TREMBLE(0, 40)),
  vfx=[{"type": "props", "items": [dict(shape="box", pos=[-2.6 + k * 1.2, RY + 8.4, -4], size=[0.7, 0.35, 0.4], color="#2a2a34", rotZ=30 * k, vel=[0.0, -0.16, 0]) for k in range(3)]}],
  sound="hit", sfx=[{"type": "riser_fear", "at": 0, "gain": -4}, {"type": "pop_c", "at": rel(67, 66)}])
S("half_dark", 69, "sky", [], cam([0, 60, -230], [6, 50, -120], push=0.18, shake=TREMBLE(0, 20)), vfx=[MOON(pos=[0, 60, -240], size=40, brightFrom=0.35, brightTo=0.15, f0=0, f1=30, eyes=0.2, bags=1.0), STARS((0, 70, -260), 40)],
  sfx=[{"type": "thunder", "at": 2, "gain": -10}])

# ================================================================ 6. the quietest voice gets on (lines 17-19)
S("you", 71, "dimroof", [COND(1.6, -3.4, -40, "neutralTalk", y=RY, clips=[("pointUp", 73)]), D(-1.4, -2.6, 40, "blank", faces=[(74, "hollowShock")], talk=False)],
  RC(0, -3, push=0.18), vfx=[MOON(bright=0.18, eyes=0.2, bags=1.0)], sfx=[{"type": "whoosh_short", "at": 0}, {"type": "bell_pop", "at": rel(76, 71)}])
S("on_board", 77, "dimroof", [D(-1, -6.4, 15, "bigHappy", clips=[("armsUp", 79)], talk=False)],
  cam([0, RY + 4.4, -6], [3.4, RY + 5.0, 6], push=0.12), vfx=[TRAIN([[-24, RY + 0.4, -10], [12, RY + 0.4, -10]], -1, 0, smoke=False), props(TICKET(0.8, RY + 3.4, -1.0))],
  sfx=[{"type": "riser_burst", "at": rel(79, 77), "gain": -10}, {"type": "click", "at": 30}])
S("ride_up", 80, "sky", [], cam([-20, 30, -18], [8, 30, 16], push=0.1, rise=4),
  vfx=[TRAIN([[-60, 14, 10], [-10, 36, -30], [20, 60, -90]], -30, rel(82, 80) + 60), props(*CHIMES(-30, 30, -60, 13, 44)), STARS((0, 80, -200)), MOON(pos=[30, 110, -300], size=40, bright=0.2, eyes=0.2)],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "bell_pop", "at": rel(82, 80)}, {"type": "bell_pop", "at": rel(84, 80), "gain": -4}])
S("chimes", 82, "sky", [], cam([0, 47, -36], [10, 46, -10], push=0.1),
  vfx=[props(*CHIMES(-14, 14, -34, 11, 41)), STARS((0, 80, -160)), TRAIN([[-50, 42, -40], [40, 50, -46]], 0, rel(85, 82) + 30, size=0.9)],
  sfx=[{"type": "bell_pop", "at": 4}, {"type": "bell_pop", "at": 18, "gain": -4}, {"type": "bell_pop", "at": 32, "gain": -8}])

# ================================================================ 7. the moon station (lines 20-23)
GM = lambda **kw: MOON(pos=[0, 13, -40], size=15, **kw)
S("station", 85, "station", [RAB(-3, -6, 30, "dotSmile", clips=[WALK()], to=[-1, -4]), RAB(3, -9, -30, "happyArcs", clips=[WALK()], to=[1.6, -7]), A("dauhu", 0, 0, 0, "blank", talk=False, look=[0, 0.02])],
  cam([0, 5, -8], [2.4, 6.4, 10], push=0.15), vfx=[STARS((0, 60, -120)), GM(bright=0.3, eyes=0.2, bags=1.0)], sfx=[{"type": "transition", "at": 0, "gain": -6}, {"type": "pop_soft", "at": rel(88, 85), "gain": -10}, {"type": "pop_soft", "at": rel(89, 85), "gain": -12}])
S("tiptoe", 88, "station", [RAB(0, -3, 20, "dotSmile", clips=[WALK()], path=[{"f": 0, "pos": [-2, -3]}, {"f": 60, "pos": [1, -2]}], look=[0.03, 0])], cam([0, 1.6, -2.5], [1.6, 2.8, 3.4], push=0.1),
  vfx=[STARS((0, 60, -120))], sfx=[{"type": "pop_soft", "at": 6, "gain": -14}, {"type": "pop_soft", "at": 22, "gain": -14}, {"type": "pop_soft", "at": 38, "gain": -14}])
S("grandma", 91, "station", [A("dauhu", 0, -10, 180, "hollowShock", talk=False, look=[0, -0.06])], cam([0, 13, -40], [5, 4, 8], push=0.15, fov=50),
  vfx=[STARS((0, 60, -120)), GM(bright=0.3, eyes=0.25, bags=1.0)], sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -6}])
S("eyes", 95, "station", [], cam([0, 13, -40], [2, 13.5, -14], push=0.15), vfx=[STARS((0, 60, -120)), GM(bright=0.3, eyes=0.3, bags=1.0)], sfx=[{"type": "clock_tick", "at": 0, "dur": 1.2, "gain": -12}])
S("sing", 97, "station", [A("dauhu", 5, -26, -40, "dotSmile", faces=[(99, "eyesClosedTalk")], talk=[99, 100])], cam([5, 4.6, -26], [9, 5.6, -16], push=0.1),
  vfx=[GM(bright=0.32, eyes=0.3, bags=1.0), NOTES((5.6, 6.8, -26.2), 8), STARS((0, 60, -120))], sfx=[{"type": "pop_soft_in", "at": rel(99, 97)}])
S("mom_song", 101, "station", [A("dauhu", 5, -26, -40, "eyesClosedTalk", talk=True)], cam([5, 4.8, -26], [6.6, 5.0, -21.6], push=0.06),
  vfx=[NOTES((5.6, 6.8, -26.2), 10), STARS((0, 60, -120))], sfx=[{"type": "bell_pop", "at": 4, "gain": -10}])

# ================================================================ 8. Grandma Moon sleeps (lines 24-26)
S("closing", 104, "station", [A("dauhu", 5, -26, -40, "eyesClosedTalk", talk=True)], cam([2, 12, -40], [12, 8, -6], push=0.12),
  vfx=[GM(brightFrom=0.32, brightTo=1.0, eyesFrom=0.4, eyesTo=0.0, f0=0, f1=rel(107, 104) + 20, bags=1.0), NOTES((5.6, 6.8, -26.2), 10), STARS((0, 60, -120))],
  sfx=[{"type": "riser", "at": 0, "gain": -10}])
S("snore", 108, "station", [A("dauhu", 5, -26, -40, "hollowShock", talk=False, faces=[(112, "bigHappy")]), RAB(-6, -20, 40, "hollowShock", faces=[(112, "laugh")])],
  cam([0, 12, -40], [10, 7, 4], push=0.1, shake=IMPACT(rel(109, 108))), vfx=[GM(bright=1.4, eyes=0, bags=0.2, snore=rel(109, 108)), STARS((0, 60, -120))],
  sound="hit", sfx=[{"type": "thunder", "at": rel(109, 108), "gain": -4}, {"type": "riser_burst", "at": rel(112, 108)}])
S("bright_town", 115, "brightroof", [BIN(-4, -3, 0, "blank", look=[0, -0.07], faces=[(118, "dotSmile")]), COND(2.4, -3.2, -10, "neutralTalk", y=RY)],
  cam([0, 30, -80], [3, RY + 5, 9], push=0.1, rise=2), vfx=[MOON(bright=1.5, eyes=0, bags=0.0), STARS(n=40)], crowds=STREETCROWD(4, "stunned", n=14),
  sfx=[{"type": "riser_burst", "at": 0, "gain": -10}])

# ================================================================ 9. whispers (lines 27-31)
S("whisper", 120, "brightroof", [BIN(-4, -3, 30, "dotSmile", clips=[HELD("reachForward")], look=[0, -0.06]), A("dauhu", 1.6, -2.4, -20, "happyArcs", y=RY, talk=False, look=[0, -0.06])],
  RC(-2.2, -2.8, push=0.15), vfx=[MOON(bright=1.3, eyes=0), NOTES((-3.4, RY + 6.4, -2.4), 4)], crowds=STREETCROWD(5, "calm", n=12), sfx=[{"type": "pop_soft", "at": rel(123, 120), "gain": -8}])
S("every_roof", 125, "brightroof", [], cam([0, 16, -20], [16, 20, 18], push=0.12),
  vfx=[MOON(bright=1.3, eyes=0), STARS(n=40), TRAIN([[-60, 30, -50], [-15, 9.5, -14], [14, 11, -20], [40, 30, -60]], 0, rel(127, 125) + 40)], sfx=[{"type": "bell_pop", "at": 10}, {"type": "bell_pop", "at": 30}])
S("ticket", 128, "brightroof", [D(0, -2, 10, "bigHappy", clips=[HELD("presentPlate")], talk=False, faces=[(131, "smug")])], RCLOSE(0, -2, ty=RY + 4.2, side=1.0),
  vfx=[MOON(bright=1.3, eyes=0), props(TICKET(0.9, RY + 3.4, -0.6), dict(shape="box", pos=[0.9, RY + 3.4, -0.57], size=[0.6, 0.06, 0.02], color="#7a4a10"))],
  sfx=[{"type": "money", "at": rel(130, 128), "gain": -6}, {"type": "bell_pop", "at": rel(132, 128)}])
S("bin_whisper", 133, "brightroof", [BIN(-4, -3, 15, "nervous", clips=[HELD("reachForward")], faces=[(135, "angryFrown")], talk=[134, 136])], RCLOSE(-4, -3, side=1.3),
  vfx=[MOON(bright=1.3, eyes=0)], sfx=[{"type": "pop_b", "at": rel(135, 133)}])
S("question", 137, "brightroof", [D(0, -2, 10, "dotSmile", faces=[(139, "neutralTalk"), (141, "happyArcs")])], RCLOSE(0, -2, side=0.8, whip=8),
  vfx=[MOON(bright=1.3, eyes=0), STARS(n=40)], sfx=[whoosh()])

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
story = {"audio": "audio/moon-train.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
