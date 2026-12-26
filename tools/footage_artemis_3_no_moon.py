"""Footage for artemis-3-no-moon, all from NASA's public video library.

    python tools/footage_artemis_3_no_moon.py search "<words>"   list NASA videos (id | date | title)
    python tools/footage_artemis_3_no_moon.py files <text>...    direct links of the videos whose id contains <text>
    python tools/footage_artemis_3_no_moon.py subs <caption url> <word>...  caption lines around the words
    python tools/footage_artemis_3_no_moon.py peek <url>...      contact sheets, 4 at a time
    python tools/footage_artemis_3_no_moon.py clips              cut every clip in CLIPS that is missing
    python tools/footage_artemis_3_no_moon.py sheet              first / middle / last frame of every clip
"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote

import httpx

ROOT = Path(__file__).resolve().parent.parent
SLUG = "artemis-3-no-moon"
VID = ROOT / "public" / "videos" / SLUG
MEDIA = VID / "media"

_N = "https://images-assets.nasa.gov/video/"


def _nasa(name: str, size: str = "large") -> str:
    n = quote(name)
    return f"{_N}{n}/{n}~{size}.mp4"


INTRO = _nasa("jsc2026m000118-Introducing_Artemis_III_UHD")
NEXT = _nasa("Artemis III Our Next Step Back to the Moon")
RECAP = _nasa("Artemis III Announcement Recap Crew, Mission Details, and What’s Next")
STACK = _nasa("KSC-20261028-FMX01-0001-Artemis_III_Complete_Stack_Compilation_Timelapse-M21897")
TOUR = _nasa("KSC-20261117-MH--CSH02-0002-Artemis_III_High_Bay_3_Tour_VAB-M28501")
AROUND = _nasa("jsc2026m000089_Artemis II Moments Around the Moon_1080p_AVAIL")
ROLL = _nasa("KSC-20260320-MH-GEB01-0001-Artemis_II_Rollout_For_Launch-M19827")
EVENT = _nasa("jsc2026m000119_NASA's_Artemis_III_Announcement_260609")
WALK =_nasa("Apollo_11_moonwalk_montage_720p", "medium")
A9 = "https://archive.org/download/HSF-mov-apollo09_onbclip04/apollo09_onbclip04.mp4"
A9B = "https://archive.org/download/HSF-mov-apollo09_onbclip02/apollo09_onbclip02.mp4"

CLIPS: list = [
    (NEXT, 25.2, 28.2, "crew-orange"), (RECAP, 52.5, 57, "crew-wave"), (INTRO, 21, 25, "crew-hands"),
    (INTRO, 3, 6, "earth-orbit"), (INTRO, 57.5, 60, "earth-window"), (INTRO, 48, 50, "starship-pad"),
    (INTRO, 50, 52, "starship-space"), (INTRO, 64, 66, "orion-nasa"), (INTRO, 70, 72, "orion-earth"),
    (INTRO, 32, 34.5, "rocket-road"), (INTRO, 82, 86, "crew-moon-poster"),
    (STACK, 367, 372, "stack-lift"), (STACK, 394, 399, "stack-upright"), (STACK, 421, 425, "stack-done"),
    (TOUR, 150, 154, "crew-under-rocket"), (TOUR, 270, 275, "crew-portrait"), (TOUR, 341, 346, "crew-engine"),
    (AROUND, 60, 62, "moon-craters"), (AROUND, 62, 64, "moon-eclipse"), (AROUND, 35.5, 39, "earth-face"),
    (AROUND, 45, 47, "earth-small"), (AROUND, 11, 14, "launch-orange"),
    (ROLL, 312, 317, "roll-door"), (ROLL, 209, 214, "roll-tracks"),
    (WALK, 63, 68, "apollo11-face"), (WALK, 84, 90, "apollo11-flag"), (WALK, 40, 46, "apollo11-ladder"),
    (A9, 5, 11, "apollo9-lander"), (A9, 54, 59, "apollo9-spider"), (A9B, 20, 26, "apollo9-earth"),
    (RECAP, 1, 6, "isaacman-podium"),
    (_nasa("Moon_Base_Update-Lunar_Landers-Aug_2026"), 484.2, 488.2, "moon-big"),
    (RECAP, 72.3, 77.3, "orion-at-moon"), (AROUND, 62.9, 66.9, "a2-crew"),
    (EVENT, 1153, 1159, "blue-approach"), (EVENT, 1165, 1171, "blue-docked"),
    (EVENT, 1456, 1460, "starship-lunar"), (EVENT, 1172, 1176, "docking-side"), (EVENT, 1292, 1297, "starship-rise"),
]


def _items(words: str) -> list:
    r = httpx.get("https://images-api.nasa.gov/search", timeout=60,
                  params={"q": words, "media_type": "video", "page_size": 100})
    return r.json()["collection"]["items"]


def search(words: str) -> None:
    for it in _items(words):
        d = it["data"][0]
        print(d["nasa_id"], "|", d["date_created"][:10], "|", d.get("title", "")[:90])


def files(*parts: str) -> None:
    for p in parts:
        r = httpx.get("https://images-api.nasa.gov/asset/" + quote(p), timeout=60)
        if r.status_code != 200:
            print(p, "->", r.status_code)
            continue
        for i in r.json()["collection"]["items"]:
            h = i["href"].replace("http://", "https://")
            if re.search(r"~(large|medium|orig)\.mp4$|\.(srt|vtt)$", h):
                print(quote(h, safe=":/~%"))


def subs(url: str, *words: str) -> None:
    text = httpx.get(url, timeout=60, follow_redirects=True).content.decode("utf-8", "ignore")
    cues = []
    for block in re.split(r"\r?\n\r?\n", text):
        m = re.search(r"(\d+:\d+:\d+)[.,]\d+ -->", block)
        if m:
            cues.append((m[1], " ".join(x for x in block.splitlines() if "-->" not in x and not x.strip().isdigit())))
    print(len(cues), "cues, last", cues[-1][0] if cues else "")
    if not words:
        print(" ".join(f"[{t}] {x}" if k % 6 == 0 else x for k, (t, x) in enumerate(cues)))
        return
    last = -1
    for k, (_, x) in enumerate(cues):
        if any(w.lower() in x.lower() for w in words) and k > last:
            last = k + 5
            print(f"[{cues[max(0, k - 3)][0]}]", " ".join(c[1] for c in cues[max(0, k - 3):k + 6]))


def grep(url: str, start: str, end: str, *words: str) -> None:
    """Quick transcript (tiny model) of a stretch of video: prints the lines that contain one of the words."""
    import tempfile

    import soundfile
    from faster_whisper import WhisperModel
    with tempfile.TemporaryDirectory() as d:
        wav = Path(d) / "a.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", start, "-i", url, "-t", str(float(end) - float(start)),
                        "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
        segs, _ = WhisperModel("tiny.en", device="cpu", compute_type="int8", cpu_threads=1).transcribe(
            soundfile.read(str(wav), dtype="float32")[0], beam_size=1)
        for s in segs:
            if not words or any(w.lower() in s.text.lower() for w in words):
                print(f"{float(start) + s.start:8.1f} {s.text.strip()}")


def run(args: list, limit: int = 110) -> str:
    try:
        r = subprocess.run([str(a) for a in args], capture_output=True, text=True, timeout=limit)
        return (r.stdout + r.stderr).strip()[-300:]
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def peek(*urls: str) -> None:
    with ThreadPoolExecutor(4) as ex:
        for u, line in zip(urls, ex.map(lambda u: run([sys.executable, ROOT / "tools/media.py", "peek", SLUG, u], 500), urls)):
            print(u[-60:], line)


def local(name: str, step: str) -> None:
    """Contact sheet of a clip that is already downloaded, one frame every <step> seconds."""
    out = VID / "peek" / f"{name}.png"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / f"{name}.mp4", "-vf",
               f"fps=1/{step},scale=300:-2,tile=7x7", "-frames:v", "1", out]), out)


def clips() -> None:
    def cut(c: tuple) -> str:
        url, a, b, name = c
        if (MEDIA / f"{name}.mp4").exists():
            return f"{name}: have it"
        return f"{name}: " + run([sys.executable, ROOT / "tools/media.py", "clip", SLUG, url, a, b, name])
    with ThreadPoolExecutor(4) as ex:
        for line in ex.map(cut, CLIPS):
            print(line)
    sys.path.insert(0, str(ROOT / "tools"))
    import media  # media.json has no lock, so record the sources again one by one
    for url, _, _, name in CLIPS:
        if (MEDIA / f"{name}.mp4").exists():
            media._record(SLUG, {"title": name, "source": url, "author": "NASA", "license": "Public domain",
                                 "credit_needed": False, "file": f"videos/{SLUG}/media/{name}.mp4", "kind": "video"})


def moon() -> None:
    """The opening shot: NASA's Moon rocket with the full Moon behind it, brighter, twice as fast, Moon in the top half."""
    n = "Artemis II at the pad Full Snow Moon 02012026 vertical stablized"
    # the picture ends at 78% of the frame, so its last part fades into the night
    fade = ",".join(f"drawbox=x=0:y={1100 + 16 * i}:w=1080:h={16 if i < 24 else 820}:color=black@{min(1, (i + 1) / 24):.2f}:t=fill"
                    for i in range(25))
    look = "scale=1080:-2,eq=gamma=1.75:contrast=1.12:brightness=-0.05:saturation=1.25"
    flt = f"crop=iw*0.64:ih*0.50:iw*0.34:ih*0.50,{look},setpts=PTS/2,pad=1080:1920:0:0:black,{fade},fps=30"
    out = MEDIA / "rocket-moon.mp4"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-t", "14", "-i", _nasa(n), "-an", "-vf", flt, "-c:v", "libx264",
               "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]), out)
    # the cover: the same picture with the Moon lower, under the headline
    cover = MEDIA / "rocket-moon-cover.jpg"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", _nasa(n), "-frames:v", "1", "-vf",
               f"crop=iw*0.64:ih*0.64:iw*0.34:ih*0.36,{look}", "-q:v", "2", cover]), cover)


