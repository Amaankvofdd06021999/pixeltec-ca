# Pixeltec animation guide

The original vector artwork and readable animation source are included. No animation depends on a third-party CDN.

| Effect | Where to edit |
| --- | --- |
| Hero character artwork | `src/illustrations.py`: `hero_mascot`, `mascot` |
| Hero layout and sizing | `src/static/style.css`: `.hero`, `--fig-w` |
| Hero entrance, blink and wave | `src/static/style.css`: `hero-in`, `hero-rise`, `blink`; `src/static/motion.css`: `hello-wave` |
| Leg swing, cable drawing, eye tracking, wave trigger | `src/static/motion.js`: `render`, pointer handlers, `wave` |
| Hand-inked pencil lines on every illustration | `src/static/ink.js`: brush settings in `brushFor`, line drawing in `drawItem`; engine in `src/static/assets/brush.js` |
| Services opening on scroll | `src/static/app.js`: `updateServices` decides, `setService` animates the row height (`serviceTiming`, `SERVICE_LINE`); `src/static/style.css`: `.svc.is-moving`, `.svc.is-closing`. Service illustrations are inked while their row is still closed (`widthOf` in `src/static/ink.js`) |
| Home intro loader and rolling percentage | `src/layout.py`: `LOADER`; `src/static/style.css`: `.loader`, `.loader-count`; timing in `src/static/app.js` |
| Illustration artwork | `src/illustrations.py`, one function per illustration |
| Pixel dissolves: bands marked `data-pixel-reveal`, and the page-to-page transition | `src/static/pixel.js` (the dissolve runs on a canvas at one pixel per 16px cell); cover styles at the end of `src/static/style.css`; `PIXEL_HEAD` in `src/layout.py` starts the arriving page under paper |
| Illustration animation: scroll build, scroll position, pointer, click | `src/static/art.css`, one block per illustration |
| Scroll, pointer and click values for illustrations | `src/static/art.js` |
| Stroke-by-stroke sketch entrances | `src/static/app.js`: `drawSketch` |
| Pixel-grid footer wordmark: assembles on view, scatters from the pointer, bursts on click | `src/static/mark.js` |
| Scroll-controlled process story on the Process page, one stage per step | `src/static/app.js`: `updateScroll` (stage count comes from the number of `[data-scene]` elements) |
| Staggered section entrances | `src/static/motion.js`: IntersectionObserver |
| Process illustration movement and connecting line | `src/static/motion.js`: `chapters`; `src/static/motion.css`: `.process-chapter` |
| Launch illustration movement | `src/static/motion.js`: `banners`; `src/static/motion.css` |
| Reduced motion | `src/static/app.js`: `setMotion`; `.no-motion` rules in both CSS files |

## Adding an illustration

1. Draw it in `src/illustrations.py` with `_art(name, label, inner)` on a 640 by 560 canvas and add it to `SKETCHES`. Give moving parts class names.
2. Animate those classes in `src/static/art.css` under `.art-name`. Use `--b` for build-up, `--p` for scroll position, `--mx` and `--my` for the pointer, `.in-view` to start loops, and `.is-on` or `.poke` for clicks.
3. Wrap dashed or self-drawing strokes in `<g class="no-draw">` so the sketch entrance leaves them alone.
4. `ink.js` adds a pencil drawing straight after every stroked shape and copies the shape's classes to it. Target animated parts by class, never by tag name or `:nth-child`, or the drawing will not move with its shape. Wrap anything that should keep its clean line in `<g class="no-brush">`.
5. Place it with `art('name')` and run `make check` and `make artwork`.

Nothing in the interface tilts. Rotation is reserved for the character's limbs.

Use the footer Motion switch to disable decorative movement. Scroll drawing, wave, and pointer effects respect that preference. Content stays readable without JavaScript. The additional motion code adds no external dependencies and schedules scroll work through requestAnimationFrame.

## Local preview

From the project folder, run:

```sh
make serve
```

Open `http://localhost:8080`. Without `make`, run `python3 src/build.py` and then `python3 -m http.server 8080 --directory dist`. On Windows, use `python` or `py` if `python3` is not installed. Do not double-click the HTML files: routes and assets use paths relative to the web server root.

## Editing and deployment

Edit text in `src/content.py`, page templates in `src/pages/`, vectors in `src/illustrations.py`, and CSS and JavaScript in `src/static/`. Run `make check`, plus `make artwork` if the vectors changed. To deploy, upload the contents of `dist/` to a static host. All 19 page routes are listed in `page-manifest.json`. Serve `404.html` for unknown paths where your host supports it.

The contact form prepares a local email draft; it does not submit to a backend. Confirm `hi@pixeltec.ca` before a public launch. Work examples are labelled fictional concepts.
