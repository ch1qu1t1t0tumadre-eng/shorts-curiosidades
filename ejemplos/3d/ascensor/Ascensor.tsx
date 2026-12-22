// Ascensor · THE SHORT: "Why He Glued A Star Next To One Elevator Button" (~52 s, ends mid-sentence into the hook).
import React from "react";
import { useCurrentFrame } from "remotion";
import { Film, Tag } from "../real/Stage";
import { mountWorld } from "./set";
import { scene } from "./acting";
import { WORDS } from "./words";
import { cam, WIDTH, HEIGHT } from "./layout";
const Over: React.FC = () => { const F = useCurrentFrame(); return <>
  <Tag F={F} f0={350} f1={377} text="NO STAR" y={250} bg="#ffffff" fg="#c43a2a" rot={-4} />
  <Tag F={F} f0={552} f1={573} text="LAUNDRY" y={360} bg="#e4f6ff" fg="#1f5fa0" rot={3} />
  <Tag F={F} f0={597} f1={624} text="PARKING" y={360} bg="#fff4d6" fg="#1e1e2a" rot={-3} />
  <Tag F={F} f0={648} f1={674} text="BOILER ROOM" y={360} bg="#ffe0c0" fg="#d0301a" rot={3} />
  <Tag F={F} f0={1139} f1={1200} text="★ = WAY OUT" y={150} bg="#fff4d6" fg="#1e1e2a" rot={-3} />
  <Tag F={F} f0={1428} f1={1444} text="A STICKER?" y={250} bg="#ffffff" fg="#c43a2a" rot={-4} />
</>; };
export const Ascensor: React.FC<{ captions?: boolean }> = ({ captions = true }) => <Film mount={mountWorld} scene={scene} cam={cam} words={WORDS} audio="ascensor/mix.mp3" captions={captions} W={WIDTH} H={HEIGHT}><Over /></Film>;
