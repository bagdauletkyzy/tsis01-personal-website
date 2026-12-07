<div class="cover">

# Software Engineering — TSIS #01
## 03 — AI Evidence

**Student:** Bagdauletkyzy Akbota · KBTU SITE, CSSE, 3rd year  
**Vibe-coding platform / AI tool:** Claude (claude.ai), model **Claude Opus 5.5**, agent mode (the assistant writes files, runs commands and starts sub-agents)  
**Date of all exchanges:** 06.12.2026  
**Repository:** https://github.com/bagdauletkyzy/tsis01-personal-website

</div>

## AI-use record (summary)

| # | Stage | Tool, date | Prompt summary | Output used | Problems found | Changes made | Verification |
|---|---|---|---|---|---|---|---|
| 1 | Planning | Claude Opus 5.5, 06.12 | Assignment PDF + "give me the finished files with screenshots" | The 4 clarifying questions | The prompt was too vague: no personal facts | I supplied real facts | Facts checked against my own life; nothing invented |
| 2 | Requirements → implementation | Claude Opus 5.5, 06.12 | My answers (education, subjects, hobbies, awards, work, plans, GitHub) | First version: 5 pages + 404, i18n kk/ru/en, CSS, JS, .htaccess (commit 94860cc) | "higisfield" interpreted as Higgsfield; the company name was kept generic | Accepted | Read every page in 3 languages |
| 3 | Testing | same session (agent step) | Write + run automated tests covering all ACs | tests/run_tests.py, 16 → 19 tests, screenshots | – | – | Test output in §3 |
| 4 | Debugging | same session (agent step) | Investigate faded sections in screenshots | Defect D-01 + fix (commit 649019c) | Content hidden without JS | Progressive enhancement | New test T-17 PASS |
| 5 | Review | Claude sub-agent (general-purpose), 06.12 | Exact review prompt (below) | 9 findings R-01…R-09 | 1 finding not valid for my context | 6 accepted, 2 corrected, 1 rejected | Reproduced each finding; T-18, T-19 |
| 6 | Refactoring | same session (agent step) | Apply accepted review findings | Commit 06d3f6d | – | – | 19/19 tests PASS |

> **Transparency note.** Exchanges 1, 2 and 5 are exact prompt/response pairs. Exchanges 3, 4 and 6 were carried out by the AI agent autonomously, inside the session that exchange 2 started (the agent wrote code, ran it and read the results). For those, the exact tool commands and outputs are given instead of a chat message.

---

## Exchange 1 — Planning

**Prompt (exact, with the assignment PDF "Lesson 14 - Software Engineering - TSIS 01.pdf" attached):**

> дай готовый файл и те что с скришотами

**Response (complete):**

> Чтобы сдать работу к 23:59, мне нужны ваши настоящие данные: в задании прямо требуется правдивая информация о вас, а заглушки и выдуманные факты считаются ошибкой. Ответьте, пожалуйста, на несколько вопросов, и я сделаю весь пакет.
>
> *Form "Данные для сайта и отчёта TSIS #01":*
> 1. Имя и фамилия (как в теме письма), ваш Student ID (для субдомена) и родной язык, если он не казахский и не русский?
> 2. Факультет/специальность в KBTU, курс, и какую школу вы окончили (название, город)?
> 3. Пройденные предметы, хобби, достижения, кружки/клубы, проекты (со ссылкой на GitHub, если можно публиковать) и планы на будущее. Пишите коротко и через запятую.
> 4. Что вы уже сделали сами? Есть аккаунт InfinityFree/субдомен, GitHub, а также платформа и чат с ИИ (Bolt и т.п.)?

**My evaluation:** The AI did not invent a person. It asked for exactly the facts the brief requires ("use truthful information"). This showed me that my first prompt had no requirements in it.

---

## Exchange 2 — Requirements input → first implementation

**Prompt (exact, my answers to the form):**

> 1. Bagdauletkyzy Akbota24B030991
> 2. SITE Computer scince and Software engineering 3 course , 45 школа гимназия  Талгар
> 3. web developing , oop, robotics , pp1, pp2, ads, volleyball, playing guitar and drawing, 1 place of drawing in talgar and 2 nd place in Almaty 1 st place in respublic ,  работаю в компании Cartoon video ai creator , https://github.com/mnurai/ZenFlow project ZenFlow, in future I wanna travel and work in higisfield company
> 4. nothing,https://github.com/bagdauletkyzy

**Response:** the agent's first message was *"Данные получены. Дальше я собираю весь пакет: сайт на трёх языках, исходники с git-историей, диаграммы, тесты со скриншотами, 01_Report, 03_AI_Evidence и 04_Demo."* It then produced the following files (first usable output = commit `94860cc`, full source in the repository):

| File | Content generated |
|---|---|
| AGENTS.md | scope, repository map, commands, conventions ("do not invent achievements…"), acceptance criteria |
| site/js/i18n.js | 87 text keys × 3 languages (kk, ru, en) |
| tools/build.py | shared layout (skip link, header, nav, language switch, footer) → 6 pages |
| site/css/style.css | responsive layout, dark mode, reveal animation, reduced motion |
| site/js/main.js | language detection/persistence, mobile menu, form validation |
| site/.htaccess | HTTPS redirect, UTF-8, 404, CSP + security headers |

