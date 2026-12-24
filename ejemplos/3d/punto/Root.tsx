import React from "react";
import { Composition } from "remotion";
import { Punto, FRAMES } from "./film";
export const Root: React.FC = () => (<><Composition id="Punto" component={Punto} durationInFrames={FRAMES} fps={30} width={1080} height={1920} defaultProps={{ captions: true }} /></>);
