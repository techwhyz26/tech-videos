import React, {useMemo} from 'react';
import {interpolate, useCurrentFrame} from 'remotion';
import type {Word} from '../types';
import {clamp} from '../theme';
import {bigList, heavy, key} from '../scenes/DocSets';
import {punch} from '../scenes/DocCase';
import {glow, tech} from '../scenes/DocCrt';

const split = (words: Word[], most: number, room: number): Word[][] => {
  const out: Word[][] = [];
  let cur: Word[] = [];
  words.forEach((w, i) => {
    const prev = words[i - 1];
    if (cur.length && (cur.length >= most || cur.reduce((n, x) => n + x.text.length + 1, 0) + w.text.length > room || /[.,!?;:\u2026]["\u201d]?$/.test(prev.text) || w.startMs - prev.endMs > 420)) {
      out.push(cur);
      cur = [];
    }
    cur.push(w);
  });
  if (cur.length) out.push(cur);
  return out;
};
const clean = (t: string) => t.replace(/[.,;:]+$/, '');

/** "case" look: the sentence is set like a film poster. Small thin words lead in, the words that matter stand under them in huge
 *  condensed capitals (scene.emphasis), the threat in red (scene.red). The phrase stays until the next one begins.
 *  props.cap: "top" (default), "mid" or "low"; props.hide: words the picture already shows. */
export const CaseCaptions: React.FC<{words: Word[]; emphasis: string[]; red: string[]; props?: any; frames: number; open?: boolean}> = ({words, emphasis, red, props, frames, open}) => {
  const f = useCurrentFrame();
  const ms = (f / 30) * 1000;
  const hide = useMemo(() => new Set((props?.hide ?? []).map(key)), [props]);
  const chunks = useMemo(() => split(words, 8, 40), [words]);
  const big = useMemo(() => new Set([...emphasis, ...red].map(key)), [emphasis, red]);
  const hot = useMemo(() => new Set(red.map(key)), [red]);
  if (!chunks.length) return null;
  let i = chunks.findIndex((_, k) => ms < (chunks[k + 1]?.[0].startMs ?? Infinity) - 50);
  if (i < 0) i = chunks.length - 1;
  const shown = chunks[i].filter((w) => !hide.has(key(w.text)));
  if (!shown.length) return null;
  const rows: {big: boolean; words: Word[]}[] = [];
  for (const w of shown) {
    const b = big.has(key(w.text));
    const last = rows[rows.length - 1];
    const len = last ? last.words.reduce((n, x) => n + clean(x.text).length + 1, 0) + clean(w.text).length : 0;
    if (last && last.big === b && len <= (b ? 11 : 26)) last.words.push(w);
    else rows.push({big: b, words: [w]});
  }
  const cap = props?.cap ?? 'top';
  const start = chunks[i][0].startMs;
  const now = open && i === 0;   // the very first phrase is readable from frame one
  return (
    <div style={{position: 'absolute', left: 70, right: 70, ...(cap === 'low' ? {bottom: 330} : {top: cap === 'mid' ? 800 : 230}), display: 'flex', flexDirection: 'column', alignItems: 'center',
      transform: `scale(${1 + Math.min(0.05, Math.max(0, ms - start) / 50000)})`, textShadow: '0 4px 26px rgba(0,0,0,0.9), 0 0 5px rgba(0,0,0,0.7)'}}>
      {rows.map((r, k) => {
        const line = r.words.map((w) => clean(w.text)).join(' ');
        const size = r.big ? Math.min(230, 900 / Math.max(2.2, line.length * 0.47)) : 58;
        return (
          <div key={`${i}-${k}`} style={{display: 'flex', gap: r.big ? size * 0.2 : 15, whiteSpace: 'nowrap', lineHeight: r.big ? 1.08 : 1.25, fontSize: size, fontFamily: r.big ? punch : heavy, fontWeight: r.big ? 400 : 500, letterSpacing: r.big ? 0 : '-0.02em', textTransform: r.big ? 'uppercase' : 'none'}}>
            {r.words.map((w, j) => {
              const t = now ? 1 : interpolate(ms, [w.startMs - 50, w.startMs + (r.big ? 90 : 140)], [0, 1], clamp);
              const e = 1 - Math.pow(1 - t, 3);
              return <span key={j} style={{opacity: e, color: hot.has(key(w.text)) ? '#ff2b3d' : r.big ? '#f4f7f6' : '#d9e8ea', filter: t < 1 ? `blur(${(1 - e) * 12}px)` : undefined, transform: r.big ? `scale(${1.35 - 0.35 * e})` : `translateY(${(1 - e) * 16}px)`, display: 'inline-block'}}>{clean(w.text)}</span>;
            })}
          </div>
        );
      })}
    </div>
  );
};

/** "crt" look: one or two glowing capital words at a time in the lower middle, exactly on the voice. */
export const CrtCaptions: React.FC<{words: Word[]; emphasis: string[]; props?: any}> = ({words, emphasis, props}) => {
  const f = useCurrentFrame();
  const ms = (f / 30) * 1000;
  const hide = useMemo(() => new Set((props?.hide ?? []).map(key)), [props]);
  const big = useMemo(() => new Set(emphasis.map(key)), [emphasis]);
  const chunks = useMemo(() => split(words.filter((w) => !hide.has(key(w.text))), 3, 17), [words, hide]);
  const i = chunks.findIndex((c, k) => ms >= c[0].startMs - 50 && ms < Math.min(c[c.length - 1].endMs + 350, (chunks[k + 1]?.[0].startMs ?? Infinity) - 50));
  if (i < 0) return null;
  return (
    <div style={{position: 'absolute', left: 60, right: 60, top: props?.cap === 'mid' ? 880 : 1440, display: 'flex', justifyContent: 'center', gap: 22, fontFamily: tech, fontWeight: 700, textTransform: 'uppercase'}}>
      {chunks[i].map((w, k) => {
        const t = interpolate(ms, [w.startMs - 50, w.startMs + 60], [0, 1], clamp), s = big.has(key(w.text));
        return <span key={k} style={{opacity: t, fontSize: s ? 92 : 68, color: s ? '#d6ffef' : '#fff', textShadow: glow(s ? '#63f5c0' : 'rgba(190,215,255,0.7)'), filter: `blur(${(1 - t) * 8}px)`}}>{clean(w.text)}</span>;
      })}
    </div>
  );
};

/** "reel" look: words that hover in the picture. A thin small line leads in, the words that matter (scene.emphasis, scene.red) grow under it,
 *  and every phrase stands somewhere else: left, right or centre. props.cap: "top" | "mid" | "low" (default) | {y, align}. A word in
 *  props.box gets a red box. Words the picture already shows huge are left out. */
export const ReelCaptions: React.FC<{words: Word[]; emphasis: string[]; red: string[]; props?: any; index: number}> = ({words, emphasis, red, props, index}) => {
  const f = useCurrentFrame();
  const ms = (f / 30) * 1000;
  const gone = useMemo(() => {
    const list = bigList(props), out = new Set<Word>();
    for (const w of words) {
      const k = list.indexOf(key(w.text));
      if (k >= 0) { list.splice(k, 1); out.add(w); }
    }
    return out;
  }, [props, words]);
  const chunks = useMemo(() => split(words, 7, 34), [words]);
  const big = useMemo(() => new Set([...emphasis, ...red, ...(props?.box ?? [])].map(key)), [emphasis, red, props]);
  const hot = useMemo(() => new Set(red.map(key)), [red]), box = useMemo(() => new Set((props?.box ?? []).map(key)), [props]);
  if (!chunks.length || ms < chunks[0][0].startMs - 80) return null;
  let i = chunks.findIndex((_, k) => ms < (chunks[k + 1]?.[0].startMs ?? Infinity) - 60);
  if (i < 0) i = chunks.length - 1;
  const shown = chunks[i].filter((w) => !gone.has(w));
  if (!shown.length || ms > chunks[i][chunks[i].length - 1].endMs + 900) return null;
  const rows: {big: boolean; words: Word[]}[] = [];
  for (const w of shown) {
    const b = big.has(key(w.text)), last = rows[rows.length - 1];
    const len = last ? last.words.reduce((n, x) => n + clean(x.text).length + 1, 0) + clean(w.text).length : 0;
    if (last && last.big === b && len <= (b ? 12 : 26)) last.words.push(w);
    else rows.push({big: b, words: [w]});
  }
  const cap = props?.cap ?? 'low';
  const top = typeof cap === 'object' ? cap.y : cap === 'top' ? 260 : cap === 'mid' ? 860 : 1270;
  const align = (typeof cap === 'object' && cap.align) || ['center', 'left', 'center', 'right'][(index + i) % 4];
  const t0 = shown[0].startMs, age = Math.max(0, ms - t0);
  const items = align === 'left' ? 'flex-start' : align === 'right' ? 'flex-end' : 'center';
  return (
    <div style={{position: 'absolute', left: 80, right: 80, top, display: 'flex', flexDirection: 'column', alignItems: items,
      transform: `translate(${Math.sin(ms / 900) * 7}px, ${Math.sin(ms / 700) * 6 - age / 260}px) scale(${1 + Math.min(0.05, age / 40000)})`,
      transformOrigin: align === 'left' ? '0 50%' : align === 'right' ? '100% 50%' : '50% 50%', textShadow: '0 3px 22px rgba(0,0,0,0.9), 0 0 5px rgba(0,0,0,0.65)'}}>
      {rows.map((r, k) => {
        const line = r.words.map((w) => clean(w.text)).join(' ');
        const size = r.big ? Math.min(150, 880 / Math.max(3, line.length * 0.62)) : 56;
        return (
          <div key={`${i}-${k}`} style={{display: 'flex', gap: r.big ? size * 0.2 : 14, whiteSpace: 'nowrap', lineHeight: r.big ? 1.02 : 1.24, fontSize: size, fontFamily: heavy, fontWeight: r.big ? 900 : 500, letterSpacing: r.big ? '-0.05em' : '-0.02em'}}>
            {r.words.map((w, j) => {
              const t = interpolate(ms, [w.startMs - 70, w.startMs + (r.big ? 130 : 170)], [0, 1], clamp), e = 1 - Math.pow(1 - t, 3), n = key(w.text);
              return <span key={j} style={{opacity: e, color: hot.has(n) ? '#ff3347' : '#f6f2ea', display: 'inline-block', ...(box.has(n) ? {background: '#e3142a', color: '#fff', padding: '0 0.18em 0.06em', textShadow: 'none', clipPath: `inset(0 ${(1 - e) * 100}% 0 0)`} : {}),
                filter: t < 1 ? `blur(${(1 - e) * 18}px)` : undefined, transform: `translateY(${(1 - e) * (r.big ? 46 : 26)}px) scale(${r.big ? 1.18 - 0.18 * e : 1})`}}>{clean(w.text)}</span>;
            })}
          </div>
        );
      })}
    </div>
  );
};
