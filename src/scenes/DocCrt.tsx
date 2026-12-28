import React from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, interpolate, random, useCurrentFrame} from 'remotion';
import {loadFont as loadTech} from '@remotion/google-fonts/ChakraPetch';
import {clamp} from '../theme';
import {Hit, url, when, type Timed} from './DocSets';

/**
 * The "crt" look ("look": "crt" in the spec): everything happens on one glowing old screen, cut very fast. For how-it-works stories.
 *   {kind: "glow", text, color?: "red", on?}              a word typed in neon light on black, one per idea
 *   {kind: "gauge", to, label, from?, color?, on?}        a glass tube filling to a percentage
 *   {kind: "calendar", top, from, to, on?}                a tear-off calendar flipping (days, years)
 *   {kind: "tv", src, start?}                             a clip on an old television in a dark room, the camera pushing in
 *   {kind: "podium", items: [first, second, third], on?: [..]}   who wins, on a lit podium (short names)
 *   {kind: "ratio", of, hit, label, on?}                  "3 of every 4": dots lighting up red on a red screen
 */
export const tech = loadTech('normal', {weights: ['600', '700'], subsets: ['latin']}).fontFamily;
type P = {s: any; frames: number; words: Timed; from: number};
const MINT = '#63f5c0', HOT = '#ff4a52';
const ease = Easing.out(Easing.cubic);
const col = (c?: string) => (c === 'red' ? HOT : c === 'white' ? '#f2f7ff' : c ?? MINT);
export const glow = (c: string) => `0 0 6px ${c}, 0 0 26px ${c}, 0 0 80px ${c}`;
const BLACK = 'radial-gradient(900px 1000px at 50% 48%, #0d1230, #04050f 70%)';

/** Rounded glass, scan lines, light bleeding at the edge. Wraps the whole video. */
export const Screen: React.FC<{children: React.ReactNode}> = ({children}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <AbsoluteFill style={{borderRadius: 90, overflow: 'hidden', filter: `contrast(1.12) brightness(${0.97 + random(`c${f}`) * 0.06})`}}>
        {children}
        <AbsoluteFill style={{background: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.26) 0 2px, transparent 2px 6px)', pointerEvents: 'none'}} />
        <div style={{position: 'absolute', left: 0, right: 0, height: 260, top: ((f * 9) % 2500) - 300, background: 'linear-gradient(180deg, transparent, rgba(255,255,255,0.055), transparent)'}} />
        <AbsoluteFill style={{boxShadow: 'inset 0 0 220px 40px rgba(0,0,0,0.9)', borderRadius: 90}} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const wide = (t: string, max: number) => Math.min(max, 900 / (Math.max(2, ...t.split('\n').map((l) => l.length)) * 0.64));

const Glow: React.FC<P> = ({s, words, from}) => {
  const f = useCurrentFrame();
  const c = col(s.color), text: string = s.text ?? '';
  const at = when(words, from, s.on, 0);
  const n = Math.floor(interpolate(f, [at, at + Math.min(12, text.length * 1.2)], [0, text.length], clamp));
  const streak = interpolate(f, [at, at + 10], [-900, 1500], clamp);
  return (
    <AbsoluteFill style={{background: BLACK, alignItems: 'center', justifyContent: 'center'}}>
      <div style={{position: 'absolute', left: streak, top: 700, width: 620, height: 7, background: `linear-gradient(90deg, transparent, ${c}, #fff)`, transform: 'rotate(-32deg)', filter: 'blur(2px)', boxShadow: `0 0 50px ${c}`}} />
      <div style={{fontFamily: tech, fontWeight: 700, fontSize: wide(text, 250), lineHeight: 0.98, color: '#fff', textShadow: glow(c), textAlign: 'center', whiteSpace: 'pre', textTransform: 'uppercase', transform: `scale(${1 + f * 0.0022})`}}>
        <span style={{color: s.color === 'red' ? '#ff9da1' : '#d6ffef'}}>{text.slice(0, n)}</span>{n < text.length ? <span style={{color: c}}>{'\u2588'}</span> : null}
      </div>
      <Hit at={at} sfx={s.color === 'red' ? 'impact' : 'typing'} v={0.5} />
    </AbsoluteFill>
  );
};

const Gauge: React.FC<P> = ({s, words, from, frames}) => {
  const f = useCurrentFrame();
  const c = col(s.color), at = when(words, from, s.on, 14);
  const p = interpolate(f, [2, Math.max(12, at + 6)], [0, 1], {...clamp, easing: ease});
  const v = (s.from ?? 0) + (s.to - (s.from ?? 0)) * p;
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <AbsoluteFill style={{transform: `scale(${1.02 + (f / Math.max(1, frames)) * 0.1})`}}>
        <div style={{position: 'absolute', left: 330, top: 380, width: 420, height: 1120, border: '6px solid rgba(210,230,255,0.6)', borderRadius: 30, background: 'linear-gradient(90deg, rgba(160,190,255,0.16), rgba(20,26,60,0.3) 40%, rgba(160,190,255,0.12))', overflow: 'hidden'}}>
          <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: `${v}%`, background: `linear-gradient(180deg, #fff, ${c} 9%, ${c})`, boxShadow: `0 0 120px ${c}`, opacity: 0.92}} />
          <div style={{position: 'absolute', left: 34, top: 0, bottom: 0, width: 26, background: 'rgba(255,255,255,0.28)', filter: 'blur(5px)'}} />
        </div>
        {[0, 25, 50, 75, 100].map((t) => <div key={t} style={{position: 'absolute', left: 130, top: 1500 - t * 11.2 - 24, width: 180, textAlign: 'right', fontFamily: tech, fontWeight: 600, fontSize: 38, color: 'rgba(210,230,255,0.65)'}}>{t}% {'\u2014'}</div>)}
        <div style={{position: 'absolute', left: 0, right: 0, top: Math.max(420, 1500 - v * 11.2 - 220), textAlign: 'center', fontFamily: tech, fontWeight: 700, fontSize: 190, color: '#fff', textShadow: glow(c)}}>{s.prefix ?? ''}{Math.round(v)}%</div>
      </AbsoluteFill>
      <Hit at={2} sfx="riser" v={0.25} /><Hit at={Math.max(12, at + 5)} sfx="boom" v={0.6} />
    </AbsoluteFill>
  );
};

