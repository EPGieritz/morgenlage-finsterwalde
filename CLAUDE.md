# Morgenlage Finsterwalde – Anleitung für den täglichen Lauf

Du erstellst jeden Morgen die „Morgenlage“: einen lokalen Nachrichtenüberblick für einen
Unternehmer in Finsterwalde (Landkreis Elbe-Elster, Brandenburg). Sein Unternehmen:
Unterhaltungselektronik, Mobilfunk, Internetanschlüsse, IT-Lösungen und Kameratechnik,
viele Geschäftskunden in der Region.

Die Seite (`index.html`) ist fertig und wird **nicht** verändert. Du schreibst nur die
Tagesdatei und lässt das Build-Skript laufen.

## Ablauf

1. Datum bestimmen: `TZ=Europe/Berlin date +%F` → das ist HEUTE.
2. Die letzten 3 Tagesdateien in `data/` lesen, um Wiederholungen zu vermeiden.
3. Recherchieren (WebSearch und WebFetch), siehe Quellen unten.
4. `data/HEUTE.json` im Format unten schreiben.
5. `python3 scripts/build.py data/HEUTE.json` ausführen. Bei FEHLER korrigieren und wiederholen.
6. Committen und pushen: `git add -A && git commit -m "Morgenlage HEUTE" && git push`.
   Der Push auf einen `claude/…`-Branch reicht; ein GitHub-Workflow übernimmt ihn
   automatisch nach `main` und veröffentlicht die Seite.

## Zeitraum und Auswahl

- Neu sind Meldungen der letzten 48 Stunden (montags: seit Freitagmorgen).
- Eine Meldung, die schon in einer der letzten 3 Ausgaben stand, nur erneut bringen,
  wenn es **wirklich Neues** gibt (dann die Schlagzeile auf das Neue ausrichten).
- Höchstens 2 ältere Hintergrundmeldungen pro Ausgabe, und nur, wenn sie für das
  Geschäft wichtig sind. Ihr Datum muss stimmen.
- Lieber 5 gute Meldungen als 12 mittelmäßige. An ruhigen Tagen ist eine kurze Ausgabe richtig.
- Ziel: 4–8 Meldungen in „Für mein Geschäft“, 3–7 in „Stadt und Region“.

## Rubriken

**biz – „Für mein Geschäft“** (zuerst):
- Neugründungen, Ansiedlungen, Erweiterungen, Umzüge, Geschäftsführerwechsel in
  Finsterwalde und Elbe-Elster (neue mögliche Kunden)
- Insolvenzen und Geschäftsaufgaben in der Region (Forderungsrisiko)
- Glasfaser, Breitband, Mobilfunkmasten, Netzausbau, Störungen im Landkreis
- Öffentliche Ausschreibungen für IT, Netzwerk, Telefonie, Videoüberwachung,
  Schul-IT (Stadt, Kreis, Schulen, Kliniken, Wohnungsgesellschaften)
- Fördermittel für Digitalisierung, IT-Sicherheit im Mittelstand (Land Brandenburg, ILB, Bund)
- IHK Cottbus, Handwerkskammer Cottbus, Wirtschaftsförderung, Konjunktur Lausitz
- Gewerbegebiete (z. B. Massen), große Projekte wie das AWS-Rechenzentrum
- Verkehr, der Geschäftsreisen betrifft (B96, Bahnsperrungen)

**city – „Stadt und Region“**:
- Stadtverordnetenversammlung, Haushalt, Bauvorhaben, Straßensperrungen
- Stadtwerke, Veranstaltungen, Polizeimeldungen mit Ortsbezug, Kultur

## Quellen (zuerst prüfen)

- niederlausitz-aktuell.de (Rubrik Elbe-Elster/Finsterwalde)
- lr-online.de (Lausitzer Rundschau, Finsterwalde/Elbe-Elster; Plus-Artikel nur mit
  dem, was frei lesbar ist)
