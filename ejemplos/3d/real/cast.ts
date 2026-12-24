// Acera · THE CAST (invented): the kid mason, his boss (purple), the rival foreman, the mayor, two ladies, crews and townsfolk.
import type { Style3 } from "../../kit/character/build";
import type { Face } from "../../kit/character/skeleton";
const SKIN = "#FFF1E2";
const BASE = { stripeA: "#2F62C9", stripeB: "#F7F0E8", bandana: "#F5B72A", dots: "#FFF6E2", skin: SKIN, skinShade: [0.82, 0.78, 0.95] as [number, number, number] };
const COAT = (c: string, btn = "#E8B63A") => [{ t: "plain" as const, color: c }, { t: "open" as const, s0: 0.0, s1: 1.3, a0: 0.1, a1: 0.28, inner: "#F4F0E6" }, { t: "buttons" as const, ang: 0.3, s0: 0.3, s1: 0.85, n: 4, r: 0.04, color: btn }];
export const KID: Style3 = { ...BASE, size: 0.88, clothes: [{ t: "plain", color: "#d8782a" }, { t: "panel", s0: 0.0, s1: 0.95, a: 0.55, color: "#b8602a" }, { t: "buttons", ang: 0.0, s0: 0.3, s1: 0.85, n: 4, r: 0.035, color: "#f4e8c8" }, { t: "band", s0: 1.12, s1: 1.26, color: "#2f62c9" }],
  hat: { t: "cap", color: "#3d5a8a", peak: "#2a3e62" }, hair: { color: "#7a4a24", theta: 0.55, spikes: 4, amp: 0.05 } };
export const BOSS: Style3 = { ...BASE, width: 1.22, size: 1.04, clothes: COAT("#7a5a3a"), hat: { t: "hard", color: "#3a2e2a", ridge: "#2a201c" }, mark: { t: "mustache" } };
export const BOSS_PURPLE: Style3 = { ...BOSS, skin: "#a886e0", skinShade: [0.78, 0.72, 0.95] };
export const RIVAL: Style3 = { ...BASE, width: 1.16, size: 1.04, clothes: [{ t: "stripes", a: "#c9302c", b: "#F7F0E8" }, { t: "band", s0: 0.0, s1: 0.22, color: "#1e1e2a" }], hat: { t: "straw", color: "#e2c27a", band: "#c9302c" }, mark: { t: "mustache" } };
export const MAYOR: Style3 = { ...BASE, width: 1.24, size: 1.04, clothes: [...COAT("#2a2a30"), { t: "band", s0: 0.5, s1: 0.62, color: "#c9302c" }], hat: { t: "hard", color: "#1e1a1c", ridge: "#100c0e" }, mark: { t: "mustache" } };
export const LADY1: Style3 = { ...BASE, width: 1.1, clothes: [{ t: "plain", color: "#c86a8a" }, { t: "band", s0: 0.0, s1: 0.3, color: "#a84a6a" }, { t: "buttons", ang: 0.0, s0: 0.4, s1: 0.85, n: 3, r: 0.03, color: "#ffffff" }], hat: { t: "straw", color: "#f4e0b0", band: "#c9302c" }, hair: { color: "#8a4a24", theta: 0.7, spikes: 2, amp: 0.03 } };
export const LADY2: Style3 = { ...BASE, width: 1.08, clothes: [{ t: "plain", color: "#6a8ac8" }, { t: "band", s0: 0.0, s1: 0.3, color: "#4a6aa8" }], hat: { t: "straw", color: "#f8f0e0", band: "#6a4aa8" }, hair: { color: "#e8c070", theta: 0.7, spikes: 2, amp: 0.03 } };
export const CREW: Style3[] = [
  { ...BASE, width: 1.08, clothes: [{ t: "plain", color: "#3f5a8a" }, { t: "band", s0: 0.0, s1: 0.2, color: "#5a4636" }], hat: { t: "cap", color: "#2a2a34" }, mark: { t: "mustache" } },
  { ...BASE, width: 1.0, clothes: [{ t: "plain", color: "#6a8a3a" }], hat: { t: "cap", color: "#5a4636" } },
  { ...BASE, width: 1.12, clothes: [{ t: "plain", color: "#8a6a3a" }, { t: "band", s0: 1.1, s1: 1.25, color: "#c9302c" }], hat: { t: "straw", color: "#d8b870", band: "#3a2a20" } },
];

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
export const FIREMAN: Style3[] = [
  { ...BASE, width: 1.12, clothes: [{ t: "plain", color: "#2a3a6a" }, { t: "buttons", ang: 0.0, s0: 0.3, s1: 0.85, n: 4, r: 0.035, color: "#e8c84a" }, { t: "band", s0: 0.0, s1: 0.2, color: "#1e1e2a" }], hat: { t: "hard", color: "#c9302c", ridge: "#8a1e1a" }, mark: { t: "mustache" } },
  { ...BASE, width: 1.06, clothes: [{ t: "plain", color: "#2a3a6a" }, { t: "buttons", ang: 0.0, s0: 0.3, s1: 0.85, n: 4, r: 0.035, color: "#e8c84a" }], hat: { t: "hard", color: "#c9302c", ridge: "#8a1e1a" } },
];
export const CHILD: Style3[] = [
  { ...BASE, size: 0.72, clothes: [{ t: "stripes", a: "#3aa0d8", b: "#F7F0E8" }], hat: null, hair: { color: "#e8c070", theta: 0.6, spikes: 4, amp: 0.05 } },
  { ...BASE, size: 0.7, clothes: [{ t: "plain", color: "#e86a8a" }, { t: "band", s0: 0.0, s1: 0.3, color: "#c84a6a" }], hat: null, hair: { color: "#5a3a1a", theta: 0.75, spikes: 2, amp: 0.03 } },
];
export const HATLESS: Style3 = { ...CREW[2], hat: null, hair: { color: "#5a3a1a", theta: 0.5, spikes: 3, amp: 0.04 } };

