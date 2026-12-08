# hhihc-redesign

Unofficial Phase 1 front-of-house redesign concept for
[High Hopes In-Home Care](https://www.hhihc.org/) (hhihc.org), a
Virginia DD Medicaid waiver (FIS/CL) in-home support agency. Flask +
Jinja2, frozen to static HTML for a GitHub Pages demo. No CMS, no
database, no login, no forms, no analytics, no cookies.

**Live demo:** https://enonymous1.github.io/hhihc-redesign/
**Phase 0 checklist:** https://enonymous1.github.io/hhihc-redesign/phase-0/

> **This is a concept demo, not the live website.** Every page carries
> an unofficial-demo banner and `noindex`; robots.txt disallows
> everything; nothing collects health or referral information. Content
> is paraphrased from the public site and needs client approval before
> any launch. See `LICENSE-DECISION.md` — the licence is deliberately
> undecided.

## What's here

- **Pages for the three real audiences:** families/individuals
  (`/families/`), DD support coordinators with an eligibility checklist
  and referral steps (`/coordinators/`), and job applicants
  (`/careers/`, postings are data in `src/hhihc_site/data.py`).
- **Honest services:** one active service described accurately; the
  three coming-soon services labelled as such, with no loop-back links
  and no licensing claim.
- **Interactive Phase 0 checklist** at `/phase-0/`: 50 discovery items
  in 7 groups, checkbox + status + notes per item, progress,
  localStorage persistence, copy/download/print export, reset. No data
  leaves the browser.
- **The organization's own words and brand:** mission statement,
  program goals, and service philosophy from their brochure; logo and
  teal/blue palette from the live site and print materials; named
  Program Director from their business card.
- **Accessibility-first:** skip link, landmarks, strict heading order,
  visible focus, AA-contrast palette, icon-button Light/Dark/Auto
  theme dropdown (Auto default, stored mode, full keyboard support),
  mobile-first, plain language.
- **Restrained motion:** two-column hero, reveal-on-scroll, hover
  lift, theme cross-fade — all off under `prefers-reduced-motion`,
  and content is complete without JavaScript.
- **Navigation that reads clearly:** welcome-first hero with no
  competing buttons, "Start here" audience cards (whole-card links
  with icons), sticky header/nav, sticky footer, themed scrollbar,
  off-site links open in a new tab.
- **Licensed photos only:** the three photos in the demo were
  reverse-image-matched to free Pexels originals and are credited
  in-page as stock (not clients). The live site's other photos are
  paid stock or unidentified and are deliberately not reused pending
  licence receipts (Phase 0).
- **Old URLs preserved:** redirect stubs for every old `.php` URL in the
  demo; production 301 map in `docs/redirects.md`.
- **Address/phone flagged, not silently picked:** the site lists
  Fredericksburg / …4125, public records also show Stafford / …4115.
  Confirming the canonical listing is a Phase 0 item.

## Screenshots

Real captures of the frozen demo (desktop + mobile, dark + light):

![Home, desktop, dark](screenshots/home-desktop-dark.png)
![Home, desktop, light](screenshots/home-desktop-light.png)
![About, desktop, dark](screenshots/about-desktop-dark.png)
![About, desktop, light](screenshots/about-desktop-light.png)
![Services, desktop, dark](screenshots/services-desktop-dark.png)
![For Families, desktop, light](screenshots/families-desktop-light.png)
![Coordinators, desktop, light](screenshots/coordinators-desktop-light.png)
![Careers, desktop, dark](screenshots/careers-desktop-dark.png)
![Contact, desktop, dark](screenshots/contact-desktop-dark.png)
![Phase 0 checklist, desktop, dark](screenshots/phase0-desktop-dark.png)
![Home, mobile, dark](screenshots/home-mobile-dark.png)
![Home, mobile, light](screenshots/home-mobile-light.png)

## Run it

```powershell
python -m pip install -e .[dev]
hhihc-site serve
```

Serves on http://127.0.0.1:5000/ (next free port if taken, logged).
Freeze the static demo with:

```powershell
hhihc-site freeze --destination site
```

## Test

```powershell
ruff check .
pytest
```

## Docs

- `docs/redirects.md` — old `.php` URL map, demo stubs vs production 301s.
- `docs/workflows.md` — CI/Pages workflow and Actions-used table.

The current-site audit, discovery summary, brochure notes, and launch
checklist are
local-only working notes (git-ignored), not part of the public repo.

Staff/back-of-house tooling is Phase 2 context only and is not part of
this repo.
