// Real · a "near-real" outdoor kit for the Ricks-Clips-line shorts (photo HDRI sky, textured grass with instanced blades that sway,
// leafy trees made of hundreds of outward-facing leaf cards, asphalt with markings, fields, fences, power poles).
//   const N = nature(root);  await N.load(scene, gl, sunDir)  (inside delayRender);  every frame N.update(t)
import * as THREE from "three";
import { staticFile } from "remotion";
import { setSky } from "../../kit/light";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
export const pm = (c: string, rough = 0.85, metal = 0, emissive?: string, e = 1) => { const k = `${c}|${rough}|${metal}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = new THREE.MeshStandardMaterial({ color: c, roughness: rough, metalness: metal, ...(emissive ? { emissive, emissiveIntensity: e } : {}) }); MATS.set(k, m); } return m; };
export const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
export const canvasTex = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void, srgb = true) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };

export const asphaltTex = () => canvasTex(1024, 1024, (g) => { g.fillStyle = "#4a4a4e"; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 26000; i++) { const v = 50 + 70 * hash(i, 3); g.fillStyle = `rgba(${v},${v},${v + 4},${0.35 + 0.4 * hash(i, 4)})`; g.fillRect(1024 * hash(i, 1), 1024 * hash(i, 2), 1 + 2 * hash(i, 5), 1 + 2 * hash(i, 6)); }
  for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(30,30,34,${0.08 + 0.1 * hash(i, 9)})`; g.beginPath(); g.ellipse(1024 * hash(i, 7), 1024 * hash(i, 8), 60 + 140 * hash(i, 10), 30 + 60 * hash(i, 11), 0, 0, 7); g.fill(); }
  g.strokeStyle = "rgba(25,25,28,0.55)"; g.lineWidth = 2; for (let i = 0; i < 9; i++) { g.beginPath(); let x = 1024 * hash(i, 12), y = 1024 * hash(i, 13); g.moveTo(x, y); for (let k = 0; k < 8; k++) { x += 40 * (hash(i * 9 + k, 14) - 0.5); y += 30 + 20 * hash(i * 9 + k, 15); g.lineTo(x, y); } g.stroke(); } });
const barkTex = () => canvasTex(256, 512, (g) => { g.fillStyle = "#5a4634"; g.fillRect(0, 0, 256, 512); for (let i = 0; i < 90; i++) { const x = 256 * hash(i, 21); g.strokeStyle = `rgba(${30 + 40 * hash(i, 22)},${22 + 30 * hash(i, 22)},16,0.7)`; g.lineWidth = 2 + 5 * hash(i, 23);
  g.beginPath(); g.moveTo(x, 0); for (let y = 0; y <= 512; y += 32) g.lineTo(x + 8 * Math.sin(y * 0.05 + i), y); g.stroke(); } for (let i = 0; i < 400; i++) { g.fillStyle = `rgba(140,120,96,${0.15 * hash(i, 24)})`; g.fillRect(256 * hash(i, 25), 512 * hash(i, 26), 3, 6); } });
const leafTex = () => canvasTex(256, 256, (g) => { g.clearRect(0, 0, 256, 256);
  for (let i = 0; i < 70; i++) { const a = hash(i, 31) * 6.28, r = 105 * Math.sqrt(hash(i, 32)), x = 128 + r * Math.cos(a), y = 128 + r * Math.sin(a), s = 13 + 11 * hash(i, 33), l = 0.25 + 0.35 * hash(i, 34) + 0.25 * (1 - y / 256);
    g.fillStyle = `hsl(${88 + 30 * hash(i, 35)}, ${45 + 20 * hash(i, 36)}%, ${100 * l * 0.62}%)`; g.save(); g.translate(x, y); g.rotate(hash(i, 37) * 6.28); g.beginPath(); g.ellipse(0, 0, s, s * 0.55, 0, 0, 7); g.fill();
    g.strokeStyle = "rgba(20,40,10,0.35)"; g.lineWidth = 1.2; g.beginPath(); g.moveTo(-s, 0); g.lineTo(s, 0); g.stroke(); g.restore(); } });
