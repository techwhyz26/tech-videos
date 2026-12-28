import React from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, interpolate, random, useCurrentFrame} from 'remotion';
import {clamp} from '../theme';
import {Hit, RED, heavy, url, when, type Timed} from './DocSets';
import {mono, punch} from './DocCase';

/**
 * The "reel" look ("look": "reel" in the spec): real footage in layers. The subject is cut out (tools/cutout.py), so huge words stand
 * BEHIND it; one film grade over everything; motion-blur transitions; hovering captions that change place.
 * Every "on" is a word the voice says; the thing happens on that word.
 *   {kind: "depth", src, fg, start?, rows: [{t, on?, color?}], y?, tint?, zoom?}   a clip with huge words between background and subject (fg = the clip's -fg.webm)
 *   {kind: "cutout", bg, bgStart?, fg, name: [words], nameOn?, tag?, role?, roleOn?, x?, y?, size?}   a person or thing cut out: white shape, then the picture, the name behind the head
 *   {kind: "versus", bg, left: {fg, label, on?}, right: {fg, label, on?}}   two cut-outs side by side; the second one stays a dark shape until its word
 *   {kind: "engines", src, start?, litOn?, deadOn?, swapOn?, note}   the rocket's 33 engines as lights: one stays dark, another takes over
 *   {kind: "map", src, box: [lon0, lat0, lon1, lat1], route: [[lon, lat], ...], pins: [{lon, lat, t, on?}], target: {lon, lat, t}}   a real satellite map; the route draws itself
 *   {kind: "clock", src, start?, from, to, label}   mission clock racing (seconds) over footage, with an orbit ring
 *   {kind: "choice", a: {src, start?, focus?, t, on?}, b: {...}}   two ways to go; the picture leans to the one being spoken
 *   {kind: "cta", src, start?, comment: [text, on], like: on, subscribe: on}   comment, like and subscribe, each pressed on its word
 * Any video shot in this look may have `tint: "bw"` (black and white that turns into colour) or `"red"` (a red flash first), `shake: true`,
 * `hud: {x, y, w, h, label}` (tracking corners, percent of the frame) and `read: {label, from, to, unit, decimals}` (a live read-out),
 * `lift: 1.8` (a dark clip made brighter), `sat: 1.4` (fire stays orange).
 */
type P = {s: any; frames: number; words: Timed; from: number};
const out = Easing.out(Easing.cubic);
const snap = Easing.bezier(0.16, 1, 0.3, 1);
const PALE = '#f3efe6';
export const GRADE = 'saturate(0.8) contrast(1.2) brightness(0.9)';

/** Film grade on top of a finished shot: cold shadows, dark edges. */
export const Top: React.FC = () => (
  <>
    <AbsoluteFill style={{backgroundColor: '#1d6b86', mixBlendMode: 'soft-light', opacity: 0.55}} />
    <AbsoluteFill style={{background: 'radial-gradient(900px 1300px at 50% 46%, transparent 45%, rgba(0,4,8,0.62) 100%)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,6,12,0.55) 0%, transparent 26%, transparent 60%, rgba(0,5,9,0.72) 100%)'}} />
  </>
);

/** Black and white that turns into colour, or a red flash that does. */
const tintOf = (s: any, f: number) => {
  const base = `${GRADE}${s.lift ? ` brightness(${s.lift}) contrast(1.12)` : ''}${s.sat ? ` saturate(${s.sat})` : ''}`;   // lift: for dark clips; sat: for fire
  if (!s.tint) return base;
  return `grayscale(${interpolate(f, s.tint === 'red' ? [3, 9] : [6, 22], [1, 0], clamp)}) ${base}`;
};
const RedFlash: React.FC<{on: boolean}> = ({on}) => {
  const f = useCurrentFrame();
  const o = on ? interpolate(f, [0, 3, 9], [1, 0.85, 0], clamp) : 0;
  return o ? <AbsoluteFill style={{backgroundColor: '#e3142a', mixBlendMode: 'multiply', opacity: o}} /> : null;
};

/** Slow push with a little hand-held life; optional shake that dies away (engines, impacts). */
const camera = (f: number, frames: number, s: any) => {
  const g = f / Math.max(1, frames);
  const z = (s.zoom ?? 1.05) + g * (s.push ?? 0.1);
  const k = s.shake ? 9 : 0;
  const x = Math.sin(f / 23) * 5 + (random(`sx${f}`) - 0.5) * k, y = Math.cos(f / 19) * 5 + (random(`sy${f}`) - 0.5) * k;
  return {z, x, y};
};

