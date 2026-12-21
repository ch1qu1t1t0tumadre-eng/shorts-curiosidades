// Atasco (3D near-real, Ricks-Clips "it's called…" line) · LAYOUT: words, the world (m), traffic, the shots.
// Story (made up; the physics is real): a phantom traffic jam / traffic shockwave — each driver reacts a little late and brakes a little
// harder than the car ahead, so a tiny slowdown grows as it travels backwards until cars far behind come to a full stop.
export const FPS = 30, FRAMES = 1674, WIDTH = 1080, HEIGHT = 1920;
export const D_SCALE = 0.45;
export const m2D = (m: number) => m / D_SCALE;
export type W = { t: string; f0: number; f1: number };
export const WORDS: W[] = [{"t":"If","f0":2,"f1":6},{"t":"one","f0":9,"f1":13},{"t":"guy","f0":15,"f1":19},{"t":"taps","f0":21,"f1":28},{"t":"his","f0":30,"f1":32},{"t":"brakes","f0":33,"f1":41},{"t":"on","f0":42,"f1":43},{"t":"an","f0":45,"f1":47},{"t":"empty","f0":51,"f1":56},{"t":"highway,","f0":58,"f1":75},{"t":"an","f0":78,"f1":81},{"t":"hour","f0":86,"f1":90},{"t":"later,","f0":96,"f1":105},{"t":"a","f0":107,"f1":109},{"t":"hundred","f0":111,"f1":120},{"t":"cars","f0":122,"f1":131},{"t":"will","f0":132,"f1":133},{"t":"be","f0":135,"f1":137},{"t":"stuck","f0":138,"f1":144},{"t":"in","f0":145,"f1":146},{"t":"a","f0":150,"f1":154},{"t":"traffic","f0":157,"f1":161},{"t":"jam...","f0":163,"f1":180},{"t":"with","f0":182,"f1":184},{"t":"nothing","f0":186,"f1":195},{"t":"in","f0":197,"f1":199},{"t":"front","f0":201,"f1":204},{"t":"of","f0":205,"f1":206},{"t":"them.","f0":208,"f1":223},{"t":"You","f0":225,"f1":227},{"t":"see,","f0":231,"f1":237},{"t":"the","f0":238,"f1":240},{"t":"highway","f0":243,"f1":251},{"t":"is","f0":254,"f1":257},{"t":"wide","f0":259,"f1":266},{"t":"open,","f0":270,"f1":279},{"t":"and","f0":281,"f1":283},{"t":"Earl","f0":286,"f1":291},{"t":"is","f0":294,"f1":296},{"t":"cruising","f0":298,"f1":306},{"t":"home,","f0":309,"f1":321},{"t":"when","f0":322,"f1":324},{"t":"a","f0":326,"f1":328},{"t":"squirrel","f0":330,"f1":341},{"t":"runs","f0":343,"f1":347},{"t":"across","f0":349,"f1":356},{"t":"the","f0":358,"f1":360},{"t":"road.","f0":364,"f1":379},{"t":"So","f0":385,"f1":390},{"t":"he","f0":392,"f1":394},{"t":"taps","f0":396,"f1":401},{"t":"the","f0":403,"f1":405},{"t":"brakes.","f0":406,"f1":424},{"t":"Just","f0":426,"f1":431},{"t":"once.","f0":433,"f1":452},{"t":"The","f0":454,"f1":456},{"t":"truck","f0":460,"f1":463},{"t":"behind","f0":465,"f1":474},{"t":"him","f0":477,"f1":480},{"t":"brakes","f0":481,"f1":489},{"t":"a","f0":490,"f1":491},{"t":"little","f0":494,"f1":497},{"t":"harder.","f0":500,"f1":516},{"t":"The","f0":517,"f1":519},{"t":"van","f0":521,"f1":523},{"t":"behind","f0":525,"f1":534},{"t":"that","f0":536,"f1":540},{"t":"one","f0":542,"f1":549},{"t":"stops","f0":553,"f1":557},{"t":"completely.","f0":560,"f1":583},{"t":"And","f0":585,"f1":587},{"t":"ten","f0":590,"f1":594},{"t":"miles","f0":596,"f1":600},{"t":"back,","f0":602,"f1":614},{"t":"cars","f0":615,"f1":621},{"t":"are","f0":624,"f1":626},{"t":"parked","f0":629,"f1":639},{"t":"bumper","f0":641,"f1":647},{"t":"to","f0":649,"f1":651},{"t":"bumper.","f0":654,"f1":672},{"t":"A","f0":674,"f1":675},{"t":"news","f0":677,"f1":681},{"t":"helicopter","f0":684,"f1":699},{"t":"flies","f0":703,"f1":707},{"t":"out","f0":709,"f1":714},{"t":"to","f0":716,"f1":718},{"t":"film","f0":720,"f1":724},{"t":"the","f0":726,"f1":731},{"t":"giant","f0":733,"f1":741},{"t":"crash.","f0":744,"f1":766},{"t":"There","f0":768,"f1":769},{"t":"is","f0":771,"f1":776},{"t":"no","f0":778,"f1":780},{"t":"crash.","f0":782,"f1":805},{"t":"The","f0":806,"f1":808},{"t":"sheriff","f0":810,"f1":816},{"t":"drives","f0":819,"f1":825},{"t":"the","f0":827,"f1":831},{"t":"whole","f0":836,"f1":840},{"t":"line","f0":844,"f1":849},{"t":"looking","f0":851,"f1":857},{"t":"for","f0":858,"f1":859},{"t":"a","f0":861,"f1":864},{"t":"wreck,","f0":865,"f1":878},{"t":"and","f0":879,"f1":881},{"t":"all","f0":883,"f1":885},{"t":"he","f0":887,"f1":889},{"t":"finds","f0":891,"f1":899},{"t":"is","f0":900,"f1":902},{"t":"a","f0":906,"f1":909},{"t":"kid","f0":912,"f1":915},{"t":"selling","f0":919,"f1":924},{"t":"lemonade,","f0":926,"f1":941},{"t":"who's","f0":942,"f1":947},{"t":"already","f0":949,"f1":958},{"t":"sold","f0":960,"f1":962},{"t":"out","f0":964,"f1":969},{"t":"twice.","f0":971,"f1":995},{"t":"So","f0":998,"f1":1001},{"t":"the","f0":1002,"f1":1003},{"t":"town","f0":1005,"f1":1011},{"t":"paints","f0":1014,"f1":1021},{"t":"a","f0":1024,"f1":1027},{"t":"brand-new","f0":1030,"f1":1037},{"t":"lane","f0":1039,"f1":1046},{"t":"to","f0":1048,"f1":1050},{"t":"fix","f0":1053,"f1":1056},{"t":"it.","f0":1063,"f1":1070},{"t":"Now","f0":1071,"f1":1078},{"t":"two","f0":1080,"f1":1084},{"t":"lanes","f0":1086,"f1":1091},{"t":"are","f0":1093,"f1":1095},{"t":"stuck.","f0":1097,"f1":1115},{"t":"So","f0":1116,"f1":1127},{"t":"how","f0":1129,"f1":1131},{"t":"does","f0":1134,"f1":1136},{"t":"this","f0":1138,"f1":1140},{"t":"keep","f0":1142,"f1":1146},{"t":"happening?","f0":1149,"f1":1169},{"t":"Well,","f0":1170,"f1":1180},{"t":"it's","f0":1181,"f1":1185},{"t":"called","f0":1189,"f1":1194},{"t":"a","f0":1197,"f1":1200},{"t":"phantom","f0":1203,"f1":1211},{"t":"traffic","f0":1213,"f1":1224},{"t":"jam.","f0":1232,"f1":1243},{"t":"When","f0":1245,"f1":1247},{"t":"one","f0":1249,"f1":1251},{"t":"car","f0":1254,"f1":1260},{"t":"slows","f0":1261,"f1":1269},{"t":"down,","f0":1275,"f1":1282},{"t":"the","f0":1283,"f1":1284},{"t":"driver","f0":1288,"f1":1292},{"t":"behind","f0":1295,"f1":1305},{"t":"reacts","f0":1309,"f1":1316},{"t":"a","f0":1317,"f1":1318},{"t":"little","f0":1321,"f1":1324},{"t":"late,","f0":1330,"f1":1336},{"t":"and","f0":1338,"f1":1339},{"t":"brakes","f0":1340,"f1":1346},{"t":"a","f0":1348,"f1":1349},{"t":"little","f0":1350,"f1":1354},{"t":"harder,","f0":1356,"f1":1374},{"t":"and","f0":1376,"f1":1378},{"t":"so","f0":1380,"f1":1382},{"t":"does","f0":1384,"f1":1386},{"t":"the","f0":1387,"f1":1389},{"t":"next","f0":1391,"f1":1397},{"t":"one.","f0":1399,"f1":1411},{"t":"The","f0":1412,"f1":1414},{"t":"slowdown","f0":1416,"f1":1429},{"t":"grows","f0":1431,"f1":1442},{"t":"as","f0":1443,"f1":1444},{"t":"it","f0":1446,"f1":1449},{"t":"travels","f0":1451,"f1":1461},{"t":"backwards,","f0":1464,"f1":1480},{"t":"like","f0":1481,"f1":1483},{"t":"a","f0":1487,"f1":1488},{"t":"wave,","f0":1489,"f1":1507},{"t":"until","f0":1510,"f1":1513},{"t":"cars","f0":1519,"f1":1526},{"t":"miles","f0":1527,"f1":1534},{"t":"behind","f0":1536,"f1":1549},{"t":"come","f0":1551,"f1":1556},{"t":"to","f0":1557,"f1":1558},{"t":"a","f0":1564,"f1":1566},{"t":"full","f0":1569,"f1":1571},{"t":"stop...","f0":1573,"f1":1591},{"t":"all","f0":1592,"f1":1596},{"t":"because,","f0":1606,"f1":1617},{"t":"if","f0":1618,"f1":1624},{"t":"one","f0":1626,"f1":1631},{"t":"guy","f0":1632,"f1":1637},{"t":"taps","f0":1639,"f1":1646},{"t":"his","f0":1648,"f1":1650},{"t":"brakes,","f0":1652,"f1":1671}];
export const wordsIn = (a: number, b: number) => WORDS.filter((w) => w.f0 >= a && w.f0 < b);
export const sm = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };
export const rp = (f: number, a: number, b: number) => sm((f - a) / (b - a));
export const lin = (f: number, a: number, b: number) => Math.min(1, Math.max(0, (f - a) / (b - a)));
export const bump = (f: number, a: number, b: number) => rp(f, a, a + 4) * (1 - rp(f, b - 4, b));

