# Vitalio: strona (vitalio-website)

Statyczna strona i centrum pobierania aplikacji Vitalio, budowana przez `tools/build.py` do `dist/`, hostowana na Netlify pod własną domeną https://vitalio-app.com (od 27.12.2026; domena i DNS w Cloudflare, rekordy CNAME „DNS only”; stary adres https://vitalio-android.netlify.app przekierowuje 301 regułą w `_redirects` (tools/build.py), Netlify nie robi tego sam).

## Tryb pracy z Jankiem
- Proaktywność (prośba Janka 09.12.2026): Claude sam proponuje możliwości, które mogą się przydać (narzędzia, usługi, usprawnienia, ryzyka, kwestie prawne i prywatności), także poza bieżącym zadaniem; kompleksowo, z kosztem i priorytetem. Przy każdej zmianie sprawdza skutki uboczne (np. polityka prywatności, FAQ, budżety, limity).
- Rytm wydań (decyzja Janka 09.12.2026): rzadziej, większymi paczkami. Termin publikacji strony (staging → main) i wydania aplikacji wskazuje Janek; Claude może zasugerować, ale nie wydaje sam.
- Gdy Janek wypisuje uwagi, pomysły lub todo, każdy punkt (także w trybie rozkazującym, np. „przenieś”, „popraw”) to notatka do `TODO.md`, nie polecenie. Realizacja dopiero po wyraźnym „rób”/„wdrażaj”, całą paczką. W razie wątpliwości pytaj.

## Wdrożenia (limit planu Free)
- Netlify Free: 300 kredytów/mies., wdrożenie produkcyjne (push na `main`) = 15 kredytów, czyli ok. 20 wdrożeń miesięcznie. Wdrożenia z gałęzi są darmowe. Okres rozliczeniowy: od 24. do 23. dnia miesiąca (kredyty odnawiają się 24.).
- UWAGA (26.12.2026): kredyty są wspólne dla całego zespołu Netlify dev-jq (także Pachnę, portfolio i inne strony), a oprócz wdrożeń zużywa je ruch: transfer 20 kredytów/GB, zapytania 2 kredyty/10 tys. (także na staging). Po wyczerpaniu kredytów Netlify wstrzymuje WSZYSTKIE strony zespołu do 24. dnia miesiąca. Przed publikacją poproś Janka o stan „Credits available” i zostaw rezerwę min. 60 kredytów. Doświadczenie Janka (26.12.2026): gdy kredyty wyczerpały wdrożenia, licznik stanął na 15, strony działały, zablokowane było tylko wgrywanie. Plan awaryjny (GitHub Pages) odrzucony 26.12.2026.
- Zmiany robimy na gałęzi `staging` (podgląd: https://staging--vitalio-android.netlify.app). Na `main` scalamy zaakceptowaną paczkę zmian jednym pushem.
- Budżet: najwyżej 2 wydania aplikacji i 4 publikacje strony w miesiącu, reszta to rezerwa na pilne poprawki.
- Wyjątek na premierę (decyzja Janka 26.12.2026): w okresie 24.12.2026–23.01.2027 do 8 publikacji strony (pierwsze posty, szybkie poprawki ścieżki pobierania). Gdy ruch się uspokoi, wracamy do 4.
- Pliki APK do pobrania: wydania GitHub tego (publicznego) repo, tworzone przez `.github/workflows/releases.yml` z `apk/` i `releases.json` (repo aplikacji jest prywatne). Sandbox Claude nie może sam tworzyć wydań: robi to workflow po pushu.
- Wyjątek: CI repozytorium aplikacji (dev-jq/vitalio-android) przy wydaniu wysyła APK i `releases.json` prosto na `main`.

## Build
- `tools/build.py` na Netlify działa tylko na bibliotece standardowej Pythona (bez pip). Grafiki i pliki wymagające bibliotek (kod QR: `tools/make_qr.py` z segno, obrazy OG: `tools/og/`) generujemy lokalnie i commitujemy gotowe pliki. Lekcja 29.12.2026: import segno w build.py zablokował wdrożenia stagingu.
- Przed pushem zbuduj z zablokowanymi bibliotekami zewnętrznymi (jak w Netlify), np. przez meta_path blokujący segno/PIL/fontTools.

## Zasady treści
- Bez obietnicy „bez reklam”. Opinie tylko prawdziwe (`reviews.json`), za zgodą autora; wypowiedź twórcy z plakietką „Twórca aplikacji”, bez danych strukturalnych Review.
- Teksty po polsku i angielsku, bez długich myślników. Daty dd.MM.yyyy.
- Commity: `KZ-<etap>: feat|fix|chore|docs: Text in English`.

## Pamięć projektu
- Decyzje dotyczące strony zapisuj w `docs/DECISIONS.md` repo aplikacji (sekcja „UX i treści” lub „Wydania i infrastruktura”); wejście dla innych agentów: `AGENTS.md`.
