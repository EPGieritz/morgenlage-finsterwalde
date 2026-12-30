#!/usr/bin/env python3
"""Ruft alle Nachrichten-Feeds parallel ab und listet neue Einträge je Rubrik.

Aufruf: python3 scripts/feeds.py [Stunden]   (Standard: 48, montags 72)
Die Liste ist nur die Vorauswahl. Vor dem Übernehmen den Artikel selbst abrufen.
"""
import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

LOKAL = (r"finsterwald|elbe-elster|elsterwerda|herzberg|liebenwerda|doberlug|kirchhain|sonnewald|massen|"
         r"falkenberg|uebigau|übigau|mühlberg|schlieben|schönewalde|crinitz|lausitz|südbrandenburg|"
         r"cottbus|senftenberg|lauchhammer|schwarzheide|luckau|calau")
PRODUKTE = (r"windows|microsoft|exchange|outlook|office|fritz|avm|lancom|sophos|fortinet|forti|cisco|"
            r"synology|qnap|hikvision|dahua|reolink|axis|vmware|veeam|chrome|firefox|android|apple|ios|"
            r"samsung|drucker|printer|\bhp\b|brother|kyocera|ubiquiti|unifi|tp-link|zyxel|draytek|mikrotik|"
            r"teamviewer|anydesk|3cx|mitel|starface|datev|lexware|wordpress|acronis|adobe|securepoint")

NL = "https://www.niederlausitz-aktuell.de/feed"
# Eigener Filter: "lausitz" steht dort in jeder Adresse und taugt nicht zum Aussortieren.
NL_LOKAL = r"orte/(?:elbe-elster|brandenburg)/|" + LOKAL.replace("lausitz|", "")
ELEKTRO = r"elektr|akku|batterie|ladeger|netzteil|powerbank|kabel|lampe|leuchte|fernseh|kopfh|brandgefahr|stromschlag"
# (Rubrik, Name, Adresse, Filter auf Titel/Text/Adresse oder None)
FEEDS = [
    ("lokal (city/biz)", "Niederlausitz aktuell", NL, NL_LOKAL),
    *[("lokal (city/biz)", f"Niederlausitz aktuell S. {n}", f"{NL}?paged={n}", NL_LOKAL) for n in range(2, 9)],
    ("lokal (city/biz)", "Polizei Brandenburg", "https://polizei.brandenburg.de/pressemeldungen/rss", LOKAL),
    ("lokal (city/biz)", "rbb24", "https://www.rbb24.de/aktuell/index.xml/feed=rss.xml", LOKAL),
    ("lokal (city/biz)", "tagesschau Brandenburg",
     "https://www.tagesschau.de/inland/regional/brandenburg/index~rss2.xml", LOKAL),
    ("lokal (city/biz)", "Wirtschaft regional", "https://wirtschaft-regional.net/feed", LOKAL),
    ("it", "heise Security", "https://www.heise.de/security/rss/news-atom.xml", None),
    ("it", "BSI Sicherheitswarnungen",
     "https://www.bsi.bund.de/SiteGlobals/Functions/RSSFeed/RSSNewsfeed/RSSNewsfeed_CSW.xml", None),
    ("it", "CERT-Bund (nur hoch/kritisch, gängige Produkte)",
     "https://wid.cert-bund.de/content/public/securityAdvisory/rss",
     r"(?=.*\[(?:hoch|kritisch)\])(?=.*(?:" + PRODUKTE + "))"),
    ("it", "Borns IT-Blog", "https://borncity.com/blog/feed/", None),
    ("it", "Security-Insider", "https://www.security-insider.de/rss/news.xml", None),
    ("it", "Deskmodder (Windows-Updates)", "https://www.deskmodder.de/blog/feed/", None),
    ("it", "Watchlist Internet (Betrug)", "https://www.watchlist-internet.at/rss/", None),
    ("it", "Mimikama (Betrug)", "https://www.mimikama.org/feed/", None),
    ("mobil", "teltarif (auch ce)", "https://www.teltarif.de/feed/news/20.rss2", None),
    ("mobil", "inside digital (auch ce)", "https://www.inside-digital.de/feed", None),
    ("ce", "Digital Fernsehen", "https://www.digitalfernsehen.de/feed/", None),
    ("ce", "CE-Markt (Fachhandel)", "https://www.ce-markt.de/feed/", None),
    ("ce", "ChannelPartner (Fachhandel, auch it)", "https://www.channelpartner.de/rss", None),
    ("ce", "Caschys Blog", "https://stadt-bremerhaven.de/feed/", None),
    ("ce", "ComputerBase", "https://www.computerbase.de/rss/news.xml", None),
    ("ce", "Smarthome Assistent", "https://www.smarthomeassistent.de/feed/", None),
    ("ce", "Produktwarnung (Rückrufe)", "https://www.produktwarnung.eu/feed", ELEKTRO),
    ("ki", "The Decoder", "https://the-decoder.de/feed/", None),
    ("ki", "t3n", "https://t3n.de/rss.xml", r"\bKI\b|\bAI\b|ChatGPT|Copilot|Gemini|Claude|OpenAI"),
    ("ki", "Golem (auch it, mobil)", "https://rss.golem.de/rss.php?feed=RSS2.0", None),
    ("btc", "Blocktrainer", "https://www.blocktrainer.de/feed", None),
]
MAX_PRO_QUELLE = 40


