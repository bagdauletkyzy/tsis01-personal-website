# AGENTS.md — instructions for AI coding agents

## Scope
Static personal website of Akbota Bagdauletkyzy (KBTU, SITE, Computer Science & Software Engineering, 3rd year).
Software Engineering TSIS #01. Hosting: InfinityFree free subdomain over HTTPS. No backend, no database, no login.

## Repository map
- `tools/build.py` — GENERATES `site/*.html` (shared header/nav/footer). Never edit `site/*.html` by hand: edit `build.py` or `js/i18n.js`, then run `python3 tools/build.py`.
- `site/` — the release that is uploaded to InfinityFree `htdocs/`
  - `*.html` — one file per main page (index, education, projects, about, contact, 404)
  - `css/style.css` — all presentation (CSS custom properties, no framework)
  - `js/i18n.js` — ALL visible text in kk / ru / en (content is separated from markup)
  - `js/main.js` — language switching, mobile menu, contact form validation
  - `.htaccess` — HTTPS redirect, UTF-8, 404 page, security headers
- `docs/` — requirements, design, diagrams (Mermaid), test plan
- `evidence/` — screenshots and test results
- `tests/` — automated Playwright checks (`python3 tests/run_tests.py`)

## Commands
- Rebuild pages: `python3 tools/build.py`
- Local preview: `cd site && python3 -m http.server 8000` then open http://localhost:8000
- Automated tests: `python3 tests/run_tests.py` (needs `pip install playwright`)

## Conventions
- Every visible string has a key in `js/i18n.js` and must exist in all three languages (kk, ru, en).
- Use semantic HTML (header/nav/main/section/footer), one `h1` per page, `alt` on every image.
- Do not add phone numbers, home address, grades, documents or other private identifiers.
- Do not invent achievements, employers or projects. Only facts listed in `docs/01_requirements.md` (content inventory).
- No external JS dependencies, no secrets in the repository.

## Acceptance criteria
See `docs/01_requirements.md` (AC-01 … AC-12). A change is done when `tests/run_tests.py` passes and all three languages render without missing keys.
