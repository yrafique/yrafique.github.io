<p align="center">
  <a href="https://yrafique.github.io/">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/hero-phone-dark.webp">
    <source media="(max-width: 600px)" srcset="docs/assets/hero-phone-light.webp">
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="docs/assets/hero-dark.webp">
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/hero-light.webp">
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-motion-dark.webp">
    <img src="docs/assets/hero-motion-light.webp" width="100%" alt="The MoneyFlows website, marked up with its own measurements. A real screenshot of the home page, headline: See where money moved today. Dimension lines show 107.5 pixel type with 0.98 leading and minus 0.045 em tracking, the contrast of the body text, a 54 pixel tall button and a 303 pixel wide phone.">
  </picture>
  </a>
</p>

The public website of [MoneyFlows](https://apps.apple.com/us/app/id6760608278), my market-research app for iPhone and iPad: a product tour, support and the privacy policy.

**[Open the site](https://yrafique.github.io/) · [See it](#see-it) · [Page map](#page-map) · [How it is built](#how-it-is-built) · [Measured](#measured)**

A phone downloads 72 KB to show the home page, picture included. No framework, no build step, no analytics, no cookies.

## See it

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/sections-dark.webp">
  <img src="docs/assets/sections-light.webp" width="100%" alt="Two sections of the home page in browser windows, Numbers you can trace and Your money is your business, beside the phone layout of the same page.">
</picture>

<sub>Real screenshots, December 2026. The site follows the reader's light or dark setting, and so do the pictures on this page.</sub>

The app, as the site shows it:

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/screens-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/assets/screens-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screens-dark.webp">
  <img src="docs/assets/screens-light.webp" width="100%" alt="Five app screens: Today with estimated flows between asset classes, Flows with equities selected, Sectors ranked by estimated flow, a stock page, and the research desk with suggested questions.">
</picture>

<sub>Real app screens published on the site, captured 25 November 2026. Prices were 15 minutes delayed and flows are estimates. The app's own code is private and not part of this repository.</sub>

## Page map

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/map-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="docs/assets/map-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/map-dark.webp">
  <img src="docs/assets/map-light.webp" width="100%" alt="Page map. index.html has six sections: tour, honest, private, who, faq and get. It links to support.html and privacy.html. The App Store listing also opens those two pages. Any other address shows 404.html.">
</picture>

[Home](https://yrafique.github.io/) is one page with six sections. [Support](https://yrafique.github.io/support.html) and [Privacy](https://yrafique.github.io/privacy.html) also open from the App Store listing.

> [!NOTE]
> The App Store listing depends on these addresses. Keep the repository name and the file names as they are.

## How it is built

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/architecture-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/assets/architecture-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/architecture-dark.svg">
  <img src="docs/assets/architecture-light.svg" width="100%" alt="A git push to main is served by GitHub Pages over HTTPS, untouched. The browser gets index.html 6.9 KB, styles.css 8.5 KB, site.js 1.9 KB and one picture of 54.8 KB. The reader's settings then choose the palette, the picture size and the motion.">
</picture>

<sub>Sizes are what a phone in light mode downloads, compressed, on a first visit to the home page.</sub>

GitHub Pages publishes the `main` branch as it is. `.nojekyll` turns off page generation, so this README never becomes a page.

What the browser does with it:

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/visit-flow-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/assets/visit-flow-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/visit-flow-dark.svg">
  <img src="docs/assets/visit-flow-light.svg" width="100%" alt="Flow chart. The HTML arrives with all its text. If JavaScript does not run, nothing is hidden. If the reader asked for less motion, all sections are shown at once. Under 900 pixels the app screens stack under their chapters. At 900 pixels or more one phone stays in place and the chapter changes its screen.">
</picture>

### Content first, motion second

Anything that starts hidden is hidden by a rule that begins with `.js`, and only a one-line script in the page adds that class. If scripts are blocked, those rules never apply and the whole page is there.

```css
.js .reveal    { opacity: 0; transform: translate3d(0, 20px, 0); }
.js .reveal.in { opacity: 1; transform: none; /* transitions trimmed */ }
```

### A spring in plain CSS

Movement uses a critically damped spring: it settles without overshoot. Browsers that know `linear()` get the sampled curve, and the rest get a close `cubic-bezier`. Reveals animate only `transform` and `opacity`.

```css
--spring: cubic-bezier(0.17, 0.84, 0.24, 1);
@supports (transition-timing-function: linear(0, 1)) {
  :root { --spring: linear(0, 0.078, 0.235, 0.401, 0.549, /* … */ 0.999, 1); }
}
```

### The right picture, once

Each app screen comes as WebP at two widths with a PNG fallback. The browser picks by screen density and by light or dark. The tour screens are marked `loading="lazy"`, so they never hold up the first one.

```html
<source media="(prefers-color-scheme: light)" type="image/webp"
        srcset="img/home-light-400.webp 400w, img/home-light-800.webp 800w"
        sizes="(min-width: 900px) 312px, 84vw">
```

<details>
<summary><b>Accessibility in the stylesheet</b>: four reader settings, each with an answer</summary>
<br>

| Setting | What [`styles.css`](styles.css) does |
|---|---|
| `prefers-reduced-motion` | No slides or drawing lines. Changes become short fades or happen at once |
| `prefers-reduced-transparency` | The blurred header becomes solid |
| `prefers-contrast: more` | Stronger text colours and borders, in light and dark |
| `forced-colors` | Buttons and cards get system-coloured borders |

There is also a skip link, a visible focus ring, and buttons at least 44 pixels tall in the header and 48 elsewhere. Outflows are bronze with an arrow, so no meaning rests on colour alone.

</details>

## Measured

Lighthouse on the live site, three runs per page and device, 23 December 2026. Every score, all runs:

| Page | Device | Performance | Accessibility | Best practices | SEO | Largest paint | Download |
|---|---|---|---|---|---|---|---|
| Home | Phone | 100 | 100 | 100 | 100 | 1.4 s | 72 KB |
| Home | Desktop | 100 | 100 | 100 | 100 | 0.4 s | 162 KB |
| Support | Phone | 100 | 100 | 100 | 100 | 1.0 s | 14 KB |
| Privacy | Phone | 100 | 100 | 100 | 100 | 0.9 s | 15 KB |

Phone runs simulate slow 4G and a processor four times slower. Paint and download are medians. Layout shift and blocking time were 0 in all of these runs. An extra set the same day showed up to 25 ms of blocking on the home page on a phone.

[axe-core](https://github.com/dequelabs/axe-core) found no violations on the four pages, in light and dark, at desktop and phone width. It could not judge the contrast of some text over pictures and blur. Nothing scrolls sideways at 320 pixels. These are lab results from one machine, not data from visitors. The raw figures, with the earlier run beside them, are in [`measurements.json`](docs/assets/measurements.json).

## Preview a change

```bash
python3 -m http.server 8000    # then open http://localhost:8000
```

## Decisions and limits

- **No build step.** The header and footer are repeated in four files. With four pages, that costs less than a generator.
- **No analytics.** The privacy policy says the app does not track people, and the site does not either. So there are no visitor numbers to quote.
- **English only**, and there is no automated check on push. The measurements above were run by hand.

```
*.html         index, support, privacy and 404
styles.css     the only stylesheet
site.js        the only script
img/           app screens, WebP and PNG
docs/assets/   the pictures on this page, and the scripts that make them
```

## Rights

© 2026 Yousef Rafique. All rights reserved. The code is public so that GitHub Pages can serve it. The MoneyFlows name, logo, screenshots, page text and privacy policy may not be reused without written permission.
