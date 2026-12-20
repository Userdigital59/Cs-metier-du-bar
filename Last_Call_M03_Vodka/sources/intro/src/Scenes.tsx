import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import META from './meta.json';

const OR = '#C9A227', ORC = '#E3C766', NOIR = '#14110F', ROUGE = '#8B2E2E', VERT = '#3E6B4F';
const M = META as unknown as Record<string, {w: number; h: number; ax: number}>;
const K = 1.3333; // échelle jeu (960) -> vidéo (1280)
const FEET = 620; // y des pieds du héros

const clampI = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ease = (f: number, a: number, b: number, from = 0, to = 1) => interpolate(f, [a, b], [from, to], {...clampI, easing: Easing.out(Easing.cubic)});

/* sprite : pieds en (x,y), ancre x du sprite, échelle jeu k */
export const Spr: React.FC<{k: string; x: number; y: number; sc: number; flip?: boolean; rot?: number; op?: number; sx?: number; sy?: number; glow?: boolean}> = ({k, x, y, sc, flip, rot = 0, op = 1, sx = 1, sy = 1, glow}) => {
  const m = M[k]; const s = sc * K;
  return (
    <div style={{position: 'absolute', left: x - m.ax * s, top: y - m.h * s, width: m.w * s, height: m.h * s, opacity: op, transformOrigin: `${m.ax * s}px ${m.h * s}px`, transform: `${rot ? `rotate(${rot}deg)` : ''} scale(${flip ? -sx : sx}, ${sy})`, filter: glow ? 'drop-shadow(0 0 18px #E3C766)' : undefined}}>
      <Img src={staticFile(k + '.png')} style={{width: '100%', height: '100%'}} />
    </div>
  );
};
const Shadow: React.FC<{x: number; y: number; rx: number}> = ({x, y, rx}) => <div style={{position: 'absolute', left: x - rx, top: y - 9, width: rx * 2, height: 22, borderRadius: '50%', background: 'rgba(0,0,0,.45)'}} />;

export const Street: React.FC<{scroll: number}> = ({scroll}) => {
  const fw = Math.round(1008 * 333 / 374), gw = Math.round(1008 * 213 / 247);
  const row = (img: string, w: number, h: number, top: number, off: number) => {
    const o = ((off % (2 * w)) + 2 * w) % (2 * w);
    return <div style={{position: 'absolute', left: -o, top, width: w * 6, height: h, display: 'flex'}}>
      {[0, 1, 2, 3, 4, 5].map((i) => <Img key={i} src={staticFile(img)} style={{width: w, height: h, transform: i % 2 ? 'scaleX(-1)' : undefined}} />)}
    </div>;
  };
  return (
    <AbsoluteFill style={{background: NOIR, overflow: 'hidden'}}>
      <Img src={staticFile('sky.webp')} style={{position: 'absolute', left: 0, top: 0, width: 1280, height: 720}} />
      {row('facades.webp', fw, 333, 523 - 333 + 6, scroll * 0.45)}
      {row('ground.webp', gw, 213, 507, scroll)}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(20,17,15,.55) 0%, rgba(20,17,15,0) 28%)'}} />
    </AbsoluteFill>
  );
};

