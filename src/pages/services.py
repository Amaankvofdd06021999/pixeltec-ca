"""Services overview and one detail page per service."""

from components import arrow, art, button, cta, faqs, label, price, process_steps, service_list
from layout import SITE_URL, page
from content import PACKAGES, SERVICES


def faq_schema(items):
    """FAQPage structured data for a list of (question, answer) pairs."""
    return {
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items
        ],
    }


def timeline_answer(s, packages):
    """How long it takes, from the service's own packages, so the answer always matches the prices."""
    parts = [f"{p['timeline']} for {p['name']}" for p in packages]
    return (
        'How long will it take?',
        f"Usually {', '.join(parts[:-1])} or {parts[-1]}. The Discovery Sprint adds one week at the start, and your fixed quote confirms the dates.",
    )


def build():
    services = f'''
    <section class="page-hero lavender">
        <div>
            {label('OUR SERVICES / THE WHOLE PICTURE')}
            <h1>Good thinking.<br>Hands-on making.</h1>
            <p>From how your brand feels to how your business runs. Six connected disciplines, shaped around what you need.</p>
            {button()}
        </div>
        {art('mascot')}
        <span class="aside page-note">a few useful superpowers.</span>
    </section>
    <section class="section cream">
        {service_list()}
    </section>
    <section class="section blue">
        <div class="section-heading">
            <div>
                {label('GOOD THINGS TAKE SHAPE')}
                <h2>How a project runs,<br>from sprint to launch.</h2>
            </div>
            <p>The same four steps for every service.<br>Prices are on the <a class="underlink" href="/pricing/">pricing page {arrow()}</a></p>
        </div>
        {process_steps()}
    </section>{cta('What are you<br>working on?')}
    '''
    page('services', 'Services', services, '/services/', desc='Six services from one team: branding, websites and web apps, business systems, GoHighLevel CRM and automation, product design and engineering, and video and motion.')
    for s in SERVICES:
        minis = [art(name, 'deliverable-art') for name in s.get('deliverable_art', [])] or [''] * len(s['deliverables'])
        deliver = (
            '<div class="deliverables">'
            + ''.join(
                f'<article><span>0{i+1}</span><div><h3>{t}</h3><p>{d}</p></div>{minis[i]}</article>'
                for i, (t, d) in enumerate(s['deliverables'])
            )
            + '</div>'
        )
        steps = process_steps(s['steps'])
        packages = [p for p in PACKAGES if p['service'] == s['slug']]
        first = packages[0]
        service_faq = s['faq'] + [timeline_answer(s, packages)]
        schema = [
            {
                '@context': 'https://schema.org',
                '@type': 'Service',
                'name': s['name'],
                'description': s['intro'],
                'url': f"{SITE_URL}/services/{s['slug']}/",
                'provider': {'@type': 'Organization', 'name': 'Pixeltec', 'url': SITE_URL + '/'},
                'offers': [
                    {'@type': 'Offer', 'name': p['name'], 'price': p['price']['CAD'], 'priceCurrency': 'CAD'}
                    for p in packages
                ],
            },
            faq_schema(service_faq),
        ]
        related = ''.join(
            f'<a href="/services/{r["slug"]}/">{r["name"]} {arrow()}</a>' for r in SERVICES if r != s
        )
        steps_art = art(s['steps_art'], 'steps-art') if 'steps_art' in s else ''
        body = f'''
        <section class="page-hero {s['color']}">
            <div>
                <a class="breadcrumb" href="/services/">← All services</a>
                {label(s['name'].upper())}
                <h1>{s['title'].replace(chr(10),'<br>')}</h1>
                <p>{s['intro']}</p>
                <p class="service-answer">{first['name']} starts at {price(first['price'], kind='inline')}, with a fixed quote before anything begins.</p>
                {button(href='/contact/?service='+s['slug'])}
            </div>
            {art(s['art'])}
            <span class="aside page-note">{s['short']}</span>
        </section>
        <section class="section service-overview cream">
            <div>
                {label('THE OPPORTUNITY')}
                <h2>{s['problem']}</h2>
                <p>{s['body']}</p>
            </div>
            <div>
                {label('WHAT WE CAN MAKE TOGETHER')}
                {deliver}
            </div>
        </section>
        <section class="section blue">
            {label('A THOUGHTFUL WAY FORWARD')}
            <h2>How the pieces<br>come together.</h2>
            {steps_art}
            {steps}
        </section>
        <section class="section home-faq cream">
            <div>
                {label('A FEW USEFUL ANSWERS')}
                <h2>Before we<br>get going.</h2>
            </div>
            {faqs(service_faq)}
        </section>
        <section class="related section cream">
            {label('BETTER TOGETHER')}
            <h2>Connect the next dot.</h2>
            <div>
                {related}
            </div>
        </section>{cta()}
        '''
        page('services/' + s['slug'], s['name'], body, '/services/', desc=s['intro'], schema=schema)
