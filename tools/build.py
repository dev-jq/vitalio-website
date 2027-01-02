#!/usr/bin/env python3
"""Buduje statyczną stronę Vitalio do dist/ (PL: /, EN: /en/). Tylko biblioteka standardowa Pythona.

Dane: releases.json (wydania), src/ (style, skrypty, ikony, obrazy), apk/ (pliki APK).
Adres strony: zmienna SITE_URL albo URL (ustawiana przez Netlify), domyślnie względne linki bez kanonicznego adresu.
"""
import datetime as dt
import html
import json
import os
import shutil
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, DIST = ROOT / "src", ROOT / "dist"
# Adres produkcyjny: kanoniczne linki, Open Graph i mapa strony zawsze wskazują stronę główną (także w podglądach Netlify).
SITE = (os.environ.get("SITE_URL") or "https://vitalio-app.com").rstrip("/")  # własna domena od 27.12.2026 (Cloudflare), stary adres *.netlify.app przekierowuje
# Hosting: Cloudflare Pages od 02.01.2027 (HOST=cloudflare w .github/workflows/pages.yml), wcześniej Netlify.
CLOUDFLARE = os.environ.get("HOST") == "cloudflare"
import hashlib
import base64
import re
DB = json.loads((ROOT / "releases.json").read_text(encoding="utf-8"))
RELEASES = DB["releases"]


def _check_duplicate_keys():
    """Zduplikowany klucz w słowniku tekstów po cichu nadpisuje wcześniejszy (tak „Podziel się opinią” zastąpiło nagłówek funkcji)."""
    import ast
    for node in ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Dict):
            seen = set()
            for k in node.keys:
                if isinstance(k, ast.Constant) and isinstance(k.value, str):
                    if k.value in seen:
                        raise SystemExit(f"Zduplikowany klucz tekstu: {k.value!r} (linia {k.lineno})")
                    seen.add(k.value)
SUPPORT_URL = "https://buycoffee.to/dev-jq"
# Statystyki ruchu (decyzja Janka 09.12.2026): Umami Cloud, bez ciasteczek i danych osobowych.
# Pusty identyfikator = brak skryptu. Liczymy tylko produkcję (data-domains), nie staging ani podgląd lokalny.
CONTACT = "kontakt@vitalio-app.com"  # kontakt wydawcy (polityka prywatności)
UMAMI_ID = "db26b16c-61c5-4e83-9eec-8dece2e8034e"
UMAMI_SRC = "https://cloud.umami.is/script.js"
UMAMI_DOMAIN = "vitalio-app.com"
SCAN_SHOTS = [("1-zalecane-skanowanie", 491), ("2-wyglada-bezpiecznie", 469), ("3-skaner-producenta", 350)]
PERM_SHOTS = [("1-uprawnienia-aplikacji", 444), ("2-inne-uprawnienia-producenta", 225)]
GALLERY_FIRST = 4  # widoczne zrzuty przed „Pokaż wszystkie”
FB_URL = "https://www.facebook.com/myVitalioApp"  # profil Vitalio na Facebooku (Janek 27.12.2026)
WA_URL = "https://whatsapp.com/channel/0029Vb9Q6juCXC3BGKDKEu0m"  # kanał „Vitalio | Aktualizacje aplikacji” (Janek 28.12.2026)
STAY_ID = {"pl": "badz-na-biezaco", "en": "stay-up-to-date"}
STAY = {
    "pl": {"h": "Bądź na bieżąco z Vitalio", "p": "Vitalio działa offline (dlatego nawet samo się nie zaktualizuje). Obserwuj nas, aby nie przegapić nowych wersji.",
           "wa": "Kanał WhatsApp", "fb": "Facebook", "bell": "Włącz dzwoneczek w kanale.",
           "qr": "Zeskanuj telefonem", "qr_alt": "Kod QR kanału Vitalio w WhatsAppie", "new_tab": "(otwiera się w nowej karcie)",
           "footer": "Aktualizacje i społeczność", "dl_q": "Masz już Vitalio?", "dl_sub": "Bądź na bieżąco z aktualizacjami.", "wa_short": "WhatsApp", "wa_cap": "Kanał o nowych wersjach", "fb_cap": "Profil: porady i nowości"},
    "en": {"h": "Stay up to date with Vitalio", "p": "Vitalio works offline (so it won't even update itself). Follow us so you don't miss new versions.",
           "wa": "WhatsApp channel", "fb": "Facebook", "bell": "Turn on the channel bell.",
           "qr": "Scan with your phone", "qr_alt": "QR code of the Vitalio WhatsApp channel", "new_tab": "(opens in a new tab)",
           "footer": "Updates and community", "dl_q": "Already have Vitalio?", "dl_sub": "Stay up to date with new versions.", "wa_short": "WhatsApp", "wa_cap": "Channel for new versions", "fb_cap": "Page: tips and news"},
}


def qr_svg(url):
    """Kod QR kanału jako inline SVG. Plik generuje lokalnie tools/make_qr.py (segno); build używa tylko biblioteki
    standardowej (Netlify nie ma segno, 29.12.2026 build stagingu padał na imporcie). [url] tylko do kontroli spójności."""
    svg = (SRC / "assets" / "img" / "qr-whatsapp.svg").read_text(encoding="utf-8")
    return svg.replace("<svg ", '<svg class="qr" role="img" ', 1)


def stay_block(lang):
    """Blok „Bądź na bieżąco” w sekcji Wersje (projekt UX Kropki 28.12.2026): po najnowszym wydaniu, przed starszymi."""
    d = STAY[lang]
    nt = f'<span class="sr"> {e(d["new_tab"])}</span>'
    qr = qr_svg(WA_URL).replace('role="img" ', f'role="img" aria-label="{e(d["qr_alt"])}" ', 1)
    return (f'<div class="stay" id="{STAY_ID[lang]}"><div class="stay-main"><h3>{icon("bell", "ico stay-bell")}{e(d["h"])}</h3><p>{e(d["p"])}</p>'
            f'<a class="btn stay-btn stay-wa" href="{WA_URL}" target="_blank" rel="noopener" data-umami-event="kanal" data-umami-event-kanal="whatsapp">{brand("whatsapp")}<span>{e(d["wa"])}</span>{icon("external-link", "ico ext")}{nt}</a>'
            f'<p class="meta stay-hint">{icon("bell")}{e(d["bell"])}</p>'
            f'<a class="btn stay-btn stay-fb" href="{FB_URL}" target="_blank" rel="me noopener" data-umami-event="kanal" data-umami-event-kanal="facebook">{brand("facebook")}<span>{e(d["fb"])}</span>{icon("external-link", "ico ext")}{nt}</a></div>'
            f'<figure class="stay-qr">{qr}<figcaption>{e(d["qr"])}</figcaption></figure></div>')
GH_RELEASES = "https://github.com/dev-jq/vitalio-website/releases"  # publiczne repo strony (repo aplikacji jest prywatne)


def dl_url(r):
    """Pobieranie z GitHub Releases: GitHub liczy pobrania, a transfer nie zużywa kredytów Netlify. Ten sam plik i ta sama suma SHA-256."""
    return f"{GH_RELEASES}/download/v{r['version']}/vitalio-{r['version']}.apk"
REVIEWS = json.loads((ROOT / "reviews.json").read_text(encoding="utf-8"))["reviews"] if (ROOT / "reviews.json").exists() else []
LATEST = RELEASES[0]
CERT = DB.get("certificateSha256", "")
ICONS = {p.stem: p.read_text(encoding="utf-8") for p in (SRC / "icons").glob("*.svg")}
BRANDS = {p.stem: p.read_text(encoding="utf-8") for p in (SRC / "brands").glob("*.svg")}  # Simple Icons (CC0)
e = html.escape

MONTHS = {
    "pl": ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
}


USED_ICONS = set()


def icon(name, cls="ico"):
    """Ikona Lucide jako odwołanie do symbolu w sprite na stronie (jedna kopia ścieżek na stronę)."""
    USED_ICONS.add(name)
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def sprite():
    syms = "".join(f'<symbol id="i-{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</symbol>'
                   for n in sorted(USED_ICONS))
    if "star" in USED_ICONS:
        syms += f'<symbol id="i-star-f" viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round">{ICONS["star"]}</symbol>'
    syms += "".join(f'<symbol id="b-{n}" viewBox="0 0 24 24" fill="currentColor">{BRANDS[n]}</symbol>' for n in sorted(USED_BRANDS))
    return f'<svg width="0" height="0" class="sprite" aria-hidden="true">{syms}</svg>'


USED_BRANDS = set()


def brand(name):
    USED_BRANDS.add(name)
    return f'<svg class="ico" aria-hidden="true"><use href="#b-{name}"/></svg>'


def long_date(iso, lang):
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {MONTHS['pl'][d.month - 1]} {d.year}" if lang == "pl" else f"{MONTHS['en'][d.month - 1]} {d.day}, {d.year}"


def short_date(iso, lang):
    d = dt.date.fromisoformat(iso)
    return d.strftime("%d.%m.%Y") if lang == "pl" else d.isoformat()


def mb(n, lang):
    s = f"{n / 1048576:.1f}"
    return (s.replace(".", ",") if lang == "pl" else s) + " MB"


