#!/usr/bin/env python3
"""Floruv static site generator.

Edit CONFIG below (domain, email, prices), then run:  python3 build.py
Output: docs/ (the live site, clean URLs). Add --preview to also build preview/ (index.html links, for opening files locally).
"""
import json, os, shutil, sys

# ---------------------------------------------------------------- CONFIG
CONFIG = {
    "site_url": "https://floruv.com",          # change to your real domain (no trailing slash)
    "name": "Floruv",
    "email": "floruvdigital@gmail.com",
    "founder": "Shoaib Ahmad",
    "updated": "2026-11-16",
    "prices": {                                  # starting prices shown on the site (USD)
        "starter": "499",
        "growth": "999",
        "care": "79",
        "seo": "249",
    },
    "same_as": [],                               # add LinkedIn / Facebook URLs when ready
}
FORM_ACTION = "https://formsubmit.co/" + CONFIG["email"]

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
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
}

def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'

# ---------------------------------------------------------------- SITE MAP
SERVICES = [
    ("services/custom-website-design/", "Custom Website Design", "monitor",
     "Mobile-first websites built from scratch to turn visitors into calls, bookings and quote requests."),
    ("services/website-redesign/", "Website Redesign", "refresh",
     "Turn an outdated, slow website into a fast, modern one — without losing your Google rankings."),
    ("services/local-seo/", "Local SEO", "pin",
     "Google Business Profile, local pages and review strategy so nearby customers find you first."),
    ("services/website-maintenance/", "Website Care Plans", "shield",
     "Hosting, updates, backups, security and small edits — handled every month for one flat fee."),
]
INDUSTRIES = [
    ("industries/contractor-website-design/", "Contractors & Home Services", "hammer"),
    ("industries/dental-website-design/", "Dentists", "tooth"),
    ("industries/restaurant-website-design/", "Restaurants & Cafés", "utensils"),
    ("industries/law-firm-website-design/", "Law Firms", "scale"),
]
NAV = [("services/", "Services"), ("industries/", "Industries"), ("work/", "Work"), ("pricing/", "Pricing"), ("about/", "About"), ("contact/", "Contact")]

# ---------------------------------------------------------------- HELPERS
class Ctx:
    def __init__(self, path, preview):
        self.path = path            # e.g. "services/local-seo/" or "" for home
        self.preview = preview
        self.depth = path.count("/") if path not in ("", "404.html") else 0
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

def cta_band(ctx, title="Find out what your website is costing you.",
             text="Get a free, honest audit of your current website — speed, mobile, Google visibility and conversions — with clear next steps.",
             btn="Get my free audit"):
    return f'''<section class="section" aria-label="Get started"><div class="container">
<div class="cta-band metal"><div><h2>{title}</h2><p>{text}</p></div>
<div class="cta-actions"><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">{btn} {icon('arrow')}</a>
<a class="btn btn-light" href="{ctx.u('contact/')}">Talk to us</a></div><span class="ring" aria-hidden="true"></span></div>
</div></section>'''

def service_cards(ctx, exclude=None, variant=True):
    styles = ["metal", "violet", "", ""]
    out = []
    i = 0
    for path, name, ic, desc in SERVICES:
        if path == exclude:
            continue
        st = styles[i] if variant else ""
        out.append(f'''<article class="card service-card {st}"><div><span class="icon-tile">{icon(ic)}</span>
<h3><a href="{ctx.u(path)}" style="color:inherit;text-decoration:none">{name}</a></h3><p>{desc}</p></div>
<a class="card-link" href="{ctx.u(path)}" aria-label="Learn more about {name}">Learn more {icon('arrow')}</a></article>''')
        i += 1
    cls = "g-4" if len(out) == 4 else "g-3"
    return f'<div class="grid {cls}">{"".join(out)}</div>'

def industry_chips(ctx):
    return "".join(f'<a class="chip" href="{ctx.u(p)}">{n}</a>' for p, n, _ in INDUSTRIES)

def page_hero(ctx, trail, eyebrow, h1, lead, ctas=True):
    bc, bc_schema = breadcrumbs(ctx, trail)
    btns = ""
    if ctas:
        btns = f'''<div class="btn-row"><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Get a free website audit {icon('arrow')}</a>
<a class="btn btn-ghost" href="{ctx.u('pricing/')}">See pricing</a></div>'''
    html = f'''<section class="page-hero"><div class="container">{bc}
<p class="eyebrow" style="margin-top:1.5rem"><span class="dot"></span>{eyebrow}</p>
<h1>{h1}</h1><p class="lead">{lead}</p>{btns}</div></section>'''
    return html, bc_schema

def related(ctx, links, title="Related services"):
    items = "".join(f'<a class="chip" href="{ctx.u(p)}">{n}</a>' for p, n in links)
    return f'<div style="margin-top:2.5rem"><h2 style="font-size:22px;letter-spacing:-.02em;margin-bottom:1rem">{title}</h2><div style="display:flex;flex-wrap:wrap;gap:.6rem">{items}</div></div>'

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
        "description": "Floruv is a web design studio building fast, SEO-ready websites, local SEO and website care plans for small and local businesses in the United States and United Kingdom.",
        "founder": {"@type": "Person", "name": CONFIG["founder"]},
        "areaServed": [{"@type": "Country", "name": "United States"}, {"@type": "Country", "name": "United Kingdom"}],
        "knowsAbout": ["Web design", "Website redesign", "Local SEO", "Website maintenance", "Small business websites"],
        "priceRange": "$$",
        **({"sameAs": CONFIG["same_as"]} if CONFIG["same_as"] else {}),
    }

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
<meta property="og:image" content="{abs_url('assets/img/og-image.jpg')}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Floruv — websites that win you more customers">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{abs_url('assets/img/og-image.jpg')}">
<link rel="icon" href="{ctx.a('img/favicon.ico')}" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{ctx.a('img/favicon-32.png')}">
<link rel="icon" type="image/png" sizes="16x16" href="{ctx.a('img/favicon-16.png')}">
<link rel="apple-touch-icon" href="{ctx.a('img/apple-touch-icon.png')}">
<link rel="manifest" href="{ctx.u('site.webmanifest')}">
<link rel="preload" href="{ctx.a('fonts/plus-jakarta-sans-var.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ctx.a('css/styles.css')}">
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
    links.append(f'<li class="mobile-cta"><a class="btn btn-primary" href="{ctx.u("free-website-audit/")}">Free website audit</a></li>')
    return f'''<header class="site-header" id="top"><div class="container nav">
<a class="brand" href="{ctx.u('')}" aria-label="Floruv home"><img src="{ctx.a('img/floruv-logo.png')}" alt="Floruv" width="600" height="129"></a>
<nav aria-label="Main"><ul class="nav-links" id="nav-links">{"".join(links)}</ul></nav>
<div class="nav-cta"><a class="btn btn-dark btn-sm" href="{ctx.u('free-website-audit/')}">Free website audit</a>
<button class="menu-btn" type="button" aria-controls="nav-links" aria-expanded="false" aria-label="Open menu">{icon('menu')}</button></div>
</div></header>
<main id="main">
'''

