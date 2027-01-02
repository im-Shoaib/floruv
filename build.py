#!/usr/bin/env python3
"""Floruv static site generator.

Edit CONFIG below (domain, email, prices), then run:  python3 build.py
Output: docs/ (the live site, clean URLs). Add --preview to also build preview/ (index.html links, for opening files locally).
"""
import json, os, shutil, sys
from industries import INDUSTRY_DATA, INDUSTRY_EXTRA
from blog import BLOG_POSTS
from photos import PHOTOS

# ---------------------------------------------------------------- CONFIG
CONFIG = {
    "site_url": "https://floruv.com",          # change to your real domain (no trailing slash)
    "name": "Floruv",
    "email": "floruvdigital@gmail.com",
    "founder": "Shoaib Ahmad",
    "updated": "2027-01-01",
    "prices": {                                  # Booked-Job System prices shown on the site (USD)
        "starter": "645",        # Launch system setup (one-time)
        "growth": "1,295",       # Growth system setup (one-time)
        "scale": "2,995",        # Scale system setup (one-time)
        "care": "99",           # Launch monthly: care, monitoring, reporting
        "seo": "297",            # Growth monthly: local SEO, reviews, follow-up
        "scale_monthly": "497",  # Scale monthly
        "webapp": "1,499",       # custom web app projects from
        "hourly": "75",          # out-of-scope Laravel / PHP work, per hour
    },
    "addons": {                                  # add-on prices used on Pricing + the cost calculator (USD)
        "extra_page": 49,        # each page above 10
        "copy_page": 35,         # we write the copy, per page
        "logo": 149,             # simple logo design
        "booking": 99,           # booking / appointment integration
        "ordering": 99,          # menu + online ordering links
        "blog": 149,             # blog setup with 1 starter article
        "multilingual": 349,     # second language
        "gbp_setup": 99,         # Google Business Profile setup (included in Growth)
    },
    "same_as": ["https://www.instagram.com/floruvdigital/"],
}
FORM_ACTION = "https://api.web3forms.com/submit"  # Web3Forms (free plan, recipient floruvdigital@gmail.com)
WEB3FORMS_ACCESS_KEY = "80e470c5-b5af-496e-8036-78ef6fef77fe"  # public form key, safe in HTML

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")

# ---------------------------------------------------------------- ICONS
ICONS = {
    "monitor": '<rect x="3" y="4" width="18" height="13" rx="2.5"/><path d="M8 21h8M12 17v4"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.9-3.9L3 9"/><path d="M3 4v5h5"/><path d="M4 13a8 8 0 0 0 14.9 3.9L21 15"/><path d="M21 20v-5h-5"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "check": '<path d="m5 12 5 5L20 7"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "tooth": '<path d="M7 3c-2.5 0-4 2-4 4.5 0 3 1.5 4.5 2 7 .5 2.5 1 6.5 2.5 6.5S9.5 17 12 17s3 4 4.5 4S18.5 17 19 14.5c.5-2.5 2-4 2-7C21 5 19.5 3 17 3c-2 0-3 1-5 1S9 3 7 3z"/>',
    "hammer": '<path d="m15 12-8.5 8.5a2.1 2.1 0 0 1-3-3L12 9"/><path d="M17.6 6.4 15 4l-3 3 5 5 3-3-2.4-2.6"/>',
    "utensils": '<path d="M4 3v7a3 3 0 0 0 3 3v8M7 3v6M10 3v7a3 3 0 0 1-3 3"/><path d="M17 21V3c-2 1.5-3 4-3 7v4h3"/>',
    "scale": '<path d="M12 3v18M5 21h14M6 7h12"/><path d="m6 7-3 7a3.5 3.5 0 0 0 6 0zM18 7l-3 7a3.5 3.5 0 0 0 6 0z"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5z"/><path d="m3 13 9 5 9-5"/>',
    "code": '<path d="m8 8-4 4 4 4"/><path d="m16 8 4 4-4 4"/><path d="m14 5-4 14"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "roof": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
    "sparkle": '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.1-6C9.5 14.5 12 13 13 12"/>',
    "car": '<path d="M4 16v-4l2-5h12l2 5v4z"/><path d="M6 16v2M18 16v2M4 12h16"/><circle cx="7.5" cy="14" r=".6"/><circle cx="16.5" cy="14" r=".6"/>',
    "pulse": '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
    "scissors": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>',
    "key": '<circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 9.3-9.3M17 6l3 3M14 9l2 2"/>',
}

def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'

# ---------------------------------------------------------------- SITE MAP
SERVICES = [
    ("services/booked-job-system/", "Booked-Job System", "phone",
     "For HVAC, plumbing, roofing and electrical firms: website, Google profile, missed-call text-back and instant lead follow-up in one system, with review requests and an AI assistant from Growth."),
    ("services/missed-call-text-back/", "Missed-Call Text-Back", "phone",
     "Every missed call gets an instant text with a booking link, so the conversation continues instead of moving to the next company."),
    ("services/white-label-development/", "White-Label Development", "layers",
     "For US, UK and EU agencies: Laravel, React, WordPress, landing pages and automation fulfilment under your brand, starting with a paid pilot."),
    ("services/custom-website-design/", "Custom Website Design", "monitor",
     "Mobile-first websites built from scratch to turn visitors into calls, bookings and quote requests."),
    ("services/ai-chatbots/", "AI Chatbots", "sparkle",
     "The AI assistant inside the Booked-Job System: answers questions, captures leads and books appointments 24/7."),
    ("services/ai-automation/", "AI Automation", "bolt",
     "The follow-up engine inside the Booked-Job System: missed calls, quotes, reviews and reminders handled automatically."),
    ("services/web-app-development/", "Web App Development", "layers",
     "Customer portals, dashboards and SaaS products built with React and Next.js, from prototype to launch."),
    ("services/laravel-php-development/", "Laravel & PHP Development", "code",
     "New Laravel apps, custom features, API integrations, bug fixes and upgrades for existing PHP sites."),
    ("services/website-redesign/", "Website Redesign", "refresh",
     "Turn an outdated, slow website into a fast, modern one, without losing your Google rankings."),
    ("services/local-seo/", "Local SEO", "pin",
     "Google Business Profile, local pages and review strategy so nearby customers find you first."),
    ("services/website-maintenance/", "Website Care Plans", "shield",
     "Hosting, updates, backups, security and small edits, handled every month for one flat fee."),
    ("services/conversion-landing-pages/", "Conversion Landing Pages", "chart",
     "One focused page for ads and product launches, built to turn clicks into leads, bookings and sales."),
]
INDUSTRIES = [("industries/" + d["slug"] + "/", d["label"], d["icon"]) for d in INDUSTRY_DATA]
NAV = [("services/", "Services"), ("industries/", "Industries"), ("work/", "Work"), ("pricing/", "Pricing"), ("blog/", "Guides"), ("about/", "About"), ("contact/", "Contact")]

# ---------------------------------------------------------------- HELPERS
class Ctx:
    def __init__(self, path, preview):
        self.path = path            # e.g. "services/local-seo/" or "" for home
        self.preview = preview
        self.depth = path.count("/") if path not in ("", "404.html") else 0
        self.og = None              # photo key used as the social share image
    def u(self, target):
        """Relative link from this page to target ('' = home, 'x/' dirs, files as-is)."""
        if self.path == "404.html" and not self.preview:
            return target if target.startswith("#") else "/" + target   # 404 is served at any URL
        pre = "../" * self.depth
        if target.startswith("#"):
            return target
        if target == "":
            return (pre or "./") + ("index.html" if self.preview else "")
        if target.endswith("/") and self.preview:
            return pre + target + "index.html"
        return pre + target
    def a(self, asset):
        if self.path == "404.html" and not self.preview:
            return "/assets/" + asset
        return "../" * self.depth + "assets/" + asset

def abs_url(path):
    return CONFIG["site_url"] + "/" + path

def P(key):
    return CONFIG["prices"][key]

def checklist(items):
    lis = "".join(f'<li>{icon("check")}<div>{t}<span>{d}</span></div></li>' for t, d in items)
    return f'<ul class="checklist">{lis}</ul>'

def faq_html(faqs):
    return '<div class="faq">' + "".join(
        f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs) + "</div>"

def faq_schema(faqs):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}

def breadcrumbs(ctx, trail):
    """trail: list of (path, name); last is current page."""
    items = [("", "Home")] + trail
    lis = []
    for i, (p, n) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li aria-current="page">{n}</li>')
        else:
            lis.append(f'<li><a href="{ctx.u(p)}">{n}</a></li>')
    html = f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{"".join(lis)}</ol></nav>'
    schema = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": abs_url(p)} for i, (p, n) in enumerate(items)]}
    return html, schema

def cta_band(ctx, title="Find out where your leads are leaking.",
             text="Get a free Lead Leak Audit: we check your website, Google profile, reviews, missed calls and lead follow-up, then show you the fixes that matter most — delivered by email within two business days.",
             btn="Get my free Lead Leak Audit", href="free-website-audit/"):
    return f'''<section class="section" aria-label="Get started"><div class="container">
<div class="cta-band metal"><div><h2>{title}</h2><p>{text}</p></div>
<div class="cta-actions"><a class="btn btn-primary" href="{ctx.u(href)}">{btn} {icon('arrow')}</a>
<a class="btn btn-light" href="{ctx.u('contact/')}">Talk to us</a></div><span class="ring" aria-hidden="true"></span></div>
</div></section>'''

def service_cards(ctx, exclude=None, variant=True, only=None):
    out = []
    i = 0
    for path, name, ic, desc in SERVICES:
        if only and path not in only:
            continue
        if path == exclude:
            continue
        key = path.split("/")[1]
        img = photo_figure(ctx, key, "thumb svc-img", sizes="(max-width: 700px) 85vw, 25vw")
        out.append(f'''<article class="card service-card svc{" svc-has-img" if img else ""}">{img}<span class="svc-num">{i + 1:02d}</span><div><span class="icon-tile">{icon(ic)}</span>
<h3><a href="{ctx.u(path)}" style="color:inherit;text-decoration:none">{name}</a></h3><p>{desc}</p></div>
<a class="card-link" href="{ctx.u(path)}" aria-label="Learn more about {name}">Learn more {icon('arrow')}</a></article>''')
        i += 1
    cls = "g-4" if len(out) == 4 else "g-3"
    return f'<div class="grid {cls} m-scroll">{"".join(out)}</div>'

SVC_SHORT = {"services/booked-job-system/": "Never miss another job", "services/missed-call-text-back/": "Missed call? Instant text back", "services/white-label-development/": "Fulfilment under your brand",
             "services/ai-chatbots/": "Answer every lead, 24/7", "services/ai-automation/": "Hours of admin, automated",
             "services/web-app-development/": "React and Next.js apps", "services/laravel-php-development/": "Features, fixes and upgrades",
             "services/custom-website-design/": "New sites built from scratch", "services/website-redesign/": "Modernise without losing rankings",
             "services/local-seo/": "Get found in Google Maps", "services/website-maintenance/": "Updates, backups and edits", "services/conversion-landing-pages/": "Pages built to convert clicks"}

def mq_img(ctx, path, ic):
    slug = path.strip("/").split("/")[-1]
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "assets", "img", "industries", slug + ".webp")):
        return f'<img src="{ctx.a("img/industries/" + slug + ".webp")}" alt="" width="48" height="48" loading="lazy" decoding="async">'
    return icon(ic)

def industry_marquee(ctx):
    half = (len(INDUSTRIES) + 1) // 2
    rows = [INDUSTRIES[:half], INDUSTRIES[half:]]
    out = []
    for ri, row in enumerate(rows):
        chips = "".join(f'<a class="mq-chip" href="{ctx.u(p)}"><span class="mq-ic mq-ph">{mq_img(ctx, p, ic)}</span>{n}</a>' for p, n, ic in row)
        chips += f'<a class="mq-chip mq-all" href="{ctx.u("industries/")}">All industries {icon("arrow")}</a>'
        dup = chips.replace("<a ", '<a tabindex="-1" ')
        out.append(f'<div class="marquee{" rev" if ri else ""}"><div class="mq-track">{chips}</div><div class="mq-track" aria-hidden="true">{dup}</div></div>')
    return "".join(out)

def industry_chips(ctx):
    return "".join(f'<a class="chip" href="{ctx.u(p)}">{n}</a>' for p, n, _ in INDUSTRIES)

def page_hero(ctx, trail, eyebrow, h1, lead, ctas=True, photo=None):
    bc, bc_schema = breadcrumbs(ctx, trail)
    btns = ""
    if ctas:
        btns = f'''<div class="btn-row"><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Get a free Lead Leak Audit {icon('arrow')}</a>
<a class="btn btn-ghost" href="{ctx.u('pricing/')}">See pricing</a></div>'''
    photo = PHOTO_ALIAS.get(photo, photo)
    fig = photo_figure(ctx, photo, "photo hero-photo", eager=True) if photo else ""
    if fig:
        ctx.og = photo
        html = f'''<section class="page-hero has-photo"><div class="container">{bc}<div class="hero-split"><div class="hero-split-copy">
<p class="eyebrow" style="margin-top:1.5rem"><span class="dot"></span>{eyebrow}</p>
<h1>{h1}</h1><p class="lead">{lead}</p>{btns}</div>{fig}</div></div></section>'''
        return html, bc_schema
    html = f'''<section class="page-hero"><div class="container">{bc}
<p class="eyebrow" style="margin-top:1.5rem"><span class="dot"></span>{eyebrow}</p>
<h1>{h1}</h1><p class="lead">{lead}</p>{btns}</div></section>'''
    return html, bc_schema

PHOTO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "assets", "img", "photos")
PHOTO_ALIAS = {}

def has_photo(key):
    key = PHOTO_ALIAS.get(key, key)
    return bool(key) and key in PHOTOS and os.path.exists(os.path.join(PHOTO_DIR, key + ".webp"))

def photo_img(ctx, key, eager=False, sizes="(max-width: 700px) 100vw, 50vw"):
    key = PHOTO_ALIAS.get(key, key)
    if not has_photo(key):
        return ""
    small = os.path.exists(os.path.join(PHOTO_DIR, key + "-800.webp"))
    srcset = f' srcset="{ctx.a("img/photos/" + key + "-800.webp")} 800w, {ctx.a("img/photos/" + key + ".webp")} 1600w" sizes="{sizes}"' if small else ""
    w, h = (1024, 1536) if "2:3" in PHOTOS[key]["ratio"] else (1536, 1024)
    load = ' fetchpriority="high"' if eager else ' loading="lazy"'
    return f'<img src="{ctx.a("img/photos/" + key + ".webp")}"{srcset} alt="{PHOTOS[key]["alt"]}" width="{w}" height="{h}" decoding="async"{load}>'

def photo_figure(ctx, key, cls="photo", eager=False, sizes="(max-width: 700px) 100vw, 50vw"):
    img = photo_img(ctx, key, eager, sizes)
    return f'<figure class="{cls}">{img}</figure>' if img else ""

def hero_bg(ctx):
    """Background for the home hero: a photo if src/assets/img/photos/home-hero-bg.webp exists,
    otherwise a moving collage of real project screenshots (client details blurred)."""
    if has_photo("home-hero-bg"):
        ctx.og = "home-hero-bg"
        return f'<div class="hero-bg hero-bg-photo" aria-hidden="true">{photo_img(ctx, "home-hero-bg", eager=True, sizes="100vw").replace(PHOTOS["home-hero-bg"]["alt"], "")}</div>'
    tiles = [f"img/hero/tile-{i}.webp" for i in range(1, 11)]
    cols = [tiles[0:3], tiles[3:6], tiles[6:9], [tiles[9], tiles[0], tiles[4]]]
    html = []
    for ci, col in enumerate(cols):
        imgs = "".join(f'<img src="{ctx.a(t)}" alt="" width="640" height="400" decoding="async"{" fetchpriority=\"low\"" if ci < 2 else " loading=\"lazy\""}>' for t in col)
        html.append(f'<div class="hero-col"><div class="hero-col-track">{imgs}{imgs}</div></div>')
    return f'<div class="hero-bg" aria-hidden="true"><div class="hero-mosaic">{"".join(html)}</div></div>'

def home_visual(ctx):
    toast = ''
    if has_photo("home-hero"):
        ctx.og = "home-hero"
        return f'<div class="hero-visual hero-photo-wrap">{photo_figure(ctx, "home-hero", "photo", eager=True, sizes="(max-width: 700px) 100vw, 40vw")}{toast}</div>'
    return f'''<div class="hero-visual metal" role="img" aria-label="Example of a modern small business website built by Floruv">
<div class="mock"><div class="mock-top"><span>Bright Smile Dental</span><span class="mock-pill">Book now</span></div>
<div class="mock-hero">Gentle dental care for the whole family.</div>
<div class="mock-row"><span></span><span></span><span></span></div></div>
</div>'''

def related(ctx, links, title="Related services"):
    items = "".join(f'<a class="chip" href="{ctx.u(p)}">{n}</a>' for p, n in links)
    return f'<div style="margin-top:2.5rem"><h2 style="font-size:22px;letter-spacing:-.02em;margin-bottom:1rem">{title}</h2><div style="display:flex;flex-wrap:wrap;gap:.6rem">{items}</div></div>'


LLMS_TXT = """# Floruv

> Floruv is a web design and lead-capture studio for high-ticket local service businesses (HVAC, plumbing, roofing, electrical) in the US, UK and EU. Its main offer is the Booked-Job System: conversion website, Google Business Profile foundation, missed-call text-back, instant lead follow-up and monthly reporting in every plan, with review requests, quote follow-up and an AI assistant from Growth. Floruv also provides white-label Laravel, React and WordPress development for agencies. Core team based in Pakistan (GMT+5), working remotely. Founder: Shoaib Ahmad. Contact: floruvdigital@gmail.com.

## Key facts
- Pricing: Launch $645 setup + $99/month; Growth $1,295 setup + $297/month; Scale $2,995 setup + $497/month. Written quotes, no lock-in contract. AI assistant, review requests, quote follow-up and local SEO are included in Growth and Scale, not Launch. Missed-call text-back and instant lead follow-up are included in every plan.
- Free Lead Leak Audit: https://floruv.com/free-website-audit/
- Proof: 4.9 average client rating; 500+ projects delivered across freelance and direct client work.
- Payment: typically 50% upfront, 50% before launch. Clients own their website, domain and content.

## Main pages
- [Homepage](https://floruv.com/): Booked-Job System overview
- [Pricing](https://floruv.com/pricing/): plans and inclusions
- [About](https://floruv.com/about/): who Floruv is, founder, reviews
- [Work](https://floruv.com/work/): selected projects
- [Services](https://floruv.com/services/): all services
- [Booked-Job System](https://floruv.com/services/booked-job-system/)
- [Missed-Call Text-Back](https://floruv.com/services/missed-call-text-back/)
- [AI Chatbots](https://floruv.com/services/ai-chatbots/)
- [Conversion Landing Pages](https://floruv.com/services/conversion-landing-pages/)
- [White-Label Development](https://floruv.com/services/white-label-development/)
- [Contact](https://floruv.com/contact/)

## Industries
- [HVAC](https://floruv.com/industries/hvac-website-design/)
- [Plumbing](https://floruv.com/industries/plumbing-website-design/)
- [Roofing](https://floruv.com/industries/roofing-website-design/)
- [Electrician](https://floruv.com/industries/electrician-website-design/)

## Guides
- [Blog](https://floruv.com/blog/)
- [HVAC Website Design Guide](https://floruv.com/blog/hvac-website-design-guide/)
- [AI Chatbot vs Live Chat vs Receptionist](https://floruv.com/blog/ai-chatbot-vs-live-chat-vs-receptionist/)
- [AI Chatbot for HVAC Companies](https://floruv.com/blog/ai-chatbot-for-hvac-companies/)
- [Missed-Call Text-Back Cost](https://floruv.com/blog/missed-call-text-back-cost-home-service/)
- [The Missed-Lead Problem](https://floruv.com/blog/missed-lead-problem-home-service-companies/)
- [Speed to Lead for Contractors](https://floruv.com/blog/speed-to-lead-missed-call-text-back-contractors/)
- [Small Business Website Cost](https://floruv.com/blog/small-business-website-cost/)
- [Website vs Google Business Profile](https://floruv.com/blog/website-vs-google-business-profile/)
- [Why Your Website Is Not Getting Leads](https://floruv.com/blog/website-not-getting-leads/)
- [White-Label Web Development for Agencies](https://floruv.com/blog/white-label-web-development-for-agencies/)
- [White-Label Web Development Cost](https://floruv.com/blog/white-label-web-development-cost-agencies/)
"""

# ---------------------------------------------------------------- LAYOUT
def org_schema():
    return {
        "@type": "ProfessionalService",
        "@id": CONFIG["site_url"] + "/#organization",
        "name": CONFIG["name"],
        "url": CONFIG["site_url"] + "/",
        "logo": abs_url("assets/img/floruv-logo-large.png"),
        "image": abs_url("assets/img/og-image.jpg"),
        "email": CONFIG["email"],
        "description": "Floruv builds the Booked-Job System for high-ticket local service businesses: conversion website, Google Business Profile, missed-call text-back and instant lead follow-up in every plan, with review requests, quote follow-up and an AI assistant from Growth. Floruv also provides white-label Laravel, React and WordPress development for agencies.",
        "alternateName": "Floruv Digital",
        "address": {"@type": "PostalAddress", "addressCountry": "PK"},
        "contactPoint": {"@type": "ContactPoint", "email": CONFIG["email"], "contactType": "sales", "areaServed": ["US", "GB", "EU"], "availableLanguage": ["en"]},
        "founder": {"@type": "Person", "name": CONFIG["founder"], "url": abs_url("about/"), "image": abs_url("assets/img/team/shoaib.webp"), "jobTitle": "Founder"},
        "makesOffer": [{"@type": "Offer", "name": "Booked-Job System Launch", "price": "645", "priceCurrency": "USD", "url": abs_url("pricing/")}, {"@type": "Offer", "name": "Booked-Job System Growth", "price": "1295", "priceCurrency": "USD", "url": abs_url("pricing/")}, {"@type": "Offer", "name": "Booked-Job System Scale", "price": "2995", "priceCurrency": "USD", "url": abs_url("pricing/")}, {"@type": "Offer", "name": "Free Lead Leak Audit", "price": "0", "priceCurrency": "USD", "url": abs_url("free-website-audit/")}],
        "areaServed": [{"@type": "Country", "name": "United States"}, {"@type": "Country", "name": "United Kingdom"}, {"@type": "Place", "name": "European Union"}],
        "knowsAbout": ["Missed-call text-back", "Lead follow-up automation", "AI chatbots", "Local SEO", "Web design", "Laravel development", "React development", "White-label development"],
        "priceRange": "$$",
        **({"sameAs": CONFIG["same_as"]} if CONFIG["same_as"] else {}),
    }

def og_tags(ctx):
    if ctx.og and has_photo(ctx.og):
        w, h = (1024, 1536) if "2:3" in PHOTOS[ctx.og]["ratio"] else (1536, 1024)
        return (f'<meta property="og:image" content="{abs_url("assets/img/photos/" + ctx.og + ".webp")}">\n'
                f'<meta property="og:image:width" content="1600">\n<meta property="og:image:height" content="{round(1600 * h / w)}">\n'
                f'<meta property="og:image:alt" content="{PHOTOS[ctx.og]["alt"]}">')
    return (f'<meta property="og:image" content="{abs_url("assets/img/og-image.jpg")}">\n<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="Floruv Booked-Job System: missed calls turned into booked jobs">')

