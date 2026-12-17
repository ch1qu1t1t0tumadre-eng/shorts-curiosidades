// Barco (3D, Ricks-Clips style) · LAYOUT: timing (words), the world (metres), the camera of every shot.
// Story: copper sheathing (true: shipworm + barnacles, copper film is poisonous and washes away, Royal Navy coppered its fleet in 1778,
// "copper-bottomed"). Characters are invented.
export const FPS = 30, FRAMES = 1372, WIDTH = 1080, HEIGHT = 1920;
export const D_SCALE = 0.5;
export const m2D = (m: number) => m / D_SCALE;
export type W = { t: string; f0: number; f1: number };
export const WORDS: W[] = [{"t":"This","f0":1,"f1":7},{"t":"captain","f0":9,"f1":19},{"t":"nailed","f0":23,"f1":32},{"t":"copper","f0":36,"f1":44},{"t":"sheets","f0":48,"f1":58},{"t":"all","f0":61,"f1":65},{"t":"over","f0":67,"f1":71},{"t":"the","f0":73,"f1":75},{"t":"bottom","f0":79,"f1":83},{"t":"of","f0":84,"f1":85},{"t":"his","f0":87,"f1":89},{"t":"wooden","f0":91,"f1":98},{"t":"ship.","f0":100,"f1":109},{"t":"The","f0":110,"f1":112},{"t":"part","f0":115,"f1":118},{"t":"nobody","f0":120,"f1":128},{"t":"ever","f0":133,"f1":137},{"t":"sees.","f0":141,"f1":155},{"t":"The","f0":156,"f1":160},{"t":"whole","f0":163,"f1":166},{"t":"harbor","f0":168,"f1":180},{"t":"laughed.","f0":182,"f1":196},{"t":"His","f0":196,"f1":200},{"t":"admiral","f0":203,"f1":210},{"t":"saw","f0":212,"f1":216},{"t":"the","f0":218,"f1":220},{"t":"bill.","f0":225,"f1":231},{"t":"Kid,","f0":232,"f1":245},{"t":"you","f0":247,"f1":249},{"t":"just","f0":251,"f1":255},{"t":"sank","f0":256,"f1":261},{"t":"a","f0":262,"f1":263},{"t":"fortune","f0":267,"f1":278},{"t":"underwater.","f0":282,"f1":297},{"t":"Copper","f0":298,"f1":305},{"t":"is","f0":307,"f1":309},{"t":"for","f0":311,"f1":313},{"t":"pots,","f0":315,"f1":331},{"t":"not","f0":333,"f1":335},{"t":"boats.","f0":338,"f1":350},{"t":"The","f0":351,"f1":352},{"t":"rival","f0":353,"f1":361},{"t":"captain","f0":363,"f1":374},{"t":"kept","f0":376,"f1":380},{"t":"his","f0":382,"f1":384},{"t":"hull","f0":386,"f1":392},{"t":"bare.","f0":394,"f1":405},{"t":"Smooth,","f0":408,"f1":424},{"t":"cheap,","f0":428,"f1":434},{"t":"and","f0":436,"f1":438},{"t":"lighter.","f0":441,"f1":450},{"t":"Everybody","f0":451,"f1":464},{"t":"bet","f0":466,"f1":470},{"t":"on","f0":472,"f1":474},{"t":"him.","f0":477,"f1":481},{"t":"Then","f0":482,"f1":488},{"t":"they","f0":492,"f1":496},{"t":"both","f0":499,"f1":502},{"t":"sailed","f0":504,"f1":511},{"t":"south,","f0":513,"f1":525},{"t":"into","f0":528,"f1":531},{"t":"warm","f0":533,"f1":541},{"t":"water.","f0":546,"f1":551},{"t":"Month","f0":553,"f1":557},{"t":"one,","f0":561,"f1":571},{"t":"nothing.","f0":573,"f1":583},{"t":"Month","f0":586,"f1":589},{"t":"three,","f0":591,"f1":603},{"t":"the","f0":604,"f1":605},{"t":"rival's","f0":606,"f1":616},{"t":"ship","f0":618,"f1":624},{"t":"got","f0":626,"f1":630},{"t":"slower.","f0":632,"f1":645},{"t":"And","f0":646,"f1":652},{"t":"slower.","f0":657,"f1":671},{"t":"Month","f0":672,"f1":678},{"t":"six,","f0":681,"f1":693},{"t":"his","f0":694,"f1":698},{"t":"crew","f0":700,"f1":705},{"t":"found","f0":707,"f1":713},{"t":"holes","f0":715,"f1":723},{"t":"in","f0":725,"f1":726},{"t":"the","f0":727,"f1":729},{"t":"planks.","f0":731,"f1":745},{"t":"Tiny","f0":746,"f1":754},{"t":"worms","f0":758,"f1":767},{"t":"were","f0":770,"f1":773},{"t":"eating","f0":776,"f1":779},{"t":"the","f0":781,"f1":783},{"t":"ship","f0":785,"f1":789},{"t":"from","f0":791,"f1":793},{"t":"the","f0":794,"f1":795},{"t":"inside.","f0":797,"f1":814},{"t":"On","f0":815,"f1":817},{"t":"the","f0":818,"f1":819},{"t":"way","f0":821,"f1":823},{"t":"home,","f0":825,"f1":835},{"t":"it","f0":837,"f1":839},{"t":"leaked","f0":840,"f1":850},{"t":"so","f0":852,"f1":854},{"t":"badly","f0":858,"f1":866},{"t":"they","f0":868,"f1":874},{"t":"barely","f0":877,"f1":883},{"t":"made","f0":885,"f1":889},{"t":"port.","f0":891,"f1":900},{"t":"The","f0":901,"f1":903},{"t":"kid's","f0":905,"f1":911},{"t":"ship","f0":914,"f1":918},{"t":"came","f0":920,"f1":924},{"t":"back","f0":926,"f1":930},{"t":"fast,","f0":934,"f1":947},{"t":"and","f0":949,"f1":951},{"t":"clean.","f0":953,"f1":963},{"t":"You","f0":965,"f1":967},{"t":"see,","f0":970,"f1":975},{"t":"copper","f0":978,"f1":986},{"t":"slowly","f0":988,"f1":998},{"t":"gives","f0":1000,"f1":1004},{"t":"off","f0":1006,"f1":1010},{"t":"a","f0":1013,"f1":1015},{"t":"thin","f0":1017,"f1":1023},{"t":"poison","f0":1025,"f1":1037},{"t":"right","f0":1041,"f1":1045},{"t":"against","f0":1049,"f1":1054},{"t":"the","f0":1055,"f1":1056},{"t":"hull.","f0":1058,"f1":1066},{"t":"Worms","f0":1067,"f1":1075},{"t":"and","f0":1076,"f1":1077},{"t":"barnacles","f0":1079,"f1":1092},{"t":"can't","f0":1094,"f1":1098},{"t":"settle","f0":1100,"f1":1106},{"t":"on","f0":1108,"f1":1110},{"t":"it,","f0":1112,"f1":1115},{"t":"so","f0":1117,"f1":1121},{"t":"the","f0":1123,"f1":1125},{"t":"bottom","f0":1130,"f1":1134},{"t":"stays","f0":1136,"f1":1142},{"t":"smooth,","f0":1148,"f1":1156},{"t":"like","f0":1158,"f1":1160},{"t":"a","f0":1161,"f1":1162},{"t":"non-stick","f0":1162,"f1":1175},{"t":"pan.","f0":1177,"f1":1185},{"t":"That's","f0":1188,"f1":1194},{"t":"why,","f0":1196,"f1":1206},{"t":"to","f0":1209,"f1":1211},{"t":"this","f0":1214,"f1":1217},{"t":"day,","f0":1219,"f1":1229},{"t":"the","f0":1232,"f1":1235},{"t":"best","f0":1238,"f1":1241},{"t":"thing","f0":1243,"f1":1245},{"t":"you","f0":1247,"f1":1249},{"t":"can","f0":1251,"f1":1253},{"t":"call","f0":1256,"f1":1258},{"t":"something","f0":1260,"f1":1272},{"t":"is","f0":1274,"f1":1278},{"t":"copper-bottomed.","f0":1280,"f1":1304},{"t":"The","f0":1305,"f1":1306},{"t":"kid's","f0":1309,"f1":1315},{"t":"fortune","f0":1321,"f1":1327},{"t":"paid","f0":1329,"f1":1335},{"t":"for","f0":1336,"f1":1337},{"t":"itself.","f0":1340,"f1":1356}];
export const wordsIn = (a: number, b: number) => WORDS.filter((w) => w.f0 >= a && w.f0 < b);

