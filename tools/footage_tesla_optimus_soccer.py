"""Footage for tesla-optimus-soccer (all steps run several jobs at a time).

    python tools/footage_tesla_optimus_soccer.py look <key>:<a>:<b>:<step> ...   detailed contact sheets
    python tools/footage_tesla_optimus_soccer.py hear <key>:<a>:<b> ...          what is said, with times
    python tools/footage_tesla_optimus_soccer.py cut [name ...]                  the clips in CUTS
    python tools/footage_tesla_optimus_soccer.py bite [name ...]                 the sound bites in BITES
    python tools/footage_tesla_optimus_soccer.py strip                           every clip on one sheet
    python tools/footage_tesla_optimus_soccer.py watch                           contact sheets of the finished video
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLUG = "tesla-optimus-soccer"
VID = ROOT / "public" / "videos" / SLUG
PEEK, MEDIA = VID / "peek", VID / "media"
sys.path.insert(0, str(ROOT / "tools"))
import media  # noqa: E402

J = "https://cdn.jwplayer.com/videos/"
A = "https://archive.org/download/youtube-"
URLS = {
    "gen3": f"{J}fTlvsqNu-lFQf6EKW.mp4",      # Tesla, 31 December 2026
    "v25": f"{J}d9l19ChB-lFQf6EKW.mp4",       # Tesla, March 2026
    "iron": f"{J}HeB4Gp1c-lFQf6EKW.mp4",      # XPeng, November 2024
    "wsj": "https://archive.org/download/WSJ-9D7B3648-4BEF-4E02-B73B-05A0E5D1FE8E/9D7B3648-4BEF-4E02-B73B-05A0E5D1FE8E.mp4",
    "first": f"{A}PfwfgNpmnLQ/PfwfgNpmnLQ.mp4",
    "cost": f"{A}2raS-AzgNao/2raS-AzgNao.mp4",
    "euro": f"{A}uFawT-bOTxg/uFawT-bOTxg.mp4",
    "brought": f"{A}hKmXe5xhM34/hKmXe5xhM34.mp4",
    "aggr": f"{A}Qj-iz6MByZg/Qj-iz6MByZg.mp4",
    "time": f"{A}WqXbEl3fsV0/WqXbEl3fsV0.mp4",
    "simply": f"{A}SOWxS0QJL2Q/SOWxS0QJL2Q.mp4",
    "space": f"{A}DysFGiiv5lg/DysFGiiv5lg.mp4",
    "bear": f"{A}1u3NZMyIXls/1u3NZMyIXls.mp4",
    "crazy": f"{A}b2h7UFx_hhA/b2h7UFx_hhA.mp4",
    "why": f"{A}_G2elSiqsBM/_G2elSiqsBM.mp4",
    "versus": f"{A}4lp0cM3hmBs/4lp0cM3hmBs.mp4",
    "apoc": f"{A}Vkt3-PVoXco/Vkt3-PVoXco.mp4",
    "master": f"{A}jIuA0P8fmPo/jIuA0P8fmPo.mp4",
}
# name: (source, start, seconds, centre x, centre y, height as share of the picture)
CUTS = {
    "open": ("gen3", 32.05, 1.75, .57, .5, 1), "sprint": ("gen3", 61.95, 1.6, .66, .5, 1), "goal": ("gen3", 48.0, 2.4, .66, .5, 1),
    "dribble": ("gen3", 51.0, 2.4, .68, .5, 1), "charge": ("gen3", 8.3, 1.5, .48, .6, .8), "philip": ("gen3", 4.1, 1.5, .32, .5, 1),
    "crowd": ("gen3", 54.0, 3.4, .42, .55, .8), "sofa": ("gen3", 64.8, 3.5, .62, .55, .9), "gold": ("gen3", 12.2, 1.9, .5, .5, 1),
    "apple-miss": ("gen3", 86.8, 3.2, .435, .6, .8), "apple-get": ("gen3", 90.0, 3.2, .45, .62, .75), "hand": ("gen3", 144.55, 1.25, .38, .5, 1),
    "bench": ("gen3", 143.05, 1.2, .48, .5, 1), "lineup": ("gen3", 150.75, 1.0, .24, .5, 1, 2.6),
    "slow": ("gen3", 24.75, 2.5, .47, .5, 1, 3.4),   # slowed down: the moving background of the end card
    "dance1": ("crazy", 26.0, 2.8, .57, .5, 1), "dance2": ("crazy", 31.0, 4.0, .53, .5, 1), "profile": ("crazy", 23.1, 2.8, .48, .5, 1),
    "stage": ("space", 202.2, 1.6, .575, .5, 1), "filmed": ("simply", 231.2, 3.0, .5, .5, 1),
    "first22": ("wsj", 12.0, 3.6, .48, .5, 1), "walk22": ("wsj", 32.5, 1.6, .58, .5, 1),
    "masks": ("v25", 0.8, 2.6, .7, .5, 1), "bust": ("v25", 55.5, 3.0, .53, .5, 1), "build": ("v25", 84.0, 2.6, .6, .5, 1),
}
# name: (source, start, end, centre x, centre y, height)
BITES = {"bite-philip": ("gen3", 47.95, 51.0, .68, .5, 1), "bite-musk": ("wsj", 30.55, 35.55, .6, .5, 1)}


def run(cmd: list, timeout: int = 110) -> str:
    try:
        r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, timeout=timeout)
        return (r.stdout + r.stderr[-300:]).strip()
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def pool(fn, items, n: int = 4) -> None:
    with ThreadPoolExecutor(n) as ex:
        for line in ex.map(fn, items):
            print(line, flush=True)


def crop(cx: float, cy: float, h: float) -> str:
    return (f"crop=w='ih*{h}*9/16':h='ih*{h}':x='max(0,min(iw-ow,iw*{cx}-ow/2))':y='max(0,min(ih-oh,ih*{cy}-oh/2))',"
            "scale=1080:1920:flags=lanczos,setsar=1")


def look(*specs: str) -> None:
    PEEK.mkdir(parents=True, exist_ok=True)

    def one(s: str) -> str:
        k, a, b, st = s.split(":")
        out = PEEK / f"look-{k}-{a}.png"
        n = int((float(b) - float(a)) / float(st)) + 1
        size = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "csv=p=0", URLS[k]])
        msg = run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", URLS[k], "-t", float(b) - float(a), "-an", "-vf",
                   f"fps=1/{st},scale=300:-2,tile=6x{-(-n // 6)}", "-frames:v", "1", out])
        return f"{out} {size} {msg}"
    pool(one, specs)


def _wav(src, a: float, d: float, out: Path) -> Path:
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", src, "-t", d, "-vn", "-ac", "1", "-ar", "16000", out])
    return out


def hear(*specs: str) -> None:
    from faster_whisper import WhisperModel
    PEEK.mkdir(parents=True, exist_ok=True)
    model = WhisperModel("tiny.en", device="cpu", compute_type="int8", num_workers=2)   # fast: only to find a line; bite() uses small.en

    def one(s: str) -> str:
        k, a, b = s.split(":")
        wav = _wav(URLS[k], float(a), float(b) - float(a), PEEK / f"hear-{k}-{a}.wav")
        if not wav.exists():
            return f"== {s}: no sound"
        segs, _ = model.transcribe(media._pcm(wav), word_timestamps=True, vad_filter=True)
        return f"== {s}\n" + "\n".join(f"{float(a) + g.start:7.2f}-{float(a) + g.end:7.2f} {g.text.strip()}" for g in segs)
    pool(one, specs, 2)


def cut(*names: str) -> None:
    media.media_dir(SLUG)

    def one(n: str) -> str:
        key, a, d, cx, cy, h, *slow = CUTS[n]
        vf = crop(cx, cy, h) + (f",setpts={slow[0]}*PTS,framerate=30" if slow else "")
        return f"{n}: " + (run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-t", d, "-i", URLS[key], "-an", "-vf", vf, "-r", "30",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", MEDIA / f"{n}.mp4"]) or "ok")
    todo = list(names) or [n for n in CUTS if not (MEDIA / f"{n}.mp4").exists()]
    pool(one, todo)
    for n in todo:
        _rec(n, CUTS[n][0])


def _rec(n: str, key: str) -> None:
    media._record(SLUG, {"title": n, "source": URLS[key], "author": "", "license": "news clip (short excerpt)", "credit_needed": False,
                         "file": f"videos/{SLUG}/media/{n}.mp4", "kind": "video"})


def bite(*names: str) -> None:
    from faster_whisper import WhisperModel
    media.media_dir(SLUG)
    todo = list(names) or list(BITES)

    def one(n: str) -> str:
        key, a, b, cx, cy, h = BITES[n]
        return f"{n}: " + (run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", URLS[key], "-t", b - a, "-vf", crop(cx, cy, h), "-r", "30",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                                "-af", "loudnorm=I=-16:TP=-1.5", "-movflags", "+faststart", MEDIA / f"{n}.mp4"]) or "ok")
    pool(one, todo)
    model = WhisperModel("small.en", device="cpu", compute_type="int8")
    for n in todo:
        wav = _wav(MEDIA / f"{n}.mp4", 0, 60, PEEK / f"{n}.wav")
        segs, _ = model.transcribe(media._pcm(wav), word_timestamps=True)
        words = [{"text": w.word.strip(), "startMs": round(w.start * 1000), "endMs": round(w.end * 1000)} for g in segs for w in g.words]
        (MEDIA / f"{n}.words.json").write_text(json.dumps(words, indent=1), encoding="utf-8")
        _rec(n, BITES[n][0])
        print(n, "Said:", " ".join(f"{w['text']}[{w['startMs']}]" for w in words))


def cover() -> None:
    """A frame of the opening, lower in the picture (the trees continued upwards, blurred), so the headline never covers the heads."""
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", 0.7, "-i", MEDIA / "open.mp4", "-filter_complex",
               "[0:v]crop=1080:1260:0:360,eq=gamma=1.25,split[a][b];[a]crop=1080:60:0:0,scale=1080:660,boxblur=30:3[c];[c][b]vstack", "-frames:v", "1", "-q:v", "2",
               MEDIA / "cover.jpg"]) or "ok")
    media._record(SLUG, {"title": "cover", "source": "frame of a clip", "author": "", "license": "news clip (short excerpt)", "credit_needed": False,
                         "file": f"videos/{SLUG}/media/cover.jpg", "kind": "photo"})


def strip() -> None:
    files = sorted(f for f in MEDIA.iterdir() if f.suffix in (".mp4", ".jpg", ".png"))

    def grab(kv) -> str:
        k, v = kv
        vf = "scale=200:356:force_original_aspect_ratio=decrease,pad=200:356:(ow-iw)/2:(oh-ih)/2"
        d = 0.0
        if v.suffix == ".mp4":
            d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]) or 1)
            vf = f"fps=3/{d:.3f},{vf},tile=3x1"
        else:
            vf += ",pad=600:356"
        msg = run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-vf", f"{vf},pad=610:366:5:5:gray,format=rgb24", "-frames:v", "1", PEEK / f"t-{k:03d}.png"])
        return f"{k} {v.name} {d:.1f}s {msg}"
    pool(grab, enumerate(files))
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", PEEK / "t-%03d.png", "-vf", f"tile=4x{-(-len(files) // 4)},scale=1900:-2", "-frames:v", "1",
               PEEK / "strip.png"]), PEEK / "strip.png")


def watch() -> None:
    video = ROOT / "output" / f"{SLUG}.mp4"
    d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]))

    def sheet(k: int) -> str:
        f = PEEK / f"watch-{k}.png"
        return f"{f} from {k * 12}s " + run(["ffmpeg", "-y", "-loglevel", "error", "-ss", k * 12, "-i", video, "-t", 12, "-vf",
                                              "fps=2,scale=234:-2,tile=8x3", "-frames:v", "1", f])
    pool(sheet, range(int(d // 12) + 1))
    print(f"{d:.2f}s", run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-sseof", "-0.12", "-i", video, "-filter_complex",
                            "[0:v]trim=end_frame=1,scale=540:-2[a];[1:v]trim=end_frame=1,scale=540:-2[b];[a][b]hstack", "-frames:v", "1", PEEK / "loop.png"]))


if __name__ == "__main__":
    {"look": look, "hear": hear, "cut": cut, "bite": bite, "cover": cover, "strip": strip, "watch": watch}[sys.argv[1]](*sys.argv[2:])
