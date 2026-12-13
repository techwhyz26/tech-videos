import React, {useLayoutEffect, useRef} from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import type {Spec} from './types';
import {pickTheme} from './theme';
import {Background} from './components/Background';
import {ART_STYLE} from './scenes/ArtScene';

const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9]/g, '');

/**
 * The cover image for Instagram and YouTube (1080x1920): a big headline over the video's main drawing.
 *
 * spec.thumbnail (all optional):
 *   text       short headline, 2-6 words (default: the video's title)
 *   highlight  words of `text` drawn in the accent colour (default: the first scene's emphasis)
 *   art        name of the drawing to show (default: the first art scene's drawing)
 *   at         second of the drawing's animation to show (default 4, when everything has popped in)
 *
 * Everything important stays inside the middle 1080x1440, the part Instagram's profile grid shows.
 */
export const Thumbnail: React.FC<Spec> = (spec) => {
  const theme = pickTheme(spec.theme, spec.slug);
  const thumb = (spec as any).thumbnail ?? {};
  const text: string = thumb.text || spec.title;
  const arts = spec.scenes.filter((s) => s.type === 'art' && s.props?.svg);
  const scene = arts.find((s) => s.props?.art === thumb.art) ?? arts[0];
  const svgMarkup: string = scene?.props?.svg ?? '';
  const at: number = typeof thumb.at === 'number' ? thumb.at : 4;
  const hi = new Set<string>((thumb.highlight ?? spec.scenes[0]?.emphasis ?? []).flatMap((w: string) => w.split(/\s+/)).map(norm));

  const words = text.split(/\s+/).filter(Boolean);
  // Biggest size whose wrapped lines fit the 960x430 headline box (display fonts are ~0.47em per letter).
  const linesAt = (px: number) => {
    const perLine = 960 / (px * 0.47);
    let lines = 1;
    let used = 0;
    for (const w of words) {
      const need = used ? used + 1 + w.length : w.length;
      if (need > perLine && used) {
        lines += 1;
        used = w.length;
      } else used = need;
    }
    return lines;
  };
  const size = [210, 190, 172, 156, 140, 126, 112, 100, 90].find((px) => linesAt(px) * px * 1.04 <= 430) ?? 84;

  const ref = useRef<SVGSVGElement>(null);
  useLayoutEffect(() => {
    const svg = ref.current;
    if (!svg) return;
    svg.pauseAnimations();
    svg.setCurrentTime(at);
  }, [at, svgMarkup]);

  const vars = {
    '--body': theme.body,
    '--display': theme.display,
    '--bg': theme.bg,
    '--accent': theme.accent,
    '--accent2': theme.accent2,
  } as React.CSSProperties;

  return (
    <AbsoluteFill style={{...vars, fontFamily: theme.body, color: '#fff', backgroundColor: theme.bg}}>
      <Background theme={theme} />
      {thumb.src ? (
        <>
          <Img src={/^https?:/.test(thumb.src) ? thumb.src : staticFile(thumb.src)}
            style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover',
              objectPosition: thumb.focus ?? '50% 30%', filter: 'contrast(1.1) saturate(0.9)'}} />
          <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.9) 0%, rgba(0,0,0,0.75) 35%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.5) 100%)'}} />
        </>
      ) : svgMarkup ? (
        <svg
          ref={ref}
          viewBox="0 0 1000 1000"
          style={{position: 'absolute', left: 60, top: 760, width: 960, height: 960, overflow: 'visible'}}
          dangerouslySetInnerHTML={{__html: ART_STYLE + svgMarkup}}
        />
      ) : null}
      {/* Darken behind the headline so it reads over any drawing. */}
      <AbsoluteFill hidden={!!thumb.src}
        style={{background: `linear-gradient(180deg, ${theme.bg} 0%, ${theme.bg}ee 30%, ${theme.bg}00 48%)`}}
      />
      <div
        style={{
          position: 'absolute',
          top: 270,
          left: 0,
          right: 0,
          textAlign: 'center',
          fontSize: 30,
          fontWeight: 700,
          letterSpacing: 12,
          textTransform: 'uppercase',
          color: theme.accent,
        }}
      >
        {spec.brand?.name ?? 'TechWhyz'}
      </div>
      <div
        style={{
          position: 'absolute',
          top: 330,
          left: 60,
          right: 60,
          height: 450,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        <div
          style={{
            fontFamily: theme.display,
            fontSize: size,
            lineHeight: 1.02,
            textAlign: 'center',
            textTransform: 'uppercase',
            textShadow: '0 8px 30px rgba(0,0,0,0.85)',
          }}
        >
          {words.map((w, i) => (
            <span key={i} style={{color: hi.has(norm(w)) ? theme.accent : '#fff'}}>
              {w}
              {i < words.length - 1 ? ' ' : ''}
            </span>
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};
