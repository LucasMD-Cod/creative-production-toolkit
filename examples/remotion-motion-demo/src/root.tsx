import React from 'react';
import {Composition} from 'remotion';
import {MotionDemo} from './scene';
import {RealEstateFilm} from './real-estate-film';

export const Root: React.FC = () => (
  <>
    <Composition id="MotionDemo" component={MotionDemo}
      durationInFrames={240} fps={30} width={1920} height={1080} />
    <Composition id="RealEstateFilm" component={RealEstateFilm}
      durationInFrames={660} fps={30} width={1080} height={1920} />
  </>
);
