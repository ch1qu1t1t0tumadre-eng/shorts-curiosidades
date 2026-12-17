// Cuerda · THE CAST (invented designs): the kid walker (newsboy cap, teal vest, red neckerchief), the champion (strongman stripes,
// mustache), another walker and the fair crowd.
import type { Style3 } from "../../kit/character/build";
import type { Face } from "../../kit/character/skeleton";
const SKIN = "#FFF1E2";
const BASE = { stripeA: "#2F62C9", stripeB: "#F7F0E8", bandana: "#F5B72A", dots: "#FFF6E2", skin: SKIN, skinShade: [0.82, 0.78, 0.95] as [number, number, number] };
export const KID: Style3 = { ...BASE, size: 0.88, clothes: [{ t: "plain", color: "#2f8a86" }, { t: "panel", s0: 0.0, s1: 0.95, a: 0.55, color: "#2a7470" }, { t: "buttons", ang: 0.0, s0: 0.3, s1: 0.85, n: 4, r: 0.035, color: "#E8B63A" }, { t: "band", s0: 1.12, s1: 1.26, color: "#c9302c" }],
  hat: { t: "cap", color: "#3d5a8a", peak: "#2a3e62" }, hair: { color: "#7a4a24", theta: 0.55, spikes: 4, amp: 0.05 } };
export const CHAMP: Style3 = { ...BASE, width: 1.2, size: 1.06, clothes: [{ t: "stripes", a: "#c9302c", b: "#F7F0E8" }, { t: "band", s0: 0.0, s1: 0.22, color: "#1e1e2a" }],
  hat: null, hair: { color: "#1a1418", theta: 0.45, spikes: 2, amp: 0.02 }, mark: { t: "mustache" } };
export const W2: Style3 = { ...BASE, width: 1.05, size: 1.04, clothes: [{ t: "stripes", a: "#2f4fa0", b: "#F3E6CF" }], hat: { t: "cap", color: "#2a2a34" }, mark: { t: "mustache" } };
export const C1: Style3 = { ...BASE, width: 1.1, clothes: [{ t: "plain", color: "#5a4636" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.1, a1: 0.28, inner: "#F4F0E6" }, { t: "buttons", ang: 0.3, s0: 0.3, s1: 0.85, n: 3, r: 0.04, color: "#E8B63A" }], hat: { t: "hard", color: "#2a2228" } };
export const C2: Style3 = { ...BASE, clothes: [{ t: "plain", color: "#b8862a" }, { t: "band", s0: 1.12, s1: 1.25, color: "#2f6ab0" }], hat: { t: "straw", color: "#e2c27a", band: "#8a3a2a" } };
export const C3: Style3 = { ...BASE, width: 0.95, clothes: [{ t: "stripes", a: "#7a3a8a", b: "#F3E6CF" }], hat: null, hair: { color: "#c8682a", theta: 0.6, spikes: 5, amp: 0.05 } };
export const C4: Style3 = { ...BASE, width: 1.15, clothes: [{ t: "plain", color: "#4f7a4a" }, { t: "panel", s0: 0.0, s1: 0.9, a: 0.55, color: "#3a5a36" }], hat: { t: "straw", color: "#d8b870", band: "#2a4a6a" }, mark: { t: "mustache" } };
export const C5: Style3 = { ...BASE, clothes: [{ t: "plain", color: "#8a3a3a" }], hat: { t: "cap", color: "#6b5a48", peak: "#5a4a3a" } };

export const F_LAUGH: Face = { eyes: "arc", mouth: "laugh", mouthOpen: 1, brows: { ang: 0.2, height: 0.06 }, eyesY: 0.01 };
export const F_GRIN: Face = { eyes: "arc", mouth: "smile", brows: { ang: 0.12, height: 0.04 }, eyesY: 0.02 };
export const F_SMUG: Face = { eyes: "moon", lid: 0.45, mouth: "smirk", mouthTilt: 0.18, brows: { ang: 0.14, height: 0.05 }, eyesY: 0.02 };
export const F_PROUD: Face = { eyes: "O", mouth: "smile", brows: { ang: 0.1, height: 0.03 }, eyesY: 0.02 };
export const F_SHOCK: Face = { eyes: "O", mouth: "o", mouthOpen: 0.9, brows: { ang: 0.3, height: 0.12 }, eyesY: 0.0 };
export const F_SCARED: Face = { eyes: "O", mouth: "wavy", brows: { ang: 0.32, height: 0.08 }, eyesY: 0.03 };
export const F_MOCK: Face = { eyes: "moon", lid: 0.55, mouth: "teeth", mouthOpen: 0.6, brows: { ang: -0.2, height: 0.0 }, eyesY: 0.03 };
export const F_SAD: Face = { eyes: "line", mouth: "wavy", mouthTilt: -0.1, brows: { ang: 0.3, height: 0.06 }, eyesY: 0.03 };
export const F_FOCUS: Face = { eyes: "moon", lid: 0.3, mouth: "line", mouthTilt: 0.05, brows: { ang: -0.18, height: 0.0 }, eyesY: 0.03 };
