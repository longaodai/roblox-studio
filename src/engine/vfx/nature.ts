// Nature wonders (2026-12-11, VN episodes 21-23; shared by both channels): houses that grow from seeds, the giant Mother
// Tree with houses blooming on its branches, a sleeping mountain-dragon that hiccups, and walkable rainbow bridges.
// Stateless like every effect: what is shown at frame f depends only on f and the seed.
import * as THREE from "three";
import { rng } from "../core/rng";
import { additive, disc, hdr, vfx } from "./index";

type V3 = [number, number, number];
const d2r = Math.PI / 180;
const clamp01 = (u: number) => Math.min(1, Math.max(0, u));
const smooth = (u: number) => { const x = clamp01(u); return x * x * (3 - 2 * x); };
const pop = (u: number) => { const x = clamp01(u); return x < 1 ? x * (1 + 0.35 * Math.sin(x * Math.PI)) : 1; };   // grows with a little overshoot
const M = (c: string, e = 0, rough = 0.85) => new THREE.MeshStandardMaterial({ color: c, roughness: rough, emissive: new THREE.Color(c), emissiveIntensity: e });
const B = (g: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number, rx = 0, ry = 0, rz = 0) => {
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.rotation.set(rx, ry, rz); b.castShadow = b.receiveShadow = true; g.add(b); return b;
};

/** a little blocky house (origin at the ground centre, 8 studs wide at size 1) */
function house(g: THREE.Group, wall: string, roof: string, storeys = 1, slide = false, lit = 0.6) {
  const w = M(wall), r = M(roof), win = M("#ffe08a", lit), dark = M("#4a3424");
  for (let k = 0; k < storeys; k++) {
    const s = 1 - k * 0.12;
    B(g, 8 * s, 4, 7 * s, w, 0, 2 + k * 4, 0);
    for (const x of [-2.2, 2.2]) B(g, 1.4, 1.4, 0.1, win, x * s, 2.4 + k * 4, 3.5 * s + 0.02);
  }
  B(g, 1.6, 2.6, 0.12, dark, 0, 1.3, 3.52);
  const top = storeys * 4, rs = 1 - (storeys - 1) * 0.12;
  const rr = new THREE.Mesh(new THREE.ConeGeometry(6.2 * rs, 3.4, 4), r); rr.rotation.y = Math.PI / 4; rr.position.y = top + 1.7; rr.scale.z = 0.88; rr.castShadow = true; g.add(rr);
  if (slide) { const sl = M("#4ab8e8", 0.1), d = top * 1.1, L = Math.hypot(top, d); B(g, 1.6, 0.25, L, sl, 5.2, top / 2, -2 + d / 2, Math.atan2(top, d), 0, 0); for (const sx of [-0.8, 0.8]) B(g, 0.15, 0.5, L, sl, 5.2 + sx, top / 2 + 0.3, -2 + d / 2, Math.atan2(top, d), 0, 0); }
}

