# Phases and tasks

Only on explicit request. First clarify open decisions that affect a task.

## Approve the split

Before files are created: show per task title, preconditions and what works afterwards. Ask whether size and dependencies are right, and wait for an OK.

Refactoring that makes the actual change easy comes first as its own task. A broad mechanical change (renaming, shared type) that does not fit into end-to-end pieces becomes expand–contract: one task puts the new next to the old, one task each moves a group of callers over, the last one deletes the old and requires all previous ones.

Folder `docs/tasks/phase-<N>-<slug>/`, one task per file `T<N><nn>-<slug>.md`, one task per session. Work out only the next phase in detail, leave later ones rough.

## Phase README
`# Phase N: Title`, goal, link to the concept, preconditions, task list, way of working (branch, one commit per task, stop rules), acceptance.

## Task
1. `# T<N><nn>: Title` and one line of summary
2. Phase and reference (concept sections, decision IDs, predecessors)
3. Context: verified facts with commit state; symbol names instead of line numbers
4. Goal: numbered end states
5. Dependencies
6. Write scope, with a "Not:" list
7. Implementation in steps
8. Tests and safeguards
9. Non-goals, things to watch
10. Stop conditions
11. Acceptance criteria as checkboxes, each with a check
12. Effort and risk
13. Completion evidence (after implementation): date, commands with result, changed files

Every task ends in a runnable state. Cut end-to-end pieces, not layers.

## Progress
One table in `docs/tasks/ROADMAP.md`: ID, description, precondition, status (☐ open, 🔄 in progress, ✅ done, ⊘ discarded with reason). The status lives only there. "Keep going" means: take the next open task with fulfilled preconditions and implement it with `../work/SKILL.md`. Several tasks or a phase in one go: `/cstack:orchestrate`.
