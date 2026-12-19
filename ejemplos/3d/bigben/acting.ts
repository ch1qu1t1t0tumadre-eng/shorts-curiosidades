// BigBen · THE ACTING: who is in each shot, their pose (D units, characters' group), the height they stand at and the props they hold.
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, mix3, stepWalk, type StepPlan } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { KEEPER, MESSENGER, OFFICIAL, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_MOCK, F_ANGRY, F_FOCUS, F_SHEEP, F_CONTENT } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, wordsIn, RM, GAL, PIV, TRAY, swing, lin, type W } from "./layout";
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
const SLOW = wordsIn(699, 774), FETCH = wordsIn(774, 817), COIN = wordsIn(817, 877);
const K_AT: XZ = [RM[0] - 0.35, RM[1] - 0.35];   // the keeper's spot on the gallery, beside the pendulum tray
/** the tray position in world (m), riding the pendulum */
const trayW = (F: number): V3 => { const a = swing(F); return [PIV[0] + Math.sin(a) * TRAY, PIV[1] - Math.cos(a) * TRAY, PIV[2] + 0.15]; };

export function scene(F: number): { actors: Actor[]; props: Props } {
  const A: Actor[] = [], s = shotAt(F), pr: Props = {};
  const add = (id: string, style: Style3, pose: Pose3, y = 0) => A.push({ id, style, pose, dy: m2D(y) });
  const keeper = (face: Face, hands: "down" | "watch" | "coin" | "tray" | "hips", turnOff = 0) => {
    const tr = trayW(F), tAt = towards(K_AT, [tr[0], tr[2]]), t = hands === "tray" ? tAt : faceCam(K_AT, F, turnOff), hips: V3 = [m2D(K_AT[0]), 1.21, m2D(K_AT[1])];
    if (hands === "tray") { const hand: V3 = [m2D(tr[0]), m2D(tr[1] - GAL) + 0.12, m2D(tr[2]) + 0.12]; pr.coin = [tr[0], tr[1] + 0.06, tr[2] + 0.06];
      return stand({ at: K_AT, turn: t, face, hRAt: hand, hL: [-0.5, 0.4, 0.1], lean: [0, 0.15], head: { tilt: 0.12 } }); }
    if (hands === "coin") { const h = local(hips, t, 0.25, 1.75, 0.45); pr.coin = W3([h[0], h[1] + 0.12, h[2] + 0.02], GAL); pr.coinBig = true;
      return stand({ at: K_AT, turn: t, face, hRAt: h, hL: [-0.55, 0.45, -0.05], head: { tilt: -0.06 } }); }
    if (hands === "watch") { const h = local(hips, t, 0.12, 1.15, 0.45); return stand({ at: K_AT, turn: t, face, hRAt: h, hL: [-0.1, 1.1, 0.4], head: { tilt: 0.22 } }); }
    return watcher(K_AT, t, F, 3, face, hands === "hips" ? "hips" : "down"); };
  switch (s) {
    case 1: case 12: case 16: case 21: { const big = s === 21 && F >= 1776; if (s === 1 && F >= 99) add("keeper", KEEPER, keeper(F_FOCUS, "tray"), GAL);
      if (s === 16 && F >= 1285) add("keeper", KEEPER, keeper(F_FOCUS, "tray"), GAL);
      if (s === 21 && (F >= 1735 && F < 1772 || big)) { add("keeper", KEEPER, keeper(F_SMUG, "tray"), GAL); if (big) pr.coin = null; }
      break; }
    case 7: add("keeper", KEEPER, keeper({ ...F_FOCUS, blink: blinkAt(F, [600]) }, "watch", 0.2), GAL); break;
    case 8: add("keeper", KEEPER, keeper({ ...F_SMUG, blink: blinkAt(F, [690]) }, lin(F, 662, 674) > 0.5 ? "coin" : "down", 0.1), GAL); break;
    case 9: case 10: case 11: case 20: {
      const mAt: XZ = [RM[0] + 1.2, RM[1] + 1.0], oAt: XZ = [RM[0] + 2.0, RM[1] + 1.7];
      if (s === 9) { const w = walkPose(F, [RM[0] + 3.2, RM[1] + 2.0], mAt, 699, 6, speak({ ...F_SHOCK, blink: 0 }, F, SLOW), 1); add("mess", MESSENGER, w, GAL); add("off", OFFICIAL, watcher(oAt, towards(oAt, K_AT), F, 6, F_FOCUS, "hips"), GAL); }
      else if (s === 10) { add("off", OFFICIAL, stand({ at: oAt, turn: faceCam(oAt, F, -0.3), face: speak(F_ANGRY, F, FETCH), hR: [0.8, 1.9 + 0.1 * Math.sin(F * 0.5), 0.3], hL: [-0.55, 0.45, -0.05], head: { tilt: -0.1 } }), GAL);
        add("mess", MESSENGER, watcher(mAt, towards(mAt, oAt), F, 7, F_SHOCK), GAL); }
      else if (s === 11) { add("keeper", KEEPER, stand({ at: K_AT, turn: faceCam(K_AT, F, 0.3), face: speak(F_SMUG, F, COIN), hR: [0.5, 1.7, 0.35], hL: [-0.55, 0.45, -0.05], head: { tilt: -0.08 } }), GAL);
        const h: V3 = local([m2D(K_AT[0]), 1.21, m2D(K_AT[1])], faceCam(K_AT, F, 0.3), 0.5, 1.7, 0.35); pr.coin = W3([h[0], h[1] + 0.12, h[2]], GAL); pr.coinBig = true; }
      else add("keeper", KEEPER, stand({ at: K_AT, turn: faceCam(K_AT, F, 0.25), face: { ...F_CONTENT, blink: blinkAt(F, [1650]) }, hR: [-0.15, 0.95, 0.42], hL: [0.15, 0.9, 0.4], head: { tilt: -0.06 } }), GAL);
      break; }
  }
  A.forEach((x) => { x.pose.face = { ...x.pose.face, blush: 0.4 }; });
  void F_LAUGH; void F_GRIN; void F_PROUD; void F_MOCK; void F_SHEEP; void lin;
  return { actors: A, props: pr };
}
