// Sky and sea wonders (2026-12-12, JP episodes 8-11; shared by both channels): letters that fly as paper cranes and the
// Ink Cloud, falling stars, the Star Herder deer and the little star Potsu, round and square bubbles under the sea, the
// octopus landlady, the giant hermit crab and the sea-floor whirlpool, kites people ride, the wind god's bag and the
// tornado. Stateless like every effect: what is shown at frame f depends only on f, the params and the seed.
import * as THREE from "three";
import { rng } from "../core/rng";
import { additive, disc, hdr, star, vfx } from "./index";

type V3 = [number, number, number];
const d2r = Math.PI / 180;
const clamp01 = (u: number) => Math.min(1, Math.max(0, u));
const smooth = (u: number) => { const x = clamp01(u); return x * x * (3 - 2 * x); };
const ramp = (f: number, a: number | undefined, b: number | undefined) => (a === undefined ? 0 : smooth((f - a) / Math.max(1, (b ?? a + 30) - a)));
const M = (c: string, e = 0, rough = 0.85) => new THREE.MeshStandardMaterial({ color: c, roughness: rough, emissive: new THREE.Color(c), emissiveIntensity: e });
const B = (g: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number, rx = 0, ry = 0, rz = 0) => {
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.rotation.set(rx, ry, rz); b.castShadow = b.receiveShadow = true; g.add(b); return b;
};
function along(path: { f: number; pos: number[] }[], f: number): number[] {
  if (f <= path[0].f) return path[0].pos;
  for (let i = 1; i < path.length; i++) if (f <= path[i].f) {
    const a = path[i - 1], b = path[i], u = smooth((f - a.f) / Math.max(1, b.f - a.f));
    return a.pos.map((v, k) => v + (b.pos[k] - v) * u);
  }
  return path[path.length - 1].pos;
}
/** a flat triangle mesh from three points */
function tri(a: number[], b: number[], c: number[], m: THREE.Material) {
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute([...a, ...b, ...c], 3)); g.computeVertexNormals();
  const mesh = new THREE.Mesh(g, m); mesh.castShadow = true; return mesh;
}

// ---------------------------------------------------------------- cranes (letters that fly)
// Origami cranes: a diamond body, a neck and a tail, two flat wings that flap. Colours per crane.
//   count (20), colors, size [min, max] wingspan in studs, foil (silver metallic), crumpled (a wrinkled lump that hops),
//   ink0 / ink1 (soaked black between the frames), wash0 / wash1 (back to their colours), glow (0).
//   mode "school": circling `centre` on `radius` [rx, rz], heights over `height`;
//        "stream": flying direction `yaw` through `box` around `centre`, wrapping round;
//        "fall":   the stream until `t0`, then dropping to `ground` (y) and lying there;
//        "ground": lying scattered in `box` on `ground`; from `rise` they lift off and fly up and away;
//        "path":   one crane along `path` [{f, pos:[x,y,z]}] (`hop` adds bounces), facing its way;
//        "perch":  one crane at `pos`, `yaw`; `spread` 0..1 opens the wings; `fallAt` slides it down `drop` studs.
vfx.add("cranes", (p, seed) => {
  const r = rng(seed + 41), mode: string = p.mode ?? "stream", n = mode === "path" || mode === "perch" ? 1 : p.count ?? 20;
  const cols: string[] = p.colors ?? ["#ffffff", "#ff9ac0", "#9ad0ff", "#ffe07a", "#a8e8a0", "#c8b0ff"];
  const sz: [number, number] = p.size ?? [0.9, 1.4], centre: V3 = p.centre ?? [0, 8, -10], box: V3 = p.box ?? [30, 8, 24];
  const root = new THREE.Group(), ink = new THREE.Color("#15151c");
  const items = Array.from({ length: n }, (_, i) => {
    const col = new THREE.Color(cols[i % cols.length]);
    const m = new THREE.MeshStandardMaterial({ color: col.clone(), roughness: p.foil ? 0.25 : 0.8, metalness: p.foil ? 0.85 : 0, side: THREE.DoubleSide, flatShading: true,
      emissive: col.clone(), emissiveIntensity: p.glow ?? (p.foil ? 0.12 : 0.06) });
    const s = mode === "perch" || mode === "path" ? (p.size?.[0] ?? sz[0]) : sz[0] + r() * (sz[1] - sz[0]);
    const g = new THREE.Group(), body = new THREE.Group(); g.add(body); body.scale.setScalar(s); root.add(g);
    // body diamond (two triangles meeting at a ridge), neck up-forward, tail up-back, head tip folded down
    body.add(tri([0, 0.12, 0.28], [0.1, -0.05, 0], [0, 0.12, -0.28], m), tri([0, 0.12, 0.28], [-0.1, -0.05, 0], [0, 0.12, -0.28], m));
    body.add(tri([0, 0.1, 0.2], [0.04, 0.02, 0.24], [0, 0.55, 0.55], m), tri([0, 0.1, 0.2], [-0.04, 0.02, 0.24], [0, 0.55, 0.55], m));
    body.add(tri([0, 0.55, 0.55], [0.03, 0.5, 0.58], [0, 0.42, 0.7], m));
    body.add(tri([0, 0.1, -0.2], [0.04, 0.02, -0.24], [0, 0.5, -0.6], m), tri([0, 0.1, -0.2], [-0.04, 0.02, -0.24], [0, 0.5, -0.6], m));
    const wl = new THREE.Group(), wr = new THREE.Group(); body.add(wl, wr);
    wl.add(tri([0, 0.12, 0.2], [0, 0.12, -0.2], [-0.62, 0.1, -0.05], m)); wr.add(tri([0, 0.12, 0.2], [0, 0.12, -0.2], [0.62, 0.1, -0.05], m));
    if (p.crumpled) body.traverse((o) => { const me = o as THREE.Mesh; if (me.isMesh) { const a = me.geometry.attributes.position as THREE.BufferAttribute;
      for (let k = 0; k < a.count; k++) a.setXYZ(k, a.getX(k) * 0.7 + (r() - 0.5) * 0.12, a.getY(k) * 0.8 + (r() - 0.5) * 0.12, a.getZ(k) * 0.7 + (r() - 0.5) * 0.12); me.geometry.computeVertexNormals(); } });
    return { g, body, wl, wr, m, col, s, a: r(), b: r(), c: r(), ph: r() * 6.28, sp: 0.7 + r() * 0.6 };
  });
  const inBox = (q: (typeof items)[number]): V3 => [centre[0] + (q.a - 0.5) * box[0], centre[1] + (q.b - 0.5) * box[1], centre[2] + (q.c - 0.5) * box[2]];
  const yaw0 = (p.yaw ?? 90) * d2r, dir: V3 = [Math.sin(yaw0), 0, Math.cos(yaw0)], spd = p.speed ?? 0.18;
  const streamAt = (q: (typeof items)[number], f: number): V3 => {
    const b = inBox(q), d = f * spd * q.sp, half = box[0] / 2 + 6, along = (((q.a - 0.5) * box[0] + d + half) % (2 * half) + 2 * half) % (2 * half) - half;
    return [centre[0] + dir[0] * along + dir[2] * (q.c - 0.5) * box[2], b[1] + Math.sin(f * 0.05 + q.ph) * 0.6, centre[2] + dir[2] * along - dir[0] * (q.c - 0.5) * box[2]];
  };
  return {
    object: root, update: (f) => {
      const inkU = ramp(f, p.ink0, p.ink1) * (1 - ramp(f, p.wash0, p.wash1)), ground = p.ground ?? 0.15;
      for (const q of items) {
        let pos: V3, yaw = yaw0, flap = Math.sin(f * 0.35 * q.sp + q.ph), roll = 0, pitch = 0, lying = false;
        if (mode === "school") {
          const R = p.radius ?? [10, 6], a = f * 0.012 * q.sp * (p.speed ? p.speed / 0.18 : 1) + q.a * 6.28;
          pos = [centre[0] + Math.cos(a) * R[0] * (0.7 + q.b * 0.3), centre[1] + (q.c - 0.5) * (p.height ?? 4) + Math.sin(f * 0.04 + q.ph) * 0.5, centre[2] + Math.sin(a) * R[1] * (0.7 + q.b * 0.3)];
          yaw = Math.atan2(-Math.sin(a), Math.cos(a)); roll = 0.3;
        } else if (mode === "fall" || mode === "stream") {
          pos = streamAt(q, f);
          if (mode === "fall" && p.t0 !== undefined && f > p.t0 + q.a * 25) {
            const t = f - p.t0 - q.a * 25, p0 = streamAt(q, p.t0 + q.a * 25), u = clamp01(t / 40);
            pos = [p0[0] + dir[0] * u * 3, p0[1] + (ground - p0[1]) * (u * u), p0[2] + dir[2] * u * 3]; flap *= 1 - u; roll = u * 1.2 * (q.b > 0.5 ? 1 : -1); pitch = u * 0.6; lying = u >= 1;
          }
        } else if (mode === "ground") {
          const b = inBox(q); pos = [b[0], ground, b[2]]; yaw = q.ph; flap = 0; lying = true; roll = (q.b - 0.5) * 1.6;
          if (p.rise !== undefined && f > p.rise + q.a * 30) {
            const t = f - p.rise - q.a * 30, u = clamp01(t / 50); lying = false; roll *= 1 - u;
            pos = [b[0] + dir[0] * t * 0.08, ground + u * u * 3 + Math.max(0, t - 50) * 0.12 + q.b * u * 4, b[2] + dir[2] * t * 0.08]; flap = Math.sin(f * 0.35 * q.sp + q.ph) * u; yaw = yaw0;
          }
        } else if (mode === "path") {
          const P = p.path as { f: number; pos: number[] }[]; pos = along(P, f) as V3; const nx = along(P, f + 2);
          if (Math.hypot(nx[0] - pos[0], nx[2] - pos[2]) > 0.001) yaw = Math.atan2(nx[0] - pos[0], nx[2] - pos[2]);
          if (p.hop) pos = [pos[0], pos[1] + Math.abs(Math.sin(f * 0.22)) * p.hop, pos[2]];
          if (p.crumpled) flap = Math.sin(f * 0.6) * 0.6;
        } else {   // perch
          pos = [...(p.pos ?? [0, 10, 0])] as V3; yaw = (p.yaw ?? 0) * d2r;
          const sp = p.spread !== undefined ? p.spread : p.spread0 !== undefined ? 0.15 + 0.85 * ramp(f, p.spread0, p.spread1) : 0.2;
          flap = -0.2 + (1 - sp) * 1.1 + Math.sin(f * 0.06) * 0.08 * sp;
          if (p.flapFrom !== undefined && f > p.flapFrom) flap = Math.sin((f - p.flapFrom) * 0.18) * 0.8;
          if (p.fallAt !== undefined && f > p.fallAt) { const u = clamp01((f - p.fallAt) / (p.fallDur ?? 60)); pos[1] -= (p.drop ?? 10) * u * u; roll = u * 0.9; pitch = u * 0.5; flap = 0.9; }
        }
        q.g.position.set(...pos); q.g.rotation.set(pitch, yaw, roll);
        const fl = lying ? 0.05 : flap; q.wl.rotation.z = fl * 0.9; q.wr.rotation.z = -fl * 0.9;
        if (lying) q.g.position.y = ground + 0.05 * q.s;
        const c = q.col.clone().lerp(ink, inkU * 0.92); q.m.color.copy(c); q.m.emissive.copy(c);
      }
    },
  };
});

