// Ustawia motyw przed pierwszym malowaniem (bez mignięcia): zapamiętany wybór albo motyw systemu.
(function () {
  var t = null;
  try { t = localStorage.getItem("vitalio-theme"); } catch (e) {}
  if (t !== "light" && t !== "dark") t = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  document.documentElement.setAttribute("data-theme", t);
  document.documentElement.classList.add("js");
  // Statystyki: przeglądarki sterowane automatycznie (roboty, narzędzia SEO) nie liczą się w Umami (Janek 31.12.2026).
  // Umami pomija przeglądarkę z ustawionym umami.disabled; ten skrypt działa przed nim.
  try { if (navigator.webdriver) localStorage.setItem("umami.disabled", "1"); } catch (e) {}
})();
