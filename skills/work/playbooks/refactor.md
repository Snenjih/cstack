# Refactoring

1. Halte das aktuelle Verhalten fest (Test oder Vergleichsskript), bevor du Struktur änderst.
2. Benenne die Zielstruktur: wie würde man es heute neu bauen?
3. Lösche zuerst toten Code und unnötige Schichten.
4. Verschiebe in kleinen Schritten. Alle Aufrufer migrieren und die alte API im selben Zug löschen.
5. Beweise gleiches Verhalten. Wird der Code nicht leichter lesbar, verwirf die Änderung.
