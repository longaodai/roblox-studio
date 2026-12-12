"""Thumbnail for 一日千文字しか話せない世界: calm Yuki (green counter) on a sunny Japanese street, Brock and the mayor
shouting with no sound (red counters). Writes thumb_tall.json (1080x1920); render it with the Final composition,
then add the title with projects/jp/word-budget/thumb_text.py."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json"), encoding="utf-8"))
SKY = {"top": "#3f7ad8", "horizon": "#a8cdf6", "gradientHeight": 0.5, "haze": "#dbe9fa", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.3, "cloudScale": 1.3, "cloudSeed": 8}
LOOK = {"sky": SKY, "fog": {"color": "#cfdcf2", "density": 0.004},
        "post": {"toneMapping": "none", "exposure": 1.08, "bloom": {"strength": 0.32, "radius": 0.6, "threshold": 0.88}, "ao": {"radius": 1.2, "intensity": 1.0},
                 "grade": {"saturation": 1.22, "contrast": 1.06, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0.2}},
        "lights": {"hemi": {"sky": "#e6ecff", "ground": "#9a948c", "intensity": 1.15}, "key": {"color": "#fff0d8", "intensity": 3.1, "from": [0.35, 0.6, 0.8], "shadow": True}}}
def actor(ch, x, z, yaw, face, clip=None):
    a = {"character": ch, "pos": [x, z], "yaw": yaw, "faces": [{"v": face, "f": 0}], "blink": False}
    if clip: a["clips"] = [{"clip": clip, "at": -10}]
    return a
actors = [actor("yuki", 0, 2.0, 0, "deadpan"), actor("brock", -3.6, -0.8, 22, "scream", "armsUp"), actor("mayor", 3.6, -0.8, -22, "scream", "castUpBoth"),
          actor("teacher", -5.0, -5.5, 20, "hollowShock"), actor("mom", 4.6, -5.6, -20, "hollowShock")]
JP = {"hairs": ["#17120f", "#2a1c14", "#3a2618"], "shirts": ["#f2f0ea", "#e8a0b0", "#f6d24a", "#7ab8e8", "#8ad0a0", "#f08a5a"], "legs": ["#2a2a34", "#3a4a6a"]}
crowds = [{"palette": "water", "count": 26, "area": [-4.5, -40, 4.5, -9], "facing": 0, "cheer": 0, "seed": 4, "mood": "stunned", **JP}]
shot = {"id": "thumb", "frames": 2, "set": "japanStreet", "look": "DAY_SUN", "lookOverrides": LOOK, "shadow": {"focus": [0, 0, -4], "extent": 34},
        "actors": actors, "crowds": crowds, "motionBlur": "off",
        "camera": {"fov": 46, "keys": [{"f": 0, "pos": [0, 6.0, 21], "target": [0, 6.0, 0]}, {"f": 1, "pos": [0, 6.0, 21], "target": [0, 6.0, 0]}]}}
json.dump({"shots": {"fps": 30, "width": 1080, "height": 1920, "shots": [shot], "cast": cast}, "captions": []}, open(os.path.join(HERE, "thumb_tall.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wrote thumb_tall.json")