def head(ctx, title, desc, schemas, noindex=False):
    canonical = abs_url(ctx.path if ctx.path != "404.html" else "")
    graph = [org_schema(), {"@type": "WebSite", "@id": CONFIG["site_url"] + "/#website", "url": CONFIG["site_url"] + "/",
             "name": CONFIG["name"], "publisher": {"@id": CONFIG["site_url"] + "/#organization"}, "inLanguage": "en"}] + schemas
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    canon = "" if noindex else f'<link rel="canonical" href="{canonical}">\n'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
{canon}<meta name="theme-color" content="#0A0A0B">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Floruv">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
{og_tags(ctx)}
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{abs_url('assets/img/photos/' + ctx.og + '.webp') if ctx.og and has_photo(ctx.og) else abs_url('assets/img/og-image.jpg')}">
<link rel="icon" href="{ctx.a('img/favicon.ico')}" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{ctx.a('img/favicon-32.png')}">
<link rel="icon" type="image/png" sizes="16x16" href="{ctx.a('img/favicon-16.png')}">
<link rel="apple-touch-icon" href="{ctx.a('img/apple-touch-icon.png')}">
<link rel="manifest" href="{ctx.u('site.webmanifest')}">
<link rel="preload" href="{ctx.a('fonts/plus-jakarta-sans-var.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ctx.a('css/styles.css')}?v={CSS_VER}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(ctx):
    links = []
    for p, n in NAV:
        cur = ' aria-current="page"' if ctx.path.startswith(p) else ""
        links.append(f'<li><a href="{ctx.u(p)}"{cur}>{n}</a></li>')
    links.append(f'<li class="mobile-cta"><a class="btn btn-primary" href="{ctx.u("free-website-audit/")}">Free Lead Leak Audit</a></li>')
    return f'''<header class="site-header" id="top"><div class="container nav">
<a class="brand" href="{ctx.u('')}" aria-label="Floruv home"><img src="{ctx.a('img/floruv-logo.png')}" alt="Floruv" width="600" height="129"></a>
<nav aria-label="Main"><ul class="nav-links" id="nav-links">{"".join(links)}</ul></nav>
<div class="nav-cta"><a class="btn btn-dark btn-sm" href="{ctx.u('free-website-audit/')}">Free Lead Leak Audit</a>
<button class="menu-btn" type="button" aria-controls="nav-links" aria-expanded="false" aria-label="Open menu">{icon('menu')}</button></div>
</div></header>
<main id="main">
'''

def footer(ctx):
    svc = "".join(f'<li><a href="{ctx.u(p)}">{n}</a></li>' for p, n, _, _ in SERVICES)
    ind = "".join(f'<li><a href="{ctx.u(p)}">{n}</a></li>' for p, n, _ in INDUSTRIES[:6]) + f'<li><a href="{ctx.u("industries/")}">All industries →</a></li>'
    return f'''</main>
<footer class="site-footer"><div class="container"><div class="footer-box metal">
<div class="footer-grid">
<div class="footer-brand"><a href="{ctx.u('')}" aria-label="Floruv home"><img src="{ctx.a('img/floruv-logo-white.png')}" alt="Floruv" width="600" height="129"></a>
<p>The Booked-Job System for home service businesses, plus white-label development for agencies in the US, UK and EU.</p>
<p style="margin-top:1rem"><a href="mailto:{CONFIG['email']}" style="color:#fff">{CONFIG['email']}</a><br><a href="https://www.instagram.com/floruvdigital/" style="color:#fff">Instagram @floruvdigital</a></p><p style="margin-top:.75rem">Founder-led studio based in Pakistan (GMT+5), serving the US, UK and EU.</p></div>
<div class="footer-col"><h2>Services</h2><ul>{svc}</ul></div>
<div class="footer-col"><h2>Industries</h2><ul>{ind}</ul></div>
<div class="footer-col"><h2>Company</h2><ul>
<li><a href="{ctx.u('work/')}">Our work</a></li><li><a href="{ctx.u('pricing/')}">Pricing</a></li>
<li><a href="{ctx.u('website-cost-calculator/')}">Website cost calculator</a></li><li><a href="{ctx.u('blog/')}">Guides</a></li>
<li><a href="{ctx.u('about/')}">About Floruv</a></li><li><a href="{ctx.u('free-website-audit/')}">Free Lead Leak Audit</a></li>
<li><a href="{ctx.u('contact/')}">Contact</a></li></ul></div>
</div>
<div class="footer-bottom"><span>© 2027 Floruv. All rights reserved.</span>
<span><a href="{ctx.u('privacy-policy/')}">Privacy policy</a> · <a href="{ctx.u('terms/')}">Terms</a></span></div>
</div></div></footer>
<div class="m-cta" aria-label="Quick actions"><a class="btn btn-dark" href="{ctx.u('contact/')}">Get a quote</a><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Free Lead Leak Audit {icon('arrow')}</a></div>
<script>
(function(){{var h=document.querySelector('.site-header'),b=document.querySelector('.menu-btn');
if(b){{b.addEventListener('click',function(){{var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');b.setAttribute('aria-label',o?'Close menu':'Open menu');}});}}
var mc=document.querySelector('.m-cta');var f=function(){{h.classList.toggle('scrolled',window.scrollY>8);if(mc)mc.classList.toggle('show',window.scrollY>520);}};
document.querySelectorAll('.m-scroll').forEach(function(el){{var n=el.children.length;if(n<2)return;var d=document.createElement('div');d.className='m-dots';d.setAttribute('aria-hidden','true');
for(var i=0;i<n;i++){{d.appendChild(document.createElement('span'));}}el.parentNode.insertBefore(d,el.nextSibling);
var u=function(){{var w=el.children[0].getBoundingClientRect().width+14;var k=Math.min(n-1,Math.round(el.scrollLeft/w));if(el.scrollLeft+el.clientWidth>=el.scrollWidth-4)k=n-1;
for(var j=0;j<n;j++)d.children[j].classList.toggle('on',j===k);}};el.addEventListener('scroll',u,{{passive:true}});u();}});window.addEventListener('scroll',f,{{passive:true}});f();
document.querySelectorAll('form[data-next]').forEach(function(fm){{var n=fm.querySelector('input[name="_next"]');if(n){{n.value=new URL(fm.getAttribute('data-next'),location.href).href;}}}});
try{{var est=new URLSearchParams(location.search).get('estimate');if(est){{var ei=document.querySelector('input[name="estimate"]');if(ei)ei.value=est;var ta=document.querySelector('textarea[name="message"]');if(ta&&!ta.value)ta.value='My website cost calculator estimate: '+est+'\\n\\n';}}}}catch(e){{}}
}})();
</script>
<script>{ANIM_JS}</script>
<div id="floruv-chat" data-audit="{ctx.u('free-website-audit/')}" data-pricing="{ctx.u('pricing/')}" data-contact="{ctx.u('contact/')}" data-booked="{ctx.u('services/booked-job-system/')}" data-services="{ctx.u('services/')}" data-white="{ctx.u('services/white-label-development/')}" data-email="{CONFIG['email']}" data-key="{WEB3FORMS_ACCESS_KEY}" data-endpoint="{FORM_ACTION}"></div>
<script src="{ctx.a('js/chatbot.js')}?v={CHAT_VER}" defer></script>
</body>
</html>
'''

def form_html(ctx, kind):
    subject = "New free Lead Leak Audit request | Floruv" if kind == "audit" else "New enquiry | Floruv website"
    url_req = ""
    msg_label = "Anything we should know? (optional)" if kind == "audit" else "How can we help?"
    msg_req = "" if kind == "audit" else " required"
    btn = "Get my free Lead Leak Audit" if kind == "audit" else "Send message"
    return f'''<form class="form" action="{FORM_ACTION}" method="POST" data-next="{ctx.u('thank-you/')}">
<input type="hidden" name="access_key" value="{WEB3FORMS_ACCESS_KEY}">
<input type="hidden" name="subject" value="{subject}">
<input type="hidden" name="from_name" value="Floruv website">
<input type="hidden" name="redirect" value="{CONFIG['site_url']}/thank-you/">
<input type="hidden" name="form_type" value="{kind}">
<input type="hidden" name="estimate" value="">
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">
<div class="row"><label>Your name<input type="text" name="name" autocomplete="name" required></label>
<label>Email address<input type="email" name="email" autocomplete="email" required></label></div>
<div class="row"><label>Website URL{"" if url_req else " (if you have one)"}<input type="url" name="website" placeholder="https://yourbusiness.com" inputmode="url"{url_req}></label>
<label>Type of business<select name="business_type">
<option value="">Select one</option><option>HVAC</option><option>Plumbing</option><option>Roofing</option><option>Electrical</option><option>Contractor / remodeler</option><option>Agency (white-label partner)</option>
<option>Cleaning services</option><option>Landscaping / lawn care</option><option>Auto repair</option><option>Dentist</option>
<option>Clinic / chiropractor</option><option>Salon / barber / spa</option><option>Restaurant / café</option>
<option>Real estate</option><option>Law firm</option><option>Other</option></select></label></div>
<div class="row"><label>I am interested in<select name="interest"><option value="">Select one</option><option>Free Lead Leak Audit</option><option>Booked-Job System</option><option>White-label paid pilot (agency)</option><option>Website / redesign</option><option>Something else</option></select></label>
<label>Country / service area<input type="text" name="country" autocomplete="country-name" placeholder="e.g. Texas, US"></label></div>
<label>{msg_label}<textarea name="message"{msg_req}></textarea></label>
<button class="btn btn-primary" type="submit">{btn} {icon('arrow')}</button>
<p class="form-note">We reply by email, usually within one business day. No spam, ever. See our <a href="{ctx.u('privacy-policy/')}">privacy policy</a>.</p>
</form>'''

# ---------------------------------------------------------------- PAGES
PAGES = []
def page(path, title, desc, priority="0.7", noindex=False):
    def deco(fn):
        PAGES.append(dict(path=path, title=title, desc=desc, fn=fn, priority=priority, noindex=noindex))
        return fn
    return deco

# ---------- HOME
HOME_FAQ = [
    ("How much does the Booked-Job System cost?",
     f"Launch is ${P('starter')} setup plus ${P('care')} a month. Growth is ${P('growth')} setup plus ${P('seo')} a month. Scale is ${P('scale')} setup plus ${P('scale_monthly')} a month for larger or multi-location firms."),
    ("What exactly is the Booked-Job System?",
     f"One system instead of separate services, in three tiers. Launch (${P('starter')} setup + ${P('care')}/mo) covers the basics: a conversion website or landing page, Google Business Profile foundation, missed-call text-back, instant lead follow-up, and monthly care with plain-English reporting. Growth (${P('growth')} setup + ${P('seo')}/mo) adds full website service and area pages, the review request system, quote follow-up, an AI assistant trained on your services, and local SEO. Scale (${P('scale')} setup + ${P('scale_monthly')}/mo) extends the same system for larger or multi-location firms. Missed-call text-back is in every plan; review requests and the AI assistant start in Growth."),
    ("How long does it take to build a website?",
     "Most small business websites go live in 2 to 4 weeks, depending on the number of pages and how quickly content and approvals come in."),
    ("Do you work with businesses outside the US and UK?",
     "Yes. Most of our clients are local businesses in the US and UK, but we work with businesses anywhere that serve customers online."),
    ("Will my website show up on Google?",
     "Every site we build is technically SEO-ready: fast loading, mobile-first, clean structure, page titles, schema markup and a sitemap. For stronger local rankings we also offer a dedicated Local SEO service."),
    ("Do I need to write the content myself?",
     f"No. You can send us your own text and photos, or we can write clear, search-friendly copy for you for ${CONFIG['addons']['copy_page']} per page. We also help you pick good photos."),
    ("Can you redesign my current website?",
     "Yes. We rebuild slow or outdated websites on any platform (WordPress, Wix, Squarespace or custom code) and set up redirects so you keep the Google rankings you already have."),
    ("What happens after my website launches?",
     f"You own your website, domain, content and accounts. Monthly plans start at ${P('care')} and cover care, monitoring and reporting, so the system keeps working without you chasing it."),
]

@page("", "Booked-Job System for Home Service Businesses | Floruv",
      "Floruv helps HVAC, plumbing, roofing and electrical firms stop losing jobs to missed calls: website, Google profile, text-back and AI follow-up in one system.",
      priority="1.0")
def home(ctx):
    svc_links = "".join(f'<a class="explore-card" href="{ctx.u(p)}"><span class="icon-tile">{icon(ic)}</span><span><strong>{n}</strong><small>{SVC_SHORT[p]}</small></span>{icon("arrow")}</a>' for p, n, ic, d in SERVICES)
    body = f'''
<section class="hero hero-xl" aria-labelledby="hero-h">
{hero_bg(ctx)}
<div class="container hero-center"><div class="hero-copy">
<p class="eyebrow eyebrow-glass"><span class="dot"></span>Booked-Job System<span class="eb-x">· for home service businesses</span></p>
<h1 id="hero-h">Stop losing jobs to <span class="hl">missed calls.</span></h1>
<p class="lead">The Booked-Job System for HVAC, plumbing, roofing and electrical firms: a website that converts, a Google profile that gets found, reviews that build trust, and missed-call text-back with instant follow-up, so every lead gets an answer in seconds, day or night.</p>
<div class="btn-row"><a class="btn btn-primary btn-lg" href="{ctx.u('free-website-audit/')}">Get my free Lead Leak Audit {icon('arrow')}</a>
<a class="btn btn-glass btn-lg" href="{ctx.u('services/booked-job-system/')}">See how it works</a></div>
<ul class="trust"><li>{icon('check')}4.9★ average client rating</li><li>{icon('check')}500+ projects delivered</li><li>{icon('check')}Free audit within two business days</li><li>{icon('check')}Fixed-price setup, no hourly billing</li></ul>
</div></div>
</section>

<section class="marquee-sec" aria-label="Industries we build websites for"><p class="marquee-label">Built first for home services, designed for local trades</p>
{industry_marquee(ctx)}</section>
{stats_band(ctx)}

<section class="section" id="services"><div class="container">
<div class="section-head"><h2>One system to book more jobs</h2>
<p>Start with the Booked-Job System. The services below are its components, plus a white-label development lane for agencies that need fulfilment under their own brand.</p></div>
{service_cards(ctx, only=["services/booked-job-system/","services/missed-call-text-back/","services/custom-website-design/","services/local-seo/","services/ai-chatbots/","services/website-maintenance/"])}
</div></section>

{ai_section(ctx)}
<section class="section section-soft lose"><div class="container lose-grid">
<div class="lose-panel metal"><p class="eyebrow eyebrow-dark"><span class="dot"></span>Free Lead Leak Audit</p>
<h2>Where are your leads leaking?</h2>
<p>Missed calls, slow replies, a weak Google profile and no review system quietly cost home service firms booked jobs every week. A free Lead Leak Audit shows which leaks apply to you — delivered by email within two business days.</p>
<div class="score" aria-hidden="true"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="52" class="score-bg"/><circle cx="60" cy="60" r="52" class="score-fg" pathLength="100"/></svg><div><strong>46</strong><span>/100</span></div></div>
<p class="score-note">Your audit scores calls, reviews, follow-up and your Google profile</p>
<a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Check my website free {icon('arrow')}</a></div>
<ol class="lose-list"><li class="lose-item"><span class="lose-ic">{icon("bolt")}</span><div><h3>It’s slow on phones</h3><p>Most local searches happen on a phone. When a page takes too long, people go back and call a competitor.</p><p class="lose-fix">{icon("check")}<span><strong>Our fix:</strong> Lightweight, hand-coded pages that load fast on any connection.</span></p></div></li><li class="lose-item"><span class="lose-ic">{icon("search")}</span><div><h3>Nobody finds it on Google</h3><p>Without proper titles, service pages, schema and a Google Business Profile, you miss the “near me” searches.</p><p class="lose-fix">{icon("check")}<span><strong>Our fix:</strong> SEO-ready structure from day one, with a page for every service.</span></p></div></li><li class="lose-item"><span class="lose-ic">{icon("phone")}</span><div><h3>Visitors don’t know what to do</h3><p>No clear phone button, no quote form, no booking link, so interested visitors leave.</p><p class="lose-fix">{icon("check")}<span><strong>Our fix:</strong> Every page is designed around one action: call, book or request a quote.</span></p></div></li><li class="lose-item"><span class="lose-ic">{icon("sparkle")}</span><div><h3>It looks outdated</h3><p>An old design makes a great business look small and makes people doubt your prices.</p><p class="lose-fix">{icon("check")}<span><strong>Our fix:</strong> A modern, trustworthy design that helps you win better jobs.</span></p></div></li></ol>
</div></section>

<section class="section"><div class="container">
<div class="section-head"><h2>From free audit to launch in four steps</h2><p>A simple, transparent process with weekly updates, so you always know where your project stands.</p></div>
<ol class="steps steps-v2 m-scroll"><li><div class="step-top"><span class="n">01</span><span class="step-ic">{icon("search")}</span></div><h3>Free Lead Leak Audit</h3><p>We check your website, Google profile, reviews and lead follow-up, and show you exactly where jobs are leaking, within two business days.</p></li><li><div class="step-top"><span class="n">02</span><span class="step-ic">{icon("check")}</span></div><h3>Plan &amp; quote</h3><p>You get a clear scope, timeline and a written quote that fits your budget. No hourly billing, no surprise invoices.</p></li><li><div class="step-top"><span class="n">03</span><span class="step-ic">{icon("monitor")}</span></div><h3>Design &amp; build</h3><p>We design, write and build your site, sharing progress every week. You approve each stage.</p></li><li><div class="step-top"><span class="n">04</span><span class="step-ic">{icon("bolt")}</span></div><h3>Launch &amp; grow</h3><p>We launch, connect Google tools, and keep improving your site with an monthly care and reporting.</p></li></ol></div></section>

<section class="section section-soft"><div class="container">
<div class="section-head"><h2>Recent work</h2><p>Real websites we’ve built for local businesses and companies around the world.</p></div>
<div class="grid g-3 m-scroll">
{work_cards(ctx, keys=["roofing", "cleaning", "travel"])}
</div>
<p style="margin-top:2rem"><a class="btn btn-ghost" href="{ctx.u('work/')}">View all work {icon('arrow')}</a></p>
</div></section>

{reviews_html(ctx)}
{team_html(ctx)}
<section class="section"><div class="container">
<div class="section-head"><h2>Booked-Job System pricing</h2><p>One setup, one monthly plan, everything included.</p></div>
{pricing_cards(ctx, compact=True)}
<p style="margin-top:1.5rem"><a class="btn btn-ghost" href="{ctx.u('pricing/')}">See full pricing {icon('arrow')}</a></p>
</div></section>

{promises_html(ctx)}
<section class="section"><div class="container"><div class="calc-teaser metal">
<div><p class="eyebrow eyebrow-dark"><span class="dot"></span>Free tool</p><h2>What will your website cost?</h2>
<p>Answer a few quick questions and get an instant price estimate. No email required.</p></div>
<a class="btn btn-primary" href="{ctx.u('website-cost-calculator/')}">Open the cost calculator {icon('arrow')}</a></div></div></section>
<section class="section"><div class="container"><div class="section-head"><h2>Guides for local business owners</h2>
<p>Straight answers to the questions we hear most, written for owners, not marketers.</p></div>{blog_cards(ctx)}</div></section>
<section class="section section-soft"><div class="container">
<div class="section-head center"><h2>Frequently asked questions</h2><p class="faq-intro">Quick answers about cost, timelines and how we work. Still curious? <a class="nowrap" href="{ctx.u('contact/')}">Send us a message.</a></p></div>
{faq_html(HOME_FAQ)}
<div class="explore"><p class="explore-label">Explore our services</p><div class="explore-grid">{svc_links}</div></div>
</div></section>
{cta_band(ctx)}
'''
    return body, [faq_schema(HOME_FAQ)]

# ---------- shared cards
WORK = [
    dict(key="tutoring", cat="local", title="Tutoring business website", where="Melbourne, Australia", icon="layers",
         desc="A focused website for a specialist VCE Biology tutor, built to turn parents' and students' visits into enquiries.",
         built=["Program, results and reviews sections", "Enquiry buttons on every section", "FAQ for parents and students", "Fast, mobile-first layout"],
         tech=["HTML", "CSS", "JavaScript"]),
    dict(key="roofing", cat="local", title="Roofing contractor website", where="Roofing company", icon="roof",
         desc="A multi-page website for a roofing company, with strong calls to action and a project gallery that builds trust before the first call.",
         built=["Home, about, services and contact pages", "Project gallery", "Call Now and Get a Quote buttons", "Mobile-friendly navigation"],
         tech=["HTML", "CSS", "JavaScript"]),
    dict(key="cleaning", cat="local", title="Cleaning company website", where="Netherlands", icon="sparkle",
         desc="A Dutch-language website for a professional cleaning company, organised by sector and service with a quote request on every page.",
         built=["Sector and service pages", "Clear step-by-step process section", "Quote request flow", "Built as a fast single-page app"],
         tech=["React", "React Router"]),
    dict(key="pizzeria", cat="local", title="Pizzeria website", where="Spain", icon="utensils",
         desc="A playful, fully custom website for a pizzeria, with an illustrated brand style that matches the restaurant itself.",
         built=["Full menu with prices by category", "Events, about and contact pages", "Online ordering links", "Custom illustrated design"],
         tech=["HTML", "CSS", "JavaScript"]),
    dict(key="tech-company", cat="business", title="Software company website", where="Technology company", icon="layers",
         desc="A multi-page company website presenting a group of digital platforms for careers, skills and financial growth.",
         built=["Platform overview and detail sections", "About, why us and partners pages", "Contact page", "Responsive, animated layout"],
         tech=["HTML", "CSS", "JavaScript"]),
    dict(key="it-services", cat="business", title="IT services company website", where="IT agency", icon="monitor",
         desc="A complete website for an IT services company, with a page for each service and a blog to support search visibility.",
         built=["Separate service pages (web, ecommerce, marketing)", "Blog", "Free quote call to action", "About and contact pages"],
         tech=["HTML", "CSS", "JavaScript"]),
    dict(key="finance-jp", cat="business", title="Business finance landing page", where="Japan", icon="chart",
         desc="A Japanese-language lead generation page for an invoice finance company, designed around a short consultation form.",
         built=["Consultation request form above the fold", "Trust badges and review score", "Benefit and comparison sections", "Mobile-first layout"],
         tech=["HTML", "CSS", "JavaScript"]),
    dict(key="travel", cat="platform", title="Travel agency and hotel websites", where="Uruguay and Brazil", icon="globe",
         desc="A slow WordPress site rebuilt as a fast Laravel platform for a travel agency, followed by a second site for a hotel and thermal resort.",
         built=["Trip search, packages and promotions", "Easy admin for pages, offers and enquiries", "Reservation request system with email alerts", "WordPress importer and 301 redirects to keep rankings"],
         tech=["Laravel", "Livewire", "Filament", "Tailwind"]),
    dict(key="legal", cat="platform", title="Legal careers platform", where="Morocco", icon="scale",
         desc="A job and recruitment platform for the legal sector, built and extended over several phases with the same client.",
         built=["Recruiter space for posting jobs", "Candidate profiles and applications", "Articles and news section", "Admin panel"],
         tech=["PHP", "MySQL"], bg="linear-gradient(135deg,#2B1066 0%,#0A0A0B 70%)"),
    dict(key="parts", cat="platform", title="Vehicle parts marketplace features", where="UK and Europe", icon="search",
         desc="Custom features for an online auction marketplace for vehicle parts, so buyers only see parts that fit their vehicle.",
         built=["Vehicle fitment search with “Fits your vehicle” labels", "My Garage with saved vehicles", "Seller tools to add fitment data and import CSV files", "Mobile-friendly fitment pages"],
         tech=["PHP", "MySQL", "PHP Pro Bid"], bg="linear-gradient(135deg,#1F1F23 0%,#3A1B8C 100%)"),
    dict(key="store", cat="platform", title="Multi-vendor online store support", where="Ecommerce marketplace", icon="shield",
         desc="Ongoing technical care for a Magento marketplace: security, speed, vendor tools and product feeds.",
         built=["Security clean-up and hardening", "Speed fixes and stuck indexers cleared", "Vendor, membership and commission fixes", "Product feeds for shopping ads"],
         tech=["Magento 2", "Linux server"], bg="linear-gradient(135deg,#0A0A0B 0%,#5B1BD0 140%)"),
    dict(key="pagepulsar", cat="product", title="PagePulsar", where="Live tool", icon="pulse", link="https://pagepulsar.online",
         desc="A free website checkup tool for local businesses that scores a site and explains, in plain English, what to fix.",
         built=["Instant website health score", "Plain-English fix list", "Guides for local businesses"], tech=["JavaScript", "Cloudflare Workers"]),
    dict(key="projectcostkit", cat="product", title="ProjectCostKit", where="Live tool", icon="chart", link="https://projectcostkit.com",
         desc="Home improvement cost calculators and guides for homeowners and home service businesses in the US and UK.",
         built=["Project cost calculators", "Buying and cost guides"], tech=["HTML", "CSS", "JavaScript"]),
]
WORK_CATS = [("local", "Local businesses"), ("business", "Business websites"), ("platform", "Platforms & web apps"), ("product", "Our products")]
WORK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "assets", "img", "work")

