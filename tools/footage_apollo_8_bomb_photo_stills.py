"""Check sheet and photo moves for apollo-8-bomb-photo (ffmpeg only).

    python tools/footage_apollo_8_bomb_photo_stills.py sheet    first / middle / last frame of every clip
    python tools/footage_apollo_8_bomb_photo_stills.py photo    push-in on the real photo, and the three frames stacked
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VID = ROOT / "public" / "videos" / "apollo-8-bomb-photo"
MEDIA = VID / "media"


def run(args: list, limit: int = 90) -> str:
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True, timeout=limit)
    return (r.stdout + r.stderr).strip()[-600:]


def sheet() -> None:
    tmp = VID / "peek"
    vids = sorted(MEDIA.glob("*.mp4"))

    def grab(iv: tuple) -> None:
        i, v = iv
        d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]) or 1)
        for k, t in enumerate((0, d / 2, max(0, d - 0.15))):
            run(["ffmpeg", "-y", "-loglevel", "error", "-ss", t, "-i", v, "-frames:v", "1", "-vf",
                 "scale=212:120:force_original_aspect_ratio=decrease,pad=212:130:(ow-iw)/2:0:gray", tmp / f"s-{i * 3 + k:03d}.png"])

    with ThreadPoolExecutor(4) as ex:
        list(ex.map(grab, enumerate(vids)))
    rows = (len(vids) + 2) // 3
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp / "s-%03d.png", "-vf", f"tile=9x{rows}", "-frames:v", "1", tmp / "clips.png"]))
    for p in tmp.glob("s-*.png"):
        p.unlink()
    for i, v in enumerate(vids):
        print(f"row {i // 3 + 1} no {i % 3 + 1}: {v.stem}")
    print(tmp / "clips.png")


def photo() -> None:
    w, h = (int(x) for x in run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0",
                                 MEDIA / "earth-2650.jpg"]).split(",")[:2])
    dx, dy = w * 594 / 1182 + 700, h * 184 / 2000 + 700

    def movie(name: str, w0: float, w1: float, secs: int, ring: bool) -> str:
        n, c = secs * 30, w0 * 16 / 9
        z = f"pow({w0 / w1},on/{n})"
        f = (f"[0:v]pad=iw+1400:ih+1400:700:700:black,crop={int(w0)}:{int(c)}:{int(dx - w0 / 2)}:{int(dy - c * 0.27)},"
             f"scale=3240:5760:flags=bicubic,zoompan=z='{z}':x='iw*0.5*(1-1/zoom)':y='ih*0.27*(1-1/zoom)':d={n}:s=1080x1920:fps=30[v]")
        if ring:
            f += (f";color=c=0xff463c:s=260x260:r=30:d={secs},format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
                  "a='255*clip(5.5-abs(hypot(X-130,Y-130)-112-8*sin(T*6)),0,1)'[r];[v][r]overlay=410:388:shortest=1[v2]")
        return run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / "earth-2650.jpg", "-filter_complex", f, "-map",
                    "[v2]" if ring else "[v]", "-t", secs, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt",
                    "yuv420p", "-movflags", "+faststart", MEDIA / f"{name}.mp4"])

    def stack(k: int) -> str:
        f = ";".join(f"[{j}:v]crop=800:444,scale=1080:600[p{j}]" for j in range(k))
        f += ";color=black:s=1080x1920[b0]" + "".join(f";[b{j}][p{j}]overlay=0:{40 + j * 620}[b{j + 1}]" for j in range(k))
        ins = [x for j in range(k) for x in ("-i", MEDIA / f"flash-265{j}.jpg")]
        return run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", f, "-map", f"[b{k}]", "-frames:v", "1",
                    "-q:v", "2", MEDIA / f"frames-{k}.jpg"])

    with ThreadPoolExecutor(3) as ex:
        jobs = [ex.submit(movie, "flash-push", 640, 430, 6, True), ex.submit(movie, "earth-push", 1230, 700, 5, False)]
        jobs += [ex.submit(stack, k) for k in (1, 2, 3)]
        print([j.result() for j in jobs])
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / "flash-push.mp4", "-i", MEDIA / "earth-push.mp4", "-i",
               MEDIA / "frames-3.jpg", "-filter_complex",
               "[0:v]select='eq(n,0)+eq(n,179)',scale=360:-1,tile=2x1[a];[1:v]select='eq(n,0)+eq(n,149)',scale=360:-1,tile=2x1[b];"
               "[2:v]scale=360:-1[c];[a][b][c]hstack=3", "-frames:v", "1", VID / "peek" / "photo.png"]))


def crops() -> None:
    """The archive photo of a Chinese test and the Lop Nur map, without the source video's captions."""
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / "lop-nur-1967-still.jpg", "-vf", "crop=658:704:0:0,scale=1080:-2:flags=lanczos",
               "-q:v", "2", MEDIA / "chinese-test.jpg"]))
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "3", "-i", MEDIA / "lop-nur-map.mp4", "-vf", "crop=400:710:380:0,scale=1080:1920:flags=lanczos",
               "-an", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", MEDIA / "lop-nur-zoom.mp4"]))


def cover() -> None:
    """The real photo with the flash in the lower half, clear of the cover's headline."""
    w, h = (int(x) for x in run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0",
                                 MEDIA / "earth-2650.jpg"]).split(",")[:2])
    dx, dy, cw = w * 594 / 1182 + 700, h * 184 / 2000 + 700, 340
    ch = cw * 16 / 9
    f = (f"[0:v]pad=iw+1400:ih+1400:700:700:black,crop={cw}:{int(ch)}:{int(dx - cw / 2)}:{int(dy - ch * 0.6)},"
         "scale=1080:1920:flags=lanczos,format=rgb24[v];color=c=0xff463c:s=360x360,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
         "a='255*clip(8-abs(hypot(X-180,Y-180)-155),0,1)'[r];[v][r]overlay=360:972")
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / "earth-2650.jpg", "-filter_complex", f, "-frames:v", "1", "-q:v", "2",
               MEDIA / "cover.jpg"]))


def final() -> None:
    """Dense sheet of the rendered video: one frame every 0.55 s, starting at the very first frame."""
    for i, t in enumerate((0, 18.7)):
        print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", t, "-t", "18.7", "-i", ROOT / "output" / "apollo-8-bomb-photo.mp4", "-vf",
                   "fps=1/0.55:round=up:start_time=0,scale=190:-2,tile=10x4", "-frames:v", "1", VID / "peek" / f"final-{i}.png"]))


{"sheet": sheet, "photo": photo, "crops": crops, "cover": cover, "final": final}[sys.argv[1]]()
