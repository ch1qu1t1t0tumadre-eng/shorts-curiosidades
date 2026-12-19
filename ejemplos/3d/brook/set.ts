// Brook · THE WORLD (m): the Brooklyn Bridge at half scale — two granite towers with twin pointed arches, four main cables, suspenders and the
// diagonal stays, the roadway with the raised promenade in the middle — the East River, 1880s Manhattan and Brooklyn, a street corner,
// Barnum's circus wagon, the bridge company's office (a set far away), and the animal train (elephants, camels, Jumbo last).
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat, mountLight, palette, paintedSky, fog } from "../../kit/light";
import { inkOutline, INK } from "../../kit/ink";
import { applySiteLight } from "../../kit/character/paint";
import { TX, TOP, DECK, PROM, BANK, STREET, OFFICE, STAIRS, N_ELE, N_TRAIN, JUMBO, trainX, D_SCALE, stomp } from "./layout";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const ol = (o: THREE.Object3D, w = 0.012) => inkOutline(o, { width: w, min: 1.5, max: 4.5 });
type V = [number, number, number];
const member = (B: Builder, a: THREE.Vector3, b: THREE.Vector3, t: number, m: THREE.Material) => {
  const d = new THREE.Vector3().subVectors(b, a), L = d.length(), mid = a.clone().add(b).multiplyScalar(0.5);
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()), e = new THREE.Euler().setFromQuaternion(q);
  B.put(new THREE.BoxGeometry(t, L, t), m, [mid.x, mid.y, mid.z], [e.x, e.y, e.z]);
};
const facade = (base: string, win: string) => { const t = cv(256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256);
  for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) { g.fillStyle = win; g.fillRect(20 + c * 60, 18 + r * 62, 26, 40); g.fillStyle = "rgba(255,255,255,0.35)"; g.fillRect(16 + c * 60, 58 + r * 62, 34, 4); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };

