# Feature

1. Verfolge alle Systeme, die die Änderung berührt, und die vorhandenen Muster.
2. Bei Änderungen über Funktionsgrenzen: folge `../../architect/SKILL.md`. Die Intent-Karte darf das OK dafür mit abdecken.
3. Räume zuerst weg, was dem Entwurf im Weg steht.
4. Baue in kleinen Einheiten, jede mit ausgeführter Prüfung (Sequence Verifiable Units). Kleinster Diff, der reicht (Laziness Protocol). Schreiben mehrere Akteure dasselbe, gib jedem sein eigenes Ziel (Separate Before Serializing Shared State).
5. Prüfe das Verhalten an der laufenden App, so wie ein Nutzer sie bedient (Prove It Works).
