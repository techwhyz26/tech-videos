"""Step 5 - publish an approved video.

Instagram can go straight through Meta's API (pipeline/instagram.py, automation.instagram_direct).
Everything else goes through Upload-Post (https://www.upload-post.com), one API that posts to Instagram,
TikTok, YouTube, Facebook and more from the accounts you connect on their website. It needs:
  UPLOAD_POST_API_KEY            environment variable (GitHub secret in the cloud)
  config.json -> automation.upload_post_user   the profile name you created on Upload-Post
  config.json -> automation.platforms          which of the connected accounts to post to

Without an API key, `publish` only copies the video and caption to output/ready/ for manual upload.
"""
from __future__ import annotations

import datetime as dt
import os
import re
import shutil
import time
from pathlib import Path
from zoneinfo import ZoneInfo

import httpx

from . import instagram, youtube
from .common import OUTPUT, all_specs, config, save_spec

UPLOAD_URL = "https://api.upload-post.com/api/upload"
STATUS_URL = "https://api.upload-post.com/api/uploadposts/status"
HISTORY_URL = "https://api.upload-post.com/api/uploadposts/history"
DONE = {"completed", "failed"}


def _slot_times(sched: dict, day: dt.date) -> list[dt.time]:
    """Posting times for a day: schedule.times, or schedule.boosted_times once a video has reached
    schedule.boost_at_views (tools/channel_stats.py sets schedule.boosted_since)."""
    # tools/best_times.py rewrites times_by_day every day from the channel's results.
    times = (sched.get("times_by_day") or {}).get(day.strftime("%a"))
    if not times:
        times = sched.get("boosted_times") if sched.get("boosted_since") else None
    return sorted(dt.time.fromisoformat(t) for t in (times or sched.get("times", ["18:00"])))


def next_slot(now: dt.datetime | None = None) -> dt.datetime | None:
    """The next free posting time from config.json -> automation.schedule: the first slot of the day's
    times that is at least `min_gap_hours` after the last scheduled post, so approved videos go out one
    at a time at the times that reach the most people. None means post straight away."""
    sched = config().get("automation", {}).get("schedule")
    if not sched:
        return None
    tz = ZoneInfo(sched.get("timezone", "UTC"))
    now = (now or dt.datetime.now(dt.timezone.utc)).astimezone(tz)
    earliest = now + dt.timedelta(minutes=30)
    taken = [dt.datetime.fromisoformat(s["scheduled_for"]).astimezone(tz)
             for s in all_specs() if s.get("scheduled_for")]
    if taken:
        gap = dt.timedelta(hours=sched.get("min_gap_hours", 24 * sched.get("days_between", 1) - 1))
        earliest = max(earliest, max(taken) + gap)
    day = earliest.date()
    while True:
        for t in _slot_times(sched, day):
            slot = dt.datetime.combine(day, t, tz)
            if slot >= earliest:
                return slot
        day += dt.timedelta(days=1)


def _hashtags(text: str) -> list[str]:
    return re.findall(r"#(\w+)", text)


class LimitReached(RuntimeError):
    """This Upload-Post account has used up its uploads for the month."""


def _keys() -> list[str]:
    """Every Upload-Post API key that is set: UPLOAD_POST_API_KEY, then UPLOAD_POST_API_KEY_2 ... _9.
    Each key is a separate Upload-Post account with Instagram and YouTube connected."""
    names = ["UPLOAD_POST_API_KEY"] + [f"UPLOAD_POST_API_KEY_{i}" for i in range(2, 10)]
    return [k for k in (os.environ.get(n, "").strip().lstrip("﻿") for n in names) if k]


