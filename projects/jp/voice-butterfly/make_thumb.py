"""Thumbnail for 声が蝶になる世界: deadpan Yuki under the silver web full of caught butterflies, his tiny grey one rising,
the Thread Princess behind. Writes thumb_tall.json (1080x1920)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json"), encoding="utf-8"))
LOOK = {"sky": {"top": "#0a1238", "horizon": "#2a3462", "gradientHeight": 0.5, "haze": "#34406a", "hazeHeight": 0.08, "cloudLight": "#4a5a88", "cloudDark": "#141c38", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 3},
        "fog": {"color": "#1c2448", "density": 0.006},
        "post": {"toneMapping": "none", "exposure": 1.1, "bloom": {"strength": 0.4, "radius": 0.7, "threshold": 0.86}, "ao": {"radius": 1.2, "intensity": 1},
                 "grade": {"saturation": 1.25, "contrast": 1.06, "lift": [0, 0, 0.01], "gain": [1, 1, 1.03], "gamma": 1, "vignette": 0.22}},
        "lights": {"hemi": {"sky": "#8a96d0", "ground": "#2a2a38", "intensity": 1.6}, "key": {"color": "#ffe6d0", "intensity": 2.8, "from": [0.3, 0.6, 0.8], "shadow": True}}}
MIXED = ["#ffd84a", "#ff4a4a", "#ff8ac8", "#7ad8ff", "#9aff8a", "#b08aff"]
actors = [{"character": "yuki", "pos": [-1.6, 5], "yaw": 10, "faces": [{"v": "deadpan", "f": 0}], "blink": False, "look": [0, -0.05]}]
WEB = dict(centre=[0, 21, -6], radius=24, pitch=-84)
vfx = [{"type": "web", **WEB, "sag": 3}, {"type": "butterflies", "mode": "web", **WEB, "count": 120, "colors": MIXED, "size": [1.6, 3.6]},
       {"type": "spider", "pos": [7.5, 0, -16], "yaw": -25, "size": 1.4, "eyes": 0},
       {"type": "butterflies", "mode": "fly", "from": [-0.6, 10.2, 6.5], "to": [-0.6, 10.3, 6.5], "f0": 0, "f1": 2, "count": 1, "colors": ["#a2a2ac"], "size": [0.9, 0.95]}]
shot = {"id": "thumb", "frames": 2, "set": "japanStreet", "setParams": {"night": True}, "look": "DAY_SUN", "lookOverrides": LOOK, "shadow": {"focus": [0, 0, -4], "extent": 34},
        "actors": actors, "vfx": vfx, "motionBlur": "off",
        "camera": {"fov": 64, "keys": [{"f": 0, "pos": [0, 3.2, 17], "target": [0.5, 12.5, -6]}, {"f": 1, "pos": [0, 3.2, 17], "target": [0.5, 12.5, -6]}]}}
json.dump({"shots": {"fps": 30, "width": 1080, "height": 1920, "shots": [shot], "cast": cast}, "captions": []}, open(os.path.join(HERE, "thumb_tall.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wrote thumb_tall.json")
