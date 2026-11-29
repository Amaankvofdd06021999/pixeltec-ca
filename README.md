# Pixeltec — a human-centred design and technology studio

A complete 21-page static agency website with original hand-sketched illustrations, scroll-driven storytelling, and detailed service content. Python 3 generates the site into `dist/`, which you publish on a static host. There are no dependencies to install.

## Build and edit

```sh
make build    # regenerate dist/ (same as: python3 src/build.py)
make check    # build, then check markup, links, anchors and the route manifest
make serve    # build and preview at http://localhost:8080 (src/serve.py, which tells the browser never to cache)
make artwork  # re-export the SVGs in artwork/
make package  # check, export artwork, and write a ZIP to exports/
```

`dist/` is generated and wiped on every build, so never edit it. It is not tracked in git; run `make build` before deploying, or set that as your host's build command. `vercel.json` does this for Vercel: it runs `python3 src/build.py`, serves `dist/`, and redirects the old site's `/about`, `/services.html` and `/pricing.html` URLs.

| To change | Edit |
| --- | --- |
| Service, FAQ, process and journal copy | `src/content.py` (`PROCESS` is the one four-step model; `HOME_FAQ`, `FAQ` and `PRICING_FAQ` each hold different questions) |
| A page's layout and copy | `src/pages/` (one module per page group) |
| Shared fragments such as buttons, cards and the call to action | `src/components.py` |
| Document head, header and footer | `src/layout.py` |
| Illustrations | `src/illustrations.py` |
| Styles, scripts, fonts and other assets | `src/static/` (copied into `dist/` as they are) |

Template line breaks are removed from the output, so a line in a template may only break between tags, never inside text. `page-manifest.json` is generated and lists the routes. Open issues and launch tasks are in `docs/BACKLOG.md`.

## Creative direction

| Reference | What we took from it | How Pixeltec uses it |
| --- | --- | --- |
| dontboardme.com | One large character anchors the hero. The headline splits around it and a leash trails into the next section. | The computer character sits on the hero's bottom edge. The headline splits left and right of it, and its legs and power cable hang into the next section. |
| designme.agency | Services as a numbered accordion. Work as split panels with tags, a summary and a large visual. | `service_list()` and `work_cases()` in `src/components.py`. Concept studies replace client case studies, and a "What we explored" list replaces testimonials. |
| p5-brush.cargo.site | Natural pencil and brush texture. | p5.brush 3.0.0 (standalone build) redraws every line of every illustration with a soft pencil brush, a lighter retrace and a little wobble (`src/static/ink.js`). The clean SVG lines remain as the fallback where WebGL2 is missing. |
| takke.co, kargul.studio, phionike.com | Plain service descriptions, connected design and engineering, a visible process with AI. | Service detail pages, concept studies and the process page. |

Palette: cream #faf7ec, blue ink #253b78, lavender #e7e7f7, blue #ccd9ed, yellow #f3df86, coral #eeb4a0 and pink #f1dad8.

Type: ZT Hakimi for headings and Manrope for everything else. Magic Pixel is used only as a wordmark: bold capitals with one or two middle letters in its pixel script, for the logo (P*ix*ELTEC) and one word in a display heading (ID*ea*S). See `docs/FONTS.md`.

No tilt: buttons, cards, panels and notes sit square to the grid, at rest and on hover. Only the character moves.

## Pages

Home; services overview; six service details (branding, business systems and tools, GoHighLevel CRM and automation, web and SaaS apps, product design and engineering, video and motion); studio; process; work overview; Orbit and Morrow concept details; FAQs; journal overview; three full journal notes; contact; website privacy. A separate 404 page is included.

## Interactions and motion

