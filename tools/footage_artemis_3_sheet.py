"""Check sheet for artemis-3-no-moon: first / middle / last frame of every clip, two clips per row, in the order printed.

    python tools/footage_artemis_3_sheet.py
"""
from concurrent.futures import ThreadPoolExecutor

from footage_artemis_3_no_moon import MEDIA, VID, run

tmp = VID / "peek"
vids = sorted(v for v in MEDIA.glob("*.mp4") if not v.stem.startswith("probe"))


def grab(iv: tuple) -> None:
    i, v = iv
    d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]) or 1)
    for k, t in enumerate((0, d / 2, max(0, d - 0.15))):
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", t, "-i", v, "-frames:v", "1", "-vf",
             "scale=300:170:force_original_aspect_ratio=decrease,pad=310:180:(ow-iw)/2:(oh-ih)/2:red",
             tmp / f"s-{i * 3 + k:03d}.png"])


with ThreadPoolExecutor(4) as ex:
    list(ex.map(grab, enumerate(vids)))
rows = (len(vids) + 1) // 2
print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp / "s-%03d.png", "-vf", f"tile=6x{rows}", "-frames:v", "1",
           tmp / "clips.png"]), tmp / "clips.png")
for p in tmp.glob("s-*.png"):
    p.unlink()
for i in range(0, len(vids), 2):
    print(i // 2 + 1, " | ".join(v.stem for v in vids[i:i + 2]))
