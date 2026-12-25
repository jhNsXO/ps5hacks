#!/usr/bin/env python3
"""Zero-dependency static site generator, SEO emitter, and validator for PS5 Hacks Guide."""

from __future__ import annotations

import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.layout import (
    LASTMOD,
    NAV_GROUPS,
    SITE_URL,
    canonical_url_for,
    render_page,
)
from src.pages_exploits import PAGES_EXPLOITS
from src.pages_guide import PAGES_GUIDE
from src.pages_reference import PAGE_404, PAGES_REFERENCE

ALL_PAGES = PAGES_GUIDE + PAGES_EXPLOITS + PAGES_REFERENCE

_HREF_RE = re.compile(r'href="([^"]+)"')
_ID_RE = re.compile(r'\bid="([^"]+)"')
_JSONLD_RE = re.compile(
    r'<script type="application/ld\+json">([\s\S]*?)</script>', re.I
)


def build_sitemap_xml(pages: list[dict]) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for page in pages:
        loc = html.escape(canonical_url_for(page["slug"]))
        changefreq = page.get("changefreq", "weekly")
        priority = f'{float(page.get("priority", 0.7)):.2f}'
        lines.append("  <url>")
        lines.append(f"    <loc>{loc}</loc>")
        lines.append(f"    <lastmod>{LASTMOD}</lastmod>")
        lines.append(f"    <changefreq>{changefreq}</changefreq>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def build_robots_txt() -> str:
    return (
        "User-agent: *\n"
        "Allow: /\n"
        "\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
    )


def validate_site(
    written_pages: dict[str, str],
    sitemap_xml: str,
    extra_pages: dict[str, str] | None = None,
) -> list[str]:
    """Verify pages, internal links/anchors, SEO meta tags, JSON-LD, sitemap, and assets."""
    errors: list[str] = []
    extra_pages = extra_pages or {}
    all_checked = {**written_pages, **extra_pages}

    expected_slugs = {item.slug for group in NAV_GROUPS for item in group.items}
    missing = expected_slugs - set(written_pages.keys())
    for m in sorted(missing):
        errors.append(f"Missing expected page from NAV_GROUPS: {m}")

    page_ids: dict[str, set[str]] = {
        slug: set(_ID_RE.findall(content)) for slug, content in all_checked.items()
    }

    for slug, content in all_checked.items():
        is_extra = slug in extra_pages
        # Internal link & anchor checks
        for href in _HREF_RE.findall(content):
            if href.startswith(("http://", "https://", "mailto:", "tel:", "javascript:")):
                continue
            if href.startswith("/"):
                errors.append(f"[{slug}] Root-relative link forbidden: {href}")
                continue
            if href.startswith("#"):
                target_id = href[1:]
                if target_id and target_id not in page_ids[slug]:
                    errors.append(f"[{slug}] Broken same-page anchor: {href}")
                continue

            if "#" in href:
                target_file, target_id = href.split("#", 1)
            else:
                target_file, target_id = href, ""

            if target_file.endswith(".html"):
                if target_file not in all_checked:
                    errors.append(f"[{slug}] Broken page link: {href}")
                elif target_id and target_id not in page_ids[target_file]:
                    errors.append(f"[{slug}] Broken anchor in target page: {href}")

        # Required SEO meta checks
        required_meta = [
            ("title", "<title>"),
            ("meta description", '<meta name="description"'),
            ("og:title", 'property="og:title"'),
            ("og:image", 'property="og:image"'),
            ("twitter:card", 'name="twitter:card"'),
        ]
        if not is_extra:
            required_meta.append(("canonical link", '<link rel="canonical"'))
        for label, needle in required_meta:
            if needle not in content:
                errors.append(f"[{slug}] Missing SEO element: {label}")

        # JSON-LD syntax check
        ld_blocks = _JSONLD_RE.findall(content)
        if not ld_blocks:
            errors.append(f"[{slug}] Missing JSON-LD structured data block")
        for idx, raw_json in enumerate(ld_blocks):
            try:
                parsed = json.loads(raw_json)
                if "@graph" not in parsed or not parsed["@graph"]:
                    errors.append(f"[{slug}] Empty JSON-LD @graph in block {idx}")
            except json.JSONDecodeError as exc:
                errors.append(f"[{slug}] Invalid JSON-LD block {idx}: {exc}")

    # Validate sitemap XML
    try:
        tree = ET.fromstring(sitemap_xml)
        locs = tree.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url")
        if len(locs) != len(written_pages):
            errors.append(
                f"sitemap.xml URL count ({len(locs)}) != page count ({len(written_pages)})"
            )
    except ET.ParseError as exc:
        errors.append(f"Invalid sitemap.xml: {exc}")

    # Required SEO files
    for rel in [
        "404.html",
        "robots.txt",
        "ads.txt",
        "site.webmanifest",
        "assets/favicon.svg",
        "assets/og-card.png",
    ]:
        if not (ROOT / rel).exists():
            errors.append(f"Missing required SEO asset: {rel}")

    return errors


def main() -> int:
    assets_dir = ROOT / "assets"
    assets_dir.mkdir(exist_ok=True)

    written_pages: dict[str, str] = {}
    search_index: list[dict[str, str]] = []

    for page in ALL_PAGES:
        doc_html, entries = render_page(
            slug=page["slug"],
            title=page["title"],
            description=page["description"],
            body_html=page["body"],
            section_label=page["section_label"],
            is_home=page["is_home"],
            seo_title=page.get("seo_title"),
            keywords=page.get("keywords"),
            schema_type=page.get("schema_type", "TechArticle"),
            show_updated=page.get("show_updated", False),
        )
        out_path = ROOT / page["slug"]
        out_path.write_text(doc_html, encoding="utf-8")
        written_pages[page["slug"]] = doc_html
        search_index.extend(entries)

    # Render standalone 404.html (excluded from sitemap.xml & search-index.js)
    extra_pages: dict[str, str] = {}
    html_404, _ = render_page(
        slug=PAGE_404["slug"],
        title=PAGE_404["title"],
        description=PAGE_404["description"],
        body_html=PAGE_404["body"],
        section_label=PAGE_404["section_label"],
        is_home=PAGE_404["is_home"],
        seo_title=PAGE_404.get("seo_title"),
        keywords=PAGE_404.get("keywords"),
        schema_type=PAGE_404.get("schema_type", "TechArticle"),
        robots_meta=PAGE_404.get("robots_meta", "noindex, follow"),
        include_canonical=False,
    )
    (ROOT / PAGE_404["slug"]).write_text(html_404, encoding="utf-8")
    extra_pages[PAGE_404["slug"]] = html_404

    # Emit JS search index so search works on file:// without CORS errors
    index_js = (
        "window.PS5_SEARCH_INDEX = "
        + json.dumps(search_index, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
    )
    (assets_dir / "search-index.js").write_text(index_js, encoding="utf-8")

    # Emit SEO files
    sitemap_xml = build_sitemap_xml(ALL_PAGES)
    (ROOT / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")
    (ROOT / "robots.txt").write_text(build_robots_txt(), encoding="utf-8")

    errors = validate_site(written_pages, sitemap_xml, extra_pages=extra_pages)
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"Build succeeded: {len(written_pages)} indexed HTML pages + {len(extra_pages)} extra (404.html), "
        f"{len(search_index)} search entries, sitemap.xml, robots.txt, "
        f"valid JSON-LD, 0 broken links."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
