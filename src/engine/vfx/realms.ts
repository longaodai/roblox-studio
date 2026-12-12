// Realm wonders (2026-12-11, VN episodes 24-26; shared by both channels): lantern trees whose lanterns glow with their
// owner's heart, the Hungry Shadow that eats light, glass camels and the Glass Serpent of the singing desert, and the
// cracked mirrors of the Mirror City. Stateless like every effect: what is shown at frame f depends only on f and the seed.
import * as THREE from "three";
import { rng } from "../core/rng";
import { additive, disc, hdr, vfx } from "./index";

type V3 = [number, number, number];
const d2r = Math.PI / 180;
const clamp01 = (u: number) => Math.min(1, Math.max(0, u));
const smooth = (u: number) => { const x = clamp01(u); return x * x * (3 - 2 * x); };
const ramp = (f: number, a: number | undefined, b: number | undefined) => (a === undefined ? 0 : smooth((f - a) / Math.max(1, (b ?? a + 30) - a)));
const M = (c: string, e = 0, rough = 0.85) => new THREE.MeshStandardMaterial({ color: c, roughness: rough, emissive: new THREE.Color(c), emissiveIntensity: e });
const B = (g: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number, rx = 0, ry = 0, rz = 0) => {
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.rotation.set(rx, ry, rz); b.castShadow = b.receiveShadow = true; g.add(b); return b;
};
const HEART: Record<string, string> = { yellow: "#ffcf4a", red: "#ff4a3a", blue: "#7ad0ff", purple: "#9a4ae0", silver: "#a8bce0", off: "#3a3430" };
const col = (c: string) => HEART[c] ?? c;

/** one paper lantern: a body that glows, dark caps, a soft halo sprite. Returns a setter for colour and brightness. */
function lanternMesh(g: THREE.Object3D, s = 1) {
  const body = new THREE.MeshStandardMaterial({ color: "#ffcf4a", roughness: 0.6, emissive: new THREE.Color("#ffcf4a"), emissiveIntensity: 1 });
  const cap = M("#2a1a14");
  const l = new THREE.Group(); g.add(l);
  const b = new THREE.Mesh(new THREE.CylinderGeometry(0.42 * s, 0.42 * s, 0.9 * s, 8), body); l.add(b);
  const b2 = new THREE.Mesh(new THREE.CylinderGeometry(0.5 * s, 0.5 * s, 0.5 * s, 8), body); l.add(b2);
  B(l, 0.6 * s, 0.12 * s, 0.6 * s, cap, 0, 0.5 * s, 0); B(l, 0.6 * s, 0.12 * s, 0.6 * s, cap, 0, -0.5 * s, 0); B(l, 0.06, 0.5 * s, 0.06, cap, 0, 0.8 * s, 0);
  const halo = new THREE.Sprite(additive(disc(), hdr("#ffcf4a", 0.6))); halo.scale.setScalar(2.6 * s); l.add(halo);
  const set = (c: string, k: number) => {
    const cc = new THREE.Color(c); body.color.copy(cc).multiplyScalar(0.35 + 0.65 * Math.min(1, k)); body.emissive.copy(cc); body.emissiveIntensity = 1.1 * k;
    halo.material.color.copy(cc).multiplyScalar(0.4 * Math.min(1.2, k)); halo.visible = k > 0.03;
  };
  return { l, set };
}

