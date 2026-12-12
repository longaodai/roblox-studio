"""Writes story.json for 'Steam Shows Your Mood' (Japanese narration).
usage: python projects/jp/steam-mood/make_story.py   (run from the studio folder)
Cues are found by script line and phrase: P(12, "頭が") = the first phrase of line 12 starting with 頭が.
words.json holds Japanese caption phrases (scripts/ja_chunks.py), each with its script line."""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(W[i]["t"] * 30)
shots = []

def P(line, prefix, nth=1):
    """index of the nth phrase in script line `line` (1-based) that starts with `prefix`"""
    hits = [i for i, w in enumerate(W) if w["line"] == line - 1 and w["w"].startswith(prefix)]
    if len(hits) < nth: raise SystemExit(f"no phrase starting {prefix!r} (#{nth}) in line {line}: {[w['w'] for w in W if w['line'] == line - 1]}")
    return hits[nth - 1]
def LAST(line): return max(i for i, w in enumerate(W) if w["line"] == line - 1)

# ---------------------------------------------------------------- looks
BLUE_SKY = {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.36, "cloudScale": 1.3, "cloudSeed": 5}
DAY = {"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.0026}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.2, "intensity": 1.0}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}},
       "lights": {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.95}, "key": {"color": "#fff0d8", "intensity": 3.2, "from": [0.55, 0.62, 0.6], "shadow": True}}}
DUSK = {"sky": {"top": "#7f5f96", "horizon": "#e8a0a0", "gradientHeight": 0.55, "haze": "#eab0a8", "hazeHeight": 0.06, "cloudLight": "#f6c8c0", "cloudDark": "#8f6488", "cloudCover": 0.5, "cloudScale": 1.2, "cloudSeed": 4},
        "lights": {"hemi": {"sky": "#c79ab4", "ground": "#4a2a30", "intensity": 1.0}, "key": {"color": "#ffc4a4", "intensity": 2.2, "from": [0.4, 0.5, 0.8], "shadow": True}}}
NIGHT_POST = {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.36, "radius": 0.8, "threshold": 0.92}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.03, 0.98, 0.94], "gamma": 1, "vignette": 0}}
NIGHT_L = {"post": NIGHT_POST, "lights": {"hemi": {"sky": "#9a7a80", "ground": "#3a2620", "intensity": 1.5}, "key": {"color": "#ffe4d4", "intensity": 2.8, "from": [0.35, 0.6, 0.8], "shadow": True}}}
def FOGGY(d): return {**NIGHT_L, "fog": {"color": "#d9d6d2", "density": d}, "post": {**NIGHT_POST, "bloom": {"strength": 0.25, "radius": 0.8, "threshold": 0.95}}}
KITCH_L = {"lights": {"hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.55}, "key": {"color": "#ffe6c0", "intensity": 2.5, "from": [0.5, 0.6, 0.7], "shadow": True}}}
LATE = {"sky": BLUE_SKY, "lights": {"hemi": {"sky": "#e8cdb8", "ground": "#8a6a58", "intensity": 0.8}, "key": {"color": "#ffe2c0", "intensity": 2.4, "from": [0.5, 0.42, 0.7], "shadow": True}},
        "post": {"toneMapping": "none", "exposure": 0.85, "bloom": {"strength": 0.25, "radius": 0.6, "threshold": 0.95}, "ao": {"radius": 1.2, "intensity": 1.0}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.03, 0.99, 0.94], "gamma": 1, "vignette": 0}}}

SCENES = {
    "town":    dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plaza":   dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=DAY, shadow={"focus": [0, 0, -6], "extent": 32}),
    "kitchen": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "dusk":    dict(set="fireStreet", setParams={"houses": {"lit": 0.5}}, look="DUSK_MAGENTA", lookOverrides=DUSK, shadow={"focus": [0, 0, -8], "extent": 44}),
    "fair":    dict(set="tabletPlaza", look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -8], "extent": 34}),
    "fogL":    dict(set="tabletPlaza", look="NIGHT_EMBER", lookOverrides=FOGGY(0.012), shadow={"focus": [0, 0, -8], "extent": 34}),
    "fogH":    dict(set="tabletPlaza", look="NIGHT_EMBER", lookOverrides=FOGGY(0.026), shadow={"focus": [0, 0, -8], "extent": 34}),
    "gate":    dict(set="fireCourtyard", look="NIGHT_EMBER", lookOverrides=FOGGY(0.016), shadow={"focus": [0, 0, -8], "extent": 50}),
    "street":  dict(set="fireStreet", setParams={"houses": {"lit": 0.8}}, look="NIGHT_EMBER", lookOverrides=FOGGY(0.03), shadow={"focus": [0, 0, -8], "extent": 44}),
    "late":    dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=LATE, shadow={"focus": [0, 0, -6], "extent": 32}),
    "aerial":  dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={**DAY, "fog": {"color": "#cfdcf2", "density": 0.0005}}, shadow={"focus": [0, 0, -600], "extent": 700}),
}

