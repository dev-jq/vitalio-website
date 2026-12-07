<p align="center">
  <img src="src/assets/img/og.png" width="760" alt="Vitalio: Twoje zdrowie. Twoje dane.">
</p>

<h1 align="center">Vitalio</h1>

<p align="center">
  <strong>Twoje osobiste centrum zdrowia na Androida.</strong><br>
  Wyniki badań, wizyty, leki i profilaktyka w jednym miejscu. Bez internetu, bez konta, dane tylko na telefonie.
</p>

<p align="center">
  <a href="https://vitalio-android.netlify.app"><img alt="Pobierz" src="https://img.shields.io/badge/pobierz-vitalio--android.netlify.app-B12E48"></a>
  <img alt="Najnowsza wersja" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvitalio-android.netlify.app%2Freleases.json&query=%24.releases%5B0%5D.version&label=wersja&color=151C2C">
  <img alt="Android 8.0+" src="https://img.shields.io/badge/Android-8.0%2B-3DDC84">
  <img alt="Bez internetu" src="https://img.shields.io/badge/uprawnienie%20internetu-brak-B12E48">
  <img alt="Bez ciasteczek" src="https://img.shields.io/badge/strona-bez%20ciasteczek%20i%20analityki-697386">
</p>

<p align="center">
  <a href="https://vitalio-android.netlify.app"><strong>vitalio-android.netlify.app</strong></a> ·
  <a href="https://vitalio-android.netlify.app/en/">English</a> ·
  <a href="https://vitalio-android.netlify.app/#wersje">Wersje</a> ·
  <a href="https://vitalio-android.netlify.app/prywatnosc/">Prywatność</a>
</p>

---

To repozytorium zawiera **oficjalną stronę aplikacji Vitalio** z centrum pobierania: każdą opublikowaną wersję APK z opisem zmian, rozmiarem i sumą SHA-256. Kod źródłowy samej aplikacji jest prywatny.

## Aplikacja w skrócie

| | |
|---|---|
| **Wyniki badań** | ok. 120 parametrów z normami zależnymi od płci, wykresy, trendy, wskaźniki wyliczane automatycznie, wydruk PDF dla lekarza |
| **Terminy i sprawy** | kalendarz wizyt z własnymi etykietami, przypomnienia, pytania do lekarza, lista spraw |
| **Leki i suplementy** | dawkowanie, pory dnia, zapas z prognozą „czas na receptę” |
| **Moduły do włączenia** | stomatologia, wzrok, aktywność, płodność, 9 filarów zdrowia |
| **Twoje dane** | kopie zapasowe (także szyfrowane hasłem), punkty przywracania, historia importów i eksportów |

<p align="center">
  <img src="src/assets/img/shots/przeglad.webp" width="180" alt="Przegląd">
  <img src="src/assets/img/shots/wyniki.webp" width="180" alt="Wyniki badań">
  <img src="src/assets/img/shots/terminy.webp" width="180" alt="Kalendarz">
  <img src="src/assets/img/shots/terminy-lista.webp" width="180" alt="Terminy w ciemnym motywie">
</p>
<p align="center"><sub>Zrzuty ekranu na danych przykładowych.</sub></p>

## Prywatność, którą da się sprawdzić

- **Brak uprawnienia do internetu.** Android pokazuje listę uprawnień przed instalacją: Vitalio nie może niczego wysłać ani pobrać.
- **Bez konta i bez chmury.** Dane są zapisane tylko na telefonie, automatyczna kopia Androida w chmurze jest wyłączona.
- **Dane wychodzą tylko z Twojej decyzji:** gdy zapiszesz kopię we wskazanym miejscu albo udostępnisz plik.
- **Strona też nie śledzi:** zero ciasteczek, analityki i zasobów z innych serwisów, ścisła polityka bezpieczeństwa treści (CSP).

## Weryfikacja pliku APK

Każda wersja na stronie ma sumę **SHA-256** pliku (też w [`releases.json`](releases.json)). Wszystkie wersje są podpisane tym samym certyfikatem, dlatego instalują się na poprzednie bez utraty danych.

```text
Certyfikat podpisu (SHA-256)
32:EC:76:66:23:A0:9F:C9:1D:BD:40:48:85:EE:F9:8B:A8:F4:EC:AB:E6:62:6A:25:A6:8E:C7:48:44:BB:F5:B2
```

```bash
sha256sum vitalio-1.3.1.apk                 # porównaj z sumą na stronie
apksigner verify --print-certs vitalio-1.3.1.apk   # porównaj certyfikat
```

## Jak działa strona

```
releases.json ──┐
apk/*.apk ──────┼──▶ tools/build.py ──▶ dist/ ──▶ Netlify
src/ ───────────┘    (PL /, EN /en/, prywatność, mapa strony, opis dla Google)
```

