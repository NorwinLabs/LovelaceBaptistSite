# Lovelace Baptist Church website

Static site for Lovelace Baptist Church (Fall Branch, TN), hosted on GitHub Pages.

## Editing content
All page content lives in **`build.py`** (church facts are at the top). After editing, regenerate the pages:

```
python3 build.py
```

Then commit the updated `.html` files. Styles are in `css/style.css`; menu and scroll effects in `js/main.js`.

## Adding events to the calendar
Events live in **`data/events.json`**. Edit it right on GitHub
(open the file → pencil icon → *Commit changes*); the site redeploys in about a minute.

Add a one-time event inside the `"events": [ ... ]` list (mind the commas between entries):

```json
{
  "title": "Christmas Eve Candlelight Service",
  "date": "2026-12-24",
  "time": "6:00 PM",
  "location": "Sanctuary",
  "description": "Carols, Scripture and candlelight."
}
```

| Field | Required | Notes |
|---|---|---|
| `title` | yes | |
| `date` | yes (one-time) | `YYYY-MM-DD` |
| `end` | no | last day of a multi-day event, `YYYY-MM-DD` |
| `time`, `location`, `description` | no | shown as written |
| `repeat` + `day` | for weekly events | `"repeat": "weekly", "day": "Sunday"` |
| `start`, `until` | no | limit a weekly event to a date range |
| `skip` | no | dates a weekly event is cancelled, e.g. `["2026-12-27"]` |

One-time events appear in red and in the *Upcoming Events* list; weekly ones in blue.
If the file has a typo (invalid JSON), the deploy stops and the live site stays as it was.

## Sermons from YouTube
Put the church's channel in **`site-config.json`**:

```json
{
  "youtube_channel_id": "UCxxxxxxxxxxxxxxxxxxxxxx",
  "youtube_channel_url": "https://www.youtube.com/@yourchannel"
}
```

The channel ID starts with `UC` (YouTube → *Settings → Advanced settings*, or the channel's
*About → Share channel → Copy channel ID*). Every deploy, and automatically every 6 hours,
`tools/fetch_sermons.py` reads the channel's public feed (latest 15 videos, Shorts skipped)
into `data/sermons.json`. No API key needed.

## Preview locally
```
python3 -m http.server
```
Open http://localhost:8000.

## Deploying
Pushing to `main` runs `.github/workflows/pages.yml`, which publishes to
https://norwinlabs.github.io/LovelaceBaptistSite/ (requires **Settings → Pages → Source: GitHub Actions**).