// ---------- the world (m) ----------
export const QUAY_Y = 1.2;                    // top of the stone quay (harbour); the sea is y = 0 for z > -3
export const DOCK = { x: 0, y: 3.3, z: -11 }; // the kid's ship hauled out on its cradle (waterline at y = DOCK.y)
export const MOOR = { x: 4, z: 5.5 };         // the rival's ship moored at the quay
export const OFFICE: [number, number] = [300, 0]; // admiral's office (floor y = 0)
export const SEA: [number, number] = [0, 700];    // the race at sea (both ships sail +x)
export const HOLD: [number, number] = [-300, 0];  // the leaking hold (floor y = 0)
export const WORM: [number, number, number] = [0, -60, 700]; // the worm close-up board (underwater set)

// ---------- the shots (cut on a word) ----------
type V = [number, number, number];
export type Shot = { pos: V; target: V; fov: number; roll: number; under?: boolean };
type Def = { f: number; p0: V; p1: V; t0: V; t1: V; fov: number; roll?: number; punch?: number[]; under?: boolean; loc?: "harbor" | "office" | "sea" | "hold" | "worm" };
const O = (p: V): V => [p[0] + OFFICE[0], p[1], p[2] + OFFICE[1]];
const S = (p: V): V => [p[0] + SEA[0], p[1], p[2] + SEA[1]];
const H = (p: V): V => [p[0] + HOLD[0], p[1], p[2] + HOLD[1]];
const K = (p: V): V => [p[0] + WORM[0], p[1] + WORM[1], p[2] + WORM[2]];
/** the sailing ships: x along the race (m) at frame F; the rival falls behind from frame 586 */
export const kidX = (F: number) => 3.2 * (F / 30);
export const rivalX = (F: number) => 3.2 * (F / 30) + 6 - (F > 586 ? 1.6 * ((F - 586) / 30) ** 1.4 : 0);
export const SHOTS: Def[] = [
  { f: 0, p0: [1.0, 1.95, -4.9], p1: [0.5, 1.9, -5.5], t0: [-0.8, 1.85, -8.6], t1: [-0.8, 1.9, -8.6], fov: 62, punch: [36], loc: "harbor" },           // S0 the kid nails copper on the hull
  { f: 110, p0: [6, 3.0, 4], p1: [10, 5.5, 9], t0: [0, 2.6, -11], t1: [0, 2.8, -11], fov: 58, loc: "harbor" },                                         // S1 the part nobody ever sees
  { f: 156, p0: [-6.5, 2.4, 0.6], p1: [-6.8, 2.3, 0.0], t0: [-6.0, 2.1, -4.8], t1: [-6.0, 2.1, -4.8], fov: 60, punch: [182], loc: "harbor" },       // S2 the harbour laughs
  { f: 196, p0: O([0.6, 1.5, 3.2]), p1: O([0.3, 1.45, 2.6]), t0: O([-0.4, 1.3, 0]), t1: O([-0.4, 1.3, 0]), fov: 60, punch: [225], loc: "office" },     // S3 the admiral sees the bill
  { f: 232, p0: O([1.6, 1.5, 3.6]), p1: O([1.2, 1.45, 3.0]), t0: O([0.2, 1.2, 0.2]), t1: O([0.2, 1.2, 0.2]), fov: 62, punch: [256, 338], loc: "office" },// S4 "Kid, you just sank a fortune"
  { f: 351, p0: [7.5, 2.3, 0.4], p1: [6.8, 2.25, -0.2], t0: [5.2, 2.1, -3.4], t1: [5.2, 2.1, -3.4], fov: 62, punch: [408], loc: "harbor" },         // S5 the rival captain, bare hull
  { f: 451, p0: [-3, 2.6, 2.0], p1: [-2, 2.8, 2.5], t0: [-2.5, 2.0, -4.5], t1: [-2.5, 2.0, -4.5], fov: 62, loc: "harbor" },                          // S6 everybody bet on him
  { f: 482, p0: S([-30, 18, -40]), p1: S([-10, 14, -38]), t0: S([8, 2, 0]), t1: S([20, 2, 0]), fov: 55, roll: 3, loc: "sea" },                      // S7 they sailed south
  { f: 553, p0: S([0, 4, 22]), p1: S([0, 4, 22]), t0: S([0, 2, 0]), t1: S([0, 2, 0]), fov: 58, loc: "sea" },                                         // S8 month one… month three, slower (tracking)
  { f: 646, p0: S([0, -3.2, 8]), p1: S([0, -3.4, 6]), t0: S([0, -0.6, 0]), t1: S([0, -0.5, 0]), fov: 62, under: true, loc: "sea" },                 // S9 underwater: barnacles (tracking the rival)
  { f: 672, p0: K([0.3, 0.2, 5.2]), p1: K([0, 0, 3.8]), t0: K([0, 0, 0]), t1: K([0, 0, 0]), fov: 55, under: true, punch: [715, 758], loc: "worm" },      // S10 holes in the planks, worms
  { f: 815, p0: H([2.2, 1.6, 3.2]), p1: H([1.6, 1.4, 2.6]), t0: H([0, 1.0, 0]), t1: H([0, 1.0, 0]), fov: 64, roll: 4, loc: "hold" },                 // S11 it leaked so badly
  { f: 901, p0: [-2, 2.4, 3.2], p1: [-1.2, 2.3, 2.4], t0: [-1.0, 2.0, -3.6], t1: [-1.0, 2.0, -3.6], fov: 62, punch: [934, 953], loc: "harbor" },     // S12 the kid comes back, fast and clean
  { f: 965, p0: S([0, -3.4, 7]), p1: S([0, -3.0, 5.5]), t0: S([0, -0.6, 0]), t1: S([0, -0.4, 0]), fov: 62, under: true, loc: "sea" },               // S13 copper hull underwater, the thin poison
  { f: 1067, p0: S([0, -2.0, 3.6]), p1: S([0, -1.9, 3.0]), t0: S([0, -0.9, 0]), t1: S([0, -0.9, 0]), fov: 58, under: true, punch: [1094], loc: "sea" },// S14 worms and barnacles bounce off
  { f: 1158, p0: [0.8, 2.2, -4.4], p1: [0.6, 2.2, -4.8], t0: [-0.6, 2.0, -7.6], t1: [-0.6, 2.0, -7.6], fov: 58, loc: "harbor" },                    // S15 like a non-stick pan
  { f: 1188, p0: [9, 3.2, 6], p1: [5, 2.4, 2], t0: [0, 2.6, -11], t1: [0, 2.5, -11], fov: 56, punch: [1280], loc: "harbor" },                         // S16 copper-bottomed
  { f: 1305, p0: [0.8, 2.2, -1.6], p1: [0.6, 2.15, -2.2], t0: [-0.8, 2.0, -5.0], t1: [-0.8, 2.0, -5.0], fov: 60, punch: [1329], loc: "harbor" },    // S17 the fortune paid for itself
];
export const CUTS = SHOTS.map((s) => s.f);
export const shotAt = (F: number) => { let i = 0; for (let k = 0; k < SHOTS.length; k++) if (F >= SHOTS[k].f) i = k; return i; };
const lerp3 = (a: number[], b: number[], t: number) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t] as V;
const ease = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * (1.15 - 0.15 * k); };
const push = (F: number, f: number) => F < f - 4 || F > f + 14 ? 0 : F < f ? (F - (f - 4)) / 4 : F < f + 7 ? 1 : 1 - (F - (f + 7)) / 7;
/** the sea shots track the ships: x offset of the camera at frame F */
export const trackX = (F: number) => { const s = shotAt(F); return s === 8 ? (kidX(F) + rivalX(F)) / 2 : s === 9 ? rivalX(F) : s === 13 || s === 14 ? kidX(F) : s === 7 ? kidX(F) : 0; };
export const cam = (F: number): Shot => {
  const i = shotAt(F), d = SHOTS[i], end = i + 1 < SHOTS.length ? SHOTS[i + 1].f : FRAMES, k = ease((F - d.f) / (end - d.f));
  let pos = lerp3(d.p0, d.p1, k); let target = lerp3(d.t0, d.t1, k);
  const tx = trackX(F); pos = [pos[0] + tx, pos[1], pos[2]]; target = [target[0] + tx, target[1], target[2]];
  const p = (d.punch ?? []).reduce((a, f) => Math.max(a, push(F, f)), 0);
  if (p > 0) pos = lerp3(pos, target, 0.14 * p);
  const dr = 0.012 * Math.hypot(pos[0] - target[0], pos[1] - target[1], pos[2] - target[2]);
  pos = [pos[0] + dr * Math.sin(F * 0.07), pos[1] + dr * 0.6 * Math.sin(F * 0.11 + 1), pos[2] + dr * Math.cos(F * 0.05)];
  return { pos, target, fov: d.fov, roll: (d.roll ?? 0) + 0.6 * Math.sin(F * 0.05), under: d.under };
};
export const locAt = (F: number) => SHOTS[shotAt(F)].loc ?? "harbor";
