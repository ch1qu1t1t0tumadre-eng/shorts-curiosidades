// Hielo (3D, Ricks-Clips style) · LAYOUT: timing (words), the world (metres), the camera of every shot.
// Story: ice houses (true: sawdust/straw insulation kept winter ice all summer; still air conducts heat badly; foam coolers). Characters invented.
export const FPS = 30, FRAMES = 1370, WIDTH = 1080, HEIGHT = 1920;
export const D_SCALE = 0.5;
export const m2D = (m: number) => m / D_SCALE;
export type W = { t: string; f0: number; f1: number };
export const WORDS: W[] = [{"t":"This","f0":1,"f1":7},{"t":"farmer","f0":11,"f1":21},{"t":"buried","f0":23,"f1":30},{"t":"a","f0":32,"f1":36},{"t":"whole","f0":38,"f1":44},{"t":"winter","f0":46,"f1":54},{"t":"of","f0":57,"f1":61},{"t":"ice","f0":63,"f1":71},{"t":"in","f0":74,"f1":77},{"t":"sawdust.","f0":79,"f1":101},{"t":"Dirty,","f0":106,"f1":117},{"t":"cheap,","f0":121,"f1":129},{"t":"leftover","f0":134,"f1":144},{"t":"sawdust","f0":146,"f1":158},{"t":"from","f0":160,"f1":162},{"t":"the","f0":163,"f1":164},{"t":"mill.","f0":167,"f1":174},{"t":"His","f0":176,"f1":179},{"t":"neighbors","f0":184,"f1":189},{"t":"laughed.","f0":191,"f1":205},{"t":"The","f0":205,"f1":207},{"t":"iceman","f0":208,"f1":220},{"t":"shook","f0":222,"f1":226},{"t":"his","f0":228,"f1":230},{"t":"head.","f0":233,"f1":238},{"t":"Kid,","f0":240,"f1":252},{"t":"you","f0":254,"f1":259},{"t":"don't","f0":260,"f1":265},{"t":"wrap","f0":268,"f1":271},{"t":"ice","f0":273,"f1":277},{"t":"in","f0":279,"f1":283},{"t":"garbage.","f0":286,"f1":299},{"t":"Ice","f0":300,"f1":306},{"t":"needs","f0":308,"f1":314},{"t":"clean,","f0":316,"f1":331},{"t":"cold","f0":336,"f1":341},{"t":"stone.","f0":343,"f1":355},{"t":"The","f0":356,"f1":358},{"t":"rival","f0":359,"f1":368},{"t":"built","f0":370,"f1":375},{"t":"a","f0":378,"f1":381},{"t":"beautiful","f0":387,"f1":393},{"t":"stone","f0":395,"f1":403},{"t":"ice","f0":405,"f1":410},{"t":"house.","f0":412,"f1":422},{"t":"Thick","f0":424,"f1":430},{"t":"walls,","f0":432,"f1":446},{"t":"clean","f0":449,"f1":455},{"t":"blocks,","f0":457,"f1":471},{"t":"not","f0":473,"f1":477},{"t":"a","f0":479,"f1":481},{"t":"speck","f0":484,"f1":491},{"t":"of","f0":492,"f1":493},{"t":"sawdust.","f0":495,"f1":512},{"t":"The","f0":513,"f1":515},{"t":"whole","f0":517,"f1":523},{"t":"town","f0":529,"f1":536},{"t":"stored","f0":539,"f1":542},{"t":"their","f0":544,"f1":546},{"t":"ice","f0":548,"f1":552},{"t":"with","f0":554,"f1":556},{"t":"him.","f0":559,"f1":563},{"t":"Then","f0":569,"f1":576},{"t":"summer","f0":578,"f1":584},{"t":"came.","f0":586,"f1":595},{"t":"June,","f0":597,"f1":607},{"t":"both","f0":610,"f1":613},{"t":"houses","f0":619,"f1":625},{"t":"still","f0":631,"f1":636},{"t":"full.","f0":639,"f1":644},{"t":"July,","f0":646,"f1":660},{"t":"the","f0":662,"f1":664},{"t":"stone","f0":668,"f1":672},{"t":"house","f0":675,"f1":678},{"t":"was","f0":680,"f1":686},{"t":"dripping.","f0":687,"f1":699},{"t":"By","f0":700,"f1":704},{"t":"August,","f0":706,"f1":720},{"t":"it","f0":721,"f1":723},{"t":"was","f0":724,"f1":725},{"t":"a","f0":731,"f1":732},{"t":"puddle.","f0":733,"f1":741},{"t":"The","f0":742,"f1":744},{"t":"town","f0":748,"f1":753},{"t":"had","f0":756,"f1":759},{"t":"no","f0":761,"f1":765},{"t":"ice","f0":767,"f1":773},{"t":"for","f0":775,"f1":779},{"t":"milk,","f0":782,"f1":792},{"t":"for","f0":793,"f1":797},{"t":"meat,","f0":798,"f1":808},{"t":"for","f0":810,"f1":811},{"t":"the","f0":813,"f1":815},{"t":"sick.","f0":816,"f1":826},{"t":"Then","f0":827,"f1":837},{"t":"the","f0":839,"f1":841},{"t":"kid","f0":843,"f1":848},{"t":"opened","f0":850,"f1":856},{"t":"his","f0":858,"f1":862},{"t":"shed.","f0":870,"f1":871},{"t":"Under","f0":872,"f1":876},{"t":"the","f0":878,"f1":880},{"t":"sawdust,","f0":882,"f1":898},{"t":"the","f0":899,"f1":899},{"t":"blocks","f0":901,"f1":910},{"t":"were","f0":912,"f1":914},{"t":"still","f0":916,"f1":922},{"t":"solid.","f0":924,"f1":936},{"t":"You","f0":937,"f1":939},{"t":"see,","f0":944,"f1":948},{"t":"sawdust","f0":950,"f1":960},{"t":"is","f0":962,"f1":966},{"t":"full","f0":968,"f1":970},{"t":"of","f0":972,"f1":974},{"t":"tiny","f0":980,"f1":987},{"t":"pockets","f0":988,"f1":997},{"t":"of","f0":999,"f1":1001},{"t":"trapped","f0":1003,"f1":1011},{"t":"air,","f0":1013,"f1":1023},{"t":"and","f0":1025,"f1":1026},{"t":"still","f0":1028,"f1":1034},{"t":"air","f0":1036,"f1":1040},{"t":"is","f0":1042,"f1":1047},{"t":"terrible","f0":1049,"f1":1061},{"t":"at","f0":1063,"f1":1065},{"t":"carrying","f0":1067,"f1":1075},{"t":"heat.","f0":1077,"f1":1086},{"t":"So","f0":1087,"f1":1088},{"t":"the","f0":1090,"f1":1092},{"t":"summer","f0":1095,"f1":1101},{"t":"heat","f0":1104,"f1":1107},{"t":"crawls","f0":1109,"f1":1117},{"t":"in","f0":1119,"f1":1128},{"t":"so","f0":1132,"f1":1136},{"t":"slowly,","f0":1138,"f1":1153},{"t":"the","f0":1154,"f1":1154},{"t":"ice","f0":1156,"f1":1163},{"t":"barely","f0":1166,"f1":1171},{"t":"notices.","f0":1173,"f1":1188},{"t":"Like","f0":1189,"f1":1191},{"t":"a","f0":1196,"f1":1196},{"t":"puffy","f0":1197,"f1":1204},{"t":"winter","f0":1207,"f1":1210},{"t":"jacket,","f0":1212,"f1":1222},{"t":"but","f0":1223,"f1":1225},{"t":"for","f0":1227,"f1":1229},{"t":"ice.","f0":1231,"f1":1241},{"t":"That's","f0":1244,"f1":1252},{"t":"why","f0":1254,"f1":1257},{"t":"your","f0":1259,"f1":1261},{"t":"cooler","f0":1263,"f1":1269},{"t":"is","f0":1271,"f1":1275},{"t":"filled","f0":1277,"f1":1279},{"t":"with","f0":1281,"f1":1287},{"t":"foam.","f0":1290,"f1":1299},{"t":"It's","f0":1300,"f1":1304},{"t":"just","f0":1307,"f1":1310},{"t":"trapped","f0":1312,"f1":1318},{"t":"air,","f0":1322,"f1":1330},{"t":"like","f0":1331,"f1":1333},{"t":"the","f0":1335,"f1":1337},{"t":"kid's","f0":1339,"f1":1345},{"t":"sawdust.","f0":1346,"f1":1365}];
export const wordsIn = (a: number, b: number) => WORDS.filter((w) => w.f0 >= a && w.f0 < b);

