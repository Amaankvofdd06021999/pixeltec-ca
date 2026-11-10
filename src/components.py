"""Reusable HTML fragments shared across pages."""

from html import escape

from content import ARTICLES, CONCEPTS, SERVICES
from illustrations import SKETCHES, rocket


def art(name, cls=''):
    return '<div class="artboard ' + cls + '" data-sketch>' + SKETCHES[name]() + '</div>'


def arrow():
    return '<svg class="arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'


def pixel_word(word, start, end):
    """One display word in Magic Pixel: bold capitals, with letters start:end in its pixel script."""
    return f'<span class="pxw">{word[:start].upper()}<i>{word[start:end].lower()}</i>{word[end:].upper()}</span>'


def button(text, href='/contact/', kind=''):
    return f'<a class="button {kind}" href="{href}">{text}{arrow()}</a>'


def label(text):
    return '<div class="eyebrow">' + text + '</div>'


def faqs(items):
    return (
        '<div class="faq-list">'
        + ''.join(
            f'<details><summary>{escape(q)}<span>+</span></summary><p>{escape(a)}</p></details>'
            for q, a in items
        )
        + '</div>'
    )


def cta(title='Got a little<br>“what if”?'):
    return f'''
    <section class="contact-banner">
        <div>
            {label('LET’S MAKE SOMETHING GOOD')}
            <h2>{title}</h2>
            <p class="banner-note">Big ideas welcome. Half-formed ones, too.</p>
        </div>
        <a class="circle-cta" href="/contact/" aria-label="Start a project">{arrow()}LET’S TALK</a>
        <div class="banner-doodle" aria-hidden="true">
            {rocket()}
        </div>
        <a class="email" href="mailto:hi@pixeltec.ca">hi@pixeltec.ca {arrow()}</a>
    </section>
    '''


def orbit_visual():
    return (
        '''
        <div class="orbit-product">
            <div class="orbit-side"><b>◈ orbit</b><span>▦ Overview</span><span>◷ Projects</span><span>▤ Invoices</span><span>♧ Your team</span></div>
            <div class="orbit-content">
                <div class="tiny">WORKSPACE / OVERVIEW</div>
                <h3>A clearer view<br>of your day.</h3>
                <div class="metric"><span>Revenue this month</span><strong>$24,680 <small>+18%</small></strong>
                    <div class="bars">
        '''
        + ''.join(
            f'<i style="height:{h}%"></i>'
            for h in [20, 38, 30, 57, 42, 68, 60, 80, 72, 92, 83, 100]
        )
        + '''</div></div>
        <div class="task"><span>Brand refresh</span><b>In progress</b></div>
        <div class="task"><span>Customer portal</span><b>In review</b></div></div></div>
        '''
    )


def morrow_visual():
    return '''
    <div class="morrow-brand"><strong>morrow.</strong>
        <div class="morrow-flower">✳</div>
        <span>GOOD THINGS<br>GROW HERE.</span><small>Rooted in possibility.</small>
    </div>
    '''


def work_cases():
    '''Concept studies as split panels: details on one side, the visual on the other.'''
    visuals = {'orbit': orbit_visual, 'morrow': morrow_visual}
    return (
        '<div class="case-list">'
        + ''.join(
            f'''
            <article class="case{' flip' if i % 2 else ''}" data-category="{c['category']}">
                <div class="case-info">
                    <div class="case-meta"><b>{c['name']}</b>{''.join(f'<span class="tag">{t}</span>' for t in c['tags'])}<span class="case-kind">Concept study</span></div>
                    <h3>{c['headline']}</h3>
                    <p>{c['summary']}</p>
                    <a class="underlink" href="/work/{c['slug']}/">Read the {c['name']} study {arrow()}</a>
                    <div class="case-explored"><span>What we explored</span><ul>{''.join(f'<li>{e}</li>' for e in c['explored'])}</ul></div>
                </div>
                <a class="case-media {c['theme']}" href="/work/{c['slug']}/" aria-label="{c['name']} concept study" tabindex="-1">{visuals[c['slug']]()}</a>
            </article>
            '''
            for i, c in enumerate(CONCEPTS)
        )
        + '</div>'
    )


def service_list():
    '''Services as a numbered accordion. Only one row is open at a time.'''
    return (
        '<div class="svc-list">'
        + ''.join(
            f'''
            <details class="svc" name="services"{' open' if i == 0 else ''}>
                <summary><span class="svc-no">0{i + 1}</span><h3>{s['name']}</h3><span class="svc-short">{s['short']}</span><span class="svc-toggle" aria-hidden="true"></span></summary>
                <div class="svc-panel">
                    <div class="svc-art {s['color']}">{SKETCHES[s['art']]()}</div>
                    <div class="svc-body">
                        <p>{s['intro']}</p>
                        <ul>{''.join(f'<li>{title}</li>' for title, _ in s['deliverables'])}</ul>
                        <a class="underlink" href="/services/{s['slug']}/">Explore {s['name'].lower()} {arrow()}</a>
                    </div>
                </div>
            </details>
            '''
            for i, s in enumerate(SERVICES)
        )
        + '</div>'
    )


def article_cards():
    return (
        '<div class="article-grid">'
        + ''.join(
            f'''
            <a class="article-card" href="/journal/{a["slug"]}/">
                <div class="article-art {c}">
                    {SKETCHES[a["art"]]()}
                </div>
                {label(a["category"])}
                <h3>{a["title"]}</h3>
                <span class="underlink">Read the note {arrow()}</span>
            </a>
            '''
            for a, c in zip(ARTICLES, ['yellow', 'pink', 'blue'])
        )
        + '</div>'
    )
