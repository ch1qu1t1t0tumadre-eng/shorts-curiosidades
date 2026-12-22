import React from "react";
import { Composition } from "remotion";
import { Ascensor } from "./Ascensor";
import { FRAMES, FPS, WIDTH, HEIGHT } from "./layout";
export const Root: React.FC = () => (<>
  <Composition id="Ascensor" component={Ascensor} durationInFrames={FRAMES} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ captions: true }} />
</>);
