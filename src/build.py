"""Regenerate dist/ from src/. Run with: python3 src/build.py"""

import json
import shutil

from layout import DIST, PAGES, ROOT, SITE_URL
from pages import contact, faq, home, journal, not_found, pricing, privacy, process, services, studio, work

STATIC = ROOT / 'src' / 'static'
PAGE_MODULES = (home, services, pricing, studio, process, work, faq, journal, contact, privacy, not_found)


def write_search_files():
    """robots.txt (open to search and AI crawlers) and a sitemap of every indexable page."""
    urls = ''.join(f'<url><loc>{SITE_URL}{route}</loc></url>' for route in PAGES)
    (DIST / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
        encoding='utf-8',
    )
    bots = ('GPTBot', 'ClaudeBot', 'PerplexityBot', '*')
    rules = ''.join(f'User-agent: {bot}\nAllow: /\n\n' for bot in bots)
    (DIST / 'robots.txt').write_text(rules + f'Sitemap: {SITE_URL}/sitemap.xml\n', encoding='utf-8')


def main():
    shutil.rmtree(DIST, ignore_errors=True)
    shutil.copytree(STATIC, DIST, ignore=shutil.ignore_patterns('.DS_Store'))
    for module in PAGE_MODULES:
        module.build()
    (ROOT / 'page-manifest.json').write_text(json.dumps(PAGES, indent=2), encoding='utf-8')
    write_search_files()
    print('Built', len(PAGES), 'pages:', ', '.join(PAGES))


if __name__ == '__main__':
    main()
