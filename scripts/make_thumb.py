"""Thumbnail / cover for YouTube Shorts, Facebook Reels and TikTok (rule in CLAUDE.md, "Thumbnails").

    .venv/Scripts/python scripts/make_thumb.py vn/<slug> --pick      # contact sheet of every shot (from out/vn/<episode folder>/<slug>.mp4)
    .venv/Scripts/python scripts/make_thumb.py vn/<slug> --at <seconds> --line "VUA BÃO" --line "ĐÒI LẠI" --line "SÉT?!" [--split]

Big text (owner, 2026-12-12): 1-3 short lines of 1-3 words; each line is measured with the real font and blown up to fill
~92 % of the width (max 150 px, the last "punch" line 175 px, yellow, tilted -3 deg). Lines below 110 px get a warning:
split them. Layout: one or two lines go in the BOTTOM band (52-80 %, over the body); with three lines, or --split, the
first line goes in the TOP band (13-29 %, above the heads). Never over a face. Writes <slug>_thumb.jpg and <slug>_thumb_check.jpg in the episode folder
out/<channel>/<YYYY-MM-DD>-tap<NN>-<slug>/ (found automatically, or give --out) (the cover next to its TikTok 3:4,
Facebook 4:5 and YouTube-shelf crops) so the placement can be checked by eye before uploading.
"""
import argparse, json, pathlib, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")   # Vietnamese and Japanese in the console output

ROOT = pathlib.Path(__file__).resolve().parent.parent


def episode_dir(project: str, given: str | None) -> pathlib.Path:
    """project = "<channel>/<slug>" (folder under projects/); its outputs live in out/<channel>/<date>-tap<NN>-<slug>/"""
    if given:
        d = (ROOT / given) if not pathlib.Path(given).is_absolute() else pathlib.Path(given)
        d.mkdir(parents=True, exist_ok=True); return d
    ch, slug = pathlib.PurePosixPath(project).parent.as_posix(), pathlib.PurePosixPath(project).name
    hits = sorted((ROOT / "out" / ch).glob(f"*-tap*-{slug}"))
    if len(hits) != 1:
        sys.exit(f"found {len(hits)} episode folders out/{ch}/*-tap*-{slug}; create it first or pass --out")
    return hits[0]


# channel -> (CSS font-family, font file for measuring, CSS weight)
FONTS = {"vn": ('"Segoe UI Black", "Segoe UI", Arial, sans-serif', "C:/Windows/Fonts/seguibl.ttf", 900),
         "jp": ('"Yu Gothic", "YuGothic", "Meiryo", sans-serif', "C:/Windows/Fonts/YuGothB.ttc", 700)}
W, H = 720, 1280
MAX_W = 0.92 * W          # text fills at most 92 % of the width
MAX_PX, PUNCH_PX, MIN_PX = 150, 175, 110
TOP_BAND, BOTTOM_BAND = (0.13, 0.29), (0.52, 0.80)


def layout(texts: list[str], ch: str, split: bool, tilt: bool):
    """Sizes and places the lines (px at 1280 high, y as a fraction). Returns (lines, shade bands)."""
    from PIL import ImageFont
    f = ImageFont.truetype(FONTS[ch][1], 100)
    step = 1.14 if ch == "vn" else 1.08      # Vietnamese stacked accents need more room between lines
    out = []
    for i, t in enumerate(texts):
        t = t.upper().strip()
        w100 = f.getlength(t) / 100
        cap = PUNCH_PX if i == len(texts) - 1 else MAX_PX
        px = min(cap, MAX_W / (w100 + 0.15))  # + stroke and shadow
        out.append({"text": t, "size": round(px, 1)})
    top = out[:1] if split and len(out) > 1 else []
    bottom = out[len(top):]
    shade = []
    if top:
        l = top[0]
        l["size"] = min(l["size"], (TOP_BAND[1] - TOP_BAND[0]) * H / step)
        l["y"] = TOP_BAND[0] + ((TOP_BAND[1] - TOP_BAND[0]) * H - l["size"] * step) / 2 / H
        shade.append([TOP_BAND[0] - 0.03, TOP_BAND[1] + 0.02])
    room = (BOTTOM_BAND[1] - BOTTOM_BAND[0]) * H
    need = sum(l["size"] * step for l in bottom)
    if need > room:
        k = room / need
        for l in bottom:
            l["size"] = round(l["size"] * k, 1)
        print(f"  note: bottom lines shrunk to {k:.0%} to fit the band; use --split or fewer words")
    y = BOTTOM_BAND[1] * H - sum(l["size"] * step for l in bottom)
    for l in bottom:
        l["y"] = y / H
        y += l["size"] * step
    shade.append([bottom[0]["y"] - 0.04, BOTTOM_BAND[1] + 0.03])
    if tilt:
        out[-1]["tilt"] = -3
    for l in out:
        flag = "" if l["size"] >= MIN_PX else f"   <-- SMALL (< {MIN_PX}px): cut words or split this line"
        print(f"  {l['size']:6.1f}px  y {l['y']:.2f}  {l['text']}{flag}")
    return out, shade