# ---------------------------------------------------------------- helpers (from the reference generator)
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {"character": ch, "pos": [x, z], **({} if yaw is None else {"yaw": yaw}), "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]}
    if clips: a["clips"] = [({"clip": c, "word": w} if isinstance(w, int) and w >= 0 else {"clip": c, "at": -w - 1000}) for c, w in clips]
    a.update(kw); return a
TALKERS = {"neutralTalk", "bigHappy", "smug", "angryTalk", "dotSmile", "worried", "deadpan", "happyArcs", "angryFrown", "nervous", "laugh", "eyesClosedTalk"}
PAIR = {"neutralTalk": "eyesClosedTalk", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank", "smug": "happyArcs",
        "dotSmile": "happyArcs", "happyArcs": "dotSmile", "angryFrown": "angryTalk", "angryTalk": "angryFrown", "hollowShock": "blank", "scream": "hollowShock", "grittedAngry": "angryTalk", "disgust": "deadpan"}
HELD = lambda clip: (clip, -990)
WALK = lambda: ("walk", -1000)
RUN = lambda: ("runLeaning", -1000)

def cam(target, frm, push=0.2, whip=None, out=None, shake=None, fov=47, rise=0, pan=None, to=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.05) if near else push * 1.3) for i in range(3)]; p1[1] += rise
    if not to: p1[0] += 0.9 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    t1 = pan if pan else t
    if out: keys += [{"u": 0.9, "pos": p1, "target": t1, "ease": "linear"}, {"u": 1.07, "pos": p1, "target": [t1[0] + out, t1[1], t1[2]], "ease": "easeInQuart"}]
    else: keys += [{"u": 1, "pos": p1, "target": t1, "ease": "linear"}]
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    return c
def med(x, z, side=3.0, dist=12.0, h=4.5, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.6, dist=8.0, h=4.8, ty=4.7, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=7, dist=30, h=8, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def track(target, frm, delta, push=0.0, shake=None):
    t1 = [target[i] + delta[i] for i in range(3)]; p1 = [frm[i] + delta[i] + (t1[i] - frm[i] - delta[i]) * push for i in range(3)]
    c = {"fov": 47, "keys": [{"u": 0, "pos": list(frm), "target": list(target)}, {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
    if shake: c["shake"] = shake
    return c
IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]
TREMBLE = lambda f=0, n=25: [{"f0": f, "f1": f + n, "ampDeg": [0.25, 0.35], "mode": "random"}]
def rel(word, cue): return fr(word) - fr(cue)

# ---------------------------------------------------------------- effects
RED, WHITE, YEL = "#e5483c", "#f2efe9", "#f6d24a"
def HS(x, z, color, kind="small", follow=None, **kw):
    """steam rising from one head"""
    base = {"small": dict(count=12, spread=0.7, rise=3.2, size=1.5, opacity=0.75), "big": dict(count=22, spread=1.4, rise=6, size=2.8, opacity=0.78),
            "huge": dict(count=30, spread=2.8, rise=10, size=4.6, opacity=0.8)}[kind]
    v = {"type": "steam", "pos": [x, 5.3, z], "color": color, **base, **kw}
    if follow is not None: v.update(follow=follow, lag=4)
    return v
def FOGWALL(z=-6, n=8, op=0.55, y=3, spread=26):
    """banks of white steam filling the square"""
    return [{"type": "steam", "pos": [-18 + k * (36 / max(1, n - 1)), y, z - (k % 3) * 6], "count": 14, "spread": spread / 3, "rise": 5, "size": 9, "color": WHITE, "opacity": op * 0.75} for k in range(n)]
SMOKE = "#2e2624"
def flames(spots, size=2.6, light=0):
    sz = min(size, 3.0)
    return [{"type": "flame", "pos": list(s), "size": sz, "light": light} for s in spots] + \
           [{"type": "steam", "pos": [s[0], s[1] + sz * 1.6, s[2]], "count": 6, "spread": 2, "rise": 12, "size": 5, "color": SMOKE, "opacity": 0.4} for s in list(spots)[:3]]
EMBERS = lambda c=(0, 10, -12), n=260, size=0.16: {"type": "embers", "count": n, "box": [50, 24, 50], "centre": list(c), "size": size}
def props(*items): return {"type": "props", "items": [dict(i) for i in items]}
def crowd(area, n, pal="fire", facing=0, cheer=0.0, seed=1, **kw): return {"palette": pal, "count": n, "area": list(area), "facing": facing, "cheer": cheer, "seed": seed, **kw}
def TOWN(seed=1, mood="calm", walk=0.4, z0=-70, z1=-14):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True)
    return [crowd([-8, z0, 12, z1], 30, "water", 0, 0, seed, **w), crowd([-8, z0, 12, z1], 22, "fire", 0, 0, seed + 7, **w), crowd([-8, z0 - 70, 14, z0 - 4], 22, "water", 0, 0, seed + 3, **w)]
def FAIR(seed=1, mood="cheer", cheer=0.3, walk=0.2, run=False, near=-9):
    """the fair crowd in the square, two depths, a lane in the middle"""
    w = dict(mood=mood, walk=walk, walkDir=90, bothWays=True, run=run)
    return [crowd([-20, -26, -4, near], 28, "fire", 20, cheer, seed, **w), crowd([4, -26, 20, near], 28, "water", -20, cheer, seed + 3, **w), crowd([-20, -46, 20, -27], 34, "fire", 0, cheer, seed + 5, **w)]

def LANTERNS(x0=-20, x1=20, z0=-28, z1=-2, rows=4, per=9, y=8.2):
    """strings of paper lanterns over the square"""
    it, cols = [], ["#ff9a3c", "#ffcf5a", "#ff6a4a", "#ffd88a"]
    for r in range(rows):
        z = z0 + (z1 - z0) * r / max(1, rows - 1)
        it.append(dict(shape="box", pos=[(x0 + x1) / 2, y + 0.9, z], size=[x1 - x0, 0.05, 0.05], color="#3a2a22"))
        for k in range(per):
            x = x0 + (x1 - x0) * (k + 0.5) / per
            it.append(dict(shape="cyl", pos=[x, y + 0.2 * math.sin(k * 1.7 + r), z], size=[0.45, 0.8], color=cols[(k + r) % 4], glow=1.4))
    return it
HAY = [dict(shape="box", pos=[-4.5 + k * 1.9, 0.45, -11 - (k % 2) * 1.2], size=[1.8, 0.9, 1.2], color="#d6b04a" if k % 2 else "#c89a3a", rotY=(k * 23) % 40) for k in range(6)]
BOWL_UP = [dict(shape="cyl", pos=[-6.5, 1.2, -9], size=[0.18, 2.4], color="#3a3440"), dict(shape="cyl", pos=[-6.5, 2.6, -9], size=[1.1, 0.6, 0.7], color="#4a4458")]
BOWL_DOWN = [dict(shape="cyl", pos=[-5.6, 0.25, -9.3], size=[0.18, 2.4], color="#3a3440", rotZ=80), dict(shape="cyl", pos=[-4.3, 0.6, -9.6], size=[1.1, 0.6, 0.7], color="#4a4458", rotZ=70)]
STALLS = [dict(shape="box", pos=[-13, 1.3, -14], size=[4.2, 2.6, 2.2], color="#7a5a3c", rotY=20), dict(shape="box", pos=[-13, 7.2, -14.2], size=[5.2, 0.35, 3.4], color="#c8382c", rotX=14, rotY=20),
          dict(shape="box", pos=[13, 1.3, -15], size=[4.2, 2.6, 2.2], color="#7a5a3c", rotY=-20), dict(shape="box", pos=[13, 7.2, -15.2], size=[5.2, 0.35, 3.4], color="#2f8f83", rotX=14, rotY=-20),
          dict(shape="cyl", pos=[-12, 3.6, -15], size=[0.2, 7.2], color="#5a4030"), dict(shape="cyl", pos=[12, 3.6, -16], size=[0.2, 7.2], color="#5a4030")]
BELL = [dict(shape="box", pos=[7, 4.5, -12], size=[0.4, 9, 0.4], color="#5a4030"), dict(shape="box", pos=[10, 4.5, -12], size=[0.4, 9, 0.4], color="#5a4030"), dict(shape="box", pos=[8.5, 9, -12], size=[3.8, 0.5, 0.6], color="#5a4030"),
        dict(shape="cyl", pos=[8.5, 7.6, -12], size=[1.0, 1.8, 0.6], color="#c8962e", glow=0.15)]
GATE_POSTS = [dict(shape="box", pos=[-4, 4, 4], size=[1.2, 8, 1.2], color="#5a2a24"), dict(shape="box", pos=[4, 4, 4], size=[1.2, 8, 1.2], color="#5a2a24"), dict(shape="box", pos=[0, 8.4, 4], size=[9.4, 1.0, 1.2], color="#5a2a24")]
FRIDGE = [dict(shape="box", pos=[-9.5, 3.1, -8.5], size=[3, 6.2, 2.4], color="#eef0f2"), dict(shape="box", pos=[-9.5, 4.4, -7.25], size=[2.8, 0.06, 0.1], color="#b8bcc4"), dict(shape="box", pos=[-8.4, 3.2, -7.2], size=[0.15, 1.4, 0.15], color="#9aa0a8")]
def TABLE(x, z, sandwich=False, cake=False):
    it = [dict(shape="box", pos=[x, 2.75, z], size=[6, 0.3, 3], color="#a87a48")] + [dict(shape="box", pos=[x + sx, 1.3, z + sz], size=[0.35, 2.6, 0.35], color="#7a5632") for sx in (-2.7, 2.7) for sz in (-1.2, 1.2)]
    if sandwich: it += [dict(shape="box", pos=[x + 0.6, 3.05, z + 0.4], size=[1.3, 0.12, 1.0], color="#e8c88a"), dict(shape="box", pos=[x + 0.6, 3.17, z + 0.4], size=[1.25, 0.1, 0.95], color="#6aa64a"), dict(shape="box", pos=[x + 0.6, 3.28, z + 0.4], size=[1.3, 0.12, 1.0], color="#e8c88a")]
    if cake: it += [dict(shape="cyl", pos=[x, 3.4, z], size=[1.1, 1.0], color="#f2e2ea"), dict(shape="cyl", pos=[x, 3.95, z], size=[1.0, 0.1], color="#e86a8a")] + \
                   [dict(shape="cyl", pos=[x - 0.5 + k * 0.5, 4.3, z], size=[0.06, 0.6], color="#5aa0e8") for k in range(3)] + [dict(shape="cyl", pos=[x - 0.5 + k * 0.5, 4.7, z], size=[0.07, 0.15], color="#ffd060", glow=1.6) for k in range(3)]
    return it
KITCHEN_DRESS = FRIDGE + [dict(shape="box", pos=[3, 1.6, -9.8], size=[3.4, 3.2, 2], color="#3a3a40"), dict(shape="cyl", pos=[2.4, 3.55, -9.8], size=[0.6, 0.7], color="#b0b4ba"),
                          dict(shape="box", pos=[8.5, 4.6, -10.6], size=[4.2, 0.2, 0.9], color="#6a4a30"), dict(shape="cyl", pos=[7.4, 5.1, -10.6], size=[0.4, 0.8], color="#4a7a9a"),
                          dict(shape="box", pos=[-2, 0.03, -4], size=[11, 0.06, 7], color="#9a3a34"), dict(shape="cyl", pos=[-2, 9.1, -5], size=[0.35, 0.7, 1.0], color="#e8b83a", glow=0.5)]
STREET_DRESS = [dict(shape="box", pos=[-7.8, 0.7, -9], size=[1.4, 1.4, 1.4], color="#8a6a48", rotY=20), dict(shape="cyl", pos=[9, 0.9, -15], size=[0.75, 1.8, 0.65], color="#6a4a30"),
                dict(shape="cyl", pos=[-8.4, 0.9, -3], size=[0.75, 1.8, 0.65], color="#6a4a30"), dict(shape="box", pos=[-6.6, 1.3, -24], size=[4.2, 2.6, 2.2], color="#7a5a3c", rotY=8),
                dict(shape="box", pos=[-6.6, 7.3, -24.2], size=[5.2, 0.35, 3.4], color="#c8382c", rotX=14, rotY=8)]
FAIR_DRESS = LANTERNS() + STALLS + HAY
DRESS = {"town": STREET_DRESS, "street": STREET_DRESS, "kitchen": KITCHEN_DRESS, "fair": FAIR_DRESS, "fogL": FAIR_DRESS, "fogH": FAIR_DRESS, "plaza": STALLS, "late": STALLS}

# ---------------------------------------------------------------- shot
def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sound=None, sfx=(), **over):
    dress = over.pop("dress", True)
    vfx = list(vfx) + ([props(*DRESS[scene])] if scene in DRESS and dress else [])
    for i, a in enumerate(actors):
        if a.get("talk") is False: del a["talk"]
        elif "talk" not in a and i == 0 and a["character"] == "hero" and a["faces"][0]["v"] in TALKERS: a["talk"] = True   # the narrator mouths the words
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    if vfx: s["vfx"] = list(vfx)
    if crowds: s["crowds"] = list(crowds)
    if sound: s["sound"] = sound
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(s.get(k), dict): s[k] = {**s[k], **v}
        else: s[k] = v
    out, layers = list(sfx), {}
    def layer(kind, gain): layers[kind] = max(layers.get(kind, -99), gain)
    for v in vfx:
        if v["type"] == "flame": layer("fire", 0 if sum(1 for q in vfx if q["type"] == "flame") >= 3 else -5)
        elif v["type"] == "steam" and v.get("color") in (WHITE,) and v.get("size", 0) >= 7: layer("hiss", -6)
    out += [{"type": k, "at": 0, "dur": "shot", "gain": g} for k, g in layers.items()]
    out = [x for x in out if os.path.exists(os.path.join(HERE, "..", "..", "..", "sfx", x["type"] + ".wav"))]
    if out: s["sfx"] = out
    shots.append(s)
POPS = ["pop_soft_in", "pop_b", "pop_c", "pop_soft", "bell_pop"]; WH = ["whoosh_quick", "whoosh_air", "whoosh_short"]
_p, _w = [0], [0]
def pop(at=0, **kw): _p[0] += 1; return {"type": POPS[_p[0] % len(POPS)], "at": at, **kw}
def whoosh(at=0, **kw): _w[0] += 1; return {"type": WH[_w[0] % len(WH)], "at": at, **kw}

# ================================================================ 1. the world (lines 1-4)
c = P(1, "この")
S("world", c, "aerial", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 190, 60], "target": [0, 0, -260]}, {"u": 1, "pos": [0, 160, 20], "target": [0, 0, -260], "ease": "linear"}]},
  vfx=[HS(x, z, col, "huge", pos=[x, 8, z]) for x, z, col in ((-60, -150, RED), (40, -220, YEL), (-20, -300, WHITE), (70, -120, YEL), (-90, -260, RED))], sound="whoosh", dress=False)
