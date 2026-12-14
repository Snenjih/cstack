# cstack

[English](README.md) | Deutsch

Mein Dev-Stack für Claude Code, gebaut für meine Projekte: Tauri, Web, Python, Swift, Rust und Java.

Mein Problem mit Agents: Je größer die Codebase, desto öfter baut ein Fehler auf dem nächsten auf, der schnellste Weg ersetzt den besten und Ziele sind am Ende nur halb erreicht.

**cstack macht die Absicht sichtbar.** Vor dem Bauen steht fest, was fertig bedeutet.

**cstack verlangt Beweise.** Behaupten reicht nicht, Checks und die laufende App entscheiden.

**cstack hält mich am Steuer.** Lokales und Umkehrbares macht der Agent sofort. Unumkehrbares und alles nach außen fragt er.

## Installation

```
/plugin marketplace add Snenjih/cstack
/plugin install cstack@cstack
```

Zum Ausprobieren ohne Installation: `claude --plugin-dir <Pfad zum cstack-Checkout>`. Auto-Update einmal pro Gerät aktivieren: `/plugin` → Marketplaces → `cstack` → Enable auto-update.

## Loslegen

1. Pro Projekt einmal [`/cstack:setup`](./skills/setup/SKILL.md). Er verbindet cstack mit dem Projekt und bietet `guard` (Lints und Checks) und `verify-setup` (App bedienen) an.
2. [`/cstack:work`](./skills/work/SKILL.md) für alles, was sorgfältig gemacht werden soll.

Der Rest ist situativ.

## Benutzung

### Einfach [`/cstack:work`](./skills/work/SKILL.md)

```
/cstack:work Export verliert die letzte Zeile. Erst reproduzieren. Fertig, wenn alle Zeilen ankommen.
```

Er zeigt eine Intent-Karte und wartet auf dein OK (bei freigegebener Spec oder Task läuft er direkt), wählt Playbook und Skills, führt ein Entscheidungsprotokoll, setzt in geprüften Schritten um und lässt das Ergebnis unabhängig abnehmen.

<details>
<summary>Die Playbooks</summary>

| Playbook | Wofür |
|---|---|
| [feature](./skills/work/playbooks/feature.md) | neues oder geändertes Verhalten |
| [bugfix](./skills/work/playbooks/bugfix.md) | reproduzieren, Ursache belegen, beheben |
| [refactor](./skills/work/playbooks/refactor.md) | Struktur ändern, Verhalten behalten |
| [performance](./skills/work/playbooks/performance.md) | messen, Engpass finden, nachmessen |
| [investigation](./skills/work/playbooks/investigation.md) | nur untersuchen |
| [prototype](./skills/work/playbooks/prototype.md) | Design-Frage mit Wegwerf-Varianten klären |
| [large](./skills/work/playbooks/large.md) | Migrationen und mehrteilige Arbeit |

</details>

### Große Vorhaben

```
/cstack:grill-me  →  /cstack:to-concept  →  Tasks   →  je Session ein Task
                                         →  Spec    →  /cstack:work <spec>
                  →  /cstack:to-spec     →  /cstack:work <spec>
```

Mit Subagents statt in einer Session: [`/cstack:orchestrate`](./skills/orchestrate/SKILL.md) mit Spec, Task oder Phase.

## Skills

<details>
<summary>Alle Skills</summary>

