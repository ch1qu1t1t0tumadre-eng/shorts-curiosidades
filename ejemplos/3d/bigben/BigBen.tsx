// BigBen (3D, Golden-Gate line) · THE SHORT: "Why Big Ben Runs On Pennies", ~61 s.
import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt } from "./acting";
import { cam, WIDTH, HEIGHT, WORDS, evening, lin } from "./layout";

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
    S.siteLight(S.chars, c.position.x > 400); invalidate();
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
  const ev = evening(F); if (ev > 0) els.push(<div key="ev" style={{ position: "absolute", inset: 0, background: `linear-gradient(180deg, rgba(255,140,80,${0.3 * ev}), rgba(90,60,140,${0.18 * ev}))` }} />);
  els.push(<Tag key="pc" F={F} f0={104} f1={143} text="POCKET CHANGE?" x={150} y={300} bg="#fff4d6" fg="#b8602a" rot={-4} />);
  els.push(<Tag key="lon" F={F} f0={143} f1={171} text="LONDON" x={330} y={300} bg="#fff4d6" fg="#1e1e2a" rot={3} size={120} />);
  els.push(<Tag key="len" F={F} f0={245} f1={286} text="4.4 METERS" x={250} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-3} />);
  // tick… tock (one beat every 2 s)
  if (F >= 300 && F < 352) { const b = Math.floor((F - 300) / 60) % 2, k = ((F - 300) % 60) / 60; els.push(<Tag key={"tk" + b} F={F} f0={F - Math.floor(k * 60)} f1={F + 60} text={b ? "TOCK" : "TICK"} x={b ? 580 : 160} y={1250} bg="#ffffff" fg="#1e1e2a" rot={b ? 6 : -6} size={110} />); }
  els.push(<Tag key="2s" F={F} f0={321} f1={352} text="EVERY 2 SECONDS" x={110} y={300} bg="#dff2ff" fg="#1f5fa0" rot={2} />);
  els.push(<Tag key="drift" F={F} f0={392} f1={422} text="IT DRIFTS" x={300} y={300} bg="#ffe3dc" fg="#c43a2a" rot={-4} />);
  els.push(<Tag key="heat" F={F} f0={422} f1={532} text="HEAT" x={120} y={260} bg="#ffe8d0" fg="#c4561a" rot={-6} size={84} />);
  els.push(<Tag key="cold" F={F} f0={443} f1={532} text="COLD" x={620} y={380} bg="#dff2ff" fg="#1f5fa0" rot={5} size={84} />);
  els.push(<Tag key="wind" F={F} f0={466} f1={532} text="WIND" x={340} y={1220} bg="#f2f2f2" fg="#3a3a4a" rot={-3} size={84} />);
  els.push(<Tag key="screw" F={F} f0={612} f1={648} text="NO SCREWDRIVER" x={130} y={300} bg="#ffe3dc" fg="#c43a2a" rot={-3} />);
  els.push(<Tag key="penny" F={F} f0={677} f1={699} text="A PENNY." x={290} y={1250} bg="#fff4d6" fg="#b8602a" rot={3} size={110} />);
  els.push(<Bubble key="b1" F={F} f0={700} f1={774} text={"SIR! THE EMPIRE'S\nCLOCK IS SLOW!"} x={120} y={260} side="right" />);
  els.push(<Bubble key="b2" F={F} f0={775} f1={817} text={"FETCH THE\nENGINEERS!"} x={200} y={260} side="left" />);
  els.push(<Bubble key="b3" F={F} f0={818} f1={877} text={"NO, SIR.\nFETCH A COIN."} x={200} y={260} side="right" />);
  els.push(<Tag key="tray" F={F} f0={930} f1={1013} text="OLD PENNIES" x={230} y={300} bg="#fff4d6" fg="#b8602a" rot={-3} />);
  // the balance point goes up (diagram over the pendulum)
  if (F >= 1013 && F < 1109) { const k = lin(F, 1040, 1075); els.push(<svg key="cg" width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}>
    <circle cx={540} cy={1180 - 160 * k} r={34} fill="#ffd23a" stroke="#120a08" strokeWidth={8} /><line x1={540} y1={1220} x2={540} y2={1220 - 220 * k} stroke="#e8762a" strokeWidth={18} strokeLinecap="round" />
    <polygon points={`540,${1150 - 220 * k} 505,${1210 - 220 * k} 575,${1210 - 220 * k}`} fill="#e8762a" stroke="#120a08" strokeWidth={6} /></svg>);
    els.push(<Tag key="bp" F={F} f0={1059} f1={1109} text="BALANCE POINT ↑" x={170} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-2} />); }
  els.push(<Tag key="fast" F={F} f0={1141} f1={1169} text="A HAIR FASTER" x={170} y={300} bg="#dff7d8" fg="#2a7a3a" rot={3} />);
  els.push(<Tag key="gain" F={F} f0={1199} f1={1260} text="+0.4 s / DAY" x={230} y={1230} bg="#dff7d8" fg="#2a7a3a" rot={-3} size={110} />);
  els.push(<Tag key="minus" F={F} f0={1288} f1={1342} text="− 1 PENNY" x={290} y={300} bg="#ffe3dc" fg="#c43a2a" rot={3} size={100} />);
  els.push(<Tag key="1949" F={F} f0={1410} f1={1447} text="1949" x={380} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-4} size={130} />);
  els.push(<Tag key="birds" F={F} f0={1468} f1={1524} text="STARLINGS" x={250} y={1250} bg="#2a2628" fg="#f4f0e6" rot={3} />);
  els.push(<Tag key="slow" F={F} f0={1574} f1={1618} text="−4½ MINUTES" x={180} y={1250} bg="#ffe3dc" fg="#c43a2a" rot={-3} />);
  els.push(<Tag key="mod" F={F} f0={1655} f1={1693} text="MODERNIZED" x={230} y={300} bg="#dff2ff" fg="#1f5fa0" rot={-3} />);
  els.push(<Tag key="2009" F={F} f0={1696} f1={1788} text="2009" x={390} y={300} bg="#fff4d6" fg="#1e1e2a" rot={3} size={120} />);
  els.push(<Tag key="five" F={F} f0={1788} f1={1845} text="£5 COIN" x={300} y={300} bg="#fff4d6" fg="#b8602a" rot={-5} size={130} />);
  return <AbsoluteFill style={{ pointerEvents: "none" }}>{els}</AbsoluteFill>;
};

