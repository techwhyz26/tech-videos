"""Draws the two surfaces the doc style's sets stand on (public/sets/cork.jpg and paper.jpg), from noise."""
import subprocess
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "public" / "sets"
rng = np.random.default_rng(3)


def blur(a, r):
    k = np.exp(-np.linspace(-2, 2, 2 * r + 1) ** 2); k /= k.sum()
    f = lambda v: np.convolve(np.pad(v, r, mode="wrap"), k, "valid")
    return np.apply_along_axis(f, 1, np.apply_along_axis(f, 0, a))


def norm(a):
    return (a - a.mean()) / a.std()


def save(name, img):
    h, w, _ = img.shape
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-i", "-", "-q:v", "3", str(OUT / name)],
                   input=np.clip(img, 0, 255).astype(np.uint8).tobytes(), check=True)


OUT.mkdir(exist_ok=True)
n = lambda r: norm(blur(rng.standard_normal((1000, 1000)), r))
chips = np.clip(n(4) - .9, 0, 2)[..., None]; dark = np.clip(n(3) - 1.2, 0, 2)[..., None]
save("cork.jpg", np.array([158, 108, 62]) + 13 * n(2)[..., None] + 9 * n(30)[..., None] + chips * np.array([42, 36, 26]) - dark * np.array([62, 48, 34]))
save("paper.jpg", np.array([233, 224, 204]) + 2.6 * n(1)[..., None] + 5 * n(40)[..., None] * np.array([1, 1.05, 1.3]))
