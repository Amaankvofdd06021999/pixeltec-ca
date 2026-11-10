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
            <p>This build does not include advertising or analytics scripts. Your motion preference can be changed while viewing a page. The home page notes in your browser’s session storage that its intro has played, so it does not repeat; that note is cleared when you close the tab and is never sent anywhere. Fonts and artwork are served with the site.</p>
            <h2>Hosting</h2>
            <p>The hosting provider may process technical request information to operate and secure the website. The private review version also uses ChatGPT sign-in for access; that service has its own privacy information.</p>
            <h2>Contact</h2>
            <p>For questions about information you have shared with Pixeltec, email <a href="mailto:hi@pixeltec.ca">hi@pixeltec.ca</a>.</p>
        </article>
        ''',
    )
