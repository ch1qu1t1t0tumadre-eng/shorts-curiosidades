import React from "react";
import { Composition } from "remotion";
import { Hielo } from "./Hielo";
import { FRAMES, FPS, WIDTH, HEIGHT } from "./layout";
export const Root: React.FC = () => (<>
  <Composition id="Hielo" component={Hielo} durationInFrames={FRAMES} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ captions: true }} />
</>);
