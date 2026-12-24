/* ASLY storefront — language, header, hero, filters, small touches. */
(function () {
  "use strict";

  var LANG_KEY = "asly:lang";

  function urlLang() {
    var v = new URLSearchParams(location.search).get("lang");
    return v === "ar" || v === "en" ? v : null;
  }
  function lang() { return urlLang() || localStorage.getItem(LANG_KEY) || "en"; }

  function applyLang(next) {
    localStorage.setItem(LANG_KEY, next);
    var rtl = next === "ar";
    document.documentElement.lang = next;
    document.documentElement.dir = rtl ? "rtl" : "ltr";
    document.body.dir = rtl ? "rtl" : "ltr";
    document.querySelectorAll("[data-en][data-ar]").forEach(function (el) {
      var val = rtl ? el.getAttribute("data-ar") : el.getAttribute("data-en");
      if (val != null) el.textContent = val;
    });
    var toggle = document.getElementById("langToggle");
    if (toggle) toggle.textContent = rtl ? "EN" : "العربية";
  }

  /* ---------- header ---------- */
  function wireChrome() {
    var header = document.getElementById("header");
    if (header) {
      var onScroll = function () { header.classList.toggle("is-stuck", window.scrollY > 8); };
      window.addEventListener("scroll", onScroll, { passive: true });
      onScroll();
    }
    var burger = document.getElementById("burger");
    var nav = document.getElementById("mobileNav");
    var close = document.getElementById("mobileNavClose");
    if (burger && nav) burger.addEventListener("click", function () { nav.classList.add("is-open"); });
    if (close && nav) close.addEventListener("click", function () { nav.classList.remove("is-open"); });

    var toggle = document.getElementById("langToggle");
    if (toggle) toggle.addEventListener("click", function () { applyLang(lang() === "ar" ? "en" : "ar"); });
  }

  /* ---------- hero ---------- */
  function wireHero() {
    var slides = document.querySelectorAll(".hero-slide");
    var dots = document.querySelectorAll("#heroDots button");
    if (!slides.length) return;
    var index = 0, timer;
    function go(n) {
      index = (n + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle("is-current", k === index); });
      dots.forEach(function (d, k) { d.classList.toggle("is-current", k === index); });
    }
    function auto() {
      clearInterval(timer);
      timer = setInterval(function () { go(index + 1); }, 7000);
    }
    var prev = document.getElementById("heroPrev");
    var next = document.getElementById("heroNext");
    if (prev) prev.addEventListener("click", function () { go(index - 1); auto(); });
    if (next) next.addEventListener("click", function () { go(index + 1); auto(); });
    dots.forEach(function (dot, k) { dot.addEventListener("click", function () { go(k); auto(); }); });
    auto();
  }

  /* ---------- shop filters (server side) ---------- */
  function wireFilters() {
    var form = document.getElementById("filtersForm");
    if (!form) return;

    var minEl = document.getElementById("minPrice");
    var maxEl = document.getElementById("maxPrice");
    var minOut = document.getElementById("minOut");
    var maxOut = document.getElementById("maxOut");
    var fill = document.getElementById("rangeFill");

    function paintRange() {
      if (!minEl || !maxEl) return;
      var lo = Number(minEl.min), hi = Number(maxEl.max);
      var a = Number(minEl.value), b = Number(maxEl.value);
      if (a > b - 100) {
        if (document.activeElement === minEl) { a = b - 100; minEl.value = a; }
        else { b = a + 100; maxEl.value = b; }
      }
      if (fill) {
        fill.style.left = ((a - lo) / (hi - lo) * 100) + "%";
        fill.style.right = (100 - (b - lo) / (hi - lo) * 100) + "%";
      }
      if (minOut) minOut.textContent = a.toLocaleString("en-US");
      if (maxOut) maxOut.textContent = b.toLocaleString("en-US");
    }

    paintRange();

    var submitTimer;
    function submitSoon() {
      clearTimeout(submitTimer);
      submitTimer = setTimeout(function () { form.submit(); }, 450);
    }

    form.querySelectorAll('input[type="checkbox"]').forEach(function (input) {
      input.addEventListener("change", function () { form.submit(); });
    });
    var sort = document.getElementById("sortSelect");
    if (sort) sort.addEventListener("change", function () { form.submit(); });
    [minEl, maxEl].forEach(function (el) {
      if (!el) return;
      el.addEventListener("input", function () { paintRange(); submitSoon(); });
    });

    var openBtn = document.getElementById("filtersToggle");
    var panel = document.getElementById("filtersPanel");
    var closeBtn = document.getElementById("filtersClose");
    if (openBtn && panel) openBtn.addEventListener("click", function () { panel.classList.add("is-open"); });
    if (closeBtn && panel) closeBtn.addEventListener("click", function () { panel.classList.remove("is-open"); });
  }

  /* ---------- product page ---------- */
  function wireProduct() {
    var options = document.querySelectorAll(".size-option input");
    options.forEach(function (input) {
      input.addEventListener("change", function () {
        options.forEach(function (other) {
          other.closest(".size-option").classList.toggle("is-picked", other.checked);
        });
      });
      if (input.checked) input.closest(".size-option").classList.add("is-picked");
    });
  }

  /* ---------- wishlist hearts (visual only, no account) ---------- */
  function wireWishlist() {
    document.querySelectorAll("[data-wish]").forEach(function (btn) {
      btn.addEventListener("click", function (event) {
        event.preventDefault();
        btn.classList.toggle("is-on");
      });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    if (lang() === "ar") applyLang("ar");
    if (urlLang()) applyLang(urlLang());
    wireChrome();
    wireHero();
    wireFilters();
    wireProduct();
    wireWishlist();
  });
})();
