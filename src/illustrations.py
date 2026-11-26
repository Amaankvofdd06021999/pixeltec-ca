"""Original Pixeltec vector illustrations.

Every illustration is an inline SVG whose parts carry class names. src/static/art.css animates
those parts and src/static/art.js feeds it scroll progress and pointer position, so the artwork
here stays plain geometry. Keep each element on one line: the build strips newlines and
indentation, which would join numbers split across lines.
"""

import math

_GROUP = '<g class="art-ink" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'


def _art(name, label, inner, box='0 0 640 560'):
    return (
        f'<svg class="sketch art art-{name}" viewBox="{box}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
        + _GROUP
        + inner
        + '</g></svg>'
    )


def _plus(cx, cy, r):
    return f'M{cx - r} {cy}h{2 * r}M{cx} {cy - r}v{2 * r}'


def _star(cx, cy, r):
    k = round(r * 0.28, 1)
    return (
        f'M{cx} {cy - r}L{cx + k} {cy - k}L{cx + r} {cy}L{cx + k} {cy + k}'
        f'L{cx} {cy + r}L{cx - k} {cy + k}L{cx - r} {cy}L{cx - k} {cy - k}Z'
    )


def _gear(cx, cy, outer, inner, teeth):
    points = []
    step = math.pi / teeth
    for i in range(teeth * 2):
        radius = outer if i % 2 == 0 else inner
        for nudge in (-0.3, 0.3):
            angle = (i + nudge) * step
            points.append(f'{cx + radius * math.cos(angle):.1f} {cy + radius * math.sin(angle):.1f}')
    return 'M' + 'L'.join(points) + 'Z'


def lightbulb():
    return _art(
        'idea',
        'A lightbulb that lights up',
        f'''
        <g class="rays"><path d="M320 52V18M210 86L188 58M430 86L452 58M138 176L102 164M502 176L538 164M128 290L92 302M512 290L548 302"/></g>
        <g class="bulb">
        <path class="glass" d="M250 372Q246 318 212 284Q168 238 186 172Q208 96 320 94Q432 96 454 172Q472 238 428 284Q394 318 390 372Z" fill="var(--paper)"/>
        <path class="filament" d="M288 370L297 270Q270 264 276 242Q284 222 304 246Q320 264 336 246Q356 222 364 242Q370 264 343 270L352 370" stroke-width="6"/>
        <path d="M228 152Q206 196 222 238" stroke-width="5" opacity=".45"/>
        </g>
        <g class="base"><path d="M252 372H388L381 446H259Z" fill="var(--blue)"/><path d="M257 397H383M259 421H381" stroke-width="5"/><path d="M286 446Q320 490 354 446Z" fill="currentColor"/></g>
        <g class="floaters">
        <path class="f1" d="{_plus(96, 96, 14)}"/>
        <path class="f2" d="{_star(548, 400, 24)}" fill="var(--yellow)" stroke-width="5"/>
        <path class="f3" d="M64 420q14-16 28 0t28 0" stroke-width="5"/>
        <circle class="f4" cx="560" cy="110" r="9" fill="var(--coral)" stroke-width="5"/>
        <path class="f5" d="{_plus(520, 482, 10)}" stroke-width="5"/>
        </g>
        <path d="M216 522Q320 506 424 522" stroke-width="4" opacity=".4"/>
        ''',
    )


def browser():
    return _art(
        'web',
        'A website with a cursor pressing its button',
        '''
        <path d="M84 92Q84 70 106 70H534Q556 70 556 92V420Q556 442 534 442H106Q84 442 84 420Z" fill="var(--paper)"/>
        <path d="M84 124H556"/>
        <circle cx="114" cy="97" r="7" fill="var(--coral)" stroke-width="4"/><circle cx="138" cy="97" r="7" fill="var(--yellow)" stroke-width="4"/><circle cx="162" cy="97" r="7" fill="var(--blue)" stroke-width="4"/>
        <rect x="204" y="85" width="232" height="24" rx="12" fill="var(--lavender)" stroke-width="4"/>
        <g class="web-copy"><path d="M120 172H296M120 204H258" stroke-width="16"/><path d="M118 236H232" stroke-width="6" opacity=".5"/></g>
        <rect class="web-btn" x="116" y="262" width="122" height="42" rx="21" fill="var(--yellow)"/>
        <path class="burst" d="M250 254l10-14M256 283h20M250 312l10 14" stroke-width="5"/>
        <g class="web-image"><rect x="340" y="150" width="186" height="156" rx="10" fill="var(--blue)"/><circle class="sun" cx="482" cy="204" r="17" fill="var(--yellow)" stroke-width="5"/><path d="M344 302L402 226L436 264L466 222L522 302Z" fill="var(--paper)" stroke-width="5"/></g>
        <g class="card" style="--i:0"><rect x="116" y="334" width="126" height="84" rx="8" fill="var(--pink)" stroke-width="5"/><path d="M134 362H206M134 386H184" stroke-width="5"/></g>
        <g class="card" style="--i:1"><rect x="257" y="334" width="126" height="84" rx="8" fill="var(--lavender)" stroke-width="5"/><path d="M275 362H347M275 386H325" stroke-width="5"/></g>
        <g class="card" style="--i:2"><rect x="398" y="334" width="126" height="84" rx="8" fill="var(--blue)" stroke-width="5"/><path d="M416 362H488M416 386H466" stroke-width="5"/></g>
        <g class="cursor"><path d="M0 0V52L14 40L25 64L37 59L26 36L45 35Z" fill="var(--coral)" stroke-width="5"/></g>
        <path d="M190 506Q320 488 450 506" stroke-width="4" opacity=".4"/>
        ''',
    )


