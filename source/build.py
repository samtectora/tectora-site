#!/usr/bin/env python3
"""Tectora Projects website generator.
Words, services and prices are in content.py. Settings, FAQs and page layouts are here.

  python3 build.py           builds the public site into ../docs (GitHub Pages serves that folder)
  python3 build.py --draft   builds a preview into ../draft, with placeholders shown and forms switched off
"""
import datetime, html, json, os, shutil, sys
from urllib.parse import quote
from content import CATS, FEES, OLD_CATS, REFER_OUT, AUDIENCES, REMOVED, AI_JOBS, AI_STEPS, AI_RULES, AI_FAQ
from guides import PHOTOS, CAT_PHOTO, SERVICE_PHOTO, SEO, DETAIL, GUIDES, UPDATED
from landing import LANDING

HERE = os.path.dirname(os.path.abspath(__file__))
DRAFT = "--draft" in sys.argv
OUT = os.path.join(HERE, "..", "draft" if DRAFT else "docs")

# ---------------------------------------------------------------- settings
# Placeholders only ever show in the draft. A setting left as "[...]" is left out of the public site.
SITE = dict(
    name="Tectora Projects",
    legal_name="Tectora Ltd",
    company_no="17618597",
    reg_office="[registered office address]",
    phone="07414 554188", phone_intl="+447414554188", wa="447414554188",
    email="info@tectoraprojects.co.uk",
    url="https://www.tectoraprojects.co.uk",
    area_line="West London based, working across London and beyond",
    ico_no="[ICO registration number]",
    waste_no="[waste carrier registration number]",
    insurer="[insurer and cover levels]",
    facebook="https://www.facebook.com/tectoraprojects",
    instagram="https://www.instagram.com/tectoraprojects/",
    linkedin="[LinkedIn page link]",
    booking_url="[booking calendar link]",
    ga_id="G-0RV2F4N6DL",     # Google Analytics, public by design. Loads only after a visitor accepts cookies (see main.js)
    form_id="ewk4bbcio1x",   # public by design: it only lets a form send enquiries to us
)
SHOW_PROJECTS = False      # set True once real project photos are added to the Projects page
SHOW_REVIEWS = False       # set True once real reviews are added to the Reviews page
INDEX_AREAS = False        # area pages are nearly identical, which Google can treat as spam, so they are hidden from search until each has its own local content
MODE = {"site": ("site", "On site"), "remote": ("remote", "Remote, UK-wide"), "partly": ("partly", "Remote with site visits"), "world": ("remote", "Remote, UK and overseas")}

