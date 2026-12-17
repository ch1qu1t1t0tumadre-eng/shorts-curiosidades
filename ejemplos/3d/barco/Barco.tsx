// Barco (3D, Ricks-Clips style) · THE SHORT: "Why Ships Wore Copper Underwater", ~46 s.
import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt, floorY } from "./acting";
import { cam, locAt, WIDTH, HEIGHT, WORDS } from "./layout";

const Inner: React.FC = () => {
  const F = useCurrentFrame();
  const { camera, scene, gl, invalidate } = useThree(), c = camera as THREE.PerspectiveCamera;
  const S = useMemo(() => mountWorld(scene, gl), [scene, gl]);
  const s = cam(F), loc = locAt(F), fwd = new THREE.Vector3(...s.target).sub(new THREE.Vector3(...s.pos)).normalize();
  c.position.set(...s.pos); c.up.copy(new THREE.Vector3(0, 1, 0).applyAxisAngle(fwd, THREE.MathUtils.degToRad(s.roll))); c.lookAt(...s.target);
  c.fov = s.fov; c.near = 0.05; c.far = 2500; c.updateProjectionMatrix(); c.updateMatrixWorld();
  S.fit(c);
  const sc = sceneAt(F);
  S.update(F, c, loc, !!s.under, sc.props);
  S.chars.position.y = floorY(loc); S.chars.updateMatrixWorld(true);
  const camD = S.chars.worldToLocal(c.position.clone()), k = S.character.key;
  const env: Env = { cam: [camD.x, camD.y, camD.z], light: [k.x, k.y, k.z], shadow: S.character.shadow, shadowStrength: S.character.strength, shadowLength: S.character.length };
  useLayoutEffect(() => {
    const gs = sc.actors.map((a) => buildCharacter(a.pose, a.style, env));
    gs.forEach((g) => S.chars.add(g)); S.siteLight(S.chars, loc); invalidate();
    return () => gs.forEach((g) => { S.chars.remove(g); disposeCharacter(g); });
  });
  return null;
};

const FONT = "'Arial Black', 'Montserrat', Arial, sans-serif";
const pop = (t: number) => (t < 4 ? 0.55 + 0.5 * (t / 4) + 0.08 * Math.sin(t) : 1 + 0.02 * Math.sin(t * 0.6));
const ramp = (f: number, a: number, b: number) => { const t = Math.min(1, Math.max(0, (f - a) / (b - a))); return t * t * (3 - 2 * t); };
type Bub = { f0: number; f1: number; text: string; x: number; y: number; tail: "left" | "right"; color: string };
const BUBBLES: Bub[] = [
  { f0: 160, f1: 196, text: "HE'S DRESSING\nTHE UNDERWEAR!", x: 110, y: 240, tail: "left", color: "#ffffff" },
  { f0: 298, f1: 350, text: "COPPER IS\nFOR POTS!", x: 140, y: 250, tail: "left", color: "#ffe3dc" },
  { f0: 785, f1: 815, text: "THEY'RE EATING\nTHE SHIP!", x: 110, y: 260, tail: "right", color: "#ffffff" },
];
const STAMPS = [{ f0: 408, text: "SMOOTH", y: 300, c: "#ffd23a" }, { f0: 428, text: "CHEAP", y: 440, c: "#ffd23a" }, { f0: 441, text: "LIGHTER", y: 580, c: "#ffd23a" }];
const Tag: React.FC<{ F: number; f0: number; f1: number; text: string; x: number; y: number; bg: string; fg: string; rot?: number; size?: number }> = ({ F, f0, f1, text, x, y, bg, fg, rot = -5, size = 96 }) =>
  F >= f0 && F < f1 ? <div style={{ position: "absolute", left: x, top: y, transform: `scale(${pop(F - f0)}) rotate(${rot}deg)`, background: bg, border: "10px solid #120a08", borderRadius: 22, padding: "14px 38px", fontFamily: FONT, fontWeight: 900, fontSize: size, color: fg, boxShadow: "10px 12px 0 rgba(18,10,8,0.35)" }}>{text}</div> : null;
const Big: React.FC<{ F: number; f0: number; f1: number; text: string; y: number; color: string; size?: number; sub?: string }> = ({ F, f0, f1, text, y, color, size = 150, sub }) =>
  F >= f0 && F < f1 ? <div style={{ position: "absolute", top: y, width: "100%", textAlign: "center", transform: `scale(${pop(F - f0)})`, fontFamily: FONT, fontWeight: 900 }}>
    {sub && <div style={{ fontSize: 60, color: "#fff", WebkitTextStroke: "10px #120a08", paintOrder: "stroke" }}>{sub}</div>}
    <div style={{ fontSize: size, color, WebkitTextStroke: "18px #120a08", paintOrder: "stroke" }}>{text}</div></div> : null;

