// Cuerda · THE WORLD (metres): a red-rock gorge (layered walls, a river far below, mesas), a county fair on the left cliff
// (striped tents, bunting, the prize banner and table, the crowd's ground), two tightropes across, the flying hat and the splash.
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat, mountLight, palette, paintedSky, fog } from "../../kit/light";
import { paintedWood } from "../../kit/painted_wood";
import { inkOutline, INK } from "../../kit/ink";
import { applySiteLight } from "../../kit/character/paint";
import { EDGE, POST, KZ, CZ, RIVER, D_SCALE, ropeY, hatPos, champX, lin } from "./layout";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const ol = (o: THREE.Object3D, w = 0.012) => inkOutline(o, { width: w, min: 1.5, max: 4.5 });

/** the rock strata: wavy horizontal bands of red, orange, cream and purple */
const strataTex = (seed: number) => { const t = cv(512, 1024, (g) => {
  const cols = ["#c0472a", "#e0753a", "#f2a65a", "#b23a2c", "#d8603a", "#f6c88a", "#9a3a3e", "#e88a48", "#c85a34", "#f0b070"];
  let y = 0, i = 0; while (y < 1024) { const h = 18 + 70 * hash(i + seed, 2); g.fillStyle = cols[(i + seed) % cols.length];
    g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= 512; x += 32) g.lineTo(x, y + 6 * Math.sin(x * 0.02 + i)); g.lineTo(512, y + h + 8); g.lineTo(0, y + h + 8); g.fill(); y += h; i++; }
  for (let k = 0; k < 900; k++) { g.fillStyle = `rgba(${hash(k, 3) > 0.5 ? "255,230,200" : "90,30,20"},${0.08 + 0.1 * hash(k, 4)})`; g.fillRect(hash(k) * 512, hash(k, 2) * 1024, 2 + 30 * hash(k, 5), 2 + 3 * hash(k, 6)); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
const sandTex = () => { const t = cv(512, 512, (g) => { g.fillStyle = "#e9b47a"; g.fillRect(0, 0, 512, 512);
  for (let k = 0; k < 2500; k++) { g.fillStyle = hash(k, 3) > 0.5 ? "rgba(255,225,180,0.35)" : "rgba(170,90,50,0.25)"; g.fillRect(hash(k) * 512, hash(k, 2) * 512, 2 + 4 * hash(k, 4), 2 + 3 * hash(k, 5)); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(30, 30); return t; };
const stripeTex = (a: string, b: string, n = 8) => cv(256, 64, (g) => { for (let i = 0; i < n; i++) { g.fillStyle = i % 2 ? b : a; g.fillRect(i * 256 / n, 0, 256 / n + 1, 64); } });

export type Props = { hat?: boolean };

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.05;
  const P = palette("#fff0dc", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.55, 0.62, 0.55], strength: 3.4, fill: 1.3, warm: "#ffd9a8", soft: 1.4, skyCol: "#bcd4f6", groundCol: "#f0b880", map: 4096 });
  P.skyTop.set("#2f7ce6"); P.horizon.set("#cfe2f6");
  paintedSky(scene, P, L.sunDir, { halo: 0.9 }); fog(scene, P, 70, 700);
  const root = new THREE.Group(); scene.add(root);
  const wood = paintedWood({ base: "#9a6c40", width: 0.2, len: 2.2, metres: 2, grain: 1, variation: 0.14, nails: true });
  const sand = new THREE.MeshStandardMaterial({ map: sandTex(), roughness: 0.95 });
  const strata = [0, 3, 6].map((s) => { const m = new THREE.MeshStandardMaterial({ map: strataTex(s), roughness: 0.9 }); m.map!.repeat.set(3, 1); return m; });
  const rockTop = mt("#e2a46a");

  // ===================== THE GORGE =====================
  const G = new THREE.Group(); root.add(G);
  const slab = (x0: number, x1: number, y0: number, y1: number, z0: number, z1: number, s: number) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), [strata[s], strata[s], y1 >= -0.01 ? sand : rockTop, rockTop, strata[s], strata[s]]);
    m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); m.castShadow = m.receiveShadow = true; G.add(m); return m; };
  for (const side of [-1, 1]) for (let zi = -16; zi < 16; zi++) { const z0 = zi * 10, z1 = z0 + 10, j = hash(zi + 40, side + 3);
    const e0 = EDGE + (Math.abs(zi) < 1 ? 0 : 1.5 * j), far = 90;
    const t1 = side < 0 ? [-far, -e0] : [e0, far];
    slab(t1[0], t1[1], -14, 0, z0, z1, (zi + 16) % 3);                                                         // upper tier (the cliff top)
    const e1 = e0 + 1.2 + 2.5 * hash(zi, 7); slab(side < 0 ? -far : e1 - 0.0 - 1.2, side < 0 ? -e1 + 1.2 : far, -28, -14, z0, z1, (zi + 17) % 3);
    const e2 = e0 - 1.0 + 2.0 * hash(zi, 9); slab(side < 0 ? -far : e2, side < 0 ? -e2 : far, RIVER - 2, -28, z0, z1, (zi + 18) % 3); }
  // mesas in the distance
  for (let i = 0; i < 9; i++) { const x = -150 + 300 * hash(i, 11), z = -260 - 140 * hash(i, 12), w = 30 + 50 * hash(i, 13), h = 25 + 35 * hash(i, 14);
    slab(x - w / 2, x + w / 2, -20, h - 20, z - 15, z + 15, i % 3); }
  for (const side of [-1, 1]) for (let i = 0; i < 6; i++) slab(side * (EDGE + 4 + i * 2), side * (EDGE + 4 + i * 2) + side * 1.6, 0, 1.2 + 2 * hash(i, 15), 120 - 40 * hash(i, side + 20), 126 - 40 * hash(i, side + 20), i % 3);
  // the river and its foam
  const river = new THREE.Mesh(new THREE.PlaneGeometry(40, 400), new THREE.MeshStandardMaterial({ color: "#2f8fc8", roughness: 0.2, metalness: 0.1 })); river.rotation.x = -Math.PI / 2; river.position.set(0, RIVER, 0); root.add(river);
  const foamM = new THREE.MeshBasicMaterial({ color: "#e8f6ff", transparent: true, opacity: 0.7 });
  const foams: THREE.Mesh[] = []; for (let i = 0; i < 40; i++) { const f = new THREE.Mesh(new THREE.PlaneGeometry(0.4 + 1.5 * hash(i, 2), 3 + 5 * hash(i, 3)), foamM); f.rotation.x = -Math.PI / 2; f.position.set(-4 + 8 * hash(i, 4), RIVER + 0.02, -150 + 300 * hash(i, 5)); root.add(f); foams.push(f); }

  // ===================== ON THE CLIFFS: rocks, cacti, posts, the ropes =====================
  const B = new Builder();
  for (let i = 0; i < 70; i++) { const side = hash(i, 21) > 0.5 ? 1 : -1, x = side * (EDGE + 1 + 30 * hash(i, 22)), z = -40 + 80 * hash(i, 23), s = 0.15 + 0.5 * hash(i, 24);
    if (Math.abs(z) < 3 && Math.abs(x) < 16) continue; B.put(new THREE.IcosahedronGeometry(1, 0), mt(hash(i, 25) > 0.5 ? "#c8703a" : "#a8583a"), [x, s * 0.4, z], [hash(i) * 3, hash(i, 2) * 3, 0], [s * 1.4, s, s]); }
  for (let i = 0; i < 16; i++) { const side = hash(i, 31) > 0.4 ? 1 : -1, x = side * (EDGE + 6 + 25 * hash(i, 32)), z = -30 + 60 * hash(i, 33), h = 1.2 + 1.6 * hash(i, 34);
    if (side < 0 && x > -20 && z > -8 && z < 10) continue;
    B.cyl(0.18, h, mt("#3f8a4a"), x, h / 2, z, [0, 0, 0], 10); B.cyl(0.12, 0.7, mt("#3f8a4a"), x + 0.32, h * 0.6, z, [0, 0, 0], 8); B.cyl(0.12, 0.5, mt("#3f8a4a"), x - 0.3, h * 0.5, z, [0, 0, 0], 8); }
  for (const s of [-1, 1]) for (const z of [KZ, CZ]) { B.cyl(0.12, 1.5, wood, s * POST, 0.75, z, [0, 0, 0], 10); B.cyl(0.16, 0.12, mt("#6a4a2a"), s * POST, 1.5, z, [0, 0, 0], 10); }
  const cliffs = B.done(); root.add(cliffs); ol(cliffs);
  const ropeM = mt("#d9c49a");
  for (const z of [KZ, CZ]) { const pts: THREE.Vector3[] = []; for (let k = 0; k <= 40; k++) { const x = -POST + 2 * POST * k / 40; pts.push(new THREE.Vector3(x, ropeY(x) - 0.02, z)); }
    const r = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 80, 0.025, 6), ropeM); r.castShadow = true; root.add(r);
    for (const s of [-1, 1]) { const g = new THREE.Mesh(new THREE.TubeGeometry(new THREE.LineCurve3(new THREE.Vector3(s * POST, 1.45, z), new THREE.Vector3(s * (POST - 0.3), -0.02, z)), 4, 0.02, 6), ropeM); root.add(g); } }

  // ===================== THE FAIR (left cliff) =====================
  const FB = new Builder();
  const tentT = [stripeTex("#d8352a", "#f6efe2"), stripeTex("#2f6ab0", "#f6efe2"), stripeTex("#e8a52a", "#f6efe2")];
  const tents: [number, number, number][] = [[-16, -6, 0], [-20, 2, 1], [-17, 9, 2], [-24, -3, 0], [-13.5, -11, 1]];
  for (const [x, z, k] of tents) { const m = new THREE.MeshStandardMaterial({ map: tentT[k], roughness: 0.8 });
    FB.put(new THREE.CylinderGeometry(1.9, 1.9, 2.2, 16, 1, true), m, [x, 1.1, z]); FB.put(new THREE.ConeGeometry(2.3, 1.8, 16), m, [x, 3.1, z]); FB.cyl(0.04, 0.6, mt("#5a3a22"), x, 4.2, z, [0, 0, 0], 6); }
  // the prize table with the money bag and coin stacks
  FB.box(1.6, 0.08, 0.8, wood, -10.3, 0.82, 4.7, 0.01); for (const sx of [-1, 1]) for (const sz of [-1, 1]) FB.box(0.07, 0.8, 0.07, wood, -10.3 + sx * 0.7, 0.4, 4.7 + sz * 0.32, 0);
  FB.ball(0.24, mt("#c9a46a"), -10.45, 1.08, 4.7, [1, 1.1, 1]); FB.cyl(0.06, 0.12, mt("#8a5a2a"), -10.45, 1.36, 4.7, [0, 0, 0], 8);
  for (let i = 0; i < 4; i++) FB.cyl(0.07, 0.05 + 0.04 * i, mt("#ffcf3a", 0.6), -10.0 + 0.16 * i, 0.88 + 0.025 * i, 4.6, [0, 0, 0], 14);
  for (const z of [3.6, 5.8]) FB.cyl(0.06, 3.0, wood, -10.6, 1.5, z, [0, 0, 0], 8);
  // the bunting poles along the edge
  for (const z of [-5, 5]) FB.cyl(0.07, 3.2, wood, -POST - 0.4, 1.6, z, [0, 0, 0], 8);
  const fair = FB.done(); root.add(fair); ol(fair);
  const banner = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.95), new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.85, map: cv(768, 304, (g) => {
    g.fillStyle = "#f6ead0"; g.fillRect(0, 0, 768, 304); g.strokeStyle = "#b8352a"; g.lineWidth = 22; g.strokeRect(11, 11, 746, 282);
    g.textAlign = "center"; g.fillStyle = "#2a3a6a"; g.font = "bold 64px serif"; g.fillText("GRAND GORGE RACE", 384, 104);
    g.fillStyle = "#b8352a"; g.font = "bold 120px serif"; g.fillText("$500", 384, 232); g.fillStyle = "#2a3a6a"; g.font = "bold 34px serif"; g.fillText("FIRST ACROSS WINS", 384, 280); }) }));
  banner.position.set(-10.6, 2.45, 4.7); banner.rotation.y = Math.PI / 2; root.add(banner);
  // bunting: little triangle flags on a string that flap (and snap in the gust)
  const flags: THREE.Mesh[] = []; const flagGeo = new THREE.BufferGeometry(); flagGeo.setAttribute("position", new THREE.Float32BufferAttribute([0, 0, -0.16, 0, 0, 0.16, 0, -0.38, 0], 3)); flagGeo.computeVertexNormals();
  const flagCols = ["#d8352a", "#f2c230", "#2f6ab0", "#f6efe2", "#3f9a4a"];
  for (let i = 0; i < 22; i++) { const z = -5 + 10 * (i + 0.5) / 22, y = 3.1 - 0.5 * Math.sin(Math.PI * (i + 0.5) / 22);
    const f = new THREE.Mesh(flagGeo, new THREE.MeshStandardMaterial({ color: flagCols[i % 5], side: THREE.DoubleSide, roughness: 0.8 })); f.position.set(-POST - 0.4, y, z); f.userData.k = i; root.add(f); flags.push(f); }
  // the hat the wind takes
  const hat = new THREE.Group(); { const brim = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.02, 20), mt("#e2c27a")); const crown = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.17, 0.16, 16), mt("#e2c27a")); crown.position.y = 0.08;
    const band = new THREE.Mesh(new THREE.CylinderGeometry(0.172, 0.172, 0.04, 16), mt("#8a3a2a")); band.position.y = 0.03; hat.add(brim, crown, band); ol(hat, 0.01); } root.add(hat);
  // the splash in the river
  const drops: THREE.Mesh[] = []; const dropM = new THREE.MeshBasicMaterial({ color: "#f2fbff" });
  for (let i = 0; i < 70; i++) { const d = new THREE.Mesh(new THREE.SphereGeometry(0.12 + 0.2 * hash(i, 41), 8, 6), dropM); root.add(d); drops.push(d); }
  const ring = new THREE.Mesh(new THREE.RingGeometry(0.8, 1.2, 40), new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.8, side: THREE.DoubleSide })); ring.rotation.x = -Math.PI / 2; root.add(ring);
  // dust streaks in the gust
  const streaks: THREE.Mesh[] = []; const streakM = new THREE.MeshBasicMaterial({ color: "#fff2dc", transparent: true, opacity: 0.55, depthWrite: false });
  for (let i = 0; i < 40; i++) { const s = new THREE.Mesh(new THREE.PlaneGeometry(1.6 + 2 * hash(i, 51), 0.03), streakM); root.add(s); streaks.push(s); }

  root.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).receiveShadow = true; });
  INK.color.set("#2a160e");
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);

  const update = (F: number, cam: THREE.PerspectiveCamera) => {
    const t = 3 + F / 30, gust = lin(F, 1010, 1030) * (1 - lin(F, 1100, 1140));
    flags.forEach((f) => { const k = f.userData.k as number; f.rotation.set(0, 0.3 * Math.sin(t * 2 + k) + gust * (1.2 + 0.3 * Math.sin(t * 14 + k)), 0.15 * Math.sin(t * 3 + k * 0.7) + gust * 0.9); });
    foams.forEach((f, i) => { f.position.z = -150 + ((300 * hash(i, 5) + t * 4) % 300); });
    const hp = hatPos(F); hat.visible = F >= 1040 && F < 1110; hat.position.set(...hp); hat.rotation.set(t * 5, t * 3, t * 4);
    const sp = (F - 1268) / 30, sx = champX(1214); ring.visible = F >= 1268 && F < 1330; ring.position.set(sx, RIVER + 0.05, CZ); ring.scale.setScalar(1 + 6 * Math.max(0, sp)); (ring.material as THREE.MeshBasicMaterial).opacity = 0.8 * (1 - lin(F, 1268, 1330));
    drops.forEach((d, i) => { d.visible = F >= 1268 && F < 1320; const a = hash(i, 42) * Math.PI * 2, v = 3 + 6 * hash(i, 43), u = 8 + 10 * hash(i, 44);
      d.position.set(sx + Math.cos(a) * v * sp, RIVER + u * sp - 9.8 * sp * sp, CZ + Math.sin(a) * v * sp); });
    streaks.forEach((s, i) => { s.visible = gust > 0.05; const ph = (t * 1.6 + hash(i, 52)) % 1; s.position.set(-14 + 22 * ph, 0.4 + 3.6 * hash(i, 53), -3 + 9 * hash(i, 54)); s.lookAt(cam.position); s.rotation.z = 0; });
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 16, 8); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#5a3a6e", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D) => applySiteLight(group, { color: "#fff0d8", ambient: "#c4b0d8" }),
  };
};
