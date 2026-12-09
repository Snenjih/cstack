---
name: principles
description: Siebzehn benannte Regeln für Architektur, Fehlersuche, Ausführung und Codequalität. Nutzen beim Entwerfen, Refactoren, Reviewen und wenn der Nutzer ein Prinzip beim Namen nennt.
---

# Prinzipien

Wende an, was zur Situation passt. Nenne im Bericht ein Prinzip nur, wenn es eine Entscheidung geändert hat, und sag welche.

## Architektur

**Foundational Thinking** (vor neuer Logik). Zuerst die Datenform: Kerntypen und Zugriffswege. Frag bei geteiltem State, was passiert, wenn ein anderer ihn gleichzeitig ändert.

**Model the Domain** (viele Verzweigungen oder Flags). State Machine, getyptes Modell oder Registry statt verstreuter Bedingungen. Warnzeichen: noch ein `if`-Zweig, ein zweiter Boolean, der synchron bleiben muss. Keine Abstraktion, die keine Zweige oder ungültigen Zustände entfernt.

**Redesign from First Principles** (neue Anforderung in altem Design). Nicht anbauen. Entwirf, als wäre sie von Anfang an da gewesen, und liefere in Schritten.

**Make Operations Idempotent** (Befehle, Migrationen, Schleifen mit Abbrüchen und Retries). Jeden Schritt aus dem vorhandenen Zustand ableiten, nicht aus dem, was der letzte Lauf vorhatte: Zustand lesen, mit dem Ziel vergleichen, nur die Differenz anwenden. Reste (Locks, Temp-Dateien, halb Geschriebenes) müssen als veraltet erkennbar sein; erst in einen Temp-Pfad schreiben, dann umbenennen. Test: Was passiert bei zwei Läufen, und wenn der letzte an jeder Stelle abbrach?

**Separate Before Serializing Shared State** (mehrere Akteure schreiben dieselbe Datei, denselben Branch oder Key). Zuerst das Teilen beseitigen: jeder Akteur bekommt eine eigene Datei, einen eigenen Key oder Branch, zusammengeführt wird erst beim Lesen. Nur bei echter Invariante strukturell serialisieren (Lockfile, ein Schreiber, sequenzielle Phasen). Anweisungen sind keine Nebenläufigkeitskontrolle.

**Boundary Discipline** (Validierung, Fehlerbehandlung, Adapter). An Systemgrenzen prüfen und parsen, innen den Typen vertrauen. Logik in reine Funktionen, Framework-Schicht dünn.

**Type System Discipline** (Typen und Signaturen). Ungültige Zustände nicht darstellbar machen, verschiedene Bedeutungen bekommen verschiedene Typen, Typen aus der maßgeblichen Quelle ableiten.

## Fehlersuche

**Fix Root Causes** (Debugging). Reproduziere zuerst, frag so lange nach dem Warum, bis die Antwort eine falsche Entscheidung im Code ist. Frag, ob der auslösende Zustand legitim ist: Dann behandle ihn dort, wo der Code brach. Dürfte er nie entstehen, versteckt ein Check das Fehlverhalten, also finde, was ihn erzeugt. Guards, Retries, verschluckte Fehler und geklemmte Werte sind die üblichen Verstecke. Fixe das Muster, nicht die Instanz: such jede Stelle mit demselben Fehler.

## Gegen Fehlerketten

**Attack the Premise** (zwei Fixes mit derselben Annahme sind gescheitert). Schreib die Annahme auf und teste sie direkt, bevor du den nächsten Fix baust.

**Subtract Before You Add** (Erweitern, Umbauen). Erst toten Code und unnötige Schichten entfernen, dann bauen.

**Migrate Callers Then Delete** (neue interne API). Alle Aufrufer umstellen und die alte im selben Zug löschen. Gilt nicht, wenn Externe von ihr abhängen.

## Ausführung

**Laziness Protocol** (Diff-Größe, Abstraktionen, Schichten). Kleinste Änderung, die das Problem löst. Eine Entscheidung an eine Quelle der Wahrheit legen und als einfaches Flag weitergeben, nicht an mehreren Stellen wiederholen. Weniger Zeilen schlagen "elegante" Vorlage.

**Sequence Verifiable Units** (mehrstufige Arbeit, Serien ähnlicher Änderungen, Commit-Reihenfolge). Kleine Einheiten, jede endet in einem prüfbaren Zustand: bekannter guter Stand, eine Änderung, Prüfung, weiter. Auch wenn ein Tool die Änderungen macht. Liefere in der Reihenfolge, die die Arbeit beweist: erst der fehlschlagende Test, dann der Fix; erst das Löschen, dann der Umbau.

**Prove It Works** (vor "fertig"). Am echten Artefakt prüfen: Feature ausführen, den tatsächlichen Wert lesen, den Diff ansehen. Stellvertreter (Dateizeiten, Selbstauskunft, Cache, "kompiliert") zählen nicht. Schlägt eine Prüfung fehl, verdächtige zuerst die Messmethode. Skripte die Prüfung, wenn möglich.

**Explain the Number** (vor einer Messung und bevor du eine Zahl glaubst, berichtest oder darauf handelst). Lege die Entscheidung vor dem Lauf fest und das Ergebnis, das sie ändern würde. Frag "warum nicht doppelt so schnell?" und benenne den Engpass aus Profil oder Zählern. Schließ aus, dass etwas anderes gemessen wurde (Fehler, übersprungene oder gecachte Arbeit, nie gelaufener Code, Rauschen). Führ Laufzahl, Streuung und Engpass mit der Zahl.

## Qualität

**Minimize Reader Load** (schwer nachvollziehbarer Code). Schichten, die nur durchreichen, auflösen. State so lokal wie möglich, ableiten statt synchronisieren.

**Test Behavior, Not Implementation** (Tests). Der Test scheitert, wenn das Verhalten bricht, und besteht, wenn sich nur das Innere ändert. Erwartete Werte kommen aus der Anforderung, nicht aus dem getesteten Code.
