import {sfxLevel} from '../sfx';
import React, {createContext, useContext} from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, Easing, random, staticFile, useCurrentFrame} from 'remotion';
import type {SceneProps} from '../types';
import {clamp} from '../theme';
import {BigWords, Board, Count, Film, Letters, Page, Paper, type Timed} from './DocSets';

import {CASE, Cold} from './DocCase';
import {CRT} from './DocCrt';
import {REEL, ReelVideo, Smear} from './DocReel';

const SETS: Record<string, React.FC<{s: any; frames: number; words: Timed; from: number}>> = {board: Board, letters: Letters, page: Page, count: Count, paper: Paper, ...CASE, ...CRT, ...REEL};
/** The look of the whole video: "" (sets and footage), "case" (cold investigation) or "crt" (glowing old screen) or "reel" (layered footage, words behind the subject). */
export const Look = createContext<string>('');

/**
 * Documentary scene: real footage cut fast, like news-explainer shorts.
 * props.shots: a list, shown one after another, splitting the scene's time evenly (or by "weight"):
 *   {kind: "video", src, start?, focus?}        full-screen clip, muted (start = second to start from)
 *   {kind: "photo", src, focus?, move?}         full-screen photo with a slow push ("in" | "out" | "left" | "right")
 *   {kind: "card",  src, label?}                photo framed on black, tilted, like a print on a desk
 *   {kind: "headline", source, text, highlight?, date?}  a real headline on a paper card, marker sweeps
 *   {kind: "word", text, sub?}                  one huge word or number punching in
 *   {kind: "grid", srcs: [6 clips], text?}      six clips at once, tiles popping in one by one
 *   {kind: "split", srcs: [2 clips], labels?}   two clips against each other, top and bottom
 *   {kind: "quote", text, source, highlight?}   real words from a document typed on a dark page, the key part marked
 * Any video or photo shot can carry `circle: {x, y, w, h}` (percent of the frame): a hand-drawn ring around the proof.
 * src is a path under public/ ("videos/<slug>/media/x.jpg") or an https URL. focus is a CSS
 * object-position like "50% 30%" (keep faces in frame).
 */
const url = (src: string) => (/^https?:/.test(src) ? src : staticFile(src));

/** Big number or phrase laid over footage (shot.text, optional shot.sub and shot.color). `pos: "top"` puts it in
 * the upper part of the frame and leaves the middle clear, so the action or face stays visible. */
const Overlay: React.FC<{s: any}> = ({s}) => {
  const f = useCurrentFrame();
  if (!s.text) return null;
  const top = s.pos === 'top';
  const punch = interpolate(f, [0, 5], [top ? 1.15 : 1.5, 1], clamp);
  const text: string = s.text;
  const longest = Math.max(...text.split(/\s+/).map((w) => w.length));
  const size = Math.min(230, Math.floor(1250 / Math.max(4, longest)), text.length > 14 ? 150 : 230);
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: top ? 'flex-start' : 'center', flexDirection: 'column',
      paddingTop: top ? 300 : 0,
      background: top ? 'linear-gradient(rgba(0,0,0,0.78), rgba(0,0,0,0.5) 32%, transparent 46%)'
        : 'radial-gradient(900px 600px at 50% 50%, rgba(0,0,0,0.62), transparent 78%)'}}>
      <div style={{fontFamily: 'var(--display)', fontSize: size, lineHeight: 0.95, color: s.color ?? '#fff', textAlign: 'center',
        textTransform: 'uppercase', padding: '0 50px', transform: `scale(${punch})`, textShadow: '0 8px 40px rgba(0,0,0,0.9)'}}>{text}</div>
      {s.sub ? <div style={{marginTop: 26, fontSize: 48, fontWeight: 700, color: 'var(--accent)', letterSpacing: 3,
        textTransform: 'uppercase', textShadow: '0 4px 20px rgba(0,0,0,0.9)'}}>{s.sub}</div> : null}
    </AbsoluteFill>
  );
};

