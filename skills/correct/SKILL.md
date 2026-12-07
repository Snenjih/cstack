---
name: correct
description: Macht wiederkehrende Agent-Fehler in diesem Repo strukturell unmöglich.
disable-model-invocation: true
---

Hinweis: $ARGUMENTS

Nimm an, jeder Mitwirkende ist ein Agent, der nur geöffnete Dateien sieht, das nächste Beispiel kopiert und den kürzesten Weg nimmt, der kompiliert.

1. Lies Commits, Reverts, Reviews, `CLAUDE.md` und Workaround-Kommentare. Gruppiere Fehler in Klassen. Eine Klasse zählt ab dem zweiten Vorkommen oder wenn der Nutzer sie nennt.
2. Behebe jede auf der höchsten möglichen Stufe:
   1. Architektur: ein Besitzer pro State, ein Weg pro Aufgabe, alte Wege löschen
   2. Typen, sonst Lint oder CI-Check, dessen Fehlermeldung die richtige Alternative nennt
   3. Verhaltenstest
   4. Regel in `CLAUDE.md`, nur für Ermessensfragen
3. Beweise, dass jeder neue Check an einem echten früheren Fehler scheitert. Lokale Checks gehören in `.cstack/check.sh` (neue Freigabe nötig, siehe `../guard/SKILL.md`).
4. Führe in `CLAUDE.md` eine Tabelle: Regel und was sie erzwingt.

Berichte je Klasse Beleg, gewählte Stufe und warum keine höhere ging.
