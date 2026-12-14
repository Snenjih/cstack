---
name: arena
description: Has several agents solve the same task and merges the best.
disable-model-invocation: true
---

Task: $ARGUMENTS

1. **Frame.** Name the desired result and 3 to 6 assessable criteria. The candidates see only the task.
2. **Candidates.** Start 3 agents at the same time, with different models (`opus`, `sonnet`, `fable`; leave out unavailable ones and say so). Each gets the same task, its own output location (for code `isolation: "worktree"`) and delivers the result together with the rejected alternatives.
3. **Selection.** Read all of them completely and assess per criterion. The base is the one that is easiest to extend without breaking invariants.
4. **Grafting.** Take over individual good ideas from the others by hand. If they diverge completely, the task was unclear: reframe it.
5. **Prove.** Run the result.

Report the base, what was taken over, what was rejected and failures.