def work_img(ctx, key, alt, eager=False):
    if not os.path.exists(os.path.join(WORK_DIR, key + ".webp")):
        return ""
    small = f'{ctx.a("img/work/" + key + "-800.webp")} 800w, ' if os.path.exists(os.path.join(WORK_DIR, key + "-800.webp")) else ""
    load = ' fetchpriority="high"' if eager else ' loading="lazy"'
    return (f'<img src="{ctx.a("img/work/" + key + ".webp")}" srcset="{small}{ctx.a("img/work/" + key + ".webp")} 1600w" '
            f'sizes="(max-width: 700px) 92vw, 50vw" width="1600" height="1000" alt="{alt}" decoding="async"{load}>')

def work_cards(ctx, limit=None, keys=None, detailed=False):
    items = [w for w in WORK if w["key"] in keys] if keys else WORK
    if keys:
        items = sorted(items, key=lambda w: keys.index(w["key"]))
    out = []
    for i, w in enumerate(items[:limit] if limit else items):
        alt = f"Desktop and mobile screenshots of the {w['title']}" + ("" if w["cat"] == "product" else f" ({w['where']})")
        img = work_img(ctx, w["key"], alt, eager=detailed and i < 2)
        cat = dict(WORK_CATS)[w["cat"]]
        visual = (f'<div class="work-shot">{img}</div>' if img else
                  f'<div class="work-visual" style="background:{w.get("bg", "var(--metal)")}"><span class="work-glyph">{icon(w["icon"])}</span>'
                  f'<p class="label">{w["title"]}<small>{w["where"]}</small></p><span class="work-note">Private platform: screenshots on request</span></div>')
        link = f'<p class="work-link"><a href="{w["link"]}" rel="noopener" target="_blank">Visit {w["title"]} {icon("arrow")}</a></p>' if w.get("link") else ""
        extra = ""
        if detailed:
            extra = ('<ul class="work-built">' + "".join(f"<li>{icon('check')}{b}</li>" for b in w["built"]) + "</ul>"
                     + '<p class="work-tech">' + "".join(f"<span>{t}</span>" for t in w["tech"]) + "</p>")
        out.append(f'''<article class="work-card" data-cat="{w["cat"]}">{visual}
<div class="work-body"><span class="tag">{cat} · {w["where"]}</span><h3>{w["title"]}</h3><p>{w["desc"]}</p>{extra}{link}</div></article>''')
    return "".join(out)

def pricing_cards(ctx, compact=False):
    def li(items):
        return "<ul>" + "".join(f"<li>{icon('check')}{t}</li>" for t in items) + "</ul>"
    launch = ["Conversion website or landing page", "Google Business Profile foundation", "Missed-call text-back", "Instant lead follow-up", "Monthly care & reporting"]
    growth = ["Everything in Launch", "Full website with service & area pages", "Review request system", "Quote follow-up sequence", "AI assistant trained on your services", "Local SEO & monthly lead report"]
    scale = ["Everything in Growth", "Multi-location or larger service area", "Advanced follow-up & pipeline", "Priority support", "Monthly strategy review"]
    cards = f'''<article class="card price-card"><p class="plan">Launch</p><p class="price">${P('starter')}<small> setup</small></p>
<p class="price-sub">+ ${P('care')}/month</p>
<p>For firms that need the essentials working fast: found, trusted and answering every lead.</p>{li(launch)}
<a class="btn btn-ghost" href="{ctx.u('free-website-audit/')}">Start with a free audit</a></article>
<article class="card price-card metal"><span class="badge">Complete system</span><p class="plan">Growth</p><p class="price">${P('growth')}<small> setup</small></p>
<p class="price-sub">+ ${P('seo')}/month</p>
<p>The full Booked-Job System for home service firms that want more booked jobs every month.</p>{li(growth)}
<a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Start with a free audit</a></article>
<article class="card price-card"><p class="plan">Scale</p><p class="price">${P('scale')}<small> setup</small></p>
<p class="price-sub">+ ${P('scale_monthly')}/month</p>
<p>For larger teams and multi-location firms that need the system across every branch.</p>{li(scale)}
<a class="btn btn-ghost" href="{ctx.u('contact/')}">Talk to us</a></article>'''
    return f'<div class="grid g-3">{cards}</div><p class="form-note" style="margin-top:1.25rem">Prices in USD. Tool or usage fees (for example SMS or AI platform fees) are billed to you directly at cost and agreed before launch. No ranking or lead guarantees: we report calls, leads and bookings every month so you can judge the results yourself.</p>'

# ---------- SERVICES HUB
@page("services/", "Booked-Job System & White-Label Development | Floruv",
      "The Booked-Job System for home service businesses, plus white-label Laravel, React and WordPress development for agencies.", priority="0.9")
def services_hub(ctx):
    hero, bc = page_hero(ctx, [("services/", "Services")], "Services",
        "One system to book more jobs",
        "Start with the Booked-Job System: website, Google profile, missed-call text-back and instant follow-up in one plan, with review requests, quote follow-up and an AI assistant from Growth. Agencies can use our white-label development lane under their own brand.", photo="services-hub")
    body = hero + f'''<section class="section" style="padding-top:1rem"><div class="container">{service_cards(ctx)}</div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>Built first for home services</h2>
<p>HVAC, plumbing, roofing and electrical firms win or lose on speed of answer. The same system adapts to other high-ticket local services.</p></div>
<div style="display:flex;flex-wrap:wrap;gap:.6rem">{industry_chips(ctx)}</div></div></section>
{cta_band(ctx)}'''
    return body, [bc]

# ---------- SERVICE PAGES
def service_page(ctx, path, name, eyebrow, h1, lead, intro_html, included, who, faqs, price_line, related_links, service_type):
    ex = SERVICE_EXTRA.get(path, {})
    faqs = faqs + ex.get("faqs", [])
    extra_html = ex["html"](ctx) if "html" in ex else ""
    hero, bc = page_hero(ctx, [("services/", "Services"), (path, name)], eyebrow, h1, lead, photo=path.split("/")[1])
    agency = path in ("services/white-label-development/", "services/laravel-php-development/", "services/web-app-development/")
    side_btn = ('<a class="btn btn-primary" href="' + ctx.u('contact/') + '">Start with a paid pilot</a>') if agency else ('<a class="btn btn-primary" href="' + ctx.u('free-website-audit/') + '">Get a free Lead Leak Audit</a>')
    band = cta_band(ctx, title="Start with a fixed-price paid pilot.", text="Send us one real project brief. You get a fixed scope, a fixed price and delivery under your brand — NDA-friendly, with no contact with your end client.", btn="Discuss a paid pilot", href="contact/") if agency else cta_band(ctx)
    body = hero + f'''
<section class="section" style="padding-top:1rem"><div class="container two-col">
<div class="main prose">{intro_html}</div>
<aside class="side"><div class="card metal"><span class="icon-tile">{icon('bolt')}</span><h3>{price_line[0]}</h3><p>{price_line[1]}</p>
<p style="margin-top:1.25rem">{side_btn}</p></div></aside>
</div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>What’s included</h2><p>Everything you need, nothing you don’t. Each item is included in your quoted price.</p></div>
{checklist(included)}</div></section>
<section class="section"><div class="container"><div class="section-head"><h2>Who it’s for</h2></div>
<div class="grid g-3">{"".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in who)}</div>
{related(ctx, related_links)}
{guide_links(ctx, ex.get("guides", ["missed-lead-problem-home-service-companies", "speed-to-lead-missed-call-text-back-contractors"]))}</div></section>
{extra_html}
<section class="section section-soft"><div class="container"><div class="section-head center"><h2>{name}: frequently asked questions</h2></div>{faq_html(faqs)}</div></section>
{band}'''
    svc = {"@type": "Service", "name": name, "serviceType": service_type, "provider": {"@id": CONFIG["site_url"] + "/#organization"},
           "areaServed": [{"@type": "Country", "name": "United States"}, {"@type": "Country", "name": "United Kingdom"}],
           "url": abs_url(path)}
    return body, [bc, svc, faq_schema(faqs)]

@page("services/custom-website-design/", "Custom Website Design for Small Businesses | Floruv",
      f"Custom, mobile-first website design for home service and local businesses, built to bring in calls and bookings. Part of the Booked-Job System from ${CONFIG['prices']['starter']} setup.", priority="0.9")
def svc_custom(ctx):
    p = "services/custom-website-design/"
    intro = f'''<h2>A website built around getting you customers</h2>
<p>Templates make every business look the same. A <strong>custom website design</strong> is planned around your services, your area and the way your customers decide, so the right visitor finds the right page and takes action.</p>
<p>We design and build every site from scratch with clean, lightweight code. No bloated page builders, no stack of plugins slowing you down. The result is a website that loads fast on phones, looks established, and is easy for Google to understand.</p>
<h2>How we design small business websites</h2>
<ul><li><strong>Conversion first.</strong> Click-to-call buttons, quote and booking forms, and clear next steps on every page.</li>
<li><strong>Mobile first.</strong> Designed for the phone screen first, then scaled up for desktop.</li>
<li><strong>SEO-ready structure.</strong> One page per service, proper headings, titles, meta descriptions, schema markup and an XML sitemap.</li>
<li><strong>Trust built in.</strong> Reviews, credentials, guarantees and real photos placed where they help people decide.</li></ul>
<p>Running ads or launching one offer? A <a href="{ctx.u('services/conversion-landing-pages/')}">conversion landing page</a> gives that campaign one focused page instead of sending clicks to your homepage.</p>
<p>Already have a website that isn’t working? See our <a href="{ctx.u('services/website-redesign/')}">website redesign service</a>. Want to rank higher in your area after launch? Pair your new site with <a href="{ctx.u('services/local-seo/')}">local SEO</a>.</p>'''
    included = [("Custom design", "Unique layout and visuals that match your brand."),
                ("Mobile-first build", "Fast, responsive pages that work on every device."),
                ("Copywriting help", "Clear service copy written to convert and rank."),
                ("Contact & quote forms", "Leads delivered straight to your inbox."),
                ("On-page SEO", "Titles, descriptions, headings, schema and sitemap."),
                ("Speed optimisation", "Compressed images, clean code, quick load times."),
                ("Google tools", "Analytics and Search Console connected at launch."),
                ("Training & handover", "You own the site, the domain and the content.")]
    who = [("New businesses", "Launch with a website that looks established from day one."),
           ("Local service pros", "Contractors, clinics and salons who need calls and bookings."),
           ("Growing companies", "Businesses ready to replace a DIY site with something professional.")]
    faqs = [("How much does a custom website cost?", f"A conversion website is included in the Booked-Job System: Launch from ${P('starter')} setup plus ${P('care')}/month, Growth from ${P('growth')} setup plus ${P('seo')}/month. Standalone website projects are quoted in writing after a free Lead Leak Audit."),
            ("How long does a custom website take?", "Most small business websites launch in 2 to 4 weeks. Larger sites with more pages or features can take longer."),
            ("Do I own my website?", "Yes. Once the project is paid, the website, design and content are yours. We never lock you into a contract."),
            ("Can you write the content for my website?", "Yes. We help write clear, search-friendly copy for your services. You review and approve everything before launch."),
            ("Will I be able to update the website myself?", "Yes. We can set up simple editing for text and images, or you can send changes to us through a care plan.")]
    return service_page(ctx, p, "Custom Website Design", "Custom website design",
        "Custom website design for small businesses",
        "Fast, mobile-first websites designed from scratch to turn local searches into calls, bookings and quote requests.",
        intro, included, who, faqs,
        (f"From ${P('starter')} setup", "As part of the Booked-Job System. Price agreed in writing before we start."),
        [("services/conversion-landing-pages/", "Conversion Landing Pages"), ("services/website-redesign/", "Website Redesign"), ("services/local-seo/", "Local SEO"), ("pricing/", "Pricing")],
        "Web design")


@page("services/conversion-landing-pages/", "Conversion Landing Page Design for Ads & Products | Floruv",
      f"Conversion landing pages for ads and launches: one focused page with lead form or booking, fast load times and A/B-ready sections, from ${CONFIG['prices']['starter']} setup.", priority="0.9")
def svc_landing(ctx):
    p = "services/conversion-landing-pages/"
    intro = f'''<h2>One page, one job: turn the click into a lead or a sale</h2>
<p>Ads and product launches fail quietly when expensive clicks land on a homepage that tries to say everything. A <strong>conversion landing page</strong> is built around a single offer and a single next step, so the visitor who clicked your ad sees exactly what was promised and knows what to do next.</p>
<h2>How we build landing pages that convert</h2>
<ul><li><strong>Message match.</strong> The headline, offer and call to action continue the ad or campaign the visitor came from, with no detours.</li>
<li><strong>Copy structure.</strong> Problem, offer, proof, how it works, price clarity, objections and FAQs, in the order a buyer actually decides.</li>
<li><strong>Lead capture built in.</strong> Short forms, click-to-call, booking or checkout links, connected to your inbox or CRM so no enquiry sits unseen.</li>
<li><strong>Fast on phones.</strong> Lightweight hand-built pages with compressed images, because slow pages waste ad spend.</li>
<li><strong>A/B-ready.</strong> Headlines, hero sections and calls to action structured so variants can be tested without rebuilding the page.</li></ul>
<p>Need the follow-up behind the form as well? Our <a href="{ctx.u('services/ai-chatbots/')}">AI chatbots</a> and <a href="{ctx.u('services/ai-automation/')}">AI automation</a> answer and chase every lead automatically, and a landing page is included in the <a href="{ctx.u('services/booked-job-system/')}">Booked-Job System</a> for home service firms. Agencies can also order landing pages through our <a href="{ctx.u('services/white-label-development/')}">white-label development</a> service.</p>'''
    included = [("Offer & message match", "Headline and page flow matched to your ad or launch."),
                ("Conversion copy structure", "Sections ordered around how buyers decide, with FAQs."),
                ("Lead form or booking", "Short forms, click-to-call and booking links to your inbox or CRM."),
                ("Mobile-first, fast build", "Lightweight code and compressed images for quick loads."),
                ("Trust & proof sections", "Reviews, credentials and guarantees placed where they help."),
                ("Tracking-ready", "Analytics and ad pixels connected so results are measurable."),
                ("A/B-ready sections", "Headline and CTA variants testable without a rebuild."),
                ("Thank-you & follow-up hooks", "Confirmation page and handover to your follow-up tools.")]
    who = [("Advertisers", "Google, Meta or TikTok campaigns that need a page worthy of the click."),
           ("Product launches", "One clear page for a new product, offer or waitlist."),
           ("Local businesses", "Clinics, salons, restaurants and home services running a focused promotion.")]
    faqs = [("How much does a conversion landing page cost?", f"A landing page is included in the Booked-Job System: Launch from ${P('starter')} setup plus ${P('care')}/month. Standalone landing page projects are quoted fixed-price in writing after a free Lead Leak Audit, and booking integration is a ${A('booking')} add-on where it is not already included."),
            ("Can you write the copy?", "Yes. We structure and help write the copy around your offer, proof and FAQs. You review and approve everything before launch."),
            ("Will it connect to my CRM or booking tool?", "Yes. Forms can deliver to your inbox, CRM, calendar or booking system, and we connect analytics and ad tracking pixels at launch."),
            ("How fast can a landing page go live?", "A single focused page typically launches in about a week once copy and assets are approved. Campaign deadlines are agreed in writing before we start."),
            ("Do you guarantee conversions or sales?", "No. We build the page to convert, make results measurable, and structure it for A/B testing, but no honest provider can guarantee ad results.")]
    return service_page(ctx, p, "Conversion Landing Pages", "Conversion landing pages",
        "Conversion landing pages for ads and product launches",
        "One focused page built to turn ad clicks into leads, bookings and sales, with copy structure, lead capture and fast load times.",
        intro, included, who, faqs,
        (f"From ${P('starter')} setup", "Included in the Booked-Job System. Standalone pages quoted fixed-price in writing."),
        [("services/custom-website-design/", "Custom Website Design"), ("services/booked-job-system/", "Booked-Job System"), ("services/ai-chatbots/", "AI Chatbots"), ("pricing/", "Pricing")],
        "Landing page design")

@page("services/website-redesign/", "Website Redesign Services for Small Businesses | Floruv",
      "Website redesign services that turn outdated, slow small business websites into fast, modern sites, while protecting your Google rankings. Free Lead Leak Audit.", priority="0.9")
def svc_redesign(ctx):
    p = "services/website-redesign/"
    intro = f'''<h2>When is it time to redesign your website?</h2>
<p>If your website looks dated, loads slowly, breaks on phones or simply doesn’t bring in enquiries, a <strong>website redesign</strong> is usually the fastest way to win more business, because the traffic you already have starts converting.</p>
<ul><li>Your site is hard to use on a phone, or customers tell you they couldn’t find your number.</li>
<li>Pages take more than a few seconds to load.</li><li>You can’t update it yourself, or it’s built on an old theme full of plugins.</li>
<li>It no longer reflects the quality of your work or your prices.</li></ul>
<h2>Redesign without losing your Google rankings</h2>
<p>A careless redesign can wipe out years of search visibility. We start with an audit of your existing pages, keep the URLs and content that already rank, set up 301 redirects for anything that moves, and resubmit your sitemap to Google Search Console at launch.</p>
<p>We’ve rebuilt sites across platforms, for example, moving a slow WordPress travel website to a faster custom Laravel build. See more in <a href="{ctx.u('work/')}">our work</a>, or start with a <a href="{ctx.u('free-website-audit/')}">free Lead Leak Audit</a>.</p>'''
    included = [("Full website audit", "Speed, mobile, SEO and conversion review before we start."),
                ("SEO-safe migration", "URL mapping, 301 redirects and sitemap resubmission."),
                ("Modern new design", "A fresh look that builds trust and matches your brand."),
                ("Content refresh", "Clearer service pages and stronger calls to action."),
                ("Speed improvements", "Lighter code and optimised images for quick loading."),
                ("Mobile-first rebuild", "Every page tested on phones, tablets and desktop."),
                ("Analytics continuity", "Your tracking and Search Console stay connected."),
                ("Post-launch check", "We monitor rankings and fix issues after go-live.")]
    who = [("Outdated sites", "Businesses whose website no longer matches the quality of their work."),
           ("Slow WordPress sites", "Sites weighed down by heavy themes and too many plugins."),
           ("DIY builder sites", "Owners who outgrew Wix or Squarespace and want more leads.")]
    faqs = [("Will a redesign hurt my Google rankings?", "Not when it’s done properly. We keep pages that rank, redirect anything that changes, and monitor Search Console after launch."),
            ("How much does a website redesign cost?", f"Redesigns are quoted up front based on page count and features. Most home service firms fold the redesign into a Launch (${P('starter')} setup) or Growth (${P('growth')} setup) Booked-Job System plan."),
            ("Can you keep my existing content?", "Yes. We keep what works, improve what doesn’t, and rewrite pages that aren’t converting."),
            ("Can you move my site off WordPress or Wix?", "Yes. We can rebuild your site on a faster setup and move your content, images and domain across."),
            ("How long does a redesign take?", "Typically 2 to 5 weeks, depending on the size of the current site.")]
    return service_page(ctx, p, "Website Redesign", "Website redesign",
        "Website redesign services for small businesses",
        "Turn an outdated, slow website into a fast, modern one that earns trust in seconds, without losing the Google rankings you’ve built.",
        intro, included, who, faqs,
        ("Clear, agreed quotes", "Clear scope, SEO-safe migration and weekly updates."),
        [("services/custom-website-design/", "Custom Website Design"), ("services/local-seo/", "Local SEO"), ("services/website-maintenance/", "Website Care Plans"), ("free-website-audit/", "Free Lead Leak Audit")],
        "Website redesign")

@page("services/local-seo/", "Local SEO Services for Small Businesses | Floruv",
      f"Local SEO for home service businesses: Google Business Profile, local pages, citations and reviews. In Growth and Scale plans from ${CONFIG['prices']['seo']}/month.", priority="0.9")
def svc_seo(ctx):
    p = "services/local-seo/"
    intro = f'''<h2>Show up when nearby customers search</h2>
<p>When someone searches for “plumber near me” or “dentist in Austin”, Google shows a map with three businesses and a list of websites underneath. <strong>Local SEO</strong> is the work that gets your business into those results, and keeps it there.</p>
<h2>What our local SEO service covers</h2>
<ul><li><strong>Google Business Profile optimisation</strong>: categories, services, photos, posts and Q&amp;A set up properly.</li>
<li><strong>Local landing pages</strong>: one page per service and service area, written for real customers.</li>
<li><strong>Citations and NAP consistency</strong>: your name, address and phone listed correctly across trusted directories.</li>
<li><strong>Review strategy</strong>: a simple system to ask happy customers for Google reviews and respond to them.</li>
<li><strong>Technical SEO</strong>: local business schema, page speed, indexing and internal links.</li></ul>
<p>Local SEO works best on a fast, well-structured website. If yours isn’t there yet, start with a <a href="{ctx.u('services/website-redesign/')}">website redesign</a> or a <a href="{ctx.u('services/custom-website-design/')}">custom website</a>.</p>
<p>Local SEO is also included in the Growth and Scale <a href="{ctx.u('services/booked-job-system/')}">Booked-Job System</a> plans, alongside reviews and lead follow-up.</p>'''
    included = [("Local keyword research", "The searches your customers actually use in your area."),
                ("Google Business Profile", "Full setup, optimisation and monthly posts."),
                ("Service & area pages", "Pages that target “service + city” searches."),
                ("Citation building", "Consistent listings on key directories."),
                ("Review generation", "Templates and links to collect more Google reviews."),
                ("Local schema markup", "Structured data that helps Google understand you."),
                ("Rank tracking", "See where you rank for your main local keywords."),
                ("Monthly report", "Plain-English updates on what we did and what changed.")]
    who = [("Service-area businesses", "Plumbers, roofers, cleaners and others who travel to customers."),
           ("Clinics & practices", "Dentists, physios and clinics competing in the map pack."),
           ("Restaurants & shops", "Venues that need to appear for “near me” searches.")]
    faqs = [("How long does local SEO take to work?", "Most businesses see movement in 2 to 3 months, with stronger results building over 6 months or more. It depends on your competition and starting point."),
            ("How much do local SEO services cost?", f"Local SEO is included in the Growth plan at ${P('seo')} per month and Scale at ${P('scale_monthly')} per month, together with reviews, follow-up and reporting. We’ll recommend a plan after a free Lead Leak Audit."),
            ("Do I need a physical address for local SEO?", "No. Service-area businesses can rank without showing an address, as long as the Google Business Profile is set up correctly."),
            ("Can you guarantee first place on Google?", "No honest agency can guarantee rankings. We focus on the work that reliably improves visibility and report results every month."),
            ("Is there a long-term contract?", "No. Our local SEO plans run month to month.")]
    return service_page(ctx, p, "Local SEO", "Local SEO services",
        "Local SEO services for small businesses",
        "Rank higher in Google Maps and local search with an optimised Google Business Profile, local pages, citations and a steady flow of reviews.",
        intro, included, who, faqs,
        (f"Included from ${P('seo')}/month", "In Growth and Scale plans. Month-to-month, clear monthly reports."),
        [("services/custom-website-design/", "Custom Website Design"), ("services/website-redesign/", "Website Redesign"), ("services/website-maintenance/", "Website Care Plans"), ("industries/contractor-website-design/", "Contractor Websites")],
        "Local search engine optimization")