// ---------------------------------------------------------------- lanternTree
// A gnarled night tree hung with lanterns.
//   pos, height (14), lanterns (12), colors (list of hex or heart names: yellow red blue purple silver off; cycled),
//   lit (1), dark0 / dark1: lanterns are swallowed one by one (top first): they fly to `eat` ([x,y,z]) and vanish,
//   purple0 / purple1: lanterns fade to a dim purple (fear), silver0 / silver1: every lantern turns silver and bright,
//   bark ("#3a2a22"), leaves ("#1f3a36"), sway (0.6).
vfx.add("lanternTree", (p, seed) => {
  const H = p.height ?? 14, n = p.lanterns ?? 12, r = rng(seed);
  const root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 0, -12]) as V3)); root.rotation.y = (p.yaw ?? r() * 360) * d2r;
  const bark = M(p.bark ?? "#3a2a22"), leaf = M(p.leaves ?? "#1f3a36", 0.05);
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.6 * H / 14, 1.2 * H / 14, H, 7), bark); trunk.position.y = H / 2; trunk.castShadow = true; root.add(trunk);
  const tips: THREE.Vector3[] = [];
  for (let k = 0; k < 6; k++) {
    const a = k / 6 * Math.PI * 2 + r(), y = H * (0.55 + 0.4 * r()), L = H * (0.3 + 0.2 * r());
    const br = new THREE.Group(); br.position.set(0, y, 0); br.rotation.set(0, a, 0.9 + r() * 0.4); root.add(br);
    B(br, 0.35 * H / 14, L, 0.35 * H / 14, bark, 0, L / 2, 0);
    const clump = new THREE.Mesh(new THREE.BoxGeometry(L * 0.7, L * 0.45, L * 0.7), leaf); clump.position.set(0, L, 0); clump.castShadow = true; br.add(clump);
    br.updateMatrixWorld(true);
  }
  root.updateMatrixWorld(true);
  for (let k = 0; k < n; k++) {
    const a = r() * Math.PI * 2, rad = H * (0.18 + 0.3 * r()), y = H * (0.42 + 0.45 * r());
    tips.push(new THREE.Vector3(Math.cos(a) * rad, y, Math.sin(a) * rad));
  }
  tips.sort((a, b) => b.y - a.y);
  const cols: string[] = (p.colors ?? ["yellow", "red", "blue", "yellow"]).map(col);
  const ls = tips.map((t, k) => { const q = lanternMesh(root, 0.9 + r() * 0.3); q.l.position.copy(t); return { ...q, home: t.clone(), c: cols[k % cols.length], ph: r() * 6 }; });
  const strings = tips.map((t) => B(root, 0.04, 0.9, 0.04, M("#1a1410"), t.x, t.y + 0.9, t.z));
  const eatW = p.eat ? new THREE.Vector3(...(p.eat as V3)) : null;
  return {
    object: root,
    update: (f) => {
      const dk = p.dark0 === undefined ? 0 : clamp01((f - p.dark0) / Math.max(1, (p.dark1 ?? p.dark0 + 60) - p.dark0));
      const pu = ramp(f, p.purple0, p.purple1), sv = ramp(f, p.silver0, p.silver1);
      root.rotation.z = Math.sin(f * 0.03 + seed) * 0.004 * (p.sway ?? 0.6);
      ls.forEach((q, k) => {
        const order = k / n, gone = clamp01((dk - order) * n);   // 0 home, 1 swallowed
        let c = new THREE.Color(q.c).lerp(new THREE.Color(HEART.purple), pu);
        c = c.lerp(new THREE.Color(HEART.silver), sv);
        const k0 = (p.lit ?? 1) * (1 - pu * 0.6) * (0.85 + 0.15 * Math.sin(f * 0.15 + q.ph)) * (1 - gone);
        q.set("#" + c.getHexString(), Math.max(k0, sv * 0.75));
        let pos = q.home.clone(); pos.y += Math.sin(f * 0.05 + q.ph) * 0.12;
        if (gone > 0 && eatW) { const local = root.worldToLocal(eatW.clone()); pos = pos.lerp(local, smooth(gone)); }
        q.l.position.copy(pos); q.l.visible = gone < 0.98; q.l.scale.setScalar(Math.max(0.001, 1 - gone * 0.7));
        strings[k].visible = gone <= 0;
      });
    },
  };
});

