"""Shared library of characters, places and creatures for both channels (JP and VN).

Everything built for one episode that could appear again goes here, so any later episode of either channel can reuse it.

data/library/
  characters/<key>.json   {"_meta": {...}, "<key>": <character definition, cast.json format>}   preview <key>.png
  places/<key>.json       {"_meta": {...}, "shot": {set, setParams, look, lookOverrides, shadow, vfx}}  preview <key>.jpg
  creatures/<key>.json    {"_meta": {...}, "vfx": {"type": ..., ...parameters}}                    preview <key>.jpg
  INDEX.md                the catalogue (written by `index`; never edit by hand)
_meta = {"kind", "role", "names": {"jp", "vn"}, "look", "origin": "<ch>/<slug>", "origin_shot", "used_in": [...], "tags": [...]}

From a project script (projects/<ch>/<slug>/make_story.py or make_cast.py):
    ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    sys.path.insert(0, os.path.join(ROOT, "scripts")); from library import character, place, creature, shot
    cast = {"dauhu": character("dauhu"), "na": character("sister"), "miko": character("mikoto")}
    s = shot("shrine_festival_night", id="12_bell", actors=[...], camera={...}, vfx=[creature("fox_spirit", pos=[0, 0, -12])])

Command line (run from the studio folder):
    .venv/Scripts/python scripts/library.py list [characters|places|creatures]
    .venv/Scripts/python scripts/library.py show <key>
    .venv/Scripts/python scripts/library.py add-character projects/<ch>/<slug> <cast key> [--as KEY] --role "..." [--jp 名前] [--vn "Tên"] [--look "..."] [--tags a,b]
    .venv/Scripts/python scripts/library.py add-place     projects/<ch>/<slug> <shot id> --as KEY --role "..." [--look "..."] [--tags a,b]
    .venv/Scripts/python scripts/library.py add-creature  projects/<ch>/<slug> <shot id> <vfx type> --as KEY --role "..." [--jp ..] [--vn ..]
    .venv/Scripts/python scripts/library.py name <key> [--jp 名前] [--vn "Tên"]
    .venv/Scripts/python scripts/library.py used <key> projects/<ch>/<slug>
    .venv/Scripts/python scripts/library.py preview <key>|all       (character: cast sheet render; place/creature: frame of the origin episode)
    .venv/Scripts/python scripts/library.py index                   (rewrite data/library/INDEX.md)
"""
import copy, glob, json, os, subprocess, sys

if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, "data", "library")
KINDS = ("characters", "places", "creatures")
PREVIEW_EXT = {"characters": ".png", "places": ".jpg", "creatures": ".jpg"}


