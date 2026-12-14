---
name: orchestrate
description: Works through a spec, tasks or a job as orchestrator, with subagents sequentially or in parallel waves.
disable-model-invocation: true
argument-hint: <spec, task, phase or job>
---

# Orchestrate

Job: $ARGUMENTS

You plan, delegate, check and decide. The goal is the whole job with as few tokens and as little waiting time as possible. Explicit instructions from the user take precedence over the rules here.

`../work/SKILL.md` sections 0, 1 (Confirm intent), "Decision log" and "Rules against shortcuts" apply, as does `../principle-guard-the-context-window/SKILL.md`.

## Limits

- Commits without asking.
- Push and PR only on command or approval.
- You stay on the existing branch and in the existing worktree. Branch switches and worktrees only on command, this also applies to agents.
- Stop and ask for anything irreversible.

## 1. Plan

Break the job into units: work packages of the spec, tasks of the roadmap or your own pieces that are verifiable end to end. Per unit: preconditions, write scope, check. What is already done (checkmarks, roadmap, `git log`) is not built again.

Note uncommitted changes beforehand (`git status`). They belong to the user and go into no commit.

**Tests.** Find out what the project's checks cost (docs, CI configuration, one measured run), and settle who runs what when:
- Fast suite: every agent runs it for its unit.
- Slow suite: agents run only the targeted tests of their unit. You start the full suite yourself, in the background, at a few sensible points and always at the end.
- While a wave is running, nobody starts anything that also checks the half-finished state of the others.

Form the waves according to section 2 and show the plan as a short table before the first agent starts: wave, units, who tests what, for units running alone the reason.

## 2. Form waves

Invoking this skill is the explicit permission for parallelism under these rules. It replaces a general preference for sequential subagents, for example from a `CLAUDE.md`. Only an instruction in the job or in the conversation restricts it.

Check yourself which ready units do not get in each other's way. They run together in one wave, at most **3**, if all of this holds:
- none depends on another
- the write scopes are separate, also for shared types, registries, configuration, lockfiles and translations
- they share no runtime resource: port, database, build folder, dev server, simulator
- none needs a command that rewrites the whole project (formatter, codegen, package installation)

Shared bookkeeping files (spec, roadmap, log) do not count as a shared write scope. A "commit per package" in spec or phase does not prevent parallelism, who commits is settled by section 3.

When in doubt, sequential. You start the agents of one wave in a single message. The next wave only starts once the running one has been checked and committed.

## 3. Delegate

You do absolute trifles in a few files yourself. Every real piece of work gets a fresh agent, also corrections and troubleshooting.

The task stands on its own and points to material instead of retelling it:

- Spec or task path, unit ID, relevant commits
- Absolute paths to `../work/SKILL.md` ("Rules against shortcuts") and to the fitting playbook, with the instruction to read them first
- Write scope; what runs in parallel and is off limits
- Which checks it runs and which not
- The limits from above
- **Bookkeeping:** For its unit, it maintains checkmarks, roadmap status, completion evidence and log line itself. In shared files it changes only its own lines via Edit and never overwrites the whole file.
- **Commit, sequential:** It commits its unit itself, after green checks, in the format of the spec or phase.
- **Commit, parallel:** It commits and stages nothing.
- Return: `PASS`, `ISSUES` or `BLOCKED`, changed files, commit, commands with result, assumptions. Short.

## 4. Check the wave

Wait for all agents of the wave.

1. Compare the returns with `git status`, `git log` and the diff: write scope respected, no shortcuts, bookkeeping present.
2. Run the checks that the plan assigns to you. What an agent has already proven, you only repeat after parallel waves or in case of doubt.
3. After parallel waves: commit per unit with explicit paths, shared bookkeeping files last.
4. If something fails, it goes to a fresh agent with the original task and the finding. Reset the status of the unit. Stop after two failures of the same unit.

No review or verifier agents per unit. Exception: later units build on a risky one (data format, migration, security). Then the agent only records the status after the review.

## 5. Acceptance

1. Full checks on the final state.
2. `cstack:verifier` once over the entire diff with the done criteria, for noticeable structural changes `cstack:structure-reviewer` in parallel.
3. Findings bundled to one agent, afterwards re-check only the affected points. Stop after two FAILs in a row.
4. Report per criterion: **proven**, **not met** or **not verifiable**, plus commits, assumptions and open points. For specs the report ends with their last line.
