# Fund-Gate

Jeder Fund durchläuft die Fragen in dieser Reihenfolge. Eine falsche Antwort verwirft den Fund, außer bei Frage 6.

1. **Beleg:** Ist `datei:zeile` samt Umfeld gelesen? Ein Suchtreffer allein ist kein Beleg.
2. **Ablauf:** Lässt sich der Schaden als konkreter Aufrufpfad oder konkrete Eingabe aufschreiben? Wenn nicht, verwerfen.
3. **Erreichbar:** Wird der Code im Betrieb erreicht, nicht nur im Test und nicht als toter Code?
4. **Eigener Code:** Liegt die Ursache nicht in Abhängigkeiten oder generiertem Code?
5. **Nicht gewollt:** Steht es nicht in `CLAUDE.md`, Docs, einer Entscheidungsnotiz oder dem Changelog als bewusste Entscheidung?
6. **Schaden belegt:** Gibt es einen Beleg aus `git log`, einem Test oder einem Lauf? Fehlt er, **herabstufen** statt verwerfen: "technisch möglich" ist niedrig, bis es gezeigt ist.
7. **Nicht auf der Verwerfen-Liste:** reine Stilfragen, Funde ohne Zeile, Duplikate, bei denen eine Änderung nicht alle Stellen treffen müsste, Funde, die nur "sollte man mal" sagen.

**Fehlerfall:** Ein Fehler oder eine Ablehnung an einer Stelle beweist nicht, dass die Prüfung davor fehlt. Prüfe, in welcher Reihenfolge die Schichten laufen, bevor du "fehlende Prüfung" meldest.

Ergebnis je Fund: bestätigt, herabgestuft (mit Grund) oder verworfen (mit der Frage, an der er scheiterte).
