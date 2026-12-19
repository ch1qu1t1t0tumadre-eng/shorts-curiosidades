// BigBen (3D, Golden-Gate line) · LAYOUT: words, the world (m, Westminster at half scale; the clock room at full scale), the shots.
// Facts (UK Parliament): pre-decimal pennies on the pendulum regulate the Great Clock — one penny = +0.4 s a day; the pendulum is 4.4 m and
// beats every 2 s; 1949 starlings on the minute hand slowed it by ~4.5 min; in 2009 a £5 coin took the place of three pennies. Characters invented.
export const FPS = 30, FRAMES = 1845, WIDTH = 1080, HEIGHT = 1920;
export const D_SCALE = 0.5;
export const m2D = (m: number) => m / D_SCALE;
export type W = { t: string; f0: number; f1: number };
export const WORDS: W[] = [{"t":"The","f0":2,"f1":5},{"t":"most","f0":9,"f1":14},{"t":"famous","f0":18,"f1":28},{"t":"clock","f0":30,"f1":37},{"t":"in","f0":39,"f1":40},{"t":"the","f0":42,"f1":44},{"t":"world...","f0":46,"f1":67},{"t":"is","f0":69,"f1":72},{"t":"kept","f0":74,"f1":78},{"t":"on","f0":81,"f1":83},{"t":"time","f0":88,"f1":97},{"t":"with","f0":99,"f1":102},{"t":"pocket","f0":104,"f1":113},{"t":"change.","f0":115,"f1":135},{"t":"London.","f0":143,"f1":164},{"t":"Inside","f0":171,"f1":185},{"t":"Big","f0":187,"f1":192},{"t":"Ben's","f0":195,"f1":201},{"t":"tower,","f0":203,"f1":219},{"t":"a","f0":222,"f1":224},{"t":"pendulum","f0":227,"f1":238},{"t":"four","f0":245,"f1":249},{"t":"and","f0":250,"f1":252},{"t":"a","f0":253,"f1":254},{"t":"half","f0":257,"f1":261},{"t":"meters","f0":263,"f1":272},{"t":"long","f0":275,"f1":284},{"t":"swings","f0":286,"f1":295},{"t":"once","f0":300,"f1":309},{"t":"every","f0":312,"f1":318},{"t":"two","f0":321,"f1":323},{"t":"seconds.","f0":328,"f1":351},{"t":"But","f0":352,"f1":353},{"t":"a","f0":355,"f1":358},{"t":"clock","f0":362,"f1":367},{"t":"this","f0":369,"f1":376},{"t":"big","f0":378,"f1":385},{"t":"drifts.","f0":392,"f1":418},{"t":"Heat,","f0":422,"f1":436},{"t":"cold,","f0":443,"f1":455},{"t":"even","f0":458,"f1":462},{"t":"wind","f0":466,"f1":475},{"t":"pushing","f0":480,"f1":489},{"t":"on","f0":490,"f1":492},{"t":"the","f0":494,"f1":496},{"t":"giant","f0":497,"f1":505},{"t":"hands.","f0":508,"f1":531},{"t":"So","f0":532,"f1":533},{"t":"when","f0":535,"f1":538},{"t":"it","f0":540,"f1":542},{"t":"starts","f0":547,"f1":552},{"t":"running","f0":556,"f1":561},{"t":"slow,","f0":567,"f1":579},{"t":"the","f0":580,"f1":582},{"t":"clock","f0":584,"f1":588},{"t":"keepers","f0":591,"f1":602},{"t":"don't","f0":603,"f1":609},{"t":"grab","f0":612,"f1":614},{"t":"a","f0":616,"f1":618},{"t":"screwdriver.","f0":620,"f1":646},{"t":"They","f0":648,"f1":651},{"t":"grab...","f0":653,"f1":673},{"t":"a","f0":675,"f1":676},{"t":"penny.","f0":677,"f1":697},{"t":"\"Sir,","f0":699,"f1":713},{"t":"the","f0":714,"f1":715},{"t":"empire's","f0":718,"f1":734},{"t":"clock","f0":738,"f1":743},{"t":"is","f0":745,"f1":750},{"t":"slow!\"","f0":757,"f1":773},{"t":"\"Fetch","f0":774,"f1":782},{"t":"the","f0":783,"f1":785},{"t":"engineers!\"","f0":787,"f1":815},{"t":"\"No,","f0":817,"f1":826},{"t":"sir.","f0":828,"f1":842},{"t":"Fetch","f0":846,"f1":849},{"t":"a","f0":852,"f1":854},{"t":"coin.\"","f0":860,"f1":875},{"t":"Here's","f0":877,"f1":882},{"t":"the","f0":884,"f1":886},{"t":"trick.","f0":887,"f1":905},{"t":"They","f0":907,"f1":909},{"t":"stack","f0":912,"f1":921},{"t":"old","f0":923,"f1":928},{"t":"pennies","f0":930,"f1":939},{"t":"on","f0":942,"f1":944},{"t":"a","f0":945,"f1":946},{"t":"little","f0":948,"f1":955},{"t":"tray","f0":958,"f1":965},{"t":"near","f0":967,"f1":969},{"t":"the","f0":972,"f1":974},{"t":"top","f0":976,"f1":981},{"t":"of","f0":983,"f1":985},{"t":"the","f0":987,"f1":988},{"t":"pendulum.","f0":990,"f1":1011},{"t":"One","f0":1013,"f1":1020},{"t":"extra","f0":1022,"f1":1032},{"t":"penny","f0":1034,"f1":1043},{"t":"lifts","f0":1045,"f1":1052},{"t":"its","f0":1055,"f1":1057},{"t":"balance","f0":1059,"f1":1068},{"t":"point","f0":1072,"f1":1075},{"t":"a","f0":1078,"f1":1080},{"t":"tiny","f0":1082,"f1":1092},{"t":"bit,","f0":1094,"f1":1108},{"t":"the","f0":1109,"f1":1110},{"t":"pendulum","f0":1112,"f1":1124},{"t":"swings","f0":1126,"f1":1133},{"t":"a","f0":1135,"f1":1138},{"t":"hair","f0":1141,"f1":1145},{"t":"faster...","f0":1147,"f1":1168},{"t":"and","f0":1169,"f1":1170},{"t":"the","f0":1172,"f1":1175},{"t":"clock","f0":1179,"f1":1184},{"t":"gains","f0":1185,"f1":1195},{"t":"two-fifths","f0":1199,"f1":1212},{"t":"of","f0":1213,"f1":1214},{"t":"a","f0":1215,"f1":1216},{"t":"second","f0":1218,"f1":1230},{"t":"every","f0":1232,"f1":1242},{"t":"day.","f0":1245,"f1":1258},{"t":"Too","f0":1260,"f1":1265},{"t":"fast?","f0":1270,"f1":1285},{"t":"Take","f0":1288,"f1":1290},{"t":"a","f0":1291,"f1":1292},{"t":"penny","f0":1293,"f1":1299},{"t":"off.","f0":1302,"f1":1315},{"t":"That's","f0":1318,"f1":1325},{"t":"it.","f0":1327,"f1":1341},{"t":"And","f0":1342,"f1":1343},{"t":"it's","f0":1345,"f1":1350},{"t":"not","f0":1352,"f1":1355},{"t":"the","f0":1357,"f1":1359},{"t":"only","f0":1362,"f1":1368},{"t":"weird","f0":1371,"f1":1378},{"t":"thing","f0":1380,"f1":1382},{"t":"up","f0":1385,"f1":1387},{"t":"there.","f0":1389,"f1":1403},{"t":"In","f0":1405,"f1":1408},{"t":"nineteen","f0":1410,"f1":1419},{"t":"forty-nine,","f0":1422,"f1":1445},{"t":"a","f0":1447,"f1":1449},{"t":"flock","f0":1450,"f1":1456},{"t":"of","f0":1458,"f1":1463},{"t":"starlings","f0":1468,"f1":1482},{"t":"landed","f0":1484,"f1":1491},{"t":"on","f0":1493,"f1":1495},{"t":"the","f0":1497,"f1":1498},{"t":"minute","f0":1500,"f1":1507},{"t":"hand...","f0":1513,"f1":1521},{"t":"and","f0":1524,"f1":1528},{"t":"slowed","f0":1530,"f1":1539},{"t":"Big","f0":1542,"f1":1544},{"t":"Ben","f0":1546,"f1":1553},{"t":"down","f0":1558,"f1":1562},{"t":"by","f0":1567,"f1":1572},{"t":"four","f0":1574,"f1":1576},{"t":"and","f0":1577,"f1":1578},{"t":"a","f0":1580,"f1":1581},{"t":"half","f0":1583,"f1":1590},{"t":"minutes.","f0":1592,"f1":1613},{"t":"So","f0":1618,"f1":1625},{"t":"yes,","f0":1629,"f1":1641},{"t":"they've","f0":1643,"f1":1650},{"t":"modernized","f0":1655,"f1":1668},{"t":"since","f0":1672,"f1":1675},{"t":"then.","f0":1678,"f1":1692},{"t":"In","f0":1693,"f1":1694},{"t":"two","f0":1696,"f1":1698},{"t":"thousand","f0":1701,"f1":1710},{"t":"nine,","f0":1712,"f1":1724},{"t":"they","f0":1726,"f1":1728},{"t":"replaced","f0":1731,"f1":1742},{"t":"three","f0":1746,"f1":1749},{"t":"of","f0":1750,"f1":1752},{"t":"the","f0":1754,"f1":1756},{"t":"pennies...","f0":1757,"f1":1775},{"t":"with","f0":1776,"f1":1777},{"t":"a","f0":1780,"f1":1784},{"t":"five-pound","f0":1788,"f1":1802},{"t":"coin.","f0":1805,"f1":1825}];
export const wordsIn = (a: number, b: number) => WORDS.filter((w) => w.f0 >= a && w.f0 < b);
export const sm = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };
export const rp = (f: number, a: number, b: number) => sm((f - a) / (b - a));
export const lin = (f: number, a: number, b: number) => Math.min(1, Math.max(0, (f - a) / (b - a)));

