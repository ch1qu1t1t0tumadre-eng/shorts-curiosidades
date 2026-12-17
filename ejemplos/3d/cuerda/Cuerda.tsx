// Cuerda (3D, Ricks-Clips story style) · THE SHORT: "Why Tightrope Walkers Carry Poles", ~65 s, loops back into its first line.
import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { mountWorld } from "./set";
import { scene as sceneAt } from "./acting";
import { cam, WIDTH, HEIGHT, WORDS } from "./layout";

const poleMat = new THREE.MeshStandardMaterial({ color: "#c8955a", roughness: 0.6 });
const tipMat = new THREE.MeshStandardMaterial({ color: "#3a2a20", roughness: 0.6 });
const Inner: React.FC = () => {
  const F = useCurrentFrame();
  const { camera, scene, gl, invalidate } = useThree(), c = camera as THREE.PerspectiveCamera;
  const S = useMemo(() => mountWorld(scene, gl), [scene, gl]);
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
    sc.actors.forEach((a) => {
      const g = buildCharacter(a.pose, a.style, env), piv = new THREE.Group(), p = a.pivot ?? [a.pose.hips[0], 0, a.pose.hips[2]];
      piv.position.set(p[0], p[1] + (a.dy ?? 0), p[2]); g.position.sub(new THREE.Vector3(p[0], p[1], p[2])); piv.add(g); piv.rotation.x = a.roll ?? 0;
      if (a.pole) { const A = new THREE.Vector3(...a.pole.a).sub(new THREE.Vector3(...p)), B = new THREE.Vector3(...a.pole.b).sub(new THREE.Vector3(...p)), M = A.clone().add(B).multiplyScalar(0.5);
        const curve = new THREE.QuadraticBezierCurve3(A, M.clone().add(new THREE.Vector3(0, a.pole.sag, 0)), B);
        const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 48, 0.055, 8), poleMat); tube.castShadow = true; piv.add(tube);
        // the second control point lifts the middle: a sag means the ENDS hang lower, so flip it
        tube.geometry.dispose(); const c2 = new THREE.QuadraticBezierCurve3(A.clone().add(new THREE.Vector3(0, -a.pole.sag, 0)), M.clone().add(new THREE.Vector3(0, a.pole.sag * 0.5, 0)), B.clone().add(new THREE.Vector3(0, -a.pole.sag, 0)));
        tube.geometry = new THREE.TubeGeometry(c2, 48, 0.075, 8);
        for (const e of [c2.getPoint(0), c2.getPoint(1)]) { const tp = new THREE.Mesh(new THREE.SphereGeometry(0.11, 10, 8), tipMat); tp.position.copy(e); piv.add(tp); } }
      S.chars.add(piv); made.push(piv); });
    S.siteLight(S.chars); invalidate();
    return () => made.forEach((m) => { S.chars.remove(m); m.traverse((o) => { if ((o as THREE.Mesh).isMesh && (o as THREE.Mesh).geometry) (o as THREE.Mesh).geometry.dispose(); }); disposeCharacter(m); });
  });
  return null;
};

