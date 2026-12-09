# Audit-Checkliste

## Regeln für alle
- Jeder Fund braucht `datei:zeile` und eine Begründung, was dadurch schiefgeht.
- Ein Suchtreffer ist ein Verdacht. Erst nach Lesen des Umfelds ist es ein Fund.
- Keine Stilfragen. Keine Funde ist ein gültiges Ergebnis.
- Es gelten `../principles/SKILL.md`.

**Fundformat:** Titel | Schwere (hoch/mittel/niedrig) | Belege | Schaden | Ursache | Umbau | Aufwand (S/M/L) | Risiko | Leitplanke (Lint, Typ, Test) | Status (bestätigt, herabgestuft, widerlegt; setzt der Prüfer)

Melde am Ende außerdem, welche Abschnitte du in welchen Modulen geprüft hast und wo nichts gefunden wurde.

## A. Architektur und Grenzen
- Schichten: UI mit Fachlogik oder Datenzugriff, Fachlogik mit Framework-Typen, Aufrufe an der Schicht vorbei
- Zyklen zwischen Modulen; Kern importiert Rand (Plugin, UI, Adapter)
- Gott-Dateien und -Objekte: über 600 Zeilen verdächtig, über 1000 begründungspflichtig; Klassen mit vielen unabhängigen Aufgaben
- State: mehrere Schreiber, doppelt gehalten und synchronisiert, globale veränderliche Werte
- Parallele Taxonomien: mehrere Enums oder Typen für dasselbe Konzept
- Flache Ordner mit vielen unzusammenhängenden Dateien; Namen wie `utils`, `helpers`, `common` als Sammelbecken
- Tauri: `invoke` verstreut statt hinter einem typisierten Client, Rust- und TS-Typen von Hand doppelt
- Doku oder `CLAUDE.md` behauptet eine Architektur, die der Code nicht hat

## B. Duplikate
- Kopierte Blöcke und umformulierte Doppelungen mit gleicher Absicht (nach Verhalten suchen: Formatieren, Parsen, Validieren, Pfade, Retry, Fehlerabbildung, HTTP, Datum)
- Mehrere Wege für dieselbe Aufgabe (zwei API-Clients, zwei State-Muster, zwei Dialoge)
- Gleiche Verzweigung über denselben Typ an mehreren Stellen
- Konstanten, Standardwerte, Schemas, Schlüssel mehrfach definiert
- Kopien, die auseinandergelaufen sind: das ist meist ein Bug, Schwere hoch
- Gegenprobe: Würde eine Änderung wirklich alle Stellen treffen müssen? Wenn nein, kein Duplikat.

## C. Modularität und Abstraktion
- Fehlend: neue Variante verlangt Änderungen an vielen Dateien (an `git log` belegen); Registry, Interface oder Datentabelle würde es auf eine Stelle bringen
- Fehlend: Logik nur über die UI oder mit echtem Netz testbar
- Zu viel: Interface mit einer Implementierung, Wrapper mit einem Aufrufer, durchreichende Schichten, Konfiguration, die niemand setzt
- Breite Schnittstellen: Aufrufer müssen Reihenfolgen oder Interna kennen; viele boolesche Parameter
- Interna werden von außen importiert, keine öffentliche Oberfläche je Modul
- Löschtest: Verschwindet mit dem Modul auch die Komplexität, war es Durchreiche. Taucht sie bei den Aufrufern wieder auf, trägt es etwas
- Eine austauschbare Schnittstelle lohnt erst, wenn zwei Umsetzungen sie nutzen (etwa Produktion und Test)
- Zur Schnittstelle zählt alles, was Aufrufer wissen müssen: Typen, Invarianten, Reihenfolge, Fehler, Konfiguration

## D. Slop und toter Code
- Unbenutzte Exporte, Dateien, Abhängigkeiten, Feature-Flags; auskommentierter Code
- `v2`, `new`, `old`, `legacy`, `copy` in Namen; Kompatibilitätsschichten ohne externe Nutzer
- Halbfertiges: Stubs, `todo!()`, `NotImplementedError`, fest verdrahtete Rückgaben, UI ohne Funktion
- Defensive Prüfungen auf Werte, die der Typ ausschließt

## E. Ausreden und Workarounds
- Kommentare mit: TODO, FIXME, HACK, XXX, temporär, vorerst, fürs Erste, Workaround, Notlösung, eigentlich, sollte, nicht ändern, "for now", "temporary", "good enough", "should be fine", "later"
- Lange Rechtfertigungen neben ungewöhnlichem Code
- Unterdrückungen: `eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `#[allow(`, `# noqa`, `# type: ignore`, `@SuppressWarnings`, `swiftlint:disable`
- Timing-Flicken: `setTimeout`, `requestAnimationFrame`, `sleep`, Retries ohne belegte Ursache
- Dieselben Rechtfertigungen in `CLAUDE.md`, Regeln oder Docs

**Kommentare einordnen** (beginne bei den Dateien mit den meisten). Jeder bekommt eine Klasse:
1. **Rauschen** (erzählt den Code nach, Überschriften, auskommentierter Code): löschen
2. **Veraltet oder widerspricht dem Code:** löschen, Widerspruch als Fund prüfen
3. **Ausrede** (rechtfertigt einen Workaround): das ist ein Fund über den Code, nicht über den Kommentar. Löschen erst zusammen mit dem Fix
4. **Warnung** ("nicht ändern", Reihenfolge, Invariante): in Typ, Test oder Lint übersetzen, dann löschen
5. **Fremdes Verhalten, das niemand ändern kann:** behalten
Berichte Anzahl je Klasse; ausführlich nur 3 und 4. Doc-Kommentare mit Rechtfertigungen zählen wie Ausreden.

## F. Typen und Fehler
- `any`, `as`, `!`, `unwrap`, `expect`, `try!`, `as!`, `Object`, ungetypte Maps
- Externe Daten ohne Parsen an der Grenze
- Verschluckte Fehler, leeres `catch`, `except Exception`, stille Standardwerte, nur geloggt statt behandelt
- Zustände, die nicht existieren dürften, aber darstellbar sind
- Fehlerpfade, die offen versagen oder Interna preisgeben: Auth- oder Rechteprüfung, die bei einer Exception durchläuft; Standardwert "erlaubt" bei Parse-Fehlern; Stacktraces, Pfade oder SQL in Antworten an Clients
- Nicht abgebrochene Tasks, Listener ohne Abmeldung, Races, halb angewendete Schreibvorgänge

## G. Tests und Leitplanken
- Kritische oder oft geänderte Teile ohne Test
- Tests, die nur Mocks prüfen, Implementierung festnageln oder nicht scheitern können; übersprungene Tests
- Fehlende oder aufgeweichte Lint-, Typ- und CI-Regeln
- Keine Möglichkeit, die App automatisiert zu bedienen

## H. Sicherheit
Nur Auffälliges: Geheimnisse im Repo (Werte nie ausgeben), ungeprüfte Eingaben in Shell, SQL oder Pfade, zu weite Berechtigungen. Für Tiefe `/security-review` empfehlen.
