# Lovelace Baptist Church website

Static site for Lovelace Baptist Church (Fall Branch, TN), hosted on GitHub Pages.

## Editing content
All page content lives in **`build.py`** (church facts are at the top). After editing, regenerate the pages:

```
python3 build.py
```

Then commit the updated `.html` files. Styles are in `css/style.css`; menu and scroll effects in `js/main.js`.

## Preview locally
```
python3 -m http.server
```
Open http://localhost:8000.

## Deploying
Pushing to `main` runs `.github/workflows/pages.yml`, which publishes to
https://norwinlabs.github.io/LovelaceBaptistSite/ (requires **Settings → Pages → Source: GitHub Actions**).