c = P(1, "気持ち")
S("feel", c, "town", [A("dad", 0, -6, 15, "neutralTalk", talk=False)], med(0, -6, push=0.22, whip=8), vfx=[HS(0, -6, YEL, follow=0)], crowds=TOWN(1), sfx=[whoosh()])
c = P(1, "湯気に")
S("rise", c, "town", [A("dad", 0, -6, 15, "happyArcs", look=[0, -0.05], talk=False)], close(0, -6, ty=5.4, h=5.0, dist=9.5, push=0.05), vfx=[HS(0, -6, YEL)], crowds=TOWN(1))
c = P(2, "怒ると")
S("angry", c, "town", [A("brock", -1, -6, 20, "angryTalk", faces=[(c + 1, "grittedAngry")], clips=[("handUpQuick", c + 1)], talk=False)], med(-1, -6, push=0.22, whip=-8), vfx=[HS(-1, -6, RED, "big")], crowds=TOWN(2), sfx=[pop(rel(c + 1, c))])
c = P(2, "怖いと")
S("scared", c, "town", [A("mayor", 1, -6, -15, "scream", faces=[(c + 1, "hollowShock")], clips=[("armsUp", c)], talk=False)], med(1, -6, side=-3, push=0.22, whip=8), vfx=[HS(1, -6, WHITE, "big")], crowds=TOWN(3), sfx=[pop(rel(c + 1, c))])
c = P(2, "うれしい")
S("happy", c, "town", [A("pip", 0, -6, 10, "bigHappy", faces=[(c + 1, "laugh")], clips=[("cheerLoop", c)], talk=False)], med(0, -6, push=0.22, whip=-8), vfx=[HS(0, -6, YEL, "big")], crowds=TOWN(4), sfx=[pop(rel(c + 1, c))])
c = P(2, "小さな")
S("sunrise", c, "town", [A("pip", 0, -6, 10, "happyArcs", look=[0, -0.05], talk=False)], cam([0, 7.2, -6], [0.6, 3.6, 0.5], push=0.1, rise=0.8), vfx=[HS(0, -6, YEL, "big", opacity=0.9)], crowds=TOWN(4))
c = P(3, "ルール")
S("rule", c, "plaza", [A("mayor", 0, -4, 0, "angryTalk", clips=[("pointUp", c + 1)], talk=[c, c + 1])], med(0, -4, push=0.22, whip=9), crowds=[crowd([-14, -16, 14, -9], 18, "water", 0, 0, 5)], sound="hit")
c = P(3, "人混み")
S("crowd", c, "plaza", [], wide(0, -10, side=6, dist=26, h=9, push=0.25), crowds=[crowd([-16, -20, 16, -2], 60, "fire", 0, 0.1, 6, walk=0.4, walkDir=90, bothWays=True), crowd([-16, -20, 16, -2], 40, "water", 0, 0.1, 9, walk=0.4, walkDir=90, bothWays=True)])
c = P(3, "パニック")
S("dont", c, "plaza", [A("mayor", 0, -4, 0, "angryTalk", faces=[(c + 1, "angryFrown")], clips=[HELD("pointUp")], talk=[c, c])], close(0, -4, push=0.25), sfx=[{"type": "click", "at": 0}])
c = P(4, "みんな")
S("all", c, "plaza", [], wide(0, -10, side=-6, dist=24, h=8, push=0.25),
  vfx=[HS(x, z, col) for x, z, col in ((-6, -8, RED), (-2, -10, WHITE), (3, -7, YEL), (7, -11, WHITE), (-9, -13, WHITE), (10, -9, RED), (0, -14, WHITE), (5, -15, YEL))],
  crowds=[crowd([-14, -18, 14, -4], 50, "fire", 0, 0, 11, mood="worried"), crowd([-14, -18, 14, -4], 40, "water", 0, 0, 12, mood="worried")])
