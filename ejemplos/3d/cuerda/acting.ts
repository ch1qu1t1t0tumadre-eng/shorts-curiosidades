// Cuerda · THE ACTING: who is in each shot, their pose, and the extras the renderer applies (rope height, tipping roll, the pole).
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, mix3, stepWalk, swingFoot, smooth, type StepPlan } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { KID, CHAMP, W2, C1, C2, C3, C4, C5, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_SCARED, F_MOCK, F_FOCUS } from "./cast";
import { m2D, SHOTS, shotAt, wordsIn, KZ, CZ, POST, kidX, champX, champY, champRoll, kidRoll, ropeY, kidOnRope, lin, type W } from "./layout";

type XZ = [number, number];
/** pivot (D, chars group): the feet point the actor tips about; roll: rad about the x axis (along the ropes); dy: D */
export type Actor = { id: string; style: Style3; pose: Pose3; pivot?: V3; roll?: number; dy?: number; pole?: { a: V3; b: V3; sag: number } };
const D2 = (p: XZ): XZ => [m2D(p[0]), m2D(p[1])];
const towards = (p: XZ, q: XZ) => Math.atan2(q[0] - p[0], q[1] - p[1]);
const camMid = (F: number): XZ => { const s = SHOTS[shotAt(F)]; return [(s.p0[0] + s.p1[0]) / 2, (s.p0[2] + s.p1[2]) / 2]; };
const faceCam = (at: XZ, F: number, off = 0) => towards(D2(at), D2(camMid(F))) + off;
const speak = (base: Face, f: number, words: W[]): Face => { const s = talk(f, words); return s.talking ? { ...base, mouth: "talk", talk: s.mouth } : base; };
const bounce = (f: number, seed = 0) => [0, 1, 2, 1][Math.floor((f + seed * 3) / 5) % 4] * 0.03;
type St = { at: XZ; turn: number; face: Face; hR?: V3; hL?: V3; hRAt?: V3; hLAt?: V3; lean?: [number, number]; head?: Pose3["head"]; weight?: 1 | -1; dy?: number };
const stand = (o: St): Pose3 => {
  const p = stance({ at: D2(o.at), turn: o.turn, weight: o.weight ?? 1, open: 0.06, lean: o.lean, head: o.head, handR: o.hR ?? [0.5, 0.33, 0.1], handL: o.hL ?? [-0.5, 0.33, 0.1], handRAt: o.hRAt, handLAt: o.hLAt, face: o.face });
  if (o.dy) p.hips = [p.hips[0], p.hips[1] + o.dy, p.hips[2]];
  return p;
};
const laugher = (at: XZ, turn: number, f: number, seed: number, big = 1): Pose3 => stand({ at, turn, face: { ...F_LAUGH, blink: 0 }, dy: big * bounce(f, seed), weight: seed % 2 ? 1 : -1,
  hR: [0.25, 0.55 + 0.05 * Math.sin(f * 0.8 + seed), 0.35], hL: [-0.55, 0.9 + 0.3 * big * (0.5 + 0.5 * Math.sin(f * 0.6 + seed)), 0.25], head: { tilt: -0.14 * big, turn: 0.1 * Math.sin(f * 0.2 + seed) } });
const cheer = (at: XZ, turn: number, f: number, seed: number, face: Face = F_LAUGH): Pose3 => stand({ at, turn, face, dy: 1.5 * bounce(f, seed),
  hR: [0.45, 2.1 + 0.15 * Math.sin(f * 0.5 + seed), 0.2], hL: [-0.45, 2.1 + 0.15 * Math.sin(f * 0.5 + seed + 1), 0.2], head: { tilt: -0.08 } });
const watcher = (at: XZ, turn: number, f: number, seed: number, face: Face): Pose3 => stand({ at, turn, face: { ...face, blink: blinkAt(f, [seed * 37 % 90 + 400, seed * 53 % 90 + 1000]) }, weight: seed % 2 ? 1 : -1, hR: [0.4, 0.35, 0.25], hL: [-0.4, 0.35, 0.25] });

const MOCK = wordsIn(576, 647);
const POLE = 4.8; // D, half the pole (the pole is 4.8 m long)

