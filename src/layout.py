"""Shared layout, navigation, helpers, and HTML rendering for PS5 Hacks Guide."""

from __future__ import annotations

import html
import json
import os
import re
from dataclasses import dataclass

SITE_NAME = "PS5 Hacks Guide"
SITE_URL = os.environ.get("PS5HACKS_SITE_URL", "https://ps5hacks.com").rstrip("/")
LASTMOD = "2026-12-26"
OG_IMAGE_URL = f"{SITE_URL}/assets/og-card.png"
OG_IMAGE_ALT = "PS5 Hacks Guide — PlayStation 5 Jailbreak, HEN, Homebrew Enabler & FPKG Guide (1.00–14.42)"
DEFAULT_KEYWORDS = [
    "PS5",
    "PlayStation 5",
    "PS5 jailbreak",
    "PS5 HEN",
    "PS5 homebrew",
    "PS5 homebrew enabler",
    "PS5 FPKG",
    "PS5 guide",
    "kstuff-ng",
    "nanoDNS",
    "ShadowMount+",
    "BFpilot",
    "PS5 Payload Manager",
    "WebKit Autoloader",
    "UMTX2",
    "ReLapse",
    "ElNino",
]


@dataclass(frozen=True)
class NavItem:
    slug: str
    title: str
    short_title: str | None = None
    badge: str | None = None


@dataclass(frozen=True)
class NavGroup:
    label: str
    items: tuple[NavItem, ...]


NAV_GROUPS: tuple[NavGroup, ...] = (
    NavGroup(
        "Guide",
        (
            NavItem("index.html", "Home"),
            NavItem("key-information.html", "Key Information"),
            NavItem("get-started.html", "Get Started"),
            NavItem("blocking-updates.html", "Blocking Updates"),
        ),
    ),
    NavGroup(
        "Exploit Paths",
        (
            NavItem("webkit-umtx.html", "WebKit + UMTX", badge="1.00–5.50"),
            NavItem("webkit-relapse.html", "WebKit + ReLapse", badge="6.00–13.60"),
            NavItem("webkit-elnino.html", "WebKit + ElNino", badge="14.00–14.42"),
            NavItem("y2jb.html", "Y2JB Autoloader (Alt)", badge="4.03–13.60"),
            NavItem("lua-exploit.html", "Lua Autoloader (Alt)", badge="2.00–12.70+"),
        ),
    ),
    NavGroup(
        "Homebrew & Setup",
        (
            NavItem("core-payloads.html", "nanoDNS & kstuff-ng"),
            NavItem("finalizing-setup.html", "ShadowMount+ & BFpilot"),
        ),
    ),
    NavGroup(
        "Extras & Reference",
        (
            NavItem("payload-manager.html", "PS5 Payload Manager"),
            NavItem("rest-mode-maintenance.html", "Rest Mode & Maintenance"),
            NavItem("emulators.html", "Emulators"),
            NavItem("recommended-gear.html", "Recommended Gear"),
            NavItem("faq.html", "FAQ"),
            NavItem("troubleshooting.html", "Troubleshooting"),
            NavItem("glossary.html", "Glossary"),
            NavItem("site-navigation.html", "Site Navigation"),
            NavItem("credits.html", "Credits"),
        ),
    ),
)

FLAT_NAV: list[tuple[str, NavItem]] = [
    (group.label, item) for group in NAV_GROUPS for item in group.items
]

NAV_INDEX: dict[str, int] = {item.slug: idx for idx, (_, item) in enumerate(FLAT_NAV)}


# --- Inline SVG icons (zero external dependencies) ---

PS5_LOGO_SVG = """<svg class="brand-mark" viewBox="0 0 32 32" fill="none" aria-hidden="true">
  <rect x="2" y="2" width="28" height="28" rx="7" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.6"/>
  <path d="M12.5 7.5C13.6 11 13.8 18.5 13 24.5H10.5C9.5 18.5 9.8 12.2 11.1 7.5H12.5Z" fill="currentColor"/>
  <path d="M19.5 7.5C18.4 11 18.2 18.5 19 24.5H21.5C22.5 18.5 22.2 12.2 20.9 7.5H19.5Z" fill="currentColor"/>
  <rect x="14.7" y="9" width="2.6" height="15.5" rx="1.2" fill="currentColor" fill-opacity="0.82"/>
</svg>"""

