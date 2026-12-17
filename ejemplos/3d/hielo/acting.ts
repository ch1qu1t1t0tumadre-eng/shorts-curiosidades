// Hielo · THE ACTING: who is in each shot and their pose, as a pure function of the frame (D units, characters' group).
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, ramp, mix3 } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { KID, ICEMAN, T1, T2, T3, T4, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_ANGRY, F_SAD, F_FOCUS, F_SHEEP } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, wordsIn, SI, STI, BEACH, STONE, SHED, type W } from "./layout";
import type { Props } from "./set";

type XZ = [number, number];
export type Actor = { id: string; style: Style3; pose: Pose3 };
const D2 = (p: XZ): XZ => [m2D(p[0]), m2D(p[1])];
const gest = (f: number, f0: number, a: number, h: number, b: number) => ramp(f, f0 - a, f0) * (1 - ramp(f, h, h + b));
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
  hR: [0.25, 0.55 + 0.05 * Math.sin(f * 0.8 + seed), 0.35], hL: [-0.55, 0.9 + 0.3 * big * (0.5 + 0.5 * Math.sin(f * 0.6 + seed)), 0.25], head: { tilt: -0.12 * big, turn: 0.1 * Math.sin(f * 0.2 + seed) } });
const cheer = (at: XZ, turn: number, f: number, seed: number, face: Face = F_LAUGH): Pose3 => stand({ at, turn, face, dy: 1.5 * bounce(f, seed),
  hR: [0.45, 2.1 + 0.15 * Math.sin(f * 0.5 + seed), 0.2], hL: [-0.45, 2.1 + 0.15 * Math.sin(f * 0.5 + seed + 1), 0.2], head: { tilt: -0.08 } });
const W3 = (p: V3): [number, number, number] => [p[0] * D_SCALE, p[1] * D_SCALE, p[2] * D_SCALE];
const In = (p: XZ): XZ => [p[0] + SI[0], p[1] + SI[1]];
const Tn = (p: XZ): XZ => [p[0] + STI[0], p[1] + STI[1]];
const Bn = (p: XZ): XZ => [p[0] + BEACH[0], p[1] + BEACH[1]];
const ICE_LINE = wordsIn(240, 356);

/** shovelling: the kid swings a shovel toward `to` (m); the shovel goes from the right hand through the left hand */
const shovelling = (F: number, at: XZ, to: XZ, pr: Props, face: Face): Pose3 => {
  const t = towards(D2(at), D2(to)), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], ph = Math.sin(F * 0.35);
  const hR = local(hips, t, 0.25, 0.55 + 0.3 * ph, 0.45), hL = local(hips, t, -0.05, 0.25 + 0.3 * ph, 0.95);
  pr.shovel = [W3(hR), W3(local(hips, t, -0.2, -0.3 + 0.55 * ph, 2.2))];
  return stand({ at, turn: t, face: { ...face, blink: blinkAt(F, [40, 140, 900]) }, hRAt: hR, hLAt: hL, lean: [0, 0.12 - 0.08 * ph], head: { tilt: 0.12 } });
};
/** carrying an ice block in front of the chest */
const carrying = (F: number, at: XZ, turn: number, pr: Props, seed: number, face: Face): Pose3 => {
  const hips: V3 = [m2D(at[0]), 1.21 + bounce(F, seed), m2D(at[1])];
  (pr.carry ??= []).push(W3(local(hips, turn, 0, 0.85, 0.62)));
  return stand({ at, turn, face, dy: bounce(F, seed), hRAt: local(hips, turn, 0.3, 0.85, 0.55), hLAt: local(hips, turn, -0.3, 0.85, 0.55), weight: Math.floor((F + seed * 5) / 8) % 2 ? 1 : -1 });
};
const walk = (F: number, f0: number, f1: number, a: XZ, b: XZ): XZ => { const k = Math.min(1, Math.max(0, (F - f0) / (f1 - f0))); return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k]; };

