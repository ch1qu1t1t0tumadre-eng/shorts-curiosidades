// Autobus (3D, exterior near-real) · LAYOUT: "Why He Bolted Black Stripes On Every School Bus". Story invented; the reason is real: the black
// lines are rub rails, steel rails that stiffen the side of the bus and spread a side impact (floor, seat and window level).
import { makeCam, type Def } from "../real/Stage";
export const FPS = 30, FRAMES = 1599, WIDTH = 1080, HEIGHT = 1920, S = 0.62;
export const lin = (f: number, a: number, b: number) => Math.min(1, Math.max(0, (f - a) / (b - a)));
export const rp = (f: number, a: number, b: number) => { const k = lin(f, a, b); return k * k * (3 - 2 * k); };
// sites along x: the kid's yard (0), the rival's plant (R), the test track (T), the blueprint stage (B), the street (ST)
export const R = 70, T = 140, B = -200, ST = -80, STZ = 26.3, HX = T - 0.6;
export const boltX = (i: number) => -4.15 + i * 0.295;
// ---------- the pendulum: pivot over the point of contact ----------
export const PIV: [number, number, number] = [HX, 8.2, 1.95], LEN = 6.75, HALF = 0.65, T_HIT1 = 656, T_HIT2 = 883;
export const theta = (F: number) => { const drop = (hit: number, th: number) => th * Math.cos((Math.PI / 2) * Math.min(1, Math.max(0, (F - hit + 18) / 18)));
  if (F < 533) return 0.05 * Math.sin(F * 0.09);
  if (F < 599) return F < 573 ? 0.02 + 0.76 * rp(F, 534, 560) : 0.78 * Math.cos((Math.PI / 2) * 0.72 * lin(F, 573, 599) ** 1.6);
  if (F < 644) return 0.9 + 0.03 * Math.sin(F * 0.2);
  if (F < 713) return F < T_HIT1 ? drop(T_HIT1, 0.9) : -0.13 * rp(F, T_HIT1 - 1, T_HIT1 + 7) + 0.03 * Math.sin((F - T_HIT1) * 0.3) * Math.exp(-(F - T_HIT1) * 0.05);
  if (F < 790) return 0.3 + 0.05 * Math.sin(F * 0.12);
  if (F < 858) return 0.9 + 0.025 * Math.sin(F * 0.16);
  if (F < 875) return 0.9 * Math.cos((Math.PI / 2) * 0.6 * lin(F, 858, 875) ** 1.5);
  if (F < 951) { const u = F - T_HIT2; return u < 0 ? drop(T_HIT2, 0.75) : 0.46 * Math.abs(Math.sin(u * 0.085)) * Math.exp(-u * 0.022); }
  return 0.05 * Math.sin(F * 0.09); };
