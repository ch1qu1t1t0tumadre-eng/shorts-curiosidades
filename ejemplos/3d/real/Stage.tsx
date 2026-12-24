// Real · the stage: camera, characters, HDRI loading hold, post-processing (contact shadows GTAO + bloom + ACES output) and captions.
import React, { useEffect, useLayoutEffect, useMemo, useState } from "react";
import { AbsoluteFill, Audio, continueRender, delayRender, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useFrame, useThree } from "@react-three/fiber";
import * as THREE from "three";
import { EffectComposer } from "three/examples/jsm/postprocessing/EffectComposer.js";
import { RenderPass } from "three/examples/jsm/postprocessing/RenderPass.js";
import { GTAOPass } from "three/examples/jsm/postprocessing/GTAOPass.js";
import { UnrealBloomPass } from "three/examples/jsm/postprocessing/UnrealBloomPass.js";
import { OutputPass } from "three/examples/jsm/postprocessing/OutputPass.js";
import { ShaderPass } from "three/examples/jsm/postprocessing/ShaderPass.js";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import type { SiteLight } from "../../kit/character/paint";
import { applySiteLight } from "../../kit/character/paint";
import type { Actor, W } from "./actor";

export type Shot = { pos: [number, number, number]; target: [number, number, number]; fov: number; roll: number; blur: number; i: number };
export type World = { chars: THREE.Group; load: (s: THREE.Scene, g: THREE.WebGLRenderer) => Promise<void>; update: (F: number, c: THREE.PerspectiveCamera) => void;
  look: (F: number) => { key: [number, number, number]; shadow: string; strength: number; length: number; site: SiteLight; bloom?: number; ao?: number } };
export type StageProps = { mount: (s: THREE.Scene, g: THREE.WebGLRenderer) => World; scene: (F: number) => { actors: Actor[] }; cam: (F: number) => Shot };

const Inner: React.FC<StageProps> = ({ mount, scene: sceneAt, cam }) => {
  const F = useCurrentFrame();
  const { camera, scene, gl, size, invalidate, advance } = useThree(), c = camera as THREE.PerspectiveCamera;
  const S = useMemo(() => mount(scene, gl), [scene, gl, mount]);
  const post = useMemo(() => { const pr = gl.getPixelRatio(), w = size.width * pr, h = size.height * pr;
    const rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: 4 }), comp = new EffectComposer(gl, rt); comp.setPixelRatio(1); comp.setSize(w, h);
    const ao = new GTAOPass(scene, camera, w, h); ao.updateGtaoMaterial({ radius: 0.28, distanceExponent: 1.4, thickness: 1, scale: 1.25, samples: 16, distanceFallOff: 1, screenSpaceRadius: false }); ao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 5, radiusExponent: 1.4, rings: 2, samples: 16 }); ao.blendIntensity = 0.85;
    // soft sprites and glass (userData.noAO) must not draw their quads into the occlusion pass
    const aoAny = ao as unknown as { overrideVisibility: () => void }, base = aoAny.overrideVisibility.bind(ao); aoAny.overrideVisibility = () => { base(); scene.traverse((o) => { if (o.userData.noAO) o.visible = false; }); };
    const bl = new UnrealBloomPass(new THREE.Vector2(w / 2, h / 2), 0.35, 0.5, 0.92);
    // a sun glint on very smooth glass or water overflows half float and the bloom turns it into a black square: clamp first
    const cl = new ShaderPass({ uniforms: { tDiffuse: { value: null } }, vertexShader: "varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }", fragmentShader: "uniform sampler2D tDiffuse; varying vec2 vUv; void main() { vec4 c = texture2D(tDiffuse, vUv); bvec3 bad = isnan(c.rgb); if (bad.r || bad.g || bad.b) c.rgb = vec3(0.6); gl_FragColor = vec4(clamp(c.rgb, 0.0, 24.0), 1.0); }" });
    comp.addPass(new RenderPass(scene, camera)); comp.addPass(cl); comp.addPass(ao); comp.addPass(bl); comp.addPass(new OutputPass()); return { comp, bl, ao }; }, [gl, scene, camera, size.width, size.height]);
  useFrame(() => { post.comp.render(); }, 1);
  const [handle] = useState(() => delayRender("sky and textures", { timeoutInMilliseconds: 110000 }));
  useEffect(() => { (async () => { try { await S.load(scene, gl); } catch (e) { console.error(e); } advance(performance.now()); requestAnimationFrame(() => { advance(performance.now()); continueRender(handle); }); })(); }, [S, handle, advance, scene, gl]);
  const s = cam(F), fwd = new THREE.Vector3(...s.target).sub(new THREE.Vector3(...s.pos)).normalize();
  c.position.set(...s.pos); c.up.copy(new THREE.Vector3(0, 1, 0).applyAxisAngle(fwd, THREE.MathUtils.degToRad(s.roll))); c.lookAt(...s.target);
  c.fov = s.fov; c.near = 0.03; c.far = 1500; c.updateProjectionMatrix(); c.updateMatrixWorld();
  const sc = sceneAt(F); S.update(F, c); S.chars.updateMatrixWorld(true);
  const lk = S.look(F); post.bl.strength = lk.bloom ?? 0.35; post.ao.blendIntensity = lk.ao ?? 0.85;
  const camD = S.chars.worldToLocal(c.position.clone());
  const env: Env = { cam: [camD.x, camD.y, camD.z], light: new THREE.Vector3(...lk.key).normalize().toArray() as [number, number, number], shadow: lk.shadow, shadowStrength: lk.strength, shadowLength: lk.length };
  useLayoutEffect(() => { const made: THREE.Object3D[] = [];
    sc.actors.forEach((a) => { const g = buildCharacter(a.pose, a.style, { ...env, cam: [env.cam[0], env.cam[1] - (a.dy ?? 0), env.cam[2]] }); const piv = new THREE.Group(); piv.position.y = a.dy ?? 0; piv.add(g); S.chars.add(piv); made.push(piv); });
    applySiteLight(S.chars, lk.site); invalidate();
    return () => made.forEach((m) => { S.chars.remove(m); disposeCharacter(m); }); });
  return null;
};

