# Refactoring

1. Halte das aktuelle Verhalten fest (Test oder Vergleichsskript), bevor du Struktur änderst.
2. Benenne die Zielstruktur: wie würde man es heute neu bauen (Redesign from First Principles, Model the Domain)?
3. Lösche zuerst toten Code und unnötige Schichten (Subtract Before You Add). Der kleinste Diff, der die Zielstruktur erreicht, gewinnt (Laziness Protocol).
4. Verschiebe in kleinen Schritten. Alle Aufrufer migrieren und die alte API im selben Zug löschen. Bleibt eine sehr breite mechanische Änderung so nicht grün, nutze Expand–Contract: Neues neben das Alte stellen, Aufrufer in Gruppen umziehen, Altes löschen, alles als Teil desselben Vorhabens. Tests an aufgelösten Zwischenschichten durch Tests an der neuen Schnittstelle ersetzen.
5. Beweise gleiches Verhalten am echten Artefakt (Prove It Works). Liefere in Schritten, die einzeln grün sind (Sequence Verifiable Units). Wird der Code nicht leichter lesbar, verwirf die Änderung.