**My evaluation:** All facts match my answers. The AI did not publish my student ID, my phone number or a photo. Two interpretations I checked: "higisfield" → Higgsfield (the AI-video company I meant), and "Cartoon video ai creator" was written generically as "a company that creates cartoon videos with AI". I accepted both. I reviewed the Kazakh text myself.

---

## Exchange 3 — Testing (agent step)

**Agent instruction (from AGENTS.md acceptance criteria):** create automated tests that map to AC-01…AC-12 and capture screenshots for every page, language and device.

**Command and complete output (first run):**
```
$ python3 tests/run_tests.py
T-01 PASS All main pages load (200) with exactly one h1
T-02 PASS Main navigation reaches every page, current page marked
T-03 PASS Language switch (kk/ru/en) on every page updates text, html lang and title
T-04 PASS Chosen language persists between pages and after reload
T-05 PASS Translation completeness: same keys in kk/ru/en, none empty, none missing missing=[] empty=[]
T-06 PASS UTF-8 declared, Kazakh letters (ә ғ қ ң ө ұ ү һ і) display charset=UTF-8
T-07 PASS Mobile 390px: no horizontal scroll; hamburger menu opens overflow=[]
T-08 PASS External links use target=_blank with rel=noopener 3 links
T-09 PASS All internal links and assets (CSS, JS, icon) resolve broken=[]
T-10 PASS Form shows localized validation errors and marks invalid fields
T-11 PASS Valid form input handled gracefully (status message, no crash)
T-12 PASS Accessibility basics: skip link first in tab order, labels, landmarks, alt text
T-13 PASS Unknown URL returns 404
T-14 PASS No JavaScript errors or missing-key warnings in console []
T-15 PASS Privacy: no phone numbers or student ID in page content []
T-16 PASS Performance: whole site under 200 KB, no external requests 62587 bytes
16/16 passed
```

**My evaluation:** All tests passed, but "all green" did not mean "no bugs". The screenshots revealed a problem (Exchange 4).

---

## Exchange 4 — Debugging (agent step)

**Observation:** in `desktop_education_en.png` the cards were almost invisible (faded).

**Agent analysis (complete):** *"Real defect found in screenshots: sections animated with `.reveal` stay invisible until scrolled, and would stay hidden entirely if JS fails. Fixing (progressive enhancement) and making the screenshot step wait for the animation."*

**Fix (diff summary, commit 649019c):**
```css
- .reveal { opacity: 0; ... }        + .js .reveal { opacity: 0; ... }
```
```js
+ document.documentElement.classList.add("js"); // reveal only when JS runs
```
New test T-17 "Without JavaScript all content is visible" → PASS (opacity = 1).

**My evaluation:** Accepted. This was a real accessibility/dependability defect (NFR-08) that the passing tests had not caught.

---

## Exchange 5 — Agentic code review

**Prompt (exact):**

> You are a code reviewer. Review the static personal website in /home/claude/tsis (read AGENTS.md first; source in site/, generator tools/build.py, tests tests/run_tests.py). Do NOT modify any files.
>
> Requirements context: 3 languages (kk, ru, en) switchable from every page; responsive desktop/mobile; semantic HTML, accessibility (WCAG basics), privacy (no phone/address/grades/student ID published), security for static hosting on InfinityFree (Apache, .htaccess, HTTPS), maintainability (content separated in js/i18n.js), contact form with client-side validation that opens mailto, graceful failure.
>
> Review the code against: (1) requirements, (2) security, (3) accessibility, (4) maintainability. Give a numbered list of 6–10 concrete findings. For each: ID (R-01...), severity (high/medium/low), file and line/selector, the problem, and a suggested fix. Be specific and verify each claim by reading the code; do not invent problems. Keep the whole answer under 600 words, plain text.

**Response (complete):**

