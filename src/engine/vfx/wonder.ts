// Wonder effects (2026-12-11, VN episodes 17-18; shared by both channels): fish that swim in the sky, a giant cloud
// whale, and glowing orbs (dreams, wishes, souls...) that drift, rise, stream, swirl into a vortex or burst outward.
// Stateless like every effect: what is shown at frame f depends only on f and the seed.
import * as THREE from "three";
import { hash01, rng } from "../core/rng";
import { additive, disc, hdr, vfx } from "./index";

type V3 = [number, number, number];
const d2r = Math.PI / 180;
const smooth = (u: number) => { const x = Math.min(1, Math.max(0, u)); return x * x * (3 - 2 * x); };
const lerp3 = (a: V3, b: V3, u: number): V3 => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u];
/** point the object's +Z along a direction */
const face = (o: THREE.Object3D, d: V3, roll = 0) => {
  const h = Math.hypot(d[0], d[2]);
  if (h + Math.abs(d[1]) < 1e-6) return;
  o.rotation.set(-Math.atan2(d[1], Math.max(1e-6, h)), Math.atan2(d[0], d[2]), roll, "YXZ");
};

// ---------------------------------------------------------------- sky fish
// Blocky fish (box body, V tail that wags, top fin, round eyes, a stripe) swimming through the air.
//   count (24), colors (list, cycled), stripe (colour of the stripe, default lighter), size [min, max] body length in studs,
//   glow (self-light, 0..1, for night), speed (studs per frame, 0.12), seed offsets the school.
//   mode "school": circling `centre` on an ellipse `radius` [rx, rz] with heights spread over `height` (studs);
//        "stream": swimming in direction `yaw` (deg) through `box` [w, h, d] around `centre`, wrapping round;
//        "fall":   a stream that from frame `t0` stops swimming and tumbles down (the sky drains), `ground` y to stop at;
//        "gather": from scattered in `box` around `centre` to a tight ring round `to` between `f0` and `f1`, then circling it.
vfx.add("skyFish", (p, seed) => {
  const n = p.count ?? 24, cols: string[] = p.colors ?? ["#ff8a3c", "#ffd24a", "#4ac8ff", "#ff5a8a", "#7aff9a", "#b08aff"];
  const sz: [number, number] = p.size ?? [0.9, 1.6], glow = p.glow ?? 0.15, speed = p.speed ?? 0.12, mode: string = p.mode ?? "school";
  const centre: V3 = p.centre ?? [0, 12, -10], r = rng(seed);
  const root = new THREE.Group();
  const geo = { body: new THREE.BoxGeometry(0.38, 0.62, 1), tail: new THREE.BoxGeometry(0.06, 0.5, 0.42), fin: new THREE.BoxGeometry(0.05, 0.28, 0.4),
    eye: new THREE.BoxGeometry(0.4, 0.17, 0.17), pupil: new THREE.BoxGeometry(0.42, 0.09, 0.09), stripe: new THREE.BoxGeometry(0.4, 0.64, 0.12) };
  const mats = new Map<string, THREE.MeshStandardMaterial>();
  const M = (c: string, e = glow) => {
    const k = `${c}|${e}`;
    if (!mats.has(k)) mats.set(k, new THREE.MeshStandardMaterial({ color: c, roughness: 0.55, emissive: new THREE.Color(c), emissiveIntensity: e }));
    return mats.get(k)!;
  };
  const white = M("#f8f8f4", glow * 0.5), black = M("#141418", 0);
  const fish = Array.from({ length: n }, (_, i) => {
    const col = cols[i % cols.length], stripeCol = p.stripe ?? new THREE.Color(col).lerp(new THREE.Color("#ffffff"), 0.55).getStyle();
    const L = sz[0] + r() * (sz[1] - sz[0]);
    const g = new THREE.Group(), body = new THREE.Group(); g.add(body); body.scale.setScalar(L);
    const add = (geom: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z: number, parent: THREE.Object3D = body) => {
      const b = new THREE.Mesh(geom, m); b.position.set(x, y, z); b.castShadow = L > 2; parent.add(b); return b;
    };
    add(geo.body, M(col), 0, 0, 0);
    add(geo.stripe, M(stripeCol), 0, 0, -0.08);
    add(geo.fin, M(col), 0, 0.42, -0.05).rotation.x = -0.35;
    add(geo.eye, white, 0, 0.1, 0.3); add(geo.pupil, black, 0, 0.1, 0.32);
    const tail = new THREE.Group(); tail.position.set(0, 0, -0.5); body.add(tail);
    for (const s of [-1, 1]) add(geo.tail, M(col), 0, s * 0.17, -0.18, tail).rotation.x = s * 0.6;
    root.add(g);
    return { g, tail, L, ph: r() * Math.PI * 2, a: r(), b: r(), c: r(), sp: speed * (0.75 + r() * 0.5) };
  });
  const rad: [number, number] = p.radius ?? [9, 7], H = p.height ?? 6, box: V3 = p.box ?? [40, 10, 30], yaw = (p.yaw ?? 90) * d2r;
  const to: V3 = p.to ?? centre, f0 = p.f0 ?? 0, f1 = p.f1 ?? 40, t0 = p.t0 ?? 1e9, ground = p.ground ?? 0;
  const dir: V3 = [Math.sin(yaw), 0, Math.cos(yaw)];
  const at = (q: (typeof fish)[number], f: number): V3 => {
    const wob = Math.sin(f * 0.11 + q.ph) * 0.4;
    if (mode === "school") {
      const ang = q.ph + f * q.sp / Math.max(3, (rad[0] + rad[1]) / 2) * (q.c < 0.15 ? -1 : 1), rr = 0.7 + q.a * 0.5;
      return [centre[0] + Math.cos(ang) * rad[0] * rr, centre[1] + (q.b - 0.5) * H + wob, centre[2] + Math.sin(ang) * rad[1] * rr];
    }
    if (mode === "gather") {
      const start: V3 = [centre[0] + (q.a - 0.5) * box[0], centre[1] + (q.b - 0.5) * box[1], centre[2] + (q.c - 0.5) * box[2]];
      const ang = q.ph + f * q.sp / 2.2, ringR = 2.2 + q.a * 1.8;
      const ring: V3 = [to[0] + Math.cos(ang) * ringR, to[1] + (q.b - 0.5) * 2.5 + wob, to[2] + Math.sin(ang) * ringR];
      return lerp3(start, ring, smooth((f - f0 - q.c * 10) / Math.max(1, f1 - f0)));
    }
    // stream / fall: along dir, wrapping in the box
    const span = box[0], swim = Math.min(f, t0);
    let s = ((q.a * span + swim * q.sp * 1.3) % span + span) % span - span / 2;
    const side: V3 = [Math.cos(yaw), 0, -Math.sin(yaw)];
    const off = (q.c - 0.5) * box[2], y = centre[1] + (q.b - 0.5) * box[1] + wob;
    const pos: V3 = [centre[0] + dir[0] * s + side[0] * off, y, centre[2] + dir[2] * s + side[2] * off];
    if (mode === "fall" && f > t0) {
      const t = f - t0 - q.c * 12;
      if (t > 0) { pos[1] = Math.max(ground + q.L * 0.3, y - 0.012 * t * t); s += 0.05 * t; }
    }
    return pos;
  };
  return {
    object: root,
    update: (f) => {
      for (const q of fish) {
        const a = at(q, f), b = at(q, f + 1);
        q.g.position.set(...a);
        const falling = mode === "fall" && f > t0 + q.c * 12;
        if (falling) q.g.rotation.set((f - t0) * 0.09 * (q.a - 0.5) * 4, q.ph, (f - t0) * 0.12 * (q.b - 0.4) * 3);
        else face(q.g, [b[0] - a[0], b[1] - a[1], b[2] - a[2]], Math.sin(f * 0.15 + q.ph) * 0.12);
        q.tail.rotation.y = Math.sin(f * (falling ? 0.9 : 0.45) + q.ph) * 0.55;
      }
    },
  };
});

