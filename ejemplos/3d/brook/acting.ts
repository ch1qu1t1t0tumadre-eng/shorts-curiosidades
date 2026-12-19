// Brook · THE ACTING: who is in each shot, their pose (D units, characters' group), the height they stand at and the props they hold.
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, mix3, stepWalk, type StepPlan } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { EXPERT, BARNUM, DIRECTOR, CROWD, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_MOCK, F_ANGRY, F_FOCUS, F_SHEEP, F_SAD } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, wordsIn, PROM, BANK, STREET, OFFICE, STAIRS, trainX, lin, type W } from "./layout";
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
const MOCK = wordsIn(811, 899), YES = wordsIn(1187, 1273);
const Y3 = 3;   // street level (m)
/** a stream of walkers on the promenade between x0 and x1 (alternating directions) */
const promWalkers = (F: number, f0: number, x0: number, x1: number, n: number, seed: number, run = 0, faceOf: (i: number) => Face = () => F_GRIN) => {
  const out: { st: Style3; pose: Pose3 }[] = [];
  for (let i = 0; i < n; i++) { const dir = (i + seed) % 2 ? 1 : -1, z = [-1.4, -0.5, 0.45, 1.35][(i + seed) % 4], len = 2.4 + 1.2 * ((i * 7 + seed) % 3) + 2.4 * run;
    const xs = x0 + (x1 - x0) * ((i * 0.618 + seed * 0.13) % 1), a: XZ = [xs - dir * len / 2, z], b: XZ = [xs + dir * len / 2, z];
    out.push({ st: CROWD[(i + seed) % CROWD.length], pose: walkPose(F, a, b, f0 - (i * 3) % 9, run ? 9 : 8, { ...faceOf(i), blink: blink(F, i + seed) }, run) }); }
  return out;
};

