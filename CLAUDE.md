# Tectora Projects website — handover

Read this first. It covers everything needed to keep building and deploying the site.

## The business
- **Tectora Projects** is the trading name of **Tectora Ltd** (UK). Owner and director: Sam Heanon, 10+ years in rail, tunnelling and infrastructure, with residential project management and refurbishment alongside it in recent years (Sam, 2 January 2027). Describe experience only on the site, never qualifications, and add no other facts about Sam's background.
- Services, in eight categories: home energy upgrades (the priority), EPCs and landlord services, design and planning (with interiors and new homes), project management, CAD, estimating and builder support, AI for builders, and practical works (kept less prominent).
- Four "Who we help" pages pick services from those categories for homeowners, landlords and agents, builders and trades, and small businesses.
- **No freelance CAD on this site** (Sam, December 2026). It only sells services Tectora produces for its own clients. Never offer CAD support, overflow or contract drafting to engineering or design firms here.
- Never claim an accreditation (EPC, retrofit assessor, retrofit coordinator, TrustMark, MCS) until it is held.
- Area wording (approved): **"West London based, working across London and beyond."** Never state or imply anything more exact (no town, no circle on the map, no distances). Remote services are UK-wide.
- Contact: 07414 554188 (+447414554188, WhatsApp too), info@tectoraprojects.co.uk
- Domain: **tectoraprojects.co.uk**, bought through Google Workspace. Squarespace is the registrar and DNS host. Email runs on Google Workspace, so **never touch the MX records**.

## How Sam likes to work
- He is not technical. Do the work, then tell him in plain English what changed and anything he must click.
- Keep replies concise and direct. Put costs in tables and as monthly figures.
- Be honest. Never invent reviews, badges, accreditations, insurance or qualifications.
- He must not use the word "architect" (protected title). Use "architectural designer".

## Repository layout
```
CLAUDE.md            this file
source/content.py    services, prices, who-we-help pages, AI page wording
source/landing.py    the two advert pages
source/guides.py     pictures, Google titles, longer service pages and the guides
source/build.py      settings, areas, FAQs and page layouts
source/preview.py    packs the draft into one shareable file
source/assets/       style.css, main.js, areas.js (map boundaries), coverage.js (postcodes), logo.png, logo-white.png, favicon.png, apple-touch-icon.png
docs/                GENERATED website. Never edit by hand; GitHub Pages serves this folder
```

## Making a change
1. Edit `source/content.py` for services and prices, `source/build.py` for settings and pages, or a file in `source/assets/`.
2. Run `python3 source/build.py`. This rebuilds `docs/` (107 pages for Google, 46 area pages hidden from it, instant redirects from old addresses, plus sitemap.xml, robots.txt, CNAME and .nojekyll).
3. Check it locally if possible (Playwright screenshots of index.html and one changed page).
4. Commit and push to `main`. GitHub Pages republishes within a minute or two.

Key settings at the top of build.py:
- `python3 source/build.py --draft` builds `draft/` with every placeholder showing and forms switched off. The public build never shows placeholders: a `SITE` value still in `[ ... ]` is left out.
- `SHOW_PROJECTS`, `SHOW_REVIEWS`: set to `True` once those pages have real content.
- `SITE = {...}`: name, phone, email, url, legal details and social links. Several values are still `[ ... ]`.

## Hosting and deployment
- **Target:** GitHub Pages, from the `main` branch, `/docs` folder. Free, with unlimited updates.
- **Why:** Netlify's free plan ran out of credits after one update (15 credits per production deploy), so we left it. The old Netlify site is adorable-malasada-6221ac.netlify.app and can be deleted once GitHub is live.
- **Repo:** create a public repo called `tectora-site` under Sam's GitHub account. Sam creates the account himself, so never handle his password. Then go to Settings → Pages → Source: Deploy from a branch → main → /docs, and set the custom domain to `www.tectoraprojects.co.uk` (the CNAME file in docs/ already says this). Tick **Enforce HTTPS** once the certificate is ready.

### DNS changes (Sam does these in Squarespace: domains.squarespace.com → domain → DNS)
| Type | Host | Value | Action |
|---|---|---|---|
| A | @ | 75.2.60.5 | DELETE (old Netlify) |
| A | @ | 185.199.108.153 | add |
| A | @ | 185.199.109.153 | add |
| A | @ | 185.199.110.153 | add |
| A | @ | 185.199.111.153 | add |
| CNAME | www | `<github-username>.github.io` | change from adorable-malasada-6221ac.netlify.app |
| MX / Google Workspace preset | — | — | LEAVE ALONE |

Old Squarespace default records were already deleted. Expect a few hours of caching after DNS changes. Sam's own computer cached Squarespace's "Coming Soon" page last time; test on mobile data.

## Forms
- The quote form (`quote.html`), trade-partner form (`partners.html`), and the AI call and waiting-list forms (`services/ai-for-builders.html`) all send to one **Forminit** form (`https://forminit.com/f/<form_id>`), and the `enquiry` field says which form it was. Free plan: 250 enquiries a month, 25 MB of files each, 100 MB stored in total. Every enquiry is also saved in Sam's Forminit account. It replaced FormSubmit, which kept failing in December 2026.
- `form_id` in `SITE` is meant to be public. The public build stops if it is missing.
- `main.js` renames fields to Forminit's `fi-<type>-<name>` format, retries once if there's no answer, and opens the thank-you page only when Forminit confirms the enquiry. Otherwise the visitor keeps what they typed and sees a short apology with the phone number. Sam doesn't want wording that doubts whether an enquiry arrived, or that pushes people to WhatsApp or email.
- The Forminit form must be in Public mode, with a published workflow step that emails info@. Its emails come from `notifications@forminit-mail.com`.
- The quote form pre-selects the service from `?service=` and accepts up to 3 photo or PDF files.

