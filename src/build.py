"""Regenerate dist/ from src/. Run with: python3 src/build.py"""

import json
import shutil

from layout import DIST, PAGES, ROOT
from pages import contact, faq, home, journal, not_found, pricing, privacy, process, services, studio, work

STATIC = ROOT / 'src' / 'static'
PAGE_MODULES = (home, services, pricing, studio, process, work, faq, journal, contact, privacy, not_found)


def main():
    shutil.rmtree(DIST, ignore_errors=True)
    shutil.copytree(STATIC, DIST, ignore=shutil.ignore_patterns('.DS_Store'))
    for module in PAGE_MODULES:
        module.build()
    (ROOT / 'page-manifest.json').write_text(json.dumps(PAGES, indent=2), encoding='utf-8')
    print('Built', len(PAGES), 'pages:', ', '.join(PAGES))


if __name__ == '__main__':
    main()