@page("services/website-maintenance/", "Website Maintenance & Care Plans for Small Business | Floruv",
      f"Website maintenance and system care for local businesses: hosting, updates, backups, security, monitoring and monthly reporting from ${CONFIG['prices']['care']}/month.", priority="0.9")
def svc_care(ctx):
    p = "services/website-maintenance/"
    intro = f'''<h2>Your website, looked after every month</h2>
<p>A website isn’t “done” at launch. Software needs updating, backups need running, and small changes come up all the time. Our <strong>website maintenance</strong> care plans handle all of it for one predictable monthly fee, so you never have to think like a web developer.</p>
<h2>Why small businesses choose a care plan</h2>
<ul><li><strong>Security.</strong> Outdated software is the most common way small business sites get hacked. We keep everything patched.</li>
<li><strong>Peace of mind.</strong> Daily backups and uptime monitoring mean problems are caught and fixed quickly.</li>
<li><strong>Fresh content.</strong> Send us new photos, prices or opening hours and we update them for you.</li>
<li><strong>Predictable cost.</strong> One flat monthly price instead of surprise repair invoices.</li></ul>
<p>Care plans are available for sites we build and for existing websites. Not sure what shape your site is in? Start with a <a href="{ctx.u('free-website-audit/')}">free Lead Leak Audit</a>.</p>'''
    included = [("Hosting & SSL", "Fast, secure hosting with HTTPS managed for you."),
                ("Software updates", "Core, theme and plugin updates tested safely."),
                ("Daily backups", "Restore points kept off-site, ready if needed."),
                ("Security monitoring", "Malware scanning and quick clean-up."),
                ("Uptime monitoring", "We’re alerted if your site goes down."),
                ("Monthly edits", "Small text, image and price changes included."),
                ("Speed checks", "Regular performance tuning as your site grows."),
                ("Monthly report", "A short summary of everything we did.")]
    who = [("Busy owners", "People who want their website handled so they can focus on customers."),
           ("WordPress sites", "Sites that need regular updates to stay secure."),
           ("New Floruv clients", "Keep your new site fast and current after launch.")]
    faqs = [("How much does website maintenance cost?", f"Monthly care starts at ${P('care')} per month in the Launch plan, including hosting management, updates, backups, security monitoring, small edits and reporting."),
            ("Can you maintain a website you didn’t build?", "Yes. We review your site first, fix any urgent issues, then take over ongoing care."),
            ("What counts as a small edit?", "Text, image, price, opening-hour or menu changes and similar updates, up to one hour of work each month."),
            ("Can I cancel anytime?", "Yes. Care plans are month to month, and you keep full ownership of your site."),
            ("Do you offer WordPress maintenance?", "Yes. We maintain WordPress sites as well as custom-built websites.")]
    return service_page(ctx, p, "Website Care Plans", "Website maintenance",
        "Website maintenance and care plans for small businesses",
        "Hosting, updates, backups, security and small edits, handled every month for one flat fee, so your website stays fast, safe and current.",
        intro, included, who, faqs,
        (f"From ${P('care')}/month", "Month-to-month. Cancel anytime and keep your site."),
        [("services/custom-website-design/", "Custom Website Design"), ("services/website-redesign/", "Website Redesign"), ("services/local-seo/", "Local SEO"), ("pricing/", "Pricing")],
        "Website maintenance")

# ---------- INDUSTRIES (content lives in industries.py)
def fill(ctx, text):
    rep = {"{STARTER}": P("starter"), "{GROWTH}": P("growth"), "{CARE_P}": P("care"), "{SEO_P}": P("seo"),
           "{CALC}": ctx.u("website-cost-calculator/"), "{PRICING}": ctx.u("pricing/"), "{CONTACT}": ctx.u("contact/"),
           "{LOCAL_SEO}": ctx.u("services/local-seo/"), "{REDESIGN}": ctx.u("services/website-redesign/"),
           "{CUSTOM}": ctx.u("services/custom-website-design/"), "{CARE}": ctx.u("services/website-maintenance/"),
           "{WORK}": ctx.u("work/"), "{AUDIT}": ctx.u("free-website-audit/"),
           "{BOOKED}": ctx.u("services/booked-job-system/"), "{MISSED}": ctx.u("services/missed-call-text-back/"),
           "{WHITE}": ctx.u("services/white-label-development/"), "{AI_CHAT}": ctx.u("services/ai-chatbots/")}
    for k, v in rep.items():
        text = text.replace(k, v)
    for d in INDUSTRY_DATA:
        text = text.replace("{IND:" + d["slug"] + "}", ctx.u("industries/" + d["slug"] + "/"))
    for b in BLOG_POSTS:
        text = text.replace("{POST:" + b["slug"] + "}", ctx.u("blog/" + b["slug"] + "/"))
    return text

@page("industries/", "Website Design for Local Businesses by Industry | Floruv",
      "Websites built for how local businesses win customers: contractors, roofers, HVAC, plumbers, electricians, cleaners, dentists, clinics, salons and law firms.", priority="0.8")
def industries_hub(ctx):
    hero, bc = page_hero(ctx, [("industries/", "Industries")], "Industries",
        "Website design for local businesses in every industry",
        "Every industry wins customers differently. We build websites around the searches, questions and decisions that matter in yours.")
    cards = "".join(f'''<article class="card service-card{" has-thumb" if has_photo(INDUSTRY_PHOTO.get(d["slug"], d["slug"])) else ""}">{photo_figure(ctx, INDUSTRY_PHOTO.get(d["slug"], d["slug"]), "thumb", sizes="(max-width: 700px) 90vw, 25vw")}<div><span class="icon-tile">{icon(d["icon"])}</span><h3><a href="{ctx.u("industries/" + d["slug"] + "/")}" style="color:inherit;text-decoration:none">{d["label"]}</a></h3>
<p>{d["card"]}</p></div><a class="card-link" href="{ctx.u("industries/" + d["slug"] + "/")}" aria-label="Website design for {d["label"]}">Learn more {icon('arrow')}</a></article>'''
        for d in INDUSTRY_DATA)
    body = hero + f'''<section class="section" style="padding-top:1rem"><div class="container"><div class="grid g-4">{cards}</div>
<p class="form-note" style="margin-top:2rem;text-align:center">Don’t see your industry? We build websites for most local service businesses (<a href="{ctx.u('contact/')}">tell us about yours</a>).</p></div></section>''' + cta_band(ctx)
    return body, [bc]

def industry_page(ctx, d):
    path = "industries/" + d["slug"] + "/"
    x = INDUSTRY_EXTRA[d["slug"]]
    faqs = [(q, fill(ctx, a)) for q, a in d["faqs"] + x["faqs"]]
    hero, bc = page_hero(ctx, [("industries/", "Industries"), (path, d["label"])], "Industry websites", d["h1"], d["lead"], photo=INDUSTRY_PHOTO.get(d["slug"], d["slug"]))
    _idx = [o["slug"] for o in INDUSTRY_DATA].index(d["slug"])
    others = [INDUSTRY_DATA[(_idx + k) % len(INDUSTRY_DATA)] for k in range(1, 7)]
    short = d["h1"].split(" that ")[0].replace(" website design", "").replace(" design", "")
    if d["slug"] == "contractor-website-design":
        short = "Contractor"
    asks = "".join(f'<li><span class="num">{i + 1:02d}</span><p>{a}</p></li>' for i, a in enumerate(x["asks"]))
    pages_list = "".join(f'<li>{icon("check")}<span>{p}</span></li>' for p in x["pages"])
    mistakes = "".join(f'<article class="card"><span class="tag">Mistake {i + 1}</span><h3>{t}</h3><p>{why}</p></article>' for i, (t, why) in enumerate(x["mistakes"]))
    searches = "".join(f'<span class="chip chip-search">{icon("search")}{s}</span>' for s in x["searches"])
    body = hero + f'''
<section class="section" style="padding-top:1rem"><div class="container two-col"><div class="main prose">{fill(ctx, d["intro"])}</div>
<aside class="side"><div class="card metal"><span class="icon-tile">{icon('chart')}</span><h3>Free Lead Leak Audit</h3>
<p>See how your current site compares to the top competitors in your area, free, with clear next steps.</p>
<p style="margin-top:1.25rem"><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Get my free Lead Leak Audit</a></p>
<p style="margin-top:.75rem"><a href="{ctx.u('website-cost-calculator/')}" style="color:#fff">Or estimate your website cost →</a></p></div></aside></div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>What customers check before they call</h2>
<p>Your website should answer these four questions in seconds. We build every page around them.</p></div>
<ol class="ask-list m-scroll">{asks}</ol></div></section>
<section class="section"><div class="container two-col"><div class="main">
<h2 class="h2">Pages every {short if short.isupper() else short.lower()} website needs</h2>
<p class="lead" style="margin:.75rem 0 1.5rem">A clear structure helps customers find answers fast, and gives Google one strong page for each search you want to win.</p>
<ul class="page-list">{pages_list}</ul></div>
<aside class="side"><div class="card"><h3>What your customers type into Google</h3><p>Real search patterns we structure pages around (we swap in your city):</p>
<div class="search-chips">{searches}</div></div></aside></div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>What your website needs</h2><p>The features that turn local searches into real customers in your industry.</p></div>{checklist(d["features"])}</div></section>
<section class="section"><div class="container"><div class="section-head"><h2>Common website mistakes we fix</h2><p>These are the gaps we look for first on {short if short.isupper() else short.lower()} websites, and each one can quietly cost enquiries.</p></div>
<div class="grid g-3 m-scroll">{mistakes}</div></div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>Our services for {d["label"].lower()}</h2></div>{service_cards(ctx)}
{related(ctx, [("industries/" + o["slug"] + "/", o["label"]) for o in others] + [("industries/", "All industries")], "Other industries we build for")}
{guide_links(ctx, ["hvac-website-design-guide", "ai-chatbot-for-hvac-companies", "missed-lead-problem-home-service-companies", "speed-to-lead-missed-call-text-back-contractors"] if d["slug"]=="hvac-website-design" else ["missed-lead-problem-home-service-companies", "speed-to-lead-missed-call-text-back-contractors", "missed-call-text-back-cost-home-service", "website-not-getting-leads"] if d["slug"]=="plumbing-website-design" else ["missed-lead-problem-home-service-companies", "speed-to-lead-missed-call-text-back-contractors", "website-not-getting-leads"])}</div></section>
<section class="section"><div class="container"><div class="section-head center"><h2>{d["h1"]}: frequently asked questions</h2></div>{faq_html(faqs)}</div></section>
{cta_band(ctx)}'''
    svc = {"@type": "Service", "name": d["h1"], "serviceType": "Web design", "provider": {"@id": CONFIG["site_url"] + "/#organization"},
           "audience": {"@type": "BusinessAudience", "name": d["label"]},
           "areaServed": [{"@type": "Country", "name": "United States"}, {"@type": "Country", "name": "United Kingdom"}],
           "url": abs_url(path)}
    return body, [bc, svc, faq_schema(faqs)]

for _d in INDUSTRY_DATA:
    page("industries/" + _d["slug"] + "/", _d["title"], _d["desc"], priority="0.8")(lambda ctx, _d=_d: industry_page(ctx, _d))

# ---------- WORK
@page("work/", "Our Work | Websites & Platforms We Built | Floruv",
      "Real websites and platforms we built for clients in Australia, Europe, Japan and South America: roofing, cleaning, tutoring, restaurants and travel.", priority="0.8")
def work(ctx):
    hero, bc = page_hero(ctx, [("work/", "Work")], "Our work", "Real projects for real businesses",
        "Websites and web platforms built for clients in Australia, Europe, Japan, South America and North Africa. We keep client names private, so each project is shown by industry.", ctas=False)
    tabs = '<button type="button" class="chip is-on" data-filter="all">All projects</button>' + "".join(
        f'<button type="button" class="chip" data-filter="{k}">{v}</button>' for k, v in WORK_CATS)
    stats = [(str(len([w for w in WORK if w["cat"] != "product"])), "client projects shown"), (str(len([w for w in WORK if w["cat"] == "product"])), "our own products"), ("500+", "projects delivered"), ("4.9", "average client rating")]
    st = "".join(f"<li><strong>{a}</strong><span>{b}</span></li>" for a, b in stats)
    body = hero + f'''<section class="section" style="padding-top:.5rem"><div class="container">
<ul class="work-stats">{st}</ul>
<div class="work-filter" role="group" aria-label="Filter projects">{tabs}</div>
<div class="work-grid" id="work-grid">{work_cards(ctx, detailed=True)}</div>
<p class="form-note" style="margin-top:1.5rem">Screenshots are real, with client logos, names and contact details blurred to protect their privacy.</p>
</div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>Want a website and follow-up system like this for your business?</h2>
<p>Start with a free audit of your current website. We’ll show you exactly what we would improve.</p></div>
<div class="btn-row"><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Get my free Lead Leak Audit {icon('arrow')}</a><a class="btn btn-ghost" href="{ctx.u('website-cost-calculator/')}">Estimate my website cost</a></div></div></section>
{cta_band(ctx)}
<script>(function(){{var b=document.querySelectorAll('.work-filter .chip'),c=document.querySelectorAll('#work-grid .work-card');
b.forEach(function(x){{x.addEventListener('click',function(){{var f=x.getAttribute('data-filter');b.forEach(function(y){{y.classList.toggle('is-on',y===x);y.setAttribute('aria-pressed',y===x);}});
c.forEach(function(k){{k.hidden=!(f==='all'||k.getAttribute('data-cat')===f);}});}});}});}})();</script>'''
    items = [{"@type": "ListItem", "position": i + 1, "item": {"@type": "CreativeWork", "name": w["title"], "description": w["desc"],
              **({"image": abs_url("assets/img/work/" + w["key"] + ".webp")} if os.path.exists(os.path.join(WORK_DIR, w["key"] + ".webp")) else {}),
              "creator": {"@id": CONFIG["site_url"] + "/#organization"}}} for i, w in enumerate(WORK)]
    return body, [bc, {"@type": "ItemList", "name": "Floruv projects", "itemListElement": items}]

# ---------- PRICING
PRICING_FAQ = [
    ("What are the Booked-Job System setup and monthly prices?",
     f"Launch is ${P('starter')} setup plus ${P('care')} a month. Growth is ${P('growth')} setup plus ${P('seo')} a month. Scale is ${P('scale')} setup plus ${P('scale_monthly')} a month."),
    ("Are there any hidden costs?", "No hidden costs from us: you get a written quote before we start. Your domain name is yours to buy, and any third-party tool, SMS or AI usage fees are billed to you directly at cost and agreed before launch. Hosting and care are included in the monthly plan while you stay on it."),
    ("Do you require a deposit?", "Yes. We usually take 50% to begin and 50% before launch. Care plans and SEO are billed monthly."),
    ("What payment methods do you accept?", "We accept international payments by invoice. We’ll confirm the options that work best for you when we send your quote."),
    ("Do I have to sign a long-term contract?", "No. Website projects are one-time payments, and monthly plans can be cancelled anytime."),
]

@page("pricing/", "Booked-Job System Pricing | Floruv",
      f"Booked-Job System pricing for home service businesses: Launch ${CONFIG['prices']['starter']} setup + ${CONFIG['prices']['care']}/month, Growth ${CONFIG['prices']['growth']} + ${CONFIG['prices']['seo']}/month, Scale ${CONFIG['prices']['scale']} + ${CONFIG['prices']['scale_monthly']}/month.", priority="0.9")
def pricing(ctx):
    hero, bc = page_hero(ctx, [("pricing/", "Pricing")], "Pricing", "Booked-Job System pricing",
        "One setup, one monthly plan: website, Google profile foundation, missed-call text-back, instant follow-up and monthly reporting in every plan, with review requests, quote follow-up and an AI assistant from Growth.", ctas=False)
    body = hero + f'''<section class="section" style="padding-top:1rem"><div class="container">{pricing_cards(ctx)}
<p style="margin-top:1.5rem"><a class="btn btn-ghost" href="{ctx.u('services/booked-job-system/')}">See what the system includes {icon('arrow')}</a></p></div></section>
{addons_html(ctx)}
{compare_html(ctx)}
{promises_html(ctx)}
<section class="section section-soft"><div class="container two-col"><div class="main prose">
<h2>What affects the price of a website?</h2>
<p>Every business is different, so your final quote depends on a few things:</p>
<ul><li><strong>Number of pages</strong>: especially service and location pages.</li>
<li><strong>Features</strong>: booking, online ordering links, galleries, multilingual content.</li>
<li><strong>Content</strong>: whether you supply text and photos or want help writing them.</li>
<li><strong>Integrations</strong>: CRMs, booking software or third-party tools.</li></ul>
<p>Not sure which package fits? Request a <a href="{ctx.u('free-website-audit/')}">free Lead Leak Audit</a> and we’ll recommend the right option for your goals.</p>
</div><aside class="side"><div class="card"><h3>Need something custom?</h3><p>Web apps, portals, dashboards and complex platforms are quoted individually.</p>
<p style="margin-top:1.25rem"><a class="btn btn-dark" href="{ctx.u('contact/')}">Request a quote</a></p></div></aside></div></section>
<section class="section"><div class="container"><div class="section-head center"><h2>Pricing questions</h2></div>{faq_html(PRICING_FAQ)}</div></section>
{cta_band(ctx)}'''
    offers = {"@type": "OfferCatalog", "name": "Floruv Booked-Job System plans", "itemListElement": [
        {"@type": "Offer", "name": "Launch Booked-Job System setup", "price": P("starter").replace(",", ""), "priceCurrency": "USD"},
        {"@type": "Offer", "name": "Growth Booked-Job System setup", "price": P("growth").replace(",", ""), "priceCurrency": "USD"},
        {"@type": "Offer", "name": "Scale Booked-Job System setup", "price": P("scale").replace(",", ""), "priceCurrency": "USD"},
        {"@type": "Offer", "name": "Launch monthly plan", "price": P("care"), "priceCurrency": "USD",
         "priceSpecification": {"@type": "UnitPriceSpecification", "price": P("care"), "priceCurrency": "USD", "unitCode": "MON"}},
        {"@type": "Offer", "name": "Growth monthly plan", "price": P("seo"), "priceCurrency": "USD",
         "priceSpecification": {"@type": "UnitPriceSpecification", "price": P("seo"), "priceCurrency": "USD", "unitCode": "MON"}},
        {"@type": "Offer", "name": "Scale monthly plan", "price": P("scale_monthly"), "priceCurrency": "USD",
         "priceSpecification": {"@type": "UnitPriceSpecification", "price": P("scale_monthly"), "priceCurrency": "USD", "unitCode": "MON"}}]}
    return body, [bc, faq_schema(PRICING_FAQ), offers]

# ---------- ABOUT

# ---------- NEW SERVICES: AI + DEVELOPMENT
@page("services/ai-chatbots/", "AI Chatbots for Small Business Websites | Floruv",
      "AI assistant for home service businesses, trained on your services to answer questions, capture leads and book appointments 24/7. Part of the Booked-Job System.", priority="0.9")
def svc_chatbots(ctx):
    p = "services/ai-chatbots/"
    intro = f"""<h2>Stop losing customers in the gap between asking and answering</h2>
<p>Customers rarely wait. They message the business that replies first. Yet across 70 million business calls, <strong>44% went unanswered</strong> (<a href="https://justcall.io/blog/missed-call-statistics.html" rel="noopener" target="_blank">Invoca data, via JustCall</a>), and in a 2026 survey only <strong>3% of businesses replied to a new lead within five minutes</strong> (<a href="https://neilpatel.com/marketing-stats/response-time-new-leads/" rel="noopener" target="_blank">NP Digital</a>).</p>
<p>An <strong>AI chatbot</strong> closes that gap. It sits on your website (and, if you like, WhatsApp or Messenger), answers questions in seconds using your own information, and collects the details you need to follow up, at 11pm on a Sunday as well as at noon on a Monday.</p>
<h2>What your AI assistant can do</h2>
<ul><li><strong>Answer questions</strong> about your services, areas, hours and prices, using only content you approve.</li>
<li><strong>Capture leads</strong>: name, phone, job details and photos, sent straight to your email, CRM or WhatsApp.</li>
<li><strong>Book appointments</strong> through the calendar or booking tool you already use.</li>
<li><strong>Qualify enquiries</strong> so you know the service, location and budget before you call back.</li>
<li><strong>Hand over to a person</strong> the moment a customer asks for one.</li>
<li><strong>Speak your customers’ language</strong>, with replies in English, Spanish and other languages.</li></ul>
<h2>Built carefully, so it never embarrasses you</h2>
<p>We use leading AI models from OpenAI or Anthropic, or a proven platform when that’s cheaper for you. The assistant is told to answer only from your approved content, to say “let me get someone” instead of guessing, and never to invent prices or promises. We test it with real customer questions before it goes live and review the conversations with you after launch.</p>
<p>Want follow-ups to happen automatically too? Pair it with <a href="{ctx.u('services/ai-automation/')}">AI automation</a>. Need a new website first? See <a href="{ctx.u('services/custom-website-design/')}">custom website design</a>.</p>
<p>For home service firms, the assistant is part of the <a href="{ctx.u('services/booked-job-system/')}">Booked-Job System</a>, together with <a href="{ctx.u('services/missed-call-text-back/')}">missed-call text-back</a>, reviews and instant follow-up.</p>"""
    included = [("Training on your business", "Services, FAQs, prices, areas and policies you approve."),
                ("Website chat widget", "Styled to match your brand, fast and mobile-friendly."),
                ("Lead capture", "Details sent to email, CRM, Google Sheets or WhatsApp."),
                ("Booking integration", "Connects to Calendly, Google Calendar or your booking tool."),
                ("Guardrails & testing", "Answers only from your content, tested before launch."),
                ("Human handover", "Passes the chat to you when a customer asks."),
                ("Extra channels (optional)", "WhatsApp, Messenger or Instagram DMs."),
                ("Monthly review (optional)", "We read the chats and improve the answers.")]
    who = [("Local service businesses", "Contractors, cleaners and trades who can’t answer while on a job."),
           ("Clinics, salons and studios", "Answer booking questions and fill your calendar after hours."),
           ("Online businesses", "Shops, SaaS and agencies with the same questions every day.")]
    faqs = [("How much does an AI chatbot cost?", f"The AI assistant is included in Growth and Scale Booked-Job System plans (Growth ${P('growth')} setup plus ${P('seo')} a month). AI platform or usage fees are separate and paid directly by you, usually about $20 to $100 a month depending on chat volume."),
            ("Will the chatbot make things up?", "We instruct it to answer only from the content you approve and to hand over to you when it isn’t sure. We test it with real questions before launch and review conversations afterwards."),
            ("Can it book appointments?", "Yes. It can connect to tools like Calendly, Google Calendar, Square Appointments or your own booking system."),
            ("Does it work on my current website?", "Yes. It works on WordPress, Wix, Squarespace, Shopify, Webflow and custom sites. Adding it is usually one small code snippet."),
            ("Who owns the chatbot and the data?", "You do. Accounts are set up in your name, and leads and conversations stay in your tools.")]
    return service_page(ctx, p, "AI Chatbots", "AI chatbot development",
        "AI chatbots that answer your customers 24/7",
        "An AI assistant trained on your services, prices and FAQs. It replies in seconds, captures leads and books appointments, even when you’re on a job.",
        intro, included, who, faqs,
        ("Part of the Booked-Job System", "Included in Growth and Scale plans. AI platform fees are billed to you directly at cost."),
        [("services/ai-automation/", "AI Automation"), ("services/web-app-development/", "Web App Development"), ("services/custom-website-design/", "Custom Website Design"), ("pricing/", "Pricing")],
        "AI chatbot development")

