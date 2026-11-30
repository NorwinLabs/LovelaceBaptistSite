#!/usr/bin/env python3
"""Fetch the latest videos from the church's YouTube channel into data/sermons.json.

Runs during every deploy (see .github/workflows/pages.yml). Uses YouTube's public
RSS feed, so no API key is needed. Set the channel in site-config.json.
"""
import datetime
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "sermons.json")
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "media": "http://search.yahoo.com/mrss/"}


def save(data):
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


with open(os.path.join(ROOT, "site-config.json")) as f:
    cfg = json.load(f)
cid = cfg.get("youtube_channel_id", "").strip()
channel_url = cfg.get("youtube_channel_url", "").strip() or (f"https://www.youtube.com/channel/{cid}" if cid else "")

if not cid:
    save({"configured": False, "videos": []})
    print("No youtube_channel_id set in site-config.json; sermons page will show 'coming soon'.")
    sys.exit(0)

if not re.fullmatch(r"UC[\w-]{22}", cid):
    print(f"Warning: '{cid}' does not look like a YouTube channel ID (should start with UC).")

try:
    req = urllib.request.Request(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}",
                                 headers={"User-Agent": "Mozilla/5.0 (church website build)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        feed = ET.fromstring(r.read())
except Exception as e:  # never fail the deploy because YouTube was unreachable
    print(f"Warning: could not fetch the YouTube feed: {e}")
    save({"configured": True, "channelUrl": channel_url, "videos": []})
    sys.exit(0)

videos = []
for entry in feed.findall("a:entry", NS):
    vid = entry.findtext("yt:videoId", namespaces=NS) or ""
    link = (entry.find("a:link", NS).get("href") if entry.find("a:link", NS) is not None else "")
    if not re.fullmatch(r"[\w-]{11}", vid) or "/shorts/" in link:
        continue  # skip malformed entries and YouTube Shorts
    videos.append({
        "id": vid,
        "title": (entry.findtext("a:title", namespaces=NS) or "").strip(),
        "published": entry.findtext("a:published", namespaces=NS) or "",
        "description": (entry.findtext("media:group/media:description", namespaces=NS) or "").strip()[:400],
    })

save({"configured": True, "channelUrl": channel_url,
      "updated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
      "videos": videos})
print(f"Saved {len(videos)} videos to data/sermons.json")
