import React from "react";
import { Composition } from "remotion";
import { Rampa, FRAMES } from "./film";
export const Root: React.FC = () => (<><Composition id="Rampa" component={Rampa} durationInFrames={FRAMES} fps={30} width={1080} height={1920} defaultProps={{ captions: true }} /></>);