def footer(ctx):
    svc = "".join(f'<li><a href="{ctx.u(p)}">{n}</a></li>' for p, n, _, _ in SERVICES)
    ind = "".join(f'<li><a href="{ctx.u(p)}">{n}</a></li>' for p, n, _ in INDUSTRIES)
    return f'''</main>
<footer class="site-footer"><div class="container"><div class="footer-box metal">
<div class="footer-grid">
<div class="footer-brand"><a href="{ctx.u('')}" aria-label="Floruv home"><img src="{ctx.a('img/floruv-logo-white.png')}" alt="Floruv" width="600" height="129"></a>
<p>Web design, local SEO and website care for small businesses in the US and UK.</p>
<p style="margin-top:1rem"><a href="mailto:{CONFIG['email']}" style="color:#fff">{CONFIG['email']}</a></p></div>
<div class="footer-col"><h2>Services</h2><ul>{svc}</ul></div>
<div class="footer-col"><h2>Industries</h2><ul>{ind}</ul></div>
<div class="footer-col"><h2>Company</h2><ul>
<li><a href="{ctx.u('work/')}">Our work</a></li><li><a href="{ctx.u('pricing/')}">Pricing</a></li>
<li><a href="{ctx.u('about/')}">About Floruv</a></li><li><a href="{ctx.u('free-website-audit/')}">Free website audit</a></li>
<li><a href="{ctx.u('contact/')}">Contact</a></li></ul></div>
</div>
<div class="footer-bottom"><span>© 2026 Floruv. All rights reserved.</span>
<span><a href="{ctx.u('privacy-policy/')}">Privacy policy</a> · <a href="{ctx.u('terms/')}">Terms</a></span></div>
</div></div></footer>
<script>
(function(){{var h=document.querySelector('.site-header'),b=document.querySelector('.menu-btn');
if(b){{b.addEventListener('click',function(){{var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');b.setAttribute('aria-label',o?'Close menu':'Open menu');}});}}
var f=function(){{h.classList.toggle('scrolled',window.scrollY>8);}};window.addEventListener('scroll',f,{{passive:true}});f();
document.querySelectorAll('form[data-next]').forEach(function(fm){{var n=fm.querySelector('input[name="_next"]');if(n){{n.value=new URL(fm.getAttribute('data-next'),location.href).href;}}}});
}})();
</script>
</body>
</html>
'''

def form_html(ctx, kind):
    subject = "New free website audit request — Floruv" if kind == "audit" else "New enquiry — Floruv website"
    url_req = " required" if kind == "audit" else ""
    msg_label = "Anything we should know? (optional)" if kind == "audit" else "How can we help?"
    msg_req = "" if kind == "audit" else " required"
    btn = "Get my free audit" if kind == "audit" else "Send message"
    return f'''<form class="form" action="{FORM_ACTION}" method="POST" data-next="{ctx.u('thank-you/')}">
<input type="hidden" name="_subject" value="{subject}">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="">
<input type="hidden" name="form_type" value="{kind}">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="row"><label>Your name<input type="text" name="name" autocomplete="name" required></label>
<label>Email address<input type="email" name="email" autocomplete="email" required></label></div>
<div class="row"><label>Website URL{"" if url_req else " (if you have one)"}<input type="url" name="website" placeholder="https://yourbusiness.com" inputmode="url"{url_req}></label>
<label>Type of business<select name="business_type">
<option value="">Select one</option><option>Contractor / home services</option><option>Dentist / clinic</option>
<option>Restaurant / café</option><option>Law firm</option><option>Salon / spa</option><option>Other</option></select></label></div>
<label>{msg_label}<textarea name="message"{msg_req}></textarea></label>
<button class="btn btn-primary" type="submit">{btn} {icon('arrow')}</button>
<p class="form-note">We reply by email, usually within one business day. No spam, ever.</p>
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
    ("How much does a small business website cost?",
     f"Our fixed-price website packages start at ${P('starter')} for a focused site of up to 5 pages, and ${P('growth')} for a larger site with local SEO set up. You get a full quote before any work starts."),
    ("How long does it take to build a website?",
     "Most small business websites go live in 2 to 4 weeks, depending on the number of pages and how quickly content and approvals come in."),
    ("Do you work with businesses outside the US and UK?",
     "Yes. Most of our clients are local businesses in the US and UK, but we work with businesses anywhere that serve customers online."),
    ("Will my website show up on Google?",
     "Every site we build is technically SEO-ready: fast loading, mobile-first, clean structure, page titles, schema markup and a sitemap. For stronger local rankings we also offer a dedicated Local SEO service."),
    ("What happens after my website launches?",
     f"You own your website. If you want us to keep it updated, secure and backed up, our care plans start at ${P('care')} per month — or you can manage it yourself."),
]

@page("", "Small Business Web Design & Local SEO | Floruv",
      "Floruv designs fast, modern websites for small and local businesses in the US & UK. Fixed-price web design, local SEO and care plans. Get a free website audit.",
      priority="1.0")
def home(ctx):
    svc_links = "".join(f'<a class="chip" href="{ctx.u(p)}">{n}</a>' for p, n, _, _ in SERVICES)
    body = f'''
<section class="hero"><div class="container hero-grid">
<div class="hero-copy">
<p class="eyebrow"><span class="dot"></span>Web design studio for local businesses · US &amp; UK</p>
<h1>Small business web design that wins you <span class="hl">more customers.</span></h1>
<p class="lead">Floruv builds fast, mobile-first websites for contractors, dentists, restaurants and service businesses — then helps you get found on Google and keeps everything running.</p>
<div class="btn-row"><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Get my free website audit {icon('arrow')}</a>
<a class="btn btn-ghost" href="{ctx.u('work/')}">See our work</a></div>
<ul class="trust"><li>{icon('check')}Fixed-price packages</li><li>{icon('check')}You own your website</li><li>{icon('check')}4.5+ years building custom websites</li></ul>
</div>
<div class="hero-visual metal" role="img" aria-label="Example of a modern small business website built by Floruv">
<div class="mock"><div class="mock-top"><span>Bright Smile Dental</span><span class="mock-pill">Book now</span></div>
<div class="mock-hero">Gentle dental care for the whole family.</div>
<div class="mock-row"><span></span><span></span><span></span></div></div>
<div class="toast"><span class="tick">{icon('check')}</span>New booking request received<small>Example</small></div>
</div>
</div></section>

<section class="strip" aria-label="Industries we build websites for"><div class="container"><span>Websites for:</span>{industry_chips(ctx)}<a class="chip" href="{ctx.u('industries/')}">All industries</a></div></section>

<section class="section" id="services"><div class="container">
<div class="section-head"><h2>Web design services for small businesses</h2>
<p>One team for your whole online presence — design, development, local SEO and ongoing care — with one point of contact and one clear price.</p></div>
{service_cards(ctx)}
</div></section>

<section class="section section-soft"><div class="container">
<div class="section-head"><h2>Is your website quietly losing you customers?</h2>
<p>Most local business websites lose leads for the same four reasons. We fix all of them.</p></div>
<div class="grid g-2">
<div class="fix"><span class="num">01</span><div><h3>It’s slow on phones</h3><p>Most local searches happen on mobile. If your site takes too long to load, people hit back and call a competitor. We build lightweight sites that load fast on any connection.</p></div></div>
<div class="fix"><span class="num">02</span><div><h3>Nobody can find it on Google</h3><p>Without proper page titles, service pages, schema and a Google Business Profile, you don’t show up for “near me” searches. Our sites are SEO-ready from day one.</p></div></div>
<div class="fix"><span class="num">03</span><div><h3>Visitors don’t know what to do</h3><p>No clear phone button, no quote form, no booking link. We design every page around one goal: getting the customer to call, book or request a quote.</p></div></div>
<div class="fix"><span class="num">04</span><div><h3>It looks outdated</h3><p>An old design makes a great business look small. A modern, trustworthy website helps you win better jobs and charge what you’re worth.</p></div></div>
</div></div></section>

