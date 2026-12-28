import React from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, interpolate, random, staticFile, useCurrentFrame} from 'remotion';
import {loadFont as loadAnton} from '@remotion/google-fonts/Anton';
import {loadFont as loadMono} from '@remotion/google-fonts/IBMPlexMono';
import {clamp} from '../theme';
import {Hit, heavy, url, when, type Timed} from './DocSets';

/**
 * The "case" look ("look": "case" in the spec): a cold, dark investigation. All footage gets one teal grade; red is only for the threat.
 *   {kind: "face", name?, label?, stolen?, src?}   a faceless figure (never a real person's face) or a clip, scanned by a mesh and tracking corners
 *   {kind: "dossier", src | nobody, card: [[label, value, on?], ...], box?: {x, y, w, h}}  tracking corners on a person, a file card filling in on the voice
 *   {kind: "call", people: [names], soundOn?, popup?: {title, button, on, clickOn}, recOn?}  a video call going wrong
 *   {kind: "ring", name, sub}                      a phone with an incoming call
 *   {kind: "wall", label?}                         one webcam picture becomes a wall of hundreds
 *   {kind: "file", head, rows: [[label, value, on?]], stamp, stampOn}   case notes on a desk; the stamp slams on its word
 *   {kind: "bars", title, source, rows: [[name, number]], unit, on?: []}   real numbers as glowing bars on a dark screen
 *   {kind: "article", source, date, text, mark, markOn?}   a real article; the camera slides along the marked words
 */
export const punch = loadAnton('normal', {weights: ['400'], subsets: ['latin']}).fontFamily;
export const mono = loadMono('normal', {weights: ['400', '600'], subsets: ['latin']}).fontFamily;
type P = {s: any; frames: number; words: Timed; from: number};
const HOT = '#ff2b3d';
const ICE = '#a9dbe0';
const ease = Easing.out(Easing.cubic);
const DARK = 'radial-gradient(1000px 1300px at 50% 38%, #12353b, #061317 62%, #020608)';

/** One cold grade for every clip, so footage from many places looks like one film. */
export const Cold: React.FC<{children: React.ReactNode; look?: string}> = ({children, look}) => {
  const f = useCurrentFrame();
  const night = look === 'night';
  return (
    <AbsoluteFill style={{isolation: 'isolate', backgroundColor: '#000'}}>
      <AbsoluteFill style={{filter: night ? 'grayscale(1) contrast(1.5) brightness(1.05)' : 'saturate(0.45) contrast(1.28) brightness(0.72)'}}>{children}</AbsoluteFill>
      <AbsoluteFill style={{backgroundColor: night ? '#27c46a' : '#2a7f8c', mixBlendMode: night ? 'multiply' : 'soft-light', opacity: night ? 1 : 0.75}} />
      {night ? null : <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(3,22,28,0.55), rgba(3,22,28,0.05) 45%, rgba(2,12,16,0.7))'}} />}
      {night ? (
        <>
          <AbsoluteFill style={{background: `repeating-linear-gradient(0deg, rgba(0,0,0,0.28) 0 3px, transparent 3px 7px)`, transform: `translateY(${f % 7}px)`}} />
          <Corners x={540} y={860} w={420 - Math.min(f, 20) * 5} h={420 - Math.min(f, 20) * 5} color="#d7ffe4" />
        </>
      ) : null}
    </AbsoluteFill>
  );
};

/** Four thin corners that lock on to something. */
const Corners: React.FC<{x: number; y: number; w: number; h: number; color?: string; at?: number}> = ({x, y, w, h, color = HOT, at = 0}) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [at, at + 9], [0, 1], {...clamp, easing: ease});
  const g = (1 - p) * 160, L = 46;
  const x0 = x - w / 2 - g, y0 = y - h / 2 - g, x1 = x + w / 2 + g, y1 = y + h / 2 + g;
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, opacity: p}} fill="none" stroke={color} strokeWidth={5}>
      <path d={`M${x0} ${y0 + L}V${y0}H${x0 + L} M${x1 - L} ${y0}H${x1}V${y0 + L} M${x1} ${y1 - L}V${y1}H${x1 - L} M${x0 + L} ${y1}H${x0}V${y1 - L}`} />
      <path d={`M${x0 - 60} ${y}H${x0 - 14} M${x1 + 14} ${y}H${x1 + 60}`} strokeWidth={2} opacity={0.7} />
    </svg>
  );
};