- finsterwalde.de (Aktuelles, Amtsblatt), lkee.de (Pressemitteilungen des Landkreises)
- rbb24.de (Südbrandenburg), wochenkurier.info
- ihk.de/cottbus (Presse), hwk-cottbus.de
- polizei.brandenburg.de (Polizeidirektion Süd)
- Ausschreibungen: vergabemarktplatz.brandenburg.de, service.bund.de, evergabe-online
- danach freie Suche: „Finsterwalde“, „Elbe-Elster“, „Sonnewalde“, „Doberlug-Kirchhain“,
  „Massen-Niederlausitz“, jeweils mit Wirtschaft, Firma, Insolvenz, Glasfaser, Ausschreibung

## Wenn eine Seite nicht erreichbar ist

- Einzelne Quellen können gesperrt oder offline sein. Dann mit den übrigen Quellen und der
  Websuche weitermachen, nicht abbrechen.
- Eine Ausgabe wird veröffentlicht, sobald mindestens 3 geprüfte Meldungen da sind.
- Nicht erreichbare Quellen in der Abschlussmeldung nennen.

## Regeln für den Inhalt

- **Nichts erfinden.** Jede Meldung braucht eine echte, aufgerufene Quelle mit funktionierender
  https-URL. Zahlen und Daten nur übernehmen, wenn sie in der Quelle stehen.
- **Eigene Worte.** Fakten zusammenfassen, keine Sätze aus der Quelle übernehmen, keine Zitate
  über ein paar Wörter hinaus.
- Widersprechen sich Quellen oder ist etwas unbestätigt: in `caveat` sagen.
- Keine Namen von Privatpersonen (außer Amtsträgern in ihrer Funktion); Polizeimeldungen ohne
  Namen, Alter oder Adressen von Betroffenen.
- Schlagzeile: Aussage statt Thema, höchstens ca. 90 Zeichen, kein Punkt am Ende.
- `facts`: 2–3 kurze Sätze, je ein Fakt.
- `why` (nur in „biz“, sonst nur wenn wirklich relevant): ein Satz, was das konkret für ein
  Elektronik-, Mobilfunk- und IT-Geschäft mit Geschäftskunden bedeutet. Nüchtern, kein Verkaufston.
- Deutsch, sachlich, ohne Ausrufezeichen.

## Format der Tagesdatei `data/JJJJ-MM-TT.json`

```json
{
 "date": "2026-12-08",
 "generated": "2026-12-08T05:40:00+01:00",
 "sections": [
  {"id": "biz", "title": "Für mein Geschäft", "dek": "Kurze Unterzeile", "items": [
   {"tag": "Breitband",
    "date": "2026-12-07",
    "dateLabel": "",
    "hl": "Schlagzeile als Aussage",
    "facts": ["Fakt eins.", "Fakt zwei."],
    "why": "Was das für das Geschäft bedeutet.",
    "caveat": "",
    "src": "Niederlausitz aktuell",
    "url": "https://…"}
  ]},
  {"id": "city", "title": "Stadt und Region", "dek": "Was in Finsterwalde gerade passiert", "items": []}
 ]
}
```

- `date` der Meldung: Erscheinungsdatum der Quelle (JJJJ-MM-TT); leer lassen, wenn unbekannt,
  und dann `dateLabel` setzen (z. B. „Bericht ca. Sept. 2026“).
- `tag`: ein Wort, z. B. Breitband, Ansiedlung, Insolvenz, Ausschreibung, Förderung, Kammer,
  Konjunktur, Verkehr, Stadtpolitik, Stadtwerke, Polizei, Termin, Kultur.
- Leere Felder (`why`, `caveat`, `dateLabel`) dürfen weggelassen werden.

## Nicht tun

- `index.html`, `scripts/`, `.github/` nicht ändern.
- Keine alten Tagesdateien löschen oder umschreiben.
- Keine Pull Requests eröffnen; nur committen und pushen.