HERO_EMBLEM_SVG = """<svg viewBox="0 0 160 160" width="148" height="148" fill="none" aria-hidden="true">
  <defs>
    <linearGradient id="ps5Plate" x1="0" y1="0" x2="160" y2="160" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#e8edf5"/>
      <stop offset="100%" stop-color="#b8c4d9"/>
    </linearGradient>
    <linearGradient id="ps5Glow" x1="80" y1="16" x2="80" y2="138" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#6cb6ff"/>
      <stop offset="55%" stop-color="#0070d1"/>
      <stop offset="100%" stop-color="#00439c"/>
    </linearGradient>
  </defs>
  <rect x="12" y="12" width="136" height="136" rx="30" fill="url(#ps5Glow)" fill-opacity="0.14" stroke="url(#ps5Glow)" stroke-width="1.5" stroke-opacity="0.4"/>
  <!-- Console core -->
  <path d="M68 28H92L96 134H64L68 28Z" fill="#18202c"/>
  <!-- Light bar -->
  <path d="M67 30L64 106" stroke="#6cb6ff" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M93 30L96 106" stroke="#6cb6ff" stroke-width="2.5" stroke-linecap="round"/>
  <!-- Side plates -->
  <path d="M61 24C51 54 49 94 53 136L66 134C62 96 63 58 68 27L61 24Z" fill="url(#ps5Plate)"/>
  <path d="M99 24C109 54 111 94 107 136L94 134C98 96 97 58 92 27L99 24Z" fill="url(#ps5Plate)"/>
  <!-- Base stand -->
  <ellipse cx="80" cy="136" rx="34" ry="5.5" fill="#18202c" fill-opacity="0.55"/>
</svg>"""

SEARCH_ICON = """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>"""

SUN_ICON = """<svg class="icon-sun" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>"""

MOON_ICON = """<svg class="icon-moon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>"""

MENU_ICON = """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="18" y2="18"/></svg>"""

CALLOUT_ICONS: dict[str, str] = {
    "tip": "✓",
    "continue": "→",
    "info": "i",
    "warning": "!",
    "danger": "×",
}


# --- Content helper builders ---

def callout(kind: str, title: str, body: str) -> str:
    icon = CALLOUT_ICONS.get(kind, "i")
    return (
        f'<div class="callout {html.escape(kind)}">'
        f'<div class="callout-title"><span aria-hidden="true">{icon}</span> {html.escape(title)}</div>'
        f"{body}"
        f"</div>"
    )


def continue_box(href: str, label: str, note: str = "") -> str:
    extra = f" {note}" if note else ""
    return callout(
        "continue",
        "Continue",
        f'<p>Continue to <a href="{html.escape(href)}">{html.escape(label)}</a>.{extra}</p>',
    )


def obf_email(
    user: str = "info", domain: str = "ps5hacks.com", label: str | None = None
) -> str:
    u = html.escape(user, quote=True)
    d = html.escape(domain, quote=True)
    if label is not None:
        return (
            f'<a class="obf-mail" href="#" data-u="{u}" data-d="{d}" '
            f'data-keep-label="true" rel="nofollow">{html.escape(label)}</a>'
        )
    d_dots = html.escape(domain.replace(".", " [dot] "))
    return (
        f'<a class="obf-mail" href="#" data-u="{u}" data-d="{d}" '
        f'rel="nofollow">{html.escape(user)} [at] {d_dots}</a>'
    )


AFFILIATE_LINKS: dict[str, tuple[str, str]] = {
    "ssd": ("https://link.amazon/B0168rIGK", "external USB SSD"),
    "nvme": ("https://link.amazon/B093YA68u", "internal PS5 M.2 NVMe SSD"),
    "heatsink": ("https://link.amazon/B086OTwMF", "PS5 M.2 NVMe heatsink"),
    "usb": ("https://link.amazon/B01QgNNm9", "USB flash drive"),
    "esp": ("https://link.amazon/B0gXAQBP2", "ESP32 board"),
    "rpi": ("https://link.amazon/B09140myT", "Raspberry Pi"),
    "cat6": ("https://link.amazon/B0i2JhvC1", "Cat6 Ethernet cable"),
}