c = P(4, "町ごと")
S("cloudtown", c, "aerial", [], {"fov": 47, "keys": [{"u": 0, "pos": [20, 150, 30], "target": [0, 0, -240]}, {"u": 1, "pos": [10, 200, 80], "target": [0, 0, -240], "ease": "easeOutQuad"}]},
  vfx=[HS(-60 + k * 30, -160 - (k % 3) * 50, WHITE, "huge", pos=[-60 + k * 30, 10, -160 - (k % 3) * 50], size=30, count=20, spread=30) for k in range(6)], sound="whoosh", dress=False)

# ================================================================ 2. the weird part (lines 5-8)
c = P(5, "でも")
S("weird", c, "plaza", [A("hero", 0, 0, 10, "smug", clips=[("shrugOut", c + 1)])], med(0, 0, whip=9, push=0.22), sfx=[whoosh()])
c = P(5, "湯気は")
S("eyes", c, "town", [A("brock", 0, -6, 10, "angryFrown", faces=[(P(5, "目に"), "disgust")], talk=False)], close(0, -6, ty=5.0, h=5.2, push=0.1), vfx=[HS(0, -6, RED, pos=[0, 5.0, -5.6], rise=2.5, spread=0.7)], crowds=TOWN(5))
c = P(5, "だから")
S("dad", c, "kitchen", [A("dad", 2, -4, -60, "grittedAngry", talk=False)], cam([1, 4.2, -5], [7, 4.6, 5], push=0.2), vfx=[HS(2, -4, RED, "big")], sfx=[whoosh()])
c = P(5, "冷蔵庫")
S("fridge", c, "kitchen", [A("dad", 0.5, -5.5, None, "grittedAngry", faces=[(P(5, "ぶつかる"), "hollowShock")], clips=[WALK()], to=[-7.4, -8.0], talk=False)],
  cam([-5, 4.2, -7], [3, 4.6, 4], push=0.15, shake=IMPACT(rel(P(5, "ぶつかる"), c) + 3)), vfx=[HS(0.5, -5.5, RED, "big", follow=0)], sfx=[{"type": "hit", "word": P(5, "ぶつかる")}])
c = P(6, "で")
S("me", c, "plaza", [A("hero", 0, 0, 10, "deadpan", faces=[(P(6, "ユキ"), "smug")], clips=[("handUpQuick", P(6, "ユキ"))])], med(0, 0, side=-3, push=0.22, whip=-8),
  crowds=[crowd([-14, -16, 14, -8], 16, "water", 0, 0, 13)], sound="hit", sfx=[{"type": "bell_pop", "word": P(6, "ユキ")}])   # Yuki introduces himself
c = P(6, "湯気が")
S("nosteam", c, "plaza", [A("hero", 0, 0, 10, "deadpan", look=[0, -0.05])], cam([0, 6.4, 0], [1.0, 5.4, 5.2], push=0.12))
c = P(7, "誕生日")
S("bday", c, "kitchen", [A("hero", -4, -5.5, 15, "deadpan"), A("dad", 1.5, -6, -30, "bigHappy", clips=[("cheerLoop", c)], talk=False), A("pip", -7.5, -6.5, 35, "laugh", talk=False)],
  cam([-3, 4.5, -5], [3.5, 5.0, 7], push=0.2), vfx=[props(*TABLE(-3.2, -2.6, cake=True)), HS(1.5, -6, YEL), HS(-7.5, -6.5, YEL)], sfx=[pop()])
c = P(7, "歯医者")
S("dentist", c, "kitchen", [A("hero", -3, -5, 20, "deadpan", look=[0, -0.04])], cam([-3, 4.6, -5], [0.5, 5.4, 2.5], push=0.12),
  vfx=[props(dict(shape="cyl", pos=[-3, 8.6, -4.2], size=[1.0, 0.4], color="#f6f2ea", glow=2.2, rotX=60), dict(shape="box", pos=[-3, 9.4, -5], size=[0.2, 2, 0.2], color="#8a8e96"))], sfx=[{"type": "click", "at": 0}])
c = P(7, "ピップ")
S("pip", c, "kitchen", [A("pip", -2.5, -5, 40, "smug", clips=[("reachForward", c + 1)], talk=False), A("hero", 2.5, -5.5, -30, "deadpan")],
  cam([0, 4.4, -4], [1.5, 5.2, 7.5], push=0.2), vfx=[props(*TABLE(0, -2.4, sandwich=True))])
c = P(7, "座った")
S("sat", c, "kitchen", [A("hero", 0, -5, 0, "deadpan", look=[0, 0.04])], close(0, -5, push=0.25), sfx=[{"type": "pop_c", "at": 0}])
c = P(8, "みんな")
S("kids", c, "plaza", [A("brock", -3, -1, 25, "laugh", clips=[("pointUp", c + 1)], talk=False), A("pip", 3.2, -2, -25, "laugh", talk=False)],
  med(0, -1.5, side=0.5, dist=13, push=0.22), crowds=[crowd([-12, -16, 12, -7], 18, "fire", 0, 0.5, 8, mood="cheer")])
c = P(8, "壊れて")
S("broken", c, "plaza", [A("hero", 0, 0, 10, "blank", faces=[(P(8, "思って"), "deadpan")])], close(0, 0, push=0.25))

# ================================================================ 3. Brock (lines 9-11)
c = P(9, "ブロック")
S("brock", c, "town", [A("brock", 0, -6, 10, "smug", clips=[("pointUp", P(9, "冷めた"))], talk=False)], med(0, -6, push=0.22, whip=9), vfx=[HS(0, -6, RED)], crowds=TOWN(6), sound="whoosh")
c = P(9, "冷めた")
S("kettle", c, "town", [A("hero", 0, -6, 10, "deadpan", talk=False)], close(0, -6, push=0.25), crowds=TOWN(6), sfx=[{"type": "bell_pop", "at": 0}])
c = P(9, "今じゃ")
S("everyone", c, "town", [A("pip", -4, -7, 30, "laugh", talk=False), A("brock", 0, -8, 0, "laugh", talk=False), A("mayor", 4, -7, -30, "smug", talk=False)],
  med(0, -7.5, side=1, dist=14, push=0.22), crowds=TOWN(7, mood="cheer"), vfx=[HS(0, -8, YEL), HS(-4, -7, YEL)])
c = P(10, "ブロック")
S("chimney", c, "town", [A("brock", 0, -6, 10, "grittedAngry", clips=[("armsUp", c + 1)], talk=False)], cam([0, 5.5, -6], [2, 2.4, 6], push=0.22), vfx=[HS(0, -6, RED, "huge")], crowds=TOWN(8), sfx=[pop()])
c = P(10, "一日中")
S("allday", c, "town", [A("brock", 2, -40, None, "angryTalk", clips=[WALK()], to=[2, -30], talk=False)], track([2, 4.9, -40], [5.2, 4.2, -27], [0, 0, 10]),
  vfx=[HS(2, -40, RED, "big", follow=0)], crowds=[crowd([-8, -80, -2.5, -4], 22, "water", 60, 0, 14, walk=0.5, walkDir=0, bothWays=True), crowd([6.5, -80, 13, -4], 22, "fire", -60, 0, 15, walk=0.5, walkDir=0, bothWays=True)])
c = P(10, "歩く")
S("legs", c, "town", [A("brock", 0, -6, 0, "grittedAngry", talk=False)], cam([0, 6, -6], [0.5, 1.2, 1], push=0.15), vfx=[HS(0, -6, RED, "huge")], crowds=TOWN(9))
c = P(11, "しかも")
S("captain", c, "plaza", [A("brock", 0, -2, 0, "bigHappy", clips=[("cheerLoop", c)], talk=False)], med(0, -2, push=0.22, whip=-8), vfx=[HS(0, -2, YEL)],
  crowds=[crowd([-14, -16, 14, -6], 30, "fire", 0, 0.8, 16, mood="cheer")], sound="whoosh")
