"""Home page."""

from components import arrow, article_cards, button, cta, discovery_sprint, faqs, label, pixel_word, price_tabs, process_steps, promises, service_list, work_cases
from layout import page
from content import HOME_FAQ
from illustrations import hero_mascot


def build():
    home = f'''
    <section class="hero lavender">
        <h1 class="hero-title"><span class="hero-line hero-line-a">Every <br>{pixel_word('pixel,', 1, 3)}</span> <span class="hero-line hero-line-b">on <br>purpose.</span></h1>
        <div class="hero-intro">
            <p>Brands, websites, business tools, GoHighLevel setups, products and video, designed and built by one team. Clear prices. No surprises.</p>
            <div class="hero-actions">
                {button()}
                <a class="underlink" href="/work/">See the work {arrow()}</a>
            </div>
        </div>
        <div class="hero-figure">
            {hero_mascot()}
        </div>
    </section>
    <section class="manifesto section cream" id="the-idea">
        {label('01 / A GOOD PLACE TO START')}
        <h2 class="word-reveal">The best digital things<br>start with a <span class="marked">human</span> thing.</h2>
        <div class="manifesto-bottom">
            <p>A question. A frustration. A wildly optimistic idea.<br>We’re here to help you turn it into something useful, distinctive, and a little hard to ignore.</p>
            <a class="underlink" href="/studio/">About the studio {arrow()}</a>
        </div>
    </section>
    <section class="services-section section cream">
        <div class="section-heading">
            <div>
                {label('02 / MANY MOVING PARTS')}
                <h2>Six services.<br>One accountable team.</h2>
            </div>
            <p>Start with one challenge.<br>Connect the rest as you grow.</p>
        </div>
        {service_list()}
        <div class="section-foot">
            {button('Explore our services','/services/','outline')}
        </div>
    </section>
    <section class="section yellow home-process" id="how-it-runs">
        <div class="section-heading">
            <div>
                {label('03 / GOOD THINGS TAKE SHAPE')}
                <h2>How a project runs,<br>from sprint to {pixel_word('launch.', 2, 4)}</h2>
            </div>
            <a class="underlink" href="/process/">Inside our process {arrow()}</a>
        </div>
        {process_steps()}
    </section>
    <section class="work-section section blue">
        <div class="section-heading">
            <div>
                {label('04 / A LITTLE TASTE OF THE POSSIBILITIES')}
                <h2>Serious thought.<br>Playful possibilities.</h2>
            </div>
            <a class="underlink" href="/work/">See the work {arrow()}</a>
        </div>
        {work_cases()}
        <p class="small-note">Original concept studies. An introduction to our thinking, not client case studies.</p>
    </section>
    <section class="deal-section section cream" id="the-deal">
        <div class="section-heading">
            <div>
                {label('05 / THE DEAL')}
                <h2>Know what it costs<br>before we start.</h2>
                <p>Every price is a starting point. After a short call you get a fixed written quote, and nothing begins until you’ve said yes.</p>
            </div>
        </div>
        {price_tabs(compact=True)}
        {discovery_sprint('NOT SURE YET?', 'Start with a one-week Discovery Sprint.')}
        {promises()}
        <div class="section-foot">
            {button('See all pricing','/pricing/','outline')}
            <p class="bridge">Still have questions? Good.</p>
        </div>
    </section>
    <section class="home-faq section cream">
        <div>
            {label('06 / CURIOUS? WE LIKE THAT.')}
            <h2>What you’ll want<br>to know first.</h2>
            <a class="underlink" href="/faq/">More questions, answered {arrow()}</a>
        </div>
        {faqs(HOME_FAQ)}
    </section>
    <section class="notes-section section pink">
        <div class="section-heading">
            <div>
                {label('07 / NOTES FROM THE STUDIO')}
                <h2>A few things<br>on our minds.</h2>
            </div>
            <a class="underlink" href="/journal/">All journal notes {arrow()}</a>
        </div>
        {article_cards()}
    </section>{cta()}
    '''
    page('', 'Pixeltec — Design & Engineering Studio', home, theme='home', full_title=True, desc='Pixeltec designs and builds brands, websites, business tools, GoHighLevel setups, digital products and video. Clear starting prices and a fixed quote before work begins.')
