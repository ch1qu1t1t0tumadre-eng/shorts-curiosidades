// Puente · THE ACTING: who is in each shot and their pose, as a pure function of the frame (D units, characters' group).
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, ramp, mix3, stepWalk, type StepPlan } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { ENG, SAL, C1, C2, C3, BOSS, WALKER, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_SCARED, F_ANGRY, F_GRIM, F_TEACH, F_DIZZY, F_SHEEP } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, FRAMES, wordsIn, COL1, COL2, CIRCUS, WIRE_Y, NET, type W } from "./layout";
import { netY, type Dip } from "./set";

type XZ = [number, number];
export type Actor = { id: string; style: Style3; pose: Pose3 };
const D2 = (p: XZ): XZ => [m2D(p[0]), m2D(p[1])];
const gest = (f: number, f0: number, a: number, h: number, b: number) => ramp(f, f0 - a, f0) * (1 - ramp(f, h, h + b));
const towards = (p: XZ, q: XZ) => Math.atan2(q[0] - p[0], q[1] - p[1]);
/** the camera in the middle of the current shot (m) */
const camMid = (F: number): XZ => { const i = shotAt(F), s = SHOTS[i]; return [(s.p0[0] + s.p1[0]) / 2, (s.p0[2] + s.p1[2]) / 2]; };
const faceCam = (at: XZ, F: number, off = 0) => towards(at, camMid(F)) + off;
const speak = (base: Face, f: number, words: W[]): Face => { const s = talk(f, words); return s.talking ? { ...base, mouth: "talk", talk: s.mouth } : base; };
const laughBounce = (f: number, seed = 0) => [0, 1, 2, 1][Math.floor((f + seed * 3) / 5) % 4] * 0.03;

/** a standing character at `at` (m); hands relative to the hips (right, up, front) or absolute (D) */
type St = { at: XZ; turn: number; face: Face; hR?: V3; hL?: V3; hRAt?: V3; hLAt?: V3; lean?: [number, number]; head?: Pose3["head"]; weight?: 1 | -1; dy?: number };
const stand = (o: St): Pose3 => {
  const p = stance({ at: D2(o.at), turn: o.turn, weight: o.weight ?? 1, open: 0.06, lean: o.lean, head: o.head, handR: o.hR ?? [0.5, 0.33, 0.1], handL: o.hL ?? [-0.5, 0.33, 0.1], handRAt: o.hRAt, handLAt: o.hLAt, face: o.face });
  if (o.dy) p.hips = [p.hips[0], p.hips[1] + o.dy, p.hips[2]];
  return p;
};
/** laughing: bouncing, one hand on the belly, head back */
const laugher = (at: XZ, turn: number, f: number, seed: number, big = 1): Pose3 => stand({ at, turn, face: { ...F_LAUGH, blink: 0 }, dy: big * laughBounce(f, seed), weight: seed % 2 ? 1 : -1,
  hR: [0.25, 0.55 + 0.05 * Math.sin(f * 0.8 + seed), 0.35], hL: [-0.55, 0.9 + 0.3 * big * (0.5 + 0.5 * Math.sin(f * 0.6 + seed)), 0.25], head: { tilt: -0.12 * big, turn: 0.1 * Math.sin(f * 0.2 + seed) } });
/** cheering: both arms up */
const cheer = (at: XZ, turn: number, f: number, seed: number): Pose3 => stand({ at, turn, face: { ...F_LAUGH }, dy: 1.5 * laughBounce(f, seed),
  hR: [0.45, 2.1 + 0.15 * Math.sin(f * 0.5 + seed), 0.2], hL: [-0.45, 2.1 + 0.15 * Math.sin(f * 0.5 + seed + 1), 0.2], head: { tilt: -0.08 } });
