// Hielo · THE CAST (invented designs). 1850s farm town: the kid farmer (straw hat), the iceman (grey coat, mustache), townsfolk.
import type { Style3 } from "../../kit/character/build";
import type { Face } from "../../kit/character/skeleton";
const SKIN = "#FFF1E2";
const BASE = { stripeA: "#2F62C9", stripeB: "#F7F0E8", bandana: "#F5B72A", dots: "#FFF6E2", skin: SKIN, skinShade: [0.82, 0.78, 0.95] as [number, number, number] };
/** the kid: blue overalls on a red-check shirt, straw hat, a red scarf */
export const KID: Style3 = { ...BASE, clothes: [{ t: "stripes", a: "#c9302c", b: "#F3E6CF" }, { t: "panel", s0: 0.0, s1: 0.8, a: 0.5, color: "#3a64a8" }, { t: "band", s0: 1.12, s1: 1.25, color: "#d8352a" }],
  hat: { t: "straw", color: "#e2c27a", band: "#8a3a2a" }, hair: { color: "#7a4a24", theta: 0.5, spikes: 4, amp: 0.04 } };
/** the iceman: long grey coat, big, mustache, flat cap */
export const ICEMAN: Style3 = { ...BASE, width: 1.18, size: 1.04, clothes: [{ t: "plain", color: "#5a6270" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.1, a1: 0.28, inner: "#e8eef4" }, { t: "buttons", ang: 0.3, s0: 0.3, s1: 0.85, n: 4, r: 0.04, color: "#c8ccd4" }],
  hat: { t: "cap", color: "#3a3f4a", peak: "#2a2e36" }, mark: { t: "mustache" } };
export const T1: Style3 = { ...BASE, clothes: [{ t: "plain", color: "#8a5a3a" }, { t: "band", s0: 1.12, s1: 1.25, color: "#2f6ab0" }], hat: { t: "cap", color: "#6b5a48", peak: "#5a4a3a" } };
export const T2: Style3 = { ...BASE, width: 1.08, clothes: [{ t: "plain", color: "#4f7a4a" }, { t: "panel", s0: 0.0, s1: 0.9, a: 0.55, color: "#3a5a36" }], hat: { t: "straw", color: "#d8b870", band: "#2a4a6a" } };
export const T3: Style3 = { ...BASE, width: 0.95, clothes: [{ t: "stripes", a: "#7a3a8a", b: "#F3E6CF" }], hat: null, hair: { color: "#1e1a2a", theta: 0.55, spikes: 3, amp: 0.03 } };
export const T4: Style3 = { ...BASE, clothes: [{ t: "plain", color: "#b8862a" }, { t: "band", s0: 1.12, s1: 1.25, color: "#c9302c" }], hat: { t: "cap", color: "#3a3a48" } };

export const F_LAUGH: Face = { eyes: "arc", mouth: "laugh", mouthOpen: 1, brows: { ang: 0.2, height: 0.06 }, eyesY: 0.01 };
export const F_GRIN: Face = { eyes: "arc", mouth: "smile", brows: { ang: 0.12, height: 0.04 }, eyesY: 0.02 };
export const F_SMUG: Face = { eyes: "moon", lid: 0.45, mouth: "smirk", mouthTilt: 0.18, brows: { ang: 0.14, height: 0.05 }, eyesY: 0.02 };
export const F_PROUD: Face = { eyes: "O", mouth: "smile", brows: { ang: 0.1, height: 0.03 }, eyesY: 0.02 };
export const F_SHOCK: Face = { eyes: "O", mouth: "o", mouthOpen: 0.8, brows: { ang: 0.25, height: 0.1 }, eyesY: 0.0 };
export const F_ANGRY: Face = { eyes: "moon", lid: 0.62, mouth: "teeth", mouthOpen: 0.7, brows: { ang: -0.38, height: -0.04 }, eyesY: 0.04 };
export const F_SAD: Face = { eyes: "line", mouth: "wavy", mouthTilt: -0.1, brows: { ang: 0.3, height: 0.06 }, eyesY: 0.03 };
export const F_FOCUS: Face = { eyes: "moon", lid: 0.3, mouth: "line", mouthTilt: 0.05, brows: { ang: -0.12, height: 0.0 }, eyesY: 0.03 };
export const F_SHEEP: Face = { eyes: "line", mouth: "wavy", mouthTilt: 0.1, brows: { ang: 0.3, height: 0.06 }, eyesY: 0.03 };