// ---------- the world (m) ----------
export const TW = 6;               // tower half-width (the tower stands at the origin; faces at ±TW)
export const DIALY = 33, DR = 3.3; // clock dial centre height and radius (the south face looks to +z)
export const RM: [number, number] = [600, 0];   // the clock room (a set far away)
export const GAL = 3.6;            // the keepers' gallery floor in the room
export const PIV: [number, number, number] = [RM[0], 5.0, RM[1] - 1.0];   // pendulum pivot
export const PLEN = 4.4;           // pendulum length
export const TRAY = 0.55;          // the penny tray: this far below the pivot
/** pendulum angle (rad): one beat every 2 s */
export const swing = (F: number) => 0.075 * Math.sin((Math.PI * F) / 60);
/** pennies on the tray (count) and whether the £5 coin is there */
export const pennies = (F: number) => F < 1288 ? (F >= 690 && F < 1013 ? 10 : 10) + (F >= 1022 && F < 1260 ? 1 : 0) : F < 1302 ? 11 - lin(F, 1290, 1300) : F < 1740 ? 10 : 10 - 3 * lin(F, 1740, 1770);
export const fiver = (F: number) => lin(F, 1782, 1800);
/** the minute hand angle (rad, clockwise from 12) */
export const minuteHand = (F: number) => { const base = 0.9 + F * 0.0006; return F >= 1447 && F < 1618 ? base - 0.18 * rp(F, 1530, 1600) : base; };
export const birds = (F: number) => F >= 1440 && F < 1618 ? lin(F, 1440, 1500) : 0;
export const evening = (F: number) => rp(F, 1338, 1350) * (1 - rp(F, 1612, 1624));

