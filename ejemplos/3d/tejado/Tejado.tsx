// Tejado (3D, Ricks-Clips line) · THE SHORT: "Why Snowy Towns Have Steep Roofs", ~69 s, ends mid-sentence into the hook (loop).
import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt } from "./acting";
import { cam, WIDTH, HEIGHT, WORDS, night, snowGround, lin } from "./layout";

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
  const nt = night(F); if (nt > 0) els.push(<div key="night" style={{ position: "absolute", inset: 0, background: `rgba(10,18,56,${0.42 * nt})` }} />);
  const sn = snowGround(F); if (sn > 0 && nt < 1) els.push(<div key="cold" style={{ position: "absolute", inset: 0, background: `rgba(170,200,240,${0.10 * sn * (1 - nt)})` }} />);
  if (F >= 505 && F < 596) for (let i = 0; i < 6; i++) { const ph = ((F - 505) / 18 + i / 6) % 1, x = i % 2 ? 600 + 110 * ph : 420 - 110 * ph;
    els.push(<div key={"st" + i} style={{ position: "absolute", left: x, top: 520 - 240 * ph, width: 80 + 70 * ph, height: 80 + 70 * ph, borderRadius: "50%", background: "rgba(255,255,255,0.9)", opacity: 0.85 * (1 - ph) }} />); }
  els.push(<Tag key="snow1" F={F} f0={221} f1={251} text="BEFORE THE FIRST SNOW" x={60} y={300} bg="#e8f4ff" fg="#1f5fa0" rot={-3} size={74} />);
  els.push(<Tag key="young" F={F} f0={363} f1={406} text="YOUNGEST CARPENTER" x={90} y={300} bg="#dff2ff" fg="#1f5fa0" rot={-3} size={80} />);
  els.push(<Bubble key="b1" F={F} f0={550} f1={596} text={"YOU'RE WASTING\nMY WOOD!"} x={140} y={250} side="left" />);
  els.push(<Tag key="first" F={F} f0={766} f1={799} text="FINISHED FIRST" x={160} y={300} bg="#dff7d8" fg="#2a7a3a" rot={-3} />);
  els.push(<Tag key="pts" F={F} f0={945} f1={955} text="…" x={460} y={300} bg="#ffffff" fg="#1e1e2a" rot={0} size={110} />);
  els.push(<Tag key="winter" F={F} f0={1086} f1={1161} text="WINTER" x={300} y={300} bg="#e8f4ff" fg="#1f5fa0" rot={-4} size={120} />);
  els.push(<Tag key="dec" F={F} f0={1217} f1={1281} text="DECEMBER" x={260} y={300} bg="#fff4d6" fg="#1e1e2a" rot={3} size={100} />);
  els.push(<Tag key="jan" F={F} f0={1294} f1={1364} text="JANUARY" x={280} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-3} size={100} />);
  els.push(<Bubble key="b2" F={F} f0={1418} f1={1494} text={"SEE? EVEN\nTHE SNOW DOESN'T\nWANT YOUR ROOF!"} x={150} y={250} side="left" />);
  for (const [f, txt, y] of [[1596, "1 FT", 1180], [1622, "2 FT", 1060], [1645, "3 FT", 940]] as [number, string, number][]) els.push(<Tag key={txt} F={F} f0={f} f1={1663} text={txt} x={720} y={y} bg="#ffffff" fg="#1e1e2a" rot={0} size={72} />);
  els.push(<Tag key="x3" F={F} f0={1740} f1={1781} text="3× HEAVIER" x={220} y={300} bg="#ffe3dc" fg="#c43a2a" rot={-3} size={110} />);
  els.push(<Tag key="creak" F={F} f0={1804} f1={1828} text="CREAK…" x={300} y={300} bg="#fff4d6" fg="#8a4a1a" rot={4} size={110} />);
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

export const Tejado: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#9cc4ea" }}>
    <Blurred>
      <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 2500 }}>
        <Inner />
      </ThreeCanvas>
    </Blurred>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 60%, rgba(40,20,30,0.28) 100%)", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("tejado/mix.mp3")} />
  </AbsoluteFill>
);
