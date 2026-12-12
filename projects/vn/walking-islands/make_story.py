"""Writes story.json for 'Đảo Biết Đi' (Ngày kì lạ 29, Đậu Hũ Đây).
usage: python projects/vn/walking-islands/make_story.py   (run from the studio folder)
Helpers come from _helpers.py. Cues are caption-phrase indices in words.json (150 phrases, 112 s).
New engine pieces (src/engine/vfx/tales.ts): walkingIsland (legs, sinking, eyes that open and wink), jellyfish.
Ông Hoa Tiêu = cast "navigator"."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks and scenes
SEA_G = {"dark": "#2a7ab0", "light": "#4ab0d8", "straw": "#8ad8f0", "strawCount": 700}
HONEY_G = {"dark": "#d89a1a", "light": "#f8c84a", "straw": "#ffe08a", "strawCount": 600}
SEA_L = {**DAY, "sky": BLUE_SKY, "fog": {"color": "#bcd8ec", "density": 0.003}}
HONEY_L = {**SEA_L, "fog": {"color": "#f0d8a0", "density": 0.004}}
DUSK_H = {**DAY, "sky": {"top": "#4a3a6a", "horizon": "#ff9a5a", "gradientHeight": 0.5, "haze": "#ffa870", "hazeHeight": 0.07, "cloudLight": "#ffc890", "cloudDark": "#6a4a6a", "cloudCover": 0.3, "cloudScale": 1.3, "cloudSeed": 6},
          "fog": {"color": "#e89a70", "density": 0.005},
          "lights": {"hemi": {"sky": "#ffc8a0", "ground": "#6a4a3a", "intensity": 1.4}, "key": {"color": "#ffa860", "intensity": 2.4, "from": [0.7, 0.3, 0.5], "shadow": True}}}
NIGHT_H = {"sky": {"top": "#0a1030", "horizon": "#2a3a6a", "gradientHeight": 0.55, "haze": "#2a3a66", "hazeHeight": 0.05, "cloudLight": "#3a4a80", "cloudDark": "#0a0f2a", "cloudCover": 0.15, "cloudScale": 1.3, "cloudSeed": 7},
           "post": NIGHT_POST, "fog": {"color": "#1a2244", "density": 0.006},
           "lights": {"hemi": {"sky": "#8a96d0", "ground": "#3a3020", "intensity": 1.8}, "key": {"color": "#d8e0ff", "intensity": 1.8, "from": [0.4, 0.6, 0.7], "shadow": True}}}
def SEA(ground, look, lk="DAY_SUN", sh=(0, 0, -20), ext=80): return dict(set="nightField", setParams={"houses": {"count": 0}, "ground": ground}, look=lk, lookOverrides=look, shadow={"focus": list(sh), "extent": ext})
SCENES.update({"sea": SEA(SEA_G, SEA_L), "honey": SEA(HONEY_G, HONEY_L), "hdusk": SEA(HONEY_G, DUSK_H), "hnight": SEA(HONEY_G, NIGHT_H, "NIGHT_EMBER"), "shore": SEA(SEA_G, SEA_L)})

def ISL(x, z, S=1.0, seed=1, path=None, **kw):
    d = {"type": "walkingIsland", "size": S, "seed": seed, "seaY": round(5 * S, 2), **kw}
    if path: d["path"] = path
    else: d["pos"] = [x, z]
    return d
TOP = lambda S, extra=0.0: round(11.2 * S + extra, 2)   # the grass top of a still island of size S
def WALK_P(x0, z0, x1, z1, f1=300): return [{"f": 0, "pos": [x0, z0]}, {"f": f1, "pos": [x1, z1]}]
MS = 2.6   # Mother Island
DS = 0.5   # Đậu Hũ's island
BS = 1.0   # Bin's island
NS = 1.3   # the Navigator's island
HERD = lambda dx=0, f1=300, k=1.0: [ISL(0, 0, MS, 1, WALK_P(-30 + dx, -70, -30 + dx + 30 * k, -70, f1), face=True, houses=6, palms=6),
                                     ISL(0, 0, BS, 2, WALK_P(10 + dx, -40, 10 + dx + 40 * k, -40, f1), houses=2, rock=True),
                                     ISL(0, 0, NS, 3, WALK_P(-20 + dx, -36, -20 + dx + 34 * k, -36, f1), houses=2),
                                     ISL(0, 0, 1.1, 4, WALK_P(-50 + dx, -30, -50 + dx + 34 * k, -30, f1), houses=3),
                                     ISL(0, 0, 0.9, 5, WALK_P(30 + dx, -60, 30 + dx + 40 * k, -60, f1), houses=2)]
JELLY = lambda **kw: {"type": "jellyfish", "pos": [0, -36, -70], "size": 3.4, **kw}

D = lambda x, z, yaw=0, face="neutralTalk", **kw: A("dauhu", x, z, yaw, face, **kw)
BIN = lambda x, z, yaw=0, face="smug", **kw: A("bin", x, z, yaw, face, **{"talk": False, **kw})
NV = lambda x, z, yaw=0, face="neutralTalk", **kw: A("navigator", x, z, yaw, face, **kw)
MAP = lambda x, y, z: props(dict(shape="cyl", pos=[x, y, z], size=[0.75, 0.25], color="#6a8a3a"), dict(shape="cyl", pos=[x, y + 0.14, z], size=[0.6, 0.04], color="#e8d8a8"))

# my island stands still at (0, 0) unless a shot moves it; I stand on top of it
ME = lambda **kw: ISL(0, 0, DS, 9, houses=1, palms=1, **kw)
MY = TOP(DS)

# ================================================================ 1. the law (lines 1-3)
S("law", 0, "sea", [D(0, 0, 20, "deadpan", talk=False, y=MY, look=[-0.4, 0.2])], cam([-8, 8, -30], [4, 8.6, 10], push=0.15, rise=2),
  vfx=[ME(step=False)] + HERD(dx=-40, k=0.4), sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -10}, {"type": "splash", "at": 14, "gain": -10}, {"type": "splash", "at": 34, "gain": -12}])
S("herd", 6, "sea", [], cam([0, 6, -50], [40, 40, 50], push=0.1), vfx=HERD(dx=-30, k=0.6) + [ISL(0, 0, DS, 9, WALK_P(-60, -10, -48, -10), houses=1, palms=1)],
  sfx=[{"type": "splash", "at": 10, "gain": -10}, {"type": "splash", "at": 40, "gain": -10}, pop(rel(8, 6)), pop(rel(10, 6))])
S("cargo", 8, "sea", [], cam([0, 9, -10], [12, 14, 14], push=0.12), vfx=[ISL(0, 0, 1.4, 4, WALK_P(-6, -10, 6, -10), houses=3, palms=4)],
  sfx=[pop(rel(9, 8)), pop(rel(10, 8)), {"type": "bell_pop", "at": rel(11, 8)}])
S("mother", 12, "sea", [], cam([0, 24, -52], [20, 20, -6], push=0.1, rise=4), vfx=[ISL(0, -70, MS, 1, face=True, houses=6, palms=6, open=0)],
  sfx=[{"type": "riser", "at": 0, "gain": -8}, {"type": "bell_pop", "at": rel(18, 12)}])

# ================================================================ 2. the slowest (lines 4-7)
S("name", 21, "sea", [D(0, 0, 10, "neutralTalk", y=MY, faces=[(24, "deadpan")])], close(0, 0, side=1.4, h=MY + 4.8, ty=MY + 4.7), vfx=[ME(step=False)], sfx=[pop(0), {"type": "pop_soft", "at": rel(25, 21)}])
S("last", 27, "sea", [D(0, 0, 90, "deadpan", talk=False, y=MY + 0.2, path=WALK_P(-70, -16, -64, -16))], cam([-20, 4, -30], [-90, 14, 10], push=0.1),
  vfx=[ISL(0, 0, DS, 9, WALK_P(-70, -16, -64, -16), houses=1, palms=1, pace=0.05)] + HERD(dx=10, k=0.5), sfx=[{"type": "splash", "at": 20, "gain": -14}, {"type": "pop_soft", "at": rel(32, 27)}])
S("bin", 33, "sea", [BIN(0, 0, -20, "laugh", y=TOP(BS), clips=[("wave", 35)], path=WALK_P(-2, 0, 6, 0))], cam([2, TOP(BS) + 4.4, 0], [0, TOP(BS) + 6, 13], push=0.1),
  vfx=[ISL(0, 0, BS, 2, WALK_P(-2, 0, 6, 0), houses=2, rock=True)], sfx=[{"type": "whoosh_short", "at": 0}, pop(rel(35, 33)), pop(rel(37, 33))])
NVP = (0, 0)
S("navigator", 39, "sea", [NV(0, 0, 10, "neutralTalk", y=TOP(NS), clips=[HELD("presentPlate")], faces=[(43, "smug")])], cam([0, TOP(NS) + 4.4, 0], [2.6, TOP(NS) + 5.6, 9.6], push=0.12),
  vfx=[ISL(0, 0, NS, 3, houses=2), MAP(0, TOP(NS) + 3.4, 1.3)], sfx=[{"type": "click", "at": rel(43, 39)}, {"type": "bell_pop", "at": rel(46, 39)}])

# ================================================================ 3. the Honey Sea (lines 8-12)
S("rush", 47, "honey", [], cam([0, 6, -40], [-30, 22, 30], push=0.1), vfx=HERD(dx=-40, f1=120, k=1.4),
  sfx=[{"type": "splash", "at": 10}, {"type": "splash", "at": 30, "gain": -4}, {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -18}])
SINK_P = lambda f0, f1, to=0.6: {"stuck": True, "sinkFrom": 0, "sinkTo": to, "k0": f0, "k1": f1}
def STUCK(f0=0, f1=90, to=0.6, dx=0):
    return [ISL(-30 + dx, -70, MS, 1, face=True, houses=6, palms=6, **SINK_P(f0, f1, to * 0.4)), ISL(10 + dx, -40, BS, 2, houses=2, rock=True, **SINK_P(f0, f1, to)),
            ISL(-20 + dx, -36, NS, 3, houses=2, **SINK_P(f0, f1, to)), ISL(-50 + dx, -30, 1.1, 4, houses=3, **SINK_P(f0, f1, to)), ISL(30 + dx, -60, 0.9, 5, houses=2, **SINK_P(f0, f1, to))]
S("stuck", 53, "honey", [], cam([0, 6, -40], [20, 16, 26], push=0.1, shake=TREMBLE(0, 40)), vfx=STUCK(0, rel(57, 53) + 20, 0.4),
  sfx=[{"type": "pop_b", "at": rel(54, 53)}, {"type": "pop_b", "at": rel(55, 53)}, {"type": "riser_fear", "at": rel(56, 53), "gain": -8}])
BIN_SINK = [{"f": 0, "y": -2.0}, {"f": 60, "y": -4.5}]
S("bin_sink", 58, "honey", [BIN(0, 0, 10, "scream", talk=True, y=TOP(BS), lift=BIN_SINK, clips=[HELD("castUpBoth")])], cam([0, TOP(BS) + 2, 0], [3, TOP(BS) + 3.4, 12], push=0.1, shake=TREMBLE(0, 60)),
  vfx=[ISL(0, 0, BS, 2, houses=2, rock=True, stuck=True, sinkFrom=0.4, sinkTo=0.9, k0=0, k1=60)], sfx=[{"type": "pop_b", "at": 10}, {"type": "pop_b", "at": 40}])
S("jelly", 61, "honey", [], cam([0, 4, -70], [50, 30, 40], push=0.08, rise=4), vfx=[JELLY()] + STUCK(0, 1, 0.6, dx=0),
  sound="hit", sfx=[{"type": "riser", "at": 0, "gain": -6}, {"type": "bell_pop", "at": rel(64, 61)}])
S("tickle", 68, "honey", [], cam([0, 10, -40], [20, 12, 6], push=0.1), vfx=[JELLY(pulse=True)] + STUCK(0, 1, 0.6),
  sfx=[pop(rel(70, 68)), {"type": "pop_b", "at": rel(72, 68)}])

# ================================================================ 4. Mother Island wakes (lines 13-14)
S("mother_eyes", 73, "honey", [], cam([-30, 24, -52], [-22, 24, -24], push=0.1, shake=TREMBLE(0, 30)),
  vfx=[ISL(-30, -70, MS, 1, face=True, houses=6, palms=6, open0=0, open1=20, sink=0.24, stuck=True)], sfx=[{"type": "riser", "at": 0, "gain": -6}, {"type": "bell_pop", "at": 22}])
S("sunset", 78, "hdusk", [], cam([-10, 8, -50], [30, 16, 20], push=0.1), vfx=STUCK(0, 1, 0.6) [:0] + [ISL(-30, -70, MS, 1, face=True, houses=6, palms=6, open=1, stuck=True, sinkFrom=0.24, sinkTo=0.4, k0=0, k1=40)] + STUCK(0, 1, 0.6)[1:],
  sfx=[{"type": "pop_b", "at": 20}, {"type": "whoosh_air", "at": rel(80, 78), "gain": -10}])

# ================================================================ 5. late, like every year (lines 15-21)
S("arrive", 83, "hdusk", [D(0, 0, 90, "deadpan", talk=False, y=MY + 0.2, path=WALK_P(-14, 4, -6, 4))], cam([-10, MY + 2.5, 4], [-14, MY + 4.5, 18], push=0.1),
  vfx=[ISL(0, 0, DS, 9, WALK_P(-14, 4, -6, 4), houses=1, palms=1, pace=0.06)] + STUCK(0, 1, 0.6), sfx=[{"type": "splash", "at": 20, "gain": -12}, {"type": "pop_soft", "at": rel(86, 83)}])
SLOW = [{"f": 0, "pos": [-6, 4]}, {"f": rel(90, 87), "pos": [-5, 4]}, {"f": rel(91, 87), "pos": [-5, 4]}, {"f": rel(92, 87) + 20, "pos": [-4, 4]}]
S("slow_steps", 87, "hdusk", [D(-6, 4, 90, "deadpan", talk=False, y=MY + 0.2, path=SLOW)], cam([-5, MY + 2.5, 4], [-1, MY + 4, 18], push=0.08),
  vfx=[ISL(0, 0, DS, 9, SLOW, houses=1, palms=1, pace=0.04)], sfx=[{"type": "click", "at": rel(90, 87)}, {"type": "click", "at": rel(92, 87)}])
S("no_stick", 93, "hdusk", [D(-4, 4, 20, "dotSmile", talk=False, y=MY + 0.2)], close(-4, 4, side=1.4, h=MY + 4.8, ty=MY + 4.7), vfx=[ISL(-4, 4, DS, 9, houses=1, palms=1)], sfx=[{"type": "bell_pop", "at": 6}])
S("shout", 94, "hdusk", [NV(0, 0, 10, "angryTalk", y=TOP(NS) - 2.0, clips=[("pointUp", 96)], faces=[(97, "bigHappy")])], cam([0, TOP(NS) + 2.4, 0], [2.6, TOP(NS) + 3.6, 10], push=0.12),
  vfx=[ISL(0, 0, NS, 3, houses=2, sink=0.4, stuck=True)], sfx=[pop(rel(96, 94)), {"type": "whoosh_quick", "at": rel(97, 94)}])
S("lead", 100, "hdusk", [D(0, 1.6, 10, "deadpan", talk=False, y=MY + 1.5 + 0.2, clips=[("handUpQuick", 105), ("handUpQuick", 107)], faces=[(102, "eyesClosedTalk")])], cam([0, MY + 6.4, 1.6], [2.4, MY + 7.6, 11], push=0.12),
  vfx=[ISL(0, 0, DS, 9, houses=1, palms=1, rock=True)], sfx=[{"type": "click", "at": rel(105, 100)}, {"type": "click", "at": rel(107, 100)}])
FOLLOW = lambda x0, z0, d=14: [{"f": 0, "pos": [x0, z0]}, {"f": 240, "pos": [x0 + d, z0]}]
S("follow", 108, "hdusk", [], cam([0, 8, -46], [-30, 26, 30], push=0.08),
  vfx=[ISL(0, 0, MS, 1, FOLLOW(-30, -70), face=True, houses=6, palms=6, open=1, pace=0.05, sink=0.24), ISL(0, 0, BS, 2, FOLLOW(10, -40), houses=2, rock=True, pace=0.05, sink=0.5),
       ISL(0, 0, NS, 3, FOLLOW(-20, -36), houses=2, pace=0.05, sink=0.5), ISL(0, 0, 1.1, 4, FOLLOW(-50, -30), houses=3, pace=0.05, sink=0.5), ISL(0, 0, DS, 9, FOLLOW(-6, 4), houses=1, palms=1, pace=0.05)],
  sfx=[{"type": "click", "at": rel(110, 108)}, {"type": "click", "at": rel(111, 108)}])

# ================================================================ 6. free (lines 21-24)
S("snore", 112, "hnight", [], cam([0, 6, -70], [40, 26, 30], push=0.08), vfx=[JELLY(), ISL(0, 0, 1.1, 4, WALK_P(10, -40, 60, -40, 200), houses=3)],
  sfx=[{"type": "pop_soft", "at": rel(113, 112)}, {"type": "pop_soft", "at": rel(113, 112) + 30}, {"type": "bell_pop", "at": rel(116, 112)}])
S("bubble", 118, "hnight", [], cam([0, 14, -70], [30, 18, 6], push=0.1), vfx=[JELLY(roll=0, bubble=rel(120, 118))], sfx=[{"type": "whoosh_air", "at": 0, "gain": -8}, {"type": "bell_pop", "at": rel(121, 118)}])
BEACH = [dict(shape="box", pos=[40, 0.8, -30], size=[40, 1.6, 140], color="#f0dca0"), dict(shape="box", pos=[58, 3, -30], size=[8, 6, 140], color="#5cb85a")]
S("first", 123, "shore", [D(0, 0, 90, "happyArcs", talk=False, y=MY + 0.2, path=WALK_P(8, 0, 16, 0))], cam([10, MY + 3, 0], [2, MY + 5, 16], push=0.12),
  vfx=[ISL(0, 0, DS, 9, WALK_P(8, 0, 16, 0), houses=1, palms=1, pace=0.06), props(*BEACH)] + HERD(dx=-60, k=0.5), sfx=[{"type": "bell_pop", "at": 20}, {"type": "crowd_cheer", "at": 10, "dur": 2, "gain": -16}])
S("bin_honey", 128, "shore", [BIN(0, 0, 10, "angryFrown", y=TOP(BS))], cam([0, TOP(BS) + 4.4, 0], [1.6, TOP(BS) + 5, 8.6], push=0.12),
  vfx=[ISL(0, 0, BS, 2, houses=2, rock=True), {"type": "orbs", "mode": "fall", "centre": [0, TOP(BS) + 4.6, 0.6], "box": [1.4, 0.6, 0.4], "count": 8, "colors": ["#f8c43a"], "size": [0.2, 0.35], "glow": 0.5}],
  sfx=[{"type": "pop_b", "at": rel(129, 128)}])
S("wink", 130, "shore", [], cam([0, 25, -49], [10, 24, -22], push=0.1), vfx=[ISL(0, -70, MS, 1, face=True, houses=6, palms=6, open=1, wink=rel(131, 130) + 4)], sfx=[{"type": "click", "at": rel(131, 130) + 4}, pop(rel(132, 130))])

# ================================================================ 7. the new one (lines 25-27)
S("new_island", 134, "sea", [], cam([-30, 3, -20], [-56, 7, 10], push=0.1),
  vfx=HERD(dx=0, k=0.6) + [ISL(0, 0, DS, 9, WALK_P(-36, -14, -28, -14), houses=1, palms=1, pace=0.06), ISL(0, 0, 0.25, 11, WALK_P(-46, -12, -40, -12), houses=1, palms=1, pace=0.06)],
  sfx=[{"type": "riser", "at": 0, "gain": -10}, pop(rel(139, 134)), {"type": "bell_pop", "at": rel(141, 134)}])
S("slow_too", 142, "sea", [D(-28, -14, -90, "happyArcs", talk=False, y=MY + 0.2, path=WALK_P(-28, -14, -25, -14, 200))], cam([-27, MY + 3, -13], [-22, MY + 5, -1], push=0.1),
  vfx=[ISL(0, 0, DS, 9, WALK_P(-28, -14, -25, -14, 200), houses=1, palms=1, pace=0.05), ISL(0, 0, 0.25, 11, WALK_P(-34, -10, -31, -10, 200), houses=1, palms=1, pace=0.05)],
  sfx=[{"type": "click", "at": 10}, {"type": "click", "at": 50}])
S("question", 144, "sea", [D(0, 0, 0, "dotSmile", y=MY, faces=[(146, "neutralTalk"), (148, "happyArcs")])], close(0, 0, side=1.2, whip=8, h=MY + 4.8, ty=MY + 4.7), vfx=[ME(step=False)], sfx=[whoosh()])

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
story = {"audio": "audio/walking-islands.vi.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
