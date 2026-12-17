// Puente · THE CAST (invented designs). 1930s bridge crew: hard hats, flat caps, overalls.
import type { Style3 } from "../../kit/character/build";
import type { Face } from "../../kit/character/skeleton";

const SKIN = "#FFF1E2";
const BASE = { stripeA: "#2F62C9", stripeB: "#F7F0E8", bandana: "#F5B72A", dots: "#FFF6E2", skin: SKIN, skinShade: [0.82, 0.78, 0.95] as [number, number, number] };

/** the man with the net: the chief engineer's young assistant — white shirt, brown vest, flat cap */
export const ENG: Style3 = { ...BASE, clothes: [{ t: "plain", color: "#7A4E2E" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.12, a1: 0.3, inner: "#F2EEE6" }],
  hat: { t: "cap", color: "#6B5A48", peak: "#5A4A3A" }, hair: { color: "#4A2E1A", theta: 0.5, spikes: 5, amp: 0.04 } };
/** BIG SAL: huge, mustache, grey hard hat, grey undershirt and brown overalls */
export const SAL: Style3 = { ...BASE, width: 1.32, size: 1.1, clothes: [{ t: "plain", color: "#9AA0A8" }, { t: "panel", s0: 0.0, s1: 0.92, a: 0.62, color: "#7B4A2A" },
  { t: "buttons", ang: 0.32, s0: 0.86, s1: 0.9, n: 1, r: 0.05, color: "#E8B63A" }, { t: "buttons", ang: -0.32, s0: 0.86, s1: 0.9, n: 1, r: 0.05, color: "#E8B63A" }],
  hat: { t: "hard", color: "#8C9096", ridge: "#7A7E84" }, mark: { t: "mustache" } };
export const C1: Style3 = { ...BASE, clothes: [{ t: "plain", color: "#3F64A8" }, { t: "panel", s0: 0.0, s1: 0.9, a: 0.55, color: "#2E4C86" }], hat: { t: "hard", color: "#E2AE3E", ridge: "#C9952C" } };
export const C2: Style3 = { ...BASE, width: 1.05, clothes: [{ t: "plain", color: "#8A5A3A" }], hat: { t: "hard", color: "#F1EEE6", ridge: "#D9D4CA" } };
export const C3: Style3 = { ...BASE, width: 0.95, clothes: [{ t: "plain", color: "#4F7A4A" }, { t: "panel", s0: 0.0, s1: 0.9, a: 0.5, color: "#3E3E44" }], hat: { t: "cap", color: "#3E3E44" } };
export const BOSS: Style3 = { ...BASE, width: 1.18, clothes: [{ t: "plain", color: "#3A3E52" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.1, a1: 0.28, inner: "#F4F2EC" }],
  hat: { t: "hard", color: "#F7F5EF", ridge: "#C43A2A" }, mark: { t: "mustache" } };
export const WALKER: Style3 = { ...BASE, width: 0.9, clothes: [{ t: "stripes", a: "#C9302C", b: "#F3E6CF" }], hat: null, hair: { color: "#1E1A2A", theta: 0.55, spikes: 3, amp: 0.03 } };

export const F_LAUGH: Face = { eyes: "arc", mouth: "laugh", mouthOpen: 1, brows: { ang: 0.2, height: 0.06 }, eyesY: 0.01 };
export const F_GRIN: Face = { eyes: "arc", mouth: "smile", brows: { ang: 0.12, height: 0.04 }, eyesY: 0.02 };
export const F_SMUG: Face = { eyes: "moon", lid: 0.45, mouth: "smirk", mouthTilt: 0.18, brows: { ang: 0.14, height: 0.05 }, eyesY: 0.02 };
export const F_PROUD: Face = { eyes: "O", mouth: "smile", brows: { ang: 0.1, height: 0.03 }, eyesY: 0.02 };
export const F_SHOCK: Face = { eyes: "O", mouth: "o", mouthOpen: 0.8, brows: { ang: 0.25, height: 0.1 }, eyesY: 0.0 };
export const F_SCARED: Face = { eyes: "O", mouth: "wavy", brows: { ang: 0.32, height: 0.08 }, eyesY: 0.03 };
export const F_ANGRY: Face = { eyes: "moon", lid: 0.62, mouth: "teeth", mouthOpen: 0.7, brows: { ang: -0.38, height: -0.04 }, eyesY: 0.04 };
export const F_GRIM: Face = { eyes: "line", mouth: "line", mouthTilt: -0.12, brows: { ang: -0.25, height: -0.02 }, eyesY: 0.04 };
export const F_TEACH: Face = { eyes: "O", mouth: "smile", brows: { ang: 0.14, height: 0.05 }, eyesY: 0.02 };
export const F_DIZZY: Face = { eyes: "ring", mouth: "wavy", brows: { ang: 0.2, height: 0.06 }, eyesY: 0.02 };
export const F_SHEEP: Face = { eyes: "line", mouth: "wavy", mouthTilt: 0.1, brows: { ang: 0.3, height: 0.06 }, eyesY: 0.03 };
