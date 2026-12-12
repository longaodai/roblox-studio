// SET — a modern Japanese residential street (住宅街): a narrow asphalt lane with white edge lines and no pavement,
// concrete gutters, block walls and hedges, two-storey houses in pastel colours with tiled hip or gable roofs,
// balconies with laundry, air-conditioner units, utility poles with sagging wires, street lamps, vending machines,
// a corner convenience store, curve mirrors, round trees and a few cherry trees, green hills at the end.
// The lane runs along -Z; x < 0 is the left side. Units are studs; ground is y = 0. `night: true` lights the
// windows, lamps, vending machines and the store; by day they are unlit.
import * as THREE from "three";
import { rng } from "../core/rng";
import { makeCanvas, noiseCanvas, toTexture } from "../tex/textures";

export type JapanStreetParams = {
  seed: number;
  night: boolean;
  /** half-width of the asphalt lane; block walls stand just outside it */
  road: number;
  /** first and last house position along the street */
  z0: number; z1: number;
  /** share of lit windows at night */
  lit: number;
  /** z of the convenience store on the right (null = none), and of vending-machine groups (left side, x < 0, if negative index) */
  store: number | null;
  vending: { z: number; side: "left" | "right" }[];
  /** share of trees that are cherry trees in blossom */
  sakura: number;
  /** colour palettes */
  walls: string[];
  roofs: string[];
  /** a "止まれ" marking and a zebra crossing at this z (null = none) */
  crossing: number | null;
};

export const JAPAN_STREET: JapanStreetParams = {
  seed: 31, night: false, road: 6.2, z0: 14, z1: -230, lit: 0.6, store: -46,
  vending: [{ z: -14, side: "left" }, { z: -88, side: "right" }], sakura: 0.4,
  walls: ["#f4ead2", "#cfe8d8", "#cfe0f2", "#f7d6c2", "#f6f3ee", "#f6e6a8", "#f2d2da", "#d8e8c0", "#e8dcf0"],
  roofs: ["#38506e", "#b65a3e", "#46464e", "#2e6a68", "#6a4c3a", "#8a2f36"],
  crossing: -26,
};

const mat = (color: string, o: Partial<THREE.MeshStandardMaterialParameters> = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.85, ...o });
const box = (w: number, h: number, d: number, m: THREE.Material | THREE.Material[]) => {
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  b.castShadow = true; b.receiveShadow = true;
  return b;
};

/** asphalt with fine speckle, white edge lines, centre unmarked (as on narrow residential lanes) */
const asphaltCanvas = (seed: number) => {
  const c = noiseCanvas({ size: 512, seed, dark: "#3e4146", light: "#5c5f64", baseCells: 30, octaves: 3, contrast: 1.1, grain: 0.5 });
  const ctx = c.getContext("2d")!, r = rng(seed + 7);
  for (let k = 0; k < 1400; k++) { ctx.fillStyle = r() < 0.5 ? "rgba(255,255,255,0.10)" : "rgba(0,0,0,0.12)"; ctx.fillRect(r() * 512, r() * 512, 2, 2); }
  for (let k = 0; k < 6; k++) { // tar seams
    ctx.strokeStyle = "rgba(20,20,22,0.45)"; ctx.lineWidth = 2; ctx.beginPath();
    let x = r() * 512, y = r() * 512; ctx.moveTo(x, y);
    for (let s = 0; s < 6; s++) { x += (r() - 0.5) * 80; y += r() * 60; ctx.lineTo(x, y); }
    ctx.stroke();
  }
  return c;
};

/** 止まれ + a stop line, drawn on a transparent canvas laid on the road */
const markingCanvas = () => {
  const { canvas, ctx } = makeCanvas(512, 1024);
  ctx.fillStyle = "#f4f4f0";
  // canvas top = far end. A driver reads from the near end: 止 nearest, then まれ, then the stop line.
  ctx.fillRect(0, 10, 512, 50); // stop line
  ctx.font = "bold 300px sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.save(); ctx.scale(1, 1.4);
  ctx.fillText("まれ", 256, 330 / 1.4); ctx.fillText("止", 256, 760 / 1.4);
  ctx.restore();
  return canvas;
};

