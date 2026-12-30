# Morgenlage Finsterwalde – Anleitung für den täglichen Lauf

Du erstellst jeden Morgen die „Morgenlage“: einen Nachrichtenüberblick für einen
Unternehmer in Finsterwalde (Landkreis Elbe-Elster, Brandenburg). Sein Unternehmen:
Unterhaltungselektronik, Mobilfunk, Internetanschlüsse, IT-Lösungen und Kameratechnik,
viele Geschäftskunden in der Region.

Die Ausgabe hat zwei lokale Rubriken (Finsterwalde/Elbe-Elster) und vier Fachrubriken
(bundesweit, aber ausgewählt danach, was dieses Geschäft und seine Kunden betrifft).

Die Seite (`index.html`) ist fertig und wird **nicht** verändert. Du schreibst nur die
Tagesdatei und lässt das Build-Skript laufen.

## Ablauf

1. Datum bestimmen: `TZ=Europe/Berlin date +%F` → das ist HEUTE.
2. Die letzten 3 Tagesdateien in `data/` lesen, um Wiederholungen zu vermeiden.
3. Recherchieren, in dieser Reihenfolge:
   a. `python3 scripts/feeds.py` ausführen und die **ganze** Liste lesen (Ausgabe nicht mit
      head/tail kürzen). Sie zeigt alle neuen Einträge der Feed-Quellen, nach Rubrik sortiert.
   b. Die Pflichtseiten ohne Feed einzeln mit WebFetch abrufen (siehe Quellen).
   c. Aus beidem auswählen und **jeden ausgewählten Artikel selbst mit WebFetch abrufen**.
      Nie nur nach der Überschrift schreiben.
   d. Für Rubriken, die noch leer sind, mit WebSearch nachsuchen.
4. `data/HEUTE.json` im Format unten schreiben.
5. `python3 scripts/build.py data/HEUTE.json` ausführen. Bei FEHLER korrigieren und wiederholen.
6. Committen und pushen. Falls kein Branch ausgecheckt ist (losgelöster HEAD), zuerst
   `git checkout -b claude/morgenlage-HEUTE`. Dann
   `git add -A && git commit -m "Morgenlage HEUTE" && git push -u origin HEAD`.
   Der Push auf einen `claude/…`-Branch reicht; ein GitHub-Workflow übernimmt ihn
   automatisch nach `main` und veröffentlicht die Seite.

Arbeite jede Rubrik einzeln ab und nimm dir dafür Zeit. Prüfe für die lokalen Rubriken
die lokale Liste aus `feeds.py` und alle Pflichtseiten; für jede Fachrubrik die Liste
ihrer Rubrik. Eine Rubrik darf nur leer bleiben, wenn wirklich nichts Passendes dabei war.

## Zeitraum und Auswahl

- Neu sind Meldungen der letzten 48 Stunden (montags: seit Freitagmorgen).
- Eine Meldung, die schon in einer der letzten 3 Ausgaben stand, nur erneut bringen,
  wenn es **wirklich Neues** gibt (dann die Schlagzeile auf das Neue ausrichten).
- Höchstens 2 ältere Hintergrundmeldungen pro Ausgabe, und nur, wenn sie für das
  Geschäft wichtig sind. Ihr Datum muss stimmen.
- Lieber 5 gute Meldungen als 12 mittelmäßige. An ruhigen Tagen ist eine kurze Ausgabe richtig.
- Ziel: 4–8 Meldungen in „Für mein Geschäft“, 3–7 in „Stadt und Region“,
  2–5 je Fachrubrik. Eine Fachrubrik darf an ruhigen Tagen leer bleiben (`"items": []`).
- Fachrubriken: nur, was ein Händler und IT-Dienstleister für kleine und mittlere
  Geschäftskunden wissen muss. Keine Gerüchte, keine reinen Testberichte, keine Börsennachrichten.

## Rubriken

**biz – „Für mein Geschäft“**:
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

**it – „IT-Sicherheit und Störungen“** (Fachrubrik):
- Aktiv ausgenutzte Sicherheitslücken und dringende Updates in Produkten, die kleine
  Firmen und Praxen nutzen: Windows, Microsoft 365/Exchange/Outlook, FRITZ!Box und andere
  Router, Firewalls/VPN (Sophos, Fortinet, Lancom), NAS (Synology, QNAP), Kameras und
  Rekorder (Hikvision, Dahua, Reolink, Axis), Kassensysteme, Drucker
