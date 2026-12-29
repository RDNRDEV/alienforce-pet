<p align="center">
  <img src="docs/banner.png" alt="Alien Force Omnitrix — the Ben 10: Alien Force pet for AntiGem" width="100%">
</p>

<h1 align="center">Alien Force Omnitrix — Ben 10: Alien Force Pet for AntiGem</h1>

<p align="center">
  <a href="https://rdnrdev.github.io/alienforce-pet/"><img src="https://img.shields.io/badge/site-live-9be32e?style=flat-square&labelColor=0b1510" alt="Landing page"></a>
  <a href="https://github.com/RDNRDEV/alienforce-pet/releases/tag/v1.1.0"><img src="https://img.shields.io/badge/pack-v1.1.0-9be32e?style=flat-square&labelColor=0b1510" alt="Pack version 1.1.0"></a>
  <img src="https://img.shields.io/badge/40%20animations%20%2F%20221%20frames-9be32e?style=flat-square&labelColor=0b1510" alt="40 animations, 221 frames">
  <a href="https://github.com/RDNRDEV/alienforce-pet/actions/workflows/validate.yml"><img src="https://github.com/RDNRDEV/alienforce-pet/actions/workflows/validate.yml/badge.svg?branch=main" alt="Validate pet repository"></a>
  <a href="LICENSE-CODE"><img src="https://img.shields.io/badge/code%20license-MIT-9be32e?style=flat-square&labelColor=0b1510" alt="Code license: MIT"></a>
  <img src="https://img.shields.io/badge/artwork-fan--use%20only-ffb86c?style=flat-square&labelColor=0b1510" alt="Artwork: fan use only">
</p>

<p align="center">
  The <strong>recalibrated Omnitrix</strong> from <strong>Ben 10: Alien Force</strong> as a smooth floating picture pet for <a href="https://github.com/SantoshKurmi/antigem">AntiGem</a>.<br>
  Official Alien Force Omnitrix watch artwork, its official dial and official artwork for <strong>all 14 Alien Force forms</strong> — tap the watch and it transforms.<br>
  <a href="https://rdnrdev.github.io/alienforce-pet/"><strong>Landing page, install guide &amp; full gallery →</strong></a>
</p>

---

## Demo

<p align="center">
  <img src="docs/demo.gif" alt="Alien Force Omnitrix pet demo: idle watch, activation, transforming green energy burst, official dial flash, Swampfire, then all 14 Alien Force forms from Alien X to Murk Upchuck" width="100%">
</p>

<p align="center"><em>Tap → activated watch → transforming green burst → official Omnitrix dial flash → random form. The demo shows Swampfire and then all 14 Alien Force forms.</em></p>

---

## Install in AntiGem

### From the Pet Store (recommended)

1. Open AntiGem → **Settings → Pets → Pet Store**.
2. Tap **Add source** and paste:

   ```
   https://github.com/RDNRDEV/alienforce-pet
   ```

3. Find **Alien Force Omnitrix ⌚** in the store and tap **Get**, then **Use**.

AntiGem reads `index.json` from this repository, downloads `dist/alienforce.zip`, and checks its SHA-256 before installing. If the source list is empty after reinstalling AntiGem, just add the source again.

### Manually / offline backup

