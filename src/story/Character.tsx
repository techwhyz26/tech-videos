import React, {useId} from 'react';

/**
 * A TechWhyz cartoon person: round head, dot eyes, stick arms and legs, thick outline, flat colour with a
 * cel-shaded side. Drawn in its own coordinates: (0,0) is between the feet, the head is about 420 px up.
 * Everything that moves (blink, talking mouth, gesture, breathing) is a pure function of `t` (seconds), so
 * Remotion renders it frame-accurately.
 */
export type Look = {
  skin?: string;            // face colour
  hair?: 'none' | 'short' | 'side' | 'curly' | 'bald' | 'long' | 'bun' | 'swoop' | 'spiky' | 'buzz';
  hairColor?: string;
  glasses?: boolean;
  beard?: 'none' | 'stubble' | 'full' | 'moustache';
  beardColor?: string;
  outfit?: 'shirt' | 'suit' | 'leather' | 'hoodie' | 'apron' | 'dress' | 'turtleneck' | 'lab';
  color?: string;           // main clothing colour (shirt / dress / hoodie / turtleneck)
  tie?: string;             // tie colour for suit
  hat?: 'none' | 'cap' | 'hardhat' | 'grad';
  hatColor?: string;
  height?: number;          // 1 = adult, 0.7 = child
  width?: number;           // body width factor
};

export type Pose = 'idle' | 'point' | 'wave' | 'shrug' | 'think' | 'cross' | 'hold' | 'hips' | 'up' | 'facepalm' | 'present';
export type Action = 'none' | 'eat' | 'drink' | 'wash' | 'type' | 'write' | 'walk' | 'cheer' | 'nod' | 'phone' | 'clap' | 'count';
export type Prop = 'none' | 'burger' | 'plate' | 'mug' | 'phone' | 'paper' | 'money' | 'fries' | 'chip' | 'pen' | 'trophy';
export type Face = 'neutral' | 'happy' | 'worried' | 'angry' | 'shock' | 'smug' | 'sad' | 'determined';

export type CharProps = {
  look: Look;
  pose?: Pose;
  face?: Face;
  talking?: boolean;   // mouth moves and arms gesture
  look2?: number;      // where the eyes look: -1 left, 0 ahead, 1 right
  sit?: boolean;
  stress?: boolean;    // squiggles over the head
  back?: boolean;      // seen from behind (no face)
  action?: Action;     // a looping activity: eating, washing a plate, typing, walking...
  prop?: Prop;         // what the hands hold
  t: number;           // seconds since the shot started
  seed?: number;       // de-syncs blinking between characters
};

const INK = '#2a2622';
const SW = 6;

const shade = (hex: string, amt: number) => {
  const n = parseInt(hex.replace('#', ''), 16);
  const f = (c: number) => Math.max(0, Math.min(255, Math.round(c * (1 + amt))));
  const r = f(n >> 16), g = f((n >> 8) & 255), b = f(n & 255);
  return `#${((1 << 24) | (r << 16) | (g << 8) | b).toString(16).slice(1)}`;
};

// Arm hand positions (relative to the shoulder) for each pose: [left, right], plus an elbow bend.
const ARMS: Record<Pose, [number, number, number, number, number]> = {
  //        lx    ly   rx    ry   bend
  idle:    [-36,  120,  36,  120,  14],
  point:   [-34,  118, 150,  -18,   0],
  wave:    [-34,  118,  70, -140, -30],
  shrug:   [-110, -20, 110,  -20,  40],
  think:   [-34,  118,  -6,  -70,  50],
  cross:   [ 70,   60, -70,   60,  10],
  hold:    [ 40,   70, -40,   70,  30],
  hips:    [-80,   80,  80,   80, -40],
  up:      [-90, -150,  90, -150,   0],
  facepalm:[-34,  118, -40,  -90,  40],
  present: [-34,  118, 130,   40, -20],
};

const HEAD_R = 80;