/** a facade: siding panels, framed windows on two floors, a door; plus the matching lit-window mask for night */
const facade = (wall: string, seed: number, cols: number, lit: number, door: boolean) => {
  const S = 256, a = makeCanvas(S), e = makeCanvas(S), r = rng(seed), ctx = a.ctx, ex = e.ctx;
  ctx.fillStyle = wall; ctx.fillRect(0, 0, S, S);
  ex.fillStyle = "#000"; ex.fillRect(0, 0, S, S);
  const base = new THREE.Color(wall);
  for (let y = 0; y < S; y += 8) { // horizontal siding
    ctx.fillStyle = "#" + base.clone().multiplyScalar(0.9 + r() * 0.04).getHexString(); ctx.fillRect(0, y + 6, S, 1.5);
  }
  ctx.fillStyle = "#" + base.clone().multiplyScalar(0.78).getHexString(); ctx.fillRect(0, S * 0.5 - 3, S, 5); // floor band
  ctx.fillStyle = "#6a6a6e"; ctx.fillRect(0, S - 10, S, 10); // concrete footing
  const w = S / cols;
  for (let fl = 0; fl < 2; fl++)
    for (let c = 0; c < cols; c++) {
      if (door && fl === 1 && c === 0) { // front door
        ctx.fillStyle = "#e8e6e0"; ctx.fillRect(c * w + w * 0.25 - 3, S * 0.6 - 3, w * 0.5 + 6, S * 0.4 - 10 + 3);
        ctx.fillStyle = r() < 0.5 ? "#7a5638" : "#3c4a5a"; ctx.fillRect(c * w + w * 0.25, S * 0.6, w * 0.5, S * 0.4 - 10);
        ctx.fillStyle = "#d8c070"; ctx.fillRect(c * w + w * 0.62, S * 0.8, 4, 10);
        continue;
      }
      const ww = w * (0.55 + r() * 0.2), wh = S * (fl === 0 ? 0.24 : 0.22), x = c * w + (w - ww) / 2, y = fl * S * 0.5 + S * 0.13;
      ctx.fillStyle = "#d8dade"; ctx.fillRect(x - 4, y - 4, ww + 8, wh + 8); // aluminium frame
      const on = r() < lit;
      const g = ctx.createLinearGradient(0, y, 0, y + wh);
      g.addColorStop(0, "#8fb4d4"); g.addColorStop(1, "#4a6a8a");
      ctx.fillStyle = g; ctx.fillRect(x, y, ww, wh);
      ctx.fillStyle = "rgba(255,255,255,0.35)"; ctx.fillRect(x + ww * 0.1, y + 2, ww * 0.12, wh - 4); // reflection
      ctx.fillStyle = "#c8cacc"; ctx.fillRect(x + ww / 2 - 1.5, y, 3, wh); // sliding sash
      if (r() < 0.5) { ctx.fillStyle = ["#f2e8c8", "#e8f0f8", "#f4d8d0"][Math.floor(r() * 3)]; ctx.fillRect(x, y, ww * 0.3, wh); } // curtain
      if (on) { ex.fillStyle = ["#ffd9a0", "#fff0d0", "#ffe6b8"][Math.floor(r() * 3)]; ex.fillRect(x, y, ww, wh); }
    }
  return { map: toTexture(a.canvas), emissive: toTexture(e.canvas) };
};

/** gable prism, unit footprint and height, ridge along Z */
const gableGeo = (() => {
  let g: THREE.BufferGeometry | null = null;
  return () => {
    if (g) return g;
    const v = [-0.5, 0, 0.5, 0.5, 0, 0.5, 0, 1, 0.5, -0.5, 0, -0.5, 0.5, 0, -0.5, 0, 1, -0.5];
    g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(v, 3));
    g.setIndex([0, 1, 2, 4, 3, 5, 0, 2, 5, 0, 5, 3, 1, 4, 5, 1, 5, 2]);
    g = g.toNonIndexed(); g.computeVertexNormals();
    return g;
  };
})();

