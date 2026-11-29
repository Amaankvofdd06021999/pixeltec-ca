"""Work overview and concept study pages."""

from components import arrow, art, cta, label, morrow_visual, orbit_visual, work_cases
from layout import page


def build():
    page(
        'work',
        'Work & explorations',
        f'''
        <section class="wide-hero has-art lavender">
            {label('WORK & EXPLORATIONS')}
            <h1>A little imagination.<br>A lot of possibility.</h1>
            <p>Original concept studies that make our approach tangible. Explore how a clear idea can become a brand, a product, and a useful everyday experience.</p>
            {art('product', 'hero-art')}
        </section>
        <section class="section cream">
            <div class="work-filters" role="group" aria-label="Filter concepts">
                <button data-filter="all" aria-pressed="true">All explorations <span>02</span></button>
                <button data-filter="product" aria-pressed="false">Product & systems</button>
                <button data-filter="brand" aria-pressed="false">Brand & motion</button>
            </div>
            <p class="filter-status visually-hidden" aria-live="polite"></p>
            {work_cases()}
            <p class="small-note">These are fictional concept studies, not client engagements or claims of business results.</p>
        </section>{cta('Imagine what<br>we could make.')}
        ''',
        '/work/',
        desc='Original concept studies from Pixeltec: Orbit, a calmer workspace for a service business, and Morrow, a fictional wellbeing brand identity.',
    )
    for name, theme, visual, headline, description, challenge, approach in [
        (
            'orbit',
            'mint',
            orbit_visual(),
            'Everything, in its place.',
            'A calmer workspace for a growing service business. An exploration of projects, invoices, and team activity brought into one considered overview.',
            'A fictional service team is juggling project updates, payment information, and scattered spreadsheets. Important details are there, but the team has to hunt for them.',
            'We explored a clear overview that surfaces the work in motion, with familiar navigation and restrained visual hierarchy. The concept makes day-to-day information easier to scan without turning the interface into a wall of numbers.',
        ),
        (
            'morrow',
            'lilac',
            morrow_visual(),
            'Good things grow here.',
            'A fresh identity for a fictional wellbeing brand. Warm typography, an optimistic palette, and a blooming symbol create room for a distinctive brand world.',
            'The brief imagined a wellbeing company that wanted to feel optimistic and approachable. The identity needed enough character to be recognisable and enough simplicity to work across digital touchpoints.',
            'We built the visual direction around growth: a flower-like mark, warm contrast, and a simple language that can extend into packaging, web, and motion. Applications explore how those elements can feel connected without repeating one layout.',
        ),
    ]:
        name_title = name.title()
        page(
            'work/' + name,
            name_title + ' — concept study',
            f'''
            <section class="case-hero {theme}">
                <a href="/work/" class="breadcrumb">← All explorations</a>
                {label('ORIGINAL CONCEPT STUDY / '+name_title.upper())}
                <h1>{name_title}<span class="aside">{headline}</span></h1>
                <div class="case-visual">
                    {visual}
                </div>
            </section>
            <section class="section cream case-intro">
                <div>
                    {label('THE EXPLORATION')}
                    <h2>{headline}</h2>
                    <p>{description}</p>
                </div>
                <dl>
                    <dt>TYPE</dt>
                    <dd>Fictional studio concept</dd>
                    <dt>FOCUS</dt>
                    <dd>{'Business tools, product design, SaaS' if name=='orbit' else 'Brand identity, web, motion direction'}</dd>
                    <dt>STATUS</dt>
                    <dd>Design exploration</dd>
                </dl>
            </section>
            <section class="section blue split-note">
                <h2>A clear starting point.</h2>
                <div>
                    <h3>The challenge</h3>
                    <p>{challenge}</p>
                    <h3>The thinking</h3>
                    <p>{approach}</p>
                </div>
            </section>
            <section class="section cream case-details">
                <div>
                    {art('systems' if name=='orbit' else 'brand')}
                </div>
                <div>
                    {label('WHAT WE WOULD TEST NEXT')}
                    <h2>{'Make the everyday task easier.' if name=='orbit' else 'Make the system work everywhere.'}</h2>
                    <p>{'A real engagement would test the main workflows with the people doing the job, then validate permissions, data accuracy, and integration requirements before development.' if name=='orbit' else 'A real engagement would test the direction with the intended audience and check legibility, small-size use, print applications, and the brand’s motion behaviour.'}</p>
                    <p class="small-note">No client or commercial results are claimed for this concept.</p>
                    <a class="underlink" href="/work/{'morrow' if name == 'orbit' else 'orbit'}/">Next concept: {'Morrow' if name == 'orbit' else 'Orbit'} {arrow()}</a>
                </div>
            </section>{cta('Your challenge.<br>Our next conversation.')}
            ''',
            '/work/',
            desc=description,
        )
