---
name: pr
description: Aufbau einer PR-Beschreibung, die schnell zu prüfen ist. Nutzen, sobald ein PR-Text geschrieben oder überarbeitet wird.
---

# PR-Beschreibung

Gibt das Repo eine PR-Vorlage oder Sprache vor, gilt diese. Der Text ist in unter einer Minute lesbar: keine Einleitung, keine Dateiliste, keine Protokolle (verlinken).

Dieser Skill schreibt nur den Text. Push und PR brauchen das OK des Nutzers.

## Zusammenfassung

Ein Satz zum Problem, dann die kleinste Darstellung, die den Kern zeigt:

| Es ändert sich | Darstellung |
|---|---|
| Logik | Pseudocode |
| Laufzeitablauf | Aufrufbaum |
| UI-Aufbau | Komponentenbaum |
| Dateien, Zuständigkeiten | flacher Dateibaum |
| Zusammenspiel, Datenfluss | Mermaid |

Besteht die Struktur schon, zeig sie als `diff`:

```diff
 submitForm
   createSession
+    expandMention
     launchAgent
```

## Beleg

**Vorher** und **nachher** aus echten Läufen: Screenshot bei sichtbaren Änderungen, sonst Test- oder Befehlsausgabe. Was nicht geprüft werden konnte, steht als "nicht geprüft" mit Grund da. Keine Belege erfinden, keine Geheimnisse zeigen.

## Merge-Risiko

- **Tür:** umkehrbar oder nicht umkehrbar (Daten, Migration, Format, veröffentlichte Schnittstelle)
- **Betroffen:** was außerhalb des Diffs brechen oder sich anders verhalten kann
