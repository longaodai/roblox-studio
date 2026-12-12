"""Vietnamese narration with the Google Translate voice, line by line, sped up like the channel's earlier videos.
usage: python tts_google.py <script.vi.txt> <narration.wav> <words.json> [--speed 1.45] [--gap 0.3] [--lang vi]
Same method as the owner's earlier tool (Downloads/erd/server.mjs): each line is fetched from translate_tts
(at most ~180 characters per request), then played faster by `--speed` the way a browser's playbackRate does
(pitch rises with it; the channel's voice so far used 1.45). Leading/trailing silence is trimmed and lines are
joined with `--gap` seconds of silence.
The service returns no word timings, so each word's time is estimated inside its line in proportion to its length.
words.json has the same shape as tts_lines.py's: {"speech_end", "words": [{"w", "t", "end", "line"}]}.
Only the script text is sent to the service."""
import sys, os, re, json, time, subprocess, argparse, tempfile, urllib.request, urllib.parse
import numpy as np, imageio_ffmpeg

ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("out"); ap.add_argument("words")
ap.add_argument("--speed", type=float, default=1.45); ap.add_argument("--gap", type=float, default=0.3)
ap.add_argument("--lang", default="vi")
a = ap.parse_args()
SR = 48000; FF = imageio_ffmpeg.get_ffmpeg_exe()
lines = [l.strip() for l in open(a.script, encoding="utf-8") if l.strip()]

def split_text(text, mx=180):
    parts, rest = [], text.strip()
    while len(rest) > mx:
        cut = -1
        for pat in (r"[.!?…](\s|$)", r"[,;:](\s|$)", r"\s"):
            for m in re.finditer(pat, rest):
                if m.start() < mx: cut = m.start() + 1
            if cut > 0: break
        if cut <= 0: cut = mx
        parts.append(rest[:cut].strip()); rest = rest[cut:].strip()
    if rest: parts.append(rest)
    return parts

def fetch(text, path):
    url = f"https://translate.google.com/translate_tts?ie=UTF-8&tl={a.lang}&client=tw-ob&q=" + urllib.parse.quote(text)
    for attempt in range(1, 5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
                open(path, "wb").write(r.read()); return
        except Exception as err:
            if attempt == 4: raise
            print(f"    {type(err).__name__}, retrying", flush=True); time.sleep(1.2 * attempt)

def decode(path):
    raw = subprocess.run([FF, "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

def speech_bounds(x, db=-45, win=480):
    n = len(x) // win
    if n == 0: return 0, len(x)
    rms = np.sqrt((x[:n * win].reshape(n, win) ** 2).mean(axis=1) + 1e-12)
    loud = np.nonzero(20 * np.log10(rms) > db)[0]
    if not len(loud): return 0, len(x)
    return max(0, loud[0] * win - win), min(len(x), (loud[-1] + 2) * win)

def speed_up(x, s):   # playbackRate: resample, so tempo and pitch both rise
    if abs(s - 1) < 1e-3: return x
    n = int(len(x) / s)
    return np.interp(np.arange(n) * s, np.arange(len(x)), x).astype(np.float32)

pieces, out_words, t0 = [], [], 0.0
gap = np.zeros(int(a.gap * SR), np.float32)
with tempfile.TemporaryDirectory() as tmp:
    for k, line in enumerate(lines):
        xs = []
        for j, part in enumerate(split_text(line)):
            mp3 = os.path.join(tmp, f"{k}_{j}.mp3"); fetch(part, mp3)
            y = decode(mp3); s, e = speech_bounds(y); xs.append(y[s:e])
        x = speed_up(np.concatenate(xs), a.speed)
        if k: pieces.append(gap); t0 += a.gap
        toks = line.split(); weights = [len(re.sub(r"\W", "", t)) + 2 for t in toks]
        dur, acc = len(x) / SR, 0
        for tok, wgt in zip(toks, weights):
            st = acc / sum(weights) * dur; acc += wgt; en = acc / sum(weights) * dur
            out_words.append({"w": tok, "t": round(t0 + st, 3), "end": round(t0 + en, 3), "line": k})
        pieces.append(x); t0 += dur
        print(f"  line {k + 1}/{len(lines)}: {len(toks)} words, {dur:.2f} s", flush=True)

audio = np.concatenate(pieces)
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
subprocess.run([FF, "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", a.out],
               input=(np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes(), check=True)
json.dump({"speech_end": round(len(audio) / SR, 3), "words": out_words}, open(a.words, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"wrote {a.out} ({len(audio) / SR:.1f} s, {len(out_words)} words, {len(lines)} lines) and {a.words}")