// ---------------------------------------------------------------- inkCloud
// A big cloud of black ink with a sad face; when it cries it rains ink (add a `rain` with a dark colour under it).
//   pos, size (24: width), eyes "sad" (closed arcs) or open, tears (true: drops from the eyes), clear0 / clear1 (it
//   turns from ink black to soft white-grey and smiles), read0 / read1 (looks down: eyes open, surprised), seed.
vfx.add("inkCloud", (p, seed) => {
  const r = rng(seed + 9), S = (p.size ?? 24) / 24, root = new THREE.Group(), body = new THREE.Group(); root.add(body);
  root.position.set(...((p.pos ?? [0, 24, -40]) as V3)); body.scale.setScalar(S);
  const inkC = new THREE.Color("#22202a"), clearC = new THREE.Color("#e8ecf4");
  const mat = new THREE.MeshStandardMaterial({ color: inkC.clone(), roughness: 1, emissive: inkC.clone(), emissiveIntensity: 0.12 });
  for (let i = 0; i < 16; i++) {
    const u = i / 15, rad = 3.2 + 3.4 * (1 - Math.abs(u - 0.5) * 1.5) * (0.8 + r() * 0.4);
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(rad, 2), mat); m.position.set((u - 0.5) * 20 + (r() - 0.5) * 2, rad * 0.3 + (r() - 0.5) * 2, (r() - 0.5) * 5 - 1); m.scale.set(1.2, 0.85, 1); body.add(m);
  }
  const face = new THREE.Group(); face.position.set(0, 1.2, 6.2); body.add(face);
  const white = M("#f4f2ea", 0.3), dark = M("#0a0a10");
  const eyeO = [B(face, 2.4, 2.6, 0.4, white, -3.4, 1.4, 0), B(face, 2.4, 2.6, 0.4, white, 3.4, 1.4, 0)];
  const pup = [B(face, 1.1, 1.3, 0.3, dark, -3.4, 1.0, 0.25), B(face, 1.1, 1.3, 0.3, dark, 3.4, 1.0, 0.25)];
  const arcs = [-1, 1].map((sx) => { const g = new THREE.Group(); g.position.set(sx * 3.4, 1.4, 0.2); face.add(g);
    B(g, 1.4, 0.35, 0.3, white, -0.7, -0.25, 0, 0, 0, -0.45); B(g, 1.4, 0.35, 0.3, white, 0.7, -0.25, 0, 0, 0, 0.45); return g; });
  const frown = new THREE.Group(); frown.position.set(0, -2.2, 0); face.add(frown);
  B(frown, 2.2, 0.4, 0.3, white, -1.0, -0.3, 0, 0, 0, 0.35); B(frown, 2.2, 0.4, 0.3, white, 1.0, -0.3, 0, 0, 0, -0.35);
  const smile = new THREE.Group(); smile.position.set(0, -2.2, 0); face.add(smile);
  B(smile, 2.2, 0.4, 0.3, dark, -1.0, 0.3, 0, 0, 0, -0.35); B(smile, 2.2, 0.4, 0.3, dark, 1.0, 0.3, 0, 0, 0, 0.35);
  const tears = Array.from({ length: 8 }, (_, i) => { const t = new THREE.Mesh(new THREE.SphereGeometry(0.45, 8, 6), M("#3a3a52", 0.2)); face.add(t); return { t, sx: i % 2 ? 1 : -1, ph: i / 8 }; });
  return {
    object: root, update: (f) => {
      const cl = ramp(f, p.clear0, p.clear1), rd = ramp(f, p.read0, p.read1) * (1 - cl * 0.0);
      const c = inkC.clone().lerp(clearC, cl); mat.color.copy(c); mat.emissive.copy(c); mat.emissiveIntensity = 0.12 + cl * 0.1;
      const open = p.eyes === "open" || rd > 0.5; for (const e of eyeO) e.visible = open; for (const e of pup) e.visible = open; for (const a of arcs) a.visible = !open;
      for (const pp of pup) pp.position.y = 1.0 - rd * 0.5;
      frown.visible = cl < 0.5; smile.visible = cl >= 0.5;
      (frown.children as THREE.Mesh[]).forEach((m) => ((m.material as THREE.MeshStandardMaterial) = cl < 0.5 ? white : white));
      body.position.y = Math.sin(f * 0.04) * 0.4; body.rotation.z = Math.sin(f * 0.03) * 0.02;
      for (const q of tears) {
        const on = p.tears && (cl < 0.2 || cl > 0.8); q.t.visible = !!on;
        const u = ((f / 40 + q.ph) % 1); q.t.position.set(q.sx * (3.4 + (q.ph - 0.5) * 0.6), 0 - u * 9, 0.3);
        ((q.t.material as THREE.MeshStandardMaterial).color as THREE.Color).set(cl > 0.5 ? "#bfe4ff" : "#3a3a52");
      }
    },
  };
});

