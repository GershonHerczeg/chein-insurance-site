"""Static site generator for the Chein Insurance redesign (Concept B - Neighborhood Modern).

Run from the repo root:  python3 src/build.py
Writes the HTML pages to the repo root so GitHub Pages can serve them directly.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

PHONE = "718-799-5608"
PHONE_TEL = "+17187995608"
EMAIL = "contact@chein-insurance.com"
# Where form submissions are emailed (via FormSubmit). Empty = preview mode, nothing is sent.
FORM_TO = "pinchus@chein-insurance.com"
STREET = "1609 East 29th Street"
CITY = "Brooklyn, NY 11229"
PAY_URL = "https://chein-insurance.epaypolicy.com"
MAP_EMBED = "https://maps.google.com/maps?q=Chein%20Insurance%20Agency%2C%201609%20East%2029th%20Street%2C%20Brooklyn%2C%20NY%2011229&z=15&output=embed"
REVIEWS_URL = "https://www.google.com/search?q=Chein+Insurance+Agency+1609+East+29th+Street+Brooklyn+reviews"
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=Chein+Insurance+Agency+1609+East+29th+Street+Brooklyn+NY+11229"

# Site variants: the original logo at the repo root, the teal logo in option-b/.
VARIANTS = [
    {"out": ROOT, "prefix": "", "logo": "logo.png", "favicon": "favicon.png"},
    {"out": ROOT / "option-b", "prefix": "../", "logo": "logo-teal.png", "favicon": "favicon-teal.png"},
]
OUT = ROOT
PREFIX = ""
LOGO = "logo.png"
FAVICON = "favicon.png"
PAGE_PREFIX = ""  # set for pages built in a subfolder that link back to the main site

NAV = [
    ("personal.html", "Personal"),
    ("business.html", "Business"),
    ("claims.html", "Claims"),
    ("certificates.html", "Certificates"),
    ("definitions.html", "Definitions"),
    ("about.html", "About"),
    ("contact.html", "Contact"),
]

ICONS = {
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
    "alert": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M12 8v4M12 16h.01"/>',
    "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "store": '<path d="M3 9l1.5-5h15L21 9"/><path d="M3 9h18v2a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0z"/><path d="M5 13v8h14v-8M10 21v-5h4v5"/>',
    "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
    "home": '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',
    "car": '<path d="M5 17h14M5 17a2 2 0 1 0 4 0M15 17a2 2 0 1 0 4 0M3 17v-5l2-5h14l2 5v5"/><path d="M3 12h18"/>',
    "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
}


def icon(name, size=20):
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{ICONS[name]}</svg>')


def header(active):
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a>'
        for href, label in NAV
    )
    return f"""
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="Chein Insurance Agency, Inc. home">
      <img src="assets/img/logo.png" alt="Chein Insurance Agency, Inc." width="190" height="38">
    </a>
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">{icon("menu", 24)}</button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      {links}
      <a class="nav-phone" href="tel:{PHONE_TEL}">{icon("phone", 16)} {PHONE}</a>
      <a class="btn btn-teal btn-sm" href="pay.html">Pay Online</a>
    </nav>
  </div>
</header>"""


def footer():
    return f"""
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <img class="footer-logo" src="assets/img/logo.png" alt="Chein Insurance Agency, Inc." width="170" height="34">
      <p>Your trusted full service insurance brokerage firm.</p>
    </div>
    <div>
      <h3>Contact</h3>
      <p><a href="{MAPS_URL}" target="_blank" rel="noopener">{STREET}<br>{CITY}</a></p>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a><br>Phone: <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
    </div>
    <div>
      <h3>Products</h3>
      <ul>
        <li><a href="personal.html#life">Life insurance</a></li>
        <li><a href="personal.html#home">Home insurance</a></li>
        <li><a href="personal.html#auto">Car insurance</a></li>
        <li><a href="business.html">Business insurance</a></li>
        <li><a href="quote.html">Investment insurance</a></li>
      </ul>
    </div>
    <div>
      <h3>Company</h3>
      <ul>
        <li><a href="index.html">Home</a></li>
        <li><a href="claims.html">Claims</a></li>
        <li><a href="certificates.html">Certificates/Binders/Evidence</a></li>
        <li><a href="about.html">About Us</a></li>
        <li><a href="definitions.html">Insurance Definitions</a></li>
        <li><a href="contact.html">Contact Us</a></li>
        <li><a href="pay.html">Pay Online</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-base">
    <span>Copyright 2026 Chein Insurance Agency, Inc. All rights reserved.</span>
    <span class="credits">Photos: Ashe Walker, Vanessa Krebs, Harrison Wilson and Hat Trick on Unsplash; Eugene Krasnaok (CC BY 4.0) via Wikimedia Commons.</span>
  </div>
</footer>
<nav class="mobile-cta" aria-label="Quick actions">
  <a href="tel:{PHONE_TEL}">{icon("phone", 20)}<span>Call</span></a>
  <a href="quote.html" class="mc-main">{icon("chat", 20)}<span>Get a quote</span></a>
  <a href="pay.html">{icon("card", 20)}<span>Pay Online</span></a>
</nav>
<script src="assets/site.js?v=20261222"></script>"""


def page(filename, title, description, body, active=None, body_class="", extra_css=None):
    full_title = title if filename == "index.html" else f"{title} | Chein Insurance Agency"
    extra_link = f'\n<link rel="stylesheet" href="assets/{extra_css}">' if extra_css else ""
    body_attr = f' class="{body_class}"' if body_class else ""
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="assets/img/{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">{extra_link}
<script>document.documentElement.classList.add("js")</script>
</head>
<body{body_attr}>
{header(active or filename)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
"""
    doc = doc.replace("assets/img/logo.png", f"assets/img/{LOGO}")
    if PREFIX:
        doc = re.sub(r'(src|href)="assets/', rf'\1="{PREFIX}assets/', doc)
    if PAGE_PREFIX:
        doc = re.sub(r'href="([\w-]+\.html)', rf'href="{PAGE_PREFIX}\1', doc)
    OUT.mkdir(exist_ok=True)
    (OUT / filename).write_text(doc, encoding="utf-8")