// ---------------------------------------------------------------- lantern
// One lantern on its own: held, hanging, or flying.
//   pos, color (hex or heart name), colorTo + c0 / c1 (change colour), glow (1), glowFrom / glowTo + g0 / g1,
//   size (1), path [{f, pos:[x,y,z]}] (flies along), bob (0.15), face (true: two eyes and a mouth: the old crying lantern),
//   tears (true), wobble (frames: trembles before it bursts into light).
vfx.add("lantern", (p, seed) => {
  const root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 2, -8]) as V3));
  const q = lanternMesh(root, p.size ?? 1);
  if (p.face) {
    const ink = M("#1a1010"), S = p.size ?? 1;
    for (const x of [-0.17, 0.17]) B(q.l, 0.1 * S, 0.14 * S, 0.04, ink, x * S, 0.08 * S, 0.5 * S);
    B(q.l, 0.2 * S, 0.05 * S, 0.04, ink, 0, -0.15 * S, 0.5 * S);
  }
  const tear = p.tears ? Array.from({ length: 2 }, () => { const t = new THREE.Sprite(additive(disc(), hdr("#9ad8ff", 0.9))); root.add(t); return t; }) : [];
  return {
    object: root,
    update: (f) => {
      const cu = ramp(f, p.c0, p.c1), gu = ramp(f, p.g0, p.g1);
      const c = new THREE.Color(col(p.color ?? "yellow")).lerp(new THREE.Color(col(p.colorTo ?? p.color ?? "yellow")), cu);
      const g = p.glowFrom !== undefined ? p.glowFrom + ((p.glowTo ?? 1) - p.glowFrom) * gu : (p.glow ?? 1);
      q.set("#" + c.getHexString(), g * (0.9 + 0.1 * Math.sin(f * 0.2 + seed)));
      let pos = new THREE.Vector3(...((p.pos ?? [0, 2, -8]) as V3));
      if (p.path?.length) {
        const P = p.path as { f: number; pos: V3 }[]; pos = new THREE.Vector3(...P[0].pos);
        for (let i = 1; i < P.length; i++) { if (f <= P[i].f) { pos = new THREE.Vector3(...P[i - 1].pos).lerp(new THREE.Vector3(...P[i].pos), smooth((f - P[i - 1].f) / Math.max(1, P[i].f - P[i - 1].f))); break; } pos = new THREE.Vector3(...P[i].pos); }
      }
      root.position.copy(pos); root.position.y += Math.sin(f * 0.08 + seed) * (p.bob ?? 0.15);
      const w = (p.wobble ?? []).some((a: number) => f >= a && f < a + 20) ? Math.sin(f * 2.4) * 0.15 : 0; root.rotation.z = w;
      tear.forEach((t, k) => { const u = ((f * 0.04 + k * 0.5) % 1); const S = p.size ?? 1; t.position.set((k ? 0.2 : -0.2) * S, (0.0 - u * 0.8) * S, 0.52 * S); t.scale.setScalar(0.18 * S); t.material.opacity = 1 - u; });
    },
  };
});

