"""Pictures, search titles, longer service pages and guides. Edit words here, then run: python3 build.py

Facts come from the pages listed under "sources". Re-check them at least once a year.
"""
# Free stock photos from Pexels (free for business use). None of them show Tectora's own work, and the footer says so.
# name: (width, height, description for people who can't see it, Pexels photo number)
PHOTOS = {
 "london-terraces": (1300, 908, "A row of Victorian terraced houses with bay windows in London", 17160711),
 "thermal-terrace": (1300, 909, "Illustration of Victorian terraced houses as a thermal camera might show them, with the windows, doors and bays glowing brightest", 17160711),  # our recoloured version of london-terraces, not a real reading
 "front-door": (1000, 750, "A panelled front door with a brass letterbox", 40478569),
 "loft": (1000, 750, "A loft with bare joists and no insulation between them", 333649),
 "bills": (1000, 750, "Someone working through household bills with a calculator", 6963847),
 "condensation": (900, 675, "Condensation running down a cold window", 11488801),
 "bay-window-house": (900, 675, "A brick terraced house with a bay window and sash windows", 17463572),
 "keys": (1000, 750, "A hand holding keys at an open front door", 30332492),
 "plan-drawing": (1000, 750, "Someone drawing on a floor plan with a pencil and scale rule", 11269740),
 "floor-plan": (1000, 750, "Hands flattening out a printed house floor plan", 9052461),
 "warm-living-room": (1000, 750, "A warm, softly lit living room", 7851906),
 "rooftops": (900, 675, "Rows of terraced houses and gardens seen from above", 8314405),
 "brick-terrace": (1000, 750, "A street of red brick terraced houses", 13657362),
}
CAT_PHOTO = {"energy-upgrades":"warm-living-room","epcs-landlords":"brick-terrace","design":"plan-drawing","cad":"floor-plan","project-management":"plan-drawing"}
SERVICE_PHOTO = {"draught-proofing":"front-door","loft-insulation":"loft","eco-check":"bills","warm-room":"bay-window-house","damp-ventilation-check":"condensation",
 "whole-home-plan":"warm-living-room","epc":"brick-terrace","epc-c-plan":"keys","ready-to-let":"keys","rental-energy-refresh":"keys","house-layouts":"floor-plan","planning-pack":"plan-drawing"}

# What shows as the headline in Google: (title, description). Pages not listed use their own name.
SEO = {
 "energy-upgrades": ("Home energy upgrades in London","Draught-proofing from £250, loft insulation from £400 and energy checks from £195 across London and beyond. Clear guide prices and a written quote first."),
 "epcs-landlords": ("EPCs and landlord services in London","EPCs for sales and lettings, costed plans to reach band C before 2030, and compliance dates kept in one place for landlords and agents."),
 "draught-proofing": ("Draught-proofing in London, from £250","Doors, windows, letterboxes, floors and loft hatches sealed across London and beyond. From £250 a home, with a fixed written quote before we start."),
 "loft-insulation": ("Loft insulation in London, from £400","Loft insulation topped up to 270 mm, with the hatch sealed and ventilation kept clear. From £400 across London and beyond. Send photos for a quote."),
 "eco-check": ("Home energy check and advice in London","Find out which improvements to do first, what they cost and what funding to check. Homeowner Eco Check, £195 to £350, taken off a larger package."),
 "warm-room": ("Secondary glazing and draught-proofing in London","Make one cold room warm without replacing the windows. Secondary glazing and full draught-proofing from £500, across London and beyond."),
 "epc": ("EPC certificates in London, £65 to £95","Need an EPC to sell or let? Fixed prices, with availability confirmed before you book, across London and beyond."),
 "epc-c-plan": ("EPC C plans for London landlords","The most cost-effective route from your current rating to band C before October 2030, costed and in the right order. £295 to £595."),
 "floor-insulation": ("Timber floor insulation in London","Insulation fitted between the joists of cold timber floors, with the airflow underneath kept clear. Quoted per job across London and beyond."),
 "damp-ventilation-check": ("Damp and ventilation checks in London","Find out why a room is damp or mouldy, and what to fix before you insulate. Plain English findings and a prioritised list of fixes."),
}

