// Acera · THE WORLD (m): a booming little town around 1900 — the dirt main street, the kid's grooved sidewalk (north) and the rival's
// smooth ribbon (south), false-front storefronts with awnings and signs, gas lamps, the mayor's house, a handcart, snow and night.
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat, mountLight, palette, paintedSky, fog } from "../../kit/light";
import { inkOutline, INK } from "../../kit/ink";
import { applySiteLight } from "../../kit/character/paint";
import { KZ0, KZ1, RZ0, RZ1, SW_Y, X0, X1, grooves, HOOK_X, DOOR, D_SCALE, snow, night, crack, kidCrack, pourX, lin, rp } from "./layout";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const ol = (o: THREE.Object3D, w = 0.012) => inkOutline(o, { width: w, min: 1.5, max: 4.5 });
type V = [number, number, number];
const signTex = (txt: string, bg: string, fg: string) => cv(512, 128, (g) => { g.fillStyle = bg; g.fillRect(0, 0, 512, 128); g.strokeStyle = fg; g.lineWidth = 8; g.strokeRect(8, 8, 496, 112); g.fillStyle = fg; g.textAlign = "center"; g.textBaseline = "middle"; g.font = "bold 64px serif"; g.fillText(txt, 256, 68); });
const concreteTex = () => { const t = cv(256, 256, (g) => { g.fillStyle = "#c8c2b6"; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${90 + 60 * hash(i)},${90 + 60 * hash(i, 2)},${90 + 50 * hash(i, 3)},0.25)`; g.fillRect(256 * hash(i, 4), 256 * hash(i, 5), 2, 2); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, 1); return t; };

export type Props = { tool?: { p: V; ry: number } | null; paper?: { p: V; ry: number } | null; sign?: { p: V; ry: number } | null; cartX?: number | null; doorOpen?: number };

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.05;
  const P = palette("#fff0dc", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.5, 0.55, 0.62], strength: 3.3, fill: 1.35, warm: "#ffe0b8", soft: 1.4, skyCol: "#c4d8f4", groundCol: "#c8b090", map: 4096 });
  P.skyTop.set("#3a86e4"); P.horizon.set("#e8e0d4");
  paintedSky(scene, P, L.sunDir, { halo: 0.9 }); fog(scene, P, 60, 420);
  const root = new THREE.Group(); scene.add(root);
  const wood = mt("#9a6c40"), woodD = mt("#6a4a2a"), cTex = concreteTex();
  const concrete = new THREE.MeshStandardMaterial({ map: cTex, roughness: 0.9, color: "#ffffff" });

  // ===================== the street =====================
  const G = new Builder();
  G.box(400, 0.2, 200, mt("#c8a878"), 0, -0.1, 0, 0);
  for (const z of [-1.6, 1.6]) G.box(400, 0.02, 0.5, mt("#b09060"), 0, 0.005, z, 0);   // wheel ruts
  for (const [z0, z1] of [[KZ0, KZ1], [RZ0, RZ1]] as [number, number][]) G.box(X1 - X0 + 30, 0.06, z1 - z0 + 0.5, mt("#a89a84"), 0, 0.03, (z0 + z1) / 2, 0);   // the bed
  const ground = G.done(false); root.add(ground);
  // the kid's sidewalk: slabs with a groove every 3 m (the hook groove is cut live)
  const KS = new Builder(), edges = [X0, ...grooves, X1];
  for (let k = 0; k < edges.length - 1; k++) { const a = edges[k] + 0.05, b = edges[k + 1] - 0.05; KS.put(new THREE.BoxGeometry(b - a, 0.12, KZ1 - KZ0), concrete, [(a + b) / 2, SW_Y - 0.06, (KZ0 + KZ1) / 2]); }
  const kidSW = KS.done(); root.add(kidSW); ol(kidSW, 0.006);
  const grooveM = mt("#6e685e"), grooveMeshes: THREE.Mesh[] = [], kidCracks: { m: THREE.Mesh; x: number }[] = [];
  grooves.forEach((x) => { const g = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.08, KZ1 - KZ0), grooveM); g.position.set(x, SW_Y - 0.045, (KZ0 + KZ1) / 2); root.add(g); grooveMeshes.push(g);
    if (x !== HOOK_X) { const f = new THREE.Mesh(new THREE.BoxGeometry(0.105, 0.13, KZ1 - KZ0), concrete); f.position.set(x, SW_Y - 0.065, (KZ0 + KZ1) / 2); f.name = "fill"; root.add(f); (g as unknown as { fill: THREE.Mesh }).fill = f; }
    const pts: THREE.Vector3[] = []; for (let i = 0; i <= 12; i++) pts.push(new THREE.Vector3(x + 0.012 * Math.sin(i * 2.3), SW_Y + 0.0, KZ0 + (KZ1 - KZ0) * (i / 12)));
    const c = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, 0.012, 4), mt("#141210")); root.add(c); kidCracks.push({ m: c, x }); });
  // the hook groove fill (shrinks as he cuts)
  const hookFill = new THREE.Mesh(new THREE.BoxGeometry(0.105, 0.13, 1), concrete); root.add(hookFill);
  // the rival's sidewalk: one long ribbon (it grows while they pour)
  const rivalSW = new THREE.Mesh(new THREE.BoxGeometry(1, 0.12, RZ1 - RZ0), concrete); rivalSW.position.set(0, SW_Y - 0.06, (RZ0 + RZ1) / 2); root.add(rivalSW); ol(rivalSW, 0.006);
  const wet = new THREE.Mesh(new THREE.BoxGeometry(1, 0.121, RZ1 - RZ0), new THREE.MeshStandardMaterial({ color: "#8a8680", roughness: 0.25, metalness: 0.1 })); wet.position.set(0, SW_Y - 0.06, (RZ0 + RZ1) / 2); root.add(wet);
  // the big crack (zigzag along the ribbon, then to the mayor's door)
  const cpts: THREE.Vector3[] = []; { let x = -30, z = (RZ0 + RZ1) / 2; for (let i = 0; x < DOOR[0] - 1; i++) { cpts.push(new THREE.Vector3(x, SW_Y + 0.004, z)); x += 0.7 + 0.6 * hash(i, 31); z = (RZ0 + RZ1) / 2 + 0.45 * (i % 2 ? 1 : -1) * (0.5 + hash(i, 32)); }
    cpts.push(new THREE.Vector3(DOOR[0] - 0.3, SW_Y + 0.004, RZ1 - 0.2)); cpts.push(new THREE.Vector3(DOOR[0], SW_Y + 0.004, RZ1 + 0.3)); }
  const crackGeo = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(cpts, false, "catmullrom", 0.0), 900, 0.055, 4); const crackM = new THREE.Mesh(crackGeo, mt("#1e1a18")); root.add(crackM);
  const crackIdx = crackGeo.index!.count;
  // curbs
  const C = new Builder(); C.box(X1 - X0 + 30, SW_Y + 0.04, 0.18, mt("#9a948a"), 0, (SW_Y + 0.04) / 2, KZ1 + 0.09, 0.01); C.box(X1 - X0 + 30, SW_Y + 0.04, 0.18, mt("#9a948a"), 0, (SW_Y + 0.04) / 2, RZ0 - 0.09, 0.01);
  const curbs = C.done(); root.add(curbs); ol(curbs, 0.008);

  // ===================== storefronts (false fronts), lamps, the mayor's house =====================
  const T = new Builder(), cols = ["#c8784a", "#7aa0b8", "#d8c08a", "#9ab07a", "#c89aa0", "#b8a890", "#8a9ac8"], names = ["GENERAL STORE", "SALOON", "BANK", "BARBER", "DAILY NEWS", "HOTEL", "BAKERY", "TAILOR", "HARDWARE", "POST OFFICE"];
  const signs: THREE.Mesh[] = [];
  for (const side of [-1, 1]) for (let i = 0; i < 9; i++) { const x = -44 + i * 10, z = side < 0 ? KZ0 - 5.6 : RZ1 + 5.6, h = 5 + 2 * hash(i, side + 4), w = 9.4;
    if (side > 0 && i === 8) continue;   // the mayor's lot
    const col = mt(cols[(i + (side > 0 ? 3 : 0)) % cols.length]);
    const fz = side < 0 ? z + 4.0 : z - 4.0, out = side < 0 ? 1 : -1;
    T.box(w, h, 8, col, x, h / 2, z, 0.03); T.box(w, 1.6, 0.25, col, x, h + 0.8, fz, 0.02);
    T.box(w + 0.2, 0.25, 0.3, mt("#f2ece0"), x, h + 1.6, fz, 0.01);
    for (const dx of [-2.6, 2.6]) T.box(2.0, 2.2, 0.1, mt("#3a4a5a", 0.4), x + dx, 1.8, fz + out * 0.06, 0);   // windows
    T.box(1.2, 2.4, 0.1, woodD, x, 1.3, fz + out * 0.06, 0);   // door
    T.box(w, 0.12, 2.0, mt("#e8e0d0"), x, 3.2, fz + out * 1.0, 0, [out * 0.18, 0, 0]);   // awning
    for (const dx of [-4.4, 4.4]) T.box(0.14, 3.1, 0.14, wood, x + dx, 1.6, fz + out * 1.75, 0);
    const s = new THREE.Mesh(new THREE.PlaneGeometry(5, 1.25), new THREE.MeshStandardMaterial({ map: signTex(names[(i * 2 + (side > 0 ? 1 : 0)) % names.length], "#f4ead6", "#4a2a1a") }));
    s.position.set(x, h + 0.75, fz + out * 0.14); s.rotation.y = side < 0 ? 0 : Math.PI; root.add(s); signs.push(s); }
  // gas lamps along both sidewalks
  const lampHeads: THREE.Mesh[] = [];
  for (const z of [KZ1 - 0.35, RZ0 + 0.35]) for (let x = -40; x <= 40; x += 12) { T.cyl(0.06, 3.4, mt("#2a2a30"), x, 1.7, z, [0, 0, 0], 8); const hd = new THREE.Mesh(new THREE.BoxGeometry(0.32, 0.45, 0.32), mt("#fff2c0", 0, "#ffd890", 0.2)); hd.position.set(x, 3.55, z); root.add(hd); lampHeads.push(hd); }
  // the mayor's house (white, porch, a front door that opens)
  const [dx0, dz0] = DOOR; T.box(9, 6, 8, mt("#f2ece0"), dx0, 3, dz0 + 4.0, 0.03); T.put(new THREE.ConeGeometry(7, 3, 4), mt("#7a3a3a"), [dx0, 7.5, dz0 + 4.0], [0, Math.PI / 4, 0]);
  T.box(5, 0.3, 1.6, wood, dx0, 0.15, dz0 - 0.6, 0.01); for (const ddx of [-2.2, 2.2]) T.box(0.16, 3, 0.16, mt("#f2ece0"), dx0 + ddx, 1.5, dz0 - 1.3, 0);
  T.box(5, 0.15, 1.8, mt("#7a3a3a"), dx0, 3.05, dz0 - 0.6, 0.01);
  const town = T.done(); root.add(town); ol(town, 0.012); signs.forEach((s) => ol(s, 0.006));
  const door = new THREE.Group(); door.position.set(dx0 - 0.6, 0, dz0 - 0.1); root.add(door);
  { const d = new THREE.Mesh(new THREE.BoxGeometry(1.2, 2.3, 0.08), mt("#2f4a6a")); d.position.set(0.6, 1.15, 0); door.add(d); const k = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), mt("#d8a83a", 0.6)); k.position.set(1.05, 1.1, -0.06); door.add(k); ol(door, 0.008); }
  const doorway = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 2.3), new THREE.MeshBasicMaterial({ color: "#ffd890" })); doorway.position.set(dx0, 1.15, dz0 - 0.06); doorway.rotation.y = Math.PI; root.add(doorway);
  const doorLight = new THREE.PointLight("#ffd8a0", 0, 8, 1.4); doorLight.position.set(dx0, 1.6, dz0 + 0.8); root.add(doorLight);

  // ===================== snow =====================
  const snowM = new THREE.MeshStandardMaterial({ color: "#f4f6fa", roughness: 0.95, transparent: true, opacity: 0, depthWrite: false });
  const snowG = new THREE.Mesh(new THREE.PlaneGeometry(400, 200), snowM); snowG.rotation.x = -Math.PI / 2; snowG.position.y = 0.02; root.add(snowG);
  const flakes: THREE.Mesh[] = []; const flM = new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.9, depthWrite: false });
  for (let i = 0; i < 220; i++) { const f = new THREE.Mesh(new THREE.CircleGeometry(0.025 + 0.02 * hash(i, 61), 6), flM); root.add(f); flakes.push(f); }

  // ===================== props =====================
  const tool = new THREE.Group(); { const b = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.02, 0.1), mt("#8a8e92", 0.6)); const fin = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.05, 0.01), mt("#8a8e92", 0.6)); fin.position.y = -0.03; const h = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.12, 8), wood); h.position.y = 0.07; tool.add(b, fin, h); ol(tool, 0.006); } root.add(tool);
  const paperT = cv(512, 700, (g) => { g.fillStyle = "#f2ecdc"; g.fillRect(0, 0, 512, 700); g.fillStyle = "#1e1e24"; g.textAlign = "center"; g.font = "bold 46px serif"; g.fillText("THE DAILY NEWS", 256, 60); g.fillRect(20, 76, 472, 6);
    g.font = "bold 84px serif"; g.fillText("THE BUMPY", 256, 190); g.fillStyle = "#b8352a"; g.font = "bold 110px serif"; g.fillText("STREET", 256, 320); g.strokeStyle = "#1e1e24"; g.lineWidth = 5; g.beginPath(); for (let i = 0; i < 8; i++) { g.moveTo(60 + i * 55, 420); g.lineTo(60 + i * 55, 520); } g.moveTo(40, 470); g.lineTo(480, 470); g.stroke(); g.fillStyle = "#555"; for (let i = 0; i < 4; i++) g.fillRect(40 + (i % 2) * 240, 560 + Math.floor(i / 2) * 50, 190, 12); });
  const paper = new THREE.Mesh(new THREE.PlaneGeometry(0.38, 0.52), new THREE.MeshStandardMaterial({ map: paperT, side: THREE.DoubleSide, roughness: 0.9 })); root.add(paper);
  const signT = cv(768, 400, (g) => { g.fillStyle = "#f6ead0"; g.fillRect(0, 0, 768, 400); g.strokeStyle = "#1e1e24"; g.lineWidth = 16; g.strokeRect(8, 8, 752, 384); g.textAlign = "center"; g.fillStyle = "#b8352a"; g.font = "bold 92px serif"; g.fillText("CITY CONTRACT", 384, 170); g.fillStyle = "#1e1e24"; g.font = "bold 54px serif"; g.fillText("PAVE EVERY STREET", 384, 280); });
  const sign = new THREE.Group(); { const b = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.73), new THREE.MeshStandardMaterial({ map: signT, side: THREE.DoubleSide })); b.position.y = 0.9; const st = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.2, 6), wood); st.position.y = 0.2; sign.add(b, st); ol(sign, 0.008); } root.add(sign);
  const cart = new THREE.Group(); const wheels: THREE.Group[] = [];
  { const box = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.5, 0.7), mt("#b8602a")); box.position.y = 0.6; cart.add(box); const h = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.05, 0.05), wood); h.position.set(-0.95, 0.85, 0); cart.add(h);
    const apples = new THREE.Mesh(new THREE.SphereGeometry(0.4, 12, 8), mt("#c9302c")); apples.scale.set(1.3, 0.35, 0.75); apples.position.y = 0.86; cart.add(apples);
    for (const [x, z] of [[0.4, 0.4], [-0.4, 0.4], [0.4, -0.4], [-0.4, -0.4]]) { const w = new THREE.Group(); w.position.set(x, 0.25, z); const rim = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.03, 6, 16), woodD); w.add(rim);
      for (let k = 0; k < 3; k++) { const sp = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.44, 0.02), woodD); sp.rotation.z = (k * Math.PI) / 3; w.add(sp); } cart.add(w); wheels.push(w); } ol(cart, 0.008); }
  root.add(cart);

  root.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).receiveShadow = true; });
  INK.color.set("#2a160e");
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);
  const groovesShown = (F: number) => F >= 85;

  const update = (F: number, cam: THREE.PerspectiveCamera, a: Props) => {
    const t = 3 + F / 30, sn = snow(F), nt = night(F);
    // grooves: before S1 only the ones to the left of the hook are cut; the hook groove is cut live (F 10 → 80)
    grooveMeshes.forEach((g, k) => { const x = grooves[k], f = (g as unknown as { fill?: THREE.Mesh }).fill; const cut = x < HOOK_X || groovesShown(F) || x === HOOK_X; g.visible = cut; if (f) f.visible = !cut || (x > HOOK_X && !groovesShown(F)); });
    const hk = lin(F, 10, 80), cutEnd = KZ0 + (KZ1 - KZ0) * hk; hookFill.visible = hk < 1; hookFill.scale.z = Math.max(0.001, KZ1 - cutEnd); hookFill.position.set(HOOK_X, SW_Y - 0.065, (cutEnd + KZ1) / 2);
    kidCracks.forEach((c) => { const v = kidCrack(F, c.x); c.m.visible = v > 0.02; c.m.scale.x = 1; (c.m.material as THREE.MeshStandardMaterial).opacity = 1; });
    // the rival's ribbon: poured during S9 (664 → 753), wet then dry
    const px = F >= 664 && F < 760 ? pourX(F) : X1 + 14; const x0 = X0 - 14, x1 = Math.min(X1 + 14, px);
    rivalSW.scale.x = x1 - x0; rivalSW.position.x = (x0 + x1) / 2; wet.visible = F >= 664 && F < 760; wet.scale.x = 5; wet.position.x = px - 2.5;
    const cr = crack(F); crackM.visible = cr > 0; crackGeo.setDrawRange(0, Math.floor(crackIdx * cr / 6) * 6);
    // snow and night
    snowM.opacity = 0.85 * sn; flakes.forEach((f, i) => { const on = (F >= 1152 && F < 1330) || F >= 1765; f.visible = on && sn > 0.05; if (!f.visible) return; const ph = (t * (0.18 + 0.1 * hash(i, 62)) + hash(i, 63)) % 1;
      f.position.set(cam.position.x - 6 + 12 * hash(i, 64) + 0.3 * Math.sin(t + i), cam.position.y + 3 - 6 * ph, cam.position.z - 6 + 12 * hash(i, 65)); f.lookAt(cam.position); });
    lampHeads.forEach((h) => { (h.material as THREE.MeshStandardMaterial).emissiveIntensity = 0.2 + 2.4 * nt; });
    // props
    tool.visible = !!a.tool; if (a.tool) { tool.position.set(...a.tool.p); tool.rotation.set(0, a.tool.ry, 0); }
    paper.visible = !!a.paper; if (a.paper) { paper.position.set(...a.paper.p); paper.rotation.set(-0.12, a.paper.ry, 0.03 * Math.sin(t * 2)); }
    sign.visible = !!a.sign; if (a.sign) { sign.position.set(...a.sign.p); sign.rotation.set(0, a.sign.ry, 0.05 * Math.sin(t * 2.4)); }
    cart.visible = a.cartX != null; if (a.cartX != null) { const x = a.cartX, near = grooves.reduce((m, g) => Math.min(m, Math.abs(g - x - 0.4), Math.abs(g - x + 0.4)), 9); cart.position.set(x, SW_Y + 0.012 * Math.max(0, 1 - near / 0.1), (KZ0 + KZ1) / 2); cart.rotation.z = 0.04 * Math.max(0, 1 - near / 0.12) * Math.sign(Math.sin(x * 9)); wheels.forEach((w) => (w.rotation.z = -x / 0.22)); }
    door.rotation.y = -1.6 * (a.doorOpen ?? 0); doorway.visible = (a.doorOpen ?? 0) > 0.02; doorLight.intensity = 6 * (a.doorOpen ?? 0) * (0.3 + nt);
    void rp;
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 22, 8); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#4a4a7e", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D, inside: boolean) => applySiteLight(group, inside ? { color: "#ffe2bc", ambient: "#a8a4d6" } : { color: "#fff0d8", ambient: "#b4c2e6" }),
  };
};
