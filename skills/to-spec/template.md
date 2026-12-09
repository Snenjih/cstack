# Spec: <Name>

Weggelassen wird nur, was wirklich nicht zutrifft. Eigene Abschnitte für das Fachliche (Kataloge, Modi, Stufen, Algorithmen) sind erwünscht.

## Steckbrief
Tabelle: Status (Entwurf / freigegeben / erfüllt, nur hier), Herkunft, Abhängigkeiten, Berechtigungen, Standardzustand

## Entscheidungen des Nutzers (verbindlich)
## Regeln für den ausführenden Agent
Was er in diesem Vorhaben nicht darf, Reihenfolge-Zwänge, Umgang mit echten Daten, bestehenden Tests, Gate-Befehle

## Ziel
Problem und Ergebnis. **Grundsätze**, die überall gelten. **Nicht-Ziele** mit Verweis, wo sie hingehören.

## Ist-Stand (nichts doppelt bauen)
Tabelle: Pfad, was dort liegt, was damit geschieht. Bei Problemen: Messungen, Grundursachen, Befunde nach Wirkung.

## Architektur
Module, Besitzer des States, Grenzen, Datenfluss, Invarianten, verworfene Varianten

## Sicherheitsregeln
## Datenmodell
Typen, Zustände oder Schemas aus einem Prototyp dürfen als gekürztes Snippet hinein, mit Herkunft.

## Verhalten
Je Bereich nummeriert und beobachtbar: Auslöser, Ablauf, Ergebnis, genaue Texte, Standardwerte, Zeiten, Schwellen. ASCII-Skizze für jede neue Oberfläche.

## Einstellungen
| Ort | Schlüssel | Typ | Standard |

## Einstiege
## Berechtigungen, Datenschutz, Leistung
Mit Zahlen als Leistungsziele

## Randfälle (Verhalten festgelegt)
| Fall | Verhalten |

## Integration in den Code (verbindlich)
Echte, geprüfte Namen und Pfade; Neues als "neu" markiert; Build-Ziele, Registrierungen, Schemas, Migrationen, externe Programme, Texte und Sprachen

## Algorithmen im Detail
## Prüfstellen
An welchen Schnittstellen das Verhalten getestet wird: vorhandene vor neuen, so weit außen und so wenige wie möglich. Dazu vorhandene Tests als Muster.

## Arbeitspakete
Reihenfolge = Abhängigkeit. Jedes ein durchgehend prüfbares Stück für höchstens eine Session.

- [ ] **XY-1 Titel.** Was genau, welche Dateien. Erfüllt: Verhalten 1, 2. **Fertig, wenn** <Befehl oder Bedienschritte und erwartetes Ergebnis, einzeln aufgezählt>.

Kein Paket ohne "Fertig, wenn".

## Abdeckung
| Auftrag, Verhalten, Randfall | Pakete |
Jede Zeile hat mindestens ein Paket.

## Feature-Parität (bei Umbauten)
Was sich nicht ändern darf; der Review prüft jede Zeile.

## Ausführung
- Stand steht in Häkchen, Protokoll und `git log`, so ist ein Lauf wiederaufnehmbar.
- Je Paket: umsetzen, "Fertig, wenn" ausführen, Checks grün, Häkchen, Protokollzeile, Commit `<spec>: <ID> <Titel>`. Kein Push.
- Lücke: konservativste Variante bauen, "Annahme: …" protokollieren.
- Anhalten bei Datenverlust-, Sicherheits- oder Berechtigungsfragen, bei Unumkehrbarem oder nach außen Gerichtetem und wenn die Spec dem Code grundlegend widerspricht.
- Am Ende prüft ein frischer Agent gegen die Spec (PASS/FAIL). Nach zwei FAIL in Folge anhalten.
- Letzte Zeile: `SPEC-DONE <name>` oder `SPEC-BLOCKED <Grund>`.

## Neue Ideen (später)
## Protokoll
| Datum | Paket | Entscheidung oder Annahme | Grund | Beleg | Ergebnis |
