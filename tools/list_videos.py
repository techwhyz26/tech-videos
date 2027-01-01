"""Print every video with its look, theme, slot and views, newest slot last: python tools/list_videos.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = []
for f in (ROOT / "public" / "videos").glob("*/spec.json"):
    s = json.loads(f.read_text(encoding="utf-8"))
    rows.append((str(s.get("scheduled_for") or s.get("instagram_at") or ""), s.get("status"), s.get("style"), s.get("look"), s.get("theme"), s.get("kind"),
                 f.parent.name, s.get("title")))
for r in sorted(rows, key=str):
    print(" | ".join(str(x) for x in r))
st = json.loads((ROOT / "data" / "stats.json").read_text(encoding="utf-8"))
print(list(st)[:20] if isinstance(st, dict) else len(st))
vids = st.get("videos", st) if isinstance(st, dict) else st
vids = list(vids.values()) if isinstance(vids, dict) else vids
vids = [v for v in vids if isinstance(v, dict)]
for v in sorted(vids, key=lambda v: -(v.get("views") or 0))[:45]:
    print({k: str(x)[:70] for k, x in v.items()})