/** Row size so that it fills the frame. */
export const wide = (t: string, width = 1000, max = 560) => Math.min(max, width / Math.max(1, [...t].reduce((n, c) => n + (c === ' ' ? 0.2 : 'MW'.includes(c) ? 0.6 : "I1.,'!".includes(c) ? 0.25 : 0.455), 0)));

/** Words that punch in with a vertical smear and split colours. */
const Rows: React.FC<{rows: any[]; words: Timed; from: number; width?: number; max?: number}> = ({rows, words, from, width, max}) => {
  const f = useCurrentFrame();
  return (
    <>
      {rows.map((r, k) => {
        const at = r.on === 0 ? -20 : when(words, from, r.on ?? r.t.split(' ')[0], k * 7);
        const p = interpolate(f, [at, at + 8], [0, 1], {...clamp, easing: snap});
        const q = (1 - p) * 26 + interpolate(f, [at + 8, at + 15], [3, 0], clamp);
        return (
          <React.Fragment key={k}>
            {at >= 0 ? <Hit at={at} sfx={k === rows.length - 1 ? 'impact' : 'boom'} v={0} /> : null}
            <div style={{fontFamily: punch, fontSize: wide(r.t, width, max), lineHeight: 1.06, whiteSpace: 'nowrap', color: r.color === 'red' ? '#ff2a41' : r.color ?? PALE, opacity: p,
              transform: `translateY(${(1 - p) * 150}px) scaleY(${1 + (1 - p) * 0.7})`, filter: p < 1 ? `blur(${(1 - p) * 10}px)` : undefined,
              textShadow: `${-q}px 0 0 rgba(255,30,60,${q > 0.2 ? 0.75 : 0}), ${q}px 0 0 rgba(0,210,255,${q > 0.2 ? 0.7 : 0}), 0 12px 60px rgba(0,8,16,0.45)`}}>{r.t}</div>
          </React.Fragment>
        );
      })}
    </>
  );
};

/** Four corners that lock on, with a small label. */
const Lock: React.FC<{h: any}> = ({h}) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [2, 14], [0, 1], {...clamp, easing: snap});
  const g = (1 - p) * 180, L = 40;
  const X = (h.x / 100) * 1080, Y = (h.y / 100) * 1920, w = (h.w / 100) * 1080 + g, t = (h.h / 100) * 1920 + g;
  const a = X - w / 2, b = Y - t / 2, c = X + w / 2, d = Y + t / 2;
  return (
    <AbsoluteFill style={{opacity: p * (f % 24 < 21 ? 1 : 0.4)}}>
      <svg width={1080} height={1920} fill="none" stroke={h.color ?? '#ff3347'} strokeWidth={4}>
        <path d={`M${a} ${b + L}V${b}H${a + L} M${c - L} ${b}H${c}V${b + L} M${c} ${d - L}V${d}H${c - L} M${a + L} ${d}H${a}V${d - L}`} />
      </svg>
      {h.label ? <div style={{position: 'absolute', left: a, top: d + 14, fontFamily: mono, fontWeight: 600, fontSize: 30, letterSpacing: 2, color: '#fff', background: 'rgba(200,16,40,0.85)', padding: '4px 14px'}}>{h.label}</div> : null}
    </AbsoluteFill>
  );
};

/** A live read-out that runs with the clip (a height, a speed). */
const Read: React.FC<{r: any; frames: number}> = ({r, frames}) => {
  const f = useCurrentFrame();
  const v = r.from + (r.to - r.from) * Math.min(1, f / Math.max(1, frames));
  const p = interpolate(f, [0, 10], [0, 1], {...clamp, easing: snap});
  return (
    <div style={{position: 'absolute', left: 70, top: r.top ?? 300, opacity: p, transform: `translateX(${(1 - p) * -80}px)`, borderLeft: '6px solid #ff3347', paddingLeft: 24}}>
      <div style={{fontFamily: mono, fontWeight: 600, fontSize: 30, letterSpacing: 5, color: '#b9d3da'}}>{r.label}</div>
      <div style={{fontFamily: punch, fontSize: 170, lineHeight: 1.1, color: PALE, fontVariantNumeric: 'tabular-nums', textShadow: '0 10px 40px rgba(0,0,0,0.6)'}}>{v.toFixed(r.decimals ?? 1)}<span style={{fontSize: 74, marginLeft: 14}}>{r.unit}</span></div>
    </div>
  );
};

