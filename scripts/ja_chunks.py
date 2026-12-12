"""Groups Japanese word timings into short caption phrases (roughly bunsetsu: content word + its particles).
usage: python ja_chunks.py <words.ja.json from tts_lines.py> <script.ja.txt> <out words.json> [--max 8]
Edge's Japanese word boundaries are fine-grained (この | 世界 | で | は ...). One token per caption flickers too fast,
so each phrase becomes one "word" in the output; shot cues in story.json then count these phrases.
A phrase never runs across punctuation in the script (、。？！「」). Prints every phrase with its index, line and time."""
import sys, json, re

args = sys.argv[1:]; MAX = 8
if "--max" in args: i = args.index("--max"); MAX = int(args[i + 1]); del args[i:i + 2]
src, script_path, out = args
d = json.load(open(src, encoding="utf-8"))
lines = [l.strip() for l in open(script_path, encoding="utf-8") if l.strip()]
HIRA = re.compile(r"^[ぁ-ゟー]+$")
PUNCT = set("、。？！?!「『…・ 　")          # a closing quote does not break: 「冷めたヤカン」と stays one phrase
PARTICLE_END = tuple("はがをにでともへやか") + ("から", "まで", "より", "だけ", "さえ")
FUNC = {"は", "が", "を", "に", "で", "と", "も", "の", "へ", "や", "か", "から", "まで", "より", "って", "ね", "よ", "な", "て", "た", "だ",
        "です", "ます", "ない", "なる", "くる", "いる", "てる", "ある", "ん", "たら", "ずつ", "だけ", "さえ", "でも", "しか", "みたいに"}

# mark tokens that follow punctuation in the script line
pos = {}
for k, w in enumerate(d["words"]):
    pos.setdefault(w["line"], []).append(k)
brk = [False] * len(d["words"])
for ln, ks in pos.items():
    text, cur = lines[ln], 0
    for k in ks:
        tok = d["words"][k]["w"]; j = text.find(tok, cur)
        if j < 0: continue
        if any(ch in PUNCT for ch in text[cur:j]): brk[k] = True
        cur = j + len(tok)

chunks = []
for k, w in enumerate(d["words"]):
    tok = w["w"]; cur = chunks[-1] if chunks else None
    ok = cur and cur["line"] == w["line"] and not brk[k] and len(cur["w"]) + len(tok) <= MAX
    join = False
    if ok:
        c = cur["w"]
        if c.endswith("っ"): join = True                                           # まっ + 赤
        elif tok in FUNC or (HIRA.match(tok) and len(tok) <= 2): join = not (c.endswith(PARTICLE_END) and tok not in FUNC)
        elif HIRA.match(tok) and not c.endswith(PARTICLE_END): join = True       # 飲み + こんだ, おばあ + ちゃんの
        elif not HIRA.match(c[-1]) and not HIRA.match(tok[0]) and len(c) + len(tok) <= 5: join = True   # 人 + 混み, 四十 + 往復
    if join: cur["w"] += tok; cur["end"] = w["end"]
    else: chunks.append({"w": tok, "t": w["t"], "end": w["end"], "line": w["line"]})
json.dump({"speech_end": d["speech_end"], "words": chunks}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
line = -1
for i, c in enumerate(chunks):
    if c["line"] != line: line = c["line"]; print(f"\nL{line + 1:02d}", end="")
    print(f"  {i}:{c['w']}({c['t']:.1f})", end="")
print(f"\n\n{len(d['words'])} tokens -> {len(chunks)} phrases, speech {d['speech_end']:.1f} s")