// ---------------------------------------------------------------- cloud whale
// A giant blocky whale that swims through the sky: square head, long body tapering into a tail stock that beats up and
// down, wide flukes, flapping side fins, a pale grooved belly, glowing spots along the back and a small kind eye.
//   pos (centre of the body), yaw (deg, the head faces +Z at 0), size (1 = 16 studs long), color, belly, spots (glow colour),
//   from / to / f0 / f1: swims from one point to the other between the frames (eased), then keeps its place;
//   bob (studs of slow rise and fall), roll (deg), tilt (deg, nose up +), beat (tail beats per second, 0.5),
//   lines: [[x, y, z] ...] glowing fishing lines from its back and fins to those points (tangled), snap: frame they break,
//   lineColor, sing: frame it sings (rings of light pour from its head for 40 frames), eyeOpen (0..1, default 1),
//   glow (self-light 0..1), appear: frame it rises out of the clouds (fades and grows in 24 frames).
vfx.add("whale", (p, seed) => {
  const size = p.size ?? 1, glow = p.glow ?? 0.12;
  const col = p.color ?? "#3e5f9e", bellyCol = p.belly ?? "#e4ecf6", spotCol = p.spots ?? "#9ff2ff";
  const M = (c: string, e = glow, o: Partial<THREE.MeshStandardMaterialParameters> = {}) =>
    new THREE.MeshStandardMaterial({ color: c, roughness: 0.7, emissive: new THREE.Color(c), emissiveIntensity: e, ...o });
  const skin = M(col), skinD = M(new THREE.Color(col).multiplyScalar(0.72).getStyle()), belly = M(bellyCol, glow * 0.6);
  const groove = M(new THREE.Color(bellyCol).multiplyScalar(0.82).getStyle(), 0), spotM = M(spotCol, 0.9), dark = M("#101018", 0);
  const root = new THREE.Group(), body = new THREE.Group(); root.add(body);
  const B = (w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number, parent: THREE.Object3D = body) => {
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = true; b.receiveShadow = true; parent.add(b); return b;
  };
  // head and body, nose at +Z (lengths at size 1)
  B(5.2, 4.4, 5.0, skin, 0, 0.2, 5.2);          // head
  B(5.0, 1.2, 4.6, belly, 0, -2.1, 5.1);        // lower jaw, pale
  B(5.6, 5.0, 5.4, skin, 0, 0, 0.4);            // chest
  B(5.6, 1.4, 5.0, belly, 0, -2.6, 0.6);        // belly
  for (let k = 0; k < 5; k++) B(0.18, 0.06, 8.6, groove, -2.0 + k, -3.32, 2.6);   // throat grooves
  for (const s of [-1, 1]) {                    // eyes: dark with a white glint, low on the head
    B(0.12, 0.7, 0.9, dark, s * 2.64, -0.4, 5.8); B(0.14, 0.22, 0.22, M("#ffffff", 1.2), s * 2.66, -0.25, 6.05);
  }
  const eyeLids = [-1, 1].map((s) => B(0.16, 0.72, 0.94, skinD, s * 2.66, -0.4, 5.8));
  // back spots (glow)
  for (let k = 0; k < 7; k++) for (const s of [-1, 1]) B(0.5, 0.18, 0.5, spotM, s * (0.9 + (k % 2) * 0.6), 2.56, 4.4 - k * 1.6);
  // side fins
  const fins = [-1, 1].map((s) => {
    const g = new THREE.Group(); g.position.set(s * 2.8, -1.6, 2.0); body.add(g);
    B(4.2, 0.35, 1.8, skinD, s * 2.0, 0, 0, g).rotation.z = s * -0.25;
    return { g, s };
  });
  // tail stock: three tapering segments in a chain, then the flukes
  const segs: THREE.Group[] = [];
  let parent: THREE.Object3D = body; let z = -2.3;
  for (let k = 0; k < 3; k++) {
    const g = new THREE.Group(); g.position.set(0, k === 0 ? 0.2 : 0, k === 0 ? z : -2.8); parent.add(g); segs.push(g);
    const w = 4.6 - k * 1.1, h = 4.0 - k * 1.0;
    B(w, h, 3.0, skin, 0, 0, -1.4, g); B(w * 0.9, 0.5, 2.8, belly, 0, -h / 2, -1.4, g);
    parent = g; z = -2.8;
  }
  const fluke = new THREE.Group(); fluke.position.set(0, 0, -3.0); parent.add(fluke);
  for (const s of [-1, 1]) { const f = B(4.2, 0.4, 2.2, skinD, s * 2.0, 0, -0.6, fluke); f.rotation.y = s * 0.35; }
  // tangled lines
  const lineMat = new THREE.MeshStandardMaterial({ color: p.lineColor ?? "#f4f0e0", emissive: new THREE.Color(p.lineColor ?? "#fff6d0"), emissiveIntensity: 0.9, roughness: 0.4 });
  const anchors: V3[] = p.lines ?? [];
  const lineG = new THREE.Group(); root.add(lineG);
  const lines = anchors.map((pt, i) => {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 1, 5), lineMat); lineG.add(m);
    const local = new THREE.Vector3(((i % 5) - 2) * 1.0, 2.3 - (i % 3) * 1.8, 4 - ((i * 7) % 11)); // where on the whale it is caught
    return { m, pt: new THREE.Vector3(...pt), local, ph: hash01(i, seed) * 6.28 };
  });
  // song rings
  const ringTex = (() => {
    const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d")!;
    const g = x.createRadialGradient(64, 64, 40, 64, 64, 62); g.addColorStop(0, "rgba(255,255,255,0)"); g.addColorStop(0.7, "rgba(255,255,255,0.9)"); g.addColorStop(1, "rgba(255,255,255,0)");
    x.fillStyle = g; x.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
  })();
  const rings = Array.from({ length: 5 }, () => { const s = new THREE.Sprite(additive(ringTex, hdr(spotCol, 1.2))); s.visible = false; root.add(s); return s; });
  const from: V3 | undefined = p.from, to: V3 | undefined = p.to, f0 = p.f0 ?? 0, f1 = p.f1 ?? 60;
  const base: V3 = p.pos ?? [0, 20, -40], yaw = (p.yaw ?? 0) * d2r, beat = p.beat ?? 0.5, bob = p.bob ?? 0.6;
  const sing: number | null = p.sing ?? null, snap: number | null = p.snap ?? null, appear: number | null = p.appear ?? null;
  const tmp = new THREE.Vector3();
  return {
    object: root,
    update: (f) => {
      const t = f / 30;
      const pos = from && to ? lerp3(from, to, smooth((f - f0) / Math.max(1, f1 - f0))) : base;
      const grow = appear === null ? 1 : smooth((f - appear) / 24);
      root.position.set(pos[0], pos[1] + Math.sin(t * 0.9) * bob * size, pos[2]);
      root.rotation.set(-(p.tilt ?? 0) * d2r + Math.sin(t * 0.9 + 1) * 0.03, yaw, (p.roll ?? 0) * d2r + Math.sin(t * 0.6) * 0.04, "YXZ");
      body.scale.setScalar(size * Math.max(0.001, 0.6 + 0.4 * grow));
      body.visible = grow > 0.01;
      const ph = t * beat * Math.PI * 2;
      segs.forEach((g, k) => { g.rotation.x = Math.sin(ph - k * 0.7) * (0.08 + k * 0.05); });
      fluke.rotation.x = Math.sin(ph - 2.4) * 0.35;
      for (const fn of fins) fn.g.rotation.z = fn.s * Math.sin(ph * 0.8) * 0.25;
      const open = p.eyeOpen ?? 1, blink = (f % 97) < 4 ? 0 : 1;
      for (const l of eyeLids) l.visible = open * blink < 0.5;
      // lines: from the anchor to the caught point on the whale, sagging a little; after `snap` they whip away and fade
      root.updateMatrixWorld(true);
      const cut = snap !== null && f >= snap ? (f - snap) / 14 : 0;
      lineG.visible = lines.length > 0 && cut < 1;
      for (const l of lines) {
        const a = l.local.clone().multiplyScalar(size); body.localToWorld(tmp.copy(l.local)); const w = tmp.clone();
        const end = l.pt.clone();
        if (cut > 0) end.lerp(w, Math.min(1, cut * 1.2)).add(new THREE.Vector3(Math.sin(l.ph) * 6 * cut, -8 * cut * cut, 0));
        const lw = root.worldToLocal(w.clone()), le = root.worldToLocal(end.clone());
        const mid = lw.clone().add(le).multiplyScalar(0.5); mid.y -= 0.6 + Math.sin(t * 2 + l.ph) * 0.3;
        l.m.position.copy(mid);
        const d = le.clone().sub(lw); l.m.scale.set(1, Math.max(0.01, d.length()), 1);
        l.m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize());
        void a;
      }
      lineMat.opacity = 1 - cut; lineMat.transparent = cut > 0;
      rings.forEach((s, k) => {
        const u = sing === null ? -1 : (f - sing - k * 8) / 32;
        s.visible = u > 0 && u < 1;
        if (!s.visible) return;
        s.position.set(0, 1 * size, 7 * size + u * 10 * size);
        s.scale.setScalar(size * (3 + u * 22)); s.material.opacity = (1 - u) * 0.9;
      });
    },
  };
});

