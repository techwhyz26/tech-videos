"""Footage for grok-claude-lessons (all steps run several jobs at a time).

    python tools/footage_grok_claude_lessons.py look <key>:<a>:<b>:<step> ...   detailed contact sheets
    python tools/footage_grok_claude_lessons.py photos                          the Wikimedia photos in PHOTOS
    python tools/footage_grok_claude_lessons.py cut [name ...]                  the clips in CUTS
    python tools/footage_grok_claude_lessons.py strip                           every clip and photo on one sheet
    python tools/footage_grok_claude_lessons.py watch                           contact sheets of the finished video
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLUG = "grok-claude-lessons"
VID = ROOT / "public" / "videos" / SLUG
PEEK, MEDIA = VID / "peek", VID / "media"
sys.path.insert(0, str(ROOT / "tools"))
import media  # noqa: E402

N = "https://images-assets.nasa.gov/video/"
C = "https://upload.wikimedia.org/wikipedia/commons/"
PAD = "NHQ_2019_0302_SpaceX%20CEO%20Elon%20Musk%20and%20NASA%20Administrator%20Jim%20Bridenstine%20Tour%20Launch%20Pad%2039A"
SUIT = "KSC-20200530-MH-AJW02-0001-SpaceX_Demo-2_Suit_Up_Crew_Quarters_720"
URLS = {
    "deal": "https://archive.org/download/youtube-CSoXyDcUxEk/CSoXyDcUxEk.mp4",
    "pad": f"{N}{PAD}/{PAD}~orig.mp4",
    "suit": f"{N}{SUIT}/{SUIT}~orig.mp4",
    "corp": "https://iprsoftwaremedia.com/219/files/202605/271f1f90c048bea43e0a9bc2f775d6bf/nvidia-corporate-b-roll-2026.mp4",
    "dell": "https://archive.org/download/youtube-t2n-rwZSUV0/t2n-rwZSUV0.mp4",
}
# name: (file on Commons, licence, author)
PHOTOS = {
    "dario-a": ("d/d8/Dario_Amodei_at_TechCrunch_Disrupt_2023_02.jpg", "CC BY 2.0", "TechCrunch"),
    "dario-b": ("b/ba/Dario_Amodei_at_TechCrunch_Disrupt_2023_05.jpg", "CC BY 2.0", "TechCrunch"),
    "dario-c": ("1/1b/Dario_Amodei_at_TechCrunch_Disrupt_2023_07.jpg", "CC BY 2.0", "TechCrunch"),
    "anth-a": ("0/02/Secretary_of_State_Peter_Kyle_visits_Anthropic_in_San_Francisco._%2854098999333%29.jpg", "CC BY 2.0", "UK Government"),
    "anth-b": ("4/46/Secretary_of_State_Peter_Kyle_visits_Anthropic_in_San_Francisco._%2854099081629%29.jpg", "CC BY 2.0", "UK Government"),
    "spacex-door": ("8/86/Entrance_to_SpaceX_headquarters.jpg", "CC BY 2.0", "Steve Jurvetson"),
    "spacex-factory": ("7/79/The_SpaceX_Factory.jpg", "CC BY 2.0", "Steve Jurvetson"),
    "nyt": ("2/2f/New_York_Times_Building_%284488915494%29.jpg", "CC BY 2.0", "Wikimedia Commons"),
    "nyt-logo": ("0/01/New_York_Times_Building_-_New_York_Times_Logo_%2848193455772%29.jpg", "CC BY 2.0", "Wikimedia Commons"),
    "musk-rs": ("e/ed/Elon_Musk_Royal_Society.jpg", "CC BY-SA 4.0", "Duncan.Hull, The Royal Society"),
    "grok-logo": ("7/71/Logo_version_Grok_AI_%28xAI%29_2025.png", "Public domain", "xAI"),
}
# name: (source, start, seconds, centre x, centre y, height as share of the picture)
CUTS = {
    "musk-talk": ("pad", 101.8, 4.6, .33, .5, 1), "musk-hat": ("pad", 55.9, 4.2, .56, .5, 1), "musk-hands": ("pad", 54.5, 2.0, .43, .5, 1),
    "musk-selfie": ("pad", 41.5, 4.0, .42, .5, 1), "musk-back": ("pad", 47.2, 4.0, .40, .5, 1), "musk-dark": ("pad", 110.5, 4.6, .84, .5, 1),
    "hall": ("corp", 124, 4, .5, .5, 1), "racks-gold": ("corp", 131, 4, .5, .5, 1), "techs": ("corp", 141, 4, .5, .5, 1),
    "cables": ("corp", 180, 4, .5, .5, 1), "cables2": ("corp", 201, 3.6, .5, .5, 1), "drives": ("corp", 190.5, 3.6, .5, .5, 1),
    "chip": ("corp", 360, 3.6, .5, .5, 1), "console": ("corp", 160.5, 3.6, .8, .5, 1),
    "leds": ("dell", 4.6, 2.6, .35, .5, 1), "blades": ("dell", 41, 3.6, .3, .5, 1), "slots": ("dell", 19, 4, .5, .5, 1),
}


LIFT = {"musk-talk": 2.1, "musk-dark": 1.5, "hall": 2.8, "leds": 1.8, "cables": 1.8, "slots": 1.7, "drives": 1.5, "console": 1.5, "techs": 1.5,
        "racks-gold": 1.3, "musk-back": 1.3}   # the case look darkens every clip: lift the dark ones


def run(cmd: list, timeout: int = 110) -> str:
    try:
        r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, timeout=timeout)
        return (r.stdout + r.stderr[-300:]).strip()
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def pool(fn, items, n: int = 3) -> None:
    with ThreadPoolExecutor(n) as ex:
        for line in ex.map(fn, items):
            print(line, flush=True)


def look(*specs: str) -> None:
    PEEK.mkdir(parents=True, exist_ok=True)

    def one(s: str) -> str:
        k, a, b, st = s.split(":")
        out = PEEK / f"look-{k}-{a}.png"
        n = int((float(b) - float(a)) / float(st)) + 1
        size = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", URLS[k]])
        msg = run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", URLS[k], "-t", float(b) - float(a), "-an", "-vf",
                   f"fps=1/{st},scale=300:-2,tile=6x{-(-n // 6)}", "-frames:v", "1", out])
        return f"{out} {size} {msg}"
    pool(one, specs)


def photos() -> None:
    import time
    from urllib.parse import unquote
    import httpx
    media.media_dir(SLUG)
    for n, (path, lic, author) in PHOTOS.items():   # one at a time: Commons asks clients not to send parallel requests
        out = MEDIA / f"{n}{'.png' if path.endswith('.png') else '.jpg'}"
        if not out.exists():
            i = httpx.get(media.COMMONS, headers=media.UA, timeout=40, params={
                "action": "query", "format": "json", "titles": "File:" + unquote(path.split("/")[-1]), "prop": "imageinfo", "iiprop": "url", "iiurlwidth": 1920})
            page = next(iter(i.json()["query"]["pages"].values()))
            info = page.get("imageinfo", [{}])[0]
            link = info.get("thumburl") or info.get("url")
            if not link or not media._download(link, out):
                print(n, "failed", link)
                time.sleep(5)
                continue
            time.sleep(1)
        media._record(SLUG, {"title": n, "source": C + path, "author": author, "license": lic, "credit_needed": lic != "Public domain",
                             "file": f"videos/{SLUG}/media/{out.name}", "kind": "photo"})
        print(n, "ok")


def credits() -> None:
    """Ask Commons for the real author and licence of every photo, so the caption credits the right person."""
    import re
    from urllib.parse import unquote
    import httpx
    titles = {"File:" + unquote(p.split("/")[-1]).replace("_", " "): n for n, (p, _, _) in PHOTOS.items()}
    r = httpx.get(media.COMMONS, headers=media.UA, timeout=40, params={
        "action": "query", "format": "json", "titles": "|".join(titles), "prop": "imageinfo", "iiprop": "url|extmetadata"})
    items = json.loads((VID / "media.json").read_text(encoding="utf-8"))
    for p in r.json()["query"]["pages"].values():
        meta = p["imageinfo"][0]["extmetadata"]
        author = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "")).strip()
        lic = meta["LicenseShortName"]["value"]
        for i in items:
            stem = Path(i["file"]).stem
            if stem == titles.get(p["title"]) or (stem == "cover" and titles.get(p["title"]) == "musk-rs"):
                i.update(author=author[:80], license=lic, credit_needed="public domain" not in lic.lower(), source=p["imageinfo"][0]["descriptionurl"])
                print(stem, "|", author, "|", lic)
    (VID / "media.json").write_text(json.dumps(items, indent=1, ensure_ascii=False), encoding="utf-8")


def cut(*names: str) -> None:
    media.media_dir(SLUG)

    def one(n: str) -> str:
        key, a, d, cx, cy, h = CUTS[n]
        vf = (f"crop=w='ih*{h}*9/16':h='ih*{h}':x='max(0,min(iw-ow,iw*{cx}-ow/2))':y='max(0,min(ih-oh,ih*{cy}-oh/2))',"
              "scale=1080:1920:flags=lanczos,setsar=1" + (f",eq=gamma={LIFT[n]}" if n in LIFT else ""))
        return f"{n}: " + (run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", URLS[key], "-t", d, "-an", "-vf", vf, "-r", "30", "-c:v", "libx264",
                                "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", MEDIA / f"{n}.mp4"]) or "ok")
    pool(one, list(names) or [n for n in CUTS if not (MEDIA / f"{n}.mp4").exists()])
    for n, c in CUTS.items():
        media._record(SLUG, {"title": n, "source": URLS[c[0]], "author": "", "license": "see source", "credit_needed": False,
"file": f"videos/{SLUG}/media/{n}.mp4", "kind": "video"})


def bite() -> None:
    """Musk at the DealBook Summit (2023). The programme showed the interviewer for the first words, so a silent moment of Musk
    from the same talk covers those; the news banner is cropped away and the picture stands on a dark blurred copy of itself."""
    out = MEDIA / "bite-lie.mp4"
    panel = "crop=w='ih*0.7*1080/954':h='ih*0.70':x='iw*0.46-ow/2':y=0,scale=1080:954:flags=lanczos,setsar=1,fps=30,setpts=PTS-STARTPTS"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", 111.4, "-t", 1.32, "-i", URLS["deal"], "-ss", 38.74, "-t", 1.56, "-i", URLS["deal"],
               "-ss", 37.42, "-t", 2.88, "-i", URLS["deal"], "-filter_complex",
               f"[0:v]{panel}[a];[1:v]{panel}[b];[a][b]concat=n=2:v=1,split[p][q];[q]scale=1080:1920,boxblur=40:3,eq=brightness=-0.22[bg];"
               "[bg][p]overlay=0:470,setsar=1,format=yuv420p[v];[2:a]loudnorm=I=-16:TP=-1.5,afade=t=out:st=2.75:d=0.12[s]",
               "-map", "[v]", "-map", "[s]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
               "-movflags", "+faststart", out]) or "ok")
    words = [w for w in json.loads((MEDIA / "raw-lie.words.json").read_text()) if 3000 <= w["startMs"] < 6000]
    for w in words:   # raw-lie starts at 34.5 s, the bite at 37.42 s
        w.update(startMs=w["startMs"] - 2920, endMs=w["endMs"] - 2920)
    (MEDIA / "bite-lie.words.json").write_text(json.dumps(words, indent=1))
    media._record(SLUG, {"title": "bite-lie", "source": URLS["deal"], "author": "", "license": "news clip (short excerpt)", "credit_needed": False,
                         "file": f"videos/{SLUG}/media/bite-lie.mp4", "kind": "video"})


def cover() -> None:
    """The portrait lower in the frame, its plain background continued upwards, so the headline never covers the face."""
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / "musk-rs.jpg", "-filter_complex",
               "scale=1080:-2,crop=1080:1220:0:60,setsar=1,split[a][b];[a]crop=1080:20:0:0,scale=1080:700,boxblur=14:2[c];[c][b]vstack", "-frames:v", "1", "-q:v", "2",
               MEDIA / "cover.jpg"]) or "ok")
    items = json.loads((VID / "media.json").read_text(encoding="utf-8"))
    src = next(i for i in items if i["file"].endswith("musk-rs.jpg"))
    media._record(SLUG, {**src, "title": "cover", "file": f"videos/{SLUG}/media/cover.jpg"})


def strip() -> None:
    files = sorted(f for f in MEDIA.iterdir() if f.suffix in (".mp4", ".jpg", ".png"))

    def grab(kv) -> str:
        k, v = kv
        vf = "scale=200:300:force_original_aspect_ratio=decrease,pad=200:300:(ow-iw)/2:(oh-ih)/2"
        if v.suffix == ".mp4":
            d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]) or 1)
            vf = f"fps=3/{d:.3f},{vf},tile=3x1"
        else:
            d, vf = 0, f"{vf},pad=600:300"
        msg = run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-vf", f"{vf},pad=610:310:5:5:gray,format=rgb24", "-frames:v", "1", PEEK / f"t-{k:03d}.png"])
        return f"{k} {v.name} {d:.1f}s {msg}"
    pool(grab, enumerate(files))
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", PEEK / "t-%03d.png", "-vf", f"tile=3x{-(-len(files) // 3)}", "-frames:v", "1", PEEK / "strip.png"]), PEEK / "strip.png")


def watch() -> None:
    video, out = ROOT / "output" / f"{SLUG}.mp4", PEEK
    d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]))

    def sheet(k: int) -> str:
        f = out / f"watch-{k}.png"
        return f"{f} from {k * 16}s " + run(["ffmpeg", "-y", "-loglevel", "error", "-ss", k * 16, "-i", video, "-t", 16, "-vf",
                                              "fps=1.5,scale=234:-2,tile=8x3", "-frames:v", "1", f])
    pool(sheet, range(int(d // 16) + 1))
    print(f"{d:.2f}s", run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-sseof", "-0.12", "-i", video, "-filter_complex",
                            "[0:v]trim=end_frame=1,scale=540:-2[a];[1:v]trim=end_frame=1,scale=540:-2[b];[a][b]hstack", "-frames:v", "1", out / "loop.png"]))


if __name__ == "__main__":
    {"credits": credits, "look": look, "photos": photos, "cut": cut, "bite": bite, "cover": cover, "strip": strip, "watch": watch}[sys.argv[1]](*sys.argv[2:])