type V3 = [number, number, number];
export type Shot = { pos: V3; target: V3; fov: number; roll: number; blur: number; i: number };
type Def = { f: number; p0: V3; p1: V3; t0: V3; t1: V3; fov: number; roll?: number; punch?: number[]; whip?: number };
const R = (p: V3): V3 => [p[0] + RM[0], p[1], p[2] + RM[1]];
const TR: V3 = [PIV[0], PIV[1] - TRAY, PIV[2] + 0.15];
const D = (p: V3): V3 => [p[0], p[1] + DIALY, p[2] + TW];
export const SHOTS: Def[] = [
  { f: 0, p0: [10, 4, 60], p1: [8, 6, 52], t0: [0, DIALY - 2, 0], t1: [0, DIALY, 0], fov: 46, punch: [46] },                                         // S0 the most famous clock in the world
  { f: 99, p0: [TR[0] + 0.55, TR[1] + 0.25, TR[2] + 0.7], p1: [TR[0] + 0.45, TR[1] + 0.2, TR[2] + 0.55], t0: [TR[0], TR[1] + 0.05, TR[2]], t1: [TR[0], TR[1] + 0.05, TR[2]], fov: 40, whip: 1, punch: [115] }, // S1 … pocket change
  { f: 143, p0: [-70, 45, 150], p1: [-55, 40, 125], t0: [10, 18, 0], t1: [5, 20, 0], fov: 50, whip: -1 },                                    // S2 London
  { f: 171, p0: R([3.0, 2.0, -0.85]), p1: R([2.7, 2.2, -0.8]), t0: R([0, 4.4, -1]), t1: R([0, 1.3, -1]), fov: 58, whip: 1, punch: [245] },          // S3 inside the tower: a pendulum 4.5 m long
  { f: 286, p0: R([3.4, 1.4, -1.0]), p1: R([3.2, 1.5, -1.0]), t0: R([0, 2.4, -1]), t1: R([0, 2.4, -1]), fov: 54, punch: [321] },                 // S4 once every two seconds
  { f: 352, p0: D([2.5, -1.2, 9]), p1: D([2.0, -1.0, 8]), t0: D([0, 0, 0]), t1: D([0, 0, 0]), fov: 44, whip: -1 },                             // S5 a clock this big drifts
  { f: 422, p0: D([-2.5, 1.0, 8.5]), p1: D([-2.0, 0.8, 7.6]), t0: D([0, 0, 0]), t1: D([0, 0, 0]), fov: 48 },                                    // S6 heat, cold, wind on the hands
  { f: 532, p0: R([1.4, GAL + 1.2, 2.6]), p1: R([1.2, GAL + 1.15, 2.2]), t0: R([-0.4, GAL + 0.9, 0.2]), t1: R([-0.4, GAL + 0.9, 0.2]), fov: 48, whip: 1 },  // S7 the keepers don't grab a screwdriver
  { f: 648, p0: R([-0.1, GAL + 1.0, 1.5]), p1: R([-0.15, GAL + 1.0, 1.3]), t0: R([-0.4, GAL + 1.0, 0.2]), t1: R([-0.4, GAL + 1.0, 0.2]), fov: 44, punch: [677] },  // S8 they grab… a penny
  { f: 699, p0: R([2.2, GAL + 1.1, 3.0]), p1: R([2.0, GAL + 1.1, 2.7]), t0: R([1.2, GAL + 0.9, 1.0]), t1: R([1.2, GAL + 0.9, 1.0]), fov: 46, whip: -1 },  // S9 "Sir, the empire's clock is slow!"
  { f: 774, p0: R([1.0, GAL + 1.1, 3.6]), p1: R([0.9, GAL + 1.1, 3.3]), t0: R([2.0, GAL + 1.0, 1.6]), t1: R([2.0, GAL + 1.0, 1.6]), fov: 46, whip: 1 },    // S10 "Fetch the engineers!"
  { f: 817, p0: R([-1.4, GAL + 1.05, 1.9]), p1: R([-1.3, GAL + 1.05, 1.7]), t0: R([-0.4, GAL + 0.95, 0.2]), t1: R([-0.4, GAL + 0.95, 0.2]), fov: 44, whip: -1, punch: [860] }, // S11 "No, sir. Fetch a coin."
  { f: 877, p0: [TR[0] + 0.9, TR[1] + 0.3, TR[2] + 1.1], p1: [TR[0] + 0.7, TR[1] + 0.25, TR[2] + 0.8], t0: [TR[0], TR[1], TR[2]], t1: [TR[0], TR[1], TR[2]], fov: 44, whip: 1, punch: [958] }, // S12 pennies on a little tray
  { f: 1013, p0: R([4.6, 2.8, -1.0]), p1: R([4.4, 2.8, -1.0]), t0: R([0, 2.8, -1]), t1: R([0, 2.8, -1]), fov: 56, punch: [1045] },               // S13 one penny lifts its balance point
  { f: 1109, p0: R([-3.4, 1.6, 0.8]), p1: R([-3.2, 1.6, 0.6]), t0: R([0, 2.2, -1]), t1: R([0, 2.2, -1]), fov: 54, whip: -1, punch: [1147] },     // S14 it swings a hair faster
  { f: 1169, p0: D([1.2, 0.4, 6.4]), p1: D([1.0, 0.3, 5.8]), t0: D([0, 0, 0]), t1: D([0, 0, 0]), fov: 46, whip: 1, punch: [1199] },             // S15 the clock gains 2/5 of a second a day
  { f: 1260, p0: [TR[0] + 0.8, TR[1] + 0.35, TR[2] + 1.0], p1: [TR[0] + 0.7, TR[1] + 0.3, TR[2] + 0.85], t0: [TR[0], TR[1] + 0.05, TR[2]], t1: [TR[0], TR[1] + 0.05, TR[2]], fov: 44, whip: -1, punch: [1302] }, // S16 too fast? take a penny off
  { f: 1342, p0: [30, 20, 70], p1: [24, 24, 58], t0: [0, DIALY, 0], t1: [0, DIALY, 0], fov: 44, whip: 1 },                                     // S17 not the only weird thing… 1949
  { f: 1447, p0: D([3.6, 0.9, 6.4]), p1: D([3.1, 0.7, 5.6]), t0: D([1.1, -0.25, 0]), t1: D([1.1, -0.3, 0]), fov: 42, punch: [1468] },              // S18 starlings on the minute hand
  { f: 1524, p0: D([0.0, 0.6, 6.8]), p1: D([0.3, 0.5, 6.0]), t0: D([1.0, -0.3, 0]), t1: D([1.0, -0.45, 0]), fov: 44, punch: [1592] },             // S19 slowed it by 4½ minutes
  { f: 1618, p0: R([-1.2, GAL + 1.05, 1.8]), p1: R([-1.1, GAL + 1.05, 1.6]), t0: R([-0.4, GAL + 0.95, 0.2]), t1: R([-0.4, GAL + 0.95, 0.2]), fov: 44, whip: -1 },  // S20 so yes, they've modernized
  { f: 1693, p0: [TR[0] + 0.75, TR[1] + 0.35, TR[2] + 0.9], p1: [TR[0] + 0.55, TR[1] + 0.25, TR[2] + 0.65], t0: [TR[0], TR[1] + 0.05, TR[2]], t1: [TR[0], TR[1] + 0.05, TR[2]], fov: 44, whip: 1, punch: [1788, 1805] }, // S21 … a five-pound coin
];
export const shotAt = (F: number) => { let i = 0; for (let k = 0; k < SHOTS.length; k++) if (F >= SHOTS[k].f) i = k; return i; };
const lerp3 = (a: number[], b: number[], t: number) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t] as V3;
const ease = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * k * (k * (6 * k - 15) + 10) * 0.6 + k * 0.4; };
const push = (F: number, f: number) => F < f - 4 || F > f + 14 ? 0 : F < f ? (F - (f - 4)) / 4 : F < f + 7 ? 1 : 1 - (F - (f + 7)) / 7;
const W_LEN = 6;
export const cam = (F: number): Shot => {
  const i = shotAt(F), d = SHOTS[i], end = i + 1 < SHOTS.length ? SHOTS[i + 1].f : FRAMES, k = ease((F - d.f) / (end - d.f));
  let pos = lerp3(d.p0, d.p1, k); let target = lerp3(d.t0, d.t1, k);
  // close shots of the tray ride with the pendulum
  if (i === 1 || i === 12 || i === 16 || i === 21) { const a = swing(F), dx = Math.sin(a) * TRAY; pos = [pos[0] + dx, pos[1], pos[2]]; target = [target[0] + dx, target[1], target[2]]; }
  const p = (d.punch ?? []).reduce((a, f) => Math.max(a, push(F, f)), 0);
  if (p > 0) pos = lerp3(pos, target, 0.1 * p);
  const dr = Math.min(0.4, 0.008 * Math.hypot(pos[0] - target[0], pos[1] - target[1], pos[2] - target[2]));
  pos = [pos[0] + dr * Math.sin(F * 0.07), pos[1] + dr * 0.6 * Math.sin(F * 0.11 + 1), pos[2] + dr * Math.cos(F * 0.05)];
  let whip = 0; const nxt = SHOTS[i + 1];
  if (nxt?.whip && F > nxt.f - W_LEN) whip = nxt.whip * ((F - (nxt.f - W_LEN)) / W_LEN) ** 2;
  if (d.whip && F < d.f + W_LEN) whip = -d.whip * (1 - (F - d.f) / W_LEN) ** 2;
  if (whip) { const fx = target[0] - pos[0], fz = target[2] - pos[2], L = Math.hypot(fx, fz) || 1, dist = Math.hypot(fx, target[1] - pos[1], fz);
    target = [target[0] + (-fz / L) * whip * dist * 0.9, target[1], target[2] + (fx / L) * whip * dist * 0.9]; }
  return { pos, target, fov: d.fov, roll: (d.roll ?? 0) + 0.5 * Math.sin(F * 0.05) + 8 * whip, blur: Math.abs(whip), i };
};
