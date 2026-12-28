"""Treść samouczka /start/ i /en/start/ (27–28.12.2026, Janek).

Każdy poradnik: (id kotwicy, tytuł, zrzut z assets/img/shots albo None, kroki (HTML), wskazówka (HTML), słowa kluczowe do wyszukiwarki).
Nazwy przycisków i ścieżki muszą zgadzać się z etykietami w aplikacji (sprawdzone w kodzie 28.12.2026).
Aplikacja jest tylko po polsku, więc w wersji angielskiej polskie nazwy przycisków stoją w nawiasach.
Bez długich myślników.
"""

TUTORIAL_DATE = "2026-12-28"

# Ikona kategorii (Lucide z src/icons) i poradniki z ostrzeżeniem (bursztyn) zamiast neutralnej wskazówki (UX Kropki 28.12.2026).
GROUP_ICONS = {"na-start": "rocket", "getting-started": "rocket", "telefon": "smartphone", "phone": "smartphone",
               "wyniki": "chart-line", "results": "chart-line", "dopasuj": "sliders-horizontal", "customise": "sliders-horizontal",
               "dane": "shield-check", "data": "shield-check", "codzienne": "heart-pulse", "daily": "heart-pulse"}
WARN_IDS = {"usuwanie", "delete", "aktualizacja", "update", "poprawianie", "edit-results"}

# Czaty AI, które przyjmują zdjęcie (darmowe wersje), do poradnika o imporcie (Janek 28.12.2026). Linki z rel="nofollow".
# Kolejność: najpopularniejsze w Polsce najpierw; tylko 5 najbardziej znanych (Janek 28.12.2026). Nie polecamy żadnego: wybór należy do użytkownika.
AI_CHATS = [
    ("ChatGPT", "https://chatgpt.com/"), ("Google Gemini", "https://gemini.google.com/"), ("Claude", "https://claude.ai/"),
    ("Microsoft Copilot", "https://copilot.microsoft.com/"), ("Perplexity", "https://www.perplexity.ai/"),
]
AI_CHATS_LABEL = {"pl": "Czaty AI, które przyjmują zdjęcia (otwierają się w nowej karcie):",
                  "en": "AI chats that accept photos (open in a new tab):"}
AI_CHATS_NOTE = {"pl": "Vitalio nie jest powiązane z żadnym z nich. Każdy czat ma własne zasady prywatności: przed wysłaniem zdjęcia zakryj dane osobowe.",
                 "en": "Vitalio is not affiliated with any of them. Each chat has its own privacy rules: cover personal data before sending a photo."}

