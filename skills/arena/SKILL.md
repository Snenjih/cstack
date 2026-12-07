---
name: arena
description: Lässt mehrere Agents dieselbe Aufgabe lösen und führt das Beste zusammen.
disable-model-invocation: true
---

Aufgabe: $ARGUMENTS

1. **Rahmen.** Benenne das gewünschte Ergebnis und 3 bis 6 bewertbare Kriterien. Die Kandidaten sehen nur die Aufgabe.
2. **Kandidaten.** Starte 3 Agents gleichzeitig, mit verschiedenen Modellen (`opus`, `sonnet`, `fable`; nicht verfügbare weglassen und sagen). Jeder bekommt dieselbe Aufgabe, einen eigenen Ausgabeort (bei Code `isolation: "worktree"`) und liefert das Ergebnis samt verworfener Alternativen.
3. **Auswahl.** Lies alle vollständig und bewerte je Kriterium. Basis ist, was sich am leichtesten erweitern lässt, ohne Invarianten zu brechen.
4. **Pfropfen.** Übernimm einzelne gute Ideen der anderen von Hand. Laufen sie völlig auseinander, war die Aufgabe unklar: neu rahmen.
5. **Beweisen.** Führe das Ergebnis aus.

Berichte Basis, Übernommenes, Verworfenes und Ausfälle.
