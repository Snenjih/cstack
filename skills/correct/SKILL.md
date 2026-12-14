---
name: correct
description: Makes recurring agent mistakes in this repo structurally impossible.
disable-model-invocation: true
---

Note: $ARGUMENTS

Assume every contributor is an agent that sees only opened files, copies the next example and takes the shortest way that compiles.

1. Read commits, reverts, reviews, `CLAUDE.md` and workaround comments. Group mistakes into classes. A class counts from the second occurrence or when the user names it.
2. Fix each at the highest possible level:
   1. Architecture: one owner per state, one path per job, delete old paths
   2. Types, otherwise lint or CI check whose error message names the right alternative
   3. Behavior test
   4. Rule in `CLAUDE.md`, only for judgment calls
3. Prove that every new check fails on a real earlier mistake. Local checks belong in `.cstack/check.sh` (new approval needed, see `../guard/SKILL.md`).
4. Keep a table in `CLAUDE.md`: rule and what enforces it.

Report per class the evidence, the chosen level and why no higher one was possible.