<section class="section"><div class="container">
<div class="section-head"><h2>From free audit to launch in four steps</h2><p>A simple, transparent process with weekly updates — so you always know where your project stands.</p></div>
<ol class="steps">
<li><span class="n">01</span><h3>Free audit</h3><p>We review your current website and competitors and show you exactly what’s holding you back.</p></li>
<li><span class="n">02</span><h3>Plan &amp; fixed quote</h3><p>You get a clear scope, timeline and one fixed price. No hourly billing, no surprise invoices.</p></li>
<li><span class="n">03</span><h3>Design &amp; build</h3><p>We design, write and build your site, sharing progress every week. You approve each stage.</p></li>
<li class="metal"><span class="n">04</span><h3>Launch &amp; grow</h3><p>We launch, connect Google tools, and keep improving your site with an optional care plan.</p></li>
</ol></div></section>

<section class="section section-soft"><div class="container">
<div class="section-head"><h2>Recent work</h2><p>Custom platforms and websites built for clients worldwide, plus web tools we build and run ourselves.</p></div>
<div class="grid g-3">
{work_cards(ctx, limit=3)}
</div>
<p style="margin-top:2rem"><a class="btn btn-ghost" href="{ctx.u('work/')}">View all work {icon('arrow')}</a></p>
</div></section>

<section class="section"><div class="container">
<div class="section-head"><h2>Simple, fixed pricing</h2><p>Know the full cost before we start. Every package includes mobile-first design, on-page SEO and a launch checklist.</p></div>
{pricing_cards(ctx, compact=True)}
</div></section>

<section class="section section-soft"><div class="container">
<div class="section-head"><h2>Frequently asked questions</h2><p>Quick answers about cost, timelines and how we work. Still curious? <a href="{ctx.u('contact/')}">Send us a message.</a></p></div>
{faq_html(HOME_FAQ)}
<div style="margin-top:2.5rem;display:flex;flex-wrap:wrap;gap:.6rem">{svc_links}</div>
</div></section>
{cta_band(ctx)}
'''
    return body, [faq_schema(HOME_FAQ)]

# ---------- shared cards
WORK = [
    ("Legal careers platform", "Platform · PHP / MySQL", "linear-gradient(135deg,#2B1066 0%,#0A0A0B 70%)",
     "A full job and recruiting platform for the legal sector in Morocco — employer dashboards, candidate profiles, job alerts and an admin panel, built and extended over several phases.", None),
    ("Travel agency website rebuild", "Rebuild · Laravel", "linear-gradient(135deg,#1F1F23 0%,#3A1B8C 100%)",
     "A slow, hard-to-manage WordPress site rebuilt in Laravel for a travel agency in Uruguay — faster pages, cleaner structure and easier content updates.", None),
    ("PagePulsar", "Our product · Website checkup tool", "linear-gradient(135deg,#0A0A0B 0%,#7322FC 140%)",
     "A free website checkup tool for local businesses — restaurants, dentists, contractors — that scores a site and explains what to fix.", "https://pagepulsar.online"),
    ("ProjectCostKit", "Our product · Calculators", "linear-gradient(135deg,#36363C 0%,#0A0A0B 70%)",
     "Home improvement cost calculators and guides for homeowners and home service businesses in the US and UK.", "https://projectcostkit.com"),
]

def work_cards(ctx, limit=None):
    out = []
    for title, tag, bg, desc, link in WORK[:limit] if limit else WORK:
        visit = f'<p style="margin-top:1rem"><a href="{link}" rel="noopener" target="_blank">Visit {title} ↗</a></p>' if link else ""
        out.append(f'''<article class="work-card"><div class="work-visual" style="background:{bg}"><p class="label">{title}<small>{tag.split(" · ")[0]}</small></p></div>
<div class="work-body"><span class="tag">{tag}</span><h3>{title}</h3><p>{desc}</p>{visit}</div></article>''')
    return "".join(out)

def pricing_cards(ctx, compact=False):
    def li(items):
        return "<ul>" + "".join(f"<li>{icon('check')}{t}</li>" for t in items) + "</ul>"
    starter = ["Up to 5 pages", "Custom, mobile-first design", "Contact & quote forms", "On-page SEO setup", "Google Analytics & Search Console"]
    growth = ["Up to 10 pages", "Everything in Starter", "Service & location pages", "Google Business Profile setup", "Schema markup & speed optimisation"]
    care = ["Hosting & SSL management", "Updates, backups & security", "Uptime monitoring", "Up to 1 hour of edits per month", "Monthly report"]
    seo = ["Google Business Profile management", "Local pages & citations", "Review strategy", "Rank tracking", "Monthly report"]
    cards = f'''<article class="card price-card"><p class="plan">Starter website</p><p class="price">${P('starter')}<small> one-time</small></p>
<p>For new businesses and simple sites that need to look professional fast.</p>{li(starter)}
<a class="btn btn-ghost" href="{ctx.u('contact/')}">Get started</a></article>
<article class="card price-card metal"><span class="badge">Most popular</span><p class="plan">Growth website</p><p class="price">${P('growth')}<small> one-time</small></p>
<p>For established local businesses that want to rank and win more leads.</p>{li(growth)}
<a class="btn btn-primary" href="{ctx.u('contact/')}">Get started</a></article>
<article class="card price-card"><p class="plan">Website care plan</p><p class="price">${P('care')}<small> /month</small></p>
<p>Keep your site fast, secure and up to date — without lifting a finger.</p>{li(care)}
<a class="btn btn-ghost" href="{ctx.u('services/website-maintenance/')}">See care plans</a></article>'''
    if not compact:
        cards += f'''<article class="card price-card"><p class="plan">Local SEO</p><p class="price">${P('seo')}<small> /month</small></p>
<p>Ongoing work to climb Google Maps and local search results.</p>{li(seo)}
<a class="btn btn-ghost" href="{ctx.u('services/local-seo/')}">See Local SEO</a></article>'''
    cls = "g-4" if not compact else "g-3"
    return f'<div class="grid {cls}">{cards}</div><p class="form-note" style="margin-top:1.25rem">Prices in USD and shown as starting prices. Your exact fixed quote depends on page count, features and content.</p>'

# ---------- SERVICES HUB
@page("services/", "Web Design & SEO Services for Small Businesses | Floruv",
      "Custom website design, website redesign, local SEO and monthly website care plans for small and local businesses in the US and UK. Fixed prices, one team.", priority="0.9")
def services_hub(ctx):
    hero, bc = page_hero(ctx, [("services/", "Services")], "Services",
        "Web design and SEO services for small businesses",
        "Everything a local business needs online, from one team: a website that converts, visibility on Google, and ongoing care so it keeps working.")
    body = hero + f'''<section class="section" style="padding-top:1rem"><div class="container">{service_cards(ctx)}</div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>Built for local service businesses</h2>
<p>We specialise in businesses that win customers locally — where a phone call or booking is the goal.</p></div>
<div style="display:flex;flex-wrap:wrap;gap:.6rem">{industry_chips(ctx)}</div></div></section>
{cta_band(ctx)}'''
    return body, [bc]

# ---------- SERVICE PAGES
def service_page(ctx, path, name, eyebrow, h1, lead, intro_html, included, who, faqs, price_line, related_links, service_type):
    hero, bc = page_hero(ctx, [("services/", "Services"), (path, name)], eyebrow, h1, lead)
    body = hero + f'''