const Bubble: React.FC<{x: number; y: number; text: string; op?: number}> = ({x, y, text, op = 1}) => (
  <div style={{position: 'absolute', left: x - 200, top: y, width: 400, opacity: op, transform: 'translateY(-100%)'}}>
    <div style={{background: 'rgba(20,17,15,.94)', border: `4px solid ${OR}`, borderRadius: 16, padding: '12px 18px', fontFamily: 'Montserrat', fontWeight: 700, fontSize: 25, lineHeight: 1.3, color: '#fff', textAlign: 'center'}}>{text}</div>
    <div style={{width: 0, height: 0, margin: '0 auto', borderLeft: '12px solid transparent', borderRight: '12px solid transparent', borderTop: `14px solid ${OR}`}} />
  </div>
);
const Chip: React.FC<{x: number; y: number; label: string; color: string; scale: number}> = ({x, y, label, color, scale}) => (
  <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${scale})`, background: color, color: '#fff', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 46, padding: '4px 28px', borderRadius: 14, border: '4px solid #fff', boxShadow: '0 6px 20px rgba(0,0,0,.6)'}}>{label}</div>
);
const Banner: React.FC<{text: string; sub?: string; ok: boolean; op: number}> = ({text, sub, ok, op}) => (
  <div style={{position: 'absolute', left: 120, top: 142, width: 1040, opacity: op, background: ok ? VERT : ROUGE, border: `4px solid ${OR}`, borderRadius: 16, padding: '14px 20px', textAlign: 'center', fontFamily: 'Montserrat', color: '#fff'}}>
    <div style={{fontWeight: 900, fontSize: 32}}>{text}</div>{sub && <div style={{fontWeight: 700, fontSize: 24, marginTop: 4}}>{sub}</div>}
  </div>
);
const Pop: React.FC<{x: number; y: number; t: string; f: number; at: number}> = ({x, y, t, f, at}) => {
  const p = interpolate(f, [at, at + 40], [0, 1], clampI);
  return <div style={{position: 'absolute', left: x, top: y - p * 60, transform: 'translateX(-50%)', opacity: p > 0 && p < 1 ? 1 - p * p : 0, fontFamily: 'Montserrat', fontWeight: 900, fontSize: 44, color: ORC, textShadow: '0 3px 10px #000'}}>{t}</div>;
};
const Caption: React.FC<{text: string; op: number; big?: boolean; y?: number}> = ({text, op, big, y = 588}) => (
  <div style={{position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center', opacity: op, transform: `translateY(${(1 - op) * 16}px)`}}>
    <span style={{display: 'inline-block', maxWidth: 1060, background: 'rgba(20,17,15,.88)', border: `3px solid ${OR}`, borderRadius: 18, padding: big ? '18px 36px' : '12px 30px', fontFamily: 'Montserrat', fontWeight: 900, fontSize: big ? 38 : 32, color: '#fff', lineHeight: 1.25}}>{text}</span>
  </div>
);
const Title2: React.FC<{kick: string; title: string; op: number}> = ({kick, title, op}) => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 36, textAlign: 'center', opacity: op}}>
    <div style={{fontFamily: 'Montserrat', fontWeight: 700, letterSpacing: '.3em', fontSize: 22, color: ORC, textTransform: 'uppercase', textShadow: '0 2px 8px #000'}}>{kick}</div>
    <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 60, color: '#fff', textShadow: '0 4px 16px #000'}}>{title}</div>
  </div>
);

/* ---------- Scène 1 : mise en situation (7 s = 210 images) ---------- */
export const Story: React.FC = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const hero = spring({frame: f - 10, fps, config: {damping: 14, stiffness: 90}});
  const hx = interpolate(hero, [0, 1], [-200, 300]);
  const walking = hero < 0.985;
  const ek = (f - 230);
  const ex = interpolate(f, [230, 420], [1450, 980], clampI);
  const c = (a: number, b: number) => interpolate(f, [a, a + 14, b - 14, b], [0, 1, 1, 0], clampI);
  const hk = walking ? (Math.floor(f / 7) % 2 ? 'p_walk2' : 'p_walk1') : 'p_guard';
  return (
    <AbsoluteFill>
      <Street scroll={f * 1.2} />
      <Title2 kick="Mise en situation" title="Ce soir, tu tiens le bar" op={ease(f, 4, 24)} />
      <Shadow x={hx} y={FEET} rx={46} />
      <Spr k={hk} x={hx} y={FEET - (walking ? Math.abs(Math.sin(f * 0.45)) * 7 : 0)} sc={0.395} />
      {ek > 0 && <><Shadow x={ex} y={FEET - 6} rx={40} /><Spr k={Math.floor(f / 6) % 2 ? 'e_walk2' : 'e_walk'} x={ex} y={FEET - 6 - Math.abs(Math.sin(f * 0.4)) * 8} sc={0.475} flip /></>}
      <Caption op={c(22, 135)} text="Vendredi, 22 h. Le bar « Last Call » ouvre ses portes." />
      <Caption op={c(139, 255)} text="Tu es le barman. Les clients te lancent des affirmations sur la vodka." />
      <Caption op={ease(f, 259, 275)} text="Certaines sont fausses. À toi de faire le tri !" />
    </AbsoluteFill>
  );
};

/* ---------- Scène 2 : comment jouer (8,5 s = 255 images) ---------- */
export const Demo: React.FC = () => {
  const f = useCurrentFrame();
  const scroll = f * 1.2;
  // héros : 0-95 garde x=300 ; punch à 92 ; ensuite marche vers l'ennemi 2
  const e1x = interpolate(f, [0, 90], [1250, 470], clampI);
  const hit1 = f >= 92;
  const e1ko = Math.max(0, f - 92);
  const e1X = hit1 ? 470 + e1ko * 18 : e1x;
  const e1Y = FEET - 6 - (hit1 ? Math.sin(Math.min(e1ko, 30) / 30 * Math.PI) * 90 : Math.abs(Math.sin(f * 0.4)) * 8);
  const punching = f >= 88 && f < 104;
  const e2x = interpolate(f, [100, 205], [1280, 700], clampI);
  const hx = f < 140 ? 300 : interpolate(f, [140, 205], [300, 640], {...clampI, easing: Easing.inOut(Easing.quad)});
  const moving = f >= 140 && f < 205;
  const absorb = f >= 205 ? Math.max(0.01, 1 - (f - 205) / 18) : 1;
  const hk = punching ? 'p_punch' : moving ? (Math.floor(f / 7) % 2 ? 'p_walk2' : 'p_walk1') : 'p_guard';
  const showB1 = f > 40 && f < 92, showB2 = f > 130 && f < 205;
  const chip = (a: number) => spring({frame: f - a, fps: 30, config: {damping: 9, stiffness: 160}});
  return (
    <AbsoluteFill>
      <Street scroll={scroll} />
      <Title2 kick="Comment jouer" title="Vrai ou faux ?" op={ease(f, 0, 16)} />
      <Shadow x={hx} y={FEET} rx={46} />
      <Spr k={hk} x={hx + (punching ? 0 : 0)} y={FEET - (moving ? Math.abs(Math.sin(f * 0.45)) * 7 : 0)} sc={0.395} />
      {/* ennemi 1 : FAUX */}
      {f < 135 && <><Shadow x={e1X} y={FEET - 6} rx={40} />
        <Spr k={hit1 ? 'e_ko' : (Math.floor(f / 6) % 2 ? 'e_walk2' : 'e_walk')} x={e1X} y={e1Y} sc={0.475} flip={!hit1} rot={hit1 ? e1ko * 14 : 0} op={hit1 ? Math.max(0, 1 - e1ko / 40) : 1} /></>}
      {showB1 && <Bubble x={Math.min(e1x, 900)} y={FEET - 150} text="Une vodka vieillit au minimum 3 ans en fût de bois." />}
      {f > 66 && f < 98 && <Chip x={Math.min(e1x, 900)} y={FEET - 330} label="FAUX" color={ROUGE} scale={chip(66)} />}
      {hit1 && <Banner ok text="Bien vu : c’était FAUX" sub="En règle générale, la vodka ne vieillit pas." op={interpolate(f, [100, 112, 150, 165], [0, 1, 1, 0], clampI)} />}
      <Pop x={520} y={FEET - 200} t="+100" f={f} at={96} />
      {/* ennemi 2 : VRAI */}
      {f >= 100 && f < 232 && <><Shadow x={e2x} y={FEET - 6} rx={40 * absorb} />
        <Spr k={Math.floor(f / 6) % 2 ? 'e_walk2' : 'e_walk'} x={e2x} y={FEET - 6 - Math.abs(Math.sin(f * 0.4)) * 8} sc={0.475 * absorb} flip glow={f >= 205} op={absorb} /></>}
      {showB2 && <Bubble x={Math.min(e2x, 960)} y={FEET - 150} text="La filtration utilise du charbon actif de bois et du quartz." />}
      {f > 150 && f < 205 && <Chip x={Math.min(e2x, 960)} y={FEET - 330} label="VRAI" color={VERT} scale={chip(150)} />}
      {f >= 205 && <Banner ok text="Validé : c’était VRAI" sub="Étape déterminante : elle fixe la pureté." op={interpolate(f, [208, 220, 250, 255], [0, 1, 1, 0], clampI)} />}
      <Pop x={700} y={FEET - 200} t="+100" f={f} at={205} />
      <Caption op={interpolate(f, [30, 46, 98, 108], [0, 1, 1, 0], clampI)} text="FAUX : frappe-le (Espace)" />
      <Caption op={interpolate(f, [128, 144, 212, 222], [0, 1, 1, 0], clampI)} text="VRAI : marche dessus" />
    </AbsoluteFill>
  );
};

/* ---------- Scène 3 : porte du bar et boss (6,3 s = 190 images) ---------- */
export const Door: React.FC = () => {
  const f = useCurrentFrame();
  const hx = interpolate(f, [30, 90], [250, 520], {...clampI, easing: Easing.inOut(Easing.quad)});
  const punching = f >= 98 && f < 114;
  const moving = f >= 30 && f < 90;
  const done = f >= 104;
  const hk = punching ? 'p_punch' : moving ? (Math.floor(f / 7) % 2 ? 'p_walk2' : 'p_walk1') : 'p_guard';
  const gl = [{x: 330, t: '35 % VA'}, {x: 573, t: '37,5 % VA'}, {x: 813, t: '45 % VA'}];
  return (
    <AbsoluteFill>
      <Street scroll={0} />
      <Title2 kick="Porte du bar et boss" title="Quiz éclair" op={ease(f, 0, 16)} />
      <Spr k="door" x={1130} y={FEET + 4} sc={0.52} />
      {gl.map((g, i) => {
        const op = ease(f, 14 + i * 8, 28 + i * 8);
        const ok = i === 1;
        return <div key={i} style={{opacity: op}}>
          <Shadow x={g.x} y={FEET} rx={46} />
          <Spr k={ok && done ? 'g_good' : 'g_neutral'} x={g.x} y={FEET} sc={0.5} />
          <div style={{position: 'absolute', left: g.x - 110, top: FEET - 160, width: 220, textAlign: 'center', background: ok && done ? OR : 'rgba(20,17,15,.94)', color: ok && done ? NOIR : '#fff', border: `3px solid ${ok && done ? '#fff' : OR}`, borderRadius: 12, padding: '8px 0', fontFamily: 'Montserrat', fontWeight: 700, fontSize: 25}}>{g.t}</div>
        </div>;
      })}
      <Banner ok={!done} text="Quel est le minimum légal d’alcool d’une vodka dans l’UE ?" op={ease(f, 22, 38)} sub={done ? undefined : undefined} />
      {done && <Banner ok text="Bonne réponse" sub="Minimum légal UE : 37,5 % VA." op={interpolate(f, [106, 118], [0, 1], clampI)} />}
      <Shadow x={hx} y={FEET} rx={46} />
      <Spr k={hk} x={hx} y={FEET - (moving ? Math.abs(Math.sin(f * 0.45)) * 7 : 0)} sc={0.395} />
      <Pop x={573} y={FEET - 240} t="+150" f={f} at={104} />
      <Caption op={ease(f, 120, 136)} text="Frappe le bon verre. Le boss, c’est pareil !" />
    </AbsoluteFill>
  );
};

/* ---------- Scène 4 : commandes et objectif (5,3 s = 160 images) ---------- */
const Key: React.FC<{children: React.ReactNode; w?: number; x: number; y: number; op: number}> = ({children, w = 84, x, y, op}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, height: 84, opacity: op, background: '#1f1a15', border: `4px solid ${OR}`, borderBottomWidth: 9, borderRadius: 14, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 38, color: ORC}}>{children}</div>
);
const Arrow: React.FC<{rot: number}> = ({rot}) => <svg width="38" height="38" viewBox="0 0 24 24" style={{transform: `rotate(${rot}deg)`}}><polygon points="12,3 21,20 3,20" fill={ORC} /></svg>;
export const Controls: React.FC = () => {
  const f = useCurrentFrame();
  const a = ease(f, 6, 24), b = ease(f, 40, 58), c = ease(f, 84, 104);
  const pulse = 0.5 + 0.5 * Math.sin(f * 0.3);
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at center, #2a2016 0%, ${NOIR} 75%)`}}>
      <Title2 kick="À toi de jouer" title="Les commandes" op={ease(f, 0, 14)} />
      <div style={{position: 'absolute', left: 150, top: 200, width: 460, textAlign: 'center', opacity: a}}>
        <div style={{position: 'relative', height: 190}}>
          <Key x={188} y={0} op={1}><Arrow rot={0} /></Key>
          <Key x={92} y={96} op={1}><Arrow rot={-90} /></Key><Key x={188} y={96} op={1}><Arrow rot={180} /></Key><Key x={284} y={96} op={1}><Arrow rot={90} /></Key>
        </div>
        <div style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 26, color: '#fff', marginTop: 6}}>ou Z Q S D</div>
        <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 36, color: ORC, marginTop: 6}}>Se déplacer</div>
      </div>
      <div style={{position: 'absolute', left: 690, top: 200, width: 460, textAlign: 'center', opacity: b}}>
        <div style={{position: 'relative', height: 190}}>
          <div style={{position: 'absolute', left: 30, top: 70, width: 400, height: 90, background: '#1f1a15', border: `4px solid ${OR}`, borderBottomWidth: 10, borderRadius: 16, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 38, color: ORC, boxShadow: `0 0 ${20 * pulse}px ${OR}`}}>ESPACE</div>
        </div>
        <div style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 26, color: '#fff', marginTop: 6}}>ou J</div>
        <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 36, color: ORC, marginTop: 6}}>Frapper</div>
      </div>
      <div style={{position: 'absolute', left: 140, right: 140, top: 430, textAlign: 'center', opacity: c, background: 'rgba(20,17,15,.88)', border: `3px solid ${OR}`, borderRadius: 18, padding: '22px 30px', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 38, color: '#fff', lineHeight: 1.3}}>
        Objectif : <span style={{color: ORC}}>50 % de bonnes réponses</span><br />
        <span style={{fontSize: 28, fontWeight: 700}}>et garde ta réputation au-dessus de zéro</span>
      </div>
    </AbsoluteFill>
  );
};
