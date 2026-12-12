// Clothing is flat print on the boxes: canvas textures for the torso front, torso sides/back, sleeves and legs.
import * as THREE from "three";
import { drawFace, EXPRESSIONS, faceKey, styleKey, type FaceOpts, type FaceStyle } from "./faces";

type Print = { print?: "star" | "heart" | "bolt" | "snowflake" | "drop" | "flame" | "number" | "smiley" | "stripe"; printColor?: string; number?: string; yoke?: string };
export type TorsoPrint =
  | ({ kind: "plain"; color: string } & Print)
  | ({ kind: "hoodie"; color: string; trim?: string } & Print)
  | ({ kind: "tee"; color: string } & Print)
  | ({ kind: "jacket"; color: string; inner: string; trim?: string } & Print)
  | { kind: "jersey"; color: string; trim: string; number?: string; yoke?: string }
  | { kind: "varsity"; color: string; strip: string; trim?: string } // open jacket over a tee: strip = tee colour
  | { kind: "stripes"; color: string; color2: string; bands?: number }
  | { kind: "plaid"; color: string; color2: string }
  | { kind: "coat"; color: string; trim: string }; // buttoned, belted coat with a collar and pockets: trim = buttons, belt, seams

export type Outfit = {
  torso: TorsoPrint;
  sleeves?: { color: string; length?: number; cuff?: string; stripe?: string }; // length 0..1 of the arm covered (default 1); cuff = varsity-style striped cuff colour
  legs: { color: string; length?: number; shoes?: string; sole?: string; belt?: string }; // length < 1 = shorts (rest is skin)
};

const shade = (hex: string, k: number) => {   // k < 1 darker, > 1 lighter
  const n = parseInt(hex.slice(1), 16), c = [(n >> 16) & 255, (n >> 8) & 255, n & 255].map((v) => Math.round(k < 1 ? v * k : v + (255 - v) * (k - 1)));
  return `rgb(${c[0]},${c[1]},${c[2]})`;
};

