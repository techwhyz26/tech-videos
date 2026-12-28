"""Footage for megaspeed-nvidia-servers: runs tools/media.py jobs side by side.

    python tools/footage_megaspeed_nvidia_servers.py <step>                          a list of searches (see STEPS)
    python tools/footage_megaspeed_nvidia_servers.py sheet <source> <name> <a> <b> [n]   contact sheet, times on every frame
    python tools/footage_megaspeed_nvidia_servers.py clips                          cut every clip that is missing
"""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLUG = "megaspeed-nvidia-servers"
VID = ROOT / "public" / "videos" / SLUG
PEEK = VID / "peek"
SEN = "https://www-senate-gov-media-srs.akamaized.net/hls/live/2036799/banking/"
HUANG, LUTNICK = SEN + "banking120326/master.m3u8", SEN + "banking121726/master.m3u8"
NV = "https://iprsoftwaremedia.com/219/files/"
CORP = NV + "202605/271f1f90c048bea43e0a9bc2f775d6bf/nvidia-corporate-b-roll-2026.mp4"
GTC = NV + "202612/f3c20eaa2702c62f2e4668f20be50002/nvidia-gtc-dc-b-roll.mp4"
PANEL = NV + "202612/0bbef51704a006345ae616a5d441d7ca/nvidia-ceo-jensen-huang-gtc-dc-appearance.mp4"
SOURCES = {"huang": HUANG, "lutnick": LUTNICK, "corp": CORP, "gtc": GTC, "panel": PANEL}

DV = "https://d34w7g4gy10iej.cloudfront.net/video/"   # DVIDS, public domain (US Customs and Border Protection B-roll)
CBP, SAV, BOS, SEA = (DV + f"{d}/DOD_{n}/DOD_{n}.mp4" for d, n in
                      (("2011", 108077804), ("2112", 108714442), ("2106", 108418791), ("2106", 108422589)))
DELL = "https://archive.org/download/youtube-t2n-rwZSUV0/t2n-rwZSUV0.mp4"
PSA = "https://archive.org/download/TikTok-7528344120398499080/7528344120398499080.mp4"
SHA = "https://archive.org/download/youtube-jwr5pAuVDZY/jwr5pAuVDZY.mp4"
SOURCES |= {"cbp": CBP, "sav": SAV, "bos": BOS, "sea": SEA, "dell": DELL, "psa": PSA}

CLIPS = [
    (CBP, 0, 5, "boxes-wall"), (CBP, 11, 16, "boxes-officers"), (CBP, 50, 56, "boxes-open"), (CBP, 36, 41, "parcels"),
    (SAV, 97, 102, "door-inside"), (SAV, 104, 109, "lock-saw"), (SAV, 169, 174, "boxes-hall"), (SAV, 176, 182, "box-look"),
    (SAV, 69, 73, "restricted"), (BOS, 17, 23, "container-drop"), (BOS, 50, 55, "container-air"), (SEA, 140, 148, "container-open"),
    (SEA, 116, 121, "inside-wait"), (SEA, 126, 130, "box-lift"),
    (CORP, 8, 13, "hq-sign"), (CORP, 55, 60, "jensen-walk"), (CORP, 141, 146, "techs"), (CORP, 131, 136, "racks-gold"),
    (CORP, 121, 126, "hall-dark"), (CORP, 359, 364, "chip"), (CORP, 179, 184, "cables"),
    (DELL, 9, 14, "dell-rack"), (DELL, 19, 24, "dell-pull"), (DELL, 39, 43, "dell-lights"),
    (PSA, 0, 4, "psa"), (SHA, 27, 32, "shanghai-flag"), (SHA, 64, 69, "shanghai-night"), (SEA, 161, 173, "yard-long"),
    (HUANG, 2608.0, 2611.75, "bite-believe", "--audio"), (HUANG, 4158.0, 4161.5, "bite-boxes", "--audio"),
    (HUANG, 2590, 2596, "scott-asks"), (HUANG, 4226, 4232, "huang-listens"),
]


def media(*args: str) -> list[str]:
    return [sys.executable, "tools/media.py", args[0], SLUG, *args[1:]]


def scan(url: str, start: int, end: int) -> list[str]:
    return [sys.executable, __file__, "_scan", url, str(start), str(end)]


