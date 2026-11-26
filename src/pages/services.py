"""Services overview and one detail page per service."""

from components import arrow, art, button, cta, faqs, label, service_list
from layout import page
from content import SERVICES


def build():
    services = f'''
    <section class="page-hero lavender">
        <div>
            {label('OUR SERVICES / THE WHOLE PICTURE')}
            <h1>Good thinking.<br>Hands-on making.</h1>
            <p>From how your brand feels to how your business runs. Six connected disciplines, shaped around what you need.</p>
            {button('Find your starting point','/contact/')}
        </div>
        {art('mascot')}
        <span class="aside page-note">a few useful superpowers.</span>
    </section>
    <section class="section cream">
        {service_list()}
    </section>
    <section class="section blue">
        <div class="section-heading">
            <h2>Meet us where<br>you are.</h2>
            <p>A focused project or a connected journey.<br>We work out the right shape together.</p>
        </div>
        <div class="three-columns">
            <article><span>01</span>
                <h3>Starting something</h3>
                <p>Find a clear direction, define the first useful version, and bring a new brand or product into the world.</p>
            </article>
            <article><span>02</span>
                <h3>Making it better</h3>
                <p>Refresh an identity, simplify a journey, or replace a workflow that’s slowing the team down.</p>
            </article>
            <article><span>03</span>
                <h3>Growing together</h3>
                <p>Bring design and engineering support into a developing product, with priorities and milestones agreed along the way.</p>
            </article>
        </div>
    </section>{cta('What are you<br>working on?')}
    '''
    page('services', 'Services', services, '/services/')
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
        steps = (
            '<div class="step-grid">'
            + ''.join(
                f'<article><span class="step-no">0{i+1}</span><h3>{t}</h3><p>{d}</p></article>'
                for i, (t, d) in enumerate(s['steps'])
            )
            + '</div>'
        )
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
                {button('Talk about your project','/contact/?service='+s['slug'])}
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
            {faqs(s['faq'])}
        </section>
        <section class="related section cream">
            {label('BETTER TOGETHER')}
            <h2>Connect the next dot.</h2>
            <div>
                {related}
            </div>
        </section>{cta()}
        '''
        page('services/' + s['slug'], s['name'], body, '/services/', desc=s['intro'])