// ---------------------------------------------------------------- shadowBeast
// The Hungry Shadow: a hill-sized beast of darkness with two glowing eyes and a mouth that swallows light.
//   pos, yaw, size (1 = about 20 studs tall), grow0 / grow1 + growTo (scale up to growTo, 1.6), rise0 / rise1 (crawls up
//   out of the ground), open (mouth 0-1) or open0 / open1 (opens), burp (frames: a jolt), eyes ("#c8a0ff"),
//   shatter (frame: bursts into a cloud of fireflies over 50 frames), inner (true: purple glow in the mouth).
vfx.add("shadowBeast", (p, seed) => {
  const S = p.size ?? 1, r = rng(seed);
  const root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 0, -40]) as V3)); root.rotation.y = (p.yaw ?? 0) * d2r;
  const body = new THREE.Group(); root.add(body);
  const dark = new THREE.MeshStandardMaterial({ color: "#07060c", roughness: 1, emissive: new THREE.Color("#2a1a4a"), emissiveIntensity: 0.25, transparent: true, opacity: 1 });
  const blobs: THREE.Mesh[] = [];
  for (let k = 0; k < 26; k++) {
    const rad = (2.5 + r() * 4) * S, a = r() * Math.PI * 2, d = r() * 6 * S;
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(rad, 0), dark);
    m.position.set(Math.cos(a) * d, rad * 0.8 + r() * 12 * S, Math.sin(a) * d * 0.6 - 2 * S); m.rotation.set(r() * 3, r() * 3, 0); body.add(m); blobs.push(m);
  }
  const head = new THREE.Group(); head.position.set(0, 15 * S, 3 * S); body.add(head);
  const hm = new THREE.Mesh(new THREE.IcosahedronGeometry(6 * S, 1), dark); hm.scale.set(1.3, 0.9, 1); head.add(hm);
  const eyeC = p.eyes ?? "#c8a0ff";
  const eyes = [-1, 1].map((sx) => { const e = new THREE.Mesh(new THREE.SphereGeometry(1.1 * S, 12, 8), M(eyeC, 2.2, 0.4)); e.scale.set(1.4, 0.55, 0.4); e.position.set(sx * 3 * S, 1.6 * S, 5.2 * S); e.rotation.z = -sx * 0.25; head.add(e); return e; });
  const halo = eyes.map((e) => { const s = new THREE.Sprite(additive(disc(), hdr(eyeC, 0.8))); s.scale.setScalar(5 * S); s.position.copy(e.position); head.add(s); return s; });
  const mouth = new THREE.Group(); mouth.position.set(0, -2.4 * S, 5 * S); head.add(mouth);
  const inner = new THREE.Mesh(new THREE.BoxGeometry(7 * S, 1, 0.4), M("#2a0a4a", p.inner === false ? 0 : 1.2, 0.6)); mouth.add(inner);
  const teeth = new THREE.Group(); mouth.add(teeth);
  for (let k = 0; k < 7; k++) { const t = new THREE.Mesh(new THREE.ConeGeometry(0.4 * S, 1.2 * S, 4), M("#1a1424", 0.3)); t.position.set((k - 3) * 0.95 * S, 0, 0.3 * S); t.rotation.x = Math.PI; teeth.add(t); }
  const wisps = Array.from({ length: 40 }, () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: disc(), color: "#0a0814", transparent: true, depthWrite: false, opacity: 0.6 })); body.add(s); return { s, a: r() * 6.28, h: r() * 22 * S, d: (5 + r() * 6) * S, sp: 0.5 + r() }; });
  const flies = Array.from({ length: 160 }, () => { const s = new THREE.Sprite(additive(disc(), hdr(r() < 0.5 ? "#e8ff8a" : "#ffe08a", 1.4))); root.add(s); return { s, v: new THREE.Vector3(r() - 0.5, r() * 0.9 + 0.1, r() - 0.5).normalize().multiplyScalar((0.3 + r() * 0.6) * S), o: new THREE.Vector3((r() - 0.5) * 14 * S, r() * 24 * S, (r() - 0.5) * 8 * S), ph: r() * 6 }; });
  return {
    object: root,
    update: (f) => {
      const gr = 1 + ((p.growTo ?? 1.6) - 1) * ramp(f, p.grow0, p.grow1);
      const ri = p.rise0 === undefined ? 1 : smooth((f - p.rise0) / Math.max(1, (p.rise1 ?? p.rise0 + 60) - p.rise0));
      const sh = p.shatter === undefined ? 0 : clamp01((f - p.shatter) / 50);
      body.scale.setScalar(gr * (1 - sh * 0.3)); body.position.y = -(1 - ri) * 26 * S * gr;
      const breath = 1 + Math.sin(f * 0.06) * 0.03; body.scale.y *= breath;
      const op = p.open0 !== undefined ? ramp(f, p.open0, p.open1) : (p.open ?? 0.3);
      const burp = (p.burp ?? []).some((a: number) => f >= a && f < a + 14) ? 1 : 0;
      inner.scale.y = Math.max(0.2, op * 5 * S + burp * 2); teeth.position.y = op * 2.4 * S + burp; head.rotation.x = -op * 0.18 - burp * 0.2 + Math.sin(f * 0.04) * 0.03;
      dark.opacity = 1 - sh; dark.transparent = sh > 0;
      eyes.forEach((e) => { e.scale.y = 0.55 * (Math.sin(f * 0.05) > 0.97 ? 0.1 : 1); e.visible = sh < 0.6; });
      halo.forEach((h) => { h.visible = sh < 0.6; });
      blobs.forEach((b, k) => { b.position.x += Math.sin(f * 0.02 + k) * 0.002; });
      wisps.forEach((w) => { const a = w.a + f * 0.01 * w.sp; w.s.position.set(Math.cos(a) * w.d, w.h + Math.sin(f * 0.03 + w.a) * 1.5, Math.sin(a) * w.d * 0.6); w.s.scale.setScalar(6 * S); w.s.material.opacity = 0.55 * (1 - sh); });
      flies.forEach((q) => { q.s.visible = sh > 0; const t = (f - (p.shatter ?? 0)); q.s.position.copy(q.o).addScaledVector(q.v, t * 0.9); q.s.position.y += Math.sin(t * 0.1 + q.ph) * 1.2; q.s.scale.setScalar(0.7 * (0.6 + 0.4 * Math.sin(t * 0.3 + q.ph))); q.s.material.opacity = sh > 0 ? Math.min(1, t / 10) * (1 - clamp01((t - 70) / 60)) : 0; });
    },
  };
});

