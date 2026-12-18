// Presa · THE ACTING: who is in each shot, their pose (D units, characters' group), the height they stand at and the props they hold.
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, mix3 } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { KID, RIVAL, BOSS, BOSS_PURPLE, CREW1, CREW2, CREW3, OFFICIAL, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_MOCK, F_ANGRY, F_SAD, F_FOCUS, F_SHEEP } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, wordsIn, KX, CREST, THICK, arcZ, lin, type W } from "./layout";
import type { Props } from "./set";

type XZ = [number, number];
export type Actor = { id: string; style: Style3; pose: Pose3; pivot?: V3; roll?: number; dy?: number };
const D2 = (p: XZ): XZ => [m2D(p[0]), m2D(p[1])];
const towards = (p: XZ, q: XZ) => Math.atan2(q[0] - p[0], q[1] - p[1]);
const camMid = (F: number): XZ => { const s = SHOTS[shotAt(F)]; return [(s.p0[0] + s.p1[0]) / 2, (s.p0[2] + s.p1[2]) / 2]; };
const faceCam = (at: XZ, F: number, off = 0) => towards(at, camMid(F)) + off;
const speak = (base: Face, f: number, words: W[]): Face => { const s = talk(f, words); return s.talking ? { ...base, mouth: "talk", talk: s.mouth } : base; };
const bounce = (f: number, seed = 0) => [0, 1, 2, 1][Math.floor((f + seed * 3) / 5) % 4] * 0.03;
const W3 = (p: V3, y0 = 0): V3 => [p[0] * D_SCALE, p[1] * D_SCALE + y0, p[2] * D_SCALE];
type St = { at: XZ; turn: number; face: Face; hR?: V3; hL?: V3; hRAt?: V3; hLAt?: V3; lean?: [number, number]; head?: Pose3["head"]; weight?: 1 | -1; dy?: number };
const stand = (o: St): Pose3 => {
  const p = stance({ at: D2(o.at), turn: o.turn, weight: o.weight ?? 1, open: 0.06, lean: o.lean, head: o.head, handR: o.hR ?? [0.5, 0.33, 0.1], handL: o.hL ?? [-0.5, 0.33, 0.1], handRAt: o.hRAt, handLAt: o.hLAt, face: o.face });
  if (o.dy) p.hips = [p.hips[0], p.hips[1] + o.dy, p.hips[2]];
  return p;
};
/** idle life: weight shifts and a slow sway so nobody stands like a statue */
const idle = (f: number, seed: number) => ({ weight: (Math.floor((f + seed * 37) / 70) % 2 ? 1 : -1) as 1 | -1, sway: 0.03 * Math.sin(f * 0.06 + seed) });
const watcher = (at: XZ, turn: number, f: number, seed: number, face: Face, arms: "down" | "crossed" | "hips" = "down"): Pose3 => {
  const id = idle(f, seed), hand: Record<string, [V3, V3]> = { down: [[0.45, 0.35, 0.2], [-0.45, 0.35, 0.2]], crossed: [[-0.15, 0.95, 0.42], [0.15, 0.9, 0.4]], hips: [[0.55, 0.45, -0.05], [-0.55, 0.45, -0.05]] };
  return stand({ at, turn: turn + id.sway, face: { ...face, blink: blinkAt(f, [seed * 41 % 90 + 300, seed * 53 % 90 + 900, seed * 29 % 90 + 2000]) }, weight: id.weight, hR: hand[arms][0], hL: hand[arms][1], head: { tilt: 0.04 * Math.sin(f * 0.05 + seed) } });
};
const cheer = (at: XZ, turn: number, f: number, seed: number, face: Face = F_LAUGH): Pose3 => stand({ at, turn, face, dy: 1.5 * bounce(f, seed),
  hR: [0.45, 2.1 + 0.15 * Math.sin(f * 0.5 + seed), 0.2], hL: [-0.45, 2.1 + 0.15 * Math.sin(f * 0.5 + seed + 1), 0.2], head: { tilt: -0.08 } });
const laugher = (at: XZ, turn: number, f: number, seed: number, big = 1): Pose3 => stand({ at, turn, face: { ...F_LAUGH, blink: 0 }, dy: big * bounce(f, seed), weight: seed % 2 ? 1 : -1,
  hR: [0.25, 0.55 + 0.05 * Math.sin(f * 0.8 + seed), 0.35], hL: [-0.55, 0.9 + 0.3 * big * (0.5 + 0.5 * Math.sin(f * 0.6 + seed)), 0.25], head: { tilt: -0.14 * big, turn: 0.1 * Math.sin(f * 0.2 + seed) } });