/** an elephant (m; ~2.5 m tall at s = 1), facing +x; returns the parts that move */
const elephant = (s: number, col: string, tusks: boolean) => {
  const g = new THREE.Group(), skin = mt(col), dark = mt("#5e5a5a"), legs: THREE.Group[] = [];
  const body = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), skin); body.scale.set(1.55 * s, 1.05 * s, 0.95 * s); body.position.y = 1.75 * s; g.add(body);
  const head = new THREE.Group(); head.position.set(1.45 * s, 2.25 * s, 0); g.add(head);
  const hd = new THREE.Mesh(new THREE.SphereGeometry(0.72 * s, 20, 14), skin); head.add(hd);
  for (const z of [-1, 1]) { const ear = new THREE.Mesh(new THREE.SphereGeometry(0.75 * s, 16, 10), mt("#8c8686")); ear.scale.set(0.18, 1, 0.85); ear.position.set(-0.25 * s, 0.0, z * 0.7 * s); ear.rotation.y = z * 0.35; head.add(ear);
    const eye = new THREE.Mesh(new THREE.SphereGeometry(0.07 * s, 8, 6), mt("#1e1a1c")); eye.position.set(0.5 * s, 0.18 * s, z * 0.42 * s); head.add(eye);
    if (tusks) { const tk = new THREE.Mesh(new THREE.ConeGeometry(0.07 * s, 0.6 * s, 8), mt("#f4ecd8")); tk.position.set(0.55 * s, -0.45 * s, z * 0.25 * s); tk.rotation.z = -2.3; head.add(tk); } }
  const trunk = new THREE.Group(); trunk.position.set(0.55 * s, -0.1 * s, 0); head.add(trunk);
  const segs: THREE.Mesh[] = []; let parent: THREE.Object3D = trunk;
  for (let i = 0; i < 6; i++) { const r = (0.26 - 0.03 * i) * s, seg = new THREE.Group(); seg.position.y = i === 0 ? 0 : -0.3 * s; parent.add(seg);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 0.92, 0.32 * s, 12), skin); m.position.y = -0.15 * s; seg.add(m); segs.push(m); parent = seg; }
  for (const [x, z] of [[0.8, 0.5], [0.8, -0.5], [-0.8, 0.5], [-0.8, -0.5]]) { const L = new THREE.Group(); L.position.set(x * s, 1.4 * s, z * s); g.add(L);
    const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.3 * s, 0.33 * s, 1.4 * s, 12), skin); leg.position.y = -0.7 * s; L.add(leg);
    const foot = new THREE.Mesh(new THREE.CylinderGeometry(0.36 * s, 0.36 * s, 0.12 * s, 12), dark); foot.position.y = -1.38 * s; L.add(foot); legs.push(L); }
  const tail = new THREE.Mesh(new THREE.CylinderGeometry(0.04 * s, 0.03 * s, 0.9 * s, 6), skin); tail.position.set(-1.6 * s, 1.5 * s, 0); tail.rotation.z = -0.3; g.add(tail);
  // a red blanket with gold trim (circus)
  const bl = new THREE.Mesh(new THREE.SphereGeometry(1.02, 20, 10, 0, Math.PI * 2, 0, 0.9), mt("#c9302c")); bl.scale.set(1.0 * s, 1.08 * s, 0.98 * s); bl.position.y = 1.78 * s; g.add(bl);
  return { g, legs, head, trunk, tail, kind: "e" as const };
};
/** a camel (~2.2 m), facing +x */
const camel = (s: number) => {
  const g = new THREE.Group(), skin = mt("#c8a066"), legs: THREE.Group[] = [];
  const body = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), skin); body.scale.set(1.1 * s, 0.55 * s, 0.5 * s); body.position.y = 1.7 * s; g.add(body);
  const hump = new THREE.Mesh(new THREE.SphereGeometry(0.5 * s, 16, 10), skin); hump.scale.y = 1.1; hump.position.set(0, 2.2 * s, 0); g.add(hump);
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.16 * s, 0.22 * s, 1.1 * s, 10), skin); neck.position.set(1.15 * s, 2.1 * s, 0); neck.rotation.z = -0.6; g.add(neck);
  const head = new THREE.Group(); head.position.set(1.5 * s, 2.6 * s, 0); g.add(head);
  const hd = new THREE.Mesh(new THREE.SphereGeometry(0.25 * s, 12, 10), skin); hd.scale.set(1.6, 0.8, 0.8); hd.position.x = 0.15 * s; head.add(hd);
  for (const z of [-1, 1]) { const eye = new THREE.Mesh(new THREE.SphereGeometry(0.04 * s, 8, 6), mt("#1e1a1c")); eye.position.set(0.15 * s, 0.08 * s, z * 0.17 * s); head.add(eye); }
  for (const [x, z] of [[0.7, 0.25], [0.7, -0.25], [-0.7, 0.25], [-0.7, -0.25]]) { const L = new THREE.Group(); L.position.set(x * s, 1.45 * s, z * s); g.add(L);
    const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.09 * s, 0.07 * s, 1.45 * s, 8), skin); leg.position.y = -0.72 * s; L.add(leg); legs.push(L); }
  return { g, legs, head, trunk: null as THREE.Group | null, tail: null as THREE.Mesh | null, kind: "c" as const };
};

