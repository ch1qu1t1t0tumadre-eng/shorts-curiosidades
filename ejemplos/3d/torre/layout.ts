// Torre (3D, Golden-Gate line) · LAYOUT: words, the world (m, Paris at half scale), the shots (whip-pans, eased moves).
// Story (true): 1887, 300 artists call the tower "useless and monstrous"; the press says Eiffel is mad; the lattice lets the wind through,
// the top moves only a few cm in storms, it leans away from the sun on hot days; the story goes that a famous critic lunched in it
// daily because it was the only place he couldn't see it. Characters invented, nobody named.
export const FPS = 30, FRAMES = 1935, WIDTH = 1080, HEIGHT = 1920;
export const D_SCALE = 0.5;
export const m2D = (m: number) => m / D_SCALE;
export type W = { t: string; f0: number; f1: number };
export const WORDS: W[] = [{"t":"This","f0":5,"f1":10},{"t":"man","f0":12,"f1":19},{"t":"built","f0":22,"f1":26},{"t":"the","f0":30,"f1":34},{"t":"tallest","f0":36,"f1":48},{"t":"tower","f0":50,"f1":60},{"t":"on","f0":62,"f1":70},{"t":"Earth...","f0":72,"f1":101},{"t":"and","f0":104,"f1":108},{"t":"filled","f0":112,"f1":115},{"t":"it","f0":118,"f1":120},{"t":"with","f0":122,"f1":125},{"t":"holes.","f0":127,"f1":156},{"t":"Paris,","f0":163,"f1":178},{"t":"eighteen","f0":181,"f1":187},{"t":"eighty-seven.","f0":192,"f1":221},{"t":"A","f0":223,"f1":226},{"t":"committee","f0":230,"f1":235},{"t":"of","f0":239,"f1":242},{"t":"three","f0":246,"f1":250},{"t":"hundred","f0":252,"f1":259},{"t":"artists","f0":262,"f1":276},{"t":"called","f0":280,"f1":283},{"t":"it","f0":286,"f1":288},{"t":"useless","f0":293,"f1":307},{"t":"and","f0":311,"f1":314},{"t":"monstrous.","f0":317,"f1":343},{"t":"A","f0":346,"f1":348},{"t":"gigantic","f0":349,"f1":370},{"t":"black","f0":374,"f1":382},{"t":"smokestack.","f0":386,"f1":418},{"t":"The","f0":419,"f1":420},{"t":"newspapers","f0":422,"f1":439},{"t":"said","f0":442,"f1":444},{"t":"the","f0":446,"f1":449},{"t":"engineer","f0":454,"f1":463},{"t":"had","f0":466,"f1":468},{"t":"gone","f0":473,"f1":478},{"t":"mad.","f0":484,"f1":497},{"t":"Even","f0":500,"f1":504},{"t":"his","f0":506,"f1":509},{"t":"own","f0":511,"f1":514},{"t":"riveters","f0":516,"f1":530},{"t":"joked","f0":533,"f1":538},{"t":"about","f0":540,"f1":547},{"t":"it.","f0":550,"f1":562},{"t":"Are","f0":564,"f1":566},{"t":"we","f0":569,"f1":571},{"t":"building","f0":576,"f1":581},{"t":"a","f0":583,"f1":586},{"t":"tower,","f0":592,"f1":605},{"t":"or","f0":606,"f1":607},{"t":"a","f0":610,"f1":611},{"t":"ladder","f0":612,"f1":622},{"t":"to","f0":624,"f1":626},{"t":"nowhere?","f0":630,"f1":655},{"t":"But","f0":657,"f1":658},{"t":"the","f0":660,"f1":662},{"t":"engineer","f0":667,"f1":679},{"t":"only","f0":682,"f1":689},{"t":"cared","f0":691,"f1":696},{"t":"about","f0":698,"f1":708},{"t":"one","f0":710,"f1":715},{"t":"thing.","f0":718,"f1":739},{"t":"The","f0":742,"f1":744},{"t":"wind.","f0":746,"f1":768},{"t":"So","f0":770,"f1":773},{"t":"he","f0":775,"f1":778},{"t":"kept","f0":780,"f1":792},{"t":"every","f0":794,"f1":804},{"t":"single","f0":806,"f1":816},{"t":"hole.","f0":826,"f1":836},{"t":"Eighteen","f0":838,"f1":850},{"t":"thousand","f0":857,"f1":871},{"t":"iron","f0":874,"f1":881},{"t":"pieces,","f0":889,"f1":902},{"t":"two","f0":905,"f1":907},{"t":"and","f0":910,"f1":911},{"t":"a","f0":912,"f1":914},{"t":"half","f0":917,"f1":919},{"t":"million","f0":926,"f1":938},{"t":"rivets,","f0":941,"f1":958},{"t":"and","f0":960,"f1":962},{"t":"so","f0":965,"f1":967},{"t":"much","f0":970,"f1":977},{"t":"empty","f0":982,"f1":986},{"t":"space","f0":992,"f1":998},{"t":"that","f0":1001,"f1":1003},{"t":"the","f0":1006,"f1":1008},{"t":"wind","f0":1013,"f1":1018},{"t":"just...","f0":1020,"f1":1039},{"t":"walks","f0":1042,"f1":1046},{"t":"through.","f0":1049,"f1":1070},{"t":"You","f0":1073,"f1":1075},{"t":"see,","f0":1078,"f1":1087},{"t":"a","f0":1090,"f1":1092},{"t":"solid","f0":1094,"f1":1104},{"t":"wall","f0":1106,"f1":1116},{"t":"catches","f0":1118,"f1":1128},{"t":"the","f0":1130,"f1":1133},{"t":"wind","f0":1136,"f1":1140},{"t":"like","f0":1142,"f1":1145},{"t":"a","f0":1147,"f1":1150},{"t":"sail.","f0":1151,"f1":1170},{"t":"A","f0":1172,"f1":1174},{"t":"lattice","f0":1175,"f1":1190},{"t":"lets","f0":1193,"f1":1195},{"t":"it","f0":1198,"f1":1202},{"t":"slip","f0":1204,"f1":1210},{"t":"right","f0":1212,"f1":1217},{"t":"past.","f0":1219,"f1":1246},{"t":"Then","f0":1248,"f1":1258},{"t":"the","f0":1260,"f1":1265},{"t":"first","f0":1270,"f1":1274},{"t":"big","f0":1277,"f1":1282},{"t":"storm","f0":1284,"f1":1296},{"t":"came.","f0":1301,"f1":1318},{"t":"The","f0":1320,"f1":1322},{"t":"tower","f0":1325,"f1":1339},{"t":"barely","f0":1343,"f1":1351},{"t":"moved.","f0":1361,"f1":1372},{"t":"Just","f0":1373,"f1":1378},{"t":"a","f0":1382,"f1":1385},{"t":"few","f0":1387,"f1":1390},{"t":"centimeters","f0":1392,"f1":1404},{"t":"at","f0":1406,"f1":1409},{"t":"the","f0":1411,"f1":1414},{"t":"very","f0":1417,"f1":1421},{"t":"top.","f0":1423,"f1":1442},{"t":"And","f0":1443,"f1":1445},{"t":"on","f0":1447,"f1":1450},{"t":"hot","f0":1453,"f1":1457},{"t":"summer","f0":1459,"f1":1466},{"t":"afternoons,","f0":1471,"f1":1492},{"t":"the","f0":1493,"f1":1495},{"t":"sunny","f0":1498,"f1":1507},{"t":"side","f0":1510,"f1":1512},{"t":"of","f0":1514,"f1":1516},{"t":"the","f0":1517,"f1":1519},{"t":"iron","f0":1522,"f1":1531},{"t":"grows,","f0":1532,"f1":1552},{"t":"and","f0":1553,"f1":1555},{"t":"the","f0":1558,"f1":1560},{"t":"whole","f0":1562,"f1":1570},{"t":"tower","f0":1577,"f1":1584},{"t":"leans","f0":1589,"f1":1594},{"t":"away","f0":1596,"f1":1603},{"t":"from","f0":1606,"f1":1608},{"t":"the","f0":1610,"f1":1613},{"t":"sun.","f0":1615,"f1":1636},{"t":"As","f0":1637,"f1":1642},{"t":"for","f0":1643,"f1":1644},{"t":"the","f0":1645,"f1":1646},{"t":"artists?","f0":1649,"f1":1675},{"t":"The","f0":1677,"f1":1678},{"t":"story","f0":1680,"f1":1690},{"t":"goes,","f0":1692,"f1":1711},{"t":"the","f0":1714,"f1":1716},{"t":"loudest","f0":1717,"f1":1728},{"t":"one","f0":1730,"f1":1738},{"t":"ate","f0":1741,"f1":1745},{"t":"lunch","f0":1747,"f1":1752},{"t":"inside","f0":1754,"f1":1764},{"t":"the","f0":1765,"f1":1766},{"t":"tower","f0":1769,"f1":1778},{"t":"almost","f0":1781,"f1":1793},{"t":"every","f0":1795,"f1":1802},{"t":"day...","f0":1805,"f1":1822},{"t":"because","f0":1824,"f1":1826},{"t":"it","f0":1828,"f1":1829},{"t":"was","f0":1831,"f1":1834},{"t":"the","f0":1836,"f1":1838},{"t":"only","f0":1841,"f1":1848},{"t":"place","f0":1852,"f1":1855},{"t":"in","f0":1858,"f1":1860},{"t":"Paris","f0":1862,"f1":1872},{"t":"where","f0":1874,"f1":1877},{"t":"he","f0":1879,"f1":1884},{"t":"couldn't","f0":1886,"f1":1894},{"t":"see","f0":1896,"f1":1898},{"t":"it.","f0":1901,"f1":1913}];
export const wordsIn = (a: number, b: number) => WORDS.filter((w) => w.f0 >= a && w.f0 < b);
export const sm = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };
export const rp = (f: number, a: number, b: number) => sm((f - a) / (b - a));
export const lin = (f: number, a: number, b: number) => Math.min(1, Math.max(0, (f - a) / (b - a)));

