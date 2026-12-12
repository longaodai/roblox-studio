// Tale wonders (2026-12-11, VN episodes 27-29; shared by both channels): a town inside a snow globe (the dome, snow,
// Warmlings), lightning kept as pets and the Storm King, islands that walk on legs and the giant honey jellyfish.
// Stateless like every effect: what is shown at frame f depends only on f, the params and the seed.
import * as THREE from "three";
import { rng } from "../core/rng";
import { additive, disc, hdr, vfx } from "./index";

type V3 = [number, number, number];
const d2r = Math.PI / 180;
const clamp01 = (u: number) => Math.min(1, Math.max(0, u));
const smooth = (u: number) => { const x = clamp01(u); return x * x * (3 - 2 * x); };
const ramp = (f: number, a: number | undefined, b: number | undefined) => (a === undefined ? 0 : smooth((f - a) / Math.max(1, (b ?? a + 30) - a)));
/** value at frame f: `v`, or `from` → `to` between f0 and f1 */
const anim = (f: number, v: number | undefined, from: number | undefined, to: number | undefined, f0?: number, f1?: number, dflt = 0) =>
  from !== undefined || to !== undefined ? (from ?? dflt) + ((to ?? dflt) - (from ?? dflt)) * ramp(f, f0 ?? 0, f1) : (v ?? dflt);
const M = (c: string, e = 0, rough = 0.85) => new THREE.MeshStandardMaterial({ color: c, roughness: rough, emissive: new THREE.Color(c), emissiveIntensity: e });
const B = (g: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number, rx = 0, ry = 0, rz = 0) => {
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.rotation.set(rx, ry, rz); b.castShadow = b.receiveShadow = true; g.add(b); return b;
};
/** position along a path [{f, pos:[x,z] or [x,y,z]}] */
function along(path: { f: number; pos: number[] }[], f: number): number[] {
  if (f <= path[0].f) return path[0].pos;
  for (let i = 1; i < path.length; i++) if (f <= path[i].f) {
    const a = path[i - 1], b = path[i], u = smooth((f - a.f) / Math.max(1, b.f - a.f));
    return a.pos.map((v, k) => v + (b.pos[k] - v) * u);
  }
  return path[path.length - 1].pos;
}
/** two glowing block eyes on a face plane (z = 0 of g) */
function eyes(g: THREE.Object3D, w: number, h: number, gap: number, color: string, glow = 1.2) {
  const m = M(color, glow); const l = B(g, w, h, w * 0.4, m, -gap / 2, 0, 0); const r = B(g, w, h, w * 0.4, m, gap / 2, 0, 0); return [l, r];
}

