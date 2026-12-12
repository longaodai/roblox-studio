// Instanced crowds: hundreds of simplified avatars (two legs, torso, two arms, head with a drawn face, hair cap) in a
// few draw calls. Members stand, cheer, walk or run; walkers really travel across the ground and wrap around inside
// the crowd's rectangle. Every member has a face (grouped by skin and expression) and blinks.
// Everything is a function of (frame, seed).
import * as THREE from "three";
import { hash01, rng } from "../core/rng";
import { headGeometry } from "./build";
import { buildHair, type HairStyle } from "./hair";
import { armSide, headTexture, legSide, torsoFront, torsoSide, type Outfit } from "./outfits";

export const PALETTES: Record<string, { shirts: string[]; legs: string[]; flag: string }> = {
  fire: { shirts: ["#b3262a", "#f2d31c", "#1c1a1a", "#7a1218", "#8e1622", "#efe9e2", "#c0502a"], legs: ["#2b2726", "#5a3a22", "#3a3d44", "#7a3d22"], flag: "#c8201c" },
  water: { shirts: ["#35b890", "#178a86", "#7ad0e0", "#f2f2f2", "#6a3f9c", "#a8c9a8", "#2a6aa8"], legs: ["#2b2726", "#0a359c", "#577586", "#6c6768"], flag: "#1f7a70" },
};
const SKINS = ["#e8c6a2", "#d7a07c", "#c98f66", "#8a5a3a", "#f0d2b4", "#4a2c22"];
const HAIRS = ["#17120f", "#3a2418", "#7a3a22", "#c9a878", "#e3cf7a", "#c4201a", "#6a6e74"];
/** the haircuts a crowd mixes (the same builder as the main cast, so crowd hair has fringes, partings and length) */
export const CROWD_HAIR_STYLES: HairStyle[] = ["sidePart", "bob", "messy", "curtain", "longSoft", "ponytail", "sideSwept", "sweptBack", "bun", "quiff", "bob"];
const HAIR_GEO = new Map<string, THREE.BufferGeometry>();
/** one style's hair as a single geometry (position + normal), in head space moved onto the body (head base at y 3.96) */
const hairGeometry = (style: HairStyle) => {
  const hit = HAIR_GEO.get(style);
  if (hit) return hit;
  const grp = buildHair(style, "#000000");
  grp.updateMatrixWorld(true);
  const pos: number[] = [], nor: number[] = [];
  grp.traverse((o) => {
    const m = o as THREE.Mesh;
    if (!m.isMesh) return;
    const g = (m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone()).applyMatrix4(m.matrixWorld);
    if (!g.getAttribute("normal")) g.computeVertexNormals();
    pos.push(...(g.getAttribute("position").array as Float32Array)); nor.push(...(g.getAttribute("normal").array as Float32Array));
  });
  const out = new THREE.BufferGeometry();
  out.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
  out.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3));
  out.translate(0, 3.96, 0);
  HAIR_GEO.set(style, out);
  return out;
};
/** the faces a crowd wears, by mood */
export const MOODS: Record<string, string[]> = {
  calm: ["happyArcs", "neutralTalk", "dotSmile", "blank", "bigHappy"],
  worried: ["worried", "blank", "nervous", "neutralTalk"],
  panic: ["scream", "worried", "hollowShock", "nervous", "scream"],
  cheer: ["bigHappy", "laugh", "happyArcs", "bigHappy"],
  laugh: ["laugh", "bigHappy", "laugh", "happyArcs", "laugh"],
  falling: ["scream", "hollowShock", "scream", "worried"],
  stunned: ["blank", "hollowShock", "blank", "worried"],
  asleep: ["eyesClosedTalk", "deadpan", "eyesClosedTalk"],
};