/** A person as a dark shape with light on the edge: used whenever we do not have (and must not fake) the real person's picture. */
export const Figure: React.FC<{seed?: number; talk?: boolean; mesh?: number; hot?: boolean; still?: boolean; wide?: boolean}> = ({seed = 1, talk, mesh = 0, hot, still, wide}) => {
  const f = useCurrentFrame();
  const r = (k: string) => random(`${seed}${k}`);
  const sway = still ? 0 : Math.sin(f / 17 + seed) * 7, nod = still ? 0 : Math.sin(f / 11 + seed * 2) * (talk ? 6 : 3);
  const hair = Math.floor(r('h') * 4), hue = 178 + r('u') * 34, id = `fg${seed}`;
  const pts: [number, number][] = [];
  for (let a = 0; a < 7; a++) for (let b = 0; b < 6; b++) {
    const v = -1 + (a / 6) * 2, w = Math.sqrt(Math.max(0, 1 - v * v * 0.86));
    pts.push([200 + (-1 + (b / 5) * 2) * w * 62 * (v > 0.4 ? 1 - (v - 0.4) * 0.45 : 1), 172 + v * 86]);
  }
  return (
    <svg viewBox={wide ? '-190 36 780 382' : '0 0 400 480'} preserveAspectRatio="xMidYMid slice" style={{width: '100%', height: '100%', display: 'block'}}>
      <defs>
        <radialGradient id={`${id}b`} cx={`${20 + r('x') * 60}%`} cy="28%" r="85%"><stop offset="0" stopColor={hot ? '#5a0d18' : `hsl(${hue} 42% 34%)`} /><stop offset="1" stopColor={hot ? '#120205' : `hsl(${hue} 60% 6%)`} /></radialGradient>
        <linearGradient id={`${id}e`} x1="0" x2="1"><stop offset="0" stopColor={hot ? '#ff5a68' : '#bff0f2'} /><stop offset="0.22" stopColor="#11262a" /><stop offset="0.8" stopColor="#0a171a" /><stop offset="1" stopColor={hot ? '#c21f32' : '#5b9aa2'} /></linearGradient>
        <filter id={`${id}f`}><feGaussianBlur stdDeviation="9" /></filter>
      </defs>
      <rect x="-200" width="800" height="480" fill={`url(#${id}b)`} />
      <g filter={`url(#${id}f)`} opacity="0.55"><rect x={r('a') * 260} y="30" width="90" height="150" fill={hot ? '#ff4a5b' : '#9fd7dc'} opacity="0.35" /><rect x={r('c') * 300} y="210" width="120" height="16" fill="#e7c48a" opacity="0.5" /></g>
      <g transform={`translate(${sway} ${nod * 0.5})`}>
        <path d="M40 480 C46 356 116 322 164 306 L236 306 C284 322 354 356 360 480 Z" fill="#071013" stroke={`url(#${id}e)`} strokeWidth="5" />
        <g transform={`rotate(${sway * 0.35} 200 300) translate(0 ${nod})`}>
          <path d="M168 238 L166 312 Q200 338 234 312 L232 238 Z" fill="#0a1518" />
          <path d="M136 160 C136 96 164 74 200 74 C236 74 264 96 264 160 C264 206 246 246 200 262 C154 246 136 206 136 160 Z" fill={`url(#${id}e)`} />
          <path d="M143 162 C143 104 168 82 200 82 C232 82 257 104 257 162 C257 204 240 240 200 254 C160 240 143 204 143 162 Z" fill="#0c191c" />
          {hair === 0 ? <path d="M134 158 C124 74 170 56 206 58 C254 58 276 96 266 158 C254 122 236 108 200 110 C162 108 146 124 134 158 Z" fill="#04090b" />
            : hair === 1 ? <path d="M130 250 C112 90 156 52 200 54 C248 52 290 90 270 250 C262 170 254 116 200 112 C148 116 140 170 130 250 Z" fill="#04090b" />
            : hair === 2 ? <path d="M138 140 C138 84 166 66 200 66 C236 66 262 84 262 140 C240 104 160 104 138 140 Z" fill="#04090b" />
            : <path d="M126 146 C120 104 146 48 200 50 C254 48 280 104 274 146 C262 100 244 104 200 98 C156 104 138 100 126 146 Z" fill="#04090b" />}
          {mesh > 0 ? (
            <g stroke={HOT} fill={HOT} strokeWidth="1.1">
              {pts.map(([x, y], k) => {
                const on = interpolate(mesh * 48 - k, [0, 6], [0, 1], clamp);
                return <g key={k} opacity={on}>{k % 6 < 5 ? <line x1={x} y1={y} x2={pts[k + 1][0]} y2={pts[k + 1][1]} opacity="0.5" /> : null}{k < 36 ? <line x1={x} y1={y} x2={pts[k + 6][0]} y2={pts[k + 6][1]} opacity="0.5" /> : null}{k < 36 && k % 6 < 5 ? <line x1={x} y1={y} x2={pts[k + 7][0]} y2={pts[k + 7][1]} opacity="0.28" /> : null}<circle cx={x} cy={y} r="2.5" /></g>;
              })}
            </g>
          ) : null}
        </g>
      </g>
    </svg>
  );
};

