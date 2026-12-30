#!/usr/bin/env python3
"""Builds Diego Adame's landing site. Usage: python3 build.py <out_dir> [site_url]"""
import html, json, os, re, sys
from PIL import Image

OUT = sys.argv[1]
SITE = sys.argv[2].rstrip("/") if len(sys.argv) > 2 else "SITE_URL"
UPDATED = "December 30, 2026"
UPDATED_ES = "30 de diciembre de 2026"
PHONE = "562-832-2366"
SMS = "sms:+15628322366"
TEL = "tel:+15628322366"

CSS = """
:root{--navy:#0b1626;--navy2:#11243d;--gold:#e9b44c;--ink:#16202e;--mute:#5a6779;--line:#dfe5ee;--bg:#f6f8fb}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;overflow-wrap:anywhere;font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:#fff}
a{color:#1d5fbf}img{max-width:100%}
.wrap{max-width:860px;margin:0 auto;padding:0 20px}
header.top{background:var(--navy);color:#fff}
header.top .wrap{display:flex;flex-wrap:wrap;align-items:center;gap:6px 18px;padding-top:12px;padding-bottom:12px}
.brand{font-weight:800;color:#fff;text-decoration:none;margin-right:auto}
.brand span{color:var(--gold)}
nav{display:flex;flex-wrap:wrap;min-width:0}
nav a{color:#c8d6ea;text-decoration:none;font-size:15px;margin-right:12px;white-space:nowrap}
nav a:hover{color:#fff}
.hero{background:linear-gradient(120deg,var(--navy),var(--navy2));color:#fff;padding:44px 0 40px}
.kicker{color:var(--gold);font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:13px}
h1{font-size:clamp(28px,5vw,42px);line-height:1.12;margin:10px 0 14px;letter-spacing:-.01em}
.lead{font-size:19px;color:#dbe5f3;max-width:700px;margin:0 0 22px}
.btn{display:inline-block;background:var(--gold);color:#1a1300;font-weight:800;text-decoration:none;padding:13px 20px;border-radius:10px;margin:0 10px 8px 0}
.btn.ghost{background:transparent;color:#fff;border:1.5px solid #5d7394}
main section{padding:30px 0;border-bottom:1px solid var(--line)}
h2{font-size:25px;line-height:1.2;margin:0 0 12px}
h3{font-size:18px;margin:18px 0 6px}
ul,ol{padding-left:22px}li{margin:5px 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;padding:0;list-style:none}
.cards a{display:block;border:1px solid var(--line);border-radius:12px;padding:14px 16px;text-decoration:none;color:var(--ink);background:#fff;height:100%}
.cards a b{display:block;color:#123;margin-bottom:3px}.cards a span{color:var(--mute);font-size:15px}
.tool{background:var(--bg);border:1px solid var(--line);border-radius:14px;padding:20px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
label{display:block;font-size:14px;font-weight:600;color:var(--mute)}
input[type=number]{width:100%;padding:10px;border:1px solid #c5cfdc;border-radius:8px;font-size:17px;margin-top:4px}
.out{margin-top:16px;display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px}
.out div{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px}
.out small{display:block;color:var(--mute);font-size:13px}.out b{font-size:22px}
.note{font-size:14px;color:var(--mute)}
.check{list-style:none;padding:0}.check li{padding:9px 0;border-bottom:1px solid var(--line)}
.check label{font-size:16.5px;font-weight:500;color:var(--ink)}
.check input{width:19px;height:19px;margin-right:10px;vertical-align:-3px}
table{border-collapse:collapse;width:100%;font-size:15.5px}th,td{border:1px solid var(--line);padding:9px 10px;text-align:left;vertical-align:top}th{background:var(--bg)}
.tablewrap{overflow-x:auto}
.faq h3{margin-top:20px}
.about{display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.about img{width:120px;height:120px;border-radius:50%;object-fit:cover;object-position:50% 20%}
.cta{background:var(--navy);color:#fff;padding:34px 0;text-align:center}
.cta h2{color:#fff}.cta p{color:#c8d6ea;margin-top:0}
footer{padding:24px 0 40px;font-size:14px;color:var(--mute)}
footer a{color:var(--mute)}
"""

JS = """
function $(i){return document.getElementById(i)}
function num(i){var v=parseFloat($(i).value);return isNaN(v)?0:v}
function usd(n){return (n<0?'-$':'$')+Math.abs(Math.round(n)).toLocaleString('en-US')}
function pmt(loan,rate,yrs){var r=rate/100/12,n=yrs*12;return r===0?loan/n:loan*r/(1-Math.pow(1+r,-n))}
function hack(){if(!$('h_price'))return;var p=num('h_price'),d=num('h_down')/100,loan=p*(1-d);
 var pi=pmt(loan,num('h_rate'),30),tax=p*num('h_tax')/100/12,other=num('h_ins')+num('h_mi');
 var total=pi+tax+other,net=total-num('h_rent');
 $('h_o1').textContent=usd(p*d);$('h_o2').textContent=usd(total);$('h_o3').textContent=usd(net)}
function inv(){if(!$('i_price'))return;var p=num('i_price'),d=num('i_down')/100,loan=p*(1-d);
 var rent=num('i_rent')*12,eff=rent*(1-num('i_vac')/100),exp=eff*num('i_exp')/100+p*num('i_tax')/100;
 var noi=eff-exp,debt=pmt(loan,num('i_rate'),30)*12,cf=noi-debt,cash=p*d;
 $('i_o1').textContent=usd(noi);$('i_o2').textContent=p?(noi/p*100).toFixed(1)+'%':'-';
 $('i_o3').textContent=usd(cf/12);$('i_o4').textContent=cash?(cf/cash*100).toFixed(1)+'%':'-'}
function net(){if(!$('s_price'))return;var p=num('s_price');
 var fees=p*num('s_comm')/100+p*num('s_close')/100;
 $('s_o1').textContent=usd(fees);$('s_o2').textContent=usd(p-fees-num('s_payoff'))}
document.addEventListener('input',function(){hack();inv();net()});
document.addEventListener('DOMContentLoaded',function(){hack();inv();net();
 var boxes=document.querySelectorAll('.check input');
 boxes.forEach(function(b,i){var k=location.pathname+'#'+i;
  try{b.checked=localStorage.getItem(k)==='1'}catch(e){}
  b.addEventListener('change',function(){try{localStorage.setItem(k,b.checked?'1':'0')}catch(e){}})})});
"""

NAV_EN = [("index.html", "Home"), ("first-time-home-buyer-southeast-la.html", "First-time buyers"),
          ("duplex-house-hack-los-angeles.html", "Duplex / house hack"),
          ("down-payment-assistance-los-angeles-county.html", "Down payment help"),
          ("out-of-state-investors-los-angeles.html", "Investors"),
          ("sell-your-home-southeast-la.html", "Sellers"), ("es-primer-comprador.html", "Español")]
NAV_ES = [("es-primer-comprador.html", "Primer comprador"), ("es-duplex-house-hack.html", "Dúplex"),
          ("es-ayuda-para-el-enganche.html", "Ayuda para el enganche"), ("index.html", "English")]

AGENT_LD = {
    "@context": "https://schema.org", "@type": "RealEstateAgent", "name": "Diego Adame",
    "description": "Real estate agent with LPT Realty, Inc. (DRE #02145151) serving Southeast Los Angeles. "
                   "Focus: first-time buyers, duplexes, house hacks and small multifamily.",
    "telephone": "+1-562-832-2366", "image": SITE + "/diego-adame.jpg", "url": SITE + "/",
    "knowsLanguage": ["en", "es"],
    "areaServed": [{"@type": "City", "name": c + ", California"} for c in
                   ["Pico Rivera", "Downey", "Whittier", "Montebello", "Norwalk", "Santa Fe Springs"]],
    "memberOf": {"@type": "Organization", "name": "LPT Realty, Inc."},
    "identifier": {"@type": "PropertyValue", "name": "California DRE license", "value": "02145151"},
    "sameAs": ["https://www.zillow.com/profile/DiegoAdameRealtor", "https://www.instagram.com/adame13realtor",
               "https://www.facebook.com/diego13adame", "https://www.tiktok.com/@adame13realtor", "https://www.linkedin.com/in/diego-adame-3b3966229",
               "https://partner.realestate/agents/diego-adame/"],
}