<section class="section" style="padding-top:1rem"><div class="container two-col">
<div class="main prose">{intro_html}</div>
<aside class="side"><div class="card metal"><span class="icon-tile">{icon('bolt')}</span><h3>{price_line[0]}</h3><p>{price_line[1]}</p>
<p style="margin-top:1.25rem"><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Get a free audit</a></p></div></aside>
</div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>What’s included</h2><p>Everything you need, nothing you don’t. Each item is part of the fixed price.</p></div>
{checklist(included)}</div></section>
<section class="section"><div class="container"><div class="section-head"><h2>Who it’s for</h2></div>
<div class="grid g-3">{"".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in who)}</div>
{related(ctx, related_links)}</div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>{name}: frequently asked questions</h2></div>{faq_html(faqs)}</div></section>
{cta_band(ctx)}'''
    svc = {"@type": "Service", "name": name, "serviceType": service_type, "provider": {"@id": CONFIG["site_url"] + "/#organization"},
           "areaServed": [{"@type": "Country", "name": "United States"}, {"@type": "Country", "name": "United Kingdom"}],
           "url": abs_url(path)}
    return body, [bc, svc, faq_schema(faqs)]

@page("services/custom-website-design/", "Custom Website Design for Small Businesses | Floruv",
      f"Custom, mobile-first website design for small businesses — built from scratch to bring in calls and bookings. Fixed prices from ${CONFIG['prices']['starter']}. Free audit.", priority="0.9")
def svc_custom(ctx):
    p = "services/custom-website-design/"
    intro = f'''<h2>A website built around getting you customers</h2>
<p>Templates make every business look the same. A <strong>custom website design</strong> is planned around your services, your area and the way your customers decide — so the right visitor finds the right page and takes action.</p>
<p>We design and build every site from scratch with clean, lightweight code. No bloated page builders, no stack of plugins slowing you down. The result is a website that loads fast on phones, looks established, and is easy for Google to understand.</p>
<h2>How we design small business websites</h2>
<ul><li><strong>Conversion first.</strong> Click-to-call buttons, quote and booking forms, and clear next steps on every page.</li>
<li><strong>Mobile first.</strong> Designed for the phone screen first, then scaled up for desktop.</li>
<li><strong>SEO-ready structure.</strong> One page per service, proper headings, titles, meta descriptions, schema markup and an XML sitemap.</li>
<li><strong>Trust built in.</strong> Reviews, credentials, guarantees and real photos placed where they help people decide.</li></ul>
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
    faqs = [("How much does a custom website cost?", f"Our custom website packages start at ${P('starter')} for up to 5 pages and ${P('growth')} for up to 10 pages with local SEO setup. You get a fixed quote after a free consultation."),
            ("How long does a custom website take?", "Most small business websites launch in 2 to 4 weeks. Larger sites with more pages or features can take longer."),
            ("Do I own my website?", "Yes. Once the project is paid, the website, design and content are yours. We never lock you into a contract."),
            ("Can you write the content for my website?", "Yes. We help write clear, search-friendly copy for your services. You review and approve everything before launch."),
            ("Will I be able to update the website myself?", "Yes. We can set up simple editing for text and images, or you can send changes to us through a care plan.")]
    return service_page(ctx, p, "Custom Website Design", "Custom website design",
        "Custom website design for small businesses",
        "Fast, mobile-first websites designed from scratch to turn local searches into calls, bookings and quote requests.",
        intro, included, who, faqs,
        (f"From ${P('starter')}", "Fixed price, agreed before we start. Most sites launch in 2–4 weeks."),
        [("services/website-redesign/", "Website Redesign"), ("services/local-seo/", "Local SEO"), ("services/website-maintenance/", "Website Care Plans"), ("pricing/", "Pricing")],
        "Web design")

@page("services/website-redesign/", "Website Redesign Services for Small Businesses | Floruv",
      "Website redesign services that turn outdated, slow small business websites into fast, modern sites — while protecting your Google rankings. Free website audit.", priority="0.9")
def svc_redesign(ctx):
    p = "services/website-redesign/"
    intro = f'''<h2>When is it time to redesign your website?</h2>
<p>If your website looks dated, loads slowly, breaks on phones or simply doesn’t bring in enquiries, a <strong>website redesign</strong> is usually the fastest way to win more business — because the traffic you already have starts converting.</p>
<ul><li>Your site is hard to use on a phone, or customers tell you they couldn’t find your number.</li>
<li>Pages take more than a few seconds to load.</li><li>You can’t update it yourself, or it’s built on an old theme full of plugins.</li>
<li>It no longer reflects the quality of your work or your prices.</li></ul>
<h2>Redesign without losing your Google rankings</h2>
<p>A careless redesign can wipe out years of search visibility. We start with an audit of your existing pages, keep the URLs and content that already rank, set up 301 redirects for anything that moves, and resubmit your sitemap to Google Search Console at launch.</p>
<p>We’ve rebuilt sites across platforms — for example, moving a slow WordPress travel website to a faster custom Laravel build. See more in <a href="{ctx.u('work/')}">our work</a>, or start with a <a href="{ctx.u('free-website-audit/')}">free website audit</a>.</p>'''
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
            ("How much does a website redesign cost?", f"Redesigns are quoted at a fixed price based on page count and features — most fit within our ${P('starter')} and ${P('growth')} packages."),
            ("Can you keep my existing content?", "Yes. We keep what works, improve what doesn’t, and rewrite pages that aren’t converting."),
            ("Can you move my site off WordPress or Wix?", "Yes. We can rebuild your site on a faster setup and move your content, images and domain across."),
            ("How long does a redesign take?", "Typically 2 to 5 weeks, depending on the size of the current site.")]
    return service_page(ctx, p, "Website Redesign", "Website redesign",
        "Website redesign services for small businesses",
        "Turn an outdated, slow website into a fast, modern one that earns trust in seconds — without losing the Google rankings you’ve built.",
        intro, included, who, faqs,
        ("Fixed-price redesigns", "Clear scope, SEO-safe migration and weekly updates."),
        [("services/custom-website-design/", "Custom Website Design"), ("services/local-seo/", "Local SEO"), ("services/website-maintenance/", "Website Care Plans"), ("free-website-audit/", "Free Website Audit")],
        "Website redesign")

@page("services/local-seo/", "Local SEO Services for Small Businesses | Floruv",
      f"Local SEO services for small businesses: Google Business Profile optimisation, local pages, citations and reviews to rank in Google Maps. From ${CONFIG['prices']['seo']}/month.", priority="0.9")
def svc_seo(ctx):
    p = "services/local-seo/"
    intro = f'''<h2>Show up when nearby customers search</h2>
<p>When someone searches for “plumber near me” or “dentist in [your city]”, Google shows a map with three businesses and a list of websites underneath. <strong>Local SEO</strong> is the work that gets your business into those results — and keeps it there.</p>
<h2>What our local SEO service covers</h2>
<ul><li><strong>Google Business Profile optimisation</strong> — categories, services, photos, posts and Q&amp;A set up properly.</li>
<li><strong>Local landing pages</strong> — one page per service and service area, written for real customers.</li>
<li><strong>Citations and NAP consistency</strong> — your name, address and phone listed correctly across trusted directories.</li>
<li><strong>Review strategy</strong> — a simple system to ask happy customers for Google reviews and respond to them.</li>
<li><strong>Technical SEO</strong> — local business schema, page speed, indexing and internal links.</li></ul>
<p>Local SEO works best on a fast, well-structured website. If yours isn’t there yet, start with a <a href="{ctx.u('services/website-redesign/')}">website redesign</a> or a <a href="{ctx.u('services/custom-website-design/')}">custom website</a>.</p>'''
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
            ("How much do local SEO services cost?", f"Our local SEO plans start at ${P('seo')} per month. We’ll recommend a plan after reviewing your market for free."),
            ("Do I need a physical address for local SEO?", "No. Service-area businesses can rank without showing an address, as long as the Google Business Profile is set up correctly."),
            ("Can you guarantee first place on Google?", "No honest agency can guarantee rankings. We focus on the work that reliably improves visibility and report results every month."),
            ("Is there a long-term contract?", "No. Our local SEO plans run month to month.")]
    return service_page(ctx, p, "Local SEO", "Local SEO services",
        "Local SEO services for small businesses",
        "Rank higher in Google Maps and local search with an optimised Google Business Profile, local pages, citations and a steady flow of reviews.",
        intro, included, who, faqs,
        (f"From ${P('seo')}/month", "Month-to-month. No long contracts, clear monthly reports."),
        [("services/custom-website-design/", "Custom Website Design"), ("services/website-redesign/", "Website Redesign"), ("services/website-maintenance/", "Website Care Plans"), ("industries/contractor-website-design/", "Contractor Websites")],
        "Local search engine optimization")