// ---------------------------------------------------------------- camel
// A blocky camel (two humps), optionally of glass.
//   pos, yaw, path [{f, pos:[x,z]}] (walks along, faces its way), size (1 = shoulder at 4 studs), color ("#c8a06a"),
//   glass (true: clear blue glass that glints and tinkles), bob (walk bounce, true when it has a path), saddle (hex).
vfx.add("camel", (p, seed) => {
  const S = p.size ?? 1, r = rng(seed);
  const root = new THREE.Group(); const g = new THREE.Group(); root.add(g); g.scale.setScalar(S);
  const mat = p.glass
    ? new THREE.MeshStandardMaterial({ color: p.color ?? "#bfeaf4", roughness: 0.1, metalness: 0.1, transparent: true, opacity: 0.55, emissive: new THREE.Color(p.color ?? "#bfeaf4"), emissiveIntensity: 0.35 })
    : M(p.color ?? "#c8a06a");
  const dark = p.glass ? M("#5aa8c8", 0.4) : M("#3a2a1a");
  B(g, 2.2, 2, 5, mat, 0, 4.4, 0);                     // body
  B(g, 1.8, 1.4, 1.6, mat, 0, 5.9, -1.1); B(g, 1.8, 1.4, 1.6, mat, 0, 5.9, 1.1);   // humps
  const neck = new THREE.Group(); neck.position.set(0, 4.6, 2.4); g.add(neck);
  B(neck, 1, 3.2, 1, mat, 0, 1.4, 0.7, -0.5); const hd = B(neck, 1.1, 1.1, 2, mat, 0, 3.1, 1.9);
  for (const x of [-0.4, 0.4]) B(hd, 0.18, 0.18, 0.05, dark, x, 0.2, 0.6);
  B(neck, 0.2, 0.4, 0.2, mat, -0.4, 3.8, 1.4); B(neck, 0.2, 0.4, 0.2, mat, 0.4, 3.8, 1.4);
  const legs = [[-0.7, 1.8], [0.7, 1.8], [-0.7, -1.8], [0.7, -1.8]].map(([x, z]) => { const L = new THREE.Group(); L.position.set(x, 3.4, z); g.add(L); B(L, 0.55, 3.4, 0.55, mat, 0, -1.7, 0); B(L, 0.75, 0.25, 0.8, dark, 0, -3.35, 0.1); return L; });
  B(g, 0.2, 1.4, 0.2, mat, 0, 4.2, -2.6, 0.4);   // tail
  if (p.saddle) B(g, 2.4, 0.3, 1.6, M(p.saddle), 0, 6.7, 0);
  const glints = p.glass ? Array.from({ length: 10 }, () => { const s = new THREE.Sprite(additive(disc(), hdr("#ffffff", 1))); g.add(s); return { s, o: new THREE.Vector3((r() - 0.5) * 2.4, 2 + r() * 4.5, (r() - 0.5) * 5), ph: r() * 6 }; }) : [];
  const path = p.path as { f: number; pos: [number, number] }[] | undefined;
  return {
    object: root,
    update: (f) => {
      let x = (p.pos ?? [0, 0, -10])[0], z = (p.pos ?? [0, 0, -10])[2], yaw = (p.yaw ?? 0) * d2r, moving = false;
      if (path?.length) {
        x = path[0].pos[0]; z = path[0].pos[1];
        for (let i = 1; i < path.length; i++) {
          const a = path[i - 1], b = path[i], u = clamp01((f - a.f) / Math.max(1, b.f - a.f));
          const dx = b.pos[0] - a.pos[0], dz = b.pos[1] - a.pos[1]; if (Math.hypot(dx, dz) > 0.01 && (u > 0 || i === 1)) yaw = Math.atan2(dx, dz);
          x = a.pos[0] + dx * u; z = a.pos[1] + dz * u; if (u > 0 && u < 1) moving = true; if (u < 1) break;
        }
      }
      root.position.set(x, (p.pos ?? [0, 0, 0])[1], z); root.rotation.y = yaw;
      const w = moving || p.bob ? 1 : 0, ph = f * 0.22;
      legs.forEach((L, k) => { L.rotation.x = Math.sin(ph + (k === 0 || k === 3 ? 0 : Math.PI)) * 0.35 * w; });
      g.position.y = Math.abs(Math.sin(ph)) * 0.2 * w; neck.rotation.x = Math.sin(ph * 0.5) * 0.08 * w;
      glints.forEach((q) => { q.s.position.copy(q.o); const t = Math.max(0, Math.sin(f * 0.12 + q.ph)); q.s.scale.setScalar(0.5 * t * t); });
    },
  };
});

