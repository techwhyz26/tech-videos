"""Footage for artemis-crawler-driver, all from NASA's public video library (same commands as footage_x59_no_front_window.py),
one National Park Service clip of the same kind of tortoise, and voices from NASA's own podcast about the crawlers.

    python tools/footage_artemis_crawler_driver.py search|many|hear|look|cut|strip|watch ...
    python tools/footage_artemis_crawler_driver.py words <mp3|explore> <start> <end>    word by word with times
    python tools/footage_artemis_crawler_driver.py bites                                make the sound bites in BITES
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import footage_x59_no_front_window as x
from footage_x59_no_front_window import base

SLUG = base.SLUG = x.SLUG = "artemis-crawler-driver"
VID = base.VID = x.VID = base.ROOT / "public" / "videos" / SLUG
MEDIA = base.MEDIA = x.MEDIA = VID / "media"
POD = "https://www.nasa.gov/wp-content/uploads/2023/07/cu_thecrawlers.mp3"
NPS = "https://archive.org/download/nps-video-timu-gopher-tortoise/timu-Gopher-Tortoise_1280x720.mp4"

x.IDS = {
    "bree": "KSC-20211218-MH-FMX01-0001-Crawler_moving_b-roll_with_Breanne_Stichier_Driving-3293075",
    "inside": "KSC-20210212-VP-FJM01-0001_IKSC_Breanne_3268056",
    "a3": "KSC_12282026_Artemis III_Short Stack_Rollout",
    "a3k": "KSC-20261228-MH--CSH01-0001-Artemis_III_Short_Stack_Rollout_M28755",
    "old": "KSC-19640101-MH-NAS01-0001-The_Crawler_Transporter_The_Beginning_Historical_Footage-B_2309",
    "engine": "KSC-20190326-MH-CSH01_0001-Crawler_Engine_Maintenance_H265-3216190",
    "miles": "KSC-20240925-MH-GEB01-0050-CT-2_Crawler_2500_Miles_Milestone-M9307",
    "explore": "KSC-20190508-VP-MWC01-Explore kennedy-crawler",
    "zapata": "KSC-20190403-MH-CMS01_0001-Crawler_Move_Driver_Daniel_Zapata_H265-3216946",
    "drone": "KSC-20241003-MH-JBP01-0002-Artemis_II_ML_Rollback_to_VAB_DRONE-M9350",
}
_url_of = x.url_of


def url_of(key: str, size: str) -> str:
    if key == "nps":                                       # a small file on a slow server: fetched once
        f = VID / "peek" / "nps.mp4"
        if not f.exists():
            import httpx
            f.write_bytes(httpx.get(NPS, follow_redirects=True, timeout=100).content)
        return str(f)
    return x.pick(x.IDS[key], *([size] if size == "orig" else [size, "large", "orig"]))


x.url_of = url_of
# name: (video, start, seconds, centre x at the start, centre x at the end, centre y, height)
x.CUTS = {
    "a3-front": ("a3", 80, 4.5, .50, .50, .5, 1), "a3-banner": ("a3", 181, 4, .45, .45, .5, 1), "a3-flag": ("a3", 524, 4, .56, .60, .5, 1),
    "a3-men": ("a3", 299, 4, .66, .66, .5, .95), "a3-track": ("a3", 306, 4, .55, .55, .55, .85), "a3-cab": ("a3", 541, 5, .68, .60, .55, .9),
    "a3-road": ("a3", 466, 5, .5, .5, .5, 1), "a3-spray": ("a3", 588, 5, .5, .5, .5, 1), "a3-door": ("a3k", 180, 5, .45, .45, .5, 1),
    "a3-crew": ("a3k", 147, 3.5, .42, .42, .55, .9), "a3-leave": ("a3k", 227, 4, .72, .72, .5, 1),
    "bree-back": ("bree", 119, 6, .52, .52, .5, 1), "bree-face": ("bree", 141.3, 3.5, .36, .36, .45, .9), "bree-down": ("bree", 150.5, 5, .40, .40, .45, .9),
    "bree-hand": ("bree", 176, 5, .5, .5, .5, 1), "bree-close": ("bree", 191.5, 3, .42, .42, .45, .9), "cab-out": ("bree", 99, 5, .42, .42, .45, .9),
    "shoes": ("bree", 40, 5, .5, .5, .5, 1), "knob": ("zapata", 66.3, 4, .45, .45, .5, 1), "wheel": ("zapata", 93, 3, .3, .3, .5, 1),
    "piston": ("explore", 125.5, 5, .55, .55, .5, 1), "level": ("explore", 138, 3.5, .62, .62, .45, .9), "slope": ("explore", 143, 5, .40, .40, .5, 1),
    "giles": ("explore", 166.2, 5, .60, .58, .45, .95), "aerial": ("explore", 199.5, 4.5, .68, .68, .5, 1), "aerial2": ("explore", 190.5, 3.4, .42, .42, .5, 1), "engine": ("engine", 43, 5, .35, .35, .5, 1), "sparks": ("engine", 158, 4, .55, .55, .5, 1),
    "old-track": ("old", 42, 5, .55, .55, .5, .9), "old-man": ("old", 168, 4, .72, .72, .5, .9), "old-saturn": ("old", 482, 6, .5, .5, .45, .85),
    "old-cab": ("old", 441, 5, .45, .45, .5, .9), "pov": ("miles", 360, 5, .5, .5, .5, 1), "crew": ("miles", 268, 3.5, .5, .5, .5, 1),
    "t-peek": ("nps", 7.5, 6, .62, .66, .37, .74), "t-hole": ("nps", 28.5, 4, .45, .45, .37, .74), "t-walk": ("nps", 78, 6, .58, .50, .37, .74),
    "t-side": ("nps", 62.5, 6, .30, .32, .37, .74), "t-leaf": ("nps", 15.5, 3.5, .58, .58, .37, .74),
    "sunset": ("drone", 438, 6, .55, .55, .5, 1),
}
# name: (sound, start, end)
BITES: dict = {"bite-massive": ("mp3", 266.26, 269.85), "bite-gallon": ("explore", 204.36, 209.5), "bite-back": ("mp3", 907.5, 913.1),
               "bite-tortoise": ("mp3", 815.66, 820.6)}


def many(*keys: str) -> None:
    x.many(*[x.IDS.get(k, k) for k in (keys or x.IDS)])


def hear(*keys: str) -> None:
    def one(k: str) -> str:
        u = x.pick(x.IDS.get(k, k), "small", "mobile", "medium", "large", "orig")
        r = subprocess.run([sys.executable, base.__file__, "grep", u, "0", "1500"], capture_output=True, text=True)
        return f"== {k}\n{r.stdout}{r.stderr[-300:]}"
    with ThreadPoolExecutor(4) as ex:
        for line in ex.map(one, keys):
            print(line, flush=True)


def _sound(key: str) -> str:
    return POD if key == "mp3" else url_of(key, "large")


def _words(wav) -> list:
    import soundfile
    from faster_whisper import WhisperModel
    segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=2).transcribe(
        soundfile.read(str(wav), dtype="float32")[0], word_timestamps=True)
    return [{"text": w.word.strip(), "startMs": round(w.start * 1000), "endMs": round(w.end * 1000)} for g in segs for w in g.words]


def words(key: str, a: str, b: str) -> None:
    wav = VID / "peek" / f"w-{key}-{a}.wav"
    print(base.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", _sound(key), "-t", float(b) - float(a), "-vn", "-ac", "1", "-ar", "16000", wav]))
    print(" ".join(f"{w['text']}[{float(a) + w['startMs'] / 1000:.2f}-{float(a) + w['endMs'] / 1000:.2f}]" for w in _words(wav)))


def bites(*names: str) -> None:
    """A bite is a clip with the real voice: the picture comes from the spec's shots, so a plain crawler clip carries the sound."""
    sys.path.insert(0, str(base.ROOT / "tools"))
    import media
    for n in names or BITES:
        key, a, b = BITES[n]
        out, wav = MEDIA / f"{n}.mp4", VID / "peek" / f"{n}.wav"
        print(n, base.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", MEDIA / "a3-road.mp4", "-ss", a, "-i", _sound(key), "-t", b - a,
                           "-map", "0:v", "-map", "1:a", "-vf", "scale=540:-2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-movflags", "+faststart", out]))
        base.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-vn", "-ac", "1", "-ar", "16000", wav])
        ws = _words(wav)
        out.with_suffix(".words.json").write_text(json.dumps(ws, indent=1), encoding="utf-8")
        print("Said:", " ".join(w["text"] for w in ws))
        media._record(SLUG, {"title": n, "source": _sound(key), "author": "NASA", "license": "Public domain", "credit_needed": False,
                             "file": f"videos/{SLUG}/media/{n}.mp4", "kind": "video"})


