"""Makes the doc style's own sounds and its tense music bed (all synthesised here, so there are no rights to clear).

    python tools/make_sfx_doc.py      writes public/sfx/{tick,boom,heartbeat,shutter,suck,scribble}.wav and music_tense.mp3
"""
import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf

OUT = Path(__file__).resolve().parent.parent / "public" / "sfx"
SR = 44100
rng = np.random.default_rng(7)


def t(sec):
    return np.arange(int(SR * sec)) / SR


def noise(sec):
    return rng.standard_normal(int(SR * sec))


def band(x, lo, hi):
    F = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    F *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(F, len(x))


def save(name, x, peak=0.8):
    sf.write(OUT / name, (x / np.abs(x).max() * peak).astype(np.float32), SR)


def thump(sec, f0, f1, k):
    x = t(sec)
    return np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-x * 28)) / SR) * np.exp(-x * k)


def main():
    x = t(.07); save("tick.wav", np.sin(2 * np.pi * 2300 * x) * np.exp(-x * 110) + .5 * band(noise(.07), 3000, 9000) * np.exp(-x * 160))
    x = t(1.6); save("boom.wav", thump(1.6, 150, 38, 3.2) + .25 * band(noise(1.6), 60, 900) * np.exp(-x * 9), .9)
    h = np.zeros(int(SR * 1.0)); a = thump(.3, 90, 46, 14); h[:len(a)] += a; k = int(.27 * SR); h[k:k + len(a)] += .7 * a; save("heartbeat.wav", h)
    s = np.zeros(int(SR * .22))
    for at in (0, .085):
        n = band(noise(.06), 1500, 9000) * np.exp(-t(.06) * 70); i = int(at * SR); s[i:i + len(n)] += n
    save("shutter.wav", s, .6)
    x = t(.7); save("suck.wav", band(noise(.7), 400, 6000) * (x / .7) ** 3.2, .6)
    x = t(.55); save("scribble.wav", band(noise(.55), 1800, 7000) * (.35 + .65 * np.abs(np.sin(2 * np.pi * 8 * x))) * np.minimum(1, (.55 - x) * 12), .45)

    beat, bars = 60 / 104, 28                       # tense bed: pulsing bass, soft clock, dark chords
    n = int(SR * beat * 4 * bars); m = np.zeros(n)
    roots = [36.71, 36.71, 29.14, 32.70]            # D, D, Bb, C
    def add(sig, at, v):
        i = int(at * SR); e = min(n, i + len(sig)); m[i:e] += v * sig[:e - i]
    for b in range(bars):
        r = roots[b % 4]; at = b * 4 * beat; L = 4 * beat; x = t(L)
        env = np.minimum(1, x * 2) * np.minimum(1, (L - x) * 3)
        pad = sum(np.sin(2 * np.pi * r * q * d * x) for q in (4, 4.757, 5.993) for d in (.997, 1.003)) * env
        add(pad, at, .045)
        for e in range(8):
            y = t(beat / 2); f = r * 2
            add((np.sin(2 * np.pi * f * y) + .4 * np.sin(4 * np.pi * f * y) + .2 * np.sin(6 * np.pi * f * y)) * np.exp(-y * 7), at + e * beat / 2, .42 if e % 4 == 0 else .26)
        for q in range(4):
            y = t(.05); add(band(noise(.05), 5000, 12000) * np.exp(-y * 120), at + q * beat + beat / 2, .11)
        add(thump(.5, 120, 42, 8), at, .55)
        if b % 2: add(thump(.4, 120, 42, 9), at + 2.5 * beat, .4)
    wav = OUT / "_m.wav"; save("_m.wav", np.tanh(m * 1.1), .85)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-b:a", "160k", str(OUT / "music_tense.mp3")], check=True); wav.unlink()


if __name__ == "__main__":
    main()
