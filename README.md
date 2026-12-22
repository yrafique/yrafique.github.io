<img src="docs/assets/icon.svg" width="72" alt="">

# MoneyFlows: support and privacy site

The website for [MoneyFlows](https://apps.apple.com/us/app/id6760608278), my market-research app for iPhone and iPad. The App Store listing links here for support and for the privacy policy.

**Live at [yrafique.github.io](https://yrafique.github.io/)**

<a href="https://yrafique.github.io/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/home-dark.png">
    <img src="docs/assets/home-light.png" width="100%" alt="The home page. Headline: See where money moved today. Beside it, a phone shows the app's Today screen with estimated flows between asset classes.">
  </picture>
</a>

<sub>Real screenshot of the home page, December 2026. The figures on the phone are estimates the app showed when that screen was captured.</sub>

## Pages

| Page | What it is for |
|---|---|
| [Home](https://yrafique.github.io/) | A tour of the app |
| [Support](https://yrafique.github.io/support.html) | Help and contact |
| [Privacy](https://yrafique.github.io/privacy.html) | What the app stores, sends and never collects |

## How it is built

Plain HTML, one stylesheet and one small script. No framework, no build step, no analytics. It follows the reader's light or dark setting.

GitHub Pages publishes the `main` branch as it is. `.nojekyll` turns off page generation, so this README is never turned into a page and visitors to the site see no difference. To preview a change:

```bash
python3 -m http.server 8000    # then open http://localhost:8000
```

> [!NOTE]
> The App Store listing depends on these addresses. Keep the repository name and the file names as they are.

## Rights

© 2026 Yousef Rafique. All rights reserved. The code is public so that GitHub Pages can serve it. The MoneyFlows name, logo, screenshots, page text and privacy policy may not be reused without written permission.
