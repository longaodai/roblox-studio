// Thumbnail / cover for Shorts, Reels and TikTok: one clean frame of the reel (no captions) with the hook text placed
// where every platform shows it.
//   TikTok and Instagram profile grids crop the 9:16 cover to the middle 3:4 (y 160-1120 of 1280);
//   the Facebook feed crops to 4:5 (y 190-1090); the YouTube Shorts shelf lays the title over the bottom fifth (y > ~1000).
//   So the text block lives in the band y 730-1020 (57-80 %), over the body, never over a face: the engine frames faces
//   at about 30-50 % of the height. The episode tag sits top-left at 14 % (inside every crop, above the heads).
// Render with scripts/make_thumb.py, which writes the props and calls `remotion still`.
import React from "react";
import { AbsoluteFill, useVideoConfig } from "remotion";
import { CanvasHost } from "./CanvasHost";

export type ThumbLine = { text: string; color?: string };
export type ThumbProps = {
  shots: Record<string, unknown>;
  lines: ThumbLine[]; // 1-2 short lines, ALL CAPS reads best; the second line is the punch (accent colour)
  tag?: string; // small series pill top-left, e.g. "NGÀY KÌ LẠ 16"
  top?: number; // top of the text block as a fraction of the height (default 0.57; keep 0.55-0.62)
  scale?: number;
};

const FONT = `"Segoe UI Black", "Segoe UI", Arial, sans-serif`;
// Segoe UI Black capitals average about 0.66 em wide (Vietnamese stacked accents add height, not width)
const fit = (text: string, maxW: number, maxSize: number) => Math.min(maxSize, maxW / Math.max(1, text.length * 0.66));

export const Thumb: React.FC<ThumbProps> = ({ shots, lines, tag, top = 0.57, scale }) => {
  const { width, height } = useVideoConfig();
  const k = height / 1280;
  const maxW = width - 80 * k;
  const y0 = top * height;
  const sizes = lines.map((l, i) => fit(l.text, maxW, (i === lines.length - 1 ? 104 : 80) * k));
  const text: React.CSSProperties = {
    position: "absolute", left: 0, width, textAlign: "center", whiteSpace: "nowrap", fontFamily: FONT, fontWeight: 900,
    lineHeight: 1.18, WebkitTextStroke: `${12 * k}px #000`, paintOrder: "stroke fill", letterSpacing: 0,
    textShadow: `0 ${6 * k}px 0 #000`,
  };
  let y = y0;
  const blocks = lines.map((l, i) => {
    const el = (
      <div key={i} style={{ ...text, top: y, fontSize: sizes[i], color: l.color ?? (i === lines.length - 1 ? "#FFE14A" : "#FFFFFF") }}>
        {l.text}
      </div>
    );
    y += sizes[i] * 1.12;
    return el;
  });
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <CanvasHost program="reel" props={shots} scale={scale} />
      {/* soft darkening behind the text only, so the scene still reads as one picture (no banner) */}
      <div style={{ position: "absolute", left: 0, width, top: y0 - 70 * k, height: y - y0 + 140 * k,
        background: "linear-gradient(rgba(0,0,0,0), rgba(0,0,0,0.55) 25%, rgba(0,0,0,0.55) 75%, rgba(0,0,0,0))" }} />
      {tag ? (
        <div style={{ position: "absolute", top: 0.14 * height, left: 32 * k }}>
          <span style={{ display: "inline-block", padding: `${4 * k}px ${18 * k}px`, borderRadius: 999 * k, background: "#FF3B5C",
            color: "#fff", fontFamily: FONT, fontWeight: 900, fontSize: 34 * k, border: `${4 * k}px solid #000` }}>{tag}</span>
        </div>
      ) : null}
      {blocks}
    </AbsoluteFill>
  );
};