def archive(*queries: str) -> list:
    return [media("archive", q, "-n", "4") for q in queries]


def wiki(*queries: str, video: bool = True) -> list:
    return [media("wiki", q, *(["--video"] if video else []), "-n", "2") for q in queries]


STEPS = {
    "archive": archive("Singapore city", "Singapore port containers", "data center servers", "Dell PowerEdge server",
                       "warehouse boxes", "air cargo loading", "Changi airport cargo", "Shanghai skyline"),
    "wikiboxes": wiki("container ship port cranes", "cargo aircraft loading", "unboxing server", "warehouse forklift", "Singapore",
                      "Shanghai night"),
    "boxes1": wiki("cardboard boxes", "pallets warehouse", "parcel sorting", "container terminal", "cargo plane", "fulfillment center"),
    "boxes2": wiki("freight truck loading", "opening box", "logistics center", "conveyor belt packages", "Changi Airport", "Port of Singapore"),
    "boxes3": archive("warehouse forklift pallets b-roll", "cardboard boxes stock footage", "unboxing Nvidia server", "unboxing DGX H100",
                      "GPU server unboxing", "container port drone"),
    "photos": wiki("Supreme Court Singapore", "Singapore police car", "server crate", "shipping crate", "Nvidia HGX", "Nvidia H100",
                   video=False),
    "huang": [scan(HUANG, a, a + 1200) for a in range(2400, 7200, 1200)],
    "lutnick": [scan(LUTNICK, a, a + 1200) for a in range(2000, 6800, 1200)],
}


def _scan(url: str, start: float, end: float) -> None:
    """Quick transcript of part of a long stream, only to find the moment."""
    import soundfile
    from faster_whisper import WhisperModel
    PEEK.mkdir(parents=True, exist_ok=True)
    wav = PEEK / f"scan-{url.split('/')[-2]}-{int(start)}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(start), "-i", url, "-t", str(end - start), "-vn", "-ac", "1",
                    "-ar", "16000", str(wav)], check=True)
    segs, _ = WhisperModel("tiny.en", device="cpu", compute_type="int8", cpu_threads=1).transcribe(
        soundfile.read(str(wav), dtype="float32")[0], beam_size=1, vad_filter=True)
    wav.with_suffix(".txt").write_text("\n".join(f"{start + s.start:.1f} {s.text.strip()}" for s in segs))
    wav.unlink()


def sheet(src: str, name: str, a: float, b: float, n: int = 48) -> None:
    """Contact sheet by seeking (much faster than decoding a whole 4K file); every frame carries its time."""
    PEEK.mkdir(parents=True, exist_ok=True)
    step = (b - a) / n
    box = "scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:(oh-ih)/2,setsar=1"

    def grab(k: int) -> Path:
        f = PEEK / f"_{name}-{k:03d}.jpg"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a + step * k:.2f}", "-i", src, "-frames:v", "1",
                        "-vf", box, str(f)], timeout=60)
        if not f.exists():   # past the end: a black tile keeps the count right
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "color=black:s=320x180", "-frames:v", "1", str(f)])
        return f
    with ThreadPoolExecutor(4) as ex:
        files = list(ex.map(grab, range(n)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(PEEK / f"_{name}-%03d.jpg"), "-vf",
                    f"tile=6x{(n + 5) // 6}:padding=4", "-frames:v", "1", str(PEEK / f"{name}.png")], check=True)
    for f in files:
        f.unlink()
    print(PEEK / f"{name}.png", f"6 per row; frame k (from 0) is at {a} + k*{step:.2f} s")


def run(cmd: list[str]) -> str:
    t = time.time()
    try:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=200)
        text = (r.stdout + r.stderr[-600:]).strip()
    except subprocess.TimeoutExpired:
        text = "TIMED OUT"
    return f"## {' '.join(cmd[2:])[-150:]}  ({time.time() - t:.0f}s)\n{text}"


def clips() -> None:
    todo = [c for c in CLIPS if not (VID / "media" / f"{c[3]}.mp4").exists()]
    with ThreadPoolExecutor(3) as ex:
        for res in ex.map(run, [media("clip", u, str(a), str(b), name, *x) for u, a, b, name, *x in todo]):
            print(res, flush=True)
    sys.path.insert(0, str(ROOT / "tools"))   # media.json has no lock: list every clip again, one by one
    import media as m
    for u, _, _, name, *_x in CLIPS:
        if (VID / "media" / f"{name}.mp4").exists():
            m._record(SLUG, {"title": name, "source": u, "author": "", "license": "see source", "credit_needed": False,
                             "file": f"videos/{SLUG}/media/{name}.mp4", "kind": "video"})


