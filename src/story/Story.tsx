import React, {useLayoutEffect, useRef} from 'react';
import {AbsoluteFill, Audio, Easing, interpolate, Loop, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {DiagramShot, LogosShot, NumberShot2, QuoteShot} from './Explainers';
import {loadFont} from '@remotion/google-fonts/Kalam';
import {Character} from './Character';
import type {CharState, Shot, StoryChar, StoryLine, StoryProps} from './types';

const {fontFamily: HAND} = loadFont('normal', {weights: ['400', '700'], subsets: ['latin']});
const W = 1920, H = 1080;
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ease = Easing.bezier(0.45, 0, 0.25, 1);

// ---------------------------------------------------------------------------------------------------
// Scene: background drawing + characters + dialogue text, under a slow camera move.

const charAt = (c: StoryChar, lines: StoryLine[], f: number, fps: number) => {
  let s: StoryChar & CharState = {...c};
  let prevX = c.x, xFrom = -999;
  for (const l of lines) {
    if (l.start > f) break;
    const ch = l.set?.[c.id];
    if (ch) {
      if (ch.x !== undefined && ch.x !== s.x) { prevX = s.x; xFrom = l.start; }
      s = {...s, ...ch};
    }
  }
  if (xFrom >= 0) {
    const k = interpolate(f, [xFrom, xFrom + fps * 0.6], [0, 1], {...clamp, easing: ease});
    s = {...s, x: prevX + (s.x - prevX) * k};
  }
  const talking = lines.some((l) => l.who === c.id && f >= l.start && f < l.start + l.dur);
  return {...s, talking};
};

const Svg: React.FC<{markup: string; t: number}> = ({markup, t}) => {
  const ref = useRef<SVGGElement>(null);
  return <g ref={ref} dangerouslySetInnerHTML={{__html: markup}} data-t={t} />;
};

const Dialogue: React.FC<{line: StoryLine; x: number; headTop: number; f: number}> = ({line, x, headTop, f}) => {
  // drawn in screen space (after the camera), so it is always inside the frame and the same size
  // long lines get a wider, taller box (and a slightly smaller font) so nothing runs off the top
  const long = line.text.length > 80;
  const fontSize = long ? 44 : 50;
  const boxW = long ? 900 : 680;
  const rows = Math.ceil((line.text.length * fontSize * 0.46) / boxW) + 1;
  const boxH = Math.max(230, rows * fontSize * 1.08 + 20);
  const toRight = x < W * 0.5;
  const bx = Math.max(40, Math.min(W - 40 - boxW, toRight ? x + 40 : x - 40 - boxW));
  const by = Math.max(24, Math.min(H - boxH - 40, headTop - boxH - 16));
  const k = interpolate(f - line.start, [0, 5], [0, 1], clamp);
  const tickX = toRight ? x + 34 : x - 34;
  const showTick = headTop - (by + boxH) > 8;
  return (
    <g opacity={k}>
      {showTick && <line x1={tickX} y1={by + boxH + 2} x2={toRight ? tickX - 14 : tickX + 14} y2={headTop - 4} stroke="#fff" strokeWidth={5} strokeLinecap="round" />}
      <foreignObject x={bx} y={by} width={boxW} height={boxH}>
        <div style={{width: boxW, height: boxH, display: 'flex', alignItems: 'flex-end', justifyContent: toRight ? 'flex-start' : 'flex-end'}}>
          <div style={{fontFamily: HAND, fontWeight: 700, fontSize, lineHeight: 1.05, color: '#fff', textAlign: toRight ? 'left' : 'right',
            textShadow: '0 0 7px rgba(0,0,0,0.9), 0 2px 3px rgba(0,0,0,0.9)', WebkitTextStroke: '9px #1b1b1b', paintOrder: 'stroke fill'}}>{line.text}</div>
        </div>
      </foreignObject>
    </g>
  );
};

const SceneShot: React.FC<{shot: Shot}> = ({shot}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const ref = useRef<SVGSVGElement>(null);
  const t = f / fps;
  useLayoutEffect(() => {
    const svg = ref.current;
    if (!svg) return;
    svg.pauseAnimations();
    svg.setCurrentTime(t);
  }, [t]);
  const chars = (shot.chars ?? []).map((c) => charAt(c, shot.lines, f, fps));
  // Camera: an explicit move if the shot asks for one ("fixed": true keeps it for the whole shot);
  // otherwise it cuts on every line, like an editor would: close on whoever speaks, wide or medium
  // for the narrator, always with a slow push so the picture never sits still.
  let a = 0, b = shot.dur, from: [number, number, number], to: [number, number, number];
  const li = shot.lines.findIndex((l, i) => f >= l.start && (i === shot.lines.length - 1 || f < shot.lines[i + 1].start));
  if (shot.camera?.fixed || !shot.chars?.length || li < 0) {
    from = shot.camera?.from ?? [1, W / 2, H / 2];
    to = shot.camera?.to ?? [1.06, W / 2, H / 2];
  } else {
    const l = shot.lines[li];
    a = l.start; b = li === shot.lines.length - 1 ? shot.dur : shot.lines[li + 1].start;
    const who = chars.find((c) => c.id === l.who);
    const xs = chars.map((c) => c.x);
    const mid = (Math.min(...xs) + Math.max(...xs)) / 2;
    const groundY = Math.max(...chars.map((c) => c.y));
    if (who) {
      const sc = who.scale ?? 1;
      const hy = who.y - 330 * sc * (who.look.height ?? 1);
      const z = 1.85 / sc;
      from = [z, who.x, hy + 60]; to = [z * 1.05, who.x, hy + 50];
    } else if (li % 2 === 0) {
      from = shot.camera?.from ?? [1, W / 2, H / 2]; to = shot.camera?.to ?? [1.06, W / 2, H / 2];
    } else {
      from = [1.3, mid, groundY - 330]; to = [1.36, mid, groundY - 340];
    }
  }
  const k = interpolate(f, [a, b], [0, 1], {...clamp, easing: Easing.inOut(Easing.quad)});
  // the camera never shows past the edge of the drawing
  const z = Math.max(1, from[0] + (to[0] - from[0]) * k);
  const hw = W / (2 * z), hh = H / (2 * z);
  const cx = Math.min(W - hw, Math.max(hw, from[1] + (to[1] - from[1]) * k));
  const cy = Math.min(H - hh, Math.max(hh, from[2] + (to[2] - from[2]) * k));
  const speaking = shot.lines.find((l) => l.who !== 'narrator' && f >= l.start && f < l.start + l.dur);
  const speaker = speaking && chars.find((c) => c.id === speaking.who);
  return (
    <AbsoluteFill style={{background: '#20232a'}}>
      <svg ref={ref} viewBox={`0 0 ${W} ${H}`} width={W} height={H}>
        <defs>
          {/* the examples' palette: muted, slightly darker colours (greys, blue-greys, wood browns) */}
          <filter id="muted" colorInterpolationFilters="sRGB" x="0" y="0" width="1" height="1">
            <feColorMatrix type="saturate" values="0.62" />
            <feComponentTransfer><feFuncR type="linear" slope="0.9" /><feFuncG type="linear" slope="0.9" /><feFuncB type="linear" slope="0.92" /></feComponentTransfer>
          </filter>
        </defs>
        <g transform={`translate(${W / 2} ${H / 2}) scale(${z}) translate(${-cx} ${-cy})`}>
          {shot.bg && <g filter="url(#muted)"><Svg markup={shot.bg} t={t} /></g>}
          {chars.map((c, i) => (
            <g key={c.id} transform={`translate(${c.x} ${c.y}) scale(${(c.flip ? -1 : 1) * (c.scale ?? 1)} ${c.scale ?? 1})`}>
              <Character look={c.look} pose={c.pose} face={c.face} talking={c.talking} look2={c.flip ? -(c.look2 ?? 0) : c.look2}
                sit={c.sit} stress={c.stress} back={c.back} action={c.action} prop={c.prop} t={t} seed={i * 1.9 + 0.4} />
            </g>
          ))}
          {shot.overlay && <g filter="url(#muted)"><Svg markup={shot.overlay} t={t} /></g>}
          {(shot.logos ?? []).map((l, i) => {
            // a company's logo in the room: on a sign, a screen or a badge ("logos": [{"name", "x", "y", "w"}])
            const w = l.w ?? 260, h = w * 0.55, x = l.x ?? 960, y = l.y ?? 300;
            const k = interpolate(f, [4 + i * 5, 14 + i * 5], [0, 1], {...clamp, easing: Easing.out(Easing.back(1.5))});
            return (
              <g key={`logo${i}`} transform={`translate(${x} ${y}) scale(${k})`}>
                {l.plate !== false && <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={18} fill="#fbfaf7" stroke="#1b1b1b" strokeWidth={5} />}
                <image href={staticFile(l.src)} x={-w * 0.4} y={-h * 0.36} width={w * 0.8} height={h * 0.72} preserveAspectRatio="xMidYMid meet" />
              </g>
            );
          })}
        </g>
        {speaking && speaker && (
          <Dialogue line={speaking} f={f} x={(speaker.x - cx) * z + W / 2}
            headTop={(speaker.y - 470 * (speaker.scale ?? 1) * (speaker.look.height ?? 1) - cy) * z + H / 2} />
        )}
      </svg>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------------------------------
// Chapter / punchline card: white handwriting on black.

const CardShot: React.FC<{shot: Shot}> = ({shot}) => {
  const f = useCurrentFrame();
  const fade = interpolate(f, [0, 8, shot.dur - 8, shot.dur], [0, 1, 1, 0], clamp);
  const s = interpolate(f, [0, shot.dur], [1, 1.04], clamp);
  return (
    <AbsoluteFill style={{background: '#000', justifyContent: 'center', alignItems: 'center'}}>
      <div style={{opacity: fade, transform: `scale(${s})`, textAlign: 'center', maxWidth: 1500}}>
        <div style={{fontFamily: HAND, fontWeight: 400, fontSize: 84, color: '#fff', lineHeight: 1.15}}>{shot.text}</div>
        {shot.sub && <div style={{fontFamily: HAND, fontSize: 46, color: '#9aa0a6', marginTop: 18}}>{shot.sub}</div>}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------------------------------
// Big number on dark green, counting up over rising bars.

const fmt = (n: number) => Math.round(n).toLocaleString('en-US');

const NumberShot: React.FC<{shot: Shot}> = ({shot}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const k = interpolate(f, [6, 6 + fps * 1.4], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  const v = (shot.value ?? 0) * k;
  const bars = 9;
  const push = interpolate(f, [0, shot.dur], [1, 1.05], clamp);
  const shown = `${shot.prefix ?? ''}${fmt(shot.value ?? 0)}${shot.suffix ?? ''}`;
  const size = Math.min(190, 2600 / Math.max(1, shown.length));
  return (
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 60% 40%, #1d3a24 0%, #0d1a10 70%)'}}>
      <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute', transform: `scale(${push})`}}>
        {Array.from({length: bars}, (_, i) => {
          const hgt = 120 + i * 62;
          const g = interpolate(f, [4 + i * 3, 22 + i * 3], [0, 1], {...clamp, easing: Easing.out(Easing.back(1.2))});
          return <rect key={i} x={1080 + i * 88} y={H - 60 - hgt * g} width={62} height={hgt * g} fill="#2f6b3a" opacity={0.25 + i * 0.03} />;
        })}
      </svg>
      <div style={{position: 'absolute', left: 0, right: 0, top: 330, textAlign: 'center', transform: `scale(${push})`}}>
        {shot.label && <div style={{fontFamily: HAND, fontSize: 70, color: '#7fd36b', letterSpacing: 2}}>{shot.label}</div>}
        <div style={{fontFamily: HAND, fontWeight: 700, fontSize: size, color: '#8fe27a', lineHeight: 1.05,
          textShadow: '0 0 40px rgba(120,220,100,0.25)'}}>{shot.prefix ?? ''}{fmt(v)}{shot.suffix ?? ''}</div>
        {shot.sub && <div style={{fontFamily: HAND, fontSize: 52, color: '#cfe8c8', marginTop: 6}}>{shot.sub}</div>}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------------------------------
// Newspaper front page with the headline.

const HeadlineShot: React.FC<{shot: Shot}> = ({shot}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const drop = interpolate(f, [0, fps * 0.5], [0, 1], {...clamp, easing: Easing.out(Easing.back(1.4))});
  const push = interpolate(f, [0, shot.dur], [1, 1.08], clamp);
  const lineW = [880, 820, 860, 780, 840, 700, 820, 760];
  return (
    <AbsoluteFill style={{background: '#4a3f37', justifyContent: 'center', alignItems: 'center'}}>
      <div style={{width: 1240, height: 900, background: '#f1ede3', borderRadius: 6, boxShadow: '0 30px 60px rgba(0,0,0,0.45)',
        transform: `scale(${(0.6 + 0.4 * drop) * push}) rotate(${-4 + 2.5 * drop}deg)`, padding: '46px 70px', boxSizing: 'border-box',
        border: '5px solid #2a2622'}}>
        <div style={{fontFamily: 'Georgia, serif', fontWeight: 700, fontSize: 70, color: '#2a2622', textAlign: 'center', borderBottom: '5px double #2a2622', paddingBottom: 10}}>{shot.paper ?? 'The Daily Times'}</div>
        <div style={{fontFamily: HAND, fontSize: 30, color: '#555', textAlign: 'center', marginTop: 6}}>{shot.date ?? ''}</div>
        <div style={{fontFamily: HAND, fontWeight: 700, fontSize: 92, color: '#1c1a18', lineHeight: 1.02, textAlign: 'center', marginTop: 26, textTransform: 'uppercase'}}>{shot.text}</div>
        {shot.sub && <div style={{fontFamily: HAND, fontSize: 40, color: '#3a3532', textAlign: 'center', marginTop: 16}}>{shot.sub}</div>}
        <div style={{marginTop: 34, display: 'flex', gap: 40}}>
          <div style={{width: 360, height: 230, background: '#cfc8b8', border: '4px solid #2a2622'}} />
          <div style={{flex: 1}}>{lineW.map((w, i) => <div key={i} style={{height: 12, width: w / 2.1, background: '#b9b2a4', marginBottom: 16, borderRadius: 6}} />)}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------------------------------

const ShotView: React.FC<{shot: Shot}> = ({shot}) => {
  if (shot.kind === 'card') return <CardShot shot={shot} />;
  if (shot.kind === 'number') return <NumberShot2 shot={shot} />;
  if (shot.kind === 'logos') return <LogosShot shot={shot} />;
  if (shot.kind === 'quote') return <QuoteShot shot={shot} />;
  if (shot.kind === 'diagram') return <DiagramShot shot={shot} />;
  if (shot.kind === 'headline') return <HeadlineShot shot={shot} />;
  return <SceneShot shot={shot} />;
};

export const Story: React.FC<StoryProps> = ({shots, music, ambience}) => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {shots.map((s, i) => (
        <Sequence key={i} from={s.start} durationInFrames={s.dur}>
          <ShotView shot={s} />
          {s.lines.map((l, j) => (
            <Sequence key={j} from={l.start} durationInFrames={l.dur + fps}>
              <Audio src={staticFile(l.audio)} />
            </Sequence>
          ))}
          {(s.sfx ?? []).map((x, j) => (
            <Sequence key={`s${j}`} from={x.at} durationInFrames={fps * 4}>
              <Audio src={staticFile(`sfx/${x.name}.wav`)} volume={x.volume ?? 0.35} />
            </Sequence>
          ))}
        </Sequence>
      ))}
      {(ambience ?? []).map((a, i) => (
        <Sequence key={`a${i}`} from={a.start} durationInFrames={a.dur}>
          <Loop durationInFrames={a.frames}>
            <Audio src={staticFile(a.src)} volume={a.volume} />
          </Loop>
        </Sequence>
      ))}
      {music && (
        <Loop durationInFrames={music.frames}>
          <Audio src={staticFile(music.src)} volume={music.volume} />
        </Loop>
      )}
    </AbsoluteFill>
  );
};
