"""Shared components for the SATH Tours static site generator."""
from html import escape as _e
from data_content import *
from data_images import IMAGES

def e(s): return _e(str(s), quote=True)

ICONS = {
 "phone":'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "mail":'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>',
 "whatsapp":'<path d="M3.5 20.5l1.3-4.4A8.5 8.5 0 1 1 8 19.3z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.5-2-1-1 .8c-1-.4-2-1.4-2.4-2.4l.8-1-1-2z"/>',
 "instagram":'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".9" fill="currentColor" stroke="none"/>',
 "pin":'<path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "calendar":'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "users":'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.7a3.5 3.5 0 0 1 0 6.6M18 14a6 6 0 0 1 3.5 6"/>',
 "user":'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "shield":'<path d="M12 3l7 3v5c0 5-3 8.5-7 10-4-1.5-7-5-7-10V6z"/><path d="m9 12 2 2 4-4"/>',
 "headset":'<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="2"/><rect x="17" y="14" width="4" height="6" rx="2"/><path d="M19 20c0 1-2 2-5 2"/>',
 "car":'<path d="M5 17v2M19 17v2M3 12l2-5a2 2 0 0 1 2-1h10a2 2 0 0 1 2 1l2 5v5H3z"/><path d="M3 12h18"/><circle cx="7.5" cy="14.5" r="1"/><circle cx="16.5" cy="14.5" r="1"/>',
 "compass":'<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
 "check":'<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 "x":'<path d="M6 6l12 12M18 6 6 18"/>',
 "chev-down":'<path d="m6 9 6 6 6-6"/>',
 "chev-right":'<path d="m9 6 6 6-6 6"/>',
 "chev-left":'<path d="m15 6-6 6 6 6"/>',
 "chev-up":'<path d="m6 15 6-6 6 6"/>',
 "arrow-right":'<path d="M5 12h14M13 6l6 6-6 6"/>',
 "arrow-up":'<path d="M12 19V5M6 11l6-6 6 6"/>',
 "heart":'<path d="M12 20s-8-4.6-8-10.5A4.5 4.5 0 0 1 12 7a4.5 4.5 0 0 1 8 2.5C20 15.4 12 20 12 20z"/>',
 "comment":'<path d="M4 5h16v11H9l-5 4z"/>',
 "send":'<path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/>',
 "bookmark":'<path d="M6 3h12v18l-6-4-6 4z"/>',
 "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "bed":'<path d="M3 18V7M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="1.5"/>',
 "utensils":'<path d="M7 3v8M4 3v5a3 3 0 0 0 3 3 3 3 0 0 0 3-3V3M7 11v10M17 3c-2 2-3 5-3 8h3v10"/>',
 "leaf":'<path d="M5 19C5 10 10 5 20 4c0 10-5 15-14 15zM5 19c3-5 6-8 10-10"/>',
 "mountain":'<path d="m3 19 6-10 4 6 2-3 6 7z"/>',
 "waves":'<path d="M3 9c2 0 2-2 4.5-2S10 9 12 9s2.5-2 4.5-2S19 9 21 9M3 14c2 0 2-2 4.5-2S10 14 12 14s2.5-2 4.5-2S19 14 21 14M3 19c2 0 2-2 4.5-2S10 19 12 19s2.5-2 4.5-2S19 19 21 19"/>',
 "paw":'<circle cx="7" cy="10" r="1.8"/><circle cx="11" cy="6.5" r="1.8"/><circle cx="16" cy="7" r="1.8"/><circle cx="19" cy="11.5" r="1.8"/><path d="M8 18c0-3 2-5 4-5s5 2 5 5c0 2-2 2.5-4.5 2.5S8 20 8 18z"/>',
 "landmark":'<path d="M3 9l9-5 9 5M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18"/>',
 "star":'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "menu":'<path d="M4 7h16M4 12h16M4 17h16"/>',
 "filter":'<path d="M4 6h16M7 12h10M10 18h4"/>',
 "plane":'<path d="M2 13l20-8-8 20-3-8z"/>',
 "train":'<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M8 21l2-4M16 21l-2-4"/><circle cx="9" cy="14" r=".8"/><circle cx="15" cy="14" r=".8"/>',
 "camera":'<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 "sun":'<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>',
 "globe":'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
 "route":'<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.5"/>',
 "tag":'<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.2"/>',
 "file":'<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>',
 "lock":'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "map":'<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 "plus":'<path d="M12 5v14M5 12h14"/>',
 "grid":'<rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/>',
}

