/* Language switching, mobile menu and contact form. No dependencies. */
(function () {
  "use strict";
  var LANGS = ["kk", "ru", "en"];
  var DEFAULT_LANG = "kk";
  // Set your public contact email here. Empty = form falls back to GitHub.
  var CONTACT_EMAIL = "";

  function storageGet(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function storageSet(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* private mode */ } }

  function pickLang() {
    var p = new URLSearchParams(location.search).get("lang");
    if (LANGS.indexOf(p) >= 0) return p;
    var s = storageGet("lang");
    if (LANGS.indexOf(s) >= 0) return s;
    var nav = (navigator.language || "").slice(0, 2);
    return LANGS.indexOf(nav) >= 0 ? nav : DEFAULT_LANG;
  }

  function t(lang, key) {
    var d = window.I18N[lang] || {};
    if (d[key] !== undefined) return d[key];
    if (window.console) console.warn("Missing i18n key", lang, key);
    return window.I18N.en[key] || key;
  }

  function apply(lang) {
    document.documentElement.lang = lang;
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      el.textContent = t(lang, el.getAttribute("data-i18n"));
    });
    document.querySelectorAll("[data-i18n-aria]").forEach(function (el) {
      el.setAttribute("aria-label", t(lang, el.getAttribute("data-i18n-aria")));
    });
    var page = document.body.getAttribute("data-page");
    document.title = t(lang, page + ".title");
    var md = document.querySelector('meta[name="description"]');
    if (md && window.I18N[lang][page + ".desc"]) md.setAttribute("content", t(lang, page + ".desc"));
    document.querySelectorAll(".lang-switch button").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-lang") === lang ? "true" : "false");
    });
    // keep language when moving between pages
    document.querySelectorAll("a[data-internal]").forEach(function (a) {
      var base = a.getAttribute("href").split("?")[0];
      a.setAttribute("href", base + "?lang=" + lang);
    });
    storageSet("lang", lang);
    window.__lang = lang;
  }

  function initLang() {
    apply(pickLang());
    document.querySelectorAll(".lang-switch button").forEach(function (b) {
      b.addEventListener("click", function () {
        var l = b.getAttribute("data-lang");
        apply(l);
        var u = new URL(location.href);
        u.searchParams.set("lang", l);
        history.replaceState(null, "", u.toString());
        clearFormMessages();
      });
    });
  }

  function initMenu() {
    var btn = document.querySelector(".menu-toggle");
    var nav = document.getElementById("site-nav");
    if (!btn || !nav) return;
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", open ? "false" : "true");
      nav.classList.toggle("open", !open);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open");
        btn.setAttribute("aria-expanded", "false");
        btn.focus();
      }
    });
  }

  function clearFormMessages() {
    document.querySelectorAll(".field-error, #form-status").forEach(function (el) { el.textContent = ""; });
    document.querySelectorAll("[aria-invalid]").forEach(function (el) { el.removeAttribute("aria-invalid"); });
  }

  function initForm() {
    var form = document.getElementById("contact-form");
    if (!form) return;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      clearFormMessages();
      var lang = window.__lang;
      var name = form.elements.name.value.trim();
      var email = form.elements.email.value.trim();
      var msg = form.elements.message.value.trim();
      var errors = [];
      if (name.length < 2) errors.push(["name", "contact.err.name"]);
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) errors.push(["email", "contact.err.email"]);
      if (msg.length < 10) errors.push(["message", "contact.err.msg"]);
      errors.forEach(function (er) {
        var input = form.elements[er[0]];
        input.setAttribute("aria-invalid", "true");
        document.getElementById(er[0] + "-error").textContent = t(lang, er[1]);
      });
      var status = document.getElementById("form-status");
      if (errors.length) { form.elements[errors[0][0]].focus(); return; }
      if (!CONTACT_EMAIL) { status.textContent = t(lang, "contact.noemail"); return; }
      status.textContent = t(lang, "contact.ok");
      var body = encodeURIComponent(msg + "\n\n— " + name + " <" + email + ">");
      location.href = "mailto:" + CONTACT_EMAIL + "?subject=" + encodeURIComponent(t(lang, "contact.subject") + " " + name) + "&body=" + body;
    });
  }

  function initReveal() {
    var els = document.querySelectorAll(".reveal");
    if (!("IntersectionObserver" in window)) { els.forEach(function (e) { e.classList.add("visible"); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("visible"); io.unobserve(en.target); } });
    }, { threshold: 0.1 });
    els.forEach(function (e) { io.observe(e); });
  }

  function safe(fn) { try { fn(); return true; } catch (e) { if (window.console) console.error(e); return false; } }

  document.addEventListener("DOMContentLoaded", function () {
    // Graceful failure: if the dictionary did not load, keep the built-in Kazakh text and no-JS layout.
    if (!window.I18N || !window.I18N.kk) return;
    var ok = safe(initLang) & safe(initMenu) & safe(initForm);
    if (ok) { document.documentElement.classList.add("js"); safe(initReveal); }
  });
})();
