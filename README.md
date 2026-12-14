# cstack

English | [Deutsch](README.de.md)

My dev stack for Claude Code, built for my projects: Tauri, web, Python, Swift, Rust and Java.

My problem with agents: the bigger the codebase, the more often one mistake builds on the next, the fastest way replaces the best one, and goals end up only half reached.

**cstack makes the intent visible.** What "done" means is settled before anything gets built.

**cstack demands proof.** Claiming is not enough, checks and the running app decide.

**cstack keeps me in control.** The agent does local and reversible things right away. It asks about irreversible and outward-facing things.

## Installation

```
/plugin marketplace add Snenjih/cstack
/plugin install cstack@cstack
```

To try it without installing: `claude --plugin-dir <path to the cstack checkout>`. Enable auto-update once per device: `/plugin` → Marketplaces → `cstack` → Enable auto-update.

## Getting started

1. Once per project [`/cstack:setup`](./skills/setup/SKILL.md). It connects cstack with the project and offers `guard` (lints and checks) and `verify-setup` (operating the app).
2. [`/cstack:work`](./skills/work/SKILL.md) for everything that should be done carefully.

The rest depends on the situation.

## Usage

### Just [`/cstack:work`](./skills/work/SKILL.md)

```
/cstack:work The export drops the last row. Reproduce it first. Done when all rows arrive.
```

It shows an intent card and waits for your OK (with an approved spec or task it starts right away), picks a playbook and skills, keeps a decision log, implements in verified steps and has the result accepted independently.

<details>
<summary>The playbooks</summary>

| Playbook | What for |
|---|---|
| [feature](./skills/work/playbooks/feature.md) | new or changed behavior |
| [bugfix](./skills/work/playbooks/bugfix.md) | reproduce, prove the cause, fix |
| [refactor](./skills/work/playbooks/refactor.md) | change structure, keep behavior |
| [performance](./skills/work/playbooks/performance.md) | measure, find the bottleneck, measure again |
| [investigation](./skills/work/playbooks/investigation.md) | investigate only |
| [prototype](./skills/work/playbooks/prototype.md) | settle a design question with throwaway variants |
| [large](./skills/work/playbooks/large.md) | migrations and multi-part work |

</details>

### Large undertakings

```
/cstack:grill-me  →  /cstack:to-concept  →  Tasks  →  one task per session
                                         →  Spec   →  /cstack:work <spec>
                  →  /cstack:to-spec     →  /cstack:work <spec>
```

With subagents instead of in one session: [`/cstack:orchestrate`](./skills/orchestrate/SKILL.md) with a spec, task or phase.

## Skills

<details>
<summary>All skills</summary>