def _upload_post(video: Path, spec: dict, key: str, when: dt.datetime | None = None,
                 only: list[str] | None = None) -> dict[str, str]:
    auto = config().get("automation", {})
    user, platforms = auto.get("upload_post_user"), only or auto.get("platforms") or []
    if not user or not platforms:
        raise SystemExit("Set automation.upload_post_user and automation.platforms in config.json.")
    caption = spec.get("caption", spec["title"])
    headers = {"Authorization": f"Apikey {key}", "Idempotency-Key": f"video-{spec['slug']}-{'-'.join(platforms)}"}
    # On Instagram and TikTok the post text is "title"; YouTube gets a short title and the caption
    # as its description.
    data = [("user", user), ("title", caption), ("description", caption),
            ("youtube_title", spec["title"][:95]), ("youtube_description", f"{caption} #Shorts"),
            ("privacyStatus", "public"), ("media_type", "REELS"), ("facebook_media_type", "REELS"),
            ("async_upload", "true"), ("external_id", spec["slug"])]
    data += [("platform[]", p) for p in platforms]
    data += [("tags[]", t) for t in _hashtags(caption) + ["shorts"]]  # YouTube search tags
    if when:
        data.append(("scheduled_date", when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))
    with video.open("rb") as f:
        form: dict[str, list[str]] = {}  # httpx wants repeated fields (platform[], tags[]) as lists
        for k, v in data:
            form.setdefault(k, []).append(v)
        r = httpx.post(UPLOAD_URL, headers=headers, data=form,
                       files={"video": (video.name, f, "video/mp4")}, timeout=600)
    body = r.json() if r.headers.get("content-type", "").startswith("application/json") else {}
    message = str(body.get("message") or body.get("error") or "")
    if r.status_code == 429 and "limit" in message.lower():
        raise LimitReached(message)
    if r.status_code >= 400 or not (body.get("success") or body.get("job_id")):
        raise RuntimeError(f"Upload-Post refused the upload ({r.status_code}): "
                           f"{body.get('message') or body.get('error') or r.text[:300]}")
    if when:  # Upload-Post holds it and posts it at that time
        return {p: "scheduled" for p in platforms}
    if "results" in body:  # finished straight away
        return {p: (v.get("url") or "posted") if v.get("success") else f"FAILED: {v.get('error')}"
                for p, v in body["results"].items() if not v.get("skipped")}

    # Processing in the background: check every 15 s for up to 15 minutes.
    request_id = body["request_id"]
    status = {}
    for _ in range(60):
        time.sleep(15)
        status = httpx.get(STATUS_URL, headers={"Authorization": f"Apikey {key}"},
                           params={"request_id": request_id}, timeout=60).json()
        if status.get("status") in DONE:
            break
    results = {}
    for item in status.get("results") or []:
        ok = item.get("success")
        results[item.get("platform", "?")] = (item.get("post_url") or item.get("url") or "posted") if ok \
            else f"FAILED: {item.get('message') or item.get('error_message') or ''}"
    if any(v == "FAILED: " for v in results.values()):  # the status call leaves out the reason; history has it
        history = httpx.get(HISTORY_URL, headers={"Authorization": f"Apikey {key}"},
                            params={"request_id": request_id, "limit": 10}, timeout=60).json()
        for item in history.get("history", []):
            if results.get(item.get("platform")) == "FAILED: ":
                results[item["platform"]] = f"FAILED: {item.get('error_message') or 'no reason given'}"
    if status.get("status") not in DONE:
        results["note"] = f"still processing on Upload-Post (request {request_id})"
    return results


def thumb_url(slug: str) -> str:
    """Public link to the video's cover image on its GitHub release (made by render_thumbnail)."""
    return video_url(slug)[:-4] + ".jpg"


def video_url(slug: str) -> str:
    """Public link to the rendered video: the GitHub release asset (the repository must be public)."""
    repo = os.environ.get("GITHUB_REPOSITORY") or config().get("automation", {}).get("repo", "techwhyz26/tech-videos")
    return f"https://github.com/{repo}/releases/download/video-{slug}/{slug}.mp4"


def _direct_instagram() -> bool:
    return bool(config().get("automation", {}).get("instagram_direct")) and bool(os.environ.get("INSTAGRAM_TOKEN"))


