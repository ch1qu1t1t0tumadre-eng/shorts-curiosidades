// Tanque · THE WORLD (m): the frontier town (shared pueblo builder), the kid's tower tank on tall wooden legs (west end), the rival's
// barrel on the ground under a crane (east end), taps with real ballistic water jets, houses up the hill, the fire bell, the saloon fire.
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { mountLight, palette, paintedSky, fog } from "../../kit/light";
import { INK } from "../../kit/ink";
import { applySiteLight } from "../../kit/character/paint";
import { mt, cv, hash, ol, member, paperTex, bigSignTex, buildTown, SZ } from "../pueblo/town";
import { TX, TOP, BX, TAP, SPOUT_Y, BTAP, HILL_X, HTAP, SALOON, BELL, D_SCALE, night, fire, tankDrop, kidJet, tumbleX, lin, rp } from "./layout";

type V = [number, number, number];
export type Jet = { o: V; d: V; v: number; every?: number; n?: number; floor?: number; r?: number };
export type Props = { wrench?: { p: V; ry: number; rz?: number } | null; sign?: { p: V; ry: number } | null; paper?: { p: V; ry: number } | null;
  bucket?: { p: V; fill: number } | null; hat?: { p: V; r: V } | null; hoseTo?: V | null; nozzleRy?: number; valve?: number; jets?: Jet[]; spray?: V[]; bell?: number; jetFloor?: number };

