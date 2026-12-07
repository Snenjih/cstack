# Große Aufgabe (figure it out)

Für Migrationen, mehrteilige Umbauten und Arbeit, die der Nutzer später nachprüft.

1. **Rahmen.** Widerlegbare Fertig-Bedingung, Umfang in Zahlen, Blocker, unumkehrbare Schritte.
2. **Ablauf entwerfen**, bevor Code entsteht: kleine, einzeln lieferbare Einheiten, das riskanteste Unbekannte zuerst. Zeig den Ablauf und warte auf ein OK.
3. **Prüfung zuerst.** Harness und Ausgangswerte vom alten Stand.
4. **Schleife.** Je Einheit: Annahme, kleinste Änderung, am echten Artefakt messen, behalten oder zurücknehmen. Ergebnis ist bestanden, nicht bestanden oder unklar; unklar zählt nicht als bestanden.
5. **Entscheidungsprotokoll** wie in `../SKILL.md`, zusätzlich mit der Phase je Zeile.
6. Parallel nur an sauberen Nahtstellen, jeder Agent im eigenen Worktree. Stimmt die Prüfung selbst nicht, korrigiere sie als eigene, benannte Änderung.
7. **Abschluss.** Gesamtergebnis gegen die Fertig-Bedingung am echten Produkt prüfen.