def instagram_paused() -> bool:
    """automation.instagram_paused: the Instagram account is unavailable (for example under review).
    Approved videos still go to the other platforms; their Instagram post is marked "held" and posted
    later by post_due(), one at a time, once Instagram answers again."""
    return bool(config().get("automation", {}).get("instagram_paused"))


def _direct_youtube() -> bool:
    """Upload to YouTube through Google's API first. Only once the Google project has passed YouTube's
    API audit (automation.youtube_audited); before that its uploads are locked private, so Upload-Post
    goes first and Google's API is only the fallback when Upload-Post is used up."""
    auto = config().get("automation", {})
    return bool(auto.get("youtube_direct")) and bool(auto.get("youtube_audited")) and youtube.configured()


def _youtube_fallback() -> bool:
    return bool(config().get("automation", {}).get("youtube_direct")) and youtube.configured()


def youtube_fields(spec: dict) -> tuple[str, str, list[str]]:
    """YouTube title, description and tags for a video."""
    caption = spec.get("caption", spec["title"])
    return youtube.short_title(spec["title"]), f"{caption}\n\n#Shorts", _hashtags(caption) + ["shorts"]


def _youtube_upload(video: Path, spec: dict, when: dt.datetime | None) -> str:
    audited = bool(config().get("automation", {}).get("youtube_audited"))
    title, description, tags = youtube_fields(spec)
    try:
        link = youtube.upload_short(video, title, description, tags,
                                    publish_at=when if audited else None, private=not audited,
                                    thumbnail=video.with_suffix(".jpg"))
    except (youtube.YouTubeError, httpx.HTTPError) as err:
        return f"FAILED: {err}"
    if not audited:
        return f"private {link}"
    return f"scheduled {link}" if when else link


