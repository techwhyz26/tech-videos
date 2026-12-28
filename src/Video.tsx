import {MUSIC, sfxLevel} from './sfx';
import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import type {SceneProps, SceneType, Spec} from './types';
import {resolveTimeline} from './timeline';
import {clamp, pickTheme} from './theme';
import {Background, Brand} from './components/Background';
import {Captions} from './components/Captions';
import {TitleScene} from './scenes/TitleScene';
import {CrowdScene} from './scenes/CrowdScene';
import {PillsScene} from './scenes/PillsScene';
import {HubScene} from './scenes/HubScene';
import {StepsScene} from './scenes/StepsScene';
import {StatScene} from './scenes/StatScene';
import {CompareScene} from './scenes/CompareScene';
import {IconScene} from './scenes/IconScene';
import {WordsScene} from './scenes/WordsScene';
import {ChartScene} from './scenes/ChartScene';
import {PhoneScene} from './scenes/PhoneScene';
import {CardScene} from './scenes/CardScene';
import {GridScene} from './scenes/GridScene';
import {ImageScene} from './scenes/ImageScene';
import {ArtScene} from './scenes/ArtScene';
import {DocScene, Look} from './scenes/DocScene';
import {Screen} from './scenes/DocCrt';
import {CaseCaptions, CrtCaptions, ReelCaptions} from './components/LookCaptions';
import {Boards, shownBig} from './scenes/DocSets';

const SCENES: Record<SceneType, React.FC<SceneProps>> = {
  title: TitleScene,
  crowd: CrowdScene,
  pills: PillsScene,
  hub: HubScene,
  steps: StepsScene,
  stat: StatScene,
  compare: CompareScene,
  icon: IconScene,
  words: WordsScene,
  chart: ChartScene,
  phone: PhoneScene,
  card: CardScene,
  grid: GridScene,
  image: ImageScene,
  art: ArtScene,
  doc: DocScene,
};

/** Entrance (rotates between fade, rise and zoom), slow camera push, and exit fade for one scene. */
const Shell: React.FC<{frames: number; index: number; last?: boolean; children: React.ReactNode}> = ({
  frames,
  index,
  last,
  children,
}) => {
  const frame = useCurrentFrame();
  const out = Math.max(9, frames - 5);
  // The video loops: the first scene starts fully visible and the last one never fades out, so the seam is invisible.
  const opacity = frames < 16 ? 1 : interpolate(frame, [0, 6, out, frames], [index === 0 ? 1 : 0, 1, 1, last ? 1 : 0], clamp);
  const enter = index === 0 ? 0 : interpolate(frame, [0, 9], [1, 0], clamp);
  const push = 1 + (frame / Math.max(1, frames)) * 0.045;
  const mode = index % 3;
  const transform =
    mode === 1
      ? `translateY(${enter * 70}px) scale(${push})`
      : mode === 2
        ? `scale(${push * (1 - enter * 0.08)})`
        : `scale(${push})`;
  return <AbsoluteFill style={{opacity, transform}}>{children}</AbsoluteFill>;
};

export const Video: React.FC<Spec> = (spec) => {
  if (spec.style === 'doc') return <DocVideo {...spec} />;
  const timeline = resolveTimeline(spec);
  const theme = pickTheme(spec.theme, spec.slug);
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
      {timeline.map((s, i) => {
        const Comp = SCENES[s.type] ?? TitleScene;
        return (
          <Sequence key={i} from={s.from} durationInFrames={s.frames}>
            {/* An inverted scene flips to a light background while keeping its hues. */}
            <AbsoluteFill style={s.invert ? {filter: 'invert(1) hue-rotate(180deg)'} : undefined}>
              {s.invert ? <AbsoluteFill style={{backgroundColor: theme.bg}} /> : null}
              <Shell frames={s.frames} index={i} last={i === timeline.length - 1}>
                <Comp props={s.props ?? {}} accent={theme.accent} frames={s.frames} />
              </Shell>
              <Captions words={s.words} emphasis={s.emphasis ?? []} accent={theme.accent} style={theme.caption} />
            </AbsoluteFill>
            {s.audio ? <Audio src={staticFile(s.audio)} /> : null}
            {/* A soft wooden cut sound on every scene change (the same one the doc style uses). */}
            <Audio src={staticFile(`sfx/cut${(i % 3) + 1}.wav`)} volume={0.22} />
          </Sequence>
        );
      })}
      {/* Music bed from the first frame at full level (no fade-in, no progress bar: the video loops). */}
      <Audio src={staticFile((spec as any).music ?? 'sfx/music.mp3')} startFrom={60} volume={0.12} />
      {spec.brand?.name ? <Brand name={spec.brand.name} /> : null}
    </AbsoluteFill>
  );
};

