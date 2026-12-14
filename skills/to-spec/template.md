# Spec: <Name>

Only what really does not apply is left out. Separate sections for the domain matter (catalogs, modes, levels, algorithms) are welcome.

## Fact sheet
Table: status (draft / approved / fulfilled, only here), origin, dependencies, permissions, default state

## Decisions of the user (binding)
## Rules for the executing agent
What it must not do in this undertaking, ordering constraints, handling of real data, existing tests, gate commands

## Goal
Problem and result. **Principles** that apply everywhere. **Non-goals** with a reference to where they belong.

## Current state (build nothing twice)
Table: path, what lives there, what happens to it. For problems: measurements, root causes, findings by impact.

## Architecture
Modules, owners of the state, boundaries, data flow, invariants, rejected variants

## Security rules
## Data model
Types, states or schemas from a prototype may go in as a shortened snippet, with origin.

## Behavior
Numbered and observable per area: trigger, flow, result, exact texts, default values, timings, thresholds. ASCII sketch for every new surface.

## Settings
| Location | Key | Type | Default |

## Entry points
## Permissions, privacy, performance
With numbers as performance targets

## Edge cases (behavior defined)
| Case | Behavior |

## Integration into the code (binding)
Real, verified names and paths; new things marked as "new"; build targets, registrations, schemas, migrations, external programs, texts and languages

## Algorithms in detail
## Check points
At which interfaces the behavior is tested: existing before new ones, as far out and as few as possible. Plus existing tests as a pattern.

## Work packages
Order = dependency. Each one an end-to-end verifiable piece for at most one session.

- [ ] **XY-1 Title.** What exactly, which files. Fulfills: behavior 1, 2. **Done when** <command or operating steps and expected result, listed individually>.

No package without "Done when".

## Coverage
| Job, behavior, edge case | Packages |
Every row has at least one package.

## Feature parity (for restructurings)
What must not change; the review checks every row.

## Execution
- The state lives in checkmarks, log and `git log`, so a run can be resumed.
- Per package: implement, run "Done when", checks green, checkmark, log line, commit `<spec>: <ID> <Title>`. No push.
- Gap: build the most conservative variant, log "Assumption: …".
- Stop for questions of data loss, security or permissions, for anything irreversible or outward-facing and if the spec fundamentally contradicts the code.
- At the end a fresh agent checks against the spec (PASS/FAIL). Stop after two FAILs in a row.
- Last line: `SPEC-DONE <name>` or `SPEC-BLOCKED <reason>`.

## New ideas (later)
## Log
| Date | Package | Decision or assumption | Reason | Evidence | Result |
