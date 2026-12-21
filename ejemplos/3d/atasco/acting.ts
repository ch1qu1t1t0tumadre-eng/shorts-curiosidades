// Atasco · THE ACTING: who is in each shot, their pose (D units, characters' group), the height they stand at and the props they hold.
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, mix3, stepWalk, type StepPlan } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { KID, MAYOR, LADY1, LADY2, CREW, EARL, SHERIFF, PAINTER, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_FOCUS, F_SHEEP, F_CONTENT, F_SAD, F_ANGRY } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, LANE, LANE2, NQ, qX, LEMON, earlX, earlBrake, truckX, vanX, sherX, cartX, demoX, lastX, lin, rp, bump, type W } from "./layout";
import { QKIND } from "./set";

type XZ = [number, number];
export type Actor = { id: string; style: Style3; pose: Pose3; dy?: number };
const D2 = (p: XZ): XZ => [m2D(p[0]), m2D(p[1])];
const towards = (p: XZ, q: XZ) => Math.atan2(q[0] - p[0], q[1] - p[1]);
const camMid = (F: number): XZ => { const s = SHOTS[shotAt(F)]; return [(s.p0[0] + s.p1[0]) / 2, (s.p0[2] + s.p1[2]) / 2]; };
const faceCam = (at: XZ, F: number, off = 0) => towards(at, camMid(F)) + off;
const speak = (base: Face, f: number, words: W[]): Face => { const s = talk(f, words); return s.talking ? { ...base, mouth: "talk", talk: s.mouth } : base; };
const bounce = (f: number, seed = 0) => [0, 1, 2, 1][Math.floor((f + seed * 3) / 5) % 4] * 0.03;
const W3 = (p: V3, y0 = 0): V3 => [p[0] * D_SCALE, p[1] * D_SCALE + y0, p[2] * D_SCALE];
type St = { at: XZ; turn: number; face: Face; hR?: V3; hL?: V3; hRAt?: V3; hLAt?: V3; lean?: [number, number]; head?: Pose3["head"]; weight?: 1 | -1; dy?: number };
const stand = (o: St): Pose3 => {
  const hd = o.head && o.head.turn !== undefined ? { ...o.head, turn: o.turn + o.head.turn } : o.head;   // head turn is absolute in the kit
  const p = stance({ at: D2(o.at), turn: o.turn, weight: o.weight ?? 1, open: 0.06, lean: o.lean, head: hd, handR: o.hR ?? [0.5, 0.33, 0.1], handL: o.hL ?? [-0.5, 0.33, 0.1], handRAt: o.hRAt, handLAt: o.hLAt, face: o.face });
  if (o.dy) p.hips = [p.hips[0], p.hips[1] + o.dy, p.hips[2]];
  return p;
};
const idle = (f: number, seed: number) => ({ weight: (Math.floor((f + seed * 37) / 70) % 2 ? 1 : -1) as 1 | -1, sway: 0.03 * Math.sin(f * 0.06 + seed) });
const blink = (f: number, seed: number) => blinkAt(f, [seed * 41 % 90 + 60, seed * 53 % 90 + 400, seed * 29 % 90 + 900, seed * 31 % 90 + 1400, seed * 17 % 60 + 1700]);
const watcher = (at: XZ, turn: number, f: number, seed: number, face: Face, arms: "down" | "crossed" | "hips" = "down"): Pose3 => {
  const id = idle(f, seed), hand: Record<string, [V3, V3]> = { down: [[0.45, 0.35, 0.2], [-0.45, 0.35, 0.2]], crossed: [[-0.15, 0.95, 0.42], [0.15, 0.9, 0.4]], hips: [[0.55, 0.45, -0.05], [-0.55, 0.45, -0.05]] };
  return stand({ at, turn: turn + id.sway, face: { ...face, blink: blink(f, seed) }, weight: id.weight, hR: hand[arms][0], hL: hand[arms][1], head: { tilt: 0.04 * Math.sin(f * 0.05 + seed) } });
};
/** shouting protester: fist pumping on the beat */
const protester = (at: XZ, turn: number, f: number, seed: number, face: Face = F_ANGRY): Pose3 => { const k = 0.5 + 0.5 * Math.sin(f * 0.32 + seed * 1.7);
  return stand({ at, turn, face: { ...face, blink: 0 }, dy: 0.04 * k, hR: [0.45, 1.6 + 0.5 * k, 0.25], hL: [-0.5, 0.4, 0.15], head: { tilt: -0.1 * k, turn: 0.06 * Math.sin(f * 0.1 + seed) } }); };
const laugher = (at: XZ, turn: number, f: number, seed: number, big = 1): Pose3 => stand({ at, turn, face: { ...F_LAUGH, blink: 0 }, dy: big * bounce(f, seed), weight: seed % 2 ? 1 : -1,
  hR: [0.25, 0.55 + 0.05 * Math.sin(f * 0.8 + seed), 0.35], hL: [-0.55, 0.9 + 0.3 * big * (0.5 + 0.5 * Math.sin(f * 0.6 + seed)), 0.25], head: { tilt: -0.14 * big, turn: 0.1 * Math.sin(f * 0.2 + seed) } });
