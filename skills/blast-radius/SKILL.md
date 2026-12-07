---
name: blast-radius
description: Findet, was eine Änderung außerhalb des Diffs kaputt machen kann, und beweist die Annahme, auf der ihre Sicherheit beruht.
disable-model-invocation: true
---

Änderung: $ARGUMENTS (ohne Angabe: der aktuelle Diff)

Aufrufer zu greppen reicht nicht. Gesucht ist, was grep nicht zeigt.

1. Lies den Diff, auch das Verhalten, das er nicht ausspricht.
2. Finde die eine oder zwei Tatsachen, wegen derer die Änderung sicher ist.
3. Schau dort, wo die Symbolsuche endet: Quellcode und Version der Libraries, Zeitpunkt der Ausführung, API-JSON, DB-Spalten, Dateiformate, andere Sprachen (bei Tauri: `invoke` zwischen TypeScript und Rust), Feature-Flags.
4. Beweise die Tatsachen durch Ausführen eines Skripts oder Tests gegen den echten Code. Gelingt das nicht, schreib "unbewiesen".

Berichte: was sich ändert, die Tatsache mit Beweis, Risiken (`datei:zeile`, Wahrscheinlichkeit, Schaden), geprüft und unbedenklich, günstigster Test vor dem Merge. Erfinde keine Aufrufer oder APIs.
