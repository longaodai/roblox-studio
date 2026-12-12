// Myth and magic effects (video #5 onward): the fox spirit (kitsune, also as its stone statue and as a cat-sized fox),
// a dragon of blue fox-fire, fireworks and glowing text in the sky. Stateless like every effect: frame + seed only.
import * as THREE from "three";
import { hash01, rng } from "../core/rng";
import { additive, disc, hdr, star, vfx } from "./index";

type V3 = [number, number, number];
const d2r = Math.PI / 180;
const keyed = (keys: { f: number; s: number }[] | undefined, f: number, dflt = 1) => {
  if (!keys?.length) return dflt;
  if (f <= keys[0].f) return keys[0].s;
  for (let i = 1; i < keys.length; i++) if (f <= keys[i].f) {
    const u = (f - keys[i - 1].f) / Math.max(1e-6, keys[i].f - keys[i - 1].f), e = u * u * (3 - 2 * u);
    return keys[i - 1].s + (keys[i].s - keys[i - 1].s) * e;
  }
  return keys[keys.length - 1].s;
};

// ---------------------------------------------------------------- fox (kitsune)
// A blocky white fox in the same toy language as the avatars: box body, box head with a snout, pyramid ears, red face
// markings, glowing slit eyes and a fan of tails that sway. At size 1 the shoulder is about 3.2 studs high (a large
// dog); size 3.2 is as big as a bus; size 0.35 is a cat.
//   pos, yaw (deg), size, sizeKeys [{f, s}] (multiplies size), tails (9), sit (statue pose), stone (grey, still),
//   rope (red rope with paper zigzags round the neck), eyes: frame the eyes light up (-1 = always lit, null = never),
//   fire: blue flame on every tail tip, appear: frame it materialises (flash + grow), wink: frame of a wink,
//   spirit: 0..1 self-glow, lookAt: [x, z] the head turns toward
vfx.add("fox", (p, seed) => {
  const size = p.size ?? 1, tails = p.tails ?? 9, stone = !!p.stone, sit = !!p.sit;
  const root = new THREE.Group(), body = new THREE.Group();
  root.add(body);
  const white = stone ? "#9c9a92" : "#f6f4f0", cream = stone ? "#8a8880" : "#fff8ea", red = stone ? "#7e7c76" : "#d8283a";
  const spirit = stone ? 0 : (p.spirit ?? 0.28);
  const M = (c: string, o: Partial<THREE.MeshStandardMaterialParameters> = {}) =>
    new THREE.MeshStandardMaterial({ color: c, roughness: stone ? 1 : 0.8, emissive: new THREE.Color(c).lerp(new THREE.Color("#bfe4ff"), 0.4), emissiveIntensity: spirit, ...o });
  const fur = M(white), furL = M(cream), mark = M(red, { emissiveIntensity: stone ? 0 : 0.5 }), dark = M(stone ? "#5c5a54" : "#22202a", { emissiveIntensity: 0 });
  const B = (w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number, parent: THREE.Object3D = body) => {
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = true; b.receiveShadow = true; parent.add(b); return b;
  };
  // body and legs (feet at y 0, facing +Z)
  const torso = new THREE.Group(); body.add(torso);
  if (sit) { torso.position.set(0, 1.0, -0.6); torso.rotation.x = -38 * d2r; }
  B(2.2, 2.0, 4.0, fur, 0, 3.0 - (sit ? 1 : 0), 0, torso);
  B(1.9, 1.6, 1.2, furL, 0, 2.8 - (sit ? 1 : 0), 1.7, torso);                      // pale chest ruff
  const legs: THREE.Mesh[] = [];
  for (const [x, z] of [[0.7, 1.4], [-0.7, 1.4], [0.7, -1.4], [-0.7, -1.4]]) {
    const front = z > 0;
    if (sit && !front) { B(0.9, 1.0, 1.8, fur, x * 1.25, 0.5, -0.6); continue; }  // folded haunches
    const l = B(0.7, 2.2, 0.7, fur, x, 1.1, sit ? 0.9 : z); legs.push(l);
    B(0.74, 0.5, 0.74, dark, x, 0.25, sit ? 0.9 : z);                               // dark socks
  }
  // head
  const head = new THREE.Group(); head.position.set(0, sit ? 4.9 : 4.4, sit ? 1.0 : 2.3); body.add(head);
  B(1.9, 1.6, 1.7, fur, 0, 0, 0, head);
  B(1.0, 0.7, 1.3, furL, 0, -0.35, 1.3, head);                                    // snout
  B(0.36, 0.28, 0.2, dark, 0, -0.12, 1.98, head);                                 // nose
  for (const s of [-1, 1]) {
    const ear = new THREE.Mesh(new THREE.ConeGeometry(0.5, 1.3, 4), fur); ear.position.set(s * 0.6, 1.3, -0.1); ear.rotation.set(0, Math.PI / 4, s * -0.18); ear.castShadow = true; head.add(ear);
    const inner = new THREE.Mesh(new THREE.ConeGeometry(0.3, 0.9, 4), mark); inner.position.set(s * 0.6, 1.22, 0.12); inner.rotation.set(0.1, Math.PI / 4, s * -0.18); head.add(inner);
    // red kumadori-like markings sweeping up from the eyes, and a grin line
    const m1 = B(0.6, 0.12, 0.06, mark, s * 0.55, 0.42, 0.87, head); m1.rotation.z = s * 0.45;
    const m2 = B(0.4, 0.1, 0.06, mark, s * 0.25, 0.75, 0.87, head); m2.rotation.z = s * -0.3;
    const grin = B(0.5, 0.07, 0.06, dark, s * 0.3, -0.58, 1.96, head); grin.rotation.z = s * 0.35;
  }
  const eyeCol = new THREE.Color(p.eyeColor ?? "#7fd8ff");
  const eyeMat = new THREE.MeshStandardMaterial({ color: stone ? "#6a6862" : "#1a1a24", emissive: eyeCol, emissiveIntensity: 0, roughness: 0.4 });
  const eyes = [-1, 1].map((s) => { const e = B(0.52, 0.16, 0.06, eyeMat, s * 0.46, 0.22, 0.87, head); e.rotation.z = s * 0.22; return e; });
  // rope round the neck: a twisted red torus with white paper zigzags (shide)
  const ropeG = new THREE.Group(); ropeG.visible = p.rope !== false && !!p.rope; head.add(ropeG);
  if (p.rope) {
    const rope = new THREE.Mesh(new THREE.TorusGeometry(1.15, 0.2, 8, 24), new THREE.MeshStandardMaterial({ color: "#c41e2a", roughness: 0.8 }));
    rope.rotation.x = Math.PI / 2; rope.position.set(0, -1.0, -0.15); rope.scale.set(1, 1.15, 1); ropeG.add(rope);
    const paper = new THREE.MeshStandardMaterial({ color: "#f8f8f4", roughness: 0.9, side: THREE.DoubleSide });
    for (const s of [-1, 1]) for (let k = 0; k < 4; k++) {
      const sh = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.32, 0.04), paper); sh.position.set(s * 0.45 + (k % 2) * s * 0.12, -1.3 - k * 0.3, 1.1); ropeG.add(sh);
    }
  }
  // tails: a fan of curved chains, tapering, with a pale blue tip
  const tailG = new THREE.Group(); tailG.position.set(0, sit ? 1.6 : 3.4, sit ? -2.2 : -2.0); body.add(tailG);
  const tipM = M(stone ? "#8e8c86" : "#d6f0ff", { emissiveIntensity: stone ? 0 : 0.9 });
  const chains = Array.from({ length: tails }, (_, t) => {
    const spread = tails === 1 ? 0 : (t / (tails - 1) - 0.5) * 2;   // -1..1
    const segs: THREE.Group[] = [];
    let parent: THREE.Object3D = tailG;
    for (let k = 0; k < 6; k++) {
      const g = new THREE.Group(); g.position.set(0, k === 0 ? 0 : 0.9, 0); parent.add(g); segs.push(g);
      const w = 0.95 - k * 0.08;
      B(w, 1.0, w, k === 5 ? tipM : fur, 0, 0.45, 0, g);
      parent = g;
    }
    segs[0].rotation.set(-0.5 - 0.15 * Math.abs(spread), 0, spread * 1.15);
    return { segs, spread, ph: hash01(t, seed) * 6.28 };
  });
  const tipFlames = (p.fire && !stone) ? chains.map((c, t) => {
    const fl = vfx.get("flame")({ size: p.fireSize ?? 0.55, gain: 0.9, palette: "fox", light: t % 3 === 0 ? 4 : 0, reach: 10 }, seed + t * 13);
    c.segs[5].add(fl.object); fl.object.position.set(0, 0.9, 0);
    return fl;
  }) : [];
  const pedestal = p.pedestal ? (() => { const g = new THREE.Mesh(new THREE.BoxGeometry(3.4, 2.2, 5.0), new THREE.MeshStandardMaterial({ color: "#8a8780", roughness: 1 })); g.position.y = -1.1; g.castShadow = g.receiveShadow = true; root.add(g); return g; })() : null;
  if (pedestal) body.position.y = 0;
  // the materialising flash
  const flash = new THREE.Sprite(additive(disc(), hdr("#9fdcff", 1.4))); flash.visible = false; root.add(flash);
  const ring = new THREE.Sprite(additive(star(seed), hdr("#d8f2ff", 1.2))); ring.visible = false; root.add(ring);
  const pos: V3 = p.pos ?? [0, 0, 0];
  root.position.set(...pos); root.rotation.y = (p.yaw ?? 0) * d2r;
  if (pedestal) root.position.y += 2.2;
  const eyesOn: number | null = p.eyes === undefined ? (stone ? null : -1) : p.eyes;
  const appear: number | null = p.appear ?? null, wink: number | null = p.wink ?? null;
  return {
    object: root,
    update: (f, cam) => {
      const grow = appear === null ? 1 : Math.min(1, Math.max(0, (f - appear) / 12));
      const pop = appear === null ? 1 : grow <= 0 ? 0 : grow < 1 ? grow * (1.15 - 0.15 * grow) : 1;
      const s = size * keyed(p.sizeKeys, f) * Math.max(0.0001, pop);
      body.scale.setScalar(s); body.visible = pop > 0.001;
      if (appear !== null) {
        const a = (f - appear) / 16; flash.visible = ring.visible = a > -0.2 && a < 1;
        const k = Math.max(0, 1 - Math.abs(a) * 1.2);
        flash.scale.setScalar(size * 9 * (0.4 + a)); ring.scale.setScalar(size * 12 * (0.3 + a)); flash.position.y = ring.position.y = size * 3;
        flash.material.opacity = ring.material.opacity = k; ring.material.rotation = f * 0.05;
      }
      if (stone) return;
      // breathing, head tilt and tail sway
      const t = f / 30;
      body.position.y = (pedestal ? 0 : 0) + Math.sin(t * 2.1) * 0.04 * s;
      head.rotation.set(Math.sin(t * 1.3) * 0.05, (p.headYaw ?? 0) * d2r + Math.sin(t * 0.8) * 0.08, Math.sin(t * 1.1 + 1) * 0.06);
      for (const c of chains) c.segs.forEach((g, k) => { if (k) g.rotation.set(Math.sin(t * 2.2 + c.ph - k * 0.6) * 0.16 - 0.08, 0, Math.sin(t * 1.6 + c.ph - k * 0.5) * 0.14); });
      const lit = eyesOn !== null && f >= eyesOn ? Math.min(1, (f - eyesOn) / 6) : 0;
      eyeMat.emissiveIntensity = 2.6 * lit;
      const wk = wink !== null && f >= wink && f < wink + 9;
      eyes[1].scale.y = wk ? 0.25 : 1;
      for (const fl of tipFlames) fl.update(f, cam);
    },
  };
});

