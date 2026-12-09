"""One-off market benchmark (Prashant 2026-12-09: "rethink the whole process, every change backed by data").

Pulls what is actually getting big views right now in our niche (everyday "why / how it works"
explainers) and in the puzzle / quiz niche (Prashant's friend: 80k on a puzzle Reel in 10 days),
plus the second-by-second retention curves of our own YouTube Shorts. Free (API quota only).

Writes data/benchmark.json:
  shorts     - YouTube Shorts from the last 60 days: title, channel, subscribers, duration,
               views, likes, comments, age, which query/niche found it
  instagram  - top Reels under niche hashtags (likes, comments, caption; the API gives no views)
  ours       - our own Shorts' retention curves (share of viewers still watching at each 5%)

    python -m factory.benchmark
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from . import platforms
from .channels import secret

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "benchmark.json"
P = "CURIOUS_EN_"  # secret prefix (channels/curious-en)

QUERIES = {
    "explainer": ["why is there a", "how does it work", "everyday objects explained", "what is this for",
                  "engineering explained", "science facts", "did you know", "why do they"],
    "puzzle": ["riddle", "brain teaser", "puzzle", "can you solve this", "spot the difference",
               "quiz", "optical illusion", "only genius can solve"],
}
REGIONS = ("US", "IN")
IG_TAGS = ["riddle", "puzzle", "brainteaser", "quiz", "didyouknow", "howitworks", "sciencefacts", "explained"]


def _iso_seconds(d: str) -> int:
    m = re.fullmatch(r"P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    if not m:
        return 0
    h, mi, s = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + s


def youtube(h: dict) -> list[dict]:
    since = (datetime.now(timezone.utc) - timedelta(days=60)).strftime("%Y-%m-%dT%H:%M:%SZ")
    found: dict[str, dict] = {}
    for niche, qs in QUERIES.items():
        for q in qs:
            for region in REGIONS:
                # quota: a search is 100 units of 10,000/day and tonight's upload needs 1,600
                for order in (("viewCount", "relevance") if region == "US" else ("viewCount",)):
                    try:
                        r = requests.get("https://www.googleapis.com/youtube/v3/search", headers=h, timeout=30, params={
                            "part": "id", "q": q, "type": "video", "videoDuration": "short", "order": order,
                            "publishedAfter": since, "regionCode": region, "relevanceLanguage": "en", "maxResults": 50})
                        r.raise_for_status()
                    except Exception as e:
                        print("search failed", q, region, order, str(e)[:120])
                        continue
                    for it in r.json().get("items", []):
                        vid = it["id"]["videoId"]
                        found.setdefault(vid, {"id": vid, "niche": niche, "queries": []})["queries"].append(
                            f"{q}|{region}|{order}")
    ids = list(found)
    chans: dict[str, str] = {}
    for i in range(0, len(ids), 50):
        v = requests.get("https://www.googleapis.com/youtube/v3/videos", headers=h, timeout=30, params={
            "part": "snippet,statistics,contentDetails", "id": ",".join(ids[i:i + 50])}).json().get("items", [])
        for it in v:
            sn, st, cd = it["snippet"], it.get("statistics", {}), it.get("contentDetails", {})
            d = found[it["id"]]
            d.update({"title": sn.get("title", ""), "channel": sn.get("channelTitle", ""),
                      "channel_id": sn.get("channelId", ""), "published": sn.get("publishedAt", ""),
                      "lang": sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "",
                      "duration": _iso_seconds(cd.get("duration", "")),
                      "views": int(st.get("viewCount", 0)), "likes": int(st.get("likeCount", 0) or 0),
                      "comments": int(st.get("commentCount", 0) or 0),
                      "desc_len": len(sn.get("description", "")), "tags": sn.get("tags", [])[:15]})
            chans[sn.get("channelId", "")] = ""
    cids = [c for c in chans if c]
    subs: dict[str, int] = {}
    for i in range(0, len(cids), 50):
        for it in requests.get("https://www.googleapis.com/youtube/v3/channels", headers=h, timeout=30, params={
                "part": "statistics", "id": ",".join(cids[i:i + 50])}).json().get("items", []):
            subs[it["id"]] = int(it.get("statistics", {}).get("subscriberCount", 0) or 0)
    now = datetime.now(timezone.utc)
    out = []
    for d in found.values():
        if "title" not in d:
            continue
        d["subs"] = subs.get(d["channel_id"], 0)
        try:
            d["age_days"] = round((now - datetime.fromisoformat(d["published"].replace("Z", "+00:00"))).total_seconds() / 86400, 1)
        except Exception:
            d["age_days"] = None
        out.append(d)
    return out


def instagram() -> list[dict]:
    tok, ig = secret(P, "META_PAGE_TOKEN"), secret(P, "IG_USER_ID")
    if not (tok and ig):
        return []
    base = f"https://graph.facebook.com/{platforms.GRAPH}"
    rows = []
    for tag in IG_TAGS:
        try:
            r = requests.get(f"{base}/ig_hashtag_search", timeout=30, params={"user_id": ig, "q": tag, "access_token": tok})
            r.raise_for_status()
            hid = r.json()["data"][0]["id"]
            m = requests.get(f"{base}/{hid}/top_media", timeout=30, params={
                "user_id": ig, "limit": 50, "access_token": tok,
                "fields": "id,media_type,media_product_type,like_count,comments_count,caption,permalink,timestamp"})
            m.raise_for_status()
            for it in m.json().get("data", []):
                rows.append({"tag": tag, **{k: it.get(k) for k in ("id", "media_type", "media_product_type", "like_count",
                                                                    "comments_count", "permalink", "timestamp")},
                             "caption": (it.get("caption") or "")[:300]})
        except Exception as e:
            print("instagram tag failed", tag, str(e)[:160])
    return rows


def ours(h: dict) -> list[dict]:
    """Our own Shorts: full retention curve (audienceWatchRatio at each elapsed ratio)."""
    start = "2026-11-01"
    end = datetime.now(timezone.utc).date().isoformat()
    rows = []
    for f in sorted((ROOT / "state").glob("curious-2026-*-en.json")):
        st = json.loads(f.read_text())
        vid = ((st.get("platforms") or {}).get("youtube") or {}).get("id")
        if not vid:
            continue
        try:
            r = requests.get("https://youtubeanalytics.googleapis.com/v2/reports", headers=h, timeout=30, params={
                "ids": "channel==MINE", "startDate": start, "endDate": end, "dimensions": "elapsedVideoTimeRatio",
                "metrics": "audienceWatchRatio,relativeRetentionPerformance", "filters": f"video=={vid}"})
            r.raise_for_status()
            curve = [[float(a), float(b), float(c)] for a, b, c in (r.json().get("rows") or [])]
        except Exception as e:
            curve, err = [], str(e)[:150]
        else:
            err = None
        rows.append({"id": st["id"], "yt": vid, "duration": st.get("duration"), "curve": curve, "error": err})
    return rows


def main() -> None:
    tok = platforms._yt_token(P)
    h = {"Authorization": f"Bearer {tok}"}
    out = {"updated": datetime.now(timezone.utc).isoformat(timespec="minutes")}
    out["shorts"] = youtube(h)
    print("youtube shorts:", len(out["shorts"]))
    out["instagram"] = instagram()
    print("instagram top media:", len(out["instagram"]))
    out["ours"] = ours(h)
    print("our curves:", sum(1 for r in out["ours"] if r["curve"]))
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