c = P(11, "キャプテン")
S("captain2", c, "plaza", [A("brock", 0, -2, 0, "smug", clips=[HELD("pointUp")], talk=False)], close(0, -2, push=0.25), sfx=[{"type": "money", "at": 0, "gain": -4}])

# ================================================================ 4. Grandma (lines 12-13)
c = P(12, "おばあ")
S("grandma", c, "kitchen", [A("grandma", -3, -5, 25, "dotSmile", talk=False), A("hero", 2.5, -4, -45, "neutralTalk", talk=False)], cam([-1, 4.2, -5], [5, 4.8, 6], push=0.2), sfx=[{"type": "transition", "at": 0}])
c = P(12, "頭が")
S("saying", c, "kitchen", [A("grandma", -3, -5, 25, "dotSmile", talk=True)], close(-3, -5, push=0.25))
c = P(12, "道が")
S("saying2", c, "kitchen", [A("grandma", -3, -5, 25, "happyArcs", faces=[(c + 1, "dotSmile")], clips=[("pointUp", c)], talk=True)], cam([-3, 4.4, -5], [-0.5, 4.6, 4], push=0.15))
c = P(13, "学校")
S("school", c, "kitchen", [A("hero", 2.5, -4, -45, "deadpan", faces=[(P(13, "思って"), "blank")])], close(2.5, -4, push=0.25))

# ================================================================ 5. the fair (lines 14-17)
c = P(14, "そして")
S("dusk", c, "dusk", [A("hero", 0, -6, 10, "neutralTalk", talk=False)], wide(0, -10, side=6, dist=26, h=7, push=0.25, whip=10), crowds=TOWN(10, walk=0.6), sfx=[{"type": "transition", "at": 0}], sound="whoosh")
c = P(14, "ランタン")
S("lanterns", c, "fair", [], cam([0, 8, -14], [3, 3, 6], push=0.2, rise=1.5), crowds=FAIR(1), vfx=[EMBERS()], sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -6}, pop()])
c = P(15, "町じゅう")
S("square", c, "fair", [], wide(0, -14, side=8, dist=32, h=12, push=0.25), crowds=FAIR(2, cheer=0.4), vfx=[EMBERS()], sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -4}])
c = P(15, "ランタンは")
S("count", c, "fair", [], cam([0, 8.3, -10], [1.5, 5.5, 2], push=0.25), vfx=[EMBERS()], crowds=FAIR(3), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -8}])
c = P(15, "三百")
S("300", c, "fair", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 9, -6], "target": [0, 8, -16]}, {"u": 0.45, "pos": [6, 22, 26], "target": [0, 6, -14], "ease": "easeOutQuad"}, {"u": 1, "pos": [5.5, 23, 28], "target": [0, 6, -14], "ease": "linear"}]},
  crowds=FAIR(4), vfx=[EMBERS()], sfx=[whoosh()])
c = P(15, "出口は")
S("onegate", c, "gate", [], wide(0, -18, side=0, dist=34, h=7, ty=7, push=0.25), crowds=[crowd([-24, -14, -4, 2], 30, "fire", 0, 0.3, 17), crowd([4, -14, 24, 2], 30, "water", 0, 0.3, 18)], sound="hit")
c = P(16, "火の")
S("bowl", c, "fair", [A("hero", 2, -6, -10, "neutralTalk", talk=False)], cam([-5, 2.5, -9], [-1, 4, -1], push=0.15), vfx=[props(*BOWL_UP), *flames([(-6.5, 3.2, -9)], 1.6)], crowds=FAIR(5, near=-12))
c = P(16, "倒れて")
S("tip", c, "fair", [], cam([-5, 1.5, -9.5], [-1.5, 3, -3], push=0.12, shake=IMPACT(2)), vfx=[props(*BOWL_DOWN), *flames([(-4.3, 1.0, -9.6), (-3.2, 0.8, -9.4)], 1.8)], crowds=FAIR(5, near=-12), sound="hit", sfx=[{"type": "riser_fear", "at": 0, "gain": -3}])
c = P(16, "炎が")
S("hay", c, "fair", [], cam([-2, 1.2, -11], [6, 3.2, -4], push=0.2, pan=[1.5, 1.0, -11]), vfx=[props(*BOWL_DOWN), *flames([(-4.5, 1.2, -11), (-2.6, 1.2, -12), (-0.7, 1.3, -11), (1.2, 1.2, -12)], 2.2), EMBERS((0, 4, -11), 200, 0.2)], crowds=FAIR(5, near=-14), dress=True)
c = P(17, "誰か")
S("scream", c, "fair", [A("mayor", 0, -4, 0, "hollowShock", faces=[(P(17, "叫んだ"), "scream")], clips=[("armsUp", P(17, "叫んだ"))], talk=False)], close(0, -4, push=0.05, shake=IMPACT(rel(P(17, "叫んだ"), c))),
  vfx=[*flames([(-5, 1.2, -10)], 2)], crowds=FAIR(6, mood="panic", near=-10), sfx=[{"type": "crowd_panic", "word": P(17, "叫んだ"), "dur": "shot", "gain": 2}])

