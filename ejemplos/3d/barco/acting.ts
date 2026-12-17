// Barco · THE ACTING: who is in each shot and their pose, as a pure function of the frame (D units, characters' group).
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, ramp, mix3 } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { KID, RIVAL, ADM, S1, S2, S3, S4, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_SCARED, F_ANGRY, F_SAD, F_FOCUS, F_SHEEP } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, wordsIn, OFFICE, HOLD, QUAY_Y, type W } from "./layout";

type XZ = [number, number];
export type Actor = { id: string; style: Style3; pose: Pose3 };
const D2 = (p: XZ): XZ => [m2D(p[0]), m2D(p[1])];
const gest = (f: number, f0: number, a: number, h: number, b: number) => ramp(f, f0 - a, f0) * (1 - ramp(f, h, h + b));
const towards = (p: XZ, q: XZ) => Math.atan2(q[0] - p[0], q[1] - p[1]);
const camMid = (F: number): XZ => { const i = shotAt(F), s = SHOTS[i]; return [(s.p0[0] + s.p1[0]) / 2, (s.p0[2] + s.p1[2]) / 2]; };
const faceCam = (at: XZ, F: number, off = 0) => towards(at, camMid(F)) + off;
const speak = (base: Face, f: number, words: W[]): Face => { const s = talk(f, words); return s.talking ? { ...base, mouth: "talk", talk: s.mouth } : base; };
const bounce = (f: number, seed = 0) => [0, 1, 2, 1][Math.floor((f + seed * 3) / 5) % 4] * 0.03;
type St = { at: XZ; turn: number; face: Face; hR?: V3; hL?: V3; hRAt?: V3; hLAt?: V3; lean?: [number, number]; head?: Pose3["head"]; weight?: 1 | -1; dy?: number };
const stand = (o: St): Pose3 => {
  const p = stance({ at: D2(o.at), turn: o.turn, weight: o.weight ?? 1, open: 0.06, lean: o.lean, head: o.head, handR: o.hR ?? [0.5, 0.33, 0.1], handL: o.hL ?? [-0.5, 0.33, 0.1], handRAt: o.hRAt, handLAt: o.hLAt, face: o.face });
  if (o.dy) p.hips = [p.hips[0], p.hips[1] + o.dy, p.hips[2]];
  return p;
};
const laugher = (at: XZ, turn: number, f: number, seed: number, big = 1): Pose3 => stand({ at, turn, face: { ...F_LAUGH, blink: 0 }, dy: big * bounce(f, seed), weight: seed % 2 ? 1 : -1,
  hR: [0.25, 0.55 + 0.05 * Math.sin(f * 0.8 + seed), 0.35], hL: [-0.55, 0.9 + 0.3 * big * (0.5 + 0.5 * Math.sin(f * 0.6 + seed)), 0.25], head: { tilt: -0.12 * big, turn: 0.1 * Math.sin(f * 0.2 + seed) } });
const cheer = (at: XZ, turn: number, f: number, seed: number, face: Face = F_LAUGH): Pose3 => stand({ at, turn, face, dy: 1.5 * bounce(f, seed),
  hR: [0.45, 2.1 + 0.15 * Math.sin(f * 0.5 + seed), 0.2], hL: [-0.45, 2.1 + 0.15 * Math.sin(f * 0.5 + seed + 1), 0.2], head: { tilt: -0.08 } });
const W3 = (p: V3, y0: number): [number, number, number] => [p[0] * D_SCALE, p[1] * D_SCALE + y0, p[2] * D_SCALE];

const ADM_LINE = wordsIn(232, 351);
const O = (p: XZ): XZ => [p[0] + OFFICE[0], p[1] + OFFICE[1]];
const Hh = (p: XZ): XZ => [p[0] + HOLD[0], p[1] + HOLD[1]];
/** the floor height of the characters' group in each location */
export const floorY = (loc: string) => (loc === "harbor" ? QUAY_Y : 0);

export type Props = { hammer?: [number, number, number] | null; hammerAng?: number; pan?: [number, number, number] | null };

/** the kid hammering a copper sheet on the hull (x along the hull, the hull side at z ≈ -8.7) */
const hammering = (F: number, at: XZ, y0: number, pr: Props, face: Face): Pose3 => {
  const t = towards(D2(at), D2([at[0] - 0.2, -9.6])), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], ph = Math.sin(F * 0.42);
  const hit = local(hips, t, 0.35, 1.9 + 0.45 * ph, 0.75 - 0.15 * ph), hold = local(hips, t, -0.35, 1.8, 0.95);
  pr.hammer = W3(hit, y0); pr.hammerAng = -0.9 + 0.8 * ph;
  return stand({ at, turn: t + 2.4, face: { ...face, blink: blinkAt(F, [40, 140]) }, hRAt: hit, hLAt: hold, head: { turn: 0.4, tilt: 0.05 } });
};

