"""Cut the main subject (a person, a car, a rocket) out of a clip, so text and effects can stand behind it.

    python tools/cutout.py photo <slug> <clip name or picture> <second> <name>    one frame -> media/<name>.png (transparent)
    python tools/cutout.py video <slug> <clip name>                              whole clip -> media/<clip>-fg.webm (transparent)

Uses models/isnet-general-use.onnx (rembg project, runs offline). Keep "video" for clips of at most 4 seconds.
Use the results in the spec with the shot kinds "cutout" (`fg`) and "depth" (`fg`), see src/scenes/DocReel.tsx.
"""
from __future__ import annotations

import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import onnxruntime as ort

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "models" / "isnet-general-use.onnx"
N = 1024


def _session(threads: int) -> ort.InferenceSession:
    if not MODEL.exists():
        sys.exit("models/isnet-general-use.onnx is missing (rembg release v0.0.0 on GitHub, 170 MB)")
    o = ort.SessionOptions()
    o.intra_op_num_threads = threads
    return ort.InferenceSession(str(MODEL), o, providers=["CPUExecutionProvider"])


def _frames(src: Path, w: int, h: int, args: list[str]) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", *args, "-i", str(src), "-vf", f"scale={w}:{h}:flags=area,fps=30", *(["-frames:v", "1"] if args else []),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def _size(src: Path) -> tuple[int, int]:
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(src)],
                         capture_output=True, text=True, check=True).stdout
    w, h = out.strip().strip(",").split(",")[:2]
    return int(w), int(h)


def _mask(sess: ort.InferenceSession, small: np.ndarray) -> np.ndarray:
    x = (small.astype(np.float32) / 255 - 0.5).transpose(2, 0, 1)[None]
    m = sess.run(["output_image"], {"input_image": x})[0][0, 0]
    m = (m - m.min()) / max(1e-6, m.max() - m.min())
    return (np.clip((m - 0.18) / 0.7, 0, 1) * 255).astype(np.uint8)   # pull the soft edge in a little: no halo


def _merge(src: Path, masks: np.ndarray, w: int, h: int, args: list[str], codec: list[str], out: Path) -> None:
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", *args, "-i", str(src), "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{N}x{N}", "-r", "30", "-i", "-",
                          "-filter_complex", f"[0:v]fps=30[a];[1:v]scale={w}:{h}:flags=bicubic[m];[a][m]alphamerge", *codec, str(out)], stdin=subprocess.PIPE)
    p.stdin.write(masks.tobytes())
    p.stdin.close()
    if p.wait():
        sys.exit("ffmpeg failed")


def main() -> None:
    a = sys.argv[1:]
    if len(a) < 3 or a[0] not in ("photo", "video"):
        sys.exit(__doc__)
    media = ROOT / "public" / "videos" / a[1] / "media"
    src = next((p for p in [Path(a[2]), media / a[2], media / f"{a[2]}.mp4", media / f"{a[2]}.jpg"] if p.is_file()), None)
    if not src:
        sys.exit(f"{a[2]} not found in {media}")
    w, h = _size(src)
    if a[0] == "photo":
        args = ["-ss", a[3]]
        m = _mask(_session(6), _frames(src, N, N, args)[0])
        out = media / f"{a[4]}.png"
        _merge(src, m[None], w, h, args, ["-frames:v", "1", "-pix_fmt", "rgba"], out)
    else:
        small = _frames(src, N, N, [])
        if len(small) > 130:
            sys.exit(f"{src.name} is {len(small) / 30:.1f} s: cut a clip of at most 4 seconds first")
        sess = _session(3)
        with ThreadPoolExecutor(3) as ex:   # every second frame; the ones between are the average (half the time, steadier edge)
            keys = list(ex.map(lambda i: _mask(sess, small[i]), range(0, len(small), 2)))
        masks = np.empty((len(small), N, N), np.uint8)
        for i in range(len(small)):
            b = keys[min(len(keys) - 1, (i + 1) // 2)]
            masks[i] = keys[i // 2] if i % 2 == 0 else ((keys[i // 2].astype(np.uint16) + b) // 2)
        out = media / f"{src.stem}-fg.webm"
        _merge(src, masks, w, h, [], ["-c:v", "libvpx", "-pix_fmt", "yuva420p", "-auto-alt-ref", "0", "-b:v", "14M", "-crf", "8", "-deadline", "good", "-cpu-used", "4"], out)
    print(out.relative_to(ROOT / "public").as_posix())


if __name__ == "__main__":
    main()