/** walking from a to b (m), starting at f0; speed > 1 = hurried */
const walker = (a: XZ, b: XZ, f0: number, steps: number, f: number, face: Face, speed = 1, arms: "swing" | "pockets" = "swing"): Pose3 => {
  const A = D2(a), Bq = D2(b), head = towards(A, Bq), L = (Math.hypot(Bq[0] - A[0], Bq[1] - A[1]) - 0.07) / (steps - 1);
  const plan: StepPlan = { f0, origin: A, heading: head, L, width: 0.2, steps, height: 1.21, drop: 0.1 };
  const w = stepWalk(plan, f0 + (f - f0) * speed), hips = w.hips, sw = 0.3 * w.forwardR * (speed > 1.4 ? 1.6 : 1);
  const hR = arms === "pockets" ? local(hips, head, 0.43, 0.22, -0.02) : local(hips, head, 0.5, 0.32 + (speed > 1.4 ? 0.25 : 0), 0.1 - sw);
  const hL = arms === "pockets" ? local(hips, head, -0.43, 0.22, -0.02) : local(hips, head, -0.5, 0.32 + (speed > 1.4 ? 0.25 : 0), 0.1 + sw);
  return { hips, turn: head, lean: [0, 0], footR: w.footR, footL: w.footL, handR: hR, handL: hL, head: { tilt: arms === "pockets" ? -0.08 : 0 },
    kneePoleR: local([0, 0, 0], head, 0.2, 0, 1), kneePoleL: local([0, 0, 0], head, -0.2, 0, 1), face: { ...face, blink: blinkAt(f, [f0 + 20]) } };
};
/** airborne (falling, jumping, bouncing): hips at a free point (D), limbs spread by k, arms up by up */
const air = (hips: V3, turn: number, face: Face, k = 1, up = 1, f = 0): Pose3 => {
  const fl = 0.2 * Math.sin(f * 0.9) * k;
  return { hips, turn, lean: [0, 0], footR: { p: local(hips, turn, 0.28 + 0.15 * k, -1.05 + 0.25 * k + fl, 0.15), heading: turn - 0.4 }, footL: { p: local(hips, turn, -0.28 - 0.15 * k, -1.05 + 0.25 * k - fl, 0.15), heading: turn + 0.4 },
    handR: local(hips, turn, 0.6 + 0.3 * k, 0.6 + 1.4 * up + fl, 0.2), handL: local(hips, turn, -0.6 - 0.3 * k, 0.6 + 1.4 * up - fl, 0.2), head: { tilt: 0.05 },
    kneePoleR: local([0, 0, 0], turn, 0.4, 0, 1), kneePoleL: local([0, 0, 0], turn, -0.4, 0, 1), face };
};

// ---------- fixed spots (m) ----------
const CREW_A: XZ = [-6.0, 0.55], CREW_B: XZ = [-5.2, -0.5], CREW_C: XZ = [-6.9, -0.45], SAL_A: XZ = [-4.6, 0.95];
const EDGE: XZ = [3.4, 0.9], NET_GRAB: V3 = [6.6, 0, 2.6];
const SAL_END: XZ = [3.2, 0.5], SAL_OFF: XZ = [4.35, 0.5], SAL_LAND: XZ = [4.9, 0.55];
const DIVE_FROM: XZ = [3.6, -0.7], DIVE_TO: XZ = [5.7, -0.8];
const FALLERS: { st: Style3; x: number; z: number; f: number }[] = [
  { st: C1, x: -1.0, z: -0.5, f: 1592 }, { st: C2, x: -6.5, z: 0.8, f: 1603 }, { st: C3, x: 1.8, z: 1.2, f: 1612 }, { st: BOSS, x: -10.5, z: -0.6, f: 1622 }];

/** the net dips (landings), used by the scene for the net and by the actors to ride it */
export const DIPS: Dip[] = [
  { x: DIVE_TO[0], z: DIVE_TO[1], f: 1074 }, { x: SAL_LAND[0], z: SAL_LAND[1], f: 1550, k: 1.4 },
  ...FALLERS.map((q) => ({ x: q.x, z: q.z, f: q.f + 10 }))];
const onNet = (x: number, z: number, F: number) => m2D(netY(x, z, DIPS, F));

