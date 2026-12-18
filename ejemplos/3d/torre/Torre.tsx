// Torre (3D, Golden-Gate line) · THE SHORT: "Why He Filled The Tallest Tower With Holes", ~64 s.
import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt } from "./acting";
import { cam, WIDTH, HEIGHT, WORDS, storm, summer, lin } from "./layout";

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
  // the storm (dark, lightning) and the hot summer afternoon (warm, the sun)
  const st = storm(F); if (st > 0) { const flash = [1286, 1352, 1400].reduce((a, f) => Math.max(a, F >= f && F < f + 5 ? 1 - (F - f) / 5 : 0), 0);
    els.push(<div key="storm" style={{ position: "absolute", inset: 0, background: `rgba(16,24,48,${0.5 * st})` }} />);
    if (flash > 0) els.push(<div key="flash" style={{ position: "absolute", inset: 0, background: `rgba(235,240,255,${0.7 * flash})` }} />); }
  const su = summer(F); if (su > 0) { els.push(<div key="sum" style={{ position: "absolute", inset: 0, background: `linear-gradient(200deg, rgba(255,190,90,${0.42 * su}), rgba(255,150,60,${0.1 * su}) 60%)` }} />);
    if (F < 1493 || F >= 1553) els.push(<div key="sun" style={{ position: "absolute", left: 780, top: 140, width: 200, height: 200, borderRadius: "50%", background: "#fff3b0", opacity: su, boxShadow: `0 0 120px 70px rgba(255,220,120,${0.7 * su})`, border: "10px solid #120a08" }} />); }
  // a black smokestack: soot pouring out of the top
  if (F >= 346 && F < 419) for (let i = 0; i < 9; i++) { const ph = ((F - 346) / 30 + i / 9) % 1, x = 540 + (i % 3 - 1) * 20 + 200 * ph * (i % 2 ? 1 : 0.5);
    els.push(<div key={"sm" + i} style={{ position: "absolute", left: x - (70 + 160 * ph) / 2, top: 330 - 380 * ph, width: 70 + 160 * ph, height: 70 + 160 * ph, borderRadius: "50%", background: "#2a2628", opacity: 0.9 * (1 - ph * 0.8), border: "6px solid #120a08" }} />); }
  els.push(<Tag key="paris" F={F} f0={163} f1={223} text="PARIS, 1887" x={190} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-4} size={110} />);
  els.push(<Tag key="300" F={F} f0={246} f1={280} text="300 ARTISTS" x={230} y={280} bg="#ffe3dc" fg="#c43a2a" rot={4} />);
  els.push(<Bubble key="b0" F={F} f0={293} f1={346} text={"USELESS!\nMONSTROUS!"} x={180} y={260} side="left" />);
  els.push(<Tag key="smoke" F={F} f0={374} f1={419} text="A SMOKESTACK" x={190} y={1180} bg="#2a2628" fg="#f4f0e6" rot={-3} />);
  els.push(<Bubble key="b1" F={F} f0={566} f1={657} text={"A TOWER...\nOR A LADDER\nTO NOWHERE?"} x={170} y={250} side="right" />);
  els.push(<Tag key="wind" F={F} f0={746} f1={770} text="THE WIND" x={250} y={300} bg="#dff2ff" fg="#1f5fa0" rot={-5} size={120} />);
  els.push(<Tag key="pcs" F={F} f0={838} f1={905} text="18,000 PIECES" x={150} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-3} />);
  els.push(<Tag key="riv" F={F} f0={926} f1={960} text="2,500,000 RIVETS" x={90} y={1250} bg="#fff4d6" fg="#c43a2a" rot={3} />);
  // the wind on the boards: blocked by the solid one, straight through the lattice
  if (F >= 1118 && F < 1172) { const k = lin(F, 1118, 1134); els.push(<svg key="a1" width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}>{[0, 1, 2].map((i) => <Arrow key={i} x1={40} y1={720 + i * 170} x2={330} y2={760 + i * 170} col="#3fa0f0" k={k} />)}</svg>); }
  els.push(<Tag key="sail" F={F} f0={1142} f1={1172} text="LIKE A SAIL" x={300} y={300} bg="#ffe3dc" fg="#c43a2a" rot={-4} />);
  if (F >= 1193 && F < 1248) { const k = lin(F, 1193, 1225); els.push(<svg key="a2" width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}>{[0, 1, 2].map((i) => <Arrow key={i} x1={20} y1={700 + i * 180} x2={1060} y2={740 + i * 180} col="#3fa0f0" k={k} />)}</svg>); }
  els.push(<Tag key="slip" F={F} f0={1204} f1={1248} text="SLIPS RIGHT PAST" x={110} y={300} bg="#dff2ff" fg="#1f5fa0" rot={3} />);
  els.push(<Tag key="cm" F={F} f0={1387} f1={1443} text="JUST A FEW CM" x={180} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-3} />);
  els.push(<Tag key="grow" F={F} f0={1522} f1={1553} text="HOT IRON GROWS" x={130} y={300} bg="#ffe8d0" fg="#c4561a" rot={3} />);
  if (F >= 1589 && F < 1637) { const k = lin(F, 1589, 1606); els.push(<svg key="lean" width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}><Arrow x1={620} y1={420} x2={300} y2={420} col="#e8762a" k={k} /></svg>);
    els.push(<Tag key="ex" F={F} f0={1589} f1={1637} text="(exaggerated)" x={330} y={1380} bg="#ffffff" fg="#1e1e2a" rot={0} size={56} />); }
  els.push(<Tag key="lunch" F={F} f0={1747} f1={1824} text="EVERY. SINGLE. DAY." x={70} y={280} bg="#fff4d6" fg="#c43a2a" rot={-3} size={84} />);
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

export const Torre: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#9cc4ea" }}>
    <Blurred>
      <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 2500 }}>
        <Inner />
      </ThreeCanvas>
    </Blurred>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 60%, rgba(40,20,30,0.28) 100%)", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("torre/mix.mp3")} />
  </AbsoluteFill>
);
