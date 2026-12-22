// Autobus · THE SHORT: "Why He Bolted Black Stripes On Every School Bus" (~53 s, ends mid-sentence into the hook).
import React from "react";
import { useCurrentFrame } from "remotion";
import { Film, Tag } from "../real/Stage";
import { mountWorld } from "./set";
import { scene } from "./acting";
import { WORDS } from "./words";
import { cam, WIDTH, HEIGHT } from "./layout";
const Over: React.FC = () => { const F = useCurrentFrame(); return <>
  <Tag F={F} f0={366} f1={386} text="SHINY ✨" y={250} bg="#fff4d6" fg="#1e1e2a" rot={-4} />
  <Tag F={F} f0={546} f1={596} text="2 TONS" y={250} bg="#ffffff" fg="#c43a2a" rot={3} />
  <Tag F={F} f0={1129} f1={1156} text="RUB RAILS" y={250} bg="#1e1e22" fg="#ffc43c" rot={-3} size={112} />
  <Tag F={F} f0={1177} f1={1195} text="FLOOR" y={250} bg="#ffc43c" fg="#1e1e22" rot={-3} />
  <Tag F={F} f0={1209} f1={1228} text="SEATS" y={250} bg="#ffc43c" fg="#1e1e22" rot={3} />
  <Tag F={F} f0={1241} f1={1263} text="WINDOWS" y={250} bg="#ffc43c" fg="#1e1e22" rot={-3} />
  <Tag F={F} f0={1461} f1={1483} text={"DECORATION?"} y={250} bg="#ffffff" fg="#c43a2a" rot={-4} />
</>; };
export const Autobus: React.FC<{ captions?: boolean }> = ({ captions = true }) => <Film mount={mountWorld} scene={scene} cam={cam} words={WORDS} audio="autobus/mix.mp3" captions={captions} W={WIDTH} H={HEIGHT} vignette={0.22}><Over /></Film>;