// ---------------------------------------------------------------- glassSerpent
// The Glass Serpent: a clear glass snake as long as a river that rises out of cracked ground; its belly glows with every
// note it has eaten.
//   pos (the hole), yaw, size (1 = body 2.4 studs thick), height (head height, 26), length (body segments, 40),
//   rise0 / rise1 (comes up), open (mouth 0-1) or open0 / open1, belly (0-1) or belly0 / belly1 (notes inside glow),
//   coughs (frames: head jolts back and the notes in the belly empty out), curl0 / curl1 (sinks into a coil on the
//   ground, the end pose), sway (1), crack (true: a ring of cracked glass around the hole), notes (colours of the belly lights).
vfx.add("glassSerpent", (p, seed) => {
  const S = p.size ?? 1, H = p.height ?? 26, n = p.length ?? 40, r = rng(seed);
  const root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 0, -40]) as V3)); root.rotation.y = (p.yaw ?? 0) * d2r;
  const glass = new THREE.MeshStandardMaterial({ color: "#cdeff6", roughness: 0.08, metalness: 0.1, transparent: true, opacity: 0.5, emissive: new THREE.Color("#9ad8e8"), emissiveIntensity: 0.3 });
  const rim = M("#8ac8d8", 0.5, 0.2);
  const segs = Array.from({ length: n }, (_, i) => { const s = (1 - i / n * 0.45) * 2.4 * S; const m = new THREE.Mesh(new THREE.BoxGeometry(s, s, s * 1.3), glass); root.add(m); const e = new THREE.Mesh(new THREE.BoxGeometry(s * 1.04, s * 0.12, s * 1.34), rim); m.add(e); return m; });
  const head = new THREE.Group(); root.add(head);
  B(head, 3.4 * S, 2.2 * S, 4 * S, glass, 0, 0.4 * S, 1 * S);
  const jaw = new THREE.Group(); jaw.position.set(0, -0.6 * S, -0.6 * S); head.add(jaw); B(jaw, 3 * S, 0.8 * S, 3.6 * S, glass, 0, -0.3 * S, 1.6 * S);
  const eyes = [-1, 1].map((sx) => B(head, 0.6 * S, 0.5 * S, 0.3 * S, M("#7af0ff", 0.9, 0.3), sx * 1.3 * S, 1.2 * S, 2.9 * S));
  const tongue = B(jaw, 0.25 * S, 0.1 * S, 2 * S, M("#ff7aa0", 0.4), 0, 0.2 * S, 3.6 * S);
  const notesC: string[] = p.notes ?? ["#ff5a5a", "#ffb04a", "#ffe04a", "#5ae07a", "#4ab0ff", "#9a6aff", "#ff7ad8"];
  const lights = Array.from({ length: 60 }, (_, k) => { const s = new THREE.Sprite(additive(disc(), hdr(notesC[k % notesC.length], 1.1))); root.add(s); return { s, i: r() * 0.8 + 0.05, o: new THREE.Vector3((r() - 0.5), (r() - 0.5), (r() - 0.5)).multiplyScalar(1.4 * S), ph: r() * 6 }; });
  if (p.crack !== false) for (let k = 0; k < 10; k++) { const a = k / 10 * 6.28 + r(); B(root, 0.4 * S, 0.15, (4 + r() * 6) * S, M("#b8d8e0", 0.05, 0.4), Math.cos(a) * 4 * S, 0.1, Math.sin(a) * 4 * S, 0, -a + Math.PI / 2, 0); }
  // centre line: from the hole up in a lazy S to the head, which leans forward (+z)
  const line = (t: number, f: number, rise: number, curl: number) => {
    const sw = (p.sway ?? 1) * Math.sin(f * 0.04 + t * 4) * 2.2 * S * t;
    const up = new THREE.Vector3(Math.sin(t * 3.2) * 4 * S + sw, H * Math.sin(t * Math.PI / 2) * rise, t * t * 8 * S);
    const cAng = t * Math.PI * 4.2, cR = (3 + (1 - t) * 6) * S;
    const coil = new THREE.Vector3(Math.cos(cAng) * cR, 1.2 * S + t * 4 * S, Math.sin(cAng) * cR);
    return up.lerp(coil, curl);
  };
  return {
    object: root,
    update: (f) => {
      const rise = p.rise0 === undefined ? 1 : smooth((f - p.rise0) / Math.max(1, (p.rise1 ?? p.rise0 + 60) - p.rise0));
      const curl = ramp(f, p.curl0, p.curl1);
      const cough = (p.coughs ?? []).map((a: number) => (f >= a && f < a + 16 ? Math.sin((f - a) / 16 * Math.PI) : 0)).reduce((a: number, b: number) => Math.max(a, b), 0);
      const lastCough = Math.max(-1e9, ...(p.coughs ?? []).filter((a: number) => f >= a));
      const pts = segs.map((_, i) => line(1 - i / n, f, rise, curl));   // segs[0] at the head end
      const top = line(1, f, rise, curl), dir = new THREE.Vector3().subVectors(top, line(0.97, f, rise, curl)).normalize();
      segs.forEach((m, i) => { m.position.copy(pts[i]); const nx = i + 1 < n ? pts[i + 1] : pts[i].clone().add(new THREE.Vector3(0, -1, 0)); m.lookAt(nx); m.visible = pts[i].y > -1; });
      head.position.copy(top).addScaledVector(dir, 1.6 * S); head.position.z -= cough * 2 * S;
      head.lookAt(head.position.clone().add(new THREE.Vector3(0, -0.15 - cough * 0.4 + curl * 0.3, 1)));
      const op = p.open0 !== undefined ? ramp(f, p.open0, p.open1) : (p.open ?? 0); jaw.rotation.x = Math.max(op, cough) * 0.7;
      tongue.visible = op < 0.2 && Math.sin(f * 0.15) > 0.6;
      eyes.forEach((e) => { e.scale.y = Math.sin(f * 0.07 + 1) > 0.96 ? 0.15 : 1; });
      const bel = p.belly0 !== undefined ? ramp(f, p.belly0, p.belly1) : (p.belly ?? 0);
      const empt = p.coughs?.length ? clamp01((f - p.coughs[0]) / Math.max(1, (lastCough - p.coughs[0]) + 20)) : 0;
      lights.forEach((q, k) => {
        const idx = Math.min(n - 1, Math.floor(q.i * n)); q.s.position.copy(pts[idx]).add(q.o); q.s.position.y += Math.sin(f * 0.1 + q.ph) * 0.3 * S;
        const on = bel * (k / lights.length < 1 - empt ? 1 : 0);
        q.s.scale.setScalar(1.1 * S * on * (0.7 + 0.3 * Math.sin(f * 0.2 + q.ph))); q.s.visible = on > 0.02 && pts[idx].y > 0;
      });
    },
  };
});