// ---------------------------------------------------------------- snowGlobe
// The sky of a snow-globe town: a huge clear dome on a wooden base, seen from inside or out.
//   pos ([0,0,0] centre of the base), r (60), base (true), glass ("#dff2ff"), opacity (0.12),
//   crack (0-1) or crack0 / crack1 (the crack at the top spreading), heal0 / heal1 (an ice web grows over it and the
//   crack goes), tilt (degrees about x) or tiltFrom / tiltTo + t0 / t1, shake: [f0, f1] wobble, mist (0-1 frost).
vfx.add("snowGlobe", (p, seed) => {
  const r = rng(seed + 31), R0 = p.r ?? 60, root = new THREE.Group(), pivot = new THREE.Group();
  root.position.set(...((p.pos ?? [0, 0, 0]) as V3)); root.add(pivot);
  const glass = new THREE.MeshStandardMaterial({ color: p.glass ?? "#dff2ff", roughness: 0.05, metalness: 0.1, transparent: true, opacity: p.opacity ?? 0.12, side: THREE.DoubleSide, depthWrite: false, emissive: new THREE.Color("#cfe8ff"), emissiveIntensity: 0.05 });
  const dome = new THREE.Mesh(new THREE.SphereGeometry(R0, 48, 24, 0, Math.PI * 2, 0, Math.PI * 0.56), glass); pivot.add(dome);
  // a few soft highlight streaks on the glass
  const streak = new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.14, side: THREE.DoubleSide, depthWrite: false });
  for (let k = 0; k < 3; k++) { const s = new THREE.Mesh(new THREE.SphereGeometry(R0 * 0.995, 16, 8, (0.6 + k * 0.18) * Math.PI, 0.05 * Math.PI, 0.12 * Math.PI, 0.3 * Math.PI), streak); pivot.add(s); }
  if (p.base !== false) {
    const wood = M("#6a3e24"), gold = M("#d8b04a", 0.15, 0.4);
    const b1 = new THREE.Mesh(new THREE.CylinderGeometry(R0 * 1.06, R0 * 1.14, 6, 48), wood); b1.position.y = -3.2; pivot.add(b1);
    const b2 = new THREE.Mesh(new THREE.TorusGeometry(R0 * 1.02, 0.8, 8, 64), gold); b2.rotation.x = Math.PI / 2; b2.position.y = -0.2; pivot.add(b2);
  }
  // the crack: jagged white bars radiating from the top
  const crackG = new THREE.Group(); pivot.add(crackG); const cm = M("#eef6ff", 0.35, 0.3), bars: THREE.Mesh[] = [];
  for (let k = 0; k < 7; k++) {
    let a = (k / 7) * Math.PI * 2 + r() * 0.5, el = 0.02, prev = new THREE.Vector3(0, R0, 0);
    for (let s = 0; s < 6; s++) {
      el += 0.05 + r() * 0.04; a += (r() - 0.5) * 0.6;
      const q = new THREE.Vector3(Math.sin(el * Math.PI) * Math.cos(a) * R0, Math.cos(el * Math.PI) * R0, Math.sin(el * Math.PI) * Math.sin(a) * R0).multiplyScalar(0.985);
      const len = prev.distanceTo(q), b = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.2, len), cm);
      b.position.copy(prev).add(q).multiplyScalar(0.5); b.lookAt(q); crackG.add(b); (b as any).userData.k = s / 6; bars.push(b); prev = q;
    }
  }
  // the ice web that heals it: pale glowing discs and rays
  const ice = new THREE.Group(); pivot.add(ice); ice.position.y = R0 * 0.985;
  const im = new THREE.MeshStandardMaterial({ color: "#e8f8ff", emissive: new THREE.Color("#bfe8ff"), emissiveIntensity: 0.25, transparent: true, opacity: 0.55, side: THREE.DoubleSide, depthWrite: false });
  const patch = new THREE.Mesh(new THREE.CircleGeometry(R0 * 0.35, 6), im); patch.rotation.x = Math.PI / 2; ice.add(patch);
  const mist = new THREE.Mesh(new THREE.SphereGeometry(R0 * 0.99, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.56), new THREE.MeshBasicMaterial({ color: "#f4fbff", transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false })); pivot.add(mist);
  return {
    object: root, update: (f) => {
      const c = anim(f, p.crack, p.crack0 !== undefined ? 0 : undefined, p.crack0 !== undefined ? 1 : undefined, p.crack0, p.crack1, 0) * (1 - ramp(f, p.heal0, p.heal1));
      for (const b of bars) b.visible = c > (b as any).userData.k + 0.01;
      const h = p.heal0 !== undefined ? ramp(f, p.heal0, p.heal1) : 0; ice.visible = h > 0.01; ice.scale.setScalar(Math.max(0.01, h));
      const tilt = anim(f, p.tilt, p.tiltFrom, p.tiltTo, p.t0, p.t1, 0); let wob = 0;
      if (p.shake && f >= p.shake[0] && f <= p.shake[1]) wob = Math.sin(f * 0.9) * 7 + Math.sin(f * 1.7) * 3;
      pivot.rotation.set((tilt + wob) * d2r, 0, wob * 0.6 * d2r);
      (mist.material as THREE.MeshBasicMaterial).opacity = 0.45 * (p.mist ?? 0);
    },
  };
});

