"""Writes render inputs for the channel's profile picture and banner, using the recurring cast in data/library.
usage: python projects/jp/channel-art/make_art.py   (run from the studio folder)
then:  npx remotion still src/index.ts Final out/jp/_channel-art/channel_avatar.png --props=projects/jp/channel-art/avatar.json --gl=angle
       npx remotion still src/index.ts Final out/jp/_channel-art/channel_banner_bg.png --props=projects/jp/channel-art/banner.json --gl=angle
YouTube sizes: profile picture 800 x 800 (shown as a circle); banner 2560 x 1440 with the safe area for text and faces
in the middle 1546 x 423 (what every device shows)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "data", "library", "characters")
lib = lambda f, k: json.load(open(os.path.join(LIB, f), encoding="utf-8"))[k]
cast = {"yuki": lib("silver_hoodie_boy.json", "yuki"), "buddy": lib("buddy.json", "buddy"), "rival": lib("rival.json", "rival"),
        "sister": lib("sister.json", "sister"), "mom": lib("mom.json", "mom"), "grandma": lib("grandma.json", "grandma")}

BLUE_SKY = {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.36, "cloudScale": 1.3, "cloudSeed": 5}
DAY = {"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.006},
       "post": {"toneMapping": "none", "exposure": 1.05, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.2, "intensity": 1.0},
                "grade": {"saturation": 1.1, "contrast": 1.02, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}},
       "lights": {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 1.1}, "key": {"color": "#fff0d8", "intensity": 3.0, "from": [0.4, 0.6, 0.75], "shadow": True}}}

def actor(ch, x, z, yaw, face, clip=None):
    a = {"character": ch, "pos": [x, z], "yaw": yaw, "faces": [{"v": face, "f": 0}], "blink": False}
    if clip: a["clips"] = [{"clip": clip, "at": -10}]
    return a

def still(width, height, actors, cam_pos, cam_target, fov, set_params=None):
    shot = {"id": "art", "frames": 2, "set": "fireStreet", "setParams": set_params or {"bowls": None, "houses": {"lit": 0.2}},
            "look": "DAY_SUN", "lookOverrides": DAY, "shadow": {"focus": [0, 0, 0], "extent": 30}, "actors": actors,
            "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam_pos, "target": cam_target}, {"f": 1, "pos": cam_pos, "target": cam_target}]},
            "motionBlur": "off"}
    return {"shots": {"fps": 30, "width": width, "height": height, "shots": [shot], "cast": cast}, "captions": []}

# profile picture: Yuki, head and shoulders, a confident smile, slightly from below
avatar = still(800, 800, [actor("yuki", 0, 0, 12, "smug")], [1.0, 4.8, 6.0], [0.1, 4.8, 0], 32)
# banner: the whole cast on the right half of the safe area, room on the left for the title
banner = still(2560, 1440, [
    actor("rival", 3.5, -1.4, 4, "smug"), actor("mom", 5.9, -1.4, -6, "dotSmile"), actor("grandma", 7.7, -2.2, -18, "happyArcs"),
    actor("buddy", 2.3, 2.2, 12, "bigHappy", "handUpQuick"), actor("yuki", 4.7, 2.6, -2, "smug"), actor("sister", 7.0, 2.2, -14, "laugh", "cheerLoop"),
], [0, 4.6, 27], [0, 4.25, 0], 30)
for name, d in (("avatar", avatar), ("banner", banner)):
    json.dump(d, open(os.path.join(HERE, f"{name}.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wrote avatar.json and banner.json")
