"""Narration for any language, line by line, with exact word timings (no speech recogniser needed).
usage: python tts_lines.py <script.txt> <narration.wav> <words.json> --voice vi-VN-HoaiMyNeural [--rate +10%] [--gap 0.36]
Each non-empty line of the script (one sentence, or a few short ones) is spoken separately through edge-tts, its
leading and trailing silence trimmed, and the lines joined with `--gap` seconds of silence between them.
words.json gets the same shape as align.py's output, plus "line" (0-based script line) on every word:
  {"speech_end": s, "words": [{"w", "t", "end", "line"}]}
Keep the line structure identical across languages: line k of every translation says line k of the English script,
so shots that start on a line can be re-timed for each language. Only the script text is sent to the service."""
import sys, os, json, time, asyncio, subprocess, argparse, tempfile
import numpy as np, edge_tts, imageio_ffmpeg

ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("out"); ap.add_argument("words")
ap.add_argument("--voice", required=True); ap.add_argument("--rate", default="+0%"); ap.add_argument("--pitch", default="+0Hz")
ap.add_argument("--gap", type=float, default=0.36)
a = ap.parse_args()
SR = 48000; FF = imageio_ffmpeg.get_ffmpeg_exe()
lines = [l.strip() for l in open(a.script, encoding="utf-8") if l.strip()]

async def speak(text, mp3):
    words = []
    com = edge_tts.Communicate(text, a.voice, rate=a.rate, pitch=a.pitch, boundary="WordBoundary")
    with open(mp3, "wb") as f:
        async for c in com.stream():
            if c["type"] == "audio": f.write(c["data"])
            elif c["type"] == "WordBoundary":
                t = c["offset"] / 1e7; words.append((c["text"], t, t + c["duration"] / 1e7))
    return words

def decode(path):
    raw = subprocess.run([FF, "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

def speech_bounds(x, db=-45, win=480):
    n = len(x) // win
    if n == 0: return 0, len(x)
    rms = np.sqrt((x[:n * win].reshape(n, win) ** 2).mean(axis=1) + 1e-12)
    loud = np.nonzero(20 * np.log10(rms) > db)[0]
    if not len(loud): return 0, len(x)
    return max(0, loud[0] * win - win), min(len(x), (loud[-1] + 2) * win)   # keep 10 ms either side

pieces, out_words, t0 = [], [], 0.0
gap = np.zeros(int(a.gap * SR), np.float32)
with tempfile.TemporaryDirectory() as tmp:
    for k, line in enumerate(lines):
        mp3 = os.path.join(tmp, f"{k}.mp3")
        for attempt in range(5):   # the free service drops a connection now and then: wait and retry
            try: ws = asyncio.run(speak(line, mp3)); break
            except Exception as err:
                if attempt == 4: raise
                print(f"  line {k + 1}: {type(err).__name__}, retrying in {3 * (attempt + 1)} s", flush=True); time.sleep(3 * (attempt + 1))
        x = decode(mp3)
        s, e = speech_bounds(x); x = x[s:e]; cut = s / SR
        if k: pieces.append(gap); t0 += a.gap
        for w, ws_, we in ws:
            out_words.append({"w": w, "t": round(t0 + max(0.0, ws_ - cut), 3), "end": round(t0 + min(len(x) / SR, we - cut), 3), "line": k})
        pieces.append(x); t0 += len(x) / SR
        print(f"  line {k + 1}/{len(lines)}: {len(ws)} words, {len(x) / SR:.2f} s", flush=True)

audio = np.concatenate(pieces)
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
subprocess.run([FF, "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", a.out],
               input=(np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes(), check=True)
json.dump({"speech_end": round(len(audio) / SR, 3), "words": out_words}, open(a.words, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"wrote {a.out} ({len(audio) / SR:.1f} s, {len(out_words)} words, {len(lines)} lines) and {a.words}")