/** A ring drawn by hand around the thing to look at. */
const Ring: React.FC<{c: {x: number; y: number; w: number; h: number}}> = ({c}) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [4, 15], [1, 0], clamp);
  return (
    <svg viewBox="0 0 100 100" preserveAspectRatio="none" style={{position: 'absolute', left: `${c.x - c.w / 2}%`, top: `${c.y - c.h / 2}%`,
      width: `${c.w}%`, height: `${c.h}%`, overflow: 'visible', filter: 'drop-shadow(0 0 10px rgba(255,30,60,0.8))'}}>
      <path d="M62 4 C20 -2 0 24 3 54 C6 88 40 102 66 95 C96 86 104 50 92 26 C82 6 56 0 34 8" fill="none" stroke="#ff2d4d" strokeWidth={11}
        vectorEffect="non-scaling-stroke" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={p} />
    </svg>
  );
};

/** Six clips at once; the tiles pop in one after another. */
const Grid: React.FC<{s: any; frames: number}> = ({s, frames}) => {
  const f = useCurrentFrame();
  const srcs: string[] = s.srcs ?? [];
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <div style={{position: 'absolute', inset: 0, display: 'grid', gridTemplateColumns: '1fr 1fr', gridAutoRows: `${100 / Math.ceil(srcs.length / 2)}%`,
        transform: `scale(${1.02 + (f / Math.max(1, frames)) * 0.06})`}}>
        {srcs.map((src, k) => {
          const p = k < 2 ? 1 : interpolate(f, [k, k + 4], [0, 1], clamp);
          return (
            <div key={k} style={{overflow: 'hidden', border: '4px solid #000', opacity: p, transform: `scale(${1.25 - 0.25 * p})`}}>
              <OffthreadVideo src={url(src)} muted startFrom={Math.round((s.starts?.[k] ?? 0.5) * 30)}
                style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.focuses?.[k] ?? '50% 50%', filter: 'contrast(1.12) saturate(1.12)'}} />
            </div>
          );
        })}
      </div>
      <Overlay s={s} />
    </AbsoluteFill>
  );
};

/** Two clips against each other. */
const Split: React.FC<{s: any; frames: number}> = ({s, frames}) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [0, 7], [1, 0], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      {(s.srcs ?? []).slice(0, 2).map((src: string, k: number) => (
        <div key={k} style={{position: 'absolute', left: 0, right: 0, height: 954, top: k ? 966 : 0, overflow: 'hidden',
          transform: `translateX(${(k ? 1 : -1) * p * 1080}px)`}}>
          <OffthreadVideo src={url(src)} muted startFrom={Math.round((s.starts?.[k] ?? 0) * 30)}
            style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.focuses?.[k] ?? '50% 30%',
              transform: `scale(${1.05 + (f / Math.max(1, frames)) * 0.12})`, filter: 'contrast(1.12) saturate(1.12)'}} />
          {s.labels?.[k] ? <div style={{position: 'absolute', left: 50, top: k ? 40 : 250, background: k ? 'var(--accent)' : '#fff', color: k ? '#fff' : '#000',
            fontFamily: 'var(--display)', fontSize: 76, padding: '4px 26px', textTransform: 'uppercase'}}>{s.labels[k]}</div> : null}
        </div>
      ))}
      <div style={{position: 'absolute', left: 0, right: 0, top: 954, height: 12, background: 'var(--accent)', boxShadow: '0 0 40px var(--accent)'}} />
    </AbsoluteFill>
  );
};