// ---------- the world (m): road along x, traffic heads +x in the lane at z = 1.8; the paved shoulder (z 3.6..7.2) becomes a new lane ----------
export const LANE = 1.8, LANE2 = 5.4;
export const NQ = 44;                                 // cars per lane in the jam (front at x = 0)
export const qX = (i: number) => -i * 7.2 - (i % 3) * 0.4;
export const LEMON: [number, number] = [-150, 10.6];   // the lemonade stand
export const SQX = 276;                               // where the squirrel crosses
/** Earl's pickup (x of its centre) */
export const earlX = (F: number) => F < 78 ? 320 + 0.667 * F : F >= 1592 ? 320 + 0.667 * (F - 1592) : 150 + 0.667 * (F - 225) - 6 * rp(F, 400, 440);
export const earlBrake = (F: number) => Math.max(bump(F, 24, 40), bump(F, 398, 420), bump(F, 1640, 1662));
export const truckX = (F: number) => earlX(F) - 26 - 9 * rp(F, 478, 512);
export const vanX = (F: number) => earlX(F) - 46 - 20 * rp(F, 530, 562) - 0.667 * Math.max(0, F - 562);
export const heliX = (F: number) => -260 + 1.6 * (F - 674);
export const sherX = (F: number) => F < 879 ? -250 + 0.45 * (F - 806) - 0.0 : LEMON[0] + 4.2;
export const cartX = (F: number) => -50 + 0.32 * (F - 998);
export const demoX = (F: number) => 120 + 0.5 * (F - 1245) - 3 * rp(F, 1262, 1300);
export const lastX = (F: number) => qX(NQ - 1) - 9 * (1 - rp(F, 1515, 1575));
export const night = (_F: number) => 0;

