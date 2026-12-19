// Brook (3D, Golden-Gate line) · LAYOUT: words, the world (m, the Brooklyn Bridge at half scale), the shots.
// Story (true): May 30 1883, a week after opening, a crush on the stairs and a scream started a panic: 12 died. People doubted the bridge.
// Barnum had offered to parade Jumbo for a $5,000 toll (declined). On May 17 1884 he led 21 elephants and 17 camels across, Jumbo last.
// The street "expert" is invented.
export const FPS = 30, FRAMES = 1995, WIDTH = 1080, HEIGHT = 1920;
export const D_SCALE = 0.5;
export const m2D = (m: number) => m / D_SCALE;
export type W = { t: string; f0: number; f1: number };
export const WORDS: W[] = [{"t":"Twenty-one","f0":2,"f1":16},{"t":"elephants","f0":20,"f1":33},{"t":"walked","f0":36,"f1":41},{"t":"across","f0":42,"f1":51},{"t":"this","f0":53,"f1":58},{"t":"bridge...","f0":60,"f1":84},{"t":"on","f0":88,"f1":91},{"t":"purpose.","f0":99,"f1":109},{"t":"New","f0":124,"f1":127},{"t":"York,","f0":129,"f1":144},{"t":"eighteen","f0":148,"f1":153},{"t":"eighty-three.","f0":158,"f1":187},{"t":"The","f0":188,"f1":189},{"t":"Brooklyn","f0":191,"f1":200},{"t":"Bridge","f0":202,"f1":211},{"t":"is","f0":213,"f1":216},{"t":"the","f0":218,"f1":222},{"t":"longest","f0":226,"f1":233},{"t":"suspension","f0":234,"f1":249},{"t":"bridge","f0":251,"f1":258},{"t":"on","f0":260,"f1":264},{"t":"Earth.","f0":267,"f1":287},{"t":"And","f0":290,"f1":293},{"t":"one","f0":296,"f1":298},{"t":"week","f0":300,"f1":304},{"t":"after","f0":307,"f1":311},{"t":"it","f0":313,"f1":316},{"t":"opens,","f0":318,"f1":336},{"t":"twenty","f0":341,"f1":347},{"t":"thousand","f0":351,"f1":362},{"t":"people","f0":364,"f1":376},{"t":"pack","f0":379,"f1":382},{"t":"the","f0":384,"f1":387},{"t":"walkway.","f0":390,"f1":413},{"t":"Someone","f0":418,"f1":422},{"t":"trips","f0":423,"f1":429},{"t":"on","f0":431,"f1":433},{"t":"the","f0":434,"f1":436},{"t":"stairs.","f0":438,"f1":462},{"t":"Someone","f0":466,"f1":469},{"t":"screams.","f0":473,"f1":498},{"t":"And","f0":501,"f1":502},{"t":"the","f0":504,"f1":507},{"t":"crowd","f0":510,"f1":520},{"t":"panics.","f0":524,"f1":551},{"t":"Twelve","f0":553,"f1":562},{"t":"people","f0":564,"f1":576},{"t":"die.","f0":581,"f1":600},{"t":"After","f0":604,"f1":609},{"t":"that,","f0":612,"f1":622},{"t":"half","f0":624,"f1":631},{"t":"the","f0":633,"f1":636},{"t":"city","f0":640,"f1":644},{"t":"is","f0":647,"f1":649},{"t":"sure","f0":652,"f1":656},{"t":"of","f0":659,"f1":662},{"t":"one","f0":664,"f1":669},{"t":"thing.","f0":671,"f1":691},{"t":"That","f0":694,"f1":698},{"t":"bridge","f0":704,"f1":711},{"t":"is","f0":713,"f1":716},{"t":"going","f0":719,"f1":722},{"t":"to","f0":726,"f1":729},{"t":"fall.","f0":733,"f1":751},{"t":"Every","f0":753,"f1":760},{"t":"street","f0":762,"f1":769},{"t":"corner","f0":771,"f1":778},{"t":"has","f0":780,"f1":784},{"t":"an","f0":786,"f1":787},{"t":"expert.","f0":789,"f1":809},{"t":"\"Steel","f0":811,"f1":818},{"t":"strings?","f0":822,"f1":840},{"t":"It'll","f0":841,"f1":844},{"t":"be","f0":847,"f1":849},{"t":"in","f0":850,"f1":851},{"t":"the","f0":852,"f1":853},{"t":"river","f0":856,"f1":862},{"t":"by","f0":864,"f1":867},{"t":"Christmas!\"","f0":869,"f1":896},{"t":"But","f0":899,"f1":900},{"t":"one","f0":902,"f1":907},{"t":"man","f0":909,"f1":916},{"t":"had","f0":918,"f1":920},{"t":"a","f0":927,"f1":930},{"t":"very","f0":933,"f1":936},{"t":"loud","f0":939,"f1":942},{"t":"idea.","f0":944,"f1":964},{"t":"The","f0":967,"f1":969},{"t":"circus","f0":971,"f1":980},{"t":"king,","f0":982,"f1":996},{"t":"P.T.","f0":998,"f1":1007},{"t":"Barnum.","f0":1009,"f1":1029},{"t":"He'd","f0":1030,"f1":1033},{"t":"actually","f0":1036,"f1":1044},{"t":"offered","f0":1047,"f1":1053},{"t":"to","f0":1054,"f1":1056},{"t":"do","f0":1058,"f1":1060},{"t":"this","f0":1062,"f1":1064},{"t":"before...","f0":1067,"f1":1089},{"t":"for","f0":1091,"f1":1093},{"t":"five","f0":1097,"f1":1100},{"t":"thousand","f0":1102,"f1":1111},{"t":"dollars.","f0":1114,"f1":1133},{"t":"The","f0":1136,"f1":1138},{"t":"bridge","f0":1141,"f1":1144},{"t":"company","f0":1151,"f1":1158},{"t":"said","f0":1161,"f1":1164},{"t":"no.","f0":1167,"f1":1184},{"t":"Now?","f0":1187,"f1":1203},{"t":"They","f0":1204,"f1":1207},{"t":"called","f0":1209,"f1":1213},{"t":"him","f0":1214,"f1":1216},{"t":"back.","f0":1218,"f1":1233},{"t":"For","f0":1238,"f1":1240},{"t":"free.","f0":1244,"f1":1269},{"t":"May","f0":1273,"f1":1273},{"t":"seventeenth,","f0":1276,"f1":1298},{"t":"eighteen","f0":1301,"f1":1309},{"t":"eighty-four.","f0":1311,"f1":1338},{"t":"Twenty-one","f0":1341,"f1":1349},{"t":"elephants","f0":1353,"f1":1367},{"t":"and","f0":1370,"f1":1373},{"t":"seventeen","f0":1376,"f1":1387},{"t":"camels","f0":1391,"f1":1404},{"t":"march","f0":1407,"f1":1413},{"t":"onto","f0":1417,"f1":1420},{"t":"the","f0":1422,"f1":1424},{"t":"bridge.","f0":1430,"f1":1447},{"t":"Thousands","f0":1449,"f1":1462},{"t":"watch","f0":1464,"f1":1471},{"t":"from","f0":1473,"f1":1476},{"t":"the","f0":1477,"f1":1478},{"t":"riverbanks,","f0":1482,"f1":1502},{"t":"waiting","f0":1507,"f1":1511},{"t":"for","f0":1513,"f1":1516},{"t":"the","f0":1517,"f1":1518},{"t":"crash.","f0":1520,"f1":1542},{"t":"And","f0":1544,"f1":1547},{"t":"last","f0":1550,"f1":1553},{"t":"of","f0":1556,"f1":1558},{"t":"all...","f0":1560,"f1":1578},{"t":"Jumbo.","f0":1579,"f1":1600},{"t":"About","f0":1606,"f1":1611},{"t":"six","f0":1613,"f1":1620},{"t":"tons","f0":1622,"f1":1631},{"t":"of","f0":1633,"f1":1636},{"t":"elephant.","f0":1638,"f1":1656},{"t":"The","f0":1658,"f1":1664},{"t":"biggest","f0":1667,"f1":1676},{"t":"animal","f0":1678,"f1":1687},{"t":"in","f0":1689,"f1":1691},{"t":"the","f0":1693,"f1":1696},{"t":"world.","f0":1698,"f1":1718},{"t":"He","f0":1720,"f1":1724},{"t":"stomps","f0":1727,"f1":1736},{"t":"across...","f0":1738,"f1":1761},{"t":"and","f0":1761,"f1":1762},{"t":"the","f0":1764,"f1":1767},{"t":"bridge","f0":1769,"f1":1782},{"t":"doesn't","f0":1786,"f1":1790},{"t":"even","f0":1791,"f1":1798},{"t":"blink.","f0":1800,"f1":1822},{"t":"The","f0":1826,"f1":1827},{"t":"next","f0":1830,"f1":1833},{"t":"morning,","f0":1836,"f1":1849},{"t":"New","f0":1851,"f1":1853},{"t":"Yorkers","f0":1856,"f1":1867},{"t":"were","f0":1870,"f1":1873},{"t":"back","f0":1876,"f1":1880},{"t":"on","f0":1881,"f1":1882},{"t":"the","f0":1884,"f1":1887},{"t":"walkway.","f0":1890,"f1":1908},{"t":"Even","f0":1909,"f1":1913},{"t":"the","f0":1914,"f1":1916},{"t":"guy","f0":1918,"f1":1922},{"t":"who","f0":1924,"f1":1927},{"t":"said","f0":1929,"f1":1931},{"t":"it'd","f0":1932,"f1":1936},{"t":"be","f0":1937,"f1":1938},{"t":"in","f0":1939,"f1":1940},{"t":"the","f0":1942,"f1":1944},{"t":"river","f0":1948,"f1":1951},{"t":"by","f0":1953,"f1":1956},{"t":"Christmas.","f0":1958,"f1":1980}];
export const wordsIn = (a: number, b: number) => WORDS.filter((w) => w.f0 >= a && w.f0 < b);
export const sm = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };
export const rp = (f: number, a: number, b: number) => sm((f - a) / (b - a));
export const lin = (f: number, a: number, b: number) => Math.min(1, Math.max(0, (f - a) / (b - a)));

