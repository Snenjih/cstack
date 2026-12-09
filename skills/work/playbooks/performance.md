# Performance

1. Lege vorher fest: Messgröße, Zielwert und ab welchem Unterschied er zählt.
2. Baue eine wiederholbare Messung und miss den Ausgangswert mehrfach.
3. Finde den Engpass per Profiler oder Zählern, nicht durch Code-Lesen.
4. Ändere eine Sache, miss erneut. Bringt sie nichts über dem Rauschen, nimm sie zurück.
5. Schließe aus, dass die Zahl etwas anderes misst: Fehler, Cache, übersprungene Arbeit.
6. Gilt für jede Zahl: Explain the Number. Berichte vorher und nachher mit Anzahl der Läufe, Streuung und Engpass.