const ACCENTS = ["#ffffff", "#f6d24a", "#e84a5a", "#3a8ad8", "#1c1c22", "#7ad08a", "#ff9ac0", "#f08a3a"];
const SHOES = ["#f2f2ee", "#1c1a20", "#c8402a", "#3a5aa8", "#8a6a48", "#f6d24a"];
const PRINT_KINDS = ["star", "heart", "bolt", "snowflake", "drop", "flame", "smiley", "stripe", "number"] as const;
/** one random but tidy outfit + haircut, built only from the given colour lists */
const randomLook = (r: () => number, SH: string[], LG: string[], SK: string[], STY: HairStyle[], mono: boolean) => {
  const pick = <T,>(a: readonly T[]) => a[Math.floor(r() * a.length)];
  const main = pick(SH), legs = pick(LG), acc = () => { let a = pick(ACCENTS); if (a === main) a = ACCENTS[(ACCENTS.indexOf(a) + 3) % ACCENTS.length]; return a; };
  const skin = Math.floor(r() * SK.length), hair = pick(STY);
  if (mono) return { skin, hair, outfit: { torso: { kind: "plain", color: main }, sleeves: { color: main }, legs: { color: legs, shoes: legs, sole: legs } } as Outfit };
  const print = () => (r() < 0.55 ? { print: pick(PRINT_KINDS), printColor: acc(), number: String(1 + Math.floor(r() * 99)) } : {});
  const u = r();
  let torso: Outfit["torso"];
  if (u < 0.24) torso = { kind: "tee", color: main, ...print() };
  else if (u < 0.42) torso = { kind: "hoodie", color: main, trim: acc(), ...print() };
  else if (u < 0.56) torso = { kind: "jacket", color: main, inner: acc(), trim: acc(), ...(r() < 0.5 ? print() : {}) };
  else if (u < 0.64) torso = { kind: "varsity", color: main, strip: acc(), trim: acc() };
  else if (u < 0.74) torso = { kind: "stripes", color: main, color2: acc(), bands: 3 + Math.floor(r() * 5) };
  else if (u < 0.82) torso = { kind: "plaid", color: main, color2: acc() };
  else if (u < 0.9) torso = { kind: "jersey", color: main, trim: acc(), number: String(1 + Math.floor(r() * 30)) };
  else torso = { kind: "coat", color: main, trim: acc() };
  const short = (torso.kind === "tee" || torso.kind === "jersey") && r() < 0.65;
  const sleeves = { color: torso.kind === "jacket" || torso.kind === "varsity" ? main : main, ...(short ? { length: 0.42 } : {}), ...(r() < 0.2 ? { cuff: acc() } : {}), ...(r() < 0.15 ? { stripe: acc() } : {}) };
  const legsO = { color: legs, ...(r() < 0.22 ? { length: 0.55 } : {}), shoes: pick(SHOES), sole: r() < 0.7 ? "#f2f0ec" : "#2a2a2e", ...(r() < 0.25 ? { belt: "#2a2220" } : {}) };
  return { skin, hair, outfit: { torso, sleeves, legs: legsO } as Outfit };
};

export type CrowdSpec = {
  palette: "fire" | "water";
  count: number;
  /** ground rectangle [x0, z0, x1, z1] */
  area: [number, number, number, number];
  /** degrees; 0 faces +Z */
  facing?: number;
  /** fraction that cheer (arms-up loop), and fraction carrying spears */
  cheer?: number;
  spears?: number;
  seed?: number;
  /** which faces the members wear (default calm; cheer > 0.4 defaults to cheer) */
  mood?: string;
  /** fraction that walk (0..1); they travel along walkDir (degrees, default = facing), half of them the other way if bothWays */
  walk?: number;
  walkDir?: number;
  bothWays?: boolean;
  /** studs per frame (walk 0.2, run 0.42) and running pose */
  speed?: number;
  run?: boolean;
  /** optional overrides: hair colours and shirt/leg colours (else the palette's) */
  hairs?: string[];
  shirts?: string[];
  legs?: string[];
  /** floating: each member's height is drawn from [lo, hi]; it changes by `rise` studs per frame; `tumble` = how far they roll (0..1) */
  lift?: [number, number];
  /** skin colours (else the default mix); shadows use one near-black */
  skins?: string[];
  /** haircuts to mix (else CROWD_HAIR_STYLES) */
  hairStyles?: string[];
  /** how many different outfits the crowd mixes (default 14) */
  variety?: number;
  rise?: number;
  tumble?: number;
};