def page_head(eyebrow, h1, lede):
    return f"""
<section class="page-head">
  <div class="wrap narrow">
    <span class="pill">{eyebrow}</span>
    <h1>{h1}</h1>
    {f'<p class="lede">{lede}</p>' if lede else ''}
  </div>
</section>"""


def field(label, name, kind="text", required=False, autocomplete=None, full=False, placeholder=None):
    req = " required" if required else ""
    star = ' <span class="req" aria-hidden="true">*</span>' if required else ' <span class="opt">(optional)</span>'
    ac = f' autocomplete="{autocomplete}"' if autocomplete else ""
    ph = f' placeholder="{placeholder}"' if placeholder else ""
    cls = ' class="full"' if full else ""
    if kind == "textarea":
        control = f'<textarea id="f-{name}" name="{name}" rows="5"{req}{ph}></textarea>'
    else:
        control = f'<input id="f-{name}" name="{name}" type="{kind}"{req}{ac}{ph}>'
    return f'<label{cls} for="f-{name}"><span class="lbl">{label}{star}</span>{control}</label>'


def select(label, name, options, required=True, full=False):
    opts = '<option value="">Choose one</option>' + "".join(f"<option>{o}</option>" for o in options)
    cls = ' class="full"' if full else ""
    req = " required" if required else ""
    star = ' <span class="req" aria-hidden="true">*</span>' if required else ""
    return f'<label{cls} for="f-{name}"><span class="lbl">{label}{star}</span><select id="f-{name}" name="{name}"{req}>{opts}</select></label>'


FORM_SUBJECTS = {
    "quote-form": "New quote request",
    "claim-form": "New claim report",
    "cert-form": "New certificate request",
    "contact-form": "New message from the website",
    "home-contact": "New message from the website",
}


def form_attrs(form_id):
    if not FORM_TO:
        return ""
    subject = FORM_SUBJECTS.get(form_id, "New website form")
    return (f' action="https://formsubmit.co/ajax/{FORM_TO}" method="post"'
            f' data-subject="{html.escape(subject)} - chein-insurance.com"')


def form_status():
    if FORM_TO:
        sent = (f"Thanks, we have your request.</strong><br>"
                f"<span>We'll get back to you shortly. If it's urgent, call us at <a href=\"tel:{PHONE_TEL}\">{PHONE}</a>.</span>")
    else:
        sent = (f"Thanks, we have your request.</strong><br>"
                f"<span>This is a design preview, so the form isn't connected yet. Until launch, please call "
                f"<a href=\"tel:{PHONE_TEL}\">{PHONE}</a> or email <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</span>")
    return f"""<div class="form-done" role="status" hidden>
    {icon("check", 22)}
    <div><strong>{sent}</div>
  </div>
  <div class="form-error" role="alert" hidden>
    <div><strong>Sorry, that didn't go through.</strong><br>
    <span>Please call us at <a href="tel:{PHONE_TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</span></div>
  </div>"""


def form(form_id, fields_html, submit_label):
    return f"""
<form class="form" id="{form_id}" novalidate data-form{form_attrs(form_id)}>
  <div class="form-grid">{fields_html}</div>
  <div class="hp" aria-hidden="true"><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
  <button class="btn btn-orange" type="submit">{submit_label}</button>
  <p class="form-note">Fields marked <span class="req">*</span> are required.</p>
{form_status()}
</form>"""


TESTIMONIALS = [
    ("Thank you, Pinchus, for your professionalism and utmost attention. While many companies have forgotten what customer service is all about, Chein Insurance certainly has not.", "David Banks"),
    ("Chein Insurance is great for a small business like ours. We have used your fine service for several years now and we found it to be perfect for our needs; reliable, professional, and user-friendly. Thank you!", "Alison Dunham"),
    ("I find the Chein Insurance company to be user-friendly and professional. They are very comfortable to work with.", "Michael D. Miller"),
]

# Home page slides from the current site (Home text corrected: it said "business home insurance" / "commercial insurance quotes").
SLIDES = [
    ("tile-teal", "quote.html?type=Home+insurance", "home-brownstones.jpg", "Tree-lined Brooklyn brownstone block in spring", "Home Insurance",
     "With over 15 years of experience and more than 30 types of home insurance coverages, we can help you customize your insurance quotes with exactly what you need, when you need it."),
    ("tile-sage", "quote.html?type=Business+insurance", "business-construction.jpg", "New building under construction framed by spring blossoms", "Business Insurance",
     "Protect your business with customized coverage from basic general liability to full BOPs with property, professional liability, workers' comp and more."),
    ("tile-sand", "quote.html?type=Car+insurance", "auto-drive.jpg", "Hand on a steering wheel in warm evening light", "Auto insurance needs",
     "We specialize in auto insurance. We compare a network of insurance companies to get your lowest rate."),
]

FEATURES = [
    ("Commercial and Personal", "All Forms of Commercial and Personal Insurance."),
    ("Exceptional Customer Service", "We're known for our dedicated exceptional customer service."),
    ("Knowledgeable advice", "Experienced and Knowledgeable advice in all forms of coverage."),
    ("Competitive Rates", "We work tirelessly to find you the best possible rates."),
]

