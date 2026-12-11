---
name: to-spec
description: Macht aus Gespräch oder Konzept eine umfangreiche Spec, die ein Agent ohne Rückfragen abarbeiten kann.
disable-model-invocation: true
argument-hint: "[Name oder Konzeptdatei]"
---

# To-Spec

Thema: $ARGUMENTS

Eine Spec ist ein Arbeitsauftrag für einen Agent, der dieses Gespräch nicht kennt. Kein neues Interview.

Ablageorte und Format aus `.cstack/project.md` und `docs/specs/README.md` gelten vor diesem Skill. Lies vor dem Schreiben die größte vorhandene Spec des Projekts und triff deren Tiefe und Dichte.

## Maßstab

Nichts muss erraten werden. Ein kleines Feature hat typischerweise 150 bis 250 Zeilen, ein Modul oder Umbau 350 bis 700, dicht geschrieben. Größeres in mehrere Specs mit Verweisen teilen. Länge entsteht aus Entscheidungen, nie aus Wiederholung.

## Vorgehen

1. **Untersuchen.** Lies Konzept und betroffenen Code, bei mehreren Bereichen mit parallelen Agents: vorhandene Bausteine, echte Namen, Build-Ziele, Testmuster. Bei Problemen messen statt vermuten.
2. **Offenes zuerst.** Nenne die geplanten Prüfstellen und Entscheidungen, die weder Gespräch noch Code beantworten. Sind es viele, empfiehl `/cstack:grill-me`.
3. **Schreiben** nach `template.md`, Abschnitt für Abschnitt in `docs/specs/<name-kebab>.md`.
4. **Zwei Reviews durch frische Agents:** Faktencheck gegen den Code; Kaltstart ("Wo müsstest du raten? Welches Fertig-Kriterium ist nicht prüfbar? Welches Verhalten fehlt in den Paketen?"). Funde beheben.
5. **Freigabe.** Zeig Pfad, Pakete, Annahmen und Offenes. Setz den Status erst nach dem OK auf `freigegeben` und nenne den Start:

       /cstack:work docs/specs/<name>.md
       /cstack:orchestrate docs/specs/<name>.md   (mit Subagents)
