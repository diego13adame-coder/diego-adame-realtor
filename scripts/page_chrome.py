"""Shared HTML chrome for Diego Adame GitHub Pages landing pages."""

SITE = "https://diego13adame-coder.github.io/diego-adame-realtor"
PHONE_DISPLAY = "562-832-2366"
PHONE_TEL = "+15628322366"
EMAIL = "diego@partner.realestate"

AREA_SERVED = """[
          {"@type": "City", "name": "Los Angeles"},
          {"@type": "AdministrativeArea", "name": "Greater Los Angeles"},
          {"@type": "Place", "name": "San Fernando Valley"},
          {"@type": "Place", "name": "North Hollywood"},
          {"@type": "Place", "name": "Gateway Cities"},
          {"@type": "Place", "name": "Southeast Los Angeles"},
          {"@type": "Place", "name": "East Los Angeles"},
          {"@type": "City", "name": "Pico Rivera"},
          {"@type": "City", "name": "Whittier"},
          {"@type": "City", "name": "Downey"},
          {"@type": "City", "name": "Montebello"},
          {"@type": "Place", "name": "Central Los Angeles"}
        ]"""

SAME_AS = """[
          "https://www.instagram.com/adame13realtor",
          "https://www.tiktok.com/@adame13realtor",
          "https://x.com/adame13realtor",
          "https://linktr.ee/Diego13adame"
        ]"""


def faq_json(faqs):
    items = []
    for q, a in faqs:
        items.append(
            """          {
            "@type": "Question",
            "name": %s,
            "acceptedAnswer": {
              "@type": "Answer",
              "text": %s
            }
          }"""
            % (json_str(q), json_str(a))
        )
    return ",\n".join(items)


def json_str(value):
    import json

    return json.dumps(value, ensure_ascii=False)


def faq_html(faqs):
    blocks = []
    for q, a in faqs:
        blocks.append(
            f"""          <details class="faq-item">
            <summary>{q}</summary>
            <p>{a}</p>
          </details>"""
        )
    return "\n".join(blocks)


def render_page(page):
    nested = page.get("nested", True)
    prefix = "../" if nested else ""
    lang = page.get("lang", "en")
    canonical = page["canonical"]
    faqs = page["faqs"]
    skip = "Saltar al contenido principal" if lang == "es" else "Skip to main content"
    nav_label = "Navegación principal" if lang == "es" else "Primary navigation"
    footer_label = "Pie de página" if lang == "es" else "Footer"
    contact_h = page.get("contact_h", "Talk or text with Diego directly.")
    contact_p = page.get(
        "contact_p",
        "Buying, selling, or checking a home value anywhere in Los Angeles? Reach out anytime—se habla español.",
    )
    home_href = prefix if nested else "./"
    hreflang = page.get("hreflang", "")
    extra_head = page.get("extra_head", "")

    nav_items = page.get("nav") or [
        (f"{prefix}los-angeles-realtor/", "Los Angeles"),
        (f"{prefix}realtor-en-espanol-los-angeles/", "Español"),
        (f"{prefix}free-home-value-los-angeles/", "Home value"),
        (f"{prefix}first-time-buyer-duplex-los-angeles/", "Buyers"),
        (f"{prefix}#areas" if not nested else f"{prefix}#areas", "Areas"),
        ("#contact", "Contact"),
    ]

    nav_html = "\n".join(
        f'        <a class="nav-link" href="{href}">{label}</a>' for href, label in nav_items
    )

    footer_links = [
        (f"{prefix}los-angeles-realtor/", "Los Angeles realtor"),
        (f"{prefix}realtor-en-espanol-los-angeles/", "Realtor en español"),
        (f"{prefix}free-home-value-los-angeles/", "Free home value"),
        (f"{prefix}first-time-buyer-duplex-los-angeles/", "First-time buyers"),
        (f"{prefix}north-hollywood-realtor/", "North Hollywood"),
        (f"{prefix}pico-rivera-realtor/", "Pico Rivera"),
        (f"{prefix}whittier-downey-montebello-realtor/", "Whittier, Downey, Montebello"),
    ]
    footer_html = "\n".join(
        f'        <a href="{href}">{label}</a>' for href, label in footer_links
    )

    crumbs = page.get("crumbs", [])
    crumb_html = ""
    if crumbs:
        items = []
        for href, label in crumbs:
            if href:
                items.append(f'          <li><a href="{href}">{label}</a></li>')
            else:
                items.append(f"          <li>{label}</li>")
        crumb_html = f"""    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <div class="container">
        <ol>
{chr(10).join(items)}
        </ol>
      </div>
    </nav>
"""

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{page["title"]}</title>
  <meta name="description" content="{page["description"]}">
  <link rel="canonical" href="{canonical}">
{hreflang}
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{page.get("og_locale", "en_US")}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:title" content="{page["og_title"]}">
  <meta property="og:description" content="{page["og_description"]}">
  <meta property="og:image" content="{SITE}/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Diego Adame, Realtor — CA DRE 02145151 — Call or text 562-832-2366">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{page["twitter_title"]}">
  <meta name="twitter:description" content="{page["twitter_description"]}">
  <meta name="twitter:image" content="{SITE}/og-image.png">
{extra_head}
  <link rel="icon" type="image/svg+xml" href="{prefix}favicon.svg">
  <link rel="stylesheet" href="{prefix}styles.css">

  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": ["RealEstateAgent", "LocalBusiness"],
        "@id": "{SITE}/#agent",
        "name": "Diego Adame, Realtor",
        "url": "{SITE}/",
        "description": "Bilingual Los Angeles realtor with LPT Realty (CA DRE 02145151). Direct 1-on-1 representation for home buyers and sellers across Greater Los Angeles. English and Spanish.",
        "telephone": "+1-562-832-2366",
        "email": "{EMAIL}",
        "image": "{SITE}/diego-adame-headshot.jpg",
        "identifier": "CA DRE 02145151",
        "knowsLanguage": ["English", "Spanish"],
        "address": {{
          "@type": "PostalAddress",
          "addressLocality": "North Hollywood",
          "addressRegion": "CA",
          "postalCode": "91605",
          "addressCountry": "US"
        }},
        "areaServed": {AREA_SERVED},
        "parentOrganization": {{
          "@type": "Organization",
          "name": "LPT Realty"
        }},
        "sameAs": {SAME_AS}
      }},
      {{
        "@type": "FAQPage",
        "@id": "{canonical}#faq",
        "mainEntity": [
{faq_json(faqs)}
        ]
      }}
    ]
  }}
  </script>