// ---------------------------------------------------------------- snow
// Falling snowflakes in `box` [w, h, d] around `centre` (centre is the middle of the floor of the box).
//   count (600), size (0.35), speed (0.06 studs a frame), swirl: [f0, f1] flakes whirl upward (a shake), color.
vfx.add("snow", (p, seed) => {
  const r = rng(seed + 7), n = p.count ?? 600, box: V3 = p.box ?? [60, 30, 60], c: V3 = p.centre ?? [0, 0, -10];
  const geo = new THREE.BufferGeometry(), pos = new Float32Array(n * 3), base = Array.from({ length: n }, () => [r(), r(), r(), r()]);
  geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({ color: p.color ?? "#ffffff", size: p.size ?? 0.35, map: disc(), transparent: true, depthWrite: false, opacity: 0.95 });
  const pts = new THREE.Points(geo, mat); pts.frustumCulled = false;
  return {
    object: pts, update: (f) => {
      const sp = p.speed ?? 0.06, sw = p.swirl && f >= p.swirl[0] && f <= p.swirl[1] ? smooth(Math.min(f - p.swirl[0], p.swirl[1] - f) / 15) : 0;
      for (let i = 0; i < n; i++) {
        const [a, b, d, e] = base[i];
        let y = ((b * box[1] - f * sp * (0.6 + e)) % box[1] + box[1]) % box[1];
        let x = (a - 0.5) * box[0] + Math.sin(f * 0.03 + e * 9) * 0.8, z = (d - 0.5) * box[2];
        if (sw > 0) { const ang = f * 0.08 + e * 6.28, rad = 4 + a * box[0] * 0.45; x = x * (1 - sw) + Math.cos(ang) * rad * sw; z = z * (1 - sw) + Math.sin(ang) * rad * sw; y = y * (1 - sw) + ((b * box[1] + f * 0.25) % box[1]) * sw; }
        pos[i * 3] = c[0] + x; pos[i * 3 + 1] = c[1] + y; pos[i * 3 + 2] = c[2] + z;
      }
      geo.attributes.position.needsUpdate = true;
    },
  };
});

// ---------------------------------------------------------------- warmlings
// Small round orange creatures, warm as a stove, with two dark eyes and a soft glow.
//   count (16), size (0.9), centre, box [w, h, d]; mode "roam" (hopping about in the box), "pour" (from `from` [x,y,z]
//   spilling down into the box between f0 and f1, then roaming), "huddle" (gathered close around `to`),
//   "home" (flying from the box to `to` and shrinking into it between f0 and f1). color ("#ff9a3a").
vfx.add("warmlings", (p, seed) => {
  const r = rng(seed + 3), n = p.count ?? 16, S = p.size ?? 0.9, box: V3 = p.box ?? [16, 2, 12], c: V3 = p.centre ?? [0, 0, 0];
  const root = new THREE.Group(), body = M(p.color ?? "#ff9a3a", 0.9, 0.6), eye = M("#2a140a"), cheek = M("#ff5a3a", 0.6);
  const items = Array.from({ length: n }, (_, i) => {
    const g = new THREE.Group(); root.add(g);
    const s = new THREE.Mesh(new THREE.SphereGeometry(0.5 * S, 12, 10), body); s.scale.set(1, 0.85, 1); g.add(s);
    B(g, 0.1 * S, 0.18 * S, 0.06, eye, -0.16 * S, 0.06 * S, 0.45 * S); B(g, 0.1 * S, 0.18 * S, 0.06, eye, 0.16 * S, 0.06 * S, 0.45 * S);
    B(g, 0.12 * S, 0.06 * S, 0.06, cheek, -0.28 * S, -0.08 * S, 0.4 * S); B(g, 0.12 * S, 0.06 * S, 0.06, cheek, 0.28 * S, -0.08 * S, 0.4 * S);
    const h = new THREE.Sprite(additive(disc(), hdr("#ff9a3a", 0.35))); h.scale.setScalar(2.4 * S); g.add(h);
    return { g, x: (r() - 0.5) * box[0], z: (r() - 0.5) * box[2], ph: r() * 6.28, sp: 0.5 + r(), lag: r() };
  });
  return {
    object: root, update: (f) => {
      const mode = p.mode ?? "roam";
      for (const q of items) {
        const hop = Math.abs(Math.sin(f * 0.12 * q.sp + q.ph)) * 0.8 * S;
        let x = c[0] + q.x + Math.sin(f * 0.01 * q.sp + q.ph) * 2, y = c[1] + hop, z = c[2] + q.z + Math.cos(f * 0.013 * q.sp + q.ph) * 2, sc = 1;
        if (mode === "huddle" && p.to) { const a = q.ph, rad = 1.2 + q.lag * 2.2; x = p.to[0] + Math.cos(a) * rad; z = p.to[2] + Math.sin(a) * rad; y = p.to[1] + hop * 0.5 + q.lag * 2.5; }
        if (mode === "pour" && p.from) { const u = clamp01((f - (p.f0 ?? 0) - q.lag * ((p.f1 ?? 60) - (p.f0 ?? 0)) * 0.6) / 30); const fr = p.from as V3;
          x = fr[0] + (x - fr[0]) * u; z = fr[2] + (z - fr[2]) * u; y = fr[1] + (y - fr[1]) * u - Math.sin(u * Math.PI) * -3; sc = u > 0 ? 1 : 0; }
        if (mode === "home" && p.to) { const u = smooth((f - (p.f0 ?? 0) - q.lag * 20) / Math.max(1, (p.f1 ?? 60) - (p.f0 ?? 0)));
          x += (p.to[0] - x) * u; y += (p.to[1] - y) * u + Math.sin(u * Math.PI) * 4; z += (p.to[2] - z) * u; sc = 1 - u * 0.9; }
        q.g.position.set(x, y + 0.45 * S, z); q.g.scale.setScalar(Math.max(0.001, sc)); q.g.visible = sc > 0.01;
        q.g.rotation.y = Math.sin(f * 0.05 + q.ph) * 0.6;
      }
    },
  };
});

