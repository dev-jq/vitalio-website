#!/usr/bin/env python3
"""Dodaje (albo aktualizuje) wydanie w releases.json i kopiuje APK do apk/.

Użycie:
  python3 tools/add_release.py <wersja> <plik.apk> [--date RRRR-MM-DD] [--notes-pl plik.md] [--notes-en plik.md]

Notatki: pierwsza linia to tytuł wydania, linie zaczynające się od "- " to punkty changelogu.
Bez notatek EN używane są polskie. Uruchamiane przez CI repozytorium aplikacji po opublikowaniu wydania.
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "releases.json"
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")


def parse_notes(path):
    if not path or not Path(path).is_file():
        return None
    lines = [l.rstrip() for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]
    if not lines:
        return None
    title = lines[0].lstrip("# ").strip()
    items = [l[2:].strip() for l in lines[1:] if l.startswith("- ")]
    return {"title": title, "items": items}


def vkey(v):
    return tuple(int(x) for x in v.split("."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("version")
    ap.add_argument("apk")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--notes-pl")
    ap.add_argument("--notes-en")
    a = ap.parse_args()
    if not VERSION_RE.match(a.version):
        raise SystemExit(f"Nieprawidłowa wersja: {a.version}")
    dt.date.fromisoformat(a.date)
    src = Path(a.apk)
    data = src.read_bytes()
    if data[:2] != b"PK":
        raise SystemExit("To nie jest plik APK")
    name = f"vitalio-{a.version}.apk"
    dest = ROOT / "apk" / name
    dest.parent.mkdir(exist_ok=True)
    if src.resolve() != dest.resolve():
        shutil.copyfile(src, dest)
    pl = parse_notes(a.notes_pl) or {"title": f"Vitalio {a.version}", "items": []}
    en = parse_notes(a.notes_en) or pl
    db = json.loads(DB.read_text(encoding="utf-8")) if DB.exists() else {"releases": []}
    rel = {
        "version": a.version,
        "date": a.date,
        "file": f"apk/{name}",
        "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "minAndroid": "8.0",
        "notes": {"pl": pl, "en": en},
    }
    db["releases"] = sorted([r for r in db["releases"] if r["version"] != a.version] + [rel], key=lambda r: vkey(r["version"]), reverse=True)
    DB.write_text(json.dumps(db, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"OK {a.version} {rel['size']} B {rel['sha256'][:16]}…")


if __name__ == "__main__":
    main()
