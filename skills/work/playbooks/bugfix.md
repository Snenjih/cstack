# Bugfix

1. Reproduziere den Fehler selbst. Ohne Reproduktion kein Fix.
2. Grenze die Ursache mit Laufzeit-Belegen ein (Logs, Instrumentierung), nicht durch Raten.
3. Schreibe einen fehlschlagenden Test, wenn es dafür einen günstigen Weg gibt (Sequence Verifiable Units: erst der Test, dann der Fix).
4. Behebe die Ursache und jede weitere Stelle mit demselben Fehler (Fix Root Causes). Ein Guard ist nur dann ein Fix, wenn der behandelte Zustand legitim ist. Scheiterten zwei Fixes mit derselben Annahme, gilt Attack the Premise.
5. Zeig die Reproduktion vorher fehlschlagend und nachher bestanden.
6. Nimm Änderungen zurück, die aus widerlegten Vermutungen stammen.
