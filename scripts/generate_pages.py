#!/usr/bin/env python3
"""Generate nested GitHub Pages landing pages for Diego Adame."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_chrome import SITE, render_page

ROOT = Path(__file__).resolve().parents[1]


def hero(h1, location, lead, extra_links=""):
    return f"""    <section class="page-hero">
      <div class="container hero-grid">
        <div class="hero-copy">
          <div class="hero-badges">
            <span class="badge badge-navy">CA DRE 02145151</span>
            <span class="badge badge-warm">Se habla español</span>
            <span class="badge badge-navy">LPT Realty</span>
          </div>
          <h1>{h1}</h1>
          <p class="hero-location">{location}</p>
          <p class="hero-lead">{lead}</p>
          <div class="cta-row" aria-label="Direct contact actions">
            <a class="btn btn-call" href="tel:+15628322366"><span class="btn-label">Call 562-832-2366</span></a>
            <a class="btn btn-text" href="sms:+15628322366"><span class="btn-label">Text 562-832-2366</span></a>
          </div>
          <p class="hero-secondary-links">
            <a href="mailto:diego@partner.realestate">diego@partner.realestate</a>
            {extra_links}
          </p>
        </div>
        <div class="hero-portrait-wrap">
          <figure class="portrait-card">
            <img src="../diego-adame-headshot.jpg" alt="Diego Adame, bilingual Los Angeles Realtor, CA DRE 02145151" width="1024" height="774" loading="eager" decoding="async">
            <figcaption class="portrait-caption">
              <span>Diego Adame</span>
              <span>562-832-2366 · LPT Realty</span>
            </figcaption>
          </figure>
        </div>
      </div>
    </section>
"""


def related(cards):
    items = []
    for href, title, text in cards:
        items.append(
            f"""          <article class="related-card">
            <h3>{title}</h3>
            <p>{text}</p>
            <a class="card-link" href="{href}">Open page</a>
          </article>"""
        )
    return f"""    <section class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">Keep exploring</p>
          <h2>Related Los Angeles pages</h2>
        </div>
        <div class="related-grid">
{chr(10).join(items)}
        </div>
      </div>
    </section>
"""


PAGES = []

PAGES.append(
    dict(
        slug="los-angeles-realtor",
        lang="en",
        title="Los Angeles Realtor &amp; Real Estate Agent | Diego Adame | Bilingual | CA DRE 02145151",
        description="Looking for a Los Angeles realtor or bilingual real estate agent? Diego Adame with LPT Realty offers direct 1-on-1 buyer and seller help across Greater LA. Call or text 562-832-2366.",
        canonical=f"{SITE}/los-angeles-realtor/",
        og_title="Los Angeles Realtor | Diego Adame, Bilingual Real Estate Agent",
        og_description="Direct 1-on-1 buyer and seller help across Greater Los Angeles. English and Spanish. Call or text 562-832-2366.",
        twitter_title="Los Angeles Realtor | Diego Adame",
        twitter_description="Bilingual Los Angeles real estate agent. Direct 1-on-1 help. Call or text 562-832-2366.",
        hreflang=f"""  <link rel="alternate" hreflang="en" href="{SITE}/los-angeles-realtor/">
  <link rel="alternate" hreflang="es" href="{SITE}/realtor-en-espanol-los-angeles/">
  <link rel="alternate" hreflang="x-default" href="{SITE}/los-angeles-realtor/">""",
        crumbs=[("../", "Home"), (None, "Los Angeles realtor")],
        faq_h="Los Angeles realtor questions, answered plainly.",
        faqs=[
            (
                "What does a Los Angeles realtor actually do for a buyer?",
                "A buyer’s agent helps you narrow neighborhoods, tour homes, read disclosures, write a competitive offer, and stay on track through inspections, appraisal, and closing. Diego does that work with you directly, in English or Spanish.",
            ),
            (
                "Can you help if I am selling a home in Los Angeles?",
                "Yes. Seller work starts with a pricing conversation, prep list, and a plan for photos, showings, and offers. Diego can walk through that in English or Spanish and aims to reply to a first home-value request within 24 hours.",
            ),
            (
                "Which parts of Los Angeles do you cover?",
                "Diego works across Greater Los Angeles, including the San Fernando Valley, North Hollywood, Central LA, East LA, the Gateway Cities, and Southeast LA cities such as Pico Rivera, Whittier, Downey, and Montebello.",
            ),
            (
                "Do I need to already have a lender before I call?",
                "No. Many buyers start with a conversation about budget, neighborhoods, and timing. Diego can help you list the questions to ask a lender before you tour seriously.",
            ),
        ],
        main=hero(
            "Los Angeles realtor for buyers and sellers",
            "Greater Los Angeles · Bilingual real estate agent",
            "If you searched for a real estate agent in Los Angeles, you probably want someone who answers the phone, explains the process in plain language, and stays with you through closing. That is the work Diego does.",
            '<a href="../realtor-en-espanol-los-angeles/">Versión en español</a>',
        )
        + """    <section class="section section-alt">
      <div class="container prose">
        <h2>A practical Los Angeles real estate agent, not a lead desk</h2>
        <p>Los Angeles is not one housing market. A condo search near a Metro stop is a different project from a Pico Rivera single-family home, a North Hollywood duplex, or a Whittier hillside property. The useful realtor is the person who can talk through those differences with you before you spend weekends touring the wrong streets.</p>
        <p>Diego Adame is a California Realtor with LPT Realty, CA DRE 02145151. He works 1-on-1 with buyers and sellers. You are not handed to a large team after the first inquiry. Conversations can happen in English or Spanish, which matters when a parent, spouse, or co-buyer wants to hear the same explanation.</p>
        <h2>Buying in Greater Los Angeles</h2>
        <p>Most buyers need three things early: a realistic monthly payment range, a short list of neighborhoods that fit commute and daily life, and a plan for how offers work in the price band they can actually reach. Diego helps you build that plan before you fall in love with a listing that does not fit.</p>
        <ul>
          <li>First-time buyers who want a clear sequence from pre-approval to keys.</li>
          <li>Households comparing a condo, a house, or a duplex they could live in while renting the other unit.</li>
          <li>Buyers who need showings and contract talk in Spanish as well as English.</li>
        </ul>
        <h2>Selling in Los Angeles</h2>
        <p>Sellers usually want to know two things first: what the home may reasonably sell for, and what work is worth doing before photos. A free home-value conversation is a starting point, not an appraisal. Diego looks at the property type, condition, location, and recent nearby sales you can review together, then talks through timing and prep.</p>
        <p>If you are selling in North Hollywood, Pico Rivera, Whittier, Downey, Montebello, or another LA neighborhood, start with a call or text. Include the address and a few notes about upgrades. Diego aims to reply within 24 hours.</p>
        <h2>Neighborhoods with dedicated local pages</h2>
        <p>Start with the page closest to your search, then call if you want to compare nearby cities:</p>
        <ul>
          <li><a href="../north-hollywood-realtor/">North Hollywood / NoHo and the San Fernando Valley</a></li>
          <li><a href="../pico-rivera-realtor/">Pico Rivera and the Gateway Cities</a></li>
          <li><a href="../whittier-downey-montebello-realtor/">Whittier, Downey, and Montebello</a></li>
        </ul>
        <p>East LA, Central LA, and other Valley communities are part of the same Greater LA practice. If your street is not named on a local page, still reach out. The first conversation is about your goals, not a zip-code script.</p>
      </div>
    </section>
