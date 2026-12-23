#!/usr/bin/env python3
"""Verify Diego Adame static site links, assets, JSON-LD, and hard constraints."""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://diego13adame-coder.github.io/diego-adame-realtor"
PAGES = [
    ROOT / "index.html",
    ROOT / "los-angeles-realtor" / "index.html",
    ROOT / "realtor-en-espanol-los-angeles" / "index.html",
    ROOT / "free-home-value-los-angeles" / "index.html",
    ROOT / "first-time-buyer-duplex-los-angeles" / "index.html",
    ROOT / "north-hollywood-realtor" / "index.html",
    ROOT / "pico-rivera-realtor" / "index.html",
    ROOT / "whittier-downey-montebello-realtor" / "index.html",
]
FORBIDDEN = [
    r"Washington Blvd",
    r"9214",
    r"Treena",
    r"Mission Dr",
    r"streetAddress",
    r"aggregateRating",
    r"reviewCount",
    r"cancel-anytime",
    r"cancel anytime",
    r"5-star",
    r"5 star",
    r"Top Agent",
]
REQUIRED_CONTACT = ["562-832-2366", "diego@partner.realestate", "02145151", "LPT Realty"]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
        self.srcs = []
        self.canonical = None
        self.title = None
        self._in_title = False
        self.json_ld = []
        self._in_ld = False
        self._ld_chunks = []
        self.meta = {}
        self.hreflang = []

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "a" and "href" in data:
            self.hrefs.append(data["href"])
        if tag in {"img", "script", "link"}:
            if "src" in data:
                self.srcs.append(data["src"])
            if tag == "link" and data.get("rel") == "stylesheet" and "href" in data:
                self.srcs.append(data["href"])
            if tag == "link" and data.get("rel") == "icon" and "href" in data:
                self.srcs.append(data["href"])
            if tag == "link" and data.get("rel") == "canonical":
                self.canonical = data.get("href")
            if tag == "link" and data.get("rel") == "alternate" and "hreflang" in data:
                self.hreflang.append((data["hreflang"], data.get("href")))
        if tag == "meta":
            key = data.get("name") or data.get("property")
            if key:
                self.meta[key] = data.get("content")
        if tag == "title":
            self._in_title = True
        if tag == "script" and data.get("type") == "application/ld+json":
            self._in_ld = True
            self._ld_chunks = []

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_ld:
            self._in_ld = False
            self.json_ld.append("".join(self._ld_chunks))

    def handle_data(self, data):
        if self._in_title:
            self.title = (self.title or "") + data
        if self._in_ld:
            self._ld_chunks.append(data)


def resolve_local(page: Path, href: str) -> Path | None:
    if href.startswith(("mailto:", "tel:", "sms:", "https://", "http://", "#")):
        return None
    parsed = urlparse(href)
    path = unquote(parsed.path)
    if not path:
        return None
    target = (page.parent / path).resolve()
    if path.endswith("/") or target.is_dir():
        target = target / "index.html"
    return target


