// Hielo (3D, Ricks-Clips style) · THE SHORT: "Why They Buried Ice In Sawdust", ~46 s.
import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt } from "./acting";
import { cam, locAt, WIDTH, HEIGHT, WORDS, SUMMER } from "./layout";

const Inner: React.FC = () => {
  const F = useCurrentFrame();
  const { camera, scene, gl, invalidate } = useThree(), c = camera as THREE.PerspectiveCamera;
  const S = useMemo(() => mountWorld(scene, gl), [scene, gl]);
  const s = cam(F), loc = locAt(F), fwd = new THREE.Vector3(...s.target).sub(new THREE.Vector3(...s.pos)).normalize();
  c.position.set(...s.pos); c.up.copy(new THREE.Vector3(0, 1, 0).applyAxisAngle(fwd, THREE.MathUtils.degToRad(s.roll))); c.lookAt(...s.target);
  c.fov = s.fov; c.near = 0.05; c.far = 2500; c.updateProjectionMatrix(); c.updateMatrixWorld();
  S.fit(c);
  const sc = sceneAt(F);
  S.update(F, c, loc, sc.props);
  S.chars.position.y = 0; S.chars.updateMatrixWorld(true);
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
  { f0: 186, f1: 205, text: "ICE IN\nSAWDUST?!", x: 140, y: 250, tail: "left", color: "#ffffff" },
  { f0: 262, f1: 300, text: "YOU DON'T WRAP\nICE IN GARBAGE!", x: 80, y: 240, tail: "left", color: "#e8f2ff" },
  { f0: 316, f1: 356, text: "CLEAN, COLD\nSTONE!", x: 160, y: 250, tail: "left", color: "#e8f2ff" },
];

const STAMPS = [{ f0: 106, f1: 176, text: "DIRTY", y: 300, c: "#d8a96a" }, { f0: 121, f1: 176, text: "CHEAP", y: 440, c: "#d8a96a" }, { f0: 134, f1: 176, text: "LEFTOVER", y: 580, c: "#d8a96a" },
  { f0: 424, f1: 513, text: "THICK WALLS", y: 300, c: "#cfe6ff" }, { f0: 449, f1: 513, text: "CLEAN BLOCKS", y: 440, c: "#cfe6ff" }, { f0: 484, f1: 513, text: "NO SAWDUST", y: 580, c: "#cfe6ff" }];
const Tag: React.FC<{ F: number; f0: number; f1: number; text: string; x: number; y: number; bg: string; fg: string; rot?: number; size?: number }> = ({ F, f0, f1, text, x, y, bg, fg, rot = -5, size = 96 }) =>
  F >= f0 && F < f1 ? <div style={{ position: "absolute", left: x, top: y, transform: `scale(${pop(F - f0)}) rotate(${rot}deg)`, background: bg, border: "10px solid #120a08", borderRadius: 22, padding: "14px 38px", fontFamily: FONT, fontWeight: 900, fontSize: size, color: fg, boxShadow: "10px 12px 0 rgba(18,10,8,0.35)" }}>{text}</div> : null;
const Big: React.FC<{ F: number; f0: number; f1: number; text: string; y: number; color: string; size?: number; sub?: string }> = ({ F, f0, f1, text, y, color, size = 150, sub }) =>
  F >= f0 && F < f1 ? <div style={{ position: "absolute", top: y, width: "100%", textAlign: "center", transform: `scale(${pop(F - f0)})`, fontFamily: FONT, fontWeight: 900 }}>
    {sub && <div style={{ fontSize: 60, color: "#fff", WebkitTextStroke: "10px #120a08", paintOrder: "stroke" }}>{sub}</div>}
    <div style={{ fontSize: size, color, WebkitTextStroke: "18px #120a08", paintOrder: "stroke" }}>{text}</div></div> : null;