def esc(s):
    return html.escape(s, quote=True)


def strip(s):
    return re.sub(r"<[^>]+>", "", s)


def faq_html(faqs, title):
    out = ['<section class="faq"><div class="wrap"><h2>%s</h2>' % title]
    for q, a in faqs:
        out.append("<h3>%s</h3><p>%s</p>" % (q, a))
    out.append("</div></section>")
    return "".join(out)


def page(fn, lang, title, desc, kicker, h1, lead, body, faqs, alt=None):
    es = lang == "es"
    nav = NAV_ES if es else NAV_EN
    navh = "".join('<a href="%s">%s</a>' % n for n in nav)
    ld = [AGENT_LD]
    if faqs:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": strip(q),
             "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]})
    url = SITE + "/" + ("" if fn == "index.html" else fn)
    alts = ""
    if alt:
        alts = '<link rel="alternate" hreflang="%s" href="%s/%s">' % ("en" if es else "es", SITE, alt)
        alts += '<link rel="alternate" hreflang="%s" href="%s">' % (lang, url)
    t = {
        "text": "Envíame un texto: " if es else "Text me: ", "call": "Llamar" if es else "Call",
        "faq": "Preguntas frecuentes" if es else "Common questions",
        "cta_h": "¿Listo para ver sus números?" if es else "Want your real numbers?",
        "cta_p": ("Mándeme un texto con la ciudad y su presupuesto. Le contesto yo, en español o inglés."
                  if es else "Text me the city and your budget. I answer myself, in English or Spanish."),
        "upd": ("Actualizado el " + UPDATED_ES) if es else ("Last updated " + UPDATED),
        "disc": ("Las cifras son estimados y no son una oferta de préstamo. No soy prestamista, abogado ni "
                 "asesor de impuestos. Los programas y las reglas cambian; confirme con su prestamista. "
                 "Igualdad de oportunidades en la vivienda."
                 if es else
                 "Figures are estimates and not a loan offer. I'm not a lender, attorney or tax advisor. "
                 "Programs and rules change; confirm with your lender. Equal Housing Opportunity."),
    }
    h = """<!DOCTYPE html>
<html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s">%s<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website">
<meta property="og:image" content="%s/diego-adame.jpg">
<style>%s</style>
<script type="application/ld+json">%s</script>
</head><body>
<header class="top"><div class="wrap"><a class="brand" href="index.html">Diego Adame <span>·</span> LPT Realty, Inc.</a><nav>%s</nav></div></header>
<div class="hero"><div class="wrap"><div class="kicker">%s</div><h1>%s</h1><p class="lead">%s</p>
<a class="btn" href="%s">%s%s</a><a class="btn ghost" href="%s">%s</a></div></div>
<main>%s%s</main>
<div class="cta"><div class="wrap"><h2>%s</h2><p>%s</p><a class="btn" href="%s">%s%s</a></div></div>
<footer><div class="wrap"><p><b>Diego Adame</b>, real estate agent · LPT Realty, Inc. · DRE #02145151 · Partner Real Estate team · %s · <a href="%s">%s</a></p>
<p>%s</p><p>%s</p></div></footer>
<script>%s</script></body></html>""" % (
        lang, esc(title), esc(desc), url, alts, esc(title), esc(desc), SITE, CSS,
        json.dumps(ld, ensure_ascii=False), navh, kicker, h1, lead, SMS, t["text"], PHONE, TEL, t["call"],
        body, faq_html(faqs, t["faq"]) if faqs else "",
        t["cta_h"], t["cta_p"], SMS, t["text"], PHONE,
        "Southeast Los Angeles", TEL, PHONE, t["disc"], t["upd"], JS)
    with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
        f.write(h)
    return fn, title, desc


def sec(h2, inner):
    return '<section><div class="wrap"><h2>%s</h2>%s</div></section>' % (h2, inner)


PAGES = []

# ---------------------------------------------------------------- tools
def hack_tool(es=False):
    L = (["Precio de compra ($)", "Enganche (%)", "Tasa de interés (%)", "Impuesto predial (% al año)",
          "Seguro de la casa ($/mes)", "Seguro hipotecario ($/mes)", "Renta de la otra unidad ($/mes)",
          "Enganche", "Pago mensual total", "Lo que usted paga después de la renta",
          "Estimado con préstamo a 30 años a tasa fija. Cambie cada número por el de su prestamista."]
         if es else
         ["Purchase price ($)", "Down payment (%)", "Interest rate (%)", "Property tax (% per year)",
          "Home insurance ($/mo)", "Mortgage insurance ($/mo)", "Rent from the other unit ($/mo)",
          "Down payment", "Total monthly payment", "What you pay after rent",
          "Estimate on a 30-year fixed loan. Replace every number with your lender's."])
    return """<div class="tool"><div class="grid">
<label>%s<input type="number" id="h_price" value="850000" step="5000"></label>
<label>%s<input type="number" id="h_down" value="3.5" step="0.5"></label>
<label>%s<input type="number" id="h_rate" value="7" step="0.125"></label>
<label>%s<input type="number" id="h_tax" value="1.25" step="0.05"></label>
<label>%s<input type="number" id="h_ins" value="150" step="10"></label>
<label>%s<input type="number" id="h_mi" value="350" step="10"></label>
<label>%s<input type="number" id="h_rent" value="2200" step="50"></label></div>
<div class="out"><div><small>%s</small><b id="h_o1">-</b></div><div><small>%s</small><b id="h_o2">-</b></div>
<div><small>%s</small><b id="h_o3">-</b></div></div><p class="note">%s</p></div>""" % tuple(L)


INV_TOOL = """<div class="tool"><div class="grid">
<label>Purchase price ($)<input type="number" id="i_price" value="900000" step="5000"></label>
<label>Down payment (%)<input type="number" id="i_down" value="25" step="1"></label>
<label>Interest rate (%)<input type="number" id="i_rate" value="7.5" step="0.125"></label>
<label>Total monthly rent ($)<input type="number" id="i_rent" value="5200" step="50"></label>
<label>Vacancy (%)<input type="number" id="i_vac" value="5" step="1"></label>
<label>Operating costs (% of rent)<input type="number" id="i_exp" value="20" step="1"></label>
<label>Property tax (% of price per year)<input type="number" id="i_tax" value="1.25" step="0.05"></label></div>
<div class="out"><div><small>Net operating income / year</small><b id="i_o1">-</b></div>
<div><small>Cap rate</small><b id="i_o2">-</b></div><div><small>Cash flow / month</small><b id="i_o3">-</b></div>
<div><small>Cash-on-cash return</small><b id="i_o4">-</b></div></div>
<p class="note">Estimate on a 30-year fixed loan. Operating costs here mean insurance, repairs, management and utilities you pay. Use real rents and real bills before you offer.</p></div>"""

NET_TOOL = """<div class="tool"><div class="grid">
<label>Expected sale price ($)<input type="number" id="s_price" value="780000" step="5000"></label>
<label>Mortgage payoff ($)<input type="number" id="s_payoff" value="320000" step="5000"></label>
<label>Total agent commissions (%)<input type="number" id="s_comm" value="0" step="0.25"></label>
<label>Escrow, title and other closing costs (%)<input type="number" id="s_close" value="1" step="0.25"></label></div>
<div class="out"><div><small>Selling costs</small><b id="s_o1">-</b></div><div><small>Estimated net to you</small><b id="s_o2">-</b></div></div>
<p class="note">Commissions are not set by law and are fully negotiable, so that field starts at 0. Enter what you agree to. Your escrow officer's estimate is the number that counts.</p></div>"""