CARRIERS = [
    ("national.png", "National General", "https://www.nationalgeneral.com/"),
    ("liberty.png", "Liberty Mutual", "https://www.libertymutual.com/"),
    ("travelers.png", "Travelers", "https://www.travelers.com/"),
    ("cna.png", "CNA", "https://www.cna.com/"),
    ("amtrust.png", "AmTrust", "https://amtrustfinancial.com/"),
    ("hartford.png", "The Hartford", "https://www.thehartford.com/"),
]


def carriers_strip():
    logos = "".join(
        f'<a href="{url}" target="_blank" rel="noopener" title="{name}"><img src="assets/img/carriers/{img}" alt="{name}" loading="lazy"></a>'
        for img, name, url in CARRIERS
    )
    return f"""
<section class="carriers">
  <div class="wrap">
    <p class="eyebrow center">Proud agent of</p>
    <div class="carrier-row">{logos}</div>
  </div>
</section>"""


TASKS = [
    ("quote.html", "chat", "Get a quote", "Life, home, car or business"),
    ("pay.html", "card", "Pay Online", "Secure payment by ePayPolicy"),
    ("claims.html", "alert", "Report a Claim", "Send us the details"),
    ("certificates.html", "doc", "Certificates/Binders/Evidence", "Request Form"),
]

STATS = [
    (15, "+", "Years of experience"),
    (30, "+", "Types of coverage"),
    (12, "+", "Leading carriers"),
]


def task_panel():
    cards = "".join(
        f'<a class="task" href="{href}"><span class="task-ic">{icon(ic, 24)}</span>'
        f'<span class="task-txt"><strong>{title.replace("/", "/<wbr>")}</strong><small>{sub}</small></span>'
        f'<span class="task-go">{icon("arrow", 18)}</span></a>'
        for href, ic, title, sub in TASKS
    )
    return f"""
<section class="section tight reveal">
  <div class="wrap">
    <div class="tasks-panel">
      <p class="eyebrow">What do you need today?</p>
      <div class="tasks">{cards}</div>
    </div>
  </div>
</section>"""


def stats_band():
    items = "".join(
        f'<div class="stat"><span class="stat-num" data-count="{n}" data-suffix="{suf}">{n}{suf}</span><span class="stat-lbl">{lbl}</span></div>'
        for n, suf, lbl in STATS
    )
    return f'<div class="stats">{items}</div>'


def map_embed():
    return (f'<div class="map"><iframe title="Map to Chein Insurance Agency" loading="lazy" '
            f'referrerpolicy="no-referrer-when-downgrade" src="{MAP_EMBED}"></iframe></div>')


def default_hero():
    return f"""
<section class="hero">
  <div class="wrap center-text">
    <span class="pill">All Forms of Commercial and Personal Insurance</span>
    <h1>Welcome to Chein Insurance Agency, Inc.</h1>
    <p class="lede">Your trusted full service insurance brokerage firm.</p>
    <div class="btn-row center">
      <a class="btn btn-orange" href="quote.html">Get a quote</a>
      <a class="btn btn-ghost" href="tel:{PHONE_TEL}">{icon("phone", 18)} {PHONE}</a>
    </div>
  </div>
  <div class="wrap">
    <div class="hero-photo">
      <img src="assets/img/hero-dumbo.jpg" alt="Brooklyn street with the Manhattan Bridge in view" width="1067" height="1600">
      <div class="hero-badge"><strong>Chein Insurance Agency, Inc.</strong><span>{STREET}, {CITY}</span></div>
    </div>
  </div>
</section>
"""


def build_home(filename="index.html", hero=None, body_class="", extra_css=None, after_hero=""):
    quotes = "".join(
        f'<figure class="quote">'
        f'<blockquote>&ldquo;{q}&rdquo;</blockquote><figcaption>{who}</figcaption></figure>'
        for q, who in TESTIMONIALS
    )
    tiles = "".join(
        f"""
    <a class="tile {cls}" href="{href}">
      <div class="tile-img"><img src="assets/img/{img}" alt="{alt}" loading="lazy"></div>
      <h2>{title}</h2>
      <p>{text}</p>
      <span class="tile-link">Get a quote {icon("arrow", 16)}</span>
    </a>"""
        for cls, href, img, alt, title, text in SLIDES
    )
    features = "".join(f"<li><strong>{t}</strong><span>{d}</span></li>" for t, d in FEATURES)
    body = (hero if hero is not None else hero_trusted()) + f"""

{after_hero}{task_panel()}

<section class="section tight reveal">
  <div class="wrap tiles">{tiles}
  </div>
</section>

<section class="section reveal">
  <div class="wrap why">
    <div>
      <p class="eyebrow">Chein Insurance Agency, Inc.</p>
      <h2 class="h2">Your trusted full service insurance brokerage firm.</h2>
    </div>
    <ul class="why-list">{features}</ul>
  </div>
</section>

<section class="testimonials">
  <div class="wrap">
    <div class="reveal">{stats_band()}</div>
    <h2 class="h2 light reveal">What our clients say</h2>
    <div class="quote-grid reveal">{quotes}</div>
    <p class="reviews-link reveal"><a href="{REVIEWS_URL}" target="_blank" rel="noopener">See our reviews on Google {icon("arrow", 16)}</a></p>
  </div>
</section>

<div class="reveal">{carriers_strip()}</div>

<section class="section reveal">
  <div class="wrap">
    <div class="hello">
      <div class="hello-copy">
        <h2 class="h2">Contact Us</h2>
        <ul class="contact-list">
          <li>{icon("pin")}<a href="{MAPS_URL}" target="_blank" rel="noopener">Chein Insurance Agency, Inc.<br>{STREET}<br>{CITY}</a></li>
          <li>{icon("phone")}<a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
        {map_embed()}
      </div>
      {contact_form("home-contact")}
    </div>
  </div>
</section>"""
    page(filename, "Chein Insurance - Personal and business insurance",
         "Chein Insurance Agency, Inc. is a full service insurance brokerage firm in Brooklyn, NY offering all forms of commercial and personal insurance.",
         body, active="index.html", body_class=body_class, extra_css=extra_css)


