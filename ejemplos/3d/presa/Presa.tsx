// Presa (3D, Ricks-Clips story style) · THE SHORT: "Why He Built His Dam Curved", ~100 s.
import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt } from "./acting";
import { cam, WIDTH, HEIGHT, WORDS, night, lin } from "./layout";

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
    sc.actors.forEach((a) => { const g = buildCharacter(a.pose, a.style, env); const piv = new THREE.Group(); piv.position.y = a.dy ?? 0; piv.add(g); S.chars.add(piv); made.push(piv); });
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
  F >= f0 && F < f1 ? <div style={{ position: "absolute", left: x, top: y, transform: `scale(${pop(F - f0)}) rotate(${rot}deg)`, background: bg, border: "10px solid #120a08", borderRadius: 22, padding: "14px 38px", fontFamily: FONT, fontWeight: 900, fontSize: size, color: fg, boxShadow: "10px 12px 0 rgba(18,10,8,0.35)", whiteSpace: "nowrap" }}>{text}</div> : null;
const Arrow: React.FC<{ x1: number; y1: number; x2: number; y2: number; col: string; k: number }> = ({ x1, y1, x2, y2, col, k }) => {
  const x = x1 + (x2 - x1) * k, y = y1 + (y2 - y1) * k, a = Math.atan2(y2 - y1, x2 - x1), h = 46;
  return <g><line x1={x1} y1={y1} x2={x} y2={y} stroke="#120a08" strokeWidth={34} strokeLinecap="round" /><line x1={x1} y1={y1} x2={x} y2={y} stroke={col} strokeWidth={20} strokeLinecap="round" />
    <polygon points={`${x + Math.cos(a) * h},${y + Math.sin(a) * h} ${x + Math.cos(a + 2.4) * h},${y + Math.sin(a + 2.4) * h} ${x + Math.cos(a - 2.4) * h},${y + Math.sin(a - 2.4) * h}`} fill={col} stroke="#120a08" strokeWidth={8} /></g>;
};
const Overlays: React.FC = () => {
  const F = useCurrentFrame(), els: React.ReactNode[] = [];
  // night and dawn
  const n = night(F); if (n > 0) els.push(<div key="night" style={{ position: "absolute", inset: 0, background: `rgba(8,16,52,${0.62 * n})` }} />);
  const dawn = lin(F, 2030, 2070) * (1 - lin(F, 2110, 2160)); if (dawn > 0) els.push(<div key="dawn" style={{ position: "absolute", inset: 0, background: `linear-gradient(180deg, rgba(255,150,80,${0.35 * dawn}), rgba(255,120,90,${0.12 * dawn}))` }} />);
  // the binoculars
  if (F >= 676 && F < 708) els.push(<svg key="bino2" width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}><defs><mask id="bm"><rect width="1080" height="1920" fill="white" /><circle cx="330" cy="960" r="330" fill="black" /><circle cx="750" cy="960" r="330" fill="black" /></mask></defs><rect width="1080" height="1920" fill="#06060a" mask="url(#bm)" /></svg>);
  els.push(<Bubble key="b1" F={F} f0={751} f1={822} text={"IS THAT A DAM\nOR A FINGERNAIL?"} x={90} y={300} />);
  els.push(<Bubble key="b2" F={F} f0={1240} f1={1283} text={"YOU BUILT IT\nBACKWARDS!"} x={150} y={280} side="left" />);
  // steam from the purple boss
  if (F >= 1190 && F < 1283) for (let i = 0; i < 6; i++) { const ph = ((F - 1190) / 18 + i / 6) % 1, x = i % 2 ? 640 + 120 * ph : 400 - 120 * ph;
    els.push(<div key={"st" + i} style={{ position: "absolute", left: x, top: 560 - 260 * ph, width: 90 + 80 * ph, height: 90 + 80 * ph, borderRadius: "50%", background: "#fff", opacity: 0.85 * (1 - ph), border: "6px solid rgba(18,10,8,0.6)" }} />); }
  els.push(<Tag key="sc" F={F} f0={959} f1={1014} text="SAME CONCRETE" x={110} y={300} bg="#f2ece0" fg="#120a08" />);
  els.push(<Tag key="st2" F={F} f0={988} f1={1014} text="SAME THICKNESS" x={140} y={460} bg="#f2ece0" fg="#120a08" rot={4} />);
  els.push(<Tag key="wat" F={F} f0={1050} f1={1130} text="↑ WATER ↑" x={250} y={250} bg="#dff2ff" fg="#1f5fa0" rot={0} />);
  els.push(<Tag key="mar" F={F} f0={1286} f1={1387} text="MARCH" x={600} y={230} bg="#fff4d6" fg="#c43a2a" rot={6} />);
  els.push(<Tag key="apr" F={F} f0={1632} f1={1739} text="APRIL" x={330} y={260} bg="#fff4d6" fg="#c43a2a" rot={-4} size={110} />);
  els.push(<Tag key="ten" F={F} f0={1764} f1={1823} text="+10 METERS" x={240} y={300} bg="#dff2ff" fg="#1f5fa0" />);
  // the water shoves the middle of the straight wall
  if (F >= 1854 && F < 1961) { const k = lin(F, 1854, 1872);
    els.push(<svg key="push" width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}>{[0, 1, 2].map((i) => <Arrow key={i} x1={540} y1={560 + i * 240} x2={540} y2={760 + i * 240} col="#3fa0f0" k={k} />)}</svg>); }
  els.push(<Tag key="noth" F={F} f0={1906} f1={1961} text="NOTHING TO LEAN ON" x={90} y={300} bg="#ffe3dc" fg="#c43a2a" />);
  els.push(<Tag key="boom" F={F} f0={2072} f1={2100} text="BOOM" x={330} y={300} bg="#fff4d6" fg="#c43a2a" rot={-8} size={150} />);
  // the arch turns the push into a squeeze, into the rock
  if (F >= 2458 && F < 2623) { const k1 = lin(F, 2458, 2476), k2 = lin(F, 2512, 2534), k3 = lin(F, 2555, 2580);
    els.push(<svg key="sq" width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}>
      {[260, 540, 820].map((x, i) => <Arrow key={"w" + i} x1={x} y1={420} x2={x} y2={760 + (i === 1 ? 0 : 60)} col="#3fa0f0" k={k1} />)}
      {k2 > 0 && <path d="M 540 880 Q 300 900 120 1060" fill="none" stroke="#e8762a" strokeWidth={22} strokeDasharray={`${560 * k2} 2000`} />}
      {k2 > 0 && <path d="M 540 880 Q 780 900 960 1060" fill="none" stroke="#e8762a" strokeWidth={22} strokeDasharray={`${560 * k2} 2000`} />}
      {k3 > 0 && <Arrow x1={200} y1={1000} x2={40} y2={1110} col="#e8762a" k={k3} />}{k3 > 0 && <Arrow x1={880} y1={1000} x2={1040} y2={1110} col="#e8762a" k={k3} />}</svg>);
    els.push(<Tag key="sqz" F={F} f0={2518} f1={2623} text="SQUEEZE" x={330} y={1180} bg="#fff4d6" fg="#e8762a" rot={0} />); }
  els.push(<Tag key="rock" F={F} f0={2623} f1={2686} text="SOLID ROCK" x={420} y={330} bg="#ffe8d0" fg="#a8401a" rot={5} />);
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

export const Presa: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#9cc4ea" }}>
    <Blurred>
      <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 2500 }}>
        <Inner />
      </ThreeCanvas>
    </Blurred>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 60%, rgba(40,20,30,0.28) 100%)", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("presa/mix.mp3")} />
  </AbsoluteFill>
);
