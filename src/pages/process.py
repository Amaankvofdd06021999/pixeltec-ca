"""Process and AI page: the four project steps, drawn as a scroll story, then who does what at each."""

from components import art, cta, label
from layout import page
from content import PROCESS
from illustrations import SKETCHES

# One scene per step in PROCESS: the illustration and its handwritten aside.
SCENES = [
    ('idea', 'what if…?'),
    ('web', 'let’s try it.'),
    ('systems', 'nuts and bolts.'),
    ('rocket', 'hello, world.'),
]

# Who does what at each step: (headline, people lead, AI assists, you get).
ROLES = [
    (
        'What is worth solving?',
        'Interviews, problem framing, business priorities, scope.',
        'Research organisation, pattern finding, questions to investigate.',
        'An agreed scope, first concepts and a fixed quote.',
    ),
    (
        'Make the important calls early.',
        'Creative direction, user flows, test design, decisions.',
        'Alternative directions, rough content, prototype scaffolding, organising feedback.',
        'A chosen direction and a prototype tested with real users.',
    ),
    (
        'Bring the details together.',
        'Visual craft, architecture, code review, accessibility, QA.',
        'Repetitive code, component drafts, documentation, test ideas.',
        'A working product or a complete creative system, reviewed weekly.',
    ),
    (
        'Help it find its feet.',
        'Launch approval, handover, training, priorities for what comes next.',
        'Feedback organisation and approved routine automation.',
        'A considered launch, 30 days of support and an optional care plan.',
    ),
]


def story():
    count = len(PROCESS)
    dots = '<i></i>'.join(
        f'<span data-story-dot="{i}"{" class=active" if i == 0 else ""}>0{i+1}</span>' for i in range(count)
    )
    scenes = ''.join(
        f'<div class="story-scene{" active" if i == 0 else ""}" data-scene="{i}">{SKETCHES[name]()}<span class="aside">{aside}</span></div>'
        for i, (name, aside) in enumerate(SCENES)
    )
    captions = ''.join(
        f'<div data-story-copy="{i}"{" class=active" if i == 0 else ""}><span>0{i+1} / {name.upper()}</span><h3>{name}</h3><p>{text}</p></div>'
        for i, (name, text) in enumerate(PROCESS)
    )
    return f'''
    <section class="story" id="from-scribble" style="--steps: {count}">
        <div class="story-sticky">
            <div class="story-heading">
                {label('GOOD THINGS TAKE SHAPE')}
                <h2>How a project runs,<br>from sprint to launch.</h2>
                <div class="story-progress" aria-label="Story progress">{dots}</div>
                <span class="aside story-aside">Keep scrolling.<br>Watch an idea grow. ↓</span>
            </div>
            <div class="story-stage">{scenes}</div>
            <div class="story-captions">{captions}</div>
        </div>
    </section>
    '''


def build():
    chapters = ''
    for i, ((name, text), (title, human, ai, out)) in enumerate(zip(PROCESS, ROLES)):
        chapters += f'''
        <section class="step-chapter section {"cream" if i % 2 == 0 else "blue"}">
            <div class="step-number" aria-hidden="true">0{i+1}</div>
            <div class="step-main">
                {label(f"STEP 0{i+1} / {name.upper()}")}
                <h2>{title}</h2>
                <p class="step-lead">{text}</p>
                <div class="step-cards">
                    <div class="step-card step-people"><span class="step-icon" aria-hidden="true">✳</span><b>People lead</b><p>{human}</p></div>
                    <div class="step-card step-ai"><span class="step-icon" aria-hidden="true">✧</span><b>AI assists</b><p>{ai}</p></div>
                    <div class="step-card step-get"><span class="step-icon" aria-hidden="true">{i+1}/{len(PROCESS)}</span><b>You get</b><p>{out}</p></div>
                </div>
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
            <p>Four steps, the same for every service. Good tools help us move. Good judgement tells us where to go.</p>
            {art('motion', 'hero-art')}
        </section>{story()}{chapters}
        <section class="section pink split-note">
            <h2>Clear boundaries.<br>Better collaboration.</h2>
            <div>
                <p>We agree suitable AI tools and data handling before using project information. Generated work is reviewed. Important facts are checked. Creative and technical decisions remain with people.</p>
                <p>AI is part of the toolkit, and we choose how much to use based on the project—not a promise that everything should be automated.</p>
            </div>
        </section>{cta()}
        ''',
        '/process/',
        desc='How a Pixeltec project runs in four steps: a paid one-week Discovery Sprint, design and validation, build, then launch with 30 days of support. Plus how we use AI, with people in charge.',
    )
