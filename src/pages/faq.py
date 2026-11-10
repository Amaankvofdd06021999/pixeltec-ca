"""FAQ page."""

from components import art, cta, faqs, label
from layout import page
from content import FAQ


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
        </section>{cta()}
        ''',
    )
