#!/usr/bin/env python3
"""Builds the static HTML pages for the Lovelace Baptist Church site.

Edit the content below, then run:  python3 build.py
Shared pieces (header, footer, hero art) live here so every page stays consistent.
"""
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- church facts
NAME = "Lovelace Baptist Church"
STREET = "930 Ryan Road"
CITY = "Fall Branch, TN 37656"
PHONE = "(423) 348-8767"
TEL = "tel:+14233488767"
FB = "https://www.facebook.com/LovelaceBaptistChurch/"
DIRECTIONS = "https://www.google.com/maps/dir/?api=1&amp;destination=930+Ryan+Road,+Fall+Branch,+TN+37656"
GIVE_URL = "https://give.tithe.ly/?formId=33d4d7ea-a119-4d89-b18e-54439591bc53"
MAP_EMBED = "https://www.google.com/maps?q=930+Ryan+Road,+Fall+Branch,+TN+37656&amp;output=embed"

NAV = [("index.html", "Home"), ("about.html", "About"), ("visit.html", "Plan a Visit"),
       ("ministries.html", "Ministries"), ("sermons.html", "Sermons"), ("events.html", "Events"), ("give.html", "Give"), ("contact.html", "Contact")]

# ---------------------------------------------------------------- icons (stroke)
ICONS = {
    "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "music": '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
    "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    "heart": '<path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/>',
    "smile": '<circle cx="12" cy="12" r="10"/><path d="M8 14s1.5 2 4 2 4-2 4-2"/><line x1="9" y1="9" x2="9.01" y2="9"/><line x1="15" y1="9" x2="15.01" y2="9"/>',
    "zap": '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
    "coffee": '<path d="M18 8h1a4 4 0 0 1 0 8h-1"/><path d="M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V8z"/><line x1="6" y1="1" x2="6" y2="4"/><line x1="10" y1="1" x2="10" y2="4"/><line x1="14" y1="1" x2="14" y2="4"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>',
    "arrow": '<line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>',
    "nav": '<polygon points="3 11 22 2 13 21 11 13 3 11"/>',
    "facebook": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
    "cross": '<path d="M12 2v20M6 8h12"/>',
    "home": '<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
    "check": '<polyline points="20 6 9 17 4 12"/>',
    "gift": '<polyline points="20 12 20 22 4 22 4 12"/><rect x="2" y="7" width="20" height="5"/><line x1="12" y1="22" x2="12" y2="7"/><path d="M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7z"/><path d="M12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"/>',
    "mail": '<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>',
    "mobile": '<rect x="5" y="2" width="14" height="20" rx="2" ry="2"/><line x1="12" y1="18" x2="12.01" y2="18"/>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
}


def I(name):
    return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def ic(name):
    return f'<span class="ic">{I(name)}</span>'


# Vector version of the church's heart / cross / needle-and-thread logo mark.
BRAND_MARK = ('<svg class="brand-mark" viewBox="0 0 48 48" aria-hidden="true">'
              '<path d="M26 44 10.4 29.2C5.2 24.2 5.6 15.6 11.6 12.3 16.6 9.6 22.3 11.4 26 15.8 29.7 11.4 35.4 9.6 40.4 12.3 46.4 15.6 46.8 24.2 41.6 29.2Z" fill="#e10600"/>'
              '<path d="M12.6 25.9C7 25.6 3 27.6 3.4 31s6 4.2 6.4 7.8c.3 2.6-2.6 4-5.6 4.8" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>'
              '<path d="M10 25.2c0-1.2 2.6-1.6 5-.8l31.5 1.4L15 27.2c-2.4.8-5 .2-5-.8z" fill="#111"/>'
              '<ellipse cx="12.4" cy="25.8" rx="1.7" ry=".55" fill="#e10600"/>'
              '<rect x="24.4" y="15" width="3.2" height="26.5" rx="1.6" fill="#111"/></svg>')

