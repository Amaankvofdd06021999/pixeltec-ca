# Pixeltec

Static agency site. Python 3 standard library only, generating HTML into `dist/`. See `README.md` for the file map.

- Run `make check` after any change. It must report 0 problems.
- Never edit `dist/`; it is deleted on every build. Styles and scripts live in `src/static/`.
- Template newlines and indentation are stripped from the output. Break lines between tags only, never inside text.
- Keep the code compatible with Python 3.9. f-string expressions cannot reuse the enclosing quote or contain backslashes.
- A new page is a `build()` in `src/pages/`, added to `PAGE_MODULES` in `src/build.py`.
- Work examples are fictional concepts. Do not add invented clients, results, testimonials or team biographies.
- Respect both motion settings: `prefers-reduced-motion` and the footer switch (`data-motion="off"`, `.no-motion`).
- No tilt. Never rotate buttons, cards, panels or text, at rest or on hover. Only the mascot's limbs rotate.
- Sans carries the site. Magic Pixel appears only as a wordmark (`pixel_word()`): the logo and one word in a display heading; see `docs/FONTS.md`.
- Illustrations live in `src/illustrations.py` as plain geometry with class names. `src/static/art.css` animates them and `src/static/art.js` supplies scroll and pointer values. Every new illustration must react to scroll, pointer and click.
- Every illustration line is redrawn in pencil by `src/static/ink.js` (p5.brush). In `art.css`, select animated parts by class, never by tag or `:nth-child`. Use `<g class="no-brush">` for lines that must stay clean.
- Arrows are the single `arrow()` component. Do not type arrow glyphs such as ↗ into templates.
- The hero is sized from `--fig-w` in `src/static/style.css`. The character's seat is y=800 in its viewBox; keep that if you redraw it.
- Pixel dissolves come from `src/static/pixel.js`: add `data-pixel-reveal` to a colour band to have it dissolve in; page links get the transition automatically.
- Prices live in `PACKAGES` and `OFFERS` in `src/content.py`. Set them in CAD with `money()`, which derives USD from one rate; render them only through `price()`.
- The process is `PROCESS` in `src/content.py`, rendered by `process_steps()`. Do not write a different set of steps on any page.
- Use `button()` with no label for the primary call to action (`PRIMARY_CTA`). Do not invent new button labels for it.
