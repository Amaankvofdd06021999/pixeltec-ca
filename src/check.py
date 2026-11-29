"""Check dist/ for broken markup and links. Run after a build: python3 src/check.py [dist-path]"""

import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'wbr'}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.open_tags, self.errors = [], []
        self.ids, self.links, self.tags = [], [], Counter()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags[tag] += 1
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'meta' and attrs.get('name') == 'description':
            self.tags['meta-description'] += 1
        for name in ('href', 'src'):
            if attrs.get(name):
                self.links.append(attrs[name])
        if tag not in VOID:
            self.open_tags.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.open_tags.pop()

    def handle_endtag(self, tag):
        if self.open_tags and self.open_tags[-1] == tag:
            self.open_tags.pop()
        else:
            expected = self.open_tags[-1] if self.open_tags else 'nothing'
            self.errors.append(f'stray </{tag}> at line {self.getpos()[0]}, expected </{expected}>')


def parse(path):
    page = Page()
    page.feed(path.read_text(encoding='utf-8'))
    page.close()
    return page


def resolve(dist, source, url):
    """Return the file a site-relative or page-relative URL points to."""
    path = unquote(urlsplit(url).path)
    if not path:
        return source
    base = dist if path.startswith('/') else source.parent
    target = base / path.lstrip('/')
    return target / 'index.html' if path.endswith('/') else target


def check_page(dist, source, page, pages):
    name = source.relative_to(dist)
    problems = [f'{name}: {error}' for error in page.errors]
    problems += [f'{name}: unclosed <{tag}>' for tag in page.open_tags]
    problems += [f'{name}: duplicate id "{i}"' for i, n in Counter(page.ids).items() if n > 1]
    for tag in ('h1', 'title', 'meta-description'):
        if page.tags[tag] != 1:
            problems.append(f'{name}: expected one {tag}, found {page.tags[tag]}')
    for url in page.links:
        parts = urlsplit(url)
        if parts.scheme or parts.netloc:
            continue
        target = resolve(dist, source, url)
        if not target.is_file():
            problems.append(f'{name}: broken link {url}')
        elif parts.fragment and parts.fragment not in pages[target].ids:
            problems.append(f'{name}: missing anchor {url}')
    return problems


def check_css(dist):
    problems = []
    for css in dist.glob('*.css'):
        for url in re.findall(r"url\(['\"]?(/[^'\")]+)", css.read_text(encoding='utf-8')):
            if not (dist / url.lstrip('/')).is_file():
                problems.append(f'{css.name}: missing asset {url}')
    return problems


def check_manifest(dist):
    manifest = dist.parent / 'page-manifest.json'
    if not manifest.is_file():
        return ['page-manifest.json is missing']
    routes = json.loads(manifest.read_text(encoding='utf-8'))
    return [f'manifest route has no page: {r}' for r in routes if not resolve(dist, dist, r).is_file()]


def main():
    dist = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / 'dist'
    if not (dist / 'index.html').is_file():
        sys.exit(f'No build found at {dist}. Run python3 src/build.py first.')
    # Search Console verification files (googleXXXX.html) are plain text, not pages.
    pages = {
        path: parse(path)
        for path in sorted(dist.rglob('*.html'))
        if not re.fullmatch(r'google[0-9a-f]+\.html', path.name)
    }
    problems = check_css(dist) + check_manifest(dist)
    for path, page in pages.items():
        problems += check_page(dist, path, page, pages)
    links = sum(len(page.links) for page in pages.values())
    for problem in problems:
        print(problem)
    print(f'Checked {len(pages)} pages and {links} links: {len(problems)} problem(s)')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