"""
        + related(
            [
                ("../free-home-value-los-angeles/", "Free home value", "Ask what your Los Angeles house may be worth, in English or Spanish."),
                ("../first-time-buyer-duplex-los-angeles/", "First-time buyers &amp; duplexes", "A first home or house-hack plan for Los Angeles buyers."),
                ("../realtor-en-espanol-los-angeles/", "Realtor en español", "La misma ayuda, explicada completamente en español."),
            ]
        ),
    )
)

PAGES.append(
    dict(
        slug="realtor-en-espanol-los-angeles",
        lang="es",
        og_locale="es_US",
        title="Realtor en español Los Angeles | Agente de bienes raíces | Diego Adame | DRE 02145151",
        description="Realtor en español en Los Angeles. Diego Adame, agente de bienes raíces bilingüe con LPT Realty (CA DRE 02145151), le ayuda a comprar o vender casa. Llame o envíe un texto al 562-832-2366.",
        canonical=f"{SITE}/realtor-en-espanol-los-angeles/",
        og_title="Realtor en español Los Angeles | Diego Adame",
        og_description="Agente de bienes raíces en español en Los Angeles. Compre o venda casa con ayuda directa. Llame o envíe un texto al 562-832-2366.",
        twitter_title="Realtor en español Los Angeles",
        twitter_description="Compre o venda casa en Los Angeles con un agente bilingüe. 562-832-2366.",
        hreflang=f"""  <link rel="alternate" hreflang="es" href="{SITE}/realtor-en-espanol-los-angeles/">
  <link rel="alternate" hreflang="en" href="{SITE}/los-angeles-realtor/">
  <link rel="alternate" hreflang="x-default" href="{SITE}/los-angeles-realtor/">""",
        crumbs=[("../", "Inicio"), (None, "Realtor en español")],
        nav=[
            ("../los-angeles-realtor/", "Los Angeles"),
            ("../realtor-en-espanol-los-angeles/", "Español"),
            ("../free-home-value-los-angeles/", "Valor de casa"),
            ("../first-time-buyer-duplex-los-angeles/", "Compradores"),
            ("#contact", "Contacto"),
        ],
        faq_eyebrow="Preguntas frecuentes",
        faq_h="Preguntas de quienes buscan un realtor en español en Los Angeles.",
        contact_eyebrow="Contacto directo",
        contact_h="Hable o envíe un texto a Diego directamente.",
        contact_p="¿Quiere comprar casa, vender casa o saber el valor de su propiedad en Los Angeles? Escríbale o llámele. Se habla español.",
        call_label="Llamar 562-832-2366",
        text_label="Texto 562-832-2366",
        email_label="Correo diego@partner.realestate",
        mobile_call="Llamar",
        mobile_text="Texto",
        faqs=[
            (
                "¿Puedo comprar casa en Los Angeles si prefiero hablar en español?",
                "Sí. Diego es bilingüe y puede explicar el proceso de compra, las visitas, la oferta y los documentos en español o en inglés, según lo que usted y su familia prefieran.",
            ),
            (
                "¿También ayuda a vender casa en Los Angeles?",
                "Sí. Si quiere vender, el primer paso suele ser una conversación sobre el valor de la casa, las reparaciones que sí valen la pena y el calendario. Diego procura responder en 24 horas.",
            ),
            (
                "¿Voy a tratar directamente con Diego?",
                "Sí. Usted trabaja 1 a 1 con Diego desde la primera llamada hasta el cierre. No hay un equipo grande que tome el caso después del primer mensaje.",
            ),
            (
                "¿Qué zonas de Los Angeles cubre?",
                "Diego trabaja en el Gran Los Angeles, incluyendo el Valle de San Fernando, North Hollywood, el centro de LA, East LA, las Gateway Cities y el sureste de LA, como Pico Rivera, Whittier, Downey y Montebello.",
            ),
            (
                "¿Cómo pido el valor de mi casa gratis?",
                "Envíe un texto al 562-832-2366 con la dirección, recámaras, baños y mejoras recientes. Diego le responde en español o inglés. Esta conversación no es un avalúo oficial.",
            ),
        ],
        main="""    <section class="page-hero">
      <div class="container hero-grid">
        <div class="hero-copy">
          <div class="hero-badges">
            <span class="badge badge-navy">CA DRE 02145151</span>
            <span class="badge badge-warm">Se habla español</span>
            <span class="badge badge-navy">LPT Realty</span>
          </div>
          <h1>Realtor en español en Los Angeles</h1>
          <p class="hero-location">Agente de bienes raíces bilingüe · LPT Realty</p>
          <p class="hero-lead">Si busca un realtor en español en Los Angeles, necesita a alguien que le explique la compra o la venta con claridad, en su idioma, y que siga con usted hasta el cierre.</p>
          <div class="cta-row" aria-label="Contacto directo">
            <a class="btn btn-call" href="tel:+15628322366"><span class="btn-label">Llamar 562-832-2366</span></a>
            <a class="btn btn-text" href="sms:+15628322366"><span class="btn-label">Texto 562-832-2366</span></a>
          </div>
          <p class="hero-secondary-links">
            <a href="mailto:diego@partner.realestate">diego@partner.realestate</a>
            <a href="../los-angeles-realtor/">English page</a>
          </p>
        </div>
        <div class="hero-portrait-wrap">
          <figure class="portrait-card">
            <img src="../diego-adame-headshot.jpg" alt="Diego Adame, realtor en español en Los Angeles, CA DRE 02145151" width="1024" height="774" loading="eager" decoding="async">
            <figcaption class="portrait-caption">
              <span>Diego Adame</span>
              <span>562-832-2366 · LPT Realty</span>
            </figcaption>
          </figure>
        </div>
      </div>
    </section>
    <section class="section section-alt">
      <div class="container prose">
        <h2>Un agente de bienes raíces en español, con trato directo</h2>
        <p>Comprar o vender casa en Los Angeles ya es un proceso largo. Se vuelve más pesado cuando las explicaciones llegan solo en inglés o cuando nadie contesta el teléfono. Diego Adame es Realtor en California con LPT Realty, licencia CA DRE 02145151. Atiende a compradores y vendedores en inglés y en español.</p>
        <p>El trabajo es 1 a 1. Usted habla con Diego, no con un centro de llamadas. Eso ayuda cuando hay que revisar un contrato, comparar dos vecindarios o explicarle el mismo punto a un familiar que prefiere el español.</p>
        <h2>Comprar casa en Los Angeles</h2>
        <p>Antes de visitar propiedades, conviene tener un rango de pago mensual, una lista corta de zonas y una idea clara de cómo se hace una oferta. Diego le ayuda a ordenar esos pasos, ya sea que busque su primera casa, un condominio o un dúplex para vivir en una unidad y rentar la otra.</p>
        <ul>
          <li>Primera casa: crédito, enganche, zonas y calendario.</li>
          <li>Dúplex o house hacking: números de renta, gastos y si el plan es realista.</li>
          <li>Familias bilingües: la misma información para todos en la mesa.</li>
        </ul>
        <h2>Vender casa en Los Angeles</h2>
        <p>Si quiere vender, empiece con una conversación sobre el valor de su casa. Mande la dirección, recámaras, baños y mejoras. Diego le responde en español o inglés y procura hacerlo en 24 horas. Esa plática no sustituye un avalúo, pero sí le da un punto de partida honesto para decidir si vende ahora, prepara la casa o espera.</p>
        <h2>Zonas con páginas locales</h2>
        <ul>
          <li><a href="../north-hollywood-realtor/">North Hollywood y el Valle de San Fernando</a></li>
          <li><a href="../pico-rivera-realtor/">Pico Rivera y las Gateway Cities</a></li>
          <li><a href="../whittier-downey-montebello-realtor/">Whittier, Downey y Montebello</a></li>
        </ul>
        <p>También puede preguntar por East LA, el centro de Los Angeles y otras comunidades del Valle. Si su calle no aparece en una página local, igual puede llamar. La primera conversación es sobre su meta, no sobre un código postal.</p>
        <p>Para pedir el valor de su casa, visite la <a href="../free-home-value-los-angeles/">página de valor de casa en Los Angeles</a> o envíe un texto ahora.</p>
      </div>
    </section>