export const blockAt = (F: number): [number, number, number] => { const t = theta(F); return [PIV[0], PIV[1] - LEN * Math.cos(t), PIV[2] + LEN * Math.sin(t)]; };
export const dentK = (F: number) => (F < T_HIT1 - 1 ? 0 : F < T_HIT1 + 7 ? 0.95 * (1 - (1 - lin(F, T_HIT1 - 1, T_HIT1 + 7)) ** 2) : 0.95 - 0.05 * Math.sin((F - T_HIT1) * 0.6) * Math.exp(-(F - T_HIT1) * 0.12));
export const rockK = (F: number) => (F < T_HIT2 ? 0 : 0.085 * Math.sin((F - T_HIT2) * 0.32) * Math.exp(-(F - T_HIT2) * 0.045));
export const wrX = (F: number) => (F < 46 || F >= 1575 ? (F >= 1575 || F < 26 ? boltX(18) : boltX(18) + 0.295 * rp(F, 26, 31)) : boltX(4) + 0.295 * (Math.floor((F - 221) / 7) + rp(((F - 221) % 7), 4, 7)));
export const SHOTS: Def[] = [
  { f: 0, p0: [3.1, 1.72, 3.1], p1: [2.75, 1.66, 2.85], t0: [0.88, 1.28, 1.5], t1: [0.95, 1.28, 1.5], fov: 56, punch: [20], shake: [[1, 24, 0.012], [31, 45, 0.012]] },                    // S0 he bolts black stripes
  { f: 46, p0: [3.4, 1.7, 4.2], p1: [11.0, 2.3, 11.6], t0: [0.8, 1.45, 1.0], t1: [0.5, 1.5, 0.3], fov: 52, whip: 1, punch: [78] },                                                                 // S1 … all over a school bus
  { f: 97, p0: [1.9, 1.15, 5.4], p1: [1.75, 1.15, 4.8], t0: [1.2, 1.25, 2.2], t1: [1.2, 1.25, 2.2], fov: 48, whip: -1 },                                                                                 // S2 on purpose
  { f: 126, p0: [-1.0, 1.5, 6.0], p1: [-1.3, 1.45, 5.2], t0: [-1.5, 1.3, 2.7], t1: [-1.5, 1.3, 2.7], fov: 50, whip: 1, punch: [128] },                                                                // S3 Kid!
  { f: 158, p0: [5.6, 1.5, 10.0], p1: [5.2, 1.5, 9.2], t0: [2.9, 2.5, 1.5], t1: [2.9, 2.45, 1.5], fov: 50, whip: -1, punch: [192], shake: [[192, 218, 0.05]] },                                     // S4 a school bus, not a bumblebee
  { f: 221, p0: [boltX(4) + 1.5, 1.62, 3.4], p1: [boltX(11) + 1.6, 1.6, 3.3], t0: [boltX(4) - 0.3, 1.3, 1.5], t1: [boltX(11) - 0.3, 1.3, 1.5], fov: 54, whip: 1, shake: [[221, 270, 0.01]] },    // S5 he keeps bolting
  { f: 272, p0: [R + 7.8, 2.3, 10.4], p1: [R + 6.2, 1.9, 8.6], t0: [R + 0.9, 1.6, 0.3], t1: [R + 1.1, 1.5, 0.4], fov: 50, whip: -1 },                                                                    // S6 the other company
  { f: 339, p0: [R - 3.4, 1.75, 4.4], p1: [R - 0.1, 1.55, 4.5], t0: [R - 1.6, 1.45, 1.2], t1: [R + 1.6, 1.4, 1.5], fov: 50, whip: 1, punch: [366, 387] },                                             // S7 perfectly smooth. Shiny. Yellow.
  { f: 398, p0: [R + 1.0, 1.8, 9.4], p1: [R + 0.8, 1.6, 8.3], t0: [R, 1.75, 2.8], t1: [R, 1.75, 2.8], fov: 50, whip: -1 },                                                                                // S8 every school wants one
  { f: 438, p0: [T + 2.6, 0.9, 8.8], p1: [T + 2.0, 1.0, 7.7], t0: [HX + 0.2, 2.3, 1.9], t1: [HX + 0.2, 2.2, 1.9], fov: 54, whip: 1, punch: [455] },                                                      // S9 the crash test
  { f: 479, p0: [T + 2.3, 2.5, 0], p1: [T + 1.75, 2.45, 0], t0: [T - 1.4, 1.7, 0], t1: [T - 1.6, 1.75, 0], fov: 66, whip: -1 },                                                                            // S10 dummies
  { f: 533, p0: [T + 8.9, 2.1, 5.6], p1: [T + 8.4, 2.0, 5.2], t0: [HX, 2.6, 4.15], t1: [HX, 2.4, 3.6], fov: 66, whip: 1, punch: [570] },                                                      // S11 the block swings
  { f: 599, p0: [T + 4.6, 1.35, 7.0], p1: [T + 4.1, 1.35, 6.2], t0: [T + 2.1, 1.35, 2.8], t1: [T + 2.1, 1.35, 2.8], fov: 50, whip: -1 },                                                                // S12 the smooth bus goes first
  { f: 644, p0: [T + 5.7, 1.6, 6.6], p1: [T + 4.9, 1.6, 5.7], t0: [HX + 0.4, 1.65, 1.5], t1: [HX + 0.4, 1.6, 1.2], fov: 54, whip: 1, punch: [657], shake: [[656, 678, 0.14]] },                         // S13 the whole wall folds in
  { f: 679, p0: [T + 6.55, 1.5, 9.9], p1: [T + 6.45, 1.45, 9.7], t0: [T + 6, 1.16, 9], t1: [T + 6, 1.12, 9], fov: 42, whip: -1, punch: [688], shake: [[687, 700, 0.02]] },                              // S14 like a soda can
  { f: 713, p0: [T + 2.7, 1.4, 7.6], p1: [T + 2.3, 1.4, 6.8], t0: [T + 1.0, 1.45, 2.4], t1: [T + 0.9, 1.45, 2.4], fov: 52, whip: 1, punch: [745] },                                                       // S15 it's … supposed to do that
  { f: 790, p0: [T + 7.6, 1.9, 10.0], p1: [T + 6.9, 1.8, 9.0], t0: [T + 1.8, 1.65, 0.7], t1: [T + 1.9, 1.6, 0.8], fov: 50, whip: -1, punch: [808] },                                                      // S16 the kid's turn
  { f: 830, p0: [HX + 2.9, 2.2, 10.0], p1: [HX + 2.4, 2.4, 9.6], t0: [HX, 4.1, 7.1], t1: [HX, 3.8, 6.8], fov: 48, whip: 1, punch: [854] },                                                               // S17 same block. same speed.
  { f: 875, p0: [T + 6.2, 1.6, 7.2], p1: [T + 5.6, 1.6, 6.8], t0: [HX + 1.2, 1.7, 1.6], t1: [HX + 1.25, 1.65, 1.5], fov: 54, whip: -1, punch: [884, 925], shake: [[883, 908, 0.12]] },                // S18 it rocks … and holds
  { f: 950, p0: [T + 3.9, 1.5, 5.0], p1: [T + 3.5, 1.45, 4.4], t0: [T + 1.55, 1.35, 1.9], t1: [T + 1.55, 1.35, 1.9], fov: 50, whip: 1, punch: [982] },                                                     // S19 what kinda paint IS that?!
  { f: 1003, p0: [T + 1.9, 1.35, 5.0], p1: [T + 1.6, 1.3, 4.4], t0: [T + 1.0, 1.15, 1.9], t1: [T + 1.0, 1.15, 1.9], fov: 48, whip: -1, punch: [1026] },                                                // S20 it's not paint
  { f: 1051, p0: [T + 2.3, 1.62, 1.95], p1: [T + 0.9, 1.52, 1.72], t0: [T + 1.2, 1.42, 1.27], t1: [T - 0.2, 1.42, 1.27], fov: 46, whip: 1, punch: [1090] },                                              // S21 solid steel
  { f: 1118, p0: [T + 6.0, 1.9, 7.8], p1: [T + 5.3, 1.8, 6.9], t0: [T + 1.2, 1.6, 1.2], t1: [T + 1.3, 1.6, 1.3], fov: 50, whip: -1, punch: [1129] },                                                    // S22 rub rails
  { f: 1156, p0: [B + 6.2, 1.5, 11.6], p1: [B + 5.2, 1.5, 10.6], t0: [B + 0.1, 1.7, 0], t1: [B + 0.1, 1.7, 0], fov: 50, whip: 1, punch: [1177] },                                                      // S23 floor / seats / windows
  { f: 1195, p0: [B + 1.6, 1.6, 7.6], p1: [B + 0.8, 1.6, 6.9], t0: [B - 0.4, 1.55, 0.4], t1: [B - 0.6, 1.55, 0.4], fov: 48, punch: [1209] },
  { f: 1228, p0: [B - 5.6, 1.7, 9.6], p1: [B - 4.6, 1.7, 8.6], t0: [B - 0.4, 1.8, 0.4], t1: [B - 0.4, 1.8, 0.4], fov: 48, whip: -1, punch: [1241] },
  { f: 1263, p0: [B + 6.8, 2.5, 10.8], p1: [B + 5.8, 2.1, 9.6], t0: [B - 0.1, 1.6, 0.7], t1: [B + 0.1, 1.5, 0.7], fov: 50, whip: 1, punch: [1281], shake: [[1281, 1292, 0.05]] },                         // S26 the hit gets spread
  { f: 1359, p0: [6.4, 2.2, 10.2], p1: [5.7, 2.0, 8.9], t0: [1.4, 1.6, 0.7], t1: [1.7, 1.55, 0.8], fov: 53, whip: -1, punch: [1399] },                                                                // S27 a seatbelt around the outside
  { f: 1419, p0: [3.1, 1.55, 5.2], p1: [2.7, 1.5, 4.6], t0: [0.9, 1.35, 2.0], t1: [0.9, 1.35, 2.0], fov: 50, whip: 1, punch: [1457], shake: [[1457, 1466, 0.02]] },                                      // S28 never decoration
  { f: 1483, p0: [9.2, 1.0, 8.2], p1: [8.5, 0.9, 7.4], t0: [3.5, 2.2, 0.5], t1: [3.5, 2.3, 0.5], fov: 56, whip: -1, punch: [1492], shake: [[1492, 1502, 0.04]] },                                     // S29 armor
  { f: 1510, p0: [ST + 6.2, 1.6, STZ + 9.0], p1: [ST + 5.4, 1.5, STZ + 7.8], t0: [ST + 1.3, 1.6, STZ + 0.7], t1: [ST + 1.3, 1.6, STZ + 0.8], fov: 50, whip: 1, punch: [1541] },                  // S30 that's why school buses have black stripes
  { f: 1575, p0: [3.7, 1.85, 3.7], p1: [3.12, 1.73, 3.12], t0: [0.9, 1.28, 1.5], t1: [1.0, 1.28, 1.5], fov: 56, whip: -1 },                                                                              // S31 loop into S0
];
export const { cam, shotAt } = makeCam(SHOTS, FRAMES);