@page("services/website-maintenance/", "Website Maintenance & Care Plans for Small Business | Floruv",
      f"Website maintenance services for small businesses: hosting, updates, backups, security, uptime monitoring and monthly edits. Care plans from ${CONFIG['prices']['care']}/month.", priority="0.9")
def svc_care(ctx):
    p = "services/website-maintenance/"
    intro = f'''<h2>Your website, looked after every month</h2>
<p>A website isn’t “done” at launch. Software needs updating, backups need running, and small changes come up all the time. Our <strong>website maintenance</strong> care plans handle all of it for one predictable monthly fee — so you never have to think like a web developer.</p>
<h2>Why small businesses choose a care plan</h2>
<ul><li><strong>Security.</strong> Outdated software is the most common way small business sites get hacked. We keep everything patched.</li>
<li><strong>Peace of mind.</strong> Daily backups and uptime monitoring mean problems are caught and fixed quickly.</li>
<li><strong>Fresh content.</strong> Send us new photos, prices or opening hours and we update them for you.</li>
<li><strong>Predictable cost.</strong> One flat monthly price instead of surprise repair invoices.</li></ul>
<p>Care plans are available for sites we build and for existing websites. Not sure what shape your site is in? Start with a <a href="{ctx.u('free-website-audit/')}">free website audit</a>.</p>'''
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
    faqs = [("How much does website maintenance cost?", f"Our care plans start at ${P('care')} per month, including hosting management, updates, backups, security monitoring and small edits."),
            ("Can you maintain a website you didn’t build?", "Yes. We review your site first, fix any urgent issues, then take over ongoing care."),
            ("What counts as a small edit?", "Text, image, price, opening-hour or menu changes and similar updates — up to one hour of work each month."),
            ("Can I cancel anytime?", "Yes. Care plans are month to month, and you keep full ownership of your site."),
            ("Do you offer WordPress maintenance?", "Yes. We maintain WordPress sites as well as custom-built websites.")]
    return service_page(ctx, p, "Website Care Plans", "Website maintenance",
        "Website maintenance and care plans for small businesses",
        "Hosting, updates, backups, security and small edits — handled every month for one flat fee, so your website stays fast, safe and current.",
        intro, included, who, faqs,
        (f"From ${P('care')}/month", "Month-to-month. Cancel anytime and keep your site."),
        [("services/custom-website-design/", "Custom Website Design"), ("services/website-redesign/", "Website Redesign"), ("services/local-seo/", "Local SEO"), ("pricing/", "Pricing")],
        "Website maintenance")

# ---------- INDUSTRIES HUB
@page("industries/", "Website Design by Industry | Floruv",
      "Websites built for the way local businesses win customers: contractors and home services, dentists, restaurants and law firms. See what each website needs.", priority="0.8")
def industries_hub(ctx):
    hero, bc = page_hero(ctx, [("industries/", "Industries")], "Industries",
        "Website design for local service businesses",
        "Every industry wins customers differently. We build websites around the searches, questions and decisions that matter in yours.")
    cards = "".join(f'''<article class="card service-card"><div><span class="icon-tile">{icon(ic)}</span><h3><a href="{ctx.u(p)}" style="color:inherit;text-decoration:none">{n}</a></h3>
<p>{d}</p></div><a class="card-link" href="{ctx.u(p)}" aria-label="Website design for {n}">Learn more {icon('arrow')}</a></article>'''
        for (p, n, ic), d in zip(INDUSTRIES, [
            "Websites for roofers, plumbers, HVAC, electricians and remodelers that generate quote requests.",
            "Patient-friendly dental websites with online booking and treatment pages that rank locally.",
            "Restaurant websites with menus, online ordering links and reservations that work on phones.",
            "Professional law firm websites that build trust and turn visitors into consultations."]))
    body = hero + f'<section class="section" style="padding-top:1rem"><div class="container"><div class="grid g-4">{cards}</div></div></section>' + cta_band(ctx)
    return body, [bc]

def industry_page(ctx, path, name, h1, lead, intro_html, features, faqs):
    hero, bc = page_hero(ctx, [("industries/", "Industries"), (path, name)], "Industry websites", h1, lead)
    body = hero + f'''
<section class="section" style="padding-top:1rem"><div class="container two-col"><div class="main prose">{intro_html}</div>
<aside class="side"><div class="card metal"><span class="icon-tile">{icon('chart')}</span><h3>Free website audit</h3>
<p>See how your current site compares to the top competitors in your area — free, with clear next steps.</p>
<p style="margin-top:1.25rem"><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Get my free audit</a></p></div></aside></div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>What your website needs</h2><p>The features that turn local searches into real customers in your industry.</p></div>{checklist(features)}</div></section>
<section class="section"><div class="container"><div class="section-head"><h2>Services for {name.lower()}</h2></div>{service_cards(ctx)}</div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>Frequently asked questions</h2></div>{faq_html(faqs)}</div></section>
{cta_band(ctx)}'''
    svc = {"@type": "Service", "name": h1, "serviceType": "Web design", "provider": {"@id": CONFIG["site_url"] + "/#organization"},
           "audience": {"@type": "BusinessAudience", "name": name}, "url": abs_url(path)}
    return body, [bc, svc, faq_schema(faqs)]

@page("industries/contractor-website-design/", "Contractor Website Design | Roofing, Plumbing & HVAC | Floruv",
      "Contractor website design for roofers, plumbers, HVAC, electricians and remodelers. Fast, mobile-first sites built to generate calls and quote requests.", priority="0.8")
