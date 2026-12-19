// Acera · THE ACTING: who is in each shot, their pose (D units, characters' group), the height they stand at and the props they hold.
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, mix3, stepWalk, type StepPlan } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { KID, BOSS, BOSS_PURPLE, RIVAL, MAYOR, LADY1, LADY2, CREW, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_MOCK, F_ANGRY, F_FOCUS, F_SHEEP, F_CONTENT } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, wordsIn, KZ0, KZ1, RZ0, RZ1, SW_Y, HOOK_X, DOOR, cartX, pourX, lin, type W } from "./layout";
import type { Props } from "./set";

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
const YELL = wordsIn(538, 596), SEE = wordsIn(1504, 1584);
const KZ = (KZ0 + KZ1) / 2, RZ = (RZ0 + RZ1) / 2, SY = SW_Y;
/** the kid crouched on the slab, pulling the groover across it (hand z from zA to zB over f0..f1) */
const groover = (F: number, x: number, f0: number, f1: number, face: Face): { pose: Pose3; tool: V3 } => {
  const t = Math.PI, hips: V3 = [m2D(x + 0.05), 0.72, m2D(KZ1 + 0.3)], k = lin(F, f0, f1), z = KZ0 + 0.3 + (KZ1 - KZ0 - 0.6) * k;
  const hand: V3 = [m2D(x), m2D(0.06) + 0.1, m2D(z)];
  const pose: Pose3 = { hips, turn: t, lean: [0, 0.6], head: { tilt: 0.3 },
    footR: { p: local(hips, t, 0.34, -0.72, -0.25), heading: t - 0.3 }, footL: { p: local(hips, t, -0.34, -0.72, 0.05), heading: t + 0.3 },
    handR: hand, handL: local(hips, t, -0.35, 0.25, 0.55), kneePoleR: local([0, 0, 0], t, 0.4, 0, 1), kneePoleL: local([0, 0, 0], t, -0.4, 0, 1), face };
  return { pose, tool: [x, SW_Y + 0.03, z] };
};
/** a crew member troweling the wet ribbon (crouched, hand sweeping) */
const troweler = (F: number, x: number, z: number, seed: number, face: Face): Pose3 => {
  const t = 0, hips: V3 = [m2D(x), 0.8, m2D(z - 0.55)], sw = Math.sin(F * 0.2 + seed);
  return { hips, turn: t, lean: [0, 0.4], head: { tilt: 0.25 }, footR: { p: local(hips, t, 0.34, -0.8, -0.2), heading: t - 0.3 }, footL: { p: local(hips, t, -0.34, -0.8, 0.05), heading: t + 0.3 },
    handR: local(hips, t, 0.35 + 0.3 * sw, -0.55, 0.65), handL: local(hips, t, -0.4, 0.2, 0.5), kneePoleR: local([0, 0, 0], t, 0.4, 0, 1), kneePoleL: local([0, 0, 0], t, -0.4, 0, 1), face: { ...face, blink: blink(F, seed) } };
};

