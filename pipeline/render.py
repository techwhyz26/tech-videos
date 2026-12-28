"""Step 4 - render the spec to an MP4 with Remotion."""
from __future__ import annotations

import copy
import json
import shutil
import subprocess

from .common import OUTPUT, ROOT, VIDEOS, refresh_path, save_spec


def slim_public(slug: str) -> str:
    """A public folder with only what this video needs (hard links, no copying). Remotion copies the whole public
    folder for every render, and all the old videos in it are gigabytes."""
    import os
    dest = OUTPUT / "_public" / slug
    shutil.rmtree(dest, ignore_errors=True)

    def link(src, dst, **_):
        try:
            os.link(src, dst)
        except OSError:
            shutil.copy2(src, dst)
        return dst

    for item in (ROOT / "public").iterdir():
        if item.name in ("videos", "stories"):
            continue
        if item.is_dir():
            shutil.copytree(item, dest / item.name, copy_function=link)
        else:
            dest.mkdir(parents=True, exist_ok=True)
            link(item, dest / item.name)
    shutil.copytree(VIDEOS / slug, dest / "videos" / slug, copy_function=link, ignore=shutil.ignore_patterns("peek", "*.tmp.*"))
    return f"--public-dir=output/_public/{slug}"


def write_render_spec(spec: dict) -> str:
    """Write spec.render.json: the spec with illustrations (art/<name>.svg) inlined for the renderer."""
    slug = spec["slug"]
    resolved = copy.deepcopy(spec)
    for scene in resolved["scenes"]:
        props = scene.get("props") or {}
        if scene.get("type") == "art" and props.get("art") and not props.get("svg"):
            props["svg"] = (VIDEOS / slug / "art" / f"{props['art']}.svg").read_text(encoding="utf-8")
    (VIDEOS / slug / "spec.render.json").write_text(json.dumps(resolved, ensure_ascii=False), encoding="utf-8")
    return f"public/videos/{slug}/spec.render.json"


def render_thumbnail(spec: dict, props_file: str | None = None) -> str:
    """Render output/<slug>.jpg, the cover image for Instagram and YouTube (src/Thumbnail.tsx)."""
    refresh_path()
    npx = shutil.which("npx")
    if not npx:
        raise SystemExit("Node.js was not found. Install it, then open a new terminal.")
    OUTPUT.mkdir(exist_ok=True)
    out = f"output/{spec['slug']}.jpg"
    result = subprocess.run(
        [npx, "remotion", "still", "src/index.ts", "Thumbnail", out,
         f"--props={props_file or write_render_spec(spec)}", "--image-format=jpeg", "--jpeg-quality=88", "--log=warn",
         slim_public(spec["slug"])],
        cwd=ROOT,
    )
    if result.returncode != 0:
        raise SystemExit("Thumbnail render failed, see the messages above.")
    return out


def add_credits(spec: dict) -> None:
    """Append the credits that free licences (CC BY, CC BY-SA) require to the caption, once."""
    path = VIDEOS / spec["slug"] / "media.json"
    if not path.exists():
        return
    used = json.dumps(spec["scenes"]) + json.dumps(spec.get("thumbnail", {}))
    items = [i for i in json.loads(path.read_text(encoding="utf-8")) if i["file"] in used and i.get("credit_needed")
             and "wikimedia" in (i.get("source") or "")]
    names = sorted({f"{(i.get('author') or 'Wikimedia Commons')[:40]} ({i['license']})" for i in items})
    caption = spec.get("caption", spec["title"]).split("\n\nPhotos & footage:")[0]
    if names:
        caption += "\n\nPhotos & footage: " + "; ".join(names) + ", via Wikimedia Commons"
    spec["caption"] = caption


def _loudness(video) -> None:
    """Bring the sound to the loudness Instagram and YouTube play at (about -14 LUFS), video untouched.
    One fixed gain for the whole video, so the volume never moves up and down by itself."""
    import re
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vn", "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    now = re.findall(r"I:\s+(-?[\d.]+) LUFS", log)
    if not now or float(now[-1]) < -60:
        return
    tmp = str(video) + ".loud.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-c:v", "copy",
                        "-af", f"volume={-14 - float(now[-1]):.2f}dB,alimiter=limit=0.84:level=false", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", tmp])
    if r.returncode == 0:
        shutil.move(tmp, str(video))


def render(spec: dict) -> str:
    add_credits(spec)
    refresh_path()
    npx = shutil.which("npx")
    if not npx:
        raise SystemExit("Node.js was not found. Install it, then open a new terminal.")
    OUTPUT.mkdir(exist_ok=True)
    slug = spec["slug"]
    out = f"output/{slug}.mp4"
    props_file = write_render_spec(spec)
    result = subprocess.run(
        [npx, "remotion", "render", "src/index.ts", "Main", out,
         f"--props={props_file}", "--log=warn", "--crf=24", slim_public(slug)],  # smaller files: real footage is heavy
        cwd=ROOT,
    )
    if result.returncode != 0:
        raise SystemExit("Render failed, see the messages above.")
    _loudness(ROOT / out)
    (OUTPUT / f"{slug}.txt").write_text(spec.get("caption", spec["title"]), encoding="utf-8")
    render_thumbnail(spec, props_file)
    shutil.rmtree(OUTPUT / "_public" / slug, ignore_errors=True)
    spec["status"] = "rendered"
    save_spec(spec)
    return out
