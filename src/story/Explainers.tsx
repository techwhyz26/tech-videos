// Shots that explain: company logos, quote cards, many kinds of number displays and animated diagrams of
// the real mechanism (how a lock made of math works). Everything is a pure function of the frame.
import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont} from '@remotion/google-fonts/Kalam';
import type {Shot} from './types';

const {fontFamily: HAND} = loadFont('normal', {weights: ['400', '700'], subsets: ['latin']});
const W = 1920, H = 1080;
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const outC = Easing.out(Easing.cubic);
const pop = Easing.out(Easing.back(1.6));
const fmt = (n: number) => Math.round(n).toLocaleString('en-US');

type Pal = {bg1: string; bg2: string; accent: string; soft: string; text: string; dim: string};
const PAL: Record<string, Pal> = {
  amber: {bg1: '#3a2a12', bg2: '#140e06', accent: '#ffc247', soft: '#ffe3a3', text: '#fff6e2', dim: '#6b5426'},
  blue: {bg1: '#13284a', bg2: '#070d1a', accent: '#5fb4ff', soft: '#bfe0ff', text: '#eef6ff', dim: '#2b4a78'},
  coral: {bg1: '#46201f', bg2: '#160909', accent: '#ff7a66', soft: '#ffc6bc', text: '#fff0ed', dim: '#7a3a33'},
  violet: {bg1: '#2e1d4a', bg2: '#0e0818', accent: '#b98cff', soft: '#e0ccff', text: '#f6f0ff', dim: '#4d3777'},
  teal: {bg1: '#0f3a3a', bg2: '#051414', accent: '#4fe0c8', soft: '#b5f3e8', text: '#ecfffb', dim: '#215e58'},
  green: {bg1: '#1d3a24', bg2: '#0d1a10', accent: '#8fe27a', soft: '#cfe8c8', text: '#f0fff0', dim: '#2f6b3a'},
  red: {bg1: '#4a1414', bg2: '#170606', accent: '#ff5a5a', soft: '#ffb3b3', text: '#fff0f0', dim: '#7a2626'},
};
// number shots without a colour rotate through these, by style, so neighbours differ
const STYLE_COLOR: Record<string, string> = {odometer: 'blue', gauge: 'amber', coins: 'amber', bars: 'teal', stamp: 'coral',
  line: 'blue', compare: 'violet', dots: 'teal', clock: 'violet'};
const pal = (shot: Shot, fallback = 'blue') => PAL[shot.color ?? STYLE_COLOR[shot.style ?? ''] ?? fallback] ?? PAL.blue;

