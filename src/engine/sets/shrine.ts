// SET — a hilltop Shinto shrine on the night of the autumn festival (秋祭り), in the toy style of japanStreet.
// Layout (studs, ground y = 0, the approach runs along -Z toward the hall):
//   - main hall (haiden) at z = -26: stone base, vermilion pillars, dark wood, a big copper-green gable roof,
//     a thick shimenawa rope with paper zigzags, an offering box at z = -18.5, and the bell (suzu) hanging from the
//     front beam at x = 0, z = -19.6 with its rope down to about y = 2. `ring`: frames on which the bell is pulled.
//   - a stone-paved path along x = 0 from z = +12 to the hall, stone lanterns in pairs, two stone fox pedestals at
//     x = ±5.5, z = -13 (`statues`: "both" | "left" | "none"; the right one is usually an animated `fox` effect).
//   - festival stalls (yatai) along both sides at |x| = 11.5, strings of chōchin lanterns over the path.
//   - the torii at the top of the stairs, z = +12; the stone staircase falls toward +Z: step k (0 at the top) is at
//     z = 13 + k * RUN, top surface y = -k * RISE (RISE 0.6, RUN 1.0, `steps` long). The town's lights lie far below.
//   - cedars behind the hall, red and orange maples, a full moon (`moon`).
// `night: true` lights the lanterns, stalls and the town.
import * as THREE from "three";
import { rng } from "../core/rng";
import { makeCanvas, noiseCanvas, toTexture } from "../tex/textures";
import type { Vfx } from "../vfx";

export type ShrineParams = {
  seed: number;
  night: boolean;
  steps: number;
  stalls: boolean;
  lanterns: boolean;
  statues: "both" | "left" | "none";
  moon: boolean;
  /** frames on which the bell rope is pulled (the bell swings and decays) */
  ring: number[];
  /** the town far below the stairs */
  town: boolean;
};
export const SHRINE: ShrineParams = { seed: 51, night: true, steps: 40, stalls: true, lanterns: true, statues: "left", moon: true, ring: [], town: true };
export const STAIR = { RISE: 0.6, RUN: 1.0, TOP_Z: 13 };

const mat = (color: string, o: Partial<THREE.MeshStandardMaterialParameters> = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.85, ...o });
const box = (w: number, h: number, d: number, m: THREE.Material | THREE.Material[], x = 0, y = 0, z = 0) => {
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  b.position.set(x, y, z); b.castShadow = true; b.receiveShadow = true;
  return b;
};
const cyl = (r0: number, r1: number, h: number, m: THREE.Material, x = 0, y = 0, z = 0, seg = 12) => {
  const c = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m);
  c.position.set(x, y, z); c.castShadow = true; c.receiveShadow = true;
  return c;
};
const VERMILION = "#d8442a";

const torii = () => {
  const g = new THREE.Group(), red = mat(VERMILION, { roughness: 0.7 }), black = mat("#1c1a1c");
  for (const s of [-1, 1]) { g.add(cyl(0.45, 0.55, 9, red, s * 4.6, 4.5, 0)); g.add(cyl(0.62, 0.62, 0.8, black, s * 4.6, 0.4, 0)); }
  g.add(box(13.5, 0.7, 1.1, red, 0, 9.0, 0));          // kasagi (top beam)
  g.add(box(14.4, 0.45, 1.25, black, 0, 9.55, 0));     // its black cap, slightly longer
  g.add(box(11.2, 0.5, 0.7, red, 0, 7.4, 0));          // nuki (tie beam)
  g.add(box(0.6, 1.4, 0.75, red, 0, 8.2, 0));          // gakuzuka (centre strut)
  return g;
};

const stoneLantern = (night: boolean) => {
  const g = new THREE.Group(), st = mat("#a6a49c", { roughness: 1 });
  g.add(box(1.4, 0.4, 1.4, st, 0, 0.2, 0));
  g.add(cyl(0.28, 0.32, 2.2, st, 0, 1.5, 0, 8));
  g.add(box(1.2, 0.3, 1.2, st, 0, 2.7, 0));
  const light = new THREE.MeshStandardMaterial({ color: "#f6e6c0", emissive: new THREE.Color("#ffc870"), emissiveIntensity: night ? 1.1 : 0 });
  g.add(box(0.9, 0.8, 0.9, [light, light, st, st, light, light], 0, 3.25, 0));
  const roof = new THREE.Mesh(new THREE.ConeGeometry(1.1, 0.8, 4), st); roof.position.y = 4.05; roof.rotation.y = Math.PI / 4; roof.castShadow = true; g.add(roof);
  g.add(cyl(0.12, 0.18, 0.4, st, 0, 4.6, 0, 8));
  return g;
};

