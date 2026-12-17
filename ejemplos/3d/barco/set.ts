// Barco · THE WORLD (metres): a 1770s harbour (stone quay, warehouses, the kid's ship hauled out on a cradle getting its copper,
// the rival's ship moored), the admiral's office, the open-sea race (two ships), the view under the hulls, the worm close-up
// and the leaking hold. Everything that moves is a pure function of the frame.
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat, mountLight, palette, paintedSky, fog } from "../../kit/light";
import { paintedWood, paintedStone } from "../../kit/painted_wood";
import { inkOutline, INK } from "../../kit/ink";
import { Sea } from "../../kit/sea";
import { applySiteLight } from "../../kit/character/paint";
import { buildShip, SLOOP, type ShipOpts } from "../../examples/pirate_ship/ship";
import { deckBarrel } from "../../examples/pirate_ship/props";
import { PRESETS } from "../../examples/pirate_ship/lights";
import { QUAY_Y, DOCK, MOOR, OFFICE, SEA, HOLD, WORM, D_SCALE, kidX, rivalX } from "./layout";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const sm = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };
const rp = (f: number, a: number, b: number) => sm((f - a) / (b - a));
const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };

const KID_SHIP: ShipOpts = { ...SLOOP, hull: { tint: "#8a5630" }, stripes: [{ y0: 1.68, y1: 1.86, color: "#2f6fb0" }], sail: "#f3e9d2", lanterns: [], flag: false };
const RIVAL_SHIP: ShipOpts = { ...SLOOP, hull: { tint: "#7a4a2a" }, stripes: [{ y0: 1.68, y1: 1.86, color: "#b8402e" }], sail: "#efe2c4", lanterns: [], flag: false };