T = {
    "pl": {
        "html_lang": "pl", "prefix": "", "other": "/en/", "privacy_url": "/prywatnosc/",
        "title": "Vitalio: aplikacja do wyników badań, leków i wizyt na Androida",
        "desc": "Bezpłatna aplikacja zdrowotna na Androida: wyniki badań z wykresami, wizyty, leki i suplementy. Bez internetu i bez konta, dane zostają na telefonie.",
        "seo_keywords": "aplikacja zdrowotna, wyniki badań, wyniki badań krwi, historia zdrowia, dzienniczek zdrowia, przypomnienie o lekach, suplementy, terminarz wizyt, płodność, Android, offline",
        "skip": "Przejdź do treści", "nav": [("#galeria", "Wygląd"), ("#funkcje", "Funkcje"), ("#prywatnosc", "Prywatność"), ("#bezpieczenstwo", "Bezpieczeństwo"), ("#pobierz", "Pobierz"), ("#instalacja", "Instalacja", "m"), ("#aktualizacja", "Aktualizacja", "m"), ("#faq", "FAQ", "m"), ("#opinie", "Opinie", "m"), ("#wersje", "Wersje"), ("#o-projekcie", "O projekcie", "m"), ("#wesprzyj", "Wesprzyj autora", "m")],
        "menu": "Menu", "theme": "Przełącz motyw jasny lub ciemny", "lang_label": "Język: polski. Przejdź do wersji angielskiej",
        "pill": "Android · Twoje osobiste centrum zdrowia", "h1a": "Twoje zdrowie.", "h1b": "Twoje dane.",
        "lead": "Wyniki badań, wizyty, leki, profilaktyka i styl życia w jednym miejscu, tylko na Twoim telefonie.",
        "env_inapp": "Otwierasz stronę w aplikacji Facebooka, Messengera lub Instagrama. Po kliknięciu „Pobierz” pojawi się pytanie o otwarcie innej aplikacji: wybierz „Kontynuuj”, wtedy ruszy pobieranie. Możesz też otworzyć stronę w Chrome: ⋮ > Otwórz w przeglądarce.",
        "env_ios": "Vitalio działa na razie tylko na Androidzie. Na iPhonie i iPadzie pliku APK nie da się zainstalować.",
        "env_ios_ask": "Czekasz na wersję na iPhone'a? Daj znać", "env_ios_subj": "Vitalio na iPhone'a",
        "dl_hint": "Telefon zapyta o zgodę na instalację z pliku i może pokazać ostrzeżenie. To normalne poza Sklepem Play.",
        "cta": "Pobierz Vitalio {v}", "why": "Zobacz aplikację", "next_faq": "Dalej: częste pytania", "try": "Chcę wypróbować Vitalio", "fab": "Pobierz", "cta_meta": "Android {a}+ · APK {s} · Bezpłatnie", "cta_src": "Oficjalne wydanie z GitHuba", "how_install": "Jak zainstalować?",
        "perks": [("wifi-off", "Bez internetu"), ("user-round", "Bez konta"), ("cloud-off", "Bez chmury")],
        "shots_alt": {"wyniki": "Ekran wyników badań", "przeglad": "Ekran przeglądu Vitalio", "aktywnosc": "Ekran aktywności"},
        "dl_eyebrow": "Centrum pobierania", "dl_h": "Pobierz Vitalio", "dl_sub": "Najnowsza wersja, gotowa do instalacji. Bezpłatnie i bez zakładania konta.", "vh_eyebrow": "Wersje", "vh_sub": "Każda wersja z listą zmian. Do pobrania zawsze najnowsza.",
        "latest": "Najnowsza", "apk_release": "APK · Release", "dl_apk": "Pobierz APK", "whats_new": "Co nowego w tej wersji?",
        "size": "Rozmiar", "req": "Wymagania", "fmt": "Format", "sha": "SHA-256", "android": "Android {a} lub nowszy",
        "history": "Historia wydań", "dl_ver": "Pobierz wersję {v}", "install_link": "Jak zainstalować aplikację z pliku APK?",
        "verify_link": "Jak sprawdzić, że plik jest oryginalny?",
        "older_more": "Pokaż starsze wersje ({n})", "older_note": "Pobieraj zawsze najnowszą wersję: zawiera wszystkie poprawki, także bezpieczeństwa. Starszej wersji nie da się zainstalować na nowszą bez odinstalowania aplikacji, czyli bez utraty danych.",
        "f_eyebrow": "Funkcjonalności", "f_h": "Całe Twoje zdrowie w jednym miejscu.",
        "f_sub": "Moduły włączasz według potrzeb. Każdy działa w całości na telefonie.",
        "fd_h": "Wszystkie funkcje szczegółowo",
        "fdetails": [
            ("Start i personalizacja", ["Kreator pierwszego uruchomienia: profil, moduły, blokada", "Kartoteka w czytelnych kartach: dane podstawowe, alergie, rozpoznania, wzrok", "Moduły włączane i wyłączane w ustawieniach",
                                        "Kolejność i widoczność sekcji Przeglądu (przeciąganie)", "Motyw jasny, ciemny lub systemowy",
                                        "Dolny pasek ze skrótami w wolnych miejscach", "Pasek sekcji na długich ekranach: jedno stuknięcie do wybranej części Przeglądu, filarów, Stomatologii czy karty wyniku", "7 filarów zdrowia: edukacyjna „instrukcja obsługi człowieka”"]),
            ("Wyniki badań", ["Ok. 120 parametrów w 15 grupach, normy zależne od płci", "Zakres laboratoryjny i cel indywidualny (optimum)",
                              "Własne zakresy z wydruku laboratorium i własne parametry",
                              "Wskaźniki liczone automatycznie: HOMA-IR, TG/HDL, nie-HDL, TyG, AST/ALT, APRI, FIB-4, NLR i inne",
                              "Przeliczanie jednostek (np. mmol/l) z zachowaniem oryginału", "„Na co patrzymy”: karty kluczowych parametrów z wykresami", "VO₂max jako parametr z historią i wykresem",
                              "Wydruk dla lekarza: jedna kartka A4 w PDF z wykresem i historią", "Import i eksport CSV (Excel, Arkusze Google)"]),
            ("AI jako pomoc przy wpisywaniu", ["Zdjęcie wydruku z laboratorium albo recepty okularowej wysyłasz sam do dowolnego czatu AI (np. ChatGPT, Claude, Gemini)",
                                               "Aplikacja podaje gotowe polecenie, wklejasz odpowiedź i sprawdzasz podgląd przed zapisem",
                                               "Vitalio nie łączy się z AI: zdjęcia i czat obsługujesz samodzielnie"]),
            ("Terminy i sprawy", ["Kalendarz i lista terminów z wyszukiwarką", "Własne etykiety z kolorami, filtr po stuknięciu w legendę",
                                  "Karta wizyty: pytania do lekarza, rozpoznania, wyniki z tematu wizyty, udostępnianie tekstem",
                                  "Przypomnienia o stałych porach (wieczorem o jutrzejszych wizytach, rano o dzisiejszych) i 2 godziny przed wizytą, w nocy cisza", "Sprawy z terminami, wyszukiwaniem, sortowaniem i datą wykonania"]),
            ("Leki i suplementy", ["Dawki i pory dnia, zmiana dawki z historią, odstawienia", "Zapas w domu i na recepcie z prognozą końca",
                                   "Powiadomienie „czas na receptę” i „czas dokupić zapas”"]),
            ("Stomatologia, wzrok, aktywność, płodność", ["Cykliczne wizyty stomatologiczne z wyraźnym statusem i wymiana końcówki szczoteczki",
                                                          "Wzrok: oko prawe i lewe, rodzaj wady rozpoznany z liczb, wykresy w latach",
                                                          "Treningi: tempo, tętno, cel tygodniowy, podsumowania miesięcy",
                                                          "Płodność: parametry zależne od płci i badania opisowe"]),
            ("Dane i kopie", ["Kopia zapasowa JSON, opcjonalnie zaszyfrowana hasłem", "Automatyczna kopia raz w miesiącu do wybranego folderu",
                              "Punkty przywracania przed wczytaniem kopii", "Historia importów i eksportów, przypomnienie o kopii"]),
        ],
        "features": [
            ("flask-conical", "Wyniki badań", "Historia, wykresy, trendy i normy."),
            ("calendar-days", "Terminy", "Kalendarz wizyt i przypomnienia."),
            ("list-checks", "Sprawy", "Zadania i pytania do lekarzy."),
            ("heart-pulse", "Pomiary domowe", "Ciśnienie z tętnem, glukoza i masa ciała."),
            ("thermometer", "Dziennik objawów", "Objawy, nasilenie i statystyki."),
            ("file-text", "PDF dla lekarza", "Wyniki i pomiary z wybranego okresu."),
            ("pill", "Leki", "Dawkowanie i kontrola zapasów."),
            ("leaf", "Suplementy", "Twój plan suplementacji."),
            ("footprints", "Aktywność", "Treningi i monitorowanie postępów."),
            ("dna", "Płodność", "Monitoring i historia badań."),
            ("tooth", "Stomatologia", "Historia leczenia i profilaktyka."),
            ("eye", "Wzrok", "Recepty okularowe i wyniki badań."),
            ("book-open", "Filary zdrowia", "Holistyczne podejście do profilaktyki."),
        ],
        "p_eyebrow": "Bezpieczeństwo na pierwszym miejscu", "p_h": "Twoje dane należą do Ciebie.",
        "p_lead": "Twoje dane nie opuszczają telefonu, chyba że świadomie zrobisz kopię albo coś udostępnisz.",
        "p_sub": "Vitalio nie ma serwera ani konta. Nie ma też uprawnienia do internetu, więc nie może niczego wysłać.",
        "privacy": [
            ("wifi-off", "Działa bez internetu", "Aplikacja nie ma uprawnienia do sieci: korzystasz z niej niezależnie od połączenia."),
            ("shield-check", "Prywatność od podstaw", "Dane zdrowotne przechowywane lokalnie na urządzeniu, bez chmury Androida."),
            ("user-round", "Bez rejestracji", "Nie potrzebujesz konta ani logowania do zewnętrznego serwisu."),
            ("fingerprint", "Ochrona dostępu", "Opcjonalna blokada odciskiem palca lub PIN-em telefonu."),
            ("database-backup", "Kontrola nad danymi", "Samodzielnie tworzysz i przywracasz kopie zapasowe, także zaszyfrowane hasłem."),
            ("sliders-horizontal", "Personalizacja", "Dopasuj moduły i wygląd do swoich potrzeb."),
        ],
        "s_eyebrow": "Konkrety", "s_h": "Zabezpieczenia, które da się sprawdzić.",
        "s_sub": "Opisujemy tylko to, co faktycznie jest w opublikowanej wersji aplikacji.",
        "security": [
            ("wifi-off", "Brak uprawnienia do internetu", "Widać to na liście uprawnień przed instalacją. Aplikacja technicznie nie może niczego wysłać."),
            ("fingerprint", "Silna blokada dostępu", "Odcisk palca, twarz albo PIN, wzór lub hasło telefonu. Gdy włączysz ochronę dostępu w Vitalio, telefon musi mieć ustawioną blokadę ekranu."),
            ("file-lock", "Szyfrowane kopie zapasowe", "Opcjonalnie hasłem: AES-256-GCM, klucz z hasła przez PBKDF2 (600 000 iteracji)."),
            ("archive-restore", "Punkty przywracania", "Przed wczytaniem kopii aplikacja zapisuje bieżący stan i pozwala do niego wrócić."),
            ("bell-off", "Dyskretne powiadomienia", "Na zablokowanym ekranie widać tylko „Masz przypomnienie”, bez treści."),
            ("badge-check", "Jeden podpis od pierwszej wersji", "Każda wersja jest podpisana tym samym certyfikatem, a przy każdej podajemy sumę SHA-256 pliku."),
        ],
        "verify_h": "Sprawdź plik przed instalacją.",
        "verify_t": "Przy każdej wersji podajemy sumę SHA-256 pliku. Wszystkie wersje są podpisane tym samym certyfikatem (SHA-256): ",
        "v_h": "Zobacz w ruchu", "v_sub": "Krótkie nagrania na danych przykładowych, bez dźwięku. Film wczytuje się dopiero po stuknięciu.", "v_play": "Odtwórz film: ",
        "videos": [("przeglad", "Przegląd dnia"), ("wynik-wykres", "Nowy wynik i wykres"), ("raport-pdf", "Raport PDF dla lekarza"), ("wizyta", "Wizyta i pytania do lekarza"),
                   ("karta-ratunkowa", "Karta ratunkowa z kodem QR"), ("pomiary", "Pomiary domowe"), ("leki", "Leki i zapasy")],
        "shot_prefix": "Zrzut ekranu aplikacji Vitalio: ", "g_eyebrow": "Galeria", "g_h": "Zobacz, jak wygląda.", "g_sub": "Zrzuty ekranu z aplikacji na danych przykładowych.",
        "g_all": "Pokaż wszystkie zrzuty ({n})", "g_less": "Pokaż mniej",
        "gallery": [("przeglad", "Przegląd"), ("wyniki", "Wyniki badań"), ("pomiary", "Pomiary domowe"), ("raport-pdf", "Raport PDF dla lekarza"),
                    ("parametr", "Wykres parametru"), ("na-co-patrzymy", "Na co patrzymy: wykresy"), ("terminy", "Kalendarz"), ("cisnienie", "Ciśnienie i tętno"), ("objawy", "Dziennik objawów"),
                    ("terminy-lista", "Terminy, motyw ciemny"), ("sprawy", "Sprawy"), ("leki", "Leki i zapasy"), ("wzrok", "Wzrok"),
                    ("aktywnosc", "Aktywność"), ("kopie", "Kopie i historia"), ("przeglad-ciemny", "Przegląd, motyw ciemny"), ("ustawienia", "Ustawienia"), ("blokada", "Odblokowanie dostępu")],
        "i_eyebrow": "Instalacja", "i_h": "Instalacja i aktualizacja.",
        "i_sub": "Vitalio nie pochodzi ze Sklepu Play, dlatego instalujesz go z pliku APK. To zajmuje minutę.",
        "install_h": "Pierwsza instalacja",
        "install": [
            ("Pobierz plik APK", "Stuknij „Pobierz APK” na telefonie z Androidem 8.0 lub nowszym."),
            ("Otwórz pobrany plik", "Z powiadomienia o pobraniu albo z folderu Pobrane."),
            ("Zezwól na instalację z nieznanych źródeł", "(tzn. spoza sklepu Google Play). Android zapyta o zgodę dla przeglądarki lub menedżera plików; na starszych Xiaomi przełącznik nazywa się „Nieznane źródła”. Zgoda dotyczy tylko tej aplikacji, możesz ją potem wyłączyć."),
            ("Zainstaluj", "Jeśli Google Play Protect zaproponuje skanowanie, wybierz „Skanuj aplikację”, a potem „Zainstaluj”. Gdyby Play Protect ostrzegł, że aplikacja jest szkodliwa, przerwij instalację i napisz do nas."),
        ],
        "update_h": "Aktualizacja", "upd_whatsnew": "Zobacz, co nowego w wersjach",
        "update": [
            ("Zrób kopię zapasową", "Ustawienia > Bezpieczeństwo i dane > Kopia zapasowa i import/eksport. Dobrze trzymać ją poza telefonem."),
            ("Pobierz nowszą wersję", "Vitalio nie aktualizuje się samo: nowe wersje są zawsze na tej stronie. Z tego powodu musisz samodzielnie pilnować i sprawdzać, czy jest nowsza wersja aplikacji."),
            ("Zainstaluj na obecną", "Wybierz „Aktualizuj”. Nie odinstalowuj starej wersji: dane zostają na miejscu."),
        ],
        "update_note": "Każda wersja jest podpisana tym samym kluczem, więc instaluje się na poprzednią bez utraty danych.",
        "faq_eyebrow": "FAQ", "faq_h": "Częste pytania.",
        "faq": [
            ("Dlaczego Vitalio nie ma w Sklepie Play?", ["Ze względów bezpieczeństwa. Brakowało nam aplikacji, która nie potrzebuje konta, serwerów Google ani w ogóle internetu.", "Vitalio jest bezpłatny i niezależny: pobranie z tej strony nie wymaga konta Google ani zgody na dodatkowe usługi."]),
            ("Czy ta strona mnie śledzi?", ["Strona: nie śledzi. Liczymy tylko anonimowe odwiedziny i kliknięcia „Pobierz” (narzędzie Umami), bez ciasteczek i bez danych, które pozwalają Cię rozpoznać.", "Aplikacja to osobna sprawa: działa w pełni offline, nie ma uprawnienia do internetu i nie wysyła żadnych statystyk ani danych."]),
            ("Czy instalacja z pliku APK jest bezpieczna?", ["Tak, jeśli pobierasz plik z tej strony i sprawdzisz, że jest oryginalny. Przy każdej wersji podajemy sumę SHA-256, a wszystkie wersje są podpisane jednym certyfikatem. Android sam pilnuje, żeby aktualizacja pochodziła od tego samego wydawcy. Vitalio jest też zarejestrowany w programie weryfikacji deweloperów Androida prowadzonym przez Google, a jego certyfikat ma tam status zweryfikowanego.", "Przy instalacji Google Play Protect może zaproponować skanowanie, bo Vitalio nie pochodzi ze Sklepu Play. Wybierz „Skanuj aplikację”: po chwili pojawi się „Ta aplikacja wygląda bezpiecznie” i przycisk „Zainstaluj”. Część telefonów, np. Xiaomi, sprawdza aplikację także własnym skanerem.", "Jeśli Play Protect albo skaner telefonu ostrzeże, że aplikacja jest szkodliwa, nie instaluj jej i napisz do nas: oryginalny plik z tej strony takiego ostrzeżenia nie powinien wywołać."]),
            
            ("Z jakich uprawnień systemowych korzysta aplikacja?", [
                "Jedyne uprawnienie, o które Vitalio prosi, to powiadomienia: do przypomnień o wizytach, lekach i kopii zapasowej. Zgoda jest opcjonalna i możesz ją zmienić w ustawieniach telefonu (Aplikacje, Vitalio, Uprawnienia).",
                "Pozostałe uprawnienia są techniczne i nie wymagają zgody: odcisk palca do blokady aplikacji, wznowienie przypomnień po restarcie telefonu i krótkie zadania w tle, np. kopia automatyczna. Vitalio nie ma uprawnienia do internetu, aparatu, kontaktów ani lokalizacji, a pliki zapisuje tylko tam, gdzie sam wskażesz."]),
            ("Czy Vitalio jest darmowy?", ["Tak. Vitalio jest bezpłatny: bez konta, subskrypcji i płatnych funkcji.", "Jeśli aplikacja Ci się przydaje, możesz dobrowolnie wesprzeć autora. Link znajdziesz w sekcji wsparcia na tej stronie i w aplikacji."]),
            ("Czy mogę przygotować PDF dla lekarza?", ["Tak. W Wynikach wybierasz okres i parametry ważne na daną wizytę, np. tarczycę i lipidy: Vitalio tworzy PDF z zestawieniem oraz wykresem i historią każdego parametru. W Pomiarach domowych podobnie: ciśnienie z tętnem, glukoza i masa ciała z wybranego okresu, ze statystykami i wszystkimi wpisami.", "Raport powstaje w telefonie, bez internetu. Zapisujesz go w wybranym miejscu albo udostępniasz, np. lekarzowi. Plik nie jest szyfrowany, więc przekazuj go tylko zaufanym osobom."]),
            ("Czy aplikacja wysyła gdzieś moje dane?", ["Nie. Vitalio nie ma uprawnienia do internetu, więc technicznie nie może niczego wysłać. Dane opuszczają telefon tylko wtedy, gdy sam zapiszesz kopię albo udostępnisz plik."]),
            ("Czy muszę korzystać z czatu AI?", ["Nie. Wszystkie wyniki możesz wpisać ręcznie, a cała aplikacja działa bez AI i bez internetu. Import przez czat AI to tylko szybszy sposób na przepisanie długiego wydruku."]),
            ("Co z importem wyników przez czat AI?", ["To opcja: aplikacja podaje gotowe polecenie, a zdjęcie wydruku wysyłasz sam do wybranego czatu AI (np. ChatGPT, Claude, Gemini). Wtedy obowiązują zasady tego serwisu, a do Vitalio wklejasz gotowy wynik.", "Przed wysłaniem zakryj albo zamaż imię i nazwisko, PESEL, adres, numer zlecenia oraz kody kreskowe i QR. Najlepiej, żeby na zdjęciu była sama tabela wyników."]),
            ("Jak przenieść dane na nowy telefon?", ["Zrób kopię zapasową (Ustawienia > Bezpieczeństwo i dane > Kopia zapasowa i import/eksport), przenieś plik na nowy telefon, zainstaluj Vitalio i wybierz „Wczytaj kopię zapasową” albo później „Przywróć z kopii”. Kopię możesz zaszyfrować hasłem."]),
            ("Co, jeśli zgubię telefon albo się zepsuje?", ["Dane są tylko w telefonie, bez chmury i konta, więc odzyskasz je wyłącznie z kopii zapasowej zapisanej poza telefonem, np. na Dysku Google.", "Dlatego warto włączyć automatyczną kopię co miesiąc (Ustawienia > Kopia zapasowa i import/eksport > Wybierz folder). Na nowym telefonie wczytasz ją przy pierwszym uruchomieniu."]),
            ("Czy Vitalio aktualizuje się automatycznie?", ["Nie. Vitalio działa offline i nie sprawdza aktualizacji. Nowe wersje pobierzesz z vitalio-app.com i zainstalujesz na obecną, bez utraty danych.", "Żeby wiedzieć o nowej wersji, obserwuj kanał Vitalio w WhatsAppie albo profil na Facebooku (linki w sekcji Wersje i w aplikacji: Ustawienia > O aplikacji)."]),
            ("Dlaczego przypomnienia nie przychodzą?", ["Sprawdź, czy w Vitalio są włączone powiadomienia (Ustawienia > Zdrowie > Powiadomienia) i czy telefon na nie zezwala. Od wersji 1.13.0 przypomnienia przychodzą o stałych porach: wieczorem o jutrzejszych wizytach, rano o dzisiejszych i o kończących się zapasach, a także 2 godziny przed wizytą; w nocy (od 22:00 do pory porannej) nic nie przychodzi.", "Część telefonów mocno oszczędza baterię i wstrzymuje zadania w tle. Na Xiaomi, Redmi i POCO włącz dla Vitalio Autostart, a w oszczędzaniu baterii wybierz „Bez ograniczeń” (Ustawienia telefonu > Aplikacje > Vitalio). Na innych telefonach wyłącz dla Vitalio optymalizację baterii. Od wersji 1.13.1 Vitalio na takich telefonach sam to podpowiada i ma przycisk do ustawień aplikacji."]),
            ("Czy jest wersja na iPhone'a?", ["Na razie nie. Obecnie Vitalio działa tylko na Androidzie 8.0 lub nowszym.", "Jeśli czekasz na wersję na iPhone'a, napisz na kontakt@vitalio-app.com. Każdy taki głos pomaga zdecydować, czy ją zrobić."]),
            ("Czy mogę dodać wyniki innej osoby, np. dziecka?", ["Jeszcze nie. Profile rodzinne, w tym profil dziecka, są w planach.", "Śledź aktualizacje na tej stronie albo na profilu Vitalio na Facebooku: facebook.com/myVitalioApp."]),
            ("Nie mogę odblokować aplikacji. Co zrobić?", ["Vitalio nie ma osobnego hasła: korzysta z blokady telefonu. Gdy odcisk palca nie działa, na ekranie blokady stuknij „Użyj PIN-u lub wzoru telefonu”.", "Jeśli w telefonie nie ma już blokady ekranu, Vitalio pokaże komunikat i przycisk „Ustawienia blokady ekranu”. Po jej ustawieniu odblokujesz aplikację."]),
            ("Jak zgłosić błąd albo zaproponować zmianę?", ["W aplikacji: Ustawienia > Zgłoś problem lub pomysł. Wybierasz rodzaj zgłoszenia, opisujesz, co się stało, a Vitalio przygotuje wiadomość e-mail do wysłania z Twojej poczty. Możesz dołączyć informacje techniczne (wersja aplikacji, Androida i model telefonu), bez danych o zdrowiu.", "Możesz też napisać bezpośrednio na kontakt@vitalio-app.com."]),
            ("Czy Vitalio stawia diagnozy?", ["Nie. Vitalio porządkuje wpisane przez Ciebie informacje i pomaga przygotować się do wizyty. Nie stawia diagnoz, nie dobiera leczenia i nie zastępuje porady lekarza."]),
        ],
        "made_h": "Jak powstaje Vitalio", "made_formula": ["AI", "automatyzacja", "nadzór człowieka"],
        "made_sub": "Kod, projekt i wydania wspiera sztuczna inteligencja i automatyzacja. Każdą decyzję, test i wersję zatwierdza człowiek.",
        "made": [
            ("brand:claude", "Claude", "Kod aplikacji i strony, testy, audyt bezpieczeństwa", "claude"),
            ("icon:palette", "ChatGPT", "Design, identyfikacja wizualna i UX", "gpt"),
            ("brand:github", "GitHub", "Kod, wersje, pliki do pobrania i automatyczne wydania (testy przy każdej zmianie)", "github"),
            ("brand:netlify", "Netlify", "Hosting tej strony", "netlify"),
            ("icon:user-check", "Człowiek", "Pomysł, decyzje, testy na telefonie i akceptacja każdej wersji", "human"),
        ],
        "tip_hint": "Stuknij lub najedź, aby zobaczyć rolę.",
        "r_eyebrow": "Opinie", "r_h": "Co mówią użytkownicy.", "r_h_creator": "Od twórcy.",
        "r_empty_h": "Opinie pojawią się wkrótce",
        "r_genuine": "Publikujemy wyłącznie prawdziwe opinie, za zgodą ich autorów.", "r_creator": "Twórca aplikacji", "r_stars": "Ocena: {n} na 5",
        "r_empty": "Vitalio dopiero trafia do pierwszych osób. Publikujemy wyłącznie prawdziwe opinie, za zgodą ich autorów.",
        "rf_h": "Podziel się opinią", "rf_rating": "Ocena", "rf_stars": ["1 gwiazdka", "2 gwiazdki", "3 gwiazdki", "4 gwiazdki", "5 gwiazdek"],
        "rf_text": "Twoja opinia", "rf_text_ph": "Co Ci się podoba, czego brakuje?", "rf_name": "Autor", "rf_name_ph": "Imię lub pseudonim (opcjonalnie)",
        "rf_consent": "Zgadzam się na opublikowanie opinii z podpisem na tej stronie.", "rf_optional": "opcjonalnie",
        "rf_send": "Wyślij opinię", "rf_note": "Opinie czytamy przed publikacją. Nie podawaj danych o zdrowiu ani danych kontaktowych.",
        "rf_bot": "Nie wypełniaj tego pola",
        "ty_title": "Dziękujemy za opinię: Vitalio", "ty_h": "Dziękujemy!", "ty_p": "Opinia dotarła. Przeczytamy ją przed publikacją.", "ty_back": "Wróć na stronę",
        "perm_alts": ["Uprawnienia aplikacji: dostęp tylko do powiadomień", "Dodatkowe uprawnienia producenta telefonu: wszystkie wyłączone"], "scan_alts": ["Play Protect: zalecane skanowanie aplikacji", "Play Protect: ta aplikacja wygląda bezpiecznie", "Skaner producenta telefonu: bezpieczna"], "sup_h": "Wesprzyj autora", "sup_opt": "dobrowolne", "pay_l": "Metody płatności w buycoffee.to: BLIK, karta Visa lub Mastercard, Google Pay, Apple Pay, przelew online", "pay_card": "karta", "pay_tr": "przelew", "sup_t": "Vitalio jest bezpłatne, bez kont i bez wysyłania danych. Jeśli Ci pomaga, możesz dobrowolnie postawić autorowi kawę.", "sup_btn": "Postaw kawę", "a_eyebrow": "O projekcie", "a_h": "Skąd Vitalio?",
        "about": ["Vitalio powstał jako prywatny projekt: wyniki badań, wizyty, leki i profilaktyka miały być w jednym miejscu, bez kont i chmury. Z czasem urósł do pełnej aplikacji, którą udostępniamy bezpłatnie.",
                  "Skąd nazwa? Vitalio to „vital” (życie, zdrowie) i I/O, czyli input/output z języka programistów: Ty wpisujesz wyniki, wizyty i pomiary, a aplikacja układa je w wykresy, zestawienia i raporty. Wszystko na Twoim telefonie.",
                  "Aplikacja porządkuje informacje i pomaga przygotować się do wizyty. Nie stawia diagnoz i nie zastępuje porady lekarza."],
        "f_slogan": "Twoje zdrowie. Twoje dane.", "f_links": [("/start/", "Samouczek"), ("/prywatnosc/", "Prywatność"), ("/#wersje", "Wersje"), ("/#o-projekcie", "O projekcie"), ("/#wesprzyj", "Wesprzyj autora")],
        "f_disc": "Vitalio służy do porządkowania informacji o zdrowiu, które wpisujesz. Nie stawia diagnoz i nie zastępuje porady lekarza. Android jest znakiem towarowym Google LLC. Claude, ChatGPT, GitHub, Netlify, BLIK, Visa, Mastercard, Google Pay i Apple Pay są znakami towarowymi ich właścicieli; strona nie jest z nimi powiązana ani przez nie wspierana.",
        "pp_title": "Polityka prywatności: Vitalio", "pp_h": "Polityka prywatności",
    },
    "en": {
        "html_lang": "en", "prefix": "/en", "other": "/", "privacy_url": "/en/privacy/",
        "title": "Vitalio: lab results, medicines and appointments app for Android",
        "desc": "Free Android health app: lab results with charts, appointments, medicines and supplements. Works offline, no account, your data stays on your phone.",
        "seo_keywords": "health app, lab results, blood test tracker, personal health record, medication reminder, supplements, appointment tracker, fertility, Android, offline",
        "skip": "Skip to content", "nav": [("#gallery", "Screenshots"), ("#features", "Features"), ("#privacy", "Privacy"), ("#security", "Security"), ("#download", "Download"), ("#install", "Installation", "m"), ("#updating", "Updating", "m"), ("#faq", "FAQ", "m"), ("#reviews", "Reviews", "m"), ("#versions", "Versions"), ("#about", "About", "m"), ("#support", "Support the author", "m")],
        "menu": "Menu", "theme": "Toggle light or dark theme", "lang_label": "Language: English. Switch to Polish",
        "pill": "Android · Personal Health Manager", "h1a": "Your health.", "h1b": "Your data.",
        "lead": "Your personal health hub. Lab results, appointments, medicines, prevention and lifestyle in one place.",
        "env_inapp": "You are viewing this page inside Facebook, Messenger or Instagram. After tapping “Download” you will be asked to open another app: choose “Continue” to start the download. You can also open the page in Chrome: ⋮ > Open in browser.",
        "env_ios": "Vitalio is available only for Android for now. APK files cannot be installed on iPhone or iPad.",
        "env_ios_ask": "Waiting for an iPhone version? Let us know", "env_ios_subj": "Vitalio for iPhone",
        "dl_hint": "Your phone will ask for permission to install from a file and may show a warning. That is normal outside the Play Store.",
        "cta": "Download Vitalio {v}", "why": "See the app", "next_faq": "Next: frequently asked questions", "try": "I want to try Vitalio", "fab": "Download", "how_install": "How to install?", "cta_meta": "Android {a}+ · APK {s} · Free", "cta_src": "Official release on GitHub",
        "perks": [("wifi-off", "No internet required"), ("user-round", "No account"), ("cloud-off", "No cloud")],
        "shots_alt": {"wyniki": "Lab results screen", "przeglad": "Vitalio overview screen", "aktywnosc": "Activity screen"},
        "dl_eyebrow": "Download center", "dl_h": "Download Vitalio", "dl_sub": "The latest version, ready to install. Free, no account needed.", "vh_eyebrow": "Versions", "vh_sub": "Every version with its changes. Only the latest one is offered for download.",
        "latest": "Latest", "apk_release": "APK · Release", "dl_apk": "Download APK", "whats_new": "What's new in this version?",
        "size": "Size", "req": "Requires", "fmt": "Format", "sha": "SHA-256", "android": "Android {a} or newer",
        "history": "Release history", "dl_ver": "Download version {v}", "install_link": "How to install an app from an APK file?",
        "verify_link": "How to check the file is genuine?",
        "older_more": "Show older versions ({n})", "older_note": "Always download the latest version: it includes all fixes, including security ones. An older version cannot be installed over a newer one without uninstalling the app, which deletes your data.",
        "f_eyebrow": "Features", "f_h": "All your health in one place.",
        "f_sub": "Turn on the modules you need. Everything runs entirely on your phone.",
        "fd_h": "All features in detail",
        "fdetails": [
            ("Setup and personalisation", ["First-run wizard: profile, modules, lock", "Medical record in clear cards: basics, allergies, diagnoses, vision", "Turn modules on and off in settings",
                                           "Order and visibility of Overview sections (drag and drop)", "Light, dark or system theme",
                                           "Bottom bar with shortcuts in free spots", "Section bar on long screens: one tap to the part of the Overview, pillars, Dental care or result details you need", "7 health pillars: an educational “human user manual”"]),
            ("Lab results", ["About 120 parameters in 15 groups, sex-specific ranges", "Lab range and personal target (optimum)",
                             "Custom ranges from your lab printout and custom parameters",
                             "Automatically calculated indices: HOMA-IR, TG/HDL, non-HDL, TyG, AST/ALT, APRI, FIB-4, NLR and more",
                             "Unit conversion (e.g. mmol/l) keeping the original value", "Key parameters: cards with charts", "VO₂max as a parameter with history and chart",
                             "For your doctor: a one-page A4 PDF with chart and history", "CSV import and export (Excel, Google Sheets)"]),
            ("AI as a data-entry helper", ["You send a photo of a lab printout or glasses prescription to any AI chat yourself (e.g. ChatGPT, Claude, Gemini)",
                                           "The app gives you a ready prompt; paste the answer and check the preview before saving",
                                           "Vitalio never connects to AI: you handle the photos and the chat"]),
            ("Appointments and to-dos", ["Calendar and appointment list with search", "Custom coloured labels, filter by tapping the legend",
                                         "Visit card: questions for the doctor, diagnoses, related results, share as text",
                                         "Reminders at fixed times (evening for tomorrow's visits, morning for today's) and 2 hours before a visit, quiet at night", "To-dos with due dates, search, sorting and completion date"]),
            ("Medicines and supplements", ["Doses and times of day, dose changes with history, discontinuation", "Stock at home and on prescription with end forecast",
                                           "“Time for a prescription” and “time to restock” notifications"]),
            ("Dental, vision, activity, fertility", ["Recurring dental visits with a clear status and toothbrush head replacement",
                                                     "Vision: right and left eye, refractive error recognised from the numbers, charts over the years",
                                                     "Workouts: pace, heart rate, weekly goal, monthly summaries",
                                                     "Fertility: sex-specific parameters and descriptive tests"]),
            ("Data and backups", ["JSON backup, optionally password-encrypted", "Automatic monthly backup to a folder you choose",
                                  "Restore points before loading a backup", "Import and export history, backup reminder"]),
        ],
        "features": [
            ("flask-conical", "Lab results", "History, charts, trends and ranges."),
            ("calendar-days", "Appointments", "Visit calendar and reminders."),
            ("list-checks", "To-dos", "Tasks and questions for your doctors."),
            ("heart-pulse", "Home readings", "Blood pressure with pulse, glucose and weight."),
            ("thermometer", "Symptom diary", "Symptoms, severity and statistics."),
            ("file-text", "PDF for your doctor", "Results and readings for a chosen period."),
            ("pill", "Medicines", "Dosage and stock tracking."),
            ("leaf", "Supplements", "Your supplement plan."),
            ("footprints", "Activity", "Workouts and progress."),
            ("dna", "Fertility", "Monitoring and test history."),
            ("tooth", "Dental care", "Treatment history and prevention."),
            ("eye", "Vision", "Glasses prescriptions and eye exams."),
            ("book-open", "Health pillars", "A holistic approach to prevention."),
        ],
        "p_eyebrow": "Privacy first", "p_h": "Your data belongs to you.",
        "p_lead": "Your data never leaves your phone, unless you choose to back it up or share it.",
        "p_sub": "Vitalio has no server and no account. It doesn't even have the internet permission, so it can't send anything.",
        "privacy": [
            ("wifi-off", "Works offline", "The app has no network permission: use it regardless of your connection."),
            ("shield-check", "Private by design", "Health data is stored locally on your device, without Android cloud backup."),
            ("user-round", "No sign-up", "No account and no login to any external service."),
            ("fingerprint", "Access protection", "Optional lock with fingerprint or phone PIN."),
            ("database-backup", "You control your data", "Create and restore backups yourself, optionally password-encrypted."),
            ("sliders-horizontal", "Personalisation", "Choose the modules and look that suit you."),
        ],
        "s_eyebrow": "Specifics", "s_h": "Safeguards you can verify.",
        "s_sub": "We only describe what is actually in the published version of the app.",
        "security": [
            ("wifi-off", "No internet permission", "Visible in the permission list before you install. The app technically can't send anything."),
            ("fingerprint", "Strong access lock", "Fingerprint, face, or your phone PIN, pattern or password. When you turn on access protection in Vitalio, your phone needs a screen lock."),
            ("file-lock", "Encrypted backups", "Optionally with a password: AES-256-GCM, key derived with PBKDF2 (600,000 iterations)."),
            ("archive-restore", "Restore points", "Before loading a backup the app saves the current state so you can go back."),
            ("bell-off", "Discreet notifications", "The lock screen shows only “You have a reminder”, without details."),
            ("badge-check", "One signature since the first version", "Every version is signed with the same certificate and lists its file's SHA-256 checksum."),
        ],
        "verify_h": "Check the file before installing.",
        "verify_t": "Every version lists the SHA-256 checksum of its file. All versions are signed with the same certificate (SHA-256): ",
        "v_h": "See it in motion", "v_sub": "Short recordings with sample data (Polish interface), no sound. A video loads only after you tap it.", "v_play": "Play video: ",
        "videos": [("przeglad", "Daily overview"), ("wynik-wykres", "New result and chart"), ("raport-pdf", "PDF report for your doctor"), ("wizyta", "Visit and questions for the doctor"),
                   ("karta-ratunkowa", "Emergency card with QR code"), ("pomiary", "Home readings"), ("leki", "Medicines and supply")],
        "shot_prefix": "Vitalio app screenshot: ", "g_eyebrow": "Gallery", "g_h": "See what it looks like.", "g_sub": "Screenshots from the app with sample data (Polish interface).",
        "g_all": "Show all screenshots ({n})", "g_less": "Show less",
        "gallery": [("przeglad", "Overview"), ("wyniki", "Lab results"), ("pomiary", "Home readings"), ("raport-pdf", "PDF report for your doctor"), ("parametr", "Parameter chart"), ("na-co-patrzymy", "Key parameters: charts"), ("terminy", "Calendar"), ("cisnienie", "Blood pressure and pulse"), ("objawy", "Symptom diary"), ("terminy-lista", "Appointments, dark theme"), ("sprawy", "To-dos"), ("leki", "Medicines and stock"), ("wzrok", "Vision"), ("aktywnosc", "Activity"), ("kopie", "Backups and history"), ("przeglad-ciemny", "Overview, dark theme"), ("ustawienia", "Settings"), ("blokada", "Unlocking access")],
        "i_eyebrow": "Installation", "i_h": "Install and update.",
        "i_sub": "Vitalio is not on Google Play, so you install it from an APK file. It takes a minute.",
        "install_h": "First install",
        "install": [
            ("Download the APK", "Tap “Download APK” on a phone with Android 8.0 or newer."),
            ("Open the downloaded file", "From the download notification or your Downloads folder."),
            ("Allow installs from unknown sources", "(that is, from outside the Google Play Store). Android asks for permission for your browser or file manager; on older Xiaomi phones the switch is called “Unknown sources”. It applies only to that app and you can turn it off later."),
            ("Install", "If Google Play Protect suggests a scan, choose “Scan app”, then “Install”. If Play Protect ever warns that the app is harmful, stop the installation and contact us."),
        ],
        "update_h": "Updating", "upd_whatsnew": "See what's new in each version",
        "update": [
            ("Make a backup", "Settings > Security and data > Backup and import/export. Keep it somewhere off the phone."),
            ("Download the newer version", "Vitalio doesn't update itself: new versions are always on this page. That's why you need to check for a newer version yourself."),
            ("Install over the current one", "Choose “Update”. Don't uninstall the old version: your data stays in place."),
        ],
        "update_note": "Every version is signed with the same key, so it installs over the previous one without losing data.",
        "faq_eyebrow": "FAQ", "faq_h": "Frequently asked questions.",
        "faq": [
            ("Why isn't Vitalio on Google Play?", ["For security. We were missing an app that needs no account, no Google servers and no internet at all.", "Vitalio is free and independent: downloading it here needs no Google account and no consent to extra services."]),
            ("Does this website track me?", ["The website: no tracking. We only count anonymous visits and “Download” clicks (with Umami), without cookies and without any data that could identify you.", "The app is separate: it works fully offline, has no internet permission and sends no statistics or data."]),
            ("Is installing from an APK file safe?", ["Yes, if you download it from this page and check it's genuine. Every version lists its SHA-256 checksum and all versions are signed with one certificate. Android itself makes sure updates come from the same publisher. Vitalio is also registered in Google's Android developer verification program, where its certificate is marked as verified.", "During installation, Google Play Protect may suggest a scan, because Vitalio is not from Google Play. Choose “Scan app”: after a moment you will see “This app looks safe” and an “Install” button. Some phones, e.g. Xiaomi, also check apps with their own scanner.", "If Play Protect or your phone's scanner warns that the app is harmful, don't install it and contact us: the original file from this page shouldn't trigger such a warning."]),
            
            ("Which system permissions does the app use?", [
                "The only permission Vitalio asks for is notifications, for reminders about visits, medicines and backups. It is optional and you can change it in your phone settings (Apps, Vitalio, Permissions).",
                "The other permissions are technical and need no consent: fingerprint for the app lock, restoring reminders after a phone restart and short background tasks such as the automatic backup. Vitalio has no internet, camera, contacts or location permission, and saves files only where you choose."]),
            ("Is Vitalio free?", ["Yes. Vitalio is free: no account, no subscription and no paid features.", "If the app helps you, you can voluntarily support the author. The link is in the support section on this page and in the app."]),
            ("Can I prepare a PDF for my doctor?", ["Yes. In Results you pick a period and the parameters that matter for the visit, for example thyroid and lipids: Vitalio creates a PDF with a summary plus a chart and history for each parameter. Home readings work the same way: blood pressure with pulse, glucose and weight for a chosen period, with statistics and every entry.", "The report is created on your phone, without internet. You save it where you choose or share it, for example with your doctor. The file is not encrypted, so share it only with people you trust."]),
            ("Does the app send my data anywhere?", ["No. Vitalio has no internet permission, so it technically can't send anything. Data leaves your phone only when you save a backup or share a file yourself."]),
            ("Do I have to use an AI chat?", ["No. You can enter all results manually, and the whole app works without AI and without the internet. Importing via an AI chat is just a faster way to copy a long printout."]),
            ("What about importing results via an AI chat?", ["It's optional: the app gives you a ready prompt and you send the photo of your printout to an AI chat of your choice (e.g. ChatGPT, Claude, Gemini). That service's terms apply, and you paste the finished result into Vitalio.", "Before sending, cover or blur your name, ID number, address, order number and any barcodes or QR codes. Ideally the photo shows only the results table."]),
            ("How do I move my data to a new phone?", ["Make a backup (Settings > Security and data > Backup and import/export), copy the file to the new phone, install Vitalio and choose “Load backup” (Wczytaj kopię zapasową), or later “Restore from backup” (Przywróć z kopii). You can encrypt the backup with a password."]),
            ("What if I lose my phone or it breaks?", ["Your data lives only on the phone, with no cloud or account, so you can only recover it from a backup saved off the phone, e.g. on Google Drive.", "That is why it is worth turning on the monthly automatic backup (Settings > Backup and import/export > Choose folder). On a new phone you load it on first launch."]),
            ("Does Vitalio update automatically?", ["No. Vitalio works offline and does not check for updates. Download new releases from vitalio-app.com and install them over the current version without losing data.", "To hear about new versions, follow the Vitalio WhatsApp channel or Facebook page (links in the Versions section and in the app: Settings > About)."]),
            ("Why don't reminders arrive?", ["Check that notifications are on in Vitalio (Settings > Health > Notifications) and that your phone allows them. Since version 1.13.0 reminders arrive at fixed times: in the evening for tomorrow's visits, in the morning for today's and for running-out stock, plus 2 hours before a visit; nothing arrives at night (from 22:00 until the morning time).", "Some phones save battery aggressively and pause background tasks. On Xiaomi, Redmi and POCO turn on Autostart for Vitalio and set battery saver to “No restrictions” (phone Settings > Apps > Vitalio). On other phones turn off battery optimisation for Vitalio. Since version 1.13.1 Vitalio shows this tip on such phones, with a button to the app settings."]),
            ("Is there an iPhone version?", ["Not yet. Currently Vitalio runs only on Android 8.0 or newer.", "If you are waiting for an iPhone version, write to kontakt@vitalio-app.com. Every message helps decide whether to build it."]),
            ("Can I add results for another person, e.g. my child?", ["Not yet. Family profiles, including a child profile, are planned.", "Follow updates on this website or on the Vitalio Facebook page: facebook.com/myVitalioApp."]),
            ("I can't unlock the app. What should I do?", ["Vitalio has no separate password: it uses the phone's lock. If the fingerprint does not work, tap “Use the phone's PIN or pattern” (Użyj PIN-u lub wzoru telefonu) on the lock screen.", "If the phone no longer has a screen lock, Vitalio shows a message and a “Screen lock settings” (Ustawienia blokady ekranu) button. Once you set it up, you can unlock the app."]),
            ("How do I report a bug or suggest a change?", ["In the app: Settings > Report a problem or idea (Zgłoś problem lub pomysł). Choose the type, describe what happened, and Vitalio prepares an email to send from your mail app. You can add technical details (app and Android version, phone model), with no health data.", "You can also write directly to kontakt@vitalio-app.com."]),
            ("Does Vitalio give diagnoses?", ["No. Vitalio organises the information you enter and helps you prepare for appointments. It does not diagnose, does not choose treatment and does not replace medical advice."]),
        ],
        "made_h": "How Vitalio is made", "made_formula": ["AI", "automation", "human oversight"],
        "made_sub": "Code, design and releases are supported by AI and automation. A human approves every decision, test and version.",
        "made": [
            ("brand:claude", "Claude", "App and website code, tests, security audit", "claude"),
            ("icon:palette", "ChatGPT", "Design, visual identity and UX", "gpt"),
            ("brand:github", "GitHub", "Code, versions, downloads and automated releases (tests on every change)", "github"),
            ("brand:netlify", "Netlify", "Hosting for this site", "netlify"),
            ("icon:user-check", "Human", "Idea, decisions, on-device testing and approval of every version", "human"),
        ],
        "tip_hint": "Tap or hover to see the role.",
        "r_eyebrow": "Reviews", "r_h": "What users say.", "r_h_creator": "From the creator.",
        "r_empty_h": "Reviews coming soon",
        "r_genuine": "We publish only genuine reviews, with their authors' consent.", "r_creator": "App creator", "r_stars": "Rating: {n} out of 5",
        "r_empty": "Vitalio is just reaching its first users. We publish only genuine reviews, with their authors' consent.",
        "rf_h": "Share your review", "rf_rating": "Rating", "rf_stars": ["1 star", "2 stars", "3 stars", "4 stars", "5 stars"],
        "rf_text": "Your review", "rf_text_ph": "What do you like, what's missing?", "rf_name": "Author", "rf_name_ph": "First name or nickname (optional)",
        "rf_consent": "I agree to my review being published with my signature on this site.", "rf_optional": "optional",
        "rf_send": "Send review", "rf_note": "We read reviews before publishing. Don't include health details or contact information.",
        "rf_bot": "Don't fill this in",
        "ty_title": "Thank you for your review: Vitalio", "ty_h": "Thank you!", "ty_p": "Your review has arrived. We'll read it before publishing.", "ty_back": "Back to the site",
        "perm_alts": ["App permissions: notifications only", "Phone maker's extra permissions: all off"], "scan_alts": ["Play Protect: recommended app scan", "Play Protect: this app looks safe", "Phone maker's scanner: safe"], "sup_h": "Support the author", "sup_opt": "voluntary", "pay_l": "Payment methods on buycoffee.to: BLIK, Visa or Mastercard card, Google Pay, Apple Pay, online transfer", "pay_card": "card", "pay_tr": "transfer", "sup_t": "Vitalio is free, with no accounts and no data sent anywhere. If it helps you, you can buy the author a coffee.", "sup_btn": "Buy a coffee", "a_eyebrow": "About", "a_h": "Why Vitalio?",
        "about": ["Vitalio started as a private project: lab results, appointments, medicines and prevention in one place, without accounts or cloud. It grew into a full app that we share for free.",
                  "Where does the name come from? Vitalio is “vital” (life, health) plus I/O, programmer shorthand for input/output: you enter results, appointments and readings, and the app arranges them into charts, summaries and reports. All on your phone.",
                  "The app organises information and helps you prepare for appointments. It does not diagnose and does not replace medical advice. The interface is currently in Polish."],
        "f_slogan": "Your health. Your data.", "f_links": [("/en/start/", "Tutorial"), ("/en/privacy/", "Privacy"), ("/en/#versions", "Versions"), ("/en/#about", "About"), ("/en/#support", "Support the author")],
        "f_disc": "Vitalio helps you organise the health information you enter. It does not diagnose and does not replace medical advice. Android is a trademark of Google LLC. Claude, ChatGPT, GitHub, Netlify, BLIK, Visa, Mastercard, Google Pay and Apple Pay are trademarks of their respective owners; this site is not affiliated with or endorsed by them.",
        "pp_title": "Privacy policy: Vitalio", "pp_h": "Privacy policy",
    },
}
IDS = {"pl": {"download": "pobierz", "reviews": "opinie", "security": "bezpieczenstwo", "features": "funkcje", "privacy": "prywatnosc", "versions": "wersje", "install": "instalacja", "verify": "weryfikacja", "about": "o-projekcie", "faq": "faq", "gallery": "galeria"},
       "en": {"download": "download", "reviews": "reviews", "security": "security", "features": "features", "privacy": "privacy", "versions": "versions", "install": "install", "verify": "verify", "about": "about", "faq": "faq", "gallery": "gallery"}}


