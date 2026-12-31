"""Footage for starliner-thrusters, all from NASA's public video library (same commands as footage_x59_no_front_window.py).

    python tools/footage_starliner_thrusters.py transcript <nasa_id> <word>...   lines of the talk around the words
    python tools/footage_starliner_thrusters.py fast "<nasa_id>[|start|end]"...  contact sheets, 42 frames, 7 per row
    python tools/footage_starliner_thrusters.py cut|strip|look|search|watch ...
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import footage_x59_no_front_window as x59

base = x59.base
ROOT = base.ROOT
SLUG = base.SLUG = x59.SLUG = "starliner-thrusters"
VID = base.VID = x59.VID = ROOT / "public" / "videos" / SLUG
MEDIA = base.MEDIA = x59.MEDIA = VID / "media"
IDS = {"dock": "jsc2024m000125_NASA’s_Boeing_Crew_Flight_Test_Docking_Day_Highlights_240606",
       "undock": "iss071m262502144_NASA's_Boeing_Crew_Flight_Test_Undocking",
       "tour": "iss071m261601259-NASA'S_Boeing_Crew_Flight_Test_Starliner_Tour_240608_2009065",
       "train": "jsc2024m000096_Boeing_Crew_Flight_Test_Training_Resource_Reel-1080_2403221",
       "conf": "iss071m261921500_NASA's_Boeing_Crew_Flight_Test_News_Conference_from_Space_Station_240710",
       "pc": "KSC-20260928-VP-RTD01-0001-NASA_Boeing_Starliner_Update_1080p-M27584",
       "hl": "KSC-20240605-VP-MWC01-001-CFT-LAUNCH-HIGHLIGHTS-M6213",
       "splash": "jsc2025m000023_NASA’s_SpaceX_Crew-9_Deorbit_and_Splashdown_250318",
       "land": "jsc2024m000161_NASA's_Boeing_Crew_Flight_Test_Reentry_and_Landing",
       "hot": "KSC-20190523-BNG01_0001-MH-Boeing_CST100_Starliner_Hot_Fire_Test-3223534",
       "move": "KSC-20240416-MH-CSH01-0002-Starliner_Move_to_VIF_From_C3PF-M5899_lowbitrate"}
# name: (video, start, seconds, centre x at the start, centre x at the end, centre y, height) as in footage_x59_no_front_window.py
CUTS = {
    "open": ("dock", 201, 5, .74, .74, .45, .9), "shadow": ("dock", 181, 5, .74, .74, .45, .9),
    "earth": ("dock", 163, 5, .42, .42, .5, 1), "near": ("dock", 215, 5, .2, .22, .5, 1),
    "mcc": ("dock", 38, 5, .5, .6, .5, 1), "hug": ("dock", 575, 4, .5, .74, .55, .9), "smile": ("dock", 619, 5, .86, .86, .6, .8),
    "ring": ("undock", 1219, 5, .55, .55, .5, 1), "leave": ("undock", 1319, 5, .58, .56, .55, 1),
    "stick": ("tour", 353.5, 3.5, .55, .55, .5, 1), "panel": ("tour", 365, 3.5, .35, .35, .5, 1),
    "butch-cabin": ("tour", 443, 6, .5, .5, .5, 1), "butch-peek": ("tour", 373.5, 4, .9, .88, .5, 1),
    "sim-butch": ("train", 2478, 6, .42, .42, .5, 1), "sim-headset": ("train", 2516, 6, .3, .32, .5, 1),
    "sim-face": ("train", 1200, 5, .5, .5, .5, 1), "sim-worry": ("train", 2415, 5, .5, .5, .5, 1),
    "launch": ("hl", 63.5, 4, .5, .5, .5, 1), "walk": ("hl", 28.5, 4, .45, .45, .55, .9),
    "dragon": ("splash", 4474, 5, .53, .53, .55, .85), "chutes": ("land", 4448, 5, .53, .53, .5, 1),
    "touch": ("land", 4591, 4.5, .52, .52, .5, 1), "fire": ("hot", 28.6, 7, .5, .5, .47, .66),
    "pod-fire": ("hot", 66.5, 6, .5, .5, .5, .95), "engineers": ("hot", 150, 5, .5, .5, .5, 1),
    "wall": ("move", 77, 5.5, .62, .5, .5, 1), "factory": ("move", 56.5, 4.5, .42, .42, .5, 1),
    "night": ("move", 377, 6, .5, .6, .5, 1),
    "butch-a": ("conf", 369.6, 4.8, .63, .63, .5, .9), "butch-b": ("conf", 386, 3.6, .63, .63, .5, .9),
    "dana": ("pc", 705.1, 3.8, .2, .2, .45, .85),
}
# the real voices: name: (video, start, end)
BITES = {"bite-jets": ("conf", 369.75, 374.05), "bite-manual": ("conf", 386.2, 389.05), "bite-dana": ("pc", 704.1, 708.3)}


def bite(name: str, *ab: str) -> None:
    key, a, b = BITES[name]
    a, b = (float(ab[0]), float(ab[1])) if ab else (a, b)
    import media
    media.clip(SLUG, x59.url_of(key, "large"), a, b, name, True)


x59.IDS, x59.CUTS = IDS, CUTS


def length(u: str) -> float:
    return float(base.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", u]) or 60)


def transcript(nid: str, *words: str) -> None:
    """Whole transcript (tiny model) saved to peek/<nid>.txt; prints lines with the words (and 2 lines around them)."""
    out = VID / "peek" / ("".join(c for c in nid if c.isalnum() or c in "-_")[:60] + ".txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists():
        u = x59.pick(nid, "mobile", "small", "medium", "large", "orig")
        dur = length(u)

        def part(k: int) -> str:   # quarters, at the same time
            r = subprocess.run([sys.executable, base.__file__, "grep", u, str(k * dur / 4), str((k + 1) * dur / 4)], capture_output=True, text=True)
            return r.stdout or r.stderr
        with ThreadPoolExecutor(4) as ex:
            out.write_text("".join(ex.map(part, range(4))))
    lines = out.read_text().splitlines()
    print("==", out, len(lines))
    show = {j for i, x in enumerate(lines) if any(w.lower() in x.lower() for w in words) for j in range(i - 2, i + 5)}
    print("\n".join(lines[j] for j in sorted(show) if 0 <= j < len(lines)))


def fast(*specs: str) -> None:
    """Contact sheets by jumping to each moment instead of reading the whole video."""
    (VID / "peek").mkdir(parents=True, exist_ok=True)
    for spec in specs:
        nid, *ab = spec.split("|")
        u = x59.pick(nid, "small", "mobile", "medium", "large", "orig")
        if not u:
            print(nid, "no video")
            continue
        dur = length(u)
        a, b = (float(ab[0]), float(ab[1])) if ab else (0, dur)
        tag = "".join(c for c in nid if c.isalnum() or c in "-_")[:60] + f"-{a:.0f}"

        def grab(k: int):
            p = VID / "peek" / f"f-{tag}-{k}.jpg"
            base.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", a + (b - a) * k / 42, "-i", u, "-frames:v", "1", "-vf", "scale=270:152", p], 40)
            if not p.exists():
                base.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "color=red:s=270x152", "-frames:v", "1", p])
            return p
        with ThreadPoolExecutor(6) as ex:
            ps = list(ex.map(grab, range(42)))
        out = VID / "peek" / f"{tag}.png"
        base.run(["ffmpeg", "-y", "-loglevel", "error", "-i", VID / "peek" / f"f-{tag}-%d.jpg", "-vf", "tile=7x6", "-frames:v", "1", out])
        for p in ps:
            p.unlink(missing_ok=True)
        print(f"{dur:.0f}s, a frame every {(b - a) / 42:.2f} s from {a:.0f}: {out}", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    fns = {k: getattr(x59, k) for k in ("cut", "strip", "many", "look", "size")}
    fns.update({k: getattr(base, k) for k in ("search", "files", "watch", "local")}, transcript=transcript, fast=fast, bite=bite)
    fns[cmd](*sys.argv[2:])