export const buildCrowd = (spec: CrowdSpec) => {
  const n = spec.count, seed = spec.seed ?? 1, r = rng(seed), pal = PALETTES[spec.palette], SK = spec.skins ?? SKINS;
  const g = new THREE.Group();
  const m = (roughness = 0.85) => new THREE.MeshStandardMaterial({ roughness });
  const mk = (geo: THREE.BufferGeometry, count = n) => {
    const im = new THREE.InstancedMesh(geo, m(), count);
    im.castShadow = true; im.receiveShadow = true; im.frustumCulled = false;
    g.add(im);
    return im;
  };
  const LEG = new THREE.BoxGeometry(0.975, 2, 1).translate(0, -1, 0); // pivot at the hip
  const TORSO = new THREE.BoxGeometry(2, 2, 1), ARM_L = new THREE.BoxGeometry(1, 2, 1).translate(0.5, -1, 0), ARM_R = new THREE.BoxGeometry(1, 2, 1).translate(-0.5, -1, 0);
  const STY = (spec.hairStyles ?? CROWD_HAIR_STYLES) as HairStyle[];
  const [x0, z0, x1, z1] = spec.area, W = Math.max(0.01, x1 - x0), D = Math.max(0.01, z1 - z0);
  const faces = MOODS[spec.mood ?? ((spec.cheer ?? 0) > 0.4 ? "cheer" : "calm")] ?? MOODS.calm;
  const baseYaw = ((spec.facing ?? 0) * Math.PI) / 180, walkYaw = ((spec.walkDir ?? spec.facing ?? 0) * Math.PI) / 180;
  const speed = spec.speed ?? (spec.run ? 0.42 : 0.2), stride = spec.run ? 6.5 : 4.6;
  // looks: a crowd is made of K archetypes, each a full outfit drawn with the cast's own clothing textures (hoodies,
  // jackets over tees, prints, stripes, plaid, jerseys, coats, short sleeves, shorts) and its own haircut
  const SH = spec.shirts ?? pal.shirts, LG = spec.legs ?? pal.legs, HR = spec.hairs ?? HAIRS;
  const mono = SH.length === 1 && !!spec.skins;   // shadows: one ink colour, no prints
  const looks = Array.from({ length: Math.max(1, Math.min(n, spec.variety ?? 24)) }, (_, k) => randomLook(rng(seed * 31 + k * 7 + 1), SH, LG, SK, STY, mono));
  const who = Array.from({ length: n }, (_, i) => {
    const walking = r() < (spec.walk ?? 0), back = !!spec.bothWays && r() < 0.5;
    return {
      x: x0 + r() * W, z: z0 + r() * D, yaw: baseYaw + (r() - 0.5) * 0.5, walking, travel: walkYaw + (back ? Math.PI : 0),
      cheer: !walking && r() < (spec.cheer ?? 0.15), spear: r() < (spec.spears ?? 0), phase: r() * 12, rate: 0.8 + r() * 0.45, i,
      skin: 0, face: Math.floor(r() * faces.length), slot: 0,
      h: spec.lift ? spec.lift[0] + r() * (spec.lift[1] - spec.lift[0]) : 0, rk: 0.7 + r() * 0.6, look: i % looks.length, aslot: 0,
    };
  });
  const aTally = new Array(looks.length).fill(0);
  for (const w of who) { w.aslot = aTally[w.look]++; w.skin = looks[w.look].skin; }
  const c = new THREE.Color();
  const sm = (o: THREE.MeshStandardMaterialParameters) => new THREE.MeshStandardMaterial({ roughness: 0.85, metalness: 0, ...o });
  const parts = looks.map((L, k) => {
    if (!aTally[k]) return null;
    const cnt = aTally[k], o = L.outfit, skinHex = SK[L.skin];
    const side = sm({ map: torsoSide(o.torso) }), top = sm({ color: o.torso.color });
    const armM = sm({ map: armSide(o, skinHex) }), armTop = sm({ color: o.sleeves?.color ?? o.torso.color }), hand = sm({ color: skinHex });
    const legM = sm({ map: legSide(o, skinHex) }), legTop = sm({ color: o.legs.color }), sole = sm({ color: o.legs.shoes ?? "#1c1a20" });
    const im = (geo: THREE.BufferGeometry, mat: THREE.Material | THREE.Material[]) => {
      const x = new THREE.InstancedMesh(geo, mat, cnt); x.castShadow = true; x.receiveShadow = true; x.frustumCulled = false; g.add(x); return x;
    };
    const hair = L.hair === "bald" ? null : im(hairGeometry(L.hair), new THREE.MeshStandardMaterial({ roughness: 0.75, flatShading: true }));
    return {
      torso: im(TORSO, [side, side, top, top, sm({ map: torsoFront(o.torso) }), side]),
      armL: im(ARM_L, [armM, armM, armTop, hand, armM, armM]), armR: im(ARM_R, [armM, armM, armTop, hand, armM, armM]),
      legL: im(LEG, [legM, legM, legTop, sole, legM, legM]), legR: im(LEG, [legM, legM, legTop, sole, legM, legM]), hair,
    };
  });
  // hair colour varies member by member, even inside one archetype
  for (const w of who) { const P = parts[w.look]!; if (P.hair) P.hair.setColorAt(w.aslot, c.set(HR[Math.floor(hash01(w.i * 13 + 5, seed) * HR.length)])); }
  // heads: one instanced mesh per (skin, face), so every member has a drawn face and the group can blink
  const groups = new Map<string, { im: THREE.InstancedMesh; mat: THREE.MeshStandardMaterial; skin: string; face: string; k: number }>();
  const tally = new Map<string, number>();
  for (const w of who) { const key = w.skin + ":" + w.face; w.slot = tally.get(key) ?? 0; tally.set(key, w.slot + 1); }
  let gi = 0;
  for (const [key, count] of tally) {
    const [s, f] = key.split(":").map(Number), mat = new THREE.MeshStandardMaterial({ roughness: 0.7, map: headTexture(SK[s], faces[f]) });
    const im = new THREE.InstancedMesh(headGeometry(), mat, count);
    im.castShadow = true; im.frustumCulled = false; g.add(im);
    groups.set(key, { im, mat, skin: SK[s], face: faces[f], k: gi++ });
  }
  // spears: pole + square flag, standing beside the carrier
  const carriers = who.filter((w) => w.spear && !w.walking);
  if (carriers.length) {
    const poles = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.09, 0.09, 8.5, 6).translate(0, 4.25, 0), new THREE.MeshStandardMaterial({ color: "#6a4a32", roughness: 0.8 }), carriers.length);
    const flags = new THREE.InstancedMesh(new THREE.BoxGeometry(1.3, 0.9, 0.05).translate(0.7, 7.7, 0), new THREE.MeshStandardMaterial({ color: pal.flag, roughness: 0.8 }), carriers.length);
    const tips = new THREE.InstancedMesh(new THREE.ConeGeometry(0.2, 0.8, 5).translate(0, 8.9, 0), new THREE.MeshStandardMaterial({ color: "#2a2422", roughness: 0.5 }), carriers.length);
    const M = new THREE.Matrix4();
    carriers.forEach((w, k) => {
      M.makeRotationY(w.yaw).setPosition(w.x + Math.cos(w.yaw) * 1.6, 0, w.z - Math.sin(w.yaw) * 1.6);
      poles.setMatrixAt(k, M); flags.setMatrixAt(k, M); tips.setMatrixAt(k, M);
    });
    for (const im of [poles, flags, tips]) { im.castShadow = true; im.frustumCulled = false; g.add(im); }
  }

  const base = new THREE.Matrix4(), local = new THREE.Matrix4(), rot = new THREE.Matrix4(), out = new THREE.Matrix4(), tilt = new THREE.Matrix4();
  const put = (im: THREE.InstancedMesh, i: number, x: number, y: number, z: number, rx = 0) => {
    local.makeTranslation(x, y, z);
    if (rx) local.multiply(rot.makeRotationX(rx));
    im.setMatrixAt(i, out.multiplyMatrices(base, local));
  };
  const wrap = (v: number, lo: number, span: number) => lo + ((((v - lo) % span) + span) % span);
  const update = (f: number) => {
    for (const w of who) {
      let up = 0, upR = 0, bob = 0, swing = 0, x = w.x, z = w.z, yaw = w.yaw;
      if (w.walking) {
        const dist = speed * w.rate * f + w.phase * 3;
        // walk to the end of the rectangle, turn round, walk back (no popping from one end to the other)
        const alongX = Math.abs(Math.sin(w.travel)) > Math.abs(Math.cos(w.travel)), L = alongX ? W : D, sign = (alongX ? Math.sin(w.travel) : Math.cos(w.travel)) >= 0 ? 1 : -1;
        const s0 = alongX ? w.x - x0 : w.z - z0, u = wrap(s0 + sign * dist, 0, 2 * L), fwd = u < L, s = fwd ? u : 2 * L - u;
        if (alongX) x = x0 + s; else z = z0 + s;
        yaw = alongX ? (fwd ? Math.PI / 2 : -Math.PI / 2) : fwd ? 0 : Math.PI;
        const ph = (dist / stride) * Math.PI * 2;
        swing = Math.sin(ph) * (spec.run ? 0.96 : 0.61); bob = 0.08 * Math.abs(Math.sin(ph));
        up = spec.run ? -0.7 : -swing * 0.85; upR = spec.run ? -0.7 : swing * 0.85;
      } else if (w.cheer) {
        const t = ((f * w.rate + w.phase) / 12) * Math.PI * 2;
        up = (162 + 12 * Math.sin(t)) * (Math.PI / 180); upR = up * 0.93;
        bob = 0.15 * Math.abs(Math.sin(t));
      } else if (hash01(w.i, seed) < 0.25) up = upR = 0.1; // a few hold their arms slightly forward
      if (spec.lift) {   // floating: bob, drift with `rise`, roll slowly and flail the arms
        const t = (f * w.rate + w.phase * 10) / 30;
        bob = w.h + (spec.rise ?? 0) * f * w.rk + Math.sin(t * 1.7) * 0.35;
        up = (120 + 40 * Math.sin(t * 5 + w.i)) * (Math.PI / 180); upR = (120 + 40 * Math.sin(t * 5.6 + w.i * 2)) * (Math.PI / 180);
        swing = Math.sin(t * 3 + w.i) * 0.5;
      }
      base.makeRotationY(yaw).setPosition(x, bob, z);
      if (spec.lift && (spec.tumble ?? 0.3) > 0) {
        const t = (f * w.rate + w.phase * 10) / 30, k = spec.tumble ?? 0.3;
        base.multiply(tilt.makeTranslation(0, 3, 0));   // roll about the middle of the body, not the feet
        base.multiply(tilt.makeRotationZ(Math.sin(t * 0.9 + w.i) * 0.9 * k));
        base.multiply(tilt.makeRotationX(Math.sin(t * 0.7 + w.i * 3) * 0.6 * k));
        base.multiply(tilt.makeTranslation(0, -3, 0));
      }
      if (w.walking && spec.run) base.multiply(tilt.makeRotationX(0.42)); // lean into the run
      const P = parts[w.look]!, j = w.aslot;
      put(P.legL, j, 0.5, 2, 0, -swing); put(P.legR, j, -0.5, 2, 0, swing);
      put(P.torso, j, 0, 3, 0); if (P.hair) put(P.hair, j, 0, 0, 0);
      put(P.armL, j, 1, 4, 0, -up); put(P.armR, j, -1, 4, 0, -upR);
      const grp = groups.get(w.skin + ":" + w.face)!;
      put(grp.im, w.slot, 0, 3.96, 0);
    }
    for (const P of parts) if (P) for (const im of [P.legL, P.legR, P.torso, P.armL, P.armR, P.hair]) if (im) im.instanceMatrix.needsUpdate = true;
    const k = Math.ceil(f);
    for (const grp of groups.values()) {
      grp.im.instanceMatrix.needsUpdate = true;
      // each face group blinks on its own schedule: 3 frames shut about every 2.5 to 4 seconds
      const period = 75 + Math.floor(hash01(grp.k * 13 + 5, seed) * 45), off = Math.floor(hash01(grp.k * 7 + 1, seed) * period);
      const blink = ((k + off) % period) < 3;
      const map = headTexture(grp.skin, grp.face, blink ? { blink: true } : undefined);
      if (grp.mat.map !== map) { grp.mat.map = map; grp.mat.needsUpdate = true; }
    }
  };
  update(0);
  return { object: g, update };
};
