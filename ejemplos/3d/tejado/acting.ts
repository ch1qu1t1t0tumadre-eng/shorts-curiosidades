// Tejado · THE ACTING: who is in each shot, their pose (D units, characters' group), the height they stand at and the props they hold.
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, mix3, stepWalk, type StepPlan } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { KID, BOSS, BOSS_PURPLE, RIVAL, MAYOR, LADY1, LADY2, CREW, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_MOCK, F_ANGRY, F_FOCUS, F_SHEEP, F_CONTENT } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, wordsIn, KH, RH, HW, HD, WALL, RIDGE, RM, lin, type W } from "./layout";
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
const YELL = wordsIn(548, 596), SEE = wordsIn(1416, 1494);
const K = (x: number, z: number): XZ => [KH[0] + x, KH[1] + z], R = (x: number, z: number): XZ => [RH[0] + x, RH[1] + z], I = (x: number, z: number): XZ => [RM[0] + x, RM[1] + z];
const ROOF = WALL + 0.35;
/** sitting astride the ridge (legs down both slopes), hammering a shingle in front of him */
const ridgeSit = (F: number, face: Face): { pose: Pose3; hammer: V3; ang: number } => {
  const t = 0, at = K(0, HD - 1.2), hips: V3 = [m2D(at[0]), m2D(RIDGE) + 0.15, m2D(at[1])], ph = (F % 14) / 14, up = ph < 0.6 ? Math.sin((ph / 0.6) * Math.PI / 2) : Math.max(0, 1 - (ph - 0.6) / 0.15);
  const hR = local(hips, t, 0.25, 0.3 + 0.8 * up, 0.55 - 0.1 * up);
  const pose: Pose3 = { hips, turn: t, lean: [0, 0.25], head: { tilt: 0.2 }, footR: { p: local(hips, t, 0.75, -1.05, 0.25), heading: t - 0.6 }, footL: { p: local(hips, t, -0.75, -1.05, 0.25), heading: t + 0.6 },
    handR: hR, handL: local(hips, t, -0.3, 0.05, 0.5), kneePoleR: local([0, 0, 0], t, 1, 0, 0.5), kneePoleL: local([0, 0, 0], t, -1, 0, 0.5), face };
  return { pose, hammer: W3(hR), ang: -0.7 * up + 1.0 * (1 - up) };
};
const dancer = (at: XZ, F: number, seed: number, face: Face): Pose3 => { const k = Math.sin(F * 0.35 + seed), turn = F * 0.05 * (seed % 2 ? 1 : -1) + seed;
  return stand({ at: [at[0] + 0.25 * Math.sin(F * 0.06 + seed), at[1] + 0.25 * Math.cos(F * 0.06 + seed)], turn, face: { ...face, blink: 0 }, dy: 0.06 * Math.abs(k), hR: [0.6, 1.3 + 0.5 * k, 0.3], hL: [-0.6, 1.3 - 0.5 * k, 0.3], weight: k > 0 ? 1 : -1, head: { tilt: -0.08, turn: 0.15 * k } }); };