// ---------------------------------------------------------------- stars (falling stars people catch)
// Glowing star sprites with a streak tail.
//   count (40), colors, size [min, max], glow (1), tail (length in studs, 3)
//   mode "fall":   falling diagonally through `box` around `centre` on their own loops (direction `yaw`, angle `slope`);
//        "drift":  hovering in `box` like fireflies (caught stars in lamps, a jar shop);
//        "rise":   from points in `box` up to the sky (`to` y) between `f0` and `f1`, staggered;
//        "sky":    fixed points on a dome `radius` around `centre`; `light0` / `light1` switch them on outward from `from`;
//        "path":   one star along `path` [{f, pos}].
//   points: [[x,y,z], ...] fixed spots for "drift" (stars in lamps, jars) and the starts of "rise".
vfx.add("stars", (p, seed) => {
  const r = rng(seed + 17), mode: string = p.mode ?? "fall", n = mode === "path" ? 1 : p.count ?? 40;
  const cols: string[] = p.colors ?? ["#fff6c8", "#ffe07a", "#cfe8ff", "#ffd0f0"], sz: [number, number] = p.size ?? [0.6, 1.4], gl = p.glow ?? 1;
  const centre: V3 = p.centre ?? [0, 14, -20], box: V3 = p.box ?? [40, 24, 30], tailL = p.tail ?? 3, root = new THREE.Group();
  const items = Array.from({ length: n }, (_, i) => {
    const col = cols[i % cols.length], s = sz[0] + r() * (sz[1] - sz[0]), g = new THREE.Group(); root.add(g);
    const core = new THREE.Sprite(additive(star(i), hdr(col, gl * 1.1))); core.scale.setScalar(s * 1.6);
    const halo = new THREE.Sprite(additive(disc(), hdr(col, gl * 0.35))); halo.scale.setScalar(s * 2.6); g.add(halo, core);
    const tail = Array.from({ length: 6 }, (_, k) => { const t = new THREE.Sprite(additive(disc(), hdr(col, gl * 0.4 * (1 - k / 6)))); t.scale.setScalar(s * (0.9 - k * 0.12)); root.add(t); return t; });
    return { g, core, halo, tail, s, a: r(), b: r(), c: r(), ph: r() * 6.28, per: 70 + r() * 90, i };
  });
  const pts: V3[] | undefined = p.points;
  const yaw = (p.yaw ?? 20) * d2r, slope = (p.slope ?? 55) * d2r;
  const vdir: V3 = [Math.sin(yaw) * Math.cos(slope), -Math.sin(slope), Math.cos(yaw) * Math.cos(slope) * 0.3];
  const at = (q: (typeof items)[number], f: number): V3 | null => {
    if (mode === "fall") {
      const u = (((f / q.per) + q.a) % 1 + 1) % 1, L = box[1] / Math.sin(slope);
      return [centre[0] + (q.b - 0.5) * box[0] + vdir[0] * (u - 0.5) * L, centre[1] + box[1] / 2 + vdir[1] * u * L, centre[2] + (q.c - 0.5) * box[2] + vdir[2] * (u - 0.5) * L];
    }
    if (mode === "drift" && pts) { const b = pts[q.i % pts.length]; return [b[0] + Math.sin(f * 0.03 + q.ph) * 0.1, b[1] + Math.sin(f * 0.05 + q.ph) * 0.12, b[2]]; }
    if (mode === "drift") return [centre[0] + (q.a - 0.5) * box[0] + Math.sin(f * 0.03 + q.ph) * 0.6, centre[1] + (q.b - 0.5) * box[1] + Math.sin(f * 0.05 + q.ph) * 0.4, centre[2] + (q.c - 0.5) * box[2]];
    if (mode === "rise") {
      const b0: V3 = pts ? pts[q.i % pts.length] : [centre[0] + (q.a - 0.5) * box[0], centre[1] + (q.b - 0.5) * box[1], centre[2] + (q.c - 0.5) * box[2]];
      const u = smooth((f - (p.f0 ?? 0) - q.a * ((p.f1 ?? 90) - (p.f0 ?? 0)) * 0.5) / Math.max(1, ((p.f1 ?? 90) - (p.f0 ?? 0)) * 0.6));
      const top = p.to ?? 60; return [b0[0] * (1 + u * 0.4), b0[1] + (top - b0[1]) * u, b0[2] - u * 10];
    }
    if (mode === "sky") {
      const R = p.radius ?? 90, th = q.a * Math.PI * 2, el = 0.15 + q.b * 0.75;
      return [centre[0] + Math.cos(th) * Math.cos(el) * R, centre[1] + Math.sin(el) * R * 0.6, centre[2] - Math.abs(Math.sin(th)) * Math.cos(el) * R];
    }
    return along(p.path, f) as V3;
  };
  return {
    object: root, update: (f) => {
      for (const q of items) {
        const pos = at(q, f); if (!pos) continue; q.g.position.set(...pos);
        let vis = 1;
        if (mode === "sky" && p.light0 !== undefined) {
          const from: V3 = p.from ?? [centre[0], centre[1] + 40, centre[2] - 60], d = Math.hypot(pos[0] - from[0], pos[1] - from[1], pos[2] - from[2]) / (p.radius ?? 90);
          vis = smooth((f - p.light0 - d * ((p.light1 ?? p.light0 + 60) - p.light0)) / 12);
        }
        const tw = 0.8 + 0.2 * Math.sin(f * 0.2 + q.ph);
        q.core.scale.setScalar(q.s * 1.6 * vis * tw + 0.0001); q.halo.scale.setScalar(q.s * 2.6 * vis + 0.0001); q.g.visible = vis > 0.01;
        const showTail = mode === "fall" || mode === "rise" || (mode === "path" && tailL > 0);
        q.tail.forEach((t, k) => {
          t.visible = showTail && vis > 0.01;
          if (!t.visible) return;
          const pp = at(q, f - (k + 1) * (mode === "fall" ? 1.4 : 2.2) * (tailL / 3));
          if (pp && Math.hypot(pp[0] - pos[0], pp[1] - pos[1], pp[2] - pos[2]) < tailL * 3) t.position.set(...pp); else t.visible = false;
        });
      }
    },
  };
});

// ---------------------------------------------------------------- starling (Potsu: a little star with a face)
// A small five-pointed star block with two eyes; dim grey and humming, or bright white.
//   pos or path, size (0.8), glow (0.15) or glowFrom / glowTo between f0 and f1, color ("#9a9aa6") → bright ("#fffbe8"),
//   hum (true: a little buzz wobble), sleepy (half-closed eyes), yaw.
vfx.add("starling", (p, seed) => {
  const S = p.size ?? 0.8, root = new THREE.Group(), body = new THREE.Group(); root.add(body);
  const shape = new THREE.Shape(); for (let k = 0; k < 10; k++) { const a = Math.PI / 2 + (k / 10) * Math.PI * 2, rr = k % 2 ? 0.42 : 1; const x = Math.cos(a) * rr, y = Math.sin(a) * rr; k ? shape.lineTo(x, y) : shape.moveTo(x, y); }
  const geo = new THREE.ExtrudeGeometry(shape, { depth: 0.45, bevelEnabled: true, bevelSize: 0.08, bevelThickness: 0.08, bevelSegments: 1 }); geo.translate(0, 0, -0.22);
  const dim = new THREE.Color(p.color ?? "#6a6a78"), bright = new THREE.Color(p.bright ?? "#fffbe8");
  const m = new THREE.MeshStandardMaterial({ color: dim.clone(), roughness: 0.6, emissive: dim.clone(), emissiveIntensity: 0.15 });
  const mesh = new THREE.Mesh(geo, m); body.add(mesh); body.scale.setScalar(S);
  const eye = M("#1a1a24"); const eL = B(body, 0.12, p.sleepy ? 0.06 : 0.2, 0.05, eye, -0.2, 0.08, 0.36), eR = B(body, 0.12, p.sleepy ? 0.06 : 0.2, 0.05, eye, 0.2, 0.08, 0.36);
  const halo = new THREE.Sprite(additive(disc(), hdr("#fff6d8", 1))); body.add(halo);
  return {
    object: root, update: (f) => {
      const pos = p.path ? along(p.path, f) : p.pos ?? [0, 4, 0]; root.position.set(pos[0], pos[1], pos[2]);
      const g = p.glowFrom !== undefined ? p.glowFrom + (p.glowTo - p.glowFrom) * ramp(f, p.f0 ?? 0, p.f1) : p.glow ?? 0.15;
      const c = dim.clone().lerp(bright, clamp01(g)); m.color.copy(c); m.emissive.copy(c); m.emissiveIntensity = 0.15 + g * 0.8;
      halo.material.color.copy(hdr("#fff6d8", 0.15 + g * 0.9)); halo.scale.setScalar(1.6 + g * 5);
      const hum = p.hum ? Math.sin(f * 1.7) * 0.03 : 0; body.position.set(hum, Math.sin(f * 0.08) * 0.1, 0);
      body.rotation.set(0, (p.yaw ?? 0) * d2r + Math.sin(f * 0.05) * 0.2, Math.sin(f * 0.07) * 0.15);
      const blink = (f % 110) < 4; eL.scale.y = eR.scale.y = blink ? 0.2 : 1;
    },
  };
});