const Clip: React.FC<{s: any; frames: number}> = ({s, frames}) => {
  const f = useCurrentFrame();
  const st: React.CSSProperties = {width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.focus ?? '50% 40%', transform: `scale(${1.05 + (f / Math.max(1, frames)) * 0.12})`};
  return /\.(mp4|webm)$/.test(s.src) ? <OffthreadVideo src={url(s.src)} muted startFrom={Math.round((s.start ?? 0) * 30)} style={st} /> : <Img src={url(s.src)} style={st} />;
};

const Rec: React.FC<{f: number; size?: number}> = ({f, size = 34}) => (
  <div style={{display: 'flex', alignItems: 'center', gap: size * 0.4, fontFamily: mono, fontWeight: 600, fontSize: size, color: '#fff'}}>
    <div style={{width: size * 0.7, height: size * 0.7, borderRadius: size, background: HOT, opacity: f % 24 < 15 ? 1 : 0.2, boxShadow: `0 0 ${size}px ${HOT}`}} />REC</div>
);

const Face: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const at = s.instant ? -40 : when(words, from, s.stolenOn, 0);
  const mesh = interpolate(f, [at, at + 24], [0, 1], clamp);
  const line = 420 + ((f * 13) % 780);
  const drop = s.drop ?? 0;   // moves the figure down to leave room for big words above it
  return (
    <AbsoluteFill style={{background: DARK}}>
    <AbsoluteFill style={{transform: drop ? `translateY(${drop}px)` : undefined}}>
      <AbsoluteFill style={{transform: `scale(${1.02 + (drop / 1920) * 2.4 + (f / Math.max(1, frames)) * (s.drift ?? 0.05)})`, transformOrigin: '50% 60%'}}>
        {s.src ? <Cold><Clip s={s} frames={frames} /></Cold> : <Figure seed={s.seed ?? 7} talk mesh={mesh} hot={s.hot && f >= at} />}
      </AbsoluteFill>
      {mesh > 0 ? <div style={{position: 'absolute', left: 150, right: 150, top: line, height: 5, background: HOT, boxShadow: `0 0 50px 8px ${HOT}`, opacity: 0.75}} /> : null}
      <Corners x={540} y={s.boxY ?? 760} w={680} h={860} at={Math.min(at, 0)} />
      <div style={{position: 'absolute', left: 232, top: s.hot ? 1100 : 352}}><Rec f={f} size={38} /></div>
      {s.label ? <div style={{position: 'absolute', right: 232, top: s.hot ? 1102 : 354, fontFamily: mono, fontSize: 34, color: '#ffd9dd'}}>{s.label}</div> : null}
    </AbsoluteFill>
      {s.instant ? null : <Hit at={Math.max(0, at)} sfx="glitch" v={0.35} />}
    </AbsoluteFill>
  );
};