// stone statue whose eyes can light up: the same builder, kept as a named effect for readability in story files
vfx.add("foxStatue", (p, seed) => vfx.get("fox")({ ...p, stone: true, sit: true, tails: p.tails ?? 1, rope: p.rope ?? true, pedestal: p.pedestal ?? true }, seed));

// ---------------------------------------------------------------- dragon of blue fox-fire
// A long serpent of glowing segments that swims along a sine path around `centre`, head first, with horns and white
// eyes. `charge`: [f0, f1, [x, y, z]] moves the whole dragon to that point between the two frames (it rushes in).
//   centre, length (40), radius (1.4), amp (6), appear (frame it starts to pour out of nothing), speed, yaw
vfx.add("dragon", (p, seed) => {
  const N = 44, L = p.length ?? 40, R = p.radius ?? 1.4, A = p.amp ?? 6, speed = p.speed ?? 1, appear = p.appear ?? -1000;
  // palette "fire" (blue fox-fire, default) or "shadow" (the shadow eater: smoky black with violet eyes); vanish = frame it starts dissolving into fog
  const dark = p.palette === "shadow", vanish = p.vanish ?? Infinity;
  const g = new THREE.Group(), segs: { m: THREE.Mesh; glow: THREE.Sprite }[] = [];
  const core = dark ? new THREE.MeshStandardMaterial({ color: "#14121e", emissive: new THREE.Color("#2a1a48"), emissiveIntensity: 0.35, roughness: 0.9, transparent: true })
                    : new THREE.MeshStandardMaterial({ color: "#5ab8ff", emissive: new THREE.Color("#2a7ae0"), emissiveIntensity: 0.9, roughness: 0.4, transparent: true });
  const scale = dark ? new THREE.MeshStandardMaterial({ color: "#241e38", emissive: new THREE.Color("#4a2a78"), emissiveIntensity: 0.4, roughness: 0.8, transparent: true })
                     : new THREE.MeshStandardMaterial({ color: "#bfe8ff", emissive: new THREE.Color("#6ac8ff"), emissiveIntensity: 1.1, roughness: 0.4, transparent: true });
  for (let i = 0; i < N; i++) {
    const u = i / (N - 1), r = R * (u < 0.1 ? 1.15 : 1 - Math.pow(u, 1.6) * 0.8);
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(r, 1), i % 3 ? core : scale); g.add(m);
    if (i % 3 === 0) { const fin = new THREE.Mesh(new THREE.ConeGeometry(r * 0.5, r * 1.6, 4), scale); fin.position.y = r * 1.1; m.add(fin); }   // dorsal fins
    const glow = dark ? new THREE.Sprite(new THREE.SpriteMaterial({ map: disc(), color: "#0c0a16", transparent: true, opacity: 0.55, depthWrite: false })) : new THREE.Sprite(additive(i % 4 ? disc() : star(i), hdr("#4ab0ff", 0.16)));
    glow.scale.setScalar(r * (dark ? 4.6 : 3.2)); g.add(glow);
    segs.push({ m, glow });
  }
  // head: a long box skull with a jaw, two swept horns and white eyes
  const head = new THREE.Group(); g.add(head);
  const hm = dark ? new THREE.MeshStandardMaterial({ color: "#1a1626", emissive: new THREE.Color("#3a2260"), emissiveIntensity: 0.4, roughness: 0.8, transparent: true })
                  : new THREE.MeshStandardMaterial({ color: "#c8f0ff", emissive: new THREE.Color("#5ab8ff"), emissiveIntensity: 1.0, roughness: 0.4, transparent: true });
  const skull = new THREE.Mesh(new THREE.BoxGeometry(R * 2.2, R * 1.4, R * 3.2), hm); head.add(skull);
  const jaw = new THREE.Mesh(new THREE.BoxGeometry(R * 1.8, R * 0.5, R * 2.6), hm); jaw.position.set(0, -R * 0.9, R * 0.3); head.add(jaw);
  for (const s of [-1, 1]) {
    const horn = new THREE.Mesh(new THREE.ConeGeometry(R * 0.35, R * 3, 5), hm); horn.position.set(s * R * 0.7, R * 1.2, -R * 1.4); horn.rotation.set(-1.1, 0, s * 0.3); head.add(horn);
    const eye = new THREE.Mesh(new THREE.BoxGeometry(R * 0.5, R * 0.25, 0.1), new THREE.MeshBasicMaterial({ color: dark ? new THREE.Color("#e8c8ff").multiplyScalar(2.2) : "#1a1a3a", transparent: true })); eye.position.set(s * R * 0.65, R * 0.3, R * 1.62); head.add(eye);
    const wh = new THREE.Mesh(new THREE.BoxGeometry(R * 0.12, R * 0.12, R * 2.4), hm); wh.position.set(s * R * 1.0, -R * 0.2, R * 2.2); wh.rotation.set(0.3, s * 0.5, 0); head.add(wh); // whiskers
  }
  const light = new THREE.PointLight(dark ? "#8a5ad8" : "#4ab0ff", dark ? 8 : 30, 50, 2); g.add(light);
  const centre: V3 = p.centre ?? [0, 8, -10], yaw = (p.yaw ?? 0) * d2r;
  const ch = p.charge as [number, number, V3] | undefined;
  const at = (u: number, t: number, out: THREE.Vector3) => {
    const s = u * L;   // the body trails behind the head along a swimming sine
    out.set(Math.sin(s * 0.22 - t * 3 * speed) * A, Math.sin(s * 0.15 - t * 2.1 * speed + 1) * A * 0.45, -s + L * 0.3);
    out.applyAxisAngle(new THREE.Vector3(0, 1, 0), yaw);
    return out;
  };
  const a = new THREE.Vector3(), b = new THREE.Vector3();
  return {
    object: g,
    update: (f) => {
      const t = f / 30, grown = Math.min(1, Math.max(0, (f - appear) / 24));
      let c = new THREE.Vector3(...centre);
      if (ch) { const u = Math.min(1, Math.max(0, (f - ch[0]) / Math.max(1, ch[1] - ch[0]))), e = u * u; c = c.lerp(new THREE.Vector3(...ch[2]), e); }
      g.position.copy(c);
      segs.forEach((sg, i) => {
        const u = i / (N - 1), vis = u <= grown;
        sg.m.visible = sg.glow.visible = vis;
        at(u, t, a); sg.m.position.copy(a); sg.glow.position.copy(a);
        sg.glow.material.rotation = f * 0.1 + i;
      });
      head.visible = grown > 0;
      at(0, t, a); at(0.03, t, b);
      head.position.copy(a); head.lookAt(a.clone().multiplyScalar(2).sub(b).add(g.position)); // face along the motion
      head.position.copy(a);
      light.position.copy(a);
      const fade = Number.isFinite(vanish) ? Math.max(0, 1 - (f - vanish) / 30) : 1;
      light.intensity = (dark ? 8 : 30) * grown * fade;
      for (const m of [core, scale, hm]) m.opacity = fade;
      head.traverse((o) => { const mm = (o as THREE.Mesh).material as THREE.Material | undefined; if (mm) mm.opacity = fade; });
      segs.forEach((sg) => { sg.glow.material.opacity = (dark ? 0.55 : 1) * fade; sg.glow.scale.setScalar(sg.glow.scale.x * (fade < 1 ? 1.01 : 1)); });
      g.visible = fade > 0.01;
    },
  };
});