/** Sal's fall (m): steps back off the end, hangs in the air (cartoon), drops into the net, bounces */
const salFall = (F: number): Pose3 => {
  if (F < 1465) { // stepping back, then frozen in the air looking down
    const back = ramp(F, 1428, 1450), x = SAL_END[0] + (SAL_OFF[0] - SAL_END[0]) * back;
    const hips: V3 = [m2D(x), 1.21, m2D(SAL_END[1])], t = -Math.PI / 2 + 0.6;
    if (F < 1450) return stand({ at: [x, SAL_END[1]], turn: t, face: F >= 1400 ? F_SHOCK : F_SMUG, hR: [0.6, 1.0, 0.3], hL: [-0.6, 1.0, 0.3], lean: [0.1 * back, 0] });
    return air(hips, t, { ...F_SHOCK, eyes: "O" }, 0.2, 0.3, F);
  }
  const k = ramp(F, 1465, 1550), x = SAL_OFF[0] + (SAL_LAND[0] - SAL_OFF[0]) * k, y = 1.21 + (onNet(x, SAL_LAND[1], F) + 0.9 - 1.21) * k * k;
  if (F < 1550) return air([m2D(x), y, m2D(SAL_LAND[1])], -0.4, F_SHOCK, 1, 1, F);
  const b = F - 1550, bounce = 2.4 * Math.abs(Math.sin(b * 0.16)) * Math.exp(-b / 22);
  return air([m2D(SAL_LAND[0]), onNet(SAL_LAND[0], SAL_LAND[1], F) + 0.75 + bounce, m2D(SAL_LAND[1])], -0.4, b < 30 ? F_SHOCK : F_DIZZY, 0.8, 0.6, F);
};

const BOSS_LINE: W[] = [{ t: "next", f0: 1112, f1: 1120 }, { t: "one's", f0: 1121, f1: 1130 }, { t: "fired", f0: 1132, f1: 1146 }];
const C1_LINE = wordsIn(159, 234), SAL_LINE = wordsIn(773, 818);

export type Props = { hammer?: V3 | null; hammerAng?: number; rope?: [V3, V3] | null; fish?: V3 | null; sparkAt?: V3 | null; beamSwing: number; beamOn?: boolean };
const W3 = (p: V3): V3 => [p[0] * D_SCALE, p[1] * D_SCALE, p[2] * D_SCALE];