def affiliate_link(key: str, label: str | None = None) -> str:
    url, default_label = AFFILIATE_LINKS[key]
    text = default_label if label is None else label
    return (
        f'<a class="aff-link" href="{html.escape(url, quote=True)}" '
        f'target="_blank" rel="nofollow sponsored noopener noreferrer">'
        f"{html.escape(text)}</a>"
    )


def gear_card(
    key: str,
    title: str,
    badge_text: str,
    badge_cls: str,
    desc: str,
    cta_label: str = "View on Amazon →",
) -> str:
    url, _ = AFFILIATE_LINKS[key]
    return (
        '<div class="gear-card">'
        '<div class="gear-card-head">'
        f"<strong>{html.escape(title)}</strong>"
        f'<span class="status-badge {html.escape(badge_cls)}">{html.escape(badge_text)}</span>'
        "</div>"
        f"<p>{html.escape(desc)}</p>"
        f'<a class="btn btn-secondary gear-cta" href="{html.escape(url, quote=True)}" '
        f'target="_blank" rel="nofollow sponsored noopener noreferrer">'
        f"{html.escape(cta_label)}</a>"
        "</div>"
    )


def ps_btn(label: str) -> str:
    cls_map = {
        "×": "cross",
        "○": "circle",
        "△": "triangle",
        "□": "square",
    }
    if label in cls_map:
        return f'<span class="ps-btn {cls_map[label]}">{html.escape(label)}</span>'
    return f'<span class="ps-btn rect">{html.escape(label)}</span>'


def code_block(code: str, lang: str = "bash") -> str:
    return (
        f'<div class="code-wrap">'
        f'<div class="code-header"><span>{html.escape(lang)}</span>'
        f'<button type="button" class="copy-btn">Copy</button></div>'
        f'<pre><code>{html.escape(code.strip())}</code></pre>'
        f"</div>"
    )


def tabs(group_id: str, items: list[tuple[str, str, str]]) -> str:
    """items: list of (tab_key, label, html_body)."""
    btns = []
    panels = []
    for idx, (key, label, body) in enumerate(items):
        active = " active" if idx == 0 else ""
        selected = "true" if idx == 0 else "false"
        sync_attr = f' data-sync="{html.escape(key)}"' if key in ("win", "mac", "linux", "python") else ""
        btns.append(
            f'<button type="button" class="tab-btn{active}" role="tab" '
            f'aria-selected="{selected}" data-tab="{html.escape(key)}"{sync_attr}>'
            f"{html.escape(label)}</button>"
        )
        panels.append(
            f'<div class="tab-panel{active}" role="tabpanel" data-tab="{html.escape(key)}">'
            f"{body}</div>"
        )
    return (
        f'<div class="tabs" id="tabs-{html.escape(group_id)}">'
        f'<div class="tab-list" role="tablist">{"".join(btns)}</div>'
        f'{"".join(panels)}'
        f"</div>"
    )


def faq_item(question: str, answer_html: str) -> str:
    return (
        f'<details class="faq-item">'
        f"<summary>{html.escape(question)}</summary>"
        f'<div class="faq-body">{answer_html}</div>'
        f"</details>"
    )


def path_card(href: str, title: str, badge_text: str, badge_cls: str, desc: str) -> str:
    return (
        f'<a class="path-card" href="{html.escape(href)}">'
        f'<div class="path-card-head">'
        f"<strong>{html.escape(title)}</strong>"
        f'<span class="status-badge {html.escape(badge_cls)}">{html.escape(badge_text)}</span>'
        f"</div>"
        f"<p>{html.escape(desc)}</p>"
        f"</a>"
    )


# --- Heading processing, TOC extraction & search indexing ---

