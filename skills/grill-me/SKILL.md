---
name: grill-me
description: Relentless interview to work out an undertaking.
disable-model-invocation: true
argument-hint: "[undertaking]"
---

Call the Skill tool with "cstack:grilling". Undertaking: $ARGUMENTS

Additionally during the interview:
- When the user says how something works today, check it in the code and name contradictions.
- If a term is vague or ambiguous, propose a name. Clarified technical terms go straight into the project glossary (without one of its own: `docs/glossary.md`), one to two sentences per term, without implementation details.

Once everything is clarified and confirmed, summarize the decisions and name the next step: `/cstack:to-concept` or `/cstack:to-spec`.
