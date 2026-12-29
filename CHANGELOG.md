# Changelog

All notable changes to the **Alien Force Omnitrix — Ben 10: Alien Force Pet for AntiGem**
repository are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

The pet pack version is independent from repository/documentation updates.
The current pack version is **1.1.0**.

## [Unreleased]

## [1.1.0] - 2026-12-29

### Changed
- Trimmed the roster to a series-only **14 Alien Force forms** so every alien
  belongs only to its own series and appears in only one watch pet. Removed the
  six classic-series aliens re-unlocked during Alien Force — Cannonbolt,
  Diamondhead, Ghostfreak, Heatblast, Way Big and Wildmutt. Kept Murk Upchuck,
  whose first appearance was in Alien Force (“War of the Worlds: Part 1”).
- Rebuilt the pack and all shipped assets for the 14-form roster:
  **40 animations / 221 frames**, 40 sheets; regenerated the demo GIF, banner,
  form cards, gallery grid, social preview, landing page and README.
- `dist/alienforce.zip` (4,910,161 bytes, SHA-256
  `4c81d07f6fa222fe5a335451f27ce8e2d5d096f35dd766ab32092cb372d6fccb`) and
  `dist/alienforce.zip.sha256` download checksum.
- Public GitHub release **v1.1.0** with `alienforce.zip`.

## [1.0.0] - 2026-12-27

### Added
- Initial public release of the **Alien Force Omnitrix** (Ben 10: Alien Force)
  picture pet for AntiGem — the recalibrated Omnitrix.
- Official recalibrated Omnitrix watch artwork and its official dial close-up,
  sourced from the Ben 10 Wiki, used for idle, glow, activated and transforming
  frames.
- Official artwork for **all 20 Alien Force forms**: Alien X, Big Chill,
  Brainstorm, Cannonbolt, Chromastone, Diamondhead, Echo Echo, Ghostfreak, Goop,
  Heatblast, Humungousaur, Jetray, Lodestar, Nanomech, Rath, Spidermonkey,
  Swampfire, Murk Upchuck, Way Big and Wildmutt.
- **46 animations / 275 frames**: the same 25 base state & move animations as the
  Omnitrix pet, 20 `to<Form>` transformation animations and the `special`
  montage that cycles through all 20 forms.
- Random form transformation on tap / tickle (activated watch → transforming
  burst → dial flash → form emerge / peak / settle) with name bubbles, sparkles
  and haptics.
- AntiGem Pet Store source (`index.json`), own-store layout, preview image,
  repository README, fan-use `NOTICE.md` and code-only `LICENSE-CODE`.
- Animated demo GIF (`docs/demo.gif`) showing idle → activation → transformation
  → Swampfire and then all 20 Alien Force forms.
- Gallery of all 20 forms as individual cards (`docs/aliens/*.png`), a combined
  grid (`docs/aliens-grid.png`), README banner (`docs/banner.png`) and a custom
  1280×640 social preview (`docs/social-preview.png`).
- GitHub Pages landing page in `docs/index.html` with install steps, feature
  overview, full 20-form gallery, FAQ and fan-use notice.
- `tools/validate.py` and GitHub Actions workflow
  (`.github/workflows/validate.yml`) to validate the store index, pack sheets,
  zip contents, checksums and docs assets.
- `dist/alienforce.zip` (6,284,493 bytes, SHA-256
  `7d97587acfb5d2c556a0ea2ffa6053f7d539a5def4b8b98e8900377bfecd129b`) and
  `dist/alienforce.zip.sha256` download checksum.
- Public GitHub release **v1.0.0** with `alienforce.zip`.

### Notes
- The artwork remains **fan-use only, not for sale**. Original code, tooling,
  metadata and documentation are MIT licensed in `LICENSE-CODE`; there is no
  root `LICENSE` file covering the official artwork.

[Unreleased]: https://github.com/RDNRDEV/alienforce-pet/commits/main
[1.1.0]: https://github.com/RDNRDEV/alienforce-pet/releases/tag/v1.1.0
[1.0.0]: https://github.com/RDNRDEV/alienforce-pet/releases/tag/v1.0.0
