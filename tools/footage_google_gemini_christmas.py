"""Footage search helpers for google-gemini-christmas.

    ia "<query>" [rows]         archive.org search (id | year | title)
    files <id>                  mp4 files of an archive.org item
    commons "<query>" [video]   Wikimedia Commons titles with size, length and licence
    links <url> [regex]         media links inside a page
    text <url> <regex>          text around a match
    said <url> <start> <end>    transcript with times (own temp file, so several can run side by side)
    sheet <out.jpg> <file> ...  one row of 6 frames per clip
"""
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import httpx

UA = {"User-Agent": "DocShortsMediaFetcher/1.0 python-httpx/0.28"}
cmd, a = sys.argv[1], sys.argv[2:]


def get(url, **kw):
    return httpx.get(url, headers=UA, timeout=40, follow_redirects=True, **kw)


if cmd == "ia":
    r = get("https://archive.org/advancedsearch.php", params={"q": a[0], "fl[]": ["identifier", "title", "date"],
                                                              "rows": a[1] if len(a) > 1 else 50, "output": "json"})
    for d in r.json()["response"]["docs"]:
        print(d["identifier"], "|", str(d.get("date", ""))[:10], "|", str(d.get("title", ""))[:90])
elif cmd == "files":
    m = get(f"https://archive.org/metadata/{a[0]}").json()
    print(str(m.get("metadata", {}).get("description", ""))[:400], m.get("metadata", {}).get("licenseurl"))
    for f in m.get("files", []):
        if f["name"].lower().endswith((".mp4", ".webm", ".mov")):
            print(f["name"], f.get("length"), f.get("height"), int(f.get("size", 0)) // 1048576, "MB")
elif cmd == "commons":
    r = get("https://commons.wikimedia.org/w/api.php", params={
        "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": 40, "gsrsearch": a[0]
        + (" filetype:video" if "video" in a[1:] else " filetype:bitmap"), "prop": "imageinfo", "iiprop": "url|size|extmetadata"})
    for p in sorted((r.json().get("query") or {}).get("pages", {}).values(), key=lambda p: p["index"]):
        i = p["imageinfo"][0]
        print(p["title"][5:], "|", i.get("width"), "x", i.get("height"), "|", round(i.get("duration", 0)), "s |",
              i.get("extmetadata", {}).get("LicenseShortName", {}).get("value"), "|", i["url"])
elif cmd == "links":
    t = html.unescape(get(a[0]).text).replace("\\/", "/").replace("\\u002F", "/")
    rx = a[1] if len(a) > 1 else r"\.(?:mp4|webm|mov|m3u8)"
    for u in sorted(set(re.findall(r"https?://[^\s\"'<>\\]+" + rx + r"[^\s\"'<>\\]*", t))):
        print(u)
elif cmd == "text":
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(get(a[0]).text)))
    for m in list(re.finditer(a[1], t))[:12]:
        print("...", t[max(0, m.start() - 250):m.end() + 350], "\n")
elif cmd == "said":
    import soundfile
    from faster_whisper import WhisperModel
    s, e = float(a[1]), float(a[2])
    with tempfile.TemporaryDirectory() as d:
        w = Path(d) / "a.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(s), "-i", a[0], "-t", str(e - s), "-vn", "-ac", "1",
                        "-ar", "16000", str(w)], check=True)
        data, _ = soundfile.read(str(w), dtype="float32")
    model = WhisperModel("base.en" if "fast" in a else "small.en", device="cpu", compute_type="int8", cpu_threads=2)
    for g in model.transcribe(data, vad_filter=True, beam_size=1)[0]:
        print(f"{s + g.start:7.1f} {g.text.strip()}")
elif cmd == "pitch":  # pitch <url> <start> <end> [...]: median voice pitch of each part (who is speaking?)
    import numpy as np
    for s, e in zip(a[1::2], a[2::2]):
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", s, "-i", a[0], "-t", str(float(e) - float(s)), "-vn", "-ac", "1",
                              "-ar", "8000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
        x, got = np.frombuffer(raw, np.float32), []
        for k in range(0, len(x) - 400, 160):
            w = x[k:k + 400] - x[k:k + 400].mean()
            c = np.correlate(w, w, "full")[399:]
            if c[0] > 0.4 and c[27:115].max() > 0.5 * c[0]:
                got.append(8000 / (27 + int(c[27:115].argmax())))
        print(s, e, "median pitch", round(float(np.median(got))) if got else "?", "Hz from", len(got), "frames")