const fieldTex = (a: string, b: string) => canvasTex(512, 512, (g) => { g.fillStyle = a; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 32; i++) { g.fillStyle = b; g.globalAlpha = 0.35 + 0.2 * hash(i, 41); g.fillRect(0, i * 16, 512, 7); } g.globalAlpha = 1;
  for (let i = 0; i < 5000; i++) { g.fillStyle = `rgba(${hash(i, 42) > 0.5 ? "255,240,180" : "60,70,20"},0.18)`; g.fillRect(512 * hash(i, 43), 512 * hash(i, 44), 2, 2); } });

/** grass blades: one InstancedMesh, swaying with a time uniform */
const grassBlades = (root: THREE.Object3D, spots: { x0: number; x1: number; z0: number; z1: number; n: number }[]) => {
  const g = new THREE.BufferGeometry(), W = 0.05, H = 1;
  const pos = [-W / 2, 0, 0, W / 2, 0, 0, -W * 0.35, H * 0.45, 0.01, W * 0.35, H * 0.45, 0.01, 0, H, 0.04], col = [0.28, 0.4, 0.12, 0.28, 0.4, 0.12, 0.55, 0.72, 0.28, 0.55, 0.72, 0.28, 0.82, 0.9, 0.45];
  g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); g.setIndex([0, 1, 2, 1, 3, 2, 2, 3, 4]); g.computeVertexNormals();
  const total = spots.reduce((a, s) => a + s.n, 0), U = { value: 0 };
  const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85, side: THREE.DoubleSide });
  mat.onBeforeCompile = (sh) => { sh.uniforms.uT = U; sh.vertexShader = "uniform float uT;\n" + sh.vertexShader.replace("#include <begin_vertex>", `#include <begin_vertex>
    vec4 wp = instanceMatrix * vec4(0.0,0.0,0.0,1.0); float sway = sin(uT*1.7 + wp.x*0.35 + wp.z*0.5) * 0.12 + sin(uT*3.1 + wp.x*1.3) * 0.04; transformed.x += sway * position.y * position.y; transformed.z += sway * 0.5 * position.y;`);
    sh.vertexShader = sh.vertexShader.replace("#include <beginnormal_vertex>", "vec3 objectNormal = vec3(0.0, 1.0, 0.0);"); };
  const im = new THREE.InstancedMesh(g, mat, total); const m = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color(); let k = 0;
  for (const s of spots) for (let i = 0; i < s.n; i++, k++) { const x = s.x0 + (s.x1 - s.x0) * hash(k, 51), z = s.z0 + (s.z1 - s.z0) * hash(k, 52), h = 0.12 + 0.28 * hash(k, 53) ** 1.5;
    q.setFromEuler(new THREE.Euler((hash(k, 55) - 0.5) * 0.5, hash(k, 54) * 6.28, (hash(k, 56) - 0.5) * 0.5)); m.compose(new THREE.Vector3(x, 0, z), q, new THREE.Vector3(1 + hash(k, 57), h, 1)); im.setMatrixAt(k, m);
    c.setHSL(0.22 + 0.06 * hash(k, 58), 0.45 + 0.2 * hash(k, 59), 0.75 + 0.35 * hash(k, 60)); im.setColorAt(k, c); }
  im.receiveShadow = true; im.frustumCulled = false; root.add(im); return U;
};

