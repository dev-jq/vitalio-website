// Vitalio: motyw jasny/ciemny (domyślnie systemowy, wybór zapamiętany lokalnie) i menu mobilne. Bez śledzenia i ciasteczek.
(function () {
  var root = document.documentElement;
  var btn = document.getElementById("theme-btn");
  function stored() { try { return localStorage.getItem("vitalio-theme"); } catch (e) { return null; } }
  function current() { return root.getAttribute("data-theme") || "light"; }
  function label() {
    if (!btn) return;
    var dark = current() === "dark";
    btn.setAttribute("aria-pressed", dark ? "true" : "false");
    btn.querySelector(".t-sun").hidden = !dark;
    btn.querySelector(".t-moon").hidden = dark;
  }
  if (btn) {
    btn.addEventListener("click", function () {
      var next = current() === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("vitalio-theme", next); } catch (e) {}
      label();
    });
  }
  // Zmiana motywu systemu, gdy użytkownik nie wybrał ręcznie.
  var mq = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)");
  if (mq && mq.addEventListener) mq.addEventListener("change", function (e) {
    if (!stored()) { root.setAttribute("data-theme", e.matches ? "dark" : "light"); label(); }
  });
  label();

  var menuBtn = document.getElementById("menu-btn");
  var nav = document.getElementById("main-nav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); menuBtn.focus(); }
    });
  }
})();