// ---------------------------------------------------------------- growHouse
// A house that grows out of the ground from a seed: first a green sprout, then the house swells up with an overshoot.
//   pos, yaw (deg), size (1 = 8 studs wide), wall, roof, storeys (1-3), slide (bool), lit (window glow),
//   f0 / f1: growing (sprout then house; f0 < 0 = already grown), eat0 / eat1: eaten away (it shakes, loses blocks
//   from the top and sinks into rubble), sprout: true = only the sprout (a seed that has not grown).
vfx.add("growHouse", (p, seed) => {
  const S = p.size ?? 1, f0 = p.f0 ?? -10, f1 = p.f1 ?? -1, e0 = p.eat0 ?? Infinity, e1 = p.eat1 ?? (e0 + 60);
  const root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 0, -10]) as V3)); root.rotation.y = (p.yaw ?? 0) * d2r;
  const h = new THREE.Group(); root.add(h);
  house(h, p.wall ?? "#e8d8b8", p.roof ?? "#c8503a", p.storeys ?? 1, !!p.slide, p.lit ?? 0.6);
  h.scale.setScalar(S);
  const green = M("#4caf50", 0.08), stem = new THREE.Group(); root.add(stem);
  B(stem, 0.3, 2, 0.3, green, 0, 1, 0); B(stem, 1.2, 0.2, 0.6, green, 0.5, 1.9, 0, 0, 0, 0.5); B(stem, 1.2, 0.2, 0.6, green, -0.5, 1.7, 0, 0, 0, -0.5);
  const rubble = new THREE.Group(); root.add(rubble); const r = rng(seed);
  for (let k = 0; k < 14; k++) B(rubble, 1 + r() * 1.6, 0.6 + r() * 0.8, 1 + r() * 1.6, M(k % 3 ? p.wall ?? "#e8d8b8" : p.roof ?? "#c8503a"), (r() - 0.5) * 8 * S, 0.3, (r() - 0.5) * 7 * S, 0, r() * 3, 0);
  const parts = h.children.slice().sort((a, b) => b.position.y - a.position.y);
  return {
    object: root,
    update: (f) => {
      const sproutOnly = !!p.sprout, u = (f - f0) / Math.max(1, f1 - f0);
      const su = clamp01(u * 3), hu = sproutOnly ? 0 : pop((u - 0.3) / 0.7);
      stem.scale.setScalar(Math.max(0.001, su * (1 - clamp01((u - 0.5) * 3)) + (sproutOnly ? 1 : 0)));
      stem.visible = sproutOnly || (u > 0 && u < 0.85);
      const ea = Number.isFinite(e0) ? clamp01((f - e0) / Math.max(1, e1 - e0)) : 0;
      h.visible = hu > 0.001 && ea < 1;
      h.scale.set(S * Math.max(0.001, hu), S * Math.max(0.001, hu * (1 - ea * 0.85)), S * Math.max(0.001, hu));
      h.position.x = ea > 0 && ea < 1 ? Math.sin(f * 2.1) * 0.25 : 0;
      const gone = Math.floor(ea * parts.length);
      parts.forEach((m, i) => { m.visible = i >= gone; });
      rubble.visible = ea > 0.3; rubble.scale.setScalar(Math.max(0.001, smooth((ea - 0.3) / 0.5)));
    },
  };
});

