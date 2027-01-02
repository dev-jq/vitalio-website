# Kolejka zmian strony (czeka na sygnał Janka)

Zlecone 07.12.2026, do jednej paczki na `staging`:
- [x] Nadtytuł „BEZPIECZEŃSTWO” nad nagłówkiem „Zabezpieczenia, które da się sprawdzić” zmienić na „KONKRETY” (EN odpowiednio, np. „SPECIFICS”).
- [x] Historia wydań: wszystkie wersje zwinięte na starcie, także najnowsza; szczegóły po rozwinięciu.
- [x] Aktywna pozycja menu: tło w kolorze stopki, biały tekst zamiast czerwieni (czerwony kojarzy się z błędem). Jasny i ciemny motyw, kontrast min. 4.5:1.
- [x] Etykieta nad tytułem w hero: kolejność „Android · Personal Health Manager” (Android pierwszy) i kolorystyka jak aktywne menu (tło w kolorze stopki, biały tekst) zamiast czerwieni.

Zgłoszone 07.12.2026 (po paczce 1):
- [x] Menu: pozycja „Wygląd” (EN „Screenshots”) między „Wersje” a „Funkcje”, kotwica do sekcji ze zrzutami (#galeria / #gallery), z podświetleniem przy przewijaniu.
- [x] Galeria: dodać zrzut ekranu Ustawień aplikacji (dane przykładowe) na końcu albo pod koniec obecnych zrzutów; zrzut z testu Roborazzi w repo aplikacji, warianty 240/360/540 webp.

Zgłoszone 07.12.2026 (paczka 2):
- [x] Mobile: prowadzenie po stronie. Pod przyciskiem w hero drugi przycisk „Dlaczego warto?” (przewija do Funkcji/Prywatności), w kluczowych sekcjach link „Dalej: …” (np. do FAQ), na końcu „Chcę wypróbować Vitalio” przewijający do pobierania. Do rozważenia: pływający przycisk „Pobierz” na mobile po przewinięciu hero.
- [x] „Wesprzyj autora” (link do wpłat w stylu „postaw kawę”) w sekcji O projekcie, spójnie z aplikacją (decyzja co do serwisu: buycoffee.to lub Buy Me a Coffee).

Zgłoszone 07.12.2026 (paczka 3, czeka na „rób”):
- [x] „Wesprzyj autora”: dopisać „(dobrowolne)” (strona i aplikacja).
- [x] Pod przyciskiem „Postaw kawę” mały rząd metod płatności z buycoffee.to: BLIK, karta (Visa, Mastercard), Google Pay, Apple Pay, przelew online. Monochromatyczne, małe znaki (Simple Icons, CC0) albo sam tekst; znaki towarowe dopisać do noty w stopce.
- [x] FAQ „Czy instalacja z pliku APK jest bezpieczna?”: dopisać przebieg skanowania Play Protect („Zalecane skanowanie aplikacji” → „Skanuj aplikację” → „Ta aplikacja wygląda bezpiecznie” → „Zainstaluj”) i dodać przycięte zrzuty z prawdziwej instalacji (notes/instalacja/, bez paska stanu i listy plików); wspomnieć, że część telefonów (np. Xiaomi) ma też własny skaner.
- [x] FAQ: „Z jakich uprawnień systemowych korzysta aplikacja?” Odpowiedź według manifestu (brak internetu; powiadomienia opcjonalne, do włączenia w ustawieniach) i zrzut ekranu uprawnień z telefonu (materiały gotowe: notes/uprawnienia/, przycięte: „Ma dostęp: Powiadomienia”, „Nie odmówiono żadnych uprawnień”; Xiaomi: skróty, ekran blokady, okna w tle wyłączone).

Zgłoszone 07.12.2026 wieczorem (czeka na „rób”):
- [x] Staging: dociągnąć wydania 1.3.2, 1.4.0, 1.4.1, 1.4.2 i 1.5.0 (wydane jako [bez-strony], więc nie trafiły ani na main, ani na staging). APK z wydań repo aplikacji, notatki z docs/release-notes/public/, przez tools/add_release.py.
- [x] Na przyszłość (repo aplikacji, CI): wydanie z [bez-strony] wysyła APK i releases.json na `staging` zamiast nic nie robić, żeby staging zawsze miał najnowszą wersję, a publikacja na main była tylko scaleniem paczki.
- [x] Historia wydań (changelog) niżej: pod sekcję Opinie. Menu „Wersje” przesuwa się odpowiednio; przy przycisku pobierania zostaje mały link „Co nowego w X.Y.Z” do tej sekcji.
- [x] Etykieta w hero, wersja PL: „Android · Twoje osobiste centrum zdrowia” (podtytuł PL z marki) zamiast angielskiego „Personal Health Manager”; EN bez zmian. Jeśli na wąskim telefonie łamie się na dwie linie: „Android · Osobiste centrum zdrowia”.
- [x] Nowa kolejność sekcji (zastępuje „Wygląd nad Pobierz” i „changelog pod Opinie”): Hero → Wygląd → Funkcje → Prywatność → Konkrety → Pobierz → Instalacja → FAQ → Opinie → Wersje; menu w tej samej kolejności. Gdy przybędzie opinii użytkowników: Opinie nad Pobierz.
- [x] Przyciski prowadzące po zmianie kolejności: usunąć linki „Dalej: …” między sekcjami (przewijanie jest już liniowe); „Dlaczego warto?” w hero zamienić na „Zobacz aplikację” (do sekcji Wygląd); zostają pływający „Pobierz” na mobile, link „Co nowego w X.Y.Z” przy pobieraniu i „Chcę wypróbować Vitalio” na końcu (wraca do Pobierz).
- [x] Funkcje: „9 filarów zdrowia” → „7 filarów zdrowia” (PL i EN), zgodnie z aplikacją 1.5.0.

Propozycje Claude 07.12.2026 (Janek: na razie nie, przypomnieć później):
- Weryfikacja dewelopera Androida (od 01.03.2027): rejestracja pl.vitalio.app w Play Console w styczniu; potem pytanie w FAQ o działanie po zmianach w Androidzie.
- Pierwsza opinia prawdziwej użytkowniczki (za zgodą); przy kilku opiniach sekcja Opinie nad Pobierz.
- 29.12: przegląd paczki na stagingu i publikacja na main po odnowieniu kredytów.
- Aplikacja: przegląd ciemnego motywu zakładki 7 filarów.

Zgłoszone 07.12.2026 (czeka na „rób”):
- [x] Pływający „Pobierz” (mobile): po dotknięciu tekst robi się czerwony na czerwonym tle. Przyczyna: ogólne `a:hover { color: var(--red-hover) }` wygrywa z `.fab-dl` (na telefonie stan hover zostaje po dotknięciu). Poprawka: `.fab-dl:hover, .fab-dl:active, .fab-dl:focus-visible` z kolorem tekstu `--on-red` i tłem `--red-hover`; sprawdzić też inne przyciski-linki (`.btn-*`) w jasnym i ciemnym motywie. Tekst przycisku zostaje „Pobierz”.

Publikacja (08.12.2026): kredyty Netlify odnawiają się 24.12.2026. Plan: publikacja paczki ze `staging` na `main` 24.12 (na święta), po przeglądzie podglądu i akceptacji Janka; przed nią poprawka koloru pływającego „Pobierz” (czeka na „rób”).
- [x] 08.12.2026: FAQ „Czy Vitalio jest darmowy?” i „Czy mogę przygotować PDF dla lekarza?” (PL/EN); Funkcje: Pomiary domowe, Dziennik objawów, PDF dla lekarza; Galeria: pomiary, ciśnienie i tętno, dziennik objawów, raport PDF (zrzuty z danymi przykładowymi).

Zgłoszone 08.12.2026 (czeka na „rób”):
- [x] Mail z powiadomieniem o opinii (działa od 08.12.2026): czytelne pola. Ocena pokazuje się jako „5 gwiazdek: 5” (Netlify bierze etykietę pierwszego pasującego elementu), język jako „Jezyk: pl”. Poprawka: etykieta pola oceny „Ocena” (np. ukryta etykieta grupy) i wartość „5/5”, pole języka z etykietą „Język”. Pole podpisu: etykieta „Autor” (tak też w mailu), a „imię lub pseudonim, opcjonalnie” jako podpowiedź pod polem lub w placeholderze (PL i EN: „Author”). Temat ustawił Janek w panelu Netlify („Vitalio: pojawiła się nowa opinia!”, z przedrostkiem [Netlify]); zostaje. Usunięcie przedrostka wymagałoby tematu w HTML formularza (ukryte pole subject z data-remove-prefix), który zastępuje temat z panelu: tylko na prośbę Janka.
- [x] Historia wydań: widoczne 5 najnowszych wersji, pod nimi rozwijany przycisk „Pokaż starsze wersje (N)” / „Show older versions (N)” (details/summary, bez JS, bez przewijanej ramki). Decyzja Janka 08.12.2026.

## Statystyki ruchu (09.12.2026) — Umami Cloud włączony na staging (ID ustawione), na produkcji od publikacji 24.12
- Cel: liczba odwiedzin LP, skąd przychodzą, kliknięcia „Pobierz”. Bez ciasteczek i bez banera zgód (spójne z „Twoje zdrowie. Twoje dane.”).
- Netlify Web Analytics na planie Free: tylko 1 dzień historii (Personal 7 dni za 9 USD/mies.), więc do trendów się nie nadaje.
- Kandydaci bez opłat: Umami Cloud (plan Hobby: 100 tys. zdarzeń/mies., 3 strony, 6 mies. historii, zdarzenia np. klik „Pobierz”), GoatCounter (darmowy do użytku niekomercyjnego, bardzo lekki), Cloudflare Web Analytics (darmowy, bez limitu, prosty).
- Pobrania APK: liczniki pobrań wydań GitHub tego repo (już są, za darmo), raport przez gh api.
- Po wyborze: konto zakłada Janek, skrypt dodaję do szablonu (PL i EN), zdarzenie kliknięcia „Pobierz”, wzmianka w polityce prywatności / FAQ, publikacja razem z paczką 24.12.


Opinia z zewnątrz (przekazana przez Janka 12.12.2026), do paczki 24.12 po „rób” (staging bez kosztu):
- [x] Play Protect: zamiast samego „Zainstaluj mimo to” dwa przypadki. „Nieznany deweloper / nie ze Sklepu Play” (to zwykłe ostrzeżenie przy APK): najpierw „Skanuj aplikację”, potem „Zainstaluj”; „Zainstaluj mimo to” tylko jako alternatywa. „Aplikacja szkodliwa”: przerwij instalację i napisz do nas. Dotyczy kroków instalacji (PL/EN), animacji instalacji (m5) i FAQ; spójnie z FAQ o skanowaniu. Po weryfikacji dewelopera w Play Console (w toku) sprawdzić, czy treść okna się zmienia.
- [x] Przy „Pobierz” w hero: link „Jak zainstalować?” (kotwica do instalacji) i dopisek „APK z oficjalnych wydań na GitHubie · Android 8+” (zamiast/obok obecnego „Android 8+ · APK · rozmiar · Bezpłatnie”).
- [x] Galeria: zaczyna się od wartości: Przegląd → Wyniki → Pomiary → PDF dla lekarza (+ ew. Wykres parametru, Terminarz); reszta z 18 zrzutów pod „Pokaż wszystkie”. Blokada nie jako pierwszy zrzut.
- [x] „Co mówią użytkownicy” → „Od twórcy” (EN „From the creator”) dopóki w reviews.json jest tylko wpis twórcy; automatycznie wraca do „Co mówią użytkownicy”, gdy dojdzie prawdziwa opinia.
- [x] FAQ: rozdzielić wprost „Strona: anonimowe statystyki Umami” od „Aplikacja: działa offline, nie ma uprawnienia do internetu, nic nie wysyła” (dziś w jednej odpowiedzi; sprawdzić też sekcję Prywatność i politykę).

Filmy i prezentacja (rozmowa Janka z Kropką 12.12.2026; kierunek do ustalenia, potem „rób”):
- [ ] Pionowy film 30–45 s na post FB 01.01: nagrania ekranu Janka (3–4 klipy) na danych przykładowych, montaż Claude (ramka telefonu, napisy PL/EN). Claude przygotuje listę ujęć i plik kopii z fikcyjnym profilem.
- [x] (Zrobione 15.12.2026 na `staging`: 7 nagrań Kropki z 1.13.0 w Galerii, blok „Zobacz w ruchu”; plakat WebP ok. 10–27 KB wczytywany leniwie, MP4 1,7 MB łącznie wczytywane dopiero po stuknięciu; produkcja 24.12.) 2–3 pętle 5–10 s w sekcji Funkcje (dodanie wyniku, raport PDF, przypomnienie): własny hosting (bez YouTube, obietnica „bez zasobów z innych serwisów”), ok. 1–2 MB, ładowanie leniwe, bez dźwięku, prefers-reduced-motion. Transfer zużywa kredyty Netlify. Paczka 24.12 tylko jeśli nagrania będą wcześniej, inaczej styczeń. Uzupełnienie 13.12.2026 (Janek: nagrania przygotuje Kropka, na start publiczny): (a) WYŁĄCZNIE dane fikcyjne, nie telefon Janka z prawdziwymi wynikami; Claude może przygotować demonstracyjną kopię JSON (te same dane co zrzuty CI) do wczytania na zapasowym telefonie lub emulatorze; (b) nagrywać na 1.13.0, a jeśli wyjdzie 1.13.1 z „Dodaj kolejny wynik” w nagłówku parametru, scenę z parametrem nagrać po niej; (c) koszt: transfer 20 kredytów/GB (Free 300/mies. łącznie z wdrożeniami 15/szt.), np. 3 klipy po 1,5 MB wczytane przez 1000 osób = ok. 4,5 GB = ok. 90 kredytów; dlatego: plakat (zrzut) + odtwarzanie po stuknięciu, preload=none, MP4 H.264 bez dźwięku 720 px wysokości lub mniej, cel ok. 0,5–1 MB na klip; (d) dostarczenie: surowe nagrania ekranu (MP4) do Claude, Claude przycina, kompresuje i osadza (PL/EN wspólne, napisy w HTML); (e) termin: gotowe do ok. 20.12, żeby weszły w jedno wdrożenie 24.12; później = osobne wdrożenie (15 kredytów).
- [ ] Później: przewodnik „krok po kroku” albo deck prezentacji.

Zlecone 12.12.2026 (do paczki, po „rób”):
- [x] FAQ PL/EN: „Dlaczego przypomnienia nie przychodzą?” Kroki dla Xiaomi/Redmi/POCO (Autostart dla Vitalio, oszczędzanie baterii: Bez ograniczeń) i ogólnie dla innych producentów (wyłączenie optymalizacji baterii dla aplikacji); wzmianka o porach przypomnień i ciszy nocnej z 1.13.0.

Nawigacja mobilna „Minimal Line + ScrollSpy” (propozycja Kropki 12.12.2026, koncepcja zatwierdzona przez Janka 12.12.2026; do paczki 24.12 po „rób”):
- [x] Mobile (≤760 px): bez hamburgera. Wiersz 1: logo (bez zmian), PL/EN, motyw, kompaktowy „Pobierz” (Primary). Wiersz 2: poziomo przewijane linki rzeczywistych sekcji (Wygląd, Funkcje, Prywatność, Konkrety, Pobierz, FAQ, Opinie, Wersje), aktywna podkreślona linią Pulse Red z zaokrąglonymi końcami, animacja 200–250 ms, zanikanie przy krawędzi, aktywny link przewijany do widoku; scrollspy już jest (data-sec), płynne przewijanie z prefers-reduced-motion.
- [x] Przyklejony nagłówek: przy przewijaniu w dół chowa się wiersz 1, wiersz linków zostaje (jak dolny pasek w aplikacji), przy przewijaniu w górę wiersz 1 wraca; scroll-margin-top sekcji pod nową wysokość. Wysokość wiersza linków 44–48 px, cele dotyku min. 44 px.
- [x] „Pobierz” w nagłówku zastępuje pływający przycisk „Pobierz” na mobile (bez dwóch tych samych przycisków naraz).
- [x] Desktop bez zmian. Sprawdzić 320, 360, 390 px, jasny i ciemny motyw, kontrast, nawigację klawiaturą i czytnik ekranu (aria-current na aktywnym linku).

Po wydaniu 1.13.0 (zauważone 12.12.2026):
- [x] Odświeżyć zrzuty aplikacji na stronie (hero i galeria): obecne są z wcześniejszych wersji (karta VO₂max w Aktywności, „9 filarów” w menu); zrzuty z testów Roborazzi 1.13.0, warianty 240/360/540 webp. Zrobione 13.12.2026 (1.13.0): przeglad, przeglad-ciemny, wyniki, parametr, aktywnosc, raport-pdf, ustawienia z CI 1.13.0; pozostałe zrzuty były już zgodne. Lista funkcji: VO₂max w Wynikach, Kartoteka w kartach, przypomnienia o stałych porach, status wizyt stomatologicznych (PL/EN).
- [x] Pasek sekcji, punkt w „Wszystkie funkcje szczegółowo” (Start i personalizacja, PL/EN), 12.12.2026.
- [x] Pasek sekcji: zrzut Przeglądu z paskiem w hero/galerii po wydaniu 1.13.0 (zrzuty z CI: 45_pasek_sekcji_*, 10_overview); changelog 1.13.0 przychodzi z wydania. Zrobione 13.12.2026 (1.13.0): przeglad, przeglad-ciemny, wyniki, parametr, aktywnosc, raport-pdf, ustawienia z CI 1.13.0; pozostałe zrzuty były już zgodne. Lista funkcji: VO₂max w Wynikach, Kartoteka w kartach, przypomnienia o stałych porach, status wizyt stomatologicznych (PL/EN).

Zgłoszone 12.12.2026 (czeka na „rób”):
- [x] Zdanie Janka (wybór Janka 12.12.2026, ze „świadomie”): „Twoje dane nie opuszczają telefonu, chyba że świadomie zrobisz kopię albo coś udostępnisz.” EN: „Your data never leaves your phone, unless you choose to back it up or share it.” Wyróżnione pogrubieniem (strong) w PL i EN. Miejsce: sekcja Prywatność, pierwsze zdanie podtytułu (`p_sub`), przed „Vitalio nie ma serwera ani konta…”. Zamiast hasła „Wyciek danych? Niemożliwy!” (odrzucone: obietnica bezwzględna, ryzyko zarzutu wprowadzania w błąd). Zrobione 15.12.2026 na `staging`.
- [x] (Janek 12.12.2026) Sekcja Opinie w trybie „Od twórcy”: ukryć dopisek „Publikujemy wyłącznie prawdziwe opinie, za zgodą ich autorów.” / „We only publish genuine reviews…” (r_genuine pod kartami), dopóki w reviews.json jest tylko wpis twórcy; wraca automatycznie razem z „Co mówią użytkownicy” przy pierwszej prawdziwej opinii. Zasada sama zostaje (reviews.json, DECISIONS). Uwaga Claude: ten sam tekst jest też w stanie pustym (r_empty) i przy formularzu (rf_note: „Czytamy opinie przed publikacją…”); tam zostaje, bo dotyczy przyszłych opinii. Zrobione 15.12.2026 na `staging`.
- [x] (Janek 12.12.2026) FAQ: pytanie „Czy ta strona mnie śledzi?” / „Does this website track me?” na sam koniec listy FAQ (PL i EN). Dziś jest drugie z 13 (zaraz po „Dlaczego Vitalio nie ma w Sklepie Play?”); pytania o aplikację mają pierwszeństwo. Sprawdzić filtr ANALYTICS_FAQ (pytanie znika, gdy Umami wyłączone) i dane strukturalne FAQPage (kolejność taka sama). Zrobione 15.12.2026 na `staging`.
- [x] (Janek 13.12.2026, test czystej instalacji na Redmi 5) Instalacja, krok 3: nazwać wprost zgodę na instalację z nieznanych źródeł z wyjaśnieniem. PL: tytuł „Zezwól na instalację z nieznanych źródeł”, opis zaczyna się od „(tzn. spoza sklepu Google Play)”; EN: „Allow installs from unknown sources” + „(that is, from outside the Google Play Store)”. To samo w krótkim przewodniku z makietami (krok „Zgoda na źródło” / „Allow the source”). Makiet okien systemowych (m2, m3) nie zmieniać: odwzorowują teksty Androida. Uwaga Claude: na starszych Xiaomi (MIUI) przełącznik nazywa się „Nieznane źródła”, warto dopisać to w nawiasie przy kroku. Zrobione 15.12.2026 na `staging`.
- [x] (Janek 13.12.2026, PILNE na 24.12) Przekierowanie `/polec` → `/?utm_source=aplikacja&utm_medium=polec` (301) dla krótkiego linku w poleceniu z aplikacji 1.13.1. Musi być na produkcji 24.12, zanim ktoś wyśle polecenie z nowej wersji. Zrobione 15.12.2026 na `staging`. Zmiana 15.12.2026: zamiast przekierowania 301 strona główna pod adresem `/polec` (200), żeby WhatsApp i inne komunikatory pokazywały podgląd z obrazkiem.
- [x] (Janek 15.12.2026) FAQ „Czy instalacja z pliku APK jest bezpieczna?”: zdanie o rejestracji w weryfikacji deweloperów Androida (PL/EN). Zrobione 15.12.2026 na `staging`, na produkcję 24.12.
- [ ] (Janek 16.12.2026) Klip `wynik-wykres.mp4` (TSH): podmienić dopiero na nagranie Kropki z 1.13.2 (przycisk „Dodaj kolejny wynik” pod wykresem), nie po każdym wydaniu. Prośba do Kropki: nowy wynik z datą o kilka miesięcy później (punkt wyraźnie odstaje), po zapisie krótkie przewinięcie do Historii. Klip z 1.13.1 (16.12) odrzucony: stary układ nagłówka, punkt zlewa się z poprzednim. Przy podmianie nowy plakat `wynik-wykres-360/540.webp`.
- [x] (Janek 17.12.2026) Ścieżki do ustawień w formacie „Ustawienia > Grupa > Pozycja” (kopia zapasowa, przeniesienie na nowy telefon, aktualizacje, powiadomienia, ustawienia telefonu), PL/EN. Zrobione 17.12.2026 na `staging`.

## Finalne korekty LP przed premierą (spec Janka/Kropki 19.12.2026; ZROBIONE 19.12.2026 na staging, produkcja 24.12)
Bez redesignu: identyfikacja, układ, typografia, kolory i zrzuty bez zmian. Pozostałe sekcje bez zmian.
- [x] Hero: H1 i lead bez zmian. Zalety przenieść NAD przyciski: „Bez internetu” (wifi-off), „Bez konta” (user-round), „Bez chmury” (cloud-off); EN „No internet required”, „No account”, „No cloud”. Ikony w kolorze marki, tekst medium, bez kafelków. Oba CTA bez zmian. Pod CTA dwie linie: „Android 8.0+ · APK 3,7 MB · Bezpłatnie” oraz ikona GitHub „Oficjalne wydanie z GitHuba · Jak zainstalować?” (wartości dynamiczne). Trzy telefony bez zmian, ta sama kolejność na mobile, bez zwiększania wysokości hero.
- [x] Disclaimer: neutralny jasnoszary blok, ikona info zamiast triangle-alert, treść bez zmian (także w ciemnym motywie).
- [x] Spójność: „Bez internetu. Bez konta. Bez chmury.” w obrazach OG (PL/EN, 1200×630; hasło już jest jako „Bez internetu · bez konta · bez chmury”, ale zrzut telefonu jest stary: menu z „9 filarów” zamiast 7, zakładka „Zęby”; podmienić na zrzut z 1.13.x) i materiałach promocyjnych. Wyjaśnić (FAQ/Prywatność): „bez chmury” = Vitalio nie ma własnej synchronizacji ani serwera; kopie i eksport robisz sam, także do wybranego przez siebie folderu lub usługi.
- [x] Bezpieczeństwo: doprecyzować „Bez blokady ekranu w telefonie Vitalio się nie otworzy” → dotyczy tylko włączonej ochrony dostępu w Vitalio (PL/EN).
- [x] Testy: szerokości 320/360/390/430 px, desktop, motyw ciemny, PL/EN, brak poziomego przewijania, kontrast WCAG; link APK, wersja, rozmiar i SHA-256 (dynamiczne).
- [x] (Janek 19.12.2026, po analizie prawnej) Polityka prywatności: sekcja „Kto odpowiada i kontakt” (dev-jq, vitalio.unguarded078@passinbox.com, prośba o niewysyłanie prawdziwych wyników), „Dane zdrowotne nie są przekazywane wydawcy” zamiast „nie zbiera żadnych danych”, sekcja „Podstawy i Twoje prawa” (art. 6 RODO, prawa, UODO), data 19.12.2026. PL/EN, staging.
- [x] (20.12.2026: podmienione z CI 1.13.2: przeglad, przeglad-ciemny, wyniki, parametr, na-co-patrzymy, leki, terminy, ustawienia, aktywnosc + OG ?v=3; zostaje „0 poza optimum” na Przeglądzie i ucięty filtr „Poza optimum” w Wynikach do czasu 1.13.3 po 01.01) (Janek 19.12.2026, po analizie prawnej) Zrzuty bez „optimum”: obecne zrzuty galerii, hero i OG mają „W optimum / Poza optimum / Twój zakres optymalny” (przeglad, przeglad-ciemny, wyniki, parametr, na-co-patrzymy), stare menu „9 filarów” (na-co-patrzymy, leki, terminy) i starą nazwę „Zakresy i wskaźniki” (ustawienia). Po CI 1.13.2 (20.12) podmienić wszystkie z nowych zrzutów (tryb normy laboratoryjnej) i obraz OG. Klipy `przeglad`, `wynik-wykres` i `raport-pdf` (optimum, wskaźniki wyliczane) do ponownego nagrania przez Kropkę na 1.13.2 z bazą demo z 19.12; jeśli nie zdążą przed 24.12, ukryć je na stronie.
- [x] (Janek 19.12.2026) Usunięte deklaracje „nie jest wyrobem medycznym” / „not a medical device” (FAQ i stopka, PL/EN) do czasu rozstrzygnięcia kwalifikacji MDR (analiza prawna). Zamiast: „Nie stawia diagnoz, nie dobiera leczenia i nie zastępuje porady lekarza”. Staging.
- [x] (Janek 19.12.2026) „O projekcie”: geneza nazwy Vitalio = vital + I/O (input/output), PL/EN. Staging.
- [ ] (24.12.2026) Na produkcji ukryte klipy `przeglad`, `wynik-wykres`, `raport-pdf` (optimum z 1.13.0) przez `VIDEOS_HIDDEN` w build.py; po nowych nagraniach Kropki podmienić pliki i plakaty, wyczyścić `VIDEOS_HIDDEN`.
- [x] 24.12.2026: publikacja staging → main (produkcja, 1 z 4 publikacji w okresie 24.12–23.01): 1.13.2, korekty LP, polityka prywatności, /polec, zrzuty bez optimum, 4 klipy.
- [ ] (1.14.0) Po wydaniu 1.14.0: w polityce i FAQ dopisać „Usuń wszystkie dane” (Ustawienia > Bezpieczeństwo i dane) obok odinstalowania; zrzuty z nowym nagłówkiem ekranów szczegółów.

Zlecone 25.12.2026 (Google Search Console i SEO):
- [x] Plik weryfikacji `google21a9660ee719d7c2.html` w katalogu głównym (src/, kopiowany przez build bez zmian).
- [x] Tytuł i opis pod frazy wyszukiwania (wyniki badań, leki, wizyty; opis do 150 znaków), PL i EN.
- [x] Dane strukturalne: `keywords` w MobileApplication, `sameAs` (GitHub) w Organization.
- [ ] Po publikacji na main: zweryfikować właściwość w Search Console, dodać sitemap.xml, poprosić o zindeksowanie / i /en/.

Umami: zero wizyt na produkcji (26.12.2026):
- [x] CSP connect-src: wildcard `*.umami.is` i `*.umami.dev` (region EU może wysyłać na inną subdomenę). Na `staging`, test.
- [x] Test na stagingu 26.12.2026 udany (wizyta zliczona), przyczyną była CSP. Staging znów wyłączony z UMAMI_DOMAIN.
- [x] Opublikowane na main 26.12.2026 (3. publikacja w okresie 24.12–23.01).

Pobrania APK, punkt startowy (Janek 26.12.2026): liczymy od 26.12.2026 10:27, tylko najnowsze wydanie.
- Start: v1.13.2 = 10 pobrań (GitHub Releases, `download_count` pliku APK). Wzrost ponad 10 = efekt pierwszego posta (grupa FB o niepłodności, 26.12.2026).
- Przy następnym wydaniu punkt startowy przechodzi na nową wersję (start 0).

Pobieranie z przeglądarki Facebooka (Janek 26.12.2026, czeka na „rób”):
- [ ] W przeglądarce w aplikacji Facebooka / Messengera / Instagrama (UA: FBAN, FBAV, FB_IAB, Instagram) „Pobierz APK” pokazuje systemowe okienko „Opuszczasz aplikację… Czy chcesz kontynuować?”; część osób wybiera „Wstecz” (26.12: 3 kliknięcia pobierz-apk, +1 pobranie). Pomysł: tylko w tych przeglądarkach krótka notka przy przyciskach pobierania „Facebook zapyta o otwarcie innej aplikacji: wybierz Kontynuuj, wtedy ruszy pobieranie. Możesz też otworzyć stronę w Chrome (⋮ > Otwórz w przeglądarce).” PL i EN, bez zmian dla zwykłych przeglądarek. Zdarzenie Umami z wykryciem przeglądarki FB (opcjonalnie).
- [x] Zrobione 26.12.2026 (Janek: „Zrób to”): notki env-note w hero i w sekcji Pobierz (Facebook/Messenger/Instagram oraz iPhone/iPad, PL i EN), Umami: `srodowisko` (android, facebook, ios, komputer) przy kliknięciach. Publikacja na main.
- [x] Zrobione 26.12.2026 (Janek: „Zrób i przy okazji wdrożymy”): zdanie o ostrzeżeniu Androida pod przyciskami pobierania (ukryte na iPhonie); na iPhonie link „Czekasz na wersję na iPhone'a? Daj znać” (mailto, zdarzenie Umami `iphone-zainteresowanie`) i to samo zdanie w FAQ. Publikacja na main (5. z 8).
- [ ] Kod QR dla komputerów (dane 27.12.2026: 10 z 49 odwiedzających na Windows/macOS, ok. 20%; Janek: OK co do zasady): tylko na komputerach notka przy pobieraniu „Vitalio jest na Androida. Zeskanuj kod aparatem telefonu” + QR do https://vitalio-app.com/?z=qr#pobierz (SVG generowany przy budowaniu, bez zewnętrznych serwisów; zdarzenie/parametr w Umami). Do najbliższej paczki strony (np. z 1.14.0), nie osobna publikacja.

Kredyty Netlify (26.12.2026, 11:58): zostało 103 z 300 (zużyte 197; Vitalio 5 publikacji = 75, reszta: inne projekty zespołu i ruch). Do 23.01 publikacje strony Vitalio tylko pilne, rezerwa min. 60 kredytów. Do rozważenia: przeniesienie Pachnę/portfolio lub Vitalio na Cloudflare Pages / GitHub Pages (bez limitu kredytów).

Wynik w Google (26.12.2026, Janek): strona zaindeksowana, ale bez favicony (szara kula) i z nazwą „Netlify” zamiast „Vitalio”; Przegląd od AI myli z inną aplikacją „Vitalio” (com.critetiontech.ctvitalio, telemedycyna, APKPure).
- Favicona i dane WebSite są poprawne (favicon.ico 48 px, icon-192, WebSite name „Vitalio”); Google pobiera faviconę i nazwę witryny z opóźnieniem (dni do kilku tygodni). Nic pilnego.
- [ ] Przy najbliższej publikacji (paczka z 1.14.0): `alternateName` w WebSite/Organization (np. „Vitalio Android”, „Vitalio: Twoje osobiste centrum zdrowia”), w MobileApplication `author`/`publisher` dev-jq; nie osobna publikacja.
- [ ] Domena: `vitalio-app.com` kupiona 27.12.2026 (Cloudflare), DNS: CNAME @ apex-loadbalancer.netlify.com i www vitalio-android.netlify.app (DNS only), w Netlify primary. Na staging: SITE, UMAMI_DOMAIN, README. Po HTTPS: publikacja, Search Console (właściwość https://vitalio-app.com/, ten sam plik weryfikacji), w Umami zmienić domenę witryny, kontakt@ po Email Routing (polityka strony i PRIVACY_APP), w aplikacji UPDATES_URL w 1.14.0. Po decyzji: zakup (np. Cloudflare Registrar / Porkbun, ok. 11–15 USD/rok), Netlify: domena główna + HTTPS (darmowe), stary adres *.netlify.app przekierowuje 301 automatycznie; zmienić SITE w build.py (canonical, sitemap, OG, hreflang), UMAMI_DOMAIN, Search Console (nowa właściwość domeny przez DNS), w aplikacji BuildConfig.UPDATES_URL w kolejnym wydaniu; opcjonalnie darmowe przekierowanie poczty (np. kontakt@vitalio-app.com przez Cloudflare Email Routing) zamiast passinbox w polityce.
- [ ] Do decyzji Janka: własna domena (np. vitalio.pl / vitalio.app, jeśli wolna; ok. 50–100 zł/rok) usuwa „Netlify” z wyniku i odróżnia od innej aplikacji Vitalio.

Strona przy wydaniu 1.14.0 (przygotowane w aplikacji 26.12.2026):
- [ ] Lista funkcji: usunąć „Import i eksport CSV (Excel, Arkusze Google)” (PL/EN); ewentualnie „import tabeli przez czat AI”.
- [ ] Polityka: „Usuń wszystkie dane” w aplikacji (zamiast tylko „usunięcie aplikacji”), wzmianka o polityce dostępnej w aplikacji offline, prośba o kawę bez przekazywania danych (już jest akapit buycoffee.to); PRIVACY_DATE na dzień wydania. Treść spójna z PRIVACY_APP w aplikacji (ui/settings/PrivacyPolicy.kt).
- [ ] FAQ: jak usunąć dane; zrzuty z nowym nagłówkiem.

iPhone a przycisk „Pobierz” (26.12.2026, dane Umami: 7 z 18 odwiedzających na iOS, 4 kliknęły pobierz-apk; czeka na decyzję Janka):
- [x] (na staging 26.12.2026, czeka na publikację) Na iOS przycisk „Pobierz APK” nie pobiera pliku: pokazuje i podświetla notkę „tylko Android” z linkiem „Daj znać”, zdarzenie Umami `pobierz-ios`. Licznik GitHuba pokaże wtedy prawdziwe pobrania na Androida. Jedna publikacja (sprawdzić kredyty).

- [x] 27.12.2026: kontakt@vitalio-app.com (Cloudflare Email Routing → Gmail, etykieta Ważne/Vitalio) zamiast adresu passinbox w polityce i FAQ; PRIVACY_DATE 2026-12-27. Publikacja na main razem z domeną i przyciskiem iPhone (kredyty przed: 102).
- [x] 27.12.2026: Search Console: właściwość https://vitalio-app.com/ zweryfikowana (plik HTML), sitemap przetworzona (4 strony), prośba o zindeksowanie strony głównej.
- [ ] Janek: filtr Gmail to:kontakt@vitalio-app.com → Ważne/Vitalio, zawsze ważne, nigdy spam.
- [x] 27.12.2026: przekierowanie 301 vitalio-android.netlify.app → vitalio-app.com (publikacja 6/8 w okresie), Zmiana adresu w Search Console przyjęta. Kredyty po publikacji ok. 72.

Znaczniki na wykresach jako ważna funkcja (Janek 27.12.2026): na stronie brak wzmianki i zrzutu.
- [ ] Po pierwszym przebiegu CI 1.14.0: zrzut 50_wykres_znaczniki (ferrytyna po starcie żelaza) do galerii, opis w funkcjach Wyników (PL/EN), np. „Znaczniki na wykresie: start leku, zmiana dawki albo diety, żeby widzieć, co wpłynęło na wynik”. Razem z publikacją 1.14.0.

Bariera instalacji APK (Janek 27.12.2026, obserwacja: instalacja u szwagierki: ostrzeżenie o szkodliwym pliku, zgoda na instalację z nieznanego źródła, „Otwórz za pomocą: Instalator pakietów”; „może wielu odstraszyć”):
- [ ] Propozycja 1 (najtańsza): na Androidzie po kliknięciu „Pobierz APK” rozwija się panel „Teraz telefon zapyta o 3 rzeczy, to normalne” z 3 krokami i zrzutami (Chrome: Pobierz mimo to; zgoda na instalację z tego źródła; Instaluj / Play Protect). Zrzuty od Janka z Xiaomi. Zdarzenie Umami.
  - ZROBIONE na staging 27.12.2026 (propozycja Claude zaakceptowana: pobieranie od razu + okno raz, tylko Android; podgląd: ?pomoc-instalacji; zdarzenia instalacja-rozumiem, instalacja-wiecej). Wariant Janka (27.12.2026): klik „Pobierz APK” otwiera okno z wyjaśnieniem ostrzeżenia Chrome i zgody na instalację z tego źródła, plik pobiera się dopiero po „Rozumiem”. Uwaga Claude: dodatkowy klik przed pobraniem obniża konwersję i przeszkadza przy aktualizacji; propozycja: pobieranie rusza od razu, okno z 3 krokami pokazuje się równolegle, tylko na Androidzie i tylko przy pierwszym pobraniu (pamięć przeglądarki). Do decyzji Janka; pomiar w Umami (zdarzenie „rozumiem”).
- [ ] Propozycja 2: film „Instalacja w 30 sekund” w sekcji Instalacja (też do postów).
- [ ] Na później: Samsung Galaxy Store / Huawei AppGallery (bez ostrzeżeń na tych markach); Sklep Play (Janek 26.12.2026: na dziś wykluczony; wrócić przy dalszym wzroście).
- [x] 27.12.2026 (Janek pkt 3: tak): zdarzenie Umami `jak-zainstalowac` (miejsce: hero / sekcja-pobierz) na linkach do instrukcji instalacji; na staging, do najbliższej paczki. Plus przy 1.14.0: w polityce zdanie o dopisku utm „z aplikacji” w linkach z aplikacji (spójnie z PRIVACY_APP).
- [ ] NA STAGING 27.12.2026 (czeka na akceptację UX Kropki, publikacja z 1.14.0): podstrona /start/ „Pierwsze kroki z Vitalio” (PL/EN): 5 krótkich poradników (import z AI, wizyta i przypomnienia, leki i zapas, kopia zapasowa, blokada i karta ratunkowa) ze zrzutami lub filmami Kropki; link z aplikacji (utm medium=samouczek), do linkowania w postach. Publikacja z 1.14.0; dopisać do sitemap.
- [ ] (Janek 27.12.2026; test zrzutu zmieniony na bugfixes, liczby 16 → 28 → 45 ng/ml) Znaczniki na wykresie na stronie: zrzut z witaminą D (D3 2000 j., potem 4000 j., wzrost wyniku w pół roku) zamiast ferrytyny; liczby do ustalenia (szczegóły w PLAN.md aplikacji). Zrzut z CI po 01.01.2027.
- [ ] (Janek 27.12.2026) Samouczek /start/: dwa nowe poradniki. (a) ZROBIONE na staging 27.12.2026: Ręczne dodanie wyniku w popularnej grupie, np. cholesterol i trójglicerydy (Wyniki > Dodaj, wybór parametru, wartość, data); zrzut 03_add_result z CI. (b) Badanie opisowe, np. USG klatki piersiowej: ZALEŻY od funkcji „badania opisowe w każdej grupie Wyników” (PLAN.md aplikacji, kolejka od 10.12.2026), dziś badania opisowe są tylko w Płodności. Poradnik dopiero po wdrożeniu tej funkcji.
- [ ] Samouczek: poradnik „Badanie opisowe” jest na staging bez zrzutu; po pierwszym CI (po 01.01.2027) dodać zrzut 51_badanie_opisowe (Płodność, profil kobiecy). Gdy wejdą badania opisowe we wszystkich grupach, przepisać poradnik na USG w Wynikach.
- [x] ZROBIONE na staging 28.12.2026 (21 poradników w 5 grupach, wyszukiwarka na żywo, zdarzenie Umami samouczek-szukaj z frazą). Samouczek /start/: kolejne poradniki. (a) Parametr spoza listy: Wyniki > Dodaj wyniki > „Dodaj własny parametr” (na dole formularza; nazwa, jednostka, grupa, zakres). (b) Kolejność: sekcje Przeglądu w Ustawienia > Ekran główny; zakładki dolnego menu i pozycje „Więcej” w Ustawienia > Moduły i nawigacja (przeciąganie za kropki). (c) Edycja Kartoteki (ołówek) i karty ratunkowej (Kartoteka > Karta ratunkowa: pola, język kodu, potwierdzenie, widżet/tapeta). (d) Zmiana ustawień z kreatora: Profil i kartoteka (imię, płeć, rok urodzenia), Moduły i nawigacja (płodność i inne), Ekran główny; sprawdzić przy realizacji, czy da się ponownie przejść kreator (podgląd „onboarding-preview”). Zrzuty: istniejące z CI albo nowe po 01.01.2027. Uwaga: przy 11 poradnikach rozważyć podział na „Na start” i „Dopasuj aplikację”.
- [ ] ZROBIONE na staging 27.12.2026 (profil FB: facebook.com/myVitalioApp, stopka i sameAs). FAQ: „Czy mogę dodać wyniki innej osoby, np. dziecka?” Odpowiedź: jeszcze nie, profile rodzinne są w planach; śledź aktualizacje na stronie lub na profilu Vitalio na Facebooku. Potrzebny adres profilu FB (strona nie ma go jeszcze nigdzie); przy okazji dodać go do stopki i do sameAs w danych strukturalnych. PL i EN.
- [ ] Samouczek: po CI (po 01.01.2027) dodać zrzuty do poradników bez obrazka (znaczniki: 50_wykres_znaczniki, opisowe: 51_badanie_opisowe; instalacja: zrzuty ekranów z telefonu Janka).
- [ ] Samouczek: zrzuty z CI po 01.01.2027 także dla nowych poradników bez obrazka (przygotowanie do wizyty, raport pomiarów, poprawianie wyników, import i błędy, kopie automatyczne, przywracanie); sprawdzić, czy zrzut „blokada” pokazuje ekran blokady aplikacji.
- [ ] Obraz podglądu samouczka (og-start.png, og-start-en.png) jest na staging; publikacja razem z paczką 1.14.0 (decyzja Janka 28.12.2026). Skrypt: tools/og/make_og_start.py (zrzuty z Playwright, fonty Inter z woff2 przez fontTools).
- [ ] ZROBIONE na staging 28.12.2026 (projekt UX Kropki), publikacja z 1.14.0. Kanały aktualizacji na stronie: blok „Bądź na bieżąco” w sekcji Wersje (przyciski Kanał WhatsApp i Facebook; kod QR kanału WhatsApp tylko na komputerze, generowany z linku jako SVG), stopka, odpowiedź FAQ o aktualizacjach. Kanał: https://whatsapp.com/channel/0029Vb9Q6juCXC3BGKDKEu0m. Publikacja z 1.14.0.
- [ ] ZROBIONE na staging 28.12.2026 (zgoda Janka), publikacja z 1.14.0. W sekcji Pobierz krótka linia „Masz już Vitalio? Bądź na bieżąco: Kanał WhatsApp · Facebook” (link do bloku kanałów). Użytkownicy 1.13.2 trafiają na stronę z przypomnienia o aktualizacji (co 90 dni) i z Ustawień; blok w Wersjach jest dla nich za nisko.

- [x] 29.12.2026: kotwica wpisu wersji (#v1-14-0) rozwija `<details>` (link z paska „Zaktualizowano” w aplikacji 1.14.0). Publikacja razem z 1.14.0.
- [x] 29.12.2026: polityka prywatności: linki z aplikacji mają numer wersji (utm_campaign), publikacja z 1.14.0.
- [x] 29.12.2026: przekierowanie ze starego adresu dopisuje utm_source=stary-adres (aplikacje do 1.13.2 i stare linki). Po publikacji sprawdzić: curl -sI https://vitalio-android.netlify.app/ pokazuje Location z ?utm_source=stary-adres. Publikacja z 1.14.0.

## Codzienny licznik pobrań APK (Janek 29.12.2026; ZROBIONE: workflow download-stats na main, wyniki na gałęzi `stats`, stats/README.md)
- Workflow `schedule` (raz dziennie, np. 06:17 UTC) w tym publicznym repo: minuty Actions za darmo, nie dotyka limitu repo aplikacji.
- Odczyt `download_count` wszystkich wydań przez API GitHub, dopisanie wiersza do `stats/downloads.csv` (data, wersja, liczba) i commit z `[skip ci]` na gałąź `stats` (nie na `main`/`staging`, żeby nie zużywać wdrożeń Netlify).
- Podsumowanie (dziennie i suma) czytelne dla Janka; ewentualnie prosty wykres później.
- Uwaga: liczba pobrań liczy też pobrania z sieci i powtórne, to orientacyjny trend, nie liczba użytkowników.
- [x] 30.12.2026: stopka: podtytuł wg języka (PL „Twoje osobiste centrum zdrowia”), e-mail kontaktowy kontakt@vitalio-app.com widoczny w stopce (zdarzenie stopka-email). Publikacja z 1.14.0.
- [x] 30.12.2026: telefon: zalety i „Pobierz” w banerze przyklejone do dołu ekranu po otwarciu (position: sticky), po przewinięciu wracają na swoje miejsce; desktop bez zmian. Publikacja z 1.14.0.
- [x] 30.12.2026: etykieta „Za darmo” / „Free” (zielona, styl sukcesu) w przycisku pobierania w banerze; na telefonie na krawędzi przycisku. Publikacja z 1.14.0.
- [x] 30.12.2026: strona zapowiedzi /profil-rodzinny/ i /en/family-profile/ (noindex, blok kanałów); otwiera ją „Chcę profil rodzinny” w aplikacji 1.14.0. W Umami: wejścia z utm_medium=profil-rodzinny = liczba chętnych. Publikacja z 1.14.0 (musi być na produkcji razem z aplikacją).
- [x] 30.12.2026: zdarzenie Umami `wesprzyj` na przycisku „Postaw kawę” (cel w Umami do ustawienia przez Janka). Publikacja z 1.14.0.

## Po publikacji 1.14.0: przypomnieć Jankowi o celach Umami (prośba Janka 30.12.2026)
- Ma już: Pobranie APK (`pobierz-apk`), Pobierz z nagłówka (`naglowek-pobierz`), Przeczytał pomoc instalacji (`instalacja-rozumiem`).
- Dodać: Doczytał do końca (`koniec-strony`); raport sekcji: zdarzenie `przewiniecie`, właściwość `sekcja`; Kanały (`kanal`), Postaw kawę na stronie (`wesprzyj`) i w aplikacji (`kawa`, miejsce w szczegółach; też UTM utm_medium=kawa), Profil rodzinny (obejrzana strona `/profil-rodzinny/`), Zainteresowanie iPhone (`iphone-zainteresowanie`, gdy pojawi się na liście), lejek instalacji: `pobierz-apk` → `instalacja-okno` → `instalacja-rozumiem` (plus osobno `instalacja-wiecej`, `instalacja-zamknij`).
- Stan 30.12 (7 dni): 127 odwiedzających, pobierz-apk 16 (13%), nagłówek 11 (9%), rozumiem 2 (2%); GitHub ok. 49 pobrań w tym czasie, czyli Umami widzi ok. 1/3 (blokery, przeglądarka Facebooka).
- [x] 31.12.2026: strona /kawa/ (noindex) dla „Postaw kawę” z aplikacji 1.14.0: Umami liczy (UTM + zdarzenie `kawa`), przekierowanie na buycoffee.to; polityka prywatności PL/EN. Publikacja z 1.14.0 (konieczna razem z aplikacją).
- [x] 31.12.2026: pomiar przewijania strony głównej (`przewiniecie` + `sekcja`, `koniec-strony`), polityka PL/EN. Ostatni dodany pomiar (decyzja Janka); po wydaniu 2–3 tygodnie zbieramy dane, potem wnioski dla strony.
- [x] 31.12.2026: desktop: „Pobierz” w przyklejonym pasku po przewinięciu banera, ukryty w sekcji Pobierz (zdarzenie pobierz-apk, miejsce=pasek). Publikacja z 1.14.0.
- [x] 31.12.2026: przeglądarki z navigator.webdriver (roboty) wyłączone z Umami (umami.disabled w theme-init). Publikacja z 1.14.0.

## Kolejka: krótkie linki z oznaczeniem źródła (pomysł 01.01.2027, do najbliższej publikacji strony)
- `vitalio-app.com/wa` i `/fb` w `_redirects` (302) na `/?utm_source=whatsapp&utm_medium=kanal` i `/?utm_source=facebook&utm_medium=post`: czytelny adres w postach, a Umami zna źródło. Janek: WhatsApp na razie z pełnym linkiem UTM, Facebook z czystym.

## Kolejka: informacja o języku aplikacji na stronie EN (Claude 01.01.2027, do najbliższej publikacji)
- Dziś „The interface is currently in Polish.” jest tylko w jednej odpowiedzi. Dodać krótką notkę przy przycisku pobierania na /en/ (np. „App interface in Polish. English version planned.”), żeby osoba z zagranicy nie była zaskoczona po instalacji.

## ZROBIONE na staging 01.01.2027 (Janek: „zróbmy”): ostrzeżenie o nieaktualnej wersji dla wejść z aplikacji (do najbliższej publikacji; zdarzenia Umami `stara-wersja` {wersja} i `stara-wersja-pobierz`)
- W app.js: gdy `utm_source=aplikacja`, porównać `utm_campaign` (wersja, od 1.14.0) z najnowszą wersją znaną stronie (releases.json przy buildzie). Brak `utm_campaign` przy `utm_source=aplikacja` = wersja sprzed 1.14.0, czyli też nieaktualna.
- Komunikat nad treścią (PL/EN): „Wygląda na to, że masz Vitalio X. Dostępna jest wersja Y.” + przycisk pobierania i zdanie, że aktualizacja zachowuje dane (instalacja na starą wersję). Zamykany; bez komunikatu, gdy wersja równa lub nowsza (np. ze stagingu). Nie na /kawa/.
- Wszystko w przeglądarce, nic nie jest wysyłane poza ewentualnym zdarzeniem Umami `stara-wersja` {wersja}; jedno zdanie w polityce prywatności, jeśli dodamy zdarzenie. Test na stagingu z parametrami.

## Kolejka: rekord DMARC dla vitalio-app.com (Claude 02.01.2027, niepilne)
- Zalecenie Cloudflare DNS: rekord TXT `_dmarc` (np. `v=DMARC1; p=quarantine; rua=...`), utrudnia podszywanie się pod kontakt@vitalio-app.com. Poczta przez Cloudflare Email Routing (SPF i DKIM już są). Do zrobienia przez Janka w panelu DNS.

## Przypomnienie: token Cloudflare `vitalio-pages` wygasa 02.01.2028
- Przed tą datą nowy token (Cloudflare Pages: Edit) i podmiana sekretu `CLOUDFLARE_API_TOKEN` w repo; inaczej wdrożenia strony zatrzymają się z błędem.

## Do przemyślenia: portfolio i Pachnę na Cloudflare Pages (Claude 02.01.2027)
- Po migracji Vitalio kredyty Netlify (17 do 24.01) zostały tylko dla portfolio i Pachnę. Przeniesienie ich tą samą drogą (workflow z wrangler, domena w Cloudflare) usunęłoby temat kredytów w całości. Decyzja Janka; portfolio dostanie link do vitalio-app.com z utm_source=portfolio przy wdrożeniu po 24.01 (zlecone w osobnym czacie).
