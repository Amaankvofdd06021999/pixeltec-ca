"""Home page."""

from components import arrow, article_cards, button, cta, faqs, label, pixel_word, price_tabs, promises, service_list, starter_sprint, work_cases
from layout import page
from content import FAQ
from illustrations import browser, hero_mascot, lightbulb, mascot, rocket


def build():
    home = f'''
    <section class="hero lavender">
        <h1 class="hero-title"><span class="hero-line hero-line-a">Every <br>{pixel_word('pixel,', 1, 3)}</span> <span class="hero-line hero-line-b">on <br>purpose.</span></h1>
        <div class="hero-intro">
            <p>Brands, websites, business tools, GoHighLevel setups, products and video, designed and built by one team. Clear prices. No surprises.</p>
            <div class="hero-actions">
                {button('Let’s make something')}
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
            {button('Meet Pixeltec','/studio/','outline')}
        </div>
    </section>
    <section class="story" id="from-scribble">
        <div class="story-sticky">
            <div class="story-heading">
                {label('02 / FROM A LITTLE SPARK TO SOMETHING REAL')}
                <h2>Good things <br>take {pixel_word('shape.', 2, 4)}</h2>
                <div class="story-progress" aria-label="Story progress"><span data-story-dot="0" class="active">01</span><i></i><span data-story-dot="1">02</span><i></i><span data-story-dot="2">03</span></div>
                <span class="aside story-aside">Keep scrolling.<br>Watch an idea grow. ↓</span>
            </div>
            <div class="story-stage">
                <div class="story-scene active" data-scene="0">
                    {lightbulb()}
                    <span class="aside">what if…?</span>
                </div>
                <div class="story-scene" data-scene="1">
                    {browser()}
                    <span class="aside">let’s try it.</span>
                </div>
                <div class="story-scene" data-scene="2">
                    {rocket()}
                    <span class="aside">hello, world.</span>
                </div>
            </div>
            <div class="story-captions">
                <div data-story-copy="0" class="active"><span>01 / THE SPARK</span>
                    <h3>Find the right question.</h3>
                    <p>We get to know your business and the people behind it. Then we work out what’s worth making.</p>
                </div>
                <div data-story-copy="1"><span>02 / THE EXPLORATION</span>
                    <h3>Make room for possibility.</h3>
                    <p>Sketch it. Prototype it. Try it together. We make ideas tangible early, so your feedback can shape the direction.</p>
                </div>
                <div data-story-copy="2"><span>03 / THE REAL THING</span>
                    <h3>Build it with care.</h3>
                    <p>We connect the design, details, and engineering. Then help your idea find its feet in the real world.</p>
                </div>
            </div>
        </div>
    </section>
    <section class="services-section section cream">
        <div class="section-heading">
            <div>
                {label('03 / WHAT WE BRING TO THE TABLE')}
                <h2>Many moving parts.<br>One good partnership.</h2>
            </div>
            <p>Start with one challenge.<br>Connect the rest as you grow.</p>
        </div>
        {service_list()}
        <div class="section-foot">
            {button('Explore our services','/services/','outline')}
            
        </div>
    </section>
    <section class="work-section section blue">
        <div class="section-heading">
            <div>
                {label('04 / A LITTLE TASTE OF THE POSSIBILITIES')}
                <h2>Serious thought.<br>Playful possibilities.</h2>
            </div>
            {button('Explore the work','/work/','outline')}
        </div>
        {work_cases()}
        <p class="small-note">Original concept studies. An introduction to our thinking, not client case studies.</p>
    </section>
    <section class="ai-section section cream">
        <div class="ai-art" data-sketch>
            {mascot()}
            <span class="aside">good tools.<br>better questions.</span>
        </div>
        <div>
            {label('05 / OUR PROCESS, WITH AI')}
            <h2>Human at heart.<br>Curious by nature.</h2>
            <p>AI helps us explore more directions, prototype earlier, and spend less time on repetitive work. People bring the judgement, the craft, and the care.</p>
            <div class="ai-lines"><span>People set the direction.</span><span>AI helps us explore.</span><span>We review and refine together.</span></div>
            {button('Inside our process','/process/')}
        </div>
    </section>
    <section class="notes-section section pink">
        <div class="section-heading">
            <div>
                {label('06 / NOTES FROM THE STUDIO')}
                <h2>A few things<br>on our minds.</h2>
            </div>
            {button('Open the journal','/journal/','outline')}
        </div>
        {article_cards()}
    </section>
    <section class="deal-section section cream" id="the-deal">
        <div class="section-heading">
            <div>
                {label('07 / THE DEAL')}
                <h2>Know what it costs<br>before we start.</h2>
                <p>Every price is a starting point. After a short call you get a fixed written quote, and nothing begins until you’ve said yes.</p>
            </div>
        </div>
        {price_tabs(compact=True)}
        {starter_sprint('NOT SURE YET?', 'Start with a one-week Starter Sprint.')}
        {promises()}
        <div class="section-foot">
            {button('See all pricing','/pricing/','outline')}
            <p class="bridge">Still have questions? Good.</p>
        </div>
    </section>
    <section class="home-faq section cream">
        <div>
            {label('08 / GOOD QUESTIONS')}
            <h2>Curious?<br>We like that.</h2>
            <a class="underlink" href="/faq/">More questions, answered {arrow()}</a>
        </div>
        {faqs(FAQ[:4])}
    </section>{cta()}
    '''
    page('', 'Every pixel, on purpose', home, theme='home')
