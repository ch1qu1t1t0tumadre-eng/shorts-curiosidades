import React from "react";
import { Composition } from "remotion";
import { Tejado } from "./Tejado";
import { FRAMES, FPS, WIDTH, HEIGHT } from "./layout";
export const Root: React.FC = () => (<>
  <Composition id="Tejado" component={Tejado} durationInFrames={FRAMES} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ captions: true }} />
</>);