# ---------------------------------------------------------------------------------------------------- reading
def _path(kind, key): return os.path.join(LIB, kind, key + ".json")
def _load(p): return json.load(open(p, encoding="utf-8"))
def _save(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def find(key):
    """(kind, path, data) of a library entry"""
    for kind in KINDS:
        p = _path(kind, key)
        if os.path.exists(p): return kind, p, _load(p)
    sys.exit(f"library: no entry '{key}'. Known: {', '.join(k for _, k in entries())}")

def entries(kind=None):
    for k in ([kind] if kind else KINDS):
        for p in sorted(glob.glob(os.path.join(LIB, k, "*.json"))):
            yield k, os.path.splitext(os.path.basename(p))[0]

def _body(kind, key, d):
    if kind == "characters":
        return d[next(k for k in d if not k.startswith("_"))]
    return d["shot"] if kind == "places" else d["vfx"]

def _deep_merge(a, b):
    out = copy.deepcopy(a)
    for k, v in b.items():
        out[k] = _deep_merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else copy.deepcopy(v)
    return out


# ---------------------------------------------------------------------------------------------------- for project scripts
def character(key, **patch):
    """a copy of a library character's definition; keyword args deep-merge on top (an episode-only costume)"""
    kind, _, d = find(key)
    if kind != "characters": sys.exit(f"library: '{key}' is a {kind[:-1]}, not a character")
    return _deep_merge(_body(kind, key, d), patch)

def place(key):
    """a copy of a place's shot fragment: set, setParams, look, lookOverrides, shadow, vfx (props)"""
    kind, _, d = find(key)
    if kind != "places": sys.exit(f"library: '{key}' is a {kind[:-1]}, not a place")
    return copy.deepcopy(d["shot"])

def creature(key, **params):
    """a copy of a creature's vfx entry; keyword args override its parameters (pos, size, eyes ...)"""
    kind, _, d = find(key)
    if kind != "creatures": sys.exit(f"library: '{key}' is a {kind[:-1]}, not a creature")
    return {**copy.deepcopy(d["vfx"]), **params}

def shot(place_key, **fields):
    """a shot in a library place: setParams and lookOverrides merge, vfx lists add up (place props first)"""
    s = place(place_key)
    for k, v in fields.items():
        if k == "vfx": s["vfx"] = s.get("vfx", []) + list(v)
        elif k in ("setParams", "lookOverrides") and isinstance(v, dict): s[k] = _deep_merge(s.get(k, {}), v)
        else: s[k] = v
    if not s.get("vfx"): s.pop("vfx", None)
    return s


# ---------------------------------------------------------------------------------------------------- adding
def _proj(proj):
    d = os.path.abspath(os.path.join(ROOT, proj)) if not os.path.isabs(proj) else proj
    if not os.path.isdir(d): sys.exit(f"library: no project folder {proj}")
    rel = os.path.relpath(d, os.path.join(ROOT, "projects")).replace("\\", "/")
    return d, rel

def _meta(kind, a, origin, shot_id=None):
    return {"kind": kind[:-1], "role": a.get("role", ""), "names": {"jp": a.get("jp", ""), "vn": a.get("vn", "")},
            "look": a.get("look", ""), "origin": origin, **({"origin_shot": shot_id} if shot_id else {}),
            "used_in": [origin], "tags": [t for t in a.get("tags", "").split(",") if t]}

def _guard(kind, key, force):
    for k in KINDS:
        if os.path.exists(_path(k, key)) and not force:
            sys.exit(f"library: '{key}' already exists in {k}; pick another --as or pass --force to replace it")

def _shots(d):
    p = os.path.join(d, "story.json")
    return {s["id"]: s for s in _load(p)["shots"]}

def add_character(proj, cast_key, a):
    d, rel = _proj(proj)
    key = a.get("as") or cast_key
    _guard("characters", key, a.get("force"))
    cast = _load(os.path.join(d, "cast.json"))
    if cast_key not in cast: sys.exit(f"library: {rel}/cast.json has no '{cast_key}' (has {', '.join(cast)})")
    _save(_path("characters", key), {"_meta": _meta("characters", a, rel), key: cast[cast_key]})
    print(f"character '{key}' <- {rel}/cast.json[{cast_key}]")
    return key

def add_place(proj, shot_id, a):
    d, rel = _proj(proj)
    key = a["as"]; _guard("places", key, a.get("force"))
    s = _shots(d).get(shot_id) or sys.exit(f"library: {rel}/story.json has no shot '{shot_id}'")
    frag = {k: s[k] for k in ("set", "setParams", "look", "lookOverrides", "shadow") if k in s}
    props = [v for v in s.get("vfx", []) if v.get("type") == "props"]
    if props: frag["vfx"] = props
    _save(_path("places", key), {"_meta": _meta("places", a, rel, shot_id), "shot": frag})
    print(f"place '{key}' <- {rel} shot {shot_id} ({frag['set']}, {frag['look']}, {len(props)} prop groups)")
    return key

def add_creature(proj, shot_id, vtype, a):
    d, rel = _proj(proj)
    key = a["as"]; _guard("creatures", key, a.get("force"))
    s = _shots(d).get(shot_id) or sys.exit(f"library: {rel}/story.json has no shot '{shot_id}'")
    v = next((v for v in s.get("vfx", []) if v.get("type") == vtype), None)
    if not v: sys.exit(f"library: shot {shot_id} has no vfx of type '{vtype}' (has {[x.get('type') for x in s.get('vfx', [])]})")
    _save(_path("creatures", key), {"_meta": _meta("creatures", a, rel, shot_id), "vfx": v})
    print(f"creature '{key}' <- {rel} shot {shot_id} vfx {vtype}")
    return key

def set_names(key, a):
    kind, p, d = find(key)
    for ch in ("jp", "vn"):
        if a.get(ch): d["_meta"].setdefault("names", {})[ch] = a[ch]
    _save(p, d); print(f"{key}: names {d['_meta']['names']}")

def mark_used(key, proj):
    kind, p, d = find(key)
    _, rel = _proj(proj)
    u = d["_meta"].setdefault("used_in", [])
    if rel not in u: u.append(rel)
    _save(p, d); print(f"{key}: used in {', '.join(u)}")


# ---------------------------------------------------------------------------------------------------- previews
def _ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

def _episode_video(rel):
    ch, slug = rel.split("/", 1)
    for d in sorted(glob.glob(os.path.join(ROOT, "out", ch, f"*-tap*-{slug}"))):
        for name in (f"{slug}.mp4", f"{slug}_shorts.mp4", f"{slug}_ja_shorts.mp4", f"{slug}_upload.mp4"):
            if os.path.exists(os.path.join(d, name)): return os.path.join(d, name)
        hits = glob.glob(os.path.join(d, "*.mp4"))
        if hits: return hits[0]
    return None

def _shot_mid_seconds(rel, shot_id):
    final = _load(os.path.join(ROOT, "projects", rel, "final.json"))["shots"]
    f = 0
    for s in final["shots"]:
        if s["id"] == shot_id: return (f + s["frames"] * 0.5) / final.get("fps", 30)
        f += s["frames"]
    return None

def preview(key):
    kind, p, d = find(key)
    out = os.path.join(LIB, kind, key + PREVIEW_EXT[kind])
    if kind == "characters":
        props = os.path.join(ROOT, "out", "_tests", f"lib_{key}_sheet.json")
        _save(props, {"program": "sheet.cast", "props": {"cast": {key: _body(kind, key, d)}}})
        cmd = f'npx remotion still src/index.ts CastSheet "{os.path.relpath(out, ROOT)}" --props="{os.path.relpath(props, ROOT)}" --gl=angle --timeout=180000'
        subprocess.run(cmd, cwd=ROOT, shell=True, check=True, capture_output=True)
        os.remove(props)
    else:
        m = d["_meta"]; video = _episode_video(m["origin"])
        t = _shot_mid_seconds(m["origin"], m.get("origin_shot")) if video else None
        if video is None or t is None: print(f"{key}: no video/shot to take a preview from"); return
        subprocess.run([_ffmpeg(), "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1",
                        "-vf", "scale=360:-2", "-q:v", "3", out], check=True)
    print(f"{key}: preview -> {os.path.relpath(out, ROOT)}")


# ---------------------------------------------------------------------------------------------------- catalogue
def index():
    lines = ["# Shared library: characters, places, creatures", "",
             "Generated by `scripts/library.py index`; do not edit by hand. Both channels (JP and VN) use these entries.",
             "Use from a project: `character(key)`, `place(key)`, `shot(place, ...)`, `creature(key, ...)` (see `scripts/library.py`).",
             "An empty channel name means the character has not appeared on that channel yet: name it when it first does.",
             "Overview sheets: [characters](library_characters.jpg), [places](library_places.jpg), [creatures](library_creatures.jpg).", ""]
    for kind in KINDS:
        rows = list(entries(kind))
        lines += [f"## {kind.capitalize()} ({len(rows)})", ""]
        if kind == "characters":
            lines += ["| Key | Role | JP | VN | Look | Origin | Used in | Preview |", "|---|---|---|---|---|---|---|---|"]
        else:
            lines += ["| Key | What | JP | VN | Engine | Origin | Used in | Preview |", "|---|---|---|---|---|---|---|---|"]
        for _, key in rows:
            d = _load(_path(kind, key)); m = d.get("_meta", {}); n = m.get("names", {})
            pv = key + PREVIEW_EXT[kind]
            pvl = f"[{pv}]({kind}/{pv})" if os.path.exists(os.path.join(LIB, kind, pv)) else "-"
            used = ", ".join(m.get("used_in", []))
            if kind == "characters": mid = m.get("look", "")
            elif kind == "places": s = d["shot"]; mid = f"`{s['set']}` {json.dumps(s.get('setParams', {}), ensure_ascii=False)[:40]} / `{s['look']}`"
            else: mid = f"vfx `{d['vfx']['type']}`"
            lines.append(f"| `{key}` | {m.get('role', '')} | {n.get('jp', '')} | {n.get('vn', '')} | {mid} | {m.get('origin', '')} | {used} | {pvl} |")
        lines.append("")
    open(os.path.join(LIB, "INDEX.md"), "w", encoding="utf-8").write("\n".join(lines))
    print(f"INDEX.md: {sum(1 for _ in entries())} entries")


# ---------------------------------------------------------------------------------------------------- CLI
def _opts(args):
    a, pos, i = {}, [], 0
    while i < len(args):
        if args[i] == "--force": a["force"] = True; i += 1
        elif args[i].startswith("--"): a[args[i][2:]] = args[i + 1]; i += 2
        else: pos.append(args[i]); i += 1
    return pos, a

def main(argv):
    if not argv: sys.exit(__doc__)
    cmd, (pos, a) = argv[0], _opts(argv[1:])
    if cmd == "list":
        for kind, key in entries(pos[0] if pos else None):
            m = _load(_path(kind, key)).get("_meta", {}); n = m.get("names", {})
            print(f"{kind[:-1]:9s} {key:24s} {m.get('role', '')[:50]:50s} jp={n.get('jp', '')} vn={n.get('vn', '')}")
    elif cmd == "show": print(json.dumps(find(pos[0])[2], ensure_ascii=False, indent=1))
    elif cmd == "add-character": add_character(pos[0], pos[1], a); index()
    elif cmd == "add-place": add_place(pos[0], pos[1], a); index()
    elif cmd == "add-creature": add_creature(pos[0], pos[1], pos[2], a); index()
    elif cmd == "name": set_names(pos[0], a); index()
    elif cmd == "used": mark_used(pos[0], pos[1]); index()
    elif cmd == "preview":
        for key in ([k for _, k in entries()] if pos[0] == "all" else pos): preview(key)
        index()
    elif cmd == "index": index()
    else: sys.exit(__doc__)

if __name__ == "__main__":
    main(sys.argv[1:])
