// Puente · THE WORLD: the Golden Gate under construction at golden hour (metres). The deck (y = 0) stops in the air at DECK_END,
// the safety net hangs under it, the bay is 60 m below. Plus the shack with the chalkboard, the rope pile, the forge, the crane with
// its swinging beam, and a small circus tent far away (the tightrope insert). Everything that moves is a pure function of the frame.
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat, mountLight, palette, paintedSky, fog } from "../../kit/light";
import { paintedWood } from "../../kit/painted_wood";
import { inkOutline, INK } from "../../kit/ink";
import { applySiteLight } from "../../kit/character/paint";
import { DECK_END, DECK_W, PLANK_END, NET, WATER_Y, TOWER_X, SHACK, BOARD, ROPES_AT, FORGE_AT, COL1, COL2, CRANE, CIRCUS, WIRE_Y, CNET_Y, D_SCALE } from "./layout";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const sm = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };
const rp = (f: number, a: number, b: number) => sm((f - a) / (b - a));
const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const ORANGE = "#c4452f", ORANGE_D = "#9c3324";

// ---------- the net: a sagging rope grid; dips where somebody lands ----------
export type Dip = { x: number; z: number; f: number; k?: number };
export const netY = (x: number, z: number, dips: Dip[], F: number) => {
  const u = Math.abs(z) / NET.z; let y = NET.y - NET.sag * (1 - u * u);
  for (const d of dips) { const t = F - d.f; if (t < 0 || t > 60) continue; const r2 = (x - d.x) ** 2 + (z - d.z) ** 2;
    y -= (d.k ?? 1) * 0.9 * Math.exp(-r2 / 1.6) * Math.exp(-t / 14) * Math.cos(t * 0.32); }
  return y;
};

