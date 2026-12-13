"""Make the sound effects and the background music bed for documentary-style videos, from scratch
(synthesised here, so there is nothing to license). Writes public/sfx/*.wav.

    python tools/make_sfx.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import soundfile as sf

SR = 44100
OUT = Path(__file__).resolve().parent.parent / "public" / "sfx"
rng = np.random.default_rng(7)


def t(sec: float) -> np.ndarray:
    return np.arange(int(SR * sec)) / SR


def norm(x: np.ndarray, peak: float = 0.9) -> np.ndarray:
    return x / (np.abs(x).max() + 1e-9) * peak


def lowpass(x: np.ndarray, cutoff: np.ndarray | float) -> np.ndarray:
    """One-pole low-pass; cutoff may change over time (Hz per sample)."""
    c = np.broadcast_to(np.asarray(cutoff, dtype=float), x.shape)
    a = 1 - np.exp(-2 * np.pi * c / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += a[i] * (x[i] - acc)
        y[i] = acc
    return y


def stereo(x: np.ndarray, pan: np.ndarray | float = 0.0) -> np.ndarray:
    p = np.broadcast_to(np.asarray(pan, dtype=float), x.shape)
    return np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], axis=1)


def whoosh(sec=0.45):
    n = t(sec)
    env = np.sin(np.pi * (n / sec) ** 0.7) ** 2
    cut = 300 + 5000 * np.sin(np.pi * n / sec) ** 2
    x = lowpass(rng.standard_normal(len(n)), cut) * env
    return stereo(norm(x, 0.8), np.linspace(-0.8, 0.8, len(n)))


def impact(sec=0.9):
    n = t(sec)
    f = 120 * np.exp(-n * 9) + 42
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-n * 5)
    click = lowpass(rng.standard_normal(len(n)), 2500) * np.exp(-n * 60) * 0.6
    tail = lowpass(rng.standard_normal(len(n)), 600) * np.exp(-n * 4) * 0.15
    return stereo(norm(body + click + tail, 0.95))


def pop(sec=0.18):
    n = t(sec)
    f = 900 * np.exp(-n * 30) + 300
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-n * 28)
    return stereo(norm(x, 0.6))


def typing(sec=1.4):
    x = np.zeros(int(SR * sec))
    pos = 0.0
    while pos < sec - 0.05:
        i = int(pos * SR)
        k = t(0.03)
        click = lowpass(rng.standard_normal(len(k)), 4000 + rng.uniform(-800, 800)) * np.exp(-k * 220)
        x[i:i + len(k)] += click * rng.uniform(0.5, 1.0)
        pos += rng.uniform(0.06, 0.13)
    return stereo(norm(x, 0.55))


def glitch(sec=0.3):
    n = t(sec)
    sq = np.sign(np.sin(2 * np.pi * rng.choice([180, 360, 720, 1440], len(n)) * n))
    gate = (np.floor(n * 40) % 2 == 0).astype(float)
    x = (sq * 0.3 + rng.standard_normal(len(n)) * 0.4) * gate * np.exp(-n * 6)
    return stereo(norm(lowpass(x, 6000), 0.45))


def riser(sec=1.6):
    n = t(sec)
    cut = 200 + 7000 * (n / sec) ** 2
    x = lowpass(rng.standard_normal(len(n)), cut) * (n / sec) ** 1.5
    tone = np.sin(2 * np.pi * np.cumsum(200 + 600 * (n / sec) ** 2) / SR) * (n / sec) ** 2 * 0.3
    return stereo(norm(x + tone, 0.6))


def music(sec=95.0, bpm=96):
    """A dark, steady documentary bed: low drone chords, soft kick, ticking hats, slow pad swell."""
    n = t(sec)
    beat = 60 / bpm
    chords = [(55.0, 65.41, 82.41), (49.0, 58.27, 73.42), (43.65, 55.0, 65.41), (49.0, 61.74, 73.42)]
    bar = beat * 4
    drone = np.zeros(len(n))
    for k, ch in enumerate(chords * int(sec // (bar * 4) + 1)):
        a, b = int(k * bar * 2 * SR), int((k + 1) * bar * 2 * SR)
        if a >= len(n):
            break
        seg = n[a:b] - n[a]
        env = np.minimum(1, seg / 0.8) * np.minimum(1, (bar * 2 - seg) / 0.8)
        for f in ch:
            drone[a:b] += (np.sin(2 * np.pi * f * seg) + 0.35 * np.sin(2 * np.pi * f * 2.003 * seg)) * env
    drone = lowpass(drone, 900) * 0.5
    kick = np.zeros(len(n))
    k = t(0.35)
    kshape = np.sin(2 * np.pi * np.cumsum(90 * np.exp(-k * 18) + 45) / SR) * np.exp(-k * 9)
    hat = lowpass(rng.standard_normal(int(SR * 0.05)), 9000) * np.exp(-t(0.05) * 90)
    hat = hat - lowpass(hat, 4000)
    for i in range(int(sec / beat)):
        s = int(i * beat * SR)
        if i % 2 == 0 and s + len(kshape) < len(n):
            kick[s:s + len(kshape)] += kshape
        h = int((i + 0.5) * beat * SR)
        if h + len(hat) < len(n):
            kick[h:h + len(hat)] += hat * 1.6
    x = drone + kick * 0.55
    fade = np.minimum(1, n / 1.5) * np.minimum(1, (sec - n) / 2.5)
    return stereo(norm(x * fade, 0.7))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [("whoosh", whoosh), ("impact", impact), ("pop", pop), ("typing", typing),
                     ("glitch", glitch), ("riser", riser), ("music", music)]:
        sf.write(OUT / f"{name}.wav", fn(), SR)
        print("wrote", OUT / f"{name}.wav")


if __name__ == "__main__":
    main()