"""
        + related(
            [
                ("../free-home-value-los-angeles/", "Valor de mi casa gratis", "Pida una conversación del valor de su casa en Los Angeles."),
                ("../first-time-buyer-duplex-los-angeles/", "Primera casa y dúplex", "Guía para comprar primera casa o un dúplex en LA."),
                ("../los-angeles-realtor/", "Los Angeles realtor hub", "English overview of buying and selling across Greater LA."),
            ]
        ),
    )
)

PAGES.append(
    dict(
        slug="free-home-value-los-angeles",
        lang="en",
        title="Free Home Value Los Angeles | How Much Is My House Worth? | Diego Adame",
        description="Ask for a free home value in Los Angeles. Diego Adame replies in English or Spanish, usually within 24 hours. Valor de mi casa gratis. Call or text 562-832-2366. No online form required.",
        canonical=f"{SITE}/free-home-value-los-angeles/",
        og_title="Free Home Value Los Angeles | Diego Adame",
        og_description="How much is my house worth in Los Angeles? Call or text for a bilingual 24-hour home-value conversation. 562-832-2366.",
        twitter_title="Free Home Value Los Angeles",
        twitter_description="How much is my house worth? English or Spanish. Call or text 562-832-2366.",
        hreflang=f"""  <link rel="alternate" hreflang="en" href="{SITE}/free-home-value-los-angeles/">
  <link rel="alternate" hreflang="es" href="{SITE}/realtor-en-espanol-los-angeles/">""",
        crumbs=[("../", "Home"), (None, "Free home value")],
        faq_h="Home-value questions Los Angeles owners ask.",
        faqs=[
            (
                "Is this free home value the same as an appraisal?",
                "No. An appraisal is a licensed opinion used by a lender. Diego’s home-value conversation is a Realtor’s market read based on the property details you share and nearby sales. It is free, and it is a starting point for a sell-or-wait decision.",
            ),
            (
                "How do I request a Los Angeles home value?",
                "Call or text 562-832-2366, or email diego@partner.realestate. Send the property address, beds, baths, approximate square footage, and recent upgrades. Photos help. There is no website form to fill out.",
            ),
            (
                "Can I ask for the home value in Spanish?",
                "Yes. Text “valor de mi casa” with the address. Diego can continue the conversation in Spanish or English.",
            ),
            (
                "How quickly will I hear back?",
                "Diego aims to reply within 24 hours with questions or a first conversation about value, prep, and timing.",
            ),
            (
                "Do I have to list the house if I ask what it is worth?",
                "No. Many owners only want a number and a prep list. You decide later whether selling makes sense.",
            ),
        ],
        main=hero(
            "Free home value in Los Angeles",
            "How much is my house worth? · Valor de mi casa gratis",
            "Send the address and a few property details. Diego will follow up in English or Spanish with a home-value conversation. No online form, and no obligation to list.",
            '<a href="../realtor-en-espanol-los-angeles/">Pedir en español</a>',
        )
        + """    <section class="section section-alt">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">English / Español</p>
          <h2>Two ways to ask. Same direct reply.</h2>
        </div>
        <div class="service-grid">
          <article class="service-card">
            <h3>English</h3>
            <p>Text or call 562-832-2366 with: “Home value for [address].” Add beds, baths, and upgrades if you can. Diego aims to reply within 24 hours.</p>
            <a class="card-link" href="sms:+15628322366">Text for a home value</a>
          </article>
          <article class="service-card">
            <h3>Español</h3>
            <p>Envíe un texto o llame al 562-832-2366: “Valor de mi casa en [dirección].” Incluya recámaras, baños y mejoras. Diego procura responder en 24 horas.</p>
            <a class="card-link" href="sms:+15628322366">Pedir valor por texto</a>
          </article>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="container prose">
        <h2>What a useful Los Angeles home-value conversation includes</h2>
        <p>Online estimates can be a starting curiosity, but they often miss condition, ADU potential, unpermitted work, lot use, and street-by-street differences. A Realtor conversation is slower and more specific. Diego asks about the house you actually own, not a generic zip-code average.</p>
        <ul>
          <li>Property type: condo, townhome, single-family, duplex, or small multi-family.</li>
          <li>Condition and recent work: roof, HVAC, kitchen, baths, flooring, permits if you have them.</li>
          <li>Location details that change buyer demand, such as parking, freeway access, or a busy street.</li>
          <li>Your timing: sell soon, prepare for later, or just understand equity before a refinance or family decision.</li>
        </ul>
        <h2>What to send</h2>
        <p>The more complete the first text, the faster the follow-up. A simple message is enough:</p>
        <p>“Hi Diego, I’d like a free home value for [street address, city]. 3 bed / 2 bath, about [sq ft]. Recent upgrades: [list]. Please reply in English / Spanish.”</p>
        <p>You can also email <a href="mailto:diego@partner.realestate">diego@partner.realestate</a>. This site does not use a backend form, so call, text, or email are the reliable paths.</p>
        <h2>After you get a value range</h2>
        <p>If the number supports a sale, the next talk is prep: what to fix, what to leave, and how showings would work. If the number does not support a sale yet, you still leave with a clearer picture. Diego will not pressure you into a listing conversation you did not ask for.</p>
        <p>Selling in North Hollywood, Pico Rivera, Whittier, Downey, Montebello, or elsewhere in Greater LA? Use the same phone number. Local pages can help you think through neighborhood context before you call.</p>
      </div>
    </section>
