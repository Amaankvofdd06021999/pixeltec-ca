"""Studio page."""

from components import arrow, art, button, cta, label, pixel_word
from layout import page


def build():
    page(
        'studio',
        'The studio',
        f'''
        <section class="page-hero pink">
            <div>
                {label('HELLO. WE’RE PIXELTEC.')}
                <h1>Curious minds.<br>Rolled-up sleeves.</h1>
                <p>A design and technology studio for people making something that matters. We bring imagination, practical thinking, and a healthy interest in the details.</p>
                {button()}
            </div>
            {art('mascot')}
            <span class="aside page-note">nice to meet you, by the way.</span>
        </section>
        <section class="section cream studio-note">
            {label('OUR POINT OF VIEW')}
            <h2>Make it thoughtful.<br>Make it useful.<br>Make it feel {pixel_word('human.', 2, 4)}</h2>
            <div>
                <p>We believe the way something feels and the way it works belong in the same conversation. A beautiful brand should make sense. A useful tool should feel clear. A product should have a reason to exist beyond its feature list.</p>
                <p>Pixeltec connects branding, product design, engineering, business systems, and motion. That means we can follow an idea across the places it needs to live, keeping the intent intact along the way.</p>
                <p>We work with you through questions, visible progress, and honest feedback. The goal is a result your team understands and can build on.</p>
            </div>
        </section>
        <section class="section blue">
            {label('THINGS WE CARE ABOUT')}
            <h2>A good process<br>has good people in it.</h2>
            <div class="three-columns">
                <article><span>01</span>
                    <h3>Ask before assuming</h3>
                    <p>We make space for the people closest to the problem. The best insight can come from an ordinary conversation.</p>
                </article>
                <article><span>02</span>
                    <h3>Show the work</h3>
                    <p>Ideas get better when you can see them, try them, and talk about them. We share progress while feedback can still shape it.</p>
                </article>
                <article><span>03</span>
                    <h3>Care about the edges</h3>
                    <p>Small screens, long names, error states, and the handover document all deserve attention. The details are part of the experience.</p>
                </article>
            </div>
        </section>
        <section class="section cream split-note">
            <div>
                {label('WORKING TOGETHER')}
                <h2>A partner for<br>the whole picture.</h2>
            </div>
            <div>
                <p>Bring the problem, the timing and the budget you’re working with. We’ll help define the work, choose the right starting point, often a one-week Discovery Sprint, and agree how we’ll get there.</p>
                <a class="underlink" href="/process/">How a project runs {arrow()}</a>
            </div>
        </section>{cta('A good project<br>starts with hello.')}
        ''',
        '/studio/',
        desc='Pixeltec is a design and engineering studio connecting branding, product design, engineering, business systems and motion. How we think and how we work with clients.',
    )