// ---------------------------------------------------------------- motherTree
// The giant first tree: grows from a shoot to a trunk taller than the mountain, then houses bloom on its branches.
//   pos, height (90), girth (trunk radius, 5), f0 / f1 growing (f0 < 0 = fully grown), bloom0 / bloom1 (houses open,
//   default the last third of the growth), branches (10), bark ("#6a4a2e"), leaves ("#3f9a4a"), glow (leaf glow, 0.1),
//   houses (true), lit (window glow), crack (true: a glowing crack on the ground while it starts).
vfx.add("motherTree", (p, seed) => {
  const H = p.height ?? 90, R = p.girth ?? 5, f0 = p.f0 ?? -10, f1 = p.f1 ?? -1, nB = p.branches ?? 10;
  const b0 = p.bloom0 ?? f0 + (f1 - f0) * 0.7, b1 = p.bloom1 ?? f1 + 20;
  const r = rng(seed), root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 0, -40]) as V3));
  const grow = new THREE.Group(); root.add(grow);
  const bark = M(p.bark ?? "#6a4a2e"), leafCols = [p.leaves ?? "#3f9a4a", "#5ab84a", "#2f7a3a"], gl = p.glow ?? 0.1;
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.55, R, H, 10), bark); trunk.position.y = H / 2; trunk.castShadow = true; grow.add(trunk);
  for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2; B(grow, R * 0.9, R * 0.5, R * 2.2, bark, Math.cos(a) * R * 1.1, R * 0.2, Math.sin(a) * R * 1.1, 0, -a + Math.PI / 2, 0); }
  const houses: { g: THREE.Group; t: number }[] = [], leaves: THREE.Object3D[] = [];
  for (let i = 0; i < nB; i++) {
    const y = H * (0.3 + 0.62 * i / Math.max(1, nB - 1)), a = i * 2.4 + r() * 0.6, len = (R * 3.2 + r() * R * 2) * (1.1 - 0.5 * i / nB);
    const br = new THREE.Group(); br.position.y = y; br.rotation.y = a; grow.add(br);
    B(br, len, R * 0.32, R * 0.32, bark, len / 2, 0, 0, 0, 0, 0.25);
    const tip = new THREE.Group(); tip.position.set(len, len * 0.25, 0); br.add(tip);
    for (let k = 0; k < 5; k++) { const lm = M(leafCols[k % 3], gl); const l = B(tip, R * (0.9 + r()), R * (0.6 + r() * 0.5), R * (0.9 + r()), lm, (r() - 0.5) * R * 1.6, R * 0.6 + r() * R, (r() - 0.5) * R * 1.6); leaves.push(l); }
    if (p.houses !== false) {
      const hg = new THREE.Group(); hg.position.set(0, R * 0.2, 0); hg.rotation.y = -a + Math.PI / 2 * 0 + r() * 0.6; tip.add(hg);
      const cols = ["#e8d8b8", "#f0c8a0", "#d8e8f0", "#f4e0e8", "#e0f0c8"], roofs = ["#c8503a", "#3a6ac8", "#c87a3a", "#8a3ac8", "#3a9a6a"];
      house(hg, cols[i % cols.length], roofs[i % roofs.length], 1 + (i % 2), false, p.lit ?? 0.7); hg.scale.setScalar(0.65 * R / 5 * (i === nB - 1 ? 0.6 : 1));
      houses.push({ g: hg, t: r() });
    }
  }
  const crown = new THREE.Group(); crown.position.y = H; grow.add(crown);
  for (let k = 0; k < 9; k++) leaves.push(B(crown, R * 2.4, R * 1.6, R * 2.4, M(leafCols[k % 3], gl), (r() - 0.5) * R * 3, r() * R * 2, (r() - 0.5) * R * 3));
  const crack = new THREE.Group(); root.add(crack);
  if (p.crack !== false) for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2 + r(); B(crack, 0.5, 0.06, R * 2.5, M("#ffe8a0", 1.6), Math.cos(a) * R * 1.5, 0.05, Math.sin(a) * R * 1.5, 0, -a + Math.PI / 2, 0); }
  return {
    object: root,
    update: (f) => {
      const u = smooth((f - f0) / Math.max(1, f1 - f0));
      grow.scale.set(Math.max(0.02, 0.15 + 0.85 * u), Math.max(0.001, u), Math.max(0.02, 0.15 + 0.85 * u));
      grow.visible = u > 0.001;
      crack.visible = f > f0 - 20 && u < 0.4; crack.scale.setScalar(0.4 + clamp01((f - f0 + 20) / 20));
      for (const q of houses) { const bu = pop((f - b0 - q.t * (b1 - b0) * 0.5) / Math.max(1, (b1 - b0) * 0.5)); q.g.visible = bu > 0.001; q.g.scale.setScalar(Math.max(0.001, bu) * 0.65 * R / 5); }
    },
  };
});