// ---------- the world (m) ----------
export const TX = 120;            // the towers at x = ±TX (the bridge runs along x; the river flows along z)
export const TOP = 42;            // tower top
export const DECK = 20;           // roadway level
export const PROM = 21.6;         // the raised promenade (centre, |z| < 2)
export const BANK = 175;          // the river banks at |x| = BANK (land at y = 3)
export const STREET: [number, number] = [-235, 62];   // a Manhattan street corner near the bridge
export const OFFICE: [number, number] = [600, 0];      // the bridge company's office (a set far away, floor y = 0)
export const STAIRS = -150;      // the steps on the promenade near the Manhattan end (the crush)
/** the animal train: 21 elephants then (in the story) 17 camels; here camels go in front, Jumbo last */
export const N_ELE = 21, N_CAM = 6, GAP = 4.6, V = 0.038;   // m per frame (~1.1 m/s)
export const trainX = (i: number, F: number) => F < 1273 ? -10 + V * F - GAP * i : -40 + V * (F - 1273) - GAP * i;   // i = 0 front … last = Jumbo
export const N_TRAIN = N_ELE + N_CAM, JUMBO = N_TRAIN - 1;
export const jumboX = (F: number) => trainX(JUMBO, F);
export const dusk = (F: number) => rp(F, 1268, 1280) * (1 - rp(F, 1818, 1830));
export const panic = (F: number) => rp(F, 498, 506) * (1 - rp(F, 600, 606));