// ---------------------------------------------------------------- bigMirror
// A standing mirror in a frame; cracks can spread or heal.
//   pos, yaw, w (3), h (6), frame ("#c8a85a"), glass ("#cfe6f4"), glow (0.25: the glass shines), cracks (14),
//   crack (0-1 how much of the crack pattern shows) or crackFrom / crackTo + f0 / f1, shimmer (true), base (true: feet),
//   opacity (1; below 1 the glass is see-through, to show a mirror person standing behind it).
vfx.add("bigMirror", (p, seed) => {
  const W = p.w ?? 3, H = p.h ?? 6, r = rng(seed);
  const root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 0, -8]) as V3)); root.rotation.y = (p.yaw ?? 0) * d2r;
  const fr = M(p.frame ?? "#c8a85a", 0.15, 0.4), t = Math.max(0.25, W * 0.06);
  const y0 = p.base === false ? 0 : 0.6;
  B(root, W + t * 2, t, 0.4, fr, 0, y0 + H + t / 2, 0); B(root, W + t * 2, t, 0.4, fr, 0, y0 - t / 2, 0);
  B(root, t, H, 0.4, fr, -W / 2 - t / 2, y0 + H / 2, 0); B(root, t, H, 0.4, fr, W / 2 + t / 2, y0 + H / 2, 0);
  if (p.base !== false) { B(root, 0.4, y0 + 0.2, 1.6, fr, -W / 2, (y0 + 0.2) / 2, 0); B(root, 0.4, y0 + 0.2, 1.6, fr, W / 2, (y0 + 0.2) / 2, 0); }
  const gm = new THREE.MeshStandardMaterial({ color: p.glass ?? "#cfe6f4", roughness: 0.05, metalness: 0.6, emissive: new THREE.Color(p.glass ?? "#cfe6f4"), emissiveIntensity: p.glow ?? 0.25, transparent: (p.opacity ?? 1) < 1, opacity: p.opacity ?? 1, depthWrite: (p.opacity ?? 1) >= 1 });
  const glass = new THREE.Mesh(new THREE.BoxGeometry(W, H, 0.12), gm); glass.position.set(0, y0 + H / 2, 0); root.add(glass);
  const cm = M("#ffffff", 0.9, 0.2), cracks: THREE.Mesh[] = [];
  // a crack pattern: a jagged main line from top to bottom with branches
  const nC = p.cracks ?? 14; let x = (r() - 0.5) * W * 0.3, y = H;
  for (let k = 0; k < nC; k++) {
    const main = k < nC * 0.55; const nx = main ? x + (r() - 0.5) * W * 0.35 : x + (r() - 0.5) * W * 0.6, ny = main ? y - H / (nC * 0.55) : y - r() * H * 0.15;
    const L = Math.hypot(nx - x, ny - y), m = new THREE.Mesh(new THREE.BoxGeometry(0.07 * Math.max(1, W / 3), L, 0.15), cm);
    m.position.set((x + nx) / 2, y0 + (y + ny) / 2, 0.02); m.rotation.z = Math.atan2(-(nx - x), ny - y); root.add(m); cracks.push(m);
    if (main) { x = Math.max(-W / 2 + 0.2, Math.min(W / 2 - 0.2, nx)); y = Math.max(0.1, ny); }
  }
  const sh = p.shimmer === false ? null : new THREE.Mesh(new THREE.BoxGeometry(W * 0.18, H * 1.2, 0.02), new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.25, depthWrite: false }));
  if (sh) { sh.rotation.z = 0.5; root.add(sh); }
  return {
    object: root,
    update: (f) => {
      const c = p.crackFrom !== undefined ? p.crackFrom + ((p.crackTo ?? 0) - p.crackFrom) * ramp(f, p.f0 ?? 0, p.f1 ?? 60) : (p.crack ?? 0);
      cracks.forEach((m, k) => { m.visible = k < Math.round(c * cracks.length); });
      if (sh) { const u = ((f * 0.006 + seed * 0.13) % 1.6) - 0.3; sh.position.set((u - 0.5) * W * 1.4, y0 + H / 2, 0.08); sh.visible = Math.abs(u - 0.5) < 0.6; sh.scale.y = 0.85; }
    },
  };
});