# ---------------------------------------------------------------- hero illustration
# Layered East Tennessee ridgelines at dusk with a small country church on the hill.
LANDSCAPE = '''<svg class="hero-art" viewBox="0 0 1440 640" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0c1728"/><stop offset=".3" stop-color="#1c3152"/>
  <stop offset=".47" stop-color="#5a5675"/><stop offset=".56" stop-color="#c58d68"/><stop offset=".63" stop-color="#f0c488"/><stop offset="1" stop-color="#f0c488"/>
 </linearGradient>
 <radialGradient id="glow" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(1190 368) scale(520 260)">
  <stop offset="0" stop-color="#ffe2a8" stop-opacity=".85"/><stop offset=".35" stop-color="#f4b978" stop-opacity=".35"/><stop offset="1" stop-color="#f4b978" stop-opacity="0"/>
 </radialGradient>
</defs>
<rect width="1440" height="640" fill="url(#sky)"/>
<g fill="#fff" opacity=".7"><circle cx="1180" cy="70" r="1.3"/><circle cx="1290" cy="120" r="1"/><circle cx="1010" cy="40" r="1.1"/><circle cx="880" cy="95" r=".9"/><circle cx="1370" cy="48" r="1.2"/><circle cx="760" cy="34" r="1"/><circle cx="1110" cy="150" r=".8"/><circle cx="640" cy="80" r=".8"/><circle cx="1240" cy="190" r=".9"/></g>
<rect width="1440" height="640" fill="url(#glow)"/>
<circle cx="1190" cy="374" r="28" fill="#fff1d0"/>
<path fill="#5d5f78" opacity=".55" d="M0 372C120 352 230 330 360 346S600 382 720 362 940 318 1080 330 1320 366 1440 344V640H0Z"/>
<path fill="#3e4a66" d="M0 410C150 386 290 404 430 396S700 370 840 384 1000 410 1100 392 1300 368 1440 386V640H0Z"/>
<g transform="translate(1010 330)">
 <rect x="0" y="54" width="120" height="76" fill="#1f2b40"/>
 <polygon points="-6,58 60,16 126,58" fill="#1f2b40"/>
 <rect x="38" y="24" width="44" height="60" fill="#1f2b40"/>
 <polygon points="34,28 60,-26 86,28" fill="#1f2b40"/>
 <path d="M60 -52v22M52 -44h16" stroke="#e6bd78" stroke-width="3" stroke-linecap="round"/>
 <rect x="52" y="44" width="16" height="22" rx="8" fill="#f6c979" opacity=".9"/>
 <rect x="12" y="76" width="12" height="18" rx="6" fill="#f6c979" opacity=".85"/>
 <rect x="96" y="76" width="12" height="18" rx="6" fill="#f6c979" opacity=".85"/>
 <path d="M52 130v-26a8 8 0 0 1 16 0v26z" fill="#f2b867" opacity=".75"/>
</g>
<path fill="#2b3851" d="M0 452C170 424 330 446 500 438S800 416 960 438 1120 462 1240 448 1380 432 1440 440V640H0Z"/>
<g fill="#22304a">
 <polygon points="880,446 892,410 904,446"/><polygon points="898,446 912,400 926,446"/><polygon points="1180,452 1192,414 1204,452"/><polygon points="1200,452 1214,404 1228,452"/><polygon points="1222,452 1232,422 1242,452"/>
 <polygon points="140,448 152,412 164,448"/><polygon points="160,448 174,398 188,448"/>
</g>
<path fill="#1c273d" d="M0 516C220 486 420 512 640 500S980 474 1180 498 1360 520 1440 510V640H0Z"/>
<path fill="#131d2f" d="M0 584C260 560 540 590 820 572S1240 556 1440 570V640H0Z"/>
</svg>'''


# ---------------------------------------------------------------- layout
def head(title, desc):
    full = f"{NAME} | Sowing God\u2019s Love" if title == "Home" else f"{title} | {NAME}"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0f1b2d">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://lovelacebaptist.com/images/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<script>document.documentElement.className+=" js"</script>
</head>'''


def header(current):
    links = "".join(
        f'<li><a href="{h}"{" aria-current=page" if h == current else ""}>{label}</a></li>'
        for h, label in NAV if h != "index.html")
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
 <div class="topbar"><div class="container">
  <div class="topbar-group"><span>{I("clock")} Sundays 10 AM, 11 AM &amp; 6 PM &middot; Wednesdays 6:30 PM</span><a href="{DIRECTIONS}">{I("pin")} {STREET}, {CITY}</a></div>
  <div class="topbar-group"><a href="give.html">{I("gift")} Give</a><a href="{TEL}">{I("phone")} {PHONE}</a><a href="{FB}">{I("facebook")} Facebook</a></div>
 </div></div>
 <div class="navbar"><div class="container">
  <a class="brand" href="index.html" aria-label="{NAME} home">{BRAND_MARK}<span><span class="brand-name">Lovelace</span><span class="brand-sub">Baptist Church<span class="brand-loc"> &middot; Fall Branch, TN</span></span></span></a>
  <button class="menu-toggle" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span></button>
  <ul class="nav" id="nav">{links}<li><a class="btn btn-primary" href="visit.html">Visit Us</a></li></ul>
 </div></div>
</header>'''


def footer():
    return f'''<footer class="site-footer">
 <div class="container">
  <div class="footer-grid">
   <div class="footer-brand">
    <a class="brand" href="index.html">{BRAND_MARK}<span><span class="brand-name">Lovelace</span><span class="brand-sub">Baptist Church<span class="brand-loc"> &middot; Fall Branch, TN</span></span></span></a>
    <p class="footer-motto">Sowing God&rsquo;s Love</p>
    <p>A Baptist church family gathering on Ryan Road to worship Jesus, open God&rsquo;s Word, and care for one another.</p>
    <div class="social"><a href="{FB}" aria-label="Facebook">{I("facebook")}</a><a href="{TEL}" aria-label="Call the church">{I("phone")}</a><a href="{DIRECTIONS}" aria-label="Directions">{I("nav")}</a></div>
   </div>
   <div><h4>Visit</h4><ul class="footer-list"><li>{STREET}<br>{CITY}</li><li><a href="{TEL}">{PHONE}</a></li><li><a href="{DIRECTIONS}">Get directions &rarr;</a></li></ul></div>
   <div><h4>Gather</h4><ul class="footer-list"><li><b>Sunday School</b><br>Sundays, 10:00 AM</li><li><b>Worship</b><br>Sundays, 11:00 AM</li><li><b>Evening Service</b><br>Sundays, 6:00 PM</li><li><b>Bible Study</b><br>Wednesdays, 6:30 PM</li></ul></div>
   <div><h4>Explore</h4><ul class="footer-list">{"".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV)}</ul></div>
  </div>
  <div class="footer-bottom"><span>&copy; 2026 {NAME}. All rights reserved.</span><span>Managed by <a href="https://norwinlabs.com" target="_blank" rel="noopener">Norwin Labs</a></span></div>
 </div>
</footer>
<script src="js/main.js"></script>
</body>
</html>'''