export const ReelVideo: React.FC<{s: any; frames: number}> = ({s, frames}) => {
  const f = useCurrentFrame();
  const c = camera(f, frames, s);
  return (
    <AbsoluteFill style={{overflow: 'hidden', isolation: 'isolate', backgroundColor: '#000'}}>
      <OffthreadVideo src={url(s.src)} muted startFrom={Math.round((s.start ?? 0) * 30)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.focus ?? '50% 50%',
        filter: tintOf(s, f), transform: `translate(${c.x}px, ${c.y}px) scale(${c.z})`, transformOrigin: s.at ?? '50% 45%'}} />
      <RedFlash on={s.tint === 'red'} />
      <Top />
      {s.hud ? <Lock h={s.hud} /> : null}
      {s.read ? <Read r={s.read} frames={frames} /> : null}
    </AbsoluteFill>
  );
};

const Depth: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const c = camera(f, frames, s);
  const start = Math.round((s.start ?? 0) * 30);
  const layer: React.CSSProperties = {position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', filter: tintOf(s, f), transform: `translate(${c.x}px, ${c.y}px) scale(${c.z})`, transformOrigin: s.at ?? '50% 45%'};
  return (
    <AbsoluteFill style={{overflow: 'hidden', isolation: 'isolate', backgroundColor: '#000'}}>
      <OffthreadVideo src={url(s.src)} muted startFrom={start} style={layer} />
      <RedFlash on={s.tint === 'red'} />
      <div style={{position: 'absolute', left: 0, right: 0, top: s.y ?? 330, display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `scale(${1 + (f / Math.max(1, frames)) * 0.03})`}}>
        <Rows rows={s.rows} words={words} from={from} />
      </div>
      <OffthreadVideo src={url(s.fg)} muted transparent startFrom={start} style={layer} />
      <Top />
      {s.hud ? <Lock h={s.hud} /> : null}
    </AbsoluteFill>
  );
};

/** A cut-out that arrives as a white shape and fills with the picture. */
const Shape: React.FC<{src: string; at?: number; style?: React.CSSProperties; dark?: number}> = ({src, at = 0, style, dark = 0}) => {
  const f = useCurrentFrame() - at;
  const p = interpolate(f, [0, 9], [0, 1], {...clamp, easing: snap});
  const white = interpolate(f, [3, 11], [1, 0], clamp);
  const base: React.CSSProperties = {position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'contain', objectPosition: '50% 100%'};
  if (f < 0) return null;
  return (
    <div style={{...style, position: 'absolute', transform: `${style?.transform ?? ''} translateY(${(1 - p) * 220}px) scale(${1.1 - 0.1 * p})`, transformOrigin: '50% 100%'}}>
      <Img src={url(src)} style={{...base, filter: `saturate(0.72) contrast(1.2) brightness(${0.92 - dark * 0.92}) drop-shadow(0 0 46px rgba(0,0,0,0.75))`}} />
      {white > 0 && !dark ? <Img src={url(src)} style={{...base, filter: 'brightness(0) invert(1)', opacity: white}} /> : null}
    </div>
  );
};

const Backdrop: React.FC<{src: string; start?: number; frames: number; red?: boolean}> = ({src, start = 0, frames, red}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <OffthreadVideo src={url(src)} muted startFrom={Math.round(start * 30)} style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'grayscale(0.85) contrast(1.3) brightness(0.42) blur(5px)', transform: `scale(${1.24 - (f / Math.max(1, frames)) * 0.1})`}} />
      <AbsoluteFill style={{background: red ? 'linear-gradient(180deg, rgba(150,10,28,0.55), rgba(20,0,4,0.75))' : 'linear-gradient(180deg, rgba(10,62,84,0.5), rgba(0,8,14,0.7))'}} />
    </AbsoluteFill>
  );
};

