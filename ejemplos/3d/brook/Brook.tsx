// Brook (3D, Golden-Gate line) · THE SHORT: "Why 21 Elephants Walked Across The Brooklyn Bridge", ~66 s.
import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt } from "./acting";
import { cam, WIDTH, HEIGHT, WORDS, dusk, panic, lin } from "./layout";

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
  const dk = dusk(F); if (dk > 0) els.push(<div key="dusk" style={{ position: "absolute", inset: 0, background: `linear-gradient(180deg, rgba(255,120,70,${0.32 * dk}), rgba(120,60,140,${0.22 * dk}))` }} />);
  const pn = panic(F); if (pn > 0) els.push(<div key="pan" style={{ position: "absolute", inset: 0, background: `rgba(60,30,40,${0.35 * pn})` }} />);
  const sep = F >= 124 && F < 1273 ? 1 : 0; if (sep) els.push(<div key="sep" style={{ position: "absolute", inset: 0, background: "rgba(150,110,60,0.10)" }} />);
  els.push(<Tag key="ny" F={F} f0={129} f1={188} text="NEW YORK, 1883" x={140} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-4} size={104} />);
  els.push(<Tag key="long" F={F} f0={226} f1={290} text="LONGEST ON EARTH" x={110} y={300} bg="#fff4d6" fg="#c43a2a" rot={3} />);
  els.push(<Tag key="20k" F={F} f0={341} f1={418} text="20,000 PEOPLE" x={170} y={300} bg="#fff4d6" fg="#1e1e2a" rot={-3} />);
  els.push(<Bubble key="aah" F={F} f0={473} f1={501} text={"AAAAH!"} x={250} y={280} side="right" />);
  els.push(<Tag key="12" F={F} f0={553} f1={604} text="12 PEOPLE DIED" x={170} y={300} bg="#2a2628" fg="#f4f0e6" rot={0} />);
  els.push(<Tag key="fall" F={F} f0={704} f1={753} text={"\"IT'S GOING TO FALL\""} x={80} y={300} bg="#ffe3dc" fg="#c43a2a" rot={-3} size={80} />);
  els.push(<Bubble key="b1" F={F} f0={813} f1={899} text={"STEEL STRINGS?!\nIN THE RIVER\nBY CHRISTMAS!"} x={140} y={250} side="right" />);
  els.push(<Tag key="pt" F={F} f0={998} f1={1030} text="P.T. BARNUM" x={230} y={300} bg="#c9302c" fg="#ffd23a" rot={-4} size={100} />);
  els.push(<Tag key="no" F={F} f0={1161} f1={1187} text="NO." x={390} y={300} bg="#ffe3dc" fg="#c43a2a" rot={4} size={150} />);
  els.push(<Tag key="free" F={F} f0={1238} f1={1273} text="FOR FREE" x={280} y={300} bg="#dff7d8" fg="#2a7a3a" rot={-4} size={120} />);
  els.push(<Tag key="may" F={F} f0={1276} f1={1341} text="MAY 17, 1884" x={190} y={300} bg="#fff4d6" fg="#1e1e2a" rot={3} size={104} />);
  els.push(<Tag key="ele" F={F} f0={1353} f1={1449} text="21 ELEPHANTS" x={200} y={300} bg="#fff4d6" fg="#c43a2a" rot={-3} />);
  els.push(<Tag key="cam" F={F} f0={1391} f1={1449} text="+ 17 CAMELS" x={260} y={450} bg="#fff4d6" fg="#a8641a" rot={3} size={80} />);
  els.push(<Tag key="jumbo" F={F} f0={1579} f1={1606} text="JUMBO" x={300} y={300} bg="#c9302c" fg="#ffd23a" rot={-5} size={150} />);
  els.push(<Tag key="6t" F={F} f0={1613} f1={1720} text="≈ 6 TONS" x={300} y={300} bg="#fff4d6" fg="#1e1e2a" rot={3} size={110} />);
  els.push(<Tag key="blink" F={F} f0={1791} f1={1826} text="NOT EVEN A WOBBLE" x={90} y={300} bg="#dff7d8" fg="#2a7a3a" rot={-3} size={84} />);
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

export const Brook: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#9cc4ea" }}>
    <Blurred>
      <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 2500 }}>
        <Inner />
      </ThreeCanvas>
    </Blurred>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 60%, rgba(40,20,30,0.28) 100%)", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("brook/mix.mp3")} />
  </AbsoluteFill>
);
