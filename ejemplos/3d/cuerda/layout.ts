// Cuerda (3D, Ricks-Clips story style) · LAYOUT: words, the world (metres), the camera of every shot, whip-pan transitions.
// Story: the tightrope race over a gorge (true: a long heavy pole raises the moment of inertia, so the walker tips slowly and has time to correct;
// Nik Wallenda crossed near the Grand Canyon in 2013 with a 30-ft, 43-lb pole). Characters invented.
export const FPS = 30, FRAMES = 1950, WIDTH = 1080, HEIGHT = 1920;
export const D_SCALE = 0.5;
export const m2D = (m: number) => m / D_SCALE;
export type W = { t: string; f0: number; f1: number };
export const WORDS: W[] = [{"t":"This","f0":2,"f1":10},{"t":"kid","f0":12,"f1":17},{"t":"carried","f0":19,"f1":29},{"t":"a","f0":32,"f1":36},{"t":"forty-pound","f0":38,"f1":58},{"t":"pole","f0":60,"f1":70},{"t":"across","f0":72,"f1":79},{"t":"a","f0":82,"f1":84},{"t":"tightrope.","f0":89,"f1":110},{"t":"Over","f0":114,"f1":118},{"t":"a","f0":120,"f1":122},{"t":"canyon.","f0":125,"f1":154},{"t":"You","f0":155,"f1":156},{"t":"see,","f0":158,"f1":168},{"t":"two","f0":170,"f1":173},{"t":"walkers","f0":175,"f1":187},{"t":"are","f0":190,"f1":194},{"t":"racing","f0":197,"f1":206},{"t":"to","f0":209,"f1":211},{"t":"cross","f0":215,"f1":218},{"t":"the","f0":221,"f1":223},{"t":"gorge,","f0":227,"f1":240},{"t":"and","f0":242,"f1":245},{"t":"whoever","f0":247,"f1":254},{"t":"reaches","f0":256,"f1":264},{"t":"the","f0":266,"f1":268},{"t":"other","f0":269,"f1":274},{"t":"side","f0":278,"f1":283},{"t":"first","f0":286,"f1":298},{"t":"takes","f0":300,"f1":307},{"t":"the","f0":311,"f1":314},{"t":"whole","f0":319,"f1":324},{"t":"fair's","f0":328,"f1":334},{"t":"prize","f0":336,"f1":343},{"t":"money.","f0":346,"f1":362},{"t":"He's","f0":365,"f1":370},{"t":"the","f0":372,"f1":373},{"t":"youngest","f0":374,"f1":384},{"t":"walker","f0":389,"f1":394},{"t":"there.","f0":403,"f1":414},{"t":"And","f0":414,"f1":415},{"t":"when","f0":418,"f1":420},{"t":"the","f0":421,"f1":422},{"t":"crowd","f0":425,"f1":434},{"t":"sees","f0":436,"f1":439},{"t":"him","f0":442,"f1":446},{"t":"drag","f0":450,"f1":454},{"t":"out","f0":456,"f1":458},{"t":"a","f0":460,"f1":461},{"t":"pole","f0":463,"f1":473},{"t":"three","f0":475,"f1":485},{"t":"times","f0":490,"f1":494},{"t":"longer","f0":497,"f1":504},{"t":"than","f0":506,"f1":509},{"t":"he","f0":511,"f1":516},{"t":"is...","f0":518,"f1":535},{"t":"they","f0":540,"f1":545},{"t":"lose","f0":550,"f1":557},{"t":"it.","f0":559,"f1":574},{"t":"Kid,","f0":576,"f1":590},{"t":"you're","f0":593,"f1":598},{"t":"carrying","f0":600,"f1":610},{"t":"a","f0":612,"f1":617},{"t":"fence!","f0":619,"f1":643},{"t":"But","f0":647,"f1":648},{"t":"he","f0":652,"f1":655},{"t":"won't","f0":658,"f1":665},{"t":"put","f0":666,"f1":667},{"t":"it","f0":670,"f1":672},{"t":"down.","f0":674,"f1":696},{"t":"The","f0":698,"f1":701},{"t":"champion","f0":703,"f1":715},{"t":"walks","f0":718,"f1":725},{"t":"out","f0":727,"f1":732},{"t":"with","f0":736,"f1":739},{"t":"nothing.","f0":742,"f1":763},{"t":"Arms","f0":766,"f1":773},{"t":"wide,","f0":775,"f1":792},{"t":"light","f0":794,"f1":799},{"t":"as","f0":800,"f1":802},{"t":"a","f0":806,"f1":810},{"t":"bird,","f0":813,"f1":821},{"t":"and","f0":822,"f1":823},{"t":"he's","f0":824,"f1":830},{"t":"halfway","f0":833,"f1":840},{"t":"across","f0":845,"f1":854},{"t":"before","f0":857,"f1":864},{"t":"the","f0":865,"f1":866},{"t":"kid","f0":869,"f1":874},{"t":"even","f0":876,"f1":883},{"t":"takes","f0":887,"f1":890},{"t":"his","f0":893,"f1":895},{"t":"first","f0":898,"f1":905},{"t":"step.","f0":916,"f1":928},{"t":"The","f0":930,"f1":931},{"t":"crowd","f0":934,"f1":946},{"t":"goes","f0":948,"f1":960},{"t":"wild.","f0":973,"f1":989},{"t":"Then","f0":997,"f1":1006},{"t":"the","f0":1008,"f1":1010},{"t":"wind","f0":1014,"f1":1018},{"t":"comes.","f0":1020,"f1":1044},{"t":"Just","f0":1046,"f1":1051},{"t":"a","f0":1054,"f1":1055},{"t":"little","f0":1056,"f1":1063},{"t":"gust.","f0":1064,"f1":1090},{"t":"The","f0":1092,"f1":1094},{"t":"champion","f0":1097,"f1":1111},{"t":"tips.","f0":1122,"f1":1134},{"t":"He","f0":1136,"f1":1138},{"t":"throws","f0":1141,"f1":1145},{"t":"his","f0":1147,"f1":1150},{"t":"arms","f0":1152,"f1":1157},{"t":"out,","f0":1159,"f1":1170},{"t":"but","f0":1170,"f1":1171},{"t":"he's","f0":1173,"f1":1176},{"t":"already","f0":1178,"f1":1188},{"t":"spinning...","f0":1190,"f1":1212},{"t":"and","f0":1214,"f1":1217},{"t":"down","f0":1220,"f1":1224},{"t":"he","f0":1226,"f1":1229},{"t":"goes,","f0":1231,"f1":1247},{"t":"into","f0":1248,"f1":1253},{"t":"the","f0":1255,"f1":1258},{"t":"river.","f0":1268,"f1":1280},{"t":"The","f0":1282,"f1":1284},{"t":"kid","f0":1286,"f1":1291},{"t":"tips","f0":1294,"f1":1301},{"t":"too.","f0":1303,"f1":1321},{"t":"But","f0":1322,"f1":1325},{"t":"his","f0":1328,"f1":1332},{"t":"pole","f0":1334,"f1":1344},{"t":"tips","f0":1346,"f1":1354},{"t":"slowly.","f0":1356,"f1":1382},{"t":"So","f0":1385,"f1":1392},{"t":"slowly,","f0":1394,"f1":1410},{"t":"he","f0":1412,"f1":1414},{"t":"has","f0":1416,"f1":1418},{"t":"time","f0":1421,"f1":1426},{"t":"to","f0":1428,"f1":1433},{"t":"lean...","f0":1442,"f1":1454},{"t":"and","f0":1457,"f1":1459},{"t":"step...","f0":1464,"f1":1485},{"t":"and","f0":1486,"f1":1488},{"t":"step","f0":1490,"f1":1495},{"t":"again.","f0":1498,"f1":1522},{"t":"You","f0":1524,"f1":1524},{"t":"see,","f0":1526,"f1":1536},{"t":"a","f0":1538,"f1":1541},{"t":"long,","f0":1543,"f1":1553},{"t":"heavy","f0":1558,"f1":1562},{"t":"pole","f0":1565,"f1":1572},{"t":"is","f0":1574,"f1":1582},{"t":"really","f0":1584,"f1":1591},{"t":"hard","f0":1594,"f1":1596},{"t":"to","f0":1598,"f1":1601},{"t":"spin.","f0":1603,"f1":1624},{"t":"So","f0":1625,"f1":1627},{"t":"a","f0":1630,"f1":1632},{"t":"wobble","f0":1633,"f1":1642},{"t":"that","f0":1643,"f1":1644},{"t":"would","f0":1646,"f1":1651},{"t":"flip","f0":1655,"f1":1658},{"t":"you","f0":1661,"f1":1666},{"t":"in","f0":1668,"f1":1670},{"t":"half","f0":1673,"f1":1675},{"t":"a","f0":1678,"f1":1680},{"t":"second","f0":1687,"f1":1694},{"t":"takes","f0":1697,"f1":1706},{"t":"two","f0":1712,"f1":1718},{"t":"full","f0":1722,"f1":1726},{"t":"seconds.","f0":1728,"f1":1751},{"t":"And","f0":1752,"f1":1757},{"t":"two","f0":1759,"f1":1762},{"t":"seconds","f0":1764,"f1":1778},{"t":"is","f0":1781,"f1":1786},{"t":"all","f0":1788,"f1":1793},{"t":"you","f0":1794,"f1":1795},{"t":"need.","f0":1798,"f1":1815},{"t":"That's","f0":1819,"f1":1826},{"t":"why","f0":1829,"f1":1836},{"t":"every","f0":1838,"f1":1846},{"t":"tightrope","f0":1848,"f1":1860},{"t":"walker","f0":1862,"f1":1874},{"t":"still","f0":1879,"f1":1886},{"t":"carries","f0":1889,"f1":1896},{"t":"a","f0":1901,"f1":1907},{"t":"pole.","f0":1914,"f1":1921},{"t":"Just","f0":1922,"f1":1930},{"t":"like","f0":1932,"f1":1946}];
export const wordsIn = (a: number, b: number) => WORDS.filter((w) => w.f0 >= a && w.f0 < b);

