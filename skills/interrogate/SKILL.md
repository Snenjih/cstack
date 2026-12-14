---
name: interrogate
description: "Adversarial check: agents try to break a change, only errors proven by execution count."
disable-model-invocation: true
---

Scope: $ARGUMENTS (if none is given: diff against the base branch including the working directory)

1. Phrase the intent of the change in your own words. If it is unclear, ask.
2. Start 2 to 3 agents with different models. Each works in its own copy, which also contains the uncommitted changes. Task: "Break this change. Back every finding with a run against the real code (test, script, command). Name command, output and expected output. Leave out style and hypothetical risks. No finding is a valid result."
3. Run every command again yourself. Keep only what fails and violates the intent. Merge identical causes.

Report intent, proven findings and number of discarded ones. Repair nothing.