/** a real walk with planted feet (kit stepWalk) from a to b (m), n steps from f0 */
const walkPose = (F: number, a: XZ, b: XZ, f0: number, n: number, face: Face, run = 0): Pose3 => {
  const A = D2(a), B = D2(b), head = towards(A, B), L = (Math.hypot(B[0] - A[0], B[1] - A[1]) - 0.07) / (n - 1);
  const plan: StepPlan = { f0, origin: A, heading: head, L, width: 0.2, steps: n, height: 1.21, drop: 0.1 };
  const w = stepWalk(plan, F), hips = w.hips, sw = 0.3 * w.forwardR;
  const k = 1 + 1.6 * run;
  return { hips, turn: head, lean: [0, 0.04 + 0.18 * run], footR: w.footR, footL: w.footL, handR: local(hips, head, 0.5, 0.32 + 0.3 * run, 0.1 - sw * k), handL: local(hips, head, -0.5, 0.32 + 0.3 * run, 0.1 + sw * k), head: { tilt: 0.02 },
    kneePoleR: local([0, 0, 0], head, 0.2, 0, 1), kneePoleL: local([0, 0, 0], head, -0.2, 0, 1), face };
};
const SEAT: Record<string, [number, number, number]> = { sedan: [-0.1, -0.22, -0.42], sheriff: [-0.1, -0.22, -0.42], pickup: [0.45, 0.02, -0.45], van: [1.45, 0.33, -0.45], truck: [2.9, 0.9, -0.55] };
const HEADY = 0.12;
/** a driver behind the wheel of a car at (x, z): hands on the wheel, leaning into the brake; head turned by `look` (rad, + = to his left) */
const driver = (kind: string, x: number, z: number, face: Face, F: number, seed: number, o: { look?: number; lurch?: number; tilt?: number; wave?: boolean } = {}): { pose: Pose3; y: number } => {
  const s = SEAT[kind], at: XZ = [x + s[0], z + s[2]], t = Math.PI / 2, hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], lu = o.lurch ?? 0;
  const pose = stand({ at, turn: t, face: { ...face, blink: face.blink ?? blink(F, seed) }, lean: [0, 0.05 + 0.35 * lu],
    hRAt: o.wave ? local(hips, t, 0.5, 2.1 + 0.2 * Math.sin(F * 0.5), 0.2) : local(hips, t, 0.24, 0.72, 0.62 + 0.15 * lu), hLAt: local(hips, t, -0.24, 0.72 + 0.03 * Math.sin(F * 0.4 + seed), 0.62 + 0.15 * lu),
    head: { turn: -(o.look ?? 0), tilt: (o.tilt ?? 0) + 0.2 * lu } });
  return { pose, y: s[1] + HEADY };
};
const lookCam = (x: number, z: number, F: number) => { const s = SHOTS[shotAt(F)], cx = (s.p0[0] + s.p1[0]) / 2, cz = (s.p0[2] + s.p1[2]) / 2;
  const fol = s.fol ? x : 0; return Math.atan2((cx + fol) - x, cz - z) - Math.PI / 2; };