EST_D = ("Energy Saving Trust: draught-proofing","https://energysavingtrust.org.uk/advice/draught-proofing/")
EST_L = ("Energy Saving Trust: roof and loft insulation","https://energysavingtrust.org.uk/advice/roof-and-loft-insulation/")
GOV_PRS = ("GOV.UK: energy performance of privately rented homes","https://www.gov.uk/government/consultations/improving-the-energy-performance-of-privately-rented-homes-2025-update")
GOV_HEM = ("GOV.UK: new-style Energy Performance Certificates","https://www.gov.uk/government/consultations/home-energy-model-energy-performance-certificates")
GOV_WARM = ("GOV.UK: Warm Homes: Local Grant","https://www.gov.uk/apply-warm-homes-local-grant")
GOV_FIND = ("GOV.UK: find an energy certificate","https://www.gov.uk/find-energy-certificate")

# Longer service pages. Each block is (heading, paragraphs, bullet points)
DETAIL = {
 "draught-proofing": dict(blocks=[
   ("Signs your home needs it",[],["Curtains move when the windows are shut","You can feel cold air at skirting boards, floorboards or the letterbox","A room cools down soon after the heating goes off","Doors or sash windows rattle in the wind"]),
   ("What we do on the day",["We walk round with you first, find where the air is getting in, and agree what to seal. Most of the materials are brush strips, compression seals, flexible filler and covers, so your doors and windows still open as they should."],[]),
   ("What we leave open",["A home still needs fresh air. We don't block airbricks, trickle vents, extractor fans, or any vent that serves a fire, boiler or cooker. If a room is already damp, we'll suggest fixing that first."],[]),
   ("What changes the price",[],["How many doors and windows need sealing","Sash windows, which take longer than modern casements","Gaps in floorboards and around skirting","Access, parking and how far we travel"])],
  faqs=[("How much could draught-proofing save?","The Energy Saving Trust estimates about £55 a year for draught-proofing windows, doors and floors in a typical home in Great Britain. The bigger difference for most people is comfort: rooms feel warmer at the same thermostat setting."),
        ("Can you draught-proof sash windows?","Usually, yes. Brush strips can be fitted around the frame while keeping the original windows. If the timber is rotten or the cords have gone, we'll tell you what needs repairing first."),
        ("Can I have a quote without a visit?","Often. Send photos of the doors, windows and any gaps, and say how many there are. We'll give you a guide price, then a fixed written quote.")],
  sources=[EST_D]),
 "loft-insulation": dict(blocks=[
   ("Is it worth doing?",["It depends on what's there now. The Energy Saving Trust estimates that going from no insulation to 270 mm saves about £190 a year in a typical three-bedroom semi. Topping up from 120 mm saves only about £17 a year, so if you already have that much we'll usually suggest looking at draughts first."],[]),
   ("What we check first",[],["How deep the existing insulation is, and whether it's dry","Signs of roof leaks or condensation","Ventilation at the eaves","Cables and downlights that mustn't be covered","Safe access and anything stored up there"]),
   ("What we do on the day",["We lay the new insulation across the joists, keep the eaves clear so the loft can breathe, then insulate and seal the hatch. If wiring or downlights need attention, a registered electrician does that before we cover anything."],[]),
   ("What changes the price",[],["The size of the loft and how much insulation is there","How easy it is to get into and move around","Clearing stored items or removing old boarding","Any repairs or electrical work needed first"])],
  faqs=[("How deep should loft insulation be?","At least 270 mm is recommended for mineral wool. You can check yours with a ruler from the hatch, without climbing in."),
        ("Can I still use the loft for storage?","Yes, but boards laid straight on the joists squash the insulation and make it work less well. Raised boarding keeps the full depth. Tell us if you need storage and we'll include it in the quote."),
        ("Could I get a grant instead?","Possibly. If your EPC is D to G and your household income is £36,000 a year or less, check the government's Warm Homes: Local Grant before you pay for anything. Work under that scheme is arranged by your council.")],
  sources=[EST_L, GOV_WARM]),
 "eco-check": dict(blocks=[
   ("Why start here",["It's easy to spend money on the wrong thing. New windows won't fix a cold floor, and insulation can make damp worse if the ventilation isn't right. The Eco Check tells you what to do first, what can wait and what isn't worth doing."],[]),
   ("What we ask you for",[],["Your EPC, if you have one. We can look it up","A year of gas and electricity use, or recent bills","Photos of the loft, windows, heating and any problem areas","Which rooms are uncomfortable, and when"]),
   ("What you get",["A short report in plain English: your home's weak points, a ranked list of improvements with rough costs, and the grants worth checking. We don't sell boilers, heat pumps or windows, so there's no product to push."],[])],
  faqs=[("Is this the same as an EPC?","No. An EPC is an official certificate lodged on the national register. The Eco Check is practical advice about what to do next, and it doesn't replace an EPC if you're selling or letting."),
        ("Do you need to visit?","Not always. Many homes can be reviewed from photos, bills and a call. If something needs seeing in person, we'll arrange a visit in our area."),
        ("What if I go ahead with the work?","The Eco Check fee comes off a larger package, such as a whole-home energy plan.")],
  sources=[GOV_FIND, GOV_WARM]),
 "warm-room": dict(blocks=[
   ("When it makes sense",[],["One room is always colder than the rest","You like your original windows, or can't change them","You work from home and only need to heat one room properly","You want a result now, before planning bigger work"]),
   ("How it works",["Secondary glazing is a slim second pane fitted inside the existing window. It cuts draughts and holds a layer of still air, and it can usually be opened or removed for cleaning. We seal the door, floor and window gaps at the same visit so the whole room benefits."],[]),
   ("What changes the price",[],["The size and number of windows","Whether the panes need to slide, hinge or lift out","The condition of the existing frames"])],
  faqs=[("Do I need permission?","Secondary glazing sits inside, so most homes don't need planning permission. Listed buildings may need consent, and tenants or leaseholders should check with their landlord or freeholder."),
        ("Will it stop condensation?","It can reduce it on the glass, but damp air still has to go somewhere. We check the ventilation as part of the job.")],
  sources=[]),
 "epc": dict(blocks=[
   ("How it works",["Tell us the address, property type and number of bedrooms. We confirm availability and the fixed price before you book. The visit covers the building, insulation, windows, heating and lighting, and the certificate is then lodged on the national register."],[]),
   ("Do you already have one?",["EPCs last 10 years. Check yours free on the government's register before you pay for a new one. If it's still valid and you haven't changed the home, you may not need another."],[]),
   ("How to get ready",["An EPC can only count what is visible or what you can prove."],["Make sure the loft hatch can be opened","Find receipts or guarantees for insulation, windows and heating","Have the boiler make and model to hand","Clear access to the meters, hot water cylinder and heating controls"]),
   ("New-style EPCs are coming",["The government plans to replace the current EPC with a new version in the second half of 2027. Existing certificates stay valid until they run out."],[])],
  faqs=[("When do I need an EPC?","When you sell, let or build a home, with a few exceptions. It has to be ordered before the property is marketed."),
        ("Can you improve my rating as well?","Yes. We can turn the result into a costed plan and carry out or manage the work, such as draught-proofing and loft insulation.")],
  sources=[GOV_FIND, GOV_HEM]),
 "epc-c-plan": dict(blocks=[
   ("Why plan now",["Privately rented homes in England and Wales are due to meet a new standard by 1 October 2030, with spending capped at £10,000 a property. A home rated C or above before 1 October 2029 will count as compliant until that EPC runs out."],[]),
   ("What we look for",[],["Mistakes or missing evidence on the current EPC","Low-cost work that could lift the rating","Measures that would be wasted money for that property","Work that is best done between tenants"]),],
  faqs=[("Which properties should I do first?","Start with homes rated D or below, then look at when each EPC runs out and when the tenancy is likely to change."),
        ("Are the rules final?","The government has confirmed its decision, but the regulations still need Parliament's approval and details could change. We check the current position before we finish your plan.")],
  sources=[GOV_PRS, GOV_HEM]),
}

