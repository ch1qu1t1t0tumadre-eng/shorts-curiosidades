// Real · vehicles (m, heading +x, driver on the -z side): sedan, pickup, van, box truck, sheriff cruiser, news helicopter, squirrel.
// Each car: { g, setBrake(k), spin(x) }; brake lights glow red, the body dips forward when braking hard.
import * as THREE from "three";
import { roundedBox } from "../../kit/materials";
import { pm, canvasTex } from "./nature";

export type Kind = "sedan" | "pickup" | "van" | "truck" | "sheriff";
export type Car = { g: THREE.Group; body: THREE.Group; setBrake: (k: number) => void; spin: (x: number) => void; kind: Kind; seat: [number, number, number] };
const glass = () => new THREE.MeshStandardMaterial({ color: "#1c2a36", roughness: 0.08, metalness: 0.9, envMapIntensity: 1.4 });
const cabGlass = () => new THREE.MeshStandardMaterial({ color: "#2a3a48", roughness: 0.05, metalness: 0.4, transparent: true, opacity: 0.32, depthWrite: false, envMapIntensity: 1.5 });
const paint = (c: string) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.28, metalness: 0.55, envMapIntensity: 1.2 });
const textTex = (txt: string, bg: string, fg: string, w = 512, h = 128, size = 72) => canvasTex(w, h, (g) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.fillStyle = fg; g.font = `900 ${size}px Arial Black, Arial`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, w / 2, h / 2 + 4); });