// ---------------------------------------------------------------- orbs (dreams, wishes, souls)
// Glowing spheres, each a bright core inside a soft halo, in a few colours.
//   count (60), colors, size [min, max] (halo diameter), glow (brightness, 1.2), twinkle (0..1)
//   mode "drift":   floating gently inside `box` [w, h, d] around `centre`;
//        "rise":    from the floor of `box` up through it, each on its own loop (lanterns, released wishes);
//        "stream":  from scattered points in `box` around `centre` to `to` between `f0` and `f1` (staggered), then
//                   circling `to` closely (being collected);
//        "vortex":  a spinning funnel around `centre` (`radius` at the top, narrowing toward `to` below or the centre);
//        "release": from `centre` bursting out to scattered points in `box` around `to` between `f0` and `f1`, then drifting.
vfx.add("orbs", (p, seed) => {
  const n = p.count ?? 60, cols: string[] = p.colors ?? ["#ffe07a", "#8ad8ff", "#ff9ad8", "#b8a0ff", "#9affc8"];
  const sz: [number, number] = p.size ?? [0.5, 1.2], gl = p.glow ?? 0.7, mode: string = p.mode ?? "drift", tw = p.twinkle ?? 0.35;
  const centre: V3 = p.centre ?? [0, 8, -10], box: V3 = p.box ?? [20, 8, 16], to: V3 = p.to ?? centre, f0 = p.f0 ?? 0, f1 = p.f1 ?? 45;
  const R = p.radius ?? 8, H = p.height ?? 14, r = rng(seed);
  const root = new THREE.Group();
  const orbs = Array.from({ length: n }, (_, i) => {
    const col = cols[i % cols.length], s = sz[0] + r() * (sz[1] - sz[0]);
    const halo = new THREE.Sprite(additive(disc(), hdr(col, gl * 0.55))); halo.scale.setScalar(s * 1.3);
    const core = new THREE.Sprite(additive(disc(), hdr("#ffffff", gl * 0.9))); core.scale.setScalar(s * 0.45);
    const g = new THREE.Group(); g.add(halo, core); root.add(g);
    return { g, halo, core, s, a: r(), b: r(), c: r(), ph: r() * Math.PI * 2 };
  });
  const inBox = (q: (typeof orbs)[number], c: V3): V3 => [c[0] + (q.a - 0.5) * box[0], c[1] + (q.b - 0.5) * box[1], c[2] + (q.c - 0.5) * box[2]];
  const at = (q: (typeof orbs)[number], f: number): V3 => {
    const w: V3 = [Math.sin(f * 0.05 + q.ph) * 0.6, Math.sin(f * 0.07 + q.ph * 1.3) * 0.5, Math.cos(f * 0.045 + q.ph) * 0.6];
    if (mode === "rise") {
      const per = 150 + q.c * 120, u = ((f / per + q.a) % 1 + 1) % 1;
      const p0 = inBox(q, centre), v = p.fall ? 1 - u : u; return [p0[0] + w[0] * 2, centre[1] - box[1] / 2 + v * box[1], p0[2] + w[2] * 2];   // fall: true = a shower coming down
    }
    if (mode === "stream") {
      const u = smooth((f - f0 - q.c * (f1 - f0) * 0.5) / Math.max(1, (f1 - f0) * 0.5));
      const ang = q.ph + f * 0.08, ring: V3 = [to[0] + Math.cos(ang) * (0.6 + q.a), to[1] + (q.b - 0.5) * 1.2, to[2] + Math.sin(ang) * (0.6 + q.a)];
      const a0 = inBox(q, centre), arc = Math.sin(u * Math.PI) * 3;
      const pt = lerp3(a0, ring, u); pt[1] += arc; return [pt[0] + w[0] * (1 - u), pt[1] + w[1] * (1 - u), pt[2] + w[2] * (1 - u)];
    }
    if (mode === "vortex") {
      const h = q.b, rad = R * (0.25 + 0.75 * h), ang = q.ph + f * (0.06 + (1 - h) * 0.08);
      const c = lerp3(to, centre, 1); return [c[0] + Math.cos(ang) * rad, c[1] - H / 2 + h * H + Math.sin(f * 0.1 + q.ph) * 0.3, c[2] + Math.sin(ang) * rad];
    }
    if (mode === "release") {
      const u = smooth((f - f0 - q.c * 10) / Math.max(1, f1 - f0));
      const pt = lerp3(centre, inBox(q, to), u); return [pt[0] + w[0] * u, pt[1] + w[1] * u, pt[2] + w[2] * u];
    }
    const p0 = inBox(q, centre); return [p0[0] + w[0] * 1.5, p0[1] + w[1] * 1.5, p0[2] + w[2] * 1.5];
  };
  return {
    object: root,
    update: (f) => {
      for (const q of orbs) {
        q.g.position.set(...at(q, f));
        const k = 1 - tw + tw * (0.5 + 0.5 * Math.sin(f * 0.21 + q.ph * 3));
        (q.halo.material as THREE.SpriteMaterial).opacity = k; (q.core.material as THREE.SpriteMaterial).opacity = 0.6 + 0.4 * k;
      }
    },
  };
});