const Dossier: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const b = s.box ?? {x: 50, y: 40, w: 44, h: 26};
  const rows: any[] = s.card ?? [];
  const p = interpolate(f, [5, 14], [0, 1], {...clamp, easing: ease});
  return (
    <AbsoluteFill style={{background: DARK}}>
      {s.nobody ? <div style={{position: 'absolute', inset: 0, transform: `scale(${1.18 + (f / Math.max(1, frames)) * 0.07}) translateY(100px)`}}><Figure seed={s.seed ?? 7} /></div> : <Cold><Clip s={s} frames={frames} /></Cold>}
      <Corners x={b.x * 10.8} y={b.y * 19.2} w={b.w * 10.8} h={b.h * 19.2} at={2} />
      <div style={{position: 'absolute', right: 70, top: s.cardTop ?? 1130, width: 640, background: 'rgba(3,10,13,0.88)', border: `3px solid ${HOT}`, fontFamily: mono, color: '#e9f6f7', clipPath: `inset(0 0 ${(1 - p) * 100}% 0)`, boxShadow: '0 0 60px rgba(255,43,61,0.25)'}}>
        <div style={{background: HOT, color: '#fff', fontWeight: 600, fontSize: 32, padding: '10px 22px', display: 'flex', justifyContent: 'space-between'}}><span>{s.cardTitle ?? 'FILE'}</span><span>{f % 20 < 12 ? '\u25cf' : ''}</span></div>
        {rows.map(([a, v, on], k) => {
          const t = when(words, from, on, 10 + k * 9);
          const n = Math.floor(interpolate(f, [t, t + v.length * 0.7], [0, v.length], clamp));
          return <div key={k} style={{display: 'flex', padding: '13px 22px', fontSize: 38, borderTop: k ? '1px solid rgba(169,219,224,0.2)' : 0}}><span style={{width: 210, color: ICE, opacity: 0.7}}>{a}</span><span style={{fontWeight: 600}}>{v.slice(0, n)}{n < v.length && f >= t ? '\u2588' : ''}</span></div>;
        })}
      </div>
      <Hit at={5} sfx="typing" v={0.45} />
    </AbsoluteFill>
  );
};

