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
               "dane": "shield-check", "data": "shield-check"}
WARN_IDS = {"usuwanie", "delete", "aktualizacja", "update"}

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
                ], "Przed wizytą użyj <strong>Przygotuj wizytę</strong>: zbierzesz pytania do lekarza i wyniki do pokazania.",
                 "termin wizyta lekarz badanie kalendarz przypomnienie terminarz"),
                ("leki", "Leki i suplementy z zapasem", "leki", [
                    "Otwórz <strong>Leki</strong> (albo <strong>Suplementy</strong>) i dodaj pozycję z dawką i porą dnia.",
                    "W menu leku wybierz <strong>Śledź zapas</strong> i wpisz, ile masz w domu.",
                    "Vitalio policzy, na ile dni wystarczy, i przypomni o dokupieniu (domyślnie 21 dni przed końcem leku i 7 dni przed końcem suplementu).",
                ], "Progi przypomnień zmienisz w Ustawieniach, w sekcji Przypomnienia.",
                 "lek leki suplement witamina dawka zapas tabletki dokupić"),
                ("bezpieczenstwo", "Blokada aplikacji i karta ratunkowa", "karta", [
                    "W <strong>Ustawienia &gt; Blokada aplikacji</strong> włącz odcisk palca albo blokadę ekranu telefonu.",
                    "W <strong>Kartotece</strong> otwórz <strong>Kartę ratunkową</strong> i wybierz, co ma na niej być (np. grupa krwi, alergie, kontakt).",
                    "Kartę możesz dodać jako tapetę ekranu blokady albo widżet, żeby ratownik zobaczył ją bez odblokowania telefonu.",
                ], "Dane z karty i kod QR odczyta każdy, kto widzi ekran: wpisuj tylko to, co ma zobaczyć ratownik.",
                 "blokada odcisk palca pin karta ratunkowa ratownik qr widżet tapeta"),
            ]),
            ("telefon", "Instalacja i telefon", [
                ("instalacja", "Instalacja Vitalio z pliku", None, [
                    "Na telefonie z Androidem otwórz vitalio-app.com i stuknij <strong>Pobierz</strong>.",
                    "Przeglądarka może ostrzec, że plik może być szkodliwy. Wybierz <strong>Pobierz mimo to</strong>: tak wygląda każdy plik spoza Sklepu Play.",
                    "Otwórz pobrany plik (z powiadomienia albo z folderu Pobrane). Android zapyta o zgodę: stuknij <strong>Ustawienia</strong>, włącz <strong>Zezwalaj z tego źródła</strong> i wróć.",
                    "Stuknij <strong>Zainstaluj</strong>. Jeśli pojawi się Play Protect, wybierz <strong>Zainstaluj mimo to</strong> albo zgódź się na skanowanie.",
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
                    "W podglądzie stuknij <strong>Zapisz</strong> albo <strong>Udostępnij</strong>, żeby wysłać raport lub go wydrukować.",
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
                ("kartoteka", "Kartoteka i karta ratunkowa", None, [
                    "Otwórz <strong>Kartotekę</strong> i stuknij ołówek, żeby uzupełnić dane: grupę krwi, alergie, rozpoznania.",
                    "Z Kartoteki przejdź do <strong>Karty ratunkowej</strong>. Wybierz pola, język kodu i dodaj kontakt alarmowy.",
                    "Potwierdź udostępnienie, potem dodaj widżet albo zapisz tapetę ekranu blokady.",
                ], "Zmiany w Kartotece zaktualizują kartę. Po zmianie zapisz tapetę jeszcze raz, bo stara zostaje w telefonie.",
                 "kartoteka edycja grupa krwi alergie rozpoznania karta ratunkowa kontakt"),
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
                    "Wygodniej: <strong>Wybierz folder</strong> w Automatycznej kopii co miesiąc, a kopia zapisze się sama.",
                ], "Dane są tylko w Twoim telefonie. Bez kopii utrata telefonu oznacza utratę historii zdrowia.",
                 "kopia zapasowa backup eksport zapisać dysk google automatyczna"),
                ("nowy-telefon", "Przeniesienie na nowy telefon", None, [
                    "Na starym telefonie zrób <strong>Eksport kopii</strong> i zapisz plik tam, gdzie otworzysz go na nowym (np. Dysk Google).",
                    "Na nowym telefonie zainstaluj Vitalio (poradnik „Instalacja” wyżej).",
                    "Na pierwszym ekranie wybierz <strong>Wczytaj kopię zapasową</strong>. Możesz też później: <strong>Kopia zapasowa i import/eksport &gt; Przywróć</strong>.",
                ], "Zaznacz <strong>Przywróć też ustawienia</strong>, żeby zachować swój układ aplikacji.",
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
                ], "Before the visit use <strong>Prepare visit</strong> (Przygotuj wizytę) to collect questions for the doctor and results to show.",
                 "appointment visit doctor calendar reminder"),
                ("meds", "Medicines and supplements with stock", "leki", [
                    "Open <strong>Medicines</strong> (Leki) or <strong>Supplements</strong> (Suplementy) and add an item with dose and time of day.",
                    "In the item's menu choose <strong>Track stock</strong> (Śledź zapas) and enter how much you have.",
                    "Vitalio counts how many days it lasts and reminds you to restock (by default 21 days before a medicine runs out, 7 days for supplements).",
                ], "You can change the thresholds in Settings, Reminders (Przypomnienia).",
                 "medicine supplement vitamin dose stock pills restock"),
                ("safety", "App lock and emergency card", "karta", [
                    "In <strong>Settings &gt; App lock</strong> (Ustawienia &gt; Blokada aplikacji) turn on fingerprint or the phone's screen lock.",
                    "In <strong>Records</strong> (Kartoteka) open the <strong>Emergency card</strong> (Karta ratunkowa) and choose what it shows (e.g. blood type, allergies, contact).",
                    "Add the card as a lock screen wallpaper or a widget, so a paramedic can see it without unlocking the phone.",
                ], "Anyone who sees the screen can read the card and its QR code: include only what a paramedic needs.",
                 "lock fingerprint pin emergency card paramedic qr widget wallpaper"),
            ]),
            ("phone", "Installation and phone", [
                ("install", "Installing Vitalio from a file", None, [
                    "On an Android phone open vitalio-app.com and tap <strong>Download</strong>.",
                    "Your browser may warn that the file could be harmful. Choose <strong>Download anyway</strong>: every file from outside the Play Store looks like this.",
                    "Open the downloaded file (from the notification or the Downloads folder). Android asks for permission: tap <strong>Settings</strong>, turn on <strong>Allow from this source</strong> and go back.",
                    "Tap <strong>Install</strong>. If Play Protect appears, choose <strong>Install anyway</strong> or allow the scan.",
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
                    "In the preview tap <strong>Save</strong> (Zapisz) or <strong>Share</strong> (Udostępnij) to send or print it.",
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
                ("records", "Records and emergency card", None, [
                    "Open <strong>Records</strong> (Kartoteka) and tap the pencil to fill in blood type, allergies and diagnoses.",
                    "From Records go to the <strong>Emergency card</strong> (Karta ratunkowa). Choose the fields, the code language and add an emergency contact.",
                    "Confirm sharing, then add a widget or save the lock screen wallpaper.",
                ], "Changes in Records update the card. Save the wallpaper again after a change, because the old one stays on the phone.",
                 "records edit blood type allergies diagnoses emergency card contact"),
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
                    "Easier: <strong>Choose folder</strong> (Wybierz folder) in the monthly automatic backup and it saves by itself.",
                ], "Your data lives only on your phone. Without a backup, losing the phone means losing your health history.",
                 "backup export save google drive automatic"),
                ("new-phone", "Moving to a new phone", None, [
                    "On the old phone tap <strong>Export backup</strong> (Eksport kopii) and save the file where you can open it on the new one (e.g. Google Drive).",
                    "Install Vitalio on the new phone (see “Installing” above).",
                    "On the first screen choose <strong>Load backup</strong> (Wczytaj kopię zapasową). You can also do it later: <strong>Backup and import/export &gt; Restore</strong> (Przywróć).",
                ], "Tick <strong>Restore settings too</strong> (Przywróć też ustawienia) to keep your app layout.",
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
