# rvz-news-vorleser

Liest täglich die Quellen für den RVZ News Radar – **vollständig** und mit einem echten Browser
(auch Seiten mit JavaScript). Läuft automatisch jeden Morgen vor dem Radar.

## Wo steht was?
| Datei | Inhalt |
|---|---|
| `digest/heute.md` | Übersicht des letzten Laufs: Quellen-Status, Sofort-Warnungen, alle neuen Einträge |
| `digest/archiv/` | Übersichten der letzten 14 Tage (für den Wochenrückblick) |
| `seiten/` | Komplette Texte, z. B. die neueste Geekout-Ausgabe |
| `quellen.yaml` | Die Quellenliste (nur nach Justins Ansage ändern) |
| `zustand.json` | Gedächtnis zwischen den Läufen – nicht von Hand ändern |

## Status-Symbole
✅ frisch · 💤 ruhig · ❄️ eingefroren (täglich aktive Quelle, über 48 Std. nichts Neues) · 🚫 Fehler/gesperrt · 🆕 erster Lauf

## Manuell starten
Reiter **Actions** → **Quellen vorlesen** → **Run workflow**.
