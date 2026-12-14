# Audit checklist

## Rules for everyone
- Every finding needs `file:line` and a reason what goes wrong because of it.
- A search hit is a suspicion. Only after reading the surroundings is it a finding.
- No style questions. No findings is a valid result.
- `../principles/SKILL.md` applies.

**Finding format:** Title | Severity (high/medium/low) | Evidence | Damage | Cause | Restructuring | Effort (S/M/L) | Risk | Guardrail (lint, type, test) | Status (confirmed, downgraded, refuted; set by the checker)

At the end, also report which sections you checked in which modules and where nothing was found.

## A. Architecture and boundaries
- Layers: UI with business logic or data access, business logic with framework types, calls that bypass a layer
- Cycles between modules; core imports the edge (plugin, UI, adapter)
- God files and objects: over 600 lines suspicious, over 1000 needs justification; classes with many independent jobs
- State: several writers, held twice and synchronized, global mutable values
- Parallel taxonomies: several enums or types for the same concept
- Flat folders with many unrelated files; names like `utils`, `helpers`, `common` as catch-alls
- Tauri: `invoke` scattered instead of behind a typed client, Rust and TS types duplicated by hand
- Docs or `CLAUDE.md` claim an architecture the code does not have

## B. Duplicates
- Copied blocks and reworded duplications with the same intent (search by behavior: formatting, parsing, validating, paths, retry, error mapping, HTTP, date)
- Several ways for the same job (two API clients, two state patterns, two dialogs)
- The same branching over the same type in several places
- Constants, default values, schemas, keys defined more than once
- Copies that have diverged: that is usually a bug, severity high
- Cross-check: would a change really have to hit all places? If not, it is not a duplicate.

## C. Modularity and abstraction
- Missing: a new variant requires changes in many files (prove with `git log`); a registry, interface or data table would bring it down to one place
- Missing: logic testable only through the UI or with a real network
- Too much: interface with one implementation, wrapper with one caller, pass-through layers, configuration nobody sets
- Wide interfaces: callers must know ordering or internals; many boolean parameters
- Internals are imported from outside, no public surface per module
- Deletion test: if the complexity disappears along with the module, it was a pass-through. If it reappears at the callers, the module carries weight
- A swappable interface only pays off once two implementations use it (such as production and test)
- The interface includes everything callers must know: types, invariants, ordering, errors, configuration

## D. Slop and dead code
- Unused exports, files, dependencies, feature flags; commented-out code
- `v2`, `new`, `old`, `legacy`, `copy` in names; compatibility layers without external users
- Half-finished: stubs, `todo!()`, `NotImplementedError`, hard-wired return values, UI without function
- Defensive checks for values the type rules out

## E. Excuses and workarounds
- Comments with: TODO, FIXME, HACK, XXX, "temporary", "for the time being", "for now", "workaround", "stopgap", "actually", "should", "do not change", "good enough", "should be fine", "later"; in German codebases also: "temporär", "vorerst", "fürs Erste", "Notlösung", "eigentlich", "sollte", "nicht ändern"
- Long justifications next to unusual code
- Suppressions: `eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `#[allow(`, `# noqa`, `# type: ignore`, `@SuppressWarnings`, `swiftlint:disable`
- Timing patches: `setTimeout`, `requestAnimationFrame`, `sleep`, retries without a proven cause
- The same justifications in `CLAUDE.md`, rules or docs

**Classify comments** (start with the files that have the most). Each one gets a class:
1. **Noise** (retells the code, headings, commented-out code): delete
2. **Outdated or contradicts the code:** delete, check the contradiction as a finding
3. **Excuse** (justifies a workaround): this is a finding about the code, not about the comment. Delete only together with the fix
4. **Warning** ("do not change", ordering, invariant): translate into a type, test or lint, then delete
5. **Foreign behavior that nobody can change:** keep
Report the count per class; in detail only 3 and 4. Doc comments with justifications count like excuses.

## F. Types and errors
- `any`, `as`, `!`, `unwrap`, `expect`, `try!`, `as!`, `Object`, untyped maps
- External data without parsing at the boundary
- Swallowed errors, empty `catch`, `except Exception`, silent default values, only logged instead of handled
- States that should not exist but can be represented
- Error paths that fail open or reveal internals: auth or permission check that passes on an exception; default "allowed" on parse errors; stack traces, paths or SQL in responses to clients
- Uncancelled tasks, listeners without unsubscribe, races, half-applied writes

## G. Tests and guardrails
- Critical or frequently changed parts without a test
- Tests that only check mocks, nail down the implementation or cannot fail; skipped tests
- Missing or softened lint, type and CI rules
- No way to operate the app automatically

## H. Security
Only the conspicuous: secrets in the repo (never print values), unchecked input into shell, SQL or paths, permissions that are too broad. For depth recommend `/security-review`.
