"""Casts for JP episodes 8-11 (paper-cranes, star-fall, square-bubbles, kite-commute). Recurring cast from data/library,
plus the new characters of each episode. usage: python projects/jp/_jp4_cast.py   (run from the studio folder)"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
lib = lambda f, k: json.load(open(os.path.join(ROOT, "data", "library", "characters", f), encoding="utf-8"))[k]
base = {"yuki": lib("silver_hoodie_boy.json", "yuki"), "brock": lib("rival.json", "rival"), "mom": lib("mom.json", "mom"), "grandma": lib("grandma.json", "grandma"), "mayor": lib("mayor.json", "mayor")}
NEW = {
 # シワじいさん: paper-shop keeper, folded paper hat, apron, round glasses, white moustache-beard
 "shiwa": {"skin": "#e2b48e", "hair": {"style": "bald", "color": "#d8d8d4"}, "face": {"eyeColor": "#3a2a1a", "brows": "#e8e8e4"},
           "accessories": [{"type": "eboshi", "color": "#f4f0e2"}, {"type": "roundGlasses", "color": "#5a3a24"}, {"type": "beard", "color": "#eeeeea"}],
           "outfit": {"torso": {"kind": "coat", "color": "#6a7a5a", "trim": "#f4f0e2"}, "sleeves": {"color": "#6a7a5a"}, "legs": {"color": "#3a3a34", "shoes": "#2a2420"}}},
 # キラ: star seller, navy coat with star print, twin buns with gold ribbons
 "kira": {"skin": "#f2d2b6", "hair": {"style": "twinTails", "color": "#3a2a5a", "accent": "#f6c83a"}, "face": {"eyeColor": "#d8a020", "lashes": True, "brows": "#2a1a3a"},
          "accessories": [{"type": "scarf", "color": "#f6c83a"}, {"type": "brooch", "color": "#fff0a0"}],
          "outfit": {"torso": {"kind": "coat", "color": "#22306a", "trim": "#f6c83a"}, "sleeves": {"color": "#22306a"}, "legs": {"color": "#1a1a34", "shoes": "#f6c83a", "sole": "#2a2220"}}},
 # アンコウの灯り屋: anglerfish lamp seller, a glowing lantern on a stalk over a dark head
 "angler": {"skin": "#5a6a7a", "hair": {"style": "bald", "color": "#2a3440"}, "face": {"eyeColor": "#e8e070", "brows": "#2a3440"},
            "accessories": [{"type": "lanternHead", "color": "#9af0ff", "color2": "#1a2a3a"}, {"type": "scarf", "color": "#e8a03a"}],
            "outfit": {"torso": {"kind": "coat", "color": "#2a3a4a", "trim": "#e8a03a"}, "sleeves": {"color": "#2a3a4a"}, "legs": {"color": "#1e2a34", "shoes": "#0e141a"}}},
 # フウじい: wind god, long white beard, green robe with a white sash, small cloud-white wings
 "fuu": {"skin": "#d8a880", "hair": {"style": "bunUp", "color": "#f2f2ee"}, "face": {"eyeColor": "#2a6a5a", "brows": "#f2f2ee"},
         "accessories": [{"type": "beard", "color": "#f4f4f0"}, {"type": "wings", "color": "#f4f6fa"}, {"type": "obi", "color": "#f4f0e2"}],
         "outfit": {"torso": {"kind": "coat", "color": "#3a8a6a", "trim": "#f4f0e2"}, "sleeves": {"color": "#3a8a6a"}, "legs": {"color": "#2a6a50", "shoes": "#f4f0e2"}}},
 # ハヤテさん: kite maker, red headband, ponytail, work apron over a striped shirt
 "hayate": {"skin": "#ecc6a4", "hair": {"style": "ponytail", "color": "#5a2a1a", "accent": "#e8483c"}, "face": {"eyeColor": "#5a3a1a", "lashes": True, "brows": "#4a2014"},
            "accessories": [{"type": "headband", "color": "#e8483c"}, {"type": "wristband", "color": "#f6c83a"}],
            "outfit": {"torso": {"kind": "stripes", "color": "#f4efe2", "color2": "#3a6ab8"}, "sleeves": {"color": "#f4efe2"}, "legs": {"color": "#6a4a2a", "shoes": "#2a2420"}}},
 # 郵便屋さん (kite postman): an extra
 "postman": {"skin": "#d4a07a", "hair": {"style": "cap", "color": "#2a2a2e"}, "face": {"eyeColor": "#3a2a1a", "brows": "#2a2018"},
             "accessories": [{"type": "backpack", "color": "#c8302a"}],
             "outfit": {"torso": {"kind": "jacket", "color": "#2a5aa8", "inner": "#f4f2ee", "trim": "#f6c83a"}, "sleeves": {"color": "#2a5aa8"}, "legs": {"color": "#2a2a34", "shoes": "#1a1a1e"}}},
}
EPS = {"paper-cranes": ["yuki", "brock", "grandma", "shiwa", "mom"], "star-fall": ["yuki", "mom", "grandma", "kira", "mayor"],
       "square-bubbles": ["yuki", "brock", "angler", "mom"], "kite-commute": ["yuki", "brock", "fuu", "hayate", "postman", "grandma"]}
for ep, keys in EPS.items():
    cast = {k: json.loads(json.dumps(base.get(k) or NEW[k])) for k in keys}
    for c in cast.values():
        c["accessories"] = [a for a in c.get("accessories", []) if a["type"] != "counter"]; c.pop("_note", None); c.pop("_meta", None)
    d = os.path.join(ROOT, "projects", "jp", ep)
    json.dump(cast, open(os.path.join(d, "cast.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"program": "sheet.cast", "props": {"cast": cast}}, open(os.path.join(d, "sheet_main.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(ep, ", ".join(cast))