"""
        + related(
            [
                ("../los-angeles-realtor/", "Los Angeles realtor hub", "Buyer and seller overview for Greater LA."),
                ("../north-hollywood-realtor/", "North Hollywood", "NoHo and Valley seller context."),
                ("../pico-rivera-realtor/", "Pico Rivera", "Gateway Cities seller context."),
            ]
        ),
    )
)

PAGES.append(
    dict(
        slug="first-time-buyer-duplex-los-angeles",
        lang="en",
        title="First-Time Home Buyer Realtor Los Angeles | Duplex &amp; House Hack | Diego Adame",
        description="First-time home buyer realtor in Los Angeles. Diego Adame helps with a first house, duplex, or house hack, in English or Spanish. Comprar primera casa. Call or text 562-832-2366.",
        canonical=f"{SITE}/first-time-buyer-duplex-los-angeles/",
        og_title="First-Time Buyer &amp; Duplex Realtor Los Angeles | Diego Adame",
        og_description="Buy a first home, duplex, or house hack in Los Angeles with bilingual 1-on-1 help. Call or text 562-832-2366.",
        twitter_title="First-Time Buyer Realtor Los Angeles",
        twitter_description="First home, duplex, or house hack in LA. English or Spanish. 562-832-2366.",
        hreflang=f"""  <link rel="alternate" hreflang="en" href="{SITE}/first-time-buyer-duplex-los-angeles/">
  <link rel="alternate" hreflang="es" href="{SITE}/realtor-en-espanol-los-angeles/">""",
        crumbs=[("../", "Home"), (None, "First-time buyers &amp; duplexes")],
        faq_h="First-time buyer and duplex questions.",
        faqs=[
            (
                "Can a first-time buyer purchase a duplex in Los Angeles?",
                "Yes, if the loan, down payment, reserves, and property condition fit the lender’s rules. Living in one unit and renting the other is a common house-hack plan, but the numbers have to work before you write an offer.",
            ),
            (
                "What should I do before touring homes?",
                "Talk with a lender about a realistic monthly payment, gather documents, and pick a short list of neighborhoods. Diego can help you turn that into a buyer plan and aims to reply to a first inquiry within 24 hours.",
            ),
            (
                "Do you help first-time buyers in Spanish?",
                "Yes. Diego can explain the buyer process, disclosures, and offer steps in Spanish or English. The Spanish overview is on the realtor en español page.",
            ),
            (
                "What is house hacking in Los Angeles?",
                "House hacking usually means buying a property you occupy while rental income from another unit, room, or ADU helps cover the payment. In LA that often means a duplex, a house with an ADU, or a small multi-family building. Zoning, permits, and actual rents matter more than a hopeful listing description.",
            ),
            (
                "Will you show me rents and cash flow before I offer?",
                "Yes. For a duplex or house hack, Diego walks through rent, vacancy, repairs, insurance, and the payment with you before you decide the property fits.",
            ),
        ],
        main=hero(
            "First-time buyers, duplexes, and house hacking in LA",
            "Comprar primera casa · Buy a duplex · House hack Los Angeles",
            "A first home in Los Angeles can be a condo, a house, or a small multi-unit you live in while renting the rest. Diego helps you compare those paths in English or Spanish before you write an offer.",
            '<a href="../realtor-en-espanol-los-angeles/">Comprar primera casa</a>',
        )
        + """    <section class="section section-alt">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">A simple sequence</p>
          <h2>From first call to keys, without the jargon pile-up.</h2>
        </div>
        <div class="steps-grid">
          <article class="step-card">
            <span class="step-num">01</span>
            <h3>Buyer plan in 24 hours</h3>
            <p>Text your budget range, target cities, and whether you want a first home or a duplex. Diego aims to reply within 24 hours with next questions and a first plan.</p>
          </article>
          <article class="step-card">
            <span class="step-num">02</span>
            <h3>Lender conversation</h3>
            <p>Get a clear monthly payment range, including taxes, insurance, and HOA if it applies. A pre-approval is stronger than a guess when you find the right house.</p>
          </article>
          <article class="step-card">
            <span class="step-num">03</span>
            <h3>Neighborhood short list</h3>
            <p>Compare commute, housing type, and daily life. North Hollywood, Pico Rivera, Whittier, Downey, and Montebello each fit different buyers.</p>
          </article>
          <article class="step-card">
            <span class="step-num">04</span>
            <h3>Offer with the numbers in view</h3>
            <p>For a duplex or house hack, review rent, repairs, and reserves before you compete. For a first condo or house, review HOA rules, disclosures, and inspection priorities.</p>
          </article>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="container prose">
        <h2>First-time home buyer realtor in Los Angeles</h2>
        <p>First-time buyers often lose time touring homes that do not match the payment they can carry. Diego starts with the practical constraints: cash for down payment and closing costs, monthly comfort, credit timeline, and whether family will help. Then the search gets narrower and more useful.</p>
        <p>Down payment assistance programs exist in California, and eligibility depends on income, location, loan type, and current program rules. Diego can help you list the questions to ask a lender. He will not quote a grant amount or promise approval on a website.</p>
        <h2>Buying a duplex or house hacking</h2>
        <p>A duplex can be a first home if you plan to occupy one unit. The other unit’s rent may help, but only after vacancy, repairs, insurance, and a realistic rent number. Listings sometimes advertise income that does not match current leases or market rent. Walk the units, read the leases, and check permits for extra units or garage conversions.</p>
        <ul>
          <li>Confirm you can occupy the property if the loan requires owner occupancy.</li>
          <li>Ask for leases, rent rolls, and utility arrangements.</li>
          <li>Budget for turnover, deferred maintenance, and a repair reserve.</li>
          <li>Check whether an ADU or extra unit is permitted.</li>
        </ul>
        <h2>Comprar primera casa en Los Angeles</h2>
        <p>Si prefiere empezar en español, lea la <a href="../realtor-en-espanol-los-angeles/">página de realtor en español</a> o envíe un texto: “Quiero comprar mi primera casa en Los Angeles.” Diego puede seguir la conversación en español.</p>
        <p>Local pages for <a href="../north-hollywood-realtor/">North Hollywood</a>, <a href="../pico-rivera-realtor/">Pico Rivera</a>, and <a href="../whittier-downey-montebello-realtor/">Whittier, Downey, and Montebello</a> explain housing types and daily-life tradeoffs in those areas.</p>
      </div>
    </section>