// ---------------------------------------------------------------- fireworks
// bursts: [{ f, pos, color, r }] or automatic: every N frames inside `box` around `centre`. Each burst throws 70 sparks
// out on a sphere; they slow, fall and fade over 50 frames.
vfx.add("fireworks", (p, seed) => {
  const colors: string[] = p.colors ?? ["#ff5a7a", "#ffd24a", "#6ae0ff", "#b06aff", "#7aff8a", "#ffffff"];
  let bursts: { f: number; pos: V3; color: string; r: number }[] = p.bursts ?? [];
  if (!bursts.length) {
    const every = p.every ?? 12, box: V3 = p.box ?? [60, 20, 20], c: V3 = p.centre ?? [0, 40, -60], r = rng(seed);
    for (let f = -40; f < (p.until ?? 300); f += every * (0.6 + r() * 0.8))
      bursts.push({ f: Math.round(f), pos: [c[0] + (r() - 0.5) * box[0], c[1] + (r() - 0.5) * box[1], c[2] + (r() - 0.5) * box[2]], color: colors[Math.floor(r() * colors.length)], r: (p.size ?? 9) * (0.7 + r() * 0.6) });
  }
  const K = 70, LIFE = 50, g = new THREE.Group();
  const sparks = bursts.map((bu, j) => {
    const dirs = Array.from({ length: K }, (_, i) => {
      const y = 1 - (2 * (i + 0.5)) / K, rr = Math.sqrt(1 - y * y), th = i * 2.39996 + hash01(j, seed) * 6;
      return new THREE.Vector3(Math.cos(th) * rr, y, Math.sin(th) * rr);
    });
    const sp = dirs.map(() => { const s = new THREE.Sprite(additive(disc(), hdr(bu.color, 2.2))); g.add(s); return s; });
    const flash = new THREE.Sprite(additive(star(j), hdr(bu.color, 2.5))); g.add(flash);
    const light = new THREE.PointLight(bu.color, 0, 120, 1.5); light.position.set(...bu.pos); g.add(light);
    return { bu, dirs, sp, flash, light };
  });
  return {
    object: g,
    update: (f) => {
      for (const s of sparks) {
        const age = f - s.bu.f, alive = age >= 0 && age < LIFE;
        const u = age / LIFE, out = s.bu.r * (1 - Math.pow(1 - Math.min(1, age / 18), 3)), fall = 0.004 * age * age;
        s.sp.forEach((sp, i) => {
          sp.visible = alive;
          if (!alive) return;
          sp.position.set(s.bu.pos[0] + s.dirs[i].x * out, s.bu.pos[1] + s.dirs[i].y * out - fall, s.bu.pos[2] + s.dirs[i].z * out);
          sp.scale.setScalar(0.9 * (1 - u * 0.6) * (0.7 + 0.6 * hash01(i + Math.floor(f / 2), seed)));
          sp.material.opacity = (1 - u) * (u > 0.6 ? 0.6 + 0.4 * hash01(i * 3 + Math.floor(f), seed) : 1);   // crackle as they die
        });
        s.flash.visible = alive && age < 8; s.flash.position.set(...s.bu.pos); s.flash.scale.setScalar(s.bu.r * 1.4 * (1 - age / 8));
        s.light.intensity = alive ? 60 * Math.max(0, 1 - age / 20) : 0;
      }
    },
  };
});