def ind_contractor(ctx):
    intro = f'''<h2>Websites that book more jobs</h2>
<p>Homeowners usually search on their phone, compare two or three contractors, and call the one that looks the most trustworthy. A strong <strong>contractor website design</strong> makes that decision easy: a clear phone button, proof of quality work, and service pages for exactly what they need.</p>
<p>We build websites for roofing companies, plumbers, HVAC technicians, electricians, remodelers, landscapers and other home service businesses — designed to show up in local searches and turn visits into quote requests.</p>
<h2>Built to rank for “service + city” searches</h2>
<p>Each core service gets its own page — for example roof repair, roof replacement and gutter installation — plus pages for the towns you serve. Combined with <a href="{ctx.u('services/local-seo/')}">local SEO</a> and a well-managed Google Business Profile, this is how contractors climb the map results.</p>
<p>Already have a site that isn’t bringing in work? Our <a href="{ctx.u('services/website-redesign/')}">website redesign</a> keeps your rankings while upgrading everything else.</p>'''
    features = [("Click-to-call everywhere", "A sticky call button on mobile so customers reach you in one tap."),
                ("Quote request forms", "Short forms that capture job type, location and photos."),
                ("Service pages", "One page per service to rank for specific searches."),
                ("Service-area pages", "Pages for the towns and neighbourhoods you cover."),
                ("Project gallery", "Before-and-after photos that prove the quality of your work."),
                ("Reviews & credentials", "Google reviews, licences, insurance and warranties up front."),
                ("Emergency messaging", "Clear 24/7 or same-day service details where relevant."),
                ("Fast mobile speed", "Pages that load quickly even on weak signal.")]
    faqs = [("How much does a contractor website cost?", f"Our contractor websites start at ${P('starter')}, with most growing businesses choosing the ${P('growth')} package for extra service and area pages."),
            ("Can you build websites for roofing companies?", "Yes. We build websites for roofers, plumbers, HVAC, electricians, remodelers, landscapers and other home service businesses."),
            ("Will my contractor website help me get more leads?", "It’s designed to. Clear calls to action, quote forms, reviews and local SEO structure all work together to turn searches into enquiries."),
            ("Can I show my past projects?", "Yes. We build an easy-to-update gallery for before-and-after photos and project stories.")]
    return industry_page(ctx, "industries/contractor-website-design/", "Contractors & Home Services",
        "Contractor website design", "Websites for roofers, plumbers, HVAC, electricians and remodelers — built to win local searches and bring in quote requests.",
        intro, features, faqs)

@page("industries/dental-website-design/", "Dental Website Design for Dentists & Practices | Floruv",
      "Dental website design that helps practices attract new patients: online booking, treatment pages, reviews and local SEO. Fast, modern and mobile-first.", priority="0.8")
def ind_dental(ctx):
    intro = f'''<h2>A website that makes patients feel at ease</h2>
<p>Choosing a dentist is personal. Patients look for a practice that feels welcoming, explains treatments clearly and makes booking simple. Good <strong>dental website design</strong> does all three — and helps you appear when people search for a dentist nearby.</p>
<p>We design calm, modern websites for general, family and cosmetic dental practices, with clear treatment pages, team introductions and a booking path that works perfectly on a phone.</p>
<h2>Treatment pages that rank locally</h2>
<p>We create dedicated pages for your key treatments — such as implants, Invisalign, whitening and emergency dentistry — written for patients and structured for search. Combined with <a href="{ctx.u('services/local-seo/')}">local SEO</a>, this helps your practice show up for the treatments that matter most to your business.</p>'''
    features = [("Online booking", "Link to your booking system or a simple appointment request form."),
                ("Treatment pages", "Clear, reassuring pages for each service you offer."),
                ("Meet the team", "Friendly profiles that build trust before the first visit."),
                ("New patient info", "Insurance, payment options and what to expect."),
                ("Reviews", "Patient reviews shown where they help people decide."),
                ("Emergency contact", "A clear path for urgent dental care."),
                ("Accessibility", "Readable text, good contrast and keyboard-friendly navigation."),
                ("Local schema", "Structured data that helps Google show your practice.")]
    faqs = [("How much does a dental website cost?", f"Dental websites start at ${P('starter')}; most practices choose the ${P('growth')} package for full treatment pages and local SEO setup."),
            ("Can you add online booking to my dental website?", "Yes. We can link to your existing practice booking software or add an appointment request form."),
            ("Do you write content for dental treatment pages?", "Yes. We help write clear, patient-friendly treatment content that you review before it goes live."),
            ("Can you redesign my existing dental website?", "Yes. Our redesign process keeps your search rankings while giving your practice a fresh, modern site.")]
    return industry_page(ctx, "industries/dental-website-design/", "Dentists",
        "Dental website design", "Modern, welcoming websites for dental practices — with online booking, treatment pages and local SEO that bring in new patients.",
        intro, features, faqs)

@page("industries/restaurant-website-design/", "Restaurant Website Design | Menus & Bookings | Floruv",
      "Restaurant website design with mobile-friendly menus, reservations and online ordering links. Fast, beautiful sites that help diners find and choose you.", priority="0.8")
def ind_restaurant(ctx):
    intro = f'''<h2>Make diners hungry before they arrive</h2>
<p>Most people check a restaurant’s website on their phone minutes before deciding where to eat. They want the menu, opening hours, location and a way to book or order — fast. A great <strong>restaurant website design</strong> puts all of that one tap away.</p>
<p>We build fast, mobile-friendly restaurant and café websites with easy-to-update menus, reservation and ordering links, and photography that does your food justice.</p>
<h2>Found on Google and Maps</h2>
<p>With correct opening hours, menu schema and a well-managed Google Business Profile, your restaurant appears for “near me” searches and on Google Maps. Our <a href="{ctx.u('services/local-seo/')}">local SEO service</a> keeps your listing accurate and your reviews growing.</p>'''
    features = [("Mobile menu", "A real, searchable menu — not a slow PDF."),
                ("Reservations", "Connect your booking platform or a simple request form."),
                ("Online ordering", "Links to your ordering or delivery partners."),
                ("Hours & location", "Opening hours, map and directions always up to date."),
                ("Photo gallery", "Fast-loading images of your food and space."),
                ("Events & offers", "Easy updates for specials, events and seasonal menus."),
                ("Menu schema", "Structured data that helps search engines read your menu."),
                ("Care plan edits", "Send us menu or price changes and we’ll update them.")]
    faqs = [("How much does a restaurant website cost?", f"Restaurant websites start at ${P('starter')}. Sites with multiple menus, locations or event pages usually fit the ${P('growth')} package."),
            ("Can I update my menu myself?", "Yes. We can set up simple menu editing, or update it for you through a care plan."),
            ("Can you connect online ordering and reservations?", "Yes. We link to the reservation and ordering platforms you already use."),
            ("Do you build websites for cafés and bars too?", "Yes — cafés, bakeries, bars, food trucks and other hospitality businesses.")]
    return industry_page(ctx, "industries/restaurant-website-design/", "Restaurants & Cafés",
        "Restaurant website design", "Beautiful, fast restaurant websites with mobile menus, reservations and ordering links — built to turn hungry searchers into guests.",
        intro, features, faqs)

@page("industries/law-firm-website-design/", "Law Firm Website Design for Small Firms | Floruv",
      "Law firm website design for solo attorneys and small firms: professional, trustworthy sites with practice area pages and local SEO that bring in consultations.", priority="0.8")
def ind_law(ctx):
    intro = f'''<h2>Build trust before the first consultation</h2>
<p>People looking for a lawyer are often stressed and comparing several firms. They decide based on credibility, clarity and how easy it is to get in touch. Professional <strong>law firm website design</strong> answers their questions and makes booking a consultation simple.</p>
<p>We design clean, authoritative websites for solo attorneys and small firms, with clear practice area pages, attorney profiles and consultation forms that respect your clients’ privacy.</p>
<h2>Practice area pages that rank</h2>
<p>Each practice area — such as family law, personal injury or immigration — gets its own page, written in plain language and structured for local search. With <a href="{ctx.u('services/local-seo/')}">local SEO</a>, your firm can appear when people search for help in your city. We’ve also built a full recruiting platform for the legal sector — see <a href="{ctx.u('work/')}">our work</a>.</p>'''
    features = [("Practice area pages", "Clear explanations of each area you handle."),
                ("Attorney profiles", "Credentials, experience and a human introduction."),
                ("Consultation forms", "Simple, secure enquiry forms with clear expectations."),
                ("Trust signals", "Bar memberships, results disclaimers and reviews."),
                ("Plain-language FAQs", "Answers to common questions in each practice area."),
                ("Accessibility", "Readable, keyboard-friendly pages for every visitor."),
                ("Fast & secure", "HTTPS, quick load times and regular updates."),
                ("Local SEO", "Optimised for “lawyer + city” searches.")]
    faqs = [("How much does a law firm website cost?", f"Law firm websites start at ${P('starter')}; most firms choose the ${P('growth')} package for full practice area pages and local SEO setup."),
            ("Do you build websites for solo attorneys?", "Yes. We work with solo practitioners and small firms in the US and UK."),
            ("Can you write practice area content?", "We can help draft clear, plain-language content for your review. You approve everything, and legal accuracy stays with your firm."),
            ("Will my website include a consultation form?", "Yes. Every law firm site includes a consultation request form delivered to your inbox.")]
    return industry_page(ctx, "industries/law-firm-website-design/", "Law Firms",
        "Law firm website design", "Professional websites for solo attorneys and small law firms — built to earn trust and turn visitors into consultations.",
        intro, features, faqs)