def check() -> None:
    """First, middle and last frame of every clip as the phone shows it (centre 9:16), 4 clips per row, in CLIPS order."""
    def grab(i: int) -> None:
        f = VID / "media" / f"{CLIPS[i // 3][3]}.mp4"
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                 capture_output=True, text=True).stdout or 1)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{(0, d / 2, d - 0.2)[i % 3]:.2f}", "-i", str(f), "-frames:v", "1",
                        "-vf", "crop=min(iw\\,ih*9/16):ih,scale=160:284,setsar=1", str(PEEK / f"_c-{i:03d}.jpg")])
    n = len(CLIPS) * 3
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(grab, range(n)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(PEEK / "_c-%03d.jpg"), "-vf", f"tile=12x{(n + 11) // 12}:padding=3",
                    "-frames:v", "1", str(PEEK / "clips.png")], check=True)
    for f in PEEK.glob("_c-*.jpg"):
        f.unlink()
    for r in range(0, len(CLIPS), 4):
        print(f"row {r // 4}:", " | ".join(c[3] for c in CLIPS[r:r + 4]))


def film() -> None:
    """The finished video, one frame every 0.8 seconds, on sheets of 40 (10 per row); first and last frame side by side."""
    out = ROOT / "output"
    mp4 = out / f"{SLUG}.mp4"
    for f in PEEK.glob("film-*.png"):
        f.unlink()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-vf", "fps=1/0.8:round=up,scale=192:-2,tile=10x4:padding=3",
                    str(PEEK / "film-%d.png")], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-sseof", "-0.06", "-i", str(mp4), "-filter_complex",
                    "[0:v]trim=end_frame=1,scale=540:-2[a];[1:v]trim=end_frame=1,setpts=0,scale=540:-2[b];[a][b]hstack", "-frames:v", "1",
                    str(PEEK / "loop.png")], check=True)
    print(*sorted(PEEK.glob("film-*.png")), PEEK / "loop.png")


def crops() -> None:
    """The name plate side of the hearing shot (no face, for the clock) and the cover still with the face under the headline."""
    m = VID / "media"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(m / "huang-listens.mp4"), "-an", "-vf",
                    "crop=606:1080:100:0,scale=1080:1920:flags=lanczos,setsar=1", "-crf", "18", str(m / "hearing-table.mp4")], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(m / "huang-listens-still.jpg"), "-vf",
                    "crop=405:720:858:0,scale=1080:1920:flags=lanczos,setsar=1", "-q:v", "2", str(m / "cover-huang.jpg")], check=True)


def cuts() -> None:
    """Length of every clip and the seconds where its picture cuts to another shot."""
    import re

    def one(f: Path) -> str:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-an", "-vf", "scale=320:-2,select='gt(scene,0.22)',showinfo", "-f", "null",
                            "-"], capture_output=True, text=True).stderr
        d = re.search(r"Duration: 00:00:([\d.]+)", r)
        return f"{f.stem}: {d[1] if d else '?'} s, cuts at {re.findall(r'pts_time:([0-9.]+)', r)}"
    with ThreadPoolExecutor(4) as ex:
        print("\n".join(ex.map(one, sorted((VID / "media").glob("*.mp4")))))


if __name__ == "__main__":
    step, rest = sys.argv[1], sys.argv[2:]
    if step in ("check", "cuts", "film", "crops"):
        {"check": check, "cuts": cuts, "film": film, "crops": crops}[step]()
    elif step == "_scan":
        _scan(rest[0], float(rest[1]), float(rest[2]))
    elif step == "sheet":
        sheet(SOURCES.get(rest[0], rest[0]), rest[1], float(rest[2]), float(rest[3]), int(rest[4]) if len(rest) > 4 else 48)
    elif step == "clips":
        clips()
    else:
        with ThreadPoolExecutor(min(6, (os.cpu_count() or 2))) as ex:
            for res in ex.map(run, STEPS[step]):
                print(res, flush=True)
