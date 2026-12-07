# Bugfix

1. Reproduziere den Fehler selbst. Ohne Reproduktion kein Fix.
2. Grenze die Ursache mit Laufzeit-Belegen ein (Logs, Instrumentierung), nicht durch Raten.
3. Schreibe einen fehlschlagenden Test, wenn es dafür einen günstigen Weg gibt.
4. Behebe die Ursache und jede weitere Stelle mit demselben Fehler.
5. Zeig die Reproduktion vorher fehlschlagend und nachher bestanden.
6. Nimm Änderungen zurück, die aus widerlegten Vermutungen stammen.