"""
        + related(
            [
                ("../realtor-en-espanol-los-angeles/", "Realtor en español", "Primera casa y venta, explicadas en español."),
                ("../free-home-value-los-angeles/", "Free home value", "If you already own and want to buy the next place."),
                ("../los-angeles-realtor/", "Los Angeles hub", "Greater LA buyer and seller overview."),
            ]
        ),
    )
)

PAGES.append(
    dict(
        slug="north-hollywood-realtor",
        lang="en",
        title="North Hollywood Realtor | NoHo 91605 &amp; San Fernando Valley | Diego Adame",
        description="North Hollywood realtor for NoHo 91605 and the San Fernando Valley. Diego Adame helps buyers and sellers with condos, houses, and small multi-family. English or Spanish. Call 562-832-2366.",
        canonical=f"{SITE}/north-hollywood-realtor/",
        og_title="North Hollywood Realtor | NoHo &amp; San Fernando Valley",
        og_description="Bilingual realtor for North Hollywood 91605 and the San Fernando Valley. Call or text 562-832-2366.",
        twitter_title="North Hollywood Realtor | Diego Adame",
        twitter_description="NoHo 91605 and San Fernando Valley buyer and seller help. 562-832-2366.",
        hreflang=f"""  <link rel="alternate" hreflang="en" href="{SITE}/north-hollywood-realtor/">
  <link rel="alternate" hreflang="es" href="{SITE}/realtor-en-espanol-los-angeles/">""",
        crumbs=[("../", "Home"), ("../los-angeles-realtor/", "Los Angeles"), (None, "North Hollywood")],
        faq_h="North Hollywood and Valley questions.",
        faqs=[
            (
                "Do you help buyers and sellers in North Hollywood 91605?",
                "Yes. Diego works with buyers and sellers in North Hollywood, including 91605, and nearby San Fernando Valley neighborhoods. Call or text 562-832-2366 in English or Spanish.",
            ),
            (
                "What kinds of homes are common in NoHo?",
                "North Hollywood includes condos and apartments near the Arts District and Metro, plus bungalows, postwar houses, and small multi-family buildings on quieter residential streets, including much of 91605.",
            ),
            (
                "Is North Hollywood a fit for a first-time buyer?",
                "It can be, especially for buyers comparing condos with HOA dues against older single-family homes that may need updates. The right fit depends on payment, parking, and whether you need extra space or rental potential.",
            ),
            (
                "Can I get a home value for a NoHo property?",
                "Yes. Text the address and property details. Diego aims to reply within 24 hours. A Realtor home-value conversation is not an appraisal.",
            ),
        ],
        main=hero(
            "North Hollywood realtor for NoHo and the Valley",
            "North Hollywood, CA 91605 · San Fernando Valley",
            "NoHo is a mix of transit-adjacent condos, Arts District energy, and quieter 91605 streets with houses and small multi-family buildings. Diego helps buyers and sellers sort those differences in English or Spanish.",
        )
        + """    <section class="section section-alt">
      <div class="container prose">
        <h2>How North Hollywood actually lives</h2>
        <p>People say “NoHo” and mean several different searches. One buyer wants a condo near the North Hollywood Metro station and the NoHo Arts District, with restaurants and a shorter trip toward Hollywood or downtown. Another wants a 91605 house with a yard, parking, and a quieter block east of the commercial core. Those are not interchangeable listings.</p>
        <p>The San Fernando Valley around North Hollywood also pulls in nearby Valley communities. Heat, older housing stock, and street parking come up often. So does ADU potential: some lots can support extra living space, but only if zoning, setbacks, and permits line up. Diego’s job is to keep those questions on the table before you write an offer or price a sale.</p>
        <h2>Buying in North Hollywood</h2>
        <ul>
          <li><strong>Condos and townhomes:</strong> Read HOA dues, reserves, rental rules, and special assessments. A lower list price can hide a high monthly HOA.</li>
          <li><strong>Bungalows and postwar houses:</strong> Budget for inspections on roof, sewer, electrical, and foundation. Cosmetic updates are common; deferred maintenance is the expensive part.</li>
          <li><strong>Duplexes and small multi-family:</strong> Useful for house hacking if you will occupy a unit. Confirm leases, parking, and whether extra units are permitted.</li>
        </ul>
        <p>First-time buyers should get a lender payment range before falling for a remodeled kitchen. Valley condos and houses can look similar online and feel completely different once you add HOA, insurance, and commute.</p>
        <h2>Selling a North Hollywood home</h2>
        <p>NoHo buyers notice condition, parking, natural light, and whether a property feels close to transit or stuck on a noisy corridor. Before photos, decide which repairs change the buyer pool and which are optional. A free home-value conversation is the usual first step. Text the address, beds, baths, and upgrades. Diego aims to reply within 24 hours, in English or Spanish.</p>
        <h2>Nearby Valley context</h2>
        <p>Some buyers start in North Hollywood and then compare adjacent Valley neighborhoods for yard size, school commute, or price. Others work in Burbank or Glendale and want to stay close without paying for a different city’s housing stock. Diego can help you compare those tradeoffs without turning the search into a tour of the entire Valley in one weekend.</p>
        <p>If you are also looking at Southeast LA, see the <a href="../pico-rivera-realtor/">Pico Rivera</a> and <a href="../whittier-downey-montebello-realtor/">Whittier, Downey, and Montebello</a> pages. For a Spanish-language overview, use the <a href="../realtor-en-espanol-los-angeles/">realtor en español</a> page.</p>
      </div>
    </section>