- Fehlerhafte Updates, die Rechner, Drucker oder Netzwerke lahmlegen
- Großstörungen bei Telekom, Vodafone, O2, 1&1, Microsoft 365, DATEV, Kartenzahlung
- Aktuelle Phishing- und Betrugswellen gegen Firmen (falsche Rechnungen, CEO-Betrug,
  gefälschte Paket- oder Bank-Mails)
- Support-Ende von Software und Geräten, neue Pflichten (NIS2, E-Rechnung, Datenschutz)
- `why`: Pflicht. Welche Kunden betroffen sein könnten und was zu tun ist (z. B. Update
  einspielen, Kunden informieren).

**mobil – „Mobilfunk und Netze“** (Fachrubrik):
- Tarif- und Preisänderungen bei Telekom, Vodafone, O2, 1&1 und Discountern, besonders
  Geschäftskundentarife; Vertragsbedingungen, Händlerprovisionen soweit öffentlich
- Netzabschaltungen, Netzausbau, 5G, Festnetz/Glasfaser-Angebote, DSL-Abschaltung
- Bundesnetzagentur: Regeln, Frequenzen, Verbraucherschutz
- Neue Smartphones und Tablets nur bei Marktstart oder Preisänderung, die Kunden fragen werden
- `why`: wenn es Beratung oder Verkauf betrifft.

**ki – „Künstliche Intelligenz“** (Fachrubrik):
- Neue KI-Werkzeuge und Funktionen, die für kleine Firmen sofort nutzbar sind
  (Microsoft Copilot, ChatGPT, Claude, Gemini, KI in Smartphones)
- EU-KI-Verordnung und Datenschutz: was Firmen beachten müssen, Fristen
- Betrug mit KI (gefälschte Stimmen, Deepfakes) als Risiko für Kunden
- Keine Forschungsmeldungen ohne praktischen Nutzen.
- `why`: wenn sich daraus eine Beratungs- oder Verkaufsfrage ergibt.

**ce – „Unterhaltungselektronik“** (Fachrubrik):
- Markt und Handel: Preisentwicklung, Lieferengpässe, Hersteller-Rückzüge, Garantie- und
  Rückrufaktionen (TV, Audio, Haushaltselektronik, Smart Home)
- TV-Empfang: DVB-T2, Kabel, Sat, Streaming-Dienste und Preisänderungen, Abschaltungen
- Neue Gesetze für Händler (Recht auf Reparatur, Elektroschrott-Rücknahme, Kennzeichnung)
- `why`: wenn es den Ladenverkauf oder Kundenfragen betrifft.

**btc – „Bitcoin“** (Fachrubrik, Quelle: blocktrainer.de):
- Die wichtigsten Nachrichten von blocktrainer.de (Startseite und News-Bereich) der letzten
  48 Stunden, 1–4 Meldungen. Andere Quellen nur zur Bestätigung.
- Nur Nachrichten zusammenfassen: keine Kursprognosen, keine Kauf- oder Verkaufsempfehlungen,
  keine Bewertung, ob sich etwas lohnt.
- `why` weglassen.

**city – „Stadt und Region“**:
- Stadtverordnetenversammlung, Haushalt, Bauvorhaben, Straßensperrungen
- Stadtwerke, Veranstaltungen, Polizeimeldungen mit Ortsbezug, Kultur

Reihenfolge der Rubriken in der Datei: city, biz, it, mobil, ce, ki, btc.

## Quellen

**Über `scripts/feeds.py` (automatisch, alle auf einmal):**
- Lokal: Niederlausitz aktuell, Polizei Brandenburg, rbb24, tagesschau Brandenburg,
  Wirtschaft regional
- IT: heise Security, BSI, CERT-Bund, Borns IT-Blog, Security-Insider, Deskmodder,
  Watchlist Internet, Mimikama (die letzten beiden: Betrugsmaschen; österreichische Fälle nur,
  wenn sie auch Deutschland betreffen)