ICONS = {
 "hands": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
 "cad": '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M3 9h18M9 21V9M13 13h4M13 17h4"/>',
 "design": '<path d="M3 21h18M5 21V9l7-6 7 6v12M10 21v-6h4v6"/>',
 "energy": '<path d="M3 11l9-8 9 8M5 9.5V21h14V9.5"/><path d="M12 18c-2 0-3.2-1.3-3.2-3 0-2 2-2.800 2.400-5 2 1 4 2.800 4 5 0 1.700-1.200 3-3.200 3z"/>',
 "pm": '<path d="M9 5H5v16h14V5h-4M9 3h6v4H9zM8.500 14l2.500 2.500 4.500-5"/>',
 "epc": '<path d="M4 5h7M4 10h10M4 15h13M4 20h16"/><path d="M4 3v19"/>',
 "builder": '<rect x="5" y="2.500" width="14" height="19" rx="1.500"/><path d="M8 6h8v3H8zM8.500 13h.01M12 13h.01M15.500 13h.01M8.500 17h.01M12 17h.01M15.500 17h.01"/>',
 "ai": '<path d="M4 4h16v12H11l-5 4v-4H4z"/><path d="M8 8.500h8M8 12h5"/>',
}
def icon(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg>'

# ---------------------------------------------------------------- areas
AREAS = [
 # London boroughs (alphabetical; no borough is singled out as a base)
 ("Barking and Dagenham","london",["Barking","Dagenham","Chadwell Heath"]),
 ("Barnet","london",["Barnet","Finchley","Hendon","Edgware","Mill Hill"]),
 ("Bexley","london",["Bexleyheath","Sidcup","Erith","Welling"]),
 ("Brent","london",["Wembley","Kilburn","Willesden","Harlesden"]),
 ("Bromley","london",["Bromley","Beckenham","Orpington","Chislehurst"]),
 ("Camden","london",["Camden Town","Hampstead","Kentish Town","Holborn"]),
 ("City of London","london",["the Square Mile"]),
 ("Croydon","london",["Croydon","Purley","Thornton Heath","Coulsdon"]),
 ("Ealing","london",["Ealing","Acton","Southall","Greenford","Hanwell","Northolt"]),
 ("Enfield","london",["Enfield","Edmonton","Southgate"]),
 ("Greenwich","london",["Greenwich","Woolwich","Eltham","Charlton"]),
 ("Hackney","london",["Hackney","Dalston","Stoke Newington","Shoreditch"]),
 ("Hammersmith and Fulham","london",["Hammersmith","Fulham","Shepherd's Bush","Parsons Green"]),
 ("Haringey","london",["Tottenham","Wood Green","Crouch End","Muswell Hill"]),
 ("Harrow","london",["Harrow","Pinner","Stanmore","Wealdstone"]),
 ("Havering","london",["Romford","Hornchurch","Upminster"]),
 ("Hillingdon","london",["Uxbridge","Hayes","Ruislip","West Drayton","Northwood","Ickenham"]),
 ("Hounslow","london",["Hounslow","Chiswick","Brentford","Isleworth","Feltham","Hanworth"]),
 ("Islington","london",["Islington","Highbury","Holloway","Angel"]),
 ("Kensington and Chelsea","london",["Kensington","Chelsea","Notting Hill","Earl's Court"]),
 ("Kingston upon Thames","london",["Kingston","Surbiton","New Malden","Tolworth","Chessington"]),
 ("Lambeth","london",["Brixton","Clapham","Streatham","Vauxhall"]),
 ("Lewisham","london",["Lewisham","Catford","Deptford","Forest Hill"]),
 ("Merton","london",["Wimbledon","Morden","Mitcham","Raynes Park","Colliers Wood"]),
 ("Newham","london",["Stratford","East Ham","Canning Town"]),
 ("Redbridge","london",["Ilford","Woodford","Wanstead"]),
 ("Richmond upon Thames","london",["Richmond","Twickenham","Teddington","Barnes","Hampton","Kew"]),
 ("Southwark","london",["Peckham","Bermondsey","Camberwell","Dulwich"]),
 ("Sutton","london",["Sutton","Cheam","Carshalton","Wallington","Worcester Park"]),
 ("Tower Hamlets","london",["Canary Wharf","Whitechapel","Bow","Wapping"]),
 ("Waltham Forest","london",["Walthamstow","Leyton","Chingford"]),
 ("Wandsworth","london",["Wandsworth","Putney","Battersea","Balham","Tooting","Earlsfield"]),
 ("Westminster","london",["Westminster","Marylebone","Mayfair","Pimlico","Paddington"]),
 # Beyond London
 ("Elmbridge","outer",["Esher","Walton-on-Thames","Weybridge","Cobham","Molesey"]),
 ("Epsom and Ewell","outer",["Epsom","Ewell","Stoneleigh"]),
 ("Hertsmere","outer",["Borehamwood","Bushey","Potters Bar"]),
 ("Mole Valley","outer",["Leatherhead","Ashtead","Dorking"]),
 ("Reigate and Banstead","outer",["Reigate","Redhill","Banstead"]),
 ("Runnymede","outer",["Egham","Chertsey","Addlestone","Virginia Water"]),
 ("Slough","outer",["Slough","Langley","Cippenham"]),
 ("South Buckinghamshire","outer",["Gerrards Cross","Beaconsfield","Iver"]),
 ("Spelthorne","outer",["Staines-upon-Thames","Ashford","Sunbury-on-Thames","Shepperton"]),
 ("Three Rivers","outer",["Rickmansworth","Chorleywood"]),
 ("Watford","outer",["Watford"]),
 ("Windsor and Maidenhead","outer",["Windsor","Maidenhead","Datchet"]),
 ("Woking","outer",["Woking","Byfleet","West Byfleet","Knaphill"]),
]
def slugify(s): return "".join(ch if ch.isalnum() else "-" for ch in s.lower().replace("&","and")).strip("-").replace("--","-")

# ---------------------------------------------------------------- helpers
E = html.escape
def known(k): return bool(SITE[k]) and not SITE[k].startswith("[")
def val(k):
    """A setting's value. If it isn't filled in: marked in the draft, empty on the public site."""
    return E(SITE[k]) if known(k) else (f'<mark class="todo">{E(SITE[k])}</mark>' if DRAFT else "")
def show(k): return known(k) or DRAFT
def ph(text, cls=""): return f'<div class="ph {cls}">{text}</div>' if DRAFT else ""

ITEMS = {i["slug"]: (c, i) for c in CATS for i in c["items"]}
assert len(ITEMS) == sum(len(c["items"]) for c in CATS), "two services share a slug"
CAT = {c["slug"]: c for c in CATS}
MAIN = [c for c in CATS if not c.get("quiet")]
def item_url(slug):
    c, i = ITEMS[slug]
    return f'services/{c["slug"]}.html#{slug}' if c.get("single") else f'services/{c["slug"]}/{slug}.html'

# ---------------------------------------------------------------- FAQs
FAQ_GENERAL = [
 ("Are you architects?","No. We are architectural designers. \"Architect\" is a protected title in the UK and we don't use it. Structural and energy calculations are carried out by qualified specialists we appoint and coordinate."),
 ("Can you work remotely?","Yes. Design, CAD, estimating, project paperwork and AI setup are available anywhere in the UK. On-site work covers London and beyond."),
 ("How do quotes work?","Quotes are free and in writing. We can often quote from drawings, photos and a short call. Larger jobs get a site visit. Where the scope is clear, we give a fixed price."),
 ("Do you do gas, electrics or plumbing?","We don't carry out gas, notifiable electrical or plumbing connection work ourselves. Where a project needs it, we bring in Gas Safe and other registered professionals and coordinate them as part of the job."),
 ("Who carries out the building work?","Smaller jobs are carried out by us. Larger works are carried out by contractors we manage, after checking their insurance and registrations. On larger builds, a builder acts as principal contractor under the CDM Regulations 2015."),
 ("Do I need planning permission?","It depends on the property and the project. Many lofts and rear extensions fall under permitted development, which a Lawful Development Certificate can confirm. Flats, listed buildings and conservation areas have tighter rules. We'll tell you which route applies before you spend money on drawings."),
 ("What are your payment terms?","For design work, new clients pay 50% upfront and the balance on delivery. Building work is paid in stages against completed work. Details are set out in your written quote."),
 ("Do you work on projects outside the UK?","We can design homes, villas and interiors for overseas projects remotely. Local surveys, structural design and official submissions are handled by locally licensed professionals."),
] + ([("Are you insured?","Public liability and professional indemnity: " + SITE["insurer"])] if show("insurer") else []) + [
 ("Do you take the waste away?","Yes. We are a registered waste carrier and keep waste transfer notes." + (" Registration: " + SITE["waste_no"] if show("waste_no") else "")),
]
FAQ_RETROFIT = [
 ("What is retrofit?","Retrofit means upgrading an existing home to use less energy: draught-proofing, insulation, better glazing, ventilation and lower-carbon heating. The order matters, because insulating without enough ventilation can cause damp."),
 ("Is there funding available?","Some households can get government support, and the schemes change over time. It depends on your circumstances and property, and funded work must be done by certified installers. We'll check what may apply to you during an Eco Check."),
 ("I'm a landlord. When do I need to reach EPC C?","The government has confirmed 1 October 2030 for privately rented homes in England and Wales, subject to approval by Parliament, with spending capped at £10,000 per property. A home rated C or above before 1 October 2029 will count until that EPC expires or is replaced. There are exemptions, so check the current rules before you spend. A new-style EPC is planned for the second half of 2027."),
 ("Do you install heat pumps or solar panels?","No. MCS certified installers do that. We can plan the project, prepare the home first and manage the installer."),
 ("Can you guarantee a rating or a saving?","No, and be careful of anyone who does. We can show what the modelling suggests, but the final rating depends on the assessment after the work, and bills depend on how you use your home."),
]

def quote_link(r, service=None): return f'{r}quote.html' + (f'?service={quote(service)}' if service else "")
def tag(mode):
    c, t = MODE[mode]; return f'<span class="tag {c}">{t}</span>'
def price(p): return f'<p class="price">{E(p)}</p>'

WA_SVG = '<svg viewBox="0 0 32 32"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.5.7 4.9 2 7L3 29l6.6-2.2c2 1.1 4.2 1.7 6.4 1.7 7 0 12.7-5.6 12.7-12.6S23 3 16 3zm0 23.1c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1.3 1.3-3.8-.3-.4a10.4 10.4 0 0 1-1.6-5.7C5.4 9.9 10.1 5.3 16 5.3S26.6 9.9 26.6 15.7 21.9 26.1 16 26.1zm5.8-7.8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1-.3-.2-1.3-.5-2.5-1.6-.9-.8-1.6-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.5-.6.3-.5c.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.7 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'
SOC = {
 "Instagram":'<svg viewBox="0 0 24 24"><g fill="none" stroke="#fff" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></g><circle cx="17.2" cy="6.8" r="1.3"/></svg>',
 "Facebook":'<svg viewBox="0 0 24 24"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.9-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>',
 "LinkedIn":'<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg>',
}


def header(r, active):
    def a(href, label, key):
        cls = ' class="active"' if active == key else ""
        return f'<a href="{r}{href}"{cls}>{label}</a>'
    drop = "".join(f'<a href="{r}services/{c["slug"]}.html">{E(c["title"])}</a>' for c in CATS)
    who = "".join(f'<a href="{r}for/{x["slug"]}.html">{E(x["title"])}</a>' for x in AUDIENCES)
    draft = '<div class="draft-bar">Draft preview. Orange boxes mark details to fill in. They never show on the public site, and forms here don\'t send.</div>' if DRAFT else ""
    projects = f'<li>{a("projects.html","Projects","projects")}</li>' if DRAFT or SHOW_PROJECTS else ""
    return f'''<a class="skip" href="#main">Skip to content</a>{draft}
<div class="topbar"><div class="wrap"><span class="hide-sm">{E(SITE["area_line"])}. Remote services UK-wide.</span><span><a href="tel:{SITE["phone_intl"]}">{SITE["phone"]}</a> · <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></span></div></div>
<header class="site"><div class="wrap">
<a class="logo" href="{r}index.html"><img src="{r}assets/logo.svg" alt="Tectora Projects" width="183" height="52"></a>
<button class="nav-toggle" aria-label="Menu" aria-expanded="false">☰</button>
<nav class="main" aria-label="Main"><ul>
<li class="has-drop">{a("services/index.html","Services","services")}<div class="drop">{drop}<a href="{r}cost-guide.html">Price guide</a></div></li>
<li class="has-drop">{a("for/index.html","Who we help","for")}<div class="drop">{who}</div></li>
<li>{a("services/energy-upgrades.html","Energy upgrades","energy-upgrades")}</li>
<li>{a("services/epcs-landlords.html","EPCs","epcs-landlords")}</li>
<li>{a("guides/index.html","Guides","guides")}</li>
{projects}
<li>{a("about.html","About","about")}</li>
<li><a class="btn btn-primary btn-sm" href="{r}quote.html">Request a quote</a></li>
</ul></nav></div></header>'''

def footer(r):
    svc = "".join(f'<li><a href="{r}services/{c["slug"]}.html">{E(c["title"])}</a></li>' for c in CATS)
    who = "".join(f'<li><a href="{r}for/{x["slug"]}.html">{E(x["title"])}</a></li>' for x in AUDIENCES)
    soc = "".join(f'<a href="{SITE[k.lower()]}" aria-label="{k}" rel="noopener">{v}</a>' for k, v in SOC.items() if known(k.lower()))
    todo = [k for k in SOC if not known(k.lower())]
    soc_note = f'<p><mark class="todo">[{" and ".join(todo)} links, once the pages exist]</mark></p>' if DRAFT and todo else ""
    legal = legal_line()
    extra = "".join(f'<li><a href="{r}{u}">{t}</a></li>' for u, t, on in [("projects.html","Projects",SHOW_PROJECTS),("reviews.html","Reviews",SHOW_REVIEWS),("guides/index.html","Guides",True)] if on or DRAFT)
    return f'''<footer class="site"><div class="wrap">
<div class="foot-grid">
<div><img src="{r}assets/logo-white.svg" alt="Tectora Projects" width="183" height="52" style="height:52px;width:auto;margin-bottom:14px">
<p>Energy upgrades, design and project management. {E(SITE["area_line"])}. Remote services UK-wide.</p>
<div class="social">{soc}</div>{soc_note}</div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Who we help</h4><ul>{who}</ul><h4 style="margin-top:24px">Useful tools</h4><ul><li><a href="{r}retrofit-check.html">Home energy check</a></li><li><a href="{r}cost-guide.html">Price guide</a></li><li><a href="{r}faq.html">Questions and answers</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:{SITE["phone_intl"]}">{SITE["phone"]}</a></li><li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li><li><a href="https://wa.me/{SITE["wa"]}" rel="noopener">WhatsApp us</a></li><li><a href="{r}quote.html">Request a quote</a></li><li><a href="{r}areas/index.html">Areas we cover</a></li><li><a href="{r}about.html">About us</a></li>{extra}<li><a href="{r}partners.html">Join our trade network</a></li></ul></div>
</div>
<div class="legal">© <span data-year></span> {E(SITE["name"])}. {legal}<br>
<a href="{r}privacy.html">Privacy policy</a> · <a href="{r}terms.html">Terms</a>{"" if DRAFT else ' · <button type="button" class="linkish" data-cookies hidden>Cookie settings</button>'}<br>Photos on this site are stock images and don't show our own projects.</div>
</div></footer>
<div class="mbar"><a href="tel:{SITE["phone_intl"]}">Call</a><a href="https://wa.me/{SITE["wa"]}" rel="noopener">WhatsApp</a><a class="q" href="{r}quote.html">Request a quote</a></div>
<a class="wa-float" href="https://wa.me/{SITE["wa"]}?text={quote("Hi Tectora Projects, I'd like a quote for")}" aria-label="WhatsApp us" rel="noopener">{WA_SVG}</a>
<button class="to-top" aria-label="Back to top">↑</button>'''

def legal_line():
    s = f'{E(SITE["name"])} is a trading name of {E(SITE["legal_name"])}'
    if show("company_no"): s += f', registered in England and Wales, company no. {val("company_no")}'
    s += "."
    if show("reg_office"): s += f' Registered office: {val("reg_office")}.'
    if show("ico_no"): s += f' ICO registration: {val("ico_no")}.'
    return s

# Advert pages have no menu, so the only things to do are fill in the form, call or message
def landing_header(r):
    draft = '<div class="draft-bar">Draft preview. Forms here don\'t send.</div>' if DRAFT else ""
    return f'''<a class="skip" href="#main">Skip to content</a>{draft}
<header class="site"><div class="wrap"><a class="logo" href="{r}index.html"><img src="{r}assets/logo.svg" alt="Tectora Projects" width="183" height="52"></a>
<a class="btn btn-dark btn-sm wide-only" href="tel:{SITE["phone_intl"]}">Call {SITE["phone"]}</a></div></header>'''
def landing_footer(r, x):
    wa = f'https://wa.me/{SITE["wa"]}?text={quote("Hi, I would like to ask about: " + x["name"])}'
    return f'''<footer class="site slim"><div class="wrap"><div class="legal">© <span data-year></span> {E(SITE["name"])}. {legal_line()}<br>
<a href="mailto:{SITE["email"]}">{SITE["email"]}</a> · <a href="{r}privacy.html">Privacy policy</a> · <a href="{r}terms.html">Terms</a>{"" if DRAFT else ' · <button type="button" class="linkish" data-cookies hidden>Cookie settings</button>'}<br>Photos on this site are stock images and don't show our own projects.</div></div></footer>
<div class="mbar"><a href="tel:{SITE["phone_intl"]}">Call</a><a href="{wa}" rel="noopener">WhatsApp</a><a class="q" href="#check">{E(x["button"])}</a></div>
<a class="wa-float" href="{wa}" aria-label="WhatsApp us" rel="noopener">{WA_SVG}</a>'''

PAGES = []
def write(path, doc):
    dest = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f: f.write(doc)

def page(path, title, desc, body, active="", map_=False, schema=None, index=True, landing=None):
    depth = path.count("/")
    r = "/" if path == "404.html" and not DRAFT else "../" * depth
    full_title = f"{title} | {SITE['name']}" if title != SITE["name"] else "Draught-proofing, insulation and energy upgrades in London | Tectora Projects"
    canon = SITE["url"] + "/" + (path if path != "index.html" else "")
    leaflet_css = '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">' if map_ else ""
    leaflet_js = (f'<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script><script src="{r}assets/areas.js"></script>') if map_ else ""
    sch = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    robots = '<meta name="robots" content="noindex">' if DRAFT or not index or path in ("404.html", "thank-you.html", "message-sent.html") else ""
    write(path, f'''<!DOCTYPE html>
<html lang="en-GB"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full_title)}</title>
<meta name="description" content="{E(desc)}">{robots}
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(full_title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="{SITE['name']}"><meta property="og:locale" content="en_GB"><meta property="og:image" content="{SITE["url"]}/assets/share-2027.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Tectora Projects: warmer, less draughty homes in London, with a thermal-style illustration of a Victorian terrace"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#17241c">
<link rel="icon" href="{r}assets/favicon.png" type="image/png"><link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{r}assets/style.css">{leaflet_css}{sch}
</head><body{" data-draft" if DRAFT else f' data-ga="{SITE["ga_id"]}"'}>
{landing_header(r) if landing else header(r, active)}
<main id="main">
{body.replace("{R}", r)}
</main>
{landing_footer(r, landing) if landing else footer(r)}
<script src="{r}assets/coverage.js"></script>{leaflet_js}<script src="{r}assets/main.js"></script>
</body></html>''')
    if index and path not in ("404.html", "thank-you.html", "message-sent.html"): PAGES.append(path)

def redirect(old, new):
    """Keeps an old address working. GitHub Pages can't do real redirects, so this is an instant refresh."""
    if DRAFT or os.path.exists(os.path.join(OUT, old)): return
    to = SITE["url"] + "/" + new
    write(old, f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>Page moved | {SITE["name"]}</title><link rel="canonical" href="{to}"><meta http-equiv="refresh" content="0; url={to}"></head><body><p>This page has moved to <a href="{to}">{to}</a>.</p></body></html>')

def crumbs(*parts):
    return '<div class="crumbs"><a href="{R}index.html">Home</a>' + "".join(f' / <a href="{{R}}{u}">{E(t)}</a>' if u else f' / {E(t)}' for t, u in parts) + '</div>'
def hero(title, sub, cr="", extra="", pic=None):
    return f'{hero_open(pic)}{cr}<h1>{E(title)}</h1><p>{E(sub)}</p>{extra}{hero_close(pic)}'

def photo(name, cls="", eager=False, r="{R}"):
    w, h, alt, _ = PHOTOS[name]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="photo {cls}" src="{r}assets/photos/{name}.webp" width="{w}" height="{h}" alt="{E(alt)}" {load}>'
def hero_open(pic): return '<section class="page-hero"><div class="wrap">' if not pic else '<section class="page-hero has-photo"><div class="wrap"><div>'
def hero_close(pic): return '</div></section>' if not pic else f'</div>{photo(pic, eager=True)}</div></section>'

def cta_band(text="Tell us about your project", sub="Send the details and we'll reply with questions or a written quote."):
    return f'''<section class="section tight"><div class="wrap"><div class="band"><div><h2>{E(text)}</h2><p>{E(sub)}</p></div>
<div class="btn-row" style="margin:0"><a class="btn btn-primary" href="{{R}}quote.html">Request a quote</a><a class="btn btn-ghost" href="tel:{SITE["phone_intl"]}">Call {SITE["phone"]}</a></div></div></div></section>'''

def postcode_box(i="pc"):
    return f'''<div class="pc" data-postcode-check data-quote="{{R}}quote.html"><input id="{i}" type="text" placeholder="e.g. SW1A 1AA" aria-label="Postcode" autocomplete="postal-code"><button class="btn btn-dark" type="button">Check</button></div><div class="pc-result" role="status"></div>'''

def service_row(slug):
    c, i = ITEMS[slug]
    return f'<a class="srow" href="{{R}}{item_url(slug)}"><span><b>{E(i["name"])}</b><span>{E(i["desc"])}</span></span><span class="price">{E(i["price"])}</span></a>'
def group_html(c):
    out = ""
    for g, sub in c["groups"]:
        its = [i["slug"] for i in c["items"] if i["group"] == g]
        assert its, g
        out += f'<div class="sgroup"><div><h2>{E(g)}</h2>{f"<p>{E(sub)}</p>" if sub else ""}</div><div class="srows">{"".join(map(service_row, its))}</div></div>'
    return out

def cat_card(c):
    return f'<a class="card" href="{{R}}services/{c["slug"]}.html"><div class="icon">{icon(c["icon"])}</div><h3>{E(c["title"])}</h3><p>{E(c["short"])}</p><span class="more">See services</span></a>'
def cat_row(c):
    return f'<a class="srow catrow" href="{{R}}services/{c["slug"]}.html"><span><b>{E(c["title"])}</b></span><span>{E(c["short"])}</span></a>'
def quiet_strip():
    c = CAT["practical-works"]
    return f'<p class="quiet">We also take on <a href="{{R}}services/practical-works.html">practical works</a> in and around London, including decorating, flooring, repairs and strip-out.</p>'
def aud_cards():
    return "".join(f'<a class="card aud" href="{{R}}for/{x["slug"]}.html"><h3>{E(x["title"])}</h3><ul>{"".join(f"<li>{E(t)}</li>" for t in x["picks"])}</ul><span class="more">See what we do for you</span></a>' for x in AUDIENCES)

def faq_html(items):
    def ans(a):
        a = E(a)
        for k in ("insurer", "waste_no"):
            if not known(k): a = a.replace(E(SITE[k]), val(k))
        return a
    return "".join(f'<details><summary>{E(q)}</summary><div>{ans(a)}</div></details>' for q, a in items)

if not DRAFT and not known("form_id"): raise SystemExit("Set form_id in SITE first, or no enquiry will arrive.")
def form_open(name, subject):
    return f'''<form class="form-card" name="{name}" method="POST" action="https://forminit.com/f/{E(SITE["form_id"])}" enctype="multipart/form-data">
<input type="hidden" name="_subject" value="{subject}"><input type="text" name="_gotcha" class="hidden" tabindex="-1" autocomplete="off" aria-hidden="true"><noscript><p>This form needs JavaScript. Please email <a href="mailto:{SITE["email"]}">{SITE["email"]}</a> or call {SITE["phone"]}.</p></noscript>'''
def field(i, label, extra='type="text"', req=True, name=None):
    return f'<div class="field"><label for="{i}">{label}</label><input id="{i}" name="{name or i}" {extra}{" required" if req else ""}></div>'
def select(i, label, opts, name=None):
    return f'<div class="field"><label for="{i}">{label}</label><select id="{i}" name="{name or i}">{"".join(f"<option>{E(o)}</option>" for o in opts)}</select></div>'
def consent(i, text):
    return f'<div class="field"><label class="check" for="{i}"><input id="{i}" type="checkbox" name="consent" value="Yes" required> <span>{text} See our <a href="{{R}}privacy.html">privacy policy</a>.</span></label></div>'

# ---------------------------------------------------------------- pages
def home():
    e = CAT["energy-upgrades"]
    others = [c for c in MAIN if c["slug"] not in ("energy-upgrades", "ai-for-builders")]
    steps = [("Check","See where the heat is going and what's worth doing.","eco-check"),
             ("Plan","Put the measures in the right order, with drawings and costs.","whole-home-plan"),
             ("Do the work","We fit the smaller measures and manage installers for the bigger ones.","managed-upgrades"),
             ("Hand over","You get photos, receipts and any certificates in one pack.","")]
    st = "".join(f'<li><h3>{t}</h3><p>{d}</p>{f"""<a href="{{R}}{item_url(s)}">{E(ITEMS[s][1]["name"])}, {E(ITEMS[s][1]["price"][0].lower()+ITEMS[s][1]["price"][1:])}</a>""" if s else ""}</li>' for t, d, s in steps)
    first = [("draught-proofing","Stop cold air getting in around doors, windows, floors and the letterbox."),("loft-insulation","Bring a thin or bare loft up to 270 mm, with the hatch sealed."),
             ("eco-check","A review of your home that ranks each job and puts a cost beside it."),("epc","Selling or letting? Get your energy certificate at a fixed price.")]
    names = {"epc":"EPCs"}
    fc = "".join(f'<a class="card pcard" href="{{R}}{item_url(x)}">{photo(SERVICE_PHOTO[x])}<div><h3>{E(names.get(x, ITEMS[x][1]["name"]))}</h3><p>{E(d)}</p><p class="price">{E(ITEMS[x][1]["price"])}</p></div></a>' for x, d in first)
    proof = [("Prices up front","A guide price on almost every service"),("Written quotes","Agreed before any work starts"),("Registered waste carrier","Old materials taken away legally"),("A UK limited company",f'{SITE["legal_name"]}, no. {SITE["company_no"]}')]
    body = f'''
<section class="home-hero"><div class="wrap"><div class="txt">
<h1>A warmer, less draughty home in London</h1>
<p>Draught-proofing, loft insulation and whole-home energy plans, surveyed, priced in writing and finished properly. We also design extensions and manage building work.</p>
<div class="btn-row"><a class="btn btn-light" href="{{R}}quote.html">Request a quote</a><a class="btn btn-ghost" href="{{R}}retrofit-check.html">Try our energy check</a></div>
<p class="small">Or call <a href="tel:{SITE["phone_intl"]}">{SITE["phone"]}</a>. West London based, working across London and beyond.</p></div>
{photo("thermal-terrace","hero-pic",True)}</div></section>
<section class="proof"><div class="wrap">{"".join(f"<div><b>{E(a)}</b><span>{E(b)}</span></div>" for a, b in proof)}</div></section>
<section class="section"><div class="wrap"><h2>Where most homes should start</h2><div class="grid g4">{fc}</div><p style="margin-top:22px"><a href="{{R}}services/energy-upgrades.html">See all home energy upgrades</a></p><div class="grid g2" style="margin-top:34px">{start_cards()}</div></div></section>
<section class="section energy"><div class="wrap"><div class="split-even"><div><h2>Upgrade your home in the right order</h2><p class="lead">{E(e["intro"])}</p><div class="btn-row"><a class="btn btn-light" href="{{R}}services/energy-upgrades.html">See all energy services</a></div></div>
<img class="house-panel" src="{{R}}assets/house.svg" alt="Section drawing of a house, with insulation, solar panels and a heat pump shown in green" width="398" height="300" loading="lazy"></div>
<ol class="route">{st}</ol></div></section>
<section class="section"><div class="wrap"><h2>Who we help</h2><div class="grid g4">{aud_cards()}</div></div></section>
<section class="section alt"><div class="wrap split-even"><div><h2>One person responsible for your job</h2><p class="lead">Tectora Projects is led by Sam Heanon, who has a BEng in Civil Engineering and more than ten years' experience in rail, tunnelling and infrastructure.</p><p>You deal with Sam from the first call to handover. You get straight answers, a written price before work starts and photos of the finished work.</p><p><a href="{{R}}about.html">More about us</a></p></div>{photo("rooftops")}</div></section>
<section class="section"><div class="wrap"><h2>Our other services</h2><div class="srows">{"".join(map(cat_row, others + [CAT["ai-for-builders"]]))}</div>{quiet_strip()}</div></section>
<section class="section alt"><div class="wrap split-even"><div><h2>Based in West London, working UK-wide</h2><p class="lead">Surveys and on-site work cover the area outlined in red. Design, CAD, estimating, project paperwork and AI setup are done remotely, wherever you are.</p>
<label for="pc-home">Check your postcode for on-site work</label>{postcode_box("pc-home")}<p style="margin-top:16px"><a href="{{R}}areas/index.html">See every area we cover</a></p></div>
<div id="map" class="small" data-base="{{R}}"></div></div></section>
{f"""<section class="section"><div class="wrap"><h2>Projects and reviews</h2><div class="grid g3">{ph("Project photo or drawing, with a one-line summary.","ph-img")}{ph("Project photo or drawing. Your own house pack could be the first.","ph-img")}{ph("Real client review: first name, area, job type and a link to the original.","ph-img")}</div></div></section>""" if DRAFT else ""}
<section class="section"><div class="wrap"><h2>Latest guides</h2><div class="grid g3">{"".join(map(guide_card, GUIDES[:3]))}</div><p style="margin-top:22px"><a href="{{R}}guides/index.html">See all guides</a></p></div></section>
<section class="section"><div class="wrap narrow"><h2>Common questions</h2>{faq_html([DETAIL["draught-proofing"]["faqs"][2], DETAIL["loft-insulation"]["faqs"][0], FAQ_GENERAL[2], FAQ_GENERAL[3]])}<p><a href="{{R}}faq.html">More questions and answers</a></p></div></section>
{cta_band("Which room is the coldest?","Tell us, add a photo or two, and we'll reply with questions or a written quote.")}'''
    schema = graph({"@type":"HomeAndConstructionBusiness","@id":BIZ,"name":SITE["name"],"legalName":SITE["legal_name"],"url":SITE["url"]+"/","telephone":SITE["phone_intl"],"email":SITE["email"],"logo":SITE["url"]+"/assets/logo.png","image":SITE["url"]+"/assets/share-2027.jpg",
        "areaServed":[{"@type":"City","name":"London"},{"@type":"Country","name":"United Kingdom"}],"sameAs":[SITE[k] for k in ("facebook","instagram","linkedin") if known(k)],
        "description":"Draught-proofing, loft insulation, home energy checks, EPC C plans, building design and project management. West London based, working across London and beyond, with remote services UK-wide."},
        {"@type":"WebSite","url":SITE["url"]+"/","name":SITE["name"],"publisher":{"@id":BIZ}})
    page("index.html", SITE["name"], "Draught-proofing from £250, loft insulation from £400, energy checks and EPC help across London and beyond. Clear prices and a written quote first.", body, "home", map_=True, schema=schema)

def services():
    blocks = ""
    for c in CATS:
        rows = "".join(service_row(i["slug"]) for i in c["items"])
        blocks += f'<section class="catblock" id="{c["slug"]}"><div class="wrap"><div class="cathead"><div class="icon">{icon(c["icon"])}</div><h2><a href="{{R}}services/{c["slug"]}.html">{E(c["title"])}</a></h2><p>{E(c["short"])}</p></div><div class="srows">{rows}</div></div></section>'
    jump = "".join(f'<a href="#{c["slug"]}">{E(c["nav"])}</a>' for c in CATS)
    page("services/index.html","All services","Every Tectora Projects service with guide prices: energy upgrades, EPCs, design and planning, project management, CAD, estimating, AI for builders and practical works.",
         hero("All services","Choose a service to see what's included, who it's for and a guide price.",crumbs(("Services","")),f'<nav class="jump" aria-label="Service categories">{jump}</nav>') + blocks +
         f'<section class="section tight"><div class="wrap narrow"><h2>What we leave to registered specialists</h2><p>We bring in registered specialists for {REFER_OUT}. We coordinate them as part of your project.</p></div></section>' + cta_band(), "services")
    for c in CATS:
        if c.get("single"): continue
        extra = ""
        if c["slug"] == "energy-upgrades":
            extra = f'<section class="section alt"><div class="wrap split-even"><div><h2>Not sure where to start?</h2><p class="lead">Answer seven quick questions and get suggested next steps for your home.</p><a class="btn btn-primary" href="{{R}}retrofit-check.html">Take the home energy check</a><p style="margin-top:20px">Thinking of extending too? <a href="{{R}}{item_url("eco-extension-pack")}">Do both at once</a>.</p></div><div>{faq_html(FAQ_RETROFIT)}</div></div></section>'
        elif c["slug"] == "epcs-landlords":
            extra = f'<section class="section alt"><div class="wrap split-even"><div><h2>What the 2030 rule means</h2><p class="lead">Start with the homes rated D or below, and check which EPCs run out first.</p><p>Source: <a href="https://www.gov.uk/government/consultations/improving-the-energy-performance-of-privately-rented-homes-2025-update" rel="noopener">government response on GOV.UK</a>.</p></div><div>{faq_html([FAQ_RETROFIT[2], FAQ_RETROFIT[4]])}</div></div></section>'
        elif c["slug"] == "design":
            extra = f'<section class="section alt"><div class="wrap">{ph("Sample drawings: add pages from your own house pack here when it is finished.")}<div class="narrow" style="margin-top:24px"><h2>Common questions</h2>{faq_html([FAQ_GENERAL[0], FAQ_GENERAL[5], FAQ_GENERAL[7]])}</div></div></section>'
        elif c["slug"] == "project-management":
            extra = f'<section class="section alt"><div class="wrap split-even"><div><h2>What we charge to manage your works</h2><p>If we prepared your energy plan, that fee comes off the management fee.</p></div>{fee_table()}</div></section>'
        elif c["slug"] == "builder-support":
            extra = '<section class="section alt"><div class="wrap split-even"><div><h2>Prefer to do it yourself, faster?</h2><p class="lead">We can also set up AI assistants in your own accounts to draft quotes, replies and paperwork for you to approve.</p></div><div class="btn-row"><a class="btn btn-dark" href="{R}services/ai-for-builders.html">See AI for builders</a></div></div></section>'
        elif c["slug"] == "cad":
            extra = f'<section class="section alt"><div class="wrap split-even"><div><h2>Need a drawing that isn\'t listed?</h2><p class="lead">Tell us what it\'s for and send whatever you have, even a photo of a sketch. If we can draw it, we\'ll give you a price. If it needs another specialist, we\'ll say so.</p><a class="btn btn-primary" href="{quote_link("{R}","Something else")}">Ask about a drawing</a></div><div><h3>What to send us</h3><ul class="tick"><li>Photos of the space, one from each corner</li><li>Wall lengths, ceiling height, doors and windows</li><li>Any old plans, sketches or estate agent floor plans</li><li>What you want to change, and when you need it</li></ul></div></div><div class="wrap">{ph("Two or three sample CAD drawings, such as pages from your own house.")}</div></section>'
        t, dsc = SEO.get(c["slug"], (c["title"], c["short"]))
        page(f'services/{c["slug"]}.html', t, dsc,
             hero(c["title"], c["intro"], crumbs(("Services","services/index.html"),(c["title"],"")), f'<div class="btn-row"><a class="btn btn-primary" href="{{R}}quote.html">Request a quote</a></div>', pic=CAT_PHOTO.get(c["slug"])) +
             f'<section class="section"><div class="wrap">{group_html(c)}<p class="note">Guide prices are typical starting points. You get a written quote before any work starts.</p></div></section>' + extra + cta_band(),
             c["slug"] if c["slug"] in ("energy-upgrades","epcs-landlords") else "services",
             schema=graph(crumb_schema(("Services","services/index.html"),(c["title"],f'services/{c["slug"]}.html'))))
        for i in c["items"]: service_page(c, i)

BIZ = SITE["url"] + "/#business"
def crumb_schema(*parts):
    items = [("Home", "")] + list(parts)
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":n,"name":t,"item":f'{SITE["url"]}/{u}'} for n, (t, u) in enumerate(items, 1)]}
def graph(*x): return {"@context":"https://schema.org","@graph":list(x)}
def service_schema(name, desc, path, mode="site"):
    return {"@type":"Service","name":name,"description":desc,"url":f'{SITE["url"]}/{path}',"areaServed":"London" if mode in ("site","partly") else "United Kingdom",
            "provider":{"@type":"HomeAndConstructionBusiness","@id":BIZ,"name":SITE["name"],"url":SITE["url"]+"/","telephone":SITE["phone_intl"]}}
def blocks_html(blocks):
    return "".join(f'<h2>{E(h)}</h2>' + "".join(f"<p>{E(x)}</p>" for x in ps) + "".join(fig) + (f'<ul class="tick">{"".join(f"<li>{E(x)}</li>" for x in ls)}</ul>' if ls else "") for h, ps, ls, *fig in blocks)
def sources_html(src, checked=UPDATED):
    return f'<p class="note">Sources: {", ".join(f"""<a href="{u}" rel="noopener">{E(t)}</a>""" for t, u in src)}. Checked {datetime.date.fromisoformat(checked):%B %Y}.</p>' if src else ""
def guide_links(slug):
    g = [x for x in GUIDES if slug in x["services"]]
    return f'<p>Read more: {", ".join(f"""<a href="{{R}}guides/{x["slug"]}.html">{E(x["title"])}</a>""" for x in g)}.</p>' if g else ""

def fee_table():
    return '<div class="table-wrap"><table class="table"><thead><tr><th>Value of the works</th><th>Our fee</th></tr></thead><tbody>' + "".join(f"<tr><td>{E(a)}</td><td><b>{E(b)}</b></td></tr>" for a, b in FEES) + "</tbody></table></div>"

HOW = {"site":["Send photos or book a visit","Get a fixed written quote","We carry out the work and protect your home","You get photos and any paperwork"],
       "remote":["Send your files or brief","Agree a price and delivery date","Review the draft","Receive the final files"],
       "partly":["Start with a call and a remote review","We visit or survey where needed","We prepare and manage the work","You get all the documents at handover"]}
HOW["world"] = HOW["remote"]
def service_page(c, i):
    same = [o for o in c["items"] if o is not i and o["group"] == i["group"]]
    others = (same + [o for o in c["items"] if o is not i and o not in same])[:3]
    fees = i["note"] == "FEES"
    note = f'<p class="info">{E(i["note"])}</p>' if i["note"] and not fees else ""
    pic = SERVICE_PHOTO.get(i["slug"])
    d = DETAIL.get(i["slug"])
    detail = f'''<section class="section alt"><div class="wrap narrow prose">{blocks_html(d["blocks"])}</div></section>
<section class="section"><div class="wrap narrow"><h2>Common questions</h2>{faq_html(d["faqs"])}{guide_links(i["slug"])}{sources_html(d["sources"])}</div></section>''' if d else ""
    body = f'''{hero_open(pic)}{crumbs(("Services","services/index.html"),(c["title"],f'services/{c["slug"]}.html'),(i["name"],""))}
<h1>{E(i["name"])}</h1><p>{E(i["desc"])}</p><div>{tag(i["mode"])}</div>
<div class="btn-row"><a class="btn btn-primary" href="{quote_link("{R}", i["name"])}">Get a quote for this</a><a class="btn btn-ghost" href="https://wa.me/{SITE["wa"]}?text={quote("Hi, I'm interested in: " + i["name"])}">Ask on WhatsApp</a></div>{hero_close(pic)}
<section class="section"><div class="wrap split-even top">
<div><h2>What's included</h2><ul class="tick">{"".join(f"<li>{E(x)}</li>" for x in i["includes"])}</ul>
<h3>Who it's for</h3><p>{E(i["who"])}</p>{note}</div>
<div><div class="card"><h3>Guide price</h3><p class="bigprice">{E(i["price"])}</p>{fee_table() if fees else ""}<p class="note">Your written quote confirms the exact price before any work starts.</p>
<h3>How it works</h3><ol class="plain">{"".join(f"<li>{E(h)}</li>" for h in HOW[i["mode"]])}</ol></div>
{ph("Photo or sample drawing for this service.")}</div>
</div></section>{detail}
<section class="section alt"><div class="wrap"><h2>Often booked with this</h2><div class="srows">{"".join(service_row(o["slug"]) for o in others)}</div></div></section>{cta_band()}'''
    path = f'services/{c["slug"]}/{i["slug"]}.html'
    local = i["mode"] == "site" and "London" not in i["name"]
    t, dsc = SEO.get(i["slug"], (i["name"] + (" in London" if local else ""), i["desc"]))
    page(path, t, dsc, body, "services", schema=graph(service_schema(i["name"], i["desc"], path, i["mode"]),
         crumb_schema(("Services","services/index.html"),(c["title"],f'services/{c["slug"]}.html'),(i["name"],path))))

def ai_page():
    c = CAT["ai-for-builders"]
    jobs = "".join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(d)}</td></tr>' for a, b, d in AI_JOBS)
    packs = "".join(f'<div class="pack{" main" if i["slug"] in ("ai-sole-trader","ai-small-builder") else ""}" id="{i["slug"]}"><h3>{E(i["name"])}</h3><p class="bigprice">{E(i["price"])}</p><p>{E(i["desc"])}</p></div>' for i in c["items"])
    steps = "".join(f'<li><h3>{E(t)}</h3><p>{E(d)}</p></li>' for t, d in AI_STEPS)
    rules = "".join(f'<div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in AI_RULES)
    cal = f'<p><a class="btn btn-dark" href="{SITE["booking_url"]}">Choose a time online</a></p>' if known("booking_url") else ph("Booking calendar link, such as a Google Calendar appointment page. Until it is added, the form asks for a preferred time.")
    tasks = ["Quotes","Enquiries and replies","Invoices and payment reminders","Programmes and schedules","Client updates","Site photos and certificates","Marketing","Not sure yet"]
    size = ["Just me","2 to 5 people","6 to 15 people","More than 15 people"]
    body = f'''
<section class="page-hero ai-hero"><div class="wrap split-even"><div>{crumbs(("Services","services/index.html"),(c["title"],""))}
<h1>AI office help for builders and trades</h1>
<p>We set up AI assistants for sole traders and small builders. They draft your quotes, replies and invoices inside your own accounts. You check everything before it goes out.</p>
<div class="btn-row"><a class="btn btn-primary" href="#book-a-call">Book a 15-minute call</a><a class="btn btn-ghost" href="#waiting-list">Join the waiting list</a></div>
<p class="small">This is a new service. We're starting with a small number of builders.</p></div>
<div class="demo" role="group" aria-label="Example of a drafted reply"><p class="cap">Example, with a made-up enquiry</p>
<div class="msg in"><b>New enquiry, 7:42pm</b>Hi, looking for a price to take down a wall between our kitchen and diner. Hoping to start in March. Priya</div>
<div class="msg out"><b>Draft reply, ready for you to check</b>Hi Priya, thanks for getting in touch. March should be possible. Before I can price it, do you know if the wall is structural, and could you send two photos? I can call on Tuesday at 5pm or Wednesday at 8am. Which suits you?</div>
<div class="acts"><span>Approve</span><span>Edit</span><span>Not now</span></div></div></div></section>
<section class="section"><div class="wrap"><h2>What it can take off your desk</h2><div class="table-wrap"><table class="table stack"><thead><tr><th>Job</th><th>What the assistant does</th><th>What stays with you</th></tr></thead><tbody>{jobs}</tbody></table></div>
{ph("Short video or screenshots of your own system working. Add this once yours is set up.")}</div></section>
<section class="section alt"><div class="wrap"><h2>How it works</h2><ol class="route five">{steps}</ol></div></section>
<section class="section"><div class="wrap"><h2>Prices</h2><p class="lead">Start small. The audit fee comes off your setup if you go ahead.</p><div class="packs">{packs}</div><p class="note">Guide prices, confirmed in writing before we start. Software subscriptions are separate and paid by you to the provider.</p></div></section>
<section class="section energy"><div class="wrap"><h2>The rules we work to</h2><div class="rules">{rules}</div></div></section>
<section class="section"><div class="wrap split-even top">
<div id="book-a-call"><h2>Book a 15-minute call</h2><p>Tell us when suits you and we'll confirm the time.</p>{cal}
{form_open("ai-call","AI setup: 15-minute call request")}<input type="hidden" name="form" value="AI setup call">
{field("call-name","Your name",'type="text" autocomplete="name"',name="name")}{field("call-phone","Phone",'type="tel" autocomplete="tel"',name="phone")}{field("call-email","Email",'type="email" autocomplete="email"',name="email")}
<div class="row">{field("call-trade","Your trade",'type="text" placeholder="e.g. Loft conversions"',name="trade")}{select("call-size","Size of business",size,"business_size")}</div>
{select("call-task","What takes up most of your time?",tasks,"biggest_task")}
{field("call-time","Best days and times for a call",'type="text" placeholder="e.g. Weekdays after 5pm"',name="preferred_time")}
{consent("call-consent","I agree to Tectora Projects using these details to arrange and follow up this call.")}
<button class="btn btn-primary" type="submit">Request my call</button></form></div>
<div id="waiting-list"><h2>Join the waiting list</h2><p>Not ready yet? We'll email you when more places open.</p>
{form_open("ai-waiting-list","AI setup: waiting list")}<input type="hidden" name="form" value="AI waiting list">
{field("wait-name","Your name",'type="text" autocomplete="name"',name="name")}{field("wait-email","Email",'type="email" autocomplete="email"',name="email")}
{field("wait-trade","Your trade",'type="text"',req=False,name="trade")}{select("wait-size","Size of business",size,"business_size")}
{consent("wait-consent","I agree to Tectora Projects emailing me about AI setup for builders. I can ask to be removed at any time.")}
<button class="btn btn-dark" type="submit">Join the waiting list</button></form></div>
</div></section>
<section class="section alt"><div class="wrap narrow"><h2>Questions builders ask</h2>{faq_html(AI_FAQ)}</div></section>'''
    page(f'services/{c["slug"]}.html', c["title"], "AI assistants for sole traders and small builders, set up in your own accounts to draft quotes, replies and invoices. Book a 15-minute call.", body, c["slug"])

def audiences():
    page("for/index.html","Who we help","Tectora Projects services for homeowners, landlords and agents, builders and trades, and small businesses.",
         hero("Who we help","Choose the one that sounds like you to see the services that fit.",crumbs(("Who we help",""))) + f'<section class="section"><div class="wrap"><div class="grid g4">{aud_cards()}</div></div></section>' + cta_band(), "for")
    for x in AUDIENCES:
        g = "".join(f'<div class="sgroup"><div><h2>{E(t)}</h2></div><div class="srows">{"".join(map(service_row, sl))}</div></div>' for t, sl in x["groups"])
        start = {"homeowners":start_cards(["warmer-homes.html"]),"landlords-agents":start_cards(["landlord-epc-c.html"])}.get(x["slug"],"")
        page(f'for/{x["slug"]}.html', x["h1"], x["line"], hero(x["h1"], x["line"], crumbs(("Who we help","for/index.html"),(x["title"],"")), '<div class="btn-row"><a class="btn btn-primary" href="{R}quote.html">Request a quote</a><a class="btn btn-ghost" href="{R}services/index.html">See all services</a></div>') +
             f'<section class="section"><div class="wrap">{start}{g}{ph("A short review or project from this type of client.")}</div></section>' + cta_band(), "for")

def areas():
    lst = lambda z: "".join(f'<li><a href="{{R}}areas/{slugify(n)}.html">{E(n)}</a></li>' for n, zz, t in AREAS if zz == z)
    body = hero("Areas we cover",SITE["area_line"] + ". Remote services are available anywhere in the UK.",crumbs(("Areas",""))) + f'''
<section class="section"><div class="wrap"><div id="map" data-base="{{R}}"></div><div class="legend"><span><i></i>Our area for surveys and on-site work</span></div></div></section>
<section class="section alt"><div class="wrap split-even top">
<div><h2>Do we cover you?</h2><p>Enter your postcode to check for on-site work. Design, CAD, estimating and AI setup are available UK-wide.</p>{postcode_box("pc-areas")}</div>
<div><h3>London</h3><ul class="area-list">{lst("london")}</ul><h3 style="margin-top:20px">Beyond London</h3><ul class="area-list">{lst("outer")}</ul></div></div></section>{cta_band()}'''
    page("areas/index.html","Areas we cover","West London based, working across every London borough and beyond, with remote design, CAD and estimating UK-wide.", body, "areas", map_=True)
    pick = ["draught-proofing","loft-insulation","eco-check","epc-c-plan","planning-pack"]
    for n, z, towns in AREAS:
        tl = ", ".join(towns[:-1]) + " and " + towns[-1] if len(towns) > 1 else towns[0]
        body = hero(f"Energy upgrades, design and project management in {n}", f"For homeowners, landlords and businesses in {tl}.", crumbs(("Areas","areas/index.html"),(n,""))) + f'''
<section class="section"><div class="wrap split-even top"><div><h2>Popular services in {E(n)}</h2><div class="srows">{"".join(map(service_row, pick))}</div>
<p style="margin-top:18px"><a href="{{R}}services/index.html">See all services</a></p>
<div class="btn-row"><a class="btn btn-primary" href="{{R}}quote.html?area={quote(n)}">Get a quote in {E(n)}</a></div>
{ph(f"A local project or review from {E(n)}.")}</div>
<div><div id="map" class="small" data-focus="{E(n)}" data-base="{{R}}"></div><label for="pc-area" style="margin-top:20px">Check your postcode</label>{postcode_box("pc-area")}</div></div></section>
<section class="section alt"><div class="wrap"><h2>All our services</h2><div class="grid g3">{"".join(map(cat_card, CATS))}</div></div></section>{cta_band(f"Planning work in {n}?")}'''
        page(f"areas/{slugify(n)}.html", f"Energy upgrades and design in {n}", f"Home energy upgrades, EPC C plans, planning drawings and project management in {tl}.", body, "areas", map_=True, index=INDEX_AREAS)

def quote_page():
    opts = "".join(f'<optgroup label="{E(c["title"])}">' + "".join(f'<option value="{E(i["name"])}">{E(i["name"])}</option>' for i in c["items"]) + '</optgroup>' for c in CATS)
    files = "".join(f'<input type="file" id="file{n}" name="file{n}" accept="image/*,.pdf" aria-label="File {n}">' for n in (1,2,3))
    body = hero("Request a quote","Tell us about your project. Photos and drawings help us give a more accurate price.",crumbs(("Quote",""))) + f'''
<section class="section"><div class="wrap quote-grid">
{form_open("quote","New quote request - Tectora Projects website")}
<div class="field"><label for="service">Service</label><select id="service" name="service" required><option value="">Choose a service</option>{opts}<option value="Something else">Something else, or not sure</option></select></div>
<div class="row">{field("name","Your name",'type="text" autocomplete="name"')}{field("phone","Phone",'type="tel" autocomplete="tel"')}</div>
<div class="row">{field("email","Email",'type="email" autocomplete="email"')}<div class="field"><label for="postcode-field">Postcode of the job</label><input id="postcode-field" name="postcode" autocomplete="postal-code"><div class="hint">Not needed for remote services.</div></div></div>
<div class="row">{select("who","I am a",["Homeowner","Landlord","Letting or estate agent","Builder or tradesperson","Small business","Other"],"client_type")}{select("ptype","Property type",["House","Flat","HMO or several lets","Commercial","New build or plot","Not applicable"],"property_type")}</div>
<div class="row">{select("budget","Rough budget",["Not sure yet","Under £500","£500 to £2,000","£2,000 to £10,000","£10,000 to £50,000","Over £50,000"])}{select("when","When would you like to start?",["As soon as possible","Within a month","1 to 3 months","Just planning ahead"],"timescale")}</div>
<div class="field"><label for="details">Project details</label><textarea id="details" name="details" rows="6" required placeholder="What needs doing, sizes, deadlines and anything we should know"></textarea></div>
<fieldset class="field files"><legend>Photos or drawings (optional, up to 3 files, 20 MB in total)</legend>{files}</fieldset>
{select("contact","Best way to contact you",["Phone call","WhatsApp","Email"],"contact_pref")}
{consent("consent","I agree to Tectora Projects using these details to respond to my enquiry.")}
<button class="btn btn-primary" type="submit">Send my enquiry</button>
</form>
<aside><div class="card"><h3>Prefer to talk?</h3><p><a class="btn btn-dark wide" href="tel:{SITE["phone_intl"]}">Call {SITE["phone"]}</a></p><p><a class="btn btn-line wide" href="https://wa.me/{SITE["wa"]}">WhatsApp us</a></p><p class="note">Or email <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p></div>
<div class="card" style="margin-top:20px"><h3>What happens next</h3><ol class="plain"><li>We read your enquiry and look at any photos</li><li>We call or message with questions</li><li>We visit, or review it remotely</li><li>You get a written quote</li></ol></div></aside>
</div></section>'''
    page("quote.html","Request a quote","Request a written quote for energy upgrades, design, CAD, estimating or project management.", body)
    for sent in ("thank-you.html", "message-sent.html"): page(sent,"Thank you","Your details have been sent.", hero("Thank you, we've got your details","We'll be in touch soon. If it's urgent, please call.") + f'<section class="section"><div class="wrap"><div class="btn-row"><a class="btn btn-dark" href="tel:{SITE["phone_intl"]}">Call {SITE["phone"]}</a><a class="btn btn-primary" href="{{R}}index.html">Back to home</a></div></div></section>')

def about():
    cred = []
    if show("company_no"): cred.append(("Company number", val("company_no")))
    if show("insurer"): cred.append(("Insurance", val("insurer")))
    cred.append(("Waste", "Registered waste carrier" + (f', {val("waste_no")}' if show("waste_no") else "")))
    if show("ico_no"): cred.append(("Data protection", f'ICO registration {val("ico_no")}'))
    cred.append(("Background", "BEng in Civil Engineering, and more than ten years in rail, tunnelling and infrastructure"))
    if DRAFT: cred.append(("Energy qualifications", '<mark class="todo">[add the EPC, retrofit assessor and retrofit coordinator scheme names and numbers only once each one is held]</mark>'))
    body = hero("About Tectora Projects","We plan it properly, price it clearly and see it through to handover.",crumbs(("About",""))) + f'''
<section class="section"><div class="wrap split-even"><div><h2>An engineering background, applied to homes</h2>
<p class="lead">Tectora Projects is led by Sam Heanon, who has a BEng in Civil Engineering and more than ten years' experience in rail, tunnelling and infrastructure.</p>
<p>Alongside that work, Sam has managed residential projects and refurbishments in recent years. Your home gets the same discipline as a major project: accurate drawings, a realistic programme and work checked at every stage.</p>
<p>We bring energy upgrades, design and project management together, so you have one point of contact from first survey to handover.</p>
{ph("Sam to check this biography.")}</div><div>{ph("Professional photo of Sam.","ph-img")}{"" if DRAFT else '<img class="house-panel" src="{R}assets/house.svg" alt="Section drawing of a house with energy upgrades shown in green">'}</div></div></section>
<section class="section alt"><div class="wrap"><h2>What you can expect</h2><div class="rules dark">
<div><h3>Clear prices</h3><p>Written quotes that say what's included and what isn't.</p></div>
<div><h3>Honest advice</h3><p>If you don't need something, we'll say so. If it isn't for us, we'll point you to the right specialist.</p></div>
<div><h3>Regular updates</h3><p>A weekly photo report while your project is on site.</p></div>
<div><h3>Paperwork done properly</h3><p>Drawings, certificates and warranties in one pack at the end.</p></div></div></div></section>
<section class="section"><div class="wrap narrow"><h2>Company details</h2><table class="table stack"><tbody>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in cred)}</tbody></table></div></section>{cta_band()}'''
    page("about.html","About us","Tectora Projects is led by Sam Heanon, BEng Civil Engineering, with more than ten years in infrastructure. Energy upgrades, building design and project management.", body, "about")

def plain_table(head, rows, total=False):
    return '<div class="table-wrap"><table class="table"><thead><tr>' + "".join(f'<th scope="col">{E(h)}</th>' for h in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in row) + "</tr>" for row in rows) + "</tbody></table></div>"

def landing_pages():
    for x in LANDING:
        k, label, opts = x["extra"]; w, p, ex = x["why"], x["price"], x["example"]
        form = f'''{form_open("landing", x["subject"])}<input type="hidden" name="service" value="{E(x["name"])}">
<h2>{E(x["form_title"])}</h2><p class="note">Free to ask. We'll call or message you back.</p>
{field("name","Your name",'type="text" autocomplete="name"')}{field("phone","Phone",'type="tel" autocomplete="tel"')}
{field("email","Email (optional)",'type="email" autocomplete="email"',req=False)}{field("postcode","Postcode of the property",'type="text" autocomplete="postal-code"')}
{select(k,label,opts)}{consent("consent","I agree to Tectora Projects using these details to respond to my enquiry.")}
<button class="btn btn-primary wide" type="submit">{E(x["button"])}</button></form>'''
        example = f'''<section class="section"><div class="wrap narrow"><h2>{E(ex["title"])}</h2><p class="lead">{E(ex["lead"])}</p><p class="info"><b>{E(ex["tag"])}</b></p>{plain_table(ex["head"],ex["rows"])}<p class="note">{E(ex["note"])}</p></div></section>''' if ex else ""
        body = f'''<section class="home-hero landing"><div class="wrap"><div class="txt"><h1>{E(x["h1"])}</h1><p>{E(x["sub"])}</p>
<div class="btn-row"><a class="btn btn-dark" href="#check">{E(x["button"])}</a></div><p class="small">{E(SITE["area_line"])}.</p><ul class="tick wide-only">{"".join(f"<li>{E(t)}</li>" for t in x["points"])}</ul></div><div id="check">{form}</div></div></section>
<section class="section energy"><div class="wrap"><h2>{E(x["steps_title"])}</h2><ol class="route three">{"".join(f"<li><h3>{E(a)}</h3><p>{E(b)}</p></li>" for a, b in x["steps"])}</ol></div></section>
<section class="section"><div class="wrap split-even"><div><h2>{E(w["title"])}</h2>{"".join(f"<p>{E(t)}</p>" for t in w["ps"])}<ul class="tick">{"".join(f"<li>{E(t)}</li>" for t in w["ls"])}</ul></div>{photo(w["photo"])}</div></section>
<section class="section alt"><div class="wrap narrow"><h2>{E(p["title"])}</h2><p class="lead">{E(p["lead"])}</p>{plain_table(p["head"],p["rows"])}<p class="note">{E(p["note"])}</p></div></section>
{example}
<section class="section{"" if not ex else " alt"}"><div class="wrap narrow"><h2>Common questions</h2>{faq_html(x["faqs"])}{sources_html(x["sources"])}</div></section>
<section class="section energy"><div class="wrap narrow"><h2>{E(x["end"][0])}</h2><p class="lead">{E(x["end"][1])}</p><div class="btn-row"><a class="btn btn-light" href="#check">{E(x["button"])}</a><a class="btn btn-ghost" href="tel:{SITE["phone_intl"]}">Call {SITE["phone"]}</a></div></div></section>'''
        page(x["path"], x["title"], x["desc"], body, index=False, landing=x)

def start_cards(paths=None):
    """Links to the advert pages, used on the home page and the matching "who we help" pages."""
    return "".join(f'<a class="card start" href="{{R}}{x["path"]}"><h3>{E(x["card"][0])}</h3><p>{E(x["card"][1])}</p><span class="more">{E(x["button"])}</span></a>' for x in LANDING if not paths or x["path"] in paths)

def optional_pages():
    if DRAFT or SHOW_PROJECTS:
        page("projects.html","Projects","Energy, design and refurbishment projects by Tectora Projects.", hero("Projects","Drawings, upgrades and finished work.",crumbs(("Projects",""))) +
             f'<section class="section"><div class="wrap"><div class="grid g3">{ph("House design pack: plans, 3D views and schedule from your own house.","ph-img")}{ph("Energy upgrade: before and after, with the measures used.","ph-img")}{ph("CAD sample, with client details removed.","ph-img")}{ph("Empty rental refresh: before and after.","ph-img")}{ph("Extension drawings.","ph-img")}{ph("AI setup: your own system.","ph-img")}</div></div></section>' + cta_band(), "projects")
    if DRAFT or SHOW_REVIEWS:
        page("reviews.html","Reviews","Client reviews of Tectora Projects.", hero("Reviews","Feedback from our clients.",crumbs(("Reviews",""))) +
             f'<section class="section"><div class="wrap"><div class="grid g3">{ph("Real review: quote, first name, area, job type and a link to the original.")*3}</div></div></section>' + cta_band())

def guide_date(g): return g.get("date", UPDATED)
def guide_card(g, new=False):
    d = datetime.date.fromisoformat(guide_date(g))
    return f'<a class="card pcard{" newest" if new else ""}" href="{{R}}guides/{g["slug"]}.html">{photo(g["photo"])}<div><p class="gdate">{"Newest guide, " if new else ""}<time datetime="{d}">{d.day} {d:%B %Y}</time></p><h3>{E(g["title"])}</h3><p>{E(g["desc"])}</p><span class="more">Read the guide</span></div></a>'

def guides():
    """Add a guide at the top of GUIDES with its own date and it becomes the newest here and on the home page."""
    page("guides/index.html","Home energy guides","Plain guides to draught-proofing costs, loft insulation and EPC C for homeowners and landlords, with sources.",
         hero("Guides","Straight answers on warmer homes, insulation and EPCs, with the sources shown.",crumbs(("Guides",""))) + f'<section class="section"><div class="wrap">{guide_card(GUIDES[0], True)}<div class="grid g3">{"".join(map(guide_card, GUIDES[1:]))}</div></div></section>' + cta_band(), "guides")
    for g in GUIDES:
        path, day = f'guides/{g["slug"]}.html', guide_date(g)
        rel = next((x for x in GUIDES if x["slug"] == g.get("related")), None)
        more = f'<p>{E(g["related_text"])} <a href="{{R}}guides/{rel["slug"]}.html">{E(rel["title"])}</a></p>' if rel else ""
        body = hero(g["title"], g["desc"], crumbs(("Guides","guides/index.html"),(g["title"],"")), pic=g["photo"]) + f'''<section class="section"><div class="wrap narrow prose">{blocks_html(g["blocks"])}{more}{sources_html(g["sources"], day)}<p class="note">General guidance, not advice on a particular home.</p></div></section>
<section class="section alt"><div class="wrap"><h2>How we can help</h2><div class="srows">{"".join(map(service_row, g["services"]))}</div></div></section>''' + cta_band()
        page(path, g.get("seo", g["title"]), g["desc"], body, "guides", schema=graph(
            {"@type":"Article","headline":g["title"],"description":g["desc"],"image":f'{SITE["url"]}/assets/photos/{g["photo"]}.webp',"datePublished":day,"dateModified":day,"mainEntityOfPage":f'{SITE["url"]}/{path}',
             "author":{"@type":"Organization","name":SITE["name"],"url":SITE["url"]+"/"},"publisher":{"@id":BIZ}},
            crumb_schema(("Guides","guides/index.html"),(g["title"],path))))

def faq_page():
    body = hero("Questions and answers","How we work, planning, payments, energy upgrades and EPCs.",crumbs(("Questions and answers",""))) + f'<section class="section"><div class="wrap narrow"><h2>How we work</h2>{faq_html(FAQ_GENERAL)}<h2 style="margin-top:40px">Energy upgrades and EPCs</h2>{faq_html(FAQ_RETROFIT)}<p>Asking about AI setup? See the <a href="{{R}}services/ai-for-builders.html">AI for builders</a> page.</p></div></section>' + cta_band("Still have a question?","Call, WhatsApp or send the form and we'll get back to you.")
    page("faq.html","Questions and answers","Answers about quotes, planning permission, payments, retrofit funding and EPC C.", body, "faq")

def energy_check():
    def q(name, label, opts):
        o = "".join(f'<label><input type="radio" name="{name}" value="{v}" required><span>{E(t)}</span></label>' for v, t in opts)
        return f'<fieldset class="q"><legend>{E(label)}</legend><div class="opts">{o}</div></fieldset>'
    quiz = (q("owner","Are you a homeowner or a landlord?",[("owner","Homeowner"),("landlord","Landlord")]) +
            q("type","What type of property is it?",[("house","House"),("flat","Flat"),("bungalow","Bungalow")]) +
            q("age","Roughly when was it built?",[("pre1930","Before 1930"),("1930-1975","1930 to 1975"),("1976-2000","1976 to 2000"),("post2000","After 2000")]) +
            q("epc","What's the EPC rating?",[("AB","A or B"),("CD","C or D"),("EFG","E, F or G"),("unknown","Don't know")]) +
            q("loft","How much loft insulation is there?",[("good","270 mm or more"),("thin","Thin or patchy"),("none","None, or no loft access"),("unknown","Don't know")]) +
            q("windows","What are the windows like?",[("double","Double glazed"),("single","Single glazed"),("mixed","Mixed")]) +
            q("draughts","Do you notice draughts?",[("yes","Yes, a lot"),("some","Some"),("no","Not really")]))
    body = hero("Home energy check","Seven quick questions, then suggested next steps for a warmer home. It takes about a minute.",crumbs(("Energy upgrades","services/energy-upgrades.html"),("Energy check",""))) + f'''
<section class="section"><div class="wrap narrow"><form id="quiz" class="quiz form-card" data-quote="{{R}}quote.html">{quiz}<button class="btn btn-primary" type="submit">Show my suggestions</button></form>
<div id="quiz-result" class="card" style="margin-top:24px"></div>
<p class="note" style="margin-top:16px">You can look up your EPC rating free on the government's <a href="https://www.gov.uk/find-energy-certificate" rel="noopener">find an energy certificate</a> service.</p></div></section>'''
    page("retrofit-check.html","Home energy check","Free one-minute home energy check: find out which insulation, draught-proofing and retrofit measures suit your home.", body, "energy-upgrades")

def cost_guide():
    rows = "".join(f'<tbody><tr class="cat"><th colspan="3" scope="rowgroup">{E(c["title"])}</th></tr>' + "".join(f'<tr><td><a href="{{R}}{item_url(i["slug"])}">{E(i["name"])}</a></td><td>{MODE[i["mode"]][1]}</td><td>{E(i["price"])}</td></tr>' for i in c["items"]) + '</tbody>' for c in CATS)
    page("cost-guide.html","Price guide","Guide prices for energy upgrades, EPCs, design, CAD, estimating, project management and AI setup.",
         hero("Price guide","Typical prices for every service. You get a written quote before any work starts.",crumbs(("Price guide",""))) + f'''
<section class="section"><div class="wrap"><div class="btn-row no-print" style="margin:0 0 20px"><button class="btn btn-dark" onclick="window.print()">Print or save as PDF</button><a class="btn btn-primary" href="{{R}}quote.html">Get an exact quote</a></div>
<div class="table-wrap"><table class="table prices"><thead><tr><th>Service</th><th>How it's done</th><th>Guide price</th></tr></thead>{rows}</table></div>
<p class="note" style="margin-top:14px">Guides, not quotes. Council, building control and software fees are separate. Specialist work is carried out by qualified professionals we appoint.</p></div></section>''', "services")

def partners():
    body = hero("Join our trade network","We're looking for reliable, insured trades and installers across London and beyond.",crumbs(("Trade network",""))) + f'''
<section class="section"><div class="wrap narrow"><p class="lead">We need insulation and MCS installers, electricians, plumbers, Gas Safe engineers, plasterers, carpenters, roofers and surveyors. We ask for proof of insurance and any registrations before we send work.</p>
{form_open("trade-partner","New trade partner sign-up - Tectora Projects website")}
<div class="row">{field("tp-name","Name",name="name")}{field("tp-business","Business name",req=False,name="business")}</div>
<div class="row">{field("tp-trade","Trade",'type="text" placeholder="e.g. Plasterer"',name="trade")}{field("tp-areas","Areas covered",req=False,name="areas")}</div>
<div class="row">{field("tp-phone","Phone",'type="tel"',name="phone")}{field("tp-email","Email",'type="email"',name="email")}</div>
<div class="field"><label for="tp-acc">Accreditations and insurance</label><textarea id="tp-acc" name="accreditations" rows="3" placeholder="e.g. Gas Safe number, TrustMark, MCS, public liability cover"></textarea></div>
{consent("tp-consent","I agree to Tectora Projects storing these details to contact me about work.")}
<button class="btn btn-primary" type="submit">Register interest</button></form>
<p style="margin-top:28px">Looking for help with your own business? See what we do for <a href="{{R}}for/builders-trades.html">builders and trades</a>.</p></div></section>'''
    page("partners.html","Join our trade network","Trades and installers: register to work with Tectora Projects across London and beyond.", body)

def legal():
    who = f'{E(SITE["name"])} is a trading name of {E(SITE["legal_name"])}'
    if show("company_no"): who += f' (company no. {val("company_no")})'
    if show("reg_office"): who += f', registered office {val("reg_office")}'
    who += ". We are the data controller for personal data collected through this website."
    if show("ico_no"): who += f' ICO registration: {val("ico_no")}.'
    page("privacy.html","Privacy policy","How Tectora Projects collects and uses personal data.", hero("Privacy policy","How we handle your information.") + f'''<section class="section"><div class="wrap prose">
{ph("Sam to check this matches how you handle data in practice, including the time limits.")}
<h2>Who we are</h2><p>{who} Contact: <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>.</p>
<h2>What we collect</h2><p>We collect the details you type into our forms. For quotes, that means your name, contact details, postcode, project information and any files you upload. For AI setup calls and the waiting list, it means your name, contact details, trade, business size and what you'd like help with. Trade partners also give us details of their accreditations and insurance.</p>
<h2>Why we use it</h2><p>We use enquiry and call details to reply, prepare quotes and carry out work you ask for. Our lawful basis is taking steps at your request before a contract, and our legitimate interest in running the business.</p><p>If you join the AI waiting list, we use your email address to tell you about that service. Our lawful basis is your consent, and you can withdraw it at any time by emailing us. We don't sell your data.</p>
<h2>Who we share it with</h2><p>Our website host (GitHub Pages), our form delivery service (Forminit, which stores enquiries and any files you upload), our email provider (Google Workspace), Google Analytics if you accept its cookies, and, where your project needs it, subcontractors and specialists working on it. Some of these providers may process data outside the UK under appropriate safeguards.</p>
<h2>How long we keep it</h2><p>Enquiries that don't go ahead are deleted within 12 months. Waiting list details are deleted when you ask, or after 12 months if we haven't worked together. Records of completed work are kept for up to 7 years for legal, tax and insurance purposes.</p>
<h2>If we set up AI in your business</h2><p>We work inside accounts you own. Before we start, a separate written agreement sets out what data we can see, why, and when our access ends.</p>
<h2 id="cookies">Cookies</h2><p>We only use Google Analytics if you accept it. Nothing from it loads until then, and the site and its forms work the same if you refuse.</p><p>If you accept, Google Analytics sets cookies whose names start with <code>_ga</code>, which last up to two years. If you reached us through a Google advert, cookies whose names start with <code>_gcl</code> may also be set, for up to 90 days. They tell us which pages people visit, how they found us, their device type and rough location, and whether a visit or advert led to an enquiry. We don't send Google what you type into our forms, and we don't use these cookies to show you personalised adverts. Google keeps the detailed records for up to 14 months. Our lawful basis is your consent.</p><p>Your answer is saved in your browser for six months, so we don't keep asking. To change it, choose "Cookie settings" at the bottom of any page. Refusing also deletes the Google cookies from this site. Google explains <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">how it uses data from sites like ours</a>.</p>
<h2>Maps</h2><p>Pages with a map load it from Cloudflare and OpenStreetMap, which receive your IP address in order to send it.</p>
<h2>Your rights</h2><p>You can ask to see, correct or delete your data, or object to how we use it, by emailing us. You can also complain to the Information Commissioner's Office at <a href="https://ico.org.uk" rel="noopener">ico.org.uk</a>.</p></div></section>''')
    page("terms.html","Terms","Website terms of use for Tectora Projects.", hero("Terms","Website terms of use.") + f'''<section class="section"><div class="wrap prose">
<h2>Website information</h2><p>Information and guide prices on this website are general and don't form an offer. Prices are confirmed only in a written quote.</p>
<h2>Quotes and work</h2><p>All work is carried out under the terms in your written quote, which take priority over anything on this website.</p>
<h2>Ratings, savings and planning decisions</h2><p>Any energy ratings or savings we describe are estimates. Planning and building control decisions are made by the relevant authority and can't be guaranteed.</p>
<h2>Liability</h2><p>We take care to keep this website accurate but can't guarantee it is free of errors. Nothing here limits liability that cannot be limited by law.</p>
<h2>Contact</h2><p>{E(SITE["legal_name"])}{", " + val("reg_office") if show("reg_office") else ""}. <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p></div></section>''')
    page("404.html","Page not found","Page not found.", hero("Page not found","Sorry, that page doesn't exist. It may have moved when we reorganised the site.") + '<section class="section"><div class="wrap btn-row"><a class="btn btn-primary" href="{R}services/index.html">See all services</a><a class="btn btn-dark" href="{R}index.html">Home page</a></div></section>')

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(OUT, "assets"))
    for f in (home, services, ai_page, audiences, areas, quote_page, about, landing_pages, optional_pages, guides, faq_page, energy_check, cost_guide, partners, legal): f()
    if not DRAFT:
        for c, i in ITEMS.values():
            for o in i["old"]: redirect(f"services/{o}.html", item_url(i["slug"]))
        for o, new in REMOVED.items(): redirect(o, new)
        for o, new in OLD_CATS.items(): redirect(f"services/{o}.html", new)
        for o in ("projects.html", "reviews.html"): redirect(o, "about.html")
        redirect("news.html", "guides/index.html")
        sm = "".join(f"<url><loc>{SITE['url']}/{'' if p=='index.html' else p}</loc><lastmod>{UPDATED}</lastmod></url>" for p in dict.fromkeys(PAGES))
        write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
        write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE['url']}/sitemap.xml\n")
        write("CNAME", SITE["url"].replace("https://","") + "\n")
        write(".nojekyll", "")
    print(f"Built {len(PAGES)} pages into {os.path.abspath(OUT)}")

if __name__ == "__main__":
    build()