const foxPedestal = (seed: number) => {
  // a small sitting stone fox (the pair's other half); the animated one is the `fox` effect
  const g = new THREE.Group(), st = mat("#9c9a92", { roughness: 1 });
  g.add(box(3.2, 2.2, 4.6, mat("#8a8780", { roughness: 1 }), 0, 1.1, 0));
  const f = new THREE.Group(); f.position.y = 2.2; g.add(f);
  const body = box(2.0, 2.6, 2.0, st, 0, 1.3, -0.3); body.rotation.x = -0.3; f.add(body);
  f.add(box(1.7, 1.5, 1.6, st, 0, 3.2, 0.5));
  f.add(box(0.9, 0.6, 1.0, st, 0, 2.85, 1.5));
  for (const s of [-1, 1]) { const e = new THREE.Mesh(new THREE.ConeGeometry(0.45, 1.1, 4), st); e.position.set(s * 0.55, 4.4, 0.4); e.rotation.y = Math.PI / 4; f.add(e); }
  const tail = box(0.9, 2.4, 0.9, st, 0.9, 1.6, -1.4); tail.rotation.z = -0.3; f.add(tail);
  void seed;
  return g;
};

const STALLS: [string, string, string][] = [   // sign, awning colour, second colour
  ["たこ焼き", "#d8302a", "#ffffff"], ["わたあめ", "#f28ab4", "#ffffff"], ["金魚すくい", "#2a7ad0", "#ffffff"],
  ["りんご飴", "#c41e2a", "#f6d23a"], ["やきそば", "#f08a1a", "#ffffff"], ["お面", "#3aa06a", "#ffffff"],
];
const stallSign = (text: string, col: string) => {
  const { canvas, ctx } = makeCanvas(512, 128);
  ctx.fillStyle = "#fbf6ea"; ctx.fillRect(0, 0, 512, 128);
  ctx.fillStyle = col; ctx.font = "bold 92px sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(text, 256, 68);
  return toTexture(canvas);
};
const stall = (k: number, night: boolean, r: () => number) => {
  const [text, c1, c2] = STALLS[k % STALLS.length];
  const g = new THREE.Group(), wood = mat("#8a6a48"), W = 5.2, D = 3.2;
  for (const [x, z] of [[-W / 2, -D / 2], [W / 2, -D / 2], [-W / 2, D / 2], [W / 2, D / 2]]) g.add(box(0.25, 4.2, 0.25, wood, x, 2.1, z));
  g.add(box(W, 1.1, 0.9, wood, 0, 0.55, D / 2 - 0.3));                  // counter
  g.add(box(W - 0.4, 0.15, D - 0.6, mat("#c8b090"), 0, 1.15, 0));
  // striped awning (sloping toward the customer = +Z)
  const n = 6;
  for (let i = 0; i < n; i++) {
    const a = box(W / n, 0.12, D + 0.8, mat(i % 2 ? c1 : c2, { emissive: new THREE.Color(i % 2 ? c1 : c2), emissiveIntensity: night ? 0.18 : 0 }), -W / 2 + (i + 0.5) * (W / n), 4.3, 0.2);
    a.rotation.x = 0.18; g.add(a);
  }
  const sm = new THREE.MeshStandardMaterial({ map: stallSign(text, c1), emissive: new THREE.Color("#ffffff"), emissiveMap: stallSign(text, c1), emissiveIntensity: night ? 0.55 : 0, roughness: 0.8 });
  g.add(box(W, 1.1, 0.12, [mat("#fbf6ea"), mat("#fbf6ea"), mat("#fbf6ea"), mat("#fbf6ea"), sm, mat("#fbf6ea")], 0, 3.6, D / 2 + 0.25));
  // a warm work light under the awning and some wares on the counter
  const bulb = new THREE.MeshStandardMaterial({ color: "#fff2c8", emissive: new THREE.Color("#ffd890"), emissiveIntensity: night ? 1.4 : 0 });
  g.add(box(0.3, 0.3, 0.3, bulb, 0, 3.7, 0));
  const wares = ["#f6d23a", "#f28ab4", "#ffffff", "#c41e2a", "#7ad0e0"];
  for (let i = 0; i < 5; i++) g.add(cyl(0.22, 0.22, 0.5, mat(wares[Math.floor(r() * wares.length)]), -2 + i, 1.45, D / 2 - 0.3, 10));
  return g;
};