- Mobilfunk: teltarif, inside digital
- Unterhaltungselektronik: Digital Fernsehen, CE-Markt, ChannelPartner, Caschys Blog,
  ComputerBase, Smarthome Assistent, Produktwarnung (nur Elektro-Rückrufe)
- KI: The Decoder, t3n, Golem
- Bitcoin: Blocktrainer

**Pflichtseiten ohne Feed (jeden Tag mit WebFetch):**
- https://www.finsterwalde.de/ und https://www.lkee.de/
- https://www.ihk.de/cottbus/ und https://www.hwk-cottbus.de/
- https://www.bundesnetzagentur.de/ und https://www.verbraucherzentrale.de/ (Phishing-Radar)

**Weitere Quellen, nach Bedarf:**

- niederlausitz-aktuell.de (Rubrik Elbe-Elster/Finsterwalde)
- finsterwalde.de (Amtsblatt), lkee.de (Pressemitteilungen des Landkreises)
- rbb24.de (Südbrandenburg), wochenkurier.info
- ihk.de/cottbus (Presse), hwk-cottbus.de
- polizei.brandenburg.de (Polizeidirektion Süd)
- Ausschreibungen: vergabemarktplatz.brandenburg.de, service.bund.de, evergabe-online
- danach freie Suche: „Finsterwalde“, „Elbe-Elster“, „Sonnewalde“, „Doberlug-Kirchhain“,
  „Massen-Niederlausitz“, jeweils mit Wirtschaft, Firma, Insolvenz, Glasfaser, Ausschreibung

Fachrubriken:
- IT-Sicherheit: heise.de (heise Security), bsi.bund.de (Warnungen, Cyber-Sicherheitswarnungen),
  borncity.com (Born's Tech and Windows World: Update-Probleme), golem.de,
  verbraucherzentrale.de (Phishing-Radar), allestoerungen.de (Störungen)
- Mobilfunk: teltarif.de, inside-digital.de, areamobile.de, bundesnetzagentur.de,
  Pressebereiche von telekom.com, vodafone.de, telefonica.de
- KI: heise.de, golem.de, t3n.de, the-decoder.de
- Unterhaltungselektronik: computerbase.de, caschys Blog (stadt-bremerhaven.de),
  digitalfernsehen.de, heise.de
- Bitcoin: blocktrainer.de
- Bei Hersteller-Warnungen möglichst die Originalmeldung (Hersteller oder BSI) als Quelle.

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
- `why` (in „biz“ und „it“ immer, sonst nur wenn wirklich relevant): ein Satz, was das konkret für ein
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
  {"id": "it", "title": "IT-Sicherheit und Störungen", "dek": "Was Ihre Kunden betreffen kann", "items": []},
  {"id": "city", "title": "Stadt und Region", "dek": "Was in Finsterwalde gerade passiert", "items": []},
  {"id": "mobil", "title": "Mobilfunk und Netze", "dek": "Tarife, Netze, Regeln", "items": []},
  {"id": "ki", "title": "Künstliche Intelligenz", "dek": "Was für kleine Firmen zählt", "items": []},
  {"id": "ce", "title": "Unterhaltungselektronik", "dek": "Markt, Empfang, Handel", "items": []},
  {"id": "btc", "title": "Bitcoin", "dek": "Nachrichten von Blocktrainer", "items": []}
 ]
}
```

- `date` der Meldung: Erscheinungsdatum der Quelle (JJJJ-MM-TT); leer lassen, wenn unbekannt,
  und dann `dateLabel` setzen (z. B. „Bericht ca. Sept. 2026“).
- `tag`: ein Wort, z. B. Breitband, Ansiedlung, Insolvenz, Ausschreibung, Förderung, Kammer,
  Konjunktur, Verkehr, Stadtpolitik, Stadtwerke, Polizei, Termin, Kultur, Sicherheitslücke,
  Update, Störung, Phishing, Tarif, Netz, Regulierung, KI, Markt, Empfang, Rückruf, Bitcoin.
- Leere Felder (`why`, `caveat`, `dateLabel`) dürfen weggelassen werden.

## Nicht tun

- `index.html`, `scripts/`, `.github/` nicht ändern.
- Keine alten Tagesdateien löschen oder umschreiben.
- Keine Pull Requests eröffnen; nur committen und pushen.