def system():
    flow_a = 'M152 188V300Q152 366 220 366'
    flow_b = 'M488 188V300Q488 366 420 366'
    flow_c = 'M240 128H400'
    return _art(
        'systems',
        'Connected business tools passing work between them',
        f'''
        <g class="no-draw"><path class="flow" d="{flow_a}"/><path class="flow" d="{flow_b}"/><path class="flow" d="{flow_c}"/><path class="flow" d="M320 432V470"/></g>
        <g class="packets" stroke="none" fill="var(--coral)">
        <circle r="8"><animateMotion dur="2.6s" repeatCount="indefinite" path="{flow_a}"/></circle>
        <circle r="8"><animateMotion dur="2.6s" begin="-1.3s" repeatCount="indefinite" path="{flow_b}"/></circle>
        <circle r="8"><animateMotion dur="2s" begin="-0.6s" repeatCount="indefinite" path="{flow_c}"/></circle>
        </g>
        <g class="node"><rect x="64" y="70" width="176" height="118" rx="12" fill="var(--blue)"/><path d="M90 106H196" stroke-width="12"/><path d="M88 134H180M88 158H150" stroke-width="5"/></g>
        <g class="node"><rect x="400" y="70" width="176" height="118" rx="12" fill="var(--yellow)"/>
        <path d="M424 92h18v18h-18ZM424 120h18v18h-18ZM424 148h18v18h-18Z" fill="var(--paper)" stroke-width="4"/>
        <path d="M456 101H548M456 129H532M456 157H520" stroke-width="5"/>
        <g class="no-draw" stroke-width="5"><path class="tick" style="--i:0" pathLength="1" d="M427 101l5 5l8-10"/><path class="tick" style="--i:1" pathLength="1" d="M427 129l5 5l8-10"/><path class="tick" style="--i:2" pathLength="1" d="M427 157l5 5l8-10"/></g></g>
        <path class="gear g1" d="{_gear(320, 128, 36, 27, 9)}" fill="var(--paper)" stroke-width="5"/><circle cx="320" cy="128" r="9" fill="currentColor" stroke="none"/>
        <path class="gear g2" d="{_gear(366, 180, 24, 17, 7)}" fill="var(--coral)" stroke-width="5"/><circle cx="366" cy="180" r="6" fill="currentColor" stroke="none"/>
        <g class="node"><rect x="220" y="300" width="200" height="132" rx="12" fill="var(--paper)"/>
        <rect class="bar" style="--i:0" x="250" y="382" width="22" height="30" fill="var(--blue)" stroke-width="4"/><rect class="bar" style="--i:1" x="286" y="364" width="22" height="48" fill="var(--blue)" stroke-width="4"/><rect class="bar" style="--i:2" x="322" y="346" width="22" height="66" fill="var(--coral)" stroke-width="4"/><rect class="bar" style="--i:3" x="358" y="328" width="22" height="84" fill="var(--coral)" stroke-width="4"/>
        <path d="M242 412H398" stroke-width="5"/></g>
        <g class="done-pill"><rect class="done" x="250" y="470" width="140" height="46" rx="23" fill="var(--pink)"/><path d="M292 493l12 12l24-26"/></g>
        ''',
    )


def brand():
    petals = ''.join(
        f'<path d="M260 196C234 168 240 128 260 112C280 128 286 168 260 196Z" fill="var(--c{1 + k % 2})" stroke-width="5" transform="rotate({k * 60} 260 196)"/>'
        for k in range(6)
    )
    swatches = ''.join(
        f'<circle class="sw" style="--i:{i}" cx="{170 + i * 60}" cy="410" r="24" fill="var(--c{i + 1})" stroke-width="5"/>'
        for i in range(4)
    )
    return _art(
        'brand',
        'A brand identity board with a mark, colours and type',
        f'''
        <rect x="96" y="66" width="330" height="410" rx="10" fill="var(--paper)"/>
        <g class="petals">{petals}<circle cx="260" cy="196" r="15" fill="var(--c3)" stroke-width="5"/></g>
        <path d="M178 304H342" stroke-width="18"/><path d="M206 338H314" stroke-width="6" opacity=".5"/>
        <g class="swatches">{swatches}</g>
        <g class="spec"><rect x="392" y="150" width="176" height="156" rx="10" fill="var(--lavender)"/><text x="410" y="238" font-size="86">Aa</text><path d="M414 266H544M414 286H512" stroke-width="5"/></g>
        <g class="no-draw"><path class="squiggle" pathLength="1" d="M150 520Q190 494 230 520T310 520T390 520T470 520" stroke-width="6"/></g>
        <g class="brand-pencil"><path d="M556 344L584 358L520 486L492 472Z" fill="var(--yellow)" stroke-width="5"/><path d="M492 472L520 486L488 520Z" fill="var(--paper)" stroke-width="5"/><path d="M556 344L584 358L592 340L564 326Z" fill="var(--coral)" stroke-width="5"/></g>
        <g class="floaters"><path class="f1" d="{_star(62, 118, 22)}" fill="var(--yellow)" stroke-width="5"/><path class="f2" d="{_plus(498, 92, 12)}" stroke-width="5"/><circle class="f3" cx="52" cy="330" r="9" fill="var(--coral)" stroke-width="5"/></g>
        ''',
    )