const G = -9.8;
class Drops {
  mesh: THREE.InstancedMesh; private m = new THREE.Matrix4(); private q = new THREE.Quaternion(); private up = new THREE.Vector3(0, 1, 0); private v = new THREE.Vector3();
  constructor(root: THREE.Object3D, mat: THREE.Material, private N = 260) { this.mesh = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), mat, N); this.mesh.frustumCulled = false; root.add(this.mesh); }
  set(jets: Jet[], time: number) {
    let k = 0;
    for (const j of jets) { const every = j.every ?? 0.0045, n = j.n ?? Math.min(150, this.N), floor = j.floor ?? 0.02, r = j.r ?? 0.03;
      for (let i = 0; i < n && k < this.N; i++) { const a = (time % every) + i * every, vx = j.d[0] * j.v, vy = j.d[1] * j.v + G * a, vz = j.d[2] * j.v;
        const y = j.o[1] + j.d[1] * j.v * a + 0.5 * G * a * a; if (y < floor) break;
        const p: V = [j.o[0] + vx * a, y, j.o[2] + vz * a];
        this.v.set(vx, vy, vz); const sp = this.v.length(); this.q.setFromUnitVectors(this.up, sp > 0.01 ? this.v.normalize() : this.up);
        const st = Math.min(3.2, 1 + sp * 0.35) * (every > 0.05 ? 1.1 : 1);
        this.m.compose(new THREE.Vector3(...p), this.q, new THREE.Vector3(r, r * st, r)); this.mesh.setMatrixAt(k++, this.m); } }
    this.mesh.count = k; this.mesh.instanceMatrix.needsUpdate = true; this.mesh.visible = k > 0;
  }
}

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.05;
  const P = palette("#fff0dc", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.5, 0.55, 0.62], strength: 3.3, fill: 1.35, warm: "#ffe0b8", soft: 1.4, skyCol: "#c4d8f4", groundCol: "#c8b090", map: 4096 });
  P.skyTop.set("#3a86e4"); P.horizon.set("#ece0cc");
  paintedSky(scene, P, L.sunDir, { halo: 0.9 }); fog(scene, P, 80, 520);
  const root = new THREE.Group(); scene.add(root);
  const wood = mt("#9a6c40"), woodD = mt("#6a4a2a"), iron = mt("#3a3a42", 0.4), brass = mt("#d8a83a", 0.6);
  const names = ["GENERAL STORE", "BAKERY", "BANK", "BARBER", "DAILY NEWS", "SALOON", "HOTEL", "TAILOR", "HARDWARE", "POST OFFICE", "SHERIFF", "GUNSMITH"];
  const { lampHeads, fronts } = buildTown(root, { names });
  const sal = fronts.find((f) => f.x === SALOON && f.side === 1)!;

  // ===================== the kid's tower =====================
  const T = new Builder(), tw = mt("#8a5e36");
  const foot = (sx: number, sz: number) => new THREE.Vector3(TX + 5 * sx, 0, 5 * sz), head = (sx: number, sz: number) => new THREE.Vector3(TX + 3 * sx, TOP, 3 * sz);
  const at = (sx: number, sz: number, y: number) => foot(sx, sz).lerp(head(sx, sz), y / TOP);
  const corners: [number, number][] = [[1, 1], [1, -1], [-1, -1], [-1, 1]];
  for (const [sx, sz] of corners) member(T, foot(sx, sz), head(sx, sz).add(new THREE.Vector3(0, 0.2, 0)), 0.5, tw);
  for (let c = 0; c < 4; c++) { const [ax, az] = corners[c], [bx, bz] = corners[(c + 1) % 4];
    for (let y = 7.5; y <= TOP; y += 7.5) member(T, at(ax, az, y), at(bx, bz, y), 0.2, tw);
    for (let y = 0; y < TOP; y += 7.5) { member(T, at(ax, az, y + 0.3), at(bx, bz, y + 7.2), 0.12, woodD); member(T, at(bx, bz, y + 0.3), at(ax, az, y + 7.2), 0.12, woodD); } }
  T.put(new THREE.CylinderGeometry(4.8, 4.8, 0.15, 40), wood, [TX, TOP, 0]);
  T.put(new THREE.TorusGeometry(4.72, 0.04, 6, 64), iron, [TX, TOP + 0.9, 0], [Math.PI / 2, 0, 0]);
  for (let a = 0; a < 24; a++) { const ang = (a / 24) * Math.PI * 2; if (Math.abs(Math.cos(ang) - 1) < 0.02) continue; T.cyl(0.03, 0.9, iron, TX + 4.72 * Math.cos(ang), TOP + 0.45, 4.72 * Math.sin(ang), [0, 0, 0], 6); }
  T.put(new THREE.CylinderGeometry(4, 4, 6, 40), mt("#b07a44"), [TX, TOP + 3.08, 0]);
  for (const y of [0.6, 2.2, 3.9, 5.5]) T.put(new THREE.TorusGeometry(4.03, 0.07, 6, 64), iron, [TX, TOP + y, 0], [Math.PI / 2, 0, 0]);
  T.put(new THREE.ConeGeometry(4.4, 2.2, 40), mt("#7a3a3a"), [TX, TOP + 7.2, 0]);
  T.cyl(0.32, TOP, iron, TX, TOP / 2, 0, [0, 0, 0], 12);   // the downpipe
  // ladder (+x face)
  for (const z of [-0.3, 0.3]) T.box(0.08, TOP + 1.1, 0.08, iron, TX + 4.95, (TOP + 1.1) / 2, z, 0);
  for (let y = 0.35; y < TOP + 1; y += 0.4) T.cyl(0.025, 0.6, iron, TX + 4.95, y, 0, [Math.PI / 2, 0, 0], 6);
  // the kid's tap and trough
  T.box(0.2, 0.75, 0.2, iron, TAP[0], 0.375, TAP[1], 0.02); T.cyl(0.04, 0.28, iron, TAP[0], SPOUT_Y, TAP[1] + 0.14, [Math.PI / 2, 0, 0], 8);
  T.box(0.7, 0.26, 1.3, mt("#8a8a84"), TAP[0], 0.13, TAP[1] + 0.95, 0.03);
  const tower = T.done(); root.add(tower); ol(tower, 0.01);
  const trough1 = new THREE.Mesh(new THREE.PlaneGeometry(0.56, 1.16), mt("#5aa8d8", 0.6)); trough1.rotation.x = -Math.PI / 2; trough1.position.set(TAP[0], 0.24, TAP[1] + 0.95); root.add(trough1);

  // ===================== the rival's ground tank (on a crane until it is set down) =====================
  const B = new Builder();
  B.box(7.4, 0.3, 7.4, woodD, BX, 0.15, 0, 0.02);
  for (const s of [-1, 1]) { member(B, new THREE.Vector3(BX - 3.6, 0, s * 4.6), new THREE.Vector3(BX, 8.6, s * 4.6), 0.28, tw); member(B, new THREE.Vector3(BX + 3.6, 0, s * 4.6), new THREE.Vector3(BX, 8.6, s * 4.6), 0.28, tw); }
  member(B, new THREE.Vector3(BX, 8.6, -4.7), new THREE.Vector3(BX, 8.6, 4.7), 0.3, tw);
  B.box(0.8, 0.26, 2.0, mt("#8a8a84"), BX - 3.95, 0.13, 0.7, 0.03);
  const crane = B.done(); root.add(crane); ol(crane, 0.01);
  const trough2 = new THREE.Mesh(new THREE.PlaneGeometry(0.66, 1.86), mt("#5aa8d8", 0.6)); trough2.rotation.x = -Math.PI / 2; trough2.position.set(BX - 3.95, 0.24, 0.7); root.add(trough2);
  const tank = new THREE.Group(); root.add(tank);
  { const K = new Builder(); K.put(new THREE.CylinderGeometry(3.2, 3.2, 4, 40), mt("#b07a44"), [BX, 2.3, 0]); for (const y of [0.7, 2.3, 3.9]) K.put(new THREE.TorusGeometry(3.23, 0.07, 6, 64), iron, [BX, y, 0], [Math.PI / 2, 0, 0]);
    K.put(new THREE.CylinderGeometry(3.25, 3.25, 0.12, 40), mt("#8a5e36"), [BX, 4.32, 0]);
    K.cyl(0.05, 0.3, iron, BTAP[0] + 0.15, BTAP[1], 0, [0, 0, Math.PI / 2], 8); const k = K.done(); tank.add(k); ol(k, 0.01); }
  const rope = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 1, 6), mt("#c8b080")); root.add(rope);
  const valve = new THREE.Group(); valve.position.set(BTAP[0] + 0.05, BTAP[1] + 0.28, 0); tank.add(valve);
  { const w = new THREE.Mesh(new THREE.TorusGeometry(0.13, 0.025, 6, 16), mt("#c9302c", 0.3)); w.rotation.y = Math.PI / 2; valve.add(w); for (let i = 0; i < 2; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.26, 0.02), mt("#c9302c")); s.rotation.x = i * Math.PI / 2; valve.add(s); } }

  // ===================== houses up the hill =====================
  const Hh = new Builder(), hcols = ["#e8d8b8", "#c8d8e0", "#e0c0a8", "#d0e0c0", "#e8c8c8", "#d8d0e8"];
  for (let k = 1; k <= 6; k++) { const x = HILL_X + 9 * k, top = 1.6 * k; Hh.box(9.02, top, 40, mt(k % 2 ? "#c8a878" : "#c0a070"), x, top / 2, 0, 0);
    for (const s of [-1, 1]) { const hz = s * 8.2; Hh.box(6, 3.4, 4, mt(hcols[(k + (s > 0 ? 2 : 0)) % 6]), x, top + 1.7, hz, 0.03); Hh.put(new THREE.ConeGeometry(4.4, 2.0, 4), mt("#7a4a3a"), [x, top + 4.4, hz], [0, Math.PI / 4, 0], [1, 1, 0.75]);
      Hh.box(0.9, 1.8, 0.08, woodD, x, top + 0.9, hz - s * 2.02, 0); for (const dx of [-1.8, 1.8]) Hh.box(1.0, 1.0, 0.08, mt("#3a4a5a", 0.4), x + dx, top + 2.0, hz - s * 2.02, 0); } }
  Hh.box(0.16, HTAP[1] - 4.8 + 0.12, 0.16, iron, HTAP[0], (HTAP[1] + 4.8) / 2, HTAP[2] - 0.12, 0); Hh.cyl(0.03, 0.2, iron, HTAP[0], HTAP[1], HTAP[2] - 0.02, [Math.PI / 2, 0, 0], 8);
  const hill = Hh.done(); root.add(hill); ol(hill, 0.01);

  // ===================== the fire bell =====================
  const Bl = new Builder(); for (const dx of [-0.7, 0.7]) Bl.box(0.14, 3.2, 0.14, wood, BELL[0] + dx, 1.6, BELL[1], 0); Bl.box(1.7, 0.16, 0.16, wood, BELL[0], 3.2, BELL[1], 0);
  const bellFrame = Bl.done(); root.add(bellFrame); ol(bellFrame, 0.008);
  const bell = new THREE.Group(); bell.position.set(BELL[0], 3.1, BELL[1]); root.add(bell);
  { const b = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.34, 0.5, 20, 1, true), new THREE.MeshStandardMaterial({ color: "#d8a83a", metalness: 0.6, roughness: 0.35, side: THREE.DoubleSide })); b.position.y = -0.3; bell.add(b);
    const cl = new THREE.Mesh(new THREE.SphereGeometry(0.06, 8, 6), iron); cl.position.y = -0.55; bell.add(cl); const r = new THREE.Mesh(new THREE.CylinderGeometry(0.015, 0.015, 2.3, 4), mt("#c8b080")); r.position.set(0.3, -1.4, 0); bell.add(r); ol(bell, 0.006); }

  // ===================== the saloon fire =====================
  const flames = new THREE.Group(); root.add(flames);
  const flM = [new THREE.MeshBasicMaterial({ color: "#ff6a1a", transparent: true, opacity: 0.9, depthWrite: false }), new THREE.MeshBasicMaterial({ color: "#ffd040", transparent: true, opacity: 0.95, depthWrite: false })];
  const flameList: { m: THREE.Mesh; s: number; base: V }[] = [];
  for (let i = 0; i < 22; i++) { const big = i < 12, x = SALOON - 4.4 + 8.8 * hash(i, 71), y = big ? sal.h + 1.9 + 0.6 * hash(i, 72) : 1.2 + 1.2 * hash(i, 73), z = big ? SZ + 0.4 + 4 * hash(i, 74) : SZ - 0.12;
    const m = new THREE.Mesh(new THREE.ConeGeometry(big ? 1.3 : 0.45, big ? 4.6 : 1.4, 7), flM[i % 2]); m.position.set(x, y, z); flames.add(m); flameList.push({ m, s: 0.7 + 0.6 * hash(i, 75), base: [x, y, z] }); }
  const glowM = new THREE.MeshBasicMaterial({ color: "#ffb040" }); for (const dx of [-2.6, 2.6]) { const g = new THREE.Mesh(new THREE.PlaneGeometry(1.9, 2.1), glowM); g.position.set(SALOON + dx, 1.8, SZ - 0.13); g.rotation.y = Math.PI; flames.add(g); }
  const smoke: THREE.Mesh[] = []; const smM = new THREE.MeshStandardMaterial({ color: "#3a3438", transparent: true, opacity: 0.6, depthWrite: false, roughness: 1 });
  for (let i = 0; i < 14; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(1, 10, 8), smM); flames.add(s); smoke.push(s); }
  const fireLight = new THREE.PointLight("#ff8a30", 0, 40, 1.2); fireLight.position.set(SALOON, sal.h + 2, SZ - 3); root.add(fireLight);
  const beam = new THREE.Mesh(new THREE.BoxGeometry(9.6, 0.4, 0.4), mt("#3a2618")); root.add(beam);

  // ===================== props =====================
  const wrench = new THREE.Group(); { const h = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.32, 0.02), iron); const jaw = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.018, 6, 10, Math.PI * 1.4), iron); jaw.position.y = 0.19; wrench.add(h, jaw); ol(wrench, 0.005); } root.add(wrench);
  const sign = new THREE.Group(); { const b = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.73), new THREE.MeshStandardMaterial({ map: bigSignTex("WATER CONTRACT", "THE WHOLE COUNTY"), side: THREE.DoubleSide })); b.position.y = 0.9; const st = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.2, 6), wood); st.position.y = 0.2; sign.add(b, st); ol(sign, 0.008); } root.add(sign);
  const paper = new THREE.Mesh(new THREE.PlaneGeometry(0.38, 0.52), new THREE.MeshStandardMaterial({ map: paperTex("THE DAILY NEWS", "THE WHALE'S", "BIRDHOUSE"), side: THREE.DoubleSide, roughness: 0.9 })); root.add(paper);
  const bucket = new THREE.Group(); const bWater = new THREE.Mesh(new THREE.CylinderGeometry(0.135, 0.105, 1, 16), mt("#5aa8d8", 0.6));
  { const b = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.12, 0.28, 16, 1, true), new THREE.MeshStandardMaterial({ color: "#8a8e92", metalness: 0.4, roughness: 0.5, side: THREE.DoubleSide })); const bt = new THREE.Mesh(new THREE.CircleGeometry(0.12, 16), iron); bt.rotation.x = -Math.PI / 2; bt.position.y = -0.139;
    const h = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.008, 4, 16, Math.PI), iron); h.position.y = 0.14; bucket.add(b, bt, h, bWater); ol(b, 0.005); } root.add(bucket);
  const hat = new THREE.Group(); { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.13, 0.12, 14), mt("#d8b870")); c.position.y = 0.06; const br = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.24, 0.015, 18), mt("#d8b870")); const bd = new THREE.Mesh(new THREE.CylinderGeometry(0.132, 0.132, 0.03, 14), mt("#3a2a20")); bd.position.y = 0.02; hat.add(c, br, bd); ol(hat, 0.005); } root.add(hat);
  const hoseM = mt("#5a4a3a"); let hose: THREE.Mesh | null = null;
  const nozzle = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.045, 0.28, 10), brass); root.add(nozzle);
  const tumble = new THREE.Mesh(new THREE.IcosahedronGeometry(0.45, 1), new THREE.MeshStandardMaterial({ color: "#8a6a3a", wireframe: true })); root.add(tumble);
  const waterM = new THREE.MeshStandardMaterial({ color: "#8ccaf2", roughness: 0.15, metalness: 0.05, emissive: "#2a6a9a", emissiveIntensity: 0.25, transparent: true, opacity: 0.9 });
  const drops = new Drops(root, waterM, 420);

  root.traverse((o) => { if ((o as THREE.Mesh).isMesh && o !== drops.mesh) (o as THREE.Mesh).receiveShadow = true; });
  INK.color.set("#2a160e");
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);

  const update = (F: number, cam: THREE.PerspectiveCamera, a: Props) => {
    const t = 3 + F / 30, nt = night(F), fi = fire(F);
    // the ground tank comes down off the crane
    const dy = 2.6 * tankDrop(F); tank.position.y = dy; crane.visible = F < 1032; rope.visible = crane.visible;
    const top = 4.38 + dy, len = 8.6 - top; rope.scale.y = len; rope.position.set(BX, top + len / 2, 0);
    valve.rotation.x = a.valve ?? 0;
    // jets
    const J: Jet[] = [...(a.jets ?? [])];
    const kv = kidJet(F); if (kv > 0 && F < 1500) { const up = F >= 1307 ? 0.75 : 0.04, n = Math.hypot(up, 1); J.push({ o: [TAP[0], SPOUT_Y, TAP[1] + 0.3], d: [0, up / n, 1 / n], v: kv, r: 0.034 + 0.004 * kv, floor: a.jetFloor ?? 0.22 }); }
    if (F >= 812 && F < 891) J.push({ o: [BTAP[0] - 0.02, BTAP[1], 0], d: [-1, 0, 0], v: 1.0, r: 0.03, floor: 0.22 });
    if (F >= 1500 && F < 1590) J.push({ o: [BTAP[0] - 0.02, BTAP[1] - 0.02, 0], d: [-1, 0, 0], v: 0.15, r: 0.026, every: 0.34, n: 4, floor: 0.22 });
    if (F >= 1590 && F < 1650) J.push({ o: [HTAP[0], HTAP[1] - 0.01, HTAP[2] + 0.1], d: [0, 0, 1], v: 0.12, r: 0.012, every: 0.006, floor: 4.82 });
    if (F >= 1650 && F < 1706) J.push({ o: [HTAP[0], HTAP[1] - 0.02, HTAP[2] + 0.1], d: [0, 0, 1], v: 0.0, r: 0.02, every: 0.9, n: 2, floor: 4.82 });
    for (const c of a.spray ?? []) for (let i = 0; i < 6; i++) { const ang = (i / 6) * Math.PI * 2 + hash(i, 81) + 0.3 * Math.floor(t * 3), up = 0.85; J.push({ o: c, d: [0.5 * Math.cos(ang), up, 0.5 * Math.sin(ang)], v: 1.6 + 0.6 * hash(i, 82), r: 0.025, every: 0.05 + 0.02 * hash(i, 83), n: 8, floor: c[1] - 0.05 }); }
    drops.set(J, t);
    // night, fire
    lampHeads.forEach((h) => { (h.material as THREE.MeshStandardMaterial).emissiveIntensity = 0.2 + 2.4 * nt; });
    flames.visible = fi > 0; fireLight.intensity = 90 * fi * (0.85 + 0.15 * Math.sin(t * 17));
    const surge = 1 + 0.5 * rp(F, 2030, 2050);
    flameList.forEach((f, i) => { const k = fi * f.s * surge * (0.8 + 0.25 * Math.sin(t * (9 + i) + i)); f.m.scale.set(k, k * (1 + 0.2 * Math.sin(t * 13 + i * 2)), k); f.m.position.set(f.base[0] + 0.1 * Math.sin(t * 7 + i), f.base[1] + 0.5 * k, f.base[2]); });
    glowM.color.setHSL(0.08, 1, 0.5 + 0.1 * Math.sin(t * 11));
    smoke.forEach((s, i) => { const ph = (t * 0.25 + i / smoke.length) % 1; s.position.set(SALOON - 3 + 6 * hash(i, 91) + 2 * ph, sal.h + 2 + 12 * ph, SZ + 3 + 2 * hash(i, 92)); s.scale.setScalar(0.8 + 2.4 * ph); });
    smM.opacity = 0.55 * fi;
    beam.visible = fi > 0; { const k = rp(F, 2036, 2052); beam.position.set(SALOON, sal.h + 1.65 - 3.5 * k * k, SZ - 0.3 - 1.2 * k); beam.rotation.set(0.9 * k, 0, 0.35 * k); }
    // bell
    bell.rotation.z = a.bell ?? 0;
    // props
    wrench.visible = !!a.wrench; if (a.wrench) { wrench.position.set(...a.wrench.p); wrench.rotation.set(0, a.wrench.ry, a.wrench.rz ?? 0); }
    sign.visible = !!a.sign; if (a.sign) { sign.position.set(...a.sign.p); sign.rotation.set(0, a.sign.ry, 0.05 * Math.sin(t * 2.4)); }
    paper.visible = !!a.paper; if (a.paper) { paper.position.set(...a.paper.p); paper.rotation.set(-0.12, a.paper.ry, 0.03 * Math.sin(t * 2)); }
    bucket.visible = !!a.bucket; if (a.bucket) { bucket.position.set(...a.bucket.p); const f = Math.max(0.01, a.bucket.fill); bWater.scale.y = 0.26 * f; bWater.position.y = -0.135 + 0.13 * f; bWater.visible = a.bucket.fill > 0.02; }
    hat.visible = !!a.hat; if (a.hat) { hat.position.set(...a.hat.p); hat.rotation.set(...a.hat.r); }
    if (hose) { root.remove(hose); hose.geometry.dispose(); hose = null; }
    nozzle.visible = !!a.hoseTo;
    if (a.hoseTo) { const s = new THREE.Vector3(BTAP[0] - 0.05, BTAP[1], 0), e = new THREE.Vector3(...a.hoseTo), m1 = s.clone().lerp(e, 0.3), m2 = s.clone().lerp(e, 0.7); m1.y = 0.06; m2.y = 0.06;
      hose = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([s, new THREE.Vector3(s.x - 0.3, 0.1, s.z), m1, m2, new THREE.Vector3(e.x, 0.1, e.z).lerp(e, 0.3), e]), 80, 0.045, 6), hoseM); root.add(hose);
      nozzle.position.copy(e); nozzle.rotation.set(Math.PI / 2 - 0.3, a.nozzleRy ?? 0, 0, "YXZ"); }
    tumble.visible = F >= 891 && F < 961; { const x = tumbleX(F); tumble.position.set(x, 0.45 + 0.15 * Math.abs(Math.sin(t * 5)), 2.2 + 0.3 * Math.sin(t)); tumble.rotation.set(0, 0, -x / 0.45); }
    void cam; void lin; void cv;
  };
  return { root, L, chars, update,
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 22, 8); scene.userData.camera = cam; },
    character: { key: L.sunDir.clone(), shadow: "#4a4a7e", strength: 0.5, length: 1.3 },
    siteLight: (group: THREE.Object3D, inside: boolean) => applySiteLight(group, inside ? { color: "#ffe2bc", ambient: "#a8a4d6" } : { color: "#fff0d8", ambient: "#b4c2e6" }),
  };
};