// ---------------------------------------------------------------- glowing text in the sky (fireworks that spell a joke)
// text, pos, height (studs), color, appear (frame), fade (frame), billboard (faces the camera, default true)
vfx.add("skyText", (p, seed) => {
  const text: string = p.text ?? "ｗｗｗ", H = p.height ?? 6, color = p.color ?? "#ffe07a";
  const S = 128, c = document.createElement("canvas"), ctx = c.getContext("2d")!;
  ctx.font = `bold ${S * 0.8}px sans-serif`;
  const w = Math.ceil(ctx.measureText(text).width + S * 0.4);
  c.width = w; c.height = S;
  const g2 = c.getContext("2d")!;
  g2.font = `bold ${S * 0.8}px sans-serif`; g2.textAlign = "center"; g2.textBaseline = "middle";
  g2.shadowColor = color; g2.shadowBlur = S * 0.18; g2.fillStyle = "#ffffff"; g2.fillText(text, w / 2, S / 2);
  // sparkle: scatter dots over the glyphs so it reads as made of sparks
  const img = g2.getImageData(0, 0, w, S), r = rng(seed);
  g2.fillStyle = color;
  for (let k = 0; k < w * 2; k++) { const x = Math.floor(r() * w), y = Math.floor(r() * S); if (img.data[(y * w + x) * 4 + 3] > 120) { g2.beginPath(); g2.arc(x, y, 2 + r() * 3, 0, 6.28); g2.fill(); } }
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  const mat = new THREE.MeshBasicMaterial({ map: tex, color: hdr(color, 1.6), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, side: THREE.DoubleSide });
  const m = new THREE.Mesh(new THREE.PlaneGeometry((H * w) / S, H), mat);
  m.position.set(...((p.pos ?? [0, 30, -60]) as V3));
  const appear = p.appear ?? 0, fade = p.fade ?? Infinity;
  return {
    object: m,
    update: (f, cam) => {
      if (p.billboard !== false) m.quaternion.copy(cam.quaternion);
      const a = Math.min(1, Math.max(0, (f - appear) / 8)), b = Number.isFinite(fade) ? Math.max(0, 1 - (f - fade) / 15) : 1;
      mat.opacity = a * Math.min(1, b) * (0.85 + 0.15 * hash01(Math.floor(f / 2), seed));
      m.visible = mat.opacity > 0.01;
      m.scale.setScalar(0.85 + 0.15 * a);
    },
  };
});