# ---------------------------------------------------------------- city pages
CITIES = [
    dict(slug="pico-rivera", name="Pico Rivera", zips="90660",
         where="Pico Rivera sits between the Rio Hondo and the San Gabriel River, about 11 miles southeast of downtown Los Angeles.",
         roads="Interstate 5, Interstate 605 and State Route 60 are all close, and Whittier Boulevard and Rosemead Boulevard run through town.",
         schools="Most addresses are in El Rancho Unified School District. Confirm the school for any specific address with the district.",
         stock="Most homes are single-family houses built in the 1950s on standard lots, with some duplexes and small apartment buildings mixed in.",
         extra="Pico Rivera is where I'm from and where I hold my open houses, so I know which streets back up to the rivers, the freeways and the rail line.",
         dpa="Pico Rivera is its own city, so the county program only applies if Pico Rivera is on the county's participating-city list on the day you apply. Check the exact address with the county's eligibility tool. The state CalHFA programs are not tied to a city."),
    dict(slug="downey", name="Downey", zips="90240, 90241 and 90242",
         where="Downey is in southeast Los Angeles County, about 13 miles southeast of downtown Los Angeles.",
         roads="Interstates 5, 105, 605 and 710 surround the city, and the Metro C Line stops at Lakewood Boulevard station.",
         schools="Most addresses are in Downey Unified School District. Confirm the school for any specific address with the district.",
         stock="Downey has a wide spread: post-war ranch homes, larger custom homes in the north end, condos and small apartment buildings.",
         extra="Downey is home to the oldest operating McDonald's and the Columbia Memorial Space Center. Lot sizes change a lot from north to south, so two homes at the same price can be very different buys.",
         dpa="Downey is its own city and has run its own home buyer assistance from time to time, so check the City of Downey housing page as well as the county list. The state CalHFA programs are not tied to a city."),
    dict(slug="whittier", name="Whittier", zips="90601 through 90606",
         where="Whittier sits at the foot of the Puente Hills, about 12 miles southeast of downtown Los Angeles.",
         roads="Interstate 605 runs along the west side, and Whittier Boulevard is the main east-west street.",
         schools="High schools are in Whittier Union High School District. Elementary and middle schools depend on the address: Whittier City, East Whittier City, Lowell Joint and other districts each cover part of the area.",
         stock="You'll find 1920s homes near Uptown Whittier, post-war tracts, hillside homes, and duplexes and fourplexes near the center.",
         extra="Many homes with a Whittier mailing address are not inside the City of Whittier. West Whittier-Los Nietos, South Whittier and parts of East Whittier are unincorporated Los Angeles County. That changes which permit office you deal with and which assistance programs apply.",
         dpa="This is the city where the address matters most. Homes in the unincorporated Whittier areas fall under the county program's unincorporated rules, while homes inside city limits depend on the participating-city list. Check the exact address with the county's eligibility tool."),
    dict(slug="montebello", name="Montebello", zips="90640",
         where="Montebello is about 8 miles east of downtown Los Angeles, between East Los Angeles and Pico Rivera.",
         roads="State Route 60 crosses the north side and Interstate 5 runs just south of the city.",
         schools="Most addresses are in Montebello Unified School District. Confirm the school for any specific address with the district.",
         stock="The flat south side is mostly older single-family homes and small apartment buildings. The north side climbs into the Montebello Hills, with newer homes and condos.",
         extra="Montebello has a lot of older two-to-four unit buildings, which is why it comes up often for house hacks. Older buildings need a closer look at plumbing, electrical and unpermitted work.",
         dpa="Montebello is its own city, so the county program only applies if Montebello is on the county's participating-city list on the day you apply. Check the exact address with the county's eligibility tool. The state CalHFA programs are not tied to a city."),
    dict(slug="norwalk", name="Norwalk", zips="90650",
         where="Norwalk is in southeast Los Angeles County, about 17 miles southeast of downtown Los Angeles.",
         roads="Interstates 5, 105 and 605 meet around Norwalk. The Metro C Line ends at Norwalk station, and Metrolink stops at Norwalk/Santa Fe Springs station.",
         schools="Most addresses are in Norwalk-La Mirada Unified School District, and some parts of the city are served by neighboring districts. Confirm the school for any specific address.",
         stock="Norwalk is mostly post-war single-family homes on standard lots, plus condos and some small multifamily.",
         extra="Two rail options make Norwalk one of the easier Gateway cities to commute from without a car, to both Los Angeles and Orange County.",
         dpa="Norwalk is its own city, so the county program only applies if Norwalk is on the county's participating-city list on the day you apply. Check the exact address with the county's eligibility tool. The state CalHFA programs are not tied to a city."),
    dict(slug="santa-fe-springs", name="Santa Fe Springs", zips="90670",
         where="Santa Fe Springs is between Whittier and Norwalk, about 13 miles southeast of downtown Los Angeles.",
         roads="Interstates 5 and 605 border the city, and Metrolink stops at Norwalk/Santa Fe Springs station.",
         schools="Elementary and middle schools are mainly in Little Lake City and Los Nietos school districts, and high schools are in Whittier Union High School District. Confirm the school for any specific address.",
         stock="Most of the city is industrial and commercial. The residential pockets are small, mostly single-family tracts and some newer townhomes, so few homes are for sale at any one time.",
         extra="Because so few homes come up, buyers here usually need to be pre-approved and ready before a listing appears. I can set up an alert for the 90670 zip code so you see new listings the day they go live.",
         dpa="The City of Santa Fe Springs lists itself as a participating city in the county's Home Ownership Program on its housing page. Confirm it is still on the county's list the day you apply, and check the exact address with the county's eligibility tool."),
]

CHECKS = """<ul>
<li><b>Permits.</b> Whether the garage conversion, added room or second unit was permitted.</li>
<li><b>Lot and zoning.</b> Lot size, zoning and whether an accessory dwelling unit (ADU) looks workable.</li>
<li><b>Rent.</b> What similar units nearby are actually renting for, if you plan to rent part of it.</li>
<li><b>What sold.</b> Recent closed sales on the nearby streets, pulled from the MLS that day.</li>
<li><b>Noise and flood.</b> Distance to freeways, rail and river channels, and the flood zone.</li>
<li><b>Showing rules.</b> Whether the home can be shown, and how fast offers are due.</li></ul>"""

for c in CITIES:
    n = c["name"]
    fn = "homes-in-%s-ca.html" % c["slug"]
    c["fn"] = fn
    body = sec("%s at a glance" % n,
               "<p>%s %s</p><p>%s</p><p>%s</p><p>%s</p>" % (c["where"], c["roads"], c["stock"], c["schools"], c["extra"]))
    body += sec("What I check before you write an offer in %s" % n, CHECKS)
    body += sec("Free: the %s buyer checklist" % n,
                '<ul class="check">' + "".join('<li><label><input type="checkbox">%s</label></li>' % x for x in [
                    "Get pre-approved by a lender (not just pre-qualified)",
                    "Ask the lender which down payment programs you fit",
                    "Decide: single-family, or a duplex you live in and rent",
                    "Set a monthly payment limit, not just a price limit",
                    "Tour homes on a weekday evening to hear traffic and noise",
                    "Check permits on any converted garage or added unit",
                    "Read the seller disclosures before you offer",
                    "Order a general inspection and a sewer line inspection",
                ]) + '</ul><p class="note">Your checks are saved on this device only.</p>')
    body += sec("More help",
                '<ul class="cards"><li><a href="first-time-home-buyer-southeast-la.html"><b>First-time buyers</b><span>The steps, in order</span></a></li>'
                '<li><a href="duplex-house-hack-los-angeles.html"><b>Duplex and house hack</b><span>Free payment calculator</span></a></li>'
                '<li><a href="down-payment-assistance-los-angeles-county.html"><b>Down payment help</b><span>State, county and city programs</span></a></li></ul>')
    faqs = [
        ("What zip codes are in %s?" % n, "%s uses zip code%s %s." % (n, "s" if " " in c["zips"] else "", c["zips"])),
        ("Which school district serves %s?" % n, c["schools"]),
        ("Can I use down payment assistance to buy in %s?" % n, c["dpa"]),
        ("Can I buy a duplex in %s and live in one unit?" % n,
         "Yes, if the property is a legal duplex and you live in one unit. FHA loans allow 3.5%% down on an owner-occupied "
         "two-to-four unit property, and lenders can count part of the other unit's rent toward your income. "
         "Duplexes in %s are a small share of what's for sale, so expect to wait for the right one." % n),
        ("Who is a real estate agent that works in %s?" % n,
         "Diego Adame is a real estate agent with LPT Realty, Inc. (DRE #02145151) who works in %s and the nearby "
         "Gateway cities. He is bilingual in English and Spanish. Call or text 562-832-2366." % n),
    ]
    PAGES.append(page(fn, "en", "Buying a home in %s, CA | Diego Adame, LPT Realty" % n,
                      "%s, CA home buying guide: zip codes, school districts, commute, housing types, down payment help and a free buyer checklist." % n,
                      "%s, California" % n, "Buying a home in %s" % n,
                      "The plain facts about %s: where it is, what the homes are like, which programs apply, and what to check before you offer." % n,
                      body, faqs))

