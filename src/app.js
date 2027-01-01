// Vitalio: motyw jasny/ciemny (domyślnie systemowy, wybór zapamiętany lokalnie) i nawigacja mobilna. Bez śledzenia i ciasteczek.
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

  // Telefon: przy przewijaniu w dół chowamy górny wiersz nagłówka (logo i przyciski), pasek sekcji zostaje; w górę wraca.
  var header = document.querySelector("header.top");
  var mobile = window.matchMedia ? window.matchMedia("(max-width: 760px)") : null;
  var lastY = window.scrollY, hTick = false;
  function hdr() {
    hTick = false;
    var y = window.scrollY, d = y - lastY;
    var navEl = document.getElementById("main-nav");
    if (navEl) header.style.setProperty("--row1", navEl.offsetTop + "px");
    if (!mobile || !mobile.matches || y < 120) header.classList.remove("compact");
    else if (d > 6) header.classList.add("compact");
    else if (d < -6) header.classList.remove("compact");
    lastY = y;
  }
  if (header) window.addEventListener("scroll", function () { if (!hTick) { hTick = true; requestAnimationFrame(hdr); } }, { passive: true });

  // Podświetlenie w menu sekcji, którą użytkownik ogląda: ta, która jest pod paskiem menu.
  var links = Array.prototype.slice.call(document.querySelectorAll("nav.main a[data-sec]"));
  var secs = links.map(function (a) { return document.getElementById(a.getAttribute("data-sec")); });
  var ticking = false;
  function spy() {
    ticking = false;
    var line = mobile && mobile.matches ? 112 : 96, cur = null;
    secs.forEach(function (s) { if (s) { var r = s.getBoundingClientRect(); if (r.top <= line && r.bottom > line) cur = s.id; } });
    // Na górze strony (hero) i w sekcjach spoza menu nic nie jest podświetlone.
    links.forEach(function (a) {
      var on = a.getAttribute("data-sec") === cur;
      a.classList.toggle("active", on);
      if (on) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current");
      // Na telefonie aktywna sekcja przewija się do widoku w pasku.
      if (on && mobile && mobile.matches && a.parentNode.scrollWidth > a.parentNode.clientWidth && a.dataset.sec !== spy.last) {
        // Pozycja z getBoundingClientRect (niezależnie od offsetParent) i zwykłe scrollLeft: na Androidzie scrollTo z „smooth”
        // bywa przerywane, gdy strona jeszcze się przewija po geście; płynność daje CSS (scroll-behavior na pasku).
        var nav = a.parentNode, nr = nav.getBoundingClientRect(), ar = a.getBoundingClientRect();
        var target = nav.scrollLeft + (ar.left - nr.left) - (nav.clientWidth - ar.width) / 2;
        nav.scrollLeft = Math.max(0, Math.min(target, nav.scrollWidth - nav.clientWidth));
      }
    });
    spy.last = cur;
  }
  if (links.length) {
    window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(spy); } }, { passive: true });
    window.addEventListener("hashchange", spy);
    spy();
  }

  // Dymki ról w „Jak powstaje Vitalio”: stuknięcie przełącza dymek (telefony nie mają najeżdżania).
  document.addEventListener("click", function (e) {
    var b = e.target.closest(".tool-btn");
    document.querySelectorAll(".tool.open").forEach(function (t) { if (!b || t !== b.parentNode) t.classList.remove("open"); });
    if (b) b.parentNode.classList.toggle("open");
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") document.querySelectorAll(".tool.open").forEach(function (t) { t.classList.remove("open"); });
  });

  // Przewinięcie do kotwicy (np. #napisz-opinie z aplikacji). Sekcje mają content-visibility:auto z szacowaną wysokością,
  // więc po wyrenderowaniu treści nad celem pozycja się przesuwa i przeglądarka ląduje obok. Na czas skoku renderujemy
  // wszystkie sekcje (rozmiary zostają zapamiętane), przewijamy i poprawiamy pozycję po doładowaniu, chyba że użytkownik sam przewinął.
  var jumpTo = function (hash) {
    var id = decodeURIComponent((hash || "").slice(1));
    var el = id && document.getElementById(id);
    if (!el) return;
    // Wpis wersji w historii (np. #v1-14-0 z paska „Zaktualizowano” w aplikacji) rozwijamy przed przewinięciem.
    if (el.tagName === "DETAILS") el.open = true;
    root.classList.add("jump");
    var moved = false, mark = function () { moved = true; };
    window.addEventListener("wheel", mark, { passive: true, once: true });
    window.addEventListener("touchmove", mark, { passive: true, once: true });
    var go = function () { if (!moved) el.scrollIntoView({ block: "start" }); };
    go();
    requestAnimationFrame(function () { requestAnimationFrame(go); });
    setTimeout(go, 300);
    window.addEventListener("load", function () { go(); setTimeout(function () { go(); root.classList.remove("jump"); }, 400); }, { once: true });
    if (document.readyState === "complete") setTimeout(function () { go(); root.classList.remove("jump"); }, 700);
  };
  if (location.hash) jumpTo(location.hash);
  window.addEventListener("hashchange", function () { jumpTo(location.hash); });

  if (location.hostname.indexOf("--") > 0) root.classList.add("preview");

  // Galeria: „Pokaż wszystkie” / „Pokaż mniej”.
  document.querySelectorAll(".g-all").forEach(function (b) {
    var ul = document.getElementById(b.getAttribute("aria-controls"));
    var more = b.textContent, less = b.getAttribute("data-less");
    b.addEventListener("click", function () {
      var open = ul.classList.toggle("all");
      b.setAttribute("aria-expanded", open ? "true" : "false");
      b.textContent = open ? less : more;
      if (!open) ul.scrollLeft = 0;
    });
  });

  // Ocena w formularzu: „x/5” zależnie od zaznaczonych gwiazdek.
  document.querySelectorAll(".review-form").forEach(function (f) {
    var out = f.querySelector(".stars-val");
    if (!out) return;
    f.addEventListener("change", function (e) { if (e.target.name === "ocena") out.textContent = e.target.value; });
  });

  // Opinie: wypowiedź twórcy zawsze pierwsza, pozostałe w losowej kolejności przy każdym wejściu.
  document.querySelectorAll("ul.reviews").forEach(function (ul) {
    var rest = Array.prototype.slice.call(ul.children).filter(function (li) { return !li.hasAttribute("data-creator"); });
    for (var i = rest.length - 1; i > 0; i--) { var k = Math.floor(Math.random() * (i + 1)); var t = rest[i]; rest[i] = rest[k]; rest[k] = t; }
    rest.forEach(function (li) { ul.appendChild(li); });
  });
  // Filmy: zamiana plakatu na wideo dopiero po stuknięciu (bez wcześniejszego pobierania).
  document.querySelectorAll(".vplay").forEach(function (b) {
    b.addEventListener("click", function () {
      var v = document.createElement("video");
      v.muted = true; v.playsInline = true; v.controls = true;
      v.setAttribute("playsinline", ""); v.setAttribute("aria-label", b.getAttribute("aria-label"));
      var img = b.querySelector("img"); if (img) v.poster = img.currentSrc || img.src;
      v.src = b.getAttribute("data-src");
      b.parentNode.replaceChild(v, b);
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    });
  });

  // Przeglądarka w aplikacji Facebooka/Messengera/Instagrama i iPhone: pokazujemy notki przy pobieraniu (Janek 26.12.2026),
  // a kliknięcia „Pobierz” dostają w Umami właściwość srodowisko (bez danych osobowych).
  var ua = navigator.userAgent || "";
  var ios = /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  var inapp = /FBAN|FBAV|FB_IAB|FB4A|FBIOS|Instagram|Messenger/i.test(ua);
  var env = ios ? "ios" : (inapp ? "inapp" : "");
  if (env) {
    document.querySelectorAll('.env-note[data-env="' + env + '"]').forEach(function (n) { n.hidden = false; });
    if (ios) document.querySelectorAll(".dl-hint").forEach(function (n) { n.hidden = true; });
  }
  var srodowisko = ios ? "ios" : (inapp ? "facebook" : (/Android/i.test(ua) ? "android" : "komputer"));
  document.querySelectorAll("[data-umami-event]").forEach(function (a) { a.setAttribute("data-umami-event-srodowisko", srodowisko); });

  // Android (Janek 27.12.2026): pobieranie rusza od razu, a przy pierwszym pobraniu okno tłumaczy ostrzeżenia telefonu.
  // Bez przeglądarki Facebooka (tam jest własna notka). ?pomoc-instalacji pokazuje okno od razu (podgląd do akceptacji).
  var help = document.getElementById("dl-help");
  if (help && typeof help.showModal === "function") {
    var seenKey = "vitalio-dl-help";
    var seen = function () { try { return localStorage.getItem(seenKey) === "1"; } catch (e) { return false; } };
    // Lejek instalacji w Umami (Janek 31.12.2026): „instalacja-okno” gdy okno się pokazało, „instalacja-zamknij” gdy
    // zamknięto je bez przycisku (stuknięcie obok, Wstecz, Esc). Przyciski mają własne zdarzenia (rozumiem, więcej).
    var track = function (n) { try { if (window.umami && umami.track) umami.track(n, { srodowisko: srodowisko }); } catch (e) {} };
    var viaButton = false;
    var openHelp = function (preview) { if (!help.open) { viaButton = false; help.showModal(); if (!preview) track("instalacja-okno"); } };
    help.querySelectorAll("button, a").forEach(function (b) { b.addEventListener("click", function () { viaButton = true; help.close(); }); });
    help.addEventListener("click", function (ev) { if (ev.target === help) help.close(); });
    help.addEventListener("close", function () { if (!viaButton) track("instalacja-zamknij"); try { localStorage.setItem(seenKey, "1"); } catch (e) {} });
    if (/[?&]pomoc-instalacji\b/.test(location.search)) openHelp(true);
    if (srodowisko === "android") {
      document.querySelectorAll('[data-umami-event="pobierz-apk"]').forEach(function (a) {
        a.addEventListener("click", function () { if (!seen()) setTimeout(openHelp, 300); });
      });
    }
  }

  // Samouczek (28.12.2026): wyszukiwarka na żywo. Porównanie bez polskich znaków; każde słowo musi pasować
  // (data-k zbudowane w build.py z tytułu, kroków, wskazówki i słów kluczowych). Pusty wpis pokazuje wszystko.
  var tq = document.getElementById("tut-q");
  if (tq) {
    var norm = function (x) { return x.toLowerCase().replace(/ł/g, "l").normalize("NFKD").replace(/[\u0300-\u036f]/g, ""); };
    var secs = Array.prototype.slice.call(document.querySelectorAll(".tut[data-k]"));
    var groups = Array.prototype.slice.call(document.querySelectorAll(".tut-group"));
    var count = document.getElementById("tut-count"), none = document.getElementById("tut-none");
    var toc = document.getElementById("tut-toc"), timer = null, sent = "";
    var run = function () {
      // Odmiana polska: dłuższe słowa porównujemy bez końcówki (przypomnienia ~ przypomnienie, kopii ~ kopia).
      var words = norm(tq.value).split(/\s+/).filter(Boolean).map(function (w) { return w.length >= 6 ? w.slice(0, w.length - 2) : w; }), shown = 0;
      secs.forEach(function (s) {
        var ok = words.every(function (w) { return s.getAttribute("data-k").indexOf(w) >= 0; });
        s.hidden = !ok; if (ok) shown++;
        var li = toc && toc.querySelector('li[data-s="' + s.id + '"]'); if (li) li.hidden = !ok;
      });
      groups.forEach(function (g) {
        var any = g.querySelector(".tut:not([hidden])"); g.hidden = !any;
        var cat = toc && toc.querySelector('[data-g="' + g.id + '"]'); if (cat) cat.hidden = !any;
      });
      var active = words.length > 0;
      count.hidden = !active || shown === 0; count.textContent = count.getAttribute("data-found").replace("{n}", shown);
      none.hidden = !active || shown > 0;
      // Statystyka: co ludzie wpisują (bez danych osobowych), raz na zakończone wpisywanie.
      clearTimeout(timer);
      if (active) timer = setTimeout(function () {
        var q = norm(tq.value).trim().slice(0, 40);
        if (q && q !== sent && window.umami && umami.track) { sent = q; umami.track("samouczek-szukaj", { fraza: q, wyniki: shown }); }
      }, 1500);
    };
    tq.addEventListener("input", run);
    var clr = document.getElementById("tut-clear");
    var syncClr = function () { if (clr) clr.hidden = !tq.value; };
    tq.addEventListener("input", syncClr);
    if (clr) clr.addEventListener("click", function () { tq.value = ""; run(); syncClr(); tq.focus(); });
    tq.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && tq.value) { tq.value = ""; run(); syncClr(); } });
    // Wyszukiwarka przykleja się tuż pod nagłówkiem, także gdy na telefonie nagłówek chowa górny wiersz (klasa compact).
    var tHdr = document.querySelector("header.top"), box = tq.closest(".tut-search");
    var pos = function () { if (tHdr && box) box.style.top = Math.max(0, Math.round(tHdr.getBoundingClientRect().bottom)) + "px"; };
    var later = null;
    window.addEventListener("scroll", function () { requestAnimationFrame(pos); clearTimeout(later); later = setTimeout(pos, 260); }, { passive: true });
    window.addEventListener("resize", pos);
    if (tHdr) tHdr.addEventListener("transitionend", pos);
    pos();
    var pre = new URLSearchParams(location.search).get("q");
    if (pre) { tq.value = pre; run(); syncClr(); }
  }

  // iPhone (Janek 26.12.2026): „Pobierz APK” nie pobiera pliku, którego nie da się zainstalować, tylko podświetla notkę
  // „tylko Android” z linkiem „Daj znać”. Umami liczy to jako osobne zdarzenie pobierz-ios, licznik GitHuba zostaje dla Androida.
  if (ios) {
    document.querySelectorAll('[data-umami-event="pobierz-apk"]').forEach(function (a) {
      a.setAttribute("data-umami-event", "pobierz-ios");
      a.addEventListener("click", function (ev) {
        ev.preventDefault();
        var box = a.closest(".hero-act, .release-card") || document;
        var note = box.querySelector('.env-note[data-env="ios"]');
        if (!note) return;
        note.hidden = false;
        note.scrollIntoView({ behavior: "smooth", block: "center" });
        note.classList.remove("env-note-pulse"); void note.offsetWidth; note.classList.add("env-note-pulse");
      });
    });
  }
})();

