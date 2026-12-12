"""Thumbnail for 影が夜に家出する世界: deadpan Yuki on the dark street, his giant shadow towering behind him, the
shadow eater's violet eyes in the sky, small shadows playing in the lane. Writes thumb_tall.json (1080x1920)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json"), encoding="utf-8"))
LOOK = {"sky": {"top": "#060818", "horizon": "#1c2448", "gradientHeight": 0.5, "haze": "#262e58", "hazeHeight": 0.08, "cloudLight": "#3a4470", "cloudDark": "#0c1024", "cloudCover": 0.25, "cloudScale": 1.2, "cloudSeed": 6},
        "fog": {"color": "#141a36", "density": 0.008},
        "post": {"toneMapping": "none", "exposure": 1.1, "bloom": {"strength": 0.4, "radius": 0.7, "threshold": 0.86}, "ao": {"radius": 1.2, "intensity": 1},
                 "grade": {"saturation": 1.15, "contrast": 1.08, "lift": [0, 0, 0.015], "gain": [0.98, 1, 1.06], "gamma": 1, "vignette": 0.25}},
        "lights": {"hemi": {"sky": "#7a86c8", "ground": "#24242e", "intensity": 1.6}, "key": {"color": "#dce4ff", "intensity": 2.6, "from": [0.35, 0.6, 0.8], "shadow": True}}}
def actor(ch, x, z, yaw, face, clip=None, scale=None):
    a = {"character": ch, "pos": [x, z], "yaw": yaw, "faces": [{"v": face, "f": 0}], "blink": False}
    if clip: a["clips"] = [{"clip": clip, "at": -10}]
    if scale: a["scale"] = scale
    return a
actors = [actor("yuki", 0, 5, 0, "deadpan"), actor("sh_yuki", 0, -9, 0, "angryFrown", "castUpBoth", scale=3.2),
          actor("sh_brock", -3.4, 2.5, 25, "nervous"), actor("sh_pip", 3.4, 2.8, -25, "worried")]
vfx = [{"type": "dragon", "palette": "shadow", "centre": [0, 34, -70], "length": 70, "radius": 3.2, "amp": 9, "speed": 0.7},
       {"type": "skyText", "text": "0:00", "pos": [8, 30, -40], "height": 2.5, "color": "#ffd86a"}]
shot = {"id": "thumb", "frames": 2, "set": "japanStreet", "setParams": {"night": True, "lit": 0.4}, "look": "DAY_SUN", "lookOverrides": LOOK, "shadow": {"focus": [0, 0, -4], "extent": 34},
        "actors": actors, "vfx": vfx, "motionBlur": "off",
        "camera": {"fov": 56, "keys": [{"f": 0, "pos": [0, 4.5, 21], "target": [0, 10.5, -6]}, {"f": 1, "pos": [0, 4.5, 21], "target": [0, 10.5, -6]}]}}
json.dump({"shots": {"fps": 30, "width": 1080, "height": 1920, "shots": [shot], "cast": cast}, "captions": []}, open(os.path.join(HERE, "thumb_tall.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wrote thumb_tall.json")