def address_card(title="Address"):
    return f"""
<aside class="side-card">
  <h2>{title}</h2>
  <ul class="contact-list">
    <li>{icon("pin")}<a href="{MAPS_URL}" target="_blank" rel="noopener">Chein Insurance Agency, Inc.<br>{STREET}<br>{CITY}</a></li>
    <li>{icon("phone")}<a href="tel:{PHONE_TEL}">{PHONE}</a></li>
    <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
  </ul>
</aside>"""


def contact_form(form_id):
    fields = (field("Contact name", "name", required=True, autocomplete="name")
              + field("Phone", "phone", "tel", autocomplete="tel")
              + field("Contact email", "email", "email", required=True, autocomplete="email", full=True)
              + field("Message", "message", "textarea", required=True, full=True))
    return form(form_id, fields, "Send message")


def coverage_block(anchor, title, text, img=None, alt=""):
    media = f'<img class="cov-img" src="{img}" alt="{alt}" loading="lazy">' if img else ""
    return f"""
<section class="cov" id="{anchor}">
  <div class="cov-text">
    <h2 class="h2">{title}</h2>
    <p>{text}</p>
    <a class="btn btn-orange" href="quote.html">Get a quote</a>
  </div>
  {media}
</section>"""


def build_personal():
    body = page_head("Personal insurance", "Personal Insurance", "All Forms of Commercial and Personal Insurance.")
    body += '<div class="wrap stack">'
    home = SLIDES[0]
    auto = SLIDES[2]
    body += coverage_block("home", "Home Insurance", home[5], "assets/img/home-brownstones.jpg", home[3])
    body += coverage_block("auto", "Auto insurance needs", auto[5], "assets/img/auto-drive.jpg", auto[3])
    body += coverage_block("life", "Life Insurance", "Coverage to fit your individual needs.")
    body += "</div>"
    page("personal.html", "Personal Insurance", "Home, auto and life insurance from Chein Insurance Agency, Inc. in Brooklyn, NY.", body)


def build_business():
    biz = SLIDES[1]
    body = page_head("Business insurance", "Business Insurance", biz[5])
    chips = "".join(f'<li>{icon("check", 18)}<span>{c}</span></li>' for c in
                    ["General liability", "BOPs (business owner's policies)", "Property", "Professional liability", "Workers' comp"])
    body += f"""
<section class="section tight">
  <div class="wrap">
    <img class="banner-img" src="assets/img/business-banner.jpg" alt="Brick commercial building with golden trees out front">
    <div class="cov">
      <div class="cov-text">
        <h2 class="h2">Customized coverage</h2>
        <ul class="checks">{chips}</ul>
        <a class="btn btn-orange" href="quote.html">Get a quote</a>
      </div>
      <div class="callout" style="margin:0">
        <div><h2>Certificates/Binders/Evidence</h2><p>Certificates, Binders &amp; Evidence Request Form.</p></div>
        <a class="btn btn-teal" href="certificates.html">Request Form</a>
      </div>
    </div>
  </div>
</section>"""
    page("business.html", "Business Insurance",
         "Business insurance from Chein Insurance Agency: general liability, BOPs, property, professional liability, workers' comp and more.", body)


def two_col(form_html, aside_html):
    return f'<section class="section tight"><div class="wrap two-col">{form_html}{aside_html}</div></section>'


def person_fields():
    return (field("Name", "name", required=True, autocomplete="name", placeholder="Add your full name")
            + field("Named insured", "named_insured", required=True)
            + field("Phone number", "phone", "tel", required=True, autocomplete="tel")
            + field("Mobile phone", "mobile", "tel", autocomplete="tel")
            + field("Email", "email", "email", required=True, autocomplete="email", full=True)
            + field("Address", "address", autocomplete="address-line1", full=True)
            + field("Address line 2", "address2", autocomplete="address-line2", full=True)
            + field("City", "city", autocomplete="address-level2")
            + field("State", "state", autocomplete="address-level1")
            + field("Zip", "zip", autocomplete="postal-code"))


def build_claims():
    body = page_head("Claim Form", "Report a Claim", "")
    fields = person_fields() + field("Notes", "notes", "textarea", full=True, placeholder="Add any additional information")
    body += two_col(form("claim-form", fields, "Submit"), address_card())
    page("claims.html", "Report a Claim", "Report an insurance claim to Chein Insurance Agency, Inc.", body)


def build_certificates():
    body = page_head("Request Form", "Certificates, Binders &amp; Evidence Request Form", "")
    checks = ["Certificate holder", "Evidence", "Binder", "Mortgagee", "Loss payee", "Other", "Additional insured"]
    check_html = "".join(
        f'<label class="check"><input type="checkbox" name="request_type" value="{c}"> {c}</label>' for c in checks
    )
    fields = (person_fields()
              + f'<fieldset class="full"><legend class="lbl">Check if applicable</legend><div class="checks-grid">{check_html}</div></fieldset>'
              + field("Notes", "notes", "textarea", full=True, placeholder="Add any additional information"))
    body += two_col(form("cert-form", fields, "Submit"), address_card())
    page("certificates.html", "Certificates, Binders & Evidence",
         "Certificates, Binders & Evidence Request Form for Chein Insurance Agency, Inc. clients.", body)


QUOTE_TYPES = [
    ("Life insurance", "heart"),
    ("Home insurance", "home"),
    ("Car insurance", "car"),
    ("Business insurance", "store"),
]