/** sitting on the parapet of the arch, facing downstream, feet dangling over the face of the dam */
const sitter = (x: number, f: number, seed: number, face: Face): Pose3 => {
  const z = arcZ(x) + THICK / 2 - 0.09, t = towards([0, 0], [-(x) * 0.08, 1]), hips: V3 = [m2D(KX + x), m2D(0.5) + 0.05, m2D(z) + 0.05], sw = 0.18 * Math.sin(f * 0.16 + seed * 1.7), sw2 = 0.18 * Math.sin(f * 0.16 + seed * 1.7 + 2.2);
  return { hips, turn: t, lean: [0, -0.05], head: { tilt: 0.05 * Math.sin(f * 0.07 + seed) },
    footR: { p: local(hips, t, 0.24, -1.0, 0.5 + sw), heading: t - 0.2 }, footL: { p: local(hips, t, -0.24, -1.0, 0.5 + sw2), heading: t + 0.2 },
    handR: local(hips, t, 0.55, 0.05, 0.05), handL: local(hips, t, -0.55, 0.05, 0.05), kneePoleR: local([0, 0, 0], t, 0.2, 0, 1), kneePoleL: local([0, 0, 0], t, -0.2, 0, 1),
    face: { ...face, blink: blinkAt(f, [2790 + seed * 11, 2860 + seed * 7]) } };
};
const K = (p: XZ): XZ => [p[0] + KX, p[1]];
const MOCK = wordsIn(751, 822), YELL = wordsIn(1222, 1283);