// ---------------------------------------------------------------- bolts (lightning pets)
// Living lightning: zigzag bodies of glowing segments with two white eyes at the head, crackling.
//   One creature: `pos` or `path` [{f, pos:[x,y,z]}], len (3), size (1: thickness), color ("#ffe95a"), yaw, face (true).
//   A flock (count > 1): centre, box, count; mode "swarm" (darting about), "suck" (from the box to `to` between f0, f1),
//   "dive" (from `to` down into the box between f0 and f1), "freeze" (still, all heads turned toward `look`).
vfx.add("bolts", (p, seed) => {
  const r = rng(seed + 11), n = p.count ?? 1, L = p.len ?? 3, S = p.size ?? 1, root = new THREE.Group();
  const col = p.color ?? "#ffe95a", mat = M(col, L > 5 ? 1.1 : 2.2, 0.3), eyeM = M("#ffffff", 2), pupil = M("#1a1a40");
  const box: V3 = p.box ?? [30, 10, 30], c: V3 = p.centre ?? [0, 10, -10];
  const make = () => {
    const g = new THREE.Group(), segs: THREE.Mesh[] = [], k = 6;
    for (let i = 0; i < k; i++) { const s = B(g, 0.22 * S, 0.22 * S, L / k * 1.25, mat, 0, 0, 0); s.castShadow = false; segs.push(s); }
    const head = new THREE.Group(); g.add(head);
    B(head, 0.22 * S, 0.26 * S, 0.1, eyeM, -0.16 * S, 0.14 * S, 0.05); B(head, 0.22 * S, 0.26 * S, 0.1, eyeM, 0.16 * S, 0.14 * S, 0.05);
    B(head, 0.09 * S, 0.12 * S, 0.06, pupil, -0.16 * S, 0.12 * S, 0.1); B(head, 0.09 * S, 0.12 * S, 0.06, pupil, 0.16 * S, 0.12 * S, 0.1);
    const halo = new THREE.Sprite(additive(disc(), hdr(col, L > 5 ? 0.18 : 0.5))); halo.scale.setScalar(Math.min(L * 1.6, 6)); g.add(halo);
    root.add(g); return { g, segs, head, halo, ph: r() * 6.28, x: (r() - 0.5) * box[0], y: (r() - 0.5) * box[1], z: (r() - 0.5) * box[2], lag: r() };
  };
  const items = Array.from({ length: n }, make);
  const shape = (q: ReturnType<typeof make>, f: number) => {   // zigzag body along local -z, head at +z
    const k = q.segs.length; let px = 0, py = 0, pz = 0;
    for (let i = 0; i < k; i++) {
      const jx = ((Math.floor(f / 3) + i * 7 + q.ph * 10) % 5 - 2) * 0.12 * S * (i % 2 ? 1 : -1), z1 = -(i + 1) * (L / k);
      const nx = jx + Math.sin(f * 0.2 + i + q.ph) * 0.15 * L, ny = Math.cos(f * 0.17 + i * 1.3 + q.ph) * 0.1 * L;
      const s = q.segs[i]; s.position.set((px + nx) / 2, (py + ny) / 2, (pz + z1) / 2); s.lookAt(nx, ny, z1); px = nx; py = ny; pz = z1;
    }
    q.head.position.set(0, 0, 0.1); q.halo.material.opacity = 0.7 + 0.3 * Math.sin(f * 0.9 + q.ph);
  };
  return {
    object: root, update: (f, cam) => {
      for (const q of items) {
        shape(q, f);
        let at: number[];
        if (n === 1) at = p.path ? along(p.path, f) : (p.pos ?? [0, 5, 0]);
        else {
          const mode = p.mode ?? "swarm";
          const sw = [c[0] + q.x + Math.sin(f * 0.04 + q.ph) * 3, c[1] + q.y + Math.sin(f * 0.07 + q.ph) * 1.5, c[2] + q.z + Math.cos(f * 0.05 + q.ph) * 3];
          at = sw;
          if ((mode === "suck" || mode === "dive") && p.to) {
            let u = smooth((f - (p.f0 ?? 0) - q.lag * ((p.f1 ?? 60) - (p.f0 ?? 0)) * 0.5) / Math.max(1, ((p.f1 ?? 60) - (p.f0 ?? 0)) * 0.5));
            if (mode === "dive") u = 1 - u;
            at = sw.map((v, i) => v + (p.to[i] - v) * u); q.g.scale.setScalar(mode === "suck" ? 1 - u * 0.6 : 1);
          }
          if (mode === "freeze") at = [c[0] + q.x, c[1] + q.y, c[2] + q.z];
        }
        q.g.position.set(at[0], at[1], at[2]);
        const look = p.look ?? (n === 1 && p.path ? along(p.path, f + 3) : null);
        if (look) q.g.lookAt(look[0], look[1], look[2]); else q.g.lookAt(cam.position);
        if (n === 1 && p.yaw !== undefined && !p.path && !p.look) q.g.rotation.set(0, p.yaw * d2r, 0);
      }
    },
  };
});