const Cutout: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const g = f / Math.max(1, frames);
  const at = when(words, from, s.nameOn, 5), roleAt = when(words, from, s.roleOn, at + 9);
  const role = interpolate(f, [roleAt, roleAt + 8], [0, 1], {...clamp, easing: snap});
  const ring = interpolate(f, [at, at + 20], [0, 1], {...clamp, easing: out});
  return (
    <AbsoluteFill style={{overflow: 'hidden', isolation: 'isolate', backgroundColor: '#050507'}}>
      <Backdrop src={s.bg} start={s.bgStart} frames={frames} red={s.red} />
      <svg width={1080} height={1920} style={{position: 'absolute'}} fill="none"><circle cx={540} cy={820} r={200 + ring * 420} stroke="#fff" strokeWidth={3} opacity={(1 - ring) * 0.9} /></svg>
      <div style={{position: 'absolute', left: 0, right: 0, top: s.y ?? 270, display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `scale(${1 + g * 0.04})`}}>
        {s.tag ? <div style={{fontFamily: heavy, fontWeight: 800, fontSize: 44, letterSpacing: 10, color: '#fff', background: RED, padding: '4px 22px 6px 32px', marginBottom: 10, opacity: interpolate(f, [at - 3, at + 3], [0, 1], clamp)}}>{s.tag}</div> : null}
        <Rows rows={(s.name ?? []).map((t: string, k: number) => ({t, on: k ? undefined : s.nameOn}))} words={words} from={from} width={910} />
      </div>
      <Shape src={s.fg} style={{left: s.x ?? 0, bottom: -40 - (s.drop ?? 0), width: s.size ?? 1080, height: ((s.size ?? 1080) * 1920) / 1080, transform: `translateX(${Math.sin(f / 30) * 6 - g * 14}px) scale(${1 + g * 0.05})`}} />
      <Top />
      {s.role ? <div style={{position: 'absolute', left: 0, right: 0, top: s.roleY ?? 1210, textAlign: 'center'}}><span style={{display: 'inline-block', fontFamily: heavy, fontWeight: 900, fontSize: 46, letterSpacing: 2, color: '#0b0b0d', background: PALE, padding: '8px 26px', clipPath: `inset(0 ${(1 - role) * 100}% 0 0)`}}>{s.role}</span></div> : null}
    </AbsoluteFill>
  );
};

const Versus: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const side = (d: any, k: number) => {
    const at = when(words, from, d.on, k * 8);
    const lit = interpolate(f, [at, at + 6], [0, 1], clamp);
    return (
      <React.Fragment key={k}>
        <Shape src={d.fg} at={k * 3} dark={k && d.ghost ? 0.94 : 0} style={{left: d.x ?? (k ? 470 : -130), bottom: d.bottom ?? 120, width: d.w ?? 760, height: d.h ?? 1350, transform: `translateX(${(k ? -1 : 1) * (f / frames) * 26}px)`}} />
        <div style={{position: 'absolute', left: k ? 560 : 40, width: 480, top: 300, textAlign: 'center', opacity: lit, transform: `translateY(${(1 - lit) * 40}px)`}}>
          <span style={{fontFamily: punch, fontSize: wide(d.label, 440, 170), color: d.ghost ? RED : PALE, textShadow: '0 10px 40px rgba(0,0,0,0.7)'}}>{d.label}</span>
        </div>
      </React.Fragment>
    );
  };
  return (
    <AbsoluteFill style={{overflow: 'hidden', isolation: 'isolate', backgroundColor: '#04070a'}}>
      <Backdrop src={s.bg} start={s.bgStart} frames={frames} red={s.red} />
      {side(s.left, 0)}{side(s.right, 1)}
      <div style={{position: 'absolute', left: 538, top: 260, width: 4, height: interpolate(f, [0, 14], [0, 1250], {...clamp, easing: out}), background: '#fff', opacity: 0.5}} />
      <Top />
    </AbsoluteFill>
  );
};

