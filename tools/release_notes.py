#!/usr/bin/env python3
"""Opis wydania GitHub dla wersji z releases.json (PL i EN, suma SHA-256). Użycie: release_notes.py <wersja>"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
v = sys.argv[1]
r = next(x for x in json.loads((ROOT / "releases.json").read_text(encoding="utf-8"))["releases"] if x["version"] == v)
out = []
for lang in ("pl", "en"):
    n = r.get("notes", {}).get(lang)
    if n:
        out.append(f"### {n['title']}")
        out += [f"- {i}" for i in n["items"]]
        out.append("")
out.append(f"SHA-256: `{r['sha256']}`")
out.append("")
out.append("Instalacja i opis: https://vitalio-android.netlify.app · Installation: https://vitalio-android.netlify.app/en/")
print("\n".join(out))
