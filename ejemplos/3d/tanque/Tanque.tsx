// Tanque (3D, Ricks-Clips line) · THE SHORT: "Why Water Towers Are So Tall", ~69 s, ends mid-sentence into the hook (loop).
import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt } from "./acting";
import { cam, WIDTH, HEIGHT, WORDS, night, summer, fire, lin } from "./layout";

const Inner: React.FC = () => {
  const F = useCurrentFrame();
  const { camera, scene, gl, invalidate } = useThree(), c = camera as THREE.PerspectiveCamera;
  const S = useMemo(() => mountWorld(scene, gl), [scene, gl]);
  const s = cam(F), fwd = new THREE.Vector3(...s.target).sub(new THREE.Vector3(...s.pos)).normalize();
  c.position.set(...s.pos); c.up.copy(new THREE.Vector3(0, 1, 0).applyAxisAngle(fwd, THREE.MathUtils.degToRad(s.roll))); c.lookAt(...s.target);
  c.fov = s.fov; c.near = 0.05; c.far = 2500; c.updateProjectionMatrix(); c.updateMatrixWorld();
  S.fit(c);
  const sc = sceneAt(F);
  S.update(F, c, sc.props);
  S.chars.updateMatrixWorld(true);
  const camD = S.chars.worldToLocal(c.position.clone()), k = S.character.key;
  const env: Env = { cam: [camD.x, camD.y, camD.z], light: [k.x, k.y, k.z], shadow: S.character.shadow, shadowStrength: S.character.strength, shadowLength: S.character.length };
  useLayoutEffect(() => {
    const made: THREE.Object3D[] = [];
    sc.actors.forEach((a) => { const g = buildCharacter(a.pose, a.style, { ...env, cam: [env.cam[0], env.cam[1] - (a.dy ?? 0), env.cam[2]] }); const piv = new THREE.Group(); piv.position.y = a.dy ?? 0; piv.add(g); S.chars.add(piv); made.push(piv); });
    S.siteLight(S.chars, false); invalidate();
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
  F >= f0 && F < f1 ? <div style={{ position: "absolute", left: x, top: y, transform: `scale(${pop(F - f0)}) rotate(${rot}deg)`, background: bg, border: "10px solid #120a08", borderRadius: 22, padding: "14px 38px", fontFamily: FONT, fontWeight: 900, fontSize: size, color: fg, boxShadow: "10px 12px 0 rgba(18,10,8,0.35)", whiteSpace: "nowrap" }}>{text}</div> : null;
const Arrow: React.FC<{ x1: number; y1: number; x2: number; y2: number; col: string; k: number }> = ({ x1, y1, x2, y2, col, k }) => {
  const x = x1 + (x2 - x1) * k, y = y1 + (y2 - y1) * k, a = Math.atan2(y2 - y1, x2 - x1), h = 46;
  return <g><line x1={x1} y1={y1} x2={x} y2={y} stroke="#120a08" strokeWidth={34} strokeLinecap="round" /><line x1={x1} y1={y1} x2={x} y2={y} stroke={col} strokeWidth={20} strokeLinecap="round" />
    <polygon points={`${x + Math.cos(a) * h},${y + Math.sin(a) * h} ${x + Math.cos(a + 2.4) * h},${y + Math.sin(a + 2.4) * h} ${x + Math.cos(a - 2.4) * h},${y + Math.sin(a - 2.4) * h}`} fill={col} stroke="#120a08" strokeWidth={8} /></g>;
};
const Overlays: React.FC = () => {
  const F = useCurrentFrame(), els: React.ReactNode[] = [];
  const su = summer(F); if (su > 0) els.push(<div key="hot" style={{ position: "absolute", inset: 0, background: `rgba(255,170,60,${0.16 * su})`, mixBlendMode: "multiply" }} />);
  const nt = night(F); if (nt > 0) els.push(<div key="night" style={{ position: "absolute", inset: 0, background: `rgba(10,18,56,${0.45 * nt})` }} />);
  const fi = fire(F); if (fi > 0) els.push(<div key="glow" style={{ position: "absolute", inset: 0, background: `radial-gradient(ellipse 90% 60% at 50% 40%, rgba(255,120,30,${0.18 * fi * (0.85 + 0.15 * Math.sin(F * 0.9))}) 0%, rgba(0,0,0,0) 70%)` }} />);
  if (F >= 500 && F < 610) for (let i = 0; i < 6; i++) { const ph = ((F - 500) / 18 + i / 6) % 1, x = i % 2 ? 600 + 110 * ph : 420 - 110 * ph;
    els.push(<div key={"st" + i} style={{ position: "absolute", left: x, top: 520 - 240 * ph, width: 80 + 70 * ph, height: 80 + 70 * ph, borderRadius: "50%", background: "rgba(255,255,255,0.9)", opacity: 0.85 * (1 - ph) }} />); }
  els.push(<Tag key="100" F={F} f0={69} f1={105} text="100 FEET UP" x={220} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-3} />);
  els.push(<Tag key="county" F={F} f0={299} f1={336} text="THE WHOLE COUNTY" x={110} y={300} bg="#fff4d6" fg="#c43a2a" rot={3} />);
  els.push(<Tag key="young" F={F} f0={347} f1={391} text="YOUNGEST ENGINEER" x={90} y={300} bg="#dff2ff" fg="#1f5fa0" rot={-3} size={84} />);
  els.push(<Bubble key="b1" F={F} f0={540} f1={610} text={"A BIRDHOUSE\nFOR A WHALE!"} x={170} y={250} side="left" />);
  els.push(<Tag key="first" F={F} f0={784} f1={812} text="FINISHED FIRST" x={160} y={300} bg="#dff7d8" fg="#2a7a3a" rot={-3} />);
  els.push(<Tag key="summer" F={F} f0={1111} f1={1186} text="SUMMER" x={290} y={300} bg="#fff0c8" fg="#d0601a" rot={-4} size={120} />);
  els.push(<Tag key="june" F={F} f0={1246} f1={1307} text="JUNE" x={360} y={1500} bg="#fff4d6" fg="#1e1e2a" rot={3} size={110} />);
  els.push(<Tag key="aug" F={F} f0={1311} f1={1366} text="AUGUST" x={300} y={1500} bg="#fff4d6" fg="#1e1e2a" rot={-3} size={110} />);
  els.push(<Bubble key="b2" F={F} f0={1424} f1={1500} text={"SEE? EVEN YOUR\nWATER'S ANGRY!"} x={130} y={250} side="left" />);
  els.push(<Tag key="drib" F={F} f0={1568} f1={1590} text="drip..." x={380} y={300} bg="#ffffff" fg="#1f5fa0" rot={4} size={90} />);
  for (const [f, x, y, r] of [[1781, 120, 360, -8], [1788, 600, 420, 8]]) els.push(<Tag key={"dg" + f} F={F} f0={f} f1={1806} text={f === 1781 ? "DING!" : "DONG!"} x={x} y={y} bg="#fff4d6" fg="#c43a2a" rot={r} size={100} />);
  els.push(<Tag key="fire" F={F} f0={1824} f1={1854} text="FIRE!" x={360} y={300} bg="#ffe0c0" fg="#d0301a" rot={-4} size={130} />);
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

export const Tanque: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#9cc4ea" }}>
    <Blurred>
      <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 2500 }}>
        <Inner />
      </ThreeCanvas>
    </Blurred>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 60%, rgba(40,20,30,0.28) 100%)", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("tanque/mix.mp3")} />
  </AbsoluteFill>
);