const Call: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const people: string[] = s.people ?? ['You', 'Contact'];
  const mute = s.soundOn ? when(words, from, s.soundOn, 10) : s.muted ? -20 : 9999;
  const pop = s.popup ? when(words, from, s.popup.on, 4) : 9999;
  const click = s.popup && s.popup.clickOn !== 'never' ? when(words, from, s.popup.clickOn, pop + 18) : 9999;
  const rec = s.recOn ? when(words, from, s.recOn, 8) : 9999;
  const bad = f >= Math.min(rec, click + 5);
  const pp = interpolate(f, [pop, pop + 6], [0, 1], {...clamp, easing: ease});
  const cur = interpolate(f, [pop + 2, Math.max(pop + 6, Math.min(click, pop + 40) - 1)], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const g = f / Math.max(1, frames);
  const shake = f >= click && f < click + 8 ? (random(`k${f}`) - 0.5) * 34 : 0;
  return (
    <AbsoluteFill style={{background: bad ? 'radial-gradient(1000px 1300px at 50% 45%, #4b0c16, #100205)' : DARK, perspective: 1700}}>
      <div style={{position: 'absolute', left: 62, right: 62, top: s.top ?? 580, height: 1130, borderRadius: 34, overflow: 'hidden', background: '#0a1114', border: '2px solid rgba(169,219,224,0.35)', boxShadow: `0 50px 140px #000, 0 0 120px ${bad ? 'rgba(255,43,61,0.35)' : 'rgba(80,190,205,0.25)'}`,
        transform: `translateX(${shake}px) rotateY(${6 - g * 9}deg) rotateX(3deg) scale(${1 + g * 0.06})`}}>
        <div style={{height: 74, display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 30px', fontFamily: heavy, fontWeight: 500, fontSize: 32, color: ICE}}><span>Video call</span><span style={{fontFamily: mono}}>00:{String(12 + Math.floor(f / 30)).padStart(2, '0')}</span></div>
        {people.map((n, k) => (
          <div key={n} style={{position: 'absolute', left: 22, right: 22, top: 78 + k * 462, height: 450, borderRadius: 20, overflow: 'hidden', border: `4px solid ${bad && k === (s.victim ?? 0) ? HOT : 'transparent'}`}}>
            <Figure seed={s.seeds?.[k] ?? 7 + k * 4} wide talk={k === 1} mesh={bad && k === (s.victim ?? 0) ? interpolate(f, [Math.min(rec, click), Math.min(rec, click) + 20], [0, 1], clamp) : 0} />
            <div style={{position: 'absolute', left: 18, bottom: 16, background: 'rgba(0,0,0,0.65)', color: '#fff', fontFamily: heavy, fontWeight: 500, fontSize: 34, padding: '4px 18px', borderRadius: 10}}>{n}</div>
            {bad && k === (s.victim ?? 0) ? <div style={{position: 'absolute', right: 26, top: 20}}><Rec f={f} /></div> : null}
          </div>
        ))}
        <div style={{position: 'absolute', left: 0, right: 0, bottom: 14, display: 'flex', justifyContent: 'center', gap: 26}}>
          {[0, 1, 2].map((k) => <div key={k} style={{width: 74, height: 74, borderRadius: 40, background: k === 2 ? HOT : 'rgba(169,219,224,0.18)', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
            <svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="2.2" strokeLinecap="round">{k === 0 ? <path d="M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM5 11a7 7 0 0 0 14 0M12 18v3" /> : k === 1 ? <path d="M3 7h11v10H3zM14 11l6-3v8l-6-3" /> : <path d="M3 14c5-5 13-5 18 0l-3 3-3-2v-3c-2-1-4-1-6 0v3l-3 2z" />}</svg></div>)}
        </div>
      </div>
      {f >= mute && f < pop ? (
        <div style={{position: 'absolute', left: 250, right: 250, top: (s.top ?? 580) + 430, height: 250, borderRadius: 40, background: 'rgba(2,8,10,0.88)', border: `3px solid ${HOT}`, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${interpolate(f, [mute, mute + 6], [1.5, 1], clamp)})`}}>
          <svg width="170" height="170" viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d="M4 9v6h4l5 4V5L8 9z" fill="#fff" /><path d="M17 9l5 6M22 9l-5 6" stroke={HOT} strokeWidth="2.6" /></svg>
          <div style={{display: 'flex', gap: 12, marginLeft: 24}}>{[...Array(9)].map((_, k) => <div key={k} style={{width: 9, height: 9, borderRadius: 9, background: ICE, opacity: 0.6}} />)}</div>
        </div>
      ) : null}
      {pp > 0 ? (
        <div style={{position: 'absolute', left: 130, right: 130, top: (s.top ?? 580) + 380, borderRadius: 26, background: '#f4f7f7', boxShadow: '0 40px 120px #000', padding: '46px 50px', transform: `scale(${(0.7 + 0.3 * pp) * (f >= click && f < click + 4 ? 0.97 : 1)})`, opacity: pp, fontFamily: heavy, color: '#0c1518'}}>
          <div style={{fontWeight: 800, fontSize: 56, letterSpacing: '-0.03em'}}>{s.popup.title}</div>
          <div style={{height: 14, borderRadius: 9, background: '#d3dcdd', width: '86%', marginTop: 26}} /><div style={{height: 14, borderRadius: 9, background: '#d3dcdd', width: '62%', marginTop: 16}} />
          <div style={{marginTop: 40, background: f >= click ? HOT : '#1679ff', color: '#fff', textAlign: 'center', fontWeight: 800, fontSize: 54, padding: '20px 0', borderRadius: 18}}>{s.popup.button}</div>
          <svg width="92" height="92" viewBox="0 0 24 24" style={{position: 'absolute', left: 760 - cur * 350, top: 560 - cur * 245, filter: 'drop-shadow(0 8px 12px rgba(0,0,0,0.5))'}}><path d="M4 2l15 11-7 1 4 7-3 1.500-4-7-5 5z" fill="#fff" stroke="#000" strokeWidth="1.3" /></svg>
        </div>
      ) : null}
      {f >= click && f < click + 6 ? <AbsoluteFill style={{background: HOT, opacity: 0.55 - (f - click) * 0.09, mixBlendMode: 'screen'}} /> : null}
      {mute > 0 && mute < 999 ? <Hit at={mute} sfx="suck" v={0.5} /> : null}
      {click < 999 ? <><Hit at={click} sfx="tick" v={0.9} /><Hit at={click + 2} sfx="glitch" v={0.55} /></> : null}
      {rec > 0 && rec < 999 ? <Hit at={rec} sfx="boom" v={0.45} /> : null}
    </AbsoluteFill>
  );
};

const Ring: React.FC<P> = ({s, frames}) => {
  const f = useCurrentFrame();
  const g = f / Math.max(1, frames);
  const buzz = f % 30 < 16 ? Math.sin(f * 2.4) * 7 : 0;
  return (
    <AbsoluteFill style={{background: DARK}}>
      {s.src ? <div style={{position: 'absolute', inset: 0, filter: 'blur(14px)'}}><Cold><Clip s={s} frames={frames} /></Cold></div> : null}
      <div style={{position: 'absolute', left: 225, top: 660, width: 630, height: 1180, borderRadius: 96, background: '#05080a', border: '10px solid #2b3437', boxShadow: '0 70px 160px #000, 0 0 140px rgba(80,190,205,0.35), inset 0 0 0 5px #0d1214', overflow: 'hidden', transform: `translate(${buzz}px, 0) rotate(${-5 + buzz * 0.12}deg) scale(${1 + g * 0.08})`}}>
        <div style={{position: 'absolute', inset: 0, opacity: 0.85}}><Figure seed={s.seed ?? 7} talk mesh={s.mesh ? 1 : 0} hot={s.hot} /></div>
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.75), transparent 35%, transparent 55%, rgba(0,0,0,0.85))'}} />
        <div style={{position: 'absolute', top: 96, left: 0, right: 0, textAlign: 'center', fontFamily: heavy, color: '#fff'}}><div style={{fontWeight: 800, fontSize: 84, letterSpacing: '-0.04em'}}>{s.name}</div><div style={{fontWeight: 500, fontSize: 38, color: s.hot ? '#ff9aa4' : ICE}}>{s.sub}</div></div>
        <div style={{position: 'absolute', bottom: 110, left: 90, right: 90, display: 'flex', justifyContent: 'space-between'}}>
          {['#ff3b46', '#33c759'].map((c, k) => <div key={c} style={{width: 150, height: 150, borderRadius: 90, background: c, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: k ? `0 0 0 ${(f % 24) * 2.4}px rgba(51,199,89,${0.4 - (f % 24) * 0.016})` : undefined}}><svg width="80" height="80" viewBox="0 0 24 24" fill="#fff" style={{transform: `rotate(${k ? 0 : 135}deg)`}}><path d="M6.600 10.800a15 15 0 0 0 6.600 6.600l2.200-2.200a1 1 0 0 1 1-.25 11 11 0 0 0 3.600.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.500a1 1 0 0 1 1 1 11 11 0 0 0 .6 3.600 1 1 0 0 1-.25 1z" /></svg></div>)}
        </div>
      </div>
      <Hit at={0} sfx="heartbeat" v={0.7} />
    </AbsoluteFill>
  );
};

const Wall: React.FC<P> = ({s, frames}) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [0, Math.min(frames - 4, 46)], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const cols = 9, rows = 13, w = 216, h = 260, z = Math.exp(Math.log(4.6) * (1 - p) + Math.log(0.62) * p);
  return (
    <AbsoluteFill style={{backgroundColor: '#020506', overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 540, top: 900, transform: `scale(${z}) rotate(${(1 - p) * -3}deg)`}}>
        {[...Array(cols * rows)].map((_, k) => {
          const c = k % cols - 4, r = Math.floor(k / cols) - 6;
          if (Math.abs(c) * w * z > 780 || Math.abs(r) * h * z > 1230) return null;
          const hot = random(`w${k}${Math.floor(f / 7)}`) > 0.94;
          return (
            <div key={k} style={{position: 'absolute', left: c * w - w / 2, top: r * h - h / 2, width: w - 8, height: h - 8, overflow: 'hidden', background: '#000', outline: hot ? `3px solid ${HOT}` : undefined}}>
              <Figure seed={k + 3} still={z < 1.2} hot={hot} />
              <div style={{position: 'absolute', left: 10, top: 9, width: 11, height: 11, borderRadius: 9, background: HOT, opacity: (f + k * 5) % 24 < 14 ? 1 : 0.2}} />
            </div>
          );
        })}
      </div>
      <AbsoluteFill style={{background: 'radial-gradient(760px 1100px at 50% 47%, transparent 35%, rgba(0,0,0,0.85))'}} />
      <Hit at={0} sfx="whoosh" v={0.5} /><Hit at={14} sfx="shutter" v={0.5} /><Hit at={26} sfx="shutter" v={0.4} />
    </AbsoluteFill>
  );
};

const File: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const g = f / Math.max(1, frames);
  const at = when(words, from, s.stampOn, 12);
  const p = interpolate(f, [at - 3, at + 2], [0, 1], clamp);
  const jolt = f >= at && f < at + 7 ? (random(`j${f}`) - 0.5) * 22 : 0;
  return (
    <AbsoluteFill style={{background: 'radial-gradient(900px 1100px at 42% 22%, #7a4c22, #22130a 60%, #070403)', perspective: 1500}}>
      <div style={{position: 'absolute', left: 90, top: s.top ?? 470, width: 900, height: 1130, backgroundImage: `url(${staticFile('sets/paper.jpg')})`, boxShadow: '0 60px 120px rgba(0,0,0,0.85)', padding: '64px 66px', boxSizing: 'border-box', fontFamily: mono, color: '#1b1712',
        transform: `translate(${jolt}px, ${jolt / 2}px) rotateX(${16 - g * 7}deg) rotateZ(${-6 + g * 3}deg) scale(${1.02 + g * 0.09})`}}>
        <div style={{fontWeight: 600, fontSize: 44, borderBottom: '4px solid #1b1712', paddingBottom: 18}}>{s.head}</div>
        {(s.rows ?? []).map(([a, v, on]: any[], k: number) => {
          const t = when(words, from, on, 0);
          return <div key={k} style={{fontSize: 40, padding: '26px 0', borderBottom: '1px solid rgba(27,23,18,0.35)', display: 'flex'}}><span style={{width: 330, opacity: 0.6}}>{a}</span><span style={{fontWeight: 600, background: f < t || !v ? '#1b1712' : 'transparent', color: f < t ? 'transparent' : undefined, minWidth: 260, height: v ? undefined : 48}}>{v}</span></div>;
        })}
        {[0.95, 0.7, 0.85, 0.5].map((w, k) => <div key={k} style={{height: 26, width: `${w * 100}%`, background: k % 2 ? '#1b1712' : 'rgba(27,23,18,0.18)', marginTop: 30}} />)}
        <div style={{position: 'absolute', left: 60, right: 60, top: 470, textAlign: 'center', transform: `rotate(-11deg) scale(${3 - 2 * p})`, opacity: p}}>
          <span style={{display: 'inline-block', border: '13px solid #c3121f', borderRadius: 16, color: '#c3121f', fontFamily: punch, fontSize: Math.min(190, 1500 / String(s.stamp ?? '').length), lineHeight: 1.15, padding: '4px 30px', mixBlendMode: 'multiply'}}>{s.stamp}</span>
        </div>
      </div>
      <Hit at={Math.max(0, at - 1)} sfx="impact" v={0.75} />
    </AbsoluteFill>
  );
};

const Bars: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const rows: any[] = s.rows ?? [];
  const max = Math.max(...rows.map((r) => r[1]));
  const g = f / Math.max(1, frames);
  return (
    <AbsoluteFill style={{background: DARK, perspective: 1600}}>
      <div style={{position: 'absolute', left: 84, right: 84, top: s.top ?? 640, fontFamily: mono, color: '#e9f6f7', transform: `rotateY(${-6 + g * 8}deg) scale(${1 + g * 0.05})`}}>
        <div style={{fontSize: 36, color: ICE, borderBottom: '2px solid rgba(169,219,224,0.35)', paddingBottom: 18}}>{s.title}</div>
        {rows.map(([n, v, on], k) => {
          const t = when(words, from, on, 3 + k * 6);
          const p = interpolate(f, [t, t + 14], [0, 1], {...clamp, easing: ease});
          return (
            <div key={n} style={{marginTop: 34, opacity: 0.18 + 0.82 * Math.min(1, p * 4)}}>
              <div style={{display: 'flex', justifyContent: 'space-between', fontWeight: 600, fontSize: 54}}><span>{n}</span><span>{Math.round(v * p)}{s.unit ? ` ${s.unit}` : ''}</span></div>
              <div style={{height: 46, marginTop: 8, background: 'rgba(169,219,224,0.1)'}}><div style={{height: '100%', width: `${(v / max) * p * 100}%`, background: `linear-gradient(90deg, #7a0f1b, ${HOT})`, boxShadow: `0 0 34px rgba(255,43,61,0.6)`}} /></div>
              <Hit at={t} sfx="pop" v={0.35} />
            </div>
          );
        })}
        <div style={{fontSize: 30, color: ICE, opacity: 0.7, marginTop: 34}}>{s.source}</div>
      </div>
    </AbsoluteFill>
  );
};

const Article: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const g = f / Math.max(1, frames);
  const at = when(words, from, s.markOn, 6);
  const k = s.mark ? s.text.indexOf(s.mark) : -1;
  const [a, m, b] = k < 0 ? [s.text, '', ''] : [s.text.slice(0, k), s.mark, s.text.slice(k + s.mark.length)];
  const z = interpolate(f, [at, at + 16], [0.97, 1.05], {...clamp, easing: Easing.inOut(Easing.cubic)}) + g * 0.03;
  return (
    <AbsoluteFill style={{background: 'radial-gradient(800px 760px at 50% 50%, #fff, #cdd2d3 60%, #59646a)', overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 96, right: 96, top: 600, transform: `rotate(-1.5deg) scale(${z})`, fontFamily: heavy, color: '#101416', background: '#fff', boxShadow: '0 40px 120px rgba(0,0,0,0.35)'}}>
        <div style={{background: '#0c1113', color: '#fff', fontWeight: 800, fontSize: 44, padding: '20px 40px'}}>{s.source}</div>
        <div style={{padding: '40px 40px 60px'}}><div style={{fontSize: 32, opacity: 0.55, marginBottom: 18}}>{s.date}</div>
          <div style={{fontWeight: 800, fontSize: 74, lineHeight: 1.12, letterSpacing: '-0.035em'}}>{a}<span style={{backgroundImage: 'linear-gradient(#ffd60a, #ffd60a)', backgroundRepeat: 'no-repeat', backgroundSize: `${interpolate(f, [at, at + 12], [0, 100], clamp)}% 100%`, WebkitBoxDecorationBreak: 'clone', boxDecorationBreak: 'clone'}}>{m}</span>{b}</div></div>
      </div>
      <Hit at={at} sfx="scribble" v={0.5} />
    </AbsoluteFill>
  );
};

export const CASE: Record<string, React.FC<P>> = {face: Face, dossier: Dossier, call: Call, ring: Ring, wall: Wall, file: File, bars: Bars, article: Article};