- Home intro: a short loader cycles three wordmarks while a percentage rolls up from 0 to 100, then lifts as the hero character rises into place. It plays once per browser tab and never with reduced motion.
- Hero character: blinks, follows the pointer with its eyes, waves and blinks once on load, and swings its legs while its seat is on screen. Its power cable draws itself into the next section on scroll.
- Every character (the hero and the smaller ones on inner pages) waves and blinks when the pointer reaches it or it is tapped.
- Eighteen animated illustrations (`src/illustrations.py`). Each one builds as it scrolls into view, moves with the scroll position, follows the pointer, and changes when clicked: the bulb switches on and off, the rocket launches, the brand board swaps palette, the video pauses, the CRM deal is won, the roadmap switch flips. The four small GHL deliverable drawings play when their row is hovered.
- On the Process page, a sticky scroll story with one stage per step in `PROCESS` (four), progressive line drawing, reversible stage changes and matching captions.
- Hand-inked lines: as each illustration nears the screen, p5.brush draws its outlines in pencil and they fade in stroke by stroke. The pencil lines move with every animation.
- A pricing page (`src/pages/pricing.py`, data in `PACKAGES`, `OFFERS` and friends in `src/content.py`): three packages per service behind tabs, the Discovery Sprint, care plans and the deal. Prices are set in CAD; `money()` derives USD from one rate (`USD_PER_CAD`). Both are in the HTML; the toggle (`currency_toggle()`, `price()`) shows one, CAD by default, and remembers the choice on every page. The figures are placeholders until confirmed (`docs/BACKLOG.md`).
- Footer wordmark (`src/static/mark.js`): the PIXELTEC mark is redrawn as a grid of square pixels that assemble when the footer scrolls into view, scatter away from the pointer and spring back, burst on a click, and twinkle yellow. With motion off it is a still grid; without JavaScript the text wordmark shows.
- Pixel dissolves (`src/static/pixel.js`): a band marked `data-pixel-reveal` dissolves in from paper as it scrolls into view, and every link to another page of the site pixelates the page out and the next one in. Both stand down with reduced motion and the footer switch.
- The wordmark closes every page at full width (`.footer-mark`, sized by `fitMark()` in `src/static/app.js`).
- Services open as the page scrolls over them, on native `<details>` elements. A row opens when its heading crosses a line just below the middle of the screen and closes when the heading drops back under it, so everything that moves is below what is being read and the scroll position is never corrected mid-scroll. Rows can still be opened and closed by hand.
- The mouse cursor is a pencil crayon (`src/static/assets/cursor-pencil.svg`), with a second drawing with pressure marks over anything clickable (`cursor-pencil-press.svg`). Both are set once as `--cursor` and `--cursor-press` in `src/static/style.css`; use `cursor: var(--cursor-press)` instead of `cursor: pointer`. Text fields keep the normal text cursor.
- Mobile navigation with Escape handling; native accessible FAQ disclosures.
- Work filters with visible state and result count.
- OS reduced-motion preference and a manual motion switch. Both stop every illustration.
- Service-specific inquiry links preselect the corresponding service.
- Contact validates locally, prepares a visible email draft, and offers email-app handoff or copy. It does not submit to a backend or store visitor data.

## Buying path and search

- One process everywhere: `PROCESS` in `src/content.py` (Discovery Sprint, Design & validate, Build, Launch & support), rendered by `process_steps()` on home, Services, every service page and Contact. Service pages keep their own step titles under the shared names.
- One call to action: `PRIMARY_CTA` ("Book a discovery call") is the default for `button()`, the header and the closing banner. The contact form's button is "Send a project brief"; "See the work" is the text link.
- Each FAQ question lives in one place. Service pages add a "How long will it take?" answer built from their packages' timelines.
- The build writes `robots.txt` (open to search and AI crawlers) and `sitemap.xml`, and every page has a canonical URL. Structured data: Organization on home, Service and FAQPage on service pages, FAQPage on FAQ and Pricing, Article on journal notes. `SITE_URL` in `src/layout.py` sets the domain.

## Content and launch notes

Work examples are explicitly fictional concepts. No fabricated clients, results, testimonials or team biographies are presented. Replace these with approved case studies when available. Confirm the working contact address (`hi@pixeltec.ca`) before public launch. The review deployment does not alter pixeltec.ca.

## Verification

`make check` covers markup balance, duplicate IDs, one H1 per page, titles and descriptions, local links and anchors, CSS asset URLs and manifest routes. Run it before every deploy.

Interactions need a browser. The last full pass covered all 19 routes and the 404 page at 1440px, 900px, 768px and 390px with no JavaScript errors or horizontal overflow, and nothing rotated at rest or on hover. It confirmed that:

- the loader plays once and clears itself;
- every illustration that is laid out gets inked, with no clean strokes left showing;
- illustrations respond to scroll, pointer and click, and pause when off screen or when motion is off;
- services open in order while scrolling down and back up, at desktop, tablet and phone widths, with no jump in the row being read;
- the cable drawing, wave, scroll story, work filter, inquiry draft and mobile menu work.

The browser used for this pass renders WebGL in software, so inking speed on real devices was not measured. Sending through an email app has not been tested.

## Motion

Effects are in `src/static/app.js`, `src/static/motion.js` and `src/static/motion.css`. `docs/ANIMATION-GUIDE.md` maps each effect to its code. Fourteen portable SVGs are in `artwork/`.