// ---------- the world (m) ----------
export const H = 160;                                         // the tower (half scale)
export const W0 = 30;                                         // half-width at the ground
export const halfW = (y: number) => W0 * Math.exp(-y / 53.4); // the curve of the legs (an exponential taper, like the real one)
export const LEGS_TOP = 62, P1 = 29, P2 = 60, P3 = 145;
export const RX: [number, number] = [600, 0];                 // the restaurant room (a set far away)
export const BOARD: [number, number] = [8, 62];               // the wind demonstration on the Champ
export const GIRDER: [number, number, number] = [0, 45, halfW(45) + 0.35];
/** how much of the tower is built (y of the clip plane) */
export const buildH = (F: number) => F < 163 || F >= 1000 || (F >= 346 && F < 419) ? H + 14 : 7 + 21 * rp(F, 222, 480) + 24 * rp(F, 480, 650) + (H + 14 - 52) * rp(F, 770, 1000);
export const storm = (F: number) => rp(F, 1244, 1262) * (1 - rp(F, 1436, 1446));
export const summer = (F: number) => rp(F, 1440, 1452) * (1 - rp(F, 1632, 1642));
export const lean = (F: number) => 0.022 * rp(F, 1575, 1625) * (1 - rp(F, 1632, 1642));   // away from the sun (-x), exaggerated

