"""Build site/*.html from one shared layout (header, nav, footer) + page bodies.
Run: python3 tools/build.py   (no dependencies)"""
from pathlib import Path
import json, re

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
GH = "https://github.com/bagdauletkyzy"
REPO = "https://github.com/bagdauletkyzy/tsis01-personal-website"
NEWTAB = 'target="_blank" rel="noopener noreferrer"'

NAV = [("index.html", "home", "nav.home"), ("education.html", "edu", "nav.education"),
       ("projects.html", "proj", "nav.projects"), ("about.html", "about", "nav.about"),
       ("contact.html", "contact", "nav.contact")]

def layout(page, title, desc, body):
    nav = "\n".join(
        f'        <li><a data-internal href="{href}"{" aria-current=\"page\"" if key == page else ""} data-i18n="{label}"></a></li>'
        for href, key, label in NAV)
    return f"""<!DOCTYPE html>
<html lang="kk">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="author" content="Akbota Bagdauletkyzy">
  <link rel="icon" href="img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="css/style.css">
  <script src="js/i18n.js" defer></script>
  <script src="js/main.js" defer></script>
</head>
<body data-page="{page}">
  <a class="skip-link" href="#main" data-i18n="skip">Skip to main content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" data-internal href="index.html">Akbota<span>.</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav" data-i18n="nav.menu">Menu</button>
      <nav id="site-nav" data-i18n-aria="nav.menu" aria-label="Menu">
        <ul>
{nav}
        </ul>
      </nav>
      <div class="lang-switch" role="group" data-i18n-aria="lang.label" aria-label="Language">
        <button type="button" data-lang="kk" lang="kk" aria-pressed="false" aria-label="Қазақша" title="Қазақша">KZ</button>
        <button type="button" data-lang="ru" lang="ru" aria-pressed="false" aria-label="Русский" title="Русский">RU</button>
        <button type="button" data-lang="en" lang="en" aria-pressed="false" aria-label="English" title="English">EN</button>
      </div>
    </div>
  </header>
  <main id="main" tabindex="-1">
{body}
  </main>
  <footer class="site-footer">
    <div>
      <p data-i18n="footer.text"></p>
      <p data-i18n="footer.privacy"></p>
    </div>
  </footer>
</body>
</html>
"""

def ext(href, key):
    return f'<a href="{href}" {NEWTAB}><span data-i18n="{key}"></span> <span class="sr-note" data-i18n="proj.newtab"></span></a>'