// ---------------------------------------------------------------- starDeer (the Star Herder)
// A mountain-high deer of night-blue blocks dusted with sparkles; constellations hang in its antlers.
//   pos [x, y, z] (hooves), yaw, size (1 = 30 studs at the shoulder), antler (0..1 how full of stars) or antler0 / antler1
//   (filling up), walk (true: legs swing), path [{f, pos}], call (frame: head up), bow0 / bow1 (head down), turn (head
//   yaw degrees) or turn0 / turn1 + turnTo, eyes (glow 1.2), rise0 / rise1 (lifts up `riseBy` and fades into the sky).
vfx.add("starDeer", (p, seed) => {
  const r = rng(seed + 23), S = p.size ?? 1, root = new THREE.Group(), body = new THREE.Group(); root.add(body); body.scale.setScalar(S);
  const blue = new THREE.MeshStandardMaterial({ color: "#1c2a5a", roughness: 0.8, emissive: new THREE.Color("#2a3c80"), emissiveIntensity: 0.35, transparent: true, opacity: 1 });
  const torso = B(body, 11, 10, 26, blue, 0, 27, 0);
  const legs = [[-3.8, 9], [3.8, 9], [-3.8, -9], [3.8, -9]].map(([x, z]) => { const g = new THREE.Group(); g.position.set(x, 23, z); body.add(g); B(g, 2.8, 23, 2.8, blue, 0, -11.5, 0); return g; });
  B(body, 1.6, 6, 1.6, blue, 0, 30, -14, -0.6);
  const neck = new THREE.Group(); neck.position.set(0, 30, 11); body.add(neck); B(neck, 5.5, 13, 5.5, blue, 0, 6, 0);
  const head = new THREE.Group(); head.position.set(0, 13, 1); neck.add(head); B(head, 6, 6, 11, blue, 0, 0, 3);
  B(head, 1.8, 3.4, 0.6, blue, -3.6, 2.6, 0, 0, 0, 0.5); B(head, 1.8, 3.4, 0.6, blue, 3.6, 2.6, 0, 0, 0, -0.5);
  const eyeM = M("#fff4c0", p.eyes ?? 1.2); B(head, 0.4, 1.1, 1.4, eyeM, -3.05, 1, 4.5); B(head, 0.4, 1.1, 1.4, eyeM, 3.05, 1, 4.5);
  // sparkle dust on the body
  const dust = new THREE.Group(); body.add(dust);
  for (let k = 0; k < 60; k++) { const s = new THREE.Sprite(additive(disc(), hdr("#cfe0ff", 0.45))); s.scale.setScalar(0.6 + r() * 0.8); s.position.set((r() - 0.5) * 11.4, 22.5 + r() * 9.5, (r() - 0.5) * 26); dust.add(s); }
  // antlers: branching lines with star nodes
  const nodes: { s: THREE.Sprite; k: number }[] = [], lineM = M("#9ab8ff", 0.6);
  const ant = new THREE.Group(); ant.position.set(0, 3, 0); head.add(ant);
  for (const sx of [-1, 1]) {
    const grow = (from: THREE.Vector3, dir: THREE.Vector3, len: number, depth: number) => {
      const to = from.clone().add(dir.clone().multiplyScalar(len));
      const seg = new THREE.Mesh(new THREE.BoxGeometry(0.35, 0.35, len), lineM); seg.position.copy(from).add(to).multiplyScalar(0.5); seg.lookAt(to); ant.add(seg);
      const st = new THREE.Sprite(additive(star(nodes.length), hdr("#fff6c8", 1.2))); st.position.copy(to); ant.add(st); nodes.push({ s: st, k: r() });
      if (depth < 3) for (const t of [-0.5, 0.45]) grow(to, dir.clone().applyAxisAngle(new THREE.Vector3(0, 0, 1), t * sx).applyAxisAngle(new THREE.Vector3(1, 0, 0), (r() - 0.5) * 0.6).normalize(), len * 0.72, depth + 1);
    };
    grow(new THREE.Vector3(sx * 2, 0, 1), new THREE.Vector3(sx * 0.6, 1, -0.15).normalize(), 6, 0);
  }
  return {
    object: root, update: (f) => {
      const pos = p.path ? along(p.path, f) : p.pos ?? [0, 0, -60];
      const rise = ramp(f, p.rise0, p.rise1); root.position.set(pos[0], (pos[1] ?? 0) + rise * (p.riseBy ?? 60), pos[2]);
      root.rotation.y = (p.yaw ?? 0) * d2r;
      blue.opacity = 1 - rise * 0.85; blue.depthWrite = rise < 0.5;
      const walk = p.walk ? Math.sin(f * 0.07) * 0.25 : 0; legs.forEach((l, i) => (l.rotation.x = (i === 0 || i === 3 ? 1 : -1) * walk));
      const callU = p.call !== undefined ? Math.max(0, 1 - Math.abs(f - p.call - 15) / 25) : 0, bow = ramp(f, p.bow0, p.bow1);
      neck.rotation.x = 0.5 - callU * 0.6 + bow * 0.6 + Math.sin(f * 0.03) * 0.03; head.rotation.x = -0.5 + callU * 0.3;
      head.rotation.y = (p.turn0 !== undefined ? ramp(f, p.turn0, p.turn1) * (p.turnTo ?? 40) : p.turn ?? 0) * d2r;
      const full = p.antler0 !== undefined ? 0.1 + 0.9 * ramp(f, p.antler0, p.antler1) : p.antler ?? 1;
      for (const q of nodes) { const on = q.k < full; q.s.visible = on; q.s.scale.setScalar(on ? 2.2 + Math.sin(f * 0.15 + q.k * 20) * 0.4 : 0.001); }
    },
  };
});