export function buildCar(kind: Kind, color: string): Car {
  const g = new THREE.Group(), body = new THREE.Group(); g.add(body);
  const P = kind === "sheriff" ? paint("#f4f4f0") : paint(color), dark = pm("#1a1a1c", 0.6), chrome = new THREE.MeshStandardMaterial({ color: "#d8d8dc", metalness: 1, roughness: 0.2 });
  const add = (geo: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z: number, parent: THREE.Object3D = body) => { const me = new THREE.Mesh(geo, m); me.position.set(x, y, z); me.castShadow = true; me.receiveShadow = true; parent.add(me); return me; };
  const dims: Record<Kind, { L: number; W: number; wb: number; r: number }> = { sedan: { L: 4.5, W: 1.85, wb: 1.4, r: 0.34 }, sheriff: { L: 4.8, W: 1.9, wb: 1.5, r: 0.35 }, pickup: { L: 5.3, W: 2.0, wb: 1.75, r: 0.4 }, van: { L: 5.0, W: 2.0, wb: 1.6, r: 0.37 }, truck: { L: 8.0, W: 2.45, wb: 2.9, r: 0.5 } };
  const D = dims[kind], W = D.W, L = D.L, r = D.r;
  const brakeM = new THREE.MeshStandardMaterial({ color: "#7a0c0c", emissive: "#ff1a10", emissiveIntensity: 0.15, roughness: 0.3 });
  const headM = new THREE.MeshStandardMaterial({ color: "#f8f4e0", emissive: "#fff6d8", emissiveIntensity: 0.3, roughness: 0.2 });
  let seat: [number, number, number] = [0.0, 0.0, -0.42];
  if (kind === "sedan" || kind === "sheriff") {
    add(roundedBox(L, 0.62, W, 0.18), P, 0, 0.62, 0);
    add(roundedBox(L * 0.5, 0.5, W * 0.88, 0.16), cabGlass(), -0.25, 1.17, 0).castShadow = false;
    add(roundedBox(L * 0.46, 0.07, W * 0.86, 0.03), P, -0.25, 1.43, 0);
    for (const x of [L * 0.24 - 0.25, -L * 0.24 - 0.25]) for (const s of [-1, 1]) add(new THREE.BoxGeometry(0.08, 0.5, 0.06), P, x, 1.17, s * W * 0.42);
    seat = [-0.1, 0, -0.42];
    if (kind === "sheriff") { add(new THREE.BoxGeometry(L * 0.98, 0.3, W + 0.01), pm("#2e6a3a", 0.35, 0.3), 0, 0.6, 0);
      const st = textTex("★ SHERIFF", "#2e6a3a", "#f2d24a", 512, 96, 60); for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 0.3), new THREE.MeshStandardMaterial({ map: st, roughness: 0.4 })); m.position.set(0.2, 0.6, s * (W / 2 + 0.012)); m.rotation.y = s > 0 ? 0 : Math.PI; body.add(m); }
      add(new THREE.BoxGeometry(0.3, 0.12, 1.2), pm("#d02020", 0.3, 0, "#ff2020", 1.2), -0.25, 1.52, -0.3); add(new THREE.BoxGeometry(0.3, 0.12, 0.6), pm("#2040d0", 0.3, 0, "#3050ff", 1.2), -0.25, 1.52, 0.3); }
  } else if (kind === "pickup") {
    add(roundedBox(L, 0.7, W, 0.18), P, 0, 0.75, 0);
    add(roundedBox(1.8, 0.62, W * 0.92, 0.14), cabGlass(), 0.55, 1.4, 0).castShadow = false;
    add(roundedBox(1.7, 0.08, W * 0.9, 0.03), P, 0.55, 1.72, 0);
    for (const x of [1.4, -0.3]) for (const s of [-1, 1]) add(new THREE.BoxGeometry(0.1, 0.62, 0.06), P, x, 1.4, s * W * 0.44);
    add(new THREE.BoxGeometry(2.3, 0.05, W * 0.9), pm("#2a2a2a", 0.8), -1.4, 1.1, 0);
    for (const s of [-1, 1]) add(new THREE.BoxGeometry(2.4, 0.35, 0.08), P, -1.4, 1.27, s * (W / 2 - 0.04)); add(new THREE.BoxGeometry(0.08, 0.35, W), P, -L / 2 + 0.06, 1.27, 0);
    seat = [0.45, 0.25, -0.45];
  } else if (kind === "van") {
    add(roundedBox(L, 1.0, W, 0.2), P, 0, 0.9, 0);
    add(roundedBox(L * 0.62, 0.72, W, 0.15), P, -L * 0.19, 1.75, 0);
    add(roundedBox(L * 0.38, 0.66, W * 0.96, 0.12), cabGlass(), L * 0.31, 1.73, 0).castShadow = false;
    add(roundedBox(L * 0.36, 0.08, W * 0.96, 0.03), P, L * 0.31, 2.08, 0);
    for (const s of [-1, 1]) add(new THREE.BoxGeometry(2.2, 0.42, 0.02), glass(), -0.9, 1.75, s * W * 0.505);
    seat = [1.6, 0.45, -0.45];
  } else {
    add(roundedBox(2.2, 1.4, W, 0.2), P, L / 2 - 1.1, 1.15, 0);
    add(roundedBox(2.2, 0.95, W, 0.15), cabGlass(), L / 2 - 1.1, 2.3, 0).castShadow = false;
    add(roundedBox(2.2, 0.12, W, 0.04), P, L / 2 - 1.1, 2.82, 0);
    add(roundedBox(L - 2.4, 3.0, W + 0.05, 0.08), pm("#f0f0ec", 0.5), -1.2, 2.1, 0);
    const tt = textTex("FRESH FARMS", "#f0f0ec", "#2a7a3a", 1024, 256, 150); for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(4.5, 1.1), new THREE.MeshStandardMaterial({ map: tt, roughness: 0.5 })); m.position.set(-1.2, 2.2, s * (W / 2 + 0.04)); m.rotation.y = s > 0 ? 0 : Math.PI; body.add(m); }
    seat = [L / 2 - 1.0, 0.95, -0.55];
  }
  // lights, bumpers, wheels
  const yl = kind === "truck" ? 0.7 : kind === "van" ? 0.75 : 0.72;
  for (const s of [-1, 1]) { add(new THREE.BoxGeometry(0.06, 0.16, 0.36), headM, L / 2 + 0.01, yl + 0.05, s * (W / 2 - 0.3)); add(new THREE.BoxGeometry(0.06, 0.2, 0.34), brakeM, -L / 2 - 0.01, yl + 0.05, s * (W / 2 - 0.25)); }
  add(new THREE.BoxGeometry(0.16, 0.18, W * 0.98), chrome, L / 2, 0.38, 0); add(new THREE.BoxGeometry(0.16, 0.18, W * 0.98), dark, -L / 2, 0.38, 0);
  const wheels: THREE.Group[] = [], wx = kind === "truck" ? [L / 2 - 1.1, -L / 2 + 1.4, -L / 2 + 2.6] : [D.wb, -D.wb];
  for (const x of wx) for (const s of [-1, 1]) { const w = new THREE.Group(); w.position.set(x, r, s * (W / 2 - 0.1)); g.add(w);
    const t = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.26, 20), pm("#151515", 0.9)); t.rotation.x = Math.PI / 2; t.castShadow = true; w.add(t);
    const rim = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.6, r * 0.6, 0.27, 12), chrome); rim.rotation.x = Math.PI / 2; w.add(rim);
    const sp = new THREE.Mesh(new THREE.BoxGeometry(r * 1.1, 0.06, 0.28), pm("#9a9aa0", 0.4, 0.8)); w.add(sp); wheels.push(w); }
  // soft contact shadow under the car
  const cs = new THREE.Mesh(new THREE.PlaneGeometry(L * 1.05, W * 1.1), new THREE.MeshBasicMaterial({ color: "#000", transparent: true, opacity: 0.35, depthWrite: false })); cs.rotation.x = -Math.PI / 2; cs.position.y = 0.035; g.add(cs);
  return { g, body, kind, seat,
    setBrake: (k) => { brakeM.emissiveIntensity = 0.15 + 3.2 * k; body.rotation.z = -0.025 * k; body.position.y = -0.03 * k; },
    spin: (x) => { wheels.forEach((w) => (w.rotation.z = -x / r)); } };
}