export function scene(F: number): { actors: Actor[]; props: Props } {
  const A: Actor[] = [], s = shotAt(F), pr: Props = {}, add = (id: string, style: Style3, pose: Pose3) => A.push({ id, style, pose });
  switch (s) {
    case 0: add("kid", KID, shovelling(F, In([-1.35, 0.15]), In([-0.2, -1.0]), pr, F_FOCUS)); break;
    case 1: break;
    case 2: { const P: [XZ, Style3, number, number][] = [[[-1.3, -3.4], T1, 0.3, 1.2], [[-0.3, -4.0], T2, 0, 1.4], [[0.9, -3.5], T3, -0.3, 1], [[0.2, -2.9], T4, 0.1, F >= 191 ? 1.6 : 0.7]];
      P.forEach(([at, st, off, big], i) => add("t" + i, st, laugher(at, faceCam(at, F, off), F, i, big))); break; }
    case 3: { const at: XZ = [3.0, -2.6];
      add("ice", ICEMAN, stand({ at, turn: faceCam(at, F, 0.1), face: { ...F_SMUG, blink: blinkAt(F, [215]) }, hR: [0.35, 0.65, 0.35], hL: [-0.35, 0.65, 0.35], head: { turn: 0.45 * Math.sin(F * 0.42), tilt: 0.05 } })); break; }
    case 4: { const at: XZ = [3.0, -2.7], p = gest(F, 268, 4, 298, 5) + gest(F, 330, 4, 354, 4);
      add("ice", ICEMAN, stand({ at, turn: faceCam(at, F, 0.5), face: speak(F_ANGRY, F, ICE_LINE), hR: mix3([0.5, 0.35, 0.1], [1.1, 1.2, 0.7], Math.min(1, p)), hL: [-0.5, 0.4, 0.05], lean: [0, 0.06 * Math.min(1, p)], head: { tilt: 0.06 * Math.sin(F * 0.9) } }));
      const kt: XZ = [1.6, -2.1]; add("kid", KID, stand({ at: kt, turn: faceCam(kt, F, -0.6), face: { ...F_SAD, blink: blinkAt(F, [262, 330]) }, hR: [0.35, 0.5, 0.35], hL: [-0.35, 0.5, 0.35], head: { tilt: 0.15, turn: -0.3 } })); break; }
    case 5: { const at: XZ = [STONE.x + 1.6, STONE.z + 4.0];
      add("ice", ICEMAN, stand({ at, turn: faceCam(at, F, -0.2), face: { ...F_PROUD, blink: blinkAt(F, [380, 470]) }, hR: mix3([0.5, 0.33, 0.1], [1.2, 1.3, 0.2], gest(F, 400, 5, 505, 5)), hL: [-0.3, 0.8, 0.45], head: { tilt: -0.1 } })); break; }
    case 6: { const door: XZ = [STONE.x, STONE.z + 2.9];
      [[0.4, -2.6, 500, 600], [1.6, -2.0, 490, 590], [-0.6, -1.6, 515, 615], [0.8, -1.0, 505, 612]].forEach(([x, z, f0, f1], i) => { const st = [T1, T2, T3, T4][i], start: XZ = [x, z];
        const p = walk(F, f0, f1, start, [door[0] - 0.5 + 0.35 * i, door[1] + 0.4]); add("t" + i, st, carrying(F, p, towards(D2(start), D2(door)), pr, i, F_GRIN)); });
      const at: XZ = [STONE.x + 1.4, STONE.z + 3.4]; add("ice", ICEMAN, cheer(at, faceCam(at, F, -0.3), F, 2, F_PROUD)); break; }
    case 7: { const at: XZ = [-1.0, -3.0]; add("kid", KID, stand({ at, turn: faceCam(at, F, 0.2), face: { ...F_GRIN, blink: blinkAt(F, [585]) }, hR: [0.5, 1.95, 0.35], hL: [-0.5, 0.33, 0.1], head: { tilt: -0.15 } })); break; }
    case 10: { const at = Tn([1.0, 0.2]); add("ice", ICEMAN, stand({ at, turn: faceCam(at, F, 0.3), face: F >= 733 ? { ...F_SHOCK, blink: 0 } : F_SAD, hR: [0.6, 1.3 + 0.4 * gest(F, 735, 3, 742, 1), 0.4], hL: [-0.6, 1.3 + 0.4 * gest(F, 735, 3, 742, 1), 0.4], dy: -0.03 })); break; }
    case 11: { const P: [XZ, Style3][] = [[[3.4, -3.9], T1], [[4.6, -4.4], T2], [[5.7, -3.9], T3], [[4.9, -3.2], T4]];
      P.forEach(([at, st], i) => add("t" + i, st, stand({ at, turn: faceCam(at, F, 0.2 * (i - 1.5)), face: { ...F_SAD, blink: blinkAt(F, [760 + 9 * i]) }, hR: [0.4, 0.75, 0.4], hL: [-0.4, 0.75, 0.4], head: { tilt: 0.2 } })));
      break; }
    case 12: { const kid: XZ = [SHED.x + 0.1, SHED.z + 2.9];
      add("kid", KID, stand({ at: kid, turn: towards(D2(kid), D2([SHED.x, SHED.z])), face: F_SMUG, hR: mix3([0.5, 0.33, 0.1], [0.4, 1.1, 0.9], gest(F, 846, 6, 862, 6)), hL: mix3([-0.5, 0.33, 0.1], [-0.4, 1.1, 0.9], gest(F, 846, 6, 862, 6)) }));
      [[-1.9, -3.9, T1], [-6.2, -3.9, T2], [-5.4, -3.0, T4]].forEach(([x, z, st], i) => { const at: XZ = [x as number, z as number];
        add("t" + i, st as Style3, stand({ at, turn: towards(D2(at), D2([SHED.x, SHED.z + 1.8])), face: F >= 862 ? F_SHOCK : F_SAD, head: { tilt: -0.05 } })); }); break; }
    case 13: { add("kid", KID, F < 924 ? shovelling(F, In([1.1, -0.1]), In([0.3, -1.2]), pr, F_FOCUS) : cheer(In([1.1, -0.1]), faceCam(In([1.1, -0.1]), F), F, 0, F_LAUGH));
      [[-1.2, 0.3, T1], [-1.9, -0.4, T2]].forEach(([x, z, st], i) => { const at = In([x as number, z as number]); add("t" + i, st as Style3, F >= 924 ? cheer(at, faceCam(at, F, 0.3), F, i + 1) : stand({ at, turn: towards(D2(at), D2(In([0, -1.2]))), face: F_SHOCK })); });
      if (F >= 924) delete pr.shovel; break; }
    case 18: { const at = Bn([-0.9, 0.5]); add("kid", KID, stand({ at, turn: faceCam(at, F, 0.2), face: { ...F_SMUG, blink: blinkAt(F, [1320]) }, hR: [0.6, 1.75, 0.35], hL: [-0.3, 0.8, 0.45], head: { tilt: -0.08 } }));
      const ia = Bn([1.4, -1.6]); add("ice", ICEMAN, stand({ at: ia, turn: faceCam(ia, F, -0.4), face: F_SHEEP, head: { tilt: 0.15 } })); break; }
  }
  return { actors: A, props: pr };
}
