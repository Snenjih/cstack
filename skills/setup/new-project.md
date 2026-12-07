# Neues Projekt

Erst verstehen, dann anlegen. Schreib keinen Code und keine Struktur, bevor Schritt 3 bestätigt ist.

## 1. Interview
Folge `../grilling/SKILL.md`, mit echtem Interesse am Vorhaben. Frag in dieser Reihenfolge, jede Runde mit Empfehlung:
1. Welches Problem, für wen, wie löst man es heute? Woran erkennt man Erfolg?
2. Was gehört in die erste benutzbare Version, was ausdrücklich nicht?
3. Wegwerfprojekt, eigenes Werkzeug oder Produkt für andere? Davon hängt ab, wie viel Struktur lohnt.
4. Plattformen, Offline, Daten (was, wo, wie sensibel), externe Dienste, Kosten
5. Vorgaben zu Sprache und Framework; Betrieb, Updates, Verteilung

## 2. Technik entscheiden
Je Entscheidung (Stack, Architektur, Datenhaltung, Modulschnitt, Teststrategie) zwei Optionen, Empfehlung, was sie später schwer änderbar macht. Offene Fragen mit Wegwerf-Prototyp klären statt mit Meinung. Prüfe aktuelle Versionen in der Doku statt aus dem Gedächtnis.

## 3. Festhalten und bestätigen
Zeig Ziel, Nicht-Ziele, Architektur mit Diagramm, Ordnerstruktur und Entscheidungen. Warte auf ein OK.

## 4. Fundament anlegen
- `git`, `.gitignore`, `mise.toml` mit festen Versionen
- Gerüst mit dem offiziellen Werkzeug des Frameworks; ein durchgehender Minimalpfad, der läuft (Oberfläche bis Datenhaltung)
- Docs nach `docs.md`, `.cstack/project.md` wie in `SKILL.md` Schritt 3
- `../guard/SKILL.md` sofort: ohne Altlasten gelten alle Regeln streng, inklusive Modulgrenzen
- Erster Test und `../verify-setup/SKILL.md`
- Auf Wunsch `devcontainer.json`, CI

## 5. Übergabe
Nenne den ersten Meilenstein und den Weg dorthin: `/cstack:to-concept` oder `/cstack:to-spec`.
