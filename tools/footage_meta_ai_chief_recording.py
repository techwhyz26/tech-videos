"""Footage for meta-ai-chief-recording: cuts the short clips out of the longer downloads, in parallel.

    python tools/footage_meta_ai_chief_recording.py cut      make the clips in CUTS that are missing
    python tools/footage_meta_ai_chief_recording.py strip    three frames of every clip on one sheet
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLUG = "meta-ai-chief-recording"
VID = ROOT / "public" / "videos" / SLUG
MEDIA = VID / "media"
META = "https://engineering.fb.com/wp-content/uploads/2026/10/AIM-1210-Superclusters_Video_v1.mp4"
CSPAN = "https://archive.org/details/CSPAN2_20230719_061100_Hearing_on_the_Use_of_AI_in_the_Military_and_Combat"
REVOX = "https://commons.wikimedia.org/wiki/File:Revox_Tape_Recorder_(video).webm"

V = "crop=w='ih*9/16':h=ih:x='(iw-ow)*{x}':y=0,scale=1080:1920:flags=lanczos,setsar=1"
# The hearing: only the part of the picture above the channel's banner, as a 1080x954 panel (the source is squeezed).
PANEL = "crop=w=iw*0.425:h=ih*0.495:x=iw*0.285:y=ih*0.135,scale=1080:954:flags=lanczos,setsar=1"
# name: (local source, start, seconds, filter, source page, author)
CUTS = {
    "dc-tent": ("meta-dc", 0.95, 1.5, V.format(x=.5), META, "Meta"), "dc-hall": ("meta-dc", 2.8, 2.2, V.format(x=.5) + ",setpts=1.8*PTS", META, "Meta"),
    "dc-door": ("meta-dc", 4.15, 1.6, V.format(x=.5), META, "Meta"), "dc-racks": ("meta-dc", 6.5, 2.3, V.format(x=.5), META, "Meta"),
    "dc-walk": ("meta-dc", 11.0, 4.8, V.format(x=.55) + ",setpts=1.8*PTS", META, "Meta"),
    "dc-yellow": ("meta-dc", 17.3, 1.7, V.format(x=.5), META, "Meta"),
    "dc-blue": ("meta-dc", 19.9, 4.0, V.format(x=.5) + ",setpts=2.2*PTS", META, "Meta"),
    "reels": ("revox-tape-recorder-video-webm", 8, 12, V.format(x=.59) + ",eq=gamma=1.4", REVOX, "Revox Tape Recorder"),
    "reels-a": ("revox-tape-recorder-video-webm", 1, 7, V.format(x=.59) + ",eq=gamma=1.4", REVOX, "Revox Tape Recorder"),
    "room": ("room-raw", 9.9, 4.0, "crop=w=iw*0.31:h=ih*0.73:x=0:y=ih*0.135,scale=1080:1920:flags=lanczos,setsar=1", CSPAN, "US House hearing, C-SPAN2"),
    "wang-hearing": ("bite-bomb", 0, 6.2, PANEL, CSPAN, "US House hearing, C-SPAN2"),
}


def run(args: list, limit: int = 100) -> str:
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True, timeout=limit)
    return (r.stdout + r.stderr).strip()


def cut(*names: str) -> None:
    def one(n: str) -> str:
        src, a, d, vf, _, _ = CUTS[n]
        return f"{n}: " + (run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", MEDIA / f"{src}.mp4", "-t", d, "-an", "-vf", vf, "-r", "30",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                                MEDIA / f"{n}.mp4"]) or "ok")
    with ThreadPoolExecutor(3) as ex:
        for line in ex.map(one, names or [n for n in CUTS if not (MEDIA / f"{n}.mp4").exists()]):
            print(line, flush=True)
    # A closer crop of Wang's portrait, for the second shot of the opening.
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / "alexandr-wang-chief-a-i-officer-meta-jpg.jpg", "-vf", "crop=iw*0.5625:iw:iw*0.206:ih*0.03",
               "-q:v", "2", MEDIA / "wang-close.jpg"]))
    # The opening and the cover: the same photos lower in the frame, the plain background continued upwards, so words never cover the eyes.
    for src, name, high, extra in (("alexandr-wang-chief-a-i-officer-meta-jpg", "wang-open", 1620, ",eq=gamma=1.35"),
                                   ("guillaume-pousaz-alexandr-wang-the-grove", "cover", 1350, "")):
        gap = 1920 - high
        print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / f"{src}.jpg", "-filter_complex",
                   f"scale=1080:{high},setsar=1,split[a][b];[a]crop=880:24:0:0,scale=1080:{gap},boxblur=12:2[c];[c][b]vstack{extra}",
                   "-frames:v", "1", "-q:v", "2", MEDIA / f"{name}.jpg"]))
    sys.path.insert(0, str(ROOT / "tools"))
    import json
    import media
    for n, c in CUTS.items():
        tape = c[4] == REVOX
        media._record(SLUG, {"title": n, "source": c[4], "author": c[5], "license": "CC BY 2.0" if tape else "see source", "credit_needed": tape,
                             "file": f"videos/{SLUG}/media/{n}.mp4", "kind": "video"})
    items = json.loads((VID / "media.json").read_text(encoding="utf-8"))
    portrait = next(i for i in items if i["file"].endswith("alexandr-wang-chief-a-i-officer-meta-jpg.jpg"))
    grove = next(i for i in items if i["file"].endswith("guillaume-pousaz-alexandr-wang-the-grove.jpg"))
    for name, item in (("wang-close", portrait), ("wang-open", portrait), ("cover", grove)):
        media._record(SLUG, {**item, "file": f"videos/{SLUG}/media/{name}.jpg"})


def strip() -> None:
    vids = sorted(MEDIA.glob("*.mp4"))
    tmp = VID / "peek"

    def grab(kv) -> None:
        k, v = kv
        d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]) or 1)
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-vf", f"fps=3/{d:.3f},scale=200:300:force_original_aspect_ratio=decrease,"
             "pad=200:300:(ow-iw)/2:(oh-ih)/2,tile=3x1:padding=2,pad=620:312:4:4:gray", "-frames:v", "1", tmp / f"t-{k:03d}.png"])
        print(k, v.stem, f"{d:.1f}s", run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", v]))
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(grab, enumerate(vids)))
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp / "t-%03d.png", "-vf", "tile=4x6", "-frames:v", "1", tmp / "strip.png"]), tmp / "strip.png")


def watch() -> None:
    """Contact sheets of the finished video: a frame every 0.8 s (32 per sheet), and the first next to the last frame."""
    video = ROOT / "output" / f"{SLUG}.mp4"
    out = ROOT / "output" / "frames"
    out.mkdir(parents=True, exist_ok=True)
    d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]))

    def sheet(k: int) -> str:
        f = out / f"watch-{k}.png"
        return f"{f} from {k * 25.6:.1f}s " + run(["ffmpeg", "-y", "-loglevel", "error", "-ss", k * 25.6, "-i", video, "-t", 25.6, "-vf",
                                                   "fps=1.25,scale=234:-2,tile=8x4", "-frames:v", "1", f])
    with ThreadPoolExecutor(3) as ex:
        for line in ex.map(sheet, range(int(d // 25.6) + 1)):
            print(line)
    print(f"{d:.2f}s", run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-sseof", "-0.12", "-i", video, "-filter_complex",
                            "[0:v]trim=end_frame=1,scale=540:-2[a];[1:v]trim=end_frame=1,scale=540:-2[b];[a][b]hstack", "-frames:v", "1", out / "loop.png"]))


if __name__ == "__main__":
    {"cut": cut, "strip": strip, "watch": watch}[sys.argv[1]](*sys.argv[2:])
