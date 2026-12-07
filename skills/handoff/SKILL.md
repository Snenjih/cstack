---
name: handoff
description: Pausiert Arbeit sauber oder nimmt sie in einer neuen Session wieder auf.
disable-model-invocation: true
argument-hint: "[pause|resume]"
---

Modus: $ARGUMENTS (ohne Angabe: `resume`, wenn diese Session neu ist und `.cstack/handoff.md` existiert, sonst `pause`)

## pause

1. Beende den laufenden Schritt oder nimm ihn zurück. Beginne nichts Neues. Kein Push, kein PR.
2. Schreib `.cstack/handoff.md`: Ziel und Fertig-Kriterien, Stand (bewiesen und unbewiesen getrennt), Entscheidungen mit Grund, Branch und nicht committete Änderungen, Stolperfallen, erste nächste Aktion.
3. Committe nur, wenn der Nutzer das will.

## resume

1. Lies die Notiz, `git status`, `git log` und `git diff`. Weicht der Stand ab, sag das.
2. Übernimm getroffene Entscheidungen. Prüfe als erledigt Gemeldetes am echten Artefakt, ohne es neu zu bauen.
3. Nenne den Wiedereinstieg und arbeite mit `../work/SKILL.md` weiter.