def page_hero(title, sub, crumb):
    return f'''<section class="page-hero">{LANDSCAPE}
 <div class="container">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span>{crumb}</span></nav>
  <h1>{title}</h1><p>{sub}</p>
 </div>
</section>'''


def cta():
    return f'''<section class="section-sm"><div class="container">
 <div class="cta reveal">
  <div><h2>Join us this Sunday</h2><p>Sunday School 10:00 AM &middot; Worship 11:00 AM &middot; Evening Service 6:00 PM</p></div>
  <div class="btn-row"><a class="btn btn-primary" href="visit.html">Plan Your Visit {I("arrow")}</a><a class="btn btn-ghost" href="{DIRECTIONS}">Directions</a></div>
 </div>
</div></section>'''


def write(fn, title, desc, body, current=None, hero=None):
    html = head(title, desc) + header(current or fn) + f'\n<main id="main">\n{hero or ""}\n{body}\n</main>\n' + footer()
    with open(fn, "w") as f:
        f.write(html)


# ---------------------------------------------------------------- Home
PHOTOS = {  # name: (alt text, height at 2400w)
    "steeple-mountain": "Lovelace Baptist Church&rsquo;s white steeple against the mountains and a blue sky",
    "church-front": "Aerial view of the front of Lovelace Baptist Church and its parking lot",
    "valley-view": "The church nestled in the valley below the mountain, with the cemetery nearby",
    "grounds-gazebo": "The church grounds, cemetery, and gazebo with the mountain behind",
    "lane-aerial": "Looking down the lane toward the church and cemetery from above",
    "cemetery-woods": "The church cemetery at the edge of the woods",
    "cemetery-edge": "Headstones along the edge of the cemetery and the winter woods",
    "winter-woods": "Bare winter woods on the church property",
    "evergreens": "Evergreens and open field near the church",
}
HERO_PHOTOS = ["steeple-mountain", "church-front", "valley-view", "grounds-gazebo"]

def srcset(name):
    return ", ".join(f"images/photos/{name}-{w}.webp {w}w" for w in (640, 1280, 2400))

def hero_slides():
    out = []
    for i, n in enumerate(HERO_PHOTOS):
        if i == 0:
            attrs = f'srcset="{srcset(n)}" src="images/photos/{n}-1280.jpg" fetchpriority="high" alt=""'
        else:
            attrs = f'data-srcset="{srcset(n)}" alt=""'
        out.append(f'<img class="hero-slide{" is-active" if i == 0 else ""}" sizes="100vw" {attrs}>')
    return '<div class="hero-slides" aria-hidden="true">' + "".join(out) + "</div>"

home_hero = f'''<section class="hero hero-photo">{hero_slides()}
 <div class="container"><div class="hero-content">
  <span class="eyebrow">Fall Branch, Tennessee</span>
  <h1>Sowing<br><em class="accent">God&rsquo;s Love</em></h1>
  <p>For more than 140 years, Lovelace Baptist Church has gathered on Ryan Road to worship Jesus, open God&rsquo;s Word, and sow His love in our community. There&rsquo;s a place for you here.</p>
  <div class="btn-row"><a class="btn btn-primary" href="visit.html">Plan Your Visit {I("arrow")}</a><a class="btn btn-ghost" href="about.html">Our Story</a></div>
 </div></div>
</section>
<div class="times"><div class="container"><div class="times-card reveal">
 <div class="time">{ic("book")}<div><div class="time-label">Sunday School</div><div class="time-value">10:00 AM</div><div class="time-day">Every Sunday</div></div></div>
 <div class="time">{ic("cross")}<div><div class="time-label">Worship Services</div><div class="time-value">11 AM &amp; 6 PM</div><div class="time-day">Every Sunday</div></div></div>
 <div class="time">{ic("users")}<div><div class="time-label">Bible Study</div><div class="time-value">6:30 PM</div><div class="time-day">Every Wednesday</div></div></div>
 <div class="time">{ic("pin")}<div><div class="time-label">Find Us</div><div class="time-value">{STREET}<br>Fall Branch, TN</div><a href="{DIRECTIONS}">Get directions &rarr;</a></div></div>
</div></div></div>'''

