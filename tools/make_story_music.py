"""The music bed for long story videos: a light, curious storytelling groove (soft keys, plucked arpeggio,
round bass, shaker), synthesised here so there is nothing to license. It loops seamlessly.
Writes public/sfx/story_music.mp3.

    python tools/make_story_music.py
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 44100
BPM = 92
BEAT = 60 / BPM
BAR = BEAT * 4
BARS = 48
OUT = Path(__file__).resolve().parent.parent / "public" / "sfx"
rng = np.random.default_rng(11)

# D minor storytelling progression: Dm - Bb - F - C, then Dm - Gm - Bb - A
PROG = [[50, 53, 57, 62], [46, 50, 53, 58], [53, 57, 60, 65], [48, 52, 55, 60],
        [50, 53, 57, 62], [43, 50, 55, 58], [46, 50, 53, 58], [45, 49, 52, 57]]


def hz(m: float) -> float:
    return 440 * 2 ** ((m - 69) / 12)


def add(buf: np.ndarray, at: float, x: np.ndarray) -> None:
    """Mix x into buf at time `at`, wrapping past the end so the loop is seamless."""
    i = int(at * SR) % len(buf)
    n = min(len(x), len(buf) - i)
    buf[i:i + n] += x[:n]
    if n < len(x):
        add(buf, 0, x[n:])


def keys(f: float, dur: float, vel: float = 1.0) -> np.ndarray:
    t = np.arange(int(SR * (dur + 1.2))) / SR
    env = np.exp(-t * 2.2) * np.minimum(1, t / 0.006)
    env *= np.where(t < dur, 1, np.exp(-(t - dur) * 6))
    tone = np.sin(2 * np.pi * f * t) + 0.32 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 5) \
        + 0.08 * np.sin(2 * np.pi * 3 * f * t + 0.3) * np.exp(-t * 9)
    return tone * env * vel


def pluck(f: float, vel: float = 1.0) -> np.ndarray:
    t = np.arange(int(SR * 0.6)) / SR
    env = np.exp(-t * 11) * np.minimum(1, t / 0.003)
    return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 20)) * env * vel


def bass(f: float, dur: float) -> np.ndarray:
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(1, t / 0.01) * np.exp(-t * 1.6) * np.minimum(1, (dur - t) / 0.05)
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * env


def shaker() -> np.ndarray:
    t = np.arange(int(SR * 0.07)) / SR
    x = rng.standard_normal(len(t)) * np.exp(-t * 60) * np.minimum(1, t / 0.008)
    return x - np.convolve(x, np.ones(6) / 6, mode="same")   # keep only the hiss


def main() -> None:
    total = BARS * BAR
    mix = {k: np.zeros(int(SR * total)) for k in ("keys", "pluck", "bass", "shk")}
    for b in range(BARS):
        ch = PROG[b % len(PROG)]
        at = b * BAR
        section = (b // 8) % 6            # 0 intro, then build and breathe
        # keys: chord on beat 1, softer push on the "and" of 2
        for m in ch[1:]:
            add(mix["keys"], at, keys(hz(m + 12), BAR * 0.55, 0.5))
            add(mix["keys"], at + BEAT * 2.5, keys(hz(m + 12), BAR * 0.3, 0.28))
        # plucked arpeggio, eighth notes, from section 1 on
        if section >= 1:
            pattern = [ch[1], ch[2], ch[3], ch[2] + 12, ch[3], ch[2], ch[1] + 12, ch[3]]
            for i, m in enumerate(pattern):
                v = 0.55 if i % 2 == 0 else 0.35
                if section == 3 and i % 2:      # thinner middle section for contrast
                    continue
                add(mix["pluck"], at + i * BEAT / 2, pluck(hz(m + 12), v))
        # bass: root on 1, fifth on 3 (from section 1)
        if section >= 1:
            add(mix["bass"], at, bass(hz(ch[0] - 12), BEAT * 1.8))
            add(mix["bass"], at + BEAT * 2, bass(hz(ch[0] - 5), BEAT * 1.6))
        # shaker on every eighth, accent off-beats (from section 2)
        if section >= 2 and section != 3:
            for i in range(8):
                add(mix["shk"], at + i * BEAT / 2, shaker() * (0.5 if i % 2 else 0.25))
    x = mix["keys"] * 0.42 + mix["pluck"] * 0.30 + mix["bass"] * 0.55 + mix["shk"] * 0.10
    # gentle room: a few short echoes, wrapped for a seamless loop
    room = x.copy()
    for d, g in [(0.083, 0.25), (0.131, 0.18), (0.197, 0.12), (0.293, 0.08)]:
        room += np.roll(x, int(d * SR)) * g
    left = room + np.roll(x, int(0.011 * SR)) * 0.15
    right = room + np.roll(x, int(0.017 * SR)) * 0.15
    st = np.stack([left, right], axis=1)
    st = st / (np.abs(st).max() + 1e-9) * 0.85
    OUT.mkdir(parents=True, exist_ok=True)
    wav = OUT / "story_music.wav"
    sf.write(wav, st, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-b:a", "192k", str(OUT / "story_music.mp3")], check=True)
    wav.unlink()
    print(f"public/sfx/story_music.mp3  ({total:.1f} s, loops)")


if __name__ == "__main__":
    main()