const ENG: {x: number; y: number; ring: number}[] = [
  ...[20, 10].flatMap((n, r) => Array.from({length: n}, (_, i) => { const a = ((i + (r ? 0 : 0.5)) / n) * Math.PI * 2; return {x: Math.cos(a) * (r ? 215 : 355), y: Math.sin(a) * (r ? 215 : 355), ring: r}; })),
  {x: 72, y: -42, ring: 2}, {x: -72, y: -42, ring: 2}, {x: 0, y: 84, ring: 2},
];
const Engines: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const lit = when(words, from, s.litOn, 6), dead = when(words, from, s.deadOn, s.instant ? -30 : 20), swap = when(words, from, s.swapOn, 9999);
  const g = f / Math.max(1, frames);
  const zoom = interpolate(f, [dead, dead + 14], [0.95, 1.42], {...clamp, easing: snap}) * (1 + g * 0.05);
  const px = interpolate(f, [dead, dead + 14], [0, -90], {...clamp, easing: snap}), py = interpolate(f, [dead, dead + 14], [0, 50], {...clamp, easing: snap});
  const ring = interpolate(f, [dead + 3, dead + 14], [1, 0], clamp), take = interpolate(f, [swap, swap + 8], [0, 1], {...clamp, easing: snap});
  const pulse = 0.65 + 0.35 * Math.sin(f / 3);
  return (
    <AbsoluteFill style={{overflow: 'hidden', isolation: 'isolate', backgroundColor: '#04070a'}}>
      <Backdrop src={s.src} start={s.start} frames={frames} />
      <svg viewBox="-540 -800 1080 1920" width={1080} height={1920} style={{position: 'absolute'}}>
        <defs><radialGradient id="hot"><stop offset="0" stopColor="#fff" /><stop offset="0.55" stopColor="#ffe9c4" /><stop offset="1" stopColor="#ff9d3c" /></radialGradient>
          <filter id="bloom" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="16" /></filter></defs>
        <g transform={`translate(${px} ${py}) scale(${zoom})`}>
          <circle r={425} fill="rgba(4,12,18,0.82)" stroke="#8fb6c2" strokeWidth={4} />
          <circle r={455} fill="none" stroke="#8fb6c2" strokeWidth={2} strokeDasharray="6 22" transform={`rotate(${f * 0.6})`} opacity={0.7} />
          {ENG.map((e, i) => {
            const isDead = i === 30, isSwap = [20, 23, 27, 31, 32].includes(i);   // the five that were burning on the live display at the end
            const on = e.ring > 0 && !isDead && f >= lit + (i % 5) && (isSwap || f < swap);
            const R = 33;
            const fl = 0.9 + random(`e${i}${Math.floor(f / 2)}`) * 0.1;
            return (
              <g key={i} transform={`translate(${e.x} ${e.y})`}>
                {on ? <circle r={R + 16} fill={isSwap && take ? '#46e6ff' : '#ffb45e'} opacity={(isSwap && take ? 0.95 : 0.55) * fl} filter="url(#bloom)" /> : null}
                <circle r={R} fill={on ? (isSwap && take > 0.5 ? '#c8f8ff' : 'url(#hot)') : isDead && f > dead ? '#2a0509' : '#1a2a31'} stroke={isDead && f > dead ? '#ff3347' : '#4d6a74'} strokeWidth={isDead ? 5 : 3} />
                {isDead && f > dead ? <circle r={R + 26} fill="none" stroke="#ff3347" strokeWidth={8} pathLength={1} strokeDasharray={1} strokeDashoffset={ring} opacity={pulse} transform="rotate(-70)" /> : null}
                {isSwap && take ? <circle r={R + 22 + (1 - take) * 90} fill="none" stroke="#46e6ff" strokeWidth={7} opacity={take} /> : null}
              </g>
            );
          })}
        </g>
      </svg>
      {swap < 9000 ? <Hit at={swap} sfx="swish1" v={0} /> : <Hit at={dead} sfx="sub" v={0} />}
      <Top />
      {s.note ? <div style={{position: 'absolute', left: 0, right: 0, bottom: 300, textAlign: 'center', fontFamily: mono, fontSize: 28, letterSpacing: 2, color: '#a7c3cb'}}>{s.note}</div> : null}
    </AbsoluteFill>
  );
};

