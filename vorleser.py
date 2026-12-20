"""RVZ-News-Vorleser

Liest jeden Morgen alle Quellen aus quellen.yaml vollständig ein und schreibt
eine kompakte Übersicht für den RVZ News Radar:

  digest/heute.md      Übersicht: Quellen-Status + alle neuen Einträge
  digest/heute.json    dasselbe maschinenlesbar
  digest/archiv/       Übersichten der letzten 14 Tage
  seiten/<id>.md       komplette Texte (z. B. neueste Geekout-Ausgabe)
  zustand.json         Gedächtnis zwischen den Läufen (bekannte Links, Status-Verlauf)

Status je Quelle:
  ✅ frisch      gelesen, Neues vorhanden bzw. passt zur üblichen Frequenz
  💤 ruhig       gelesen, nichts Neues (bei Quellen, die nicht täglich posten)
  ❄️ eingefroren täglich aktive Quelle, aber seit über 48 Stunden nichts Neues
  🚫 Fehler      nicht abrufbar / gesperrt
  🆕 Basislauf   erster Lauf für diese Seite, Vergleich ab morgen möglich
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse
from zoneinfo import ZoneInfo

import feedparser
import requests
import yaml

BASIS = Path(__file__).parent
BERLIN = ZoneInfo("Europe/Berlin")
JETZT = datetime.now(timezone.utc)
FRISCH_STUNDEN = 48
NACHTRAG_TAGE = 7
ARCHIV_TAGE = 14
ARTIKEL_TAGE = 14      # komplett gespeicherte Artikel so lange aufheben (Justins Wunsch 05.12.2026)
ARTIKEL_MAX_PRO_LAUF = 30
STATUS_VERLAUF = 7

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_5) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
# Für Quellen mit "filter: true": nur Einträge behalten, die eine abgedeckte Plattform betreffen
FILTER_WOERTER = re.compile(
    r"instagram|tiktok|youtube|\bmeta\b|meta's|meta’s|facebook|threads|whatsapp|messenger|spotify|"
    r"apple music|shazam|google business|business profile|unternehmensprofil|google maps|local search|"
    r"\breels?\b|\bedits\b|creator|influencer|social media|soziale[n]? (medien|netzwerk)|\bmuse\b|advantage\+",
    re.IGNORECASE,
)
SPERR_HINWEISE = [
    "just a moment",
    "access denied",
    "attention required",
    "verify you are human",
    "enable javascript and cookies",
    "captcha",
]


# ------------------------------------------------------------------ Hilfen

def berlin(dt: datetime | None) -> str:
    if not dt:
        return "ohne Datum"
    return dt.astimezone(BERLIN).strftime("%d.%m. %H:%M")


def text_kurz(roh: str, laenge: int = 260) -> str:
    t = re.sub(r"<[^>]+>", " ", roh or "")
    t = html.unescape(t)
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= laenge else t[: laenge - 1].rsplit(" ", 1)[0] + " …"


def domain(url: str) -> str:
    host = urlparse(url).netloc.lower()
    return host[4:] if host.startswith("www.") else host


def iso(dt: datetime | None) -> str | None:
    return dt.astimezone(timezone.utc).isoformat() if dt else None


def aus_iso(s: str | None) -> datetime | None:
    return datetime.fromisoformat(s) if s else None


# ------------------------------------------------------------------ Feeds

def lies_feed(url: str) -> dict:
    # Bei vorübergehenden Fehlern (Server überlastet, Zeitüberschreitung) nach kurzer Pause erneut versuchen
    r, letzter_fehler = None, ""
    for versuch in range(3):
        if versuch:
            time.sleep(20 * versuch)
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=40)
        except Exception as e:  # noqa: BLE001
            r, letzter_fehler = None, f"nicht erreichbar ({type(e).__name__})"
            continue
        if r.status_code in (429, 500, 502, 503, 504, 520, 521, 522, 523, 524):
            letzter_fehler = f"HTTP {r.status_code}"
            continue
        break
    if r is None or r.status_code in (429, 500, 502, 503, 504, 520, 521, 522, 523, 524):
        return {"fehler": f"{letzter_fehler} (3 Versuche)"}
    if r.status_code >= 400:
        return {"fehler": f"HTTP {r.status_code}"}
    f = feedparser.parse(r.content)
    if not f.entries:
        return {"fehler": "Feed leer oder kein Feed (Inhalt ist evtl. eine normale Webseite)"}
    eintraege = []
    for e in f.entries:
        zeit = None
        for feld in ("published_parsed", "updated_parsed"):
            if e.get(feld):
                zeit = datetime.fromtimestamp(time.mktime(e[feld]), tz=timezone.utc)
                break
        eintraege.append(
            {
                "titel": text_kurz(e.get("title", ""), 200),
                "link": e.get("link", ""),
                "datum": zeit,
                "text": text_kurz(e.get("summary", "") or e.get("description", "")),
            }
        )
    eintraege.sort(key=lambda x: x["datum"] or datetime.min.replace(tzinfo=timezone.utc), reverse=True)
    return {"eintraege": eintraege}


# ------------------------------------------------------------------ Seiten (echter Browser)

class Browser:
    def __init__(self):
        self._pw = None
        self._browser = None

    def __enter__(self):
        from playwright.sync_api import sync_playwright

        self._pw = sync_playwright().start()
        self._browser = self._pw.chromium.launch()
        self._ctx = self._browser.new_context(user_agent=UA, locale="en-US")
        return self

    def __exit__(self, *a):
        try:
            self._browser.close()
        finally:
            self._pw.stop()

    def lies(self, url: str) -> dict:
        erg = self._lies_einmal(url)
        if "fehler" in erg and ("nicht ladbar" in erg["fehler"] or erg["fehler"].startswith("HTTP 5")):
            time.sleep(20)
            erg = self._lies_einmal(url)
            if "fehler" in erg:
                erg["fehler"] += " (2 Versuche)"
        return erg

    def _lies_einmal(self, url: str) -> dict:
        seite = self._ctx.new_page()
        try:
            antwort = seite.goto(url, wait_until="domcontentloaded", timeout=60000)
            try:
                seite.wait_for_load_state("networkidle", timeout=20000)
            except Exception:  # noqa: BLE001
                pass
            # nach unten scrollen, damit nachgeladene Listen erscheinen
            for _ in range(3):
                seite.mouse.wheel(0, 4000)
                seite.wait_for_timeout(800)
            code = antwort.status if antwort else 0
            titel = seite.title()
            text = seite.inner_text("body")
            links = seite.eval_on_selector_all(
                "a[href]",
                "els => els.map(a => [a.href, (a.innerText || a.getAttribute('aria-label') || '').trim()])",
            )
            # Text mit Links: hinter jeden Link-Text die Adresse schreiben (für komplett gespeicherte Seiten)
            text_links = seite.evaluate(
                """() => {
                    document.querySelectorAll('a[href]').forEach(a => {
                        let h = a.href;
                        try {
                            const u = new URL(h);
                            [...u.searchParams.keys()].filter(k => k.startsWith('utm_')).forEach(k => u.searchParams.delete(k));
                            h = u.toString();
                        } catch (e) {}
                        const t = (a.innerText || '').trim();
                        if (h.startsWith('http') && t && !t.includes(h) && !a.dataset.rvz) {
                            a.dataset.rvz = '1';
                            a.insertAdjacentText('beforeend', ' (' + h + ')');
                        }
                    });
                    return document.body.innerText;
                }"""
            )
        except Exception as e:  # noqa: BLE001
            return {"fehler": f"nicht ladbar ({type(e).__name__}: {str(e)[:80]})"}
        finally:
            seite.close()
        if code >= 400:
            return {"fehler": f"HTTP {code}"}
        anfang = (titel + " " + text[:600]).lower()
        if len(text) < 1500 and any(h in anfang for h in SPERR_HINWEISE):
            return {"fehler": "Bot-Sperre (Captcha / Zugriff verweigert)"}
        return {"titel": titel, "text": text, "text_links": text_links, "links": links}


    def youtube_feed(self, handle: str) -> str | None:
        """Findet die Feed-Adresse eines YouTube-Kanals über seine Kanalseite."""
        seite = self._ctx.new_page()
        try:
            seite.goto(f"https://www.youtube.com/@{handle}", wait_until="domcontentloaded", timeout=60000)
            href = seite.evaluate(
                "() => { const l = document.querySelector('link[type=\"application/rss+xml\"]'); return l ? l.href : null; }"
            )
            if not href:
                m = re.search(r'"(?:externalId|channelId)":"(UC[0-9A-Za-z_-]{22})"', seite.content())
                href = f"https://www.youtube.com/feeds/videos.xml?channel_id={m.group(1)}" if m else None
            return href
        except Exception:  # noqa: BLE001
            return None
        finally:
            seite.close()

    def lies_artikel(self, url: str) -> dict:
        """Öffnet einen einzelnen Artikel und gibt den Artikeltext mit Links zurück."""
        seite = self._ctx.new_page()
        try:
            antwort = seite.goto(url, wait_until="domcontentloaded", timeout=60000)
            try:
                seite.wait_for_load_state("networkidle", timeout=15000)
            except Exception:  # noqa: BLE001
                pass
            code = antwort.status if antwort else 0
            titel = seite.title()
            text = seite.evaluate(
                """() => {
                    const kandidaten = [document.querySelector('article'), document.querySelector('main'), document.body];
                    let root = kandidaten.find(e => e && e.innerText && e.innerText.length > 1500) || document.body;
                    root.querySelectorAll('a[href]').forEach(a => {
                        let h = a.href;
                        try {
                            const u = new URL(h);
                            [...u.searchParams.keys()].filter(k => k.startsWith('utm_')).forEach(k => u.searchParams.delete(k));
                            h = u.toString();
                        } catch (e) {}
                        const t = (a.innerText || '').trim();
                        if (h.startsWith('http') && t && !t.includes(h)) a.insertAdjacentText('beforeend', ' (' + h + ')');
                    });
                    return root.innerText;
                }"""
            )
        except Exception as e:  # noqa: BLE001
            return {"fehler": f"nicht ladbar ({type(e).__name__})"}
        finally:
            seite.close()
        if code >= 400:
            return {"fehler": f"HTTP {code}"}
        if len(text) < 1500 and any(h in (titel + " " + text[:600]).lower() for h in SPERR_HINWEISE):
            return {"fehler": "Bot-Sperre"}
        return {"titel": titel, "text": text}


ARTIKEL_GESPEICHERT = [0]


def speichere_artikel(qid: str, eintrag: dict, browser: "Browser") -> None:
    """Speichert einen neuen Artikel komplett in seiten/artikel/ (nur bei Quellen mit artikel_speichern)."""
    ordner = BASIS / "seiten" / "artikel"
    ordner.mkdir(parents=True, exist_ok=True)
    kennung = hashlib.sha1(eintrag["link"].encode()).hexdigest()[:10]
    vorhanden = list(ordner.glob(f"*_{kennung}.md"))
    if vorhanden:
        eintrag["datei"] = f"seiten/artikel/{vorhanden[0].name}"
        return
    if ARTIKEL_GESPEICHERT[0] >= ARTIKEL_MAX_PRO_LAUF:
        eintrag["datei_fehler"] = "Tageslimit erreicht"
        return
    a = browser.lies_artikel(eintrag["link"])
    if "fehler" in a:
        eintrag["datei_fehler"] = a["fehler"]
        return
    name = f"{JETZT.astimezone(BERLIN).strftime('%Y-%m-%d')}_{qid}_{kennung}.md"
    kopf = (f"# {a['titel'] or eintrag['titel']}\n\nQuelle: {eintrag['link']}\n"
            f"Datum laut Feed: {berlin(eintrag.get('datum')) if eintrag.get('datum') else 'unbekannt'}\n"
            f"Gelesen: {berlin(JETZT)} (Berlin), {len(a['text'])} Zeichen, vollständig, Links in Klammern\n\n---\n\n")
    (ordner / name).write_text(kopf + a["text"], encoding="utf-8")
    eintrag["datei"] = f"seiten/artikel/{name}"
    ARTIKEL_GESPEICHERT[0] += 1


def raeume_artikel_auf() -> None:
    ordner = BASIS / "seiten" / "artikel"
    if not ordner.exists():
        return
    grenze = (JETZT - timedelta(days=ARTIKEL_TAGE)).astimezone(BERLIN).strftime("%Y-%m-%d")
    for f in ordner.glob("*.md"):
        if f.name[:10] < grenze:
            f.unlink()


def artikel_links(basis_url: str, links: list) -> list[tuple[str, str]]:
    """Filtert Navigations-Links weg und behält Links, die wie Artikel aussehen."""
    ziel = ".".join(domain(basis_url).split(".")[-2:])
    gesehen, ergebnis = set(), []
    for href, txt in links:
        href = urljoin(basis_url, href).split("#")[0]
        txt = re.sub(r"\s+", " ", txt or "").strip()
        if not href.startswith("http") or not domain(href).endswith(ziel):
            continue
        pfad = urlparse(href).path.strip("/")
        if len(txt) < 20 or len(pfad) < 8 or href in gesehen:
            continue
        gesehen.add(href)
        ergebnis.append((href, txt[:200]))
    return ergebnis


# ------------------------------------------------------------------ ein Lauf

def bearbeite(q: dict, zustand: dict, browser: Browser | None) -> dict:
    qid = q["id"]
    z = zustand.setdefault(qid, {"links": {}, "letztes_neues": None, "verlauf": []})
    erg = {"id": qid, "name": q["name"], "liste": q.get("liste"), "test": q.get("test", False),
           "neu": [], "hinweise": [], "status": "✅", "neuester": None}

    grenze_frisch = JETZT - timedelta(hours=FRISCH_STUNDEN)
    grenze_nachtrag = JETZT - timedelta(days=NACHTRAG_TAGE)
    erster_lauf = not z["links"]

    feed_ok = False
    if q.get("youtube") and not q.get("feed"):
        if not z.get("feed_url") and browser is not None:
            z["feed_url"] = browser.youtube_feed(q["youtube"])
        if z.get("feed_url"):
            q = {**q, "feed": z["feed_url"]}
            erg["feed_adresse"] = z["feed_url"]
        else:
            erg["hinweise"].append("YouTube-Feed-Adresse nicht gefunden")
    if q.get("feed"):
        f = lies_feed(q["feed"])
        if "fehler" in f:
            erg["hinweise"].append(f"Feed: {f['fehler']}")
        else:
            feed_ok = True
            eintraege = f["eintraege"]
            erg["neuester"] = eintraege[0]["datum"]
            erg["anzahl_im_feed"] = len(eintraege)
            for e in eintraege:
                bekannt = e["link"] in z["links"]
                d = e["datum"]
                if d and d >= grenze_frisch:
                    e["art"] = "neu" if not bekannt else "48h"
                    erg["neu"].append(e)
                elif not bekannt and not erster_lauf and (d is None or d >= grenze_nachtrag):
                    e["art"] = "nachtrag"
                    erg["neu"].append(e)
                z["links"].setdefault(e["link"], iso(JETZT))
            if any(e["art"] == "neu" for e in erg["neu"]) or (erg["neuester"] and erg["neuester"] >= grenze_frisch):
                z["letztes_neues"] = iso(max(filter(None, [erg["neuester"], aus_iso(z["letztes_neues"])])))

    seite_ok = False
    if q.get("seite") and browser is not None:
        s = browser.lies(q["seite"])
        if "fehler" in s:
            erg["hinweise"].append(f"Seite: {s['fehler']}")
        else:
            seite_ok = True
            arts = artikel_links(q["seite"], s["links"])
            erg["links_auf_seite"] = len(arts)
            neue_seiten_links = [(h, t) for h, t in arts if h not in z["links"]]
            if z.get("seite_basis"):
                feed_links = {e["link"] for e in erg["neu"]}
                for h, t in neue_seiten_links:
                    if h not in feed_links:
                        erg["neu"].append({"titel": t, "link": h, "datum": None, "text": "", "art": "seite"})
                if neue_seiten_links:
                    z["letztes_neues"] = iso(JETZT)
                    if feed_ok and erg["neuester"] and erg["neuester"] < grenze_frisch:
                        erg["hinweise"].append("Feed hängt: die Seite zeigt Artikel, die im Feed fehlen")
                        erg["feed_eingefroren"] = True
            else:
                erg["oben_auf_seite"] = arts[:12]
                z["letztes_neues"] = z["letztes_neues"] or iso(JETZT)  # Basislauf: Startpunkt für den Frische-Check
            for h, _ in arts:
                z["links"].setdefault(h, iso(JETZT))
            z["seite_basis"] = True
            erg["zeichen"] = len(s["text"])
            if q.get("volltext"):
                speichere_seite(qid, q["seite"], s["titel"], s["text_links"])
            muster = q.get("neueste_ausgabe")
            if muster:
                kandidaten = [(h, t) for h, t in arts if muster in urlparse(h).path]
                if kandidaten:
                    h, t = kandidaten[0]
                    alt = z.get("neueste_ausgabe")
                    a = browser.lies(h)
                    if "fehler" in a:
                        erg["hinweise"].append(f"Neueste Ausgabe: {a['fehler']}")
                    else:
                        speichere_seite(f"{qid}_neueste", h, a["titel"], a["text_links"])
                        erg["ausgabe"] = {"link": h, "titel": a["titel"] or t, "zeichen": len(a["text"]),
                                          "neu": h != alt, "datei": f"seiten/{qid}_neueste.md"}
                        z["neueste_ausgabe"] = h
                else:
                    erg["hinweise"].append("Keine Ausgabe auf der Archivseite gefunden")

    # ---------- schon gestern gemeldete Einträge nur zählen, Filter anwenden
    if q.get("filter"):
        vorher = [n for n in erg["neu"] if n["art"] != "48h"]
        erg["neu"] = [n for n in erg["neu"] if FILTER_WOERTER.search(n["titel"] + " " + n.get("text", ""))]
        erg["ausgefiltert"] = len(vorher) - len([n for n in erg["neu"] if n["art"] != "48h"])
    erg["schon_gemeldet"] = sum(1 for n in erg["neu"] if n["art"] == "48h")
    if q.get("artikel_speichern") and browser is not None:
        for n in erg["neu"]:
            speichere_artikel(qid, n, browser)

    # ---------- Status bestimmen
    if not feed_ok and not seite_ok:
        erg["status"] = "🚫"
    elif erg.get("feed_eingefroren"):
        erg["status"] = "❄️"
    elif erg.get("oben_auf_seite") is not None and not feed_ok:
        erg["status"] = "🆕"
    else:
        letztes = aus_iso(z["letztes_neues"])
        if q.get("taeglich") and (letztes is None or letztes < grenze_frisch):
            erg["status"] = "❄️"
            erg["hinweise"].append(f"seit über {FRISCH_STUNDEN} Std. nichts Neues (letztes: {berlin(letztes or erg['neuester'])})")
        elif not erg["neu"] and not erg["schon_gemeldet"] and not erg.get("ausgefiltert"):
            erg["status"] = "💤"
        else:
            erg["status"] = "✅"
    if q.get("feed") and not feed_ok and seite_ok and erg["status"] != "🆕":
        erg["hinweise"].append("Feed ausgefallen, Seite als Ersatz gelesen")

    # Pro Tag nur EIN Eintrag im Verlauf (Testläufe am selben Tag ersetzen den Tageswert statt ihn zu verdoppeln)
    heute = JETZT.astimezone(BERLIN).strftime("%d.%m.")
    verlauf = [v for v in z["verlauf"] if v[0] != heute]
    z["verlauf"] = (verlauf + [[heute, erg["status"]]])[-STATUS_VERLAUF:]
    erg["verlauf"] = z["verlauf"]
    # Gedächtnis klein halten: Links älter als 60 Tage vergessen
    grenze_vergessen = JETZT - timedelta(days=60)
    z["links"] = {k: v for k, v in z["links"].items() if aus_iso(v) >= grenze_vergessen}
    return erg


def speichere_seite(name: str, url: str, titel: str, text: str) -> None:
    ordner = BASIS / "seiten"
    ordner.mkdir(exist_ok=True)
    kopf = f"# {titel}\n\nQuelle: {url}\nGelesen: {berlin(JETZT)} (Berlin), {len(text)} Zeichen, vollständig, Links in Klammern hinter dem Link-Text\n\n---\n\n"
    (ordner / f"{name}.md").write_text(kopf + text, encoding="utf-8")


# ------------------------------------------------------------------ Ausgabe

def zusatz(e: dict) -> str:
    teile = []
    if e.get("ausgefiltert"):
        teile.append(f"{e['ausgefiltert']} andere Themen")
    if e.get("schon_gemeldet"):
        teile.append(f"davon {e['schon_gemeldet']} schon im letzten Lauf")
    return f" ({', '.join(teile)})" if teile else ""


def schreibe_digest(ergebnisse: list[dict]) -> None:
    ordner = BASIS / "digest"
    (ordner / "archiv").mkdir(parents=True, exist_ok=True)
    datum = JETZT.astimezone(BERLIN)
    z = []
    z.append(f"# RVZ Vorleser – {datum.strftime('%d.%m.%Y, %H:%M')} Uhr (Berlin)\n")
    z.append("Alle Quellen wurden vollständig gelesen (kein 40.000-Zeichen-Limit, Seiten mit echtem Browser).")
    z.append(f"„neu“ = erstmals gesehen und jünger als {FRISCH_STUNDEN} Std. · „48h“ = stand schon im letzten Lauf, "
             f"ist aber noch jünger als {FRISCH_STUNDEN} Std. (Sicherheits-Überlappung) · „nachtrag“ = erstmals gesehen, älter als "
             f"{FRISCH_STUNDEN} Std. · „seite“ = neuer Link auf der Webseite (Datum steht im Artikel)\n"
             "Bei breiten Quellen (filter) stehen nur Einträge zu den abgedeckten Plattformen hier.\n")

    z.append("## 1. Quellen-Status\n")
    z.append("| Quelle | Liste | Status | Verlauf (7 Läufe) | Neuester Eintrag | Neu | Hinweis |")
    # Neu = hier unten aufgeführt; in Klammern: ausgefiltert (andere Themen) / schon gestern gemeldet
    z.append("|---|---|---|---|---|---|---|")
    for e in ergebnisse:
        verlauf = " ".join(s for _, s in e["verlauf"])
        name = e["name"] + (" (Feed im Test)" if e["test"] else "")
        z.append(f"| {name} | {e['liste']} | {e['status']} | {verlauf} | {berlin(e['neuester']) if e['neuester'] else '–'} "
                 f"| {len(e['neu'])}{zusatz(e)} | {'; '.join(e['hinweise'])} |")

    warnungen = [e for e in ergebnisse if len(e["verlauf"]) >= 2
                 and all(s in ("❄️", "🚫") for _, s in e["verlauf"][-2:])]
    z.append("\n## 2. Sofort-Warnungen (2 Läufe hintereinander ❄️ oder 🚫)\n")
    if warnungen:
        for e in warnungen:
            z.append(f"- ⚠️ {e['name']}: {' '.join(s for _, s in e['verlauf'][-2:])} – {'; '.join(e['hinweise']) or 'kein Hinweis'}")
    else:
        z.append("- keine")

    z.append("\n## 3. Komplett gespeicherte Texte\n")
    ausgaben = [e for e in ergebnisse if e.get("ausgabe")]
    if ausgaben:
        for e in ausgaben:
            a = e["ausgabe"]
            z.append(f"- {e['name']}: [{a['titel']}]({a['link']}) – {a['zeichen']} Zeichen, "
                     f"{'NEUE Ausgabe' if a['neu'] else 'gleiche Ausgabe wie letzter Lauf'} → Datei `{a['datei']}`")
    else:
        z.append("- keine")

    z.append("\n## 4. Neue Einträge je Quelle\n")
    for e in ergebnisse:
        if not e["neu"] and not e.get("oben_auf_seite"):
            continue
        z.append(f"### {e['name']}\n")
        for n in e["neu"]:
            z.append(f"- [{n['art']}] {berlin(n['datum']) if n['datum'] else '(Datum im Artikel)'} · "
                     f"**{n['titel']}** – {n['link']}")
            if n.get("text"):
                z.append(f"  {n['text']}")
            if n.get("datei"):
                z.append(f"  → komplett gespeichert: `{n['datei']}`")
            elif n.get("datei_fehler"):
                z.append(f"  → komplett speichern fehlgeschlagen: {n['datei_fehler']}")
        if e.get("oben_auf_seite"):
            z.append("_Basislauf: aktuell oben auf der Seite (ab dem nächsten Lauf werden nur neue Links gezeigt)_")
            for h, t in e["oben_auf_seite"]:
                z.append(f"- {t} – {h}")
        z.append("")

    inhalt = "\n".join(z) + "\n"
    (ordner / "heute.md").write_text(inhalt, encoding="utf-8")
    (ordner / "archiv" / f"{datum.strftime('%Y-%m-%d_%H%M')}.md").write_text(inhalt, encoding="utf-8")

    def ser(o):
        return iso(o) if isinstance(o, datetime) else str(o)

    (ordner / "heute.json").write_text(
        json.dumps({"lauf": iso(JETZT), "quellen": ergebnisse}, ensure_ascii=False, indent=1, default=ser),
        encoding="utf-8",
    )
    grenze = (JETZT - timedelta(days=ARCHIV_TAGE)).astimezone(BERLIN).strftime("%Y-%m-%d")
    for alt in (ordner / "archiv").glob("*.md"):
        if alt.stem[:10] < grenze:
            alt.unlink()


def main() -> int:
    quellen = yaml.safe_load((BASIS / "quellen.yaml").read_text(encoding="utf-8"))["quellen"]
    zpfad = BASIS / "zustand.json"
    zustand = json.loads(zpfad.read_text(encoding="utf-8")) if zpfad.exists() else {}
    import os
    braucht_browser = any(q.get("seite") for q in quellen) and not os.environ.get("OHNE_BROWSER")
    ergebnisse = []
    if braucht_browser:
        with Browser() as b:
            for q in quellen:
                print(f"→ {q['name']}", flush=True)
                ergebnisse.append(bearbeite(q, zustand, b))
    else:
        for q in quellen:
            ergebnisse.append(bearbeite(q, zustand, None))
    raeume_artikel_auf()
    zpfad.write_text(json.dumps(zustand, ensure_ascii=False, indent=1), encoding="utf-8")
    schreibe_digest(ergebnisse)
    print("fertig:", sum(len(e["neu"]) for e in ergebnisse), "Einträge,",
          sum(e["status"] == "🚫" for e in ergebnisse), "Quellen mit Fehler")
    return 0


if __name__ == "__main__":
    sys.exit(main())
