/** One volume for every sound effect (owner's decision, 2026-12-27: nothing suddenly loud or quiet). Each number brings that
 * file to the same loudness, about 12 dB under the voice. New file in public/sfx: measure its loudest 100 ms and add it. */
const LEVEL: Record<string, number> = {
  "boom": 0.054,
  "clang": 0.112,
  "clink": 0.152,
  "cut1": 0.177,
  "cut2": 0.173,
  "cut3": 0.178,
  "glitch": 0.367,
  "heartbeat": 0.083,
  "impact": 0.074,
  "paper": 0.34,
  "plate": 0.178,
  "pop": 0.156,
  "riser": 0.188,
  "scribble": 0.291,
  "shutter": 0.373,
  "sub": 0.055,
  "suck": 0.167,
  "swish1": 0.325,
  "swish2": 0.291,
  "swish3": 0.332,
  "tick": 0.239,
  "typing": 0.69,
  "whoosh": 0.156
};

export const sfxLevel = (file: string) => LEVEL[file.replace(/^.*\//, '').replace(/\.wav$/, '')] ?? 0.12;

/** The music bed never moves: the same level from the first frame to the last. */
export const MUSIC = 0.11;