@page("services/ai-automation/", "AI Automation Services for Small Businesses | Floruv",
      "Missed-call text-back, instant lead follow-up, quote follow-up and review requests for home service businesses — the Booked-Job System follow-up engine.", priority="0.9")
def svc_automation(ctx):
    p = "services/ai-automation/"
    intro = f"""<h2>Most small businesses use AI. Few have it doing real work.</h2>
<p>In a 2026 Goldman Sachs survey, <strong>76% of small businesses said they use AI, but only 14% had built it into their core operations</strong>, and 73% said they need help to get there (<a href="https://www.goldmansachs.com/community-impact/10000-small-businesses-voices/insights/ai-presents-a-major-opportunity-for-small-businesses" rel="noopener" target="_blank">Goldman Sachs 10,000 Small Businesses</a>). That’s the gap we fill: we take the jobs you repeat every week and make them run on their own.</p>
<h2>Popular automations for small businesses</h2>
<ul><li><strong>Instant lead follow-up.</strong> A new form or chat lead gets a reply by text or email within a minute, and lands in your CRM or sheet.</li>
<li><strong><a href="{ctx.u('services/missed-call-text-back/')}">Missed-call text-back</a>.</strong> Anyone you can’t answer gets a friendly text with a booking link.</li>
<li><strong>Quotes and invoices.</strong> Job details become a branded quote or invoice automatically.</li>
<li><strong>Review requests.</strong> Happy customers get a review link after the job is marked done.</li>
<li><strong>Reminders.</strong> Appointment, payment and follow-up reminders that send themselves.</li>
<li><strong>Inbox triage.</strong> AI sorts and summarises emails and drafts replies for you to approve.</li>
<li><strong>Reports.</strong> A weekly summary of leads, sales and website traffic in your inbox.</li></ul>
<h2>The right tool, not the most expensive one</h2>
<p>We build with <strong>n8n, Zapier or Make</strong>, plus AI models from OpenAI or Anthropic where they add value, and connect the tools you already use: Gmail, Google Sheets, HubSpot, Calendly, QuickBooks, WhatsApp and more. When a simple rule does the job, we don’t add AI just for the sake of it. Every workflow is documented, set up in your accounts, and sends an alert if something fails.</p>
<p>Want an assistant answering customers too? See <a href="{ctx.u('services/ai-chatbots/')}">AI chatbots</a>. Need something fully custom? See <a href="{ctx.u('services/web-app-development/')}">web app development</a>.</p>
<p>Missed-call text-back and instant lead follow-up are built into every <a href="{ctx.u('services/booked-job-system/')}">Booked-Job System</a> plan for home service firms.</p>"""
    included = [("Process mapping", "We map the task step by step and agree what to automate."),
                ("Workflow build", "Built in n8n, Zapier or Make, in your own accounts."),
                ("AI steps where useful", "Summaries, drafts, sorting and data extraction."),
                ("Integrations", "Gmail, Sheets, CRMs, calendars, payments and more."),
                ("Testing", "Real-world test runs before anything goes live."),
                ("Error alerts", "You’re told straight away if a step fails."),
                ("Documentation", "A plain-English guide to what runs and when."),
                ("30 days of support", "Fixes and small tweaks after launch, free.")]
    who = [("Owners doing admin at night", "Get evenings back by automating follow-ups, quotes and reminders."),
           ("Teams living in spreadsheets", "Connect forms, sheets and inboxes so data moves by itself."),
           ("Service firms and agencies", "Standardise onboarding, reporting and client updates.")]
    faqs = [("How much does AI automation cost?", f"Follow-up automation is built into every Booked-Job System plan, from Launch at ${P('starter')} setup plus ${P('care')} a month. Tool fees (for example SMS, Zapier, Make or n8n) are separate and agreed before launch."),
            ("Which tools do you use?", "n8n, Zapier and Make for workflows, and OpenAI or Anthropic models for AI steps. We choose the simplest reliable option for your budget."),
            ("Do I need to change the software I use?", "Usually not. We connect the tools you already have. If a better option would save you money, we’ll suggest it and explain why."),
            ("What happens if an automation breaks?", "Every workflow sends an alert when a step fails. We fix issues free for 30 days, and a care plan can cover ongoing monitoring."),
            ("Is my data safe?", "Automations run in your own accounts with the minimum access they need. We never sell or reuse your data.")]
    return service_page(ctx, p, "AI Automation", "AI automation",
        "AI automation for small businesses",
        "Get hours back every week. We connect your forms, inbox, CRM, calendar and spreadsheets so follow-ups, reminders and reports happen on their own.",
        intro, included, who, faqs,
        ("Part of the Booked-Job System", "Missed-call text-back and instant lead follow-up in every plan; quote and review follow-up from Growth. Tool fees billed to you directly at cost."),
        [("services/ai-chatbots/", "AI Chatbots"), ("services/web-app-development/", "Web App Development"), ("services/laravel-php-development/", "Laravel & PHP Development"), ("pricing/", "Pricing")],
        "Business process automation")

@page("services/web-app-development/", "React & Next.js Web App Development | Floruv",
      f"Custom web apps, dashboards, customer portals and SaaS products built with React and Next.js: fast, secure and easy to grow. Projects from ${CONFIG['prices']['webapp']}.", priority="0.8")
def svc_webapp(ctx):
    p = "services/web-app-development/"
    intro = f"""<h2>When your business needs more than a website</h2>
<p>Some ideas don’t fit a template: a <strong>customer portal</strong> where clients track their jobs, a <strong>booking or quoting system</strong> built around how you actually work, an <strong>internal dashboard</strong> that replaces five spreadsheets, or a <strong>SaaS product</strong> you want to take to market. That’s where a custom web app pays for itself.</p>
<h2>Our stack</h2>
<ul><li><strong>React and Next.js</strong> for fast, modern interfaces, with server rendering so public pages still rank on Google.</li>
<li><strong>TypeScript and Tailwind CSS</strong> for code that’s easier to maintain and grow.</li>
<li><strong>Node.js or Laravel APIs</strong> with MySQL or PostgreSQL, depending on what suits the project.</li>
<li><strong>Payments, auth and roles</strong> with Stripe, PayPal, social login and admin permissions.</li>
<li><strong>Hosting your way</strong>: Vercel, a VPS or your existing server, with automated deployments.</li></ul>
<h2>Proven on real platforms</h2>
<p>We’ve rebuilt a travel agency’s WordPress site as a fast Laravel platform with an admin and reservation system, built and extended a legal careers platform over several phases, and added vehicle-fitment search to an online parts marketplace. See them on our <a href="{ctx.u('work/')}">work page</a>.</p>
<p>Working in PHP? See <a href="{ctx.u('services/laravel-php-development/')}">Laravel and PHP development</a>. Want AI inside your app? Ask about <a href="{ctx.u('services/ai-automation/')}">AI automation</a>.</p>"""
    included = [("Discovery & scope", "User flows, features and a written plan before code."),
                ("UX/UI design", "Clickable designs you approve first."),
                ("React / Next.js frontend", "Fast, responsive and accessible."),
                ("Backend & database", "Secure APIs, data models and admin tools."),
                ("Auth, roles & payments", "Logins, permissions, Stripe or PayPal."),
                ("Testing", "Automated and manual tests on real devices."),
                ("Deployment", "Live on your hosting with backups and monitoring."),
                ("Code & documentation", "Your private GitHub repo and handover docs.")]
    who = [("Startups", "Launch an MVP quickly, then grow it with real users."),
           ("Growing businesses", "Replace spreadsheets and manual work with one system."),
           ("Agencies", "A reliable development partner for client projects.")]
    faqs = [("How much does a custom web app cost?", f"Small apps and MVPs start at ${P('webapp')}. Most projects are quoted after a short discovery call, with a written scope and price before any work starts."),
            ("How long does a web app build take?", "A focused MVP usually takes 3 to 8 weeks. Larger platforms are delivered in phases so you can use them sooner."),
            ("Who owns the code?", "You do. The code lives in a private GitHub repository in your name, with documentation for any developer to continue."),
            ("Can you take over an existing project?", "Yes. We review the code first, tell you honestly what state it’s in, and then fix, extend or rebuild what’s needed."),
            ("React or Next.js: which do I need?", "Next.js (built on React) is our default because it’s fast and SEO-friendly. Plain React is fine for apps behind a login.")]
    return service_page(ctx, p, "Web App Development", "React & Next.js development",
        "React and Next.js web app development",
        "Customer portals, booking systems, dashboards and SaaS products, built with React, Next.js and a solid backend, from first prototype to launch.",
        intro, included, who, faqs,
        (f"From ${P('webapp')}", "Written scope and price before we start. Delivered in clear phases."),
        [("services/laravel-php-development/", "Laravel & PHP Development"), ("services/ai-automation/", "AI Automation"), ("services/ai-chatbots/", "AI Chatbots"), ("work/", "Our work")],
        "Web application development")

@page("services/laravel-php-development/", "Laravel & PHP Development Services | Floruv",
      "Laravel and PHP development: new apps, custom features, API integrations, bug fixes and upgrades for existing websites. Clean code, fast replies, clear quotes.", priority="0.8")
def svc_laravel(ctx):
    p = "services/laravel-php-development/"
    intro = f"""<h2>Experienced PHP developers, without the agency overhead</h2>
<p>PHP still powers a huge share of the web, from WordPress and WooCommerce to custom business systems. When yours needs a new feature, an integration or an urgent fix, you need someone who reads existing code quickly and leaves it cleaner than they found it.</p>
<p>Our founder holds a <strong>4.9-star average rating from client reviews</strong> and has completed <strong>500+ projects</strong> across freelance and direct engagements, many of them PHP, Laravel and bug-fix work for clients in the US, UK and Europe.</p>
<h2>What we do in Laravel and PHP</h2>
<ul><li><strong>New Laravel applications</strong> with Livewire, Filament admin panels, queues and APIs.</li>
<li><strong>Custom features</strong> for existing PHP sites, including marketplaces, portals and dashboards.</li>
<li><strong>Bug fixes</strong> with a clear explanation of what was wrong and how it was fixed.</li>
<li><strong>Upgrades</strong> to current PHP 8.x and Laravel versions, safely, on a staging copy first.</li>
<li><strong>Integrations</strong> with Stripe, PayPal, Google APIs, shipping, SMS and CRMs.</li>
<li><strong>Speed and security</strong> reviews, clean-ups and hardening.</li></ul>
<h2>How we keep your site safe</h2>
<p>We work on a copy or staging site, take backups before every change, use version control, and give you exact steps to roll back. You get a short written summary of every delivery. Need something bigger? See <a href="{ctx.u('services/web-app-development/')}">web app development</a>.</p>"""
    included = [("Laravel apps", "Livewire, Filament, queues, APIs and tests."),
                ("Custom features", "Built into your existing PHP code cleanly."),
                ("Bug fixes", "Found, fixed and explained in plain English."),
                ("Upgrades", "PHP 8.x and current Laravel versions."),
                ("API integrations", "Payments, Google, shipping, SMS and CRMs."),
                ("Admin panels", "Easy back-office tools with roles."),
                ("Performance & security", "Faster pages and safer code."),
                ("Backups & rollback", "Every change can be undone.")]
    who = [("Owners with a PHP website", "Add features or fix problems without rebuilding everything."),
           ("Agencies", "White-label Laravel and PHP help when your team is busy."),
           ("Startups on Laravel", "Ship features faster with an experienced developer.")]
    faqs = [("Can you work on code someone else wrote?", "Yes. Most of our PHP work is on existing projects. We review the code first and tell you honestly what we find."),
            ("Do you charge hourly or per project?", f"Both. Small tasks can be hourly from ${P('hourly')} an hour; larger work gets a written project quote before we start."),
            ("Do you work with WordPress and WooCommerce?", "Yes, including custom plugins, theme fixes and WooCommerce changes. For brand-new business websites, see our custom website design service."),
            ("What access do you need?", "Usually a staging site or a copy of the code and database. We never need more access than the task requires, and we never store passwords in shared documents."),
            ("How quickly can you start?", "Small fixes often start the same or next business day. We reply to new messages within one business day.")]
    return service_page(ctx, p, "Laravel & PHP Development", "Laravel & PHP development",
        "Laravel and PHP development",
        "New Laravel apps, custom features for existing PHP sites, API integrations, bug fixes and upgrades, done cleanly and explained in plain English.",
        intro, included, who, faqs,
        (f"From ${P('hourly')}/hour", "Or a written project quote. Backups before every change."),
        [("services/web-app-development/", "Web App Development"), ("services/ai-automation/", "AI Automation"), ("services/website-redesign/", "Website Redesign"), ("work/", "Our work")],
        "PHP web development")


# ---------- PRIMARY OFFER + WHITE-LABEL LANE
@page("services/booked-job-system/", "Booked-Job System for Home Service Firms | Floruv",
      "Stop losing jobs to missed calls and slow follow-up. Website, Google profile, reviews, text-back and AI assistant in one system, from $645 setup.", priority="1.0")
def svc_booked_job(ctx):
    p = "services/booked-job-system/"
    intro = f"""<h2>You don’t need more marketing. You need to stop leaking the leads you already get.</h2>
<p>Home service firms lose booked jobs in predictable places: the call nobody answered while the team was on a job, the quote nobody followed up, the Google profile with too few reviews, and the website that makes booking harder than calling a competitor. Across 70 million business calls, <strong>44% went unanswered</strong> (<a href="https://justcall.io/blog/missed-call-statistics.html" rel="noopener" target="_blank">Invoca data, via JustCall</a>), and only <strong>3% of businesses reply to a new lead within five minutes</strong> (<a href="https://neilpatel.com/marketing-stats/response-time-new-leads/" rel="noopener" target="_blank">NP Digital</a>).</p>
<p>The <strong>Booked-Job System</strong> fixes the whole chain in one setup and one monthly plan, instead of selling you a website, a chatbot and local SEO as separate projects that never quite join up.</p>
<h2>How it works</h2>
<ul><li><strong>Found.</strong> Google Business Profile foundation and local pages so nearby customers find you in Maps and search.</li>
<li><strong>Trusted.</strong> A review request system after every completed job, plus a website that shows your work, areas and prices clearly.</li>
<li><strong>Answered.</strong> <a href="{ctx.u('services/missed-call-text-back/')}">Missed-call text-back</a> and instant form follow-up, so every lead gets a reply in seconds, even after hours.</li>
<li><strong>Followed up.</strong> Quote follow-up sequences and an AI assistant trained on your approved services, areas and FAQs, with human handover.</li>
<li><strong>Measured.</strong> Monthly care, monitoring and a plain-English report on calls, leads and bookings. No ranking or lead guarantees, just numbers you can judge.</li></ul>
<p>Driving paid traffic to one offer? Pair the system with a <a href="{ctx.u('services/conversion-landing-pages/')}">conversion landing page</a> so ad clicks land on a page built for that single job, with follow-up already connected.</p>
<p>Not sure where your leaks are? Start with a <a href="{ctx.u('free-website-audit/')}">free Lead Leak Audit</a>. We check your website, Google profile, reviews, missed calls and follow-up by hand and show you the fixes that matter most.</p>"""
    included = [("Conversion website or landing page", "Mobile-first, click-to-call, built around quote and booking requests."),
                ("Google Business Profile foundation", "Categories, services, areas, photos and posts set up properly."),
                ("Review request system", "Automatic, polite review asks after completed jobs."),
                ("Missed-call text-back", "Anyone you can’t answer gets an instant text with a booking link."),
                ("Instant lead follow-up", "Form and chat leads answered in seconds and sent to your inbox or CRM."),
                ("Quote follow-up", "Friendly sequences that chase open estimates so you don’t have to."),
                ("AI assistant (Growth & Scale)", "Trained only on content you approve, with human handover."),
                ("Monthly care & reporting", "Updates, monitoring and a report on calls, leads and bookings.")]
    who = [("HVAC, plumbing & electrical", "Emergency and scheduled work where the fastest answer wins the job."),
           ("Roofing & contractors", "High-value estimates that need fast, consistent quote follow-up."),
           ("Dental, med-spa & clinics", "Appointment businesses where reviews and instant replies fill the calendar.")]
    faqs = [("How much does the Booked-Job System cost to set up and run?", f"Launch is ${P('starter')} setup plus ${P('care')} a month. Growth is ${P('growth')} setup plus ${P('seo')} a month. Scale is ${P('scale')} setup plus ${P('scale_monthly')} a month for larger or multi-location firms. Tool or SMS usage fees are billed to you directly at cost and agreed before launch."),
            ("Do you guarantee more jobs or rankings?", "No, and you should be careful with anyone who does. We guarantee the system is built, tested and monitored, and we report calls, leads and bookings every month so you can see exactly what it produces."),
            ("Do I need a new website?", "Not always. If your current site converts well, Launch can start with your Google profile, reviews and follow-up. The free Lead Leak Audit tells you honestly which parts you need."),
            ("How does missed-call text-back work with consent rules?", "We set messaging up in your accounts with the consent and registration steps your country and carrier require, and only message people who contacted you first. We confirm the exact setup for your market before launch."),
            ("Who owns the website, data and accounts?", "You do. Website, domain, Google profile, leads and tool accounts are set up in your name. Monthly plans are month to month.")]
    return service_page(ctx, p, "Booked-Job System", "Booked-Job System",
        "Stop losing jobs to missed calls",
        "For HVAC, plumbing, roofing and electrical firms: website, Google profile, reviews, missed-call text-back and instant follow-up in one system, from $645 setup.",
        intro, included, who, faqs,
        (f"Growth setup ${P('growth')}", f"Plus ${P('seo')}/month. Start with a free Lead Leak Audit."),
        [("free-website-audit/", "Free Lead Leak Audit"), ("pricing/", "Pricing"), ("services/local-seo/", "Local SEO"), ("services/ai-automation/", "AI Automation")],
        "Lead capture and follow-up system")

@page("services/missed-call-text-back/", "Missed-Call Text-Back Service for Contractors | Floruv",
      "Missed-call text-back for HVAC, plumbing, roofing and electrical firms: every missed call gets an instant text and booking link. Included from $645 setup.", priority="0.9")
def svc_missed_call(ctx):
    p = "services/missed-call-text-back/"
    intro = f"""<h2>The call you miss is the job your competitor books</h2>
<p>Your team is on a roof, under a sink, or in an attic when the phone rings. The caller hears voicemail, hangs up, and dials the next company on the list. Across 70 million business calls, <strong>44% went unanswered</strong> (<a href="https://justcall.io/blog/missed-call-statistics.html" rel="noopener" target="_blank">Invoca data, via JustCall</a>) — and a caller who reaches voicemail rarely leaves a message when the problem feels urgent.</p>
<p><strong>Missed-call text-back</strong> closes that gap. The moment a call goes unanswered, the caller automatically receives a text from your business number, so the conversation continues by text instead of ending at voicemail.</p>
<h2>How it works</h2>
<ul><li><strong>Call missed.</strong> Nobody answers, the line is busy, or it is after hours.</li>
<li><strong>Text sent in seconds.</strong> An example message you approve before launch: \u201cHi — sorry we missed your call. Tell us what you need, or use the booking link in this message.\u201d</li>
<li><strong>Caller replies.</strong> Replies land in one inbox your team can see, with an alert so nothing sits unseen.</li>
<li><strong>Job booked.</strong> Your team picks up the conversation, or the caller books through the link. Either way, the lead stays with you.</li></ul>
<h2>Set up properly, in your accounts</h2>
<p>We set messaging up in your own accounts, with the consent and registration steps your country and carrier require — in the US that includes A2P 10DLC registration for business messaging — and only message people who contacted you first, with a working opt-out on every message. We confirm the exact setup for your market before launch, test every path with real calls, and document what runs and when.</p>
<p>Missed-call text-back is built into every <a href="{ctx.u('services/booked-job-system/')}">Booked-Job System</a> plan, alongside instant lead follow-up, quote follow-up and review requests. Want the wider automation picture? See <a href="{ctx.u('services/ai-automation/')}">AI automation</a>. Not sure how many calls you are missing? Start with a <a href="{ctx.u('free-website-audit/')}">free Lead Leak Audit</a> and we will check your call handling, Google profile and follow-up by hand.</p>"""
    included = [("Instant text-back", "Every missed or busy call gets a text within seconds, day or night."),
                ("Message templates you approve", "Wording in your voice, agreed before anything goes live."),
                ("Booking link in the text", "Callers can book or request a callback without waiting."),
                ("One reply inbox", "Text replies and alerts in one place your team actually checks."),
                ("Consent & registration setup", "Carrier and country requirements handled, opt-out on every message."),
                ("After-hours rules", "Different messages for nights, weekends and holidays if you want them."),
                ("Testing with real calls", "We test missed, busy and after-hours paths before launch."),
                ("Monthly reporting", "Missed calls, texts sent, replies and bookings, in plain English.")]
    who = [("HVAC, plumbing & electrical", "Emergency work where the fastest answer wins the job."),
           ("Roofing & contractors", "High-value calls that arrive while the team is on site."),
           ("Clinics, salons & local services", "Appointment businesses that cannot answer while serving customers.")]
    faqs = [("How much does missed-call text-back cost?", f"Missed-call text-back is included in every Booked-Job System plan: Launch from ${P('starter')} setup plus ${P('care')}/month, Growth from ${P('growth')} setup plus ${P('seo')}/month. SMS or platform usage fees are billed to you directly at cost and agreed before launch. A standalone text-back setup is quoted fixed-price in writing after a free Lead Leak Audit."),
            ("Do I need a new phone number?", "Usually not. We set text-back up around the number your customers already call, or add a dedicated business number if that works better. We confirm the right option for your phone setup before launch."),
            ("Is texting callers allowed under consent rules?", "We only message people who contacted you first, set messaging up in your accounts with the registration steps your country and carrier require, and include a working opt-out. We confirm the exact setup for your market before launch."),
            ("What does the text message say?", "Whatever you approve. A typical message thanks the caller, apologises for missing the call, and offers a booking link or a simple reply. We write the templates with you and test them before launch."),
            ("What happens when the caller replies?", "The reply lands in one inbox with an alert to your team, so a person can pick up the conversation. Nothing is left sitting in a tool nobody checks."),
            ("Will missed-call text-back guarantee more jobs?", "No, and you should be careful with anyone who guarantees that. It removes one leak — unanswered calls ending at voicemail — and we report missed calls, replies and bookings monthly so you can judge the results yourself.")]
    return service_page(ctx, p, "Missed-Call Text-Back", "Missed-call text-back",
        "Missed-call text-back that saves the job",
        "Every missed call to your business gets an instant text with a booking link, so the conversation continues instead of moving to the next company.",
        intro, included, who, faqs,
        (f"Included from ${P('starter')} setup", "In every Booked-Job System plan. SMS fees billed to you directly at cost."),
        [("services/booked-job-system/", "Booked-Job System"), ("services/ai-automation/", "AI Automation"), ("free-website-audit/", "Free Lead Leak Audit"), ("pricing/", "Pricing")],
        "Missed-call text-back service")

@page("services/white-label-development/", "White-Label Laravel, React & WordPress for Agencies | Floruv",
      "White-label fulfilment for US, UK and EU agencies: Laravel, React and WordPress under your brand, NDA-friendly, starting with a fixed-price paid pilot.", priority="0.9")
