"""Thumbnail for 笑うと体が浮く世界: deadpan Yuki is the only one on the ground; the laughing festival floats all
around him, the giant fox glows behind. Writes thumb_tall.json (1080x1920); render it with the Final composition,
then add the title with projects/jp/laugh-float/thumb_text.py."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json"), encoding="utf-8"))
LOOK = {"sky": {"top": "#0c1648", "horizon": "#4a3a7a", "gradientHeight": 0.5, "haze": "#5a4a8a", "hazeHeight": 0.08, "cloudLight": "#6a70a8", "cloudDark": "#1a1a3a", "cloudCover": 0.25, "cloudScale": 1.2, "cloudSeed": 3},
        "fog": {"color": "#2a2a50", "density": 0.004},
        "post": {"toneMapping": "none", "exposure": 1.08, "bloom": {"strength": 0.36, "radius": 0.7, "threshold": 0.88}, "ao": {"radius": 1.2, "intensity": 1},
                 "grade": {"saturation": 1.2, "contrast": 1.06, "lift": [0, 0, 0.01], "gain": [1, 1, 1.02], "gamma": 1, "vignette": 0.22}},
        "lights": {"hemi": {"sky": "#8a90d0", "ground": "#3a2a2a", "intensity": 1.6}, "key": {"color": "#ffe0c8", "intensity": 2.8, "from": [0.3, 0.6, 0.8], "shadow": True}}}
def actor(ch, x, z, yaw, face, clip=None, lift=0, roll=0):
    a = {"character": ch, "pos": [x, z], "yaw": yaw, "faces": [{"v": face, "f": 0}], "blink": False}
    if clip: a["clips"] = [{"clip": clip, "at": -10}]
    if lift: a["lift"] = lift
    if roll: a["roll"] = roll
    return a
actors = [actor("yuki", 0, 1.5, 0, "deadpan"),
          actor("mikoto", -3.6, -1.0, 20, "laugh", "armsUp", lift=4.6, roll=12), actor("brock", 3.8, -1.5, -20, "laugh", "armsUp", lift=6.2, roll=-14),
          actor("mom", -4.4, -5.5, 25, "laugh", "cheerLoop", lift=9.5, roll=-8), actor("pip", -0.8, -6.0, 10, "bigHappy", "armsUp", lift=12.5, roll=10),
          actor("priest", 4.6, -6.0, -20, "laugh", "armsUp", lift=11.0, roll=8)]
JP = {"hairs": ["#17120f", "#2a1c14", "#3a2618"], "shirts": ["#2a3a7a", "#f2f0ea", "#e87a9a", "#4a8aca", "#f6d24a", "#c8402a"], "legs": ["#2a2a34", "#3a4a6a"]}
crowds = [{"palette": "water", "count": 40, "area": [-14, -16, 14, -4], "facing": 0, "cheer": 0, "seed": 9, "mood": "laugh", "lift": [6, 22], "tumble": 0.4, **JP}]
vfx = [{"type": "fox", "pos": [0, 0, -17], "size": 3.0, "fire": True, "eyes": -1},
       {"type": "fireworks", "bursts": [{"f": -20, "pos": [-14, 34, -40], "color": "#ff5a7a", "r": 9}, {"f": -16, "pos": [14, 38, -44], "color": "#ffd24a", "r": 10}]}]
shot = {"id": "thumb", "frames": 2, "set": "shrine", "setParams": {"stalls": True}, "look": "NIGHT_EMBER", "lookOverrides": LOOK, "shadow": {"focus": [0, 0, -4], "extent": 34},
        "actors": actors, "crowds": crowds, "vfx": vfx, "motionBlur": "off",
        "camera": {"fov": 58, "keys": [{"f": 0, "pos": [0, 4.2, 9.5], "target": [0, 9.5, -8]}, {"f": 1, "pos": [0, 4.2, 9.5], "target": [0, 9.5, -8]}]}}
json.dump({"shots": {"fps": 30, "width": 1080, "height": 1920, "shots": [shot], "cast": cast}, "captions": []}, open(os.path.join(HERE, "thumb_tall.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wrote thumb_tall.json")