export type TreeSpec = { x: number; z: number; h: number; seed: number; spread?: number };
export function nature(root: THREE.Object3D, o: { grass: { x0: number; x1: number; z0: number; z1: number; n: number }[]; trees: TreeSpec[]; fields?: boolean; poles?: { z: number; x0: number; x1: number }; fences?: number[] }) {
  // ground: grass photo texture
  const gT = new THREE.TextureLoader().load(staticFile("real/grass.jpg")); gT.colorSpace = THREE.SRGBColorSpace; gT.wrapS = gT.wrapT = THREE.RepeatWrapping; gT.repeat.set(500, 500); gT.anisotropy = 16;
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(3000, 3000), new THREE.MeshStandardMaterial({ map: gT, color: "#b8c890", roughness: 0.95 })); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; root.add(ground);
  if (o.fields) { const fa = fieldTex("#c8b060", "#a89040"), fb = fieldTex("#7a9a40", "#5a7a30"); fa.repeat.set(6, 3); fb.repeat.set(6, 3);
    for (const [z, t] of [[-120, fa], [130, fb], [-320, fb], [320, fa]] as [number, THREE.Texture][]) { const f = new THREE.Mesh(new THREE.PlaneGeometry(3000, 180), new THREE.MeshStandardMaterial({ map: t, roughness: 1 })); f.rotation.x = -Math.PI / 2; f.position.set(0, 0.01, z); f.receiveShadow = true; root.add(f); } }
  const U = grassBlades(root, o.grass);
  // trees: bark trunk + branches, leaf cards facing outward from each clump
  const barkT = barkTex(), bark = new THREE.MeshStandardMaterial({ map: barkT, roughness: 0.95 }), leafM = new THREE.MeshStandardMaterial({ map: leafTex(), alphaTest: 0.45, side: THREE.DoubleSide, roughness: 0.8, color: "#d8e8c0" });
  const cards: THREE.Matrix4[] = [], cardCol: THREE.Color[] = [];
  for (const T of o.trees) { const s = T.seed, H = T.h, tr = new THREE.Group(); tr.position.set(T.x, 0, T.z); root.add(tr);
    const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.035 * H, 0.06 * H, H * 0.55, 10), bark); trunk.position.y = H * 0.275; tr.add(trunk);
    const clumps: THREE.Vector3[] = [new THREE.Vector3(0, H * 0.82, 0)];
    for (let b = 0; b < 6; b++) { const a = (b / 6) * 6.28 + hash(s, b) * 0.8, up = 0.5 + 0.35 * hash(s, b + 7), L = H * (0.28 + 0.12 * hash(s, b + 9)) * (T.spread ?? 1);
      const from = new THREE.Vector3(0, H * (0.42 + 0.12 * hash(s, b + 11)), 0), dir = new THREE.Vector3(Math.cos(a) * (1 - up), up, Math.sin(a) * (1 - up)).normalize(), to = from.clone().addScaledVector(dir, L);
      const br = new THREE.Mesh(new THREE.CylinderGeometry(0.012 * H, 0.03 * H, L, 7), bark); br.position.copy(from.clone().add(to).multiplyScalar(0.5)); br.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir); tr.add(br);
      clumps.push(to); }
    tr.traverse((m) => { (m as THREE.Mesh).castShadow = true; (m as THREE.Mesh).receiveShadow = true; });
    const center = new THREE.Vector3(0, H * 0.72, 0);
    clumps.forEach((c, ci) => { const R = H * (ci === 0 ? 0.3 : 0.22); for (let i = 0; i < 70; i++) { const k = s * 1000 + ci * 100 + i;
      const d = new THREE.Vector3(hash(k, 61) - 0.5, hash(k, 62) - 0.35, hash(k, 63) - 0.5).normalize(), p = c.clone().addScaledVector(d, R * (0.55 + 0.45 * hash(k, 64)));
      const n = p.clone().sub(center).normalize(), q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, 1), n); q.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), hash(k, 65) * 6.28));
      const sc = H * (0.13 + 0.06 * hash(k, 66)); cards.push(new THREE.Matrix4().compose(p.add(tr.position), q, new THREE.Vector3(sc, sc, sc)));
      cardCol.push(new THREE.Color().setHSL(0.24 + 0.05 * hash(k, 67), 0.5, 0.42 + 0.2 * (p.y - T.h * 0.5) / T.h + 0.1 * hash(k, 68))); } }); }
  const leaves = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), leafM, Math.max(1, cards.length)); cards.forEach((m, i) => { leaves.setMatrixAt(i, m); leaves.setColorAt(i, cardCol[i]); });
  leaves.castShadow = true; leaves.receiveShadow = true; leaves.count = cards.length; root.add(leaves);
  // fences (posts + 3 wires) and power poles
  const wood = new THREE.MeshStandardMaterial({ color: "#7a6450", roughness: 0.95, map: barkT });
  for (const fz of o.fences ?? []) { const n = 260, posts = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.05, 0.06, 1.2, 6), wood, n); const m = new THREE.Matrix4();
    for (let i = 0; i < n; i++) { m.compose(new THREE.Vector3(-390 + i * 3, 0.6, fz + 0.05 * Math.sin(i)), new THREE.Quaternion().setFromEuler(new THREE.Euler(0.04 * (hash(i, 71) - 0.5), 0, 0.06 * (hash(i, 72) - 0.5))), new THREE.Vector3(1, 1, 1)); posts.setMatrixAt(i, m); }
    posts.castShadow = true; root.add(posts); for (const y of [0.45, 0.75, 1.05]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 780, 4), pm("#8a8a8a", 0.5, 0.6)); w.rotation.z = Math.PI / 2; w.position.set(0, y, fz); root.add(w); } }
  if (o.poles) { const P = o.poles; for (let x = P.x0; x <= P.x1; x += 45) { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.16, 9, 8), wood); p.position.set(x, 4.5, P.z); p.castShadow = true; root.add(p);
      const arm = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.12, 2.2), wood); arm.position.set(x, 8.5, P.z); root.add(arm);
      if (x + 45 <= P.x1) for (const dz of [-0.9, 0, 0.9]) { const pts: THREE.Vector3[] = []; for (let i = 0; i <= 12; i++) { const t = i / 12; pts.push(new THREE.Vector3(x + 45 * t, 8.6 - 0.9 * 4 * t * (1 - t), P.z + dz)); }
        root.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, 0.012, 4), pm("#202024", 0.6))); } } }
  return {
    load: async (scene: THREE.Scene, gl: THREE.WebGLRenderer, sunDir: THREE.Vector3) => { await setSky(scene, gl, staticFile("sky/kloppenheim_06_puresky_2k.hdr"), sunDir, { env: 0.75, bg: 1.0, blur: 0, envCap: 3 });
      await new Promise<void>((r) => { if (gT.image) r(); else { const i = setInterval(() => { if (gT.image) { clearInterval(i); r(); } }, 50); } }); },
    update: (t: number) => { U.value = t; },
  };
}