// ---------------------------------------------------------------- bubbles (round and square)
// Clear soap-film bubbles with a bright rim; `square` makes cubes (they never roll: they stack).
//   count (20), size [min, max], square (false), tint ("#bfe8ff"), opacity (0.28)
//   mode "float":  rising slowly through `box` around `centre` on their own loops;
//        "one":    a single bubble at `pos` (or `path`), size[0]; `pop` frame bursts it; `grow0` / `grow1` blows it up;
//        "roll":   resting in `box` on `ground`, then from `f0` rolling and spiralling into `to` (shrinking) by `f1`;
//        "stack":  cubes on a grid `grid` [nx, ny, nz] of cell `cell` from `pos` (bottom-left-front), appearing one by
//                  one between `f0` and `f1` (wall first, then roof when ny reaches the top);
//        "blow":   a stream from `from` to points in `box` around `centre`, one every `every` frames from f0.
vfx.add("bubbles", (p, seed) => {
  const r = rng(seed + 5), mode: string = p.mode ?? "float", sq = !!p.square, centre: V3 = p.centre ?? [0, 4, 0], box: V3 = p.box ?? [16, 8, 10];
  const grid: V3 = p.grid ?? [5, 3, 1], n = mode === "one" ? 1 : mode === "stack" ? grid[0] * grid[1] * grid[2] : p.count ?? 20, sz: [number, number] = p.size ?? [0.6, 1.4];
  const root = new THREE.Group();
  const film = new THREE.MeshPhysicalMaterial({ color: p.tint ?? "#bfe8ff", roughness: 0.05, metalness: 0, transparent: true, opacity: p.opacity ?? 0.28, side: THREE.DoubleSide, depthWrite: false,
    emissive: new THREE.Color(p.tint ?? "#bfe8ff"), emissiveIntensity: 0.12, iridescence: 1, iridescenceIOR: 1.3 } as any);
  const rim = new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.5, side: THREE.BackSide, depthWrite: false });
  const edge = new THREE.LineBasicMaterial({ color: "#eaffff", transparent: true, opacity: 0.85 });
  const unitG = sq ? new THREE.BoxGeometry(1, 1, 1) : new THREE.SphereGeometry(0.5, 24, 16);
  const edges = sq ? new THREE.EdgesGeometry(new THREE.BoxGeometry(1, 1, 1)) : null;
  const items = Array.from({ length: n }, (_, i) => {
    const g = new THREE.Group(); root.add(g); const m = new THREE.Mesh(unitG, film); g.add(m);
    if (sq && edges) g.add(new THREE.LineSegments(edges, edge)); else { const rm = new THREE.Mesh(unitG, rim); rm.scale.setScalar(1.04); g.add(rm); }
    const hl = new THREE.Mesh(new THREE.SphereGeometry(0.08, 8, 6), new THREE.MeshBasicMaterial({ color: "#ffffff" })); hl.position.set(-0.22, 0.25, 0.4); g.add(hl);
    const s = mode === "one" ? sz[0] : mode === "stack" ? (p.cell ?? 2) * 0.96 : sz[0] + r() * (sz[1] - sz[0]);
    return { g, s, a: r(), b: r(), c: r(), ph: r() * 6.28, i };
  });
  const burst = new THREE.Group(); root.add(burst);
  const drops = Array.from({ length: 14 }, () => { const d = new THREE.Sprite(additive(disc(), hdr("#e8fbff", 0.6))); d.scale.setScalar(0.3); burst.add(d); return { d, v: [r() - 0.5, r() * 0.6, r() - 0.5] }; });
  return {
    object: root, update: (f) => {
      burst.visible = false;
      for (const q of items) {
        let pos: V3, s = q.s, vis = true, spin = 0;
        if (mode === "float") {
          const per = 200 + q.c * 160, u = (((f / per) + q.a) % 1 + 1) % 1;
          pos = [centre[0] + (q.a - 0.5) * box[0] + Math.sin(f * 0.03 + q.ph) * 0.5, centre[1] - box[1] / 2 + u * box[1], centre[2] + (q.c - 0.5) * box[2]];
        } else if (mode === "one") {
          pos = (p.path ? along(p.path, f) : p.pos ?? [0, 4, 0]) as V3;
          if (p.grow0 !== undefined) s = q.s * (0.05 + 0.95 * ramp(f, p.grow0, p.grow1));
          if (p.pop !== undefined && f >= p.pop) {
            vis = false; const t = f - p.pop;
            if (t < 14) { burst.visible = true; burst.position.set(...pos); drops.forEach((d) => { d.d.position.set(d.v[0] * t * 0.25 * q.s, d.v[1] * t * 0.25 * q.s, d.v[2] * t * 0.25 * q.s); d.d.material.opacity = 1 - t / 14; }); }
          }
          if (p.wobble !== false) { q.g.scale.set(s * (1 + Math.sin(f * 0.13) * 0.03), s * (1 - Math.sin(f * 0.13) * 0.03), s); }
        } else if (mode === "roll") {
          const g0 = p.ground ?? 0, rest: V3 = [centre[0] + (q.a - 0.5) * box[0], g0 + s / 2, centre[2] + (q.c - 0.5) * box[2]], to: V3 = p.to ?? [0, 0, -40];
          const u = smooth((f - (p.f0 ?? 0) - q.b * ((p.f1 ?? 120) - (p.f0 ?? 0)) * 0.5) / Math.max(1, ((p.f1 ?? 120) - (p.f0 ?? 0)) * 0.5));
          const ang = Math.atan2(rest[2] - to[2], rest[0] - to[0]) + u * u * 5, rad = Math.hypot(rest[0] - to[0], rest[2] - to[2]) * (1 - u);
          pos = [to[0] + Math.cos(ang) * rad, rest[1] + (to[1] - rest[1]) * u * u, to[2] + Math.sin(ang) * rad]; s = q.s * (1 - u * 0.7); spin = u * 25; vis = u < 0.98;
        } else if (mode === "stack") {
          const cell = p.cell ?? 2, [nx, ny] = grid, ix = q.i % nx, iy = Math.floor(q.i / nx) % ny, iz = Math.floor(q.i / (nx * ny));
          const order = q.i / n, u = clamp01((f - (p.f0 ?? 0) - order * ((p.f1 ?? 90) - (p.f0 ?? 0))) / 8);
          const base: V3 = p.pos ?? [0, 0, 0]; pos = [base[0] + (ix + 0.5) * cell, base[1] + (iy + 0.5) * cell + (1 - u) * 1.5, base[2] - (iz + 0.5) * cell]; s = q.s * (u > 0 ? 0.5 + 0.5 * u : 0); vis = u > 0;
        } else {   // blow
          const k = q.i, t0 = (p.f0 ?? 0) + k * (p.every ?? 8), u = smooth((f - t0) / 30), fr: V3 = p.from ?? [0, 4, 2];
          const dst: V3 = [centre[0] + (q.a - 0.5) * box[0], centre[1] + (q.b - 0.5) * box[1], centre[2] + (q.c - 0.5) * box[2]];
          pos = [fr[0] + (dst[0] - fr[0]) * u, fr[1] + (dst[1] - fr[1]) * u + Math.sin(u * Math.PI) * 1.2, fr[2] + (dst[2] - fr[2]) * u]; s = q.s * (0.2 + 0.8 * u); vis = f >= t0;
        }
        q.g.visible = vis; q.g.position.set(...pos);
        if (!(mode === "one" && p.wobble !== false)) q.g.scale.setScalar(Math.max(0.001, s));
        q.g.rotation.set(sq ? 0 : spin, sq ? (mode === "float" ? Math.sin(f * 0.01 + q.ph) * 0.4 : 0) : 0, spin * 0.5);
      }
    },
  };
});

// ---------------------------------------------------------------- octopus (the landlady)
// A big friendly octopus: round head, kind eyes with glasses, eight curling arms of block segments.
//   pos, size (1 = head 6 studs), color ("#e8706a"), yaw, glasses (true), blow (true: arms reach up and wave fast),
//   worry (frame: arms flail, brows tilt).
vfx.add("octopus", (p, seed) => {
  const S = p.size ?? 1, root = new THREE.Group(), body = new THREE.Group(); root.add(body); body.scale.setScalar(S);
  const skin = M(p.color ?? "#e8706a", 0.08, 0.7), spot = M("#c8504a", 0.05), white = M("#fffaf0", 0.2), dark = M("#1a1414");
  const head = new THREE.Mesh(new THREE.SphereGeometry(3, 24, 18), skin); head.scale.set(1, 1.15, 1); head.position.y = 6.2; head.castShadow = true; body.add(head);
  for (let k = 0; k < 6; k++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.35, 8, 6), spot); const a = k * 1.1; s.position.set(Math.sin(a) * 2.6, 7.6 + (k % 2) * 0.8, Math.cos(a) * 2.4 - 0.4); body.add(s); }
  const face = new THREE.Group(); face.position.set(0, 5.4, 2.75); body.add(face);
  B(face, 1.0, 1.1, 0.3, white, -0.9, 0.3, 0); B(face, 1.0, 1.1, 0.3, white, 0.9, 0.3, 0); B(face, 0.45, 0.6, 0.2, dark, -0.9, 0.2, 0.2); B(face, 0.45, 0.6, 0.2, dark, 0.9, 0.2, 0.2);
  if (p.glasses !== false) { const gm = M("#6a4a2a"); for (const sx of [-0.9, 0.9]) { B(face, 1.2, 0.1, 0.1, gm, sx, 0.9, 0.35); B(face, 1.2, 0.1, 0.1, gm, sx, -0.3, 0.35); B(face, 0.1, 1.2, 0.1, gm, sx - 0.6, 0.3, 0.35); B(face, 0.1, 1.2, 0.1, gm, sx + 0.6, 0.3, 0.35); } }
  B(face, 0.9, 0.5, 0.4, M("#b8404a"), 0, -1.0, 0.1);
  const arms = Array.from({ length: 8 }, (_, i) => {
    const a = (i / 8) * Math.PI * 2 + 0.2, segs: THREE.Group[] = []; let parent: THREE.Object3D = body;
    const base = new THREE.Group(); base.position.set(Math.sin(a) * 2.2, 3.4, Math.cos(a) * 2.2); base.rotation.y = a; body.add(base); parent = base;
    for (let k = 0; k < 7; k++) { const g = new THREE.Group(); g.position.z = k === 0 ? 0 : 1.05; parent.add(g); B(g, 0.9 - k * 0.1, 0.7 - k * 0.07, 1.1, skin, 0, 0, 0.5); segs.push(g); parent = g; }
    return { segs, ph: i * 0.8 };
  });
  return {
    object: root, update: (f) => {
      root.position.set(...((p.pos ?? [0, 0, -10]) as V3)); root.rotation.y = (p.yaw ?? 0) * d2r;
      const worry = p.worry !== undefined && f > p.worry, sp = worry || p.blow ? 0.22 : 0.07, amp = worry ? 0.45 : p.blow ? 0.35 : 0.2;
      body.position.y = Math.sin(f * 0.05) * 0.3;
      for (const q of arms) q.segs.forEach((g, k) => { g.rotation.x = (p.blow ? -0.42 : 0.22) + Math.sin(f * sp + q.ph + k * 0.6) * amp; g.rotation.y = Math.sin(f * sp * 0.7 + q.ph) * 0.12; });
    },
  };
});