const chochin = (night: boolean, col: string) => {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new THREE.SphereGeometry(0.5, 14, 10), new THREE.MeshStandardMaterial({ color: col, emissive: new THREE.Color(col), emissiveIntensity: night ? 0.5 : 0.05, roughness: 0.8 }));
  body.scale.set(1, 1.35, 1); g.add(body);
  const cap = mat("#1a1818");
  g.add(cyl(0.3, 0.3, 0.12, cap, 0, 0.66, 0, 10)); g.add(cyl(0.3, 0.3, 0.12, cap, 0, -0.66, 0, 10));
  return g;
};

const cedar = (r: () => number) => {
  const g = new THREE.Group();
  g.add(cyl(0.5, 0.8, 8, mat("#4a3428"), 0, 4, 0, 7));
  const cols = ["#1f4a2e", "#24563a", "#1a3e28"];
  for (let k = 0; k < 4; k++) { const c = new THREE.Mesh(new THREE.ConeGeometry(4.2 - k * 0.8, 5.5, 7), mat(cols[k % 3], { flatShading: true, roughness: 1 })); c.position.y = 7 + k * 3.2; c.castShadow = true; g.add(c); }
  g.scale.setScalar(0.9 + r() * 0.5);
  return g;
};
const maple = (r: () => number) => {
  const g = new THREE.Group();
  g.add(cyl(0.25, 0.35, 3.6, mat("#5a3a28"), 0, 1.8, 0, 6));
  const cols = ["#d8401c", "#f07a1a", "#c8282a", "#f2a42a"];
  for (let k = 0; k < 5; k++) { const s = new THREE.Mesh(new THREE.IcosahedronGeometry(1.3 + r() * 0.7, 0), mat(cols[Math.floor(r() * cols.length)], { flatShading: true, roughness: 1 })); s.position.set((r() - 0.5) * 2.6, 4 + r() * 1.6, (r() - 0.5) * 2.6); s.castShadow = true; g.add(s); }
  return g;
};

