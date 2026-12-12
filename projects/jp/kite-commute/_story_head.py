"""Writes story.json for 「声が蝶になる世界🦋」 (voice-butterfly, video #7, Japanese narration).
usage: python projects/jp/shadow-out/make_story.py   (run from the studio folder)
Cues: P(line, prefix) = first caption phrase of script line `line` starting with `prefix` (chunks.txt).
WD(phrase) / UF(fraction) inside a shot are resolved to local frames at the end; F(n) = a clip at local frame n.
Shadows are the cast's sh_* doubles; a shadow attached to its owner stands right behind them (z - 0.7)."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "_helpers.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- looks
J_DAY = json.loads(json.dumps(DAY)); J_DAY["sky"]["cloudCover"] = 0.3; J_DAY["post"]["grade"]["saturation"] = 1.12
NIGHT_POST = {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.36, "radius": 0.7, "threshold": 0.88}, "ao": {"radius": 1.2, "intensity": 1}, "grade": {"saturation": 1.08, "contrast": 1.02, "lift": [0, 0, 0.012], "gain": [0.97, 1.0, 1.06], "gamma": 1, "vignette": 0}}
NIGHT = {"sky": {"top": "#0a1230", "horizon": "#28345e", "gradientHeight": 0.5, "haze": "#34406a", "hazeHeight": 0.08, "cloudLight": "#4a5a88", "cloudDark": "#141c38", "cloudCover": 0.4, "cloudScale": 1.2, "cloudSeed": 3},
         "fog": {"color": "#202c50", "density": 0.009}, "post": NIGHT_POST,
         "lights": {"hemi": {"sky": "#7a86c0", "ground": "#2a2a3a", "intensity": 1.5}, "key": {"color": "#dce4ff", "intensity": 2.2, "from": [0.4, 0.7, 0.7], "shadow": True}}}
NEWMOON = {"sky": {"top": "#04050c", "horizon": "#121628", "gradientHeight": 0.5, "haze": "#1a1e34", "hazeHeight": 0.08, "cloudLight": "#2a2e48", "cloudDark": "#0a0c18", "cloudCover": 0.2, "cloudScale": 1.2, "cloudSeed": 6},
           "fog": {"color": "#121830", "density": 0.011}, "post": {**NIGHT_POST, "exposure": 0.95},
           "lights": {"hemi": {"sky": "#6a74a8", "ground": "#22222e", "intensity": 1.35}, "key": {"color": "#c8d2ff", "intensity": 1.9, "from": [0.4, 0.7, 0.7], "shadow": True}}}
DAWN = {"sky": {"top": "#5a6eb0", "horizon": "#f6b088", "gradientHeight": 0.45, "haze": "#f8c8a0", "hazeHeight": 0.08, "cloudLight": "#ffd8c0", "cloudDark": "#8a7aa0", "cloudCover": 0.35, "cloudScale": 1.2, "cloudSeed": 4},
        "fog": {"color": "#e8c4b4", "density": 0.006}, "post": {**NIGHT_POST, "exposure": 1.0, "grade": {**NIGHT_POST["grade"], "gain": [1.04, 0.99, 0.95]}},
        "lights": {"hemi": {"sky": "#e8cfc8", "ground": "#6a5a58", "intensity": 1.3}, "key": {"color": "#ffc8a0", "intensity": 2.8, "from": [0.55, 0.3, 0.7], "shadow": True}}}
ROOM = {"chairs": [], "table": None, "wall": "#c8d2e6", "wallDark": "#b0bad0", "mortar": "#aab4ca", "tile": "#8aa0c8", "tileDark": "#7488b4",
        "stoneBand": None, "floor": "#b08a62", "floorDark": "#906c48", "ceiling": "#d8dce8", "window": {"z": -5.5, "width": 5, "y0": 5.0, "y1": 9.6, "glow": 0.25, "sky": "#101a3a"}}
ROOM_L = {"lights": {"hemi": {"sky": "#8a96c8", "ground": "#3a3448", "intensity": 1.3}, "key": {"color": "#ffd6a8", "intensity": 2.2, "from": [0.5, 0.6, 0.7], "shadow": True}},
          "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.2, "intensity": 1.0}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0.01], "gain": [0.98, 1, 1.04], "gamma": 1, "vignette": 0}}}
CLASS_ROOM = {"chairs": [], "table": None, "wall": "#eef0ec", "wallDark": "#dadcd6", "mortar": "#cfd2cc", "tile": "#8ab0d8", "tileDark": "#7096c0",
              "stoneBand": None, "floor": "#c9a678", "floorDark": "#a8865a", "ceiling": "#f0f0ec", "window": {"z": -5.5, "width": 6, "y0": 5.0, "y1": 9.8, "glow": 1.0, "sky": "#cfe4fa"}}
DAY_ROOM_L = {"lights": {"hemi": {"sky": "#eef0f4", "ground": "#8a7a6a", "intensity": 1.6}, "key": {"color": "#fff2dc", "intensity": 2.6, "from": [-0.6, 0.6, 0.6], "shadow": True}}, "post": ROOM_L["post"]}
EVE_ROOM = {**CLASS_ROOM, "wall": "#efe4cc", "wallDark": "#dccfb4", "mortar": "#d4c6aa", "tile": "#9cc4b0", "tileDark": "#86b09c", "window": {**CLASS_ROOM["window"], "sky": "#f2b48a", "glow": 0.8}}
EVE_L = {"lights": {"hemi": {"sky": "#f2dcc8", "ground": "#8a6a58", "intensity": 1.45}, "key": {"color": "#ffd2a8", "intensity": 2.4, "from": [-0.6, 0.5, 0.6], "shadow": True}}, "post": ROOM_L["post"]}
SH = {"focus": [0, 0, -8], "extent": 44}
SCENES.update({
    "night":  dict(set="japanStreet", setParams={"night": True}, look="DAY_SUN", lookOverrides=NIGHT, shadow=SH),
    "dark":   dict(set="japanStreet", setParams={"night": True, "lit": 0.35}, look="DAY_SUN", lookOverrides=NEWMOON, shadow=SH),
    "dawn":   dict(set="japanStreet", look="DAY_SUN", lookOverrides=DAWN, shadow=SH),
    "room":   dict(set="kitchen", setParams=ROOM, look="INTERIOR_NEUTRAL", lookOverrides=ROOM_L, shadow={"focus": [-4, 3, -4], "extent": 26}),
    "class":  dict(set="kitchen", setParams=CLASS_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=DAY_ROOM_L, shadow={"focus": [0, 3, -4], "extent": 26}),
    "home":   dict(set="kitchen", setParams=EVE_ROOM, look="INTERIOR_NEUTRAL", lookOverrides=EVE_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
})
def close(x, z, side=1.6, dist=8.8, h=4.9, ty=4.25, y=0, **kw): return cam([x, ty + y, z], [x + side, h + y, z + dist], **kw)
def med(x, z, side=3.0, dist=12.0, h=4.5, ty=4.0, y=0, **kw): return cam([x, ty + y, z], [x + side, h + y, z + dist], **kw)
def WD(i): return {"W": i}
def UF(x): return {"U": x}
def F(n): return -1000 - n
def LIFT(*keys): return [{"f": k[0], "y": round(k[1], 3), **({"ease": k[2]} if len(k) > 2 else {})} for k in keys]

