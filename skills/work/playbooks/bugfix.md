# Bugfix

Geheimnisse in gezeigten Ausgaben und Logs durch `<REDACTED>` ersetzen.

1. **Roter Befehl.** Baue einen Befehl (Test, Skript, `curl`, Browser-Lauf), der genau am gemeldeten Symptom scheitert, und führe ihn aus. Er soll schnell, wiederholbar und ohne Menschen laufen. Vorher keine Ursachen-Theorie. Tritt der Fehler nur manchmal auf, erhöhe die Quote (Schleife, Last, engere Zeitfenster). Geht kein solcher Befehl, sag, was du versucht hast, und frag nach Zugang oder Aufzeichnungen.
2. **Verkleinern.** Streiche Eingaben, Aufrufer, Konfiguration und Schritte einzeln, bis jeder verbliebene Teil nötig ist, damit es rot bleibt.
3. **Hypothesen.** Schreib 3 bis 5 auf, nach Wahrscheinlichkeit, jede mit einer Vorhersage: "Ist X die Ursache, dann ändert Y das Ergebnis so." Zeig die Liste und mach ohne Antwort weiter.
4. **Messen.** Jede Probe prüft eine Vorhersage, eine Variable je Lauf: Debugger vor Logs. Jede Debug-Ausgabe bekommt ein gemeinsames Präfix wie `[DEBUG-a4f2]`.
5. **Test.** Mach aus der verkleinerten Reproduktion einen fehlschlagenden Test an der Stelle, an der der Fehler wirklich entsteht (Sequence Verifiable Units). Reicht keine vorhandene Schnittstelle dafür, ist das ein eigener Befund über die Architektur: melden statt einen Test zu schreiben, der nichts absichert.
6. **Beheben.** Behebe die Ursache und jede weitere Stelle mit demselben Fehler (Fix Root Causes). Ein Guard ist nur dann ein Fix, wenn der behandelte Zustand legitim ist. Scheiterten zwei Fixes mit derselben Annahme, gilt Attack the Premise.
7. **Beweisen.** Test und der ursprüngliche, unverkleinerte Befehl vorher rot, nachher grün.
8. **Aufräumen.** Per grep nach dem Präfix alle Debug-Ausgaben entfernen, Wegwerfskripte und Änderungen aus widerlegten Vermutungen zurücknehmen. Nenne im Bericht die zutreffende Hypothese.