home = f'''
<section class="section"><div class="container split">
 <div class="reveal">
  <img class="welcome-logo" src="images/logo.png" width="900" height="816" alt="Lovelace Baptist Church logo: a red heart with a cross formed by a threaded needle">
  <span class="eyebrow">Welcome</span>
  <h2>There&rsquo;s a place for you at Lovelace</h2>
  <p class="lead">Whether you grew up in church or you&rsquo;re just beginning to ask questions about faith, we&rsquo;d be glad to have you with us.</p>
  <p>We&rsquo;re a Baptist congregation in Fall Branch. Our Sundays center on Bible teaching, heartfelt worship, and the simple joy of being together as a church family.</p>
  <p class="signature">&mdash; Pastor Kyle Scott &amp; your Lovelace Baptist family</p>
 </div>
 <div class="panel reveal d1">
  <span class="eyebrow">Our Heritage</span>
  <div class="big-year">1880</div>
  <p style="color:rgba(255,255,255,.8);margin-top:10px">The year our congregation took the Lovelace name &mdash; and we&rsquo;ve been serving this community ever since.</p>
  <ul class="facts">
   <li><b>Roots</b><span>Began as a Sabbath school at Cave Springs</span></li>
   <li><b>1976</b><span>Rebuilt with faith after a fire</span></li>
   <li><b>1977</b><span>Our current sanctuary dedicated</span></li>
  </ul>
 </div>
</div></section>

<section class="motto"><div class="container">
 <div class="motto-head reveal">
  {BRAND_MARK}
  <span class="eyebrow">Our Mission</span>
  <h2><em>Sowing God&rsquo;s Love</em></h2>
  <p>Our logo shows a needle and thread forming a cross through a heart. Like thread drawn through cloth, we want the love of Jesus to run through everything we do &mdash; stitching hearts to Him and to one another.</p>
 </div>
 <div class="motto-grid">
  <div class="motto-item reveal">{ic("heart")}<h3>In our church family</h3><p>Caring for one another through prayer, fellowship, and a helping hand.</p></div>
  <div class="motto-item reveal d1">{ic("home")}<h3>In Fall Branch</h3><p>Being good neighbors and sharing the hope of Jesus right here at home.</p></div>
  <div class="motto-item reveal d2">{ic("globe")}<h3>Around the world</h3><p>Supporting missions so the gospel reaches every nation.</p></div>
 </div>
</div></section>

<section class="section bg-cream"><div class="container">
 <div class="section-head center reveal"><span class="eyebrow">What to Expect</span><h2>Simple, sincere, centered on Christ</h2><p>Visiting a new church can feel like a big step. Here&rsquo;s what you&rsquo;ll find when you walk through our doors.</p></div>
 <div class="cards">
  <div class="card reveal">{ic("heart")}<h3>A Warm Welcome</h3><p>Friendly faces will be glad to meet you, answer questions, and help you find your way.</p></div>
  <div class="card reveal d1">{ic("book")}<h3>Bible-Centered Teaching</h3><p>Preaching and Sunday School classes that open the Scriptures and apply them to everyday life.</p></div>
  <div class="card reveal d2">{ic("smile")}<h3>Come As You Are</h3><p>There&rsquo;s no dress code. Jeans or Sunday best &mdash; you&rsquo;ll fit right in.</p></div>
 </div>
</div></section>

<section class="section"><div class="container">
 <div class="section-head reveal" style="display:flex;justify-content:space-between;align-items:flex-end;gap:30px;max-width:none;flex-wrap:wrap">
  <div style="max-width:620px"><span class="eyebrow">Ministries</span><h2>Grow, serve, and belong</h2><p>From the youngest children to our senior saints, there&rsquo;s a place for every age to grow in faith.</p></div>
  <a class="btn btn-outline" href="ministries.html">All Ministries {I("arrow")}</a>
 </div>
 <div class="tiles reveal">
  <div class="tile">{ic("smile")}<div><h3>Children</h3><p>Bible-centered teaching and activities for kids.</p></div></div>
  <div class="tile">{ic("zap")}<div><h3>Youth</h3><p>Helping students grow in faith and friendship.</p></div></div>
  <div class="tile">{ic("coffee")}<div><h3>Young Adults</h3><p>Fellowship and discipleship for the next generation.</p></div></div>
  <div class="tile">{ic("book")}<div><h3>Adult Bible Study</h3><p>Sunday mornings and Wednesday evenings in the Word.</p></div></div>
  <div class="tile">{ic("music")}<div><h3>Music &amp; Choir</h3><p>Lifting our voices together in praise.</p></div></div>
  <div class="tile">{ic("globe")}<div><h3>Missions</h3><p>Sharing the gospel near and far.</p></div></div>
 </div>
</div></section>

<section class="verse"><div class="container reveal">
 <blockquote>And let us not be weary in well doing: for in due season we shall reap, if we faint not.</blockquote>
 <cite>Galatians 6:9</cite>
</div></section>

<section class="section bg-cream"><div class="container">
 <div class="visit reveal">
  <div class="visit-body">
   <span class="eyebrow">Plan Your Visit</span>
   <h2>We&rsquo;d love to see you Sunday</h2>
   <p class="muted">Arrive a few minutes early and someone will be happy to help you find your way.</p>
   <ul class="contact-list">
    <li>{ic("pin")}<div><small>Address</small><a href="{DIRECTIONS}">{STREET}, {CITY}</a></div></li>
    <li>{ic("clock")}<div><small>Sundays</small>Sunday School 10:00 AM &middot; Worship 11:00 AM &amp; 6:00 PM</div></li>
    <li>{ic("phone")}<div><small>Call</small><a href="{TEL}">{PHONE}</a></div></li>
   </ul>
   <div class="btn-row"><a class="btn btn-primary" href="visit.html">Plan Your Visit {I("arrow")}</a><a class="btn btn-outline" href="{DIRECTIONS}">Directions</a></div>
  </div>
  <iframe class="map" title="Map to {NAME}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{MAP_EMBED}"></iframe>
 </div>
</div></section>'''
write("index.html", "Home",
      "Lovelace Baptist Church: Sowing God's Love in Fall Branch, Tennessee. Sunday School 10 AM, Worship 11 AM, Evening Service 6 PM, Wednesday Bible Study 6:30 PM. You're welcome here.",
      home, hero=home_hero)