// ---------------------------------------------------------------- stormKing
// A mountain-sized black storm cloud with glowing eyes, a mouth, and a crown of lightning spikes.
//   pos, size (1: about 30 studs wide) or sizeFrom / sizeTo + s0 / s1 (shrinks), eyes ("#fff27a"), open (0-1 mouth)
//   or open0 / open1, crown (1: spikes lit; 0: dark) or crownFrom / crownTo + c0 / c1, strikes: [{f, to:[x,y,z]}]
//   (a bolt from the cloud to the point for 8 frames), face (true), puff (0.3 breathing), sad (0-1: eyes droop).
vfx.add("stormKing", (p, seed) => {
  const r = rng(seed + 5), root = new THREE.Group(), body = new THREE.Group(); root.add(body);
  root.position.set(...((p.pos ?? [0, 30, -60]) as V3));
  const dark = new THREE.MeshStandardMaterial({ color: "#3a3c4a", roughness: 1, emissive: new THREE.Color("#1a1c2a"), emissiveIntensity: 0.4 });
  const puffs: { m: THREE.Mesh; s: number; ph: number }[] = [];
  for (let i = 0; i < 26; i++) {
    const a = r() * Math.PI * 2, rad = r() * 13, s = 5 + r() * 6;
    const m = new THREE.Mesh(new THREE.SphereGeometry(1, 14, 10), dark); m.position.set(Math.cos(a) * rad * 1.2, (r() - 0.5) * 9, Math.sin(a) * rad * 0.5 - 3);
    m.scale.setScalar(s); body.add(m); puffs.push({ m, s, ph: r() * 6 });
  }
  const face = new THREE.Group(); face.position.set(0, 1, 15.5); body.add(face);
  const eyeM = M(p.eyes ?? "#fff27a", 2.2);
  const eL = B(face, 4.4, 2.6, 0.6, eyeM, -5, 2.4, 0), eR = B(face, 4.4, 2.6, 0.6, eyeM, 5, 2.4, 0);
  const mouth = B(face, 7, 1.2, 0.6, M("#0a0a14"), 0, -3, 0.1);
  const inner = B(face, 6, 1.0, 0.5, M("#ffe95a", 1.4), 0, -3, 0.25);
  const crown = new THREE.Group(); crown.position.set(0, 12, 0); body.add(crown); const cm = M("#ffe95a", 2.4, 0.3), spikes: THREE.Mesh[] = [];
  for (let i = 0; i < 7; i++) { const x = (i - 3) * 3.2, h = i % 2 ? 4 : 6.5; const s = B(crown, 0.8, h, 0.8, cm, x, h / 2, 0, 0, 0, (i - 3) * 0.08); spikes.push(s); const z = B(crown, 0.6, h * 0.5, 0.6, cm, x + 0.6, h * 0.75, 0, 0, 0, 0.6); spikes.push(z); }
  B(crown, 24, 1.2, 1.2, cm, 0, 0, 0);
  const strike = new THREE.Group(); root.add(strike); const sm = M("#fffbe0", 3, 0.2), segs: THREE.Mesh[] = [];
  for (let i = 0; i < 10; i++) { const s = B(strike, 0.5, 0.5, 1, sm, 0, 0, 0); s.castShadow = false; segs.push(s); }
  const flash = new THREE.PointLight("#e8e8ff", 0, 200, 1.2); root.add(flash);
  return {
    object: root, update: (f) => {
      const sz = anim(f, p.size, p.sizeFrom, p.sizeTo, p.s0, p.s1, 1); body.scale.setScalar(Math.max(0.01, sz));
      for (const q of puffs) q.m.scale.setScalar(q.s * (1 + (p.puff ?? 0.3) * 0.08 * Math.sin(f * 0.05 + q.ph)));
      const op = anim(f, p.open, p.open0 !== undefined ? 0 : undefined, p.open0 !== undefined ? 1 : undefined, p.open0, p.open1, 0.2);
      mouth.scale.set(1, 1 + op * 4, 1); inner.scale.set(1, 1 + op * 3.5, 1); inner.visible = op > 0.15;
      const sad = p.sad ?? 0; eL.rotation.z = -sad * 0.4; eR.rotation.z = sad * 0.4; const blink = (f + 40) % 150 < 5 ? 0.15 : 1; eL.scale.y = eR.scale.y = blink * (1 - sad * 0.4);
      const cr = anim(f, p.crown, p.crownFrom, p.crownTo, p.c0, p.c1, 1); for (const s of spikes) { s.visible = cr > 0.05; s.scale.y = Math.max(0.05, cr); }
      (cm as THREE.MeshStandardMaterial).emissiveIntensity = 2.4 * cr * (0.8 + 0.2 * Math.sin(f * 0.7));
      let on = null as null | { f: number; to: number[] };
      for (const s of p.strikes ?? []) if (f >= s.f && f < s.f + 8) on = s;
      strike.visible = !!on; flash.intensity = on ? 4000 * (1 - (f - on.f) / 8) : 0;
      if (on) {
        const a = new THREE.Vector3(0, -6 * sz, 2), b = new THREE.Vector3(on.to[0] - root.position.x, on.to[1] - root.position.y, on.to[2] - root.position.z); let prev = a.clone();
        const rr = rng(on.f * 13 + 1);
        for (let i = 0; i < segs.length; i++) {
          const u = (i + 1) / segs.length, q = a.clone().lerp(b, u); if (i < segs.length - 1) q.add(new THREE.Vector3((rr() - 0.5) * 4, 0, (rr() - 0.5) * 2));
          const s = segs[i]; s.position.copy(prev).add(q).multiplyScalar(0.5); s.scale.z = prev.distanceTo(q); s.lookAt(q.clone().add(root.position)); prev = q;
        }
      }
    },
  };
});

