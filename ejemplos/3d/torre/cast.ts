// Torre · THE CAST (invented designs): the engineer (dark bowler, grey frock coat, mustache), the riveters (caps, work shirts),
// the artists (painters' caps, smocks) and the loudest one, a critic in a straw boater with a mustache.
import type { Style3 } from "../../kit/character/build";
import type { Face } from "../../kit/character/skeleton";
const SKIN = "#FFF1E2";
const BASE = { stripeA: "#2F62C9", stripeB: "#F7F0E8", bandana: "#F5B72A", dots: "#FFF6E2", skin: SKIN, skinShade: [0.82, 0.78, 0.95] as [number, number, number] };
const COAT = (c: string, btn = "#E8B63A") => [{ t: "plain" as const, color: c }, { t: "open" as const, s0: 0.0, s1: 1.3, a0: 0.1, a1: 0.28, inner: "#F4F0E6" }, { t: "buttons" as const, ang: 0.3, s0: 0.3, s1: 0.85, n: 4, r: 0.04, color: btn }];
export const ENG: Style3 = { ...BASE, width: 1.05, size: 1.0, clothes: COAT("#4a5260"), hat: { t: "hard", color: "#1e1a1c", ridge: "#100c0e" }, mark: { t: "mustache" } };
export const CRITIC: Style3 = { ...BASE, width: 1.16, size: 1.02, clothes: [...COAT("#6a2a3a"), { t: "band", s0: 1.12, s1: 1.26, color: "#f4f0e6" }], hat: { t: "straw", color: "#ecd08a", band: "#1e1e2a" }, mark: { t: "mustache" } };
export const ART1: Style3 = { ...BASE, width: 1.0, clothes: [{ t: "plain", color: "#3a6ab0" }, { t: "band", s0: 1.1, s1: 1.25, color: "#c9302c" }], hat: { t: "cap", color: "#1e1e2a" } };
export const ART2: Style3 = { ...BASE, width: 1.1, clothes: [{ t: "plain", color: "#e8dcc4" }, { t: "band", s0: 1.1, s1: 1.25, color: "#2f8a86" }], hat: { t: "cap", color: "#8a2a3a" }, mark: { t: "mustache" } };
export const ART3: Style3 = { ...BASE, width: 0.95, clothes: [{ t: "plain", color: "#6a8a3a" }], hat: { t: "cap", color: "#3a2a20" }, hair: { color: "#7a4a24", theta: 0.55, spikes: 4, amp: 0.05 } };
export const ART4: Style3 = { ...BASE, width: 1.05, clothes: [{ t: "stripes", a: "#2f4fa0", b: "#F3E6CF" }], hat: { t: "straw", color: "#d8b870", band: "#c9302c" } };
export const RIV1: Style3 = { ...BASE, width: 1.12, clothes: [{ t: "plain", color: "#3f5a8a" }, { t: "band", s0: 0.0, s1: 0.2, color: "#5a4636" }], hat: { t: "cap", color: "#2a2a34", peak: "#1a1a22" }, mark: { t: "mustache" } };
export const RIV2: Style3 = { ...BASE, width: 1.0, clothes: [{ t: "stripes", a: "#c9302c", b: "#F7F0E8" }], hat: { t: "cap", color: "#5a4636" } };
export const RIV3: Style3 = { ...BASE, width: 1.06, size: 0.94, clothes: [{ t: "plain", color: "#8a6a3a" }, { t: "band", s0: 1.1, s1: 1.25, color: "#2f62c9" }], hat: { t: "cap", color: "#3d5a8a", peak: "#2a3e62" } };

export const F_LAUGH: Face = { eyes: "arc", mouth: "laugh", mouthOpen: 1, brows: { ang: 0.2, height: 0.06 }, eyesY: 0.01 };
export const F_GRIN: Face = { eyes: "arc", mouth: "smile", brows: { ang: 0.12, height: 0.04 }, eyesY: 0.02 };
export const F_SMUG: Face = { eyes: "moon", lid: 0.45, mouth: "smirk", mouthTilt: 0.18, brows: { ang: 0.14, height: 0.05 }, eyesY: 0.02 };
export const F_PROUD: Face = { eyes: "O", mouth: "smile", brows: { ang: 0.1, height: 0.03 }, eyesY: 0.02 };
export const F_SHOCK: Face = { eyes: "O", mouth: "o", mouthOpen: 0.9, brows: { ang: 0.3, height: 0.12 }, eyesY: 0.0 };
export const F_MOCK: Face = { eyes: "moon", lid: 0.55, mouth: "teeth", mouthOpen: 0.6, brows: { ang: -0.2, height: 0.0 }, eyesY: 0.03 };
export const F_ANGRY: Face = { eyes: "moon", lid: 0.62, mouth: "teeth", mouthOpen: 0.7, brows: { ang: -0.38, height: -0.04 }, eyesY: 0.04 };
export const F_FOCUS: Face = { eyes: "moon", lid: 0.3, mouth: "line", mouthTilt: 0.05, brows: { ang: -0.18, height: 0.0 }, eyesY: 0.03 };
export const F_CONTENT: Face = { eyes: "arc", mouth: "smile", mouthTilt: 0.05, brows: { ang: 0.05, height: 0.02 }, eyesY: 0.03 };
export const F_CHEW: Face = { eyes: "arc", mouth: "wavy", mouthTilt: 0.12, brows: { ang: 0.08, height: 0.03 }, eyesY: 0.03 };
