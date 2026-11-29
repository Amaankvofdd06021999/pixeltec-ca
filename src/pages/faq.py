"""FAQ page."""

from components import arrow, art, cta, faqs, label
from layout import page
from content import FAQ
from pages.services import faq_schema


def build():
    page(
        'faq',
        'Frequently asked questions',
        f'''
        <section class="wide-hero has-art yellow">
            {label("FAQ / LET’S CLEAR A FEW THINGS UP")}
            <h1>Good questions.<br>Straight answers.</h1>
            <p>A little more about how we work, what to expect, and where to start.</p>
            {art('bubbles', 'hero-art')}
        </section>
        <section class="section cream faq-page">
            {faqs(FAQ)}
            <p class="faq-more">Questions about prices and payment are answered on the <a class="underlink" href="/pricing/#faq">pricing page {arrow()}</a> Timelines are on each <a class="underlink" href="/services/">service page {arrow()}</a></p>
        </section>{cta()}
        ''',
        schema=[faq_schema(FAQ)],
        desc='Answers about working with Pixeltec: how we use AI, what happens after launch, white-label work for agencies, and what to bring to the first conversation.',
    )