// ---------------------------------------------------------------- sleepDragon
// A mountain that is a sleeping dragon: a huge blocky head resting on the ground with the body as a green hill behind it
// (rice terraces on the back). size 1 = head 24 studs long.
//   pos (the snout tip on the ground), yaw (deg; 0 = the snout points to +Z), size, color ("#4a8a6a"), belly ("#d8c890"),
//   horns ("#e8dcb0"), eyes 0..1 (or `eyeOpen`: [f0, f1, peak] to open one eye and close it again), mouth 0..1 (open jaw),
//   hiccups: [frames] the head jolts up and a ring of air bursts out; sneeze: frame of a huge gust from the nostrils,
//   body (true: the hill behind), terraces (true), breathe (slow rise and fall).
vfx.add("sleepDragon", (p, seed) => {
  const S = p.size ?? 1, col = p.color ?? "#4a8a6a", hic: number[] = p.hiccups ?? [], sn = p.sneeze ?? -999;
  const root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 0, -60]) as V3)); root.rotation.y = (p.yaw ?? 0) * d2r;
  const g = new THREE.Group(); g.scale.setScalar(S); root.add(g);
  const skin = M(col, 0.04), belly = M(p.belly ?? "#d8c890"), horn = M(p.horns ?? "#e8dcb0"), dark = M("#1a1410"), mouthM = M("#8a2a3a", 0.1), tooth = M("#f4f0e0");
  const head = new THREE.Group(); g.add(head); head.position.set(0, 0, -12);
  B(head, 12, 7, 11, skin, 0, 3.5, -1);                               // skull
  B(head, 10, 2.4, 9, skin, 0, 7.4, -2);                              // brow plate
  const upper = new THREE.Group(); upper.position.set(0, 4.2, 4.5); head.add(upper);
  B(upper, 8, 3.6, 12, skin, 0, 0, 6);                                // long upper snout
  B(upper, 6.4, 1.2, 10, skin, 0, 2.2, 5);                            // snout ridge
  for (const s of [-1, 1]) {
    B(upper, 1.4, 1.0, 1.4, dark, s * 2.2, 2.0, 10.6);                // nostrils on top of the snout tip
    for (let k = 0; k < 4; k++) B(upper, 0.6, 1.4, 0.6, tooth, s * 3.6, -2.2, 3 + k * 2.4);   // teeth along the lip
  }
  const jaw = new THREE.Group(); jaw.position.set(0, 2.6, 4.5); head.add(jaw);
  B(jaw, 7.4, 2.2, 11.5, belly, 0, -1.1, 5.8); B(jaw, 6.4, 0.5, 10, mouthM, 0, 0.05, 5.8);
  const throat = new THREE.Mesh(new THREE.CircleGeometry(2.2, 20), M("#2a0a12")); throat.position.set(0, 3.4, 4.6); head.add(throat);
  const eyes: THREE.Mesh[] = [], lids: THREE.Mesh[] = [];
  for (const s of [-1, 1]) {
    B(head, 2.6, 2.6, 3.2, skin, s * 5.4, 6.6, 3.6);                  // eye bump
    const e = B(head, 0.3, 2.0, 2.6, M("#f2c030", 0.7), s * 6.75, 6.4, 3.6); eyes.push(e);
    const l = B(head, 0.36, 2.1, 2.7, M(col, 0.0), s * 6.78, 6.4, 3.6); lids.push(l);
    const hn = new THREE.Mesh(new THREE.ConeGeometry(1.1, 9, 6), horn); hn.position.set(s * 3.8, 10.5, -4.5); hn.rotation.set(-1.0, 0, s * 0.35); hn.castShadow = true; head.add(hn);
    for (let k = 0; k < 3; k++) B(head, 0.5, 2.6 - k * 0.5, 1.6, horn, s * (6.2 + k * 0.5), 3.6 - k * 0.9, -2 - k * 2.2, 0, 0, s * 0.6);   // cheek fins
    const wh = new THREE.Group(); wh.position.set(s * 3.6, 4.2, 15.6); head.add(wh);   // long whiskers from the snout
    for (let k = 0; k < 5; k++) B(wh, 0.4, 0.4, 2.2, horn, s * k * 1.4, -k * 0.5, -k * 0.6, 0, s * 0.9, 0);
  }
  for (let k = 0; k < 4; k++) B(head, 1.2, 2.0 - k * 0.3, 2.2, horn, 0, 9.4 - k * 0.3, -1 - k * 3);   // crest
  const body = new THREE.Group(); g.add(body);
  if (p.body !== false) {
    const hill = M(p.hill ?? "#5a9a4a", 0.02), r = rng(seed);
    for (let k = 0; k < 5; k++) { const w = 34 - k * 3, hh = 18 - k * 2.5; B(body, w, hh, 16, k % 2 ? hill : skin, (r() - 0.5) * 4, hh / 2, -30 - k * 15); }
    for (let k = 0; k < 6; k++) B(body, 6, 3, 3, horn, 0, 18 - Math.abs(k - 2) * 1.5, -26 - k * 11);   // spine plates
    if (p.terraces !== false) for (let k = 0; k < 6; k++) B(body, 26 - k * 2.4, 0.5, 3.4, M("#8ad04a", 0.06), 0, 18.2 - k * 0.2 + (k > 2 ? -2 : 0), -32 - k * 5);
    for (const s of [-1, 1]) { B(body, 7, 4, 8, skin, s * 13, 2, -10); for (let c = 0; c < 3; c++) B(body, 1.4, 1.4, 2.6, horn, s * (11 + c * 2.2), 0.7, -5.2); }   // front claws
  }
  const ring = new THREE.Sprite(additive(disc(), hdr("#ffffff", 0.9))); ring.visible = false; root.add(ring);
  const gust = Array.from({ length: 16 }, () => { const s = new THREE.Sprite(additive(disc(), hdr("#e8f0ff", 0.5))); s.visible = false; root.add(s); return s; });
  return {
    object: root,
    update: (f) => {
      let jolt = 0, rt = -1;
      for (const h of hic) { const t = (f - h) / 10; if (t >= 0 && t < 1) { jolt = Math.max(jolt, Math.sin(t * Math.PI)); rt = (f - h) / 24; } else if (f - h >= 0 && f - h < 24) rt = (f - h) / 24; }
      const br = p.breathe === false ? 0 : Math.sin(f * 0.03) * 0.15;
      head.position.y = (jolt * 3 + br) ; head.rotation.x = -jolt * 0.12;
      const st = (f - sn) / 40;
      const mo = Math.max(p.mouth ?? 0, st > 0 && st < 1 ? Math.sin(st * Math.PI) * 0.5 : 0, jolt * 0.25);
      jaw.rotation.x = mo * 0.5; throat.visible = mo > 0.2;
      let eo = p.eyes ?? 0;
      if (p.eyeOpen) { const [a, b, pk] = p.eyeOpen as number[]; const u = (f - a) / Math.max(1, b - a); eo = u > 0 && u < 1 ? Math.sin(u * Math.PI) * (pk ?? 1) : 0; }
      eyes.forEach((e, i) => { e.scale.y = Math.max(0.05, p.eyeOpen && i === 0 ? 0 : eo) || 0.05; e.visible = !(p.eyeOpen && i === 0) && eo > 0.08; });
      lids.forEach((l, i) => { l.visible = (p.eyeOpen && i === 0) || eo <= 0.08; });
      ring.visible = rt >= 0 && rt < 1;
      if (ring.visible) { ring.position.set(0, (6 + jolt * 3) * S, 6 * S); ring.scale.setScalar(S * (8 + rt * 40)); ring.material.opacity = (1 - rt) * 0.6; }
      gust.forEach((s, k) => {
        const t = (f - sn - k * 1.5) / 30; s.visible = t > 0 && t < 1;
        if (s.visible) { s.position.set((k % 2 ? 1 : -1) * 2.4 * S + (k - 8) * 0.6 * S * t, (6.5 + t * 4) * S, (8 + t * 60) * S); s.scale.setScalar(S * (3 + t * 14)); s.material.opacity = (1 - t) * 0.55; }
      });
    },
  };
});

