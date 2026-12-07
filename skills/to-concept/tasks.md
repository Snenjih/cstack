# Phasen und Tasks

Nur auf ausdrücklichen Wunsch. Offene Entscheidungen, die einen Task betreffen, zuerst klären.

Ordner `docs/tasks/phase-<N>-<slug>/`, ein Task je Datei `T<N><nn>-<slug>.md`, ein Task je Session. Detailliert nur die nächste Phase ausarbeiten, spätere grob lassen.

## Phasen-README
`# Phase N: Titel`, Ziel, Link zum Konzept, Voraussetzungen, Taskliste, Arbeitsweise (Branch, ein Commit je Task, Stopp-Regeln), Abnahme.

## Task
1. `# T<N><nn>: Titel` und eine Zeile Zusammenfassung
2. Phase und Bezug (Konzeptabschnitte, Entscheidungs-IDs, Vorgänger)
3. Kontext: geprüfte Fakten mit Commit-Stand; Symbolnamen statt Zeilennummern
4. Ziel: nummerierte Endzustände
5. Abhängigkeiten
6. Schreibbereich, mit "Nicht:"-Liste
7. Umsetzung in Schritten
8. Tests und Absicherung
9. Nicht-Ziele, Zu beachten
10. Stopp-Bedingungen
11. Akzeptanzkriterien als Häkchen, jedes mit Prüfung
12. Aufwand und Risiko
13. Abschlussbeleg (nach Umsetzung): Datum, Befehle mit Ergebnis, geänderte Dateien

Jeder Task endet lauffähig. Schneide durchgehende Stücke, nicht Schichten.

## Fortschritt
Eine Tabelle in `docs/tasks/ROADMAP.md`: ID, Beschreibung, Voraussetzung, Status (☐ offen, 🔄 in Arbeit, ✅ fertig, ⊘ verworfen mit Grund). Nur dort steht der Status. "Mach weiter" heißt: nächsten offenen Task mit erfüllten Voraussetzungen nehmen und mit `../work/SKILL.md` umsetzen.
