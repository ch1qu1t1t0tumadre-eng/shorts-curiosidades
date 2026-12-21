// Tanque · THE ACTING: who is in each shot, their pose (D units, characters' group), the height they stand at and the props they hold.
import { local, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { talk, blinkAt, mix3, stepWalk, type StepPlan } from "../../kit/character/motion";
import { stance } from "../../examples/pirate_ship/acting";
import type { Style3 } from "../../kit/character/build";
import { KID, BOSS, BOSS_PURPLE, RIVAL, MAYOR, LADY1, LADY2, CREW, FIREMAN, CHILD, HATLESS, F_LAUGH, F_GRIN, F_SMUG, F_PROUD, F_SHOCK, F_MOCK, F_ANGRY, F_FOCUS, F_SHEEP, F_CONTENT, F_SAD } from "./cast";
import { m2D, D_SCALE, SHOTS, shotAt, wordsIn, TX, TOP, BX, TAP, SPOUT_Y, BTAP, HTAP, SALOON, BELL, KIDB, BOSSB, lin, rp, type W } from "./layout";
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
const YELL = wordsIn(538, 610), SEE = wordsIn(1422, 1500);
const [PX, PZ] = TAP;
/** a crouch with both hands on something (valve, bolt) */
const croucher = (at: XZ, t: number, hR: V3, hL: V3, face: Face, F: number, seed: number): Pose3 => {
  const hips: V3 = [m2D(at[0]), 0.85, m2D(at[1])];
  return { hips, turn: t, lean: [0, 0.3], head: { tilt: 0.1 }, footR: { p: local(hips, t, 0.34, -0.85, -0.15), heading: t - 0.3 }, footL: { p: local(hips, t, -0.34, -0.85, 0.1), heading: t + 0.3 },
    handR: hR, handL: hL, kneePoleR: local([0, 0, 0], t, 0.4, 0, 1), kneePoleL: local([0, 0, 0], t, -0.4, 0, 1), face: { ...face, blink: blink(F, seed) } };
};
const D3 = (x: number, y: number, z: number): V3 => [m2D(x), m2D(y), m2D(z)];

export function scene(F: number): { actors: Actor[]; props: Props } {
  const A: Actor[] = [], s = shotAt(F), pr: Props = {};
  const add = (id: string, style: Style3, pose: Pose3, y = 0) => A.push({ id, style, pose, dy: m2D(y) });
  const CW = TOP + 0.08;
  switch (s) {
    case 0: case 1: case 2: { const at: XZ = [TX + 4.05, 1.5], t = towards(at, [TX, 1.5]), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])];
      if (s === 0) { const tw = F < 62 ? 0.12 * Math.sin(F * 0.5) : 0, hR = local(hips, t, 0.2, 0.95 + tw, 0.62); pr.wrench = { p: W3(hR, CW), ry: t, rz: tw * 3 };
        add("kid", KID, stand({ at, turn: t, face: { ...(F < 62 ? F_FOCUS : F_PROUD), blink: blinkAt(F, [40]) }, hRAt: hR, hL: [-0.5, 0.45, 0.1], head: F < 62 ? { tilt: 0.05 } : { turn: 1.4 * rp(F, 62, 78), tilt: 0.1 } }), CW); }
      else add("kid", KID, stand({ at, turn: t + 1.6, face: { ...F_PROUD, blink: 0 }, hR: [0.6, 2.2 + 0.25 * Math.sin(F * 0.5), 0.3], hL: [-0.5, 0.45, 0.1] }), CW);
      break; }
    case 3: { const at: XZ = [0.4, -1.4], t = faceCam(at, F, 0.1), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.4, 1.0, 0.3);
      pr.sign = { p: W3([hR[0], hR[1] - 0.3, hR[2]]), ry: t }; add("mayor", MAYOR, stand({ at, turn: t, face: speak({ ...F_PROUD, blink: blinkAt(F, [280]) }, F, wordsIn(246, 336)), hRAt: hR, hL: [-0.6, 1.2, 0.4] }));
      [[-1.6, -0.6, CREW[0]], [2.2, -0.4, CREW[2]], [-0.8, 0.8, CREW[1]]].forEach(([x, z, st], i) => { const a: XZ = [x as number, z as number]; add("t" + i, st as Style3, watcher(a, towards(a, at), F, i + 3, F_FOCUS)); }); break; }
    case 4: { const t = faceCam(KIDB, F, 0.1), hips: V3 = [m2D(KIDB[0]), 1.21, m2D(KIDB[1])], hR = local(hips, t, 0.45, 0.9, 0.35); pr.wrench = { p: W3(hR), ry: t };
      add("kid", KID, stand({ at: KIDB, turn: t, face: { ...F_PROUD, blink: blinkAt(F, [370]) }, hRAt: hR, hL: [-0.55, 0.45, -0.05], head: { tilt: -0.1 } })); break; }
    case 5: case 6: case 7: { const purple = s >= 6, t = faceCam(BOSSB, F, 0.15); let pose: Pose3;
      if (s === 5) pose = stand({ at: BOSSB, turn: towards(BOSSB, [TX, 0]), face: { ...F_SHOCK, blink: 0 }, hR: [0.5, 0.4, 0.1], hL: [-0.5, 0.4, 0.1], head: { tilt: -0.55 * rp(F, 395, 440) }, lean: [0, -0.1] });
      else if (s === 6) pose = stand({ at: BOSSB, turn: t, face: { ...F_ANGRY, mouth: "line" }, hR: [0.55, 0.45, -0.05], hL: [-0.55, 0.45, -0.05], head: { tilt: 0.06 }, dy: 0.02 * Math.sin(F * 0.9) });
      else { const p = lin(F, 540, 550); pose = stand({ at: BOSSB, turn: t, face: speak(F_ANGRY, F, YELL), hR: mix3([0.5, 0.4, 0.1], [0.75, 2.0, 0.35], p), hL: mix3([-0.5, 0.4, 0.1], [-0.75, 2.0, 0.35], p), dy: 0.04 * Math.abs(Math.sin(F * 0.5)) }); }
      add("boss", purple ? BOSS_PURPLE : BOSS, pose);
      if (s >= 6) add("kid", KID, watcher(KIDB, towards(KIDB, BOSSB), F, 5, F_SHEEP)); else add("kid", KID, watcher(KIDB, towards(KIDB, BOSSB) + 0.3, F, 5, F_PROUD, "hips"));
      break; }
    case 8: { const at: XZ = [TX + 5.32, 0], t = -Math.PI / 2, y = 5.0 + 1.1 * lin(F, 612, 676), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], c = Math.sin(F * 0.25);
      add("kid", KID, stand({ at, turn: t, face: { ...F_SMUG, blink: blinkAt(F, [640]) }, hRAt: local(hips, t, 0.22, 1.75 + 0.15 * c, 0.42), hLAt: local(hips, t, -0.22, 1.75 - 0.15 * c, 0.42), head: { turn: 1.25 + 0.3 * Math.sin(F * 0.35) * (F > 620 && F < 660 ? 1 : 0), tilt: -0.05 } }), y); break; }
    case 9: case 10: { const ra: XZ = s === 9 ? [BX - 5.0, 2.0] : [BX - 4.4, 0.6];
      const rv = s === 9 && F < 733 ? watcher(ra, towards(ra, [BX, 0]), F, 4, F_SMUG, "hips") : s === 9 ? stand({ at: ra, turn: towards(ra, [BX, 0]) + 0.6, face: { ...F_GRIN, blink: 0 }, hR: [0.75, 1.3, 0.55], hL: [-0.55, 0.45, -0.05] })
        : stand({ at: ra, turn: faceCam(ra, F, 0.1), face: { ...F_LAUGH, blink: 0 }, hR: [0.75, 2.0, 0.35], hL: [-0.75, 2.0, 0.35], dy: 0.04 * Math.abs(Math.sin(F * 0.4)) });
      add("rv", RIVAL, rv);
      [[BX - 4.6, -2.4, CREW[0]], [BX - 6.0, -1.0, CREW[1]], [BX - 5.6, 3.2, CREW[2]]].forEach(([x, z, st], i) => { const a: XZ = [x as number, z as number];
        add("c" + i, st as Style3, F < 733 ? watcher(a, towards(a, [BX, 0]), F, i, F_FOCUS) : laugher(a, faceCam(a, F, 0.2), F, i, 0.8)); }); break; }
    case 11: { const ma: XZ = [BX - 3.72, -0.42]; add("mayor", MAYOR, stand({ at: ma, turn: 0.5, face: { ...F_CONTENT, blink: 0, mouth: "o", mouthOpen: 0.5 }, hR: [0.55, 0.45, -0.05], hL: [-0.55, 0.45, -0.05], lean: [0, 0.45], head: { tilt: 0.25 } }));
      const c1: XZ = [BX - 4.6, 1.3], c2: XZ = [BX - 3.2, 1.75]; add("k1", CHILD[0], laugher(c1, faceCam(c1, F, -0.3), F, 1, 1.2)); add("k2", CHILD[1], laugher(c2, faceCam(c2, F, 0.3), F, 2, 1.2));
      pr.spray = [[BX - 4.15, 0.26, 1.0], [BX - 3.75, 0.26, 1.45]]; break; }
    case 12: add("kid", KID, watcher(KIDB, towards(KIDB, [-30, 1.4]), F, 7, F_CONTENT, "crossed")); break;
    case 13: { const at: XZ = [-16.1, 3.8], t = faceCam(at, F, 0.05), hips: V3 = [m2D(at[0]), 1.21, m2D(at[1])], hR = local(hips, t, 0.62, 0.55, 0.5), hL = local(hips, t, 0.02, 0.55, 0.5);
      pr.paper = { p: W3([(hR[0] + hL[0]) / 2 + 0.2 * Math.sin(t), hR[1] + 0.15, (hR[2] + hL[2]) / 2 + 0.2 * Math.cos(t)]), ry: t };
      add("reader", CREW[2], stand({ at, turn: t, face: F_LAUGH, hRAt: hR, hLAt: hL, dy: bounce(F, 1) })); const b: XZ = [-17.2, 3.3]; add("lady", LADY1, laugher(b, faceCam(b, F, 0.4), F, 2, 1.1)); break; }
    case 14: { const walkers: [Style3, number, number, number][] = [[LADY1, 22, 0.6, 1034], [LADY2, 23.4, -0.6, 1038], [CREW[0], 25.5, 1.2, 1032], [MAYOR, 27, -0.2, 1040], [CREW[2], 29, 0.4, 1035], [LADY1, 30.6, -1.0, 1039], [CREW[1], 20, -1.4, 1036]];
      walkers.forEach(([st, x, z, f0], i) => add("w" + i, st, walkPose(F, [x, z], [x + 3.4, z], f0, 9, { ...F_GRIN, blink: blink(F, i) })));
      break; }
    case 16: { const at: XZ = [PX + 0.85, PZ + 0.7]; add("kid", KID, stand({ at, turn: faceCam(at, F, -0.25), face: { ...F_GRIN, blink: blinkAt(F, [1200]) }, hR: [0.55, 0.45, -0.05], hL: [-0.55, 0.45, -0.05], head: { tilt: -0.05 } })); break; }
    case 17: { const at: XZ = [PX + 0.48, PZ + 0.82], t = -Math.PI / 2; pr.bucket = { p: [PX, 0.43, PZ + 0.82], fill: lin(F, 1252, 1284) }; pr.jetFloor = 0.5;
      add("lady", LADY2, stand({ at, turn: t, face: { ...(F < 1280 ? F_SHOCK : F_GRIN), blink: 0 }, hRAt: D3(PX + 0.12, 0.56, PZ + 0.86), hLAt: D3(PX + 0.12, 0.56, PZ + 0.78), lean: [0, 0.1] })); break; }
    case 18: { const at: XZ = [PX, PZ + 2.05], hit = F >= 1349; add("man", hit ? HATLESS : CREW[2], stand({ at, turn: Math.PI, face: { ...(hit ? F_SHOCK : F_CONTENT), blink: 0 }, hR: hit ? [0.6, 1.9, 0.2] : [0.5, 0.4, 0.1], hL: hit ? [-0.6, 1.9, 0.2] : [-0.5, 0.4, 0.1], lean: [0, hit ? -0.15 : 0.18], head: { tilt: hit ? -0.3 : 0.15 } }));
      if (hit) { const k = (F - 1349) / 30; pr.hat = { p: [PX + 1.3 * k, 1.15 + 0.5 * k - 1.4 * k * k, PZ + 2.15 + 0.7 * k], r: [-3 * k, 4 * k, 0.5] }; } break; }
    case 19: case 20: { const ba: XZ = [PX - 1.4, PZ + 1.4], ka: XZ = [PX + 0.95, PZ + 1.0];
      add("boss", BOSS, s === 19 ? laugher(ba, faceCam(ba, F, 0.15), F, 2, 1.3) : stand({ at: ba, turn: towards(ba, [PX, PZ + 1.2]), face: speak(F_MOCK, F, SEE), hR: [0.95, 0.6, 0.6], hL: [-0.55, 0.45, -0.05], lean: [0, 0.08], head: { turn: -0.5, tilt: 0.05 } }));
      add("kid", KID, stand({ at: ka, turn: towards(ka, ba) + 0.4, face: { ...F_SMUG, blink: blinkAt(F, [1400, 1460]) }, hR: [-0.15, 0.95, 0.42], hL: [0.15, 0.9, 0.4] })); break; }
    case 21: { const at: XZ = [BX - 4.1, 0.95]; add("rv", RIVAL, stand({ at, turn: towards(at, [BTAP[0], 0]), face: { ...F_SAD, blink: blinkAt(F, [1530]) }, hR: [0.3, 1.35, 0.5], hL: [-0.2, 0.9, 0.42], head: { tilt: 0.3 } })); break; }
    case 22: case 23: { const fy = 4.8; pr.bucket = { p: [HTAP[0], fy + 0.15, HTAP[2] + 0.12], fill: 0.06 };
      if (s === 22) { const at: XZ = [HTAP[0] + 0.62, HTAP[2] + 0.55]; add("lady", LADY1, stand({ at, turn: towards(at, [HTAP[0], HTAP[2]]), face: { ...F_SAD, blink: blinkAt(F, [1620]) }, hR: [0.55, 0.45, -0.05], hL: [-0.55, 0.45, -0.05], head: { tilt: 0.3 } }), fy); }
      break; }
    case 25: { const at: XZ = [BELL[0] + 0.32, BELL[1] + 0.42], k = F >= 1774 ? Math.sin((F - 1774) * 0.32) : 0; pr.bell = 0.45 * k;
      add("fm", FIREMAN[0], stand({ at, turn: Math.PI, face: { ...F_SHOCK, blink: 0 }, hRAt: D3(BELL[0] + 0.3, 1.35 + 0.18 * k, BELL[1] + 0.02), hLAt: D3(BELL[0] + 0.3, 1.1 + 0.18 * k, BELL[1] + 0.02) })); break; }
    case 26: { const run: [Style3, number, number][] = [[LADY1, 1.6, 1808], [CREW[0], 2.6, 1812], [CREW[1], 0.8, 1816], [MAYOR, 3.4, 1810]];
      run.forEach(([st, z, f0], i) => add("r" + i, st, walkPose(F, [SALOON + 2 - 1.5 * i, z], [SALOON - 8 - 1.5 * i, z], f0, 10, { ...F_SHOCK, blink: 0 }, 1))); break; }
    case 27: { const v = 7 * lin(F, 1916, 1946); pr.valve = v; const fa: XZ = [BTAP[0] - 0.62, 0.0];
      add("f0", FIREMAN[0], croucher(fa, Math.PI / 2, D3(BTAP[0] + 0.02, BTAP[1] + 0.3 + 0.06 * Math.sin(v), 0.1), D3(BTAP[0] + 0.02, BTAP[1] + 0.3 - 0.06 * Math.sin(v), -0.1), F < 1918 ? F_FOCUS : F_ANGRY, F, 1));
      const na: XZ = [BX - 6.2, 1.1], t = -Math.PI / 2 + 0.3, hips: V3 = [m2D(na[0]), 1.21, m2D(na[1])], hR = local(hips, t, 0.15, 0.6, 0.55), hL = local(hips, t, -0.1, 0.62, 0.35);
      add("f1", FIREMAN[1], stand({ at: na, turn: t, face: { ...F_FOCUS, blink: blinkAt(F, [1890]) }, hRAt: hR, hLAt: hL })); const np = W3(hR); pr.hoseTo = np; pr.nozzleRy = t; break; }
    case 28: { const na: XZ = [SALOON + 4.2, 3.1], t = towards(na, [SALOON, 7]), hips: V3 = [m2D(na[0]), 1.21, m2D(na[1])], hR = local(hips, t, 0.12, 0.6, 0.55), hL = local(hips, t, -0.1, 0.62, 0.35);
      add("f1", FIREMAN[1], stand({ at: na, turn: t, face: { ...(F < 1985 ? F_FOCUS : F_SHOCK), blink: 0 }, hRAt: hR, hLAt: hL, head: { tilt: F > 1990 ? 0.35 : 0 } }));
      const np = W3(hR); pr.hoseTo = np; pr.nozzleRy = t; const dx = Math.sin(t), dz = Math.cos(t), up = 0.25, n = Math.hypot(1, up);
      pr.jets = [{ o: [np[0] + dx * 0.16, np[1] + 0.03, np[2] + dz * 0.16], d: [dx / n, up / n, dz / n], v: 1.05 - 0.15 * lin(F, 1960, 2000), r: 0.028, every: 0.012, floor: 0.02 }];
      const fb: XZ = [SALOON + 3.2, 2.2]; add("f0", FIREMAN[0], stand({ at: fb, turn: towards(fb, [SALOON, 7]) + 0.3, face: { ...F_SHOCK, blink: 0 }, hR: [0.6, 1.9, 0.2], hL: [-0.6, 1.9, 0.2] })); break; }
  }
  A.forEach((x) => { x.pose.face = { ...x.pose.face, blush: x.style === KID ? 0.75 : 0.4, shades: x.style === RIVAL && F < 1500 ? true : undefined }; });
  void SPOUT_Y; void LADY2; void protester;
  return { actors: A, props: pr };
}
