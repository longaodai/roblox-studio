"""Test stills for the new japanStreet set: day wide, day two-shot, night storm."""
import json, sys
lh = json.load(open('projects/jp/liar-hair/final.json', encoding='utf-8'))
cast = {k: lh['shots']['cast'][k] for k in ('yuki', 'brock')}
day_sky = lh['shots']['shots'][1]['lookOverrides']
day = json.loads(json.dumps([s for s in lh['shots']['shots'] if s['set'] == 'fireStreet'][0]['lookOverrides']))
day['sky']['cloudCover'] = 0.3; day['post']['grade']['saturation'] = 1.12
crowd = lambda area, n, seed, walk=0.5, mood="calm": {"palette": "water", "count": n, "area": area, "facing": 0, "cheer": 0, "seed": seed, "mood": mood, "walk": walk, "walkDir": 0, "bothWays": True,
    "hairs": ["#17120f", "#2a1c14", "#3a2618", "#1c1a1e"], "shirts": ["#f2f0ea", "#2c3a6a", "#e8a0b0", "#f6d24a", "#7ab8e8", "#8ad0a0"], "legs": ["#2a2a34", "#3a4a6a", "#6a5a4a"]}
night = {"sky": {"top": "#0a1330", "horizon": "#2a3a62", "gradientHeight": 0.5, "haze": "#3a4a70", "hazeHeight": 0.08, "cloudLight": "#5a6a90", "cloudDark": "#1a2240", "cloudCover": 0.7, "cloudScale": 1.2, "cloudSeed": 3},
         "fog": {"color": "#2a3656", "density": 0.012},
         "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.45, "radius": 0.7, "threshold": 0.85}, "ao": {"radius": 1.2, "intensity": 1}, "grade": {"saturation": 1.1, "contrast": 1.02, "lift": [0, 0, 0.01], "gain": [0.96, 1.0, 1.06], "gamma": 1, "vignette": 0}},
         "lights": {"hemi": {"sky": "#6a7ab0", "ground": "#2a2a3a", "intensity": 1.4}, "key": {"color": "#d8e4ff", "intensity": 2.0, "from": [0.4, 0.7, 0.7], "shadow": True}}}
def shot(i, set_params, look, lo, actors, cam, crowds=(), vfx=()):
    return {"id": f"t{i}", "frames": 2, "set": "japanStreet", "setParams": set_params, "look": look, "lookOverrides": lo, "actors": actors,
            "camera": {"fov": 52.6, "keys": [{"f": 0, "pos": cam[0], "target": cam[1]}]}, "shadow": {"focus": [0, 0, -10], "extent": 50}, "crowds": list(crowds), "vfx": list(vfx)}
A = lambda c, x, z, yaw, face: {"character": c, "pos": [x, z], "yaw": yaw, "faces": [{"f": 0, "v": face}]}
shots = [
  shot(0, {}, "DAY_SUN", day, [A("yuki", 0.5, -4, 0, "neutralTalk")], ([2, 9, 14], [0, 3, -40]), [crowd([-4, -70, 4, -14], 14, 1)]),
  shot(1, {}, "DAY_SUN", day, [A("yuki", -1.6, -6, 20, "neutralTalk"), A("brock", 1.8, -6.5, -20, "smug")], ([0, 4.4, 6], [0, 4.1, -6]), [crowd([-4, -60, 4, -16], 10, 2)]),
  shot(2, {"night": True}, "DAY_SUN", night, [A("yuki", 0, -5, 0, "worried")], ([1.5, 4.6, 7], [0, 4.2, -8]), [],
       [{"type": "rain", "count": 2600, "box": [34, 18, 12], "centre": [0, 9, -14], "length": 1.2, "opacity": 0.42}]),
  shot(3, {"night": True}, "DAY_SUN", night, [], ([-3, 3, 6], [2, 3, -40]), [], [{"type": "rain", "count": 2600, "box": [34, 18, 12], "centre": [0, 9, -14], "length": 1.2, "opacity": 0.42}]),
]
out = {"shots": {"fps": 30, "width": 720, "height": 1280, "shots": shots, "cast": cast}, "captions": [], "audio": None}
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False)