// ---------- chalkboard states ----------
type BoardState = { lines: { t: string; c?: string; s?: number }[]; reveal?: number; tally?: number };
const drawBoard = (g: CanvasRenderingContext2D, st: BoardState) => {
  const W = 1024, H = 670; g.fillStyle = "#26352b"; g.fillRect(0, 0, W, H);
  for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(255,255,255,${0.02 + 0.03 * hash(i)})`; g.beginPath(); g.ellipse(hash(i, 2) * W, hash(i, 3) * H, 60 + 80 * hash(i, 4), 14, hash(i, 5), 0, 7); g.fill(); }
  g.strokeStyle = "#8a5a32"; g.lineWidth = 34; g.strokeRect(0, 0, W, H);
  g.textAlign = "center"; g.textBaseline = "middle";
  let total = st.lines.reduce((a, l) => a + l.t.length, 0), left = Math.round(total * (st.reveal ?? 1));
  const n = st.lines.length; st.lines.forEach((l, i) => { const s = l.s ?? 96; g.font = `900 ${s}px "Comic Sans MS", "Segoe Print", "Arial Black", sans-serif`; g.fillStyle = l.c ?? "#f4f1e6";
    const show = l.t.slice(0, Math.max(0, left)); left -= l.t.length; g.fillText(show, W / 2, H * (i + 0.7) / (n + 0.4)); });
  if (st.tally) { g.strokeStyle = "#f4f1e6"; g.lineWidth = 9; g.lineCap = "round"; const N = st.tally;
    for (let i = 0; i < N; i++) { const grp = Math.floor(i / 5), j = i % 5, gx = 110 + (grp % 4) * 210, gy = H * 0.52 + Math.floor(grp / 4) * 120;
      g.beginPath(); if (j < 4) { g.moveTo(gx + j * 30, gy - 42); g.lineTo(gx + j * 30 + 4, gy + 42); } else { g.moveTo(gx - 14, gy + 30); g.lineTo(gx + 112, gy - 28); } g.stroke(); } }
};
export const boardAt = (F: number): BoardState => {
  if (F >= 1763) return { lines: [{ t: "HALFWAY TO HELL CLUB", s: 70, c: "#ffd27a" }, { t: "MEMBERS:", s: 70 }, { t: F >= 1776 ? "1. BIG SAL" : "1. ________", s: 100 }], reveal: 1 };
  if (F >= 1635) return { lines: [{ t: "HALFWAY TO HELL CLUB", s: 70, c: "#ffd27a" }, { t: "MEMBERS:", s: 70 }, { t: "1. ________", s: 100 }], reveal: 1 };
  if (F >= 1151) return { lines: [{ t: "FEAR", s: 150 }, { t: "= SLOW", s: 150, c: "#ffb4a0" }], reveal: rp(F, 1165, 1200) };
  if (F >= 438) return { lines: [{ t: "$35,000,000", s: 110, c: "#ffd27a" }, { t: " ", s: 60 }, { t: " ", s: 60 }], tally: Math.round(35 * rp(F, 446, 492)) };
  if (F >= 291) return { lines: [{ t: "THE RULE:", s: 90, c: "#ffd27a" }, { t: "1 MAN =", s: 120 }, { t: "$1,000,000", s: 120 }], reveal: 0.3 + 0.7 * rp(F, 291, 345) };
  return { lines: [{ t: "THE RULE:", s: 90, c: "#ffd27a" }, { t: "", s: 120 }, { t: "", s: 120 }], reveal: 1 };
};

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.02;
  const P = palette("#f6e7d2", "#5a78b8", "#ff9a52");
  // golden hour: a low warm sun from the front right, a cool lavender sky fill
  const L = mountLight(scene, gl, P, { sun: [0.55, 0.34, 0.76], strength: 2.9, fill: 1.25, warm: "#ffd9a8", soft: 1.4, skyCol: "#b9b8f0", groundCol: "#e8c9a6", map: 4096 });
  P.skyTop.set("#6f9ad8"); P.horizon.set("#f3cfae");
  paintedSky(scene, P, L.sunDir, { halo: 1.1 }); fog(scene, P, 30, 420);
  const root = new THREE.Group(); scene.add(root);
  const B = new Builder(), steel = mt(ORANGE, 0.25), steelD = mt(ORANGE_D, 0.2), wood = paintedWood({ base: "#b68a5c", width: 0.22, len: 2.4, metres: 2, grain: 1, variation: 0.12, nails: true });
  // ===== the deck: two side girders, cross beams every 1.5 m, planks only up to PLANK_END (the open end is just beams) =====
  const z2 = DECK_W / 2;
  for (const s of [-1, 1]) { B.box(DECK_END + 60, 0.55, 0.16, steel, (DECK_END - 60) / 2, -0.275, s * z2, 0.02); B.box(DECK_END + 60, 0.05, 0.34, steelD, (DECK_END - 60) / 2, -0.025, s * z2, 0.01); }
  for (let x = DECK_END - 0.1; x > -60; x -= 1.5) B.box(0.18, 0.32, DECK_W, steel, x, -0.16, 0, 0.015);
  for (let x = DECK_END - 0.85; x > -60; x -= 3) for (const s of [-1, 1]) B.box(2.1, 0.06, 0.06, steelD, x, -0.4, s * 0.8, 0.01, [0, s * 0.9, 0]);
  const planks = new Builder(); planks.box(60 + PLANK_END, 0.05, DECK_W - 0.4, wood, (PLANK_END - 60) / 2, 0.005, 0, 0.01);
  // rivet heads along the girders
  for (let x = DECK_END - 0.3; x > -20; x -= 0.25) for (const s of [-1, 1]) B.ball(0.018, steelD, x, -0.12, s * (z2 + 0.085), [1, 1, 0.5]);
  // ===== the tower (rises from the water far below) and the main cables with suspenders =====
  const TW = 1.4;
  for (const s of [-1, 1]) { B.box(TW, 140, TW * 1.2, steel, TOWER_X, WATER_Y + 70 + 10, s * 3.2, 0.05);
    for (let k = 0; k < 6; k++) B.box(TW * 1.25, 4 + k, 0.25, steelD, TOWER_X, WATER_Y + 25 + k * 22, s * 3.2 + s * 0.72, 0.02); }
  for (const y of [8, 30, 52, 74]) B.box(TW * 0.9, 3.5, 6.4, steel, TOWER_X, y, 0, 0.05);
  B.box(TW * 1.4, 3, TW * 1.6, steelD, TOWER_X, 90, -3.2, 0.05); B.box(TW * 1.4, 3, TW * 1.6, steelD, TOWER_X, 90, 3.2, 0.05);
  const cableP = (x: number) => { const t = (x - TOWER_X) / (DECK_END + 40 - TOWER_X); return 88 - 84 * (1 - Math.pow(1 - t, 2)); };
  for (const s of [-1, 1]) { const pts: THREE.Vector3[] = []; for (let x = TOWER_X; x <= DECK_END + 40; x += 1) pts.push(new THREE.Vector3(x, cableP(x), s * 2.2));
    B.put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 120, 0.22, 8), mt("#8d3a2c", 0.3));
    const back: THREE.Vector3[] = []; for (let x = TOWER_X; x >= TOWER_X - 80; x -= 2) back.push(new THREE.Vector3(x, 88 - 84 * Math.pow((TOWER_X - x) / 80, 1.3), s * 2.2));
    B.put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(back), 60, 0.22, 8), mt("#8d3a2c", 0.3));
    for (let x = TOWER_X + 3; x < -15; x += 3) { const h = cableP(x); B.cyl(0.03, h, mt("#7a3326", 0.3), x, h / 2, s * 1.9, [0, 0, 0], 6); } }
  // the far tower, half built, in the haze
  for (const s of [-1, 1]) B.box(TW, 110, TW * 1.2, steel, 70, WATER_Y + 55, s * 3.2, 0.05);
  // ===== the columns the riveters hold (suspender anchors), the forge, the rope pile, the crane =====
  for (const [cx, cz] of [COL1, COL2]) { B.box(0.2, 2.6, 0.2, steel, cx, 1.3, cz, 0.02); B.box(0.34, 0.06, 0.34, steelD, cx, 0.03, cz, 0.01);
    for (let y = 0.4; y < 2.5; y += 0.22) for (const s of [-1, 1]) B.ball(0.02, steelD, cx + s * 0.07, y, cz + 0.105, [1, 1, 0.5]); }
  B.cyl(0.22, 0.6, mt("#3d3a3a", 0.4), FORGE_AT[0], 0.3, FORGE_AT[1], [0, 0, 0], 16, 0.3);
  for (let i = 0; i < 4; i++) B.cyl(0.03, 0.62, mt("#3d3a3a", 0.4), FORGE_AT[0] + 0.18 * Math.cos(i * 1.57), 0.31, FORGE_AT[1] + 0.18 * Math.sin(i * 1.57), [0.15 * Math.sin(i * 1.57), 0, -0.15 * Math.cos(i * 1.57)], 6);
  const coals = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.27, 0.04, 16), new THREE.MeshStandardMaterial({ color: "#ff7a2a", emissive: new THREE.Color("#ff5a10"), emissiveIntensity: 2.2 }));
  coals.position.set(FORGE_AT[0], 0.6, FORGE_AT[1]); root.add(coals);
  // rope pile: big coils + a crate
  for (let i = 0; i < 7; i++) { const a = i * 0.9, r = i < 4 ? 0.55 : 0.3; B.put(new THREE.TorusGeometry(0.34, 0.09, 10, 28), mt("#d9b27a", 0.1), [ROPES_AT[0] + r * Math.cos(a), 0.09 + (i < 4 ? 0 : 0.18) + (i === 6 ? 0.18 : 0), ROPES_AT[1] + r * Math.sin(a) * 0.6], [Math.PI / 2, 0, 0]); }
  B.box(0.9, 0.6, 0.6, wood, ROPES_AT[0] - 1.2, 0.3, ROPES_AT[1] - 0.1, 0.02);
  // crane: mast, boom, cable (the beam hangs from the tip, placed every frame)
  const [bx, bz] = CRANE.base, [tx, tz] = CRANE.tip;
  B.box(0.18, CRANE.h, 0.18, steelD, bx, CRANE.h / 2, bz, 0.02); B.box(0.9, 0.4, 0.9, mt("#5a5a60", 0.3), bx, 0.2, bz, 0.03);
  const bl = Math.hypot(tx - bx, tz - bz); B.box(bl, 0.14, 0.14, steelD, (bx + tx) / 2, CRANE.h - 0.1, (bz + tz) / 2, 0.02, [0, -Math.atan2(tz - bz, tx - bx), 0]);
  // ===== the shack with the chalkboard =====
  const [sx, sz] = SHACK.c, front = sz + SHACK.d / 2;
  B.box(SHACK.w, SHACK.h, SHACK.d, mt("#8a6a4a", 0.05), sx, SHACK.h / 2, sz, 0.03);
  B.box(SHACK.w + 0.3, 0.12, SHACK.d + 0.4, mt("#5a4a3a", 0.1), sx, SHACK.h + 0.06, sz, 0.02, [0.08, 0, 0]);
  B.box(0.6, 1.9, 0.05, mt("#5c4330", 0.05), sx + 0.6, 0.95, front + 0.01, 0.01);
  for (let i = -3; i <= 3; i++) B.box(0.02, SHACK.h - 0.1, 0.02, mt("#6a4f36"), sx + i * 0.27, SHACK.h / 2, front + 0.005, 0);
  const built = B.done(); root.add(built); const pl = planks.done(); root.add(pl);
  inkOutline(built, { width: 0.012, min: 1.5, max: 4.5 }); INK.color.set("#2a160e");
  const boardCanvas = document.createElement("canvas"); boardCanvas.width = 1024; boardCanvas.height = 670;
  const boardTex = new THREE.CanvasTexture(boardCanvas); boardTex.colorSpace = THREE.SRGBColorSpace; boardTex.anisotropy = 8;
  const board = new THREE.Mesh(new THREE.PlaneGeometry(BOARD.w, BOARD.w * 670 / 1024), new THREE.MeshStandardMaterial({ map: boardTex, roughness: 0.9 }));
  board.position.set(BOARD.c[0], BOARD.c[1], front + 0.04); root.add(board);
  let boardKey = "";
  // the club banner over the shack
  const banT = cv(1024, 200, (g) => { g.fillStyle = "#f2e2b8"; g.fillRect(0, 0, 1024, 200); g.strokeStyle = "#8a2a1e"; g.lineWidth = 14; g.strokeRect(7, 7, 1010, 186);
    g.fillStyle = "#8a2a1e"; g.font = "900 92px 'Arial Black', Arial"; g.textAlign = "center"; g.fillText("HALFWAY TO HELL CLUB", 512, 132); });
  const banner = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 0.5), new THREE.MeshStandardMaterial({ map: banT, roughness: 0.8, side: THREE.DoubleSide })); banner.position.set(sx, SHACK.h + 0.5, front + 0.05); root.add(banner);
  // ===== the net =====
  const NX = 90, NZ = 16, nGeo = new THREE.PlaneGeometry(NET.x1 - NET.x0, 2 * NET.z, NX, NZ); nGeo.rotateX(-Math.PI / 2); nGeo.translate((NET.x0 + NET.x1) / 2, 0, 0);
  const netT = cv(256, 256, (g) => { g.clearRect(0, 0, 256, 256); g.strokeStyle = "#e9d6ad"; g.lineWidth = 9; g.strokeRect(0, 0, 256, 256);
    g.strokeStyle = "rgba(90,60,30,0.6)"; g.lineWidth = 3; g.strokeRect(5, 5, 246, 246); }); netT.wrapS = netT.wrapT = THREE.RepeatWrapping; netT.repeat.set((NET.x1 - NET.x0) / 0.42, 2 * NET.z / 0.42);
  const netMesh = new THREE.Mesh(nGeo, new THREE.MeshStandardMaterial({ map: netT, transparent: true, alphaTest: 0.25, side: THREE.DoubleSide, roughness: 0.9 })); netMesh.castShadow = true; netMesh.receiveShadow = true; root.add(netMesh);
  const nPos = nGeo.attributes.position as THREE.BufferAttribute, nX0 = Float32Array.from(nPos.array as Float32Array);
  // edge ropes and hangers from the girders to the net edges
  const hangers: THREE.Mesh[] = []; const hangM = mt("#c9a46a", 0.1);
  for (let x = NET.x0 + 1; x <= NET.x1; x += 2.5) for (const s of [-1, 1]) { const h = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 1, 6), hangM); root.add(h); hangers.push(Object.assign(h, { userData: { x: Math.min(x, DECK_END - 0.2), nx: x, s } })); }
  // ===== the water far below (dark with sparkles), hills and the city in the haze =====
  const waterT = cv(512, 512, (g) => { g.fillStyle = "#2f6a8c"; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 400; i++) { g.fillStyle = `rgba(255,235,200,${0.08 + 0.25 * hash(i)})`; g.fillRect(hash(i, 2) * 512, hash(i, 3) * 512, 6 + 20 * hash(i, 4), 2); } });
  waterT.wrapS = waterT.wrapT = THREE.RepeatWrapping; waterT.repeat.set(60, 60);
  const water = new THREE.Mesh(new THREE.PlaneGeometry(2000, 2000), new THREE.MeshStandardMaterial({ map: waterT, roughness: 0.35, metalness: 0.1 })); water.rotation.x = -Math.PI / 2; water.position.y = WATER_Y; root.add(water);
  const H = new Builder();
  for (let i = 0; i < 9; i++) { const a = -0.5 + i * 0.4; H.put(new THREE.ConeGeometry(60 + 40 * hash(i), 40 + 50 * hash(i, 2), 7), mt(i % 2 ? "#a8945e" : "#8b8a55"), [Math.cos(a) * 260 - 60, WATER_Y + 15, -220 - 60 * hash(i, 3)], [0, hash(i, 4), 0]); }
  for (let i = 0; i < 6; i++) H.put(new THREE.ConeGeometry(70, 70, 7), mt("#9c8a60"), [-160 + i * 70, WATER_Y + 20, 240 + 40 * hash(i, 6)]);
  for (let i = 0; i < 40; i++) H.box(4 + 6 * hash(i), 6 + 22 * hash(i, 2), 5, mt(hash(i, 3) > 0.5 ? "#e8dccb" : "#c9b8a6"), 120 + i * 5, WATER_Y + 3 + 8 * hash(i, 2), -150 + 30 * hash(i, 4), 0);
  root.add(H.done(false));
  // ===== the circus tent (tightrope insert) =====
  const circus = new THREE.Group(); circus.position.set(...CIRCUS); root.add(circus);
  const tentT = cv(512, 64, (g) => { for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? "#c9302c" : "#f3e6cf"; g.fillRect(i * 32, 0, 32, 64); } }); tentT.wrapS = THREE.RepeatWrapping; tentT.repeat.set(3, 1);
  const tent = new THREE.Mesh(new THREE.CylinderGeometry(9, 9, 9, 48, 1, true), new THREE.MeshStandardMaterial({ map: tentT, side: THREE.BackSide, roughness: 0.9 })); tent.position.y = 4.5; circus.add(tent);
  const roof = new THREE.Mesh(new THREE.ConeGeometry(9, 4, 48, 1, true), new THREE.MeshStandardMaterial({ map: tentT, side: THREE.BackSide, roughness: 0.9 })); roof.position.y = 11; circus.add(roof);
  const CB = new Builder(); CB.cyl(9, 0.1, mt("#c8a46e"), 0, -0.05, 0, [0, 0, 0], 48);
  for (const s of [-1, 1]) { CB.box(0.25, WIRE_Y + 1.2, 0.25, mt("#6a4a8a", 0.3), s * 5, (WIRE_Y + 1.2) / 2, 0, 0.03); CB.box(0.8, 0.1, 0.8, mt("#6a4a8a", 0.3), s * 4.7, WIRE_Y - 0.08, 0, 0.02); }
  CB.cyl(0.012, 10, mt("#2a2a2a", 0.6), 0, WIRE_Y, 0, [0, 0, Math.PI / 2], 6);
  const cB = CB.done(); circus.add(cB); inkOutline(cB, { width: 0.012, min: 1.5, max: 4.5 });
  const cnetGeo = new THREE.PlaneGeometry(10, 3, 30, 8); cnetGeo.rotateX(-Math.PI / 2);
  const cnetT = netT.clone(); cnetT.repeat.set(10 / 0.3, 3 / 0.3); cnetT.needsUpdate = true;
  const cnet = new THREE.Mesh(cnetGeo, new THREE.MeshStandardMaterial({ map: cnetT, transparent: true, alphaTest: 0.25, side: THREE.DoubleSide })); cnet.position.y = CNET_Y; circus.add(cnet);
  const spot = new THREE.PointLight("#fff0c8", 30, 14, 1.6); spot.position.set(0, 7, 3); circus.add(spot);
  // ===== moving props =====
  const beamG = new THREE.Group(); root.add(beamG);   // pivot at the crane tip
  const beamM = new THREE.Mesh(new THREE.BoxGeometry(2.4, 0.3, 0.2), steel); beamM.castShadow = true; beamM.position.y = -CRANE.hang; beamG.add(beamM);
  const beamCable = new THREE.Mesh(new THREE.CylinderGeometry(0.015, 0.015, CRANE.hang, 6), mt("#2a2a2a", 0.5)); beamCable.position.y = -CRANE.hang / 2; beamG.add(beamCable);
  beamG.position.set(tx, CRANE.h - 0.15, tz);
  const hammer = new THREE.Group(); { const h = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.06, 0.38), mt("#3a3a3a", 0.6)); h.position.z = 0.12; const head = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.1, 0.16), mt("#5a5a5a", 0.7)); head.position.z = 0.32; hammer.add(h, head); } root.add(hammer);
  const rope = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 1, 6), hangM); root.add(rope);
  const fish = new THREE.Group(); { const body = new THREE.Mesh(new THREE.SphereGeometry(0.16, 16, 10), mt("#7ab0c8", 0.5)); body.scale.set(1.6, 0.8, 0.4); const tail = new THREE.Mesh(new THREE.ConeGeometry(0.12, 0.2, 3), mt("#5a90a8", 0.4)); tail.rotation.z = Math.PI / 2; tail.position.x = -0.3; const eye = new THREE.Mesh(new THREE.SphereGeometry(0.025, 8, 6), mt("#111111")); eye.position.set(0.15, 0.04, 0.06); fish.add(body, tail, eye); } root.add(fish);
  const sparks: THREE.Mesh[] = []; for (let i = 0; i < 14; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.018, 6, 4), new THREE.MeshBasicMaterial({ color: "#ffd060", toneMapped: false })); root.add(s); sparks.push(s); }
  root.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).receiveShadow = true; });
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);

  const update = (F: number, dips: Dip[], a: { hammer?: [number, number, number] | null; hammerAng?: number; rope?: [[number, number, number], [number, number, number]] | null; fish?: [number, number, number] | null; sparkAt?: [number, number, number] | null; beamSwing: number; beamOn?: boolean }) => {
    beamG.visible = !!a.beamOn;
    // board
    const st = boardAt(F), key = JSON.stringify(st); if (key !== boardKey) { boardKey = key; drawBoard(boardCanvas.getContext("2d")!, st); boardTex.needsUpdate = true; }
    banner.visible = F >= 1635;
    // net
    for (let i = 0; i < nPos.count; i++) { const x = nX0[i * 3], z = nX0[i * 3 + 2]; nPos.setY(i, netY(x, z, dips, F)); } nPos.needsUpdate = true; nGeo.computeVertexNormals();
    for (const h of hangers) { const { x, nx, s } = h.userData as { x: number; nx: number; s: number }; const top = new THREE.Vector3(x, -0.45, s * DECK_W / 2), bot = new THREE.Vector3(nx, netY(nx, s * NET.z, dips, F), s * NET.z);
      const d = bot.clone().sub(top); h.position.copy(top).addScaledVector(d, 0.5); h.scale.set(1, d.length(), 1); h.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); }
    cnet.visible = !(F >= 1284 && F < 1340); if (F >= 1284 && F < 1300) { cnet.visible = true; cnet.position.y = CNET_Y - 4 * rp(F, 1284, 1296); } else cnet.position.y = CNET_Y;
    coals.material.emissiveIntensity = 2 + 0.5 * Math.sin(F * 0.7);
    // crane beam: a gentle sway, then the gust swings it towards the end of the deck
    beamG.rotation.set(0.05 * Math.sin(F * 0.05) + a.beamSwing * 0.55, 0, 0.04 * Math.sin(F * 0.07) - a.beamSwing * 0.25);
    hammer.visible = !!a.hammer; if (a.hammer) { hammer.position.set(...a.hammer); hammer.rotation.set(a.hammerAng ?? 0, 0, 0); }
    rope.visible = !!a.rope; if (a.rope) { const p = new THREE.Vector3(...a.rope[0]), q = new THREE.Vector3(...a.rope[1]), d = q.clone().sub(p); rope.position.copy(p).addScaledVector(d, 0.5); rope.scale.set(1, d.length(), 1); rope.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); }
    fish.visible = !!a.fish; if (a.fish) { fish.position.set(...a.fish); fish.rotation.set(0.2 * Math.sin(F * 0.6), 0.3, 0.9 + 0.25 * Math.sin(F * 0.9)); }
    sparks.forEach((s, i) => { s.visible = !!a.sparkAt; if (!a.sparkAt) return; const t = ((F * 1.7 + i * 7) % 12) / 12, ang = hash(i) * 6.28;
      s.position.set(a.sparkAt[0] + Math.cos(ang) * 0.5 * t, a.sparkAt[1] + 0.25 * t - 0.9 * t * t, a.sparkAt[2] + Math.sin(ang) * 0.3 * t + 0.25 * t); s.scale.setScalar(1 - t); });
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 14, 6); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#3d3a78", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D, F: number) => applySiteLight(group, F >= 1216 && F < 1340 ? { color: "#ffe8c8", ambient: "#c9a6c8" } : { color: "#ffe0b8", ambient: "#b4b0ea" }),
  };
};