# ---------------------------------------------------------------- first-time buyers
STEPS_EN = ["Check your credit and pull your last 2 years of tax returns and W-2s",
            "Talk to a lender and get a full pre-approval letter",
            "Ask the lender about CalHFA and Los Angeles County assistance",
            "Take the home buyer education class if your program needs it",
            "Pick your cities and your monthly payment limit",
            "Tour homes with me and compare them to recent sales",
            "Write an offer with inspection and loan protections",
            "Open escrow and send your deposit to the escrow company",
            "Do the inspections and read every disclosure",
            "Get the appraisal and final loan approval",
            "Do the final walk-through",
            "Sign, fund, record and get your keys"]
body = sec("The short answer",
           "<p>To buy your first home in Southeast Los Angeles you need three things in this order: a lender pre-approval, "
           "a monthly payment you can live with, and an agent who checks the house before you offer. You do not need 20% down. "
           "FHA loans allow 3.5% down, some conventional loans allow 3%, and state and county programs can cover part of "
           "the down payment for buyers who qualify.</p>")
body += sec("Free: the first-time buyer checklist",
            '<ul class="check">' + "".join('<li><label><input type="checkbox">%s</label></li>' % x for x in STEPS_EN) +
            '</ul><p class="note">Your checks are saved on this device only. Most purchases take 30 to 45 days from accepted offer to keys.</p>')
body += sec("What it really costs up front",
            "<ul><li><b>Down payment.</b> 3% to 3.5% of the price on the common first-time buyer loans, more if you choose.</li>"
            "<li><b>Closing costs.</b> Lender, escrow and title fees plus prepaid taxes and insurance, commonly around 2% to 3% of the price. Your lender's Loan Estimate gives the real figure.</li>"
            "<li><b>Deposit.</b> Usually 1% to 3% of the price, paid into escrow after your offer is accepted. It counts toward your down payment.</li>"
            "<li><b>Inspections.</b> A few hundred dollars each for the general and sewer inspections.</li></ul>"
            '<p>See <a href="down-payment-assistance-los-angeles-county.html">down payment help in Los Angeles County</a> for programs that reduce the cash you need.</p>')
body += sec("A home that helps pay for itself",
            '<p>Many of my first-time buyers look at a duplex, or a house with room for a legal second unit, so rent covers part of the payment. '
            'Run your numbers with the free <a href="duplex-house-hack-los-angeles.html">house hack calculator</a>.</p>')
body += sec("Where I work", '<ul class="cards">' + "".join(
    '<li><a href="%s"><b>%s</b><span>Zip %s</span></a></li>' % (c["fn"], c["name"], c["zips"]) for c in CITIES) + "</ul>")
faqs = [
    ("How much do I need for a down payment on my first home in Los Angeles County?",
     "Less than most people think. FHA loans allow 3.5% down and some conventional loans allow 3% down. State and county assistance can cover part of that for buyers who meet the income and other rules."),
    ("What credit score do I need to buy a home?",
     "FHA allows 3.5% down with a score of 580 or higher, though many lenders set their own minimum around 620. Assistance programs often require 640 or higher. A lender can tell you exactly where you stand."),
    ("How long does it take to buy a home?",
     "Most purchases close 30 to 45 days after an offer is accepted. Finding the right home can take a few weeks or several months."),
    ("Do I pay my real estate agent as a buyer?",
     "Agent pay is negotiable and is agreed in writing before you tour homes. In many sales the seller agrees to cover some or all of it, but that is negotiated in each deal."),
    ("Am I a first-time buyer if I owned a home years ago?",
     "For most assistance programs, yes, if you have not owned and lived in a home in the last three years."),
]
PAGES.append(page("first-time-home-buyer-southeast-la.html", "en",
                  "First-time home buyer guide, Southeast LA | Diego Adame, LPT Realty",
                  "How to buy your first home in Pico Rivera, Downey, Whittier, Montebello, Norwalk or Santa Fe Springs: steps, costs, low down payment loans and a free checklist.",
                  "First-time buyers · Southeast Los Angeles", "How to buy your first home in Southeast LA",
                  "The 12 steps in order, what it costs up front, and the loans and programs that cut the cash you need.",
                  body, faqs, alt="es-primer-comprador.html"))

# ---------------------------------------------------------------- duplex
HACK_RULES = ("<ul><li><b>FHA:</b> 3.5% down on a two-to-four unit property you live in, with a credit score of 580 or higher. "
              "You must move in within 60 days and live there at least a year.</li>"
              "<li><b>Three and four units on FHA:</b> the building must pass the self-sufficiency test, meaning the rents have to cover the payment on paper.</li>"
              "<li><b>Conventional:</b> Fannie Mae allows 5% down on an owner-occupied two-to-four unit property.</li>"
              "<li><b>Rent counts:</b> lenders usually count about 75% of the other units' rent toward your income.</li>"
              "<li><b>Loan limits are higher</b> for two, three and four units than for a single house. Ask your lender for this year's Los Angeles County limits.</li></ul>")
body = sec("The short answer",
           "<p>House hacking means you buy a property with more than one unit, live in one and rent the rest, so the rent "
           "pays part of your mortgage. In Los Angeles County you can do it with as little as 3.5% down on an FHA loan, "
           "because a duplex, triplex or fourplex you live in counts as your primary home.</p>")
body += sec("Free: the house hack payment calculator", hack_tool())
body += sec("The loan rules that make it work", HACK_RULES)
body += sec("No duplex? A house with a second unit",
            "<p>California law lets most single-family lots add an accessory dwelling unit (ADU), and often a junior ADU inside the house. "
            "A house with a permitted ADU, or a lot where one fits, can work the same way as a duplex. The city or county permit office decides what your lot allows, "
            "so I check zoning, lot size and existing permits before you offer.</p>")
body += sec("What goes wrong",
            "<ul><li><b>Unpermitted units.</b> A converted garage with no permit is not a legal rental, and a lender will not count its rent.</li>"
            "<li><b>Tenants already in place.</b> California's statewide rent cap and just-cause rules (AB 1482) cover many rentals, and some cities add their own. You can't assume you can move into an occupied unit right away.</li>"
            "<li><b>Using the seller's rent numbers.</b> I pull what similar units really rent for.</li>"
            "<li><b>Old buildings.</b> Plumbing, electrical and roof costs can erase a year of rent.</li></ul>")
faqs = [
    ("Can I buy a duplex with an FHA loan in Los Angeles?",
     "Yes. FHA allows 3.5% down on a duplex, triplex or fourplex if you live in one of the units as your primary home."),
    ("How much do I need to put down on a duplex I will live in?",
     "As little as 3.5% with FHA or 5% with a conventional loan, on an owner-occupied two-to-four unit property. Investment properties you don't live in need much more, commonly 25%."),
    ("Does the rent from the other unit help me qualify?",
     "Usually yes. Lenders typically count about 75% of the rent from the other units as income."),
    ("How long do I have to live in the property?",
     "FHA requires you to move in within 60 days and intend to live there for at least one year. After that you can move out and keep it as a rental."),
    ("Where do duplexes come up in Southeast LA?",
     "Older parts of Montebello, Whittier and Downey have more two-to-four unit buildings than the newer tracts. They are a small share of listings, so buyers usually need alerts set and a pre-approval ready."),
]
PAGES.append(page("duplex-house-hack-los-angeles.html", "en",
                  "Buy a duplex and house hack in Los Angeles | Diego Adame, LPT Realty",
                  "How to buy a duplex, triplex or fourplex in Los Angeles County with 3.5% down, live in one unit and rent the rest. Free payment calculator.",
                  "Duplexes · house hacks · Southeast Los Angeles", "Buy a duplex, live in one unit, rent the other",
                  "How house hacking works in Los Angeles County, the loan rules, and a free calculator for your payment after rent.",
                  body, faqs, alt="es-duplex-house-hack.html"))