def svc_white_label(ctx):
    p = "services/white-label-development/"
    intro = f"""<h2>Your agency sells it. We build it. Your client never knows.</h2>
<p>Agencies lose deals when delivery capacity runs out, and lose margin when they hire ahead of demand. Floruv is a <strong>white-label fulfilment partner</strong> for agencies in the US, UK and EU: you keep the client, the brand and the margin, we deliver the build under your name.</p>
<h2>What we fulfil</h2>
<ul><li><strong>Laravel & PHP:</strong> new apps, custom features, API integrations, bug fixes and upgrades.</li>
<li><strong>React & Next.js:</strong> web apps, dashboards, portals and marketing sites.</li>
<li><strong>WordPress:</strong> builds, redesigns, speed and security fixes, WooCommerce changes.</li>
<li><strong>Landing pages:</strong> <a href="{ctx.u('services/conversion-landing-pages/')}">conversion landing pages</a> for your clients’ campaigns, built fast.</li>
<li><strong>Automation & AI:</strong> lead follow-up, missed-call text-back, review requests and AI assistants for your local-business clients.</li></ul>
<h2>How the partnership works</h2>
<ul><li><strong>Paid pilot first.</strong> One fixed-price pilot sprint with written scope, so you can judge quality and communication before committing.</li>
<li><strong>NDA and no-contact.</strong> We sign your NDA, never contact your clients, and deliver unbranded updates you can forward as your own.</li>
<li><strong>Your tools, your repo.</strong> Work happens in your GitHub, staging and project tools wherever possible.</li>
<li><strong>Timezone overlap.</strong> Core team in Pakistan (GMT+5), so progress is usually ready when your working day starts, with same-day replies in your morning.</li></ul>
<p>See the kind of platforms we build on our <a href="{ctx.u('work/')}">work page</a>, or read about <a href="{ctx.u('services/laravel-php-development/')}">Laravel and PHP development</a>.</p>"""
    included = [("Fixed-price paid pilot", "One sprint, written scope and price before we start."),
                ("NDA & non-circumvention", "Your clients stay yours. No direct contact, ever."),
                ("Unbranded delivery", "Updates, docs and handover notes under your brand."),
                ("Laravel & PHP", "Apps, features, integrations, fixes and upgrades."),
                ("React & Next.js", "Web apps, dashboards and fast marketing sites."),
                ("WordPress & landing pages", "Builds, redesigns and campaign pages."),
                ("Automation packs", "Follow-up, reviews and AI assistants for your clients."),
                ("Backups & rollback", "Staging-first changes that can be undone.")]
    who = [("Web & marketing agencies", "Overflow delivery without hiring ahead of demand."),
           ("Local SEO & GHL agencies", "Websites and follow-up systems for your local-business clients."),
           ("Product & SaaS teams", "Extra Laravel/React capacity for roadmap features.")]
    faqs = [("How does the paid pilot work?", "We agree one small, real piece of work with a fixed price and deadline. You review the code, communication and handover before any ongoing arrangement."),
            ("Will you contact our clients?", "No. We work under your brand, sign your NDA, and never approach your clients directly."),
            ("What do you charge?", "Pilot and project work is quoted fixed-price in writing. Out-of-scope tasks can be hourly from $" + P('hourly') + " an hour with a minimum block, agreed before we start."),
            ("Whose accounts and repositories do you use?", "Yours wherever possible: your GitHub, staging, hosting and project tools. Code and documentation are handed over in full."),
            ("How fast can you start?", "Pilots usually start within a few business days of scope agreement. Small fixes for existing partners often start the same or next business day.")]
    return service_page(ctx, p, "White-Label Development", "For agencies",
        "White-label development for agencies",
        "Laravel, React, WordPress, landing pages and automation fulfilment under your brand. NDA-friendly, no client contact, starting with a fixed-price paid pilot.",
        intro, included, who, faqs,
        ("Start with a paid pilot", "Fixed scope, fixed price, judged on real work before any ongoing commitment."),
        [("services/laravel-php-development/", "Laravel & PHP Development"), ("services/web-app-development/", "Web App Development"), ("work/", "Our work"), ("contact/", "Contact")],
        "White-label web development")

ABOUT_FAQ = [("What is Floruv?", "Floruv is a web design and lead-capture studio. We build the Booked-Job System for HVAC, plumbing, roofing and electrical businesses: conversion website, Google Business Profile, reviews, missed-call text-back and instant lead follow-up in one system. We also provide white-label Laravel, React and WordPress development for agencies."), ("Where is Floruv based?", "Our core team is based in Pakistan (GMT+5) and works remotely with clients in the United States, United Kingdom and Europe. You get one point of contact and weekly updates by email."), ("Who is Floruv for?", "High-ticket local service businesses that lose jobs to missed calls and slow follow-up, and agencies that need white-label development fulfilment under their own brand."), ("How much does Floruv cost?", "The Booked-Job System is Launch $645 setup plus $99/month, Growth $1,295 setup plus $297/month, and Scale $2,995 setup plus $497/month. Prices are quoted in writing before work starts, with no lock-in contract."), ("What proof does Floruv have?", "Our founder holds a 4.9 average rating from published client reviews, and has delivered 500+ projects across freelance and direct client work, two separate measures shown separately on this page. Real client reviews are shown on this page, and you can start with a free Lead Leak Audit before paying anything.")]
@page("about/", "About Floruv | Booked-Job System for Home Services",
      "Floruv builds the Booked-Job System for high-ticket local service businesses and provides white-label development for agencies in the US, UK and EU.", priority="0.6")
def about(ctx):
    hero, bc = page_hero(ctx, [("about/", "About")], "About Floruv", "Flow + revolution for local businesses",
        "Floruv combines two ideas: flow, meaning every lead moves smoothly from first call to booked job, and revolution, meaning a better way for local service businesses to win customers.", ctas=False)
    if has_photo("about"):
        ctx.og = "about"
    body = hero + f'''<section class="section" style="padding-top:1rem"><div class="container two-col"><div class="main prose">{photo_figure(ctx, "about", "photo about-photo")}
<h2>Who we are</h2>
<p><strong>Floruv is a web design and lead-capture studio for high-ticket local service businesses</strong> — HVAC, plumbing, roofing and electrical firms in the US, UK and EU. Our main offer is the <a href="../services/booked-job-system/">Booked-Job System</a>: Launch (from $645 setup plus $99/month) covers a conversion website or landing page, Google Business Profile foundation, missed-call text-back, instant lead follow-up and monthly care; Growth adds service and area pages, review requests, quote follow-up, an AI assistant and local SEO. We also provide white-label Laravel, React and WordPress development for agencies. Our core team is based in Pakistan (GMT+5) and works remotely with clients in dollar and euro markets.</p>
<p>Floruv is a remote-first web design studio founded by <strong>{CONFIG['founder']}</strong>, a full-stack web developer with extensive hands-on experience building custom websites and web platforms for clients around the world, from a legal careers platform in Morocco to a travel agency in Uruguay.</p>
<p>Floruv is founder-led: you deal directly with the person responsible for your project, with specialist collaborators brought in for design, automation and SEO work when a project needs them. That keeps communication short and accountability clear.</p>
<h2>How a project runs</h2>
<ol><li><strong>Audit first.</strong> We start by finding where leads are leaking, so the scope is based on evidence, not a sales script.</li>
<li><strong>Written quote.</strong> Fixed scope, fixed setup price and monthly plan, agreed before work starts. Tool or usage fees are billed at cost and agreed in advance.</li>
<li><strong>Build with weekly updates.</strong> You see progress every week and approve each stage before launch.</li>
<li><strong>Launch and monthly reporting.</strong> Calls, leads and bookings are reported in plain English every month. We do not promise rankings or lead volumes.</li></ol>
<h2>Who Floruv is for, and who it is not for</h2>
<p>We are a good fit for HVAC, plumbing, roofing, electrical and other high-ticket local service firms that lose work to missed calls and slow follow-up, and for agencies that need reliable white-label development. We are not the right fit if you want the cheapest possible brochure site or guaranteed rankings.</p>
<p>See <a href="../work/">examples of our work</a>, compare <a href="../pricing/">plans and pricing</a>, or start with the <a href="../free-website-audit/">free Lead Leak Audit</a>.</p>
<h2>What we believe</h2>
<ul><li><strong>Results over decoration.</strong> A beautiful website that doesn’t bring in customers isn’t doing its job.</li>
<li><strong>Clear prices.</strong> Written quotes, agreed up front, with no lock-in contracts.</li>
<li><strong>You own everything.</strong> Your website, domain and content always belong to you.</li>
<li><strong>Honest advice.</strong> If something won’t help your business, we’ll tell you.</li></ul>
<h2>How we work with clients in the US and UK</h2>
<p>We work remotely with businesses across time zones. Our core team is based in Pakistan (GMT+5), which means progress is usually ready for review when your working day starts. You get one point of contact, weekly updates by email, and calls whenever you need them.</p>
</div><aside class="side"><div class="card metal"><span class="icon-tile">{icon('globe')}</span><h3>Work with Floruv</h3><p>Tell us about your business and we’ll suggest the best next step, no pressure.</p>
<p style="margin-top:1.25rem"><a class="btn btn-primary" href="{ctx.u('contact/')}">Contact us</a></p></div></aside></div></section>
<section class="section section-soft"><div class="container"><div class="section-head center"><h2>Floruv, in short</h2></div>{faq_html(ABOUT_FAQ)}</div></section>
{stats_band(ctx)}
{team_html(ctx, "Meet the team", show_more=False)}
{reviews_html(ctx, 6)}
{cta_band(ctx)}'''
    return body, [bc, {"@type": "AboutPage", "name": "About Floruv", "url": abs_url("about/"), "mainEntity": {"@id": CONFIG["site_url"] + "/#organization"}}, faq_schema(ABOUT_FAQ)]

# ---------- FREE AUDIT
AUDIT_FAQ = [
    ("Is the Lead Leak Audit really free?", "Yes. There’s no cost and no obligation. We review your website, Google profile, reviews and lead follow-up, then send clear, practical recommendations."),
    ("What does the audit check?", "Missed-call and follow-up gaps, page speed, mobile experience, Google Business Profile, reviews, calls to action and how you compare to local competitors."),
    ("How long does it take?", "You’ll usually receive your audit by email within two business days."),
    ("Do you need access to my accounts?", "No. The audit uses your public website, Google profile and reviews. We never ask for passwords."),
    ("Will you try to sell me something?", f"The report stands on its own. If you want us to fix what we found, the Booked-Job System starts at ${P('starter')} setup plus ${P('care')}/month, quoted in writing. If not, keep the report."),
    ("I already have a website provider. Is this still useful?", "Yes. Many owners use the audit as a second opinion and hand the fixes to their current provider."),
]

@page("free-website-audit/", "Free Lead Leak Audit for Home Service Businesses | Floruv",
      "Free Lead Leak Audit for HVAC, plumbing, roofing and electrical firms: website, Google profile, reviews and lead follow-up checked by hand.", priority="0.9")
def audit(ctx):
    bc_html, bc = breadcrumbs(ctx, [("free-website-audit/", "Free Lead Leak Audit")])
    body = f'''<section class="page-hero"><div class="container">{bc_html}
<div class="hero-grid" style="margin-top:1.5rem">
<div class="hero-copy"><p class="eyebrow"><span class="dot"></span>Free · No obligation</p>
<h1 style="font-size:clamp(38px,5vw,66px);line-height:1.04;letter-spacing:-.045em;margin:1.25rem 0">Get a free Lead Leak Audit</h1>
<p class="lead">Find out where booked jobs are leaking. We’ll check your website, Google profile, reviews, missed calls and lead follow-up by hand, then send a short, honest report with the fixes that matter most.</p>
<ul class="contact-points">
<li>{icon('bolt')}<div><strong>Speed &amp; mobile</strong><br><span style="color:var(--body)">How fast your site loads and how it works on phones.</span></div></li>
<li>{icon('search')}<div><strong>Google visibility</strong><br><span style="color:var(--body)">Titles, structure, local signals and indexing.</span></div></li>
<li>{icon('phone')}<div><strong>Missed leads</strong><br><span style="color:var(--body)">Missed calls, slow replies, quote follow-up and how easy it is to book.</span></div></li>
</ul></div>
<div class="form-card metal" style="flex:1 1 440px;min-width:0"><h2 style="font-size:26px;margin-bottom:1.25rem">Request your free Lead Leak Audit</h2>{form_html(ctx, 'audit')}<p style="margin-top:1rem">4.9 average client rating · 500+ projects delivered (freelance and direct client work).</p></div>
</div></div></section>
<section class="section"><div class="container"><div class="section-head"><h2>What we check, by hand</h2></div>
<div class="grid g-3">
<div class="card"><h3>Missed calls &amp; follow-up</h3><p>What happens when nobody answers, and how fast a new lead hears back.</p></div>
<div class="card"><h3>Your website on a phone</h3><p>Speed, click-to-call, quote/booking path, and whether a visitor knows the next step.</p></div>
<div class="card"><h3>Google Business Profile</h3><p>Categories, services, photos, hours and whether you show up for “near me” searches.</p></div>
<div class="card"><h3>Reviews</h3><p>How many, how recent, and whether happy customers are being asked.</p></div>
<div class="card"><h3>Service &amp; area pages</h3><p>Whether Google can match you to the jobs and towns you actually want.</p></div>
<div class="card"><h3>Local competitors</h3><p>Who is taking the calls in your area and what they do that you don’t.</p></div>
</div></div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>What you receive</h2></div>
<p class="lead">A short written report by email within two business days: the leaks we found, in order of how much work each one is likely costing you, with the fix for each. No 40-page PDF, no jargon. If everything already looks strong, we’ll say so.</p>
<div class="section-head" style="margin-top:2.5rem"><h2>How it works</h2></div>
<ol class="ask-list">
<li><span class="num">01</span><p><strong>Tell us where to look</strong> — your website and the area you serve. Two minutes, no account access needed.</p></li>
<li><span class="num">02</span><p><strong>We check by hand</strong> — website, Google profile, reviews and follow-up, against local competitors.</p></li>
<li><span class="num">03</span><p><strong>You get the report</strong> — clear fixes you can do yourself, hand to your current provider, or ask us to build. No obligation either way.</p></li>
</ol>
<div class="section-head" style="margin-top:2.5rem"><h2>Who it’s for</h2></div>
<p class="lead">HVAC, plumbing, roofing and electrical firms — and other local service businesses — that get calls and quote requests but suspect some are slipping through. If you have no website yet, the audit covers your Google profile and reviews and tells you what to build first.</p>
<p style="margin-top:1.5rem">Want the fixes handled for you? See the <a href="{ctx.u('services/booked-job-system/')}">Booked-Job System</a> and our <a href="{ctx.u('pricing/')}">pricing</a>.</p>
</div></section>
<section class="section"><div class="container"><div class="section-head center"><h2>Audit questions</h2></div>{faq_html(AUDIT_FAQ)}</div></section>'''
    return body, [bc, faq_schema(AUDIT_FAQ)]

# ---------- CONTACT
CONTACT_FAQ = [
    ("How quickly will you reply?", "Usually within one business day, by email. Free Lead Leak Audits are delivered within two business days."),
    ("Do you work across time zones?", "Yes. Our core team is based in Pakistan (GMT+5) and works remotely with clients in the US, UK and EU, with weekly email updates and calls when you need them."),
    ("What should I include in my message?", "Your trade or agency type, the area you serve, your current website if you have one, and where you think leads are being lost."),
    ("Agencies: will you contact our end client?", "No. White-label work is delivered under your brand, NDA-friendly, with no contact with your end client. We start with a fixed-price paid pilot."),
    ("Is there any obligation to buy?", "None. The audit and first conversation are free, quotes are written and fixed, and monthly plans have no lock-in contract."),
]
@page("contact/", "Contact Floruv | Booked-Job System & White-Label Development",
      "Contact Floruv about the Booked-Job System for your home service business, or white-label development for your agency. We reply within one business day.", priority="0.7")
def contact(ctx):
    bc_html, bc = breadcrumbs(ctx, [("contact/", "Contact")])
    body = f'''<section class="page-hero"><div class="container">{bc_html}
<div class="hero-grid" style="margin-top:1.5rem;align-items:flex-start">
<div class="hero-copy"><p class="eyebrow"><span class="dot"></span>Contact</p>
<h1 style="font-size:clamp(38px,5vw,66px);line-height:1.04;letter-spacing:-.045em;margin:1.25rem 0">Let’s talk about booking more jobs</h1>
<p class="lead">Tell us a little about your business and what you need. We’ll reply with honest advice and, if it’s a fit, a clear written quote.</p>
<ul class="contact-points">
<li>{icon('mail')}<div><strong>Email</strong><br><a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a></div></li>
<li>{icon('clock')}<div><strong>Response time</strong><br><span style="color:var(--body)">Usually within one business day.</span></div></li>
<li>{icon('globe')}<div><strong>Who we work with</strong><br><span style="color:var(--body)">Home service businesses and agencies in the US, UK and EU. Founder-led studio based in Pakistan (GMT+5).</span></div></li>
<li>{icon('check')}<div><strong>Proof, plainly</strong><br><span style="color:var(--body)">4.9 average rating from published client reviews. 500+ projects delivered across freelance and direct client work.</span></div></li>
</ul></div>
<div class="form-card" style="flex:1 1 440px;min-width:0;border:1.5px solid var(--line);background:#fff"><h2 style="font-size:26px;margin-bottom:1.25rem">Send us a message</h2>{form_html(ctx, 'contact')}</div>
</div></div></section>
<section class="section"><div class="container"><div class="section-head"><h2>Two ways to start</h2></div>
<div class="grid g-3">
<div class="card"><h3>Home service business</h3><p>Start with the free Lead Leak Audit, delivered within two business days, with no obligation.</p><p style="margin-top:1rem"><a class="btn btn-ghost" href="{ctx.u('free-website-audit/')}">Get the free audit</a></p></div>
<div class="card"><h3>Agency partner</h3><p>Start with a fixed-price paid pilot under your brand. NDA-friendly, and we never contact your end client.</p><p style="margin-top:1rem"><a class="btn btn-ghost" href="{ctx.u('services/white-label-development/')}">White-label development</a></p></div>
<div class="card"><h3>Not sure yet?</h3><p>Use the form and tell us what is not working. We will reply with honest advice on the best next step.</p><p style="margin-top:1rem"><a class="btn btn-ghost" href="{ctx.u('pricing/')}">See pricing first</a></p></div>
</div></div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>What happens after you message us</h2></div>
<ol class="ask-list">
<li><span class="num">01</span><p><strong>We reply within one business day</strong>, usually with a few focused questions about your services, area and current follow-up.</p></li>
<li><span class="num">02</span><p><strong>You get a clear recommendation</strong>, with a written fixed quote if it is a fit. No hourly billing surprises.</p></li>
<li><span class="num">03</span><p><strong>You decide, no pressure.</strong> Your website, domain and accounts always stay yours.</p></li>
</ol>
<div class="section-head" style="margin-top:2.5rem"><h2>Contact questions</h2></div>
{faq_html(CONTACT_FAQ)}
</div></section>'''
    return body, [bc, {"@type": "ContactPage", "name": "Contact Floruv", "url": abs_url("contact/")}, faq_schema(CONTACT_FAQ)]

# ---------- THANK YOU / LEGAL / 404
@page("thank-you/", "Thank You | Floruv", "Thanks for contacting Floruv. We’ll be in touch soon.", noindex=True)
def thanks(ctx):
    body = f'''<section class="section"><div class="container" style="max-width:760px;text-align:center">
<p class="eyebrow"><span class="dot"></span>Message received</p>
<h1 style="font-size:clamp(36px,5vw,60px);margin:1.25rem 0">Thank you, we’ll be in touch soon.</h1>
<p class="lead" style="margin:0 auto 2rem">We usually reply within one business day. In the meantime, take a look at our work or services.</p>
<div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="{ctx.u('work/')}">See our work</a><a class="btn btn-ghost" href="{ctx.u('')}">Back to home</a></div>
</div></section>'''
    return body, []

def legal(ctx, path, name, html):
    bc_html, bc = breadcrumbs(ctx, [(path, name)])
    body = f'''<section class="page-hero"><div class="container">{bc_html}<h1>{name}</h1><p class="lead">Last updated: 1 January 2027</p></div></section>
<section class="section" style="padding-top:0"><div class="container prose">{html}</div></section>'''
    return body, [bc]

@page("privacy-policy/", "Privacy Policy | Floruv", "How Floruv collects, uses and protects personal information submitted through this website.", priority="0.3")
def privacy(ctx):
    return legal(ctx, "privacy-policy/", "Privacy Policy", f'''
<p>This privacy policy explains how Floruv (“we”, “us”) handles personal information when you visit this website or contact us.</p>
<h2>Information we collect</h2>
<p>When you submit a form on this website, we collect the details you provide, such as your name, email address, website URL, business type and message. We use this only to reply to your enquiry and to provide the services you request.</p>
<h2>How forms are processed</h2>
<p>Our forms are delivered to our inbox by Web3Forms (web3forms.com), a third-party form service. Your submission passes through their service so it can be emailed to us.</p>
<h2>Chat assistant</h2>
<p>The chat assistant on this website answers questions from our own website content in your browser. It does not set cookies and the conversation is not stored by us unless you choose to leave your name and email, in which case those details and the chat transcript are emailed to us through Web3Forms so we can reply.</p>
<h2>Cookies and analytics</h2>
<p>This website does not use advertising cookies. If we add analytics in the future, we will update this policy to describe it.</p>
<h2>How long we keep information</h2>
<p>We keep enquiry emails for as long as needed to respond and manage our relationship with you, and delete them on request.</p>
<h2>Your rights</h2>
<p>You can ask us to access, correct or delete the personal information we hold about you by emailing <a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a>.</p>
<h2>Contact</h2><p>Questions about this policy? Email <a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a>.</p>''')

@page("terms/", "Terms of Service | Floruv", "The terms that apply when you use the Floruv website, request a quote or buy web design, SEO and care plan services.", priority="0.3")
def terms(ctx):
    return legal(ctx, "terms/", "Terms of Service", f'''
<p>These terms apply to your use of this website. Specific projects are governed by the written quote or agreement we send you.</p>
<h2>Website content</h2><p>Content on this website is provided for general information. Prices shown are starting prices in USD; your final price is confirmed in a written quote.</p>
<h2>Projects and payments</h2><p>Project scope, timelines, payment terms and deliverables are set out in each quote. Website projects are typically paid 50% upfront and 50% before launch. Monthly services are billed monthly and can be cancelled at any time.</p>
<h2>Ownership</h2><p>Once a website project is paid in full, the website design and content we create for you belong to you. Third-party tools and licences remain subject to their own terms.</p>
<h2>Limitation of liability</h2><p>We take care to keep this website accurate, but we can’t guarantee it is always error-free or available. We are not liable for indirect losses arising from the use of this website.</p>
<h2>Contact</h2><p>Questions about these terms? Email <a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a>.</p>''')

@page("404.html", "Page Not Found | Floruv", "The page you’re looking for doesn’t exist.", noindex=True)
def notfound(ctx):
    body = f'''<section class="section"><div class="container" style="max-width:760px;text-align:center">
<p class="eyebrow"><span class="dot"></span>404</p>
<h1 style="font-size:clamp(36px,5vw,60px);margin:1.25rem 0">This page took a wrong turn.</h1>
<p class="lead" style="margin:0 auto 2rem">The page you’re looking for doesn’t exist or has moved.</p>
<div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="{ctx.u('')}">Back to home</a><a class="btn btn-ghost" href="{ctx.u('services/')}">Our services</a></div>
</div></section>'''
    return body, []

import hashlib
CSS_VER = hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "assets", "css", "styles.css"), "rb").read()).hexdigest()[:8]
CHAT_VER = hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "assets", "js", "chatbot.js"), "rb").read()).hexdigest()[:8]

