"""The page shell: document head, site header and footer."""

import hashlib
import json
import re
from html import escape
from pathlib import Path

from components import PRIMARY_CTA, arrow, button

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
SITE_URL = 'https://www.pixeltec.ca'
# Organization structured data for search engines and AI answer engines. Add profile URLs (LinkedIn,
# Clutch, Behance) to sameAs once they exist.
ORGANIZATION = {
    '@context': 'https://schema.org',
    '@type': 'Organization',
    'name': 'Pixeltec',
    'url': SITE_URL + '/',
    'logo': SITE_URL + '/assets/favicon.svg',
    'email': 'hi@pixeltec.ca',
    'description': 'Design and engineering studio for brands, websites, business systems, GoHighLevel CRM, digital products and motion.',
    'sameAs': [],
}
DEFAULT_DESCRIPTION = (
    'Pixeltec is a design and technology studio for brands, digital products, business systems, '
    'web apps, and motion. Human thinking, thoughtfully built.'
)
LOGO = '<span class="logo-word">P<i>ix</i>ELTEC</span>'
# The home page plays a short intro once per browser tab. The head script decides before first paint;
# src/static/app.js lifts the loader, and CSS hides it on its own if the script never runs.
# Set by src/static/pixel.js on the page being left, so the next page starts under a solid cover that
# then pixel-dissolves away (the cover is drawn by CSS until the script takes over).
PIXEL_HEAD = '<script>try{if(sessionStorage.getItem("pixeltec-dissolve")&&!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("pixel-in")}catch(e){}</script>'
LOADER_HEAD = '<script>try{if(!sessionStorage.getItem("pixeltec-intro")&&!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("loading")}catch(e){}</script>'
LOADER = (
    '<div class="loader" aria-hidden="true"><div class="loader-words">'
    '<span class="pxw">SK<i>et</i>CH</span><span class="pxw">PI<i>xe</i>LS</span><span class="pxw">ID<i>ea</i>S</span></div>'
    '<div class="loader-count" role="presentation">'
    '<span class="col late"><i>&nbsp;</i><i>1</i></span>'
    '<span class="col">' + ''.join(f'<i>{d}</i>' for d in range(10)) + '<i>0</i></span>'
    '<span class="col">' + ''.join(f'<i>{d}</i>' for _ in range(10) for d in range(10)) + '<i>0</i></span>'
    '<b>%</b>'
    + '</div><p>Warming up the good ideas</p></div>'
)


def asset(path):
    """A site-relative URL for a file in src/static, with a version taken from its contents, so a
    browser never keeps an old stylesheet or script after a change."""
    data = (ROOT / 'src' / 'static' / path.lstrip('/')).read_bytes()
    return path + '?v=' + hashlib.sha1(data).hexdigest()[:8]


PAGES = []  # Routes rendered so far, in build order. Written to page-manifest.json.


def header(active):
    links = [
        ('Work', '/work/'),
        ('Services', '/services/'),
        ('Pricing', '/pricing/'),
        ('Studio', '/studio/'),
        ('Our process', '/process/'),
        ('Journal', '/journal/'),
    ]
    nav = ''.join(
        f'<a href="{url}"' + (' aria-current="page"' if active == url else '') + f'>{text}</a>'
        for text, url in links
    )
    return f'''
    <a class="skip" href="#main">Skip to content</a>
    <header class="site-header">
        <a class="logo" href="/" aria-label="Pixeltec home">{LOGO}</a>
        <nav aria-label="Main navigation" class="desktop-nav">
            {nav}
        </nav>
        {button(kind='nav-cta')}
        <button class="menu-toggle" aria-controls="mobile-menu" aria-expanded="false">Menu <span>+</span></button>
    </header>
    <nav id="mobile-menu" aria-label="Mobile navigation" hidden>
        {nav}
        <a href="/contact/">{PRIMARY_CTA} {arrow()}</a>
        <a href="/faq/">FAQs</a>
    </nav>
    '''