// ---------------------------------------------------------------- moon with a face (2026-12-11, VN ep 19)
// A huge glowing moon disc facing +Z (turn it with yaw) with craters, a sleepy old face and a soft halo.
//   pos, size (radius, 30), yaw (deg), color ("#fff2c8"), glow (1.2), halo (1 = normal),
//   bright: brightness 0..1.5, or `brightFrom` -> `brightTo` between f0 and f1 (fading / lighting up),
//   eyes: 0 closed .. 1 open, or `eyesFrom` -> `eyesTo` between f0 and f1; bags (dark circles under the eyes, 0..1),
//   snore: frame it snores (mouth opens, the disc pulses, a ring of light goes out), face (false = a plain moon).
vfx.add("moonFace", (p, seed) => {
  const R = p.size ?? 30, col = p.color ?? "#f4e4b0", gl = p.glow ?? 0.7, f0 = p.f0 ?? 0, f1 = p.f1 ?? 60;
  const root = new THREE.Group(); root.position.set(...((p.pos ?? [0, 60, -200]) as V3)); root.rotation.y = (p.yaw ?? 0) * d2r;
  const mat = new THREE.MeshBasicMaterial({ color: col, fog: false }); const base = new THREE.Color(col);
  const disk = new THREE.Mesh(new THREE.CircleGeometry(R, 64), mat); root.add(disk);
  const r = rng(seed);
  const craterM = new THREE.MeshBasicMaterial({ color: base.clone().multiplyScalar(0.82), fog: false });
  for (let k = 0; k < 9; k++) {
    const a = r() * Math.PI * 2, d = Math.sqrt(r()) * R * 0.85, s = R * (0.05 + r() * 0.1);
    const x = Math.cos(a) * d, y = Math.sin(a) * d;
    if (p.face !== false && Math.abs(x) < R * 0.55 && y > -R * 0.45 && y < R * 0.35) continue;   // keep the face clear
    const c = new THREE.Mesh(new THREE.CircleGeometry(s, 20), craterM); c.position.set(x, y, 0.05); root.add(c);
  }
  const dark = new THREE.MeshBasicMaterial({ color: "#3a3550", fog: false }), bagM = new THREE.MeshBasicMaterial({ color: "#a89ab8", transparent: true, opacity: 0.6, fog: false });
  const eyes: THREE.Mesh[] = [], bags: THREE.Mesh[] = [], lids: THREE.Mesh[] = [];
  let mouth: THREE.Mesh | null = null;
  if (p.face !== false) {
    for (const s of [-1, 1]) {
      const b = new THREE.Mesh(new THREE.CircleGeometry(R * 0.13, 24), bagM); b.position.set(s * R * 0.3, R * 0.02, 0.08); b.scale.y = 0.7; root.add(b); bags.push(b);
      const e = new THREE.Mesh(new THREE.CircleGeometry(R * 0.1, 24), dark); e.position.set(s * R * 0.3, R * 0.12, 0.1); root.add(e); eyes.push(e);
      const l = new THREE.Mesh(new THREE.PlaneGeometry(R * 0.22, R * 0.035), dark); l.position.set(s * R * 0.3, R * 0.1, 0.11); root.add(l); lids.push(l);
      const brow = new THREE.Mesh(new THREE.PlaneGeometry(R * 0.2, R * 0.035), dark); brow.position.set(s * R * 0.3, R * 0.27, 0.1); brow.rotation.z = s * 0.15; root.add(brow);
    }
    mouth = new THREE.Mesh(new THREE.CircleGeometry(R * 0.07, 24), dark); mouth.position.set(0, -R * 0.25, 0.1); root.add(mouth);
    for (const s of [-1, 1]) { const ch = new THREE.Mesh(new THREE.CircleGeometry(R * 0.08, 20), new THREE.MeshBasicMaterial({ color: "#ffc8b0", transparent: true, opacity: 0.5, fog: false })); ch.position.set(s * R * 0.48, -R * 0.12, 0.09); root.add(ch); }
  }
  const halo = new THREE.Sprite(additive(disc(), hdr(col, 0.35))); halo.position.z = -1; root.add(halo);
  const ring = new THREE.Sprite(additive(disc(), hdr("#ffffff", 0.8))); ring.visible = false; root.add(ring);
  const ramp = (a: number | undefined, b: number | undefined, d: number, f: number) => a === undefined ? d : a + (b ?? a - a) * 0 + ((b ?? a) - a) * smooth((f - f0) / Math.max(1, f1 - f0));
  return {
    object: root,
    update: (f) => {
      let br = p.brightFrom !== undefined ? ramp(p.brightFrom, p.brightTo, 1, f) : (p.bright ?? 1);
      const open = p.eyesFrom !== undefined ? ramp(p.eyesFrom, p.eyesTo, 1, f) : (p.eyes ?? 1);
      const sn = p.snore === undefined ? -1 : (f - p.snore) / 30;
      if (sn > 0 && sn < 1) br *= 1 + 0.5 * Math.sin(sn * Math.PI);
      mat.color.copy(base).multiplyScalar(Math.max(0.12, br * gl));
      craterM.color.copy(base).multiplyScalar(Math.max(0.1, br * gl * 0.8));
      halo.scale.setScalar(R * 3.4 * (p.halo ?? 1)); halo.material.opacity = Math.min(1, br) * 0.9;
      for (const e of eyes) { e.scale.y = Math.max(0.05, open); e.visible = open > 0.12; }
      for (const l of lids) l.visible = open <= 0.12;
      for (const b of bags) b.visible = (p.bags ?? 0.6) > 0;
      bagM.opacity = (p.bags ?? 0.6) * (1 - Math.max(0, br - 1));
      if (mouth) { const o = sn > 0 && sn < 1 ? 1 + 1.4 * Math.sin(sn * Math.PI) : 1; mouth.scale.set(o, o * (open < 0.3 ? 0.5 : 1), 1); }
      ring.visible = sn > 0 && sn < 1;
      if (ring.visible) { ring.scale.setScalar(R * (2.5 + sn * 8)); ring.material.opacity = (1 - sn) * 0.7; }
    },
  };
});

