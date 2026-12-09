# Performance

1. Lege vorher fest: Messgröße, Zielwert und ab welchem Unterschied er zählt.
2. Baue eine wiederholbare Messung. Beide Seiten laufen wie in Produktion (Release-Build, Flags, Daten, Caches), mindestens je 5 Läufe, abwechselnd A und B. Fehler und tatsächlich erledigte Arbeit werden mitgezählt.
3. Finde den Engpass per Profiler oder Zählern, nicht durch Code-Lesen.
4. Ändere eine Sache, miss erneut. Bringt sie nichts über dem Rauschen, nimm sie zurück.
5. Schließe aus, dass die Zahl etwas anderes misst: Fehler, Cache, übersprungene Arbeit.
6. Gilt für jede Zahl: Explain the Number. Berichte vorher und nachher mit Anzahl der Läufe, Median, Spanne und Engpass. Ein Abstand innerhalb der Streuung ist kein messbarer Unterschied.