export function scene(F: number): { actors: Actor[]; props: Props } {
  const A: Actor[] = [], s = shotAt(F), pr: Props = {};
  const add = (id: string, style: Style3, pose: Pose3, y = 0) => A.push({ id, style, pose, dy: m2D(y) });
  // Barnum leads the procession, walking ahead of the first animal
  if ((F < 124 || (F >= 1273 && F < 1826)) && s !== 15 && s !== 17 && s !== 20) {
    const x = trainX(0, F) + 3.4, n = 40; add("barnum", BARNUM, walkPose(F, [x - 0.3, 0.6], [x + 0.6, 0.6], F - 4, 3, { ...F_PROUD, blink: blink(F, 3) }), PROM); void n; }
  switch (s) {
    case 3: case 21: promWalkers(F, s === 3 ? 290 : 1826, s === 3 ? -34 : 22, s === 3 ? -12 : 42, 12, s, 0).forEach((w, i) => add("w" + i, w.st, w.pose, PROM)); break;
    case 4: { const at: XZ = [STAIRS + 0.1, 0.2], k = lin(F, 430, 450);
      add("trip", CROWD[2], stand({ at, turn: -Math.PI / 2, face: { ...F_SHOCK, blink: 0 }, lean: [0, 0.1 + 0.5 * k], hR: [0.5, 0.6 + 0.9 * k, 0.6], hL: [-0.5, 0.6 + 0.9 * k, 0.6], dy: -0.25 * k }), PROM);
      [[STAIRS + 1.4, -0.9], [STAIRS + 1.6, 0.9], [STAIRS + 2.6, 0.1], [STAIRS + 3.2, -1.2], [STAIRS + 3.4, 1.3]].forEach(([x, z], i) => { const a: XZ = [x, z]; add("c" + i, CROWD[(i + 3) % 8], watcher(a, -Math.PI / 2 + 0.2 * (i - 2), F, i + 2, F_FOCUS), PROM); }); break; }
    case 5: { const at: XZ = [STAIRS - 1.6, 0.3]; add("scream", CROWD[7], stand({ at, turn: faceCam(at, F, 0.1), face: { ...F_SHOCK, mouthOpen: 1.2, blink: 0 }, hR: [0.25, 1.95, 0.42], hL: [-0.25, 1.95, 0.42], head: { tilt: -0.15 }, dy: 0.02 * Math.sin(F * 1.7) }), PROM); break; }
    case 6: promWalkers(F, 503, STAIRS - 8, STAIRS + 8, 16, 1, 1, () => F_SHOCK).forEach((w, i) => add("p" + i, w.st, w.pose, PROM)); break;
    case 7: { const [x, z] = STREET, at: XZ = [x, z], t = faceCam(at, F, 0.05), hips: V3 = [m2D(x), 1.21, m2D(z)], hR = local(hips, t, 0.62, 0.55, 0.5), hL = local(hips, t, 0.02, 0.55, 0.5);
      pr.paper = { p: W3([(hR[0] + hL[0]) / 2 + 0.2 * Math.sin(t), hR[1] + 0.15, (hR[2] + hL[2]) / 2 + 0.2 * Math.cos(t)], Y3), ry: t };
      add("reader", CROWD[4], stand({ at, turn: t, face: { ...F_SHOCK, blink: blinkAt(F, [640]) }, hRAt: hR, hLAt: hL }), Y3);
      const b: XZ = [x - 1.1, z - 0.4], c: XZ = [x + 1.0, z - 0.6]; add("b", CROWD[1], watcher(b, towards(b, at), F, 4, F_SAD, "crossed"), Y3); add("c", CROWD[3], watcher(c, towards(c, at), F, 5, F_SHOCK), Y3); break; }
    case 9: case 10: { const [x, z] = STREET, at: XZ = [x - 2, z + 2], t = faceCam(at, F, s === 9 ? 0.4 : 0.1), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])];
      if (s === 9) { const hR = local(hips, t, 0.4, 1.0, 0.3); pr.sign = { p: W3([hR[0], hR[1] - 0.3, hR[2]], Y3 + 0.5), ry: t, text: 0 };
        add("expert", EXPERT, stand({ at, turn: t, face: speak(F_MOCK, F, wordsIn(753, 811)), hRAt: hR, hL: [-0.55, 1.5 + 0.3 * Math.abs(Math.sin(F * 0.3)), 0.3] }), Y3 + 0.5);
        [[x - 3.8, z + 4.2], [x - 1.0, z + 4.6], [x - 2.6, z + 5.4], [x + 0.2, z + 3.6]].forEach(([px, pz], i) => { const a: XZ = [px, pz]; add("l" + i, CROWD[i + 1], watcher(a, towards(a, at), F, i + 6, i % 2 ? F_SHOCK : F_FOCUS, i === 2 ? "crossed" : "down"), Y3); }); }
      else add("expert", EXPERT, stand({ at, turn: t, face: speak(F_MOCK, F, MOCK), hR: [0.75, 1.9 + 0.1 * Math.sin(F * 0.4), 0.35], hL: [-0.6, 1.2, 0.4], head: { tilt: -0.08 + 0.05 * Math.sin(F * 0.5) } }), Y3 + 0.5);
      break; }
    case 11: case 12: { const at: XZ = [-BANK - 24, 52], t = faceCam(at, F, 0.1), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])];
      if (s === 11) { const k = lin(F, 990, 1004); add("barnum", BARNUM, stand({ at, turn: t, face: { ...F_GRIN, blink: blinkAt(F, [940]) }, hR: mix3([0.5, 0.4, 0.1], [1.0, 1.9, 0.2], k), hL: mix3([-0.5, 0.4, 0.1], [-1.0, 1.9, 0.2], k), head: { tilt: -0.1 * k } }), Y3); }
      else { const hR = local(hips, t, 0.4, 1.0, 0.35); pr.sign = { p: W3([hR[0], hR[1] - 0.3, hR[2]], Y3), ry: t, text: 1 }; add("barnum", BARNUM, stand({ at, turn: t, face: { ...F_SMUG, blink: blinkAt(F, [1060]) }, hRAt: hR, hL: [-0.55, 0.45, -0.05] }), Y3); }
      break; }
    case 13: case 14: { const [ox, oz] = OFFICE, dAt: XZ = [ox, oz - 1.6], t = faceCam(dAt, F, s === 13 ? 0 : 0.5);
      if (s === 13) add("dir", DIRECTOR, stand({ at: dAt, turn: t, face: { ...F_ANGRY, mouth: "line", blink: blinkAt(F, [1150]) }, hR: [-0.15, 0.95, 0.42], hL: [0.15, 0.9, 0.4], head: { tilt: 0, turn: 0.25 * Math.sin(F * 0.5) } }));
      else { const bAt: XZ = [ox - 1.3, oz - 0.2], tb = towards(bAt, dAt), td = towards(dAt, bAt), mid: V3 = [m2D((dAt[0] + bAt[0]) / 2), 1.21 + 0.75, m2D((dAt[1] + bAt[1]) / 2)], shake = 0.08 * Math.sin(F * 0.9) * lin(F, 1215, 1225);
        add("dir", DIRECTOR, stand({ at: dAt, turn: td, face: speak(F_SHEEP, F, YES), hRAt: [mid[0], mid[1] + shake, mid[2]], hL: [-0.5, 0.4, 0.1], head: { tilt: 0.1 } }));
        add("barnum", BARNUM, stand({ at: bAt, turn: tb, face: { ...F_GRIN, blink: blinkAt(F, [1250]) }, hLAt: [mid[0], mid[1] + shake, mid[2]], hR: [0.55, 0.45, -0.05] })); }
      break; }
    case 17: [[-BANK - 9.5, 48.6], [-BANK - 8.2, 47.4], [-BANK - 10.6, 46.9], [-BANK - 6.6, 46.4], [-BANK - 8.9, 45.6], [-BANK - 11.4, 45.0], [-BANK - 5.4, 45.2], [-BANK - 7.4, 44.4]].forEach(([x, z], i) => {
      const a: XZ = [x, z], look = towards(a, [-60, 0]); add("s" + i, CROWD[i % 8], i % 3 === 0 ? stand({ at: a, turn: look, face: { ...F_SHOCK, blink: 0 }, hR: [0.4, 2.0, 0.5], hL: [-0.5, 0.4, 0.1], head: { tilt: -0.3 } }) : watcher(a, look, F, i + 9, F_FOCUS, i % 2 ? "crossed" : "down"), Y3); }); break;
    case 22: { add("expert", EXPERT, walkPose(F, [25.6, 0.5], [22.4, 0.5], 1912, 9, { ...F_SHEEP, blink: blinkAt(F, [1930]) }), PROM);
      promWalkers(F, 1906, 18, 30, 5, 2, 0).forEach((w, i) => { if (Math.abs(w.pose.hips[2] - m2D(0.5)) > 0.5) add("w" + i, w.st, w.pose, PROM); }); break; }
  }
  A.forEach((x) => { x.pose.face = { ...x.pose.face, blush: 0.4 }; });
  void F_LAUGH; void F_ANGRY;
  return { actors: A, props: pr };
}
