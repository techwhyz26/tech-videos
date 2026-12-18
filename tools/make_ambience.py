"""Room sounds for story scenes, synthesised here (nothing to license). Each loops seamlessly (30 s).
Writes public/sfx/amb_<name>.mp3 and a few one-shots (clink, plate, clang, register, crowd_cheer).

    python tools/make_ambience.py
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 44100
SEC = 30.0
N = int(SR * SEC)
OUT = Path(__file__).resolve().parent.parent / "public" / "sfx"
rng = np.random.default_rng(5)


def band(x: np.ndarray, lo: float, hi: float, slope: float = 0.0) -> np.ndarray:
    """Circular band-pass in the frequency domain (circular = the loop has no seam)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = ((f >= lo) & (f <= hi)).astype(float)
    if slope:
        m *= (np.maximum(f, 1) / max(lo, 1)) ** slope
    return np.fft.irfft(X * m, len(x))


def norm(x: np.ndarray, peak: float = 1.0) -> np.ndarray:
    return x / (np.abs(x).max() + 1e-9) * peak


def add(buf: np.ndarray, at: int, x: np.ndarray) -> None:
    at %= len(buf)
    n = min(len(x), len(buf) - at)
    buf[at:at + n] += x[:n]
    if n < len(x):
        add(buf, 0, x[n:])


def tone(partials, decay: float, length: float = 0.6) -> np.ndarray:
    t = np.arange(int(SR * length)) / SR
    x = sum(a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * decay * (1 + i * 0.4))
            for i, (f, a) in enumerate(partials))
    return x * np.minimum(1, t / 0.0015)


def clink() -> np.ndarray:      # fork on a plate, spoon in a mug
    base = rng.uniform(2200, 3600)
    return tone([(base, 1), (base * 1.62, 0.6), (base * 2.37, 0.4), (base * 3.1, 0.25)], rng.uniform(18, 35))


def plate() -> np.ndarray:      # plates knocking together
    base = rng.uniform(900, 1400)
    knock = band(rng.standard_normal(int(SR * 0.05)), 400, 4000) * np.exp(-np.arange(int(SR * 0.05)) / SR * 90)
    ring = tone([(base, 1), (base * 1.8, 0.7), (base * 2.9, 0.4)], 12, 0.5)
    ring[:len(knock)] += norm(knock, 1.2)
    return ring


def clang() -> np.ndarray:      # a pot or tray
    return tone([(420, 1), (690, 0.8), (1130, 0.6), (1710, 0.4), (2480, 0.3)], 4, 1.6)


def talkers(n: int, level_db: float = 0) -> np.ndarray:
    """Restaurant chatter: many voice-band noises gated in syllables and phrases, never intelligible."""
    out = np.zeros(N)
    for k in range(n):
        voice = band(rng.standard_normal(N), rng.uniform(220, 380), rng.uniform(2200, 3400), -0.35)
        # syllables 3-6 per second inside phrases of 1-4 s with pauses
        env = np.zeros(N)
        t = rng.uniform(0, 2)
        while t < SEC:
            phrase = rng.uniform(1, 4)
            rate = rng.uniform(3, 6)
            for s in range(int(phrase * rate)):
                st = t + s / rate
                ln = int(SR / rate * rng.uniform(0.5, 0.9))
                w = np.hanning(ln) * rng.uniform(0.5, 1)
                add(env, int(st * SR), w)
            t += phrase + rng.uniform(0.4, 2.5)
        pitchy = 1 + 0.3 * np.sin(2 * np.pi * rng.uniform(80, 200) * np.arange(N) / SR)   # a hint of voicing
        out += voice * env * pitchy * rng.uniform(0.4, 1)
    return norm(band(out, 150, 3500)) * 10 ** (level_db / 20)


def room(level: float) -> np.ndarray:
    return norm(band(rng.standard_normal(N), 30, 250)) * level