def minify_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};:,>])\s*", r"\1", css)
    return css.replace(";}", "}").strip()


def minify_js(js):
    return "\n".join(l.strip() for l in js.splitlines() if l.strip() and not l.strip().startswith("//"))


CSS = minify_css((SRC / "style.css").read_text(encoding="utf-8"))
THEME_JS = minify_js((SRC / "theme-init.js").read_text(encoding="utf-8"))


def csp_hash(text):
    return "'sha256-" + base64.b64encode(hashlib.sha256(text.encode("utf-8")).digest()).decode() + "'"


ANALYTICS_FAQ = ("Czy ta strona mnie śledzi?", "Does this website track me?")


# Klipy pokazujące „optimum” (nagrane na 1.13.0) ukryte do czasu nowych nagrań Kropki na 1.13.2+ (analiza prawna 19.12.2026, publikacja 24.12.2026).
VIDEOS_HIDDEN = {"przeglad", "wynik-wykres", "raport-pdf"}


def faq_items(t):
    """FAQ; pytanie o statystyki tylko wtedy, gdy statystyki są włączone (UMAMI_ID), i zawsze na końcu (Janek 12.12.2026):
    pytania o aplikację mają pierwszeństwo. Ta sama kolejność w treści strony i w danych FAQPage."""
    items = [(q, a) for q, a in t["faq"] if UMAMI_ID or q not in ANALYTICS_FAQ]
    return [x for x in items if x[0] not in ANALYTICS_FAQ] + [x for x in items if x[0] in ANALYTICS_FAQ]


