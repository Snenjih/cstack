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

Startet das Projekt so nicht, behebe oder melde das zuerst.

## 2. Skill erzeugen

`SKILL.md` mit `name: verify-<app>` und einer `description`, die App und Anlass nennt, damit Agents ihn selbst finden. Abschnitte, ohne Platzhalter:

- **Start** und woran man erkennt, dass die App benutzbar ist
- **Doctor:** lesende Prüfung, ob wirklich die eigene Instanz mit aktuellem Stand läuft
- **Bedienen:** echte Befehle und stabile Selektoren aus diesem Repo
- **Belege:** was wohin gespeichert wird, Aktion und Ergebnis, auch Seiteneffekte
- **Aufräumen:** nur selbst gestartete Prozesse beenden, Belege behalten
- **Grenzen:** was hier nicht prüfbar ist

Dazu `features/<name>.md` für die drei bis fünf wichtigsten Funktionen: Weg dorthin aus Nutzersicht, Bedienung, erwarteter Endzustand, Stolperfallen.

## 3. Beweisen

Führe den Skill einmal vollständig aus: Start, Doctor, eine Funktion, Beleg, Aufräumen. Prüfe, dass der Beleg noch da ist. Ein nie ausgeführter Skill ist ein Entwurf, sag das dann.

## Pflegen

1. Vergleiche jede Feature-Datei mit dem Code und ergänze fehlende Funktionen.
2. Fahre jede Funktion einmal live.
3. Veraltete Beschreibung oder Harness-Lücke: im verify-Skill korrigieren. Kaputtes Verhalten der App: melden, nicht in der Doku wegschreiben und keinen Produktcode ändern.
