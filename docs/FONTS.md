# Fonts

All fonts are self-hosted in `src/static/assets/`.

| Font | Role | Where it is used | Licence |
| --- | --- | --- | --- |
| ZT Hakimi | Display headings | Every heading, in sentence case (`hakimi.woff2`, a variable subset, weights 400–700) | Commercial, licensed to Pixeltec; taken from the earlier Pixeltec site build. Do not redistribute the file. |
| Manrope | Body and interface text | Everything else | SIL Open Font Licence (`manrope-OFL.txt`) |
| Magic Pixel | Wordmark accent (`.pxw`) | The logo, the home loader, and one word in a display heading | Envato, licensed to the Pixeltec account |

## The Magic Pixel wordmark

Magic Pixel has two voices in one file: bold sans capitals, and a slanted pixel script in the lowercase. A wordmark sets a word in the capitals and drops its middle one or two letters into the script, as in P*ix*ELTEC and ID*ea*S.

- Build one with `pixel_word('ideas.', 2, 4)` in `src/components.py`. The two numbers are the start and end of the script letters.
- Use it for the logo and for one word in a display heading. No page has more than two.
- Do not set whole sentences in it, and do not use the script letters on their own.
- Nothing is tilted to look handmade. The script letters already slant.

## Licensing

Magic Pixel (The Halal Design Studio) is a commercial font downloaded from Envato on 5 November 2026. The licence covers this project, not redistribution of the font file. Keep the repository private, or remove `magic-pixel.woff2` and `hakimi.woff2` before making it public. `make package` includes it in its ZIP, so share that ZIP only with people covered by the licence.