def motion():
    arc = 'M112 322Q172 118 232 322Q282 190 332 322Q372 240 412 322Q444 274 476 322'
    ticks = ''.join(f'M{96 + i * 44} 400v{16 if i % 2 == 0 else 9}' for i in range(11))
    keys = ''.join(
        f'<path d="M{x} 394l9 9l-9 9l-9-9Z" fill="var(--yellow)" stroke-width="4"/>' for x in (140, 272, 404)
    )
    return _art(
        'motion',
        'A video player with a bouncing ball and a timeline',
        f'''
        <rect x="70" y="60" width="500" height="296" rx="14" fill="var(--blue)"/>
        <g class="no-draw"><path class="arc" d="{arc}" stroke-width="4" opacity=".55"/></g>
        <g class="skins" stroke-width="4" opacity=".35"><circle cx="172" cy="220" r="16"/><circle cx="282" cy="256" r="16"/><circle cx="372" cy="281" r="16"/></g>
        <circle class="ball" r="17" fill="var(--coral)" stroke-width="5"><animateMotion dur="2.6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines=".4 0 .6 1" path="{arc}"/></circle>
        <g class="play"><circle cx="500" cy="118" r="34" fill="var(--paper)" stroke-width="5"/><path class="play-icon" d="M490 102L518 118L490 134Z" fill="currentColor" stroke-width="4"/><path class="pause-icon" d="M491 104V132M509 104V132" stroke-width="8"/></g>
        <rect x="70" y="400" width="500" height="92" rx="10" fill="var(--paper)"/>
        <path d="{ticks}" stroke-width="4"/>
        <rect x="96" y="430" width="186" height="20" rx="6" fill="var(--coral)" stroke-width="4"/><rect x="296" y="430" width="232" height="20" rx="6" fill="var(--lavender)" stroke-width="4"/><rect x="140" y="460" width="264" height="18" rx="6" fill="var(--yellow)" stroke-width="4"/>
        <g class="keys">{keys}</g>
        <g class="playhead"><path d="M88 372H108L98 388Z" fill="currentColor" stroke-width="4"/><path d="M98 388V500" stroke-width="5"/></g>
        <g class="floaters"><path class="f1" d="{_plus(46, 196, 12)}" stroke-width="5"/><path class="f2" d="{_star(596, 268, 18)}" fill="var(--yellow)" stroke-width="5"/></g>
        ''',
    )


def crm():
    flow = 'M190 250V318Q190 340 212 340H262'
    leads = ''.join(
        f'<circle class="lead" style="--i:{i};--dx:{dx}px" cx="{x}" cy="{y}" r="13" fill="var(--{c})" stroke-width="5"/>'
        for i, (x, y, dx, c) in enumerate([(140, 50, 50, 'coral'), (192, 30, -2, 'blue'), (244, 54, -54, 'pink')])
    )
    columns = ''.join(
        f'<rect class="col{" won" if i == 2 else ""}" style="--i:{i}" x="{280 + i * 103}" y="284" width="88" height="176" rx="8" fill="var(--lavender)" stroke-width="4"/>'
        for i in range(3)
    )
    cards = ''.join(
        f'<rect class="col" style="--i:{i}" x="{292 + i * 103}" y="324" width="64" height="28" rx="6" fill="var(--paper)" stroke-width="4"/>'
        for i in range(3)
    )
    return _art(
        'crm',
        'Leads dropping into a funnel and moving across a sales pipeline, with a text reply on a phone',
        f'''
        <g class="leads">{leads}</g>
        <g class="funnel"><path d="M80 92H300L222 204V250H158V204Z" fill="var(--yellow)"/><path d="M112 132H268" stroke-width="5" opacity=".5"/></g>
        <g class="no-draw"><path class="flow" d="{flow}"/></g>
        <g class="packets" stroke="none" fill="var(--coral)"><circle r="8"><animateMotion dur="1.8s" repeatCount="indefinite" path="{flow}"/></circle></g>
        <rect x="262" y="266" width="330" height="214" rx="12" fill="var(--paper)"/>
        {columns}
        <path d="M292 304H352M395 304H455M528 304H558" stroke-width="8"/>
        <g class="no-draw" stroke-width="5"><path class="tick" pathLength="1" d="M498 304l7 7l13-15"/></g>
        {cards}
        <g class="deal"><rect x="292" y="366" width="64" height="30" rx="6" fill="var(--coral)" stroke-width="4"/><path d="M304 381H340" stroke-width="4"/></g>
        <g class="phone-wrap"><g class="phone">
        <rect x="62" y="300" width="112" height="200" rx="18" fill="var(--blue)"/>
        <rect x="76" y="322" width="84" height="150" rx="8" fill="var(--paper)" stroke-width="4"/>
        <rect class="msg" style="--i:0" x="84" y="334" width="56" height="22" rx="10" fill="var(--lavender)" stroke-width="4"/>
        <rect class="msg" style="--i:1" x="96" y="366" width="56" height="22" rx="10" fill="var(--coral)" stroke-width="4"/>
        <g class="typing" stroke="none" fill="currentColor"><circle class="dot" style="--i:0" cx="104" cy="414" r="4"/><circle class="dot" style="--i:1" cx="118" cy="414" r="4"/><circle class="dot" style="--i:2" cx="132" cy="414" r="4"/></g>
        <path d="M106 486H130" stroke-width="5"/>
        </g></g>
        <g class="floaters"><path class="f1" d="{_plus(592, 72, 12)}" stroke-width="5"/><path class="f2" d="{_star(430, 96, 20)}" fill="var(--yellow)" stroke-width="5"/><circle class="f3" cx="36" cy="250" r="9" fill="var(--coral)" stroke-width="5"/></g>
        ''',
    )


_MINI = '0 0 240 150'


