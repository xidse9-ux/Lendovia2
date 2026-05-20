#!/usr/bin/env python3
# Complete i18n fix for index.html
import re, sys

with open('/home/user/NEWfF2/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# ─────────────────────────────────────────────────────────────────────────────
# A. Add data-i18n to review-title divs
# ─────────────────────────────────────────────────────────────────────────────
title_re = re.compile(r'<div class="review-title">')
title_count = [0]
def repl_rtitle(m):
    title_count[0] += 1
    return f'<div class="review-title" data-i18n="rv-{title_count[0]}-title">'
html = title_re.sub(repl_rtitle, html)
print(f"Wired {title_count[0]} review-title elements")

# ─────────────────────────────────────────────────────────────────────────────
# B. Add data-i18n to review-text paragraphs
# ─────────────────────────────────────────────────────────────────────────────
body_re = re.compile(r'<p class="review-text">')
body_count = [0]
def repl_rbody(m):
    body_count[0] += 1
    return f'<p class="review-text" data-i18n="rv-{body_count[0]}-body">'
html = body_re.sub(repl_rbody, html)
print(f"Wired {body_count[0]} review-text elements")

# ─────────────────────────────────────────────────────────────────────────────
# C. Wire project select options across all 4 selects
# ─────────────────────────────────────────────────────────────────────────────
proj_map = [
    ('Famille &amp; loisirs', 'proj-famille'),
    ('Mobilité',              'proj-mobilite'),
    ('Travaux',               'proj-travaux'),
    ('Immobilier',            'proj-immobilier'),
    ('Voyage',                'proj-voyage'),
    ('Santé',                 'proj-sante'),
    ('Études',                'proj-etudes'),
    ('Projet personnel',      'proj-perso'),
    ('Professionnel',         'proj-pro'),
    ('Transition écologique', 'proj-eco'),
    ('Regroupement de crédits','proj-regroupement'),
]
for label, key in proj_map:
    old = f'<option>{label}</option>'
    new = f'<option value="{key}" data-i18n="{key}">{label}</option>'
    html = html.replace(old, new)
    print(f"  option: {key}")

# ─────────────────────────────────────────────────────────────────────────────
# D. Wire wizard card .lbl divs + update onclick to use keys
# ─────────────────────────────────────────────────────────────────────────────
wizard_onclick_map = [
    ("wSelectProj(this,'Famille & loisirs')", "wSelectProj(this,'proj-famille')"),
    ("wSelectProj(this,'Mobilité')",           "wSelectProj(this,'proj-mobilite')"),
    ("wSelectProj(this,'Travaux')",            "wSelectProj(this,'proj-travaux')"),
    ("wSelectProj(this,'Immobilier')",         "wSelectProj(this,'proj-immobilier')"),
    ("wSelectProj(this,'Voyage')",             "wSelectProj(this,'proj-voyage')"),
    ("wSelectProj(this,'Santé')",              "wSelectProj(this,'proj-sante')"),
    ("wSelectProj(this,'Études')",             "wSelectProj(this,'proj-etudes')"),
    ("wSelectProj(this,'Projet personnel')",   "wSelectProj(this,'proj-perso')"),
    ("wSelectProj(this,'Professionnel')",      "wSelectProj(this,'proj-pro')"),
    ("wSelectProj(this,'Transition écologique')","wSelectProj(this,'proj-eco')"),
    ("wSelectProj(this,'Regroupement de crédits')","wSelectProj(this,'proj-regroupement')"),
]
for old, new in wizard_onclick_map:
    html = html.replace(old, new)

wizard_lbl_map = [
    ('<div class="lbl">Famille &amp; loisirs</div>', '<div class="lbl" data-i18n="proj-famille">Famille &amp; loisirs</div>'),
    ('<div class="lbl">Mobilité</div>',               '<div class="lbl" data-i18n="proj-mobilite">Mobilité</div>'),
    ('<div class="lbl">Travaux</div>',                '<div class="lbl" data-i18n="proj-travaux">Travaux</div>'),
    ('<div class="lbl">Immobilier</div>',             '<div class="lbl" data-i18n="proj-immobilier">Immobilier</div>'),
    ('<div class="lbl">Voyage</div>',                 '<div class="lbl" data-i18n="proj-voyage">Voyage</div>'),
    ('<div class="lbl">Santé</div>',                  '<div class="lbl" data-i18n="proj-sante">Santé</div>'),
    ('<div class="lbl">Études</div>',                 '<div class="lbl" data-i18n="proj-etudes">Études</div>'),
    ('<div class="lbl">Projet personnel</div>',       '<div class="lbl" data-i18n="proj-perso">Projet personnel</div>'),
    ('<div class="lbl">Professionnel</div>',          '<div class="lbl" data-i18n="proj-pro">Professionnel</div>'),
    ('<div class="lbl">Transition écologique</div>',  '<div class="lbl" data-i18n="proj-eco">Transition écologique</div>'),
    ('<div class="lbl">Regroupement de crédits</div>','<div class="lbl" data-i18n="proj-regroupement">Regroupement de crédits</div>'),
]
for old, new in wizard_lbl_map:
    html = html.replace(old, new)
print("Wired wizard card labels")

# ─────────────────────────────────────────────────────────────────────────────
# E. Wire srEditType "Non précisé" option (only inside srEditType select)
# ─────────────────────────────────────────────────────────────────────────────
html = html.replace(
    '<option value="">Non précisé</option>',
    '<option value="" data-i18n="lbl-non-precise">Non précisé</option>'
)

# ─────────────────────────────────────────────────────────────────────────────
# G. Replace STEP_TITLES/STEP_SUBS with dynamic functions
# ─────────────────────────────────────────────────────────────────────────────
old_steps = """const STEP_TITLES={
  1:'Quel est votre projet ?',
  2:'Montant et durée',
  3:'Vos coordonnées',
  4:'Demande enregistrée !'
};
const STEP_SUBS={
  1:'Tous les champs sont obligatoires',
  2:'Ajustez votre simulation',
  3:'Renseignez vos informations',
  4:''
};"""
new_steps = """function getStepTitle(s){var d=T[currentLang]||T['fr'];return d['wizard-step'+s+'-title']||T['fr']['wizard-step'+s+'-title']||'';}
function getStepSub(s){var d=T[currentLang]||T['fr'];return d['wizard-step'+s+'-sub']||T['fr']['wizard-step'+s+'-sub']||'';}"""
html = html.replace(old_steps, new_steps)
print("Replaced STEP_TITLES/STEP_SUBS with functions")

# ─────────────────────────────────────────────────────────────────────────────
# H+I. Update wNext step title/sub assignments
# ─────────────────────────────────────────────────────────────────────────────
html = html.replace(
    "if(h)h.textContent=STEP_TITLES[step]||'';",
    "if(h)h.textContent=getStepTitle(step);"
)
html = html.replace(
    "if(sub)sub.textContent=STEP_SUBS[step]||'';",
    "if(sub)sub.textContent=getStepSub(step);"
)

# ─────────────────────────────────────────────────────────────────────────────
# J. Fix "Progression :" label in wNext()
# ─────────────────────────────────────────────────────────────────────────────
html = html.replace(
    "document.getElementById('progLbl').innerHTML='Progression : <strong>'+p+'%</strong>';",
    "document.getElementById('progLbl').innerHTML=(T[currentLang]['lbl-progression']||T['fr']['lbl-progression']||'Progression')+' : <strong>'+p+'%</strong>';"
)

# ─────────────────────────────────────────────────────────────────────────────
# K. Fix wRecapType display (translate from key)
# ─────────────────────────────────────────────────────────────────────────────
html = html.replace(
    "document.getElementById('wRecapType').textContent=wProjSelected||'Non précisé';",
    "document.getElementById('wRecapType').textContent=wProjSelected?(T[currentLang][wProjSelected]||T['fr'][wProjSelected]||wProjSelected):(T[currentLang]['lbl-non-precise']||T['fr']['lbl-non-precise']||'Non précisé');"
)

# ─────────────────────────────────────────────────────────────────────────────
# L. Fix "mois" in recap
# ─────────────────────────────────────────────────────────────────────────────
html = html.replace(
    "document.getElementById('wRecapDur').textContent=d+' mois';",
    "document.getElementById('wRecapDur').textContent=d+' '+(T[currentLang]['lbl-mois']||T['fr']['lbl-mois']||'mois');"
)

# ─────────────────────────────────────────────────────────────────────────────
# M. Fix simProjLabel from select (translate the key)
# ─────────────────────────────────────────────────────────────────────────────
html = html.replace(
    "  simProjLabel=proj;\n  var sAmt=document.getElementById('sAmt');",
    "  simProjLabel=(T[currentLang][proj]||T['fr'][proj]||proj);\n  var sAmt=document.getElementById('sAmt');"
)

# ─────────────────────────────────────────────────────────────────────────────
# Extract FR review titles and bodies for T dictionary
# ─────────────────────────────────────────────────────────────────────────────
# After step A, titles have data-i18n="rv-N-title" data-i18n="rv-N-title">TEXT</div>
title_extract = re.compile(r'data-i18n="rv-(\d+)-title">([^<]+)</div>')
body_extract  = re.compile(r'data-i18n="rv-(\d+)-body">([^<]+)</p>')

fr_titles = {}
fr_bodies = {}
for m in title_extract.finditer(html):
    fr_titles[int(m.group(1))] = m.group(2)
for m in body_extract.finditer(html):
    fr_bodies[int(m.group(1))] = m.group(2)

print(f"Extracted {len(fr_titles)} FR titles, {len(fr_bodies)} FR bodies")

# EN translations of titles
en_titles = {
    1: "Electric car financed in 48h, without a hitch",
    2: "Maldives honeymoon, dream come true",
    3: "Bathroom renovated without touching savings",
    4: "Music lessons financed, daughter thrilled",
    5: "€340 less per month, finally breathing again",
    6: "Photography equipment financed, studio up and running",
    7: "Family SUV with no down payment, fixed rate guaranteed",
    8: "Canada road trip, approval the same evening",
    9: "Solar panels + insulation, a profitable investment",
    10: "Peaceful wedding, exact quote throughout",
    11: "3 loans into 1, €280 saved every month",
    12: "Artisan bakery opened thanks to Lendovia",
    13: "Motorcycle financed in 72h, good overall service",
    14: "Mediterranean cruise, simple and honest",
    15: "Kitchen redone without mortgage, mission accomplished",
    16: "Sports equipment for 3 children in 24h",
    17: "Restaurant expansion, cash flow preserved",
    18: "Day after applying, car already financed",
    19: "Iceland trip as a couple, simulation accurate to the euro",
    20: "Extended terrace, no property guarantee required",
    21: "Home gym financed with ease",
    22: "Two loans merged, monthly payment reduced",
    23: "Hair salon equipped, successful launch",
    24: "Professional van obtained quickly",
    25: "Japan family trip, everything financed in 2 days",
    26: "Double-glazed windows fitted, impeccable service",
    27: "Memorable anniversary thanks to Lendovia",
    28: "Efficient consolidation, monthly burden lightened",
    29: "Creative workshop opened, attentive advisor",
    30: "Hybrid SUV financed without the slightest surprise",
    31: "Thailand family trip, perfect online process",
    32: "Parquet laid throughout the living room, good service",
    33: "Holiday camp for the children, no complications",
    34: "Food truck launched, business loan approved",
    35: "Car obtained without travel, 100% online",
    36: "Morocco family trip, financing granted the next day",
    37: "Sauna renovated, no guarantee required",
    38: "Dance lessons for my daughter, simple and fast",
    39: "Debt consolidation, transparent advisor",
    40: "Physiotherapy practice equipped, delighted",
    41: "48h financing, no unnecessary documents",
    42: "Lapland family trip, funds transferred in 24h",
    43: "Boiler replaced before winter, perfect timing",
    44: "Baptism organized serenely, thank you Lendovia",
    45: "Monthly payment halved, truly relieved",
    46: "Independent beautician, loan granted quickly",
    47: "Professional van, very competitive rate",
    48: "Spain family trip, ultra-fast financing",
    49: "Partial renovation completed, service to improve",
    50: "Intimate wedding, clear offer with no surprises",
    51: "Photo studio created thanks to Lendovia, delighted",
    52: "Saloon financed in 24h, flawless process",
    53: "Tanzania safari, application approved in 48h",
    54: "Roof renovated before winter, great service",
    55: "Family celebration organized thanks to Lendovia",
    56: "Successful consolidation, rate significantly reduced",
    57: "Flower shop equipped, top-class advisor",
    58: "Family minivan, a few days' wait",
    59: "Crete family trip, financing with no stress at all",
    60: "External insulation, energy savings guaranteed",
    61: "Equestrian camp for my daughter, approved in 24h",
    62: "Solid consolidation, advisor honest throughout",
    63: "Dental practice modernized, excellent financing",
    64: "New saloon, no unpleasant surprises",
    65: "Australia family trip, truly smooth financing",
    66: "Veranda built, deadline met with minor delays",
    67: "40th birthday, everything financed easily",
    68: "Correct service but delays could be improved",
    69: "Alfa Romeo financed in 48h, truly delighted",
    70: "Sicily family trip, application approved same evening",
    71: "Tiled terrace, high-quality service",
    72: "Daughter's communion organized serenely",
    73: "Everything simplified, monthly payment significantly reduced",
    74: "Fashion boutique opened, Lendovia made it possible",
    75: "Professional van, unbeatable rate",
    76: "New York family trip, funds transferred in 24h",
    77: "Parquet laid, good service with a little wait",
    78: "Baptism organized without the slightest stress",
    79: "Successful consolidation, I highly recommend",
    80: "Pharmacy modernized, truly top-class advisor",
    81: "Tesla financed, ultra-simple and fast process",
    82: "Maldives as a couple, dream easily fulfilled",
    83: "Open-plan kitchen completed, magnificent result",
    84: "Aeolian Islands family trip, express financing",
    85: "Three loans consolidated, €300 saved per month",
    86: "Bakery opened, Lendovia believed in my project",
    87: "Electric car financed in 48h, impeccable",
    88: "Brazil family trip, financing without a hitch",
    89: "Garden landscaped, fast and very clear service",
    90: "Twin birth well prepared thanks to Lendovia",
    91: "Correct consolidation, a few days' delay",
    92: "New city car, financing granted the next day",
    93: "Azores family trip, ultra-fast financing",
    94: "Bathroom redone, truly impeccable service",
    95: "Successful birthday party, thank you Lendovia",
    96: "Yoga studio opened, patient and attentive advisor",
    97: "Camper van fitted out for travel, financed in 24h",
    98: "Northern Portugal family trip, very satisfied",
    99: "Pool installed, competitive rate guaranteed",
    100: "Parents' 50th anniversary celebrated thanks to Lendovia",
}

# EN translations of bodies
en_bodies = {
    1: "Electric car financed in 48h. 100% online process, no travel required. Fixed rate clear from the start, no surprises along the way.",
    2: "Our Maldives honeymoon financed in one day. We expected much more paperwork. Truly impressed by the speed and clarity of the service.",
    3: "Full bathroom renovated without touching our savings. The advisor was direct and transparent. I will use them again without hesitation.",
    4: "My daughter's music lessons financed over 12 months. Light monthly payment, impeccable service, nothing to complain about.",
    5: "4 loans consolidated into one. Monthly payment dropped by €340. The file took 5 days, a bit long, but the result was well worth it.",
    6: "Photography equipment for my studio financed in 3 days. The advisor understood my business and adapted the term to my seasonality. Very professional.",
    7: "New family SUV financed with no down payment. Fixed rate, stable monthly payment, no hidden clauses. Exactly what we were looking for.",
    8: "Road trip to Canada with the children. Approval the same evening as the application. 24 months go fast when you have good memories.",
    9: "Solar panels and roof insulation financed together. The energy savings practically cover the monthly payments. A truly profitable investment.",
    10: "Wedding financed cleanly, without stress. Everything was clear in the simulation, nothing changed at the time of the fund transfer.",
    11: "From 3 loans to 1. I save €280 per month. The assessment was serious and the advisor honest about timelines. I highly recommend.",
    12: "Artisan bakery opened thanks to Lendovia. The first organisation to believe in my startup project. I am sincerely grateful to them.",
    13: "Motorcycle financed in 72h. Very good overall. I would have appreciated an SMS confirmation in addition to the email, but nothing blocking.",
    14: "Family cruise in the Mediterranean. Simple, fast, honest. Exactly what we were looking for, no fuss.",
    15: "Kitchen completely redone, without a mortgage. That was our absolute condition. Lendovia respected it and the result is magnificent.",
    16: "Sports equipment for our three children. File accepted in 24h. Customer service available and genuinely pleasant.",
    17: "Restaurant extension financed without blocking my cash flow. Solid arrangement, competitive rate. I will use Lendovia again.",
    18: "Car financing obtained the day after the application. In Sweden we are used to long processes. Here it was a very pleasant surprise.",
    19: "Trip to Iceland with my husband. The simulation was accurate to the euro. I loved the total transparency of the service.",
    20: "Terrace extension financed quickly. No property guarantee required – that was what decided it for us.",
    21: "Home gym equipment. Application on Tuesday, funds received on Thursday. Lendovia keeps its promises.",
    22: "Two auto and consumer loans consolidated. Monthly payment dropped by €190. The advisor was clear and realistic about timelines. Good service.",
    23: "Hair salon fully equipped thanks to Lendovia. File put together in 48h. The advisor adapted the financing to my business plan.",
    24: "Van for my delivery business financed in 3 days. Competitive rate, adapted instalments. Truly satisfied with the service.",
    25: "Trip to Japan with the children. Funds transferred in 48h. The online form was clear and the team very responsive. We recommend.",
    26: "All windows replaced with double glazing. File handled properly, honest rate. Lendovia simplified the entire process.",
    27: "Big 40th birthday celebration financed in 24h. Perfect evening, no financial stress. Light instalments over 18 months. Perfect.",
    28: "Three loans consolidated, monthly burden halved. The assessment was serious and fees clear from the start. Very happy.",
    29: "Pottery workshop opened thanks to Lendovia financing. The advisor took time to understand my project before proposing an offer. Bravo.",
    30: "Hybrid SUV financed over 36 months. Fixed rate, no hidden clauses, stable monthly payment. Exactly as the advisor had announced.",
    31: "Trip to Thailand with my two children. Everything managed from the phone, no appointments. The funds were there before the flights were even booked.",
    32: "Parquet laid throughout the apartment. File processed in 4 days, a bit more than expected, but the quality of service more than compensates.",
    33: "Holiday camp stay for my two sons. Online application, reply in 24h, fast transfer. No complications from start to finish.",
    34: "My food truck opened thanks to Lendovia financing. Professional file well studied, rate adapted to the seasonality of my business.",
    35: "Car financing approved without leaving home. The interface is clear, documents easy to send. A truly modern service.",
    36: "Family trip to Morocco. Application sent in the evening, approval the next morning. We could book immediately. Perfect service.",
    37: "Traditional sauna fully renovated. Lendovia required no property guarantee. The file was processed in 4 days. Very satisfied.",
    38: "Classical dance lessons financed over 10 months. The online simulation was accurate. The transfer was quick. I am very satisfied.",
    39: "Two loans consolidated into one. The advisor was honest about conditions and timelines. Satisfactory result despite a 6-day wait.",
    40: "Physiotherapy practice fully equipped thanks to Lendovia. The financing was adapted to my patient schedule. Excellent service.",
    41: "Van financed in 48h. The process is streamlined: no unnecessary documents, no appointments, everything done online. Perfect.",
    42: "Lapland Christmas trip with the children. Application on Wednesday, funds received on Thursday. The children were not disappointed!",
    43: "Boiler replaced before the cold spell. File approved in 3 days, installation completed on time. Lendovia saved me from a difficult winter.",
    44: "Our son's baptism organised without financial stress. Lendovia financed the ceremony and the meal in a single loan. Everything was perfect.",
    45: "Three loans consolidated into one. My monthly payment went from €680 to €340. The file took a week but the wait was worth it.",
    46: "My beauty salon equipped thanks to Lendovia. The advisor believed in my project from the first exchange. File completed in 3 days.",
    47: "Refrigerated van for my catering business financed in 4 days. Fixed competitive rate, monthly payment adapted to my seasonality.",
    48: "Week in Andalusia. Financing agreement received within hours. The children loved it, and I loved Lendovia. I'll be back.",
    49: "Bathroom renovation financed. The file took over a week. Communication during processing was a little insufficient. Acceptable result.",
    50: "Small wedding financed properly. The offer was clear, the instalments reasonable. Nothing to say about the seriousness of Lendovia.",
    51: "Professional photo studio opened thanks to Lendovia financing. The amount granted matched my startup budget exactly.",
    52: "German saloon financed in 24h. I submitted the file in the morning, positive reply in the evening. Fixed rate, no unpleasant surprises.",
    53: "Family safari in Tanzania financed in 48h. Lendovia made this dream accessible. The advisor was responsive and the offer very competitive.",
    54: "Complete roof replacement before winter. File accepted in 3 days. The advisor was professional and the offer exactly what we expected.",
    55: "Large family gathering for my mother's 70th birthday. Lendovia financed everything quickly. The party was magnificent and the instalments very light.",
    56: "Four loans consolidated into one. The overall rate dropped by 2.1 points. The assessment was serious and the result excellent.",
    57: "Flower shop fully equipped thanks to Lendovia. The advisor took time to understand my seasonality. Truly human service.",
    58: "New minivan financed for the family. The file took 6 days instead of the 3 announced, but the rate was excellent. Overall satisfied.",
    59: "Holidays in Crete with the children. Online application on Sunday, approval on Monday. Funds available before the booking was even made.",
    60: "External thermal insulation of the house. Financing in 4 days, without property guarantee. The heating savings cover the instalments.",
    61: "Equestrian camp for my daughter financed in one day. Simple, transparent, no hidden fees. Lendovia truly deserves its reputation.",
    62: "Five loans consolidated into one. Monthly payment dropped by €520. The advisor was honest about timelines and conditions. Recommended.",
    63: "Dental practice equipment renewed thanks to Lendovia. Financial arrangement adapted to my variable income. High-quality service.",
    64: "Saloon financed over 60 months. Fixed rate announced from the simulation, identical at signing. Comfortable monthly payment. Perfectly satisfied.",
    65: "Trip to Australia with my two sons. Approval in 48h, funds available in 72h. The adventure started well before departure thanks to Lendovia.",
    66: "Veranda construction financed over 48 months. The file required some back and forth but the advisor was always available.",
    67: "Surprise party for my husband's 40th birthday. Financing approved in 24h. Perfect organisation thanks to Lendovia's financial support.",
    68: "Financing for my carpentry workshop. The rate was correct but the file took 10 days. Internal communication could be improved.",
    69: "My Alfa Romeo financing approved in 48h. Very smooth online process. Competitive rate and monthly payment in line with the simulation.",
    70: "Week in Sicily with our children. Positive reply the evening of the application. Funds available the next morning. Excellent service.",
    71: "Terrace fully tiled thanks to Lendovia financing. File processed in 3 days. Light instalments over 24 months. Perfectly satisfied.",
    72: "Communion ceremony and meal financed by Lendovia. Application accepted in 24h. The celebration was magnificent, no financial stress.",
    73: "Three loans into one. Monthly payment reduced by €290. The advisor explained each step well. I recommend without hesitation.",
    74: "My ready-to-wear boutique opened thanks to Lendovia. The advisor believed in my project from the start. Financing in 4 days. Thank you!",
    75: "Van for my catering business financed in 3 days. Excellent fixed rate, instalments adapted to my seasonality. Very professional.",
    76: "Trip to New York with my sons. Funds received in 24h. Everything went exactly as promised in the simulation. Lendovia is reliable.",
    77: "Parquet laid throughout the apartment. File processed in 5 days, slightly longer than announced. The quality of follow-up compensates. Good experience.",
    78: "Our daughter's baptism organised without stress. Lendovia financed the ceremony and the meal in a single clear and transparent loan.",
    79: "Two auto loans consolidated. Monthly payment dropped by €180. The process was well explained at every step. Very satisfied with the result.",
    80: "Pharmacy equipment renewed. Lendovia financing adapted to my regulatory constraints. Competent and available advisor.",
    81: "Tesla Model 3 financed in 48h. No physical steps, everything online. The rate was among the lowest on the market. Excellent experience.",
    82: "Honeymoon in the Maldives financed in 48h. The simulation was accurate to the euro. Light instalments over 18 months. An unforgettable memory.",
    83: "Open-plan kitchen completely redone. Financing granted without property guarantee. The result is exactly what we wanted.",
    84: "Aeolian Islands holiday with the children. Financing in 24h. The children loved it, so did I. And the instalments are very reasonable.",
    85: "Three loans consolidated into one. I save €300 per month. The assessment was very serious and the advisor clear on all conditions.",
    86: "My bakery opened thanks to Lendovia. First organisation to accept my startup application. I owe them a lot. Human and competent service.",
    87: "My first electric car financed with no down payment. Entirely online process, competitive fixed rate. I couldn't have dreamt better.",
    88: "Big trip to Brazil as a family. Application on Friday, approval on Monday. Funds available from Tuesday. Truly reliable service.",
    89: "Complete garden landscaping financed in 3 days. The tradesperson's quote and Lendovia financing were perfectly coordinated. Bravo.",
    90: "Twin birth calmly prepared. Lendovia financed the necessary equipment without hesitation. Fast service and very understanding advisor.",
    91: "Two loans consolidated. Processing time of 7 days, a bit more than expected. But the result is satisfactory and the monthly payment well reduced.",
    92: "My city car financed in 24h. I submitted the file in the evening, approval the next morning. Fixed rate announced from the simulation, kept at signing.",
    93: "Azores holiday with the whole family. Approval received within hours. Lendovia makes travel accessible without compromising service quality.",
    94: "Bathroom completely redone. File accepted in 3 days. The advisor guided each step well. Magnificent result. I recommend.",
    95: "Big party for my wife's 50th birthday. Financing in 24h, no complications. The evening was perfect and the instalments very light.",
    96: "My yoga studio opened thanks to Lendovia. The advisor took time to understand my project. Financing adapted to my gradual launch.",
    97: "Camper van fitted out for our nomadic life financed in 24h. Perfect online process, competitive rate. We hit the road two weeks later. Thank you Lendovia.",
    98: "Discovering northern Portugal with my children. Financing in 24h, funds available the next day. A wonderful experience with Lendovia.",
    99: "Above-ground pool installed in the garden. Financing without property guarantee, competitive rate. The advisor was available throughout the file.",
    100: "Parents' 50th anniversary surprise celebration. Lendovia financed the evening within hours. Perfect from start to finish.",
}

# ─────────────────────────────────────────────────────────────────────────────
# N. Build and insert IIFE ext3 with all new T keys
# ─────────────────────────────────────────────────────────────────────────────

# Project categories translations
proj_translations = {
    'proj-famille':       {'fr':'Famille & loisirs','en':'Family & leisure','de':'Familie & Freizeit','es':'Familia y ocio','it':'Famiglia e tempo libero','pt':'Família e lazer','sv':'Familj & fritid','fi':'Perhe ja vapaa-aika','sk':'Rodina a voľný čas'},
    'proj-mobilite':      {'fr':'Mobilité','en':'Mobility','de':'Mobilität','es':'Movilidad','it':'Mobilità','pt':'Mobilidade','sv':'Mobilitet','fi':'Liikkuvuus','sk':'Mobilita'},
    'proj-travaux':       {'fr':'Travaux','en':'Home improvements','de':'Renovierungen','es':'Obras','it':'Lavori','pt':'Obras','sv':'Renoveringar','fi':'Remontit','sk':'Stavebné práce'},
    'proj-immobilier':    {'fr':'Immobilier','en':'Real estate','de':'Immobilien','es':'Inmobiliario','it':'Immobiliare','pt':'Imobiliário','sv':'Fastigheter','fi':'Kiinteistöt','sk':'Nehnuteľnosti'},
    'proj-voyage':        {'fr':'Voyage','en':'Travel','de':'Reisen','es':'Viajes','it':'Viaggio','pt':'Viagem','sv':'Resor','fi':'Matkailu','sk':'Cestovanie'},
    'proj-sante':         {'fr':'Santé','en':'Health','de':'Gesundheit','es':'Salud','it':'Salute','pt':'Saúde','sv':'Hälsa','fi':'Terveys','sk':'Zdravie'},
    'proj-etudes':        {'fr':'Études','en':'Education','de':'Bildung','es':'Educación','it':'Istruzione','pt':'Educação','sv':'Utbildning','fi':'Koulutus','sk':'Vzdelanie'},
    'proj-perso':         {'fr':'Projet personnel','en':'Personal project','de':'Persönliches Projekt','es':'Proyecto personal','it':'Progetto personale','pt':'Projeto pessoal','sv':'Personligt projekt','fi':'Henkilökohtainen projekti','sk':'Osobný projekt'},
    'proj-pro':           {'fr':'Professionnel','en':'Professional','de':'Professionell','es':'Profesional','it':'Professionale','pt':'Profissional','sv':'Professionellt','fi':'Ammatillinen','sk':'Profesionálny'},
    'proj-eco':           {'fr':'Transition écologique','en':'Green transition','de':'Ökologischer Wandel','es':'Transición ecológica','it':'Transizione ecologica','pt':'Transição ecológica','sv':'Grön omställning','fi':'Ekologinen siirtymä','sk':'Ekologická transformácia'},
    'proj-regroupement':  {'fr':'Regroupement de crédits','en':'Loan consolidation','de':'Kreditbündelung','es':'Agrupación de créditos','it':'Consolidamento dei prestiti','pt':'Agrupamento de créditos','sv':'Lånekonsolidering','fi':'Lainojen yhdistäminen','sk':'Zlúčenie úverov'},
}

# Wizard step titles/subs
wizard_translations = {
    'wizard-step1-title': {'fr':'Quel est votre projet ?','en':'What is your project?','de':'Was ist Ihr Vorhaben?','es':'¿Cuál es su proyecto?','it':'Qual è il suo progetto?','pt':'Qual é o seu projeto?','sv':'Vad är ditt projekt?','fi':'Mikä on projektisi?','sk':'Aký je váš projekt?'},
    'wizard-step2-title': {'fr':'Montant et durée','en':'Amount and duration','de':'Betrag und Laufzeit','es':'Importe y plazo','it':'Importo e durata','pt':'Montante e prazo','sv':'Belopp och löptid','fi':'Summa ja kesto','sk':'Suma a doba'},
    'wizard-step3-title': {'fr':'Vos coordonnées','en':'Your contact details','de':'Ihre Kontaktdaten','es':'Sus datos de contacto','it':'I suoi dati di contatto','pt':'Os seus dados de contacto','sv':'Dina kontaktuppgifter','fi':'Yhteystietosi','sk':'Vaše kontaktné údaje'},
    'wizard-step4-title': {'fr':'Demande enregistrée !','en':'Application registered!','de':'Antrag eingegangen!','es':'¡Solicitud registrada!','it':'Domanda registrata!','pt':'Pedido registado!','sv':'Ansökan registrerad!','fi':'Hakemus rekisteröity!','sk':'Žiadosť zaregistrovaná!'},
    'wizard-step1-sub':   {'fr':'Tous les champs sont obligatoires','en':'All fields are required','de':'Alle Felder sind Pflichtfelder','es':'Todos los campos son obligatorios','it':'Tutti i campi sono obbligatori','pt':'Todos os campos são obrigatórios','sv':'Alla fält är obligatoriska','fi':'Kaikki kentät ovat pakollisia','sk':'Všetky polia sú povinné'},
    'wizard-step2-sub':   {'fr':'Ajustez votre simulation','en':'Adjust your simulation','de':'Passen Sie Ihre Simulation an','es':'Ajuste su simulación','it':'Adatta la tua simulazione','pt':'Ajuste a sua simulação','sv':'Justera din simulering','fi':'Säädä simulaatiotasi','sk':'Upravte svoju simuláciu'},
    'wizard-step3-sub':   {'fr':'Renseignez vos informations','en':'Enter your information','de':'Geben Sie Ihre Daten ein','es':'Introduzca sus datos','it':'Inserisca i suoi dati','pt':'Introduza os seus dados','sv':'Ange dina uppgifter','fi':'Syötä tietosi','sk':'Zadajte svoje údaje'},
    'wizard-step4-sub':   {'fr':'','en':'','de':'','es':'','it':'','pt':'','sv':'','fi':'','sk':''},
}

# Misc labels
misc_translations = {
    'lbl-progression': {'fr':'Progression','en':'Progress','de':'Fortschritt','es':'Progreso','it':'Avanzamento','pt':'Progresso','sv':'Framsteg','fi':'Edistyminen','sk':'Postup'},
    'lbl-non-precise': {'fr':'Non précisé','en':'Not specified','de':'Nicht angegeben','es':'No especificado','it':'Non specificato','pt':'Não especificado','sv':'Ej angivet','fi':'Ei määritelty','sk':'Nešpecifikované'},
}

# Build ext3 dict: {lang: {key: value}}
langs = ['fr','en','de','es','it','pt','sv','fi','sk']
ext3 = {l: {} for l in langs}

# Project cats
for key, vals in proj_translations.items():
    for l in langs:
        ext3[l][key] = vals[l]

# Wizard
for key, vals in wizard_translations.items():
    for l in langs:
        ext3[l][key] = vals[l]

# Misc
for key, vals in misc_translations.items():
    for l in langs:
        ext3[l][key] = vals[l]

# Review keys — FR for all langs, EN override
for i in range(1, 101):
    tk = f'rv-{i}-title'
    bk = f'rv-{i}-body'
    fr_t = fr_titles.get(i, '')
    fr_b = fr_bodies.get(i, '')
    en_t = en_titles.get(i, fr_t)
    en_b = en_bodies.get(i, fr_b)
    for l in langs:
        ext3[l][tk] = en_t if l == 'en' else fr_t
        ext3[l][bk] = en_b if l == 'en' else fr_b

# Serialize to JS
def js_str(s):
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"

lines = ["(function(){var ext3={"]
for l in langs:
    kv_parts = []
    for k, v in ext3[l].items():
        kv_parts.append(f'{js_str(k)}:{js_str(v)}')
    lines.append(f"{js_str(l)}:{{" + ",".join(kv_parts) + "},")
lines.append("};")
lines.append("for(var l in ext3){if(T[l])for(var k in ext3[l])T[l][k]=ext3[l][k];}})();")
iife_ext3 = "\n".join(lines)

# Insert before closing </script>
# Find position after the end of ext2 IIFE
insert_marker = "for(var l in ext2){if(T[l])for(var k in ext2[l])T[l][k]=ext2[l][k];}\n})();"
insert_pos = html.find(insert_marker)
if insert_pos == -1:
    print("ERROR: Could not find ext2 IIFE end marker!")
    sys.exit(1)

insert_pos += len(insert_marker)
html = html[:insert_pos] + "\n\n" + iife_ext3 + html[insert_pos:]
print("Inserted ext3 IIFE")

# ─────────────────────────────────────────────────────────────────────────────
# Write output
# ─────────────────────────────────────────────────────────────────────────────
with open('/home/user/NEWfF2/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Done! All changes applied.")