# ---------------------------------------------------------------- About
about = f'''
<section class="section"><div class="container split even">
 <div class="reveal">
  <span class="eyebrow">Our Story</span>
  <h2>More than a century on Ryan Road</h2>
  <p class="lead">Generations of families have worshiped, prayed, married, and grown up in faith at Lovelace Baptist Church.</p>
  <p>What started as a small Sabbath school at Cave Springs grew into the congregation that took the Lovelace name in 1880. Through seasons of growth and hardship &mdash; including a fire in 1976 &mdash; God has kept this church family together, and in 1977 we dedicated the building where we worship today.</p>
  <p>Today we&rsquo;re a Baptist church committed to the same things that have always mattered here: the gospel of Jesus Christ, the teaching of God&rsquo;s Word, and loving our neighbors in Fall Branch and beyond. Our motto says it simply: <strong>Sowing God&rsquo;s Love</strong>.</p>
 </div>
 <ol class="timeline reveal d1">
  <li><div class="tl-year">Early days</div><h3>A Sabbath school at Cave Springs</h3><p>Neighbors gather to study the Bible together &mdash; the seed of our church.</p></li>
  <li><div class="tl-year">1880</div><h3>Lovelace Baptist Church</h3><p>The congregation takes the Lovelace name.</p></li>
  <li><div class="tl-year">1976</div><h3>Rising from the ashes</h3><p>After a fire, the church family rebuilds together.</p></li>
  <li><div class="tl-year">1977</div><h3>A new home</h3><p>Our current building is dedicated to the glory of God.</p></li>
  <li><div class="tl-year">Today</div><h3>Still gathering, still growing</h3><p>Worshiping every Sunday and Wednesday on Ryan Road.</p></li>
 </ol>
</div></section>

<section class="section bg-cream"><div class="container">
 <div class="section-head center reveal"><span class="eyebrow">What We Believe</span><h2>Historic Baptist convictions</h2><p>As a Baptist church, we hold to the core truths that Baptists have cherished for generations.</p></div>
 <div class="beliefs">
  <div class="belief reveal"><h3>The Bible</h3><p>Scripture is God&rsquo;s inspired, trustworthy Word and our authority for faith and life.</p></div>
  <div class="belief reveal d1"><h3>God</h3><p>There is one true and living God, eternally existing as Father, Son, and Holy Spirit.</p></div>
  <div class="belief reveal"><h3>Jesus Christ</h3><p>Jesus is the Son of God, who died for our sins, rose bodily from the grave, and will return.</p></div>
  <div class="belief reveal d1"><h3>Salvation</h3><p>Salvation is a gift of God&rsquo;s grace, received through faith in Jesus Christ alone.</p></div>
  <div class="belief reveal"><h3>Baptism &amp; the Lord&rsquo;s Supper</h3><p>Believers are baptized by immersion, and the church remembers Christ&rsquo;s death at the Lord&rsquo;s Supper.</p></div>
  <div class="belief reveal d1"><h3>The Church</h3><p>The local church is a family of baptized believers, gathered to worship, grow, and share the gospel.</p></div>
 </div>
</div></section>

<section class="section bg-cream"><div class="container">
 <div class="section-head center reveal"><span class="eyebrow">Our Home</span><h2>Around the church</h2><p>Our building, grounds, and cemetery on Ryan Road, tucked into the hills of Fall Branch.</p></div>
 <div class="gallery reveal">
  <a class="gallery-item" href="images/photos/steeple-mountain-2400.webp" data-alt="{PHOTOS["steeple-mountain"]}"><img src="images/photos/steeple-mountain-640.webp" srcset="images/photos/steeple-mountain-640.webp 640w, images/photos/steeple-mountain-1280.webp 1280w" sizes="(max-width:700px) 50vw, 33vw" width="640" height="360" alt="{PHOTOS["steeple-mountain"]}" loading="lazy"></a>
  <a class="gallery-item" href="images/photos/church-front-2400.webp" data-alt="{PHOTOS["church-front"]}"><img src="images/photos/church-front-640.webp" srcset="images/photos/church-front-640.webp 640w, images/photos/church-front-1280.webp 1280w" sizes="(max-width:700px) 50vw, 33vw" width="640" height="360" alt="{PHOTOS["church-front"]}" loading="lazy"></a>
  <a class="gallery-item" href="images/photos/valley-view-2400.webp" data-alt="{PHOTOS["valley-view"]}"><img src="images/photos/valley-view-640.webp" srcset="images/photos/valley-view-640.webp 640w, images/photos/valley-view-1280.webp 1280w" sizes="(max-width:700px) 50vw, 33vw" width="640" height="360" alt="{PHOTOS["valley-view"]}" loading="lazy"></a>
  <a class="gallery-item" href="images/photos/grounds-gazebo-2400.webp" data-alt="{PHOTOS["grounds-gazebo"]}"><img src="images/photos/grounds-gazebo-640.webp" srcset="images/photos/grounds-gazebo-640.webp 640w, images/photos/grounds-gazebo-1280.webp 1280w" sizes="(max-width:700px) 50vw, 33vw" width="640" height="360" alt="{PHOTOS["grounds-gazebo"]}" loading="lazy"></a>
  <a class="gallery-item" href="images/photos/lane-aerial-2400.webp" data-alt="{PHOTOS["lane-aerial"]}"><img src="images/photos/lane-aerial-640.webp" srcset="images/photos/lane-aerial-640.webp 640w, images/photos/lane-aerial-1280.webp 1280w" sizes="(max-width:700px) 50vw, 33vw" width="640" height="360" alt="{PHOTOS["lane-aerial"]}" loading="lazy"></a>
  <a class="gallery-item" href="images/photos/cemetery-woods-2400.webp" data-alt="{PHOTOS["cemetery-woods"]}"><img src="images/photos/cemetery-woods-640.webp" srcset="images/photos/cemetery-woods-640.webp 640w, images/photos/cemetery-woods-1280.webp 1280w" sizes="(max-width:700px) 50vw, 33vw" width="640" height="360" alt="{PHOTOS["cemetery-woods"]}" loading="lazy"></a>
  <a class="gallery-item" href="images/photos/cemetery-edge-2400.webp" data-alt="{PHOTOS["cemetery-edge"]}"><img src="images/photos/cemetery-edge-640.webp" srcset="images/photos/cemetery-edge-640.webp 640w, images/photos/cemetery-edge-1280.webp 1280w" sizes="(max-width:700px) 50vw, 33vw" width="640" height="360" alt="{PHOTOS["cemetery-edge"]}" loading="lazy"></a>
  <a class="gallery-item" href="images/photos/winter-woods-2400.webp" data-alt="{PHOTOS["winter-woods"]}"><img src="images/photos/winter-woods-640.webp" srcset="images/photos/winter-woods-640.webp 640w, images/photos/winter-woods-1280.webp 1280w" sizes="(max-width:700px) 50vw, 33vw" width="640" height="360" alt="{PHOTOS["winter-woods"]}" loading="lazy"></a>
  <a class="gallery-item" href="images/photos/evergreens-2400.webp" data-alt="{PHOTOS["evergreens"]}"><img src="images/photos/evergreens-640.webp" srcset="images/photos/evergreens-640.webp 640w, images/photos/evergreens-1280.webp 1280w" sizes="(max-width:700px) 50vw, 33vw" width="640" height="360" alt="{PHOTOS["evergreens"]}" loading="lazy"></a>
 </div>
</div></section>
<dialog class="lightbox" aria-label="Photo viewer"><button class="lb-close" aria-label="Close">&times;</button><button class="lb-prev" aria-label="Previous photo">&#8249;</button><img alt=""><button class="lb-next" aria-label="Next photo">&#8250;</button></dialog>

<section class="section"><div class="container">
 <div class="split">
  <div class="reveal">
   <span class="eyebrow">Our Pastor</span>
   <h2>Pastor Kyle Scott</h2>
   <p class="lead">Pastor Kyle Scott leads our church family in preaching, teaching, and caring for one another.</p>
   <p>Pastor Scott would love to meet you. Stop by on a Sunday, or call the church office to set up a time to talk.</p>
   <div class="btn-row" style="margin-top:28px"><a class="btn btn-primary" href="{TEL}">{I("phone")} {PHONE}</a></div>
  </div>
  <div class="reveal d1">
   <div class="logo-card">
    <img src="images/logo.png" width="900" height="816" alt="Lovelace Baptist Church logo: a red heart with a cross formed by a threaded needle" loading="lazy">
    <p class="logo-card-motto">Sowing God&rsquo;s Love</p>
    <p class="muted">A Baptist church in Fall Branch, Tennessee</p>
   </div>
  </div>
 </div>
</div></section>
{cta()}'''
write("about.html", "About", "The story and beliefs of Lovelace Baptist Church, serving Fall Branch, Tennessee since 1880.",
      about, hero=page_hero("Our Story", "A Baptist church family in Fall Branch, Tennessee &mdash; rooted in God&rsquo;s Word since 1880.", "About"))

