import React from 'react';
import {AbsoluteFill, Easing, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';

const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const Eyebrow: React.FC<{children: React.ReactNode; color?: string}> = ({children, color = '#C8F078'}) => (
  <div style={{fontSize: 18, fontWeight: 700, letterSpacing: 5, color, textTransform: 'uppercase'}}>{children}</div>
);

const Architecture: React.FC<{progress: number}> = ({progress}) => {
  const rise = interpolate(progress, [0, 1], [180, 0]);
  const glow = interpolate(progress, [0, 1], [0.12, 0.8]);
  return (
    <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', perspective: 1400}}>
      <div style={{position: 'absolute', width: 820, height: 820, borderRadius: '50%', background: 'radial-gradient(circle, rgba(200,240,120,.23), transparent 68%)', opacity: glow}} />
      <div style={{position: 'absolute', width: 720, height: 900, transform: 'translateY(' + rise + 'px) rotateY(-13deg) rotateX(3deg)', transformStyle: 'preserve-3d'}}>
        <div style={{position: 'absolute', inset: '4% 10% 0 18%', background: 'linear-gradient(120deg,#d9dfd7 0%,#929f9a 48%,#465653 100%)', clipPath: 'polygon(16% 0,100% 10%,100% 100%,0 100%,0 12%)', boxShadow: '40px 40px 100px #0009'}} />
        <div style={{position: 'absolute', top: '9%', left: '24%', width: '62%', height: '76%', background: 'linear-gradient(90deg,#182c2b,#3e5b54 48%,#172725)', clipPath: 'polygon(0 0,100% 8%,100% 100%,0 100%)', display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gridTemplateRows: 'repeat(4,1fr)', gap: 12, padding: 18, boxSizing: 'border-box'}}>
          {Array.from({length: 12}, (_, i) => <div key={i} style={{background: i % 4 === 0 ? 'linear-gradient(135deg,#d9e6d2,#829c89)' : 'linear-gradient(135deg,#a8c4b2,#526d65)', opacity: 0.76, boxShadow: 'inset 0 0 24px #fff5'}} />)}
        </div>
        <div style={{position: 'absolute', left: '8%', top: '18%', width: '20%', height: '76%', background: 'linear-gradient(90deg,#253a36,#71847a)', clipPath: 'polygon(35% 0,100% 8%,100% 100%,0 100%,0 12%)'}} />
        <div style={{position: 'absolute', left: '2%', right: '4%', bottom: '0%', height: 18, background: '#c8f078', filter: 'blur(1px)', opacity: .85}} />
        <div style={{position: 'absolute', right: '3%', top: '3%', width: 120, height: 600, background: 'linear-gradient(90deg,transparent,#fff2,transparent)', transform: 'skewX(-18deg)', opacity: .5}} />
      </div>
      <div style={{position: 'absolute', bottom: 190, left: 90, right: 90, height: 1, background: 'linear-gradient(90deg,transparent,#c8f078,transparent)', opacity: .8}} />
    </div>
  );
};

export const RealEstateFilm: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const entrance = spring({frame, fps, config: {damping: 18, stiffness: 90}});
  const sceneOne = interpolate(frame, [0, 18, 102, 132], [0, 1, 1, 0], clamp);
  const sceneTwo = interpolate(frame, [108, 138, 306, 336], [0, 1, 1, 0], clamp);
  const sceneThree = interpolate(frame, [312, 342, 492, 522], [0, 1, 1, 0], clamp);
  const sceneFour = interpolate(frame, [498, 534, 659], [0, 1, 1], clamp);
  const camera = interpolate(frame, [120, 320], [1.12, 1], {easing: ease, ...clamp});
  const grainShift = (frame % 7) * 0.03;

  return (
    <AbsoluteFill style={{background: '#0B1113', color: '#F3F2EC', fontFamily: 'Arial, Helvetica, sans-serif', overflow: 'hidden'}}>
      <AbsoluteFill style={{opacity: .13, backgroundImage: 'linear-gradient(rgba(255,255,255,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.09) 1px,transparent 1px)', backgroundSize: '72px 72px'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 40%,#20352f 0%,#101a1b 44%,#080d10 100%)'}} />
      <AbsoluteFill style={{opacity: sceneOne, padding: '210px 88px', justifyContent: 'space-between'}}>
        <Eyebrow>Apresentação imobiliária · Creative Production</Eyebrow>
        <div style={{transform: 'translateY(' + (1 - entrance) * 80 + 'px)'}}>
          <div style={{fontSize: 28, color: '#AAB7AD', letterSpacing: 3, marginBottom: 30}}>UM IMÓVEL TEM MAIS A CONTAR.</div>
          <div style={{fontSize: 112, lineHeight: .91, letterSpacing: -7, fontWeight: 800, textTransform: 'uppercase'}}>A VISITA<br/><span style={{color: '#C8F078'}}>COMEÇA</span><br/>ANTES.</div>
          <div style={{width: 130, height: 5, background: '#C8F078', marginTop: 48, transform: 'scaleX(' + interpolate(frame, [28, 75], [0, 1], clamp) + ')', transformOrigin: 'left'}} />
        </div>
        <div style={{fontSize: 18, letterSpacing: 4, color: '#AAB7AD'}}>NÃO É SÓ MOSTRAR ESPAÇOS. É CRIAR INTERESSE.</div>
      </AbsoluteFill>
      <AbsoluteFill style={{opacity: sceneTwo, transform: 'scale(' + camera + ')'}}>
        <Architecture progress={interpolate(frame, [120, 210], [0, 1], clamp)} />
        <div style={{position: 'absolute', left: 88, right: 88, bottom: 205}}>
          <Eyebrow>O olhar percebe os detalhes</Eyebrow>
          <div style={{fontSize: 66, lineHeight: 1.02, fontWeight: 700, letterSpacing: -3, marginTop: 22}}>Luz. Volume.<br/>Possibilidade.</div>
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{opacity: sceneThree, padding: '190px 88px', justifyContent: 'center'}}>
        <Eyebrow>Uma boa apresentação conduz</Eyebrow>
        {[
          ['01', 'ATENÇÃO', 'Uma abertura que faz parar.'],
          ['02', 'DESEJO', 'Uma história que faz imaginar.'],
          ['03', 'AÇÃO', 'Um convite claro para conversar.'],
        ].map(([n, title, copy], i) => {
          const p = spring({frame: Math.max(0, frame - (342 + i * 35)), fps, config: {damping: 18, stiffness: 100}});
          return (
            <div key={n} style={{display: 'grid', gridTemplateColumns: '74px 1fr', gap: 20, alignItems: 'start', padding: '34px 0', borderBottom: '1px solid #52625a', opacity: p, transform: 'translateX(' + ((1 - p) * 90) + 'px)'}}>
              <div style={{fontSize: 22, color: '#C8F078', letterSpacing: 2}}>{n}</div>
              <div><div style={{fontSize: 58, fontWeight: 800, letterSpacing: -3}}>{title}</div><div style={{fontSize: 23, color: '#AAB7AD', marginTop: 8}}>{copy}</div></div>
            </div>
          );
        })}
      </AbsoluteFill>
      <AbsoluteFill style={{opacity: sceneFour, padding: '190px 88px', justifyContent: 'space-between'}}>
        <div>
          <Eyebrow>Creative Production</Eyebrow>
          <div style={{fontSize: 82, lineHeight: .98, letterSpacing: -5, fontWeight: 800, marginTop: 40}}>SEU IMÓVEL.<br/><span style={{color: '#C8F078'}}>MELHOR</span><br/>APRESENTADO.</div>
          <div style={{fontSize: 25, color: '#B8C4BC', lineHeight: 1.5, marginTop: 34, maxWidth: 760}}>Vídeos verticais com roteiro, direção visual e motion design para corretores e imobiliárias.</div>
        </div>
        <div>
          <div style={{display: 'inline-block', background: '#C8F078', color: '#0B1113', padding: '22px 30px', fontSize: 25, fontWeight: 800, letterSpacing: 1}}>PEÇA SEU VÍDEO ↗</div>
          <div style={{fontSize: 17, color: '#AAB7AD', letterSpacing: 3, marginTop: 28}}>LINK NA BIO · BRIEFING SEM COMPROMISSO</div>
        </div>
      </AbsoluteFill>
      <div style={{position: 'absolute', top: 0, bottom: 0, left: 0, width: 8, background: '#C8F078', transform: 'scaleY(' + interpolate(frame, [0, 659], [0, 1], clamp) + ')', transformOrigin: 'top', opacity: .85}} />
      <div style={{position: 'absolute', bottom: 60, left: 88, right: 88, display: 'flex', justifyContent: 'space-between', fontSize: 13, color: '#829087', letterSpacing: 3, opacity: interpolate(frame, [20, 45, 620, 659], [0, .7, .7, 0], clamp)}}>
        <span>FILMES PARA NEGÓCIOS</span><span>CP / 01</span>
      </div>
      <AbsoluteFill style={{pointerEvents: 'none', opacity: .06 + grainShift, backgroundImage: 'repeating-linear-gradient(0deg,transparent 0px,rgba(255,255,255,.12) 1px,transparent 2px,transparent 5px)', mixBlendMode: 'screen'}} />
      <AbsoluteFill style={{pointerEvents: 'none', background: 'linear-gradient(180deg,rgba(0,0,0,.28),transparent 24%,transparent 72%,rgba(0,0,0,.48))'}} />
    </AbsoluteFill>
  );
};
