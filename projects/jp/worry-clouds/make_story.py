"""Writes story.json for 'Worries Become Rain Clouds' (心配が雨雲になる世界, Japanese narration).
usage: python projects/jp/worry-clouds/make_story.py   (run from the studio folder)
Helpers (looks, cameras, actors, props, sounds) are shared with steam-mood and live in _helpers.py.
Cues: P(line, prefix) = the first caption phrase of script line `line` starting with `prefix`."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks for this story
HOT_SKY = {**BLUE_SKY, "top": "#5a8fde", "horizon": "#f0e4c6", "haze": "#f6ead2", "cloudCover": 0.03}
HOT = {"sky": HOT_SKY, "fog": {"color": "#efe2c4", "density": 0.0034},
       "post": {"toneMapping": "none", "exposure": 1.03, "bloom": {"strength": 0.36, "radius": 0.7, "threshold": 0.88}, "ao": {"radius": 1.2, "intensity": 1.0},
                "grade": {"saturation": 1.08, "contrast": 1.02, "lift": [0, 0, 0], "gain": [1.06, 1.0, 0.9], "gamma": 1, "vignette": 0}},
       "lights": {"hemi": {"sky": "#f2e6d0", "ground": "#a08a6c", "intensity": 0.95}, "key": {"color": "#fff0c4", "intensity": 3.6, "from": [0.45, 0.75, 0.55], "shadow": True}}}
SHADE_SKY = {"top": "#56606e", "horizon": "#8e98a6", "gradientHeight": 0.5, "haze": "#9aa4b0", "hazeHeight": 0.08, "cloudLight": "#c4cad4", "cloudDark": "#5a626e", "cloudCover": 0.85, "cloudScale": 1.1, "cloudSeed": 9}
SHADE = {"sky": SHADE_SKY, "fog": {"color": "#a6aebb", "density": 0.006},
         "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.2, "radius": 0.6, "threshold": 0.95}, "ao": {"radius": 1.2, "intensity": 1.0},
                  "grade": {"saturation": 0.95, "contrast": 1.0, "lift": [0, 0, 0], "gain": [0.97, 1.0, 1.04], "gamma": 1, "vignette": 0}},
         "lights": {"hemi": {"sky": "#c8d2e2", "ground": "#6a6458", "intensity": 1.5}, "key": {"color": "#e6ecf6", "intensity": 1.2, "from": [0.4, 0.8, 0.6], "shadow": True}}}
GREY_DAY = {**DAY, "sky": {**BLUE_SKY, "cloudCover": 0.55, "top": "#6f8fc0"}, "fog": {"color": "#c8d2e0", "density": 0.003}}

SCENES.update({
    "town":   dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=GREY_DAY, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plaza":  dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=GREY_DAY, shadow={"focus": [0, 0, -6], "extent": 32}),
    "hotTown": dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=HOT, shadow={"focus": [0, 0, -8], "extent": 44}),
    "field":  dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=HOT, shadow={"focus": [0, 0, -6], "extent": 40}),
    "shade":  dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=SHADE, shadow={"focus": [0, 0, -6], "extent": 40}),
    "shadeTown": dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=SHADE, shadow={"focus": [0, 0, -8], "extent": 44}),
    "aerialHot": dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={**HOT, "fog": {"color": "#efe2c4", "density": 0.0006}}, shadow={"focus": [0, 0, -600], "extent": 700}),
    "aerialGrey": dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={**GREY_DAY, "fog": {"color": "#c8d2e0", "density": 0.0006}}, shadow={"focus": [0, 0, -600], "extent": 700}),
})

# ---------------------------------------------------------------- dressing
FLAGCOL = ["#e5483c", "#f6d24a", "#3a8ad8", "#4ab06a", "#f2efe9"]
FLAGS = [dict(shape="box", pos=[0, 9.4, -12], size=[40, 0.05, 0.05], color="#3a2a22")] + \
        [dict(shape="box", pos=[-19 + k * 1.6, 8.9, -12], size=[0.8, 0.9, 0.06], color=FLAGCOL[k % 5], rotZ=45) for k in range(25)]
LANES = [dict(shape="box", pos=[0, 0.04, z], size=[46, 0.06, 0.22], color="#f4f2ec") for z in (-1.5, -4.5, -7.5)]
TENTS = [dict(shape="box", pos=[-14, 3.2, -15], size=[7, 0.3, 4.6], color="#2f6fc8", rotX=10), dict(shape="box", pos=[14, 3.2, -15], size=[7, 0.3, 4.6], color="#f2efe9", rotX=10)] + \
        [dict(shape="cyl", pos=[x, 1.6, z], size=[0.12, 3.2], color="#c0c4ca") for x in (-17.2, -10.8, 10.8, 17.2) for z in (-13, -17)]
FIELD_DRESS = FLAGS + LANES + TENTS
TAP = [dict(shape="box", pos=[6, 1.1, -3], size=[3.6, 2.2, 1.2], color="#b8bcc4"), dict(shape="cyl", pos=[5, 2.5, -3], size=[0.12, 0.6], color="#8a8e96"),
       dict(shape="box", pos=[5, 2.7, -2.75], size=[0.14, 0.14, 0.5], color="#8a8e96"), dict(shape="cyl", pos=[7, 2.5, -3], size=[0.12, 0.6], color="#8a8e96"),
       dict(shape="box", pos=[7, 2.7, -2.75], size=[0.14, 0.14, 0.5], color="#8a8e96")]
PUMP = [dict(shape="box", pos=[-8, 1.3, -6], size=[2.6, 2.6, 2.2], color="#3a6aa8", rotZ=12), dict(shape="cyl", pos=[-6.2, 0.6, -6], size=[0.3, 3.2], color="#6a6e76", rotZ=90),
        dict(shape="cyl", pos=[-8.2, 2.9, -6], size=[0.5, 0.5], color="#2a2c30", rotZ=12)]
THERMO = [dict(shape="box", pos=[3, 5, -3], size=[1.2, 8, 0.3], color="#f2efe9"), dict(shape="cyl", pos=[3, 4.2, -2.8], size=[0.2, 6.2], color="#e5483c", glow=0.4),
          dict(shape="cyl", pos=[3, 1.3, -2.8], size=[0.45, 0.5], color="#e5483c", glow=0.4)]
def UMBRELLA(x, y, z, col, tilt=0):
    return [dict(shape="cyl", pos=[x, y, z], size=[1.5, 0.35, 1.6], color=col, rotZ=tilt, rotX=tilt / 2), dict(shape="cyl", pos=[x, y - 1.1, z], size=[0.06, 2.2], color="#3a2a22", rotZ=tilt, rotX=tilt / 2)]
UMBRELLAS_HAND = [dict(shape="box", pos=[-1.2 + k * 0.5, 3.2, -4.3], size=[0.18, 2.6, 0.18], color=c) for k, c in enumerate(["#e5483c", "#3a8ad8", "#f6d24a"])]
def PUDDLE(x, z, w=3.2, d=2.2, fish=True):
    v = [{"type": "water", "pos": [x, 0.05, z], "size": [w, d], "lineAmount": 0.3}]
    if fish: v.append(props(dict(shape="box", pos=[x + 0.3, 0.12, z], size=[0.45, 0.16, 0.22], color="#ff7a2a", glow=0.15),
                            dict(shape="box", pos=[x + 0.0, 0.12, z], size=[0.2, 0.14, 0.3], color="#ff9a4a", rotY=30)))
    return v
DRESS.update({"field": FIELD_DRESS, "shade": FIELD_DRESS, "hotTown": STREET_DRESS, "shadeTown": STREET_DRESS, "plaza": STALLS})

# ---------------------------------------------------------------- clouds and rain
def CL(x, z, size=3.0, y=None, rain=0.5, dark=0.3, follow=None, **kw):
    """a worry cloud over a head (y follows the size: 3 -> 7.3, 15 -> 11.5)"""
    v = {"type": "cloud", "pos": [x, y if y is not None else 7.3 + (size - 3) * 0.35, z], "size": size, "rain": rain, "dark": dark, **kw}
    if follow is not None: v.update(follow=follow, lag=3)
    return v
def RAIN(c=(0, 9, -12), n=2600, box=(34, 18, 12), op=0.42): return {"type": "rain", "count": n, "box": list(box), "centre": list(c), "length": 1.2, "opacity": op}
def street_clouds(seed=0):
    """small clouds over a few heads in the background crowd"""
    spots = [(-6, -18), (5, -24), (-2, -30), (8, -14), (-9, -36)]
    return [CL(x, z, 2.4, rain=0.4, dark=0.2) for x, z in spots[seed % 2::2]]
def cface(x, z, side=2.5, dist=12.5, h=5.4, ty=5.3, **kw):
    """medium shot that keeps both the face and the cloud over it"""
    return cam([x, ty, z], [x + side, h, z + dist], **kw)
STANDS = lambda seed=1, mood="cheer", cheer=0.5: [crowd([-22, -26, -6, -12], 30, "fire", 0, cheer, seed, mood=mood), crowd([6, -26, 22, -12], 30, "water", 0, cheer, seed + 3, mood=mood)]

# ================================================================ 1. the rule (lines 1-4)
c = P(1, "この")
S("world", c, "aerialGrey", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 190, 60], "target": [0, 0, -260]}, {"u": 1, "pos": [0, 160, 20], "target": [0, 0, -260], "ease": "linear"}]},
  vfx=[CL(x, z, 22, y=26, rain=0.6, dark=0.35) for x, z in ((-60, -150), (40, -220), (-20, -300), (70, -120), (-90, -260), (10, -180))], sound="whoosh", dress=False)
c = P(1, "心配ごと")
S("worry", c, "town", [A("buddy", 0, -6, 15, "worried", talk=False)], cface(0, -6, push=0.22, whip=8), vfx=[CL(0, -6, 3.0, appear=rel(P(1, "雨雲"), c) - 2, rain=0.5)],
  crowds=TOWN(1, mood="worried"), sfx=[whoosh(), pop(rel(P(1, "雨雲"), c))])
c = P(2, "小さな")
S("drizzle", c, "town", [A("buddy", 0, -6, 15, "nervous", look=[0, -0.06], talk=False)], cam([0, 6.6, -6], [1.2, 4.8, 2.2], push=0.08), vfx=[CL(0, -6, 2.6, rain=0.4)], crowds=TOWN(1),
  sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -8}])
c = P(2, "大きな")
S("downpour", c, "town", [A("mom", 0, -6, -10, "worried", faces=[(P(2, "土砂"), "hollowShock")], talk=False)], cface(0, -6, side=-2.5, push=0.22, whip=-8),
  vfx=[CL(0, -6, 4.2, rain=0.6, dark=0.55, pour=rel(P(2, "土砂"), c))], crowds=TOWN(2), sfx=[{"type": "rain_heavy", "word": P(2, "土砂"), "dur": "shot", "gain": -4}])
c = P(3, "消し方")
S("howto", c, "plaza", [A("buddy", -2.2, -3, 50, "worried", talk=[c, c + 2]), A("mom", 2.2, -3.4, -50, "dotSmile", talk=False)], cface(0, -3.2, side=0.5, dist=13.5, push=0.2),
  vfx=[CL(-2.2, -3, 3.0, rain=0.5)], crowds=[crowd([-14, -18, 14, -9], 18, "water", 0, 0, 5)], sfx=[whoosh()])
c = P(3, "心配を")
S("tell", c, "plaza", [A("buddy", -2.2, -3, 50, "neutralTalk", faces=[(P(3, "話せば"), "worried")], clips=[("shrugOut", P(3, "話せば"))], talk=True)], cface(-2.2, -3, side=2, dist=10, push=0.06),
  vfx=[CL(-2.2, -3, 3.0, rain=0.5)])
c = P(3, "雲は")
S("gone", c, "plaza", [A("buddy", -2.2, -3, 50, "worried", faces=[(P(3, "消える"), "bigHappy")], look=[0, -0.06], talk=False)], cface(-2.2, -3, side=1.5, dist=11, push=0.08),
  vfx=[CL(-2.2, -3, 3.0, rain=0.5, vanish=rel(P(3, "消える"), c))], sfx=[{"type": "pop_soft", "word": P(3, "消える"), "gain": 2}])
c = P(4, "だから")
S("chatter", c, "town", [], wide(0, -14, side=6, dist=26, h=8, push=0.25), crowds=TOWN(3, mood="cheer", walk=0.5), vfx=street_clouds(0), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -12}])
c = P(4, "何でも")
S("talky", c, "town", [A("buddy", -2, -6, 40, "bigHappy", talk=True), A("pip", 2, -6.4, -40, "laugh", talk=False)], med(0, -6.2, side=0.5, dist=12, push=0.22),
  vfx=[CL(-2, -6, 2.4, rain=0.4, vanish=10)], crowds=TOWN(3))
c = P(4, "テスト")
S("test", c, "plaza", [A("buddy", 0, -3, 10, "worried", faces=[(c + 1, "bigHappy")], clips=[("presentPlate", c)], talk=True)], cface(0, -3, push=0.2, whip=8),
  vfx=[CL(0, -3, 2.6, rain=0.4, vanish=rel(c + 1, c) - 4), props(dict(shape="box", pos=[1.6, 3.3, -1.6], size=[1.2, 1.6, 0.06], color="#f6f4ee", rotY=-10), dict(shape="box", pos=[1.6, 3.85, -1.56], size=[0.5, 0.35, 0.02], color="#e5483c"))],
  sfx=[{"type": "camera_shutter", "at": 2, "gain": -4}])
c = P(4, "前髪")
S("bangs", c, "plaza", [A("pip", 0, -3, -10, "worried", faces=[(LAST(4), "bigHappy")], clips=[("handUpQuick", c)], talk=False)], cface(0, -3, side=-2, push=0.08),
  vfx=[CL(0, -3, 2.4, rain=0.4, vanish=14)], sfx=[{"type": "pop_c", "at": 14}])

# ================================================================ 2. Yuki (lines 5-12)
c = P(5, "ぼくは")
S("me", c, "plaza", [A("yuki", 0, 0, 10, "deadpan", faces=[(P(5, "ユキ"), "smug")], clips=[("handUpQuick", P(5, "ユキ"))])], cface(0, 0, side=-3, push=0.22, whip=-8),
  vfx=[CL(0, 0, 4.0, rain=0.7, dark=0.45)], crowds=[crowd([-14, -16, 14, -8], 16, "water", 0, 0, 13)], sound="hit", sfx=[{"type": "bell_pop", "word": P(5, "ユキ")}, {"type": "rain_light", "at": 0, "dur": "shot", "gain": -10}])
c = P(5, "誰にも")
S("noone", c, "plaza", [A("yuki", 0, 0, 10, "deadpan", look=[0.04, 0])], close(0, 0, push=0.08), vfx=[CL(0, 0, 4.0, rain=0.7, dark=0.45)], sfx=[{"type": "drip", "at": 6}])
c = P(6, "だから")
S("biggest", c, "town", [A("yuki", 0, -6, 0, "deadpan", talk=False)], wide(0, -8, side=5, dist=22, h=7, ty=6, push=0.25),
  vfx=[CL(0, -6, 7.5, rain=1.0, dark=0.6), *street_clouds(1)], crowds=TOWN(4, mood="stunned", walk=0.2), sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -6}])
c = P(6, "いちばん")
S("low", c, "town", [A("yuki", 0, -6, 0, "deadpan", talk=False)], cam([0, 9, -6], [1.2, 1.4, 3], push=0.12), vfx=[CL(0, -6, 7.5, rain=1.0, dark=0.6)],
  sound="hit", sfx=[{"type": "thunder", "at": 2, "gain": -10}])
c = P(7, "毎朝")
S("morning", c, "kitchen", [A("yuki", 0, -5, 15, "deadpan", talk=False)], cface(0, -5, side=2, dist=11, push=0.2), vfx=[CL(0, -5, 3.6, y=8.4, rain=0.7, dark=0.45), *PUDDLE(0, -4.4, 2.6, 2, fish=False)],
  sfx=[{"type": "transition", "at": 0}, {"type": "drip", "at": 10}])
c = P(7, "びしょ")
S("soaked", c, "kitchen", [A("yuki", 0, -5, 0, "deadpan", look=[0, 0.05])], close(0, -5, push=0.06), vfx=[CL(0, -5, 3.6, y=8.4, rain=0.9, dark=0.5)], sfx=[{"type": "splash", "at": 2, "gain": -6}])
c = P(8, "ブロック")
S("brock", c, "plaza", [A("brock", 0, -3, 0, "laugh", clips=[("pointUp", P(8, "歩く"))], talk=False)], med(0, -3, push=0.22, whip=9),
  crowds=[crowd([-14, -16, 14, -8], 24, "fire", 0, 0.6, 14, mood="cheer")], sound="whoosh")
c = P(8, "歩く")
S("walking", c, "town", [A("yuki", 2, -40, None, "deadpan", clips=[WALK()], to=[2, -31], talk=False)], track([2, 5.4, -40], [5.2, 4.8, -26], [0, 0, 9]),
  vfx=[CL(2, -40, 4.2, rain=0.8, dark=0.5, follow=0)], crowds=[crowd([-8, -80, -2.5, -4], 22, "water", 60, 0, 14, walk=0.4, walkDir=0, bothWays=True), crowd([6.5, -80, 13, -4], 22, "fire", -60, 0, 15, walk=0.4, walkDir=0, bothWays=True)],
  sfx=[{"type": "bell_pop", "word": P(8, "梅雨")}])
c = P(9, "妹の")
S("pip", c, "town", [A("pip", -1.5, -5, 35, "bigHappy", faces=[(P(9, "ぼくの"), "smug")], talk=False)], med(-0.5, -5, side=1, dist=11, push=0.22, whip=-8), vfx=PUDDLE(1, -4, fish=False), crowds=TOWN(5), sfx=[pop()])
c = P(9, "水たまり")
S("puddle", c, "town", [], cam([1, 0.2, -4], [1.8, 3.2, 0.5], push=0.15), vfx=PUDDLE(1, -4), crowds=TOWN(5), sfx=[{"type": "drip", "at": 0}, {"type": "pop_soft", "word": P(9, "金魚")}], dress=False)
c = P(9, "飼おう")
S("goldfish", c, "town", [A("pip", -1.5, -5, 35, "smug", faces=[(P(9, "している"), "laugh")], clips=[("reachForward", c)], talk=False)], close(-1.5, -5, push=0.06), vfx=PUDDLE(1, -4), crowds=TOWN(5))
c = P(10, "ママは")
S("mom", c, "kitchen", [A("mom", -1, -5, 20, "dotSmile", clips=[("presentPlate", P(10, "傘を"))], talk=False), A("yuki", 3, -4.5, -40, "deadpan", talk=False)],
  cam([1, 4.4, -5], [3, 5.0, 7], push=0.2), vfx=[props(*UMBRELLAS_HAND), CL(3, -4.5, 3.4, y=8.4, rain=0.6, dark=0.45)], sfx=[{"type": "pop_b", "word": P(10, "三本")}])
c = P(10, "全部")
S("blown", c, "town", [A("yuki", 0, -6, 180, "blank", look=[0, 0.1], talk=False)], cam([0, 9, -12], [1.5, 2.6, 2], push=0.15),
  vfx=[props(*UMBRELLA(-3, 10, -10, "#e5483c", 30), *UMBRELLA(2.5, 12.5, -14, "#3a8ad8", -40), *UMBRELLA(-1, 15, -18, "#f6d24a", 60)), CL(0, -6, 4.2, rain=0.8, dark=0.5)],
  crowds=TOWN(6), sfx=[whoosh(), {"type": "whoosh_air", "word": P(10, "飛んだ")}])
c = P(11, "おばあ")
S("grandma", c, "kitchen", [A("grandma", -3, -5, 25, "dotSmile", talk=False), A("yuki", 2.5, -4, -45, "deadpan", talk=False)], cam([-1, 4.6, -5], [5, 5.2, 7], push=0.2),
  vfx=[CL(2.5, -4, 3.2, y=8.4, rain=0.5)], sfx=[{"type": "transition", "at": 0}])
c = P(11, "雨を")
S("saying", c, "kitchen", [A("grandma", -3, -5, 25, "dotSmile", talk=True)], close(-3, -5, push=0.08))
c = P(11, "いつか")
S("well", c, "kitchen", [A("grandma", -3, -5, 25, "happyArcs", faces=[(P(11, "井戸"), "dotSmile")], clips=[("pointUp", P(11, "井戸"))], talk=True)], cam([-3, 4.6, -5], [-0.5, 4.8, 4], push=0.12))
c = P(12, "意味")
S("huh", c, "kitchen", [A("yuki", 2.5, -4, -45, "blank", faces=[(P(12, "なかった"), "deadpan")])], close(2.5, -4, push=0.06), vfx=[CL(2.5, -4, 3.2, y=8.4, rain=0.5)], sfx=[{"type": "drip", "at": 4}])

# ================================================================ 3. the hottest day (lines 13-20)
c = P(13, "そして")
S("summer", c, "aerialHot", [], {"fov": 47, "keys": [{"u": 0, "pos": [10, 170, 50], "target": [0, 0, -250]}, {"u": 1, "pos": [0, 140, 10], "target": [0, 0, -250], "ease": "linear"}]},
  sound="whoosh", sfx=[{"type": "transition", "at": 0}], dress=False)
c = P(13, "暑い")
S("heat", c, "hotTown", [A("buddy", 0, -6, 10, "nervous", faces=[(P(13, "来た"), "worried")], talk=False)], med(0, -6, push=0.22, whip=8), crowds=TOWN(7, mood="worried", walk=0.2),
  vfx=[{"type": "steam", "pos": [0, 0.3, -12], "count": 10, "spread": 16, "rise": 2, "size": 6, "color": "#f6ecd8", "opacity": 0.16}])
c = P(14, "四十")
S("forty", c, "field", [], cam([3, 5.5, -3], [4.5, 5.2, 3.5], push=0.15), vfx=[props(*THERMO)], sound="hit", sfx=[{"type": "riser", "at": 0, "lead": 1.2, "gain": -6}], dress=False)
c = P(14, "運動会")
S("sportsday", c, "field", [], wide(0, -8, side=7, dist=28, h=10, push=0.25), crowds=STANDS(1) + [crowd([-12, -9, 12, -1], 14, "water", 0, 0, 40, walk=0.6, walkDir=90, bothWays=True, run=True)],
  sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -6}, pop()])
c = P(15, "みんな")
S("talkedout", c, "field", [], wide(0, -10, side=-6, dist=24, h=8, push=0.25), crowds=STANDS(2, "cheer", 0.3),
  vfx=[CL(x, z, 2.4, rain=0.3, vanish=k * 6 + 4) for k, (x, z) in enumerate(((-14, -18), (-9, -20), (10, -17), (15, -21), (-4, -22)))],
  sfx=[{"type": "pop_soft", "at": k * 6 + 6, "gain": -6} for k in range(4)])
c = P(15, "空には")
S("nocloud", c, "field", [], cam([0, 30, -40], [1, 3, 6], push=0.05, rise=2), crowds=STANDS(3), sfx=[whoosh()])
c = P(16, "しかも")
S("tap", c, "field", [A("buddy", 6, -1.2, 180, "worried", look=[0, -0.06], talk=False)], cam([6, 3.2, -3], [3, 4.2, 4], push=0.15), vfx=[props(*TAP)], crowds=STANDS(4, "worried", 0),
  sfx=[{"type": "click", "word": P(16, "止まった")}, {"type": "drip", "at": 4}])
c = P(16, "ポンプ")
S("pump", c, "field", [], cam([-8, 1.8, -6], [-3.5, 3.4, 1], push=0.15, shake=IMPACT(rel(P(16, "壊れた"), c))), vfx=[props(*PUMP), {"type": "steam", "pos": [-8, 2.8, -6], "count": 8, "spread": 1, "rise": 6, "size": 2.4, "color": SMOKE, "opacity": 0.5}],
  sound="hit", dress=False)
c = P(17, "リレー")
S("relay", c, "field", [], wide(0, -4, side=8, dist=24, h=7, push=0.25), crowds=STANDS(5, "cheer", 0.8) + [crowd([-16, -5, 16, -2], 6, "fire", 90, 0, 41, walk=1.0, walkDir=90, run=True)],
  sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -4}])
c = P(17, "ブロック")
S("anchor", c, "field", [A("brock", 0, -3, 0, "smug", faces=[(P(17, "速くて"), "bigHappy")], clips=[("pointUp", c)], talk=False)], med(0, -3, push=0.22, whip=-9), crowds=STANDS(6, "cheer", 0.8), sound="whoosh")
c = P(17, "速くて")
S("run", c, "field", [A("brock", -14, -4.5, None, "grittedAngry", clips=[RUN()], to=[2, -4.5], talk=False)], track([-14, 4.6, -4.5], [-11, 4.6, 6], [16, 0, 0]),
  crowds=STANDS(7, "cheer", 1.0), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -2}, whoosh(6)])
c = P(17, "声が")
S("loud", c, "field", [A("brock", 0, -3, 10, "angryTalk", faces=[(P(17, "大きい"), "grittedAngry")], clips=[("armsUp", P(17, "大きい"))], talk=False)], close(0, -3, push=0.06, shake=IMPACT(rel(P(17, "大きい"), c))),
  sfx=[{"type": "pop_b", "word": P(17, "大きい")}])
c = P(18, "最後")
S("lastlap", c, "field", [A("brock", -6, -4.5, None, "grittedAngry", clips=[RUN()], to=[4, -4.5], talk=False)], track([-6, 4.6, -4.5], [-3, 4.8, 5], [10, 0, 0]),
  crowds=STANDS(8, "cheer", 1.0), sfx=[{"type": "riser_fear", "at": 0, "gain": -4}])
c = P(18, "ブロックが")
S("fall", c, "field", [A("brock", 0, -4.5, 90, "grittedAngry", faces=[(P(18, "倒れた"), "hollowShock")], talk=False)],
  {"fov": 47, "keys": [{"u": 0, "pos": [2, 5, 4], "target": [0, 4.6, -4.5]}, {"u": 0.4, "pos": [2, 5, 4], "target": [0, 4.6, -4.5]}, {"u": 0.6, "pos": [2.2, 1.4, 2], "target": [0, 0.6, -4.5], "ease": "easeInQuad"}, {"u": 1, "pos": [2.2, 1.2, 1.6], "target": [0, 0.6, -4.5], "ease": "linear"}],
   "shake": IMPACT(rel(P(18, "倒れた"), c) + 2)}, sound="hit", sfx=[{"type": "crowd_panic", "word": P(18, "倒れた"), "dur": "shot", "gain": -4}])
c = P(19, "次に")
S("teacher", c, "field", [A("teacher", 6, -2, -20, "worried", faces=[(P(19, "倒れた"), "hollowShock")], talk=False)],
  {"fov": 47, "keys": [{"u": 0, "pos": [8, 5, 7], "target": [6, 4.6, -2]}, {"u": 0.5, "pos": [8, 5, 7], "target": [6, 4.6, -2]}, {"u": 0.7, "pos": [8.2, 1.6, 5], "target": [6, 0.8, -2], "ease": "easeInQuad"}, {"u": 1, "pos": [8.2, 1.4, 4.6], "target": [6, 0.8, -2], "ease": "linear"}],
   "shake": IMPACT(rel(P(19, "倒れた"), c) + 2)}, crowds=STANDS(9, "panic", 0), sound="hit")
c = P(20, "応援席")
S("quiet", c, "field", [], wide(0, -18, side=4, dist=20, h=6, ty=4, push=0.25), crowds=STANDS(10, "stunned", 0), sfx=[{"type": "clock_tick", "at": 0, "gain": -4}])

# ================================================================ 4. nobody is worried (lines 21-25)
c = P(21, "誰も")
S("nobody", c, "field", [A("buddy", -2.5, -6, 15, "blank", talk=False), A("pip", 2.5, -6.5, -15, "blank", talk=False)], med(0, -6.2, side=0.5, dist=12, push=0.22), crowds=STANDS(11, "stunned", 0))
c = P(21, "心配は")
S("empty", c, "field", [A("mom", 0, -6, 0, "blank", look=[0, 0.08], talk=False)], close(0, -6, push=0.06), crowds=STANDS(12, "stunned", 0))
c = P(22, "ぼくだけ")
S("onlyme", c, "field", [A("yuki", 0, 0, 10, "worried", talk=False)], cface(0, 0, side=3, push=0.22, whip=8), vfx=[CL(0, 0, 4.0, rain=0.6, dark=0.5)], crowds=STANDS(13, "stunned", 0), sound="hit")
c = P(22, "心配して")
S("worried", c, "field", [A("yuki", 0, 0, 10, "worried", faces=[(LAST(22), "nervous")])], close(0, 0, push=0.06), vfx=[CL(0, 0, 4.0, rain=0.6, dark=0.5)])
c = P(23, "ブロック")
S("forbrock", c, "field", [A("brock", 0, -4.5, 10, "deadpan", look=[0, -0.08], talk=False)], close(0, -4.5, side=-1.6, push=0.06), vfx=[], sfx=[{"type": "pop_soft", "at": 0}])
c = P(23, "ピップ")
S("forpip", c, "field", [A("pip", 0, -14, 0, "worried", talk=False)], cface(0, -14, side=-2, push=0.2), crowds=STANDS(14, "worried", 0), vfx=[CL(0, 4, 4.6, y=9, rain=0.5)], sfx=[{"type": "pop_soft", "at": 0}])
c = P(23, "町じゅう")
S("fortown", c, "aerialHot", [], {"fov": 47, "keys": [{"u": 0, "pos": [-20, 150, 30], "target": [0, 0, -250]}, {"u": 1, "pos": [-10, 175, 55], "target": [0, 0, -250], "ease": "linear"}]}, dress=False, sfx=[whoosh()])
c = P(24, "だから")
S("silent", c, "field", [A("yuki", 0, 0, 10, "deadpan", faces=[(P(24, "話さ"), "angryFrown")])], close(0, 0, side=-1.6, push=0.06), vfx=[CL(0, 0, 4.0, rain=0.6, dark=0.5)])
c = P(25, "心配を")
S("cast", c, "field", [A("yuki", 0, 0, 10, "angryFrown", clips=[("castUpBoth", P(25, "ぜんぶ"))], talk=False)], cam([0, 7.5, 0], [1.5, 2.2, 7], push=0.12),
  vfx=[CL(0, 0, 4.0, rain=0.6, dark=0.5, vanish=rel(P(25, "雲に"), c)), CL(0, 0, 8.5, rain=0.8, dark=0.6, appear=rel(P(25, "雲に"), c))], sfx=[{"type": "riser", "word": P(25, "雲に"), "lead": 1.4, "gain": -2}])

# ================================================================ 5. the cloud (lines 26-31)
c = P(26, "雲は")
S("grow1", c, "field", [A("yuki", 0, 0, 10, "angryFrown", clips=[HELD("castUpBoth")], talk=False)], wide(0, 2, side=5, dist=22, h=5, ty=8, push=0.2),
  vfx=[CL(0, 0, 15, rain=0.6, dark=0.6, appear=rel(P(26, "大きく"), c) - 2)], crowds=STANDS(15, "stunned", 0), sound="hit", sfx=[{"type": "thunder", "word": P(26, "大きく"), "gain": -8}])
c = P(26, "家より")
S("grow2", c, "shadeTown", [], cam([0, 14, -20], [4, 3, 10], push=0.12), vfx=[CL(0, -18, 26, y=19, rain=0.5, dark=0.6)], crowds=TOWN(8, mood="stunned", walk=0), sfx=[whoosh()])
c = P(26, "グラウンド")
S("grow3", c, "shade", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 12, 26], "target": [0, 10, -10]}, {"u": 1, "pos": [4, 26, 52], "target": [0, 12, -10], "ease": "easeOutQuad"}]},
  vfx=[CL(0, -6, 48, y=26, rain=0.3, dark=0.65)], crowds=STANDS(16, "stunned", 0), sound="whoosh", sfx=[{"type": "thunder", "at": 6, "gain": -4}])
c = P(27, "影が")
S("shadow", c, "shade", [A("mom", -2.5, -8, 15, "blank", look=[0, 0.12], talk=False), A("buddy", 2.5, -8.5, -15, "blank", look=[0, 0.12], talk=False)], cam([0, 5, -8], [0.5, 3.4, 3], push=0.2),
  vfx=[CL(0, -10, 40, y=24, rain=0, dark=0.65)], crowds=STANDS(17, "stunned", 0))
c = P(27, "雨が")
S("rain", c, "shade", [], wide(0, -10, side=6, dist=24, h=7, push=0.25), vfx=[CL(0, -10, 40, y=24, rain=0, dark=0.65), RAIN((0, 9, -14))],
  crowds=STANDS(18, "cheer", 0.5), sfx=[{"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -2}, {"type": "splash", "word": P(27, "降った")}])
c = P(28, "冷たくて")
S("cool", c, "shade", [A("pip", 0, -6, 0, "laugh", clips=[("cheerLoop", c)], talk=False)], med(0, -6, push=0.22, whip=-8), vfx=[RAIN((0, 8, -9), 1800, (20, 16, 7), 0.38)],
  crowds=STANDS(19, "cheer", 0.9), sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -4}, {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -6}])
c = P(28, "ちょうど")
S("perfect", c, "shade", [A("teacher", -2, -6, 20, "happyArcs", look=[0, 0.1], talk=False), A("buddy", 2.5, -6.5, -20, "bigHappy", clips=[("armsUp", c)], talk=False)], med(0, -6.2, side=0.5, dist=12, push=0.22),
  vfx=[RAIN((0, 8, -9), 1800, (20, 16, 7), 0.38)], crowds=STANDS(20, "cheer", 0.9), sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -4}])
c = P(29, "雨を")
S("flash", c, "kitchen", [A("grandma", -3, -5, 25, "dotSmile", talk=True)], close(-3, -5, side=-1.4, push=0.08), sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(29, "井戸")
S("well2", c, "kitchen", [A("grandma", -3, -5, 25, "happyArcs", clips=[("pointUp", c)], talk=True)], cam([-3, 4.6, -5], [0, 4.8, 3.8], push=0.12))
c = P(29, "そういう")
S("sothat", c, "shade", [A("yuki", 0, 0, 10, "deadpan", faces=[(c, "dotSmile")], look=[0, 0.05])], close(0, 0, push=0.06), vfx=[RAIN((0, 8, -3.5), 1300, (14, 14, 5), 0.32)],
  sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -6}, {"type": "riser_burst", "at": 0, "lead": 1.2, "gain": -6}])
c = P(30, "ブロックが")
S("wakes", c, "shade", [A("brock", 0, -4.5, 10, "deadpan", faces=[(P(30, "開けた"), "blank")], look=[0, 0.08], talk=False)], close(0, -4.5, push=0.06), vfx=[RAIN((0, 8, -8), 1300, (14, 14, 5), 0.32)],
  sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -6}, {"type": "pop_soft", "word": P(30, "開けた")}])
c = P(30, "なんで")
S("why", c, "shade", [A("brock", 0, -3, 10, "worried", look=[0, 0.1], talk=True)], close(0, -3, side=-1.6, push=0.06), vfx=[RAIN((0, 8, -7), 1300, (14, 14, 5), 0.32)],
  sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -6}])
c = P(31, "心配して")
S("because", c, "shade", [A("yuki", 0, 0, 20, "neutralTalk", faces=[(c, "dotSmile")], talk=True)], close(0, 0, side=1.6, push=0.06, whip=8), vfx=[RAIN((0, 8, -3.5), 1300, (14, 14, 5), 0.32)],
  sound="whoosh", sfx=[{"type": "rain_light", "at": 0, "dur": "shot", "gain": -6}])

# ================================================================ 6. now (lines 32-34)
c = P(32, "今では")
S("station", c, "late", [A("yuki", 0, -2, 0, "smug", talk=False)], cface(0, -2, push=0.22, whip=-9), vfx=[CL(0, -2, 3.0, rain=0.5, dark=0.3)],
  crowds=[crowd([-14, -20, 14, -7], 34, "fire", 0, 0.4, 30, mood="cheer", walk=0.5, walkDir=90, bothWays=True)], sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(32, "歩く")
S("queue", c, "late", [A("yuki", 0, -2, 0, "bigHappy", faces=[(P(32, "給水"), "smug")], clips=[("presentPlate", P(32, "給水"))], talk=False),
                         A("buddy", 3.2, -3.5, -60, "bigHappy", talk=False), A("teacher", 5.6, -5, -60, "happyArcs", talk=False)],
  med(1.8, -3, side=-1, dist=13, push=0.22), vfx=[CL(0, -2, 3.0, rain=0.6, dark=0.3)], sfx=[{"type": "money", "word": P(32, "給水"), "gain": -4}])
c = P(33, "ブロックの")
S("brockcloud", c, "late", [A("brock", 0, -3, 0, "deadpan", faces=[(P(33, "出た"), "nervous")], look=[0, 0.06], talk=False)], cface(0, -3, side=-2, push=0.12, whip=8),
  vfx=[CL(0, -3, 1.8, y=6.8, rain=0.2, appear=rel(P(33, "出た"), c))], sound="whoosh", sfx=[{"type": "pop_soft", "word": P(33, "出た"), "gain": 3}])
c = P(33, "お前が")
S("you", c, "late", [A("brock", -1.6, -3, 40, "nervous", faces=[(P(33, "心配だ"), "worried")], talk=True), A("yuki", 1.8, -3.4, -40, "deadpan", faces=[(P(33, "心配だ"), "dotSmile")], talk=False)],
  cface(0, -3.2, side=0.5, dist=12, push=0.2), vfx=[CL(-1.6, -3, 1.8, y=6.8, rain=0.2), CL(1.8, -3.4, 3.0, rain=0.5)])
c = P(34, "ピップ")
S("pipcoda", c, "late", [A("pip", -1.5, -5, 35, "laugh", clips=[("cheerLoop", c)], talk=False)], med(-0.5, -5, side=1, dist=11, push=0.22, whip=-8), vfx=PUDDLE(1, -4),
  sfx=[{"type": "transition", "at": 0}], sound="whoosh")
c = P(34, "今日も")
S("fishcoda", c, "late", [], cam([1, 0.2, -4], [1.6, 2.6, -0.8], push=0.12), vfx=PUDDLE(1, -4), sfx=[{"type": "pop_soft", "word": P(34, "元気"), "gain": 2}, {"type": "drip", "at": 6}], dress=False)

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
story = {"audio": "audio/worry-clouds.ja.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
