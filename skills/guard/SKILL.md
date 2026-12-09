---
name: guard
description: Richtet für das aktuelle Projekt strenge Lints und das Prüfskript ein, das der cstack Stop-Hook erzwingt.
disable-model-invocation: true
---

# Guard

1. **Bestand aufnehmen.** Sprachen, Paketmanager, vorhandene Lint-, Format-, Typ- und Testbefehle, CI. Vorhandene Werkzeuge behalten.
2. **Lies `languages.md`** und führe die vorgeschlagenen Regeln einmal aus, um die Zahl bestehender Verstöße zu messen.
3. **Plan zeigen und auf OK warten:** Regeln, neue Abhängigkeiten, Verstöße im Bestand, Inhalt von `check.sh`, Laufzeit.
4. **Bestand nicht blockieren.** Gibt es viele Altverstöße, darf der Check nur bei neuen scheitern (Baseline des Werkzeugs oder nur geänderte Dateien). Keine massenhaften Unterdrückungen. Kann das Werkzeug beides nicht, schalte die scheiternden Regeln sichtbar in der Konfiguration ab und committe diesen grünen Stand. Danach je Regel ein Schritt: einschalten und Funde beheben, oder mit Begründung neben der Konfiguration aus lassen. Gehört in den Plan aus Schritt 3.
5. **Kommentar-Sperre** (Standard, abwählbar): kopiere `comments.py` nach `.cstack/`, erzeuge mit `python3 .cstack/comments.py --baseline` den Ausgangsstand und rufe in `check.sh` auf:

       echo "<sha256>  .cstack/comments.py" | sha256sum -c --quiet
       python3 .cstack/comments.py

   Die erste Zeile mit dem echten Hash sorgt dafür, dass eine Änderung am Skript auffällt. Er zählt ganze Kommentarzeilen; Doc-Kommentare, Lizenzköpfe und `// SAFETY:` sind erlaubt, Kommentare hinter Code sieht er nicht.

6. **Schreibe `.cstack/check.sh`:** beginnt mit `set -euo pipefail`, läuft aus dem Projektroot, ändert keine Dateien, installiert nichts, braucht kein Netz und möglichst unter zwei Minuten. Langsame Tests gehören in die CI.
7. **Beweise, dass er greift:** baue vorübergehend einen Verstoß ein, der Check muss scheitern, dann zurücknehmen, er muss bestehen.
8. **Freigabe.** Zeig das fertige Skript. Nur nach ausdrücklichem OK des Nutzers:

       mkdir -p ~/.claude/cstack && sha256sum "$PWD/.cstack/check.sh" >> ~/.claude/cstack/trusted

   Dasselbe gilt nach jeder späteren Änderung am Skript. Gib nie selbst etwas frei, nur um den Hook zu beruhigen.