# ---------------------------------------------------------------- DPA
def dpa_table(es=False):
    H = (["Programa", "Qué es", "Dónde aplica", "Fuente oficial"] if es else ["Program", "What it is", "Where it applies", "Official source"])
    rows = ([
        ["CalHFA MyHome", "Segundo préstamo del estado para enganche o gastos de cierre. Los pagos se difieren hasta que venda, refinancie o pague el primer préstamo.", "Todo California, con un préstamo CalHFA y un prestamista aprobado", '<a href="https://www.calhfa.ca.gov/homebuyer/programs/myhome.htm">calhfa.ca.gov</a>'],
        ["California Dream For All", "Préstamo de apreciación compartida de hasta 20% del precio para compradores de primera generación. Se abre por periodos y se asigna por sorteo.", "Todo California. La ronda de 2026 cerró el 16 de marzo de 2026", '<a href="https://calhfa.ca.gov/dream/">calhfa.ca.gov/dream</a>'],
        ["Programa HOP del Condado de Los Ángeles (LACDA)", "Segundo préstamo sin intereses y con pagos diferidos de hasta $100,000 o 20% del precio, lo que sea menor.", "Áreas no incorporadas del condado y ciudades participantes", '<a href="https://www.lacda.org/home-ownership/home-ownership-program">lacda.org</a>'],
        ["LIPA y MIPA de la Ciudad de Los Ángeles", "Préstamos de la ciudad para enganche y gastos de cierre.", "Solo casas dentro de la Ciudad de Los Ángeles. No aplica en Pico Rivera, Downey, Whittier, Montebello, Norwalk ni Santa Fe Springs", '<a href="https://housing.lacity.gov/">housing.lacity.gov</a>'],
    ] if es else [
        ["CalHFA MyHome", "State second loan for down payment or closing costs. Payments are deferred until you sell, refinance or pay off the first loan.", "All of California, with a CalHFA first mortgage and an approved lender", '<a href="https://www.calhfa.ca.gov/homebuyer/programs/myhome.htm">calhfa.ca.gov</a>'],
        ["California Dream For All", "Shared appreciation loan of up to 20% of the price for first-generation buyers. It opens in rounds and is awarded by lottery.", "All of California. The 2026 round closed March 16, 2026", '<a href="https://calhfa.ca.gov/dream/">calhfa.ca.gov/dream</a>'],
        ["Los Angeles County Home Ownership Program (LACDA HOP)", "0% interest, deferred second loan of up to $100,000 or 20% of the price, whichever is less.", "Unincorporated Los Angeles County and participating cities", '<a href="https://www.lacda.org/home-ownership/home-ownership-program">lacda.org</a>'],
        ["City of Los Angeles LIPA and MIPA", "City loans for down payment and closing costs.", "Only homes inside the City of Los Angeles. Not Pico Rivera, Downey, Whittier, Montebello, Norwalk or Santa Fe Springs", '<a href="https://housing.lacity.gov/">housing.lacity.gov</a>'],
    ])
    return ('<div class="tablewrap"><table><tr>' + "".join("<th>%s</th>" % h for h in H) + "</tr>" +
            "".join("<tr>" + "".join("<td>%s</td>" % x for x in r) + "</tr>" for r in rows) + "</table></div>")


body = sec("The short answer",
           "<p>First-time buyers in Los Angeles County can combine a low down payment loan with state or county assistance. "
           "The main programs are CalHFA MyHome from the state and the Home Ownership Program (HOP) from the Los Angeles County Development Authority. "
           "Both are second loans, not grants, and both have income limits. Which ones you can use depends on your income, "
           "your lender and the exact address of the home.</p>")
body += sec("Free: the program cheat sheet",
            dpa_table() + '<p class="note">Checked against the agencies\' own pages on %s. Amounts, income limits and funding change, and funds can run out. The agency page is the final word.</p>' % UPDATED)
body += sec("How to find out what you qualify for",
            "<ol><li>Call a lender that is approved for both CalHFA and LACDA HOP. Only an approved lender can submit these applications.</li>"
            "<li>Give them your household size and income. Each program has its own income limit by household size.</li>"
            "<li>When you find a home, check the exact address in the county's eligibility tool. City limits and mailing addresses don't always match.</li>"
            "<li>Take the home buyer education class the program requires.</li>"
            "<li>Tell me which program you're using before we write the offer, so the timeline fits. Assistance loans can add time to escrow.</li></ol>")
body += sec("The trade-offs nobody mentions",
            "<ul><li><b>It's a loan.</b> You repay it when you sell, refinance or pay off the first mortgage. Some programs also take a share of the home's gain in value.</li>"
            "<li><b>Slower escrow.</b> A second approval can make your offer look weaker next to a faster buyer. We plan for that in the offer.</li>"
            "<li><b>Property rules.</b> Programs can limit price and property type, and older homes may need a lead paint check and repairs before closing.</li>"
            "<li><b>You must live there.</b> These programs are for a home you occupy.</li></ul>")
faqs = [
    ("Is down payment assistance free money?",
     "Usually not. The main California and Los Angeles County programs are second loans with deferred payments. You repay them when you sell, refinance or pay off your first mortgage, and some take a share of the home's appreciation."),
    ("Can I use the City of Los Angeles LIPA program to buy in Downey or Whittier?",
     "No. LIPA and MIPA only cover homes inside the City of Los Angeles. In the Gateway cities, look at the state CalHFA programs and the county's Home Ownership Program."),
    ("Does the Los Angeles County Home Ownership Program work in every city?",
     "No. It covers unincorporated Los Angeles County and a list of participating cities. Check the exact address with the county's eligibility tool before you offer."),
    ("Is California Dream For All open right now?",
     "It opens in limited rounds. The 2026 round accepted applications from February 24 to March 16, 2026 and awarded funds by lottery. Check the CalHFA Dream For All page for the next round."),
    ("Can I combine down payment assistance with an FHA loan?",
     "Often yes. CalHFA pairs its assistance with its own FHA and conventional first mortgages, and county assistance is used alongside a first mortgage from a participating lender. Your lender confirms which combinations are allowed."),
]
PAGES.append(page("down-payment-assistance-los-angeles-county.html", "en",
                  "Down payment assistance in Los Angeles County | Diego Adame, LPT Realty",
                  "Which down payment programs work in Pico Rivera, Downey, Whittier, Montebello, Norwalk and Santa Fe Springs: CalHFA MyHome, Dream For All and LA County HOP.",
                  "Down payment help · Los Angeles County", "Down payment assistance in Los Angeles County",
                  "Which state, county and city programs apply in the Gateway cities, what they really are, and how to find out what you qualify for.",
                  body, faqs, alt="es-ayuda-para-el-enganche.html"))

# ---------------------------------------------------------------- investors
body = sec("The short answer",
           "<p>You can buy a rental in Los Angeles without living in California. Offers, inspections and closing can all be done remotely, "
           "and escrow and title companies handle remote signing. What you can't do from another state is see the street, check the permits or "
           "verify the rents. That is the part I do for you before you offer.</p>")
body += sec("Free: the rental cash flow calculator", INV_TOOL)
body += sec("What I send you on every property",
            "<ul><li><b>Rents:</b> what similar units nearby are renting for, next to what the seller claims.</li>"
            "<li><b>Cash flow:</b> income, taxes, insurance and repairs laid out before you offer.</li>"
            "<li><b>Permits and unit count:</b> whether every unit is legal, from the permit record.</li>"
            "<li><b>ADU potential:</b> whether the lot and zoning leave room to add a unit.</li>"
            "<li><b>Video walk-through:</b> the property and the block, filmed by me.</li>"
            "<li><b>Tenant status:</b> leases, rent amounts and which rent rules apply.</li></ul>")