def pipeline():
    cols = ''.join(
        f'<rect class="{"col won" if i == 2 else "col"}" x="{24 + i * 68}" y="26" width="56" height="100" rx="6" fill="var(--lavender)" stroke-width="4"/>'
        for i in range(3)
    )
    cards = ''.join(
        f'<rect x="{32 + i * 68}" y="52" width="40" height="18" rx="4" fill="var(--paper)" stroke-width="4"/>' for i in range(3)
    )
    return _art(
        'pipeline',
        'A pipeline board with a deal moving to the won column',
        f'''
        <rect x="10" y="10" width="220" height="130" rx="10" fill="var(--paper)" stroke-width="5"/>
        {cols}<path d="M34 40h36M102 40h36M170 40h36" stroke-width="5"/>{cards}
        <g class="deal"><rect x="32" y="84" width="40" height="22" rx="4" fill="var(--coral)" stroke-width="4"/></g>
        ''',
        box=_MINI,
    )


def leadform():
    return _art(
        'leadform',
        'A lead form filling itself in and booking a day on the calendar',
        f'''
        <rect x="16" y="10" width="136" height="130" rx="10" fill="var(--paper)" stroke-width="5"/>
        <rect x="32" y="28" width="104" height="20" rx="5" fill="none" stroke-width="4"/><rect x="32" y="58" width="104" height="20" rx="5" fill="none" stroke-width="4"/>
        <g class="no-draw" stroke-width="4"><path class="write" style="--i:0" pathLength="1" d="M42 38H104"/><path class="write" style="--i:1" pathLength="1" d="M42 68H92"/></g>
        <g class="send"><rect class="send-btn" x="32" y="94" width="62" height="26" rx="13" fill="var(--blue)" stroke-width="4"/></g>
        <path d="M152 84H168" stroke-width="4"/>
        <rect x="170" y="46" width="58" height="60" rx="8" fill="var(--paper)" stroke-width="5"/><path d="M170 64H228" stroke-width="4"/><path d="M186 38v14M212 38v14" stroke-width="5"/>
        <rect class="day" x="189" y="74" width="20" height="22" rx="4" fill="var(--lavender)" stroke-width="3"/>
        <g class="no-draw"><path class="tick" pathLength="1" d="M193 85l4 4l8-9" stroke-width="3"/></g>
        ''',
        box=_MINI,
    )


def autoflow():
    return _art(
        'autoflow',
        'An email, a short wait and a text reply sent automatically',
        f'''
        <g class="no-draw"><path class="flow" d="M70 74H96M144 74H172" stroke-width="4"/></g>
        <g class="packets" stroke="none" fill="var(--coral)"><circle r="5"><animateMotion dur="2s" repeatCount="indefinite" path="M70 74H172"/></circle></g>
        <rect x="12" y="54" width="58" height="40" rx="6" fill="var(--paper)" stroke-width="5"/><path d="M15 58L41 78L67 58" stroke-width="4"/>
        <circle cx="120" cy="74" r="24" fill="var(--yellow)" stroke-width="5"/><path d="M120 60V74H131" stroke-width="4"/>
        <g class="bubble"><path d="M186 92L182 106L200 92" fill="var(--lavender)" stroke-width="4"/><rect class="bubble-fill" x="172" y="52" width="58" height="42" rx="16" fill="var(--lavender)" stroke-width="5"/>
        <g stroke="none" fill="currentColor"><circle class="dot" style="--i:0" cx="190" cy="73" r="3.5"/><circle class="dot" style="--i:1" cx="201" cy="73" r="3.5"/><circle class="dot" style="--i:2" cx="212" cy="73" r="3.5"/></g></g>
        ''',
        box=_MINI,
    )


def migrate():
    movers = ''.join(
        f'<circle class="mover" style="--i:{i};--dy:{dy}px" cx="50" cy="75" r="7" fill="var(--{c})" stroke-width="3"/>'
        for i, (dy, c) in enumerate([(-25, 'coral'), (1, 'yellow'), (27, 'pink')])
    )
    return _art(
        'migrate',
        'Contacts moving from an old spreadsheet into a new CRM',
        f'''
        <g class="sheet"><rect x="10" y="30" width="80" height="90" rx="6" fill="var(--paper)" stroke-width="5"/><path d="M10 60H90M10 90H90M50 30V120" stroke-width="3"/></g>
        <g class="no-draw"><path class="flow" d="M96 75H144" stroke-width="4"/></g>
        <rect x="150" y="24" width="80" height="102" rx="10" fill="var(--blue)" stroke-width="5"/>
        <circle cx="168" cy="50" r="7" fill="var(--paper)" stroke-width="3"/><circle cx="168" cy="76" r="7" fill="var(--paper)" stroke-width="3"/><circle cx="168" cy="102" r="7" fill="var(--paper)" stroke-width="3"/>
        <path d="M182 50H216M182 76H216M182 102H216" stroke-width="4"/>
        {movers}
        ''',
        box=_MINI,
    )


