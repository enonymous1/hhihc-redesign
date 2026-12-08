# Changelog

## Unreleased

- Theme picker is now a single icon button (sun/moon/half-circle)
  opening a dropdown menu, matching the jpl-dev pattern; checkmark on
  the active mode, Auto default, stored mode unchanged.
- Header uses the logo/favicon as used on the live site (replace with
  the client's brand file in Phase 0). Live-site photos are not reused:
  they look like vendor-selected stock with unknown licensing/consent;
  see the local-only audit note for the image-by-image inventory.

## 0.1.0 — 2026-12-07

- Initial Phase 1 front-of-house redesign concept demo: Flask + Jinja2
  app factory, frozen to static for GitHub Pages.
- Pages for families, DD support coordinators (eligibility + referral
  steps), services with honest coming-soon handling, careers
  (data-driven postings), about, contact, and privacy.
- Interactive Phase 0 discovery checklist at `/phase-0/`: grouped items,
  checkbox + status + notes per item, progress, localStorage
  persistence, copy/download/print export, reset. No data leaves the
  browser.
- Accessibility-first: skip link, landmarks, strict heading order,
  visible focus, AA-contrast palette, Light/Dark/Auto theme control
  (Auto default, stored mode), reduced-motion support, mobile-first.
- Demo guardrails: unofficial-concept banner, `noindex`, robots.txt
  disallowing everything, no analytics/cookies/forms, address/phone
  discrepancy flagged wherever contact details appear.
- Old `.php` URLs serve redirect stubs in the demo; production 301 map
  documented in `docs/redirects.md`.
- Current-site setup/accessibility audit kept as a local-only,
  git-ignored working note, out of the public repo.
- CI: split validate/build/deploy Pages workflow, grouped-monthly
  Dependabot, `docs/workflows.md` with Actions-used table.
- Licence deliberately undecided; see `LICENSE-DECISION.md`.
