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
        elif "talk" not in a and i == 0 and a["character"] == "dauhu" and a["faces"][0]["v"] in TALKERS: a["talk"] = True   # the narrator mouths the words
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
