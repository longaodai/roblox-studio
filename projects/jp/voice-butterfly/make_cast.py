"""Cast for voice-butterfly (video #7): recurring cast + the mayor from word-budget + new: Aya, the class president.
The Thread Princess is the `spider` effect, not a cast member. usage: python projects/jp/voice-butterfly/make_cast.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
lib = lambda f, k: json.load(open(os.path.join(ROOT, "data", "library", "characters", f), encoding="utf-8"))[k]
wb = json.load(open(os.path.join(ROOT, "projects", "word-budget", "cast.json"), encoding="utf-8"))
cast = {"yuki": lib("silver_hoodie_boy.json", "yuki"), "brock": lib("rival.json", "rival"), "pip": lib("sister.json", "sister"),
        "mom": lib("mom.json", "mom"), "grandma": lib("grandma.json", "grandma"), "mayor": wb["mayor"]}
# アヤ: class president. Navy blazer over a white shirt with a red tie stripe, round glasses, ponytail with a red ribbon
cast["aya"] = {"skin": "#f0cfb0", "hair": {"style": "ponytail", "color": "#2a1c14", "accent": "#c8202a"},
               "face": {"eyeColor": "#4a2a1a", "lashes": True, "brows": "#2a1a10"},
               "accessories": [{"type": "roundGlasses", "color": "#2a2a30"}, {"type": "wristband", "color": "#c8202a"}],
               "outfit": {"torso": {"kind": "jacket", "color": "#2c3a6a", "inner": "#f4f2ee", "trim": "#c8202a"},
                          "sleeves": {"color": "#2c3a6a"}, "legs": {"color": "#5a5a6a", "shoes": "#5a3a24", "sole": "#2a2220"}}}
for c in cast.values():
    c["accessories"] = [a for a in c.get("accessories", []) if a["type"] != "counter"]
    c.pop("_note", None)
json.dump(cast, open(os.path.join(ROOT, "projects", "voice-butterfly", "cast.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"program": "sheet.cast", "props": {"cast": {k: cast[k] for k in ("yuki", "aya", "brock", "mayor", "grandma")}}}, open(os.path.join(ROOT, "projects", "voice-butterfly", "sheet_main.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wrote cast.json:", ", ".join(cast))
