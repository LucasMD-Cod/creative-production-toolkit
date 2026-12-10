import React from 'react';
import {Composition} from 'remotion';
import {MotionDemo} from './scene';

export const Root: React.FC = () => (
  <Composition id="MotionDemo" component={MotionDemo}
    durationInFrames={240} fps={30} width={1920} height={1080} />
);