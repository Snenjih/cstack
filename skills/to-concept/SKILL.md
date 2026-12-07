---
name: to-concept
description: Macht aus einem Gespräch ein umfassendes, am Code belegtes Konzept und auf Wunsch daraus Phasen und Tasks.
disable-model-invocation: true
argument-hint: "[Thema, oder: tasks <Konzeptdatei>]"
---

# To-Concept

Auftrag: $ARGUMENTS

Beginnt er mit `tasks`, folge `tasks.md`. Ablageorte und Formate aus `.cstack/project.md` und vorhandene Konzepte des Projekts gelten vor diesem Skill. Lies vor dem Schreiben ein vorhandenes großes Konzept und triff dessen Tiefe.

## Maßstab

Das Konzept ist die Quelle der Wahrheit für den Soll-Zustand. Ein Agent ohne Vorwissen kann daraus ohne Raten Tasks schneiden. Ein Konzept für ein Feature hat typischerweise 400 bis 900 Zeilen, ein Umbau oder Teilsystem 900 bis 2000. Weit darunter fehlt fast immer Befund, Entscheidung oder Randfall. Länge entsteht aus Inhalt, nie aus Wiederholung.

## 1. Belege sammeln

Teile das Vorhaben in Bereiche und lass je einen Agent den Ist-Zustand am Code untersuchen: Dateien mit Zeilenzahl, Typen, Datenmodell, Abläufe, Duplikate, Bugs, Tests, `datei:zeile`. Bei großen Vorhaben legt jeder einen Teilbericht unter `<konzeptordner>/<thema>-analyse/` ab. Fremde Vorbilder und Libraries recherchieren, mit Quelle. Der Code ist die Wahrheit, nicht die Doku.

## 2. Schreiben

Nach `outline.md`. Nur was der Nutzer bestätigt hat, ist "entschieden". Schreib Abschnitt für Abschnitt in die Datei.

## 3. Zwei Reviews durch frische Agents

1. **Faktencheck:** jede Aussage über den Code nachprüfen.
2. **Kaltstart:** Wo müsste man raten? Was widerspricht sich? Welches Ziel oder welche Entscheidung kommt im Fahrplan nicht vor?

Funde einarbeiten und den Reviewstand im Kopf nennen.

## 4. Übergabe

Zeig Pfad, Entscheidungen, offene Punkte mit Empfehlung. Frag, wie es weitergeht: offene Punkte klären (`/cstack:grill-me`, Prototyp), Phasen und Tasks, Spec (`/cstack:to-spec`) oder direkt `/cstack:work`.