1. Download [`dist/alienforce.zip`](dist/alienforce.zip) (or from the [v1.1.0 release](https://github.com/RDNRDEV/alienforce-pet/releases/download/v1.1.0/alienforce.zip)).
2. Open **Settings → Pets → Import a pack** and select the zip.
3. Pick **Alien Force Omnitrix** under **Settings → Pets**.

The zip contains `pack.json` and its 40 sheets at the top level, so it also imports into any AntiGem or dsh-Go picture-pet setup. Keep a copy of `alienforce.zip` on your phone, pendrive or cloud storage — it is the complete pet and restores offline even if GitHub is unavailable.

> **“Another pet with this id is installed”** means Alien Force Omnitrix (`alienforce`) is already installed. Open **Settings → Pets** and select it, or delete the existing copy first if you want to reinstall. It has its own id, so it installs alongside the original Omnitrix and Ultimatrix pets.

### Verify the download

The SHA-256 of **v1.1.0** `alienforce.zip` is:

```text
4c81d07f6fa222fe5a335451f27ce8e2d5d096f35dd766ab32092cb372d6fccb
```

A matching checksum file is published at [`dist/alienforce.zip.sha256`](dist/alienforce.zip.sha256) and attached to the release. To verify on Linux/macOS/WSL:

```bash
cd dist
sha256sum -c alienforce.zip.sha256
# alienforce.zip: OK
```

---

## What it does

| | |
|---|---|
| **Idle / normal** | Official recalibrated Alien Force Omnitrix watch artwork (smooth, not pixel art) |
| **Thinking** | Official watch with a soft green energy pulse |
| **Working / activated** | Official Alien Force Omnitrix with activated glow |
| **Overdrive / juggling / sweeping** | Brightened transforming Alien Force Omnitrix with a green particle glow |
| **Notification / attention** | Official Omnitrix dial close-up from the watch artwork |
| **Error / sleeping / waking** | Shake, dimmed breathing, and wake-up pop of the official watch |
| **Tap left / right / tickle** | Random transformation into one of all 14 Alien Force forms |
| **Hero Time!** | Special move that cycles through all 14 Alien Force forms |
| **Other moves** | Dance, wave, hop, spin, look, love, happy, surprised, dizzy, angry, eat, yawn |
| **Reactions** | Annoyed and drag animations; soft bob/breathe/glow motion |

### Tap transformation

Every tap left, right or tickle picks one of the 14 forms at random:

1. Activated Alien Force Omnitrix
2. Brightened transforming Omnitrix (green energy burst)
3. Official Alien Force Omnitrix dial flash
4. The real Alien Force form appears with a green aura and its **name bubble + sparkles + haptics**

### The 14 Alien Force forms

<p align="center">
  <a href="docs/aliens/alienx.png">Alien X</a> ·
  <a href="docs/aliens/bigchill.png">Big Chill</a> ·
  <a href="docs/aliens/brainstorm.png">Brainstorm</a> ·
  <a href="docs/aliens/chromastone.png">Chromastone</a> ·
  <a href="docs/aliens/echoecho.png">Echo Echo</a> ·
  <a href="docs/aliens/goop.png">Goop</a> ·
  <a href="docs/aliens/humungousaur.png">Humungousaur</a> ·
  <a href="docs/aliens/jetray.png">Jetray</a> ·
  <a href="docs/aliens/lodestar.png">Lodestar</a> ·
  <a href="docs/aliens/nanomech.png">Nanomech</a> ·
  <a href="docs/aliens/rath.png">Rath</a> ·
  <a href="docs/aliens/spidermonkey.png">Spidermonkey</a> ·
  <a href="docs/aliens/swampfire.png">Swampfire</a> ·
  <a href="docs/aliens/murkupchuck.png">Murk Upchuck</a>
</p>

All 14 are official character artworks from the Ben 10 Wiki, placed in original frames with glow, sparkles and motion — not redrawn approximations. The artworks were only trimmed of transparent borders. They are the forms unlocked by the recalibrated Omnitrix that first appeared in <strong>Ben 10: Alien Force</strong>: Alien X, Big Chill, Brainstorm, Chromastone, Echo Echo, Goop, Humungousaur, Jetray, Lodestar, Nanomech, Rath, Spidermonkey, Swampfire and Murk Upchuck. The classic-series aliens re-unlocked later in the show (Heatblast, Wildmutt, Diamondhead, Cannonbolt, Ghostfreak and Way Big) are left to the Omnitrix and Ultimatrix pets so each watch keeps its own series roster and the pets don’t repeat each other.

<p align="center">
  <img src="docs/aliens-grid.png" alt="All 14 Alien Force forms: Alien X, Big Chill, Brainstorm, Chromastone, Echo Echo, Goop, Humungousaur, Jetray, Lodestar, Nanomech, Rath, Spidermonkey, Swampfire and Murk Upchuck" width="100%">
</p>

### Pack details

- Smooth picture pet, 200 × 200 art canvas, **40 animations**, **221 frames**
- **14 transformation animations** (`toAlienX` … `toMurkUpchuck`) plus the `special` Hero Time! montage (cycles through all 14 forms)
- 40 sheets, largest 3600 × 200 px (all within AntiGem's pack limits: 4.91 MB zip, 40 sheets, ≤ 4096 px per side)
- Content box `45, 24, 110, 152`; anchor `100, baseline 176` (matches the 176 px watch height)
- Text bubbles and haptics only — AntiGem picture pets do not support custom audio/voice
- `pack.json` schema 1 + `antigem` block; same 25 base state / move animations as the Omnitrix pet
- Preview: [`pets/alienforce/preview.png`](pets/alienforce/preview.png)

---

## FAQ

**Is Alien Force Omnitrix in the official AntiGem Pet Store?**
No. The official `antigem/antigem_pets` store requires original characters/artwork with no existing brands, so a Ben 10 fan pet can’t be listed there. It is hosted here as a public community source: add `https://github.com/RDNRDEV/alienforce-pet` via **Pet Store → Add source** and install it with the same **Get** flow.

**Why 14 forms and not all 20 from the wiki watch list?**
The recalibrated Omnitrix unlocked 20 forms during Alien Force, but 6 of them are classic-series aliens re-unlocked later in the show — Heatblast, Wildmutt, Diamondhead, Cannonbolt, Ghostfreak and Way Big — and already live in the Omnitrix and Ultimatrix pets. This pet keeps the 14 forms that first appeared in **Ben 10: Alien Force** (the 13 new species plus Murk Upchuck), so every alien belongs only to its own series and the watch pets don’t repeat each other.

**Wait — is the Alien Force watch an Omnitrix or an Ultimatrix?**
It is the **Omnitrix** — the same watch from the original series, recalibrated at the start of **Ben 10: Alien Force**. Fans call it the **Alien Force Omnitrix** or **Recalibrated Omnitrix**. The Ultimatrix is a different watch from *Ben 10: Ultimate Alien*.

**I got “Another pet with this id is installed” — what now?**
That means Alien Force Omnitrix is already installed. Open **Settings → Pets** and select it, or delete the existing copy first if you want to reinstall from the source.

**Does the pet have sound?**
No. AntiGem picture pets don’t support custom audio or voices. The Alien Force Omnitrix uses artwork, motion, green glow, sparkles, text speech bubbles (`Swampfire!`, `Alien X!`, `It’s Hero Time!` …) and haptic feedback only.

**How do I back it up or restore it after reinstalling AntiGem?**
Keep `alienforce.zip` in Downloads, on a pendrive or in cloud storage. To restore: **Settings → Pets → Import a pack** → choose the zip → select **Alien Force Omnitrix**. If GitHub is reachable, adding the source link again also works.

**What version of AntiGem do I need?**
Any AntiGem build whose Pets settings include **Pet Store → Add source** and **Import a pack** and that supports picture pets (pack schema 1). If those buttons are missing, update AntiGem first.

**Why is the license split between MIT and fan-use?**
The original code, tooling, store metadata and docs are MIT-licensed ([`LICENSE-CODE`](LICENSE-CODE)); the official Ben 10 artwork, characters and names remain © Cartoon Network / Turner Broadcasting System / Warner Bros. Discovery and are shared for non-commercial fan use only. See [Licensing](#licensing) below.

**Can I use it over other apps / home screen?**
The pet runs inside AntiGem. For floating over other apps, enable AntiGem’s overlay option (for example **Show over other apps**) in AntiGem settings; the pack itself does not require extra permissions.

**Can I edit or reuse parts of the repository?**
Yes — scripts, validation tooling, site code and docs are MIT; reuse them freely. If you redistribute artwork or images containing it, keep the fan-use notice and credits, don’t sell it, and don’t claim ownership.

---

## Repository layout

```text
index.json                         AntiGem Pet Store source index
dist/alienforce.zip                downloadable pet pack (pack.json + 40 PNG sheets, 4.91 MB)
dist/alienforce.zip.sha256         SHA-256 checksum for the pack
pets/alienforce/store.json         store listing
pets/alienforce/preview.png        store preview (official Alien Force Omnitrix watch)
pets/alienforce/pack/              unpacked pack (pack.json + 40 sheets)
docs/index.html                    GitHub Pages landing page (install, features, 14-form gallery, FAQ)
docs/demo.gif                      animated demo (Swampfire and all 14 Alien Force forms)
docs/banner.png                    README cover (1280×520)
docs/social-preview.png            1280×640 social card
docs/aliens-grid.png               gallery grid of all 14 forms
docs/aliens/<slug>.png             individual form cards (14)
docs/favicon.svg                   landing page favicon
tools/validate.py                  validates store index, pack, zip, checksum and docs
.github/workflows/validate.yml     CI validation on every push / PR
LICENSE-CODE                       MIT license for original code, tooling and docs
NOTICE.md                          credits + fan-use terms for official artwork
CHANGELOG.md                       release notes and repository changes
```

### Validation

Every push and pull request runs `python3 tools/validate.py` via GitHub Actions. It checks:

- `index.json` and `store.json` metadata agree, and hashes/sizes match the actual files
- all 40 animations / 221 frames, sheet dimensions, states, reactions, all 14 form transformations and the `special` move
- every transformation lists the expected 8-step sequence and name bubble (`<Form>!`)
- `dist/alienforce.zip` contents match `pets/alienforce/pack/` and contain no unsafe paths
- `dist/alienforce.zip.sha256` matches the zip
- docs assets exist (including all 14 form cards), have valid PNG/GIF signatures, and the social preview is under 1 MB

Run it locally from the repo root:

```bash
python3 tools/validate.py
```

---

## Licensing

This repository uses two layers:

- **Original code, tooling, metadata and documentation — MIT.** See [`LICENSE-CODE`](LICENSE-CODE). This covers the validation/build scripts, landing page code, store metadata, README and changelog.
- **Official Ben 10 artwork, characters, names and logos — fan use only.** Everything © Cartoon Network / Turner Broadcasting System / Warner Bros. Discovery. Not covered by MIT; not for sale. This includes the pet pack, preview, demo GIF, banner, social preview and form cards.
- There is **no root `LICENSE` file** claiming an open-source license over the whole repository for this reason.

This is an **unofficial, non-commercial fan-made pet** and is not affiliated with, sponsored by or endorsed by Cartoon Network, Warner Bros. Discovery, the Ben 10 Wiki, or the AntiGem team. It is intentionally **not listed in the official `antigem/antigem_pets` store**; it uses AntiGem's **Pet Store → Add source** community source feature instead. If you are a rights holder and would like this fan pack removed, please open an issue and it will be taken down.

Full image credits and terms: [`NOTICE.md`](NOTICE.md).

---

## Changelog & version

- **1.1.0** — series-only roster cleanup: **14 Alien Force forms**, keeping Murk Upchuck (first appeared in Alien Force) and removing the six classic-series aliens re-unlocked during Alien Force (Cannonbolt, Diamondhead, Ghostfreak, Heatblast, Way Big and Wildmutt) so every form belongs to one watch pet; rebuilt pack and docs at 40 animations / 221 frames.
- **1.0.0** — initial public release: official Alien Force Omnitrix watch and dial artwork, all 20 Alien Force forms (20 transformations), random tap transformations, Hero Time! montage cycling all 20 forms, full state and move set, 46 animations / 275 frames.

<p align="center"><strong>It's Hero Time!</strong> ⌚</p>
