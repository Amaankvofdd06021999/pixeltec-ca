# Backlog

Known issues from the codebase audit on 5 November 2026, most important first.

## Before public launch

- **Privacy page is out of date.** It says the review version uses ChatGPT sign-in (`src/pages/privacy.py`). Rewrite it for the real host.
- **Confirm the contact address.** `hi@pixeltec.ca` is hard-coded in `src/layout.py`, `src/components.py`, `src/pages/contact.py`, `src/pages/privacy.py` and `src/static/app.js`.
- **Sharing metadata.** Canonical URLs, `robots.txt`, `sitemap.xml` and structured data are in place for `https://www.pixeltec.ca` (`SITE_URL`). Still missing: `og:url` and an `og:image` share image. Add profile URLs to `ORGANIZATION['sameAs']` in `src/layout.py` once they exist.
- **Replace the concept work** with approved case studies when they are available. The panels are driven by `CONCEPTS` in `src/content.py`.
- **Font licence.** Magic Pixel is a commercial Envato font. Confirm the licence covers the live site before launch; see `docs/FONTS.md`.

## Accessibility

- **Small type.** The CSS has many font sizes under 12px, some as small as 5px on narrow screens. Set a minimum size with design input.
- **The motion switch resets on every page.** Saving it needs `localStorage` and a matching update to the privacy page.
- **Some content needs JavaScript**, despite the claim in `docs/ANIMATION-GUIDE.md`. Without it, the later process-story captions stay hidden, the mobile menu cannot open, and submitting the contact form reloads the page with its fields in the URL.

## Contact form

- The email draft link uses `target="_blank"`, which can leave an empty tab behind.
- Long messages can exceed `mailto:` length limits, because the field allows 5,000 characters. Copying the inquiry still works.
- A real form backend would remove both problems, but it changes what the privacy page must say.

## Design

- Pencil lines are drawn in the browser on every page load and are not cached. Measure the cost on a mid-range phone; if it is too slow, pre-render them at build time or cache them in the browser.
- Pencil lines need WebGL2. Browsers without it show the clean SVG lines instead.
- Until an illustration is inked it shows its colour fills with no outlines. On a slow device that state lasts longer.
- Between 601px and 1000px the hero stacks the headline above the character. A split layout for that range would need its own composition.
- Without JavaScript the services list falls back to a plain accordion with one row open at a time.

## Code

- Colours are defined twice: in `src/static/style.css` and in `PALETTE` in `src/export_artwork.py`.
- The `product` service reuses the `web` browser illustration, so those two service pages look alike.
- CSS and JavaScript ship unminified. `style.css` is one large file and could be split by page or component.
- Confirm every figure on the pricing page (`PACKAGES`, `OFFERS` and `PRICING_PAYMENT` in `src/content.py`). They are placeholders derived from the other version's proposal, converted to CAD and USD, and must be Pixeltec's real starting prices before launch. Confirm the payment terms and the sales-tax sentence too.

## From the 29 November 2026 audit: needs Pixeltec's input

The code fixes from the audit are done. These need facts or decisions first:

- **Journal bylines.** Notes are signed "The Pixeltec studio" and dated 26 November 2026 (`author` and `published` in `ARTICLES`). Replace with the real author and dates.
- **Positioning and hero.** Whether to lead with building and running your own software (Park10x), which needs partner sign-off.
- **Location, team and promises.** A location line, a named person with a photo on Studio and Contact, a reply-time promise, a booking link, and answers on NDAs and master service agreements (then add the three missing FAQs).
- **Proof.** Client consent and the contracting entity for each case study, plus named testimonials. `CONCEPTS` and the rule in `CLAUDE.md` change once real work is approved.
- **Pricing structure.** Whether to cut to four public "from" prices (audit stage 1). USD now uses one rate, 1.35 CAD per USD, rounded to the nearest 50; confirm the rate.
- **Contact form backend.** The form still opens an email draft. Wire it to a GoHighLevel form or webhook once there is an endpoint, and update the privacy page.
- **Home FAQ.** "What kind of businesses do you work with?" should name your industries.