def publish(spec: dict, video: Path | None = None, now: bool = False,
            only: list[str] | None = None) -> dict[str, str]:
    """Post an approved video. It goes into the next free slot of the posting schedule unless `now`.
    `only` limits it to some platforms, e.g. to retry one that failed; earlier results are kept.

    Instagram goes straight through Meta's API when automation.instagram_direct is on: it is queued for
    the slot and `post_due()` publishes it then. Other platforms go through Upload-Post."""
    if spec.get("status") not in ("approved", "published"):
        raise SystemExit(
            f"'{spec['slug']}' is not approved yet. Watch output/{spec['slug']}.mp4, "
            f"then run `python run.py approve {spec['slug']}`."
        )
    video = video or OUTPUT / f"{spec['slug']}.mp4"
    if not video.exists():
        raise SystemExit(f"{video} does not exist. Render it first with `python run.py build {spec['slug']}`.")

    platforms = only or config().get("automation", {}).get("platforms") or []
    direct = [p for p in platforms if p == "instagram" and _direct_instagram()]
    # automation.youtube_mode "manual": you upload to YouTube yourself from the kit Telegram sends you
    # (until Google's API audit passes; then set it to "auto").
    by_hand = [p for p in platforms if p == "youtube"
               and config().get("automation", {}).get("youtube_mode") == "manual"]
    direct_yt = [p for p in platforms if p == "youtube" and not by_hand and _direct_youtube()]
    via_upload_post = [p for p in platforms if p not in direct and p not in direct_yt and p not in by_hand]
    keys = _keys()
    if not keys and not direct and not direct_yt and not by_hand:
        ready = OUTPUT / "ready"
        ready.mkdir(parents=True, exist_ok=True)
        shutil.copy2(video, ready / video.name)
        (ready / f"{spec['slug']}.txt").write_text(spec.get("caption", spec["title"]), encoding="utf-8")
        return {"manual": str(ready / video.name)}

    # Breaking news goes out the moment it is approved; everything else waits for the next good time.
    # "post_at" in the spec (ISO time with offset) is a time the owner chose: it skips the queue.
    chosen = dt.datetime.fromisoformat(spec["post_at"]) if spec.get("post_at") else None
    if chosen and chosen < dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=15):
        chosen = None  # already past
    when = None if now or spec.get("breaking") else chosen or next_slot()
    results: dict[str, str] = {}
    if direct:
        if instagram_paused():
            results["instagram"] = "held"
        elif when:
            results["instagram"] = "queued"
        else:
            try:
                results["instagram"] = instagram.publish_reel(video_url(spec["slug"]), spec.get("caption", spec["title"]),
                                             cover_url=thumb_url(spec["slug"]))
                spec["instagram_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
            except instagram.InstagramError as err:
                results["instagram"] = f"FAILED: {err}"
    if direct_yt:
        results["youtube"] = _youtube_upload(video, spec, when)
    if by_hand:
        results["youtube"] = "by hand"
    if via_upload_post:
        for number, key in enumerate(keys, 1):  # use the accounts in turn; move on when one is used up
            try:
                results.update(_upload_post(video, spec, key, when, via_upload_post))
                spec["account"] = number
                break
            except LimitReached as err:
                print(f"  Upload-Post account {number} is used up for this month: {err}")
        else:
            reason = "Upload-Post's monthly uploads are used up" if keys else "no Upload-Post key"
            results.update({p: f"FAILED: {reason}" for p in via_upload_post})
            if "youtube" in via_upload_post and _youtube_fallback():
                results["youtube"] = _youtube_upload(video, spec, when)
    if results and all(str(v).startswith("FAILED") for v in results.values()):
        raise RuntimeError("Every platform failed: " + "; ".join(f"{p}: {v}" for p, v in results.items()))
    spec["status"] = "published"
    spec["posts"] = {**(spec.get("posts") or {}), **results} if only else results
    if when:
        spec["scheduled_for"] = when.isoformat()
    save_spec(spec)
    return results


CATCH_UP_GAP = dt.timedelta(hours=2)  # at least this long between two Instagram posts


def _last_instagram_post() -> dt.datetime | None:
    times = [dt.datetime.fromisoformat(sp["instagram_at"]) for sp in all_specs() if sp.get("instagram_at")]
    return max(times) if times else None


def post_due(now: dt.datetime | None = None) -> list[tuple[dict, str]]:
    """Publish queued Instagram posts whose time has come, and catch up on posts that were held while
    the account was unavailable (automation.instagram_paused). Returns [(spec, result)].

    Held posts and posts that became due while Instagram was unavailable go out oldest first, one at a
    time (one per run, at least CATCH_UP_GAP apart), so a backlog doesn't land on Instagram all at once."""
    now = now or dt.datetime.now(dt.timezone.utc)
    waiting = []
    for spec in all_specs():
        state = (spec.get("posts") or {}).get("instagram")
        if state == "held":
            waiting.append(spec)
        elif state == "queued" and spec.get("scheduled_for") and dt.datetime.fromisoformat(spec["scheduled_for"]) <= now:
            waiting.append(spec)
    if not waiting:
        return []
    if instagram_paused():
        try:
            instagram.me()  # still unavailable? then wait
        except instagram.InstagramError:
            print("  Instagram is still unavailable; holding", len(waiting), "post(s).")
            return []
    last = _last_instagram_post()
    if last and now - last < CATCH_UP_GAP:
        return []
    far_past = dt.datetime.min.replace(tzinfo=dt.timezone.utc)
    spec = min(waiting, key=lambda sp: dt.datetime.fromisoformat(sp["scheduled_for"]) if sp.get("scheduled_for") else far_past)
    posts = spec["posts"]
    try:
        result = instagram.publish_reel(video_url(spec["slug"]), spec.get("caption", spec["title"]),
                                             cover_url=thumb_url(spec["slug"]))
        spec["instagram_at"] = now.isoformat()
    except instagram.InstagramError as err:
        result = f"FAILED: {err}"
    posts["instagram"] = result
    spec["posts"] = posts
    save_spec(spec)
    return [(spec, result)]