QUOTE_QUESTIONS = {
    "Home insurance": [("Do you own or rent?", "home_status", ["Own", "Rent", "Landlord / rental property"])],
    "Car insurance": [("How many vehicles?", "vehicles", ["1", "2", "3 or more"])],
    "Business insurance": [("What kind of business?", "business_type", None),
                           ("How many employees?", "employees", ["Just me", "2-10", "11-50", "More than 50"])],
    "Life insurance": [("Coverage for", "life_for", ["Myself", "Myself and my spouse", "Not sure yet"])],
}


def build_quote():
    body = page_head("Quote Request", "Quote Request", "Three quick steps. We'll compare carriers for you.")
    type_cards = "".join(
        f'<label class="pick"><input type="radio" name="type" value="{t}" required>'
        f'<span class="pick-ic">{icon(ic, 26)}</span><span>{t}</span></label>'
        for t, ic in QUOTE_TYPES
    )
    detail_html = ""
    for qtype, questions in QUOTE_QUESTIONS.items():
        rows = ""
        for label, name, options in questions:
            if options:
                rows += select(label, name, options, required=False, full=True)
            else:
                rows += field(label, name, full=True)
        detail_html += f'<div class="cond" data-for="{qtype}">{rows}</div>'
    step2 = (detail_html
             + field("Zip code", "zip", autocomplete="postal-code")
             + field("Current policy renews on", "renewal", "date"))
    step3 = (field("Contact name", "name", required=True, autocomplete="name")
             + field("Phone", "phone", "tel", autocomplete="tel")
             + field("Contact email", "email", "email", required=True, autocomplete="email", full=True)
             + field("Message", "message", "textarea", full=True))
    wizard = f"""
<form class="form wizard" id="quote-form" novalidate data-form data-wizard{form_attrs("quote-form")}>
  <div class="progress" aria-hidden="true"><span></span></div>
  <p class="step-count" aria-live="polite">Step <b>1</b> of 3</p>
  <fieldset class="step active" data-step="1">
    <legend class="step-title">What would you like to insure?</legend>
    <div class="picks">{type_cards}</div>
  </fieldset>
  <fieldset class="step" data-step="2">
    <legend class="step-title">A few details</legend>
    <div class="form-grid">{step2}</div>
  </fieldset>
  <fieldset class="step" data-step="3">
    <legend class="step-title">How can we reach you?</legend>
    <div class="form-grid">{step3}</div>
  </fieldset>
  <div class="hp" aria-hidden="true"><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
  <div class="wizard-nav">
    <button class="btn btn-ghost" type="button" data-back hidden>Back</button>
    <button class="btn btn-orange" type="button" data-next>Next {icon("arrow", 18)}</button>
    <button class="btn btn-orange" type="submit" data-submit hidden>Request my quote</button>
  </div>
{form_status()}
</form>"""
    body += two_col(wizard, address_card())
    page("quote.html", "Quote Request", "Request a life, home, car or business insurance quote from Chein Insurance Agency, Inc.", body)


def build_contact():
    body = page_head("Contact", "Contact Us", "")
    body += two_col(contact_form("contact-form"), "<div>" + address_card() + map_embed() + "</div>")
    page("contact.html", "Contact Us", f"Contact Chein Insurance Agency, Inc. at {STREET}, {CITY}. Phone {PHONE}, email {EMAIL}.", body)


def build_about():
    photo = ROOT / "assets" / "img" / "pinchus-chein.jpg"
    PERSON_PHOTO = ('<img class="avatar" src="assets/img/pinchus-chein.jpg" alt="Pinchus Chein">' if photo.exists()
                    else '<div class="avatar" aria-hidden="true">PC</div>')
    body = page_head("About Us", "About Chein Insurance Agency", "")
    offers = "".join(f"<li>{o}</li>" for o in [
        "All Forms of Commercial and Personal Insurance.",
        "Access to a wide array of Insurance Companies.",
        "Coverage to fit your individual needs.",
        "Experienced and Knowledgeable advice in all forms of coverage.",
    ])
    body += f"""
<section class="section tight">
  <div class="wrap two-col about">
    <div class="prose">
      <p>When it comes to choosing an insurance brokerage firm, it's important to have someone you know and trust to guide you. As an independent insurance brokerage firm, we are committed to providing corporate and personal clients alike with a complete array of commercial and personal insurance products coupled with the highest level of friendly and professional customer service to help you decide on the most appropriate coverage to suit your needs.</p>
      <h2>At Chein Insurance Agency we offer:</h2>
      <ol class="numbered">{offers}</ol>
      <h2>Established and reliable</h2>
      <p>We are independent insurance brokers, which means we work for you, not for the insurance company! Chein Insurance Agency prides itself on the individualized, personal attention we give each of our clients, affording you brokerage service you trust and value. No matter what type of insurance you need, we understand the challenges you face and with great expertise we can help you obtain the right insurance plan to meet your individual needs.</p>
    </div>
    <aside class="side-card">
      <h2>Our Team</h2>
      <div class="person">
        {PERSON_PHOTO}
        <div><strong>Pinchus Chein</strong><span>President / CEO</span></div>
      </div>
      <a class="btn btn-orange btn-block" href="quote.html">Get a quote</a>
      <a class="btn btn-ghost btn-block" href="tel:{PHONE_TEL}">{icon("phone", 18)} {PHONE}</a>
    </aside>
  </div>
</section>
{carriers_strip()}"""
    page("about.html", "About Us", "About Chein Insurance Agency, Inc., an independent insurance brokerage firm in Brooklyn, NY.", body)


