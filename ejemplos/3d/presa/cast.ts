// Presa · THE CAST (invented designs): the kid engineer (yellow hard hat, pink cheeks), the rival builder (orange hard hat, sunglasses,
// mustache), the kid's boss (bowler, mustache; his face goes purple), the crews and the county man.
import type { Style3 } from "../../kit/character/build";
import type { Face } from "../../kit/character/skeleton";
const SKIN = "#FFF1E2";
const BASE = { stripeA: "#2F62C9", stripeB: "#F7F0E8", bandana: "#F5B72A", dots: "#FFF6E2", skin: SKIN, skinShade: [0.82, 0.78, 0.95] as [number, number, number] };
const VEST = (c: string) => [{ t: "plain" as const, color: c }, { t: "band" as const, s0: 0.42, s1: 0.5, color: "#f4f0c8" }, { t: "band" as const, s0: 0.7, s1: 0.78, color: "#f4f0c8" }];
export const KID: Style3 = { ...BASE, size: 0.9, clothes: [{ t: "plain", color: "#2f6ab0" }, { t: "panel", s0: 0.0, s1: 0.95, a: 0.55, color: "#e8762a" }, { t: "band", s0: 0.45, s1: 0.52, color: "#f4f0c8" }],
  hat: { t: "hard", color: "#f2c230", ridge: "#d8a820" }, hair: { color: "#7a4a24", theta: 0.55, spikes: 4, amp: 0.05 } };
export const RIVAL: Style3 = { ...BASE, width: 1.18, size: 1.05, clothes: VEST("#e8762a"), hat: { t: "hard", color: "#e8762a", ridge: "#c85a1a" }, mark: { t: "mustache" } };
export const BOSS: Style3 = { ...BASE, width: 1.22, size: 1.04, clothes: [{ t: "plain", color: "#5a6270" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.1, a1: 0.28, inner: "#F4F0E6" }, { t: "buttons", ang: 0.3, s0: 0.3, s1: 0.85, n: 4, r: 0.04, color: "#E8B63A" }],
  hat: { t: "hard", color: "#3a2e2a", ridge: "#2a201c" }, mark: { t: "mustache" } };
export const BOSS_PURPLE: Style3 = { ...BOSS, skin: "#a886e0", skinShade: [0.78, 0.72, 0.95] };
export const CREW1: Style3 = { ...BASE, clothes: VEST("#3f8a4a"), hat: { t: "hard", color: "#f6f2ea" } };
export const CREW2: Style3 = { ...BASE, width: 1.12, clothes: VEST("#8a5a3a"), hat: { t: "hard", color: "#f2c230" }, mark: { t: "mustache" } };
export const CREW3: Style3 = { ...BASE, width: 0.96, clothes: VEST("#7a3a8a"), hat: { t: "hard", color: "#f6f2ea" } };
export const OFFICIAL: Style3 = { ...BASE, width: 1.08, clothes: [{ t: "plain", color: "#2a3a5a" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.12, a1: 0.3, inner: "#F4F0E6" }], hat: { t: "straw", color: "#e2c27a", band: "#2a3a5a" } };

export const F_LAUGH: Face = { eyes: "arc", mouth: "laugh", mouthOpen: 1, brows: { ang: 0.2, height: 0.06 }, eyesY: 0.01 };
export const F_GRIN: Face = { eyes: "arc", mouth: "smile", brows: { ang: 0.12, height: 0.04 }, eyesY: 0.02 };
export const F_SMUG: Face = { eyes: "moon", lid: 0.45, mouth: "smirk", mouthTilt: 0.18, brows: { ang: 0.14, height: 0.05 }, eyesY: 0.02 };
export const F_PROUD: Face = { eyes: "O", mouth: "smile", brows: { ang: 0.1, height: 0.03 }, eyesY: 0.02 };
export const F_SHOCK: Face = { eyes: "O", mouth: "o", mouthOpen: 0.9, brows: { ang: 0.3, height: 0.12 }, eyesY: 0.0 };
export const F_MOCK: Face = { eyes: "moon", lid: 0.55, mouth: "teeth", mouthOpen: 0.6, brows: { ang: -0.2, height: 0.0 }, eyesY: 0.03 };
export const F_ANGRY: Face = { eyes: "moon", lid: 0.62, mouth: "teeth", mouthOpen: 0.7, brows: { ang: -0.38, height: -0.04 }, eyesY: 0.04 };
export const F_SAD: Face = { eyes: "line", mouth: "wavy", mouthTilt: -0.1, brows: { ang: 0.3, height: 0.06 }, eyesY: 0.03 };
export const F_FOCUS: Face = { eyes: "moon", lid: 0.3, mouth: "line", mouthTilt: 0.05, brows: { ang: -0.18, height: 0.0 }, eyesY: 0.03 };
export const F_SHEEP: Face = { eyes: "line", mouth: "wavy", mouthTilt: 0.1, brows: { ang: 0.3, height: 0.06 }, eyesY: 0.03 };