def umami_tag() -> str:
    """Skrypt Umami (tylko gdy ustawiony UMAMI_ID); bez ciasteczek, ruch liczony wyłącznie na domenie produkcyjnej."""
    if not UMAMI_ID:
        return ""
    return f'<script defer src="{UMAMI_SRC}" data-website-id="{UMAMI_ID}" data-domains="{UMAMI_DOMAIN}"></script>'


def head(lang, title, desc, path, alternate_pl, alternate_en, extra="", robots="index,follow,max-image-preview:large", preload_lcp=False, og=None):
    """<head>: CSS i inicjalizacja motywu inline (bez zasobów blokujących), kanoniczny adres, hreflang, Open Graph, Twitter."""
    og_img = f"{SITE}/assets/img/{'og.png' if lang == 'pl' else 'og-en.png'}?v=3"  # v=3 (20.12.2026, zrzut 1.13.2); v=2 (19.12.2026): nowy zrzut, komunikatory odświeżą podgląd
    og_alt = "Vitalio: Twoje zdrowie. Twoje dane." if lang == "pl" else "Vitalio: Your health. Your data."
    if og:  # własny obraz podglądu podstrony, np. samouczka: (plik w assets/img, opis)
        og_img, og_alt = f"{SITE}/assets/img/{og[0]}", og[1]
    lcp = ('<link rel="preload" as="image" href="/assets/img/shots/przeglad-360.webp" '
           'imagesrcset="/assets/img/shots/przeglad-240.webp 240w, /assets/img/shots/przeglad-360.webp 360w, /assets/img/shots/przeglad.webp 540w" imagesizes="(max-width: 900px) 168px, 230px" fetchpriority="high">') if preload_lcp else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="pl" href="{SITE}{alternate_pl}">