/** a walker on a rope at x (m), facing +x, holding the pole across (along z) or arms wide */
const onRope = (F: number, x: number, z: number, roll: number, face: Face, o: { pole?: boolean; arms?: number; flail?: number; dyM?: number; seed?: number } = {}): Actor["pose"] & { _extra: Omit<Actor, "id" | "style" | "pose"> } => {
  const t = Math.PI / 2, dy = m2D(ropeY(x) + (o.dyM ?? 0)), step = Math.floor((F + (o.seed ?? 0) * 7) / 14) % 2 ? 1 : -1;
  const hips: V3 = [m2D(x), 1.21, m2D(z)];
  let hR: V3, hL: V3;
  if (o.pole) { hR = local(hips, t, 0.32, 0.62, 0.42); hL = local(hips, t, -0.32, 0.62, 0.42); }
  else if (o.flail) { const w = F * 0.55; hR = local(hips, t, 0.9 + 0.3 * Math.cos(w), 1.2 + 0.8 * Math.sin(w), 0.2); hL = local(hips, t, -0.9 - 0.3 * Math.cos(w + 1.7), 1.2 + 0.8 * Math.sin(w + 1.7), 0.2); }
  else { const a = o.arms ?? 1; hR = local(hips, t, 1.1 * a, 1.35 + 0.08 * Math.sin(F * 0.3), 0.05); hL = local(hips, t, -1.1 * a, 1.35 - 0.08 * Math.sin(F * 0.3), 0.05); }
  // a real tightrope gait: feet land one in front of the other ON the rope, toes turned out; distance-driven so the feet never slide
  const L = o.pole ? 0.62 : 0.86, s = hips[0], u = s / L, k = Math.floor(u), q = u - k, zc = hips[2], sp = 0.55;
  const at = (j: number, side: number): [number, number] => [j * L, zc + side * 0.05];
  const swingSide = (k + 1) % 2 === 0 ? 1 : -1;      // the foot that lands on k+1
  const moving = swingFoot(q, at(k - 1, swingSide), at(k + 1, swingSide), t - swingSide * sp, t - swingSide * sp, 0.24);
  const planted = { p: [k * L, 0.034, zc + -swingSide * 0.05] as V3, heading: t + swingSide * sp, toe: 0 };
  const fR = swingSide > 0 ? moving : planted, fL = swingSide > 0 ? planted : moving;
  const bob = 0.05 * Math.cos(Math.PI * q) ** 2;
  const p: Pose3 = { hips: [s, 1.1 - bob + 0.02 * Math.sin(F * 0.13 + (o.seed ?? 0)), zc], turn: t, lean: [0.03, -0.4 * roll], head: { tilt: 0.06, turn: 0.22 + 0.06 * Math.sin(F * 0.05) },
    footR: fR, footL: fL, handR: hR, handL: hL, kneePoleR: local([0, 0, 0], t, 0.55, 0, 0.8), kneePoleL: local([0, 0, 0], t, -0.55, 0, 0.8), face };
  void step; void stance; void smooth;
  const extra: Omit<Actor, "id" | "style" | "pose"> = { pivot: [m2D(x), 0, m2D(z)], roll, dy };
  if (o.pole) { const c: V3 = [(hR[0] + hL[0]) / 2, (hR[1] + hL[1]) / 2, (hR[2] + hL[2]) / 2], dx = hR[0] - hL[0], dz = hR[2] - hL[2], L = Math.hypot(dx, dz) || 1;
    extra.pole = { a: [c[0] - (dx / L) * POLE, c[1], c[2] - (dz / L) * POLE], b: [c[0] + (dx / L) * POLE, c[1], c[2] + (dz / L) * POLE], sag: 0.6 }; }
  return Object.assign(p, { _extra: extra });
};


/** a real walk on the ground with planted feet (kit stepWalk): from a to b (m), n steps starting at f0 */
const walkPose = (F: number, a: XZ, b: XZ, f0: number, n: number, face: Face, hands?: (hips: V3, head: number, sw: number) => [V3, V3]) => {
  const A = D2(a), B = D2(b), head = towards(A, B), L = (Math.hypot(B[0] - A[0], B[1] - A[1]) - 0.07) / (n - 1);
  const plan: StepPlan = { f0, origin: A, heading: head, L, width: 0.2, steps: n, height: 1.21, drop: 0.1 };
  const w = stepWalk(plan, F), hips = w.hips, sw = 0.3 * w.forwardR;
  const [hR, hL] = hands ? hands(hips, head, sw) : [local(hips, head, 0.5, 0.32, 0.1 - sw), local(hips, head, -0.5, 0.32, 0.1 + sw)];
  const pose: Pose3 = { hips, turn: head, lean: [0, 0], footR: w.footR, footL: w.footL, handR: hR, handL: hL, head: { tilt: 0.02 },
    kneePoleR: local([0, 0, 0], head, 0.2, 0, 1), kneePoleL: local([0, 0, 0], head, -0.2, 0, 1), face };
  return { pose, hips, head };
};

