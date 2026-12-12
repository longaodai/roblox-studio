// Hair and hats: separate faceted low-poly meshes sitting on the head (head: radius 0.6, height 1.2, origin at the chin).
import * as THREE from "three";

export type HairStyle = "sidePart" | "bob" | "long" | "ponytail" | "tufts" | "bun" | "curly" | "spikyTop" | "bald" | "beanie" | "rainHat"
  | "messy" | "quiff" | "twinTails" | "afro" | "buzz" | "cap" | "animeSwept" | "fluffy" | "spikyUp" | "spikyDown" | "chunky" | "messySpiky" | "feathered" | "sweptBack" | "sideSwept" | "curtain" | "molded" | "pigtails" | "longSoft" | "bunUp";

const cap = (r: number, h: number, seg = 9) => {
  // faceted dome covering the top of the head
  const g = new THREE.SphereGeometry(r, seg, 4, 0, Math.PI * 2, 0, Math.PI / 2);
  g.scale(1, h / r, 1);
  return g;
};
const add = (grp: THREE.Group, geo: THREE.BufferGeometry, mat: THREE.Material, p: [number, number, number], rot: [number, number, number] = [0, 0, 0], s: [number, number, number] = [1, 1, 1]) => {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(...p); m.rotation.set(...rot); m.scale.set(...s);
  m.castShadow = true;
  grp.add(m);
  return m;
};

