"""Journal overview and article pages."""

from components import arrow, art, article_cards, cta, label
from layout import page
from content import ARTICLES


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
                        <a href="/contact/">Let’s talk it through {arrow()}</a>
                    </div>
                </article>
            </div>{cta()}
            ''',
            '/journal/',
            desc=a['intro'],
        )
