---
name: verify-setup
description: Creates or maintains a skill for the current project that operates the running app like a user and proves behavior.
disable-model-invocation: true
---

# Verify-Setup

The result is `.claude/skills/verify-<app>/`. If it already exists, follow the section "Maintain".
Write for an agent that has never seen the app.

## 1. Question the repo, not the user

- **Surface:** what does the user operate (web, desktop, CLI, API, library)?
- **Start:** the documented command, ports, environment variables, test data, login
- **Control:** existing harnesses first, otherwise `surfaces.md`
- **Observe:** screenshots, output, logs, files, database state
- **Isolate:** can a second instance run next to the user's?

If the project does not start this way, fix or report that first. If only a file that is irrelevant to the behavior blocks the start, the skill may create it, marked as test scaffolding, and remove it during cleanup.

## 2. Create the skill

`SKILL.md` with `name: verify-<app>` and a `description` that names app and occasion, so agents find it themselves. Sections, without placeholders:

- **Start**, also from an empty data directory including migrations and test data, and how to recognize that the app is usable (a responding process is not enough)
- **Doctor:** read-only check whether your own instance with the current state is really running
- **Operate:** real commands and stable selectors from this repo
- **Evidence:** what gets stored where, action and result, also side effects. The real user path counts, no internal setters or test endpoints. What a dry run or test mode really leaves out is observed in files, network and git
- **Cleanup:** end only processes you started yourself, keep evidence
- **Limits:** what cannot be verified here
- **Helper scripts:** executable, with the call shown

Plus `features/README.md` (index, shared preconditions) and `features/<name>.md` for the three to five most important functions, structured like `feature-example.md`. Each names **all** entry points. If a precondition is missing for a path, it reports that path as not met and the reason is listed under pitfalls. A path is never weakened so that it passes, and an entry point never counts as verified because another one worked.

## 3. Prove

Run the skill completely once: start, doctor, one function, evidence, cleanup. Check that the evidence is still there. Clean up after every failed attempt too. A skill that was never run is a draft, then say so. If the proof ran in a substitute for the real target (container, local stack), name the steps that remain unverified because of it.

## Maintain

1. Reconcile the index with the feature files, compare each file with the code and search the latest changes for missing functions.
2. Drive every function live once, even if the code looks unchanged. After every failure, doctor first.
3. Outdated description or harness gap: correct it in the verify skill and drive again. Broken behavior of the app: report it, do not write it away in the docs and change no product code.
4. End with exactly one result: **clean** (everything checked, nothing to change), **changed** (evidenced corrections) or **blocked** (what prevented checking everything).
