---
name: principles
description: Seventeen named rules for architecture, debugging, execution and code quality. Use when designing, refactoring, reviewing and when the user calls a principle by name.
---

# Principles

Apply what fits the situation. Name a principle in the report only if it changed a decision, and say which one.

## Architecture

**Foundational Thinking** (before new logic). Data shape first: core types and access paths. For shared state, ask what happens when someone else changes it at the same time.

**Model the Domain** (many branches or flags). State machine, typed model or registry instead of scattered conditions. Warning signs: yet another `if` branch, a second boolean that has to stay in sync. No abstraction that removes no branches or invalid states.

**Redesign from First Principles** (new requirement in an old design). Do not bolt it on. Design as if it had been there from the start, and deliver in steps.

**Make Operations Idempotent** (commands, migrations, loops with aborts and retries). Derive every step from the existing state, not from what the last run intended: read the state, compare with the target, apply only the difference. Leftovers (locks, temp files, half-written things) must be recognizable as stale; write to a temp path first, then rename. Test: what happens with two runs, and if the last one aborted at any given point?

**Separate Before Serializing Shared State** (several actors write the same file, the same branch or key). Eliminate the sharing first: every actor gets its own file, its own key or branch, merging happens only on read. Only with a real invariant serialize structurally (lockfile, one writer, sequential phases). Instructions are not concurrency control.

**Boundary Discipline** (validation, error handling, adapters). Check and parse at system boundaries, trust the types inside. Logic into pure functions, thin framework layer.

**Type System Discipline** (types and signatures). Make invalid states unrepresentable, different meanings get different types, derive types from the authoritative source.

## Debugging

**Fix Root Causes** (debugging). Reproduce first, keep asking why until the answer is a wrong decision in the code. Ask whether the triggering state is legitimate: then handle it where the code broke. If it should never arise, a check hides the misbehavior, so find what produces it. Guards, retries, swallowed errors and clamped values are the usual hiding places. Fix the pattern, not the instance: look for every spot with the same error.

## Against error chains

**Attack the Premise** (two fixes with the same assumption have failed). Write down the assumption and test it directly before you build the next fix.

**Subtract Before You Add** (extending, restructuring). First remove dead code and unnecessary layers, then build.

**Migrate Callers Then Delete** (new internal API). Switch all callers over and delete the old one in the same pass. Does not apply if external parties depend on it.

## Execution

**Laziness Protocol** (diff size, abstractions, layers). The smallest change that solves the problem. Put a decision in one source of truth and pass it on as a simple flag, do not repeat it in several places. Fewer lines beat an "elegant" template.

**Sequence Verifiable Units** (multi-step work, series of similar changes, commit order). Small units, each ending in a verifiable state: known good state, one change, check, continue. Also when a tool makes the changes. Deliver in the order that proves the work: first the failing test, then the fix; first the deletion, then the restructuring.

**Prove It Works** (before "done"). Check on the real artifact: run the feature, read the actual value, look at the diff. Proxies (file times, self-report, cache, "compiles") do not count. If a check fails, suspect the measuring method first. Script the check if possible.

**Explain the Number** (before a measurement and before you believe, report or act on a number). Settle before the run what decision depends on it and which result would change it. Ask "why not twice as fast?" and name the bottleneck from a profile or counters. Rule out that something else was measured (errors, skipped or cached work, code that never ran, noise). Carry run count, spread and bottleneck along with the number.

## Quality

**Minimize Reader Load** (code that is hard to follow). Dissolve layers that only pass through. State as local as possible, derive instead of synchronizing.

**Test Behavior, Not Implementation** (tests). The test fails when the behavior breaks and passes when only the internals change. Expected values come from the requirement, not from the code under test.
