"""Footage for amazon-altman-movie: the film's trailers, AP's premiere interviews, the Senate hearing, OpenAI's launch.

    python tools/footage_amazon_altman_movie.py fine <source> <start> <seconds> <step>   timed contact sheet of a stretch
    python tools/footage_amazon_altman_movie.py clips      cut every clip in CLIPS that is missing
    python tools/footage_amazon_altman_movie.py sheet      first / middle / last frame of every clip
    python tools/footage_amazon_altman_movie.py watch <from> <to> <step>   sheet of the finished video
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLUG = "amazon-altman-movie"
VID = ROOT / "public" / "videos" / SLUG
MEDIA = VID / "media"
PEEK = VID / "peek"
A = "https://archive.org/download/"
SRC = {
    "teaser": A + "youtube-_Wv9oLUe740/_Wv9oLUe740.mp4",
    "trailer": A + "youtube-AbsMT4x3hBs/AbsMT4x3hBs.mp4",
    "ap": A + "youtube-o9aNvbQ0i5Y/o9aNvbQ0i5Y.mp4",
    "senate": "https://www-senate-gov-media-srs.akamaized.net/hls/live/2036788/judiciary/judiciary051623/master.m3u8",
    "gpt5": A + "youtube-SXCfs7mitPo/SXCfs7mitPo.mp4",
    "boxes": A + "twitter-1305577051957723136/1305577051957723136.mp4",
    "voa": str(MEDIA / "voa-tour-of-amazon-4b587f83-6aef-4829-a1.mp4"),
}
CLIPS: list = [
    ("trailer", 85, 89.5, "film-argue"), ("trailer", 50.8, 53, "film-cheer"), ("trailer", 6, 8.9, "film-dinner"),
    ("trailer", 28.9, 30.9, "film-hike"), ("trailer", 53, 54.9, "film-face"), ("trailer", 72, 75.8, "film-laptop"),
    ("trailer", 61.9, 63.9, "film-hands"), ("teaser", 4.5, 9.5, "film-car"), ("teaser", 10.5, 13.8, "film-walk"),
    ("teaser", 64.3, 66.2, "film-grin"), ("teaser", 23, 25.4, "film-house"),
    ("ap", 5, 9, "ap-group"), ("ap", 20, 23, "ap-garfield"), ("ap", 169, 173, "ap-garfield-down"),
    ("senate", 7118.1, 7120.8, "senate-altman"),
    ("boxes", 55, 59, "boxes-belt"), ("boxes", 27, 31, "boxes-warehouse"),
    ("trailer", 94.95, 97.7, "bite-bunker", "--audio"), ("ap", 142.85, 148.4, "bite-garfield-fear", "--audio"),
]


def run(args: list, limit: int = 110) -> str:
    try:
        r = subprocess.run([str(a) for a in args], capture_output=True, text=True, timeout=limit)
        return (r.stdout + r.stderr).strip()[-400:]
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def fine(src: str, start: str, secs: str, step: str) -> None:
    PEEK.mkdir(exist_ok=True)
    out = PEEK / f"fine-{src}-{start}.png"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", start, "-i", SRC[src], "-t", secs, "-an", "-vf",
               f"fps=1/{step},scale=270:-2,tile=8x7", "-frames:v", "1", out]), out)


def clips() -> None:
    def cut(c: tuple) -> str:
        src, a, b, name, *audio = c
        if (MEDIA / f"{name}.mp4").exists():
            return f"{name}: have it"
        return f"{name}: " + run([sys.executable, ROOT / "tools/media.py", "clip", SLUG, SRC[src], a, b, name, *audio])
    with ThreadPoolExecutor(3) as ex:
        for line in ex.map(cut, CLIPS):
            print(line, flush=True)
    sys.path.insert(0, str(ROOT / "tools"))
    import media  # media.json has no lock, so record the sources again one by one
    for src, _, _, name, *_ in CLIPS:
        if (MEDIA / f"{name}.mp4").exists():
            media._record(SLUG, {"title": name, "source": SRC[src], "author": "", "license": "news clip (short excerpt)",
                                 "credit_needed": False, "file": f"videos/{SLUG}/media/{name}.mp4", "kind": "video"})


def look() -> None:
    """The film is graded very dark: lift the film clips for a phone screen, and slow the gun-room shot (the opening)."""
    def lift(v: Path) -> str:
        done = PEEK / f"{v.stem}.lifted"
        if done.exists():
            return f"{v.stem}: done before"
        tmp = PEEK / v.name
        msg = run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-an", "-vf", "eq=gamma=1.35:saturation=1.1", "-c:v", "libx264",
                   "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp])
        if tmp.exists():
            tmp.replace(v)
            done.touch()
        return f"{v.stem}: {msg}"
    with ThreadPoolExecutor(3) as ex:
        for line in ex.map(lift, sorted(MEDIA.glob("film-*.mp4"))):
            print(line)


def guns() -> None:
    """The opening: the film's gun room, about 3 times slower so it holds the first shot and the loop."""
    # vertical picture: the shot fills the lower two thirds, its blurred copy the top, where the headline goes
    flt = ("[0:v]crop=iw*0.42:ih*0.96:iw*0.31:ih*0.02,setpts=PTS*4,minterpolate=fps=30:mi_mode=mci,"
           "eq=gamma=1.75:contrast=1.15:saturation=1.15,split[a][b];"
           "[a]scale=1080:-2,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='min(255,Y*1.6)'[fg];"
           "[b]scale=270:480,gblur=sigma=22,eq=brightness=-0.12,scale=1080:1920[bg];[bg][fg]overlay=0:620,format=yuv420p[v]")
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "96.92", "-t", "0.74", "-i", SRC["trailer"], "-filter_complex", flt,
               "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-movflags", "+faststart",
               MEDIA / "guns.mp4"]))