def duel() -> None:
    """The opening picture: the walking tortoise above, Artemis III on its crawler below; also the stills for the cover, page and board."""
    import media
    half = "scale=1080:955:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:955,setsar=1,fps=30"
    print(base.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", 80, "-i", url_of("nps", ""), "-ss", 80, "-i", url_of("a3", "orig"), "-t", 4.5, "-an",
                    "-filter_complex", f"[0:v]crop=iw*0.46:ih*0.72:iw*0.36:0,{half}[a];[1:v]crop=iw*0.46:ih*0.72:iw*0.27:ih*0.28,{half}[b];"
                    "color=white:s=1080x10:r=30[c];[a][c][b]vstack=3:shortest=1", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", MEDIA / "duel.mp4"], 110))
    for src, sec, name in (("bree-hand", 1.2, "bree-page"), ("cab-out", 0.5, "card-crawler"), ("duel", 1, "cover")):
        print(name, base.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", sec, "-i", MEDIA / f"{src}.mp4", "-frames:v", "1", "-q:v", "2", MEDIA / f"{name}.jpg"]))
    media._record(SLUG, {"title": "duel", "source": NPS, "author": "National Park Service and NASA", "license": "Public domain", "credit_needed": False,
                         "file": f"videos/{SLUG}/media/duel.mp4", "kind": "video"})


def tidy() -> None:
    """Drop this video's own working files (the 63 MB source film, sound parts) so they are not committed; the contact sheets stay."""
    for f in [VID / "peek" / "nps.mp4", *(VID / "peek").glob("*.wav")]:
        f.unlink(missing_ok=True)
        print("removed", f.name)


if __name__ == "__main__":
    cmd = sys.argv[1]
    {"cut": x.cut, "strip": x.strip, "many": many, "hear": hear, "look": x.look, "size": x.size, "words": words, "bites": bites, "duel": duel, "tidy": tidy,
     **{k: getattr(base, k) for k in ("search", "files", "subs", "sheet", "local", "watch")}}[cmd](*sys.argv[2:])
