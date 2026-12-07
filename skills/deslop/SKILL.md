---
name: deslop
description: Entfernt KI-Slop und überflüssige Kommentare aus dem Diff, ohne Verhalten zu ändern.
disable-model-invocation: true
---

Umfang: $ARGUMENTS (ohne Angabe: Diff gegen den Basisbranch inklusive Arbeitsverzeichnis)

- **Kommentare** löschen, außer Lizenzköpfe, öffentliche API-Doku, erzwungenes Verhalten fremder Systeme und Links zu Issues, die eine Einschränkung erklären. Im Zweifel löschen.
- Erklärt ein Kommentar eine Überraschung im eigenen Code, reicht Löschen nicht: umbenennen, extrahieren oder typisieren. Was größer ist, als offen melden.
- Warnt ein Kommentar ("nicht ändern"), schlage einen Typ, Test oder Lint vor, der das erzwingt.
- Defensive Checks und `try/catch` auf vertrauten Pfaden, `any` und Casts zum Umgehen von Typen, Lint-Unterdrückungen, tiefe Verschachtelung, Brüche mit dem Stil der Umgebung beheben.

Führe danach die Checks aus. Berichte kurz, was entfernt wurde und was offen ist.