TUTORIAL = {
    "pl": {
        "path": "/start/", "title": "Samouczek Vitalio: poradniki krok po kroku", "h1": "Samouczek Vitalio",
        "desc": "Poradniki Vitalio krok po kroku: instalacja i aktualizacja, import wyników ze zdjęcia przez czat AI, wizyty i leki z przypomnieniami, normy i wykresy, raport PDF, kopia zapasowa i nowy telefon.",
        "lead": "Krótkie instrukcje krok po kroku, każda na minutę lub dwie.",
        "nav": [("/", "Strona główna"), ("/start/", "Samouczek"), ("/#faq", "FAQ")], "crumb": "Samouczek", "steps_label": "Kroki", "dl_q": "Nie masz jeszcze Vitalio?", "dl": "Pobierz aplikację", "back": "Wróć na stronę główną",
        "search_label": "Szukaj w samouczku", "search_ph": "Szukaj, np. kopia, normy",
        "found": "Pasujące poradniki: {n}", "clear": "Wyczyść wyszukiwanie", "toc": "Spis poradników", "all": "Wszystkie poradniki", "warn": "Uwaga", "none": "Nic nie pasuje. Spróbuj innego słowa albo napisz do nas:",
        "groups": [
            ("na-start", "Na start", [
                ("import", "Wyniki badań ze zdjęcia przez czat AI", "import-ai", [
                    "Otwórz <strong>Wyniki</strong>, stuknij <strong>Dodaj wyniki</strong> i wybierz <strong>Dodaj wyniki ze zdjęcia</strong>.",
                    "Zrób zdjęcie wydruku i zakryj na nim dane osobowe (imię i nazwisko, PESEL, kody kreskowe).",
                    "Stuknij <strong>Kopiuj polecenie</strong> i wyślij je razem ze zdjęciem do wybranego czatu AI (np. ChatGPT, Claude, Gemini).",
                    "Skopiuj odpowiedź czatu, wklej ją w Vitalio, sprawdź wartości i zapisz.",
                ], "Vitalio niczego nie wysyła. Zdjęcie trafia tylko do czatu AI, który sam wybierzesz, na zasadach tej usługi. Do Vitalio wklejasz gotowe wyniki.",
                 "import ai chatgpt gemini claude zdjęcie wydruk przepisać pdf"),
                ("reczne", "Wynik wpisany ręcznie, np. cholesterol", "dodaj-wynik", [
                    "Otwórz <strong>Wyniki</strong> i stuknij <strong>Dodaj wyniki</strong>.",
                    "Ustaw <strong>Datę badania</strong> z wydruku.",
                    "Wybierz grupę, np. <strong>Lipidy</strong>, albo wpisz nazwę w <strong>Szukaj parametru</strong>.",
                    "Wpisz tylko te wartości, które masz (np. cholesterol całkowity i trójglicerydy), i stuknij <strong>Zapisz wyniki</strong>.",
                ], "Gdy jednostka na wydruku jest inna, wybierz ją pod nazwą parametru: Vitalio przeliczy wartość sam.",
                 "dodać wynik ręcznie wpisać lipidy cholesterol trójglicerydy jednostka"),
                ("wizyty", "Wizyta lub badanie z przypomnieniem", "terminy", [
                    "Otwórz <strong>Terminy</strong> i stuknij <strong>Nowy termin</strong>.",
                    "Wpisz, co to za wizyta, wybierz datę i godzinę, możesz dodać miejsce i notatkę.",
                    "Zapisz. Przypomnienie przyjdzie dzień wcześniej wieczorem, rano w dniu wizyty i 2 godziny przed nią (gdy podasz godzinę).",
                ], "Jak zebrać pytania i wyniki przed wizytą, opisuje poradnik „Przygotowanie do wizyty u lekarza”.",
                 "termin wizyta lekarz badanie kalendarz przypomnienie terminarz"),
                ("przygotowanie", "Przygotowanie do wizyty u lekarza", None, [
                    "Na <strong>Przeglądzie</strong>, w karcie najbliższego terminu, stuknij <strong>Przygotuj wizytę</strong>. Każdą wizytę otworzysz też w <strong>Terminach</strong>.",
                    "W sekcji <strong>Pytania i sprawy</strong> dopisz, o co chcesz zapytać (<strong>Nowe pytanie do lekarza</strong>).",
                    "Przejrzyj wyniki z tematu wizyty, <strong>Pomiary i objawy do wizyty</strong> oraz <strong>Rozpoznania i ważne informacje</strong>.",
                    "Jeśli lekarz ma zobaczyć pomiary domowe, stuknij <strong>Raport pomiarów PDF</strong>.",
                ], "Wyniki dobierają się według etykiety terminu, np. tarczyca albo kardiolog. Etykiety zmienisz w Ustawienia &gt; Etykiety terminów.",
                 "przygotować wizyta lekarz pytania sprawy wyniki do wizyty rozpoznania"),
                ("leki", "Leki i suplementy z zapasem", "leki", [
                    "Otwórz <strong>Leki</strong> (albo <strong>Suplementy</strong>) i dodaj pozycję z dawką i porą dnia.",
                    "W menu leku wybierz <strong>Śledź zapas</strong> i wpisz, ile masz w domu.",
                    "Vitalio policzy, na ile dni wystarczy, i przypomni o dokupieniu (domyślnie 21 dni przed końcem leku i 7 dni przed końcem suplementu).",
                ], "Progi przypomnień zmienisz w Ustawieniach, w sekcji Przypomnienia.",
                 "lek leki suplement witamina dawka zapas tabletki dokupić"),
                ("blokada", "Blokada aplikacji", "blokada", [
                    "Jeśli telefon nie ma blokady ekranu, najpierw ustaw ją w telefonie (PIN, wzór albo odcisk palca).",
                    "W <strong>Ustawienia &gt; Blokada aplikacji</strong> włącz <strong>Wymagaj odblokowania</strong>.",
                    "Możesz też włączyć <strong>Zablokuj ponownie po wyjściu z aplikacji</strong> i <strong>Chroń ekran</strong> (ukrywa podgląd w ostatnich aplikacjach i blokuje zrzuty ekranu).",
                ], "Gdy odcisk palca nie zadziała, na ekranie blokady stuknij <strong>Użyj PIN-u lub wzoru telefonu</strong>.",
                 "blokada odcisk palca twarz pin wzór odblokować nie mogę odblokować zrzuty ekranu ochrona"),
                ("karta-ratunkowa", "Karta ratunkowa i widget", "karta", [
                    "Uzupełnij grupę krwi, alergie i rozpoznania w <strong>Kartotece</strong> (poradnik „Kartoteka” niżej).",
                    "Z Kartoteki przejdź do <strong>Karty ratunkowej</strong>, wybierz, co ma być widoczne, i ustaw <strong>Język kodu</strong> QR.",
                    "Dodaj kontakt alarmowy: <strong>Telefon</strong> i opcjonalnie <strong>Relacja</strong>, bez imienia i nazwiska. Potem <strong>Potwierdź udostępnienie</strong>.",
                    "Na ekran blokady: <strong>Zapisz tapetę ekranu blokady</strong>. Na ekran główny: <strong>Dodaj widget</strong>.",
                ], "Kartę i kod QR odczyta każdy, kto widzi ekran: wpisuj tylko to, co ma zobaczyć ratownik. Tapeta to zwykły obraz, więc po zmianie danych zapisz nową.",
                 "karta ratunkowa ratownik qr widget widżet tapeta ekran blokady kontakt alarmowy grupa krwi"),
            ]),
            ("codzienne", "Codzienne zdrowie", [
                ("pomiary", "Pomiary domowe: ciśnienie, glukoza, masa ciała", "pomiary", [
                    "Otwórz <strong>Pomiary</strong>. Jeśli ich nie widzisz, włącz moduł w <strong>Ustawienia &gt; Moduły i nawigacja</strong>.",
                    "Przy karcie <strong>Ciśnienie i tętno</strong>, <strong>Glukoza</strong> albo <strong>Masa ciała</strong> stuknij plus, wpisz wartości (przy glukozie także porę, np. <strong>Na czczo</strong>) i <strong>Zapisz</strong>.",
                    "Stuknij kartę, żeby zobaczyć wykres, średnie i historię. Pomiar poprawisz albo usuniesz, stukając go na liście.",
                    "Możesz ustawić <strong>Własny cel</strong>, np. zalecony przez lekarza.",
                ], "Wartość poza celem to informacja do rozmowy z lekarzem, nie rozpoznanie.",
                 "pomiary domowe ciśnienie tętno glukoza cukier masa ciała waga cel"),
                ("objawy", "Dziennik objawów i statystyki", "objawy", [
                    "Otwórz <strong>Objawy</strong> (Dziennik objawów). Jeśli ich nie widzisz, włącz moduł w <strong>Ustawienia &gt; Moduły i nawigacja</strong>.",
                    "Stuknij <strong>Dodaj wpis</strong>, wybierz objaw albo wpisz <strong>Własny objaw</strong>.",
                    "Ustaw <strong>Nasilenie objawu</strong> (1 do 5), datę i początek, zaznacz <strong>Nadal trwa</strong> albo wpisz <strong>Czas trwania</strong>, możesz dodać notatkę.",
                    "Karta <strong>Wpisy</strong> to historia, a <strong>Statystyki</strong> pokazują, jak często i z jakim nasileniem wpisywałeś objawy w wybranym okresie.",
                ], "Dziennik pomaga opisać objawy lekarzowi i nie stawia rozpoznań. W sytuacji zagrożenia życia dzwoń 112.",
                 "objawy dziennik ból głowy nasilenie statystyki wpis"),
                ("raport-pomiarow", "Raport PDF z pomiarów domowych", None, [
                    "W <strong>Pomiarach</strong> stuknij <strong>Raport pomiarów PDF</strong> (albo ikonę raportu w szczegółach wybranej karty).",
                    "Wybierz zakres dat i rodzaje pomiarów. Możesz dołączyć <strong>Notatki do pomiarów</strong>.",
                    "Stuknij <strong>Pokaż podgląd</strong>, potem <strong>Zapisz plik</strong> albo <strong>Udostępnij</strong>.",
                ], "PDF zawiera dane zdrowotne i nie jest szyfrowany. Raport nie jest kopią zapasową.",
                 "raport pdf pomiary ciśnienie glukoza lekarz wydruk"),
            ]),
            ("telefon", "Instalacja i telefon", [
                ("instalacja", "Instalacja Vitalio z pliku", None, [
                    "Na telefonie z Androidem otwórz vitalio-app.com i stuknij <strong>Pobierz</strong>.",
                    "Przeglądarka może ostrzec, że plik może być szkodliwy. Wybierz <strong>Pobierz mimo to</strong>: tak wygląda każdy plik spoza Sklepu Play.",
                    "Otwórz pobrany plik (z powiadomienia albo z folderu Pobrane). Android zapyta o zgodę: stuknij <strong>Ustawienia</strong>, włącz <strong>Zezwalaj z tego źródła</strong> i wróć.",
                    "Stuknij <strong>Zainstaluj</strong>. Jeśli Play Protect zaproponuje skanowanie, wybierz <strong>Skanuj aplikację</strong>, a potem <strong>Zainstaluj</strong>. Gdyby ostrzegł, że aplikacja jest szkodliwa, przerwij instalację i napisz do nas.",
                ], "Na iPhonie Vitalio na razie nie działa. Jeśli otwierasz stronę w aplikacji Facebooka, przy pobieraniu wybierz <strong>Kontynuuj</strong> albo otwórz stronę w Chrome.",
                 "instalacja zainstalować apk pobrać plik ostrzeżenie szkodliwy nieznane źródła play protect"),
                ("aktualizacja", "Aktualizacja bez utraty danych", None, [
                    "Na wszelki wypadek zrób kopię zapasową (poradnik „Kopia zapasowa” niżej).",
                    "Pobierz najnowszą wersję z vitalio-app.com. W aplikacji link jest w <strong>Ustawienia &gt; O aplikacji &gt; Aktualizacje</strong>.",
                    "Otwórz plik i stuknij <strong>Aktualizuj</strong> (albo <strong>Zainstaluj</strong>). Nowa wersja instaluje się na starą.",
                ], "Aktualizacja niczego nie usuwa. Nie odinstalowuj starej wersji przed instalacją nowej: odinstalowanie kasuje dane.",
                 "aktualizacja nowa wersja update zaktualizować dane zostaną"),
                ("powiadomienia", "Nie przychodzą przypomnienia", None, [
                    "Sprawdź, czy przypomnienia są włączone: <strong>Ustawienia &gt; Powiadomienia</strong>.",
                    "Telefony Xiaomi, Redmi, POCO, Huawei, Honor, Oppo, Realme, OnePlus i Vivo mocno oszczędzają baterię. Vitalio pokaże wtedy w tej sekcji podpowiedź i przycisk <strong>Otwórz ustawienia aplikacji</strong>.",
                    "W ustawieniach systemu włącz <strong>Autostart</strong> (jeśli jest) i ustaw oszczędzanie baterii na <strong>Bez ograniczeń</strong>.",
                ], "Przypomnienia o wizytach przychodzą wieczorem dzień wcześniej, rano w dniu wizyty i 2 godziny przed nią.",
                 "powiadomienia przypomnienia nie działają bateria oszczędzanie xiaomi redmi huawei autostart"),
            ]),
            ("wyniki", "Wyniki i wykresy", [
                ("kolory", "Normy, kolory i własny cel", "parametr", [
                    "Zielony wynik mieści się w zakresie, czerwony jest poza normą laboratoryjną. Żółty „Poza optimum” zobaczysz tylko w trybie optimum.",
                    "Zakresy pochodzą z katalogu Vitalio (normy z badań, zależne od płci). Tryb wybierzesz w <strong>Ustawienia &gt; Wyniki: zakresy i grupy</strong>: <strong>Norma laboratoryjna</strong> albo <strong>Cel orientacyjny (optimum)</strong>.",
                    "Własny cel ustawisz w szczegółach wyniku: <strong>Zakresy odniesienia &gt; Ustaw cel</strong>, na przykład zalecony przez lekarza.",
                ], "„Bez oceny” albo „Bez zakresu” oznacza, że dla tego parametru nie ma zakresu albo jest to wskaźnik wyliczany. Vitalio nie stawia diagnoz.",
                 "normy norma zakres skąd normy kolory czerwony żółty zielony optimum cel własny bez oceny"),
                ("poprawianie", "Poprawianie i usuwanie wyników", None, [
                    "Otwórz <strong>Wyniki</strong> i stuknij parametr, np. TSH.",
                    "W <strong>Historii wyników</strong> stuknij ołówek, popraw wartość, jednostkę albo datę i <strong>Zapisz</strong>.",
                    "Kosz usuwa wynik (z potwierdzeniem). Oko tylko ukrywa wynik na wykresie: zostaje w historii i w raporcie.",
                ], "Usuniętego wyniku nie da się przywrócić inaczej niż z kopii zapasowej. Jeśli wynik ma tylko zniknąć z wykresu, użyj oka.",
                 "poprawić edytować usunąć wynik błąd pomyłka ukryć wykres"),
                ("import-bledy", "Import wyników i rozwiązywanie błędów", None, [
                    "W imporcie przez AI wklej odpowiedź czatu w <strong>Wklej wyniki</strong> albo wczytaj <strong>Plik CSV</strong> (np. tabelę z Excela z kolumnami Year, Month, Day, Item Name, Item Abbr, Value, Unit).",
                    "Przed zapisem zobaczysz listę wyników. Badanie spoza katalogu ma dopisek „(nowy parametr)” i zostanie dodane jako własny parametr.",
                    "Komunikat „Nie rozpoznaję tabeli” oznacza inny format odpowiedzi. Skopiuj całą odpowiedź jeszcze raz albo poproś czat o wynik dokładnie według polecenia.",
                    "„Pominięte, inna jednostka”: tych wartości aplikacja nie przeliczy. Dodaj je ręcznie po przeliczeniu.",
                ], "Ten sam parametr z tej samej daty zostanie nadpisany, nic się nie zdubluje. AI może się pomylić, więc przed zapisem porównaj wartości z wydrukiem.",
                 "import błąd nie rozpoznaję tabeli csv excel nowy parametr pominięte jednostka nadpisany"),
                ("wlasny-parametr", "Parametr, którego nie ma na liście", None, [
                    "Otwórz <strong>Wyniki</strong> i stuknij <strong>Dodaj wyniki</strong>.",
                    "Przewiń na dół formularza i stuknij <strong>Dodaj własny parametr</strong>.",
                    "Wpisz <strong>Nazwę parametru</strong>, wybierz <strong>Grupę</strong> i <strong>Jednostkę</strong> (albo wpisz własną), zapisz i wpisz wartość.",
                ], "Zakres dla własnego parametru ustawisz później w jego szczegółach, w sekcji <strong>Zakresy odniesienia</strong>.",
                 "własny parametr brak na liście nowy parametr dodać badanie którego nie ma"),
                ("opisowe", "Badanie opisowe, np. HSG albo USG", None, [
                    "Włącz moduł Płodność: <strong>Ustawienia &gt; Moduły i nawigacja</strong>.",
                    "Otwórz <strong>Płodność</strong> i stuknij <strong>Dodaj badanie opisowe</strong>.",
                    "Wpisz nazwę badania (np. drożność jajowodów, HSG), wynik z opisu lekarza i datę, potem <strong>Zapisz</strong>.",
                ], "Na razie badania opisowe są w module Płodność. W planach jest dodawanie ich w każdej grupie Wyników, np. USG tarczycy albo RTG.",
                 "opisowe usg hsg opis rtg płodność badanie tekstowe"),
                ("znaczniki", "Znaczniki na wykresie, np. start leku", None, [
                    "Otwórz <strong>Ustawienia &gt; Znaczniki na wykresach</strong> i włącz <strong>Pokazuj na wykresach</strong>.",
                    "Stuknij <strong>Dodaj znacznik</strong>, wpisz opis (np. „Start: D3 krople 2000 j.”) i datę. Możesz wybrać grupy wyników, których dotyczy.",
                    "Na wykresie wyniku pojawi się pionowa linia w dniu zmiany. Od razu widać, czy po niej wynik się poprawił.",
                ], "Znacznik nie zmienia wyników. Przydaje się przy zmianie dawki, diety albo nowym leku.",
                 "znacznik znaczniki wykres linia start leku dawka zmiana dieta witamina d"),
                ("raport", "Raport PDF dla lekarza", "raport-pdf", [
                    "Otwórz <strong>Wyniki</strong> i stuknij <strong>Raport PDF do wizyty</strong>.",
                    "Wybierz okres i parametry (np. <strong>Obserwowane</strong>), potem <strong>Generuj PDF</strong>.",
                    "Stuknij <strong>Pokaż podgląd</strong>, potem <strong>Zapisz plik</strong> albo <strong>Udostępnij</strong>, żeby wysłać raport lub go wydrukować.",
                ], "Raport zawiera dane zdrowotne bez szyfrowania. Udostępniaj go tylko zaufanym osobom, np. lekarzowi.",
                 "raport pdf lekarz wydruk wizyta wysłać udostępnić drukować"),
                ("zdjecie", "Dobre zdjęcie wydruku dla czatu AI", None, [
                    "Połóż kartkę płasko, w dobrym świetle, bez cienia telefonu.",
                    "Zrób zdjęcie całej tabeli wyników, prosto z góry. Tekst musi być ostry.",
                    "Zakryj albo zamaż imię i nazwisko, PESEL, adres i kody kreskowe. Czat AI nie potrzebuje tych danych.",
                    "Długi wydruk podziel na kilka zdjęć i wyślij je razem.",
                ], "Po wklejeniu odpowiedzi zawsze porównaj wartości z wydrukiem przed zapisaniem.",
                 "zdjęcie wydruk jakość ai czat zakryć pesel nazwisko ostre"),
            ]),
            ("dopasuj", "Dopasuj aplikację", [
                ("kolejnosc", "Kolejność na ekranie głównym i w menu", None, [
                    "Sekcje ekranu głównego: <strong>Ustawienia &gt; Ekran główny</strong>. Przeciągnij za kropki, aby zmienić kolejność, przełącznikiem ukryjesz sekcję.",
                    "Dolne menu i pozycje „Więcej”: <strong>Ustawienia &gt; Moduły i nawigacja</strong>, karta <strong>Menu</strong>. Też przeciągasz za kropki.",
                    "Kolejność grup w Wynikach: <strong>Ustawienia &gt; Wyniki: zakresy i grupy</strong>, karta <strong>Grupy wyników</strong>.",
                ], "Ukryta zakładka nie usuwa danych: wpisy zostają i wrócą po ponownym włączeniu.",
                 "kolejność menu dolne przegląd ekran główny ukryć zakładki przeciągnąć grupy"),
                ("kartoteka", "Kartoteka: grupa krwi, alergie, rozpoznania", None, [
                    "Otwórz <strong>Kartotekę</strong> (w menu „Więcej”) i stuknij ołówek.",
                    "Uzupełnij grupę krwi, alergie i rozpoznania, potem zapisz.",
                    "Te dane trafiają na kartę ratunkową i do przygotowania wizyty (<strong>Rozpoznania i ważne informacje</strong>).",
                ], "Co pokazać ratownikowi, ustawisz w poradniku <a href=\"#karta-ratunkowa\">„Karta ratunkowa i widget”</a>. Po zmianie danych zapisz tapetę jeszcze raz.",
                 "kartoteka edycja grupa krwi alergie rozpoznania choroby"),
                ("kreator", "Zmiana ustawień z pierwszego uruchomienia", None, [
                    "Imię, płeć i rok urodzenia zmienisz w <strong>Ustawienia &gt; Profil i kartoteka</strong>. Od płci zależą normy wyników.",
                    "Moduły (np. Płodność, Terminarz) włączysz w <strong>Ustawienia &gt; Moduły i nawigacja</strong>.",
                    "Sekcje ekranu głównego zmienisz w <strong>Ustawienia &gt; Ekran główny</strong>.",
                ], "Kroki kreatora obejrzysz jeszcze raz w <strong>Ustawienia &gt; O aplikacji &gt; Podgląd kreatora</strong>.",
                 "kreator pierwsze uruchomienie ustawienia początkowe profil płeć imię moduły zmienić"),
            ]),
            ("dane", "Twoje dane", [
                ("gdzie-dane", "Gdzie są moje dane", None, [
                    "Wszystko, co wpiszesz, jest zapisane tylko w Twoim telefonie.",
                    "Vitalio nie ma kont ani serwerów i nie korzysta z internetu, więc nikt inny nie ma dostępu do Twoich danych.",
                    "Dlatego to Ty dbasz o kopię: bez niej utrata telefonu oznacza utratę historii zdrowia.",
                ], "Szczegóły są w <a href=\"/prywatnosc/\">polityce prywatności</a>.",
                 "dane prywatność gdzie internet konto serwer bezpieczeństwo chmura"),
                ("kopia", "Kopia zapasowa, żeby nic nie zginęło", "kopie", [
                    "Otwórz <strong>Ustawienia &gt; Bezpieczeństwo i dane &gt; Kopia zapasowa i import/eksport</strong>.",
                    "Stuknij <strong>Eksport kopii</strong> i zapisz plik poza telefonem, np. na Dysku Google albo w komputerze.",
                    "Jeśli kopia trafi do chmury, zaznacz <strong>Kopia zaszyfrowana</strong> i ustaw hasło. Hasła nie da się odzyskać.",
                ], "Kopia bez hasła: każdy, kto ma plik, może go odczytać. Wygodniej jest włączyć automatyczną kopię (następny poradnik).",
                 "kopia zapasowa backup eksport zapisać dysk google hasło szyfrowanie"),
                ("auto-kopia", "Automatyczne kopie zapasowe", None, [
                    "W <strong>Ustawienia &gt; Kopia zapasowa i import/eksport</strong> znajdź <strong>Automatyczna kopia co miesiąc</strong>.",
                    "Stuknij <strong>Wybierz folder</strong> i wskaż miejsce poza telefonem, np. folder na Dysku Google.",
                    "Kopia zapisze się sama raz w miesiącu. <strong>Kopia teraz</strong> zapisze ją od razu.",
                ], "Gdy zapis się nie uda (np. po zmianie konta Google), Vitalio pokaże komunikat: wybierz folder ponownie albo zrób kopię ręcznie.",
                 "automatyczna kopia co miesiąc folder dysk google backup sama"),
                ("przywracanie", "Przywracanie danych z kopii", None, [
                    "W <strong>Ustawienia &gt; Kopia zapasowa i import/eksport</strong> stuknij <strong>Przywróć z kopii</strong> i wybierz plik.",
                    "Kopię zaszyfrowaną otworzysz hasłem (<strong>Odszyfruj</strong>).",
                    "Wybierz <strong>Zastąp sekcje z kopii</strong> albo <strong>Scal z obecnymi (nic nie usuwa)</strong>. Możesz zaznaczyć <strong>Przywróć też ustawienia</strong>.",
                ], "Przed przywróceniem Vitalio zapisuje obecny stan. W <strong>Punktach przywracania</strong> możesz to cofnąć.",
                 "przywrócić przywracanie wczytać kopia odszyfruj scal zastąp punkt przywracania cofnąć"),
                ("nowy-telefon", "Przeniesienie na nowy telefon", None, [
                    "Na starym telefonie zrób <strong>Eksport kopii</strong> i zapisz plik tam, gdzie otworzysz go na nowym (np. Dysk Google).",
                    "Na nowym telefonie zainstaluj Vitalio (poradnik „Instalacja” wyżej).",
                    "Na pierwszym ekranie wybierz <strong>Wczytaj kopię zapasową</strong> albo zrób to później (poradnik „Przywracanie danych z kopii”).",
                ], "Zaszyfrowana kopia wymaga hasła także na nowym telefonie. Blokadę aplikacji włącz na nowym telefonie od nowa.",
                 "nowy telefon przenieść przeniesienie zmiana telefonu przywrócić kopia wczytać"),
                ("usuwanie", "Usunięcie danych lub aplikacji", None, [
                    "Wszystkie dane usuniesz w <strong>Ustawienia &gt; Bezpieczeństwo i dane &gt; Kopia zapasowa i import/eksport &gt; Usuń wszystkie dane</strong>.",
                    "To usuwa trwale wpisy, ustawienia i punkty przywracania. Aplikacja zostaje, pusta jak po instalacji.",
                    "Odinstalowanie aplikacji też usuwa wszystkie dane z telefonu.",
                    "Pliki zapisane poza aplikacją (kopie zapasowe, raporty PDF, eksporty na Dysku Google albo w komputerze) zostają. Usuń je osobno, jeśli chcesz.",
                ], "Tej operacji nie da się cofnąć. Przed usunięciem zrób kopię, jeśli dane mogą Ci się jeszcze przydać.",
                 "usunąć dane usuń wszystko odinstalować skasować"),
            ]),
        ],
    },
    "en": {
        "path": "/en/start/", "title": "Vitalio tutorial: step-by-step guides", "h1": "Vitalio tutorial",
        "desc": "Step-by-step Vitalio guides: installing and updating, importing results from a photo via an AI chat, appointments and medicines with reminders, ranges and charts, PDF report, backup and a new phone.",
        "lead": "Short step-by-step guides, a minute or two each. The app is in Polish, so button names are given in Polish in brackets.",
        "nav": [("/en/", "Home"), ("/en/start/", "Tutorial"), ("/en/#faq", "FAQ")], "crumb": "Tutorial", "steps_label": "Steps", "dl_q": "Don't have Vitalio yet?", "dl": "Download the app", "back": "Back to the home page",
        "search_label": "Search the tutorial", "search_ph": "Search, e.g. backup, ranges",
        "found": "Matching guides: {n}", "clear": "Clear search", "toc": "List of guides", "all": "All guides", "warn": "Caution", "none": "Nothing matches. Try another word or write to us:",
        "groups": [
            ("getting-started", "Getting started", [
                ("import", "Lab results from a photo via an AI chat", "import-ai", [
                    "Open <strong>Results</strong> (Wyniki), tap <strong>Add results</strong> (Dodaj wyniki) and choose <strong>Add results from a photo</strong> (Dodaj wyniki ze zdjęcia).",
                    "Take a photo of the printout and cover personal data (name, ID numbers, barcodes).",
                    "Tap <strong>Copy prompt</strong> (Kopiuj polecenie) and send it with the photo to an AI chat of your choice (e.g. ChatGPT, Claude, Gemini).",
                    "Copy the chat's answer, paste it into Vitalio, check the values and save.",
                ], "Vitalio sends nothing. The photo goes only to the AI chat you choose, under that service's rules. You paste the finished results into Vitalio.",
                 "import ai chatgpt gemini claude photo printout"),
                ("manual", "A result entered manually, e.g. cholesterol", "dodaj-wynik", [
                    "Open <strong>Results</strong> (Wyniki) and tap <strong>Add results</strong> (Dodaj wyniki).",
                    "Set the <strong>test date</strong> (Data badania) from the printout.",
                    "Pick a group, e.g. <strong>Lipids</strong> (Lipidy), or type the name in <strong>Search parameter</strong> (Szukaj parametru).",
                    "Enter only the values you have (e.g. total cholesterol and triglycerides) and tap <strong>Save results</strong> (Zapisz wyniki).",
                ], "If the printout uses a different unit, pick it under the parameter name: Vitalio converts the value for you.",
                 "add result manually enter lipids cholesterol triglycerides unit"),
                ("visits", "An appointment or test with a reminder", "terminy", [
                    "Open <strong>Appointments</strong> (Terminy) and tap <strong>New appointment</strong> (Nowy termin).",
                    "Enter what it is, pick the date and time, optionally add a place and a note.",
                    "Save. You get a reminder the evening before, in the morning and 2 hours before (if you set a time).",
                ], "How to collect questions and results before the visit is described in “Preparing for a doctor's visit”.",
                 "appointment visit doctor calendar reminder"),
                ("prepare-visit", "Preparing for a doctor's visit", None, [
                    "On the <strong>Overview</strong> (Przegląd), in the next appointment card, tap <strong>Prepare visit</strong> (Przygotuj wizytę). You can also open any visit in <strong>Appointments</strong> (Terminy).",
                    "In <strong>Questions and matters</strong> (Pytania i sprawy) add what you want to ask (<strong>New question for the doctor</strong>, Nowe pytanie do lekarza).",
                    "Review the results for the visit topic, <strong>Measurements and symptoms for the visit</strong> (Pomiary i objawy do wizyty) and <strong>Diagnoses and important information</strong> (Rozpoznania i ważne informacje).",
                    "If the doctor should see your home measurements, tap <strong>Measurements PDF report</strong> (Raport pomiarów PDF).",
                ], "Results are picked by the appointment label, e.g. thyroid or cardiologist. Change labels in Settings &gt; Appointment labels (Etykiety terminów).",
                 "prepare visit doctor questions matters results diagnoses"),
                ("meds", "Medicines and supplements with stock", "leki", [
                    "Open <strong>Medicines</strong> (Leki) or <strong>Supplements</strong> (Suplementy) and add an item with dose and time of day.",
                    "In the item's menu choose <strong>Track stock</strong> (Śledź zapas) and enter how much you have.",
                    "Vitalio counts how many days it lasts and reminds you to restock (by default 21 days before a medicine runs out, 7 days for supplements).",
                ], "You can change the thresholds in Settings, Reminders (Przypomnienia).",
                 "medicine supplement vitamin dose stock pills restock"),
                ("lock", "App lock", "blokada", [
                    "If your phone has no screen lock, set one up first (PIN, pattern or fingerprint).",
                    "In <strong>Settings &gt; App lock</strong> (Ustawienia &gt; Blokada aplikacji) turn on <strong>Require unlocking</strong> (Wymagaj odblokowania).",
                    "You can also turn on <strong>Lock again after leaving the app</strong> (Zablokuj ponownie po wyjściu z aplikacji) and <strong>Protect screen</strong> (Chroń ekran), which hides the preview in recent apps and blocks screenshots.",
                ], "If the fingerprint does not work, tap <strong>Use the phone's PIN or pattern</strong> (Użyj PIN-u lub wzoru telefonu) on the lock screen.",
                 "lock fingerprint face pin pattern unlock cannot unlock screenshots protect"),
                ("emergency-card", "Emergency card and widget", "karta", [
                    "Fill in blood type, allergies and diagnoses in <strong>Records</strong> (Kartoteka), see “Records” below.",
                    "From Records open the <strong>Emergency card</strong> (Karta ratunkowa), choose what is visible and set the QR <strong>code language</strong> (Język kodu).",
                    "Add an emergency contact: <strong>Phone</strong> (Telefon) and optionally <strong>Relationship</strong> (Relacja), without a name. Then <strong>Confirm sharing</strong> (Potwierdź udostępnienie).",
                    "For the lock screen: <strong>Save lock screen wallpaper</strong> (Zapisz tapetę ekranu blokady). For the home screen: <strong>Add widget</strong> (Dodaj widget).",
                ], "Anyone who sees the screen can read the card and its QR code: include only what a paramedic needs. The wallpaper is a plain image, so save a new one after changing data.",
                 "emergency card paramedic qr widget wallpaper lock screen contact blood type"),
            ]),
            ("daily", "Everyday health", [
                ("measurements", "Home measurements: blood pressure, glucose, weight", "pomiary", [
                    "Open <strong>Measurements</strong> (Pomiary). If you do not see it, turn the module on in <strong>Settings &gt; Modules and navigation</strong> (Moduły i nawigacja).",
                    "On the <strong>Blood pressure and pulse</strong> (Ciśnienie i tętno), <strong>Glucose</strong> (Glukoza) or <strong>Weight</strong> (Masa ciała) card tap plus, enter the values (for glucose also the time, e.g. <strong>Fasting</strong>, Na czczo) and <strong>Save</strong> (Zapisz).",
                    "Tap a card to see the chart, averages and history. Tap a measurement in the list to correct or delete it.",
                    "You can set <strong>Your own target</strong> (Własny cel), e.g. one your doctor recommended.",
                ], "A value outside the target is something to discuss with your doctor, not a diagnosis.",
                 "home measurements blood pressure pulse glucose sugar weight target"),
                ("symptoms", "Symptom diary and statistics", "objawy", [
                    "Open <strong>Symptoms</strong> (Objawy, Dziennik objawów). If you do not see it, turn the module on in <strong>Settings &gt; Modules and navigation</strong>.",
                    "Tap <strong>Add entry</strong> (Dodaj wpis), pick a symptom or type <strong>Your own symptom</strong> (Własny objaw).",
                    "Set <strong>Severity</strong> (Nasilenie objawu, 1 to 5), the date and start, tick <strong>Still ongoing</strong> (Nadal trwa) or enter <strong>Duration</strong> (Czas trwania), optionally add a note.",
                    "<strong>Entries</strong> (Wpisy) is the history, <strong>Statistics</strong> (Statystyki) shows how often and how severe the logged symptoms were in a chosen period.",
                ], "The diary helps you describe symptoms to your doctor and does not diagnose. In a life-threatening situation call 112.",
                 "symptoms diary headache severity statistics entry"),
                ("measurements-report", "PDF report of home measurements", None, [
                    "In <strong>Measurements</strong> (Pomiary) tap <strong>Measurements PDF report</strong> (Raport pomiarów PDF), or the report icon in a card's details.",
                    "Choose the date range and measurement types. You can include <strong>Measurement notes</strong> (Notatki do pomiarów).",
                    "Tap <strong>Show preview</strong> (Pokaż podgląd), then <strong>Save file</strong> (Zapisz plik) or <strong>Share</strong> (Udostępnij).",
                ], "The PDF contains unencrypted health data. A report is not a backup.",
                 "report pdf measurements blood pressure glucose doctor print"),
            ]),
            ("phone", "Installation and phone", [
                ("install", "Installing Vitalio from a file", None, [
                    "On an Android phone open vitalio-app.com and tap <strong>Download</strong>.",
                    "Your browser may warn that the file could be harmful. Choose <strong>Download anyway</strong>: every file from outside the Play Store looks like this.",
                    "Open the downloaded file (from the notification or the Downloads folder). Android asks for permission: tap <strong>Settings</strong>, turn on <strong>Allow from this source</strong> and go back.",
                    "Tap <strong>Install</strong>. If Play Protect suggests a scan, choose <strong>Scan app</strong>, then <strong>Install</strong>. If it warns that the app is harmful, stop the installation and contact us.",
                ], "Vitalio does not run on iPhone yet. If you open the page inside the Facebook app, choose <strong>Continue</strong> when downloading or open the page in Chrome.",
                 "install apk download file warning harmful unknown sources play protect"),
                ("update", "Updating without losing data", None, [
                    "Just in case, make a backup (see “Backup” below).",
                    "Download the latest version from vitalio-app.com. In the app the link is in <strong>Settings &gt; About &gt; Updates</strong> (Ustawienia &gt; O aplikacji &gt; Aktualizacje).",
                    "Open the file and tap <strong>Update</strong> (or <strong>Install</strong>). The new version installs over the old one.",
                ], "Updating removes nothing. Do not uninstall the old version first: uninstalling deletes your data.",
                 "update new version upgrade data kept"),
                ("notifications", "Reminders do not arrive", None, [
                    "Check that reminders are on: <strong>Settings &gt; Notifications</strong> (Ustawienia &gt; Powiadomienia).",
                    "Xiaomi, Redmi, POCO, Huawei, Honor, Oppo, Realme, OnePlus and Vivo phones save battery aggressively. Vitalio then shows a hint and an <strong>Open app settings</strong> (Otwórz ustawienia aplikacji) button in that section.",
                    "In the system settings turn on <strong>Autostart</strong> (if present) and set battery saving to <strong>No restrictions</strong>.",
                ], "Appointment reminders come the evening before, in the morning of the visit and 2 hours before it.",
                 "notifications reminders not working battery saving xiaomi redmi huawei autostart"),
            ]),
            ("results", "Results and charts", [
                ("ranges", "Ranges, colours and your own target", "parametr", [
                    "A green result is within range, red is outside the lab range. Yellow “Outside optimum” appears only in optimum mode.",
                    "Ranges come from the Vitalio catalogue (lab ranges, sex dependent). Choose the mode in <strong>Settings &gt; Results: ranges and groups</strong> (Wyniki: zakresy i grupy): lab range (Norma laboratoryjna) or optimum (Cel orientacyjny).",
                    "Set your own target in the result details: <strong>Reference ranges &gt; Set target</strong> (Zakresy odniesienia &gt; Ustaw cel), e.g. one your doctor recommended.",
                ], "“No rating” or “No range” means there is no range for this parameter or it is a calculated indicator. Vitalio does not diagnose.",
                 "ranges range normal where from colours red yellow green optimum target no rating"),
                ("edit-results", "Correcting and deleting results", None, [
                    "Open <strong>Results</strong> (Wyniki) and tap a parameter, e.g. TSH.",
                    "In <strong>Result history</strong> (Historia wyników) tap the pencil, correct the value, unit or date and <strong>Save</strong> (Zapisz).",
                    "The bin deletes a result (with confirmation). The eye only hides it on the chart: it stays in the history and the report.",
                ], "A deleted result can only be brought back from a backup. If it should just disappear from the chart, use the eye.",
                 "correct edit delete result mistake hide chart"),
                ("import-errors", "Importing results and fixing errors", None, [
                    "In the AI import paste the chat's answer into <strong>Paste results</strong> (Wklej wyniki) or load a <strong>CSV file</strong> (Plik CSV), e.g. an Excel table with columns Year, Month, Day, Item Name, Item Abbr, Value, Unit.",
                    "Before saving you see the list of results. A test outside the catalogue is marked “(nowy parametr)” and is added as your own parameter.",
                    "“Nie rozpoznaję tabeli” (table not recognised) means a different answer format. Copy the whole answer again or ask the chat for a result exactly as the prompt says.",
                    "“Pominięte, inna jednostka” (skipped, different unit): the app cannot convert these values. Add them manually after converting.",
                ], "The same parameter from the same date is overwritten, nothing is duplicated. AI can make mistakes, so compare the values with the printout before saving.",
                 "import error table not recognised csv excel new parameter skipped unit overwritten"),
                ("own-parameter", "A parameter that is not on the list", None, [
                    "Open <strong>Results</strong> (Wyniki) and tap <strong>Add results</strong> (Dodaj wyniki).",
                    "Scroll to the bottom of the form and tap <strong>Add your own parameter</strong> (Dodaj własny parametr).",
                    "Enter the name (Nazwa parametru), pick a group (Grupa) and unit (Jednostka) or type your own, save and enter the value.",
                ], "You can set a range for your own parameter later in its details, under <strong>Reference ranges</strong> (Zakresy odniesienia).",
                 "own parameter missing new parameter custom test not listed"),
                ("descriptive", "A descriptive test, e.g. HSG or ultrasound", None, [
                    "Turn on the Fertility module: <strong>Settings &gt; Modules and navigation</strong> (Ustawienia &gt; Moduły i nawigacja).",
                    "Open <strong>Fertility</strong> (Płodność) and tap <strong>Add descriptive test</strong> (Dodaj badanie opisowe).",
                    "Enter the test name (e.g. tubal patency, HSG), the result from the doctor's report and the date, then <strong>Save</strong> (Zapisz).",
                ], "For now descriptive tests live in the Fertility module. Adding them in every Results group, e.g. thyroid ultrasound or X-ray, is planned.",
                 "descriptive ultrasound hsg report x-ray fertility text"),
                ("markers", "Chart markers, e.g. starting a medicine", None, [
                    "Open <strong>Settings &gt; Chart markers</strong> (Znaczniki na wykresach) and turn on <strong>Show on charts</strong> (Pokazuj na wykresach).",
                    "Tap <strong>Add marker</strong> (Dodaj znacznik), enter a description (e.g. “Start: vitamin D3 2000 IU”) and a date. You can pick the result groups it applies to.",
                    "A vertical line appears on the result chart on that day. You can see right away whether the result improved after it.",
                ], "A marker does not change results. It helps with a dose change, a new diet or a new medicine.",
                 "marker markers chart line start medicine dose change diet vitamin d"),
                ("report", "PDF report for your doctor", "raport-pdf", [
                    "Open <strong>Results</strong> (Wyniki) and tap <strong>PDF report for the visit</strong> (Raport PDF do wizyty).",
                    "Choose the period and parameters (e.g. Watched, Obserwowane), then <strong>Generate PDF</strong> (Generuj PDF).",
                    "Tap <strong>Show preview</strong> (Pokaż podgląd), then <strong>Save file</strong> (Zapisz plik) or <strong>Share</strong> (Udostępnij) to send or print it.",
                ], "The report contains unencrypted health data. Share it only with people you trust, e.g. your doctor.",
                 "report pdf doctor print visit send share"),
                ("photo", "A good photo of a printout for the AI chat", None, [
                    "Lay the sheet flat, in good light, without the phone's shadow.",
                    "Photograph the whole results table straight from above. The text must be sharp.",
                    "Cover or blur your name, ID number, address and barcodes. The AI chat does not need them.",
                    "Split a long printout into several photos and send them together.",
                ], "After pasting the answer, always compare the values with the printout before saving.",
                 "photo printout quality ai chat cover name sharp"),
            ]),
            ("customise", "Customise the app", [
                ("order", "Order on the home screen and in the menu", None, [
                    "Home screen sections: <strong>Settings &gt; Home screen</strong> (Ustawienia &gt; Ekran główny). Drag by the dots to reorder, use the switch to hide a section.",
                    "Bottom menu and “More” items: <strong>Settings &gt; Modules and navigation</strong> (Moduły i nawigacja), the <strong>Menu</strong> card. Drag by the dots as well.",
                    "Order of groups in Results: <strong>Settings &gt; Results: ranges and groups</strong>, the <strong>Result groups</strong> (Grupy wyników) card.",
                ], "A hidden tab does not delete data: entries stay and come back when you turn it on again.",
                 "order menu bottom overview home screen hide tabs drag groups"),
                ("records", "Records: blood type, allergies, diagnoses", None, [
                    "Open <strong>Records</strong> (Kartoteka, in the “More” menu) and tap the pencil.",
                    "Fill in blood type, allergies and diagnoses, then save.",
                    "This data goes on the emergency card and into visit preparation (<strong>Diagnoses and important information</strong>).",
                ], "Choose what a paramedic sees in <a href=\"#emergency-card\">“Emergency card and widget”</a>. Save the wallpaper again after changing data.",
                 "records edit blood type allergies diagnoses conditions"),
                ("setup", "Changing the first-run settings", None, [
                    "Change your name, sex and year of birth in <strong>Settings &gt; Profile and records</strong> (Profil i kartoteka). Result ranges depend on sex.",
                    "Turn modules on (e.g. Fertility, Appointments) in <strong>Settings &gt; Modules and navigation</strong> (Moduły i nawigacja).",
                    "Change home screen sections in <strong>Settings &gt; Home screen</strong> (Ekran główny).",
                ], "You can look through the setup steps again in <strong>Settings &gt; About &gt; Setup preview</strong> (O aplikacji &gt; Podgląd kreatora).",
                 "setup wizard first run initial settings profile sex name modules change"),
            ]),
            ("data", "Your data", [
                ("where-data", "Where my data is", None, [
                    "Everything you enter is stored only on your phone.",
                    "Vitalio has no accounts or servers and does not use the internet, so nobody else has access to your data.",
                    "That is why the backup is up to you: without it, losing the phone means losing your health history.",
                ], "Details are in the <a href=\"/en/privacy/\">privacy policy</a>.",
                 "data privacy where internet account server security cloud"),
                ("backup", "Backup, so nothing gets lost", "kopie", [
                    "Open <strong>Settings &gt; Security and data &gt; Backup and import/export</strong> (Ustawienia &gt; Bezpieczeństwo i dane &gt; Kopia zapasowa i import/eksport).",
                    "Tap <strong>Export backup</strong> (Eksport kopii) and save the file off the phone, e.g. on Google Drive or a computer.",
                    "If the backup goes to the cloud, tick <strong>Encrypted backup</strong> (Kopia zaszyfrowana) and set a password. The password cannot be recovered.",
                ], "A backup without a password can be read by anyone who has the file. Turning on the automatic backup is easier (next guide).",
                 "backup export save google drive password encryption"),
                ("auto-backup", "Automatic backups", None, [
                    "In <strong>Settings &gt; Backup and import/export</strong> find <strong>Monthly automatic backup</strong> (Automatyczna kopia co miesiąc).",
                    "Tap <strong>Choose folder</strong> (Wybierz folder) and pick a place off the phone, e.g. a Google Drive folder.",
                    "The backup saves itself once a month. <strong>Backup now</strong> (Kopia teraz) saves it right away.",
                ], "If saving fails (e.g. after changing the Google account), Vitalio shows a message: choose the folder again or make a manual backup.",
                 "automatic backup monthly folder google drive"),
                ("restore", "Restoring data from a backup", None, [
                    "In <strong>Settings &gt; Backup and import/export</strong> tap <strong>Restore from backup</strong> (Przywróć z kopii) and pick the file.",
                    "Open an encrypted backup with its password (<strong>Decrypt</strong>, Odszyfruj).",
                    "Choose <strong>Replace sections from the backup</strong> (Zastąp sekcje z kopii) or <strong>Merge with current data</strong> (Scal z obecnymi, removes nothing). You can tick <strong>Restore settings too</strong> (Przywróć też ustawienia).",
                ], "Before restoring, Vitalio saves the current state. You can undo it in <strong>Restore points</strong> (Punkty przywracania).",
                 "restore load backup decrypt merge replace restore point undo"),
                ("new-phone", "Moving to a new phone", None, [
                    "On the old phone tap <strong>Export backup</strong> (Eksport kopii) and save the file where you can open it on the new one (e.g. Google Drive).",
                    "Install Vitalio on the new phone (see “Installing” above).",
                    "On the first screen choose <strong>Load backup</strong> (Wczytaj kopię zapasową) or do it later (see “Restoring data from a backup”).",
                ], "An encrypted backup needs its password on the new phone too. Turn the app lock on again on the new phone.",
                 "new phone move transfer change phone restore backup load"),
                ("delete", "Deleting data or the app", None, [
                    "Delete all data in <strong>Settings &gt; Security and data &gt; Backup and import/export &gt; Delete all data</strong> (Usuń wszystkie dane).",
                    "This permanently removes entries, settings and restore points. The app stays, empty as after installation.",
                    "Uninstalling the app also deletes all data from the phone.",
                    "Files saved outside the app (backups, PDF reports, exports on Google Drive or a computer) stay. Delete them separately if you want.",
                ], "This cannot be undone. Make a backup before deleting if you may still need the data.",
                 "delete data remove everything uninstall erase"),
            ]),
        ],
    },
}
