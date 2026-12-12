"""Groups Vietnamese syllable timings into short caption phrases (2-3 syllables), like the channel's earlier videos.
usage: python vi_chunks.py <words.vi.json from tts_google.py> <out words.json> [--max 3]
One syllable per caption flickers too fast, so each phrase becomes one "word" in the output; shot cues in story.json
then count these phrases. A phrase never runs past punctuation (, . ! ? : ") and never across script lines.
Prints every phrase with its index, line and time."""
import sys, json

args = sys.argv[1:]; MAX = 3
if "--max" in args: i = args.index("--max"); MAX = int(args[i + 1]); del args[i:i + 2]
src, out = args
d = json.load(open(src, encoding="utf-8"))
words = d["words"]
PUN = (",", ".", "!", "?", ":", "…")
ends = lambda w: w["w"].rstrip('"”').endswith(PUN)
final, i = [], 0
while i < len(words):
    grp = [words[i]]; i += 1
    while i < len(words) and len(grp) < MAX and words[i]["line"] == grp[0]["line"] and not ends(grp[-1]):
        grp.append(words[i]); i += 1
    final.append({"w": " ".join(w["w"] for w in grp), "t": grp[0]["t"], "end": grp[-1]["end"], "line": grp[0]["line"]})
# merge a lone trailing syllable into the phrase before it (same line, no punctuation between)
merged = []
for r in final:
    if merged and len(r["w"].split()) == 1 and merged[-1]["line"] == r["line"] and not merged[-1]["w"].rstrip('"”').endswith(PUN) and len(merged[-1]["w"].split()) < MAX + 1:
        m = merged[-1]; merged[-1] = {**m, "w": m["w"] + " " + r["w"], "end": r["end"]}
    else: merged.append(r)
final = merged
json.dump({"speech_end": d["speech_end"], "words": final}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for i, r in enumerate(final): print(f"{i:3d}  L{r['line'] + 1:<3d} {r['t']:6.2f}  {r['w']}")
print(f"{len(final)} phrases from {len(words)} syllables -> {out}")
