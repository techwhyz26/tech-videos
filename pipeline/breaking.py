"""Spot huge tech news quickly: a story that many different outlets published within the last hours.

Costs nothing to run (RSS only, no AI), so the PC can look every 20 minutes. State is in output/breaking.json."""
from __future__ import annotations

import calendar
import datetime as dt
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import feedparser

from .common import OUTPUT, config

STATE = OUTPUT / "breaking.json"
AGENT = "Mozilla/5.0 (compatible; video-pipeline)"
NAMES = ("openai chatgpt gpt anthropic claude google gemini deepmind meta llama xai grok tesla spacex starship nvidia apple "
         "iphone microsoft copilot windows amazon samsung tiktok instagram whatsapp youtube deepseek mistral musk altman "
         "amodei zuckerberg nasa playstation xbox nintendo gta intel amd huawei").split()
STOP = set("the a an and or of to in on for with is are was its it as at by from new says said will has have how why what "
           "after over that this be can not you your more than into about up out just now first gets get could may".split())


def _key(text: str) -> set[str]:
    return {w.removesuffix("s") for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP and (len(w) > 2 or w.isdigit())}


def _read(url: str) -> list[dict]:
    out = []
    feed = feedparser.parse(url, agent=AGENT)
    for e in feed.entries[:100]:
        stamp = e.get("published_parsed") or e.get("updated_parsed")
        if not stamp:
            continue
        outlet = (e.get("source") or {}).get("title") or feed.feed.get("title", url)
        title = re.sub(r"\s+-\s+[^-]+$", "", e.get("title", "")) if "news.google" in url else e.get("title", "")
        out.append({"title": title, "link": e.get("link", ""), "outlet": outlet, "at": calendar.timegm(stamp)})
    return out


def state() -> dict:
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"handled": []}


def handled(title: str, result: str) -> None:
    s = state()
    s["handled"] = s["handled"][-60:] + [{"title": title, "result": result, "at": time.time()}]
    OUTPUT.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding="utf-8")


def _same(a: set[str], b: set[str]) -> bool:
    both = a & b
    return len(both) >= 3 and len(both) / max(1, min(len(a), len(b))) >= 0.45


def scan() -> list[dict]:
    """Stories of the last hours, the most covered first: {title, link, outlets, minutes}."""
    cfg = config().get("automation", {}).get("breaking", {})
    hours = cfg.get("hours", 8)
    google = "https://news.google.com/rss/"
    tail = "hl=en-US&gl=US&ceid=US:en"
    searches = ["OpenAI OR ChatGPT OR Anthropic OR Claude", "Gemini AI OR DeepMind OR xAI OR Grok OR DeepSeek",
                "SpaceX OR Tesla OR Nvidia", "Apple OR Microsoft OR Samsung launch"]
    urls = [f"{google}headlines/section/topic/TECHNOLOGY?{tail}", *config()["feeds"],
            *[f"{google}search?q={quote(q + f' when:{hours}h')}&{tail}" for q in searches]]
    with ThreadPoolExecutor(8) as pool:
        items = [i for got in pool.map(_read, urls) for i in got]
    now = time.time()
    items = sorted((i for i in items if now - i["at"] < hours * 3600), key=lambda i: i["at"])
    groups: list[dict] = []
    for i in items:
        k = _key(i["title"])
        g = next((g for g in groups if any(_same(k, x) for x in g["keys"])), None)
        if not g:
            g = {"keys": [], "items": []}
            groups.append(g)
        g["keys"].append(k)
        g["items"].append(i)
    out = []
    for g in groups:
        words = set().union(*g["keys"])
        if not words & set(NAMES):
            continue
        outlets = sorted({i["outlet"] for i in g["items"]})
        out.append({"title": g["items"][0]["title"], "link": g["items"][0]["link"], "outlets": outlets,
                    "minutes": round((now - g["items"][0]["at"]) / 60)})
    return sorted(out, key=lambda g: -len(g["outlets"]))


MAKERS = "openai|anthropic|google|deepmind|meta|xai|deepseek|mistral|nvidia|apple|microsoft"
MODELS = r"gpt|claude|opus|sonnet|gemini|llama|grok|deepseek|mistral|siri|copilot"


def is_launch(title: str) -> bool:
    """A new AI model: worth a video with only a few outlets, because being first is the point."""
    t = title.lower()
    return bool(re.search(rf"\b({MAKERS})\b", t) and re.search(rf"\b({MODELS})\b[ -]?\w*[ -]?\d", t)
                and re.search(r"\b(introduc|launch|releas|unveil|announc|debut|roll)\w*", t))


def pick() -> dict | None:
    """The one story worth dropping everything for, or None."""
    cfg = config().get("automation", {}).get("breaking", {})
    old = state()["handled"]
    today = [h for h in old if h["result"] == "made" and time.time() - h["at"] < 86400]
    if len(today) >= cfg.get("max_per_day", 2):
        return None
    recent = [_key(h["title"]) for h in old if time.time() - h["at"] < 3 * 86400]
    for g in scan():
        need = cfg.get("min_outlets_launch", 3) if is_launch(g["title"]) else cfg.get("min_outlets", 8)
        if len(g["outlets"]) < need:
            continue
        if not any(_same(_key(g["title"]), k) for k in recent):
            return g
    return None