> I found 9 problems in /home/claude/tsis, 3 of them high severity. I checked each one against the code and changed no files. All three languages have the same 87 keys, and every data-i18n key used in the HTML exists.
>
> R-01 (high, requirements/graceful failure). File: site/css/style.css, the @media (max-width:760px) rules `.menu-toggle{display:inline-block}` and `#site-nav{display:none}`. Problem: these rules do not depend on JS. On a phone with JS off or failed, the nav is hidden and the toggle does nothing, so no page can reach the others. Test T-17 only checks desktop with JS off. Fix: scope the rules to `.js` (for example `.js #site-nav{display:none}` and `.js .menu-toggle{display:inline-block}`).
>
> R-02 (high, graceful failure). File: site/js/main.js, lines 4, 23 and 127-128. Problem: the `js` class is added before anything is checked. If i18n.js fails to load, `window.I18N[lang]` throws inside initLang(). After that, initMenu, initForm and initReveal never run. Then `.js .reveal{opacity:0}` keeps most content invisible. Fix: return early (or skip translation) when `!window.I18N`. Add the `js` class only after init succeeds, and wrap each init call in try/catch.
>
> R-03 (high, privacy). File: tests/run_tests.py, T-15 (`sid = "24B030991" in alltext`). Problem: the student ID is written into the repo, and projects.html links to that repo on GitHub (tsis01-personal-website). Fix: read the ID from an environment variable or compare against a hash, then remove it from the git history.
>
> R-04 (medium, requirements). File: site/js/main.js, line 8 `CONTACT_EMAIL = ""` and line 114. Problem: the form never opens mailto. It always shows "contact.noemail", which does not meet the requirement. The subject "Website message from" is hard-coded English and is not in i18n.js. Fix: set a public address (or explicitly agree to the GitHub-only fallback). Move the subject text into an i18n key.
>
> R-05 (medium, security). File: site/.htaccess, lines 11-16. Problem: there is no Strict-Transport-Security header. `Header set` adds headers only to 2xx responses, so 404/3xx responses get no CSP or nosniff. The CSP has no `frame-ancestors`. Fix: use `Header always set`. Add `Strict-Transport-Security "max-age=31536000"` once HTTPS is confirmed working. Add `frame-ancestors 'self'; object-src 'none'`.
>
> R-06 (medium, accessibility, WCAG 1.4.3). File: site/css/style.css, the dark-mode `--accent:#c39bf0` together with `.lang-switch button[aria-pressed="true"]`, `.btn.primary` and `button.submit` using `color:#fff`. Problem: white on #c39bf0 has a contrast of about 2.3:1. Fix: use a dark text colour (for example `var(--bg)`) on the accent background in dark mode.
>
> R-07 (medium, accessibility). Files: every page, the `.lang-switch button` elements, for example index.html lines 30-32. Problem: the accessible names are "KZ", "RU" and "EN". `title` is not announced reliably, and "KZ" is a country code, not a language. Fix: add `aria-label="Қазақша"` (and the same for Русский and English), or add visually hidden full names.
>
> R-08 (low, accessibility/i18n). Files: site/index.html line 48 and tools/build.py line 79, the `.avatar aria-label="Akbota Bagdauletkyzy — initials AB"`. Problem: the label is hard-coded English and is not in i18n.js. It stays English on kk/ru pages, which breaks the AGENTS.md rule that every visible string has a key. Fix: add `data-i18n-aria="home.avatar"` with kk/ru/en values, or mark the avatar `aria-hidden="true"` because it is decorative.
>
> R-09 (medium, maintainability). Files: tools/build.py (whole file) and AGENTS.md "Repository map". Problem: site/*.html is generated by build.py, which rewrites all six pages and injects `<base href="/">` into 404.html with a string replace. AGENTS.md never mentions the generator, so edits made directly to site/*.html will be silently overwritten. Fix: document "edit tools/build.py, then run it" in AGENTS.md. Add a test that rebuilding gives no diff.

**My evaluation:** see the decisions table in Exchange 6.

---

## Exchange 6 — Refactoring (agent step applying the review)

**Agent instruction:** apply the accepted findings, document each decision, and re-run all tests.

**Changes (commit 06d3f6d):** `.js`-scoped mobile nav; safe init with `I18N` guard + try/catch; `--on-accent` colour for contrast; `aria-label` with full language names; `home.avatar` and `contact.subject` i18n keys; `Header always set` + `frame-ancestors`/`object-src`; AGENTS.md documents the generator; new tests T-18 and T-19.

**Test output after refactoring:** `19/19 passed`

| ID | Decision | Reason / evidence |
|---|---|---|
| R-01 | Accepted | Reproduced at 390 px with JS disabled: nav hidden. T-18 now passes. |
| R-02 | Accepted | Confirmed in code that the `js` class was added before init. |
| R-06 | Accepted | Contrast of white on #c39bf0 is about 2.3:1, below WCAG AA 4.5:1. |
| R-07 | Accepted | Screen readers announce "KZ" as letters; full names are better. |
| R-08 | Accepted | The English label broke the "every string in i18n" rule. |
| R-09 | Accepted | Editing site/*.html by hand would be overwritten. T-19 guards this. |
| R-04 | **Corrected** | I deliberately keep the GitHub fallback because I don't want to publish an email yet. I accepted the half about moving the subject to i18n. |
| R-05 | **Corrected** | Header scope and CSP were fixed, but HSTS stays commented out until the InfinityFree SSL certificate is active. Enabling it earlier could lock visitors out. |
| R-03 | **Rejected** | My student ID is not secret: the course itself suggests it as the public subdomain. The test only checks that it is not printed in page content. |

## Overall evaluation of AI use

- **Helpful:** fast generation of a consistent 3-language structure, test automation, a review that found 3 real high-severity problems.
- **Needed my judgement:** the facts about me, interpretation of unclear input, Kazakh wording, privacy choices (no email, no photos, generic company name), and deciding which review findings fit my context.
- **Verified by:** 19 automated tests, screenshots of every page in every language, manual reading of all texts, and checks on the deployed HTTPS site.
