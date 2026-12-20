import React from 'react';
import {AbsoluteFill, Img, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig, delayRender, continueRender, Easing} from 'remotion';

const OR = '#C9A227', ORC = '#E3C766', NOIR = '#14110F';

export const useFonts = () => {
  const [h] = React.useState(() => delayRender('fonts'));
  React.useEffect(() => {
    const f9 = new FontFace('Montserrat', `url(${staticFile('m900.woff2')})`, {weight: '900'});
    const f7 = new FontFace('Montserrat', `url(${staticFile('m700.woff2')})`, {weight: '700'});
    Promise.all([f9.load(), f7.load()]).then((fs) => { fs.forEach((f) => (document.fonts as any).add(f)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};

const Bolt: React.FC<{frame: number}> = ({frame}) => {
  // éclair doré qui claque à 1,0 s puis vacille
  const flash = interpolate(frame, [26, 28, 34, 44], [0, 1, 0.35, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const flick = frame > 44 && frame < 150 ? 0.08 + 0.06 * Math.sin(frame * 0.9) : 0;
  return <AbsoluteFill style={{background: '#fff', opacity: flash * 0.85 + flick * 0.0, mixBlendMode: 'screen'}} />;
};

export const Title: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  // fond : fondu d'entrée + zoom lent
  const bgOpacity = interpolate(frame, [0, 24], [0, 1], {extrapolateRight: 'clamp'});
  const zoom = interpolate(frame, [0, 195], [1.14, 1.0], {easing: Easing.out(Easing.cubic)});
  const dim = interpolate(frame, [30, 70, 180, 195], [0, 0.45, 0.45, 0.6], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

  // titre
  const s1 = spring({frame: frame - 40, fps, config: {damping: 11, stiffness: 140, mass: 0.7}});
  const s2 = spring({frame: frame - 48, fps, config: {damping: 11, stiffness: 140, mass: 0.7}});
  const impact = interpolate(frame, [40, 46, 56], [0, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const shakeX = Math.sin(frame * 3.1) * 9 * impact;
  const shakeY = Math.cos(frame * 2.7) * 7 * impact;

  const kick = interpolate(frame, [30, 50], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const sub = interpolate(frame, [84, 108], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const subY = interpolate(frame, [84, 108], [24, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const ready = interpolate(frame, [138, 156], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const readyPulse = 1 + 0.04 * Math.sin(frame * 0.35);
  const titleOut = 1;

  // particules dorées
  const parts = Array.from({length: 46}, (_, i) => {
    const x0 = random('x' + i) * 1280;
    const speed = 30 + random('s' + i) * 90;
    const delay = random('d' + i) * 90;
    const y = 760 - (((frame - delay) * speed) / fps) % 860;
    const size = 3 + random('z' + i) * 6;
    const op = interpolate(frame, [20, 50], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) * (0.25 + random('o' + i) * 0.6);
    return <div key={i} style={{position: 'absolute', left: x0 + Math.sin(frame * 0.05 + i) * 18, top: y, width: size, height: size, borderRadius: '50%', background: i % 3 ? ORC : OR, opacity: op, boxShadow: `0 0 ${size * 3}px ${ORC}`}} />;
  });

  const bigStyle: React.CSSProperties = {fontFamily: 'Montserrat', fontWeight: 900, fontSize: 168, lineHeight: 1, letterSpacing: '0.02em', textShadow: '0 8px 30px rgba(0,0,0,.85)'};

  return (
    <AbsoluteFill style={{background: NOIR, overflow: 'hidden'}}>
      <AbsoluteFill style={{opacity: bgOpacity, transform: `scale(${zoom}) translate(${shakeX * 0.5}px, ${shakeY * 0.5}px)`}}>
        <Img src={staticFile('intro.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: `radial-gradient(ellipse at center, rgba(20,17,15,${dim * 0.9}) 0%, rgba(20,17,15,${dim * 0.6}) 60%, rgba(20,17,15,${Math.min(1, dim + 0.2)}) 100%)`}} />
      {parts}
      <Bolt frame={frame} />

      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', opacity: titleOut, transform: `translate(${shakeX}px, ${shakeY}px)`}}>
        <div style={{fontFamily: 'Montserrat', fontWeight: 700, color: ORC, letterSpacing: '0.32em', fontSize: 26, textTransform: 'uppercase', opacity: kick, transform: `translateY(${(1 - kick) * -20}px)`, marginBottom: 14, textShadow: '0 3px 12px #000'}}>
          CS Métiers du Bar · Module 3
        </div>
        <div style={{display: 'flex', gap: 34}}>
          <div style={{...bigStyle, color: '#fff', transform: `translateX(${(1 - s1) * -900}px) rotate(${(1 - s1) * -8}deg)`, opacity: Math.min(1, s1 * 2)}}>LAST</div>
          <div style={{...bigStyle, color: OR, transform: `translateX(${(1 - s2) * 900}px) rotate(${(1 - s2) * 8}deg)`, opacity: Math.min(1, s2 * 2), textShadow: `0 8px 30px rgba(0,0,0,.85), 0 0 40px rgba(201,162,39,${0.35 + impact * 0.5})`}}>CALL</div>
        </div>
        <div style={{fontFamily: 'Montserrat', fontWeight: 900, color: ORC, fontSize: 46, marginTop: 18, opacity: sub, transform: `translateY(${subY}px)`, textShadow: '0 4px 16px #000'}}>
          La vodka, du grain au verre
        </div>
        <div style={{marginTop: 38, opacity: ready, transform: `scale(${readyPulse})`, fontFamily: 'Montserrat', fontWeight: 900, fontSize: 32, color: NOIR, background: OR, padding: '10px 46px', borderRadius: 999}}>
          Service !
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