def slugify(text: str) -> str:
    plain = re.sub(r"<[^>]+>", "", text)
    plain = html.unescape(plain).lower()
    plain = re.sub(r"[^a-z0-9\s-]", "", plain)
    plain = re.sub(r"[\s-]+", "-", plain).strip("-")
    return plain or "section"


def strip_html(raw: str) -> str:
    text = re.sub(r"<script[\s\S]*?</script>", " ", raw, flags=re.I)
    text = re.sub(r"<style[\s\S]*?</style>", " ", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


_HEADING_RE = re.compile(r"<(h[23])([^>]*)>([\s\S]*?)</\1>", re.I)
_ID_ATTR_RE = re.compile(r'\bid="([^"]+)"')


def process_headings(body_html: str) -> tuple[str, list[tuple[int, str, str]]]:
    """Ensure every h2/h3 has a unique id and anchor link; return (html, toc)."""
    used: dict[str, int] = {}
    toc: list[tuple[int, str, str]] = []

    def repl(match: re.Match[str]) -> str:
        tag = match.group(1).lower()
        attrs = match.group(2)
        inner = match.group(3)
        level = 2 if tag == "h2" else 3
        plain = strip_html(inner)

        existing = _ID_ATTR_RE.search(attrs)
        if existing:
            hid = existing.group(1)
        else:
            base = slugify(plain)
            count = used.get(base, 0)
            used[base] = count + 1
            hid = base if count == 0 else f"{base}-{count}"
            attrs = f'{attrs} id="{hid}"'

        toc.append((level, hid, plain))
        anchor = f'<a class="header-anchor" href="#{hid}" aria-label="Permalink to {html.escape(plain)}">#</a>'
        return f"<{tag}{attrs}>{inner}{anchor}</{tag}>"

    processed = _HEADING_RE.sub(repl, body_html)
    return processed, toc


def extract_search_entries(
    slug: str, page_title: str, processed_html: str
) -> list[dict[str, str]]:
    """Split page HTML by h2/h3 into compact search index entries."""
    parts = re.split(r'(<h[23][^>]*id="[^"]+"[^>]*>[\s\S]*?</h[23]>)', processed_html)
    entries: list[dict[str, str]] = []

    intro = strip_html(parts[0])
    if intro:
        entries.append(
            {
                "title": page_title,
                "heading": page_title,
                "url": slug,
                "text": intro[:320],
            }
        )

    for i in range(1, len(parts), 2):
        h_html = parts[i]
        section_html = parts[i + 1] if i + 1 < len(parts) else ""
        id_m = _ID_ATTR_RE.search(h_html)
        hid = id_m.group(1) if id_m else ""
        h_text = strip_html(re.sub(r'<a class="header-anchor"[\s\S]*?</a>', "", h_html))
        body_text = strip_html(section_html)
        url = f"{slug}#{hid}" if hid else slug
        entries.append(
            {
                "title": page_title,
                "heading": h_text,
                "url": url,
                "text": body_text[:360],
            }
        )

    return entries


# --- Full page renderer ---

def _render_sidebar(active_slug: str) -> str:
    groups_html = []
    for group in NAV_GROUPS:
        items_html = []
        for item in group.items:
            cls = "sidebar-link active" if item.slug == active_slug else "sidebar-link"
            aria = ' aria-current="page"' if item.slug == active_slug else ""
            badge = f'<span class="sidebar-sub">{html.escape(item.badge)}</span>' if item.badge else ""
            items_html.append(
                f'<li><a class="{cls}" href="{html.escape(item.slug)}"{aria}>'
                f"<span>{html.escape(item.title)}</span>{badge}</a></li>"
            )
        groups_html.append(
            f'<div class="sidebar-group">'
            f'<h2 class="sidebar-group-title">{html.escape(group.label)}</h2>'
            f'<ul class="sidebar-list">{"".join(items_html)}</ul>'
            f"</div>"
        )
    return "".join(groups_html)


def _render_navbar(active_slug: str) -> str:
    top_links = [
        ("get-started.html", "Guide"),
        ("faq.html", "FAQ"),
        ("troubleshooting.html", "Troubleshooting"),
        ("glossary.html", "Glossary"),
        ("site-navigation.html", "Site Nav"),
        ("credits.html", "Credits"),
    ]
    guide_group = {
        "index.html",
        "key-information.html",
        "get-started.html",
        "blocking-updates.html",
        "webkit-umtx.html",
        "webkit-relapse.html",
        "webkit-elnino.html",
        "y2jb.html",
        "lua-exploit.html",
        "core-payloads.html",
        "finalizing-setup.html",
    }
    links_html = []
    for href, label in top_links:
        is_active = active_slug == href or (href == "get-started.html" and active_slug in guide_group)
        cls = "nav-link active" if is_active else "nav-link"
        links_html.append(f'<li><a class="{cls}" href="{href}">{html.escape(label)}</a></li>')

    return f"""<header class="navbar">
  <div class="nav-left">
    <button type="button" id="sidebar-toggle" class="sidebar-toggle" aria-label="Toggle navigation menu" aria-expanded="false">
      {MENU_ICON}
    </button>
    <a class="brand" href="index.html">
      {PS5_LOGO_SVG}
      <span>PS5 Hacks Guide</span>
    </a>
  </div>
  <div class="nav-right">
    <nav aria-label="Primary navigation">
      <ul class="nav-links">
        {"".join(links_html)}
      </ul>
    </nav>
    <button type="button" id="search-trigger" class="search-trigger" aria-label="Search guide (Ctrl+K)">
      {SEARCH_ICON}
      <span class="search-text">Search</span>
      <kbd class="search-kbd">Ctrl+K</kbd>
    </button>
    <button type="button" id="theme-toggle" class="theme-toggle" aria-label="Toggle color theme">
      {SUN_ICON}{MOON_ICON}
    </button>
  </div>
</header>"""


PAGE_FLOW: dict[str, tuple[tuple[str, str] | None, tuple[str, str] | None]] = {
    "index.html": (None, ("key-information.html", "Key Information")),
    "key-information.html": (("index.html", "Home"), ("get-started.html", "Get Started")),
    "get-started.html": (("key-information.html", "Key Information"), ("blocking-updates.html", "Blocking Updates")),
    "blocking-updates.html": (("get-started.html", "Get Started"), None),
    "webkit-umtx.html": (("blocking-updates.html", "Blocking Updates"), ("core-payloads.html", "nanoDNS & kstuff-ng")),
    "webkit-relapse.html": (("blocking-updates.html", "Blocking Updates"), ("core-payloads.html", "nanoDNS & kstuff-ng")),
    "webkit-elnino.html": (("blocking-updates.html", "Blocking Updates"), ("core-payloads.html", "nanoDNS & kstuff-ng")),
    "y2jb.html": (("blocking-updates.html", "Blocking Updates"), ("core-payloads.html", "nanoDNS & kstuff-ng")),
    "lua-exploit.html": (("blocking-updates.html", "Blocking Updates"), ("core-payloads.html", "nanoDNS & kstuff-ng")),
    "core-payloads.html": (("blocking-updates.html", "Blocking Updates"), ("finalizing-setup.html", "ShadowMount+ & BFpilot")),
    "finalizing-setup.html": (("core-payloads.html", "nanoDNS & kstuff-ng"), None),
}


def _render_prev_next(active_slug: str) -> str:
    flow = PAGE_FLOW.get(active_slug)
    if flow is None:
        return ""
    prev_pair, next_pair = flow
    prev_html = ""
    next_html = ""
    if prev_pair is not None:
        p_slug, p_title = prev_pair
        prev_html = (
            f'<a class="page-nav-link prev" href="{html.escape(p_slug)}">'
            f'<span class="page-nav-dir">← Previous</span>'
            f'<span class="page-nav-title">{html.escape(p_title)}</span>'
            f"</a>"
        )
    if next_pair is not None:
        n_slug, n_title = next_pair
        next_html = (
            f'<a class="page-nav-link next" href="{html.escape(n_slug)}">'
            f'<span class="page-nav-dir">Next →</span>'
            f'<span class="page-nav-title">{html.escape(n_title)}</span>'
            f"</a>"
        )
    return f'<nav class="page-nav" id="page-nav" aria-label="Guide steps">{prev_html}{next_html}</nav>'


def _render_toc(toc: list[tuple[int, str, str]]) -> str:
    if not toc:
        return ""
    items = "".join(
        f'<li><a class="toc-link depth-{level}" href="#{html.escape(hid)}">{html.escape(text)}</a></li>'
        for level, hid, text in toc
    )
    return (
        f'<aside class="toc" aria-label="On this page">'
        f'<div class="toc-title">On this page</div>'
        f'<ul class="toc-list">{items}</ul>'
        f"</aside>"
    )


_FAQ_RE = re.compile(
    r'<details class="faq-item">\s*<summary>([\s\S]*?)</summary>\s*<div class="faq-body">([\s\S]*?)</div>\s*</details>',
    re.I,
)
_GLOSSARY_RE = re.compile(r"<dt>([\s\S]*?)</dt>\s*<dd>([\s\S]*?)</dd>", re.I)


def canonical_url_for(slug: str) -> str:
    return f"{SITE_URL}/" if slug == "index.html" else f"{SITE_URL}/{slug}"


def _build_json_ld(
    slug: str,
    page_title: str,
    full_title: str,
    description: str,
    keywords: list[str],
    schema_type: str,
    section_label: str | None,
    toc: list[tuple[int, str, str]],
    processed_body: str,
    is_home: bool,
) -> str:
    url = canonical_url_for(slug)
    graph: list[dict] = []

    if is_home:
        graph.append(
            {
                "@type": "WebSite",
                "@id": f"{SITE_URL}/#website",
                "url": f"{SITE_URL}/",
                "name": SITE_NAME,
                "description": description,
                "inLanguage": "en",
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": f"{SITE_URL}/site-navigation.html?q={{search_term_string}}",
                    "query-input": "required name=search_term_string",
                },
            }
        )
        graph.append(
            {
                "@type": "TechArticle",
                "@id": f"{url}#article",
                "headline": full_title,
                "description": description,
                "url": url,
                "image": OG_IMAGE_URL,
                "inLanguage": "en",
                "dateModified": LASTMOD,
                "keywords": ", ".join(keywords),
                "author": {"@type": "Organization", "name": SITE_NAME},
                "publisher": {"@type": "Organization", "name": SITE_NAME},
                "mainEntityOfPage": {"@type": "WebPage", "@id": url},
                "about": [
                    {"@type": "Thing", "name": "PlayStation 5"},
                    {"@type": "Thing", "name": "PS5 Jailbreak"},
                    {"@type": "Thing", "name": "PS5 Homebrew"},
                    {"@type": "Thing", "name": "Homebrew Enabler (HEN)"},
                    {"@type": "Thing", "name": "FPKG"},
                ],
            }
        )
    else:
        crumbs = [
            {
                "@type": "ListItem",
                "position": 1,
                "name": "Home",
                "item": f"{SITE_URL}/",
            }
        ]
        pos = 2
        if section_label:
            crumbs.append(
                {
                    "@type": "ListItem",
                    "position": pos,
                    "name": section_label,
                    "item": f"{SITE_URL}/site-navigation.html",
                }
            )
            pos += 1
        crumbs.append(
            {
                "@type": "ListItem",
                "position": pos,
                "name": page_title,
                "item": url,
            }
        )
        graph.append(
            {
                "@type": "BreadcrumbList",
                "@id": f"{url}#breadcrumb",
                "itemListElement": crumbs,
            }
        )

        if schema_type == "FAQPage":
            faq_entities = []
            for q_raw, a_raw in _FAQ_RE.findall(processed_body):
                q_text = strip_html(q_raw)
                a_text = strip_html(a_raw)
                if q_text and a_text:
                    faq_entities.append(
                        {
                            "@type": "Question",
                            "name": q_text,
                            "acceptedAnswer": {
                                "@type": "Answer",
                                "text": a_text,
                            },
                        }
                    )
            graph.append(
                {
                    "@type": "FAQPage",
                    "@id": f"{url}#faq",
                    "name": full_title,
                    "description": description,
                    "url": url,
                    "inLanguage": "en",
                    "dateModified": LASTMOD,
                    "mainEntity": faq_entities,
                }
            )
        elif schema_type == "HowTo":
            steps = [
                {
                    "@type": "HowToStep",
                    "position": i + 1,
                    "name": h_text,
                    "url": f"{url}#{h_id}",
                }
                for i, (lvl, h_id, h_text) in enumerate(
                    [entry for entry in toc if entry[0] == 2]
                )
            ]
            howto: dict = {
                "@type": "HowTo",
                "@id": f"{url}#howto",
                "name": full_title,
                "description": description,
                "image": OG_IMAGE_URL,
                "url": url,
                "inLanguage": "en",
                "dateModified": LASTMOD,
                "keywords": ", ".join(keywords),
            }
            if steps:
                howto["step"] = steps
            graph.append(howto)
        elif schema_type == "DefinedTermSet":
            terms = [
                {
                    "@type": "DefinedTerm",
                    "name": strip_html(dt_raw),
                    "description": strip_html(dd_raw),
                }
                for dt_raw, dd_raw in _GLOSSARY_RE.findall(processed_body)
            ]
            graph.append(
                {
                    "@type": "DefinedTermSet",
                    "@id": f"{url}#glossary",
                    "name": full_title,
                    "description": description,
                    "url": url,
                    "inLanguage": "en",
                    "hasDefinedTerm": terms,
                }
            )
        else:
            graph.append(
                {
                    "@type": "TechArticle",
                    "@id": f"{url}#article",
                    "headline": full_title,
                    "description": description,
                    "url": url,
                    "image": OG_IMAGE_URL,
                    "inLanguage": "en",
                    "dateModified": LASTMOD,
                    "keywords": ", ".join(keywords),
                    "author": {"@type": "Organization", "name": SITE_NAME},
                    "publisher": {"@type": "Organization", "name": SITE_NAME},
                    "mainEntityOfPage": {"@type": "WebPage", "@id": url},
                }
            )

    payload = {"@context": "https://schema.org", "@graph": graph}
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace(
        "</", "<\\/"
    )


