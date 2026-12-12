"""Thumbnail / cover for YouTube Shorts, Facebook Reels and TikTok (rule in CLAUDE.md, "Thumbnails").

    .venv/Scripts/python scripts/make_thumb.py vn/<slug> --pick      # contact sheet of every shot (from out/vn/<episode folder>/<slug>.mp4)
    .venv/Scripts/python scripts/make_thumb.py vn/<slug> --at <seconds> --line "TỚ THẤY THANH MÁU" --line "CỦA MỌI NGƯỜI?!" [--tag "NGÀY KÌ LẠ 16"] [--top 0.57]

Renders one clean frame of the reel (no burned-in captions) with the hook text in the band every platform shows
(y 57-80 %, over the body, never a face), writes <slug>_thumb.jpg and <slug>_thumb_check.jpg in the episode folder
out/<channel>/<YYYY-MM-DD>-tap<NN>-<slug>/ (found automatically, or give --out) (the cover next to its TikTok 3:4,
Facebook 4:5 and YouTube-shelf crops) so the placement can be checked by eye before uploading.
"""
import argparse, json, pathlib, subprocess, sys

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


def ffmpeg() -> str:
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("project", help="<channel>/<slug>, e.g. vn/health-bars")
    ap.add_argument("--out", default=None, help="episode folder (default: the one out/<channel>/*-tap*-<slug>)")
    ap.add_argument("--pick", action="store_true", help="write out/<project>_thumb_pick.jpg: one frame per shot, text band outlined")
    ap.add_argument("--at", type=float, help="time in the video, seconds: pick a frame with the hero's face in the upper part and the strange thing visible")
    ap.add_argument("--line", action="append", help="1-2 short lines, the last one is the punch (yellow)")
    ap.add_argument("--color", action="append", default=[], help="optional colour per line, e.g. #7DFF6A")
    ap.add_argument("--tag", default=None)
    ap.add_argument("--top", type=float, default=0.57)
    a = ap.parse_args()
    if a.pick:
        return pick(a.project, episode_dir(a.project, a.out))
    if a.at is None or not a.line:
        sys.exit("give --at and --line (or --pick)")
    if len(a.line) > 2:
        sys.exit("use at most two lines")

    proj = ROOT / "projects" / a.project
    final = json.loads((proj / "final.json").read_text(encoding="utf-8"))
    shots = final["shots"]
    fps = shots.get("fps", 30)
    total = sum(s["frames"] for s in shots["shots"])
    frame = min(total - 1, max(0, round(a.at * fps)))
    lines = [{"text": t, **({"color": a.color[i]} if i < len(a.color) else {})} for i, t in enumerate(a.line)]
    props = {"shots": shots, "lines": lines, "top": a.top, **({"tag": a.tag} if a.tag else {})}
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
    """One frame per shot (at 60 % of the shot), labelled with its time, the text band (57-80 %) outlined in yellow.
    Choose a frame where the hero's face and the strange thing are ABOVE the yellow box (no face inside it)."""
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
    font = r"fontfile='C:/Windows/Fonts/segoeuib.ttf'"
    for i, ts in enumerate(times):
        vf = (f"scale=180:320,drawbox=x=2:y=320*0.57:w=176:h=320*0.23:color=yellow@0.9:t=2,"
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