## Features in place
Eight category pages, 78 service pages, four who-we-help pages and the AI page; coverage map (Leaflet via cdnjs, OpenStreetMap tiles, since CARTO now needs an API key; the `coverage` shape in `areas.js` is the red outline, and an area page highlights its own council area); postcode checker (`coverage.js`); 46 area pages; home energy check; price guide; FAQ and business schema; mobile call bar; privacy, terms and 404 pages. A service slug must be unique, and its `old` field lists former addresses to redirect.

Brand (January 2027): headings are Barlow Condensed SemiBold and body is Inter, both served from `assets/fonts`. Corners are lightly rounded (8px buttons, 10px cards and pictures; Sam wants a modern feel), with no shadows, gradients, pill buttons or icon tiles. Colours: `--brand #17241c`, `--brand-2 #275a3c`, `--accent #2a6542`, `--slate #526271`, `--sky #a9d3b8`. Map lines stay red (#d62828) at Sam's request. `logo.svg` and `logo-white.svg` are clean redraws of Sam's logo; the PNGs are made from them, for search engines. Wording: buttons say "Request a quote", never "free" on a button, never "cheap" or "cheapest". Handyman and clearance are £40 an hour (Sam, 2 January 2027), with a £120 minimum visit.

## Search and pictures (December 2026)
- Aim: first paying customers for draught-proofing, loft insulation, the Eco Check and EPCs, in London and beyond. The home page, menu and page titles lead with these.
- `SEO` in guides.py holds the titles and descriptions Google shows. `DETAIL` holds the longer service pages, `GUIDES` the articles. Every figure has a source; re-check them yearly and change `UPDATED`.
- The 46 area pages are nearly identical, which Google's doorway page rules warn against. They are `noindex` and out of the sitemap (`INDEX_AREAS`). Only show one to Google once it has real local content, such as a job done there.
- EPCs are offered simply as a Tectora service. Don't mention a third party or separate assessor, and follow the accreditation rule above. Keep "we confirm availability before you book". Background is in project memory (website.md).
- Photos in `assets/photos` are free Pexels stock (numbers in `PHOTOS`). The footer says they don't show our projects. Change that line when real photos go in, and never caption stock as our work.
- The home page picture, `thermal-terrace.webp`, is a thermal-style illustration made from the `london-terraces` photo (Sam, 31 December 2026). Sam wants no caption or wording about it anywhere visible, so only the alt text says it's an illustration. Never describe it as a real reading. Swap it for a real thermal image when Sam has one.
- `assets/share-2027.jpg` shows when a link is shared. Give a new picture a new file name, because apps remember the old one. `share.jpg` and `share-home.jpg` are earlier versions, kept for links already shared.

- **Adding a guide:** put a new entry at the top of `GUIDES` with its own `date`. It becomes the newest on the Guides page and joins the three shown on the home page. A block can carry a picture, chart or table as its fourth part, using `figure`, `key`, `ranges` or `bill`. `draught-points.svg` and `sash-draughts.svg` are our own drawings. The London prices in the cost guide come from the firms listed in its sources; re-check them, and the 0% VAT date (31 March 2027).

## Advert pages (December 2026)
- `source/landing.py` holds two pages for adverts: `/landlord-epc-c.html` and `/warmer-homes.html`. Each has one job, one short form and no menu, and never lists other services. The home page and matching "Who we help" pages link to them.
- They are `noindex`, because the EPC C plan, Eco Check and guide pages cover the same subjects in Google. Adverts still work with them.
- Their forms end on `/thank-you.html`, so Google Ads counts them.
- No promises about savings or ratings. Keep the example plan marked as an example. Sam approved two promises on 31 December 2026: the EPC C plan fee comes off the management fee if the landlord goes ahead, and no commission from installers.

## Analytics and cookies (December 2026)
- `ga_id` in `SITE` is Sam's Google Analytics ID. `main.js` asks every new visitor to accept or refuse, and nothing from Google loads before they accept. UK rules need that consent, because the data is also used to measure adverts. Keep both buttons looking the same, and keep "Cookie settings" in the footer.
- Sam's Google Ads setup already counts any page view starting `/thank-you.html` as a "Request quote" conversion, so don't rename that page. Quote and AI call forms end there; the waiting list and trade-partner forms end on `/message-sent.html`, so they aren't counted.
- Never send Google what people type. Its automatic user-provided data setting is on in Sam's Google account; tests on 30 December 2026 showed no typed details sent, because conversions fire only on the thank-you page. Check again if a conversion is ever added to a page with a form.
- If anything else that sets cookies is added, change the notice and the privacy page too, and ask again by changing `KEY` in `main.js`.

## Outstanding items (Sam to supply, or to do)
- Registered office (Sam to confirm it can be public; UK company websites must show it), ICO number, waste carrier number and insurance details (all `[ ... ]` in `SITE`)
- Photos of his work, a profile photo of Sam, and real reviews with their links (Google, Checkatrade, MyBuilder)
- LinkedIn link (Facebook and Instagram are set)
- Check guide prices against 3–5 local competitors; Sam to proof-read the About biography
- Booking calendar embed (`booking_url` in `SITE`, used on the AI page)
- UK IPO trademark search for "Tectora" (never done)
- Fill in the `SITE` values and rebuild
