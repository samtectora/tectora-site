#!/usr/bin/env python3
"""Tectora Projects website generator.
Edit the content below, then run:  python3 build.py
Output goes to ../docs  (served by GitHub Pages from the main branch, /docs folder).
"""
import html, json, os, shutil
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "docs")

# ---------------------------------------------------------------- settings
SHOW_PLACEHOLDERS = True   # set False before go-live to hide every dashed placeholder box
SHOW_PRICES = True         # guide "from" prices on service pages
SITE = dict(
    name="Tectora Projects",
    legal_name="Tectora Ltd",
    company_no="[company number — add after incorporation]",
    reg_office="[registered office address — add after incorporation]",
    phone="07414 554188", phone_intl="+447414554188", wa="447414554188",
    email="info@tectoraprojects.co.uk",
    url="https://www.tectoraprojects.co.uk",
    area_line="West & South West London, and just beyond the M25",
    ico_no="[ICO registration number — add once registered]",
    waste_no="[waste carrier registration number — add once issued]",
    insurer="[insurer and cover levels — add once policy is live]",
    instagram="https://www.instagram.com/tectoraprojects",
    facebook="https://www.facebook.com/tectoraprojects",
    linkedin="https://www.linkedin.com/company/tectoraprojects",
    google_reviews="#",  # paste Google Business Profile review link here
)
MODE = {"site": ("site", "On site"), "remote": ("remote", "Remote · UK-wide"), "partly": ("partly", "Remote + site visit")}