/** a straight road along x: asphalt from z0 to z1, markings drawn as thin planes; returns handles to toggle/extend markings */
export function road(root: THREE.Object3D, z0: number, z1: number) {
  const aT = asphaltTex(); aT.repeat.set(200, (z1 - z0) / 8);
  const a = new THREE.Mesh(new THREE.PlaneGeometry(1600, z1 - z0), new THREE.MeshStandardMaterial({ map: aT, roughness: 0.88, color: "#d0d0d4" })); a.rotation.x = -Math.PI / 2; a.position.set(0, 0.02, (z0 + z1) / 2); a.receiveShadow = true; root.add(a);
  for (const z of [z0 - 0.6, z1 + 0.6]) { const sh = new THREE.Mesh(new THREE.PlaneGeometry(1600, 1.2), pm("#9a8e78", 1)); sh.rotation.x = -Math.PI / 2; sh.position.set(0, 0.015, z); sh.receiveShadow = true; root.add(sh); }
  const line = (z: number, w: number, col: string, dashed = false, x0 = -800, x1 = 800) => { const g = new THREE.Group(); const mat = pm(col, 0.6, 0, col, 0.12);
    if (!dashed) { const m = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, w), mat); m.rotation.x = -Math.PI / 2; m.position.set((x0 + x1) / 2, 0.03, z); m.receiveShadow = true; g.add(m); }
    else { const n = Math.floor((x1 - x0) / 12); const im = new THREE.InstancedMesh(new THREE.PlaneGeometry(3, w), mat, n); const M = new THREE.Matrix4(), q = new THREE.Quaternion().setFromEuler(new THREE.Euler(-Math.PI / 2, 0, 0));
      for (let i = 0; i < n; i++) { M.compose(new THREE.Vector3(x0 + i * 12, 0.03, z), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, M); } im.receiveShadow = true; g.add(im); }
    root.add(g); return g; };
  return { line };
}
