# Clean up history

The content stays the same, only the split of the commits changes.

1. Preconditions: clean working tree, local branch equal to `origin/<branch>`. If commits are from others, ask first.
2. Remember the state: `git rev-parse HEAD` and `git rev-parse HEAD^{tree}`.
3. `git reset $(git merge-base HEAD origin/<base>)`, then commit again in dependency order: schema and generated definitions, core logic, wiring, surface. Tests belong to the commit they verify. Mechanical changes separate from logic.
4. `git rev-parse HEAD^{tree}` must equal the remembered tree. Otherwise do not push, but explain `git diff <old-sha>` or reset.
5. `git push --force-with-lease=<branch>:<old-sha> origin <branch>`. Tell the user the old SHA.

A rebase onto the base comes afterwards, not at the same time, otherwise the tree comparison proves nothing.