/** Real words from a document, typed out on a dark page while the camera drifts; the key part gets marked. */
const Quote: React.FC<{s: any; frames: number}> = ({s, frames}) => {
  const f = useCurrentFrame();
  const text: string = s.text ?? '';
  const n = Math.floor(interpolate(f, [2, Math.min(frames * 0.62, 50)], [6, text.length], clamp));
  const at = s.highlight ? text.toLowerCase().indexOf(String(s.highlight).toLowerCase()) : -1;
  const end = at + String(s.highlight ?? '').length;
  const mark = interpolate(f, [Math.min(frames * 0.62, 50), Math.min(frames * 0.62, 50) + 9], [0, 100], clamp);
  const cut = (a: number, b: number) => text.slice(a, Math.max(a, Math.min(b, n)));
  return (
    <AbsoluteFill style={{background: 'radial-gradient(1200px 1300px at 50% 40%, #1c1d24, #050507)', perspective: 1600}}>
      <div style={{position: 'absolute', left: 80, right: 80, top: 330, fontFamily: 'Georgia, "Times New Roman", serif', color: '#f4f1ea', fontSize: text.length > 110 ? 66 : 80,
        lineHeight: 1.28, transform: `rotateY(${-7 + (f / Math.max(1, frames)) * 6}deg) rotateX(4deg) scale(${1 + (f / Math.max(1, frames)) * 0.07})`}}>
        <div style={{fontFamily: 'var(--body)', fontSize: 36, fontWeight: 700, letterSpacing: 3, textTransform: 'uppercase', color: 'var(--accent)', marginBottom: 34}}>{s.source}</div>
        {'\u201c'}{at < 0 ? cut(0, text.length) : (<>{cut(0, at)}<span style={{backgroundImage: 'linear-gradient(var(--accent), var(--accent))', backgroundRepeat: 'no-repeat',
          backgroundSize: `${mark}% 100%`, padding: '0 6px', boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'}}>{cut(at, end)}</span>{cut(end, text.length)}</>)}
        {n >= text.length ? '\u201d' : <span style={{opacity: f % 10 < 6 ? 1 : 0}}>|</span>}
      </div>
    </AbsoluteFill>
  );
};

/** Lower-third name tag for a person speaking in their own voice. */
const NameTag: React.FC<{who: string; role?: string; y?: number}> = ({who, role, y}) => {
  const f = useCurrentFrame();
  const x = interpolate(f, [2, 12], [-700, 0], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <div style={{position: 'absolute', left: 60, top: y ?? 1180, transform: `translateX(${x}px)`}}>
      <div style={{display: 'inline-block', background: 'var(--accent)', color: '#fff', fontFamily: 'var(--display)', fontSize: 64,
        padding: '6px 22px', textTransform: 'uppercase', letterSpacing: 1}}>{who}</div>
      {role ? <div style={{marginTop: 6, display: 'inline-block', background: 'rgba(0,0,0,0.75)', color: '#fff', fontSize: 38,
        fontWeight: 700, padding: '6px 22px'}}>{role}</div> : null}
    </div>
  );
};

const Video: React.FC<{s: any; frames: number}> = ({s, frames}) => {
  const f = useCurrentFrame();
  // A long shot never sits still: it jumps closer or wider about every 0.9 seconds, like a new cut.
  const STEP = 27;
  const steps = [1.06, 1.24, 1.12, 1.32];
  const k = Math.min(Math.floor(f / STEP), Math.max(0, Math.floor(frames / STEP) - 1));
  const z = s.steady ? 1.06 : steps[k % 4] + ((f - k * STEP) / STEP) * 0.035;
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <OffthreadVideo
        src={url(s.src)}
        muted
        startFrom={Math.round((s.start ?? 0) * 30)}
        style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.focus ?? '50% 50%', transform: `scale(${z})`,
          transformOrigin: s.zoom ?? '50% 38%', filter: 'contrast(1.12) saturate(1.12)'}}
      />
      {s.circle ? <Ring c={s.circle} /> : null}
      <Overlay s={s} />
      {s.who ? <NameTag who={s.who} role={s.role} y={s.whoY} /> : null}
    </AbsoluteFill>
  );
};

const Photo: React.FC<{s: any; frames: number}> = ({s, frames}) => {
  const f = useCurrentFrame();
  const p = f / Math.max(1, frames);
  const move = s.move ?? 'in';
  const z = move === 'out' ? 1.25 - p * 0.15 : 1.08 + p * 0.17;
  const x = move === 'left' ? -p * 60 : move === 'right' ? p * 60 : 0;
  return (
    <AbsoluteFill style={{overflow: 'hidden', backgroundColor: '#000'}}>
      {/* blurred copy fills the frame when a landscape photo is shown whole */}
      <Img src={url(s.src)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover',
        filter: 'blur(40px) brightness(0.45)', transform: 'scale(1.2)'}} />
      <Img src={url(s.src)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%',
        objectFit: s.fit ?? 'cover', objectPosition: s.focus ?? '50% 35%', transform: `translateX(${x}px) scale(${z})`}} />
      <Overlay s={s} />
    </AbsoluteFill>
  );
};