export const buildHair = (style: HairStyle, color: string, accent?: string, capped = false) => {
  const grp = new THREE.Group();
  if (style === "bald") return grp;
  const mat = new THREE.MeshStandardMaterial({ color, roughness: 0.75, flatShading: true });
  const R = 0.66;
  const spike = new THREE.ConeGeometry(0.16, 0.42, 4);
  const box = new THREE.BoxGeometry(1, 1, 1);
  switch (style) {
    case "sidePart": { // H01: smooth swept cap sitting low on the forehead, lower on one side, short pointed sideburns
      const smooth = new THREE.MeshStandardMaterial({ color, roughness: 0.75 });
      // hairline: high over the forehead (tilted back), lower at the back; tilted sideways so one side sits lower
      const dome = new THREE.SphereGeometry(0.71, 16, 8, 0, Math.PI * 2, 0, Math.PI * 0.5);
      add(grp, dome, smooth, [0, 0.8, -0.05], [-0.3, 0, -0.14], [1, 0.86, 1.03]);
      add(grp, new THREE.SphereGeometry(0.3, 10, 6), smooth, [0.22, 1.0, 0.34], [0, 0, -0.3], [1.25, 0.5, 1]); // the swept fringe bulge
      for (const sx of [-1, 1]) add(grp, spike, smooth, [sx * 0.59, 0.72, 0.1], [Math.PI, 0, 0], [0.3, 0.6, 0.8]);
      break;
    }
    case "bob": // H02: shoulder-length straight bob with a straight fringe
      add(grp, cap(R, 0.4), mat, [0, 0.9, 0]);
      add(grp, box, mat, [0, 0.42, -0.34], [0, 0, 0], [1.34, 1.05, 0.66]);
      for (const sx of [-1, 1]) add(grp, box, mat, [sx * 0.6, 0.45, 0], [0, 0, 0], [0.16, 1.0, 0.9]);
      add(grp, box, mat, [0, 0.98, 0.52], [0, 0, 0], [1.1, 0.2, 0.16]);
      break;
    case "long": // H03: long layered hair, one thick lock in front of the shoulder
      add(grp, cap(R + 0.04, 0.48), mat, [0, 0.9, 0]);
      add(grp, box, mat, [0, 0.1, -0.4], [0.08, 0, 0], [1.4, 1.9, 0.6]);
      add(grp, box, mat, [0.62, 0.0, 0.2], [0, 0, 0.08], [0.34, 1.8, 0.4]);
      add(grp, box, mat, [-0.62, 0.45, 0.05], [0, 0, 0], [0.18, 1.0, 0.8]);
      add(grp, spike, mat, [0.2, 0.98, 0.5], [1.75, 0, 0.9], [1.1, 1.1, 0.6]);
      break;
    case "ponytail": // H04
      add(grp, cap(R + 0.02, 0.46), mat, [0, 0.9, 0]);
      add(grp, box, mat, [0, 0.65, -0.3], [0, 0, 0], [1.3, 0.6, 0.7]);
      add(grp, box, mat, [0.5, -0.1, -0.2], [0, 0, 0.12], [0.36, 1.7, 0.36]);
      break;
    case "tufts": // H05
      add(grp, cap(R, 0.36), mat, [0, 0.92, 0]);
      for (let i = 0; i < 6; i++) add(grp, spike, mat, [Math.cos(i * 1.05) * 0.36, 1.2, Math.sin(i * 1.05) * 0.36], [Math.sin(i) * 0.5, 0, Math.cos(i * 2) * 0.5], [0.8, 0.7, 0.8]);
      break;
    case "bun": // H06
      add(grp, cap(R, 0.4), mat, [0, 0.9, 0]);
      add(grp, new THREE.IcosahedronGeometry(0.26, 0), mat, [0, 1.42, -0.1]);
      break;
    case "curly": // H07
      for (let i = 0; i < 9; i++) add(grp, new THREE.IcosahedronGeometry(0.3, 0), mat, [Math.cos(i * 0.7) * 0.42 * (i < 8 ? 1 : 0), 0.95 + (i % 3) * 0.13, Math.sin(i * 0.7) * 0.42 * (i < 8 ? 1 : 0) - 0.05]);
      break;
    case "spikyTop": // H08
      add(grp, cap(R, 0.3), mat, [0, 0.92, 0]);
      for (let i = 0; i < 7; i++) add(grp, spike, mat, [Math.cos(i * 0.9) * 0.3, 1.32, Math.sin(i * 0.9) * 0.3], [0, i, 0], [0.9, 1.3, 0.9]);
      break;
    case "rainHat": // a domed hat with a wide brim, lower at the back
      mat.flatShading = false;
      add(grp, cap(R + 0.04, 0.6, 20), mat, [0, 0.8, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.42, R + 0.5, 0.09, 24), mat, [0, 0.82, -0.06], [-0.12, 0, 0]);
      break;
    case "beanie": // H11
      mat.flatShading = false;
      add(grp, cap(R + 0.03, 0.62, 20), mat, [0, 0.78, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.06, R + 0.06, 0.2, 20), mat, [0, 0.82, 0]);
      break;
    case "messy": { // a full cap of hair with chunky locks falling over the forehead and sticking out at the sides
      const soft = new THREE.MeshStandardMaterial({ color, roughness: 0.75, flatShading: true });
      add(grp, new THREE.SphereGeometry(0.69, 12, 6, 0, Math.PI * 2, 0, Math.PI * 0.52), soft, [0, 0.82, -0.04], [-0.18, 0, 0], [1, 0.82, 1.02]);
      const lock = new THREE.ConeGeometry(0.17, 0.5, 4);
      for (const [x, rz, s] of [[-0.36, 2.7, 1], [-0.12, 3.0, 1.15], [0.12, 3.25, 1.05], [0.35, 3.5, 0.95]] as const)
        add(grp, lock, soft, [x, 1.0, 0.5], [0.55, 0, rz], [s, s, 0.7]);
      for (const sx of [-1, 1]) add(grp, lock, soft, [sx * 0.62, 0.68, 0.12], [0, 0, Math.PI + sx * 0.3], [0.75, 0.8, 0.75]);   // sideburn locks hang down
      add(grp, lock, soft, [0.1, 1.38, -0.15], [-0.4, 0, -0.5], [0.8, 0.9, 0.8]);   // a tuft on top
      break;
    }
    case "quiff": { // short sides, a tall swept-up front
      const soft = new THREE.MeshStandardMaterial({ color, roughness: 0.7 });
      add(grp, cap(R, 0.36, 16), soft, [0, 0.9, -0.02]);
      add(grp, new THREE.SphereGeometry(0.36, 12, 8), soft, [0.05, 1.22, 0.28], [0.5, 0, -0.15], [1.35, 0.75, 1]);
      add(grp, new THREE.SphereGeometry(0.22, 10, 6), soft, [-0.18, 1.28, 0.2], [0, 0, 0.3], [1.2, 0.8, 1]);
      break;
    }
    case "twinTails": { // a fringe and two bunches at the sides tied with ribbons (accent)
      const soft = new THREE.MeshStandardMaterial({ color, roughness: 0.75, flatShading: true });
      add(grp, cap(R + 0.02, 0.44, 12), soft, [0, 0.88, 0]);
      add(grp, box, soft, [0, 1.0, 0.52], [0.2, 0, 0], [1.08, 0.22, 0.16]);
      const tie = new THREE.MeshStandardMaterial({ color: accent ?? "#e84a6a", roughness: 0.6 });
      for (const sx of [-1, 1]) {
        add(grp, new THREE.SphereGeometry(0.12, 8, 6), tie, [sx * 0.66, 0.98, -0.1]);
        add(grp, new THREE.ConeGeometry(0.22, 1.0, 6), soft, [sx * 0.84, 0.48, -0.12], [0, 0, Math.PI + sx * 0.3]);   // the bunches hang down
      }
      break;
    }
    case "animeSwept": { // anime schoolboy: smooth crown, a solid fringe with a cut zig-zag edge swept to one side, cheek-length sides, a spiky nape
      const soft = new THREE.MeshStandardMaterial({ color, roughness: 0.4, metalness: 0.04, side: THREE.DoubleSide });
      const deep = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.72), roughness: 0.5, side: THREE.BackSide });
      // crown: a smooth dome sitting low on the forehead
      add(grp, new THREE.SphereGeometry(0.69, 32, 14, 0, Math.PI * 2, 0, Math.PI * 0.56), soft, [0, 0.8, -0.03], [-0.1, 0, 0], [1.02, 0.84, 1.05]);
      /**
       * a curtain of hair hanging round the head from angle a0 to a1 (radians, 0 = front, +PI/2 = the character's left, +X)
       * with a zig-zag lower edge: `tips` locks, each tip at yTip(t) and each notch at yNotch(t), t = 0..1 along the curtain;
       * `sweep` leans every tip sideways (radians), `flare` = how far the edge stands off the head
       */
      const curtain = (a0: number, a1: number, yTop: number, tips: number, yTip: (t: number) => number, yNotch: (t: number) => number, sweep = 0, rTop = 0.73, rBot = 0.66) => {
        const pos: number[] = [], idx: number[] = [];
        // every lock starts at the crown and follows the round of the skull before it falls free to its own end
        void yTop;
        const SKULL: [number, number][] = [[0.12, 1.56], [0.4, 1.5], [0.58, 1.38], [rTop - 0.02, 1.2], [rTop, 1.02]];
        const cols = tips * 2 + 1, rows = SKULL.length;
        for (let c = 0; c < cols; c++) {
          const t = c / (cols - 1), isTip = c % 2 === 1;
          const yb = isTip ? yTip(t) : yNotch(t);
          const prof: [number, number][] = [...SKULL.filter(([, y]) => y > yb + 0.04), [rBot + (isTip ? 0.015 : 0), yb]];
          while (prof.length < rows + 1) prof.splice(prof.length - 1, 0, [(prof[prof.length - 2][0] + prof[prof.length - 1][0]) / 2, (prof[prof.length - 2][1] + prof[prof.length - 1][1]) / 2]);
          for (let r = 0; r <= rows; r++) {
            const k = r / rows, ease = k * k;                        // the lock curves sideways more toward its end
            const a = a0 + (a1 - a0) * t + sweep * ease * (isTip ? 1 : 0.6);
            const [rr, y] = prof[r];
            pos.push(Math.sin(a) * rr, y, Math.cos(a) * rr);
          }
        }
        for (let c = 0; c < cols - 1; c++) for (let r = 0; r < rows; r++) {
          const i = c * (rows + 1) + r, j = (c + 1) * (rows + 1) + r;
          idx.push(i, j, i + 1, j, j + 1, i + 1);
        }
        const geo = new THREE.BufferGeometry();
        geo.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); geo.setIndex(idx); geo.computeVertexNormals();
        const m = new THREE.Mesh(geo, soft); m.castShadow = true; grp.add(m);
        const back = new THREE.Mesh(geo, deep); back.scale.setScalar(0.985); grp.add(back);   // a darker inside, so the fringe has thickness
      };
      const D = Math.PI / 180;
      // fringe over the forehead: long locks, the longest falling between the eyes, swept toward +X
      curtain(-84 * D, 74 * D, 1.24, 5,
        (t) => [0.74, 0.7, 0.62, 0.72, 0.84][Math.min(4, Math.floor(t * 5))],
        (t) => 1.02 - 0.04 * Math.sin(t * Math.PI), 10 * D, 0.73, 0.645);
      // sides: down to the cheeks, framing the face
      for (const s of [-1, 1]) curtain(s * 70 * D, s * 128 * D, 1.2, 3, (t) => 0.38 + 0.14 * t, () => 0.72, s * 4 * D, 0.73, 0.69);
      // back: a spiky nape
      curtain(128 * D, 232 * D, 1.2, 5, (t) => 0.28 + 0.14 * Math.abs(t - 0.5), () => 0.62, 0, 0.74, 0.8);
      // two swept-back strands on the crown and one standing strand (the anime "ahoge")
      const strand = (base: [number, number, number], ctrl: [number, number, number], tip: [number, number, number], r0: number) => {
        const curve = new THREE.QuadraticBezierCurve3(new THREE.Vector3(...base), new THREE.Vector3(...ctrl), new THREE.Vector3(...tip));
        const geo = new THREE.TubeGeometry(curve, 16, r0, 8, false);
        const p = geo.getAttribute("position"), n = 9 * 17;                // taper: shrink each ring toward the tip
        for (let i = 0; i < p.count; i++) {
          const ring = Math.floor(i / 9), k = 1 - ring / 16, c = curve.getPoint(ring / 16);
          p.setXYZ(i, c.x + (p.getX(i) - c.x) * k, c.y + (p.getY(i) - c.y) * k, c.z + (p.getZ(i) - c.z) * k);
        }
        void n; geo.computeVertexNormals();
        const m = new THREE.Mesh(geo, soft); m.castShadow = true; grp.add(m);
      };
      strand([-0.18, 1.32, 0.1], [-0.36, 1.52, -0.25], [-0.5, 1.3, -0.72], 0.12);
      strand([0.24, 1.32, 0.05], [0.4, 1.5, -0.3], [0.56, 1.26, -0.7], 0.12);
      strand([0.05, 1.34, 0.12], [0.14, 1.72, 0.2], [0.3, 1.66, 0.36], 0.06);
      break;
    }
    case "fluffy": case "spikyUp": case "spikyDown": case "chunky": case "messySpiky": case "feathered": case "sweptBack": case "sideSwept": case "curtain": case "molded": case "pigtails": case "longSoft": case "bunUp": { // a fluffy layered cut: dozens of thin curved locks, a centre parting, tips flicking outward, one strand standing up
      const soft = new THREE.MeshStandardMaterial({ color, roughness: 0.45, metalness: 0.03 });
      const deep = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.8), roughness: 0.55 });
      const C = new THREE.Vector3(0, 0.74, -0.02), R = 0.66;
      // the scalp under the locks, a shade darker so the gaps read as depth
      // (only for "fluffy": the other styles in this block build their own base, and this one would show under their hairline)
      if (style === "fluffy" || style === "spikyUp") add(grp, new THREE.SphereGeometry(0.66, 28, 14, 0, Math.PI * 2, 0, Math.PI * 0.55), deep, [0, 0.86, -0.06], [-0.32, 0, 0], [1.03, 0.82, 1.05]);
      let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
      const D = Math.PI / 180, SEG = 18, RAD = 8;
      /** one lock: root on the scalp at (theta from the top, phi round the head, 0 = front), falling to height yEnd at phi + sweep,
       *  standing `out` off the head, with the tip flicked outward by `flick`; w = root width */
      const lock = (theta: number, phi: number, yEnd: number, sweep: number, w: number, out = 0.08, flick = 0.1, up = 0) => {
        const dir = (a: number, y: number, r: number) => new THREE.Vector3(Math.sin(a) * r, y, Math.cos(a) * r);
        const p0 = new THREE.Vector3(Math.sin(theta) * Math.sin(phi), Math.cos(theta), Math.sin(theta) * Math.cos(phi)).multiplyScalar(R).add(C);
        const n = p0.clone().sub(C).normalize();
        const p1 = p0.clone().add(n.clone().multiplyScalar(0.12)).add(new THREE.Vector3(0, 0.05 + up, 0));
        const midY = Math.max(yEnd + 0.15, Math.min(p0.y - 0.1, 1.05));
        const p2 = dir(phi + sweep * 0.6, midY, 0.66 + out);
        const p3 = dir(phi + sweep, yEnd + flick * 0.35, 0.66 + out + flick * 0.6);
        tube(new THREE.CubicBezierCurve3(p0, p1, p2, p3), w);
      };
      /** a tapered ribbon along a curve, flattened against the head */
      const tube = (curve: THREE.Curve<THREE.Vector3>, w: number, flat = 0.55, sharp = 0.85, mat: THREE.Material = soft) => {
        const geo = new THREE.TubeGeometry(curve, SEG, w, RAD, false);
        const p = geo.getAttribute("position");
        for (let i = 0; i < p.count; i++) {
          const ring = Math.floor(i / (RAD + 1)), k = ring / SEG, c = curve.getPoint(k);
          const taper = Math.pow(1 - k, sharp) * (0.75 + 0.25 * Math.sin(k * Math.PI));
          const off = new THREE.Vector3(p.getX(i) - c.x, p.getY(i) - c.y, p.getZ(i) - c.z);
          const radial = c.clone().sub(C).setY(0).normalize(), along = off.dot(radial);
          off.sub(radial.multiplyScalar(along * flat));             // flatten the lock against the head: a ribbon, not a rope
          p.setXYZ(i, c.x + off.x * taper, c.y + off.y * taper, c.z + off.z * taper);
        }
        geo.computeVertexNormals();
        const m = new THREE.Mesh(geo, mat); m.castShadow = true; grp.add(m);
      };
      if (style === "feathered" || style === "sweptBack" || style === "sideSwept" || style === "curtain" || style === "molded" || style === "pigtails" || style === "longSoft" || style === "bunUp") {
        // a rounded, textured cut made of flat petal-shaped clumps lying over each other like feathers; each clump hugs the head
        // and its tip curls out and up; grey in the creases, silver on the tips
        const vmat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, metalness: 0.02, side: THREE.DoubleSide });
        const base = new THREE.Color(color), lum = (base.r + base.g + base.b) / 3;   // pale hair gets silvery tips; coloured hair keeps its colour
        const tipCol = base.clone().lerp(new THREE.Color("#ffffff"), 0.06 + 0.26 * lum * lum), rootCol = base.clone().multiplyScalar(0.42 + 0.12 * (1 - lum));
        const CEN = new THREE.Vector3(0, 0.78, -0.03), RH = 0.63;
        const S2 = 12, RD = 8;
        /** a petal from `root`: runs along `dir` hugging the head, then its tip lifts along the head normal by `curl` */
        const petal = (root: THREE.Vector3, dir: THREE.Vector3, len: number, w: number, curl: number, twist: number) => {
          const n = root.clone().sub(CEN).normalize();
          const side = dir.clone().cross(n).normalize();
          const p1 = root.clone().add(dir.clone().multiplyScalar(len * 0.33)).add(n.clone().multiplyScalar(0.05));
          const p2 = root.clone().add(dir.clone().multiplyScalar(len * 0.7)).add(n.clone().multiplyScalar(0.06 + curl * 0.3)).add(side.clone().multiplyScalar(twist * 0.4));
          const p3 = root.clone().add(dir.clone().multiplyScalar(len)).add(n.clone().multiplyScalar(curl)).add(new THREE.Vector3(0, curl * 0.5, 0)).add(side.clone().multiplyScalar(twist));
          const curve = new THREE.CubicBezierCurve3(root, p1, p2, p3);
          const geo = new THREE.TubeGeometry(curve, S2, w, RD, false);
          const p = geo.getAttribute("position"), cols = new Float32Array(p.count * 3);
          for (let i = 0; i < p.count; i++) {
            const k = Math.floor(i / (RD + 1)) / S2, c = curve.getPoint(k);
            const nn = c.clone().sub(CEN).normalize();
            const off = new THREE.Vector3(p.getX(i) - c.x, p.getY(i) - c.y, p.getZ(i) - c.z);
            off.sub(nn.multiplyScalar(off.dot(nn) * 0.8));                // squash against the head: a flat petal
            const shape = Math.sin(Math.min(1, k * 1.6 + 0.15) * Math.PI * 0.5) * Math.pow(1 - k, 0.75);   // widest a third of the way, pointed tip
            p.setXYZ(i, c.x + off.x * shape * 1.4, c.y + off.y * shape * 1.4, c.z + off.z * shape * 1.4);
            const col = rootCol.clone().lerp(tipCol, Math.min(1, 0.15 + k * 1.2));
            cols[i * 3] = col.r; cols[i * 3 + 1] = col.g; cols[i * 3 + 2] = col.b;
          }
          geo.setAttribute("color", new THREE.BufferAttribute(cols, 3));
          geo.computeVertexNormals();
          grp.add(new THREE.Mesh(geo, vmat));
        };
        // the base: a soft grey dome, so any gap reads as shadow
        add(grp, new THREE.SphereGeometry(0.64, 28, 14, 0, Math.PI * 2, 0, Math.PI * (style === "sweptBack" ? 0.235 : 0.4)), new THREE.MeshStandardMaterial({ color: rootCol, roughness: 0.7 }), [0, 0.8, -0.04], [style === "sweptBack" ? 0 : -0.2, 0, 0], [1.0, 0.95, 1.0]);   // its edge sits under the hairline row
        const on = (theta: number, phi: number, r = RH) => new THREE.Vector3(Math.sin(theta) * Math.sin(phi), Math.cos(theta), Math.sin(theta) * Math.cos(phi)).multiplyScalar(r).add(CEN);
        // "down the head" from a point: the direction away from the crown along the surface
        const downhill = (theta: number, phi: number) => new THREE.Vector3(Math.cos(theta) * Math.sin(phi), -Math.sin(theta), Math.cos(theta) * Math.cos(phi)).normalize();
        // rings of petals from the outer edge inward; each inner ring sits a little further out so it lies over the next one
        // no tiers: petals scattered evenly but irregularly (a Fibonacci spiral with jitter), drawn from the edge up to the crown
        // so the higher ones lie over the lower ones; each flows away from a whorl at the back of the crown, with a random swirl
        const N = 130, golden = Math.PI * (3 - Math.sqrt(5)), pts: [number, number][] = [];
        for (let i = 0; i < N; i++) {
          const v = (i + 0.5) / N, theta = Math.acos(1 - v * 0.62) + (rnd() - 0.5) * 0.08, phi = i * golden + (rnd() - 0.5) * 0.3;
          pts.push([theta, phi]);
        }
        pts.sort((a, b) => b[0] - a[0]);
        if (style === "bunUp") {
          // hair brushed up and back from the face into a round bun high at the back, held with two hairpins (accent)
          const bunC = new THREE.Vector3(0, 1.46, -0.32), BR = 0.28;   // high enough to show above the crown from the front
          const toward = (root: THREE.Vector3) => {                         // along the head toward the bun
            const n = root.clone().sub(CEN).normalize(), d = bunC.clone().sub(root);
            return d.sub(n.multiplyScalar(d.dot(n))).normalize();
          };
          // hairline all round, including the front: short locks combed up toward the bun
          for (let i = 0; i < 40; i++) {
            const phi = (i / 40) * Math.PI * 2, front = Math.cos(phi);
            const theta = (front > 0.5 ? 44 : 54) * D + (rnd() - 0.5) * 0.04;
            const root = on(theta, phi, RH + 0.02);
            petal(root, toward(root), 0.3 + rnd() * 0.05, 0.16 + rnd() * 0.03, 0.02, 0);
          }
          pts.forEach(([theta, phi], idx) => {
            const root = on(theta, phi, RH + 0.03 + 0.04 * (idx / N));
            if (root.distanceTo(bunC) < BR + 0.08) return;               // the bun covers this part
            petal(root, toward(root), (0.48 + rnd() * 0.1) * 0.67, (0.24 + rnd() * 0.05) * 0.67, 0.02, 0);
          });
          // the bun: a ball wrapped in petals coiling round it
          add(grp, new THREE.SphereGeometry(BR * 0.92, 20, 14), new THREE.MeshStandardMaterial({ color: rootCol, roughness: 0.6 }), [bunC.x, bunC.y, bunC.z]);
          const golden = Math.PI * (3 - Math.sqrt(5));
          for (let i = 0; i < 34; i++) {
            const v = 1 - (i + 0.5) / 34 * 2, r = Math.sqrt(1 - v * v), a = i * golden;
            const nrm = new THREE.Vector3(Math.cos(a) * r, v, Math.sin(a) * r);
            const root = bunC.clone().add(nrm.clone().multiplyScalar(BR));
            const tan = new THREE.Vector3(0, 1, 0).cross(nrm).normalize();   // coil round the bun's vertical axis
            const dir = tan.lengthSq() < 1e-3 ? new THREE.Vector3(1, 0, 0) : tan.add(nrm.clone().multiplyScalar(-0.15)).normalize();
            const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(root, root.clone().add(dir.clone().multiplyScalar(0.12)).add(nrm.clone().multiplyScalar(0.03)),
              root.clone().add(dir.clone().multiplyScalar(0.24)).sub(nrm.clone().multiplyScalar(0.02))), 8, 0.06, 6, false), new THREE.MeshStandardMaterial({ color: base.clone().lerp(tipCol, 0.3 + 0.4 * rnd()), roughness: 0.45 }));
            grp.add(m);
          }
          // two hairpins crossing through the bun
          const pin = new THREE.MeshStandardMaterial({ color: accent ?? "#c8962e", roughness: 0.35, metalness: 0.4 });
          for (const s of [-1, 1]) {
            add(grp, new THREE.CylinderGeometry(0.018, 0.018, 0.75, 8), pin, [bunC.x, bunC.y + 0.02, bunC.z + 0.02], [0.3, 0, s * 1.15]);
            add(grp, new THREE.SphereGeometry(0.045, 10, 8), pin, [bunC.x + s * 0.34, bunC.y + 0.17 * 1, bunC.z + 0.12]);
          }
          grp.traverse((o) => { o.castShadow = false; });
          break;
        }
        if (style === "longSoft") {
          // long, soft hair for a grown woman: a side parting, a side-swept fringe, locks framing the face down to the shoulders,
          // and a long fall down the back past the shoulder blades (the head's chin is y 0; the torso's back face is at z -0.5)
          const mid = new THREE.MeshStandardMaterial({ color: base.clone().lerp(tipCol, 0.35), roughness: 0.5 });
          const deepM = new THREE.MeshStandardMaterial({ color: base.clone().multiplyScalar(0.8), roughness: 0.55 });
          const part = on(16 * D, 35 * D);
          pts.forEach(([theta, phi], idx) => {                            // crown, flowing away from the parting
            const front = Math.cos(phi), deg = theta / D;
            if (front > 0.5 && deg > 30) return;
            const root = on(theta, phi, RH + 0.03 + 0.04 * (1 - idx / N));
            const n = root.clone().sub(CEN).normalize();
            const away = root.clone().sub(part); away.sub(n.clone().multiplyScalar(away.dot(n)));
            const dir = away.lengthSq() < 1e-4 ? downhill(theta, phi) : away.normalize().lerp(downhill(theta, phi), 0.5).normalize();
            petal(root, dir, (0.5 + rnd() * 0.1) * 0.67, (0.24 + rnd() * 0.05) * 0.67, (0.03 + rnd() * 0.04) * 0.67, 0);
          });
          // side-swept fringe: from the parting across the forehead to the right, down to the brow on that side
          for (let layer = 0; layer < 2; layer++) for (let i = 0; i < 10; i++) {
            const phi = (40 - i * 10 + (rnd() - 0.5) * 3) * D, theta = (layer ? 22 : 30) * D;
            const root = on(theta, phi, RH + 0.05 + layer * 0.04);
            const end = new THREE.Vector3(Math.sin(phi - 0.5) * 0.66, 0.92 + i * 0.012 + (rnd() - 0.5) * 0.03, Math.cos(phi - 0.5) * 0.66 + 0.04);
            const d = end.clone().sub(root);
            petal(root, d.clone().normalize(), d.length(), 0.15 + rnd() * 0.03, 0.03, 0.04);
          }
          // a long lock: explicit curve, kept outside the head and behind/beside the torso
          const lockC = (pts3: THREE.Vector3[], w: number, m: THREE.Material) => tube(new THREE.CatmullRomCurve3(pts3), w, 0.6, 0.3, m);   // full almost to the end
          // locks framing the face, falling in front of the ears onto the shoulders
          for (const s of [-1, 1]) for (let j = 0; j < 8; j++) {
            const z = 0.4 - j * 0.11, front = j < 2;                      // the first two lie over the cheek, the rest cover the ear and neck
            const x0 = front ? 0.5 : 0.6;
            lockC([new THREE.Vector3(s * x0, 1.12, z - 0.04), new THREE.Vector3(s * (x0 + 0.13), 0.72, z + 0.03), new THREE.Vector3(s * (x0 + 0.18), 0.3, z),
                   new THREE.Vector3(s * (x0 + 0.26 + rnd() * 0.06), 0.06, z - 0.04)], 0.15 + rnd() * 0.03, j % 2 ? deepM : mid);
          }
          // the fall down the back
          for (let j = 0; j < 16; j++) {
            const x = -0.62 + (j / 15) * 1.24, zb = -0.6 - 0.05 * Math.cos((j / 15) * Math.PI);
            const sway = (rnd() - 0.5) * 0.12;
            lockC([new THREE.Vector3(x * 0.8, 1.18, -0.42), new THREE.Vector3(x * 0.95, 0.7, zb + 0.04), new THREE.Vector3(x + sway, 0.0, zb - 0.02), new THREE.Vector3(x * 1.02 + sway, -0.75 - rnd() * 0.15, zb - 0.06)], 0.12 + rnd() * 0.02, j % 3 === 1 ? deepM : mid);
          }
          // hairline over the ears and nape, so no skin shows between the crown and the long locks
          for (let i = 0; i < 26; i++) {
            const phi = (64 + (i / 25) * 232) * D, theta = 54 * D;
            petal(on(theta, phi, RH + 0.03), downhill(theta, phi), 0.32, 0.17, 0.02, 0);
          }
          grp.traverse((o) => { o.castShadow = false; });
          break;
        }
        if (style === "pigtails") {
          // a little girl's cut: straight-cut bangs, a smooth crown, and two bunches tied high at the sides with ribbons (accent)
          for (let i = 0; i < 30; i++) {                                  // hairline: sides and back
            const phi = (62 + (i / 29) * 236) * D, front = Math.cos(phi);
            const theta = (54 + (1 - front) * 3) * D + (rnd() - 0.5) * 0.05;
            petal(on(theta, phi, RH + 0.02), downhill(theta, phi), 0.3 + rnd() * 0.05, 0.16 + rnd() * 0.03, 0.02, 0);
          }
          pts.forEach(([theta, phi], idx) => {                            // crown: smooth locks flowing from a centre parting
            const front = Math.cos(phi), deg = theta / D;
            if (front > 0.5 && deg > 30) return;
            const root = on(theta, phi, RH + 0.03 + 0.04 * (1 - idx / N));
            const dir = downhill(theta, phi).add(new THREE.Vector3(Math.sin(phi) * 0.25, 0, 0)).normalize();
            petal(root, dir, (0.46 + rnd() * 0.1) * 0.67, (0.24 + rnd() * 0.05) * 0.67, (0.04 + rnd() * 0.05) * 0.67, 0);
          });
          // bangs: a row of locks cut straight just above the brows, slightly fanned
          for (let layer = 0; layer < 2; layer++) for (let i = 0; i < 13; i++) {
            const phi = (-60 + i * 10 + (rnd() - 0.5) * 3 + layer * 5) * D, theta = (layer ? 22 : 30) * D;
            const root = on(theta, phi, RH + 0.05 + layer * 0.04);
            const want = new THREE.Vector3(Math.sin(phi) * 0.67, 0.9 + (rnd() - 0.5) * 0.03, Math.cos(phi) * 0.66 + 0.03);   // where the tip ends: brow height, in front of the face
            const dir = want.clone().sub(root); const len = dir.length();
            petal(root, dir.normalize(), len, 0.15 + rnd() * 0.03, 0.03, 0);
          }
          // the two bunches: a ribbon knot high at each side, and a bundle of locks falling from it and swinging outward
          const ribbon = new THREE.MeshStandardMaterial({ color: accent ?? "#f2c94a", roughness: 0.5 });
          for (const s of [-1, 1]) {
            const tie = new THREE.Vector3(s * 0.76, 1.18, -0.1);
            add(grp, new THREE.SphereGeometry(0.11, 14, 10), ribbon, [tie.x, tie.y, tie.z]);
            for (const w of [-1, 1]) add(grp, new THREE.SphereGeometry(0.13, 16, 10), ribbon, [tie.x + s * 0.05, tie.y + 0.02, tie.z + w * 0.14], [w * 0.4, 0, 0], [0.45, 0.75, 1.15]);   // the bow's two loops, front and back
            for (let j = 0; j < 9; j++) {
              const a = (j / 9) * Math.PI * 2;
              const root = tie.clone().add(new THREE.Vector3(s * 0.08, Math.cos(a) * 0.05, Math.sin(a) * 0.06));
              const dir = new THREE.Vector3(s * (0.6 + rnd() * 0.2), -1, (rnd() - 0.5) * 0.35 - 0.05).normalize();
              petal(root, dir, 0.85 + rnd() * 0.15, 0.17 + rnd() * 0.03, 0.08 + rnd() * 0.05, (rnd() - 0.5) * 0.12);
            }
          }
          break;
        }
        if (style === "molded") {
          // one smooth, glossy moulded piece like a toy figure's hair: a rounded crown, a centre parting, and two thick rounded
          // swoops falling to each side of the forehead and curling up at the temples; the sides and back cover the ears
          const gloss = new THREE.MeshStandardMaterial({ color: base.clone().lerp(tipCol, 0.15), roughness: 0.32, metalness: 0.05 });
          const smooth = (geo: THREE.BufferGeometry, p: [number, number, number], r: [number, number, number] = [0, 0, 0], sc: [number, number, number] = [1, 1, 1]) => add(grp, geo, gloss, p, r, sc);
          smooth(new THREE.SphereGeometry(0.7, 40, 20, 0, Math.PI * 2, 0, Math.PI * 0.5), [0, 0.84, -0.04], [-0.12, 0, 0], [1.03, 0.82, 1.06]);
          // sides and back: a band down over the ears, open at the front
          smooth(new THREE.SphereGeometry(0.69, 40, 20, Math.PI / 2 + 0.95, Math.PI * 2 - 1.9, Math.PI * 0.42, Math.PI * 0.22), [0, 0.86, -0.04], [0, 0, 0], [1.02, 1.05, 1.05]);
          // the two swoops: thick tubes rounded at both ends, along a curve from the parting, over the brow, curling up at the temple
          for (const s of [-1, 1]) {
            // under a cap only the lower edge of the swoops shows, as a short fringe peeking out below the band
            const curve = capped
              ? new THREE.CubicBezierCurve3(new THREE.Vector3(s * 0.04, 1.12, 0.6), new THREE.Vector3(s * 0.18, 1.04, 0.68), new THREE.Vector3(s * 0.42, 0.96, 0.62), new THREE.Vector3(s * 0.62, 1.0, 0.32))
              : new THREE.CubicBezierCurve3(new THREE.Vector3(s * 0.04, 1.36, 0.36), new THREE.Vector3(s * 0.16, 1.2, 0.66), new THREE.Vector3(s * 0.42, 0.98, 0.6), new THREE.Vector3(s * 0.64, 1.06, 0.28));
            const SR = capped ? 0.11 : 0.2;
            const SEG = 40, RAD = 20, geo = new THREE.TubeGeometry(curve, SEG, SR, RAD, false), p = geo.getAttribute("position");
            for (let i = 0; i < p.count; i++) {
              const k = Math.floor(i / (RAD + 1)) / SEG, c = curve.getPoint(k);
              const t = Math.sqrt(Math.max(0.02, Math.sin(Math.PI * Math.min(1, k * 1.15 + 0.05)))) * (1 - 0.35 * k);   // rounded ends, fuller near the parting
              const off = new THREE.Vector3(p.getX(i) - c.x, p.getY(i) - c.y, p.getZ(i) - c.z);
              const radial = c.clone().sub(new THREE.Vector3(0, 0.8, 0)).normalize(), along = off.dot(radial);
              off.sub(radial.multiplyScalar(along * 0.45));            // a little flattened against the head
              p.setXYZ(i, c.x + off.x * t, c.y + off.y * t, c.z + off.z * t);
            }
            geo.computeVertexNormals();
            const m = new THREE.Mesh(geo, gloss); grp.add(m);
            // a smaller second swoop tucked above, for the layered look of the reference
            const c2 = new THREE.CubicBezierCurve3(new THREE.Vector3(s * 0.08, 1.42, 0.2), new THREE.Vector3(s * 0.26, 1.34, 0.5),
              new THREE.Vector3(s * 0.48, 1.2, 0.42), new THREE.Vector3(s * 0.62, 1.22, 0.12));
            const g2 = new THREE.TubeGeometry(c2, SEG, 0.16, RAD, false), q = g2.getAttribute("position");
            for (let i = 0; i < q.count; i++) {
              const k = Math.floor(i / (RAD + 1)) / SEG, c = c2.getPoint(k), t = Math.sqrt(Math.max(0.02, Math.sin(Math.PI * Math.min(1, k * 1.1 + 0.05))));
              q.setXYZ(i, c.x + (q.getX(i) - c.x) * t, c.y + (q.getY(i) - c.y) * t, c.z + (q.getZ(i) - c.z) * t);
            }
            g2.computeVertexNormals(); if (!capped) grp.add(new THREE.Mesh(g2, gloss));
            // sculpted detail: strand grooves running along each swoop, as on a moulded hair piece
            const groove = new THREE.MeshStandardMaterial({ color: base.clone().multiplyScalar(0.55), roughness: 0.6 });
            const hi = new THREE.MeshStandardMaterial({ color: base.clone().lerp(new THREE.Color("#ffffff"), 0.25), roughness: 0.3 });
            for (const [crv, rad] of (capped ? [[curve, SR]] : [[curve, 0.2], [c2, 0.16]]) as [THREE.Curve<THREE.Vector3>, number][]) {
              for (const off of [-0.55, -0.15, 0.25, 0.6]) {
                const ptsG: THREE.Vector3[] = [];
                for (let j = 2; j <= 34; j++) {
                  const k = j / SEG, c = crv.getPoint(k), tan = crv.getTangent(k);
                  const out = c.clone().sub(new THREE.Vector3(0, 0.8, 0)).normalize();
                  const side = tan.clone().cross(out).normalize();
                  const t = Math.sqrt(Math.max(0.02, Math.sin(Math.PI * Math.min(1, k * 1.15 + 0.05)))) * (crv === curve ? 1 - 0.35 * k : 1);
                  const r = rad * t;   // sit on the swoop's surface, across its width
                  ptsG.push(c.clone().add(side.multiplyScalar(off * r * 0.95)).add(out.multiplyScalar(r * Math.sqrt(1 - Math.min(0.9, off * off)) * 0.72 + 0.004)));
                }
                const gc = new THREE.CatmullRomCurve3(ptsG);
                const gg = new THREE.TubeGeometry(gc, 40, 0.011, 5, false), gp = gg.getAttribute("position");
                for (let i = 0; i < gp.count; i++) { const k = Math.floor(i / 6) / 40, c = gc.getPoint(k), tt = Math.sin(Math.PI * k) ** 0.5; gp.setXYZ(i, c.x + (gp.getX(i) - c.x) * tt, c.y + (gp.getY(i) - c.y) * tt, c.z + (gp.getZ(i) - c.z) * tt); }
                gg.computeVertexNormals(); grp.add(new THREE.Mesh(gg, lum < 0.25 ? (off > 0 ? hi : groove) : (off === 0.25 ? hi : groove)));   // dark hair: grooves show as light lines
              }
            }
            // small pointed locks: a sideburn in front of each ear and a flick at the temple
            const lock = (a: THREE.Vector3, b: THREE.Vector3, c: THREE.Vector3, w: number) => {
              const cv = new THREE.QuadraticBezierCurve3(a, b, c), lg = new THREE.TubeGeometry(cv, 16, w, 10, false), lp = lg.getAttribute("position");
              for (let i = 0; i < lp.count; i++) { const k = Math.floor(i / 11) / 16, cc = cv.getPoint(k), tt = Math.pow(1 - k, 0.8) * (0.6 + 0.4 * Math.sin(Math.min(1, k * 4) * Math.PI / 2)); lp.setXYZ(i, cc.x + (lp.getX(i) - cc.x) * tt, cc.y + (lp.getY(i) - cc.y) * tt, cc.z + (lp.getZ(i) - cc.z) * tt); }
              lg.computeVertexNormals(); grp.add(new THREE.Mesh(lg, gloss));
            };
            lock(new THREE.Vector3(s * 0.6, 1.0, 0.18), new THREE.Vector3(s * 0.65, 0.82, 0.26), new THREE.Vector3(s * 0.62, 0.66, 0.3), 0.07);   // sideburn
            lock(new THREE.Vector3(s * 0.62, 1.1, 0.3), new THREE.Vector3(s * 0.7, 0.98, 0.26), new THREE.Vector3(s * 0.68, 0.86, 0.16), 0.07);   // temple lock, pointing down
          }
          // the nape: three short pointed locks at the back
          for (const x of [-0.3, 0, 0.3]) {
            const cv = new THREE.QuadraticBezierCurve3(new THREE.Vector3(x, 0.98, -0.62), new THREE.Vector3(x * 1.05, 0.8, -0.68), new THREE.Vector3(x * 1.1, 0.66, -0.64));
            const lg = new THREE.TubeGeometry(cv, 14, 0.12, 10, false), lp = lg.getAttribute("position");
            for (let i = 0; i < lp.count; i++) { const k = Math.floor(i / 11) / 14, cc = cv.getPoint(k), tt = Math.pow(1 - k, 0.8); lp.setXYZ(i, cc.x + (lp.getX(i) - cc.x) * tt, cc.y + (lp.getY(i) - cc.y) * tt, cc.z + (lp.getZ(i) - cc.z) * tt * 0.6); }
            lg.computeVertexNormals(); grp.add(new THREE.Mesh(lg, gloss));
          }
          grp.traverse((o) => { o.castShadow = false; });
          break;
        }
        if (style === "curtain") {
          // centre-parted "curtain" fringe: two halves falling from a parting in the middle, each sweeping down and out to its own
          // side, short in the middle (a gap shows the forehead) and long at the sides, framing the face to the cheekbones
          const part = on(14 * D, 0);
          for (let i = 0; i < 30; i++) {                                  // hairline: sides and back
            const phi = (66 + (i / 29) * 228) * D, front = Math.cos(phi);
            const theta = (54 + (1 - front) * 3) * D + (rnd() - 0.5) * 0.05;
            petal(on(theta, phi, RH + 0.02), downhill(theta, phi), 0.28 + rnd() * 0.05, 0.15 + rnd() * 0.03, 0.03, 0);
          }
          pts.forEach(([theta, phi], idx) => {
            const front = Math.cos(phi), deg = theta / D;
            if (front > 0.5 && deg > 30) return;                         // the fringe below covers the front
            const root = on(theta, phi, RH + 0.03 + 0.05 * (1 - idx / N));
            const n = root.clone().sub(CEN).normalize();
            const away = root.clone().sub(part); away.sub(n.clone().multiplyScalar(away.dot(n)));
            const dir = away.lengthSq() < 1e-4 ? downhill(theta, phi) : away.normalize().lerp(downhill(theta, phi), 0.45).normalize();
            petal(root, dir, (0.44 + rnd() * 0.14) * 0.67, (0.22 + rnd() * 0.06) * 0.67, (0.1 + rnd() * 0.1) * 0.67, (rnd() - 0.5) * 0.2 * 0.67);
          });
          // the two halves of the fringe, two layers each
          const fringeMat = new THREE.MeshStandardMaterial({ color: base.clone().lerp(tipCol, 0.35), roughness: 0.5 });
          // thin strands (half the earlier width, twice as many), each falling straight from the parting and then curving out to
          // its own side: the two halves of the fringe read as a pair of brackets ( ) framing the face
          for (let layer = 0; layer < 2; layer++) for (const s of [-1, 1]) for (let i = 0; i < 12; i++) {
            const phi = s * (4 + i * 6 + (rnd() - 0.5) * 2) * D, theta = (layer ? 24 : 32) * D + rnd() * 0.03;
            const root = on(theta, phi, RH + 0.05 + layer * 0.05);
            const len = (0.66 + i * 0.045 + rnd() * 0.05) * (layer ? 0.88 : 1);                   // short at the parting, long at the sides
            // the face is a cylinder of radius 0.6: keep every point of the strand in front of it (radius >= 0.64 below y 1.0)
            const fwd = (p: THREE.Vector3) => { const r = Math.hypot(p.x, p.z), need = p.y < 1.06 ? 0.65 : 0.6; if (r < need) { const k = need / Math.max(r, 1e-3); p.x *= k; p.z *= k; } return p; };
            const p0 = root, p1 = fwd(root.clone().add(new THREE.Vector3(s * 0.02, -len * 0.3, 0.2)));   // straight down and forward first
            const p2 = fwd(root.clone().add(new THREE.Vector3(s * (0.05 + i * 0.008), -len * 0.7, 0.26)));
            const p3 = fwd(root.clone().add(new THREE.Vector3(s * (0.17 + i * 0.02), -len * 0.86, 0.22))); // then curls out to its side
            tube(new THREE.CubicBezierCurve3(p0, p1, p2, p3), 0.075, 0.3, 0.9, fringeMat);
          }
          grp.traverse((o) => { o.castShadow = false; });                  // the fringe hangs over the face: no dark streaks on the cheeks
          break;
        }
        if (style === "sideSwept") {
          // a parting high on the character's left (+X); everything flows away from it, and a long fringe sweeps across the
          // forehead to the right (-X), its longest locks dipping over the right eye: the cool-rival look
          const part = on(18 * D, 40 * D);
          // hairline: sides and back
          for (let i = 0; i < 30; i++) {
            const phi = (62 + (i / 29) * 236) * D, front = Math.cos(phi);
            const theta = (54 + (1 - front) * 3) * D + (rnd() - 0.5) * 0.05;
            petal(on(theta, phi, RH + 0.02), downhill(theta, phi), 0.26 + rnd() * 0.05, 0.15 + rnd() * 0.03, 0.03, 0);
          }
          pts.forEach(([theta, phi], idx) => {
            const front = Math.cos(phi), deg = theta / D;
            if (front > 0.55 && deg > 40) return;                        // the fringe below covers the front
            const root = on(theta, phi, RH + 0.03 + 0.05 * (1 - idx / N));
            const n = root.clone().sub(CEN).normalize();
            const away = root.clone().sub(part); away.sub(n.clone().multiplyScalar(away.dot(n)));
            const dir = away.lengthSq() < 1e-4 ? downhill(theta, phi) : away.normalize().lerp(downhill(theta, phi), 0.4).normalize();
            petal(root, dir, (0.44 + rnd() * 0.14) * 0.67, (0.22 + rnd() * 0.06) * 0.67, (0.1 + rnd() * 0.1) * 0.67, (rnd() - 0.5) * 0.2 * 0.67);
          });
          // the fringe: two layers of long locks sweeping right and down; the right-hand ones are longest and reach the eye
          for (let layer = 0; layer < 2; layer++) {
            for (let i = 0; i < 9; i++) {
              const phi = (58 - i * 13 + (rnd() - 0.5) * 5) * D, theta = (layer ? 30 : 38) * D + rnd() * 0.04;
              const root = on(theta, phi, RH + 0.05 + layer * 0.05);
              const reach = 1 - (phi / D + 50) / 110;                     // 0 on the left, 1 on the right
              const dir = new THREE.Vector3(-0.62, -0.72 - 0.25 * reach, 0.62).normalize();   // forward enough to clear the forehead
              petal(root, dir, 0.32 + 0.22 * reach + rnd() * 0.06, 0.15 + rnd() * 0.04, 0.05 + rnd() * 0.04, -0.04);
            }
          }
          break;
        }
        if (style === "sweptBack") {
          // short hair brushed back off the forehead: the front locks rise and point up and back, the sides lie flat and short,
          // the back falls a little; the forehead stays clear
          const backUp = (theta: number, phi: number, lift: number) => {
            const n = on(theta, phi).sub(CEN).normalize();
            const want = new THREE.Vector3(Math.sin(phi) * 0.25, lift, -1);      // toward the back, slightly out to its own side, and up
            return want.sub(n.clone().multiplyScalar(want.dot(n))).normalize();
          };
          // hairline: sides and back only, short and tight
          for (let i = 0; i < 30; i++) {
            const phi = (78 + (i / 29) * 204) * D, front = Math.cos(phi);   // sides and back only: the front edge is under a headband or the swept locks
            const theta = (54 + (1 - front) * 3) * D + (rnd() - 0.5) * 0.05;
            petal(on(theta, phi, RH + 0.02), backUp(theta, phi, -0.6).lerp(downhill(theta, phi), 0.5).normalize(), 0.2 + rnd() * 0.05, 0.14, 0.02, 0);
          }
          // the front hairline: short locks rising straight back off the forehead
          for (let i = 0; i < 13; i++) {
            const phi = (-48 + i * 8 + (rnd() - 0.5) * 3) * D, theta = (44 + rnd() * 3) * D;
            petal(on(theta, phi, RH + 0.03), backUp(theta, phi, 0.45), 0.28 + rnd() * 0.06, 0.16 + rnd() * 0.03, 0.08 + rnd() * 0.05, (rnd() - 0.5) * 0.1);
          }
          // two loose strands falling from the middle of the hairline and crossing over the forehead (an X), the one signature detail
          // (the version the user chose: two short petals from the middle of the hairline, crossing just under it)
          for (const s of [-1, 1]) {
            const phi = s * 10 * D, theta = 40 * D;
            const root = on(theta, phi, RH + 0.06);
            const dir = new THREE.Vector3(-s * 0.7, -1, 0.5).normalize();        // falls down and across to the other side
            petal(root, dir, 0.46, 0.12, 0.08, -s * 0.05);
          }
          pts.forEach(([theta, phi], idx) => {
            const front = Math.cos(phi), deg = theta / D;
            if (front > 0.6 && deg > 46) return;                        // forehead clear
            const root = on(theta, phi, RH + 0.03 + 0.06 * (idx / N));    // front and crown locks lie over the back ones
            const frontHalf = front > -0.2;
            const dir = frontHalf ? backUp(theta, phi, 0.12 + 0.18 * front) : downhill(theta, phi).lerp(backUp(theta, phi, -0.3), 0.4).normalize();
            const len = (frontHalf ? 0.5 + rnd() * 0.2 : 0.36 + rnd() * 0.12) * 0.67;
            const curl = (frontHalf ? 0.14 + rnd() * 0.12 : 0.08 + rnd() * 0.08) * 0.67;   // the swept locks lift into spiky tips
            petal(root, dir, len, (0.2 + rnd() * 0.06) * 0.67, curl, (rnd() - 0.5) * 0.2 * 0.67);
          });
          break;
        }
        // a hairline row all round the head, covering the edge of the base dome where the hair meets the skin
        for (let i = 0; i < 38; i++) {
          const phi = (i / 38) * Math.PI * 2 + (rnd() - 0.5) * 0.06, front = Math.cos(phi);
          const theta = (front > 0.5 ? 44 : 52 + (1 - front) * 4) * D + (rnd() - 0.5) * 0.05;
          const root = on(theta, phi, RH + 0.02);
          petal(root, downhill(theta, phi), (front > 0.5 ? 0.24 : 0.3) + rnd() * 0.05, 0.15 + rnd() * 0.03, 0.02, (rnd() - 0.5) * 0.08);
        }
        // an extra front layer standing further out, so the fringe has volume instead of lying flat on the forehead
        // (the lower half of the hair at the front: just above the hairline row, so the fringe edge is thick, not a single flat row)
        for (let i = 0; i < 18; i++) {
          const phi = (-76 + i * 9 + (rnd() - 0.5) * 5) * D, theta = (38 + (i % 2) * 5 + rnd() * 3) * D;
          const root = on(theta, phi, RH + 0.07 + rnd() * 0.03);
          const dir = downhill(theta, phi).add(new THREE.Vector3(Math.sin(phi) * 0.12, 0, 0.1)).normalize();
          petal(root, dir, 0.24 + rnd() * 0.06, 0.15 + rnd() * 0.04, 0.07 + rnd() * 0.05, (rnd() - 0.5) * 0.14);
        }
        const whorl = new THREE.Vector3(0, 1.4, -0.28);
        pts.forEach(([theta, phi], idx) => {
          const front = Math.cos(phi), deg = theta / D;
          if (front > 0.55 && deg > 60) return;                       // keep the eyes clear
          const root = on(theta, phi, RH + 0.03 + 0.05 * (1 - idx / N));
          const n = root.clone().sub(CEN).normalize();
          const away = root.clone().sub(whorl); away.sub(n.clone().multiplyScalar(away.dot(n)));   // away from the whorl, along the head
          const dir = away.lengthSq() < 1e-4 ? downhill(theta, phi) : away.normalize().lerp(downhill(theta, phi), 0.45).normalize();
          const fringe = front > 0.5 && deg > 34;
          const S = 0.67;                                             // petal size: two thirds of the first version, twice as many
          const len = (fringe ? 0.36 + rnd() * 0.08 : 0.42 + rnd() * 0.16) * S;
          const curl = (fringe ? 0.03 + rnd() * 0.03 : deg < 25 ? 0.2 + rnd() * 0.14 : 0.1 + rnd() * 0.12) * S;
          petal(root, dir, len, (0.22 + rnd() * 0.07) * S, curl, (rnd() - 0.5) * 0.3 * S);
        });
        break;
      }
      if (style === "messySpiky") {
        // the game-avatar "messy spiky" cut: a compact ball of short thick spikes pointing out in every direction,
        // grey at the roots and white at the tips, with short spikes falling over the forehead
        const vmat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, metalness: 0.02 });
        const tipCol = new THREE.Color(color).lerp(new THREE.Color("#ffffff"), 0.35), rootCol = new THREE.Color(color).multiplyScalar(0.36);
        const S2 = 10, RD = 7;
        const spike = (root: THREE.Vector3, dir: THREE.Vector3, len: number, w: number, bend: THREE.Vector3) => {
          const p0 = root, p3 = root.clone().add(dir.clone().multiplyScalar(len)).add(bend);
          const p1 = root.clone().add(dir.clone().multiplyScalar(len * 0.35)), p2 = root.clone().add(dir.clone().multiplyScalar(len * 0.7)).add(bend.clone().multiplyScalar(0.4));
          const curve = new THREE.CubicBezierCurve3(p0, p1, p2, p3);
          const geo = new THREE.TubeGeometry(curve, S2, w, RD, false);
          const p = geo.getAttribute("position"), cols = new Float32Array(p.count * 3);
          const flatAxis = dir.clone().cross(new THREE.Vector3(0, 1, 0.001)).normalize();   // flatten across the spike: a blade
          for (let i = 0; i < p.count; i++) {
            const k = Math.floor(i / (RD + 1)) / S2, c = curve.getPoint(k);
            const off = new THREE.Vector3(p.getX(i) - c.x, p.getY(i) - c.y, p.getZ(i) - c.z);
            off.sub(flatAxis.clone().multiplyScalar(off.dot(flatAxis) * 0.45));
            const taper = Math.pow(1 - k, 0.9);
            p.setXYZ(i, c.x + off.x * taper, c.y + off.y * taper, c.z + off.z * taper);
            const col = rootCol.clone().lerp(tipCol, Math.min(1, Math.pow(k, 0.7) * 1.25));               // grey roots, white tips
            cols[i * 3] = col.r; cols[i * 3 + 1] = col.g; cols[i * 3 + 2] = col.b;
          }
          geo.setAttribute("color", new THREE.BufferAttribute(cols, 3));
          geo.computeVertexNormals();
          grp.add(new THREE.Mesh(geo, vmat));
        };
        // the base: a grey dome so the gaps between spikes read as shadow
        add(grp, new THREE.SphereGeometry(0.68, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.55), new THREE.MeshStandardMaterial({ color: rootCol, roughness: 0.6 }), [0, 0.86, -0.06], [-0.38, 0, 0], [1.02, 0.86, 1.04]);
        // spikes spread evenly over the top of the head (a Fibonacci spiral), denser and shorter toward the edge
        const N = 120, golden = Math.PI * (3 - Math.sqrt(5));
        for (let i = 0; i < N; i++) {
          const v = i / (N - 1), theta = Math.acos(1 - v * 0.75) * 1.05, phi = i * golden;   // theta from 0 (crown) to about 75 degrees
          const front = Math.cos(phi), deg = theta / D;
          if (front > 0.5 && deg > 40) continue;                      // the front edge is the fringe below                     // keep the eyes clear
          const root = new THREE.Vector3(Math.sin(theta) * Math.sin(phi), Math.cos(theta), Math.sin(theta) * Math.cos(phi)).multiplyScalar(0.62).add(new THREE.Vector3(0, 0.8, -0.03));
          const n = root.clone().sub(new THREE.Vector3(0, 0.8, -0.03)).normalize();
          // crown spikes point up and out; the front edge falls forward over the forehead; the back and sides flare out
          const dir = front > 0.55 && deg > 34 ? n.clone().add(new THREE.Vector3(0, -0.9, 0.25)).normalize()
                    : n.clone().add(new THREE.Vector3(0, 0.35 - deg / 200, -0.1)).normalize();
          const len = (0.34 + rnd() * 0.16) * (deg > 50 ? 0.8 : 1);
          const side = new THREE.Vector3(Math.cos(phi), 0, -Math.sin(phi)).multiplyScalar((rnd() - 0.5) * 0.18);
          spike(root, dir, len, 0.16 + rnd() * 0.06, side);
        }
        // fringe: short spikes falling forward over the forehead, stopping above the eyes
        for (let i = 0; i < 11; i++) {
          const phi = (-62 + i * 12.4 + (rnd() - 0.5) * 5) * D, theta = (40 + rnd() * 10) * D;
          const root = new THREE.Vector3(Math.sin(theta) * Math.sin(phi), Math.cos(theta), Math.sin(theta) * Math.cos(phi)).multiplyScalar(0.64).add(new THREE.Vector3(0, 0.8, -0.03));
          const dir = new THREE.Vector3(Math.sin(phi) * 0.5, -1, Math.cos(phi) * 0.75).normalize();
          spike(root, dir, 0.3 + rnd() * 0.1, 0.17 + rnd() * 0.04, new THREE.Vector3(Math.sin(phi) * 0.12, 0, 0.06));
        }
        break;
      }
      if (style === "chunky") {
        // game-avatar hair: a few big, wide, pointed clumps swept toward one side, a thick fringe sweeping across the forehead
        const shade = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.7).lerp(new THREE.Color("#8fa0c0"), 0.15), roughness: 0.5 });
        const bright = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).lerp(new THREE.Color("#ffffff"), 0.45), roughness: 0.4 });
        const surf = (y: number) => (y > C.y ? Math.sqrt(Math.max(0.0004, R * R - (y - C.y) ** 2)) : 0.62);
        const at = (a: number, y: number, r: number) => new THREE.Vector3(Math.sin(a) * r, y, Math.cos(a) * r);
        const SW = 1;                                               // sweep toward the character's left (+X)
        const clump = (theta: number, phi: number, drop: number, out: number, w: number, sweep: number, flick: number, mat: THREE.Material) => {
          const p0 = new THREE.Vector3(Math.sin(theta) * Math.sin(phi), Math.cos(theta), Math.sin(theta) * Math.cos(phi)).multiplyScalar(R).add(C);
          const n = p0.clone().sub(C).normalize();
          const yEnd = p0.y - drop, yMid = p0.y - drop * 0.4;
          const p1 = p0.clone().add(n.clone().multiplyScalar(0.16 + out * 0.6)).add(new THREE.Vector3(0, 0.06, 0));
          const p2 = at(phi + sweep * 0.55, yMid, surf(yMid) + out + 0.04);
          const p3 = at(phi + sweep, yEnd + flick * 0.4, surf(yEnd) + out + flick);
          tube(new THREE.CubicBezierCurve3(p0, p1, p2, p3), w, 0.5, 1.15, mat);
        };
        // crown and upper layer: big clumps all leaning the same way round the head
        const RINGS = [[6, 6, 0.5, 0.33], [9, 22, 0.52, 0.32], [12, 38, 0.5, 0.3], [14, 54, 0.44, 0.27]] as const;
        RINGS.forEach(([count, th, drop0, w], k) => {
          const mat = [bright, soft, shade, soft][k];
          for (let i = 0; i < count; i++) {
            const phi = (i / count) * Math.PI * 2 + k * 0.3 + rnd() * 0.1;
            const theta = (th + rnd() * 4) * D, front = Math.cos(phi);
            const rootY = C.y + Math.cos(theta) * R;
            if (front > 0.6 && rootY < 1.05) continue;               // the forehead belongs to the fringe
            const drop = front > 0.6 ? Math.min(drop0, rootY - 0.86) : drop0 + rnd() * 0.12;
            clump(theta, phi, drop, 0.06 + 0.05 * (RINGS.length - 1 - k), w + rnd() * 0.05, SW * (18 + rnd() * 10) * D, 0.12 + rnd() * 0.1, mat);
          }
        });
        // fringe: four thick clumps sweeping across the forehead toward +X, tips at the brows, the first reaching furthest
        for (const [phi, drop, sw, w] of [[-50, 0.6, 46, 0.34], [-30, 0.64, 42, 0.36], [-10, 0.62, 36, 0.36], [10, 0.56, 30, 0.34], [30, 0.48, 24, 0.3], [-20, 0.42, 40, 0.3], [18, 0.38, 30, 0.28]] as const)
          clump(20 * D, phi * D, drop, 0.03, w, SW * sw * D, 0.06, phi < 0 ? bright : soft);
        // a couple of locks standing proud at the crown for the silhouette
        clump(4 * D, 200 * D, 0.3, 0.18, 0.26, SW * 30 * D, 0.14, bright);
        clump(6 * D, 60 * D, 0.28, 0.16, 0.24, SW * 30 * D, 0.14, soft);
        grp.traverse((o) => { o.castShadow = false; });
        break;
      }
      if (style === "spikyDown") {
        // layered spiky hair falling DOWN: rings of thick pointed locks from the crown outward, each ring lying over the one below it
        const shade = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.86), roughness: 0.48, metalness: 0.03 });
        const bright = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).lerp(new THREE.Color("#ffffff"), 0.5), roughness: 0.38, metalness: 0.04 });
        const surf = (y: number) => (y > C.y ? Math.sqrt(Math.max(0.0004, R * R - (y - C.y) ** 2)) : 0.62);   // head radius at height y
        const at = (a: number, y: number, r: number) => new THREE.Vector3(Math.sin(a) * r, y, Math.cos(a) * r);
        /** a lock from the scalp at (theta, phi) falling `drop` studs, lifted `out` off whatever lies beneath, tip flicked out */
        const fall = (theta: number, phi: number, drop: number, out: number, w: number, sweep: number, flick: number, mat: THREE.Material) => {
          const p0 = new THREE.Vector3(Math.sin(theta) * Math.sin(phi), Math.cos(theta), Math.sin(theta) * Math.cos(phi)).multiplyScalar(R).add(C);
          const n = p0.clone().sub(C).normalize();
          const yEnd = p0.y - drop, yMid = p0.y - drop * 0.45;
          const p1 = p0.clone().add(n.clone().multiplyScalar(0.1 + out * 0.5)).add(new THREE.Vector3(0, 0.03, 0));
          const p2 = at(phi + sweep * 0.5, yMid, surf(yMid) + out);
          const p3 = at(phi + sweep, yEnd + flick * 0.3, surf(yEnd) + out + flick);
          tube(new THREE.CubicBezierCurve3(p0, p1, p2, p3), w, 0.35, 0.9, mat);
        };
        // six rings, crown first; upper rings stand further out so they lie over the lower ones
        const RINGS = [[10, 4, 0.42], [16, 16, 0.44], [22, 28, 0.46], [26, 40, 0.48], [30, 52, 0.46], [32, 64, 0.42]] as const;
        const NR = RINGS.length;
        RINGS.forEach(([count, th, drop0], k) => {
          const mat = [bright, soft, shade, bright, soft, shade][k];
          for (let i = 0; i < count; i++) {
            const phi = (i / count) * Math.PI * 2 + k * 0.23 + rnd() * 0.12;
            const theta = (th + rnd() * 5) * D, front = Math.cos(phi);
            const rootY = C.y + Math.cos(theta) * R;
            let drop = drop0 + rnd() * 0.18;
            if (front > 0.55) {                                       // over the face: stop at the brows, and leave the forehead to the fringe rings
              if (rootY < 0.98) continue;
              drop = Math.min(drop, rootY - (0.72 + rnd() * 0.1));
            }
            const out = 0.04 + 0.03 * (NR - 1 - k);
            const sweep = (front > 0.55 ? Math.sign(Math.sin(phi) || 1) * 14 : (rnd() - 0.5) * 18) * D;
            fall(theta, phi, drop, out, 0.15 + rnd() * 0.05, sweep, 0.05 + rnd() * 0.07, mat);
          }
        });
        // a few thin sharp locks for detail, on top
        for (let i = 0; i < 24; i++) {
          const phi = rnd() * Math.PI * 2, theta = (8 + rnd() * 40) * D, front = Math.cos(phi);
          const rootY = C.y + Math.cos(theta) * R;
          const drop = front > 0.55 ? Math.max(0.12, rootY - 0.8) : 0.4 + rnd() * 0.3;
          fall(theta, phi, drop, 0.22, 0.07 + rnd() * 0.03, (rnd() - 0.5) * 24 * D, 0.08, rnd() < 0.5 ? bright : soft);
        }
        // the locks hang close over the face: their sun shadows would streak it dark, so the hair casts none
        grp.traverse((o) => { o.castShadow = false; });
        break;
      }
      if (style === "spikyUp") {
        // swept-up spiky white: locks rise from the scalp up and back, a few fall over the forehead, the sides are short
        // each spike: rises from the scalp, flares outward, swept back, and bends sideways near its tip (`twist`) so the spikes
        // do not all point the same way; flattened into blades with a sharp point
        // two tones of the hair colour: alternating them between layers shows where one layer ends and the next begins
        const shade = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.86), roughness: 0.48, metalness: 0.03 });
        const bright = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).lerp(new THREE.Color("#ffffff"), 0.5), roughness: 0.38, metalness: 0.04 });
        // each spike: a thick cone-like blade rising from the scalp, a little outward and swept back, its tip bent sideways (`twist`)
        const spike = (theta: number, phi: number, len: number, back: number, w: number, twist: number, mat: THREE.Material = soft, flat = 0.35, sharp = 0.85) => {
          const p0 = new THREE.Vector3(Math.sin(theta) * Math.sin(phi), Math.cos(theta), Math.sin(theta) * Math.cos(phi)).multiplyScalar(R).add(C);
          const n = p0.clone().sub(C).normalize();
          const side = new THREE.Vector3(Math.cos(phi), 0, -Math.sin(phi));                    // tangent round the head
          const lift = new THREE.Vector3(n.x * 0.55, 0.85, n.z * 0.55 - back).normalize();     // up, a little outward, swept back
          const p1 = p0.clone().add(n.clone().multiplyScalar(0.12));
          const p2 = p0.clone().add(lift.clone().multiplyScalar(len * 0.55)).add(n.clone().multiplyScalar(0.08)).add(side.clone().multiplyScalar(twist * 0.3));
          const p3 = p0.clone().add(lift.clone().multiplyScalar(len)).add(side.clone().multiplyScalar(twist)).add(new THREE.Vector3(n.x * 0.18, -0.04, n.z * 0.18 - back * 0.3));
          tube(new THREE.CubicBezierCurve3(p0, p1, p2, p3), w, flat, sharp, mat);
        };
        // five rings of thick spikes from the crown down, each ring a step shorter and a different tone
        const RINGS = [[6, 6, 0.7, 0.2], [10, 20, 0.66, 0.2], [13, 34, 0.58, 0.19], [16, 47, 0.48, 0.17], [18, 59, 0.38, 0.15]] as const;
        RINGS.forEach(([count, th, l, w], ring) => {
          const mat = [soft, shade, bright, soft, shade][ring];
          for (let i = 0; i < count; i++) {
            const phi = (i / count) * Math.PI * 2 + ring * 0.27 + rnd() * 0.16;
            const front = Math.cos(phi);
            if (ring >= 3 && front > 0.72) continue;                     // keep the forehead for the falling locks
            const len = (l + rnd() * 0.2) * (front > 0.5 ? 0.85 : 1);
            spike((th + rnd() * 6) * D, phi, len, 0.25 + 0.2 * Math.max(0, front), w + rnd() * 0.04, (rnd() - 0.5) * 0.24, mat);
          }
        });
        // detail: thin, sharper spikes tucked between the thick ones, poking out of the layers
        for (let i = 0; i < 26; i++) {
          const phi = rnd() * Math.PI * 2, front = Math.cos(phi);
          if (front > 0.8) continue;
          spike((8 + rnd() * 46) * D, phi, 0.45 + rnd() * 0.35, 0.3, 0.07 + rnd() * 0.03, (rnd() - 0.5) * 0.3, rnd() < 0.5 ? bright : soft, 0.45, 1.2);
        }
        // locks falling over the forehead and between the eyes, as in anime: a thick fringe with uneven ends
        for (const [phi, yEnd, sw, w] of [[-44, 0.86, -18, 0.17], [-28, 0.76, -10, 0.19], [-12, 0.68, 4, 0.19], [4, 0.72, 12, 0.19], [20, 0.78, 18, 0.18], [36, 0.86, 22, 0.17], [-36, 0.95, -20, 0.2], [28, 0.95, 20, 0.2]] as const)
          lock(26 * D, phi * D, yEnd, sw * D, w, 0.005, 0.04);
        // short sides and nape, tight to the head
        for (let i = 0; i < 14; i++) {
          const phi = (70 + i * 16 + rnd() * 6) * D;
          lock((52 + rnd() * 10) * D, phi, 0.58 + rnd() * 0.12, (rnd() - 0.5) * 16 * D, 0.15, 0.02, 0.06);
        }
        break;
      }
      // fringe: parted in the middle, each half falling away from the parting to the brows, the middle locks longest
      for (let i = 0; i < 18; i++) {
        const s = i < 9 ? -1 : 1, j = i % 9;                        // j = 0 next to the parting
        const phi = s * (4 + j * 9) * D, theta = (16 + j * 3 + rnd() * 6) * D;
        lock(theta, phi, 0.72 + j * 0.025 + rnd() * 0.06, s * (16 + rnd() * 12) * D, 0.14 + rnd() * 0.03, 0.0, 0.05 + rnd() * 0.04);
      }
      // sides: longer, down past the ears, flicking out
      for (let i = 0; i < 12; i++) {
        const s = i < 6 ? -1 : 1, j = i % 6;
        lock((26 + rnd() * 18) * D, s * (78 + j * 12 + rnd() * 6) * D, 0.36 + rnd() * 0.14, s * (6 + rnd() * 10) * D, 0.15 + rnd() * 0.03, 0.07, 0.1 + rnd() * 0.06);
      }
      // back: layered, the nape the longest
      for (let i = 0; i < 12; i++) {
        const phi = (152 + i * 5.2 + rnd() * 4) * D;
        lock((30 + rnd() * 16) * D, phi, 0.24 + rnd() * 0.16, (rnd() - 0.5) * 20 * D, 0.16 + rnd() * 0.03, 0.08, 0.1 + rnd() * 0.06);
      }
      // a short outer layer over the crown: the fluffy silhouette, tips flicking up and out
      for (let i = 0; i < 16; i++) {
        const phi = (i / 16) * Math.PI * 2 + rnd() * 0.2;
        const front = Math.cos(phi) > 0.6;                         // keep the face clear: short locks above the fringe
        lock((10 + rnd() * 12) * D, phi, front ? 1.0 + rnd() * 0.05 : 0.66 + rnd() * 0.2, (rnd() - 0.5) * 24 * D, 0.14 + rnd() * 0.03, 0.1, 0.12 + rnd() * 0.06, 0.06);
      }
      // the parting: two locks curving away from the centre line, and one strand standing up
      lock(4 * D, -20 * D, 1.32, -30 * D, 0.09, 0.02, 0.12, 0.08);
      lock(4 * D, 20 * D, 1.32, 30 * D, 0.09, 0.02, 0.12, 0.08);
      {
        const curve = new THREE.CubicBezierCurve3(new THREE.Vector3(0.02, 1.36, 0.05), new THREE.Vector3(0.04, 1.62, 0.02), new THREE.Vector3(0.14, 1.78, -0.08), new THREE.Vector3(0.28, 1.7, -0.2));
        const geo = new THREE.TubeGeometry(curve, 14, 0.045, 6, false), p = geo.getAttribute("position");
        for (let i = 0; i < p.count; i++) { const k = Math.floor(i / 7) / 14, c = curve.getPoint(k); p.setXYZ(i, c.x + (p.getX(i) - c.x) * (1 - k), c.y + (p.getY(i) - c.y) * (1 - k), c.z + (p.getZ(i) - c.z) * (1 - k)); }
        geo.computeVertexNormals(); const m = new THREE.Mesh(geo, soft); m.castShadow = true; grp.add(m);
      }
      break;
    }
    case "afro":
      add(grp, new THREE.IcosahedronGeometry(0.86, 1), mat, [0, 1.12, -0.12], [0, 0, 0], [1, 0.82, 0.95]);
      break;
    case "buzz": {
      const soft = new THREE.MeshStandardMaterial({ color, roughness: 0.9 });
      add(grp, new THREE.SphereGeometry(0.625, 16, 6, 0, Math.PI * 2, 0, Math.PI * 0.5), soft, [0, 0.84, -0.03], [-0.25, 0, 0], [1, 0.62, 1]);
      break;
    }
    case "cap": { // a baseball cap; hair colour shows at the sides, `accent` = cap colour
      const soft = new THREE.MeshStandardMaterial({ color, roughness: 0.75 });
      for (const sx of [-1, 1]) add(grp, box, soft, [sx * 0.57, 0.72, -0.05], [0, 0, 0], [0.12, 0.35, 0.8]);
      const capM = new THREE.MeshStandardMaterial({ color: accent ?? "#c0392b", roughness: 0.6 });
      add(grp, cap(R + 0.05, 0.5, 20), capM, [0, 0.86, 0]);
      add(grp, new THREE.CylinderGeometry(0.5, 0.5, 0.06, 20, 1, false, -Math.PI / 2, Math.PI), capM, [0, 0.9, 0.48], [0.12, 0, 0], [1.15, 1, 1.1]);
      add(grp, new THREE.SphereGeometry(0.07, 8, 6), capM, [0, 1.36, 0]);
      break;
    }
  }
  return grp;
};