def roadmap():
    road = 'M40 236C100 236 110 220 160 220S400 240 480 240S720 220 800 220S1040 240 1120 240S1200 226 1240 226'
    stops = ''.join(
        f'<g class="stop" style="--at:{at}"><circle cx="{x}" cy="{y}" r="12" fill="var(--paper)" stroke-width="5"/><circle class="stop-on" cx="{x}" cy="{y}" r="7" fill="var(--yellow)" stroke="none"/></g>'
        for x, y, at in [(160, 220, 0.1), (480, 240, 0.37), (800, 220, 0.63), (1120, 240, 0.9)]
    )
    people = ''.join(
        f'<g class="person" style="--i:{i}"><circle cx="{x}" cy="{y}" r="14" fill="var(--{c})" stroke-width="5"/><path d="M{x - 22} {y + 46}Q{x} {y + 14} {x + 22} {y + 46}" stroke-width="5"/></g>'
        for i, (x, y, c) in enumerate([(1080, 146, 'lavender'), (1120, 138, 'yellow'), (1160, 146, 'pink')])
    )
    lanes = ''.join(
        f'<rect x="{414 + i * 48}" y="76" width="36" height="90" rx="5" fill="var(--paper)" stroke-width="4"/>' for i in range(3)
    )
    slots = ''.join(
        f'<rect class="slot" style="--i:{i}" x="{x}" y="{y}" width="26" height="16" rx="4" fill="var(--{c})" stroke-width="4"/>'
        for i, (x, y, c) in enumerate([(419, 86, 'coral'), (467, 86, 'yellow'), (419, 110, 'yellow'), (515, 86, 'coral')])
    )
    return _art(
        'roadmap',
        'A road with four stops: a map, a pipeline plan, a tested workflow and a team switching it on',
        f'''
        <path class="road" d="{road}" stroke-width="6"/>
        <path class="trail" pathLength="1" d="{road}" stroke="var(--coral)" stroke-width="6"/>
        {stops}
        <g class="stn" style="--at:0.1;--i:0">
        <path d="M85 66L135 50L185 66L235 50V164L185 180L135 164L85 180Z" fill="var(--paper)"/><path d="M135 50V164M185 66V180" stroke-width="4"/>
        <g class="no-draw"><path class="flow" d="M100 156Q120 110 150 128T214 90" stroke-width="4"/></g>
        <g class="pin"><path d="M214 84C202 68 198 60 198 54a16 16 0 0 1 32 0c0 6-4 14-16 30Z" fill="var(--coral)" stroke-width="5"/><circle cx="214" cy="54" r="5" fill="var(--paper)" stroke-width="3"/></g>
        </g>
        <g class="stn" style="--at:0.37;--i:1">
        <rect x="400" y="46" width="160" height="134" rx="10" fill="var(--lavender)"/>
        <path d="M414 62h36M462 62h36M510 62h36" stroke-width="6"/>
        {lanes}{slots}
        <g class="pen"><path d="M576 66L590 72L562 156L548 150Z" fill="var(--yellow)" stroke-width="5"/><path d="M548 150L562 156L552 172Z" fill="var(--paper)" stroke-width="5"/></g>
        </g>
        <g class="stn" style="--at:0.63;--i:2">
        <path d="M800 66V76M800 124L760 150M800 124L840 150" stroke-width="5"/>
        <circle cx="800" cy="52" r="14" fill="var(--yellow)" stroke-width="5"/>
        <path d="M800 76L824 100L800 124L776 100Z" fill="var(--paper)" stroke-width="5"/>
        <rect x="732" y="150" width="44" height="30" rx="6" fill="var(--lavender)" stroke-width="5"/><rect x="824" y="150" width="44" height="30" rx="6" fill="var(--coral)" stroke-width="5"/>
        <g class="no-draw" stroke-width="5"><path class="tick" style="--i:0" pathLength="1" d="M744 165l6 6l12-12"/><path class="tick" style="--i:1" pathLength="1" d="M836 165l6 6l12-12"/></g>
        <g class="packets" stroke="none"><circle r="6" fill="var(--coral)"><animateMotion dur="2.4s" repeatCount="indefinite" path="M800 52V124L754 152"/></circle><circle r="6" fill="currentColor"><animateMotion dur="2.4s" begin="-1.2s" repeatCount="indefinite" path="M800 52V124L846 152"/></circle></g>
        </g>
        <g class="stn s4" style="--at:0.9;--i:3">
        <rect x="1060" y="56" width="120" height="52" rx="26" fill="var(--paper)" stroke="none"/>
        <rect class="track-on" x="1060" y="56" width="120" height="52" rx="26" fill="var(--yellow)" stroke="none"/>
        <rect x="1060" y="56" width="120" height="52" rx="26" fill="none" stroke-width="5"/>
        <circle class="knob" cx="1086" cy="82" r="18" fill="var(--coral)" stroke-width="5"/>
        {people}
        </g>
        <g class="no-brush token" style="offset-path: path('{road}')"><circle r="15" fill="var(--coral)" stroke-width="5"/><circle r="5" fill="var(--paper)" stroke="none"/></g>
        <g class="floaters"><path class="f1" d="{_plus(40, 70, 12)}" stroke-width="5"/><path class="f2" d="{_star(640, 70, 20)}" fill="var(--yellow)" stroke-width="5"/><circle class="f3" cx="1240" cy="80" r="9" fill="var(--coral)" stroke-width="5"/></g>
        ''',
        box='0 0 1280 300',
    )