// ---------------------------------------------------------------- rainbow
// A walkable rainbow bridge: seven bands on a parabola from foot A to foot B.
//   from / to: the two feet [x, y, z]; height (above the higher foot, 20), width (total width of the 7 bands, 3.5),
//   thick (0.4), glow (0.5), grey 0..1, or greyFrom -> greyTo between f0 and f1 (colours drain or come back),
//   drain: true = the colours leave band by band in order (red first) over f0..f1, segments (48), sparkle (true),
//   g0 / g1: the bridge grows out from `from` to `to` between these frames (not set = whole).
// Stage someone on it with rainbowY() in the project script: y(u) = lerp(fromY, toY, u) + 4 * height * u * (1 - u).
vfx.add("rainbow", (p, seed) => {
  const A = new THREE.Vector3(...((p.from ?? [-30, 0, -40]) as V3)), Bv = new THREE.Vector3(...((p.to ?? [30, 0, -40]) as V3));
  const H = p.height ?? 20, W = p.width ?? 3.5, T = p.thick ?? 0.4, gl = p.glow ?? 0.5, n = p.segments ?? 48, f0 = p.f0 ?? 0, f1 = p.f1 ?? 40;
  const cols = ["#e8403a", "#f08a30", "#f2d040", "#4cbf5a", "#3a8ae0", "#4a4ab8", "#9a4ac8"].map((c) => new THREE.Color(c));
  const grey = new THREE.Color("#9a9aa0");
  const root = new THREE.Group();
  const side = new THREE.Vector3().subVectors(Bv, A).setY(0).normalize(); const across = new THREE.Vector3(-side.z, 0, side.x);
  const pt = (u: number) => new THREE.Vector3().lerpVectors(A, Bv, u).add(new THREE.Vector3(0, 4 * H * u * (1 - u), 0));
  const mats = cols.map((c) => new THREE.MeshStandardMaterial({ color: c.clone(), roughness: 0.5, emissive: c.clone(), emissiveIntensity: gl }));
  const segs: { m: THREE.Mesh; u: number }[] = [];
  cols.forEach((_, b) => {
    const off = (b - 3) * (W / 7);
    for (let i = 0; i < n; i++) {
      const a = pt(i / n), c = pt((i + 1) / n), len = a.distanceTo(c);
      const m = new THREE.Mesh(new THREE.BoxGeometry(W / 7 * 1.02, T, len * 1.04), mats[b]);
      m.position.copy(a).lerp(c, 0.5).addScaledVector(across, off); m.lookAt(c.clone().addScaledVector(across, off)); m.receiveShadow = true; root.add(m); segs.push({ m, u: i / n });
    }
  });
  const sp = p.sparkle === false ? [] : Array.from({ length: 30 }, () => { const s = new THREE.Sprite(additive(disc(), hdr("#ffffff", 0.8))); root.add(s); return s; });
  const r = rng(seed), spU = sp.map(() => r()), spO = sp.map(() => (r() - 0.5) * W);
  return {
    object: root,
    update: (f) => {
      const u = clamp01((f - f0) / Math.max(1, f1 - f0));
      const gr = p.g0 === undefined ? 1 : smooth((f - p.g0) / Math.max(1, (p.g1 ?? p.g0 + 30) - p.g0));
      for (const q of segs) q.m.visible = q.u <= gr * 1.0001 - 1e-6 || gr >= 1;
      mats.forEach((m, b) => {
        let g = p.greyFrom !== undefined ? p.greyFrom + (p.greyTo - p.greyFrom) * smooth(u) : (p.grey ?? 0);
        if (p.drain) g = Math.max(p.greyFrom ?? 0, smooth(u * 7 - b));
        const c = cols[b].clone().lerp(grey, g); m.color.copy(c); m.emissive.copy(c); m.emissiveIntensity = gl * (1 - g * 0.85);
      });
      sp.forEach((s, k) => {
        const q = pt((spU[k] + f * 0.003) % 1).addScaledVector(across, spO[k]); s.position.set(q.x, q.y + T, q.z);
        const tw = 0.5 + 0.5 * Math.sin(f * 0.2 + k); const gg = p.grey ?? (p.greyTo ?? 0);
        s.scale.setScalar(0.6 * tw); s.material.opacity = (1 - Math.min(1, gg)) * 0.9;
      });
    },
  };
});
