"""Fix round 1 of grok-claude-lessons: shorter lines, readable words, no captions over faces. Run once from the project root."""
import json
from pathlib import Path

path = Path(__file__).resolve().parent.parent / "public" / "videos" / "grok-claude-lessons" / "spec.json"
spec = json.loads(path.read_text(encoding="utf-8"))
M = "videos/grok-claude-lessons/media/"
S = spec["scenes"]
assert len(S) == 14, "already applied"


def line(k: int, text: str, emphasis=None, red=None) -> dict:
    S[k]["narration"] = text
    if emphasis is not None:
        S[k]["emphasis"] = emphasis
    if red is not None:
        S[k]["red"] = red
    return S[k]["props"]


for k in (0, 13):
    S[k]["props"]["shots"][0]["bigPad"] = 230
S[0]["props"]["shots"][2]["big"][0]["on"] = "rival"

p = line(1, "The New York Times says SpaceX engineers fed Claude's answers into Grok... for over a year.", ["year"], [])
p["hide"] = ["The", "New", "York", "Times"]
p["shots"][0].update(src=M + "nyt.jpg", focus="50% 50%", move="in")

p = line(2, S[2]["narration"], ["blocking"], ["accounts"])
p["shots"][0]["cardTop"] = 980

p = line(3, S[3]["narration"], ["goal", "million"], [])
p["shots"][1]["top"] = 690

p = line(4, "In November, access was cut. But by whom? Musk says: I cut them off.")
p["shots"][0] = {"kind": "video", "src": M + "techs.mp4", "start": 1.6, "steady": True}

p = S[5]["props"]
p["hide"] = ["Microscopic", "he", "says", "Irrelevant"]
S[5]["emphasis"] = ["Claude", "data"]
p["shots"][1].update(bigPad=330, big=[{"t": "MICROSCOPIC", "on": "Microscopic"}, {"t": "IRRELEVANT", "on": "Irrelevant", "color": "red"}])

p = line(6, "But in February, he called Anthropic a thief. And it did pay... one and a half billion, over pirated books.", ["pay"], ["thief", "pirated", "books"])
p["hide"] = ["one", "and", "half", "billion"]
p["shots"][1]["on"] = "called"
p["shots"] += [{"kind": "photo", "src": M + "anth-b.jpg", "focus": "42% 50%", "move": "in", "on": "And"},
               {"kind": "video", "src": M + "drives.mp4", "on": "one", "steady": True, "bigPos": "top",
                "big": [{"t": "$1.5", "on": "one"}, {"t": "BILLION", "on": "billion"}]}]

p = line(8, "Now hear Musk in twenty twenty-three, on AI firms that deny training on copyrighted work.", ["hear", "deny"])
p["shots"][1]["on"] = "AI"

p = line(10, "Yet Anthropic rents Musk's computers... for about three billion dollars a month.", ["rents"])
p["cap"] = "low"
p["shots"] = [p["shots"][1], {**p["shots"][0], "on": "Musk's"}, p["shots"][2], p["shots"][3]]

line(12, "Copying, or just business? Comment. Like this if AI should ask first. And subscribe... this isn't over.")
del S[7]
for s in S:   # everything is voiced again where the line changed
    if not s.get("bite"):
        s.pop("voiced", None)
path.write_text(json.dumps(spec, indent=2, ensure_ascii=False), encoding="utf-8")
print(len(S), "scenes")
