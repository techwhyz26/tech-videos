import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, interpolate, random, staticFile, useCurrentFrame} from 'remotion';
import type {SceneProps} from '../types';
import {clamp} from '../theme';

/**
 * Documentary scene: real footage cut fast, like news-explainer shorts.
 * props.shots: a list, shown one after another, splitting the scene's time evenly (or by "weight"):
 *   {kind: "video", src, start?, focus?}        full-screen clip, muted (start = second to start from)
 *   {kind: "photo", src, focus?, move?}         full-screen photo with a slow push ("in" | "out" | "left" | "right")
 *   {kind: "card",  src, label?}                photo framed on black, tilted, like a print on a desk
 *   {kind: "headline", source, text, highlight?, date?}  a real headline on a paper card, marker sweeps
 *   {kind: "word", text, sub?}                  one huge word or number punching in
 * src is a path under public/ ("videos/<slug>/media/x.jpg") or an https URL. focus is a CSS
 * object-position like "50% 30%" (keep faces in frame).
 */
const url = (src: string) => (/^https?:/.test(src) ? src : staticFile(src));

/** Big number or phrase laid over footage (shot.text, optional shot.sub and shot.color). */
const Overlay: React.FC<{s: any}> = ({s}) => {
  const f = useCurrentFrame();
  if (!s.text) return null;
  const punch = interpolate(f, [0, 5], [1.5, 1], clamp);
  const text: string = s.text;
  const longest = Math.max(...text.split(/\s+/).map((w) => w.length));
  const size = Math.min(230, Math.floor(1650 / Math.max(4, longest)), text.length > 14 ? 150 : 230);
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', flexDirection: 'column',
      background: 'radial-gradient(900px 600px at 50% 50%, rgba(0,0,0,0.55), transparent 75%)'}}>
      <div style={{fontFamily: 'var(--display)', fontSize: size, lineHeight: 0.95, color: s.color ?? '#fff', textAlign: 'center',
        textTransform: 'uppercase', padding: '0 50px', transform: `scale(${punch})`, textShadow: '0 8px 40px rgba(0,0,0,0.9)'}}>{text}</div>
      {s.sub ? <div style={{marginTop: 26, fontSize: 48, fontWeight: 700, color: 'var(--accent)', letterSpacing: 3,
        textTransform: 'uppercase', textShadow: '0 4px 20px rgba(0,0,0,0.9)'}}>{s.sub}</div> : null}
    </AbsoluteFill>
  );
};

const Video: React.FC<{s: any; frames: number}> = ({s, frames}) => {
  const f = useCurrentFrame();
  const z = 1.08 + (f / Math.max(1, frames)) * 0.1;
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <OffthreadVideo
        src={url(s.src)}
        muted
        startFrom={Math.round((s.start ?? 0) * 30)}
        style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.focus ?? '50% 50%', transform: `scale(${z})`}}
      />
      <Overlay s={s} />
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
export const FilmLook: React.FC<{cut: number}> = ({cut}) => {
  const f = useCurrentFrame();
  const flash = interpolate(f - cut, [0, 1.5], [0.16, 0], clamp);
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <svg width="1080" height="1920" style={{position: 'absolute', inset: 0, opacity: 0.16, mixBlendMode: 'overlay'}}>
        <filter id={`grain${f % 4}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={f % 4} />
        </filter>
        <rect width="1080" height="1920" filter={`url(#grain${f % 4})`} />
      </svg>
      <AbsoluteFill style={{background: 'radial-gradient(1100px 1500px at 50% 45%, transparent 50%, rgba(0,0,0,0.75) 100%)'}} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.45) 0%, transparent 18%, transparent 62%, rgba(0,0,0,0.55) 100%)'}} />
      <AbsoluteFill style={{backgroundColor: '#fff', opacity: flash}} />
    </AbsoluteFill>
  );
};

export const DocScene: React.FC<SceneProps> = ({props, frames}) => {
  const f = useCurrentFrame();
  const shots: any[] = props.shots ?? [];
  if (!shots.length) return null;
  const weights = shots.map((s) => s.weight ?? 1);
  const total = weights.reduce((a, b) => a + b, 0);
  let acc = 0;
  const starts = weights.map((w) => {
    const st = Math.round((acc / total) * frames);
    acc += w;
    return st;
  });
  let i = starts.length - 1;
  while (i > 0 && f < starts[i]) i--;
  const s = shots[i];
  const len = (i + 1 < starts.length ? starts[i + 1] : frames) - starts[i];
  const local = <ShotAt s={s} len={len} seed={i} from={starts[i]} />;
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      {local}
      <FilmLook cut={starts[i]} />
    </AbsoluteFill>
  );
};

/** Renders one shot with its own clock starting at 0. */
const ShotAt: React.FC<{s: any; len: number; seed: number; from: number}> = ({s, len, seed, from}) => {
  const kind = s.kind ?? (s.src && /\.(mp4|webm|mov)$/i.test(s.src) ? 'video' : s.src ? 'photo' : 'word');
  const Comp =
    kind === 'video' ? <Video s={s} frames={len} /> :
    kind === 'card' ? <Card s={s} frames={len} seed={seed} /> :
    kind === 'headline' ? <Headline s={s} frames={len} /> :
    kind === 'word' ? <Word s={s} frames={len} /> :
    <Photo s={s} frames={len} />;
  return <Sequence from={from} durationInFrames={len} layout="none">{Comp}</Sequence>;
};