/** the main hall: returns the group and the bell pivot (to swing) */
const hall = (night: boolean) => {
  const g = new THREE.Group(), red = mat(VERMILION, { roughness: 0.7 }), wood = mat("#4a3226"), dark = mat("#2a201c"), stone = mat("#9a968e", { roughness: 1 });
  const Z = -26, W = 22, D = 12;
  g.add(box(W + 2, 1.4, D + 2, stone, 0, 0.7, Z));                                  // stone base
  for (let k = 0; k < 3; k++) g.add(box(8, 0.47, 1.0, stone, 0, 0.235 + k * 0.47, Z + D / 2 + 1.4 - k * 0.5)); // front steps
  g.add(box(W, 6, D, [wood, wood, wood, wood, dark, wood], 0, 4.4, Z));              // the hall body (dark front = open interior)
  for (let i = 0; i < 6; i++) g.add(cyl(0.38, 0.38, 6.4, red, -W / 2 + 0.8 + i * ((W - 1.6) / 5), 4.6, Z + D / 2 + 0.2));   // vermilion front pillars
  g.add(box(W + 1, 0.6, 0.6, red, 0, 7.7, Z + D / 2 + 0.2));                       // front beam
  // lattice doors glowing at night
  const shoji = new THREE.MeshStandardMaterial({ color: "#f2e6c8", emissive: new THREE.Color("#ffcf80"), emissiveIntensity: night ? 0.9 : 0, roughness: 0.9 });
  for (let i = 0; i < 4; i++) g.add(box(3.6, 4.6, 0.12, shoji, -7.5 + i * 5, 3.9, Z + D / 2 - 0.1));
  // roof: a deep gable with wide eaves, copper green with ridge and end boards
  const roofM = mat("#3e6e5e", { roughness: 0.7 });
  const shape = new THREE.Shape(); shape.moveTo(-(D / 2 + 4), 0); shape.lineTo(0, 6.2); shape.lineTo(D / 2 + 4, 0); shape.lineTo(D / 2 + 3.4, -0.6); shape.lineTo(0, 5.4); shape.lineTo(-(D / 2 + 3.4), -0.6); shape.closePath();
  const roof = new THREE.Mesh(new THREE.ExtrudeGeometry(shape, { depth: W + 6, bevelEnabled: false }), roofM);
  roof.rotation.y = Math.PI / 2; roof.position.set(-(W + 6) / 2, 7.4, Z); roof.castShadow = roof.receiveShadow = true; g.add(roof);
  const under = mat("#2a2422");
  const fill = new THREE.Mesh(new THREE.ConeGeometry(1, 1, 4, 1, true), under); void fill;
  g.add(box(W + 6, 0.5, 0.6, mat("#2c4a40"), 0, 13.5, Z));                          // ridge
  for (const s of [-1, 1]) { const chigi = box(0.3, 2.4, 0.3, mat("#2c4a40"), s * (W / 2 + 2.6), 14.2, Z); chigi.rotation.z = s * 0.5; g.add(chigi); }
  // shimenawa: a thick twisted rope across the front with paper zigzags
  const rope = new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(new THREE.Vector3(-8, 7.2, Z + D / 2 + 0.7), new THREE.Vector3(0, 5.8, Z + D / 2 + 0.9), new THREE.Vector3(8, 7.2, Z + D / 2 + 0.7)), 24, 0.42, 8), mat("#d8c690", { roughness: 1 }));
  rope.castShadow = true; g.add(rope);
  const paper = mat("#fafaf6", { side: THREE.DoubleSide });
  for (let i = -3; i <= 3; i++) { const y = 6.0 + Math.abs(i) * Math.abs(i) * 0.05; for (let k = 0; k < 3; k++) g.add(box(0.36, 0.4, 0.04, paper, i * 2 + (k % 2) * 0.15, y - 0.6 - k * 0.42, Z + D / 2 + 1.0)); }
  // offering box
  const ob = box(4.2, 1.6, 1.8, mat("#6a4430"), 0, 0.8 + 1.4, Z + D / 2 + 2.6);
  g.add(ob);
  for (let k = 0; k < 6; k++) g.add(box(0.12, 0.1, 1.6, mat("#3a2418"), -1.8 + k * 0.72, 3.05, Z + D / 2 + 2.6));
  // the bell: a golden sphere on a beam, its rope of red, white and purple strands
  const pivot = new THREE.Group(); pivot.position.set(0, 7.4, Z + D / 2 + 1.6); g.add(pivot);
  const gold = new THREE.MeshStandardMaterial({ color: "#e0b440", metalness: 0.8, roughness: 0.3, emissive: new THREE.Color("#a07820"), emissiveIntensity: night ? 0.35 : 0 });
  const bell = new THREE.Mesh(new THREE.SphereGeometry(0.75, 20, 14), gold); bell.position.y = -0.9; bell.castShadow = true; pivot.add(bell);
  pivot.add(box(1.6, 0.08, 0.12, mat("#3a2418"), 0, -0.85, 0.7));                   // the slit
  const strands = ["#c41e2a", "#f4f2ec", "#6a3a9a"];
  strands.forEach((c, k) => { const st = cyl(0.13, 0.13, 4.6, mat(c), (k - 1) * 0.22, -4.0, 0, 8); st.rotation.z = (k - 1) * 0.03; pivot.add(st); });
  for (let k = 0; k < 4; k++) pivot.add(box(0.12, 0.6, 0.12, mat(strands[k % 3]), (k - 1.5) * 0.18, -6.6, 0));  // tassel
  return { g, pivot };
};