<link rel="alternate" hreflang="en" href="{SITE}{alternate_en}">
<link rel="alternate" hreflang="x-default" href="{SITE}{alternate_pl}">
<script>{THEME_JS}</script>
<link rel="preload" href="/assets/fonts/inter-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
{lcp}
<style>{CSS}</style>
<meta name="theme-color" content="#F5F6FA" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#10151F" media="(prefers-color-scheme: dark)">
<meta name="color-scheme" content="light dark">
<meta name="application-name" content="Vitalio">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Vitalio">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta property="og:locale" content="{'pl_PL' if lang == 'pl' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'pl' else 'pl_PL'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{og_img}">
<meta name="twitter:image:alt" content="{e(og_alt)}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/img/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<link rel="manifest" href="/site.webmanifest">
{umami_tag()}
{extra}
</head>"""


# Ostrzeżenie o nieaktualnej wersji (Janek 01.01.2027): linki z aplikacji mają utm_source=aplikacja i od 1.14.0 numer wersji
# w utm_campaign; app.js porównuje go z najnowszą wersją i pokazuje ten ukryty blok. Brak numeru = wersja sprzed 1.14.0.
OLD_VER = {
    "pl": {"known": "Wygląda na to, że masz starszą wersję Vitalio ({cur}). Najnowsza to {latest}.",
           "unknown": "Wygląda na to, że masz starszą wersję Vitalio. Najnowsza to {latest}.",
           "keep": "Aktualizacja instaluje się na obecną wersję i zachowuje Twoje dane.", "btn": "Pobierz aktualizację", "close": "Zamknij"},
    "en": {"known": "Looks like you have an older version of Vitalio ({cur}). The latest is {latest}.",
           "unknown": "Looks like you have an older version of Vitalio. The latest is {latest}.",
           "keep": "The update installs over your current version and keeps your data.", "btn": "Download update", "close": "Close"},
}


def old_version_notice(lang):
    o, v = OLD_VER[lang], LATEST["version"]
    return (f'<aside class="old-ver" id="old-ver" hidden data-latest="{v}" role="status" '
            f'data-known="{e(o["known"].replace("{latest}", v))}" data-unknown="{e(o["unknown"].replace("{latest}", v))}"><div class="wrap">'
            f'<span class="ibox ibox-sm">{icon("info")}</span><p><b class="ov-msg"></b> {e(o["keep"])}</p>'
            f'<a class="btn btn-primary ov-get" href="{T[lang]["prefix"]}/#{IDS[lang]["download"]}" data-umami-event="stara-wersja-pobierz">{e(o["btn"])}</a>'
            f'<button class="icon-btn ov-x" type="button" aria-label="{e(o["close"])}">{icon("x")}</button></div></aside>')


def header(lang, here):
    t = T[lang]
    p = t["prefix"]
    # Pozycje z "m" tylko w mobilnym pasku sekcji (desktop bez zmian).
    links = "".join(f'<a href="{p}/{n[0]}" data-sec="{n[0][1:]}"{" class=\"m-only\"" if len(n) > 2 else ""}>{e(n[1])}</a>' for n in t["nav"])
    # Strona główna: link do samouczka na końcu menu (Janek 28.12.2026), bez data-sec, bo to osobna podstrona.
    if here == "home":
        links += f'<a href="{TUTORIAL[lang]["path"]}" data-umami-event="samouczek-link" data-umami-event-miejsce="menu">{e(TUTORIAL[lang]["crumb"])}</a>'
    if here == "start":
        # Samouczek (UX Kropki 28.12.2026): zamiast 8 kotwic strony głównej krótkie menu z aktywnym „Samouczek”.
        sub = TUTORIAL[lang]["nav"]
        links = "".join(f'<a href="{h}"{" class=\"active\" aria-current=\"page\"" if h == TUTORIAL[lang]["path"] else ""}>{e(l)}</a>' for h, l in sub)
    other = t["other"] if here == "home" else ({"pl": "/en/start/", "en": "/start/"}[lang] if here == "start" else ("/prywatnosc/" if lang == "en" else "/en/privacy/"))
    # Desktop, strona główna: przycisk pobierania w przyklejonym pasku, widoczny po przewinięciu banera i ukryty w sekcji
    # Pobierz (Janek 31.12.2026; pokazuje go app.js). Pobiera od razu, z tym samym oknem pomocy instalacji.
    hdr_direct = (f'<a class="hdr-get" href="{dl_url(LATEST)}" data-umami-event="pobierz-apk" data-umami-event-miejsce="pasek" tabindex="-1" aria-hidden="true" aria-label="{e(t["fab"])}">'
                  f'{icon("download")}{e(t["fab"])}</a>') if here == "home" else ""
    cur_pl = ' aria-current="true"' if lang == "pl" else ""
    cur_en = ' aria-current="true"' if lang == "en" else ""
    return f"""<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="top"><div class="wrap">
<a class="brand" href="{p}/" aria-label="Vitalio"><img class="logo-light" src="/assets/img/logo-72.webp" alt="" width="36" height="36"><img class="logo-dark" src="/assets/img/logo-dark-72.webp" alt="" width="36" height="36">Vitalio</a>
<nav class="main" id="main-nav" aria-label="{e(t['menu'])}">{links}</nav>
<div class="hdr-tools">
<a class="lang" href="{other}" hreflang="{'en' if lang == 'pl' else 'pl'}" title="{e(t['lang_label'])}"><span{cur_pl}>PL</span> / <span{cur_en}>EN</span><span class="sr">: {e(t['lang_label'])}</span></a>
<button class="icon-btn" id="theme-btn" type="button" aria-label="{e(t['theme'])}" aria-pressed="false"><span class="t-moon">{icon('moon')}</span><span class="t-sun" hidden>{icon('sun')}</span></button>
<a class="hdr-dl" href="{p}/#{IDS[lang]['download']}" data-umami-event="naglowek-pobierz">{icon('download')}{e(t['fab'])}</a>
{hdr_direct}</div></div></header>
{old_version_notice(lang)}"""


# Podtytuł w stopce wg języka (marka: PL „Twoje osobiste centrum zdrowia”, EN „Personal Health Manager”) i e-mail kontaktowy
# widoczny bez szukania w polityce (Janek 30.12.2026).
FOOT = {
    "pl": {"sub": "Twoje osobiste centrum zdrowia", "contact": "Kontakt:", "nav": "Stopka"},
    "en": {"sub": "Personal Health Manager", "contact": "Contact:", "nav": "Footer"},
}


# Etykieta w przycisku pobierania w banerze, zielona jak sukces (Janek 30.12.2026).
FREE = {"pl": "Za darmo", "en": "Free"}


def footer(lang):
    t = T[lang]
    links = "".join(f'<a href="{h}">{e(l)}</a>' for h, l in t["f_links"]) + f'<a href="{t["prefix"]}/#{STAY_ID[lang]}" data-umami-event="stopka-kanaly">{e(STAY[lang]["footer"])}</a>'
    return f"""<footer><div class="wrap">
<img class="fl" src="/assets/img/logo-dark-112.webp" alt="" width="56" height="56" loading="lazy">
<p class="name">Vitalio</p><p class="slogan">{e(t['f_slogan'])}</p>
<p>© {dt.date.today().year} Vitalio · {e(FOOT[lang]["sub"])}</p>
<p class="f-contact">{e(FOOT[lang]["contact"])} <a href="mailto:{CONTACT}" data-umami-event="stopka-email">{CONTACT}</a></p>
<nav aria-label="{e(FOOT[lang]["nav"])}">{links}</nav>
<small>{e(t['f_disc'])}</small>
</div></footer>
<script src="/assets/app.js?v={STAMP}" defer></script>
</body></html>"""


def notes_html(r, lang, heading=True):
    n = r["notes"][lang]
    items = "".join(f"<li>{e(i)}</li>" for i in n["items"])
    h = f"<h4>{e(n['title'])}</h4>" if heading else ""
    return f'<div class="changes">{h}<ul>{items}</ul></div>'


def facts_html(r, lang):
    t = T[lang]
    return f"""<dl class="facts"><dt>{t['fmt']}</dt><dd>APK</dd><dt>{t['req']}</dt><dd>{e(t['android'].format(a=r['minAndroid']))}</dd>
<dt>{t['size']}</dt><dd>{mb(r['size'], lang)}</dd><dt>{t['sha']}</dt><dd><code>{r['sha256']}</code></dd></dl>"""


MOCKS = {
    "pl": {
        "h": "Tak wygląda instalacja krok po kroku", "note": "Napisy i wygląd okien mogą się nieco różnić w zależności od producenta telefonu (np. Samsung, Xiaomi) i wersji Androida.",
        "steps": [
            ("Pobrany plik", "Stuknij powiadomienie o pobraniu i wybierz „Otwórz”."),
            ("Zgoda na źródło", "Instalacja spoza sklepu Google Play: Android pyta o zgodę dla przeglądarki. Stuknij „Ustawienia”."),
            ("Zezwól i wróć", "Włącz „Zezwalaj z tego źródła” i wróć strzałką."),
            ("Zainstaluj", "Potwierdź „Zainstaluj”. Gotowe."),
            ("Play Protect", "Jeśli zaproponuje skanowanie: „Skanuj aplikację”, potem „Zainstaluj”. Ostrzeżenie o szkodliwej aplikacji: przerwij."),
        ],
        "m1": ("Pobieranie zakończone", "vitalio-{v}.apk · {s}", "Otwórz"),
        "m2": ("Ze względów bezpieczeństwa telefon nie może instalować nieznanych aplikacji z tego źródła.", "Anuluj", "Ustawienia"),
        "m3": ("Instalowanie nieznanych aplikacji", "Przeglądarka", "Zezwalaj z tego źródła"),
        "m4": ("Vitalio", "Chcesz zainstalować tę aplikację?", "Anuluj", "Zainstaluj"),
        "m5": ("Zalecane skanowanie aplikacji", "Play Protect nie zna tej aplikacji. Aby chronić urządzenie i dane, wyślij tę aplikację do Google na potrzeby skanowania pod kątem bezpieczeństwa.", "Nie instaluj aplikacji", "Skanuj aplikację"),
        "alt": "Ilustracja ekranu Androida",
    },
    "en": {
        "h": "What installation looks like, step by step", "note": "Wording and look of the dialogs may differ slightly depending on your phone maker (e.g. Samsung, Xiaomi) and Android version.",
        "steps": [
            ("Downloaded file", "Tap the download notification and choose “Open”."),
            ("Allow the source", "Installing from outside the Google Play Store: Android asks permission for your browser. Tap “Settings”."),
            ("Allow and go back", "Turn on “Allow from this source” and go back."),
            ("Install", "Confirm “Install”. Done."),
            ("Play Protect", "If it suggests a scan: “Scan app”, then “Install”. A warning about a harmful app: stop."),
        ],
        "m1": ("Download complete", "vitalio-{v}.apk · {s}", "Open"),
        "m2": ("For your security, your phone currently isn't allowed to install unknown apps from this source.", "Cancel", "Settings"),
        "m3": ("Install unknown apps", "Browser", "Allow from this source"),
        "m4": ("Vitalio", "Do you want to install this app?", "Cancel", "Install"),
        "m5": ("App scan recommended", "Play Protect doesn't recognise this app. To protect your device and data, send this app to Google for a security scan.", "Don't install app", "Scan app"),
        "alt": "Illustration of an Android screen",
    },
}


def install_visual(lang):
    """Makiety (HTML/CSS) kolejnych okien Androida przy instalacji z pliku APK: nic nie straszy, bo wiadomo, czego się spodziewać."""
    m = MOCKS[lang]
    v, size = LATEST["version"], mb(LATEST["size"], lang)
    logo = '<img src="/assets/img/logo-72.webp" alt="" width="34" height="34" loading="lazy">'
    n1 = m["m1"]
    s1 = f"""<div class="scr"><div class="notif">{icon('download')}<div><b>{e(n1[0])}</b><span>{e(n1[1].format(v=v, s=size))}</span></div></div>
<div class="notif-act"><span class="hl">{e(n1[2])}</span></div></div>"""
    n2 = m["m2"]
    s2 = f"""<div class="scr dim"><div class="dlg">{icon('globe', 'ico dlg-ico')}<p>{e(n2[0])}</p><div class="acts"><span>{e(n2[1])}</span><span class="hl">{e(n2[2])}</span></div></div></div>"""
    n3 = m["m3"]
    s3 = f"""<div class="scr"><div class="set-h">{e(n3[0])}</div><div class="set-app">{icon('globe')}<b>{e(n3[1])}</b></div>
<div class="set-row hl-row"><span>{e(n3[2])}</span><span class="tgl" aria-hidden="true"></span></div></div>"""
    n4 = m["m4"]
    s4 = f"""<div class="scr dim"><div class="dlg">{logo}<b>{e(n4[0])}</b><p>{e(n4[1])}</p><div class="acts"><span>{e(n4[2])}</span><span class="hl">{e(n4[3])}</span></div></div></div>"""
    n5 = m["m5"]
    s5 = f"""<div class="scr dim"><div class="dlg">{icon('shield', 'ico dlg-ico pp')}<b>{e(n5[0])}</b><p>{e(n5[1])}</p><div class="acts col"><span class="hl">{e(n5[3])}</span><span>{e(n5[2])}</span></div></div></div>"""
    items = "".join(
        f'<li><div class="mock" role="img" aria-label="{e(m["alt"])}: {e(a)}">{scr}</div><h3><span class="num">{i}</span>{e(a)}</h3><p>{e(b)}</p></li>'
        for i, ((a, b), scr) in enumerate(zip(m["steps"], [s1, s2, s3, s4, s5]), 1))
    return f"""<div class="install-visual"><h3 class="mb">{e(m['h'])}</h3><ol class="mocks">{items}</ol><p class="meta">{e(m['note'])}</p></div>"""


def review_cards(lang):
    """Karty prawdziwych opinii z reviews.json; najpierw w języku strony. Bez danych strukturalnych Review (Google nie uznaje opinii własnych)."""
    t = T[lang]
    # Na stronie tylko opinie w jej języku (lub z tłumaczeniem text_<lang>, np. wypowiedź twórcy), najnowsze pierwsze.
    items = sorted((r for r in REVIEWS if r["lang"] == lang or r.get(f"text_{lang}")), key=lambda r: (not r.get("creator"), r["date"]))
    cards = []
    for r in items:
        n = int(r["rating"])
        stars = "".join(icon("star").replace("#i-star", "#i-star-f" if i < n else "#i-star") for i in range(5))
        d = dt.date.fromisoformat(r["date"]).strftime("%d.%m.%Y")
        badge = f'<span class="badge-creator">{e(t["r_creator"])}</span>' if r.get("creator") else ""
        who = f'<span class="who">{e(r["author"])}</span>' if r.get("author") else ""
        text = r["text"] if r["lang"] == lang else r[f"text_{lang}"]
        cards.append(f'<li class="review"{" data-creator" if r.get("creator") else ""}><p class="rstars" role="img" aria-label="{e(t["r_stars"].format(n=n))}">{stars}</p>'
                     f'<blockquote><p>{e(text)}</p></blockquote>'
                     f'<p class="rmeta">{who}{badge}<time datetime="{r["date"]}">{d}</time></p></li>')
    # Dopisek o prawdziwych opiniach dopiero przy pierwszej opinii użytkownika; przy samej wypowiedzi twórcy bez niego (Janek 12.12.2026).
    note = f'<p class="meta">{e(t["r_genuine"])}</p>' if any(not r.get("creator") for r in items) else ""
    return f'<ul class="reviews">{"".join(cards)}</ul>{note}'


def history_list(hist, t, show=5, after_first=""):
    """5 najnowszych wersji widocznych, starsze pod rozwijanym przyciskiem (bez JS i bez przewijanej ramki).
    [after_first]: blok wstawiany po najnowszym wydaniu (kanały aktualizacji)."""
    hist = hist[:1] + ([after_first] if after_first else []) + hist[1:]
    show += 1 if after_first else 0
    if len(hist) <= show:
        return "".join(hist)
    rest = hist[show:]
    return ("".join(hist[:show]) + f'<details class="older"><summary>{icon("chevron-down")}<span>{e(t["older_more"].format(n=len(rest)))}</span></summary>'
            + "".join(rest) + "</details>")


def review_form(lang):
    """Formularz Netlify Forms (bez JS i usług zewnętrznych). Netlify wykrywa go w HTML przy publikacji; honeypot przeciw botom."""
    t = T[lang]
    ty = "/dziekujemy/" if lang == "pl" else "/en/thank-you/"
    # Osobna nazwa na język: Netlify przy wspólnej nazwie bierze stronę podziękowania z jednej wersji.
    fname = "opinie" if lang == "pl" else "opinie-en"
    stars = "".join(
        # Nazwa dostępna na samym polu (aria-label), etykieta bez tekstu: w mailu Netlify pole ma nazwę „Ocena”, wartość „5/5”.
        f'<input type="radio" id="r{lang}{n}" name="ocena" value="{n}/5" aria-label="{e(t["rf_stars"][n - 1])}" required{" checked" if n == 5 else ""}>'
        f'<label for="r{lang}{n}" title="{e(t["rf_stars"][n - 1])}">{icon("star").replace("#i-star", "#i-star-f")}</label>'
        for n in range(5, 0, -1))
    fid = "napisz-opinie" if lang == "pl" else "write-review"  # kotwica z aplikacji (Ustawienia → Napisz opinię)
    return f"""<form id="{fid}" class="review-form" name="{fname}" method="POST" action="{ty}" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="{fname}"><input type="hidden" name="język" value="{lang}">
<p class="hp"><label>{e(t['rf_bot'])} <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<h3>{e(t['rf_h'])}</h3>
<fieldset class="stars"><legend>{e(t['rf_rating'])}</legend><div class="stars-line"><div class="stars-row">{stars}</div><output class="stars-val" aria-live="polite">5/5</output></div></fieldset>
<label class="fl-label" for="op-{lang}">{e(t['rf_text'])}</label>
<textarea id="op-{lang}" name="opinia" rows="4" maxlength="1000" required placeholder="{e(t['rf_text_ph'])}"></textarea>
<label class="fl-label" for="pod-{lang}">{e(t['rf_name'])}</label>
<input id="pod-{lang}" name="podpis" type="text" maxlength="40" autocomplete="nickname" placeholder="{e(t['rf_name_ph'])}">
<label class="consent"><input type="checkbox" name="zgoda" value="tak" required> <span>{e(t['rf_consent'])}</span></label>
<button class="btn btn-primary" type="submit">{icon('send')}{e(t['rf_send'])}</button>
<p class="meta">{e(t['rf_note'])}</p>
</form>"""


def thank_you(lang):
    t = T[lang]
    path = "/dziekujemy/" if lang == "pl" else "/en/thank-you/"
    return "\n".join([head(lang, t["ty_title"], t["desc"], path, "/dziekujemy/", "/en/thank-you/", robots="noindex"), "<body>", "<!--SPRITE-->", header(lang, "doc"),
                      f'<main id="main" class="doc"><h1>{e(t["ty_h"])}</h1><p>{e(t["ty_p"])}</p>'
                      f'<p><a class="btn btn-primary" href="{t["prefix"]}/">{e(t["ty_back"])}</a></p></main>', footer(lang)])


# Zapowiedź „Profil rodzinny” (Janek 30.12.2026): przycisk „Chcę profil rodzinny” w aplikacji 1.14.0 otwiera tę stronę
# z utm_medium=profil-rodzinny; Umami liczy wejścia, czyli zainteresowanie funkcją. Bez indeksowania (to tylko zapowiedź).
FAMILY = {
    "pl": {"path": "/profil-rodzinny/", "title": "Profil rodzinny w planach: Vitalio", "h": "Profil rodzinny: dziękujemy, że dajesz znać!",
           "p": "Każde wejście na tę stronę z aplikacji liczymy anonimowo, bez danych o Tobie. Im więcej osób czeka, tym wyżej profil rodzinny w naszych planach.",
           "plan_h": "Co planujemy",
           "plan": ["Dodatkowe profile w jednej aplikacji, np. dla dziecka, partnera albo rodzica.",
                    "Każdy profil z własnymi wynikami, terminami, lekami i kartą ratunkową.",
                    "Tak jak dziś: wszystko offline na Twoim telefonie, bez konta i bez chmury."],
           "when": "Nie podajemy jeszcze terminu. Gdy funkcja będzie gotowa, napiszemy o tym na kanałach.", "back": "Strona główna Vitalio"},
    "en": {"path": "/en/family-profile/", "title": "Family profile planned: Vitalio", "h": "Family profile: thanks for letting us know!",
           "p": "We count visits to this page from the app anonymously, with no data about you. The more people wait, the higher the family profile goes in our plans.",
           "plan_h": "What we plan",
           "plan": ["Extra profiles in one app, e.g. for a child, partner or parent.",
                    "Each profile with its own results, appointments, medicines and emergency card.",
                    "Just like today: everything offline on your phone, no account and no cloud."],
           "when": "No date yet. When it is ready, we will post about it on our channels.", "back": "Vitalio home page"},
}


def family(lang):
    f = FAMILY[lang]
    t = T[lang]
    plan = "".join(f"<li>{e(x)}</li>" for x in f["plan"])
    return "\n".join([head(lang, f["title"], t["desc"], f["path"], FAMILY["pl"]["path"], FAMILY["en"]["path"], robots="noindex"), "<body>", "<!--SPRITE-->", header(lang, "doc"),
                      f'<main id="main" class="doc"><h1>{e(f["h"])}</h1><p>{e(f["p"])}</p><h2>{e(f["plan_h"])}</h2><ul>{plan}</ul><p>{e(f["when"])}</p>'
                      f'{stay_block(lang)}<p><a class="btn btn-ghost" href="{t["prefix"]}/">{e(f["back"])}</a></p></main>', footer(lang)])


def coffee_redirect():
    """/kawa/: „Postaw kawę” z aplikacji (1.14.0, Janek 31.12.2026). Umami liczy wejście (UTM: miejsce i wersja),
    app.js przekierowuje na buycoffee.to najpóźniej po ok. 1 s (także przy zablokowanym Umami). Bez indeksowania."""
    t = T["pl"]
    return "\n".join([head("pl", "Postaw kawę: Vitalio", t["desc"], "/kawa/", "/kawa/", "/kawa/", robots="noindex"), "<body>", "<!--SPRITE-->",
                      f'<main id="main" class="doc kawa" data-redirect="{SUPPORT_URL}"><h1>Dziękujemy, że chcesz wesprzeć Vitalio!</h1>'
                      f'<p>Przechodzimy do serwisu buycoffee.to. Wpłata jest dobrowolna i odbywa się na tamtej stronie.</p>'
                      f'<p><a class="btn btn-primary" href="{SUPPORT_URL}" rel="noopener">Przejdź do buycoffee.to</a></p></main>',
                      '<script src="/assets/app.js?v=' + STAMP + '" defer></script></body></html>'])


def made_block(lang):
    """„AI + automatyzacja + nadzór człowieka”: narzędzia z rolą w dymku (najechanie, stuknięcie, fokus klawiatury)."""
    t = T[lang]
    f = t["made_formula"]
    formula = f'<p class="formula"><span>{e(f[0])}</span><b>+</b><span>{e(f[1])}</span><b>+</b><span class="human">{e(f[2])}</span></p>'
    tools = []
    for i, (ic, name, role, cls) in enumerate(t["made"]):
        kind, n = ic.split(":")
        g = brand(n) if kind == "brand" else icon(n)
        tid = f"tip-{lang}-{i}"
        tools.append(f'<li class="tool {cls}"><button type="button" class="tool-btn" aria-describedby="{tid}">'
                     f'<span class="tool-ico">{g}</span><span class="tool-name">{e(name)}</span></button>'
                     f'<span class="tip" role="tooltip" id="{tid}">{e(role)}</span></li>')
    return (f'<div class="made"><h3>{e(t["made_h"])}</h3>{formula}<p class="sub tight">{e(t["made_sub"])}</p>'
            f'<ul class="tools">{"".join(tools)}</ul><p class="meta">{e(t["tip_hint"])}</p></div>')


# Okno „Co pokaże telefon” po pierwszym kliknięciu „Pobierz APK” na Androidzie (decyzja Janka 27.12.2026):
# pobieranie rusza od razu, okno tłumaczy ostrzeżenie przeglądarki, zgodę na instalację z tego źródła i Play Protect.
# Pokazuje je app.js tylko na Androidzie (nie w przeglądarce Facebooka) i tylko raz; ?pomoc-instalacji wymusza podgląd.
DL_HELP = {
    "pl": {"h": "Pobieranie ruszyło. Co teraz pokaże telefon",
           "lead": "Vitalio jest spoza Sklepu Play, więc Android zada kilka standardowych pytań. To normalne.",
           "steps": ["Przeglądarka może ostrzec, że plik może być szkodliwy. Wybierz <strong>Pobierz mimo to</strong>.",
                     "Otwórz pobrany plik. Za pierwszym razem Android poprosi o zgodę: stuknij <strong>Ustawienia</strong>, włącz <strong>Zezwalaj z tego źródła</strong> i wróć.",
                     "Stuknij <strong>Zainstaluj</strong>. Jeśli Play Protect zaproponuje skanowanie, wybierz <strong>Skanuj aplikację</strong>, a potem <strong>Zainstaluj</strong>."],
           "more": "Więcej o instalacji", "ok": "Rozumiem"},
    "en": {"h": "Download started. What your phone will show next",
           "lead": "Vitalio is outside the Play Store, so Android asks a few standard questions. That is normal.",
           "steps": ["Your browser may warn that the file could be harmful. Choose <strong>Download anyway</strong>.",
                     "Open the downloaded file. The first time, Android asks for permission: tap <strong>Settings</strong>, turn on <strong>Allow from this source</strong> and go back.",
                     "Tap <strong>Install</strong>. If Play Protect suggests a scan, choose <strong>Scan app</strong>, then <strong>Install</strong>."],
           "more": "More about installation", "ok": "Got it"},
}


def dl_help(lang):
    d, p = DL_HELP[lang], T[lang]["prefix"]
    steps = "".join(f"<li>{x}</li>" for x in d["steps"])
    return (f'<dialog class="dl-help" id="dl-help" aria-labelledby="dl-help-h"><h2 id="dl-help-h">{e(d["h"])}</h2>'
            f'<p>{e(d["lead"])}</p><ol>{steps}</ol>'
            f'<div class="dl-help-act"><a class="btn btn-ghost" href="{p}/#{IDS[lang]["install"]}" data-umami-event="instalacja-wiecej">{e(d["more"])}</a>'
            f'<button class="btn btn-primary" type="button" data-umami-event="instalacja-rozumiem" value="ok" autofocus>{e(d["ok"])}</button></div></dialog>')


def env_notes(t):
    """Notki widoczne tylko w przeglądarce Facebooka/Instagrama albo na iPhonie (pokazuje je app.js; Janek 26.12.2026: po pierwszym poście część osób odpadała na okienku „Opuszczasz aplikację”)."""
    ask = (f' <a href="mailto:{CONTACT}?subject={urllib.parse.quote(t["env_ios_subj"])}" data-umami-event="iphone-zainteresowanie">{e(t["env_ios_ask"])}</a>')
    out = "".join(f'<p class="env-note" data-env="{k}" hidden>{icon("info")}<span>{e(t["env_" + k])}{ask if k == "ios" else ""}</span></p>' for k in ("inapp", "ios"))
    # Zdanie o ostrzeżeniu Androida (Janek 26.12.2026): ukrywane na iPhonie przez app.js.
    return out + f'<p class="meta dl-hint">{e(t["dl_hint"])}</p>'


def shot_img(k, alt, sizes, priority=None, lazy=False):
    """Zrzut ekranu z wariantami 360/540 px: telefon pobiera mniejszy plik."""
    extra = (f' fetchpriority="{priority}"' if priority else "") + (' loading="lazy" decoding="async"' if lazy else "")
    return (f'<img src="/assets/img/shots/{k}-360.webp" srcset="/assets/img/shots/{k}-240.webp 240w, /assets/img/shots/{k}-360.webp 360w, /assets/img/shots/{k}.webp 540w" '
            f'sizes="{sizes}" alt="{e(alt)}" width="540" height="1086"{extra}>')


def home(lang):
    t, ids = T[lang], IDS[lang]
    L = LATEST
    v = L["version"]
    path = "/" if lang == "pl" else "/en/"
    url = f"{SITE}{path}"
    org = {"@type": "Organization", "@id": f"{SITE}/#org", "name": "Vitalio", "url": f"{SITE}/",
           "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/img/icon-512.png", "width": 512, "height": 512},
           "sameAs": [FB_URL, "https://github.com/dev-jq/vitalio-website"]}
    site = {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "Vitalio",
            "inLanguage": ["pl-PL", "en"], "publisher": {"@id": f"{SITE}/#org"}}
    page = {"@type": "WebPage", "@id": f"{url}#page", "url": url, "name": t["title"], "description": t["desc"],
            "inLanguage": "pl-PL" if lang == "pl" else "en", "isPartOf": {"@id": f"{SITE}/#website"},
            "about": {"@id": f"{SITE}/#app"}, "primaryImageOfPage": f"{SITE}/assets/img/{'og.png' if lang == 'pl' else 'og-en.png'}",
            "dateModified": L["date"]}
    app = {"@type": "MobileApplication", "@id": f"{SITE}/#app", "name": "Vitalio", "alternateName": "Vitalio Personal Health Manager",
           "description": t["desc"], "url": url, "operatingSystem": f"Android {L['minAndroid']}+",
           "applicationCategory": "HealthApplication", "applicationSubCategory": "Personal Health Record",
           "softwareVersion": v, "datePublished": RELEASES[-1]["date"], "dateModified": L["date"],
           "downloadUrl": dl_url(L), "installUrl": dl_url(L), "fileSize": mb(L["size"], "en"),
           "releaseNotes": f"{url}#v{v.replace('.', '-')}", "inLanguage": "pl-PL", "isAccessibleForFree": True,
           "permissions": "none" if lang == "en" else "brak (aplikacja nie ma uprawnienia do internetu)",
           "featureList": [f[1] for f in t["features"]],
           "keywords": t["seo_keywords"],
           "screenshot": [f"{SITE}/assets/img/shots/{k}.webp" for k in ("przeglad", "wyniki", "terminy", "aktywnosc")],
           "image": f"{SITE}/assets/img/icon-512.png", "publisher": {"@id": f"{SITE}/#org"},
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PLN", "availability": "https://schema.org/InStock"}}
    faq = {"@type": "FAQPage", "@id": f"{url}#faq", "inLanguage": page["inLanguage"],
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(a)}} for q, a in faq_items(t)]}
    ld = {"@context": "https://schema.org", "@graph": [org, site, page, app, faq]}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    out = [head(lang, t["title"], t["desc"], path, "/", "/en/", extra, preload_lcp=True), "<body>", "<!--SPRITE-->", header(lang, "home"), '<main id="main">']

    shots = t["shots_alt"]
    perks = "".join(f"<li>{icon(i)}{e(l)}</li>" for i, l in t["perks"])
    out.append(f"""<section class="hero" aria-label="{e(t['cta'].format(v=v))}"><div class="wrap">
<div class="hero-text">
<div class="hero-intro"><span class="pill">{e(t['pill'])}</span>
<h1>{e(t['h1a'])}<em>{e(t['h1b'])}</em></h1>
<p class="lead">{e(t['lead'])}</p></div>
<div class="hero-act"><div class="hero-pin"><ul class="perks">{perks}</ul><a class="btn btn-primary" data-umami-event="pobierz-apk" data-umami-event-miejsce="hero" href="{dl_url(L)}">{icon('download')}{e(t['cta'].format(v=v))}<span class="free">{e(FREE[lang])}</span></a></div>
<div class="hero-rest"><a class="btn btn-ghost" href="#{ids['gallery']}">{e(t['why'])}{icon('chevron-down')}</a>{env_notes(t)}
<p class="meta">{e(t['cta_meta'].format(a=L['minAndroid'], s=mb(L['size'], lang)))}</p>
<p class="meta meta-src">{brand('github')}<span>{e(t['cta_src'])}</span> <a href="#{ids['install']}" data-umami-event="jak-zainstalowac" data-umami-event-miejsce="hero">{e(t['how_install'])}</a></p></div></div>
</div>
<div class="phones">
<div class="phone side left">{shot_img('wyniki', shots['wyniki'], '(max-width: 420px) 118px, (max-width: 900px) 140px, 200px', 'low')}</div>
<div class="phone mid">{shot_img('przeglad', shots['przeglad'], '(max-width: 420px) 150px, (max-width: 900px) 168px, 230px', 'high')}</div>
<div class="phone side right">{shot_img('aktywnosc', shots['aktywnosc'], '(max-width: 420px) 118px, (max-width: 900px) 140px, 200px', 'low')}</div>
</div>
</div></section>
<section class="disc-sec" aria-label="{e(t['a_eyebrow'])}"><div class="wrap"><p class="disclaimer" role="note">{icon('info')}<span>{e(t['about'][-1])}</span></p></div></section>""")

    # Najpierw to, po co ktoś instaluje Vitalio (uwaga Kropki 12.12.2026); reszta pod „Pokaż wszystkie”.
    gal = "".join(f'<li{" class=\"g-more\"" if i >= GALLERY_FIRST else ""}><figure class="fig"><div class="phone">{shot_img(k, t['shot_prefix'] + c.lower(), '220px', lazy=True)}</div><figcaption>{e(c)}</figcaption></figure></li>' for i, (k, c) in enumerate(t["gallery"]))
    # Nagrania Kropki (1.13.0): tylko plakat (ok. 15–25 KB, leniwie), film dopiero po stuknięciu (Janek 15.12.2026, oszczędność transferu Netlify).
    vids = "".join(f'<li><figure class="fig"><div class="phone vphone"><button class="vplay" type="button" data-src="/assets/video/{k}.mp4" aria-label="{e(t["v_play"] + c)}">'
                   f'<img src="/assets/video/{k}-360.webp" srcset="/assets/video/{k}-360.webp 360w, /assets/video/{k}-540.webp 540w" sizes="220px" alt="" width="540" height="960" loading="lazy" decoding="async">'
                   f'<span class="vicon" aria-hidden="true"></span></button></div><figcaption>{e(c)}</figcaption></figure></li>' for k, c in t["videos"] if k not in VIDEOS_HIDDEN)
    out.append(f"""<section class="cv" id="{ids['gallery']}" aria-labelledby="g-h"><div class="wrap">
<p class="eyebrow">{e(t['g_eyebrow'])}</p><h2 id="g-h">{e(t['g_h'])}</h2><p class="sub">{e(t['g_sub'])}</p>
<ul class="gallery" id="gal" tabindex="0" aria-label="{e(t['g_h'])}">{gal}</ul>
<p class="g-all-row"><button class="btn btn-ghost g-all" type="button" aria-controls="gal" aria-expanded="false" data-less="{e(t['g_less'])}">{e(t['g_all'].format(n=len(t["gallery"])))}</button></p>
<h3 class="v-h">{e(t['v_h'])}</h3><p class="sub">{e(t['v_sub'])}</p>
<ul class="gallery vids" tabindex="0" aria-label="{e(t['v_h'])}">{vids}</ul></div></section>""")

    cards = "".join(f'<article class="card"><span class="ibox">{icon(i)}</span><h3>{e(h)}</h3><p>{e(d)}</p></article>' for i, h, d in t["features"])
    out.append(f"""<section class="alt cv" id="{ids['features']}" aria-labelledby="f-h"><div class="wrap">
<p class="eyebrow">{e(t['f_eyebrow'])}</p><h2 id="f-h">{e(t['f_h'])}</h2><p class="sub">{e(t['f_sub'])}</p>
<div class="grid">{cards}</div>
<details class="acc more-feat"><summary><span class="ibox ibox-sm">{icon('list-checks')}</span><strong>{e(t['fd_h'])}</strong>{icon('chevron-down', 'ico chev')}</summary>
<div class="fd-grid">{''.join(f'<div class="fd"><h3>{e(h)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div>' for h, xs in t['fdetails'])}</div></details>
</div></section>""")

    pitems = "".join(f'<li><span class="ibox">{icon(i)}</span><div><h3>{e(h)}</h3><p>{e(d)}</p></div></li>' for i, h, d in t["privacy"])
    out.append(f"""<section class="dark" id="{ids['privacy']}" aria-labelledby="p-h"><div class="wrap">
<p class="eyebrow">{e(t['p_eyebrow'])}</p><h2 id="p-h">{e(t['p_h'])}</h2><p class="sub"><strong>{e(t['p_lead'])}</strong> {e(t['p_sub'])}</p>
<ul class="plist">{pitems}</ul>
</div></section>""")
    sitems = "".join(f'<li><span class="ibox">{icon(i)}</span><div><h3>{e(h)}</h3><p>{e(d)}</p></div></li>' for i, h, d in t["security"])
    out.append(f"""<section class="dark sec2" id="{ids['security']}" aria-labelledby="s-h"><div class="wrap">
<p class="eyebrow">{e(t['s_eyebrow'])}</p><h2 id="s-h">{e(t['s_h'])}</h2><p class="sub">{e(t['s_sub'])}</p>
<ul class="plist">{sitems}</ul>
<div class="verify" id="{ids['verify']}"><strong>{e(t['verify_h'])}</strong> {e(t['verify_t'])}<code class="wrap-any">{e(CERT)}</code></div>
</div></section>""")

    # Historia wydań bez przycisków pobierania starszych wersji (decyzja Janka 28.12.2026): starszej wersji nie da się
    # zainstalować na nowszą bez utraty danych, a pobrania rozkładały się na kilka plików. Pliki zostają w GitHub Releases.
    # Centrum pobierania: najnowsza wersja (po Konkretach, przed instalacją); historia wydań na końcu strony.
    hist = []
    for i, r in enumerate(RELEASES):
        rv = r["version"]
        badge = f'<span class="badge">{e(t["latest"])}</span>' if i == 0 else ""
        hist.append(f"""<details class="acc" id="v{rv.replace('.', '-')}">
<summary><span class="ibox ibox-sm">{icon('package-check')}</span><span><span class="v">Vitalio {rv}</span><br><span class="d"><time datetime="{r['date']}">{short_date(r['date'], lang)}</time> · {e(r['notes'][lang]['title'])}</span></span>{badge}{icon('chevron-down', 'ico chev')}</summary>
<div class="body">{notes_html(r, lang, heading=False)}{facts_html(r, lang)}
</div>
</details>""")
    out.append(f"""<section class="alt" id="{ids['download']}" aria-labelledby="dl-h"><div class="wrap">
<p class="eyebrow">{e(t['dl_eyebrow'])}</p><h2 id="dl-h">{e(t['dl_h'])}</h2><p class="sub">{e(t['dl_sub'])}</p>
<article class="release-card">
<div class="rc-head"><span class="ibox">{icon('package-check')}</span><div><p class="rc-title">Vitalio {v}</p><p class="rc-date"><time datetime="{L['date']}">{long_date(L['date'], lang)}</time></p></div><span class="badge">{e(t['latest'])}</span></div>
<div class="rc-meta"><span>{e(t['android'].format(a=L['minAndroid']))}</span><span>{e(t['apk_release'])} · {mb(L['size'], lang)}</span></div>
<a class="btn btn-primary btn-block" data-umami-event="pobierz-apk" data-umami-event-miejsce="sekcja-pobierz" href="{dl_url(L)}">{icon('download')}{e(t['dl_apk'])}</a>{env_notes(t)}
<details class="acc mt"><summary><strong>{e(t['whats_new'])}</strong>{icon('chevron-down', 'ico chev')}</summary>{notes_html(L, lang)}{facts_html(L, lang)}</details>
<div class="links-row"><a href="#{ids['install']}" data-umami-event="jak-zainstalowac" data-umami-event-miejsce="sekcja-pobierz">{icon('info')}{e(t['install_link'])}</a><a href="#{ids['verify']}">{icon('shield-check')}{e(t['verify_link'])}</a><a href="#{ids['versions']}">{icon('book-open')}{e(t['history'])}</a></div>
<div class="stay-dl"><p class="stay-dl-q">{e(STAY[lang]["dl_q"])}</p><p class="stay-dl-sub">{e(STAY[lang]["dl_sub"])}</p><div class="stay-dl-btns"><a class="stay-chip stay-chip-wa" href="{WA_URL}" target="_blank" rel="noopener" data-umami-event="kanal" data-umami-event-kanal="whatsapp" data-umami-event-miejsce="sekcja-pobierz">{brand("whatsapp")}<span class="stay-chip-t"><b>{e(STAY[lang]["wa_short"])}</b><small>{e(STAY[lang]["wa_cap"])}</small></span><span class="sr"> {e(STAY[lang]["new_tab"])}</span></a><a class="stay-chip stay-chip-fb" href="{FB_URL}" target="_blank" rel="me noopener" data-umami-event="kanal" data-umami-event-kanal="facebook" data-umami-event-miejsce="sekcja-pobierz">{brand("facebook")}<span class="stay-chip-t"><b>{e(STAY[lang]["fb"])}</b><small>{e(STAY[lang]["fb_cap"])}</small></span><span class="sr"> {e(STAY[lang]["new_tab"])}</span></a></div></div>
</article>
</div></section>""")

    steps = lambda xs: "".join(f"<li><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>" for a, b in xs)
    # Krok „Pobierz nowszą wersję” z linkiem do listy zmian (Wersje zostają na dole strony, 12.12.2026).
    steps_upd = "".join(f"<li><div><h3>{e(a)}</h3><p>{e(b)}</p>"
                        + (f'<p class="step-link"><a href="#{ids["versions"]}">{e(t["upd_whatsnew"])}{icon("chevron-down")}</a></p>' if i == 1 else "")
                        + "</div></li>" for i, (a, b) in enumerate(t["update"]))
    out.append(f"""<section class="cv" id="{ids['install']}" aria-labelledby="i-h"><div class="wrap">
<p class="eyebrow">{e(t['i_eyebrow'])}</p><h2 id="i-h">{e(t['i_h'])}</h2><p class="sub">{e(t['i_sub'])}</p>
{install_visual(lang)}
<div class="two"><div><h3 class="mb">{e(t['install_h'])}</h3><ol class="steps">{steps(t['install'])}</ol>
<p class="tut-more">{icon('book-open')}<span>{e(HOME_TUT[lang]["install"])} <a href="{TUTORIAL[lang]["path"]}#{HOME_TUT[lang]["install_id"]}" data-umami-event="samouczek-link" data-umami-event-miejsce="instalacja">{e(HOME_TUT[lang]["install_link"])}</a></span></p></div>
<div id="{'aktualizacja' if lang == 'pl' else 'updating'}"><h3 class="mb">{e(t['update_h'])}</h3><ol class="steps">{steps_upd}</ol>
<p class="note">{icon('refresh-cw')}<span>{e(t['update_note'])}</span></p></div></div>
</div></section>""")

    def faq_shots(q):
        # Zrzuty z prawdziwej instalacji (przycięte okna) przy pytaniu o bezpieczeństwo APK.
        if "APK" in q: shots, alts = SCAN_SHOTS, t["scan_alts"]
        elif "uprawnie" in q or "permission" in q: shots, alts = PERM_SHOTS, t["perm_alts"]
        else: return ""
        return '<div class="scan-shots">' + "".join(
            f'<figure><img src="/assets/img/install/{n}.webp" srcset="/assets/img/install/{n}.webp 320w, /assets/img/install/{n}@2x.webp 640w" sizes="160px" '
            f'width="320" height="{hgt}" loading="lazy" decoding="async" alt="{e(al)}"><figcaption>{e(al)}</figcaption></figure>'
            for (n, hgt), al in zip(shots, alts)) + '</div>'
    faqs = "".join(f'<details class="acc{" faq-hl" if i == 0 else ""}"><summary>{e(q)}{icon("chevron-down", "ico chev")}</summary><div class="body">{"".join(f"<p>{e(p)}</p>" for p in a)}{faq_shots(q)}</div></details>' for i, (q, a) in enumerate(faq_items(t)))
    out.append(f"""<section class="alt cv" id="{ids['faq']}" aria-labelledby="q-h"><div class="wrap">
<p class="eyebrow">{e(t['faq_eyebrow'])}</p><h2 id="q-h">{e(t['faq_h'])}</h2><div class="faq">{faqs}</div>
<p class="tut-more faq-more">{icon('book-open')}<span>{e(HOME_TUT[lang]["faq"])} <a href="{TUTORIAL[lang]["path"]}" data-umami-event="samouczek-link" data-umami-event-miejsce="faq">{e(HOME_TUT[lang]["faq_link"])}</a></span></p></div></section>""")

    out.append(f"""<section id="{ids['reviews']}" aria-labelledby="r-h"><div class="wrap">
<p class="eyebrow">{e(t['r_eyebrow'])}</p><h2 id="r-h">{e(t['r_h'] if any(not r.get("creator") for r in REVIEWS) else t['r_h_creator'])}</h2>
{review_cards(lang) if any(r["lang"] == lang or r.get(f"text_{lang}") for r in REVIEWS) else f'<div class="reviews-empty"><span class="ibox">{icon("message-square-quote")}</span><div><h3>{e(t["r_empty_h"])}</h3><p>{e(t["r_empty"])}</p></div></div>'}
{review_form(lang)}
</div></section>""")
    out.append(f"""<section class="alt" id="{ids['versions']}" aria-labelledby="vh-h"><div class="wrap">
<p class="eyebrow">{e(t['vh_eyebrow'])}</p><h2 id="vh-h">{e(t['history'])}</h2><p class="sub">{e(t['vh_sub'])}</p>
<div class="history">{history_list(hist, t, after_first=stay_block(lang))}<p class="meta">{e(t['older_note'])}</p></div>
<p class="cta-end"><a class="btn btn-primary" href="#{ids['download']}">{icon('download')}{e(t['try'])}</a></p>
</div></section>""")
    out.append(f"""<section id="{ids['about']}" aria-labelledby="a-h"><div class="wrap">
<p class="eyebrow">{e(t['a_eyebrow'])}</p><h2 id="a-h">{e(t['a_h'])}</h2>{''.join(f'<p class="sub tight">{e(p)}</p>' for p in t['about'][:-1])}
{made_block(lang)}
<div class="support" id="{'wesprzyj' if lang == 'pl' else 'support'}"><span class="ibox">{icon('heart')}</span><div><h3>{e(t['sup_h'])} <span class="opt">({e(t['sup_opt'])})</span></h3><p>{e(t['sup_t'])}</p></div>
<a class="btn btn-ghost" data-umami-event="wesprzyj" href="{SUPPORT_URL}" rel="noopener" target="_blank">{e(t['sup_btn'])}{icon('external-link')}</a>
<p class="pay" role="img" aria-label="{e(t['pay_l'])}"><span class="blik">BLIK</span><span class="sep">·</span>{brand('visa')}{brand('mastercard')}<span class="sep">·</span>{brand('googlepay')}{brand('applepay')}<span class="sep">·</span><span>{e(t['pay_tr'])}</span></p></div>
</div></section>""")
    out.append("</main>")
    # Pływający „Pobierz” zastąpiony przyciskiem w nagłówku (nawigacja mobilna 12.12.2026).
    out.append(dl_help(lang))
    out.append(footer(lang))
    return "\n".join(out)


PRIVACY = {
    "pl": [
        ("Kto odpowiada i kontakt", [
            "Vitalio jest bezpłatnym projektem niezarobkowym tworzonym przez dev-jq. Kontakt w sprawach prywatności, błędów i pytań: <a href='mailto:kontakt@vitalio-app.com'>kontakt@vitalio-app.com</a>.",
            "Prosimy nie wysyłać w zgłoszeniach prawdziwych wyników badań ani pełnych kopii zapasowych. Wiadomości przechowujemy tylko tak długo, jak to potrzebne do odpowiedzi lub naprawy błędu.",
        ]),
        ("Aplikacja Vitalio", [
            "<strong>Dane zdrowotne nie są przekazywane wydawcy.</strong> Aplikacja nie ma uprawnienia do internetu, konta, analityki ani zewnętrznych bibliotek przesyłających dane, więc nie wysyła niczego sama.",
            "Wszystko, co wpiszesz (wyniki, wizyty, leki i inne), jest zapisane wyłącznie w pamięci Twojego telefonu. Automatyczna kopia Androida w chmurze i przenoszenie danych przy konfiguracji nowego telefonu są wyłączone (od wersji 1.13.2). „Bez chmury” znaczy, że Vitalio nie ma własnego serwera ani synchronizacji: kopię zapasową albo eksport robisz sam, w wybrane przez siebie miejsce.",
            "Dane opuszczają telefon tylko z Twojej decyzji: gdy zapiszesz kopię zapasową we wskazanym miejscu, udostępnisz plik (np. PDF) albo sam wyślesz zdjęcie wydruku do wybranego czatu AI. W tym ostatnim przypadku obowiązują zasady tego serwisu.",
            "Kopię zapasową możesz zaszyfrować hasłem (AES-256). Hasła nie da się odzyskać.",
            "„Zgłoś problem lub pomysł” otwiera Twoją pocztę z gotową wiadomością: rodzaj zgłoszenia, Twój opis i, jeśli zostawisz zaznaczone, informacje techniczne (wersja aplikacji i Androida, model telefonu, motyw, język). Nic nie jest wysyłane bez Twojego kliknięcia „Wyślij” w poczcie, a aplikacja nie dołącza danych o zdrowiu.",
            "Usunięcie aplikacji usuwa jej dane z telefonu. Kopie zapisane poza aplikacją zostają tam, gdzie je zapisałeś.",
        ]),
        ("Ta strona", [
            ("Strona nie używa ciasteczek ani narzędzi śledzących. Liczymy tylko anonimowe statystyki odwiedzin w Umami (Umami Software, Inc.): odsłony, źródło wejścia, kraj, rodzaj urządzenia i przeglądarki oraz kliknięcia „Pobierz”. Umami nie zapisuje adresu IP ani niczego, co pozwala Cię rozpoznać, i nie śledzi Cię na innych stronach. Na stronie głównej liczymy też zbiorczo, do których sekcji ludzie przewijają, żeby wiedzieć, co skrócić lub poprawić. Linki z aplikacji mają stały dopisek z miejscem w aplikacji i numerem jej wersji (np. 1.14.0), żeby było widać, ile wejść przyszło z aplikacji i z których wersji; nie ma w nim nic o Tobie ani o Twoim zdrowiu. Jeśli ta wersja jest starsza niż najnowsza, strona pokazuje w przeglądarce informację o aktualizacji i liczy to zbiorczo z numerem wersji. To jedyny zewnętrzny skrypt na stronie. Jeśli nie chcesz być liczony, wejdź raz na vitalio-app.com/?nie-licz: ta przeglądarka przestanie wysyłać statystyki (vitalio-app.com/?licz przywraca liczenie)." if UMAMI_ID else
             "Strona nie używa ciasteczek, analityki ani narzędzi śledzących i nie ładuje zasobów z innych serwisów."),
            "Wybór motywu jasnego lub ciemnego jest zapamiętywany tylko w Twojej przeglądarce (localStorage) i nigdzie nie jest wysyłany.",
            "Formularz opinii: wysyłasz ocenę, treść i opcjonalny podpis. Dane przechowuje Netlify (obsługa formularzy) i służą wyłącznie do publikacji opinii, jeśli wyrazisz na to zgodę. Opinię możesz poprosić o usunięcie w dowolnym momencie.",
            "Stronę hostuje Netlify, Inc. Jak każdy serwer, zapisuje on techniczne dzienniki połączeń (m.in. adres IP, czas, pobrany plik) w celu działania i ochrony usługi. Nie mamy do nich dostępu w celach marketingowych i nie łączymy ich z innymi danymi.",
            "Pliki APK pobierasz z wydań GitHub (GitHub, Inc.) publicznego repozytorium tej strony, oficjalnego miejsca plików aplikacji. GitHub, podobnie jak każdy serwer, widzi adres IP pobierającego i zlicza pobrania każdego pliku. Widzimy tylko łączną liczbę pobrań, bez informacji, kto pobrał.",
            "Przycisk „Postaw kawę” prowadzi do serwisu buycoffee.to. Wpłata jest dobrowolna i odbywa się na tamtej stronie, na jej zasadach; ta strona nie przekazuje tam żadnych danych. W aplikacji ten przycisk przechodzi przez krótką stronę vitalio-app.com/kawa/, która liczy wejście w statystykach (miejsce w aplikacji i numer wersji) i od razu przekierowuje na buycoffee.to.",
            "Linki do kanału Vitalio w WhatsAppie i profilu na Facebooku (na stronie i w aplikacji) otwierają te serwisy. Obserwowanie odbywa się tam, na zasadach WhatsAppa i Facebooka; strona i aplikacja niczego im nie przekazują i nie sprawdzają, czy obserwujesz. Kod QR kanału jest generowany przy budowie strony, bez zewnętrznych usług.",
        ]),
        ("Podstawy i Twoje prawa", [
            "Dane z aplikacji przechowujesz i przetwarzasz wyłącznie Ty, na swoim telefonie; wydawca nie ma do nich dostępu.",
            "Dane związane ze stroną (dzienniki serwera, anonimowe statystyki) przetwarzamy na podstawie prawnie uzasadnionego interesu: działanie, bezpieczeństwo i rozwój strony (art. 6 ust. 1 lit. f RODO). Opinię publikujemy na podstawie Twojej zgody (art. 6 ust. 1 lit. a RODO), którą możesz w każdej chwili wycofać. Wiadomości e-mail: w celu odpowiedzi (art. 6 ust. 1 lit. f RODO).",
            "Masz prawo dostępu do swoich danych, ich sprostowania, usunięcia, ograniczenia przetwarzania i sprzeciwu, a także prawo wniesienia skargi do Prezesa Urzędu Ochrony Danych Osobowych (uodo.gov.pl).",
        ]),
        ("Zmiany", ["Ewentualne zmiany tej polityki opublikujemy na tej stronie z nową datą."]),
    ],
    "en": [
        ("Who is responsible and contact", [
            "Vitalio is a free, non-profit project made by dev-jq. Contact for privacy, bugs and questions: <a href='mailto:kontakt@vitalio-app.com'>kontakt@vitalio-app.com</a>.",
            "Please don't send real test results or full backups in reports. We keep messages only as long as needed to reply or fix the issue.",
        ]),
        ("The Vitalio app", [
            "<strong>Health data is not passed to the publisher.</strong> The app has no internet permission, no account, no analytics and no third-party libraries that send data, so it never sends anything on its own.",
            "Everything you enter (results, appointments, medicines and more) is stored only on your phone. Android cloud backup and data transfer when setting up a new phone are disabled (since version 1.13.2). “No cloud” means Vitalio has no server or sync of its own: you make backups or exports yourself, to a place you choose.",
            "Data leaves your phone only when you decide: when you save a backup to a location you choose, share a file (e.g. a PDF) or send a photo of a printout to an AI chat yourself. In the latter case that service's terms apply.",
            "You can encrypt a backup with a password (AES-256). The password cannot be recovered.",
            "“Report a problem or idea” opens your e-mail app with a ready message: the type of report, your description and, if you leave it ticked, technical details (app and Android version, phone model, theme, language). Nothing is sent until you tap “Send” in your e-mail app, and the app never attaches health data.",
            "Uninstalling the app removes its data from the phone. Backups saved outside the app stay where you saved them.",
        ]),
        ("This website", [
            ("This website uses no cookies or tracking tools. We only count anonymous visit statistics with Umami (Umami Software, Inc.): page views, referrer, country, device and browser type, and “Download” clicks. Umami stores no IP address or anything that could identify you and does not follow you across other sites. On the home page we also count, in aggregate, which sections people scroll to, so we know what to shorten or improve. Links from the app carry a fixed tag with the place in the app and its version number (e.g. 1.14.0), so we can see how many visits come from the app and from which versions; it contains nothing about you or your health. If that version is older than the latest, the page shows an update notice in your browser and counts it, in aggregate, with the version number. It is the only third-party script on the site. If you prefer not to be counted, open vitalio-app.com/?nie-licz once: this browser stops sending statistics (vitalio-app.com/?licz turns it back on)." if UMAMI_ID else
             "This website uses no cookies, analytics or tracking tools and loads no resources from other services."),
            "Your light or dark theme choice is remembered only in your browser (localStorage) and is never sent anywhere.",
            "Review form: you send a rating, text and an optional signature. The data is stored by Netlify (form handling) and is used only to publish the review if you consent. You can ask for your review to be removed at any time.",
            "The site is hosted by Netlify, Inc. Like any server, it keeps technical connection logs (e.g. IP address, time, downloaded file) to operate and protect the service. We don't use them for marketing or combine them with other data.",
            "APK files are downloaded from GitHub releases (GitHub, Inc.) of this site's public repository, the official location of the app files. Like any server, GitHub sees the downloader's IP address and counts downloads of each file. We only see the total number of downloads, not who downloaded.",
            "The “Buy a coffee” button leads to buycoffee.to. Support is voluntary and happens on that site under its terms; this site does not pass any data to it. In the app, this button goes through a short page, vitalio-app.com/kawa/, which counts the visit in our statistics (place in the app and version number) and immediately redirects to buycoffee.to.",
            "Links to the Vitalio WhatsApp channel and Facebook page (on the site and in the app) open those services. Following happens there, under WhatsApp and Facebook terms; the site and app pass nothing to them and do not check whether you follow. The channel QR code is generated when the site is built, with no external service.",
        ]),
        ("Legal basis and your rights", [
            "App data is stored and processed only by you, on your phone; the publisher has no access to it.",
            "Website data (server logs, anonymous statistics) is processed on the basis of legitimate interest: running, securing and improving the site (Art. 6(1)(f) GDPR). Reviews are published on the basis of your consent (Art. 6(1)(a) GDPR), which you can withdraw at any time. E-mails: to reply (Art. 6(1)(f) GDPR).",
            "You have the right to access, rectify, erase and restrict processing of your data and to object, and the right to lodge a complaint with the Polish supervisory authority, the President of the Personal Data Protection Office (uodo.gov.pl).",
        ]),
        ("Changes", ["Any changes to this policy will be published on this page with a new date."]),
    ],
}


def privacy(lang):
    t = T[lang]
    path = t["privacy_url"]
    body = "".join(f"<h2>{e(h)}</h2><ul>{''.join(f'<li>{p}</li>' for p in ps)}</ul>" for h, ps in PRIVACY[lang])
    upd = ("Ostatnia aktualizacja: " if lang == "pl" else "Last updated: ") + short_date(PRIVACY_DATE, lang)
    bc = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": f"{SITE}{path}#page", "url": f"{SITE}{path}", "name": t["pp_title"], "inLanguage": "pl-PL" if lang == "pl" else "en",
         "isPartOf": {"@id": f"{SITE}/#website"}, "dateModified": PRIVACY_DATE},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Vitalio", "item": f"{SITE}{t['prefix']}/"},
            {"@type": "ListItem", "position": 2, "name": t["pp_h"], "item": f"{SITE}{path}"}]}]}
    extra = f'<script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>'
    return "\n".join([head(lang, t["pp_title"], t["desc"], path, "/prywatnosc/", "/en/privacy/", extra), "<body>", "<!--SPRITE-->", header(lang, "doc"),
                      f'<main id="main" class="doc"><nav class="crumbs" aria-label="{"Ścieżka" if lang == "pl" else "Breadcrumb"}"><a href="{t["prefix"]}/">Vitalio</a> / <span aria-current="page">{e(t["pp_h"])}</span></nav><h1>{e(t["pp_h"])}</h1><p>{upd}</p>{body}</main>', footer(lang)])

# Samouczek (27–28.12.2026, Janek): treść w tools/tutorial.py, grupy tematyczne i wyszukiwarka na żywo (app.js).
from tutorial import TUTORIAL, TUTORIAL_DATE, AI_CHATS, AI_CHATS_LABEL, AI_CHATS_NOTE, GROUP_ICONS, WARN_IDS  # noqa: E402


# Linki do samouczka na stronie głównej (Janek 28.12.2026): instalacja i pod FAQ.
HOME_TUT = {
    "pl": {"install": "Pierwszy raz instalujesz aplikację z pliku?", "install_link": "Zobacz poradnik krok po kroku", "install_id": "instalacja",
           "faq": "Nie ma tu Twojego pytania?", "faq_link": "Zajrzyj do samouczka: krótkie poradniki krok po kroku"},
    "en": {"install": "Installing an app from a file for the first time?", "install_link": "See the step-by-step guide", "install_id": "install",
           "faq": "Your question is not here?", "faq_link": "Check the tutorial: short step-by-step guides"},
}


def _norm(txt):
    """Tekst do wyszukiwarki: małe litery, bez polskich znaków i znaczników HTML (to samo robi app.js z wpisanym słowem)."""
    import unicodedata
    txt = re.sub(r"<[^>]+>", " ", txt).lower().replace("ł", "l")
    return " ".join(unicodedata.normalize("NFKD", txt).encode("ascii", "ignore").decode().split())


def tutorial(lang):
    t, d = T[lang], TUTORIAL[lang]
    path = d["path"]
    chev, n = icon("chevron-right"), 0
    cards, body = [], []
    for gid, gtitle, secs in d["groups"]:
        gi = icon(GROUP_ICONS.get(gid, "book-open"), "ico tut-gi")
        cards.append(f'<div class="tut-cat" data-g="{gid}"><p class="tut-cat-h">{gi}{e(gtitle)}</p><ul>'
                     + "".join(f'<li data-s="{sid}"><a href="#{sid}"><span>{e(h)}</span>{chev}</a></li>' for sid, h, *_ in secs) + "</ul></div>")
        items = []
        for sid, h, shot, steps, tip, kw in secs:
            hay = _norm(" ".join([h, kw, tip] + steps))
            chats = ""
            if sid == "import":
                chats = (f'<div class="tut-chats"><p>{e(AI_CHATS_LABEL[lang])}</p><ul>'
                         + "".join(f'<li><a href="{u}" rel="nofollow noopener noreferrer" target="_blank" data-umami-event="czat-ai" data-umami-event-czat="{e(nm)}">{e(nm)}</a></li>' for nm, u in AI_CHATS)
                         + f'</ul><p class="meta">{e(AI_CHATS_NOTE[lang])}</p></div>')
            fig = f'<figure class="tut-shot">{shot_img(shot, h, "(max-width: 640px) 60vw, 240px", lazy=n > 0)}</figure>' if shot else ""
            if sid in WARN_IDS:
                note = f'<p class="tut-tip tut-warn" role="note">{icon("triangle-alert")}<span><strong>{e(d["warn"])}.</strong> {tip}</span></p>'
            else:
                note = f'<p class="tut-tip">{icon("info")}<span>{tip}</span></p>'
            items.append(f'<section class="tut" id="{sid}" data-k="{e(hay)}"><h3>{e(h)}</h3><div class="tut-grid{"" if shot else " no-shot"}">'
                         f'<ol class="tut-steps" aria-label="{e(d["steps_label"])}">{"".join(f"<li>{x}</li>" for x in steps)}</ol>{fig}</div>'
                         f'{chats}{note}<p class="tut-back"><a href="#tut-toc">{icon("arrow-up")}{e(d["all"])}</a></p></section>')
            n += 1
        body.append(f'<div class="tut-group" id="{gid}" data-g="{gid}"><h2>{icon(GROUP_ICONS.get(gid, "book-open"), "ico tut-gi")}{e(gtitle)}</h2>{"".join(items)}</div>')
    search = (f'<div class="tut-search" role="search"><label class="sr" for="tut-q">{e(d["search_label"])}</label>'
              f'{icon("search")}<input id="tut-q" type="search" placeholder="{e(d["search_ph"])}" autocomplete="off" enterkeyhint="search">'
              f'<button class="tut-clear" id="tut-clear" type="button" aria-label="{e(d["clear"])}" hidden>{icon("x")}</button>'
              f'<p class="meta" id="tut-count" aria-live="polite" data-found="{e(d["found"])}" hidden></p>'
              f'<p class="tut-none" id="tut-none" hidden>{e(d["none"])} <a href="mailto:{CONTACT}">{CONTACT}</a></p></div>')
    toc = f'<nav class="tut-index" id="tut-toc" aria-label="{e(d["toc"])}">{"".join(cards)}</nav>'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": f"{SITE}{path}#page", "url": f"{SITE}{path}", "name": d["title"], "description": d["desc"],
         "inLanguage": "pl-PL" if lang == "pl" else "en", "isPartOf": {"@id": f"{SITE}/#website"}, "dateModified": TUTORIAL_DATE},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Vitalio", "item": f"{SITE}{t['prefix']}/"},
            {"@type": "ListItem", "position": 2, "name": d["crumb"], "item": f"{SITE}{path}"}]}]}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    crumbs = "Ścieżka" if lang == "pl" else "Breadcrumb"
    return "\n".join([head(lang, d["title"], d["desc"], path, "/start/", "/en/start/", extra,
             og=("og-start.png?v=1" if lang == "pl" else "og-start-en.png?v=1", "Vitalio: poznaj aplikację krok po kroku. Samouczek." if lang == "pl" else "Vitalio: get to know the app step by step. Tutorial.")), "<body>", "<!--SPRITE-->", header(lang, "start"),
        f'<main id="main" class="doc tutorial"><nav class="crumbs" aria-label="{crumbs}"><a href="{t["prefix"]}/">Vitalio</a> / <span aria-current="page">{e(d["crumb"])}</span></nav>'
        f'<h1>{e(d["h1"])}</h1><p class="tut-lead">{e(d["lead"])}</p>{search}{toc}{"".join(body)}'
        f'<div class="tut-cta"><p class="tut-cta-q">{e(d["dl_q"])}</p><a class="btn btn-primary" href="{t["prefix"]}/#{IDS[lang]["download"]}" data-umami-event="samouczek-pobierz">{icon("download")}{e(d["dl"])}</a></div>'
        f'<p><a href="{t["prefix"]}/">{e(d["back"])}</a></p></main>', footer(lang)])


PRIVACY_DATE = "2027-01-02"  # dane wydawcy, podstawy prawne i prawa (analiza prawna 19.12.2026)
# Wersja pliku app.js w adresie = skrót jego treści: plik ma nagłówek „immutable”, więc data w adresie powodowała,
# że telefon po kilku wdrożeniach jednego dnia trzymał starą wersję skryptu (zgłoszenie 12.12.2026).
STAMP = LATEST["version"] + "-" + __import__("hashlib").sha256((SRC / "app.js").read_bytes()).hexdigest()[:10]


def minify_html(h):
    """Usuwa zbędne odstępy między znacznikami (bez dotykania <pre>, którego strona nie używa)."""
    return re.sub(r">\s+<", "><", re.sub(r"\n\s*", "\n", h)).strip()


def main():
    _check_duplicate_keys()
    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "assets").mkdir(parents=True)
    shutil.copytree(SRC / "assets" / "fonts", DIST / "assets" / "fonts")
    shutil.copytree(SRC / "assets" / "video", DIST / "assets" / "video")
    shutil.copy(ROOT / "LICENSES" / "inter-OFL-1.1.txt", DIST / "assets" / "fonts" / "OFL.txt")
    shutil.copytree(SRC / "assets" / "img", DIST / "assets" / "img", ignore=shutil.ignore_patterns("logo-256.png", "logo-dark-256.png"))
    (DIST / "assets" / "app.js").write_text(minify_js((SRC / "app.js").read_text(encoding="utf-8")), encoding="utf-8")
    shutil.copy(SRC / "favicon.ico", DIST / "favicon.ico")
    # Weryfikacja własności w Google Search Console (Janek 25.12.2026): plik musi leżeć w katalogu głównym bez zmian.
    for f in SRC.glob("google*.html"):
        shutil.copy(f, DIST / f.name)
    # APK nie trafia na Netlify; stare linki /apk/... przekierowujemy do GitHub Releases.
    # Krótki link z polecenia w aplikacji (1.13.1): /polec pokazuje stronę główną bez przekierowania (200), żeby komunikatory
    # zawsze zbudowały podgląd z og:image (Janek 15.12.2026). W statystykach (Umami) polecenia to wejścia na ścieżkę /polec.
    # Stary adres Netlify → własna domena (27.12.2026; Netlify nie przekierowuje sam, a „Zmiana adresu” w Search Console wymaga 301).
    # Podgląd staging--vitalio-android.netlify.app to inny host, więc działa dalej.
    # utm_source=stary-adres (Janek 29.12.2026): w Umami widać wejścia ze starego adresu, czyli głównie z aplikacji do 1.13.2
    # (mają go wbudowanego i nie dopisują UTM) oraz ze starych linków; strony mają canonical, więc dla Google adres zostaje czysty.
    # Cloudflare Pages (HOST=cloudflare, od 02.01.2027) nie obsługuje przekierowań po nazwie hosta; stary adres *.netlify.app
    # zostaje na Netlify (ostatnie tamtejsze wdrożenie ma tę regułę).
    old_host = "" if CLOUDFLARE else "https://vitalio-android.netlify.app/* https://vitalio-app.com/:splat?utm_source=stary-adres 301!\n"
    (DIST / "_redirects").write_text(old_host +
                                     "/polec /index.html 200\n/polec/ /index.html 200\n"
        + "".join(f"/apk/vitalio-{r['version']}.apk {dl_url(r)} 302\n" for r in RELEASES), encoding="utf-8")
    shutil.copy(ROOT / "releases.json", DIST / "releases.json")
    pages = {"index.html": home("pl"), "en/index.html": home("en"), "prywatnosc/index.html": privacy("pl"), "en/privacy/index.html": privacy("en")}
    pages["start/index.html"] = tutorial("pl")
    pages["en/start/index.html"] = tutorial("en")
    pages["dziekujemy/index.html"] = thank_you("pl")
    pages["en/thank-you/index.html"] = thank_you("en")
    pages["profil-rodzinny/index.html"] = family("pl")
    pages["kawa/index.html"] = coffee_redirect()
    pages["en/family-profile/index.html"] = family("en")
    pages["404.html"] = "\n".join([head("pl", "Nie znaleziono: Vitalio", T["pl"]["desc"], "/", "/", "/en/", robots="noindex"), "<body>", "<!--SPRITE-->", header("pl", "doc"),
                    '<main id="main" class="doc"><h1>Nie ma takiej strony</h1><p>Strona mogła zostać przeniesiona. '
                    '<a href="/">Wróć na stronę główną</a> albo <a href="/#pobierz">pobierz najnowszą wersję</a>.</p>'
                    '<p lang="en">Page not found. <a href="/en/">Go to the home page</a>.</p></main>', footer("pl")])
    sp = sprite()
    for p, content in pages.items():
        out = DIST / p
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(minify_html(content.replace("<!--SPRITE-->", sp)), encoding="utf-8")
    # CSP z hashami jedynego inline CSS i skryptu motywu (bez 'unsafe-inline').
    # Umami Cloud (region EU) może wysyłać zdarzenia na inne subdomeny niż cloud.umami.is, stąd wildcard (26.12.2026: zero wizyt na produkcji).
    ua_src, ua_conn = (" https://cloud.umami.is", " https://*.umami.is https://*.umami.dev") if UMAMI_ID else ("", "")
    csp = ("default-src 'self'; img-src 'self' data:; style-src 'self' " + csp_hash(CSS) + "; script-src 'self' " + csp_hash(THEME_JS) + ua_src +
           "; font-src 'self'; connect-src 'self'" + ua_conn + "; manifest-src 'self'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; object-src 'none'; upgrade-insecure-requests")
    # Na Netlify pozostałe nagłówki są w netlify.toml; Cloudflare Pages czyta tylko _headers, więc tam dopisujemy je tutaj.
    # Podgląd (NOINDEX=1, np. staging) nie trafia do wyszukiwarek.
    extra = ""
    if CLOUDFLARE:
        extra = ("  Referrer-Policy: no-referrer\n  X-Content-Type-Options: nosniff\n"
                 "  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()\n  Strict-Transport-Security: max-age=31536000\n"
                 + ("  X-Robots-Tag: noindex\n" if os.environ.get("NOINDEX") else "")
                 + "/apk/*\n  Content-Type: application/vnd.android.package-archive\n  Content-Disposition: attachment\n  Cache-Control: public, max-age=31536000, immutable\n"
                 "/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n"
                 "/assets/app.js\n  Cache-Control: public, max-age=31536000, immutable\n"
                 "/assets/img/*\n  Cache-Control: public, max-age=604800\n"
                 "/releases.json\n  Cache-Control: public, max-age=300\n  Access-Control-Allow-Origin: *\n")
    (DIST / "_headers").write_text(f"/*\n  Content-Security-Policy: {csp}\n" + extra, encoding="utf-8")
    (DIST / "site.webmanifest").write_text(json.dumps({
        "name": "Vitalio", "short_name": "Vitalio", "description": T["pl"]["desc"], "start_url": "/", "lang": "pl",
        "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}],
        "theme_color": "#B12E48", "background_color": "#F5F6FA", "display": "browser"}, ensure_ascii=False), encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /404.html\nDisallow: /dziekujemy/\nDisallow: /en/thank-you/\nDisallow: /profil-rodzinny/\nDisallow: /kawa/\nDisallow: /en/family-profile/\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    lastmod = {"/": LATEST["date"], "/en/": LATEST["date"], "/prywatnosc/": PRIVACY_DATE, "/en/privacy/": PRIVACY_DATE,
               "/start/": TUTORIAL_DATE, "/en/start/": TUTORIAL_DATE}
    items = []
    for pl, en in (("/", "/en/"), ("/start/", "/en/start/"), ("/prywatnosc/", "/en/privacy/")):
        for loc in (pl, en):
            img = "".join(f"<image:image><image:loc>{SITE}/assets/img/shots/{k}.webp</image:loc></image:image>"
                          for k in ("przeglad", "wyniki", "terminy", "aktywnosc")) if loc in ("/", "/en/") else ""
            items.append(f"<url><loc>{SITE}{loc}</loc><lastmod>{lastmod[loc]}</lastmod>"
                         f'<xhtml:link rel="alternate" hreflang="pl" href="{SITE}{pl}"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>'
                         f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{pl}"/>{img}</url>')
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                      'xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">'
                                      + "".join(items) + "</urlset>\n", encoding="utf-8")
    print(f"Zbudowano dist/ (wersja {LATEST['version']}, wydań: {len(RELEASES)}, adres: {SITE})")


if __name__ == "__main__":
    main()