def ffmpeg() -> str:
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("project", help="<channel>/<slug>, e.g. vn/health-bars")
    ap.add_argument("--out", default=None, help="episode folder (default: the one out/<channel>/*-tap*-<slug>)")
    ap.add_argument("--pick", action="store_true", help="write out/<project>_thumb_pick.jpg: one frame per shot, text band outlined")
    ap.add_argument("--at", type=float, help="time in the video, seconds: pick a frame with the hero's face in the upper part and the strange thing visible")
    ap.add_argument("--line", action="append", help="1-3 short lines (1-3 words each), the last one is the punch (yellow)")
    ap.add_argument("--color", action="append", default=[], help="optional colour per line, e.g. #7DFF6A")
    ap.add_argument("--split", action="store_true", help="put the first line in the top band (automatic with three lines)")
    ap.add_argument("--no-tilt", action="store_true", help="keep the punch line straight")
    a = ap.parse_args()
    if a.pick:
        return pick(a.project, episode_dir(a.project, a.out))
    if a.at is None or not a.line:
        sys.exit("give --at and --line (or --pick)")
    if len(a.line) > 3:
        sys.exit("use at most three lines")

    proj = ROOT / "projects" / a.project
    final = json.loads((proj / "final.json").read_text(encoding="utf-8"))
    shots = final["shots"]
    fps = shots.get("fps", 30)
    total = sum(s["frames"] for s in shots["shots"])
    frame = min(total - 1, max(0, round(a.at * fps)))
    ch = pathlib.PurePosixPath(a.project).parts[0]
    lines, shade = layout(a.line, ch, split=a.split or len(a.line) == 3, tilt=not a.no_tilt)
    for i, c in enumerate(a.color[:len(lines)]):
        lines[i]["color"] = c
    props = {"shots": shots, "lines": lines, "shade": shade, "font": FONTS[ch][0], "weight": FONTS[ch][2]}
    pp = proj / "thumb.json"
    pp.write_text(json.dumps(props, ensure_ascii=False), encoding="utf-8")

    out = episode_dir(a.project, a.out)
    slug = pathlib.PurePosixPath(a.project).name
    png = out / f"{slug}_thumb.png"
    jpg = out / f"{slug}_thumb.jpg"
    cmd = ["npx", "remotion", "still", "src/index.ts", "Thumb", str(png.relative_to(ROOT)), f"--props={pp.relative_to(ROOT)}",
           f"--frame={frame}", "--gl=angle", "--timeout=180000"]
    subprocess.run(" ".join(f'"{c}"' if " " in c else c for c in cmd), cwd=ROOT, check=True, shell=True)
    ff = ffmpeg()
    subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(png), "-q:v", "2", str(jpg)], check=True)
    png.unlink(missing_ok=True)

    # check sheet: full cover | TikTok/Instagram grid 3:4 | Facebook feed 4:5 | YouTube shelf (bottom fifth under the title)
    chk = out / f"{slug}_thumb_check.jpg"
    vf = ("[0]split=4[a][b][c][d];"
          "[b]crop=iw:iw*4/3:0:(ih-iw*4/3)/2,scale=720:-1,pad=720:1280:0:(oh-ih)/2:color=0x333333[b2];"
          "[c]crop=iw:iw*5/4:0:(ih-iw*5/4)/2,scale=720:-1,pad=720:1280:0:(oh-ih)/2:color=0x333333[c2];"
          "[d]drawbox=x=0:y=ih*0.8:w=iw:h=ih*0.2:color=black@0.6:t=fill[d2];"
          "[a][b2][c2][d2]hstack=4,scale=1440:-1")
    subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(jpg), "-filter_complex", vf, "-q:v", "3", str(chk)], check=True)
    print(f"frame {frame} -> {jpg.relative_to(ROOT)}  (check: {chk.relative_to(ROOT)})")


def pick(project: str, out: pathlib.Path) -> None:
    """One frame per shot (at 60 % of the shot), labelled with its time, the text bands outlined: bottom 52-80 % in
    yellow, the optional top band 13-29 % in cyan. Choose a frame where the hero's face and the strange thing sit
    between the two boxes (no face inside the yellow box; inside the cyan one only if no top line is used)."""
    final = json.loads((ROOT / "projects" / project / "final.json").read_text(encoding="utf-8"))
    shots = final["shots"]
    fps = shots.get("fps", 30)
    times, t = [], 0
    for s in shots["shots"]:
        times.append((t + s["frames"] * 0.6) / fps)
        t += s["frames"]
    slug = pathlib.PurePosixPath(project).name
    video = out / f"{slug}.mp4"
    tmp = out / f"{slug}_pick"
    tmp.mkdir(exist_ok=True)
    ff = ffmpeg()
    font = r"fontfile='C\:/Windows/Fonts/segoeuib.ttf'"   # the drive colon must be escaped for ffmpeg 9
    for i, ts in enumerate(times):
        vf = (f"scale=180:320,drawbox=x=2:y=320*0.52:w=176:h=320*0.28:color=yellow@0.9:t=2,"
              f"drawbox=x=2:y=320*0.13:w=176:h=320*0.16:color=cyan@0.7:t=1,"
              f"drawtext={font}:text='{ts:.1f}s':fontsize=22:fontcolor=white:borderw=3:bordercolor=black:x=6:y=6")
        subprocess.run([ff, "-y", "-loglevel", "error", "-ss", f"{ts:.2f}", "-i", str(video), "-frames:v", "1", "-vf", vf,
                        str(tmp / f"{i:03d}.jpg")], check=True)
    cols = 10
    rows = (len(times) + cols - 1) // cols
    sheet = out / f"{slug}_thumb_pick.jpg"
    subprocess.run([ff, "-y", "-loglevel", "error", "-framerate", "1", "-i", str(tmp / "%03d.jpg"),
                    "-vf", f"tile={cols}x{rows}:padding=4:color=0x222222", "-frames:v", "1", "-q:v", "3", str(sheet)], check=True)
    for f in tmp.glob("*.jpg"):
        f.unlink()
    tmp.rmdir()
    print(f"{len(times)} shots -> {sheet.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
