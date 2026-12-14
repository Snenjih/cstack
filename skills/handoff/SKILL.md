---
name: handoff
description: Pauses work cleanly or resumes it in a new session.
disable-model-invocation: true
argument-hint: "[pause|resume]"
---

Mode: $ARGUMENTS (if none is given: `resume` if this session is new and `.cstack/handoff.md` exists, otherwise `pause`)

## pause

1. Finish the running step or revert it. Start nothing new. No push, no PR.
2. Write `.cstack/handoff.md`: goal and done criteria, state (proven and unproven separately), decisions with reason, branch and uncommitted changes, pitfalls, first next action.
3. Commit only if the user wants it.

## resume

1. Read the note, `git status`, `git log` and `git diff`. If the state differs, say so.
2. Adopt decisions already made. Check what was reported as done on the real artifact, without rebuilding it.
3. Name the point of re-entry and continue with `../work/SKILL.md`.
