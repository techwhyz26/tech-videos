import type {Action, Face, Look, Pose, Prop} from './Character';

/** What tools/story.py hands to Remotion: every shot already timed (frames) and every drawing inlined. */
export type CharState = {
  pose?: Pose;
  face?: Face;
  stress?: boolean;
  look2?: number;
  x?: number;       // walk to this x (eased over 0.6 s)
  action?: Action;
  prop?: Prop;
};

export type StoryChar = CharState & {
  id: string;
  look: Look;
  x: number;        // feet position on the 1920x1080 stage
  y: number;
  scale?: number;
  flip?: boolean;   // face the other way (mirror)
  sit?: boolean;
  back?: boolean;
};

export type StoryLine = {
  who: string;           // 'narrator' or a character id
  text: string;
  start: number;         // frames from shot start
  dur: number;           // frames
  audio: string;         // staticFile path
  set?: Record<string, CharState>;  // changes from this line on
  bubble?: boolean;      // dialogue text style: false = handwritten text with a tick (default), true = speech bubble
};

export type Shot = {
  kind: 'scene' | 'card' | 'number' | 'headline';
  start: number;         // frames from video start
  dur: number;
  // scene
  bg?: string;           // inner SVG markup of a 1920x1080 drawing (SMIL animation allowed)
  overlay?: string;      // drawn above the characters, same coordinates
  chars?: StoryChar[];
  camera?: {from?: [number, number, number]; to?: [number, number, number]; fixed?: boolean};  // [zoom, centre x, centre y]
  // card / number / headline
  text?: string;
  sub?: string;
  value?: number;        // number shots count up to this
  prefix?: string;
  suffix?: string;
  label?: string;
  paper?: string;        // headline: the paper or site name
  date?: string;
  lines: StoryLine[];
  sfx?: {name: string; at: number; volume?: number}[];
};

export type StoryProps = {
  title: string;
  fps: number;
  frames: number;
  shots: Shot[];
  music?: {src: string; volume: number; frames: number};   // looped under the whole video
  ambience?: {src: string; start: number; dur: number; volume: number; frames: number}[];  // room sound per place
};