def tag(el):
    return el.tag.rsplit("}", 1)[-1]


def when(text):
    try:
        d = parsedate_to_datetime(text)
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(text.replace("Z", "+00:00"))
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def load(feed):
    _, _, url, pattern = feed
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; RSS reader)"})
        with urllib.request.urlopen(req, timeout=20) as r:
            root = ET.fromstring(r.read(5_000_000))
    except Exception as e:  # eine kaputte Quelle darf den Lauf nicht stoppen
        return None, str(e)[:90]
    items = []
    for el in root.iter():
        if tag(el) not in ("item", "entry"):
            continue
        f = {}
        for c in el:
            f.setdefault(tag(c), (c.text or "").strip() or c.get("href", ""))
        title = html.unescape(re.sub(r"<[^>]+>", "", f.get("title", ""))).strip()
        text = re.sub(r"<[^>]+>", " ", html.unescape(f.get("description") or f.get("summary") or ""))
        d = when(f.get("pubDate") or f.get("published") or f.get("updated") or f.get("date") or "")
        link = f.get("link", "")
        if re.match(r"Anzeige\b", title):
            continue
        if pattern and not re.search(pattern, f"{title} {text} {link}".replace("\n", " "), re.I):
            continue
        items.append((d, title, link))
    return items, None


def main():
    now = datetime.now(timezone.utc)
    hours = int(sys.argv[1]) if len(sys.argv) > 1 else (72 if now.weekday() == 0 else 48)
    since = now - timedelta(hours=hours)
    with ThreadPoolExecutor(10) as pool:
        results = list(pool.map(load, FEEDS))
    seen, last, failed = set(), None, []
    for (sec, name, _, _), (items, err) in zip(FEEDS, results):
        if err:
            failed.append(f"{name}: {err}")
            continue
        new = [i for i in items if (i[0] is None or i[0] >= since) and i[2] not in seen]
        seen.update(i[2] for i in new)
        if sec != last:
            print(f"\n===== {sec} =====")
            last = sec
        print(f"\n[{name}] {len(new)} neu")
        for d, title, link in new[:MAX_PRO_QUELLE]:
            print(f"- {d.astimezone().strftime('%d.%m. %H:%M') if d else 'ohne Datum'} | {title} | {link}")
        if len(new) > MAX_PRO_QUELLE:
            print(f"  … {len(new) - MAX_PRO_QUELLE} weitere nicht gezeigt")
    print(f"\n{len(FEEDS) - len(failed)} von {len(FEEDS)} Feeds abgerufen (letzte {hours} Stunden)")
    for f in failed:
        print(f"NICHT ERREICHBAR: {f}")


if __name__ == "__main__":
    main()
