# Start dla agentów (dowolny asystent AI lub nowa osoba)

Statyczna strona i centrum pobierania aplikacji Vitalio (Android, offline). Budowa: `tools/build.py` → `dist/`, hosting Netlify (produkcja: `main`, podgląd: `staging`). Właściciel: Janek.

Czytaj w tej kolejności:
1. `CLAUDE.md`: tryb pracy, budżet wdrożeń Netlify (kredyty, reset 24. dnia), zasady treści. Obowiązuje każdego agenta.
2. `TODO.md`: kolejka zmian (realizacja paczką po „rób”).
3. Rejestr decyzji całego produktu: `docs/DECISIONS.md` w repo aplikacji `dev-jq/vitalio-android` (prywatne) oraz jego `AGENTS.md`.

Najważniejsze: zmiany najpierw na `staging` (bez kosztu), na `main` jedna paczka po decyzji Janka; teksty PL i EN, bez długich myślników, daty dd.MM.yyyy; opinie tylko prawdziwe; bez zasobów z innych serwisów (bez YouTube, CDN); APK publikuje CI repo aplikacji (`apk/`, `releases.json`).
