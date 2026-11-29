"""Pricing: three packages per service, the Discovery Sprint, care plans and the deal."""

from components import cta, discovery_sprint, faqs, label, pixel_word, price, price_tabs
from layout import page
from content import OFFERS, PRICING_FAQ, PRICING_INCLUDED, PRICING_NOT_INCLUDED, PRICING_PAYMENT
from pages.services import faq_schema


def build():
    care = ''.join(
        f'<article class="care"><h3>{o["name"]}</h3><p class="pkg-for">{o["summary"]}</p>{price(o["price"], qualifier="a month")}</article>'
        for o in OFFERS
        if o['cadence'] == 'month'
    )
    included = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in PRICING_INCLUDED)
    not_included = ''.join(f'<li>{t}</li>' for t in PRICING_NOT_INCLUDED)
    payment = ''.join(f'<div><b>{t}</b><span>{d}</span></div>' for t, d in PRICING_PAYMENT)
    body = f'''
    <section class="wide-hero lavender pricing-hero">
        {label('PRICING / NO SURPRISES')}
        <h1>Clear prices.<br>No {pixel_word('surprises.', 3, 5)}</h1>
        <p>Every service has three packages with a starting price and a timeline. After a short call you get a fixed quote in writing, and that is the price you pay.</p>
    </section>
    <section class="section cream" id="packages">
        <div class="section-heading">
            <div>
                {label('01 / YOUR PIECE')}
                <h2>Pick a piece and<br>see what it costs.</h2>
            </div>
            <p>Start with the service that matters most to you.<br>Each one comes in three sizes.</p>
        </div>
        {price_tabs()}
        <p class="small-note">Starting prices. Every project gets a fixed written quote before anything begins.</p>
    </section>
    <section class="section cream sprint-section" id="discovery-sprint">
        {discovery_sprint('02 / START SMALL', 'Not sure yet? Spend<br>one week, not a quarter.', 'h2')}
    </section>
    <section class="section blue" id="care">
        <div class="section-heading">
            <div>
                {label('03 / AFTER LAUNCH')}
                <h2>Then someone<br>keeps it running.</h2>
            </div>
            <p>Optional monthly plans after launch.<br>A 3-month minimum, then month to month.</p>
        </div>
        <div class="care-grid">{care}</div>
    </section>
    <section class="section cream" id="the-deal">
        <div class="section-heading">
            <div>
                {label('04 / THE DEAL')}
                <h2>What the price covers,<br>and what it does not.</h2>
            </div>
            <p>The boring part, written plainly,<br>so nothing about it is a surprise later.</p>
        </div>
        <div class="deal">
            <div>
                <h3>Every project includes</h3>
                <ul class="deal-list">{included}</ul>
            </div>
            <div class="deal-side">
                <div>
                    <h3>How changes work</h3>
                    <p>If you want something outside the agreed scope, we write down what it adds, what it costs and how it moves the dates. You approve it before any work starts. The revision rounds in your package cover feedback on the agreed work.</p>
                </div>
                <div>
                    <h3>Not included</h3>
                    <ul class="deal-plain">{not_included}</ul>
                </div>
                <div>
                    <h3>How you pay</h3>
                    <div class="deal-pay">{payment}</div>
                </div>
                <p class="small-note">Prices do not include sales tax, which is added to your invoice at the rate that applies to you.</p>
            </div>
        </div>
    </section>
    <section class="section home-faq cream" id="faq">
        <div>
            {label('05 / GOOD QUESTIONS')}
            <h2>Questions about money,<br>answered straight.</h2>
        </div>
        {faqs(PRICING_FAQ)}
    </section>{cta('Ready for a<br>fixed quote?')}
    '''
    page(
        'pricing',
        'Pricing',
        body,
        '/pricing/',
        desc='Starting prices and timelines for branding, websites and apps, business systems, GoHighLevel CRM, product design and video, in Canadian and US dollars. A fixed quote in writing, a one-week Discovery Sprint and care plans.',
        schema=[faq_schema(PRICING_FAQ)],
    )