// ---------------------------------------------------------------- walkingIsland
// An island on stubby stone legs that wades through the sea: sand rim, grass top, palms, little houses.
//   pos [x, z] or path [{f, pos:[x,z]}], yaw (or faces along the path), size (1: about 16 studs across), houses (3),
//   palms (3), seaY (0: the water line), sink (0-1 how far it has sunk) or sinkFrom / sinkTo + k0 / k1, step (true),
//   stuck (true: legs struggle but it doesn't move), face: false | true (two eyes in the cliff: open (0-1) or
//   open0 / open1, wink frame), rock (true: a lookout rock at the front tip), roofs (colours), pace (step speed, 0.12).
vfx.add("walkingIsland", (p, seed) => {
  const r = rng(seed + 17), S = p.size ?? 1, R0 = 8 * S, root = new THREE.Group(), body = new THREE.Group(); root.add(body);
  const sand = M("#e8d49a"), grass = M("#5cb85a"), rockM = M("#8a8478"), trunk = M("#8a5a34"), leaf = M("#3a9a4a");
  const top = new THREE.Mesh(new THREE.CylinderGeometry(R0, R0 * 0.92, 2.2 * S, 18), sand); top.position.y = 1.1 * S; body.add(top);
  const g2 = new THREE.Mesh(new THREE.CylinderGeometry(R0 * 0.82, R0 * 0.82, 0.6 * S, 18), grass); g2.position.y = 2.4 * S; body.add(g2);
  const under = new THREE.Mesh(new THREE.CylinderGeometry(R0 * 0.9, R0 * 0.5, 5 * S, 14), rockM); under.position.y = -2.5 * S; body.add(under);
  for (let i = 0; i < 5; i++) { const a = r() * 6.28, d = R0 * (0.75 + r() * 0.2); B(body, 2 * S, 1.6 * S, 2 * S, rockM, Math.cos(a) * d, 2.4 * S, Math.sin(a) * d, 0, r() * 3, 0); }
  const roofs: string[] = p.roofs ?? ["#d84a3a", "#3a7ad8", "#f0b43a", "#8a4ad8"];
  for (let i = 0; i < (p.houses ?? 3); i++) {
    const a = (i / (p.houses ?? 3)) * 6.28 + 0.6, d = R0 * 0.45, hx = Math.cos(a) * d, hz = Math.sin(a) * d, s = S * (0.9 + r() * 0.3);
    B(body, 3 * s, 2.6 * s, 3 * s, M("#f4ead8"), hx, 2.7 * S + 1.3 * s, hz, 0, -a, 0);
    const roof = new THREE.Mesh(new THREE.ConeGeometry(2.4 * s, 1.8 * s, 4), M(roofs[i % roofs.length])); roof.position.set(hx, 2.7 * S + 2.6 * s + 0.9 * s, hz); roof.rotation.y = Math.PI / 4 - a; body.add(roof);
  }
  for (let i = 0; i < (p.palms ?? 3); i++) {
    const a = r() * 6.28, d = R0 * (0.55 + r() * 0.25), x = Math.cos(a) * d, z = Math.sin(a) * d, h = (4 + r() * 2) * S;
    B(body, 0.5 * S, h, 0.5 * S, trunk, x, 2.7 * S + h / 2, z, 0, 0, (r() - 0.5) * 0.3);
    for (let k = 0; k < 5; k++) B(body, 0.4 * S, 0.2 * S, 2.6 * S, leaf, x + Math.cos(k * 1.26) * 1.1 * S, 2.7 * S + h, z + Math.sin(k * 1.26) * 1.1 * S, -0.35, -k * 1.26 + Math.PI / 2, 0);
  }
  if (p.rock) { B(body, 2.4 * S, 3 * S, 2.4 * S, rockM, 0, 2.7 * S + 1.5 * S, R0 * 0.72); }
  const legs: THREE.Group[] = [];
  for (let i = 0; i < 4; i++) {
    const lg = new THREE.Group(); const a = (i + 0.5) * Math.PI / 2; lg.position.set(Math.cos(a) * R0 * 0.55, -4 * S, Math.sin(a) * R0 * 0.55); body.add(lg);
    B(lg, 2.2 * S, 7 * S, 2.2 * S, rockM, 0, -3.5 * S, 0); B(lg, 3 * S, 1.2 * S, 3.4 * S, rockM, 0, -7 * S, 0.5 * S); legs.push(lg);
  }
  const face = new THREE.Group(); face.position.set(0, 1.1 * S, R0 * 1.0 + 0.15); body.add(face);
  const lids: THREE.Mesh[] = [];
  if (p.face) {
    const white = M("#fffbe8", 0.15), iris = M("#2a1a10"), lid = M("#5a4a34");
    for (const sx of [-1, 1]) {
      B(face, 2.6 * S, 1.8 * S, 0.3, white, sx * 2.6 * S, 0, 0); B(face, 1 * S, 1.2 * S, 0.3, iris, sx * 2.6 * S, -0.1 * S, 0.2);
      lids.push(B(face, 2.9 * S, 2 * S, 0.3, lid, sx * 2.6 * S, 0, 0.35));
    }
  }
  return {
    object: root, update: (f) => {
      const at = p.path ? along(p.path, f) : (p.pos ?? [0, 0]); const nx = p.path ? along(p.path, f + 5) : null;
      root.position.set(at[0], (p.seaY ?? 0), at[1]);
      if (p.yaw !== undefined) root.rotation.y = p.yaw * d2r; else if (nx && (nx[0] !== at[0] || nx[1] !== at[1])) root.rotation.y = Math.atan2(nx[0] - at[0], nx[1] - at[1]);
      const sink = anim(f, p.sink, p.sinkFrom, p.sinkTo, p.k0, p.k1, 0), moving = !!p.path || !!p.stuck;
      const stepK = p.step === false || !moving ? 0 : 1, sp = p.pace ?? (p.stuck ? 0.35 : 0.12);
      body.position.y = 3.5 * S - sink * 5 * S + stepK * Math.abs(Math.sin(f * sp)) * 0.5 * S;
      body.rotation.z = stepK * Math.sin(f * sp) * (p.stuck ? 0.05 : 0.03); body.rotation.x = stepK * Math.cos(f * sp) * 0.02;
      legs.forEach((lg, i) => { lg.rotation.x = stepK * Math.sin(f * sp + (i % 2) * Math.PI) * 0.45; });
      if (p.face) {
        let op = anim(f, p.open, p.open0 !== undefined ? 0 : undefined, p.open0 !== undefined ? 1 : undefined, p.open0, p.open1, 0);
        if (p.wink !== undefined && f >= p.wink && f < p.wink + 12) op = 0;
        lids.forEach((l, i) => { const o = i === 1 && p.wink !== undefined && f >= p.wink && f < p.wink + 12 ? 0 : op; l.scale.y = Math.max(0.02, 1 - o); l.position.y = (1 - (1 - o)) * 0.9 * S; });
        if (p.wink !== undefined && f >= p.wink && f < p.wink + 12) lids[0].scale.y = Math.max(0.02, 1 - anim(f, p.open, undefined, undefined, 0, 0, 1));
      }
    },
  };
});

