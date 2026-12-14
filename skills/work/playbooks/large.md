# Large task (figure it out)

For migrations, multi-part restructurings and work the user will check later.

1. **Frame.** A falsifiable done condition, scope in numbers, blockers, irreversible steps.
2. **Design the sequence** before code is written: small, individually deliverable units, the riskiest unknown first. Broad mechanical changes as expand–contract (`refactor.md`). Show the sequence and wait for an OK.
3. **Check first.** Harness and baseline values from the old state.
4. **Loop** (Sequence Verifiable Units, Prove It Works). Per unit: assumption, smallest change, measure on the real artifact, keep or revert. The result is passed, failed or unclear; unclear does not count as passed.
5. **Decision log** as in `../SKILL.md`, additionally with the phase per line.
6. Parallel only at clean seams, each agent in its own worktree (Separate Before Serializing Shared State). Large artifacts are read by a subagent (`../../principle-guard-the-context-window/SKILL.md`). When a unit gets a fresh subagent, hand over pointers (spec, package ID, commit) instead of retold content. If the work runs into retries or restarts, Make Operations Idempotent applies. If the check itself is wrong, correct it as a separate, named change.
7. **Wrap-up.** Check the overall result against the done condition on the real product.
