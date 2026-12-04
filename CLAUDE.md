# Tectora Projects website — handover

Read this first. It covers everything needed to keep building and deploying the site.

## The business
- **Tectora Projects** is the trading name of **Tectora Ltd** (UK). Owner and director: Sam Heanon, a CAD technician with an HNC in Civil Engineering and six years on rail and tunnelling infrastructure projects.
- Services: hands-on works (strip-out, decorating, flooring, doors, handyman, void refreshes, clearance); remote CAD; design for planning and building regs; sustainability and retrofit; estimating and project management; bundled packages.
- On-site area: West & South West London boroughs, plus areas just outside the M25 (Slough, Spelthorne, Runnymede, Elmbridge, Woking, Epsom & Ewell). Remote services are UK-wide.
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
source/build.py      ALL content and page templates (services, areas, FAQs, settings)
source/assets/       style.css, main.js, areas.js (map boundaries), coverage.js (postcodes), logo.png, logo-white.png, favicon.png, apple-touch-icon.png
docs/                GENERATED website. Never edit by hand; GitHub Pages serves this folder
```

## Making a change
1. Edit `source/build.py` for content, pages or settings, or a file in `source/assets/`.
2. Run `python3 source/build.py`. This rebuilds `docs/` (79 pages, plus sitemap.xml, robots.txt, CNAME and .nojekyll).
3. Check it locally if possible (Playwright screenshots of index.html and one changed page).
4. Commit and push to `main`. GitHub Pages republishes within a minute or two.

Key settings at the top of build.py:
- `SHOW_PLACEHOLDERS = True`: dashed orange "Placeholder" boxes. Set to `False` before the site is promoted.
- `SHOW_PRICES = True`: guide "from" prices on service pages.
- `SITE = {...}`: name, phone, email, url, legal details and social links. Several values are still `[ ... ]` placeholders.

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
- Quote form (`quote.html`) and trade-partner form (`partners.html`) post to **FormSubmit** (`https://formsubmit.co/info@tectoraprojects.co.uk`). It's free, emails each submission with any attachments, uses the `_honey` honeypot, and redirects to `/thank-you.html`.
- **The first real submission triggers an activation email to info@. Sam must click it**, or no enquiries arrive.
- The quote form pre-selects the service from `?service=` and accepts up to 3 photo or PDF files.

## Features in place
Service category pages and 43 service detail pages; 16 area pages; coverage map (Leaflet via cdnjs, CARTO tiles, red borough outlines in `areas.js`, solid for London, dashed outside the M25); postcode checker (`coverage.js`); home energy check quiz (`retrofit-check.html`); cost guide with print-to-PDF; FAQ with FAQPage schema; LocalBusiness schema on home; mobile call/WhatsApp/quote bar; floating WhatsApp button; before/after sliders; reviews, projects and news placeholders; privacy, terms and 404 pages.

Brand: the logo is Sam's (black "TECTORA", green "PROJECTS", green/black/slate "T" mark). Colours: `--brand #17241c`, `--brand-2 #275a3c`, `--accent #2a6542`, `--slate #526271`, `--mint #8cc7a1`. Map lines stay red (#d62828) at Sam's request. The source logo is a JPG with small flaws (a smudge on the T in PROJECTS, a faded top on the S). Swap it if Sam supplies a clean SVG.

## Outstanding items (Sam to supply, or to do)
- Company number, registered office, ICO number, waste carrier number and insurance details (all `[ ... ]` in `SITE`)
- Photos of his work, a profile photo of Sam, and real reviews with their links (Google, Checkatrade, MyBuilder)
- Social accounts (Instagram, Facebook and LinkedIn URLs are guessed as `tectoraprojects`)
- Check guide prices against 3–5 local competitors; Sam to proof-read the About biography
- Booking calendar embed (placeholder on quote.html); Cloudflare Web Analytics snippet (placeholder comment in `<head>`)
- UK IPO trademark search for "Tectora" (never done)
- Once the details are real, set `SHOW_PLACEHOLDERS = False`
