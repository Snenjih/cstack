---
name: pr
description: Erstellt Pull Requests, macht bestehende leicht prüfbar und prüft auf Merge-Konflikte. Nutzen bei "mach einen PR", "make this easy to review", "PR aufräumen", "Commits aufräumen", "Konflikte prüfen" oder wenn ein PR-Text geschrieben wird.
argument-hint: <erstellen | überarbeiten | Konflikte prüfen> [PR-Nummer oder URL]
---

# PR

Auftrag: $ARGUMENTS

## Auftrag und Freigabe

| Auftrag | Ablauf |
|---|---|
| PR erstellen | Konflikte prüfen → Erstellen |
| PR leicht prüfbar machen, Text oder Commits aufräumen | Konflikte prüfen → Überarbeiten |
| Konflikte prüfen oder lösen | Konflikte prüfen |
| nur einen PR-Text | `description.md`, sonst nichts |

**Eine Anweisung des Nutzers ist die Freigabe** für die Schritte, die sie braucht, auch Commit, Push, `gh pr create` und `gh pr edit`. Frag dafür nicht noch einmal.

Nicht von der Anweisung gedeckt, außer sie nennt es: Historie umschreiben und Force-Push, Konflikte lösen, Kommentare am PR, mergen oder schließen.

**Ist unklar, was passieren soll**, oder fehlt die Anweisung: frag mit AskUserQuestion, bevor du etwas änderst. Hast du den Skill selbst geladen, ohne dass der Nutzer einen PR verlangt hat, schreibst du nur den Text.

## Konflikte prüfen

Läuft immer zuerst und ändert nichts. Basis ist die des PRs, sonst der Standardbranch.

```bash
gh pr view <PR> --json number,state,baseRefName,headRefName,mergeable,mergeStateStatus
git fetch origin <basis>
git merge-tree --write-tree --name-only <head> origin/<basis>
```

`<head>` ist `HEAD`, bei einem nicht ausgecheckten PR `FETCH_HEAD` nach `git fetch origin pull/<nr>/head`. Weicht der lokale Branch vom PR-Stand ab, sag das. Exit 0 heißt konfliktfrei, Exit 1 Konflikte (nach der ersten Zeile stehen die Dateien), alles andere ist ein Fehler und kein Ergebnis. Nicht committete Änderungen sieht die Prüfung nicht. Meldet GitHub `UNKNOWN`, rechnet es noch: erneut abfragen.

Ohne Konflikte: ein Satz, weiter. Mit Konflikten: nenne je Datei, was beide Seiten wollten (`git log -p` auf Basis und Branch), und lass den Nutzer wählen, sofern die Anweisung den Weg nicht schon nennt:

| Möglichkeit | Folge |
|---|---|
| Rebase auf die Basis | lineare Historie, braucht Force-Push |
| Basis in den Branch mergen | kein Force-Push, zusätzlicher Merge-Commit |
| Erst weitermachen | Konflikte bleiben und stehen im PR-Text |
| Nur Bericht | nichts wird geändert |

Empfiehl eine mit Grund. Arbeiten andere auf dem Branch, ist das Mergen sicherer.

**Lösen** (nur nach der Wahl, mit sauberem Arbeitsbaum): jede Stelle aus der Absicht beider Seiten auflösen, nie pauschal `--ours` oder `--theirs` (beim Rebase sind sie vertauscht). Lockfiles und Generiertes neu erzeugen. Danach die Checks des Projekts laufen lassen. Widersprechen sich die Absichten, ist das eine Frage an den Nutzer; bis dahin `--abort`. Nach einem Rebase pushen mit `git push --force-with-lease=<branch>:<alter-remote-sha> origin <branch>`.

## Erstellen

1. Gibt es für den Branch schon einen offenen PR, überarbeite ihn.
2. Auf dem Standardbranch zuerst einen Branch anlegen. Committe, was zur Aufgabe gehört. Ist bei Änderungen unklar, ob sie dazugehören, frag. Keine Geheimnisse committen, keine Hooks umgehen.
3. Diff gegen die Basis lesen. Fremde Änderungen und fehlende Tests nennen. Ist der PR zu groß, um ihn mit Hinweisen prüfbar zu machen, schlag eine Aufteilung vor.
4. Checks laufen lassen und Belege sammeln.
5. Text nach `description.md`, pushen, `gh pr create`. Entwurf nur auf Wunsch.

## Überarbeiten

Ziel ist Prüfbarkeit **ohne Verhaltensänderung**.

1. Commits, Diffgröße, geänderte Pfade, generierte Dateien, Beschreibung und offene Review-Kommentare ansehen.
2. Hindernisse benennen: unruhige Commits, veralteter Text, fremde Änderungen, Mechanisches mit Logik vermischt, fehlende Tests, kein erkennbarer Einstieg.
3. Text nach `description.md` neu schreiben und mit `gh pr edit` setzen. Bestehende Links, Issue-Bezüge und Angaben des Autors bleiben.
4. Unruhige Commits: nach `history.md`, wenn die Anweisung Commits oder Historie nennt. Sonst schlag den Zuschnitt vor.

Was nur durch Codeänderungen zu beheben ist, meldest du. Verstecke nie eine Verhaltensänderung im Aufräumen.

## Abschluss

Link zum PR, was geändert wurde, Konfliktstand, was nicht geprüft werden konnte.
