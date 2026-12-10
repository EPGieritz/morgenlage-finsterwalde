#!/usr/bin/env python3
"""Prüft die Tagesdatei und erzeugt daraus latest.json, archive.json und vorlesen.txt.

Aufruf: python3 scripts/build.py data/2026-12-08.json
Bricht mit Fehlermeldung ab, wenn die Tagesdatei nicht dem Format entspricht.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
WEEKDAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]


def fail(msg):
    sys.exit(f"FEHLER: {msg}")


def check(day):
    if not DATE_RE.match(str(day.get("date", ""))):
        fail("Feld 'date' fehlt oder ist nicht JJJJ-MM-TT")
    secs = day.get("sections")
    if not isinstance(secs, list) or not secs:
        fail("'sections' fehlt oder ist leer")
    for s in secs:
        for k in ("id", "title", "items"):
            if k not in s:
                fail(f"Rubrik ohne Feld '{k}'")
        for i, it in enumerate(s["items"]):
            where = f"{s['id']}[{i}]"
            for k in ("tag", "hl", "facts", "src", "url"):
                if not it.get(k):
                    fail(f"{where}: Feld '{k}' fehlt")
            if not isinstance(it["facts"], list) or not 1 <= len(it["facts"]) <= 4:
                fail(f"{where}: 'facts' muss 1 bis 4 Sätze enthalten")
            if not str(it["url"]).startswith("https://"):
                fail(f"{where}: 'url' muss mit https:// beginnen")
            d = it.get("date", "")
            if d and not DATE_RE.match(d):
                fail(f"{where}: 'date' muss JJJJ-MM-TT oder leer sein")
            if len(it["hl"]) > 140:
                fail(f"{where}: Schlagzeile länger als 140 Zeichen")


def spoken_date(iso):
    d = date.fromisoformat(iso)
    return f"{WEEKDAYS[d.weekday()]}, {d.day}. {MONTHS[d.month - 1]} {d.year}"


def main():
    if len(sys.argv) != 2:
        fail("Aufruf: python3 scripts/build.py data/JJJJ-MM-TT.json")
    src = Path(sys.argv[1])
    day = json.loads(src.read_text(encoding="utf-8"))
    check(day)
    if src.stem != day["date"]:
        fail(f"Dateiname {src.name} passt nicht zu date={day['date']}")

    order = ["city","biz","it","mobil","ce","ki","btc"]
    day["sections"].sort(key=lambda s: order.index(s["id"]) if s["id"] in order else 99)
    (DATA / "latest.json").write_text(json.dumps(day, ensure_ascii=False, indent=1), encoding="utf-8")

    dates = sorted((p.stem for p in DATA.glob("*.json") if DATE_RE.match(p.stem)), reverse=True)
    (DATA / "archive.json").write_text(json.dumps(dates[:60]), encoding="utf-8")

    n = sum(len(s["items"]) for s in day["sections"])
    lines = [f"Guten Morgen. Die Morgenlage für Finsterwalde, {spoken_date(day['date'])}. {n} Meldungen."]
    for s in day["sections"]:
        if s["items"]:
            lines.append(f"{s['title']}.")
            lines += [it["hl"].rstrip(".") + "." for it in s["items"]]
    lines.append("Details stehen auf der Seite.")
    (DATA / "vorlesen.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"OK: {day['date']}, {n} Meldungen, Archiv mit {len(dates)} Tagen")


if __name__ == "__main__":
    main()
