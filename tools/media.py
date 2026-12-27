"""Find and download real photos and footage for a documentary-style ("doc") video.

    python tools/media.py wiki   <slug> "<search>" [--video] [-n 4]   Wikimedia Commons (free licences;
                                                                     real photos of real people, products, places)
    python tools/media.py nasa   <slug> "<search>" [-n 4]            NASA images (public domain)
    python tools/media.py pexels <slug> "<search>" [--photo] [-n 3]  Pexels stock video (needs PEXELS_API_KEY)
    python tools/media.py url    <slug> <direct-file-url> [name]    a file you found yourself, e.g. a company
                                                                     press kit's photos or B-roll
    python tools/media.py file   <slug> <path> [name]                a clip from the channel owner's clips/ folder
    python tools/media.py find   <slug> "<search>" [-n 6]           list online videos (id, length, channel, title)
    python tools/media.py peek   <slug> <video id or url>            contact sheet of a video (1 frame / 10 s)
                                                                     so you can pick the right moments
    python tools/media.py clip   <slug> <video id or url> <start> <end> [name]
                                                                     download only that part (seconds), muted
    python tools/media.py still  <slug> <clip name> <second>        save one frame of a clip as a photo (for the cover)
    python tools/media.py portrait <slug> <clip name> <second> <name> [x y size]
                                                                     black and white portrait p-<name>.jpg for the board
                                                                     (face centre x, y and crop height, in percent)
    python tools/media.py hear   <slug> <video id or url> <start> <end>
                                                                     what is said there, word by word with times
                                                                     (to find a sound bite of the person speaking)
    python tools/media.py clip ... --audio                          keep the person's voice (a sound bite)
    python tools/media.py youtube-ok                                 prints "yes" if YouTube clips can be downloaded
                                                                     here (on the PC), "no" on cloud servers
    python tools/media.py archive <slug> "<search>" [-n 6]          Archive.org videos: prints direct .mp4 links
                                                                     (use them with peek and clip)

peek and clip also take a direct video link (.mp4/.webm/.mov), e.g. B-roll from a company's press page or
newsroom, an Archive.org file, a NASA or DVIDS video.

Everything goes to public/videos/<slug>/media/. Each download is listed in public/videos/<slug>/media.json
with its source page, author and licence; the build adds the credits that need it to the caption.
Prints one line per file: the path to use in the spec ("videos/<slug>/media/<file>"), its kind and size.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "DocShortsMediaFetcher/1.0 (https://www.mediawiki.org/wiki/API:Etiquette) python-httpx/0.28"}
COMMONS = "https://commons.wikimedia.org/w/api.php"


def media_dir(slug: str) -> Path:
    d = ROOT / "public" / "videos" / slug / "media"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _record(slug: str, entry: dict) -> None:
    path = ROOT / "public" / "videos" / slug / "media.json"
    items = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    items = [i for i in items if i.get("file") != entry["file"]] + [entry]
    path.write_text(json.dumps(items, indent=1, ensure_ascii=False), encoding="utf-8")


def _name(text: str, ext: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:40] or "media"
    return f"{base}{ext}"


def _download(url: str, dest: Path, limit_mb: int = 60) -> bool:
    with httpx.stream("GET", url, headers=UA, follow_redirects=True, timeout=120) as r:
        if r.status_code != 200:
            print(f"  skipped ({r.status_code}): {url[:90]}")
            return False
        size = int(r.headers.get("content-length") or 0)
        if size > limit_mb * 1024 * 1024:
            print(f"  skipped (too big, {size // 1048576} MB): {url[:90]}")
            return False
        with dest.open("wb") as f:
            for chunk in r.iter_bytes():
                f.write(chunk)
    return True


def _to_mp4(src: Path) -> Path:
    """Remotion plays mp4/webm; re-encode anything else (and very large clips) to a 1080-wide h264 mp4."""
    out = src.with_suffix(".mp4") if src.suffix != ".mp4" else src.with_name(src.stem + "-v.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-t", "20", "-an",
                    "-vf", "scale='min(1080,iw)':-2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    src.unlink()
    return out


def _done(slug: str, path: Path, kind: str, entry: dict) -> None:
    rel = f"videos/{slug}/media/{path.name}"
    entry.update({"file": rel, "kind": kind})
    _record(slug, entry)
    print(f"{rel}  [{kind}, {path.stat().st_size // 1024} KB]  {entry.get('title', '')[:60]}  ({entry.get('license', '')})")


def wiki(slug: str, query: str, video: bool, n: int) -> None:
    ftype = "filetype:video" if video else "filetype:bitmap"
    r = httpx.get(COMMONS, headers=UA, timeout=60, params={
        "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
        "gsrsearch": f"{query} {ftype}", "gsrlimit": n * 3, "prop": "imageinfo",
        "iiprop": "url|extmetadata|mime|size", "iiurlwidth": 1600,
        **({"prop": "videoinfo", "viprop": "url|extmetadata|mime|size|derivatives"} if video else {})})
    pages = sorted((r.json().get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
    got = 0
    for p in pages:
        if got >= n:
            break
        info = (p.get("videoinfo") or p.get("imageinfo") or [{}])[0]
        meta = info.get("extmetadata", {})
        lic = (meta.get("LicenseShortName") or {}).get("value", "")
        if not lic or "fair use" in lic.lower():
            continue
        if not video and (info.get("width", 0) < 700 or info.get("mime") not in ("image/jpeg", "image/png", "image/webp")):
            continue
        url = info.get("thumburl") or info.get("url")
        if video:  # use Commons' smaller transcode (about 480-720 lines) instead of the huge original
            derivs = [d for d in info.get("derivatives", []) if d.get("height") and d["height"] <= 1080
                      and d.get("src", "").split("?")[0].endswith(".webm")]
            derivs.sort(key=lambda d: abs(d["height"] - 540))
            if not derivs:
                continue
            url = derivs[0]["src"]
        ext = ".webm" if video else (Path(url.split("?")[0]).suffix.lower() or ".jpg")
        dest = media_dir(slug) / _name(p["title"].replace("File:", ""), ext)
        if not _download(url, dest):
            continue
        if video:
            try:
                dest = _to_mp4(dest)
            except subprocess.CalledProcessError:
                print(f"  skipped (could not convert): {dest.name}")
                dest.unlink(missing_ok=True)
                continue
        artist = re.sub(r"<[^>]+>", "", (meta.get("Artist") or {}).get("value", "")).strip()
        _done(slug, dest, "video" if video else "photo", {
            "title": p["title"].replace("File:", ""), "source": info.get("descriptionurl"),
            "author": artist[:80], "license": lic,
            "credit_needed": not lic.lower().startswith(("public domain", "cc0", "pd"))})
        got += 1
    if not got:
        print("  nothing usable found; try other words")


def nasa(slug: str, query: str, n: int) -> None:
    r = httpx.get("https://images-api.nasa.gov/search", params={"q": query, "media_type": "image"}, timeout=60)
    items = r.json().get("collection", {}).get("items", [])[:n]
    for it in items:
        data = it["data"][0]
        href = next((l["href"] for l in it.get("links", []) if l.get("rel") == "preview"), None)
        if not href:
            continue
        href = href.replace("~thumb", "~large")
        dest = media_dir(slug) / _name(data.get("title", data["nasa_id"]), ".jpg")
        if _download(href, dest):
            _done(slug, dest, "photo", {"title": data.get("title", ""), "source": f"https://images.nasa.gov/details/{data['nasa_id']}",
                                        "author": "NASA", "license": "Public domain", "credit_needed": False})


def pexels(slug: str, query: str, photo: bool, n: int) -> None:
    key = os.environ.get("PEXELS_API_KEY", "").strip()
    if not key:
        sys.exit("PEXELS_API_KEY is not set; use wiki/nasa instead.")
    h = {"Authorization": key}
    if photo:
        res = httpx.get("https://api.pexels.com/v1/search", headers=h, timeout=60,
                        params={"query": query, "orientation": "portrait", "per_page": n}).json()
        for ph in res.get("photos", [])[:n]:
            dest = media_dir(slug) / _name(f"{query}-{ph['id']}", ".jpg")
            if _download(ph["src"]["large2x"], dest):
                _done(slug, dest, "photo", {"title": ph.get("alt") or query, "source": ph["url"],
                                            "author": ph.get("photographer", ""), "license": "Pexels", "credit_needed": False})
        return
    res = httpx.get("https://api.pexels.com/videos/search", headers=h, timeout=60,
                    params={"query": query, "orientation": "portrait", "per_page": n, "size": "medium"}).json()
    for v in res.get("videos", [])[:n]:
        files = [f for f in v.get("video_files", []) if f.get("file_type") == "video/mp4" and f.get("width")]
        files.sort(key=lambda f: abs((f.get("height") or 0) - 1920))
        if not files:
            continue
        dest = media_dir(slug) / _name(f"{query}-{v['id']}", ".mp4")
        if _download(files[0]["link"], dest, limit_mb=80):
            dest = _to_mp4(dest)
            _done(slug, dest, "video", {"title": query, "source": v["url"], "author": v.get("user", {}).get("name", ""),
                                        "license": "Pexels", "credit_needed": False})


def from_url(slug: str, url: str, name: str | None) -> None:
    ext = Path(url.split("?")[0]).suffix.lower() or ".jpg"
    dest = media_dir(slug) / _name(name or Path(url.split("?")[0]).stem, ext)
    if not _download(url, dest, limit_mb=150):
        return
    kind = "video" if ext in (".mp4", ".webm", ".mov", ".m4v") else "photo"
    if kind == "video":
        dest = _to_mp4(dest)
    _done(slug, dest, kind, {"title": name or dest.stem, "source": url, "author": "", "license": "see source",
                             "credit_needed": True})


def from_file(slug: str, path: str, name: str | None) -> None:
    src = Path(path)
    dest = media_dir(slug) / _name(name or src.stem, src.suffix.lower())
    shutil.copyfile(src, dest)
    kind = "video" if dest.suffix in (".mp4", ".webm", ".mov", ".m4v") else "photo"
    if kind == "video":
        dest = _to_mp4(dest)
    _done(slug, dest, kind, {"title": name or src.stem, "source": "channel owner's clips", "author": "",
                             "license": "supplied by the channel owner", "credit_needed": False})


def _direct(u: str) -> bool:
    return u.startswith("http") and not re.search(r"youtube\.com|youtu\.be", u)


def youtube_ok() -> None:
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "--simulate", "-f", "bv*",
                        "https://www.youtube.com/watch?v=jNQXAC9IVRw"], capture_output=True, text=True, timeout=120)
    print("yes" if r.returncode == 0 else "no")


def archive(query: str, n: int) -> None:
    r = httpx.get("https://archive.org/advancedsearch.php", headers=UA, timeout=60, params={
        "q": f"({query}) AND mediatype:movies", "fl[]": ["identifier", "title"], "rows": n * 2, "output": "json"})
    shown = 0
    for doc in r.json()["response"]["docs"]:
        meta = httpx.get(f"https://archive.org/metadata/{doc['identifier']}", headers=UA, timeout=60).json()
        if meta.get("is_dark") or str(meta.get("metadata", {}).get("access-restricted-item", "")).lower() == "true":
            continue
        files = [f for f in meta.get("files", []) if f.get("name", "").lower().endswith(".mp4")]
        if not files:
            continue
        f = max(files, key=lambda f: int(f.get("size", 0) or 0))
        lic = meta.get("metadata", {}).get("licenseurl", "see page")
        link = f"https://archive.org/download/{doc['identifier']}/{f['name'].replace(' ', '%20')}"
        try:
            ok = httpx.head(link, headers=UA, timeout=30, follow_redirects=True).status_code == 200
        except httpx.HTTPError:
            ok = False
        if not ok:
            continue
        print(f"{link} | "
              f"{float(f.get('length', 0) or 0):.0f}s | {doc.get('title', '')[:80]} | licence: {lic}")
        shown += 1
        if shown >= n:
            break


def _audio_part(url: str, start: float, end: float, out: Path) -> None:
    if _direct(url):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(start), "-i", url, "-t", str(end - start), "-vn",
                        "-ac", "1", "-ar", "16000", str(out)], check=True)
    else:
        raw = out.with_suffix(".part.m4a")
        subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "-f", "ba/b", "--download-sections",
                        f"*{start}-{end}", "-o", str(raw), "--force-overwrites", _yt(url)], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-vn", "-ac", "1", "-ar", "16000", str(out)],
                       check=True)
        raw.unlink(missing_ok=True)


def _pcm(wav: Path):
    import soundfile
    data, _ = soundfile.read(str(wav), dtype="float32")
    return data


def hear(slug: str, url: str, start: float, end: float) -> list[dict]:
    """Transcribe part of a video locally (faster-whisper) and print each word with its time in the video."""
    from faster_whisper import WhisperModel
    wav = media_dir(slug).parent / "peek" / "hear.wav"
    wav.parent.mkdir(exist_ok=True)
    _audio_part(url, start, end, wav)
    model = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(_pcm(wav), word_timestamps=True, vad_filter=True)
    words = []
    for seg in segs:
        print(f"{start + seg.start:7.2f}-{start + seg.end:7.2f}  {seg.text.strip()}")
        words += [{"text": w.word.strip(), "startMs": round(w.start * 1000), "endMs": round(w.end * 1000)} for w in seg.words]
    return words


def _yt(url_or_id: str) -> str:
    return url_or_id if url_or_id.startswith("http") else f"https://www.youtube.com/watch?v={url_or_id}"


def find(query: str, n: int) -> None:
    subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist", "--print",
                    "%(id)s | %(duration)ss | %(channel)s | %(title)s", f"ytsearch{n}:{query}"])


def peek(slug: str, url: str) -> None:
    """Low-res copy of the whole video turned into a numbered contact sheet (one frame every 10 s)."""
    tmp = media_dir(slug).parent / "peek"
    tmp.mkdir(exist_ok=True)
    low = tmp / f"low-{os.getpid()}.mp4"
    if _direct(url):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", url, "-an", "-vf", "scale=-2:240", "-r", "2",
                        "-c:v", "libx264", "-preset", "ultrafast", str(low)], check=True)
    else:
        subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "-f",
                        "wv*[height>=240][ext=mp4]/wv*[height>=240]/worst", "-o", str(low), "--force-overwrites", _yt(url)],
                       check=True)
    sheet = tmp / f"{re.sub(r'[^A-Za-z0-9_-]', '', url.rsplit('/', 1)[-1].rsplit('.', 1)[0])[-24:] or 'video'}.png"
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(low)],
                               capture_output=True, text=True).stdout.strip() or 60)
    step = max(2, round(dur / 48))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(low), "-vf",
                    f"fps=1/{step},scale=240:-2,tile=8x6", "-frames:v", "1", str(sheet)], check=True)
    low.unlink(missing_ok=True)
    print(f"Contact sheet: {sheet}  (left to right, top to bottom: frame k is at k*{step} s, starting at 0)")


def clip(slug: str, url: str, start: float, end: float, name: str | None, audio: bool = False) -> None:
    out = media_dir(slug) / _name(name or f"clip-{url[-11:]}-{int(start)}", ".mp4")
    raw = out.with_suffix(".raw.mp4")
    if _direct(url):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(start), "-i", url, "-t", str(end - start),
                        *([] if audio else ["-an"]), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", str(raw)], check=True)
    else:
        subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings",
                        "-f", ("bv*[height<=1080][ext=mp4]+ba[ext=m4a]/bv*[height<=1080]+ba/best" if audio
                               else "bv*[height<=1080][ext=mp4]/bv*[height<=1080]/best"),
                        "--merge-output-format", "mp4",
                        "--download-sections", f"*{start}-{end}", "--force-keyframes-at-cuts",
                        "-o", str(raw), "--force-overwrites", _yt(url)], check=True)
    sound = ["-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-16:TP=-1.5"] if audio else ["-an"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), *sound, "-vf", "scale=-2:1080",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", str(out)], check=True)
    raw.unlink(missing_ok=True)
    if audio:  # word timings of the bite, for the on-screen captions
        from faster_whisper import WhisperModel
        wav = out.with_suffix(".wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out), "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
        segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(_pcm(wav), word_timestamps=True)
        words = [{"text": w.word.strip(), "startMs": round(w.start * 1000), "endMs": round(w.end * 1000)} for g in segs for w in g.words]
        wav.unlink(missing_ok=True)
        out.with_suffix(".words.json").write_text(json.dumps(words, indent=1), encoding="utf-8")
        print("Said:", " ".join(w["text"] for w in words))
    _done(slug, out, "video", {"title": name or url, "source": url if _direct(url) else _yt(url), "author": "",
                               "license": "see source" if _direct(url) else "news clip (short excerpt)",
                               "credit_needed": False})


def still(slug: str, name: str, sec: float) -> None:
    src = media_dir(slug) / (name if name.endswith(".mp4") else name + ".mp4")
    out = media_dir(slug) / f"{src.stem}-still.jpg"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(sec), "-i", str(src), "-frames:v", "1", "-q:v", "2", str(out)],
                   check=True)
    _done(slug, out, "photo", {"title": f"frame of {src.stem}", "source": "frame of a clip", "author": "", "license": "news clip (short excerpt)",
                               "credit_needed": False})


def portrait(slug: str, name: str, sec: float, out_name: str, x: float = 50, y: float = 40, size: float = 70) -> None:
    """Black and white portrait for the evidence board: centre x, y and height of the crop in percent of the frame."""
    src = media_dir(slug) / (name if name.endswith(".mp4") else name + ".mp4")
    out = media_dir(slug) / f"p-{out_name}.jpg"
    h, k = f"ih*{size / 100}", 0.92   # k: width to height of a photo on the board
    vf = (f"crop=w={h}*{k}:h={h}:x='min(max(iw*{x / 100}-ow/2,0),iw-ow)':y='min(max(ih*{y / 100}-oh/2,0),ih-oh)',"
          "scale=520:-2,hue=s=0,eq=contrast=1.25:brightness=0.03")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(sec), "-i", str(src), "-frames:v", "1", "-vf", vf, "-q:v", "2", str(out)], check=True)
    _done(slug, out, "photo", {"title": f"portrait from {src.stem}", "source": "frame of a clip", "author": "", "license": "news clip (short excerpt)",
                               "credit_needed": False})


def main() -> None:
    a = sys.argv[1:]
    if a[:1] == ["youtube-ok"]:
        return youtube_ok()
    if len(a) < 3:
        sys.exit(__doc__)
    cmd, slug, what = a[0], a[1], a[2]
    n = int(a[a.index("-n") + 1]) if "-n" in a else 3
    extra = next((x for x in a[3:] if not x.startswith("-") and x != str(n)), None)
    if cmd == "wiki":
        wiki(slug, what, "--video" in a, n)
    elif cmd == "nasa":
        nasa(slug, what, n)
    elif cmd == "pexels":
        pexels(slug, what, "--photo" in a, n)
    elif cmd == "url":
        from_url(slug, what, extra)
    elif cmd == "file":
        from_file(slug, what, extra)
    elif cmd == "find":
        find(what, n)
    elif cmd == "peek":
        peek(slug, what)
    elif cmd == "archive":
        archive(what, n)
    elif cmd == "still":
        still(slug, what, float(a[3]))
    elif cmd == "clip":
        pos = [x for x in a[3:] if not x.startswith("--")]
        clip(slug, what, float(pos[0]), float(pos[1]), pos[2] if len(pos) > 2 else None, "--audio" in a)
    elif cmd == "portrait":
        portrait(slug, what, float(a[3]), a[4], *[float(x) for x in a[5:8]])
    elif cmd == "hear":
        hear(slug, what, float(a[3]), float(a[4]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