// ---------- the world (m) ----------
export const SHED = { x: -4, z: -7 };            // the kid's wooden shed (front faces +z, at z = SHED.z + 1.75)
export const STONE = { x: 5, z: -8 };            // the iceman's stone ice house (front at z = STONE.z + 2.5)
export const MILL = { x: -12, z: -10 };          // the sawmill, sawdust heap at HEAP
export const HEAP = { x: -9, z: -6.5 };
export const SI: [number, number] = [-300, 0];   // inside the shed (mound of sawdust at (0, -1.2))
export const STI: [number, number] = [300, 0];   // inside the stone house (ice stack at (0, -1.5))
export const MICRO: [number, number, number] = [0, -60, 700]; // the sawdust close-up
export const BEACH: [number, number] = [600, 0]; // the cooler on the beach
export const JK = { x: 0.5, z: -1 };             // the ice block in a puffy jacket (farm)
export const SUMMER = 569;

type V = [number, number, number];
export type Shot = { pos: V; target: V; fov: number; roll: number; loc: string };
type Def = { f: number; p0: V; p1: V; t0: V; t1: V; fov: number; roll?: number; punch?: number[]; loc: "farm" | "shed" | "stone" | "micro" | "beach" };
const I = (p: V): V => [p[0] + SI[0], p[1], p[2] + SI[1]];
const T = (p: V): V => [p[0] + STI[0], p[1], p[2] + STI[1]];
const M = (p: V): V => [p[0] + MICRO[0], p[1] + MICRO[1], p[2] + MICRO[2]];
const B = (p: V): V => [p[0] + BEACH[0], p[1], p[2] + BEACH[1]];
export const SHOTS: Def[] = [
  { f: 0, p0: I([1.0, 1.45, 2.6]), p1: I([0.6, 1.3, 2.1]), t0: I([-1.0, 0.7, -0.4]), t1: I([-1.0, 0.7, -0.4]), fov: 60, punch: [63], loc: "shed" },            // S0 burying ice in sawdust
  { f: 106, p0: [-6.6, 1.7, -2.4], p1: [-7.2, 1.9, -3.0], t0: [-10.2, 1.1, -8.2], t1: [-10.4, 1.2, -8.4], fov: 60, punch: [121, 134], loc: "farm" },        // S1 dirty, cheap, leftover
  { f: 176, p0: [0.3, 1.5, 1.4], p1: [0.1, 1.45, 0.8], t0: [0, 1.0, -3.4], t1: [0, 1.0, -3.4], fov: 60, punch: [191], loc: "farm" },                         // S2 neighbours laugh
  { f: 205, p0: [3.7, 1.4, 0.4], p1: [3.5, 1.35, -0.2], t0: [3.0, 1.15, -2.6], t1: [3.0, 1.15, -2.6], fov: 58, loc: "farm" },                                 // S3 the iceman shakes his head
  { f: 240, p0: [2.7, 1.5, 1.4], p1: [2.5, 1.45, 0.8], t0: [2.3, 1.0, -2.4], t1: [2.3, 1.0, -2.4], fov: 60, punch: [286, 336], loc: "farm" },                 // S4 "Kid, you don't wrap ice in garbage"
  { f: 356, p0: [11, 3.4, 4.5], p1: [9.2, 2.6, 1.8], t0: [5, 2.0, -7], t1: [5, 1.8, -7], fov: 62, punch: [424, 449], loc: "farm" },                         // S5 the beautiful stone ice house
  { f: 513, p0: [9.6, 2.5, 0.6], p1: [9.0, 2.4, 0.0], t0: [2.8, 1.0, -4.2], t1: [3.2, 1.0, -4.4], fov: 60, loc: "farm" },                                     // S6 the whole town stores ice with him
  { f: 569, p0: [0, 4.4, 6.5], p1: [0, 3.4, 4.0], t0: [0.5, 1.4, -7], t1: [0.5, 1.3, -7], fov: 58, loc: "farm" },                                              // S7 then summer came
  { f: 597, p0: T([2.0, 1.6, 2.6]), p1: T([1.6, 1.5, 2.2]), t0: T([0, 0.8, -1.4]), t1: T([0, 0.8, -1.4]), fov: 60, loc: "stone" },                           // S8 June, still full
  { f: 646, p0: T([-1.8, 1.3, 1.8]), p1: T([-1.3, 1.2, 1.4]), t0: T([0, 0.6, -1.5]), t1: T([0, 0.5, -1.5]), fov: 58, punch: [687], loc: "stone" },          // S9 July, dripping
  { f: 700, p0: T([1.6, 1.8, 2.8]), p1: T([1.2, 1.7, 2.3]), t0: T([0, 0.4, -1.0]), t1: T([0, 0.4, -1.0]), fov: 62, punch: [733], loc: "stone" },           // S10 August, a puddle
  { f: 742, p0: [2.6, 1.6, -0.2], p1: [2.9, 1.55, -0.8], t0: [4.6, 1.0, -5.0], t1: [4.6, 1.0, -5.0], fov: 60, punch: [782, 798, 816], loc: "farm" },          // S11 no ice for milk, meat, the sick
  { f: 827, p0: [-1.8, 1.7, -0.4], p1: [-2.6, 1.6, -1.6], t0: [-4, 1.2, -5.4], t1: [-4, 1.2, -5.6], fov: 60, punch: [850], loc: "farm" },                    // S12 the kid opens his shed
  { f: 872, p0: I([-0.5, 1.5, 3.0]), p1: I([-0.3, 1.35, 2.5]), t0: I([0.75, 0.65, -0.7]), t1: I([0.75, 0.65, -0.7]), fov: 60, punch: [924], loc: "shed" },       // S13 still solid
  { f: 937, p0: M([0, 0.2, 4.6]), p1: M([0, 0.1, 3.4]), t0: M([0, 0, 0]), t1: M([0, 0, 0]), fov: 55, punch: [1003], loc: "micro" },                           // S14 tiny pockets of trapped air
  { f: 1025, p0: M([0.2, 0.4, 4.6]), p1: M([0.4, 0.2, 3.9]), t0: M([0, 0, 0]), t1: M([0.2, 0, 0]), fov: 58, punch: [1049, 1173], loc: "micro" },            // S15 the heat crawls in so slowly
  { f: 1189, p0: [0.5, 0.95, 1.9], p1: [0.5, 0.85, 1.3], t0: [0.5, 0.5, -1], t1: [0.5, 0.5, -1], fov: 56, punch: [1197], loc: "farm" },                       // S16 a puffy winter jacket for ice
  { f: 1244, p0: B([1.5, 1.3, 2.3]), p1: B([1.0, 1.05, 1.7]), t0: B([0, 0.3, 0]), t1: B([0, 0.3, 0]), fov: 56, punch: [1290], loc: "beach" },                 // S17 your cooler is filled with foam
  { f: 1300, p0: B([2.0, 1.5, 3.6]), p1: B([1.6, 1.4, 3.0]), t0: B([-0.4, 0.7, 0]), t1: B([-0.4, 0.7, 0]), fov: 58, punch: [1339], loc: "beach" },            // S18 trapped air, like the kid's sawdust
];
export const CUTS = SHOTS.map((s) => s.f);
export const shotAt = (F: number) => { let i = 0; for (let k = 0; k < SHOTS.length; k++) if (F >= SHOTS[k].f) i = k; return i; };
const lerp3 = (a: number[], b: number[], t: number) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t] as V;
const ease = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * (1.15 - 0.15 * k); };
const push = (F: number, f: number) => F < f - 4 || F > f + 14 ? 0 : F < f ? (F - (f - 4)) / 4 : F < f + 7 ? 1 : 1 - (F - (f + 7)) / 7;
export const cam = (F: number): Shot => {
  const i = shotAt(F), d = SHOTS[i], end = i + 1 < SHOTS.length ? SHOTS[i + 1].f : FRAMES, k = ease((F - d.f) / (end - d.f));
  let pos = lerp3(d.p0, d.p1, k); const target = lerp3(d.t0, d.t1, k);
  const p = (d.punch ?? []).reduce((a, f) => Math.max(a, push(F, f)), 0);
  if (p > 0) pos = lerp3(pos, target, 0.14 * p);
  const dr = 0.012 * Math.hypot(pos[0] - target[0], pos[1] - target[1], pos[2] - target[2]);
  pos = [pos[0] + dr * Math.sin(F * 0.07), pos[1] + dr * 0.6 * Math.sin(F * 0.11 + 1), pos[2] + dr * Math.cos(F * 0.05)];
  return { pos, target, fov: d.fov, roll: (d.roll ?? 0) + 0.6 * Math.sin(F * 0.05), loc: d.loc };
};
export const locAt = (F: number) => SHOTS[shotAt(F)].loc;