// ---------- the world (m) ----------
export const EDGE = 6;            // the cliff edges at x = ±EDGE (cliff tops at y = 0), the gorge runs along z
export const POST = 7.2;          // the rope posts at x = ±POST
export const KZ = 1.2, CZ = -1.2; // the kid's rope and the champion's rope (z)
export const RIVER = -40;         // the river at the bottom
export const sm = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };
export const rp = (f: number, a: number, b: number) => sm((f - a) / (b - a));
export const lin = (f: number, a: number, b: number) => Math.min(1, Math.max(0, (f - a) / (b - a)));
/** the kid on his rope: x at frame F (the opening and the ending are a flash-forward: halfway) */
export const kidX = (F: number) => F < 155 || F >= 1819 ? -2.2 + 0.25 * lin(F >= 1819 ? F - 1819 : F, 0, 155) :
  F < 900 ? -POST - 0.6 : F < 1752 ? -POST - 0.6 + 2.8 * lin(F, 900, 1282) + 1.6 * lin(F, 1440, 1524) + 2.2 * lin(F, 1524, 1752) : POST + 0.9;
export const kidOnRope = (F: number) => (F < 155 || F >= 1819) || (F >= 900 && F < 1752 && kidX(F) > -POST + 0.2);
/** the champion: x on his rope; he walks out at 698, tips at 1122 and falls from 1214 */
export const champX = (F: number) => F < 698 ? -POST - 0.6 : -POST - 0.6 + 6.4 * lin(F, 698, 860) + 1.6 * lin(F, 860, 1100);
export const champY = (F: number) => F < 1214 ? 0 : -14 * ((F - 1214) / 30) ** 2;   // he falls (m)
export const champRoll = (F: number) => F < 1092 ? 0.05 * Math.sin(F * 0.2) : F < 1214 ? 0.12 * Math.sin(F * 0.6) + 2.2 * rp(F, 1122, 1214) ** 2 : 2.2 + 9 * ((F - 1214) / 30);
export const kidRoll = (F: number) => F < 1282 || F >= 1752 ? 0.04 * Math.sin(F * 0.15) : 0.42 * rp(F, 1292, 1410) * (1 - rp(F, 1440, 1524)) + 0.04 * Math.sin(F * 0.15);

