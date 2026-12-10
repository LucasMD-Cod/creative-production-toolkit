import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';

export const MotionDemo: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const enter = spring({frame, fps, config: {damping: 16, stiffness: 110}});
  const drift = interpolate(frame, [0, 239], [-24, 24], {extrapolateRight: 'clamp'});
  const glow = interpolate(frame, [0, 40, 200, 239], [0.2, 0.9, 0.9, 0.2]);

  return (
    <AbsoluteFill style={{background: '#101820', color: '#F5F7FA',
      fontFamily: 'Arial, Helvetica, sans-serif', justifyContent: 'center', alignItems: 'center'}}>
      <div style={{position: 'absolute', width: 760, height: 760, borderRadius: '50%',
        background: 'radial-gradient(circle, rgba(0,210,160,.22), rgba(16,24,32,0) 68%)',
        opacity: glow}} />
      <div style={{transform: 'translateY(' + ((1-enter)*100+drift) + 'px) scale(' + (0.92+enter*0.08) + ')',
        textAlign: 'center'}}>
        <div style={{fontSize: 24, letterSpacing: 12, color: '#00D2A0', fontWeight: 700}}>
          CREATIVE PRODUCTION TOOLKIT
        </div>
        <div style={{fontSize: 112, fontWeight: 800, marginTop: 28, letterSpacing: -5}}>
          Motion, measured.
        </div>
        <div style={{fontSize: 30, color: '#B8C4CE', marginTop: 28}}>
          Design the movement. Measure the result.
        </div>
      </div>
      <div style={{position: 'absolute', bottom: 90, width: 520, height: 3,
        background: '#33434D', overflow: 'hidden'}}>
        <div style={{height: '100%', width: (Math.min(100, frame/239*100)) + '%',
          background: '#00D2A0'}} />
      </div>
    </AbsoluteFill>
  );
};