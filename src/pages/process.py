"""Process and AI page."""

from components import art, cta, label
from layout import page


def build():
    process_steps = [
        (
            'Understand',
            'What is worth solving?',
            'We meet the people, explore the context, and agree the goals and constraints.',
            'Interviews, problem framing, business priorities.',
            'Research organisation, pattern finding, questions to investigate.',
            'A shared brief and an agreed scope.',
            'idea',
        ),
        (
            'Explore',
            'Let’s try a few things.',
            'We turn the brief into creative directions and early prototypes that you can see and discuss.',
            'Creative direction, user flows, concept selection.',
            'Alternative directions, rough content, prototype scaffolding.',
            'A chosen direction and a testable concept.',
            'brand',
        ),
        (
            'Validate',
            'Make the important calls early.',
            'We use feedback and appropriate user testing to check the assumptions that matter before deepening the build.',
            'Test design, observation, interpretation, decisions.',
            'Organising feedback and drafting possible refinements.',
            'A clearer plan for what to keep, change, or remove.',
            'web',
        ),
        (
            'Craft & build',
            'Bring the details together.',
            'Design and engineering refine the experience, including the less obvious states and technical requirements.',
            'Visual craft, architecture, code review, accessibility, QA.',
            'Repetitive code, component drafts, documentation, test ideas.',
            'A working product or a complete creative system.',
            'systems',
        ),
        (
            'Launch & evolve',
            'Help it find its feet.',
            'We prepare the release, hand over the agreed assets, and discuss what should happen next.',
            'Launch approval, handover, priorities, quality checks.',
            'Feedback organisation and approved routine automation.',
            'A considered launch and a practical way forward.',
            'rocket',
        ),
    ]
    process_content = ''
    for i, (name, title, desc, human, ai, out, a) in enumerate(process_steps):
        process_content += f'''
        <section class="process-chapter section {"cream" if i%2==0 else "blue"}">
            <div class="chapter-art">
                {art(a)}
                <span class="aside">0{i+1} / {name}</span>
            </div>
            <div>
                {label(f"0{i+1} / {name.upper()}")}
                <h2>{title}</h2>
                <p>{desc}</p>
                <div class="role-grid">
                    <div><span>✳ PEOPLE LEAD</span>
                        <p>{human}</p>
                    </div>
                    <div><span>✧ AI ASSISTS</span>
                        <p>{ai}</p>
                    </div>
                </div>
                <div class="output"><b>YOU GET</b> {out}</div>
            </div>
        </section>
        '''
    page(
        'process',
        'Our process & AI',
        f'''
        <section class="wide-hero has-art lavender">
            {label("OUR PROCESS & AI")}
            <h1>More possibilities.<br>The same human care.</h1>
            <p>Good tools help us move. Good judgement tells us where to go. Here’s how we bring both into the work.</p>
            {art('motion', 'hero-art')}
        </section>{process_content}
        <section class="section pink split-note">
            <h2>Clear boundaries.<br>Better collaboration.</h2>
            <div>
                <p>We agree suitable AI tools and data handling before using project information. Generated work is reviewed. Important facts are checked. Creative and technical decisions remain with people.</p>
                <p>AI is part of the toolkit, and we choose how much to use based on the project—not a promise that everything should be automated.</p>
            </div>
        </section>{cta()}
        ''',
        '/process/',
    )