</head>
<body>
  <a class="skip-link" href="#main">{skip}</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{home_href}">
        <span class="brand-monogram" aria-hidden="true">DA</span>
        <span class="brand-text">
          <span class="brand-name">Diego Adame</span>
          <span class="brand-meta">Realtor · CA DRE 02145151</span>
        </span>
      </a>

      <nav class="header-nav" aria-label="{nav_label}">
{nav_html}
        <span class="lang-badge">Se habla español</span>
      </nav>
    </div>
  </header>

  <main id="main">
{crumb_html}{page["main"]}
    <section class="section section-alt" id="faq">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">{page.get("faq_eyebrow", "FAQ")}</p>
          <h2>{page.get("faq_h", "Questions buyers and sellers ask first.")}</h2>
        </div>
        <div class="faq-list">
{faq_html(faqs)}
        </div>
      </div>
    </section>

    <section id="contact" class="section section-navy">
      <div class="container contact-box">
        <div>
          <p class="eyebrow eyebrow-light">{page.get("contact_eyebrow", "Direct Contact")}</p>
          <h2>{contact_h}</h2>
          <p class="contact-sub">{contact_p}</p>
        </div>

        <div class="contact-actions">
          <a class="btn btn-call-light" href="tel:{PHONE_TEL}">{page.get("call_label", f"Call {PHONE_DISPLAY}")}</a>
          <a class="btn btn-text-light" href="sms:{PHONE_TEL}">{page.get("text_label", f"Text {PHONE_DISPLAY}")}</a>
          <a class="btn btn-outline-light" href="mailto:{EMAIL}">{page.get("email_label", f"Email {EMAIL}")}</a>
          <a class="btn btn-outline-light" href="https://linktr.ee/Diego13adame" target="_blank" rel="noopener noreferrer">Linktree</a>
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <p><strong>Diego Adame, Realtor</strong> · CA DRE 02145151 · LPT Realty · North Hollywood, CA 91605 · Se habla español</p>
      <nav class="footer-nav" aria-label="{footer_label}">
        <a href="{home_href}">Home</a>
{footer_html}
      </nav>
      <p>
        <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> ·
        <a href="mailto:{EMAIL}">{EMAIL}</a> ·
        <a href="https://www.instagram.com/adame13realtor" target="_blank" rel="noopener noreferrer">Instagram</a> ·
        <a href="https://www.tiktok.com/@adame13realtor" target="_blank" rel="noopener noreferrer">TikTok</a> ·
        <a href="https://x.com/adame13realtor" target="_blank" rel="noopener noreferrer">X</a>
      </p>
    </div>
  </footer>

  <div class="mobile-cta-bar" aria-label="Quick contact">
    <a class="btn btn-call" href="tel:{PHONE_TEL}">{page.get("mobile_call", "Call")}</a>
    <a class="btn btn-text" href="sms:{PHONE_TEL}">{page.get("mobile_text", "Text")}</a>
  </div>
</body>
</html>
"""
