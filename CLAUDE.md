# Vitalio: strona (vitalio-website)

Statyczna strona i centrum pobierania aplikacji Vitalio, budowana przez `tools/build.py` do `dist/`, hostowana na Cloudflare Pages (od 02.01.2027, projekt `vitalio`, wdrożenie przez `.github/workflows/pages.yml`) pod własną domeną https://vitalio-app.com (domena i DNS w Cloudflare; `www` przekierowuje regułą Redirect Rules na domenę bez www). Stary adres https://vitalio-android.netlify.app zostaje na Netlify i przekierowuje 301 (reguła w ostatnim wdrożeniu Netlify; buildy tej strony na Netlify zatrzymane); musi działać na stałe, bo mają go aplikacje do 1.13.2.

## Tryb pracy z Jankiem
- Proaktywność (prośba Janka 09.12.2026): Claude sam proponuje możliwości, które mogą się przydać (narzędzia, usługi, usprawnienia, ryzyka, kwestie prawne i prywatności), także poza bieżącym zadaniem; kompleksowo, z kosztem i priorytetem. Przy każdej zmianie sprawdza skutki uboczne (np. polityka prywatności, FAQ, budżety, limity).
- Rytm wydań (decyzja Janka 09.12.2026): rzadziej, większymi paczkami. Termin publikacji strony (staging → main) i wydania aplikacji wskazuje Janek; Claude może zasugerować, ale nie wydaje sam.
- Gdy Janek wypisuje uwagi, pomysły lub todo, każdy punkt (także w trybie rozkazującym, np. „przenieś”, „popraw”) to notatka do `TODO.md`, nie polecenie. Realizacja dopiero po wyraźnym „rób”/„wdrażaj”, całą paczką. W razie wątpliwości pytaj.

## Wdrożenia (Cloudflare Pages, od 02.01.2027)
- Przeniesione z Netlify (decyzja Janka 02.01.2027), bo kredyty Netlify (wspólne dla zespołu dev-jq: Pachnę, portfolio) zjadał też ruch strony i groziło wstrzymanie wszystkich stron. Cloudflare Pages Free: bez limitu transferu i zapytań, 500 wdrożeń/mies.
- Workflow `pages.yml`: push na `main` = produkcja (vitalio-app.com, alias vitalio.pages.dev), push na `staging` = podgląd https://staging.vitalio.pages.dev (nagłówek noindex). Commit z `[skip ci]` nie wdraża. Sekrety repo: `CLOUDFLARE_API_TOKEN` (tylko Cloudflare Pages: Edit, ważny do 02.01.2028, potem nowy token) i `CLOUDFLARE_ACCOUNT_ID`.
- Build: `HOST=cloudflare` w workflow dopisuje do `_headers` nagłówki z `netlify.toml` i pomija regułę starego hosta w `_redirects` (Pages nie obsługuje przekierowań po hoście). `netlify.toml` zostaje dla starego adresu.
- Netlify: nie wdrażamy już tej strony (buildy zatrzymane), więc limit kredytów Netlify nie dotyczy Vitalio. Nie włączaj buildów z powrotem bez decyzji Janka.
- Zmiany robimy na gałęzi `staging`. Na `main` scalamy zaakceptowaną paczkę zmian jednym pushem; termin publikacji nadal wskazuje Janek (rytm paczkami, bez limitu liczby publikacji).
- Pliki APK do pobrania: wydania GitHub tego (publicznego) repo, tworzone przez `.github/workflows/releases.yml` z `apk/` i `releases.json` (repo aplikacji jest prywatne). Sandbox Claude nie może sam tworzyć wydań: robi to workflow po pushu.
- Wyjątek: CI repozytorium aplikacji (dev-jq/vitalio-android) przy wydaniu wysyła APK i `releases.json` prosto na `main`.

## Build
- `tools/build.py` w CI (Cloudflare Pages, wcześniej Netlify) działa tylko na bibliotece standardowej Pythona (bez pip). Grafiki i pliki wymagające bibliotek (kod QR: `tools/make_qr.py` z segno, obrazy OG: `tools/og/`) generujemy lokalnie i commitujemy gotowe pliki. Lekcja 29.12.2026: import segno w build.py zablokował wdrożenia stagingu.
- Przed pushem zbuduj z zablokowanymi bibliotekami zewnętrznymi (jak w CI), np. przez meta_path blokujący segno/PIL/fontTools.

## Zasady treści
- Bez obietnicy „bez reklam”. Opinie tylko prawdziwe (`reviews.json`), za zgodą autora; wypowiedź twórcy z plakietką „Twórca aplikacji”, bez danych strukturalnych Review.
- Teksty po polsku i angielsku, bez długich myślników. Daty dd.MM.yyyy.
- Commity: `KZ-<etap>: feat|fix|chore|docs: Text in English`.

## Pamięć projektu
- Decyzje dotyczące strony zapisuj w `docs/DECISIONS.md` repo aplikacji (sekcja „UX i treści” lub „Wydania i infrastruktura”); wejście dla innych agentów: `AGENTS.md`.