def render_page(
    slug: str,
    title: str,
    description: str,
    body_html: str,
    section_label: str | None = None,
    is_home: bool = False,
    seo_title: str | None = None,
    keywords: list[str] | None = None,
    schema_type: str = "TechArticle",
    robots_meta: str = "index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1",
    show_updated: bool = False,
    include_canonical: bool = True,
) -> tuple[str, list[dict[str, str]]]:
    """Render a complete standalone HTML page and return (html_string, search_entries)."""
    processed_body, toc = process_headings(body_html)
    search_entries = extract_search_entries(slug, title, processed_body)

    if seo_title:
        full_title = seo_title
    elif is_home:
        full_title = f"{SITE_NAME} — PlayStation 5 Jailbreak, HEN, Homebrew & FPKG Guide"
    else:
        full_title = f"{title} — PS5 Jailbreak & Homebrew Guide | {SITE_NAME}"

    page_keywords = keywords if keywords else DEFAULT_KEYWORDS
    keywords_str = ", ".join(page_keywords)
    canonical = canonical_url_for(slug)
    og_type = "website" if is_home else "article"
    canonical_tag = (
        f'  <link rel="canonical" href="{html.escape(canonical)}">\n'
        if include_canonical
        else ""
    )
    modified_tag = (
        f'  <meta property="article:modified_time" content="{LASTMOD}">\n'
        if not is_home
        else ""
    )
    json_ld = _build_json_ld(
        slug=slug,
        page_title=title,
        full_title=full_title,
        description=description,
        keywords=page_keywords,
        schema_type=schema_type,
        section_label=section_label,
        toc=toc,
        processed_body=processed_body,
        is_home=is_home,
    )

    heading_block = ""
    if not is_home:
        if section_label:
            crumb_html = (
                f'<nav class="breadcrumb" aria-label="Breadcrumb">'
                f'<a href="index.html">Home</a>'
                f'<span class="sep" aria-hidden="true">›</span>'
                f'<a href="site-navigation.html">{html.escape(section_label)}</a>'
                f'<span class="sep" aria-hidden="true">›</span>'
                f'<span aria-current="page">{html.escape(title)}</span>'
                f"</nav>"
            )
        else:
            crumb_html = (
                f'<nav class="breadcrumb" aria-label="Breadcrumb">'
                f'<a href="index.html">Home</a>'
                f'<span class="sep" aria-hidden="true">›</span>'
                f'<span aria-current="page">{html.escape(title)}</span>'
                f"</nav>"
            )
        updated_html = (
            '<p class="doc-meta">Last updated December 26, 2026 · PS5, PS5 Slim &amp; PS5 Pro (1.00 – 14.42)</p>'
            if show_updated
            else ""
        )
        heading_block = f"{crumb_html}<h1>{html.escape(title)}</h1>{updated_html}"

    doc_html = f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(full_title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <meta name="keywords" content="{html.escape(keywords_str)}">
  <meta name="robots" content="{html.escape(robots_meta)}">
  <meta name="theme-color" content="#0066cc">
  <meta name="theme-color" content="#161a1f" media="(prefers-color-scheme: dark)">
{canonical_tag}  <link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
  <link rel="manifest" href="site.webmanifest">
  <meta property="og:type" content="{og_type}">
{modified_tag}  <meta property="og:site_name" content="{html.escape(SITE_NAME)}">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{html.escape(full_title)}">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:url" content="{html.escape(canonical)}">
  <meta property="og:image" content="{html.escape(OG_IMAGE_URL)}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{html.escape(OG_IMAGE_ALT)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(full_title)}">
  <meta name="twitter:description" content="{html.escape(description)}">
  <meta name="twitter:image" content="{html.escape(OG_IMAGE_URL)}">
  <meta name="twitter:image:alt" content="{html.escape(OG_IMAGE_ALT)}">
  <link rel="stylesheet" href="assets/styles.css">
  <script type="application/ld+json">{json_ld}</script>
  <script>
    (function () {{
      try {{
        var saved = localStorage.getItem("ps5hacks-theme");
        var theme = saved || (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
        document.documentElement.setAttribute("data-theme", theme);
      }} catch (e) {{}}
    }})();
  </script>
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to content</a>
  {_render_navbar(slug)}
  <div class="page-shell">
    <div id="sidebar-backdrop" class="sidebar-backdrop" aria-hidden="true"></div>
    <aside id="sidebar" class="sidebar" aria-label="Guide sidebar">
      {_render_sidebar(slug)}
    </aside>
    <div class="main-wrapper">
      <main id="main-content" class="content" data-page="{html.escape(slug)}">
        {heading_block}
        {processed_body}
        {_render_prev_next(slug)}
        <footer class="doc-footer">
          <span>Independent educational PS5 homebrew documentation · No piracy or copyrighted files hosted</span>
          <span>{obf_email()} · <a href="privacy-policy.html">Privacy Policy</a> · <a href="credits.html">Credits</a></span>
          <span class="footer-disclosure">As an Amazon Associate I earn from qualifying purchases.</span>
        </footer>
      </main>
      {_render_toc(toc)}
    </div>
  </div>

  <div id="search-modal" class="search-modal" role="dialog" aria-modal="true" aria-label="Search PS5 Hacks Guide">
    <div class="search-dialog">
      <div class="search-input-wrap">
        {SEARCH_ICON}
        <input id="search-input" class="search-input" type="search" placeholder="Search guides, exploits, firmware, errors…" autocomplete="off">
        <button type="button" id="search-esc" class="search-esc">ESC</button>
      </div>
      <div id="search-results" class="search-results"></div>
      <div class="search-footer">
        <span><kbd>↑</kbd> <kbd>↓</kbd> Navigate</span>
        <span><kbd>Enter</kbd> Open</span>
        <span><kbd>Esc</kbd> Close</span>
      </div>
    </div>
  </div>

  <script src="assets/search-index.js"></script>
  <script src="assets/app.js"></script>
</body>
</html>
"""
    return doc_html, search_entries