// ---------------------------------------------------------------- jellyfish
// A giant golden jellyfish: a glowing translucent bell with soft stripes and long trailing ribbons.
//   pos, size (1: bell 40 studs across), color ("#f8c43a"), glow (0.5), pulse (true), roll (frame: rolls over slowly
//   for 90 frames), bubble (frame: a big golden bubble rises from it), sleep (true: two closed-eye arcs on the bell).
vfx.add("jellyfish", (p, seed) => {
  const S = p.size ?? 1, R0 = 20 * S, root = new THREE.Group(), body = new THREE.Group(); root.add(body);
  root.position.set(...((p.pos ?? [0, -6, -20]) as V3)); const col = p.color ?? "#f8c43a";
  const bellM = new THREE.MeshStandardMaterial({ color: col, roughness: 0.3, emissive: new THREE.Color(col), emissiveIntensity: p.glow ?? 0.5, transparent: true, opacity: 0.72, side: THREE.DoubleSide, depthWrite: false });
  const bell = new THREE.Mesh(new THREE.SphereGeometry(R0, 40, 20, 0, Math.PI * 2, 0, Math.PI * 0.5), bellM); bell.scale.y = 0.55; body.add(bell);
  const stripeM = M("#fff0b0", 0.9);
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; const s = new THREE.Mesh(new THREE.TorusGeometry(R0 * 0.99, 0.25 * S, 4, 24, Math.PI * 0.5), stripeM); s.rotation.set(0, a, Math.PI / 2); s.scale.set(0.55, 1, 1); body.add(s); }
  const ribbons: THREE.Mesh[] = [], rm = new THREE.MeshStandardMaterial({ color: col, emissive: new THREE.Color(col), emissiveIntensity: 0.6, transparent: true, opacity: 0.6, depthWrite: false });
  for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, d = R0 * (0.3 + (i % 3) * 0.2); const m = B(body, 0.6 * S, R0 * 1.2, 0.6 * S, rm, Math.cos(a) * d, -R0 * 0.6, Math.sin(a) * d); m.castShadow = false; ribbons.push(m); }
  const lids = new THREE.Group(); body.add(lids); lids.visible = p.sleep !== false;
  const lm = M("#8a5a14");
  for (const sx of [-1, 1]) for (let k = 0; k < 3; k++) B(lids, 1.4 * S, 0.5 * S, 0.5 * S, lm, sx * R0 * 0.22 + (k - 1) * 1.3 * S, R0 * 0.5 - Math.abs(k - 1) * 0.4 * S, R0 * 0.42);
  const bub = new THREE.Mesh(new THREE.SphereGeometry(4 * S, 20, 14), new THREE.MeshStandardMaterial({ color: "#ffe07a", emissive: new THREE.Color("#ffd04a"), emissiveIntensity: 0.9, transparent: true, opacity: 0.6, roughness: 0.1, depthWrite: false })); root.add(bub);
  return {
    object: root, update: (f) => {
      const pu = p.pulse === false ? 0 : Math.sin(f * 0.05) * 0.04; bell.scale.set(1 + pu, 0.55 - pu, 1 + pu);
      ribbons.forEach((m, i) => { m.rotation.x = Math.sin(f * 0.03 + i) * 0.15; m.rotation.z = Math.cos(f * 0.025 + i * 2) * 0.15; });
      body.rotation.z = p.roll !== undefined ? Math.sin(ramp(f, p.roll, p.roll + 90) * Math.PI) * 0.35 : 0;
      const bu = p.bubble !== undefined ? clamp01((f - p.bubble) / 90) : -1; bub.visible = bu >= 0 && bu < 1;
      if (bub.visible) { bub.position.set(0, R0 * 0.5 + bu * 30, R0 * 0.2); bub.scale.setScalar(0.3 + bu * 1.2); }
    },
  };
});