/** roof tiles: rows of dark grooves on the roof colour */
const roofTex = (color: string, seed: number) => {
  const c = noiseCanvas({ size: 128, seed, dark: "#" + new THREE.Color(color).multiplyScalar(0.78).getHexString(), light: color, baseCells: 10, octaves: 2, contrast: 1.2, grain: 0.2 });
  const ctx = c.getContext("2d")!;
  ctx.fillStyle = "rgba(0,0,0,0.28)";
  for (let y = 0; y < 128; y += 10) ctx.fillRect(0, y, 128, 2);
  for (let x = 0; x < 128; x += 8) ctx.fillRect(x, 0, 1, 128);
  return toTexture(c, [3, 3]);
};

const house = (p: JapanStreetParams, r: () => number, i: number, width: number, night: boolean) => {
  const g = new THREE.Group(), depth = 9 + r() * 3, h = 7.2 + r() * 1.2, wall = p.walls[Math.floor(r() * p.walls.length)];
  const f = facade(wall, p.seed * 100 + i, Math.max(2, Math.round(width / 3.6)), night ? p.lit : 0, true);
  const front = new THREE.MeshStandardMaterial({ map: f.map, roughness: 0.8, emissiveMap: f.emissive, emissive: new THREE.Color(night ? "#ffffff" : "#000000"), emissiveIntensity: night ? 1.4 : 0 });
  const side = mat(wall);
  // +x face looks at the street for a left-side house (the group is mirrored for the right side by yaw)
  const body = box(depth, h, width, [front, side, side, side, side, side]);
  body.position.y = h / 2; g.add(body);
  const roofC = p.roofs[Math.floor(r() * p.roofs.length)], rm = new THREE.MeshStandardMaterial({ map: roofTex(roofC, p.seed + i), roughness: 0.7 });
  const rh = 2.4 + r() * 1.2;
  if (r() < 0.5) { // hip roof: a four-sided pyramid stretched over the footprint
    const roof = new THREE.Mesh(new THREE.ConeGeometry(Math.SQRT1_2, 1, 4, 1), rm);
    roof.rotation.y = Math.PI / 4; roof.position.y = 0.5; // unit square base at y = 0
    const holder = new THREE.Group(); holder.add(roof);
    holder.position.y = h; holder.scale.set(depth + 1.6, rh, width + 1.6);
    roof.castShadow = true; g.add(holder);
  } else {
    const roof = new THREE.Mesh(gableGeo(), rm);
    roof.scale.set(depth + 1.4, rh, width + 1.2); roof.position.y = h; roof.castShadow = true;
    if (r() < 0.5) roof.rotation.y = Math.PI / 2, roof.scale.set(width + 1.2, rh, depth + 1.4);
    g.add(roof);
  }
  // eaves board between the floors
  const band = box(depth + 0.6, 0.25, width + 0.6, mat("#" + new THREE.Color(wall).multiplyScalar(0.7).getHexString()));
  band.position.y = h * 0.5; g.add(band);
  // balcony with a white rail on the upper floor, often with laundry
  if (r() < 0.65) {
    const bw = width * (0.4 + r() * 0.3), bz = (r() - 0.5) * (width - bw) * 0.8;
    const floor = box(1.6, 0.2, bw, mat("#b8b8bc")); floor.position.set(depth / 2 + 0.8, h * 0.5 + 0.1, bz); g.add(floor);
    const rail = box(0.12, 1.3, bw, mat(r() < 0.5 ? "#f2f2f0" : "#8a8e94", { metalness: 0.3 })); rail.position.set(depth / 2 + 1.55, h * 0.5 + 0.85, bz); g.add(rail);
    if (r() < 0.7) {
      const pole = box(0.08, 0.08, bw * 0.9, mat("#c8c8cc")); pole.position.set(depth / 2 + 0.9, h * 0.5 + 2.6, bz); g.add(pole);
      const cloth = ["#ffffff", "#f06a6a", "#5aa0e8", "#f6d24a", "#7ad08a", "#f29ac0", "#ffa64a"];
      const n = 2 + Math.floor(r() * 4);
      for (let k = 0; k < n; k++) {
        const t = box(0.06, 0.9 + r() * 0.6, 0.7 + r() * 0.5, mat(cloth[Math.floor(r() * cloth.length)]));
        t.position.set(depth / 2 + 0.9, h * 0.5 + 2.1 - r() * 0.2, bz - bw * 0.4 + (k + 0.5) * (bw * 0.8 / n)); g.add(t);
      }
    }
  }
  // air-conditioner units
  for (let k = 0; k < 1 + Math.floor(r() * 2); k++) {
    const ac = box(0.7, 0.8, 1.2, mat("#eceae4")); ac.position.set(depth / 2 + 0.4, k === 0 ? 0.4 : h * 0.5 + 0.6, (r() - 0.5) * width * 0.8); g.add(ac);
    const fan = new THREE.Mesh(new THREE.CircleGeometry(0.28, 12), mat("#4a4a50")); fan.rotation.y = Math.PI / 2; fan.position.set(ac.position.x + 0.36, ac.position.y, ac.position.z + 0.2); g.add(fan);
  }
  return { g, depth };
};