def rocket():
    return _art(
        'rocket',
        'A rocket lifting off',
        f'''
        <g class="stars"><path class="s1" d="{_star(96, 96, 22)}" fill="var(--yellow)" stroke-width="5"/><path class="s2" d="{_plus(546, 86, 13)}" stroke-width="5"/><path class="s3" d="{_star(566, 300, 16)}" fill="var(--paper)" stroke-width="5"/><path class="s4" d="{_plus(70, 300, 10)}" stroke-width="5"/><circle class="s5" cx="470" cy="46" r="7" fill="var(--coral)" stroke-width="4"/></g>
        <g class="planet"><circle cx="524" cy="456" r="34" fill="var(--lavender)" stroke-width="5"/><path d="M476 470Q524 498 578 440" stroke-width="5"/></g>
        <g class="speed"><path d="M150 392L96 446M196 434L150 480M118 344L78 384" stroke-width="5"/></g>
        <g class="puffs" stroke-width="5"><circle class="p1" cx="150" cy="494" r="26" fill="var(--paper)"/><circle class="p2" cx="196" cy="514" r="18" fill="var(--paper)"/><circle class="p3" cx="108" cy="520" r="14" fill="var(--paper)"/></g>
        <g class="fly"><g transform="rotate(38 320 280)">
        <g class="flame"><path d="M282 404Q262 470 320 548Q378 470 358 404Z" fill="var(--coral)" stroke-width="5"/><path d="M298 404Q290 448 320 496Q350 448 342 404Z" fill="var(--yellow)" stroke-width="5"/></g>
        <path d="M262 312Q200 348 204 432L270 392Z" fill="var(--coral)"/><path d="M378 312Q440 348 436 432L370 392Z" fill="var(--coral)"/>
        <path d="M320 44Q232 150 250 330L264 404H376L390 330Q408 150 320 44Z" fill="var(--paper)"/>
        <path d="M320 44Q278 92 262 150H378Q362 92 320 44Z" fill="var(--blue)"/>
        <circle cx="320" cy="226" r="37" fill="var(--blue)"/><circle cx="320" cy="226" r="22" stroke-width="4"/><g class="no-brush"><path d="M306 216q6-10 18-10" stroke="var(--paper)" stroke-width="5"/></g>
        <path d="M252 322H388"/><path d="M320 340V404" stroke-width="5"/>
        <path d="M284 404H356L348 426H292Z" fill="currentColor"/>
        </g></g>
        ''',
    )


def product():
    return _art(
        'product',
        'A phone prototype assembled from interface components',
        f'''
        <g class="no-draw"><path class="flow" d="M180 166H214M172 318H214M460 180H426M486 330H426" stroke-width="5"/></g>
        <g class="comp from-left" style="--i:0"><rect x="60" y="120" width="120" height="92" rx="10" fill="var(--pink)" stroke-width="5"/><path d="M62 122L178 210M178 122L62 210" stroke-width="4"/></g>
        <g class="comp from-left" style="--i:1"><rect x="68" y="298" width="104" height="40" rx="20" fill="var(--yellow)" stroke-width="5"/><path d="M94 318H146" stroke-width="5"/></g>
        <g class="comp from-right" style="--i:0"><rect x="460" y="148" width="124" height="66" rx="10" fill="var(--lavender)" stroke-width="5"/><path d="M478 172H552M478 192H528" stroke-width="5"/></g>
        <g class="comp from-right" style="--i:1"><circle cx="522" cy="330" r="36" fill="var(--blue)" stroke-width="5"/><path d="M505 330l12 12l22-24"/></g>
        <rect x="214" y="36" width="212" height="452" rx="30" fill="var(--paper)"/>
        <path d="M292 60H348" stroke-width="8"/><path d="M290 466H350" stroke-width="5"/>
        <circle cx="262" cy="118" r="19" fill="var(--coral)" stroke-width="5"/><path d="M294 110H388M294 130H352" stroke-width="5"/>
        <rect x="238" y="158" width="164" height="100" rx="12" fill="var(--blue)" stroke-width="5"/>
        <g class="no-draw"><path class="chart" pathLength="1" d="M254 236L286 206L316 222L352 184L388 198" stroke-width="5"/></g>
        <path d="M240 296H318" stroke-width="5"/>
        <rect class="toggle-track" x="346" y="281" width="56" height="30" rx="15" fill="var(--lavender)" stroke-width="5"/><circle class="toggle-knob" cx="362" cy="296" r="9" fill="currentColor" stroke="none"/>
        <path d="M240 344H402" stroke-width="5"/><circle class="slider-knob" cx="240" cy="344" r="11" fill="var(--yellow)" stroke-width="5"/>
        <rect class="cta" x="238" y="382" width="164" height="46" rx="23" fill="var(--yellow)" stroke-width="5"/><path d="M290 405H350" stroke-width="5"/>
        <g class="floaters"><path class="f1" d="{_plus(120, 440, 12)}" stroke-width="5"/><path class="f2" d="{_star(534, 462, 20)}" fill="var(--yellow)" stroke-width="5"/></g>
        ''',
    )


def notebook():
    rings = ''.join(f'M304 {150 + i * 62}q16-16 32 0' for i in range(5))
    return _art(
        'notebook',
        'An open notebook with notes being written',
        f'''
        <path d="M80 132L310 112V452L80 472Z" fill="var(--paper)"/><path d="M330 112L560 132V472L330 452Z" fill="var(--paper)"/>
        <path d="M320 104V458"/><path d="{rings}" stroke-width="5"/>
        <g class="no-draw" stroke-width="5"><path class="write" style="--i:0" pathLength="1" d="M110 182L280 168"/><path class="write" style="--i:1" pathLength="1" d="M110 220L280 206"/><path class="write" style="--i:2" pathLength="1" d="M110 258L236 248"/></g>
        <path d="M110 304L272 292V402L110 414Z" fill="var(--lavender)" stroke-width="5"/><circle cx="236" cy="328" r="11" fill="var(--yellow)" stroke-width="4"/><path d="M118 406L164 350L196 380L226 348L268 398" stroke-width="5"/>
        <path d="M362 166L500 176" stroke-width="14"/>
        <g class="no-draw" stroke-width="5"><path class="write" style="--i:3" pathLength="1" d="M360 208L530 222"/><path class="write" style="--i:4" pathLength="1" d="M360 244L530 258"/><path class="write" style="--i:5" pathLength="1" d="M360 280L476 290"/></g>
        <g class="sticky"><path d="M426 326L532 334L526 432L420 424Z" fill="var(--yellow)" stroke-width="5"/><path d="M446 362L506 366M444 390L490 393" stroke-width="5"/></g>
        <g class="ribbon"><path d="M482 124V214L499 198L516 214V127Z" fill="var(--coral)" stroke-width="5"/></g>
        <g class="note-pencil"><path d="M420 470L432 448L560 490L548 512Z" fill="var(--yellow)" stroke-width="5"/><path d="M560 490L548 512L592 510Z" fill="var(--paper)" stroke-width="5"/><path d="M420 470L432 448L412 442L400 464Z" fill="var(--coral)" stroke-width="5"/></g>
        <g class="floaters"><path class="f1" d="{_star(586, 74, 20)}" fill="var(--yellow)" stroke-width="5"/><path class="f2" d="{_plus(46, 86, 12)}" stroke-width="5"/></g>
        ''',
    )