type V3 = [number, number, number];
export type Shot = { pos: V3; target: V3; fov: number; roll: number; blur: number; i: number };
type Fol = "earl" | "truck" | "van" | "heli" | "sher" | "cart" | "demo" | "demoB" | "demoC" | "last";
type Def = { f: number; p0: V3; p1: V3; t0: V3; t1: V3; fov: number; roll?: number; punch?: number[]; whip?: number; fol?: Fol };
const L = LANE, LX = LEMON[0], LZ = LEMON[1];
export const SHOTS: Def[] = [
  { f: 0, p0: [-6.5, 1.7, L - 3.4], p1: [-6.0, 1.6, L - 3.2], t0: [1, 1.0, L], t1: [1, 1.0, L], fov: 46, fol: "earl", punch: [30] },                       // S0 if one guy taps his brakes on an empty highway
  { f: 51, p0: [-50, 48, -30], p1: [-40, 44, -26], t0: [25, 0, L], t1: [30, 0, L], fov: 50, fol: "earl", whip: 1 },                                     // S1 … empty highway
  { f: 78, p0: [-150, 55, -45], p1: [-130, 50, -40], t0: [-60, 0, 2], t1: [-55, 0, 2], fov: 50, whip: -1, punch: [122] },                                // S2 an hour later, a hundred cars
  { f: 138, p0: [qX(3) + 1.8, 1.35, L - 3.4], p1: [qX(3) + 1.6, 1.33, L - 3.2], t0: [qX(3) - 0.1, 1.25, L - 0.4], t1: [qX(3) - 0.1, 1.25, L - 0.4], fov: 44, whip: 1 }, // S3 stuck in a traffic jam
  { f: 182, p0: [-7, 2.4, L + 0.4], p1: [-6, 2.2, L + 0.3], t0: [40, 1.0, L], t1: [40, 1.0, L], fov: 50, whip: -1, punch: [208] },                       // S4 with nothing in front of them
  { f: 225, p0: [45, 3.0, -10], p1: [40, 2.6, -9], t0: [0, 1.0, L], t1: [0, 1.0, L], fov: 48, fol: "earl", whip: 1 },                                    // S5 the highway is wide open
  { f: 281, p0: [1.4, 1.65, L - 3.8], p1: [1.2, 1.62, L - 3.6], t0: [0.45, 1.45, L - 0.45], t1: [0.45, 1.45, L - 0.45], fov: 40, fol: "earl", whip: -1 },   // S6 Earl is cruising home
  { f: 322, p0: [SQX + 1.4, 0.32, -5.0], p1: [SQX + 1.3, 0.3, -4.8], t0: [SQX, 0.25, 1.5], t1: [SQX, 0.2, 0.5], fov: 46, whip: 1 },             // S7 a squirrel runs across the road
  { f: 385, p0: [-9, 1.6, L + 2.6], p1: [-8.4, 1.55, L + 2.4], t0: [-1, 0.9, L], t1: [-1, 0.9, L], fov: 46, fol: "earl", whip: -1, punch: [403] }, // S8 so he taps the brakes
  { f: 426, p0: [1.4, 1.65, L - 3.8], p1: [1.2, 1.62, L - 3.6], t0: [0.45, 1.45, L - 0.45], t1: [0.45, 1.45, L - 0.45], fov: 40, fol: "earl", whip: 1 },   // S9 just once
  { f: 454, p0: [9, 2.4, L - 4.5], p1: [8, 2.3, L - 4.2], t0: [2, 1.8, L], t1: [2, 1.8, L], fov: 48, fol: "truck", whip: -1, punch: [490] },              // S10 the truck behind him brakes a little harder
  { f: 517, p0: [4.5, 1.8, L - 6.5], p1: [4.1, 1.75, L - 6.1], t0: [0.4, 1.3, L], t1: [0.4, 1.3, L], fov: 48, fol: "van", whip: 1, punch: [560] },        // S11 the van behind that one stops completely
  { f: 585, p0: [-25, 7, -14], p1: [-22, 6.5, -13], t0: [-130, 0, 2], t1: [-130, 0, 2], fov: 34, whip: -1, punch: [654] },                               // S12 ten miles back, bumper to bumper
  { f: 674, p0: [-11, 20.5, -24], p1: [-9, 20.5, -22.5], t0: [0, 22, -12], t1: [0, 22, -12], fov: 48, fol: "heli", whip: 1 },                                 // S13 a news helicopter flies out
  { f: 733, p0: [40, 32, -30], p1: [36, 30, -27], t0: [0, 0, 2], t1: [2, 0, 2], fov: 40, whip: -1 },                                                     // S14 to film the giant crash
  { f: 768, p0: [36, 30, -27], p1: [34, 29, -25], t0: [8, 0, 2], t1: [10, 0, 2], fov: 22, punch: [782] },                                                 // S15 there is no crash
  { f: 806, p0: [6, 1.5, 11], p1: [5, 1.4, 10.5], t0: [0, 1.0, LANE2], t1: [0, 1.0, LANE2], fov: 48, fol: "sher", whip: 1 },                            // S16 the sheriff drives the whole line
  { f: 851, p0: [1.4, 1.45, 3.3], p1: [1.2, 1.45, 3.4], t0: [-0.1, 1.35, LANE2 - 0.45], t1: [-0.1, 1.35, LANE2 - 0.45], fov: 44, fol: "sher", whip: -1 }, // S17 looking for a wreck
  { f: 879, p0: [LX - 1.5, 1.4, LZ - 5.0], p1: [LX - 1.3, 1.38, LZ - 4.7], t0: [LX + 0.6, 1.0, LZ - 0.2], t1: [LX + 0.6, 1.0, LZ - 0.2], fov: 50, whip: 1 },                                // S18 all he finds is a kid selling lemonade
  { f: 942, p0: [LX + 1.6, 1.15, LZ - 2.7], p1: [LX + 1.4, 1.15, LZ - 2.5], t0: [LX, 1.15, LZ - 0.1], t1: [LX, 1.15, LZ - 0.1], fov: 44, whip: -1, punch: [971] }, // S19 who's already sold out twice
  { f: 998, p0: [3.2, 0.7, 9.6], p1: [3.0, 0.65, 9.4], t0: [0, 0.4, 7.2], t1: [0, 0.4, 7.2], fov: 46, fol: "cart", whip: 1 },                            // S20 the town paints a brand-new lane
  { f: 1071, p0: [-110, 42, -32], p1: [-100, 40, -30], t0: [-45, 0, 4], t1: [-42, 0, 4], fov: 50, whip: -1, punch: [1097] },                               // S21 now two lanes are stuck
  { f: 1116, p0: [LX + 4.6, 1.3, 6.6], p1: [LX + 4.4, 1.3, 6.8], t0: [LX + 3.0, 1.2, 8.6], t1: [LX + 3.0, 1.2, 8.6], fov: 44, whip: 1, punch: [1149] }, // S22 so how does this keep happening?
  { f: 1170, p0: [10, 26, -14], p1: [4, 24, -12], t0: [-35, 0, 3], t1: [-40, 0, 3], fov: 48, whip: -1, punch: [1232] },                                   // S23 it's called a phantom traffic jam
  { f: 1245, p0: [-36, 2.4, L + 1.6], p1: [-35, 2.3, L + 1.5], t0: [0, 1.0, L], t1: [0, 1.0, L], fov: 40, fol: "demo", whip: 1 },                           // S24 when one car slows down
  { f: 1283, p0: [1.3, 1.3, L - 3.3], p1: [1.2, 1.28, L - 3.1], t0: [-0.1, 1.25, L - 0.42], t1: [-0.1, 1.25, L - 0.42], fov: 40, fol: "demoB", whip: -1, punch: [1330] }, // S25 the driver behind reacts a little late
  { f: 1338, p0: [4.5, 1.0, L - 4.4], p1: [4.2, 0.95, L - 4.1], t0: [0, 0.9, L], t1: [0, 0.9, L], fov: 46, fol: "demoB", whip: 1, punch: [1356] },      // S26 and brakes a little harder
  { f: 1376, p0: [4.5, 1.0, L - 4.4], p1: [4.2, 0.95, L - 4.1], t0: [0, 0.9, L], t1: [0, 0.9, L], fov: 46, fol: "demoC", whip: -1, punch: [1399] },     // S27 and so does the next one
  { f: 1412, p0: [12, 20, -16], p1: [-70, 20, -16], t0: [-12, 0, 2], t1: [-95, 0, 2], fov: 50, whip: 1 },                                              // S28 the slowdown grows backwards, like a wave
  { f: 1510, p0: [1.4, 1.3, L - 3.4], p1: [1.3, 1.28, L - 3.2], t0: [-0.1, 1.25, L - 0.42], t1: [-0.1, 1.25, L - 0.42], fov: 44, fol: "last", whip: -1, punch: [1573] }, // S29 cars miles behind come to a full stop
  { f: 1592, p0: [-6.5, 1.7, L - 3.4], p1: [-6.0, 1.6, L - 3.2], t0: [1, 1.0, L], t1: [1, 1.0, L], fov: 46, fol: "earl", whip: 1, punch: [1645] },      // S30 all because, if one guy taps his brakes
];
export const follow = (fol: Fol | undefined, F: number) => !fol ? 0 : fol === "earl" ? earlX(F) : fol === "truck" ? truckX(F) : fol === "van" ? vanX(F) : fol === "heli" ? heliX(F)
  : fol === "sher" ? sherX(F) : fol === "cart" ? cartX(F) : fol === "demo" ? demoX(F) : fol === "demoB" ? demoX(F) - 12 : fol === "demoC" ? demoX(F) - 24 : lastX(F);