// /kawa/ (Janek 31.12.2026): wejście z aplikacji liczy Umami (UTM i zdarzenie „kawa” z miejscem), potem przekierowanie na
// buycoffee.to. Najpóźniej po 1 s, także gdy Umami jest zablokowane; link na stronie działa zawsze.
(function () {
  var m = document.querySelector("main[data-redirect]");
  if (!m) return;
  var to = m.getAttribute("data-redirect"), done = false;
  var go = function () { if (!done) { done = true; location.replace(to); } };
  setTimeout(go, 1000);
  var place = (location.search.match(/[?&]utm_content=([^&]+)/) || [])[1] || "";
  var tries = 0;
  var wait = setInterval(function () {
    tries++;
    if (window.umami && umami.track) {
      clearInterval(wait);
      try {
        var p = umami.track("kawa", { miejsce: decodeURIComponent(place) });
        if (p && p.then) p.then(function () { setTimeout(go, 150); }, go); else setTimeout(go, 300);
      } catch (e) { go(); }
    } else if (tries > 18) clearInterval(wait);
  }, 50);
})();

// Przewijanie strony głównej (Janek 31.12.2026, ostatni dodany pomiar): „przewiniecie” z nazwą sekcji, gdy sekcja pierwszy
// raz wejdzie w górne 60% ekranu (każda raz na wizytę), i „koniec-strony” przy stopce. Nazwy wspólne dla PL i EN.
(function () {
  if (!("IntersectionObserver" in window) || !document.getElementById("galeria") && !document.getElementById("gallery")) return;
  var names = { galeria: "wyglad", gallery: "wyglad", funkcje: "funkcje", features: "funkcje", prywatnosc: "prywatnosc", privacy: "prywatnosc",
    bezpieczenstwo: "bezpieczenstwo", security: "bezpieczenstwo", pobierz: "pobierz", download: "pobierz", instalacja: "instalacja", install: "instalacja",
    faq: "faq", opinie: "opinie", reviews: "opinie", wersje: "wersje", versions: "wersje", "o-projekcie": "o-projekcie", about: "o-projekcie" };
  var sent = {};
  var send = function (name, data) { try { if (window.umami && umami.track) { umami.track(name, data); return true; } } catch (e) {} return false; };
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      var el = en.target, key = names[el.id];
      if (!key || sent[key]) return;
      if (send("przewiniecie", { sekcja: key })) { sent[key] = true; io.unobserve(el); }
    });
  }, { rootMargin: "0px 0px -40% 0px" });
  var secs = Array.prototype.filter.call(document.querySelectorAll("main section[id]"), function (sec) { return names[sec.id]; });
  secs.forEach(function (sec) { io.observe(sec); });
  // Stopka i ostatnie krótkie sekcje nie dojdą do górnych 60% ekranu (strona się kończy), więc przy widocznej stopce
  // liczymy koniec i wszystkie widoczne jeszcze nieliczone sekcje.
  var f = document.querySelector("footer");
  if (f) new IntersectionObserver(function (entries, obs) {
    if (!entries.some(function (en) { return en.isIntersecting; })) return;
    secs.forEach(function (sec) {
      var k = names[sec.id];
      if (!sent[k] && sec.getBoundingClientRect().top < innerHeight && send("przewiniecie", { sekcja: k })) { sent[k] = true; io.unobserve(sec); }
    });
    if (!sent.koniec && send("koniec-strony")) { sent.koniec = true; obs.disconnect(); }
  }, { threshold: 0.2 }).observe(f);
})();