const Captions: React.FC = () => {
  const F = useCurrentFrame(); let w = null as null | { t: string };
  for (let i = 0; i < WORDS.length; i++) { const a = WORDS[i], next = WORDS[i + 1]; if (F >= a.f0 - 1 && F < (next ? Math.min(next.f0 - 1, a.f1 + 10) : a.f1 + 6)) { w = a; break; } }
  if (!w) return null;
  return (<AbsoluteFill style={{ alignItems: "center", pointerEvents: "none" }}>
    <div style={{ position: "absolute", top: 1560, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: 108, color: "#ffffff", WebkitTextStroke: "14px #120a08", paintOrder: "stroke", letterSpacing: 1 }}>{w.t.replace(/[.,?:"]/g, "")}</div>
  </AbsoluteFill>);
};

const Blurred: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const F = useCurrentFrame(), b = cam(F).blur;
  return <AbsoluteFill style={{ filter: b > 0.02 ? `url(#whip)` : undefined }}>
    <svg width={0} height={0} style={{ position: "absolute" }}><filter id="whip" x="-10%" y="0%" width="120%" height="100%"><feGaussianBlur stdDeviation={`${Math.round(60 * b)} ${Math.round(6 * b)}`} /></filter></svg>
    {children}</AbsoluteFill>;
};

export const BigBen: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#9cc4ea" }}>
    <Blurred>
      <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 2500 }}>
        <Inner />
      </ThreeCanvas>
    </Blurred>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 60%, rgba(40,20,30,0.28) 100%)", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("bigben/mix.mp3")} />
  </AbsoluteFill>
);
