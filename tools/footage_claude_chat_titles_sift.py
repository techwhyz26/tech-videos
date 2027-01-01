"""Footage for claude-chat-titles-sift (jobs that do not touch the same server run a few at a time).

    python tools/footage_claude_chat_titles_sift.py search "<words>" ...      videos on Wikimedia Commons (list only)
    python tools/footage_claude_chat_titles_sift.py look <key|url>@<a>@<b>@<step> ...   detailed contact sheets
    python tools/footage_claude_chat_titles_sift.py photos | cut [name ...] | bite | strip | watch
"""
import json
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
SLUG = "claude-chat-titles-sift"
VID = ROOT / "public" / "videos" / SLUG
PEEK, MEDIA = VID / "peek", VID / "media"
sys.path.insert(0, str(ROOT / "tools"))
import media  # noqa: E402

A = "https://archive.org/download/"
URLS = {
    "dog": A + "the-most-insane-comparison-ever/The%20most%20insane%20comparison%20ever.mp4",
    "june": A + "2024_06_20-www_instagram_com_reel_C8cUns1uQ4H_hl_en-589e06f4/yt-mpv-C8cUns1uQ4H.mp4",
    "cowork": A + "2026_01_12-www_youtube_com_watch_v_UAmKyyZ_b9E-dacd6956/yt-mpv-UAmKyyZ-b9E.mp4",
    "webtv": A + "webtv-public-20261119-51d2e24988a4/webtv-public-20261119-51d2e24988a4.mp4",
    "corp": "https://iprsoftwaremedia.com/219/files/202605/271f1f90c048bea43e0a9bc2f775d6bf/nvidia-corporate-b-roll-2026.mp4",
    "dell": A + "youtube-t2n-rwZSUV0/t2n-rwZSUV0.mp4",
}


def run(cmd: list, timeout: int = 100) -> str:
    try:
        r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, timeout=timeout)
        return (r.stdout + r.stderr[-300:]).strip()
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def pool(fn, items, n: int = 3) -> None:
    with ThreadPoolExecutor(n) as ex:
        for line in ex.map(fn, items):
            print(line, flush=True)


def search(*queries: str) -> None:
    for q in queries:   # one at a time: Commons asks clients not to send parallel requests
        photo = q.startswith("photo:")
        r = httpx.get(media.COMMONS, headers=media.UA, timeout=40, params={
            "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": 12,
            "gsrsearch": q.removeprefix("photo:") + (" filetype:bitmap" if photo else " filetype:video"),
            "prop": "imageinfo", "iiprop": "url|extmetadata|size"})
        print("==", q, r.status_code)
        if r.status_code == 200:
            for p in (r.json().get("query") or {}).get("pages", {}).values():
                i = p["imageinfo"][0]
                print(f"{p['title'][5:]} | {i['width']}x{i['height']} {i.get('duration', 0):.0f}s | "
                      f"{i['extmetadata'].get('LicenseShortName', {}).get('value')} | {i['url']}")
        time.sleep(1.5)


def look(*specs: str) -> None:
    PEEK.mkdir(parents=True, exist_ok=True)

    def one(s: str) -> str:
        k, a, b, st = s.split("@")
        u = URLS.get(k, k)
        name = k if k in URLS else re.sub(r"[^A-Za-z0-9]", "", u.rsplit("/", 1)[-1])[:24]
        out = PEEK / f"look-{name}-{a}.png"
        n = int((float(b) - float(a)) / float(st)) + 1
        size = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", u])
        return f"{out} {size} " + run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", u, "-t", float(b) - float(a), "-an", "-vf",
                                       f"fps=1/{st},scale=300:-2,tile=6x{-(-n // 6)}", "-frames:v", "1", out])
    pool(one, specs)