const GeoMap: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const g = f / Math.max(1, frames);
  const [a, b, c, d] = s.box as number[];                          // the picture covers lon a..c, lat d (top)..b (bottom)
  const H = 1920, W = (H * (c - a)) / (d - b);
  const X = (lon: number) => ((lon - a) / (c - a)) * W, Y = (lat: number) => ((d - lat) / (d - b)) * H;
  const path = (s.route as number[][]).map(([lo, la], i) => `${i ? 'L' : 'M'}${X(lo)} ${Y(la)}`).join(' ');
  const p = interpolate(f, [3, frames * 0.8], [1, 0], {...clamp, easing: Easing.inOut(Easing.quad)});
  const from0 = s.cam?.[0] ?? [(a + c) / 2, (b + d) / 2], to = s.cam?.[1] ?? from0;
  const e = Easing.inOut(Easing.quad)(Math.min(1, g * 1.1));
  const cx = X(from0[0]) + (X(to[0]) - X(from0[0])) * e, cy = Y(from0[1]) + (Y(to[1]) - Y(from0[1])) * e, z = (s.zoom?.[0] ?? 1) + ((s.zoom?.[1] ?? 1.3) - (s.zoom?.[0] ?? 1)) * e;
  return (
    <AbsoluteFill style={{overflow: 'hidden', isolation: 'isolate', backgroundColor: '#01060c', perspective: 1700}}>
      <AbsoluteFill style={{transform: 'rotateX(24deg) scale(1.3)', transformOrigin: '50% 60%'}}>
        <div style={{position: 'absolute', left: 540, top: 900, transform: `scale(${z}) translate(${-cx}px, ${-cy}px)`, transformOrigin: '0 0', width: W, height: H}}>
          <Img src={url(s.src)} style={{width: W, height: H, filter: 'saturate(0.7) contrast(1.35) brightness(0.78)'}} />
          <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}} fill="none" strokeLinecap="round" strokeLinejoin="round">
            <path d={path} stroke="#ff2b3d" strokeWidth={26} opacity={0.35} pathLength={1} strokeDasharray={1} strokeDashoffset={p} style={{filter: 'blur(9px)'}} />
            <path d={path} stroke="#ff4354" strokeWidth={8} pathLength={1} strokeDasharray={1} strokeDashoffset={p} />
            {s.target ? [0, 1, 2].map((k) => { const q = ((f + k * 12) % 36) / 36; return <circle key={k} cx={X(s.target.lon)} cy={Y(s.target.lat)} r={10 + q * 80} stroke="#fff" strokeWidth={4} opacity={1 - q} />; }) : null}
          </svg>
          {[...(s.pins ?? []), ...(s.target ? [{...s.target, small: true}] : [])].map((k: any, i: number) => {
            const at = when(words, from, k.on, 4 + i * 6), q = interpolate(f, [at, at + 7], [0, 1], {...clamp, easing: snap});
            return <div key={i} style={{position: 'absolute', left: X(k.lon), top: Y(k.lat), transform: `translate(-50%, ${k.small ? '46px' : '-50%'}) scale(${(1.6 - 0.6 * q) / Math.sqrt(z)})`, opacity: q, fontFamily: k.small ? mono : punch, fontWeight: k.small ? 600 : 400, fontSize: k.small ? 34 : 130, letterSpacing: k.small ? 3 : 4, color: '#fff', whiteSpace: 'nowrap', textShadow: '0 6px 30px rgba(0,0,0,0.9), 0 0 8px rgba(0,0,0,0.8)'}}>{k.t}</div>;
          })}
        </div>
      </AbsoluteFill>
      {(s.pins ?? []).map((k: any, i: number) => <Hit key={i} at={when(words, from, k.on, 4 + i * 6)} sfx="boom" v={0} />)}
      <Top />
    </AbsoluteFill>
  );
};

const two = (n: number) => String(Math.floor(n)).padStart(2, '0');
const Clock: React.FC<P> = ({s, frames}) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [2, frames - 6], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const t = s.from + (s.to - s.from) * p;
  const spin = -90 + 360 * 3 * p, R = 400, rad = (spin * Math.PI) / 180;
  const speed = p > 0.02 && p < 0.97 ? 1 : 0;
  return (
    <AbsoluteFill style={{overflow: 'hidden', isolation: 'isolate', backgroundColor: '#000'}}>
      <OffthreadVideo src={url(s.src)} muted startFrom={Math.round((s.start ?? 0) * 30)} style={{width: '100%', height: '100%', objectFit: 'cover', filter: `${GRADE} brightness(0.72)`, transform: `scale(${1.08 + (f / frames) * 0.12})`}} />
      <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{position: 'absolute'}} fill="none">
        <circle cx={540} cy={860} r={R} stroke="#cfe9f2" strokeWidth={3} opacity={0.35} />
        <circle cx={540} cy={860} r={R} stroke="#ff4354" strokeWidth={9} strokeLinecap="round" pathLength={1} strokeDasharray="0.22 1" transform={`rotate(${spin - 79} 540 860)`} />
        <circle cx={540 + Math.cos(rad) * R} cy={860 + Math.sin(rad) * R} r={17} fill="#fff" />
      </svg>
      <div style={{position: 'absolute', left: 0, right: 0, top: 690, textAlign: 'center'}}>
        <div style={{fontFamily: mono, fontWeight: 600, fontSize: 34, letterSpacing: 8, color: '#bcd7df'}}>{s.label}</div>
        <div style={{fontFamily: punch, fontSize: 215, lineHeight: 1.2, color: PALE, fontVariantNumeric: 'tabular-nums', filter: speed ? 'blur(1.4px)' : undefined, textShadow: '0 10px 60px rgba(0,0,0,0.8)'}}>{two(t / 3600)}:{two((t % 3600) / 60)}<span style={{fontSize: 96, color: '#ff6b78'}}>:{two(t % 60)}</span></div>
      </div>
      {[0, 1, 2, 3, 4, 5].map((k) => <Hit key={k} at={4 + Math.round((k / 6) * (frames - 12))} sfx="tick" v={0} />)}
      <Top />
    </AbsoluteFill>
  );
};

