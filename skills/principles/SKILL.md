---
name: principles
description: Zehn benannte Regeln für Architektur, gegen Fehlerketten und für Codequalität. Nutzen beim Entwerfen, Refactoren, Reviewen und wenn der Nutzer ein Prinzip beim Namen nennt.
---

# Prinzipien

Wende an, was zur Situation passt. Nenne im Bericht ein Prinzip nur, wenn es eine Entscheidung geändert hat, und sag welche.

## Architektur

**Foundational Thinking** (vor neuer Logik). Zuerst die Datenform: Kerntypen und Zugriffswege. Frag bei geteiltem State, was passiert, wenn ein anderer ihn gleichzeitig ändert.

**Model the Domain** (viele Verzweigungen oder Flags). State Machine, getyptes Modell oder Registry statt verstreuter Bedingungen. Warnzeichen: noch ein `if`-Zweig, ein zweiter Boolean, der synchron bleiben muss. Keine Abstraktion, die keine Zweige oder ungültigen Zustände entfernt.

**Redesign from First Principles** (neue Anforderung in altem Design). Nicht anbauen. Entwirf, als wäre sie von Anfang an da gewesen, und liefere in Schritten.

**Boundary Discipline** (Validierung, Fehlerbehandlung, Adapter). An Systemgrenzen prüfen und parsen, innen den Typen vertrauen. Logik in reine Funktionen, Framework-Schicht dünn.

**Type System Discipline** (Typen und Signaturen). Ungültige Zustände nicht darstellbar machen, verschiedene Bedeutungen bekommen verschiedene Typen, Typen aus der maßgeblichen Quelle ableiten.

## Gegen Fehlerketten

**Attack the Premise** (zwei Fixes mit derselben Annahme sind gescheitert). Schreib die Annahme auf und teste sie direkt, bevor du den nächsten Fix baust.

**Subtract Before You Add** (Erweitern, Umbauen). Erst toten Code und unnötige Schichten entfernen, dann bauen.

**Migrate Callers Then Delete** (neue interne API). Alle Aufrufer umstellen und die alte im selben Zug löschen. Gilt nicht, wenn Externe von ihr abhängen.

## Qualität

**Minimize Reader Load** (schwer nachvollziehbarer Code). Schichten, die nur durchreichen, auflösen. State so lokal wie möglich, ableiten statt synchronisieren.

**Test Behavior, Not Implementation** (Tests). Der Test scheitert, wenn das Verhalten bricht, und besteht, wenn sich nur das Innere ändert. Erwartete Werte kommen aus der Anforderung, nicht aus dem getesteten Code.