def main() -> int:
    errors = []
    titles = {}
    descriptions = {}

    for page in PAGES:
        if not page.exists():
            errors.append(f"missing page {page.relative_to(ROOT)}")
            continue
        html = page.read_text(encoding="utf-8")
        rel = str(page.relative_to(ROOT))
        parser = PageParser()
        parser.feed(html)

        if not parser.title:
            errors.append(f"{rel}: missing title")
        else:
            titles.setdefault(parser.title.strip(), []).append(rel)
        desc = parser.meta.get("description")
        if not desc:
            errors.append(f"{rel}: missing meta description")
        else:
            descriptions.setdefault(desc, []).append(rel)
        if not parser.canonical or not parser.canonical.startswith(SITE):
            errors.append(f"{rel}: missing or invalid canonical")
        for required in ("og:title", "og:description", "og:image", "og:url", "twitter:card", "twitter:title", "twitter:image"):
            if required not in parser.meta:
                errors.append(f"{rel}: missing {required}")
        if not parser.json_ld:
            errors.append(f"{rel}: missing JSON-LD")
        for blob in parser.json_ld:
            try:
                data = json.loads(blob)
            except json.JSONDecodeError as exc:
                errors.append(f"{rel}: invalid JSON-LD ({exc})")
                continue
            graph = data.get("@graph", [data])
            types = []
            faq_ok = False
            agent_ok = False
            for node in graph:
                node_type = node.get("@type")
                types.extend(node_type if isinstance(node_type, list) else [node_type])
                if "RealEstateAgent" in (node_type if isinstance(node_type, list) else [node_type]) or "LocalBusiness" in (node_type if isinstance(node_type, list) else [node_type]):
                    agent_ok = True
                    if node.get("knowsLanguage") != ["English", "Spanish"]:
                        errors.append(f"{rel}: knowsLanguage mismatch")
                    if "LPT Realty" not in json.dumps(node):
                        errors.append(f"{rel}: LPT Realty missing from agent schema")
                    if "02145151" not in json.dumps(node):
                        errors.append(f"{rel}: DRE missing from agent schema")
                    if "streetAddress" in json.dumps(node):
                        errors.append(f"{rel}: streetAddress present")
                if node.get("@type") == "FAQPage":
                    faq_ok = True
                    for entity in node.get("mainEntity", []):
                        q = entity.get("name", "")
                        a = entity.get("acceptedAnswer", {}).get("text", "")
                        if q not in html or a not in html:
                            errors.append(f"{rel}: FAQ schema text not visible: {q}")
            if not agent_ok:
                errors.append(f"{rel}: missing RealEstateAgent/LocalBusiness")
            if not faq_ok:
                errors.append(f"{rel}: missing FAQPage")

        for contact in REQUIRED_CONTACT:
            if contact not in html:
                errors.append(f"{rel}: missing contact/detail {contact}")
        if "Call" not in html and "Llamar" not in html:
            errors.append(f"{rel}: missing above-the-fold call CTA")

        for pattern in FORBIDDEN:
            if re.search(pattern, html, flags=re.IGNORECASE):
                errors.append(f"{rel}: forbidden pattern {pattern}")

        for href in parser.hrefs + parser.srcs:
            local = resolve_local(page, href)
            if local is None:
                continue
            try:
                local.relative_to(ROOT)
            except ValueError:
                errors.append(f"{rel}: path escapes root: {href}")
                continue
            if not local.exists():
                errors.append(f"{rel}: broken local link {href} -> {local}")

        # Nested pages must use ../ for shared assets
        if page.parent != ROOT:
            if 'href="../styles.css"' not in html:
                errors.append(f"{rel}: nested CSS path should be ../styles.css")
            if 'src="../diego-adame-headshot.jpg"' not in html:
                errors.append(f"{rel}: nested headshot path should be ../diego-adame-headshot.jpg")

    for title, pages in titles.items():
        if len(pages) > 1:
            errors.append(f"duplicate title {title!r} on {pages}")
    for desc, pages in descriptions.items():
        if len(pages) > 1:
            errors.append(f"duplicate description on {pages}")

    sitemap = ROOT / "sitemap.xml"
    robots = ROOT / "robots.txt"
    if not sitemap.exists():
        errors.append("missing sitemap.xml")
    else:
        tree = ET.parse(sitemap)
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [el.text for el in tree.findall("sm:url/sm:loc", ns)]
        lastmods = [el.text for el in tree.findall("sm:url/sm:lastmod", ns)]
        expected = [
            f"{SITE}/",
            f"{SITE}/los-angeles-realtor/",
            f"{SITE}/realtor-en-espanol-los-angeles/",
            f"{SITE}/free-home-value-los-angeles/",
            f"{SITE}/first-time-buyer-duplex-los-angeles/",
            f"{SITE}/north-hollywood-realtor/",
            f"{SITE}/pico-rivera-realtor/",
            f"{SITE}/whittier-downey-montebello-realtor/",
        ]
        if locs != expected:
            errors.append(f"sitemap locs mismatch: {locs}")
        if any(mod != "2026-12-22" for mod in lastmods) or len(lastmods) != len(expected):
            errors.append(f"sitemap lastmod mismatch: {lastmods}")
    if not robots.exists():
        errors.append("missing robots.txt")
    else:
        robots_text = robots.read_text(encoding="utf-8")
        if f"Sitemap: {SITE}/sitemap.xml" not in robots_text:
            errors.append("robots.txt missing sitemap reference")

    # Constraint scan across site files
    for path in list(ROOT.rglob("*.html")) + [ROOT / "sitemap.xml", ROOT / "robots.txt", ROOT / "README.md"]:
        if "scripts" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for pattern in FORBIDDEN:
            if re.search(pattern, text, flags=re.IGNORECASE):
                errors.append(f"{path.relative_to(ROOT)}: forbidden pattern {pattern}")

    if errors:
        print("VERIFY FAILED")
        for err in errors:
            print(f"- {err}")
        return 1
    print(f"VERIFY OK: {len(PAGES)} pages, sitemap, robots, JSON-LD, links, and constraints")
    return 0


if __name__ == "__main__":
    sys.exit(main())