| Skill | Use it when |
|---|---|
| [`work`](./skills/work/SKILL.md) | something should be built, changed or investigated |
| [`orchestrate`](./skills/orchestrate/SKILL.md) | agents should work through a spec, phase or large task, in parallel where safe |
| [`setup`](./skills/setup/SKILL.md) | cstack is new in a project |
| [`guard`](./skills/guard/SKILL.md) | a project needs hard lints and checks |
| [`verify-setup`](./skills/verify-setup/SKILL.md) | agents should really operate the app |
| [`grill-me`](./skills/grill-me/SKILL.md) | you want to think an undertaking through |
| [`to-concept`](./skills/to-concept/SKILL.md) | it should become a concept and later tasks |
| [`to-spec`](./skills/to-spec/SKILL.md) | it should become one self-contained work order |
| [`architect`](./skills/architect/SKILL.md) | types and module boundaries should be settled before the code |
| [`arena`](./skills/arena/SKILL.md) | several solutions should compete |
| [`statechart`](./skills/statechart/SKILL.md) | states, flows or architecture should be drawn as a diagram |
| [`how`](./skills/how/SKILL.md) | you want to know how something works |
| [`why`](./skills/why/SKILL.md) | you want to know why it is built that way |
| [`audit`](./skills/audit/SKILL.md) | the whole project should be checked for architecture, duplicates and slop |
| [`pr`](./skills/pr/SKILL.md) | a PR should be created, made easy to review or checked for conflicts |
| [`deslop`](./skills/deslop/SKILL.md) | the current diff should be cleaned up |
| [`interrogate`](./skills/interrogate/SKILL.md) | agents should try to break your change |
| [`blast-radius`](./skills/blast-radius/SKILL.md) | you want to know what can break elsewhere |
| [`correct`](./skills/correct/SKILL.md) | the same mistake happens again |
| [`reflect`](./skills/reflect/SKILL.md) | the stack should learn from a session |
| [`handoff`](./skills/handoff/SKILL.md) | you pause or pick the work up again |
| [`in-your-own-words`](./skills/in-your-own-words/SKILL.md) | you suspect the agent has drifted |
| [`reframe`](./skills/reframe/SKILL.md) | you lack the technical terms and want an expert prompt from your idea |
| [`bro`](./skills/bro/SKILL.md) | you did not understand the last answer |
| [`principles`](./skills/principles/SKILL.md) | decisions need a named rule |
| [`principle-never-block-on-the-human`](./skills/principle-never-block-on-the-human/SKILL.md) | (the agent loads it itself) it would ask about something reversible |
| [`principle-guard-the-context-window`](./skills/principle-guard-the-context-window/SKILL.md) | (the agent loads it itself) the context fills up with raw data |
| [`principle-encode-lessons-in-structure`](./skills/principle-encode-lessons-in-structure/SKILL.md) | (the agent loads it itself) the same correction is due a second time |

</details>

### Examples

<details>
<summary>All examples</summary>

```
bugfix:        /cstack:work Login hangs after submitting. Reproduce it first.
feature:       /cstack:work Add dark mode. Done when all views switch.
investigate:   /cstack:work Why does the app start so slowly? Change nothing yet.
work it out:   /cstack:grill-me Sync between devices
audit:         /cstack:audit src-tauri
pr:            /cstack:pr make the PR easy to review
cross-check:   /cstack:interrogate
repetition:    /cstack:correct Agents keep bypassing the API client
steering:      subtract before you add, delete the old adapters first
```

</details>

## Agents

[`verifier`](./agents/verifier.md) checks with a fresh context whether the done criteria are really met. [`structure-reviewer`](./agents/structure-reviewer.md) asks whether it could be done much more simply. `work` starts both itself.

## Principles

Seventeen rules in [`principles`](./skills/principles/SKILL.md). You can call them by name.

<details>
<summary>All seventeen</summary>

| Group | Principles |
|---|---|
| Architecture | Foundational Thinking, Model the Domain, Redesign from First Principles, Boundary Discipline, Type System Discipline, Make Operations Idempotent, Separate Before Serializing Shared State |
| Debugging | Fix Root Causes |
| Against error chains | Attack the Premise, Subtract Before You Add, Migrate Callers Then Delete |
| Execution | Laziness Protocol, Sequence Verifiable Units, Prove It Works, Explain the Number |
| Quality | Minimize Reader Load, Test Behavior Not Implementation |

</details>

Plus three rules as separate skills that the agent loads itself: `principle-never-block-on-the-human`, `principle-guard-the-context-window` and `principle-encode-lessons-in-structure`.

## The stop hook

An approved `.cstack/check.sh` runs before the agent finishes. If it fails, the agent keeps working. Approvals are stored in `~/.claude/cstack/trusted`. This is the only rule here that is enforced. Everything else is guidance.

## Why there are planning skills

pstack leaves them out. I work well with concepts and specs on large undertakings, so they are part of it, each with verifiable done criteria.

## Adapting

The stack grows from real work: repeated mistakes go into the project via `correct`, lessons go into cstack via `reflect`.

## Origin and license

Builds on [pstack](./CREDITS.md) by Lauren Tan, plus parts from cursor-team-kit, thermos, dyl-stack and Matt Pocock's skills, all MIT. Details in [CREDITS.md](./CREDITS.md).