const FONT = "'Arial Black', 'Montserrat', Arial, sans-serif";
const pop = (t: number) => (t < 4 ? 0.55 + 0.5 * (t / 4) + 0.08 * Math.sin(t) : 1 + 0.02 * Math.sin(t * 0.6));
const ramp = (f: number, a: number, b: number) => { const t = Math.min(1, Math.max(0, (f - a) / (b - a))); return t * t * (3 - 2 * t); };
type Bub = { f0: number; f1: number; text: string; x: number; y: number; tail: "left" | "right"; color: string };
const Overlays: React.FC = () => {
  const F = useCurrentFrame(), els: React.ReactNode[] = [];
  // the mocking line
  if (F >= 590 && F < 647) { const b = { f0: 590, f1: 647, x: 90, y: 300, color: "#ffffff" }, out = F > b.f1 - 3 ? (b.f1 - F) / 3 : 1;
    els.push(<div key="bub" style={{ position: "absolute", left: b.x, top: b.y, transform: `scale(${pop(F - b.f0) * out})`, transformOrigin: "80% 110%" }}>
      <div style={{ background: b.color, border: "10px solid #120a08", borderRadius: 70, padding: "34px 50px", fontFamily: FONT, fontWeight: 900, fontSize: 72, lineHeight: 1.05, color: "#120a08", textAlign: "center", whiteSpace: "pre", boxShadow: "10px 12px 0 rgba(18,10,8,0.35)" }}>{"KID, YOU'RE\nCARRYING A FENCE!"}</div>
      <div style={{ position: "absolute", bottom: -58, right: 120, width: 0, height: 0, borderLeft: "34px solid transparent", borderRight: "34px solid transparent", borderTop: "66px solid #120a08", transform: "skewX(-25deg)" }} />
      <div style={{ position: "absolute", bottom: -38, right: 130, width: 0, height: 0, borderLeft: "22px solid transparent", borderRight: "22px solid transparent", borderTop: "46px solid #fff", transform: "skewX(-25deg)" }} /></div>); }
  // "hard to spin": a slow curved arrow around the pole
  if (F >= 1584 && F < 1625) { const k = ramp(F, 1584, 1600);
    els.push(<svg key="arc" width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, opacity: k }}><path d="M 200 760 A 360 200 0 0 1 880 760" fill="none" stroke="#120a08" strokeWidth="34" /><path d="M 200 760 A 360 200 0 0 1 880 760" fill="none" stroke="#ffd23a" strokeWidth="18" strokeDasharray={`${700 * k} 2000`} />
      <polygon points="880,700 940,800 830,790" fill="#ffd23a" stroke="#120a08" strokeWidth="8" /></svg>);
    els.push(<div key="hts" style={{ position: "absolute", top: 380, width: "100%", textAlign: "center", transform: `scale(${pop(F - 1584)})`, fontFamily: FONT, fontWeight: 900, fontSize: 104, color: "#ffd23a", WebkitTextStroke: "16px #120a08", paintOrder: "stroke" }}>HARD TO SPIN</div>); }
  // half a second vs two seconds: two stopwatches
  if (F >= 1640 && F < 1752) { const watch = (x: number, label: string, secs: number, col: string, f0: number) => { const t = Math.min((F - f0) / 30, secs), ang = (t / secs) * 360;
      return <div key={label} style={{ position: "absolute", left: x, top: 250, width: 400, textAlign: "center", transform: `scale(${pop(F - f0)})`, fontFamily: FONT, fontWeight: 900 }}>
        <div style={{ position: "relative", margin: "0 auto", width: 300, height: 300, borderRadius: 150, background: "#fff8e8", border: "14px solid #120a08", boxShadow: "10px 12px 0 rgba(18,10,8,0.35)" }}>
          <div style={{ position: "absolute", left: 136, top: -46, width: 28, height: 40, background: "#120a08", borderRadius: 6 }} />
          <div style={{ position: "absolute", left: 0, top: 0, width: 272, height: 272, borderRadius: 136, background: `conic-gradient(${col} ${ang}deg, transparent ${ang}deg)`, opacity: 0.55 }} />
          <div style={{ position: "absolute", left: 130, top: 30, width: 12, height: 106, background: "#120a08", transformOrigin: "6px 106px", transform: `rotate(${ang}deg)`, borderRadius: 6 }} /></div>
        <div style={{ fontSize: 84, color: col, WebkitTextStroke: "14px #120a08", paintOrder: "stroke", marginTop: 16 }}>{secs === 0.5 ? "½ SEC" : "2 SEC"}</div>
        <div style={{ fontSize: 52, color: "#fff", WebkitTextStroke: "10px #120a08", paintOrder: "stroke" }}>{label}</div></div>; };
    els.push(watch(70, "NO POLE", 0.5, "#e8402a", 1655)); if (F >= 1697) els.push(watch(610, "POLE", 2, "#3fc86a", 1697)); }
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

export const Cuerda: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <AbsoluteFill style={{ backgroundColor: "#9cc4ea" }}>
    <Blurred>
      <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 60, near: 0.05, far: 2500 }}>
        <Inner />
      </ThreeCanvas>
    </Blurred>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 75% at 50% 46%, rgba(0,0,0,0) 60%, rgba(40,20,30,0.28) 100%)", pointerEvents: "none" }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(255,190,120,0.10), rgba(0,0,0,0) 40%, rgba(0,0,0,0) 70%, rgba(255,150,90,0.08))", pointerEvents: "none" }} />
    <Overlays />
    {captions && <Captions />}
    <Audio src={staticFile("cuerda/mix.mp3")} />
  </AbsoluteFill>
);