export function scene(F: number): { actors: Actor[]; props: Props } {
  const A: Actor[] = [], s = shotAt(F), pr: Props = {};
  const add = (id: string, style: Style3, pose: Pose3, crest = false) => A.push({ id, style, pose, dy: crest ? m2D(CREST) : 0 });
  const onCrest = (x: number): XZ => K([x, arcZ(x)]);
  switch (s) {
    case 0: { const at = onCrest(0), t = faceCam(at, F, -0.1), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])];
      add("kid", KID, stand({ at, turn: t, face: { ...F_SMUG, blink: blinkAt(F, [40]) }, hRAt: local(hips, t, 0.5, 0.05, 0.55), hLAt: local(hips, t, -0.5, 0.05, 0.55), lean: [0, 0.18], head: { tilt: -0.06 } }), true); break; }
    case 2: { const at: XZ = [31.2, 6.9]; add("off", OFFICIAL, stand({ at, turn: faceCam(at, F, 0.3), face: { ...F_PROUD, blink: blinkAt(F, [270]) }, hR: [1.0, 1.3, 0.3], hL: [-0.45, 0.35, 0.2] })); break; }
    case 3: { const at: XZ = [-10.0, 8.2]; add("rival", RIVAL, stand({ at, turn: faceCam(at, F, 0.4), face: { ...F_SMUG, blink: blinkAt(F, [380]) }, hR: mix3([0.45, 0.35, 0.2], [-0.4, 1.4, -0.3], lin(F, 420, 432)), hL: [-0.45, 0.85, 0.42], head: { tilt: -0.12 } })); break; }
    case 5: case 7: { const at: XZ = [-9.6, -2], t = s === 5 ? Math.PI / 2 : faceCam(at, F, 0.7), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])];
      if (s === 5) { const hR = local(hips, t, 0.13, 1.55, 0.66), hL = local(hips, t, -0.13, 1.55, 0.66); pr.bino = W3([(hR[0] + hL[0]) / 2, hR[1] + 0.06, (hR[2] + hL[2]) / 2]);
        add("rival", RIVAL, stand({ at, turn: t, face: F_FOCUS, hRAt: hR, hLAt: hL, head: { tilt: -0.05 } })); }
      else { const hR = local(hips, t, 0.32, 1.32, 0.62); pr.radio = W3(hR); add("rival", RIVAL, stand({ at, turn: t, face: speak(F_MOCK, F, MOCK), hRAt: hR, hL: [-0.5, 0.45, 0.1], head: { tilt: -0.1 + 0.05 * Math.sin(F * 0.6) } })); }
      break; }
    case 8: case 22: { const kt = onCrest(0); add("kid", KID, stand({ at: kt, turn: faceCam(kt, F), face: { ...F_PROUD, blink: blinkAt(F, [860, 2330]) }, hR: [0.55, 0.45, -0.05], hL: [-0.55, 0.45, -0.05], head: { tilt: -0.1 } }), true);
      if (s === 8) { const a = onCrest(-1.7), b = onCrest(1.9); add("c1", CREW1, watcher(a, faceCam(a, F, 0.3), F, 1, F_SMUG, "crossed"), true); add("c2", CREW2, watcher(b, faceCam(b, F, -0.3), F, 2, F_SHEEP), true); }
      break; }
    case 11: case 12: { const at = K([-10.6, -1.2]), purple = F >= 1190, p = s === 12 ? Math.min(1, lin(F, 1226, 1236)) : 0;
      add("boss", purple ? BOSS_PURPLE : BOSS, stand({ at, turn: faceCam(at, F, 0.15), face: s === 12 ? speak(F_ANGRY, F, YELL) : purple ? { ...F_ANGRY, mouth: "line" } : F_SHOCK,
        hR: mix3([0.5, 0.4, 0.1], [0.75, 2.0, 0.35], p), hL: mix3([-0.5, 0.4, 0.1], [-0.75, 2.0, 0.35], p), dy: s === 12 ? 0.04 * Math.abs(Math.sin(F * 0.5)) : 0, head: { tilt: purple ? 0.08 : -0.05 } }));
      const k = K([-9.0, -2.6]); add("kid", KID, watcher(k, towards(k, K([-10.6, -1.2])), F, 3, F_SHEEP)); break; }
    case 13: { const at = K([-11.1, 2.6]), t = faceCam(at, F, 0.05), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.3, 1.05, 0.5), hL = local(hips, t, -0.3, 1.05, 0.5);
      pr.paper = { p: W3([(hR[0] + hL[0]) / 2 + 0.25 * Math.sin(t), hR[1] + 0.42, (hR[2] + hL[2]) / 2 + 0.25 * Math.cos(t)]), ry: t };
      add("c3", CREW3, stand({ at, turn: t, face: F_LAUGH, hRAt: hR, hLAt: hL, dy: bounce(F, 1) }));
      const b = K([-12.0, 1.6]); add("c2", CREW2, laugher(b, faceCam(b, F, 0.4), F, 2, 1.2)); break; }
    case 14: [[-12.6, 3.0, CREW1, "crossed"], [-11.4, 4.0, CREW2, "hips"], [-13.2, 4.4, CREW3, "crossed"]].forEach(([x, z, st, arms], i) => { const at = K([x as number, z as number]);
      add("c" + i, st as Style3, watcher(at, faceCam(at, F, 0.2 * (i - 1)), F, i + 4, i === 1 ? F_SMUG : F_SHEEP, arms as "crossed")); }); break;
    case 15: { const at = K([10.15, 0.95]), t = towards(at, K([10.6, 1.6])), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])];
      const press = 0.06 * (Math.max(0, 1 - Math.abs(F - 1562) / 10) + Math.max(0, 1 - Math.abs(F - 1600) / 10));
      const top: V3 = [m2D(KX + 10.6), m2D(0.97) - press, m2D(1.6)];
      add("kid", KID, stand({ at, turn: t, face: { ...F_SMUG, blink: blinkAt(F, [1480]) }, hRAt: top, hL: [-0.5, 0.5, 0.1], lean: [0, 0.22], head: { tilt: 0.12 } })); void hips; break; }
    case 21: { const at: XZ = [-10.6, 6.6], t = faceCam(at, F, 0.1), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.45, 0.7, 0.35);
      pr.scissors = W3(hR); add("rival", RIVAL, stand({ at, turn: t, face: { ...F_SAD, blink: blinkAt(F, [2200]) }, hRAt: hR, hL: [-0.5, 0.3, 0.05], head: { tilt: 0.16 } })); break; }
    case 25: { const kt = onCrest(-0.6); add("kid", KID, stand({ at: kt, turn: towards(kt, K([-0.6, -12])), face: F_GRIN, hR: [0.55, 0.45, -0.05], hL: [-0.55, 0.45, -0.05] }), true); break; }
    case 26: case 28: [[-2.3, CREW1], [-0.8, KID], [0.7, CREW2], [2.2, CREW3]].forEach(([x, st], i) => add("s" + i, st as Style3, sitter(x as number, F, i, i === 1 ? F_GRIN : F_LAUGH), true)); break;
    case 27: { const at = K([-11.2, -2.9]), t = faceCam(at, F, 0.1), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.34, 0.45, 0.55), hL = local(hips, t, -0.34, 0.45, 0.55);
      pr.frame = { p: W3([(hR[0] + hL[0]) / 2, hR[1] + 0.05, (hR[2] + hL[2]) / 2 + 0.08]), ry: t };
      add("boss", BOSS, stand({ at, turn: t, face: { ...F_GRIN, blink: blinkAt(F, [2860]) }, hRAt: hR, hLAt: hL, head: { tilt: -0.06 } })); break; }
  }
  // looks: pink cheeks for the kid and the crews, sunglasses for the rival (until the flood)
  A.forEach((x) => { if (x.style === RIVAL) x.pose.face = { ...x.pose.face, shades: F < 2072 ? true : undefined, blush: 0.3 };
    else x.pose.face = { ...x.pose.face, blush: x.style === KID ? 0.75 : 0.4 }; });
  return { actors: A, props: pr };
}
