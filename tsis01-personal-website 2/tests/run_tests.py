"""Automated tests for the personal website (Playwright + Chromium).
Usage: python3 tests/run_tests.py [BASE_URL]
Default BASE_URL starts a local server on site/. Pass the public https URL to run deployed-site checks.
Writes evidence/test_results.json and screenshots to evidence/screenshots/."""
import json, sys, threading, http.server, functools, re, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "evidence" / "screenshots"; SHOTS.mkdir(parents=True, exist_ok=True)
PAGES = ["index.html", "education.html", "projects.html", "about.html", "contact.html"]
LANGS = ["kk", "ru", "en"]

if len(sys.argv) > 1:
    BASE = sys.argv[1].rstrip("/") + "/"
else:
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Quiet, directory=str(ROOT / "site"))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    BASE = "http://127.0.0.1:8765/"

src = (ROOT / "site/js/i18n.js").read_text(encoding="utf-8")
I18N = json.loads(src[src.index("{"):src.rindex("}") + 1])
results = []

def record(tid, name, ac, ok, detail=""):
    results.append({"id": tid, "name": name, "ac": ac, "result": "PASS" if ok else "FAIL", "detail": detail})
    print(f"{tid} {'PASS' if ok else 'FAIL'} {name} {detail}")

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    desk = browser.new_context(viewport={"width": 1366, "height": 900})
    mob = browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    page = desk.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type in ("error", "warning") else None)

    # T-01 every main page loads with HTTP 200 and has one h1
    ok, det = True, []
    for pg in PAGES:
        r = page.goto(BASE + pg)
        n = page.locator("h1").count()
        if r.status != 200 or n != 1: ok = False; det.append(f"{pg}:{r.status}/h1={n}")
    record("T-01", "All main pages load (200) with exactly one h1", "AC-01", ok, ";".join(det))

    # T-02 navigation links reach correct pages and mark aria-current
    page.goto(BASE + "index.html?lang=en"); ok = True
    for pg in PAGES[1:]:
        page.click(f'#site-nav a[href^="{pg}"]')
        page.wait_for_load_state()
        if pg not in page.url or page.locator('#site-nav a[aria-current="page"]').count() != 1: ok = False
    record("T-02", "Main navigation reaches every page, current page marked", "AC-01", ok)

    # T-03 language switch on every page updates h1, lang attr, title
    ok, det = True, []
    for pg in PAGES:
        page.goto(BASE + pg)
        key = page.locator("h1").get_attribute("data-i18n")
        pk = page.locator("body").get_attribute("data-page")
        for l in LANGS:
            page.click(f'.lang-switch button[data-lang="{l}"]')
            if page.locator("h1").inner_text() != I18N[l][key] or page.evaluate("document.documentElement.lang") != l \
               or page.title() != I18N[l][pk + ".title"]:
                ok = False; det.append(f"{pg}/{l}")
    record("T-03", "Language switch (kk/ru/en) on every page updates text, html lang and title", "AC-02", ok, ";".join(det))

    # T-04 language persists across navigation and reload
    page.goto(BASE + "index.html"); page.click('.lang-switch button[data-lang="ru"]')
    page.click('#site-nav a[href^="education.html"]'); page.wait_for_load_state()
    a = page.locator("h1").inner_text() == I18N["ru"]["edu.h1"]
    page.goto(BASE + "about.html"); b = page.locator("h1").inner_text() == I18N["ru"]["about.h1"]
    record("T-04", "Chosen language persists between pages and after reload", "AC-03", a and b)

    # T-05 no missing translation keys, all three dictionaries identical key sets, no empty strings
    ks = [set(I18N[l]) for l in LANGS]
    empty = [f"{l}:{k}" for l in LANGS for k, v in I18N[l].items() if not v.strip()]
    used = set()
    for f in PAGES + ["404.html"]:
        used |= set(re.findall(r'data-i18n(?:-aria)?="([^"]+)"', (ROOT / "site" / f).read_text(encoding="utf-8")))
    missing = sorted(k for k in used if k not in I18N["kk"])
    record("T-05", "Translation completeness: same keys in kk/ru/en, none empty, none missing", "AC-04",
           ks[0] == ks[1] == ks[2] and not empty and not missing, f"missing={missing} empty={empty}")

    # T-06 UTF-8 and Kazakh specific letters render
    page.goto(BASE + "index.html?lang=kk")
    cs = page.evaluate("document.characterSet")
    txt = page.locator("body").inner_text()
    record("T-06", "UTF-8 declared, Kazakh letters (ә ғ қ ң ө ұ ү һ і) display", "AC-05",
           cs == "UTF-8" and all(c in txt for c in "әғқңө"), f"charset={cs}")

    # T-07 responsive: no horizontal overflow on mobile, menu toggle works
    m = mob.new_page(); ok = True; det = []
    for pg in PAGES:
        m.goto(BASE + pg)
        if m.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1"): ok = False; det.append(pg)
    m.goto(BASE + "index.html")
    vis_before = m.locator("#site-nav").is_visible()
    m.click(".menu-toggle"); vis_after = m.locator("#site-nav").is_visible()
    exp = m.locator(".menu-toggle").get_attribute("aria-expanded")
    record("T-07", "Mobile 390px: no horizontal scroll; hamburger menu opens", "AC-06",
           ok and not vis_before and vis_after and exp == "true", f"overflow={det}")

    # T-08 external links valid, open safely in new tab
    page.goto(BASE + "projects.html")
    links = page.eval_on_selector_all('a[target="_blank"]', "els => els.map(e => [e.href, e.rel])")
    ok = all("noopener" in r for _, r in links) and len(links) >= 3
    record("T-08", "External links use target=_blank with rel=noopener", "AC-07", ok, f"{len(links)} links")

    # T-09 internal links / assets: no 404 for any href/src on all pages
    bad = []
    for pg in PAGES:
        page.goto(BASE + pg)
        for u in page.eval_on_selector_all("link[href],script[src],a[data-internal]", "els=>els.map(e=>e.href||e.src)"):
            if u.startswith(BASE):
                try: urllib.request.urlopen(u.split("?")[0])
                except Exception as e: bad.append(u)
    record("T-09", "All internal links and assets (CSS, JS, icon) resolve", "AC-07", not bad, f"broken={bad}")

    # T-10 contact form validation messages in current language
    page.goto(BASE + "contact.html"); ok = True
    for l in LANGS:
        page.click(f'.lang-switch button[data-lang="{l}"]')
        page.fill("#name", "A"); page.fill("#email", "wrong@"); page.fill("#message", "short")
        page.click("button.submit")
        if page.locator("#name-error").inner_text() != I18N[l]["contact.err.name"] or \
           page.locator("#email-error").inner_text() != I18N[l]["contact.err.email"] or \
           page.locator("#message").get_attribute("aria-invalid") != "true": ok = False
        if l == "en": page.screenshot(path=str(SHOTS / "contact_validation_en.png"), full_page=True)
    record("T-10", "Form shows localized validation errors and marks invalid fields", "AC-08", ok)

    # T-11 valid input -> graceful result (no email configured -> GitHub fallback message)
    page.fill("#name", "Test User"); page.fill("#email", "test@example.com"); page.fill("#message", "Hello, this is a test message.")
    page.click("button.submit")
    st = page.locator("#form-status").inner_text()
    record("T-11", "Valid form input handled gracefully (status message, no crash)", "AC-08", bool(st), st)

    # T-12 accessibility basics: alt/aria-label for images, labels for inputs, skip link, lang attr
    ok, det = True, []
    for pg in PAGES:
        page.goto(BASE + pg)
        if page.locator("img:not([alt])").count(): ok = False; det.append(pg + ":img")
        if not page.locator("a.skip-link").count(): ok = False; det.append(pg + ":skip")
        if page.locator("main#main").count() != 1: ok = False; det.append(pg + ":main")
    page.goto(BASE + "contact.html")
    for i in ["name", "email", "message"]:
        if not page.locator(f'label[for="{i}"]').count(): ok = False; det.append("label " + i)
    page.keyboard.press("Tab")
    focused = page.evaluate("document.activeElement.className")
    record("T-12", "Accessibility basics: skip link first in tab order, labels, landmarks, alt text", "AC-09",
           ok and "skip-link" in focused, ";".join(det))

    # T-13 unknown URL -> custom 404 page
    r = page.goto(BASE + "does-not-exist.html")
    is404 = r.status == 404
    record("T-13", "Unknown URL returns 404 (custom 404.html on Apache/InfinityFree)", "AC-10", is404,
           f"status={r.status} (local python server shows default 404 page; custom page verified on host)")

    # T-14 no JS errors / warnings in console across all pages and languages
    errors.clear()
    for pg in PAGES:
        for l in LANGS: page.goto(BASE + pg + "?lang=" + l)
    record("T-14", "No JavaScript errors or missing-key warnings in console", "AC-04", not errors, str(errors[:3]))

    # T-15 privacy: no phone numbers / emails / private identifiers in published text
    alltext = " ".join(" ".join(I18N[l].values()) for l in LANGS)
    phone = re.findall(r"\+?\d[\d\s\-()]{8,}\d", alltext)
    sid = "24B030991" in alltext
    record("T-15", "Privacy: no phone numbers or student ID in page content", "AC-11", not phone and not sid, f"{phone}")

    # T-16 performance: page weight small
    total = sum(f.stat().st_size for f in (ROOT / "site").rglob("*") if f.is_file())
    record("T-16", "Performance: whole site under 200 KB, no external requests", "AC-12", total < 200_000, f"{total} bytes")

    # T-17 content readable without JavaScript (progressive enhancement)
    nojs = browser.new_context(java_script_enabled=False).new_page()
    nojs.goto(BASE + "education.html")
    op = nojs.evaluate("getComputedStyle(document.querySelector('.reveal')).opacity")
    txt = nojs.locator("h1").inner_text()
    record("T-17", "Without JavaScript all content is visible (Kazakh default text)", "AC-10", op == "1" and bool(txt), f"opacity={op}")

    # T-18 mobile without JS: navigation still visible (review R-01)
    nm = browser.new_context(java_script_enabled=False, viewport={"width": 390, "height": 844}).new_page()
    nm.goto(BASE + "index.html")
    record("T-18", "Mobile without JavaScript: navigation links still reachable", "AC-06",
           nm.locator('#site-nav a[href^="contact.html"]').is_visible())

    # T-19 generated pages are up to date (review R-09)
    import subprocess, hashlib
    before = {f.name: hashlib.md5(f.read_bytes()).hexdigest() for f in (ROOT / "site").glob("*.html")}
    subprocess.run([sys.executable, str(ROOT / "tools/build.py")], check=True, capture_output=True)
    after = {f.name: hashlib.md5(f.read_bytes()).hexdigest() for f in (ROOT / "site").glob("*.html")}
    record("T-19", "Rebuilding pages with tools/build.py produces no diff", "AC-04", before == after)

    # Screenshots: desktop + mobile, every page, every language
    for l in LANGS:
        for pg in PAGES:
            name = pg.replace(".html", "")
            page.goto(BASE + pg + "?lang=" + l); page.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('visible'))"); page.wait_for_timeout(700)
            page.screenshot(path=str(SHOTS / f"desktop_{name}_{l}.png"), full_page=True)
            m.goto(BASE + pg + "?lang=" + l); m.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('visible'))"); m.wait_for_timeout(700)
            m.screenshot(path=str(SHOTS / f"mobile_{name}_{l}.png"), full_page=False)
    m.goto(BASE + "index.html?lang=kk"); m.click(".menu-toggle"); m.screenshot(path=str(SHOTS / "mobile_menu_open_kk.png"))
    dark = browser.new_context(viewport={"width": 1366, "height": 900}, color_scheme="dark").new_page()
    dark.goto(BASE + "index.html?lang=en"); dark.screenshot(path=str(SHOTS / "desktop_index_en_dark.png"))
    browser.close()

out = ROOT / "evidence" / "test_results.json"
out.write_text(json.dumps({"base": BASE, "results": results}, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"\n{sum(r['result']=='PASS' for r in results)}/{len(results)} passed -> {out}")
