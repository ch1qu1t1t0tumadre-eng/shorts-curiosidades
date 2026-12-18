// Presa · THE WORLD (m): two red-rock canyons side by side (the rival's at x = RX, the kid's at x = KX), each with its dam at z = 0
// (the rival's straight, the kid's an arch bulging upstream), the reservoirs, the plateau between them (prize sign, cement truck,
// the boss's site hut), snowy mountains upstream, and everything that moves (the pour, the bow, the cracks, the breach, the flood).
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat, mountLight, palette, paintedSky, fog } from "../../kit/light";
import { paintedWood } from "../../kit/painted_wood";
import { inkOutline, INK } from "../../kit/ink";
import { applySiteLight } from "../../kit/character/paint";
import { RX, KX, HALF, FLOOR, CREST, THICK, arcZ, rivalWater, kidWater, rivalHeight, bow, breach, lin, rp, D_SCALE } from "./layout";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const ol = (o: THREE.Object3D, w = 0.012) => inkOutline(o, { width: w, min: 1.5, max: 4.5 });
type V = [number, number, number];

const strataTex = (seed: number) => { const t = cv(512, 1024, (g) => {
  const cols = ["#c0472a", "#e0753a", "#f2a65a", "#b23a2c", "#d8603a", "#f6c88a", "#9a3a3e", "#e88a48", "#c85a34", "#f0b070"];
  let y = 0, i = 0; while (y < 1024) { const h = 18 + 70 * hash(i + seed, 2); g.fillStyle = cols[(i + seed) % cols.length];
    g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= 512; x += 32) g.lineTo(x, y + 6 * Math.sin(x * 0.02 + i)); g.lineTo(512, y + h + 8); g.lineTo(0, y + h + 8); g.fill(); y += h; i++; }
  for (let k = 0; k < 900; k++) { g.fillStyle = `rgba(${hash(k, 3) > 0.5 ? "255,230,200" : "90,30,20"},${0.08 + 0.1 * hash(k, 4)})`; g.fillRect(hash(k) * 512, hash(k, 2) * 1024, 2 + 30 * hash(k, 5), 2 + 3 * hash(k, 6)); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
const sandTex = () => { const t = cv(512, 512, (g) => { g.fillStyle = "#e9b47a"; g.fillRect(0, 0, 512, 512);
  for (let k = 0; k < 2500; k++) { g.fillStyle = hash(k, 3) > 0.5 ? "rgba(255,225,180,0.35)" : "rgba(170,90,50,0.25)"; g.fillRect(hash(k) * 512, hash(k, 2) * 512, 2 + 4 * hash(k, 4), 2 + 3 * hash(k, 5)); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(30, 30); return t; };
/** poured concrete: pale grey with the lift lines of the formwork */
const concreteTex = () => { const t = cv(256, 512, (g) => { g.fillStyle = "#cfc9bf"; g.fillRect(0, 0, 256, 512);
  for (let k = 0; k < 1400; k++) { g.fillStyle = hash(k, 3) > 0.5 ? "rgba(255,255,255,0.18)" : "rgba(80,70,60,0.12)"; g.fillRect(hash(k) * 256, hash(k, 2) * 512, 2 + 3 * hash(k, 4), 2 + 2 * hash(k, 5)); }
  g.strokeStyle = "rgba(90,80,70,0.35)"; g.lineWidth = 3; for (let y = 32; y < 512; y += 64) { g.beginPath(); g.moveTo(0, y); g.lineTo(256, y); g.stroke(); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, 4); return t; };
const signTex = (lines: [string, string, number][], w = 1024, h = 512, bg = "#f6ead0", border = "#b8352a") => cv(w, h, (g) => {
  g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = border; g.lineWidth = 26; g.strokeRect(13, 13, w - 26, h - 26); g.textAlign = "center";
  let y = 0; for (const [t, c, s] of lines) { y += s * 1.15; g.fillStyle = c; g.font = `bold ${s}px serif`; g.fillText(t, w / 2, y + 30); } });

export type Props = { bino?: V | null; radio?: V | null; paper?: { p: V; ry: number } | null; scissors?: V | null; frame?: { p: V; ry: number } | null };

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.05; gl.localClippingEnabled = true;
  const P = palette("#fff0dc", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.45, 0.7, 0.55], strength: 3.4, fill: 1.3, warm: "#ffd9a8", soft: 1.4, skyCol: "#bcd4f6", groundCol: "#f0b880", map: 4096 });
  P.skyTop.set("#2f7ce6"); P.horizon.set("#cfe2f6");
  paintedSky(scene, P, L.sunDir, { halo: 0.9 }); fog(scene, P, 90, 800);
  const root = new THREE.Group(); scene.add(root);
  const wood = paintedWood({ base: "#9a6c40", width: 0.2, len: 2.2, metres: 2, grain: 1, variation: 0.14, nails: true });
  const sand = new THREE.MeshStandardMaterial({ map: sandTex(), roughness: 0.95 });
  const strata = [0, 3, 6].map((s) => { const m = new THREE.MeshStandardMaterial({ map: strataTex(s), roughness: 0.9 }); m.map!.repeat.set(3, 1); return m; });
  const rockTop = mt("#e2a46a");
  const concrete = new THREE.MeshStandardMaterial({ map: concreteTex(), roughness: 0.85 });

  // ===================== THE TWO CANYONS =====================
  const slab = (x0: number, x1: number, y0: number, y1: number, z0: number, z1: number, s: number) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), [strata[s], strata[s], y1 >= -0.01 ? sand : rockTop, rockTop, strata[s], strata[s]]);
    m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); m.castShadow = m.receiveShadow = true; root.add(m); };
  for (const cx of [RX, KX]) for (const side of [-1, 1]) for (let zi = -20; zi < 14; zi++) {
    const z0 = zi * 10, z1 = z0 + 10, near = zi === 0 || zi === -1, j = hash(zi + 40 + cx, side + 3);
    const e0 = HALF + (near ? 0 : 1 + 3 * j) + (zi < -1 ? 3 + 2 * hash(zi, 8) : 0);           // the reservoir widens upstream
    const outer = (cx === RX && side > 0) || (cx === KX && side < 0) ? 30 - Math.abs(cx - 30) + 30 : 110;
    const a = cx + side * e0, b = cx + side * outer; const lo = Math.min(a, b), hi = Math.max(a, b);
    slab(lo, hi, -12, 0, z0, z1, (zi + 20) % 3);
    const e1 = e0 - 0.8 - 1.5 * hash(zi + cx, 7); const a1 = cx + side * e1; slab(Math.min(a1, b), Math.max(a1, b), -22, -12, z0, z1, (zi + 21) % 3);
    const e2 = e0 - 1.6 - 1.2 * hash(zi + cx, 9); const a2 = cx + side * Math.max(e2, 4); slab(Math.min(a2, b), Math.max(a2, b), FLOOR - 2, -22, z0, z1, (zi + 22) % 3); }
  // the river beds
  for (const cx of [RX, KX]) { const bed = new THREE.Mesh(new THREE.PlaneGeometry(30, 400), rockTop); bed.rotation.x = -Math.PI / 2; bed.position.set(cx, FLOOR, -50); root.add(bed); }
  const flowM = new THREE.MeshStandardMaterial({ color: "#3a9ad0", roughness: 0.2, metalness: 0.1 });
  const rivers = [RX, KX].map((cx) => { const r = new THREE.Mesh(new THREE.PlaneGeometry(5, 180), flowM); r.rotation.x = -Math.PI / 2; r.position.set(cx, FLOOR + 0.2, 92); root.add(r); return r; });
  // mesas and the snowy mountains upstream
  const MB = new Builder(), caps: THREE.Mesh[] = [];
  for (let i = 0; i < 7; i++) { const x = -120 + 300 * hash(i, 11), z = 180 + 120 * hash(i, 12), w = 30 + 40 * hash(i, 13), h = 20 + 25 * hash(i, 14); slab(x - w / 2, x + w / 2, -20, h - 20, z - 15, z + 15, i % 3); }
  for (let i = 0; i < 6; i++) { const x = -60 + 40 * i + 15 * hash(i, 21), z = -260 - 60 * hash(i, 22), h = 70 + 50 * hash(i, 23), r = 50 + 30 * hash(i, 24);
    MB.put(new THREE.ConeGeometry(r, h, 7), mt(i % 2 ? "#7a6a8a" : "#8a7a96"), [x, h / 2 - 20, z], [0, i, 0]);
    const cap = new THREE.Mesh(new THREE.ConeGeometry(r * 0.42, h * 0.42, 7), mt("#ffffff")); cap.position.set(x, h - 20 - h * 0.21, z); cap.rotation.y = i; cap.userData = { h, base: h - 20 - h * 0.21 }; root.add(cap); caps.push(cap); }
  const mts = MB.done(false); root.add(mts);
  const falls: THREE.Mesh[] = []; for (let i = 0; i < 6; i++) { const f = new THREE.Mesh(new THREE.PlaneGeometry(3, 40), new THREE.MeshBasicMaterial({ color: "#dff4ff", transparent: true, opacity: 0, fog: false }));
    f.position.set(-50 + 40 * i, 5, -215); root.add(f); falls.push(f); }

  // ===================== THE RIVAL'S STRAIGHT WALL =====================
  const SEG = 9, segW = (2 * HALF + 2) / SEG, rivalSegs: THREE.Mesh[] = [];
  for (let i = 0; i < SEG; i++) { const x = RX - HALF - 1 + segW * (i + 0.5), h = CREST - FLOOR + 1;
    const g = new THREE.BoxGeometry(segW + 0.02, h, THICK); g.translate(0, h / 2, 0);
    const m = new THREE.Mesh(g, concrete); m.position.set(x, FLOOR - 1, 0); m.castShadow = m.receiveShadow = true; m.userData.x = x; root.add(m); rivalSegs.push(m); }
  const rivalGroup = new THREE.Group(); rivalSegs.forEach((m) => ol(m, 0.01));
  // cracks on the downstream face, and the water that sprays from them
  const cracks: THREE.Mesh[] = []; const crackM = new THREE.MeshBasicMaterial({ color: "#2a1a14" });
  for (let i = 0; i < 22; i++) { const c = new THREE.Mesh(new THREE.PlaneGeometry(0.06, 1.2 + 2.5 * hash(i, 31)), crackM); c.userData = { x: RX - 3 + 6 * hash(i, 32), y: -20 + 14 * hash(i, 33), a: hash(i, 34) * 2 - 1, f: 1980 + 60 * hash(i, 35) }; root.add(c); cracks.push(c); }
  const jetM = new THREE.MeshBasicMaterial({ color: "#e4f6ff" }); const jets: THREE.Mesh[] = [];
  for (let i = 0; i < 90; i++) { const j = new THREE.Mesh(new THREE.SphereGeometry(0.09 + 0.1 * hash(i, 41), 6, 4), jetM); root.add(j); jets.push(j); }
  // the flood through the breach: a tongue of water and a cloud of spray
  const tongue = new THREE.Mesh(new THREE.BoxGeometry(6, 1, 1), new THREE.MeshStandardMaterial({ color: "#5ab0dc", roughness: 0.15, transparent: true, opacity: 0.92 })); root.add(tongue);
  const spray: THREE.Mesh[] = []; const sprayM = new THREE.MeshBasicMaterial({ color: "#f4fbff", transparent: true, opacity: 0.85 });
  for (let i = 0; i < 120; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.3 + 0.7 * hash(i, 51), 8, 6), sprayM); root.add(s); spray.push(s); }

  // ===================== THE KID'S ARCH =====================
  const AB = new Builder(), N = 18, xs = (i: number) => -HALF - 0.6 + (2 * HALF + 1.2) * i / N;
  for (let i = 0; i < N; i++) { const xa = xs(i), xb = xs(i + 1), za = arcZ(xa), zb = arcZ(xb), len = Math.hypot(xb - xa, zb - za), h = CREST - FLOOR + 1;
    AB.at([KX + (xa + xb) / 2, FLOOR - 1 + h / 2, (za + zb) / 2], [0, -Math.atan2(zb - za, xb - xa), 0], 1, () => { AB.box(len + 0.05, h, THICK, concrete, 0, 0, 0, 0);
      AB.box(len + 0.05, 0.5, 0.18, concrete, 0, h / 2 + 0.25, THICK / 2 - 0.09, 0.01); }); }
  const arch = AB.done(); root.add(arch); ol(arch, 0.012);
  // a low parapet on the straight wall too
  const PB = new Builder(); PB.box(2 * HALF + 2, 0.5, 0.18, concrete, RX, CREST + 0.25, THICK / 2 - 0.09, 0.01); const parapet = PB.done(); root.add(parapet); ol(parapet, 0.012);

  // ===================== THE RESERVOIRS =====================
  const waterM = new THREE.MeshStandardMaterial({ color: "#2f8fc0", roughness: 0.12, metalness: 0.15, transparent: true, opacity: 0.93 });
  const rW = new THREE.Mesh(new THREE.PlaneGeometry(40, 200), waterM); rW.rotation.x = -Math.PI / 2; rW.position.set(RX, 0, -100 - THICK / 2); root.add(rW);
  const sh = new THREE.Shape(); sh.moveTo(-20, 200); for (let i = 0; i <= 40; i++) { const x = -20 + i; sh.lineTo(x, -(Math.abs(x) <= HALF + 0.6 ? arcZ(x) - THICK / 2 : arcZ(Math.sign(x) * (HALF + 0.6)) - THICK / 2)); } sh.lineTo(20, 200); sh.lineTo(-20, 200);
  const kW = new THREE.Mesh(new THREE.ShapeGeometry(sh), waterM); kW.rotation.x = -Math.PI / 2; kW.position.set(KX, 0, 0); root.add(kW);
  const ripples: THREE.Mesh[] = []; const ripM = new THREE.MeshBasicMaterial({ color: "#d8f2ff", transparent: true, opacity: 0.5 });
  for (let i = 0; i < 40; i++) { const r = new THREE.Mesh(new THREE.PlaneGeometry(2 + 3 * hash(i, 61), 0.12), ripM); r.rotation.x = -Math.PI / 2; r.userData = { cx: i % 2 ? KX : RX, x: -10 + 20 * hash(i, 62), z: -8 - 70 * hash(i, 63) }; root.add(r); ripples.push(r); }

  // ===================== ON THE PLATEAU =====================
  const FB = new Builder();
  // the prize sign
  FB.cyl(0.08, 2.6, wood, 30 - 1.1, 1.3, 6, [0, 0, 0], 8); FB.cyl(0.08, 2.6, wood, 30 + 1.1, 1.3, 6, [0, 0, 0], 8);
  // the cement truck (the motto goes on its side)
  FB.at([-12, 0, 6], [0, 0.6435, 0], 1, () => { FB.box(5.6, 0.5, 2.2, mt("#3a3a40", 0.3), 0, 0.85, 0, 0.05); FB.box(1.6, 1.7, 2.1, mt("#e0a82a", 0.2), 2.5, 1.95, 0, 0.12);
    FB.box(0.05, 0.7, 1.7, mt("#9ad0f0", 0.6), 3.32, 2.3, 0, 0.01); for (const x of [-1.9, 0.2, 2.4]) for (const s of [-1, 1]) FB.cyl(0.55, 0.4, mt("#1e1e24"), x, 0.55, s * 1.05, [Math.PI / 2, 0, 0], 16);
    FB.put(new THREE.CylinderGeometry(1.05, 0.7, 3.4, 18), mt("#e8e4da"), [-0.8, 2.25, 0], [0, 0, Math.PI / 2 + 0.25]); });
  // the boss's site hut
  FB.at([KX - 12.6, 0, -4.6], [0, 0.9, 0], 1, () => { FB.box(3.2, 2.6, 2.6, wood, 0, 1.3, 0, 0.03); FB.box(3.6, 0.15, 3.0, mt("#6a4a3a"), 0, 2.7, 0, 0.02); FB.box(0.9, 1.9, 0.06, mt("#5a3a22"), -0.8, 0.95, 1.31, 0.01); });
  // the crate with the stick arch (the kid's demonstration)
  FB.box(0.8, 0.7, 0.6, wood, KX + 10.6, 0.35, 1.6, 0.03);
  const fair = FB.done(); root.add(fair); ol(fair);
  const stick = new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(new THREE.Vector3(-0.32, 0, 0), new THREE.Vector3(0, 0.5, 0), new THREE.Vector3(0.32, 0, 0)), 24, 0.025, 6), mt("#a87a46"));
  stick.position.set(KX + 10.6, 0.72, 1.6); root.add(stick); ol(stick, 0.008);
  const plane = (tex: THREE.Texture, w: number, h: number) => new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.85, side: THREE.DoubleSide }));
  const prize = plane(signTex([["COUNTY DAM CONTEST", "#2a3a6a", 78], ["$10,000", "#b8352a", 150], ["TO THE WALL THAT SURVIVES", "#2a3a6a", 50], ["THE FIRST FLOOD", "#2a3a6a", 50]]), 2.6, 1.3);
  prize.position.set(30, 1.9, 6.05); prize.rotation.y = 0.67; root.add(prize);
  const motto = plane(signTex([["STRAIGHT", "#ffffff", 150], ["IS FASTEST", "#ffffff", 150]], 1024, 460, "#c9302c", "#ffffff"), 2.6, 1.17);
  { const g = new THREE.Group(); g.position.set(-12, 0, 6); g.rotation.y = 0.6435; motto.position.set(-0.9, 2.4, 1.17); g.add(motto); root.add(g); }
  // the held props
  const bino = new THREE.Group(); for (const s of [-1, 1]) { const b = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.08, 0.22, 12), mt("#1e1e24", 0.4)); b.rotation.x = Math.PI / 2; b.position.x = s * 0.08; bino.add(b); } ol(bino, 0.008); root.add(bino);
  const radio = new THREE.Group(); { const b = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.26, 0.07), mt("#2a2a30", 0.3)); const a = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 0.01, 0.3, 6), mt("#111")); a.position.set(0.04, 0.27, 0); radio.add(b, a); ol(radio, 0.008); } root.add(radio);
  const paperT = cv(512, 700, (g) => { g.fillStyle = "#f2ecdc"; g.fillRect(0, 0, 512, 700); g.fillStyle = "#1e1e24"; g.textAlign = "center"; g.font = "bold 46px serif"; g.fillText("THE CANYON TIMES", 256, 60);
    g.fillRect(20, 76, 472, 6); g.font = "bold 74px serif"; g.fillText("POTATO CHIP", 256, 160); g.fillText("DAM?!", 256, 235);
    g.fillStyle = "#f2c25a"; g.strokeStyle = "#1e1e24"; g.lineWidth = 8; g.beginPath(); g.moveTo(90, 470); g.bezierCurveTo(150, 290, 360, 290, 420, 470); g.bezierCurveTo(360, 420, 150, 420, 90, 470); g.fill(); g.stroke();
    g.fillStyle = "#1e1e24"; for (const [x, y] of [[200, 380], [300, 370], [250, 420]]) { g.beginPath(); g.arc(x, y, 8, 0, 7); g.fill(); }
    g.fillStyle = "#555"; for (let i = 0; i < 9; i++) g.fillRect(40 + (i % 3) * 150, 520 + Math.floor(i / 3) * 50, 130, 12); });
  const paper = plane(paperT, 0.5, 0.68); root.add(paper);
  const frame = new THREE.Group(); { const f = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.82, 0.05), mt("#c89a4a", 0.3)); const p = plane(paperT, 0.5, 0.68); p.position.z = 0.03; frame.add(f, p); ol(f, 0.01); } root.add(frame);
  const scissors = new THREE.Group(); for (const s of [-1, 1]) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.6, 0.02), mt("#d8d8e0", 0.8)); b.position.y = 0.3; b.rotation.z = s * 0.25; const r = new THREE.Mesh(new THREE.TorusGeometry(0.09, 0.025, 6, 14), mt("#c9302c")); r.position.set(s * 0.1, -0.08, 0); scissors.add(b, r); } ol(scissors, 0.008); root.add(scissors);
  const ribbon = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.12, 0.02), mt("#d8352a")); ribbon.position.set(-10.6, 1.05, 5.7); ribbon.rotation.y = 0.2; root.add(ribbon);
  const rPosts = new Builder(); for (const s of [-1, 1]) rPosts.cyl(0.04, 1.1, mt("#d8c49a"), -10.6 + s * 1.3, 0.55, 5.7 - s * 0.26, [0, 0, 0], 8); const rp2 = rPosts.done(); root.add(rp2);
  const drips: THREE.Mesh[] = []; for (let i = 0; i < 30; i++) { const d = new THREE.Mesh(new THREE.SphereGeometry(0.03, 6, 4), mt("#bfe6ff")); root.add(d); drips.push(d); }

  root.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).receiveShadow = true; });
  INK.color.set("#2a160e");
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);

  const update = (F: number, cam: THREE.PerspectiveCamera, a: Props) => {
    const t = 3 + F / 30;
    // the straight wall: poured, then it bows, cracks and breaks in the middle
    const hgt = rivalHeight(F), b = bow(F), br = breach(F);
    rivalSegs.forEach((m) => { const x = m.userData.x as number, u = Math.cos(Math.min(1, Math.abs(x - RX) / (HALF + 1)) * Math.PI / 2) ** 2, mid = Math.abs(x - RX) < 2.9;
      m.scale.y = Math.max(0.02, hgt); m.position.z = b * u * (mid ? 1 : 0.6); m.rotation.x = -0.06 * b * u;
      if (mid && br > 0) { m.position.z += 9 * br * br; m.position.y = FLOOR - 1 - 14 * br * br; m.rotation.x = -0.9 * br; } else m.position.y = FLOOR - 1; });
    cracks.forEach((c) => { const u = c.userData as { x: number; y: number; a: number; f: number }; c.visible = F >= u.f && F < 2075; c.position.set(u.x, u.y, THICK / 2 + 0.02 + b * 0.9); c.rotation.set(0, 0, u.a * 0.6); });
    jets.forEach((j, i) => { const c = cracks[i % cracks.length].userData as { x: number; y: number; f: number }, ph = (t * 1.5 + hash(i, 42)) % 1; j.visible = F >= c.f + 6 && F < 2075;
      j.position.set(c.x + 0.4 * (hash(i, 43) - 0.5) * ph, c.y - 4 * ph * ph, THICK / 2 + b + 3 * ph); });
    tongue.visible = br > 0 && F < 2300; if (tongue.visible) { const l = 4 + 60 * br, h = Math.max(1, 14 * (1 - 0.5 * lin(F, 2130, 2280))); tongue.scale.set(1, h, l); tongue.position.set(RX, FLOOR + h / 2, 0.5 + l / 2); }
    spray.forEach((s, i) => { const ph = ((F - 2072) / 30 + hash(i, 52)) % 1.6; s.visible = F >= 2072 && F < 2200; s.position.set(RX - 4 + 8 * hash(i, 53), FLOOR + 4 + 18 * ph - 8 * ph * ph, 2 + 18 * ph * hash(i, 54)); s.scale.setScalar(0.6 + ph); });
    // the reservoirs and the rivers below
    rW.position.y = rivalWater(F); kW.position.y = kidWater(F);
    ripples.forEach((r, i) => { const u = r.userData as { cx: number; x: number; z: number }; r.position.set(u.cx + u.x + 0.5 * Math.sin(t + i), (u.cx === KX ? kidWater(F) : rivalWater(F)) + 0.02, u.z + ((t * 0.8 + i) % 6)); });
    rivers[0].scale.x = 1 + 3 * lin(F, 2075, 2160); rivers[0].position.y = FLOOR + 0.2 + 3 * lin(F, 2075, 2160) * (1 - lin(F, 2200, 2400));
    // the snow melts, the waterfalls start
    caps.forEach((c, i) => { const k = 1 - 0.85 * rp(F, 1640 + 8 * i, 1730 + 8 * i); c.scale.setScalar(Math.max(0.05, k)); });
    falls.forEach((f, i) => { (f.material as THREE.MeshBasicMaterial).opacity = 0.7 * rp(F, 1660 + 10 * i, 1700 + 10 * i); });
    // held props
    bino.visible = !!a.bino; if (a.bino) { bino.position.set(...a.bino); bino.rotation.set(0, Math.PI / 2, 0); }
    radio.visible = !!a.radio; if (a.radio) { radio.position.set(...a.radio); radio.rotation.set(0, Math.PI / 2 + 0.3, 0.15); }
    paper.visible = !!a.paper; if (a.paper) { paper.position.set(...a.paper.p); paper.rotation.set(-0.15, a.paper.ry, 0.04 * Math.sin(t * 2)); }
    frame.visible = !!a.frame; if (a.frame) { frame.position.set(...a.frame.p); frame.rotation.set(0, a.frame.ry, 0.03 * Math.sin(t)); }
    scissors.visible = !!a.scissors; if (a.scissors) { scissors.position.set(...a.scissors); scissors.rotation.set(0.2, 0.4, -0.3); }
    drips.forEach((d, i) => { const ph = (t * 1.2 + hash(i, 71)) % 1; d.visible = F >= 2141 && F < 2287; d.position.set(-10.6 + 0.5 * (hash(i, 72) - 0.5), 1.9 - 1.9 * ph, 6.6 + 0.4 * (hash(i, 73) - 0.5)); });
    void cam; void rivalGroup;
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 18, 8); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#5a3a6e", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D) => applySiteLight(group, { color: "#fff0d8", ambient: "#c4b0d8" }),
  };
};
