/* Language switching and rendering. All text lives in content.js (window.SITE). */
(function () {
  "use strict";
  var SITE = window.SITE;
  var LANGS = ["kk", "ru", "en"];
  var KEY = "site-lang";

  function get(obj, path) {
    return path.split(".").reduce(function (o, k) { return o == null ? o : o[k]; }, obj);
  }
  function readStored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function writeStored(v) { try { localStorage.setItem(KEY, v); } catch (e) { /* storage may be blocked */ } }

  function pickLang() {
    var q = new URLSearchParams(location.search).get("lang");
    if (LANGS.indexOf(q) > -1) return q;
    var s = readStored();
    if (LANGS.indexOf(s) > -1) return s;
    return SITE.defaultLang;
  }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  function renderRows(container, items, withLinks) {
    container.textContent = "";
    items.forEach(function (it) {
      var li = el("li");
      var t = el("span", "t");
      if (withLinks && it.url) {
        var a = el("a", null, it.title || it.label);
        a.href = it.url; a.rel = "noopener noreferrer"; a.target = "_blank";
        t.appendChild(a);
      } else {
        t.textContent = it.title || it.label || it.name;
      }
      li.appendChild(t);
      var d = it.text || it.note || it.value;
      if (d) li.appendChild(el("span", "d", d));
      container.appendChild(li);
    });
  }

  function renderPanel(t) {
    var pre = document.getElementById("profile-panel");
    pre.textContent = "";
    var i = 0;
    function line(parts) {
      var s = el("span", "ln"); s.style.setProperty("--i", i++);
      parts.forEach(function (p) { s.appendChild(el("span", p[0], p[1])); });
      pre.appendChild(s);
    }
    line([["p", "$ "], ["", t.intro.panel.cmd]]);
    t.intro.panel.rows.forEach(function (r) { line([["k", r[0] + ": "], ["", r[1]]]); });
    var last = el("span", "ln"); last.style.setProperty("--i", i);
    last.appendChild(el("span", "p", "$ ")); last.appendChild(el("span", "caret"));
    last.firstChild.nextSibling.setAttribute("aria-hidden", "true");
    pre.appendChild(last);
  }

  function render(lang) {
    var t = SITE.langs[lang];
    document.documentElement.lang = lang;
    document.title = t.meta.title;
    var desc = document.querySelector('meta[name="description"]');
    if (desc) desc.setAttribute("content", t.meta.description);

    document.querySelectorAll("[data-i18n]").forEach(function (n) {
      var v = get(t, n.getAttribute("data-i18n"));
      if (typeof v === "string") n.textContent = v;
    });
    document.querySelectorAll("[data-i18n-aria]").forEach(function (n) {
      var v = get(t, n.getAttribute("data-i18n-aria"));
      if (typeof v === "string") n.setAttribute("aria-label", v);
    });

    var facts = document.getElementById("education-facts");
    facts.textContent = "";
    t.education.facts.forEach(function (f) {
      var d = el("div");
      d.appendChild(el("dt", null, f[0]));
      d.appendChild(el("dd", null, f[1]));
      facts.appendChild(d);
    });

    renderRows(document.querySelector('[data-list="subjects"]'), t.subjects.items, false);
    renderRows(document.querySelector('[data-list="activities"]'), t.activities.items, false);
    renderRows(document.querySelector('[data-list="projects"]'), t.projects.items, true);
    renderRows(document.querySelector('[data-list="contact"]'), t.contact.items, true);

    var plans = document.querySelector('[data-list="plans"]');
    plans.textContent = "";
    t.plans.items.forEach(function (p) { plans.appendChild(el("li", null, p)); });

    renderPanel(t);

    document.querySelectorAll(".lang button").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.getAttribute("data-lang") === lang));
    });
    var menu = document.querySelector(".menu-btn");
    menu.setAttribute("aria-label", t.nav.menu);
  }

  function setLang(lang) {
    if (LANGS.indexOf(lang) < 0) return;
    writeStored(lang);
    render(lang);
    var u = new URL(location.href);
    u.searchParams.set("lang", lang);
    history.replaceState(null, "", u.pathname + u.search + u.hash);
  }

  document.querySelectorAll(".lang button").forEach(function (b) {
    b.addEventListener("click", function () { setLang(b.getAttribute("data-lang")); });
  });

  var menuBtn = document.querySelector(".menu-btn");
  var nav = document.getElementById("site-nav");
  function closeMenu() { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); }
  menuBtn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    menuBtn.setAttribute("aria-expanded", String(open));
  });
  nav.addEventListener("click", function (e) { if (e.target.tagName === "A") closeMenu(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });

  render(pickLang());
})();
