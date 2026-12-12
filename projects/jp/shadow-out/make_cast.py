"""Cast for shadow-out (video #6): recurring cast + priest/police from laugh-float + every character's shadow double.
A shadow is its owner's silhouette: same hair style and accessories, everything in near-black blue, pale eyes.
usage: python projects/jp/shadow-out/make_cast.py"""
import json, copy, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
lib = lambda f, k: json.load(open(os.path.join(ROOT, "data", "library", "characters", f), encoding="utf-8"))[k]
lf = json.load(open(os.path.join(ROOT, "projects", "laugh-float", "cast.json"), encoding="utf-8"))
cast = {"yuki": lib("silver_hoodie_boy.json", "yuki"), "brock": lib("rival.json", "rival"), "pip": lib("sister.json", "sister"),
        "mom": lib("mom.json", "mom"), "grandma": lib("grandma.json", "grandma"), "priest": lf["priest"], "police": lf["police"]}
for c in cast.values():
    c["accessories"] = [a for a in c.get("accessories", []) if a["type"] != "counter"]
    c.pop("_note", None)

INK, INK2 = "#1e1b36", "#2c2850"
def shadow(src, eye="#d8e0ff"):
    s = copy.deepcopy(src)
    s["skin"] = INK
    s["hair"] = {**s["hair"], "color": INK2, **({"accent": INK} if "accent" in s["hair"] else {})}
    s["face"] = {"eyeColor": eye, "brows": "#3a3460"}
    s["accessories"] = [{**a, "color": INK2, **({"color2": INK} if "color2" in a else {})} for a in s.get("accessories", []) if a["type"] not in ("glasses", "roundGlasses")]
    o = s["outfit"]; t = o["torso"]
    for k in list(t):
        if k not in ("kind",) and isinstance(t[k], str) and t[k].startswith("#"): t[k] = INK
    if "print" in t: t.pop("print"); t.pop("printColor", None)
    if "number" in t: t.pop("number")
    if "sleeves" in o: o["sleeves"] = {k: (INK if isinstance(v, str) else v) for k, v in o["sleeves"].items()}
    o["legs"] = {k: (INK if isinstance(v, str) else v) for k, v in o["legs"].items()}
    return s
for k in ("yuki", "brock", "pip", "mom", "police"):
    cast["sh_" + k] = shadow(cast[k], eye="#ffd86a" if k == "yuki" else "#d8e0ff")
cast["sh_town"] = shadow(cast["police"]); cast["sh_town"]["hair"] = {"style": "messy", "color": INK2}

json.dump(cast, open(os.path.join(ROOT, "projects", "shadow-out", "cast.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"program": "sheet.cast", "props": {"cast": {k: cast[k] for k in ("yuki", "sh_yuki", "brock", "sh_brock", "sh_mom")}}},
          open(os.path.join(ROOT, "projects", "shadow-out", "sheet_main.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("wrote cast.json:", ", ".join(cast))
