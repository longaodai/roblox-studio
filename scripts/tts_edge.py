"""Narration from Microsoft Edge's free online voices (edge-tts), saved as a mono 48 kHz WAV.
usage: python tts_edge.py <script.txt> <out.wav> [--voice en-US-AnaNeural] [--rate +10%] [--pitch +0Hz]
Also writes <out>.boundaries.json: the service's own word timings [{"w", "t", "end"}] in seconds.
Only the script text is sent to the service. List voices with:  .venv/Scripts/edge-tts --list-voices"""
import sys, os, json, asyncio, subprocess, argparse
import edge_tts, imageio_ffmpeg

ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("out")
ap.add_argument("--voice", default="en-US-AnaNeural")
ap.add_argument("--rate", default="+0%"); ap.add_argument("--pitch", default="+0Hz")
a = ap.parse_args()

# one line per sentence in the script; join with spaces so the voice reads it as running prose
text = " ".join(l.strip() for l in open(a.script, encoding="utf-8") if l.strip())
mp3 = os.path.splitext(a.out)[0] + ".edge.mp3"

async def main():
    words = []
    com = edge_tts.Communicate(text, a.voice, rate=a.rate, pitch=a.pitch, boundary="WordBoundary")
    with open(mp3, "wb") as f:
        async for c in com.stream():
            if c["type"] == "audio": f.write(c["data"])
            elif c["type"] == "WordBoundary":
                t = c["offset"] / 1e7; words.append({"w": c["text"], "t": round(t, 3), "end": round(t + c["duration"] / 1e7, 3)})
    return words

words = asyncio.run(main())
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", "48000", a.out], check=True)
os.remove(mp3)
json.dump(words, open(a.out + ".boundaries.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
dur = words[-1]["end"] if words else 0
print(f"wrote {a.out}: {a.voice} {a.rate}, {len(words)} word boundaries, speech about {dur:.1f} s")