ANIM_JS = r'''(function(){
var d=document,root=d.documentElement,reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,fine=window.matchMedia&&matchMedia('(hover: hover) and (pointer: fine)').matches;
root.classList.add('anim');if(reduce)root.classList.add('rm');
/* scroll reveal with stagger */
var sel='.section-head,.card,.steps li,.work-card,.fix,.price-card,.promises li,.ask-list li,.page-list li,.faq details,.table-wrap,.cta-band,.guide-links,.work-stats li,.calc-form,.calc-result,.author-box,.toc,.post-photo,.about-photo,.checklist li,.chip-search,.mistake';
var narrow=innerWidth<=700,els=[].slice.call(d.querySelectorAll(sel)).filter(function(e){return !e.closest('.site-header,.site-footer,.hero')&&!e.parentElement.closest('.card,.faq,.calc-form')&&!(narrow&&e.parentElement.classList.contains('m-scroll'))});
if(narrow)[].push.apply(els,d.querySelectorAll('.m-scroll'));
var seen=new Map();els.forEach(function(e){var p=e.parentElement,i=seen.get(p)||0;seen.set(p,i+1);e.style.setProperty('--rd',Math.min(i,6)*70+'ms');e.classList.add('rv');});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){var t=x.target;t.classList.add('in');io.unobserve(t);setTimeout(function(){t.classList.remove('rv','in');t.style.removeProperty('--rd');},900+(parseInt(t.style.getPropertyValue('--rd'))||0));}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
els.forEach(function(e){io.observe(e)});}else{els.forEach(function(e){e.classList.add('in')})}
/* rotating headline word */
var hl=d.querySelector('.hero h1 .hl');if(hl){var words=['more customers.','more calls.','more bookings.','more reviews.'],wi=0;hl.setAttribute('aria-live','off');var h1=hl.parentElement,fit=function(){h1.style.minHeight='';var cur=hl.textContent,mx=0;words.forEach(function(w){hl.textContent=w;mx=Math.max(mx,h1.offsetHeight);});hl.textContent=cur;h1.style.minHeight=mx+'px';};fit();addEventListener('resize',fit);
setInterval(function(){hl.classList.add('out');setTimeout(function(){wi=(wi+1)%words.length;hl.textContent=words[wi];hl.classList.remove('out');},380);},3200);}
/* pointer effects (desktop only) */
if(fine&&!reduce){d.querySelectorAll('.card,.work-card,.price-card,.promises li,.steps li,.calc-result').forEach(function(c){c.classList.add('spot');
c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect();c.style.setProperty('--mx',(e.clientX-r.left)+'px');c.style.setProperty('--my',(e.clientY-r.top)+'px');});});
var hv=d.querySelector('.hero-visual');if(hv){var hg=hv.parentElement;hg.addEventListener('pointermove',function(e){var r=hv.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
hv.style.transform='perspective(1200px) rotateY('+(x*6).toFixed(2)+'deg) rotateX('+(-y*6).toFixed(2)+'deg)';});hg.addEventListener('pointerleave',function(){hv.style.transform='';});}
d.querySelectorAll('.btn-primary').forEach(function(b){b.addEventListener('pointermove',function(e){var r=b.getBoundingClientRect();b.style.setProperty('--bx',(e.clientX-r.left-r.width/2)*.12+'px');b.style.setProperty('--by',(e.clientY-r.top-r.height/2)*.2+'px');});
b.addEventListener('pointerleave',function(){b.style.setProperty('--bx','0px');b.style.setProperty('--by','0px');});});}
/* reading progress on guides */
var bar=d.querySelector('.read-progress'),post=d.querySelector('.post-layout');if(bar&&post){var up=function(){var r=post.getBoundingClientRect(),h=r.height-innerHeight*.6,p=Math.min(1,Math.max(0,-r.top/h));bar.style.transform='scaleX('+p+')';};addEventListener('scroll',up,{passive:true});up();}
})();
'''

# ---------------------------------------------------------------- TRUST (real numbers from the Fiverr profile, Dec 2026)
FIVERR_URL = "https://www.fiverr.com/s/P44E56L"
STATS = [("4.9", "/5", "average rating from client reviews"), ("500", "+", "projects delivered"),
         ("2", " business days", "free audit turnaround"), ("1", " business day", "typical reply time")]

# Verbatim client reviews from Fiverr (trimmed only where Fiverr cuts the text). Clients shown by country to keep their privacy.
REVIEWS = [
    dict(c="Uruguay", r=5, gig="Full stack web app",
         t="The quality of your work is outstanding; you are a true professional, a rare find. You are very attentive, friendly, and always ready to help resolve any detail, no matter how small. Without a doubt, I would hire you again a thousand times!"),
    dict(c="United States", r=5, gig="Bug fixes",
         t="Understood my issues. Responded quickly and kept me updated on every step. Got to work right away and delivered on time. Explained to me the issues in layman terms and willing to help with future issues. Would definitely recommend and will use again!"),
    dict(c="United Kingdom", r=5, gig="PHP project",
         t="Great experience working with shoaib for my PHP project. Code was clean, delivered on time, and communication was smooth throughout. Fixed a couple of extra bugs too without any hassle. Highly recommended for anyone needing solid PHP work!"),
    dict(c="United States", r=5, gig="Custom website, repeat client",
         t="Working on our second project together was another excellent experience. The quality of work was impressive, communication was smooth, and everything was completed efficiently. Their skills, professionalism, and positive approach make them a reliable choice for development projects."),
    dict(c="Spain", r=4.3, gig="Custom website",
         t="Very communicative, attentive to feedback, and always willing to make adjustments as the website evolved. I especially appreciated how flexible and patient he was with revisions, and how well he understood the design and functionality we were aiming for."),
    dict(c="Australia", r=5, gig="Custom website",
         t="Very professional, patient and easy to work with. They explained everything clearly and provided excellent support throughout the process. Highly recommended."),
    dict(c="United Kingdom", r=5, gig="Custom add-on",
         t="What a great experience I’ve had working with Shoaibahmad! We created a new complex add-on for my website, and it works and looks even better than I expected."),
    dict(c="Germany", r=5, gig="Custom website",
         t="I had an excellent experience working with this freelancer and can confidently say that the collaboration exceeded my expectations in every possible way. From the very beginning, the freelancer demonstrated a high level of professionalism, clear communication, and a strong understanding of the project."),
    dict(c="United States", r=5, gig="Custom website, repeat client",
         t="Super fast and professional! They quickly fixed a tricky issue on my website that I couldn’t figure out myself. Great communication, clear updates, and the work was done perfectly. Highly recommend!"),
]

# Team. Only members with live=True appear on the live site (docs/). Drafts show in the local preview only,
# so nobody invented is ever presented to clients. To publish a member: replace name/role/bio/photo, set live=True.
TEAM = [
    dict(name="Shoaib Ahmad", role="Founder & Lead Developer", initials="SA", live=True, photo="shoaib.webp",
         bio="Full-stack developer building custom websites, web apps and platforms for freelance and direct clients. Leads every project personally.",
         skills=["Laravel", "React", "Next.js", "AI integrations"]),
    dict(name="Ayesha Malik", role="UI/UX Designer", initials="AM", live=False, photo=None,
         bio="Designs clean, conversion-focused layouts and brand systems for websites and apps.", skills=["Figma", "UI design", "Branding"]),
    dict(name="Hamza Raza", role="Frontend Developer", initials="HR", live=False, photo=None,
         bio="Builds fast, accessible interfaces in React and Next.js.", skills=["React", "Next.js", "Tailwind"]),
    dict(name="Bilal Ahmed", role="AI Automation Specialist", initials="BA", live=False, photo=None,
         bio="Connects tools and AI models so busy owners get hours back every week.", skills=["n8n", "Zapier", "OpenAI API"]),
    dict(name="Sara Iqbal", role="SEO & Content Specialist", initials="SI", live=False, photo=None,
         bio="Plans pages, writes clear copy and grows local search visibility.", skills=["Local SEO", "Copywriting", "Analytics"]),
]

COUNTRY_CODES = {'Uruguay': 'UY', 'United States': 'US', 'United Kingdom': 'GB', 'Spain': 'ES', 'Australia': 'AU', 'Germany': 'DE'}

def stars(r):
    n = int(round(r))
    return "★" * n + "☆" * (5 - n)

def stats_band(ctx):
    items = "".join(f'<li><strong><span>{a}</span><em>{b}</em></strong><small>{c}</small></li>' for a, b, c in STATS)
    return f'''<section class="stats-band" aria-label="Floruv in numbers"><div class="container">
<ul class="stats-list">{items}</ul>
<p class="stats-src">{icon('check')}Client rating from published client reviews. Project count covers freelance and direct client work.</p>
</div></section>'''

def reviews_html(ctx, limit=9):
    cards = []
    for rv in REVIEWS[:limit]:
        cards.append(f'''<figure class="review"><div class="review-top"><span class="review-stars" aria-label="{rv['r']} out of 5 stars">{stars(rv['r'])}</span><span class="review-score">{rv['r']}</span></div>
<blockquote><p>“{rv['t']}”</p></blockquote>
<figcaption><span class="review-av" aria-hidden="true">“</span><span><strong>Client from {rv['c']}</strong><small>{rv['gig']}</small></span></figcaption></figure>''')
    return f'''<section class="section reviews-sec" id="reviews"><div class="container">
<div class="section-head"><h2>What clients say</h2><p>Real words from clients we have worked with, shown by country to protect their privacy.</p></div>
<div class="rating-strip"><span class="big">4.9</span><span><span class="review-stars">★★★★★</span><small>4.9 average rating from client reviews</small></span></div>
<div class="review-grid m-scroll">{"".join(cards)}</div>
</div></section>'''

def team_members(ctx):
    return [m for m in TEAM if m["live"] or ctx.preview]

def team_html(ctx, heading="The people behind Floruv", sub="A small team of developers, designers and specialists. You always talk to the people doing the work.", show_more=True):
    members = team_members(ctx)
    def card(m):
        av = f'<img src="{ctx.a("img/team/" + m["photo"])}" alt="{m["name"]}" width="160" height="160" loading="lazy">' if m.get("photo") else f'<span>{m["initials"]}</span>'
        draft = '' if m["live"] else '<span class="draft-tag">Draft: preview only</span>'
        tags = "".join(f"<li>{t}</li>" for t in m["skills"])
        return f'''<article class="team-card{" draft" if not m["live"] else ""}">{draft}<div class="team-av">{av}</div><h3>{m["name"]}</h3><p class="team-role">{m["role"]}</p><p>{m["bio"]}</p><ul class="team-tags">{tags}</ul></article>'''
    if len(members) == 1:
        m = members[0]
        more_btn = f'<p style="margin-top:1.5rem"><a class="btn btn-primary" href="{ctx.u("about/")}">More about Floruv {icon("arrow")}</a></p>' if show_more else ''
        return f'''<section class="section"><div class="container"><div class="founder metal">
<div class="team-av big">{f'<img src="{ctx.a("img/team/" + m["photo"])}" alt="{m["name"]}, founder of Floruv" width="640" height="640" loading="lazy">' if m.get("photo") else '<span>' + m["initials"] + '</span>'}</div>
<div><p class="eyebrow eyebrow-dark"><span class="dot"></span>Founder-led</p><h2>Hi, I’m {m["name"].split()[0]}.</h2>
<p>I founded Floruv after 500+ projects as a full-stack developer for clients across freelance and direct engagements. I still lead every project personally, so you get senior attention from the first call to launch day.</p>
<ul class="team-tags dark">{"".join(f"<li>{t}</li>" for t in m["skills"])}</ul>
{more_btn}</div></div></div></section>'''
    return f'''<section class="section" id="team"><div class="container"><div class="section-head"><h2>{heading}</h2><p>{sub}</p></div>
<div class="team-grid m-scroll">{"".join(card(m) for m in members)}</div></div></section>'''

def ai_section(ctx):
    facts = [("44%", "of calls to businesses go unanswered", "Invoca, 70M calls, via JustCall (2026)", "https://justcall.io/blog/missed-call-statistics.html"),
             ("3%", "of businesses reply to a new lead within 5 minutes", "NP Digital survey (2026)", "https://neilpatel.com/marketing-stats/response-time-new-leads/"),
             ("14%", "of small businesses have AI built into their core operations, though 76% use it", "Goldman Sachs 10,000 Small Businesses (2026)", "https://www.goldmansachs.com/community-impact/10000-small-businesses-voices/insights/ai-presents-a-major-opportunity-for-small-businesses")]
    cards = "".join(f'<li><strong>{a}</strong><p>{b}</p><a href="{u}" rel="noopener" target="_blank">{c}</a></li>' for a, b, c, u in facts)
    return f'''<section class="section ai-sec"><div class="container ai-grid">
<div><p class="eyebrow"><span class="dot"></span>The missed-lead problem</p><h2>Every unanswered lead is a job for a competitor</h2>
<p class="lead">Most small businesses lose leads in the gap between “someone asked” and “someone answered”. We close that gap with an AI assistant on your site and automations that follow up in seconds.</p>
<div class="btn-row" style="margin-top:1.5rem"><a class="btn btn-primary" href="{ctx.u('services/booked-job-system/')}">See the Booked-Job System {icon('arrow')}</a><a class="btn btn-ghost" href="{ctx.u('free-website-audit/')}">Free Lead Leak Audit</a></div></div>
<ul class="ai-facts">{cards}</ul>
</div></section>'''

# ---------------------------------------------------------------- SHARED v3 BLOCKS (research-driven)
def A(key):
    return CONFIG["addons"][key]

def promises_html(ctx):
    items = [("shield", "You own everything", "Your website, domain, content and logins are yours. No hostage clauses."),
             ("check", "A clear quote, in writing", "Scope and price agreed before any work starts, to fit your budget."),
             ("refresh", "No long-term contracts", "Projects are one-time. Monthly plans cancel anytime."),
             ("bolt", "30 days of free fixes", "If anything breaks after launch, we fix it, free for 30 days."),
             ("clock", "Replies within one business day", "One point of contact, weekly updates, no chasing.")]
    lis = "".join(f'<li><span class="p-icon">{icon(i)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, t, d in items)
    return f'''<section class="section" aria-labelledby="promises-h"><div class="container"><div class="section-head"><h2 id="promises-h">Our promises</h2>
<p>The things owners tell us went wrong with their last web designer, so we put them in writing.</p></div><ul class="promises m-scroll">{lis}</ul></div></section>'''

def addons_html(ctx):
    rows = [("Extra page (above 10)", f"${A('extra_page')} / page"), ("We write your copy", f"${A('copy_page')} / page"),
            ("Simple logo design", f"${A('logo')}"), ("Booking or appointment integration", f"${A('booking')}"),
            ("Online booking / ordering links", f"${A('ordering')}"), ("Blog setup + first article", f"${A('blog')}"),
            ("Second language", f"${A('multilingual')}"), ("Full Google Business Profile setup", f"${A('gbp_setup')} (foundation included in Launch; free with Growth & Scale)")]
    trs = "".join(f"<tr><td>{n}</td><td>{p}</td></tr>" for n, p in rows)
    return f'''<section class="section section-soft"><div class="container two-col"><div class="main">
<h2 class="h2">Add-ons, priced up front</h2><p class="lead" style="margin:.75rem 0 1.5rem">Most quotes hide these until the invoice. Here they are.</p>
<div class="table-wrap"><table class="compare-table"><thead><tr><th scope="col">Add-on</th><th scope="col">Price (USD)</th></tr></thead><tbody>{trs}</tbody></table></div></div>
<aside class="side"><div class="card"><h3>Not included in any quote</h3><p>Your domain name (about $10-$20 a year) and paid third-party apps you choose, such as a booking system subscription. We’ll tell you about every one before you commit.</p></div></aside></div></section>'''

def compare_html(ctx):
    return f'''<section class="section"><div class="container"><div class="section-head"><h2>How Floruv compares</h2>
<p>The four ways small businesses usually get a website, and what each really costs you.</p></div>
<div class="table-wrap"><table class="compare-table compare-wide">
<thead><tr><th scope="col"></th><th scope="col">DIY builder</th><th scope="col">Freelancer</th><th scope="col">Large agency</th><th scope="col" class="hl-col">Floruv</th></tr></thead>
<tbody>
<tr><th scope="row">Typical cost to build</th><td>Monthly plan + your time</td><td>$500-$5,000+</td><td>$5,000-$15,000+</td><td class="hl-col">From ${P('starter')}</td></tr>
<tr><th scope="row">Who builds it</th><td>You</td><td>One person</td><td>A team you rarely speak to</td><td class="hl-col">A small team, one contact</td></tr>
<tr><th scope="row">Typical timeline</th><td>Several weekends</td><td>2-6 weeks</td><td>Often 6-16 weeks</td><td class="hl-col">2-4 weeks</td></tr>
<tr><th scope="row">Local SEO structure</th><td>Up to you</td><td>Varies</td><td>Usually, at extra cost</td><td class="hl-col">From Growth</td></tr>
<tr><th scope="row">You own the site</th><td>Platform-locked</td><td>Usually</td><td>Sometimes</td><td class="hl-col">Always</td></tr>
<tr><th scope="row">After launch</th><td>You maintain it</td><td>Depends on availability</td><td>Retainers</td><td class="hl-col">30 days free fixes, then monthly care plan</td></tr>
</tbody></table></div>
<p class="note">Freelancer and agency cost ranges from <a href="https://wpengine.com/blog/how-much-does-a-small-business-website-cost-in-2026/" rel="noopener" target="_blank">WP Engine’s 2026 cost guide</a>. Read our full breakdown: <a href="{ctx.u('blog/small-business-website-cost/')}">How much does a small business website cost?</a></p>
</div></section>'''

def post_by_slug(slug):
    return next(b for b in BLOG_POSTS if b["slug"] == slug)

def guide_links(ctx, slugs, title="Helpful guides"):
    items = "".join(f'<li><a href="{ctx.u("blog/" + s + "/")}">{post_by_slug(s)["title"]}</a></li>' for s in slugs)
    return f'<div class="guide-links"><h2>{title}</h2><ul>{items}</ul></div>'

BLOG_COVER = {"small-business-website-cost": ("chart", "Cost guide", "2026 prices"),
              "website-vs-google-business-profile": ("pin", "Website vs", "Google profile"),
              "website-not-getting-leads": ("bolt", "12 fixes", "for more leads"),
              "speed-to-lead-missed-call-text-back-contractors": ("bolt", "Speed to lead", "missed-call text-back"),
              "missed-lead-problem-home-service-companies": ("phone", "The missed-lead", "problem, explained"),
              "white-label-web-development-for-agencies": ("layers", "White-label", "development guide"),
              "missed-call-text-back-cost-home-service": ("chart", "Text-back cost", "guide")}

BLOG_PHOTO = {"speed-to-lead-missed-call-text-back-contractors": "guide-speed-to-lead-missed-call-text-back-contractors", "missed-lead-problem-home-service-companies": "guide-missed-lead-problem-home-service-companies", "white-label-web-development-for-agencies": "guide-white-label-web-development-for-agencies", "white-label-web-development-cost-agencies": "guide-white-label-web-development-cost-agencies", "ai-chatbot-for-hvac-companies": "guide-ai-chatbot-for-hvac-companies", "ai-chatbot-vs-live-chat-vs-receptionist": "guide-ai-chatbot-vs-live-chat-vs-receptionist", "missed-call-text-back-cost-home-service": "guide-missed-call-text-back-cost-home-service", "hvac-website-design-guide": "guide-hvac-website-design"}
INDUSTRY_PHOTO = {"plumbing-website-design": "plumber-hvac-website-design"}

def blog_cover(ctx, slug):
    cover_map = BLOG_PHOTO
    if slug in cover_map:
        return photo_figure(ctx, cover_map[slug], "thumb", sizes="(max-width: 700px) 90vw, 33vw")
    if has_photo(slug):
        return photo_figure(ctx, slug, "thumb", sizes="(max-width: 700px) 90vw, 33vw")
    ic, a, b = BLOG_COVER.get(slug, ("layers", "Guide", ""))
    return (f'<div class="thumb cover" aria-hidden="true"><span class="cover-ic">{icon(ic)}</span>'
            f'<span class="cover-t"><strong>{a}</strong><em>{b}</em></span><span class="cover-logo">floruv guides</span></div>')

def blog_cards(ctx, exclude=None, scroll=True):
    out = []
    for b in BLOG_POSTS:
        if b["slug"] == exclude:
            continue
        out.append(f'''<article class="card post-card has-thumb">{blog_cover(ctx, b["slug"])}<span class="tag">{b["category"]} · {b["read_min"]} min read</span>
<h3><a href="{ctx.u("blog/" + b["slug"] + "/")}">{b["title"]}</a></h3><p>{b["excerpt"]}</p>
<a class="card-link" href="{ctx.u("blog/" + b["slug"] + "/")}" aria-label="Read: {b["title"]}">Read the guide {icon('arrow')}</a></article>''')
    return f'<div class="grid g-3{" m-scroll" if scroll else ""}">{"".join(out)}</div>'

# ---------- service page extras
def _custom_extra(ctx):
    return f'''<section class="section"><div class="container"><div class="section-head"><h2>Custom website or template?</h2>
<p>Templates are fine for testing an idea. If your business depends on local leads, here’s why owners switch to custom.</p></div>
<div class="table-wrap"><table class="compare-table"><thead><tr><th scope="col"></th><th scope="col">Template / builder site</th><th scope="col" class="hl-col">Floruv custom site</th></tr></thead><tbody>
<tr><th scope="row">Design</th><td>Shared with thousands of sites</td><td class="hl-col">Built around your services and customers</td></tr>
<tr><th scope="row">Speed on mobile</th><td>Often slowed by heavy builders and apps</td><td class="hl-col">Lightweight, hand-written code</td></tr>
<tr><th scope="row">Service & area pages</th><td>You plan and write them yourself</td><td class="hl-col">Planned for the searches you want to win</td></tr>
<tr><th scope="row">Accessibility</th><td>Varies by template</td><td class="hl-col">Readable contrast, labels and keyboard-friendly</td></tr>
<tr><th scope="row">Ownership</th><td>Tied to the platform</td><td class="hl-col">Yours. Move hosting anytime</td></tr>
</tbody></table></div></div></section>'''

def _redesign_extra(ctx):
    steps = ["Crawl and record every existing URL, title and ranking page", "Audit speed, mobile usability, SEO and conversions", "Keep the content that ranks; rewrite what doesn’t convert",
             "Design and build the new site on a private staging link", "Map every old URL to its new home with 301 redirects", "Test forms, tracking, speed and every device before launch",
             "Launch, resubmit the sitemap and request indexing in Search Console", "Monitor rankings and fix anything that slips for 30 days"]
    lis = "".join(f'<li><span class="num">{i + 1:02d}</span><p>{s}</p></li>' for i, s in enumerate(steps))
    return f'''<section class="section"><div class="container"><div class="section-head"><h2>Our SEO-safe redesign checklist</h2>
<p>The steps that protect the rankings you’ve already earned. Most cheap redesigns skip them.</p></div><ol class="ask-list ask-8 m-scroll">{lis}</ol></div></section>'''

def _seo_extra(ctx):
    return f'''<section class="section"><div class="container two-col"><div class="main prose">
<h2>Ready for AI search, too</h2>
<p>More customers now ask ChatGPT or Google’s AI features to recommend a local business. These tools lean on the same foundations as local SEO: accurate, consistent business details, reviews, and clear pages that plainly explain what you do and where.</p>
<p>Your own website matters here. In BrightLocal’s study of AI local search results, business websites were 42% of all the citations AI tools used (<a href="https://www.brightlocal.com/research/local-ai-visibility-study/" rel="noopener" target="_blank">BrightLocal</a>). Our local SEO work keeps your details consistent everywhere and structures your service pages so they’re easy for both Google and AI tools to understand.</p>
<h2>Your first 90 days</h2>
<ul><li><strong>Month 1:</strong> audit, keyword research, Google Business Profile clean-up, fix technical issues.</li>
<li><strong>Month 2:</strong> service and area pages, citations, review request system.</li>
<li><strong>Month 3:</strong> content improvements, rank tracking and your first full report.</li></ul></div>
<aside class="side"><div class="card"><h3>Read first</h3><p>Not sure whether you need a website, a Google profile or both?</p><p style="margin-top:1rem"><a href="{ctx.u('blog/website-vs-google-business-profile/')}">Website vs Google Business Profile →</a></p></div></aside></div></section>'''

def _care_extra(ctx):
    return f'''<section class="section"><div class="container"><div class="section-head"><h2>Care plan vs doing it yourself</h2>
<p>You can maintain a website yourself. Here’s what that actually involves.</p></div>
<div class="table-wrap"><table class="compare-table"><thead><tr><th scope="col">Task</th><th scope="col">On your own</th><th scope="col" class="hl-col">With a Floruv care plan</th></tr></thead><tbody>
<tr><th scope="row">Software & security updates</th><td>Check and update regularly, fix anything they break</td><td class="hl-col">Done and tested for you</td></tr>
<tr><th scope="row">Backups</th><td>Set up, store off-site, test restores</td><td class="hl-col">Daily, off-site, restore on request</td></tr>
<tr><th scope="row">Downtime</th><td>Find out when a customer tells you</td><td class="hl-col">Monitored, so we’re alerted first</td></tr>
<tr><th scope="row">Small edits</th><td>Learn the editor or pay per change</td><td class="hl-col">Included every month</td></tr>
<tr><th scope="row">Cost</th><td>Your time + emergency fixes</td><td class="hl-col">From ${P('care')}/month, cancel anytime</td></tr>
</tbody></table></div></div></section>'''

SERVICE_EXTRA = {
    "services/white-label-development/": dict(guides=["white-label-web-development-for-agencies", "white-label-web-development-cost-agencies"]),
    "services/booked-job-system/": dict(guides=["missed-lead-problem-home-service-companies", "missed-call-text-back-cost-home-service"]),
    "services/ai-chatbots/": dict(guides=["ai-chatbot-vs-live-chat-vs-receptionist", "ai-chatbot-for-hvac-companies", "missed-lead-problem-home-service-companies"]),
    "services/missed-call-text-back/": dict(guides=["missed-call-text-back-cost-home-service", "speed-to-lead-missed-call-text-back-contractors"]),
    "services/custom-website-design/": dict(html=_custom_extra, faqs=[
        ("What platform do you build on?", "We hand-code lightweight websites, or build on WordPress when you need to edit lots of content yourself. We recommend what fits your business, not what’s easiest for us."),
        ("Can you build my website if I don’t have a logo?", f"Yes. We can design a simple, professional logo as an add-on (${A('logo')}), or work with the one you have."),
        ("Is the website accessible?", "We design with readable contrast, proper headings, labelled forms and keyboard-friendly navigation, following WCAG 2.2 guidance.")]),
    "services/website-redesign/": dict(html=_redesign_extra, faqs=[
        ("How do I know if I need a redesign or just fixes?", "If the site is reasonably modern and fast, targeted fixes may be enough. If it’s slow, hard to update or more than five or six years old, a redesign is usually more cost-effective. A free audit will tell you."),
        ("Will my website be offline during the redesign?", "No. We build the new site on a private staging link and switch over in minutes once you approve it."),
        ("Can you redesign a website someone else built?", "Yes. Most of our redesigns are sites built by someone else, on WordPress, Wix, Squarespace or custom code.")],
        guides=["missed-lead-problem-home-service-companies", "small-business-website-cost"]),
    "services/local-seo/": dict(html=_seo_extra, faqs=[
        ("Does local SEO help with ChatGPT and Google AI results?", "Yes. AI tools rely on the same signals: accurate business details, reviews and clear service pages. So good local SEO improves your chances there too."),
        ("Do I need a website for local SEO?", "You can rank in Google Maps with a profile alone, but a website with service and area pages lets you compete for far more searches. See our guide: website vs Google Business Profile."),
        ("What reports will I get?", "A plain-English monthly report: what we did, where you rank for your main keywords, and calls, clicks and direction requests from your Google profile.")],
        guides=["website-vs-google-business-profile", "missed-lead-problem-home-service-companies"]),
    "services/website-maintenance/": dict(html=_care_extra, faqs=[
        ("What happens if my website gets hacked?", "With a care plan, we clean it up and restore a working backup. Regular updates and monitoring make it much less likely in the first place."),
        ("Do unused edit hours roll over?", "Small edit time is per month and doesn’t roll over, which keeps the plan price low. Bigger changes are quoted separately up front."),
        ("Can I upgrade or downgrade my plan?", "Yes, anytime. Plans are month to month.")],
        guides=["small-business-website-cost", "missed-lead-problem-home-service-companies"]),
}

# ---------- BLOG
@page("blog/", "Small Business Website & Local SEO Guides | Floruv",
      "Practical guides for local business owners: website costs, getting more leads, Google Business Profile and local SEO, written in plain English.", priority="0.7")
def blog_hub(ctx):
    hero, bc = page_hero(ctx, [("blog/", "Guides")], "Guides",
        "Guides for small business owners",
        "Straight answers about websites, local SEO and getting more customers online, written for owners, not marketers.", ctas=False, photo="guides-hub")
    body = hero + f'''<section class="section" style="padding-top:1rem"><div class="container">{blog_cards(ctx, scroll=False)}</div></section>{cta_band(ctx)}'''
    return body, [bc, {"@type": "Blog", "name": "Floruv Guides", "url": abs_url("blog/"), "publisher": {"@id": CONFIG["site_url"] + "/#organization"}}]

def author_box(ctx):
    return f'''<aside class="author-box" aria-label="About the author"><span class="author-mark"><img src="{ctx.a('img/team/shoaib.webp')}" alt="{CONFIG['founder']}" width="640" height="640" loading="lazy" style="width:100%;height:100%;object-fit:cover;border-radius:inherit"></span><div>
<p class="author-name">Written by {CONFIG['founder']}</p>
<p>Founder of Floruv and a full-stack web developer with extensive hands-on experience building custom websites and web platforms for clients around the world.</p>
<p><a href="{ctx.u('about/')}">About Floruv →</a></p></div></aside>'''

def blog_post(ctx, b):
    path = "blog/" + b["slug"] + "/"
    bc_html, bc = breadcrumbs(ctx, [("blog/", "Guides"), (path, b["title"])])
    faqs = [(q, fill(ctx, a)) for q, a in b["faqs"]]
    toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in b["toc"])
    sources = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{t}</a></li>' for t, u in b["sources"])
    rel_names = {"pricing/": "Pricing", "website-cost-calculator/": "Website cost calculator", "services/custom-website-design/": "Custom website design",
                 "services/local-seo/": "Local SEO", "free-website-audit/": "Free Lead Leak Audit", "services/website-redesign/": "Website redesign",
                 "services/booked-job-system/": "Booked-Job System", "services/missed-call-text-back/": "Missed-Call Text-Back", "services/white-label-development/": "White-Label Development",
                 "services/ai-chatbots/": "AI Chatbots", "industries/hvac-website-design/": "HVAC Website Design", "services/laravel-php-development/": "Laravel & PHP Development", "services/web-app-development/": "Web App Development", "contact/": "Contact"}
    rel = related(ctx, [(p, rel_names[p]) for p in b["related"]], "Related")
    _y, _m, _d = b["date"].split("-")
    date_h = f"{int(_d)} {['January','February','March','April','May','June','July','August','September','October','November','December'][int(_m)-1]} {_y}"
    if b["category"] == "Agency Partners":
        side_cta = f"""<div class="card metal" style="margin-top:1rem"><h3>Start with a paid pilot</h3><p>One fixed-price sprint under your brand, judged on real work.</p>
<p style="margin-top:1rem"><a class="btn btn-primary" href="{ctx.u('services/white-label-development/')}">White-label development</a></p></div>"""
        post_band = cta_band(ctx, title="Add fulfilment capacity without hiring.",
            text="White-label Laravel, React and WordPress delivery under your brand, NDA-friendly, starting with a fixed-price paid pilot.",
            btn="Start with a paid pilot", href="services/white-label-development/")
    else:
        side_cta = f"""<div class="card metal" style="margin-top:1rem"><h3>Free Lead Leak Audit</h3><p>Get a prioritised fix list for your own website.</p>
<p style="margin-top:1rem"><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Get my free Lead Leak Audit</a></p></div>"""
        post_band = cta_band(ctx)
    body = f'''<div class="read-progress" aria-hidden="true"></div><article class="post"><header class="page-hero post-hero"><div class="container">{bc_html}
<p class="eyebrow" style="margin-top:1.5rem"><span class="dot"></span>{b["category"]}</p>
<h1>{b["title"]}</h1><p class="lead">{b["desc"]}</p>
<p class="post-meta">By <a href="{ctx.u('about/')}">{CONFIG['founder']}</a> · Updated <time datetime="{b["date"]}">{date_h}</time> · {b["read_min"]} min read</p></div></header>
{photo_figure(ctx, BLOG_PHOTO.get(b["slug"], b["slug"]), "photo post-photo container", eager=True, sizes="(max-width: 1100px) 100vw, 1100px")}<div class="container two-col post-layout"><div class="main prose">{fill(ctx, b["body"])}
<h2 id="faq">Frequently asked questions</h2><div class="faq faq-left">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)}</div>
{f'<h2 id="sources">Sources</h2><ol class="sources">{sources}</ol>' if sources else ""}
{author_box(ctx)}{rel}</div>
<aside class="side"><nav class="card toc" aria-label="On this page"><h2>On this page</h2><ol>{toc}<li><a href="#faq">FAQs</a></li></ol></nav>
{side_cta}</aside></div></article>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>More guides</h2></div>{blog_cards(ctx, exclude=b["slug"])}</div></section>
{post_band}'''
    if has_photo(BLOG_PHOTO.get(b["slug"], b["slug"])):
        ctx.og = BLOG_PHOTO.get(b["slug"], b["slug"])
    posting = {"@type": "BlogPosting", "headline": b["title"], "description": b["desc"], "datePublished": b["date"], "dateModified": b["date"],
               "author": {"@type": "Person", "name": CONFIG["founder"], "url": abs_url("about/")},
               "publisher": {"@id": CONFIG["site_url"] + "/#organization"}, "mainEntityOfPage": abs_url(path),
               "image": abs_url("assets/img/photos/" + BLOG_PHOTO.get(b["slug"], b["slug"]) + ".webp") if (has_photo(b["slug"]) or b["slug"] in BLOG_PHOTO) else abs_url("assets/img/og-image.jpg"), "articleSection": b["category"], "inLanguage": "en"}
    return body, [bc, posting, faq_schema(faqs)]

