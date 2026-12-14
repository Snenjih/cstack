---
name: blast-radius
description: Finds what a change can break outside the diff, and proves the assumption its safety rests on.
disable-model-invocation: true
---

Change: $ARGUMENTS (if none is given: the current diff)

Grepping for callers is not enough. What is sought is what grep does not show.

1. Read the diff, including the behavior it does not spell out.
2. Find the one or two facts that make the change safe.
3. Look where symbol search ends: source and version of the libraries, time of execution, API JSON, DB columns, file formats, other languages (with Tauri: `invoke` between TypeScript and Rust), feature flags.
4. Prove the facts by running a script or test against the real code. If that does not work, write "unproven".

Report: what changes, the fact with proof, risks (`file:line`, likelihood, damage), checked and harmless, the cheapest test before the merge. Do not invent callers or APIs.
