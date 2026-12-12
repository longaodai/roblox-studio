// Thumbnail / cover for Shorts, Reels and TikTok: one clean frame of the reel (no captions) with BIG hook text placed
// where every platform shows it (rule: channels/<ch>/rules.md, "Thumbnails"; owner 2026-12-12: the text must be big).
//   TikTok and Instagram profile grids crop the 9:16 cover to the middle 3:4 (y 160-1120 of 1280);
//   the Facebook feed crops to 4:5 (y 190-1090); the YouTube Shorts shelf lays the title over the bottom fifth (y > ~1024).
//   Faces sit at about 30-50 % of the height, so text goes in two bands: TOP 13-29 % (above the heads, optional) and
//   BOTTOM 52-80 % (over the body). scripts/make_thumb.py measures every line with the real font and lays them out
//   (size, y, tilt); this component only draws them.
import React from "react";
import { AbsoluteFill, useVideoConfig } from "remotion";
import { CanvasHost } from "./CanvasHost";

export type ThumbLine = {
  text: string;
  color?: string;
  size?: number; // px at 1280 high (set by make_thumb.py)
  y?: number; // top of the line, fraction of the height (set by make_thumb.py)
  tilt?: number; // degrees, the punch line leans a little
};
export type ThumbProps = {
  shots: Record<string, unknown>;
  lines: ThumbLine[];
  font?: string; // CSS font-family (VN: Segoe UI Black; JP: Yu Gothic bold)
  weight?: number;
  shade?: [number, number][]; // bands to darken softly behind the text, [top, bottom] fractions
  tag?: string; // retired series pill (old VN episodes only)
  top?: number; // legacy layout (no sizes given): top of the text block
  scale?: number;
};

const DEFAULT_FONT = `"Segoe UI Black", "Segoe UI", Arial, sans-serif`;
const fit = (text: string, maxW: number, maxSize: number) => Math.min(maxSize, maxW / Math.max(1, text.length * 0.66));

export const Thumb: React.FC<ThumbProps> = ({ shots, lines, font = DEFAULT_FONT, weight = 900, shade, tag, top = 0.57, scale }) => {
  const { width, height } = useVideoConfig();
  const k = height / 1280;
  // legacy layout for old props files without sizes
  let yy = top * height;
  const laid = lines.map((l, i) => {
    if (l.size && l.y !== undefined) return { ...l, px: l.size * k, top: l.y * height };
    const px = fit(l.text, width - 80 * k, (i === lines.length - 1 ? 104 : 80) * k);
    const r = { ...l, px, top: yy };
    yy += px * 1.12;
    return r;
  });
  const bands = shade ?? [[laid[0].top / height - 0.05, (laid[laid.length - 1].top + laid[laid.length - 1].px * 1.1) / height + 0.05]];
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <CanvasHost program="reel" props={shots} scale={scale} />
      {bands.map(([a, b], i) => (
        <div key={`s${i}`} style={{ position: "absolute", left: 0, width, top: a * height, height: (b - a) * height,
          background: "linear-gradient(rgba(0,0,0,0), rgba(0,0,0,0.5) 22%, rgba(0,0,0,0.5) 78%, rgba(0,0,0,0))" }} />
      ))}
      {tag ? (
        <div style={{ position: "absolute", top: 0.14 * height, left: 32 * k }}>
          <span style={{ display: "inline-block", padding: `${4 * k}px ${18 * k}px`, borderRadius: 999 * k, background: "#FF3B5C",
            color: "#fff", fontFamily: DEFAULT_FONT, fontWeight: 900, fontSize: 34 * k, border: `${4 * k}px solid #000` }}>{tag}</span>
        </div>
      ) : null}
      {laid.map((l, i) => (
        <div key={i} style={{
          position: "absolute", left: 0, width, top: l.top, textAlign: "center", whiteSpace: "nowrap",
          fontFamily: font, fontWeight: weight, fontSize: l.px, lineHeight: 1.0, letterSpacing: 0,
          color: l.color ?? (i === laid.length - 1 ? "#FFE14A" : "#FFFFFF"),
          WebkitTextStroke: `${Math.max(8 * k, l.px * 0.13)}px #000`, paintOrder: "stroke fill",
          textShadow: `0 ${l.px * 0.07}px 0 #000, 0 ${l.px * 0.1}px ${l.px * 0.12}px rgba(0,0,0,0.6)`,
          transform: l.tilt ? `rotate(${l.tilt}deg)` : undefined, transformOrigin: "50% 50%",
        }}>{l.text}</div>
      ))}
    </AbsoluteFill>
  );
};