const blockWall = (len: number, hedge: boolean, r: () => number) => {
  if (hedge) {
    const g = box(1.2, 1.6 + r() * 0.4, len, mat(r() < 0.5 ? "#3f7a3a" : "#4d8a40", { roughness: 1 }));
    g.position.y = g.geometry.parameters.height / 2; return g;
  }
  const c = makeCanvas(128); const ctx = c.ctx;
  ctx.fillStyle = "#b4b2ac"; ctx.fillRect(0, 0, 128, 128);
  ctx.fillStyle = "#8e8c86";
  for (let y = 0; y < 128; y += 32) { ctx.fillRect(0, y, 128, 3); for (let x = (y / 32) % 2 ? 0 : 32; x < 128; x += 64) ctx.fillRect(x, y, 3, 32); }
  const m = new THREE.MeshStandardMaterial({ map: toTexture(c.canvas, [len / 3.2, 1]), roughness: 0.95 });
  const w = box(0.5, 1.7, len, m); w.position.y = 0.85; return w;
};

const tree = (sakura: boolean, r: () => number) => {
  const g = new THREE.Group();
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.32, 3.4, 6), mat("#5a4030")); trunk.position.y = 1.7; trunk.castShadow = true; g.add(trunk);
  const cols = sakura ? ["#f6b8cc", "#f9cad8", "#f2a4bc"] : ["#4f8f3e", "#5fa048", "#3f7a34"];
  for (let k = 0; k < 4; k++) {
    const s = new THREE.Mesh(new THREE.IcosahedronGeometry(1.4 + r() * 0.8, 0), mat(cols[k % 3], { flatShading: true, roughness: 1 }));
    s.position.set((r() - 0.5) * 2.2, 3.8 + r() * 1.4, (r() - 0.5) * 2.2); s.castShadow = true; g.add(s);
  }
  return g;
};

const pole = (night: boolean, lamp: boolean) => {
  const g = new THREE.Group(), conc = mat("#a8a8a4");
  const p = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.24, 12, 8), conc); p.position.y = 6; p.castShadow = true; g.add(p);
  const arm = box(0.2, 0.2, 2.4, mat("#7a7a78")); arm.position.y = 11.2; g.add(arm);
  const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 1.1, 10), mat("#9aa0a4", { metalness: 0.3 })); tr.position.set(0.55, 9.6, 0); g.add(tr);
  const tag = box(0.06, 0.9, 0.36, mat("#2a62b0")); tag.position.set(0.2, 3.2, 0); g.add(tag); // blue address plate
  const stripe = box(0.06, 0.9, 0.36, mat("#e8c832")); stripe.position.set(0.2, 1.6, 0); g.add(stripe); // yellow/black guard
  if (lamp) {
    const la = box(1.6, 0.12, 0.12, mat("#8a8a88")); la.position.set(0.8, 8.2, 0); g.add(la);
    const bulb = box(0.6, 0.18, 0.3, new THREE.MeshStandardMaterial({ color: "#f4f4f0", emissive: new THREE.Color("#fff6e0"), emissiveIntensity: night ? 3 : 0 }));
    bulb.position.set(1.5, 8.1, 0); g.add(bulb);
  }
  return g;
};

/** a sagging wire between two points */
const wire = (a: THREE.Vector3, b: THREE.Vector3, sag: number, m: THREE.Material) => {
  const mid = a.clone().add(b).multiplyScalar(0.5); mid.y -= sag;
  return new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(a, mid, b), 16, 0.035, 4), m);
};