export const shotAt = (F: number) => { let i = 0; for (let k = 0; k < SHOTS.length; k++) if (F >= SHOTS[k].f) i = k; return i; };
const lerp3 = (a: number[], b: number[], t: number) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t] as V3;
const ease = (t: number) => { const k = Math.min(1, Math.max(0, t)); return k * k * k * (k * (6 * k - 15) + 10) * 0.6 + k * 0.4; };
const push = (F: number, f: number) => F < f - 4 || F > f + 14 ? 0 : F < f ? (F - (f - 4)) / 4 : F < f + 7 ? 1 : 1 - (F - (f + 7)) / 7;
const W_LEN = 7;
export const cam = (F: number): Shot => {
  const i = shotAt(F), d = SHOTS[i], end = i + 1 < SHOTS.length ? SHOTS[i + 1].f : FRAMES, k = ease((F - d.f) / (end - d.f)), ox = follow(d.fol, F);
  let pos = lerp3(d.p0, d.p1, k); let target = lerp3(d.t0, d.t1, k);
  pos = [pos[0] + ox, pos[1], pos[2]]; target = [target[0] + ox, target[1], target[2]];
  const p = (d.punch ?? []).reduce((a, f) => Math.max(a, push(F, f)), 0);
  if (p > 0) pos = lerp3(pos, target, 0.1 * p);
  const dr = Math.min(0.3, 0.006 * Math.hypot(pos[0] - target[0], pos[1] - target[1], pos[2] - target[2]));
  pos = [pos[0] + dr * Math.sin(F * 0.07), pos[1] + dr * 0.6 * Math.sin(F * 0.11 + 1), pos[2] + dr * Math.cos(F * 0.05)];
  if (d.fol === "earl" || d.fol === "sher" || d.fol === "demo") pos = [pos[0], pos[1] + 0.012 * Math.sin(F * 1.3), pos[2]];   // road rumble
  let whip = 0; const nxt = SHOTS[i + 1];
  if (nxt?.whip && F > nxt.f - W_LEN) whip = nxt.whip * ((F - (nxt.f - W_LEN)) / W_LEN) ** 2;
  if (d.whip && F < d.f + W_LEN) whip = -d.whip * (1 - (F - d.f) / W_LEN) ** 2;
  if (whip) { const fx = target[0] - pos[0], fz = target[2] - pos[2], Lh = Math.hypot(fx, fz) || 1, dist = Math.hypot(fx, target[1] - pos[1], fz);
    target = [target[0] + (-fz / Lh) * whip * dist * 0.9, target[1], target[2] + (fx / Lh) * whip * dist * 0.9]; }
  return { pos, target, fov: d.fov, roll: (d.roll ?? 0) + 0.4 * Math.sin(F * 0.05) + 8 * whip, blur: Math.abs(whip), i };
};