export const Character: React.FC<CharProps> = ({look, pose = 'idle', face = 'neutral', talking = false, look2 = 0,
  sit = false, stress = false, back = false, action = 'none', prop = 'none', t, seed = 0}) => {
  const id = useId().replace(/:/g, '');
  const skin = look.skin ?? '#f2d3b1';
  const color = look.color ?? '#e9e9ec';
  const hairColor = look.hairColor ?? '#2b2420';
  const hgt = look.height ?? 1;
  const wid = look.width ?? 1;

  // --- motion --------------------------------------------------------------------------------
  // smooth "noise": two sines at unrelated speeds, so no motion ever repeats exactly
  const n = (f: number, p: number) => Math.sin(t * f + seed * p) * 0.6 + Math.sin(t * f * 2.31 + seed * p * 1.7 + 1) * 0.4;
  const breathe = 1 + Math.sin(t * 2.1 + seed) * 0.014;
  const blinkPhase = (t + seed * 1.37) % 3.7;
  const dbl = Math.floor((t + seed * 1.37) / 3.7) % 3 === 1;   // every third blink is a double blink
  const blink = blinkPhase > 3.55 || (dbl && blinkPhase > 3.3 && blinkPhase < 3.42) ? 0.12 : 1;
  // the whole upper body is alive: leaning into words, shifting weight, tilting the head
  const still = sit ? 0.5 : 1;
  const lean = (talking ? n(1.7, 1) * 3.5 : n(0.55, 2) * 1.6) * still;
  const shiftX = n(0.38, 3) * 5 * still;
  const lp = (t + seed * 2.3) % 4.6;                          // listeners nod now and then
  const listenNod = !talking && action === 'none' && lp > 3.6 && lp < 4.4 ? Math.sin((lp - 3.6) / 0.8 * Math.PI * 2) ** 2 * 6 : 0;
  const headTilt = talking ? n(2.1, 4) * 6 : n(0.7, 5) * 3;
  const gp = (t + seed * 3.1) % 6.3;                          // and glance around
  const glance = !talking && gp > 2.2 && gp < 3.4 ? (Math.floor((t + seed) / 6.3) % 2 ? 0.7 : -0.7) : 0;
  // mouth: open/close at a talking rhythm, irregular so it never looks mechanical
  const m = talking ? Math.abs(Math.sin(t * 11 + Math.sin(t * 3.3 + seed) * 2)) : 0;
  const open = talking && m > 0.35;
  const g = talking ? n(2.6, 1) : 0; // gesture swing
  // talking hands land a "beat" on a word every couple of seconds, alternating hands
  const bp = (t * 0.45 + seed * 0.3) % 1, beatHand = Math.floor(t * 0.45 + seed * 0.3) % 2 ? 1 : -1;
  const beat = talking ? Math.max(0, Math.sin(bp * Math.PI)) ** 3 : 0;
  const headBob = talking ? Math.sin(t * 5.2 + seed) * 2.5 : Math.sin(t * 1.3 + seed) * 1;

  // --- body geometry --------------------------------------------------------------------------
  const legTop = -95 * hgt;
  const torsoTop = -265 * hgt;
  const headCy = torsoTop - HEAD_R + 28;   // big head sits right on the body, no neck
  const bw = 78 * wid;
  const shoulderY = torsoTop + 40;
  let [lx, ly, rx, ry, bend] = ARMS[pose];
  const sh = bw * 0.66;                    // shoulder x distance from the centre (narrow: egg-shaped body)
  const mouthDy = headCy + 36 - shoulderY; // mouth height relative to the shoulder
  let chew = false, bite = false, walkK = 0, nodY = 0, propAt: [number, number] | null = null, propRot = 0;
  const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
  const ss = (k: number) => k * k * (3 - 2 * k);
  if (action === 'eat' || action === 'drink') {
    const P = action === 'eat' ? 3.4 : 4.2, p = (t + seed * 0.9) % P;
    const k = p < 0.5 ? ss(p / 0.5) : p < 1.2 ? 1 : p < 1.7 ? 1 - ss((p - 1.2) / 0.5) : 0;
    rx = lerp(-sh + 70, -sh + 38, k); ry = lerp(80, mouthDy + 16, k); bend = 30;
    bite = action === 'eat' && p > 0.45 && p < 0.7;
    chew = action === 'eat' && p > 1.2 && p < 3.0;
    propAt = [sh + rx, shoulderY + ry - 14];
    propRot = action === 'drink' ? -25 * k : 0;
  } else if (action === 'wash') {
    const a = t * 5.5 + seed;
    lx = sh - 34 + Math.cos(a) * 16; ly = 30 + Math.sin(a) * 10;
    rx = -sh + 34 + Math.cos(a + Math.PI) * 10; ry = 34 + Math.sin(a + Math.PI) * 6; bend = 26;
    propAt = [Math.cos(a) * 8, shoulderY + 34 + Math.sin(a) * 6]; propRot = Math.sin(a) * 18;
  } else if (action === 'type') {
    lx = sh - 46; ly = 104 + Math.max(0, Math.sin(t * 15 + seed)) * -10;
    rx = -sh + 46; ry = 104 + Math.max(0, Math.sin(t * 15 + seed + 2)) * -10; bend = 30;
  } else if (action === 'write') {
    rx = -sh + 46 + Math.sin(t * 9) * 12; ry = 104 + Math.abs(Math.sin(t * 4.5)) * -6; bend = 30;
    propAt = [sh + rx, shoulderY + ry];
  } else if (action === 'walk') {
    walkK = Math.sin(t * 8 + seed);
    lx = -36 + walkK * 26; ly = 116; rx = 36 - walkK * 26; ry = 116; bend = 10;
  } else if (action === 'cheer') {
    const pump = Math.abs(Math.sin(t * 6 + seed));
    lx = -70; ly = -120 - pump * 40; rx = 70; ry = -120 - pump * 40; bend = 0;
  } else if (action === 'clap') {
    const c = Math.abs(Math.sin(t * 7 + seed));
    lx = sh - 20 - c * 30; ly = 50; rx = -sh + 20 + c * 30; ry = 50; bend = 30;
  } else if (action === 'phone') {
    rx = -sh + HEAD_R + 8; ry = mouthDy - 30; bend = 50;
    propAt = [HEAD_R + 10, headCy + 6];
  } else if (action === 'count') {
    lx = sh - 50; ly = 84; rx = -sh + 50 + Math.sin(t * 6) * 8; ry = 70 + Math.sin(t * 12) * 6; bend = 30;
    propAt = [0, shoulderY + 82];
  }
  if (action === 'nod') nodY = Math.max(0, Math.sin(t * 6 + seed)) * 8;
  if (!propAt && prop !== 'none') propAt = [sh + rx, shoulderY + ry - 10];
  const moving = action !== 'none' && action !== 'nod';
  const swing = (k: number) => moving ? 0 : (pose === 'idle' || pose === 'point' || pose === 'present') ? g * 14 * k : g * 6 * k;

  const arm = (side: -1 | 1, hx: number, hy: number) => {
    const sx = side * sh, sy = shoulderY;
    const b = moving ? 0 : side === beatHand ? beat : beat * 0.25;
    const ex = sx + hx + (moving ? 0 : side * b * 26 + g * 6), ey = sy + hy + swing(side) - b * 46;
    const mx = (sx + ex) / 2 + side * bend * 0.6, my = (sy + ey) / 2 + Math.abs(bend) * 0.3;
    return (
      <g>
        <path d={`M${sx} ${sy} Q${mx} ${my} ${ex} ${ey}`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />
        <circle cx={ex} cy={ey} r={7} fill={INK} />
      </g>
    );
  };

  const torso = () => {
    const top = torsoTop, bot = legTop + 8;
    // egg / bean body: narrow at the shoulders, widest low down, round bottom
    const d = `M0 ${top - 4} C${bw * 0.72} ${top - 4} ${bw * 1.05} ${bot - 120} ${bw * 0.98} ${bot - 36}
      Q${bw * 0.92} ${bot + 8} 0 ${bot + 8} Q${-bw * 0.92} ${bot + 8} ${-bw * 0.98} ${bot - 36}
      C${-bw * 1.05} ${bot - 120} ${-bw * 0.72} ${top - 4} 0 ${top - 4} Z`;
    const o = look.outfit ?? 'shirt';
    const main = o === 'suit' ? '#2f3440' : o === 'leather' ? '#1d1d20' : o === 'lab' ? '#f7f7f5' : color;
    return (
      <g>
        <clipPath id={`b${id}`}><path d={d} /></clipPath>
        <path d={d} fill={main} />
        <g clipPath={`url(#b${id})`}>
          <rect x={bw * 0.25} y={top - 10} width={bw} height={400} fill="#000" opacity={0.13} />
          {(o === 'suit' || o === 'leather' || o === 'lab') && (
            <>
              <path d={`M${-bw * 0.32} ${top - 4} L0 ${top + 70} L${bw * 0.32} ${top - 4} Z`} fill={o === 'lab' ? color : '#f4f4f2'} />
              {o === 'suit' && <path d={`M-9 ${top + 6} L9 ${top + 6} L13 ${top + 100} L0 ${top + 118} L-13 ${top + 100} Z`} fill={look.tie ?? '#b8312f'} stroke={INK} strokeWidth={3} />}
              <path d={`M${-bw * 0.36} ${top - 2} L${-6} ${top + 92} M${bw * 0.36} ${top - 2} L${6} ${top + 92}`} stroke={o === 'leather' ? '#55555c' : INK} strokeWidth={4} fill="none" />
              {o === 'leather' && <path d={`M${-bw * 0.55} ${top + 40} l${10} ${60} M${bw * 0.55} ${top + 40} l${-10} ${60}`} stroke="#4a4a52" strokeWidth={4} />}
            </>
          )}
          {o === 'apron' && <path d={`M${-bw * 0.5} ${top + 40} L${bw * 0.5} ${top + 40} L${bw * 0.6} ${bot} L${-bw * 0.6} ${bot} Z`} fill="#fbfbf8" stroke={INK} strokeWidth={3} />}
          {o === 'hoodie' && <path d={`M${-bw * 0.45} ${top + 2} Q0 ${top + 50} ${bw * 0.45} ${top + 2}`} stroke={shade(main, -0.3)} strokeWidth={8} fill="none" />}
          {o === 'turtleneck' && <rect x={-bw * 0.35} y={top - 14} width={bw * 0.7} height={26} rx={10} fill={shade(main, -0.15)} />}
          {o === 'shirt' && <path d={`M${-bw * 0.3} ${top - 2} L0 ${top + 34} L${bw * 0.3} ${top - 2}`} stroke={shade(main, -0.35)} strokeWidth={4} fill="none" />}
        </g>
        <path d={d} fill="none" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      </g>
    );
  };

  const legs = () => sit ? (
    <g stroke={INK} strokeWidth={7} strokeLinecap="round" fill="none">
      <path d={`M-26 ${legTop} L-40 ${legTop + 10} L-40 ${legTop + 90}`} />
      <path d={`M26 ${legTop} L40 ${legTop + 10} L40 ${legTop + 90}`} />
      <ellipse cx={-48} cy={legTop + 92} rx={16} ry={7} fill={INK} />
      <ellipse cx={48} cy={legTop + 92} rx={16} ry={7} fill={INK} />
    </g>
  ) : (
    <g stroke={INK} strokeWidth={7} strokeLinecap="round" fill="none">
      <path d={`M-24 ${legTop} L${-26 - walkK * 26} ${-6 - Math.max(0, walkK) * 14}`} />
      <path d={`M24 ${legTop} L${26 + walkK * 26} ${-6 - Math.max(0, -walkK) * 14}`} />
      <ellipse cx={-34 - walkK * 26} cy={-4 - Math.max(0, walkK) * 14} rx={18} ry={7} fill={INK} />
      <ellipse cx={34 + walkK * 26} cy={-4 - Math.max(0, -walkK) * 14} rx={18} ry={7} fill={INK} />
    </g>
  );

  // --- head --------------------------------------------------------------------------------------
  const hair = () => {
    const h = look.hair ?? 'short';
    const R = HEAD_R;
    const c = hairColor;
    const st = {fill: c, stroke: INK, strokeWidth: SW, strokeLinejoin: 'round' as const};
    switch (h) {
      case 'short':
        return <path d={`M${-R - 4} 6 Q${-R - 6} ${-R - 12} 0 ${-R - 14} Q${R + 6} ${-R - 12} ${R + 4} 6 Q${R * 0.7} ${-R * 0.55} ${R * 0.2} ${-R * 0.62} Q${-R * 0.3} ${-R * 0.4} ${-R - 4} 6 Z`} {...st} />;
      case 'side':
        return <path d={`M${-R - 5} 10 Q${-R - 8} ${-R - 14} ${-10} ${-R - 16} Q${R + 8} ${-R - 14} ${R + 5} 10 Q${R * 0.82} ${-R * 0.5} ${R * 0.35} ${-R * 0.5} L${R * 0.1} ${-R * 0.72} Q${-R * 0.4} ${-R * 0.35} ${-R * 0.82} ${-R * 0.2} Q${-R * 0.95} ${-R * 0.1} ${-R - 5} 10 Z`} {...st} />;
      case 'buzz':
        return <path d={`M${-R + 2} -8 Q${-R} ${-R - 4} 0 ${-R - 6} Q${R} ${-R - 4} ${R - 2} -8 Q${R * 0.6} ${-R * 0.7} 0 ${-R * 0.74} Q${-R * 0.6} ${-R * 0.7} ${-R + 2} -8 Z`} {...st} />;
      case 'curly': {
        const bumps = Array.from({length: 11}, (_, i) => {
          const a = Math.PI * (1.02 + i * 0.096);
          return <circle key={i} cx={Math.cos(a) * (R + 4)} cy={Math.sin(a) * (R + 4) + 4} r={26} {...st} />;
        });
        return <g>{bumps}<path d={`M${-R + 6} -10 Q0 ${-R * 0.9} ${R - 6} -10 L${R - 6} ${-R * 0.5} L${-R + 6} ${-R * 0.5} Z`} fill={c} /></g>;
      }
      case 'bald':
        return <g>
          <path d={`M${-R - 3} 20 Q${-R - 8} -10 ${-R + 10} -30 L${-R + 18} 14 Z`} {...st} />
          <path d={`M${R + 3} 20 Q${R + 8} -10 ${R - 10} -30 L${R - 18} 14 Z`} {...st} />
        </g>;
      case 'long':
        return <path d={`M${-R - 8} ${R + 70} Q${-R - 22} ${-R - 20} 0 ${-R - 16} Q${R + 22} ${-R - 20} ${R + 8} ${R + 70} L${R - 14} ${R + 70} Q${R - 6} ${-R * 0.3} ${R * 0.1} ${-R * 0.62} Q${-R * 0.6} ${-R * 0.3} ${-R + 14} ${R + 70} Z`} {...st} />;
      case 'bun':
        return <g><circle cx={0} cy={-R - 22} r={30} {...st} /><path d={`M${-R - 4} 4 Q${-R - 6} ${-R - 12} 0 ${-R - 12} Q${R + 6} ${-R - 12} ${R + 4} 4 Q${R * 0.5} ${-R * 0.7} 0 ${-R * 0.72} Q${-R * 0.5} ${-R * 0.7} ${-R - 4} 4 Z`} {...st} /></g>;
      case 'swoop':
        return <path d={`M${-R - 4} 0 Q${-R - 10} ${-R - 20} ${R * 0.2} ${-R - 22} Q${R + 20} ${-R - 16} ${R + 6} 4 Q${R * 0.9} ${-R * 0.6} ${R * 0.4} ${-R * 0.55} Q${-R * 0.2} ${-R * 0.56} ${-R * 0.5} ${-R * 0.2} Q${-R * 0.8} 0 ${-R - 4} 0 Z`} {...st} />;
      case 'spiky':
        return <path d={`M${-R - 4} 4 L${-R - 14} ${-R * 0.6} L${-R * 0.55} ${-R * 0.85} L${-R * 0.4} ${-R - 30} L${-R * 0.05} ${-R - 6} L${R * 0.3} ${-R - 30} L${R * 0.5} ${-R - 2} L${R + 16} ${-R * 0.6} L${R + 4} 4 Q${R * 0.5} ${-R * 0.6} 0 ${-R * 0.62} Q${-R * 0.5} ${-R * 0.6} ${-R - 4} 4 Z`} {...st} />;
      default:
        return null;
    }
  };

  const ex = (look2 + glance) * 14;
  const brows = () => {
    const by = -26;
    const shapes: Record<Face, [number, number]> = { // [inner y offset, outer y offset]
      neutral: [0, 0], happy: [-4, -2], worried: [-10, 4], angry: [8, -6], shock: [-14, -12], smug: [2, -6], sad: [-8, 6], determined: [6, -2],
    };
    const [inner, outer] = shapes[face];
    return (
      <g stroke={INK} strokeWidth={5} strokeLinecap="round">
        <line x1={-46 + ex} y1={by + outer} x2={-18 + ex} y2={by + inner} />
        <line x1={18 + ex} y1={by + inner} x2={46 + ex} y2={by + outer} />
      </g>
    );
  };

  const mouth = () => {
    const my = 34, mx = ex * 0.8;
    if (!talking && bite) return <ellipse cx={mx} cy={my + 2} rx={16} ry={12} fill="#5a2a24" stroke={INK} strokeWidth={4} />;
    if (!talking && chew) { const c = Math.abs(Math.sin(t * 9)); return <ellipse cx={mx} cy={my + 2} rx={12 + c * 3} ry={3 + c * 5} fill="#5a2a24" stroke={INK} strokeWidth={4} />; }
    if (open) return <ellipse cx={mx} cy={my + 2} rx={9 + m * 5} ry={5 + m * 9} fill="#5a2a24" stroke={INK} strokeWidth={4} />;
    if (face === 'shock') return <ellipse cx={mx} cy={my + 4} rx={10} ry={13} fill="#5a2a24" stroke={INK} strokeWidth={4} />;
    const curves: Record<Face, string> = {
      neutral: `M${mx - 14} ${my} L${mx + 14} ${my}`,
      happy: `M${mx - 18} ${my - 4} Q${mx} ${my + 14} ${mx + 18} ${my - 4}`,
      smug: `M${mx - 16} ${my + 2} Q${mx + 4} ${my + 8} ${mx + 18} ${my - 6}`,
      worried: `M${mx - 16} ${my + 4} Q${mx - 6} ${my - 4} ${mx} ${my + 2} Q${mx + 8} ${my + 8} ${mx + 16} ${my}`,
      angry: `M${mx - 16} ${my + 6} Q${mx} ${my - 6} ${mx + 16} ${my + 6}`,
      sad: `M${mx - 16} ${my + 8} Q${mx} ${my - 4} ${mx + 16} ${my + 8}`,
      determined: `M${mx - 16} ${my + 2} L${mx + 16} ${my}`,
      shock: '',
    };
    return <path d={curves[face]} stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" />;
  };

  const glasses = () => look.glasses ? (
    <g stroke={INK} strokeWidth={4} fill="#ffffff" fillOpacity={0.18}>
      <rect x={-54 + ex} y={-16} width={40} height={30} rx={9} />
      <rect x={14 + ex} y={-16} width={40} height={30} rx={9} />
      <line x1={-14 + ex} y1={-4} x2={14 + ex} y2={-4} />
    </g>
  ) : null;

  const beard = () => {
    const b = look.beard ?? 'none';
    const bc = look.beardColor ?? hairColor;
    if (b === 'none') return null;
    if (b === 'stubble') return <path d={`M${-HEAD_R + 14} 24 Q0 ${HEAD_R + 16} ${HEAD_R - 14} 24 Q0 ${HEAD_R - 14} ${-HEAD_R + 14} 24 Z`} fill={bc} opacity={0.28} />;
    if (b === 'moustache') return <path d={`M${-22 + ex} 24 Q${ex} 14 ${22 + ex} 24 Q${ex} 30 ${-22 + ex} 24 Z`} fill={bc} stroke={INK} strokeWidth={3} />;
    return <path d={`M${-HEAD_R + 6} 8 Q${-HEAD_R + 10} ${HEAD_R + 20} 0 ${HEAD_R + 26} Q${HEAD_R - 10} ${HEAD_R + 20} ${HEAD_R - 6} 8 Q${HEAD_R * 0.4} 40 0 22 Q${-HEAD_R * 0.4} 40 ${-HEAD_R + 6} 8 Z`} fill={bc} stroke={INK} strokeWidth={SW} />;
  };

  const hat = () => {
    const h = look.hat ?? 'none';
    const hc = look.hatColor ?? '#c43b2f';
    const R = HEAD_R;
    if (h === 'hardhat') return <g><path d={`M${-R - 6} -14 Q${-R} ${-R - 30} 0 ${-R - 30} Q${R} ${-R - 30} ${R + 6} -14 Z`} fill={hc} stroke={INK} strokeWidth={SW} /><rect x={-R - 20} y={-20} width={2 * R + 40} height={14} rx={6} fill={hc} stroke={INK} strokeWidth={SW} /></g>;
    if (h === 'cap') return <g><path d={`M${-R} -18 Q${-R} ${-R - 20} 0 ${-R - 20} Q${R} ${-R - 20} ${R} -18 Z`} fill={hc} stroke={INK} strokeWidth={SW} /><path d={`M${R * 0.2} -20 L${R + 50} -14 Q${R + 50} -4 ${R} -6 Z`} fill={hc} stroke={INK} strokeWidth={SW} /></g>;
    if (h === 'grad') return <g><rect x={-R * 0.6} y={-R - 18} width={R * 1.2} height={30} fill={INK} /><path d={`M${-R - 30} ${-R - 18} L0 ${-R - 46} L${R + 30} ${-R - 18} L0 ${-R + 8} Z`} fill={INK} /></g>;
    return null;
  };

  const head = () => (
    <g transform={`translate(0 ${headCy + headBob + nodY + listenNod}) rotate(${headTilt})`}>
      {(look.hair === 'long') && hair()}
      <clipPath id={`h${id}`}><circle r={HEAD_R} /></clipPath>
      <circle r={HEAD_R} fill={skin} />
      <g clipPath={`url(#h${id})`}>
        <ellipse cx={HEAD_R * 0.95} cy={0} rx={HEAD_R * 0.55} ry={HEAD_R * 1.2} fill="#000" opacity={0.12} />
        {beard()}
      </g>
      <circle r={HEAD_R} fill="none" stroke={INK} strokeWidth={SW} />
      {!back && (
        <>
          <g transform={`translate(0 0) scale(1 ${blink})`}>
            <circle cx={-30 + ex} cy={0} r={7.5} fill={INK} />
            <circle cx={30 + ex} cy={0} r={7.5} fill={INK} />
          </g>
          {brows()}
          {glasses()}
          {mouth()}
          {face === 'happy' && <g fill="#e88b7a" opacity={0.35}><circle cx={-50 + ex} cy={24} r={12} /><circle cx={50 + ex} cy={24} r={12} /></g>}
        </>
      )}
      {look.hair !== 'long' && hair()}
      {back && look.hair && look.hair !== 'bald' && look.hair !== 'none' && (
        <circle r={HEAD_R - 2} fill={hairColor} clipPath={`url(#h${id})`} opacity={0.95} />
      )}
      {hat()}
      {stress && (
        <g stroke={INK} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.9}>
          <path d={`M${-HEAD_R - 30} ${-HEAD_R - 6} q8 -14 16 0 q8 14 16 0`} transform={`rotate(${Math.sin(t * 6) * 8} ${-HEAD_R - 14} ${-HEAD_R - 6})`} />
          <path d={`M${HEAD_R + 2} ${-HEAD_R - 14} q8 -14 16 0 q8 14 16 0`} transform={`rotate(${Math.sin(t * 6 + 1) * 8} ${HEAD_R + 18} ${-HEAD_R - 14})`} />
        </g>
      )}
    </g>
  );

  const propDraw = () => {
    if (!propAt) return null;
    const p = action === 'wash' && prop === 'none' ? 'plate' : prop;
    const [px, py] = propAt;
    const st = {stroke: INK, strokeWidth: 4, strokeLinejoin: 'round' as const};
    let body: React.ReactNode = null;
    switch (p) {
      case 'burger': body = <g>
        <path d="M-38 -4 Q-38 -34 0 -34 Q38 -34 38 -4 Z" fill="#d9954a" {...st} />
        <path d="M-40 -4 l8 6 l8 -6 l8 6 l8 -6 l8 6 l8 -6 l8 6 l8 -6 l8 6 L40 4 L-40 4 Z" fill="#78b84a" {...st} />
        <rect x={-36} y={2} width={72} height={12} rx={5} fill="#f2c230" {...st} />
        <rect x={-38} y={10} width={76} height={14} rx={7} fill="#6b3b22" {...st} />
        <path d="M-36 24 L36 24 Q36 36 0 36 Q-36 36 -36 24 Z" fill="#d9954a" {...st} />
        <g fill="#fff6d6"><circle cx={-14} cy={-22} r={2.5} /><circle cx={6} cy={-26} r={2.5} /><circle cx={20} cy={-18} r={2.5} /></g></g>; break;
      case 'plate': body = <g>
        <ellipse rx={58} ry={22} fill="#fbfbf8" {...st} /><ellipse rx={36} ry={12} fill="none" stroke="#cfd3d6" strokeWidth={4} />
        {action === 'wash' && <g fill="#fff" stroke="#9fc4d8" strokeWidth={3}>{[0, 1, 2, 3, 4].map((i) => {
          const q = (t * 0.9 + i * 0.37 + seed) % 1;
          return <circle key={i} cx={-40 + i * 20 + Math.sin(q * 6 + i) * 6} cy={-10 - q * 120} r={6 + (i % 3) * 3} opacity={1 - q} />;
        })}</g>}</g>; break;
      case 'mug': body = <g><rect x={-20} y={-26} width={40} height={46} rx={6} fill="#f4f1ea" {...st} /><path d="M20 -16 q18 0 18 14 q0 14 -18 14" fill="none" {...st} /><rect x={-14} y={-10} width={28} height={9} rx={3} fill="#d9a441" /></g>; break;
      case 'phone': body = <rect x={-14} y={-28} width={28} height={52} rx={6} fill="#22252b" {...st} />; break;
      case 'paper': body = <g><rect x={-34} y={-44} width={68} height={88} fill="#fbfaf5" {...st} /><path d="M-22 -26 h44 M-22 -10 h36 M-22 6 h44 M-22 22 h30" stroke="#8a96a3" strokeWidth={4} /></g>; break;
      case 'money': body = <g><rect x={-40} y={-20} width={80} height={40} rx={4} fill="#6fae5d" {...st} /><circle r={11} fill="none" stroke="#2f5d2a" strokeWidth={4} /><text x={0} y={7} textAnchor="middle" fontSize={20} fontWeight={700} fill="#2f5d2a">$</text></g>; break;
      case 'fries': body = <g><g stroke={INK} strokeWidth={3} fill="#f2c230">{[-18, -8, 2, 12, 20].map((x, i) => <rect key={i} x={x} y={-44 + (i % 2) * 6} width={8} height={40} />)}</g><path d="M-28 -12 L28 -12 L22 30 L-22 30 Z" fill="#c8372d" {...st} /></g>; break;
      case 'chip': body = <g><rect x={-30} y={-30} width={60} height={60} rx={4} fill="#2b2f36" {...st} /><rect x={-16} y={-16} width={32} height={32} fill="#76b900" opacity={0.85} />
        <g stroke="#d9b55a" strokeWidth={4}>{[-18, -6, 6, 18].map((v) => <g key={v}><line x1={v} y1={-38} x2={v} y2={-30} /><line x1={v} y1={30} x2={v} y2={38} /><line x1={-38} y1={v} x2={-30} y2={v} /><line x1={30} y1={v} x2={38} y2={v} /></g>)}</g></g>; break;
      case 'pen': body = <rect x={-4} y={-30} width={8} height={40} rx={3} fill="#2f6db5" {...st} transform="rotate(30)" />; break;
      case 'trophy': body = <g><path d="M-26 -40 L26 -40 L20 -6 Q0 8 -20 -6 Z" fill="#e3b53a" {...st} /><rect x={-6} y={0} width={12} height={18} fill="#e3b53a" {...st} /><rect x={-22} y={18} width={44} height={12} fill="#7a5a3a" {...st} /></g>; break;
      default: return null;
    }
    return <g transform={`translate(${px} ${py}) rotate(${propRot})`}>{body}</g>;
  };

  const behindArms = pose === 'cross' || pose === 'hold' ? false : true;
  const front = action !== 'none' && action !== 'nod' && action !== 'walk';
  return (
    <g transform={`translate(0 ${action === 'walk' ? -Math.abs(walkK) * 6 : 0}) scale(1 ${breathe})`}>
      <ellipse cx={0} cy={0} rx={bw * 1.1} ry={12} fill="#000" opacity={0.16} />
      {legs()}
      <g transform={`translate(${shiftX} 0) rotate(${lean} 0 ${legTop})`}>
      {behindArms && !front && arm(-1, lx, ly)}
      {behindArms && !front && arm(1, rx, ry)}
      {torso()}
      {(!behindArms && !front) && arm(-1, lx, ly)}
      {(!behindArms && !front) && arm(1, rx, ry)}
      {head()}
      {front && propDraw()}
      {front && arm(-1, lx, ly)}
      {front && arm(1, rx, ry)}
      {!front && propDraw()}
      </g>
    </g>
  );
};
