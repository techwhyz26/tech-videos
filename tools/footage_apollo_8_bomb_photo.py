"""Footage for apollo-8-bomb-photo: cuts the clips (4 at a time) and makes one check sheet.

    python tools/footage_apollo_8_bomb_photo.py clips    cut every clip that is missing
    python tools/footage_apollo_8_bomb_photo.py sheet    first / middle / last frame of every clip
    python tools/footage_apollo_8_bomb_photo.py photo    push-in clip and before/after stills from the real photo
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLUG = "apollo-8-bomb-photo"
VID = ROOT / "public" / "videos" / SLUG
MEDIA = VID / "media"
IA = "https://archive.org/download/"
TLI = IA + "Apollo8GoForTli/Apollo8GoForTli.mp4"
HOME = IA + "apollo8homemovies/apollo8homemovies.mp4"
REM = IA + "nasa_tv-NASA_Remembers_Apollo_8_Astronaut_Bill_Anders/NASA_Remembers_Apollo_8_Astronaut_Bill_Anders.mp4"
PRES = IA + "59244NASAPresentationMosWA/59244+NASA+Presentation_mos_WA.mp4"
_E = "Earthrise%20-%20A%20Conversation%20with%20Apollo%208%20Astronaut%20Bill%20Anders%20(Official%20NASA%20Video)"
CONV = f"https://images-assets.nasa.gov/video/{_E}/{_E}~large.mp4"
HARLEM = IA + "youtube-TiKBI_Zg0J8/Operation_Dominic_-_Harlem_108507-TiKBI_Zg0J8.mp4"
LOP = IA + "45_20261108_202611/揭秘罗布泊45次核试验的详细类型、时间和地点坐标.ia.mp4"
CLAUDE = IA + "twitter-2045156267690213649/2045155754038935553.mp4"

CLIPS = [
    (LOP, 82, 91, "lop-nur-1967"), (LOP, 62, 71, "lop-nur-map"),
    (HARLEM, 2, 8, "harlem-flash"), (HARLEM, 60, 65, "harlem-late"),
    (TLI, 26, 32, "launch-pad"), (TLI, 161, 166, "control-wide"), (TLI, 242, 248, "earth-far"),
    (TLI, 430, 436, "cabin-crew"), (TLI, 726, 732, "earth-half"), (TLI, 1025, 1031, "reentry"),
    (TLI, 1132, 1138, "control-flags"),
    (HOME, 21, 25, "homemovies-card"), (HOME, 98.5, 102.5, "anders-cabin"),
    (HOME, 119, 123, "crew-wave"), (HOME, 123, 127, "crew-patch"),
    (REM, 14, 19, "anders-suitup"), (REM, 19, 23.5, "anders-helmet"), (REM, 172, 179.5, "anders-nrc"),
    (REM, 100, 104, "earthrise-photo"),
    (PRES, 2063, 2069, "splash-raft"), (PRES, 2116, 2122, "crew-carrier"), (PRES, 1616, 1622, "saturn-launch"),
    (CONV, 39, 44, "earth-window"), (CONV, 184, 190, "cabin-hose"), (CONV, 208, 214, "anders-hands"),
    (CLAUDE, 0, 40, "claude-probe"),
]


def run(args: list, limit: int = 100) -> str:
    try:
        r = subprocess.run([str(a) for a in args], capture_output=True, text=True, timeout=limit)
        return (r.stdout + r.stderr).strip()[-300:]
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def cut(c: tuple) -> str:
    url, a, b, name = c
    if (MEDIA / f"{name}.mp4").exists():
        return f"{name}: have it"
    return f"{name}: " + run([sys.executable, ROOT / "tools" / "media.py", "clip", SLUG, url, a, b, name], 75)


def clips() -> None:
    # media.py rewrites media.json without a lock, so the credits are re-recorded one by one afterwards.
    with ThreadPoolExecutor(4) as ex:
        for line in ex.map(cut, CLIPS):
            print(line)
    sys.path.insert(0, str(ROOT / "tools"))
    import media
    for url, _, _, name in CLIPS:
        f = MEDIA / f"{name}.mp4"
        if f.exists():
            media._record(SLUG, {"title": name, "source": url, "author": "", "license": "see source",
                                 "credit_needed": False, "file": f"videos/{SLUG}/media/{f.name}", "kind": "video"})


def _font(size: int):
    from PIL import ImageFont
    return ImageFont.load_default(size)


def sheet() -> None:
    from PIL import Image, ImageDraw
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
    cols, cw, ch = 2, 830, 175
    im = Image.new("RGB", (cols * cw, ch * ((len(vids) + cols - 1) // cols)), "#222")
    d = ImageDraw.Draw(im)
    for i, (v, ps) in enumerate(zip(vids, rows)):
        x, y = (i % cols) * cw, (i // cols) * ch
        d.text((x + 4, y + 2), v.stem, fill="yellow", font=_font(18))
        for k, p in enumerate(ps):
            if p.exists():
                im.paste(Image.open(p), (x + 4 + k * 272, y + 24))
                p.unlink()
    im.save(tmp / "clips.png")
    print(tmp / "clips.png")


def photo() -> None:
    """The real frame AS08-16-2650, moving in on the flash; and the three frames side by side."""
    from PIL import Image, ImageDraw
    src = Image.open(MEDIA / "earth-2650.jpg").convert("RGB")
    w, h = src.size
    dot = (w * 594 / 1182, h * 184 / 2000)
    pad = 700
    big = Image.new("RGB", (w + 2 * pad, h + 2 * pad), "black")
    big.paste(src, (pad, pad))
    dx, dy = dot[0] + pad, dot[1] + pad

    def movie(name: str, w0: float, w1: float, secs: float, ring: bool) -> None:
        n = int(secs * 30)
        out = MEDIA / f"{name}.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920",
                              "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                              "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
        for i in range(n):
            cw = w0 * (w1 / w0) ** (i / (n - 1))
            c = cw * 16 / 9
            x, y = dx - cw / 2, dy - c * 0.27
            fr = big.resize((1080, 1920), Image.BICUBIC, box=(x, y, x + cw, y + c))
            if ring:
                d = ImageDraw.Draw(fr)
                r = 95 + 10 * abs((i % 30) / 15 - 1) + 35 * (w0 / cw - 1)
                d.ellipse((540 - r, 518 - r, 540 + r, 518 + r), outline=(255, 70, 60), width=9)
            p.stdin.write(fr.tobytes())
        p.stdin.close()
        p.wait()

    movie("flash-push", 640, 430, 6, True)
    movie("earth-push", 1230, 700, 5, False)
    ims = [Image.open(MEDIA / f"flash-265{k}.jpg").convert("RGB") for k in range(3)]
    for k in range(3):
        st = Image.new("RGB", (1080, 1920), "black")
        for j in range(k + 1):
            a = ims[j]
            ch = 600
            cw = 1080 * a.height / 600
            box = ((a.width - cw) / 2, 0, (a.width + cw) / 2, a.height) if cw <= a.width else (0, 0, a.width, a.width * 600 / 1080)
            st.paste(a.resize((1080, ch), Image.BICUBIC, box=box), (0, 40 + j * 620))
            ImageDraw.Draw(st).text((110, 40 + j * 620 + 90), f"FRAME {j + 1}", fill="white", font=_font(54),
                                    stroke_width=4, stroke_fill="black")
        st.save(MEDIA / f"frames-{k + 1}.jpg", quality=92)


{"clips": clips, "sheet": sheet, "photo": photo}[sys.argv[1]]()