for _b in BLOG_POSTS:
    page("blog/" + _b["slug"] + "/", _b["seo_title"], _b["desc"], priority="0.7")(lambda ctx, _b=_b: blog_post(ctx, _b))

# ---------- WEBSITE COST CALCULATOR
CALC_FAQ = [
    ("How accurate is this website cost estimate?", "It uses our real package and add-on prices, so it’s a close guide. Your final price is confirmed in writing after a short free consultation."),
    ("Why does the number of pages matter so much?", "Each page needs planning, writing, design and SEO work. More focused service and area pages also mean more searches you can rank for."),
    ("Is the estimate in US dollars?", "Yes. We work with clients in the US, UK and worldwide and invoice in USD; we’re happy to quote in GBP on request."),
    ("Do I have to give my email to see the price?", "No. The estimate appears instantly. Send it to us only if you want an exact quote."),
]

CALC_JS = r"""
(function(){
  var C = __CFG__;
  var f = document.getElementById('calc'); if(!f) return;
  var out = {price: document.getElementById('c-price'), range: document.getElementById('c-range'), monthly: document.getElementById('c-monthly'),
             pkg: document.getElementById('c-pkg'), list: document.getElementById('c-list'), pages: document.getElementById('c-pages-v'), cta: document.getElementById('c-cta')};
  function money(n){ return '$' + Math.round(n).toLocaleString('en-US'); }
  var shown = 0, raf = null;
  function tween(el, to){ var from = shown, t0 = null, rm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(rm || !from){ shown = to; el.textContent = money(to); return; } cancelAnimationFrame(raf);
    el.classList.remove('bump'); void el.offsetWidth; el.classList.add('bump');
    (function st(t){ if(!t0) t0 = t; var k = Math.min(1, (t - t0) / 450), e = 1 - Math.pow(1 - k, 3); shown = from + (to - from) * e; el.textContent = money(shown); if(k < 1) raf = requestAnimationFrame(st); else shown = to; })(performance.now()); }
  function calc(){
    var pages = parseInt(f.pages.value, 10); out.pages.textContent = pages;
    var lines = [], base, pkg;
    if(pages <= 5){ base = C.starter; pkg = 'Launch system'; }
    else if(pages <= 10){ base = C.growth; pkg = 'Growth system'; }
    else { base = C.growth + (pages - 10) * C.extra_page; pkg = 'Growth website + ' + (pages - 10) + ' extra pages'; }
    lines.push([pkg + ' (' + pages + ' pages)', base]);
    var total = base;
    function add(on, label, amt){ if(on){ lines.push([label, amt]); total += amt; } }
    add(f.copy.checked, 'We write your copy (' + pages + ' pages)', C.copy_page * pages);
    add(f.logo.checked, 'Simple logo design', C.logo);
    add(f.booking.checked, 'Booking / appointments', C.booking);
    add(f.ordering.checked, 'Menu + online ordering links', C.ordering);
    add(f.blog.checked, 'Blog setup + first article', C.blog);
    add(f.multi.checked, 'Second language', C.multilingual);
    if(f.gbp.checked){ if(pages > 5){ lines.push(['Full Google Business Profile setup (included in Growth)', 0]); } else { add(true, 'Full Google Business Profile setup', C.gbp_setup); } }
    var monthly = 0, mlines = [];
    if(f.care.checked){ var mrate = pages <= 5 ? C.care : C.seo; monthly += mrate; mlines.push('Monthly system plan ' + money(mrate) + '/mo'); }
    if(f.seo && f.seo.checked){ monthly += C.seo; mlines.push('Local SEO ' + money(C.seo) + '/mo'); }
    var high = Math.ceil(total * 1.15 / 10) * 10;
    tween(out.price, total);
    out.range.textContent = 'Typical quote: ' + money(total) + ' to ' + money(high) + ' one-time';
    out.monthly.textContent = monthly ? ('Plus ' + money(monthly) + '/month (' + mlines.join(' + ') + ')') : 'No monthly plan selected';
    out.pkg.textContent = pkg;
    out.list.innerHTML = '';
    lines.forEach(function(l){ var li = document.createElement('li'); var a = document.createElement('span'); a.textContent = l[0];
      var b = document.createElement('span'); b.textContent = l[1] ? money(l[1]) : 'Included'; li.appendChild(a); li.appendChild(b); out.list.appendChild(li); });
    var summary = pkg + ', ' + pages + ' pages, est. ' + money(total) + (monthly ? (' + ' + money(monthly) + '/mo') : '');
    out.cta.href = out.cta.getAttribute('data-base') + '?estimate=' + encodeURIComponent(summary);
  }
  f.addEventListener('input', calc); f.addEventListener('change', calc); calc();
})();
"""

@page("website-cost-calculator/", "Website Cost Calculator for Small Businesses | Floruv",
      "Free website cost calculator: estimate what your small business website will cost in seconds: pages, features, copywriting and monthly plans. No email needed.", priority="0.9")
def calculator(ctx):
    hero, bc = page_hero(ctx, [("website-cost-calculator/", "Website Cost Calculator")], "Free tool",
        "Website cost calculator",
        "Get an instant estimate for your small business website, based on our real, published prices. No email required.", ctas=False)
    cfg = {"starter": int(P("starter").replace(",", "")), "growth": int(P("growth").replace(",", "")), "care": int(P("care")), "seo": int(P("seo")), **CONFIG["addons"]}
    js = CALC_JS.replace("__CFG__", json.dumps(cfg))
    def chk(name, label, hint, checked=False):
        return f'<label class="c-opt"><input type="checkbox" name="{name}"{" checked" if checked else ""}><span><strong>{label}</strong><small>{hint}</small></span></label>'
    contact_base = ctx.u("contact/")
    body = hero + f'''<section class="section" style="padding-top:1rem"><div class="container"><div class="calc-wrap">
<form id="calc" class="calc-form card" onsubmit="return false" aria-label="Website cost calculator">
<fieldset><legend>1. How many pages do you need?</legend>
<label class="c-range"><span>Pages: <strong id="c-pages-v">6</strong></span><input type="range" name="pages" min="1" max="30" value="6" aria-describedby="pages-hint"></label>
<p id="pages-hint" class="form-note">Typical local business: home, 3-6 service pages, about, reviews, contact. Add one page per extra service or town.</p></fieldset>
<fieldset><legend>2. Content &amp; branding</legend>
{chk("copy", "Write the website copy for me", f"${A('copy_page')} per page, clear, search-friendly text")}
{chk("logo", "I need a logo", f"Simple professional logo: ${A('logo')}")}</fieldset>
<fieldset><legend>3. Features</legend>
{chk("booking", "Online booking or appointments", f"Connect your booking tool: ${A('booking')}")}
{chk("ordering", "Menu & online ordering links", f"For restaurants and cafés: ${A('ordering')}")}
{chk("blog", "Blog setup", f"With your first article: ${A('blog')}")}
{chk("multi", "Second language", f"Full site in two languages: ${A('multilingual')}")}
{chk("gbp", "Full Google Business Profile setup", f"GBP foundation is included in Launch; full setup ${A('gbp_setup')}, free with Growth & Scale", True)}</fieldset>
<fieldset><legend>4. After launch (monthly, optional)</legend>
{chk("care", "Monthly system plan", f"Care, monitoring, follow-up and reporting: Launch ${P('care')}/month, Growth ${P('seo')}/month", True)}</fieldset>
</form>
<aside class="calc-result metal" aria-live="polite"><p class="c-label">Your estimate</p><p class="c-price" id="c-price">$0</p>
<p class="c-range-text" id="c-range"></p><p class="c-monthly" id="c-monthly"></p>
<p class="c-label" style="margin-top:1.25rem">Recommended: <span id="c-pkg"></span></p><ul class="c-list" id="c-list"></ul>
<a class="btn btn-primary" id="c-cta" data-base="{contact_base}" href="{contact_base}">Get my exact quote {icon('arrow')}</a>
<p class="c-small">Estimates use our published prices in USD. Your price is confirmed in writing before work starts.</p></aside>
</div></div></section>
<section class="section section-soft"><div class="container two-col"><div class="main prose">
<h2>How we estimate website costs</h2>
<p>Most of the price of a small business website comes from three things: <strong>how many pages</strong> you need, <strong>who writes the content</strong>, and <strong>which features</strong> you add. This calculator uses the same package and add-on prices we publish on our <a href="{ctx.u('pricing/')}">pricing page</a>, so the number you see is close to the quote you’ll get.</p>
<h3>Pages</h3><p>Up to 5 pages fits the Launch system; 6-10 pages fits Growth, which also includes review requests, quote follow-up, an AI assistant and local SEO. Beyond 10, each extra page is ${A('extra_page')}.</p>
<h3>Content</h3><p>If you supply your own text and photos, there’s no extra charge. If you’d like us to write clear, search-friendly copy, it’s ${A('copy_page')} per page.</p>
<h3>Monthly costs</h3><p>Monthly plans cover care, monitoring, follow-up and reporting: Launch $99/month, Growth $297/month, Scale $497/month. Month to month, no long contracts.</p>
<p>Comparing quotes from other designers? Read <a href="{ctx.u('blog/small-business-website-cost/')}">how much a small business website really costs</a>.</p></div>
<aside class="side"><div class="card"><h3>Prefer to talk it through?</h3><p>Tell us about your business and we’ll recommend the right setup, no pressure.</p><p style="margin-top:1rem"><a class="btn btn-dark" href="{ctx.u('contact/')}">Contact us</a></p></div></aside></div></section>
<section class="section"><div class="container"><div class="section-head center"><h2>Calculator questions</h2></div>{faq_html(CALC_FAQ)}</div></section>
{cta_band(ctx)}
<script>{js}</script>'''
    app = {"@type": "WebApplication", "name": "Floruv Website Cost Calculator", "url": abs_url("website-cost-calculator/"), "applicationCategory": "BusinessApplication",
           "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "provider": {"@id": CONFIG["site_url"] + "/#organization"}}
    return body, [bc, app, faq_schema(CALC_FAQ)]


# ---------------------------------------------------------------- BUILD
def build(out_dir, preview):
    if os.path.exists(out_dir):
        shutil.rmtree(out_dir)
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(out_dir, "assets"))
    for pg in PAGES:
        path = pg["path"]
        ctx = Ctx(path, preview)
        body, schemas = pg["fn"](ctx)
        html = head(ctx, pg["title"], pg["desc"], schemas, noindex=pg["noindex"]) + header(ctx) + body + footer(ctx)
        if path == "404.html":
            fp = os.path.join(out_dir, "404.html")
        else:
            fp = os.path.join(out_dir, path, "index.html")
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "w", encoding="utf-8") as f:
            f.write(html)
    # redirects for retired URLs (static meta-refresh; GitHub Pages has no server redirects)
    for old, new in [("industries/plumber-hvac-website-design/", "industries/plumbing-website-design/")]:
        fp = os.path.join(out_dir, old, "index.html")
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, "w", encoding="utf-8").write(
            '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<title>Plumbing Website Design | Floruv</title><link rel="canonical" href="{abs_url(new)}">'
            f'<meta http-equiv="refresh" content="0; url={abs_url(new)}"><meta name="robots" content="noindex">'
            f'</head><body><p>This page has moved to <a href="{abs_url(new)}">plumbing website design</a>.</p></body></html>')
    # sitemap
    urls = [pg for pg in PAGES if not pg["noindex"]]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for pg in urls:
        sm.append(f'  <url><loc>{abs_url(pg["path"])}</loc><lastmod>{CONFIG["updated"]}</lastmod><priority>{pg["priority"]}</priority></url>')
    sm.append("</urlset>")
    open(os.path.join(out_dir, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    open(os.path.join(out_dir, "robots.txt"), "w").write(
        "User-agent: *\nAllow: /\nDisallow: /thank-you/\n\n"
        "# AI assistants and search crawlers are welcome to read and cite this site\n"
        + "".join(f"User-agent: {bot}\nAllow: /\nDisallow: /thank-you/\n\n" for bot in
                  ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-Web", "PerplexityBot", "Google-Extended", "Applebot-Extended", "CCBot", "Bingbot"])
        + f"Sitemap: {CONFIG['site_url']}/sitemap.xml\n")
    open(os.path.join(out_dir, "llms.txt"), "w").write(LLMS_TXT)
    manifest = {"name": "Floruv", "short_name": "Floruv", "start_url": "/", "display": "standalone",
                "background_color": "#FFFFFF", "theme_color": "#0A0A0B",
                "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                          {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}
    open(os.path.join(out_dir, "site.webmanifest"), "w").write(json.dumps(manifest, indent=2))
    open(os.path.join(out_dir, ".nojekyll"), "w").write("")
    if not preview:
        # GitHub Pages custom domain (docs/ is the publishing source)
        open(os.path.join(out_dir, "CNAME"), "w").write(CONFIG["site_url"].split("://",1)[1].strip("/") + "\n")
        # Google Search Console verification (do not remove)
        open(os.path.join(out_dir, "googlee51b4c3627ba9503.html"), "w").write("google-site-verification: googlee51b4c3627ba9503.html")
    print(f"built {len(PAGES)} pages -> {out_dir}")

if __name__ == "__main__":
    # docs/ = the live website (GitHub Pages serves this folder)
    build(os.path.join(ROOT, "docs"), preview=False)
    # optional: python3 build.py --preview  -> preview/ with index.html links for opening files locally
    if "--preview" in sys.argv:
        build(os.path.join(ROOT, "preview"), preview=True)
