import {sfxLevel} from '../sfx';
import React, {createContext, useContext} from 'react';
import {AbsoluteFill, Audio, Easing, Img, OffthreadVideo, Sequence, interpolate, random, staticFile, useCurrentFrame} from 'remotion';
import {loadFont as loadInterTight} from '@remotion/google-fonts/InterTight';
import {clamp} from '../theme';

/**
 * Built sets for the documentary style. Every "on" is a word the voice says; the thing happens on that word.
 *   {kind: "board", board: "<name in spec.boards>", cam: [{on?, to: "<item id>" | [x, y], zoom}], strings: [{from, to, on?}],
 *    cross: [ids], ring: "<id>"}         a cork evidence board the camera flies over; it stays the same all video long
 *   {kind: "letters", src, lines, red?}  huge letters on white paper with the footage playing inside them
 *   {kind: "page", src, name: [lines], text, mark}   a magazine page: portrait, big name, one line marked in red
 *   {kind: "count", src, to, from?, prefix?, suffix?, decimals?}  a number rolling up over footage
 *   {kind: "paper", title, names: [], source, mark}  the title page of a real paper
 * `big: [{t, on?, color?}]` on any footage shot stacks huge words in the picture, one per spoken word.
 */
export const heavy = loadInterTight('normal', {weights: ['500', '800', '900'], subsets: ['latin']}).fontFamily;
export const Boards = createContext<Record<string, any>>({});

export type Timed = {text: string; startMs: number}[];
export const url = (src: string) => (/^https?:/.test(src) ? src : staticFile(src));
export const key = (w: string) => w.toLowerCase().replace(/[^a-z0-9$%]/g, '');
export const RED = '#e3142a';
export const out = Easing.out(Easing.cubic);

/** Local frame (inside the shot) at which a word is said; `fallback` when it is not found. */
export const when = (words: Timed, from: number, on: string | undefined, fallback: number) => {
  if (!on) return fallback;
  const hit = words.find((w) => key(w.text) === key(on) && (w.startMs / 1000) * 30 >= from - 6);
  return hit ? Math.max(0, Math.round((hit.startMs / 1000) * 30) - from - 1) : fallback;
};

export const Hit: React.FC<{at: number; sfx: string; v: number}> = ({at, sfx, v}) => (
  <Sequence from={at} durationInFrames={50} layout="none"><Audio src={staticFile(`sfx/${sfx}.wav`)} volume={sfxLevel(sfx)} /></Sequence>
);

/** Biggest size at which a line still fits the width (capital widths of the heavy font, measured loosely). */
export const fit = (t: string, max = 340, width = 960) =>
  Math.min(max, width / Math.max(1, [...t.toUpperCase()].reduce((n, c) => n + ('WM'.includes(c) ? 0.92 : "I.,'-! ".includes(c) ? 0.31 : 0.67), 0)));

