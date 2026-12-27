"""Footage helper for chatbots-medical-advice-cave (streams the sources by URL, like media.py).

    hear <file> <start> <end>                 transcribe in parallel chunks
    fine <file> <start> <seconds> <step>      timed contact sheet of a stretch
    clips                                     cut every clip in CLIPS that is missing
    sheet                                     first / middle / last frame of every clip
    find "<words>" [n]                        archive.org movies (parallel lookups), newest first
    watch <from> <to> <step>                  sheet of the finished video
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
SLUG = "chatbots-medical-advice-cave"
VID = ROOT / "public" / "videos" / SLUG
MEDIA, PEEK = VID / "media", VID / "peek"
A = "https://archive.org/download/"
SIM = ("clpnqc-Saint-Raymond_-_simulation_annuelle_des_paramedics-h85EtDKL_yU/"
       "Saint-Raymond_-_simulation_annuelle_des_paramedics-h85EtDKL_yU.mp4")
BELL, GPT5, DOCS, APP, STAGE = "pZ4CIDamCHw", "0Uu_VJeVVfo", "UxY8zJKRrHU", "30RRJsIHmbQ", "SXCfs7mitPo"
CLIPS: list = [
    (BELL, 0.2, 5.0, "door"), (BELL, 10.5, 14.5, "door-lean"), (BELL, 14.2, 18.5, "door-fall"), (BELL, 34, 38, "door-help"),
    (BELL, 63.5, 67.5, "door-close"), (BELL, 112.5, 116.5, "survivor"), (BELL, 125, 129, "door-hug"),
    (SIM, 299, 303, "sim-belt"), (SIM, 304.5, 308.5, "sim-push"), (SIM, 317, 321, "sim-load"), (SIM, 284, 288, "sim-lift"),
    (GPT5, 2074.3, 2078, "altman-walk"), (GPT5, 2085, 2089, "altman-talk"), (GPT5, 2212, 2217, "altman-listen"),
    (GPT5, 2114, 2118, "launch-room"), (GPT5, 2160, 2164, "patient-talk"),
    (DOCS, 0.5, 4, "docs-group"), (DOCS, 4, 7, "docs-crossed"), (DOCS, 60.5, 64, "docs-table"), (DOCS, 90, 93, "docs-smile"),
    (DOCS, 93.8, 97, "docs-stare"), (DOCS, 112, 115.5, "docs-pair"),
    (APP, 7, 11.5, "app-type"), (APP, 31, 36, "app-type2"), (APP, 18.5, 23, "app-answer"),
    (GPT5, 2091.2, 2093.75, "bite-altman", "--audio"), (DOCS, 58.55, 64.0, "bite-hicks", "--audio"),
]


def url(name: str) -> str:
    """An archive.org YouTube mirror id, an "item/file" path on archive.org, or a full link."""
    if name.startswith("http"):
        return name
    return A + (name if "/" in name else f"youtube-{name}/{name}.mp4")


def run(args: list, limit: int = 110) -> str:
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True, timeout=limit)
    return (r.stdout + r.stderr).strip()[-400:]


def hear(name: str, start: str, end: str) -> None:
    import soundfile
    from faster_whisper import WhisperModel
    a, b, size = float(start), float(end), 75
    model = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=1, num_workers=4)

    def part(t: float) -> str:
        PEEK.mkdir(parents=True, exist_ok=True)
        wav = PEEK / f"h-{Path(name).stem}-{t:.0f}.wav"
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", t, "-i", url(name), "-t", min(size, b - t), "-vn", "-ac", 1, "-ar", 16000, wav])
        segs, _ = model.transcribe(soundfile.read(str(wav), dtype="float32")[0], word_timestamps=True, beam_size=1, vad_filter=True)
        out = "\n".join(f"{t + s.start:7.2f}-{t + s.end:7.2f} {s.text.strip()}" for s in segs)
        wav.unlink(missing_ok=True)
        return out
    starts = [a + i * size for i in range(int((b - a - 0.01) // size) + 1)]
    with ThreadPoolExecutor(4) as ex:
        for o in ex.map(part, starts):
            print(o, flush=True)


def fine(name: str, start: str, secs: str, step: str) -> None:
    PEEK.mkdir(parents=True, exist_ok=True)
    out = PEEK / f"fine-{Path(name).stem}-{start}.png"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", start, "-i", url(name), "-t", secs, "-an", "-vf",
               f"fps=1/{step},scale=270:-2,tile=8x6", "-frames:v", "1", out]), out)


def clips() -> None:
    def cut(c: tuple) -> str:
        src, a, b, name, *audio = c
        if (MEDIA / f"{name}.mp4").exists():
            return f"{name}: have it"
        return f"{name}: " + run([sys.executable, ROOT / "tools/media.py", "clip", SLUG, url(src), a, b, name, *audio])
    print("use media.py clip")
    with ThreadPoolExecutor(3) as ex:
        for line in ex.map(cut, CLIPS):
            print(line, flush=True)


def find(query: str, n: str = "15") -> None:
    r = httpx.get("https://archive.org/advancedsearch.php", timeout=40, params={
        "q": f"({query}) AND mediatype:movies", "fl[]": ["identifier", "title", "date", "publicdate"], "rows": n,
        "sort[]": "publicdate desc", "output": "json"})

    def look(d: dict) -> str:
        try:
            m = httpx.get(f"https://archive.org/metadata/{d['identifier']}", timeout=25).json()
            f = [x for x in m.get("files", []) if x["name"].lower().endswith((".mp4", ".webm"))]
            if m.get("is_dark") or not f:
                return ""
            s = "; ".join(f"{x['name'][:70]} {int(x.get('size', 0)) >> 20}MB {float(x.get('length', 0) or 0):.0f}s" for x in f[:2])
            return f"{d['identifier']} | {d.get('date', '')[:10]} | {str(d.get('title'))[:80]} | {s}"
        except Exception as e:
            return f"{d['identifier']} error {e}"
    with ThreadPoolExecutor(8) as ex:
        for line in ex.map(look, r.json()["response"]["docs"]):
            if line:
                print(line)


def sheet() -> None:
    vids = sorted(MEDIA.glob("*.mp4"))

    def grab(iv: tuple) -> float:
        i, v = iv
        d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]) or 1)
        for k, t in enumerate((0, d / 2, max(0, d - 0.15))):
            run(["ffmpeg", "-y", "-loglevel", "error", "-ss", t, "-i", v, "-frames:v", "1", "-vf",
                 "scale=300:170:force_original_aspect_ratio=decrease,pad=310:180:(ow-iw)/2:(oh-ih)/2:red",
                 PEEK / f"s-{i * 3 + k:03d}.png"])
        return d
    with ThreadPoolExecutor(4) as ex:
        lengths = list(ex.map(grab, enumerate(vids)))
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", PEEK / "s-%03d.png", "-vf", f"tile=6x{(len(vids) + 1) // 2}",
               "-frames:v", "1", PEEK / "clips.png"]), PEEK / "clips.png")
    for p in PEEK.glob("s-*.png"):
        p.unlink()
    for i in range(0, len(vids), 2):
        print(i // 2 + 1, " | ".join(f"{v.stem} {d:.1f}s" for v, d in zip(vids[i:i + 2], lengths[i:i + 2])))


def dim() -> None:
    """The app screens are pure white: a darker copy (app-*-dim) keeps the white captions readable."""
    for name in ("app-type", "app-type2", "app-answer"):
        out = MEDIA / f"{name}-dim.mp4"
        print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / f"{name}.mp4", "-an", "-vf", "lutyuv=y=val*0.66", "-c:v", "libx264",
                   "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]), out)


def cover() -> None:
    """The cover photo with room above Altman's head for the headline."""
    flt = ("[0:v]split[a][b];[a]crop=900:1080:330:0,scale=1080:-2,eq=gamma=1.15[fg];"
           "[b]crop=600:200:400:0,scale=270:480,gblur=sigma=25,scale=1080:1920[bg];[bg][fg]overlay=0:624")
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2.8", "-i", MEDIA / "altman-listen.mp4", "-filter_complex", flt,
               "-frames:v", "1", "-q:v", "2", MEDIA / "cover.jpg"]), MEDIA / "cover.jpg")


def watch(first: str, last: str, step: str) -> None:
    out = PEEK / f"watch-{first}.png"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", first, "-to", last, "-i", ROOT / "output" / f"{SLUG}.mp4", "-vf",
               f"fps=1/{step},scale=210:-2,tile=9x4", "-frames:v", "1", out]), out)


if __name__ == "__main__":
    {"hear": hear, "fine": fine, "clips": clips, "find": find, "sheet": sheet, "cover": cover, "dim": dim, "watch": watch}[sys.argv[1]](*sys.argv[2:])
