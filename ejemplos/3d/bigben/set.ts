// BigBen · THE WORLD (m): Westminster at half scale — the clock tower (gothic panels, four dials, belfry, slate spire), the Houses of
// Parliament along the Thames, Westminster Bridge — the starlings, and the clock room at full scale (gallery, the green iron movement,
// the 4.4 m pendulum with the penny tray).
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat, mountLight, palette, paintedSky, fog } from "../../kit/light";
import { inkOutline, INK } from "../../kit/ink";
import { applySiteLight } from "../../kit/character/paint";
import { TW, DIALY, DR, RM, GAL, PIV, PLEN, TRAY, D_SCALE, swing, pennies, fiver, minuteHand, birds } from "./layout";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const ol = (o: THREE.Object3D, w = 0.012) => inkOutline(o, { width: w, min: 1.5, max: 4.5 });
type V = [number, number, number];
/** gothic panelling: tall pointed windows in sandy stone */
const gothic = (base: string, win: string, cols = 4, rows = 3) => { const t = cv(256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256);
  const cw = 256 / cols, rh = 256 / rows;
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const x = c * cw + cw * 0.28, w = cw * 0.44, y = r * rh + rh * 0.18, h = rh * 0.66;
    g.fillStyle = win; g.beginPath(); g.moveTo(x, y + h); g.lineTo(x, y + w * 0.6); g.quadraticCurveTo(x, y, x + w / 2, y - w * 0.1); g.quadraticCurveTo(x + w, y, x + w, y + w * 0.6); g.lineTo(x + w, y + h); g.fill();
    g.strokeStyle = "rgba(90,70,40,0.5)"; g.lineWidth = 2; g.strokeRect(c * cw + 3, r * rh + 3, cw - 6, rh - 6); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
const dialTex = () => cv(512, 512, (g) => { g.fillStyle = "#f6f0dc"; g.beginPath(); g.arc(256, 256, 250, 0, Math.PI * 2); g.fill();
  g.strokeStyle = "#2a2420"; g.lineWidth = 3; for (let i = 0; i < 24; i++) { const a = (i / 24) * Math.PI * 2; g.beginPath(); g.moveTo(256 + 70 * Math.cos(a), 256 + 70 * Math.sin(a)); g.lineTo(256 + 165 * Math.cos(a), 256 + 165 * Math.sin(a)); g.stroke(); }
  g.beginPath(); g.arc(256, 256, 170, 0, Math.PI * 2); g.stroke(); g.beginPath(); g.arc(256, 256, 70, 0, Math.PI * 2); g.stroke();
  g.fillStyle = "#1e1a18"; g.font = "bold 38px serif"; g.textAlign = "center"; g.textBaseline = "middle"; const N = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"];
  N.forEach((n, i) => { const a = (i / 12) * Math.PI * 2 - Math.PI / 2; g.save(); g.translate(256 + 208 * Math.cos(a), 256 + 208 * Math.sin(a)); g.rotate(a + Math.PI / 2); g.fillText(n, 0, 0); g.restore(); });
  g.strokeStyle = "#c8a040"; g.lineWidth = 10; g.beginPath(); g.arc(256, 256, 246, 0, Math.PI * 2); g.stroke(); });

export type Props = { coin?: V | null; coinBig?: boolean };

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.05;
  const P = palette("#fff0dc", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.4, 0.62, 0.66], strength: 3.2, fill: 1.4, warm: "#ffe0b8", soft: 1.4, skyCol: "#c4d8f4", groundCol: "#b8b0a0", map: 4096 });
  P.skyTop.set("#3a86e4"); P.horizon.set("#dce8f4");
  paintedSky(scene, P, L.sunDir, { halo: 0.9 }); fog(scene, P, 160, 1100);
  const root = new THREE.Group(); scene.add(root);
  const stone = mt("#d8c494"), stoneD = mt("#b8a070"), slate = mt("#3a4450"), gold = mt("#d8a83a", 0.5), black = mt("#1e1a1c", 0.3);

  // ===================== ground, the Thames, the bridge =====================
  const G = new Builder();
  G.box(800, 0.2, 260, mt("#9aa088"), 0, -0.1, -110, 0); G.box(800, 0.06, 20, mt("#c8c0b0"), 0, 0.01, 12, 0);
  G.box(800, 3, 2, mt("#a89a80"), 0, -1.5, 23, 0);   // the embankment wall
  const ground = G.done(false); root.add(ground);
  const river = new THREE.Mesh(new THREE.PlaneGeometry(1200, 600), new THREE.MeshStandardMaterial({ color: "#5a7e8a", roughness: 0.3, metalness: 0.1 })); river.rotation.x = -Math.PI / 2; river.position.set(0, -1.6, 324); root.add(river);
  const BR = new Builder(), green = mt("#5a8a6a");
  BR.box(14, 1.2, 260, green, -30, 0.2, 150, 0.05); for (let i = 0; i < 7; i++) { BR.box(15, 0.8, 1.2, stoneD, -30, -0.4, 30 + i * 36, 0); BR.box(3, 3.5, 4, stoneD, -30, -2.2, 30 + i * 36, 0); }
  for (let z = 22; z < 280; z += 4) for (const x of [-36.5, -23.5]) BR.box(0.2, 1.0, 0.2, green, x, 1.3, z, 0);
  const bridge = BR.done(); root.add(bridge); ol(bridge, 0.03);

  // ===================== the Houses of Parliament =====================
  const H = new Builder(), facP = new THREE.MeshStandardMaterial({ map: gothic("#d8c494", "#5a6a7a", 6, 3), roughness: 0.85 });
  const gb = (w: number, h: number, d: number, x: number, y: number, z: number) => { const m = new THREE.BoxGeometry(w, h, d); const uv = m.attributes.uv as THREE.BufferAttribute;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * Math.max(1, Math.round(Math.max(w, d) / 10)), uv.getY(i) * Math.max(1, Math.round(h / 8))); H.put(m, facP, [x, y + h / 2, z]); };
  gb(130, 14, 22, 78, 0, -6); H.box(131, 2, 23, slate, 78, 15, -6, 0.05);
  for (let x = 16; x < 144; x += 6) H.put(new THREE.ConeGeometry(0.5, 3, 4), stoneD, [x, 15.5, 5.3]);
  gb(22, 46, 22, 150, 0, -6); H.box(23, 3, 23, stoneD, 150, 47, -6, 0.05); for (const [dx, dz] of [[-10, -10], [10, -10], [-10, 10], [10, 10]]) H.put(new THREE.ConeGeometry(1.0, 6, 4), stoneD, [150 + dx, 51, -6 + dz]);
  gb(14, 26, 14, 70, 0, -10); H.put(new THREE.ConeGeometry(8, 14, 8), slate, [70, 33, -10]);
  const parl = H.done(); root.add(parl); ol(parl, 0.03);

  // ===================== THE CLOCK TOWER =====================
  const T = new Builder(), facT = new THREE.MeshStandardMaterial({ map: gothic("#dcc898", "#6a6a6a", 3, 6), roughness: 0.85 });
  { const m = new THREE.BoxGeometry(2 * TW, 28, 2 * TW); const uv = m.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i), uv.getY(i) * 3); T.put(m, facT, [0, 14, 0]); }
  T.box(2 * TW + 1.4, 1.2, 2 * TW + 1.4, stoneD, 0, 28.4, 0, 0.05);
  T.box(2 * TW + 1.0, 9.4, 2 * TW + 1.0, stone, 0, 33.6, 0, 0.05);   // the clock stage
  T.box(2 * TW + 1.4, 1.0, 2 * TW + 1.4, stoneD, 0, 38.6, 0, 0.05);
  T.box(2 * TW - 1.0, 4.4, 2 * TW - 1.0, stoneD, 0, 41.3, 0, 0.05);   // the belfry
  for (let s = 0; s < 4; s++) T.at([0, 0, 0], [0, (s * Math.PI) / 2, 0], 1, () => { for (let k = -1; k <= 1; k++) T.box(1.6, 3.2, 0.3, black, k * 3, 41.2, TW - 0.4, 0); });
  T.box(2 * TW, 0.8, 2 * TW, stoneD, 0, 43.9, 0, 0.05);
  T.put(new THREE.ConeGeometry(TW * 1.15, 12, 4), slate, [0, 50.2, 0], [0, Math.PI / 4, 0]); T.cyl(0.12, 5, gold, 0, 58, 0, [0, 0, 0], 8);
  for (const [dx, dz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { T.cyl(0.5, 9, stoneD, dx * (TW + 0.55), 33.6, dz * (TW + 0.55), [0, 0, 0], 8); T.put(new THREE.ConeGeometry(0.8, 3.5, 4), slate, [dx * (TW + 0.55), 40.5, dz * (TW + 0.55)]); T.put(new THREE.ConeGeometry(0.6, 3, 4), gold, [dx * TW, 46, dz * TW]); }
  const tower = T.done(); root.add(tower); ol(tower, 0.025);
  // the dials and the hands (the south face +z is the hero; the others show a fixed time)
  const dial = new THREE.MeshStandardMaterial({ map: dialTex(), emissive: new THREE.Color("#fff6d8"), emissiveIntensity: 0, roughness: 0.6 });
  const hands: { min: THREE.Group; hr: THREE.Group }[] = [];
  for (let s = 0; s < 4; s++) { const f = new THREE.Group(); f.rotation.y = (s * Math.PI) / 2; root.add(f);
    const d = new THREE.Mesh(new THREE.CircleGeometry(DR, 48), dial); d.position.set(0, DIALY, TW + 0.52); f.add(d);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(DR + 0.1, 0.16, 8, 48), gold); ring.position.copy(d.position); f.add(ring);
    const mk = (len: number, w: number) => { const g = new THREE.Group(); g.position.set(0, DIALY, TW + 0.6); const m = new THREE.Mesh(new THREE.BoxGeometry(w, len, 0.06), black); m.position.y = len / 2 - 0.25; g.add(m);
      const tip = new THREE.Mesh(new THREE.ConeGeometry(w * 1.6, w * 3, 4), black); tip.position.y = len - 0.25 + w * 1.4; g.add(tip); f.add(g); return g; };
    hands.push({ min: mk(DR * 0.86, 0.12), hr: mk(DR * 0.55, 0.2) });
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.1, 16), gold); cap.rotation.x = Math.PI / 2; cap.position.set(0, DIALY, TW + 0.66); f.add(cap); }
  // the starlings
  const flock: THREE.Group[] = []; const birdM = mt("#2a2a30");
  for (let i = 0; i < 36; i++) { const b = new THREE.Group(); const body = new THREE.Mesh(new THREE.SphereGeometry(0.07, 8, 6), birdM); body.scale.set(1.6, 1, 1); b.add(body);
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.045, 8, 6), birdM); head.position.set(0.09, 0.04, 0); b.add(head);
    const beak = new THREE.Mesh(new THREE.ConeGeometry(0.015, 0.05, 6), mt("#e8b63a")); beak.rotation.z = -Math.PI / 2; beak.position.set(0.15, 0.04, 0); b.add(beak);
    for (const z of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(0.14, 0.07), new THREE.MeshStandardMaterial({ color: "#2a2a30", side: THREE.DoubleSide })); w.position.set(-0.01, 0.02, z * 0.06); w.name = "w" + z; b.add(w); }
    b.scale.setScalar(1.8); root.add(b); flock.push(b); }

  // ===================== the clock room (full scale) =====================
  const Rb = new Builder(), [rx, rz] = RM, wallM = mt("#c8b898"), iron = mt("#3e6a4e", 0.3), brass = mt("#c8a040", 0.6);
  Rb.box(10, 0.2, 9, mt("#6a5a48"), rx, -0.1, rz, 0); Rb.box(10, 7, 0.3, wallM, rx, 3.5, rz - 3.2, 0); Rb.box(0.3, 7, 9, wallM, rx - 5, 3.5, rz, 0); Rb.box(0.3, 7, 9, wallM, rx + 5, 3.5, rz, 0); Rb.box(10, 0.3, 9, mt("#8a7a62"), rx, 7, rz, 0);
  // the gallery (keepers stand here, level with the penny tray)
  Rb.box(8, 0.2, 3.2, mt("#7a5a3a"), rx, GAL - 0.1, rz + 1.0, 0.02); for (const x of [-3.8, 3.8]) Rb.box(0.2, GAL, 0.2, iron, rx + x, GAL / 2, rz - 0.5, 0);
  Rb.box(8, 0.25, 0.12, iron, rx, GAL - 0.05, rz - 0.6, 0);
  for (let k = 0; k < 8; k++) Rb.box(1.2, 0.2, 0.35, mt("#7a5a3a"), rx + 4.0, 0.2 + k * 0.45, rz + 2.4 - k * 0.0, 0);
  // the movement: a green iron frame with brass wheels, behind the pendulum
  Rb.box(4.4, 0.3, 1.2, iron, rx, PIV[1] + 0.6, rz - 2.1, 0.02); Rb.box(4.4, 0.3, 1.2, iron, rx, PIV[1] - 1.6, rz - 2.1, 0.02);
  for (const x of [-2.1, 2.1]) Rb.box(0.3, 2.5, 1.2, iron, rx + x, PIV[1] - 0.5, rz - 2.1, 0.02);
  Rb.box(0.4, 0.4, 2.2, iron, PIV[0], PIV[1] + 0.2, rz - 2.0, 0.02);   // the pendulum's suspension beam
  const room = Rb.done(); root.add(room); ol(room, 0.012);
  const wheels: THREE.Mesh[] = [];
  for (const [x, y, r] of [[-1.3, -0.4, 0.55], [-0.4, -0.9, 0.35], [0.9, -0.3, 0.6], [1.6, -1.0, 0.3], [0.2, 0.2, 0.28]]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.08, 32), brass); w.rotation.x = Math.PI / 2; w.position.set(rx + x, PIV[1] + y, rz - 1.45); root.add(w); wheels.push(w);
    for (let k = 0; k < 4; k++) { const sp = new THREE.Mesh(new THREE.BoxGeometry(0.05, 2 * r * 0.9, 0.04), brass); sp.rotation.z = (k * Math.PI) / 4; w.add(sp); sp.rotation.x = -Math.PI / 2; } }
  wheels.forEach((w) => ol(w, 0.01));
  // the pendulum
  const pend = new THREE.Group(); pend.position.set(...PIV); root.add(pend);
  { const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, PLEN, 10), mt("#8a8e92", 0.5)); rod.position.y = -PLEN / 2; pend.add(rod);
    const bob = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.26, 0.7, 24), mt("#6a7076", 0.5)); bob.position.y = -PLEN + 0.1; pend.add(bob);
    for (let k = 0; k < 5; k++) { const ring = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.27, 0.04, 24), mt("#9aa0a6", 0.6)); ring.position.y = -PLEN - 0.2 + 0.14 * k; pend.add(ring); }
    const tray = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.015, 24), brass); tray.position.set(0, -TRAY, 0.15); pend.add(tray);
    const arm = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.02, 0.1), brass); arm.position.set(0, -TRAY + 0.002, 0.05); pend.add(arm); ol(pend, 0.008); }
  const coinM = mt("#b8703a", 0.6), coinG = new THREE.CylinderGeometry(0.05, 0.05, 0.012, 20), coins: THREE.Mesh[] = [];
  for (let k = 0; k < 12; k++) { const c = new THREE.Mesh(coinG, coinM); c.position.set(0.004 * Math.sin(k * 2.1), -TRAY + 0.014 + 0.0125 * k, 0.15 + 0.004 * Math.cos(k * 1.7)); pend.add(c); coins.push(c); }
  const fiverC = new THREE.Group(); { const o = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.03, 28), mt("#d8d8dc", 0.7)); const i2 = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.045, 0.032, 24), mt("#d8b040", 0.7)); fiverC.add(o, i2); pend.add(fiverC); }
  const handCoin = new THREE.Mesh(coinG, coinM); root.add(handCoin);
  const lampR = new THREE.PointLight("#ffe2b0", 9, 14, 1.4); lampR.position.set(rx, 6.2, rz + 1); root.add(lampR);

  root.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).receiveShadow = true; });
  INK.color.set("#2a160e");
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);

  const update = (F: number, cam: THREE.PerspectiveCamera, a: Props) => {
    const t = 3 + F / 30;
    pend.rotation.z = swing(F);
    const n = pennies(F); coins.forEach((c, k) => { c.visible = k < Math.ceil(n - 1e-6); if (k === Math.ceil(n) - 1 && n % 1 > 0) { c.position.y = -TRAY + 0.014 + 0.0125 * k + 0.25 * (1 - (n % 1)); } else c.position.y = -TRAY + 0.014 + 0.0125 * k; });
    const fv = fiver(F); fiverC.visible = fv > 0; fiverC.position.set(0, -TRAY + 0.014 + 0.0125 * Math.ceil(n) + 0.02 + 0.3 * (1 - fv), 0.15);
    wheels.forEach((w, k) => { w.rotation.y = (k % 2 ? 1 : -1) * (Math.floor(F / 60) * 0.12 + 0.12 * Math.min(1, (F % 60) / 4)) / (k + 1); });
    const mh = minuteHand(F); hands.forEach((h, k) => { h.min.rotation.z = -(k === 0 ? mh : 0.9 + k); h.hr.rotation.z = -(k === 0 ? (mh / 12 + 4.1) : 4.0 + k * 0.3); });
    // the starlings fly in from the right and settle along the hero minute hand
    const bk = birds(F); flock.forEach((b, i) => { b.visible = bk > 0; if (!bk) return; const along = 0.5 + 2.2 * (i / 36), ang = -mh + Math.PI / 2;
      const px = along * Math.cos(ang), py = DIALY + along * Math.sin(ang) + 0.1 + 0.05 * (i % 2), pz = TW + 0.72 + 0.03 * (i % 3);
      const arr = Math.min(1, Math.max(0, bk * 1.6 - (i / 36) * 0.6)), sx = 14 + 4 * hash(i, 2), sy = DIALY + 6 + 4 * hash(i, 3);
      b.position.set(px + (sx - px) * (1 - arr), py + (sy - py) * (1 - arr), pz + 3 * (1 - arr)); b.rotation.set(0, arr < 1 ? Math.PI : 0.2 * hash(i), 0);
      const flap = arr < 1 ? Math.sin(t * 30 + i) : 0.1; b.children.forEach((c) => { if (c.name === "w1" || c.name === "w-1") c.rotation.x = (c.name === "w1" ? 1 : -1) * (0.3 + 0.9 * flap) + Math.PI / 2; }); });
    handCoin.visible = !!a.coin; if (a.coin) { handCoin.position.set(...a.coin); handCoin.rotation.set(Math.PI / 2 * 0.8, 0, 0); handCoin.scale.setScalar(a.coinBig ? 1.6 : 1); }
    dial.emissiveIntensity = 0;
    lampR.visible = cam.position.x > RM[0] - 40;
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 22, 8); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#4a4a7e", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D, inside: boolean) => applySiteLight(group, inside ? { color: "#ffe2bc", ambient: "#a8a4d6" } : { color: "#fff0d8", ambient: "#b4c2e6" }),
  };
};
