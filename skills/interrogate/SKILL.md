---
name: interrogate
description: Gegenprüfung: Agents versuchen eine Änderung zu brechen, nur per Ausführung bewiesene Fehler zählen.
disable-model-invocation: true
---

Umfang: $ARGUMENTS (ohne Angabe: Diff gegen den Basisbranch inklusive Arbeitsverzeichnis)

1. Formuliere die Absicht der Änderung in eigenen Worten. Ist sie unklar, frag.
2. Starte 2 bis 3 Agents mit verschiedenen Modellen. Jeder arbeitet in einer eigenen Kopie, die auch die nicht committeten Änderungen enthält. Auftrag: "Brich diese Änderung. Belege jeden Fund durch einen Lauf gegen den echten Code (Test, Skript, Befehl). Nenne Befehl, Ausgabe und erwartete Ausgabe. Stil und hypothetische Risiken weglassen. Kein Fund ist ein gültiges Ergebnis."
3. Führe jeden Befehl selbst erneut aus. Behalte nur, was fehlschlägt und die Absicht verletzt. Fasse gleiche Ursachen zusammen.

Berichte Absicht, bewiesene Funde und Anzahl verworfener. Nichts reparieren.