const Card: React.FC<{s: any; frames: number; seed: number}> = ({s, frames, seed}) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [0, 6], [0, 1], clamp);
  const rot = (random(seed) - 0.5) * 10;
  return (
    <AbsoluteFill style={{backgroundColor: '#0b0b0d', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{width: 820, padding: 22, paddingBottom: s.label ? 90 : 22, background: '#f3f1ea', borderRadius: 6,
        boxShadow: '0 40px 120px rgba(0,0,0,0.8)', transform: `rotate(${rot}deg) scale(${1.3 - t * 0.3 + (f / Math.max(1, frames)) * 0.05})`, opacity: t}}>
        <Img src={url(s.src)} style={{width: '100%', height: 900, objectFit: 'cover', objectPosition: s.focus ?? '50% 35%', display: 'block'}} />
        {s.label ? <div style={{position: 'absolute', bottom: 20, left: 0, right: 0, textAlign: 'center', color: '#111',
          fontFamily: 'var(--display)', fontSize: 58, letterSpacing: 2, textTransform: 'uppercase'}}>{s.label}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

const Headline: React.FC<{s: any; frames: number}> = ({s, frames}) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [0, 7], [0, 1], clamp);
  const sweep = interpolate(f, [8, Math.min(frames - 2, 26)], [0, 100], clamp);
  const text: string = s.text ?? '';
  const hi: string = s.highlight ?? '';
  const at = hi ? text.toLowerCase().indexOf(hi.toLowerCase()) : -1;
  const before = at >= 0 ? text.slice(0, at) : text;
  const mid = at >= 0 ? text.slice(at, at + hi.length) : '';
  const after = at >= 0 ? text.slice(at + hi.length) : '';
  return (
    <AbsoluteFill style={{backgroundColor: '#e9e6df', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{width: 940, transform: `scale(${1.25 - t * 0.25 + (f / Math.max(1, frames)) * 0.06})`, opacity: t,
        fontFamily: 'Georgia, "Times New Roman", serif', color: '#151515'}}>
        <div style={{fontFamily: 'var(--body)', fontWeight: 700, fontSize: 40, letterSpacing: 3, textTransform: 'uppercase',
          borderBottom: '3px solid #151515', paddingBottom: 18, marginBottom: 34, display: 'flex', justifyContent: 'space-between'}}>
          <span>{s.source}</span>
          <span style={{fontWeight: 500, opacity: 0.6}}>{s.date ?? ''}</span>
        </div>
        <div style={{fontSize: text.length > 90 ? 64 : 78, lineHeight: 1.18, fontWeight: 700}}>
          {before}
          {mid ? (
            <span style={{backgroundImage: 'linear-gradient(#ff9b1a, #ff9b1a)', backgroundRepeat: 'no-repeat',
              backgroundSize: `${sweep}% 100%`, padding: '0 6px'}}>{mid}</span>
          ) : null}
          {after}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Word: React.FC<{s: any; frames: number}> = ({s, frames}) => {
  const f = useCurrentFrame();
  const punch = interpolate(f, [0, 5], [1.6, 1], clamp) + (f / Math.max(1, frames)) * 0.08;
  const shake = f < 5 ? (random(`w${f}`) - 0.5) * 24 : 0;
  const text: string = s.text ?? '';
  const longest = Math.max(...text.split(/\s+/).map((w) => w.length));
  const size = Math.min(260, Math.floor(1750 / Math.max(4, longest)), text.length > 14 ? 160 : 260);
  return (
    <AbsoluteFill style={{backgroundColor: s.bg ?? '#050505', alignItems: 'center', justifyContent: 'center', flexDirection: 'column'}}>
      <div style={{fontFamily: 'var(--display)', fontSize: size, lineHeight: 0.95, color: s.color ?? '#fff', textAlign: 'center',
        textTransform: 'uppercase', padding: '0 60px', transform: `translateX(${shake}px) scale(${punch})`,
        textShadow: `${shake / 3}px 0 0 rgba(255,0,60,0.7), ${-shake / 3}px 0 0 rgba(0,220,255,0.7)`}}>
        {text}
      </div>
      {s.sub ? <div style={{marginTop: 40, fontSize: 46, fontWeight: 600, color: 'var(--accent)', letterSpacing: 2,
        textTransform: 'uppercase'}}>{s.sub}</div> : null}
    </AbsoluteFill>
  );
};

/** Film look over every shot: grain, vignette and a 2-frame flash on each cut. */
export const FilmLook: React.FC<{cut: number; soft?: boolean}> = ({cut, soft}) => {
  const f = useCurrentFrame();
  const flash = cut === 0 ? 0 : interpolate(f - cut, [0, 3], [0.1, 0], clamp);   // never on a first frame: it must be crisp
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <svg width="1080" height="1920" style={{position: 'absolute', inset: 0, opacity: 0.16, mixBlendMode: 'overlay'}}>
        <filter id={`grain${f % 4}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={f % 4} />
        </filter>
        <rect width="1080" height="1920" filter={`url(#grain${f % 4})`} />
      </svg>
      {soft ? null : <AbsoluteFill style={{background: 'radial-gradient(1100px 1500px at 50% 45%, transparent 50%, rgba(0,0,0,0.75) 100%)'}} />}
      {soft ? null : <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.45) 0%, transparent 18%, transparent 62%, rgba(0,0,0,0.55) 100%)'}} />}
      <AbsoluteFill style={{backgroundColor: '#fff', opacity: flash}} />
    </AbsoluteFill>
  );
};

const norm = (w: string) => w.toLowerCase().replace(/[^a-z0-9$%]/g, '');
const ease = (x: number) => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
const TRANS = 6; // frames a transition lasts

/** When each shot starts: by weight, snapped to the nearest spoken word so cuts land on the voice;
 *  a shot with "on": "<word>" starts exactly when that word is said. */
const shotStarts = (shots: any[], frames: number, words: {text: string; startMs: number}[]) => {
  const weights = shots.map((s) => s.weight ?? 1);
  const total = weights.reduce((a, b) => a + b, 0);
  const wf = words.map((w) => Math.round((w.startMs / 1000) * 30));
  let acc = 0;
  const starts: number[] = [];
  shots.forEach((s, k) => {
    let st = Math.round((acc / total) * frames);
    acc += weights[k];
    if (k > 0) {
      const named = s.on ? words.findIndex((w, j) => norm(w.text) === norm(s.on) && wf[j] > starts[k - 1] + 6) : -1;
      if (named >= 0) st = wf[named];
      else if (wf.length) {
        const near = wf.reduce((b, x) => (Math.abs(x - st) < Math.abs(b - st) ? x : b), wf[0]);
        if (Math.abs(near - st) < 18 && near > starts[k - 1] + 8) st = near;
      }
      st = Math.max(st, starts[k - 1] + 8);
    } else st = 0;
    starts.push(Math.min(st, frames - 4));
  });
  return starts;
};

const kindOf = (s: any) => s.kind ?? (s.src && /\.(mp4|webm|mov)$/i.test(s.src) ? 'video' : s.src ? 'photo' : 'word');

const transitionOf = (s: any, k: number, look = '') =>
  s.transition ?? (look === 'reel' ? (['cutout', 'versus'].includes(kindOf(s)) ? 'cut' : s.tint === 'red' ? 'cut' : ['drop', 'split', 'push', 'dive'][k % 4]) : (['glow', 'gauge', 'calendar', 'ratio', 'tv'].includes(kindOf(s)) ? 'cut' : ['article', 'file'].includes(kindOf(s)) ? 'slide' : kindOf(s) === 'word' ? 'zoom' : ['headline', 'quote', 'page'].includes(kindOf(s)) ? 'slide' : kindOf(s) === 'letters' ? 'cut' : ['whip', 'spin', 'zoom', 'flash'][k % 4]));

/** The one sound of a shot: what the picture does, or else a soft swish on the cut. Never two at once, all at one level. */
const soundOf = (shots: any[], k: number, seed: number, look = '') => {
  const s = shots[k];
  const kind = kindOf(s);
  const firstNumber = shots.findIndex((x) => x.text && /\d/.test(x.text));
  const t = k > 0 ? transitionOf(s, k, look) : '';
  if (look === 'reel') return s.sfx ?? (kind === 'headline' ? 'paper' : ['whoosh', 'swish1', 'suck', 'swish2', 'cut2', 'swish3'][(k + seed) % 6]);
  return s.sfx ?? (s.circle ? 'scribble' : kind === 'quote' ? 'typing' : kind === 'grid' ? 'shutter'
    : ['headline', 'card', 'page', 'paper', 'letters'].includes(kind) ? 'paper'
    : s.hit ?? (kind === 'word' || firstNumber === k) ? 'sub' : t === 'flash' ? 'shutter' : t === 'whip' ? 'whoosh' : `cut${((k + seed) % 3) + 1}`);
};

export const DocScene: React.FC<SceneProps> = ({props, frames, words}) => {
  const f = useCurrentFrame();
  const look = useContext(Look);
  const reel = look === 'reel';
  const shots: any[] = props.shots ?? [];
  if (!shots.length) return null;
  const starts = shotStarts(shots, frames, words ?? []);
  let i = starts.length - 1;
  while (i > 0 && f < starts[i]) i--;
  const end = (k: number) => (k + 1 < starts.length ? starts[k + 1] : frames);
  const lf = f - starts[i];
  const tr = transitionOf(shots[i], reel ? i + (props._i ?? 0) : i, look);
  const T = reel ? 9 : TRANS;
  const inTrans = i > 0 && lf < T && (!reel || tr !== 'cut');
  const p = ease(lf / T);
  // In the reel look a new scene also arrives with the camera still moving (the first frame of the video stays crisp).
  const enter = reel && i === 0 && (props._i ?? 0) > 0 && lf < T && !['cutout', 'versus'].includes(kindOf(shots[0]));
  const dir = i % 2 ? 1 : -1;

  let curStyle: React.CSSProperties = {};
  let prevStyle: React.CSSProperties = {};
  const m = 1 - p;                                                   // how much of the move is left
  let smear = {x: 0, y: 0, split: 0};
  if (enter) {
    const up = (props._i ?? 0) % 2;
    smear = {x: up ? 0 : m * 60, y: up ? m * 70 : 0, split: m * 26};
    curStyle = {transform: `scale(${1 + m * 0.45}) translate(${up ? 0 : m * 150}px, ${up ? m * 210 : 0}px)`, filter: `url(#${m > 0.35 ? 'smear' : 'split'}) brightness(${1 + m * 0.5})`};
  } else if (inTrans && reel && ['drop', 'push', 'split', 'dive'].includes(tr)) {
    if (tr === 'drop') {                                             // the old picture is thrown up, the new one rushes in from below
      smear = {x: 0, y: m * 80, split: 0};
      curStyle = {transform: `translateY(${m * 1920}px)`, filter: 'url(#smear)'};
      prevStyle = {transform: `translateY(${-p * 1920}px)`, filter: 'url(#smear)'};
    } else if (tr === 'push') {
      smear = {x: m * 80, y: 0, split: 0};
      curStyle = {transform: `translateX(${dir * m * 1080}px)`, filter: 'url(#smear)'};
      prevStyle = {transform: `translateX(${-dir * p * 1080}px)`, filter: 'url(#smear)'};
    } else if (tr === 'split') {                                     // colours tear apart and snap together
      smear = {x: 0, y: 0, split: m * 70};
      curStyle = {filter: `url(#split) brightness(${1 + m * 0.7})`, transform: `scale(${1 + m * 0.16}) translateX(${(random(`t${f}`) - 0.5) * 50 * m}px)`};
    } else {                                                         // dive: through the old picture into the new one
      curStyle = {transform: `scale(${1.7 - 0.7 * p})`, filter: `blur(${m * 14}px)`, opacity: Math.min(1, p * 1.8)};
      prevStyle = {transform: `scale(${1 + p * 1.4})`, filter: `blur(${p * 16}px)`};
    }
  } else if (inTrans) {
    if (tr === 'whip') {
      curStyle = {transform: `translateX(${dir * (1 - p) * 1080}px)`, filter: `blur(${(1 - p) * 22}px)`};
      prevStyle = {transform: `translateX(${-dir * p * 1080}px)`, filter: `blur(${p * 22}px)`};
    } else if (tr === 'zoom') {
      curStyle = {transform: `scale(${1.35 - 0.35 * p})`, filter: `blur(${(1 - p) * 16}px)`, opacity: p};
      prevStyle = {transform: `scale(${1 + 0.25 * p})`, filter: `blur(${p * 10}px)`};
    } else if (tr === 'spin') {
      curStyle = {transform: `rotate(${dir * (1 - p) * 14}deg) scale(${1.5 - 0.5 * p})`, filter: `blur(${(1 - p) * 14}px)`};
      prevStyle = {opacity: 1 - p};
    } else if (tr === 'flash') {
      curStyle = {filter: `brightness(${1 + (1 - p) * 2.6})`, transform: `scale(${1.12 - 0.12 * p})`};
    } else if (tr === 'cut') {
      curStyle = {};
    } else if (tr === 'slide') {
      curStyle = {transform: `translateY(${(1 - p) * 1920}px)`};
      prevStyle = {transform: `translateY(${-p * 500}px)`, filter: `brightness(${1 - p * 0.6})`};
    } else if (tr === 'glitch') {
      const j = (random(`g${f}`) - 0.5) * 60 * (1 - p);
      curStyle = {transform: `translate(${j}px, ${-j / 3}px)`, filter: `hue-rotate(${(1 - p) * 90}deg) contrast(${1 + (1 - p)})`,
        opacity: lf % 2 === 0 || p > 0.6 ? 1 : 0.3};
    } else {
      curStyle = {opacity: p};
    }
  }
  return (
    <AbsoluteFill style={{backgroundColor: '#000', overflow: 'hidden'}}>
      {smear.x || smear.y || smear.split ? <Smear {...smear} /> : null}
      {inTrans ? (
        <AbsoluteFill style={prevStyle}>
          <ShotAt s={shots[i - 1]} len={end(i - 1) - starts[i - 1] + T} seed={i - 1} from={starts[i - 1]} words={words ?? []} />
        </AbsoluteFill>
      ) : null}
      <AbsoluteFill style={curStyle}>
        <ShotAt s={shots[i]} len={end(i) - starts[i]} seed={i} from={starts[i]} words={words ?? []} />
      </AbsoluteFill>
      <FilmLook cut={reel ? 0 : starts[i]} soft={reel} />
      {starts.map((st, k) => (
        <Sequence key={k} from={st} durationInFrames={75} layout="none">
          <Audio src={staticFile(`sfx/${soundOf(shots, k, reel ? props._i ?? 0 : frames, look)}.wav`)} volume={sfxLevel(soundOf(shots, k, reel ? props._i ?? 0 : frames, look))} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

/** Renders one shot with its own clock starting at its start frame. */
const ShotAt: React.FC<{s: any; len: number; seed: number; from: number; words: Timed}> = ({s, len, seed, from, words}) => {
  const kind = kindOf(s);
  const look = useContext(Look);
  const Set = SETS[kind];
  if (Set) return <Sequence from={from} durationInFrames={len} layout="none"><Set s={s} frames={len} words={words} from={from} /></Sequence>;
  const Comp =
    kind === 'video' ? (look === 'reel' ? <><ReelVideo s={s} frames={len} />{s.who ? <NameTag who={s.who} role={s.role} y={s.whoY} /> : null}</> : <Video s={s} frames={len} />) :
    kind === 'card' ? <Card s={s} frames={len} seed={seed} /> :
    kind === 'headline' ? <Headline s={s} frames={len} /> :
    kind === 'word' ? <Word s={s} frames={len} /> :
    kind === 'grid' ? <Grid s={s} frames={len} /> :
    kind === 'split' ? <Split s={s} frames={len} /> :
    kind === 'quote' ? <Quote s={s} frames={len} /> :
    <Photo s={s} frames={len} />;
  return <Sequence from={from} durationInFrames={len} layout="none">{s.look === 'film' ? <Film>{Comp}</Film> : look === 'case' && s.look !== 'plain' && ['video', 'photo', 'grid', 'split'].includes(kind) ? <Cold look={s.look}>{Comp}</Cold> : Comp}<BigWords s={s} words={words} from={from} /></Sequence>;
};
