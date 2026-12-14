---
name: why
description: Explains from history and discussions why code is built the way it is.
disable-model-invocation: true
---

Question: $ARGUMENTS

Answer from the records, not from the code: the commits and PR discussions that introduced the target and changed it later (`git log -L`, `git blame`, `gh`), plus ADRs and specs. Quote what the authors wrote, mark your own conclusions as assumptions and say what the records do not answer.