export function scene(F: number): { actors: Actor[]; props: Props } {
  const A: Actor[] = [], s = shotAt(F), pr: Props = {};
  const add = (id: string, style: Style3, pose: Pose3, y = 0) => A.push({ id, style, pose, dy: m2D(y) });
  const bossAt = K(-1.8, HD + 2.6), kidAt = K(-0.4, HD + 2.3);
  switch (s) {
    case 0: { const r = ridgeSit(F, { ...F_SMUG, blink: blinkAt(F, [60]) }); add("kid", KID, r.pose); pr.hammer = { p: r.hammer, ang: r.ang, ry: 0 }; break; }
    case 2: { const at: XZ = [0, 7.6], t = faceCam(at, F, 0.1), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.4, 1.0, 0.3);
      pr.sign = { p: W3([hR[0], hR[1] - 0.3, hR[2]]), ry: t, k: 0 }; add("mayor", MAYOR, stand({ at, turn: t, face: speak({ ...F_PROUD, blink: blinkAt(F, [280]) }, F, wordsIn(251, 351)), hRAt: hR, hL: [-0.6, 1.2, 0.4] })); break; }
    case 3: { const at = K(0.2, HD + 0.6), t = faceCam(at, F, 0.1), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.45, 1.0, 0.35); pr.hammer = { p: W3(hR), ang: -0.9, ry: t };
      add("kid", KID, stand({ at, turn: t, face: { ...F_PROUD, blink: blinkAt(F, [380]) }, hRAt: hR, hL: [-0.55, 0.45, -0.05], head: { tilt: -0.1 } })); break; }
    case 4: add("boss", BOSS, stand({ at: K(-0.4, HD + 5.2), turn: Math.PI, face: F_SHOCK, hR: [0.5, 0.4, 0.1], hL: [-0.5, 0.4, 0.1], head: { tilt: -0.45 }, lean: [0, -0.1] })); break;
    case 5: case 6: case 16: case 17: { const purple = s === 5 || s === 6, t = faceCam(bossAt, F, s === 17 ? 0.5 : 0.15); let pose: Pose3;
      if (s === 5) pose = stand({ at: bossAt, turn: t, face: { ...F_ANGRY, mouth: "line" }, hR: [0.55, 0.45, -0.05], hL: [-0.55, 0.45, -0.05], dy: 0.02 * Math.sin(F * 0.9) });
      else if (s === 6) { const p = lin(F, 550, 560); pose = stand({ at: bossAt, turn: t, face: speak(F_ANGRY, F, YELL), hR: mix3([0.5, 0.4, 0.1], [0.75, 2.0, 0.35], p), hL: mix3([-0.5, 0.4, 0.1], [-0.75, 2.0, 0.35], p), dy: 0.04 * Math.abs(Math.sin(F * 0.5)) }); }
      else if (s === 16) pose = laugher(bossAt, t, F, 2, 1.3);
      else pose = stand({ at: bossAt, turn: towards(bossAt, K(0, 0)), face: speak(F_MOCK, F, SEE), hR: [0.95, 1.5, 0.6], hL: [-0.55, 0.45, -0.05], head: { tilt: -0.2 } });
      add("boss", purple ? BOSS_PURPLE : BOSS, pose);
      add("kid", KID, s >= 16 ? stand({ at: kidAt, turn: towards(kidAt, bossAt) + 0.4, face: { ...F_SMUG, blink: blinkAt(F, [1390, 1450]) }, hR: [-0.15, 0.95, 0.42], hL: [0.15, 0.9, 0.4] }) : watcher(kidAt, towards(kidAt, bossAt), F, 5, F_SHEEP)); break; }
    case 7: { const at = K(HW + 0.15, HD - 2.6), t = -Math.PI / 2, hips: V3 = [m2D(at[0]), m2D(WALL + 0.35), m2D(at[1])], ph = (F % 14) / 14, up = ph < 0.6 ? Math.sin((ph / 0.6) * Math.PI / 2) : Math.max(0, 1 - (ph - 0.6) / 0.15);
      const hR = local(hips, t, 0.25, 0.6 + 0.8 * up, 0.5);
      const pose: Pose3 = { hips, turn: t, lean: [0, 0.2], head: { tilt: -0.2 }, footR: { p: [hips[0] + 0.3, hips[1] - 1.0, hips[2] + 0.3], heading: Math.PI / 2 }, footL: { p: [hips[0] + 0.3, hips[1] - 1.0, hips[2] - 0.3], heading: Math.PI / 2 },
        handR: hR, handL: local(hips, t, -0.3, 0.6, 0.45), kneePoleR: [1, 0, 0], kneePoleL: [1, 0, 0], face: { ...F_SMUG, blink: blinkAt(F, [640]) } };
      add("kid", KID, pose); pr.hammer = { p: W3(hR), ang: -0.7 * up + 1.0 * (1 - up), ry: t }; break; }
    case 8: { const at = R(0.5, 1), t = faceCam(at, F, 0.1), k = lin(F, 778, 790); add("rv", RIVAL, stand({ at, turn: t, face: { ...(k > 0 ? F_LAUGH : F_SMUG), blink: 0 }, hR: mix3([0.5, 0.4, 0.1], [0.75, 2.0, 0.35], k), hL: mix3([-0.5, 0.4, 0.1], [-0.75, 2.0, 0.35], k), dy: 0.04 * k * Math.abs(Math.sin(F * 0.4)) }), ROOF); break; }
    case 9: { add("mayor", MAYOR, dancer(R(0.2, -0.6), F, 1, F_LAUGH), ROOF); add("l1", LADY1, dancer(R(1.6, 0.2), F, 2, F_GRIN), ROOF); add("l2", LADY2, dancer(R(-1.2, 0.6), F, 3, F_LAUGH), ROOF);
      const fa = R(2.6, -2.2), t = faceCam(fa, F, 0), hips: V3 = [m2D(fa[0]), 1.21, m2D(fa[1])], fp = local(hips, t, -0.1, 1.55, 0.35); pr.fiddle = W3(fp, ROOF);
      add("fid", CREW[0], stand({ at: fa, turn: t, face: { ...F_GRIN, blink: 0 }, hLAt: fp, hR: [0.4 + 0.25 * Math.sin(F * 0.8), 1.6, 0.6], head: { tilt: 0.25, turn: -0.3 }, dy: 0.03 * Math.abs(Math.sin(F * 0.4)) }), ROOF); break; }
    case 11: { const at: XZ = [-0.8, 9.3], t = faceCam(at, F, 0.05), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.62, 0.55, 0.5), hL = local(hips, t, 0.02, 0.55, 0.5);
      pr.paper = { p: W3([(hR[0] + hL[0]) / 2 + 0.2 * Math.sin(t), hR[1] + 0.15, (hR[2] + hL[2]) / 2 + 0.2 * Math.cos(t)]), ry: t };
      add("reader", CREW[2], stand({ at, turn: t, face: F_LAUGH, hRAt: hR, hLAt: hL, dy: bounce(F, 1) })); const b: XZ = [-1.9, 9.0]; add("lady", LADY1, laugher(b, faceCam(b, F, 0.4), F, 2, 1.1)); break; }
    case 12: { const w: [Style3, number, number][] = [[LADY1, 2.0, 9.6], [MAYOR, 3.2, 10.4], [CREW[1], 1.0, 10.8], [LADY2, 4.4, 9.2], [CREW[0], 0.0, 9.8]];
      w.forEach(([st, x, z], i) => add("w" + i, st, walkPose(F, [x, z], [x + 2.6, z - 1.4], 1017 + 3 * i, 8, { ...F_GRIN, blink: blink(F, i) }))); break; }
    case 15: add("kid", KID, stand({ at: K(HW + 2.4, HD + 0.6), turn: faceCam(K(HW + 2.4, HD + 0.6), F, 0.2), face: { ...F_SMUG, blink: blinkAt(F, [1320]) }, hR: [-0.15, 0.95, 0.42], hL: [0.15, 0.9, 0.4] })); break;
    case 22: { const at = R(0.5, HD + 0.7), push = Math.sin(F * 0.7); add("rv", RIVAL, stand({ at, turn: Math.PI, face: { ...F_SHOCK, blink: 0 }, hR: [0.35, 1.2, 0.75 + 0.1 * push], hL: [-0.35, 1.2, 0.75 + 0.1 * push], lean: [0, 0.3], dy: 0 })); break; }
    case 23: { const look = F >= 2018; const ds: [Style3, XZ, number][] = [[MAYOR, I(0, -0.6), 1], [LADY1, I(1.4, 0.4), 2], [LADY2, I(-1.4, 0.2), 3], [CREW[2], I(0.6, 1.4), 4], [CREW[1], I(-0.8, 1.6), 5]];
      ds.forEach(([st, at, sd], i) => add("d" + i, st, look ? stand({ at, turn: faceCam(at, F, 0.3 * (i - 2)), face: { ...F_SHOCK, blink: 0 }, hR: [0.5, 0.5, 0.2], hL: [-0.5, 0.5, 0.2], head: { tilt: -0.45 } }) : dancer(at, F, sd, i % 2 ? F_LAUGH : F_GRIN)));
      const fa = I(-3.6, -3.4), t = faceCam(fa, F, 0), hips: V3 = [m2D(fa[0]), 1.21, m2D(fa[1])], fp = local(hips, t, -0.1, 1.55, 0.35); pr.fiddle = W3(fp, 0.5);
      add("fid", CREW[0], stand({ at: fa, turn: t, face: { ...(look ? F_SHOCK : F_GRIN), blink: 0 }, hLAt: fp, hR: [0.4 + (look ? 0 : 0.25 * Math.sin(F * 0.8)), 1.6, 0.6], head: { tilt: look ? -0.4 : 0.25, turn: -0.3 } }), 0.5); break; }
  }
  A.forEach((x) => { x.pose.face = { ...x.pose.face, blush: x.style === KID ? 0.75 : 0.4, shades: x.style === RIVAL && F < 1490 ? true : undefined }; });
  void F_FOCUS; void F_CONTENT; void ROOF; void HW;
  return { actors: A, props: pr };
}
