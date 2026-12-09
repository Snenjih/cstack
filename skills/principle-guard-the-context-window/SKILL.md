---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads."
user-invocable: false
---

# Guard the Context Window

Ein überfüllter Kontext verschlechtert das Denken, erzeugt Verdichtungsfehler und stoppt den Fortschritt. Der Hauptthread hält Entscheidungen und Ergebnisse, keine Rohdaten.

- **Bulk an Subagenten.** Große Logs, Traces, Transkripte, breite Suchen und Dateien, die du nur durchsuchst, liest ein Subagent. Er gibt das reduzierte Ergebnis zurück: Befund, Beleg (`datei:zeile`), offene Fragen.
- **Auftrag eng fassen.** Nenne dem Subagenten Frage, Pfade und gewünschtes Rückgabeformat. Er soll Zusammenfassung liefern, nicht Rohausgabe.
- **Phasen begrenzen.** Je Phase wenige Dateien und ein klarer Umfang. Passt die Phase nicht mehr in den Kontext, teile sie.
- **Gezielt lesen.** Erst suchen, dann nur den benötigten Ausschnitt lesen. Nichts mehrfach lesen, was sich nicht geändert hat.
- **Eigene Ausgaben kürzen.** Große Befehlsausgaben filtern (`head`, `grep`, Zähler), statt alles auszugeben.
- **Verantwortung bleibt beim Hauptthread.** Prüfe die Ergebnisse der Subagenten, bevor du darauf aufbaust.
