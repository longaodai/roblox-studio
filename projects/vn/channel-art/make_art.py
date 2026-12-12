"""Writes render inputs for the Đậu Hũ Đây profile picture and banner (2026-12-12): Đậu Hũ in his varsity jacket on the
sky-fishing rooftops, the sky full of sky fish and the cloud whale far away (the world of the channel's top video).
usage: python projects/vn/channel-art/make_art.py   (run from the studio folder)
then:  npx remotion still src/index.ts Final out/vn/_channel-art/channel_avatar.png --props=projects/vn/channel-art/avatar.json --gl=angle
       npx remotion still src/index.ts Final out/vn/_channel-art/channel_banner_bg.png --props=projects/vn/channel-art/banner.json --gl=angle
       python projects/vn/channel-art/add_text.py out/vn/_channel-art/channel_banner_bg.png out/vn/_channel-art/channel_banner.png
YouTube sizes: profile picture 800 x 800 (shown as a circle); banner 2560 x 1440, safe area for text and faces = the middle
1546 x 423."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "data", "library", "characters")
lib = lambda f, k: json.load(open(os.path.join(LIB, f), encoding="utf-8"))[k]
cast = {"dauhu": lib("dauhu.json", "dauhu"), "bin": lib("rival.json", "rival"), "na": lib("sister.json", "sister")}

SKY = {"top": "#3f7fe0", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06, "cloudLight": "#ffffff",
       "cloudDark": "#aebcd8", "cloudCover": 0.3, "cloudScale": 1.3, "cloudSeed": 5}
LOOK = {"sky": SKY, "fog": {"color": "#cfdcf2", "density": 0.004},
        "post": {"toneMapping": "none", "exposure": 1.05, "bloom": {"strength": 0.25, "radius": 0.6, "threshold": 0.95}, "ao": {"radius": 1.2, "intensity": 1.0},
                 "grade": {"saturation": 1.15, "contrast": 1.03, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}},
        "lights": {"hemi": {"sky": "#e8f0ff", "ground": "#a09a8c", "intensity": 1.1}, "key": {"color": "#fff4d8", "intensity": 3.4, "from": [0.5, 0.62, 0.7], "shadow": True}}}

RY = 6.0   # roof height
def ROOF(x, z, w=12, d=9, y=RY, col="#b04a36"):
    return [dict(shape="box", pos=[x, y - 0.35, z], size=[w, 0.7, d], color=col), dict(shape="box", pos=[x, y - 0.05, z], size=[w - 0.6, 0.12, d - 0.6], color="#c8624a"),
            dict(shape="box", pos=[x, y / 2 - 0.4, z], size=[w - 1.2, y - 0.8, d - 1.2], color="#d8c8a8"),
            dict(shape="box", pos=[x - w / 2 + 1.4, y + 0.9, z - d / 2 + 1.2], size=[1.0, 1.8, 1.0], color="#7a5a48")]
FISHC = ["#ff6a3c", "#ffd24a", "#4ac8ff", "#ff5a8a", "#7aff9a", "#b08aff", "#ff9a5a"]
def FISH(mode, centre, **kw): return {"type": "skyFish", "mode": mode, "centre": list(centre), "colors": FISHC, **kw}
def WHALE(pos, yaw=80, size=3, **kw): return {"type": "whale", "pos": list(pos), "yaw": yaw, "size": size, "glow": 0.3, **kw}
def props(*items): return {"type": "props", "items": [dict(i) for i in items]}

def actor(ch, x, z, yaw, face, y=0.0, clip=None, **kw):
    a = {"character": ch, "pos": [x, z], "y": y, "yaw": yaw, "faces": [{"v": face, "f": 0}], "blink": False, **kw}
    if clip: a["clips"] = [{"clip": clip, "at": -10}]
    return a

def still(width, height, actors, cam_pos, cam_target, fov, vfx, focus):
    shot = {"id": "art", "frames": 2, "set": "fireStreet", "setParams": {"bowls": None}, "look": "DAY_SUN", "lookOverrides": LOOK,
            "shadow": {"focus": focus, "extent": 40}, "actors": actors, "vfx": vfx,
            "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam_pos, "target": cam_target}, {"f": 1, "pos": cam_pos, "target": cam_target}]},
            "motionBlur": "off"}
    return {"shots": {"fps": 30, "width": width, "height": height, "shots": [shot], "cast": cast}, "captions": []}

ROOFS = ROOF(5, -2, 16, 9) + ROOF(-12, -16, 11, 8, 7.5, "#4a6aa8") + ROOF(16, -22, 12, 9, 8.5, "#3a8a6a") + ROOF(-2, -36, 13, 9, 6.5, "#b06a2a")

# profile picture: Đậu Hũ head and shoulders, deadpan-smug, sky fish swimming round his head
avatar = still(800, 800, [actor("dauhu", 0, 0, 10, "smug", y=RY)], [1.0, RY + 4.75, 6.2], [0.1, RY + 4.9, 0], 34,
               [props(*ROOFS), FISH("school", (0, RY + 6.2, -3), count=9, radius=[3.5, 2], height=1.2, size=[0.55, 0.8])], [0, RY, 0])
# banner: Bin, Đậu Hũ (with the sky-fishing rod) and Na on the red roof right of centre, title space on the left, the sky full of fish
banner = still(2560, 1440, [
    actor("bin", 2.9, -2.4, 10, "smug", y=RY, clip="pointUp"),
    actor("dauhu", 5.1, -0.4, -2, "smug", y=RY),
    actor("na", 7.3, -1.8, -14, "laugh", y=RY, clip="cheerLoop"),
], [0, RY + 4.6, 27], [0, RY + 4.4, 0], 30,
    [props(*ROOFS), FISH("school", (6, RY + 9.5, -10), count=18, radius=[9, 4], height=3, size=[0.7, 1.1]),
     FISH("stream", (10, 30, -70), count=22, yaw=95, box=[60, 14, 30], size=[1.0, 1.8]), WHALE((-34, 34, -110), 70, 3.0)], [4, RY, -2])
for name, d in (("avatar", avatar), ("banner", banner)):
    json.dump(d, open(os.path.join(HERE, f"{name}.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wrote avatar.json and banner.json")
