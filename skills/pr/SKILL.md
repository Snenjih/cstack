---
name: pr
description: Creates pull requests, makes existing ones easy to review and checks for merge conflicts. Use for "create a PR", "make this easy to review", "clean up the PR", "clean up commits", "check for conflicts", the German "mach einen PR", "PR aufräumen", "Commits aufräumen", "Konflikte prüfen", or when a PR text is written.
argument-hint: <create | revise | check conflicts> [PR number or URL]
---

# PR

Task: $ARGUMENTS

## Task and approval

| Task | Flow |
|---|---|
| Create a PR | Check conflicts → Create |
| Make a PR easy to review, clean up text or commits | Check conflicts → Revise |
| Check or resolve conflicts | Check conflicts |
| only a PR text | `description.md`, nothing else |

**An instruction from the user is the approval** for the steps it needs, including commit, push, `gh pr create` and `gh pr edit`. Do not ask again for these.

Not covered by the instruction unless it names them: rewriting history and force push, resolving conflicts, comments on the PR, merging or closing.

**If it is unclear what should happen**, or there is no instruction: ask with AskUserQuestion before you change anything. If you loaded the skill yourself without the user having asked for a PR, you only write the text.

## Check conflicts

Always runs first and changes nothing. The base is the PR's base, otherwise the default branch.

```bash
gh pr view <PR> --json number,state,baseRefName,headRefName,mergeable,mergeStateStatus
git fetch origin <base>
git merge-tree --write-tree --name-only <head> origin/<base>
```

`<head>` is `HEAD`, or for a PR that is not checked out `FETCH_HEAD` after `git fetch origin pull/<nr>/head`. If the local branch differs from the PR state, say so. Exit 0 means no conflicts, exit 1 means conflicts (the files follow after the first line), anything else is an error and not a result. The check does not see uncommitted changes. If GitHub reports `UNKNOWN`, it is still computing: query again.

No conflicts: one sentence, move on. With conflicts: for each file, name what both sides wanted (`git log -p` on base and branch), and let the user choose, unless the instruction already names the way:

| Option | Consequence |
|---|---|
| Rebase onto the base | linear history, needs force push |
| Merge the base into the branch | no force push, additional merge commit |
| Continue for now | conflicts remain and are stated in the PR text |
| Report only | nothing is changed |

Recommend one with a reason. If others work on the branch, merging is safer.

**Resolving** (only after the choice, with a clean working tree): resolve every spot from the intent of both sides, never blanket `--ours` or `--theirs` (during a rebase they are swapped). Regenerate lockfiles and generated files. Then run the project's checks. If the intents contradict each other, that is a question for the user; until then `--abort`. After a rebase, push with `git push --force-with-lease=<branch>:<old-remote-sha> origin <branch>`.

## Create

1. If there is already an open PR for the branch, revise it.
2. On the default branch, create a branch first. Commit what belongs to the task. If it is unclear whether changes belong to it, ask. Commit no secrets, bypass no hooks.
3. Read the diff against the base. Name unrelated changes and missing tests. If the PR is too large to be made reviewable with notes, suggest a split.
4. Run checks and collect evidence.
5. Text according to `description.md`, push, `gh pr create`. Draft only on request.

## Revise

The goal is reviewability **without behavior change**.

1. Look at commits, diff size, changed paths, generated files, description and open review comments.
2. Name the obstacles: noisy commits, outdated text, unrelated changes, mechanical mixed with logic, missing tests, no recognizable entry point.
3. Rewrite the text according to `description.md` and set it with `gh pr edit`. Existing links, issue references and the author's statements stay.
4. Noisy commits: follow `history.md` if the instruction names commits or history. Otherwise suggest the split.

What can only be fixed by code changes, you report. Never hide a behavior change in the cleanup.

## Wrap-up

Link to the PR, what was changed, conflict status, what could not be verified.