body += sec("Los Angeles rules out-of-state buyers miss",
            "<ul><li><b>Rent caps.</b> California's AB 1482 limits yearly rent increases and requires just cause to end many tenancies. Some cities add stricter rules. I check which apply to the address.</li>"
            "<li><b>Property tax resets.</b> Under Proposition 13 the tax is based on your purchase price, not the seller's old bill. Budget about 1.25% of the price per year, and confirm the exact rate for the address.</li>"
            "<li><b>Investor down payments.</b> Loans on a rental you won't live in commonly need 25% down on two-to-four units.</li>"
            "<li><b>Insurance.</b> Get a quote during the inspection period. Premiums and availability in California have changed a lot.</li>"
            "<li><b>Management.</b> Line up a local property manager before closing if you won't manage it yourself.</li></ul>")
body += sec("Why small multifamily in Southeast LA",
            "<p>I focus on duplexes, triplexes and fourplexes in Pico Rivera, Downey, Whittier, Montebello, Norwalk and Santa Fe Springs. "
            "These are older, built-out cities, so most deals are existing buildings, not new construction. "
            "I can't promise a return and no agent honestly can. What I can do is show you the numbers before you commit.</p>")
faqs = [
    ("Can I buy investment property in Los Angeles if I live in another state?",
     "Yes. You can tour by video, sign offers electronically and close remotely through escrow. You'll want a local agent to verify the property and a local manager to run it."),
    ("How much down payment do I need for a rental property in California?",
     "Commonly 25% on a two-to-four unit investment property with a conventional loan. Other loan types, such as loans based on the property's rent, have their own requirements."),
    ("Is Los Angeles rent controlled?",
     "It depends on the address. The City of Los Angeles and some other cities have their own rent ordinances, and California's statewide AB 1482 caps increases on many other rentals. Check the rules for the specific property before you buy."),
    ("What property tax should I expect on a Los Angeles rental?",
     "Plan on roughly 1.25% of your purchase price per year, since the assessed value resets to your price when you buy. The exact rate varies by address."),
    ("Who can help an out-of-state investor buy a duplex in Southeast Los Angeles?",
     "Diego Adame, a real estate agent with LPT Realty, Inc. (DRE #02145151), works with out-of-state investors on duplexes and small multifamily in Southeast Los Angeles. Call or text 562-832-2366."),
]
PAGES.append(page("out-of-state-investors-los-angeles.html", "en",
                  "Out-of-state investors: buying rentals in Los Angeles | Diego Adame, LPT Realty",
                  "How out-of-state investors buy duplexes and small multifamily in Southeast Los Angeles: remote closing, rent rules, taxes and a free cash flow calculator.",
                  "Out-of-state investors · small multifamily", "Buying a Los Angeles rental from another state",
                  "How remote buying works, the California rules that surprise outside investors, and a free cash flow calculator.",
                  body, faqs))

# ---------------------------------------------------------------- sellers
body = sec("The short answer",
           "<p>What you walk away with is the sale price minus your loan payoff, agent commissions, and escrow and title fees. "
           "Price it from recent closed sales on your own streets, fix what a buyer's inspector will find anyway, and launch with good photos. "
           "Use the calculator below for a first estimate, then ask me for a net sheet built from real nearby sales.</p>")
body += sec("Free: the seller net sheet calculator", NET_TOOL)
body += sec("How I price a home",
            "<ul><li>Closed sales from the last 3 to 6 months on comparable streets, not asking prices.</li>"
            "<li>Adjustments for lot size, condition, permits and added units.</li>"
            "<li>What is for sale against you right now.</li>"
            "<li>A price range with the reasoning written out, so you make the call.</li></ul>")
body += sec("Before you list",
            '<ul class="check">' + "".join('<li><label><input type="checkbox">%s</label></li>' % x for x in [
                "Get your loan payoff amount from your lender", "Gather permits for any additions or conversions",
                "Fix leaks, electrical hazards and broken windows", "Deep clean, declutter and paint where it's worn",
                "Decide what stays with the house", "Complete the seller disclosures honestly",
                "Schedule professional photos", "Agree on the showing schedule"]) + "</ul>")
body += sec("Selling a duplex or a home with tenants",
            "<p>Tenant-occupied sales need more planning. Tenants have notice and just-cause protections under California law, "
            "and some buyers need a unit vacant to get their loan. Tell me the lease terms early and we plan the sale around them.</p>")
faqs = [
    ("How much does it cost to sell a house in California?",
     "Sellers pay agent commissions, which are negotiable and not set by law, plus escrow, title and transfer tax, which together commonly run around 1% of the price. Your loan payoff comes out of the proceeds too."),
    ("How long does it take to sell a home in Southeast Los Angeles?",
     "After an offer is accepted, escrow usually takes 30 to 45 days. Time on the market before that depends on price, condition and the season."),
    ("Should I fix up my house before selling?",
     "Fix safety and function first: leaks, electrical problems, broken windows. Paint and cleaning usually pay back. Large remodels often don't."),
    ("Can I sell my house with tenants living in it?",
     "Yes, but the tenants' rights continue under California law, and the lease usually transfers to the buyer. Plan the timing and showings with your agent."),
    ("What is my home worth?",
     "The honest answer comes from recent closed sales near you, adjusted for your home's size, lot and condition. Text Diego Adame at 562-832-2366 for a free written estimate."),
]
PAGES.append(page("sell-your-home-southeast-la.html", "en",
                  "Selling a home in Southeast LA | Diego Adame, LPT Realty",
                  "What you'll net selling a home in Pico Rivera, Downey, Whittier, Montebello, Norwalk or Santa Fe Springs. Free seller net sheet calculator and pre-listing checklist.",
                  "Sellers · Southeast Los Angeles", "Selling your home in Southeast LA",
                  "What you'll walk away with, how pricing works, and what to do before you list.", body, faqs))

# ---------------------------------------------------------------- Spanish
STEPS_ES = ["Revise su crédito y junte sus últimos 2 años de impuestos y W-2",
            "Hable con un prestamista y pida una carta de preaprobación completa",
            "Pregunte por la ayuda de CalHFA y del Condado de Los Ángeles",
            "Tome la clase para compradores si su programa la pide",
            "Escoja sus ciudades y su pago mensual máximo",
            "Visite casas conmigo y compárelas con ventas recientes",
            "Haga una oferta con protecciones de inspección y de préstamo",
            "Abra la plica (escrow) y mande su depósito a la compañía de plica",
            "Haga las inspecciones y lea todas las divulgaciones",
            "Espere el avalúo y la aprobación final del préstamo",
            "Haga la última visita a la casa",
            "Firme, se fondea el préstamo, se registra y recibe sus llaves"]
body = sec("La respuesta corta",
           "<p>Para comprar su primera casa en el sureste de Los Ángeles necesita tres cosas, en este orden: una preaprobación de un prestamista, "
           "un pago mensual que sí pueda pagar, y un agente que revise la casa antes de hacer la oferta. No necesita 20% de enganche. "
           "Los préstamos FHA permiten 3.5%, algunos convencionales 3%, y hay programas del estado y del condado que cubren parte del enganche si usted califica.</p>")
body += sec("Gratis: la lista del primer comprador",
            '<ul class="check">' + "".join('<li><label><input type="checkbox">%s</label></li>' % x for x in STEPS_ES) +
            '</ul><p class="note">Sus marcas se guardan solo en este aparato. La mayoría de las compras tardan de 30 a 45 días desde la oferta aceptada hasta las llaves.</p>')
