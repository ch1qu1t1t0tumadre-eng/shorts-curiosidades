import React from "react";
import { Composition } from "remotion";
import { Arboles, FRAMES } from "./film";
export const Root: React.FC = () => (<><Composition id="Arboles" component={Arboles} durationInFrames={FRAMES} fps={30} width={1080} height={1920} defaultProps={{ captions: true }} /></>);
