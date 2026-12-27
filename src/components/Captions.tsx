import React, {useMemo} from 'react';
import {interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import type {Word} from '../types';
import {loadFont as loadPlayfair} from '@remotion/google-fonts/PlayfairDisplay';
import {body, clamp, display} from '../theme';

const serif = loadPlayfair('italic', {weights: ['700'], subsets: ['latin']}).fontFamily;

const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9%$]/g, '');

/** Split the narration into short on-screen phrases of up to three words. */
const chunkWords = (words: Word[]): Word[][] => {
  const chunks: Word[][] = [];
  let cur: Word[] = [];
  let chars = 0;
  words.forEach((w, i) => {
    const prev = words[i - 1];
    const gap = prev ? w.startMs - prev.endMs : 0;
    const prevEndsPhrase = prev ? /[.,!?;:]$/.test(prev.text) : false;
    if (cur.length && (cur.length >= 3 || chars + w.text.length > 18 || gap > 280 || prevEndsPhrase)) {
      chunks.push(cur);
      cur = [];
      chars = 0;
    }
    cur.push(w);
    chars += w.text.length;
  });
  if (cur.length) chunks.push(cur);
  return chunks;
};

export const Captions: React.FC<{
  words: Word[];
  emphasis: string[];
  accent: string;
  style?: 'pop' | 'box' | 'pill' | 'doc';
}> = ({words, emphasis, accent, style = 'pop'}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const ms = (frame / fps) * 1000;
  const chunks = useMemo(() => chunkWords(words), [words]);
  const emph = useMemo(() => new Set(emphasis.map(norm)), [emphasis]);

  if (!chunks.length) return null;
  if (style === 'doc') return <DocWords words={words} emph={emph} accent={accent} ms={ms} />;
  let idx = chunks.findIndex((c) => ms < c[c.length - 1].endMs + 100);
  if (idx === -1) idx = chunks.length - 1;
  const chunk = chunks[idx];

  return (
    <div
      style={{
        position: 'absolute',
        top: 290,
        left: 70,
        right: 70,
        height: 200,
        display: 'flex',
        flexWrap: 'wrap',
        alignItems: 'center',
        alignContent: 'center',
        justifyContent: 'center',
        columnGap: 20,
        textShadow: '0 4px 30px rgba(0,0,0,0.8)',
      }}
    >
      {chunk.map((w, i) => {
        const strong = emph.has(norm(w.text));
        const t = interpolate(ms, [w.startMs - 40, w.startMs + 110], [0, 1], clamp);
        const look: React.CSSProperties = !strong
          ? {fontFamily: body, fontWeight: 600, fontSize: 66, color: '#fff'}
          : style === 'box'
            ? {
                fontFamily: body,
                fontWeight: 700,
                fontSize: 70,
                color: '#fff',
                padding: '0 16px',
                border: `3px solid ${accent}`,
                borderRadius: 8,
                background: `${accent}2e`,
              }
            : style === 'pill'
              ? {
                  fontFamily: body,
                  fontWeight: 700,
                  fontSize: 70,
                  color: '#0a0a0a',
                  padding: '0 22px',
                  borderRadius: 18,
                  background: accent,
                  textShadow: 'none',
                }
              : {fontFamily: display, fontWeight: 400, fontSize: 96, color: accent};
        return (
          <span
            key={`${idx}-${i}`}
            style={{
              ...look,
              lineHeight: 1.15,
              opacity: t,
              transform: `translateY(${(1 - t) * 18}px) scale(${0.92 + t * 0.08})`,
              display: 'inline-block',
            }}
          >
            {w.text}
          </span>
        );
      })}
    </div>
  );
};

/** Documentary captions ("hover text"): a short phrase builds up word by word on the voice. Each word floats in out of a
 *  blur, the whole phrase keeps drifting gently, and an emphasised word is large, italic and glowing with a line drawn
 *  under it. */
const DocWords: React.FC<{words: Word[]; emph: Set<string>; accent: string; ms: number}> = ({words, emph, accent, ms}) => {
  const chunks = useMemo(() => {
    const out: Word[][] = [];
    let cur: Word[] = [];
    words.forEach((w, i) => {
      const chars = cur.reduce((n, x) => n + x.text.length + 1, 0);
      const prev = words[i - 1];
      if (cur.length && (cur.length >= 4 || chars + w.text.length > 20 || /[.,!?;:]$/.test(prev.text) || w.startMs - prev.endMs > 260)) {
        out.push(cur);
        cur = [];
      }
      cur.push(w);
    });
    if (cur.length) out.push(cur);
    // No lonely short word on its own: it joins the phrase before it.
    for (let k = out.length - 1; k > 0; k--) {
      const one = out[k].length === 1 && out[k][0].text.length <= 6;
      if (one && !/[.!?,;:]$/.test(out[k - 1][out[k - 1].length - 1].text)) out[k - 1].push(...out.splice(k, 1)[0]);
    }
    return out;
  }, [words]);
  if (ms < words[0].startMs - 80) return null;
  let i = chunks.findIndex((c, k) => ms < (chunks[k + 1]?.[0].startMs ?? Infinity) - 40);
  if (i === -1) i = chunks.length - 1;
  const chunk = chunks[i];
  const t0 = chunk[0].startMs;
  const drift = Math.sin((ms - t0) / 420) * 5;
  return (
    <div style={{position: 'absolute', top: 1290, left: 70, right: 70, height: 330, display: 'flex', justifyContent: 'center',
      alignContent: 'center', alignItems: 'baseline', columnGap: 22, rowGap: 0, flexWrap: 'wrap',
      transform: `translateY(${drift}px) scale(${1 + Math.min(0.05, (ms - t0) / 30000)})`}}>
      {chunk.map((w, k) => {
        const strong = emph.has(norm(w.text));
        const t = interpolate(ms, [w.startMs - 60, w.startMs + 120], [0, 1], clamp);
        const e = 1 - Math.pow(1 - t, 3);
        const line = interpolate(ms, [w.startMs + 60, w.startMs + 300], [0, 100], clamp);
        const now = ms >= w.startMs - 40 && ms < w.endMs + 60;
        return (
          <span key={`${i}-${k}`} style={{display: 'inline-block', position: 'relative', opacity: e,
            filter: t < 1 ? `blur(${(1 - e) * 16}px)` : undefined,
            transform: `translateY(${(1 - e) * 38}px) scale(${strong ? 1.35 - 0.35 * e : 1 + (now ? 0.04 : 0)})`,
            fontFamily: strong ? serif : body, fontStyle: strong ? 'italic' : 'normal', fontWeight: 700,
            fontSize: strong ? 132 : 80, color: strong ? accent : '#fff', lineHeight: 1.12, letterSpacing: strong ? -2 : -1,
            textShadow: strong
              ? `0 0 34px ${accent}aa, 0 6px 22px rgba(0,0,0,0.95)`
              : '0 4px 18px rgba(0,0,0,0.95), 0 0 5px rgba(0,0,0,0.9)'}}>
            {w.text.replace(/[.,;:]+$/, '')}
            {strong ? <span style={{position: 'absolute', left: 0, bottom: 2, height: 7, width: `${line}%`, borderRadius: 4,
              background: accent, boxShadow: `0 0 18px ${accent}`}} /> : null}
          </span>
        );
      })}
    </div>
  );
};