| Skill | Nimm ihn, wenn |
|---|---|
| [`work`](./skills/work/SKILL.md) | etwas gebaut, geändert oder untersucht werden soll |
| [`orchestrate`](./skills/orchestrate/SKILL.md) | Agents eine Spec, Phase oder große Aufgabe abarbeiten sollen, wo sicher auch parallel |
| [`setup`](./skills/setup/SKILL.md) | cstack in einem Projekt neu ist |
| [`guard`](./skills/guard/SKILL.md) | ein Projekt harte Lints und Checks braucht |
| [`verify-setup`](./skills/verify-setup/SKILL.md) | Agents die App wirklich bedienen sollen |
| [`grill-me`](./skills/grill-me/SKILL.md) | du ein Vorhaben durchdenken willst |
| [`to-concept`](./skills/to-concept/SKILL.md) | daraus ein Konzept und später Tasks werden sollen |
| [`to-spec`](./skills/to-spec/SKILL.md) | daraus ein Arbeitsauftrag am Stück werden soll |
| [`architect`](./skills/architect/SKILL.md) | Typen und Modulgrenzen vor dem Code stehen sollen |
| [`arena`](./skills/arena/SKILL.md) | mehrere Lösungen gegeneinander antreten sollen |
| [`statechart`](./skills/statechart/SKILL.md) | Zustände, Abläufe oder Architektur als Diagramm gezeichnet werden sollen |
| [`how`](./skills/how/SKILL.md) | du wissen willst, wie etwas funktioniert |
| [`why`](./skills/why/SKILL.md) | du wissen willst, warum es so gebaut ist |
| [`audit`](./skills/audit/SKILL.md) | das ganze Projekt auf Architektur, Duplikate und Slop geprüft werden soll |
| [`pr`](./skills/pr/SKILL.md) | ein PR erstellt, leicht prüfbar gemacht oder auf Konflikte geprüft werden soll |
| [`deslop`](./skills/deslop/SKILL.md) | der aktuelle Diff aufgeräumt werden soll |
| [`interrogate`](./skills/interrogate/SKILL.md) | Agents versuchen sollen, deine Änderung zu brechen |
| [`blast-radius`](./skills/blast-radius/SKILL.md) | du wissen willst, was woanders kaputtgehen kann |
| [`correct`](./skills/correct/SKILL.md) | derselbe Fehler wieder passiert |
| [`reflect`](./skills/reflect/SKILL.md) | aus einer Session der Stack lernen soll |
| [`handoff`](./skills/handoff/SKILL.md) | du pausierst oder wieder einsteigst |
| [`in-your-own-words`](./skills/in-your-own-words/SKILL.md) | du vermutest, dass der Agent abgedriftet ist |
| [`reframe`](./skills/reframe/SKILL.md) | dir die Fachbegriffe fehlen und du aus deiner Idee einen Experten-Prompt willst |
| [`bro`](./skills/bro/SKILL.md) | du die letzte Antwort nicht verstanden hast |
| [`principles`](./skills/principles/SKILL.md) | Entscheidungen eine benannte Regel brauchen |
| [`principle-never-block-on-the-human`](./skills/principle-never-block-on-the-human/SKILL.md) | (lädt der Agent selbst) er bei Umkehrbarem nachfragen würde |
| [`principle-guard-the-context-window`](./skills/principle-guard-the-context-window/SKILL.md) | (lädt der Agent selbst) der Kontext sich mit Rohdaten füllt |
| [`principle-encode-lessons-in-structure`](./skills/principle-encode-lessons-in-structure/SKILL.md) | (lädt der Agent selbst) dieselbe Korrektur zum zweiten Mal fällig wird |

</details>

### Beispiele

<details>
<summary>Alle Beispiele</summary>

```
bugfix:        /cstack:work Login hängt nach dem Absenden. Erst reproduzieren.
feature:       /cstack:work Füge Dark Mode hinzu. Fertig, wenn alle Ansichten umschalten.
untersuchen:   /cstack:work Warum startet die App so langsam? Noch nichts ändern.
ausarbeiten:   /cstack:grill-me Sync zwischen Geräten
audit:         /cstack:audit src-tauri
pr:            /cstack:pr mach den PR leicht prüfbar
gegenprüfung:  /cstack:interrogate
wiederholung:  /cstack:correct Agents umgehen ständig den API-Client
steuern:       subtract before you add, lösch zuerst die alten Adapter
```

</details>

## Agents

[`verifier`](./agents/verifier.md) prüft mit frischem Kontext, ob die Fertig-Kriterien wirklich erfüllt sind. [`structure-reviewer`](./agents/structure-reviewer.md) fragt, ob es deutlich einfacher ginge. `work` startet beide selbst.

## Prinzipien

Siebzehn Regeln in [`principles`](./skills/principles/SKILL.md). Du kannst sie beim Namen nennen.

<details>
<summary>Alle siebzehn</summary>

| Gruppe | Prinzipien |
|---|---|
| Architektur | Foundational Thinking, Model the Domain, Redesign from First Principles, Boundary Discipline, Type System Discipline, Make Operations Idempotent, Separate Before Serializing Shared State |
| Fehlersuche | Fix Root Causes |
| Gegen Fehlerketten | Attack the Premise, Subtract Before You Add, Migrate Callers Then Delete |
| Ausführung | Laziness Protocol, Sequence Verifiable Units, Prove It Works, Explain the Number |
| Qualität | Minimize Reader Load, Test Behavior Not Implementation |

</details>

Dazu drei Regeln als eigene Skills, die der Agent selbst lädt: `principle-never-block-on-the-human`, `principle-guard-the-context-window` und `principle-encode-lessons-in-structure`.

## Der Stop-Hook

Ein freigegebenes `.cstack/check.sh` läuft, bevor der Agent fertig wird. Schlägt es fehl, arbeitet er weiter. Freigaben stehen in `~/.claude/cstack/trusted`. Das ist die einzige Regel hier, die erzwungen wird. Alles andere ist Anleitung.

## Warum es Planungs-Skills gibt

pstack verzichtet darauf. Ich arbeite bei großen Vorhaben gut mit Konzepten und Specs, deshalb gehören sie dazu, jeweils mit prüfbaren Fertig-Kriterien.

## Anpassen

Der Stack wächst aus echter Arbeit: Wiederholte Fehler gehen über `correct` ins Projekt, Lehren über `reflect` in cstack.

## Herkunft und Lizenz

Baut auf [pstack](./CREDITS.md) von Lauren Tan, dazu Teile aus cursor-team-kit, thermos, dyl-stack und den Skills von Matt Pocock, alle MIT. Details in [CREDITS.md](./CREDITS.md).