export const FONT = "'Arial Black', 'Montserrat', Arial, sans-serif";
const pop = (t: number) => (t < 4 ? 0.55 + 0.5 * (t / 4) + 0.08 * Math.sin(t) : 1 + 0.015 * Math.sin(t * 0.5));
export const Tag: React.FC<{ F: number; f0: number; f1: number; text: string; y: number; bg: string; fg: string; rot?: number; size?: number; dx?: number }> = ({ F, f0, f1, text, y, bg, fg, rot = -4, size = 96, dx = 0 }) =>
  F >= f0 && F < f1 ? <div style={{ position: "absolute", left: dx, top: y, width: "100%", display: "flex", justifyContent: "center" }}><div style={{ transform: `scale(${pop(F - f0)}) rotate(${rot}deg)`, background: bg, border: "10px solid #120a08", borderRadius: 24, padding: "16px 40px", fontFamily: FONT, fontWeight: 900, fontSize: size, color: fg, boxShadow: "10px 12px 0 rgba(18,10,8,0.35)", whiteSpace: "pre", textAlign: "center", lineHeight: 1.0 }}>{text}</div></div> : null;

const VOICE: Record<string, string> = { nar: "#ffffff", boss: "#ffb23e", man: "#ff8f7a", lady: "#ffc4ee", rival: "#ff8f7a", kid: "#7fe0ff" };
const Captions: React.FC<{ words: W[]; y?: number }> = ({ words, y = 1300 }) => {
  const F = useCurrentFrame(); let w = null as null | W;
  for (let i = 0; i < words.length; i++) { const a = words[i], n = words[i + 1]; if (F >= a.f0 - 1 && F < (n ? Math.min(n.f0 - 1, a.f1 + 10) : a.f1 + 6)) { w = a; break; } }
  if (!w) return null; const ch = w.who && w.who !== "nar", k = Math.min(1, (F - w.f0 + 2) / 3);
  return <div style={{ position: "absolute", top: y, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: ch ? 104 : 88, color: VOICE[w.who ?? "nar"] ?? "#fff", WebkitTextStroke: "14px #120a08", paintOrder: "stroke", letterSpacing: 1, transform: `scale(${0.86 + 0.14 * k})${ch ? ` rotate(${Math.sin(F * 1.3) * 1.2}deg)` : ""}` }}>{w.t.replace(/[.,:"]/g, "")}</div>;
};
export const Film: React.FC<StageProps & { words: W[]; audio: string; captions?: boolean; W: number; H: number; children?: React.ReactNode; vignette?: number }> = ({ words, audio, captions = true, W: w, H: h, children, vignette = 0.3, ...st }) => {
  const F = useCurrentFrame(), b = st.cam(F).blur;
  return <AbsoluteFill style={{ backgroundColor: "#0c0a10" }}>
    <AbsoluteFill style={{ filter: b > 0.02 ? "url(#whip)" : undefined }}>
      <svg width={0} height={0} style={{ position: "absolute" }}><filter id="whip" x="-10%" y="0%" width="120%" height="100%"><feGaussianBlur stdDeviation={`${Math.round(80 * b)} ${Math.round(8 * b)}`} /></filter></svg>
      <ThreeCanvas width={w} height={h} shadows gl={{ antialias: false, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 50, near: 0.03, far: 1500 }}><Inner {...st} /></ThreeCanvas>
    </AbsoluteFill>
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 85% 78% at 50% 46%, rgba(0,0,0,0) 58%, rgba(12,6,16,${vignette}) 100%)`, pointerEvents: "none" }} />
    <AbsoluteFill style={{ pointerEvents: "none" }}>{children}</AbsoluteFill>
    {captions && <Captions words={words} />}
    <Audio src={staticFile(audio)} />
  </AbsoluteFill>;
};

/** camera from a list of shots: eased move + punch-ins + whip pans + tiny handheld drift */
export type Def = { f: number; p0: [number, number, number]; p1: [number, number, number]; t0: [number, number, number]; t1: [number, number, number]; fov: number; roll?: number; punch?: number[]; whip?: number; shake?: [number, number, number][]; /** constant speed instead of the eased move */ lin?: boolean; /** follow something: position / target as functions of the frame */ eye?: (F: number) => [number, number, number]; aim?: (F: number) => [number, number, number] };
export const makeCam = (SHOTS: Def[], FRAMES: number) => {
  const shotAt = (F: number) => { let i = 0; for (let k = 0; k < SHOTS.length; k++) if (F >= SHOTS[k].f) i = k; return i; };
  const L = (a: number[], b: number[], t: number) => [0, 1, 2].map((k) => a[k] + (b[k] - a[k]) * t) as [number, number, number];
  const ease = (t: number) => { const k = Math.min(1, Math.max(0, t)); return (1 - (1 - k) ** 3) * 0.55 + k * 0.45; };   // arrives fast, keeps drifting
  const push = (F: number, f: number) => F < f - 3 || F > f + 16 ? 0 : F < f ? (F - (f - 3)) / 3 : F < f + 9 ? 1 : 1 - (F - (f + 9)) / 7, WL = 6;
  const cam = (F: number): Shot => { const i = shotAt(F), d = SHOTS[i], end = i + 1 < SHOTS.length ? SHOTS[i + 1].f : FRAMES, k0 = (F - d.f) / Math.max(1, end - d.f), k = d.lin ? k0 : ease(k0);
    let pos = L(d.p0, d.p1, k), target = d.aim ? d.aim(F) : L(d.t0, d.t1, k); if (d.eye) pos = d.eye(F); const p = (d.punch ?? []).reduce((a, f) => Math.max(a, push(F, f)), 0); if (p > 0) pos = L(pos, target, 0.14 * p);
    const D = Math.hypot(pos[0] - target[0], pos[1] - target[1], pos[2] - target[2]), dr = Math.min(0.2, 0.005 * D); pos = [pos[0] + dr * Math.sin(F * 0.07), pos[1] + dr * 0.6 * Math.sin(F * 0.11 + 1), pos[2] + dr * Math.cos(F * 0.05)];
    for (const [a, b, amp] of d.shake ?? []) if (F >= a && F < b) { const s = amp * (1 - (F - a) / (b - a)); pos = [pos[0] + s * Math.sin(F * 2.3), pos[1] + s * Math.cos(F * 1.9), pos[2] + s * 0.5 * Math.sin(F * 2.9)]; }
    let w = 0; const n = SHOTS[i + 1]; if (n?.whip && F > n.f - WL) w = n.whip * ((F - (n.f - WL)) / WL) ** 2; if (d.whip && F < d.f + WL) w = -d.whip * (1 - (F - d.f) / WL) ** 2;
    if (w) { const fx = target[0] - pos[0], fz = target[2] - pos[2], H = Math.hypot(fx, fz) || 1; target = [target[0] + (-fz / H) * w * D * 0.8, target[1], target[2] + (fx / H) * w * D * 0.8]; }
    return { pos, target, fov: d.fov, roll: (d.roll ?? 0) + 0.3 * Math.sin(F * 0.05) + 6 * w, blur: Math.abs(w), i }; };
  return { cam, shotAt };
};