"""
        + related(
            [
                ("../free-home-value-los-angeles/", "Free home value", "Ask what a North Hollywood property may be worth."),
                ("../first-time-buyer-duplex-los-angeles/", "First-time buyers", "Condo, house, or duplex plan for LA buyers."),
                ("../los-angeles-realtor/", "Los Angeles hub", "Greater LA coverage beyond the Valley."),
            ]
        ),
    )
)

PAGES.append(
    dict(
        slug="pico-rivera-realtor",
        lang="en",
        title="Pico Rivera Realtor | 90660 &amp; Gateway Cities | Diego Adame | Bilingual",
        description="Pico Rivera realtor for 90660 and the Gateway Cities. Diego Adame helps buyers and sellers in English or Spanish, including first homes and small multi-family. Call or text 562-832-2366.",
        canonical=f"{SITE}/pico-rivera-realtor/",
        og_title="Pico Rivera Realtor | 90660 &amp; Gateway Cities",
        og_description="Bilingual realtor for Pico Rivera and the Gateway Cities. Call or text 562-832-2366.",
        twitter_title="Pico Rivera Realtor | Diego Adame",
        twitter_description="Pico Rivera 90660 buyer and seller help in English or Spanish. 562-832-2366.",
        hreflang=f"""  <link rel="alternate" hreflang="en" href="{SITE}/pico-rivera-realtor/">
  <link rel="alternate" hreflang="es" href="{SITE}/realtor-en-espanol-los-angeles/">""",
        crumbs=[("../", "Home"), ("../los-angeles-realtor/", "Los Angeles"), (None, "Pico Rivera")],
        faq_h="Pico Rivera buyer and seller questions.",
        faqs=[
            (
                "Do you work with buyers and sellers in Pico Rivera 90660?",
                "Yes. Diego helps buyers and sellers in Pico Rivera and nearby Gateway Cities communities. Conversations can be in English or Spanish. Call or text 562-832-2366.",
            ),
            (
                "What should Pico Rivera buyers pay attention to?",
                "Look at street-by-street differences, parking, flood or drainage notes where they apply, freeway access to the 605 and 60, and whether a house has unpermitted work or ADU potential. Older ranch homes are common and inspections matter.",
            ),
            (
                "Is Pico Rivera a fit for a first home or duplex?",
                "It can be. Many buyers compare Pico Rivera with Whittier, Downey, and Montebello for yard size, payment, and commute. A duplex or house with rental potential needs a rent and repair review before you offer.",
            ),
            (
                "Can I request a Pico Rivera home value in Spanish?",
                "Yes. Text the address and write that you prefer Spanish. Diego aims to reply within 24 hours. The conversation is not an appraisal.",
            ),
        ],
        main=hero(
            "Pico Rivera realtor for 90660 and the Gateway Cities",
            "Pico Rivera, CA 90660 · Gateway Cities · English y español",
            "Pico Rivera sits between Whittier, Montebello, and the 605 corridor. Buyers and sellers here often want a bilingual agent who can talk through a family home, a first purchase, or a small rental plan without rushing the details.",
        )
        + """    <section class="section section-alt">
      <div class="container prose">
        <h2>Pico Rivera in daily life</h2>
        <p>Pico Rivera is a Gateway Cities community with a strong residential feel: single-family streets, local parks, and quick access to the 605 and 60. Whittier Narrows and the San Gabriel River corridor are nearby outdoor anchors. Many households are bilingual, and it is common for parents, adult children, and co-buyers to sit in on the same conversation.</p>
        <p>Housing is often older single-family, including ranch-style homes, with some multi-family mixed in. That means inspections, sewer lines, roofs, and unpermitted patio or garage work come up regularly. A listing photo of a remodeled kitchen does not tell you whether the electrical panel or drainage was updated.</p>
        <h2>Buying in Pico Rivera</h2>
        <ul>
          <li>Compare commute patterns if you drive the 605, 60, or 5. A few blocks can change freeway noise and access.</li>
          <li>Ask about parking, alley access, and whether the lot can support an ADU later.</li>
          <li>If you are a first-time buyer, get a full monthly payment, not just principal and interest.</li>
          <li>If you are considering a duplex or house hack, review rents, occupancy, and repair reserves before you compete.</li>
        </ul>
        <p>Buyers often cross-shop Pico Rivera with Whittier, Downey, Montebello, Santa Fe Springs, and nearby Gateway Cities streets. Diego can help you compare those options on payment, yard, and daily drive, then tour the short list.</p>
        <h2>Selling in Pico Rivera</h2>
        <p>Local buyers notice condition, curb appeal, and whether a home feels move-in ready for a family. Before you list, decide which repairs are worth doing and which credits make more sense. Start with a free home-value conversation: text the address, beds, baths, and upgrades. Diego aims to reply within 24 hours, in English or Spanish.</p>
        <p>A Realtor value talk is not an appraisal. It is a practical read you can use to decide whether to sell now, prepare the house, or wait.</p>
        <h2>Gateway Cities context</h2>
        <p>The Gateway Cities are not one market. Pico Rivera, Montebello, Downey, and Whittier each have different street patterns, housing ages, and buyer pools. If your search is broader than Pico Rivera, use the <a href="../whittier-downey-montebello-realtor/">Southeast LA page</a> or the <a href="../los-angeles-realtor/">Los Angeles hub</a>. Spanish-language help is on the <a href="../realtor-en-espanol-los-angeles/">realtor en español</a> page.</p>
      </div>
    </section>