const vendingFront = (body: string, seed: number) => {
  const { canvas, ctx } = makeCanvas(128, 256), r = rng(seed);
  ctx.fillStyle = body; ctx.fillRect(0, 0, 128, 256);
  ctx.fillStyle = "#f4f6f8"; ctx.fillRect(8, 10, 112, 120); // the lit display
  const drink = ["#e83a3a", "#2f7ae0", "#f2c230", "#3ab05a", "#ff8a2a", "#8a4ad0", "#f4f4f4", "#2a2a2a"];
  for (let row = 0; row < 3; row++)
    for (let c = 0; c < 6; c++) {
      ctx.fillStyle = drink[Math.floor(r() * drink.length)]; ctx.fillRect(13 + c * 18, 18 + row * 38, 12, 24);
      ctx.fillStyle = "#e84a4a"; ctx.fillRect(13 + c * 18, 46 + row * 38, 12, 4); // buttons
    }
  ctx.fillStyle = "#1a1a1e"; ctx.fillRect(20, 190, 88, 30); // pick-up slot
  ctx.fillStyle = "#c8ccd0"; ctx.fillRect(96, 140, 16, 30);
  const em = makeCanvas(128, 256); em.ctx.fillStyle = "#000"; em.ctx.fillRect(0, 0, 128, 256); em.ctx.drawImage(canvas, 8, 10, 112, 120, 8, 10, 112, 120);
  return { map: toTexture(canvas), emissive: toTexture(em.canvas) };
};

const vendingMachines = (night: boolean, seed: number) => {
  const g = new THREE.Group(), bodies = ["#d8303a", "#2a62c0", "#f2f2f0"];
  bodies.forEach((b, k) => {
    const f = vendingFront(b, seed + k);
    const front = new THREE.MeshStandardMaterial({ map: f.map, emissiveMap: f.emissive, emissive: new THREE.Color("#ffffff"), emissiveIntensity: night ? 0.75 : 0.15, roughness: 0.5 });
    const m = box(1.0, 2.3, 1.3, [front, mat(b), mat(b), mat(b), mat(b), mat(b)]);
    m.position.set(0, 1.15, k * 1.4); g.add(m);
  });
  return g;
};

const store = (night: boolean) => {
  const g = new THREE.Group(), W = 18, D = 14, H = 5;
  const body = box(D, H, W, mat("#f6f6f4")); body.position.y = H / 2; g.add(body);
  const glass = box(0.2, 3.2, W - 3, new THREE.MeshStandardMaterial({ color: "#cfe6f4", emissive: new THREE.Color("#f4fbff"), emissiveIntensity: night ? 0.7 : 0.35, roughness: 0.2, metalness: 0.2 }));
  glass.position.set(D / 2 + 0.05, 1.8, 0); g.add(glass);
  for (let k = -3; k <= 3; k++) { const mul = box(0.3, 3.2, 0.2, mat("#c8ccd0")); mul.position.set(D / 2 + 0.15, 1.8, k * 2.2); g.add(mul); }
  // original brand: pink, yellow and teal stripes with a sign
  [["#f05a8a", 3.6], ["#f6d23a", 4.1], ["#2ab0a0", 4.6]].forEach(([c, y]) => { const s = box(0.3, 0.5, W + 0.2, new THREE.MeshStandardMaterial({ color: c as string, emissive: new THREE.Color(c as string), emissiveIntensity: night ? 0.8 : 0 })); s.position.set(D / 2 + 0.1, y as number, 0); g.add(s); });
  const sc = makeCanvas(512, 128); sc.ctx.fillStyle = "#ffffff"; sc.ctx.fillRect(0, 0, 512, 128);
  sc.ctx.fillStyle = "#f05a8a"; sc.ctx.font = "bold 84px sans-serif"; sc.ctx.textAlign = "center"; sc.ctx.textBaseline = "middle"; sc.ctx.fillText("にこにこマート", 256, 66);
  const sign = new THREE.Mesh(new THREE.PlaneGeometry(8, 2), new THREE.MeshStandardMaterial({ map: toTexture(sc.canvas), emissive: new THREE.Color("#ffffff"), emissiveMap: toTexture(sc.canvas), emissiveIntensity: night ? 1.2 : 0 }));
  sign.rotation.y = Math.PI / 2; sign.position.set(D / 2 + 0.2, 6.2, 0); g.add(sign);
  const signBack = box(0.3, 2.3, 8.4, mat("#e8e8e6")); signBack.position.set(D / 2, 6.2, 0); g.add(signBack);
  const pole2 = box(0.3, 1.2, 0.3, mat("#c8c8c8")); pole2.position.set(D / 2, 5.4, 0); g.add(pole2);
  // parking stops and a flag
  for (let k = -2; k <= 2; k++) { const st = box(0.5, 0.25, 1.8, mat("#e6c030")); st.position.set(D / 2 + 4, 0.12, k * 3); g.add(st); }
  return g;
};