type V3 = [number, number, number];
export type Shot = { pos: V3; target: V3; fov: number; roll: number; blur: number; i: number };
type Def = { f: number; p0: V3; p1: V3; t0: V3; t1: V3; fov: number; roll?: number; punch?: number[]; whip?: number; shake?: number };
const J = (f: number, p: V3): V3 => [p[0] + jumboX(f), p[1], p[2]];
const T0 = (f: number, p: V3): V3 => [p[0] + trainX(8, f), p[1], p[2]];
const P = PROM;
export const SHOTS: Def[] = [
  { f: 0, p0: T0(0, [-5, P + 0.3, 7.2]), p1: T0(124, [-3, P + 0.4, 6.2]), t0: T0(0, [2, P + 1.5, 0]), t1: T0(124, [3, P + 1.6, 0]), fov: 50, punch: [88] },   // S0 21 elephants… on purpose
  { f: 124, p0: [-60, 70, 260], p1: [-40, 60, 230], t0: [0, 20, 0], t1: [0, 22, 0], fov: 50, whip: 1 },                                          // S1 New York, 1883
  { f: 188, p0: [TX - 14, P + 1, 9], p1: [TX - 12, P + 1, 8], t0: [TX, 34, 0], t1: [TX, 40, 0], fov: 62, whip: -1, punch: [260] },             // S2 the longest suspension bridge on Earth
  { f: 290, p0: [-30, P + 2.2, 4.4], p1: [-28, P + 2.0, 3.8], t0: [-20, P + 1, 0], t1: [-18, P + 1, 0], fov: 50, whip: 1, punch: [364] },          // S3 20,000 people pack the walkway
  { f: 418, p0: [STAIRS + 2.8, P + 0.9, 3.6], p1: [STAIRS + 2.5, P + 0.85, 3.2], t0: [STAIRS - 0.3, P + 0.5, 0], t1: [STAIRS - 0.3, P + 0.4, 0], fov: 46, whip: -1 },  // S4 someone trips on the stairs
  { f: 466, p0: [STAIRS - 0.2, P + 1.0, 2.0], p1: [STAIRS - 0.3, P + 1.0, 1.8], t0: [STAIRS - 1.6, P + 1.05, 0.3], t1: [STAIRS - 1.6, P + 1.05, 0.3], fov: 44, punch: [473] }, // S5 someone screams
  { f: 501, p0: [STAIRS - 18, P + 9, 18], p1: [STAIRS - 15, P + 7.5, 15], t0: [STAIRS, P, 0], t1: [STAIRS, P, 0], fov: 50, shake: 1 },            // S6 the crowd panics
  { f: 604, p0: [STREET[0] + 5, 4.4, STREET[1] + 6], p1: [STREET[0] + 4.4, 4.4, STREET[1] + 5.4], t0: [STREET[0], 4.3, STREET[1]], t1: [STREET[0], 4.3, STREET[1]], fov: 50, whip: 1 }, // S7 half the city is sure
  { f: 694, p0: [-TX + 12, 4, 26], p1: [-TX + 10, 4, 24], t0: [-TX, 34, 0], t1: [-TX, 34, 0], fov: 56, roll: -6, whip: -1, punch: [733] },     // S8 that bridge is going to fall
  { f: 753, p0: [STREET[0] - 4, 4.6, STREET[1] + 9], p1: [STREET[0] - 3.4, 4.5, STREET[1] + 8], t0: [STREET[0] - 2, 4.4, STREET[1] + 2], t1: [STREET[0] - 2, 4.4, STREET[1] + 2], fov: 50, whip: 1 }, // S9 every street corner has an expert
  { f: 811, p0: [STREET[0] - 1.2, 4.9, STREET[1] + 5.2], p1: [STREET[0] - 1.4, 4.9, STREET[1] + 4.8], t0: [STREET[0] - 2, 4.9, STREET[1] + 2], t1: [STREET[0] - 2, 4.9, STREET[1] + 2], fov: 46, punch: [822, 869] }, // S10 "in the river by Christmas!"
  { f: 899, p0: [-BANK - 22.4, 4.4, 56.8], p1: [-BANK - 22.6, 4.4, 55.9], t0: [-BANK - 24, 4.5, 52], t1: [-BANK - 24, 4.6, 52], fov: 48, whip: -1, punch: [998] }, // S11 the circus king, P.T. Barnum
  { f: 1030, p0: [-BANK - 22.2, 4.4, 55.6], p1: [-BANK - 22.4, 4.4, 55.2], t0: [-BANK - 24, 4.5, 52], t1: [-BANK - 24, 4.5, 52], fov: 44, punch: [1097] }, // S12 … for $5,000
  { f: 1136, p0: [OFFICE[0] + 1.6, 1.3, OFFICE[1] + 3.6], p1: [OFFICE[0] + 1.4, 1.3, OFFICE[1] + 3.2], t0: [OFFICE[0], 1.1, OFFICE[1]], t1: [OFFICE[0], 1.1, OFFICE[1]], fov: 46, whip: 1, punch: [1167] }, // S13 the bridge company said no
  { f: 1187, p0: [OFFICE[0] - 0.65, 1.5, OFFICE[1] + 5.0], p1: [OFFICE[0] - 0.55, 1.5, OFFICE[1] + 4.5], t0: [OFFICE[0] - 0.65, 1.1, OFFICE[1] - 0.9], t1: [OFFICE[0] - 0.65, 1.1, OFFICE[1] - 0.9], fov: 50, punch: [1244] }, // S14 called him back… for free
  { f: 1273, p0: [-120, 50, 180], p1: [-100, 40, 150], t0: [-40, 18, 0], t1: [-30, 18, 0], fov: 50, whip: -1 },                                // S15 May 17, 1884
  { f: 1341, p0: T0(1341, [6, P + 0.9, 7]), p1: T0(1449, [4, P + 1.0, 6.4]), t0: T0(1341, [0, P + 1.4, 0]), t1: T0(1449, [1, P + 1.4, 0]), fov: 52, whip: 1 }, // S16 21 elephants and 17 camels
  { f: 1449, p0: [-BANK - 17, 4.6, 52], p1: [-BANK - 16, 4.6, 51], t0: [-60, 24, 0], t1: [-50, 24, 0], fov: 50, whip: -1 },                       // S17 thousands watch from the riverbanks
  { f: 1544, p0: J(1544, [5, P + 0.1, 6.8]), p1: J(1606, [3.5, P + 0.1, 6.2]), t0: J(1544, [0.8, P + 2.3, 0]), t1: J(1606, [0.8, P + 2.3, 0]), fov: 54, whip: 1, punch: [1579] }, // S18 last of all… Jumbo
  { f: 1606, p0: J(1606, [-1, P + 1.3, 8.5]), p1: J(1720, [1, P + 1.3, 8.0]), t0: J(1606, [0.4, P + 1.8, 0]), t1: J(1720, [0.4, P + 1.8, 0]), fov: 50, punch: [1622, 1698] }, // S19 six tons, the biggest animal in the world
  { f: 1720, p0: [jumboX(1720) - 40, 14, 70], p1: [jumboX(1720) - 30, 15, 62], t0: [jumboX(1720), 21, 0], t1: [jumboX(1780), 22, 0], fov: 46, whip: -1, punch: [1727, 1800] }, // S20 he stomps across… doesn't even blink
  { f: 1826, p0: [40, P + 2.6, 5], p1: [37, P + 2.4, 4.4], t0: [30, P + 1.1, 0], t1: [28, P + 1.1, 0], fov: 50, whip: 1 },                    // S21 the next morning, back on the walkway
  { f: 1909, p0: [26.5, P + 1.1, 3.4], p1: [25.4, P + 1.15, 2.9], t0: [24, P + 1.1, 0], t1: [22.8, P + 1.1, 0], fov: 46, punch: [1958] },     // S22 even the guy who said…
];
export const shotAt = (F: number) => { let i = 0; for (let k = 0; k < SHOTS.length; k++) if (F >= SHOTS[k].f) i = k; return i; };
const lerp3 = (a: number[], b: number[], t: number) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t] as V3;
const ease = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * k * (k * (6 * k - 15) + 10) * 0.6 + k * 0.4; };
const push = (F: number, f: number) => F < f - 4 || F > f + 14 ? 0 : F < f ? (F - (f - 4)) / 4 : F < f + 7 ? 1 : 1 - (F - (f + 7)) / 7;
const W_LEN = 6;
/** Jumbo's stomps (frames) — the camera thumps a little */
export const stomp = (F: number) => { const ph = ((F - 1500) % 21 + 21) % 21; return F >= 1544 && F < 1826 ? Math.max(0, 1 - ph / 5) : 0; };
export const cam = (F: number): Shot => {
  const i = shotAt(F), d = SHOTS[i], end = i + 1 < SHOTS.length ? SHOTS[i + 1].f : FRAMES, k = ease((F - d.f) / (end - d.f));
  let pos = lerp3(d.p0, d.p1, k); let target = lerp3(d.t0, d.t1, k);
  const p = (d.punch ?? []).reduce((a, f) => Math.max(a, push(F, f)), 0);
  if (p > 0) pos = lerp3(pos, target, 0.1 * p);
  const dr = Math.min(0.5, 0.008 * Math.hypot(pos[0] - target[0], pos[1] - target[1], pos[2] - target[2]));
  pos = [pos[0] + dr * Math.sin(F * 0.07), pos[1] + dr * 0.6 * Math.sin(F * 0.11 + 1), pos[2] + dr * Math.cos(F * 0.05)];
  const sh = (d.shake ? 0.12 : 0) + (i >= 18 && i <= 19 ? 0.05 * stomp(F) : 0);
  if (sh) pos = [pos[0] + sh * Math.sin(F * 1.9), pos[1] + sh * Math.cos(F * 2.3), pos[2]];
  let whip = 0; const nxt = SHOTS[i + 1];
  if (nxt?.whip && F > nxt.f - W_LEN) whip = nxt.whip * ((F - (nxt.f - W_LEN)) / W_LEN) ** 2;
  if (d.whip && F < d.f + W_LEN) whip = -d.whip * (1 - (F - d.f) / W_LEN) ** 2;
  if (whip) { const fx = target[0] - pos[0], fz = target[2] - pos[2], L = Math.hypot(fx, fz) || 1, dist = Math.hypot(fx, target[1] - pos[1], fz);
    target = [target[0] + (-fz / L) * whip * dist * 0.9, target[1], target[2] + (fx / L) * whip * dist * 0.9]; }
  return { pos, target, fov: d.fov, roll: (d.roll ?? 0) + 0.5 * Math.sin(F * 0.05) + 8 * whip, blur: Math.abs(whip), i };
};