type V = [number, number, number];
export type Shot = { pos: V; target: V; fov: number; roll: number; loc: string; blur: number };
type Def = { f: number; p0: V; p1: V; t0: V; t1: V; fov: number; roll?: number; punch?: number[]; track?: "kid" | "champ" | "fall" | "hat"; loc?: string; whip?: number };
export const SHOTS: Def[] = [
  { f: 0, p0: [1.5, 0.55, 2.9], p1: [1.15, 0.7, 2.5], t0: [0, 1.3, KZ], t1: [0, 1.25, KZ], fov: 50, track: "kid", punch: [60, 89] },                 // S0 this kid carried a 40-lb pole
  { f: 114, p0: [0.8, 4.2, 3.2], p1: [0.5, 7.5, 4.8], t0: [0, -3, KZ], t1: [0, -6, KZ], fov: 55, track: "kid" },                                // S1 over a canyon (looking down)
  { f: 155, p0: [-13, 7, 13], p1: [-5, 3.6, 9.5], t0: [-3, -1, 0], t1: [-1, 0, 0], fov: 55, whip: 1 },                                            // S2 two walkers racing across the gorge
  { f: 242, p0: [-6.2, 1.6, 8.2], p1: [-7.4, 1.5, 8.0], t0: [-10.5, 1.7, 4.4], t1: [-10.8, 1.6, 4.4], fov: 52, punch: [336] },                  // S3 the prize money
  { f: 365, p0: [-8.4, 1.25, 3.0], p1: [-8.7, 1.2, 2.6], t0: [-10.6, 1.4, 0.4], t1: [-10.6, 1.35, 0.4], fov: 50, whip: -1 },                    // S4 the youngest walker
  { f: 414, p0: [-7.0, 1.5, 5.6], p1: [-7.2, 1.4, 4.2], t0: [-10.5, 0.8, 2.4], t1: [-9.6, 0.8, 1.8], fov: 54 },                                 // S5 he drags out the pole
  { f: 540, p0: [-10.4, 1.5, 1.2], p1: [-10.6, 1.45, 0.6], t0: [-12.6, 1.35, -2.6], t1: [-12.6, 1.35, -2.6], fov: 52, punch: [559], whip: 1 },  // S6 they lose it
  { f: 576, p0: [-7.4, 1.35, 1.6], p1: [-7.6, 1.3, 1.1], t0: [-9.4, 1.4, -1.0], t1: [-9.4, 1.4, -1.0], fov: 50, punch: [619], whip: -1 },       // S7 "Kid, you're carrying a fence!"
  { f: 647, p0: [-7.8, 1.45, 2.3], p1: [-7.95, 1.42, 2.0], t0: [-9.3, 1.4, 1.2], t1: [-9.3, 1.4, 1.2], fov: 44, punch: [674] },                 // S8 he won't put it down (face)
  { f: 698, p0: [2.0, 0.25, -0.1], p1: [1.6, 0.3, -0.3], t0: [0, 1.0, CZ], t1: [0, 1.0, CZ], fov: 54, track: "champ", whip: 1 },               // S9 the champion walks out, arms wide
  { f: 822, p0: [0, 2.2, 17], p1: [0.5, 2.0, 15], t0: [-1, -0.5, 0], t1: [-0.5, -0.5, 0], fov: 48 },                                           // S10 halfway before the kid's first step
  { f: 930, p0: [-8.6, 1.4, 3.6], p1: [-8.9, 1.5, 3.0], t0: [-11.6, 1.3, 0.6], t1: [-11.6, 1.3, 0.6], fov: 54, whip: -1 },                     // S11 the crowd goes wild
  { f: 997, p0: [-5.2, 1.9, 4.8], p1: [-3.0, 2.2, 5.2], t0: [-7.6, 2.2, 1.6], t1: [-1, 1.6, 0], fov: 54, track: "hat", punch: [1064] },         // S12 the wind: flags, a hat flies away
  { f: 1092, p0: [1.9, 0.9, 1.0], p1: [1.6, 0.95, 0.7], t0: [0, 0.9, CZ], t1: [0, 0.8, CZ], fov: 52, track: "champ", punch: [1122], whip: 1 },  // S13 the champion tips
  { f: 1214, p0: [3.0, 3.0, 4.0], p1: [3.0, 3.0, 4.0], t0: [0, 0, CZ], t1: [0, 0, CZ], fov: 56, track: "fall" },                                // S14 down he goes, into the river
  { f: 1282, p0: [1.8, 1.0, 3.4], p1: [1.5, 0.95, 3.0], t0: [0, 0.9, KZ], t1: [0, 0.8, KZ], fov: 52, track: "kid", whip: -1 },                  // S15 the kid tips too, slowly
  { f: 1385, p0: [2.2, 0.3, 3.4], p1: [1.9, 0.3, 3.0], t0: [0, 0.75, KZ], t1: [0, 0.8, KZ], fov: 54, track: "kid", punch: [1442, 1464, 1490] },// S16 lean… step… step again
  { f: 1524, p0: [4.0, 1.7, KZ + 1.9], p1: [3.5, 1.6, KZ + 1.6], t0: [0, 0.95, KZ], t1: [0, 0.95, KZ], fov: 56, track: "kid", whip: 1 },                    // S17 a long heavy pole is hard to spin
  { f: 1625, p0: [-3.2, 1.8, 4.2], p1: [-2.6, 1.6, 3.8], t0: [1.5, 0.6, KZ], t1: [1.5, 0.6, KZ], fov: 54, track: "kid" },                       // S18 half a second vs two seconds
  { f: 1752, p0: [10.2, 1.2, 4.0], p1: [9.8, 1.25, 3.4], t0: [7.8, 1.35, KZ], t1: [7.9, 1.3, KZ], fov: 52, punch: [1798], whip: -1 },          // S19 all you need: the other side
  { f: 1819, p0: [6.0, 5.5, 12.0], p1: [1.5, 0.55, 2.9], t0: [-1, 0, KZ], t1: [0, 1.3, KZ], fov: 50, track: "kid", whip: 1 },                   // S20 every walker still carries a pole… just like (loop to S0)
];
export const CUTS = SHOTS.map((s) => s.f);
export const shotAt = (F: number) => { let i = 0; for (let k = 0; k < SHOTS.length; k++) if (F >= SHOTS[k].f) i = k; return i; };
const lerp3 = (a: number[], b: number[], t: number) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t] as V;
const ease = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * k * (k * (6 * k - 15) + 10) * 0.6 + k * 0.4; };
const push = (F: number, f: number) => F < f - 4 || F > f + 14 ? 0 : F < f ? (F - (f - 4)) / 4 : F < f + 7 ? 1 : 1 - (F - (f + 7)) / 7;
/** the hat that the gust blows across the gorge */
export const hatPos = (F: number): V => { const u = lin(F, 1050, 1092); return [-7.6 + 9 * u, 1.9 + 1.2 * Math.sin(u * 3) + 0.4 * u, 1.6 - 1.8 * u]; };
const offset = (d: Def, F: number): V => {
  if (d.track === "kid") return [kidX(F), 0, 0];
  if (d.track === "champ") return [champX(F), 0, 0];
  if (d.track === "fall") return [champX(F), Math.max(champY(F), RIVER + 4), 0];
  return [0, 0, 0];
};
const W_LEN = 6; // frames of whip on each side of a cut
export const cam = (F: number): Shot => {
  const i = shotAt(F), d = SHOTS[i], end = i + 1 < SHOTS.length ? SHOTS[i + 1].f : FRAMES, k = ease((F - d.f) / (end - d.f));
  let pos = lerp3(d.p0, d.p1, k); let target = lerp3(d.t0, d.t1, k);
  const o = offset(d, F); pos = [pos[0] + o[0], pos[1] + o[1], pos[2] + o[2]];
  if (d.track === "hat") target = lerp3(target, hatPos(F), lin(F, 1046, 1070)); else target = [target[0] + o[0], target[1] + o[1], target[2] + o[2]];
  const p = (d.punch ?? []).reduce((a, f) => Math.max(a, push(F, f)), 0);
  if (p > 0) pos = lerp3(pos, target, 0.12 * p);
  const dr = 0.01 * Math.hypot(pos[0] - target[0], pos[1] - target[1], pos[2] - target[2]);
  pos = [pos[0] + dr * Math.sin(F * 0.07), pos[1] + dr * 0.6 * Math.sin(F * 0.11 + 1), pos[2] + dr * Math.cos(F * 0.05)];
  // whip-pan: the camera swings sideways into the cut and out of it (with motion blur)
  let whip = 0;
  const nxt = SHOTS[i + 1];
  if (nxt?.whip && F > nxt.f - W_LEN) whip = nxt.whip * ((F - (nxt.f - W_LEN)) / W_LEN) ** 2;
  if (d.whip && F < d.f + W_LEN) whip = -d.whip * (1 - (F - d.f) / W_LEN) ** 2;
  if (whip) { const fx = target[0] - pos[0], fz = target[2] - pos[2], L = Math.hypot(fx, fz) || 1, dist = Math.hypot(fx, target[1] - pos[1], fz);
    target = [target[0] + (-fz / L) * whip * dist * 0.9, target[1], target[2] + (fx / L) * whip * dist * 0.9]; }
  return { pos, target, fov: d.fov, roll: (d.roll ?? 0) + 0.5 * Math.sin(F * 0.05) + 8 * whip, loc: d.loc ?? "gorge", blur: Math.abs(whip) };
};
/** the rope sags a little in the middle */
export const ropeY = (x: number) => (Math.abs(x) < POST ? -0.22 * (1 - (x / POST) ** 2) : 0);