export function scene(F: number): { actors: Actor[]; props: Props } {
  const A: Actor[] = [], s = shotAt(F), pr: Props = { beamSwing: 0, beamOn: [1, 13, 23, 24].includes(shotAt(F)) }, add = (id: string, style: Style3, pose: Pose3) => A.push({ id, style, pose });
  pr.beamSwing = F >= 1380 && F < 1480 ? Math.sin(Math.PI * ramp(F, 1380, 1400)) * (1 - ramp(F, 1430, 1480)) + ramp(F, 1385, 1393) * (1 - ramp(F, 1400, 1440)) : 0;
  switch (s) {
    case 0: case 1: { // the man on the edge holding the net's corner rope
      const t = faceCam(EDGE, F, 0.5), p = stand({ at: EDGE, turn: t, face: { ...F_PROUD, blink: blinkAt(F, [30]) }, hR: [0.35, 0.75, 0.55], hL: [-0.1, 0.8, 0.55], head: { tilt: 0.12 } });
      add("eng", ENG, p); const h = p.handR; pr.rope = [W3(h), [NET_GRAB[0], netY(NET_GRAB[0], NET_GRAB[2], DIPS, F), NET_GRAB[2]]];
      if (s === 1) { add("c1", C1, laugher(CREW_A, faceCam(CREW_A, F), F, 0, 0.4)); add("c2", C2, stand({ at: CREW_B, turn: 1.2, face: F_SMUG })); }
      break; }
    case 2: case 3: {
      const talking = s === 3;
      add("c1", C1, talking ? stand({ at: CREW_A, turn: faceCam(CREW_A, F, 0.35), face: speak(F_SMUG, F, C1_LINE), dy: laughBounce(F, 1) * 0.5,
        hR: mix3([0.5, 0.33, 0.1], [1.1, 1.3, 0.6], gest(F, 183, 4, 225, 6)), hL: [-0.45, 0.6, 0.3], head: { tilt: -0.06, turn: 0.15 } }) : laugher(CREW_A, faceCam(CREW_A, F), F, 0, 1));
      add("c2", C2, laugher(CREW_B, faceCam(CREW_B, F, -0.3), F, 1, F >= 199 ? 1.3 : 1));
      add("c3", C3, laugher(CREW_C, faceCam(CREW_C, F, 0.4), F, 2, 0.8));
      add("sal", SAL, laugher(SAL_A, faceCam(SAL_A, F, -0.2), F, 3, 1.4));
      break; }
    case 4: { add("boss", BOSS, stand({ at: [-11.1, 0.15], turn: faceCam([-11.1, 0.15], F, -0.6), face: F_GRIM, hL: [-0.9, 1.4, 0.6], head: { turn: -0.4 } })); break; }
    case 7: { // the boss chalks the tally marks
      const at: XZ = [-11.05, 0.1], wr = 0.08 * Math.sin(F * 1.4);
      add("boss", BOSS, stand({ at, turn: faceCam(at, F, -0.9), face: { ...F_GRIM, blink: blinkAt(F, [470]) }, hR: [0.75 + wr, 1.55 + wr, 0.45], head: { turn: -0.5 } })); break; }
    case 8: { // the man with $130,000 of rope; the boss's jaw drops
      const at: XZ = [-8.4, 0.25]; add("eng", ENG, stand({ at, turn: faceCam(at, F, 0.3), face: F >= 523 ? F_PROUD : F_GRIN, hL: [-0.6, 0.5, 0.35], hR: mix3([0.5, 0.33, 0.1], [0.9, 1.6, 0.3], gest(F, 584, 4, 604, 4)) }));
      const bt: XZ = [-9.9, -0.45]; add("boss", BOSS, stand({ at: bt, turn: faceCam(bt, F, -0.2), face: F >= 562 ? F_SHOCK : F_GRIM, hR: F >= 562 ? [0.45, 1.9, 0.3] : [0.5, 0.33, 0.1], hL: F >= 562 ? [-0.45, 1.9, 0.3] : [-0.5, 0.33, 0.1], dy: F >= 562 ? 0.05 * gest(F, 565, 2, 580, 8) : 0 }));
      break; }
    case 9: { add("sal", SAL, laugher(SAL_A, faceCam(SAL_A, F, -0.1), F, 3, 1.6)); add("c1", C1, laugher([-5.6, 0.1], faceCam([-5.6, 0.1], F, 0.3), F, 0, 0.6)); add("c2", C2, laugher([-3.9, -0.1], faceCam([-3.9, -0.1], F, -0.4), F, 1, 0.6)); break; }
    case 10: case 17: { // riveting at column 1 (Sal; then C3 riveting faster)
      const at: XZ = [0.05, 1.0], t = towards(D2(at), D2(COL1)), speed = s === 17 ? 2.2 : 1, ph = Math.sin(F * 0.45 * speed);
      const hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hit = local(hips, t, 0.2, 1.9 + 0.35 * ph, 0.85 - 0.1 * ph);
      add(s === 10 ? "sal" : "c3", s === 10 ? SAL : C3, stand({ at, turn: t, face: s === 10 ? F_SMUG : F_GRIN, hRAt: hit, hLAt: local(hips, t, -0.3, 1.7, 0.8), head: { turn: 0.35 } }));
      pr.hammer = W3(hit); pr.hammerAng = -0.6 + 0.7 * ph; if (ph < -0.6) pr.sparkAt = [COL1[0] - 0.1, 1.2, COL1[1] - 0.05];
      break; }
    case 11: add("sal", SAL, walker([-1.0, 1.6], [2.6, 1.6], 706, 6, F, F_SMUG, 1, "pockets")); break;
    case 12: { const at: XZ = [2.6, 1.5]; add("sal", SAL, stand({ at, turn: faceCam(at, F, 0.2), face: speak(F_SMUG, F, SAL_LINE), hRAt: local([m2D(at[0]), 1.21, m2D(at[1])], faceCam(at, F, 0.2), 0.43, 0.22, -0.02), hLAt: local([m2D(at[0]), 1.21, m2D(at[1])], faceCam(at, F, 0.2), -0.43, 0.22, -0.02), head: { tilt: -0.1 } })); break; }
    case 13: { add("c1", C1, walker([-7, 0.6], [-3, 0.6], 818, 5, F, F_GRIN)); add("c2", C2, stand({ at: CREW_B, turn: 1.0, face: F_GRIN })); add("c3", C3, stand({ at: [-1.2, -0.8], turn: -1.2, face: F_GRIN })); add("sal", SAL, stand({ at: [2.4, 1.5], turn: -1.4, face: F_SMUG })); break; }
    case 14: { add("c1", C1, walker([-10, 0.5], [-4, 0.5], 871, 7, F, F_GRIN, 1.8)); add("c2", C2, walker([-3.5, -0.6], [-9, -0.6], 875, 7, F, F_PROUD, 1.8)); break; }
    case 15: { // hugging the column, then letting go
      const at: XZ = [-1.6, 0.95], t = towards(D2(at), D2(COL2)), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], let_ = ramp(F, 944, 952);
      const hugR = local(hips, t, 0.28, 1.5, 0.95), hugL = local(hips, t, -0.28, 1.5, 0.95);
      const freeR = local(hips, t + 2.6, 0.8, 1.7, 0.3), freeL = local(hips, t + 2.6, -0.5, 0.35, 0.1);
      const p = stand({ at, turn: t + 2.6 * let_, face: let_ > 0.5 ? F_GRIN : { ...F_SCARED, blink: 0 }, hRAt: mix3(hugR, freeR, let_), hLAt: mix3(hugL, freeL, let_), lean: [0, 0], dy: -0.03 * Math.sin(F * 2.3) * (1 - let_) });
      add("c2", C2, p); break; }
    case 16: add("c1", C1, walker([-2.6, -1.6], [2.9, -1.6], 963, 8, F, F_LAUGH, 2.3)); break;
    case 18: { // the dive into the net for fun
      const t0 = 1059, t1 = 1074; let p: Pose3;
      if (F < t0) p = stand({ at: DIVE_FROM, turn: Math.PI / 2 - 0.3, face: F_LAUGH, hR: [0.5, 1.6, 0.4], hL: [-0.5, 1.6, 0.4], dy: -0.15 * ramp(F, t0 - 8, t0) });
      else if (F < t1) { const k = (F - t0) / (t1 - t0), x = DIVE_FROM[0] + (DIVE_TO[0] - DIVE_FROM[0]) * k, z = DIVE_FROM[1] + (DIVE_TO[1] - DIVE_FROM[1]) * k;
        const y = 1.21 + 1.2 * Math.sin(Math.PI * k) * 0.6 + (onNet(DIVE_TO[0], DIVE_TO[1], F) + 0.75 - 1.21) * k * k; p = air([m2D(x), y, m2D(z)], Math.PI / 2 - 0.3, F_LAUGH, 0.6, 1, F); }
      else { const b = F - t1, bounce = 1.8 * Math.abs(Math.sin(b * 0.18)) * Math.exp(-b / 20); p = air([m2D(DIVE_TO[0]), onNet(DIVE_TO[0], DIVE_TO[1], F) + 0.75 + bounce, m2D(DIVE_TO[1])], 0.4, F_LAUGH, 1, 1, F); }
      add("c1", C1, p); add("c2", C2, cheer([3.0, 0.5], faceCam([3.0, 0.5], F, 0.6), F, 1)); add("c3", C3, cheer([2.4, -0.3], faceCam([2.4, -0.3], F, 0.4), F, 2)); break; }
    case 19: { const at: XZ = [2.4, 0.3], t = faceCam(at, F, 0.25), p = gest(F, 1110, 3, 1148, 4);
      add("boss", BOSS, stand({ at, turn: t, face: speak(F_ANGRY, F, BOSS_LINE), hR: mix3([0.55, 0.4, 0.1], [1.2, 1.2, 0.7], p), hL: [-0.55, 0.45, 0.05], lean: [0, 0.06 * p], head: { tilt: 0.06 * Math.sin(F * 0.9) * p } })); break; }
    case 20: { const at: XZ = [-11.05, 0.05], t = faceCam(at, F, -0.5), pt = gest(F, 1170, 3, 1190, 4) + gest(F, 1196, 3, 1214, 4);
      add("eng", ENG, stand({ at, turn: t, face: speak(F_TEACH, F, []), hR: mix3([0.5, 0.33, 0.1], [0.9, 1.8, 0.4], pt), hL: [-0.6, 0.9, 0.4], head: { turn: -0.3 * pt } })); break; }
    case 21: case 22: { // the tightrope walker
      const crawl = s === 22, x = crawl ? 0.1 + 0.05 * Math.sin(F * 0.2) : -0.7 + 1.2 * ramp(F, 1216, 1284), base: V3 = [m2D(CIRCUS[0] + x), m2D(WIRE_Y), 0];
      if (!crawl) { const kick = Math.sin(F * 0.35), hips: V3 = [base[0], base[1] + 1.21 + 0.06 * Math.abs(kick), 0], t = 0.35;
        add("walker", WALKER, { hips, turn: t, lean: [0.04 * kick, 0], footR: { p: [base[0] + 0.12, base[1] + 0.03 + Math.max(0, kick) * 0.5, 0.25 * Math.max(0, kick)], heading: t }, footL: { p: [base[0] - 0.12, base[1] + 0.03 + Math.max(0, -kick) * 0.5, 0.25 * Math.max(0, -kick)], heading: t },
          handR: local(hips, t, 1.0, 1.9 + 0.3 * kick, 0.1), handL: local(hips, t, -1.0, 1.9 - 0.3 * kick, 0.1), head: { tilt: 0.1 * kick }, kneePoleR: [0.3, 0, 1], kneePoleL: [-0.3, 0, 1], face: F_LAUGH }); }
      else { const hips: V3 = [base[0] - 0.4, base[1] + 0.75, 0], t = Math.PI / 2, sh = 0.04 * Math.sin(F * 2.1);
        add("walker", WALKER, { hips: [hips[0], hips[1] + sh, hips[2]], turn: t, lean: [0.9, 0], footR: { p: [base[0] - 0.9, base[1] + 0.03, 0.05], heading: t, toe: 0.4 }, footL: { p: [base[0] - 0.75, base[1] + 0.03, -0.05], heading: t, toe: 0.4 },
          handR: [base[0] + 0.7, base[1] + 0.08, 0.05], handL: [base[0] + 0.55, base[1] + 0.08, -0.05], head: { tilt: 0.25, turn: 0.6 }, kneePoleR: [0, -1, 0.3], kneePoleL: [0, -1, -0.3], face: { ...F_SCARED, blink: 0 } }); }
      break; }
    case 23: case 24: case 25: case 26: { // the windy morning: Sal at the end, the beam swings, he steps back onto nothing… boing
      if (s === 23) { const look = F >= 1398; add("sal", SAL, stand({ at: SAL_END, turn: -Math.PI / 2 + 0.6, face: look ? F_SHOCK : F_SMUG, hR: [0.43, 0.22, -0.02], hL: [-0.43, 0.22, -0.02], head: { turn: look ? -0.6 : 0, tilt: -0.08 } })); }
      else add("sal", SAL, salFall(F));
      break; }
    case 27: { // nineteen men: they keep dropping into the net
      add("sal", SAL, air([m2D(SAL_LAND[0]), onNet(SAL_LAND[0], SAL_LAND[1], F) + 0.75, m2D(SAL_LAND[1])], -0.4, F_DIZZY, 0.6, 0.3, F));
      FALLERS.forEach((q, i) => { if (F < q.f - 8) return; const land = q.f + 10, k = ramp(F, q.f - 8, land);
        const y = F < land ? 1.21 + (onNet(q.x, q.z, F) + 0.75 - 1.21) * k * k : onNet(q.x, q.z, F) + 0.75 + 1.6 * Math.abs(Math.sin((F - land) * 0.18)) * Math.exp(-(F - land) / 18);
        add("f" + i, q.st, air([m2D(q.x), y, m2D(q.z)], 0.4 * i, F < land ? F_SHOCK : F_LAUGH, 1, 1, F + i * 5)); });
      break; }
    case 28: { add("c1", C1, cheer([-10.9, 0.75], faceCam([-10.9, 0.75], F, 0), F, 0)); add("c2", C2, cheer([-13.0, 0.6], faceCam([-13.0, 0.6], F, 0.3), F, 1)); add("c3", C3, cheer([-10.1, 0.05], faceCam([-10.1, 0.05], F, -0.2), F, 2));
      add("eng", ENG, stand({ at: [-11.9, 1.0], turn: faceCam([-11.9, 1.0], F), face: F_GRIN, hR: [0.5, 1.2, 0.3] })); break; }
    case 30: { const at: XZ = [-11.25, 0.35], t = faceCam(at, F, -0.15), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.55, 0.95, 0.45);
      add("sal", SAL, stand({ at, turn: t, face: { ...F_SHEEP, blink: blinkAt(F, [1800]) }, hRAt: hR, hL: [-0.55, 1.65, 0.25], head: { tilt: 0.1, turn: 0.2 } }));
      pr.fish = [W3(hR)[0] + 0.08, W3(hR)[1] + 0.02, W3(hR)[2] + 0.05];
      add("c1", C1, laugher([-10.2, 0.5], faceCam([-10.2, 0.5], F, 0.5), F, 0, 1.3)); add("c2", C2, laugher([-12.6, 0.55], faceCam([-12.6, 0.55], F, -0.3), F, 1, 1.1)); break; }
  }
  return { actors: A, props: pr };
}
export { FRAMES, NET };