def bubbles():
    return _art(
        'bubbles',
        'Speech bubbles with a question and an answer on its way',
        f'''
        <g class="bubble b1"><path d="M84 112Q84 80 116 80H364Q396 80 396 112V252Q396 284 364 284H214L150 340L164 284H116Q84 284 84 252Z" fill="var(--paper)"/>
        <g class="mark"><path d="M200 156Q204 122 242 122Q282 124 280 160Q278 184 246 198V218" stroke-width="14"/><circle cx="246" cy="248" r="9" fill="currentColor" stroke="none"/></g></g>
        <g class="bubble b2"><path d="M300 332Q300 304 328 304H528Q556 304 556 332V420Q556 448 528 448H500L512 496L452 448H328Q300 448 300 420Z" fill="var(--yellow)"/>
        <g class="dots" stroke="none" fill="currentColor"><circle style="--i:0" cx="386" cy="376" r="11"/><circle style="--i:1" cx="428" cy="376" r="11"/><circle style="--i:2" cx="470" cy="376" r="11"/></g>
        <path class="answer" d="M398 376l20 20l40-44" stroke-width="10"/></g>
        <g class="bubble b3"><path d="M452 108Q452 88 472 88H540Q560 88 560 108V150Q560 170 540 170H502L484 192L488 170H472Q452 170 452 150Z" fill="var(--coral)" stroke-width="5"/><path d="M506 108V134" stroke-width="8"/><circle cx="506" cy="152" r="5" fill="currentColor" stroke="none"/></g>
        <g class="floaters"><path class="f1" d="{_plus(60, 440, 13)}" stroke-width="5"/><path class="f2" d="{_star(214, 440, 20)}" fill="var(--yellow)" stroke-width="5"/><circle class="f3" cx="596" cy="250" r="8" fill="var(--blue)" stroke-width="4"/></g>
        ''',
    )


def plane():
    return _art(
        'plane',
        'A paper plane carrying a message',
        f'''
        <g class="no-draw"><path class="trail" d="M40 470Q130 500 190 440Q244 380 186 352Q130 334 138 392Q156 462 300 372" stroke-width="5"/></g>
        <g class="letter"><rect x="64" y="120" width="140" height="96" rx="8" fill="var(--yellow)" stroke-width="5"/><path d="M68 126L134 176L200 126" stroke-width="5"/></g>
        <g class="clouds" stroke-width="5"><path d="M430 470Q420 440 452 438Q462 410 496 422Q530 412 536 444Q566 448 556 474Z" fill="var(--lavender)"/><path d="M380 96Q374 76 396 74Q404 56 426 64Q448 58 452 80Q470 84 464 100Z" fill="var(--lavender)"/></g>
        <g class="plane-fly"><g class="plane-body"><path d="M300 372L318 452L366 396Z" fill="var(--blue)"/><path d="M150 300L548 150L404 430L300 372Z" fill="var(--paper)"/><path d="M300 372L548 150"/></g></g>
        <g class="floaters"><path class="f1" d="{_star(560, 300, 18)}" fill="var(--yellow)" stroke-width="5"/><path class="f2" d="{_plus(254, 110, 12)}" stroke-width="5"/></g>
        ''',
    )