# ---------------------------------------------------------------- Visit
visit = f'''
<section class="section"><div class="container">
 <div class="section-head center reveal"><span class="eyebrow">Service Times</span><h2>Gather with us</h2><p>Every week, we meet to study the Bible, worship together, and pray.</p></div>
 <div class="cards four">
  <div class="card reveal">{ic("book")}<h3>Sunday School</h3><p><strong style="color:var(--accent);font-size:1.1rem">Sundays &middot; 10:00 AM</strong><br>Bible study classes for all ages.</p></div>
  <div class="card reveal d1">{ic("cross")}<h3>Worship Service</h3><p><strong style="color:var(--accent);font-size:1.1rem">Sundays &middot; 11:00 AM</strong><br>Singing, prayer, preaching, and the Lord&rsquo;s Supper.</p></div>
  <div class="card reveal d1">{ic("clock")}<h3>Evening Service</h3><p><strong style="color:var(--accent);font-size:1.1rem">Sundays &middot; 6:00 PM</strong><br>Close the Lord&rsquo;s Day with evening worship and preaching.</p></div>
  <div class="card reveal d2">{ic("users")}<h3>Bible Study</h3><p><strong style="color:var(--accent);font-size:1.1rem">Wednesdays &middot; 6:30 PM</strong><br>A midweek time to dig deeper and pray together.</p></div>
 </div>
</div></section>

<section class="section bg-cream"><div class="container split">
 <div class="reveal">
  <span class="eyebrow">Your First Visit</span>
  <h2>What to expect on Sunday</h2>
  <p class="lead">We know visiting somewhere new can feel a little uncertain. Here are a few answers to help you feel at home.</p>
  <div class="faq" style="margin-top:30px">
   <details open><summary>What should I wear?</summary><p>Come as you are. You&rsquo;ll see everything from jeans to Sunday best &mdash; what matters is that you&rsquo;re here.</p></details>
   <details><summary>Is there something for my kids?</summary><p>Absolutely. Children are welcome in our services, and we have classes for children during Sunday School. Just ask when you arrive.</p></details>
   <details><summary>What happens during the worship service?</summary><p>Our 11:00 AM service includes congregational singing, prayer, Bible-centered preaching, and the Lord&rsquo;s Supper. We gather again Sunday evenings at 6:00 PM.</p></details>
   <details><summary>Do I need to be a member to attend?</summary><p>Not at all. Everyone is welcome at every gathering &mdash; members, guests, and the simply curious.</p></details>
   <details><summary>Can I talk to someone before I come?</summary><p>Of course. Call the church at <a href="{TEL}">{PHONE}</a>. Office hours are by appointment.</p></details>
  </div>
 </div>
 <div class="panel reveal d1">
  <span class="eyebrow">Sunday Morning</span>
  <h3 style="font-size:2rem">Your first Sunday, step by step</h3>
  <ol class="steps">
   <li><b>Arrive a little early</b>Come a few minutes before 10:00 AM for Sunday School or 11:00 AM for worship.</li>
   <li><b>Say hello</b>A friendly face will greet you and help you find a class or a seat.</li>
   <li><b>Worship with us</b>Sing, pray, and hear a message from God&rsquo;s Word.</li>
   <li style="padding-bottom:0"><b>Stay a while</b>We&rsquo;d love to meet you and answer any questions after the service.</li>
  </ol>
 </div>
</div></section>

<section class="verse"><div class="container reveal">
 <blockquote>I was glad when they said unto me, Let us go into the house of the <span style="font-variant:small-caps">Lord</span>.</blockquote>
 <cite>Psalm 122:1</cite>
</div></section>

<section class="section"><div class="container">
 <div class="section-head reveal"><span class="eyebrow">Location</span><h2>Finding us</h2><p>We&rsquo;re located at <strong>{STREET}, {CITY}</strong>. <a href="{DIRECTIONS}">Open directions in Google Maps &rarr;</a></p></div>
 <div class="map-frame reveal"><iframe class="map" title="Map to {NAME}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{MAP_EMBED}"></iframe></div>
</div></section>'''
write("visit.html", "Plan a Visit", "Plan your visit to Lovelace Baptist Church: service times, what to expect, and directions to 930 Ryan Road, Fall Branch, TN.",
      visit, hero=page_hero("Plan Your Visit", "Service times, what to expect, and how to find us. We can&rsquo;t wait to meet you.", "Plan a Visit"))