const Choice: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const atA = when(words, from, s.a.on, 0), atB = when(words, from, s.b.on, Math.round(frames / 2));
  const lean = interpolate(f, [atA, atA + 10, atB, atB + 10], [50, 66, 66, 34], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const part = (d: any, k: number, at: number) => {
    const p = interpolate(f, [at, at + 8], [0, 1], {...clamp, easing: snap}), active = k ? f >= atB : f >= atA && f < atB;
    return (
      <div style={{position: 'absolute', left: 0, right: 0, top: k ? `${lean}%` : 0, height: k ? `${100 - lean}%` : `${lean}%`, overflow: 'hidden'}}>
        <OffthreadVideo src={url(d.src)} muted startFrom={Math.round((d.start ?? 0) * 30)} style={{position: 'absolute', left: 0, top: '50%', width: 1080, height: 1920, objectFit: 'cover', transform: `translateY(${d.shift ?? -50}%) scale(${1.05 + (f / frames) * 0.08})`, filter: `${GRADE} ${active ? '' : 'grayscale(0.9) brightness(0.55)'}`}} />
        <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center'}}>
          <div style={{fontFamily: punch, fontSize: wide(d.t, 880, 330), color: active ? (k ? RED : PALE) : 'rgba(243,239,230,0.55)', opacity: p, transform: `scale(${(1.5 - 0.5 * p) * (active ? 1 : 0.72)})`, textShadow: '0 12px 60px rgba(0,0,0,0.85)'}}>{d.t}</div>
        </AbsoluteFill>
      </div>
    );
  };
  return (
    <AbsoluteFill style={{overflow: 'hidden', isolation: 'isolate', backgroundColor: '#000'}}>
      {part(s.a, 0, atA)}{part(s.b, 1, atB)}
      <div style={{position: 'absolute', left: 0, right: 0, top: `${lean}%`, height: 8, marginTop: -4, background: '#fff', boxShadow: '0 0 40px rgba(255,255,255,0.8)'}} />
      <Hit at={atA} sfx="boom" v={0} /><Hit at={atB} sfx="impact" v={0} />
      <Top />
    </AbsoluteFill>
  );
};

