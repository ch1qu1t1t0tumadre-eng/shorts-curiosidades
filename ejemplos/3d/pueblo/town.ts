// Pueblo · a shared frontier town (m) for the Ricks-Clips-line shorts: dirt main street along x, plank boardwalks, false-front
// storefronts with awnings and signs on both sides, gas lamps, distant hills. buildTown() returns the lamp heads (for night).
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { worldMat } from "../../kit/light";
import { inkOutline } from "../../kit/ink";

const MATS = new Map<string, THREE.MeshStandardMaterial>();
export const mt = (c: string, shine = 0, emissive?: string, e = 1) => { const k = `${c}|${shine}|${emissive}|${e}`; let m = MATS.get(k);
  if (!m) { m = worldMat(c, { shine, emissive, e }); MATS.set(k, m); } return m; };
export const cv = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
export const hash = (i: number, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
export const ol = (o: THREE.Object3D, w = 0.012) => inkOutline(o, { width: w, min: 1.5, max: 4.5 });
export const member = (B: Builder, a: THREE.Vector3, b: THREE.Vector3, t: number, m: THREE.Material) => {
  const d = new THREE.Vector3().subVectors(b, a), L = d.length(), mid = a.clone().add(b).multiplyScalar(0.5);
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()), e = new THREE.Euler().setFromQuaternion(q);
  B.put(new THREE.BoxGeometry(t, L, t), m, [mid.x, mid.y, mid.z], [e.x, e.y, e.z]); };
export const signTex = (txt: string, bg = "#f4ead6", fg = "#4a2a1a", size = 64) => cv(512, 128, (g) => { g.fillStyle = bg; g.fillRect(0, 0, 512, 128); g.strokeStyle = fg; g.lineWidth = 8; g.strokeRect(8, 8, 496, 112); g.fillStyle = fg; g.textAlign = "center"; g.textBaseline = "middle"; g.font = `bold ${size}px serif`; g.fillText(txt, 256, 68); });
export const paperTex = (masthead: string, l1: string, l2: string) => cv(512, 700, (g) => { g.fillStyle = "#f2ecdc"; g.fillRect(0, 0, 512, 700); g.fillStyle = "#1e1e24"; g.textAlign = "center"; g.font = "bold 44px serif"; g.fillText(masthead, 256, 60); g.fillRect(20, 76, 472, 6);
  g.font = `bold ${l1.length > 10 ? 70 : 84}px serif`; g.fillText(l1, 256, 190); g.fillStyle = "#b8352a"; g.font = `bold ${l2.length > 9 ? 84 : 110}px serif`; g.fillText(l2, 256, 320); g.fillStyle = "#555"; for (let i = 0; i < 8; i++) g.fillRect(40 + (i % 2) * 230, 400 + Math.floor(i / 2) * 60, 200, 14); });
export const bigSignTex = (a: string, b: string) => cv(768, 400, (g) => { g.fillStyle = "#f6ead0"; g.fillRect(0, 0, 768, 400); g.strokeStyle = "#1e1e24"; g.lineWidth = 16; g.strokeRect(8, 8, 752, 384); g.textAlign = "center"; g.fillStyle = "#b8352a"; g.font = "bold 92px serif"; g.fillText(a, 384, 170); g.fillStyle = "#1e1e24"; g.font = "bold 52px serif"; g.fillText(b, 384, 280); });

export const NZ = -7.0, SZ = 7.0;   // boardwalk fronts (north / south)
export type TownOpts = { skip?: (side: number, i: number) => boolean; names?: string[]; x0?: number; n?: number };
export function buildTown(root: THREE.Object3D, o: TownOpts = {}) {
  const wood = mt("#9a6c40"), woodD = mt("#6a4a2a");
  const G = new Builder();
  G.box(600, 0.2, 600, mt("#c8a878"), 0, -0.1, 0, 0); for (const z of [-1.6, 1.6]) G.box(600, 0.02, 0.5, mt("#b09060"), 0, 0.005, z, 0);
  for (const s of [-1, 1]) G.box(120, 0.3, 2.6, mt("#a07a4e"), 0, 0.15, s * 5.6, 0.01);   // plank boardwalks
  // distant hills
  for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2, r = 220 + 40 * hash(i, 3); G.put(new THREE.SphereGeometry(60 + 30 * hash(i, 4), 12, 8), mt(i % 2 ? "#b89a6a" : "#a88a5a"), [Math.cos(a) * r, -20, Math.sin(a) * r], [0, 0, 0], [1.6, 0.6, 1.2]); }
  const ground = G.done(false); root.add(ground);
  const T = new Builder(), cols = ["#c8784a", "#7aa0b8", "#d8c08a", "#9ab07a", "#c89aa0", "#b8a890", "#8a9ac8"];
  const names = o.names ?? ["GENERAL STORE", "SALOON", "BANK", "BARBER", "DAILY NEWS", "HOTEL", "BAKERY", "TAILOR", "HARDWARE", "POST OFFICE", "SHERIFF", "GUNSMITH"];
  const signs: THREE.Mesh[] = [], fronts: { x: number; side: number; h: number; name: string }[] = [];
  const x0 = o.x0 ?? -44, n = o.n ?? 9;
  for (const side of [-1, 1]) for (let i = 0; i < n; i++) { if (o.skip?.(side, i)) continue;
    const x = x0 + i * 10, h = 5 + 2 * hash(i, side + 4), w = 9.4, fz = side < 0 ? NZ : SZ, z = fz + side * 4.0, out = -side, col = mt(cols[(i + (side > 0 ? 3 : 0)) % cols.length]);
    T.box(w, h, 8, col, x, h / 2, z, 0.03); T.box(w, 1.6, 0.25, col, x, h + 0.8, fz, 0.02); T.box(w + 0.2, 0.25, 0.3, mt("#f2ece0"), x, h + 1.6, fz, 0.01);
    for (const dx of [-2.6, 2.6]) T.box(2.0, 2.2, 0.1, mt("#3a4a5a", 0.4), x + dx, 1.8, fz + out * 0.06, 0);
    T.box(1.2, 2.4, 0.1, woodD, x, 1.3, fz + out * 0.06, 0);
    T.box(w, 0.12, 2.0, mt("#e8e0d0"), x, 3.2, fz + out * 1.0, 0, [out * 0.18, 0, 0]);
    for (const dx of [-4.4, 4.4]) T.box(0.14, 3.1, 0.14, wood, x + dx, 1.6, fz + out * 1.75, 0);
    const name = names[(i * 2 + (side > 0 ? 1 : 0)) % names.length];
    const s = new THREE.Mesh(new THREE.PlaneGeometry(5, 1.25), new THREE.MeshStandardMaterial({ map: signTex(name) })); s.position.set(x, h + 0.75, fz + out * 0.14); s.rotation.y = side < 0 ? 0 : Math.PI; root.add(s); signs.push(s);
    fronts.push({ x, side, h, name }); }
  const lampHeads: THREE.Mesh[] = [];
  for (const z of [-4.4, 4.4]) for (let x = -40; x <= 40; x += 12) { T.cyl(0.06, 3.4, mt("#2a2a30"), x, 1.9, z, [0, 0, 0], 8); const hd = new THREE.Mesh(new THREE.BoxGeometry(0.32, 0.45, 0.32), mt("#fff2c0", 0, "#ffd890", 0.2)); hd.position.set(x, 3.75, z); root.add(hd); lampHeads.push(hd); }
  const town = T.done(); root.add(town); ol(town, 0.012); signs.forEach((s) => ol(s, 0.006));
  return { lampHeads, fronts };
}