# ---------------------------------------------------------------- Ministries
ministries = f'''
<section class="section"><div class="container">
 <div class="section-head center reveal"><span class="eyebrow">Ministries</span><h2>A place for every age and stage</h2><p>Faith grows best in community. Find your place to learn, serve, and belong.</p></div>
 <div class="cards">
  <div class="card reveal">{ic("smile")}<h3>Children</h3><p>Bible stories, songs, and caring teachers who help kids know and love Jesus from an early age.</p></div>
  <div class="card reveal d1">{ic("zap")}<h3>Youth</h3><p>A welcoming place for students to ask big questions, build friendships, and grow in their faith.</p></div>
  <div class="card reveal d2">{ic("coffee")}<h3>Young Adults</h3><p>Fellowship and discipleship for young adults navigating work, family, and faith.</p></div>
  <div class="card reveal">{ic("book")}<h3>Adult Bible Study</h3><p>Sunday School at 10:00 AM and Wednesday Bible study at 6:30 PM &mdash; digging into God&rsquo;s Word together.</p></div>
  <div class="card reveal d1">{ic("music")}<h3>Music &amp; Choir</h3><p>Our choir and congregational singing help lead the church in heartfelt praise every Sunday.</p></div>
  <div class="card reveal d2">{ic("globe")}<h3>Missions &amp; Outreach</h3><p>Serving our neighbors and supporting the spread of the gospel through missions near and far.</p></div>
 </div>
</div></section>
{cta()}'''
write("ministries.html", "Ministries", "Ministries at Lovelace Baptist Church: children, youth, young adults, adult Bible study, music and choir, and missions.",
      ministries, hero=page_hero("Ministries", "Opportunities for every age to grow in faith, build friendships, and serve.", "Ministries"))

# ---------------------------------------------------------------- Events
events = f'''
<section class="section"><div class="container">
 <div class="section-head reveal"><span class="eyebrow">Church Calendar</span><h2>What&rsquo;s happening at Lovelace</h2><p>Tap any day to see what&rsquo;s planned. Weekly gatherings and special events are all here.</p></div>
 <div id="calendar" class="cal-wrap"><noscript><p>Turn on JavaScript to view the calendar, or call {PHONE} for event details.</p></noscript></div>
</div></section>
<script src="js/calendar.js" defer></script>

<section class="section bg-cream"><div class="container">
 <div class="split even">
  <div class="reveal">
   <span class="eyebrow">Special Events</span>
   <h2>Stay in the loop</h2>
   <p class="lead">Revivals, homecomings, holiday services, and church family gatherings are announced on our Facebook page and during Sunday worship.</p>
   <div class="btn-row" style="margin-top:26px"><a class="btn btn-primary" href="{FB}">{I("facebook")} Follow on Facebook</a><a class="btn btn-outline" href="{TEL}">Call {PHONE}</a></div>
  </div>
  <div class="panel reveal d1">
   <span class="eyebrow">This Week</span>
   <h3 style="font-size:2rem">Join us at Lovelace</h3>
   <ul class="facts">
    <li><b>Sun</b><span>Sunday School 10:00 AM<br>Worship 11:00 AM<br>Evening Service 6:00 PM</span></li>
    <li><b>Wed</b><span>Bible Study 6:30 PM</span></li>
    <li><b>Where</b><span>{STREET}<br>{CITY}</span></li>
   </ul>
  </div>
 </div>
</div></section>'''
write("events.html", "Events", "Church calendar, weekly schedule and special events at Lovelace Baptist Church in Fall Branch, Tennessee.",
      events, hero=page_hero("Gather With Us", "Our weekly rhythm of worship, study, and prayer &mdash; plus special events throughout the year.", "Events"))

