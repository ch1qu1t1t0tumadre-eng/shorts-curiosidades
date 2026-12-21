// Atasco (3D near-real, Ricks-Clips line) · THE SHORT: "Why Traffic Jams Appear Out Of Nowhere", ~69 s, ends mid-sentence into the hook (loop).
import React, { useEffect, useLayoutEffect, useMemo, useState } from "react";
import { AbsoluteFill, Audio, continueRender, delayRender, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt } from "./acting";
import { cam, WIDTH, HEIGHT, WORDS, lin } from "./layout";

const Inner: React.FC = () => {
  const F = useCurrentFrame();
  const { camera, scene, gl, invalidate, advance } = useThree(), c = camera as THREE.PerspectiveCamera;
  const S = useMemo(() => mountWorld(scene, gl), [scene, gl]);
  const [handle] = useState(() => delayRender("sky and textures"));
  useEffect(() => { (async () => { try { await S.load(scene, gl); } catch (e) { console.error(e); } advance(performance.now()); requestAnimationFrame(() => { advance(performance.now()); continueRender(handle); }); })(); }, [S, handle, advance, scene, gl]);
  const s = cam(F), fwd = new THREE.Vector3(...s.target).sub(new THREE.Vector3(...s.pos)).normalize();
  c.position.set(...s.pos); c.up.copy(new THREE.Vector3(0, 1, 0).applyAxisAngle(fwd, THREE.MathUtils.degToRad(s.roll))); c.lookAt(...s.target);
  c.fov = s.fov; c.near = 0.05; c.far = 2500; c.updateProjectionMatrix(); c.updateMatrixWorld();
  S.fit(c);
  const sc = sceneAt(F);
  S.update(F, c);
  S.chars.updateMatrixWorld(true);
  const camD = S.chars.worldToLocal(c.position.clone()), k = S.character.key;
  const env: Env = { cam: [camD.x, camD.y, camD.z], light: [k.x, k.y, k.z], shadow: S.character.shadow, shadowStrength: S.character.strength, shadowLength: S.character.length };
  useLayoutEffect(() => {
    const made: THREE.Object3D[] = [];
    sc.actors.forEach((a) => { const g = buildCharacter(a.pose, a.style, { ...env, cam: [env.cam[0], env.cam[1] - (a.dy ?? 0), env.cam[2]] }); const piv = new THREE.Group(); piv.position.y = a.dy ?? 0; piv.add(g); S.chars.add(piv); made.push(piv); });
    S.siteLight(S.chars); invalidate();
    return () => made.forEach((m) => { S.chars.remove(m); disposeCharacter(m); });
  });
  return null;
};

const FONT = "'Arial Black', 'Montserrat', Arial, sans-serif";
const pop = (t: number) => (t < 4 ? 0.55 + 0.5 * (t / 4) + 0.08 * Math.sin(t) : 1 + 0.02 * Math.sin(t * 0.6));
const ramp = (f: number, a: number, b: number) => { const t = Math.min(1, Math.max(0, (f - a) / (b - a))); return t * t * (3 - 2 * t); };
type Bub = { f0: number; f1: number; text: string; x: number; y: number; tail: "left" | "right"; color: string };
const Bubble: React.FC<{ F: number; f0: number; f1: number; text: string; x: number; y: number; side?: "left" | "right" }> = ({ F, f0, f1, text, x, y, side = "right" }) => {
  if (F < f0 || F >= f1) return null; const out = F > f1 - 3 ? (f1 - F) / 3 : 1, sk = side === "right" ? -25 : 25;
  return <div style={{ position: "absolute", left: x, top: y, transform: `scale(${pop(F - f0) * out})`, transformOrigin: side === "right" ? "80% 110%" : "20% 110%" }}>
    <div style={{ background: "#fff", border: "10px solid #120a08", borderRadius: 70, padding: "34px 50px", fontFamily: FONT, fontWeight: 900, fontSize: 70, lineHeight: 1.05, color: "#120a08", textAlign: "center", whiteSpace: "pre", boxShadow: "10px 12px 0 rgba(18,10,8,0.35)" }}>{text}</div>
    <div style={{ position: "absolute", bottom: -58, [side]: 120, width: 0, height: 0, borderLeft: "34px solid transparent", borderRight: "34px solid transparent", borderTop: "66px solid #120a08", transform: `skewX(${sk}deg)` }} />
    <div style={{ position: "absolute", bottom: -38, [side]: 130, width: 0, height: 0, borderLeft: "22px solid transparent", borderRight: "22px solid transparent", borderTop: "46px solid #fff", transform: `skewX(${sk}deg)` }} /></div>;
};
const Tag: React.FC<{ F: number; f0: number; f1: number; text: string; x: number; y: number; bg: string; fg: string; rot?: number; size?: number }> = ({ F, f0, f1, text, x, y, bg, fg, rot = -5, size = 92 }) =>
  F >= f0 && F < f1 ? <div style={{ position: "absolute", left: x, top: y, transform: `scale(${pop(F - f0)}) rotate(${rot}deg)`, background: bg, border: "10px solid #120a08", borderRadius: 22, padding: "14px 38px", fontFamily: FONT, fontWeight: 900, fontSize: size, color: fg, boxShadow: "10px 12px 0 rgba(18,10,8,0.35)", whiteSpace: "pre", textAlign: "center", lineHeight: 1.0 }}>{text}</div> : null;
