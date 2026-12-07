---
name: audit
description: Tiefe Analyse des ganzen Projekts (nicht nur des Diffs) auf Architektur, Duplikate, Modularität, Slop, Ausreden, Fehlerbehandlung, Tests und Leitplanken.
disable-model-invocation: true
argument-hint: "[Ordner oder Schwerpunkt]"
---

# Audit

Umfang: $ARGUMENTS (ohne Angabe: alles außer Abhängigkeiten, Build-Ausgaben und generiertem Code)

Erst nur analysieren. Ändere keinen Code.

## 1. Landkarte

Lies `.cstack/project.md` und `CLAUDE.md`. Erhebe: Module und ihre Abhängigkeiten, Zeilen je Datei, Dateien pro Ordner, die 20 größten Dateien, die am häufigsten geänderten (`git log --since=6.months --name-only`), Dateien, die oft gemeinsam geändert werden. Nutze Werkzeuge ohne Eingriff ins Projekt, etwa `jscpd`, `knip`, `madge`, `dependency-cruiser`, `cargo machete`, `cargo tree -d`, `vulture`. Vor einem Download fragen. Nicht Gemessenes nennen.

Zähle außerdem die Kommentare, ohne etwas ins Projekt zu schreiben: `python3 <Ordner dieses Skills>/../guard/comments.py` listet ohne Ausgangsstand jede Datei mit ihrer Anzahl.

## 2. Parallel untersuchen

Je Blickwinkel aus `checklist.md` ein `Explore`-Agent. Gib jedem: die Landkarte, den Umfang, seinen Abschnitt der Checkliste **wörtlich**, die "Regeln für alle" und das Fundformat. Bei großen Projekten zusätzlich nach Modulen teilen.

## 3. Prüfen

Lies jeden Fund mit Schwere hoch selbst nach. Verwirf, was nicht stimmt. Fasse Funde mit gleicher Ursache zusammen: zehn Symptome eines fehlenden Moduls sind ein Fund.

## 4. Berichten

`docs/audit/<datum>.md`:
1. Gesamtbild in fünf Sätzen und die drei wichtigsten Ursachen
2. Zahlen
3. Hauptfunde (höchstens 15), sortiert nach Schaden mal Änderungshäufigkeit
4. Zielbild für die betroffenen Teile, mit Diagramm heute → Ziel
5. Reihenfolge: was zuerst, weil anderes darauf aufbaut; schnelle Gewinne getrennt
6. Leitplanken, die einen Rückfall verhindern
7. Weitere Funde als Liste, verworfene Verdächte, nicht Untersuchtes

## 5. Weiter

Zeig die Kurzfassung und frag, was angegangen wird. Ausarbeiten mit `../grilling/SKILL.md`, festhalten mit `../to-concept/SKILL.md` oder `../to-spec/SKILL.md`, beheben mit `../work/SKILL.md`, einen Fund nach dem anderen, Verhalten vorher festgehalten.