# ---------------------------------------------------------------- Sermons
sermons = f'''
<section class="section"><div class="container">
 <div id="sermons" data-facebook="{FB}"><noscript><p>Turn on JavaScript to watch sermons here.</p></noscript></div>
</div></section>
<script src="js/sermons.js" defer></script>
{cta()}'''
write("sermons.html", "Sermons", "Watch the latest sermons from Lovelace Baptist Church in Fall Branch, Tennessee.",
      sermons, hero=page_hero("Sermons", "Missed a Sunday or want to hear a message again? Watch our latest sermons here.", "Sermons"))

# ---------------------------------------------------------------- Contact
contact = f'''
<section class="section"><div class="container">
 <div class="cards">
  <div class="card reveal">{ic("pin")}<h3>Visit</h3><p>{STREET}<br>{CITY}</p><a class="text-link" href="{DIRECTIONS}">Get directions {I("arrow")}</a></div>
  <div class="card reveal d1">{ic("phone")}<h3>Call</h3><p><a href="{TEL}" style="color:var(--ink);text-decoration:none;font-weight:600">{PHONE}</a><br>Office hours by appointment</p><a class="text-link" href="{TEL}">Call now {I("arrow")}</a></div>
  <div class="card reveal d2">{ic("facebook")}<h3>Follow</h3><p>News, photos, and announcements from our church family.</p><a class="text-link" href="{FB}">Visit our Facebook {I("arrow")}</a></div>
 </div>
</div></section>
<section class="section" style="padding-top:0"><div class="container">
 <div class="map-frame reveal"><iframe class="map" title="Map to {NAME}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{MAP_EMBED}"></iframe></div>
</div></section>'''
write("contact.html", "Contact", "Contact Lovelace Baptist Church at 930 Ryan Road, Fall Branch, TN 37656, or call (423) 348-8767.",
      contact, hero=page_hero("Contact Us", "We&rsquo;d love to hear from you. Reach out with questions, prayer requests, or to plan a visit.", "Contact"))

# ---------------------------------------------------------------- Give
give = f'''
<section class="section"><div class="container split">
 <div class="reveal">
  <span class="eyebrow">Give Online</span>
  <h2>Giving made simple</h2>
  <p class="lead">Your tithes and offerings help us keep sowing God&rsquo;s love. They support the worship, teaching, and ministries of Lovelace Baptist Church, and help share the gospel in Fall Branch and around the world.</p>
  <p>Give securely online through Tithe.ly from any phone, tablet, or computer. Tap the button below, or scan the QR code with your phone&rsquo;s camera.</p>
  <div class="btn-row" style="margin-top:30px"><a class="btn btn-primary" href="{GIVE_URL}" target="_blank" rel="noopener">{I("gift")} Give Online</a></div>
  <p class="secure-note">{I("lock")} Secure giving powered by Tithe.ly</p>
 </div>
 <div class="qr-card reveal d1">
  <span class="eyebrow">Scan to Give</span>
  <a href="{GIVE_URL}" target="_blank" rel="noopener" aria-label="Open the online giving page"><img src="images/give-qr.png" width="600" height="599" alt="QR code linking to Lovelace Baptist Church online giving"></a>
  <p>Point your phone&rsquo;s camera at the code to open our giving page.</p>
 </div>
</div></section>

<section class="section bg-cream"><div class="container">
 <div class="section-head center reveal"><span class="eyebrow">Ways to Give</span><h2>Choose what works for you</h2></div>
 <div class="cards">
  <div class="card reveal">{ic("mobile")}<h3>Online</h3><p>Give a one-time gift or set up recurring giving anytime through our secure Tithe.ly page.</p><a class="text-link" href="{GIVE_URL}" target="_blank" rel="noopener">Give now {I("arrow")}</a></div>
  <div class="card reveal d1">{ic("cross")}<h3>In Person</h3><p>Bring your tithes and offerings with you to Sunday worship.</p><a class="text-link" href="visit.html">Service times {I("arrow")}</a></div>
  <div class="card reveal d2">{ic("mail")}<h3>By Mail</h3><p>Mail a check payable to Lovelace Baptist Church at {STREET}, {CITY}.</p><a class="text-link" href="{TEL}">Questions? Call us {I("arrow")}</a></div>
 </div>
</div></section>

<section class="verse"><div class="container reveal">
 <blockquote>Every man according as he purposeth in his heart, so let him give; not grudgingly, or of necessity: for God loveth a cheerful giver.</blockquote>
 <cite>2 Corinthians 9:7</cite>
</div></section>'''
write("give.html", "Give", "Give online to Lovelace Baptist Church in Fall Branch, Tennessee. Scan the QR code or give securely through Tithe.ly.",
      give, hero=page_hero("Give", "Thank you for your generosity. Every gift helps us worship, serve, and share the hope of Jesus.", "Give"))

# ---------------------------------------------------------------- 404
write("404.html", "Page Not Found", "Page not found.", "", current="",
      hero=f'''<section class="page-hero" style="min-height:80vh;display:flex;align-items:center">{LANDSCAPE}
 <div class="container"><span class="eyebrow">404</span><h1>This page has wandered off</h1>
 <p style="margin-bottom:30px">The page you&rsquo;re looking for doesn&rsquo;t exist, but you&rsquo;re always welcome here.</p>
 <div class="btn-row"><a class="btn btn-primary" href="index.html">Back to Home</a><a class="btn btn-ghost" href="visit.html">Plan a Visit</a></div></div>
</section>''')

print("Built:", ", ".join(h for h, _ in NAV), "+ 404.html")
