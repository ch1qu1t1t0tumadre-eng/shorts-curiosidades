// Ascensor (3D, interior near-real) · LAYOUT: "Why There's A Star On One Elevator Button". Story invented; the reason is real: the star
// marks the main entry level (ADA/ASME), raised + braille so it can be found by touch.
import { makeCam, type Def } from "../real/Stage";
export const FPS = 30, FRAMES = 1563, WIDTH = 1080, HEIGHT = 1920, S = 0.5;
export const lin = (f: number, a: number, b: number) => Math.min(1, Math.max(0, (f - a) / (b - a)));
export const rp = (f: number, a: number, b: number) => { const k = lin(f, a, b); return k * k * (3 - 2 * k); };
// the cab: x ±1.2, z ±1.1, y 0..2.6; the doors at z = 1.1; the panel on the right wall (x = 1.17) facing −x
export const PX = 1.165, PY = 1.3, PZ = 0.42;
/** panel layout (m, in the panel's plane): labels, two columns; `dy` between rows */
export const ROWS = [["6", "5"], ["4", "3"], ["2", "M"], ["1", "L"], ["G", "B"]];
export const BTN = (l: string): [number, number] => { for (let r = 0; r < ROWS.length; r++) for (let c = 0; c < 2; c++) if (ROWS[r][c] === l) return [c ? 0.17 : -0.05, 0.36 - r * 0.17]; return [0, 0]; };
export const STAR_L = "M";                      // in the kid's hotel the way out is M (and nobody would guess it)
/** a button of the wall panel in world coordinates (panel local +x → world −z… the panel faces −x) */
export const bw = (l: string, out = 0): [number, number, number] => { const [u, v] = BTN(l); return [PX - 0.03 - out, PY + v, PZ + u]; };
export const starW = (out = 0): [number, number, number] => { const [u, v] = BTN(STAR_L); return [PX - 0.03 - out, PY + v, PZ + u - 0.1]; };
// which place is behind the doors, whose cab it is and how open the doors are
export type Dest = "hall" | "laundry" | "garage" | "boiler" | "street";
export const destAt = (F: number): Dest => F < 226 || (F >= 263 && F < 452) ? "hall" : F < 573 ? "laundry" : F < 624 ? "garage" : F < 722 ? "boiler" : "street";
export const rivalCab = (F: number) => (F >= 263 && F < 722);
export const doorAt = (F: number) => F < 107 ? 0 : F < 226 ? rp(F, 108, 119) : F < 377 ? 0 : F < 403 ? 1 : F < 549 ? 0 : F < 573 ? rp(F, 549, 559) : F < 594 ? 0 : F < 624 ? rp(F, 594, 603) : F < 645 ? 0 : F < 722 ? rp(F, 645, 653) : F < 880 ? 0 : F < 1005 ? rp(F, 884, 906) : F < 1200 ? 0 : F < 1248 ? rp(F, 1204, 1218) : F >= 1444 && F < 1475 ? rp(F, 1446, 1458) : 0;
/** 1 = lights on, 0 = blackout (with the flicker as they go) */
export const power = (F: number) => F < 436 || F >= 1005 ? 1 : F < 450 ? ([1, 0.2, 0.9, 0.1, 0.05, 0.8, 0.1, 0][Math.floor((F - 436) / 2)] ?? 0) : 0;
export const MX = 60;                           // the four-panels wall (another set)
export const P4 = ["1", "L", "G", "M"];
export const p4x = (k: number) => MX + (k % 2 ? 0.43 : -0.43), p4y = (k: number) => (k < 2 ? 1.78 : 0.87);
const s = starW(), m = bw("M"), hx = PX;
export const SHOTS: Def[] = [
  { f: 0, p0: [0.74, 1.5, -0.06], p1: [0.8, 1.42, 0.04], t0: [1.06, 1.36, 0.62], t1: [1.08, 1.34, 0.6], fov: 58, punch: [38], shake: [[37, 46, 0.012]] },          // S0 he glues the star
  { f: 46, p0: [hx - 1.0, 1.42, PZ - 0.5], p1: [hx - 1.25, 1.45, PZ - 0.62], t0: [hx - 0.1, 1.28, PZ], t1: [hx - 0.1, 1.28, PZ], fov: 52, whip: 1, punch: [60] },                                                // S1 next to ONE button
  { f: 93, p0: [-0.3, 1.36, 1.06], p1: [-0.15, 1.34, 0.95], t0: [0.62, 1.08, 0.05], t1: [0.62, 1.1, 0.05], fov: 48, whip: -1 },                                                                              // S2 … on purpose
  { f: 117, p0: [0.35, 1.3, -1.6], p1: [0.2, 1.36, -1.2], t0: [0, 1.3, 1.4], t1: [0, 1.36, 1.3], fov: 50, whip: 1, punch: [122] },                                                                        // S3 A star?!
  { f: 158, p0: [0.0, 1.36, -2.2], p1: [0.05, 1.34, -1.9], t0: [0.2, 1.14, 0.4], t1: [0.2, 1.14, 0.4], fov: 50, whip: -1, punch: [196], shake: [[196, 222, 0.02]] },                              // S4 hotel, not a kindergarten
  { f: 226, p0: [-0.7, 1.3, -0.5], p1: [-0.5, 1.3, -0.35], t0: [1.0, 1.2, 0.35], t1: [1.0, 1.2, 0.35], fov: 54, whip: 1 },                                                                              // S5 he won't peel it off
  { f: 263, p0: [-1.0, 1.6, -2.3], p1: [-0.8, 1.45, -1.7], t0: [0.35, 1.25, 0.4], t1: [0.4, 1.25, 0.35], fov: 52, whip: -1 },                                                                          // S6 the hotel across the street
  { f: 323, p0: [hx - 0.95, 1.42, PZ - 0.35], p1: [hx - 0.7, 1.36, PZ - 0.2], t0: [hx, 1.3, PZ + 0.02], t1: [hx, 1.28, PZ + 0.02], fov: 48, whip: 1, punch: [354] },                                      // S7 perfect buttons. No star.
  { f: 377, p0: [0, 1.5, -2.4], p1: [0, 1.45, -2.1], t0: [0, 1.15, 0.6], t1: [0, 1.15, 0.6], fov: 54, whip: -1 },                                                                                      // S8 everybody loves them
  { f: 403, p0: [-0.5, 0.9, -1.9], p1: [-0.4, 0.95, -1.7], t0: [0.1, 1.65, 0.5], t1: [0.1, 1.6, 0.5], fov: 56, whip: 1 },                                                                              // S9 the lights go out
  { f: 453, p0: [-0.35, 1.42, 1.06], p1: [-0.22, 1.4, 1.0], t0: [0.4, 1.12, -0.1], t1: [0.42, 1.14, -0.1], fov: 50, whip: -1 },                                                                          // S10 a guest just wants to get outside
  { f: 532, p0: [hx - 0.5, 1.32, PZ - 0.3], p1: [hx - 0.42, 1.26, PZ - 0.22], t0: [hx, bw("1")[1], bw("1")[2]], t1: [hx, bw("1")[1], bw("1")[2]], fov: 44, whip: 1, punch: [543] },                    // S11 he hits 1
  { f: 550, p0: [-0.05, 1.5, -2.1], p1: [0.02, 1.45, -1.5], t0: [0, 1.15, 3], t1: [0, 1.12, 3], fov: 56, whip: -1 },                                                                                // S12 laundry room
  { f: 573, p0: [hx - 0.48, 1.12, PZ + 0.24], p1: [hx - 0.4, 1.08, PZ + 0.18], t0: [hx, bw("G")[1], bw("G")[2]], t1: [hx, bw("G")[1], bw("G")[2]], fov: 44, whip: 1, punch: [586] },                    // S13 he hits G
  { f: 595, p0: [0.05, 1.5, -2.1], p1: [-0.02, 1.45, -1.5], t0: [0, 1.15, 4], t1: [0, 1.12, 4], fov: 56, whip: -1 },                                                                                  // S14 parking garage
  { f: 624, p0: [hx - 0.45, 1.15, PZ - 0.05], p1: [hx - 0.36, 1.08, PZ + 0.02], t0: [hx, bw("B")[1], bw("B")[2]], t1: [hx, bw("B")[1], bw("B")[2]], fov: 44, whip: 1, punch: [637] },                  // S15 he hits B
  { f: 646, p0: [-0.05, 1.4, -2.1], p1: [0.02, 1.38, -1.4], t0: [0, 1.3, 4], t1: [0, 1.35, 4], fov: 58, whip: -1, shake: [[652, 672, 0.02]] },                                                         // S16 boiler room
  { f: 673, p0: [0.12, 1.3, 2.3], p1: [0.04, 1.3, 1.85], t0: [0, 1.12, 0.3], t1: [0, 1.16, 0.3], fov: 48, whip: 1, punch: [693], shake: [[692, 716, 0.03]] },                                          // S17 WHERE IS THE DOOR?!
  { f: 722, p0: [-0.55, 1.4, 1.05], p1: [-0.42, 1.36, 0.95], t0: [0.35, 1.2, 0.05], t1: [0.38, 1.2, 0.05], fov: 52, whip: -1 },                                                                        // S18 an old lady can't see either
  { f: 797, p0: [hx - 0.46, 1.52, PZ - 0.42], p1: [hx - 0.38, 1.38, PZ - 0.36], t0: [hx, 1.46, s[2] + 0.02], t1: [hx, 1.32, s[2] + 0.02], fov: 46, whip: 1 },                                           // S19 her finger runs down the buttons
  { f: 850, p0: [hx - 0.32, s[1] + 0.09, s[2] - 0.17], p1: [hx - 0.25, s[1] + 0.06, s[2] - 0.13], t0: [hx, s[1], s[2] + 0.01], t1: [hx, s[1], s[2] + 0.01], fov: 42, punch: [866] },                     // S20 … and finds the star
  { f: 884, p0: [0.5, 1.45, -1.7], p1: [0.25, 1.4, -1.3], t0: [0, 1.2, 3], t1: [0, 1.25, 3.4], fov: 56, whip: -1 },                                                                                    // S21 the doors open onto the street
  { f: 936, p0: [-0.75, 1.2, 4.7], p1: [-0.5, 1.2, 4.1], t0: [0.05, 1.05, 1.5], t1: [0.03, 1.02, 1.9], fov: 46, whip: 1, punch: [983] },                                                            // S22 Well, that was easy
  { f: 1005, p0: [MX - 0.5, 1.5, 3.5], p1: [MX - 0.2, 1.42, 2.75], t0: [MX, 1.3, 0], t1: [MX, 1.3, 0], fov: 50, whip: -1 },                                                                                      // S23 every building names its floors differently
  { f: 1077, p0: [p4x(0) - 0.14, p4y(0) + 0.06, 1.05], p1: [p4x(0) - 0.1, p4y(0) + 0.04, 0.92], t0: [p4x(0), p4y(0) - 0.06, 0], t1: [p4x(0), p4y(0) - 0.06, 0], fov: 42 },                                                                // S24 1
  { f: 1091, p0: [p4x(1) - 0.14, p4y(1) + 0.06, 1.05], p1: [p4x(1) - 0.1, p4y(1) + 0.04, 0.92], t0: [p4x(1), p4y(1) - 0.06, 0], t1: [p4x(1), p4y(1) - 0.06, 0], fov: 42 },                                                                // S25 L
  { f: 1106, p0: [p4x(2) - 0.14, p4y(2) + 0.06, 1.05], p1: [p4x(2) - 0.1, p4y(2) + 0.04, 0.92], t0: [p4x(2), p4y(2) - 0.06, 0], t1: [p4x(2), p4y(2) - 0.06, 0], fov: 42 },                                                                // S26 G
  { f: 1118, p0: [p4x(3) - 0.14, p4y(3) + 0.06, 1.05], p1: [p4x(3) - 0.1, p4y(3) + 0.04, 0.92], t0: [p4x(3), p4y(3) - 0.06, 0], t1: [p4x(3), p4y(3) - 0.06, 0], fov: 42 },                                                                // S27 M
  { f: 1132, p0: [MX - 0.75, 1.55, 2.0], p1: [MX + 0.1, 1.4, 2.7], t0: [MX - 0.05, 1.3, 0], t1: [MX, 1.3, 0], fov: 50, whip: 1, punch: [1139] },                                                // S28 the star always means the same thing
  { f: 1200, p0: [0.1, 1.45, -2.3], p1: [0.05, 1.4, -1.7], t0: [0.08, 1.2, 2], t1: [0.05, 1.2, 3], fov: 56, whip: -1, punch: [1230] },                                                              // S29 the floor with the way out
  { f: 1248, p0: [hx - 0.17, s[1] + 0.12, s[2] - 0.2], p1: [hx - 0.15, s[1] + 0.1, s[2] - 0.14], t0: [hx, s[1] - 0.005, s[2] + 0.01], t1: [hx, s[1] - 0.005, s[2] + 0.01], fov: 40, whip: 1, punch: [1262] },   // S30 it's raised
  { f: 1306, p0: [-0.9, 1.45, 1.0], p1: [-0.75, 1.42, 0.92], t0: [0.72, 1.08, 0.3], t1: [0.72, 1.1, 0.3], fov: 52, whip: -1 },                                                                        // S31 even if you can't see
  { f: 1341, p0: [hx - 0.36, s[1] + 0.12, s[2] - 0.28], p1: [hx - 0.3, s[1] + 0.09, s[2] - 0.22], t0: [hx - 0.02, s[1] + 0.03, s[2]], t1: [hx - 0.02, s[1] + 0.03, s[2]], fov: 46, whip: 1, punch: [1350] },   // S32 a lighthouse for your thumb
  { f: 1382, p0: [-0.35, 1.4, -1.9], p1: [-0.25, 1.38, -1.6], t0: [0.4, 1.12, 0.4], t1: [0.42, 1.12, 0.4], fov: 50, whip: -1, punch: [1428] },                                                      // S33 it was never a sticker
  { f: 1444, p0: [0, 1.55, -1.9], p1: [0, 1.62, -1.45], t0: [0, 1.75, 1.2], t1: [0, 1.85, 1.2], fov: 54, whip: 1, punch: [1457] },                                                                    // S34 it was the exit
  { f: 1475, p0: [-1.3, 1.45, -0.6], p1: [-1.0, 1.42, -0.45], t0: [0.95, 1.12, 0.05], t1: [1.0, 1.14, 0.06], fov: 48, whip: -1, punch: [1495] },                                                        // S35 that's why there's a star
  { f: 1530, p0: [0.68, 1.55, -0.18], p1: [0.74, 1.5, -0.06], t0: [1.04, 1.37, 0.62], t1: [1.06, 1.36, 0.62], fov: 58, whip: 1 },                             // S36 loop into S0
];
export const { cam, shotAt } = makeCam(SHOTS, FRAMES);