export function helicopter() {
  const g = new THREE.Group(), white = paint("#f2f2f2"), blue = paint("#1f5fbf");
  const add = (geo: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z: number) => { const me = new THREE.Mesh(geo, m); me.position.set(x, y, z); me.castShadow = true; g.add(me); return me; };
  const b = add(new THREE.SphereGeometry(1.2, 24, 16), white, 0, 0, 0); b.scale.set(1.5, 1, 1);
  add(new THREE.SphereGeometry(1.0, 20, 14), glass(), 0.85, 0.15, 0).scale.set(0.9, 0.8, 0.95);
  const tail = add(new THREE.CylinderGeometry(0.12, 0.3, 4, 10), white, -3.2, 0.3, 0); tail.rotation.z = Math.PI / 2;
  add(new THREE.BoxGeometry(0.6, 1.0, 0.08), blue, -5.1, 0.7, 0);
  const tt = textTex("NEWS 7", "#f2f2f2", "#1f5fbf", 512, 128, 90); for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 0.4), new THREE.MeshStandardMaterial({ map: tt })); m.position.set(-0.4, 0.1, s * 1.21); m.rotation.y = s > 0 ? 0 : Math.PI; g.add(m); }
  for (const s of [-1, 1]) { const sk = add(new THREE.CylinderGeometry(0.05, 0.05, 2.8, 6), pm("#333", 0.5, 0.5), 0, -1.35, s * 0.8); sk.rotation.z = Math.PI / 2; }
  add(new THREE.CylinderGeometry(0.1, 0.1, 0.5, 8), pm("#333"), 0, 1.25, 0);
  const rotor = new THREE.Group(); rotor.position.set(0, 1.5, 0); g.add(rotor); for (let i = 0; i < 2; i++) { const bl = new THREE.Mesh(new THREE.BoxGeometry(9, 0.04, 0.3), pm("#2a2a2a")); bl.rotation.y = (i * Math.PI) / 2; rotor.add(bl); }
  const tr = new THREE.Group(); tr.position.set(-5.1, 0.8, 0.12); g.add(tr); const tb = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.12, 0.02), pm("#2a2a2a")); tr.add(tb);
  return { g, spin: (t: number) => { rotor.rotation.y = t * 40; tr.rotation.z = t * 60; } };
}

export function squirrel() {
  const g = new THREE.Group(), fur = pm("#8a5a32", 0.9), belly = pm("#d8b088", 0.9);
  const add = (geo: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z: number, s: [number, number, number] = [1, 1, 1]) => { const me = new THREE.Mesh(geo, m); me.position.set(x, y, z); me.scale.set(...s); me.castShadow = true; g.add(me); return me; };
  add(new THREE.SphereGeometry(0.1, 12, 10), fur, 0, 0.12, 0, [1.4, 1, 0.9]); add(new THREE.SphereGeometry(0.06, 10, 8), belly, 0.06, 0.1, 0, [1, 1, 0.9]);
  add(new THREE.SphereGeometry(0.07, 12, 10), fur, 0.15, 0.19, 0); for (const s of [-1, 1]) { add(new THREE.ConeGeometry(0.025, 0.06, 6), fur, 0.14, 0.27, s * 0.04); add(new THREE.SphereGeometry(0.015, 6, 6), pm("#111", 0.2), 0.21, 0.21, s * 0.035); }
  const tail = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(-0.12, 0.12, 0), new THREE.Vector3(-0.25, 0.25, 0), new THREE.Vector3(-0.2, 0.42, 0), new THREE.Vector3(-0.08, 0.45, 0)]), 16, 0.06, 8), fur); tail.castShadow = true; g.add(tail);
  return g;
}