def sprite():
    s = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">{s}</svg>'

def ic(name, cls=""):
    return f'<svg class="ic {cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'

def img(key, p="", cls="", alt=None, eager=False, w=1200):
    pid, a = IMAGES[key]
    alt = e(alt or a)
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    responsive = ", ".join(
        f"{p}assets/img/responsive/{key}-{width}.webp {width}w"
        for width in (480, 800, 1200)
    )
    return (f'<img class="ph {cls}" src="{p}assets/img/{key}.jpg" '
            f'srcset="{responsive}" sizes="(max-width: 767px) 90vw, 50vw" '
            f'data-fallback="https://unsplash.com/photos/{pid}/download?force=true&amp;w={w}&amp;q=75" alt="{alt}" {load}>')

def liyawel(kind=1, tone="dark", cls=""):
    return f'<div class="liyawel liyawel--{kind} liyawel--{tone} {cls}" role="presentation"></div>'

def h2(light, bold, tag="h2", cls=""):
    return f'<{tag} class="h-mix {cls}">{e(light)} <strong>{e(bold)}</strong></{tag}>'

def eyebrow(_): return ""

def sec_head(eb, light, bold, sub="", center=True, extra=""):
    c = " text-center mx-auto" if center else ""
    s = f'<p class="lead-sm">{e(sub)}</p>' if sub else ""
    return f'<div class="sec-head{c}">{eyebrow(eb)}{h2(light, bold)}{s}{extra}</div>'

def pages_nav(p, active):
    def a(href, label, key):
        cls = "nav-link active" if active == key else "nav-link"
        return f'<li class="nav-item"><a class="{cls}" href="{p}{href}">{label}</a></li>'
    def dd(key, label, href, items, cols=1):
        cls = "nav-link dropdown-toggle active" if active == key else "nav-link dropdown-toggle"
        lis = "".join(f'<li><a class="dropdown-item" href="{p}{h}">{e(t)}</a></li>' for h, t in items)
        return (f'<li class="nav-item dropdown"><a class="{cls}" href="{p}{href}" role="button" data-bs-toggle="dropdown" aria-expanded="false">{label}</a>'
                f'<ul class="dropdown-menu cols-{cols}">{lis}</ul></li>')
    d_items = [(f"destinations/{d['slug']}.html", d["name"]) for d in DEST[:8]] + [("destinations.html", "All destinations →")]
    x_items = [(f"experiences/{x['slug']}.html", x["name"]) for x in EXP]
    t_items = [("tours.html?days=3","3 Days"),("tours.html?days=5","5 Days"),("tours.html?days=7","7 Days"),("tours.html?days=10","10 Days"),("tours.html?days=14","14 Days"),("tours/tailor-made.html","Tailor-Made Tours")]
    ab_items = [("about.html","About Us"),("about.html#why-us","Why Choose SATH")]
    return "".join([
        a("index.html","Home","home"),
        dd("about","About","about.html",ab_items),
        dd("destinations","Destinations","destinations.html",d_items,2),
        dd("experiences","Experiences","experiences.html",x_items),
        dd("tours","Tours","tours.html",t_items),
        a("travel-info.html","Travel Info","info"),
        a("blog.html","Blog","blog"),
        a("contact.html","Contact","contact"),
    ])

