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

Gibt es ein früheres `docs/audit/*.md`, lies dessen Zahlen und Fundliste für den Vergleich in Schritt 4, dazu die verworfenen Verdächte und vom Nutzer abgelehnten Umbauten. Sie werden nur neu gemeldet, wenn sich der Beleg geändert hat, mit Hinweis darauf.

Ohne vorgegebenen Schwerpunkt gehen die häufig geänderten Bereiche vor: dort zahlt sich ein Umbau aus.

Zähle außerdem die Kommentare, ohne etwas ins Projekt zu schreiben: `python3 <Ordner dieses Skills>/../guard/comments.py` listet ohne Ausgangsstand jede Datei mit ihrer Anzahl.

## 2. Parallel untersuchen

Je Blickwinkel aus `checklist.md` ein `Explore`-Agent. Gib jedem: die Landkarte, den Umfang, seinen Abschnitt der Checkliste **wörtlich**, die "Regeln für alle" und das Fundformat. Bei großen Projekten zusätzlich nach Modulen teilen.

## 3. Prüfen

Lass jeden Fund durch das Gate in `gate.md`. Was dort scheitert, fliegt raus oder wird herabgestuft. Fasse Funde mit gleicher Ursache zusammen: zehn Symptome eines fehlenden Moduls sind ein Fund.

Starte danach je Fund mit Schwere hoch (höchstens 15) einen `verifier`-Agenten ohne deinen Kontext. Gib ihm nur den Fund samt Belegen und den Auftrag, ihn zu **widerlegen**: Beleg nachlesen, Aufrufpfad nachverfolgen, nach einer Erklärung suchen, die den Fund entkräftet. Trage das Ergebnis als Status ein (bestätigt, herabgestuft, widerlegt). Widerlegte Funde kommen in die Liste der verworfenen Verdächte.

## 4. Berichten

`docs/audit/<datum>.md`:
1. Gesamtbild in fünf Sätzen und die drei wichtigsten Ursachen
2. Zahlen
3. Seit dem letzten Audit: neue, behobene und noch offene Funde, Zahlen im Vergleich (Zeilen der größten Dateien, Kommentare, Zyklen, Duplikate). Gab es keins: "erstes Audit", Abschnitt entfällt
4. Hauptfunde (höchstens 15), sortiert nach Schaden mal Änderungshäufigkeit, mit Status
5. Zielbild für die betroffenen Teile, mit Diagramm heute → Ziel
6. Reihenfolge: was zuerst, weil anderes darauf aufbaut; schnelle Gewinne getrennt
7. Leitplanken, die einen Rückfall verhindern
8. Weitere Funde als Liste und verworfene Verdächte
9. Abdeckung: Tabelle Checklisten-Abschnitt A–H × Modul, je Zelle Fund, sauber oder nicht geprüft. Die Agenten melden dafür am Ende ihre Abdeckung

## 5. Weiter

Zeig die Kurzfassung und frag, was angegangen wird. Lehnt der Nutzer einen Umbau mit dauerhaftem Grund ab, trag Fund und Grund im Bericht ein. Ausarbeiten mit `../grilling/SKILL.md`, festhalten mit `../to-concept/SKILL.md` oder `../to-spec/SKILL.md`, beheben mit `../work/SKILL.md`, einen Fund nach dem anderen, Verhalten vorher festgehalten.
