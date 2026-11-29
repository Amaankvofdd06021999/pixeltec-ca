"""Reusable HTML fragments shared across pages."""

from html import escape

from content import ARTICLES, CONCEPTS, OFFERS, PACKAGES, PROCESS, SERVICES
from illustrations import SKETCHES, rocket


def art(name, cls=''):
    return '<div class="artboard ' + cls + '" data-sketch>' + SKETCHES[name]() + '</div>'


def arrow():
    return '<svg class="arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'


def pixel_word(word, start, end):
    """One display word in Magic Pixel: bold capitals, with letters start:end in its pixel script.

    The markup keeps the word in lower case and CSS sets the capitals, so screen readers and search
    engines read the real word ("hello."), not "HEllO".
    """
    word = word.lower()
    return f'<span class="pxw">{word[:start]}<i>{word[start:end]}</i>{word[end:]}</span>'


PRIMARY_CTA = 'Book a discovery call'


def button(text=PRIMARY_CTA, href='/contact/', kind=''):
    return f'<a class="button {kind}" href="{href}">{text}{arrow()}</a>'


def label(text):
    return '<div class="eyebrow">' + text + '</div>'


def price(amounts, prefix='', qualifier='', kind='numeral'):
    """A price in both currencies. style.css shows the one chosen by the currency toggle."""
    parts = ''.join(
        f'<span class="price-amount" data-cur="{cur}"><span class="price-sym">$</span><span class="price-num">{amounts[cur]:,}</span><span class="price-cur">{cur}</span></span>'
        for cur in ('CAD', 'USD')
    )
    before = f'<span class="price-q">{prefix} </span>' if prefix else ''
    after = f'<span class="price-q"> {qualifier}</span>' if qualifier else ''
    return f'<span class="price price-{kind}">{before}{parts}{after}</span>'


def currency_toggle():
    return (
        '<div class="currency-toggle" role="group" aria-label="Currency">'
        '<button type="button" data-currency="CAD" aria-pressed="true">$ CAD</button>'
        '<button type="button" data-currency="USD" aria-pressed="false">$ USD</button>'
        '</div>'
    )


def faqs(items):
    return (
        '<div class="faq-list">'
        + ''.join(
            f'<details><summary>{escape(q)}<span>+</span></summary><p>{escape(a)}</p></details>'
            for q, a in items
        )
        + '</div>'
    )


def cta(title='Bring the problem,<br>the budget and<br>the deadline.'):
    return f'''
    <section class="contact-banner">
        <div>
            {label('GOT A LITTLE “WHAT IF”?')}
            <h2>{title}</h2>
            <p class="banner-note">Tell us what you need and when. We’ll come back with next steps.</p>
        </div>
        <a class="circle-cta" href="/contact/" aria-label="{PRIMARY_CTA}">{arrow()}BOOK A CALL</a>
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


def package_card(pkg, compact=False):
    if compact:
        action = button('See what’s included', '/pricing/?service=' + pkg['service'] + '#packages', 'outline')
        items = ''
    else:
        action = button('Choose ' + pkg['name'], '/contact/?service=' + pkg['service'] + '&amp;package=' + pkg['id'], 'outline')
        items = '<ul class="pkg-list">' + ''.join(f'<li>{item}</li>' for item in pkg['includes']) + '</ul>'
    return f'''
    <article class="pkg{' pkg-compact' if compact else ''}">
        <div class="pkg-top"><span class="pkg-service">{pkg['tier']}</span></div>
        <h3>{pkg['name']}</h3>
        <p class="pkg-for">{pkg['for']}</p>
        {price(pkg['price'], prefix='from' if pkg['from'] else '')}
        <p class="pkg-meta">{pkg['timeline']} · {pkg['revisions']}</p>
        {items}
        {action}
    </article>
    '''


def price_tabs(compact=False):
    """Service tabs over three package cards each, with the currency switch beside the tabs."""
    tabs = ''.join(
        f'<button role="tab" id="tab-{s["slug"]}" aria-selected="{"true" if i == 0 else "false"}" aria-controls="panel-{s["slug"]}" data-tab="{s["slug"]}" tabindex="{0 if i == 0 else -1}">{s["name"]}</button>'
        for i, s in enumerate(SERVICES)
    )
    panels = ''.join(
        f'<div class="price-panel" role="tabpanel" id="panel-{s["slug"]}" aria-labelledby="tab-{s["slug"]}" data-panel="{s["slug"]}"{"" if i == 0 else " hidden"}>'
        + ''.join(package_card(p, compact) for p in PACKAGES if p['service'] == s['slug'])
        + '</div>'
        for i, s in enumerate(SERVICES)
    )
    return (
        f'<div class="price-bar"><div class="price-tabs" role="tablist" aria-label="Pricing by service">{tabs}</div>{currency_toggle()}</div>'
        + panels
    )


def discovery_sprint(eyebrow, title, tag='h3'):
    sprint = next(o for o in OFFERS if o['id'] == 'discovery-sprint')
    return f'''
    <div class="sprint">
        <div>
            {label(eyebrow)}
            <{tag}>{title}</{tag}>
            <p>{sprint['summary']}</p>
        </div>
        <div class="sprint-side">
            {price(sprint['price'])}
            {button('Start with the Discovery Sprint', '/contact/?offer=discovery-sprint')}
        </div>
    </div>
    '''


PROMISES = [
    ('Fixed scope', 'Everything we will deliver is written down before we start.'),
    ('Weekly check-ins', 'You see progress every week and decide what happens next.'),
    ('You own everything', 'Files, designs and code are yours when the project is paid.'),
]


def promises():
    return '<div class="promises">' + ''.join(f'<div><b>{t}</b><p>{d}</p></div>' for t, d in PROMISES) + '</div>'


def process_steps(details=None):
    """The four process steps. details, when given, replaces each step's description with a
    service-specific (title, text) pair, so a service page keeps its own wording under the shared names."""
    rows = []
    for i, (name, text) in enumerate(PROCESS):
        if details:
            title, text = details[i]
            head = f'<span class="step-no">0{i+1}</span><span class="step-name">{name}</span><h3>{title}</h3>'
        else:
            head = f'<span class="step-no">0{i+1}</span><h3>{name}</h3>'
        rows.append(f'<article>{head}<p>{text}</p></article>')
    return '<div class="step-grid">' + ''.join(rows) + '</div>'
