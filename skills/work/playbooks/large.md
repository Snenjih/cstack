# Große Aufgabe (figure it out)

Für Migrationen, mehrteilige Umbauten und Arbeit, die der Nutzer später nachprüft.

1. **Rahmen.** Widerlegbare Fertig-Bedingung, Umfang in Zahlen, Blocker, unumkehrbare Schritte.
2. **Ablauf entwerfen**, bevor Code entsteht: kleine, einzeln lieferbare Einheiten, das riskanteste Unbekannte zuerst. Breite mechanische Änderungen als Expand–Contract (`refactor.md`). Zeig den Ablauf und warte auf ein OK.
3. **Prüfung zuerst.** Harness und Ausgangswerte vom alten Stand.
4. **Schleife** (Sequence Verifiable Units, Prove It Works). Je Einheit: Annahme, kleinste Änderung, am echten Artefakt messen, behalten oder zurücknehmen. Ergebnis ist bestanden, nicht bestanden oder unklar; unklar zählt nicht als bestanden.
5. **Entscheidungsprotokoll** wie in `../SKILL.md`, zusätzlich mit der Phase je Zeile.
6. Parallel nur an sauberen Nahtstellen, jeder Agent im eigenen Worktree (Separate Before Serializing Shared State). Große Artefakte liest ein Subagent (`../../principle-guard-the-context-window/SKILL.md`). Bekommt eine Einheit einen frischen Subagent, übergib Zeiger (Spec, Paket-ID, Commit) statt nacherzähltem Inhalt. Läuft die Arbeit in Retries oder Neustarts, gilt Make Operations Idempotent. Stimmt die Prüfung selbst nicht, korrigiere sie als eigene, benannte Änderung.
7. **Abschluss.** Gesamtergebnis gegen die Fertig-Bedingung am echten Produkt prüfen.
