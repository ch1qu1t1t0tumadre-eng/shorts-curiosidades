// BigBen · THE CAST (invented): the clock keeper (cap, waistcoat, mustache), the young messenger, the pompous official.
import type { Style3 } from "../../kit/character/build";
import type { Face } from "../../kit/character/skeleton";
const SKIN = "#FFF1E2";
const BASE = { stripeA: "#2F62C9", stripeB: "#F7F0E8", bandana: "#F5B72A", dots: "#FFF6E2", skin: SKIN, skinShade: [0.82, 0.78, 0.95] as [number, number, number] };
const COAT = (c: string, btn = "#E8B63A") => [{ t: "plain" as const, color: c }, { t: "open" as const, s0: 0.0, s1: 1.3, a0: 0.1, a1: 0.28, inner: "#F4F0E6" }, { t: "buttons" as const, ang: 0.3, s0: 0.3, s1: 0.85, n: 4, r: 0.04, color: btn }];
export const KEEPER: Style3 = { ...BASE, width: 1.08, size: 1.0, clothes: [{ t: "plain", color: "#2f4a6a" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.1, a1: 0.24, inner: "#e8dcc4" }, { t: "buttons", ang: 0.3, s0: 0.3, s1: 0.85, n: 3, r: 0.04, color: "#c8a040" }], hat: { t: "cap", color: "#1e2a3a", peak: "#141c28" }, mark: { t: "mustache" } };
export const MESSENGER: Style3 = { ...BASE, width: 0.96, size: 0.92, clothes: [{ t: "plain", color: "#c9302c" }, { t: "buttons", ang: 0.0, s0: 0.3, s1: 0.85, n: 4, r: 0.035, color: "#E8B63A" }], hat: { t: "cap", color: "#8a1e1e" }, hair: { color: "#7a4a24", theta: 0.55, spikes: 4, amp: 0.05 } };
export const OFFICIAL: Style3 = { ...BASE, width: 1.22, size: 1.04, clothes: [{ t: "plain", color: "#2a2a30" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.1, a1: 0.28, inner: "#F4F0E6" }, { t: "band", s0: 1.1, s1: 1.25, color: "#6a1e2a" }], hat: { t: "hard", color: "#1e1a1c", ridge: "#100c0e" }, mark: { t: "mustache" } };

export const F_LAUGH: Face = { eyes: "arc", mouth: "laugh", mouthOpen: 1, brows: { ang: 0.2, height: 0.06 }, eyesY: 0.01 };
export const F_GRIN: Face = { eyes: "arc", mouth: "smile", brows: { ang: 0.12, height: 0.04 }, eyesY: 0.02 };
export const F_SMUG: Face = { eyes: "moon", lid: 0.45, mouth: "smirk", mouthTilt: 0.18, brows: { ang: 0.14, height: 0.05 }, eyesY: 0.02 };
export const F_PROUD: Face = { eyes: "O", mouth: "smile", brows: { ang: 0.1, height: 0.03 }, eyesY: 0.02 };
export const F_SHOCK: Face = { eyes: "O", mouth: "o", mouthOpen: 0.9, brows: { ang: 0.3, height: 0.12 }, eyesY: 0.0 };
export const F_MOCK: Face = { eyes: "moon", lid: 0.55, mouth: "teeth", mouthOpen: 0.6, brows: { ang: -0.2, height: 0.0 }, eyesY: 0.03 };
export const F_ANGRY: Face = { eyes: "moon", lid: 0.62, mouth: "teeth", mouthOpen: 0.7, brows: { ang: -0.38, height: -0.04 }, eyesY: 0.04 };
export const F_FOCUS: Face = { eyes: "moon", lid: 0.3, mouth: "line", mouthTilt: 0.05, brows: { ang: -0.18, height: 0.0 }, eyesY: 0.03 };
export const F_CONTENT: Face = { eyes: "arc", mouth: "smile", mouthTilt: 0.05, brows: { ang: 0.05, height: 0.02 }, eyesY: 0.03 };
export const F_SHEEP: Face = { eyes: "line", mouth: "wavy", mouthTilt: 0.1, brows: { ang: 0.3, height: 0.06 }, eyesY: 0.03 };
export const F_SAD: Face = { eyes: "line", mouth: "wavy", mouthTilt: -0.1, brows: { ang: 0.3, height: 0.06 }, eyesY: 0.03 };
export const F_CHEW: Face = { eyes: "arc", mouth: "wavy", mouthTilt: 0.12, brows: { ang: 0.08, height: 0.03 }, eyesY: 0.03 };