elif cmd == "cut":
    # cut <name> <url> <start> <end> <x%> [zoom] [y%] [--audio] [--wide]: 1080x1920 crop from the full-size source, centred on x, y
    sys.path.insert(0, str(Path(__file__).parent))
    import json
    import media
    SLUG = "google-gemini-christmas"
    pos = [x for x in a if not x.startswith("--")]
    name, url, s, e = pos[0], pos[1], float(pos[2]), float(pos[3])
    x, z, y = (float(pos[k]) if len(pos) > k else d for k, d in ((4, 50), (5, 1), (6, 50)))
    out = media.media_dir(SLUG) / f"{name}.mp4"
    crop = (f"crop=w=ih*9/16/{z}:h=ih/{z}:x='min(max(iw*{x / 100}-ow/2,0),iw-ow)':y='min(max(ih*{y / 100}-oh/2,0),ih-oh)',"
            "scale=1080:1920:flags=lanczos")
    vf = "scale=-2:1080" if "--wide" in a else crop
    slow = next((float(v[7:]) for v in a if v.startswith("--slow=")), 1)   # --slow=2: slow motion (short b-roll only)
    if slow != 1:
        vf += f",setpts={slow}*PTS,minterpolate=fps=30:mi_mode=blend"
    au = ["-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-16:TP=-1.5"] if "--audio" in a else ["-an"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(s), "-t", str(e - s), "-i", url, *au, "-vf", vf + ",fps=30",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    if "--audio" in a:
        from faster_whisper import WhisperModel
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out), "-vn", "-ac", "1", "-ar", "16000", f"{d}/a.wav"], check=True)
            pcm = media._pcm(Path(d) / "a.wav")
        segs = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=2).transcribe(pcm, word_timestamps=True)[0]
        words = [{"text": w.word.strip(), "startMs": round(w.start * 1000), "endMs": round(w.end * 1000)} for g in segs for w in g.words]
        out.with_suffix(".words.json").write_text(json.dumps(words, indent=1), encoding="utf-8")
        print("Said:", " ".join(f"{w['text']}[{w['startMs']}-{w['endMs']}]" for w in words))
    media._done(SLUG, out, "video", {"title": name, "source": url, "author": "Google" if "youtube-" in url else "", "license": "see source",
                                     "credit_needed": False})
elif cmd == "range":  # range <url> <start> <end> <step> <out>: 8 columns, one frame per step
    s, e, st = float(a[1]), float(a[2]), float(a[3])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(s), "-i", a[0], "-t", str(e - s), "-an", "-vf",
                    f"fps=1/{st},scale=240:-2,tile=8x{int((e - s) / st / 8 + 0.99)}", "-frames:v", "1", a[4]], check=True)
elif cmd == "level":  # level <clip>: loudness every 0.2 s, to see where the voice starts, pauses and ends
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"public/videos/google-gemini-christmas/media/{a[0]}.mp4", "-vn", "-ac", "1",
                          "-ar", "8000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    print(" ".join(f"{k / 8000:.1f}:{20 * np.log10(np.sqrt((x[k:k + 1600] ** 2).mean()) + 1e-6):.0f}" for k in range(0, len(x), 1600)))
elif cmd == "sheet":
    with tempfile.TemporaryDirectory() as d:
        rows = []
        for k, f in enumerate(x if "/" in x else f"public/videos/google-gemini-christmas/media/{x}.mp4" for x in a[1:]):
            n = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                     capture_output=True, text=True).stdout or 1)
            out = f"{d}/{k}.png"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-vf",
                            f"fps={6 / n},scale=300:170:force_original_aspect_ratio=decrease,pad=300:170:(ow-iw)/2:(oh-ih)/2,tile=6x1",
                            "-frames:v", "1", out], check=True)
            print(k, Path(f).name, round(n, 1), "s")
            rows.append(out)
        inp = [x for r in rows for x in ("-i", r)]
        flt = ["-filter_complex", f"vstack=inputs={len(rows)}"] if len(rows) > 1 else []
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inp, *flt, "-frames:v", "1", a[0]], check=True)
