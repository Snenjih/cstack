# Docs structure

As little as possible: folders and files are only created once there is content. Existing locations stay.

| Location | Content | When |
|---|---|---|
| `README.md` | What, how to start | always |
| `CLAUDE.md` | short: rules and references | always |
| `<module>/CLAUDE.md` | facts you need to know when changing this module (under 150 lines) | large modules |
| `docs/vision.md` | problem, users, goals, non-goals | own tool or product |
| `docs/architecture.md` | modules, boundaries, data flow, what enforces the boundaries | more than one module |
| `docs/decisions/NNNN-title.md` | one decision: context, choice, alternatives, consequences | hard to reverse |
| `docs/ideas.md` | raw ideas, a few lines each | as needed |
| `docs/concepts/`, `docs/specs/`, `docs/tasks/` | undertakings | large work |
| `docs/audit/` | audit reports | after audits |
| `docs/glossary.md` | technical terms, one name per thing | when terms get confused |
| `docs/archive/` | implemented and discarded material, never a source of truth | as needed |

## Rules
- Every fact lives in exactly one place, otherwise link to it.
- What the code says itself is not described.
- Docs describe the current state. History lives in git.
- Status of undertakings only in one place.

## Maintenance
1. Implemented concepts and specs: load-bearing facts to `architecture.md`, decisions or module `CLAUDE.md`, original into the archive.
2. Check statements against the code, replace or delete outdated ones.
3. Fix dead links, duplicate facts, contradicting statuses.
4. Show the changes before moving or deleting.