const Arrow: React.FC<{ x1: number; y1: number; x2: number; y2: number; col: string; k: number }> = ({ x1, y1, x2, y2, col, k }) => {
  const x = x1 + (x2 - x1) * k, y = y1 + (y2 - y1) * k, a = Math.atan2(y2 - y1, x2 - x1), h = 46;
  return <g><line x1={x1} y1={y1} x2={x} y2={y} stroke="#120a08" strokeWidth={34} strokeLinecap="round" /><line x1={x1} y1={y1} x2={x} y2={y} stroke={col} strokeWidth={20} strokeLinecap="round" />
    <polygon points={`${x + Math.cos(a) * h},${y + Math.sin(a) * h} ${x + Math.cos(a + 2.4) * h},${y + Math.sin(a + 2.4) * h} ${x + Math.cos(a - 2.4) * h},${y + Math.sin(a - 2.4) * h}`} fill={col} stroke="#120a08" strokeWidth={8} /></g>;
};
const Overlays: React.FC = () => {
  const F = useCurrentFrame(), els: React.ReactNode[] = [];
  els.push(<Tag key="hour" F={F} f0={84} f1={138} text="1 HOUR LATER" x={190} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-3} />);
  els.push(<Tag key="once" F={F} f0={426} f1={454} text="JUST ONCE" x={250} y={300} bg="#ffffff" fg="#c43a2a" rot={3} />);
  els.push(<Tag key="miles" F={F} f0={590} f1={674} text="10 MILES BACK" x={160} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-3} />);
  if (F >= 733 && F < 806) { els.push(<div key="live" style={{ position: "absolute", inset: 40, border: "6px solid rgba(255,255,255,0.85)", borderRadius: 24 }} />);
    els.push(<div key="rec" style={{ position: "absolute", left: 80, top: 80, display: "flex", alignItems: "center", gap: 18, fontFamily: FONT, fontSize: 58, color: "#fff", textShadow: "0 3px 8px rgba(0,0,0,0.6)" }}><div style={{ width: 40, height: 40, borderRadius: 20, background: F % 30 < 18 ? "#ff2a2a" : "transparent" }} />LIVE · NEWS 7</div>); }
  els.push(<Tag key="nocrash" F={F} f0={782} f1={806} text="NO CRASH?!" x={250} y={1500} bg="#ffffff" fg="#c43a2a" rot={-4} />);
  els.push(<Tag key="sold" F={F} f0={964} f1={998} text="SOLD OUT ×2" x={230} y={300} bg="#fff4d6" fg="#c43a2a" rot={3} />);
  els.push(<Tag key="ph" F={F} f0={1197} f1={1245} text={"PHANTOM\nTRAFFIC JAM"} x={200} y={260} bg="#1e1e2a" fg="#ffffff" rot={-3} size={100} />);
  els.push(<Tag key="late" F={F} f0={1321} f1={1338} text="+1 SECOND" x={300} y={300} bg="#fff4d6" fg="#1e1e2a" rot={3} />);
  if (F >= 1430 && F < 1510) { const k = lin(F, 1432, 1490); els.push(<svg key="wave" width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}><Arrow x1={900} y1={1080} x2={180} y2={1080} col="#ff4a3a" k={k} /></svg>);
    els.push(<Tag key="bw" F={F} f0={1440} f1={1510} text="BRAKE WAVE" x={300} y={1150} bg="#ff4a3a" fg="#ffffff" rot={-2} size={80} />); }
  return <AbsoluteFill style={{ pointerEvents: "none" }}>{els}</AbsoluteFill>;
};

const Captions: React.FC = () => {
  const F = useCurrentFrame(); let w = null as null | { t: string };
  for (let i = 0; i < WORDS.length; i++) { const a = WORDS[i], next = WORDS[i + 1]; if (F >= a.f0 - 1 && F < (next ? Math.min(next.f0 - 1, a.f1 + 10) : a.f1 + 6)) { w = a; break; } }
  if (!w) return null;
  return (<AbsoluteFill style={{ alignItems: "center", pointerEvents: "none" }}>
    <div style={{ position: "absolute", top: 1300, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: 86, color: "#ffffff", WebkitTextStroke: "12px #120a08", paintOrder: "stroke", letterSpacing: 1 }}>{w.t.replace(/[.,?:"]/g, "")}</div>
  </AbsoluteFill>);
};

const Blurred: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const F = useCurrentFrame(), b = cam(F).blur;
  return <AbsoluteFill style={{ filter: b > 0.02 ? `url(#whip)` : undefined }}>
    <svg width={0} height={0} style={{ position: "absolute" }}><filter id="whip" x="-10%" y="0%" width="120%" height="100%"><feGaussianBlur stdDeviation={`${Math.round(90 * b)} ${Math.round(10 * b)}`} /></filter></svg>
    {children}</AbsoluteFill>;
};

export const Atasco: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#9cc4ea" }}>
    <Blurred>
      <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 2500 }}>
        <Inner />
      </ThreeCanvas>
    </Blurred>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 60%, rgba(40,20,30,0.28) 100%)", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("atasco/mix.mp3")} />
  </AbsoluteFill>
);