// ---------------------------------------------------------------- butterflies (voices made visible, video #7)
// Each butterfly is two hinged wing planes with a painted wing texture, flapping. Modes:
//   "drift": fluttering about inside `box` around `centre`;
//   "fly":   from `from` to `to` between frames f0 and f1 (a wobbly path), then drift around `to`;
//   "web":   stuck on the web plane (web centre `centre`, `radius`, `yaw`, `pitch` in degrees), twitching;
//   "burst": start stuck on the web, then from `t0` fly up and outward and scatter.
// colors: list (cycled), size: [min, max] wingspan in studs, count, glow (self-light, for night)
const WING_TEX = new Map<string, THREE.Texture>();
const wingTexture = () => {
  if (WING_TEX.has("w")) return WING_TEX.get("w")!;
  const S = 128, c = document.createElement("canvas"); c.width = c.height = S;
  const g = c.getContext("2d")!;
  // one wing: an upper and a lower lobe, white with soft darker veins and edge (tinted by the material colour)
  g.fillStyle = "#ffffff";
  g.beginPath(); g.ellipse(S * 0.5, S * 0.36, S * 0.44, S * 0.3, -0.35, 0, Math.PI * 2); g.fill();
  g.beginPath(); g.ellipse(S * 0.38, S * 0.72, S * 0.26, S * 0.22, 0.5, 0, Math.PI * 2); g.fill();
  g.strokeStyle = "rgba(0,0,0,0.28)"; g.lineWidth = 3;
  for (const [x, y] of [[0.9, 0.2], [0.85, 0.45], [0.6, 0.62], [0.5, 0.88]]) { g.beginPath(); g.moveTo(2, S / 2); g.lineTo(x * S, y * S); g.stroke(); }
  g.fillStyle = "rgba(255,255,255,0.9)"; g.beginPath(); g.arc(S * 0.72, S * 0.3, S * 0.07, 0, 6.28); g.fill();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; WING_TEX.set("w", t);
  return t;
};
const webPoint = (p: Record<string, any>, u: number, a: number, out: THREE.Vector3) => {
  const R = p.radius ?? 30, c: V3 = p.centre ?? [0, 28, -30];
  out.set(Math.cos(a) * R * u, Math.sin(a) * R * u, 0.15);
  out.applyEuler(new THREE.Euler((p.pitch ?? 0) * d2r, (p.yaw ?? 0) * d2r, 0, "YXZ"));
  return out.add(new THREE.Vector3(...c));
};
vfx.add("butterflies", (p, seed) => {
  const n = p.count ?? 40, cols: string[] = p.colors ?? ["#ffd84a", "#ff5a5a", "#ff8ac8", "#7ad8ff", "#9aff8a", "#b08aff"];
  const sz: [number, number] = p.size ?? [0.5, 1.0], mode: string = p.mode ?? "drift", glow = p.glow ?? 0.35, r = rng(seed);
  const tex = wingTexture(), mats = new Map<string, THREE.MeshStandardMaterial>();
  const matFor = (col: string) => {
    if (!mats.has(col)) mats.set(col, new THREE.MeshStandardMaterial({ map: tex, color: col, emissive: new THREE.Color(col), emissiveIntensity: glow, transparent: true, alphaTest: 0.3, side: THREE.DoubleSide, roughness: 0.6, depthWrite: true }));
    return mats.get(col)!;
  };
  const wingGeo = new THREE.PlaneGeometry(1, 1).translate(0.5, 0, 0);   // hinge at x = 0
  const bodyGeo = new THREE.BoxGeometry(0.08, 0.08, 0.6);
  const bodyMat = new THREE.MeshStandardMaterial({ color: "#2a2228", roughness: 0.6 });
  const g = new THREE.Group();
  const flock = Array.from({ length: n }, (_, i) => {
    const s = sz[0] + r() * (sz[1] - sz[0]), col = cols[i % cols.length];
    const b = new THREE.Group(); g.add(b);
    const body = new THREE.Mesh(bodyGeo, bodyMat); body.scale.setScalar(s); b.add(body);
    const L = new THREE.Mesh(wingGeo, matFor(col)), R = new THREE.Mesh(wingGeo, matFor(col));
    L.scale.set(s * 0.6, s * 0.7, 1); R.scale.set(-s * 0.6, s * 0.7, 1);   // mirrored right wing
    L.rotation.x = R.rotation.x = -Math.PI / 2;                            // lying flat, spread along x
    const hl = new THREE.Group(), hr = new THREE.Group(); hl.add(L); hr.add(R); b.add(hl, hr);
    return { b, hl, hr, s, ph: r() * 6.28, rate: 0.9 + r() * 0.5, home: new THREE.Vector3((r() - 0.5), (r() - 0.5), (r() - 0.5)), u: 0.15 + 0.85 * Math.sqrt(r()), a: r() * 6.28, dir: new THREE.Vector3(r() - 0.5, 0.6 + r(), r() - 0.5).normalize() };
  });
  const box: V3 = p.box ?? [10, 6, 10], centre: V3 = p.centre ?? [0, 6, -8];
  const from: V3 = p.from ?? [0, 4, 0], to: V3 = p.to ?? [0, 20, -20], f0 = p.f0 ?? 0, f1 = p.f1 ?? 30, t0 = p.t0 ?? 0;
  const v = new THREE.Vector3(), prev = new THREE.Vector3(), w2 = new THREE.Vector3();
  const place = (q: (typeof flock)[number], f: number, out: THREE.Vector3) => {
    const t = f / 30;
    const wob = (k: number) => Math.sin(t * (1.3 + q.rate) + q.ph * k) * 0.6;
    if (mode === "web" || (mode === "burst" && f < t0)) return webPoint(p, q.u, q.a, out).add(w2.set(0, Math.sin(t * 9 + q.ph) * 0.05, 0));
    if (mode === "burst") {
      webPoint(p, q.u, q.a, out);
      const age = (f - t0) / 30, sp = 6 + q.rate * 5;
      return out.addScaledVector(q.dir, age * sp).add(w2.set(wob(1) * age, wob(2) * age * 0.5, wob(3) * age));
    }
    if (mode === "fly") {
      const u = Math.min(1, Math.max(0, (f - f0) / Math.max(1, f1 - f0))), e = u * u * (3 - 2 * u);
      out.set(from[0] + (to[0] - from[0]) * e, from[1] + (to[1] - from[1]) * e + Math.sin(u * Math.PI) * 2, from[2] + (to[2] - from[2]) * e);
      return out.add(w2.copy(q.home).multiplyScalar(n > 1 ? 2.5 : 0)).add(w2.set(wob(1) * 0.4, wob(2) * 0.4, wob(3) * 0.4));
    }
    return out.set(centre[0] + q.home.x * box[0] + wob(1) * 1.2, centre[1] + q.home.y * box[1] + wob(2) * 0.8, centre[2] + q.home.z * box[2] + wob(3) * 1.2);
  };
  return {
    object: g,
    update: (f) => {
      for (const q of flock) {
        place(q, f, v); place(q, f - 1, prev);
        q.b.position.copy(v);
        const stuck = mode === "web" || (mode === "burst" && f < t0);
        if (stuck) q.b.lookAt(webPoint(p, 0, 0, w2).add(new THREE.Vector3(0, 0, 0)));
        else if (v.distanceToSquared(prev) > 1e-6) q.b.lookAt(prev.lerp(v, 2));
        const flap = stuck ? 0.25 + 0.25 * Math.max(0, Math.sin(f * 0.9 + q.ph)) : 1.05 * Math.sin((f / 30) * (16 + q.rate * 6) + q.ph);
        q.hl.rotation.z = flap; q.hr.rotation.z = -flap;
      }
    },
  };
});