export function scene(F: number): { actors: Actor[] } {
  const A: Actor[] = [], s = shotAt(F);
  const add = (id: string, style: Style3, pose: Pose3, y = 0) => A.push({ id, style, pose, dy: m2D(y) });
  const drive = (id: string, style: Style3, kind: string, x: number, z: number, face: Face, seed: number, o: { look?: number; lurch?: number; tilt?: number; wave?: boolean } = {}) => { const d = driver(kind, x, z, face, F, seed, o); add(id, style, d.pose, d.y); };
  const E = earlX(F), act1 = F < 78 || (F >= 225 && F < 585) || F >= 1592;
  if (act1) { const br = earlBrake(F), close = s === 6 || s === 9;
    drive("earl", EARL, "pickup", E, LANE, br > 0.3 ? { ...F_SHOCK, blink: 0 } : s === 9 ? { ...F_CONTENT, blink: blinkAt(F, [440]) } : { ...F_GRIN, mouth: "o", mouthOpen: 0.3 }, 1, { look: close ? -0.9 : 0, lurch: br * 0.6, wave: s === 9 && F > 436 }); }
  if (F >= 225 && F < 585) { const tb = rp(F, 476, 486) * (1 - rp(F, 505, 520)); drive("trk", CREW[2], "truck", truckX(F), LANE, tb > 0.3 ? { ...F_SHOCK, blink: 0 } : F_FOCUS, 2, { lurch: tb, look: s === 10 ? -0.5 : 0 });
    const vb = rp(F, 553, 560) * (1 - rp(F, 566, 580)); drive("van", LADY2, "van", vanX(F), LANE, F >= 552 ? { ...F_SHOCK, blink: 0 } : F_CONTENT, 3, { lurch: vb, look: s === 11 ? -0.6 : 0 }); }
  if (s === 3) drive("q3", CREW[0], QKIND(3, 1), qX(3), LANE, { ...F_SHEEP, blink: blinkAt(F, [160, 200]) }, 4, { look: -0.9, tilt: 0.1 });
  if (s === 16 || s === 17 || s === 18) drive("sher", SHERIFF, "sheriff", sherX(F), LANE2, { ...F_FOCUS, blink: blinkAt(F, [830, 870]) }, 5, { look: s === 17 ? -1.0 + 0.4 * Math.sin(F * 0.08) : 0 });
  if (s >= 18 && s <= 22) { const ka: XZ = [LEMON[0], LEMON[1] + 0.55], kt = Math.PI;
    add("kid", KID, s === 19 ? stand({ at: ka, turn: kt + 0.2, face: { ...(F >= 962 ? F_PROUD : F_GRIN), blink: 0 }, hR: [0.6, 2.0 + 0.2 * Math.sin(F * 0.6), 0.3], hL: [-0.6, 2.0 + 0.2 * Math.cos(F * 0.6), 0.3], dy: 0.03 * Math.abs(Math.sin(F * 0.4)) })
      : watcher(ka, kt + 0.25, F, 6, F_GRIN, "hips"));
    if (s <= 19) [[1.3, -1.1, CREW[1]], [2.3, -1.5, LADY1], [3.3, -1.8, MAYOR]].forEach(([dx, dz, st], i) => { const a: XZ = [LEMON[0] + (dx as number), LEMON[1] + (dz as number)];
      add("c" + i, st as Style3, stand({ at: a, turn: towards(a, ka), face: { ...F_CONTENT, blink: blink(F, i + 7) }, hR: [0.35, 1.25, 0.45], hL: [-0.5, 0.4, 0.1], head: { tilt: -0.05 } })); });
    if (s === 22) { const sa: XZ = [LEMON[0] + 3.0, 8.6]; add("sherS", SHERIFF, stand({ at: sa, turn: towards(sa, [LEMON[0] + 4.6, 6.6]) + 0.2, face: { ...F_SHEEP, blink: blinkAt(F, [1130]) }, hR: [0.35, 2.25, 0.1], hL: [-0.35, 1.2, 0.45], head: { tilt: 0.12, turn: 0.2 } })); } }
  if (s === 20) { const x = cartX(F) - 1.45, z = 7.05, w = walkPose(F, [x - 0.1, z], [x, z], F - 2, 2, { ...F_FOCUS, blink: blink(F, 9) });
    w.hips = [m2D(x), w.hips[1], m2D(z)]; w.turn = Math.PI / 2; const sw = Math.sin(F * 0.45);
    w.footR = { p: [m2D(x + 0.22 * sw), 0, m2D(z + 0.12)], heading: Math.PI / 2 }; w.footL = { p: [m2D(x - 0.22 * sw), 0, m2D(z - 0.12)], heading: Math.PI / 2 };
    w.handR = [m2D(x + 0.75), m2D(0.95), m2D(z + 0.15)]; w.handL = [m2D(x + 0.75), m2D(0.95), m2D(z - 0.15)]; add("paint", PAINTER, w); }
  if (F >= 1245 && F < 1412) { const dx = demoX(F);
    drive("dA", LADY1, "sedan", dx, LANE, F_CONTENT, 10, { lurch: bump(F, 1258, 1300) * 0.3 });
    const late = F >= 1326, bb = rp(F, 1336, 1342) * (1 - rp(F, 1380, 1395)); drive("dB", CREW[0], "sedan", dx - 12 + 2 * rp(F, 1300, 1345), LANE, late ? { ...F_SHOCK, blink: 0 } : { ...F_CONTENT, eyes: "line" }, 11, { lurch: bb, look: s === 25 ? -0.85 : 0 });
    const cb = rp(F, 1374, 1380) * (1 - rp(F, 1400, 1410)); drive("dC", MAYOR, "sedan", dx - 24 + 3.5 * rp(F, 1340, 1392), LANE, F >= 1372 ? { ...F_SHOCK, blink: 0 } : F_CONTENT, 12, { lurch: cb, look: s === 27 ? -0.5 : 0 }); }
  if (s === 29) drive("last", LADY2, QKIND(NQ - 1, 1), lastX(F), LANE, F > 1560 ? { ...F_SAD, blink: 0 } : F_CONTENT, 13, { look: -0.85, lurch: bump(F, 1560, 1580) * 0.4 });
  A.forEach((x) => { x.pose.face = { ...x.pose.face, blush: x.style === KID ? 0.75 : 0.35, shades: x.style === SHERIFF ? true : undefined }; });
  void F_LAUGH; void F_SMUG; void lookCam; void lin; void D_SCALE; void protester; void laugher; void speak; void W3; void mix3; void talk;
  return { actors: A };
}