const curveMirror = () => {
  const g = new THREE.Group(), orange = mat("#f07a1a");
  const p = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 5.4, 8), orange); p.position.y = 2.7; g.add(p);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.75, 0.12, 6, 20), orange); ring.position.set(0, 5.6, 0); ring.rotation.y = Math.PI / 2; g.add(ring);
  const glass = new THREE.Mesh(new THREE.CircleGeometry(0.72, 20), new THREE.MeshStandardMaterial({ color: "#d8e6f2", metalness: 0.9, roughness: 0.1 }));
  glass.position.set(0.05, 5.6, 0); glass.rotation.y = Math.PI / 2; g.add(glass);
  return g;
};

const pots = (r: () => number) => {
  const g = new THREE.Group(), fl = ["#f04a5a", "#f6d23a", "#b06ae0", "#ff8ac0", "#ffffff", "#ff9a3a"];
  for (let k = 0; k < 3; k++) {
    const pot = new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.28, 0.6, 8), mat("#b0603a")); pot.position.set(0, 0.3, k * 0.9); g.add(pot);
    const leaf = new THREE.Mesh(new THREE.IcosahedronGeometry(0.42, 0), mat("#4f9a40", { flatShading: true })); leaf.position.set(0, 0.85, k * 0.9); g.add(leaf);
    for (let j = 0; j < 4; j++) { const b = box(0.18, 0.18, 0.18, mat(fl[Math.floor(r() * fl.length)])); b.position.set((r() - 0.5) * 0.5, 1.05 + r() * 0.15, k * 0.9 + (r() - 0.5) * 0.5); g.add(b); }
  }
  return g;
};