// ---------------------------------------------------------------- clock
// A round wall or tower clock whose hands turn; speed < 0 runs it backwards.
//   pos, yaw, r (2), color ("#f4ead8"), rim ("#5a4030"), speed (minute hand degrees per frame, 6), glow (0.2).
vfx.add("clock", (p) => {
  const R0 = p.r ?? 2, root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 6, -10]) as V3)); root.rotation.y = (p.yaw ?? 0) * d2r;
  const face = new THREE.Mesh(new THREE.CylinderGeometry(R0, R0, 0.3, 32), M(p.color ?? "#f4ead8", p.glow ?? 0.2)); face.rotation.x = Math.PI / 2; root.add(face);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(R0, R0 * 0.08, 8, 32), M(p.rim ?? "#5a4030")); root.add(rim);
  const ink = M("#2a1a14");
  for (let k = 0; k < 12; k++) { const a = k / 12 * Math.PI * 2; B(root, R0 * 0.06, R0 * (k % 3 ? 0.12 : 0.22), 0.1, ink, Math.sin(a) * R0 * 0.82, Math.cos(a) * R0 * 0.82, 0.18, 0, 0, -a); }
  const mk = (len: number, w: number) => { const g = new THREE.Group(); g.position.z = 0.25; root.add(g); B(g, w, len, 0.08, ink, 0, len / 2, 0); return g; };
  const mn = mk(R0 * 0.75, R0 * 0.06), hr = mk(R0 * 0.5, R0 * 0.09);
  return { object: root, update: (f) => { const a = (p.speed ?? 6) * f * d2r; mn.rotation.z = -a; hr.rotation.z = -a / 12 - 1.2; } };
});
