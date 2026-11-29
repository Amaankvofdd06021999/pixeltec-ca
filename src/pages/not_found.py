"""Static 404 page, for hosts that serve 404.html for unknown paths."""

from components import art, button, label
from layout import page


def build():
    page(
        '',
        'Page not found',
        f'''
        <section class="wide-hero has-art lavender">{label('404 / A LITTLE DETOUR')}
            <h1>This idea hasn’t<br>landed here.</h1>
            <p>The page may have moved, or the address may be incomplete.</p>
            {button('Back to the studio', '/')}
            {art('asleep', 'hero-art')}
        </section>
        ''',
        filename='404.html',
        desc='This page could not be found on the Pixeltec website.',
        noindex=True,
    )