def build_pay():
    body = page_head("Pay Online", "Pay Online",
                     "Payments are processed securely by ePayPolicy. You'll leave this site to complete your payment.")
    body += f"""
<section class="section tight">
  <div class="wrap two-col">
    <div class="pay-card">
      <div class="pay-icon">{icon("lock", 28)}</div>
      <h2>Pay my bill</h2>
      <p>Opens Chein Insurance Agency's secure ePayPolicy page in a new tab.</p>
      <a class="btn btn-orange btn-lg" href="{PAY_URL}" target="_blank" rel="noopener">Pay Online {icon("arrow", 18)}</a>
      <p class="small">Your card or bank details are never stored on this website.</p>
    </div>
    <aside class="side-card">
      <h2>Have this ready</h2>
      <ul class="plain">
        <li><strong>Your name</strong> as it appears on the policy</li>
        <li><strong>Your policy number</strong> or invoice number</li>
        <li><strong>The amount due</strong></li>
        <li><strong>A card or bank account</strong> (ePayPolicy shows accepted payment methods before you confirm)</li>
      </ul>
      <p>Questions about your bill? Call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
    </aside>
  </div>
</section>"""
    page("pay.html", "Pay Online", "Pay your Chein Insurance Agency bill online through ePayPolicy.", body)


def clean_glossary():
    raw = json.loads((SRC / "glossary.json").read_text(encoding="utf-8"))
    fixes = {
        "TRUCKMENS LIABILITY FORM": "TRUCKMEN'S LIABILITY FORM",
        "LESSEE (Leasee)": "LESSEE",
        "ERISA (Employment Retirement Income Security Act of 1974)": "ERISA (Employee Retirement Income Security Act of 1974)",
        "GENERAL AVERAGE IN FULL -aka- G-A IN FULL": "GENERAL AVERAGE IN FULL (G/A IN FULL)",
        "EMPLOYERS LIABILITY INSURANCE": "EMPLOYER'S LIABILITY INSURANCE",
        "EMPLOYERS NON-OWNERSHIP AUTOMOBILE LIABILITY": "EMPLOYER'S NON-OWNERSHIP AUTOMOBILE LIABILITY",
        "WORKERS COMPENSATION": "WORKERS' COMPENSATION",
        "DECLARATION PAGE": "DECLARATIONS PAGE",
    }
    seen = set()
    out = []
    for term, definition in raw:
        term = fixes.get(term, term)
        if term in seen:
            continue
        seen.add(term)
        definition = definition.replace('Free Alongside Ship"', '"Free Alongside Ship"')
        definition = re.sub(r"\bleasee\b", "lessee", definition)
        definition = re.sub(r"\s+", " ", definition).strip()
        if definition and definition[-1] not in '.)"':
            definition += "."
        if definition.endswith('"') and not definition.endswith('."'):
            definition = definition[:-1] + '."'
        out.append((term, definition))
    out.sort(key=lambda kv: re.sub(r"[^A-Z0-9 ]", "", kv[0].upper()))
    return out


ACRONYMS = {"COBRA", "CGL", "CPL", "EDP", "ERISA", "ERP", "FAS", "FAC", "FOB", "FPA", "HMO", "ICC", "MAR", "C", "F", "G/A"}
SMALL_WORDS = {"of", "and", "or", "to", "as", "in", "the", "by", "for", "on"}


def display_term(term):
    words = []
    for i, word in enumerate(term.split(" ")):
        core = word.strip("()")
        if core in ACRONYMS or core == "&" or not core.isupper():
            words.append(word)
        elif i > 0 and core.lower() in SMALL_WORDS:
            words.append(word.lower())
        else:
            words.append("-".join(
                re.sub(r"[a-z]", lambda m: m.group(0).upper(), part.lower(), count=1)
                for part in word.split("-")
            ))
    return " ".join(words)


def build_definitions():
    terms = clean_glossary()
    letters = sorted({t[0][0] for t in terms})
    jump = "".join(f'<a href="#letter-{l}">{l}</a>' for l in letters)
    groups = []
    for l in letters:
        rows = "".join(
            f'<div class="term" data-term="{html.escape(t.lower())} {html.escape(d.lower())}"><dt>{html.escape(display_term(t))}</dt><dd>{html.escape(d)}</dd></div>'
            for t, d in terms if t[0] == l
        )
        groups.append(f'<section class="letter-group" id="letter-{l}"><h2>{l}</h2><dl>{rows}</dl></section>')
    body = page_head("A-Z Index", "Insurance Definitions", "")
    body += f"""
<section class="section tight">
  <div class="wrap">
    <div class="glossary-tools">
      <input type="search" id="glossary-search" placeholder="Search terms, e.g. deductible" aria-label="Search insurance terms">
      <nav class="az" aria-label="Jump to letter">{jump}</nav>
    </div>
    <p id="glossary-empty" class="empty" hidden>No terms match your search.</p>
    <div class="glossary">{''.join(groups)}</div>
  </div>
</section>"""
    page("definitions.html", "Insurance Definitions", "A plain-English glossary of common insurance terms from A to Z.", body)


def build_404():
    body = page_head("Page not found", "Sorry, we can't find that page.",
                     f'Try the <a href="index.html">home page</a> or call us at <a href="tel:{PHONE_TEL}">{PHONE}</a>.')
    page("404.html", "Page Not Found", "Page not found.", body, active="")


# ---------------------------------------------------------------------------
# Home page concepts (feedback round 1, 2026-11-29): new top section options.
# Built into /concepts/, each a full home page linking back to the main site.
# ---------------------------------------------------------------------------

HERO_TABS = [
    ("car", "Auto", "car", "Auto insurance",
     "We specialize in auto insurance. We compare a network of 12+ insurance companies to get your lowest rate.",
     "quote.html?type=Car+insurance", "Start a car quote", "auto-drive.jpg"),
    ("home", "Home", "home", "Home insurance",
     "More than 30 types of home coverage, customized to exactly what you need, when you need it.",
     "quote.html?type=Home+insurance", "Start a home quote", "home-brownstones.jpg"),
    ("business", "Business", "store", "Business insurance",
     "From basic general liability to full BOPs with property, professional liability, workers' comp and more.",
     "quote.html?type=Business+insurance", "Start a business quote", "business-construction.jpg"),
    ("life", "Life", "heart", "Life insurance",
     "Protect the people who count on you, with advice on the right type and amount of coverage.",
     "quote.html?type=Life+insurance", "Start a life quote", "hero-dumbo.jpg"),
    ("certs", "Certificates", "doc", "Certificates, binders & evidence",
     "Need a certificate of insurance, a binder or evidence of coverage? Send us the request online.",
     "certificates.html", "Request a certificate", "business-banner.jpg"),
]