const Overlays: React.FC = () => {
  const F = useCurrentFrame(), els: React.ReactNode[] = [], loc = locAt(F);
  // the season tint
  if (loc === "farm") els.push(<div key="tint" style={{ position: "absolute", inset: 0, background: F < SUMMER ? "linear-gradient(180deg, rgba(170,205,255,0.22), rgba(220,235,255,0.08))" : "linear-gradient(180deg, rgba(255,190,80,0.22), rgba(255,230,160,0.05))" }} />);
  BUBBLES.filter((b) => F >= b.f0 && F < b.f1).forEach((b, i) => {
    const out = F > b.f1 - 3 ? (b.f1 - F) / 3 : 1, side = b.tail === "right" ? "right" : "left";
    els.push(<div key={"b" + i} style={{ position: "absolute", left: b.x, top: b.y, transform: `scale(${pop(F - b.f0) * out})`, transformOrigin: side === "right" ? "85% 110%" : "15% 110%" }}>
      <div style={{ background: b.color, border: "10px solid #120a08", borderRadius: 70, padding: "34px 50px", fontFamily: FONT, fontWeight: 900, fontSize: 66, lineHeight: 1.05, color: "#120a08", textAlign: "center", whiteSpace: "pre", boxShadow: "10px 12px 0 rgba(18,10,8,0.35)" }}>{b.text}</div>
      <div style={{ position: "absolute", bottom: -58, [side]: 90, width: 0, height: 0, borderLeft: "34px solid transparent", borderRight: "34px solid transparent", borderTop: "66px solid #120a08", transform: `skewX(${side === "right" ? -25 : 25}deg)` }} />
      <div style={{ position: "absolute", bottom: -38, [side]: 100, width: 0, height: 0, borderLeft: "22px solid transparent", borderRight: "22px solid transparent", borderTop: "46px solid " + b.color, transform: `skewX(${side === "right" ? -25 : 25}deg)` }} />
    </div>); });
  STAMPS.forEach((s, i) => { if (F >= s.f0 && F < s.f1) els.push(<div key={"s" + i} style={{ position: "absolute", right: 60, top: s.y, transform: `scale(${pop(F - s.f0)}) rotate(-6deg)`, fontFamily: FONT, fontWeight: 900, fontSize: 92, color: s.c, WebkitTextStroke: "16px #120a08", paintOrder: "stroke" }}>{s.text}</div>); });
  els.push(<Big key="sum" F={F} f0={578} f1={597} text="SUMMER" y={330} color="#ffd23a" size={170} />);
  const month = F >= 597 && F < 646 ? "JUNE" : F >= 646 && F < 700 ? "JULY" : F >= 700 && F < 742 ? "AUGUST" : null;
  if (month) els.push(<div key="cal" style={{ position: "absolute", left: 60, top: 240, background: "#fff4d6", border: "10px solid #120a08", borderRadius: 18, fontFamily: FONT, fontWeight: 900, textAlign: "center", width: 400, boxShadow: "10px 12px 0 rgba(18,10,8,0.35)", transform: `scale(${pop(F - (month === "JUNE" ? 597 : month === "JULY" ? 646 : 700))})` }}>
    <div style={{ background: "#e8762a", color: "#fff", fontSize: 44, padding: "6px 0" }}>1855</div><div style={{ fontSize: month === "AUGUST" ? 84 : 110, color: "#120a08", padding: "10px 0" }}>{month}</div></div>);
  els.push(<Tag key="full" F={F} f0={631} f1={646} text="STILL FULL" x={480} y={960} bg="#e8f6ff" fg="#2a5a8a" />);
  els.push(<Tag key="drip" F={F} f0={687} f1={700} text="DRIP… DRIP…" x={400} y={960} bg="#e8f6ff" fg="#2a5a8a" />);
  els.push(<Tag key="pud" F={F} f0={733} f1={742} text="PUDDLE" x={420} y={960} bg="#e8f6ff" fg="#2a5a8a" rot={4} size={110} />);
  [["MILK", 782, 300], ["MEAT", 798, 450], ["THE SICK", 816, 600]].forEach(([t, f0, y]) => { if (F >= (f0 as number) && F < 827) els.push(<div key={"n" + t} style={{ position: "absolute", left: 80, top: y as number, transform: `scale(${pop(F - (f0 as number))}) rotate(-4deg)`, fontFamily: FONT, fontWeight: 900, fontSize: 92, color: "#fff", WebkitTextStroke: "16px #120a08", paintOrder: "stroke" }}>
    {t}<div style={{ position: "absolute", left: -10, right: -10, top: "46%", height: 16, background: "#e02a2a", border: "4px solid #120a08", transform: `scaleX(${Math.min(1, (F - (f0 as number)) / 5)}) rotate(-4deg)`, transformOrigin: "left" }} /></div>); });
  els.push(<Big key="solid" F={F} f0={924} f1={937} text="SOLID!" y={330} color="#bfe8ff" size={180} />);
  els.push(<Tag key="air" F={F} f0={1003} f1={1025} text="TRAPPED AIR" x={180} y={300} bg="#e8f6ff" fg="#2a5a8a" />);
  els.push(<Tag key="heat" F={F} f0={1077} f1={1132} text="HEAT" x={70} y={300} bg="#ffe3d0" fg="#d8401a" rot={-6} size={110} />);
  els.push(<Tag key="slow" F={F} f0={1132} f1={1189} text="SLOOOOW…" x={250} y={300} bg="#ffe3d0" fg="#d8401a" />);
  els.push(<Tag key="jk" F={F} f0={1207} f1={1244} text="PUFFY JACKET" x={170} y={300} bg="#ffe3dc" fg="#c43a2a" rot={-4} />);
  els.push(<Big key="foam" F={F} f0={1290} f1={1300} text="FOAM" y={330} color="#ffffff" size={170} />);
  els.push(<Tag key="air2" F={F} f0={1312} f1={1370} text="= TRAPPED AIR" x={150} y={300} bg="#e8f6ff" fg="#2a5a8a" />);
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

export const Hielo: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#9cc4ea" }}>
    <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 2500 }}>
      <Inner />
    </ThreeCanvas>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 62%, rgba(20,20,50,0.25) 100%)", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("hielo/mix.mp3")} />
  </AbsoluteFill>
);
