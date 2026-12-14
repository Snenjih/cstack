---
name: setup
description: Connects cstack with a project (goals, storage locations, commands, rules) and on request sets up checks and verification.
disable-model-invocation: true
argument-hint: "[docs]"
---

# Setup

Job: $ARGUMENTS

- Empty or nearly empty project: follow `new-project.md`.
- `docs` as job: follow "Maintenance" in `docs.md`.
- Otherwise the steps below.

Result: `.cstack/project.md` and a reference in the `CLAUDE.md`. Running it again updates both.

## 1. Explore

Read `CLAUDE.md`, README, manifests, CI and the folders: languages, commands for start, test, lint, build, existing concepts, specs, tasks, roadmap, ADRs, their naming, existing skills and rules. **Existing locations and formats are adopted, nothing is moved.**

## 2. Ask

Only what the code does not answer, in one round with a recommendation: goal of the project, what it should not be, quality priorities, things an agent must never do, handling of git (branches, commits by the agent), whether `.cstack/log/` is checked in.

## 3. Show, then write

Show the draft and wait for an OK. `.cstack/project.md`, under 100 lines:

- **Goal** and non-goals
- **Stack and commands** (only executed and working ones; otherwise marked as unverified)
- **Architecture:** modules, boundaries, where new things belong
- **Storage:** concepts (`docs/concepts/`), specs (`docs/specs/`), tasks and roadmap (`docs/tasks/`), audits (`docs/audit/`), logs (`.cstack/log/`), each with naming and template
- **Rules:** prohibitions, stop conditions, git handling
- **State of safeguards:** `check.sh`, verify skill, gaps

In the project's `CLAUDE.md` (create it if there is none) add only:

    ## cstack
    @.cstack/project.md
    Use `/cstack:work` for tasks.

If the existing `CLAUDE.md` contradicts the information or the code, report that instead of overwriting it.

## 4. Organize docs

If a structure is missing or unclear, follow `docs.md`: show a proposal, create it after an OK.

## 5. Offer safeguards

Offer in turn: `../guard/SKILL.md`, then `../verify-setup/SKILL.md`. Optionally at the end `../audit/SKILL.md` for the baseline.
