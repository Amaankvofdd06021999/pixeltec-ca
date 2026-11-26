# Pixeltec original vector artwork

These are original Pixeltec illustrations. Open the static SVGs in Figma, Illustrator, Inkscape, or a browser. Colours are resolved to hex values for portable import. Named groups preserve the mascot's face, arms, legs, pencil, and body for editing and animation.

- `mascot.svg` — the computer character (the hero version with its cable is `hero_mascot()` in `src/illustrations.py`)
- `asleep.svg` — the character dozing, used on the 404 page
- `idea.svg` — lightbulb
- `web.svg` — website with a cursor
- `systems.svg` — connected business tools with gears
- `brand.svg` — identity board
- `motion.svg` — video player and timeline
- `rocket.svg` — rocket
- `product.svg` — phone prototype with components
- `notebook.svg` — open notebook
- `bubbles.svg` — speech bubbles
- `plane.svg` — paper plane
- `crm.svg` — funnel into a CRM pipeline, for the GoHighLevel service
- `pipeline.svg`, `leadform.svg`, `autoflow.svg`, `migrate.svg` — the four small GoHighLevel deliverable drawings
- `roadmap.svg` — the GoHighLevel setup roadmap
- `mascot-animated.svg` — standalone CSS-animated character
- `cable-animated.svg` — standalone looping line-drawing animation

The exports are still frames. On the website each illustration is animated by `src/static/art.css` and `src/static/art.js`.

The standalone SVG previews play their own loops. The website's scroll-synchronised choreography is in `src/static/app.js` and `src/static/motion.js`; interaction and reduced-motion styles are in `src/static/style.css` and `src/static/motion.css`. The editable illustration generator is `src/illustrations.py`. Run `make artwork` to regenerate these exports.

SVG editors may display animated SVGs as still images. Use a browser to view their animations.
