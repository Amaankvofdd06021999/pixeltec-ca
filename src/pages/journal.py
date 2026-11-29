"""Journal overview and article pages."""

from datetime import date

from components import arrow, art, article_cards, cta, label, PRIMARY_CTA
from layout import SITE_URL, page
from content import ARTICLES


def byline(a):
    day = date.fromisoformat(a['published'])
    return f'<p class="byline">By {a["author"]} · <time datetime="{a["published"]}">{day.day} {day:%B %Y}</time></p>'


def build():
    page(
        'journal',
        'The journal',
        f'''
        <section class="wide-hero has-art pink">
            {label("NOTES FROM PIXELTEC")}
            <h1>Thinking out loud.<br>Making a little sense.</h1>
            <p>Notes on brands, useful products, and the way we make things. A place for the questions behind the work.</p>
            {art('notebook', 'hero-art')}
        </section>
        <section class="section cream">
            {article_cards()}
        </section>{cta()}
        ''',
        '/journal/',
        desc='Notes from the Pixeltec studio on business systems, brand thinking, and using AI with human judgement.',
    )
    for a in ARTICLES:
        sections = ''.join(
            f'<section id="part-{i}"><h2>{title}</h2><p>{body}</p></section>'
            for i, (title, body) in enumerate(a['sections'])
        )
        toc = ''.join(
            f'<a href="#part-{i}">{i+1:02d} / {title}</a>'
            for i, (title, _) in enumerate(a['sections'])
        )
        page(
            'journal/' + a['slug'],
            a['title'],
            f'''
            <section class="article-hero cream">
                <a class="breadcrumb" href="/journal/">← Back to the journal</a>
                {label(a["category"]+" / A PIXELTEC STUDIO NOTE")}
                <h1>{a["title"]}</h1>
                <p>{a["intro"]}</p>
                {byline(a)}
            </section>
            <div class="article-wide-art blue">
                {art(a["art"])}
            </div>
            <div class="article-body section cream">
                <aside>
                    {label("IN THIS NOTE")}
                    {toc}
                </aside>
                <article>
                    {sections}
                    <div class="article-end">Have a similar challenge? 
                        <a href="/contact/">{PRIMARY_CTA} {arrow()}</a>
                    </div>
                    <nav class="more-notes" aria-label="More notes">
                        {label("MORE NOTES")}
                        {''.join(f'<a class="underlink" href="/journal/{o["slug"]}/">{o["title"]} {arrow()}</a>' for o in ARTICLES if o is not a)}
                    </nav>
                </article>
            </div>{cta()}
            ''',
            '/journal/',
            desc=a['intro'],
            schema=[
                {
                    '@context': 'https://schema.org',
                    '@type': 'Article',
                    'headline': a['title'],
                    'description': a['intro'],
                    'datePublished': a['published'],
                    'author': {'@type': 'Organization', 'name': 'Pixeltec', 'url': SITE_URL + '/'},
                    'publisher': {'@type': 'Organization', 'name': 'Pixeltec', 'url': SITE_URL + '/'},
                    'mainEntityOfPage': f"{SITE_URL}/journal/{a['slug']}/",
                }
            ],
        )
