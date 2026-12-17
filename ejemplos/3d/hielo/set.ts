// Hielo · THE WORLD (metres): a 1850s farm (the kid's wooden shed, the iceman's stone ice house, the sawmill, pines, fences) in winter
// and in summer, the inside of the shed (sawdust mound with the ice blocks), the inside of the stone house (the stack that melts into
// a puddle), the sawdust close-up (grains, trapped air, the heat crawling in), the ice block in a puffy jacket and the beach cooler.
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat, mountLight, palette, paintedSky, fog } from "../../kit/light";
import { paintedWood, paintedStone } from "../../kit/painted_wood";
import { inkOutline, INK } from "../../kit/ink";
import { applySiteLight } from "../../kit/character/paint";
import { SHED, STONE, MILL, HEAP, SI, STI, MICRO, BEACH, JK, SUMMER, D_SCALE } from "./layout";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const sm = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };
const rp = (f: number, a: number, b: number) => sm((f - a) / (b - a));
const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const ol = (o: THREE.Object3D, w = 0.012) => inkOutline(o, { width: w, min: 1.5, max: 4.5 });

/** sawdust: pale wood speckles */
const sawTex = () => { const t = cv(512, 512, (g) => { g.fillStyle = "#d8a96a"; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 2600; i++) { const k = hash(i, 3); g.fillStyle = k < 0.33 ? "#b98448" : k < 0.66 ? "#ecc58c" : "#a06c38"; g.fillRect(hash(i) * 512, hash(i, 2) * 512, 3 + 5 * hash(i, 4), 2 + 3 * hash(i, 5)); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 2); return t; };
/** a cute face on the front of an ice block */
const faceTex = (mood: "happy" | "cool") => cv(256, 256, (g) => { g.fillStyle = "#cdefff"; g.fillRect(0, 0, 256, 256); if (mood === "cool") g.translate(0, -50);
  g.fillStyle = "rgba(255,255,255,0.7)"; g.fillRect(24, 20, 70, 12); g.fillRect(24, 40, 30, 10);
  g.fillStyle = "#14202c"; g.beginPath(); g.ellipse(88, 120, 16, 22, 0, 0, 7); g.ellipse(168, 120, 16, 22, 0, 0, 7); g.fill();
  g.fillStyle = "#fff"; g.beginPath(); g.arc(93, 112, 6, 0, 7); g.arc(173, 112, 6, 0, 7); g.fill();
  g.strokeStyle = "#14202c"; g.lineWidth = 10; g.lineCap = "round"; g.beginPath();
  if (mood === "happy") g.arc(128, 160, 34, 0.15 * Math.PI, 0.85 * Math.PI); else { g.moveTo(96, 176); g.quadraticCurveTo(130, 196, 166, 168); } g.stroke();
  g.fillStyle = "rgba(255,120,140,0.45)"; g.beginPath(); g.ellipse(60, 158, 18, 10, 0, 0, 7); g.ellipse(196, 158, 18, 10, 0, 0, 7); g.fill(); });
/** foam: white with tiny bubbles */
const foamTex = () => { const t = cv(256, 256, (g) => { g.fillStyle = "#f6f6f0"; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 500; i++) { g.strokeStyle = "rgba(150,160,170,0.55)"; g.lineWidth = 1.5; g.beginPath(); g.arc(hash(i) * 256, hash(i, 2) * 256, 2 + 5 * hash(i, 3), 0, 7); g.stroke(); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 2); return t; };
const sign = (text: string, w: number, h: number, bg: string, fg: string) => new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ roughness: 0.8, map: cv(512, Math.round(512 * h / w), (g) => {
  g.fillStyle = bg; g.fillRect(0, 0, 512, 512); g.strokeStyle = "#2a160e"; g.lineWidth = 18; g.strokeRect(0, 0, 512, Math.round(512 * h / w));
  g.fillStyle = fg; g.font = `bold ${Math.round(300 * h / w)}px serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(text, 256, Math.round(256 * h / w) + 6); }) }));

export type Props = { shovel?: [[number, number, number], [number, number, number]] | null; carry?: [number, number, number][]; fling?: number };

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.02;
  const P = palette("#f6ead8", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.5, 0.6, 0.62], strength: 3.1, fill: 1.4, warm: "#ffe6c0", soft: 1.5, skyCol: "#c8d8f4", groundCol: "#e8e2d4", map: 4096 });
  P.skyTop.set("#5a92dc"); P.horizon.set("#f2e2cc");
  const sky = paintedSky(scene, P, L.sunDir, { halo: 0.9 }); fog(scene, P, 40, 600);
  const baseFog = (scene.fog as THREE.Fog).color.clone();
  const root = new THREE.Group(); scene.add(root);
  const wood = paintedWood({ base: "#9a6c40", width: 0.2, len: 2.2, metres: 2, grain: 1, variation: 0.14, nails: true });
  const woodDark = paintedWood({ base: "#6a4426", width: 0.18, len: 2.0, metres: 2, grain: 1, variation: 0.1 });
  const stone = paintedStone({ base: "#b4ad9e", metres: 1.2, cracks: 0.6, seed: 5 });
  const saw = sawTex();
  const sawM = new THREE.MeshStandardMaterial({ map: saw, roughness: 0.95, color: "#ffffff" });
  const iceM = new THREE.MeshStandardMaterial({ color: "#d4f1ff", roughness: 0.12, metalness: 0.05, emissive: new THREE.Color("#6ab8e8"), emissiveIntensity: 0.18, transparent: true, opacity: 0.93 });
  const iceFace = (mood: "happy" | "cool") => [iceM, iceM, iceM, iceM, new THREE.MeshStandardMaterial({ map: faceTex(mood), roughness: 0.15, emissive: new THREE.Color("#4a90c0"), emissiveIntensity: 0.12 }), iceM];

  // ===================== FARM =====================
  const groundM = new THREE.MeshStandardMaterial({ color: "#eef3fa", roughness: 0.95 });
  const ground = new THREE.Mesh(new THREE.CircleGeometry(220, 48), groundM); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; root.add(ground);
  const FB = new Builder();
  // the kid's shed: back, sides, a front with a doorway, a pitched roof
  { const { x, z } = SHED; FB.box(4, 2.6, 0.15, wood, x, 1.3, z - 1.75, 0.02); FB.box(0.15, 2.6, 3.5, wood, x - 2, 1.3, z, 0.02); FB.box(0.15, 2.6, 3.5, wood, x + 2, 1.3, z, 0.02);
    FB.box(1.3, 2.6, 0.15, wood, x - 1.35, 1.3, z + 1.75, 0.02); FB.box(1.3, 2.6, 0.15, wood, x + 1.35, 1.3, z + 1.75, 0.02); FB.box(1.4, 0.5, 0.15, wood, x, 2.35, z + 1.75, 0.02);
    for (const s of [-1, 1]) FB.box(2.5, 0.12, 4.0, woodDark, x + s * 1.05, 3.15, z, 0.02, [0, 0, -s * 0.55]);
    FB.box(4.2, 0.3, 0.3, woodDark, x, 3.75, z, 0.02); }
  // the stone ice house: thick stone walls, a dark doorway, a stone pyramid roof
  { const { x, z } = STONE; FB.box(5, 3.4, 0.6, stone, x, 1.7, z - 2.2, 0.04); FB.box(0.6, 3.4, 5, stone, x - 2.2, 1.7, z, 0.04); FB.box(0.6, 3.4, 5, stone, x + 2.2, 1.7, z, 0.04);
    FB.box(1.7, 3.4, 0.6, stone, x - 1.65, 1.7, z + 2.2, 0.04); FB.box(1.7, 3.4, 0.6, stone, x + 1.65, 1.7, z + 2.2, 0.04); FB.box(1.6, 1.0, 0.6, stone, x, 2.9, z + 2.2, 0.04);
    FB.box(1.6, 2.4, 0.1, mt("#1a1410"), x, 1.2, z + 1.95, 0);
    FB.put(new THREE.ConeGeometry(4.0, 2.2, 4), mt("#8a8478"), [x, 4.5, z], [0, Math.PI / 4, 0]); }
  // the sawmill: a shed with a big wheel and the saw table
  { const { x, z } = MILL; FB.box(4, 3, 3, wood, x, 1.5, z, 0.02); FB.box(4.4, 0.2, 3.6, woodDark, x, 3.1, z, 0.02, [0.25, 0, 0]);
    FB.box(3.2, 0.9, 1.0, woodDark, x + 1.6, 0.45, z + 2.4, 0.02); FB.cyl(0.25, 3.0, mt("#7a5434"), x + 1.6, 1.1, z + 2.4, [0, 0, Math.PI / 2], 14); }
  // the sawdust heap
  FB.put(new THREE.SphereGeometry(1.6, 24, 14), sawM, [HEAP.x, 0, HEAP.z], [0, 0, 0], [1.2, 0.7, 1]);
  // fences and a farmhouse
  for (let i = 0; i < 30; i++) { const x = -18 + i * 1.6; FB.box(0.12, 1.0, 0.12, woodDark, x, 0.5, -16, 0.01); }
  FB.box(48, 0.1, 0.06, woodDark, -18 + 24, 0.85, -16, 0); FB.box(48, 0.1, 0.06, woodDark, -18 + 24, 0.45, -16, 0);
  FB.box(7, 4, 5, mt("#d8c4a0"), 14, 2, -20, 0.03); FB.put(new THREE.ConeGeometry(5.4, 2.5, 4), mt("#8a3a2a"), [14, 5.25, -20], [0, Math.PI / 4, 0], [1, 1, 0.75]);
  for (let w = -1; w <= 1; w += 2) FB.box(1, 1.2, 0.1, mt("#3a5a7a"), 14 + w * 1.8, 2.4, -17.45, 0.01);
  const farm = FB.done(); root.add(farm); ol(farm);
  // the pines (snow caps only in winter)
  const PB = new Builder(), SB = new Builder();
  for (let i = 0; i < 26; i++) { const a = hash(i) * Math.PI * 2, r = 22 + 20 * hash(i, 2), x = r * Math.sin(a) * 1.2, z = -Math.abs(r * Math.cos(a)) - 6, s = 0.8 + 0.6 * hash(i, 3);
    if (Math.abs(x) < 3 && z > -18) continue;
    PB.cyl(0.25 * s, 1.4 * s, mt("#5a3a22"), x, 0.7 * s, z, [0, 0, 0], 8);
    for (let k = 0; k < 3; k++) { PB.put(new THREE.ConeGeometry((2.0 - 0.5 * k) * s, 2.2 * s, 9), mt("#2f6a44"), [x, (1.9 + 1.3 * k) * s, z]); SB.put(new THREE.ConeGeometry((1.3 - 0.35 * k) * s, 1.0 * s, 9), mt("#ffffff"), [x, (2.65 + 1.3 * k) * s, z]); } }
  const pines = PB.done(); root.add(pines); ol(pines, 0.016); const snowCaps = SB.done(false); root.add(snowCaps);
  // snow on the roofs (winter)
  const RB = new Builder();
  for (const s of [-1, 1]) RB.box(2.4, 0.12, 4.0, mt("#ffffff"), SHED.x + s * 1.05, 3.27, SHED.z, 0.04, [0, 0, -s * 0.55]);
  RB.put(new THREE.ConeGeometry(3.4, 1.0, 4), mt("#ffffff"), [STONE.x, 5.1, STONE.z], [0, Math.PI / 4, 0]);
  const roofSnow = RB.done(false); root.add(roofSnow);
  // signs
  const s1 = sign("ICE HOUSE", 2.2, 0.5, "#efe2c4", "#2a3a5a"); s1.position.set(STONE.x, 3.75, STONE.z + 2.52); root.add(s1);
  const s2 = sign("SAWMILL", 2.2, 0.5, "#efe2c4", "#6a2a1a"); s2.position.set(MILL.x, 2.6, MILL.z + 1.52); root.add(s2);
  // the shed doors (pivot at the jambs)
  const doors: THREE.Group[] = [];
  for (const s of [-1, 1]) { const g = new THREE.Group(); g.position.set(SHED.x + s * 0.7, 0, SHED.z + 1.84); const DB = new Builder(); DB.box(0.7, 2.1, 0.08, woodDark, -s * 0.35, 1.05, 0, 0.02); DB.box(0.7, 0.12, 0.1, wood, -s * 0.35, 1.6, 0.02, 0.01); DB.box(0.7, 0.12, 0.1, wood, -s * 0.35, 0.5, 0.02, 0.01);
    const d = DB.done(); g.add(d); ol(d); root.add(g); doors.push(g); }
  // the mill saw blade (spins) and the flying sawdust
  const bladeT = cv(256, 256, (g) => { g.fillStyle = "#c8ccd4"; g.beginPath(); for (let i = 0; i < 48; i++) { const a = i / 48 * Math.PI * 2, r = i % 2 ? 108 : 126; g.lineTo(128 + r * Math.cos(a), 128 + r * Math.sin(a)); } g.fill();
    g.fillStyle = "#8a909a"; g.beginPath(); g.arc(128, 128, 22, 0, 7); g.fill(); g.strokeStyle = "rgba(255,255,255,0.6)"; g.lineWidth = 6; g.beginPath(); g.arc(128, 128, 70, 0.3, 1.4); g.stroke(); });
  const blade = new THREE.Mesh(new THREE.CircleGeometry(0.7, 40), new THREE.MeshStandardMaterial({ map: bladeT, transparent: true, metalness: 0.6, roughness: 0.3, side: THREE.DoubleSide, alphaTest: 0.5 }));
  blade.position.set(MILL.x + 1.6, 1.1, MILL.z + 2.4); root.add(blade);
  const chips: THREE.Mesh[] = []; const chipM = mt("#e0b070");
  for (let i = 0; i < 60; i++) { const c = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.03, 0.04), chipM); root.add(c); chips.push(c); }
  // falling snow
  const flakes: THREE.Mesh[] = []; const flakeM = new THREE.MeshBasicMaterial({ color: "#ffffff" });
  for (let i = 0; i < 260; i++) { const f = new THREE.Mesh(new THREE.SphereGeometry(0.025 + 0.02 * hash(i, 4), 5, 4), flakeM); root.add(f); flakes.push(f); }
  // the blocks the town carries
  const carried: THREE.Mesh[] = []; for (let i = 0; i < 5; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.32, 0.32), iceM); root.add(b); carried.push(b); }

  // ===================== INSIDE THE SHED =====================
  const [ix, iz] = SI;
  const IB = new Builder();
  IB.box(7, 0.1, 7, woodDark, ix, -0.05, iz, 0.01); IB.box(7, 3.2, 0.15, wood, ix, 1.6, iz - 3, 0.02); IB.box(0.15, 3.2, 7, wood, ix - 3.4, 1.6, iz, 0.02); IB.box(0.15, 3.2, 7, wood, ix + 3.4, 1.6, iz, 0.02);
  for (let i = 0; i < 4; i++) IB.box(7, 0.18, 0.18, woodDark, ix, 2.9, iz - 2.6 + i * 1.6, 0.01);
  IB.box(0.15, 1.0, 0.15, woodDark, ix + 2.6, 0.5, iz - 2.5, 0.01);
  const shedIn = IB.done(); root.add(shedIn); ol(shedIn);
  const BLK = 0.5;
  const shedBlocks = new THREE.Group(); root.add(shedBlocks);
  for (let i = 0; i < 9; i++) { const r = Math.floor(i / 3), c = i % 3, top = i >= 6;
    const b = new THREE.Mesh(new THREE.BoxGeometry(BLK, BLK, BLK), i === 7 ? iceFace("happy") : iceM);
    b.position.set(ix + (top ? (c - 1) * 0.55 : (c - 1) * 0.55), top ? BLK * 1.5 + 0.01 : BLK / 2, iz - 1.2 + (top ? 0.15 : (r - 0.5) * 0.55)); b.castShadow = true; shedBlocks.add(b); }
  ol(shedBlocks, 0.01);
  const mound = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, Math.PI / 2), sawM); mound.position.set(ix, 0, iz - 1.2); mound.receiveShadow = true; root.add(mound); ol(mound, 0.01);
  const lampS = new THREE.PointLight("#ffd29a", 9, 9, 1.6); lampS.position.set(ix + 1.2, 2.6, iz + 0.8); root.add(lampS);
  const clump: THREE.Mesh[] = []; for (let i = 0; i < 26; i++) { const c = new THREE.Mesh(new THREE.SphereGeometry(0.03 + 0.03 * hash(i, 6), 6, 4), sawM); root.add(c); clump.push(c); }

  // ===================== INSIDE THE STONE HOUSE =====================
  const [tx, tz] = STI;
  const TB = new Builder();
  TB.box(8, 0.1, 8, stone, tx, -0.05, tz, 0.01); TB.box(8, 3.6, 0.3, stone, tx, 1.8, tz - 3, 0.03); TB.box(0.3, 3.6, 8, stone, tx - 3.6, 1.8, tz, 0.03); TB.box(0.3, 3.6, 8, stone, tx + 3.6, 1.8, tz, 0.03);
  const stoneIn = TB.done(); root.add(stoneIn); ol(stoneIn);
  const stack: THREE.Mesh[] = [];
  for (let i = 0; i < 27; i++) { const x = i % 3, y = Math.floor(i / 9), z = Math.floor(i / 3) % 3;
    const b = new THREE.Mesh(new THREE.BoxGeometry(BLK, BLK, BLK), iceM); b.userData = { x: tx + (x - 1) * 0.55, y: BLK / 2 + y * 0.52, z: tz - 1.5 + (z - 1) * 0.55, k: hash(i, 7), lvl: y };
    b.castShadow = true; root.add(b); stack.push(b); }
  const puddleM = new THREE.MeshStandardMaterial({ color: "#7cc4e8", roughness: 0.05, metalness: 0.2, transparent: true, opacity: 0.75 });
  const puddle = new THREE.Mesh(new THREE.CircleGeometry(1, 40), puddleM); puddle.rotation.x = -Math.PI / 2; puddle.position.set(tx, 0.012, tz - 1.2); root.add(puddle);
  const drips: THREE.Mesh[] = []; const dripM = new THREE.MeshStandardMaterial({ color: "#bfe8ff", roughness: 0.05, transparent: true, opacity: 0.9 });
  for (let i = 0; i < 24; i++) { const d = new THREE.Mesh(new THREE.SphereGeometry(0.035, 8, 6), dripM); d.scale.set(1, 1.6, 1); root.add(d); drips.push(d); }
  const lampT = new THREE.PointLight("#cfe6ff", 8, 10, 1.6); lampT.position.set(tx + 1, 3, tz + 1); root.add(lampT);
  const sunPatch = new THREE.PointLight("#ffcf80", 0, 8, 1.4); sunPatch.position.set(tx - 1.5, 2.5, tz + 1.5); root.add(sunPatch);

  // ===================== THE SAWDUST CLOSE-UP =====================
  const [mx, my, mz] = MICRO;
  const microBg = new THREE.Color("#5a3218");
  const grainM = new THREE.MeshStandardMaterial({ map: saw, roughness: 0.9 });
  const GB = new Builder();
  for (let i = 0; i < 150; i++) { const s = 0.18 + 0.2 * hash(i, 2);
    GB.put(new THREE.IcosahedronGeometry(1, 0), grainM, [mx - 3.2 + 6.4 * hash(i, 3), my - 2.6 + 5.2 * hash(i, 4), mz - 1.2 + 1.0 * hash(i, 5)], [hash(i, 6) * 3, hash(i, 7) * 3, 0], [s * (1.6 + hash(i, 8)), s, s * 0.8]); }
  const grains = GB.done(); root.add(grains); ol(grains, 0.01);
  const airM = new THREE.MeshStandardMaterial({ color: "#e8f8ff", transparent: true, opacity: 0.55, roughness: 0.05, emissive: new THREE.Color("#9fd8ff"), emissiveIntensity: 0.35 });
  const airs: THREE.Mesh[] = [];
  for (let i = 0; i < 46; i++) { const a = new THREE.Mesh(new THREE.SphereGeometry(0.1 + 0.1 * hash(i, 9), 16, 12), airM); a.position.set(mx - 2.4 + 4.6 * hash(i, 10), my - 2 + 4 * hash(i, 11), mz + 0.15 + 0.2 * hash(i, 12)); a.userData.f = 975 + 40 * hash(i, 13); root.add(a); airs.push(a); }
  const heatM = new THREE.MeshStandardMaterial({ color: "#ff6a2a", emissive: new THREE.Color("#ff4a10"), emissiveIntensity: 0.8, roughness: 0.5 });
  const heats: THREE.Group[] = [];
  for (let i = 0; i < 5; i++) { const g = new THREE.Group(); const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.6, 10), heatM); sh.rotation.z = Math.PI / 2; const hd = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.3, 12), heatM); hd.rotation.z = -Math.PI / 2; hd.position.x = 0.42; g.add(sh, hd); ol(g, 0.01);
    g.userData.y = my - 1.6 + 0.8 * i; root.add(g); heats.push(g); }
  const microIce = new THREE.Mesh(new THREE.BoxGeometry(1.1, 1.1, 1.1), iceFace("happy")); microIce.position.set(mx + 1.15, my, mz + 0.5); microIce.scale.setScalar(0.75); microIce.rotation.y = -0.35; root.add(microIce); ol(microIce, 0.01);
  const lampM = new THREE.PointLight("#ffe2b0", 12, 12, 1.4); lampM.position.set(mx, my + 1.5, mz + 3); root.add(lampM);
  const glowL = new THREE.PointLight("#ff6a20", 0, 6, 1.5); glowL.position.set(mx - 1.8, my, mz + 1); root.add(glowL);

  // ===================== THE ICE BLOCK IN A PUFFY JACKET (farm) =====================
  const jk = new THREE.Group(); jk.position.set(JK.x, 0, JK.z); root.add(jk);
  const jIce = new THREE.Mesh(new THREE.BoxGeometry(0.7, 0.7, 0.7), iceFace("cool")); jIce.position.y = 0.36; jk.add(jIce);
  const jacketM = mt("#d8352a", 0.25); const jacket = new THREE.Group(); jk.add(jacket);
  for (let k = 0; k < 3; k++) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.46, 0.085, 10, 4), jacketM); r.rotation.set(Math.PI / 2, 0, Math.PI / 4); r.scale.set(1, 1, 1.0); r.position.y = 0.07 + 0.12 * k; r.userData.k = k; jacket.add(r); }
  const zip = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.34, 0.02), mt("#e8d8a0", 0.6)); zip.position.set(0, 0.19, 0.46); jacket.add(zip);
  const jShadow = new THREE.Mesh(new THREE.CircleGeometry(0.6, 24), new THREE.MeshBasicMaterial({ color: "#000", transparent: true, opacity: 0.18, depthWrite: false })); jShadow.rotation.x = -Math.PI / 2; jShadow.position.y = 0.01; jk.add(jShadow);
  ol(jk, 0.01);

  // ===================== THE BEACH =====================
  const [bx, bz] = BEACH;
  const BB = new Builder();
  BB.box(40, 0.2, 30, mt("#f0d9a0"), bx, -0.1, bz - 4, 0.02);
  BB.cyl(0.04, 2.4, mt("#e8e0d0"), bx - 2.2, 1.2, bz - 1.5, [0, 0, 0.08], 8);
  BB.put(new THREE.ConeGeometry(1.6, 0.7, 12), mt("#e84a3a"), [bx - 2.3, 2.4, bz - 1.5], [0, 0, 0.08]);
  BB.box(1.6, 0.04, 0.8, mt("#3aa0d8"), bx + 2.0, 0.02, bz - 1.6, 0.01, [0, 0.3, 0]);
  // the cooler, cut in half: blue shell, thick foam walls, ice and cans inside, the lid open
  const W = 0.9, H = 0.55, D = 0.55, t = 0.1;
  const foamM = new THREE.MeshStandardMaterial({ map: foamTex(), roughness: 0.9 });
  const shellM = mt("#2f74c8", 0.3);
  BB.box(W, 0.03, D, shellM, bx, 0.015, bz, 0.01); BB.box(W, H, 0.03, shellM, bx, H / 2, bz - D / 2, 0.01); BB.box(0.03, H, D, shellM, bx - W / 2, H / 2, bz, 0.01); BB.box(0.03, H, D, shellM, bx + W / 2, H / 2, bz, 0.01);
  BB.box(W - 0.04, t, D - 0.02, foamM, bx, 0.03 + t / 2, bz, 0.005); BB.box(W - 0.04, H - 0.03, t, foamM, bx, H / 2 + 0.01, bz - D / 2 + 0.015 + t / 2, 0.005);
  BB.box(t, H - 0.03, D - 0.02, foamM, bx - W / 2 + 0.015 + t / 2, H / 2 + 0.01, bz, 0.005); BB.box(t, H - 0.03, D - 0.02, foamM, bx + W / 2 - 0.015 - t / 2, H / 2 + 0.01, bz, 0.005);
  for (let i = 0; i < 9; i++) BB.box(0.13, 0.11, 0.13, iceM, bx - 0.24 + 0.16 * (i % 4), 0.2 + 0.1 * Math.floor(i / 4), bz - 0.08 + 0.1 * (i % 2), 0.02, [0, i, 0.2 * hash(i)]);
  for (let i = 0; i < 3; i++) BB.cyl(0.05, 0.2, mt(["#e83a3a", "#3ac85a", "#f0c020"][i], 0.5), bx - 0.15 + 0.15 * i, 0.32, bz + 0.02, [0, 0, 0.15 * (i - 1)], 14);
  BB.box(W, 0.06, D, shellM, bx, H + 0.22, bz - D / 2 - 0.2, 0.02, [-1.2, 0, 0]);
  const beach = BB.done(); root.add(beach); ol(beach, 0.01);
  const seaM = new THREE.MeshStandardMaterial({ color: "#2f9ad0", roughness: 0.25, metalness: 0.1 });
  const seaP = new THREE.Mesh(new THREE.PlaneGeometry(200, 100), seaM); seaP.rotation.x = -Math.PI / 2; seaP.position.set(bx, 0.02, bz - 69); root.add(seaP);
  const foamL = new THREE.Mesh(new THREE.PlaneGeometry(200, 0.4), new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.8 })); foamL.rotation.x = -Math.PI / 2; foamL.position.set(bx, 0.03, bz - 19); root.add(foamL);

  // ===================== moving props =====================
  const shovel = new THREE.Group(); { const h = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 1.1, 8), mt("#8a5a30")); h.rotation.x = Math.PI / 2; h.position.z = 0.35;
    const b = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.03, 0.3), mt("#7a7f88", 0.6)); b.position.z = 0.98; b.rotation.x = 0.25; const load = new THREE.Mesh(new THREE.SphereGeometry(0.12, 10, 6), sawM); load.scale.y = 0.5; load.position.set(0, 0.05, 0.98); load.name = "load";
    shovel.add(h, b, load); ol(shovel, 0.01); } root.add(shovel);

  root.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).receiveShadow = true; });
  INK.color.set("#2a160e");
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);
  const warmCol = new THREE.Color("#f6dcb0"), coolCol = new THREE.Color("#dde8f4");

  const update = (F: number, cam: THREE.PerspectiveCamera, loc: string, a: Props) => {
    const t = 3 + F / 30, summer = F >= SUMMER;
    // seasons
    groundM.color.set(summer ? "#88c45a" : "#eef3fa"); snowCaps.visible = roofSnow.visible = !summer;
    const fogO = scene.fog as THREE.Fog;
    if (loc === "micro") { sky.visible = false; scene.background = microBg; fogO.color.copy(microBg); fogO.near = 3; fogO.far = 14; }
    else { sky.visible = true; scene.background = null; fogO.color.copy(baseFog).lerp(summer ? warmCol : coolCol, 0.5); fogO.near = 40; fogO.far = 600; }
    // snow falls around the camera (winter, outdoors)
    flakes.forEach((f, i) => { f.visible = !summer && loc === "farm"; const ph = (t * (0.18 + 0.1 * hash(i, 2)) + hash(i)) % 1;
      f.position.set(cam.position.x - 6 + 12 * hash(i, 3) + 0.3 * Math.sin(t + i), cam.position.y + 3 - 6 * ph, cam.position.z - 9 + 9 * hash(i, 5)); });
    // the mill saw spins and spits chips
    blade.rotation.z = -t * 14; chips.forEach((c, i) => { const ph = (t * 1.6 + hash(i)) % 1; c.visible = loc === "farm" && F < 240;
      c.position.set(MILL.x + 1.6 + 0.5 + 1.8 * ph * hash(i, 2), 1.2 + 1.0 * ph - 2.2 * ph * ph, MILL.z + 2.4 + 1.4 * ph * (hash(i, 3) - 0.3)); c.rotation.set(t * 9 + i, t * 7, 0); });
    // shed doors swing open
    const open = rp(F, 848, 866); doors.forEach((d, i) => { d.rotation.y = (i ? -1 : 1) * -1.9 * open; });
    // the shed: the mound rises while the kid buries the ice (S0), then the kid digs it down to show solid blocks (S13)
    const mh = F < 600 ? 0.55 + 0.6 * rp(F, -20, 100) : 1.15 - 0.62 * rp(F, 884, 926);
    mound.scale.set(1.55, mh, 1.35);
    // flying sawdust from the shovel
    clump.forEach((c, i) => { const shoveling = a.shovel && loc === "shed"; c.visible = !!shoveling; if (!shoveling) return; const ph = ((F * 0.35 / (Math.PI * 2)) + hash(i) * 0.35) % 1;
      const s = a.shovel![1], dig = F >= 872, dx = (dig ? -1 : 1) * Math.sign(SI[0] - s[0]) * 0.9, dz = (dig ? 0.5 : -0.5);
      c.position.set(s[0] + dx * ph + 0.2 * (hash(i, 2) - 0.5), s[1] + 0.6 * ph - 1.1 * ph * ph, s[2] + dz * ph + 0.2 * (hash(i, 3) - 0.5)); });
    // the stone house stack melts (July) into a puddle (August)
    const melt = rp(F, 640, 735);
    stack.forEach((b) => { const u = b.userData as { x: number; y: number; z: number; k: number; lvl: number }; const m = Math.min(1, Math.max(0, melt * 1.6 - u.lvl * 0.25 - u.k * 0.25));
      const s = Math.max(0.001, 1 - m); b.visible = s > 0.03; b.scale.set(0.95 + 0.05 * s, s, 0.95 + 0.05 * s); b.position.set(u.x, u.y * (1 - 0.85 * m) - BLK / 2 * (1 - s), u.z); });
    puddle.scale.setScalar(0.2 + 2.4 * melt); puddleM.opacity = melt > 0.02 ? 0.55 + 0.3 * melt : 0; puddle.visible = melt > 0.02;
    drips.forEach((d, i) => { const ph = (t * 1.3 + hash(i)) % 1, on = loc === "stone" && F >= 646 && F < 742; d.visible = on;
      d.position.set(STI[0] - 0.8 + 1.6 * hash(i, 2), 1.5 * (1 - melt * 0.8) * (1 - ph * ph), STI[1] - 1.5 - 0.8 + 1.6 * hash(i, 3)); });
    sunPatch.intensity = summer ? 4 + 6 * melt : 0;
    // the close-up: air pockets pop in, heat crawls in very slowly
    airs.forEach((p) => { const f0 = p.userData.f as number, k = rp(F, f0, f0 + 8); p.visible = F >= f0; p.scale.setScalar(Math.max(0.01, k * (1 + 0.05 * Math.sin(t * 3 + f0)))); });
    const crawl = rp(F, 1080, 1189); heats.forEach((h, i) => { h.visible = F >= 1060; h.position.set(MICRO[0] - 1.9 + 1.3 * crawl + 0.15 * Math.sin(t * 2 + i) * (i % 2 ? 1 : -1), h.userData.y + 0.1 * Math.sin(t * 3 + i * 2), MICRO[2] + 0.3); });
    glowL.intensity = F >= 1060 ? 14 * (0.8 + 0.2 * Math.sin(t * 4)) : 0;
    microIce.rotation.y = -0.35 + 0.05 * Math.sin(t * 2); microIce.position.y = MICRO[1] + 0.05 * Math.sin(t * 2.5);
    // the puffy jacket zips on
    const z = rp(F, 1195, 1215); jacket.children.forEach((r) => { const k = r.userData.k as number | undefined; if (k === undefined) return; const s = Math.max(0.01, rp(F, 1195 + 4 * k, 1205 + 4 * k)); r.scale.set(s * (1 + 0.04 * Math.sin(t * 4 + k)), s, s); r.visible = s > 0.02; });
    zip.visible = z > 0.9; jk.visible = F >= 1189 && F < 1244; jIce.rotation.y = 0.12 * Math.sin(t * 1.5); jk.position.y = 0.02 * Math.abs(Math.sin(t * 3));
    // carried blocks and the shovel
    carried.forEach((b, i) => { const p = a.carry?.[i]; b.visible = !!p; if (p) b.position.set(...p); });
    shovel.visible = !!a.shovel; if (a.shovel) { const [h, e] = a.shovel; shovel.position.set(...h); shovel.lookAt(new THREE.Vector3(...e)); (shovel.getObjectByName("load") as THREE.Mesh).visible = (F * 0.35) % (Math.PI * 2) < Math.PI; }
    lampS.visible = loc === "shed"; lampT.visible = loc === "stone"; lampM.visible = loc === "micro";
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 14, 8); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#33407e", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D, loc: string) => applySiteLight(group, loc === "shed" ? { color: "#ffe0b4", ambient: "#a89cc8" } : loc === "stone" ? { color: "#e4eeff", ambient: "#8a96c4" } : { color: "#fff0dc", ambient: "#b4c2e6" }),
  };
};