# ================================================================ 6. the steam (lines 18-23)
c = P(18, "そして")
S("panic", c, "fair", [], wide(0, -12, side=-6, dist=24, h=8, push=0.25, shake=TREMBLE(0, 30)), crowds=FAIR(7, mood="panic", walk=0.8, run=True),
  vfx=[*flames([(-3, 1.2, -11), (0, 1.2, -12)], 2)], sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": 3}])
c = P(18, "全員")
S("allsteam", c, "fogL", [], wide(0, -12, side=6, dist=26, h=10, push=0.25),
  vfx=[HS(-12 + k * 3.2, -6 - (k * 7) % 14, WHITE, "big") for k in range(9)] + FOGWALL(-10, 6, 0.4), crowds=FAIR(8, mood="panic", walk=0.6, run=True), sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": 3}, {"type": "hiss", "at": 0, "gain": 0}])
c = P(19, "真っ白")
S("white", c, "fogH", [], wide(0, -10, side=0, dist=22, h=8, push=0.2), vfx=FOGWALL(-4, 9, 0.7) + FOGWALL(-16, 7, 0.75), crowds=FAIR(9, mood="panic", walk=0.6, run=True), sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": 0}])
c = P(19, "三秒")
S("3sec", c, "fogH", [], cam([0, 6, -10], [0, 14, 24], to=[0, 18, 34]), vfx=FOGWALL(-2, 9, 0.8) + FOGWALL(-12, 9, 0.85), sfx=[{"type": "clock_tick", "at": 0, "gain": -2}])
c = P(19, "広場が")
S("gone", c, "fogH", [], cam([0, 5, -12], [4, 9, 16], push=0.1), vfx=FOGWALL(4, 9, 0.9) + FOGWALL(-6, 9, 0.9), sound="hit")
c = P(20, "壁に")
S("wall", c, "fogL", [A("dad", -6, -26, 180, "scream", clips=[RUN()], to=[-6, -28.4], talk=False)], cam([-6, 4, -28], [-1, 4.5, -18], push=0.15, shake=IMPACT(rel(P(20, "ぶつかる"), c) + 2)),
  vfx=[HS(-6, -26, WHITE, "big", follow=0)] + FOGWALL(-20, 4, 0.5), sfx=[{"type": "hit", "word": P(20, "ぶつかる")}])
c = P(20, "人に")
S("bump", c, "fogL", [A("pip", -2.2, -6, 90, "scream", clips=[RUN()], to=[-0.6, -6], talk=False), A("mayor", 2.2, -6, -90, "hollowShock", clips=[RUN()], to=[0.6, -6], talk=False)],
  med(0, -6, side=1, dist=12, push=0.15, shake=IMPACT(rel(P(20, "ぶつかる", 2), c) + 2)), vfx=[HS(-2.2, -6, WHITE, follow=0), HS(2.2, -6, WHITE, follow=1)] + FOGWALL(-14, 5, 0.6), sfx=[{"type": "pop_b", "word": P(20, "ぶつかる", 2)}])
c = P(20, "誰も")
S("nobody", c, "fogH", [], wide(0, -8, side=4, dist=18, h=7, push=0.25), vfx=FOGWALL(-2, 8, 0.65) + FOGWALL(-14, 6, 0.7), crowds=FAIR(10, mood="panic", walk=0.9, run=True, near=-4),
  sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": 2}])
c = P(21, "ブロック")
S("climb", c, "fogL", [A("brock", -9.5, -15.5, 20, "angryTalk", clips=[("armsUp", c + 1)], talk=False)], cam([-9.5, 7, -16], [-6.5, 3.2, -6], push=0.2), vfx=[HS(-9.5, -15.5, RED, "big")] + FOGWALL(-22, 4, 0.5), sound="whoosh")
c = P(21, "叫んだ")
S("orders", c, "fogL", [A("brock", -9.5, -15.5, 20, "grittedAngry", clips=[HELD("armsUp")], talk=False)], close(-9.5, -15.5, push=0.2), vfx=[HS(-9.5, -15.5, RED, "big")] + FOGWALL(-24, 3, 0.5))
c = P(21, "でも")
S("thick", c, "fogL", [A("brock", -9.5, -15.5, 20, "worried", faces=[(P(21, "濃すぎ"), "hollowShock")], clips=[HELD("armsUp")], talk=False)], med(-9.5, -15.5, side=2, push=0.15),
  vfx=[HS(-9.5, -15.5, RED, "huge"), HS(-9.5, -15.5, RED, "huge", pos=[-9.5, 7, -15.5], size=6)] + FOGWALL(-24, 3, 0.5), sfx=[{"type": "hiss", "at": 0, "gain": 0}])
c = P(21, "落っこち")
S("fell", c, "fogL", [A("brock", -9.5, -15.5, 20, "scream", faces=[(c, "hollowShock")], talk=False)], {"fov": 47, "keys": [{"u": 0, "pos": [-8, 9, -9], "target": [-9.5, 6, -15.5]}, {"u": 0.25, "pos": [-8, 4.5, -8], "target": [-9.5, 2.5, -15.5], "ease": "easeInQuad"}, {"u": 1, "pos": [-8, 4.3, -8.6], "target": [-9.5, 2.5, -15.5], "ease": "linear"}],
  "shake": IMPACT(8)}, vfx=[HS(-9.5, -15.5, RED, "huge")] + FOGWALL(-24, 3, 0.5), sound="hit")
c = P(22, "町長は")
S("bell", c, "fogL", [A("mayor", 6.5, -10, -20, "angryTalk", clips=[("handUpQuick", P(22, "鳴らした"))], talk=False)], cam([7.5, 5.5, -11], [3, 4.6, 0], push=0.2), vfx=[props(*BELL), HS(6.5, -10, WHITE)] + FOGWALL(-20, 4, 0.5),
  sfx=[{"type": "bell_pop", "word": P(22, "鳴らした"), "gain": 2}])
c = P(22, "でも")
S("mayorscared", c, "fogL", [A("mayor", 6.5, -10, -20, "worried", faces=[(P(22, "怖くて"), "hollowShock")], talk=False)], close(6.5, -10, push=0.25), vfx=[props(*BELL), HS(6.5, -10, WHITE, "big")] + FOGWALL(-20, 4, 0.5))
c = P(22, "湯気が")
S("swallow", c, "fogH", [A("mayor", 6.5, -10, -20, "scream", talk=False)], cam([8.5, 7, -12], [3.5, 5, 2], push=0.2), vfx=[props(*BELL), HS(6.5, -10, WHITE, "huge"), HS(8.5, -12, WHITE, "huge", pos=[8.5, 7, -12])] + FOGWALL(-8, 5, 0.6), sfx=[{"type": "hiss", "at": 0, "gain": 0}])
c = P(23, "消防")
S("firemen", c, "fogL", [A("fire1", -2, 6, None, "angryTalk", clips=[RUN()], to=[-2, -6], talk=False), A("fire2", 2, 9, None, "angryTalk", clips=[RUN()], to=[2, -3], talk=False)],
  track([0, 4, 0], [5, 4.6, 12], [0, 0, -10]), vfx=[props(dict(shape="cyl", pos=[-1.2, 2.2, 6], size=[0.55, 0.8, 0.45], color="#8a8e96")), *flames([(-3, 1.2, -14)], 2)] + FOGWALL(-22, 4, 0.5), sound="whoosh")
c = P(23, "パニック")
S("firepanic", c, "fogL", [A("fire1", -1.5, -6, 15, "scream", clips=[("armsUp", c)], talk=False), A("fire2", 2, -7, -15, "hollowShock", talk=False)], med(0, -6.5, side=1, push=0.15, shake=TREMBLE(0, 20)),
  vfx=[HS(-1.5, -6, WHITE, "big"), HS(2, -7, WHITE, "big")] + FOGWALL(-18, 5, 0.6))
c = P(23, "白の")
S("vanish", c, "fogH", [A("fire1", -1.5, -6, None, "scream", clips=[RUN()], to=[-1.5, -18], talk=False), A("fire2", 2, -7, None, "scream", clips=[RUN()], to=[2.5, -19], talk=False)],
  cam([0, 4, -10], [1, 4.6, 6], push=0.1), vfx=FOGWALL(-12, 9, 0.8) + [HS(-1.5, -6, WHITE, "big", follow=0), HS(2, -7, WHITE, "big", follow=1)])

# ================================================================ 7. the reframe (lines 24-28)
c = P(24, "ぼくは")
S("stood", c, "fogL", [A("hero", 0, 0, 10, "deadpan")], wide(0, 0, side=3, dist=16, h=6, ty=4, push=0.25), vfx=FOGWALL(-8, 8, 0.6) + FOGWALL(6, 4, 0.3), crowds=FAIR(11, mood="panic", walk=0.8, run=True, near=-6),
  sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -4}])
c = P(24, "怖くなる")
S("wait", c, "fogL", [A("hero", 0, 0, 10, "deadpan", faces=[(P(24, "待った"), "blank")])], close(0, 0, push=0.25), vfx=FOGWALL(-8, 6, 0.6), sfx=[{"type": "clock_tick", "at": 0, "gain": -4}])
c = P(25, "何も")
S("nothing", c, "fogL", [A("hero", 0, 0, 10, "blank", look=[0, -0.05], faces=[(P(25, "出てこ"), "deadpan")])], close(0, 0, side=-1.5, ty=5.0, push=0.05), vfx=FOGWALL(-8, 6, 0.6))
c = P(26, "そのとき")
S("understood", c, "fogL", [A("hero", 0, 0, 10, "blank", faces=[(P(26, "わかった"), "hollowShock")])], cam([0, 4.8, 0], [0.4, 4.9, 6.4], push=0.05), vfx=FOGWALL(-8, 6, 0.6), sound="hit", sfx=[{"type": "riser", "at": 0, "lead": 1.84}])
c = P(26, "ぼくは")
S("notbroken", c, "fogL", [A("hero", 0, 0, 10, "neutralTalk", faces=[(P(26, "壊れて"), "smug")])], med(0, 0, side=-3, push=0.22), vfx=FOGWALL(-8, 6, 0.55))
c = P(26, "町で")
S("onlyone", c, "fogH", [A("hero", 0, 0, 180, "deadpan", talk=False)], {"fov": 47, "keys": [{"u": 0, "pos": [0, 5, 7], "target": [0, 4, 0]}, {"u": 0.45, "pos": [3, 16, 22], "target": [0, 3, -2], "ease": "easeOutQuad"}, {"u": 1, "pos": [3, 17, 24], "target": [0, 3, -2], "ease": "linear"}]},
  vfx=FOGWALL(-10, 7, 0.5) + [HS(x, z, WHITE, "big") for x, z in ((-5, -4), (5, -3), (-3, 4), (4, 5), (-8, 1), (8, 0))], lookOverrides=FOGGY(0.012))
c = P(26, "頭が")
S("clear", c, "fogL", [A("hero", 0, 0, 10, "smug")], close(0, 0, push=0.25), vfx=FOGWALL(-8, 6, 0.5))
c = P(27, "頭が")
S("flash", c, "kitchen", [A("grandma", -3, -5, 25, "dotSmile", talk=True)], close(-3, -5, side=-1.4, push=0.25), sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(27, "道が")
S("flash2", c, "kitchen", [A("grandma", -3, -5, 25, "happyArcs", clips=[("pointUp", c)], talk=True)], cam([-3, 4.4, -5], [0, 4.6, 3.8], push=0.15))
c = P(28, "ぼくには")
S("see", c, "fogL", [A("hero", 0, 0, 10, "bigHappy", faces=[(P(28, "見えた"), "smug")])], close(0, 0, push=0.25, whip=8), vfx=FOGWALL(-8, 6, 0.4), sound="whoosh")
c = P(28, "出口まで")
S("path", c, "fogL", [A("hero", 0, 2, 180, "deadpan", talk=False)], cam([0, 1.5, -14], [1.5, 6.5, 8], to=[1, 4.5, 0]),
  vfx=[props(*[dict(shape="box", pos=[0.4 * math.sin(k), 0.06, -2 - k * 2.4], size=[1.4, 0.12, 1.4], color="#d8c8a0", glow=0.35) for k in range(10)])] + FOGWALL(-28, 5, 0.4), dress=False)
c = P(28, "ひとつ")
S("stones", c, "fogL", [], cam([0, 0.5, -12], [0.5, 2.2, 0], push=0.3), vfx=[props(*[dict(shape="box", pos=[0.4 * math.sin(k), 0.06, -2 - k * 2.4], size=[1.4, 0.12, 1.4], color="#d8c8a0", glow=0.35) for k in range(10)])] + FOGWALL(-30, 5, 0.4), dress=False,
  sfx=[pop(), pop(8), pop(16)])

# ================================================================ 8. the act (lines 29-36)
c = P(29, "いちばん")
S("grab", c, "fogL", [A("hero", -1.5, 0, 60, "neutralTalk", clips=[("reachForward", P(29, "手を"))], talk=False), A("brock", 1.5, -0.5, -60, "scream", talk=False)], med(0, 0, side=0.5, dist=11, push=0.2),
  vfx=[HS(1.5, -0.5, RED, "big")] + FOGWALL(-10, 6, 0.55), sfx=[{"type": "click", "word": P(29, "つかんだ")}])
c = P(29, "ブロックだった")
S("itsbrock", c, "fogL", [A("brock", 0, 0, -10, "hollowShock", faces=[(c + 0, "nervous")], talk=False)], close(0, 0, push=0.25), vfx=[HS(0, 0, RED, "big")], sound="hit")
c = P(30, "つかまって")
S("holdon", c, "fogL", [A("hero", 0, 0, 20, "angryTalk", clips=[("reachForward", c)])], close(0, 0, side=1.8, push=0.25, whip=-8), vfx=FOGWALL(-8, 6, 0.5), sound="whoosh")
c = P(30, "声に")
S("voice", c, "fogL", [A("hero", 0, 0, 20, "neutralTalk", faces=[(P(30, "ついて"), "smug")], clips=[HELD("reachForward")])], med(0, 0, side=-2.5, push=0.22), vfx=FOGWALL(-8, 6, 0.5))
CHAIN = ["hero", "brock", "pip", "dad", "mayor", "grandma"]
def chain(x0, z0, dx, dz, n=6, moving=None, face="worried"):
    out = []
    for k, ch in enumerate(CHAIN[:n]):
        x, z = x0 + dx * k, z0 + dz * k
        a = A(ch, x, z, None if moving else 0, "deadpan" if ch == "hero" else face, clips=[WALK(), ("reachForward", -995)] if moving else [("reachForward", -995)], talk=False)
        if moving: a["to"] = [x + moving[0], z + moving[1]]
        out.append(a)
    return out
c = P(31, "ブロックが")
S("chain1", c, "fogL", chain(-3, -3, 1.8, 1.6, 3), cam([-1.2, 4, -1.4], [6, 4.8, 9], push=0.2), vfx=[HS(-1.2, -1.4, RED), HS(0.6, 0.2, WHITE)] + FOGWALL(-12, 6, 0.5))
c = P(31, "その")
S("chain2", c, "fogL", chain(-5, -6, 1.8, 1.6, 6), wide(-0.5, -2, side=8, dist=18, h=7, push=0.22), vfx=[HS(-3.2, -4.4, RED), HS(-1.4, -2.8, WHITE), HS(0.4, -1.2, WHITE), HS(2.2, 0.4, WHITE)] + FOGWALL(-14, 6, 0.5),
  sfx=[pop(rel(P(31, "誰かの", 2), c))])
c = P(32, "一回目")
S("first", c, "street", chain(0, -10, 0, 2.0, 5, moving=(-6.0, 0)), track([-1, 4, -6], [6, 5, 8], [-6, 0, 0]), vfx=[HS(0, -8, RED, follow=1)])
c = P(32, "パン屋")
S("bakery", c, "street", [A("hero", -12.6, -6, -90, "deadpan", talk=False), A("brock", -11, -6.4, -90, "hollowShock", talk=False)], cam([-12, 4.2, -6], [-4.5, 4.8, 3], push=0.2),
  vfx=[props(dict(shape="box", pos=[-15.5, 9.5, -6], size=[0.4, 1.6, 6], color="#c88a3a"), dict(shape="box", pos=[-15.3, 9.5, -6], size=[0.2, 1.0, 4.6], color="#f2e2c0"))])
c = P(32, "突っこ")
S("crash", c, "street", [A("hero", -13.2, -6, -90, "hollowShock", talk=False), A("brock", -12, -6.3, -80, "scream", talk=False), A("pip", -10.6, -6.6, -70, "scream", talk=False)],
  cam([-13, 4.4, -6], [-7, 5, 1.5], push=0.05, shake=IMPACT(3)), vfx=[HS(-12, -6.3, RED, "big")], sound="hit")
c = P(33, "ゴツン")
S("bonk", c, "street", [A("hero", -13.2, -6, 35, "deadpan", look=[0.04, -0.03], talk=False)], close(-13.2, -6, side=3, push=0.05, shake=IMPACT(0)), sound="hit", sfx=[{"type": "pop_b", "at": 0, "gain": 3}])
c = P(34, "左に")
S("left", c, "street", [A("hero", -4, -6, 180, "smug", faces=[(P(34, "曲がって"), "deadpan")], talk=False)], cam([-4, 4.2, -6], [-1, 4.8, 4], push=0.2, whip=8), sound="whoosh")
c = P(34, "十歩")
S("tensteps", c, "street", chain(2, -8, 0, 2.0, 4, moving=(0, -12)), track([2, 4, -10], [7, 5, 2], [0, 0, -12]), vfx=[HS(2, -6, RED, follow=1)], sfx=[{"type": "click", "at": k * 9} for k in range(6)])
c = P(34, "出口が")
S("gate", c, "gate", [A("hero", 0, 10, 180, "bigHappy", talk=False)], {"fov": 47, "keys": [{"u": 0, "pos": [1.5, 5.5, 18], "target": [0, 6, -20]}, {"u": 1, "pos": [1, 6, 13], "target": [0, 7, -22], "ease": "linear"}]},
  vfx=FOGWALL(-4, 5, 0.3), sound="hit", sfx=[{"type": "riser_burst", "at": 0, "lead": 2.31, "gain": -2}])
IN = lambda c, tag, flip: S(tag, c, "gate", chain(0, -6 if flip else -14, 0, -2.0 if flip else 2.0, 5, moving=(0, -8 if flip else 8)),
                             track([0, 4, -10], [7 if flip else -7, 5, 0], [0, 0, -8 if flip else 8]), vfx=FOGWALL(-16, 5, 0.4), sfx=[whoosh()])
IN(P(35, "入って"), "in1", True); IN(P(35, "出て"), "out1", False); IN(P(35, "入って", 2), "in2", True); IN(P(35, "出て", 2), "out2", False)
c = P(36, "四十")
S("forty", c, "gate", [], wide(0, -10, side=8, dist=30, h=14, push=0.25), crowds=[crowd([-3, -20, 3, 10], 60, "fire", 0, 0, 21, mood="worried", walk=0.9, walkDir=0, bothWays=True), crowd([-3, -20, 3, 10], 40, "water", 0, 0, 22, mood="worried", walk=0.9, walkDir=0, bothWays=True)],
  vfx=FOGWALL(-16, 6, 0.45), sfx=[{"type": "loading_soft", "at": 0, "gain": -6}])
c = P(36, "百人")
S("hundred", c, "gate", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 40, 30], "target": [0, 0, -6]}, {"u": 1, "pos": [0, 52, 40], "target": [0, 0, -6], "ease": "linear"}]},
  crowds=[crowd([-2.5, -30, 2.5, 20], 100, "fire", 0, 0, 23, walk=1.0, walkDir=0, bothWays=False), crowd([-2.5, -30, 2.5, 20], 60, "water", 0, 0, 24, walk=1.0, walkDir=0)], vfx=FOGWALL(-20, 6, 0.4), sfx=[pop()])

