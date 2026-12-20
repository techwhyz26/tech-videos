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
  kind: 'scene' | 'card' | 'number' | 'headline' | 'logos' | 'quote' | 'diagram';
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
  // number: how it is shown (story.py rotates through these when "style" is missing)
  style?: 'bars' | 'odometer' | 'gauge' | 'coins' | 'stamp' | 'line' | 'compare' | 'dots' | 'clock';
  color?: 'amber' | 'blue' | 'coral' | 'violet' | 'teal' | 'green' | 'red';
  max?: number;              // gauge / clock full scale
  of?: number;               // dots: value lit out of this many
  points?: number[];         // line chart values, oldest first
  pointLabels?: string[];    // line chart x labels
  compare?: {label: string; value: number; logo?: string}[];
  // logos / quote / scenes: company logos (story.py resolves names to files in public/logos)
  logos?: {name: string; src: string; x?: number; y?: number; w?: number; plate?: boolean}[];
  logo?: string;             // quote: the speaker's company logo
  join?: string;             // logos: drawn between them ("+", "vs", "->")
  who?: string;              // quote: who said it
  source?: string;           // quote: where and when
  // diagram: an animated explanation of the real mechanism
  type?: 'multiply' | 'curve' | 'lattice' | 'lattice3d' | 'keys';
  a?: number;                // multiply: the two primes
  b?: number;
  labels?: Record<string, string>;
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
