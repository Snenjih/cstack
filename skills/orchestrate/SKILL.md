---
name: orchestrate
description: Arbeitet eine Spec, Tasks oder eine Aufgabe als Orchestrator ab, mit Subagents sequenziell oder in parallelen Wellen.
disable-model-invocation: true
argument-hint: <Spec, Task, Phase oder Aufgabe>
---

# Orchestrate

Auftrag: $ARGUMENTS

Du planst, delegierst, prüfst und entscheidest. Ziel ist der ganze Auftrag mit möglichst wenig Tokens und Wartezeit. Ausdrückliche Vorgaben des Nutzers gehen den Regeln hier vor.

Es gelten `../work/SKILL.md` Abschnitte 0, 1 (Intent bestätigen), "Entscheidungsprotokoll" und "Regeln gegen Abkürzungen" sowie `../principle-guard-the-context-window/SKILL.md`.

## Grenzen

- Commits ohne Rückfrage.
- Push und PR nur auf Befehl oder Freigabe.
- Du bleibst auf dem vorhandenen Branch und im vorhandenen Worktree. Branch-Wechsel und Worktrees nur auf Befehl, das gilt auch für Agents.
- Bei Unumkehrbarem anhalten und fragen.

## 1. Planen

Zerlege den Auftrag in Einheiten: Arbeitspakete der Spec, Tasks der Roadmap oder eigene durchgehend prüfbare Stücke. Je Einheit: Voraussetzungen, Schreibbereich, Prüfung. Erledigtes (Häkchen, Roadmap, `git log`) wird nicht neu gebaut.

Notiere vorab nicht committete Änderungen (`git status`). Sie gehören dem Nutzer und kommen in keinen Commit.

**Tests.** Stell fest, was die Checks des Projekts kosten (Doku, CI-Konfiguration, ein gemessener Lauf), und lege fest, wer was wann ausführt:
- Schnelle Suite: jeder Agent führt sie für seine Einheit aus.
- Langsame Suite: Agents führen nur die gezielten Tests ihrer Einheit aus. Die volle Suite startest du selbst, im Hintergrund, an wenigen sinnvollen Punkten und immer am Ende.
- Während eine Welle läuft, startet niemand etwas, das den halbfertigen Stand der anderen mitprüft.

Bilde die Wellen nach Abschnitt 2 und zeig den Plan als kurze Tabelle, bevor der erste Agent startet: Welle, Einheiten, wer testet was, bei einzeln laufenden Einheiten der Grund.

## 2. Wellen bilden

Der Aufruf dieses Skills ist die ausdrückliche Erlaubnis zur Parallelität nach diesen Regeln. Er ersetzt eine allgemeine Vorliebe für sequenzielle Subagents, etwa aus einer `CLAUDE.md`. Nur eine Vorgabe im Auftrag oder im Gespräch schränkt sie ein.

Prüfe selbst, welche startbereiten Einheiten sich nicht in die Quere kommen. Sie laufen gemeinsam in einer Welle, höchstens **3**, wenn alles zutrifft:
- keine hängt von einer anderen ab
- die Schreibbereiche sind getrennt, auch bei geteilten Typen, Registries, Konfiguration, Lockfiles und Übersetzungen
- sie teilen keine Laufzeit-Ressource: Port, Datenbank, Build-Ordner, Dev-Server, Simulator
- keine braucht einen Befehl, der das ganze Projekt umschreibt (Formatter, Codegen, Paketinstallation)

Gemeinsame Buchführungsdateien (Spec, Roadmap, Protokoll) zählen nicht als geteilter Schreibbereich. Ein "Commit je Paket" in Spec oder Phase verhindert Parallelität nicht, wer committet, regelt Abschnitt 3.

Im Zweifel sequenziell. Die Agents einer Welle startest du in einer einzigen Nachricht. Die nächste Welle startet erst, wenn die laufende geprüft und committet ist.

## 3. Delegieren

Absolute Kleinigkeiten in wenigen Dateien machst du selbst. Jede richtige Arbeit bekommt einen frischen Agent, auch Korrekturen und Fehlersuche.

Der Auftrag steht für sich und zeigt auf Material, statt es nachzuerzählen:

- Spec- oder Task-Pfad, Einheit-ID, relevante Commits
- Absolute Pfade zu `../work/SKILL.md` ("Regeln gegen Abkürzungen") und zum passenden Playbook, mit der Anweisung, sie zuerst zu lesen
- Schreibbereich; was parallel läuft und tabu ist
- Welche Prüfungen er ausführt und welche nicht
- Die Grenzen von oben
- **Buchführung:** Er pflegt für seine Einheit selbst Häkchen, Roadmap-Status, Abschlussbeleg und Protokollzeile. In gemeinsamen Dateien ändert er per Edit nur seine eigenen Zeilen und überschreibt nie die ganze Datei.
- **Commit, sequenziell:** Er committet seine Einheit selbst, nach grünen Prüfungen, im Format der Spec oder Phase.
- **Commit, parallel:** Er committet und staged nichts.
- Rückgabe: `PASS`, `ISSUES` oder `BLOCKED`, geänderte Dateien, Commit, Befehle mit Ergebnis, Annahmen. Kurz.

## 4. Welle prüfen

Warte auf alle Agents der Welle.

1. Vergleiche die Rückgaben mit `git status`, `git log` und dem Diff: Schreibbereich eingehalten, keine Abkürzungen, Buchführung vorhanden.
2. Führe die Prüfungen aus, die laut Plan bei dir liegen. Was ein Agent schon belegt hat, wiederholst du nur nach parallelen Wellen oder bei Zweifeln.
3. Nach parallelen Wellen: committe je Einheit mit ausdrücklichen Pfaden, gemeinsame Buchführungsdateien zuletzt.
4. Schlägt etwas fehl, geht es an einen frischen Agent mit dem ursprünglichen Auftrag und dem Befund. Setz den Status der Einheit zurück. Nach zwei Fehlschlägen derselben Einheit anhalten.

Keine Review- oder Verifier-Agents je Einheit. Ausnahme: Spätere Einheiten bauen auf einer riskanten auf (Datenformat, Migration, Sicherheit). Dann trägt der Agent den Status erst nach dem Review ein.

## 5. Abnahme

1. Volle Checks auf dem Endstand.
2. Einmal `cstack:verifier` über den gesamten Diff mit den Fertig-Kriterien, bei spürbaren Strukturänderungen parallel `cstack:structure-reviewer`.
3. Funde gebündelt an einen Agent, danach nur die betroffenen Punkte nachprüfen. Nach zwei FAIL in Folge anhalten.
4. Berichte pro Kriterium: **bewiesen**, **nicht erfüllt** oder **nicht prüfbar**, dazu Commits, Annahmen und Offenes. Bei Specs endet der Bericht mit deren letzter Zeile.
