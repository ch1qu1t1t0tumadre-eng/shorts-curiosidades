// Puente (test 3, Ricks-Clips style) · THE SHORT: "Why He Hung a Circus Net Under the Golden Gate", 61 s.
import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt, DIPS } from "./acting";
import { cam, WIDTH, HEIGHT, WORDS } from "./layout";

const Inner: React.FC = () => {
  const F = useCurrentFrame();
  const { camera, scene, gl, invalidate } = useThree(), c = camera as THREE.PerspectiveCamera;
  const S = useMemo(() => mountWorld(scene, gl), [scene, gl]);
  const s = cam(F), fwd = new THREE.Vector3(...s.target).sub(new THREE.Vector3(...s.pos)).normalize();
  c.position.set(...s.pos); c.up.copy(new THREE.Vector3(0, 1, 0).applyAxisAngle(fwd, THREE.MathUtils.degToRad(s.roll))); c.lookAt(...s.target);
  c.fov = s.fov; c.near = 0.05; c.far = 1500; c.updateProjectionMatrix(); c.updateMatrixWorld();
  S.fit(c);
  const sc = sceneAt(F);
  S.update(F, DIPS, sc.props);
  const camD = S.chars.worldToLocal(c.position.clone()), k = S.character.key;
  const env: Env = { cam: [camD.x, camD.y, camD.z], light: [k.x, k.y, k.z], shadow: S.character.shadow, shadowStrength: S.character.strength, shadowLength: S.character.length };
  useLayoutEffect(() => {
    const gs = sc.actors.map((a) => buildCharacter(a.pose, a.style, env));
    gs.forEach((g) => S.chars.add(g)); S.siteLight(S.chars, F); invalidate();
    return () => gs.forEach((g) => { S.chars.remove(g); disposeCharacter(g); });
  });
  return null;
};

const FONT = "'Arial Black', 'Montserrat', Arial, sans-serif";
const pop = (t: number) => (t < 4 ? 0.55 + 0.5 * (t / 4) + 0.08 * Math.sin(t) : 1 + 0.02 * Math.sin(t * 0.6));
type Bub = { f0: number; f1: number; text: string; x: number; y: number; tail: "left" | "right"; color: string };
const BUBBLES: Bub[] = [
  { f0: 163, f1: 234, text: "A BRIDGE...\nOR A TRAMPOLINE?", x: 120, y: 250, tail: "left", color: "#ffffff" },
  { f0: 775, f1: 818, text: "NETS ARE\nFOR FISH.", x: 120, y: 280, tail: "right", color: "#ffffff" },
  { f0: 1112, f1: 1151, text: "NEXT ONE IN\nTHAT NET IS FIRED!", x: 80, y: 260, tail: "right", color: "#ffe3dc" },
];
const BURSTS = [{ f0: 1074, f1: 1094, text: "BOING!", x: 420, y: 520, color: "#ffd23a" }, { f0: 1550, f1: 1578, text: "BOING!", x: 230, y: 470, color: "#ffd23a" }];
const ramp = (f: number, a: number, b: number) => { const t = Math.min(1, Math.max(0, (f - a) / (b - a))); return t * t * (3 - 2 * t); };