PAGES = {
 "index.html": ("home", "Akbota Bagdauletkyzy — Home", "Personal website of Akbota Bagdauletkyzy, KBTU student.", """
    <div class="hero">
      <div>
        <p class="role" data-i18n="home.role"></p>
        <h1 data-i18n="home.hello"></h1>
        <p class="lead" data-i18n="home.intro"></p>
        <div class="actions">
          <a class="btn primary" data-internal href="projects.html" data-i18n="home.cta1"></a>
          <a class="btn ghost" data-internal href="contact.html" data-i18n="home.cta2"></a>
        </div>
      </div>
      <div class="avatar" role="img" data-i18n-aria="home.avatar" aria-label="AB">AB</div>
    </div>
    <section class="reveal" aria-labelledby="facts-h">
      <h2 id="facts-h" data-i18n="home.facts"></h2>
      <div class="grid">
        <div class="card"><p data-i18n="home.f1"></p></div>
        <div class="card"><p data-i18n="home.f2"></p></div>
        <div class="card"><p data-i18n="home.f3"></p></div>
        <div class="card"><p data-i18n="home.f4"></p></div>
      </div>
    </section>"""),

 "education.html": ("edu", "Education — Akbota Bagdauletkyzy", "Education of Akbota Bagdauletkyzy.", """
    <h1 data-i18n="edu.h1"></h1>
    <div class="timeline">
      <article class="card reveal"><h2 data-i18n="edu.kbtu.h"></h2><p data-i18n="edu.kbtu.p"></p></article>
      <article class="card reveal"><h2 data-i18n="edu.school.h"></h2><p data-i18n="edu.school.p"></p></article>
    </div>
    <section aria-labelledby="subj-h">
      <h2 id="subj-h" data-i18n="edu.subjects.h"></h2>
      <div class="grid">
        <div class="card reveal"><p data-i18n="edu.s.pp1"></p></div>
        <div class="card reveal"><p data-i18n="edu.s.pp2"></p></div>
        <div class="card reveal"><p data-i18n="edu.s.oop"></p></div>
        <div class="card reveal"><p data-i18n="edu.s.ads"></p></div>
        <div class="card reveal"><p data-i18n="edu.s.web"></p></div>
        <div class="card reveal"><p data-i18n="edu.s.robo"></p></div>
      </div>
    </section>"""),

 "projects.html": ("proj", "Projects — Akbota Bagdauletkyzy", "Projects of Akbota Bagdauletkyzy.", f"""
    <h1 data-i18n="proj.h1"></h1>
    <div class="grid">
      <article class="card reveal"><h2 data-i18n="proj.zen.h"></h2><p data-i18n="proj.zen.p"></p><p>{ext("https://github.com/mnurai/ZenFlow", "proj.zen.link")}</p></article>
      <article class="card reveal"><h2 data-i18n="proj.site.h"></h2><p data-i18n="proj.site.p"></p><p>{ext(REPO, "proj.site.link")}</p></article>
      <article class="card reveal"><h2 data-i18n="proj.work.h"></h2><p data-i18n="proj.work.p"></p></article>
      <article class="card reveal"><h2 data-i18n="proj.gh.h"></h2><p>{ext(GH, "proj.gh.link")}</p></article>
    </div>"""),

 "about.html": ("about", "About me — Akbota Bagdauletkyzy", "About Akbota Bagdauletkyzy.", """
    <h1 data-i18n="about.h1"></h1>
    <div class="grid">
      <section class="card reveal" aria-labelledby="hob-h"><h2 id="hob-h" data-i18n="about.hob.h"></h2>
        <ul class="clean"><li data-i18n="about.hob.1"></li><li data-i18n="about.hob.2"></li><li data-i18n="about.hob.3"></li></ul></section>
      <section class="card reveal" aria-labelledby="ach-h"><h2 id="ach-h" data-i18n="about.ach.h"></h2>
        <ul class="clean"><li data-i18n="about.ach.1"></li><li data-i18n="about.ach.2"></li><li data-i18n="about.ach.3"></li></ul></section>
      <section class="card reveal" aria-labelledby="ex-h"><h2 id="ex-h" data-i18n="about.extra.h"></h2><p data-i18n="about.extra.p"></p></section>
      <section class="card reveal" aria-labelledby="pl-h"><h2 id="pl-h" data-i18n="about.plans.h"></h2><p data-i18n="about.plans.p"></p></section>
    </div>"""),

 "contact.html": ("contact", "Contact — Akbota Bagdauletkyzy", "Contact Akbota Bagdauletkyzy.", f"""
    <h1 data-i18n="contact.h1"></h1>
    <p class="lead" data-i18n="contact.p"></p>
    <p>{ext(GH, "contact.gh")}</p>
    <section aria-labelledby="form-h">
      <h2 id="form-h" data-i18n="contact.form.h"></h2>
      <form id="contact-form" novalidate>
        <div><label for="name" data-i18n="contact.name"></label>
          <input id="name" name="name" type="text" autocomplete="name" maxlength="80" required aria-describedby="name-error">
          <p class="field-error" id="name-error" aria-live="polite"></p></div>
        <div><label for="email" data-i18n="contact.email"></label>
          <input id="email" name="email" type="email" autocomplete="email" maxlength="120" required aria-describedby="email-error">
          <p class="field-error" id="email-error" aria-live="polite"></p></div>
        <div><label for="message" data-i18n="contact.msg"></label>
          <textarea id="message" name="message" rows="5" maxlength="2000" required aria-describedby="message-error"></textarea>
          <p class="field-error" id="message-error" aria-live="polite"></p></div>
        <button class="submit" type="submit" data-i18n="contact.send"></button>
        <p id="form-status" role="status" aria-live="polite"></p>
      </form>
    </section>
    <section aria-labelledby="priv-h">
      <h2 id="priv-h" data-i18n="contact.privacy.h"></h2>
      <p data-i18n="contact.privacy.p"></p>
    </section>"""),

 "404.html": ("404", "Page not found", "Page not found.", """
    <h1 data-i18n="404.h1"></h1>
    <p class="lead" data-i18n="404.p"></p>
    <p><a class="btn primary" data-internal href="index.html" data-i18n="404.back"></a></p>"""),
}

# Default (no-JS) text = Kazakh, filled at build time from js/i18n.js
src = (SITE / "js" / "i18n.js").read_text(encoding="utf-8")
src = src[src.index("{"):src.rindex("}") + 1]
I18N = json.loads(src)
for lang in ("en", "ru"):
    missing = set(I18N["kk"]) ^ set(I18N[lang])
    assert not missing, f"key mismatch kk/{lang}: {missing}"
KK = I18N["kk"]

def fill(html):
    return re.sub(r'(<([a-z0-9]+)[^>]*data-i18n="([^"]+)"[^>]*>)[^<]*(</\2>)',
                  lambda m: m.group(1) + KK[m.group(3)] + m.group(4), html)

for fname, (page, title, desc, body) in PAGES.items():
    html = fill(layout(page, KK[page + ".title"], KK.get(page + ".desc", desc), body))
    if page == "404":
        html = html.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n  <base href="/">')
    (SITE / fname).write_text(html, encoding="utf-8")
    print("built", fname)
