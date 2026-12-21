// Atasco · THE WORLD (m): a two-lane country highway through farmland (photo sky, swaying grass, leafy trees, fences, power poles),
// the jam (two lanes of cars, brake lights), Earl's pickup, the truck and the van, a squirrel, the news helicopter, the sheriff,
// the lemonade stand and the line-painting cart.
import * as THREE from "three";
import { mountLight, palette } from "../../kit/light";
import { applySiteLight } from "../../kit/character/paint";
import { nature, road, pm, canvasTex, hash, type TreeSpec } from "../real/nature";
import { buildCar, helicopter, squirrel, type Car, type Kind } from "../real/vehicles";
import { LANE, LANE2, NQ, qX, LEMON, SQX, D_SCALE, earlX, earlBrake, truckX, vanX, heliX, sherX, cartX, demoX, lastX, rp, bump, lin } from "./layout";

export const QKIND = (i: number, lane: number): Kind => { const h = hash(i, 90 + lane); return h < 0.62 ? "sedan" : h < 0.84 ? "pickup" : "van"; };
const COLS = ["#b8222a", "#1f4f9f", "#e8e8e8", "#2a2a2e", "#8a9aa8", "#2f6a44", "#d8b040", "#5a6e8a", "#f0f0f0", "#7a1a2a"];
export const QCOL = (i: number, lane: number) => COLS[Math.floor(hash(i, 95 + lane) * COLS.length)];

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer) => {
  gl.toneMapping = THREE.ACESFilmicToneMapping; gl.toneMappingExposure = 1.0;
  const P = palette("#fff4e0", "#5a78b8", "#ffb070");
  const L = mountLight(scene, gl, P, { sun: [0.45, 0.62, -0.64], strength: 3.4, fill: 0.5, warm: "#fff0d8", soft: 1.2, skyCol: "#bcd4f0", groundCol: "#8a9a60", map: 4096 });
  scene.fog = new THREE.Fog("#c8d8ea", 140, 900);
  const root = new THREE.Group(); scene.add(root);
  const trees: TreeSpec[] = [];
  for (let i = 0; i < 34; i++) { const s = i % 2 ? 1 : -1, x = -420 + i * 26 + 10 * hash(i, 1); trees.push({ x, z: s * (19 + 26 * hash(i, 2)), h: 7 + 5 * hash(i, 3), seed: i + 1 }); }
  trees.push({ x: LEMON[0] - 4, z: LEMON[1] + 5, h: 10, seed: 77, spread: 1.2 }, { x: SQX + 6, z: -13, h: 9, seed: 78 }, { x: 60, z: -14, h: 11, seed: 79, spread: 1.1 }, { x: 140, z: 13, h: 9, seed: 80 });
  const N = nature(root, { grass: [{ x0: -330, x1: 460, z0: -15, z1: -4.6, n: 130000 }, { x0: -330, x1: 460, z0: 8.4, z1: 16, n: 100000 }], trees, fields: true, poles: { z: -11, x0: -400, x1: 450 }, fences: [-16.5, 17.5] });
  const R = road(root, -3.6, 7.2);
  R.line(-0.15, 0.12, "#e8c020"); R.line(0.15, 0.12, "#e8c020"); R.line(-3.45, 0.14, "#f4f4f0");
  const edge = R.line(3.6, 0.14, "#f4f4f0"), dash = R.line(3.6, 0.14, "#f4f4f0", true), outer = R.line(7.05, 0.14, "#f4f4f0");
  dash.visible = false;

  // ---------- vehicles ----------
  const cars = new Map<string, Car>(); const mk = (id: string, kind: Kind, col: string) => { const c = buildCar(kind, col); root.add(c.g); cars.set(id, c); return c; };
  const q1: Car[] = [], q2: Car[] = [];
  for (let i = 0; i < NQ; i++) { const a = mk("q1_" + i, QKIND(i, 1), QCOL(i, 1)); a.g.position.set(qX(i), 0, LANE); q1.push(a); const b = mk("q2_" + i, QKIND(i, 2), QCOL(i, 2)); b.g.position.set(qX(i) - 3, 0, LANE2); q2.push(b); }
  const earl = mk("earl", "pickup", "#a8261e"), truck = mk("truck", "truck", "#2a5a9a"), van = mk("van", "van", "#e8e4d8"), sher = mk("sher", "sheriff", "#fff");
  const dA = mk("dA", "sedan", "#1f4f9f"), dB = mk("dB", "sedan", "#c8ccd2"), dC = mk("dC", "sedan", "#2f6a44");
  const H = helicopter(); root.add(H.g); const sq = squirrel(); sq.scale.setScalar(1.7); root.add(sq);

  // ---------- the lemonade stand ----------
  const stand = new THREE.Group(); stand.position.set(LEMON[0], 0, LEMON[1]); root.add(stand);
  const wood = pm("#c8a070", 0.8), sTex = (t: string, bg: string, fg: string) => canvasTex(512, 160, (g) => { g.fillStyle = bg; g.fillRect(0, 0, 512, 160); g.strokeStyle = fg; g.lineWidth = 10; g.strokeRect(6, 6, 500, 148); g.fillStyle = fg; g.font = "900 76px Arial Black, Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(t, 256, 84); });
  { const b = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.9, 0.7), wood); b.position.y = 0.45; b.castShadow = true; b.receiveShadow = true; stand.add(b);
    for (const dx of [-0.75, 0.75]) { const p = new THREE.Mesh(new THREE.BoxGeometry(0.06, 1.9, 0.06), wood); p.position.set(dx, 0.95, 0.25); stand.add(p); }
    const roof = new THREE.Mesh(new THREE.BoxGeometry(1.8, 0.06, 1.0), new THREE.MeshStandardMaterial({ map: canvasTex(256, 64, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#f4e040" : "#ffffff"; g.fillRect(i * 32, 0, 32, 64); } }) })); roof.position.set(0, 1.9, 0.1); roof.castShadow = true; stand.add(roof);
    const pit = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.1, 0.26, 14), new THREE.MeshStandardMaterial({ color: "#f8e860", transparent: true, opacity: 0.85, roughness: 0.1 })); pit.position.set(-0.45, 1.03, -0.1); stand.add(pit);
    for (let i = 0; i < 4; i++) { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.03, 0.09, 10), pm("#f4f4f4", 0.6)); c.position.set(0.1 + 0.12 * i, 0.95, -0.15); stand.add(c); } }
  const signA = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 0.47), new THREE.MeshStandardMaterial({ map: sTex("LEMONADE 25¢", "#fff8d0", "#c8302a") })); signA.position.set(0, 0.55, -0.36); signA.rotation.y = Math.PI; stand.add(signA);
  const signB = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 0.47), new THREE.MeshStandardMaterial({ map: sTex("SOLD OUT", "#c8302a", "#ffffff") })); signB.position.set(0, 0.55, -0.362); signB.rotation.y = Math.PI; stand.add(signB);

  // ---------- the paint cart ----------
  const cart = new THREE.Group(); root.add(cart);
  { const b = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.45, 0.6), pm("#f0a020", 0.4, 0.2)); b.position.y = 0.45; b.castShadow = true; cart.add(b); const h = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 1.0, 6), pm("#333")); h.position.set(-0.75, 0.75, 0); h.rotation.z = 0.9; cart.add(h);
    for (const [x, z] of [[0.3, 0.3], [0.3, -0.3], [-0.3, 0.3], [-0.3, -0.3]]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.13, 0.06, 12), pm("#151515")); w.rotation.x = Math.PI / 2; w.position.set(x, 0.13, z); cart.add(w); } }
  const fresh = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.18), pm("#ffffff", 0.3, 0, "#ffffff", 0.3)); fresh.rotation.x = -Math.PI / 2; fresh.position.y = 0.032; root.add(fresh);

  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); root.add(chars);

  const place = (c: Car, x: number, z: number, brake: number, vis = true) => { c.g.visible = vis; if (!vis) return; c.g.position.set(x, 0, z); c.setBrake(brake); c.spin(x); };
  const update = (F: number, cam: THREE.PerspectiveCamera) => {
    const t = F / 30; N.update(t);
    const act1 = F < 78 || (F >= 225 && F < 585) || F >= 1592, jam = (F >= 78 && F < 225) || (F >= 585 && F < 1245) || (F >= 1412 && F < 1592), jam2 = (F >= 1071 && F < 1245) || (F >= 1412 && F < 1592);
    const wave = F >= 1412 && F < 1592;
    q1.forEach((c, i) => { const k = wave ? rp(F, 1416 + i * 2.2, 1422 + i * 2.2) * 0.9 : 0.6 + 0.3 * bump(F, 150 + 7 * i, 190 + 7 * i);
      if (i === NQ - 1 && F >= 1412) place(c, lastX(F), LANE, F >= 1510 ? rp(F, 1555, 1575) : k, jam); else place(c, qX(i), LANE, k, jam); });
    q2.forEach((c, i) => place(c, qX(i) - 3, LANE2, wave ? rp(F, 1420 + i * 2.2, 1426 + i * 2.2) * 0.9 : 0.6, jam2));
    place(earl, earlX(F), LANE, earlBrake(F), act1); place(truck, truckX(F), LANE, rp(F, 476, 486) * (1 - rp(F, 505, 520)), act1 && F >= 225 && F < 585);
    place(van, vanX(F), LANE, rp(F, 528, 536), act1 && F >= 225 && F < 585);
    place(sher, sherX(F), LANE2, F >= 870 ? 0.7 : 0, F >= 806 && F < 1170);
    const dx = demoX(F), demo = F >= 1245 && F < 1412;
    place(dA, dx, LANE, bump(F, 1258, 1300) * 0.6, demo); place(dB, dx - 12 + 2 * rp(F, 1300, 1345), LANE, rp(F, 1336, 1342) * (1 - rp(F, 1380, 1395)), demo);
    place(dC, dx - 24 + 3.5 * rp(F, 1340, 1392), LANE, rp(F, 1374, 1380), demo);
    // the jam / demo cars brake: the body dips more for harder braking (already in setBrake)
    H.g.visible = F >= 674 && F < 806; if (H.g.visible) { H.g.position.set(heliX(F), 22 + 0.4 * Math.sin(t * 2), -12); H.g.rotation.set(0.05 * Math.sin(t), 0, -0.12); H.spin(t); }
    sq.visible = F >= 322 && F < 454; if (sq.visible) { const k = lin(F, 334, 392), z = 9 - 12 * k; sq.position.set(SQX + 0.3 * Math.sin(k * 9), 0.03 + 0.05 * Math.abs(Math.sin(F * 1.4)) * (k > 0 && k < 1 ? 1 : 0), z); sq.rotation.y = k < 1 ? Math.PI / 2 : 0.4; }
    stand.visible = F >= 806 && F < 1170; signB.visible = F >= 962; signA.visible = !signB.visible;
    cart.visible = F >= 998 && F < 1071; const cx = cartX(F); cart.position.set(cx, 0, 7.05);
    fresh.visible = F >= 998; const x0 = -800, x1 = F < 1071 ? cx - 0.4 : 800; fresh.scale.x = Math.max(0.01, x1 - x0); fresh.position.set((x0 + x1) / 2, 0.036, 7.0);
    outer.visible = false; edge.visible = F < 1071; dash.visible = F >= 1071;
    void cam;
  };
  return { root, L, chars, update, load: (sc: THREE.Scene, g2: THREE.WebGLRenderer) => N.load(sc, g2, L.sunDir),
    fit: (cam: THREE.PerspectiveCamera) => { L.fit(cam, 30, 10); },
    character: { key: L.sunDir.clone(), shadow: "#3a4a6e", strength: 0.45, length: 1.2 },
    siteLight: (group: THREE.Object3D) => applySiteLight(group, { color: "#fff4e4", ambient: "#b0c4e8" }),
  };
};