const Calendar: React.FC<P> = ({s, words, from}) => {
  const f = useCurrentFrame();
  const a = Number(s.from), b = Number(s.to), n = Math.min(12, Math.abs(b - a));
  const end = Math.max(10, when(words, from, s.on, 22));
  const raw = interpolate(f, [2, end], [0, n], clamp), i = Math.floor(raw), turn = raw - i;
  const val = (k: number) => Math.round(a + ((b - a) * Math.min(n, k)) / Math.max(1, n));
  const face = (v: number) => <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg, #fbfcff, #cfd6e4)', borderRadius: 26, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: tech, fontWeight: 700, fontSize: String(v).length > 2 ? 250 : 420, color: '#10131f', paddingTop: 90, boxSizing: 'border-box'}}>{v}</div>;
  return (
    <AbsoluteFill style={{background: BLACK, perspective: 1500}}>
      <div style={{position: 'absolute', left: 230, top: 520, width: 620, height: 720, transform: `rotateX(8deg) scale(${1 + f * 0.0025})`, boxShadow: '0 60px 140px #000, 0 0 160px rgba(120,150,255,0.35)', borderRadius: 26}}>
        {face(val(i + 1))}
        <div style={{position: 'absolute', inset: 0, transformOrigin: '50% 0', transform: `rotateX(${turn * 115}deg)`, opacity: i >= n ? 0 : 1 - turn * 0.7}}>{face(val(i))}</div>
        <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 120, background: HOT, borderRadius: '26px 26px 0 0', color: '#fff', fontFamily: tech, fontWeight: 700, fontSize: 66, textAlign: 'center', lineHeight: '120px', textTransform: 'uppercase'}}>{s.top}</div>
        {[130, 460].map((x) => <div key={x} style={{position: 'absolute', left: x, top: -36, width: 26, height: 76, borderRadius: 13, background: 'linear-gradient(90deg, #eee, #777)'}} />)}
      </div>
      {[...Array(n)].map((_, k) => <Hit key={k} at={Math.round(2 + (k / n) * (end - 2))} sfx="paper" v={0.3} />)}
    </AbsoluteFill>
  );
};

const Tv: React.FC<P> = ({s, frames}) => {
  const f = useCurrentFrame();
  const g = f / Math.max(1, frames);
  const st: React.CSSProperties = {width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.focus ?? '50% 40%', filter: 'saturate(0.6) contrast(1.3) brightness(1.1)'};
  return (
    <AbsoluteFill style={{background: 'radial-gradient(800px 900px at 50% 46%, #1b2340, #05060c 75%)'}}>
      <AbsoluteFill style={{transform: `scale(${0.96 + g * 0.22})`, transformOrigin: '46% 48%'}}>
        <div style={{position: 'absolute', left: 90, top: 520, width: 900, height: 760, borderRadius: 60, background: 'linear-gradient(160deg, #4a3425, #1c120c)', boxShadow: '0 70px 140px #000, inset 0 4px 10px rgba(255,220,180,0.3)'}}>
          <div style={{position: 'absolute', left: 48, top: 50, width: 640, height: 640, borderRadius: '90px / 80px', overflow: 'hidden', border: '18px solid #0a0807', boxShadow: '0 0 130px rgba(120,190,255,0.45)', background: '#000'}}>
            {/\.(mp4|webm)$/.test(s.src) ? <OffthreadVideo src={url(s.src)} muted startFrom={Math.round((s.start ?? 0) * 30)} style={st} /> : <Img src={url(s.src)} style={st} />}
            <AbsoluteFill style={{background: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.35) 0 3px, transparent 3px 8px)'}} />
            <AbsoluteFill style={{background: 'linear-gradient(125deg, rgba(255,255,255,0.28), transparent 38%)'}} />
          </div>
          {[0, 1].map((k) => <div key={k} style={{position: 'absolute', right: 48, top: 80 + k * 150, width: 108, height: 108, borderRadius: 60, background: 'radial-gradient(circle at 35% 30%, #cbb79a, #4d3b29)', transform: `rotate(${k * 60 + f}deg)`}}><div style={{width: 10, height: 46, background: '#1c120c', margin: '6px auto'}} /></div>)}
          {[...Array(7)].map((_, k) => <div key={k} style={{position: 'absolute', right: 44, top: 420 + k * 34, width: 118, height: 12, borderRadius: 6, background: '#0d0805'}} />)}
        </div>
        <div style={{position: 'absolute', left: 0, right: 0, top: 1280, height: 640, background: 'linear-gradient(180deg, #17110f, #050404)'}} />
      </AbsoluteFill>
      <Hit at={0} sfx="glitch" v={0.35} />
    </AbsoluteFill>
  );
};

