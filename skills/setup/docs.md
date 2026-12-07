# Docs-Struktur

So wenig wie möglich: Ordner und Dateien entstehen erst, wenn es Inhalt gibt. Vorhandene Orte bleiben.

| Ort | Inhalt | Wann |
|---|---|---|
| `README.md` | Was, wie starten | immer |
| `CLAUDE.md` | kurz: Regeln und Verweise | immer |
| `<modul>/CLAUDE.md` | Fakten, die man beim Ändern dieses Moduls wissen muss (unter 150 Zeilen) | große Module |
| `docs/vision.md` | Problem, Nutzer, Ziele, Nicht-Ziele | eigenes Werkzeug oder Produkt |
| `docs/architecture.md` | Module, Grenzen, Datenfluss, was die Grenzen erzwingt | mehr als ein Modul |
| `docs/decisions/NNNN-titel.md` | eine Entscheidung: Kontext, Wahl, Alternativen, Folgen | schwer umkehrbar |
| `docs/ideas.md` | Rohideen, je ein paar Zeilen | bei Bedarf |
| `docs/concepts/`, `docs/specs/`, `docs/tasks/` | Vorhaben | große Arbeit |
| `docs/audit/` | Audit-Berichte | nach Audits |
| `docs/glossary.md` | Fachbegriffe, ein Name je Ding | wenn Begriffe verwechselt werden |
| `docs/archive/` | Umgesetztes und Verworfenes, nie Quelle der Wahrheit | bei Bedarf |

## Regeln
- Jeder Fakt steht an genau einer Stelle, sonst wird verlinkt.
- Was der Code selbst sagt, wird nicht beschrieben.
- Docs beschreiben den Ist-Zustand. Verlauf steht in git.
- Status von Vorhaben nur an einer Stelle.

## Pflege
1. Umgesetzte Konzepte und Specs: tragende Fakten nach `architecture.md`, Entscheidungen oder Modul-`CLAUDE.md`, Original ins Archiv.
2. Aussagen gegen den Code prüfen, Veraltetes ersetzen oder löschen.
3. Tote Links, doppelte Fakten, widersprüchliche Status beheben.
4. Zeig die Änderungen vor dem Verschieben oder Löschen.