// ---------------------------------------------------------------- hermitCrab (the plug guardian)
// A house-sized hermit crab: red shell-less body, two claws, six walking legs, eyes on stalks, and on its back a shell:
// "spiral" (a stone whelk), "square" (a clear square bubble house), or "none".
//   pos or path [{f, pos:[x,z]}], yaw, size (1 = 12 studs long), sleep (true: eyes shut, slow breath), wake (frame eyes open),
//   walk (true), shell, shellOff (frame: the old shell slides off behind it), look (head yaw degrees), put0 / put1 (a
//   square shell is lifted from in front and set on the back).
vfx.add("hermitCrab", (p, seed) => {
  const S = p.size ?? 1, root = new THREE.Group(), body = new THREE.Group(); root.add(body); body.scale.setScalar(S);
  const red = M("#d8503a", 0.06, 0.6), pale = M("#f2c8a0", 0.05), dark = M("#141010"), eyeW = M("#fff6e0", 0.3);
  B(body, 4.6, 2.6, 5, red, 0, 3.4, 1.8); B(body, 3.6, 1.8, 3.4, pale, 0, 2.8, -1.8);
  const stalks = [-1, 1].map((sx) => { const g = new THREE.Group(); g.position.set(sx * 1.0, 4.6, 4.0); body.add(g); B(g, 0.3, 2.2, 0.3, red, 0, 1.1, 0);
    const e = B(g, 0.8, 0.8, 0.8, eyeW, 0, 2.4, 0); const pu = B(g, 0.45, 0.45, 0.2, dark, 0, 2.4, 0.42); const lid = B(g, 0.85, 0.4, 0.85, red, 0, 2.65, 0); return { g, e, pu, lid }; });
  const claws = [-1, 1].map((sx) => { const g = new THREE.Group(); g.position.set(sx * 2.4, 3.0, 4.0); body.add(g); B(g, 1.0, 1.0, 2.6, red, 0, 0, 1.2);
    const pin = new THREE.Group(); pin.position.set(0, 0, 2.6); g.add(pin); B(pin, sx > 0 ? 2.0 : 1.4, 1.6, 2.2, red, 0, 0.4, 1.0); const top = B(pin, sx > 0 ? 1.8 : 1.2, 0.6, 2.0, red, 0, 1.5, 1.0); return { g, top }; });
  const legs = [-1, 1].flatMap((sx) => [1.6, 0, -1.4].map((z, k) => { const g = new THREE.Group(); g.position.set(sx * 2.2, 3.0, z + 1.2); body.add(g);
    B(g, 3.0, 0.5, 0.5, red, sx * 1.4, 0, 0, 0, 0, sx * -0.4); B(g, 0.5, 3.2, 0.5, red, sx * 2.9, -1.6, 0); return { g, ph: k * 2.1 + (sx > 0 ? 1 : 0), sx }; }));
  const shellG = new THREE.Group(); shellG.position.set(0, 4.0, -2.6); body.add(shellG);
  const spiral = new THREE.Group(); shellG.add(spiral); const stone = M("#c8b89a", 0.04), band = M("#8a7a62");
  for (let k = 0; k < 7; k++) { const rr = 3.4 - k * 0.42; const t = new THREE.Mesh(new THREE.TorusGeometry(rr, rr * 0.45, 10, 20), k % 2 ? band : stone); t.position.set(0, 1.6 + k * 0.9, -0.4 - k * 0.2); t.rotation.x = Math.PI / 2 - 0.25; t.castShadow = true; spiral.add(t); }
  const cube = new THREE.Group(); shellG.add(cube);
  const film = new THREE.MeshPhysicalMaterial({ color: "#bfe8ff", roughness: 0.05, transparent: true, opacity: 0.3, side: THREE.DoubleSide, depthWrite: false, emissive: new THREE.Color("#bfe8ff"), emissiveIntensity: 0.12 });
  const cm = new THREE.Mesh(new THREE.BoxGeometry(8, 8, 8), film); cm.position.y = 4.2; cube.add(cm);
  const ce = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(8, 8, 8)), new THREE.LineBasicMaterial({ color: "#eaffff", transparent: true, opacity: 0.9 })); ce.position.y = 4.2; cube.add(ce);
  // a tiny house inside the square shell
  B(cube, 2.6, 2, 2.6, M("#f2e2c8"), 0, 1.4, 0); B(cube, 3, 0.8, 3, M("#d86a4a"), 0, 2.8, 0);
  return {
    object: root, update: (f) => {
      const pos = p.path ? along(p.path, f) : p.pos ?? [0, 0]; root.position.set(pos[0], 0, pos[1]);
      let yaw = (p.yaw ?? 0) * d2r;
      if (p.path) { const nx = along(p.path, f + 3); if (Math.hypot(nx[0] - pos[0], nx[1] - pos[1]) > 0.01) yaw = Math.atan2(nx[0] - pos[0], nx[1] - pos[1]); }
      root.rotation.y = yaw;
      const moving = p.walk || (p.path && Math.hypot(along(p.path, f + 1)[0] - pos[0], along(p.path, f + 1)[1] - pos[1]) > 0.005);
      legs.forEach((l) => (l.g.rotation.x = moving ? Math.sin(f * 0.3 + l.ph) * 0.35 : 0));
      const awake = !p.sleep || (p.wake !== undefined && f >= p.wake);
      stalks.forEach((s, i) => { s.lid.visible = !awake; s.pu.visible = awake; s.g.rotation.x = awake ? Math.sin(f * 0.05 + i) * 0.1 : 0.5; s.g.rotation.y = (p.look ?? 0) * d2r; });
      body.position.y = awake ? Math.abs(Math.sin(f * 0.15)) * (moving ? 0.25 : 0) : Math.sin(f * 0.03) * 0.15;
      claws.forEach((c, i) => { c.g.rotation.x = Math.sin(f * 0.04 + i) * 0.08; c.top.rotation.x = awake ? Math.max(0, Math.sin(f * 0.09 + i)) * 0.3 : 0; });
      const kind = p.shell ?? "spiral"; spiral.visible = kind === "spiral"; cube.visible = kind === "square";
      if (kind === "spiral" && p.shellOff !== undefined) { const u = ramp(f, p.shellOff, p.shellOff + 30); spiral.position.set(0, -u * 4, -u * 6); spiral.rotation.x = u * 0.4; }
      if (kind === "square" && p.put0 !== undefined) { const u = ramp(f, p.put0, p.put1); cube.position.set(0, (1 - u) * 6, (1 - u) * 16); cube.scale.setScalar(0.8 + 0.2 * u); }
    },
  };
});

// ---------------------------------------------------------------- whirlpool (the sea floor draining)
// A spinning funnel of pale current streaks and sand around a dark hole.
//   pos ([0, 0, -40]: the plug hole on the floor), radius (18), height (16), strength (0..1) or s0 / s1 (growing) and
//   stop0 / stop1 (dying away), speed (0.05), color ("#cfefff").
vfx.add("whirlpool", (p, seed) => {
  const r = rng(seed + 3), R = p.radius ?? 18, H = p.height ?? 16, root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 0, -40]) as V3));
  const hole = new THREE.Mesh(new THREE.CircleGeometry(R * 0.18, 32), new THREE.MeshBasicMaterial({ color: "#04121e" })); hole.rotation.x = -Math.PI / 2; hole.position.y = 0.05; root.add(hole);
  const streaks = Array.from({ length: 90 }, () => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.14, 2.6 + r() * 2.5), new THREE.MeshBasicMaterial({ color: p.color ?? "#cfefff", transparent: true, opacity: 0.55, depthWrite: false })); root.add(m);
    return { m, h: r(), a: r() * 6.28, sp: 0.7 + r() * 0.6 };
  });
  const sand = Array.from({ length: 70 }, () => { const s = new THREE.Sprite(additive(disc(), hdr("#e8d8b0", 0.35))); s.scale.setScalar(0.5 + r() * 0.6); root.add(s); return { s, h: r(), a: r() * 6.28 }; });
  return {
    object: root, update: (f) => {
      const st = (p.strength ?? (p.s0 !== undefined ? ramp(f, p.s0, p.s1) : 1)) * (1 - ramp(f, p.stop0, p.stop1)), spd = (p.speed ?? 0.05) * (0.3 + st);
      hole.scale.setScalar(Math.max(0.01, st));
      for (const q of streaks) {
        const y = q.h * H, rad = R * (0.18 + 0.82 * Math.pow(q.h, 0.7)) * (0.6 + 0.4 * st), a = q.a + f * spd * q.sp * (1.6 - q.h);
        q.m.position.set(Math.cos(a) * rad, y, Math.sin(a) * rad); q.m.rotation.set(0, -a, 0.15); q.m.visible = st > 0.03;
        (q.m.material as THREE.MeshBasicMaterial).opacity = 0.5 * st;
      }
      for (const q of sand) { const y = q.h * H * 0.6, rad = R * (0.2 + 0.8 * q.h) * (0.6 + 0.4 * st), a = q.a + f * spd * 1.3; q.s.position.set(Math.cos(a) * rad, y, Math.sin(a) * rad); q.s.visible = st > 0.03; }
    },
  };
});