// ---------------------------------------------------------------- moonlight train (2026-12-11, VN ep 19)
// A short blocky train of pale carriages with warm windows and a round lamp, riding a glowing rail through the air.
//   path: [[x,y,z], ...] (2+ points), f0 / f1: the head travels the whole path between these frames (eased in and out;
//   before f0 it waits at the start, after f1 it stays at the end), cars (4), gap (studs between carriages, 0.6),
//   size (1 = a carriage 7 studs long), color ("#e8eef8"), trim ("#6a7ad8"), windows ("#ffe08a"), rail (true: draw the
//   glowing track along the path), railColor ("#bfe4ff"), smoke (true: puffs of light from the engine).
vfx.add("moonTrain", (p, seed) => {
  const pts: V3[] = p.path ?? [[-60, 40, -60], [0, 20, -30], [30, 8, -10]];
  const n = p.cars ?? 4, S = p.size ?? 1, gap = (p.gap ?? 0.6) * S, L = 7 * S, f0 = p.f0 ?? 0, f1 = p.f1 ?? 90;
  const M = (c: string, e = 0.15) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.5, emissive: new THREE.Color(c), emissiveIntensity: e });
  const body = M(p.color ?? "#c8d0e8", 0.08), trim = M(p.trim ?? "#4a5ab8", 0.1), win = M(p.windows ?? "#ffd070", 0.9), wheel = M("#3a3a4a", 0);
  const root = new THREE.Group();
  const B = (g: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w * S, h * S, d * S), m); b.position.set(x * S, y * S, z * S); b.castShadow = true; g.add(b); return b; };
  const cars = Array.from({ length: n }, (_, k) => {
    const g = new THREE.Group(); root.add(g);
    B(g, 3.2, 3.0, 7, body, 0, 2.2, 0); B(g, 3.4, 0.4, 7.2, trim, 0, 3.8, 0); B(g, 3.3, 0.5, 7.1, trim, 0, 0.8, 0);
    for (let w = 0; w < 3; w++) for (const s of [-1, 1]) B(g, 0.1, 1.0, 1.4, win, s * 1.62, 2.5, -2.2 + w * 2.2);
    for (const s of [-1, 1]) for (const z of [-2.4, 2.4]) { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.55 * S, 0.55 * S, 0.3 * S, 12), wheel); c.rotation.z = Math.PI / 2; c.position.set(s * 1.5 * S, 0.45 * S, z * S); g.add(c); }
    if (k === 0) {   // the engine: a rounded nose with a big lamp and a funnel
      B(g, 2.8, 2.6, 1.4, trim, 0, 2.0, 4.0);
      const lamp = new THREE.Mesh(new THREE.CylinderGeometry(0.8 * S, 0.8 * S, 0.3 * S, 20), M("#fff6c8", 1.4)); lamp.rotation.x = Math.PI / 2; lamp.position.set(0, 2.2 * S, 4.8 * S); g.add(lamp);
      const fun = new THREE.Mesh(new THREE.CylinderGeometry(0.5 * S, 0.7 * S, 1.6 * S, 12), trim); fun.position.set(0, 4.6 * S, 2.6 * S); g.add(fun);
      const glow = new THREE.Sprite(additive(disc(), hdr("#fff2b0", 0.7))); glow.scale.setScalar(5 * S); glow.position.set(0, 2.2 * S, 5.4 * S); g.add(glow);
    }
    return g;
  });
  // the path as a polyline with cumulative lengths
  const seg = pts.slice(1).map((q, i) => new THREE.Vector3(...q).distanceTo(new THREE.Vector3(...pts[i])));
  const total = seg.reduce((a, b) => a + b, 0);
  const at = (d: number): THREE.Vector3 => {
    d = Math.max(0, Math.min(total, d));
    for (let i = 0; i < seg.length; i++) { if (d <= seg[i] || i === seg.length - 1) return new THREE.Vector3(...pts[i]).lerp(new THREE.Vector3(...pts[i + 1]), seg[i] ? Math.min(1, d / seg[i]) : 0); d -= seg[i]; }
    return new THREE.Vector3(...pts[pts.length - 1]);
  };
  if (p.rail !== false) {
    const rm = new THREE.MeshBasicMaterial({ color: hdr(p.railColor ?? "#bfe4ff", 1.0), transparent: true, opacity: 0.7, fog: false });
    pts.slice(1).forEach((q, i) => {
      const a = new THREE.Vector3(...pts[i]), b = new THREE.Vector3(...q), len = a.distanceTo(b);
      for (const s of [-1, 1]) {
        const m = new THREE.Mesh(new THREE.BoxGeometry(0.18 * S, 0.12 * S, len), rm); m.position.copy(a).lerp(b, 0.5); m.lookAt(b); m.translateX(s * 1.4 * S); m.translateY(-0.1 * S); root.add(m);
      }
    });
  }
  const puffs = p.smoke === false ? [] : Array.from({ length: 10 }, () => { const s = new THREE.Sprite(additive(disc(), hdr("#e8f4ff", 0.5))); root.add(s); return s; });
  void seed;
  return {
    object: root,
    update: (f) => {
      const u = smooth((f - f0) / Math.max(1, f1 - f0)), head = u * total;
      cars.forEach((g, k) => {
        const d = head - k * (L + gap), a = at(d), b = at(d + 0.5);
        if (b.distanceTo(a) < 1e-4) b.copy(at(d)).add(at(d + 1).sub(at(d - 1)));
        g.position.copy(a); g.position.y += Math.sin(f * 0.3 + k) * 0.04 * S;
        g.lookAt(b.x, b.y, b.z);
        g.visible = d > -L * 0.2;
      });
      puffs.forEach((s, k) => {
        const age = ((f * 0.04 + k / puffs.length) % 1), d = head - age * 6 * S, q = at(d);
        s.position.set(q.x, q.y + (5 + age * 6) * S, q.z); s.scale.setScalar((1.5 + age * 4) * S); s.material.opacity = (1 - age) * 0.6;
      });
    },
  };
});

