"""Shared by the generators of JP episodes 8-11 (exec'd after _story_head.py): crowds, cue helpers, the finish step."""
HAIR = ["#17120f", "#2a1c14", "#3a2618", "#5a3a24", "#8a5a30", "#b08050", "#c8a878", "#6a6e74", "#d88aa8"]
def CROWD(seed=1, mood="calm", area=(-5, -30, 5, -10), n=22, walk=0.3, cheer=0.0, pal="water", **kw):
    return [crowd(list(area), n, pal, 0, cheer, seed, mood=mood, walk=walk, walkDir=0, bothWays=True, hairs=HAIR, **kw)]
def Y(x, z, yaw=0, face="deadpan", **kw): return A("yuki", x, z, yaw, face, **kw)
def BR(x, z, yaw=0, face="smug", **kw): return A("brock", x, z, yaw, face, **{"talk": False, **kw})
CHEER = lambda g=-12: {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": g}
def L(line): return min(i for i, w in enumerate(W) if w["line"] == line - 1)
def SKYTEXT(text, pos, height=2.4, color="#ffffff", appear=0, **kw): return {"type": "skyText", "text": text, "pos": list(pos), "height": height, "color": color, "appear": appear, **kw}
def finish(slug):
    END = round(json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["speech_end"] * 30) + 32
    def resolve(v, cue, frames):
        if isinstance(v, dict):
            if set(v) == {"W"}: return fr(v["W"]) - fr(cue)
            if set(v) == {"U"}: return round(v["U"] * (frames - 1))
            return {k: resolve(x, cue, frames) for k, x in v.items()}
        if isinstance(v, list): return [resolve(x, cue, frames) for x in v]
        return v
    shots.sort(key=lambda s: s["cue"])
    for i, s in enumerate(shots):
        s["id"] = f"{i + 1:02d}_" + s["id"].split("_", 1)[1]
        nxt = fr(shots[i + 1]["cue"]) if i + 1 < len(shots) else END
        frames = nxt - fr(s["cue"])
        for k in ("actors", "vfx", "setParams", "sfx", "camera"):
            if k in s: s[k] = resolve(s[k], s["cue"], frames)
    for i, s in enumerate(shots):
        nxt = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W) - 1
        if fr(nxt) - fr(s["cue"]) < 34 or nxt - s["cue"] < 2: continue
        for a in s["actors"]:
            if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR:
                a["faces"].append({"word": s["cue"] + (nxt - s["cue"] + 1) // 2, "v": PAIR[a["faces"][0]["v"]]})
    for s in shots: s["camera"]["fov"] = round(s["camera"].get("fov", 47) * 1.12, 1)
    cues = [s["cue"] for s in shots]; assert len(cues) == len(set(cues)), [c for c in cues if cues.count(c) > 1]
    story = {"audio": f"audio/{slug}.ja.wav", "names": [], "sfx": [], "endHoldFrames": 32, "width": 720, "height": 1280, "shots": shots}
    json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
