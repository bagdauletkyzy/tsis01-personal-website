# Akbota Bagdauletkyzy — personal website (Software Engineering TSIS #01, KBTU)

Static, three-language (Қазақша / Русский / English), responsive personal website built through a documented AI-assisted (vibe-coding) workflow.

- **Public URL:** see `04_Demo.txt` (InfinityFree free subdomain, HTTPS)
- **Stack:** semantic HTML5, plain CSS (custom properties, dark mode), vanilla JavaScript. No framework, no external requests.
- **AI tool:** Claude (claude.ai, Claude Opus 5.5) — vibe-coding platform/assistant used for planning, implementation, testing, review.

## Structure
```
site/            release → upload contents to InfinityFree htdocs/
  index.html education.html projects.html about.html contact.html 404.html   (generated)
  css/style.css  js/i18n.js (all text kk/ru/en)  js/main.js  img/favicon.svg  .htaccess  robots.txt
tools/build.py   generates site/*.html from one shared layout + Kazakh default text
tests/run_tests.py  19 automated Playwright checks + screenshots
docs/            requirements, design, diagrams (Mermaid .mmd + PNG), wireframes
evidence/        screenshots, test_results.json, agentic review log
AGENTS.md        instructions for AI agents (scope, commands, conventions, acceptance criteria)
```

## Commands
```bash
python3 tools/build.py                    # regenerate pages after editing build.py or i18n.js
cd site && python3 -m http.server 8000    # local preview at http://localhost:8000
pip install playwright && python3 tests/run_tests.py                       # local tests
python3 tests/run_tests.py https://YOUR-SUBDOMAIN.freedev.app              # deployed-site tests
```

## Deploy (InfinityFree)
1. dash.infinityfree.com → Create Account → choose free subdomain (e.g. `24b030991.freedev.app`).
2. SSL Certificates → request free certificate for the subdomain, wait until it is *Active*.
3. Manage → File Manager → open `htdocs/` → delete the default `index2.html` → Upload & Unzip `release.zip` (contents of `site/`).
4. Open `https://<subdomain>` and check all pages in KZ/RU/EN on desktop and phone.

## Licenses
- Code and text: © 2026 Akbota Bagdauletkyzy, MIT License (see `LICENSE`).
- No third-party components, fonts, images or icons are shipped in `site/`. Favicon and avatar are original (CSS/SVG initials).
- Dev-only tools (not deployed): Playwright (Apache-2.0), Mermaid (MIT) for rendering diagrams.
