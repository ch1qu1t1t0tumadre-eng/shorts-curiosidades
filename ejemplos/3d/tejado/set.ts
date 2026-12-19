// Tejado · THE WORLD (m): a mountain village — snowy peaks and pines, a small square, the kid's town hall with a steep "witch's hat" roof
// and the rival's town hall with a flat roof (party up top), snow that slides off one and piles up on the other, rain, night, and the
// dance hall inside the flat building whose ceiling bows.
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat, mountLight, palette, paintedSky, fog } from "../../kit/light";
import { inkOutline, INK } from "../../kit/ink";
import { applySiteLight } from "../../kit/character/paint";
import { KH, RH, HW, HD, WALL, RIDGE, RM, D_SCALE, snowGround, roofSnow, wetness, kidRoofSnow, slide, snowWall, night, sag, raining } from "./layout";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const ol = (o: THREE.Object3D, w = 0.012) => inkOutline(o, { width: w, min: 1.5, max: 4.5 });
type V = [number, number, number];
const planks = (base: string) => { const t = cv(256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256); g.strokeStyle = "rgba(60,30,10,0.35)"; g.lineWidth = 3; for (let y = 0; y < 256; y += 32) { g.beginPath(); g.moveTo(0, y); g.lineTo(256, y); g.stroke(); }
  for (let i = 0; i < 40; i++) { g.fillStyle = "rgba(60,30,10,0.18)"; g.fillRect(256 * hash(i), 32 * Math.floor(8 * hash(i, 2)) + 4, 30, 2); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
const shingles = () => { const t = cv(256, 256, (g) => { g.fillStyle = "#7a3a2a"; g.fillRect(0, 0, 256, 256); for (let r = 0; r < 8; r++) for (let c = 0; c < 8; c++) { g.fillStyle = hash(r * 8 + c, 9) > 0.5 ? "#8a4432" : "#6a3022"; g.fillRect(c * 32 + (r % 2) * 16, r * 32, 30, 30); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };

export type Props = { hammer?: { p: V; ang: number; ry: number } | null; paper?: { p: V; ry: number } | null; sign?: { p: V; ry: number; k: 0 | 1 } | null; doorPush?: number; fiddle?: V | null };

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.05;
  const P = palette("#fff0dc", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.45, 0.6, 0.66], strength: 3.2, fill: 1.4, warm: "#ffe0b8", soft: 1.4, skyCol: "#c8dcf4", groundCol: "#a8b890", map: 4096 });
  P.skyTop.set("#3a86e4"); P.horizon.set("#e4ecf4");
  paintedSky(scene, P, L.sunDir, { halo: 0.9 }); fog(scene, P, 80, 600);
  const root = new THREE.Group(); scene.add(root);
  const wood = mt("#9a6c40"), woodD = mt("#6a4a2a");

  // ===================== valley, peaks, pines =====================
  const G = new Builder();
  G.box(600, 0.2, 600, mt("#8aa868"), 0, -0.1, 0, 0); G.box(44, 0.06, 26, mt("#c8b898"), 0, 0.01, 6, 0);   // the square
  for (let i = 0; i < 14; i++) { const a = -0.3 + (i / 13) * Math.PI * 1.1 - Math.PI * 0.95, r = 180 + 60 * hash(i, 3), h = 60 + 70 * hash(i, 4), w = 50 + 40 * hash(i, 5);
    const x = Math.cos(a) * r, z = Math.sin(a) * r; G.put(new THREE.ConeGeometry(w, h, 6), mt("#6a7a8a"), [x, h / 2, z]); G.put(new THREE.ConeGeometry(w * 0.42, h * 0.42, 6), mt("#f4f6fa"), [x, h * 0.79, z]); }
  const valley = G.done(false); root.add(valley); ol(valley, 0.05);
  const TB = new Builder();
  for (let i = 0; i < 60; i++) { const a = hash(i, 11) * Math.PI * 2, r = 26 + 60 * hash(i, 12), x = Math.cos(a) * r, z = Math.sin(a) * r - 10; if (Math.abs(x) < 24 && z > -12 && z < 22) continue;
    const s = 0.8 + 0.6 * hash(i, 13); TB.cyl(0.25 * s, 1.4 * s, mt("#5a3a22"), x, 0.7 * s, z, [0, 0, 0], 6); for (let k = 0; k < 3; k++) TB.put(new THREE.ConeGeometry((2.2 - 0.5 * k) * s, 2.4 * s, 8), mt("#2f6a44"), [x, (2.0 + 1.3 * k) * s, z]); }
  const pines = TB.done(); root.add(pines); ol(pines, 0.02);
  // background cottages
  const CB = new Builder(); for (let i = 0; i < 8; i++) { const x = -40 + i * 11 + 3 * hash(i, 21), z = -24 - 6 * hash(i, 22); CB.box(6, 3.5, 5, mt(["#c8a070", "#a87850", "#d8b888"][i % 3]), x, 1.75, z, 0.03); CB.put(new THREE.ConeGeometry(4.6, 3, 4), mt("#6a3022"), [x, 5.0, z], [0, Math.PI / 4, 0]); }
  const cottages = CB.done(); root.add(cottages); ol(cottages, 0.015);

  // ===================== the two halls =====================
  const wallM = new THREE.MeshStandardMaterial({ map: planks("#c8945a"), roughness: 0.85 }), wallR = new THREE.MeshStandardMaterial({ map: planks("#b8a07a"), roughness: 0.85 });
  const hall = (cx: number, cz: number, m: THREE.Material, B: Builder) => { B.put(new THREE.BoxGeometry(2 * HW, WALL, 2 * HD), m, [cx, WALL / 2, cz]);
    for (const dx of [-2.6, 2.6]) B.box(1.4, 1.6, 0.12, mt("#3a4a5a", 0.4), cx + dx, 2.3, cz + HD + 0.04, 0); B.box(1.6, 2.6, 0.12, woodD, cx, 1.3, cz + HD + 0.04, 0);
    B.box(2 * HW + 0.3, 0.3, 0.3, woodD, cx, WALL, cz + HD, 0.02); B.box(2.4, 0.2, 1.4, wood, cx, 0.1, cz + HD + 0.7, 0.01); };
  const KB = new Builder(); hall(KH[0], KH[1], wallM, KB);
  // the steep "witch's hat" roof (two planes meeting at the ridge, a gable)
  const roofM = new THREE.MeshStandardMaterial({ map: shingles(), roughness: 0.8 }); (roofM.map as THREE.Texture).repeat.set(3, 3);
  const slopeL = Math.hypot(HW + 0.4, RIDGE - WALL), ang = Math.atan2(RIDGE - WALL, HW + 0.4);
  for (const s of [-1, 1]) KB.put(new THREE.BoxGeometry(slopeL, 0.25, 2 * HD + 0.8), roofM, [KH[0] + s * (HW + 0.4) / 2, (WALL + RIDGE) / 2, KH[1]], [0, 0, -s * ang]);
  { const sh = new THREE.Shape(); sh.moveTo(-HW, 0); sh.lineTo(HW, 0); sh.lineTo(0, RIDGE - WALL); sh.lineTo(-HW, 0); const gg = new THREE.ExtrudeGeometry(sh, { depth: 0.2, bevelEnabled: false });
    for (const dz of [HD - 0.2, -HD]) KB.put(gg, wallM, [KH[0], WALL, KH[1] + dz]); }
  KB.box(0.5, 0.5, 0.5, mt("#d8a83a", 0.5), KH[0], RIDGE + 0.25, KH[1] + HD, 0.05);   // a gold finial
  const kidHall = KB.done(); root.add(kidHall); ol(kidHall, 0.014);
  const RB = new Builder(); hall(RH[0], RH[1], wallR, RB);
  RB.box(2 * HW + 0.6, 0.35, 2 * HD + 0.6, mt("#7a6a5a"), RH[0], WALL + 0.17, RH[1], 0.02);   // the flat roof
  for (const s of [-1, 1]) { RB.box(2 * HW + 0.6, 0.12, 0.12, wood, RH[0], WALL + 1.1, RH[1] + s * (HD + 0.25), 0); RB.box(0.12, 0.12, 2 * HD + 0.6, wood, RH[0] + s * (HW + 0.25), WALL + 1.1, RH[1], 0);
    for (let k = -4; k <= 4; k++) { RB.box(0.08, 0.9, 0.08, wood, RH[0] + k * 1.2, WALL + 0.7, RH[1] + s * (HD + 0.25), 0); RB.box(0.08, 0.9, 0.08, wood, RH[0] + s * (HW + 0.25), WALL + 0.7, RH[1] + k * 1.6, 0); } }
  RB.box(0.3, WALL + 1, 0.3, woodD, RH[0] + HW + 0.6, (WALL + 1) / 2, RH[1] + HD - 1, 0); for (let k = 0; k < 9; k++) RB.box(0.6, 0.06, 0.12, woodD, RH[0] + HW + 0.6, 0.5 + k * 0.5, RH[1] + HD - 1, 0);   // ladder
  const rivalHall = RB.done(); root.add(rivalHall); ol(rivalHall, 0.014);
  // signs over the doors
  const sgn = (txt: string) => cv(512, 128, (g) => { g.fillStyle = "#f4ead6"; g.fillRect(0, 0, 512, 128); g.strokeStyle = "#4a2a1a"; g.lineWidth = 8; g.strokeRect(8, 8, 496, 112); g.fillStyle = "#4a2a1a"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = "bold 62px serif"; g.fillText(txt, 256, 68); });
  for (const [c, txt] of [[KH, "TOWN HALL"], [RH, "TOWN HALL"]] as [[number, number], string][]) { const s = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 0.8), new THREE.MeshStandardMaterial({ map: sgn(txt) })); s.position.set(c[0], 3.35, c[1] + HD + 0.1); root.add(s); }
  const rent = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.6), new THREE.MeshStandardMaterial({ map: sgn("FOR RENT") })); rent.position.set(KH[0] + 2.6, 2.3, KH[1] + HD + 0.12); root.add(rent);
  // party lanterns on the flat roof
  const lanterns: THREE.Mesh[] = []; for (let k = 0; k < 14; k++) { const x = RH[0] - HW + (2 * HW) * (k / 13), z = RH[1] + HD + 0.25, y = WALL + 1.6 - 0.35 * Math.sin((k / 13) * Math.PI);
    const l = new THREE.Mesh(new THREE.SphereGeometry(0.16, 10, 8), mt(["#f2c230", "#e8762a", "#c9302c"][k % 3], 0, "#ffd890", 0.6)); l.position.set(x, y, z); root.add(l); lanterns.push(l); }
  for (const s of [-1, 1]) { const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.8, 6), wood); pole.position.set(RH[0] + s * HW, WALL + 1.0, RH[1] + HD + 0.25); root.add(pole); lanterns.push(pole); }

  // ===================== snow =====================
  const snowM = new THREE.MeshStandardMaterial({ color: "#f4f6fa", roughness: 0.95, transparent: true, opacity: 0, depthWrite: false });
  const snowG = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), snowM); snowG.rotation.x = -Math.PI / 2; snowG.position.y = 0.03; root.add(snowG);
  const sm2 = mt("#f2f4f8"), wetM = mt("#c8ccd4");
  const roofPack = new THREE.Mesh(new THREE.BoxGeometry(2 * HW + 0.5, 1, 2 * HD + 0.5), sm2); roofPack.position.set(RH[0], WALL + 0.35, RH[1]); root.add(roofPack); ol(roofPack, 0.01);
  const stick = new THREE.Group(); { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 1.6, 8), mt("#f4f0e6")); p.position.y = 0.8; stick.add(p);
    for (let k = 0; k < 5; k++) { const b = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 0.08, 8), mt("#c9302c")); b.position.y = 0.15 + 0.3 * k; stick.add(b); } stick.position.set(RH[0] + 0.6, WALL + 0.35, RH[1] + 0.6); root.add(stick); ol(stick, 0.008); }
  const kidSnow: THREE.Mesh[] = []; for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(slopeL * 0.98, 1, 2 * HD + 0.6), sm2); m.rotation.z = -s * ang; root.add(m); kidSnow.push(m); ol(m, 0.01); }
  const walls: THREE.Mesh[] = []; for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.BoxGeometry(1.8, 1, 2 * HD + 1.2), sm2); w.position.set(KH[0] + s * (HW + 1.1), 0, KH[1]); root.add(w); walls.push(w); ol(w, 0.01); }
  const flakes: THREE.Mesh[] = []; const flM = new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.9, depthWrite: false });
  for (let i = 0; i < 240; i++) { const f = new THREE.Mesh(new THREE.CircleGeometry(0.03 + 0.025 * hash(i, 61), 6), flM); root.add(f); flakes.push(f); }
  const rain: THREE.Mesh[] = []; const rM = new THREE.MeshBasicMaterial({ color: "#c8d8f0", transparent: true, opacity: 0.6, depthWrite: false });
  for (let i = 0; i < 160; i++) { const r = new THREE.Mesh(new THREE.PlaneGeometry(0.025, 0.9), rM); root.add(r); rain.push(r); }

  // ===================== inside the flat hall (the dance) =====================
  const IB = new Builder(), [ix, iz] = RM;
  IB.box(12, 0.2, 10, mt("#8a5a3a"), ix, -0.1, iz, 0); IB.put(new THREE.BoxGeometry(12, 5, 0.3), wallR, [ix, 2.5, iz - 5]); IB.put(new THREE.BoxGeometry(0.3, 5, 10), wallR, [ix - 6, 2.5, iz]); IB.put(new THREE.BoxGeometry(0.3, 5, 10), wallR, [ix + 6, 2.5, iz]);
  for (let k = -2; k <= 2; k++) IB.box(0.25, 5, 0.25, woodD, ix + k * 2.8, 2.5, iz - 4.8, 0);
  IB.box(3, 0.5, 1.6, wood, ix - 3.6, 0.25, iz - 3.6, 0.02);   // the fiddler's stage
  for (let k = 0; k < 10; k++) { const l = new THREE.Mesh(new THREE.SphereGeometry(0.14, 10, 8), mt(["#f2c230", "#e8762a", "#c9302c"][k % 3], 0, "#ffd890", 0.8)); l.position.set(ix - 5 + k * 1.1, 3.9 - 0.3 * Math.sin((k / 9) * Math.PI), iz - 4.7); root.add(l); }
  const inside = IB.done(); root.add(inside); ol(inside, 0.012);
  // the ceiling: a grid of beams + boards that bows down in the middle
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(12, 10, 24, 20), new THREE.MeshStandardMaterial({ map: planks("#a87850"), side: THREE.DoubleSide, roughness: 0.85 }));
  ceil.rotation.x = Math.PI / 2; ceil.position.set(ix, 4.4, iz); root.add(ceil); const cBase = (ceil.geometry.attributes.position.array as Float32Array).slice();
  const beams: THREE.Mesh[] = []; for (let k = -2; k <= 2; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(12, 0.3, 0.3), woodD); b.position.set(ix, 4.25, iz + k * 2); root.add(b); beams.push(b); ol(b, 0.01); }
  const lampI = new THREE.PointLight("#ffd8a0", 10, 16, 1.4); lampI.position.set(ix, 3.6, iz); root.add(lampI);
  const doorR = new THREE.Group(); doorR.position.set(RH[0] - 0.8, 0, RH[1] + HD + 0.08); root.add(doorR); { const d = new THREE.Mesh(new THREE.BoxGeometry(1.6, 2.6, 0.1), woodD); d.position.set(0.8, 1.3, 0); doorR.add(d); ol(doorR, 0.01); }
  const glowR = new THREE.PointLight("#ffd8a0", 0, 10, 1.4); glowR.position.set(RH[0], 1.6, RH[1] + HD + 1); root.add(glowR);

  // ===================== props =====================
  const hammer = new THREE.Group(); { const h = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.04, 0.34), wood); h.position.z = 0.12; const hd = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.08, 0.16), mt("#5a5a5a", 0.6)); hd.position.z = 0.3; hammer.add(h, hd); ol(hammer, 0.006); } root.add(hammer);
  const paperT = cv(512, 700, (g) => { g.fillStyle = "#f2ecdc"; g.fillRect(0, 0, 512, 700); g.fillStyle = "#1e1e24"; g.textAlign = "center"; g.font = "bold 44px serif"; g.fillText("THE VALLEY GAZETTE", 256, 60); g.fillRect(20, 76, 472, 6);
    g.font = "bold 84px serif"; g.fillText("THE WITCH'S", 256, 190); g.fillStyle = "#b8352a"; g.font = "bold 130px serif"; g.fillText("HAT", 256, 330); g.fillStyle = "#1e1e24"; g.beginPath(); g.moveTo(256, 380); g.lineTo(150, 560); g.lineTo(362, 560); g.fill(); g.fillRect(110, 556, 292, 18); });
  const paper = new THREE.Mesh(new THREE.PlaneGeometry(0.38, 0.52), new THREE.MeshStandardMaterial({ map: paperT, side: THREE.DoubleSide, roughness: 0.9 })); root.add(paper);
  const signTs = [["THE VALLEY'S", "BEST BUILDING WINS"], ["$$$", "EVERY JOB IN TOWN"]].map(([a, b]) => cv(768, 400, (g) => { g.fillStyle = "#f6ead0"; g.fillRect(0, 0, 768, 400); g.strokeStyle = "#1e1e24"; g.lineWidth = 16; g.strokeRect(8, 8, 752, 384); g.textAlign = "center"; g.fillStyle = "#b8352a"; g.font = "bold 92px serif"; g.fillText(a, 384, 170); g.fillStyle = "#1e1e24"; g.font = "bold 52px serif"; g.fillText(b, 384, 280); }));
  const signs = signTs.map((t) => { const s = new THREE.Group(); const b = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.73), new THREE.MeshStandardMaterial({ map: t, side: THREE.DoubleSide })); b.position.y = 0.9; const st = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.2, 6), wood); st.position.y = 0.2; s.add(b, st); ol(s, 0.008); root.add(s); return s; });
  const fiddle = new THREE.Group(); { const b = new THREE.Mesh(new THREE.SphereGeometry(0.12, 10, 8), mt("#a8521e", 0.4)); b.scale.set(0.7, 1.2, 0.35); const n = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.25, 0.03), mt("#2a1a10")); n.position.y = 0.22; fiddle.add(b, n); ol(fiddle, 0.006); } root.add(fiddle);

  root.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).receiveShadow = true; });
  INK.color.set("#2a160e");
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);

  const update = (F: number, cam: THREE.PerspectiveCamera, a: Props) => {
    const t = 3 + F / 30, sg = snowGround(F), nt = night(F);
    snowM.opacity = 0.92 * sg;
    const rs = roofSnow(F); roofPack.visible = rs > 0.01; roofPack.scale.y = Math.max(0.01, rs); roofPack.position.y = WALL + 0.35 + rs / 2; roofPack.material = wetness(F) > 0.5 ? wetM : sm2;
    const ks = kidRoofSnow(F), sl = slide(F); kidSnow.forEach((m, i) => { const s = i ? 1 : -1; m.visible = ks > 0.01; m.scale.y = Math.max(0.01, ks * 2); const d = sl * (slopeL * 0.9);
      m.position.set(KH[0] + s * ((HW + 0.4) / 2 + Math.cos(ang) * d), (WALL + RIDGE) / 2 + 0.2 - Math.sin(ang) * d, KH[1]); });
    const sw = snowWall(F); walls.forEach((w) => { w.visible = sw > 0.02; w.scale.y = Math.max(0.01, sw * 2.2); w.position.y = sw * 1.1; });
    const snowing = ((F >= 1071 && F < 1300) || F >= 1820) && cam.position.x < 400; flakes.forEach((f, i) => { f.visible = snowing; if (!snowing) return; const ph = (t * (0.18 + 0.1 * hash(i, 62)) * (F >= 1820 ? 2.2 : 1) + hash(i, 63)) % 1;
      f.position.set(cam.position.x - 6 + 12 * hash(i, 64) + 0.3 * Math.sin(t + i) + (F >= 1820 ? 2 * ph : 0), cam.position.y + 3 - 6 * ph, cam.position.z - 6 + 12 * hash(i, 65)); f.lookAt(cam.position); });
    rain.forEach((r, i) => { r.visible = raining(F); if (!r.visible) return; const ph = (t * 1.6 + hash(i, 66)) % 1; r.position.set(cam.position.x - 8 + 16 * hash(i, 67), cam.position.y + 5 - 10 * ph, cam.position.z - 10 + 8 * hash(i, 68)); r.rotation.z = 0.12; });
    lanterns.forEach((l) => (l.visible = F >= 790 && F < 1071));
    // the ceiling bows
    const sgv = sag(F), pa = ceil.geometry.attributes.position as THREE.BufferAttribute, arr = pa.array as Float32Array;
    for (let i = 0; i < pa.count; i++) { const x = cBase[i * 3], y = cBase[i * 3 + 1]; arr[i * 3 + 2] = cBase[i * 3 + 2] + sgv * Math.cos((x / 12) * Math.PI) * Math.cos((y / 10) * Math.PI); } pa.needsUpdate = true;
    beams.forEach((b, k) => { b.position.y = 4.25 - sgv * Math.cos(((k - 2) * 2 / 10) * Math.PI) * 0.9; b.rotation.z = 0.004 * Math.sin(F * 1.3) * (sgv > 0.03 ? 1 : 0); });
    lampI.visible = cam.position.x > RM[0] - 40;
    // props
    hammer.visible = !!a.hammer; if (a.hammer) { hammer.position.set(...a.hammer.p); hammer.rotation.set(a.hammer.ang, a.hammer.ry, 0, "YXZ"); }
    paper.visible = !!a.paper; if (a.paper) { paper.position.set(...a.paper.p); paper.rotation.set(-0.12, a.paper.ry, 0.03 * Math.sin(t * 2)); }
    signs.forEach((s, k) => { const on = !!a.sign && a.sign.k === k; s.visible = on; if (on) { s.position.set(...a.sign!.p); s.rotation.set(0, a.sign!.ry, 0.05 * Math.sin(t * 2.4)); } });
    fiddle.visible = !!a.fiddle; if (a.fiddle) { fiddle.position.set(...a.fiddle); fiddle.rotation.set(0.3, 0, 0.6); }
    doorR.rotation.y = -0.5 + 0.35 * (a.doorPush ?? 0) * 0 - (F >= 1828 && F < 1940 ? 0.35 + 0.08 * Math.sin(F * 0.7) : 0.0) + (F < 1828 ? 0.5 : 0);
    glowR.intensity = 5 * nt;
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 22, 8); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#4a4a7e", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D, inside: boolean) => applySiteLight(group, inside ? { color: "#ffe2bc", ambient: "#a8a4d6" } : { color: "#fff0d8", ambient: "#b4c2e6" }),
  };
};