def hero_tabs(uid, keys=None, with_img=False, label_suffix=""):
    items = [t for t in HERO_TABS if keys is None or t[0] in keys]
    tabs, panels = [], []
    for i, (key, label, ic, title, text, href, cta, img) in enumerate(items):
        sel = "true" if i == 0 else "false"
        tabs.append(
            f'<button class="qt-tab" role="tab" id="{uid}-t-{key}" aria-controls="{uid}-p-{key}" aria-selected="{sel}"'
            f'{"" if i == 0 else " tabindex=\"-1\""}><span class="qt-ic">{icon(ic, 20)}</span><span class="qt-lbl">{label}{label_suffix}</span></button>')
        pic = f'<div class="qt-img"><img src="assets/img/{img}" alt="" loading="lazy"></div>' if with_img else ""
        panels.append(
            f'<div class="qt-panel" role="tabpanel" id="{uid}-p-{key}" aria-labelledby="{uid}-t-{key}"{"" if i == 0 else " hidden"}>'
            f'{pic}<div class="qt-body"><h3>{title}</h3><p>{text}</p>'
            f'<a class="btn btn-orange" href="{href}">{cta} {icon("arrow", 18)}</a></div></div>')
    return (f'<div class="qtabs" data-tabs><div class="qt-list" role="tablist" aria-label="What do you want to insure?">'
            f'{"".join(tabs)}</div><div class="qt-panels">{"".join(panels)}</div></div>')


def call_btn(cls="btn btn-ghost"):
    return f'<a class="{cls}" href="tel:{PHONE_TEL}">{icon("phone", 18)} {PHONE}</a>'


def hero_classic():
    return f"""
<section class="hx hx-classic">
  <div class="wrap hx-grid">
    <div class="hx-copy">
      <p class="hx-kicker">Independent insurance broker &middot; Brooklyn, NY</p>
      <h1>Insurance for your home, car and business.</h1>
      <p class="lede">We compare 12+ leading carriers to find you the right coverage at the right price, with the personal service of a local agency for over 15 years.</p>
      <div class="btn-row"><a class="btn btn-orange btn-lg" href="quote.html">Get a free quote</a>{call_btn("btn btn-ghost btn-lg")}</div>
      <ul class="hx-trust"><li>{icon("check", 18)} 15+ years in business</li><li>{icon("check", 18)} 12+ carriers compared</li><li>{icon("check", 18)} Personal &amp; commercial</li></ul>
    </div>
    <div class="hx-media"><img src="assets/img/hero-dumbo.jpg" alt="Brooklyn street with the Manhattan Bridge in view" width="1066" height="1600"></div>
  </div>
  <div class="wrap hx-tabs-wrap">{hero_tabs("c1")}</div>
</section>
"""


def hero_trusted():
    return f"""
<section class="hx hx-trusted">
  <img class="hx-bg" src="assets/img/hero-dumbo.jpg" alt="" width="1066" height="1600">
  <div class="wrap hx-grid">
    <div class="hx-copy">
      <p class="hx-kicker">Chein Insurance Agency, Inc. &middot; Brooklyn, NY</p>
      <h1>Coverage you can count on. A broker who picks up the phone.</h1>
      <p class="lede">All forms of commercial and personal insurance. We shop 12+ leading carriers so you don't have to.</p>
      <div class="btn-row">{call_btn("btn btn-white")}</div>
    </div>
    <div class="hx-card">
      <p class="hx-card-title">Get a quote</p>
      {hero_tabs("c2", keys=["car", "home", "business", "life"])}
    </div>
  </div>
</section>
"""


def hero_neighbor():
    return f"""
<section class="hx hx-neighbor">
  <div class="wrap center-text">
    <h1>Brooklyn's neighborhood insurance broker.</h1>
    <p class="lede">Home, auto, business and life insurance from 12+ leading carriers, with one local team that knows you by name.</p>
  </div>
  <div class="wrap">{hero_tabs("c3")}</div>
  <div class="wrap hx-mosaic">
    <figure class="m1"><img src="assets/img/hero-dumbo.jpg" alt="Brooklyn street with the Manhattan Bridge in view"></figure>
    <figure class="m2"><img src="assets/img/home-brownstones.jpg" alt="Tree-lined Brooklyn brownstone block"></figure>
    <figure class="m3"><img src="assets/img/auto-drive.jpg" alt="Hand on a steering wheel"></figure>
    <div class="m4"><strong>15+</strong><span>years serving Brooklyn</span></div>
    <div class="m5"><strong>12+</strong><span>carriers compared for you</span></div>
  </div>
</section>
"""


def carrier_ticker():
    names = ["National General", "Liberty Mutual", "Travelers", "CNA", "AmTrust", "The Hartford", "12+ carriers compared", "One call", "Personal &amp; commercial"]
    row = "".join(f"<span>{n}</span>" for n in names)
    return f'<div class="ticker" aria-hidden="true"><div class="ticker-track">{row}{row}</div></div>'