// ---------------------------------------------------------------- web (a silver orb web across the sky)
// centre, radius (30), yaw, pitch (deg; pitch -80 = lying nearly flat overhead), spokes (18), rings (14),
// appear (frame the web starts spinning out from the centre, 36 frames), sag (studs the middle hangs), undo (frame it comes apart)
vfx.add("web", (p, seed) => {
  const R = p.radius ?? 30, spokes = p.spokes ?? 18, rings = p.rings ?? 14, thick = p.thick ?? 0.07 * (R / 30);
  const g = new THREE.Group(), inner = new THREE.Group(); g.add(inner);
  const mat = new THREE.MeshStandardMaterial({ color: "#e8eef6", emissive: new THREE.Color("#c8dcff"), emissiveIntensity: p.glow ?? 0.7, roughness: 0.3, metalness: 0.4, transparent: true });
  const r = rng(seed);
  const spokeMeshes = Array.from({ length: spokes }, (_, k) => {
    const a = (k / spokes) * Math.PI * 2 + (r() - 0.5) * 0.08;
    const m = new THREE.Mesh(new THREE.CylinderGeometry(thick, thick, R, 4).translate(0, R / 2, 0), mat);
    m.rotation.z = a - Math.PI / 2; inner.add(m); return m;
  });
  const ringMeshes = Array.from({ length: rings }, (_, k) => {
    const rr = R * (0.08 + 0.92 * (k + 1) / rings);
    const m = new THREE.Mesh(new THREE.TorusGeometry(rr, thick * 0.8, 3, spokes * 2), mat);
    inner.add(m); return { m, rr };
  });
  g.position.set(...((p.centre ?? [0, 28, -30]) as V3));
  g.rotation.set((p.pitch ?? 0) * d2r, (p.yaw ?? 0) * d2r, 0, "YXZ");
  const appear = p.appear ?? -1000, undo = p.undo ?? Infinity, sag = p.sag ?? 0;
  return {
    object: g,
    update: (f) => {
      const grow = Math.min(1, Math.max(0, (f - appear) / 36));
      const un = Number.isFinite(undo) ? Math.min(1, Math.max(0, (f - undo) / 24)) : 0;
      spokeMeshes.forEach((m) => { m.scale.y = Math.max(0.001, Math.min(1, grow * 1.6)) * (1 + un * 0.6); });
      ringMeshes.forEach(({ m, rr }, k) => { m.visible = grow * rings > k; m.scale.setScalar(1 + un * 0.8); m.position.z = -sag * (1 - (rr / R) ** 2); });
      mat.opacity = 1 - un; g.visible = un < 0.99;
    },
  };
});