export function scene(F: number): { actors: Actor[]; props: Props } {
  const A: Actor[] = [], s = shotAt(F), pr: Props = {}, add = (id: string, style: Style3, pose: Pose3) => A.push({ id, style, pose });
  const yQ = QUAY_Y;
  switch (s) {
    case 0: case 1: add("kid", KID, hammering(F, [-0.6, -7.95], yQ, pr, F_FOCUS)); break;
    case 2: { add("a", S1, laugher([-7.2, -4.6], faceCam([-7.2, -4.6], F, 0.3), F, 0, 1.2)); add("b", S2, laugher([-6.0, -5.4], faceCam([-6.0, -5.4], F, -0.2), F, 1, 1.4));
      add("c", S3, laugher([-4.8, -4.4], faceCam([-4.8, -4.4], F, -0.4), F, 2, 1)); add("d", S4, laugher([-6.4, -3.9], faceCam([-6.4, -3.9], F, 0.1), F, 3, F >= 182 ? 1.6 : 0.6)); break; }
    case 3: { const at = O([-0.45, 0.6]), t = faceCam(at, F, 0.2), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])];
      add("adm", ADM, stand({ at, turn: t, face: F >= 225 ? F_SHOCK : { ...F_FOCUS, blink: blinkAt(F, [210]) }, hRAt: local(hips, t, 0.45, 1.5, 0.75), hLAt: local(hips, t, -0.1, 1.5, 0.75), head: { tilt: F >= 225 ? -0.12 : 0.1 }, dy: F >= 225 ? 0.05 * gest(F, 226, 2, 240, 8) : 0 })); break; }
    case 4: { const at = O([-0.6, 0.5]), t = faceCam(at, F, 0.45), p = gest(F, 251, 4, 300, 6) + gest(F, 315, 3, 345, 5);
      add("adm", ADM, stand({ at, turn: t, face: speak(F_ANGRY, F, ADM_LINE), hR: mix3([0.55, 0.4, 0.1], [1.25, 1.3, 0.6], Math.min(1, p)), hL: [-0.55, 0.45, 0.05], lean: [0, 0.06 * Math.min(1, p)], head: { tilt: 0.06 * Math.sin(F * 0.9) } }));
      const kt = O([0.9, 0.9]); add("kid", KID, stand({ at: kt, turn: faceCam(kt, F, -0.5), face: { ...F_SAD, blink: blinkAt(F, [260, 330]) }, hR: [0.35, 0.5, 0.35], hL: [-0.35, 0.5, 0.35], head: { tilt: 0.15, turn: -0.3 } })); break; }
    case 5: { const at: XZ = [5.2, -3.7], t = faceCam(at, F, -0.2);
      add("rival", RIVAL, stand({ at, turn: t, face: { ...F_SMUG, blink: blinkAt(F, [380, 430]) }, hR: mix3([0.5, 0.33, 0.1], [1.1, 1.5, 0.3], gest(F, 405, 4, 448, 4)), hL: [-0.3, 0.8, 0.45], head: { tilt: -0.1 } })); break; }
    case 6: { const at: XZ = [-1.4, -4.6]; add("rival", RIVAL, stand({ at, turn: faceCam(at, F, 0.2), face: F_PROUD, hR: [0.6, 1.9, 0.2], hL: [-0.3, 0.8, 0.45] }));
      add("a", S1, cheer([-3.3, -4.0], faceCam([-3.3, -4.0], F, 0.3), F, 0)); add("b", S2, cheer([-2.5, -5.4], faceCam([-2.5, -5.4], F), F, 1)); add("c", S3, cheer([-4.0, -5.2], faceCam([-4.0, -5.2], F, -0.3), F, 2)); break; }
    case 11: { const w1 = Hh([-0.9, 0.6]), w2 = Hh([0.8, 0.2]);
      add("a", S1, stand({ at: w1, turn: faceCam(w1, F, 0.4), face: { ...F_SCARED, blink: 0 }, hR: [0.6, 1.6 + 0.3 * Math.sin(F * 0.9), 0.4], hL: [-0.6, 1.6 + 0.3 * Math.sin(F * 0.9 + 2), 0.4], dy: 0.04 * Math.sin(F * 1.7) }));
      add("b", S4, stand({ at: w2, turn: faceCam(w2, F, -0.3), face: { ...F_SHOCK, blink: 0 }, hR: [0.5, 2.0, 0.3], hL: [-0.5, 2.0, 0.3], dy: 0.05 * Math.sin(F * 1.3 + 1) })); break; }
    case 12: { const at: XZ = [-1.0, -3.9]; add("kid", KID, cheer(at, faceCam(at, F), F, 0, F_LAUGH));
      add("a", S1, cheer([-2.6, -4.8], faceCam([-2.6, -4.8], F, 0.3), F, 1)); add("b", S2, cheer([0.5, -5.0], faceCam([0.5, -5.0], F, -0.3), F, 2)); add("c", S3, cheer([-3.4, -3.8], faceCam([-3.4, -3.8], F, 0.4), F, 3)); break; }
    case 15: { const at: XZ = [-0.6, -6.9], t = faceCam(at, F, 0.3), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hp = local(hips, t, 1.0, 0.85, 0.5);
      add("kid", KID, stand({ at, turn: t, face: F_GRIN, hRAt: hp, hL: [-0.6, 1.6, 0.4], head: { tilt: 0.08 } })); pr.pan = W3(hp, yQ); break; }
    case 16: add("kid", KID, cheer([-0.6, -6.6], faceCam([-0.6, -6.6], F), F, 0, F_PROUD)); break;
    case 17: { const at: XZ = [-0.8, -4.9]; add("kid", KID, stand({ at, turn: faceCam(at, F), face: { ...F_SMUG, blink: blinkAt(F, [1340]) }, hR: [0.6, 1.7, 0.3], hL: [-0.3, 0.8, 0.45], head: { tilt: -0.08 } }));
      add("rival", RIVAL, stand({ at: [1.4, -6.6], turn: faceCam([1.4, -6.6], F, -0.4), face: F_SHEEP, head: { tilt: 0.15 } }));
      add("adm", ADM, stand({ at: [-2.9, -6.4], turn: faceCam([-2.9, -6.4], F, 0.4), face: F_GRIN, hR: [0.6, 1.2, 0.4] })); break; }
  }
  return { actors: A, props: pr };
}