/** copper plates: a canvas of overlapping rows of rounded sheets with nail heads */
const copperTex = () => { const t = cv(512, 512, (g) => {
  g.fillStyle = "#7a3a18"; g.fillRect(0, 0, 512, 512);
  for (let r = 0; r < 8; r++) for (let c = 0; c < 5; c++) { const x = c * 108 + (r % 2) * 54 - 20, y = r * 64, k = 0.85 + 0.3 * hash(r * 9 + c);
    g.fillStyle = `rgb(${Math.round(240 * k)},${Math.round(140 * k)},${Math.round(70 * k)})`; g.beginPath(); g.roundRect(x + 3, y + 3, 102, 60, 8); g.fill();
    g.strokeStyle = "rgba(90,40,15,0.75)"; g.lineWidth = 4; g.stroke();
    g.fillStyle = "rgba(255,220,170,0.35)"; g.fillRect(x + 10, y + 8, 60, 6);
    g.fillStyle = "#6a3518"; for (let n = 0; n < 6; n++) { g.beginPath(); g.arc(x + 12 + n * 17, y + 54, 3, 0, 7); g.fill(); } } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };

export type BarcoProps = { hammer?: [number, number, number] | null; hammerAng?: number; pan?: [number, number, number] | null };

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.02; gl.localClippingEnabled = true;
  const P = palette("#f6ead8", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.5, 0.55, 0.68], strength: 3.2, fill: 1.35, warm: "#ffe6c0", soft: 1.5, skyCol: "#c8d8f4", groundCol: "#ead2b0", map: 4096 });
  P.skyTop.set("#4f8fe0"); P.horizon.set("#f6dcc0");
  const sky = paintedSky(scene, P, L.sunDir, { halo: 0.9 }); fog(scene, P, 60, 900);
  const baseFog = (scene.fog as THREE.Fog).color.clone();
  const root = new THREE.Group(); scene.add(root);
  const sea = new Sea(root); const SEAC = PRESETS.afternoon.sea;
  const wood = paintedWood({ base: "#a77b4e", width: 0.22, len: 2.4, metres: 2, grain: 1, variation: 0.12, nails: true });
  const woodDark = paintedWood({ base: "#6e4526", width: 0.2, len: 2.0, metres: 2, grain: 1, variation: 0.1 });
  const stone = paintedStone({ base: "#b8ab94", metres: 1.6, cracks: 0.6, seed: 3 });

  // ===================== HARBOUR =====================
  const B = new Builder();
  B.box(90, 6, 60, stone, 0, QUAY_Y - 3, -33, 0.05);                            // the quay (front edge at z = -3)
  for (let x = -40; x <= 40; x += 6) B.cyl(0.18, 0.5, mt("#3a3a40", 0.4), x, QUAY_Y + 0.25, -3.4, [0, 0, 0], 12, 0.12);   // bollards
  B.box(90, 0.25, 0.5, mt("#8a7e6a"), 0, QUAY_Y + 0.05, -3.25, 0.02);           // kerb
  // warehouses
  for (let i = 0; i < 7; i++) { const x = -36 + i * 12, h = 6 + 3 * hash(i), c = ["#c9a27a", "#b8846a", "#d8c09a", "#a8865e"][i % 4];
    B.box(10, h, 8, mt(c), x, QUAY_Y + h / 2, -30, 0.04); B.box(10.6, 0.5, 9, mt("#7a3a2a"), x, QUAY_Y + h + 0.6, -30, 0.03, [0.3, 0, 0]);
    for (let w = -1; w <= 1; w++) B.box(1.2, 1.6, 0.1, mt("#3a2a20"), x + w * 3, QUAY_Y + h * 0.55, -25.95, 0.01); }
  // the cradle and slipway under the hauled-out ship
  for (let x = -6; x <= 6; x += 2) { B.box(0.5, DOCK.y - 1.55 - QUAY_Y, 4, woodDark, DOCK.x + x, (DOCK.y - 1.55 + QUAY_Y) / 2, DOCK.z, 0.02); }
  for (const s of [-1, 1]) for (let x = -5; x <= 5; x += 2.5) B.box(0.18, 2.6, 0.18, woodDark, DOCK.x + x, QUAY_Y + 1.3, DOCK.z + s * 2.6, 0.01, [s * 0.35, 0, 0]);
  // scaffolding plank where the kid works
  B.box(8, 0.12, 0.9, wood, DOCK.x - 1, QUAY_Y + 0.02, DOCK.z + 3.0, 0.01);
  const harbor = B.done(); root.add(harbor); inkOutline(harbor, { width: 0.014, min: 1.5, max: 4.5 });
  // barrels, crates, copper sheets pile
  const props = new THREE.Group(); root.add(props);
  for (let i = 0; i < 6; i++) { const b = deckBarrel(0.9, i % 2 ? "#cc8c40" : "#b97a38"); b.position.set(-9 + (i % 3) * 0.9, QUAY_Y, -6 + Math.floor(i / 3) * 0.9); b.rotation.y = i; props.add(b); }
  const PB = new Builder(); for (let i = 0; i < 4; i++) PB.box(1, 0.8, 1, wood, 9 + i * 1.1, QUAY_Y + 0.4, -6.5 + (i % 2) * 0.4, 0.03);
  const sheets = new THREE.MeshStandardMaterial({ map: copperTex(), metalness: 0.55, roughness: 0.38 });
  for (let i = 0; i < 6; i++) PB.box(1.1, 0.03, 0.6, sheets, -3.6, QUAY_Y + 0.02 + i * 0.03, -6.6, 0.005, [0, 0.1 * i, 0]);
  const pb = PB.done(); props.add(pb); inkOutline(pb, { width: 0.012, min: 1.5, max: 4.5 });

  // the ships: hauled-out (kid, harbour), moored (rival, harbour), and the two at sea
  const K1 = buildShip(KID_SHIP); K1.g.position.set(DOCK.x, DOCK.y, DOCK.z); root.add(K1.g);
  const R1 = buildShip(RIVAL_SHIP); R1.g.position.set(MOOR.x, 0, MOOR.z); root.add(R1.g);
  const K2 = buildShip(KID_SHIP); root.add(K2.g);
  const R2 = buildShip(RIVAL_SHIP); root.add(R2.g);
  for (const s of [K1, R1, K2, R2]) { s.sides.forEach((m) => { m.castShadow = false; }); inkOutline(s.g, { width: 0.02, min: 2.5, max: 6 }); }
  // copper skins (clones of the two hull skins), clipped to the part below the level
  const cTex = copperTex(); cTex.repeat.set(0.9, 0.9);
  const mkSkin = (ship: ReturnType<typeof buildShip>) => { const plane = new THREE.Plane(new THREE.Vector3(0, -1, 0), 0);
    const m = new THREE.MeshStandardMaterial({ map: cTex, metalness: 0.5, roughness: 0.36, clippingPlanes: [plane], side: THREE.DoubleSide });
    ship.sides.slice(0, 2).forEach((h) => { const c = new THREE.Mesh(h.geometry, m); c.scale.set(1.004, 1.004, 1.012); ship.g.add(c); });
    return { plane, m }; };
  const k1Skin = mkSkin(K1), k2Skin = mkSkin(K2);
  // barnacles and weed on the rival's hull (grow during the voyage)
  const barn = new THREE.Group(); R2.g.add(barn);
  const barnM = mt("#dcd6c4", 0.1), weedM = new THREE.MeshStandardMaterial({ color: "#3f8a3a", roughness: 0.9, side: THREE.DoubleSide, transparent: true, opacity: 0.95 });
  for (let i = 0; i < 260; i++) { const x = -6.8 + 13.2 * hash(i), y = -1.35 + 1.25 * hash(i, 2), s = hash(i, 3) > 0.5 ? 1 : -1, hb = R2.halfBeam(x) * (0.55 + 0.45 * (y + 1.35) / 1.25);
    const c = new THREE.Mesh(new THREE.ConeGeometry(0.06 + 0.06 * hash(i, 4), 0.09, 7), barnM); c.position.set(x, y, s * hb); c.rotation.x = s * Math.PI / 2; c.userData.k = hash(i, 5); barn.add(c); }
  for (let i = 0; i < 70; i++) { const x = -6.5 + 12.6 * hash(i, 7), s = hash(i, 8) > 0.5 ? 1 : -1, hb = R2.halfBeam(x) * 0.8;
    const w = new THREE.Mesh(new THREE.PlaneGeometry(0.12, 0.9 + 0.9 * hash(i, 9)), weedM); w.position.set(x, -0.8 - 0.4 * hash(i, 10), s * (hb + 0.03)); w.rotation.y = s > 0 ? 0 : Math.PI; w.userData.k = hash(i, 11); barn.add(w); }
  // the poison film: a faint green glow over the copper (underwater shots)
  const glowM = new THREE.MeshBasicMaterial({ color: "#5cffb0", transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending });
  K2.sides.slice(0, 2).forEach((h) => { const c = new THREE.Mesh(h.geometry, glowM); c.scale.set(1.03, 1.02, 1.06); c.position.y = -0.02; K2.g.add(c); });

  // ===================== OFFICE =====================
  const OB = new Builder(), [ox, oz] = OFFICE;
  const oak = paintedWood({ base: "#8a5a34", width: 0.18, len: 2.0, metres: 1.5, grain: 1, variation: 0.1 });
  OB.box(9, 0.1, 9, oak, ox, -0.05, oz, 0.01);
  OB.box(9, 4, 0.2, mt("#2e4a6e"), ox, 2, oz - 3, 0.02); OB.box(0.2, 4, 9, mt("#2e4a6e"), ox - 4.5, 2, oz, 0.02); OB.box(0.2, 4, 9, mt("#2e4a6e"), ox + 4.5, 2, oz, 0.02);
  OB.box(9, 0.3, 0.3, mt("#d9b36a", 0.4), ox, 3.6, oz - 2.85, 0.02);
  OB.box(2.6, 0.1, 1.1, oak, ox - 0.4, 0.82, oz - 0.6, 0.02); for (const sx of [-1, 1]) for (const sz of [-1, 1]) OB.box(0.1, 0.8, 0.1, oak, ox - 0.4 + sx * 1.2, 0.4, oz - 0.6 + sz * 0.45, 0.01);
  OB.box(0.9, 1.6, 0.6, oak, ox + 2.8, 0.8, oz - 2.5, 0.02);   // cabinet
  OB.cyl(0.03, 0.4, mt("#111"), ox - 1.2, 1.05, oz - 0.6, [0.4, 0, 0.2], 6);   // quill
  OB.box(0.2, 0.06, 0.2, mt("#222"), ox - 1.2, 0.9, oz - 0.6, 0.01);           // inkpot
  const office = OB.done(); root.add(office); inkOutline(office, { width: 0.012, min: 1.5, max: 4.5 });
  const win = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 2.2), new THREE.MeshBasicMaterial({ map: cv(512, 470, (g) => { const gr = g.createLinearGradient(0, 0, 0, 470); gr.addColorStop(0, "#7fb2ea"); gr.addColorStop(0.62, "#f6dcc0"); gr.addColorStop(0.63, "#2f88b0"); gr.addColorStop(1, "#1d5f86"); g.fillStyle = gr; g.fillRect(0, 0, 512, 470);
    for (let i = 0; i < 3; i++) { const x = 90 + i * 150; g.fillStyle = "#5a3a22"; g.fillRect(x, 270, 90, 26); g.fillStyle = "#f3e9d2"; g.beginPath(); g.moveTo(x + 45, 140); g.lineTo(x + 45, 266); g.lineTo(x + 95, 266); g.fill(); }
    g.strokeStyle = "#e7c27a"; g.lineWidth = 22; g.strokeRect(0, 0, 512, 470); g.beginPath(); g.moveTo(256, 0); g.lineTo(256, 470); g.moveTo(0, 235); g.lineTo(512, 235); g.stroke(); }) }));
  win.position.set(ox + 1.6, 2.1, oz - 2.88); root.add(win);
  const map = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.1), new THREE.MeshStandardMaterial({ map: cv(512, 352, (g) => { g.fillStyle = "#ecd9a8"; g.fillRect(0, 0, 512, 352); g.fillStyle = "#8fb07a";
    for (let i = 0; i < 6; i++) { g.beginPath(); g.ellipse(80 + 70 * i, 120 + 60 * Math.sin(i * 2), 50, 30, i, 0, 7); g.fill(); } g.strokeStyle = "#b8402e"; g.lineWidth = 6; g.setLineDash([14, 10]); g.beginPath(); g.moveTo(40, 300); g.bezierCurveTo(200, 200, 300, 330, 480, 60); g.stroke(); }) }));
  map.position.set(ox - 2.4, 2.2, oz - 2.88); root.add(map);
  const lampO = new THREE.PointLight("#ffd9a0", 8, 9, 1.6); lampO.position.set(ox - 0.5, 3, oz + 0.5); root.add(lampO);
  // the long bill unrolling from the admiral's hand (placed by the update)
  const billT = cv(256, 1024, (g) => { g.fillStyle = "#f4ead0"; g.fillRect(0, 0, 256, 1024); g.fillStyle = "#3a2a1a"; g.font = "bold 34px serif"; g.fillText("COPPER", 40, 60);
    for (let i = 0; i < 24; i++) { g.fillStyle = "#6a5a4a"; g.fillRect(30, 100 + i * 38, 130, 6); g.fillStyle = "#a0302a"; g.font = "bold 28px serif"; g.fillText("£" + (100 + 37 * i), 170, 112 + i * 38); } });
  const bill = new THREE.Mesh(new THREE.PlaneGeometry(0.36, 1.44), new THREE.MeshStandardMaterial({ map: billT, side: THREE.DoubleSide, roughness: 0.9 })); root.add(bill);

  // ===================== HOLD =====================
  const HB = new Builder(), [hx, hz] = HOLD;
  for (let i = 0; i < 12; i++) { const a = -Math.PI * 0.95 + i * (Math.PI * 0.9 / 11); HB.box(0.4, 0.3, 10, woodDark, hx + 3.4 * Math.cos(a), 3.2 + 3.4 * Math.sin(a), hz, 0.01, [0, 0, a + Math.PI / 2]); }
  HB.box(7, 0.1, 10, woodDark, hx, -0.05, hz, 0.01); HB.box(7, 0.2, 10, woodDark, hx, 3.6, hz, 0.01);
  for (let i = 0; i < 5; i++) HB.box(0.25, 3.6, 0.25, woodDark, hx - 2 + i, 1.8, hz - 2.5, 0.01);
  const hold = HB.done(); root.add(hold); inkOutline(hold, { width: 0.012, min: 1.5, max: 4.5 });
  const holdBarrels: THREE.Object3D[] = []; for (let i = 0; i < 3; i++) { const b = deckBarrel(0.8, "#b97a38"); b.position.set(hx - 1.5 + i * 1.4, 0, hz - 1.4); root.add(b); holdBarrels.push(b); }
  const holdWater = new THREE.Mesh(new THREE.PlaneGeometry(7, 10), new THREE.MeshStandardMaterial({ color: "#2c7fa0", transparent: true, opacity: 0.82, roughness: 0.2, metalness: 0.1 }));
  holdWater.rotation.x = -Math.PI / 2; holdWater.position.set(hx, 0.1, hz); root.add(holdWater);
  const lampH = new THREE.PointLight("#ffb050", 10, 8, 1.6); lampH.position.set(hx, 2.8, hz + 0.5); root.add(lampH);
  const jets: THREE.Mesh[] = []; const jetM = new THREE.MeshBasicMaterial({ color: "#d8f2ff", transparent: true, opacity: 0.85 });
  for (let i = 0; i < 60; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.035, 6, 4), jetM); root.add(s); jets.push(s); }

  // ===================== WORM CLOSE-UP (underwater set) =====================
  const [wx, wy, wz] = WORM;
  const plankT = cv(512, 512, (g) => { g.fillStyle = "#6a4a2c"; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 40; i++) { g.strokeStyle = `rgba(40,25,12,${0.3 + 0.3 * hash(i)})`; g.lineWidth = 2 + 3 * hash(i, 2); g.beginPath(); g.moveTo(0, hash(i, 3) * 512); g.bezierCurveTo(170, hash(i, 4) * 512, 340, hash(i, 5) * 512, 512, hash(i, 6) * 512); g.stroke(); } });
  const plank = new THREE.Mesh(new THREE.BoxGeometry(5, 5, 0.4), new THREE.MeshStandardMaterial({ map: plankT, roughness: 0.9 })); plank.position.set(wx, wy, wz - 0.2); root.add(plank);
  const holes: THREE.Mesh[] = [], worms: THREE.Group[] = [];
  const holeM = new THREE.MeshBasicMaterial({ color: "#140a04" }), wormM = mt("#f1d9c4", 0.2), wormHead = mt("#d9a88a", 0.2);
  for (let i = 0; i < 16; i++) { const h = new THREE.Mesh(new THREE.CircleGeometry(0.2 + 0.1 * hash(i), 20), holeM); h.position.set(wx - 0.9 + 1.8 * hash(i, 2), wy - 1.2 + 2.4 * hash(i, 3), wz + 0.005); h.userData.f = 700 + 90 * hash(i, 4); root.add(h); holes.push(h);
    if (i < 8) { const w = new THREE.Group(); for (let k = 0; k < 6; k++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.07 - k * 0.004, 10, 8), k === 0 ? wormHead : wormM); w.add(s); }
      const eyeL = new THREE.Mesh(new THREE.SphereGeometry(0.018, 6, 4), mt("#111")); eyeL.position.set(0.03, 0.03, 0.06); const eyeR = eyeL.clone(); eyeR.position.x = -0.03; w.children[0].add(eyeL, eyeR);
      w.position.copy(h.position); w.scale.setScalar(1.3); w.userData.f = 745 + 6 * i; root.add(w); worms.push(w); } }

  // ===================== UNDERWATER dressing (around the sea ships) =====================
  const surf = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshBasicMaterial({ color: "#9fe8f0", transparent: true, opacity: 0.55, side: THREE.DoubleSide, depthWrite: false, fog: false })); surf.rotation.x = -Math.PI / 2; root.add(surf);
  const rays: THREE.Mesh[] = []; const rayM = new THREE.MeshBasicMaterial({ color: "#c8fbff", transparent: true, opacity: 0.12, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
  for (let i = 0; i < 10; i++) { const r = new THREE.Mesh(new THREE.ConeGeometry(1.2 + hash(i) * 1.2, 30, 12, 1, true), rayM); r.userData.k = i; root.add(r); rays.push(r); }
  const bubbles: THREE.Mesh[] = []; const bubM = new THREE.MeshBasicMaterial({ color: "#e8fdff", transparent: true, opacity: 0.7, fog: false });
  for (let i = 0; i < 40; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.03 + 0.04 * hash(i), 8, 6), bubM); root.add(b); bubbles.push(b); }
  // a worm and a barnacle that try to settle on the copper (S14)
  const tryW = new THREE.Group(); for (let k = 0; k < 6; k++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.07 - k * 0.004, 10, 8), k === 0 ? wormHead : wormM); s.position.x = -k * 0.09; tryW.add(s); } root.add(tryW);
  const tryB = new THREE.Mesh(new THREE.ConeGeometry(0.12, 0.16, 9), barnM); root.add(tryB);

  // ===================== moving props =====================
  const hammer = new THREE.Group(); { const h = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.05, 0.36), mt("#6a4a2a", 0.2)); h.position.z = 0.12; const head = new THREE.Mesh(new THREE.BoxGeometry(0.09, 0.09, 0.15), mt("#5a5a5a", 0.7)); head.position.z = 0.3; hammer.add(h, head); hammer.scale.setScalar(1.7); } root.add(hammer);
  const pan = new THREE.Group(); { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.17, 0.05, 24), mt("#1e1e24", 0.6)); const hnd = new THREE.Mesh(new THREE.BoxGeometry(0.32, 0.03, 0.05), mt("#2a1a10")); hnd.position.x = -0.34;
    const egg = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.09, 0.012, 16), mt("#ffffff")); egg.position.y = 0.03; egg.name = "egg"; const yolk = new THREE.Mesh(new THREE.SphereGeometry(0.035, 10, 8), mt("#ffc21a", 0.4)); yolk.position.y = 0.01; egg.add(yolk); pan.add(p, hnd, egg); } root.add(pan);
  root.traverse((o) => { if ((o as THREE.Mesh).isMesh && !(o as THREE.Mesh).material.hasOwnProperty("uniforms")) (o as THREE.Mesh).receiveShadow = true; });
  INK.color.set("#2a160e");
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);
  const underCol = new THREE.Color("#1c6e8c");

  const update = (F: number, cam: THREE.PerspectiveCamera, loc: string, under: boolean, a: BarcoProps) => {
    const t = 3 + F / 30;
    // ships at sea: they sail +x and bob on the waves
    const kx = SEA[0] + kidX(F), rx = SEA[0] + rivalX(F);
    const fk = sea.floatHull(kx, SEA[1] - 3.5, 0, 15, 4.6, t), fr = sea.floatHull(rx, SEA[1] + 3.5, 0, 15, 4.6, t);
    K2.g.position.set(kx, fk.y - 0.05, SEA[1] - 3.5); K2.g.rotation.set(fk.rx, 0, fk.rz, "YXZ");
    R2.g.position.set(rx, fr.y - 0.05, SEA[1] + 3.5); R2.g.rotation.set(fr.rx, 0, fr.rz, "YXZ");
    const fm = sea.floatHull(MOOR.x, MOOR.z, 0, 15, 4.6, t); R1.g.position.set(MOOR.x, fm.y - 0.05, MOOR.z); R1.g.rotation.set(fm.rx * 0.5, 0, fm.rz * 0.5, "YXZ");
    root.updateMatrixWorld(true);
    // copper: on the hauled-out ship it climbs during S0, full afterwards; on the sea ship, everything below the waterline
    const lvl = F < 110 ? DOCK.y - 1.4 + 1.25 * rp(F, -60, 105) : DOCK.y - 0.02;
    k1Skin.plane.constant = lvl; k2Skin.plane.constant = K2.g.position.y - 0.03 + 0.15;
    // barnacles grow from month three
    const grow = rp(F, 560, 700); barn.children.forEach((c) => { const k = c.userData.k as number; c.visible = grow > k * 0.9; c.scale.setScalar(Math.max(0.01, sm((grow - k * 0.9) * 4))); if ((c as THREE.Mesh).geometry.type === "PlaneGeometry") c.rotation.z = 0.25 * Math.sin(t * 1.3 + k * 9); });
    glowM.opacity = loc === "sea" && under ? 0.16 * rp(F, 1000, 1030) * (0.8 + 0.2 * Math.sin(t * 3)) : 0;
    // underwater look: hide the sea and the sky, deep blue fog, bright surface seen from below
    const fogO = scene.fog as THREE.Fog;
    if (under) { sea.mesh.visible = false; sky.visible = false; scene.background = underCol; fogO.color.copy(underCol); fogO.near = 2; fogO.far = loc === "worm" ? 14 : 34; }
    else { sea.mesh.visible = true; sky.visible = true; scene.background = null; fogO.color.copy(baseFog); fogO.near = 60; fogO.far = 900; }
    surf.visible = under && loc === "sea"; surf.position.set(cam.position.x, 0.05, cam.position.z);
    rays.forEach((r, i) => { r.visible = under; r.position.set(cam.position.x - 8 + 16 * hash(i, 3) + 0.6 * Math.sin(t * 0.3 + i), (loc === "worm" ? WORM[1] : 0) - 13, cam.position.z - 6 - 8 * hash(i, 4)); r.rotation.set(0.12 * Math.sin(i), 0, 0.15 * Math.cos(i)); });
    bubbles.forEach((b, i) => { b.visible = under; const ph = ((t * 0.35 + hash(i)) % 1); const base = loc === "worm" ? new THREE.Vector3(WORM[0], WORM[1], WORM[2] + 0.6) : new THREE.Vector3(cam.position.x, -3, cam.position.z - 3);
      b.position.set(base.x - 3 + 6 * hash(i, 2) + 0.2 * Math.sin(t * 2 + i), base.y - 2 + 5 * ph, base.z - 1 + 2 * hash(i, 3)); });
    // worms: holes appear, worms poke out and wriggle
    holes.forEach((h) => { h.visible = F >= (h.userData.f as number); });
    worms.forEach((w, i) => { const f0 = w.userData.f as number, out = rp(F, f0, f0 + 10); w.visible = F >= f0;
      w.children.forEach((s, k) => s.position.set(Math.sin(t * 6 + k * 0.9 + i) * 0.04 * k, 0, 0.03 + out * (0.42 - k * 0.07))); });
    // the worm and barnacle that bounce off the copper (S14)
    const ty = K2.g.position.y - 1.0, tz = SEA[1] - 3.5 + 2.32, bx = kx;
    const pW = rp(F, 1067, 1092), bW = rp(F, 1094, 1112); tryW.visible = tryB.visible = F >= 1060 && F < 1158;
    tryW.position.set(bx - 0.4, ty - 0.2, tz + 1.4 - 1.2 * pW + 1.6 * bW); tryW.rotation.set(0, Math.PI / 2, 0.8 * bW + 0.2 * Math.sin(t * 7));
    tryB.position.set(bx + 0.5, ty - 0.5 - 0.6 * bW, tz + 1.2 - 1.0 * rp(F, 1075, 1098) + 1.2 * rp(F, 1100, 1118)); tryB.rotation.set(-Math.PI / 2 + 2 * bW, 0, 0);
    // the hold: water rises, jets spray from the cracks
    holdWater.position.y = 0.1 + 0.9 * rp(F, 815, 900);
    holdBarrels.forEach((b, i) => { b.position.y = Math.max(0, holdWater.position.y - 0.45) + 0.06 * Math.sin(t * 2 + i); b.rotation.z = 0.15 * Math.sin(t * 1.7 + i); });
    jets.forEach((j, i) => { const src = i % 4, ph = ((t * 1.4 + hash(i) * 1.0) % 1), sx = HOLD[0] - 3.1 + 0.05 * src, sy = 0.9 + 0.45 * src, sz = HOLD[1] - 2 + 1.4 * src;
      j.position.set(sx + 2.4 * ph, sy + 0.5 * ph - 2.2 * ph * ph, sz + 0.25 * Math.sin(i)); j.visible = loc === "hold"; });
    // the bill unrolls from the admiral's hand
    bill.visible = F >= 205 && F < 351; if (bill.visible) { const u = rp(F, 205, 230); bill.scale.set(1, Math.max(0.05, u), 1); bill.position.set(OFFICE[0] - 0.15, 1.55 - 0.72 * u, OFFICE[1] + 0.95); }
    hammer.visible = !!a.hammer; if (a.hammer) { hammer.position.set(...a.hammer); hammer.rotation.set(a.hammerAng ?? 0, Math.PI, 0); }
    pan.visible = !!a.pan; if (a.pan) { pan.position.set(...a.pan); pan.rotation.set(0.35, 0.5, 0.15 * Math.sin(t * 3)); const egg = pan.getObjectByName("egg")!; egg.position.x = 0.09 * Math.sin(t * 3.2); }
    // sea and sails with this camera
    sea.update(t, cam, { ...SEAC, sun: L.sunDir, sunCol: new THREE.Color("#fff0d6") });
    [K1, R1, K2, R2].forEach((s) => s.update(t, L.sunDir, new THREE.Color("#fff0d6"), cam));
    lampO.visible = loc === "office"; lampH.visible = loc === "hold";
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 18, 8); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#33407e", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D, loc: string) => applySiteLight(group, loc === "office" ? { color: "#ffe2bc", ambient: "#a8a4d6" } : loc === "hold" ? { color: "#ffcf96", ambient: "#6e78b4" } : { color: "#fff0dc", ambient: "#b4c2e6" }),
  };
};
