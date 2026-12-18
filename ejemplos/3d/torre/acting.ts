// Torre · THE ACTING: who is in each shot, their pose (D units, characters' group), the height they stand at and the props they hold.
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, mix3, stepWalk, type StepPlan } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { ENG, CRITIC, ART1, ART2, ART3, ART4, RIV1, RIV2, RIV3, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_MOCK, F_ANGRY, F_FOCUS, F_CONTENT, F_CHEW } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, wordsIn, RX, BOARD, GIRDER, P2, lin, type W } from "./layout";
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
const walkPose = (F: number, a: XZ, b: XZ, f0: number, n: number, face: Face): Pose3 => {
  const A = D2(a), B = D2(b), head = towards(A, B), L = (Math.hypot(B[0] - A[0], B[1] - A[1]) - 0.07) / (n - 1);
  const plan: StepPlan = { f0, origin: A, heading: head, L, width: 0.2, steps: n, height: 1.21, drop: 0.1 };
  const w = stepWalk(plan, F), hips = w.hips, sw = 0.3 * w.forwardR;
  return { hips, turn: head, lean: [0, 0.04], footR: w.footR, footL: w.footL, handR: local(hips, head, 0.5, 0.32, 0.1 - sw), handL: local(hips, head, -0.5, 0.32, 0.1 + sw), head: { tilt: 0.02 },
    kneePoleR: local([0, 0, 0], head, 0.2, 0, 1), kneePoleL: local([0, 0, 0], head, -0.2, 0, 1), face };
};
/** the riveter crouched on the girder, swinging the hammer down on the rivets (period T) */
const riveter = (x: number, f: number, seed: number, face: Face, T = 16): { pose: Pose3; hammer: V3; ang: number; ry: number } => {
  const gz = GIRDER[2], t = 0, hips: V3 = [m2D(x), 0.78, m2D(gz) - 0.12], ph = ((f + seed * 5) % T) / T;
  const up = ph < 0.62 ? Math.sin((ph / 0.62) * Math.PI / 2) : 1 - (ph - 0.62) / 0.13 > 0 ? 1 - (ph - 0.62) / 0.13 : 0;
  const hR = local(hips, t, 0.28, 0.25 + 0.95 * up, 0.55 - 0.15 * up), ang = -0.7 * up + 1.0 * (1 - up);
  const pose: Pose3 = { hips, turn: t, lean: [0, 0.38], head: { tilt: 0.22 },
    footR: { p: local(hips, t, 0.34, -0.78, 0.25), heading: t - 0.3 }, footL: { p: local(hips, t, -0.34, -0.78, 0.05), heading: t + 0.3 },
    handR: hR, handL: local(hips, t, -0.3, 0.2, 0.62), kneePoleR: local([0, 0, 0], t, 0.4, 0, 1), kneePoleL: local([0, 0, 0], t, -0.4, 0, 1), face: { ...face, blink: blink(f, seed) } };
  return { pose, hammer: W3(hR), ang, ry: t };
};
/** sitting at the restaurant table (facing +z), eating: the fork goes plate → mouth */
const diner = (f: number, face: Face, eat = true): { pose: Pose3; fork: V3 } => {
  const x = RX[0], z = RX[1] - 3.55, t = 0, hips: V3 = [m2D(x), 0.98, m2D(z) + 0.05];
  const ph = ((f - 1700) % 46) / 46, up = !eat ? 0.15 : ph < 0.35 ? Math.sin((ph / 0.35) * Math.PI / 2) : ph < 0.55 ? 1 : 1 - (ph - 0.55) / 0.45;
  const hR = local(hips, t, 0.22, 0.42 + 0.72 * up, 0.62 - 0.2 * up);
  const chew = eat && ph > 0.5 ? Math.abs(Math.sin(f * 0.6)) : 0;
  const pose: Pose3 = { hips, turn: t, lean: [0, 0.06], head: { tilt: -0.04 + 0.06 * up },
    footR: { p: local(hips, t, 0.24, -0.96, 0.45), heading: t - 0.15 }, footL: { p: local(hips, t, -0.24, -0.96, 0.42), heading: t + 0.15 },
    handR: hR, handL: local(hips, t, -0.42, 0.4, 0.62), kneePoleR: local([0, 0, 0], t, 0.2, 0, 1), kneePoleL: local([0, 0, 0], t, -0.2, 0, 1),
    face: chew > 0.5 ? { ...face, mouth: "o", mouthOpen: 0.3 } : face };
  return { pose, fork: W3(hR) };
};
const LADDER = wordsIn(564, 657), RANT = wordsIn(280, 346);