UPDATED = "2026-12-30"
HK = ("Housekeep: draught-proofing cost guide, London prices","https://housekeep.com/cost-guide/handyman/draught-proofing/")
FAN = ("Fantastic Services: draught-proofing cost guide, London prices","https://www.fantasticservices.com/cost-guides/handyman/draught-proofing/")
SASH1 = ("Sash Window Draught Proofing: cost page","https://sashwindowdraughtproofing.com/cost-of-draught-proofing/")
SASH2 = ("Sash Windows London: draught-proofing sash windows","https://sashwindows.london/sash-windows-articles/draught-proofing-sash-windows/")
GOV_VAT = ("GOV.UK: VAT Notice 708/6","https://www.gov.uk/guidance/vat-on-energy-saving-materials-and-heating-equipment-notice-7086")

# Pictures and charts inside guides. {R} is filled in by build.py.
def figure(name, w, h, alt, cls=""):
    return f'<figure class="fig {cls}"><img src="{{R}}assets/{name}.svg" width="{w}" height="{h}" alt="{alt}" loading="lazy"></figure>'
def key(items):
    return '<ol class="fig-key">' + "".join(f"<li><b>{a}</b> {b}</li>" for a, b in items) + "</ol>"
def ranges(rows, top, ticks):
    """Low-to-high price bars. rows: (label, unit, low, high)."""
    r = "".join(f'<li><span class="l">{a}<small>{u}</small></span><span class="t" aria-hidden="true"><i style="left:{lo/top*100:.1f}%;width:{(hi-lo)/top*100:.1f}%"></i></span><b>£{lo} to £{hi}</b></li>' for a, u, lo, hi in rows)
    ax = "".join(f'<span style="left:{t/top*100:.1f}%">£{t}</span>' for t in ticks)
    return f'<ul class="ranges">{r}</ul><div class="ranges-axis" aria-hidden="true"><div>{ax}</div></div>'