def header(p, active):
    def icon(name):
        return f'<svg class="ic " aria-hidden="true"><use href="{p}assets/svg/icons.svg#i-{name}"/></svg>'

    return f'''<header class="site-header" id="siteHeader">
<div class="topbar"><div class="container">
  <a href="mailto:{EMAIL}">{icon("mail")}<span>{EMAIL}</span></a>
  <div class="topbar-right d-none d-md-flex">
    <a href="tel:{PHONE_TEL}">{icon("phone")}<span>{PHONE_DISPLAY} <span>(24/7)</span></span></a>
    <a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{icon("whatsapp")}<span>WhatsApp</span></a>
    <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{icon("instagram")}<span>@sath.tours</span></a>
  </div>
  <a class="d-md-none" href="tel:{PHONE_TEL}" aria-label="Call SATH Tours">{icon("phone")}</a>
</div></div>
<nav class="navbar navbar-expand-xl"><div class="container">
  <a class="brand" href="{p}index.html" aria-label="SATH Tours home">
    <img src="{p}assets/img/site-logo.png" width="60" height="60" alt="SATH Tours logo">
    <span class="brand-text"><b>SATH Tours</b><small>South Asian Travel Horizons</small></span>
  </a>
  <div class="d-flex align-items-center gap-2 order-xl-3">
    <a class="btn btn-gold btn-sm d-xl-none" href="{p}contact.html#quote">Get a Quote</a>
    <a class="btn btn-gold d-none d-xl-inline-flex" href="{p}contact.html#quote">Get a Quote</a>
    <button class="navbar-toggler" type="button" data-bs-toggle="offcanvas" data-bs-target="#mainMenu" aria-controls="mainMenu" aria-label="Open menu">{icon("menu")}</button>
  </div>
  <div class="offcanvas offcanvas-end" tabindex="-1" id="mainMenu" aria-labelledby="mainMenuLabel">
    <div class="offcanvas-header">
      <a class="brand" href="{p}index.html"><img src="{p}assets/img/site-logo.png" width="48" height="48" alt=""><span class="brand-text" id="mainMenuLabel"><b>SATH Tours</b></span></a>
      <button type="button" class="btn-close-ic" data-bs-dismiss="offcanvas" aria-label="Close">{icon("x")}</button>
    </div>
    <div class="offcanvas-body">
      <ul class="navbar-nav mx-xl-auto">{pages_nav(p, active)}</ul>
      <div class="offcanvas-foot d-xl-none">
        <a class="btn btn-navy w-100" href="https://wa.me/{WHATSAPP}">{icon("whatsapp")} Free consultation on WhatsApp</a>
        <a class="contact-line" href="tel:{PHONE_TEL}">{icon("phone")} {PHONE_DISPLAY}</a>
        <a class="contact-line" href="mailto:{EMAIL}">{icon("mail")} {EMAIL}</a>
      </div>
    </div>
  </div>
</div></nav></header>'''

def quote_section(p, heading=("Get a", "Quote")):
    opts = '<option value="" selected>Select a destination</option>' + "".join(f'<option>{e(d["name"])}</option>' for d in DEST) + '<option>Not sure yet</option><option>Whole island</option>'
    return f'''<section class="quote-section" id="quote-mini"><div class="container"><div class="quote-panel reveal">
  <div class="mandala-deco mandala-deco--a" aria-hidden="true"></div>
  <div class="quote-copy">
    {eyebrow("Free consultation")}
    {h2(*heading)}
    <p class="lead-sm">Our local team in Kandy is available 24/7 and ready to plan your Sri Lanka journey with one accountable consultant and a private driver-guide.</p>
    <form class="quote-mini js-quote" novalidate data-kind="mini">
      <div class="row g-3">
        <div class="col-sm-6"><label class="visually-hidden" for="qm-name">Full name</label><input class="field" id="qm-name" name="Name" placeholder="Full name" required></div>
        <div class="col-sm-6"><label class="visually-hidden" for="qm-email">Email address</label><input class="field" id="qm-email" type="email" name="Email" placeholder="Email address" required></div>
        <div class="col-sm-6"><label class="visually-hidden" for="qm-dest">Destination</label><select class="field" id="qm-dest" name="Destination">{opts}</select></div>
        <div class="col-sm-6"><label class="visually-hidden" for="qm-phone">WhatsApp or phone</label><input class="field" id="qm-phone" name="WhatsApp / Phone" placeholder="WhatsApp / phone" required></div>
        <div class="col-12 d-flex flex-wrap align-items-center gap-3">
          <button class="btn btn-navy" type="submit">Send my enquiry {ic("arrow-right")}</button>
          <a class="link-gold" href="{p}contact.html#quote">Need more detail? Full quote form</a>
        </div>
      </div>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>
    <p class="fine">{ic("lock")} We guarantee your information will not be shared with any third parties.</p>
  </div>
  <div class="quote-photo">{img("ella6", p, "arch-img", alt="Nine Arches Bridge near Ella")}<span class="photo-tag">{ic("pin")} Ella, Sri Lanka</span></div>
</div></div></section>'''

