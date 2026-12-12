"""Cast for laugh-float (video #5): the recurring cast from data/library plus this episode's new characters.
usage: python projects/jp/laugh-float/make_cast.py   (writes projects/jp/laugh-float/cast.json)"""
import json, copy, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
lib = lambda f, k: json.load(open(os.path.join(ROOT, "data", "library", "characters", f), encoding="utf-8"))[k]

cast = {
    "yuki": lib("silver_hoodie_boy.json", "yuki"),
    "brock": lib("rival.json", "rival"),
    "pip": lib("sister.json", "sister"),
    "mom": lib("mom.json", "mom"),
    "grandma": lib("grandma.json", "grandma"),
}
# new this episode -------------------------------------------------------------
# ミコト: the shrine's daughter, a classmate. Miko colours: white kimono top with red cuffs, red hakama, white tabi,
# long black hair. Nobody else wears red trousers, and white + red reads at night under lantern light.
cast["mikoto"] = {
    "skin": "#f2d2b6", "hair": {"style": "longSoft", "color": "#1c1418"},
    "face": {"eyeColor": "#5a2a2a", "lashes": True, "brows": "#2a1a1a"},
    "accessories": [{"type": "obi", "color": "#c8202a", "color2": "#f8f6f2"}],
    "outfit": {"torso": {"kind": "plain", "color": "#f8f6f2", "yoke": "#f8f6f2"},
               "sleeves": {"color": "#f8f6f2", "cuff": "#c8202a"},
               "legs": {"color": "#c8202a", "shoes": "#f6f4ee", "sole": "#8a6a48"}},
}
# 宮司さん: Mikoto's father, the priest. White robe, pale purple hakama, black eboshi cap, grey buzz cut.
cast["priest"] = {
    "skin": "#e2b493", "hair": {"style": "buzz", "color": "#5a5a5e"},
    "face": {"eyeColor": "#4a3a2a", "brows": "#3a3a3a"},
    "accessories": [{"type": "eboshi", "color": "#141416", "color2": "#f4f2ea"}, {"type": "obi", "color": "#8a6aa8", "color2": "#f4f2ea"}],
    "outfit": {"torso": {"kind": "plain", "color": "#f4f2ea"}, "sleeves": {"color": "#f4f2ea"},
               "legs": {"color": "#8a6aa8", "shoes": "#f4f2ea", "sole": "#6a5a4a"}},
}
# おまわりさん: navy uniform over a light-blue shirt, navy cap, gold badge
cast["police"] = {
    "skin": "#d8a882", "hair": {"style": "cap", "color": "#2a1c14", "accent": "#1e2c50"},
    "accessories": [{"type": "badge", "color": "#e2b13c", "color2": "#1e2c50"}],
    "outfit": {"torso": {"kind": "jacket", "color": "#1e2c50", "inner": "#a8c8e8", "trim": "#2a3a64"}, "sleeves": {"color": "#1e2c50"},
               "legs": {"color": "#1e2c50", "shoes": "#141418", "sole": "#141418"}},
}
# 消防士: dark navy turnout coat with yellow reflective trim, silver-white helmet
cast["firefighter"] = {
    "skin": "#c98f66", "hair": {"style": "rainHat", "color": "#dcdcd6"},
    "outfit": {"torso": {"kind": "coat", "color": "#2a3040", "trim": "#e8c832"}, "sleeves": {"color": "#2a3040", "stripe": "#e8c832"},
               "legs": {"color": "#2a3040", "shoes": "#141418", "sole": "#3a3a3a"}},
}
# the dancing raccoon dogs (tanuki) the lanterns turn into
cast["tanuki"] = {
    "skin": "#9a6a44", "hair": {"style": "bald", "color": "#6a4228"},
    "face": {"eyeColor": "#1a1210", "brows": "#2a1a10"},
    "accessories": [{"type": "roundEars", "color": "#6a4228", "color2": "#2a1a10"}, {"type": "obi", "color": "#f6d23a", "color2": "#c8202a"}],
    "outfit": {"torso": {"kind": "plain", "color": "#a87a50", "yoke": "#6a4228"}, "sleeves": {"color": "#6a4228"},
               "legs": {"color": "#4a3020", "shoes": "#2a1a10", "sole": "#2a1a10"}},
}
# the fox disguised as Grandma: same look, but no glasses, and fox ears and a tail give it away
g = copy.deepcopy(cast["grandma"])
g["accessories"] = [a for a in g.get("accessories", []) if a["type"] not in ("roundGlasses", "glasses", "counter")]
g["accessories"] += [{"type": "foxEars", "color": "#f6f4f0", "color2": "#d8283a"}, {"type": "foxTail", "color": "#f6f4f0", "color2": "#bfe8ff"}]
g["face"] = {**g.get("face", {}), "eyeColor": "#3aa8ff"}
cast["grandma_fox"] = g
# nobody wears the word-counter from video #4
for k, c in cast.items():
    c["accessories"] = [a for a in c.get("accessories", []) if a["type"] != "counter"]
    c.pop("_note", None)

json.dump(cast, open(os.path.join(ROOT, "projects", "laugh-float", "cast.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote cast.json:", ", ".join(cast))