export const BigWords: React.FC<{s: any; words: Timed; from: number}> = ({s, words, from}) => {
  const f = useCurrentFrame();
  const items: any[] = s.big ?? [];
  if (!items.length) return null;
  const place = s.bigPos === 'top' ? {justifyContent: 'flex-start', paddingTop: 250} : s.bigPos === 'middle' ? {justifyContent: 'center'} : {justifyContent: 'flex-end', paddingBottom: s.bigPad ?? 540};
  return (
    <AbsoluteFill style={{...place, alignItems: 'center'}}>
      {items.map((b, k) => {
        const at = s.instant || (s.opening && k === 0) ? -20 : when(words, from, b.on ?? b.t.split(' ')[0], k * 7);
        const p = interpolate(f, [at, at + 6], [0, 1], {...clamp, easing: out});
        return (
          <React.Fragment key={k}>
            {at >= 0 ? <Hit at={at} sfx={k === items.length - 1 ? 'impact' : 'boom'} v={0.4} /> : null}
            <div style={{fontFamily: heavy, fontWeight: 900, fontSize: fit(b.t), lineHeight: 0.88, letterSpacing: '-0.05em', textTransform: 'uppercase', whiteSpace: 'nowrap',
              color: b.color === 'red' ? RED : b.color ?? '#f4efe6', opacity: p, transform: `scale(${1.55 - 0.55 * p + Math.max(0, f - at) * 0.0012})`,
              filter: p < 1 ? `blur(${(1 - p) * 14}px)` : undefined, textShadow: '0 14px 44px rgba(0,0,0,0.75), 0 2px 5px rgba(0,0,0,0.6)'}}>{b.t}</div>
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};

const Pin: React.FC<{x: number; y: number}> = ({x, y}) => (
  <div style={{position: 'absolute', left: x - 13, top: y - 13, width: 26, height: 26, borderRadius: 13, background: 'radial-gradient(circle at 35% 30%, #ff8a8a, #c3121f 55%, #6d0710)',
    boxShadow: '5px 9px 8px rgba(0,0,0,0.5)'}} />
);

export const Board: React.FC<{s: any; frames: number; words: Timed; from: number}> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const board = useContext(Boards)[s.board] ?? {items: []};
  const items: any[] = board.items;
  const find = (id: string) => items.find((i) => i.id === id);
  const spot = (to: any): [number, number] => (Array.isArray(to) ? to as [number, number] : [find(to)?.x ?? 540, find(to)?.y ?? 760]);
  const cam = (s.cam ?? [{to: [540, 860], zoom: 1}]).map((c: any, k: number) => ({...c, at: k ? when(words, from, c.on, Math.round((k / s.cam.length) * frames)) : -99, p: spot(c.to)}));
  let i = cam.length - 1;
  while (i > 0 && f < cam[i].at - 3) i--;
  const a = cam[Math.max(0, i - 1)], b = cam[i];
  const t = i === 0 ? 1 : interpolate(f, [b.at - 3, b.at + 9], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const mix = (x: number, y: number) => x + (y - x) * t;
  const cx = mix(a.p[0], b.p[0]), cy = mix(a.p[1], b.p[1]);
  const z = mix(a.zoom, b.zoom) * (1 - 0.18 * Math.sin(Math.PI * t) * (i ? 1 : 0)) * (1 + (f / Math.max(1, frames)) * (s.drift ?? 0.05));
  const moving = i > 0 && t > 0 && t < 1 ? Math.sin(Math.PI * t) : 0;
  const string = (l: any, k: number) => {
          const p1 = find(l.from), p2 = find(l.to);
          if (!p1 || !p2) return null;
          const y1 = p1.y - (p1.h ?? (p1.kind === 'photo' ? 340 : 170)) / 2 + 16, y2 = p2.y - (p2.h ?? (p2.kind === 'photo' ? 340 : 170)) / 2 + 16;
          const at = l.on ? when(words, from, l.on, 0) : -20;
          const p = interpolate(f, [at, at + 10], [1, 0], clamp);
          const d = `M${p1.x} ${y1} Q${(p1.x + p2.x) / 2} ${(y1 + y2) / 2 + 26} ${p2.x} ${y2}`;
          return (
            <g key={k} fill="none" strokeLinecap="round">
              <path d={d} stroke="rgba(0,0,0,0.35)" strokeWidth={6} transform="translate(8 14)" pathLength={1} strokeDasharray={1} strokeDashoffset={p} />
              <path d={d} stroke="#c8101f" strokeWidth={6} pathLength={1} strokeDasharray={1} strokeDashoffset={p} />
            </g>
          );
  };
  return (
    <AbsoluteFill style={{backgroundColor: '#3a2412', perspective: 1800, overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `rotateX(${s.steady ? 0 : 5}deg) rotateZ(${s.steady ? 0 : -1.6 + Math.sin(f / 40) * 0.8}deg) scale(1.08)`, filter: moving > 0.15 ? `blur(${moving * 9}px)` : undefined}}>
        <div style={{position: 'absolute', left: 540, top: 860, width: 0, height: 0, transform: `scale(${z}) translate(${-cx}px, ${-cy}px)`}}>
          <div style={{position: 'absolute', left: -1500, top: -1200, width: 4200, height: 4600, backgroundImage: `url(${staticFile('sets/cork.jpg')})`, backgroundSize: '900px 900px'}} />
          <svg style={{position: 'absolute', left: -1500, top: -1200, overflow: 'visible'}} width={4200} height={4600} viewBox="-1500 -1200 4200 4600">{(board.strings ?? []).map(string)}</svg>
          {items.map((it) => {
            const w = it.w ?? 280, h = it.h ?? (it.kind === 'photo' ? 340 : 170);
            const crossAt = (s.cross ?? []).includes(it.id) ? 4 + (s.cross as string[]).indexOf(it.id) * 3 : -1;
            const cross = crossAt < 0 ? 0 : interpolate(f, [crossAt, crossAt + 5], [0, 1], clamp);
            return (
              <div key={it.id} style={{position: 'absolute', left: it.x - w / 2, top: it.y - h / 2, width: w, height: h, transform: `rotate(${it.rot ?? 0}deg)`,
                backgroundImage: `url(${staticFile('sets/paper.jpg')})`, boxShadow: '10px 18px 26px rgba(0,0,0,0.5)', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center'}}>
                {it.kind === 'photo' ? (
                  <>
                    <div style={{position: 'absolute', left: 14, right: 14, top: 14, bottom: 62, overflow: 'hidden', background: '#1c1a18'}}>
                      {it.src ? <Img src={url(it.src)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
                        : <div style={{color: '#e9e0cc', fontFamily: heavy, fontWeight: 900, fontSize: 120, textAlign: 'center', lineHeight: `${h - 80}px`}}>{it.initials}</div>}
                    </div>
                    <div style={{position: 'absolute', bottom: 13, fontFamily: '"Courier New", monospace', fontWeight: 700, fontSize: Math.min(29, (w - 24) / (it.name.length * 0.6)), color: '#1d1a16', whiteSpace: 'nowrap'}}>{it.name}</div>
                  </>
                ) : it.src ? <Img src={url(it.src)} style={{width: '74%', height: '64%', objectFit: 'contain'}} />
                  : <div style={{fontFamily: heavy, fontWeight: 900, letterSpacing: '-0.04em', fontSize: Math.min(74, (w - 40) / (it.name.length * 0.58)), color: it.color ?? '#161412'}}>{it.name}</div>}
                {cross > 0 ? (
                  <svg viewBox="0 0 100 100" preserveAspectRatio="none" style={{position: 'absolute', inset: 10, width: w - 20, height: h - 20}}>
                    {['M8 10 L92 88', 'M91 9 L9 90'].map((d) => <path key={d} d={d} stroke={RED} strokeWidth={13} vectorEffect="non-scaling-stroke" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - cross} />)}
                  </svg>
                ) : null}
                {s.ring === it.id ? (
                  <svg viewBox="0 0 100 100" preserveAspectRatio="none" style={{position: 'absolute', left: -46, top: -46, width: w + 92, height: h + 92, overflow: 'visible'}}>
                    <path d="M62 4 C20 -2 0 24 3 54 C6 88 40 102 66 95 C96 86 104 50 92 26 C82 6 56 0 34 8" fill="none" stroke={RED} strokeWidth={10} vectorEffect="non-scaling-stroke" strokeLinecap="round" pathLength={1} strokeDasharray={1}
                      strokeDashoffset={interpolate(f, [8, 20], [1, 0], clamp)} />
                  </svg>
                ) : null}
              </div>
            );
          })}
          <svg style={{position: 'absolute', left: -1500, top: -1200, overflow: 'visible'}} width={4200} height={4600} viewBox="-1500 -1200 4200 4600">
            {(s.strings ?? []).map(string)}
          </svg>
          {items.map((it) => <Pin key={it.id} x={it.x} y={it.y - (it.h ?? (it.kind === 'photo' ? 340 : 170)) / 2 + 16} />)}
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'radial-gradient(900px 1200px at 50% 42%, rgba(255,205,130,0.16), rgba(20,8,0,0.62))'}} />
      {cam.slice(1).map((c: any, k: number) => <Hit key={k} at={Math.max(0, c.at - 3)} sfx={k % 2 ? 'swish2' : 'whoosh'} v={0.4} />)}
      {(s.strings ?? []).map((l: any, k: number) => <Hit key={`s${k}`} at={when(words, from, l.on, 0)} sfx="scribble" v={0.45} />)}
      {s.cross ? <Hit at={4} sfx="scribble" v={0.6} /> : null}
      <BigWords s={s} words={words} from={from} />
    </AbsoluteFill>
  );
};

export const Letters: React.FC<{s: any; frames: number; words: Timed; from: number}> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const lines: string[] = s.lines ?? [];
  const z = 1 + (f / Math.max(1, frames)) * 0.12;
  return (
    <AbsoluteFill style={{isolation: 'isolate', backgroundColor: '#fff'}}>
      <OffthreadVideo src={url(s.src)} muted startFrom={Math.round((s.start ?? 0) * 30)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.focus ?? '50% 50%', filter: 'contrast(1.2) brightness(0.8)'}} />
      <AbsoluteFill style={{mixBlendMode: 'screen', backgroundColor: '#f3efe7', alignItems: 'center', justifyContent: 'center', paddingBottom: 160}}>
        {lines.map((l, k) => {
          const at = when(words, from, s.on2?.[k], k * 6);
          const p = k === 0 ? 1 : interpolate(f, [at, at + 5], [0, 1], {...clamp, easing: out});
          return <div key={k} style={{fontFamily: heavy, fontWeight: 900, fontSize: fit(l, 640), lineHeight: 0.84, letterSpacing: '-0.05em', color: '#000', textTransform: s.keepCase ? 'none' : 'uppercase', whiteSpace: 'nowrap',
            opacity: p, transform: `scale(${z * (1.3 - 0.3 * p)})`}}>{l}</div>;
        })}
      </AbsoluteFill>
      {s.red ? (
        <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', paddingBottom: 160}}>
          {lines.map((l, k) => <div key={k} style={{fontFamily: heavy, fontWeight: 900, fontSize: fit(l, 640), lineHeight: 0.84, letterSpacing: '-0.05em', whiteSpace: 'nowrap', color: 'transparent', transform: `scale(${z})`}}>
            {[...l].map((c, j) => <span key={j} style={{color: c === s.red && j === l.lastIndexOf(s.red) && f >= when(words, from, s.redOn, 4) ? RED : 'transparent'}}>{c}</span>)}</div>)}
        </AbsoluteFill>
      ) : null}
      {s.red ? <Hit at={when(words, from, s.redOn, 4)} sfx="impact" v={0.5} /> : null}
    </AbsoluteFill>
  );
};

export const Page: React.FC<{s: any; frames: number; words: Timed; from: number}> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const g = f / Math.max(1, frames);
  const at = when(words, from, s.markOn, 14);
  const [a, m, b] = (() => { const k = s.mark ? s.text.indexOf(s.mark) : -1; return k < 0 ? [s.text ?? '', '', ''] : [s.text.slice(0, k), s.mark, s.text.slice(k + s.mark.length)]; })();
  return (
    <AbsoluteFill style={{backgroundImage: `url(${staticFile('sets/paper.jpg')})`, overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${1.04 + g * 0.09}) rotate(${-1.2 + g}deg)`}}>
        <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 1230, overflow: 'hidden'}}>
          <Img src={url(s.src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.focus ?? '50% 20%', filter: 'grayscale(1) contrast(1.3) sepia(0.18)', transform: `scale(${1.02 + g * 0.05})`}} />
          <AbsoluteFill style={{background: 'linear-gradient(180deg, transparent 45%, rgba(0,0,0,0.75))'}} />
        </div>
        <div style={{position: 'absolute', left: 84, top: 1210 - (s.name?.length ?? 1) * 190, fontFamily: heavy, fontWeight: 900, letterSpacing: '-0.05em', lineHeight: 0.9}}>
          {(s.name ?? []).map((l: string, k: number) => {
            const w0 = when(words, from, l, k * 6);
            const p = interpolate(f, [w0, w0 + 6], [0, 1], {...clamp, easing: out});
            return <div key={k} style={{fontSize: fit(l, 230, 880), color: '#f6f1e6', opacity: p, transform: `translateY(${(1 - p) * 70}px)`, whiteSpace: 'nowrap'}}>{l}</div>;
          })}
        </div>
        <div style={{position: 'absolute', left: 88, right: 88, top: 1290, fontFamily: heavy, fontWeight: 900, fontSize: 88, lineHeight: 1.05, letterSpacing: '-0.04em', color: '#171411'}}>
          {a}<span style={{backgroundImage: `linear-gradient(${RED}, ${RED})`, backgroundRepeat: 'no-repeat', backgroundSize: `${interpolate(f, [at, at + 9], [0, 100], clamp)}% 88%`, backgroundPosition: '0 60%', padding: '0 12px', margin: '0 -12px'}}>{m}</span>{b}
        </div>
      </AbsoluteFill>
      <Hit at={at} sfx="scribble" v={0.5} />
    </AbsoluteFill>
  );
};

export const Count: React.FC<{s: any; frames: number; words: Timed; from: number}> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const end = when(words, from, s.on2, Math.min(24, frames * 0.6));
  const p = interpolate(f, [0, Math.max(6, end)], [0, 1], {...clamp, easing: out});
  const v = (s.from ?? 0) + ((s.to ?? 0) - (s.from ?? 0)) * p;
  const num = `${s.prefix ?? ''}${v.toFixed(s.decimals ?? 0)}`;
  const done = interpolate(f, [end, end + 5], [0, 1], {...clamp, easing: out});
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <OffthreadVideo src={url(s.src)} muted startFrom={Math.round((s.start ?? 0) * 30)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.focus ?? '50% 50%', filter: 'brightness(0.5) contrast(1.15) sepia(0.25)', transform: `scale(${1.1 + (f / frames) * 0.12})`}} />
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', paddingBottom: 200, fontFamily: heavy, fontWeight: 900, letterSpacing: '-0.05em', lineHeight: 0.86, color: s.color ?? '#efe9b8', textShadow: '0 16px 50px rgba(0,0,0,0.8)'}}>
        <div style={{fontSize: fit(num, 460), fontVariantNumeric: 'tabular-nums', filter: p < 0.9 ? 'blur(2px)' : undefined, transform: `scale(${1 + done * 0.06})`}}>{num}</div>
        {s.suffix ? <div style={{fontSize: fit(s.suffix, 330), opacity: done, transform: `scale(${1.5 - 0.5 * done})`}}>{s.suffix}</div> : null}
      </AbsoluteFill>
      {[0, 1, 2, 3, 4, 5].map((k) => <Hit key={k} at={Math.round((k / 6) * end)} sfx="tick" v={0.3} />)}
      <Hit at={end} sfx="boom" v={0.6} />
    </AbsoluteFill>
  );
};

export const Paper: React.FC<{s: any; frames: number; words: Timed; from: number}> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const g = f / Math.max(1, frames);
  const p = interpolate(f, [0, 9], [0, 1], {...clamp, easing: out});
  const at = when(words, from, s.markOn, 12);
  return (
    <AbsoluteFill style={{backgroundColor: '#17120d', backgroundImage: 'radial-gradient(1000px 1200px at 50% 40%, #6a4526, #17100a)', perspective: 1700}}>
      <div style={{position: 'absolute', left: 60, right: 60, top: 250, height: 1500, backgroundImage: `url(${staticFile('sets/paper.jpg')})`, boxShadow: '0 40px 90px rgba(0,0,0,0.7)', padding: '110px 60px', boxSizing: 'border-box', textAlign: 'center',
        fontFamily: '"Times New Roman", Georgia, serif', color: '#14110e', transform: `translateY(${(1 - p) * 900}px) rotateX(${14 - g * 5}deg) rotateZ(${-4 + g * 2.5}deg) scale(${1.0 + g * 0.1})`}}>
        <div style={{borderTop: '9px solid #14110e', borderBottom: '3px solid #14110e', padding: '44px 0', fontSize: 104, fontWeight: 700, lineHeight: 1.02}}>
          <span style={{backgroundImage: `linear-gradient(rgba(227,20,42,0.85), rgba(227,20,42,0.85))`, backgroundRepeat: 'no-repeat', backgroundSize: `${interpolate(f, [at, at + 10], [0, 100], clamp)}% 100%`, WebkitBoxDecorationBreak: 'clone', boxDecorationBreak: 'clone'}}>{s.title}</span>
        </div>
        <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '30px 20px', marginTop: 60, fontSize: 41, fontWeight: 700}}>
          {(s.names ?? []).map((n: string, k: number) => <div key={n} style={{opacity: interpolate(f, [6 + k * 2, 10 + k * 2], [0, 1], clamp)}}>{n}<div style={{fontWeight: 400, fontSize: 30, opacity: 0.75}}>{s.org}</div></div>)}
        </div>
      </div>
      <Hit at={at} sfx="scribble" v={0.5} />
    </AbsoluteFill>
  );
};

/** Old film: black and white, a little flicker, fine scratches. */
export const Film: React.FC<{children: React.ReactNode}> = ({children}) => {
  const f = useCurrentFrame();
  const k = Math.floor(f / 2);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{filter: `grayscale(1) sepia(0.14) contrast(1.32) brightness(${0.94 + random(`fl${k}`) * 0.12})`, transform: `translateY(${(random(`j${k}`) - 0.5) * 5}px) scale(1.01)`}}>{children}</AbsoluteFill>
      {[0, 1].map((j) => random(`v${k}${j}`) > 0.45 ? <div key={j} style={{position: 'absolute', top: 0, bottom: 0, left: `${random(`x${Math.floor(f / 6)}${j}`) * 100}%`, width: 2, background: 'rgba(255,255,255,0.22)'}} /> : null)}
    </AbsoluteFill>
  );
};

/** The same as a list: every entry hides one spoken word (the first one that matches), so a word said twice is still captioned once. */
export const bigList = (props: any): string[] => {
  const hide: string[] = [];
  for (const s of props?.shots ?? []) {
    if (s.hide) hide.push(...s.hide.map(key));
    else {
      for (const r of [...(s.rows ?? []), ...(s.big ?? [])]) if (r.t) hide.push(...r.t.split(' ').map(key));
      for (const n of s.name ?? []) hide.push(key(n));
    }
  }
  return hide.filter(Boolean);
};

/** Words a scene already shows huge in the picture: the small captions leave them out. */
export const shownBig = (props: any): Set<string> => {
  const hide = new Set<string>();
  for (const s of props?.shots ?? []) {
    for (const b of s.big ?? []) for (const w of [b.on ?? '', ...(b.hide ?? b.t.split(' '))]) hide.add(key(w));
    for (const n of s.name ?? []) hide.add(key(n));
    for (const r of s.rows ?? []) if (r.t) for (const w of [r.on || '', ...(r.hide ?? r.t.split(' '))]) hide.add(key(w));
    for (const h of s.hide ?? []) hide.add(key(h));
  }
  hide.delete('');
  return hide;
};