// ---------------------------------------------------------------- kites (people ride them)
// Paper kites on a bamboo cross with a bow tail. shape "diamond" | "eagle" (wide wings, beak) | "cushion" (flat box) |
// "dragon" (a long scaly tail of segments behind a head). A rider stands on a kite that flies nearly flat.
//   count (1), colors, size (span, 3), backwards (true: the tail streams out in FRONT), tilt (degrees the sail leans
//   back, 70 = flat like a raft), string (true: a line hanging down), glow (0)
//   mode "one":    at `pos` or along `path` [{f, pos:[x,y,z]}], facing its way (or `yaw`);
//        "flock":  many flying direction `yaw` through `box` around `centre` (shapes mixed if `shape` is "mixed");
//        "suck":   the flock spiralling into `to` (the tornado) between f0 and f1, tumbling.
vfx.add("kites", (p, seed) => {
  const r = rng(seed + 29), mode: string = p.mode ?? "one", n = mode === "one" ? 1 : p.count ?? 14;
  const cols: string[] = p.colors ?? ["#e8483c", "#f6c83a", "#3a8ad8", "#46b87a", "#e86ab0", "#f08a2a"], root = new THREE.Group();
  const centre: V3 = p.centre ?? [0, 16, -20], box: V3 = p.box ?? [40, 10, 30], shapes = ["diamond", "eagle", "cushion", "diamond", "dragon"];
  const bam = M("#8a6a3a");
  const items = Array.from({ length: n }, (_, i) => {
    const shape = p.shape === "mixed" || (mode !== "one" && !p.shape) ? shapes[i % shapes.length] : p.shape ?? "diamond";
    const col = cols[i % cols.length], c2 = cols[(i + 2) % cols.length], S = (p.size ?? 3) * (mode === "one" ? 1 : 0.7 + r() * 0.5);
    const sail = new THREE.MeshStandardMaterial({ color: col, roughness: 0.8, side: THREE.DoubleSide, emissive: new THREE.Color(col), emissiveIntensity: p.glow ?? 0.08 });
    const sail2 = new THREE.MeshStandardMaterial({ color: c2, roughness: 0.8, side: THREE.DoubleSide, emissive: new THREE.Color(c2), emissiveIntensity: p.glow ?? 0.08 });
    const g = new THREE.Group(), k = new THREE.Group(); g.add(k); k.scale.setScalar(S); root.add(g);
    // kite plane is x (span) / z (length, +z = nose)
    if (shape === "eagle") {
      k.add(tri([0, 0, 0.5], [-1.2, 0, -0.2], [0, 0, -0.35], sail), tri([0, 0, 0.5], [1.2, 0, -0.2], [0, 0, -0.35], sail), tri([0, 0.01, 0.5], [0.12, 0.01, 0.75], [-0.12, 0.01, 0.75], M("#f6c83a")));
      k.add(tri([0, 0.01, -0.35], [-0.3, 0.01, -0.7], [0.3, 0.01, -0.7], sail2));
      B(k, 0.12, 0.03, 0.06, M("#1a1a1a"), -0.08, 0.02, 0.45); B(k, 0.12, 0.03, 0.06, M("#1a1a1a"), 0.08, 0.02, 0.45);
    } else if (shape === "cushion") {
      B(k, 1.4, 0.12, 1.1, sail, 0, 0, 0); B(k, 1.42, 0.13, 0.2, sail2, 0, 0, 0.3); B(k, 1.42, 0.13, 0.2, sail2, 0, 0, -0.3);
    } else {
      k.add(tri([0, 0, 0.6], [-0.55, 0, 0.1], [0, 0, -0.6], sail), tri([0, 0, 0.6], [0.55, 0, 0.1], [0, 0, -0.6], sail2));
      B(k, 0.04, 0.04, 1.2, bam, 0, 0.03, 0); B(k, 1.1, 0.04, 0.04, bam, 0, 0.03, 0.1);
      if (shape === "dragon") { B(k, 0.5, 0.3, 0.5, M("#e8483c"), 0, 0.15, 0.62); B(k, 0.12, 0.12, 0.12, M("#ffe95a", 0.6), -0.15, 0.32, 0.8); B(k, 0.12, 0.12, 0.12, M("#ffe95a", 0.6), 0.15, 0.32, 0.8); }
    }
    const nT = shape === "dragon" ? 14 : 6, tail = Array.from({ length: nT }, (_, t) => B(root, shape === "dragon" ? 0.5 * S * (1 - t / nT * 0.6) : 0.28 * S * 0.5, 0.06 * S, 0.3 * S, t % 2 ? sail : sail2, 0, 0, 0));
    const str = new THREE.Mesh(new THREE.BoxGeometry(0.04, 1, 0.04), new THREE.MeshBasicMaterial({ color: "#f4f0e6" })); root.add(str); str.visible = !!p.string;
    return { g, k, tail, str, S, shape, a: r(), b: r(), c: r(), ph: r() * 6.28, sp: 0.8 + r() * 0.4 };
  });
  const yaw0 = (p.yaw ?? 90) * d2r;
  const posAt = (q: (typeof items)[number], f: number): V3 => {
    if (mode === "one") return (p.path ? along(p.path, f) : p.pos ?? [0, 10, 0]) as V3;
    const d = f * (p.speed ?? 0.12) * q.sp, half = box[0] / 2 + 8, al = (((q.a - 0.5) * box[0] + d + half) % (2 * half) + 2 * half) % (2 * half) - half;
    const base: V3 = [centre[0] + Math.sin(yaw0) * al + Math.cos(yaw0) * (q.c - 0.5) * box[2], centre[1] + (q.b - 0.5) * box[1] + Math.sin(f * 0.04 + q.ph) * 0.8, centre[2] + Math.cos(yaw0) * al - Math.sin(yaw0) * (q.c - 0.5) * box[2]];
    if (mode === "suck") {
      const to: V3 = p.to ?? [0, 20, -60], u = smooth((f - (p.f0 ?? 0) - q.a * 30) / Math.max(1, (p.f1 ?? 120) - (p.f0 ?? 0)));
      const b0: V3 = [centre[0] + (q.a - 0.5) * box[0], centre[1] + (q.b - 0.5) * box[1], centre[2] + (q.c - 0.5) * box[2]];
      const ang = Math.atan2(b0[2] - to[2], b0[0] - to[0]) + u * 6, rad = Math.hypot(b0[0] - to[0], b0[2] - to[2]) * (1 - u * 0.85);
      return [to[0] + Math.cos(ang) * rad, b0[1] + (to[1] + u * 10 - b0[1]) * u, to[2] + Math.sin(ang) * rad];
    }
    return base;
  };
  return {
    object: root, update: (f) => {
      for (const q of items) {
        const pos = posAt(q, f), nx = posAt(q, f + 2); let yaw = p.yaw !== undefined && mode === "one" && !p.path ? yaw0 : Math.atan2(nx[0] - pos[0], nx[2] - pos[2]);
        if (Math.hypot(nx[0] - pos[0], nx[2] - pos[2]) < 0.001) yaw = yaw0;
        if (p.backwards) yaw += Math.PI;
        const tilt = (p.tilt ?? (mode === "one" ? 70 : 45)) * d2r, wob = Math.sin(f * 0.12 * q.sp + q.ph) * 0.06;
        const tumble = mode === "suck" ? smooth((f - (p.f0 ?? 0)) / 60) * f * 0.12 : 0;
        q.g.position.set(...pos); q.g.rotation.set(0, yaw, 0); q.k.rotation.set(Math.PI / 2 - tilt + wob + tumble, 0, wob * 2 + tumble * 0.7, "YXZ");
        // tail streams downwind from the back (or the front, for a backwards kite: it sits in front of the nose)
        const back = new THREE.Vector3(0, 0, -1).applyAxisAngle(new THREE.Vector3(0, 1, 0), yaw + (p.backwards ? Math.PI : 0));
        q.tail.forEach((t, k) => {
          const d = (k + 1) * 0.42 * q.S * (q.shape === "dragon" ? 0.9 : 1), sway = Math.sin(f * 0.2 - k * 0.6 + q.ph) * 0.25 * q.S * (k / q.tail.length);
          t.position.set(pos[0] + back.x * d + back.z * sway, pos[1] - k * 0.12 * q.S * (q.shape === "dragon" ? 0.2 : 1), pos[2] + back.z * d - back.x * sway);
          t.rotation.set(0, yaw, Math.sin(f * 0.2 - k * 0.6) * 0.4);
        });
        if (p.string) { const L = p.stringLen ?? 12; q.str.scale.y = L; q.str.position.set(pos[0], pos[1] - L / 2, pos[2]); }
      }
    },
  };
});

