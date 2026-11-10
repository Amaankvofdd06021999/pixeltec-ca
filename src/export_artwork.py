"""Export original Pixeltec illustrations as portable, editable SVG files."""

from pathlib import Path

from illustrations import SKETCHES, cable

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'artwork'
PALETTE = {
    '--paper': '#faf7ec',
    '--blue': '#ccd9ed',
    '--yellow': '#f3df86',
    '--coral': '#eeb4a0',
    '--ink': '#253b78',
    '--pink': '#f1dad8',
    '--lavender': '#e7e7f7',
    '--c1': '#eeb4a0',
    '--c2': '#ccd9ed',
    '--c3': '#f3df86',
    '--c4': '#e7e7f7',
}
MASCOT_CSS = '''<style>
.left-arm{transform-origin:216px 448px;animation:arm 4s ease-in-out infinite}
.eye{transform-origin:center;transform-box:fill-box;animation:blink 6s infinite}
.spark{animation:spark 3s ease-in-out infinite}
@keyframes arm{0%,100%{transform:rotate(0)}35%{transform:rotate(-8deg)}50%{transform:rotate(5deg)}65%{transform:rotate(-8deg)}}
@keyframes blink{0%,44%,48%,100%{transform:scaleY(1)}46%{transform:scaleY(.1)}}
@keyframes spark{0%,100%{opacity:.5}50%{opacity:1}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>'''
CABLE_CSS = (
    '<style>.cable-ghost{fill:none;stroke:#253b78;opacity:.12;stroke-width:3;stroke-dasharray:3 9}'
    '.cable-ink{fill:none;stroke:#253b78;stroke-width:3;stroke-linecap:round;stroke-dasharray:1;'
    'animation:draw 6s ease-in-out infinite}.travelling-pencil{display:none}'
    '@keyframes draw{0%,10%{stroke-dashoffset:1}80%,100%{stroke-dashoffset:0}}'
    '@media(prefers-reduced-motion:reduce){.cable-ink{animation:none}}</style>'
)


def portable(svg):
    for token, colour in PALETTE.items():
        svg = svg.replace('var(' + token + ')', colour)
    return svg.replace('currentColor', '#253b78')


def write(name, svg):
    (OUT / (name + '.svg')).write_text(svg, encoding='utf-8')


def main():
    OUT.mkdir(exist_ok=True)
    for name, draw in SKETCHES.items():
        write(name, portable(draw()))

    mascot = portable(SKETCHES['mascot']())
    write(
        'mascot-animated', mascot.replace('><g ', '>' + MASCOT_CSS + '<g ', 1)
    )

    animated = portable(cable()).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    animated = animated.replace(
        '<path class="cable-ink"', '<path pathLength="1" class="cable-ink"', 1
    )
    animated = animated.replace(
        '><path class="cable-ghost"', '>' + CABLE_CSS + '<path class="cable-ghost"', 1
    )
    write('cable-animated', animated)
    print('Exported', len(list(OUT.glob('*.svg'))), 'editable SVG files')


if __name__ == '__main__':
    main()