export function scene(F: number): { actors: Actor[]; props: Props } {
  const A: Actor[] = [], s = shotAt(F), pr: Props = {};
  const add = (id: string, style: Style3, pose: Pose3, y = 0) => A.push({ id, style, pose, dy: m2D(y) });
  const bossAt: XZ = [HOOK_X - 1.6, KZ - 0.1], kidStand: XZ = [HOOK_X - 0.2, KZ + 0.4];
  switch (s) {
    case 0: case 2: case 8: { const g = s === 8 ? groover(F, HOOK_X, 600, 660, { ...F_SMUG, blink: blinkAt(F, [630]) }) : groover(F, HOOK_X, 10, 80, { ...F_FOCUS, blink: blinkAt(F, [60]) });
      add("kid", KID, g.pose, SY); pr.tool = { p: g.tool, ry: 0 };
      if (s === 2) { [[8, CREW[0]], [11, CREW[1]], [14.5, CREW[2]]].forEach(([x, st], i) => add("c" + i, st as Style3, troweler(F, x as number, RZ, i, F_FOCUS), SY)); add("rv", RIVAL, watcher([10, RZ - 1.4], 0.2, F, 4, F_SMUG, "hips")); }
      break; }
    case 3: { const at: XZ = [0.4, -1.4], t = faceCam(at, F, 0.1), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.4, 1.0, 0.3);
      pr.sign = { p: W3([hR[0], hR[1] - 0.3, hR[2]]), ry: t }; add("mayor", MAYOR, stand({ at, turn: t, face: speak({ ...F_PROUD, blink: blinkAt(F, [280]) }, F, wordsIn(249, 342)), hRAt: hR, hL: [-0.6, 1.2, 0.4] }));
      [[-1.6, -0.6, CREW[0]], [2.2, -0.4, CREW[2]], [-0.8, 0.8, CREW[1]]].forEach(([x, z, st], i) => { const a: XZ = [x as number, z as number]; add("t" + i, st as Style3, watcher(a, towards(a, at), F, i + 3, F_FOCUS)); }); break; }
    case 4: { const t = faceCam(kidStand, F, 0.1), hips: V3 = [m2D(kidStand[0]), 1.21, m2D(kidStand[1])], hR = local(hips, t, 0.45, 0.9, 0.35); pr.tool = { p: W3(hR, SY), ry: t };
      add("kid", KID, stand({ at: kidStand, turn: t, face: { ...F_PROUD, blink: blinkAt(F, [370]) }, hRAt: hR, hL: [-0.55, 0.45, -0.05], head: { tilt: -0.1 } }), SY); break; }
    case 5: case 6: case 7: case 19: case 20: {
      const purple = s === 6 || s === 7, t = faceCam(bossAt, F, s === 20 ? 0.5 : 0.15);
      let pose: Pose3;
      if (s === 5) pose = stand({ at: bossAt, turn: towards(bossAt, [HOOK_X, KZ]), face: { ...F_SHOCK, blink: 0 }, hR: [0.5, 0.4, 0.1], hL: [-0.5, 0.4, 0.1], head: { tilt: 0.35 }, lean: [0, 0.15] });
      else if (s === 6) pose = stand({ at: bossAt, turn: t, face: { ...F_ANGRY, mouth: "line" }, hR: [0.55, 0.45, -0.05], hL: [-0.55, 0.45, -0.05], head: { tilt: 0.06 }, dy: 0.02 * Math.sin(F * 0.9) });
      else if (s === 7) { const p = lin(F, 540, 550); pose = stand({ at: bossAt, turn: t, face: speak(F_ANGRY, F, YELL), hR: mix3([0.5, 0.4, 0.1], [0.75, 2.0, 0.35], p), hL: mix3([-0.5, 0.4, 0.1], [-0.75, 2.0, 0.35], p), dy: 0.04 * Math.abs(Math.sin(F * 0.5)) }); }
      else if (s === 19) pose = laugher(bossAt, t, F, 2, 1.3);
      else pose = stand({ at: bossAt, turn: towards(bossAt, [HOOK_X, KZ]), face: speak(F_MOCK, F, SEE), hR: [0.95, 0.6, 0.6], hL: [-0.55, 0.45, -0.05], lean: [0, 0.08], head: { tilt: 0.15 } });
      add("boss", purple ? BOSS_PURPLE : BOSS, pose, SY);
      if (s >= 19) add("kid", KID, stand({ at: kidStand, turn: towards(kidStand, bossAt) + 0.4, face: { ...F_SMUG, blink: blinkAt(F, [1480, 1540]) }, hR: [-0.15, 0.95, 0.42], hL: [0.15, 0.9, 0.4] }), SY);
      else if (s >= 6) add("kid", KID, watcher(kidStand, towards(kidStand, bossAt), F, 5, F_SHEEP), SY);
      break; }
    case 9: case 10: { [[8, CREW[0]], [10.5, CREW[1]], [13, CREW[2]]].forEach(([x, st], i) => { const px = pourX(F), xx = s === 9 ? px - 1.0 - 1.7 * i : Math.min(x as number, 16 - 1.6 * i);
        if (s === 9) add("c" + i, st as Style3, troweler(F, xx, RZ, i, F_FOCUS), SY); else add("c" + i, st as Style3, laugher([xx, RZ - 0.6 + 0.3 * i], faceCam([xx, RZ - 0.6], F, 0), F, i, 0.8), SY); });
      const at: XZ = [8.8, RZ + 0.2]; add("rv", RIVAL, s === 9 ? watcher([pourX(F) + 1.2, RZ + 0.9], -1.9, F, 4, F_SMUG, "hips") : stand({ at, turn: faceCam(at, F, 0.1), face: { ...F_LAUGH, blink: 0 }, hR: [0.75, 2.0, 0.35], hL: [-0.75, 2.0, 0.35], dy: 0.04 * Math.abs(Math.sin(F * 0.4)) }), SY);
      break; }
    case 11: { add("l1", LADY1, walkPose(F, [-6.4, RZ - 0.4], [-2.2, RZ - 0.4], 818, 12, { ...F_CONTENT, blink: blinkAt(F, [850]) }), SY); add("l2", LADY2, walkPose(F, [-6.9, RZ + 0.5], [-2.7, RZ + 0.5], 822, 12, { ...F_GRIN, blink: blinkAt(F, [860]) }), SY); break; }
    case 12: { const x = cartX(F); pr.cartX = x; add("vendor", CREW[1], walkPose(F, [x - 1.5, KZ], [x - 1.4, KZ], F - 2, 2, { ...F_SHOCK, blink: 0 }, 1), SY);
      const ff = A[A.length - 1].pose; ff.hips = [m2D(x - 1.55), ff.hips[1], m2D(KZ)]; ff.handR = [m2D(x - 1.0), 2.1, m2D(KZ + 0.25)]; ff.handL = [m2D(x - 1.0), 2.1, m2D(KZ - 0.25)];
      ff.footR = { p: [m2D(x - 1.45 + 0.25 * Math.sin(F * 0.9)), 0, m2D(KZ + 0.15)], heading: Math.PI / 2 }; ff.footL = { p: [m2D(x - 1.45 - 0.25 * Math.sin(F * 0.9)), 0, m2D(KZ - 0.15)], heading: Math.PI / 2 }; ff.turn = Math.PI / 2; break; }
    case 13: { const at: XZ = [-16.3, RZ + 0.2], t = faceCam(at, F, 0.05), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.62, 0.55, 0.5), hL = local(hips, t, 0.02, 0.55, 0.5);
      pr.paper = { p: W3([(hR[0] + hL[0]) / 2 + 0.2 * Math.sin(t), hR[1] + 0.15, (hR[2] + hL[2]) / 2 + 0.2 * Math.cos(t)], SY), ry: t };
      add("reader", CREW[2], stand({ at, turn: t, face: F_LAUGH, hRAt: hR, hLAt: hL, dy: bounce(F, 1) }), SY); const b: XZ = [-17.4, RZ - 0.1]; add("lady", LADY1, laugher(b, faceCam(b, F, 0.4), F, 2, 1.1), SY); break; }
    case 14: { const walkers: [Style3, number, number, number][] = [[LADY1, 1, 0.3, 1093], [LADY2, 2.4, -0.4, 1097], [CREW[0], 4.5, 0.5, 1091], [MAYOR, 6, -0.3, 1100], [CREW[2], 8, 0.2, 1094], [LADY1, 9.6, -0.5, 1098]];
      walkers.forEach(([st, x, dz, f0], i) => add("w" + i, st, walkPose(F, [x, RZ + dz], [x + 2.6, RZ + dz], f0, 8, { ...F_GRIN, blink: blink(F, i) }), SY));
      add("kid", KID, watcher([6, KZ + 0.3], Math.PI * 0.95, F, 7, F_CONTENT, "crossed"), SY); break; }
    case 26: { const op = lin(F, 2022, 2040); pr.doorOpen = op; if (F >= 2030) add("mayor", MAYOR, walkPose(F, [DOOR[0], DOOR[1] - 0.2], [DOOR[0], DOOR[1] - 1.4], 2034, 6, { ...F_CONTENT, blink: 0 }), 0.3); break; }
  }
  A.forEach((x) => { x.pose.face = { ...x.pose.face, blush: x.style === KID ? 0.75 : 0.4, shades: x.style === RIVAL && F < 1500 ? true : undefined }; });
  void F_SHEEP; void F_ANGRY; void SY;
  return { actors: A, props: pr };
}