// ---------------------------------------------------------------- spider (the Thread Princess)
// A house-sized white spider in the toy style: box body, round abdomen with a silver pattern, eight jointed legs that
// step, long black hair down her back and a white mask with a painted face on the front. pos, yaw, size (1 = 6 studs
// tall), appear (frame she rises out of the dark), eyes (frame the mask's eyes glow red), walk (leg cycle speed, 0 = still)
const MASK_TEX = new Map<string, THREE.Texture>();
const maskTexture = () => {
  if (MASK_TEX.has("m")) return MASK_TEX.get("m")!;
  const S = 256, c = document.createElement("canvas"); c.width = c.height = S;
  const g = c.getContext("2d")!;
  g.fillStyle = "#faf8f4"; g.beginPath(); g.ellipse(S / 2, S / 2, S * 0.42, S * 0.48, 0, 0, Math.PI * 2); g.fill();
  g.fillStyle = "#1a1418";
  for (const sx of [-1, 1]) {   // long narrow eyes with a lash line, small brows high on the forehead
    g.beginPath(); g.ellipse(S / 2 + sx * S * 0.16, S * 0.44, S * 0.09, S * 0.03, sx * 0.15, 0, Math.PI * 2); g.fill();
    g.fillRect(S / 2 + sx * S * 0.16 - S * 0.04, S * 0.25, S * 0.08, S * 0.025);
  }
  g.fillStyle = "#c81e3a"; g.beginPath(); g.ellipse(S / 2, S * 0.7, S * 0.06, S * 0.035, 0, 0, Math.PI * 2); g.fill();   // small red lips
  g.fillStyle = "rgba(230,120,140,0.35)"; for (const sx of [-1, 1]) { g.beginPath(); g.arc(S / 2 + sx * S * 0.22, S * 0.58, S * 0.06, 0, 6.28); g.fill(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; MASK_TEX.set("m", t);
  return t;
};
vfx.add("spider", (p, seed) => {
  const size = p.size ?? 1, root = new THREE.Group(), body = new THREE.Group(); root.add(body);
  const white = new THREE.MeshStandardMaterial({ color: "#f4f2ee", roughness: 0.7, emissive: new THREE.Color("#c8d4ff"), emissiveIntensity: p.spirit ?? 0.12 });
  const silver = new THREE.MeshStandardMaterial({ color: "#c8d0dc", roughness: 0.3, metalness: 0.6 });
  const dark = new THREE.MeshStandardMaterial({ color: "#2a2430", roughness: 0.8 });
  const hairM = new THREE.MeshStandardMaterial({ color: "#14101a", roughness: 0.6 });
  const B = (w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number, par: THREE.Object3D = body) => {
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = true; b.receiveShadow = true; par.add(b); return b;
  };
  // cephalothorax at the front, abdomen behind, both above the leg tips (feet at y 0)
  B(2.4, 1.6, 2.4, white, 0, 3.0, 0.8);
  const abd = new THREE.Mesh(new THREE.SphereGeometry(1.9, 12, 8), white); abd.scale.set(1, 0.85, 1.2); abd.position.set(0, 3.4, -2.2); abd.castShadow = true; body.add(abd);
  for (let k = 0; k < 4; k++) B(0.5, 0.1, 0.5, silver, 0, 4.98 - k * 0.04, -1.4 - k * 0.7).rotation.y = Math.PI / 4;   // silver diamonds down the back
  // the mask on the front, framed by long black hair falling over the back
  const mask = new THREE.Mesh(new THREE.CircleGeometry(1.0, 24), new THREE.MeshStandardMaterial({ map: maskTexture(), roughness: 0.5, transparent: true }));
  mask.scale.set(0.9, 1.05, 1); mask.position.set(0, 3.6, 2.02); body.add(mask);
  B(2.2, 0.5, 1.4, hairM, 0, 4.25, 1.1);
  for (let k = 0; k < 7; k++) B(0.32, 2.6 - (k % 3) * 0.4, 0.3, hairM, -0.95 + k * 0.32, 3.1, -0.4 - (k % 2) * 0.2);
  const eyeGlow = new THREE.PointLight("#ff4a6a", 0, 8, 2); eyeGlow.position.set(0, 3.6, 5.5); body.add(eyeGlow);
  // legs: four each side, an upper segment up and out, a lower one down to the ground
  const legs = Array.from({ length: 8 }, (_, k) => {
    const side = k < 4 ? 1 : -1, j = k % 4, z = 1.6 - j * 1.1;
    const hip = new THREE.Group(); hip.position.set(side * 1.1, 3.0, z); body.add(hip);
    hip.rotation.y = side * (0.5 - j * 0.33) * -1 + (side < 0 ? Math.PI : 0);
    const upper = new THREE.Group(); hip.add(upper); upper.rotation.z = 0.75;
    B(3.2, 0.32, 0.32, white, 1.6, 0, 0, upper);
    const knee = new THREE.Group(); knee.position.set(3.2, 0, 0); upper.add(knee); knee.rotation.z = -2.1;
    B(0.42, 0.42, 0.42, dark, 0, 0, 0, knee);
    B(3.8, 0.26, 0.26, white, 1.9, 0, 0, knee);
    return { upper, knee, ph: (j % 2 ? Math.PI : 0) + (side > 0 ? 0 : Math.PI / 2) };
  });
  root.position.set(...((p.pos ?? [0, 0, -20]) as V3)); root.rotation.y = (p.yaw ?? 0) * d2r;
  const appear: number | null = p.appear ?? null, eyes: number | null = p.eyes ?? null, walk = p.walk ?? 0;
  return {
    object: root,
    update: (f) => {
      const a = appear === null ? 1 : Math.min(1, Math.max(0, (f - appear) / 20));
      body.scale.setScalar(size * Math.max(0.0001, a)); body.visible = a > 0.001;
      body.position.y = (appear === null ? 0 : (1 - a) * -6 * size) + Math.sin(f * 0.05) * 0.06 * size;
      const t = f / 30;
      for (const L of legs) { const s = walk ? Math.sin(t * 6 * walk + L.ph) : Math.sin(t * 0.8 + L.ph) * 0.15; L.upper.rotation.z = 0.75 + s * 0.18; L.knee.rotation.z = -2.1 - Math.max(0, s) * 0.25; }
      eyeGlow.intensity = eyes !== null && f >= eyes ? Math.min(1, (f - eyes) / 8) * 3 : 0;
    },
  };
});