// ---------------------------------------------------------------- flying books (2026-12-11, VN ep 20)
// Books that fly by flapping their covers like wings: two cover boards hinged at the spine round a block of pages.
//   count (20), colors, size [min, max] (cover height in studs, [0.8, 1.4]), speed (0.12), glow (0.1)
//   mode "school" round `centre` (radius [rx, rz], height), "stream" along `yaw` through `box`, "gather" from `box` to a ring
//   round `to` between f0 and f1, "land": from `box` round `centre` onto points next to `to` (shoulders) between f0 and f1,
//   then they sit with covers half open; "vortex": spinning up a funnel round `centre` (radius, height).
vfx.add("books", (p, seed) => {
  const n = p.count ?? 20, cols: string[] = p.colors ?? ["#c8382c", "#2f6fd8", "#2f8f5a", "#e2a83c", "#7a3aa8", "#d85a8a", "#3a3a4a"];
  const sz: [number, number] = p.size ?? [0.8, 1.4], speed = p.speed ?? 0.12, gl = p.glow ?? 0.1, mode: string = p.mode ?? "school";
  const centre: V3 = p.centre ?? [0, 8, -8], to: V3 = p.to ?? centre, box: V3 = p.box ?? [24, 6, 16], f0 = p.f0 ?? 0, f1 = p.f1 ?? 50;
  const rad: [number, number] = Array.isArray(p.radius) ? [p.radius[0], p.radius[1]] : [p.radius ?? 7, p.radius ?? 5], H = p.height ?? 5, yaw = (p.yaw ?? 90) * d2r;
  const r = rng(seed), root = new THREE.Group();
  const pageM = new THREE.MeshStandardMaterial({ color: "#f4ecd8", roughness: 0.8, emissive: new THREE.Color("#f4ecd8"), emissiveIntensity: gl });
  const books = Array.from({ length: n }, (_, i) => {
    const c = cols[i % cols.length], h = sz[0] + r() * (sz[1] - sz[0]), w = h * 0.72;
    const cm = new THREE.MeshStandardMaterial({ color: c, roughness: 0.6, emissive: new THREE.Color(c), emissiveIntensity: gl });
    const g = new THREE.Group(), wings: THREE.Group[] = [];
    for (const s of [-1, 1]) {   // spine along Z (the book flies spine-first); covers hinge round Z
      const hinge = new THREE.Group(); g.add(hinge);
      const cov = new THREE.Mesh(new THREE.BoxGeometry(w, 0.06 * h, h), cm); cov.position.x = s * w / 2; hinge.add(cov);
      const pg = new THREE.Mesh(new THREE.BoxGeometry(w * 0.92, 0.12 * h, h * 0.94), pageM); pg.position.set(s * w * 0.48, -0.08 * h, 0); hinge.add(pg);
      wings.push(hinge);
    }
    const spine = new THREE.Mesh(new THREE.BoxGeometry(0.12 * h, 0.12 * h, h), cm); g.add(spine);
    root.add(g);
    return { g, wings, h, ph: r() * Math.PI * 2, a: r(), b: r(), c: r(), sp: speed * (0.75 + r() * 0.5) };
  });
  const inBox = (q: (typeof books)[number], c: V3): V3 => [c[0] + (q.a - 0.5) * box[0], c[1] + (q.b - 0.5) * box[1], c[2] + (q.c - 0.5) * box[2]];
  const at = (q: (typeof books)[number], f: number): V3 => {
    const wob = Math.sin(f * 0.13 + q.ph) * 0.35;
    if (mode === "school") { const ang = q.ph + f * q.sp / Math.max(3, (rad[0] + rad[1]) / 2), rr = 0.7 + q.a * 0.5; return [centre[0] + Math.cos(ang) * rad[0] * rr, centre[1] + (q.b - 0.5) * H + wob, centre[2] + Math.sin(ang) * rad[1] * rr]; }
    if (mode === "vortex") { const hh = q.b, rr = (rad[0]) * (0.3 + 0.7 * hh), ang = q.ph + f * (0.05 + (1 - hh) * 0.06); return [centre[0] + Math.cos(ang) * rr, centre[1] - H / 2 + hh * H + wob * 0.5, centre[2] + Math.sin(ang) * rr]; }
    if (mode === "gather" || mode === "land") {
      const u = smooth((f - f0 - q.c * (f1 - f0) * 0.4) / Math.max(1, (f1 - f0) * 0.6)), a0 = inBox(q, centre);
      let end: V3;
      if (mode === "land") { const i = books.indexOf(q), s = i % 2 ? 1 : -1, k = Math.floor(i / 2); end = [to[0] + s * (1.0 + 0.1 * k), to[1] + 0.25 * k, to[2] + 0.1 * k]; }
      else { const ang = q.ph + f * q.sp / 2.2, rr = 2.2 + q.a * 1.6; end = [to[0] + Math.cos(ang) * rr, to[1] + (q.b - 0.5) * 2 + wob, to[2] + Math.sin(ang) * rr]; }
      const pt = lerp3(a0, end, u); pt[1] += Math.sin(u * Math.PI) * 2; return [pt[0] + wob * (1 - u), pt[1] + wob * (1 - u), pt[2]];
    }
    const span = box[0], dir: V3 = [Math.sin(yaw), 0, Math.cos(yaw)], side: V3 = [Math.cos(yaw), 0, -Math.sin(yaw)];
    const s = ((q.a * span + f * q.sp * 1.3) % span + span) % span - span / 2, off = (q.c - 0.5) * box[2];
    return [centre[0] + dir[0] * s + side[0] * off, centre[1] + (q.b - 0.5) * box[1] + wob, centre[2] + dir[2] * s + side[2] * off];
  };
  return {
    object: root,
    update: (f) => {
      for (const q of books) {
        const a = at(q, f), b = at(q, f + 1); q.g.position.set(...a);
        const landed = mode === "land" && f > f1 + 10;
        if (!landed) face(q.g, [b[0] - a[0], b[1] - a[1], b[2] - a[2]], Math.sin(f * 0.1 + q.ph) * 0.15); else q.g.rotation.set(0, q.ph, 0);
        const flap = landed ? 0.5 : 0.35 + 0.55 * Math.sin(f * (0.5 + q.sp) + q.ph);
        q.wings[0].rotation.z = flap; q.wings[1].rotation.z = -flap;
      }
    },
  };
});
