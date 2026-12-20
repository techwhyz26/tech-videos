"""Long-form cartoon story videos (16:9, 10-20 minutes). See docs/longform-style.md.

A story lives in public/stories/<slug>/:
  story.json      the script, cast and shots (written by agy or Claude)
  bg/<name>.svg   background drawings: inner SVG markup of a 1920x1080 picture (SMIL animation allowed)
  audio/          made here: one voice file per line (cached, so rebuilding only voices changed lines)
  render.json     made here: every shot timed in frames and every drawing inlined, for Remotion

story.json:
{
  "title": "...", "narrator": "am_michael",
  "cast": {"jensen": {"name": "Jensen Huang", "voice": "am_fenrir", "look": {"hair": "side", "glasses": true, "outfit": "leather"}}},
  "shots": [
    {"kind": "scene", "bg": "diner", "camera": {"from": [1, 960, 540], "to": [1.15, 900, 500]},
     "chars": [{"id": "jensen", "x": 760, "y": 960, "pose": "idle", "face": "neutral"}],
     "overlay": "optional inline svg drawn over the characters",
     "lines": [{"who": "narrator", "text": "..."},
               {"who": "jensen", "text": "...", "set": {"jensen": {"pose": "point", "face": "determined"}}}],
     "sfx": [{"name": "whoosh", "line": 0}]},
    {"kind": "card", "text": "Two Years Building the Wrong Chip"},
    {"kind": "number", "label": "REVENUE PER HOUR", "value": 20000000, "prefix": "$", "lines": [...]},
    {"kind": "headline", "paper": "The Wall Street Journal", "date": "October 2025", "text": "...", "lines": [...]}
  ]
}

Commands (from the project root):
  python tools/story.py voice  <slug>      voice every line and write render.json
  python tools/story.py render <slug>      voice (if needed) and render output/stories/<slug>.mp4
  python tools/story.py still  <slug> <s>  render one frame at second s to output/stories/<slug>-<s>.png
  python tools/story.py logo <name> "<search>"   fetch a company logo from Wikimedia Commons into
                                           public/logos/<name>.svg|png (use it as "logos": ["<name>"])
  python tools/story.py package <slug>     after render: YouTube description with chapters and sources
                                           (story.json "description", output/stories/<slug>.txt) and the
                                           1280x720 thumbnail output/stories/<slug>.jpg

Packaging fields in story.json:
  "caption": "hook line\n\n1-2 sentences with the key facts and names\n\nA question for the comments\n\n#tags"
  "thumbnail": {"at": 30, "top": "ONE FILE", "bottom": "BROKE THE WORLD"}   frame second + two text lines
               or {"image": "thumb.jpg"}: a hand-made 16:9 cover in the story folder
  a card becomes a YouTube chapter when its text starts with "Chapter" (its "sub" is the name) or it has
  "chapter": "<name>"
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
FPS = 30
GAP = {"narrator": 0.10, "dialogue": 0.14}   # pause after a line (seconds): tight, like the examples
TAIL = 0.25                                   # extra hold at the end of each shot
MIN_DUR = {"card": 2.2, "number": 2.6, "headline": 2.8, "scene": 1.6, "logos": 2.4, "quote": 3.2, "diagram": 3.0}
# number shots without a "style" take the next one in this order, so two in a row never look the same
NUMBER_STYLES = ["odometer", "gauge", "coins", "bars", "stamp"]
MUSIC = {"src": "sfx/story_music.mp3", "volume": 0.06}   # quiet bed: the voice must always be clear
AMB_VOLUME = 0.10   # room sound under a scene ("amb": "restaurant" -> public/sfx/amb_restaurant.mp3)
# voices are simple, soft and clear: natural pitch and pace, no muffling, gentle compression.
# Every line goes through the same chain so all voices sit in one room.
RATE = "+0%"
WARM = "highpass=f=70,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2:attack=10:release=150:makeup=2dB"
TRIM = "silenceremove=start_periods=1:start_threshold=-48dB,areverse,silenceremove=start_periods=1:start_threshold=-48dB,areverse"


def folder(slug: str) -> Path:
    return ROOT / "public" / "stories" / slug


def _speak(text: str, voice: str, out: Path) -> None:
    """Kokoro voices (am_*, bm_*, af_*, bf_*) run locally; anything with a dash is a Microsoft Edge voice."""
    import tempfile
    raw = Path(tempfile.gettempdir()) / (out.stem + ".tmp.mp3")   # outside public/, so a render never sees it
    if "-" in voice:
        import edge_tts
        name, _, pitch = voice.partition("|")          # "en-US-GuyNeural|-6Hz" shifts the pitch
        for attempt in range(4):   # the free service sometimes drops a request: try again
            try:
                asyncio.run(edge_tts.Communicate(text, name, rate=RATE, pitch=pitch or "+0Hz").save(str(raw)))
                break
            except edge_tts.exceptions.NoAudioReceived:
                if attempt == 3:
                    raise
                import time; time.sleep(3 + attempt * 5)
    else:
        from pipeline.voice import _kokoro_speak
        _kokoro_speak(text, raw, voice, 1.05)
    # no dead air at either end of a line
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", TRIM + "," + WARM, "-b:a", "160k", str(out)], check=True)
    raw.unlink()


def _seconds(path: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def voice(slug: str) -> dict:
    base = folder(slug)
    story = json.loads((base / "story.json").read_text(encoding="utf-8"))
    cast = story.get("cast", {})
    narrator = story.get("narrator", "am_michael")
    (base / "audio").mkdir(exist_ok=True)
    shots, t, made, amb = [], 0, 0, []
    for si, s in enumerate(story["shots"]):
        kind = s.get("kind", "scene")
        lines, at = [], 0.0
        for li, l in enumerate(s.get("lines", [])):
            who = l["who"]
            v = narrator if who == "narrator" else cast.get(who, {}).get("voice", narrator)
            key = hashlib.sha1(f"v5|{v}|{l['text']}".encode()).hexdigest()[:12]
            out = base / "audio" / f"{key}.mp3"
            if not out.exists():
                _speak(l["text"], v, out)
                made += 1
            sec = _seconds(out)
            line = {"who": who, "text": l["text"], "start": round(at * FPS), "dur": round(sec * FPS),
                    "audio": f"stories/{slug}/audio/{key}.mp3"}
            if l.get("set"):
                line["set"] = l["set"]
            lines.append(line)
            at += sec + GAP["narrator" if who == "narrator" else "dialogue"]
        dur = max(at + TAIL, MIN_DUR.get(kind, 1.6), s.get("min", 0))
        shot = {k: v for k, v in s.items() if k not in ("lines", "bg", "overlay", "chars", "sfx", "min", "amb", "logos", "logo")}
        if kind == "number" and not s.get("style"):
            shot["style"] = NUMBER_STYLES[sum(1 for x in shots if x["kind"] == "number") % len(NUMBER_STYLES)]
        shot.update({"kind": kind, "start": t, "dur": round(dur * FPS), "lines": lines})
        if s.get("bg"):
            svg = base / "bg" / f"{s['bg']}.svg"
            shot["bg"] = svg.read_text(encoding="utf-8") if svg.exists() else s["bg"]
        if s.get("overlay"):
            ov = base / "bg" / f"{s['overlay']}.svg"
            shot["overlay"] = ov.read_text(encoding="utf-8") if ov.exists() else s["overlay"]
        if s.get("logos"):     # names -> file paths, in scenes ({"name", "x", "y", "w"}) and logo/quote shots
            shot["logos"] = [{**l, "src": _logo_path(l["name"])} if isinstance(l, dict) else {"name": l, "src": _logo_path(l)}
                             for l in s["logos"]]
        if s.get("logo"):
            shot["logo"] = _logo_path(s["logo"])
        if s.get("chars"):
            shot["chars"] = [{**c, "look": {**cast.get(c["id"], {}).get("look", {}), **c.get("look", {})}}
                             for c in s["chars"]]
        sfx = []
        for x in s.get("sfx", []):
            at_f = lines[x["line"]]["start"] if "line" in x and x["line"] < len(lines) else round(x.get("at", 0) * FPS)
            sfx.append({"name": x["name"], "at": at_f, "volume": x.get("volume", 0.25)})
        if kind == "card" and not any(x["name"] == "whoosh" for x in sfx):
            sfx.append({"name": "whoosh", "at": 0, "volume": 0.18})
        if sfx:
            shot["sfx"] = sfx
        shots.append(shot)
        if s.get("amb"):   # neighbouring shots in the same place share one continuous room sound
            if amb and amb[-1]["name"] == s["amb"] and amb[-1]["start"] + amb[-1]["dur"] == t:
                amb[-1]["dur"] += shot["dur"]
            else:
                amb.append({"name": s["amb"], "start": t, "dur": shot["dur"]})
        t += shot["dur"]
    props = {"title": story.get("title", slug), "fps": FPS, "frames": t, "shots": shots,
             "ambience": [{"src": f"sfx/amb_{a['name']}.mp3", "start": a["start"], "dur": a["dur"],
                           "volume": AMB_VOLUME, "frames": 30 * FPS} for a in amb]}
    music = ROOT / "public" / MUSIC["src"]
    if music.exists():
        props["music"] = {**MUSIC, "frames": int(_seconds(music) * FPS)}
    (base / "render.json").write_text(json.dumps(props), encoding="utf-8")
    words = sum(len(l["text"].split()) for s in story["shots"] for l in s.get("lines", []))
    print(f"{len(shots)} shots, {words} words, {t / FPS / 60:.1f} min ({made} lines newly voiced)")
    return props


def render(slug: str) -> Path:
    voice(slug)
    out = ROOT / "output" / "stories" / f"{slug}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    raw = out.with_suffix(".raw.mp4")
    subprocess.run(["npx", "remotion", "render", "src/index.ts", "Story", str(raw),
                    f"--props={folder(slug) / 'render.json'}", "--concurrency=4", "--log=error"],
                   cwd=ROOT, check=True, shell=sys.platform == "win32")
    # YouTube plays long videos at about -14 LUFS; bring the mix there without touching the picture
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-c:v", "copy", "-af",
                    "loudnorm=I=-15:TP=-1.5:LRA=9,alimiter=limit=0.9:level=false", "-c:a", "aac", "-b:a", "192k", str(out)], check=True)
    raw.unlink()
    print(f"Rendered {out}")
    return out


def still(slug: str, sec: float) -> Path:
    if not (folder(slug) / "render.json").exists():
        voice(slug)
    out = ROOT / "output" / "stories" / f"{slug}-{sec:g}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "Story", str(out), f"--frame={int(sec * FPS)}",
                    f"--props={folder(slug) / 'render.json'}", "--log=error"], cwd=ROOT, check=True,
                   shell=sys.platform == "win32")
    print(out)
    return out


def _clock(sec: float) -> str:
    sec = int(sec)
    return f"{sec // 3600}:{sec // 60 % 60:02d}:{sec % 60:02d}" if sec >= 3600 else f"{sec // 60}:{sec % 60:02d}"


def package(slug: str) -> Path:
    """YouTube description (caption + chapters + sources) and the thumbnail, from the rendered timing."""
    base = folder(slug)
    story = json.loads((base / "story.json").read_text(encoding="utf-8"))
    props = json.loads((base / "render.json").read_text(encoding="utf-8"))
    chapters = [(0.0, "Intro")]
    for raw, shot in zip(story["shots"], props["shots"]):
        if raw.get("kind") != "card":
            continue
        name = raw.get("chapter") or (raw.get("sub") if str(raw.get("text", "")).startswith("Chapter") else None)
        if name:
            chapters.append((shot["start"] / FPS, name))
    chapters = [c for i, c in enumerate(chapters) if i == 0 or c[0] - chapters[i - 1][0] >= 10]
    text = story.get("caption", story["title"]).strip()
    tags = [l for l in text.splitlines() if l.strip().startswith("#")]
    body = "\n".join(l for l in text.splitlines() if l not in tags).strip()
    if len(chapters) >= 3:   # YouTube shows chapters only with three or more
        body += "\n\nChapters\n" + "\n".join(f"{_clock(t)} {n}" for t, n in chapters)
    if story.get("sources"):
        body += "\n\nSources\n" + "\n".join(f"- {x}" for x in story["sources"])
    body += "\n\nCharacters are cartoons. Real people's lines are dramatised from their public statements."
    if tags:
        body += "\n\n" + " ".join(tags)
    story["description"] = body
    story["minutes"] = round(props["frames"] / FPS / 60, 1)
    (base / "story.json").write_text(json.dumps(story, indent=2, ensure_ascii=False), encoding="utf-8")
    out = ROOT / "output" / "stories" / f"{slug}.txt"
    out.write_text(f"{story['title']}\n\n{body}", encoding="utf-8")

    th = story.get("thumbnail", {})
    jpg = out.with_suffix(".jpg")
    if th.get("image"):   # a hand-made cover (e.g. a logo collage) in the story folder: use it as it is
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(base / th["image"]), "-vf", "scale=1280:720",
                        "-q:v", "2", str(jpg)], check=True)
        print(f"Description: {out}\nThumbnail: {jpg}")
        return out
    frame = still(slug, int(th.get("at", 10)))
    import tempfile
    tmp = Path(tempfile.gettempdir())
    vf = ["scale=1280:720"]
    for i, (key, color) in enumerate((("top", "white"), ("bottom", "#ffd23f"))):
        if th.get(key):
            f = tmp / f"{slug}-thumb-{key}.txt"
            f.write_text(th[key].upper(), encoding="utf-8")
            vf.append(f"drawtext=fontfile='C\\:/Windows/Fonts/impact.ttf':textfile='{f.as_posix().replace(':', chr(92) + ':')}'"
                      f":fontsize=112:fontcolor={color}:borderw=10:bordercolor=black:x=48:y={40 + i * 124}")
    jpg = out.with_suffix(".jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(frame), "-vf", ",".join(vf), "-q:v", "3", str(jpg)], check=True)
    print(f"Description: {out}\nThumbnail: {jpg}")
    return out


def logo(name: str, search: str) -> Path:
    """Download the best-matching logo file (SVG first) from Wikimedia Commons."""
    import httpx
    api = "https://commons.wikimedia.org/w/api.php"
    head = {"User-Agent": "DocShortsMediaFetcher/1.0 (https://www.mediawiki.org/wiki/API:Etiquette) python-httpx/0.28"}
    dest = ROOT / "public" / "logos"
    dest.mkdir(parents=True, exist_ok=True)
    queries = () if search.startswith("File:") else (f"{search} logo filetype:svg", f"intitle:{search} logo", search)
    titles = [search] if search.startswith("File:") else []
    for q in queries:
        for wait in (0, 3, 8, 15):   # Commons search is sometimes "too busy": wait and ask again
            import time
            time.sleep(wait)
            r = httpx.get(api, params={"action": "query", "format": "json", "list": "search", "srnamespace": 6,
                                       "srsearch": q, "srlimit": 8}, headers=head, timeout=30).json()
            if "error" not in r:
                break
        titles = [h["title"] for h in r.get("query", {}).get("search", [])
                  if h["title"].lower().endswith((".svg", ".png"))]
        if titles:
            break
    if not titles:
        raise SystemExit(f"No logo found for {search!r}: pass an exact Commons title, e.g. \"File:Example logo.svg\"")
    for t in titles:
        info = httpx.get(api, params={"action": "query", "format": "json", "titles": t, "prop": "imageinfo",
                                      "iiprop": "url"}, headers=head, timeout=30).json()
        page = next(iter(info["query"]["pages"].values()))
        if "imageinfo" not in page:
            continue
        url = page["imageinfo"][0]["url"]
        data = httpx.get(url, headers=head, timeout=60, follow_redirects=True)
        if data.status_code == 200 and data.content:
            from urllib.parse import urlparse
            out = dest / f"{name}{Path(urlparse(url).path).suffix.lower()}"
            for old in dest.glob(f"{name}.*"):
                old.unlink()
            out.write_bytes(data.content)
            print(f"{out}  <-  {t}\n(other matches: {', '.join(x for x in titles if x != t)[:300]})")
            return out
    raise SystemExit(f"Could not download a logo for {search!r}")


def _logo_path(name: str) -> str:
    for ext in (".svg", ".png", ".jpg"):
        if (ROOT / "public" / "logos" / f"{name}{ext}").exists():
            return f"logos/{name}{ext}"
    raise SystemExit(f"Logo {name!r} missing: run  python tools/story.py logo {name} \"<company>\"")


if __name__ == "__main__":
    cmd, slug = sys.argv[1], sys.argv[2]
    if cmd == "logo":
        logo(slug, sys.argv[3] if len(sys.argv) > 3 else slug)
        raise SystemExit
    {"voice": lambda: voice(slug), "render": lambda: render(slug),
     "still": lambda: still(slug, float(sys.argv[3])), "package": lambda: package(slug)}[cmd]()