/** accessories: on the head (glasses, headphones, bandana, hood) or on the body (backpack, badge, scarf) */
export type Accessory = { type: "glasses" | "roundGlasses" | "headphones" | "backpack" | "hood" | "bandana" | "badge" | "scarf" | "headband" | "capBack" | "wristband" | "counter" | "necklace" | "brooch" | "foxEars" | "roundEars" | "eboshi" | "foxTail" | "obi" | "mask" | "catTails" | "beard" | "lanternHead" | "bunnyEars" | "beak" | "rainbowHair" | "wings" | "shell"; color: string; color2?: string };
export const HEAD_ACCESSORIES = ["glasses", "roundGlasses", "headphones", "bandana", "headband", "capBack", "foxEars", "roundEars", "eboshi", "mask", "beard", "lanternHead", "bunnyEars", "beak", "rainbowHair"];
export const buildAccessory = (a: Accessory) => {
  const grp = new THREE.Group();
  const m = new THREE.MeshStandardMaterial({ color: a.color, roughness: 0.55 });
  const m2 = new THREE.MeshStandardMaterial({ color: a.color2 ?? "#222226", roughness: 0.5 });
  const box = new THREE.BoxGeometry(1, 1, 1);
  switch (a.type) {
    case "glasses": case "roundGlasses": { // frames around the drawn eyes (eye centres u 0.32 / 0.68, v 0.45)
      const ey = 1.2 * (1 - 0.45), round = a.type === "roundGlasses";
      for (const sx of [-1, 1]) {
        const ring = round ? new THREE.TorusGeometry(0.17, 0.025, 6, 24) : new THREE.TorusGeometry(0.17, 0.028, 4, 4);
        add(grp, ring, m, [sx * 0.21, ey, 0.6], [0, 0, round ? 0 : Math.PI / 4], round ? [1, 1, 1] : [1.15, 0.85, 1]);
        add(grp, box, m, [sx * 0.5, ey + 0.05, 0.36], [0, 0, 0], [0.03, 0.04, 0.5]);   // arms
      }
      add(grp, box, m, [0, ey + 0.04, 0.62], [0, 0, 0], [0.1, 0.035, 0.03]);           // bridge
      break;
    }
    case "headphones":
      add(grp, new THREE.TorusGeometry(0.68, 0.06, 6, 20, Math.PI), m, [0, 0.72, 0], [0, 0, 0], [1, 1.02, 1]);
      for (const sx of [-1, 1]) {
        add(grp, new THREE.CylinderGeometry(0.22, 0.22, 0.16, 16), m, [sx * 0.66, 0.66, 0], [0, 0, Math.PI / 2]);
        add(grp, new THREE.CylinderGeometry(0.16, 0.16, 0.05, 16), m2, [sx * 0.76, 0.66, 0], [0, 0, Math.PI / 2]);
      }
      break;
    case "capBack": { // a baseball cap worn backwards: the brim over the nape, the strap opening at the front; color2 = brim and button
      const cm = new THREE.MeshStandardMaterial({ color: a.color, roughness: 0.6 }), bm = new THREE.MeshStandardMaterial({ color: a.color2 ?? a.color, roughness: 0.55 });
      add(grp, new THREE.SphereGeometry(0.78, 36, 16, 0, Math.PI * 2, 0, Math.PI * 0.5), cm, [0, 1.0, -0.04], [-0.14, 0, 0], [1.0, 0.8, 1.04]);   // a rounded crown, higher at the front, lower over the nape   // crown, a little lower at the back
      add(grp, new THREE.CylinderGeometry(0.79, 0.79, 0.1, 36, 1, true), cm, [0, 1.0, -0.04], [-0.14, 0, 0], [1.0, 1, 1.04]);                    // band
      const brim = new THREE.CylinderGeometry(0.52, 0.52, 0.05, 28, 1, false, Math.PI / 2, Math.PI);                                              // half disc
      add(grp, brim, bm, [0, 0.9, -0.78], [-0.3, 0, 0], [1.1, 1, 1.2]);
      add(grp, new THREE.SphereGeometry(0.07, 10, 6), bm, [0, 1.62, -0.12]);                                                                        // button on top
      add(grp, new THREE.BoxGeometry(0.26, 0.09, 0.04), new THREE.MeshStandardMaterial({ color: "#141418", roughness: 0.5 }), [0, 1.2, 0.76], [-0.45, 0, 0]);   // strap opening at the front
      for (const s of [-1, 1]) add(grp, new THREE.BoxGeometry(0.03, 0.42, 0.02), new THREE.MeshStandardMaterial({ color: new THREE.Color(a.color).multiplyScalar(0.75) }), [s * 0.34, 1.36, 0.6], [-0.75, 0, s * 0.35]);   // seams
      break;
    }
    case "necklace": { // a fine chain round the base of the neck with a small pendant on the chest (color2)
      add(grp, new THREE.TorusGeometry(0.62, 0.025, 6, 40), m, [0, 3.95, 0], [Math.PI / 2 - 0.55, 0, 0]);   // tilted so the front of the chain lies on the chest, below the chin
      add(grp, new THREE.SphereGeometry(0.075, 12, 8), m2, [0, 3.56, 0.54]);
      break;
    }
    case "brooch": { // a little flower pin on the chest: petals color, centre color2
      for (let k = 0; k < 5; k++) { const a = (k / 5) * Math.PI * 2; add(grp, new THREE.SphereGeometry(0.06, 8, 6), m, [0.55 + Math.cos(a) * 0.07, 3.62 + Math.sin(a) * 0.07, 0.52]); }
      add(grp, new THREE.SphereGeometry(0.05, 8, 6), m2, [0.55, 3.62, 0.55]);
      break;
    }
    case "headband": { // a sports headband round the forehead, sitting just under the hairline; color2 = a thin stripe
      const band = new THREE.CylinderGeometry(0.6, 0.64, 0.3, 32, 1, true);
      const bm = new THREE.MeshStandardMaterial({ color: a.color, roughness: 0.7, side: THREE.DoubleSide });
      add(grp, band, bm, [0, 1.03, -0.02], [-0.06, 0, 0]);
      add(grp, new THREE.CylinderGeometry(0.62, 0.626, 0.04, 32, 1, true), new THREE.MeshStandardMaterial({ color: a.color2 ?? "#ffffff", roughness: 0.6, side: THREE.DoubleSide }), [0, 1.03, -0.015], [-0.06, 0, 0], [1.025, 1, 1.025]);
      break;
    }
    case "bandana":
      add(grp, new THREE.CylinderGeometry(0.63, 0.63, 0.16, 20), m, [0, 0.98, 0], [-0.12, 0, 0]);
      add(grp, box, m, [0, 0.92, -0.68], [0.5, 0, 0], [0.18, 0.3, 0.06]);
      break;
    case "hood": // the hood of a hoodie, down, lying on the shoulders behind the head
      add(grp, new THREE.BoxGeometry(1.5, 0.45, 0.5), m, [0, 3.95, -0.62], [0.35, 0, 0]);          // folded hood on the upper back
      add(grp, new THREE.BoxGeometry(1.2, 0.7, 0.18), m, [0, 3.55, -0.68], [0.1, 0, 0]);
      add(grp, new THREE.BoxGeometry(1.0, 0.18, 0.3), m2, [0, 4.12, -0.56], [0.35, 0, 0]);
      break;
    case "backpack": // on the torso back (torso centre y 3, back face z -0.5)
      add(grp, new THREE.BoxGeometry(1.4, 1.5, 0.6), m, [0, 3.1, -0.82]);
      add(grp, new THREE.BoxGeometry(1.0, 0.6, 0.18), m2, [0, 2.75, -1.18]);
      add(grp, new THREE.CylinderGeometry(0.7, 0.7, 0.6, 16, 1, false, 0, Math.PI), m, [0, 3.85, -0.82], [0, Math.PI / 2, Math.PI / 2], [1, 1, 0.35]);
      for (const sx of [-1, 1]) add(grp, box, m2, [sx * 0.55, 3.55, 0.02], [0, 0, 0], [0.18, 0.9, 1.1]);   // straps over the shoulders
      break;
    case "badge": // a round pin on the chest (left of the character = +X)
      add(grp, new THREE.CylinderGeometry(0.17, 0.17, 0.04, 16), m, [0.55, 3.55, 0.52], [Math.PI / 2, 0, 0]);
      add(grp, new THREE.CylinderGeometry(0.1, 0.1, 0.05, 5), m2, [0.55, 3.55, 0.53], [Math.PI / 2, 0, 0]);
      break;
    case "mask": { // a festival mask over the whole face (color), with painted features (color2): narrow slanted eye slits,
      // a curling smile and cheek swirls, and two small gold horns; it hides the drawn face
      add(grp, new THREE.BoxGeometry(1.12, 1.08, 0.08), m, [0, 0.62, 0.62]);
      add(grp, new THREE.BoxGeometry(0.9, 0.18, 0.12), m, [0, 1.12, 0.6]);
      const paint = new THREE.MeshStandardMaterial({ color: a.color2 ?? "#c8202a", roughness: 0.5 }), slit = new THREE.MeshStandardMaterial({ color: "#0c0c12", roughness: 0.4, emissive: new THREE.Color(a.color2 ?? "#c8202a"), emissiveIntensity: 0.6 });
      for (const sx of [-1, 1]) {
        add(grp, box, slit, [sx * 0.24, 0.72, 0.665], [0, 0, sx * -0.3], [0.3, 0.06, 0.02]);
        add(grp, box, paint, [sx * 0.24, 0.84, 0.665], [0, 0, sx * -0.45], [0.32, 0.04, 0.02]);
        add(grp, new THREE.TorusGeometry(0.09, 0.025, 6, 12, Math.PI * 1.5), paint, [sx * 0.36, 0.42, 0.665]);
        add(grp, new THREE.ConeGeometry(0.08, 0.32, 6), new THREE.MeshStandardMaterial({ color: "#e2b13c", roughness: 0.35, metalness: 0.6 }), [sx * 0.32, 1.33, 0.5], [0.2, 0, sx * -0.35]);
      }
      add(grp, new THREE.TorusGeometry(0.2, 0.03, 6, 16, Math.PI), paint, [0, 0.36, 0.665], [0, 0, Math.PI]);
      break;
    }
    case "lanternHead": { // the whole head is a glowing paper lantern (color) with dark caps (color2) and two glowing eye slits
      const paper = new THREE.MeshStandardMaterial({ color: a.color, roughness: 0.7, emissive: new THREE.Color(a.color), emissiveIntensity: 1.1 });
      const cap = new THREE.MeshStandardMaterial({ color: a.color2 ?? "#2a1a14", roughness: 0.5 });
      add(grp, new THREE.CylinderGeometry(0.74, 0.74, 1.3, 16), paper, [0, 0.62, 0]);
      add(grp, new THREE.CylinderGeometry(0.62, 0.66, 0.16, 16), cap, [0, 1.33, 0]);
      add(grp, new THREE.CylinderGeometry(0.66, 0.62, 0.16, 16), cap, [0, -0.08, 0]);
      for (let k = 0; k < 3; k++) add(grp, new THREE.TorusGeometry(0.745, 0.02, 4, 24), cap, [0, 0.25 + k * 0.37, 0], [Math.PI / 2, 0, 0]);
      add(grp, new THREE.CylinderGeometry(0.03, 0.03, 0.5, 6), cap, [0, 1.6, 0]);
      const eye = new THREE.MeshStandardMaterial({ color: "#3a1a0c", emissive: new THREE.Color("#ffd060"), emissiveIntensity: 0.4 });
      for (const sx of [-1, 1]) add(grp, box, eye, [sx * 0.24, 0.72, 0.72], [0, sx * 0.3, 0], [0.22, 0.07, 0.06]);
      break;
    }
    case "beak": // a small hooked bird beak in the middle of the face (an owl's); color2 = the hook
      add(grp, new THREE.ConeGeometry(0.16, 0.42, 4), m, [0, 0.42, 0.68], [Math.PI / 2 + 0.35, Math.PI / 4, 0]);
      add(grp, box, m2, [0, 0.3, 0.74], [0.4, 0, 0], [0.1, 0.12, 0.08]);
      break;
    case "bunnyEars": // two tall rabbit ears; color2 = the inside
      for (const sx of [-1, 1]) {
        add(grp, box, m, [sx * 0.28, 1.75, -0.05], [0, 0, sx * -0.12], [0.26, 1.2, 0.14]);
        add(grp, box, m2, [sx * 0.28, 1.75, 0.03], [0, 0, sx * -0.12], [0.14, 0.95, 0.04]);
      }
      break;
    case "foxEars": // two tall pointed ears on top of the head; color2 = the inside
      for (const sx of [-1, 1]) {
        add(grp, new THREE.ConeGeometry(0.26, 0.72, 4), m, [sx * 0.36, 1.5, -0.02], [0, Math.PI / 4, sx * -0.22]);
        add(grp, new THREE.ConeGeometry(0.15, 0.5, 4), m2, [sx * 0.36, 1.46, 0.08], [0.12, Math.PI / 4, sx * -0.22]);
      }
      break;
    case "roundEars": // round ears (a tanuki's); color2 = the inside
      for (const sx of [-1, 1]) {
        add(grp, new THREE.CylinderGeometry(0.26, 0.26, 0.14, 16), m, [sx * 0.42, 1.3, 0], [Math.PI / 2, 0, sx * -0.3]);
        add(grp, new THREE.CylinderGeometry(0.15, 0.15, 0.06, 16), m2, [sx * 0.42, 1.3, 0.08], [Math.PI / 2, 0, sx * -0.3]);
      }
      break;
    case "eboshi": // a priest's tall black lacquered cap, leaning back; color2 = the chin cord
      add(grp, new THREE.CylinderGeometry(0.42, 0.55, 1.2, 14), m, [0, 1.65, -0.18], [-0.32, 0, 0], [1, 1, 0.8]);
      add(grp, new THREE.SphereGeometry(0.42, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), m, [0, 2.2, -0.36], [-0.32, 0, 0], [1, 0.5, 0.8]);
      for (const sx of [-1, 1]) add(grp, box, m2, [sx * 0.6, 0.55, 0.1], [0, 0, sx * 0.1], [0.04, 0.8, 0.04]);
      break;
    case "foxTail": // a big fluffy tail behind (on the body); color2 = the tip
      add(grp, new THREE.BoxGeometry(0.7, 0.7, 1.4), m, [0, 2.3, -1.1], [-0.5, 0, 0]);
      add(grp, new THREE.BoxGeometry(0.85, 0.85, 1.2), m, [0, 2.95, -1.9], [-0.9, 0, 0]);
      add(grp, new THREE.BoxGeometry(0.7, 0.7, 0.8), m2, [0, 3.75, -2.35], [-1.1, 0, 0]);
      break;
    case "rainbowHair": { // seven long strands of rainbow colours over the head and down the back (color ignored; color2 = a clip)
      const RB = ["#e8403a", "#f08a30", "#f2d040", "#4cbf5a", "#3a8ae0", "#4a4ab8", "#9a4ac8"];
      RB.forEach((c, k) => {
        const mm = new THREE.MeshStandardMaterial({ color: c, roughness: 0.6, emissive: new THREE.Color(c), emissiveIntensity: 0.25 });
        const x = -0.66 + k * 0.22;
        add(grp, box, mm, [x, 1.36, -0.05], [0, 0, 0], [0.22, 0.14, 1.3]);
        add(grp, box, mm, [x, 0.1, -0.68], [0.06, 0, 0], [0.22, 2.6 + (k % 3) * 0.25, 0.16]);
      });
      add(grp, box, m2, [0, 1.0, -0.72], [0, 0, 0], [0.6, 0.18, 0.12]);
      break;
    }
    case "wings": // two big folded bird wings on the back, feather rows; color2 = the feather tips
      for (const s of [-1, 1]) {
        for (let k = 0; k < 4; k++) add(grp, box, k === 3 ? m2 : m, [s * (0.7 + k * 0.38), 3.5 - k * 0.42, -0.72 - k * 0.05], [0.1, s * 0.25, s * (0.5 + k * 0.12)], [0.5, 1.9 - k * 0.25, 0.12]);
      }
      break;
    case "shell": // a turtle shell on the back: a domed box with plates; color2 = the plate rims
      add(grp, box, m, [0, 3.05, -0.95], [0, 0, 0], [2.3, 2.5, 0.9]);
      add(grp, box, m, [0, 3.05, -1.35], [0, 0, 0], [1.7, 1.9, 0.4]);
      for (const [x, y] of [[0, 3.05], [-0.55, 3.7], [0.55, 3.7], [-0.55, 2.4], [0.55, 2.4]]) add(grp, box, m2, [x, y, -1.56], [0, 0, 0.785], [0.5, 0.5, 0.04]);
      break;
    case "catTails": // three thin curling cat tails behind (on the body), fanned out; color2 = the tips
      for (const s of [-1, 0, 1]) {
        let y = 2.25, z = -0.55, a = -0.6;
        for (let k = 0; k < 6; k++) {
          const tip = k === 5;
          add(grp, new THREE.BoxGeometry(0.22, 0.22, 0.62), tip ? m2 : m, [s * (0.25 + k * 0.16), y, z], [a, s * 0.35, 0]);
          y += Math.sin(-a) * 0.55; z -= Math.cos(a) * 0.5; a -= 0.32;
        }
      }
      break;
    case "beard": // a long white beard from the cheeks down over the chest (head space; the chin is at y 0); color2 = moustache
      add(grp, new THREE.BoxGeometry(1.0, 0.5, 0.2), m, [0, 0.12, 0.58]);
      add(grp, new THREE.BoxGeometry(0.8, 0.6, 0.2), m, [0, -0.35, 0.6]);
      add(grp, new THREE.BoxGeometry(0.5, 0.5, 0.18), m, [0, -0.85, 0.62]);
      for (const sx of [-1, 1]) add(grp, new THREE.BoxGeometry(0.34, 0.1, 0.06), new THREE.MeshStandardMaterial({ color: a.color2 ?? a.color, roughness: 0.6 }), [sx * 0.17, 0.42, 0.67], [0, 0, sx * -0.25]);
      break;
    case "obi": // a wide sash round the waist of a yukata or hakama, with a bow at the back; color2 = the cord
      add(grp, new THREE.BoxGeometry(2.06, 0.55, 1.06), m, [0, 2.45, 0]);
      add(grp, new THREE.BoxGeometry(2.08, 0.08, 1.08), m2, [0, 2.45, 0]);
      add(grp, new THREE.BoxGeometry(1.1, 0.5, 0.3), m, [0, 2.55, -0.65]);
      add(grp, new THREE.BoxGeometry(0.35, 0.8, 0.25), m, [0, 2.35, -0.7]);
      break;
    case "scarf":
      add(grp, new THREE.BoxGeometry(2.1, 0.32, 1.12), m, [0, 3.92, 0]);
      add(grp, new THREE.BoxGeometry(0.34, 0.9, 0.14), m, [0.4, 3.4, 0.58], [0, 0, 0.08]);
      add(grp, new THREE.BoxGeometry(0.34, 0.12, 0.15), m2, [0.43, 3.05, 0.59]);
      break;
  }
  grp.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).castShadow = true; });
  return grp;
};