def scatter(fn, every: tuple[float, float], level: float) -> np.ndarray:
    out = np.zeros(N)
    t = rng.uniform(0, every[1])
    while t < SEC:
        add(out, int(t * SR), fn() * rng.uniform(0.4, 1) * level)
        t += rng.uniform(*every)
    return out


def water() -> np.ndarray:
    x = band(rng.standard_normal(N), 700, 7000, -0.5)
    flutter = 0.6 + 0.4 * np.abs(band(rng.standard_normal(N), 4, 40))
    flutter = flutter / flutter.max()
    return norm(x * flutter)


def keyboard(level: float) -> np.ndarray:
    out = np.zeros(N)
    t = rng.uniform(0, 3)
    click = band(rng.standard_normal(int(SR * 0.012)), 1500, 8000) * np.exp(-np.arange(int(SR * 0.012)) / SR * 400)
    while t < SEC:
        burst = rng.uniform(1.5, 5)
        k = t
        while k < t + burst:
            add(out, int(k * SR), click * rng.uniform(0.5, 1))
            k += rng.uniform(0.06, 0.2)
        t += burst + rng.uniform(2, 7)
    return norm(out) * level


def cars(level: float) -> np.ndarray:
    out = np.zeros(N)
    t = rng.uniform(0, 4)
    while t < SEC:
        d = rng.uniform(3, 6)
        n = int(SR * d)
        x = band(rng.standard_normal(n), 60, rng.uniform(900, 1600))
        bell = np.exp(-((np.arange(n) / n - 0.5) ** 2) / 0.03)
        add(out, int(t * SR), x * bell * rng.uniform(0.5, 1))
        t += rng.uniform(2, 6)
    return norm(out) * level


def crickets(level: float) -> np.ndarray:
    t = np.arange(N) / SR
    out = np.zeros(N)
    for f, rate, ph in [(4400, 2.2, 0), (4700, 2.7, 1.3), (5100, 1.9, 2.1)]:
        gate = (np.sin(2 * np.pi * rate * t + ph) > 0.6).astype(float) * (np.sin(2 * np.pi * 30 * t) > 0)
        out += np.sin(2 * np.pi * f * t) * band(gate, 0, 400)
    return norm(out) * level


def write(name: str, mono: np.ndarray, width: float = 0.35) -> None:
    left = mono + np.roll(mono, int(0.013 * SR)) * width
    right = mono + np.roll(mono, int(0.021 * SR)) * width
    st = norm(np.stack([left, right], axis=1), 0.8)
    wav = OUT / f"{name}.wav"
    sf.write(wav, st, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-b:a", "160k", str(OUT / f"{name}.mp3")], check=True)
    wav.unlink()
    print(f"public/sfx/{name}.mp3")


def one_shot(name: str, x: np.ndarray) -> None:
    sf.write(OUT / f"{name}.wav", norm(x, 0.8), SR)
    print(f"public/sfx/{name}.wav")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    write("amb_restaurant", talkers(14) * 0.8 + room(0.35) + scatter(clink, (0.3, 1.6), 0.5) + scatter(plate, (2, 6), 0.35))
    write("amb_kitchen", water() * 0.55 + scatter(plate, (0.6, 2.2), 0.7) + scatter(clink, (0.4, 1.4), 0.45)
          + scatter(clang, (4, 9), 0.4) + talkers(4, -10) + room(0.3))
    write("amb_office", room(0.5) + band(rng.standard_normal(N), 100, 900) * 0.08 + keyboard(0.35) + talkers(3, -16))
    write("amb_street", room(0.6) + cars(0.8) + talkers(5, -12) * 0.5)
    write("amb_crowd", talkers(40) + room(0.4))
    write("amb_night", crickets(0.25) + room(0.3))
    write("amb_lab", room(0.4) + band(rng.standard_normal(N), 200, 1200) * 0.12
          + np.sin(2 * np.pi * 120 * np.arange(N) / SR) * 0.05 + keyboard(0.25))
    one_shot("clink", clink())
    one_shot("plate", plate())
    one_shot("clang", clang())


if __name__ == "__main__":
    main()
