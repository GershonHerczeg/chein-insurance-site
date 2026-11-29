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

PHONE = "718-799-5602"
PHONE_TEL = "+17187995602"
EMAIL = "contact@chein-insurance.com"
STREET = "1609 East 29th Street"
CITY = "Brooklyn, NY 11229"
PAY_URL = "https://chein-insurance.epaypolicy.com"
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=Chein+Insurance+Agency+1609+East+29th+Street+Brooklyn+NY+11229"

NAV = [
    ("personal.html", "Personal"),
    ("business.html", "Business"),
    ("claims.html", "Claims"),
    ("certificates.html", "Certificates"),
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
<div class="preview-bar" role="note">Design preview of the new chein-insurance.com &middot; Need us now? Call <a href="tel:{PHONE_TEL}">{PHONE}</a></div>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="Chein Insurance Agency, Inc. home">
      <img src="assets/img/logo.png" alt="Chein Insurance Agency, Inc." width="190" height="38">
    </a>
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">{icon("menu", 24)}</button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      {links}
      <a class="nav-phone" href="tel:{PHONE_TEL}">{icon("phone", 16)} {PHONE}</a>
      <a class="btn btn-teal btn-sm" href="pay.html">Pay my bill</a>
    </nav>
  </div>
</header>"""


def footer():
    return f"""
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <img class="footer-logo" src="assets/img/logo.png" alt="Chein Insurance Agency, Inc." width="170" height="34">
      <p>Independent insurance brokerage serving Brooklyn families and businesses for over 15 years.</p>
    </div>
    <div>
      <h3>Visit or call</h3>
      <p><a href="{MAPS_URL}" target="_blank" rel="noopener">{STREET}<br>{CITY}</a></p>
      <p><a href="tel:{PHONE_TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div>
      <h3>Insurance</h3>
      <ul>
        <li><a href="personal.html">Personal insurance</a></li>
        <li><a href="business.html">Business insurance</a></li>
        <li><a href="quote.html">Get a quote</a></li>
        <li><a href="definitions.html">Insurance definitions</a></li>
      </ul>
    </div>
    <div>
      <h3>Clients</h3>
      <ul>
        <li><a href="pay.html">Pay online</a></li>
        <li><a href="claims.html">Report a claim</a></li>
        <li><a href="certificates.html">Certificates, binders &amp; evidence</a></li>
        <li><a href="contact.html">Contact us</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-base">
    <span>&copy; 2026 Chein Insurance Agency, Inc. All rights reserved.</span>
    <span class="credits">Photos: Ashe Walker, Vanessa Krebs and Vitaly Gariev on Unsplash; Eugene Krasnaok (CC BY 4.0) via Wikimedia Commons.</span>
  </div>
</footer>
<script src="assets/site.js"></script>"""


def page(filename, title, description, body, active=None):
    full_title = title if filename == "index.html" else f"{title} | Chein Insurance Agency"
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
{header(active or filename)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
"""
    (ROOT / filename).write_text(doc, encoding="utf-8")


def page_head(eyebrow, h1, lede):
    return f"""
<section class="page-head">
  <div class="wrap narrow">
    <span class="pill">{eyebrow}</span>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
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


def form(form_id, fields_html, submit_label):
    return f"""
<form class="form" id="{form_id}" novalidate data-form>
  <div class="form-grid">{fields_html}</div>
  <div class="hp" aria-hidden="true"><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
  <button class="btn btn-orange" type="submit">{submit_label}</button>
  <p class="form-note">Fields marked <span class="req">*</span> are required. We reply within one business day.</p>
  <div class="form-done" role="status" hidden>
    {icon("check", 22)}
    <div><strong>Thanks, we have your request.</strong><br>
    <span>This is a design preview, so the form isn't connected yet. Until launch, please call <a href="tel:{PHONE_TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</span></div>
  </div>
</form>"""


def contact_card():
    return f"""
<aside class="side-card">
  <h2>Prefer to talk?</h2>
  <p>Call during business hours and you'll reach someone at our Brooklyn office.</p>
  <ul class="contact-list">
    <li>{icon("phone")}<a href="tel:{PHONE_TEL}">{PHONE}</a></li>
    <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
    <li>{icon("pin")}<a href="{MAPS_URL}" target="_blank" rel="noopener">{STREET}<br>{CITY}</a></li>
  </ul>
</aside>"""


TESTIMONIALS = [
    ("Thank you, Pinchus, for your professionalism and utmost attention. While many companies have forgotten what customer service is all about, Chein Insurance certainly has not.", "David Banks"),
    ("Chein Insurance is great for a small business like ours. We have used your fine service for several years now and found it to be perfect for our needs: reliable, professional, and user-friendly. Thank you!", "Alison Dunham"),
    ("I find Chein Insurance to be user-friendly and professional. They are very comfortable to work with.", "Michael D. Miller"),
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


def build_home():
    quotes = "".join(
        f'<figure class="quote"><blockquote>&ldquo;{q}&rdquo;</blockquote><figcaption>{who}</figcaption></figure>'
        for q, who in TESTIMONIALS
    )
    body = f"""
<section class="hero">
  <div class="wrap center-text">
    <span class="pill">Your Brooklyn neighbors for over 15 years</span>
    <h1>Good coverage starts with a good conversation.</h1>
    <p class="lede">We're an independent agency. We shop leading carriers for your home, car and business, then stay with you when it matters.</p>
    <div class="btn-row center">
      <a class="btn btn-orange" href="quote.html">Start a quote</a>
      <a class="btn btn-ghost" href="tel:{PHONE_TEL}">{icon("phone", 18)} {PHONE}</a>
    </div>
  </div>
  <div class="wrap">
    <div class="hero-photo">
      <img src="assets/img/hero-dumbo.jpg" alt="Brooklyn street with the Manhattan Bridge in view" width="1067" height="1600">
      <div class="hero-badge"><strong>Local, independent, here.</strong><span>Visit us at {STREET}, Brooklyn.</span></div>
    </div>
  </div>
</section>

<section class="section tight">
  <div class="wrap tiles">
    <a class="tile tile-teal" href="personal.html#home">
      <img src="assets/img/home-brownstones.jpg" alt="Tree-lined Brooklyn brownstone block in spring" loading="lazy">
      <h2>Home</h2>
      <p>Homeowners, condo, renters and landlord policies.</p>
      <span class="tile-link">Learn more {icon("arrow", 16)}</span>
    </a>
    <a class="tile tile-sand" href="personal.html#auto">
      <img src="assets/img/auto-drive.jpg" alt="Hand on a steering wheel in warm evening light" loading="lazy">
      <h2>Auto</h2>
      <p>We compare a network of insurance companies to get you the lowest rate.</p>
      <span class="tile-link">Learn more {icon("arrow", 16)}</span>
    </a>
    <a class="tile tile-sage" href="business.html">
      <img src="assets/img/business-owners.jpg" alt="Two smiling café owners standing behind their counter" loading="lazy">
      <h2>Business</h2>
      <p>General liability, BOPs, property, professional liability, workers' comp and more.</p>
      <span class="tile-link">Learn more {icon("arrow", 16)}</span>
    </a>
  </div>
</section>

<section class="section tight">
  <div class="wrap">
    <div class="client-bar">
      <div>
        <h2>Already a client?</h2>
        <p>Everything you need, without waiting on hold.</p>
      </div>
      <div class="client-actions">
        <a class="chip" href="pay.html">{icon("card", 18)} Pay a bill</a>
        <a class="chip" href="claims.html">{icon("alert", 18)} Report a claim</a>
        <a class="chip" href="certificates.html">{icon("doc", 18)} Get a certificate</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap why">
    <div>
      <p class="eyebrow">Why Chein</p>
      <h2 class="h2">A full-service brokerage that works for you, not the insurance company.</h2>
    </div>
    <ul class="why-list">
      <li><strong>Commercial and personal</strong><span>All forms of commercial and personal insurance under one roof.</span></li>
      <li><strong>Exceptional service</strong><span>We're known for dedicated, personal customer service.</span></li>
      <li><strong>Knowledgeable advice</strong><span>Experienced guidance on every type of coverage.</span></li>
      <li><strong>Competitive rates</strong><span>We work tirelessly to find you the best possible rate.</span></li>
    </ul>
  </div>
</section>

<section class="testimonials">
  <div class="wrap">
    <h2 class="h2 light">What our clients say</h2>
    <div class="quote-grid">{quotes}</div>
  </div>
</section>

{carriers_strip()}

<section class="section">
  <div class="wrap">
    <div class="hello">
      <div class="hello-copy">
        <h2 class="h2">Say hello.</h2>
        <p>Questions, quotes or a policy review. We reply within one business day.</p>
        <ul class="contact-list">
          <li>{icon("pin")}<a href="{MAPS_URL}" target="_blank" rel="noopener">{STREET}<br>{CITY}</a></li>
          <li>{icon("phone")}<a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
      </div>
      {form("home-contact",
            field("Your name", "name", required=True, autocomplete="name")
            + field("Phone", "phone", "tel", required=True, autocomplete="tel")
            + field("Email", "email", "email", autocomplete="email", full=True)
            + field("How can we help?", "message", "textarea", required=True, full=True),
            "Send message")}
    </div>
  </div>
</section>"""
    page("index.html", "Chein Insurance Agency, Inc. | Independent Insurance Broker in Brooklyn, NY",
         "Independent Brooklyn insurance agency for home, auto, life and business coverage. We compare leading carriers to find the right policy at the right rate.",
         body)


def coverage_block(anchor, title, intro, items, img=None, alt=""):
    lis = "".join(f"<li>{icon('check', 18)}<span><strong>{n}</strong> {d}</span></li>" for n, d in items)
    media = f'<img class="cov-img" src="{img}" alt="{alt}" loading="lazy">' if img else ""
    return f"""
<section class="cov" id="{anchor}">
  <div class="cov-text">
    <h2 class="h2">{title}</h2>
    <p>{intro}</p>
    <ul class="checks">{lis}</ul>
    <a class="btn btn-orange" href="quote.html">Get a {title.lower()} quote</a>
  </div>
  {media}
</section>"""


def build_personal():
    body = page_head("Personal insurance", "Protect your home, car and family.",
                     "As independent brokers we compare multiple insurance companies, so you get coverage that fits your needs and a rate that fits your budget.")
    body += '<div class="wrap stack">'
    body += coverage_block("home", "Home insurance",
                           "Coverage for the place you live or the property you rent out.",
                           [("Homeowners", "for the house, your belongings and your liability."),
                            ("Condo", "for your unit, improvements and personal property."),
                            ("Renters", "for your belongings and personal liability."),
                            ("Landlord", "for one- to four-family buildings you rent to others.")],
                           "assets/img/home-brownstones.jpg", "Tree-lined Brooklyn brownstone block in spring")
    body += coverage_block("auto", "Auto insurance",
                           "We specialize in auto insurance. We compare a network of insurance companies to get you the lowest rate.",
                           [("Liability and no-fault", "coverage required in New York State."),
                            ("Collision and comprehensive", "for damage to your own car."),
                            ("Multi-car and bundled policies", "that can lower what you pay.")],
                           "assets/img/auto-drive.jpg", "Hand on a steering wheel in warm evening light")
    body += coverage_block("life", "Life insurance",
                           "Make sure the people who depend on you are taken care of.",
                           [("Term life", "for a set number of years at an affordable rate."),
                            ("Permanent life", "for lifelong protection.")])
    body += "</div>"
    page("personal.html", "Personal Insurance: Home, Auto & Life",
         "Homeowners, condo, renters, landlord, auto and life insurance in Brooklyn, compared across leading carriers.", body)


def build_business():
    body = page_head("Business insurance", "Coverage built around your business.",
                     "Protect your business with customized coverage, from basic general liability to full business owner's policies with property, professional liability, workers' comp and more.")
    items = [
        ("General liability", "Covers injuries and property damage to others caused by your business."),
        ("Business owner's policy (BOP)", "Packages property and liability coverage for small and mid-size businesses."),
        ("Commercial property", "Protects your building, equipment, inventory and furniture."),
        ("Professional liability", "Covers claims of errors or negligence in the services you provide."),
        ("Workers' compensation", "Required in New York for most employers; covers employee injuries on the job."),
        ("Commercial auto", "Covers vehicles your business owns or uses."),
    ]
    cards = "".join(f'<div class="card"><h3>{n}</h3><p>{d}</p></div>' for n, d in items)
    body += f"""
<section class="section tight">
  <div class="wrap">
    <img class="banner-img" src="assets/img/business-banner.jpg" alt="Two smiling café owners standing behind their counter">
    <div class="card-grid">{cards}</div>
    <div class="callout">
      <div><h2>Need a certificate for a job or a lease?</h2><p>Request a certificate of insurance, binder or evidence of coverage online.</p></div>
      <a class="btn btn-teal" href="certificates.html">Request a certificate</a>
    </div>
    <div class="center"><a class="btn btn-orange" href="quote.html">Get a business quote</a></div>
  </div>
</section>"""
    page("business.html", "Business Insurance",
         "General liability, BOPs, commercial property, professional liability and workers' compensation for Brooklyn businesses.", body)


def two_col(form_html, aside_html):
    return f'<section class="section tight"><div class="wrap two-col">{form_html}{aside_html}</div></section>'


def build_claims():
    body = page_head("Claims", "Report a claim.",
                     "Tell us what happened and we'll guide you through the next steps with your insurance company.")
    fields = (field("Your full name", "name", required=True, autocomplete="name")
              + field("Named insured", "named_insured", required=True, placeholder="Name on the policy")
              + field("Phone", "phone", "tel", required=True, autocomplete="tel")
              + field("Mobile phone", "mobile", "tel", autocomplete="tel")
              + field("Email", "email", "email", required=True, autocomplete="email", full=True)
              + field("Policy number", "policy", placeholder="If you have it")
              + field("Date of loss", "date_of_loss", "date")
              + field("Street address", "address", autocomplete="street-address", full=True)
              + field("City", "city", autocomplete="address-level2")
              + field("State", "state", autocomplete="address-level1")
              + field("ZIP", "zip", autocomplete="postal-code")
              + field("What happened?", "notes", "textarea", required=True, full=True))
    aside = f"""
<aside class="side-card">
  <h2>In an emergency</h2>
  <p>If anyone is hurt or in danger, call <strong>911</strong> first.</p>
  <h3>Then</h3>
  <ol class="steps">
    <li>Make sure everyone is safe and prevent further damage if you can.</li>
    <li>Take photos and write down names, phone numbers and plate numbers.</li>
    <li>Send us this form or call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</li>
  </ol>
</aside>"""
    body += two_col(form("claim-form", fields, "Submit claim"), aside)
    page("claims.html", "Report a Claim", "Report an insurance claim to Chein Insurance Agency and get help with next steps.", body)


def build_certificates():
    body = page_head("Certificates, binders & evidence", "Request proof of insurance.",
                     "Need a certificate of insurance (COI), binder or evidence of property insurance? Send the details and we'll prepare it.")
    checks = ["Certificate holder", "Additional insured", "Evidence of property insurance", "Binder", "Mortgagee", "Loss payee", "Other"]
    check_html = "".join(
        f'<label class="check"><input type="checkbox" name="request_type" value="{c}"> {c}</label>' for c in checks
    )
    fields = (field("Your full name", "name", required=True, autocomplete="name")
              + field("Named insured", "named_insured", required=True, placeholder="Name on the policy")
              + field("Phone", "phone", "tel", required=True, autocomplete="tel")
              + field("Mobile phone", "mobile", "tel", autocomplete="tel")
              + field("Email", "email", "email", required=True, autocomplete="email", full=True)
              + f'<fieldset class="full"><legend class="lbl">What do you need? <span class="opt">(check all that apply)</span></legend><div class="checks-grid">{check_html}</div></fieldset>'
              + field("Certificate holder / company name", "holder", full=True)
              + field("Holder street address", "address", full=True)
              + field("City", "city")
              + field("State", "state")
              + field("ZIP", "zip")
              + field("Notes", "notes", "textarea", full=True, placeholder="Project, lease or loan details, wording required, due date"))
    aside = """
<aside class="side-card">
  <h2>Good to know</h2>
  <ul class="plain">
    <li><strong>Certificate of insurance (COI):</strong> shows a third party, like a landlord or general contractor, that you carry coverage.</li>
    <li><strong>Binder:</strong> temporary proof of coverage until the policy is issued.</li>
    <li><strong>Evidence of property insurance:</strong> usually requested by a mortgage lender.</li>
  </ul>
  <p><a href="definitions.html">More insurance definitions &rarr;</a></p>
</aside>"""
    body += two_col(form("cert-form", fields, "Send request"), aside)
    page("certificates.html", "Certificates, Binders & Evidence",
         "Request a certificate of insurance, binder or evidence of property insurance from Chein Insurance Agency.", body)


def build_quote():
    body = page_head("Get a quote", "Tell us what you'd like to cover.",
                     "We'll compare carriers and get back to you within one business day.")
    fields = (select("Type of insurance", "type", ["Home", "Auto", "Life", "Business", "Other"], full=True)
              + field("Your name", "name", required=True, autocomplete="name")
              + field("Phone", "phone", "tel", required=True, autocomplete="tel")
              + field("Email", "email", "email", required=True, autocomplete="email", full=True)
              + field("Tell us a little more", "message", "textarea", full=True,
                      placeholder="Current carrier, renewal date, what you'd like covered"))
    body += two_col(form("quote-form", fields, "Request my quote"), contact_card())
    page("quote.html", "Get a Quote", "Request a home, auto, life or business insurance quote from Chein Insurance Agency in Brooklyn.", body)


def build_contact():
    body = page_head("Contact", "We're here to help.",
                     "Call, email, stop by the office or send a message below.")
    fields = (field("Your name", "name", required=True, autocomplete="name")
              + field("Phone", "phone", "tel", autocomplete="tel")
              + field("Email", "email", "email", required=True, autocomplete="email", full=True)
              + select("Type of insurance", "type", ["Home", "Auto", "Life", "Business", "Billing or payment", "Other"], required=False, full=True)
              + field("Message", "message", "textarea", required=True, full=True))
    aside = f"""
<aside class="side-card">
  <h2>Chein Insurance Agency, Inc.</h2>
  <ul class="contact-list">
    <li>{icon("pin")}<a href="{MAPS_URL}" target="_blank" rel="noopener">{STREET}<br>{CITY}</a></li>
    <li>{icon("phone")}<a href="tel:{PHONE_TEL}">{PHONE}</a></li>
    <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
  </ul>
  <a class="btn btn-ghost btn-block" href="{MAPS_URL}" target="_blank" rel="noopener">Get directions</a>
</aside>"""
    body += two_col(form("contact-form", fields, "Send message"), aside)
    page("contact.html", "Contact Us", f"Contact Chein Insurance Agency at {STREET}, {CITY}. Call {PHONE} or email {EMAIL}.", body)


def build_about():
    body = page_head("About us", "An agency you know and trust.",
                     "When it comes to choosing an insurance broker, it's important to have someone you know and trust to guide you.")
    body += f"""
<section class="section tight">
  <div class="wrap two-col about">
    <div class="prose">
      <p>As an independent insurance brokerage, Chein Insurance Agency is committed to providing corporate and personal clients alike with a complete range of commercial and personal insurance products, together with the highest level of friendly, professional customer service, to help you choose the coverage that best suits your needs.</p>
      <h2>Established and reliable</h2>
      <p>We are independent insurance brokers, which means we work for you, not for the insurance company. Chein Insurance Agency prides itself on the individual, personal attention we give each client, so you get brokerage service you can trust and value. No matter what type of insurance you need, we understand the challenges you face and have the expertise to help you find the right plan.</p>
      <h2>What we offer</h2>
      <ol class="numbered">
        <li>All forms of commercial and personal insurance.</li>
        <li>Access to a wide range of insurance companies.</li>
        <li>Coverage that fits your individual needs.</li>
        <li>Experienced, knowledgeable advice on every type of coverage.</li>
      </ol>
    </div>
    <aside class="side-card">
      <div class="person">
        <div class="avatar" aria-hidden="true">PC</div>
        <div><strong>Pinchus Chein</strong><span>President &amp; CEO</span></div>
      </div>
      <p>Over 15 years of personal service to Brooklyn families and businesses.</p>
      <a class="btn btn-orange btn-block" href="quote.html">Start a quote</a>
      <a class="btn btn-ghost btn-block" href="tel:{PHONE_TEL}">{icon("phone", 18)} {PHONE}</a>
    </aside>
  </div>
</section>
{carriers_strip()}"""
    page("about.html", "About Us", "Chein Insurance Agency is an independent Brooklyn insurance brokerage led by Pinchus Chein, serving clients for over 15 years.", body)


def build_pay():
    body = page_head("Pay online", "Pay your bill securely.",
                     "Payments are processed by ePayPolicy, our secure payment partner. You'll leave this site to complete your payment.")
    body += f"""
<section class="section tight">
  <div class="wrap two-col">
    <div class="pay-card">
      <div class="pay-icon">{icon("lock", 28)}</div>
      <h2>Ready to pay?</h2>
      <p>Click below to open Chein Insurance Agency's secure ePayPolicy page.</p>
      <a class="btn btn-orange btn-lg" href="{PAY_URL}" target="_blank" rel="noopener">Pay my bill {icon("arrow", 18)}</a>
      <p class="small">Opens chein-insurance.epaypolicy.com in a new tab. Your card or bank details are never stored on this website.</p>
    </div>
    <aside class="side-card">
      <h2>Have this ready</h2>
      <ul class="plain">
        <li><strong>Your name</strong> as it appears on the policy</li>
        <li><strong>Your policy number</strong> or invoice number</li>
        <li><strong>The amount due</strong></li>
        <li><strong>A credit/debit card or bank account</strong> (ePayPolicy shows accepted methods and any fees before you confirm)</li>
      </ul>
      <p>Questions about your bill? Call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
    </aside>
  </div>
</section>"""
    page("pay.html", "Pay Your Bill Online", "Pay your Chein Insurance Agency bill securely online through ePayPolicy.", body)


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
    body = page_head("Insurance definitions", "Insurance terms, in plain English.",
                     f"{len(terms)} common insurance terms from A to Z. Can't find what you're looking for? Ask us.")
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


def build_logo_options():
    body = page_head("Logo options", "Two versions of the logo.",
                     "Option A is the current logo. Option B keeps the same eagle and lettering, recolored to the site's teal and orange.")
    def opt(letter, name, img, note, param):
        return f"""
<div class="logo-opt">
  <p class="eyebrow">Option {letter} &middot; {name}</p>
  <div class="logo-stage light"><img src="assets/img/{img}" alt="Chein Insurance logo, option {letter}"></div>
  <div class="logo-stage header-mock"><img src="assets/img/{img}" alt=""><span>Personal &nbsp; Business &nbsp; Claims</span><span class="btn btn-teal btn-sm">Pay my bill</span></div>
  <p>{note}</p>
  <a class="btn btn-orange" href="index.html?logo={param}">View the site with Option {letter}</a>
</div>"""
    body += f"""
<section class="section tight">
  <div class="wrap logo-grid">
    {opt("A", "Current", "logo.png", "Original blue colors, as on chein-insurance.com today.", "original")}
    {opt("B", "Teal &amp; orange", "logo-teal.png", "Eagle in teal, name in deep teal, &ldquo;Agency Inc.&rdquo; and the eagle's eye in the site's orange.", "teal")}
  </div>
</section>"""
    page("logo-options.html", "Logo Options", "Compare the current Chein Insurance logo with a recolored version.", body, active="")


def build_404():
    body = page_head("Page not found", "Sorry, we can't find that page.",
                     f'Try the <a href="index.html">home page</a> or call us at <a href="tel:{PHONE_TEL}">{PHONE}</a>.')
    page("404.html", "Page Not Found", "Page not found.", body, active="")


def main():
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
    build_logo_options()
    build_404()
    print("Built site into", ROOT)


if __name__ == "__main__":
    main()
