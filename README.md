# Diego Adame, Realtor

Personal real estate site for **Diego Adame** (CA DRE 02145151) with LPT Realty. Bilingual English and Spanish. Serving buyers and sellers across Greater Los Angeles.

- **Call / Text:** 562-832-2366
- **Email:** diego@partner.realestate
- **Instagram / TikTok / X:** [`@adame13realtor`](https://www.instagram.com/adame13realtor)
- **Linktree:** [`https://linktr.ee/Diego13adame`](https://linktr.ee/Diego13adame)
- **Languages:** English & Spanish (*Se habla español*)
- **Live site:** [https://diego13adame-coder.github.io/diego-adame-realtor/](https://diego13adame-coder.github.io/diego-adame-realtor/)

## Pages

- `/` — Los Angeles realtor homepage
- `/los-angeles-realtor/` — Greater LA hub
- `/realtor-en-espanol-los-angeles/` — Spanish-first landing page
- `/free-home-value-los-angeles/` — Free 24-hour bilingual home valuation
- `/first-time-buyer-duplex-los-angeles/` — First-time buyers, duplexes, house hacking
- `/north-hollywood-realtor/` — North Hollywood / NoHo 91605 and the San Fernando Valley
- `/pico-rivera-realtor/` — Pico Rivera 90660 and the Gateway Cities
- `/whittier-downey-montebello-realtor/` — Whittier, Downey, and Montebello

## Structure

- `index.html` and nested `*/index.html` landing pages with unique titles, canonicals, Open Graph tags, hreflang, and JSON-LD
- `styles.css` — Responsive stylesheet for mobile and desktop
- `diego-adame-headshot.jpg`, `og-image.png`, `favicon.svg` — Shared assets
- `sitemap.xml` and `robots.txt` — Search indexing files
- `scripts/verify.py` — Local link, asset, JSON-LD, and constraint checks
- `scripts/generate_pages.py` — Regenerates nested landing pages from shared chrome

## Local verification

```bash
python3 scripts/generate_pages.py
python3 scripts/verify.py
python3 -m http.server 4174
```

GitHub Pages serves this project under `/diego-adame-realtor/`. Nested pages use `../` asset paths so CSS and images resolve from both the site root and folder URLs.
