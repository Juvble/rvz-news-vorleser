# rvz-news-vorleser

Liest täglich die Quellen für den RVZ News Radar – **vollständig** und mit einem echten Browser
(auch Seiten mit JavaScript). Läuft automatisch jeden Morgen gegen 6:30 Uhr (Sommer 7:30; GitHub startet oft 1–2 Std. später), der Radar startet um 9:45 Uhr.

## Wo steht was?
| Datei | Inhalt |
|---|---|
| `digest/heute.md` | Übersicht des letzten Laufs: Quellen-Status, Sofort-Warnungen, alle neuen Einträge |
| `digest/archiv/` | Übersichten der letzten 14 Tage (für den Wochenrückblick) |
| `seiten/` | Komplette Texte mit Links, z. B. die neueste Geekout-Ausgabe |
| `seiten/artikel/` | Komplette Artikel von Seiten, die der Radar nicht öffnen kann (14 Tage, dann automatisch gelöscht) |
| `quellen.yaml` | Die Quellenliste (nur nach Justins Ansage ändern) |
| `zustand.json` | Gedächtnis zwischen den Läufen – nicht von Hand ändern |

## Status-Symbole
✅ frisch · 💤 ruhig · ❄️ eingefroren (täglich aktive Quelle, über 48 Std. nichts Neues) · 🚫 Fehler/gesperrt · 🆕 erster Lauf

## Manuell starten
Reiter **Actions** → **Quellen vorlesen** → **Run workflow**.