def footer(p):
    dl = "".join(f'<li><a href="{p}destinations/{d["slug"]}.html">{e(d["name"])}</a></li>' for d in DEST[:8])
    xl = "".join(f'<li><a href="{p}experiences/{x["slug"]}.html">{e(x["name"])}</a></li>' for x in EXP)
    return f'''<footer class="site-footer">
{liyawel(1,"dark","liyawel--top")}
<div class="container foot-main">
  <div class="row g-4 g-lg-5">
    <div class="col-lg-4">
      <a class="brand brand--foot" href="{p}index.html"><img src="{p}assets/img/site-logo.png" width="64" height="64" alt="SATH Tours logo"><span class="brand-text"><b>SATH Tours</b><small>South Asian Travel Horizons</small></span></a>
      <p class="foot-about">A Sri Lanka inbound tours and destination management company based in Kandy. Ready-made packages and tailor-made private holidays, with hotels, a driver-guide and transport arranged.</p>
      <div class="foot-social">
        <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{ic("instagram")}</a>
        <a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic("whatsapp")}</a>
        <a href="mailto:{EMAIL}" aria-label="Email">{ic("mail")}</a>
        <a href="tel:{PHONE_TEL}" aria-label="Phone">{ic("phone")}</a>
      </div>
    </div>
    <div class="col-6 col-lg-2"><h3>Explore</h3><ul>
      <li><a href="{p}about.html">About Us</a></li><li><a href="{p}destinations.html">Destinations</a></li><li><a href="{p}experiences.html">Experiences</a></li>
      <li><a href="{p}tours.html">Tours</a></li><li><a href="{p}travel-info.html">Travel Information</a></li><li><a href="{p}blog.html">Blog</a></li><li><a href="{p}gallery.html">Photo Gallery</a></li></ul></div>
    <div class="col-6 col-lg-2"><h3>Destinations</h3><ul>{dl}</ul></div>
    <div class="col-lg-4"><h3>Contact</h3>
      <ul class="contact-list">
        <li>{ic("phone")}<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li>{ic("whatsapp")}<a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a></li>
        <li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ic("clock")}<span>Open 24/7</span></li>
        <li>{ic("pin")}<span>Main office: Kandy, Sri Lanka</span></li>
      </ul>
      <a class="btn btn-gold mt-2" href="https://wa.me/{WHATSAPP}?text=Hello%20SATH%20Tours%2C%20I%27d%20like%20a%20free%20consultation." target="_blank" rel="noopener">{ic("whatsapp")} Free consultation</a>
    </div>
  </div>
  <div class="foot-guarantee">
    <span>{ic("shield")} No hidden or booking fees</span><span>{ic("lock")} Price that won't change</span><span>{ic("bed")} Accommodation guaranteed</span><span>{ic("check")} 50% deposit confirms your booking</span>
  </div>
</div>
<div class="foot-bottom"><div class="container">
  <span>© 2026 SATH Tours (South Asian Travel Horizons). Kandy, Sri Lanka.</span>
  <span>Developed by LakZan (ayomaledirisingha@gmail.com)</span>
  <span>Last updated: December 11, 2026</span>
</div></div>
</footer>
<a class="fab fab-wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ic("whatsapp")}</a>
<button class="fab fab-up" type="button" aria-label="Back to top">{ic("arrow-up")}</button>'''