// ---------------------------------------------------------------- tornado
// A sky-high funnel of grey wind rings and spinning debris (leaves, paper).
//   pos ([0, 0, -80]: foot), height (70), radius (22: at the top), form0 / form1 (growing from nothing), undo0 / undo1
//   (unravelling: rings drift apart and fade), speed (0.06), color ("#c8ccd4").
vfx.add("tornado", (p, seed) => {
  const r = rng(seed + 13), H = p.height ?? 70, R = p.radius ?? 22, root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 0, -80]) as V3));
  const rings = Array.from({ length: 22 }, (_, i) => {
    const u = i / 21, m = new THREE.MeshStandardMaterial({ color: p.color ?? "#c8ccd4", roughness: 1, transparent: true, opacity: 0.55, depthWrite: false, emissive: new THREE.Color("#8a8e98"), emissiveIntensity: 0.15 });
    const t = new THREE.Mesh(new THREE.TorusGeometry(R * (0.12 + 0.88 * Math.pow(u, 1.3)), 1.2 + u * 3.4, 6, 40), m); t.rotation.x = Math.PI / 2; root.add(t);
    return { t, m, u, ph: r() * 6.28 };
  });
  const debris = Array.from({ length: 80 }, (_, i) => { const d = B(root, 0.6, 0.05, 0.8, M(["#6a8a3a", "#f2ead8", "#a8743a", "#e8483c"][i % 4]), 0, 0, 0); return { d, h: r(), a: r() * 6.28, sp: 0.6 + r() * 0.8 }; });
  return {
    object: root, update: (f) => {
      const form = p.form0 !== undefined ? ramp(f, p.form0, p.form1) : 1, undo = ramp(f, p.undo0, p.undo1), spd = p.speed ?? 0.06;
      for (const q of rings) {
        const vis = q.u <= form + 0.02; q.t.visible = vis && undo < 0.98;
        q.t.position.set(Math.sin(f * 0.02 + q.u * 3) * q.u * 4 + undo * Math.cos(q.ph) * 30 * q.u, q.u * H, Math.cos(f * 0.017 + q.u * 3) * q.u * 3 + undo * Math.sin(q.ph) * 30 * q.u);
        q.t.rotation.z = f * spd * (2 - q.u); q.t.scale.setScalar(1 + undo * 0.8); q.m.opacity = 0.5 * (1 - undo);
      }
      for (const q of debris) {
        const y = q.h * H * form, rad = R * (0.15 + 0.85 * q.h) * (1 + undo * 1.5), a = q.a + f * spd * 2.2 * q.sp;
        q.d.position.set(Math.cos(a) * rad, y, Math.sin(a) * rad); q.d.rotation.set(f * 0.2 * q.sp, a, f * 0.13); q.d.visible = form > 0.05 && undo < 0.95;
      }
    },
  };
});

// ---------------------------------------------------------------- windBag (the wind god's sack)
// A big patched cloth sack, cinched at the neck, puffing with wind. rip (frame: a tear opens and gusts burst out),
// tie0 / tie1 (a string winds round the neck and the sack slumps calm), pos, size (1 = 5 studs), color ("#d8c8a0").
vfx.add("windBag", (p, seed) => {
  const S = p.size ?? 1, root = new THREE.Group(), body = new THREE.Group(); root.add(body); body.scale.setScalar(S);
  const cloth = M(p.color ?? "#d8c8a0", 0.05, 0.95), patch = M("#8a6a4a"), rope = M("#f4eedc", 0.1), dark = M("#2a2420");
  const sack = new THREE.Mesh(new THREE.SphereGeometry(2.5, 20, 16), cloth); sack.scale.set(1, 0.9, 1); sack.position.y = 2.3; sack.castShadow = true; body.add(sack);
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.9, 1.4, 12), cloth); neck.position.y = 4.8; body.add(neck);
  B(body, 1.0, 1.0, 0.1, patch, -1.2, 2.8, 2.4, 0, -0.4, 0.2); B(body, 0.8, 0.7, 0.1, patch, 1.4, 1.6, 2.2, 0, 0.5, -0.3);
  const tear = B(body, 0.5, 2.0, 0.2, dark, 0.6, 2.6, 2.5, 0, 0.2, 0.3);
  const wraps = Array.from({ length: 6 }, (_, k) => { const t = new THREE.Mesh(new THREE.TorusGeometry(0.62 - k * 0.02, 0.09, 6, 16), rope); t.rotation.x = Math.PI / 2; t.position.y = 4.4 + k * 0.16; body.add(t); return t; });
  const gusts = Array.from({ length: 10 }, (_, k) => { const g = B(root, 0.12, 0.12, 3, new THREE.MeshBasicMaterial({ color: "#f4f8ff", transparent: true, opacity: 0.7 }), 0, 0, 0); return { g, k }; });
  return {
    object: root, update: (f) => {
      root.position.set(...((p.pos ?? [0, 0, 0]) as V3));
      const ripped = p.rip !== undefined && f >= p.rip, tie = ramp(f, p.tie0, p.tie1);
      const puff = 1 + Math.sin(f * (ripped && tie < 0.5 ? 0.5 : 0.08)) * (ripped && tie < 0.5 ? 0.06 : 0.03) - tie * 0.12;
      sack.scale.set(puff, 0.9 * puff, puff); tear.visible = ripped;
      wraps.forEach((w, k) => (w.visible = tie > k / 6));
      gusts.forEach((q) => { const on = ripped && tie < 0.6; q.g.visible = on; if (!on) return; const u = ((f - (p.rip ?? 0)) / 20 + q.k / 10) % 1;
        q.g.position.set(S * (0.6 + u * 12 + Math.sin(q.k) * 1), S * (2.6 + Math.sin(q.k * 2.1) * 1.5 + u * 1.5), S * (2.5 + u * 6)); q.g.rotation.set(0, 0.9 + Math.sin(q.k) * 0.3, 0.2);
        (q.g.material as THREE.MeshBasicMaterial).opacity = 0.7 * (1 - u); });
    },
  };
});

// ---------------------------------------------------------------- gusts (visible wind)
// White curling streaks blowing direction `yaw` (deg) through `box` around `centre`. count (40), speed (0.6), opacity (0.5).
vfx.add("gusts", (p, seed) => {
  const r = rng(seed + 19), n = p.count ?? 40, centre: V3 = p.centre ?? [0, 10, -10], box: V3 = p.box ?? [40, 14, 30], root = new THREE.Group();
  const yaw = (p.yaw ?? 90) * d2r, dir = new THREE.Vector3(Math.sin(yaw), 0, Math.cos(yaw));
  const items = Array.from({ length: n }, () => { const m = new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: p.opacity ?? 0.5, depthWrite: false });
    const g = new THREE.Group(); for (let k = 0; k < 5; k++) { const s = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.1, 1.2), m); s.position.z = k * 1.1; s.position.y = Math.sin(k * 0.9) * 0.4; s.rotation.x = Math.cos(k * 0.9) * 0.35; g.add(s); }
    root.add(g); return { g, m, a: r(), b: r(), c: r() }; });
  return {
    object: root, update: (f) => {
      for (const q of items) {
        const half = box[0] / 2, al = (((q.a - 0.5) * box[0] + f * (p.speed ?? 0.6) + half) % box[0] + box[0]) % box[0] - half;
        q.g.position.set(centre[0] + dir.x * al + dir.z * (q.c - 0.5) * box[2], centre[1] + (q.b - 0.5) * box[1], centre[2] + dir.z * al - dir.x * (q.c - 0.5) * box[2]);
        q.g.rotation.y = yaw; q.m.opacity = (p.opacity ?? 0.5) * Math.sin(clamp01((al + half) / box[0]) * Math.PI);
      }
    },
  };
});