export const buildShrine = (scene: THREE.Scene, p: ShrineParams): Vfx[] => {
  const r = rng(p.seed), night = p.night;
  // gravel ground of the precinct, and a paved path
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(200, 140), new THREE.MeshStandardMaterial({ map: toTexture(noiseCanvas({ size: 256, seed: p.seed, dark: "#8e8a80", light: "#c4beb0", baseCells: 40, octaves: 3, grain: 0.6 }), [40, 28]), roughness: 1 }));
  ground.rotation.x = -Math.PI / 2; ground.position.set(0, 0, -50); ground.receiveShadow = true; scene.add(ground);
  const paveC = noiseCanvas({ size: 256, seed: p.seed + 1, dark: "#8a8680", light: "#b0aca4", baseCells: 8, octaves: 2, grain: 0.3 });
  const pc = paveC.getContext("2d")!; pc.fillStyle = "rgba(40,36,32,0.55)";
  for (let y = 0; y < 256; y += 64) { pc.fillRect(0, y, 256, 3); for (let x = (y / 64) % 2 ? 0 : 64; x < 256; x += 128) pc.fillRect(x, y, 3, 64); }
  const path = new THREE.Mesh(new THREE.PlaneGeometry(5, 32), new THREE.MeshStandardMaterial({ map: toTexture(paveC, [1.2, 8]), roughness: 0.95 }));
  path.rotation.x = -Math.PI / 2; path.position.set(0, 0.02, -4); path.receiveShadow = true; scene.add(path);

  const { g: h, pivot } = hall(night); scene.add(h);
  const t = torii(); t.position.set(0, 0, 11.5); scene.add(t);
  for (const z of [7, -1, -9]) for (const s of [-1, 1]) { const l = stoneLantern(night); l.position.set(s * 4.2, 0, z); scene.add(l); }
  if (p.statues !== "none") { const fp = foxPedestal(p.seed); fp.position.set(-5.5, 0, -13); fp.rotation.y = 0.5; scene.add(fp); }
  if (p.statues === "both") { const fp = foxPedestal(p.seed + 1); fp.position.set(5.5, 0, -13); fp.rotation.y = -0.5; scene.add(fp); }

  if (p.stalls) for (const s of [-1, 1]) for (let k = 0; k < 4; k++) {
    const st = stall(k * 2 + (s > 0 ? 1 : 0), night, r); st.position.set(s * 11.5, 0, 6 - k * 6.2); st.rotation.y = s > 0 ? -Math.PI / 2 : Math.PI / 2; scene.add(st);
  }
  // strings of lanterns across the path, zig-zag between tall poles
  if (p.lanterns) {
    const wm = mat("#1e1c1c"), cols = ["#e8402a", "#f6f0e0", "#e8402a", "#f6c64a"];
    for (const z of [9, 3, -3, -9, -15]) {
      for (const s of [-1, 1]) scene.add(cyl(0.12, 0.12, 11, mat("#6a4a32"), s * 8.6, 5.5, z, 6));
      const a = new THREE.Vector3(-8.6, 10.8, z), b = new THREE.Vector3(8.6, 10.8, z), mid = new THREE.Vector3(0, 10.0, z);
      const curve = new THREE.QuadraticBezierCurve3(a, mid, b);
      scene.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 16, 0.03, 4), wm));
      for (let k = 1; k < 8; k++) { const q = curve.getPoint(k / 8), l = chochin(night, cols[k % cols.length]); l.position.set(q.x, q.y - 0.75, q.z); l.scale.setScalar(0.8); scene.add(l); }
    }
    // warm light pools along the path so faces read at night
    if (night) for (const z of [8, -2, -12]) { const pl = new THREE.PointLight("#ffb870", 26, 22, 1.6); pl.position.set(0, 6.5, z); scene.add(pl); }
  }
  // trees: cedars behind and beside the hall, maples along the sides
  for (let k = 0; k < 14; k++) { const c = cedar(r); c.position.set(-34 + k * 5.2 + (r() - 0.5) * 2, 0, -40 - r() * 10); scene.add(c); }
  for (const s of [-1, 1]) for (let k = 0; k < 5; k++) { const c = cedar(r); c.position.set(s * (24 + r() * 8), 0, 10 - k * 9); scene.add(c); }
  for (const s of [-1, 1]) for (let k = 0; k < 4; k++) { const m = maple(r); m.position.set(s * (16 + r() * 3), 0, 8 - k * 7); scene.add(m); }

  // the staircase down toward +Z, with low stone walls and a lantern every 8 steps
  const stone = mat("#a29e94", { roughness: 1 }), edge = mat("#7e7a72", { roughness: 1 }), riser = mat("#5e5a54", { roughness: 1 });
  for (let k = 0; k < p.steps; k++) {
    const y = -k * STAIR.RISE, z = STAIR.TOP_Z + k * STAIR.RUN;
    scene.add(box(7, STAIR.RISE + 0.02, STAIR.RUN, [stone, stone, stone, stone, riser, stone], 0, y - STAIR.RISE / 2, z + STAIR.RUN / 2));
    scene.add(box(7.04, 0.06, 0.12, edge, 0, y, z + 0.06));
    for (const s of [-1, 1]) scene.add(box(0.8, 1.6, STAIR.RUN + 0.02, edge, s * 3.9, y + 0.2, z + STAIR.RUN / 2));
    if (k % 8 === 4) for (const s of [-1, 1]) { const l = stoneLantern(night); l.scale.setScalar(0.7); l.position.set(s * 5.2, y, z); scene.add(l); }
  }
  // the hillside under the stairs
  const hillDrop = p.steps * STAIR.RISE;
  const hill = new THREE.Mesh(new THREE.PlaneGeometry(120, Math.hypot(p.steps * STAIR.RUN, hillDrop) + 10), mat("#2e3e28", { roughness: 1 }));
  hill.rotation.x = -Math.PI / 2 + Math.atan2(hillDrop, p.steps * STAIR.RUN); hill.position.set(0, -hillDrop / 2 - 0.4, STAIR.TOP_Z + (p.steps * STAIR.RUN) / 2); hill.receiveShadow = true; scene.add(hill);
  for (let k = 0; k < 10; k++) { const c = cedar(r); c.position.set((r() < 0.5 ? -1 : 1) * (8 + r() * 20), -(4 + k * 2.2), STAIR.TOP_Z + 4 + k * 3.5); scene.add(c); }

  // the town far below: rows of lit windows
  if (p.town) {
    const town = new THREE.Group(), cols = ["#f4ead2", "#cfe0f2", "#f7d6c2", "#d8e8c0", "#f2d2da"];
    const win = new THREE.MeshStandardMaterial({ color: "#ffe0a0", emissive: new THREE.Color("#ffc870"), emissiveIntensity: night ? 2.5 : 0 });
    for (let k = 0; k < 260; k++) {
      const x = (r() - 0.5) * 420, z = 70 + r() * 260, w = 6 + r() * 6, hgt = 5 + r() * 6;
      const hb = box(w, hgt, w, mat(cols[k % cols.length]), x, -hillDrop - 6 + hgt / 2, z); hb.castShadow = false; town.add(hb);
      if (night && r() < 0.8) { const wl = box(w * 0.6, 0.9, 0.1, win, x, -hillDrop - 6 + hgt * 0.6, z - w / 2 - 0.06); wl.castShadow = false; town.add(wl); }
    }
    const plain = new THREE.Mesh(new THREE.PlaneGeometry(900, 600), mat("#3a4434", { roughness: 1 })); plain.rotation.x = -Math.PI / 2; plain.position.set(0, -hillDrop - 6, 260); town.add(plain);
    scene.add(town);
  }
  if (p.moon) {
    const moon = new THREE.Mesh(new THREE.CircleGeometry(26, 40), new THREE.MeshBasicMaterial({ color: new THREE.Color("#fff4d8").multiplyScalar(night ? 1.6 : 0.6), fog: false }));
    moon.position.set(-120, 150, -420); moon.lookAt(0, 10, 0); scene.add(moon);
  }

  const swing = (f: number) => {   // the sum of decaying swings, one per pull
    let a = 0;
    for (const f0 of p.ring) if (f >= f0) { const u = f - f0; a += Math.sin(u * 0.45) * 0.42 * Math.exp(-u / 28); }
    return a;
  };
  return [{ object: new THREE.Group(), update: (f) => { pivot.rotation.x = swing(f); pivot.rotation.z = swing(f - 3) * 0.3; } }];
};