def hero_bold():
    return f"""
<section class="hx hx-bold">
  <div class="wrap hx-grid">
    <div class="hx-copy">
      <p class="hx-kicker">Chein Insurance &middot; Brooklyn, NY</p>
      <h1>We shop.<br>You save.<br><em>You're covered.</em></h1>
      <p class="lede">One broker. 12+ carriers. Every kind of personal and commercial insurance, without the runaround.</p>
      <div class="btn-row"><a class="btn btn-orange btn-lg" href="quote.html">Get my quote</a>{call_btn("btn btn-outline-light btn-lg")}</div>
    </div>
    <div class="hx-side">{hero_tabs("c4")}</div>
  </div>
</section>
{carrier_ticker()}
"""


def hero_brutal():
    return f"""
<section class="hx hx-brutal">
  <div class="wrap">
    <p class="hx-kicker">Chein Insurance Agency &mdash; Brooklyn, NY &mdash; Est. 15+ years</p>
    <div class="hx-grid">
      <div class="hx-words">
        <h1 class="sr-only">Insurance for your car, home, business and life</h1>
        {hero_tabs("c5", keys=["car", "home", "business", "life"], with_img=True, label_suffix=".")}
      </div>
    </div>
    <div class="hx-bar"><span>Covered.</span><span>12+ carriers. One call.</span>{call_btn("btn btn-black")}</div>
  </div>
</section>
"""


CONCEPTS = [
    ("1-classic.html", "c-classic", hero_classic, "Classic", "Conservative",
     "Bigger logo, clear headline, photo on the side, and tabs under it (Auto, Home, Business, Life, Certificates) that each start a quote."),
    ("2-trusted.html", "c-trusted", hero_trusted, "Trusted", "Conservative",
     "Full-width Brooklyn photo with a quote box on the right. Like the big carriers' sites, but local."),
    ("3-neighborhood.html", "c-neighbor", hero_neighbor, "Neighborhood", "In between",
     "Large logo centered on top, a friendly headline, tabs in a row, and a photo mosaic with the key numbers."),
    ("4-bold.html", "c-bold", hero_bold, "Bold", "Edgy",
     "A dark site with huge type (\"We shop. You save. You're covered.\"), a numbered tab list and a scrolling carrier ticker."),
    ("5-poster.html", "c-brutal", hero_brutal, "Poster", "Edgiest",
     "Orange poster style with thick black lines. The giant words CAR. HOME. BUSINESS. LIFE. are the tabs, and the photo changes with each one."),
]


def build_concepts():
    global OUT, PREFIX, PAGE_PREFIX, LOGO, FAVICON
    OUT, PREFIX, PAGE_PREFIX, LOGO, FAVICON = ROOT / "concepts", "../", "../", "logo.png", "favicon.png"
    for fname, cls, hero_fn, *_ in CONCEPTS:
        build_home(fname, hero=hero_fn(), body_class=f"concept {cls}", extra_css="concepts.css")
    cards = "".join(
        f'<a class="cg-card" href="{f}"><span class="cg-tag cg-{tag.split()[0].lower()}">{tag}</span>'
        f'<strong>{i + 1}. {name}</strong><span>{desc}</span><em>Open full page &rarr;</em></a>'
        for i, (f, _, _, name, tag, desc) in enumerate(CONCEPTS)
    )
    (OUT / "index.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Home Page Concepts | Chein Insurance</title><meta name="robots" content="noindex, nofollow">
<link rel="icon" href="../assets/img/favicon.png">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#f8f3ed;color:#142a2d;font:400 16px/1.55 Inter,system-ui,sans-serif}}
.w{{max-width:1000px;margin:0 auto;padding:40px 16px 60px}}
h1{{font:800 clamp(28px,5vw,42px)/1.1 Manrope,sans-serif;margin:0 0 8px;color:#0f3236}}
p.l{{color:#56666a;margin:0 0 28px}}
.g{{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}}
.cg-card{{display:flex;flex-direction:column;gap:8px;background:#fff;border:1px solid #e4d9cc;border-radius:18px;padding:22px;text-decoration:none;color:inherit;transition:transform .2s,box-shadow .2s}}
.cg-card:hover{{transform:translateY(-3px);box-shadow:0 10px 30px rgba(20,42,45,.1)}}
.cg-card strong{{font:800 21px Manrope,sans-serif}}
.cg-card span:not(.cg-tag){{color:#56666a;font-size:15px}}
.cg-card em{{margin-top:auto;font:700 14px Manrope,sans-serif;font-style:normal;color:#e06a33}}
.cg-tag{{align-self:flex-start;font:700 12px Manrope,sans-serif;text-transform:uppercase;letter-spacing:.08em;padding:4px 10px;border-radius:99px}}
.cg-conservative{{background:#dde8e2;color:#0e5a5e}}.cg-in{{background:#f0e3d4;color:#6b4a2c}}
.cg-edgy,.cg-edgiest{{background:#142a2d;color:#f6b48f}}
.back{{display:inline-block;margin-top:28px;color:#0e5a5e;font-weight:600}}
</style></head><body><div class="w">
<h1>Home page concepts</h1>
<p class="l">Five options for the top of the home page, from conservative to edgy. Each link opens the whole home page so you can scroll it. All use the new number, 718-799-5608, and "12+ carriers".</p>
<div class="g">{cards}</div>
<a class="back" href="../index.html">&larr; Current version</a>
</div></body></html>
""", encoding="utf-8")
    PAGE_PREFIX = ""
    print("Built concepts into", OUT)


def build_all():
    build_home()
    build_personal()
    build_business()
    build_claims()
    build_certificates()
    build_quote()
    build_contact()
    build_about()
    build_pay()
    build_definitions()
    build_404()


def main():
    global OUT, PREFIX, LOGO, FAVICON
    for v in VARIANTS:
        OUT, PREFIX, LOGO, FAVICON = v["out"], v["prefix"], v["logo"], v["favicon"]
        build_all()
        print("Built site into", OUT)
    build_concepts()


if __name__ == "__main__":
    main()