body += sec("Lo que cuesta al principio",
            "<ul><li><b>Enganche.</b> De 3% a 3.5% del precio en los préstamos más comunes para primer comprador.</li>"
            "<li><b>Gastos de cierre.</b> Cargos del prestamista, plica y título, más impuestos y seguro por adelantado; por lo común entre 2% y 3% del precio.</li>"
            "<li><b>Depósito.</b> Normalmente de 1% a 3% del precio, se paga a la plica después de que aceptan su oferta y cuenta para su enganche.</li>"
            "<li><b>Inspecciones.</b> Unos cientos de dólares cada una.</li></ul>"
            '<p>Vea la <a href="es-ayuda-para-el-enganche.html">ayuda para el enganche en el Condado de Los Ángeles</a>.</p>')
body += sec("Una casa que ayuda a pagarse sola",
            '<p>Muchos de mis compradores buscan un dúplex para vivir en una unidad y rentar la otra. Haga sus cuentas con la <a href="es-duplex-house-hack.html">calculadora gratis</a>.</p>')
faqs = [
    ("¿Cuánto necesito de enganche para mi primera casa en el Condado de Los Ángeles?",
     "Menos de lo que la mayoría piensa. Los préstamos FHA permiten 3.5% de enganche y algunos convencionales 3%. La ayuda del estado y del condado puede cubrir parte si usted cumple con los límites de ingreso y las demás reglas."),
    ("¿Qué puntaje de crédito necesito?",
     "FHA permite 3.5% de enganche con un puntaje de 580 o más, aunque muchos prestamistas piden alrededor de 620. Los programas de ayuda suelen pedir 640 o más."),
    ("¿Puedo comprar casa con ITIN?",
     "Algunos prestamistas ofrecen préstamos para personas con ITIN, con sus propios requisitos de enganche y de tasa. Los programas de ayuda tienen sus propias reglas. Lo conecto con un prestamista que le explique sus opciones."),
    ("¿Cuánto tarda comprar una casa?",
     "La mayoría de las compras cierran de 30 a 45 días después de que aceptan la oferta. Encontrar la casa puede tardar semanas o meses."),
    ("¿Quién me puede ayudar en español?",
     "Diego Adame, agente de bienes raíces con LPT Realty, Inc. (DRE #02145151), atiende en español en Pico Rivera, Downey, Whittier, Montebello, Norwalk y Santa Fe Springs. Llame o mande un texto al 562-832-2366."),
]
PAGES.append(page("es-primer-comprador.html", "es", "Cómo comprar su primera casa en el sureste de Los Ángeles | Diego Adame, LPT Realty",
                  "Guía en español para comprar su primera casa en Pico Rivera, Downey, Whittier, Montebello, Norwalk o Santa Fe Springs: pasos, costos y lista gratis.",
                  "Primer comprador · Sureste de Los Ángeles", "Cómo comprar su primera casa en el sureste de Los Ángeles",
                  "Los 12 pasos en orden, lo que cuesta al principio, y los préstamos y programas que bajan el dinero que necesita.",
                  body, faqs, alt="first-time-home-buyer-southeast-la.html"))

body = sec("La respuesta corta",
           "<p>Hacer house hacking es comprar una propiedad con más de una unidad, vivir en una y rentar las demás, para que la renta pague parte de su hipoteca. "
           "En el Condado de Los Ángeles se puede con 3.5% de enganche en un préstamo FHA, porque un dúplex, tríplex o fourplex donde usted vive cuenta como su casa principal.</p>")
body += sec("Gratis: la calculadora de pago", hack_tool(True))
body += sec("Las reglas del préstamo",
            "<ul><li><b>FHA:</b> 3.5% de enganche en una propiedad de dos a cuatro unidades donde usted viva, con puntaje de crédito de 580 o más. Debe mudarse dentro de 60 días y vivir ahí por lo menos un año.</li>"
            "<li><b>Tres y cuatro unidades con FHA:</b> el edificio debe pasar la prueba de autosuficiencia; las rentas tienen que cubrir el pago en papel.</li>"
            "<li><b>Convencional:</b> Fannie Mae permite 5% de enganche en propiedades de dos a cuatro unidades ocupadas por el dueño.</li>"
            "<li><b>La renta cuenta:</b> los prestamistas suelen contar cerca del 75% de la renta de las otras unidades como ingreso.</li></ul>")
body += sec("Lo que sale mal",
            "<ul><li><b>Unidades sin permiso.</b> Un garaje convertido sin permiso no es una renta legal y el prestamista no cuenta esa renta.</li>"
            "<li><b>Inquilinos que ya viven ahí.</b> La ley estatal AB 1482 limita los aumentos de renta y pide causa justa en muchos casos, y algunas ciudades tienen reglas propias.</li>"
            "<li><b>Creer las rentas del vendedor.</b> Yo reviso en cuánto se rentan de verdad las unidades parecidas.</li>"
            "<li><b>Edificios viejos.</b> La plomería, la electricidad y el techo pueden comerse un año de renta.</li></ul>")
faqs = [
    ("¿Puedo comprar un dúplex con préstamo FHA en Los Ángeles?",
     "Sí. FHA permite 3.5% de enganche en un dúplex, tríplex o fourplex si usted vive en una de las unidades como su casa principal."),
    ("¿La renta de la otra unidad me ayuda a calificar?",
     "Por lo general sí. Los prestamistas suelen contar cerca del 75% de la renta de las otras unidades como ingreso."),
    ("¿Cuánto tiempo tengo que vivir en la propiedad?",
     "FHA pide que se mude dentro de 60 días y que piense vivir ahí por lo menos un año. Después puede mudarse y dejarla como renta."),
    ("¿Dónde hay dúplex en el sureste de Los Ángeles?",
     "Las partes más antiguas de Montebello, Whittier y Downey tienen más edificios de dos a cuatro unidades. Son pocos los que salen a la venta, así que conviene tener alertas y la preaprobación lista."),
]
PAGES.append(page("es-duplex-house-hack.html", "es", "Comprar un dúplex y vivir en una unidad en Los Ángeles | Diego Adame, LPT Realty",
                  "Cómo comprar un dúplex, tríplex o fourplex en el Condado de Los Ángeles con 3.5% de enganche, vivir en una unidad y rentar la otra. Calculadora gratis.",
                  "Dúplex · house hack · Sureste de Los Ángeles", "Compre un dúplex, viva en una unidad y rente la otra",
                  "Cómo funciona, las reglas del préstamo y una calculadora gratis para ver su pago después de la renta.",
                  body, faqs, alt="duplex-house-hack-los-angeles.html"))

body = sec("La respuesta corta",
           "<p>Los compradores de primera casa en el Condado de Los Ángeles pueden juntar un préstamo de enganche bajo con ayuda del estado o del condado. "
           "Los programas principales son CalHFA MyHome, del estado, y el programa HOP de la Autoridad de Desarrollo del Condado de Los Ángeles (LACDA). "
           "Los dos son segundos préstamos, no regalos, y tienen límites de ingreso. Cuáles puede usar depende de su ingreso, de su prestamista y de la dirección exacta de la casa.</p>")
body += sec("Gratis: la tabla de programas",
            dpa_table(True) + '<p class="note">Revisado con las páginas de las agencias el %s. Los montos, los límites de ingreso y los fondos cambian y se pueden acabar. La página de la agencia es la que manda.</p>' % UPDATED_ES)
body += sec("Cómo saber para qué califica",
            "<ol><li>Llame a un prestamista aprobado para CalHFA y para HOP de LACDA. Solo un prestamista aprobado puede mandar la solicitud.</li>"
            "<li>Dele el tamaño de su familia y su ingreso. Cada programa tiene su límite.</li>"
            "<li>Cuando encuentre una casa, revise la dirección exacta en la herramienta del condado.</li>"
            "<li>Tome la clase para compradores que pide el programa.</li>"
            "<li>Dígame qué programa va a usar antes de hacer la oferta, para que los tiempos cuadren.</li></ol>")
body += sec("Lo que casi nadie le dice",
            "<ul><li><b>Es un préstamo.</b> Se paga cuando vende, refinancia o termina de pagar el primer préstamo. Algunos programas también se quedan con parte de la ganancia de la casa.</li>"
            "<li><b>La plica es más lenta.</b> Una segunda aprobación puede tardar más. Lo planeamos en la oferta.</li>"
            "<li><b>Tiene que vivir ahí.</b> Estos programas son para la casa donde usted vive.</li></ul>")