const Overlays: React.FC = () => {
  const F = useCurrentFrame(), els: React.ReactNode[] = [];
  BUBBLES.filter((b) => F >= b.f0 && F < b.f1).forEach((b, i) => {
    const out = F > b.f1 - 3 ? (b.f1 - F) / 3 : 1, side = b.tail === "right" ? "right" : "left";
    els.push(<div key={"b" + i} style={{ position: "absolute", left: b.x, top: b.y, transform: `scale(${pop(F - b.f0) * out})`, transformOrigin: side === "right" ? "85% 110%" : "15% 110%" }}>
      <div style={{ background: b.color, border: "10px solid #120a08", borderRadius: 70, padding: "34px 50px", fontFamily: FONT, fontWeight: 900, fontSize: 70, lineHeight: 1.05, color: "#120a08", textAlign: "center", whiteSpace: "pre", boxShadow: "10px 12px 0 rgba(18,10,8,0.35)" }}>{b.text}</div>
      <div style={{ position: "absolute", bottom: -58, [side]: 90, width: 0, height: 0, borderLeft: "34px solid transparent", borderRight: "34px solid transparent", borderTop: "66px solid #120a08", transform: `skewX(${side === "right" ? -25 : 25}deg)` }} />
      <div style={{ position: "absolute", bottom: -38, [side]: 100, width: 0, height: 0, borderLeft: "22px solid transparent", borderRight: "22px solid transparent", borderTop: "46px solid " + b.color, transform: `skewX(${side === "right" ? -25 : 25}deg)` }} />
    </div>); });
  // the waterline: "the part nobody ever sees"
  if (F >= 120 && F < 156) { const k = ramp(F, 120, 132); els.push(<div key="wl" style={{ position: "absolute", left: 0, top: 1010, width: 1080 * k, height: 12, background: "repeating-linear-gradient(90deg,#fff 0 40px,transparent 40px 64px)" }} />);
    els.push(<div key="wlt" style={{ position: "absolute", left: 100, top: 1050, transform: `scale(${k})`, fontFamily: FONT, fontWeight: 900, fontSize: 80, color: "#8fe0ff", WebkitTextStroke: "12px #120a08", paintOrder: "stroke" }}>UNDERWATER</div>); }
  els.push(<Big key="bill" F={F} f0={218} f1={232} text="£££££" y={300} color="#ffd23a" sub="THE BILL" />);
  STAMPS.forEach((s, i) => { if (F >= s.f0 && F < 482) els.push(<div key={"s" + i} style={{ position: "absolute", right: 70, top: s.y, transform: `scale(${pop(F - s.f0)}) rotate(-6deg)`, fontFamily: FONT, fontWeight: 900, fontSize: 96, color: s.c, WebkitTextStroke: "16px #120a08", paintOrder: "stroke" }}>{s.text}</div>); });
  // the calendar
  const month = F >= 553 && F < 586 ? "MONTH 1" : F >= 586 && F < 672 ? "MONTH 3" : F >= 672 && F < 815 ? "MONTH 6" : null;
  if (month) els.push(<div key="cal" style={{ position: "absolute", left: 60, top: 240, background: "#fff4d6", border: "10px solid #120a08", borderRadius: 18, fontFamily: FONT, fontWeight: 900, textAlign: "center", width: 330, boxShadow: "10px 12px 0 rgba(18,10,8,0.35)" }}>
    <div style={{ background: "#c43a2a", color: "#fff", fontSize: 50, padding: "6px 0" }}>{month.split(" ")[0]}</div><div style={{ fontSize: 150, color: "#120a08" }}>{month.split(" ")[1]}</div></div>);
  els.push(<Tag key="slow" F={F} f0={632} f1={672} text="SLOWER…" x={480} y={1140} bg="#ffe3dc" fg="#c43a2a" />);
  els.push(<Tag key="fast" F={F} f0={934} f1={965} text="FAST" x={120} y={300} bg="#e3ffe6" fg="#1f7a3a" rot={-8} size={120} />);
  els.push(<Tag key="clean" F={F} f0={953} f1={965} text="CLEAN" x={560} y={470} bg="#e3ffe6" fg="#1f7a3a" rot={6} size={110} />);
  els.push(<Tag key="poison" F={F} f0={1025} f1={1067} text="THIN POISON" x={210} y={300} bg="#e3fff0" fg="#1f7a3a" rot={-4} />);
  els.push(<Tag key="nonstick" F={F} f0={1162} f1={1188} text="NON-STICK" x={260} y={320} bg="#fff4d6" fg="#120a08" rot={-4} />);
  els.push(<Big key="cb" F={F} f0={1280} f1={1305} text="COPPER-BOTTOMED" y={330} color="#ffb070" size={104} />);
  // coins raining at the end
  if (F >= 1329) for (let i = 0; i < 14; i++) { const t = (F - 1329) * 22 - i * 60, x = (i * 173) % 1000 + 20;
    if (t > -100) els.push(<div key={"c" + i} style={{ position: "absolute", left: x, top: t, width: 90, height: 90, borderRadius: 45, background: "radial-gradient(circle at 35% 35%, #fff2a0, #e8b63a 55%, #a67a1a)", border: "6px solid #120a08", transform: `rotateY(${(F * 12 + i * 40) % 180}deg)` }} />); }
  return <AbsoluteFill style={{ pointerEvents: "none" }}>{els}</AbsoluteFill>;
};

const Captions: React.FC = () => {
  const F = useCurrentFrame(); let w = null as null | { t: string };
  for (let i = 0; i < WORDS.length; i++) { const a = WORDS[i], next = WORDS[i + 1]; if (F >= a.f0 - 1 && F < (next ? Math.min(next.f0 - 1, a.f1 + 10) : a.f1 + 6)) { w = a; break; } }
  if (!w) return null;
  return (<AbsoluteFill style={{ alignItems: "center", pointerEvents: "none" }}>
    <div style={{ position: "absolute", top: 1344 - 70, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: 108, color: "#ffffff", WebkitTextStroke: "14px #120a08", paintOrder: "stroke", letterSpacing: 1 }}>{w.t.replace(/[.,?:"]/g, "")}</div>
  </AbsoluteFill>);
};

export const Barco: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#9cc4ea" }}>
    <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 2500 }}>
      <Inner />
    </ThreeCanvas>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 62%, rgba(20,20,50,0.25) 100%)", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("barco/mix.mp3")} />
  </AbsoluteFill>
);