export function scene(F: number): { actors: Actor[]; props: Props } {
  const A: Actor[] = [], s = shotAt(F), pr: Props = {};
  const add = (id: string, style: Style3, pose: Pose3, y = 0) => A.push({ id, style, pose, dy: m2D(y) });
  const GY = GIRDER[1];
  switch (s) {
    case 0: case 1: { const at: XZ = [0.4, 126];
      if (s === 0) add("eng", ENG, stand({ at, turn: faceCam(at, F, 0.15), face: { ...F_PROUD, blink: blinkAt(F, [30]) }, hR: [0.55, 0.45, -0.05], hL: [-0.55, 0.45, -0.05], lean: [0, -0.06], head: { tilt: -0.08 } }));
      else add("eng", ENG, stand({ at, turn: Math.PI + 0.1, face: F_PROUD, hR: [0.55, 0.45, -0.05], hL: [-0.55, 0.45, -0.05], head: { tilt: -0.35 } }));
      break; }
    case 4: case 5: { const crowd: [number, number, Style3][] = [[-0.2, 40.6, CRITIC], [1.3, 40.0, ART1], [-1.5, 39.8, ART2], [0.6, 38.9, ART3], [-0.9, 38.6, ART4], [2.2, 38.8, ART2], [-2.4, 38.4, ART3], [1.6, 37.6, ART4]];
      crowd.forEach(([x, z, st], i) => { const at: XZ = [x, z], t = faceCam(at, F, 0);
        if (i === 0) add("critic", CRITIC, s === 5 ? stand({ at, turn: t, face: speak(F_ANGRY, F, RANT), hR: [0.5, 1.5 + 0.3 * Math.abs(Math.sin(F * 0.3)), 0.4], hL: [-0.55, 0.45, -0.05], head: { tilt: -0.06 + 0.04 * Math.sin(F * 0.5) } }) : protester(at, t, F, 0));
        else if (i === 1) { const hips: V3 = [m2D(x), 1.21, m2D(z)], hR = local(hips, t, 0.3, 1.6, 0.3), hL = local(hips, t, -0.3, 1.5, 0.3);
          pr.sign = { p: W3([(hR[0] + hL[0]) / 2, hR[1] - 1.0 + 0.1 * Math.abs(Math.sin(F * 0.3)), (hR[2] + hL[2]) / 2]), ry: t };
          add("a" + i, st, stand({ at, turn: t, face: { ...F_ANGRY, blink: 0 }, hRAt: hR, hLAt: hL, dy: 0.04 * Math.abs(Math.sin(F * 0.3)) })); }
        else add("a" + i, st, protester(at, t, F, i, i % 2 ? F_ANGRY : F_MOCK)); });
      break; }
    case 7: { const at: XZ = [-3.6, 27.9], t = faceCam(at, F, 0.05), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.62, 0.55, 0.5), hL = local(hips, t, 0.02, 0.55, 0.5);
      pr.paper = { p: W3([(hR[0] + hL[0]) / 2 + 0.2 * Math.sin(t), hR[1] + 0.15, (hR[2] + hL[2]) / 2 + 0.2 * Math.cos(t)]), ry: t };
      add("a2", ART2, stand({ at, turn: t, face: F_LAUGH, hRAt: hR, hLAt: hL, dy: bounce(F, 1) }));
      const b: XZ = [-4.6, 27.5]; add("critic", CRITIC, laugher(b, faceCam(b, F, 0.4), F, 2, 1.2)); break; }
    case 8: case 9: { const speaker = s === 9;
      const r1 = riveter(-1.0, F, 1, F_LAUGH); add("r1", RIV1, r1.pose, GY);
      const at2: XZ = [0.4, GIRDER[2] - 0.05]; add("r2", RIV2, speaker ? stand({ at: at2, turn: faceCam(at2, F, -0.2), face: speak(F_MOCK, F, LADDER), hR: [0.75, 1.9, 0.35], hL: [-0.55, 0.45, -0.05], head: { tilt: -0.1 } }) : laugher(at2, faceCam(at2, F, 0), F, 3, 1), GY);
      const at3: XZ = [1.8, GIRDER[2] - 0.05]; add("r3", RIV3, laugher(at3, faceCam(at3, F, -0.3), F, 4, speaker ? 1.2 : 0.8), GY);
      if (!speaker) { pr.hammer = [r1.hammer[0], r1.hammer[1] + GY, r1.hammer[2]]; pr.hammerAng = r1.ang; pr.hammerRy = r1.ry; }
      else { const h = r1.pose.handR; pr.hammer = W3([h[0], h[1], h[2]], GY); pr.hammerAng = 1.2; pr.hammerRy = 0; r1.pose.face = { ...F_LAUGH, blink: 0 }; }
      break; }
    case 14: { const r1 = riveter(-0.6, F, 1, F_FOCUS, 12); add("r1", RIV1, r1.pose, GY); pr.hammer = [r1.hammer[0], r1.hammer[1] + GY, r1.hammer[2]]; pr.hammerAng = r1.ang; pr.hammerRy = r1.ry; break; }
    case 10: case 11: { const at: XZ = [-2.6, 67.8], t = faceCam(at, F, 0.1);
      if (s === 10) add("eng", ENG, stand({ at, turn: t, face: { ...F_FOCUS, blink: blinkAt(F, [690]) }, hR: [0.2, 1.38, 0.42], hL: [-0.15, 0.95, 0.42], head: { tilt: 0.05, turn: -0.1 } }));
      else { const k = lin(F, 744, 752); add("eng", ENG, stand({ at, turn: t, face: { ...F_FOCUS, eyes: "O", blink: 0 }, hR: mix3([0.5, 0.4, 0.1], [0.4, 2.25, 0.25], k), hL: [-0.5, 0.4, 0.1], head: { tilt: -0.22 * k, turn: -0.25 * k } })); }
      break; }
    case 16: case 17: { const at: XZ = [BOARD[0] - 1.6, BOARD[1] + 0.2], t = faceCam(at, F, s === 16 ? 0.3 : -0.2);
      if (s === 16) { const k = lin(F, 1092, 1100); add("eng", ENG, stand({ at, turn: t, face: F < 1151 ? { ...F_SMUG, blink: blinkAt(F, [1110]) } : F_SHOCK, hR: [0.5, 0.4, 0.1], hL: mix3([-0.5, 0.4, 0.1], [-0.9, 1.2, -0.2], k), head: { tilt: -0.05, turn: 0.3 } })); }
      else add("eng", ENG, stand({ at, turn: t, face: { ...F_GRIN, blink: blinkAt(F, [1230]) }, hR: mix3([0.5, 0.4, 0.1], [0.95, 1.25, 0.25], lin(F, 1190, 1198)), hL: [-0.55, 0.45, -0.05], head: { tilt: -0.08, turn: -0.3 } }));
      break; }
    case 19: { const at: XZ = [0, 8.8], k = 0.5 + 0.5 * Math.sin(F * 0.4);
      add("eng", ENG, stand({ at, turn: faceCam(at, F, 0.1), face: { ...F_SMUG, blink: blinkAt(F, [1350]) }, hR: [0.3, 2.05, 0.15], hL: [-0.55, 0.45 + 0.03 * k, -0.05], head: { tilt: -0.05, turn: 0.04 * Math.sin(F * 0.3) } }), P2 + 1.1); break; }
    case 24: { const at: XZ = [-8.4, 91.2]; add("critic", CRITIC, watcher(at, faceCam(at, F, 0.2), F, 7, F_SMUG, "crossed")); break; }
    case 25: add("critic", CRITIC, walkPose(F, [-8.2, 87.6], [-8.0, 85.4], 1679, 6, { ...F_SMUG, blink: blinkAt(F, [1700]) })); break;
    case 26: case 28: { const d = diner(F, s === 28 ? F_CONTENT : F_CHEW, s === 26 || F < 1890); add("critic", CRITIC, d.pose); pr.fork = d.fork; break; }
    case 27: { const d = diner(F, F_CONTENT, false); d.pose.head = { tilt: -0.05, turn: 0.55 }; add("critic", CRITIC, d.pose); pr.fork = d.fork; break; }
  }
  A.forEach((x) => { x.pose.face = { ...x.pose.face, blush: x.style === CRITIC ? 0.55 : 0.35 }; });
  void F_SHOCK; void F_GRIN;
  return { actors: A, props: pr };
}