DOGS = A + "bctvpa-Golden_Retrievers_11-1-22/Golden_Retrievers_11-1-22.mp4"
PUP = A + "youtube-mhGay7vRbNg/mhGay7vRbNg.mp4"
GOSSIP = A + "GossipTh1955/19097.mp4"
# name: (source, start, seconds, crop w:h:x:y in source pixels, how the crop sits on the 1080x1920 frame)
#   full = fills the frame, low = bottom three quarters over a blurred dark copy, mid = a card across the middle
CUTS = {
    "dog-look": (DOGS, 292.5, 4, "360:480:335:0", "low"), "dog-white": (DOGS, 648.6, 3.6, "360:480:320:0", "low"),
    "dog-head": (DOGS, 487, 3.4, "360:480:330:0", "low"), "dog-sleep": (DOGS, 630.5, 4, "360:480:130:0", "low"),
    "pup-bite": (PUP, 16.5, 4, "270:480:0:0", "full"), "pup-paw": (PUP, 23.5, 4, "270:480:0:0", "full"),
    "goss-lean": (GOSSIP, 62.5, 3.4, "300:480:180:0", "full"), "goss-laugh": (GOSSIP, 130.5, 4, "300:480:190:0", "full"),
    "goss-tell": (GOSSIP, 318, 4, "300:480:60:0", "full"), "goss-write": (GOSSIP, 29, 4, "300:480:180:0", "full"),
    "goss-face": (GOSSIP, 330, 3.4, "300:480:340:0", "full"),
    "june-type": ("june", 5.0, 3.4, "1000:720:120:20", "mid"), "june-title": ("june", 31.6, 0.9,"560:430:60:10", "mid"),
    "june-untitled": ("june", 8.9, 3.2, "800:600:0:20", "mid"), "cooked": ("cowork", 57.6, 4, "900:760:30:150", "mid"),
    "techs": ("corp", 141, 4, "1215:2160:900:0", "full"), "teal": ("corp", 147, 4, "1215:2160:1300:0", "full"),
    "yellow": ("corp", 171, 4, "1215:2160:900:0", "full"), "gold": ("corp", 186, 4, "1215:2160:1300:0", "full"),
}
PHOTOS = {
    "anth-a": "Secretary of State Peter Kyle visits Anthropic in San Francisco. (54098999333).jpg",
    "anth-b": "Secretary of State Peter Kyle visits Anthropic in San Francisco. (54099081629).jpg",
    "dario-a": "Dario Amodei at TechCrunch Disrupt 2023 02.jpg",
    "dario-b": "Dario Amodei at TechCrunch Disrupt 2023 05.jpg",
    "phone-map": "Smartphone with navigation map app.jpg",
}
X264 = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]


def frame_filter(crop: str, how: str) -> str:
    c = f"crop={crop},scale=1080:-2:flags=lanczos,setsar=1,fps=30"
    if how == "full":
        return f"crop={crop},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30"
    y = "H-h" if how == "low" else "(H-h)/2-130"
    dark = "-0.18" if how == "low" else "-0.5"
    return (f"{c},split[p][q];[q]scale=1080:1920,boxblur=50:3,eq=brightness={dark}[bg];[bg][p]overlay=0:{y},setsar=1")


def record(n: str, source: str, ext: str = "mp4", **extra) -> None:
    media._record(SLUG, {"title": n, "source": source, "author": "", "license": "see source", "credit_needed": False,
                         "file": f"videos/{SLUG}/media/{n}.{ext}", "kind": "video" if ext == "mp4" else "photo", **extra})


def cut(*names: str) -> None:
    media.media_dir(SLUG)

    def one(n: str) -> str:
        k, a, d, crop, how = CUTS[n]
        vf = frame_filter(crop, how) + (",tpad=stop_mode=clone:stop_duration=2.5" if n == "june-title" else "")
        return f"{n}: " + (run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-t", d, "-i", URLS.get(k, k), "-an", "-filter_complex", vf,
                                *X264, MEDIA / f"{n}.mp4"]) or "ok")
    todo = list(names) or [n for n in CUTS if not (MEDIA / f"{n}.mp4").exists()]
    pool(one, todo)
    for n in todo:
        record(n, URLS.get(CUTS[n][0], CUTS[n][0]))


def bite(a: str = "3.0", b: str = "10.2") -> None:
    """Dario Amodei in the Huge Conversations interview: the repost's own text lies outside this crop."""
    # the source cuts from a wide shot to the close-up at 3.27 s: hold the close-up's first frame under the first word instead
    vf = "trim=start=0.34,setpts=PTS-STARTPTS,tpad=start_mode=clone:start_duration=0.34," + frame_filter("430:446:405:664", "mid")
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-t", float(b) - float(a), "-i", URLS["dog"], "-filter_complex",
               f"[0:v]{vf}[v];[0:a]loudnorm=I=-16:TP=-1.5[s]", "-map", "[v]", "-map", "[s]", *X264, "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
               MEDIA / "bite-dog.mp4"]) or "cut ok")
    from faster_whisper import WhisperModel
    wav = PEEK / "bite.wav"
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / "bite-dog.mp4", "-vn", "-ac", "1", "-ar", "16000", wav])
    segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(media._pcm(wav), word_timestamps=True)
    words = [{"text": w.word.strip(), "startMs": round(w.start * 1000), "endMs": round(w.end * 1000)} for g in segs for w in g.words]
    (MEDIA / "bite-dog.words.json").write_text(json.dumps(words, indent=1))
    print(" ".join(f"{w['text']}@{w['startMs']}-{w['endMs']}" for w in words))
    record("bite-dog", URLS["dog"], license="news clip (short excerpt)")