def ask() -> None:
    """The interviewer's half of the bunker bite, holding its last frame so the cut never shows the next shot off-centre."""
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-t", "0.98", "-i", MEDIA / "bite-bunker.mp4", "-an", "-vf",
               "tpad=stop_mode=clone:stop_duration=1.2,eq=gamma=1.25", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
               "-pix_fmt", "yuv420p", "-movflags", "+faststart", MEDIA / "bunker-ask.mp4"]))


def cover() -> None:
    """The cover photo with room above Altman's head for the headline."""
    flt = ("[0:v]split[a][b];[a]crop=900:1080:510:0,scale=1080:-2[fg];"
           "[b]crop=600:200:660:0,scale=270:480,gblur=sigma=25,scale=1080:1920[bg];[bg][fg]overlay=0:624")
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.3", "-i", MEDIA / "senate-altman.mp4", "-filter_complex", flt,
               "-frames:v", "1", "-q:v", "2", MEDIA / "cover.jpg"]))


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
    rows = (len(vids) + 1) // 2
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-i", PEEK / "s-%03d.png", "-vf", f"tile=6x{rows}", "-frames:v", "1",
               PEEK / "clips.png"]), PEEK / "clips.png")
    for p in PEEK.glob("s-*.png"):
        p.unlink()
    for i in range(0, len(vids), 2):
        print(i // 2 + 1, " | ".join(f"{v.stem} {d:.1f}s" for v, d in zip(vids[i:i + 2], lengths[i:i + 2])))


def watch(first: str, last: str, step: str) -> None:
    out = PEEK / f"watch-{first}.png"
    print(run(["ffmpeg", "-y", "-loglevel", "error", "-ss", first, "-to", last, "-i", ROOT / "output" / f"{SLUG}.mp4", "-vf",
               f"fps=1/{step},scale=210:-2,tile=9x4", "-frames:v", "1", out]), out)


if __name__ == "__main__":
    {"fine": fine, "clips": clips, "look": look, "guns": guns, "ask": ask, "cover": cover,"sheet": sheet, "watch": watch}[sys.argv[1]](*sys.argv[2:])
