"""Picks the posting times for the coming week from the channel's own results plus published research.

Run daily by the Channel stats workflow, after tools/channel_stats.py has refreshed data/stats.json:
    python tools/best_times.py          write config.json -> automation.schedule.times_by_day
    python tools/best_times.py --show   print the scores and the chosen times, change nothing

How it decides:
- The audience time zone is the one of the country with the most YouTube views (data/stats.json).
- Every hour of the week starts with a prior score from published studies of Shorts and Reels
  (weekday evenings 17-21 strongest, lunchtime 12-13 next, weekend late morning to early afternoon).
- Each posted video adds evidence for the hour it went live: its views on YouTube (log scale, so one
  viral video does not decide everything) plus Instagram likes. Evidence is shrunk toward the prior,
  so a handful of videos nudges the schedule and many videos take it over.
- Each day gets the best hours with at least `min_gap_hours` between them. One slot in four is moved to
  a nearby, less-tried hour so the channel keeps learning (exploration).
"""
from __future__ import annotations

import datetime as dt
import json
import math
import random
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config.json"
STATS = ROOT / "data" / "stats.json"
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
COUNTRY_TZ = {"US": "America/New_York", "CA": "America/Toronto", "GB": "Europe/London", "IE": "Europe/Dublin",
              "DE": "Europe/Berlin", "FR": "Europe/Paris", "NL": "Europe/Amsterdam", "IN": "Asia/Kolkata",
              "LK": "Asia/Colombo", "PK": "Asia/Karachi", "AU": "Australia/Sydney", "PH": "Asia/Manila",
              "BR": "America/Sao_Paulo", "MX": "America/Mexico_City", "NG": "Africa/Lagos", "ID": "Asia/Jakarta"}
PRIOR_WEIGHT = 3.0  # the prior counts like this many videos at each hour


def prior(day: int, hour: int) -> float:
    """0-1 score from published best-time studies (SocialPilot, Buffer, Adobe, Metricool)."""
    weekend = day >= 5
    if weekend:
        curve = {9: .5, 10: .7, 11: .85, 12: .9, 13: .85, 14: .75, 15: .65, 16: .6, 17: .65, 18: .7, 19: .7, 20: .65, 21: .55}
    else:
        curve = {7: .35, 8: .4, 9: .45, 10: .45, 11: .5, 12: .7, 13: .65, 14: .55, 15: .6, 16: .7, 17: .85, 18: .95,
                 19: 1.0, 20: .9, 21: .75, 22: .5}
    bonus = {4: .05, 1: .03, 3: .03}.get(day, 0)  # Friday evening for Shorts, Tuesday/Thursday engagement
    return min(1.0, curve.get(hour, .15) + (bonus if hour >= 15 else 0))


def audience_tz(stats: dict) -> str:
    countries = (stats.get("youtube") or {}).get("countries") or []
    for code, _views in countries:
        if code in COUNTRY_TZ:
            return COUNTRY_TZ[code]
    return "America/New_York"


def evidence(stats: dict, tz: ZoneInfo) -> dict[tuple[int, int], list[float]]:
    """Per (weekday, hour) a list of 0-1 results, one per posted video."""
    seen: dict[tuple[int, int], list[float]] = {}
    yt = [v for v in (stats.get("youtube") or {}).get("videos", []) if v.get("status") == "public" and v.get("when")]
    ig = {v["when"][:13]: v for v in (stats.get("instagram") or {}).get("videos", []) if v.get("when")}
    now = dt.datetime.now(dt.timezone.utc)
    scores = []
    for v in yt:
        when = dt.datetime.fromisoformat(v["when"].replace("Z", "+00:00"))
        if now - when < dt.timedelta(hours=36):
            continue  # too new to judge
        score = math.log1p(int(v.get("views") or 0))
        likes = sum(int(x.get("likes") or 0) for k, x in ig.items()
                    if abs((dt.datetime.fromisoformat(k + ":00+00:00") - when).total_seconds()) < 4 * 3600)
        score += 0.5 * math.log1p(likes)
        scores.append((when.astimezone(tz), score))
    if not scores:
        return seen
    top = max(s for _, s in scores) or 1.0
    for when, s in scores:
        seen.setdefault((when.weekday(), when.hour), []).append(s / top)
    return seen


def hour_scores(stats: dict, tz: ZoneInfo) -> dict[tuple[int, int], float]:
    seen = evidence(stats, tz)
    out = {}
    for d in range(7):
        for h in range(24):
            # Evidence from the same hour on any day counts half, from neighbouring hours a quarter.
            ev = [(x, 1.0) for x in seen.get((d, h), [])]
            for dd in range(7):
                if dd != d:
                    ev += [(x, .5) for x in seen.get((dd, h), [])]
                for nh in (h - 1, h + 1):
                    ev += [(x, .25) for x in seen.get((dd, nh % 24), [])]
            w = sum(wt for _, wt in ev)
            p = prior(d, h)
            out[(d, h)] = (PRIOR_WEIGHT * p + sum(x * wt for x, wt in ev)) / (PRIOR_WEIGHT + w)
    return out


def choose(scores: dict, per_day: int, gap: float, seed: int, tried: set) -> dict[str, list[str]]:
    rnd = random.Random(seed)
    plan = {}
    for d in range(7):
        ranked = sorted(range(7, 24), key=lambda h: -scores[(d, h)])
        picked: list[int] = []
        for h in ranked:
            if all(abs(h - p) >= gap for p in picked):
                picked.append(h)
            if len(picked) == per_day:
                break
        # Exploration: now and then try a close, untried hour instead of the weakest pick.
        if rnd.random() < 0.25 and picked:
            weakest = min(picked, key=lambda h: scores[(d, h)])
            options = [h for h in (weakest - 1, weakest + 1) if 7 <= h <= 23 and (d, h) not in tried
                       and all(abs(h - p) >= gap for p in picked if p != weakest)]
            if options:
                picked[picked.index(weakest)] = rnd.choice(options)
        plan[DAYS[d]] = [f"{h:02d}:00" for h in sorted(picked)]
    return plan


def main() -> None:
    stats = json.loads(STATS.read_text(encoding="utf-8")) if STATS.exists() else {}
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    sched = cfg["automation"]["schedule"]
    tzname = audience_tz(stats)
    tz = ZoneInfo(tzname)
    scores = hour_scores(stats, tz)
    per_day = len(sched.get("boosted_times") or []) if sched.get("boosted_since") else len(sched.get("times") or [1, 2])
    tried = set(evidence(stats, tz))
    plan = choose(scores, per_day, float(sched.get("min_gap_hours", 2.5)), dt.date.today().toordinal(), tried)
    if "--show" in sys.argv:
        for d in range(7):
            best = sorted(range(24), key=lambda h: -scores[(d, h)])[:5]
            print(DAYS[d], plan[DAYS[d]], " top:", ", ".join(f"{h}:00={scores[(d, h)]:.2f}" for h in best))
        print("Audience time zone:", tzname, "| videos with results:", sum(len(v) for v in evidence(stats, tz).values()))
        return
    sched["timezone"] = tzname
    sched["times_by_day"] = plan
    sched["times_updated"] = dt.date.today().isoformat()
    CONFIG.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Posting times ({tzname}):", json.dumps(plan))


if __name__ == "__main__":
    main()