def photos(*names: str) -> None:
    media.media_dir(SLUG)
    for n in names or PHOTOS:   # one at a time
        title = PHOTOS[n]
        r = httpx.get(media.COMMONS, headers=media.UA, timeout=40, params={
            "action": "query", "format": "json", "titles": "File:" + title, "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 1920})
        i = next(iter(r.json()["query"]["pages"].values()))["imageinfo"][0]
        ok = media._download(i.get("thumburl") or i["url"], MEDIA / f"{n}.jpg")
        m = i["extmetadata"]
        record(n, i["descriptionurl"], "jpg", author=re.sub(r"<[^>]+>", "", m["Artist"]["value"]).strip()[:80],
               license=m["LicenseShortName"]["value"], credit_needed=True)
        print(n, ok)
        time.sleep(1.5)


def stills() -> None:
    """The dog and the CEO as prints for the evidence board, and the cover picture."""
    for n, src, sec, vf in (("p-claude", "dog-look", 1, "crop=900:978:90:620,scale=520:-2"),
                            ("p-dario", "bite-dog", 1.2, "crop=800:870:140:330,scale=520:-2,hue=s=0,eq=contrast=1.2"),
                            ("cover", "dog-look", 1, "null")):
        print(n, run(["ffmpeg", "-y", "-loglevel", "error", "-ss", sec, "-i", MEDIA / f"{src}.mp4", "-frames:v", "1", "-vf", vf, "-q:v", "2",
                      MEDIA / f"{n}.jpg"]) or "ok")
        record(n, "frame of a clip", "jpg")


def strip() -> None:
    """Three moments of every clip (and every photo) on one sheet, in alphabetical order."""
    files = sorted(f for f in MEDIA.iterdir() if f.suffix in (".mp4", ".jpg"))
    for old in PEEK.glob("t-*.png"):
        old.unlink()

    def grab(kv) -> str:
        k, v = kv
        vf = "scale=180:320:force_original_aspect_ratio=decrease,pad=180:320:(ow-iw)/2:(oh-ih)/2"
        if v.suffix == ".mp4":
            d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]) or 1)
            vf = f"fps=3/{d:.3f},{vf},tile=3x1"
        else:
            d, vf = 0, f"{vf},pad=540:320"
        msg = run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-vf", f"{vf},pad=550:330:5:5:gray,format=rgb24", "-frames:v", "1", PEEK / f"t-{k:03d}.png"])
        return f"{k} {v.name} {d:.1f}s {msg}"
    pool(grab, enumerate(files))
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", PEEK / "t-%03d.png", "-vf", f"tile=4x{-(-len(files) // 4)}", "-frames:v", "1", PEEK / "strip.png"]),
          PEEK / "strip.png")


def watch() -> None:
    """Contact sheets of the finished video (1.5 frames a second) and its last frame next to its first."""
    video = ROOT / "output" / f"{SLUG}.mp4"
    d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]))

    def sheet(k: int) -> str:
        f = PEEK / f"watch-{k}.png"
        return f"{f} from {k * 16}s " + run(["ffmpeg", "-y", "-loglevel", "error", "-ss", k * 16, "-i", video, "-t", 16, "-vf",
                                              "fps=1.5,scale=234:-2,tile=8x3", "-frames:v", "1", f])
    pool(sheet, range(int(d // 16) + 1))
    print(f"{d:.2f}s", run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-sseof", "-0.12", "-i", video, "-filter_complex",
                            "[0:v]trim=end_frame=1,scale=540:-2[a];[1:v]trim=end_frame=1,scale=540:-2[b];[a][b]hstack", "-frames:v", "1", PEEK / "loop.png"]))


if __name__ == "__main__":
    {"search": search, "look": look, "cut": cut, "bite": bite, "photos": photos, "stills": stills, "strip": strip, "watch": watch}[sys.argv[1]](*sys.argv[2:])
