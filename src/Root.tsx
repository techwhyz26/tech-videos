import React from 'react';
import {Composition} from 'remotion';
import {Video} from './Video';
import {Banner, Logo} from './BrandArt';
import {Thumbnail} from './Thumbnail';
import {CastTest} from './story/CastTest';
import {Story} from './story/Story';
import type {StoryProps} from './story/types';
import type {Spec} from './types';
import {FPS, HEIGHT, WIDTH, totalFrames} from './timeline';
import sample from '../samples/fast-charging.json';

export const Root: React.FC = () => (
  <>
  <Composition
    id="Story"
    component={Story}
    width={1920}
    height={1080}
    fps={30}
    durationInFrames={300}
    defaultProps={{title: '', fps: 30, frames: 300, shots: []} as StoryProps}
    calculateMetadata={({props}: {props: StoryProps}) => ({durationInFrames: Math.max(1, props.frames)})}
  />
  <Composition id="CastTest" component={CastTest} width={1920} height={1080} fps={30} durationInFrames={90} />
  <Composition id="Logo" component={Logo} width={1080} height={1080} fps={FPS} durationInFrames={1} />
  <Composition id="Banner" component={Banner} width={2560} height={1440} fps={FPS} durationInFrames={1} />
  <Composition
    id="Thumbnail"
    component={Thumbnail}
    width={WIDTH}
    height={HEIGHT}
    fps={FPS}
    durationInFrames={1}
    defaultProps={sample as Spec}
  />
  <Composition
    id="Main"
    component={Video}
    width={WIDTH}
    height={HEIGHT}
    fps={FPS}
    durationInFrames={FPS * 30}
    defaultProps={sample as Spec}
    calculateMetadata={({props}: {props: Spec}) => ({durationInFrames: totalFrames(props)})}
  />
  </>
);