# ---------- WORK
@page("work/", "Our Work | Websites & Web Platforms | Floruv",
      "See websites, web platforms and tools built by Floruv — from a legal careers platform to a travel agency rebuild and our own website checkup tool.", priority="0.7")
def work(ctx):
    hero, bc = page_hero(ctx, [("work/", "Work")], "Our work", "Websites and web platforms we’ve built",
        "Custom platforms for clients around the world, plus web tools we build and run ourselves. Every project is hand-coded, fast and built to last.", ctas=False)
    body = hero + f'''<section class="section" style="padding-top:1rem"><div class="container"><div class="grid g-2">{work_cards(ctx)}</div></div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>Want results like these for your business?</h2>
<p>Start with a free audit of your current website — we’ll show you exactly what we would improve.</p></div>
<div class="btn-row"><a class="btn btn-primary" href="{ctx.u('free-website-audit/')}">Get my free audit {icon('arrow')}</a><a class="btn btn-ghost" href="{ctx.u('services/')}">Explore services</a></div></div></section>
{cta_band(ctx)}'''
    return body, [bc]

# ---------- PRICING
PRICING_FAQ = [
    ("How much does a website cost for a small business?",
     f"With Floruv, small business websites start at ${P('starter')} for up to 5 pages and ${P('growth')} for up to 10 pages with local SEO setup. Ongoing care plans start at ${P('care')} per month."),
    ("Are there any hidden costs?", "No. You get a fixed quote before we start. The only other costs are your domain name and, if you don’t take a care plan, your own hosting."),
    ("Do you require a deposit?", "Yes. We usually take 50% to begin and 50% before launch. Care plans and SEO are billed monthly."),
    ("What payment methods do you accept?", "We accept international payments by invoice. We’ll confirm the options that work best for you when we send your quote."),
    ("Do I have to sign a long-term contract?", "No. Website projects are one-time payments, and monthly plans can be cancelled anytime."),
]

@page("pricing/", "Website Pricing for Small Businesses | Fixed Prices | Floruv",
      f"Clear, fixed website pricing for small businesses: websites from ${CONFIG['prices']['starter']}, care plans from ${CONFIG['prices']['care']}/month and local SEO from ${CONFIG['prices']['seo']}/month. No hidden costs.", priority="0.9")
def pricing(ctx):
    hero, bc = page_hero(ctx, [("pricing/", "Pricing")], "Pricing", "Simple, fixed website pricing",
        "No hourly billing and no surprise invoices. Choose a starting package, and we’ll confirm a fixed price after a free consultation.", ctas=False)
    body = hero + f'''<section class="section" style="padding-top:1rem"><div class="container">{pricing_cards(ctx)}</div></section>
<section class="section section-soft"><div class="container two-col"><div class="main prose">
<h2>What affects the price of a website?</h2>
<p>Every business is different, so your final fixed quote depends on a few things:</p>
<ul><li><strong>Number of pages</strong> — especially service and location pages.</li>
<li><strong>Features</strong> — booking, online ordering links, galleries, multilingual content.</li>
<li><strong>Content</strong> — whether you supply text and photos or want help writing them.</li>
<li><strong>Integrations</strong> — CRMs, booking software or third-party tools.</li></ul>
<p>Not sure which package fits? Request a <a href="{ctx.u('free-website-audit/')}">free website audit</a> and we’ll recommend the right option for your goals.</p>
</div><aside class="side"><div class="card"><h3>Need something custom?</h3><p>Web apps, portals, dashboards and complex platforms are quoted individually.</p>
<p style="margin-top:1.25rem"><a class="btn btn-dark" href="{ctx.u('contact/')}">Request a quote</a></p></div></aside></div></section>
<section class="section"><div class="container"><div class="section-head"><h2>Pricing questions</h2></div>{faq_html(PRICING_FAQ)}</div></section>
{cta_band(ctx)}'''
    offers = {"@type": "OfferCatalog", "name": "Floruv website packages", "itemListElement": [
        {"@type": "Offer", "name": "Starter website", "price": P("starter"), "priceCurrency": "USD"},
        {"@type": "Offer", "name": "Growth website", "price": P("growth"), "priceCurrency": "USD"},
        {"@type": "Offer", "name": "Website care plan", "price": P("care"), "priceCurrency": "USD",
         "priceSpecification": {"@type": "UnitPriceSpecification", "price": P("care"), "priceCurrency": "USD", "unitCode": "MON"}},
        {"@type": "Offer", "name": "Local SEO", "price": P("seo"), "priceCurrency": "USD",
         "priceSpecification": {"@type": "UnitPriceSpecification", "price": P("seo"), "priceCurrency": "USD", "unitCode": "MON"}}]}
    return body, [bc, faq_schema(PRICING_FAQ), offers]

# ---------- ABOUT
@page("about/", "About Floruv | Web Design Studio for Local Businesses",
      "Floruv is a remote web design studio building fast websites, local SEO and care plans for small businesses in the US and UK. Meet the studio and how we work.", priority="0.6")
def about(ctx):
    hero, bc = page_hero(ctx, [("about/", "About")], "About Floruv", "Flow + revolution for local businesses",
        "Floruv combines two ideas: flow — websites that feel effortless to use — and revolution — changing how local businesses win customers online.", ctas=False)
    body = hero + f'''<section class="section" style="padding-top:1rem"><div class="container two-col"><div class="main prose">
<h2>Who we are</h2>
<p>Floruv is a remote-first web design studio founded by <strong>{CONFIG['founder']}</strong>, a full-stack web developer with more than four and a half years of experience building custom websites and web platforms for clients around the world — from a legal careers platform in Morocco to a travel agency in Uruguay.</p>
<p>Floruv brings together developers, designers and SEO specialists under one roof, so small businesses get the expertise of an agency with the attention of a dedicated partner.</p>
<h2>What we believe</h2>
<ul><li><strong>Results over decoration.</strong> A beautiful website that doesn’t bring in customers isn’t doing its job.</li>
<li><strong>Clear prices.</strong> Fixed quotes, agreed up front, with no lock-in contracts.</li>
<li><strong>You own everything.</strong> Your website, domain and content always belong to you.</li>
<li><strong>Honest advice.</strong> If something won’t help your business, we’ll tell you.</li></ul>
<h2>How we work with clients in the US and UK</h2>
<p>We work remotely with businesses across time zones. Our core team is based in Pakistan (GMT+5), which means progress is usually ready for review when your working day starts. You get one point of contact, weekly updates by email, and calls whenever you need them.</p>
</div><aside class="side"><div class="card metal"><span class="icon-tile">{icon('globe')}</span><h3>Work with Floruv</h3><p>Tell us about your business and we’ll suggest the best next step — no pressure.</p>
<p style="margin-top:1.25rem"><a class="btn btn-primary" href="{ctx.u('contact/')}">Contact us</a></p></div></aside></div></section>
{cta_band(ctx)}'''
    return body, [bc, {"@type": "AboutPage", "name": "About Floruv", "url": abs_url("about/")}]