# ================================================================ 9. after (lines 37-40)
c = P(37, "外で")
S("calm", c, "gate", [A("fire1", -2, -4, 20, "dotSmile", clips=[("castForward", P(37, "火を"))], talk=False), A("fire2", 2.5, -5, -10, "happyArcs", talk=False)], med(0, -4.5, side=2, push=0.22),
  vfx=[*flames([(-2, 0.8, -12)], 0.8), {"type": "steam", "pos": [-2, 1.5, -12], "count": 10, "spread": 3, "rise": 8, "size": 5, "color": SMOKE, "opacity": 0.4}], sfx=[{"type": "splash", "word": P(37, "消した")}])
c = P(38, "町じゅう")
S("stare", c, "gate", [A("hero", 0, 6, 180, "deadpan", talk=False)], cam([0, 4.5, -6], [-1, 6, 14], push=0.2), crowds=[crowd([-16, -20, 16, -4], 60, "fire", 0, 0, 25, mood="stunned"), crowd([-16, -20, 16, -4], 40, "water", 0, 0, 26, mood="stunned")],
  vfx=[{"type": "steam", "pos": [0, 0.5, -12], "count": 8, "spread": 14, "rise": 3, "size": 6, "color": WHITE, "opacity": 0.25}], sfx=[{"type": "drip", "at": 0}, {"type": "drip", "at": 14}])