"""
        + related(
            [
                ("../whittier-downey-montebello-realtor/", "Whittier, Downey, Montebello", "Compare nearby Southeast LA cities."),
                ("../first-time-buyer-duplex-los-angeles/", "First-time buyers", "First home or house-hack planning."),
                ("../free-home-value-los-angeles/", "Free home value", "Ask what a Pico Rivera home may be worth."),
            ]
        ),
    )
)

PAGES.append(
    dict(
        slug="whittier-downey-montebello-realtor",
        lang="en",
        title="Whittier, Downey &amp; Montebello Realtor | Southeast LA | Diego Adame",
        description="Realtor for Whittier, Downey, and Montebello in Southeast Los Angeles. Diego Adame helps buyers and sellers in English or Spanish. Call or text 562-832-2366.",
        canonical=f"{SITE}/whittier-downey-montebello-realtor/",
        og_title="Whittier, Downey &amp; Montebello Realtor | Diego Adame",
        og_description="Bilingual realtor for Whittier, Downey, Montebello, and Southeast LA. Call or text 562-832-2366.",
        twitter_title="Whittier Downey Montebello Realtor",
        twitter_description="Southeast LA buyer and seller help in English or Spanish. 562-832-2366.",
        hreflang=f"""  <link rel="alternate" hreflang="en" href="{SITE}/whittier-downey-montebello-realtor/">
  <link rel="alternate" hreflang="es" href="{SITE}/realtor-en-espanol-los-angeles/">""",
        crumbs=[("../", "Home"), ("../los-angeles-realtor/", "Los Angeles"), (None, "Whittier, Downey, Montebello")],
        faq_h="Southeast LA questions for Whittier, Downey, and Montebello.",
        faqs=[
            (
                "Do you cover Whittier, Downey, and Montebello?",
                "Yes. Diego works with buyers and sellers in Whittier, Downey, Montebello, and nearby Southeast LA and Gateway Cities communities, including Pico Rivera. Call or text 562-832-2366 in English or Spanish.",
            ),
            (
                "How are Whittier, Downey, and Montebello different for buyers?",
                "Whittier mixes Uptown streets, established neighborhoods, and hillside pockets. Downey is largely suburban single-family with civic and shopping centers. Montebello has flatter residential tracts and hillside areas, with Gateway Cities access. The right city depends on payment, yard, commute, and housing type.",
            ),
            (
                "Can first-time buyers find options in Southeast LA?",
                "Yes, depending on budget, loan type, and condition. Many first-time buyers compare these cities with Pico Rivera. Diego helps you build a short list and a payment range before touring.",
            ),
            (
                "Can I get a home value if I am selling in Downey, Whittier, or Montebello?",
                "Yes. Text the address and property details. Diego aims to reply within 24 hours in English or Spanish. This is a Realtor conversation, not an appraisal.",
            ),
        ],
        main=hero(
            "Realtor for Whittier, Downey, and Montebello",
            "Southeast Los Angeles · Gateway Cities · English &amp; Spanish",
            "These three cities sit close together and still shop differently. Diego helps buyers and sellers compare Whittier, Downey, and Montebello with local context, not a generic Southeast LA script.",
        )
        + """    <section class="section section-alt">
      <div class="container prose">
        <h2>Three neighboring cities, three different searches</h2>
        <p>Buyers often type “Southeast LA” and then realize Whittier, Downey, and Montebello do not feel the same on a Saturday of tours. Treating them as one blob wastes time. Diego’s approach is to pick the streets that match your payment and daily life, then compare the next city only if the first list is too thin.</p>
        <h3>Whittier</h3>
        <p>Whittier has a recognizable Uptown district, established residential neighborhoods, and hillside pockets with different lot shapes and views. Whittier College and local commercial streets give parts of the city a walkable feel that other Southeast LA tracts do not. Buyers should still check parking, slope, drainage, and older-home systems. Sellers in Whittier benefit from prep that respects the house’s era instead of covering problems with paint alone.</p>
        <h3>Downey</h3>
        <p>Downey is largely a suburban single-family city with civic buildings, shopping, and freeway access toward the 5, 105, and 710. Many buyers want a yard, a garage, and a predictable residential street. Condition and floor plan usually matter more than a trendy remodel. First-time buyers should watch insurance, taxes, and whether a fixer is truly cheaper after repairs.</p>
        <h3>Montebello</h3>
        <p>Montebello combines flatter residential tracts with hillside areas and Gateway Cities connections toward East LA and the 60. Housing includes older single-family homes and some multi-family. Street-by-street differences are real: noise, slope, and lot utility can change quickly. Buyers looking at a duplex or house with rental potential should verify permits and actual rents.</p>
        <h2>Buying across Southeast LA</h2>
        <ul>
          <li>Start with a lender payment range that includes taxes and insurance.</li>
          <li>Pick one primary city, then one backup, instead of touring five cities in a day.</li>
          <li>For older homes, prioritize inspections on roof, sewer, foundation, and electrical.</li>
          <li>If family is helping or co-buying, include them early, in English or Spanish.</li>
        </ul>
        <p>Pico Rivera is the usual neighbor in this search. See the <a href="../pico-rivera-realtor/">Pico Rivera page</a> if that city is also on your list.</p>
        <h2>Selling in Whittier, Downey, or Montebello</h2>
        <p>Local buyers compare your house with nearby listings in the same city first, then with the neighboring city if the price and layout overlap. A free home-value conversation helps you see that range before you pick a list strategy. Text the address, beds, baths, and upgrades. Diego aims to reply within 24 hours.</p>
        <p>You do not have to list just because you asked what the house may be worth. Some owners only want a prep plan for later.</p>
        <p>For Spanish-language help, use the <a href="../realtor-en-espanol-los-angeles/">realtor en español</a> page. For a first home or duplex plan, use the <a href="../first-time-buyer-duplex-los-angeles/">first-time buyer guide</a>.</p>
      </div>
    </section>
"""
        + related(
            [
                ("../pico-rivera-realtor/", "Pico Rivera", "Gateway Cities neighbor to this Southeast LA search."),
                ("../free-home-value-los-angeles/", "Free home value", "Ask what a Whittier, Downey, or Montebello home may be worth."),
                ("../los-angeles-realtor/", "Los Angeles hub", "Greater LA buyer and seller overview."),
            ]
        ),
    )
)


def main():
    for page in PAGES:
        folder = ROOT / page["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        html = render_page(page)
        (folder / "index.html").write_text(html, encoding="utf-8")
        print(f"wrote {folder / 'index.html'}")


if __name__ == "__main__":
    main()