type V = [number, number, number];
export type Shot = { pos: V; target: V; fov: number; roll: number; blur: number; i: number };
type Def = { f: number; p0: V; p1: V; t0: V; t1: V; fov: number; roll?: number; punch?: number[]; whip?: number };
const R = (p: V): V => [p[0] + RX[0], p[1], p[2] + RX[1]];
const GZ = GIRDER[2];
export const SHOTS: Def[] = [
  { f: 0, p0: [0.3, 0.75, 130.2], p1: [0.25, 0.7, 129.6], t0: [0.4, 3.4, 120], t1: [0.4, 3.6, 120], fov: 48, punch: [36] },                    // S0 this man built
  { f: 50, p0: [3, 1.0, 132], p1: [2.5, 1.0, 129], t0: [0, 40, 0], t1: [0, 80, 0], fov: 62 },                                                      // S1 the tallest tower on Earth
  { f: 104, p0: [0, 1.6, -4], p1: [3, 1.6, -2], t0: [0, 120, 30], t1: [-6, 120, 28], fov: 70, whip: 1, punch: [127] },                              // S2 filled it with holes (looking up)
  { f: 163, p0: [110, 55, -200], p1: [95, 45, -170], t0: [0, 4, 10], t1: [0, 4, 10], fov: 50, whip: -1 },                                         // S3 Paris, 1887
  { f: 223, p0: [4.4, 1.5, 48.5], p1: [3.8, 1.45, 47.4], t0: [0, 1.3, 41], t1: [0, 1.3, 41], fov: 52, whip: 1 },                                 // S4 300 artists
  { f: 280, p0: [0.9, 1.3, 43.6], p1: [0.7, 1.3, 43.0], t0: [-0.2, 1.35, 40.6], t1: [-0.2, 1.35, 40.6], fov: 46, punch: [293, 317] },           // S5 useless and monstrous
  { f: 346, p0: [6, 5, 250], p1: [5, 5, 236], t0: [0, 80, 0], t1: [0, 82, 0], fov: 50, whip: -1, punch: [374] },                                   // S6 a gigantic black smokestack
  { f: 419, p0: [-2.4, 1.4, 30.5], p1: [-2.6, 1.4, 30.0], t0: [-3.6, 1.45, 28.2], t1: [-3.6, 1.45, 28.2], fov: 44, whip: 1, punch: [484] },     // S7 the newspapers: he's gone mad
  { f: 500, p0: [9, 47, GZ + 9], p1: [7, 46.5, GZ + 7], t0: [0, 45.3, GZ], t1: [0, 45.3, GZ], fov: 50, whip: -1 },                              // S8 even his own riveters
  { f: 564, p0: [3.0, 46.4, GZ + 5.4], p1: [2.6, 46.35, GZ + 4.8], t0: [0.4, 46.5, GZ], t1: [0.4, 46.45, GZ], fov: 46, punch: [630] },            // S9 "a ladder to nowhere?"
  { f: 657, p0: [-1.5, 1.1, 70.6], p1: [-1.3, 1.1, 70.0], t0: [-2.6, 1.45, 67.8], t1: [-2.6, 1.45, 67.8], fov: 44, whip: 1 },                   // S10 the engineer only cared about one thing
  { f: 742, p0: [-2.3, 1.2, 70.0], p1: [-2.4, 1.25, 69.6], t0: [-2.6, 1.75, 67.8], t1: [-2.6, 1.75, 67.8], fov: 40, punch: [746] },             // S11 the wind
  { f: 770, p0: [42, 2, 40], p1: [37, 6, 39], t0: [24, 22, 22], t1: [21, 34, 20], fov: 46, whip: -1 },                                    // S12 every single hole
  { f: 838, p0: [150, 30, 150], p1: [160, 40, 165], t0: [0, 60, 0], t1: [0, 75, 0], fov: 50 },                                                   // S13 18,000 iron pieces (it grows)
  { f: 905, p0: [1.9, 46.1, GZ + 3.4], p1: [1.5, 46.0, GZ + 3.0], t0: [-0.6, 45.5, GZ], t1: [-0.6, 45.5, GZ], fov: 44, whip: 1, punch: [941] }, // S14 2.5 million rivets
  { f: 960, p0: [-150, 50, 120], p1: [-130, 50, 110], t0: [0, 70, 0], t1: [0, 70, 0], fov: 56, whip: -1 },                                      // S15 the wind just walks through
  { f: 1073, p0: [BOARD[0] - 6.5, 1.8, BOARD[1] + 4.8], p1: [BOARD[0] - 5.8, 1.7, BOARD[1] + 4.2], t0: [BOARD[0], 1.2, BOARD[1] - 0.5], t1: [BOARD[0], 1.2, BOARD[1] - 0.5], fov: 52, whip: 1, punch: [1151] }, // S16 a solid wall: a sail
  { f: 1172, p0: [BOARD[0] - 5.0, 1.5, BOARD[1] + 6.5], p1: [BOARD[0] - 4.4, 1.45, BOARD[1] + 5.9], t0: [BOARD[0], 1.3, BOARD[1] + 1.6], t1: [BOARD[0], 1.3, BOARD[1] + 1.6], fov: 50, punch: [1204] }, // S17 a lattice lets it slip past
  { f: 1248, p0: [0, 25, 175], p1: [0, 22, 160], t0: [0, 70, 0], t1: [0, 75, 0], fov: 55, whip: -1 },                                          // S18 then the storm came
  { f: 1320, p0: [1.3, P2 + 2.0, 4.2], p1: [1.1, P2 + 2.0, 5.0], t0: [0, P2 + 1.7, 9.6], t1: [0, P2 + 1.7, 9.6], fov: 48, punch: [1343] },          // S19 the tower barely moved (the engineer on the 1st floor)
  { f: 1373, p0: [30, 2, 125], p1: [29, 2, 124], t0: [0, P3 + 4, 0], t1: [0, P3 + 4, 0], fov: 9, whip: 1, punch: [1392] },                     // S20 a few cm at the very top (long lens)
  { f: 1443, p0: [-160, 30, 160], p1: [-150, 30, 150], t0: [0, 70, 0], t1: [0, 72, 0], fov: 52, whip: -1 },                                     // S21 hot summer afternoons
  { f: 1493, p0: [halfW(8) + 12, 2, halfW(8) + 14], p1: [halfW(8) + 11, 2.5, halfW(8) + 12.5], t0: [halfW(8) - 2, 9, halfW(8) - 2], t1: [halfW(8) - 2, 10, halfW(8) - 2], fov: 45, whip: 1, punch: [1532] }, // S22 the sunny side grows
  { f: 1553, p0: [0, 30, 280], p1: [0, 30, 270], t0: [0, 80, 0], t1: [0, 80, 0], fov: 46, whip: -1 },                                          // S23 it leans away from the sun
  { f: 1637, p0: [-6.2, 1.4, 94], p1: [-6.0, 1.4, 93.4], t0: [-8.4, 1.4, 91.2], t1: [-8.4, 1.4, 91.2], fov: 46, whip: 1 },                     // S24 as for the artists?
  { f: 1677, p0: [-8.9, 1.6, 92.6], p1: [-8.9, 1.7, 91.0], t0: [-7.6, 3, 70], t1: [-7.4, 4, 70], fov: 50 },                                    // S25 the story goes (he walks to the tower)
  { f: 1714, p0: R([0.5, 1.35, 1.2]), p1: R([0.3, 1.3, 0.6]), t0: R([0, 0.9, -3.4]), t1: R([0, 0.9, -3.4]), fov: 48, whip: 1, punch: [1747] },   // S26 the loudest one ate lunch inside the tower
  { f: 1824, p0: R([1.4, 1.2, -1.4]), p1: R([1.0, 1.25, -2.0]), t0: R([-0.6, 1.4, -5]), t1: R([-0.8, 1.5, -5]), fov: 50, whip: -1 },            // S27 the only place in Paris…
  { f: 1874, p0: R([0.4, 1.1, -1.2]), p1: R([0.25, 1.05, -1.7]), t0: R([0, 0.95, -3.4]), t1: R([0, 0.95, -3.4]), fov: 44, punch: [1896] },       // S28 …where he couldn't see it
];
export const shotAt = (F: number) => { let i = 0; for (let k = 0; k < SHOTS.length; k++) if (F >= SHOTS[k].f) i = k; return i; };
const lerp3 = (a: number[], b: number[], t: number) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t] as V;
const ease = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * k * (k * (6 * k - 15) + 10) * 0.6 + k * 0.4; };
const push = (F: number, f: number) => F < f - 4 || F > f + 14 ? 0 : F < f ? (F - (f - 4)) / 4 : F < f + 7 ? 1 : 1 - (F - (f + 7)) / 7;
const W_LEN = 6;
export const cam = (F: number): Shot => {
  const i = shotAt(F), d = SHOTS[i], end = i + 1 < SHOTS.length ? SHOTS[i + 1].f : FRAMES, k = ease((F - d.f) / (end - d.f));
  let pos = lerp3(d.p0, d.p1, k); let target = lerp3(d.t0, d.t1, k);
  const p = (d.punch ?? []).reduce((a, f) => Math.max(a, push(F, f)), 0);
  if (p > 0) pos = lerp3(pos, target, 0.1 * p);
  const dr = Math.min(0.6, 0.008 * Math.hypot(pos[0] - target[0], pos[1] - target[1], pos[2] - target[2]));
  pos = [pos[0] + dr * Math.sin(F * 0.07), pos[1] + dr * 0.6 * Math.sin(F * 0.11 + 1), pos[2] + dr * Math.cos(F * 0.05)];
  const st = storm(F); if (st > 0) { const s = 0.25 * st; pos = [pos[0] + s * Math.sin(F * 1.3), pos[1] + s * Math.cos(F * 1.1), pos[2]]; }
  let whip = 0; const nxt = SHOTS[i + 1];
  if (nxt?.whip && F > nxt.f - W_LEN) whip = nxt.whip * ((F - (nxt.f - W_LEN)) / W_LEN) ** 2;
  if (d.whip && F < d.f + W_LEN) whip = -d.whip * (1 - (F - d.f) / W_LEN) ** 2;
  if (whip) { const fx = target[0] - pos[0], fz = target[2] - pos[2], L = Math.hypot(fx, fz) || 1, dist = Math.hypot(fx, target[1] - pos[1], fz);
    target = [target[0] + (-fz / L) * whip * dist * 0.9, target[1], target[2] + (fx / L) * whip * dist * 0.9]; }
  return { pos, target, fov: d.fov, roll: (d.roll ?? 0) + 0.5 * Math.sin(F * 0.05) + 8 * whip, blur: Math.abs(whip), i };
};
