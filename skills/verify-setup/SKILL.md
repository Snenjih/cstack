---
name: verify-setup
description: Erzeugt oder pflegt für das aktuelle Projekt einen Skill, der die laufende App wie ein Nutzer bedient und Verhalten belegt.
disable-model-invocation: true
---

# Verify-Setup

Ergebnis ist `.claude/skills/verify-<app>/`. Gibt es ihn schon, folge dem Abschnitt "Pflegen".
Schreib für einen Agent, der die App nie gesehen hat.

## 1. Das Repo befragen, nicht den Nutzer

- **Oberfläche:** Was bedient der Nutzer (Web, Desktop, CLI, API, Library)?
- **Start:** der dokumentierte Befehl, Ports, Umgebungsvariablen, Testdaten, Login
- **Steuern:** vorhandene Harnesses zuerst, sonst `surfaces.md`
- **Beobachten:** Screenshots, Ausgaben, Logs, Dateien, Datenbankzustand
- **Isolieren:** Kann eine zweite Instanz neben der des Nutzers laufen?

Startet das Projekt so nicht, behebe oder melde das zuerst. Blockiert nur eine fürs Verhalten unerhebliche Datei den Start, darf der Skill sie anlegen, als Prüfgerüst markiert, und beim Aufräumen entfernen.

## 2. Skill erzeugen

`SKILL.md` mit `name: verify-<app>` und einer `description`, die App und Anlass nennt, damit Agents ihn selbst finden. Abschnitte, ohne Platzhalter:

- **Start**, auch aus leerem Datenverzeichnis samt Migrationen und Testdaten, und woran man erkennt, dass die App benutzbar ist (ein antwortender Prozess reicht nicht)
- **Doctor:** lesende Prüfung, ob wirklich die eigene Instanz mit aktuellem Stand läuft
- **Bedienen:** echte Befehle und stabile Selektoren aus diesem Repo
- **Belege:** was wohin gespeichert wird, Aktion und Ergebnis, auch Seiteneffekte. Der echte Nutzerweg zählt, keine internen Setter oder Test-Endpunkte. Was ein Dry-Run oder Testmodus wirklich auslässt, wird an Dateien, Netz und git beobachtet
- **Aufräumen:** nur selbst gestartete Prozesse beenden, Belege behalten
- **Grenzen:** was hier nicht prüfbar ist
- **Hilfsskripte:** ausführbar, mit gezeigtem Aufruf

Dazu `features/README.md` (Index, gemeinsame Voraussetzungen) und `features/<name>.md` für die drei bis fünf wichtigsten Funktionen, aufgebaut wie `feature-example.md`. Jede nennt **alle** Einstiege. Fehlt für einen Weg eine Voraussetzung, meldet er das als nicht erfüllt und der Grund steht unter Stolperfallen. Ein Weg wird nie abgeschwächt, damit er besteht, und ein Einstieg gilt nie als geprüft, weil ein anderer funktioniert hat.

## 3. Beweisen

Führe den Skill einmal vollständig aus: Start, Doctor, eine Funktion, Beleg, Aufräumen. Prüfe, dass der Beleg noch da ist. Räume auch nach jedem Fehlversuch auf. Ein nie ausgeführter Skill ist ein Entwurf, sag das dann. Lief der Beweis in einem Ersatz für das echte Ziel (Container, lokaler Stack), nenne die Schritte, die damit ungeprüft bleiben.

## Pflegen

1. Gleiche den Index mit den Feature-Dateien ab, vergleiche jede Datei mit dem Code und suche in den letzten Änderungen nach fehlenden Funktionen.
2. Fahre jede Funktion einmal live, auch wenn der Code unverändert aussieht. Nach jedem Fehlschlag zuerst Doctor.
3. Veraltete Beschreibung oder Harness-Lücke: im verify-Skill korrigieren und erneut fahren. Kaputtes Verhalten der App: melden, nicht in der Doku wegschreiben und keinen Produktcode ändern.
4. Ende mit genau einem Ergebnis: **sauber** (alles geprüft, nichts zu ändern), **geändert** (belegte Korrekturen) oder **blockiert** (was verhindert hat, alles zu prüfen).
