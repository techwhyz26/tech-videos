"""Footage for x59-no-front-window, all from NASA's public video library (same commands as footage_artemis_3_no_moon.py).

    python tools/footage_x59_no_front_window.py search|files|subs|peek|clips|sheet|local|watch ...
    python tools/footage_x59_no_front_window.py many <nasa_id>...   direct links and contact sheets, 4 at a time
    python tools/footage_x59_no_front_window.py hear <nasa_id>...   whole transcripts (quick model), 4 at a time
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import footage_artemis_3_no_moon as base

ROOT = base.ROOT
SLUG = base.SLUG = "x59-no-front-window"
VID = base.VID = ROOT / "public" / "videos" / SLUG
MEDIA = base.MEDIA = VID / "media"
CLIPS: list = []
base.CLIPS = CLIPS


def links(nid: str) -> list:
    import httpx
    from urllib.parse import quote
    r = httpx.get("https://images-api.nasa.gov/asset/" + quote(nid), timeout=60)
    if r.status_code != 200:
        return []
    return [quote(i["href"].replace("http://", "https://"), safe=":/~%") for i in r.json()["collection"]["items"]]


def pick(nid: str, *sizes: str) -> str:
    ls = links(nid)
    return next((u for s in sizes for u in ls if u.endswith(f"~{s}.mp4")), "")


def many(*ids: str) -> None:
    def one(n: str) -> str:
        u = pick(n, "small", "mobile", "medium", "large", "orig")
        if not u:
            return f"{n}: no video"
        out = VID / "peek" / ("".join(c for c in n if c.isalnum() or c in "-_")[:40] + ".png")
        dur = float(base.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", u]) or 60)
        step = max(1, round(dur / 63))
        msg = base.run(["ffmpeg", "-y", "-loglevel", "error", "-i", u, "-an", "-vf", f"fps=1/{step},scale=210:-2,tile=9x7",
                        "-frames:v", "1", out], 200)
        return f"{n}: {dur:.0f}s step {step} {out} {msg}"
    (VID / "peek").mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        for line in ex.map(one, ids):
            print(line, flush=True)


def hear(*ids: str) -> None:
    def one(n: str) -> str:
        u = pick(n, "small", "mobile", "medium", "large", "orig")
        r = subprocess.run([sys.executable, __file__, "grep", u, "0", "900"], capture_output=True, text=True)
        return f"== {n}\n{r.stdout}{r.stderr[-300:]}"
    with ThreadPoolExecutor(4) as ex:
        for line in ex.map(one, ids):
            print(line, flush=True)


N = "https://images-assets.nasa.gov/video/"
IDS = {"less": "Quiet Crew_Jim Less", "sonic": "AFRC-2026-14622-X-59_Flt17_FSS_B-ROLL_6-5-26_YT",
       "high": "AFRC-2026-14591-X-59 Flights 7-9 BRoll Selects V3_4-27-26",
       "first": "AFRC-2025-14544-X-59_First_Flight_4K_MEDIA_BROLL_v4_10-28-25YT",
       "block": "AFRC-2026-14612-01_X-59_Block_1_Broll_Videofile_YT", "taxi": "AFRC_2025_14531_X59_Taxi_Broll",
       "speed": "AFRC-2021-13626-1-AFRC75th_Episode1Speed", "carpet": "AFRC-2024-14068-3-CarpetDIEM3_VF"}


def url_of(key: str, size: str) -> str:
    from urllib.parse import quote
    n = quote(IDS[key])
    return f"{N}{n}/{n}~{size}.mp4"


def look(*specs: str) -> None:
    """look <key>:<start>:<end>:<step> ...   detailed contact sheets, 7 frames per row, 4 at a time"""
    def one(s: str) -> str:
        k, a, b, st = s.split(":")
        out = VID / "peek" / f"look-{k}-{a}.png"
        n = int((float(b) - float(a)) / float(st)) + 1
        msg = base.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", url_of(k, "medium"), "-t", float(b) - float(a), "-an", "-vf",
                        f"fps=1/{st},scale=270:-2,tile=7x{-(-n // 7)}", "-frames:v", "1", out], 100)
        return f"{out} {msg}"
    with ThreadPoolExecutor(4) as ex:
        for line in ex.map(one, specs):
            print(line, flush=True)


def size(*keys: str) -> None:
    for k in keys or IDS:
        print(k, base.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0",
                           url_of(k, "orig")]))


# name: (video, start, seconds, centre x at the start, centre x at the end, centre y, height), positions as a share of the picture.
# Everything is cropped to 1080x1920 here, so the subject is large. Height 0 = the whole width over a blurred copy.
CUTS = {
    "open": ("taxi", 7.6, 3.4, .47, .42, .46, .72), "canopy": ("taxi", 0, 3.9, .36, .36, .42, .84),
    "cockpit": ("high", 158.3, 4, .48, .45, .40, .62), "roll": ("sonic", 143.2, 4.2, .36, .46, .5, 1),
    "sunset": ("block", 7.5, 5, .42, .42, .5, .9), "twin": ("sonic", 405.3, 6, .54, .42, .45, .6),
    "contrail": ("sonic", 400, 4.5, .55, .55, .55, .9), "screen": ("high", 319.5, 6, .5, .5, .5, 1),
    "screen-roll": ("high", 328, 6.5, .5, .5, .5, 1), "screen-land": ("high", 416.3, 7, .48, .48, .5, 1),
    "seat": ("less", 40.3, 1.8, .47, .47, .42, .82), "less-stand": ("less", 47.3, 3.5, .5, .5, .42, .84),
    "less-sit": ("less", 32.2, 4, .30, .30, .42, .80), "less-face": ("block", 845, 5, .575, .575, .5, 1),
    "clue": ("less", 90.4, 2.9, .685, .685, .45, .90), "less-young": ("less", 89.2, 3.6, .46, .46, .42, .84), "nose": ("high", 367.7, 5, .17, .78, .42, .6),
    "climb": ("high", 391.2, 5, .35, .35, .5, .9), "belly": ("high", 383.8, 4.5, .62, .62, .45, .75),
    "sign": ("speed", 345.1, 1.5, .70, .70, .5, 0), "blackbird": ("speed", 290.4, 2.2, .45, .45, .5, 1),
    "f22": ("speed", 346.8, 2, .5, .5, .4, .8), "mic": ("carpet", 64, 4, .46, .46, .5, 1),
    "suv": ("carpet", 176.5, 4, .42, .42, .5, 1), "control": ("first", 21.5, 4, .4, .5, .5, 1),
    "town": ("first", 128, 5, .42, .42, .5, .9), "houses": ("first", 42.5, 4, .62, .62, .5, 1),
    "shadow": ("first", 392.5, 5, .5, .5, .5, 1), "chase": ("sonic", 456.5, 4, .5, .5, .5, 1),
}


def cut(*names: str) -> None:
    """Cut the clips in CUTS that are missing (or the ones named), 3 at a time, then record their sources."""
    MEDIA.mkdir(parents=True, exist_ok=True)

    def one(n: str) -> str:
        key, a, d, x0, x1, cy, h = CUTS[n]
        out = MEDIA / f"{n}.mp4"
        if h:
            w = f"ih*{h}*9/16"
            vf = (f"crop=w='{w}':h='ih*{h}':x='max(0,min(iw-ow,iw*({x0}+({x1}-{x0})*min(1,t/{d}))-ow/2))':y='max(0,min(ih-oh,ih*{cy}-oh/2))',"
                  "scale=1080:1920:flags=lanczos,setsar=1")
        else:
            vf = (f"crop=iw*0.6:ih:iw*{x0}-ow/2:0,split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
                  "boxblur=30:3,eq=brightness=-0.15[c];[b]scale=1080:-2[e];[c][e]overlay=0:(H-h)*0.42,setsar=1")
        size = "large" if key in ("less", "speed") else "orig"
        msg = base.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a, "-i", url_of(key, size), "-t", d, "-an", "-vf", vf, "-r", "30",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], 200)
        return f"{n}: {msg or 'ok'}"
    todo = list(names) or [n for n in CUTS if not (MEDIA / f"{n}.mp4").exists()]
    with ThreadPoolExecutor(3) as ex:
        for line in ex.map(one, todo):
            print(line, flush=True)
    if not (MEDIA / "usmap-light.jpg").exists():  # the satellite map is very dark on a phone
        print(base.run(["ffmpeg", "-y", "-loglevel", "error", "-i", MEDIA / "usmap.jpg", "-vf", "eq=gamma=1.9:contrast=1.1:saturation=1.2", "-q:v", "2",
                        MEDIA / "usmap-light.jpg"]))
    sys.path.insert(0, str(ROOT / "tools"))
    import media
    for n in CUTS:
        if (MEDIA / f"{n}.mp4").exists():
            media._record(SLUG, {"title": n, "source": url_of(CUTS[n][0], "orig"), "author": "NASA", "license": "Public domain",
                                 "credit_needed": False, "file": f"videos/{SLUG}/media/{n}.mp4", "kind": "video"})


def strip() -> None:
    """Three frames of every clip on contact sheets of 12 clips (4 per row); prints which clip is where."""
    vids = sorted(MEDIA.glob("*.mp4"))
    tmp = VID / "peek"

    def grab(kv):
        k, v = kv
        d = float(base.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]) or 1)
        base.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-vf", f"fps=3/{d:.3f},scale=170:300:force_original_aspect_ratio=increase,"
                  "crop=170:300,tile=3x1:padding=2,pad=530:312:4:4:gray", "-frames:v", "1", tmp / f"t-{k:03d}.png"])
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(grab, enumerate(vids)))
    for part in range(0, len(vids), 12):
        out = tmp / f"strip-{part // 12}.png"
        msg = base.run(["ffmpeg", "-y", "-loglevel", "error", "-start_number", part, "-i", tmp / "t-%03d.png", "-vf", "tile=4x3",
                        "-frames:v", "1", out])
        print(out, [v.stem for v in vids[part:part + 12]], msg)


if __name__ == "__main__":
    cmd = sys.argv[1]
    {"cut": cut, "strip": strip, "many": many,"hear": hear, "look": look, "size": size,**{k: getattr(base, k) for k in ("search", "files", "subs", "peek", "clips", "sheet", "local", "watch", "grep")}}[cmd](*sys.argv[2:])