export function scene(F: number): { actors: Actor[] } {
  const A: Actor[] = [], s = shotAt(F);
  const add = (id: string, style: Style3, pose: Pose3, extra: Omit<Actor, "id" | "style" | "pose"> = {}) => A.push({ id, style, pose, ...extra });
  const addRope = (id: string, style: Style3, p: ReturnType<typeof onRope>) => { const { _extra, ...pose } = p; add(id, style, pose as Pose3, _extra); };
  /** the kid standing on the cliff at his post, holding the pole across */
  const kidPost = (face: Face) => { const p = onRope(F, kidX(F), KZ, 0, face, { pole: true }); return p; };
  switch (s) {
    case 0: case 1: case 20: addRope("kid", KID, onRope(F, kidX(F), KZ, kidRoll(F), { ...F_SMUG, blink: blinkAt(F, [50, 1900]) }, { pole: true })); break;
    case 2: addRope("kid", KID, kidPost(F_FOCUS)); add("champ", CHAMP, stand({ at: [-7.9, CZ - 0.3], turn: Math.PI / 2, face: F_SMUG, hR: [0.3, 0.75, 0.35], hL: [-0.3, 0.75, 0.35] }));
      [[-11.5, -2.4, C1], [-12.2, -1.0, C2], [-11.0, 3.4, C3], [-12.4, 2.4, C4]].forEach(([x, z, st], i) => add("c" + i, st as Style3, watcher([x as number, z as number], towards([x as number, z as number], [-7, 0]), F, i, F_GRIN))); break;
    case 3: add("c1", C1, stand({ at: [-9.3, 5.5], turn: towards([-9.3, 5.5], [-10.4, 4.7]), face: F_SHOCK, hR: [0.5, 1.4, 0.6] }));
      add("c2", C2, stand({ at: [-9.4, 3.8], turn: towards([-9.4, 3.8], [-10.4, 4.7]), face: { ...F_GRIN, blink: blinkAt(F, [300]) }, hR: [0.35, 0.6, 0.4], hL: [-0.35, 0.6, 0.4] })); break;
    case 4: { const kt: XZ = [-10.25, 0.75];
      add("champ", CHAMP, stand({ at: [-11.2, -0.5], turn: faceCam([-11.2, -0.5], F, 0.2), face: F_SMUG, hR: [0.3, 0.75, 0.35], hL: [-0.3, 0.75, 0.35], head: { tilt: -0.12 } }));
      add("w2", W2, stand({ at: [-11.7, 0.7], turn: faceCam([-11.7, 0.7], F, 0.1), face: { ...F_PROUD, blink: blinkAt(F, [390]) }, hR: [0.5, 0.33, 0.1] }));
      add("kid", KID, stand({ at: kt, turn: faceCam(kt, F, -0.15), face: { ...F_GRIN, blink: blinkAt(F, [380]) }, hR: [0.4, 0.4, 0.3], hL: [-0.4, 0.4, 0.3], head: { tilt: -0.1 } })); break; }
    case 5: { const w = walkPose(F, [-11.8, 3.6], [-9.6, 1.7], 418, 10, { ...F_FOCUS, blink: blinkAt(F, [470]) }, (h, hd, sw) => [local(h, hd, 0.32, 0.3, -0.3 - 0.05 * sw), local(h, hd, -0.05, 0.26, -0.38)]);
      w.pose.lean = [0, 0.12]; const back = local([w.hips[0], 0.08, w.hips[2]], w.head, -0.3, 0, -2 * POLE + 0.6);
      add("kid", KID, w.pose, { pole: { a: w.pose.handR, b: back, sag: 0 } }); const at: XZ = [w.hips[0] / 2, w.hips[2] / 2];
      [[-12.6, -1.6, C1], [-11.3, -2.3, C3], [-13.3, -0.4, C4], [-10.2, -2.0, C5]].forEach(([x, z, st], i) => add("c" + i, st as Style3, watcher([x as number, z as number], towards([x as number, z as number], at), F, i, i % 2 ? F_SHOCK : F_SMUG))); break; }
    case 6: [[-12.6, -2.6, C1, 0.2], [-13.3, -2.0, C2, -0.1], [-12.0, -3.4, C4, 0.3], [-13.0, -3.6, C5, 0]].forEach(([x, z, st, off], i) => add("c" + i, st as Style3, laugher([x as number, z as number], faceCam([x as number, z as number], F, off as number), F, i, F >= 559 ? 1.6 : 0.9))); break;
    case 7: { const at: XZ = [-9.4, -1.0], p = Math.min(1, lin(F, 590, 600) + lin(F, 612, 620));
      add("champ", CHAMP, stand({ at, turn: faceCam(at, F, 0.55), face: speak(F_MOCK, F, MOCK), hR: mix3([0.4, 0.6, 0.35], [1.15, 1.25, 0.75], p), hL: [-0.45, 0.85, 0.45], lean: [0, -0.05], head: { tilt: -0.12 + 0.05 * Math.sin(F * 0.7) } }));
      add("c1", C1, laugher([-10.6, -2.2], faceCam([-10.6, -2.2], F, -0.2), F, 1, 0.8)); break; }
    case 8: { const at: XZ = [-9.3, 1.2], t = faceCam(at, F, -0.15), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.32, 0.62, 0.42), hL = local(hips, t, -0.32, 0.62, 0.42);
      const c: V3 = [(hR[0] + hL[0]) / 2, hR[1], (hR[2] + hL[2]) / 2], dx = hR[0] - hL[0], dz = hR[2] - hL[2], L = Math.hypot(dx, dz);
      add("kid", KID, stand({ at, turn: t, face: { ...F_FOCUS, blink: blinkAt(F, [690]) }, hRAt: hR, hLAt: hL, head: { tilt: 0.06 } }), { pole: { a: [c[0] - dx / L * POLE, c[1], c[2] - dz / L * POLE], b: [c[0] + dx / L * POLE, c[1], c[2] + dz / L * POLE], sag: 0.6 } }); break; }
    case 9: case 10: addRope("champ", CHAMP, onRope(F, champX(F), CZ, champRoll(F), { ...F_PROUD, blink: blinkAt(F, [760, 880]) }, { arms: 1, seed: 2 }));
      addRope("kid", KID, kidPost(F_FOCUS)); break;
    case 11: [[-11.6, 0.6, C1], [-12.4, -0.5, C2], [-12.0, 1.8, C3], [-13.2, 0.9, C4], [-11.0, -0.8, C5]].forEach(([x, z, st], i) => add("c" + i, st as Style3, cheer([x as number, z as number], faceCam([x as number, z as number], F, 0.2 * (i - 2)), F, i))); break;
    case 12: { add("c2", { ...C2, hat: F >= 1040 ? null : C2.hat, hair: { color: "#5a3a2a", theta: 0.4, spikes: 3, amp: 0.03 } }, stand({ at: [-8.1, 2.2], turn: towards([-8.1, 2.2], [-5.0, 4.8]), face: F >= 1046 ? F_SHOCK : F_GRIN, hR: F >= 1046 ? [0.4, 2.0, 0.5] : [0.4, 0.35, 0.2], lean: [0, -0.1] }));
      addRope("kid", KID, onRope(F, kidX(F), KZ, kidRoll(F), F_FOCUS, { pole: true })); break; }
    case 13: addRope("champ", CHAMP, onRope(F, champX(F), CZ, champRoll(F), F >= 1122 ? { ...F_SCARED, blink: 0 } : F_PROUD, F >= 1136 ? { flail: 1, seed: 2 } : { arms: 1, seed: 2 })); break;
    case 14: addRope("champ", CHAMP, onRope(F, champX(F), CZ, champRoll(F), { ...F_SHOCK, blink: 0 }, { flail: 1, dyM: champY(F) })); break;
    case 15: case 16: case 17: case 18: { const r = kidRoll(F), scared = F >= 1294 && F < 1440;
      addRope("kid", KID, onRope(F, kidX(F), KZ, r, scared ? { ...F_SCARED, blink: 0 } : { ...F_FOCUS, blink: blinkAt(F, [1560, 1690]) }, { pole: true })); break; }
    case 19: { const at: XZ = [POST + 0.9, KZ]; add("kid", KID, cheer(at, faceCam(at, F, -0.2), F, 0, F_LAUGH));
      add("c1", C1, cheer([POST + 2.4, KZ - 1.6], faceCam([POST + 2.4, KZ - 1.6], F, 0.3), F, 1, F_GRIN)); break; }
  }
  // looks: the kid's pink cheeks, the champion's sunglasses (until the wind), the crowd's cheeks
  A.forEach((x) => { if (x.style === KID) x.pose.face = { ...x.pose.face, blush: 0.75 };
    else if (x.style === CHAMP) x.pose.face = { ...x.pose.face, shades: F < 1122 && x.pose.face.eyes !== "O" ? true : undefined, blush: 0.35 };
    else x.pose.face = { ...x.pose.face, blush: 0.45 }; });
  void kidOnRope;
  return { actors: A };
}