const Overlays: React.FC = () => {
  const F = useCurrentFrame(), els: React.ReactNode[] = [];
  BUBBLES.filter((b) => F >= b.f0 && F < b.f1).forEach((b, i) => {
    const out = F > b.f1 - 3 ? (b.f1 - F) / 3 : 1, side = b.tail === "right" ? "right" : "left";
    els.push(<div key={"b" + i} style={{ position: "absolute", left: b.x, top: b.y, transform: `scale(${pop(F - b.f0) * out})`, transformOrigin: side === "right" ? "85% 110%" : "15% 110%" }}>
      <div style={{ background: b.color, border: "10px solid #120a08", borderRadius: 70, padding: "34px 50px", fontFamily: FONT, fontWeight: 900, fontSize: 70, lineHeight: 1.05, color: "#120a08", textAlign: "center", whiteSpace: "pre", boxShadow: "10px 12px 0 rgba(18,10,8,0.35)" }}>{b.text}</div>
      <div style={{ position: "absolute", bottom: -58, [side]: 90, width: 0, height: 0, borderLeft: "34px solid transparent", borderRight: "34px solid transparent", borderTop: "66px solid #120a08", transform: `skewX(${side === "right" ? -25 : 25}deg)` }} />
      <div style={{ position: "absolute", bottom: -38, [side]: 100, width: 0, height: 0, borderLeft: "22px solid transparent", borderRight: "22px solid transparent", borderTop: "46px solid " + b.color, transform: `skewX(${side === "right" ? -25 : 25}deg)` }} />
    </div>); });
  BURSTS.filter((b) => F >= b.f0 && F < b.f1).forEach((b, i) => els.push(<div key={"x" + i} style={{ position: "absolute", left: b.x, top: b.y, transform: `scale(${pop(F - b.f0) * 1.1}) rotate(-8deg)`, fontFamily: FONT, fontWeight: 900, fontSize: 170, color: b.color, WebkitTextStroke: "18px #120a08", paintOrder: "stroke" }}>{b.text}</div>));
  // money callouts
  if (F >= 391 && F < 438) els.push(<div key="m35" style={{ position: "absolute", top: 330, width: "100%", textAlign: "center", transform: `scale(${pop(F - 391)})`, fontFamily: FONT, fontWeight: 900 }}>
    <div style={{ fontSize: 60, color: "#fff", WebkitTextStroke: "10px #120a08", paintOrder: "stroke" }}>COST</div>
    <div style={{ fontSize: 150, color: "#ffd23a", WebkitTextStroke: "18px #120a08", paintOrder: "stroke" }}>$35,000,000</div></div>);
  if (F >= 541 && F < 608) els.push(<div key="tag" style={{ position: "absolute", left: 140, top: 360, transform: `scale(${pop(F - 541)}) rotate(-6deg)`, background: "#fff4d6", border: "10px solid #120a08", borderRadius: 24, padding: "20px 44px", fontFamily: FONT, fontWeight: 900, fontSize: 120, color: "#1f7a3a", boxShadow: "10px 12px 0 rgba(18,10,8,0.35)" }}>$130,000</div>);
  if (F >= 637 && F < 700) els.push(<div key="sal" style={{ position: "absolute", left: 560, top: 330, transform: `scale(${pop(F - 637)}) rotate(4deg)`, background: "#c43a2a", border: "10px solid #120a08", borderRadius: 18, padding: "14px 36px", fontFamily: FONT, fontWeight: 900, fontSize: 96, color: "#fff" }}>BIG SAL</div>);
  // the wind
  if (F >= 1340 && F < 1411) for (let i = 0; i < 9; i++) { const t = ((F - 1340) * 28 + i * 260) % 1500 - 300, y = 260 + ((i * 173) % 900);
    els.push(<div key={"w" + i} style={{ position: "absolute", left: t, top: y, width: 260, height: 10, borderRadius: 10, background: "rgba(255,255,255,0.75)", border: "4px solid rgba(18,10,8,0.5)" }} />); }
  // 200 ft measurement
  if (F >= 1484 && F < 1530) { const k = ramp(F, 1484, 1500);
    els.push(<div key="ft" style={{ position: "absolute", left: 600, top: 230, height: 1100 * k, width: 14, background: "repeating-linear-gradient(#fff 0 40px, transparent 40px 64px)", borderLeft: "4px solid #120a08", borderRight: "4px solid #120a08" }} />);
    els.push(<div key="ftl" style={{ position: "absolute", left: 240, top: 760, transform: `scale(${k})`, fontFamily: FONT, fontWeight: 900, fontSize: 130, color: "#fff", WebkitTextStroke: "16px #120a08", paintOrder: "stroke" }}>200 FT</div>); }
  // the counter: 19 men saved
  if (F >= 1584 && F < 1635) { const n = Math.max(1, Math.round(19 * ramp(F, 1588, 1626)));
    els.push(<div key="c19" style={{ position: "absolute", top: 300, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 900 }}>
      <div style={{ fontSize: 220, color: "#ffd23a", WebkitTextStroke: "20px #120a08", paintOrder: "stroke", transform: `scale(${1 + 0.06 * Math.sin(F * 0.8)})` }}>{n}</div>
      <div style={{ fontSize: 70, color: "#fff", WebkitTextStroke: "10px #120a08", paintOrder: "stroke" }}>MEN SAVED</div></div>); }
  return <AbsoluteFill style={{ pointerEvents: "none" }}>{els}</AbsoluteFill>;
};

/** one word at a time, white with a black outline, at 70 % of the height */
const Captions: React.FC = () => {
  const F = useCurrentFrame(); let w = null as null | { t: string };
  for (let i = 0; i < WORDS.length; i++) { const a = WORDS[i], next = WORDS[i + 1]; if (F >= a.f0 - 1 && F < (next ? Math.min(next.f0 - 1, a.f1 + 10) : a.f1 + 6)) { w = a; break; } }
  if (!w) return null;
  return (<AbsoluteFill style={{ alignItems: "center", pointerEvents: "none" }}>
    <div style={{ position: "absolute", top: 1344 - 70, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: 108, color: "#ffffff", WebkitTextStroke: "14px #120a08", paintOrder: "stroke", letterSpacing: 1 }}>{w.t.replace(/[.,?:"]/g, "")}</div>
  </AbsoluteFill>);
};

export const Puente: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#f3cfae" }}>
    <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 1500 }}>
      <Inner />
    </ThreeCanvas>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 62%, rgba(40,20,40,0.25) 100%)", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("puente/voz.mp3")} />
  </AbsoluteFill>
);
