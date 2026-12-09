# PR-Beschreibung

Gibt das Repo eine PR-Vorlage oder Sprache vor, gilt diese. Begriffe aus `GLOSSARY.md` verwenden, falls vorhanden. Der Text ist in unter einer Minute lesbar: keine Einleitung, keine vollständige Dateiliste, keine Protokolle (verlinken). Er beschreibt den tatsächlichen Diff, nicht den Plan.

## Zusammenfassung

Ein Satz zum Problem, dann die kleinste Darstellung, die den Kern zeigt. Meist reicht eine.

| Es ändert sich | Darstellung |
|---|---|
| Logik, Algorithmus | Pseudocode |
| Laufzeitablauf | Aufrufbaum |
| UI-Aufbau | Komponentenbaum mit relevantem State und Modulgrenzen |
| Dateien, Zuständigkeiten | flacher Dateibaum mit einem Stichwort je Eintrag |
| Zusammenspiel, Datenfluss | Mermaid |

Besteht die Struktur schon, zeig sie als `diff`:

```diff
 submitForm
   createSession
+    expandMention
     launchAgent
```

Ist das meiste neu, zeig den ganzen Block ohne `diff`.

## Beleg

**Vorher** und **nachher** aus echten Läufen: Screenshot bei sichtbaren Änderungen, sonst Test- oder Befehlsausgabe, am besten der Test, der vorher scheitert und jetzt besteht. Was nicht geprüft werden konnte, steht als "nicht geprüft" mit Grund da. Keine Belege erfinden, keine Geheimnisse zeigen.

## Review-Hinweise

Nur wenn der Diff nicht für sich spricht:

- **Einstieg:** wo man anfängt und in welcher Reihenfolge
- **Mechanisch:** generierte oder umbenannte Teile, die man überfliegen kann
- **Genau prüfen:** riskante Verhaltensänderungen

Issue, Design-Doc oder Dashboard verlinken, wenn sie die Absicht erklären.

## Merge-Risiko

- **Tür:** umkehrbar oder nicht umkehrbar (Daten, Migration, Format, veröffentlichte Schnittstelle)
- **Betroffen:** was außerhalb des Diffs brechen oder sich anders verhalten kann
- **Ausrollen:** Reihenfolge von Migration und Deploy, falls es eine gibt
