// Real · shared acting helpers (poses in D units inside a group scaled by S). const H = acting(S, SHOTS, shotAt)
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, mix3, stepWalk, type StepPlan } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
export type XZ = [number, number];
export type W = { t: string; f0: number; f1: number; who?: string };
export type Actor = { id: string; style: Style3; pose: Pose3; dy?: number };
export type St = { at: XZ; turn: number; face: Face; hR?: V3; hL?: V3; hRAt?: V3; hLAt?: V3; lean?: [number, number]; head?: Pose3["head"]; weight?: 1 | -1; dy?: number };
export const towards = (p: XZ, q: XZ) => Math.atan2(q[0] - p[0], q[1] - p[1]);
export const ease3 = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };
/** overshoot settle (0 → 1 with a small bounce): snappy cartoon arrivals */
export const back = (f: number, a: number, b: number) => { const t = Math.min(1, Math.max(0, (f - a) / (b - a))), c = 1.9; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2; };
export { local, blinkAt, mix3, talk };
export type { Pose3, V3, Face };
export function acting(S: number) {
  const m = (v: number) => v / S, D2 = (p: XZ): XZ => [m(p[0]), m(p[1])];
  /** a world point (m) in the group's D units, for hRAt / hLAt (y0 = height the actor stands at) */
  const at = (x: number, y: number, z: number, y0 = 0): V3 => [m(x), m(y - y0), m(z)];
  const W3 = (p: V3, y0 = 0): V3 => [p[0] * S, p[1] * S + y0, p[2] * S];
  const speak = (base: Face, f: number, words: W[]): Face => { const s = talk(f, words); return s.talking ? { ...base, mouth: "talk", talk: s.mouth } : base; };
  const stand = (o: St): Pose3 => { const hd = o.head && o.head.turn !== undefined ? { ...o.head, turn: o.turn + o.head.turn } : o.head;
    // lean is given in the body frame [side, front] and turned into world x/z
    const ln = o.lean ? [o.lean[1] * Math.sin(o.turn) + o.lean[0] * Math.cos(o.turn), o.lean[1] * Math.cos(o.turn) - o.lean[0] * Math.sin(o.turn)] as [number, number] : undefined;
    const p = stance({ at: D2(o.at), turn: o.turn, weight: o.weight ?? 1, open: 0.06, lean: ln, head: hd, handR: o.hR ?? [0.5, 0.33, 0.1], handL: o.hL ?? [-0.5, 0.33, 0.1], handRAt: o.hRAt, handLAt: o.hLAt, face: o.face });
    if (o.dy) p.hips = [p.hips[0], p.hips[1] + o.dy, p.hips[2]]; return p; };
  const walk = (F: number, a: XZ, b: XZ, f0: number, n: number, face: Face, run = 0): Pose3 => { const A = D2(a), B = D2(b), h = towards(A, B), L = (Math.hypot(B[0] - A[0], B[1] - A[1]) - 0.07) / (n - 1);
    const plan: StepPlan = { f0, origin: A, heading: h, L, width: 0.2, steps: n, height: 1.21, drop: 0.1 }, w = stepWalk(plan, F), hips = w.hips, sw = 0.3 * w.forwardR, k = 1 + 1.6 * run;
    const lf = 0.04 + 0.18 * run; return { hips, turn: h, lean: [lf * Math.sin(h), lf * Math.cos(h)], footR: w.footR, footL: w.footL, handR: local(hips, h, 0.5, 0.32 + 0.3 * run, 0.1 - sw * k), handL: local(hips, h, -0.5, 0.32 + 0.3 * run, 0.1 + sw * k), head: { tilt: 0.02 },
      kneePoleR: local([0, 0, 0], h, 0.2, 0, 1), kneePoleL: local([0, 0, 0], h, -0.2, 0, 1), face }; };
  const laugh = (p: XZ, turn: number, f: number, seed: number, face: Face, big = 1): Pose3 => stand({ at: p, turn, face: { ...face, blink: 0 }, dy: big * 0.03 * [0, 1, 2, 1][Math.floor((f + seed * 3) / 4) % 4], weight: seed % 2 ? 1 : -1,
    hR: [0.25, 0.55 + 0.05 * Math.sin(f * 0.8 + seed), 0.35], hL: [-0.55, 0.9 + 0.3 * big * (0.5 + 0.5 * Math.sin(f * 0.6 + seed)), 0.25], head: { tilt: -0.14 * big, turn: 0.1 * Math.sin(f * 0.2 + seed) } });
  const hipsOf = (p: XZ): V3 => [m(p[0]), 1.21, m(p[1])];
  return { m, at, W3, speak, stand, walk, laugh, hipsOf };
}