def page(title, body, p="", active="", desc="", extra_head="", quote=True, quote_heading=("Get a","Quote")):
    desc = desc or "SATH Tours (South Asian Travel Horizons) plans ready-made and tailor-made private holidays in Sri Lanka, with hotels, a driver-guide and transport arranged."
    q = quote_section(p, quote_heading) if quote else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | SATH Tours</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0B2D5B">
<meta property="og:title" content="{e(title)} | SATH Tours">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" href="{p}assets/img/site-logo.png">
<link rel="stylesheet" href="{p}assets/vendor/bootstrap.min.css">
<link rel="stylesheet" href="{p}assets/css/style.css">
{extra_head}
</head>
<body data-root="{p}">
{sprite()}
{header(p, active)}
<main id="main">
{body}
</main>
{q}
{footer(p)}
<script src="{p}assets/vendor/bootstrap.bundle.min.js"></script>
<script src="{p}assets/js/config.js"></script>
<script src="{p}assets/js/main.js"></script>
</body>
</html>'''

def crumbs(p, items):
    out = [f'<a href="{p}index.html">{ic("compass")} Home</a>']
    for href, label in items:
        out.append(f'<a href="{p}{href}">{e(label)}</a>' if href else f'<span aria-current="page">{e(label)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span class="sep">/</span>'.join(out) + '</nav>'

def page_hero(p, title_light, title_bold, sub, imgkey, crumb_items, eb=""):
    return f'''<section class="page-hero">
  <div class="mandala-deco mandala-deco--b" aria-hidden="true"></div>
  <div class="container">
    {crumbs(p, crumb_items)}
    <div class="row align-items-center g-4">
      <div class="col-lg-7 reveal">{eyebrow(eb) if eb else ""}{h2(title_light, title_bold, "h1")}<p class="lead-sm">{e(sub)}</p></div>
      <div class="col-lg-5 reveal"><div class="hero-card">{img(imgkey, p, "arch-img", eager=True)}</div></div>
    </div>
  </div>
  {liyawel(2,"dark","liyawel--bottom")}
</section>'''

def dest_card(p, d, cls=""):
    return f'''<a class="dest-card {cls}" href="{p}destinations/{d["slug"]}.html">
  {img(d["img"], p)}
  <span class="dest-meta"><b>{e(d["name"])}</b><small>{e(d["tag"])}</small></span>
  <span class="dest-go">{ic("arrow-right")}</span>
</a>'''

def tour_card(t, p="", cls="col-md-6 col-xl-4"):
    dests = [DESTS[s]["name"] for s, n in t["route"]]
    attr = f'data-days="{t["days"]}" data-dests="{"|".join(s for s,n in t["route"])}" data-themes="{"|".join(t["themes"])}"'
    chips = "".join(f'<span>{e(x)}</span>' for x in t["themes"][:2])
    return f'''<div class="{cls} tour-item" {attr}>
<article class="tour-card">
  <a class="tour-photo" href="{p}tours/{t["slug"]}.html">{img(t["img"], p)}<span class="badge-gold">{e(t["badge"])}</span><span class="days-chip">{ic("calendar")} {t["days"]} Days · {t["days"]-1} Nights</span></a>
  <div class="tour-body">
    <div class="tour-chips">{chips}</div>
    <h3><a href="{p}tours/{t["slug"]}.html">{e(t["name"])}</a></h3>
    <p class="route">{ic("pin")} {" · ".join(e(x) for x in dests)}</p>
    <p class="blurb">{e(t["blurb"])}</p>
    <div class="tour-foot"><a class="btn btn-navy btn-sm" href="{p}tours/{t["slug"]}.html">View itinerary</a><a class="link-gold" href="{p}contact.html#quote">Get a quote {ic("arrow-right")}</a></div>
  </div>