c = P(38, "ぼくを")
S("faces", c, "gate", [A("mayor", -2.5, -6, 10, "blank", talk=False), A("dad", 0, -7, 0, "blank", talk=False), A("pip", 2.6, -6, -10, "blank", talk=False)], med(0, -6.5, side=0.5, dist=11, push=0.22),
  crowds=[crowd([-14, -20, 14, -9], 40, "fire", 0, 0, 27, mood="stunned")])
c = P(39, "誰も")
S("silence", c, "gate", [A("hero", 0, 6, 180, "deadpan", talk=False)], wide(0, -4, side=-5, dist=26, h=9, push=0.2), crowds=[crowd([-16, -20, 16, -4], 60, "water", 0, 0, 28, mood="stunned"), crowd([-16, -20, 16, -4], 40, "fire", 0, 0, 29, mood="stunned")])
c = P(40, "すると")
S("brockyel", c, "gate", [A("brock", 0, -4, 0, "nervous", faces=[(P(40, "黄色"), "blank")], talk=False)], close(0, -4, push=0.2, whip=8), sound="whoosh")
c = P(40, "ぽっと")
S("puff", c, "gate", [A("brock", 0, -4, 0, "blank", faces=[(P(40, "出た"), "bigHappy")], look=[0, -0.05], talk=False)], cam([0, 6.4, -4], [0.8, 5.5, 1.2], push=0.1),
  vfx=[HS(0, -4, YEL, "small", count=4, size=1.6)], sfx=[{"type": "pop_soft", "word": P(40, "ぽっと"), "gain": 2}])
c = P(40, "天気")
S("weather", c, "gate", [A("brock", 0, -4, 0, "deadpan", faces=[(c + 0, "smug")], look=[-0.05, -0.02], clips=[("shrugOut", c)], talk=False)], med(0, -4, side=-2.5, push=0.22), vfx=[HS(0, -4, YEL, count=3, size=1.4)])

# ================================================================ 10. coda (lines 41-42)
c = P(41, "今では")
S("drill", c, "late", [A("hero", 0, -2, 0, "smug", clips=[("pointUp", P(41, "避難"))], talk=False)], med(0, -2, push=0.22, whip=-9), crowds=[crowd([-14, -20, 14, -7], 40, "fire", 0, 0, 30, walk=0.8, walkDir=90, bothWays=True)], sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(41, "隊長")
S("leader", c, "late", [A("hero", 0, -2, 0, "bigHappy", clips=[HELD("pointUp")], talk=False)], close(0, -2, push=0.25), sfx=[{"type": "bell_pop", "at": 0}])
c = P(41, "バケツ")
S("bucket", c, "late", [A("brock", 0, -16, None, "deadpan", clips=[WALK()], to=[0, -7], talk=False)], track([0, 4, -14], [3, 4.6, -3], [0, 0, 8]),
  vfx=[props(dict(shape="cyl", pos=[1.3, 2.2, -16], size=[0.55, 0.8, 0.45], color="#c0392b")) | {"follow": 0}], crowds=[crowd([-14, -30, -4, -10], 16, "fire", 60, 0, 31), crowd([4, -30, 14, -10], 16, "water", -60, 0, 32)])
c = P(42, "ピップ")
S("pipcoda", c, "kitchen", [A("pip", -2.5, -5, 40, "smug", clips=[("reachForward", c + 1)], talk=False), A("hero", 2.5, -5.5, -30, "deadpan")], cam([0, 4.4, -4], [1.5, 5.2, 7.5], push=0.2),
  vfx=[props(*TABLE(0, -2.4, sandwich=True))], lookOverrides=KITCH_L, sound="whoosh", sfx=[{"type": "transition", "at": 0}])
c = P(42, "サンド")
S("sandwich", c, "kitchen", [A("hero", 0, -5, 0, "deadpan", look=[0, 0.04])], close(0, -5, push=0.25), vfx=[props(*TABLE(0, -2.4, sandwich=True))], sfx=[{"type": "pop_c", "at": 0}])
c = P(42, "確かめる")
S("check", c, "kitchen", [A("hero", 0, -5, 0, "deadpan", faces=[(c, "smug")])], close(0, -5, side=-1.4, push=0.05), vfx=[props(*TABLE(0, -2.4, sandwich=True))])

# every face must stay alive: an actor left on one expression gets a second one half-way through the shot
for i, s in enumerate(shots):
    nxt = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W) - 1
    if fr(nxt) - fr(s["cue"]) < 34 or nxt - s["cue"] < 2: continue
    for a in s["actors"]:
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR:
            a["faces"].append({"word": s["cue"] + (nxt - s["cue"] + 1) // 2, "v": PAIR[a["faces"][0]["v"]]})

# Shorts are 9:16. The cameras were framed for 3:4; a vertical field of view 12 % wider keeps most of the side room a
# 9:16 frame would lose, while faces stay large. Rendered at 720x1280 and scaled to 1080x1920 when encoding.
WIDTH, HEIGHT, FOV_K = 720, 1280, 1.12
for s in shots:
    s["camera"]["fov"] = round(s["camera"].get("fov", 47) * FOV_K, 1)
story = {"audio": "audio/steam-mood.ja.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": WIDTH, "height": HEIGHT, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
