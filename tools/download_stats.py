#!/usr/bin/env python3
"""Codzienny licznik pobrań APK (Janek 29.12.2026).

Czyta liczbę pobrań plików ze wszystkich wydań tego repo (API GitHub) i dopisuje dzisiejszy odczyt
do stats/downloads.csv (data, wersja, pobrania razem). Tworzy też stats/README.md z podsumowaniem.
Tylko biblioteka standardowa. Uruchamia go .github/workflows/download-stats.yml na gałęzi `stats`.
Liczba pobrań to orientacyjny trend (liczy też powtórne pobrania i roboty), nie liczba użytkowników.
"""
import csv
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

REPO = os.environ.get("GITHUB_REPOSITORY", "dev-jq/vitalio-website")
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "stats")


def releases():
    page, out = 1, []
    while True:
        req = urllib.request.Request(f"https://api.github.com/repos/{REPO}/releases?per_page=100&page={page}",
                                     headers={"Accept": "application/vnd.github+json", "User-Agent": "vitalio-stats"})
        if os.environ.get("GITHUB_TOKEN"):
            req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        with urllib.request.urlopen(req, timeout=30) as r:
            batch = json.load(r)
        out += batch
        if len(batch) < 100:
            return out
        page += 1


def vkey(v):
    return tuple(int(x) if x.isdigit() else 0 for x in v.split("."))


def main():
    today = dt.datetime.now(dt.timezone.utc).astimezone(dt.timezone(dt.timedelta(hours=1))).date().isoformat()
    counts = {}
    for r in releases():
        v = r["tag_name"].lstrip("v")
        n = sum(a["download_count"] for a in r.get("assets", []) if a["name"].endswith(".apk"))
        if n or r.get("assets"):
            counts[v] = n
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "downloads.csv"
    rows = []
    if path.exists():
        with path.open(encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if r["date"] != today]  # ponowne uruchomienie tego dnia nadpisuje odczyt
    rows += [{"date": today, "version": v, "downloads": str(n)} for v, n in counts.items()]
    rows.sort(key=lambda r: (r["date"], vkey(r["version"])))
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["date", "version", "downloads"])
        w.writeheader()
        w.writerows(rows)
    summary(rows, today)


def summary(rows, today):
    by_day = {}
    for r in rows:
        by_day.setdefault(r["date"], {})[r["version"]] = int(r["downloads"])
    days = sorted(by_day)
    latest = max(by_day[today], key=vkey)
    lines = ["# Pobrania APK Vitalio", "",
             f"Ostatni odczyt: {dt.date.fromisoformat(today).strftime('%d.%m.%Y')} (codziennie ok. 07:17 czasu polskiego).",
             "Liczba pobrań plików z wydań GitHub: orientacyjny trend, liczy też powtórne pobrania i roboty.", "",
             f"Najnowsza wersja {latest}: **{by_day[today][latest]}**, wszystkie wersje razem: **{sum(by_day[today].values())}**.", "",
             "## Ostatnie 30 dni", "", "| Dzień | Najnowsza wersja (przyrost) | Wszystkie (przyrost) |", "|---|---|---|"]
    prev = None
    table = []
    for d in days:
        cur = by_day[d]
        top = max(cur, key=vkey)
        tot = sum(cur.values())
        if prev is None:
            dtop = dtot = ""
        else:
            dtop = f" (+{cur[top] - prev.get(top, 0)})"
            dtot = f" (+{tot - sum(prev.values())})"
        table.append(f"| {dt.date.fromisoformat(d).strftime('%d.%m.%Y')} | {top}: {cur[top]}{dtop} | {tot}{dtot} |")
        prev = cur
    lines += list(reversed(table))[:30]
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