export const SHERIFF: Style3 = { ...BASE, width: 1.2, size: 1.04, clothes: [{ t: "plain", color: "#c8a878" }, { t: "buttons", ang: 0.0, s0: 0.3, s1: 0.85, n: 4, r: 0.035, color: "#e8c84a" }, { t: "band", s0: 0.0, s1: 0.2, color: "#4a3a2a" }], hat: { t: "straw", color: "#8a5a30", band: "#3a2a1a" }, mark: { t: "mustache" } };
export const PAINTER: Style3 = { ...BASE, width: 1.08, clothes: [{ t: "plain", color: "#f08a20" }, { t: "band", s0: 0.55, s1: 0.65, color: "#f4f070" }, { t: "band", s0: 0.0, s1: 0.2, color: "#3a4a6a" }], hat: { t: "hard", color: "#f4d020", ridge: "#c8a010" } };
export const EARL: Style3 = { ...BASE, width: 1.14, size: 1.02, clothes: [{ t: "plain", color: "#3a6aa8" }], hat: { t: "cap", color: "#c8302a", peak: "#8a1e1a" } };
/** the guest: white bathrobe, messy hair */
export const GUEST: Style3 = { ...BASE, width: 1.12, clothes: [{ t: "plain", color: "#f4f2ec" }, { t: "open", s0: 0.0, s1: 1.3, a0: 0.06, a1: 0.3, inner: "#ffd9c0" }, { t: "band", s0: 0.42, s1: 0.56, color: "#d8d2c4" }], hat: { t: "cap", color: "#4a78b8", peak: "#4a78b8" }, hair: { color: "#5a361e", theta: 0.55, spikes: 5, amp: 0.06 } };
/** the old lady: grey hair, violet coat, pearl buttons */
export const GRANNY: Style3 = { ...BASE, size: 0.9, width: 1.12, clothes: [{ t: "plain", color: "#7a4a9a" }, { t: "buttons", ang: 0.0, s0: 0.25, s1: 0.9, n: 4, r: 0.04, color: "#fff4e0" }, { t: "band", s0: 0.0, s1: 0.28, color: "#5a3276" }], hat: { t: "straw", color: "#b88ad0", band: "#5a3276" }, hair: { color: "#d8d4dc", theta: 0.62, spikes: 3, amp: 0.05 } };
/** the kid as the hotel's repair boy */
export const FIXER: Style3 = { ...BASE, size: 0.9, clothes: [{ t: "plain", color: "#e8862a" }, { t: "panel", s0: 0.0, s1: 0.95, a: 0.6, color: "#2f5fa8" }, { t: "buttons", ang: 0.0, s0: 0.55, s1: 0.85, n: 2, r: 0.045, color: "#ffd860" }], hat: { t: "cap", color: "#2f5fa8", peak: "#1e3e72" }, hair: { color: "#7a4a24", theta: 0.55, spikes: 4, amp: 0.05 } };