// Desktop: „Pobierz” w pasku, gdy nie widać ani przycisku w banerze, ani sekcji Pobierz (Janek 31.12.2026).
(function () {
  var btn = document.querySelector(".hdr-get"), hero = document.querySelector(".hero-pin .btn-primary"),
    dl = document.getElementById("pobierz") || document.getElementById("download");
  if (!btn || !hero || !dl || !("IntersectionObserver" in window)) return;
  var vis = { hero: true, dl: false };
  var upd = function () {
    var on = !vis.hero && !vis.dl;
    document.body.classList.toggle("show-hdr-get", on);
    if (on) { btn.removeAttribute("tabindex"); btn.removeAttribute("aria-hidden"); }
    else { btn.setAttribute("tabindex", "-1"); btn.setAttribute("aria-hidden", "true"); }
  };
  new IntersectionObserver(function (es) { es.forEach(function (en) { vis[en.target === hero ? "hero" : "dl"] = en.isIntersecting; }); upd(); }, { rootMargin: "-64px 0px 0px 0px" })
    .observe(hero);
  new IntersectionObserver(function (es) { es.forEach(function (en) { vis.dl = en.isIntersecting; }); upd(); }, { rootMargin: "-64px 0px -30% 0px" }).observe(dl);
})();


// Nieaktualna wersja (Janek 01.01.2027): wejście z linku w aplikacji (utm_source=aplikacja) z numerem wersji w utm_campaign
// (od 1.14.0) starszym niż najnowsza albo bez numeru (wersja sprzed 1.14.0) pokazuje informację o aktualizacji.
// Wszystko w przeglądarce; Umami liczy tylko zdarzenie „stara-wersja” z numerem wersji. Zamknięcie pamiętane dla danej najnowszej wersji.
(function () {
  var box = document.getElementById("old-ver");
  if (!box) return;
  var q = location.search + "&" + (location.hash.split("?")[1] || "");
  var par = function (k) { var m = q.match(new RegExp("[?&]" + k + "=([^&#]*)")); return m ? decodeURIComponent(m[1].replace(/\+/g, " ")) : null; };
  if (par("utm_source") !== "aplikacja") return;
  var latest = box.getAttribute("data-latest"), cur = par("utm_campaign"), key = "vitalio-old-ver";
  var ver = /^\d+(\.\d+){1,2}$/;
  if (cur !== null && !ver.test(cur)) return;
  var older = function (a, b) {
    var x = a.split("."), y = b.split(".");
    for (var i = 0; i < 3; i++) { var d = (parseInt(x[i], 10) || 0) - (parseInt(y[i], 10) || 0); if (d) return d < 0; }
    return false;
  };
  if (cur !== null && !older(cur, latest)) return;
  try { if (localStorage.getItem(key) === latest) return; } catch (e) {}
  box.querySelector(".ov-msg").textContent = cur ? box.getAttribute("data-known").replace("{cur}", cur) : box.getAttribute("data-unknown");
  box.hidden = false;
  box.querySelector(".ov-x").addEventListener("click", function () {
    box.hidden = true;
    try { localStorage.setItem(key, latest); } catch (e) {}
  });
  var tries = 0, wait = setInterval(function () {
    tries++;
    try { if (window.umami && umami.track) { clearInterval(wait); umami.track("stara-wersja", { wersja: cur || "przed-1.14.0" }); return; } } catch (e) {}
    if (tries > 30) clearInterval(wait);
  }, 100);
})();