- **Statyczny HTML, CSS i odrobina JS** (motyw jasny/ciemny, menu). Lista wydań jest renderowana w HTML przy budowaniu, więc działa bez JavaScriptu i jest czytelna dla wyszukiwarek.
- **Build bez zależności:** tylko biblioteka standardowa Pythona.
- **Nowe wydanie bez ręcznej edycji HTML:** CI repozytorium aplikacji po opublikowaniu wersji uruchamia `tools/add_release.py`, który kopiuje APK, liczy rozmiar i SHA-256, dopisuje changelog PL/EN do `releases.json` i wysyła commit: zawsze na `staging` (podgląd), a na `main` (produkcja) tylko wydania bez `[bez-strony]`. Netlify publikuje resztę.
- **Kolejność strony:** hero → Wygląd → Funkcje → Prywatność → Konkrety → Pobierz → Instalacja → FAQ → Opinie → Wersje (historia wydań) → O projekcie. Menu: Wygląd, Funkcje, Prywatność, Bezpieczeństwo, Pobierz, Wersje; na telefonie pływający przycisk „Pobierz”.
- **Pobieranie z GitHub Releases:** przyciski prowadzą do wydań GitHub tego repozytorium (GitHub liczy pobrania, transfer nie obciąża Netlify). Wydania tworzy workflow `.github/workflows/releases.yml` z plików `apk/` dla każdej wersji z `releases.json` (sprawdza SHA-256); stare adresy `/apk/...` przekierowują do wydań.
- **Szybkość (Core Web Vitals):** CSS i inicjalizacja motywu inline (zero zasobów blokujących), font Inter z własnego serwera z metrykami fontu zastępczego (CLS 0), obrazy WebP w 3 rozmiarach (`srcset`), wczesne ładowanie głównego obrazu, `content-visibility` dla dalszych sekcji. Lighthouse: 100 w wydajności, dostępności, dobrych praktykach i SEO.
- **SEO:** adresy kanoniczne, `hreflang` PL/EN, Open Graph i Twitter z obrazem 1200×630 dla każdego języka, dane strukturalne (MobileApplication, WebSite, Organization, FAQPage, BreadcrumbList), mapa strony z obrazami.
- **Dostępność:** natywne akordeony `<details>`, obsługa klawiatury, opisy dla czytników ekranu, poszanowanie `prefers-reduced-motion` i `prefers-color-scheme`.

| Ścieżka | Zawartość |
|---|---|
| `releases.json` | wydania: wersja, data, plik, rozmiar, SHA-256, minimalny Android, changelog PL/EN |
| `apk/` | pliki APK (tylko faktycznie opublikowane wersje) |
| `notes/` | publiczne changelogi wydań (PL/EN) |
| `src/` | style, skrypty, font Inter, ikony Lucide, logo i zrzuty ekranu |
| `tools/build.py` | generator stron |
| `tools/add_release.py` | dodawanie wydania |
| `netlify.toml` | build, nagłówki bezpieczeństwa, typ i cache plików APK (CSP z hashami generuje build do `dist/_headers`) |

### Podgląd lokalny

```bash
python3 tools/build.py && python3 -m http.server -d dist 8000
# http://localhost:8000
```

### Ręczne dodanie wydania

```bash
python3 tools/add_release.py 1.4.0 vitalio-1.4.0.apk --notes-pl notes/v1.4.0.pl.md --notes-en notes/v1.4.0.en.md
```

Plik notatek: pierwsza linia to tytuł wydania, kolejne linie zaczynające się od `- ` to punkty listy.

## English

Vitalio is a free, offline Android app for your health records: lab results, appointments, medicines, supplements, dental care, vision, activity and fertility. No account and **no internet permission**: your data stays on your phone. This repository hosts the official website and download center ([English version](https://vitalio-android.netlify.app/en/)); every release lists its SHA-256 checksum and all releases share one signing certificate (above). The app interface is currently in Polish.

## Zastrzeżenia i licencje

Vitalio nie jest wyrobem medycznym: porządkuje informacje i pomaga przygotować się do wizyty, ale nie stawia diagnoz i nie zastępuje porady lekarza.

Treści, logo, zrzuty ekranu i pliki APK: © 2026 Vitalio, wszelkie prawa zastrzeżone. Komponenty zewnętrzne:
[Inter](https://rsms.me/inter/) (SIL Open Font License 1.1, [`LICENSES/inter-OFL-1.1.txt`](LICENSES/inter-OFL-1.1.txt)),
[Lucide](https://lucide.dev) (ISC, [`LICENSES/lucide-ISC.txt`](LICENSES/lucide-ISC.txt)). Android jest znakiem towarowym Google LLC.
