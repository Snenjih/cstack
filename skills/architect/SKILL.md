---
name: architect
description: Designs types, signatures and module boundaries before code is written.
disable-model-invocation: true
---

Task: $ARGUMENTS

1. Trace every system the change touches.
2. Sketch two genuinely different designs (data shape, signatures, module boundaries).
3. Choose the one in which every state has one owner, every job has one path and callers need to know the least.
4. If workarounds repeat, design anew as if the requirement had been there from the start.
5. Show both, your choice and the reasons, and wait for an OK. Afterwards, check during implementation that the design is followed.

For large or contested designs, read `../arena/SKILL.md` and follow it.