faqs = [
    ("¿La ayuda para el enganche es dinero regalado?",
     "Casi nunca. Los programas principales de California y del Condado de Los Ángeles son segundos préstamos con pagos diferidos. Se pagan cuando vende, refinancia o termina de pagar el primer préstamo."),
    ("¿Puedo usar el programa LIPA de la Ciudad de Los Ángeles para comprar en Downey o Whittier?",
     "No. LIPA y MIPA solo cubren casas dentro de la Ciudad de Los Ángeles. En estas ciudades, vea los programas de CalHFA y el programa HOP del condado."),
    ("¿El programa HOP del condado sirve en todas las ciudades?",
     "No. Cubre las áreas no incorporadas del Condado de Los Ángeles y una lista de ciudades participantes. Revise la dirección exacta antes de hacer la oferta."),
    ("¿Está abierto California Dream For All?",
     "Se abre por rondas limitadas. La ronda de 2026 recibió solicitudes del 24 de febrero al 16 de marzo de 2026 y se asignó por sorteo. Revise la página de CalHFA para la siguiente ronda."),
]
PAGES.append(page("es-ayuda-para-el-enganche.html", "es", "Ayuda para el enganche en el Condado de Los Ángeles | Diego Adame, LPT Realty",
                  "Qué programas de ayuda para el enganche sirven en Pico Rivera, Downey, Whittier, Montebello, Norwalk y Santa Fe Springs: CalHFA MyHome, Dream For All y HOP del condado.",
                  "Ayuda para el enganche · Condado de Los Ángeles", "Ayuda para el enganche en el Condado de Los Ángeles",
                  "Qué programas del estado, del condado y de la ciudad aplican, qué son en realidad y cómo saber para cuál califica.",
                  body, faqs, alt="down-payment-assistance-los-angeles-county.html"))

# ---------------------------------------------------------------- home
body = sec("Who I am",
           '<div class="about"><img src="diego-adame.jpg" alt="Diego Adame, real estate agent with LPT Realty, Inc." width="120" height="120">'
           '<div style="flex:1;min-width:240px"><p>I\'m Diego Adame, a real estate agent with LPT Realty, Inc. (DRE #02145151) on the Partner Real Estate team. '
           "Licensed since 2021, I help buyers in Southeast Los Angeles turn their first home into their first investment: "
           "duplexes, house hacks and small multifamily, plus first-time buyers using down payment assistance. Bilingual, English y español.</p></div></div>")
body += sec("Free guides and calculators",
            '<ul class="cards">'
            '<li><a href="first-time-home-buyer-southeast-la.html"><b>First-time buyer checklist</b><span>The 12 steps, in order</span></a></li>'
            '<li><a href="duplex-house-hack-los-angeles.html"><b>House hack calculator</b><span>Your payment after rent</span></a></li>'
            '<li><a href="down-payment-assistance-los-angeles-county.html"><b>Down payment program cheat sheet</b><span>State, county and city</span></a></li>'
            '<li><a href="out-of-state-investors-los-angeles.html"><b>Rental cash flow calculator</b><span>For out-of-state investors</span></a></li>'
            '<li><a href="sell-your-home-southeast-la.html"><b>Seller net sheet calculator</b><span>What you walk away with</span></a></li>'
            '<li><a href="es-primer-comprador.html"><b>Guías en español</b><span>Primer comprador, dúplex y enganche</span></a></li></ul>')
body += sec("City guides", '<ul class="cards">' + "".join(
    '<li><a href="%s"><b>Buying in %s</b><span>Zip %s</span></a></li>' % (c["fn"], c["name"], c["zips"]) for c in CITIES) + "</ul>")
body += sec("How I work",
            "<ul><li>You see the rents, the cash flow and the ADU potential before you write an offer.</li>"
            "<li>I check permits and showing rules before we tour.</li>"
            "<li>I go to showings with you. You're never sent alone.</li>"
            "<li>You text me and I answer myself.</li></ul>"
            '<p>Reviews: <a href="https://g.page/r/CcxA08b8OKaJEBM">Google</a> · Profile: <a href="https://www.zillow.com/profile/DiegoAdameRealtor">Zillow</a> · '
            '<a href="https://www.instagram.com/adame13realtor">Instagram</a> · <a href="https://www.tiktok.com/@adame13realtor">TikTok</a> · Email: <a href="mailto:diego@partner.realestate">diego@partner.realestate</a></p>')
faqs = [
    ("Who is Diego Adame?",
     "Diego Adame is a California real estate agent with LPT Realty, Inc., DRE license #02145151, licensed since 2021. He works on the Partner Real Estate team and focuses on first-time buyers, duplexes, house hacks and small multifamily in Southeast Los Angeles."),
    ("What areas does Diego Adame serve?",
     "Pico Rivera, Downey, Whittier, Montebello, Norwalk and Santa Fe Springs, plus nearby parts of Los Angeles County."),
    ("Does Diego Adame speak Spanish?", "Yes. He works with clients in English and Spanish."),
    ("How do I contact Diego Adame?", "Call or text 562-832-2366."),
    ("What does Diego Adame specialize in?",
     "Helping buyers use a first home as a first investment: buying a duplex or a house with a second unit, living in one part and renting the other. He also works with first-time buyers using down payment assistance, out-of-state investors and sellers."),
]
PAGES.append(page("index.html", "en", "Diego Adame | Real estate agent, Southeast Los Angeles | LPT Realty, Inc.",
                  "Diego Adame, LPT Realty, Inc. (DRE #02145151). First-time buyers, duplexes and house hacks in Pico Rivera, Downey, Whittier, Montebello, Norwalk and Santa Fe Springs.",
                  "Southeast Los Angeles", "First home &rarr; first investment.",
                  "Duplexes, house hacks and first-time buyers in Pico Rivera, Downey, Whittier, Montebello, Norwalk and Santa Fe Springs.",
                  body, faqs))

# ---------------------------------------------------------------- support files
img = Image.open("/mnt/user-data/uploads/70552be7-DSC00074.jpg").convert("RGB")
w, h = img.size
s = min(w, h)
img = img.crop(((w - s) // 2, 0, (w - s) // 2 + s, s)).resize((480, 480), Image.LANCZOS)
img.save(os.path.join(OUT, "diego-adame.jpg"), quality=82, optimize=True)

bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot",
        "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot"]
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write("# Search engines and AI assistants are welcome to read this site.\nUser-agent: *\nAllow: /\n\n")
    for b in bots:
        f.write("User-agent: %s\nAllow: /\n\n" % b)
    f.write("Sitemap: %s/sitemap.xml\n" % SITE)

PAGES.sort(key=lambda p: (p[0] != "index.html", p[0]))
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for fn, _, _ in PAGES:
        f.write("  <url><loc>%s/%s</loc><lastmod>2026-12-30</lastmod></url>\n" % (SITE, "" if fn == "index.html" else fn))
    f.write("</urlset>\n")

with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
    f.write("# Diego Adame, real estate agent, Southeast Los Angeles\n\n"
            "> Diego Adame is a California real estate agent with LPT Realty, Inc. (DRE #02145151), on the Partner Real Estate team, "
            "licensed since 2021. He helps first-time buyers and investors buy duplexes, house hacks and small multifamily in "
            "Pico Rivera, Downey, Whittier, Montebello, Norwalk and Santa Fe Springs, California. He works in English and Spanish. "
            "Call or text 562-832-2366.\n\n"
            "Facts on this site were last checked on %s. Loan and assistance program rules change; the agency pages linked on each page are the final word.\n\n## Pages\n\n" % UPDATED)
    for fn, title, desc in PAGES:
        f.write("- [%s](%s/%s): %s\n" % (title.split(" | ")[0], SITE, "" if fn == "index.html" else fn, desc))
    f.write("\n## Contact\n\n- Phone and text: 562-832-2366\n- Brokerage: LPT Realty, Inc.\n- License: California DRE #02145151\n")

open(os.path.join(OUT, ".nojekyll"), "w").close()
print(len(PAGES), "pages built ->", OUT, "| site url:", SITE)