/** a flat printed graphic centred at (u, v) with size r (fractions of the canvas side S) */
const drawPrint = (g: CanvasRenderingContext2D, S: number, kind: string, col: string, u: number, v: number, r: number, num = "1") => {
  const P = (x: number) => x * S;
  g.save(); g.fillStyle = col; g.strokeStyle = col; g.lineJoin = "round"; g.lineCap = "round";
  const poly = (pts: [number, number][]) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(P(u + x * r), P(v + y * r)) : g.moveTo(P(u + x * r), P(v + y * r)))); g.closePath(); g.fill(); };
  switch (kind) {
    case "star": poly(Array.from({ length: 10 }, (_, i) => { const a = -Math.PI / 2 + (i * Math.PI) / 5, rr = i % 2 ? 0.42 : 1; return [Math.cos(a) * rr, Math.sin(a) * rr] as [number, number]; })); break;
    case "heart": g.beginPath(); g.moveTo(P(u), P(v + 0.85 * r));
      g.bezierCurveTo(P(u - 1.2 * r), P(v - 0.1 * r), P(u - 0.6 * r), P(v - 1.0 * r), P(u), P(v - 0.35 * r));
      g.bezierCurveTo(P(u + 0.6 * r), P(v - 1.0 * r), P(u + 1.2 * r), P(v - 0.1 * r), P(u), P(v + 0.85 * r)); g.fill(); break;
    case "bolt": poly([[0.15, -1], [-0.55, 0.1], [-0.05, 0.1], [-0.2, 1], [0.55, -0.15], [0.05, -0.15], [0.3, -1]]); break;
    case "drop": g.beginPath(); g.moveTo(P(u), P(v - r)); g.quadraticCurveTo(P(u + 0.75 * r), P(v + 0.05 * r), P(u + 0.6 * r), P(v + 0.45 * r));
      g.arc(P(u), P(v + 0.4 * r), P(0.6 * r), 0.1, Math.PI - 0.1); g.quadraticCurveTo(P(u - 0.75 * r), P(v + 0.05 * r), P(u), P(v - r)); g.fill();
      g.fillStyle = "rgba(255,255,255,0.55)"; g.beginPath(); g.ellipse(P(u - 0.22 * r), P(v + 0.3 * r), P(0.12 * r), P(0.22 * r), 0.3, 0, Math.PI * 2); g.fill(); break;
    case "flame": g.beginPath(); g.moveTo(P(u), P(v - r)); g.bezierCurveTo(P(u + 0.9 * r), P(v - 0.2 * r), P(u + 0.8 * r), P(v + r), P(u), P(v + r));
      g.bezierCurveTo(P(u - 0.8 * r), P(v + r), P(u - 0.9 * r), P(v - 0.1 * r), P(u - 0.25 * r), P(v - 0.45 * r)); g.quadraticCurveTo(P(u - 0.1 * r), P(v - 0.1 * r), P(u), P(v - r)); g.fill(); break;
    case "snowflake": g.lineWidth = r * S * 0.16;
      for (let k = 0; k < 6; k++) { const a = (k * Math.PI) / 3, c = Math.cos(a), s = Math.sin(a);
        g.beginPath(); g.moveTo(P(u), P(v)); g.lineTo(P(u + c * r), P(v + s * r)); g.stroke();
        for (const t of [0.55]) { const bx = u + c * r * t, by = v + s * r * t; for (const d of [-0.6, 0.6]) { g.beginPath(); g.moveTo(P(bx), P(by)); g.lineTo(P(bx + Math.cos(a + d) * r * 0.3), P(by + Math.sin(a + d) * r * 0.3)); g.stroke(); } } }
      break;
    case "smiley": g.beginPath(); g.arc(P(u), P(v), P(r), 0, Math.PI * 2); g.fill(); g.fillStyle = "rgba(0,0,0,0.75)";
      for (const sx of [-0.35, 0.35]) { g.beginPath(); g.ellipse(P(u + sx * r), P(v - 0.25 * r), P(0.1 * r), P(0.18 * r), 0, 0, Math.PI * 2); g.fill(); }
      g.strokeStyle = "rgba(0,0,0,0.75)"; g.lineWidth = r * S * 0.12; g.beginPath(); g.arc(P(u), P(v + 0.05 * r), P(0.55 * r), 0.2 * Math.PI, 0.8 * Math.PI); g.stroke(); break;
    case "number": g.font = `900 ${Math.round(r * S * 2.1)}px "Arial Black", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
      g.lineWidth = r * S * 0.18; g.strokeStyle = "rgba(0,0,0,0.35)"; g.strokeText(num, P(u), P(v + 0.06 * r)); g.fillText(num, P(u), P(v + 0.06 * r)); break;
    case "stripe": g.fillRect(0, P(v - 0.25 * r), S, P(0.5 * r)); break;
  }
  g.restore();
};

const cache = new Map<string, THREE.Texture>();
const tex = (key: string, w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => {
  let t = cache.get(key);
  if (!t) {
    const c = document.createElement("canvas");
    c.width = w; c.height = h;
    draw(c.getContext("2d")!);
    t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 8;
    cache.set(key, t);
  }
  return t;
};

const hem = (g: CanvasRenderingContext2D, S: number, trim: string, u0 = 0, u1 = 1) => {
  g.fillStyle = trim;
  g.fillRect(u0 * S, 0.935 * S, (u1 - u0) * S, 0.012 * S);
  g.fillRect(u0 * S, 0.968 * S, (u1 - u0) * S, 0.012 * S);
};

const body = (g: CanvasRenderingContext2D, S: number, p: TorsoPrint) => {
  g.fillStyle = p.color; g.fillRect(0, 0, S, S);
  if (p.kind === "stripes") {
    const n = p.bands ?? 7; g.fillStyle = p.color2;
    for (let i = 0; i < n; i++) g.fillRect(0, ((i * 2 + 1) / (n * 2)) * S, S, S / (n * 2));
  }
  if (p.kind === "plaid") {
    g.fillStyle = p.color2; g.globalAlpha = 0.55;
    for (let i = 0; i < 4; i++) { g.fillRect(((i * 2 + 1) / 8) * S, 0, S / 8, S); g.fillRect(0, ((i * 2 + 1) / 8) * S, S, S / 8); }
    g.globalAlpha = 1;
  }
};

/** torso front (2x2 studs). Varsity layout measured on the reference hero (report B 1.6). */
export const torsoFront = (p: TorsoPrint) =>
  tex("tf2" + JSON.stringify(p), 512, 512, (g) => {
    const S = 512;
    body(g, S, p);
    // a contrasting shoulder panel (yoke) across the top, with a stitched lower edge
    const yoke = "yoke" in p ? p.yoke : undefined;
    if (yoke) { g.fillStyle = yoke; g.beginPath(); g.moveTo(0, 0); g.lineTo(S, 0); g.lineTo(S, 0.17 * S); g.quadraticCurveTo(0.5 * S, 0.25 * S, 0, 0.17 * S); g.closePath(); g.fill(); }
    fabric(g, S, S, p.color, 0, 0.1);
    if (yoke) { g.save(); g.strokeStyle = shade(yoke, 0.7); g.lineWidth = 3; g.setLineDash([10, 7]); g.beginPath(); g.moveTo(0, 0.185 * S); g.quadraticCurveTo(0.5 * S, 0.265 * S, S, 0.185 * S); g.stroke(); g.restore(); }
    // shoulder seams where the sleeves join, and a stitched hem
    stitch(g, 0.02 * S, 0.0, 0.1 * S, 0.3 * S, shade(p.color, 0.68)); stitch(g, 0.98 * S, 0.0, 0.9 * S, 0.3 * S, shade(p.color, 0.68));
    stitch(g, 0, 0.885 * S, S, 0.885 * S, shade(p.color, 0.7));
    // a few soft folds at the waist
    g.save(); g.strokeStyle = shade(p.color, 0.78); g.lineWidth = 5; g.lineCap = "round";
    for (const [u, v, w] of [[0.24, 0.8, 0.14], [0.74, 0.82, 0.12], [0.5, 0.84, 0.1]]) { g.beginPath(); g.moveTo((u - w) * S, v * S); g.quadraticCurveTo(u * S, (v + 0.025) * S, (u + w) * S, (v - 0.01) * S); g.stroke(); }
    g.restore();
    if (p.kind === "varsity") {
      const trim = p.trim ?? "#f2efec";
      g.fillStyle = p.strip; g.fillRect(0.38 * S, 0, 0.205 * S, S);
      g.fillStyle = trim;
      for (const v of [0.09, 0.27, 0.45, 0.62, 0.79, 0.96]) { g.beginPath(); g.arc(0.36 * S, v * S, 0.015 * S, 0, Math.PI * 2); g.fill(); }
      for (const [u, lean] of [[0.17, 1], [0.87, -1]] as const) {
        g.save(); g.translate(u * S, 0.72 * S); g.rotate((lean * 6 * Math.PI) / 180); g.fillRect(-0.01 * S, -0.15 * S, 0.02 * S, 0.3 * S); g.restore();
      }
      hem(g, S, trim, 0, 0.33); hem(g, S, trim, 0.64, 1);
    }
    const pc = "printColor" in p && p.printColor ? p.printColor : "#ffffff";
    if (p.kind === "plain" && p.print) drawPrint(g, S, p.print, pc, 0.5, 0.45, 0.2, p.number);
    if (p.kind === "tee") {
      g.fillStyle = shade(p.color, 0.78); g.beginPath(); g.ellipse(0.5 * S, 0, 0.17 * S, 0.1 * S, 0, 0, Math.PI); g.fill();            // collar
      g.fillStyle = shade(p.color, 1.12); g.beginPath(); g.ellipse(0.5 * S, 0, 0.13 * S, 0.065 * S, 0, 0, Math.PI); g.fill();
      g.fillStyle = shade(p.color, 0.88); g.fillRect(0, 0.95 * S, S, 0.05 * S);                                                    // hem
      if (p.print) drawPrint(g, S, p.print, pc, 0.5, 0.48, 0.22, p.number);
    }
    if (p.kind === "hoodie") {
      const tr = p.trim ?? "#f2f2f2", dk = shade(p.color, 0.8);
      g.fillStyle = dk; g.beginPath(); g.moveTo(0.22 * S, 0); g.quadraticCurveTo(0.5 * S, 0.3 * S, 0.78 * S, 0); g.closePath(); g.fill();   // hood opening
      g.fillStyle = shade(p.color, 0.62); g.beginPath(); g.moveTo(0.32 * S, 0); g.quadraticCurveTo(0.5 * S, 0.18 * S, 0.68 * S, 0); g.closePath(); g.fill();
      g.strokeStyle = tr; g.lineWidth = 0.022 * S; g.lineCap = "round";                                                           // drawstrings
      for (const [u0, u1] of [[0.42, 0.4], [0.58, 0.6]]) { g.beginPath(); g.moveTo(u0 * S, 0.17 * S); g.lineTo(u1 * S, 0.38 * S); g.stroke(); g.fillStyle = tr; g.beginPath(); g.arc(u1 * S, 0.39 * S, 0.018 * S, 0, Math.PI * 2); g.fill(); }
      if (p.print) drawPrint(g, S, p.print, pc, 0.5, 0.5, 0.15, p.number);
      g.fillStyle = dk; g.beginPath(); g.moveTo(0.22 * S, 0.66 * S); g.lineTo(0.78 * S, 0.66 * S); g.lineTo(0.86 * S, 0.88 * S); g.lineTo(0.14 * S, 0.88 * S); g.closePath(); g.fill();   // kangaroo pocket
      g.fillStyle = p.color; g.beginPath(); g.moveTo(0.25 * S, 0.685 * S); g.lineTo(0.75 * S, 0.685 * S); g.lineTo(0.81 * S, 0.86 * S); g.lineTo(0.19 * S, 0.86 * S); g.closePath(); g.fill();
      g.fillStyle = shade(p.color, 0.72); g.fillRect(0, 0.92 * S, S, 0.08 * S);                                                     // ribbed hem
      g.fillStyle = shade(p.color, 0.62); for (let k = 0; k < 24; k++) g.fillRect((k / 24) * S, 0.925 * S, 0.008 * S, 0.07 * S);
    }
    if (p.kind === "jacket") {
      const tr = p.trim ?? shade(p.color, 0.7);
      g.fillStyle = p.inner; g.fillRect(0.32 * S, 0, 0.36 * S, S);                                                                 // the tee between the panels
      if (p.print) drawPrint(g, S, p.print, pc, 0.5, 0.42, 0.13, p.number);
      g.fillStyle = shade(p.color, 0.85); for (const [a, b] of [[0.18, 0.32], [0.68, 0.82]]) { g.beginPath(); g.moveTo(a * S, 0); g.lineTo(b * S, 0); g.lineTo(b * S, 0.28 * S); g.closePath(); g.fill(); }   // collar
      g.fillStyle = tr; g.fillRect(0.31 * S, 0, 0.018 * S, S); g.fillRect(0.672 * S, 0, 0.018 * S, S);                           // zip edges
      g.fillStyle = shade(p.color, 0.75); g.fillRect(0.06 * S, 0.62 * S, 0.18 * S, 0.02 * S); g.fillRect(0.76 * S, 0.62 * S, 0.18 * S, 0.02 * S);   // pocket slits
      g.fillStyle = tr; g.fillRect(0, 0.93 * S, 0.32 * S, 0.07 * S); g.fillRect(0.68 * S, 0.93 * S, 0.32 * S, 0.07 * S);
    }
    if (p.kind === "jersey") {
      g.fillStyle = p.trim; g.fillRect(0, 0, 0.16 * S, 0.3 * S); g.fillRect(0.84 * S, 0, 0.16 * S, 0.3 * S);                       // shoulder panels
      g.beginPath(); g.moveTo(0.34 * S, 0); g.lineTo(0.5 * S, 0.17 * S); g.lineTo(0.66 * S, 0); g.closePath(); g.fill();            // V collar
      g.fillStyle = p.color; g.beginPath(); g.moveTo(0.39 * S, 0); g.lineTo(0.5 * S, 0.11 * S); g.lineTo(0.61 * S, 0); g.closePath(); g.fill();
      g.fillStyle = p.trim; g.fillRect(0, 0.9 * S, S, 0.035 * S);
      drawPrint(g, S, "number", p.trim, 0.5, 0.55, 0.22, p.number ?? "1");
    }
    if (p.kind === "coat") {
      const dark = "rgba(0,0,0,0.28)", light = "rgba(255,255,255,0.16)";
      g.fillStyle = light; g.beginPath(); g.moveTo(0.5 * S, 0.3 * S); g.lineTo(0.2 * S, 0); g.lineTo(0.5 * S, 0); g.closePath(); g.fill();        // collar, two lapels
      g.beginPath(); g.moveTo(0.5 * S, 0.3 * S); g.lineTo(0.8 * S, 0); g.lineTo(0.5 * S, 0); g.closePath(); g.fill();
      g.strokeStyle = dark; g.lineWidth = 0.014 * S; g.beginPath(); g.moveTo(0.2 * S, 0); g.lineTo(0.5 * S, 0.3 * S); g.lineTo(0.8 * S, 0); g.stroke();
      g.beginPath(); g.moveTo(0.5 * S, 0.3 * S); g.lineTo(0.5 * S, S); g.stroke();                                                                   // front seam
      g.fillStyle = p.trim; for (const v of [0.4, 0.52, 0.76, 0.88]) { g.beginPath(); g.arc(0.56 * S, v * S, 0.024 * S, 0, Math.PI * 2); g.fill(); } // buttons
      g.fillStyle = dark; g.fillRect(0, 0.6 * S, S, 0.085 * S);                                                                                       // belt
      g.fillStyle = p.trim; g.fillRect(0.44 * S, 0.59 * S, 0.12 * S, 0.105 * S); g.fillStyle = p.color; g.fillRect(0.465 * S, 0.615 * S, 0.07 * S, 0.055 * S);
      g.strokeStyle = dark; for (const u of [0.1, 0.68]) g.strokeRect(u * S, 0.76 * S, 0.22 * S, 0.16 * S);                                           // pockets
      g.fillStyle = light; for (const u of [0.1, 0.68]) g.fillRect(u * S, 0.76 * S, 0.22 * S, 0.045 * S);
    }
  });

export const torsoSide = (p: TorsoPrint) =>
  tex("ts2" + JSON.stringify(p), 256, 256, (g) => {
    body(g, 256, p);
    if ("yoke" in p && p.yoke) { g.fillStyle = p.yoke; g.fillRect(0, 0, 256, 0.17 * 256); }
    fabric(g, 256, 256, p.color, 0, 0.14);
    stitch(g, 128, 0, 128, 256, shade(p.color, 0.7));                                             // side seam
    if (p.kind === "varsity") hem(g, 256, p.trim ?? "#f2efec");
    if (p.kind === "coat") { g.fillStyle = "rgba(0,0,0,0.28)"; g.fillRect(0, 0.6 * 256, 256, 0.085 * 256); }
    if (p.kind === "hoodie") { g.fillStyle = shade(p.color, 0.72); g.fillRect(0, 0.92 * 256, 256, 0.08 * 256); }
    if (p.kind === "jersey") { g.fillStyle = p.trim; g.fillRect(0, 0, 256, 0.12 * 256); g.fillRect(0, 0.9 * 256, 256, 0.035 * 256); if (p.number) drawPrint(g, 256, "number", p.trim, 0.5, 0.55, 0.26, p.number); }
    if (p.kind === "jacket") { g.fillStyle = p.trim ?? shade(p.color, 0.7); g.fillRect(0, 0.93 * 256, 256, 0.07 * 256); }
  });

/** one arm side face (1x2 studs, v = 0 at the shoulder) */
export const armSide = (o: Outfit, skin: string) => {
  const s = o.sleeves ?? { color: o.torso.color };
  return tex("as2" + JSON.stringify(s) + skin, 256, 512, (g) => {
    const W = 256, H = 512, len = s.length ?? 1;
    g.fillStyle = skin; g.fillRect(0, 0, W, H);
    g.fillStyle = s.color; g.fillRect(0, 0, W, H * len);
    fabric(g, W, H * len, s.color, 0, 0.1);
    if (s.stripe && len > 0.3) for (const v of [0.16, 0.24]) { g.fillStyle = s.stripe; g.fillRect(0, H * v, W, H * 0.035); }   // sporty bands on the upper arm
    if (len > 0.7) folds(g, W, H * 0.5, 0.75, s.color);                                         // creases at the elbow
    g.fillStyle = shade(s.color, 0.8); g.fillRect(0, H * len - 8, W, 8);                         // hem of the sleeve
    if (len < 1) { stitch(g, 0, H * len - 16, W, H * len - 16, shade(s.color, 0.65)); }
    if (s.cuff) {
      g.fillStyle = s.cuff; g.fillRect(0, H * 0.86, W, H * 0.14);
      ribs(g, 0, H * 0.86, W, H * 0.14, shade(s.cuff, 0.82));
      g.fillStyle = s.color; g.fillRect(0, H * 0.905, W, 7); g.fillRect(0, H * 0.95, W, 7);
    }
  });
};

/** one leg side face (1x2 studs, v = 0 at the hip) */
export const legSide = (o: Outfit, skin: string) =>
  tex("ls2" + JSON.stringify(o.legs) + skin, 256, 512, (g) => {
    const W = 256, H = 512, len = o.legs.length ?? 1;
    g.fillStyle = skin; g.fillRect(0, 0, W, H);
    g.fillStyle = o.legs.color; g.fillRect(0, 0, W, H * len);
    fabric(g, W, H * len, o.legs.color, 0, 0.12);
    stitch(g, W * 0.5, 6, W * 0.5, H * len - 10, shade(o.legs.color, 0.68));                    // the outer seam
    g.strokeStyle = shade(o.legs.color, 0.7); g.lineWidth = 4; g.beginPath(); g.arc(W * 0.92, H * 0.02, W * 0.42, Math.PI * 0.55, Math.PI * 0.95); g.stroke();   // pocket opening
    if (len > 0.75) folds(g, W, H * 0.56, 0.6, o.legs.color);                                    // creases behind the knee
    if (o.legs.belt) { g.fillStyle = o.legs.belt; g.fillRect(0, 0, W, H * 0.055); g.fillStyle = "rgba(255,255,255,0.18)"; g.fillRect(0, 0, W, 4); }
    g.fillStyle = shade(o.legs.color, 0.78); g.fillRect(0, H * len - 10, W, 10);                 // hem
    // the shoe band under the 3D sneaker (seen only between the sneaker and the trouser)
    g.fillStyle = o.legs.shoes ?? "#0c0a0e"; g.fillRect(0, H * 0.9, W, H * 0.1);
  });

/** woven fabric: fine noise, light from above, darker toward the box edges (the parts read as cloth, not plastic) */
const fabric = (g: CanvasRenderingContext2D, W: number, H: number, color: string, y0 = 0, edge = 0.12) => {
  let seed = [...color].reduce((a, c) => a * 31 + c.charCodeAt(0), 7) % 2147483647 || 7;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < (W * H) / 90; i++) {
    g.fillStyle = rnd() < 0.5 ? "rgba(0,0,0,0.05)" : "rgba(255,255,255,0.05)";
    g.fillRect(rnd() * W, y0 + rnd() * H, 2 + rnd() * 3, 1.5);
  }
  const v = g.createLinearGradient(0, y0, 0, y0 + H); v.addColorStop(0, "rgba(255,255,255,0.08)"); v.addColorStop(0.6, "rgba(0,0,0,0)"); v.addColorStop(1, "rgba(0,0,0,0.14)");
  g.fillStyle = v; g.fillRect(0, y0, W, H);
  for (const [x0, x1] of [[0, W * edge], [W, W * (1 - edge)]]) {
    const h = g.createLinearGradient(x0, 0, x1, 0); h.addColorStop(0, "rgba(0,0,0,0.16)"); h.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = h; g.fillRect(Math.min(x0, x1), y0, Math.abs(x1 - x0), H);
  }
};
/** a dashed stitch line */
const stitch = (g: CanvasRenderingContext2D, x0: number, y0: number, x1: number, y1: number, col: string) => {
  g.save(); g.strokeStyle = col; g.lineWidth = 3; g.setLineDash([10, 7]); g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); g.restore();
};
/** a few soft creases around a joint */
const folds = (g: CanvasRenderingContext2D, W: number, y: number, k: number, col: string) => {
  g.save(); g.lineCap = "round";
  for (const [dx, dy, w] of [[0.3, -0.03, 0.5], [0.6, 0.0, 0.42], [0.42, 0.035, 0.36]]) {
    g.strokeStyle = shade(col, 0.72); g.lineWidth = 5 * k; g.beginPath(); g.moveTo(W * (dx - w / 2), y + dy * W * 2); g.quadraticCurveTo(W * dx, y + dy * W * 2 + 10 * k, W * (dx + w / 2), y + dy * W * 2); g.stroke();
    g.strokeStyle = "rgba(255,255,255,0.18)"; g.lineWidth = 3 * k; g.beginPath(); g.moveTo(W * (dx - w / 2), y + dy * W * 2 + 6); g.quadraticCurveTo(W * dx, y + dy * W * 2 + 16 * k, W * (dx + w / 2), y + dy * W * 2 + 6); g.stroke();
  }
  g.restore();
};
/** knitted rib lines (cuffs, hems) */
const ribs = (g: CanvasRenderingContext2D, x: number, y: number, w: number, h: number, col: string) => {
  g.fillStyle = col; for (let k = 0; k < w; k += 10) g.fillRect(x + k, y, 3, h);
};

/**
 * Head texture: wraps the full 360 degrees (u = 0.5 is the front), skin colour with the face decal projected onto the
 * front half so that it looks like the flat drawing when seen from the front (x_projected = sin(angle)).
 */
export const headTexture = (skin: string, expression: string, opts?: FaceOpts, style?: FaceStyle) =>
  tex("hd" + skin + faceKey(expression, opts) + styleKey(style), 1024, 512, (g) => {
    const spec = EXPRESSIONS[expression];
    if (!spec) throw new Error(`unknown expression "${expression}". Known: ${Object.keys(EXPRESSIONS).join(", ")}`);
    g.fillStyle = skin; g.fillRect(0, 0, 1024, 512);
    // depth painted into the skin: darker toward the sides and back, a shadow under the hairline and under the chin
    for (let x = 0; x < 1024; x += 4) { const ang = Math.abs((x / 1024 - 0.5) * Math.PI * 2), k = Math.min(1, Math.max(0, (ang - 0.75) / 1.3)); g.fillStyle = `rgba(70,30,22,${(0.3 * k * k).toFixed(3)})`; g.fillRect(x, 0, 4, 512); }
    const top = g.createLinearGradient(0, 0, 0, 150); top.addColorStop(0, "rgba(60,25,18,0.34)"); top.addColorStop(1, "rgba(60,25,18,0)"); g.fillStyle = top; g.fillRect(0, 0, 1024, 150);
    const chin = g.createLinearGradient(0, 430, 0, 512); chin.addColorStop(0, "rgba(60,25,18,0)"); chin.addColorStop(1, "rgba(60,25,18,0.36)"); g.fillStyle = chin; g.fillRect(0, 430, 1024, 82);
    const F = 512, face = document.createElement("canvas");
    face.width = face.height = F;
    drawFace(face.getContext("2d")!, F, spec, opts, style);
    // columns covering angles -80..80 degrees around the front
    for (let x = 0; x < 1024; x++) {
      const ang = (x / 1024 - 0.5) * Math.PI * 2;
      if (Math.abs(ang) > 1.4) continue;
      const sx = (0.5 + Math.sin(ang) / 2) * F;
      g.drawImage(face, sx, 0, 1, F, x, 0, 1, 512);
    }
  });
