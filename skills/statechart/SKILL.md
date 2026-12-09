---
name: statechart
description: Zeichnet Zustände, Abläufe, Architektur oder den Ist-Stand eines Bereichs als knappes Mermaid-Diagramm, zum Planen und Verstehen.
disable-model-invocation: true
argument-hint: "[Thema oder Bereich, optional: state | flow | sequence | arch]"
---

Thema: $ARGUMENTS

Ein Diagramm ersetzt einen Absatz, den niemand lesen würde. Lies zuerst den Code oder das Konzept, zeichne nie aus dem Gedächtnis.

## 1. Form wählen

| Frage | Mermaid |
|---|---|
| Welche Zustände gibt es, wie wechselt man? | `stateDiagram-v2` |
| Wie läuft etwas Schritt für Schritt, mit Verzweigung? | `flowchart TD` |
| Wer ruft wen in welcher Reihenfolge? | `sequenceDiagram` |
| Welche Teile gibt es, wer hängt von wem ab? | `flowchart LR` mit `subgraph` je Schicht |
| Daten und ihre Beziehungen? | `erDiagram` |

Eine Frage pro Diagramm. Braucht es zwei Formen, zeichne zwei Diagramme.

## 2. Zeichnen

- **Zustände benennen, was Nutzer oder Leser sieht** ("Zahlung offen", "Lease gehalten, Schreiben ausstehend"), keine Variablen- oder Enum-Namen. Kanten nennen das Ereignis ("Nutzer drückt Play", "Verbindung schlägt fehl"), Bedingungen in Klammern: `Play [Datei lädt noch]`.
- **Höchstens etwa 20 Kanten.** Zu viel: erst Zustände gröber fassen (Gleichverhaltende zusammenlegen, irrelevante Details weglassen), dann Nebenpfade in ein zweites Diagramm. Nie die Zustände auf dem Fehlerpfad opfern.
- **Unabhängige Achsen als parallele Regionen** (`--` in `stateDiagram-v2`) statt als Produkt aller Kombinationen.
- **Jeder Zustand ist von einem Startzustand erreichbar und hat einen Ausgang**, oder ist bewusst Endzustand (`[*]`). Ein Zustand ohne Ausgang, der kein Ende ist, ist ein Fund, kein Zeichenfehler.
- **Markiere, was kaputt, offen oder riskant ist** mit `classDef` (rot: bricht eine Regel, orange: kann brechen, gestrichelt: geplant, noch nicht gebaut). Immer in einer Legende benennen, wofür die Farbe steht.
- Ist-Stand und Soll-Stand nie in einem Diagramm mischen. Beschrifte jedes mit "Ist" oder "Soll".

## 3. Planen mit dem Diagramm

Zeichne vor dem Bauen den Soll-Zustand und suche darin die Lücken: unerreichbare Zustände, fehlende Fehlerkanten, Zustände ohne Besitzer, zwei Stellen, die denselben Zustand halten. Diese Lücken gehören in die Antwort, nicht ins Diagramm.

## 4. Ausgabe

1. Das Diagramm als ```` ```mermaid ````-Block.
2. Darunter höchstens fünf Zeilen: was es zeigt, was bewusst fehlt, was die Lücken sind (mit `datei:zeile`, wenn aus Code).
3. Soll es bleiben, lege es dorthin, wo das Projekt Konzepte führt (`.cstack/project.md`), sonst nur in die Antwort. Nie eine Datei ungefragt anlegen.

Rendern nur auf Wunsch, mit dem lokal vorhandenen `mmdc`. Installiere dafür nichts.