def footer():
    return f'''
    <footer>
        <div class="footer-main">
            <a class="logo" href="/" aria-label="Pixeltec home">{LOGO}</a>
            <p>Curious minds.<br>Good things in the making.</p>
            <div>
                <a href="/services/">Services</a>
                <a href="/pricing/">Pricing</a>
                <a href="/work/">Work</a>
                <a href="/studio/">Studio</a>
            </div>
            <div>
                <a href="/process/">Our process</a>
                <a href="/journal/">Journal</a>
                <a href="/contact/">Contact</a>
            </div>
            <div>
                <a href="/faq/">FAQs</a>
                <a href="/privacy/">Privacy</a>
                <a href="mailto:hi@pixeltec.ca">hi@pixeltec.ca {arrow()}</a>
            </div>
        </div>
        <div class="footer-bottom"><span>© <span data-year>2026</span> Pixeltec. A little human, a lot of possibility.</span>
            <button id="motion-toggle" aria-pressed="false">Motion: on</button>
            <a href="#top">Back to top ↑</a>
        </div>
        <div class="footer-mark" aria-hidden="true"><span class="logo-word">P<i>ix</i>ELTEC</span></div>
    </footer>
    '''


SECTIONS = {'services': 'Services', 'work': 'Work', 'journal': 'Journal'}


def breadcrumbs(slug, title):
    """BreadcrumbList structured data for a page below a section, such as /services/branding/."""
    parts = slug.strip('/').split('/') if slug else []
    if len(parts) < 2 or parts[0] not in SECTIONS:
        return []
    trail = [('Home', '/'), (SECTIONS[parts[0]], f'/{parts[0]}/'), (title, f'/{slug.strip("/")}/')]
    return [{
        '@context': 'https://schema.org',
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': name, 'item': SITE_URL + url}
            for i, (name, url) in enumerate(trail)
        ],
    }]


def json_ld(data):
    """A structured-data script tag. '</' is escaped so the JSON can never close the tag early."""
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + '</script>'


def page(slug, title, body, active='', theme='', desc=None, filename=None, noindex=False, full_title=False, schema=()):
    """Render one page into dist/.

    Newlines and indentation in templates are removed from the output, so a template line may only
    break between tags, never inside a run of text. Pass filename to write a file outside the
    route list, such as 404.html. full_title uses title as the whole <title> instead of adding
    " — Pixeltec"; schema is a list of structured-data dicts for the page.
    """
    url = '/' + slug.strip('/') + '/' if slug else '/'
    path = DIST / filename if filename else DIST / slug / 'index.html'
    path.parent.mkdir(parents=True, exist_ok=True)
    desc = escape(desc or DEFAULT_DESCRIPTION, quote=True)
    robots = '<meta name="robots" content="noindex">' if noindex else ''
    doc_title = escape(title if full_title else title + ' — Pixeltec', quote=True)
    canonical = '' if filename else f'<link rel="canonical" href="{SITE_URL}{url}">'
    structured = ''.join(json_ld(d) for d in ([ORGANIZATION] if not slug and not filename else []) + breadcrumbs(slug, title) + list(schema))
    # p5.brush re-inks the illustrations (src/static/ink.js). It must load before ink.js.
    brush = f'<script defer src="{asset("/assets/brush.js")}"></script>'
    html = f'''<!doctype html>
    <html lang="en">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width,initial-scale=1">
        <meta name="theme-color" content="#e7e7f7">
        <title>{doc_title}</title>
        <meta name="description" content="{desc}">
        {robots}
        {canonical}
        <meta property="og:title" content="{doc_title}">
        <meta property="og:description" content="{desc}">
        <link rel="icon" href="/assets/favicon.svg">
        {structured}
        <link rel="preload" href="{asset("/assets/hakimi.woff2")}" as="font" type="font/woff2" crossorigin>
        <link rel="stylesheet" href="{asset("/style.css")}">
        {brush}
        {LOADER_HEAD if theme == "home" else ""}
        {PIXEL_HEAD}
        <script defer src="{asset("/app.js")}"></script>
        <link rel="stylesheet" href="{asset("/motion.css")}"><link rel="stylesheet" href="{asset("/art.css")}">
        <script defer src="{asset("/motion.js")}"></script><script defer src="{asset("/art.js")}"></script><script defer src="{asset("/ink.js")}"></script><script defer src="{asset("/pixel.js")}"></script><script defer src="{asset("/mark.js")}"></script>
    </head>
    <body class="{theme}" id="top">{LOADER if theme == "home" else ""}{header(active)}<main id="main">{body}</main>{footer()}</body>
    </html>'''
    path.write_text(re.sub(r'\n\s*', '', html), encoding='utf-8')
    if not filename and not noindex:
        PAGES.append(url)
