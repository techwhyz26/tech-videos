"""Read-only channel numbers for Instagram and YouTube, plus the automatic raise to more videos a day.

    python tools/channel_stats.py           print the numbers and write data/stats.json
    python tools/channel_stats.py --boost   also switch to config schedule.boosted_times once any video
                                            has reached schedule.boost_at_views views (used by the workflow)

Instagram per-video views need the instagram_business_manage_insights permission on INSTAGRAM_TOKEN, and
YouTube retention needs the yt-analytics.readonly scope on YOUTUBE_REFRESH_TOKEN. Without them the
script prints what it can and says what is missing.
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pipeline import instagram as ig, youtube as yt  # noqa: E402

YT = "https://www.googleapis.com/youtube/v3"


def instagram_stats() -> dict:
    out = {"videos": []}
    uid = ig._user_id()
    out["account"] = ig._call("GET", uid, fields="username,followers_count,media_count")
    media = ig._call("GET", f"{uid}/media", fields="id,caption,timestamp,like_count,comments_count,permalink", limit=50)
    for m in media.get("data", []):
        row = {"when": m["timestamp"], "likes": m.get("like_count"), "comments": m.get("comments_count"),
               "caption": (m.get("caption") or "").split("\n")[0][:80], "link": m.get("permalink")}
        try:
            ins = ig._call("GET", f"{m['id']}/insights",
                           metric="views,reach,saved,shares,total_interactions,ig_reels_avg_watch_time")
            row.update({d["name"]: d["values"][0]["value"] for d in ins.get("data", [])})
        except Exception as err:  # permission missing
            out["insights_missing"] = str(err)[:160]
        out["videos"].append(row)
    return out


def youtube_stats() -> dict:
    h = {"Authorization": f"Bearer {yt.access_token()}"}
    ch = httpx.get(f"{YT}/channels", params={"part": "statistics,contentDetails", "mine": "true"},
                   headers=h, timeout=60).json()["items"][0]
    out = {"channel": ch["statistics"], "videos": []}
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    items = httpx.get(f"{YT}/playlistItems", params={"part": "contentDetails", "playlistId": uploads, "maxResults": 50},
                      headers=h, timeout=60).json().get("items", [])
    ids = [i["contentDetails"]["videoId"] for i in items]
    if ids:
        vids = httpx.get(f"{YT}/videos", params={"part": "snippet,statistics,status", "id": ",".join(ids)},
                         headers=h, timeout=60).json().get("items", [])
        for v in vids:
            s = v["statistics"]
            out["videos"].append({"id": v["id"], "status": v["status"]["privacyStatus"],
                                  "when": v["snippet"]["publishedAt"], "title": v["snippet"]["title"],
                                  "views": int(s.get("viewCount", 0)), "likes": int(s.get("likeCount", 0)),
                                  "comments": int(s.get("commentCount", 0))})
    # Retention and audience (needs the yt-analytics.readonly scope).
    end = dt.date.today().isoformat()
    start = (dt.date.today() - dt.timedelta(days=90)).isoformat()
    def report(**params):
        r = httpx.get("https://youtubeanalytics.googleapis.com/v2/reports", headers=h, timeout=60,
                      params={"ids": "channel==MINE", "startDate": start, "endDate": end, **params})
        if r.status_code >= 400:
            out["analytics_missing"] = f"{r.status_code}: {r.text[:160]}"
            return None
        return r.json()
    rep = report(metrics="views,averageViewPercentage,averageViewDuration", dimensions="video",
                 sort="-views", maxResults=50)
    if rep:
        out["retention"] = {row[0]: {"views": row[1], "avg_view_pct": row[2], "avg_view_sec": row[3]}
                            for row in rep.get("rows", [])}
    rep = report(metrics="views", dimensions="country", sort="-views", maxResults=10)
    if rep:
        out["countries"] = rep.get("rows", [])
    return out


def most_views(stats: dict) -> int:
    best = max([v["views"] for v in stats.get("youtube", {}).get("videos", [])] or [0])
    ig_views = [v.get("views") or 0 for v in stats.get("instagram", {}).get("videos", [])]
    return max([best] + ig_views)


def boost_if_ready(stats: dict) -> str | None:
    cfg_path = ROOT / "config.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    sched = cfg["automation"]["schedule"]
    if sched.get("boosted_since"):
        return None
    top = most_views(stats)
    if top < sched.get("boost_at_views", 1000):
        print(f"Most views on one video: {top}; more videos a day start at {sched.get('boost_at_views', 1000)}.")
        return None
    sched["boosted_since"] = dt.date.today().isoformat()
    cfg_path.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return (f"🚀 A video reached {top} views, so the channel now makes and posts "
            f"{len(sched.get('boosted_times', []))} videos a day.")


def main() -> None:
    stats: dict = {"at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes")}
    for name, fn in (("instagram", instagram_stats), ("youtube", youtube_stats)):
        try:
            stats[name] = fn()
        except Exception as err:
            stats[name] = {"error": str(err)[:200]}
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "stats.json").write_text(json.dumps(stats, indent=1, ensure_ascii=False), encoding="utf-8")

    i, y = stats["instagram"], stats["youtube"]
    print("Instagram:", i.get("account") or i.get("error"))
    for v in i.get("videos", [])[:20]:
        print(f"  {v['when'][:10]}  views {v.get('views', '?'):>6}  likes {v.get('likes')}  shares {v.get('shares', '?')}  {v['caption'][:50]}")
    if i.get("insights_missing"):
        print("  (no per-video views: the token lacks the insights permission)")
    print("YouTube:", y.get("channel") or y.get("error"))
    for v in y.get("videos", [])[:20]:
        ret = y.get("retention", {}).get(v["id"], {})
        pct = f"{ret['avg_view_pct']:.0f}% watched" if ret else ""
        print(f"  {v['when'][:10]}  {v['status']:<8} views {v['views']:>6}  likes {v['likes']}  {pct}  {v['title'][:50]}")
    if y.get("analytics_missing"):
        print("  (no retention or countries: the YouTube login lacks the analytics scope)")
    if y.get("countries"):
        print("  Top countries:", y["countries"])

    if "--boost" in sys.argv:
        msg = boost_if_ready(stats)
        if msg:
            print(msg)
            from pipeline import notify
            try:
                notify.send_message(msg)
            except Exception:
                pass


if __name__ == "__main__":
    main()