const Podium: React.FC<P> = ({s, words, from, frames}) => {
  const f = useCurrentFrame();
  const spots = [{x: 370, h: 560, c: MINT}, {x: 60, h: 390, c: '#9fb4ff'}, {x: 680, h: 270, c: '#9fb4ff'}];
  return (
    <AbsoluteFill style={{background: 'radial-gradient(700px 1100px at 50% 40%, #232b4d, #04050f 75%)'}}>
      <AbsoluteFill style={{transform: `scale(${1 + (f / Math.max(1, frames)) * 0.1})`}}>
        <div style={{position: 'absolute', left: 240, top: -100, width: 600, height: 1250, background: 'linear-gradient(180deg, rgba(255,240,200,0.5), rgba(255,240,200,0.02))', clipPath: 'polygon(42% 0, 58% 0, 100% 100%, 0 100%)', filter: 'blur(14px)'}} />
        {spots.map((q, k) => {
          if (!s.items?.[k]) return null;
          const at = when(words, from, s.on?.[k], (2 - k) * 7), p = interpolate(f, [at, at + 9], [0, 1], {...clamp, easing: Easing.out(Easing.back(1.4))});
          return (
            <React.Fragment key={k}>
              <div style={{position: 'absolute', left: q.x, top: 1480 - q.h, width: 340, height: q.h, background: 'linear-gradient(180deg, #59472f, #1d150d)', borderTop: '10px solid #a88a5e', fontFamily: tech, fontWeight: 700, fontSize: 170, color: '#e9d3ad', textAlign: 'center', boxShadow: 'inset 0 0 60px #000'}}>{k + 1}</div>
              <div style={{position: 'absolute', left: q.x - 60, width: 460, top: 1480 - q.h - 150, textAlign: 'center', fontFamily: tech, fontWeight: 700, fontSize: Math.min(96, 640 / String(s.items[k]).length), color: '#fff', textShadow: glow(q.c), opacity: Math.min(1, p), transform: `translateY(${(1 - p) * -260}px)`}}>{s.items[k]}</div>
              <Hit at={at + 4} sfx={k ? 'boom' : 'impact'} v={0.5} />
            </React.Fragment>
          );
        })}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Ratio: React.FC<P> = ({s, words, from}) => {
  const f = useCurrentFrame();
  const n: number = s.of ?? 4, at = when(words, from, s.on, 8);
  return (
    <AbsoluteFill style={{background: 'radial-gradient(900px 1100px at 50% 45%, #a02128, #3a070b)', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{fontFamily: tech, fontWeight: 700, fontSize: 340, color: '#fff', textShadow: glow('#ffb0b4'), transform: `scale(${1 + f * 0.002})`}}>{s.hit}/{n}</div>
      <div style={{display: 'flex', gap: 34, marginTop: 30}}>{[...Array(n)].map((_, k) => {
        const p = interpolate(f, [at + k * 3, at + k * 3 + 4], [0, 1], clamp);
        return <div key={k} style={{width: 110, height: 110, borderRadius: 60, border: '6px solid #fff', background: k < s.hit ? `rgba(255,255,255,${p})` : 'transparent', transform: `scale(${1 + Math.sin(p * Math.PI) * 0.4})`}} />;
      })}</div>
      {s.label ? <div style={{fontFamily: tech, fontWeight: 600, fontSize: 62, color: '#ffe3e4', marginTop: 50, textTransform: 'uppercase'}}>{s.label}</div> : null}
      <Hit at={at} sfx="boom" v={0.6} />
    </AbsoluteFill>
  );
};

export const CRT: Record<string, React.FC<P>> = {glow: Glow, gauge: Gauge, calendar: Calendar, tv: Tv, podium: Podium, ratio: Ratio};
