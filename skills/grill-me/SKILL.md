---
name: grill-me
description: Hartnäckiges Interview, um ein Vorhaben auszuarbeiten.
disable-model-invocation: true
argument-hint: "[Vorhaben]"
---

Rufe das Skill-Tool mit "cstack:grilling" auf. Vorhaben: $ARGUMENTS

Zusätzlich während des Interviews:
- Sagt der Nutzer, wie etwas heute funktioniert, prüf es am Code und nenne Widersprüche.
- Ist ein Begriff unscharf oder doppeldeutig, schlag einen Namen vor. Geklärte Fachbegriffe kommen sofort ins Glossar des Projekts (ohne eigenes: `docs/glossary.md`), ein bis zwei Sätze je Begriff, ohne Umsetzungsdetails.

Ist alles geklärt und bestätigt, fasse die Entscheidungen zusammen und nenne den nächsten Schritt: `/cstack:to-concept` oder `/cstack:to-spec`.