export type Props = { sign?: { p: V; ry: number; text: 0 | 1 } | null; paper?: { p: V; ry: number } | null; hat?: V | null };

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.05;
  const P = palette("#fff0dc", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.45, 0.6, 0.62], strength: 3.3, fill: 1.35, warm: "#ffe0b8", soft: 1.4, skyCol: "#c4d8f4", groundCol: "#b8b0a0", map: 4096 });
  P.skyTop.set("#3a86e4"); P.horizon.set("#dce8f4");
  paintedSky(scene, P, L.sunDir, { halo: 0.9 }); fog(scene, P, 160, 1100);
  const root = new THREE.Group(); scene.add(root);
  const stone = mt("#cbb894"), stoneDark = mt("#a8946e"), steel = mt("#6a6e72", 0.3), wood = mt("#9a6c40"), deckM = mt("#7a6a58");

  // ===================== water, banks, the two cities =====================
  const river = new THREE.Mesh(new THREE.PlaneGeometry(2 * BANK + 20, 1600), new THREE.MeshStandardMaterial({ color: "#3a6e90", roughness: 0.3, metalness: 0.1 })); river.rotation.x = -Math.PI / 2; river.position.y = 0; root.add(river);
  const G = new Builder();
  for (const sx of [-1, 1]) { G.box(600, 3.2, 1600, mt("#9c9484"), sx * (BANK + 300), 1.4, 0, 0); G.box(4, 3.4, 1600, mt("#6a5a4a"), sx * (BANK + 2), 1.5, 0, 0);
    for (let i = 0; i < 9; i++) G.box(3, 0.6, 12, wood, sx * (BANK - 1), 2.6, -320 + i * 80, 0); }   // piers
  const ground = G.done(false); root.add(ground);
  const HB = new Builder();
  const facs = [facade("#b0603a", "#2e3440"), facade("#c8b08a", "#3a4050"), facade("#8a5a44", "#2a2e38")].map((t) => new THREE.MeshStandardMaterial({ map: t, roughness: 0.85 }));
  const block = (x: number, z: number, w: number, d: number, h: number, k: number) => { const m = new THREE.BoxGeometry(w, h, d); const uv = m.attributes.uv as THREE.BufferAttribute;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * Math.max(1, Math.round(w / 7)), uv.getY(i) * Math.max(1, Math.round(h / 7))); HB.put(m, facs[k % 3], [x, 3 + h / 2, z]);
    HB.put(new THREE.BoxGeometry(w + 0.5, 1, d + 0.5), mt("#4a4a52"), [x, 3 + h + 0.5, z]); };
  for (const sx of [-1, 1]) for (let i = 0; i < 70; i++) { const x = sx * (BANK + 25 + 18 * (i % 7) + 6 * hash(i, 3)), z = -330 + 22 * Math.floor(i / 7) * 1.4 + 8 * hash(i, 4);
    if (Math.abs(z) < 22 && Math.abs(x) < BANK + 170) continue; block(x, z, 14 + 6 * hash(i, 5), 14, 10 + 14 * hash(i, sx + 6), i + (sx > 0 ? 1 : 0)); }
  // church spires (Manhattan skyline of the 1880s)
  for (const [x, z, h] of [[-260, -90, 60], [-320, 70, 48], [-410, -20, 56], [300, -110, 44]]) { HB.put(new THREE.BoxGeometry(8, h, 8), mt("#9a8a74"), [x, 3 + h / 2, z]); HB.put(new THREE.ConeGeometry(5.5, 20, 4), mt("#5a6070"), [x, 3 + h + 10, z], [0, Math.PI / 4, 0]); }
  const town = HB.done(); root.add(town); ol(town, 0.03);

  // ===================== THE BRIDGE =====================
  const B = new Builder();
  // the deck: roadway (|z| < 14) and the raised promenade (|z| < 2), flat for |x| < 200, then ramps down to the street at |x| = 300
  const ramp = (x: number) => { const a = Math.abs(x); return a < 200 ? DECK : DECK - (DECK - 3.5) * Math.min(1, (a - 200) / 100); };
  for (let x = -300; x < 300; x += 10) { const y0 = ramp(x), y1 = ramp(x + 10), ym = (y0 + y1) / 2, ang = Math.atan2(y1 - y0, 10);
    B.box(10.2, 1.6, 28, deckM, x + 5, ym - 0.8, 0, 0, [0, 0, ang]); B.box(10.2, 0.6, 4.4, wood, x + 5, ym + 1.3, 0, 0, [0, 0, ang]);
    for (const z of [-14, 14]) B.box(10.2, 1.2, 0.3, steel, x + 5, ym + 0.2, z, 0, [0, 0, ang]);
    for (const z of [-2.2, 2.2]) B.box(10.2, 0.9, 0.3, stoneDark, x + 5, ym + 1.15, z, 0, [0, 0, ang]); }
  // stairs on the promenade (the crush)
  for (let k = 0; k < 4; k++) B.box(0.5, 0.25, 4.2, stoneDark, STAIRS - 0.25 - 0.5 * k, PROM - 0.1 - 0.25 * k, 0, 0);
  // the towers: granite with two pointed arches each
  const shape = new THREE.Shape(); shape.moveTo(-15, 0); shape.lineTo(15, 0); shape.lineTo(13.5, TOP); shape.lineTo(-13.5, TOP); shape.lineTo(-15, 0);
  for (const zc of [-6.8, 6.8]) { const h = new THREE.Path(); h.moveTo(zc - 3.8, DECK - 1); h.lineTo(zc + 3.8, DECK - 1); h.lineTo(zc + 3.8, DECK + 10); h.quadraticCurveTo(zc + 3.8, DECK + 15, zc, DECK + 18); h.quadraticCurveTo(zc - 3.8, DECK + 15, zc - 3.8, DECK + 10); h.lineTo(zc - 3.8, DECK - 1); shape.holes.push(h); }
  const tg = new THREE.ExtrudeGeometry(shape, { depth: 10, bevelEnabled: false }); tg.rotateY(Math.PI / 2); tg.translate(-5, 0, 0);
  for (const sx of [-1, 1]) { B.put(tg, stone, [sx * TX, 0, 0]); B.box(12, 2.2, 31, stoneDark, sx * TX, TOP + 1.1, 0, 0.05); B.box(14, 6, 33, stoneDark, sx * TX, 3, 0, 0.05);
    for (const zc of [-6.8, 6.8]) B.box(10.4, 0.6, 1.2, stoneDark, sx * TX, DECK + 18.6, zc, 0); }
  // main cables (4), suspenders, and the diagonal stays from the tower tops
  const CZ = [-12.5, -2.6, 2.6, 12.5], sag = (x: number) => { const a = Math.abs(x); if (a <= TX) return DECK + 3 + (TOP - 1 - DECK - 3) * (x / TX) ** 2; const t = (a - TX) / (210 - TX); return TOP - 1 - (TOP - 1 - DECK - 1) * t + 4 * t * (1 - t) * -1; };
  for (const z of CZ) { const pts: THREE.Vector3[] = []; for (let x = -210; x <= 210; x += 3) pts.push(new THREE.Vector3(x, sag(x), z));
    B.put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 280, 0.32, 8, false), steel);
    for (let x = -204; x <= 204; x += 3) { if (Math.abs(Math.abs(x) - TX) < 6) continue; const y = sag(x); if (y - DECK > 0.6) B.box(0.06, y - DECK, 0.06, steel, x, DECK + (y - DECK) / 2, z, 0); }
    for (const sx of [-1, 1]) for (let k = 1; k <= 7; k++) for (const dir of [-1, 1]) member(B, new THREE.Vector3(sx * TX + dir * 5, TOP - 2, z), new THREE.Vector3(sx * TX + dir * (5 + 11 * k), DECK + 0.6, z), 0.1, steel); }
  for (const sx of [-1, 1]) B.box(16, 14, 34, stone, sx * 214, 10, 0, 0.05);   // the anchorages
  const bridge = B.done(); root.add(bridge); ol(bridge, 0.025);

  // ===================== the street corner, Barnum's wagon, the office =====================
  const S = new Builder(), [sx0, sz0] = STREET;
  S.box(0.25, 3.4, 0.25, mt("#2a2a30"), sx0 + 3, 4.7, sz0 - 2, 0); S.ball(0.35, mt("#fff2c0", 0, "#ffe090", 0.5), sx0 + 3, 6.5, sz0 - 2);   // gas lamp
  S.box(1.4, 0.5, 1.0, wood, sx0 - 2, 3.25, sz0 + 2, 0.03);   // the soapbox
  S.box(2.4, 1.6, 0.4, mt("#2a4a3a"), sx0 + 1, 4.1, sz0 - 4, 0.03);   // a newsstand board
  const wx = -BANK - 25.5, wz = 50.5;
  S.box(5, 2.4, 2.4, mt("#c9302c"), wx, 4.9, wz, 0.08); S.box(5.2, 0.3, 2.6, mt("#e8b63a"), wx, 6.25, wz, 0.02); S.box(5.2, 0.3, 2.6, mt("#e8b63a"), wx, 3.75, wz, 0.02);
  for (const [dx, dz] of [[-1.7, 1.25], [1.7, 1.25], [-1.7, -1.25], [1.7, -1.25]]) S.cyl(0.65, 0.18, mt("#e8b63a"), wx + dx, 3.65, wz + dz, [Math.PI / 2, 0, 0], 16);
  const wagonT = cv(512, 200, (g) => { g.fillStyle = "#c9302c"; g.fillRect(0, 0, 512, 200); g.fillStyle = "#ffd23a"; g.textAlign = "center"; g.font = "bold 70px serif"; g.fillText("BARNUM'S", 256, 85); g.font = "bold 52px serif"; g.fillText("GREATEST SHOW", 256, 160); });
  const wsign = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 1.8), new THREE.MeshStandardMaterial({ map: wagonT })); wsign.position.set(wx, 4.95, wz + 1.21); root.add(wsign);
  const [ox, oz] = OFFICE;   // office: floor at y = 0
  S.box(12, 0.2, 10, mt("#6a4a2a"), ox, -0.1, oz, 0); S.box(12, 4, 0.3, mt("#d8c8a0"), ox, 2, oz - 3, 0); S.box(0.3, 4, 10, mt("#d8c8a0"), ox - 4, 2, oz, 0); S.box(0.3, 4, 10, mt("#d8c8a0"), ox + 4, 2, oz, 0);
  S.box(3.2, 0.12, 1.4, mt("#5a3a20"), ox, 0.72, oz - 0.6, 0.02); for (const [dx, dz] of [[-1.4, -0.55], [1.4, -0.55], [-1.4, 0.55], [1.4, 0.55]]) S.box(0.12, 0.72, 0.12, mt("#4a2a18"), ox + dx, 0.36, oz - 0.6 + dz, 0);
  S.box(0.5, 0.4, 0.35, mt("#f2ecdc"), ox - 0.8, 0.85, oz - 0.6, 0); S.cyl(0.05, 0.25, mt("#2a2a30"), ox + 0.9, 0.9, oz - 0.7, [0, 0, 0], 8);
  const office = S.done(); root.add(office); ol(office, 0.012);
  const plan = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 1.9), new THREE.MeshStandardMaterial({ map: cv(680, 380, (g) => { g.fillStyle = "#2a4a7a"; g.fillRect(0, 0, 680, 380); g.strokeStyle = "#e8f0ff"; g.lineWidth = 4;
    g.beginPath(); g.moveTo(40, 300); g.lineTo(640, 300); g.stroke(); for (const x of [200, 480]) { g.strokeRect(x - 18, 90, 36, 210); } g.beginPath(); g.moveTo(60, 290); g.quadraticCurveTo(200, 80, 340, 260); g.quadraticCurveTo(480, 80, 620, 290); g.stroke();
    g.fillStyle = "#e8f0ff"; g.font = "bold 30px serif"; g.fillText("EAST RIVER BRIDGE", 210, 50); }) })); plan.position.set(ox, 2.3, oz - 2.84); root.add(plan);
  const lampO = new THREE.PointLight("#ffe2b0", 8, 12, 1.4); lampO.position.set(ox, 3.4, oz); root.add(lampO);

  // ===================== the animal train =====================
  const train = Array.from({ length: N_TRAIN }, (_, i) => { const isJ = i === JUMBO, isE = i >= N_TRAIN - N_ELE;
    const a = isE ? elephant(isJ ? 1.3 : 0.95 + 0.1 * hash(i, 9), isJ ? "#8e8686" : "#9a9494", isJ) : camel(0.95);
    a.g.position.z = 0; root.add(a.g); ol(a.g, 0.012); return { ...a, i, isJ }; });

  // ===================== held props =====================
  const signT = (txt: string, sub: string) => cv(768, 400, (g) => { g.fillStyle = "#f6ead0"; g.fillRect(0, 0, 768, 400); g.strokeStyle = "#1e1e24"; g.lineWidth = 16; g.strokeRect(8, 8, 752, 384); g.textAlign = "center"; g.fillStyle = "#b8352a"; g.font = "bold 110px serif"; g.fillText(txt, 384, 180); g.fillStyle = "#1e1e24"; g.font = "bold 58px serif"; g.fillText(sub, 384, 290); });
  const signs = [signT("IT WILL FALL!", "MARK MY WORDS"), signT("$5,000", "TO PARADE JUMBO")].map((t) => { const s = new THREE.Group(); const b = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.73), new THREE.MeshStandardMaterial({ map: t, side: THREE.DoubleSide })); b.position.y = 0.9;
    const st = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.2, 6), mt("#8a6a4a")); st.position.y = 0.2; s.add(b, st); ol(s, 0.008); root.add(s); return s; });
  const paperT = cv(512, 700, (g) => { g.fillStyle = "#f2ecdc"; g.fillRect(0, 0, 512, 700); g.fillStyle = "#1e1e24"; g.textAlign = "center"; g.font = "bold 40px serif"; g.fillText("THE NEW YORK DAILY", 256, 60); g.fillRect(20, 76, 472, 6);
    g.font = "bold 74px serif"; g.fillText("IS THE BRIDGE", 256, 170); g.fillStyle = "#b8352a"; g.font = "bold 120px serif"; g.fillText("SAFE?", 256, 300); g.fillStyle = "#555"; for (let i = 0; i < 8; i++) g.fillRect(40 + (i % 2) * 230, 360 + Math.floor(i / 2) * 70, 200, 14); });
  const paper = new THREE.Mesh(new THREE.PlaneGeometry(0.38, 0.52), new THREE.MeshStandardMaterial({ map: paperT, side: THREE.DoubleSide, roughness: 0.9 })); root.add(paper);

  root.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).receiveShadow = true; });
  INK.color.set("#2a160e");
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);
  void TOP;

  const update = (F: number, cam: THREE.PerspectiveCamera, a: Props) => {
    const t = 3 + F / 30;
    // the train walks along the promenade (+x); legs swing in diagonal pairs, heads bob, trunks sway
    const show = F < 124 || (F >= 1273 && F < 1826);
    train.forEach((an) => { an.g.visible = show; if (!show) return; const x = trainX(an.i, F); an.g.position.set(x, PROM + 0.02, 0);
      const ph = (F + an.i * 7) * (an.kind === "e" ? 0.3 : 0.36) * (an.isJ ? 0.8 : 1), sw = 0.32 * Math.sin(ph);
      an.legs.forEach((l, k) => { l.rotation.z = (k === 0 || k === 3 ? sw : -sw); });
      an.g.position.y += 0.05 * Math.abs(Math.sin(ph)); an.head.rotation.z = 0.05 * Math.sin(ph * 2);
      if (an.trunk) an.trunk.rotation.z = -0.15 + 0.2 * Math.sin(ph * 0.5 + an.i); if (an.tail) an.tail.rotation.x = 0.3 * Math.sin(ph * 0.7); });
    void stomp;
    signs.forEach((s, k) => { const on = !!a.sign && a.sign.text === k; s.visible = on; if (on) { s.position.set(...a.sign!.p); s.rotation.set(0, a.sign!.ry, 0.05 * Math.sin(t * 2.4)); } });
    paper.visible = !!a.paper; if (a.paper) { paper.position.set(...a.paper.p); paper.rotation.set(-0.12, a.paper.ry, 0.03 * Math.sin(t * 2)); }
    lampO.visible = cam.position.x > OFFICE[0] - 40;
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 22, 8); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#4a4a7e", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D, inside: boolean) => applySiteLight(group, inside ? { color: "#ffe2bc", ambient: "#a8a4d6" } : { color: "#fff0d8", ambient: "#b4c2e6" }),
  };
};
