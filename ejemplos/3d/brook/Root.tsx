import React from "react";
import { Composition } from "remotion";
import { Brook } from "./Brook";
import { FRAMES, FPS, WIDTH, HEIGHT } from "./layout";
export const Root: React.FC = () => (<>
  <Composition id="Brook" component={Brook} durationInFrames={FRAMES} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ captions: true }} />
</>);