def watch(first: str, last: str, step: str) -> None:
    """Contact sheet of the finished video between two seconds, one frame every <step> seconds, 9 per row."""
    out = VID / "peek" / f"watch-{first}.png"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", first, "-to", last, "-i", ROOT / "output" / f"{SLUG}.mp4", "-vf",
               f"fps=1/{step},scale=210:-2,tile=9x4", "-frames:v", "1", out]), out)


def fox() -> None:
    """The Nicky Fox bite without the broadcast's own name banner at the bottom of the picture."""
    src, tmp = MEDIA / "bite-fox-full.mp4", MEDIA / "bite-fox.mp4"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", "crop=iw*0.75:ih*0.75:iw*0.12:0,scale=-2:1080",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "copy", "-movflags", "+faststart", tmp]))
    (MEDIA / "bite-fox.words.json").write_text((MEDIA / "bite-fox-full.words.json").read_text())


def sheet() -> None:
    from PIL import Image, ImageDraw, ImageFont
    tmp = VID / "peek"
    vids = sorted(MEDIA.glob("*.mp4"))

    def grab(v: Path) -> list:
        d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]) or 1)
        out = []
        for k, t in enumerate((0, d / 2, max(0, d - 0.15))):
            p = tmp / f"s-{v.stem}-{k}.jpg"
            run(["ffmpeg", "-y", "-loglevel", "error", "-ss", t, "-i", v, "-frames:v", "1", "-vf", "scale=-2:150", p])
            out.append(p)
        return out

    with ThreadPoolExecutor(4) as ex:
        rows = list(ex.map(grab, vids))
    cw, ch = 830, 175
    im = Image.new("RGB", (2 * cw, ch * ((len(vids) + 1) // 2)), "#222")
    d = ImageDraw.Draw(im)
    for i, (v, ps) in enumerate(zip(vids, rows)):
        x, y = (i % 2) * cw, (i // 2) * ch
        d.text((x + 4, y + 2), v.stem, fill="yellow", font=ImageFont.load_default(18))
        for k, p in enumerate(ps):
            if p.exists():
                im.paste(Image.open(p), (x + 4 + k * 272, y + 24))
                p.unlink()
    im.save(tmp / "clips.png")
    print(tmp / "clips.png")


if __name__ == "__main__":
    {"search": search, "files": files, "subs": subs, "peek": peek, "clips": clips, "sheet": sheet, "local": local, "moon": moon, "watch": watch,"fox": fox, "grep": grep}[sys.argv[1]](*sys.argv[2:])
