"""Website privacy page."""

from components import label
from layout import page


def build():
    page(
        'privacy',
        'Website privacy',
        f'''
        <section class="wide-hero cream">
            {label("WEBSITE INFORMATION")}
            <h1>A little clarity<br>about your information.</h1>
        </section>
        <article class="legal-copy section cream">
            <h2>The inquiry form</h2>
            <p>This website prepares an email draft in your browser. The form itself does not send the information to a server or save it in browser storage. Information is sent only when you choose to send the email through your email provider.</p>
            <h2>Site behaviour</h2>
            <p>This build does not include advertising or analytics scripts. Your motion preference can be changed while viewing a page. The home page notes in your browser’s session storage that its intro has played, so it does not repeat, and page changes use the same storage for their transition; these notes are cleared when you close the tab. If you choose CAD or USD on a price, your browser’s local storage remembers that choice for your next visit. None of this is ever sent anywhere. Fonts and artwork are served with the site.</p>
            <h2>Hosting</h2>
            <p>The site is hosted by Vercel, which may process technical request information, such as IP addresses, to operate and secure the website. Vercel has its own privacy information.</p>
            <h2>Contact</h2>
            <p>For questions about information you have shared with Pixeltec, email <a href="mailto:hi@pixeltec.ca">hi@pixeltec.ca</a>.</p>
        </article>
        ''',
        desc='What information the Pixeltec website handles: no advertising or analytics scripts, what your browser stores, how the contact form works, and who hosts the site.',
    )