/** Comment, like, subscribe: each one is pressed on its spoken word. */
const Cta: React.FC<P> = ({s, frames, words, from}) => {
  const f = useCurrentFrame();
  const [text, cOn] = s.comment;
  const c = when(words, from, cOn, 0), l = when(words, from, s.like, 30), b = when(words, from, s.subscribe, 60);
  const pop = (at: number) => interpolate(f, [at - 4, at + 6], [0, 1], {...clamp, easing: snap});
  const press = (at: number) => 1 - 0.12 * Math.max(0, 1 - Math.abs(f - (at + 9)) / 4);
  const n = Math.floor(interpolate(f, [c + 2, c + 14], [0, text.length], clamp));
  const liked = f >= l + 9, sub = f >= b + 11;
  const burst = interpolate(f, [l + 9, l + 22], [0, 1], clamp);
  return (
    <AbsoluteFill style={{overflow: 'hidden', isolation: 'isolate', backgroundColor: '#000'}}>
      <ReelVideo s={{...s, hud: undefined}} frames={frames} />
      <AbsoluteFill style={{background: 'rgba(0,6,12,0.42)'}} />
      <div style={{position: 'absolute', left: 90, right: 90, top: 520, opacity: pop(c), transform: `translateY(${(1 - pop(c)) * 90}px)`, display: 'flex', alignItems: 'center', gap: 26, background: 'rgba(16,20,26,0.92)', border: '2px solid rgba(255,255,255,0.18)', borderRadius: 60, padding: '26px 36px', boxShadow: '0 30px 80px rgba(0,0,0,0.6)'}}>
        <div style={{width: 84, height: 84, borderRadius: 50, background: 'linear-gradient(135deg, #37c6e0, #1c5f86)', flex: 'none'}} />
        <div style={{fontFamily: heavy, fontWeight: 500, fontSize: 54, color: '#fff', whiteSpace: 'nowrap'}}>{text.slice(0, n)}<span style={{opacity: f % 14 < 8 ? 1 : 0}}>|</span></div>
      </div>
      <div style={{position: 'absolute', left: 540 - 130, top: 760, width: 260, height: 260, opacity: pop(l), transform: `scale(${(0.6 + 0.4 * pop(l)) * press(l) * (liked ? 1.06 : 1)})`}}>
        {burst > 0 && burst < 1 ? <svg viewBox="-200 -200 400 400" style={{position: 'absolute', inset: -90, overflow: 'visible'}}>{Array.from({length: 12}, (_, i) => { const a = (i / 12) * Math.PI * 2; return <circle key={i} cx={Math.cos(a) * (110 + burst * 90)} cy={Math.sin(a) * (110 + burst * 90)} r={9 * (1 - burst)} fill={i % 2 ? '#ff4354' : '#fff'} />; })}</svg> : null}
        <svg viewBox="0 0 24 24" style={{width: '100%', height: '100%', filter: 'drop-shadow(0 20px 40px rgba(0,0,0,0.6))'}}><path d="M2 21h4V9H2v12zm20-11a2 2 0 0 0-2-2h-6.3l1-4.6v-.3c0-.4-.2-.8-.4-1.1L13.2 1 6.6 7.6C6.2 8 6 8.5 6 9v10a2 2 0 0 0 2 2h9c.8 0 1.5-.5 1.8-1.2l3-7.1c.1-.2.2-.5.2-.7v-2z" transform="translate(1.2 1.2) scale(0.9)" fill={liked ? '#ff3347' : 'rgba(255,255,255,0.15)'} stroke="#fff" strokeWidth={liked ? 0 : 1.3} strokeLinejoin="round" /></svg>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 1090, textAlign: 'center', opacity: pop(b), transform: `translateY(${(1 - pop(b)) * 90}px) scale(${press(b)})`}}>
        <span style={{display: 'inline-block', fontFamily: heavy, fontWeight: 800, fontSize: 74, color: sub ? '#0f0f0f' : '#fff', background: sub ? '#fff' : '#ff0033', borderRadius: 70, padding: '26px 64px 30px', boxShadow: `0 24px 80px ${sub ? 'rgba(255,255,255,0.25)' : 'rgba(255,0,51,0.45)'}`}}>{sub ? 'Subscribed ✓' : 'Subscribe'}</span>
      </div>
      <svg viewBox="0 0 24 24" width={120} height={120} style={{position: 'absolute', left: 700 + (1 - pop(b + 5)) * 260, top: 1180 + (1 - pop(b + 5)) * 260, opacity: f > b && f < b + 40 ? 1 : 0, filter: 'drop-shadow(0 8px 14px rgba(0,0,0,0.6))'}}><path d="M5 2l14 11-6 .8L16.4 21l-3 1.3-3.2-7.2L5 19z" fill="#fff" stroke="#111" strokeWidth={1.2} /></svg>
      <Hit at={c} sfx="typing" v={0} /><Hit at={l + 9} sfx="pop" v={0} /><Hit at={b + 11} sfx="tick" v={0} />
    </AbsoluteFill>
  );
};

export const REEL: Record<string, React.FC<P>> = {depth: Depth, cutout: Cutout, versus: Versus, engines: Engines, map: GeoMap, clock: Clock, choice: Choice, cta: Cta};

/** Real motion blur in one direction, and split colours, as SVG filters for the transitions. */
export const Smear: React.FC<{x: number; y: number; split: number}> = ({x, y, split}) => (
  <svg width={0} height={0} style={{position: 'absolute'}}>
    <filter id="smear" x="-20%" y="-20%" width="140%" height="140%" colorInterpolationFilters="sRGB"><feGaussianBlur stdDeviation={`${x} ${y}`} /></filter>
    <filter id="split" x="-10%" y="0" width="120%" height="100%" colorInterpolationFilters="sRGB">
      <feColorMatrix in="SourceGraphic" values="1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0" result="r" /><feOffset in="r" dx={-split} result="r2" />
      <feColorMatrix in="SourceGraphic" values="0 0 0 0 0  0 1 0 0 0  0 0 0 0 0  0 0 0 1 0" result="g" />
      <feColorMatrix in="SourceGraphic" values="0 0 0 0 0  0 0 0 0 0  0 0 1 0 0  0 0 0 1 0" result="b" /><feOffset in="b" dx={split} result="b2" />
      <feBlend in="r2" in2="g" mode="screen" result="rg" /><feBlend in="rg" in2="b2" mode="screen" />
    </filter>
  </svg>
);
