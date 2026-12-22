// Real · interior materials and elevator parts: brushed steel, walnut, marble, brass, round buttons with a light ring, plaques with braille, the star.
import * as THREE from "three";
import { roundedBox } from "../../kit/materials";
import { canvasTex, hash } from "./nature";
type V = [number, number, number];
export const std = (o: THREE.MeshStandardMaterialParameters) => new THREE.MeshStandardMaterial(o);
export const steelTex = () => { const t = canvasTex(512, 512, (g) => { g.fillStyle = "#c8ccd0"; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 2600; i++) { const v = 170 + 80 * hash(i, 3); g.fillStyle = `rgba(${v},${v + 2},${v + 6},0.16)`; g.fillRect(0, 512 * hash(i, 1), 512, 1 + hash(i, 2)); } }); return t; };
export const walnutTex = () => canvasTex(512, 1024, (g) => { g.fillStyle = "#7a4a28"; g.fillRect(0, 0, 512, 1024); for (let i = 0; i < 150; i++) { const x = 512 * hash(i, 11), d = hash(i, 12) > 0.5; g.strokeStyle = d ? `rgba(58,30,14,${0.12 + 0.25 * hash(i, 13)})` : `rgba(176,116,66,${0.1 + 0.18 * hash(i, 13)})`; g.lineWidth = 1 + 5 * hash(i, 14); g.beginPath(); for (let y = -20; y <= 1044; y += 40) g.lineTo(x + 14 * Math.sin(y * 0.006 + i * 0.3) + 5 * Math.sin(y * 0.02 + i), y); g.stroke(); } });
export const marbleTex = (base: string, vein: string) => canvasTex(1024, 1024, (g) => { g.fillStyle = base; g.fillRect(0, 0, 1024, 1024); for (let i = 0; i < 26; i++) { let x = 1024 * hash(i, 21), y = 1024 * hash(i, 22), a = 0.7 + 0.8 * hash(i, 23); g.strokeStyle = vein; for (let k = 0; k < 34; k++) { g.globalAlpha = 0.05 + 0.22 * hash(i * 40 + k, 24); g.lineWidth = 0.7 + 4 * hash(i * 40 + k, 25) ** 3; g.beginPath(); g.moveTo(x, y); a += 0.5 * (hash(i * 40 + k, 26) - 0.5); x += 34 * Math.cos(a); y += 34 * Math.sin(a); g.lineTo(x, y); g.stroke(); } } g.globalAlpha = 1; });
export const labelTex = (t: string, fg: string, bg: string | null, size = 150, font = "bold") => canvasTex(256, 256, (g) => { if (bg) { g.fillStyle = bg; g.fillRect(0, 0, 256, 256); } g.fillStyle = fg; g.font = `${font} ${size}px Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(t, 128, 136); });
/** beveled five-point star of outer radius r (faces +z) */
export const starGeo = (r: number, depth = 0.25) => { const s = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + (i * Math.PI) / 5, q = i % 2 ? r * 0.44 : r; if (i) s.lineTo(q * Math.cos(a), q * Math.sin(a)); else s.moveTo(q * Math.cos(a), q * Math.sin(a)); } s.closePath();
  return new THREE.ExtrudeGeometry(s, { depth: r * depth, bevelEnabled: true, bevelThickness: r * 0.12, bevelSize: r * 0.09, bevelSegments: 3 }); };
const BR: Record<string, number[]> = { "1": [1], "2": [1, 2], "3": [1, 4], "4": [1, 4, 5], "5": [1, 5], "6": [1, 2, 4], M: [1, 3, 4], L: [1, 2, 3], G: [1, 2, 4, 5], B: [1, 2], "*": [1, 3, 4] };
export type Btn = { lit: (k: number) => void; press: (k: number) => void; pos: [number, number] };
export type Panel = { g: THREE.Group; btn: Record<string, Btn>; star: THREE.Group | null; starM: THREE.MeshStandardMaterial };
/** a button panel facing +z. style: steel or gold; plaques = dark raised character tiles with braille; star = label that gets the star */
export function buildPanel(rows: string[][], at: (l: string) => [number, number], o: { w: number; h: number; plate: THREE.Material; ring: THREE.Material; cap: string; ink: string; plaques?: boolean; star?: string; glow?: string; r?: number }): Panel {
  const g = new THREE.Group(), r = o.r ?? 0.047, add = (geo: THREE.BufferGeometry, m: THREE.Material, p: V, par: THREE.Object3D = g) => { const me = new THREE.Mesh(geo, m); me.position.set(...p); me.castShadow = me.receiveShadow = true; par.add(me); return me; };
  add(roundedBox(o.w, o.h, 0.03, 0.012), o.plate, [0.03, 0, 0.0]);
  for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const s = add(new THREE.CylinderGeometry(0.008, 0.008, 0.008, 12), o.ring, [0.03 + sx * (o.w / 2 - 0.025), sy * (o.h / 2 - 0.025), 0.017]); s.rotation.x = Math.PI / 2; }
  const btn: Record<string, Btn> = {}; const dark = std({ color: "#17171b", roughness: 0.55, metalness: 0.2 }), dot = std({ color: "#f2f2f2", roughness: 0.4 }), starM = std({ color: "#ffe9a8", roughness: 0.28, metalness: 0.35, emissive: "#ffb020", emissiveIntensity: 0.0 }); let star: THREE.Group | null = null;
  for (const row of rows) for (const l of row) { const [u, v] = at(l), b = new THREE.Group(); b.position.set(u, v, 0.014); g.add(b);
    const rg = add(new THREE.TorusGeometry(r, r * 0.13, 14, 48), o.ring, [0, 0, 0.004], b), halo = std({ color: "#3a2a18", emissive: o.glow ?? "#ff9a2a", emissiveIntensity: 0, roughness: 0.4 }); const hl = add(new THREE.TorusGeometry(r * 0.8, r * 0.085, 10, 48), halo, [0, 0, 0.007], b); hl.castShadow = false;
    const capG = new THREE.Group(); b.add(capG); const c = add(new THREE.CylinderGeometry(r * 0.72, r * 0.76, 0.02, 40), std({ color: o.cap, roughness: 0.32, metalness: 0.75 }), [0, 0, 0.006], capG); c.rotation.x = Math.PI / 2;
    const lt = new THREE.Mesh(new THREE.CircleGeometry(r * 0.66, 40), std({ map: labelTex(l, o.ink, o.cap, 150), roughness: 0.4, metalness: 0.35, emissive: o.glow ?? "#ff9a2a", emissiveMap: labelTex(l, "#ffffff", "#000000", 150), emissiveIntensity: 0 })); lt.position.z = 0.0165; lt.receiveShadow = true; capG.add(lt); void rg;
    btn[l] = { pos: [u, v], lit: (k) => { halo.emissiveIntensity = 2.6 * k; halo.color.set(k > 0.5 ? "#ffb050" : "#3a2a18"); (lt.material as THREE.MeshStandardMaterial).emissiveIntensity = 1.6 * k; }, press: (k) => { capG.position.z = -0.008 * k; } };
    if (o.plaques) { const p = new THREE.Group(); p.position.set(u - 0.1, v, 0.014); g.add(p); add(roundedBox(0.084, 0.104, 0.008, 0.01), dark, [0, 0, 0.002], p);
      const isStar = l === o.star; const ch = new THREE.Mesh(new THREE.PlaneGeometry(0.068, 0.068), std({ map: labelTex(l, "#ffffff", null, 190), transparent: true, roughness: 0.4 })); ch.position.set(0, 0.014, 0.0075); if (!isStar) p.add(ch);
      (BR[l] ?? [1]).forEach((n) => add(new THREE.SphereGeometry(0.0032, 12, 10), dot, [((n - 1) >= 3 ? 0.0048 : -0.0048), -0.026 - ((n - 1) % 3) * 0.0082, 0.0065], p));
      if (isStar) { star = new THREE.Group(); star.position.set(0, 0.014, 0.006); p.add(star); const sm = add(starGeo(0.04), starM, [0, 0, 0], star); void sm; } } }
  return { g, btn, star, starM };
}
/** a cartoon pointing hand (cream, inked by the caller): the fingertip is at the origin and the arm goes along +z, slightly down */
export function pointer(sleeve: string) { const g = new THREE.Group(), sk = std({ color: "#fff1e2", roughness: 0.75 }), sl = std({ color: sleeve, roughness: 0.85 });
  const cap = (r: number, l: number, m: THREE.Material, p: V, rot: V) => { const me = new THREE.Mesh(new THREE.CapsuleGeometry(r, l, 16, 32), m); me.position.set(...p); me.rotation.set(...rot); me.castShadow = me.receiveShadow = true; g.add(me); return me; };
  cap(0.014, 0.06, sk, [0, 0, 0.044], [Math.PI / 2, 0, 0]);                                     // index
  const palm = cap(0.034, 0.03, sk, [0.008, -0.016, 0.115], [Math.PI / 2, 0, 0]); palm.scale.set(1, 1, 0.8);
  for (let i = 0; i < 3; i++) cap(0.0135, 0.022, sk, [0.004 + i * 0.012, -0.034 - i * 0.007, 0.082 + i * 0.004], [0.2, 0, 0.2]);   // curled fingers
  cap(0.013, 0.03, sk, [-0.03, -0.018, 0.094], [1.2, 0.4, 0.3]);                                 // thumb
  const arm = cap(0.036, 0.36, sl, [0.02, -0.075, 0.36], [Math.PI / 2 + 0.2, 0, 0]); void arm; const cu = new THREE.Mesh(new THREE.TorusGeometry(0.036, 0.009, 10, 24), sl); cu.position.set(0.013, -0.034, 0.168); cu.rotation.x = 0.2; g.add(cu);
  return g; }
export const glowTex = () => canvasTex(128, 128, (g) => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, "rgba(255,255,255,1)"); r.addColorStop(0.4, "rgba(255,255,255,0.35)"); r.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