</article></div>'''

def faq_acc(items, aid="faq", open_first=True):
    out = []
    for i, (q, a) in enumerate(items):
        show = " show" if (open_first and i == 0) else ""
        col = "" if show else " collapsed"
        out.append(f'''<div class="accordion-item"><h3 class="accordion-header"><button class="accordion-button{col}" type="button" data-bs-toggle="collapse" data-bs-target="#{aid}-{i}" aria-expanded="{"true" if show else "false"}" aria-controls="{aid}-{i}">{e(q)}</button></h3>
<div id="{aid}-{i}" class="accordion-collapse collapse{show}" data-bs-parent="#{aid}"><div class="accordion-body">{e(a)}</div></div></div>''')
    return f'<div class="accordion acc-sath" id="{aid}">{"".join(out)}</div>'

# ------------------------------------------------------------------ itinerary builder
def drive(a, b):
    return DRIVE.get(frozenset([a, b]))

def build_days(t):
    nights = []
    for s, n in t["route"]:
        nights += [s] * n
    days, seen_count, prev = [], {}, "airport"
    last = len(nights)
    luxury = t.get("luxury")
    for i, s in enumerate(nights, start=1):
        d = DESTS[s]
        first = (i == 1) or (nights[i-2] != s)
        k = seen_count.get(s, 0); seen_count[s] = k + 1
        acts = d["acts"][0:2] if k == 0 else d["acts"][2:4] if k == 1 else d["acts"][0:1] + d["acts"][3:4]
        tm = drive(prev, s) if first else None
        if i == 1:
            title = f"Arrival · {d['name']}"
            desc = (f"Welcome to Sri Lanka. Your driver-guide meets you at Bandaranaike International Airport, and your consultant presents your hard-copy itinerary and hotel details. "
                    f"Transfer to {d['name']}.")
            travel = f"Airport to {d['name']}: {tm}" if tm else "Private airport transfer"
        elif first:
            title = d["name"]
            desc = f"Travel from {DESTS[prev]['name']} to {d['name']}. {d['intro'].split('. ')[0].rstrip('.')}."
            travel = f"{DESTS[prev]['name']} to {d['name']}: {tm}" if tm else f"Scenic transfer from {DESTS[prev]['name']}"
        else:
            title = d["name"] + " (continued)"
            desc = f"A relaxed day in {d['name']}, at your pace, with your driver-guide on hand."
            travel = "No long transfer today"
        days.append(dict(n=i, title=title, desc=desc, dest=d, acts=acts, travel=travel,
                         photos=d["gallery"] if first else [],
                         hotel=("Luxury boutique hotel or villa in " if luxury else "Handpicked 4-star or boutique hotel in ") + d["name"] + " (or similar)",
                         meal="Breakfast included. Other meals as per your plan"))
        prev = s
    tm = drive(prev, "airport")
    days.append(dict(n=last+1, title="Departure", dest=None,
        desc="After breakfast, your driver-guide takes you to Bandaranaike International Airport for your onward flight. We hope Sri Lanka stays with you.",
        acts=[], travel=f"{DESTS[prev]['name']} to airport: {tm}" if tm else "Private airport transfer",
        photos=[], hotel="", meal="Breakfast included"))
    return days

INCLUDED = [("bed","Accommodation","Hotels arranged to your plan"),("car","Private vehicle & driver-guide","Throughout your trip"),
            ("headset","One accountable consultant","Single point of contact, 24/7"),("file","Hard-copy itinerary","Itinerary and hotel details on arrival"),
            ("plane","Airport pick-up","Meet and greet on arrival"),("shield","Fixed price","No hidden or booking fees")]
EXCLUDED = ["International flights","Visa / ETA fees","Travel insurance (strongly recommended)","Personal spending and optional extras"]
