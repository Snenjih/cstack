# Notizen suchen

Der Nutzer findet Notizen über Titel oder Text und unterscheidet "keine Treffer" von "Suche nicht verfügbar".

## Teilfunktionen
- `suche-treffer`: Treffer in Titel und Text
- `suche-leer`: leerer Zustand ohne Treffer
- `suche-cli`: dieselben Treffer im Terminal

## Wege dorthin (Nutzersicht)
- Button "Suchen" in der Werkzeugleiste
- Taste `/` außerhalb eines Eingabefelds
- `notes search <begriff>` im Terminal

## Bedienen
Voraussetzung: App läuft mit Wegwerf-Datenverzeichnis, Notiz "Quartalsplan" mit Text "Budgetentwurf" ist angelegt.

| Aktion | Befehl | Erwartet |
|---|---|---|
| Suche öffnen | Klick auf Rolle `button`, Name "Suchen" | Dialog mit fokussiertem Suchfeld |
| Texttreffer | "Budget" eingeben | "Quartalsplan" in der Liste |
| Ohne Treffer | "Vulkan" eingeben | Status "Keine Notizen gefunden" |
| CLI | `notes search Budget --format json` | Exit 0, ein Objekt "Quartalsplan" |

Beleg: Screenshot und ARIA-Snapshot der Trefferliste, CLI-Ausgabe mit Exit-Code.

## Stolperfallen
- `/` im Editor schreibt das Zeichen, statt die Suche zu öffnen.
- Auf Liste oder Leerzustand warten, nicht auf eine feste Zeit.
