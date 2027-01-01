"""Transcripts for artemis-crawler-driver, in parallel pieces: python tools/crawler_audio.py <url> <start> <end> [pieces]"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
url, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
n = int(sys.argv[4]) if len(sys.argv) > 4 else 4
d = (b - a) / n


def part(k: int) -> str:
    r = subprocess.run([sys.executable, str(HERE / "footage_artemis_3_no_moon.py"), "grep", url, str(a + k * d), str(a + (k + 1) * d)],
                       capture_output=True, text=True)
    return r.stdout + (r.stderr[-200:] if r.returncode else "")


with ThreadPoolExecutor(4) as ex:
    for t in ex.map(part, range(n)):
        print(t, end="", flush=True)
