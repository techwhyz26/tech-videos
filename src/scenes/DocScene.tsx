import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, Easing, random, staticFile, useCurrentFrame} from 'remotion';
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

/** Lower-third name tag for a person speaking in their own voice. */
const NameTag: React.FC<{who: string; role?: string}> = ({who, role}) => {
  const f = useCurrentFrame();
  const x = interpolate(f, [2, 12], [-700, 0], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <div style={{position: 'absolute', left: 60, top: 1180, transform: `translateX(${x}px)`}}>
      <div style={{display: 'inline-block', background: 'var(--accent)', color: '#fff', fontFamily: 'var(--display)', fontSize: 64,
        padding: '6px 22px', textTransform: 'uppercase', letterSpacing: 1}}>{who}</div>
      {role ? <div style={{marginTop: 6, display: 'inline-block', background: 'rgba(0,0,0,0.75)', color: '#fff', fontSize: 38,
        fontWeight: 700, padding: '6px 22px'}}>{role}</div> : null}
    </div>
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
      {s.who ? <NameTag who={s.who} role={s.role} /> : null}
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
  const flash = interpolate(f - cut, [0, 3], [0.1, 0], clamp);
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

const norm = (w: string) => w.toLowerCase().replace(/[^a-z0-9$%]/g, '');
const ease = (x: number) => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
const TRANS = 8; // frames a transition lasts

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

const transitionOf = (s: any, k: number) =>
  s.transition ?? (kindOf(s) === 'word' ? 'zoom' : kindOf(s) === 'headline' ? 'slide' : k % 2 === 0 ? 'zoom' : 'whip');

/** Sounds for one shot: a soft swish on every cut (three variants so it never repeats), a sub drop on the
 * scene's first big number or punch word, paper for headline and card shots. */
const sounds = (shots: any[], k: number, seed: number) => {
  const out: [string, number][] = [];
  out.push([`sfx/cut${((k + seed) % 3) + 1}.wav`, 0.3]);
  const s = shots[k];
  const kind = kindOf(s);
  const firstNumber = shots.findIndex((x) => x.text && /\d/.test(x.text));
  if (s.hit ?? (kind === 'word' || firstNumber === k)) out.push(['sfx/sub.wav', 0.55]);
  if (kind === 'headline' || kind === 'card') out.push(['sfx/paper.wav', 0.4]);
  return out;
};

export const DocScene: React.FC<SceneProps> = ({props, frames, words}) => {
  const f = useCurrentFrame();
  const shots: any[] = props.shots ?? [];
  if (!shots.length) return null;
  const starts = shotStarts(shots, frames, words ?? []);
  let i = starts.length - 1;
  while (i > 0 && f < starts[i]) i--;
  const end = (k: number) => (k + 1 < starts.length ? starts[k + 1] : frames);
  const lf = f - starts[i];
  const tr = transitionOf(shots[i], i);
  const inTrans = i > 0 && lf < TRANS;
  const p = ease(lf / TRANS);
  const dir = i % 2 ? 1 : -1;

  let curStyle: React.CSSProperties = {};
  let prevStyle: React.CSSProperties = {};
  if (inTrans) {
    if (tr === 'whip') {
      curStyle = {transform: `translateX(${dir * (1 - p) * 1080}px)`, filter: `blur(${(1 - p) * 22}px)`};
      prevStyle = {transform: `translateX(${-dir * p * 1080}px)`, filter: `blur(${p * 22}px)`};
    } else if (tr === 'zoom') {
      curStyle = {transform: `scale(${1.35 - 0.35 * p})`, filter: `blur(${(1 - p) * 16}px)`, opacity: p};
      prevStyle = {transform: `scale(${1 + 0.25 * p})`, filter: `blur(${p * 10}px)`};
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
      {inTrans ? (
        <AbsoluteFill style={prevStyle}>
          <ShotAt s={shots[i - 1]} len={end(i - 1) - starts[i - 1] + TRANS} seed={i - 1} from={starts[i - 1]} />
        </AbsoluteFill>
      ) : null}
      <AbsoluteFill style={curStyle}>
        <ShotAt s={shots[i]} len={end(i) - starts[i]} seed={i} from={starts[i]} />
      </AbsoluteFill>
      <FilmLook cut={starts[i]} />
      {starts.map((st, k) => (
        <Sequence key={k} from={st} durationInFrames={75} layout="none">
          {sounds(shots, k, frames).map(([src, v], j) => <Audio key={j} src={staticFile(src)} volume={v} />)}
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

/** Renders one shot with its own clock starting at its start frame. */
const ShotAt: React.FC<{s: any; len: number; seed: number; from: number}> = ({s, len, seed, from}) => {
  const kind = kindOf(s);
  const Comp =
    kind === 'video' ? <Video s={s} frames={len} /> :
    kind === 'card' ? <Card s={s} frames={len} seed={seed} /> :
    kind === 'headline' ? <Headline s={s} frames={len} /> :
    kind === 'word' ? <Word s={s} frames={len} /> :
    <Photo s={s} frames={len} />;
  return <Sequence from={from} durationInFrames={len} layout="none">{Comp}</Sequence>;
};