ICONS = {
 "hands": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
 "cad": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/>',
 "design": '<path d="M3 21h18M5 21V7l7-4 7 4v14M9 21v-6h6v6"/>',
 "retrofit": '<path d="M12 2v6m0 0 3-3m-3 3L9 5"/><path d="M4 14a8 8 0 1 0 16 0c0-3-2-5-4-6"/><path d="M8 8c-2 1-4 3-4 6"/>',
 "pm": '<path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>',
 "bundle": '<path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><path d="M3.3 7 12 12l8.7-5M12 22V12"/>',
}
def icon(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

# ---------------------------------------------------------------- services
def S(slug, name, mode, price, desc, includes, who):
    return dict(slug=slug, name=name, mode=mode, price=price, desc=desc, includes=includes, who=who)

CATS = [
 dict(slug="hands-on-works", title="Hands-on works", icon="hands",
  short="Strip-out, decorating, flooring, doors, void refreshes and handyman jobs, done properly and left clean.",
  intro="Practical on-site work across West and South West London. Clear written quotes, tidy sites, and the same standard whether it's one door or a whole flat.",
  items=[
   S("strip-out","Strip-out & soft demolition","site","£200/day","Careful removal of kitchens, bathrooms, ceilings, flooring and non-structural partitions, leaving a clean shell ready for the next trade.",
     ["Protection of floors and areas being kept","Removal of fittings, plasterboard, tiles and floor coverings","Waste taken away by a registered waste carrier","Site left swept, safe and ready for the next trade","No structural walls removed without an engineer's design"],"Homeowners, builders and landlords preparing for a refurbishment."),
   S("painting-decorating","Painting & decorating","site","£250 per room","Walls, ceilings and woodwork finished cleanly, with the preparation done properly so it lasts.",
     ["Filling, sanding and preparation","Mist coat on new plaster","Emulsion to walls and ceilings","Satin or gloss to doors, frames and skirting","Dust sheets, masking and full clean-up"],"Homeowners and landlords, from single rooms to whole properties."),
   S("flooring","Carpet, laminate & LVT fitting","site","£10/m² labour","Neat, flat, long-lasting floors, fitted over a properly prepared subfloor.",
     ["Uplift and removal of old flooring","Subfloor preparation and levelling where needed","Underlay, gripper and moisture barrier","Door bars, thresholds and trims","Doors trimmed to clear the new floor"],"Homeowners and landlords refreshing rooms or whole properties."),
   S("doors","Internal doors hung","site","£60 per door","New or existing internal doors hung square, closing cleanly, with matching handles and hinges.",
     ["Doors trimmed and hung to suit the frame","Hinges, latches and handles fitted","Stops and architrave renewed if needed","Old doors removed and disposed of"],"Homeowners updating a room or a whole house."),
   S("handyman","Handyman services","site","£30/hr","The small jobs that never get done: flat-pack, shelves, TV mounting, blinds, curtain poles and minor repairs.",
     ["Flat-pack assembly","Shelving, mirrors and pictures","TV wall mounting (cable tidying)","Blinds, curtains and poles","Minor repairs around the home"],"Busy homeowners and landlords."),
   S("void-refresh","End-of-tenancy & void refresh","site","£200 per property","Get a property back on the market fast: repaint, repair, refloor and clear in one visit.",
     ["Walk-round and written schedule","Repainting and patch repairs","Flooring replaced where needed","Clearance of left items","Photos on completion for your records"],"Landlords and letting agents."),
   S("fencing-decking","Fencing, decking & garden clearance","site","£200/day","Fence panels, posts, simple decks and overgrown gardens sorted.",
     ["Fence panels and posts replaced","Simple timber decking","Garden clearance and green waste removal"],"Homeowners and landlords."),
   S("clearance","House clearance & removals","site","£40/hr","Loft, garage and house clearances and small moves, with waste handled legally.",
     ["Clearance of lofts, garages and rooms","Small removals and furniture moves","Waste disposed of with transfer notes","Licensed waste carrier: " + SITE["waste_no"]],"Homeowners, landlords and executors."),
  ]),
 dict(slug="remote-cad", title="Remote CAD services", icon="cad",
  short="PDF-to-CAD, floor plans, planning sets, GA and as-built drawings, delivered remotely, UK-wide.",
  intro="Fixed-price CAD work for architects, builders, agents and consultancies. Experience on rail and civils infrastructure drawings. Scope and price agreed before we start.",
  items=[
   S("pdf-to-cad","PDF, sketch or hand drawing to CAD (DWG)","remote","£40","Old PDFs, scans and hand sketches redrawn as clean, layered, editable CAD files.",
     ["Layered DWG to your standards or ours","PDF drawing set","One round of revisions included","Fixed price agreed before we start"],"Architects, builders, landlords and consultancies."),
   S("floor-plans","Estate-agent floor plans","remote","£30 per plan","Clear, accurate marketing floor plans from your measurements, sketch or phone scan.",
     ["2D plan with approximate room sizes","Branded or unbranded","JPG and PDF files","Quick turnaround"],"Estate and letting agents, landlords and sellers."),
   S("planning-sets","Planning drawing sets (drafting service)","remote","£200","Your sketches turned into a full planning drawing set, drawn to your office standard.",
     ["Existing and proposed plans and elevations","Sections, site and location plans","Drawn to your title block and layers","Overflow capacity when you're busy"],"Small architecture practices, loft and extension firms."),
   S("ga-details","GA & detail drawings","remote","£25/hr, capped per task","General arrangement and detail drawings for structural and civils work.",
     ["GA plans, sections and details","Drawn from mark-ups or engineer's sketches","Rail and civils drawing experience","Hours capped per task"],"Structural and civils consultancies, contractors."),
   S("as-builts","As-built & record drawings","remote","£25/hr","Red-line mark-ups turned into clean as-built record drawings.",
     ["Updates from site mark-ups","Revision control and issue sheets","DWG and PDF"],"Contractors and utilities subcontractors."),
   S("revit","Revit / 3D model of a small building","remote","£200","A 3D model of a house or small building for design, coordination or visuals.",
     ["Model built from drawings or survey","Plans, sections and 3D views exported","Native file supplied"],"Designers and developers."),
   S("sketchup","3D massing & layout options","remote","£150","Quick 3D options so you can see an extension or layout before committing to drawings.",
     ["2–3 layout or massing options","3D views you can share","Ideal before a planning application"],"Homeowners and landlords."),
  ]),
 dict(slug="design", title="Design for planning & building regulations", icon="design",
  short="Extensions, lofts, conversions and small new builds, from measured survey to approved drawings.",
  intro="Architectural design for residential projects. We draw your scheme, prepare the application and coordinate the specialists, such as structural engineers and energy assessors. We are architectural designers, not architects.",
  items=[
   S("measured-survey","Measured survey & existing drawings","partly","£300","An accurate measured survey of your property, drawn up as existing plans and elevations.",
     ["Laser / LiDAR measured survey","Existing floor plans and elevations","The base for every design that follows"],"Homeowners starting an extension, loft or conversion."),
   S("planning-drawings","Planning drawings & submission","remote","£800","Proposed drawings and a complete planning application, managed through to decision.",
     ["Proposed plans, elevations and sections","Site and location plans","Design & access statement where needed","Submission and liaison with the council"],"Homeowners and small developers."),
   S("ldc","Lawful Development Certificate","remote","£500","Confirmation from the council that your project is permitted development, before you build.",
     ["Permitted development check","Drawings and application","Submission and follow-up"],"Homeowners planning lofts and rear extensions."),
   S("building-regs","Building regulations drawings","remote","£1,000","Technical drawings and specification so your builder can price accurately and building control can approve.",
     ["Construction plans, sections and details","Specification notes for building control","Full plans submission handled","Coordination with structural engineer"],"Homeowners and builders."),
   S("structural-calcs","Structural calculations","remote","£300","Beam, wall-removal and foundation calculations by a qualified structural engineer we appoint and coordinate.",
     ["Calculations and beam schedules","Coordinated with your drawings","Issued for building control"],"Homeowners removing walls or extending."),
   S("sap","SAP & energy calculations","remote","£150","SAP calculations and energy compliance by an accredited assessor we appoint.",
     ["SAP / energy calculations","Compliance reports for building control","Advice on improving the result"],"Homeowners and developers on extensions, conversions and new builds."),
   S("visuals","3D visuals","remote","£250","Photo-style or clean 3D images to help you decide, or to sell a scheme.",
     ["Interior or exterior views","Materials and finishes shown","Suitable for marketing and planning"],"Homeowners and developers."),
   S("feasibility","Feasibility studies","remote","£750","What can you build, roughly what will it cost, and is it worth it? Before you buy or commit.",
     ["Planning history and constraints review","Layout options","Order-of-cost estimate"],"Developers, investors and buyers."),
   S("hmo","HMO & flat conversion packs","remote","£2,000","Drawings and compliance information for HMO licensing and flat conversions.",
     ["Layouts to licensing standards","Fire strategy input from a fire engineer","Planning and building regs drawings"],"Landlords and investors."),
  ]),
 dict(slug="retrofit", title="Sustainability & retrofit", icon="retrofit",
  short="Draught-proofing, insulation, Eco Checks and whole-house retrofit plans to cut heat loss and bills.",
  intro="Warmer homes and lower bills. We start with a clear assessment, then plan and deliver the right measures in the right order. Funded or specialist measures are installed by appropriately certified installers (such as TrustMark or MCS), which we coordinate.",
  items=[
   S("draught-proof","Winter Draught-Proof","site","£250","The quickest win for a colder home: we seal the gaps that let warm air escape.",
     ["Doors and windows sealed","Letterbox and keyhole covers","Loft hatch sealed and insulated","Chimney draught excluder","Gaps in floorboards and skirting sealed"],"Homeowners and landlords, especially in older homes."),
   S("loft-top-up","Loft Top-Up","site","£400","Loft insulation topped up to 270 mm, with the hatch sealed.",
     ["Existing insulation checked","Topped up to 270 mm","Hatch insulated and draught-sealed","Ventilation kept clear"],"Homeowners and landlords."),
   S("warm-room","Warm Room","site","£500","Make one room properly warm with secondary glazing and draught-proofing, without replacing windows.",
     ["Secondary glazing to existing windows","Full draught-proofing of the room","Ideal for bedrooms and home offices"],"Homeowners, including in conservation areas."),
   S("eco-check","Eco Check","remote","£195","A desktop review of your EPC, photos and energy bills, giving ranked measures, costs and any funding worth checking.",
     ["Review of your EPC, photos and bills","Ranked list of measures with rough costs","Funding and grant schemes worth checking","Fee credited against any larger package"],"Any homeowner wondering where to start."),
   S("retrofit-plan","Whole-House Retrofit Plan","partly","£750","A properly sequenced plan for the whole house, so measures work together and avoid damp and ventilation problems.",
     ["Property assessment by a retrofit assessor","Medium-term improvement plan","Measures in the right order","Budget and phasing"],"Homeowners and landlords planning bigger upgrades."),
   S("epc-c","Landlord EPC C Compliance","partly","£350 per property","The most cost-effective route to EPC C for your rental, planned and delivered.",
     ["EPC assessment by a domestic energy assessor","Cheapest route to band C identified","Works coordinated and evidenced","New EPC on completion"],"Private landlords and letting agents."),
   S("managed-retrofit","Managed Retrofit","partly","10–15% of works","We appoint the installers, coordinate the work, check quality and hand over with the paperwork.",
     ["Installer selection and quotes","Programme and coordination","Quality checks and photos","Handover pack with warranties"],"Anyone carrying out several measures."),
   S("business-energy","Business Energy Review","partly","£600","Practical ways for small commercial premises to cut energy use and costs.",
     ["Site and bills review","Prioritised measures with paybacks","Help delivering the works"],"Shops, offices and small commercial premises."),
   S("portfolio-retainer","Landlord Portfolio Retainer","remote","£50/month","Ongoing compliance tracking, EPC renewals and works planning across your portfolio.",
     ["EPC and compliance tracker","Renewal reminders","Annual works plan"],"Landlords with 5+ properties."),
  ]),
 dict(slug="estimating-pm", title="Estimating & project management", icon="pm",
  short="Cost estimates, tender packs and project management of refurbishments, extensions and new builds.",
  intro="Know what it will cost before you start, then have one person run the job. We prepare the paperwork, compare builders, and manage the work through to handover, with weekly photo reports.",
  items=[
   S("cost-estimate","Cost estimate & quantity take-off","remote","£200","A realistic, itemised cost estimate from your drawings, so you can budget before you go to builders.",
     ["Measured quantities from drawings","Itemised cost estimate","Contingency and allowances explained"],"Homeowners and developers."),
   S("schedule-of-works","Schedule of works & tender pack","remote","£200","A clear schedule of works so every builder prices the same job, which makes quotes easy to compare.",
     ["Room-by-room schedule of works","Tender pack for 3 builders","Quote comparison and recommendation"],"Homeowners and investors."),
   S("outsourced-estimating","Outsourced estimating for builders","remote","£200 per tender","Your tenders priced for you, so you can spend your time on site.",
     ["Take-offs and pricing","Per-tender or monthly retainer","Fast turnaround on tender deadlines"],"Small and medium builders."),
   S("building-regs-handling","Building regulations submission handling","remote","£150","We deal with building control for you, from application to completion certificate.",
     ["Application and fees handled","Liaison with building control","Inspection bookings tracked"],"Homeowners and builders."),
   S("project-management","Project management","partly","8–12% of build cost","One point of contact for your refurbishment, extension or new build, from tender to handover.",
     ["Builder tender and appointment","Written contract (e.g. JCT Homeowner / Minor Works)","Weekly photo report and video call","Site visits at key stages","Valuation checked before each payment","Handover with completion certificate and warranties"],"Homeowners, landlords and investors."),
  ]),
 dict(slug="bundles", title="Packages", icon="bundle",
  short="Planning Pack, Build-Ready Pack, Landlord Ready-to-Let and Design & Manage, combined and priced together.",
  intro="Most projects need several services in sequence. Our packages combine them at a better price, with one point of contact throughout.",
  items=[
   S("planning-pack","Planning Pack","partly","£1,200","Measured survey, planning drawings and submission: everything to get your planning decision.",
     ["Measured survey and existing drawings","Proposed planning drawings","Application submitted and managed"],"Homeowners planning an extension or loft."),
   S("build-ready-pack","Build-Ready Pack","partly","£2,800","Everything a builder needs to price and build: planning, building regs, structure and tender.",
     ["Everything in the Planning Pack","Building regulations drawings","Structural calculations","Schedule of works and tender pack"],"Homeowners who want accurate, comparable quotes."),
   S("eco-extension-pack","Eco Extension Pack","partly","Build-Ready Pack + £500","Extend and upgrade the whole house at the same time: the Build-Ready Pack plus a Whole-House Retrofit Plan.",
     ["Everything in the Build-Ready Pack","Whole-House Retrofit Plan","Energy upgrades sequenced with the build"],"Homeowners extending older homes."),
   S("landlord-ready-to-let","Landlord Ready-to-Let","site","£800 per property","Void refresh, draught-proofing and an EPC C plan in one visit.",
     ["End-of-tenancy refresh","Winter Draught-Proof","EPC C improvement plan"],"Landlords and letting agents."),
   S("design-and-manage","Design & Manage","partly","Pack price + 8–12% of build","From first sketch to handover: the Build-Ready Pack plus project management of the build.",
     ["Everything in the Build-Ready Pack","Builder appointed and managed","Weekly reports through to handover"],"Homeowners who want one firm accountable from start to finish."),
  ]),
]
ALL_ITEMS = [(c, i) for c in CATS for i in c["items"]]
REFER_OUT = "gas (Gas Safe), notifiable electrical work (Part P), plumbing connections, structural sign-off, heat pumps and solar (MCS), cavity and external wall insulation, RICS home surveys and party wall awards"

# ---------------------------------------------------------------- areas
AREAS = [
 ("Hillingdon","london",["Uxbridge","Hayes","Ruislip","West Drayton","Northwood","Ickenham"]),
 ("Ealing","london",["Ealing","Acton","Southall","Greenford","Hanwell","Northolt"]),
 ("Hounslow","london",["Hounslow","Chiswick","Brentford","Isleworth","Feltham","Hanworth"]),
 ("Hammersmith and Fulham","london",["Hammersmith","Fulham","Shepherd's Bush","Parsons Green"]),
 ("Kensington and Chelsea","london",["Kensington","Chelsea","Notting Hill","Earl's Court"]),
 ("Richmond upon Thames","london",["Richmond","Twickenham","Teddington","Barnes","Hampton","Kew"]),
 ("Kingston upon Thames","london",["Kingston","Surbiton","New Malden","Tolworth","Chessington"]),
 ("Wandsworth","london",["Wandsworth","Putney","Battersea","Balham","Tooting","Earlsfield"]),
 ("Merton","london",["Wimbledon","Morden","Mitcham","Raynes Park","Colliers Wood"]),
 ("Sutton","london",["Sutton","Cheam","Carshalton","Wallington","Worcester Park"]),
 ("Slough","outer",["Slough","Langley","Cippenham"]),
 ("Spelthorne","outer",["Staines-upon-Thames","Ashford","Sunbury-on-Thames","Shepperton"]),
 ("Runnymede","outer",["Egham","Chertsey","Addlestone","Virginia Water"]),
 ("Elmbridge","outer",["Esher","Walton-on-Thames","Weybridge","Cobham","Molesey"]),
 ("Woking","outer",["Woking","Byfleet","West Byfleet","Knaphill"]),
 ("Epsom and Ewell","outer",["Epsom","Ewell","Stoneleigh"]),
]
def slugify(s): return "".join(ch if ch.isalnum() else "-" for ch in s.lower().replace("&","and")).strip("-").replace("--","-")

# ---------------------------------------------------------------- FAQs
FAQ_GENERAL = [
 ("Are you architects?","No. We are architectural designers. \"Architect\" is a protected title in the UK and we don't use it. Structural and energy calculations are carried out by qualified specialists we appoint and coordinate."),
 ("Do you do gas, electrics or plumbing?","We don't carry out gas, notifiable electrical or plumbing connection work ourselves. Where a project needs it, we bring in Gas Safe and Part P registered professionals and coordinate them as part of the job."),
 ("How do quotes work?","Quotes are free and in writing. For smaller jobs we can often quote from photos and a short call; larger jobs get a site visit. Where the scope is clear, we give a fixed price."),
 ("Can you work remotely?","Yes. Design, CAD, estimating and Eco Checks are delivered remotely and are available anywhere in the UK. On-site work covers West and South West London and the areas just beyond the M25."),
 ("Who carries out the building work?","Smaller jobs are carried out by us. Larger works are carried out by vetted trades and builders that we manage. On larger builds, a builder acts as principal contractor under the CDM Regulations 2015, and we design and manage the project."),
 ("Do I need planning permission?","It depends on the property and the project. Many lofts and rear extensions fall under permitted development, which a Lawful Development Certificate can confirm. Flats, listed buildings and conservation areas have tighter rules. We'll tell you which route applies before you spend money on drawings."),
 ("What are your payment terms?","For design work, new clients pay 50% upfront and the balance on delivery. Building work is paid in stages against completed work, never a large sum in advance. Details are set out in your written quote."),
 ("Are you insured?","Public liability and professional indemnity: " + SITE["insurer"]),
 ("Do you take the waste away?","Yes. Waste is removed by a registered waste carrier and we keep waste transfer notes. Registration: " + SITE["waste_no"]),
]
FAQ_RETROFIT = [
 ("What is retrofit?","Retrofit means upgrading an existing home to use less energy: draught-proofing, insulation, better glazing, ventilation and lower-carbon heating. Done in the right order, it makes a home warmer, healthier and cheaper to run."),
 ("Is there funding available?","Government support for home energy upgrades is available to some households, and the schemes change over time. Eligibility depends on your circumstances and property. Funded work must be carried out by certified installers. We'll check what applies to you during an Eco Check."),
 ("I'm a landlord. Do I need to reach EPC C?","Government plans require privately rented homes to improve to EPC band C by 2030. Planning early spreads the cost and avoids a rush for installers. Our Landlord EPC C Compliance service finds the cheapest route for each property."),
 ("Do you install heat pumps or solar panels?","Heat pumps and solar panels are installed by MCS-certified installers. We can plan the project, prepare the home first (insulation and draught-proofing make a heat pump work better) and coordinate the installer."),
 ("What is an Eco Check?","A desktop review of your EPC, photos and recent bills. You get a ranked list of improvements with rough costs and any funding worth checking. The fee is credited against any larger package you go on to book."),
]

# ---------------------------------------------------------------- helpers
E = html.escape
def ph(text, cls=""):
    return f'<div class="ph {cls}">{text}</div>' if SHOW_PLACEHOLDERS else ""
def quote_link(r, service=None):
    return f'{r}quote.html' + (f'?service={quote(service)}' if service else "")
def tag(mode):
    c, t = MODE[mode]; return f'<span class="tag {c}">{t}</span>'
def price(p):
    return f'<p class="price">From {E(p)}</p>' if SHOW_PRICES and not p[0].isdigit() and not p.startswith("Build") and not p.startswith("Pack") else (f'<p class="price">{E(p)}</p>' if SHOW_PRICES else "")

WA_SVG = '<svg viewBox="0 0 32 32"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.5.7 4.9 2 7L3 29l6.6-2.2c2 1.1 4.2 1.7 6.4 1.7 7 0 12.7-5.6 12.7-12.6S23 3 16 3zm0 23.1c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1.3 1.3-3.8-.3-.4a10.4 10.4 0 0 1-1.6-5.7C5.4 9.9 10.1 5.3 16 5.3S26.6 9.9 26.6 15.7 21.9 26.1 16 26.1zm5.8-7.8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1-.3-.2-1.3-.5-2.5-1.6-.9-.8-1.6-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.5-.6.3-.5c.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.7 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'
SOC = {
 "Instagram":'<svg viewBox="0 0 24 24"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM12 2.2c-2.7 0-3 0-4 .1-1 0-1.8.2-2.4.5-.7.3-1.2.6-1.8 1.2S2.9 5.1 2.6 5.7c-.3.7-.4 1.4-.5 2.4 0 1-.1 1.4-.1 4s0 3 .1 4c0 1 .2 1.8.5 2.4.3.7.6 1.2 1.2 1.8s1.1.9 1.8 1.2c.6.3 1.4.4 2.4.5h8c1 0 1.8-.2 2.4-.5.7-.3 1.2-.6 1.8-1.2s.9-1.1 1.2-1.8c.3-.6.4-1.4.5-2.4v-8c0-1-.2-1.8-.5-2.4-.3-.7-.6-1.2-1.2-1.8s-1.1-.9-1.8-1.2c-.6-.3-1.4-.4-2.4-.5h-4z"/></svg>',
 "Facebook":'<svg viewBox="0 0 24 24"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.9-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>',
 "LinkedIn":'<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg>',
}

def header(r, active):
    def a(href, label, key):
        cls = ' class="active"' if active == key else ""
        return f'<a href="{r}{href}"{cls}>{label}</a>'
    drop = "".join(f'<a href="{r}services/{c["slug"]}.html">{E(c["title"])}</a>' for c in CATS)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span class="hide-sm">{E(SITE["area_line"])} · Remote design UK-wide</span><span><a href="tel:{SITE["phone_intl"]}">{SITE["phone"]}</a> · <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></span></div></div>
<header class="site"><div class="wrap">
<a class="logo" href="{r}index.html"><img src="{r}assets/logo.png" alt="Tectora Projects" width="183" height="52"></a>
<button class="nav-toggle" aria-label="Menu" aria-expanded="false">☰</button>
<nav class="main" aria-label="Main"><ul>
<li class="has-drop">{a("services/index.html","Services ▾","services")}<div class="drop">{drop}<a href="{r}services/index.html"><strong>All services</strong></a><a href="{r}cost-guide.html">Cost guide</a></div></li>
<li>{a("services/retrofit.html","Retrofit","retrofit")}</li>
<li>{a("areas/index.html","Areas","areas")}</li>
<li>{a("projects.html","Projects","projects")}</li>
<li>{a("about.html","About","about")}</li>
<li>{a("faq.html","FAQ","faq")}</li>
<li><a class="btn btn-primary btn-sm" href="{r}quote.html">Get a quote</a></li>
</ul></nav></div></header>'''

def footer(r):
    svc = "".join(f'<li><a href="{r}services/{c["slug"]}.html">{E(c["title"])}</a></li>' for c in CATS)
    soc = "".join(f'<a href="{SITE[k.lower()]}" aria-label="{k}" rel="noopener">{v}</a>' for k, v in SOC.items())
    soc_note = '<p class="note" style="color:#e0a458">Placeholder: social links go live once the accounts are set up.</p>' if SHOW_PLACEHOLDERS else ""
    return f'''<footer class="site"><div class="wrap">
<div class="foot-grid">
<div><img src="{r}assets/logo-white.png" alt="Tectora Projects" width="183" height="52" style="height:52px;width:auto;margin-bottom:14px">
<p>Design, build and retrofit for homes and businesses across {E(SITE["area_line"])}. Remote design and CAD services UK-wide.</p>
<div class="social">{soc}</div>{soc_note}</div>
<div><h4>Services</h4><ul>{svc}<li><a href="{r}cost-guide.html">Cost guide</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="{r}about.html">About</a></li><li><a href="{r}projects.html">Projects</a></li><li><a href="{r}reviews.html">Reviews</a></li><li><a href="{r}retrofit-check.html">Home energy check</a></li><li><a href="{r}partners.html">Work with us</a></li><li><a href="{r}news.html">News & guides</a></li><li><a href="{r}faq.html">FAQ</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:{SITE["phone_intl"]}">{SITE["phone"]}</a></li><li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li><li><a href="https://wa.me/{SITE["wa"]}" rel="noopener">WhatsApp us</a></li><li><a href="{r}areas/index.html">Areas we cover</a></li><li><a href="{r}quote.html">Request a quote</a></li></ul></div>
</div>
<div class="legal">© <span data-year></span> {E(SITE["name"])}. {E(SITE["name"])} is a trading name of {E(SITE["legal_name"])}, registered in England and Wales, company no. {E(SITE["company_no"])}. Registered office: {E(SITE["reg_office"])}. ICO registration: {E(SITE["ico_no"])}.<br>
<a href="{r}privacy.html">Privacy policy</a> · <a href="{r}terms.html">Terms</a> · <a href="{r}sitemap.xml">Sitemap</a></div>
</div></footer>
<div class="mbar"><a href="tel:{SITE["phone_intl"]}">📞 Call</a><a href="https://wa.me/{SITE["wa"]}" rel="noopener">💬 WhatsApp</a><a class="q" href="{r}quote.html">Get a quote</a></div>
<a class="wa-float" href="https://wa.me/{SITE["wa"]}?text={quote("Hi Tectora Projects, I'd like a quote for")}" aria-label="WhatsApp us" rel="noopener">{WA_SVG}</a>
<button class="to-top" aria-label="Back to top">↑</button>'''

PAGES = []
def page(path, title, desc, body, active="", map_=False, schema=None):
    depth = path.count("/")
    r = "/" if path == "404.html" else "../" * depth
    full_title = f"{title} | {SITE['name']}" if title != SITE["name"] else f"{SITE['name']} | Design, Build & Retrofit in West & South West London"
    canon = SITE["url"] + "/" + (path if path != "index.html" else "")
    leaflet_css = '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">' if map_ else ""
    leaflet_js = (f'<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script><script src="{r}assets/areas.js"></script>') if map_ else ""
    sch = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    doc = f'''<!DOCTYPE html>
<html lang="en-GB"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full_title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(full_title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="{SITE['name']}">
<meta name="theme-color" content="#17241c">
<link rel="icon" href="{r}assets/favicon.png" type="image/png"><link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{r}assets/style.css">{leaflet_css}{sch}
<!-- ANALYTICS PLACEHOLDER: paste the Cloudflare Web Analytics snippet here (cookie-free) -->
</head><body>
{header(r, active)}
<main id="main">
{body.replace("{R}", r)}
</main>
{footer(r)}
<script src="{r}assets/coverage.js"></script>{leaflet_js}<script src="{r}assets/main.js"></script>
</body></html>'''
    dest = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f: f.write(doc)
    if not path.startswith("404") and path != "thank-you.html": PAGES.append(path)

def hero(title, sub, crumbs=None, eyebrow=None):
    c = f'<div class="crumbs">{crumbs}</div>' if crumbs else ""
    eb = f'<span class="eyebrow">{eyebrow}</span>' if eyebrow else ""
    return f'<section class="page-hero"><div class="wrap">{c}{eb}<h1>{title}</h1><p>{sub}</p></div></section>'

def cta_band(text="Tell us about your project", sub="Free written quote. Most enquiries answered the same day."):
    return f'''<section class="section tight"><div class="wrap"><div class="band"><div><h2>{text}</h2><p>{sub}</p></div>
<div class="btn-row" style="margin:0"><a class="btn btn-primary" href="{{R}}quote.html">Get a quote</a><a class="btn btn-ghost" href="tel:{SITE["phone_intl"]}">Call {SITE["phone"]}</a></div></div></div></section>'''

def postcode_box():
    return '''<div class="pc" data-postcode-check data-quote="{R}quote.html"><input type="text" placeholder="Enter your postcode, e.g. TW1 3AA" aria-label="Postcode"><button class="btn btn-dark" type="button">Check</button></div><div class="pc-result" role="status"></div>'''

def cat_cards():
    return "".join(f'<a class="card" href="{{R}}services/{c["slug"]}.html"><div class="icon">{icon(c["icon"])}</div><h3>{E(c["title"])}</h3><p>{E(c["short"])}</p><span class="more">View services →</span></a>' for c in CATS)

def faq_html(items):
    return "".join(f'<details><summary>{E(q)}</summary><div>{E(a)}</div></details>' for q, a in items)

def faq_schema(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in items]}

STEPS = [("Tell us about it","Send the quote form, photos or a WhatsApp. We'll ask the right questions."),
         ("Survey or remote review","Site visit for building work, or a remote review for design and CAD."),
         ("Clear written quote","Fixed price where the scope is clear, with what's included and what isn't."),
         ("Delivered and handed over","Regular updates, tidy work, and the paperwork you need at the end.")]
def steps_html():
    return '<div class="grid g4 steps">' + "".join(f'<div class="card step"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in STEPS) + '</div>'

# ---------------------------------------------------------------- build
def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(OUT, "assets"))

    biz_schema = {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":SITE["name"],"legalName":SITE["legal_name"],
        "url":SITE["url"],"telephone":SITE["phone_intl"],"email":SITE["email"],"logo":SITE["url"]+"/assets/logo.png",
        "areaServed":[a[0] for a in AREAS],"description":"Design, build and retrofit services in West and South West London."}

    # ---------- HOME
    bundles = next(c for c in CATS if c["slug"]=="bundles")
    bundle_cards = "".join(f'<a class="card" href="{{R}}services/bundles/{i["slug"]}.html"><h3>{E(i["name"])}</h3><p>{E(i["desc"])}</p>{price(i["price"])}<span class="more">See what\'s included →</span></a>' for i in bundles["items"][:3])
    home = f'''
<section class="hero"><div class="wrap">
<div><span class="eyebrow">Design · Build · Retrofit</span>
<h1>From first drawing to final handover, managed by one team.</h1>
<p class="lead">Building design, refurbishment and energy upgrades across West and South West London. One point of contact, clear written quotes, and remote design services available UK-wide.</p>
<div class="btn-row"><a class="btn btn-primary" href="{{R}}quote.html">Get a free quote</a><a class="btn btn-ghost" href="tel:{SITE["phone_intl"]}">Call {SITE["phone"]}</a></div></div>
<div class="hero-card"><h3>What we do</h3><ul>
<li>Strip-out, decorating, flooring and doors</li><li>Planning and building regs drawings</li><li>Remote CAD and floor plans</li><li>Draught-proofing, insulation and retrofit plans</li><li>Estimating and project management</li></ul>
<p style="margin:1em 0 0"><a href="{{R}}services/index.html" style="color:#fff;font-weight:700">See all services →</a></p></div>
</div></section>
<section class="trust"><div class="wrap">
<div><span class="i">✓</span>Free, written quotes</div>
<div><span class="i">✓</span>One point of contact</div>
<div><span class="i">✓</span>Design and build under one roof</div>
<div><span class="i">✓</span>Remote design UK-wide</div>
</div></section>
<section class="section"><div class="wrap">{ph("Accreditation strip: add insurance, Checkatrade, TrustMark and other badges here once they're in place. Never show a badge before it's real.")}
<div class="center" style="margin-top:30px"><span class="eyebrow">Services</span><h2>Everything your project needs</h2><p class="lead">Click a service to see what's included, then request a quote in a couple of minutes.</p></div>
<div class="grid g3" style="margin-top:36px">{cat_cards()}</div></div></section>
<section class="section alt"><div class="wrap">
<div class="offer"><div><span class="eyebrow">Winter offer</span><h2>Stop paying to heat the street</h2><p class="lead">Our Winter Draught-Proof seals the gaps around doors, windows, letterboxes, loft hatches and floors. It's quick, tidy and the cheapest way to make a cold home warmer.</p>
<div class="btn-row"><a class="btn btn-primary" href="{quote_link("{R}","Winter Draught-Proof")}">Book a draught-proof</a><a class="btn btn-dark" href="{{R}}retrofit-check.html">Take the 1-minute home energy check</a></div></div>
<div class="card"><h3>Winter Draught-Proof</h3><ul class="tick"><li>Doors and windows sealed</li><li>Letterbox and loft hatch</li><li>Chimney and floor gaps</li></ul>{price("£250")}</div></div>
</div></section>
<section class="section"><div class="wrap"><div class="center"><span class="eyebrow">How it works</span><h2>Simple from start to finish</h2></div><div style="margin-top:36px">{steps_html()}</div></div></section>
<section class="section alt"><div class="wrap"><div class="center"><span class="eyebrow">Packages</span><h2>Combine and save</h2><p class="lead">Most projects need several services in sequence. Packages bundle them with one point of contact.</p></div>
<div class="grid g3" style="margin-top:36px">{bundle_cards}</div><p class="center" style="margin-top:20px"><a href="{{R}}services/bundles.html">See all packages →</a></p></div></section>
<section class="section"><div class="wrap grid g2" style="align-items:center">
<div><span class="eyebrow">Areas we cover</span><h2>West &amp; South West London, and just beyond the M25</h2><p class="lead">On-site work across the boroughs outlined in red. Design, CAD and estimating are delivered remotely, anywhere in the UK.</p>
<label for="pc-home">Do we cover you?</label>{postcode_box()}<p style="margin-top:16px"><a href="{{R}}areas/index.html">See every area we cover →</a></p></div>
<div><div id="map" class="small" data-base="{{R}}"></div><div class="legend"><span><i></i>London boroughs</span><span><i class="dash"></i>Just outside the M25</span></div></div>
</div></section>
<section class="section alt"><div class="wrap"><div class="center"><span class="eyebrow">Recent work</span><h2>Projects</h2></div>
<div class="grid g3" style="margin-top:30px">{"".join(ph("Project photo<br>(before / after)","ph-img") for _ in range(3))}</div>
<p class="center" style="margin-top:20px"><a href="{{R}}projects.html">View all projects →</a></p></div></section>
<section class="section"><div class="wrap"><div class="center"><span class="eyebrow">Reviews</span><h2>What clients say</h2></div>
<div class="grid g3" style="margin-top:30px">{"".join(ph("Real client review goes here: name, area and job type. Link to the Google or Checkatrade review.") for _ in range(3))}</div></div></section>
<section class="section alt"><div class="wrap" style="max-width:860px"><div class="center"><span class="eyebrow">FAQ</span><h2>Common questions</h2></div><div style="margin-top:28px">{faq_html(FAQ_GENERAL[:4])}</div><p class="center"><a href="{{R}}faq.html">More questions →</a></p></div></section>
{cta_band()}'''
    page("index.html", SITE["name"], "Building design, refurbishment and retrofit across West and South West London. Strip-out, decorating, planning drawings, remote CAD, draught-proofing and project management.", home, "home", map_=True, schema=biz_schema)

    # ---------- SERVICES INDEX
    sections = ""
    for c in CATS:
        rows = "".join(f'<a class="card" href="{{R}}services/{c["slug"]}/{i["slug"]}.html"><h3>{E(i["name"])}</h3><div>{tag(i["mode"])}</div><p>{E(i["desc"])}</p>{price(i["price"])}<span class="more">Details →</span></a>' for i in c["items"])
        sections += f'<section class="section {"alt" if CATS.index(c)%2 else ""}"><div class="wrap"><div style="display:flex;gap:16px;align-items:center"><div class="icon">{icon(c["icon"])}</div><h2 style="margin:0">{E(c["title"])}</h2></div><p class="lead">{E(c["intro"])}</p><div class="grid g3" style="margin-top:24px">{rows}</div></div></section>'
    sections += f'<section class="section tight"><div class="wrap"><div class="card"><h3>What we don\'t do ourselves</h3><p>For safety and compliance we bring in registered specialists for {REFER_OUT}. We coordinate them as part of your project.</p></div></div></section>'
    page("services/index.html","All services","Every Tectora Projects service: hands-on works, remote CAD, design for planning and building regulations, retrofit, estimating, project management and packages.",
         hero("All services","Pick a service to see exactly what's included, who it's for and guide prices, then request a quote.",'<a href="{R}index.html">Home</a> / Services') + sections + cta_band(), "services")

    # ---------- CATEGORY + ITEM PAGES
    for c in CATS:
        cards = "".join(f'<a class="card" href="{{R}}services/{c["slug"]}/{i["slug"]}.html"><h3>{E(i["name"])}</h3><div>{tag(i["mode"])}</div><p>{E(i["desc"])}</p>{price(i["price"])}<span class="more">Details →</span></a>' for i in c["items"])
        extra = ""
        if c["slug"] == "retrofit":
            extra = f'<section class="section alt"><div class="wrap grid g2" style="align-items:center"><div><h2>Not sure where to start?</h2><p class="lead">Answer seven quick questions and get suggested next steps for your home.</p><a class="btn btn-primary" href="{{R}}retrofit-check.html">Take the home energy check</a></div><div style="max-width:700px">{faq_html(FAQ_RETROFIT[:3])}</div></div></section>'
        if c["slug"] == "bundles":
            extra = f'<section class="section tight"><div class="wrap"><div class="card"><h3>Referred to specialists</h3><p>{REFER_OUT[0].upper()+REFER_OUT[1:]} are carried out by registered specialists we coordinate.</p></div></div></section>'
        page(f'services/{c["slug"]}.html', c["title"], c["short"],
             hero(E(c["title"]), E(c["intro"]), f'<a href="{{R}}index.html">Home</a> / <a href="{{R}}services/index.html">Services</a> / {E(c["title"])}') +
             f'<section class="section"><div class="wrap"><div class="grid g3">{cards}</div><p class="note" style="margin-top:20px">Guide prices are typical starting points. Every job is quoted in writing once we understand the scope.</p></div></section>' + extra + cta_band(),
             "retrofit" if c["slug"]=="retrofit" else "services")
        for i in c["items"]:
            others = [o for o in c["items"] if o is not i][:3]
            rel = "".join(f'<a class="card" href="{{R}}services/{c["slug"]}/{o["slug"]}.html"><h3>{E(o["name"])}</h3><p>{E(o["desc"])}</p><span class="more">Details →</span></a>' for o in others)
            how = {"site":["Send photos or book a visit","Written fixed quote","Work carried out, site protected","Clean handover and photos"],
                   "remote":["Send your files or brief","Fixed price and timescale agreed","Draft issued for comments","Final files delivered"],
                   "partly":["Initial call and remote review","Site visit or survey where needed","Work delivered remotely","Handover with all documents"]}[i["mode"]]
            body = f'''<section class="page-hero"><div class="wrap"><div class="crumbs"><a href="{{R}}index.html">Home</a> / <a href="{{R}}services/index.html">Services</a> / <a href="{{R}}services/{c["slug"]}.html">{E(c["title"])}</a></div>
<h1>{E(i["name"])}</h1><p>{E(i["desc"])}</p><div>{tag(i["mode"])}</div>
<div class="btn-row"><a class="btn btn-primary" href="{quote_link("{R}", i["name"])}">Get a quote for this</a><a class="btn btn-ghost" href="https://wa.me/{SITE["wa"]}?text={quote("Hi, I'm interested in: " + i["name"])}">Ask on WhatsApp</a></div></div></section>
<section class="section"><div class="wrap grid g2">
<div><h2>What's included</h2><ul class="tick">{"".join(f"<li>{E(x)}</li>" for x in i["includes"])}</ul>
<h3 style="margin-top:28px">Who it's for</h3><p>{E(i["who"])}</p></div>
<div><div class="card"><h3>Guide price</h3>{price(i["price"])}<p class="note">Typical starting point. Your written quote confirms the exact price before any work starts.</p>
<h3 style="margin-top:12px">How it works</h3><ol>{"".join(f"<li>{E(h)}</li>" for h in how)}</ol>
<a class="btn btn-primary" href="{quote_link("{R}", i["name"])}" style="justify-content:center">Request a quote</a></div>
{ph("Photo of this service (your own work) goes here.","ph-img")}</div>
</div></section>
<section class="section alt"><div class="wrap"><h2>Related services</h2><div class="grid g3">{rel}</div></div></section>{cta_band()}'''
            page(f'services/{c["slug"]}/{i["slug"]}.html', i["name"], f'{i["name"]} in West and South West London. {i["desc"]}', body, "retrofit" if c["slug"]=="retrofit" else "services")

    # ---------- AREAS
    lon = "".join(f'<li><a href="{slugify(n)}.html">{E(n)}</a></li>' for n, z, t in AREAS if z=="london")
    out_ = "".join(f'<li><a href="{slugify(n)}.html">{E(n)}</a></li>' for n, z, t in AREAS if z=="outer")
    body = hero("Areas we cover","On-site work across West and South West London and the areas just beyond the M25. Remote design, CAD and estimating anywhere in the UK.",'<a href="{R}index.html">Home</a> / Areas') + f'''
<section class="section"><div class="wrap"><div id="map" data-base="{{R}}"></div><div class="legend"><span><i></i>London boroughs (core area)</span><span><i class="dash"></i>Just outside the M25 (extended area)</span><span>Click an area for local services</span></div></div></section>
<section class="section alt"><div class="wrap grid g2">
<div><h2>Do we cover you?</h2><p>Enter your postcode to check.</p>{postcode_box()}<p class="note" style="margin-top:14px">Remote services (design, CAD, estimating, Eco Check) are available UK-wide wherever you are.</p></div>
<div><h3>London boroughs</h3><ul class="area-list">{lon}</ul><h3 style="margin-top:20px">Just outside the M25</h3><ul class="area-list">{out_}</ul></div></div></section>{cta_band()}'''
    page("areas/index.html","Areas we cover","Tectora Projects covers Hillingdon, Ealing, Hounslow, Richmond, Kingston, Wandsworth, Merton, Sutton and areas just outside the M25 including Staines, Egham, Woking and Slough.", body, "areas", map_=True)
    for n, z, towns in AREAS:
        where = "London borough" if z=="london" else "just outside the M25"
        tl = ", ".join(towns[:-1]) + " and " + towns[-1] if len(towns) > 1 else towns[0]
        pop = "".join(f'<a class="card" href="{{R}}services/{c["slug"]}.html"><div class="icon">{icon(c["icon"])}</div><h3>{E(c["title"])}</h3><p>{E(c["short"])}</p></a>' for c in CATS)
        body = hero(f"Design, build &amp; retrofit in {E(n)}", f"Refurbishment, building design, energy upgrades and project management for homes and landlords in {E(tl)}.", f'<a href="{{R}}index.html">Home</a> / <a href="{{R}}areas/index.html">Areas</a> / {E(n)}') + f'''
<section class="section"><div class="wrap grid g2" style="align-items:start">
<div><h2>Local to {E(n)}</h2><p class="lead">{E(n)} is part of our {"core" if z=="london" else "extended"} service area ({where}). We carry out on-site work across {E(tl)}, and deliver design, CAD and estimating remotely.</p>
<ul class="tick"><li>Free written quotes, with a site visit where needed</li><li>Strip-out, decorating, flooring, doors and void refreshes</li><li>Planning and building regulations drawings for extensions and lofts</li><li>Draught-proofing, loft insulation and landlord EPC C upgrades</li></ul>
<div class="btn-row"><a class="btn btn-primary" href="{{R}}quote.html?area={quote(n)}">Get a quote in {E(n)}</a></div>
{ph(f"Add a local project or review from {E(n)} here. Local proof helps search ranking.")}</div>
<div><div id="map" class="small" data-focus="{E(n)}" data-base="{{R}}"></div><label style="margin-top:20px">Check your postcode</label>{postcode_box()}</div>
</div></section>
<section class="section alt"><div class="wrap"><h2>Services in {E(n)}</h2><div class="grid g3">{pop}</div></div></section>{cta_band(f"Planning work in {E(n)}?")}'''
        page(f"areas/{slugify(n)}.html", f"Builders, design & retrofit in {n}", f"Tectora Projects in {n}: refurbishment, strip-out, decorating, planning drawings, draught-proofing and project management in {tl}.", body, "areas", map_=True)

    # ---------- QUOTE
    opts = "".join(f'<optgroup label="{E(c["title"])}">' + "".join(f'<option value="{E(i["name"])}">{E(i["name"])}</option>' for i in c["items"]) + '</optgroup>' for c in CATS)
    body = hero("Request a free quote","Tell us about your project. The more detail and photos you send, the more accurate your quote.",'<a href="{R}index.html">Home</a> / Quote') + f'''
<section class="section"><div class="wrap grid" style="grid-template-columns:1.6fr 1fr;gap:32px">
<form class="form-card" name="quote" method="POST" action="https://formsubmit.co/{SITE["email"]}" enctype="multipart/form-data">
<input type="hidden" name="_subject" value="New quote request - Tectora Projects website"><input type="hidden" name="_next" value="{SITE["url"]}/thank-you.html"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false"><input type="text" name="_honey" class="hidden" tabindex="-1" autocomplete="off">
<div class="field"><label for="service">Service</label><select id="service" name="service" required><option value="">Choose a service…</option>{opts}<option value="Something else">Something else / not sure</option></select></div>
<div class="row"><div class="field"><label for="name">Your name</label><input id="name" name="name" required autocomplete="name"></div>
<div class="field"><label for="phone">Phone</label><input id="phone" name="phone" type="tel" required autocomplete="tel"></div></div>
<div class="row"><div class="field"><label for="email">Email</label><input id="email" name="email" type="email" required autocomplete="email"></div>
<div class="field"><label for="postcode-field">Postcode of the job</label><input id="postcode-field" name="postcode" autocomplete="postal-code"><div class="hint">Not needed for remote services.</div></div></div>
<div class="row"><div class="field"><label for="ptype">Property type</label><select id="ptype" name="property_type"><option>House</option><option>Flat</option><option>HMO / multi-let</option><option>Commercial</option><option>Not applicable (remote work)</option></select></div>
<div class="field"><label for="who">I am a</label><select id="who" name="client_type"><option>Homeowner</option><option>Landlord</option><option>Letting / estate agent</option><option>Builder or contractor</option><option>Architect or designer</option><option>Business</option></select></div></div>
<div class="row"><div class="field"><label for="budget">Rough budget</label><select id="budget" name="budget"><option>Not sure yet</option><option>Under £500</option><option>£500 – £2,000</option><option>£2,000 – £10,000</option><option>£10,000 – £50,000</option><option>£50,000+</option></select></div>
<div class="field"><label for="when">When would you like to start?</label><select id="when" name="timescale"><option>As soon as possible</option><option>Within a month</option><option>1–3 months</option><option>Just planning ahead</option></select></div></div>
<div class="field"><label for="details">Project details</label><textarea id="details" name="details" rows="6" required placeholder="What needs doing, room sizes, access, anything we should know…"></textarea></div>
<div class="field"><label>Photos or drawings (optional, up to 3 files, 8 MB total)</label><input type="file" name="file1" accept="image/*,.pdf"><input type="file" name="file2" accept="image/*,.pdf" style="margin-top:8px"><input type="file" name="file3" accept="image/*,.pdf" style="margin-top:8px"></div>
<div class="field"><label for="contact">Best way to contact you</label><select id="contact" name="contact_pref"><option>Phone call</option><option>WhatsApp</option><option>Email</option></select></div>
<div class="field"><label class="check"><input type="checkbox" name="consent" required> I agree to Tectora Projects using these details to respond to my enquiry, as set out in the <a href="{{R}}privacy.html">privacy policy</a>.</label></div>
<button class="btn btn-primary" type="submit">Send my enquiry</button>
</form>
<aside><div class="card"><h3>Prefer to talk?</h3><p><a class="btn btn-dark" href="tel:{SITE["phone_intl"]}" style="width:100%;justify-content:center">Call {SITE["phone"]}</a></p><p><a class="btn btn-ghost" href="https://wa.me/{SITE["wa"]}" style="width:100%;justify-content:center;color:#1c6b43">WhatsApp us</a></p><p class="note">Or email <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p></div>
<div class="card" style="margin-top:20px"><h3>What happens next</h3><ol><li>We review your enquiry and photos</li><li>We call or message to clarify</li><li>Site visit or remote review</li><li>Written quote</li></ol></div>
<div style="margin-top:20px">{ph("Online booking: embed a 15-minute call booking calendar here (Google Calendar appointment page or Calendly) when ready.")}</div></aside>
</div></section>'''
    page("quote.html","Request a quote","Request a free written quote from Tectora Projects for building, design, CAD, retrofit or project management work.", body.replace('style="grid-template-columns:1.6fr 1fr;gap:32px"','style="grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:32px"'), "")
    page("thank-you.html","Thank you",'Your enquiry has been sent.', hero("Thank you, we've got your enquiry","We'll be in touch shortly, usually the same working day. If it's urgent, call us.") + f'<section class="section"><div class="wrap center"><div class="btn-row" style="justify-content:center"><a class="btn btn-dark" href="tel:{SITE["phone_intl"]}">Call {SITE["phone"]}</a><a class="btn btn-primary" href="{{R}}index.html">Back to home</a></div></div></section>')

    # ---------- ABOUT
    body = hero("About Tectora Projects","A design-led building company: we draw it, price it, and make sure it gets built properly.",'<a href="{R}index.html">Home</a> / About') + f'''
<section class="section"><div class="wrap grid g2" style="align-items:center">
<div><span class="eyebrow">Our story</span><h2>Built on technical drawing, finished on site</h2>
<p class="lead">Tectora Projects was founded by Sam Heanon, a CAD technician with an HNC in Civil Engineering and six years on rail and tunnelling infrastructure projects.</p>
<p>That background means accurate drawings, realistic programmes and an eye for detail. Sam has also fully renovated his own home, so he understands the practical side and what it's like to live through a project as a client.</p>
<p>We combine design, hands-on work, energy upgrades and project management, so you deal with one accountable point of contact instead of juggling separate trades.</p>
{ph("Check and edit this biography before going live.")}</div>
<div>{ph("Professional photo of Sam (on site or at the drawing board).","ph-img")}</div></div></section>
<section class="section alt"><div class="wrap"><div class="center"><h2>How we work</h2></div><div class="grid g4" style="margin-top:30px">
<div class="card"><h3>Clear prices</h3><p>Written quotes that say what's included, and what isn't.</p></div>
<div class="card"><h3>Proper drawings</h3><p>Every job is planned properly, which avoids surprises on site.</p></div>
<div class="card"><h3>Tidy, safe sites</h3><p>Protection down, waste removed legally, left clean every day.</p></div>
<div class="card"><h3>Honest advice</h3><p>If you don't need it, we'll say so. If it's not for us, we'll refer you.</p></div></div></div></section>
<section class="section"><div class="wrap"><h2>Credentials &amp; insurance</h2>{ph("Add: insurance (public liability and professional indemnity) with cover levels, waste carrier number, ICO registration, platform profiles (Checkatrade, MyBuilder), and qualifications (e.g. Level 5 Retrofit Coordination once completed).")}</div></section>{cta_band()}'''
    page("about.html","About us","About Tectora Projects: design-led building, refurbishment and retrofit in West and South West London, founded by CAD technician Sam Heanon.", body, "about")

    # ---------- PROJECTS
    body = hero("Projects","A selection of our recent work. Before and after photos coming soon.",'<a href="{R}index.html">Home</a> / Projects') + f'''
<section class="section"><div class="wrap">
<div class="grid g2" style="margin-bottom:30px">
<div><div class="ba"><div class="layer before">BEFORE</div><div class="layer after">AFTER</div><input type="range" min="0" max="100" value="50" aria-label="Before and after slider"></div><p class="note">Before/after slider: drag to compare. Swap in real photos.</p></div>
<div><div class="ba"><div class="layer before">BEFORE</div><div class="layer after">AFTER</div><input type="range" min="0" max="100" value="50" aria-label="Before and after slider"></div><p class="note">Ideal for strip-outs, decorating and void refreshes.</p></div></div>
<div class="grid g3">{"".join(ph(f"Project {n}: photo, title, location and a one-line summary (e.g. 'Full strip-out and redecoration, Twickenham').","ph-img") for n in range(1,7))}</div>
</div></section>{cta_band("Want results like these?")}'''
    page("projects.html","Projects","Recent refurbishment, design and retrofit projects by Tectora Projects across West and South West London.", body, "projects")

    # ---------- REVIEWS
    body = hero("Reviews","Honest feedback from real clients.",'<a href="{R}index.html">Home</a> / Reviews') + f'''
<section class="section"><div class="wrap"><p class="lead">We're a new company, so our first reviews are on their way. You'll find them here and on our Google, Checkatrade and MyBuilder profiles.</p>
<div class="grid g3" style="margin-top:24px">{"".join(ph("Review card: star rating, quote, client first name, area, job type, and a link to the original review.") for _ in range(6))}</div>
<div style="margin-top:24px">{ph("Links to review profiles: Google Business Profile, Checkatrade, MyBuilder. Paste the URLs into build.py.")}</div></div></section>{cta_band()}'''
    page("reviews.html","Reviews","Client reviews of Tectora Projects.", body, "")

    # ---------- FAQ
    body = hero("Frequently asked questions","Straight answers about how we work, planning, payments and retrofit.",'<a href="{R}index.html">Home</a> / FAQ') + f'''
<section class="section"><div class="wrap" style="max-width:860px"><h2>General</h2>{faq_html(FAQ_GENERAL)}<h2 style="margin-top:40px">Sustainability &amp; retrofit</h2>{faq_html(FAQ_RETROFIT)}</div></section>{cta_band("Still have a question?","Call, WhatsApp or send the form and we'll get back to you.")}'''
    page("faq.html","FAQ","Answers to common questions about Tectora Projects: quotes, planning permission, payments, insurance, retrofit funding and EPC C.", body, "faq", schema=faq_schema(FAQ_GENERAL+FAQ_RETROFIT))

    # ---------- RETROFIT CHECK
    def q(name, label, opts):
        o = "".join(f'<label><input type="radio" name="{name}" value="{v}" required><span>{E(t)}</span></label>' for v, t in opts)
        return f'<div class="q"><h3>{E(label)}</h3><div class="opts">{o}</div></div>'
    quiz = (q("owner","Are you a homeowner or a landlord?",[("owner","Homeowner"),("landlord","Landlord")]) +
            q("type","What type of property is it?",[("house","House"),("flat","Flat"),("bungalow","Bungalow")]) +
            q("age","Roughly when was it built?",[("pre1930","Before 1930"),("1930-1975","1930–1975"),("1976-2000","1976–2000"),("post2000","After 2000")]) +
            q("epc","What's the EPC rating?",[("AB","A or B"),("CD","C or D"),("EFG","E, F or G"),("unknown","Don't know")]) +
            q("loft","How much loft insulation is there?",[("good","Thick (270 mm+)"),("thin","Thin or patchy"),("none","None / no loft access"),("unknown","Don't know")]) +
            q("windows","What are the windows like?",[("double","Double glazed"),("single","Single glazed / sash"),("mixed","Mixed")]) +
            q("draughts","Do you notice draughts?",[("yes","Yes, a lot"),("some","Some"),("no","Not really")]))
    body = hero("Home energy check","Seven quick questions, then suggested next steps to make your home warmer and cheaper to heat.",'<a href="{R}index.html">Home</a> / <a href="{R}services/retrofit.html">Retrofit</a> / Energy check', "Takes 1 minute") + f'''
<section class="section"><div class="wrap" style="max-width:900px"><form id="quiz" class="quiz form-card" data-quote="{{R}}quote.html">{quiz}<button class="btn btn-primary" type="submit">Show my suggestions</button></form>
<div id="quiz-result" class="card" style="margin-top:24px"></div>
<p class="note" style="margin-top:16px">Find your EPC rating free on the government's <a href="https://www.gov.uk/find-energy-certificate" rel="noopener">find an energy certificate</a> service.</p></div></section>'''
    page("retrofit-check.html","Home energy check","Free one-minute home energy check: find out which draught-proofing, insulation and retrofit measures suit your home.", body, "retrofit")

    # ---------- COST GUIDE
    rows = "".join(f'<tr><td><a href="{{R}}services/{c["slug"]}/{i["slug"]}.html">{E(i["name"])}</a></td><td>{E(c["title"])}</td><td>{MODE[i["mode"]][1]}</td><td>{E(i["price"])}</td></tr>' for c, i in ALL_ITEMS)
    body = hero("Cost guide","Typical starting prices for our services. Every job is quoted in writing once we understand the scope.",'<a href="{R}index.html">Home</a> / Cost guide') + f'''
<section class="section"><div class="wrap"><div class="btn-row no-print" style="margin:0 0 20px"><button class="btn btn-dark" onclick="window.print()">Print / save as PDF</button><a class="btn btn-primary" href="{{R}}quote.html">Get an exact quote</a></div>
<div class="table-wrap"><table class="table"><thead><tr><th>Service</th><th>Category</th><th>Delivery</th><th>From</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note" style="margin-top:14px">Prices exclude VAT where applicable and are guides, not quotes. Specialist work (structural calculations, SAP, assessments) is carried out by qualified professionals we appoint.</p>
{ph("Downloadable service sheet: a designed PDF version of this page for landlords and agents.")}</div></section>'''
    page("cost-guide.html","Cost guide","Guide prices for Tectora Projects services: strip-out, decorating, flooring, CAD, planning drawings, retrofit and project management.", body, "services")

    # ---------- PARTNERS
    body = hero("Work with us","For landlords, letting agents, architects, builders and trades.",'<a href="{R}index.html">Home</a> / Work with us') + f'''
<section class="section"><div class="wrap grid g3">
<div class="card"><h3>Landlords &amp; agents</h3><p>Void refreshes, EPC C upgrades, floor plans and a portfolio retainer that keeps compliance on track.</p><a class="more" href="{{R}}services/retrofit/portfolio-retainer.html">Portfolio retainer →</a></div>
<div class="card"><h3>Architects &amp; designers</h3><p>Overflow CAD capacity: planning sets, PDF-to-CAD, 3D models, drawn to your standards.</p><a class="more" href="{{R}}services/remote-cad.html">Remote CAD →</a></div>
<div class="card"><h3>Builders</h3><p>Outsourced estimating, tender pricing, drawings and building regs handling.</p><a class="more" href="{{R}}services/estimating-pm/outsourced-estimating.html">Outsourced estimating →</a></div>
</div></section>
<section class="section alt"><div class="wrap" style="max-width:820px"><h2>Join our trade network</h2><p class="lead">We're building a network of reliable, insured trades and installers across West and South West London: plasterers, electricians (Part P), plumbers, Gas Safe engineers, carpenters, roofers, insulation and MCS installers.</p>
<form class="form-card" name="trade-partner" method="POST" action="https://formsubmit.co/{SITE["email"]}">
<input type="hidden" name="_subject" value="New trade partner sign-up - Tectora Projects website"><input type="hidden" name="_next" value="{SITE["url"]}/thank-you.html"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false"><input type="text" name="_honey" class="hidden" tabindex="-1" autocomplete="off">
<div class="row"><div class="field"><label>Name</label><input name="name" required></div><div class="field"><label>Business name</label><input name="business"></div></div>
<div class="row"><div class="field"><label>Trade</label><input name="trade" required placeholder="e.g. Plasterer"></div><div class="field"><label>Areas covered</label><input name="areas"></div></div>
<div class="row"><div class="field"><label>Phone</label><input name="phone" type="tel" required></div><div class="field"><label>Email</label><input name="email" type="email" required></div></div>
<div class="field"><label>Accreditations &amp; insurance</label><textarea name="accreditations" rows="3" placeholder="e.g. Gas Safe no., NICEIC, TrustMark, MCS, public liability cover"></textarea></div>
<div class="field"><label class="check"><input type="checkbox" name="consent" required> I agree to Tectora Projects storing these details to contact me about work, as set out in the <a href="{{R}}privacy.html">privacy policy</a>.</label></div>
<button class="btn btn-primary" type="submit">Register interest</button></form></div></section>'''
    page("partners.html","Work with us","Partner with Tectora Projects: services for landlords, agents, architects and builders, and a trade network for subcontractors.", body, "")

    # ---------- NEWS
    posts = [("Winter draught-proofing checklist","Ten gaps to seal before the cold sets in."),("EPC C for landlords: what to plan now","How to find the cheapest route to band C."),("Do you need planning permission for a rear extension?","Permitted development, prior approval and LDCs explained.")]
    cards = "".join(f'<div class="card"><span class="tag">Coming soon</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in posts)
    body = hero("News &amp; guides","Practical advice on building, design and making homes warmer.",'<a href="{R}index.html">Home</a> / News') + f'<section class="section"><div class="wrap">{ph("Blog: guides help Google rank the site. We can write and add a new post whenever you like.")}<div class="grid g3" style="margin-top:24px">{cards}</div></div></section>'
    page("news.html","News & guides","Guides and news from Tectora Projects on refurbishment, planning, retrofit and energy efficiency.", body, "")

    # ---------- LEGAL
    privacy = f'''<section class="section"><div class="wrap prose">
{ph("Draft privacy policy: check it reflects how you actually handle data before going live.")}
<h2>Who we are</h2><p>{E(SITE["name"])} is a trading name of {E(SITE["legal_name"])} (company no. {E(SITE["company_no"])}), registered office {E(SITE["reg_office"])}. We are the data controller for personal data collected through this website. ICO registration: {E(SITE["ico_no"])}. Contact: <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>.</p>
<h2>What we collect</h2><p>When you send an enquiry or register as a trade partner, we collect the details you provide: name, contact details, postcode, project information and any files you upload.</p>
<h2>Why we use it</h2><p>To respond to your enquiry, prepare quotes, and deliver and manage work you ask us to carry out. Our lawful basis is taking steps at your request before entering into a contract, and our legitimate interest in running the business. We do not sell your data or use it for unrelated marketing without your consent.</p>
<h2>Who we share it with</h2><p>Our website host (GitHub Pages), our form delivery service (FormSubmit), our email provider (Google Workspace), and, where needed for your project, subcontractors and specialists working on it. Some providers may process data outside the UK under appropriate safeguards.</p>
<h2>How long we keep it</h2><p>Enquiries that don't go ahead are deleted within 12 months. Records for completed work are kept for up to 7 years for legal, tax and insurance purposes.</p>
<h2>Cookies</h2><p>This website does not use advertising or tracking cookies. The map uses map tiles from CARTO and OpenStreetMap, which receive your IP address to deliver the images.</p>
<h2>Your rights</h2><p>You can ask to access, correct or delete your data, or object to how we use it, by emailing us. You can also complain to the Information Commissioner's Office at <a href="https://ico.org.uk" rel="noopener">ico.org.uk</a>.</p></div></section>'''
    page("privacy.html","Privacy policy","How Tectora Projects collects and uses personal data.", hero("Privacy policy","How we handle your information.") + privacy, "")
    terms = f'''<section class="section"><div class="wrap prose">{ph("Draft website terms. Your terms of business for jobs should be in each written quote; a solicitor or trade body template is worth considering.")}
<h2>Website information</h2><p>Information and guide prices on this website are general and do not form an offer. Prices are confirmed only in a written quote.</p>
<h2>Quotes and work</h2><p>All work is carried out under the terms set out in your written quote, which take priority over anything on this website.</p>
<h2>Liability</h2><p>We take care to keep this website accurate but cannot guarantee it is free of errors. Nothing here limits liability that cannot be limited by law.</p>
<h2>Contact</h2><p>{E(SITE["legal_name"])}, {E(SITE["reg_office"])}. <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p></div></section>'''
    page("terms.html","Terms","Website terms of use for Tectora Projects.", hero("Terms","Website terms of use.") + terms, "")
    page("404.html","Page not found","Page not found.", hero("Page not found","Sorry, that page doesn't exist.") + '<section class="section"><div class="wrap"><a class="btn btn-primary" href="/index.html">Go to the home page</a></div></section>')

    # ---------- SEO files
    PAGES[:] = list(dict.fromkeys(PAGES))
    sm = "".join(f"<url><loc>{SITE['url']}/{'' if p=='index.html' else p}</loc></url>" for p in PAGES)
    open(os.path.join(OUT,"sitemap.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE['url']}/sitemap.xml\n")
    open(os.path.join(OUT,"CNAME"),"w").write(SITE["url"].replace("https://","") + "\n")
    open(os.path.join(OUT,".nojekyll"),"w").write("")
    print(f"Built {len(PAGES)} pages into {os.path.abspath(OUT)}")

if __name__ == "__main__":
    build()