# ---------- FREE AUDIT
AUDIT_FAQ = [
    ("Is the website audit really free?", "Yes. There’s no cost and no obligation. We review your site and send you clear, practical recommendations."),
    ("What does the audit check?", "Page speed, mobile experience, on-page SEO, Google Business Profile basics, calls to action and how you compare to local competitors."),
    ("How long does it take?", "You’ll usually receive your audit by email within two business days."),
]

@page("free-website-audit/", "Free Website Audit for Small Businesses | Floruv",
      "Get a free website audit for your small business: speed, mobile, SEO and conversion checks with clear, practical next steps. No cost, no obligation.", priority="0.9")
def audit(ctx):
    bc_html, bc = breadcrumbs(ctx, [("free-website-audit/", "Free Website Audit")])
    body = f'''<section class="page-hero"><div class="container">{bc_html}
<div class="hero-grid" style="margin-top:1.5rem">
<div class="hero-copy"><p class="eyebrow"><span class="dot"></span>Free · No obligation</p>
<h1 style="font-size:clamp(38px,5vw,66px);line-height:1.04;letter-spacing:-.045em;margin:1.25rem 0">Get a free website audit</h1>
<p class="lead">Find out what your website is costing you. We’ll check your site by hand and send a short, honest report with the fixes that will make the biggest difference.</p>
<ul class="contact-points">
<li>{icon('bolt')}<div><strong>Speed &amp; mobile</strong><br><span style="color:var(--body)">How fast your site loads and how it works on phones.</span></div></li>
<li>{icon('search')}<div><strong>Google visibility</strong><br><span style="color:var(--body)">Titles, structure, local signals and indexing.</span></div></li>
<li>{icon('phone')}<div><strong>Conversions</strong><br><span style="color:var(--body)">How easy it is for visitors to call, book or ask for a quote.</span></div></li>
</ul></div>
<div class="form-card metal" style="flex:1 1 440px;min-width:0"><h2 style="font-size:26px;margin-bottom:1.25rem">Request your free audit</h2>{form_html(ctx, 'audit')}</div>
</div></div></section>
<section class="section section-soft"><div class="container"><div class="section-head"><h2>Audit questions</h2></div>{faq_html(AUDIT_FAQ)}</div></section>'''
    return body, [bc, faq_schema(AUDIT_FAQ)]

# ---------- CONTACT
@page("contact/", "Contact Floruv | Web Design for Small Businesses",
      "Contact Floruv about a new website, redesign, local SEO or care plan. Tell us about your business and we’ll reply within one business day.", priority="0.7")
def contact(ctx):
    bc_html, bc = breadcrumbs(ctx, [("contact/", "Contact")])
    body = f'''<section class="page-hero"><div class="container">{bc_html}
<div class="hero-grid" style="margin-top:1.5rem;align-items:flex-start">
<div class="hero-copy"><p class="eyebrow"><span class="dot"></span>Contact</p>
<h1 style="font-size:clamp(38px,5vw,66px);line-height:1.04;letter-spacing:-.045em;margin:1.25rem 0">Let’s talk about your website</h1>
<p class="lead">Tell us a little about your business and what you need. We’ll reply with honest advice and, if it’s a fit, a fixed quote.</p>
<ul class="contact-points">
<li>{icon('mail')}<div><strong>Email</strong><br><a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a></div></li>
<li>{icon('clock')}<div><strong>Response time</strong><br><span style="color:var(--body)">Usually within one business day.</span></div></li>
<li>{icon('globe')}<div><strong>Who we work with</strong><br><span style="color:var(--body)">Small and local businesses in the US, UK and worldwide.</span></div></li>
</ul></div>
<div class="form-card" style="flex:1 1 440px;min-width:0;border:1.5px solid var(--line);background:#fff"><h2 style="font-size:26px;margin-bottom:1.25rem">Send us a message</h2>{form_html(ctx, 'contact')}</div>
</div></div></section>'''
    return body, [bc, {"@type": "ContactPage", "name": "Contact Floruv", "url": abs_url("contact/")}]

# ---------- THANK YOU / LEGAL / 404
@page("thank-you/", "Thank You | Floruv", "Thanks for contacting Floruv. We’ll be in touch soon.", noindex=True)
def thanks(ctx):
    body = f'''<section class="section"><div class="container" style="max-width:760px;text-align:center">
<p class="eyebrow"><span class="dot"></span>Message received</p>
<h1 style="font-size:clamp(36px,5vw,60px);margin:1.25rem 0">Thank you — we’ll be in touch soon.</h1>
<p class="lead" style="margin:0 auto 2rem">We usually reply within one business day. In the meantime, take a look at our work or services.</p>
<div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="{ctx.u('work/')}">See our work</a><a class="btn btn-ghost" href="{ctx.u('')}">Back to home</a></div>
</div></section>'''
    return body, []

def legal(ctx, path, name, html):
    bc_html, bc = breadcrumbs(ctx, [(path, name)])
    body = f'''<section class="page-hero"><div class="container">{bc_html}<h1>{name}</h1><p class="lead">Last updated: 16 November 2026</p></div></section>
<section class="section" style="padding-top:0"><div class="container prose">{html}</div></section>'''
    return body, [bc]

@page("privacy-policy/", "Privacy Policy | Floruv", "How Floruv collects, uses and protects personal information submitted through this website.", priority="0.3")
def privacy(ctx):
    return legal(ctx, "privacy-policy/", "Privacy Policy", f'''
<p>This privacy policy explains how Floruv (“we”, “us”) handles personal information when you visit this website or contact us.</p>
<h2>Information we collect</h2>
<p>When you submit a form on this website, we collect the details you provide — such as your name, email address, website URL, business type and message. We use this only to reply to your enquiry and to provide the services you request.</p>
<h2>How forms are processed</h2>
<p>Our forms are delivered to our inbox by FormSubmit (formsubmit.co), a third-party form service. Your submission passes through their service so it can be emailed to us.</p>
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
<h2>Website content</h2><p>Content on this website is provided for general information. Prices shown are starting prices in USD; your fixed price is confirmed in a written quote.</p>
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
    # sitemap
    urls = [pg for pg in PAGES if not pg["noindex"]]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for pg in urls:
        sm.append(f'  <url><loc>{abs_url(pg["path"])}</loc><lastmod>{CONFIG["updated"]}</lastmod><priority>{pg["priority"]}</priority></url>')
    sm.append("</urlset>")
    open(os.path.join(out_dir, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    open(os.path.join(out_dir, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {CONFIG['site_url']}/sitemap.xml\n")
    manifest = {"name": "Floruv", "short_name": "Floruv", "start_url": "/", "display": "standalone",
                "background_color": "#FFFFFF", "theme_color": "#0A0A0B",
                "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                          {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}
    open(os.path.join(out_dir, "site.webmanifest"), "w").write(json.dumps(manifest, indent=2))
    open(os.path.join(out_dir, ".nojekyll"), "w").write("")
    print(f"built {len(PAGES)} pages -> {out_dir}")

if __name__ == "__main__":
    # docs/ = the live website (GitHub Pages serves this folder)
    build(os.path.join(ROOT, "docs"), preview=False)
    # optional: python3 build.py --preview  -> preview/ with index.html links for opening files locally
    if "--preview" in sys.argv:
        build(os.path.join(ROOT, "preview"), preview=True)