export const buildJapanStreet = (scene: THREE.Scene, p: JapanStreetParams) => {
  const r = rng(p.seed), R = p.road, night = p.night;
  // ground beyond the lane: pale concrete and gravel lots
  const lot = new THREE.Mesh(new THREE.PlaneGeometry(1600, 1600), new THREE.MeshStandardMaterial({ map: toTexture(noiseCanvas({ size: 256, seed: p.seed + 3, dark: "#9a968c", light: "#c4bfb2", baseCells: 16, octaves: 3, grain: 0.4 }), [160, 160]), roughness: 0.95 }));
  lot.rotation.x = -Math.PI / 2; lot.receiveShadow = true; scene.add(lot);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(R * 2, 1200), new THREE.MeshStandardMaterial({ map: toTexture(asphaltCanvas(p.seed), [R / 4, 300]), roughness: 0.9 }));
  road.rotation.x = -Math.PI / 2; road.position.set(0, 0.02, -400); road.receiveShadow = true; scene.add(road);
  const white = new THREE.MeshStandardMaterial({ color: "#f2f2ee", roughness: 0.7 });
  for (const s of [-1, 1]) { // edge lines and concrete gutters with grates
    const line = new THREE.Mesh(new THREE.PlaneGeometry(0.25, 1200), white); line.rotation.x = -Math.PI / 2; line.position.set(s * (R - 0.7), 0.03, -400); line.receiveShadow = true; scene.add(line);
    const gut = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 1200), mat("#a6a49e")); gut.rotation.x = -Math.PI / 2; gut.position.set(s * (R + 0.45), 0.025, -400); gut.receiveShadow = true; scene.add(gut);
    for (let z = p.z0; z > p.z1; z -= 9) { const gr = box(0.7, 0.04, 1.2, mat("#3a3a3c", { metalness: 0.5 })); gr.position.set(s * (R + 0.45), 0.04, z); scene.add(gr); }
  }
  if (p.crossing !== null) {
    for (let k = -2; k <= 2; k++) { const z = new THREE.Mesh(new THREE.PlaneGeometry(R * 1.7, 0.7), white); z.rotation.x = -Math.PI / 2; z.position.set(0, 0.035, p.crossing - 3 + k * 1.4); scene.add(z); }
    const mk = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 6.8), new THREE.MeshStandardMaterial({ map: toTexture(markingCanvas()), transparent: true, roughness: 0.7 }));
    mk.rotation.x = -Math.PI / 2; mk.position.set(2.6, 0.04, p.crossing + 6); scene.add(mk);
  }

  // houses, walls, trees and pots down both sides
  const storeZ = p.store;
  for (const s of [-1, 1] as const) {
    let z = p.z0 - (s > 0 ? 5 : 0), i = s > 0 ? 200 : 0;
    while (z > p.z1) {
      const width = 9 + r() * 5;
      if (s > 0 && storeZ !== null && z - width < storeZ + 9 && z > storeZ - 9) { // leave room for the store
        const st = store(night); st.rotation.y = Math.PI; st.position.set(R + 9.5 + 7, 0, storeZ); scene.add(st);
        z = storeZ - 9 - 3; continue;
      }
      const { g, depth } = house(p, r, i, width, night);
      const setback = R + 3.2 + r() * 1.5;
      g.position.set(s * (setback + depth / 2), 0, z - width / 2);
      if (s > 0) g.rotation.y = Math.PI; // facade (+x) turns to face the lane
      scene.add(g);
      // block wall or hedge along the front, with a gap for the gate
      const wl = blockWall(width - 2.4, r() < 0.3, r); wl.position.x = s * (R + 1.2); wl.position.z = z - width / 2 - 1.2; scene.add(wl);
      const post = box(0.6, 1.9, 0.6, mat("#8e8a84")); post.position.set(s * (R + 1.2), 0.95, z - 0.4); scene.add(post);
      if (r() < 0.5) { const pp = pots(r); pp.position.set(s * (R + 2.2), 0, z - 1.5); scene.add(pp); }
      if (r() < 0.45) { const t = tree(r() < p.sakura, r); t.position.set(s * (R + 2.4), 0, z - width * (0.3 + r() * 0.4)); scene.add(t); }
      z -= width + 1.2; i++;
    }
  }
  // vending machines stand against the walls, facing the lane
  p.vending.forEach((v, k) => {
    const s = v.side === "left" ? -1 : 1, vm = vendingMachines(night, p.seed + 50 + k * 7);
    vm.position.set(s * (R + 0.9), 0, v.z); if (s > 0) vm.rotation.y = Math.PI; scene.add(vm);
  });
  // utility poles every 22 studs, alternating sides, with wires along and across
  const wm = new THREE.MeshStandardMaterial({ color: "#1e1e22", roughness: 0.8 });
  const tops: THREE.Vector3[] = [];
  let k = 0;
  for (let z = p.z0 - 4; z > p.z1; z -= 22, k++) {
    const s = k % 2 ? 1 : -1, x = s * (R + 0.3);
    const pl = pole(night, k % 2 === 0); pl.position.set(x, 0, z); if (s > 0) pl.rotation.y = Math.PI; scene.add(pl);
    tops.push(new THREE.Vector3(x, 11.2, z));
  }
  for (let j = 1; j < tops.length; j++)
    for (const dz of [-1.0, 0, 1.0]) for (const dy of [0, -1.6]) {
      const a = tops[j - 1].clone().add(new THREE.Vector3(0, dy, dz)), b = tops[j].clone().add(new THREE.Vector3(0, dy, dz));
      scene.add(wire(a, b, 0.9, wm));
    }
  // curve mirrors at the crossing
  if (p.crossing !== null) { const m = curveMirror(); m.position.set(R + 0.6, 0, p.crossing - 7); m.rotation.y = Math.PI * 0.8; scene.add(m); }
  // green hills closing the end of the street
  for (let j = 0; j < 6; j++) {
    const hl = new THREE.Mesh(new THREE.SphereGeometry(80 + r() * 50, 16, 8), mat(["#5d8f4e", "#6fa05a", "#4f7f48"][j % 3], { roughness: 1 }));
    hl.scale.y = 0.35; hl.position.set(-240 + j * 95, -8, -380 - r() * 80); scene.add(hl);
  }
};
