"""Footage for times-square-ball: contact sheets, transcripts and searches, several at a time.

    python tools/footage_times_square_ball.py many <key>...            contact sheets (4 at a time)
    python tools/footage_times_square_ball.py look <key>:<a>:<b>:<step> ...   detailed contact sheets
    python tools/footage_times_square_ball.py hear <key>...            transcripts (quick model, 2 at a time)
    python tools/footage_times_square_ball.py commons <v|p> "<search>" ...    Wikimedia Commons results
    python tools/footage_times_square_ball.py archive "<search>" ...   Archive.org results with direct links
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
SLUG = "times-square-ball"
VID = ROOT / "public" / "videos" / SLUG
PEEK = VID / "peek"
sys.path.insert(0, str(ROOT / "tools"))
import media  # noqa: E402

A = "https://archive.org/download/"
O = "https://assets.platform.onetimessquare.com/ots/public/"   # official press B-roll, onetimessquare.com/new-years-eve-ball/press/b-roll
C = "https://upload.wikimedia.org/wikipedia/commons/"
URLS = {
    "test27": O + "TS2027_NYE%20Ball%20Test_B-Roll.mov",
    "crystal27": O + "TS2027_Waterford%20Crystals_B-Roll.mov",
    "num27": O + "TS2027_Numeral%20Installation_B-Roll(1).mov",
    "midnight26": O + "TS2026%20Midnight%20Moment_FINAL.mov",
    "nist": A + "AtomicTimekeepingBonusVideoDecember2008/MegaClocks_512kb.mp4",
    "f2": C + "8/84/The_NIST-F2_Atomic_Clock%2C_How_does_it_work%3F.webm",
    "dsac": "https://images-assets.nasa.gov/video/JPL-20190610-TECHf-0001-Time%20Flies%20Deep%20Space%20Atomic%20Clock/JPL-20190610-TECHf-0001-Time%20Flies%20Deep%20Space%20Atomic%20Clock~orig.mp4",
    "greenwich": C + "f/fa/Time_ball_drop_only.webm",
    "greenwich10x": C + "4/4f/Time_ball_drop_10x_speed.webm",
    "horn36": A + "31014SportsParadeSeaGoingThrills/31014%20Sports%20parade%20Sea%20Going%20Thrills.mp4",
    "test26": A + "ts-2026-ball-test/TS2026_Ball%20Test.mp4",
    "crystal26": A + "ts-2026-waterford-crystal/TS2026_Waterford%20Crystal.mp4",
    "num23": A + "ts-2023-numeral-installation/TS2023%20Numeral%20Installation.mp4",
    "bowtie": A + "ts-2024-bowtie-pattern/TS2024%20Bowtie%20Pattern.mp4",
    "reuters": A + "twitter-1212380455686696961/Reuters_-_The_traditional_drop_of_a_Waterford_crystal_ball_at_Times_Square_in_New_York_capped_a_six-hour_New_Year_s_Eve_show_2020NewYear-1212380455686696961.mp4",
    "test21": A + "ts-2021-ball-test/TS2021_Ball_Test.mp4",
    "test23": A + "ts-2023-nye-ball-test/TS2023%20NYE%20Ball%20Test.mp4",
    "crystal22": A + "ts-2022-waterford-crystal-installation/TS2022_Waterford%20Crystal%20Installation.mp4",
    "drops": A + "times-square-ball-drop-1955-2025/Times%20Square%20Ball%20Drop%201955%20-%202025.mp4",
}


def run(cmd: list, timeout: int = 100) -> str:
    try:
        r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, timeout=timeout)
        return (r.stdout + r.stderr[-300:]).strip()
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def url(key: str) -> str:
    local = PEEK / "src" / f"{key}.vid"
    return str(local) if local.exists() else URLS.get(key, key)


def get(*keys: str) -> None:
    """Keep a local copy of a source we cut from several times (peek/ is not committed)."""
    (PEEK / "src").mkdir(parents=True, exist_ok=True)

    def one(k: str) -> str:
        dest = PEEK / "src" / f"{k}.vid"
        if dest.exists():
            return f"{k}: already here"
        part = dest.with_suffix(".part")
        ok = media._download(URLS[k], part, limit_mb=700)
        if ok:
            part.rename(dest)
        return f"{k}: {'ok ' + str(dest.stat().st_size // 1048576) + ' MB' if ok else 'failed'}"
    with ThreadPoolExecutor(3) as ex:
        for line in ex.map(one, keys):
            print(line, flush=True)


def many(*keys: str) -> None:
    PEEK.mkdir(parents=True, exist_ok=True)

    def one(k: str) -> str:
        info = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", url(k)])
        try:
            j = json.loads(info)
        except ValueError:
            return f"{k}: {info}"
        dur = float(j["format"]["duration"])
        step = max(1, round(dur / 48))
        name = "".join(c for c in k if c.isalnum())[-40:]
        out = PEEK / f"{name}.png"
        n = min(48, int(dur // step) + 1)
        for i in range(n):  # seek to each frame: much faster than reading a long video from start to end
            run(["ffmpeg", "-y", "-loglevel", "error", "-ss", i * step, "-i", url(k), "-an", "-vf", "scale=240:-2", "-frames:v", "1",
                 PEEK / f"f-{name}-{i:02d}.png"], 20)
        msg = run(["ffmpeg", "-y", "-loglevel", "error", "-i", PEEK / f"f-{name}-%02d.png", "-vf", "tile=8x6", "-frames:v", "1", out])
        for i in range(n):
            (PEEK / f"f-{name}-{i:02d}.png").unlink(missing_ok=True)
        s = j["streams"][0]
        return f"{k}: {s['width']}x{s['height']} {dur:.0f}s step {step} {out} {msg}"
    with ThreadPoolExecutor(4) as ex:
        for line in ex.map(one, keys):
            print(line, flush=True)


def look(*specs: str) -> None:
    def one(s: str) -> str:
        k, a, b, st = s.split(":")
        out = PEEK / f"look-{k}-{a}.png"
        n = int((float(b) - float(a)) / float(st)) + 1
        msg = run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", url(k), "-t", float(b) - float(a), "-an", "-vf",
                   f"fps=1/{st},scale=270:-2,tile=7x{-(-n // 7)}", "-frames:v", "1", out])
        return f"{out} {msg}"
    with ThreadPoolExecutor(4) as ex:
        for line in ex.map(one, specs):
            print(line, flush=True)


def hear(*keys: str) -> None:
    from faster_whisper import WhisperModel
    model = WhisperModel("base.en", device="cpu", compute_type="int8", cpu_threads=2, num_workers=2)
    PEEK.mkdir(parents=True, exist_ok=True)

    def one(k: str) -> str:
        wav = PEEK / f"{''.join(c for c in k if c.isalnum())[-40:]}.wav"
        msg = run(["ffmpeg", "-y", "-loglevel", "error", "-i", url(k), "-t", "400", "-vn", "-ac", "1", "-ar", "16000", wav])
        if not wav.exists():
            return f"== {k}: {msg}"
        segs, _ = model.transcribe(media._pcm(wav), vad_filter=True)
        text = "\n".join(f"{s.start:7.2f}-{s.end:7.2f} {s.text.strip()}" for s in segs)
        wav.unlink()
        return f"== {k}\n{text}"
    with ThreadPoolExecutor(2) as ex:
        for line in ex.map(one, keys):
            print(line, flush=True)


def commons(kind: str, *queries: str) -> None:
    video = kind == "v"
    for q in queries:  # one at a time: Commons asks clients not to send parallel requests
        r = httpx.get(media.COMMONS, headers=media.UA, timeout=40, params={
            "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": 12,
            "gsrsearch": f"{q} filetype:{'video' if video else 'bitmap'}", "prop": "imageinfo", "iiprop": "url|extmetadata|size"})
        print(f"== {q} ({r.status_code})")
        if r.status_code != 200:
            print(r.text[:200])
            continue
        for p in sorted((r.json().get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
            i = (p.get("imageinfo") or [{}])[0]
            lic = (i.get("extmetadata", {}).get("LicenseShortName") or {}).get("value", "")
            print(f"{p['title'][5:]} | {i.get('width')}x{i.get('height')} {i.get('duration', '')} | {lic} | {i.get('url')}")


def archive(*queries: str) -> None:
    with ThreadPoolExecutor(3) as ex:
        res = ex.map(lambda q: run([sys.executable, ROOT / "tools" / "media.py", "archive", SLUG, q, "-n", "8"]), queries)
        for q, r in zip(queries, res):
            print(f"== {q}\n{r}", flush=True)


# name: (source, start, seconds, centre x at the start, at the end, centre y, height, shape): positions as a share of the picture.
# Shape v = 1080x1920 full screen, s = square for the old television.
CUTS = {
    "open": ("test27", 99.3, 4.5, .485, .50, .5, 1, "v"), "flip": ("test27", 85.6, 4.4, .30, .24, .5, 1, "v"),
    "top": ("test27", 120.3, 4, .47, .47, .5, 1, "v"), "sky": ("test27", 109.6, 4.5, .48, .48, .5, 1, "v"),
    "macro": ("crystal27", 88.2, 3.8, .5, .5, .5, 1, "v"), "hand": ("crystal27", 81.2, 3.2, .45, .45, .5, 1, "v"),
    "glowball": ("crystal27", 112.2, 4.5, .47, .47, .5, 1, "v"), "tower": ("num27", 86, 5, .47, .47, .42, .84, "v"),
    "street": ("num27", 10.3, 3, .5, .5, .5, 1, "v"), "crowd": ("midnight26", 114.2, 2.6, .5, .5, .5, 1, "v"),
    "phones": ("midnight26", 148.8, 2.2, .5, .5, .5, 1, "v"), "confetti": ("midnight26", 146, 4, .5, .5, .5, 1, "v"),
    "timeball-up": ("greenwich10x", 24, 5, .5, .5, .30, .56, "v"), "timeball": ("greenwich", 0, 7, .45, .45, .24, .44, "v"),
    "ship": ("horn36", 21.8, 6, .46, .46, .41, .82, "s"), "storm": ("horn36", 358.5, 3.6, .5, .5, .41, .82, "s"),
    "wheel": ("horn36", 394, 4, .52, .52, .41, .82, "s"), "wave": ("horn36", 378.6, 3.5, .5, .5, .41, .82, "s"),
    "tv1978": ("drops", 218.6, 3.6, .5, .5, .39, .76, "s"),
}


# The retro screen darkens everything, so the dark clips are made brighter here (gamma).
LIFT = {"open": 1.7, "sky": 1.7, "tower": 1.6, "top": 1.4, "glowball": 1.6, "flip": 1.5, "crowd": 1.2, "confetti": 1.3}


def bite() -> None:
    """Brighten the picture of the sound bite (sound untouched)."""
    b, t = VID / "media" / "bite-winkler.mp4", PEEK / "bite-lift.mp4"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", b, "-vf", "eq=gamma=1.6:saturation=1.1", "-c:v", "libx264", "-preset", "veryfast",
               "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", t]) or "ok")
    t.replace(b)


def cut(*names: str) -> None:
    """Cut the clips in CUTS that are missing (or the ones named), 3 at a time, and record their sources."""
    media.media_dir(SLUG)
    MEDIA = VID / "media"

    def one(n: str) -> str:
        key, a, d, x0, x1, cy, h, shape = CUTS[n]
        w, size = (f"ih*{h}*9/16", "1080:1920") if shape == "v" else (f"ih*{h}", "900:900")
        vf = (f"crop=w='{w}':h='ih*{h}':x='max(0,min(iw-ow,iw*({x0}+({x1}-{x0})*min(1,t/{d}))-ow/2))':y='max(0,min(ih-oh,ih*{cy}-oh/2))',"
              f"scale={size}:flags=lanczos,setsar=1" + (f",eq=gamma={LIFT[n]}:saturation=1.15" if n in LIFT else ""))
        out = MEDIA / f"{n}.mp4"
        msg = run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", url(key), "-t", d, "-an", "-vf", vf, "-r", "30", "-c:v", "libx264",
                   "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out])
        return f"{n}: {msg or 'ok'}"
    todo = list(names) or [n for n in CUTS if not (MEDIA / f"{n}.mp4").exists()]
    with ThreadPoolExecutor(3) as ex:
        for line in ex.map(one, todo):
            print(line, flush=True)
    for n, c in CUTS.items():
        if (MEDIA / f"{n}.mp4").exists():
            wiki = c[0].startswith("greenwich")
            media._record(SLUG, {"title": n, "source": URLS[c[0]], "author": "Wikimedia Commons" if wiki else "", "license": "CC BY-SA 4.0" if wiki else "see source",
                                 "credit_needed": False, "file": f"videos/{SLUG}/media/{n}.mp4", "kind": "video"})


def strip() -> None:
    """First, middle and last frame of every clip on one sheet; prints the order (8 clips per row)."""
    vids = sorted((VID / "media").glob("*.mp4"))

    def grab(kv) -> None:
        k, v = kv
        d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]) or 1)
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-vf", f"fps=3/{d:.3f},scale=150:266:force_original_aspect_ratio=decrease,"
             "pad=150:266:(ow-iw)/2:(oh-ih)/2,tile=3x1:padding=2,pad=462:276:4:4:red", "-frames:v", "1", PEEK / f"t-{k:03d}.png"])
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(grab, enumerate(vids)))
    out = PEEK / "strip.png"
    print(out, [v.stem for v in vids], run(["ffmpeg", "-y", "-loglevel", "error", "-i", PEEK / "t-%03d.png", "-vf", "tile=4x6", "-frames:v", "1", out]))


def dense() -> None:
    """The finished video, one frame every 0.75 s, plus the first and last frame side by side (the loop)."""
    v = ROOT / "output" / f"{SLUG}.mp4"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-vf", "fps=4/3,scale=196:-2,tile=11x6", "-frames:v", "1", PEEK / "dense.png"]))
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-frames:v", "1", PEEK / "loop-1.png"])
    run(["ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.2", "-i", v, "-update", "1", PEEK / "loop-2.png"])
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", PEEK / "loop-1.png", "-i", PEEK / "loop-2.png", "-filter_complex",
               "hstack,scale=1080:-2", "-frames:v", "1", PEEK / "loop.png"]))


def stills() -> None:
    """The 1907 ball picture has a see-through background: put it on black. Also a cover still from the opening clip."""
    M = VID / "media"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "color=0x05060c:s=1080x1920", "-i", M / "ball-1907.webp",
               "-filter_complex", "[1]scale=980:-1[b];[0][b]overlay=(W-w)/2:330", "-frames:v", "1", "-q:v", "2", M / "starr-ball.jpg"]))
    media._record(SLUG, {"title": "the 1907 ball (reconstruction)", "source": "https://onetimessquare.com/new-years-eve-ball/history", "author": "One Times Square",
                         "license": "see source", "credit_needed": False, "file": f"videos/{SLUG}/media/starr-ball.jpg", "kind": "photo"})


if __name__ == "__main__":
    {"bite": bite, "dense": dense,"cut": cut,"strip": strip, "stills": stills,"get": get, "many": many,"look": look, "hear": hear, "commons": commons, "archive": archive}[sys.argv[1]](*sys.argv[2:])
