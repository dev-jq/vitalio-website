// Ustawia motyw przed pierwszym malowaniem (bez mignięcia): zapamiętany wybór albo motyw systemu.
(function () {
  var t = null;
  try { t = localStorage.getItem("vitalio-theme"); } catch (e) {}
  if (t !== "light" && t !== "dark") t = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  document.documentElement.setAttribute("data-theme", t);
  document.documentElement.classList.add("js");
})();