const key = (w: string) => w.toLowerCase().replace(/[^a-z0-9$%]/g, '');
const asks = (s: {narration?: string}) => /\?$/.test((s.narration ?? '').trim());

/** Documentary look: real footage with hard cuts, one or two words of caption at a time. */
const DocVideo: React.FC<Spec> = (spec) => {
  const timeline = resolveTimeline(spec);
  const theme = pickTheme(spec.theme, spec.slug);
  const look: string = (spec as any).look ?? '';
  const Frame = look === 'crt' ? Screen : React.Fragment;
  const vars = {
    '--body': theme.body,
    '--display': theme.display,
    '--bg': '#000',
    '--accent': theme.accent,
    '--accent2': theme.accent2,
  } as React.CSSProperties;
  return (
    <Boards.Provider value={(spec as any).boards ?? {}}>
    <Look.Provider value={look}>
    <AbsoluteFill style={{...vars, fontFamily: theme.body, color: '#fff', backgroundColor: '#000'}}>
      <Frame>
      {timeline.map((s, i) => {
        const Comp = SCENES[s.type] ?? DocScene;
        return (
          <Sequence key={i} from={s.from} durationInFrames={s.frames}>
            <Comp props={{...s.props, _i: i}} accent={theme.accent} frames={s.frames} words={s.words} />
            {look === 'reel' ? <ReelCaptions words={s.words} emphasis={s.emphasis ?? []} red={(s as any).red ?? []} props={s.props} index={i} />
              : look === 'case' ? <CaseCaptions words={s.words} emphasis={s.emphasis ?? []} red={(s as any).red ?? []} props={s.props} frames={s.frames} open={i === 0} />
              : look === 'crt' ? <CrtCaptions words={s.words} emphasis={s.emphasis ?? []} props={s.props} />
              : <Captions words={s.words.filter((w) => !shownBig(s.props).has(key(w.text)))} emphasis={s.emphasis ?? []} accent={theme.accent} style="doc" />}
            {s.audio ? <Audio src={staticFile(s.audio)} volume={(s as any).gain ?? 1} /> : null}
            {/* A soft click under each emphasised word, a riser that ends on every question, a hit on its answer. */}
            {s.words.filter((w) => (s.emphasis ?? []).some((e) => key(e) === key(w.text))).map((w, j) => (
              <Sequence key={j} from={Math.max(0, Math.round((w.startMs / 1000) * 30) - 1)} durationInFrames={8} layout="none">
                <Audio src={staticFile(j % 2 ? 'sfx/pop.wav' : 'sfx/tick.wav')} volume={sfxLevel(j % 2 ? 'pop' : 'tick')} />
              </Sequence>
            ))}
            {asks(s) && s.frames > 24 ? (
              <Sequence from={Math.max(0, s.frames - 48)} layout="none"><Audio src={staticFile('sfx/riser.wav')} volume={sfxLevel('riser')} /></Sequence>
            ) : null}
            {i > 0 && asks(timeline[i - 1]) ? <Audio src={staticFile('sfx/boom.wav')} volume={sfxLevel('boom')} /> : null}
            {(s as any).heartbeat ? [0, 1, 2, 3, 4].filter((b) => b * 30 < s.frames).map((b) => (
              <Sequence key={`h${b}`} from={b * 30} layout="none"><Audio src={staticFile('sfx/heartbeat.wav')} volume={sfxLevel('heartbeat')} /></Sequence>
            )) : null}
          </Sequence>
        );
      })}
      </Frame>
      {/* Music bed under the voice: one steady level from the first frame to the last (the video loops). */}
      <Audio src={staticFile((spec as any).music ?? 'sfx/music_tense.mp3')} loop volume={MUSIC} />
      {spec.brand?.name ? <Brand name={spec.brand.name} /> : null}
    </AbsoluteFill>
    </Look.Provider>
    </Boards.Provider>
  );
};
