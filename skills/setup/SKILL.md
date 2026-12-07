---
name: setup
description: Verbindet cstack mit einem Projekt (Ziele, Ablageorte, Befehle, Regeln) und richtet auf Wunsch Checks und Verifikation ein.
disable-model-invocation: true
argument-hint: "[docs]"
---

# Setup

Auftrag: $ARGUMENTS

- Leeres oder fast leeres Projekt: folge `new-project.md`.
- `docs` als Auftrag: folge "Pflege" in `docs.md`.
- Sonst die Schritte unten.

Ergebnis: `.cstack/project.md` und ein Verweis in der `CLAUDE.md`. Erneutes Ausführen aktualisiert beides.

## 1. Erkunden

Lies `CLAUDE.md`, README, Manifeste, CI und die Ordner: Sprachen, Befehle für Start, Test, Lint, Build, vorhandene Konzepte, Specs, Tasks, Roadmap, ADRs, deren Benennung, vorhandene Skills und Regeln. **Vorhandene Orte und Formate werden übernommen, nichts wird verschoben.**

## 2. Fragen

Nur was der Code nicht beantwortet, in einer Runde mit Empfehlung: Ziel des Projekts, was es nicht sein soll, Qualitätsprioritäten, Dinge, die ein Agent nie darf, Umgang mit Git (Branches, Commits durch den Agent), ob `.cstack/log/` eingecheckt wird.

## 3. Zeigen, dann schreiben

Zeig den Entwurf und warte auf ein OK. `.cstack/project.md`, unter 100 Zeilen:

- **Ziel** und Nicht-Ziele
- **Stack und Befehle** (nur ausgeführte und funktionierende; sonst als ungeprüft markiert)
- **Architektur:** Module, Grenzen, wo Neues hingehört
- **Ablage:** Konzepte (`docs/concepts/`), Specs (`docs/specs/`), Tasks und Roadmap (`docs/tasks/`), Audits (`docs/audit/`), Protokolle (`.cstack/log/`), jeweils mit Benennung und Vorlage
- **Regeln:** Verbote, Stopp-Bedingungen, Git-Umgang
- **Stand der Absicherung:** `check.sh`, verify-Skill, Lücken

Ergänze in der `CLAUDE.md` des Projekts (anlegen, falls keine da ist) nur:

    ## cstack
    @.cstack/project.md
    Für Aufgaben `/cstack:work` nutzen.

Widerspricht die vorhandene `CLAUDE.md` den Angaben oder dem Code, melde das statt es zu überschreiben.

## 4. Docs ordnen

Fehlt eine Struktur oder ist sie unklar, folge `docs.md`: Vorschlag zeigen, nach OK anlegen.

## 5. Absicherung anbieten

Biete nacheinander an: `../guard/SKILL.md`, dann `../verify-setup/SKILL.md`. Optional zum Schluss `../audit/SKILL.md` für den Ausgangsstand.
