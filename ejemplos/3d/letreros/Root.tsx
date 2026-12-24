import React from "react";
import { Composition } from "remotion";
import { Letreros, FRAMES } from "./film";
export const Root: React.FC = () => (<><Composition id="Letreros" component={Letreros} durationInFrames={FRAMES} fps={30} width={1080} height={1920} defaultProps={{ captions: true }} /></>);
