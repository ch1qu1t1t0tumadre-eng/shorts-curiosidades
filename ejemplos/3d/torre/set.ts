// Torre · THE WORLD (m): Paris 1889 at half scale — the iron lattice tower on the Champ de Mars (four curved legs that join into one
// shaft, three platforms), the Seine, Haussmann blocks, trees and lamps, the wind demonstration (a solid board vs a lattice board),
// the riveters' girder, and the restaurant room inside the tower (at RX) whose windows show Paris without the tower.
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat, mountLight, palette, paintedSky, fog } from "../../kit/light";
import { paintedWood } from "../../kit/painted_wood";
import { inkOutline, INK } from "../../kit/ink";
import { applySiteLight } from "../../kit/character/paint";
import { H, halfW, LEGS_TOP, P1, P2, P3, RX, BOARD, GIRDER, D_SCALE, rp, storm, lean, buildH } from "./layout";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const ol = (o: THREE.Object3D, w = 0.012) => inkOutline(o, { width: w, min: 1.5, max: 4.5 });
type V = [number, number, number];

/** a thin box from a to b (a member of the lattice) */
const member = (B: Builder, a: THREE.Vector3, b: THREE.Vector3, t: number, m: THREE.Material) => {
  const d = new THREE.Vector3().subVectors(b, a), L = d.length(), mid = a.clone().add(b).multiplyScalar(0.5);
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()), e = new THREE.Euler().setFromQuaternion(q);
  B.put(new THREE.BoxGeometry(t, L, t), m, [mid.x, mid.y, mid.z], [e.x, e.y, e.z]);
};
const facade = () => { const t = cv(256, 256, (g) => { g.fillStyle = "#e8dcc4"; g.fillRect(0, 0, 256, 256);
  for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) { g.fillStyle = "#3a4a5a"; g.fillRect(18 + c * 60, 16 + r * 62, 30, 42); g.fillStyle = "#2a2a30"; g.fillRect(14 + c * 60, 56 + r * 62, 38, 4); }
  g.fillStyle = "rgba(120,100,80,0.3)"; for (let r = 0; r < 4; r++) g.fillRect(0, 62 * r + 60, 256, 2); });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };

export type Props = { hammer?: V | null; hammerAng?: number; hammerRy?: number; paper?: { p: V; ry: number } | null; sign?: { p: V; ry: number } | null; fork?: V | null };

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.05;
  const P = palette("#fff0dc", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.55, 0.62, 0.5], strength: 3.3, fill: 1.35, warm: "#ffe0b8", soft: 1.4, skyCol: "#c4d8f4", groundCol: "#b8c890", map: 4096 });
  P.skyTop.set("#3a86e4"); P.horizon.set("#dce8f4");
  paintedSky(scene, P, L.sunDir, { halo: 0.9 }); fog(scene, P, 120, 900);
  const root = new THREE.Group(); scene.add(root);
  const wood = paintedWood({ base: "#9a6c40", width: 0.2, len: 2.2, metres: 2, grain: 1, variation: 0.14, nails: true });
  const iron = mt("#7a4a34", 0.25), ironDark = mt("#5e3826", 0.2);
  // the tower's own materials: clipped at the height built so far (the tower grows during the story)
  gl.localClippingEnabled = true;
  const clip = new THREE.Plane(new THREE.Vector3(0, -1, 0), H + 14);
  const tm = (c: string, shine: number) => { const m = worldMat(c, { shine }); m.clippingPlanes = [clip]; m.clipShadows = true; return m; };
  const tIron = tm("#7a4a34", 0.25), tDark = tm("#5e3826", 0.2), tPav = tm("#e8c890", 0);
  const IRON = new THREE.Color("#7a4a34"), DARK = new THREE.Color("#5e3826"), SOOT = new THREE.Color("#1e1a1c");

  // ===================== THE GROUND: Champ de Mars, paths, the Seine =====================
  const grass = mt("#7cb05a"), gravel = mt("#e4d2a8");
  const G = new Builder();
  G.box(700, 0.2, 700, grass, 0, -0.1, 0, 0);
  G.box(46, 0.06, 46, gravel, 0, 0.0, 0, 0); G.box(26, 0.06, 400, gravel, 0, 0.0, 200, 0); G.box(400, 0.06, 12, gravel, 0, 0.0, 40, 0);
  G.box(700, 0.08, 40, mt("#d8c8a8"), 0, 0.02, -62, 0);   // the quay road
  const ground = G.done(false); root.add(ground);
  const seine = new THREE.Mesh(new THREE.PlaneGeometry(700, 50), new THREE.MeshStandardMaterial({ color: "#3e7fa8", roughness: 0.25, metalness: 0.1 })); seine.rotation.x = -Math.PI / 2; seine.position.set(0, 0.05, -105); root.add(seine);
  // Haussmann blocks on both sides of the Champ and across the river
  const fac = facade(), facM = new THREE.MeshStandardMaterial({ map: fac, roughness: 0.85 }), roofM = mt("#5a6878");
  const HB = new Builder();
  const block = (x: number, z: number, w: number, d: number, h: number) => { const m = new THREE.BoxGeometry(w, h, d); const uv = m.attributes.uv as THREE.BufferAttribute;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * Math.max(1, Math.round(w / 8)), uv.getY(i) * Math.max(1, Math.round(h / 8))); HB.put(m, facM, [x, h / 2, z]);
    HB.put(new THREE.BoxGeometry(w + 0.6, 2.2, d + 0.6), roofM, [x, h + 1.1, z]); };
  for (let i = 0; i < 14; i++) { const z = 30 + i * 22, h = 16 + 4 * hash(i); block(-58 - 8 * hash(i, 2), z, 24, 18, h); block(58 + 8 * hash(i, 3), z, 24, 18, h + 2 * hash(i, 4)); }
  for (let i = 0; i < 16; i++) { const x = -200 + i * 26, h = 18 + 6 * hash(i, 5); block(x, -150 - 10 * hash(i, 6), 22, 20, h); }
  const town = HB.done(); root.add(town); ol(town, 0.02);
  // trees and lamps along the Champ
  const TB = new Builder();
  for (let i = 0; i < 40; i++) { const side = i % 2 ? 1 : -1, z = 28 + Math.floor(i / 2) * 9, x = side * (18 + 2 * hash(i));
    TB.cyl(0.25, 3, mt("#6a4a2a"), x, 1.5, z, [0, 0, 0], 8); TB.ball(2.6, mt(hash(i, 2) > 0.5 ? "#5a9a46" : "#4e8a3e"), x, 4.6, z, [1, 0.9, 1]);
    if (i % 3 === 0) { TB.cyl(0.08, 3.6, mt("#2a2a30"), side * 14, 1.8, z + 4, [0, 0, 0], 8); TB.ball(0.3, mt("#fff2c0", 0, "#ffe090", 0.6), side * 14, 3.7, z + 4); } }
  const trees = TB.done(); root.add(trees); ol(trees, 0.015);

  // ===================== THE TOWER =====================
  const T = new Builder(), N = 28;
  const corner = (y: number, sx: number, sz: number, inset: number) => { const w = halfW(y); return new THREE.Vector3(sx * (w - inset), y, sz * (w - inset)); };
  // four legs (up to LEGS_TOP): each leg is a square lattice column that leans in
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]] as [number, number][]) {
    for (let i = 0; i < N; i++) { const y0 = LEGS_TOP * i / N, y1 = LEGS_TOP * (i + 1) / N, lw0 = 0.36 * halfW(y0), lw1 = 0.36 * halfW(y1);
      const pts = (y: number, lw: number) => [corner(y, sx, sz, 0), corner(y, sx, sz, 0).add(new THREE.Vector3(-sx * lw, 0, 0)), corner(y, sx, sz, 0).add(new THREE.Vector3(-sx * lw, 0, -sz * lw)), corner(y, sx, sz, 0).add(new THREE.Vector3(0, 0, -sz * lw))];
      const a = pts(y0, lw0), b = pts(y1, lw1);
      for (let k = 0; k < 4; k++) { member(T, a[k], b[k], 0.55, tIron); member(T, a[k], b[(k + 1) % 4], 0.18, tDark); member(T, a[(k + 1) % 4], b[k], 0.18, tDark); }
      if (i % 2 === 0) for (let k = 0; k < 4; k++) member(T, b[k], b[(k + 1) % 4], 0.22, tIron); } }
  // the upper shaft
  for (let i = 0; i < 34; i++) { const y0 = LEGS_TOP + (H - 6 - LEGS_TOP) * i / 34, y1 = LEGS_TOP + (H - 6 - LEGS_TOP) * (i + 1) / 34;
    const sq = (y: number) => [corner(y, 1, 1, 0), corner(y, -1, 1, 0), corner(y, -1, -1, 0), corner(y, 1, -1, 0)]; const a = sq(y0), b = sq(y1);
    for (let k = 0; k < 4; k++) { member(T, a[k], b[k], 0.4, tIron); member(T, a[k], b[(k + 1) % 4], 0.14, tDark); member(T, a[(k + 1) % 4], b[k], 0.14, tDark); if (i % 2 === 0) member(T, b[k], b[(k + 1) % 4], 0.16, tIron); } }
  // the base arches between the legs
  for (let s = 0; s < 4; s++) { const ang = s * Math.PI / 2; T.at([0, 0, 0], [0, ang, 0], 1, () => { for (let k = 0; k < 20; k++) { const a0 = Math.PI * k / 20, a1 = Math.PI * (k + 1) / 20, r = halfW(0) * 0.66;
      member(T, new THREE.Vector3(r * Math.cos(a0), 6 + 14 * Math.sin(a0), halfW(10) - 1), new THREE.Vector3(r * Math.cos(a1), 6 + 14 * Math.sin(a1), halfW(10) - 1), 0.5, tIron); } }); }
  // the platforms
  for (const [y, w] of [[P1, halfW(P1) + 1.8], [P2, halfW(P2) + 1.2], [P3, halfW(P3) + 0.8]] as [number, number][]) {
    const band = y > 100 ? w : 0.42 * w, c = w - band / 2;   // a square frame with an open middle (you can look up through it)
    for (const [sx, sz, bw, bd] of [[0, c, 2 * w, band], [0, -c, 2 * w, band], [c, 0, band, 2 * w - 2 * band], [-c, 0, band, 2 * w - 2 * band]] as [number, number, number, number][]) {
      if (y > 100 && sx === 0 && sz < 0) continue;
      T.box(bw, 1.6, bd, tDark, sx, y, y > 100 ? 0 : sz, 0.05); T.box(bw + 0.2, 0.3, bd + 0.2, tIron, sx, y + 0.95, y > 100 ? 0 : sz, 0.02); if (y > 100) break; }
    for (let k = -1; k <= 1; k += 2) { T.box(2 * w, 1.0, 0.12, tIron, 0, y + 1.5, k * w, 0); T.box(0.12, 1.0, 2 * w, tIron, k * w, y + 1.5, 0, 0); } }
  T.box(3.2, 4, 3.2, tIron, 0, H - 4, 0, 0.05); T.cyl(0.25, 8, tIron, 0, H + 2, 0, [0, 0, 0], 8);
  // the restaurant pavilions on the first platform
  for (const [x, z] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) T.box(x ? 3 : 2 * halfW(P1) - 4, 4, z ? 3 : 2 * halfW(P1) - 4, tPav, x * (halfW(P1) - 1), P1 + 2.8, z * (halfW(P1) - 1), 0.05);
  const tower = T.done(); const towerG = new THREE.Group(); towerG.add(tower); root.add(towerG); ol(tower, 0.02);

  // ===================== the wind demonstration (on the Champ) and the riveters' girder (high up) =====================
  const [bx, bz] = BOARD;
  const solid = new THREE.Group(); solid.position.set(bx, 0, bz - 1.9); root.add(solid);
  { const SB = new Builder(); SB.box(0.12, 2.6, 2.6, wood, 0, 1.3, 0, 0.02); const s = SB.done(); solid.add(s); ol(s); }
  const lattice = new THREE.Group(); lattice.position.set(bx, 0, bz + 1.9); root.add(lattice);
  { const LB = new Builder(); for (let i = 0; i <= 4; i++) { LB.box(0.08, 2.6, 0.08, iron, 0, 1.3, -1.3 + 0.65 * i, 0); LB.box(0.08, 0.08, 2.6, iron, 0, 0.05 + 0.65 * i, 0, 0); }
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { member(LB, new THREE.Vector3(0, 0.05 + 0.65 * j, -1.3 + 0.65 * i), new THREE.Vector3(0, 0.7 + 0.65 * j, -0.65 + 0.65 * i), 0.05, ironDark); member(LB, new THREE.Vector3(0, 0.7 + 0.65 * j, -1.3 + 0.65 * i), new THREE.Vector3(0, 0.05 + 0.65 * j, -0.65 + 0.65 * i), 0.05, ironDark); }
    const l = LB.done(); lattice.add(l); ol(l); }
  { const FB = new Builder(); for (const z of [bz - 1.9, bz + 1.9]) { FB.box(1.4, 0.1, 0.14, wood, bx, 0.05, z - 1.1, 0); FB.box(1.4, 0.1, 0.14, wood, bx, 0.05, z + 1.1, 0); } const f = FB.done(); root.add(f); ol(f); }
  const gust: THREE.Mesh[] = []; const gm = new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.7, depthWrite: false });
  for (let i = 0; i < 70; i++) { const s = new THREE.Mesh(new THREE.PlaneGeometry(1.4 + 1.6 * hash(i, 81), 0.05), gm); root.add(s); gust.push(s); }
  const rain: THREE.Mesh[] = []; const rm = new THREE.MeshBasicMaterial({ color: "#d8e8ff", transparent: true, opacity: 0.55, depthWrite: false });
  for (let i = 0; i < 160; i++) { const s = new THREE.Mesh(new THREE.PlaneGeometry(0.03, 1.2), rm); root.add(s); rain.push(s); }
  const [gx, gy, gz] = GIRDER;
  const GB = new Builder(); GB.box(14, 0.35, 0.5, iron, gx, gy - 0.18, gz, 0.02); for (let i = 0; i < 12; i++) GB.ball(0.07, ironDark, gx - 6.5 + i * 1.18, gy + 0.02, gz + 0.26);
  const gir = GB.done(); root.add(gir); ol(gir); gir.visible = false;

  // ===================== the restaurant room (inside the tower, at RX) =====================
  const RB = new Builder(), [rx, rz] = RX;
  RB.box(14, 0.2, 10, mt("#8a5a3a"), rx, -0.1, rz, 0); RB.box(14, 0.8, 0.3, mt("#c8a46a"), rx, 0.4, rz - 5, 0); RB.box(14, 0.7, 0.3, mt("#c8a46a"), rx, 3.65, rz - 5, 0); RB.box(0.3, 4, 10, mt("#c8a46a"), rx - 7, 2, rz, 0); RB.box(0.3, 4, 10, mt("#c8a46a"), rx + 7, 2, rz, 0);
  RB.box(14, 0.3, 10, mt("#7a4a34"), rx, 4, rz, 0);
  for (let i = 0; i < 4; i++) { const x = rx - 4.5 + 3 * i; RB.box(0.25, 4, 0.4, iron, x, 2, rz - 4.8, 0); }   // window mullions (iron)
  const TY = 0.56;   // table top (the characters are ~1.2 m)
  RB.cyl(0.62, 0.05, mt("#f4f0e6"), rx, TY, rz - 2.75, [0, 0, 0], 24); RB.cyl(0.05, TY, mt("#3a2a20"), rx, TY / 2, rz - 2.75, [0, 0, 0], 8);
  RB.cyl(0.2, 0.02, mt("#ffffff"), rx - 0.05, TY + 0.035, rz - 3.0, [0, 0, 0], 16); RB.ball(0.08, mt("#c87a3a"), rx - 0.05, TY + 0.07, rz - 3.0, [1, 0.6, 1]); RB.ball(0.04, mt("#5a9a46"), rx + 0.05, TY + 0.07, rz - 2.95);
  RB.cyl(0.035, 0.2, mt("#a83a4a", 0.6), rx + 0.3, TY + 0.12, rz - 2.6, [0, 0, 0], 10); RB.cyl(0.03, 0.26, mt("#2a4a2a", 0.6), rx - 0.35, TY + 0.15, rz - 2.55, [0, 0, 0], 10);
  RB.box(0.5, 0.06, 0.5, mt("#7a4a2a"), rx, 0.42, rz - 3.55, 0.02); RB.box(0.5, 0.7, 0.06, mt("#7a4a2a"), rx, 0.75, rz - 3.8, 0.02); for (const [dx, dz] of [[-0.2, -0.2], [0.2, -0.2], [-0.2, 0.2], [0.2, 0.2]]) RB.box(0.05, 0.42, 0.05, mt("#5a3a20"), rx + dx, 0.21, rz - 3.55 + dz, 0);
  for (const dx of [-4.5, 4.5]) { RB.cyl(0.55, 0.05, mt("#f4f0e6"), rx + dx, TY, rz - 1.5, [0, 0, 0], 20); RB.cyl(0.05, TY, mt("#3a2a20"), rx + dx, TY / 2, rz - 1.5, [0, 0, 0], 8); }
  for (let i = 0; i < 5; i++) member(RB, new THREE.Vector3(rx - 6 + 3 * i, 0.8, rz - 4.9), new THREE.Vector3(rx - 4.5 + 3 * i, 3.3, rz - 4.9), 0.14, iron);
  const room = RB.done(); root.add(room); ol(room, 0.012);
  const view = new THREE.Mesh(new THREE.PlaneGeometry(13, 3.6), new THREE.MeshBasicMaterial({ map: cv(1300, 360, (g) => { const gr = g.createLinearGradient(0, 0, 0, 360); gr.addColorStop(0, "#7ab4ec"); gr.addColorStop(0.6, "#e8eef4"); gr.addColorStop(1, "#c8c0b0"); g.fillStyle = gr; g.fillRect(0, 0, 1300, 360);
    for (let i = 0; i < 70; i++) { const x = i * 19, h = 40 + 70 * hash(i, 91), w = 16 + 10 * hash(i, 92); g.fillStyle = hash(i, 93) > 0.5 ? "#d8ccb4" : "#cfc2a8"; g.fillRect(x, 360 - h, w, h); g.fillStyle = "#6a7888"; g.fillRect(x - 1, 360 - h - 6, w + 2, 7); }
    g.fillStyle = "#f2efe8"; g.beginPath(); g.arc(880, 245, 26, Math.PI, 0); g.fill(); g.fillRect(854, 245, 52, 40); g.strokeStyle = "#5a5a60"; g.lineWidth = 2; g.stroke(); }) }));
  view.position.set(rx, 2, rz - 5.3); root.add(view);
  const lampR = new THREE.PointLight("#ffe2b0", 10, 14, 1.4); lampR.position.set(rx, 3.4, rz); root.add(lampR);

  // ===================== held props =====================
  const hammer = new THREE.Group(); { const h = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.05, 0.42), mt("#6a4a2a")); h.position.z = 0.14; const hd = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.1, 0.18), mt("#5a5a5a", 0.6)); hd.position.z = 0.36; hammer.add(h, hd); ol(hammer, 0.008); } root.add(hammer);
  const paperT = cv(512, 700, (g) => { g.fillStyle = "#f2ecdc"; g.fillRect(0, 0, 512, 700); g.fillStyle = "#1e1e24"; g.textAlign = "center"; g.font = "bold 44px serif"; g.fillText("LE PETIT PARISIEN", 256, 60); g.fillRect(20, 76, 472, 6);
    g.font = "bold 70px serif"; g.fillText("THE ENGINEER", 256, 160); g.fillText("HAS GONE", 256, 236); g.fillStyle = "#b8352a"; g.font = "bold 110px serif"; g.fillText("MAD!", 256, 350);
    g.strokeStyle = "#1e1e24"; g.lineWidth = 6; g.beginPath(); g.moveTo(256, 380); g.lineTo(200, 620); g.moveTo(256, 380); g.lineTo(312, 620); g.moveTo(222, 520); g.lineTo(290, 520); g.stroke();
    g.fillStyle = "#555"; for (let i = 0; i < 6; i++) g.fillRect(40 + (i % 2) * 300, 420 + Math.floor(i / 2) * 60, 140, 12); });
  const paper = new THREE.Mesh(new THREE.PlaneGeometry(0.38, 0.52), new THREE.MeshStandardMaterial({ map: paperT, side: THREE.DoubleSide, roughness: 0.9 })); root.add(paper);
  const signT = cv(768, 400, (g) => { g.fillStyle = "#f6ead0"; g.fillRect(0, 0, 768, 400); g.strokeStyle = "#1e1e24"; g.lineWidth = 16; g.strokeRect(8, 8, 752, 384); g.textAlign = "center"; g.fillStyle = "#b8352a"; g.font = "bold 120px serif"; g.fillText("NO TOWER!", 384, 180);
    g.fillStyle = "#1e1e24"; g.font = "bold 56px serif"; g.fillText("USELESS & MONSTROUS", 384, 290); });
  const sign = new THREE.Group(); { const b = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 0.78), new THREE.MeshStandardMaterial({ map: signT, side: THREE.DoubleSide })); b.position.y = 0.9; const st = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.2, 6), mt("#8a6a4a")); st.position.y = 0.2; sign.add(b, st); ol(sign, 0.008); } root.add(sign);
  const fork = new THREE.Group(); { const f = new THREE.Mesh(new THREE.BoxGeometry(0.025, 0.2, 0.025), mt("#d8d8e0", 0.7)); f.position.y = 0.1; const bite = new THREE.Mesh(new THREE.SphereGeometry(0.035, 10, 8), mt("#c87a3a")); bite.position.y = 0.21; fork.add(f, bite); } root.add(fork);

  root.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).receiveShadow = true; });
  INK.color.set("#2a160e");
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);

  const update = (F: number, cam: THREE.PerspectiveCamera, a: Props) => {
    const t = 3 + F / 30, st = storm(F);
    void P2; void lean;
    // the tower: a tiny sway in the storm, and it leans away from the sun on the hot afternoon (exaggerated ×40 for the eye)
    towerG.rotation.z = 0.0007 * st * Math.sin(t * 2.2) + lean(F); towerG.rotation.x = 0.0004 * st * Math.cos(t * 1.7);
    clip.constant = buildH(F); gir.visible = F >= 480;
    const fg = scene.fog as THREE.Fog; if (F >= 1373 && F < 1443) { fg.near = 600; fg.far = 3000; } else { fg.near = 120; fg.far = 900; }
    const soot = F >= 346 && F < 419 ? 1 : 0; tIron.color.copy(soot ? SOOT : IRON); tDark.color.copy(soot ? SOOT : DARK); tPav.color.set(soot ? "#2a2626" : "#e8c890");
    // the wind demonstration: the solid board catches it like a sail and goes over (towards +x), the lattice only trembles
    const pushB = rp(F, 1138, 1162); solid.rotation.z = F < 1073 ? 0 : -Math.PI / 2 * pushB - 0.06 * Math.max(0, Math.sin(t * 7)) * (1 - pushB) * rp(F, 1100, 1110);
    lattice.rotation.z = F >= 1100 && F < 1248 ? -0.015 * Math.sin(t * 9) : 0;
    // the gusts (streaks travelling with the wind, +x): around the engineer, through the tower, over the boards, and in the storm
    const G: [number, number, number, number, number] | null = F >= 742 && F < 770 ? [-2.6, 1.0, 67.8, 5, 2.5] : F >= 960 && F < 1073 ? [0, 0, 0, 110, 120] : F >= 1073 && F < 1248 ? [BOARD[0], 0.1, BOARD[1], 9, 2.8] :
      st > 0.1 ? [cam.position.x, cam.position.y - 4, cam.position.z - 8, 14, 8] : null;
    gust.forEach((g, i) => { g.visible = !!G; if (!G) return; const ph = (t * (0.9 + 0.5 * hash(i, 82)) + hash(i, 83)) % 1, sc = G[3] / 9;
      g.scale.set(sc, Math.max(1, sc * 0.6), 1); g.position.set(G[0] - G[3] + 2 * G[3] * ph, G[1] + G[4] * hash(i, 84), G[2] - G[3] * 0.6 + 1.2 * G[3] * hash(i, 85)); g.lookAt(cam.position); });
    gm.opacity = F >= 960 && F < 1073 ? 0.85 : 0.7;
    rain.forEach((r, i) => { r.visible = st > 0.1; if (!r.visible) return; const ph = (t * 1.8 + hash(i, 86)) % 1; r.position.set(cam.position.x - 10 + 20 * hash(i, 87), cam.position.y + 5 - 12 * ph, cam.position.z - 12 + 10 * hash(i, 88)); r.rotation.z = 0.35; });
    hammer.visible = !!a.hammer; if (a.hammer) { hammer.position.set(...a.hammer); hammer.rotation.set(a.hammerAng ?? 0, a.hammerRy ?? 0, 0, "YXZ"); }
    paper.visible = !!a.paper; if (a.paper) { paper.position.set(...a.paper.p); paper.rotation.set(-0.12, a.paper.ry, 0.03 * Math.sin(t * 2)); }
    sign.visible = !!a.sign; if (a.sign) { sign.position.set(...a.sign.p); sign.rotation.set(0, a.sign.ry, 0.06 * Math.sin(t * 2.6)); }
    fork.visible = !!a.fork; if (a.fork) { fork.position.set(...a.fork); fork.rotation.set(0.5, 0, 0.25); }
    lampR.visible = cam.position.x > RX[0] - 30;
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 22, 8); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#4a4a7e", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D, inside: boolean) => applySiteLight(group, inside ? { color: "#ffe2bc", ambient: "#a8a4d6" } : { color: "#fff0d8", ambient: "#b4c2e6" }),
  };
};
