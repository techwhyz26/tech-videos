"""Edits to the times-square-ball script: python tools/edit_times_square_ball.py (safe to run again)."""
import json
from pathlib import Path

path = Path(__file__).resolve().parent.parent / "public" / "videos" / "times-square-ball" / "spec.json"
spec = json.loads(path.read_text(encoding="utf-8"))
S = spec["scenes"]
M = "videos/times-square-ball/media/"


def shots(i: int) -> list:
    return S[i]["props"]["shots"]


LINES = {
    1: "Old ships found their way with a clock. One minute wrong... and you're up to seventeen miles off.",
    2: "So navy officer Robert Wauchope had an idea. A giant ball on a pole.",
    3: "Every day, at the exact same second... it drops. And captains set their clocks.",
    6: "So a young immigrant, Jacob Starr, built one. Iron, wood... a hundred light bulbs.",
    7: "Until the nineties, men lowered it... by hand.",
    8: "Today's ball? Twelve thousand pounds, timed by an atomic clock.",
    10: "Your phone still does this. GPS finds you... with clocks in space. That ball is its great-grandfather.",
    11: "Where are you watching? Comment your city. Hit like for Jacob Starr. And subscribe.",
}
for i, text in LINES.items():
    S[i]["narration"] = text
shots(0)[0]["start"] = 1.6                      # the last scene ends about here: the loop runs on
shots(12)[1]["start"] = 0.5
shots(1)[3]["on"] = "wrong"
shots(2)[2]["on"] = "giant"
shots(3)[1]["on"], shots(3)[2]["on"] = "captains", "set"
shots(7)[:] = [
    {"kind": "tv", "src": M + "tv1978.mp4"},
    {"kind": "photo", "src": M + "ball-1955.webp", "focus": "50% 50%", "on": "lowered"},
    {"kind": "glow", "text": "BY HAND", "on": "by"},
]
# Fix round 1: after looking at the frames.
shots(4)[0]["starts"] = [2, 1.2]
shots(5)[:] = [
    {"kind": "calendar", "top": "New York", "from": 1899, "to": 1907, "on": "seven"},
    {"kind": "photo", "src": M + "longacre-1904.jpg", "focus": "80% 50%", "text": "TIMES SQUARE", "sub": "photo from about 1904", "pos": "top", "on": "The"},
    {"kind": "glow", "text": "NO\nFIREWORKS", "color": "red", "on": "without"},
]
shots(6)[0]["focus"] = "12% 90%"
shots(8)[:] = [
    {"kind": "video", "src": M + "macro.mp4"},
    {"kind": "glow", "text": "12,350\nPOUNDS", "on": "Twelve"},
    {"kind": "video", "src": M + "tower.mp4", "steady": True, "on": "timed"},
    {"kind": "photo", "src": M + "nist-f2.jpg", "focus": "72% 40%", "on": "atomic"},
]
for s in (shots(0)[0], shots(12)[1]):           # the drop was invented for ships, not this ball
    s["text"], s["sub"] = "TIMES SQUARE BALL DROP", "invented for ships?"
shots(10)[0]["start"] = 0.9
shots(10)[2]["start"] = 1.8
shots(11)[0]["start"] = 1.0
shots(11)[0]["push"] = 0.05
spec["thumbnail"] = {"text": "BALL DROP: INVENTED FOR SHIPS", "highlight": ["SHIPS"], "src": M + "tower-still.jpg"}
path.write_text(json.dumps(spec, indent=2, ensure_ascii=False), encoding="utf-8")
print("ok")