def bill(rows):
    """Example bill: (item, low, high). The total is added up here."""
    lo, hi = sum(x[1] for x in rows), sum(x[2] for x in rows)
    return '<div class="table-wrap"><table class="table bill"><thead><tr><th scope="col">Job</th><th scope="col">Low</th><th scope="col">High</th></tr></thead><tbody>' + "".join(f"<tr><td>{a}</td><td>£{b}</td><td>£{c}</td></tr>" for a, b, c in rows) + f"</tbody><tfoot><tr><td>Total</td><td>£{lo}</td><td>£{hi}</td></tr></tfoot></table></div>"

# Newest first. A block is (heading, paragraphs, bullets) with an optional picture, chart or table as a fourth part.
GUIDES = [
 dict(slug="draught-proofing-cost-london", title="How much does draught-proofing cost in London?", photo="bay-window-house", date="2026-12-31",
  seo="Draught-proofing cost in London: 2026 prices",
  desc="Typical London prices for doors, windows, floors, chimneys and loft hatches, plus what a whole house comes to.",
  blocks=[
   ("The short answer",["Expect to pay roughly £190 to £500 to draught-proof a whole home in London, going by the whole-home prices two London firms publish. A bigger house with bare floorboards can cost more. Original sash windows usually cost a lot more, so they're covered separately below.",
     "Our own price starts at £250 a home, with a written quote before any work starts."],[]),
   ("Where the draughts get in",["Blue arrows show cold air coming in. Red arrows show warm air escaping."],[],
     figure("draught-points",1098,888,"Section through a terraced house with six numbered draught points: a door with a letterbox, the windows, the loft hatch, an open chimney, the ground floorboards and a pipe under the kitchen sink") +
     key([("Outside doors and letterbox.","Gaps round the frame, under the door and through the flap."),("Windows.","Worn or missing seals, and sashes that rattle."),("Loft hatch.","Warm air rises and leaks out round the edges."),("Unused chimney.","It pulls warm air out of the room all day."),("Floorboards and skirting.","Cold air comes up from the space below."),("Pipe holes.","Often hidden under the sink or behind the washing machine.")])),
   ("What each part costs",["These are typical London prices, including fitting."],[],
     ranges([("Letterbox","each",10,20),("Loft hatch","each",15,35),("Outside door","each",15,40),("Window, standard seals","each",15,40),("Unused chimney","each",20,45),("Floorboards","per room",60,120)],120,[0,40,80,120])),
   ("Why one small job costs more",["Those prices work best when several jobs are done in one visit. Many firms have a minimum charge, and one London firm lists £91 for the first hour. Sealing one door on its own could cost nearly as much as sealing the door, letterbox and loft hatch together."],[]),
   ("Example: a two-bedroom terrace",["Here's how those prices add up for a house with six ordinary windows and bare floorboards in two rooms."],[],
     bill([("2 outside doors",30,80),("1 letterbox",10,20),("6 windows, standard seals",90,240),("1 loft hatch",15,35),("1 unused chimney",20,45),("Floorboards in 2 rooms",120,240)])),
   ("Sash windows cost more",["Sash windows slide, so a stick-on seal won't last. The sashes are normally taken out and fitted with brush strips, shown in green below. Two sash window specialists list prices from £150 to £700 a window, and one of them adds VAT. The higher prices usually include an overhaul or repairs."],[],
     figure("sash-draughts",840,870,"A sash window with four numbered draught points and green brush strips around both sashes","small") +
     key([("The sides,","where the sashes slide."),("The middle,","where the two sashes meet."),("The bottom,","where the sash closes on the sill."),("The pulley holes,","which open into the hollow frame.")])),
   ("What pushes the price up or down",[],["Condition: rotten frames and loose boards need repairing first","Access: furniture, fitted carpet or high windows add time","Number of jobs: one visit for everything is cheaper than several","Doing the easy parts yourself: letterbox covers and foam strips cost about £5 to £15 each"]),
   ("Does it pay for itself?",["The Energy Saving Trust puts the saving at about £55 a year for windows, doors and floors in a typical home, and about £45 a year for an open chimney. So a £250 job on windows, doors and floors could take four or five years to pay back. Most people notice the comfort sooner."],[]),
   ("Check the VAT",["If a VAT-registered firm supplies and fits draught strips in your home, the VAT rate is 0% until 31 March 2027. After that it's due to go back to 5%. Strips you buy to fit yourself are charged at the normal rate."],[])],
  related="draught-proof-older-house", related_text="Doing some of it yourself? Never block airbricks, extractor fans or vents for gas appliances and stoves. For what to seal and what to leave open, read",
  sources=[HK, FAN, SASH1, SASH2, EST_D, GOV_VAT], services=["draught-proofing","warm-room","eco-check"]),
 dict(slug="draught-proof-older-house", title="How to draught-proof an older house", photo="front-door",
  related="draught-proofing-cost-london", related_text="For a price breakdown, read",
  desc="Where draughts get in, what you can do yourself, what to leave open and what it costs. A plain guide for Victorian, Edwardian and 1930s homes.",
  blocks=[
   ("Find the draughts first",["Pick a windy day, shut everything and turn off extractor fans. Hold the back of a damp hand near doors, windows, skirting boards, the loft hatch and anywhere a pipe goes through a wall. You'll feel the cold spots. Write them down room by room."],[]),
   ("Start with the cheap, easy ones",[],["Letterbox: a brush or flap cover","Keyholes: a small cover plate","External doors: a brush strip at the bottom and seals round the frame","Loft hatch: a strip of foam seal, plus insulation on top","Pipe holes: filler or expanding foam, depending on the size of the gap"]),
   ("Windows",["Casement windows usually need a self-adhesive seal around the opening part. Sash windows are different: they slide, so they need brush strips that let them move. That's fiddly to do well, and worth paying for if you want to keep the originals."],[]),
   ("Floors and skirting",["Bare floorboards over a ventilated space let in a lot of cold air. A flexible filler or strips that push into the gaps work better than hard filler, which cracks as the boards move. Seal along the skirting too."],[]),
   ("Unused chimneys",["An open chimney pulls warm air out all day. A removable chimney draught excluder or a cap on the pot will slow it down. Never block a flue that's in use, and leave a little ventilation in an unused one so it stays dry."],[]),
   ("What not to seal",["Leave airbricks, trickle vents, extractor fans and underfloor grilles alone. Never cover a vent that serves a gas fire, boiler, stove or cooker. Kitchens and bathrooms need somewhere for moisture to go."],[]),
   ("What it costs and saves",["The Energy Saving Trust puts professional draught-proofing of windows and doors at around £250 for a whole house, and the saving at about £55 a year for windows, doors and floors. Older homes with sash windows and bare floors often cost more. Most people do it because the rooms feel better."],[])],
  sources=[EST_D], services=["draught-proofing","warm-room","floor-insulation"]),
 dict(slug="loft-insulation-top-up", title="Is topping up your loft insulation worth it?", photo="loft",
  desc="How to measure what you have, what 270 mm saves, and when your money is better spent elsewhere.",
  blocks=[
   ("Measure what you have",["Open the hatch and push a ruler down to the ceiling, without climbing in. Check a few spots if you can. If the insulation is level with the top of the joists, it's often around 100 mm."],[]),
   ("What the numbers say",["The recommended depth is at least 270 mm. For a typical three-bedroom semi in Great Britain, the Energy Saving Trust gives these figures:"],["No insulation to 270 mm: about £750 to install, saving about £190 a year","120 mm to 270 mm: about £600 to install, saving about £17 a year"]),
   ("So when is it worth it?",["If you have little or nothing, it's one of the best things you can do. If you already have 120 mm or so in good condition, the saving is small. Draughts, a leaky hatch or missing patches are usually the better first job. A top-up can still make sense if you're chasing an EPC band or the insulation is damaged."],[]),
   ("Check these before you add more",[],["Damp or leaks: fix them first","Eaves: leave a gap so air can move through","Downlights and cables: don't cover them until an electrician says it's safe","Water tanks and pipes: lag them, because the loft will be colder"]),
   ("Look for help with the cost",["If your home is rated D to G and your household income is £36,000 a year or less, check the Warm Homes: Local Grant. Some postcodes and benefits qualify too."],[])],
  sources=[EST_L, GOV_WARM], services=["loft-insulation","draught-proofing","eco-check"]),
 dict(slug="epc-c-2030-landlords", title="EPC C by 2030: what landlords should do now", photo="brick-terrace",
  desc="The confirmed dates and spending cap, how the new-style EPC fits in, and a sensible order of work for landlords in England and Wales.",
  blocks=[
   ("What has been confirmed",["In January 2026 the government published its decision on privately rented homes in England and Wales. The main points are:"],["One deadline of 1 October 2030","Spending capped at £10,000 a property, with exemptions lasting 10 years","Homes rated C or above on the current EPC before 1 October 2029 count as compliant until that certificate runs out","After that, a home has to meet a fabric standard, plus either a heating or a smart readiness standard"]),
   ("What is still to come",["The regulations need Parliament's approval, so details can change. The new-style EPC, which has separate ratings for the building, the heating and smart readiness, is planned for the second half of 2027."],[]),
   ("What to do now",[],["Look up every property on the government's EPC register, and note the rating and end date","Check the details are right. Missing evidence of insulation or a newer boiler can pull a rating down","Put homes rated D or below at the top of the list","Get a costed plan before buying anything, so the money goes on measures that count","Do messy work, such as floors and lofts, between tenancies","Keep receipts, photos and certificates as evidence"]),
   ("Be careful with promises",["Nobody can guarantee a rating before the work is done and assessed. Ask any firm to show you how the modelled result was worked out, and who will produce the final certificate."],[])],
  sources=[GOV_PRS, GOV_HEM, GOV_FIND], services=["epc-c-plan","epc","rental-energy-refresh"]),
]
