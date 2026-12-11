#!/usr/bin/env python3
"""Generates the full SATH Tours static site into the project root. Usage: python3 tools/build.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
def write(path, html):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(html)

# ====================================================================== HOME
def home():
    p = ""
    hero = f'''<section class="hero">
  <div class="container"><div class="hero-panel">
    <div class="mandala-deco mandala-deco--hero" aria-hidden="true"></div>
    <div class="row align-items-center g-4 g-lg-5">
      <div class="col-lg-6 hero-copy reveal">
        {eyebrow("Sri Lanka inbound tours · Kandy")}
        <h1 class="hero-title">Start Your <strong>Sri Lanka Journey</strong> Here!</h1>
        <p class="hero-sub">Connect with a <strong>Local Destination Expert</strong> in Kandy</p>
        <p class="hero-text">Ready-made packages and tailor-made private holidays, with hotels, a driver-guide and transport arranged by one accountable consultant.</p>
        <ul class="hero-points">
          <li>{ic("check")} One consultant looks after your whole trip</li>
          <li>{ic("check")} Private driver-guide and vehicle throughout</li>
          <li>{ic("check")} A price that won't change. No hidden fees</li>
        </ul>
        <div class="hero-cta">
          <a class="btn btn-gold btn-lg" href="contact.html#quote">Get a Quote {ic("arrow-right")}</a>
          <a class="btn btn-navy btn-lg" href="tours.html">Browse Tours</a>
        </div>
        <div class="hero-contact">
          <a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{ic("whatsapp")} WhatsApp</a>
          <a href="tel:{PHONE_TEL}">{ic("phone")} {PHONE_DISPLAY}</a>
          <a href="mailto:{EMAIL}">{ic("mail")} {EMAIL}</a>
        </div>
      </div>
      <div class="col-lg-6 reveal">
        <div class="hero-visual">
          <div class="hero-photo">{img("sigiriya1", p, "arch-img", eager=True, alt="Sigiriya rock fortress, Sri Lanka")}</div>
          <div class="ig-post-card float-a">
            <div class="ig-head"><img src="assets/img/logo-512.jpeg" alt="" width="36" height="36"><div><b>sath.tours</b><small>Sigiriya, Sri Lanka</small></div></div>
            <div class="ig-actions">{ic("heart")}{ic("comment")}{ic("send")}<span class="ms-auto">{ic("bookmark")}</span></div>
          </div>
          <div class="chip-float float-b">{ic("headset")} Free consultation · 24/7</div>
          <div class="story-stack float-c">
            <a href="destinations/kandy.html" class="story"><span>{img("kandy1", p)}</span></a>
            <a href="destinations/ella.html" class="story"><span>{img("ella1", p)}</span></a>
            <a href="destinations/yala.html" class="story"><span>{img("leopard1", p)}</span></a>
          </div>
        </div>
      </div>
    </div>
  </div></div>
  {liyawel(1,"dark","liyawel--bottom")}
</section>'''

    why_items = [("headset","One accountable consultant","One person plans, books and checks your whole journey. No handovers."),
                 ("car","Private driver-guide","Your own vehicle and local guide from arrival to departure."),
                 ("lock","A price that won't change","No surcharges, no hidden or booking fees, and none for exchange-rate moves."),
                 ("bed","Guaranteed accommodation","Agreed hotels are guaranteed, chosen carefully to match your plan."),
                 ("compass","Tailor-made, not templated","Build the route around where you stay and how you like to travel."),
                 ("globe","Local culture, first-hand","A Kandy-based team that knows the island, its people and its traditions.")]
    why = "".join(f'<div class="col-md-6 col-lg-4 reveal"><div class="feat-card"><span class="feat-ic">{ic(i)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div></div>' for i,t,d in why_items)
    stats = [("24","/7","Support, any time"),("1","","Accountable consultant"),("0","","Hidden or booking fees"),("50","%","Deposit confirms booking")]
    stats_h = "".join(f'<div class="col-6 col-lg-3"><div class="stat"><b><span data-count="{n}">{n}</span>{s}</b><small>{e(l)}</small></div></div>' for n,s,l in stats)

    trending = "".join(dest_card(p, DESTS[s], "rail-item") for s in ["kandy","sigiriya","ella","galle","yala","nuwara-eliya","mirissa","colombo"])

    r_tabs = "".join(f'<li class="nav-item" role="presentation"><button class="story-tab{" active" if i==0 else ""}" data-bs-toggle="pill" data-bs-target="#rg-{r["key"]}" type="button" role="tab"><span class="story"><span>{img(r["img"], p)}</span></span><em>{e(r["name"])}</em></button></li>' for i,r in enumerate(REGIONS))
    r_panes = ""
    for i, r in enumerate(REGIONS):
        chips = "".join(f'<a class="chip" href="destinations/{s}.html">{ic("pin")} {e(DESTS[s]["name"])}</a>' for s in r["dests"])
        r_panes += f'''<div class="tab-pane fade{" show active" if i==0 else ""}" id="rg-{r["key"]}" role="tabpanel"><div class="region-panel row g-0">
          <div class="col-lg-6"><div class="region-img">{img(r["img"], p)}</div></div>
          <div class="col-lg-6"><div class="region-copy">{eyebrow("Region")}<h3>{e(r["name"])}</h3><p>{e(r["text"])}</p><div class="chips">{chips}</div><a class="btn btn-navy mt-3" href="destinations.html">Explore destinations {ic("arrow-right")}</a></div></div></div></div>'''

    featured = "".join(tour_card(TOURS_BY[s], p, "col-md-6 col-xl-4 reveal") for s in ["enchanting-sri-lanka","classic-sri-lanka","romantic-honeymoon"])

    steps = [("1","Share your plan","Tell us dates, interests and who is travelling."),("2","Free consultation","Talk it through with your consultant on WhatsApp, call or email."),
             ("3","Receive your itinerary","A route and price built around your plan, with hotels and driver-guide."),("4","Secure your booking","50% deposit confirms. Balance due 7 days before arrival.")]
    steps_h = "".join(f'<li class="step"><span class="step-no">{n}</span><div><h4>{e(t)}</h4><p>{e(d)}</p></div></li>' for n,t,d in steps)

    tiers = [("60+ days","100%",100),("30–59 days","95%",95),("Under 30 days","90%",90),("7 days or less","0%",4)]
    tiers_h = "".join(f'<div class="tier"><span>{e(a)}</span><div class="bar"><i style="--w:{w}%"></i></div><b>{b}</b></div>' for a,b,w in tiers)
    saf = [("shield","Safety first","Vetted drivers, well-kept vehicles and hotels checked for standards. Health and safety guidance before and during your trip."),
           ("headset","24/7 support","Reach your consultant by call or WhatsApp any time. You are never stranded."),
           ("calendar","Flexible & fair","Clear cancellation tiers, a 50% deposit, and no hidden fees.")]
    saf_h = "".join(f'<div class="col-md-4 reveal"><div class="feat-card feat-card--light"><span class="feat-ic">{ic(i)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div></div>' for i,t,d in saf)

    ig_keys = ["ella3","tea1","leopard2","galle1","dance2","beach4"]
    ig = "".join(f'<a class="ig-tile" href="gallery.html">{img(k, p)}<span class="ig-hover">{ic("heart")}{ic("comment")}</span></a>' for k in ig_keys)

    body = hero + f'''
<section class="section" id="why">
  <div class="container">
    {sec_head("Why SATH", "Why Choose", "SATH Tours", "Planned locally in Kandy, delivered with care. Here is what travellers can count on.")}
    <div class="row g-4">{why}</div>
    <div class="stats row g-3 reveal">{stats_h}</div>
  </div>
</section>

<section class="section section--sand" id="trending">
  <div class="mandala-deco mandala-deco--c" aria-hidden="true"></div>
  <div class="container">
    <div class="d-flex flex-wrap align-items-end justify-content-between gap-3 mb-4">
      <div class="sec-head m-0">{eyebrow("Popular right now")}{h2("Trending", "Destinations")}</div>
      <a class="btn btn-navy" href="destinations.html">Explore More</a>
    </div>
  </div>
  <div class="rail-wrap"><button class="rail-btn rail-prev" aria-label="Previous">{ic("chev-left")}</button><button class="rail-btn rail-next" aria-label="Next">{ic("chev-right")}</button>
    <div class="rail" tabindex="0">{trending}</div></div>
</section>

<section class="section" id="regions">
  <div class="container">
    {sec_head("Plan by area", "Explore Sri Lanka", "by Region", "Five regions, one small island. Tap a region to see what makes it special.")}
    <ul class="nav story-tabs justify-content-center" role="tablist">{r_tabs}</ul>
    <div class="tab-content reveal">{r_panes}</div>
  </div>
</section>

<section class="section section--mist" id="packages">
  <div class="container">
    <div class="d-flex flex-wrap align-items-end justify-content-between gap-3 mb-4">
      <div class="sec-head m-0">{eyebrow("Round-trip itineraries")}{h2("Featured", "Tour Packages")}<p class="lead-sm">Ready-made routes you can use as they are, or change to suit you.</p></div>
      <a class="btn btn-navy" href="tours.html">View all tours</a>
    </div>
    <div class="row g-4">{featured}</div>
  </div>
</section>

<section class="section" id="tailor-made">
  <div class="container">
    <div class="row align-items-center g-5">
      <div class="col-lg-6 reveal"><div class="collage">
        <div class="collage-a">{img("tea3", p, "arch-img")}</div><div class="collage-b">{img("ella5", p, "round-img")}</div>
        <div class="chip-float float-b">{ic("route")} Route built around you</div></div></div>
      <div class="col-lg-6 reveal">
        {eyebrow("Private holidays")}{h2("Tailor-Made Trips,", "Built Around You")}
        <p class="lead-sm">Tell us where you want to stay and how you like to travel. We shape the route and price around your plan, then handle hotels, transport and guide.</p>
        <ol class="steps">{steps_h}</ol>
        <a class="btn btn-gold" href="tours/tailor-made.html">Plan a tailor-made trip {ic("arrow-right")}</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--navy" id="consultant">
  <div class="mandala-deco mandala-deco--d" aria-hidden="true"></div>
  <div class="container position-relative">
    <div class="row align-items-center g-5">
      <div class="col-lg-6 reveal">
        {eyebrow("Your people on the ground")}
        <h2 class="h-mix text-white">Accountable Consultant <strong>and Private Guide</strong></h2>
        <p class="lead-sm text-white-75">One consultant and one private driver-guide look after the whole trip, with a price that won't change.</p>
        <ul class="check-list light">
          <li>{ic("check")} <span><b>Your consultant</b> plans, books and checks every detail, and stays reachable 24/7.</span></li>
          <li>{ic("check")} <span><b>Your driver-guide</b> travels with you in a private vehicle, with local insight at every stop.</span></li>
          <li>{ic("check")} <span><b>Multilingual and special-interest guides</b> are available on request.</span></li>
          <li>{ic("check")} <span><b>Hard-copy itinerary</b> and hotel details are presented on arrival.</span></li>
        </ul>
        <a class="btn btn-gold" href="about.html#why-us">More about SATH {ic("arrow-right")}</a>
      </div>
      <div class="col-lg-6 reveal"><div class="duo">
        <div class="duo-card">{img("sigiriya3", p)}<span class="photo-tag">{ic("headset")} Consultant</span></div>
        <div class="duo-card duo-card--2">{img("tuk3", p)}<span class="photo-tag">{ic("car")} Driver-guide</span></div>
      </div></div>
    </div>
  </div>
</section>

<section class="section" id="safety">
  <div class="container">
    {sec_head("Peace of mind", "Safety, Support and", "Flexible Cancellation", "Travel with confidence. These are the questions we hear most, answered up front.")}
    <div class="row g-4 mb-5">{saf_h}</div>
    <div class="row g-4 align-items-start">
      <div class="col-lg-5 reveal"><div class="tier-card"><h3>Cancellation tiers</h3><p class="small text-muted">Refund of payments made, by days before arrival.</p>{tiers_h}
        <p class="small mt-3 mb-0">{ic("check")} 50% deposit confirms your booking. Balance due 7 days before arrival.</p></div></div>
      <div class="col-lg-7 reveal">{faq_acc(FAQ[:6], "homefaq")}<a class="link-gold mt-3 d-inline-flex" href="travel-info.html#faq">See all answers {ic("arrow-right")}</a></div>
    </div>
  </div>
</section>

<section class="section section--sand pb-5" id="instagram">
  <div class="container">
    <div class="d-flex flex-wrap align-items-center justify-content-between gap-3 mb-4">
      <div class="ig-profile"><span class="story story--lg"><span><img src="assets/img/logo-512.jpeg" alt="SATH Tours"></span></span><div><b>sath.tours</b><small>South Asian Travel Horizons</small></div></div>
      <a class="btn btn-navy" href="{INSTAGRAM}" target="_blank" rel="noopener">{ic("instagram")} Follow on Instagram</a>
    </div>
    <div class="ig-grid">{ig}</div>
  </div>
</section>'''
    hero_preload = ('<link rel="preload" as="image" href="assets/img/responsive/hero-background-1920.webp" media="(min-width: 768px)">'
                    '<link rel="preload" as="image" href="assets/img/responsive/hero-background-1200.webp" media="(max-width: 767.98px)">')
    write("index.html", page("Sri Lanka Tours, Private Holidays & Tailor-Made Trips", body, p, "home",
        "Plan your Sri Lanka holiday with SATH Tours: ready-made and tailor-made private trips with one accountable consultant, a private driver-guide and a price that won't change.",
        extra_head=hero_preload))

# ====================================================================== ABOUT
def about():
    p = ""
    svc = ["Programme design","Logistics management","Supplier management","Multilingual guides","Tour escorts","Special-interest guides","Hotel and accommodation booking","Hard-copy itinerary and hotel details on arrival"]
    svc_h = "".join(f'<li>{ic("check")} {e(s)}</li>' for s in svc)
    cover = [("South & West Coasts","Mirissa, Unawatuna, Hikkaduwa, Bentota, Galle Fort"),("East Coast","Trincomalee, Arugam Bay, Kalpitiya"),("North","Jaffna"),
             ("Hill Country","Ella, Nuwara Eliya, Kandy"),("Cultural Triangle","Sigiriya, Polonnaruwa, Anuradhapura"),("Wildlife Parks","Yala, Udawalawe, Wilpattu, Minneriya, Sinharaja")]
    cov = "".join(f'<div class="col-md-6 col-lg-4 reveal"><div class="mini-card"><h4>{e(a)}</h4><p>{e(b)}</p></div></div>' for a,b in cover)
    guarantees = [("lock","Price guarantee","No surcharges except if the government changes policy, and none for exchange-rate moves. No hidden or booking fees."),
                  ("bed","Accommodation guarantee","Your agreed accommodation is guaranteed. Hotels cannot be changed once booked."),
                  ("calendar","Clear cancellation","100% refund at 60+ days, 95% at 30–59 days, 90% under 30 days, nothing at 7 days or less."),
                  ("tag","Simple payment","50% deposit confirms your booking. Balance due 7 days before arrival."),
                  ("headset","Free consultation","Talk to us before you decide. No pressure, no obligation."),
                  ("paw","Ethical wildlife","No elephant rides or animal-handling attractions. No promised sightings.")]
    g = "".join(f'<div class="col-md-6 col-lg-4 reveal"><div class="feat-card"><span class="feat-ic">{ic(i)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div></div>' for i,t,d in guarantees)
    body = page_hero(p, "About", "SATH Tours", "South Asian Travel Horizons is a Sri Lanka inbound tours and destination management company, based in Kandy.", "kandy1", [(None,"About Us")], "Who we are") + f'''
<section class="section"><div class="container"><div class="row g-5 align-items-center">
  <div class="col-lg-6 reveal"><div class="collage"><div class="collage-a">{img("dance2", p, "arch-img")}</div><div class="collage-b">{img("tea2", p, "round-img")}</div></div></div>
  <div class="col-lg-6 reveal">{eyebrow("Our story")}{h2("Local people,", "local culture")}
    <p class="lead-sm">We plan ready-made packages and tailor-made private holidays for travellers who want everything arranged: hotels, a driver-guide and transport, with a single point of contact.</p>
    <p>Our main office is in Kandy, the cultural heart of the hill country. That is where our team lives, works and knows the island best. We serve Sri Lanka only, which lets us go deep rather than wide.</p>
    <p>Our guests are often UK and European couples, families of four or five, and multi-generational groups planning a 3–14 day trip. They want comfort, clear information and someone to call if anything goes wrong. That is what we build the company around.</p>
    <a class="btn btn-gold" href="contact.html#quote">Talk to our team {ic("arrow-right")}</a></div>
</div></div></section>

<section class="section section--sand"><div class="container">
  {sec_head("What we do", "Destination Management", "Services", "Everything needed to run your trip smoothly, handled by one team.")}
  <div class="row g-4 align-items-center"><div class="col-lg-6 reveal"><ul class="check-list two-col">{svc_h}</ul></div>
  <div class="col-lg-6 reveal"><div class="quote-block"><p>“One accountable consultant and a private driver-guide who look after the whole trip, with a price that won't change.”</p><span>The SATH Tours promise</span></div></div></div>
</div></section>

<section class="section" id="why-us"><div class="container">
  {sec_head("Why us", "Why Choose", "SATH Tours", "Straightforward, professional and rooted in local culture. These are our guarantees.")}
  <div class="row g-4">{g}</div>
</div></section>

<section class="section section--mist"><div class="container">
  {sec_head("Where we travel", "Sri Lanka,", "Covered", "We cover Sri Lanka only, across all of these regions.")}
  <div class="row g-4">{cov}</div>
</div></section>'''
    write("about.html", page("About Us", body, p, "about", "SATH Tours is a Kandy-based Sri Lanka inbound tour operator and destination management company offering private, tailor-made holidays."))

# ====================================================================== DESTINATIONS
def destinations():
    p = ""
    regs = ["All"] + sorted({d["region"] for d in DEST})
    chips = "".join(f'<button class="chip-filter{" active" if i==0 else ""}" data-filter="{e(r)}">{e(r)}</button>' for i,r in enumerate(regs))
    cards = "".join(f'<div class="col-sm-6 col-lg-4 col-xl-3 dest-item" data-region="{e(d["region"])}">{dest_card(p, d, "grid-card")}</div>' for d in DEST)
    body = page_hero(p, "Destinations", "across Sri Lanka", "From ancient capitals to coastal forts, tea hills and wildlife parks. Choose a place to see highlights, best season and tips.", "ella6", [(None,"Destinations")], "Where to go") + f'''
<section class="section"><div class="container">
  <div class="chip-filters reveal" role="group" aria-label="Filter by region">{chips}</div>
  <div class="row g-3 g-lg-4" id="destGrid">{cards}</div>
</div></section>'''
    write("destinations.html", page("Sri Lanka Destinations", body, p, "destinations", "Explore Sri Lanka destinations: Colombo, Kandy, Sigiriya, Ella, Galle, Yala, Nuwara Eliya and more."))
    # detail pages
    p = "../"
    for d in DEST:
        pts = "".join(f'<div class="col-md-4 reveal"><div class="point"><span class="point-n">{i+1}</span><h3>{e(h)}</h3><p>{e(t)}</p></div></div>' for i,(h,t) in enumerate(d["points"]))
        gal = "".join(f'<figure class="g-fig">{img(k, p)}<figcaption>{e(c)}</figcaption></figure>' for k,c in d["gallery"])
        rel = [t for t in TOURS if any(s == d["slug"] for s,_ in t["route"])][:3]
        reltours = "".join(tour_card(t, p, "col-md-6 col-xl-4 reveal") for t in rel)
        others = "".join(f'<div class="col-6 col-md-3">{dest_card(p, DESTS[o["slug"]], "grid-card grid-card--sm")}</div>' for o in [x for x in DEST if x["slug"] != d["slug"] and x["region"] == d["region"]][:4] or [x for x in DEST if x["slug"] != d["slug"]][:4])
        title = f'{d["name"]}, Sri Lanka: {d["tag"]}'
        body = f'''<section class="page-hero page-hero--dest">
  <div class="mandala-deco mandala-deco--b" aria-hidden="true"></div>
  <div class="container">{crumbs(p, [("destinations.html","Destinations"),(None,d["name"])])}
    <div class="row align-items-center g-4">
      <div class="col-lg-7 reveal">{eyebrow(d["region"])}<h1 class="h-mix">{e(d["name"])}, <strong>Sri Lanka</strong></h1><p class="tagline">{e(d["tag"])}</p><p class="lead-sm">{e(d["intro"])}</p>
        <div class="d-flex flex-wrap gap-2 mt-3"><a class="btn btn-gold" href="{p}contact.html#quote">Plan a trip to {e(d["name"])}</a><a class="btn btn-navy" href="{p}tours.html">Browse tours</a></div></div>
      <div class="col-lg-5 reveal"><div class="hero-card">{img(d["img"], p, "arch-img", eager=True)}</div></div>
    </div></div>
  {liyawel(2,"dark","liyawel--bottom")}
</section>
<section class="section"><div class="container">
  {sec_head("Highlights", "What to", "Experience", center=True)}
  <div class="row g-4">{pts}</div>
  <div class="row g-4 mt-2">
    <div class="col-lg-8 reveal"><div class="info-card"><h3>{ic("calendar")} Best time to visit</h3><p>{e(d["best"])}</p><h3 class="mt-3">{ic("compass")} Travel tip</h3><p>{e(d["tips"])}</p></div></div>
    <div class="col-lg-4 reveal"><div class="info-card info-card--navy"><h3>{ic("headset")} Free consultation</h3><p>{e(d["closing"])}</p><a class="btn btn-gold w-100" href="{p}contact.html#quote">Get a Quote</a></div></div>
  </div>
</div></section>
<section class="section section--sand"><div class="container">
  {sec_head("Moments", "A look at", d["name"])}
  <div class="g-trio reveal">{gal}</div>
</div></section>''' + (f'''<section class="section"><div class="container">
  {sec_head("Itineraries", "Tours that include", d["name"])}<div class="row g-4">{reltours}</div></div></section>''' if rel else "") + f'''
<section class="section section--mist"><div class="container">
  {sec_head("Keep exploring", "More to", "Discover")}<div class="row g-3 g-lg-4 justify-content-center">{others}</div></div></section>'''
        write(f"destinations/{d['slug']}.html", page(title, body, p, "destinations", d["intro"]))

# ====================================================================== EXPERIENCES
def experiences():
    p = ""
    stories = "".join(f'<a class="story-tab" href="experiences/{x["slug"]}.html"><span class="story story--lg"><span>{img(x["img"], p)}</span></span><em>{e(x["name"])}</em></a>' for x in EXP)
    cards = "".join(f'''<div class="col-md-6 col-xl-3 reveal"><a class="exp-card" href="experiences/{x["slug"]}.html">{img(x["img"], p)}<span class="exp-ic">{ic(x["icon"])}</span>
      <span class="exp-body"><b>{e(x["name"])}</b><small>{e(x["tag"])}</small></span></a></div>''' for x in EXP)
    body = page_hero(p, "Experiences", "made for you", "Choose the kind of trip you want, then let us shape the route. Every experience can be tailored.", "ele2", [(None,"Experiences")], "Travel your way") + f'''
<section class="section"><div class="container">
  <div class="story-row reveal">{stories}</div>
  <div class="row g-4 mt-2">{cards}</div>
  <div class="text-center mt-5"><a class="btn btn-navy" href="gallery.html">{ic("camera")} See the photo gallery</a></div>
</div></section>'''
    write("experiences.html", page("Sri Lanka Experiences", body, p, "experiences", "Culture & heritage, wildlife & safari, beaches, adventure, honeymoon, family holidays, wellness and luxury in Sri Lanka."))
    p = "../"
    for x in EXP:
        bl = "".join(f'<li>{ic("check")} <span>{e(b)}</span></li>' for b in x["bullets"])
        dd = "".join(f'<div class="col-6 col-md-3">{dest_card(p, DESTS[s], "grid-card grid-card--sm")}</div>' for s in x["dests"][:4])
        tt = "".join(tour_card(TOURS_BY[s], p, "col-md-6 col-xl-4 reveal") for s in x["tours"])
        note = f'<div class="callout">{ic("paw")} <p><b>Our stance on wildlife.</b> We do not offer elephant rides or animal-handling attractions, and we never promise sightings.</p></div>' if x["slug"] == "wildlife-safari" else ""
        body = f'''<section class="page-hero"><div class="mandala-deco mandala-deco--b" aria-hidden="true"></div><div class="container">{crumbs(p, [("experiences.html","Experiences"),(None,x["name"])])}
  <div class="row align-items-center g-4"><div class="col-lg-7 reveal">{eyebrow(x["tag"])}<h1 class="h-mix">{e(x["name"])} <strong>in Sri Lanka</strong></h1><p class="lead-sm">{e(x["intro"])}</p>
  <a class="btn btn-gold" href="{p}contact.html#quote">Plan this experience {ic("arrow-right")}</a></div>
  <div class="col-lg-5 reveal"><div class="hero-card">{img(x["img"], p, "arch-img", eager=True)}</div></div></div></div>{liyawel(2,"dark","liyawel--bottom")}</section>
<section class="section"><div class="container"><div class="row g-5 align-items-center">
  <div class="col-lg-6 reveal">{eyebrow("What you can do")}{h2("Highlights of", x["name"])}<ul class="check-list">{bl}</ul>{note}</div>
  <div class="col-lg-6 reveal"><div class="collage"><div class="collage-a">{img(x["img"], p, "arch-img")}</div><div class="collage-b">{img(DESTS[x["dests"][0]]["img"], p, "round-img")}</div></div></div></div></div></section>
<section class="section section--sand"><div class="container">{sec_head("Best places", "Where to", "Go")}<div class="row g-3 g-lg-4 justify-content-center">{dd}</div></div></section>
<section class="section"><div class="container">{sec_head("Suggested itineraries", "Tours for", x["name"])}<div class="row g-4">{tt}</div></div></section>'''
        write(f"experiences/{x['slug']}.html", page(f'{x["name"]} in Sri Lanka', body, p, "experiences", x["intro"]))

# ====================================================================== TOURS
def tours():
    p = ""
    day_opts = [3,5,7,10,14]
    day_chips = '<button class="chip-filter active" data-days="all">All</button>' + "".join(f'<button class="chip-filter" data-days="{d}">{d} Days</button>' for d in day_opts)
    dchk = "".join(f'<label class="check"><input type="checkbox" value="{d["slug"]}" data-group="dest"><span>{e(d["name"])}</span></label>' for d in DEST)
    themes = sorted({th for t in TOURS for th in t["themes"]})
    tchk = "".join(f'<label class="check"><input type="checkbox" value="{e(t)}" data-group="theme"><span>{e(t)}</span></label>' for t in themes)
    filters = f'''<div class="filters"><h3>Number of days</h3><div class="chip-filters chip-filters--sm">{day_chips}</div>
      <h3>Destination</h3><div class="check-list-f">{dchk}</div><h3>Tour theme</h3><div class="check-list-f">{tchk}</div>
      <button class="btn btn-ghost w-100 mt-3 js-reset" type="button">Reset filters</button></div>'''
    cards = "".join(tour_card(t, p, "col-md-6 col-xl-4") for t in TOURS)
    body = page_hero(p, "Tours &", "Packages", "Ready-made round trips from 3 to 14 days, plus tailor-made journeys built around you. Prices are shared in your personal quote.", "ella1", [(None,"Tours")], "Round-trip itineraries") + f'''
<section class="section"><div class="container"><div class="row g-4 g-xl-5">
  <aside class="col-lg-3 d-none d-lg-block"><div class="filter-sticky">{filters}</div></aside>
  <div class="col-lg-9">
    <div class="d-flex align-items-center justify-content-between mb-3"><h2 class="h-mix m-0">Fixed <strong>Round Trips</strong> <small class="count" id="tourCount"></small></h2>
      <button class="btn btn-navy btn-sm d-lg-none" data-bs-toggle="offcanvas" data-bs-target="#filterDrawer">{ic("filter")} Filters</button></div>
    <div class="row g-4" id="tourGrid">{cards}</div>
    <p class="empty-note" id="tourEmpty" hidden>No tours match these filters. <a href="contact.html#quote">Ask us to tailor one for you.</a></p>
    <div class="text-center mt-4"><button class="btn btn-navy" id="loadMore" type="button">Load More</button></div>
    <div class="tailor-banner reveal"><div><h3>Tailor-Made <strong>Tours</strong></h3><p>Your route, your pace, your hotels. We build the plan and the price around you.</p></div><a class="btn btn-gold" href="tours/tailor-made.html">Plan yours {ic("arrow-right")}</a></div>
  </div>
</div></div></section>
<div class="offcanvas offcanvas-start" tabindex="-1" id="filterDrawer"><div class="offcanvas-header"><h2 class="h5 m-0">Filters</h2><button type="button" class="btn-close-ic" data-bs-dismiss="offcanvas" aria-label="Close">{ic("x")}</button></div><div class="offcanvas-body">{filters.replace('data-group', 'data-group')}</div></div>'''
    write("tours.html", page("Sri Lanka Tour Packages", body, p, "tours", "Browse 3, 5, 7, 10 and 14 day Sri Lanka tour packages, or ask for a tailor-made trip."))

    p = "../"
    for t in TOURS:
        days = build_days(t)
        dest_names = [DESTS[s]["name"] for s, n in t["route"]]
        dest_label = " · ".join(dest_names)
        # gallery
        gal_keys = [t["img"]] + [DESTS[s]["img"] for s, n in t["route"]]
        seen, gk = set(), []
        for k in gal_keys:
            if k not in seen: seen.add(k); gk.append(k)
        for s, n in t["route"]:
            for k, c in DESTS[s]["gallery"]:
                if k not in seen and len(gk) < 5: seen.add(k); gk.append(k)
        gk = gk[:5]
        while len(gk) < 5: gk.append(gk[len(gk) % len(gk)])
        gal = f'<div class="tour-gallery"><div class="tg-main">{img(gk[0], p, eager=True)}<span class="badge-gold">{e(t["badge"])}</span></div>' + "".join(f'<div class="tg-s">{img(k, p)}</div>' for k in gk[1:5]) + '</div>'
        inc = "".join(f'<div class="col-sm-6 col-lg-4"><div class="inc"><span class="feat-ic">{ic(i)}</span><div><b>{e(a)}</b><small>{e(b)}</small></div></div></div>' for i,a,b in INCLUDED)
        exc = "".join(f'<li>{ic("x")} {e(x)}</li>' for x in EXCLUDED)
        themes = "".join(f'<span class="chip">{e(x)}</span>' for x in t["themes"])
        suit = ", ".join(t["suit"])
        day_html = []
        for i, dd in enumerate(days):
            ph = ""
            if dd["photos"]:
                ph = '<div class="day-photos">' + "".join(f'<figure>{img(k, p)}<figcaption>{e(c)}</figcaption></figure>' for k, c in dd["photos"]) + '</div>'
            acts = ""
            if dd["acts"]:
                acts = '<h5>Activities</h5><ul class="act-list">' + "".join(f"<li>{e(a)}</li>" for a in dd["acts"]) + "</ul>"
            facts = ""
            if dd["hotel"]:
                facts = f'<ul class="day-facts"><li>{ic("bed")}<span>Accommodation</span><b>{e(dd["hotel"])}</b></li><li>{ic("utensils")}<span>Meal plan</span><b>{e(dd["meal"])}</b></li><li>{ic("clock")}<span>Travel time</span><b>{e(dd["travel"])}</b></li><li>{ic("car")}<span>Transport</span><b>Private air-conditioned vehicle with driver-guide</b></li></ul>'
            else:
                facts = f'<ul class="day-facts"><li>{ic("clock")}<span>Travel time</span><b>{e(dd["travel"])}</b></li><li>{ic("car")}<span>Transport</span><b>Private vehicle with driver-guide</b></li></ul>'
            show = " show" if i == 0 else ""
            col = "" if i == 0 else " collapsed"
            day_html.append(f'''<div class="accordion-item day-item"><h3 class="accordion-header"><button class="accordion-button{col}" type="button" data-bs-toggle="collapse" data-bs-target="#day-{dd["n"]}" aria-expanded="{"true" if i==0 else "false"}"><i class="dot"></i><span class="day-no">Day {dd["n"]:02d}</span><span class="day-title">{e(dd["title"])}</span></button></h3>
<div id="day-{dd["n"]}" class="accordion-collapse collapse{show}" data-bs-parent="#days"><div class="accordion-body"><p>{e(dd["desc"])}</p>{ph}{acts}{facts}</div></div></div>''')
        sidebar = f'''<div class="side-card">
  <dl class="side-facts"><div><dt>Destination</dt><dd>{ic("pin")} Sri Lanka</dd></div><div><dt>Type of tour</dt><dd>Private round trip</dd></div>
  <div><dt>Duration</dt><dd>{t["days"]} Days · {t["days"]-1} Nights</dd></div><div><dt>Stops</dt><dd>{e(dest_label)}</dd></div></dl>
  <a class="link-gold" href="#inclusions">Show inclusions</a>
  <div class="price-note"><span>Price</span><b>Personal quote</b><small>No hidden or booking fees. Price won't change after booking.</small></div>
  <div class="consultant"><img src="{p}assets/img/logo-512.jpeg" alt="" width="48" height="48"><p><b>Hello! We're your SATH consultants.</b> We're online 24/7 and free to chat. Tap Get a Quote or WhatsApp and we'll plan your dream trip.</p></div>
  <a class="btn btn-gold w-100" href="{p}contact.html#quote">Get a Quote</a>
  <a class="btn btn-navy w-100 mt-2" href="https://wa.me/{WHATSAPP}?text=Hello%20SATH%20Tours%2C%20I%27m%20interested%20in%20{e(t["name"]).replace(" ","%20")}." target="_blank" rel="noopener">{ic("whatsapp")} Ask on WhatsApp</a>
</div>'''
        related = [x for x in TOURS if x["slug"] != t["slug"] and (x["days"] == t["days"] or set(x["themes"]) & set(t["themes"]))][:3]
        rel = "".join(tour_card(x, p, "col-md-6 col-xl-4") for x in related)
        body = f'''<section class="tour-head"><div class="container">{crumbs(p, [("tours.html","Tours"),(None,t["name"])])}
  <h1 class="h-mix">Sri Lanka <strong>{t["days"]} Days</strong> · {e(t["name"])}</h1>
  <p class="lead-sm">{e(t["blurb"])}</p></div></section>
<section class="section pt-0"><div class="container"><div class="row g-4 g-xl-5">
  <div class="col-lg-8">
    {gal}
    <div class="block reveal"><h2 class="block-h">Tour <strong>Summary</strong></h2>
      <p>{e(t["blurb"])} Your route: {e(dest_label)}. Every day is planned with a private driver-guide, and your consultant stays in touch throughout.</p>
      <p class="suit"><span class="dot-b"></span> Suitable for: <b>{e(suit)}</b></p></div>
    <div class="block reveal" id="inclusions"><h2 class="block-h"><strong>Inclusion</strong></h2><div class="row g-3">{inc}</div>
      <h3 class="block-sub">Usually not included</h3><ul class="exc-list">{exc}</ul></div>
    <div class="block reveal"><h2 class="block-h">Tour <strong>Theme</strong></h2><div class="chips">{themes}</div>
      <p class="mt-3 mb-0">Number of stops: <span class="num-badge">{len(t["route"])}</span> {e(dest_label)}</p></div>
    <div class="block reveal"><h2 class="block-h">Day by <strong>Day</strong></h2><div class="accordion acc-sath acc-days" id="days">{"".join(day_html)}</div>
      <p class="small text-muted mt-3">Travel times are approximate and depend on traffic. Hotels are confirmed in your final quote.</p></div>
  </div>
  <aside class="col-lg-4"><div class="side-sticky">{sidebar}</div></aside>
</div></div></section>
<section class="section section--sand"><div class="container">{sec_head("You may also like", "Similar", "Tours")}<div class="row g-4">{rel}</div></div></section>'''
        write(f"tours/{t['slug']}.html", page(f'{t["days"]} Days {t["name"]}', body, p, "tours", t["blurb"], quote=True))

    # tailor-made
    p = "../"
    steps = [("1","Share your plan","Tell us dates, interests, group size, where you want to stay and how you like to travel."),("2","Free consultation","Chat with your consultant by WhatsApp, phone or email. No pressure."),
             ("3","Receive your itinerary","We build the route and price around your plan, including hotels, driver-guide and transport."),("4","Secure your booking","A 50% deposit confirms. The balance is due 7 days before arrival.")]
    sh = "".join(f'<li class="step"><span class="step-no">{n}</span><div><h4>{e(t)}</h4><p>{e(d)}</p></div></li>' for n,t,d in steps)
    ideas = ["Slow-paced luxury across the hills and coast","Multi-generational family holiday with gentle days","Honeymoon with a beach finale","North & East Coast discovery","Walking and nature-focused journey","Special transit stopovers and sports trips"]
    idh = "".join(f'<li>{ic("check")} {e(i)}</li>' for i in ideas)
    body = page_hero(p, "Tailor-Made", "Tours", "Your plan, our expertise. Share where you want to stay and how you like to travel, and we shape the route and price around you.", "tea3", [("tours.html","Tours"),(None,"Tailor-Made Tours")], "Private holidays") + f'''
<section class="section"><div class="container"><div class="row g-5 align-items-center">
  <div class="col-lg-6 reveal">{eyebrow("How it works")}{h2("Four simple", "steps")}<ol class="steps">{sh}</ol></div>
  <div class="col-lg-6 reveal"><div class="info-card"><h3>{ic("compass")} Ideas to start with</h3><ul class="check-list">{idh}</ul><a class="btn btn-gold mt-3" href="{p}contact.html#quote">Start my tailor-made trip {ic("arrow-right")}</a></div></div>
</div></div></section>'''
    write("tours/tailor-made.html", page("Tailor-Made Sri Lanka Tours", body, p, "tours", "Tailor-made private holidays in Sri Lanka, built around your plan with hotels, driver-guide and transport arranged."))

# ====================================================================== TRAVEL INFO
def travel_info():
    p = ""
    bt = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td><span class="chip chip--gold">{e(c)}</span></td></tr>' for a,b,c in BEST_TIME)
    tiers = [("60 days or more before arrival","100% refund"),("30–59 days before arrival","95% refund"),("Under 30 days before arrival","90% refund"),("7 days or less before arrival","No refund")]
    th = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a,b in tiers)
    topics = [("calendar","Best time","#best-time"),("lock","Pricing & payment","#payment"),("shield","Safety & health","#safety"),("car","Getting around","#getting-around"),("headset","FAQ","#faq")]
    tp = "".join(f'<a class="chip chip--link" href="{h}">{ic(i)} {t}</a>' for i,t,h in topics)
    body = page_hero(p, "Travel", "Information", "Clear, current answers to the questions travellers ask us most, so you can plan with confidence.", "bluetrain", [(None,"Travel Information")], "Before you go") + f'''
<section class="section pb-0"><div class="container"><div class="chip-row reveal">{tp}</div></div></section>
<section class="section" id="best-time"><div class="container">
  {sec_head("Seasons", "Best Time to Visit", "by Region", "Sri Lanka has two monsoons, so there is always a good coast somewhere.")}
  <div class="table-wrap reveal"><table class="table-sath"><thead><tr><th>Region</th><th>Places</th><th>Best months</th></tr></thead><tbody>{bt}</tbody></table></div>
  <p class="small text-muted text-center mt-3">Weather varies year to year. Tell us your dates and we will suggest the best combination.</p>
</div></section>
<section class="section section--sand" id="payment"><div class="container"><div class="row g-4">
  <div class="col-lg-6 reveal"><div class="info-card"><h3>{ic("lock")} Price & payment</h3><ul class="check-list">
    <li>{ic("check")} <span><b>Price guarantee:</b> no surcharges except if the government changes policy, and none for exchange-rate moves.</span></li>
    <li>{ic("check")} <span><b>No hidden or booking fees.</b></span></li>
    <li>{ic("check")} <span><b>Accommodation guarantee:</b> agreed accommodation is guaranteed. Hotels cannot be changed once booked.</span></li>
    <li>{ic("check")} <span><b>Payment:</b> 50% deposit confirms your booking. Balance due 7 days before arrival.</span></li></ul></div></div>
  <div class="col-lg-6 reveal"><div class="info-card"><h3>{ic("calendar")} Cancellation tiers</h3><div class="table-wrap"><table class="table-sath"><tbody>{th}</tbody></table></div></div></div>
</div></div></section>
<section class="section" id="safety"><div class="container"><div class="row g-4">
  <div class="col-lg-6 reveal" id="getting-around"><div class="info-card"><h3>{ic("car")} Getting around</h3><ul class="check-list">
    <li>{ic("check")} <span>Private vehicle with driver-guide for the whole trip</span></li><li>{ic("check")} <span>Scenic train legs arranged where seats are available</span></li><li>{ic("check")} <span>Tuk-tuks for short local hops</span></li></ul></div></div>
  <div class="col-lg-6 reveal"><div class="info-card"><h3>{ic("shield")} Safety & health</h3><ul class="check-list">
    <li>{ic("check")} <span>Vetted drivers and well-maintained vehicles</span></li><li>{ic("check")} <span>Travel insurance with medical cover is strongly recommended</span></li><li>{ic("check")} <span>24/7 support: call or WhatsApp {PHONE_DISPLAY}</span></li><li>{ic("check")} <span>Check your ETA or visa requirements on the official Sri Lanka immigration website</span></li></ul></div></div>
</div></div></section>
<section class="section section--mist" id="faq"><div class="container">
  {sec_head("Answered for you", "Frequently Asked", "Questions", "The questions we hear most, already answered.")}
  <div class="faq-wrap reveal">{faq_acc(FAQ, "faq")}</div>
</div></section>'''
    write("travel-info.html", page("Travel Information & FAQs", body, p, "info", "Best time to visit Sri Lanka, visas and ETA, getting around, safety, payment and cancellation policy, plus answers to common questions."))

# ====================================================================== BLOG
def blog():
    p = ""
    feat = BLOG[0]
    cards = "".join(f'''<div class="col-md-6 col-lg-4 reveal"><article class="post-card"><a class="post-photo" href="blog/{b["slug"]}.html">{img(b["img"], p)}<span class="badge-gold">{e(b["cat"])}</span></a>
      <div class="post-body"><h3><a href="blog/{b["slug"]}.html">{e(b["title"])}</a></h3><p>{e(b["intro"])}</p><a class="link-gold" href="blog/{b["slug"]}.html">Read more {ic("arrow-right")}</a></div></article></div>''' for b in BLOG)
    body = page_hero(p, "Travel News", "& Trends", "Short, useful guides to Sri Lanka's best places, seasons and journeys.", "tea4", [(None,"Blog")], "Journal") + f'<section class="section"><div class="container"><div class="row g-4">{cards}</div></div></section>'
    write("blog.html", page("Sri Lanka Travel Blog", body, p, "blog", "Short Sri Lanka travel guides from SATH Tours."))
    p = "../"
    for i, b in enumerate(BLOG):
        secs = "".join(f"<h2>{e(h)}</h2><p>{e(t)}</p>" for h, t in b["secs"])
        more = [x for x in BLOG if x["slug"] != b["slug"]][:3]
        mh = "".join(f'<div class="col-md-4"><article class="post-card post-card--sm"><a class="post-photo" href="{x["slug"]}.html">{img(x["img"], p)}</a><div class="post-body"><h3><a href="{x["slug"]}.html">{e(x["title"])}</a></h3></div></article></div>' for x in more)
        body = f'''<section class="tour-head"><div class="container">{crumbs(p, [("blog.html","Blog"),(None,b["cat"])])}<h1 class="h-mix post-title">{e(b["title"])}</h1></div></section>
<section class="section pt-0"><div class="container"><div class="row justify-content-center"><div class="col-lg-8">
  <div class="post-hero reveal">{img(b["img"], p, eager=True)}</div>
  <article class="prose reveal"><p class="lead-sm">{e(b["intro"])}</p>{secs}<h2>Best time to visit</h2><p>{e(b["best"])}</p><div class="callout">{ic("compass")} <p>{e(b["close"])}</p></div></article>
  <div class="d-flex flex-wrap gap-2 mt-4"><a class="btn btn-gold" href="{p}contact.html#quote">Get a Quote</a><a class="btn btn-navy" href="{p}blog.html">All articles</a></div>
</div></div>
<div class="row g-4 mt-5">{mh}</div></div></section>'''
        write(f"blog/{b['slug']}.html", page(b["title"], body, p, "blog", b["intro"]))

# ====================================================================== CONTACT
def contact():
    p = ""
    styles = ["Luxury","Comfort","Budget","Adventure","Honeymoon","Family","Wildlife"]
    ints = ["Culture","Wildlife","Beaches","Mountains","Adventure","Wellness"]
    def pills(name, items):
        return "".join(f'<label class="pill-check"><input type="checkbox" name="{name}" value="{x}"><span>{x}</span></label>' for x in items)
    acc = "".join(f"<option>{x}</option>" for x in ["No preference","Comfort (3-star)","Boutique (4-star)","Luxury (5-star / villa)","Budget-friendly guesthouses","Mix of styles"])
    body = f'''<section class="page-hero page-hero--slim"><div class="mandala-deco mandala-deco--b" aria-hidden="true"></div><div class="container">{crumbs(p, [(None,"Contact / Request a Quote")])}
  <div class="reveal">{eyebrow("We reply fast")}{h2("Request a", "Quote", "h1")}<p class="lead-sm">Tell us about your trip. A consultant will reply with a personalised plan after a free consultation. No pressure, no hidden fees.</p></div></div>{liyawel(2,"dark","liyawel--bottom")}</section>
<section class="section quote-section" id="quote"><div class="container"><div class="row g-4 g-xl-5">
  <div class="col-lg-4 reveal"><div class="contact-stack">
    <div class="info-card info-card--navy"><h3>{ic("headset")} Talk to us</h3><p>Available 24/7. Free consultation.</p>
      <ul class="contact-list">
        <li>{ic("phone")}<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li>{ic("whatsapp")}<a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">WhatsApp us</a></li>
        <li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ic("instagram")}<a href="{INSTAGRAM}" target="_blank" rel="noopener">@sath.tours</a></li>
        <li>{ic("clock")}<span>Open 24/7</span></li>
        <li>{ic("pin")}<span>Main office: Kandy, Sri Lanka</span></li></ul></div>
    <div class="info-card"><h3>{ic("shield")} Our promise</h3><ul class="check-list"><li>{ic("check")} No hidden or booking fees</li><li>{ic("check")} Price that won't change</li><li>{ic("check")} One accountable consultant</li><li>{ic("check")} Free consultation</li></ul></div>
  </div></div>
  <div class="col-lg-8 reveal"><form class="quote-full js-quote" novalidate data-kind="full">
    <h2 class="h-mix">Your <strong>trip details</strong></h2>
    <div class="row g-3">
      <div class="col-md-6"><label class="lbl" for="f-name">Name *</label><input class="field" id="f-name" name="Name" required autocomplete="name"></div>
      <div class="col-md-6"><label class="lbl" for="f-email">Email *</label><input class="field" id="f-email" type="email" name="Email" required autocomplete="email"></div>
      <div class="col-12"><label class="lbl" for="f-phone">WhatsApp / Phone *</label><input class="field" id="f-phone" name="WhatsApp / Phone" required autocomplete="tel" placeholder="Include country code"></div>
      <div class="col-md-6"><label class="lbl" for="f-arr">Arrival date *</label><input class="field" id="f-arr" type="date" name="Arrival Date" required></div>
      <div class="col-md-6"><label class="lbl" for="f-dep">Departure date *</label><input class="field" id="f-dep" type="date" name="Departure Date" required></div>
      <div class="col-6 col-md-4"><label class="lbl" for="f-ad">Number of adults</label><input class="field" id="f-ad" type="number" min="1" name="Adults" value="2"></div>
      <div class="col-6 col-md-4"><label class="lbl" for="f-ch">Number of children</label><input class="field" id="f-ch" type="number" min="0" name="Children" value="0"></div>
      <div class="col-md-4"><label class="lbl" for="f-nat">Nationality</label><input class="field" id="f-nat" name="Nationality"></div>
      <div class="col-12"><span class="lbl">Travel style</span><div class="pill-group">{pills("Travel Style", styles)}</div></div>
      <div class="col-12"><span class="lbl">Interested in</span><div class="pill-group">{pills("Interested In", ints)}</div></div>
      <div class="col-md-6"><label class="lbl" for="f-acc">Accommodation preference</label><select class="field" id="f-acc" name="Accommodation Preference">{acc}</select></div>
      <div class="col-md-6"><label class="lbl" for="f-bud">Estimated budget</label><input class="field" id="f-bud" name="Estimated Budget" placeholder="e.g. per person, with currency"></div>
      <div class="col-12"><label class="lbl" for="f-msg">Message</label><textarea class="field" id="f-msg" name="Message" rows="4" placeholder="Tell us about your plans, who is travelling and anything special we should know."></textarea></div>
      <div class="col-12 d-flex flex-wrap gap-3 align-items-center"><button class="btn btn-gold btn-lg" type="submit">Send My Enquiry {ic("send")}</button><button class="btn btn-ghost js-wa" type="button">{ic("whatsapp")} Send via WhatsApp</button></div>
    </div>
    <p class="form-status" role="status" aria-live="polite"></p>
    <p class="fine">{ic("lock")} We guarantee your information will not be shared with any third parties.</p>
  </form></div>
</div></div></section>'''
    write("contact.html", page("Contact & Request a Quote", body, p, "contact", "Request a quote from SATH Tours. Free consultation, 24/7 support, no hidden fees.", quote=False))

# ====================================================================== GALLERY
GALLERY = [
 ("sigiriya2","Lion Rock","Sigiriya","culture","big"),("ella1","Viaduct train","Ella","hills",""),("leopard1","Leopard at rest","Yala","wildlife",""),
 ("beach4","Sandy shores","South Coast","beaches",""),("tea1","Tea in the mist","Nuwara Eliya","hills",""),("dance2","Kandyan dance","Kandy","culture","tall"),
 ("galle1","Galle lighthouse","Galle","culture",""),("ele2","Elephants at graze","Wildlife parks","wildlife",""),("ancient2","Peaceful shrine","Sacred sites","culture","wide"),
 ("sunset","Palm sunset","South Coast","beaches",""),("ella6","Nine Arches","Ella","hills",""),("tuk4","Tuk-tuk ride","On the road","culture",""),
 ("hike4","Above the hills","Hill Country","hills","big"),("food1","Rice & curry","Local flavours","culture",""),("beach1","Island palms","Coast","beaches",""),
 ("ele7","Mother & calf","Wildlife parks","wildlife",""),("tea2","Tea slopes","Hill Country","hills","tall"),("east2","Blue bay","East Coast","beaches",""),
 ("dance1","Fire dance","Kandy","culture",""),("galle3","Coastal lighthouse","South Coast","beaches","wide"),("leopard2","Water's edge","Yala","wildlife",""),
 ("bluetrain","Blue train","Hill Country","hills",""),("coast5","Kayak day","Coast","beaches",""),("sigiriya5","Cultural Triangle","Sigiriya","culture","big"),
 ("colombo3","Lotus Tower","Colombo","culture",""),("ele3","River crossing","Wildlife parks","wildlife",""),("hike2","Sunrise ridge","Hill Country","hills",""),
 ("beach2","White sand","Coast","beaches","wide"),("ancient4","Ancient stone","Cultural Triangle","culture",""),("ella3","Hill railway","Ella","hills",""),
]
def gallery():
    p = ""
    cats = [("all","All"),("culture","Culture"),("hills","Hills"),("wildlife","Wildlife"),("beaches","Beaches")]
    chips = "".join(f'<button class="chip-filter{" active" if i==0 else ""}" data-cat="{c}">{t}</button>' for i,(c,t) in enumerate(cats))
    tiles = "".join(f'''<figure class="g-item {sz}" data-cat="{cat}" tabindex="0">{img(k, p, w=1200)}<figcaption><span class="g-ic">{ic("camera")}</span><b>{e(cap)}</b><small>{ic("pin")} {e(place)}</small></figcaption></figure>''' for k,cap,place,cat,sz in GALLERY)
    body = page_hero(p, "Photo", "Gallery", "A packed, scroll-worthy look at the island. Hover or tap a photo to see where it is.", "ella3", [(None,"Gallery")], "Moments from Sri Lanka") + f'''
<section class="section"><div class="container-xl">
  <div class="chip-filters reveal" id="galFilters">{chips}</div>
  <div class="g-grid" id="galGrid">{tiles}</div>
  <div class="text-center mt-5"><a class="btn btn-navy" href="{INSTAGRAM}" target="_blank" rel="noopener">{ic("instagram")} Follow @sath.tours</a></div>
</div></section>
<div class="lightbox" id="lightbox" hidden><button class="lb-close" aria-label="Close">{ic("x")}</button><button class="lb-nav lb-prev" aria-label="Previous">{ic("chev-left")}</button><figure><img alt=""><figcaption></figcaption></figure><button class="lb-nav lb-next" aria-label="Next">{ic("chev-right")}</button></div>'''
    write("gallery.html", page("Photo Gallery", body, p, "", "Photos of Sri Lanka: temples, tea hills, trains, wildlife and beaches."))

if __name__ == "__main__":
    for f in (home, about, destinations, experiences, tours, travel_info, blog, contact, gallery):
        f()
    n = sum(len(fs) for _, _, fs in os.walk(ROOT) if False)
    print("built")
