import React from 'react';
import {Composition, AbsoluteFill, Sequence, Audio, staticFile, interpolate, useCurrentFrame} from 'remotion';
import {Title, useFonts} from './Title';
import {Story, Demo, Door, Controls} from './Scenes';

const D = {title: 165, story: 420, demo: 0, door: 0, ctrl: 0};
const X = 12; // fondu enchaîné
const Fade: React.FC<{d: number; children: React.ReactNode; last?: boolean}> = ({d, children, last}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, X, d - X, d], [0, 1, 1, last ? 1 : 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity: o, background: '#14110F'}}>{children}</AbsoluteFill>;
};
export const Full: React.FC = () => {
  useFonts();
  let t = 0;
  const seq = (d: number, el: React.ReactNode, last = false) => { const from = t; t += d; return <Sequence from={from} durationInFrames={d}><Fade d={d} last={last}>{el}</Fade></Sequence>; };
  const total = D.title + D.story + D.demo + D.door + D.ctrl;
  return (
    <AbsoluteFill style={{background: '#14110F'}}>
      <Audio src={staticFile('music.mp3')} volume={(f) => interpolate(f, [0, 20, total - 45, total], [0, 0.9, 0.9, 0.0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
      {seq(D.title, <Title />)}
      {seq(D.story, <Story />, true)}
    </AbsoluteFill>
  );
};
export const Root: React.FC = () => (
  <Composition id="Full" component={Full} durationInFrames={D.title + D.story + D.demo + D.door + D.ctrl} fps={30} width={1280} height={720} />
);
