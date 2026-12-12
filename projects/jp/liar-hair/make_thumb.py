"""Thumbnail for 嘘をつくと髪の色が変わる世界: silver-haired Yuki among classmates with pink, purple and red hair.
usage: python projects/jp/liar-hair/make_thumb.py   (run from the studio folder)
then render thumb_wide.json (1280x720) and thumb_tall.json (1080x1920) with the Final composition, and add the title
with projects/jp/liar-hair/thumb_text.py."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json"), encoding="utf-8"))
RED, WHITE, YEL = "#e5483c", "#f2efe9", "#f6d24a"
BLUE_SKY = {"top": "#3f7ad8", "horizon": "#a8cdf6", "gradientHeight": 0.5, "haze": "#dbe9fa", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.3, "cloudScale": 1.3, "cloudSeed": 8}
LOOK = {"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.006},
        "post": {"toneMapping": "none", "exposure": 1.08, "bloom": {"strength": 0.32, "radius": 0.6, "threshold": 0.88}, "ao": {"radius": 1.2, "intensity": 1.0},
                 "grade": {"saturation": 1.22, "contrast": 1.06, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0.25}},
        "lights": {"hemi": {"sky": "#e6ecff", "ground": "#9a948c", "intensity": 1.15}, "key": {"color": "#fff0d8", "intensity": 3.1, "from": [0.35, 0.6, 0.8], "shadow": True}}}

def steam(x, z, col, big=1.0):
    return {"type": "steam", "pos": [x, 5.4, z], "color": col, "count": int(26 * big), "spread": 1.3 * big, "rise": 7 * big, "size": 3.0 * big, "opacity": 0.85}

def actor(ch, x, z, yaw, face, clip=None):
    a = {"character": ch, "pos": [x, z], "yaw": yaw, "faces": [{"v": face, "f": 0}], "blink": False}
    if clip: a["clips"] = [{"clip": clip, "at": -10}]
    return a

def scene(w, h, cam_pos, target, fov):
    actors = [actor("yuki", 0, 2.0, 0, "blank"),
              actor("brock_red", -4.2, -0.5, 22, "angryTalk", "pointUp"), actor("girl_pink", 4.2, -0.4, -22, "hollowShock"),
              actor("boy_purple", -7.5, -3.5, 25, "laugh"), actor("buddy_pink", 7.6, -3.6, -25, "nervous")]
    vfx = []
    RB = ["#f07aa8", "#8a4ad8", "#d8282a", "#f2a0c0", "#b060e0"]
    crowds = [{"palette": "fire", "count": 40, "area": [-18, -24, 18, -8], "facing": 0, "cheer": 0, "seed": 4, "mood": "stunned", "hairs": RB},
              {"palette": "water", "count": 30, "area": [-18, -24, 18, -8], "facing": 0, "cheer": 0, "seed": 9, "mood": "stunned", "hairs": RB}]
    shot = {"id": "thumb", "frames": 2, "set": "tabletPlaza", "look": "DAY_COOL", "lookOverrides": LOOK, "shadow": {"focus": [0, 0, 0], "extent": 30},
            "actors": actors, "crowds": crowds, "motionBlur": "off",
            "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam_pos, "target": target}, {"f": 1, "pos": cam_pos, "target": target}]}}
    return {"shots": {"fps": 30, "width": w, "height": h, "shots": [shot], "cast": cast}, "captions": []}

for name, d in (("thumb_wide", scene(1280, 720, [0, 5.6, 15.5], [0, 4.6, 0], 40)), ("thumb_tall", scene(1080, 1920, [0, 6.0, 21], [0, 6.0, 0], 46))):
    json.dump(d, open(os.path.join(HERE, f"{name}.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wrote thumb_wide.json and thumb_tall.json")
