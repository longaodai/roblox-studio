"""Test stills for the new engine pieces of video #5: shrine set, fox statue, fox spirit, dragon, floating crowd,
fireworks, sky text, the staircase. usage: python projects/jp/laugh-float/make_settest.py projects/jp/laugh-float/settest.json"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json"), encoding="utf-8"))

NIGHT = {"sky": {"top": "#0a1238", "horizon": "#3a3a6a", "gradientHeight": 0.5, "haze": "#4a4070", "hazeHeight": 0.08, "cloudLight": "#5a6090", "cloudDark": "#1a1a3a", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 3},
         "fog": {"color": "#2a2a4a", "density": 0.006},
         "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.42, "radius": 0.7, "threshold": 0.85}, "ao": {"radius": 1.2, "intensity": 1}, "grade": {"saturation": 1.1, "contrast": 1.02, "lift": [0, 0, 0.01], "gain": [1.0, 0.98, 1.02], "gamma": 1, "vignette": 0}},
         "lights": {"hemi": {"sky": "#7a80c0", "ground": "#3a2a2a", "intensity": 1.5}, "key": {"color": "#ffd8b8", "intensity": 2.4, "from": [0.4, 0.7, 0.7], "shadow": True}}}

def shot(i, set_, sp, actors, cam, crowds=(), vfx=(), frame=40):
    return {"id": f"t{i}", "frames": 1, "startAt": frame, "set": set_, "setParams": sp, "look": "NIGHT_EMBER", "lookOverrides": NIGHT, "actors": actors,
            "camera": {"fov": 50, "keys": [{"f": 0, "pos": cam[0], "target": cam[1]}]}, "shadow": {"focus": [0, 0, -8], "extent": 40}, "crowds": list(crowds), "vfx": list(vfx)}
A = lambda c, x, z, yaw=0, face="neutralTalk", **kw: {"character": c, "pos": [x, z], "yaw": yaw, "faces": [{"f": 0, "v": face}], **kw}
festival = lambda area, n, seed, mood="cheer", **kw: {"palette": "water", "count": n, "area": area, "facing": 0, "cheer": 0.3, "seed": seed, "mood": mood,
    "hairs": ["#17120f", "#2a1c14", "#3a2618", "#1c1a1e"], "shirts": ["#2a3a7a", "#f2f0ea", "#e87a9a", "#4a8aca", "#f6d24a", "#c8402a"], "legs": ["#2a2a34", "#3a4a6a"], **kw}
sy = lambda z: -(z - 13) * 0.6   # top of the stair step at z
statue = {"type": "foxStatue", "pos": [5.5, 0, -13], "yaw": -30, "size": 1.0, "rope": True, "eyes": 20}
shots = [
    shot(0, "shrine", {}, [A("yuki", 0.8, -2, 0, "deadpan"), A("mikoto", -1.0, -1.4, 20, "laugh")], ([3, 8, 9], [0, 5, -20]),
         [festival([-8, -14, 8, 4], 40, 3)], [statue]),
    shot(1, "shrine", {}, [A("brock", 1.6, -10, 120, "smug")], ([1.5, 5.5, -4], [5.5, 4.6, -13]), [], [statue]),
    shot(2, "shrine", {}, [A("yuki", 1, 3, 180, "deadpan")], ([5, 7, 10], [0, 9, -14]), [festival([-8, -4, 8, 6], 25, 4, mood="laugh")],
         [{"type": "fox", "pos": [0, 0, -14], "yaw": 0, "size": 3.0, "fire": True, "eyes": -1}]),
    shot(3, "shrine", {}, [A("yuki", 0, 24, 180, "deadpan", lift=sy(24))], ([2, sy(40) + 5, 40], [0, -3, 16]), [],
         [{"type": "dragon", "centre": [0, 2, 6], "length": 44, "radius": 1.6, "amp": 5}]),
    shot(4, "shrine", {"stalls": False}, [A("mom", -2, 16, 160, "laugh", lift=10, bob=0.5), A("pip", -0.6, 16.6, 200, "bigHappy", lift=8.2, bob=0.5)], ([2, 14, 34], [0, 20, -10]),
         [festival([-14, -10, 14, 20], 60, 5, mood="laugh", lift=[4, 26], rise=0.02, tumble=0.4)],
         [{"type": "fireworks", "centre": [0, 40, -60], "box": [80, 16, 20], "every": 8},
          {"type": "skyText", "text": "ふとんがふっとんだ", "pos": [0, 32, -30], "height": 5, "appear": 0}]),
    shot(5, "shrine", {}, [A("yuki", 0, 24, 180, "deadpan", lift=sy(24), clips=[{"clip": "walk", "at": 0}])], ([2, sy(36) + 4, 36], [0, -4, 18])),
    shot(6, "shrine", {"stalls": False}, [A("yuki", 0.8, -15, 160, "deadpan")], ([2.5, 3.5, -6], [0, 2.5, -16]), [],
         [{"type": "fox", "pos": [-1, 0, -16], "yaw": 20, "size": 0.38, "tails": 9, "eyes": -1}]),
]
out = {"shots": {"fps": 30, "width": 720, "height": 1280, "shots": shots, "cast": cast}, "captions": [], "audio": None}
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False)
print("wrote", sys.argv[1], len(shots), "shots")