const Backdrop: React.FC<{p: Pal; children: React.ReactNode}> = ({p, children}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 38%, ${p.bg1} 0%, ${p.bg2} 75%)`}}>
      <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute', opacity: 0.18}}>
        {Array.from({length: 26}, (_, i) => (
          <circle key={i} cx={(i * 397) % W} cy={((i * 233) % H) - ((f * (0.4 + (i % 5) * 0.15)) % H) + H * 0.3}
            r={2 + (i % 3)} fill={p.soft} />
        ))}
      </svg>
      {children}
    </AbsoluteFill>
  );
};

const Title: React.FC<{text?: string; p: Pal; top?: number}> = ({text, p, top = 90}) => {
  const f = useCurrentFrame();
  if (!text) return null;
  const k = interpolate(f, [0, 10], [0, 1], {...clamp, easing: outC});
  return <div style={{position: 'absolute', top, left: 0, right: 0, textAlign: 'center', fontFamily: HAND, fontWeight: 700,
    fontSize: 64, color: p.accent, letterSpacing: 2, opacity: k, transform: `translateY(${(1 - k) * -20}px)`}}>{text}</div>;
};

const Sub: React.FC<{text?: string; p: Pal; bottom?: number}> = ({text, p, bottom = 80}) => {
  const f = useCurrentFrame();
  if (!text) return null;
  const k = interpolate(f, [14, 26], [0, 1], clamp);
  return <div style={{position: 'absolute', bottom, left: 120, right: 120, textAlign: 'center', fontFamily: HAND, fontSize: 50,
    color: p.text, opacity: k}}>{text}</div>;
};

// ---------------------------------------------------------------------------------------------------
// Numbers: nine looks, so a number never looks like the last one.

const useCount = (delay = 6, secs = 1.4) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  return interpolate(f, [delay, delay + fps * secs], [0, 1], {...clamp, easing: outC});
};

const Odometer: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const chars = fmt(shot.value ?? 0).split('');
  const digits = chars.filter((c) => /\d/.test(c)).length;
  const bw = Math.min(150, 1400 / Math.max(4, chars.length + 1)), bh = bw * 1.45;
  let di = 0;
  return (
    <div style={{position: 'absolute', top: 360, left: 0, right: 0, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: bw * 0.08}}>
      {shot.prefix && <div style={{fontFamily: HAND, fontWeight: 700, fontSize: bh * 0.75, color: p.accent, marginRight: 10}}>{shot.prefix}</div>}
      {chars.map((c, i) => {
        if (!/\d/.test(c)) return <div key={i} style={{fontFamily: HAND, fontWeight: 700, fontSize: bh * 0.7, color: p.soft, width: bw * 0.35, textAlign: 'center'}}>{c}</div>;
        const d = Number(c), idx = di++;
        const k = interpolate(f, [4 + idx * 3, 4 + idx * 3 + fps * (0.9 + (digits - idx) * 0.06)], [0, 1], {...clamp, easing: outC});
        const pos = (20 + d) * k;   // rolls two full turns, then lands on the digit
        return (
          <div key={i} style={{width: bw, height: bh, overflow: 'hidden', borderRadius: 14, background: 'linear-gradient(#0b0f18, #1c2433 50%, #0b0f18)',
            border: `4px solid ${p.dim}`, boxShadow: `0 10px 30px rgba(0,0,0,0.5), inset 0 0 18px rgba(0,0,0,0.8)`, position: 'relative'}}>
            <div style={{position: 'absolute', top: -(pos % 10) * bh, left: 0, right: 0}}>
              {Array.from({length: 11}, (_, j) => (
                <div key={j} style={{height: bh, lineHeight: `${bh}px`, textAlign: 'center', fontFamily: HAND, fontWeight: 700, fontSize: bh * 0.72, color: p.text}}>{j % 10}</div>
              ))}
            </div>
            <div style={{position: 'absolute', left: 0, right: 0, top: bh / 2 - 1, height: 2, background: 'rgba(0,0,0,0.5)'}} />
          </div>
        );
      })}
      {shot.suffix && <div style={{fontFamily: HAND, fontWeight: 700, fontSize: bh * 0.55, color: p.accent, marginLeft: 12}}>{shot.suffix}</div>}
    </div>
  );
};

const Gauge: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const k = useCount(6, 1.6);
  const max = shot.max ?? (shot.value ?? 1) * 1.25;
  const frac = Math.min(1, (shot.value ?? 0) / max) * k;
  const cx = 960, cy = 760, r = 400;
  const at = (a: number, rr = r) => [cx + rr * Math.cos(Math.PI * (1 - a)), cy - rr * Math.sin(Math.PI * (1 - a))];
  const [ex, ey] = at(frac);
  const [nx, ny] = at(frac, r - 70);
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
      <path d={`M ${cx - r} ${cy} A ${r} ${r} 0 0 1 ${cx + r} ${cy}`} fill="none" stroke={p.dim} strokeWidth={56} strokeLinecap="round" />
      {frac > 0.001 && <path d={`M ${cx - r} ${cy} A ${r} ${r} 0 0 1 ${ex} ${ey}`} fill="none" stroke={p.accent} strokeWidth={56} strokeLinecap="round" />}
      {Array.from({length: 11}, (_, i) => {
        const [x1, y1] = at(i / 10, r - 52), [x2, y2] = at(i / 10, r - 82);
        return <line key={i} x1={x1} y1={y1} x2={x2} y2={y2} stroke={p.soft} strokeWidth={i % 5 === 0 ? 7 : 3} opacity={0.7} />;
      })}
      <line x1={cx} y1={cy} x2={nx} y2={ny} stroke={p.text} strokeWidth={14} strokeLinecap="round" />
      <circle cx={cx} cy={cy} r={34} fill={p.accent} stroke={p.bg2} strokeWidth={8} />
      <text x={cx} y={cy + 150} textAnchor="middle" fontFamily={HAND} fontWeight={700} fontSize={130} fill={p.text}>
        {shot.prefix ?? ''}{fmt((shot.value ?? 0) * k)}{shot.suffix ?? ''}</text>
    </svg>
  );
};

const Coins: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const k = useCount(4, 1.5);
  const stacks = [7, 11, 15, 9, 13, 18];
  return (
    <>
      <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
        <defs>
          <linearGradient id="coinG" x1="0" x2="1"><stop offset="0" stopColor="#b8862b" /><stop offset="0.5" stopColor="#ffd45e" /><stop offset="1" stopColor="#a87520" /></linearGradient>
        </defs>
        {stacks.map((n, si) => {
          const shown = Math.floor(n * interpolate(f, [4 + si * 4, 30 + si * 4], [0, 1], {...clamp, easing: outC}));
          const x = 470 + si * 196;
          return (
            <g key={si}>
              <ellipse cx={x} cy={1000} rx={90} ry={20} fill="#000" opacity={0.35} />
              {Array.from({length: shown}, (_, j) => (
                <g key={j}>
                  <rect x={x - 78} y={980 - j * 26 - 22} width={156} height={24} fill="url(#coinG)" />
                  <ellipse cx={x} cy={980 - j * 26 - 22} rx={78} ry={17} fill="#ffe08a" stroke="#a87520" strokeWidth={3} />
                </g>
              ))}
            </g>
          );
        })}
      </svg>
      <div style={{position: 'absolute', top: 210, left: 0, right: 0, textAlign: 'center', fontFamily: HAND, fontWeight: 700,
        fontSize: 170, color: p.text, textShadow: `0 0 40px ${p.accent}55`}}>{shot.prefix ?? ''}{fmt((shot.value ?? 0) * k)}{shot.suffix ?? ''}</div>
    </>
  );
};

const Bars: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const k = useCount();
  const shown = `${shot.prefix ?? ''}${fmt(shot.value ?? 0)}${shot.suffix ?? ''}`;
  return (
    <>
      <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
        {Array.from({length: 9}, (_, i) => {
          const hgt = 120 + i * 62;
          const g = interpolate(f, [4 + i * 3, 22 + i * 3], [0, 1], {...clamp, easing: Easing.out(Easing.back(1.2))});
          return <rect key={i} x={1080 + i * 88} y={H - 60 - hgt * g} width={62} height={hgt * g} rx={8} fill={p.accent} opacity={0.22 + i * 0.04} />;
        })}
      </svg>
      <div style={{position: 'absolute', left: 0, right: 0, top: 360, textAlign: 'center', fontFamily: HAND, fontWeight: 700,
        fontSize: Math.min(190, 2600 / Math.max(1, shown.length)), color: p.accent}}>{shot.prefix ?? ''}{fmt((shot.value ?? 0) * k)}{shot.suffix ?? ''}</div>
    </>
  );
};

const Stamp: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [4, 14], [2.4, 1], {...clamp, easing: Easing.in(Easing.quad)});
  const o = interpolate(f, [4, 9], [0, 1], clamp);
  const shake = f > 14 && f < 24 ? Math.sin(f * 3.1) * (24 - f) * 0.8 : 0;
  const shown = `${shot.prefix ?? ''}${fmt(shot.value ?? 0)}${shot.suffix ?? ''}`;
  return (
    <div style={{position: 'absolute', top: 300, left: 0, right: 0, display: 'flex', justifyContent: 'center', transform: `translateX(${shake}px)`}}>
      <div style={{transform: `scale(${s}) rotate(-6deg)`, opacity: o, border: `14px solid ${p.accent}`, borderRadius: 30, padding: '20px 70px',
        fontFamily: HAND, fontWeight: 700, fontSize: Math.min(220, 2400 / Math.max(1, shown.length)), color: p.accent,
        boxShadow: `0 0 60px ${p.accent}44`}}>{shown}</div>
    </div>
  );
};

const Line: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const k = useCount(4, 2.2);
  const pts = shot.points ?? [0, shot.value ?? 1];
  const lo = Math.min(...pts), hi = Math.max(...pts);
  const x0 = 300, x1 = 1620, y0 = 860, y1 = 300;
  const X = (i: number) => x0 + ((x1 - x0) * i) / (pts.length - 1);
  const Y = (v: number) => y0 - ((y0 - y1) * (v - lo)) / Math.max(1e-9, hi - lo);
  const falling = pts[pts.length - 1] < pts[0];
  const col = falling ? PAL.red.accent : p.accent;
  const upto = k * (pts.length - 1);
  const n = Math.floor(upto), fr = upto - n;
  const drawn = pts.slice(0, n + 1).map((v, i) => [X(i), Y(v)]);
  if (n < pts.length - 1) drawn.push([X(n) + (X(n + 1) - X(n)) * fr, Y(pts[n]) + (Y(pts[n + 1]) - Y(pts[n])) * fr]);
  const [hx, hy] = drawn[drawn.length - 1];
  const cur = pts[Math.min(pts.length - 1, Math.round(upto))];
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
      {[0, 1, 2, 3, 4].map((i) => <line key={i} x1={x0} x2={x1} y1={y1 + (i * (y0 - y1)) / 4} y2={y1 + (i * (y0 - y1)) / 4} stroke={p.dim} strokeWidth={2} strokeDasharray="8 10" />)}
      <polygon points={`${drawn.map((q) => q.join(',')).join(' ')} ${hx},${y0} ${x0},${y0}`} fill={col} opacity={0.14} />
      <polyline points={drawn.map((q) => q.join(',')).join(' ')} fill="none" stroke={col} strokeWidth={9} strokeLinejoin="round" strokeLinecap="round" />
      {drawn.slice(0, n + 1).map(([x, y], i) => <circle key={i} cx={x} cy={y} r={11} fill={p.bg2} stroke={col} strokeWidth={5} />)}
      <circle cx={hx} cy={hy} r={20} fill={col} />
      <g transform={`translate(${Math.min(hx, 1500)} ${Math.max(130, hy - 60)})`}>
        <text textAnchor="middle" fontFamily={HAND} fontWeight={700} fontSize={84} fill={p.text}>{shot.prefix ?? ''}{fmt(cur)}{shot.suffix ?? ''}</text>
      </g>
      {(shot.pointLabels ?? []).map((t, i) => <text key={i} x={X(i)} y={y0 + 64} textAnchor="middle" fontFamily={HAND} fontSize={38} fill={p.soft}>{t}</text>)}
    </svg>
  );
};

const Compare: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const items = shot.compare ?? [];
  const max = Math.max(1, ...items.map((c) => c.value));
  const cols = [p.accent, PAL.coral.accent, PAL.teal.accent, PAL.amber.accent];
  return (
    <div style={{position: 'absolute', top: 280, left: 200, right: 200}}>
      {items.map((c, i) => {
        const k = interpolate(f, [6 + i * 8, 40 + i * 8], [0, 1], {...clamp, easing: outC});
        return (
          <div key={i} style={{display: 'flex', alignItems: 'center', marginBottom: 46}}>
            <div style={{width: 380, fontFamily: HAND, fontWeight: 700, fontSize: 52, color: p.text, textAlign: 'right', paddingRight: 30}}>{c.label}</div>
            <div style={{flex: 1, height: 96, position: 'relative'}}>
              <div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: `${Math.max(1.5, (c.value / max) * 72 * k)}%`, background: cols[i % 4], borderRadius: 18,
                boxShadow: `0 0 30px ${cols[i % 4]}55`}} />
              <div style={{position: 'absolute', left: `${Math.max(1.5, (c.value / max) * 72 * k)}%`, top: 10, paddingLeft: 24, fontFamily: HAND, fontWeight: 700,
                fontSize: 64, color: p.text, whiteSpace: 'nowrap'}}>{shot.prefix ?? ''}{fmt(c.value * k)}{shot.suffix ?? ''}</div>
            </div>
          </div>
        );
      })}
    </div>
  );
};

const Dots: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const of = Math.max(1, shot.of ?? 100), val = shot.value ?? 0;
  const n = Math.min(of, 300), lit = Math.round((val / of) * n);
  const cols = Math.ceil(Math.sqrt(n * 2.2)), rows = Math.ceil(n / cols);
  const cell = Math.min(1500 / cols, 560 / rows);
  const k = interpolate(f, [8, 8 + 40], [0, 1], {...clamp, easing: outC});
  return (
    <>
      <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
        {Array.from({length: n}, (_, i) => {
          const x = W / 2 - (cols * cell) / 2 + (i % cols) * cell + cell / 2, y = 330 + Math.floor(i / cols) * cell + cell / 2;
          const on = i < lit * k;
          return <circle key={i} cx={x} cy={y} r={cell * 0.36} fill={on ? p.accent : p.dim} opacity={on ? 1 : 0.5} />;
        })}
      </svg>
      <div style={{position: 'absolute', top: 200, left: 0, right: 0, textAlign: 'center', fontFamily: HAND, fontWeight: 700, fontSize: 96, color: p.text}}>
        {shot.prefix ?? ''}{fmt(val * k)}{shot.suffix ?? ''}</div>
    </>
  );
};

const Clock: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const k = useCount(6, 1.8);
  const max = shot.max ?? 60;
  const a = Math.min(1, (shot.value ?? 0) / max) * k * Math.PI * 2;
  const cx = 960, cy = 520, r = 250;
  const ex = cx + r * Math.sin(a), ey = cy - r * Math.cos(a);
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
      <circle cx={cx} cy={cy} r={r + 30} fill={p.bg2} stroke={p.soft} strokeWidth={14} />
      <path d={`M ${cx} ${cy} L ${cx} ${cy - r} A ${r} ${r} 0 ${a > Math.PI ? 1 : 0} 1 ${ex} ${ey} Z`} fill={p.accent} opacity={0.55} />
      {Array.from({length: 12}, (_, i) => {
        const t = (i / 12) * Math.PI * 2;
        return <line key={i} x1={cx + (r - 10) * Math.sin(t)} y1={cy - (r - 10) * Math.cos(t)} x2={cx + (r - 40) * Math.sin(t)} y2={cy - (r - 40) * Math.cos(t)} stroke={p.text} strokeWidth={8} />;
      })}
      <line x1={cx} y1={cy} x2={cx + (r - 30) * Math.sin(a)} y2={cy - (r - 30) * Math.cos(a)} stroke={p.text} strokeWidth={14} strokeLinecap="round" />
      <circle cx={cx} cy={cy} r={22} fill={p.text} />
      <text x={cx} y={cy + r + 120} textAnchor="middle" fontFamily={HAND} fontWeight={700} fontSize={90} fill={p.text}>{shot.prefix ?? ''}{fmt((shot.value ?? 0) * k)}{shot.suffix ?? ''}</text>
    </svg>
  );
};

export const NumberShot2: React.FC<{shot: Shot}> = ({shot}) => {
  const p = pal(shot);
  const st = shot.style ?? 'odometer';
  const body = st === 'gauge' ? <Gauge shot={shot} p={p} /> : st === 'coins' ? <Coins shot={shot} p={p} /> : st === 'bars' ? <Bars shot={shot} p={p} />
    : st === 'stamp' ? <Stamp shot={shot} p={p} /> : st === 'line' ? <Line shot={shot} p={p} /> : st === 'compare' ? <Compare shot={shot} p={p} />
    : st === 'dots' ? <Dots shot={shot} p={p} /> : st === 'clock' ? <Clock shot={shot} p={p} /> : <Odometer shot={shot} p={p} />;
  return (
    <Backdrop p={p}>
      {body}
      <Title text={shot.label} p={p} top={st === 'coins' || st === 'dots' ? 90 : 120} />
      <Sub text={shot.sub} p={p} bottom={st === 'gauge' ? 40 : st === 'clock' ? 50 : st === 'coins' ? 610 : 110} />
    </Backdrop>
  );
};

// ---------------------------------------------------------------------------------------------------
// Company logos on white cards, and a quote card with the speaker's logo.

const LogoCard: React.FC<{src: string; w: number; h: number; k: number}> = ({src, w, h, k}) => (
  <div style={{width: w, height: h, background: '#fbfaf7', borderRadius: 28, boxShadow: '0 24px 50px rgba(0,0,0,0.45)', display: 'flex',
    alignItems: 'center', justifyContent: 'center', transform: `scale(${k})`, opacity: Math.min(1, k * 1.5)}}>
    <Img src={staticFile(src)} style={{maxWidth: w * 0.78, maxHeight: h * 0.7, objectFit: 'contain'}} />
  </div>
);

export const LogosShot: React.FC<{shot: Shot}> = ({shot}) => {
  const f = useCurrentFrame();
  const p = PAL[shot.color ?? 'blue'];
  const logos = shot.logos ?? [];
  const one = logos.length === 1;
  const many = logos.length > 4;
  const w = one ? 760 : logos.length === 2 ? 560 : many ? 360 : 400, h = one ? 430 : logos.length === 2 ? 330 : many ? 200 : 250;
  const push = interpolate(f, [0, shot.dur], [1, 1.05], clamp);
  return (
    <Backdrop p={p}>
      <div style={{position: 'absolute', left: 80, right: 80, top: many ? 230 : 0, bottom: many ? 170 : 0, display: 'flex', flexWrap: 'wrap', alignItems: 'center',
        alignContent: 'center', justifyContent: 'center', gap: many ? 40 : 50, transform: `scale(${push})`}}>
        {logos.map((l, i) => (
          <React.Fragment key={i}>
            {i > 0 && shot.join && <div style={{fontFamily: HAND, fontWeight: 700, fontSize: 110, color: p.accent,
              opacity: interpolate(f, [8 + i * 7, 14 + i * 7], [0, 1], clamp)}}>{shot.join === '->' ? '→' : shot.join}</div>}
            <LogoCard src={l.src} w={w} h={h} k={interpolate(f, [2 + i * (many ? 4 : 7), 14 + i * (many ? 4 : 7)], [0, 1], {...clamp, easing: pop})} />
          </React.Fragment>
        ))}
      </div>
      <Title text={shot.text} p={p} top={110} />
      <Sub text={shot.sub} p={p} bottom={120} />
    </Backdrop>
  );
};

export const QuoteShot: React.FC<{shot: Shot}> = ({shot}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = PAL[shot.color ?? 'violet'];
  const k = interpolate(f, [0, fps * 0.5], [0, 1], {...clamp, easing: Easing.out(Easing.back(1.3))});
  const push = interpolate(f, [0, shot.dur], [1, 1.04], clamp);
  const text = shot.text ?? '';
  const fs = text.length > 150 ? 50 : text.length > 90 ? 60 : 72;
  return (
    <Backdrop p={p}>
      <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <div style={{width: 1400, background: '#f7f4ec', borderRadius: 18, padding: '60px 80px', boxSizing: 'border-box', boxShadow: '0 40px 80px rgba(0,0,0,0.5)',
          transform: `translateY(${(1 - k) * 160}px) rotate(${-2 + k * 1.2}deg) scale(${push})`, opacity: Math.min(1, k * 1.4), borderLeft: `18px solid ${p.accent}`}}>
          <div style={{display: 'flex', alignItems: 'center', gap: 30, marginBottom: 30}}>
            {shot.logo && <Img src={staticFile(shot.logo)} style={{height: 80, maxWidth: 360, objectFit: 'contain'}} />}
            <div style={{fontFamily: 'Georgia, serif', fontSize: 34, color: '#555', letterSpacing: 1}}>{shot.who ?? ''}</div>
          </div>
          <div style={{fontFamily: 'Georgia, serif', fontStyle: 'italic', fontSize: fs, lineHeight: 1.25, color: '#1d1b18'}}>“{text}”</div>
          {shot.source && <div style={{fontFamily: 'Georgia, serif', fontSize: 30, color: '#777', marginTop: 30}}>{shot.source}</div>}
        </div>
      </div>
    </Backdrop>
  );
};

// ---------------------------------------------------------------------------------------------------
// Diagrams of the real mechanism.

const Label: React.FC<{x: number; y: number; text?: string; color: string; size?: number; o?: number; anchor?: 'start' | 'middle' | 'end'}> =
  ({x, y, text, color, size = 44, o = 1, anchor = 'middle'}) => text ? (
    <text x={x} y={y} textAnchor={anchor} fontFamily={HAND} fontWeight={700} fontSize={size} fill={color} opacity={o}
      stroke="#0a0a0a" strokeWidth={8} paintOrder="stroke">{text}</text>) : null;

// Multiplying two primes is instant; going back from the answer to the primes means trying and trying.
const Multiply: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const a = shot.a ?? 61, b = shot.b ?? 53, n = a * b;
  const L = shot.labels ?? {};
  const k1 = interpolate(f, [6, 16], [0, 1], {...clamp, easing: pop});
  const k2 = interpolate(f, [22, 32], [0, 1], {...clamp, easing: pop});
  const start2 = Math.round(shot.dur * 0.38);
  const k3 = interpolate(f, [start2, start2 + 10], [0, 1], {...clamp, easing: outC});
  const primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47];
  const tries = Math.max(0, Math.floor((f - start2 - 12) / 5));
  const guess = primes[Math.min(primes.length - 1, tries)];
  const found = tries >= primes.length + 4;
  const triesShown = Math.floor(interpolate(f, [start2 + 12 + 5 * (primes.length + 4), shot.dur - 10], [0, 1], clamp) ** 3 * 9.9e8);
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
      <Label x={330} y={230} text={L.easy ?? 'EASY'} color={PAL.green.accent} size={54} o={k1} />
      <g opacity={k1} transform={`translate(960 330) scale(${k1})`}>
        <text textAnchor="middle" fontFamily={HAND} fontWeight={700} fontSize={130} fill={p.text}>
          {a} × {b} <tspan fill={PAL.green.accent} opacity={k2}>= {n.toLocaleString('en-US')}</tspan></text>
      </g>
      <Label x={1600} y={330} text={L.fast ?? 'instant'} color={PAL.green.accent} size={44} o={k2} />
      <line x1={600} x2={1320} y1={410} y2={410} stroke={PAL.green.accent} strokeWidth={8} opacity={k2} markerEnd="url(#ah)" />
      <defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill={PAL.green.accent} /></marker>
        <marker id="ahr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill={PAL.red.accent} /></marker></defs>
      <g opacity={k3}>
        <Label x={330} y={600} text={L.hard ?? 'HARD'} color={PAL.red.accent} size={54} />
        <line x1={1320} x2={600} y1={640} y2={640} stroke={PAL.red.accent} strokeWidth={8} markerEnd="url(#ahr)" strokeDasharray="22 14" />
        <text x={960} y={790} textAnchor="middle" fontFamily={HAND} fontWeight={700} fontSize={120} fill={p.text}>
          {n.toLocaleString('en-US')} = <tspan fill={found ? PAL.green.accent : PAL.red.accent}>{found ? `${a} × ${b}` : `${guess} × ?`}</tspan></text>
        {!found && f > start2 + 12 && <text x={1490} y={790} fontFamily={HAND} fontWeight={700} fontSize={110} fill={PAL.red.accent}>✗</text>}
        <Label x={960} y={930} text={found ? (L.big ?? 'Real locks use numbers 600 digits long: no computer can do this') : `${L.tries ?? 'guesses'}: ${Math.max(tries, 0)}`}
          color={found ? p.soft : p.soft} size={found ? 46 : 52} />
        {found && <Label x={960} y={1000} text={`${L.tries ?? 'guesses'}: ${triesShown.toLocaleString('en-US')}...`} color={PAL.red.accent} size={44} />}
      </g>
    </svg>
  );
};

// The elliptic curve y² = x³ + 7 (Bitcoin's curve, drawn over ordinary numbers): adding a point to itself
// means drawing a line through the points, finding where it hits the curve again and flipping it over.
const ecAdd = (P: [number, number], Q: [number, number]): [number, number] => {
  const [x1, y1] = P, [x2, y2] = Q;
  const l = Math.abs(x1 - x2) < 1e-9 ? (3 * x1 * x1) / (2 * y1) : (y2 - y1) / (x2 - x1);
  const x3 = l * l - x1 - x2;
  return [x3, l * (x1 - x3) - y1];
};

const Curve: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const L = shot.labels ?? {};
  const SX = (x: number) => 700 + (x + 2.4) * 150, SY = (y: number) => 580 - y * 40;
  const pts: string[] = [];
  for (let i = 0; i <= 240; i++) { const y = -10.5 + (21 * i) / 240; const x = Math.cbrt(y * y - 7); pts.push(`${SX(x)},${SY(y)}`); }
  const G: [number, number] = [3.72, Math.sqrt(3.72 ** 3 + 7)];
  const chain: [number, number][] = [G];
  for (let i = 0; i < 3; i++) chain.push(ecAdd(chain[chain.length - 1], G));
  const draw = interpolate(f, [0, 24], [0, 1], {...clamp, easing: outC});
  const hopLen = Math.max(28, Math.round(shot.dur * 0.15));
  const hop = Math.floor((f - 34) / hopLen);           // which exact hop we are showing
  const hk = ((f - 34) % hopLen) / hopLen;
  const exact = hop >= 0 && hop < 3;
  const fastStart = 34 + 3 * hopLen;
  let dot = chain[0];
  let construct: React.ReactNode = null;
  if (f >= 34 && exact) {
    const P = chain[hop], Q = chain[hop + 1], R: [number, number] = [Q[0], -Q[1]];
    const lineK = interpolate(hk, [0, 0.45], [0, 1], clamp);
    const flipK = interpolate(hk, [0.55, 0.85], [0, 1], clamp);
    // extend the line from G past R
    const A = hop === 0 ? [G[0] + 1.1, G[1] + 1.1 * (3 * G[0] * G[0]) / (2 * G[1])] : G;
    const ex = R[0] + (R[0] - A[0]) * 0.15, ey = R[1] + (R[1] - A[1]) * 0.15;
    const sx = A[0] + (ex - A[0]) * lineK, sy = A[1] + (ey - A[1]) * lineK;
    construct = (
      <g>
        <line x1={SX(A[0])} y1={SY(A[1])} x2={SX(sx)} y2={SY(sy)} stroke={p.soft} strokeWidth={5} opacity={0.9} />
        {lineK >= 1 && <circle cx={SX(R[0])} cy={SY(R[1])} r={14} fill="none" stroke={PAL.amber.accent} strokeWidth={6} />}
        {flipK > 0 && <line x1={SX(R[0])} y1={SY(R[1])} x2={SX(R[0])} y2={SY(R[1] + (Q[1] - R[1]) * flipK)} stroke={PAL.amber.accent} strokeWidth={5} strokeDasharray="14 10" />}
        {hop === 0 && hk < 0.5 && <Label x={SX(A[0]) + 30} y={SY(A[1]) - 20} text={L.tangent ?? 'touch the curve...'} color={p.soft} size={36} anchor="start" />}
        {hk >= 0.4 && hk < 0.6 && <Label x={SX(R[0]) + (R[0] < 1 ? -30 : 30)} y={SY(R[1]) + 10} text={L.hit ?? 'hits it again'} color={PAL.amber.accent} size={36} anchor={R[0] < 1 ? 'end' : 'start'} />}
        {hk >= 0.6 && <Label x={SX(R[0]) + (R[0] < 1 ? -30 : 30)} y={SY((R[1] + Q[1]) / 2)} text={L.flip ?? 'flip it'} color={PAL.amber.accent} size={36} anchor={R[0] < 1 ? 'end' : 'start'} />}
      </g>
    );
    dot = flipK >= 1 ? Q : P;
  } else if (f >= fastStart) {
    const j = Math.floor((f - fastStart) / 3);
    const y = Math.sin(j * 12.9898) * 9.5, x = Math.cbrt(y * y - 7);
    dot = [x, y];
  }
  const count = f < 34 ? 1 : exact ? hop + 1 + (hk > 0.85 ? 1 : 0) : Math.floor(4 + interpolate(f, [fastStart, shot.dur - 20], [0, 1], clamp) ** 4 * 9.99e9);
  const showEnd = f > shot.dur - 70;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
      <line x1={SX(-2.4)} x2={SX(5.2)} y1={SY(0)} y2={SY(0)} stroke={p.dim} strokeWidth={3} />
      <line x1={SX(0)} x2={SX(0)} y1={SY(10.8)} y2={SY(-10.8)} stroke={p.dim} strokeWidth={3} />
      <polyline points={pts.slice(0, Math.max(2, Math.round(pts.length * draw))).join(' ')} fill="none" stroke={p.accent} strokeWidth={9} strokeLinecap="round" />
      <Label x={SX(3.6)} y={SY(-9.9)} text={L.formula ?? 'y² = x³ + 7'} color={p.accent} size={46} o={draw} />
      {construct}
      {/* the start point everyone knows */}
      <circle cx={SX(G[0])} cy={SY(G[1])} r={16} fill={p.text} opacity={draw} />
      <Label x={SX(G[0]) - 24} y={SY(G[1]) - 26} text={L.start ?? 'start point (public)'} color={p.text} size={36} anchor="end" o={draw} />
      {f >= 34 && <circle cx={SX(dot[0])} cy={SY(dot[1])} r={22} fill={PAL.amber.accent} stroke="#000" strokeWidth={4} />}
      {f >= 34 && <g>
        <rect x={110} y={120} width={460} height={150} rx={20} fill="#000" opacity={0.45} />
        <Label x={340} y={180} text={L.counter ?? 'hops (your secret)'} color={p.soft} size={38} />
        <Label x={340} y={245} text={count.toLocaleString('en-US')} color={PAL.amber.accent} size={60} />
      </g>}
      {showEnd && <g opacity={interpolate(f, [shot.dur - 70, shot.dur - 55], [0, 1], clamp)}>
        <Label x={SX(dot[0]) + (dot[0] > 1.5 ? -40 : 40)} y={SY(dot[1]) + (dot[1] > 0 ? 70 : -40)} text={L.end ?? 'landing spot = public key'} color={PAL.amber.accent} size={40} anchor={dot[0] > 1.5 ? 'end' : 'start'} />
        <Label x={960} y={1040} text={L.back ?? 'Given only the landing spot, nobody can count the hops back'} color={p.text} size={44} />
      </g>}
    </svg>
  );
};

// A lattice: a grid of dots. Hide the secret as one dot, nudge it off the grid, ask: which dot is nearest?
const Lattice: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const L = shot.labels ?? {};
  const b1 = [150, 22], b2 = [58, 128];
  const dots: [number, number, number, number][] = [];
  for (let i = -7; i <= 7; i++) for (let j = -4; j <= 4; j++) {
    const x = 960 + i * b1[0] + j * b2[0], y = 560 + i * b1[1] + j * b2[1];
    if (x > 120 && x < 1800 && y > 160 && y < 980) dots.push([x, y, i, j]);
  }
  const S: [number, number] = [960 + 2 * b1[0] - 1 * b2[0], 560 + 2 * b1[1] - 1 * b2[1]];
  const N: [number, number] = [S[0] + 52, S[1] - 41];
  const t1 = Math.round(shot.dur * 0.22), t2 = Math.round(shot.dur * 0.45), t3 = Math.round(shot.dur * 0.68);
  const kS = interpolate(f, [t1, t1 + 10], [0, 1], {...clamp, easing: pop});
  const kN = interpolate(f, [t2, t2 + 16], [0, 1], {...clamp, easing: outC});
  const kF = interpolate(f, [t3, t3 + 24], [0, 1], {...clamp, easing: outC});
  const nx = S[0] + (N[0] - S[0]) * kN, ny = S[1] + (N[1] - S[1]) * kN;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
      {dots.map(([x, y], i) => {
        const k = interpolate(f, [i * 0.35, i * 0.35 + 8], [0, 1], clamp);
        return <circle key={i} cx={x} cy={y} r={11 * k} fill={p.soft} opacity={0.85} />;
      })}
      {kS > 0 && <circle cx={S[0]} cy={S[1]} r={26 * kS} fill={p.accent} />}
      {kS > 0 && kN === 0 && <Label x={S[0]} y={S[1] - 50} text={L.secret ?? 'your secret'} color={p.accent} size={44} o={kS} />}
      {kN > 0 && <g>
        <line x1={S[0]} y1={S[1]} x2={nx} y2={ny} stroke={PAL.amber.accent} strokeWidth={5} strokeDasharray="10 8" />
        <circle cx={nx} cy={ny} r={20} fill={PAL.amber.accent} />
        <Label x={nx + 40} y={ny - 20} text={L.noise ?? 'nudged a little'} color={PAL.amber.accent} size={42} anchor="start" o={kN} />
      </g>}
      {kF > 0 && <g opacity={kF}>
        <circle cx={nx} cy={ny} r={40 + 60 * kF} fill="none" stroke={p.accent} strokeWidth={5} />
        <Label x={960} y={1040} text={L.question ?? 'Which dot is nearest? Here, easy.'} color={p.text} size={48} />
      </g>}
    </svg>
  );
};

// The same idea in many dimensions: a cloud of dots turning in space where the nearest one cannot be found.
const Lattice3D: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const L = shot.labels ?? {};
  const t = f / fps;
  const a = t * 0.45, b = 0.5 + Math.sin(t * 0.3) * 0.25;
  const more = interpolate(f, [shot.dur * 0.4, shot.dur * 0.75], [0, 1], clamp);
  const pts: {x: number; y: number; z: number; o: number}[] = [];
  const R = 4;
  for (let i = -R; i <= R; i++) for (let j = -R; j <= R; j++) for (let k = -R; k <= R; k++) {
    const extra = (Math.abs(i * 7 + j * 13 + k * 5) % 3 === 0) ? 1 : more;
    let x = i * 1 + j * 0.3, y = j * 1 + k * 0.25, z = k * 1 + i * 0.2;
    const x1 = x * Math.cos(a) - z * Math.sin(a), z1 = x * Math.sin(a) + z * Math.cos(a);
    const y1 = y * Math.cos(b) - z1 * Math.sin(b), z2 = y * Math.sin(b) + z1 * Math.cos(b);
    x = x1; y = y1;
    pts.push({x, y, z: z2, o: extra});
  }
  pts.sort((u, v) => u.z - v.z);
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
      {pts.map((q, i) => {
        const s = 520 / (9 - q.z * 0.6);
        const x = 960 + q.x * s * 1.15, y = 560 + q.y * s;
        return <circle key={i} cx={x} cy={y} r={Math.max(2, s * 0.09)} fill={p.soft} opacity={(0.25 + (q.z + 6) / 14) * q.o} />;
      })}
      <circle cx={960 + Math.sin(t * 1.3) * 40} cy={560 + Math.cos(t * 1.1) * 30} r={18} fill={PAL.amber.accent} />
      <Label x={960} y={1030} text={L.title ?? 'Now picture hundreds of dimensions'} color={p.text} size={50} />
    </svg>
  );
};

// A private key goes into one-way math and comes out as a public key; nothing goes back.
const KeyIcon: React.FC<{x: number; y: number; color: string; s?: number}> = ({x, y, color, s = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <circle cx={-70} cy={0} r={52} fill="none" stroke={color} strokeWidth={20} />
    <rect x={-20} y={-12} width={150} height={24} rx={8} fill={color} />
    <rect x={90} y={0} width={20} height={44} rx={5} fill={color} />
    <rect x={56} y={0} width={20} height={34} rx={5} fill={color} />
  </g>
);

const Gear: React.FC<{x: number; y: number; r: number; a: number; color: string}> = ({x, y, r, a, color}) => (
  <g transform={`translate(${x} ${y}) rotate(${a})`}>
    {Array.from({length: 10}, (_, i) => <rect key={i} x={-r * 0.16} y={-r * 1.18} width={r * 0.32} height={r * 0.4} rx={4} fill={color} transform={`rotate(${i * 36})`} />)}
    <circle r={r} fill={color} /><circle r={r * 0.38} fill="#111" />
  </g>
);

const Keys: React.FC<{shot: Shot; p: Pal}> = ({shot, p}) => {
  const f = useCurrentFrame();
  const L = shot.labels ?? {};
  const back = Math.round(shot.dur * 0.55);
  const kB = interpolate(f, [back, back + 24], [0, 1], {...clamp, easing: outC});
  const flow = (f * 6) % 100;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute'}}>
      <KeyIcon x={360} y={480} color={PAL.amber.accent} s={1.3} />
      <Label x={360} y={640} text={L.left ?? 'private key (secret)'} color={PAL.amber.accent} size={44} />
      <rect x={760} y={330} width={400} height={300} rx={30} fill="#0c0c10" stroke={p.accent} strokeWidth={6} />
      <Gear x={900} y={470} r={62} a={f * 4} color={p.accent} />
      <Gear x={1030} y={420} r={42} a={-f * 6} color={p.soft} />
      <Label x={960} y={600} text={L.middle ?? 'one-way math'} color={p.text} size={40} />
      {Array.from({length: 5}, (_, i) => {
        const u = ((flow + i * 20) % 100) / 100;
        return <circle key={i} cx={560 + u * 190} cy={480} r={10} fill={PAL.amber.accent} opacity={1 - u * 0.3} />;
      })}
      {Array.from({length: 5}, (_, i) => {
        const u = ((flow + i * 20) % 100) / 100;
        return <circle key={`b${i}`} cx={1170 + u * 190} cy={480} r={10} fill={p.accent} opacity={1 - u * 0.3} />;
      })}
      <KeyIcon x={1580} y={480} color={p.accent} s={1.3} />
      <Label x={1580} y={640} text={L.right ?? 'public key (everyone sees it)'} color={p.accent} size={44} />
      {kB > 0 && <g opacity={kB}>
        <path d={`M 1500 760 L ${1500 - 560 * kB} 760`} stroke={PAL.red.accent} strokeWidth={10} strokeDasharray="26 16" />
        <rect x={880} y={700} width={40} height={130} rx={8} fill={PAL.red.accent} opacity={kB > 0.95 ? 1 : 0} />
        {kB > 0.95 && <text x={830} y={800} textAnchor="middle" fontFamily={HAND} fontWeight={700} fontSize={110} fill={PAL.red.accent}>✗</text>}
        <Label x={960} y={930} text={L.back ?? 'going back is the hard part'} color={PAL.red.accent} size={50} />
      </g>}
    </svg>
  );
};

export const DiagramShot: React.FC<{shot: Shot}> = ({shot}) => {
  const p = PAL[shot.color ?? (shot.type === 'curve' ? 'violet' : shot.type === 'lattice' || shot.type === 'lattice3d' ? 'teal' : 'blue')];
  const body = shot.type === 'multiply' ? <Multiply shot={shot} p={p} /> : shot.type === 'curve' ? <Curve shot={shot} p={p} />
    : shot.type === 'lattice' ? <Lattice shot={shot} p={p} /> : shot.type === 'lattice3d' ? <Lattice3D shot={shot} p={p} /> : <Keys shot={shot} p={p} />;
  return (
    <Backdrop p={p}>
      {body}
      <Title text={shot.text} p={p} top={50} />
    </Backdrop>
  );
};
