// Barco · THE CAST (invented designs). 1770s harbour: tricorn captains, an admiral, sailors with flat caps.
import type { Style3 } from "../../kit/character/build";
import type { Face } from "../../kit/character/skeleton";
const SKIN = "#FFF1E2";
const BASE = { stripeA: "#2F62C9", stripeB: "#F7F0E8", bandana: "#F5B72A", dots: "#FFF6E2", skin: SKIN, skinShade: [0.82, 0.78, 0.95] as [number, number, number] };
/** the kid captain: blue coat, white shirt, black tricorn */
export const KID: Style3 = { ...BASE, clothes: [{ t: "plain", color: "#2f5fae" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.12, a1: 0.3, inner: "#F4F0E6" }, { t: "buttons", ang: 0.3, s0: 0.3, s1: 0.85, n: 4, r: 0.035, color: "#E8B63A" }],
  hat: { t: "tricorn", color: "#22222a", trim: "#E8B63A" }, hair: { color: "#5a3420", theta: 0.5, spikes: 4, amp: 0.04 } };
/** the rival captain: red coat, big, mustache */
export const RIVAL: Style3 = { ...BASE, width: 1.15, clothes: [{ t: "plain", color: "#b8352a" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.1, a1: 0.28, inner: "#F4F0E6" }, { t: "band", s0: 0.36, s1: 0.44, color: "#2a1a12" }],
  hat: { t: "tricorn", color: "#3a2a20", trim: "#d9d0c0" }, mark: { t: "mustache" } };
/** the admiral: navy coat with gold, white wig-ish hair, tricorn with gold trim */
export const ADM: Style3 = { ...BASE, width: 1.22, size: 1.05, clothes: [{ t: "plain", color: "#1f2a52" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.12, a1: 0.32, inner: "#F4F0E6" }, { t: "band", s0: 0.9, s1: 0.98, color: "#E8B63A" }, { t: "buttons", ang: 0.32, s0: 0.25, s1: 0.85, n: 5, r: 0.04, color: "#E8B63A" }],
  hat: { t: "tricorn", color: "#1a1a22", trim: "#E8B63A" }, mark: { t: "mustache" } };
export const S1: Style3 = { ...BASE, clothes: [{ t: "stripes", a: "#2F62C9", b: "#F7F0E8" }], hat: { t: "cap", color: "#3a3a48" } };
export const S2: Style3 = { ...BASE, width: 1.08, clothes: [{ t: "plain", color: "#8a5a3a" }, { t: "panel", s0: 0.0, s1: 0.9, a: 0.55, color: "#6a4a30" }], hat: { t: "straw", color: "#e2c27a", band: "#8a3a2a" } };
export const S3: Style3 = { ...BASE, width: 0.95, clothes: [{ t: "stripes", a: "#c9302c", b: "#F3E6CF" }], hat: null, hair: { color: "#1e1a2a", theta: 0.55, spikes: 3, amp: 0.03 } };
export const S4: Style3 = { ...BASE, clothes: [{ t: "plain", color: "#4f7a4a" }], hat: { t: "cap", color: "#6b5a48", peak: "#5a4a3a" } };

export const F_LAUGH: Face = { eyes: "arc", mouth: "laugh", mouthOpen: 1, brows: { ang: 0.2, height: 0.06 }, eyesY: 0.01 };
export const F_GRIN: Face = { eyes: "arc", mouth: "smile", brows: { ang: 0.12, height: 0.04 }, eyesY: 0.02 };
export const F_SMUG: Face = { eyes: "moon", lid: 0.45, mouth: "smirk", mouthTilt: 0.18, brows: { ang: 0.14, height: 0.05 }, eyesY: 0.02 };
export const F_PROUD: Face = { eyes: "O", mouth: "smile", brows: { ang: 0.1, height: 0.03 }, eyesY: 0.02 };
export const F_SHOCK: Face = { eyes: "O", mouth: "o", mouthOpen: 0.8, brows: { ang: 0.25, height: 0.1 }, eyesY: 0.0 };
export const F_SCARED: Face = { eyes: "O", mouth: "wavy", brows: { ang: 0.32, height: 0.08 }, eyesY: 0.03 };
export const F_ANGRY: Face = { eyes: "moon", lid: 0.62, mouth: "teeth", mouthOpen: 0.7, brows: { ang: -0.38, height: -0.04 }, eyesY: 0.04 };
export const F_SAD: Face = { eyes: "line", mouth: "wavy", mouthTilt: -0.1, brows: { ang: 0.3, height: 0.06 }, eyesY: 0.03 };
export const F_FOCUS: Face = { eyes: "moon", lid: 0.3, mouth: "line", mouthTilt: 0.05, brows: { ang: -0.12, height: 0.0 }, eyesY: 0.03 };
export const F_SHEEP: Face = { eyes: "line", mouth: "wavy", mouthTilt: 0.1, brows: { ang: 0.3, height: 0.06 }, eyesY: 0.03 };