_MASCOT_LABEL = 'A smiling retro computer holding a pencil'
_MASCOT_GROUP = '<g fill="none" stroke="currentColor" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">'
_MASCOT_CABLE = '''
    <g class="cable no-brush">
    <path class="cable-ghost" d="M222 735C120 742 52 806 40 905C28 1004 124 1042 132 962C138 900 44 898 -18 998C-66 1078 -112 1140 -160 1172"/>
    <path class="cable-ink" d="M222 735C120 742 52 806 40 905C28 1004 124 1042 132 962C138 900 44 898 -18 998C-66 1078 -112 1140 -160 1172"/>
    <g class="plug"><path d="M-146 1150L-196 1174L-178 1212L-128 1188Z" fill="currentColor"/><path d="M-186 1197L-203 1230M-164 1207L-181 1240"/></g>
    </g>
'''
# Group names are used by src/static/motion.js and the hero rules in src/static/style.css.
_MASCOT_BODY = '''
    <g class="left-leg"><path d="M402 780Q394 955 420 1048Q434 1104 414 1146" stroke-width="16"/><path d="M430 1138Q450 1200 404 1205L318 1207Q278 1201 294 1164Q320 1126 384 1134Z" fill="var(--paper)"/><path d="M300 1184L436 1185" stroke-width="5"/></g>
    <g class="right-leg"><path d="M598 780Q612 950 590 1040Q576 1100 598 1146" stroke-width="16"/><path d="M582 1138Q562 1200 608 1205L694 1207Q734 1201 718 1164Q692 1126 628 1134Z" fill="var(--paper)"/><path d="M576 1185L712 1184" stroke-width="5"/></g>
    <g class="left-arm"><path d="M216 448Q96 446 74 308" stroke-width="16"/><circle cx="68" cy="262" r="46" fill="var(--paper)"/><path d="M46 266Q44 248 54 238M72 262Q72 244 82 234"/></g>
    <g class="spark"><path d="M-18 214L-52 196M8 164L-6 128M72 158L78 120"/></g>
    <g class="computer-body">
    <path d="M216 152Q213 122 246 120L760 116Q793 116 795 149L801 762Q802 797 767 799L239 804Q204 804 204 769Z" fill="var(--paper)"/>
    <path class="tuft" d="M470 116Q456 70 424 54M500 114Q500 60 522 28M530 115Q552 80 588 72"/>
    <path class="screen" d="M285 216Q284 192 308 191L695 188Q720 188 721 213L725 561Q725 585 700 586L305 590Q281 590 280 566Z" fill="var(--blue)" stroke-width="6"/>
    <g class="no-brush"><path d="M314 304Q312 240 372 224" stroke="var(--paper)" stroke-width="7"/></g>
    <g class="face"><ellipse class="eye" cx="412" cy="362" rx="17" ry="31" fill="currentColor" stroke="none"/><ellipse class="eye" cx="590" cy="362" rx="17" ry="31" fill="currentColor" stroke="none"/><path class="eye-closed" d="M390 366q22 16 44 0M568 366q22 16 44 0"/><path class="smile" d="M440 444Q500 512 562 444"/><g class="no-brush"><path d="M336 446h44M622 446h44" stroke="var(--coral)" stroke-width="22"/></g></g>
    <circle class="power" cx="287" cy="692" r="14" fill="var(--yellow)" stroke-width="6"/>
    <path d="M334 682L424 681M334 705L402 704" stroke-width="6"/>
    <path d="M520 692L662 690"/>
    <path class="hatch" d="M774 262L752 304M778 336L752 384M780 416L754 464M780 496L756 544M780 576L756 624M780 656L758 700M770 724L750 764M250 742L232 776M290 748L270 782" stroke-width="5"/>
    </g>
    <g class="right-arm"><path d="M790 458Q905 472 940 374" stroke-width="16"/>
    <g class="pencil"><path d="M1019 113L1061 127L949 441L908 427Z" fill="var(--yellow)"/><path d="M908 427L949 441L905 500Z" fill="var(--paper)"/><path d="M919 482L906 477L905 500Z" fill="currentColor"/><path d="M1019 113L1061 127L1072 95L1031 81Z" fill="var(--coral)"/><path d="M1040 120L928 434" stroke-width="4"/></g>
    <circle cx="956" cy="338" r="46" fill="var(--paper)"/><path d="M936 322Q950 312 966 318M938 346Q954 338 972 344"/></g>
'''


def hero_mascot():
    '''Hero-sized character with its power cable. It sits on the hero's bottom edge at y=800.

    Legs and the cable hang below that line into the next section.
    '''
    return (
        f'<svg class="hero-mascot" viewBox="-250 0 1500 1300" role="img" aria-label="{_MASCOT_LABEL}, sitting on the edge of the page" xmlns="http://www.w3.org/2000/svg">'
        + _MASCOT_GROUP
        + _MASCOT_CABLE
        + _MASCOT_BODY
        + '</g></svg>'
    )


def mascot(cls=''):
    '''The same character without the cable, for use as a regular illustration.'''
    return (
        f'<svg class="sketch character {cls}" viewBox="-70 0 1180 1240" role="img" aria-label="{_MASCOT_LABEL}" xmlns="http://www.w3.org/2000/svg">'
        + _MASCOT_GROUP
        + _MASCOT_BODY
        + '</g></svg>'
    )


def mascot_asleep():
    '''The character dozing, for the 404 page.'''
    return mascot('asleep').replace(
        '</g></svg>',
        '<g class="zees" stroke-width="7"><path class="z1" d="M840 150h44l-44 46h44"/><path class="z2" d="M930 70h32l-32 34h32" stroke-width="6"/><path class="z3" d="M1000 10h24l-24 26h24" stroke-width="5"/></g></g></svg>',
    )


def cable():
    return '''<svg class="connection-cable" viewBox="0 0 1400 260" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><path class="cable-ghost" d="M-20 90C100 10 170 245 305 164S438 37 503 115S495 253 419 191S514 59 651 139S848 244 937 138S1008 7 1041 78S1014 228 1131 153S1290 31 1420 128"/><path class="cable-ink" d="M-20 90C100 10 170 245 305 164S438 37 503 115S495 253 419 191S514 59 651 139S848 244 937 138S1008 7 1041 78S1014 228 1131 153S1290 31 1420 128"/><g class="travelling-pencil"><path d="M-5 4L26-58L38-52L8 10L-4 15Z" fill="var(--yellow)"/><path d="M-5 4L8 10M26-58L31-68Q36-73 42-67L45-64L38-52M1 3L32-54"/><path d="M-4 15l1-10" stroke-width="4"/></g></svg>'''


SKETCHES = {
    'mascot': mascot,
    'asleep': mascot_asleep,
    'idea': lightbulb,
    'web': browser,
    'systems': system,
    'brand': brand,
    'motion': motion,
    'crm': crm,
    'pipeline': pipeline,
    'leadform': leadform,
    'autoflow': autoflow,
    'migrate': migrate,
    'roadmap': roadmap,
    'rocket': rocket,
    'product': product,
    'notebook': notebook,
    'bubbles': bubbles,
    'plane': plane,
}
